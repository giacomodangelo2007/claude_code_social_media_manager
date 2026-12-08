"""Jingle Bells (J. Pierpont, 1857, pubblico dominio) in arrangiamento "da tarantella".
Registrazione sintetizzata da zero: nessun campione o brano di terzi.
Uso: python -I .claude/scripts/musica_natale.py uscita.wav
Un battito = 14 fotogrammi a 30 fps (0,4667 s), così i tagli multipli del battito cadono esatti.
Struttura: 8 battute da 4 battiti (seconda metà del ritornello, chiude sulla tonica) + coda breve.
"""
import array
import math
import random
import sys
import wave

SR = 44100
BEAT = 14 / 30
TOTAL = 32 * BEAT + 0.6
random.seed(7)
mix = [0.0] * int(SR * TOTAL)


def freq(n):
    names = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
    semi = names[n[0]] + (1 if '#' in n else 0) + 12 * (int(n[-1]) + 1)
    return 440.0 * 2 ** ((semi - 69) / 12)


def add(t, samples, gain):
    i0 = int(t * SR)
    for i, v in enumerate(samples):
        j = i0 + i
        if j >= len(mix):
            break
        mix[j] += v * gain


def pluck(f, dur, bright=0.5):
    """Corda pizzicata (Karplus-Strong)."""
    n = max(2, int(round(SR / f)))
    buf = [random.uniform(-1, 1) for _ in range(n)]
    for _ in range(int((1 - bright) * 6)):
        buf = [(buf[i] + buf[i - 1]) / 2 for i in range(n)]
    m = sum(buf) / n
    buf = [x - m for x in buf]
    out, k = [], 0
    for i in range(int(dur * SR)):
        v = buf[k]
        buf[k] = 0.996 * (v + buf[(k + 1) % n]) / 2
        k = (k + 1) % n
        out.append(v)
    fade = min(len(out), int(0.012 * SR))
    for i in range(fade):
        out[-1 - i] *= i / fade
    return out


def mandolin(t, f, dur, gain):
    """Due corde appena scordate; le note lunghe fanno il tremolo a terzine."""
    step = BEAT / 3
    hits = max(1, int(round(dur / step))) if dur > BEAT * 0.8 else 1
    for h in range(hits):
        length = dur if hits == 1 else step * 1.25
        g = gain * (1.0 if h == 0 else 0.62)
        add(t + h * dur / hits, pluck(f * 1.002, length, 0.85), g)
        add(t + h * dur / hits + 0.008, pluck(f * 0.998, length, 0.85), g * 0.8)


def accordion(t, f, dur, gain):
    """Registro "musette": tre voci scordate, attacco morbido."""
    n = int(dur * SR)
    harm = [(1, 1.0), (2, 0.55), (3, 0.36), (4, 0.2), (5, 0.13), (6, 0.08)]
    out = [0.0] * n
    for det in (0.994, 1.0, 1.007):
        for h, a in harm:
            w = 2 * math.pi * f * det * h / SR
            ph = random.random() * 6.28
            for i in range(n):
                out[i] += a * math.sin(w * i + ph)
    atk, rel = int(0.018 * SR), int(0.05 * SR)
    for i in range(n):
        env = min(1.0, i / atk, (n - i) / rel)
        out[i] *= env / 6
    add(t, out, gain)


def bass(t, f, gain):
    n = int(BEAT * 0.9 * SR)
    add(t, [(math.sin(2 * math.pi * f * i / SR) + 0.35 * math.sin(4 * math.pi * f * i / SR))
            * math.exp(-i / (0.16 * SR)) * min(1.0, i / 180) for i in range(n)], gain)


def kick(t, gain):
    n = int(0.16 * SR)
    ph, out = 0.0, []
    for i in range(n):
        ph += 2 * math.pi * (55 + 90 * math.exp(-i / (0.018 * SR))) / SR
        out.append(math.sin(ph) * math.exp(-i / (0.05 * SR)))
    add(t, out, gain)


def noise_hp(dur, decay):
    prev, prev2, out = 0.0, 0.0, []
    for i in range(int(dur * SR)):
        x = random.uniform(-1, 1)
        out.append((x - 2 * prev + prev2) / 4 * math.exp(-i / (decay * SR)))
        prev2, prev = prev, x
    return out


