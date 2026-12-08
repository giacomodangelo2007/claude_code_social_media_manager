"""Validazione tecnica dei video verticali con ffprobe.

Uso manuale:   python valida_video.py <file|cartella> [...]
Uso come hook: python valida_video.py --hook   (PostToolUse: controlla i file nuovi in controllo/)
Exit 0 = ok, 1 = errori (uso manuale), 2 = errori (hook, il messaggio va a Claude).
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

EXT = {".mp4", ".mov", ".m4v", ".webm"}
RECENT_SECONDS = 180


def probe(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
        capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return None, r.stderr.strip() or "ffprobe ha fallito"
    return json.loads(r.stdout), None


def fps_of(stream):
    try:
        n, d = stream.get("avg_frame_rate", "0/1").split("/")
        return float(n) / float(d) if float(d) else 0.0
    except Exception:
        return 0.0


def check(path):
    errors, warns = [], []
    info, err = probe(path)
    if info is None:
        return [f"file non leggibile: {err}"], []
    v = next((s for s in info["streams"] if s.get("codec_type") == "video"), None)
    a = next((s for s in info["streams"] if s.get("codec_type") == "audio"), None)
    if not v:
        return ["nessuna traccia video"], []
    w, h = v.get("width"), v.get("height")
    if (w, h) != (1080, 1920):
        errors.append(f"risoluzione {w}x{h}, attesa 1080x1920 (9:16)")
    if v.get("codec_name") != "h264":
        errors.append(f"codec video {v.get('codec_name')}, atteso h264")
    f = fps_of(v)
    if not (23 <= f <= 61):
        errors.append(f"fps {f:.1f} fuori range (24-60)")
    elif abs(f - 30) > 0.5:
        warns.append(f"fps {f:.1f} (standard 30)")
    dur = float(info["format"].get("duration", 0) or 0)
    if dur < 5:
        errors.append(f"durata {dur:.1f}s troppo breve")
    elif dur > 90:
        errors.append(f"durata {dur:.1f}s oltre 90s")
    elif dur > 60:
        warns.append(f"durata {dur:.1f}s: oltre 60s non va su Shorts")
    if not a:
        warns.append("nessuna traccia audio (ok solo se la musica si aggiunge in app)")
    elif a.get("codec_name") != "aac":
        warns.append(f"codec audio {a.get('codec_name')}, atteso aac")
    size_mb = os.path.getsize(path) / 1e6
    if size_mb > 250:
        warns.append(f"file pesante ({size_mb:.0f} MB)")
    return errors, warns


def collect(args):
    files = []
    for a in args:
        p = Path(a)
        if p.is_dir():
            files += [x for x in p.rglob("*") if x.suffix.lower() in EXT]
        elif p.is_file():
            files.append(p)
    return sorted(files)


def main():
    hook = "--hook" in sys.argv
    if hook:
        try:
            json.load(sys.stdin)
        except Exception:
            pass
        root = Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")) / "controllo"
        now = time.time()
        files = [f for f in collect([root]) if now - f.stat().st_mtime < RECENT_SECONDS] if root.exists() else []
        if not files:
            sys.exit(0)
    else:
        files = collect(sys.argv[1:])
        if not files:
            print("Nessun file video trovato.")
            sys.exit(1)

    try:
        subprocess.run(["ffprobe", "-version"], capture_output=True, timeout=15)
    except Exception:
        print("ffprobe non trovato: impossibile validare i video.", file=sys.stderr if hook else sys.stdout)
        sys.exit(0 if hook else 1)

    bad = False
    lines = []
    for f in files:
        errors, warns = check(f)
        status = "ERRORE" if errors else ("AVVISO" if warns else "OK")
        lines.append(f"[{status}] {f.name}")
        lines += [f"   - ERRORE: {e}" for e in errors]
        lines += [f"   - avviso: {w}" for w in warns]
        bad = bad or bool(errors)
    out = "\n".join(lines)
    if hook:
        if bad:
            print("Validazione video in controllo/:\n" + out, file=sys.stderr)
            sys.exit(2)
        sys.exit(0)
    print(out)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
