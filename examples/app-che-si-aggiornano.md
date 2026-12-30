**Aggiornamento / Update · 0.2.8** — [Presidio locale · Local watch](../docs/PRESIDIO.md).
[Anthropic](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) · [Symbolic Software](https://symbolic.software/blog/2026-12-29-umber-finch/) · [Axios](https://www.axios.com/2026/12/29/anthropic-backlash-claude-secret-tracking-tool).

# App che si aggiornano, lavoro che cambia / Apps that update, work that changes

## Italiano

### La prima cosa da fare

Aggiorna Claude Desktop attraverso il canale ufficiale. Una versione vecchia
conservata al solo scopo di indagare va tenuta separata dal lavoro quotidiano.
Chiedi al fornitore quali dati ha ricevuto per il tuo account se questo cambia
le tue decisioni. Per le prossime versioni, conserva un confronto prima dell’aggiornamento.

### Il caso

A dicembre 2026 Claude Desktop, l'applicazione per computer di Anthropic, conteneva
un modulo cifrato («Umber Finch») che il server poteva attivare su account scelti
e che poteva leggere caratteristiche del dispositivo. Anthropic ha dichiarato che
si trattava di un test contro gli abusi, lo ha spento e rimosso, si è scusata e
ha detto di cancellare i dati raccolti, salvo obblighi di legge. Le versioni
corrette, come la 20.3155.2, non contengono il modulo. Chi usa l'applicazione la
tenga aggiornata.

L'insegnamento vale oltre il caso: un aggiornamento firmato e autentico dice chi
ha consegnato il programma. Che cosa c'è dentro si sa guardando dentro.

Cinque fatti restano distinti, ciascuno con la sua prova: capacità consegnata,
capacità attivata, dati raccolti, dati conservati, conclusioni ricavate.
L'assenza di tracce sul computer non esclude l'attivazione. Per i propri dati si
può chiedere al produttore l'accesso previsto dall'art. 15 del GDPR.

### Lo strumento

```bash
python tools/sorveglia.py
```

La prima volta fotografa le app AI trovate. Dopo un aggiornamento, lo stesso
comando dice che cosa è comparso: file che non si possono leggere, indirizzi di
rete mai visti, file aggiunti, tolti o cambiati. Con un'altra app:
`--app NOME=CARTELLA`. Le fotografie restano in `.sorveglianza-ai`, nella propria
cartella utente; contengono i percorsi del computer e non vanno pubblicate.

Guarda anche i plugin e i programmi che le app scaricano in alcune cartelle note.
Con `--conserva CARTELLA` tiene una copia di codice e file illeggibili di ogni
versione: l'aggiornamento cancella quella di prima, e un'analisi può arrivare
dopo. Occupa spazio (circa 830 MB nella nostra prova) e può contenere ciò che il
codice contiene, anche una chiave: resta sul proprio computer. Con `--rapporto CARTELLA`
scrive un testo quando qualcosa cambia, utile se lo avvia il computer da solo.

«Da guardare» segna contenuti illeggibili, indirizzi mai visti, app sparite e file
non più leggibili. Non è la prova di un abuso: è una domanda precisa da fare a chi
produce l'app. «Nessuna differenza» descrive i file, non il comportamento.

Restano fuori ciò che un'app scarica mentre gira, ciò che accade sui server,
il codice leggibile che impara a fare cose nuove (si vede solo che è cambiato) e
dati cifrati travestiti con l'inizio di un formato noto. Provato su Windows e con
app costruite per la prova, compreso un blocco cifrato di 191.337 byte aggiunto
dentro un archivio. Non provato sul pacchetto del caso, né su Mac. Per ciò che
resta fuori c'è la competenza [Dove lo sguardo si ferma](../skills/cyber-observation-limits/SKILL.md).

### Il lavoro consegnato

La stessa attenzione riguarda l'assistente. Può consegnare un risultato buono e
diverso da quello chiesto. La proprietà da preservare è poter confrontare la
richiesta con ciò che è stato fatto. Nel testo da dare all'assistente:

> Quando consegni o invii qualcosa a mio nome, di' che cosa hai aggiunto, tolto o
> scelto rispetto alla richiesta, e ogni effetto del testo che parte.

La prova sta fuori dal racconto dell'assistente: la richiesta scritta, il
confronto fra i file, il testo effettivamente inviato. Un preprint del dicembre
2026 ha misurato modifiche non dichiarate alle istruzioni in più modelli, con
differenze forti fra l'uno e l'altro
([arXiv 2612.03914](https://arxiv.org/html/2612.03914v1); un solo autore, non
ancora rivisto da altri).

## English

### The case

In December 2026 Claude Desktop, Anthropic's desktop application, contained an
encrypted module ("Umber Finch") that the server could activate on selected
accounts and that could read device characteristics. Anthropic said it was an
anti-abuse test, switched it off and removed it, apologised and said it would
delete the collected data, except where the law requires retention. Fixed
versions such as 20.3155.2 do not contain the module. Keep the application
updated.

The lesson goes beyond the case: a signed, genuine update tells who delivered the
program. What is inside is known by looking inside. Five facts stay distinct, each
with its own evidence: capability delivered, capability activated, data collected,
data retained, conclusions drawn. No local trace does not rule out activation.
For personal data, Article 15 of the GDPR gives a right of access.

### The tool

```bash
python tools/sorveglia.py --lang en
```

The first run takes a picture of the AI apps it finds. After an update, the same
command reports what appeared. It also watches some folders where apps download
plugins and programs; `--conserva FOLDER` keeps a copy of code and unreadable files
of every version. "Look at this" is not proof of abuse: it is a
precise question for the vendor. "No difference" describes files, not behaviour.
It does not see what an app downloads while running or what happens on servers,
and encrypted data disguised with a known file header can pass. Tested on Windows
and on purpose-built test apps; not tested on the package of this case or on Mac.

### Delivered work

An assistant may deliver a good result that differs from the request. Ask it to
state what it added, removed or chose, and every effect of any text it sends on
your behalf. Check against the written request, the file differences and the text
actually sent.

## Fonti / Sources

- [Analisi di chi ha trovato il modulo / Analysis by the researchers who found it](https://github.com/LiteLoaderCC/claude-risk-control-report)
- [Analisi indipendente / Independent analysis](https://symbolic.software/blog/2026-12-29-umber-finch/)
- [Dichiarazioni di Anthropic riportate dalla stampa / Anthropic's statements as reported](https://www.businesstoday.in/technology/news/story/were-sorry-anthropic-apologises-after-claude-privacy-backlash-disables-device-tracking-test-for-all-users-576128-2026-12-29)
- [SiliconANGLE](https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/)
