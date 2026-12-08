---
name: svuota-settimana
description: Chiude il ciclo settimanale svuotando la cartella settimana/ in modo sicuro, con elenco dei file e conferma esplicita dell'utente, e archivio opzionale prima della cancellazione. Usare a inizio di un nuovo ciclo o quando si chiede "svuota la cartella della settimana", "nuova settimana", "archivia i video pubblicati".
---

# Svuota settimana

`settimana/` contiene i video approvati della settimana e va svuotata a ogni nuovo ciclo. **Non cancellare mai senza conferma.**

## Procedura
1. **Elencare** i file in `settimana/` (nome, dimensione, data) e mostrare la lista all'utente.
2. **Controllo preliminare**: chiedere se tutti sono stati programmati/pubblicati dall'utente. Se qualcuno no, segnalarlo e non includerlo.
3. **Registrare** (prima di toccare i file) in `report/registro_contenuti.md` e `report/registro_media.md` ciò che è uscito: video, piattaforma, data, hook, ruolo funnel, CTA, media usati. Serve all'agente `pianificatore-settimanale` per non ripetere.
4. **Chiedere cosa fare**: (a) **archiviare** in `archivio/<AAAA-Www>/` e poi svuotare, oppure (b) **cancellare**. Default consigliato: archiviare.
5. **Ottenere conferma esplicita** (es. "sì, svuota"). Senza risposta chiara non procedere.
6. Eseguire l'operazione solo sui file elencati; poi verificare che `settimana/` sia vuota e riferire il risultato. L'hook di sicurezza chiederà comunque una conferma per le cancellazioni in `settimana/`.

## Regole
- Non toccare `input/`, `controllo/`, `ricerca/`, `report/`.
- Non cancellare file che l'utente non ha visto in elenco.
- Riportare sempre cosa è stato archiviato o eliminato.
