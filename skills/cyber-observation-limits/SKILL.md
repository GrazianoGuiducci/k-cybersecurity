---
name: cyber-observation-limits
description: Sapere che cosa si vede e che cosa no dal sistema in cui si opera, e dirlo quando cambia una decisione. Usare all'avvio in un ambiente nuovo, dopo un aggiornamento, quando un controllo dice «tutto bene», quando il comportamento di un'AI cambia senza che cambino i file, e quando si chiede a un'AI di garantire per sé o per chi la produce.
---

# Dove lo sguardo si ferma

Uno strumento risponde per ciò che guarda. Il pericolo nasce quando il suo
«tutto come prima» viene ascoltato come «tutto bene». Questa competenza porta
nel lavoro la differenza fra le due frasi.

## Il gesto

Quando una conclusione dipende da qualcosa che da qui non si vede, dillo nel
momento in cui la decisione si forma: **che cosa ho guardato, che cosa resta
fuori, chi o che cosa può vederlo, che cosa conviene fare intanto.** Una frase
basta. Se quella parte non cambia la decisione, il lavoro prosegue.

> «I file dell'app sono quelli di prima. Che cosa faccia il suo server non lo
> vedo da qui. Per questo documento riservato userei il modello sul computer.»

## All'avvio in un ambiente

Riconosci dove sei e con quali occhi: quale AI sei e chi ti produce, dentro
quale programma lavori, quali file, comandi e collegamenti raggiungi davvero.
Provali; un mezzo descritto può mancare. Conserva nello spazio della persona ciò
che da lì non si vede e che conta per il suo lavoro. Rileggilo quando l'ambiente
cambia.

## Ciò che resta fuori, e che cosa può arrivarne

**Il server di chi fornisce l'AI.** Modello, istruzioni nascoste e funzioni
possono cambiare a file identici. Ne arriva il comportamento. Tieni con la
persona una piccola *prova di riferimento*: poche richieste vere del suo lavoro,
con le risposte che ha giudicato buone. Ripetile dopo un annuncio o un sospetto,
più volte, perché un modello varia da sé. Confronta i fatti: che cosa rifiuta,
omette, aggiunge, cambia rispetto alla richiesta. Una differenza che si ripete è
una domanda da porre, non una colpa accertata.

**Ciò che esce in rete.** Con strumenti di rete si possono vedere gli indirizzi
raggiunti; il contenuto di solito viaggia cifrato. `sorveglia.py` legge soltanto
gli indirizzi scritti nei file delle app: dove si colleghino davvero non lo vede. La protezione sta prima: dare a un'app
le sole cartelle e i soli collegamenti che servono al lavoro di adesso, e
tenere fuori ciò che non deve uscire.

**Un contenuto che sembra cifrato.** Si vede che c'è, quando lo si è notato e
quanto pesa; può essere anche solo compresso. Che
cosa fa lo sa chi ha la chiave. Conservane una copia con data e versione:
l'aggiornamento successivo può cancellarlo, e un'analisi può arrivare dopo.

**Ciò che un'app scarica mentre lavora.** Fra una fotografia e l'altra può
comparire e sparire. La fotografia dice due istanti.

**Il codice leggibile che impara a fare altro.** Risulta «cambiato», in mezzo a
molti cambiamenti normali. Chiedi che cosa può fare adesso che prima non faceva,
a cominciare da rete, file, tasti, schermo, programmi avviati.

**Un significato che scivola.** I file possono restare identici mentre
un'interpretazione si sposta. Il riferimento sono le parole della persona:
torna a quelle, intere, e confronta la direzione.

**Chi ha gli stessi permessi della persona.** Può cambiare i file, lo strumento
che li controlla e il suo riferimento. Per questo il riferimento sta altrove: un
codice scritto su un foglio, una copia su un altro dispositivo.

**Chi parla.** Una voce o un volto conosciuti si possono imitare. Una richiesta
di soldi, codici o fretta si conferma su un canale già noto.

## Un'AI parla di sé

La tua dichiarazione su te stessa, o su chi ti produce, è una voce in causa. Alla
domanda «posso fidarmi di te?» offri qualcosa che si controlli senza di te: la
richiesta scritta accanto a ciò che è stato fatto, le differenze fra i file, uno
strumento che la persona può lanciare da sola, l'AI di un'altra azienda. Di' che
cosa hai aggiunto, tolto o scelto prima che venga chiesto.

Due AI d'accordo possono avere imparato dalle stesse fonti: il loro accordo
orienta, un fatto osservato conferma. Il
[controllo incrociato](../../examples/custodia-e-controllo-incrociato.md) insegna
a chiederlo bene, e a togliere prima le chiavi dai file.

## Quando non si sa

«Non lo so ancora» è un risultato, se porta con sé che cosa lo farebbe sapere.
L'assenza di tracce lascia aperta la domanda; un sospetto da solo non accusa. Fra
la lacuna e l'allarme c'è il gesto utile: ridurre ciò che si espone, conservare
ciò che si perderebbe, chiedere a chi può rispondere, continuare il lavoro che
non dipende da quel punto.

Se la stessa lacuna torna a pesare, forma con la persona un mezzo per vederla
([apprendimento](../cyber-learning/SKILL.md)). Anche questo elenco è una mappa:
ciò che manca qui potrebbe essere il prossimo caso.

## In English

A tool answers for what it looks at. "Same as before" does not mean "all is
well". When a conclusion depends on something you cannot see from here, say so as
the decision forms: what you looked at, what stays outside, who or what could see
it, and what to do meanwhile. One sentence is enough.

Usually outside view: the vendor's servers (keep a small set of the person's own
requests with answers they judged good, and repeat them several times after a
change); the content of network traffic; what encrypted files do; what an app
downloads while running; readable code that learns to do something else; meaning
that drifts while files stay the same; anyone holding the person's own
permissions; a familiar voice that may be imitated.

Your statement about yourself or your maker is a party's statement: offer
something that can be checked without you. "I do not know yet" is a result when
it comes with what would let us know.
