"""Stima BPM, durata del battito e primo battito di una traccia (solo libreria standard + ffmpeg).
Uso: python -I .claude/scripts/bpm.py traccia.mp3 [altra.mp3 ...]
Stampa: file, BPM (anche mezzo/doppio), battito in secondi, primo battito (s), solidità (>0.5 = ritmo molto chiaro).
Usare battito e primo battito in NativeReel: music.start = primo battito; durate dei tagli = multipli del battito.
"""
import array, math, subprocess, sys

def env(f, hop_ms=5, secs=60):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-t", str(secs), "-ac", "1", "-ar", "4000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    a = array.array("h"); a.frombytes(raw)
    hop = int(4000 * hop_ms / 1000)
    return [math.sqrt(sum(x * x for x in a[i:i + hop]) / hop) for i in range(0, len(a) - hop, hop)]

def analyze(f):
    e = env(f)
    on = [max(0, e[i] - e[i - 1]) for i in range(1, len(e))]
    m = sum(on) / len(on); on = [x - m for x in on]
    var = sum(x * x for x in on) / len(on) or 1
    best = None
    for lag in range(70, 200):  # lag in 5 ms: 0.35 - 1.0 s
        s = sum(on[i] * on[i + lag] for i in range(0, len(on) - lag)) / (len(on) - lag) / var
        if best is None or s > best[0]: best = (s, lag)
    score, lag = best
    # affina il periodo e trova la fase (primo battito)
    top = None
    for p in [x / 1000 for x in range(int(lag * 5 * 0.96), int(lag * 5 * 1.04))]:
        bins = [0] * 48
        for i, v in enumerate(on): bins[int(((i * 0.005) % p) / p * 48) % 48] += v
        sc = max(bins) / (sum(bins) / 48 or 1)
        if top is None or sc > top[0]: top = (sc, p, bins.index(max(bins)) * p / 48)
    _, p, phase = top
    return 60 / p, p, phase, score

if __name__ == "__main__":
    for f in sys.argv[1:]:
        bpm, p, ph, sc = analyze(f)
        print(f"{f}: BPM {bpm:.1f} (x2 {bpm*2:.1f}, /2 {bpm/2:.1f}) | battito {p:.3f}s | primo battito {ph:.3f}s | solidità {sc:.2f}")
