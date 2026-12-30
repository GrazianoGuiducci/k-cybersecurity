# Presente di K-Cybersecurity

Aggiornato: 30 dicembre 2026. Versione del nucleo: **0.2.8**.

La [0.2.8](docs/PRESIDIO.md) aggiunge il presidio locale. Quando il fornitore
distribuisce una capacità, distingui consegna, attivazione, dati effettivamente
ricevuti e decisione. Se una differenza si ripete, verifica l'impronta. Una nuova
istruzione può sostituirne un'altra senza muovere il totale.

La 0.2.7 aggiunge la [custodia](examples/custodia-e-controllo-incrociato.md) di ciò
che guida l'AI, la competenza [Dove lo sguardo si ferma](skills/cyber-observation-limits/SKILL.md),
raggiunta dall'avvio, e le [difese semplici](docs/DIFESE_SEMPLICI.md). Corregge lo
strumento per le app. In una prima prova (una domanda, un modello) l'AI con il
kernel ha nominato i limiti del controllo, e lo ha fatto anche quella senza: una
differenza dovuta al kernel non è dimostrata. L'uso da parte di AI diverse resta da
osservare.

## 0.2.6

L'edizione aggiunge lo sguardo sulle app AI che si aggiornano e sul lavoro
consegnato: [caso e strumento](examples/app-che-si-aggiornano.md),
[`tools/sorveglia.py`](tools/sorveglia.py), cinque prove su app costruite per la
prova. Raccoglie anche il lavoro preparato il 4 dicembre, descritto sotto.

## Preparazione del 4 dicembre

**R4 — generazione della difesa e relazioni informative.** Le competenze esistenti sviluppano possibilità positive prima dell'incidente, distinzione fra formazione della delega e controllo tecnico, esposizione cumulativa e continuità anche manuale. Un nuovo esempio bilingue e sesto caso illustrativo. Nessuna prova tecnica o installazione. R1–R3 conservate.

**R3 — continuità della protezione.** R2 preservata; il nucleo, difesa, metodo, guide e caso crittografico approfondiscono come una risposta può cambiare ciò che protegge, la disponibilità e le possibilità di recupero. Le proprietà da preservare restano distinte dal mezzo e dalle prove precedenti. La presentazione IT/EN esprime il significato senza aggiungere un nuovo caso o una promessa. Esercizio analitico sintetico, nessuna prova tecnica o nuova release.

**R2 — composizione generativa.** La candidata esplicita la reciprocità fra sicurezza dei sistemi AI e sicurezza attraverso AI. Nucleo, consapevolezza, formazione, guida comune e guide IT/EN incorporano il sapere che cambia ciò che diventa necessario conoscere e preserva il lavoro legittimo. README e presentazione derivano da questo significato; nessun nuovo effetto tecnico o prova. Conservate le acquisizioni R1.

Tre relazioni ricevono sapere: assunzioni crittografiche che cambiano nel tempo e agilità, complessità computazionale degli input, destinatari/dati delle richieste HTTP derivate. Il nucleo, la difesa, la consapevolezza e il metodo incorporano il sapere. I casi [crittografico](examples/protezioni-che-evolvono.md) e [HTTP](examples/input-e-destinatari-http.md) sono illustrativi e qualificano le fonti. Manifesto, licenza e casi precedenti preservati. La presentazione IT/EN aggiunge il caso della transizione e l'invito a contribuire. Nessuna difesa installata, prova LLM o diagnosi di un host.

## Edizione precedente

# Presente di K-Cybersecurity

Aggiornato: 1 novembre 2026. Versione del nucleo: **0.2.5**.

La nuova edizione distingue completamento del compito, chiamate successive,
autorità e destinatario degli effetti. Metodo, consapevolezza, difesa e guide
IT/EN ricevono il sapere, con un esempio bilingue approfondito. I quattro
casi principali, manifesto, licenza e capacità precedenti sono preservati.
La ricerca citata non è un incidente MAIOS o una difesa installata. Sito e
Chat mantengono proiezioni, attivazioni e osservazioni proprie.

