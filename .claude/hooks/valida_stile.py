"""Validazione dello "stile nativo" (video che non sembrano fatti da un'AI). Vedi assets/stile_nativo.md.

Controlla:
  - remotion/props_*.json : composizione NativeReel, niente campi di animazione/pillole/barre,
    max 2 testi, testi corti, posizione nella safe zone, ritmo dei tagli non uniforme, frasi vietate.
  - controllo/*.md : sezioni "Caption (EN)" e "Testi a schermo" senza frasi/costruzioni da AI,
    max 1 emoji, presenza dell'outlier di riferimento.

Uso manuale:   python valida_stile.py            (controlla tutto)
Uso come hook: python valida_stile.py --hook     (PostToolUse: solo file modificati negli ultimi 3 minuti)
Exit 0 = ok, 1 = errori (manuale), 2 = errori (hook, il messaggio va a Claude).
"""
import json
import os
import re
import sys
import time
from pathlib import Path

RECENT_SECONDS = 180
ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")).resolve()

BANNED_PHRASES = [
    "unforgettable", "journey", "tapestry", "magical", "breathtaking", "curated", "elevate",
    "immersive", "dream trip", "[slogan del cliente]", "dreaming of italy", "get lost on purpose",
    "wine country calling", "hidden gem", "bucket list", "where would you start",
    "package", "discount", "book now", "limited offer",
]
BANNED_REGEX = [
    (r"\bnot\b[^.!?\n]{0,40}\bbut\b", "costruzione 'not X, but Y'"),
    (r"\b(isn't|is not|it's not|it’s not)\s+just\b", "costruzione 'isn't just X'"),
    (r"—", "trattino lungo (—)"),
]
BANNED_KEYS = {"showRoute", "scenes", "accent", "hook", "outro", "audio", "transition", "transitions",
               "kenBurns", "zoom", "animation", "animate", "pill", "location"}
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF]")


def banned_in(text):
    low = text.lower()
    found = [f"frase vietata '{p}'" for p in BANNED_PHRASES if re.search(r"\b" + re.escape(p), low)]
    found += [f"{msg}" for rx, msg in BANNED_REGEX if re.search(rx, text, re.I)]
    return found


def check_props(path):
    errs = []
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        return [f"JSON non valido: {e}"]
    if "clips" not in d:
        errs.append("props non per NativeReel (manca 'clips'): usare la composizione NativeReel, non TravelReel")
        return errs
    bad = sorted(BANNED_KEYS & set(d.keys()))
    if bad:
        errs.append(f"campi da template/animazione non ammessi: {', '.join(bad)}")
    texts = d.get("texts", [])
    if len(texts) > 2:
        errs.append(f"{len(texts)} momenti di testo: massimo 2")
    for t in texts:
        words = len(str(t.get("text", "")).split())
        if words > 14:
            errs.append(f"testo di {words} parole (max 14): '{t.get('text')}'")
        y = t.get("y", 0.35)
        if not (0.2 <= y <= 0.6):
            errs.append(f"testo fuori dalla zona sicura (y={y}, ammesso 0.2-0.6)")
        errs += [f"nel testo '{t.get('text')}': {m}" for m in banned_in(str(t.get("text", "")))]
    if not d.get("music"):
        errs.append("manca la musica incorporata (props.music): un video muto risulta piatto")
    if len(texts) < 2:
        errs.append("manca la CTA finale (servono 2 testi: hook + CTA)")
    elif texts[-1].get("from", 0) < 8:
        errs.append("la CTA deve stare nell'ultimo taglio")
    clips = d.get("clips", [])
    secs = [c.get("seconds", 0) for c in clips]
    if clips and any(s < 0.8 or s > 3.6 for s in secs):
        errs.append("durate dei tagli fuori range (0,8-3,6 s)")
    if len(clips) >= 5 and len({round(s, 1) for s in secs}) == 1:
        errs.append("ritmo uniforme: tutti i tagli hanno la stessa durata (renderli irregolari)")
    tot = sum(secs)
    if clips and not (9 <= tot <= 18):
        errs.append(f"durata totale {tot:.1f}s fuori range (9-18 s): troppo lungo stanca prima della CTA")
    if len(clips) < 5 and clips:
        errs.append(f"solo {len(clips)} clip: servono almeno 5 tagli")
    return errs


def section(md, title):
    m = re.search(r"^##\s+" + title + r".*?\n(.*?)(?=^##\s|\Z)", md, re.S | re.M | re.I)
    return m.group(1) if m else ""


def check_md(path):
    errs = []
    md = path.read_text(encoding="utf-8")
    for title in ("Caption \\(EN\\)", "Testi a schermo"):
        body = section(md, title)
        if title.startswith("Testi a schermo"):
            body = "\n".join(l.split("→")[0] for l in body.splitlines())
        errs += [f"[{title.replace(chr(92), '')}] {m}" for m in banned_in(body)]
        if title.startswith("Caption") and len(EMOJI.findall(body)) > 1:
            errs.append("[Caption] più di 1 emoji")
    if not re.search(r"outlier|riferiment", md, re.I):
        errs.append("manca l'outlier di riferimento (URL e cosa si copia)")
    if not re.search(r"formato hook|hook \(", md, re.I) and "Hook" not in md:
        errs.append("manca l'hook con il suo formato")
    return errs


def main():
    hook = "--hook" in sys.argv
    if hook:
        try:
            json.load(sys.stdin)
        except Exception:
            pass
    now = time.time()
    targets = []
    for p in sorted((ROOT / "remotion").glob("props_*.json")):
        targets.append(("props", p))
    for p in sorted((ROOT / "controllo").glob("*.md")):
        targets.append(("md", p))
    if hook:
        targets = [(k, p) for k, p in targets if now - p.stat().st_mtime < RECENT_SECONDS]
        if not targets:
            sys.exit(0)
    lines, bad = [], False
    for kind, p in targets:
        errs = check_props(p) if kind == "props" else check_md(p)
        lines.append(f"[{'ERRORE' if errs else 'OK'}] {p.name}")
        lines += [f"   - {e}" for e in errs]
        bad = bad or bool(errs)
    out = "\n".join(lines) if lines else "Nessun file da controllare."
    if hook:
        if bad:
            print("Validazione stile nativo (vedi assets/stile_nativo.md):\n" + out, file=sys.stderr)
            sys.exit(2)
        sys.exit(0)
    print(out)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
