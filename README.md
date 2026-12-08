# Claude Code social media manager

Configurazione di Claude Code (istruzioni, agenti, skill, hook, script) e progetto Remotion per produrre video verticali per un'agenzia di viaggi dall'America all'Italia.

Questa è una versione **pubblica e anonima**: i dati del cliente sono sostituiti da segnaposto tra parentesi quadre.

## Cosa compilare

Cerca nel progetto il testo tra parentesi quadre in maiuscolo, per esempio `[NOME_BRAND]`.

| Dove | Cosa metterci |
|---|---|
| Ovunque: `[NOME_BRAND]` | Nome dell'azienda |
| `assets/brand.md` | Descrizione del brand, pubblico, tono di voce, canali, brand kit |
| `CLAUDE.md`, "Regole del cliente" | Sito e regole particolari del cliente |
| `CLAUDE.md`, "Situazione di partenza" | Numeri attuali del profilo social |
| `CLAUDE.md`, "Accordo con il cliente" | Parti operative del contratto |
| `.claude/hooks/valida_stile.py`: `[slogan del cliente]` | Slogan da vietare nei video, in minuscolo |
| `assets/`, `CLAUDE.md`: `[VIDEO_DI_RIFERIMENTO]` | Un video approvato da usare come modello |
| `remotion/src/theme.ts` | Colori e font del brand |

## Cartelle da creare in locale

Non sono nella repository (vedi `.gitignore`): `input/`, `ricerca/`, `controllo/`, `settimana/`, `copy/`, `report/`, `remotion/public/`.

In `remotion/public/` servono i tuoi media, compreso un `placeholder.jpg` per l'anteprima.

## Requisiti

Node.js, Python 3, ffmpeg. Poi:

```
cd remotion
npm install
```

Musica, immagini e video: usa solo materiale con licenza adatta all'uso commerciale.