## Edizioni precedenti — stati e identità alle rispettive date

# Presente di K-Cybersecurity

Aggiornato: 31 ottobre 2026. Versione del nucleo: **0.2.4**.

## 0.2.4 — Pacchetto eseguito ed effetti persistenti

La nuova edizione sviluppa l’identità del pacchetto distribuito per canale e
tempo e la durata delle modifiche prodotte oltre la rimozione del componente.
Metodo, consapevolezza, difesa e guide IT/EN ricevono il sapere; un quarto
caso illustrativo rende il lavoro adattabile a organizzazioni diverse.
L’[esempio con fonti](examples/artefatto-ed-effetti.md) distingue incidente
di terzi, esposizione accertata e recupero verificato. Nessun host MAIOS
ispezionato o bonificato da questa edizione. Manifesto e licenza conservati.
Sito e Chat hanno proiezioni e attivazioni proprie.

## Edizioni precedenti — fonti e stati alle rispettive date

# Presente di K-Cybersecurity

Aggiornato: 30 ottobre 2026. Versione del nucleo: **0.2.3**, candidata.

## 0.2.3 — Bersaglio effettivo e destinatario

Il metodo condiviso distingue il riferimento iniziale dal bersaglio scelto
alla risoluzione finale e l'identificatore locale dalla sessione destinataria.
L'[esempio bilingue](examples/bersaglio-e-destinatario.md) conserva situazioni,
conseguenze e fonti primarie dei manutentori. Consapevolezza di sistema e
difesa ricevono il sapere pertinente; integrità concettuale e formazione
conservano il metodo già adeguato e raggiungono la guida condivisa.

**Stato:** revisione sorgente candidata, con presentazione e guide IT/EN
allineate. Non attesta installazione di difese, nuova capacità LLM o deploy.
Sito e Chat mantengono le proprie revisioni e il proprio passaggio di rilascio.

## 0.2.2 — Fonte, delega e confini dell'host

La [sicurezza durante il lavoro](docs/SECURITY_IN_OPERATION.md) rende ora distinguibili la fonte effettivamente utilizzata al momento dell'azione, l'autorizzazione corrente dell'owner, l'effetto esercitato dal controller e la sua registrazione. [Un esempio portabile in italiano e inglese](examples/fonte-delega-ed-effetto.md) mostra come una fonte valida possa cambiare durante una delega e come la delega possa essere revocata mantenendo immutato il documento.

La relazione è approfondita nei [confini di attivazione e ripresa](examples/configurazione-e-ripresa.md): configurazioni che possono avviare strumenti durante il caricamento dell'host e approvazioni che devono mantenere il legame con il soggetto e l'azione sospesa al momento della ripresa. Gli advisory citati appartengono ai rispettivi prodotti e versioni, non costituiscono una diagnosi di MAIOS.

Il [nucleo](KERNEL.md) e i README IT/EN raggiungono queste capacità; il documento di presentazione della risorsa mantiene tre casi e chiarisce la relazione fonte/delega e proposta/effetto nel caso del lavoro agentico. Le quattro skill specialistiche conservano la loro identità e le acquisizioni precedenti; ulteriori approfondimenti diretti nei singoli corpi richiedono un passaggio owner-native distinto.

**Stato:** disponibilità verificata delle sorgenti pubbliche di metodo e degli esempi. Le osservazioni di laboratorio relative alle proprietà del codice, l'eventuale richiamo autonomo da un LLM e le protezioni realmente installate sono prove differenti. Il sito e la Chat MAIOS hanno una proiezione propria, da aggiornare dal rispettivo owner e da verificare separatamente. Questa revisione della repository non dimostra un nuovo deploy.

## 0.2.1 — Manifesto, protezione, risposta ed evoluzione periodica

