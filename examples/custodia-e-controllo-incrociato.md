# Custodire ciò che guida un'AI / Keeping watch over what steers an AI

## Italiano

### Perché

Un'AI che lavora sul computer segue file che si possono cambiare: istruzioni,
memorie, competenze, programmi che partono da soli, collegamenti ad altri
servizi. Una riga aggiunta lì vale per tutti i lavori seguenti. Può metterla un
programma, un'altra AI, un documento copiato, o noi stessi e poi dimenticarla.

Niente viene bloccato. Il cambiamento diventa visibile, e diventa il nuovo
riferimento quando la persona lo ha guardato.

### Come si usa

```bash
python tools/custodia.py              # la prima volta mostra i file e non accetta nulla
python tools/custodia.py --sigilla    # accetta lo stato presente e dà un codice
```

Il codice (`1a2b-3c4d-…`) si annota **fuori dal computer**: un foglio, il
telefono. Poi, dopo un aggiornamento, dopo il lavoro di un'altra AI o quando
qualcosa sembra strano:

```bash
python tools/custodia.py --codice 1a2b-3c4d-5e6f-7a8b
```

Dice che cosa è cambiato, comparso o sparito; dei testi mostra anche le prime
righe diverse. Se il codice non corrisponde, prima si ricontrolla di averlo
copiato bene; poi, qualcuno ha rifatto il sigillo. «Esito incompleto» vuol dire
che un file non si è potuto leggere. Per guardare anche un progetto:
`--sigilla --progetto CARTELLA`.

Lo strumento nomina anche i file che sembrano contenere una chiave o una
password in chiaro, e di quelli non mostra né copia le righe. Può non riconoscerne
una: per confrontare i testi ne tiene una copia nella propria cartella utente.
Chi non la vuole usa `--sigilla --senza-righe` e vede solo i nomi.

L'AI può leggere il risultato e spiegarlo. Il «sì, sigilla» è della persona, e
vale se le è stato detto in parole semplici che cosa è cambiato.

### Un'AI guarda l'altra

Chi ha scritto una difesa ne vede male i buchi, e un'AI non può garantire per sé.
L'AI di un'altra azienda porta un altro interesse e un altro sguardo.

1. **Prima si tolgono le chiavi.** Ciò che l'altra AI legge arriva anche
   all'azienda che la fornisce. `custodia.py` aiuta a trovarle.
2. **Sola lettura.** L'altra AI guarda e risponde; non cambia nulla.
3. **Un incarico da critico:**

> In sola lettura, esamina questi file: [elenco]. Dimmi come qualcosa potrebbe
> cambiare senza che ce ne accorgiamo, che cosa non ti torna con file e riga, e
> le tre correzioni che faresti per prime. Distingui ciò che hai verificato da
> ciò che supponi. Non riportare chiavi o password.

4. **Le critiche si verificano nei file** prima di correggere.

È il modo in cui sono nati questi strumenti: Codex ha esaminato il lavoro di
Claude e ha trovato controlli che dicevano «bene» senza un riferimento
attendibile, cartelle non guardate e cambiamenti che non chiedevano attenzione.
Un secondo giro, su questa versione, ha trovato file illeggibili dati per buoni,
nomi di cartelle non riconosciuti e un falso allarme fra i due strumenti. Sono
stati corretti. Nel primo giro alcune chiavi erano ancora nei file letti: il punto
1 viene da lì.

### Dove non arriva

Vede i file che conosce, di Claude, Codex, Gemini, Cursor e Copilot e dei
progetti indicati. Vede che un file è cambiato, non che un significato è
scivolato. Chi ha accesso al computer può cambiare anche lo strumento: il codice
annotato e una copia scaricata di nuovo aiutano ad accorgersene. Il primo sigillo
fotografa lo stato trovato e non certifica che fosse pulito. Per il resto c'è la
competenza [Dove lo sguardo si ferma](../skills/cyber-observation-limits/SKILL.md).

## English

An AI working on a computer follows files that can be changed: instructions,
memories, skills, programs that start by themselves, connections. A line added
there applies to all later work. Nothing gets blocked: change becomes visible, and
becomes the new reference once the person has looked at it.

```bash
python tools/custodia.py --lang en              # first run: shows the files, accepts nothing
python tools/custodia.py --lang en --sigilla    # accepts the present state and gives a code
python tools/custodia.py --lang en --codice 1a2b-3c4d-5e6f-7a8b
```

Write the code down outside the computer. If it stops matching, check you copied it
well; then, someone made the seal again. "Incomplete" means a file could not be
read. To compare texts it keeps a copy in your user folder; `--no-lines` avoids it. Add a project with `--sigilla --progetto FOLDER`. The tool also names
files that seem to hold a key or password in clear text, and does not show their lines; it can miss one.

**One AI looks at the other.** Ask an AI from a different company, read-only, with
a critic's brief. Remove keys first: what that AI reads also reaches the company
providing it. Verify its findings in the files before fixing anything.

> Read-only, examine these files: [list]. Tell me how something could change
> without us noticing, what does not add up with file and line, and the three
> fixes you would make first. Separate what you verified from what you assume. Do
> not repeat keys or passwords.

It sees the files it knows and the projects you name; it sees that a file
changed, not that a meaning drifted. Anyone with access to the computer can change
the tool too. The first seal records the state found; it does not certify it.
