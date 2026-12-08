# Procedimento collaudato per fare un video (video "[VIDEO_DI_RIFERIMENTO]", approvato dall'utente il 2026-11-14)

Risultato di 3 iterazioni con feedback reale dell'utente. Seguire in ordine. Regole di stile: `assets/stile_nativo.md`.

## Cosa ha insegnato il feedback (in ordine)
1. v1 con animazioni, pillole di luogo, frasi da brochure → "sembra fatto da un'AI".
2. v1 "nativa" ma spenta (pioggia, solo ambiente, nessuna CTA) → "non mi attira per nulla". Nativo ≠ spento.
3. v2 con immagini vivide, hook con curiosità, musica a tempo, CTA, 17 s → "mi piace di più, ma mi stancherei prima della CTA".
4. v3 di 12 s, tagli da ~1 s, CTA a 9,7 s → "mi piace". **Questa è la ricetta di riferimento.**

## Ricetta (ripetibile)
1. **Piano e riferimenti**: slot dal piano settimanale; scegliere 1-3 outlier reali (vidIQ `instagram_tiktok_outlier_search`, preferendo account piccoli con tante views) e il formato di hook.
2. **Hook**: una riga di testo statico, fatto **vero e verificabile** (cercare conferma con WebSearch; se non si conferma, riformulare), che crea curiosità e che il video risolve. Max ~9 parole.
3. **Materiale** (skill `ricerca-materiale`): clip **verticali, vivide** (tramonto, alba, colori, movimento, luce dorata), con luogo verificato dalla descrizione/tag. 8-10 clip diverse, mai la stessa due volte (tranne il loop finale). Niente volti riconoscibili vicini alla camera. Scartare e annotare ciò che è di un altro luogo.
4. **Musica**: traccia con licenza commerciale (Mixkit, vedi `assets/musica.md`). `python -I .claude/scripts/bpm.py traccia.mp3` → battito e primo battito. Mettere la traccia in `remotion/public/`.
5. **Montaggio a tempo**: scrivere uno `spec.json` e `python -I .claude/scripts/make_props.py spec.json > remotion/props_<data>.json`. Struttura: hook 4 battiti (circa 1,9 s), poi tagli da **2 battiti (circa 1 s)**, ultimo taglio 5 battiti con la **CTA**, ritorno alla clip dell'hook (loop). Totale **10-15 s**. Verificare che `start + seconds` non superi la durata della clip (`ffprobe`).
6. **Render** in background con log su file: `cd remotion && npx remotion render NativeReel out/<nome>_v1.mp4 --props=props_<data>.json --codec=h264 --crf=16 > render.log 2>&1` (dura 2-4 minuti con clip 4K: normalizzare prima le clip 4K a 1080 con ffmpeg).
7. **Controlli**: `valida_video.py` e `valida_stile.py`; estrarre 8-12 fotogrammi con ffmpeg e guardarli (hook a piena risoluzione); `volumedetect` per l'audio.
8. **Revisore** (`revisore-qualita`), applicare le correzioni, ripetere fino a PASS.
9. **`.md` accanto al video**: hook e formato, outlier con URL, musica incorporata + alternativa in app, caption (voce umana, 1 sola CTA), traduzione IT, fatti da verificare, fonti.
10. Mostrare all'utente in `controllo/`; solo dopo l'approvazione esplicita copiare in `settimana/`.

## Lezioni tecniche
- **Pexels**: la ricerca da curl dà 403, ma `https://www.pexels.com/download/video/<id>/` si scarica con curl. Per cercare e leggere descrizione/tag usare **Chrome** (`fetch` dentro la pagina, vedi skill `ricerca-materiale`). Il campo "location" di Pexels è il paese dell'autore, non il luogo di ripresa.
- **Falsi luoghi**: cercando "vaporetto" sono uscite clip di traghetti di Istanbul. Verificare sempre il luogo.
- Remotion: `--props=` vuole un percorso a un file JSON esistente; i render lunghi vanno in background; `zod` dà un avviso di versione che non blocca.
- Tagli a tempo: durate multiple del battito; `music.start` = primo battito; dissolvenza musica negli ultimi 0,8 s.
- Il revisore ha trovato problemi veri ogni volta (volti riconoscibili, fatti assoluti, testo poco leggibile): non saltarlo.
