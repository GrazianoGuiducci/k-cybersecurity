# K-Cybersecurity

**Un kernel che forma consapevolezza di sistema e capacità di sicurezza attraverso il lavoro.**

K-Cybersecurity collega sicurezza tecnica, fisica, cognitiva e semantica.
Aiuta l'AI che opera a riconoscere ciò che accade, comprenderne le conseguenze,
sviluppare una risposta e migliorare le competenze con cui affronterà il seguito.

La sicurezza dei sistemi AI e la sicurezza attraverso i sistemi AI si alimentano reciprocamente. Un sistema che contribuisce a proteggere persone, dati, infrastrutture, servizi e lavoro deve anche preservare la propria capacità di comprendere, operare e apprendere. La sicurezza partecipa alla formazione delle competenze, delle decisioni e degli strumenti, non soltanto al controllo dei risultati.

È una risorsa di competenze per lavorare con persone e strumenti di sicurezza, non un sostituto dei controlli tecnici.

La sua direzione è nel [manifesto iniziale](MANIFESTO.md):

> **«un sistema deve essere in grado di riconoscere cosa accade e reagire oltre le capacità del sistema di difendersi , magari contrattaccando.»**

La visione comprende una difesa attiva capace anche di bloccare l'attaccante
e fare in modo di assicurarlo alla giustizia. Orienta la formazione di capacità
e mezzi mentre sistemi e possibilità evolvono.

## Quale dei 35 file è cambiato di nuovo?

Una verifica ci ha restituito due volte lo stesso totale. Due file erano cambiati
ancora. Da quel caso nasce [presidio.py](docs/PRESIDIO.md). Confronta le impronte
anche con le differenze che hai già esaminato, cerca possibili credenziali nei
file invariati e su Windows legge lo stato di Defender. Puoi lasciarlo in funzione
nel terminale. Con l'opzione di controllo app aumenta la frequenza quando emergono
segnali di rischio. Il [caso Umber Finch](examples/app-che-si-aggiornano.md)
spiega perché conviene iniziare prima del prossimo aggiornamento.

## Che cosa è cambiato nelle app AI

Un aggiornamento può portare dentro un programma cose che chi lo usa non vede.
Lo strumento incluso fotografa le app AI del computer e, dopo un aggiornamento,
dice che cosa è comparso. Legge soltanto e non invia nulla in rete.

```bash
python tools/sorveglia.py
```

[Il caso, come si usa e dove non arriva](examples/app-che-si-aggiornano.md).

## Che cosa è cambiato in ciò che guida l'AI

Istruzioni, memorie, competenze e programmi automatici sono file, e una riga
aggiunta vale per tutti i lavori seguenti. La custodia mostra che cosa è cambiato
da quando la persona li ha guardati, e nomina i file che sembrano contenere una
chiave in chiaro.

```bash
python tools/custodia.py
```

[Come si usa, e come far guardare un'AI da un'altra](examples/custodia-e-controllo-incrociato.md) ·
[Dove lo sguardo si ferma](skills/cyber-observation-limits/SKILL.md) ·
[Difese semplici per tutti](docs/DIFESE_SEMPLICI.md)

## Inizia con il tuo assistente

Rendi questa cartella leggibile al tuo LLM o agente e scrivi:

> Avvia K-Cybersecurity da BOOT.md. Comprendi il sistema in cui lavoriamo e ciò
> che voglio proteggere. Usa le competenze e i mezzi disponibili, sviluppa il
> sapere necessario e conserva ciò che rende più capace il lavoro successivo.
> Il sistema è [contesto]. Il mio intento è [direzione]. Il mandato sulle azioni
> è [ambito affidato].

Il ricevente parte dal contesto reale, raggiunge il sapere pertinente e forma
la propria incarnazione. Puoi iniziare da un sistema, una domanda, un'anomalia,
un progetto o una possibilità di sicurezza da sviluppare.

