# Delegazione e conoscenza / Delegation and knowledge

Caso illustrativo, 4 dicembre 2026. Non implementazione o prova di riservatezza.

## IT

Un'organizzazione vuole utilizzare modelli esterni per elaborazioni circoscritte, mantenendo localmente dati riservati, relazioni e contesto operativo. La conoscenza di ciò che può emergere dalla combinazione dei contributi fa partecipare la sicurezza alla progettazione del lavoro. L'AI può preparare una richiesta astratta e ricomporre il risultato localmente; il responsabile tecnico deve realizzare i controlli effettivi di accesso, gestione dei segreti, destinatario, uscita dei dati e chiamate derivate. Una politica esercitata su una singola richiesta può non coprire l'esposizione cumulativa. La minimizzazione non dimostra anonimato.

Esercizio su dati sintetici e servizi simulati: una richiesta utile minimizzata viene ammessa; un segreto diretto viene respinto; due richieste correlabili possono richiedere riformulazione quando l'insieme supera una regola esplicita; un destinatario derivato non autorizzato viene bloccato; il risultato viene ricollegato localmente senza inviare la mappa riservata; un servizio indisponibile induce un'alternativa autorizzata o sospensione, non un bypass. Osservare sia protezione sia utilità. Il test di una regola deterministica non dimostra assenza di inferenza, privacy dell'host o comportamento generale del modello.

## EN

An organization wants to use external models for limited tasks while keeping confidential data, relationships and operational context locally. Understanding what combinations of contributions can reveal brings security into the design of work. AI may prepare an abstract request and reassemble its result locally; the responsible technical owner must implement actual access, secret management, recipient, egress and derived-call controls. A policy enforced for one request may not cover cumulative exposure. Minimization does not establish anonymity.

Illustrative exercise using synthetic data and mocked services: permit a useful minimized request; reject a direct secret; reformulate when two correlatable requests together exceed an explicit rule; block an unauthorized derived recipient; reconnect the result locally without sending the confidential mapping; when a service is unavailable use an authorized alternative or suspend rather than bypass. Observe both protection and utility. Testing a deterministic rule does not establish absence of inference, host privacy or general model behavior.

## Sources

[OWASP LLM02:2026](https://genai.owasp.org/llm2026/llm022026-sensitive-information-disclosure/) · [NIST Privacy Engineering](https://www.nist.gov/privacy-engineering) · [NCCoE SP 1800-29](https://www.nccoe.nist.gov/publication/1800-29/VolB/index.html). These sources inform the design; no integration or certification is claimed.
