# Input strutturati e destinatari HTTP / Structured inputs and HTTP recipients

## IT

Un input strutturato può rispettare il limite di byte e consumare troppe risorse durante parsing o validazione. Quando l'oggetto è un endpoint, l'owner del parser distingue volume, cardinalità, costo computazionale, autenticazione e controlli effettivamente attivati. Una patch disponibile non attesta configurazione, copertura o efficacia. Un client HTTP può inoltre seguire redirect e trasferire dati a un destinatario diverso senza una nuova scelta dell'agente: osserva policy, destinazione e dati propagati a ogni passaggio, compresi gli override di libreria. La richiesta iniziale autorizzata non dimostra l'autorità degli effetti derivati.

Un servizio di documenti può ricevere una richiesta formalmente entro i limiti ma costosa da validare. L'owner verifica i limiti sul parser effettivo in ambiente isolato. Un connettore può ricevere un redirect a un'altra origin: l'owner verifica con dati sintetici che la policy sia applicata alla destinazione reale e che non siano inoltrati dati non autorizzati. Non usare dati o credenziali reali per le prove. Gli advisory dei manutentori descrivono condizioni specifiche; aggiornare secondo la documentazione della versione utilizzata e verificare controlli attivi. Nessun ambiente è dichiarato affetto.

## EN

A structured input may meet the byte limit yet consume excessive resources during parsing or validation. For an endpoint, the parser owner distinguishes volume, cardinality, computational cost, authentication and actually enabled controls. An available patch does not establish configuration, coverage or effectiveness. An HTTP client may also follow redirects and transfer data to another recipient without a new agent decision: observe policy, destination and propagated data at each hop, including library overrides. An authorized initial request does not establish authority for derived effects.

A document service may accept a request within its formal limits that is expensive to validate. Its owner verifies effective parser limits in an isolated environment. A connector may receive a redirect to another origin: its owner uses synthetic data to verify policy at the actual destination and that unauthorized data is not forwarded. Do not use actual secrets or credentials for tests. Maintainer advisories describe specific conditions; update using the documentation for the installed version and verify enabled controls. No receiving environment is declared affected.

## Sources / Fonti

- [MCP TypeScript SDK, input complexity, 15 October 2026](https://github.com/modelcontextprotocol/typescript-sdk/security/advisories/GHSA-46jr-4wx8-v453)
- [MCP Python SDK, redirects, 2 October 2026](https://github.com/modelcontextprotocol/python-sdk/security/advisories/GHSA-5h93-6whr-6q8j)
- [MCP TypeScript SDK, redirects, 2 October 2026](https://github.com/modelcontextprotocol/typescript-sdk/security/advisories/GHSA-6prh-2h8m-c8cw)
