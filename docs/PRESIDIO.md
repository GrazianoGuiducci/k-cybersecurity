# Presidio locale · Local watch · 0.2.8

## Italiano

Il 29 dicembre 2026 è uscita l’[analisi di Umber Finch](https://symbolic.software/blog/2026-12-29-umber-finch/).
[Anthropic](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)
ha descritto il test antifrode e la rimozione. Il [riscontro di Axios](https://www.axios.com/2026/12/29/anthropic-backlash-claude-secret-tracking-tool)
lascia aperta la domanda su quali dispositivi siano stati esaminati. Il problema concreto
è avere una copia di confronto prima che l’aggiornamento successivo sostituisca il programma.

Apri il terminale nella cartella estratta. Occorrono Python 3.9 o successivo e i tre
programmi insieme. Dal repository entra prima in `tools`. Tieni i programmi in una
cartella privata. Per la prima fotografia delle app esegui `python sorveglia.py`.
Controlla quali file entrano nella custodia con `python custodia.py`. Se li hai
verificati e ancora non hai un sigillo, esegui `python custodia.py --sigilla --senza-righe`.
Conserva il codice a parte. Prima di rifare un sigillo conserva separatamente le prove
precedenti. Se hai già il codice, usa quello. Sostituiscilo a CODICE qui sotto.

```text
python presidio.py --codice CODICE
python presidio.py --codice CODICE --watch --apps
```

La prima riga esegue un controllo singolo. La seconda ripete il controllo dopo cinque
minuti dalla fine di ogni passaggio finché il terminale resta aperto. Ctrl+C ferma
il ciclo. Il computer sospeso lascia un intervallo scoperto. Con `--apps` il primo
inventario utile confronta le fotografie disponibili. La cadenza ordinaria è 12 ore.
Una differenza fuori verifica, una possibile credenziale, una lettura parziale,
un problema segnalato da Defender o un richiamo dello strumento app portano
l’intervallo a 15 minuti per un’ora dall’ultimo segnale. La prima fotografia da sola
non consente di ricostruire il passato.

Per annotare **tutte** le differenze appena esaminate, ferma il ciclo e usa
`python presidio.py --codice CODICE --remember`. Riparti con il comando che preferisci.
Se la lettura risulta incompleta, manca un file del sigillo o l’elenco con le impronte
è cambiato dall’ultima lettura, occorre chiarire il motivo prima di annotare.
Il sigillo conserva la sua impronta. Possibili credenziali restano visibili.
Ogni passaggio verifica il codice annotato. Se il riferimento cambia, il controllo si ferma.

### Come leggere il rapporto

- Nella tua cartella utente trovi `.sorveglianza-ai/custodia/presidio.json`.
  `changes` confronta col sigillo, `outside_review` indica le voci ancora da
  controllare rispetto all’ultima annotazione, `possible_secrets` segnala nomi
  per somiglianza con formati noti nei file letti sotto 2 MB. Un indizio va
  verificato in privato. Il riconoscimento può sbagliare o tralasciare casi.
- `defender` interroga lo stato su Windows. `on` indica antivirus e protezione
  in tempo reale attivi senza rilevazioni attive osservate. `unknown` indica
  lettura incompleta. `n/a` indica un altro sistema operativo. Apri Sicurezza
  di Windows se compare `active_detection`, `check_protection` o `check_signatures`.
  Lo strumento lascia le scelte di intervento alla persona e alle difese del PC.
- `apps_result` descrive l’ultimo confronto delle app. Guarda il terminale per
  i dettagli. Se ometti `--apps`, l’ultimo risultato può riferirsi a un passaggio
  precedente. Evita due cicli sullo stesso profilo. Percorsi, impronte e indirizzi
  delle fotografie sono privati. Il programma non spedisce i rapporti.
- Codice di uscita del controllo singolo 0 senza segnalazioni nei controlli
  eseguiti, 1 per differenze o segnalazioni, anche già esaminate, 2 per controllo
  incompleto o riferimento non verificato. Il codice del sigillo controlla il
  riferimento, la scheda delle revisioni è locale e modificabile da chi ha
  accesso al profilo. Conserva fuori dal PC le prove necessarie.
- La sorveglianza osserva solo le app riconosciute e il campo di `custodia.py`.
  Eventuali copie fuori campo, processi brevi, dati trasmessi e operazioni
  del fornitore richiedono altre evidenze. Il controllo segnala anche le sparizioni.
  Verifica se è cambiata la regola di lettura prima di attribuirle a cancellazioni.

## English

The [Umber Finch analysis](https://symbolic.software/blog/2026-12-29-umber-finch/),
[Anthropic’s explanation](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)
and [Axios reporting](https://www.axios.com/2026/12/29/anthropic-backlash-claude-secret-tracking-tool)
illustrate why an earlier snapshot matters. Files can establish delivery.
Activation and what reached a server require other evidence.

Extract the tools together into a private folder. Use Python 3.9+ there or
enter `tools` in the repository. Take the first snapshot with
`python sorveglia.py --lang en`. Inspect the scope with
`python custodia.py --lang en`. If this is your first seal and you reviewed
those files, run `python custodia.py --lang en --seal --no-lines`.
Keep the code off the PC. Preserve earlier evidence separately before resealing.
If you have a seal already, use its original code. Substitute it for CODE.

```text
python presidio.py --lang en --code CODE
python presidio.py --lang en --code CODE --watch --apps
```

The first command checks once. The second waits five minutes after each
pass and runs until Ctrl+C or terminal closure. Sleep interrupts coverage.
With `--apps`, the first inventory uses available snapshots. The usual interval
is 12 hours. An unreviewed difference, a possible credential, a partial read,
a Defender issue or an app alert reduces it to 15 minutes until one hour after
the last signal. The first snapshot alone cannot establish what changed earlier.

Stop the loop and use `python presidio.py --lang en --code CODE --remember`
to record **all** the differences you just reviewed. Restart the loop.
Missing sealed files, partial reads or changes during review prevent recording.
The original seal remains in force. Credential indicators remain visible.

- Under your home folder, `.sorveglianza-ai/custodia/presidio.json` shows
  `changes` against the seal and `outside_review` against recorded differences.
  `possible_secrets` lists matching files below 2 MB. Check privately.
  Patterns can miss credentials or flag examples.
- Windows Defender status is read only. `on` means antivirus and real-time
  protection reported on and no active detections were observed. `unknown`
  means incomplete, `n/a` means another OS. Check Windows Security for
  `active_detection`, `check_protection` or `check_signatures`.
- `apps_result` is the latest app check, possibly from an earlier run.
  See terminal output for details. Keep paths, snapshots, addresses and
  fingerprints private. Run one loop per user profile. Reports stay local.
- Single checks return 0 for no signals in the checks performed, 1 for
  differences including reviewed ones or other signals, 2 for incomplete
  checks or a seal mismatch. The recorded review can be changed by anyone
  with profile access. Preserve evidence separately.
- Coverage follows the recognised apps and custody paths. A missing file
  can reflect changed scope. Short-lived processes, data sent over the
  network and provider-side behaviour need other evidence.

## Prove / Tests

Windows, Python 3.13. Un profilo temporaneo con 35 file sintetici ha prodotto
35 → 35 → 35 differenze dal sigillo e 35 → 0 → 1 da riesaminare. Il sensore
Defender ha risposto sul PC. Frequenza e letture incomplete sono state provate
con dati simulati. Il pacchetto con Umber Finch, la continuità su lungo periodo
e macOS restano fuori da queste prove.

Windows, Python 3.13. A temporary profile with 35 synthetic files yielded
35 → 35 → 35 seal differences and 35 → 0 → 1 entries requiring review.
Defender responded on the host. Timing and incomplete reads used fixtures.
The original Umber Finch package, long-term operation and macOS remain untested.
