---
name: ricerca-materiale
description: Cerca e seleziona immagini e video per realizzare i video del piano settimanale, riutilizzando prima il materiale già disponibile (girato del cliente in input/, media già usati in ricerca/) e poi stock con licenza commerciale verificata. Registra ogni fonte e licenza in fonti.md e segnala quando il materiale adatto non esiste. Usare dopo l'approvazione del piano settimanale e prima del montaggio, o quando si chiede "cerca immagini/video per…", "trova materiale per…", "abbiamo già qualcosa su…".
---

# Ricerca materiale

Obiettivo: per ogni video del piano trovare il materiale visivo che meglio permette di montarlo, **con licenza sicura** e **senza sprecare ciò che già abbiamo**.

## Input
- `report/piano_settimana_<data>.md` (colonna "Materiale visivo necessario", mood, hook, ruolo funnel).
- `assets/brand.md` (regole del cliente: **niente pacchetti/prezzi**, viaggi su misura, anche più regioni nello stesso video).

## Ordine di ricerca (rispettarlo)
1. **Girato del cliente** in `input/`: sempre la prima scelta (è autentico e unico).
2. **Archivio riutilizzabile**: `ricerca/` e `report/registro_media.md` (cosa è già stato usato, dove, quando). Riutilizzare è incoraggiato, ma:
   - non riusare la stessa clip come **hook** (primi 2 s) nello stesso mese;
   - non ripetere la stessa clip nello stesso video o in due video consecutivi;
   - variare ritaglio, ordine, velocità, testo e musica per farla sembrare nuova;
   - annotare ogni riuso nel registro.
3. **Stock con licenza commerciale**: Pexels, Pixabay, Unsplash e simili, solo se la licenza consente uso commerciale sui social e non richiede attribuzione impossibile da dare. Verificare la licenza **sulla pagina del singolo file** al momento del download.
4. **Se non c'è nulla di adatto**: dirlo e proporre alternative (altra scena, altro luogo, richiesta di girato al cliente). Non forzare e non usare materiale di cui non si conosce la licenza.

## Come scaricare (CLI prima, Chrome se bloccato)
1. Provare `curl` con User-Agent normale sulla pagina/CDN del file.
2. Se il sito risponde **403** (Pexels, Pixabay, Unsplash spesso bloccano i client automatici), usare **Chrome**: caricare gli strumenti `mcp__claude-in-chrome__*` con ToolSearch, aprire la pagina del file, leggere la licenza sulla pagina, ricavare l'URL del file (`javascript_tool` su `<video src>` / `read_network_requests`) e scaricarlo con `curl` indicando `Referer`, oppure usare il download del browser e poi copiare il file da Downloads in `ricerca/<video>/` (mai modificare l'originale).
   Metodo collaudato su Pexels: aprire con Chrome una pagina pexels.com, poi con `javascript_tool` eseguire `fetch('/search/videos/<query>/?orientation=portrait')` e `fetch('/video/<slug>-<id>/')` nella stessa pagina per leggere **descrizione, tag e licenza** (filtrare con regex su `venice|...`); poi scaricare con `curl -L -A "Mozilla/5.0" https://www.pexels.com/download/video/<id>/`. Non fidarsi del titolo: controllare luogo e miniatura (es. "vaporetto" restituiva traghetti di Istanbul).
3. Dopo il download verificare con `ffprobe` che il file sia un video valido (un file di pochi KB è una pagina di errore: eliminarlo).

## Cosa cercare (criteri)
Ricetta completa in `assets/procedimento_video.md`. Preferire clip **verticali e vivide** (tramonto, alba, luce dorata, colori, movimento): sono ciò che fa restare l'utente. Vincolante: `assets/stile_nativo.md`. In sintesi: **luogo verificato** (se non si sa dove è girato, non va in un video che lo nomina), **vita reale** (persone di spalle, mani, cibo, treni, bar, mercati, bucato, scooter) più che panoramiche perfette, clip con movimento naturale, luce non artificiale. Evitare la sequenza di cartoline simmetriche da stock. Per l'hook cercare l'immagine che permette un contrasto o un dettaglio concreto.
- **Autenticità italiana credibile**: luoghi riconoscibili ma non da cartolina banale; vita reale (mercati, piazze, tavole, mani che cucinano, borghi, mare) prima dei monumenti affollati.
- **Verticale o ritagliabile in 9:16** senza perdere il soggetto; risoluzione almeno 1080p, stabile, senza watermark.
- **Coerenza geografica**: non attribuire a un luogo un video girato altrove. Se un clip è generico, non dichiarare il luogo nel testo.
- **No persone riconoscibili in primo piano** senza liberatoria nota (lo stock con model release va bene; altrimenti evitare).
- **No loghi/marchi di terzi** in evidenza, no contenuti con musica incorporata di terzi.
- **Mix per video multi-regione**: scegliere 1 clip forte per regione + un filo conduttore (stessa luce, stesso colore, stessa emozione) per rendere coerente il montaggio.
- Per le parole chiave di ricerca usare l'inglese (es. "Venice canal sunrise", "Tuscany hills drone", "Amalfi coast lemon", "Italian grandmother pasta").

## Output
Per ogni video creare `ricerca/<data>_<nome_video>/` con:
- i file selezionati (nomi chiari: `01_venezia_alba.mp4`);
- `fonti.md` con una riga per file: nome file, tipo (cliente/archivio/stock), URL, autore, **licenza**, data download, dove viene usato nel video, note (es. "ritagliare a destra");
- una **lista scene** ordinata (hook, sviluppo, finale) con la durata prevista per clip.

Aggiornare `report/registro_media.md` (tabella: file, fonte, video in cui è usato, data, ruolo es. hook/b-roll).

## Report finale all'utente
- Cosa è stato trovato per ciascun video, cosa è stato **riutilizzato**, cosa è nuovo.
- **Lacune**: scene che mancano e cosa chiedere al cliente.
- Dubbi di licenza, da risolvere prima del montaggio.

## Regole
- Non scaricare né usare nulla senza aver letto la licenza; in dubbio, **non usare**.
- Non modificare i file in `input/`: lavorare su copie in `ricerca/`.
- Non inviare materiale del cliente a servizi esterni.
- Non inserire nei video pacchetti, prezzi o offerte (vedi `assets/brand.md`).