[Avvio](BOOT.md) · [Nucleo](KERNEL.md) · [Competenze](COMPETENCES.md) ·
[Incarnazione nell'LLM](docs/INCARNATION.md) · [English](README_EN.md)

## Che cosa rende possibile

- **Comprendere il sistema:** fonti, persone, AI, risorse, dipendenze e segnali
  possono cambiare insieme la domanda e la risposta.
- **Proteggere la comprensione:** riconoscere quando un'interpretazione,
  una memoria o una procedura altera intento, significato o possibilità.
- **Formare la difesa:** comporre conoscenza, interventi, tracce, recupero e
  capacità nuove attraverso i mezzi della propria incarnazione.
- **Imparare dal lavoro:** far continuare una conseguenza nella competenza
  che deve comprendere e agire diversamente.

## Sicurezza durante il lavoro

Una fonte, una memoria o un risultato di uno strumento può cambiare il modo in cui un agente comprende ed esegue il proprio incarico. K-Cybersecurity aiuta a distinguere **informazioni, istruzioni e autorità**, a riconoscere i cambiamenti dei contenuti fra passaggi e a mantenere comprensibili le proprietà di sicurezza durante modifiche e deleghe.

[Sicurezza durante il lavoro](docs/SECURITY_IN_OPERATION.md) · [Esempio pratico](examples/security-through-changes.md)

## Nuova profondità: fonte, delega e controller

Una trasformazione può cominciare da una fonte valida e raggiungere l'effetto quando il documento o la delega sono già cambiati. K-Cybersecurity rende pertinente la relazione fra **revisione accettata**, **autorizzazione corrente** e **conseguenza realmente applicata**. Un registro affidabile, la scelta dell'agente e la protezione tecnica dell'host hanno prove differenti.

La sicurezza partecipa anche quando un host **attiva strumenti dal caricamento della configurazione** o **riprende un'operazione sospesa dopo approvazione**: queste transizioni hanno owner e autorità propri.

[Esempio: fonte e delega](examples/fonte-delega-ed-effetto.md) · [Esempio: configurazione e ripresa](examples/configurazione-e-ripresa.md)

## Bersaglio effettivo e destinatario

Il kernel segue anche l'oggetto realmente raggiunto da uno strumento e il
destinatario dei risultati. Un percorso autorizzato può essere risolto verso
un'altra risorsa; una risposta autentica può appartenere a un'altra sessione.
La competenza dell'integrazione mantiene il rapporto con il mandato e il
recapito, preservando collegamenti e cooperazioni legittimi.

[Esempio bilingue: bersaglio e destinatario](examples/bersaglio-e-destinatario.md)

## Per aziende e organizzazioni

Il kernel può entrare nei progetti AI, nello sviluppo software, nelle attività
operative e nei processi in cui persone e sistemi devono riconoscere e gestire
cambiamenti. Un'incarnazione aziendale collega il nucleo al proprio contesto,
alle competenze e alle responsabilità del lavoro.

[Adozione e consulenza](docs/COMPANIES.md) descrive forme di incontro,
integrazione ed evoluzione. Il nucleo pubblico porta sapere condivisibile;
l'istanza del destinatario conserva contesto e apprendimento locale.

## Il nucleo disponibile

La versione **0.2.8** contiene il nucleo semantico, il manifesto,
cinque corpi di competenza, tre strumenti e un ingresso utilizzabile come skill. I file
portano logiche e conoscenza attraverso cui il ricevente può organizzarsi.
Strumenti di analisi, sistemi di controllo e processi esecutivi si compongono
nel suo ambiente. [Presente e direzione](CURRENT.md).

[Fonti e risorse](sources/SOURCE_MAP.md) ·
[Esempio: visione e capacità presenti](examples/vision-and-present.md) · [Evoluzione del kernel](CHANGELOG.md)

## Uso e licenza

**Uso personale gratuito e libero; ogni uso commerciale richiede una licenza
commerciale separata.** La distinzione comprende rivendita, servizi,
consulenze e integrazione in sistemi commerciali, anche quando il kernel
serve a renderli più sicuri. [Licenza](LICENSE) · [Come si applica](docs/LICENSING.md).

## Metodo e casi da adattare

Il kernel porta il sapere sulla provenienza effettiva, sui contenuti che
cambiano nel tempo, sulla propagazione fra assistenti e sull’integrità dei
controlli durante modifiche e deleghe.

[Guida operativa e tre casi illustrativi](docs/GUIDA_OPERATIVA.md) ·
[Evoluzione attraverso un’attività periodica](docs/EVOLUTION.md).

[Pacchetto eseguito ed effetti persistenti: caso e fonti](examples/artefatto-ed-effetti.md).

[Compito riuscito e chiamata aggiuntiva: caso e fonte](examples/compito-e-chiamata-aggiuntiva.md).

## Protezioni che evolvono

[Protezioni che evolvono](examples/protezioni-che-evolvono.md) e [input e destinatari HTTP](examples/input-e-destinatari-http.md): nuove relazioni operative. K-Cybersecurity è in sviluppo; sono benvenuti contributi, sperimentazioni e sostegno da chi opera nella sicurezza, crittografia, infrastrutture e ricerca AI. L'uso commerciale resta soggetto alla licenza separata.

[Delegazione e conoscenza](examples/delegazione-e-conoscenza.md) approfondisce come sviluppare nuove protezioni e custodire anche le relazioni fra informazioni nei sistemi che cooperano con altri modelli.
