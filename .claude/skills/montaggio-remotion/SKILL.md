---
name: montaggio-remotion
description: Monta i video verticali per YouTube Shorts, Instagram e TikTok in stile "nativo" (tagli netti, testo statico, aspetto da editor dell'app, non da template/AI) usando Remotion (composizione NativeReel) e ffmpeg, partendo dal materiale selezionato in ricerca/. Applica specifiche tecniche, safe zone e regole del cliente (niente pacchetti, viaggi su misura, anche multi-regione). Usare dopo ricerca-materiale per produrre i video in controllo/, o quando si chiede "monta", "crea il reel", "applica le modifiche al video".
---

# Montaggio in stile nativo

**Prima di tutto leggere `assets/procedimento_video.md` (ricetta collaudata) e `assets/stile_nativo.md`**: è vincolante. Un video che sembra un template (testo che salta, pillole di luogo, zoom su ogni clip, transizioni a rotazione) è da rifare.

Il progetto Remotion è in `remotion/`. Composizione da usare: **`NativeReel`** (tagli netti, testo statico). `TravelReel` è il vecchio template animato: **non usarla**. Render: `npx remotion render NativeReel out/<nome>.mp4 --props=<file.json>` (a volte supera i 2 minuti: lanciarlo in background con log su file e attendere la notifica).

## Prima di montare
1. Leggere piano (`report/piano_settimana_<data>.md`), `ricerca/<video>/fonti.md`, `assets/brand.md`, `assets/stile_nativo.md`.
2. Fissare: ruolo funnel, **formato di hook** (contrasto / distanza / checklist / POV / suono), l'**outlier di riferimento** a cui ispirarsi, lista scene con durate irregolari, canzone/mood da scegliere in app.
3. Verificare che **ogni fatto del testo sia vero** (distanze, numeri, luoghi). Se non verificabile, riscrivere l'hook.
4. Per i video con parlato usare prima `video-editing-skill`.

## Cosa è vietato (segnali "AI")
Testo animato (pop/molla/slide), pillole o etichette di luogo, barre di percorso, Ken Burns su ogni clip, rotazione fade/slide/wipe, gradienti scuri, riquadri d'accento, un testo per ogni scena, durate tutte uguali, frasi da brochure. Il validatore `.claude/hooks/valida_stile.py` blocca i casi tecnici (campi dei props), ma il giudizio estetico spetta a chi monta e al revisore.

## Struttura di un video
- **0-2 s**: prima clip + hook (una riga, testo statico, in alto-centro). Zero intro e zero logo.
- **Sviluppo**: 5-8 tagli netti da 1,2-3 s, **irregolari**, a tempo con la musica scelta; alternare dettaglio / persone / movimento / panorama.
- **Testi: 2 in tutto**: hook (inizio) + **CTA chiara** (ultimo taglio, 2,5-3 s, es. "Where in Italy next? DM us and we'll plan it."). La CTA si ripete in caption.
- **Chiusura**: ultima clip che richiama la prima (loop).
- Durata **10-15 s** su tutte le piattaforme (il validatore accetta 9-18 s): tagli di circa 1 s a tempo, CTA entro il 75% del video. Più lungo stanca prima della CTA.

## Strumenti pronti
- `python -I .claude/scripts/bpm.py traccia.mp3`: battito e primo battito.
- `python -I .claude/scripts/make_props.py spec.json > remotion/props_<data>.json`: tagli a tempo, hook e CTA (vedi docstring).
- Musica: `assets/musica.md`.

## Props di `NativeReel` (`remotion/src/schema.ts`)
```json
{
  "clips": [
    {"src": "07_venezia_ponte.mp4", "start": 1.5, "seconds": 2.4},
    {"src": "03_toscana_campi.mp4", "start": 46, "seconds": 1.6}
  ],
  "texts": [
    {"text": "It's just a bridge in Venice.", "from": 0, "to": 3.2, "y": 0.34},
    {"text": "Which one first?", "from": 11.5, "to": 14.5, "y": 0.34}
  ],
  "grain": 0.03,
  "music": {"src": "music_tears_of_joy.mp3", "start": 0.245, "volume": 0.85}
}
```
- `start`: secondo di partenza nella clip sorgente (si ritaglia nel render, non serve tagliare con ffmpeg).
- `texts`: max 2, `y` = posizione verticale come frazione dell'altezza (0.25-0.45; mai nel 20% in basso né nel 10% in alto).
- `volume` di ogni clip = audio originale (0.3-0.35 sotto la musica, 0 se non ha audio). Niente campi di animazione: non esistono apposta.
- Scegliere le **immagini più belle** (tramonto, alba, luce dorata, colori) per hook e finale; verificare che `start+seconds` non superi la durata della clip.

## Specifiche tecniche
- 1080x1920, 30 fps, H.264 + AAC. Safe zone: alto ~10%, basso ~20%, lati ≥ 6%.
- **Audio**: musica incorporata con licenza commerciale (Mixkit/simili) + ambiente reale basso. Stimare i BPM (autocorrelazione dell'energia con ffmpeg), trovare il primo battito e tagliare a multipli del battito. Indicare nel `.md` anche la canzone alternativa da usare in app.
- Color: naturale, coerente nei video della settimana.

## Output
1. Render in `remotion/out/` → aggiungere traccia silenziosa se serve → `python .claude/hooks/valida_video.py <file>` e `python .claude/hooks/valida_stile.py` → copiare in `controllo/` come `<data>_<tema>_<piattaforma>_v1.mp4`.
2. Accanto il `.md`: caption EN (voce di una persona, regole in `stile_nativo.md`) + traduzione IT, hashtag 3-5, hook e formato, **outlier di riferimento**, ruolo funnel, CTA, canzone suggerita, fonti.
3. Guardare almeno 6 fotogrammi (ffmpeg → Read) prima di chiamare l'agente `revisore-qualita`.
4. Dopo il feedback: modificare **solo** i video da correggere (`_v2`, `_v3`).

## Regole
- Mai modificare i file in `input/`; lavorare su copie.
- Non programmare né pubblicare nulla (lo fa l'utente).
- Se manca materiale adatto o verificato, dirlo invece di riempire con roba generica.