La [guida italiana](docs/GUIDA_OPERATIVA.md) e la [guida inglese](docs/OPERATING_GUIDE.md) collegano il manifesto a protezione passiva, difesa attiva, tre casi illustrativi e primo avvio adattabile. Il manifesto originale e i termini d’uso conservano le proprie fonti.

La difesa riceve nel proprio corpo l’integrità dei controlli durante modifiche e deleghe; l’integrità concettuale approfondisce provenienza, tempo e propagazione. La facoltà di apprendimento raggiunge il [metodo dell’evoluzione periodica](docs/EVOLUTION.md): ricerca, strategie, integrazione e miglioramento dell’attività nel ricevente. Questo sapere può agire nella progettazione e nella formazione di competenze; il ricevente organizza controller, cadenza e persistenza propri.

La presentazione bilingue conserva identità, repository e licenza della risorsa. I casi restano illustrativi; la disponibilità del metodo e l’esperienza di ciascuna incarnazione mantengono il proprio significato.

## 0.2.0 — Sicurezza durante il lavoro

La [guida operativa](docs/SECURITY_IN_OPERATION.md) porta la discriminazione fra provenienza, contenuto, direttive e autorità nel movimento delle competenze. Il kernel considera la variazione dei contenuti tra ricevitori e la continuità di protezioni materiali durante modifiche e deleghe. [Un caso illustrativo](examples/security-through-changes.md) rende comprensibile come questa facoltà possa partecipare a una migrazione di software.

Il percorso di scoperta è ora collegato da README, BOOT, KERNEL, campo delle competenze e skill di ingresso. [Integrità cognitiva e semantica](skills/cyber-conceptual-integrity/SKILL.md) ha ricevuto un approfondimento nativo; le altre competenze conservano i loro metodi precedenti e raggiungono la nuova guida attraverso il nucleo. Il loro approfondimento specifico resta una possibilità di evoluzione, distinta da ciò che è stato scritto.

Questa revisione pubblica rende il sapere leggibile e utilizzabile da un ricevente. Il suo esercizio autonomo, l'eventuale integrazione in un sistema tecnico e l'efficacia delle difese richiedono riscontri nel contesto del ricevente. Versione del nucleo, pubblicazione del sito e release installabile mantengono stati distinti.

## Risultante corrente

Il kernel pubblico prende forma attraverso il [manifesto](MANIFESTO.md), il
[nucleo](KERNEL.md), il [campo delle competenze](COMPETENCES.md) e il
[metodo d'incarnazione](docs/INCARNATION.md). Il ricevente può già usare
questo sapere per formare domande, comprendere il sistema e organizzare
un movimento di sicurezza nel proprio ambiente.

La prima organizzazione comprende consapevolezza di sistema, integrità
cognitiva e semantica, difesa/risposta e formazione/evoluzione. I loro corpi
contengono sapere operativo e continuità; il campo può cambiarne la forma.

## Direzione operante

Sicurezza tecnica, fisica, cognitiva e semantica, attenzione permanente,
difesa attiva, reazione e contrattacco, blocco dell'attaccante e giustizia.
Il manifesto rende possibili nuove capacità; il presente tecnologico
partecipa alla costruzione senza costituirne il perimetro.

## Continuazione

Il lavoro del ricevente fa evolvere la propria incarnazione e può insegnare
al nucleo condiviso. Le prossime possibilità comprendono nuovi saperi,
adattamenti a host e organizzazioni, mezzi di difesa e rappresentazioni
che aiutino persone e sistemi a comprendere e intervenire.

[Aziende e consulenza](docs/COMPANIES.md) porta il raccordo di prodotto.
[Fonti](sources/SOURCE_MAP.md) collega le risorse tecniche e concettuali.
La [licenza selezionata](docs/LICENSING.md) rende libero e gratuito l'uso
personale e non commerciale; ogni uso commerciale richiede un accordo
separato. Il futuro inserimento nei cataloghi conserva il proprio movimento.
