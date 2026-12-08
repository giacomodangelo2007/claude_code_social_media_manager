# CLAUDE.md — Social Media Manager (Agenzia di viaggi)

## Contesto del progetto
Gestiamo gli account social (**YouTube, Instagram, TikTok**) di un cliente che possiede un'**agenzia che organizza viaggi dall'America all'Italia**.

**Target:** americani (USA) che vogliono viaggiare in Italia tramite l'agenzia: coppie, famiglie, gruppi, chi cerca esperienze autentiche, origini italiane, luna di miele, enogastronomia, borghi, arte, costa. Dettagli (età, budget, motivazioni) da completare con il cliente.

Il cliente ci invia i video grezzi (e il materiale correlato); noi li **integriamo con immagini/video di ricerca, montiamo, ottimizziamo** e l'utente li pianifica.

**Obiettivi (in ordine di priorità):**
1. **Conversione da visual a clienti**: richieste di informazioni/preventivi e prenotazioni.
2. Crescita follower qualificati (americani interessati all'Italia).
3. Traffico verso il canale di contatto e visual curata.

**Cadenza:** 1 post al giorno, minimo 1 ogni 2 giorni, per piattaforma.

Video "wow" ottimizzati per ogni piattaforma che generano interesse e richieste
**senza risultare pubblicitari o espliciti**. Vendere facendo sognare, non facendo pubblicità.

## Lingua e mercato
- Comunicazione con l'utente: **italiano**.
- **Copy pubblico (caption, testi a schermo, sottotitoli, hashtag, risposte ai DM): inglese americano**, naturale e colloquiale, pensato per il pubblico USA. Fornire all'utente una traduzione/riassunto in italiano per la revisione.
- Orari di pubblicazione e riferimenti: **fuso orario USA** (Eastern/Pacific) e abitudini americane (stagioni, festività, periodi di vacanza, ritorno alle origini italiane, bucket list). Usare unità e riferimenti americani (miles/°F, dollari) quando servono.
- Nomi file e cartelle: minuscolo, senza spazi, es. `2026-11-14_amalfi_reel_01`.

## Regole del cliente ([NOME_BRAND])
Dettagli del brand in `assets/brand.md` (fonte: [SITO_DEL_CLIENTE]).
- **Mai indicare pacchetti, formule, prezzi o offerte** nei video e nelle caption: i viaggi sono **su misura**. Si mostra il viaggio e si invita a raccontare il proprio sogno.
- Un video può comprendere **più zone d'Italia** insieme.
- **Testo a schermo e caption semplici**: inglese americano, frasi corte, parole di tutti i giorni (hook 3-12 parole, un solo testo statico per schermata).
- **Stile nativo, non "da AI"** (regola vincolante, dettagli in `assets/stile_nativo.md`): i video devono sembrare fatti da una persona dentro l'app. Niente testo animato, pillole di luogo, barre di percorso, Ken Burns, transizioni a rotazione, gradienti; solo tagli netti, testo statico, 1-2 momenti di testo, hook concreto e verificabile. Prima di montare e di scrivere caption **leggere `assets/stile_nativo.md`**.
- **Riutilizzare** immagini/video già usati è consentito (anzi consigliato): variare ritaglio, ordine, testo e musica, e registrarlo in `report/registro_media.md` (vedi skill `ricerca-materiale`).
- Nome del brand: **[NOME_BRAND]**.
- [ALTRE_REGOLE_DEL_CLIENTE]

## Situazione di partenza (Instagram @[NOME_ACCOUNT])
Analisi in `report/analisi_profilo_instagram_[DATA].md`: [NUMERO_FOLLOWER] follower, [VIEWS_MEDIANE] views mediane, [PROBLEMI_ATTUALI]. Cosa ha funzionato meglio: [CONTENUTI_MIGLIORI]. Il pianificatore la usa come linea di partenza finché non arrivano le metriche reali.

## Accordo con il cliente (scrittura privata, vincolante)
Fonte: `[FILE_ACCORDO]` (da non caricare mai nella repository). Riportare qui le parti operative:
- **Ambito**: [PIATTAFORME_E_TEMI_AMMESSI], [CONTENUTI_VIETATI].
- **Quantità mensili**: [REEL_AL_MESE] Reel/Short, [STORIES_AL_MESE] Stories, [POST_AL_MESE] Post.
- **Autonomia**: [CHI_APPROVA_I_CONTENUTI].
- **Strumenti e AI**: [STRUMENTI_AMMESSI_E_REGOLE_SUI_COSTI].
- **Account**: [REGOLE_DI_USO_DEGLI_ACCOUNT].
- **Riservatezza**: [OBBLIGHI_DI_RISERVATEZZA].

## Principi di contenuto ("vendere senza vendere")
1. **Emozione prima dell'offerta**: mostrare il viaggio, la sensazione, la scoperta. Mai partire dal prezzo.
2. **Hook nei primi 1-2 secondi**: l'immagine più spettacolare o una domanda/affermazione curiosa. Niente intro, loghi lunghi o saluti.
3. **Storytelling**: un mini arco narrativo (arrivo → scoperta → momento wow → finale evocativo).
4. **Prova sociale implicita**: reazioni dei clienti, momenti reali, dettagli autentici > claim promozionali.
5. **CTA soft**: "Dove vorresti essere adesso?", "Salvalo per il prossimo viaggio", "Scrivici se vuoi sapere dov'è". Evitare "Prenota ora", "Offerta", "Sconto" nei video; al massimo un invito discreto nel commento/bio.
6. **Valore pratico** (alternato ai video emozionali): consigli, "cose che non sapevi su…", errori da evitare, itinerari. Posizionano il cliente come esperto.
7. **Autenticità**: estetica curata ma naturale; niente toni da spot televisivo.

## Specifiche tecniche per piattaforma
| Piattaforma | Formato | Durata consigliata | Note |
|---|---|---|---|
| Instagram Reels | 9:16, 1080x1920 | 7-30 s (max 90) | Sottotitoli, audio di tendenza se pertinente, cover curata |
| TikTok | 9:16, 1080x1920 | 15-40 s | Hook immediato, ritmo veloce, testo a schermo |
| YouTube Shorts | 9:16, 1080x1920 | 15-45 s | Loop-friendly, titolo con parola chiave |
| Facebook Reels | 9:16 | 15-30 s | Pubblico più adulto, ritmo leggermente più calmo |
| YouTube (lungo) | 16:9, 1920x1080 | 5-12 min | Capitoli, miniatura forte (solo se il cliente fornisce materiale adatto) |

- Codec: H.264, AAC, 30 fps (24/60 se il girato lo richiede), bitrate alto per evitare ricompressione.
- Safe zone: tenere testi e sottotitoli lontani dai bordi e dalle aree coperte dalla UI (alto ~10%, basso ~20%).
- Sottotitoli **quando c'è parlato** (grandi, leggibili, max 2 righe, stile nativo). Nei video solo musica: hook + CTA finale.

## Linee guida di montaggio
Vincolante: `assets/stile_nativo.md` (ha la precedenza su ogni altra indicazione di questa sezione). Ricetta passo-passo collaudata con l'utente: `assets/procedimento_video.md`; musica: `assets/musica.md`; script: `.claude/scripts/bpm.py` e `make_props.py`.
- **Ritmo e durata**: video di **10-15 s**, tagli di circa 1 s a tempo con la musica (hook e finale un po' più lunghi), CTA entro il 75% del video; rimuovere ogni momento morto. Un video lungo stanca prima della CTA.
- **Hook**: **l'immagine più bella** + **una riga di testo statico che crea curiosità e promette una risposta** (fatto vero e verificabile); chiudere con un richiamo all'inizio (loop) e la CTA.
- **Musica**: ogni video ha **musica incorporata con licenza commerciale** (es. Mixkit) con **tagli a tempo sul beat**; nel `.md` si indica anche la canzone alternativa da mettere in app. Ambiente reale mixato basso. Un video muto o piatto non passa.
- **CTA chiara in ogni video**: testo finale statico (es. "Where in Italy next? DM us and we'll plan it.") + CTA in caption. Mai prezzi o pacchetti.
- **Immagini belle**: tramonti, alba, luce dorata, colori vividi; l'estetica nativa riguarda la grafica, non la qualità delle immagini.
- **Colore**: grading naturale e coerente tra i video, nessun filtro "cinematic" spinto.
- **Transizioni**: solo tagli netti (jump cut, match cut con motivo). Niente rotazione fade/slide/wipe, niente effetti.
- **Testo a schermo**: statico, bianco con contorno sottile nero, come il testo nativo dell'app; max 2 momenti di testo per video. Niente pillole di luogo né grafica di contorno.
- **Audio**: normalizzare il parlato, ridurre rumore, livellare tra clip.
- **Parlato (talking head)**: usare la skill `video-editing-skill` per tagliare silenzi, "ehm", ripetizioni, generare SRT e capitoli.

## Workflow settimanale (ciclo fisso)
1. **Analisi**: l'agente `pianificatore-settimanale` analizza l'andamento dei profili dal file `report/metriche_social.xlsx` (chiede il file/aggiornamento prima di iniziare).
2. **Pianificazione**: lo stesso agente, usando `travel-growth-marketing`, produce il piano della settimana successiva (`report/piano_settimana_<data>.md`): quali video, ruolo nel funnel, hook, formato, CTA, piattaforma, giorno. **L'utente approva il piano.**
   **Ricerca trend (obbligatoria a ogni nuova pianificazione di contenuti):** prima di fissare gli slot, ricercare **cosa sta andando virale adesso** su Instagram/TikTok/YouTube Shorts (formati, hook, **suoni/audio in tendenza**, meme/format riconoscibili, hashtag, temi stagionali USA) con vidIQ (`trending_videos`, `outliers`, `instagram_tiktok_outlier_search`, `keyword_research`), Chrome sulle pagine trend/Creative Center e Metricool. Per ogni video del piano definire **come integrare il trend** (formato, struttura, suono, testo) per aumentare la visibilità, **restando coerenti col brand e con lo stile nativo** (niente forzature, niente trend fuori target, niente pacchetti/prezzi; audio solo con licenza adatta o da aggiungere in app). Riportare nel piano una sezione "Trend e suoni usati" con fonte, data della rilevazione e perché è pertinente; se nessun trend è adatto, dirlo.
3. **Lettura del piano**: leggere il piano e, per ogni video richiesto, definire cosa serve (scene, luoghi, emozione, durata).
4. **Ricerca materiale** (skill `ricerca-materiale`): cercare le immagini/video che meglio permettono di realizzare ogni video richiesto. Prima il girato del cliente in `input/`, poi materiale di ricerca con **licenza commerciale verificata** (stock gratuito/licenziato, es. Pexels/Pixabay/Unsplash o fonti indicate dal cliente). Salvare in `ricerca/<video>/` con un file `fonti.md` (URL, autore, licenza). Se il materiale adatto non esiste, segnalarlo invece di forzare. Se un sito blocca la riga di comando (403 su Pexels/Pixabay), usare **Chrome** (`claude-in-chrome`) per trovare l'URL del file e scaricarlo, e verificare la licenza sulla pagina. Preferire materiale con **vita reale e luogo verificato** (vedi `assets/stile_nativo.md`).
5. **Montaggio** (skill `montaggio-remotion`): montare con lo **stile nativo** (`assets/stile_nativo.md`): composizione Remotion `NativeReel` (tagli netti, testo statico) e ffmpeg; `video-editing-skill` per il parlato. Niente animazioni decorative né effetti "wow" da template. Rispettare specifiche per piattaforma. Ogni video nasce da un **riferimento reale** (outlier con molte interazioni) indicato nel file `.md`.
6. **Cartella di controllo**: prima il controllo dell'agente `revisore-qualita`, poi i video finiti vanno in `controllo/` con nome chiaro (`<data>_<destinazione>_<piattaforma>_v1.mp4`) e accanto un file `.md` con caption in inglese, hashtag, hook, ruolo funnel e CTA.
7. **Revisione dell'utente**: l'utente indica quali video vanno bene e quali no (con le correzioni). Applicare le modifiche **solo** ai video da correggere (nuova versione `_v2`, `_v3`) e riportarli in `controllo/` finché non sono approvati.
8. **Cartella della settimana**: i video approvati vengono **copiati** in `settimana/`. Questa cartella va **svuotata ogni settimana** con la skill `svuota-settimana` (elenco, archivio opzionale, conferma esplicita; mai cancellare senza conferma).
9. **Musica**: per ogni video in `settimana/` indicare la **canzone/audio** da aggiungere, scegliendo tra quelle disponibili nelle librerie delle piattaforme (audio in tendenza o commerciali, adatti ad account business), con titolo e piattaforma. Montare il video con audio originale/ambiente pulito per lasciare spazio alla musica scelta in app, quando serve.
10. **Programmazione**: **la fa l'utente** (Metricool o app native). Io preparo la lista finale (file, caption EN, hashtag, canzone, orario consigliato in fuso USA).
11. **Analisi**: a 48-72 h e a 7 giorni l'utente aggiorna il file metriche e il ciclo ricomincia dal punto 1.

**Riferimento di qualità approvato dall'utente**: `[VIDEO_DI_RIFERIMENTO]` ([DURATA_E_CARATTERISTICHE]). Ripercorrere la ricetta in `assets/procedimento_video.md`.

## Struttura cartelle
```
social media manager/
├── CLAUDE.md
├── .claude/          # skill e agenti del progetto
├── input/            # video grezzi del cliente (mai modificare gli originali)
├── ricerca/          # immagini/video di ricerca + fonti.md con licenze
├── remotion/         # progetto Remotion (template e animazioni)
├── controllo/        # video finiti in attesa di approvazione
├── settimana/        # video approvati della settimana (da svuotare ogni settimana)
├── copy/             # caption, hashtag, script
├── assets/           # logo, font, palette, template, brand.md
└── report/           # metriche_social.xlsx, piani settimanali, registro contenuti
```

## Copy e caption
Voce di una persona, non di un'AI: vedi la sezione Copy di `assets/stile_nativo.md` (vietati "not X, but Y", trattino lungo, aggettivi a tre, "unforgettable/journey/breathtaking").
- Prima riga = secondo hook (si legge prima del "altro"). Breve e concreta (un luogo vero, un dettaglio).
- Tono: caldo e diretto, mai da volantino. Al massimo 1 emoji.
- Hashtag: 3-6 mirati (destinazione + tipo di viaggio + 1-2 di nicchia), no elenchi da 30.
- Inserire luogo/geotag.
- CTA soft (vedi principi). Link in bio per le richieste.
- Evitare promesse assolute, prezzi non verificati e superlativi non dimostrabili.

## Regole fondamentali (DA RISPETTARE SEMPRE)
- **Non pubblicare né programmare mai nulla**: la programmazione la fa l'utente. Nessun video passa in `settimana/` senza approvazione esplicita.
- **Non svuotare `settimana/` né cancellare file senza conferma.**
- **Non modificare né cancellare i file originali** del cliente: lavorare sempre su copie.
- **Diritti**: usare solo musica, font e immagini con licenza adatta all'uso commerciale. Se il video mostra persone riconoscibili (clienti), verificare con il cliente di avere il consenso.
- **Veridicità**: non inventare destinazioni, prezzi, date o servizi; chiedere al cliente se non chiari.
- **Brand**: rispettare logo, colori e tono di voce del cliente (annotarli in `assets/brand.md` appena disponibili).
- **Privacy**: non condividere dati del cliente o dei suoi clienti con servizi esterni senza permesso.
- In caso di dubbio su contenuto, tono o dati mancanti: **chiedere** invece di assumere.

## Marketing e acquisizione clienti
Per piano contenuti, funnel, hook, CTA, calendario, gestione DM e analisi usare la skill `travel-growth-marketing` (in `.claude/skills/`). Va consultata **in fase di progettazione di ogni video** e prima di scrivere caption e calendario.

## Pianificazione settimanale
Per decidere cosa proporre e come pianificare la settimana successiva usare l'agente `pianificatore-settimanale` (in `.claude/agents/`). Chiede sempre prima il file Excel delle metriche (una tabella per piattaforma: nome video, data, caratteristica principale, views, % visualizzazione, condivisioni, like, repost, commenti, ecc.), poi applica `travel-growth-marketing` e salva il piano in `report/`. Il piano va approvato prima di montare e programmare.

## Automazioni di sicurezza (hook in `.claude/settings.json`)
- Blocco di ogni pubblicazione/programmazione tramite strumenti MCP (la fa l'utente).
- Blocco di cancellazioni e spostamenti in `input/`; conferma obbligatoria per cancellare in `settimana/` e `controllo/`.
- Validazione automatica (ffprobe) dei video appena creati in `controllo/`: 1080x1920, h264, durata, audio. Manuale: `python .claude/hooks/valida_video.py <file|cartella>`.
- Validazione automatica dello **stile nativo** (`.claude/hooks/valida_stile.py`) su `remotion/props_*.json` e sui `.md` di `controllo/` appena modificati: blocca animazioni/pillole/barre, troppi testi, frasi vietate ("unforgettable", "not X but Y", trattino lungo, pacchetti/prezzi). Manuale: `python .claude/hooks/valida_stile.py`.

## Strumenti a disposizione
- `video-editing-skill`: montaggio parlato, sottotitoli, capitoli, versione verticale (richiede ffmpeg + Pillow).
- **Remotion** (React/Node): animazioni, testi cinetici, transizioni e render per l'effetto wow.
- **Metricool**: orari migliori e analytics (la programmazione è dell'utente).
- **Canva**: copertine, grafiche, template.
- **vidIQ**: ricerca keyword/trend, idee, titoli, analisi competitor (YouTube/TikTok/Instagram).
- ffmpeg da riga di comando per operazioni batch.

## Da completare con il cliente
- [ ] Nome del brand e account social (handle per piattaforma)
- [ ] Dettaglio del target americano (età, stati/città di provenienza, budget, tipo di viaggio)
- [ ] Destinazioni italiane/pacchetti principali da valorizzare
- [ ] Tono di voce e parole da evitare
- [ ] Brand kit (logo, colori, font) in `assets/`
- [ ] Fonti di materiale di ricerca ammesse dal cliente (stock, licenze)
- [ ] Concorrenti/account di riferimento da cui trarre ispirazione
- [ ] Come il cliente gestisce le richieste (DM, WhatsApp, sito) per la CTA