def tambourine(t, gain):
    jingles = noise_hp(0.09, 0.022)
    for f in (6100, 7350, 8900):
        for i in range(len(jingles)):
            jingles[i] += 0.12 * math.sin(2 * math.pi * f * i / SR) * math.exp(-i / (0.03 * SR))
    add(t, jingles, gain)


def sleigh(t, gain):
    """Sonagli: tre colpetti ravvicinati di campanellini."""
    for k in range(3):
        n = int(0.11 * SR)
        out = [0.0] * n
        for f in (2350, 2960, 3520, 4430, 5270):
            ff = f * random.uniform(0.985, 1.015)
            ph = random.random() * 6.28
            for i in range(n):
                out[i] += math.sin(2 * math.pi * ff * i / SR + ph) * math.exp(-i / (0.035 * SR)) / 5
        add(t + k * 0.017, out, gain * (1.0 - 0.25 * k))


def bell(t, f, gain):
    n = int(0.9 * SR)
    add(t, [sum(a * math.sin(2 * math.pi * f * r * i / SR) * math.exp(-i / (d * SR))
                for r, a, d in ((1, 1.0, 0.35), (2.76, 0.4, 0.16), (5.4, 0.18, 0.07))) for i in range(n)], gain)


# melodia: (nota, durata in battiti)
OPEN = [('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('E5', 1), ('E5', 2),
        ('E5', 1), ('G5', 1), ('C5', 1.5), ('D5', 0.5), ('E5', 4)]
END = [('F5', 1), ('F5', 1), ('F5', 1.5), ('F5', 0.5),
       ('F5', 1), ('E5', 1), ('E5', 1), ('E5', 0.5), ('E5', 0.5),
       ('G5', 1), ('G5', 1), ('F5', 1), ('D5', 1), ('C5', 4)]
CHORDS = ['C', 'C', 'C', 'C', 'F', 'C', 'G7', 'C']
VOICING = {'C': (['E4', 'G4', 'C5'], ('C3', 'G2')),
           'F': (['F4', 'A4', 'C5'], ('F2', 'C3')),
           'G7': (['F4', 'G4', 'B4'], ('G2', 'D3'))}

pos = 0.0
for note, beats in OPEN + END:
    t = pos * BEAT
    # l'ultima croma di una coppia cade sul terzo terzo del battito (andamento saltellante)
    if beats == 0.5 and (pos % 1) == 0.5:
        t += BEAT / 6
    dur = beats * BEAT
    mandolin(t, freq(note), dur, 0.34)
    accordion(t, freq(note) / 2, dur * 0.92, 0.11)
    pos += beats
assert pos == 32, pos

for bar, name in enumerate(CHORDS):
    tones, roots = VOICING[name]
    for b in range(4):
        t = (bar * 4 + b) * BEAT
        if b % 2 == 0:
            bass(t, freq(roots[(b // 2) % 2]), 0.42)
        kick(t, 0.5 if b % 2 == 0 else 0.3)
        for tone in tones:                      # accordo in levare
            accordion(t + BEAT * 2 / 3, freq(tone), BEAT * 0.28, 0.085)
        for k, g in enumerate((0.5, 0.2, 0.32)):  # tamburello a terzine, come in 6/8
            tambourine(t + k * BEAT / 3, g)
        sleigh(t, 0.085)
        sleigh(t + BEAT / 2, 0.05)

# coda: accordo finale con campanella
for tone in ['C4', 'E4', 'G4', 'C5']:
    accordion(32 * BEAT, freq(tone), 0.55, 0.1)
bass(32 * BEAT, freq('C3'), 0.4)
bell(28 * BEAT, freq('C6'), 0.14)
bell(0.0, freq('E6'), 0.12)

# riverbero leggero
dry = mix[:]
for delay, g in ((0.043, 0.16), (0.071, 0.11), (0.113, 0.07)):
    d = int(delay * SR)
    for i in range(d, len(mix)):
        mix[i] += dry[i - d] * g

peak = max(abs(v) for v in mix)
pcm = array.array('h', (int(math.tanh(1.25 * v / peak) / math.tanh(1.25) * 0.89 * 32767) for v in mix))
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print('scritto', sys.argv[1], round(len(pcm) / SR, 2), 's, battito', round(BEAT, 4))
