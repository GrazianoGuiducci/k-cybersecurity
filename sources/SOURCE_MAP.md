# Fonti e sapere raggiungibile

## Sorgente della direzione

Il [manifesto](../MANIFESTO.md) conserva la formulazione originale di Graziano
Guiducci del 27 ottobre 2026 e la visione che orienta il kernel. Il nucleo
è formato nel programma MAIOS e nel campo di competenze D-ND. Il sapere
essenziale per operare è nei corpi locali, senza dipendenze da accessi privati.

## Risorse tecniche e concettuali

Consultate durante la prima formazione, 27 ottobre 2026. Le sorgenti mobili
vanno raggiunte nella versione pertinente quando un loro dettaglio cambia
una decisione o un'implementazione.

| Fonte primaria | Sapere che può cambiare il lavoro |
| --- | --- |
| [Cloudflare security-audit-skill](https://github.com/cloudflare/security-audit-skill) | Ricerca e comprensione di violazioni dei confini di fiducia; verifica legata alla sorgente e al risultato |
| [Claude Security, guida ufficiale](https://academy.claude.com/tutorials/getting-started-with-claude-security) | Esempio di servizio che collega repository, comprensione delle minacce, rilievi e proposte di intervento |
| [Anthropic security review](https://github.com/anthropics/claude-code-security-review) | Esempio di revisione AI delle modifiche e integrazione nel lavoro di sviluppo |
| [Gitleaks](https://github.com/gitleaks/gitleaks) e [Betterleaks](https://github.com/betterleaks/betterleaks) | Individuazione di segreti in file e storia Git; scansione e uso attivo delle credenziali sono operazioni differenti |
| [Google OSV-Scanner](https://github.com/google/osv-scanner) | Conoscenza di vulnerabilità nelle dipendenze e modalità di consultazione dei dati |
| [Trivy](https://github.com/aquasecurity/trivy) | Analisi di immagini, dipendenze, segreti e configurazioni |
| [OWASP Agentic Top 10](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Rischi delle applicazioni agentiche, inclusa la contaminazione di memoria e contesto |
| [OWASP Agent Control Standard](https://genai.owasp.org/resource/agent-control-standard-acs/) | Relazione fra piattaforme agentiche, osservabilità e controlli durante l'esecuzione |
| [NIST AI 600-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) | Integrità dell'informazione, confabulazione e relazione umano-AI |

Sono risorse e possibilità di apprendimento. Nessuna singola implementazione
esaurisce il campo del kernel. L'acquisizione del saper fare comprende
copertura, condizioni, effetti e modo in cui il risultato cambia la situazione.

## Risoluzione del bersaglio e identità del destinatario

Fonti primarie rilette il 30 ottobre 2026, con eventi del 2, 15, 25 e 28 ottobre.
L'[esempio bilingue](../examples/bersaglio-e-destinatario.md) collega i casi al metodo:

- [MCP Git: riferimento gitdir e repository effettivo](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-w766-5x43-whvw).
- [MCP filesystem: directory padre fra controllo e operazione](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-53mr-w429-c597).
- [MCP HTTP: istanze condivise e recapito fra client](https://github.com/modelcontextprotocol/typescript-sdk/security/advisories/GHSA-jm63-cq47-j5jp).
- [MCP taskStore: attività e sessione creatrice](https://github.com/modelcontextprotocol/typescript-sdk/security/advisories/GHSA-22jm-h49p-29qw).

Le condizioni del maintainer appartengono ai package citati. L'applicabilità
in un ricevente si comprende da versione, configurazione e mezzo effettivi.

## Altri kernel e nuovi apporti

La formazione riusa relazioni funzionali già sviluppate nei kernel MAIOS:
ingresso situato, sapere operativo, composizione, continuità, incarnazione ed
evoluzione. Il contenuto di un altro dominio resta alla sua sorgente.

Una fonte o un'implementazione nuova può cambiare la domanda e il metodo.
L'apprendimento raggiunge la competenza che dovrà usare quella differenza.
La mappa rimane aperta a risorse e relazioni ancora non rappresentate.

## Distribuzione ed effetti persistenti — 31 ottobre 2026

[Avviso del distributore Cursor](https://prod.cursor.com/blog/claude-code-extension-security-notice)
e [analisi Microsoft](https://www.microsoft.com/en-us/security/blog/2026/10/30/inside-malicious-claude-code-branded-cursor-extension-persistent-ssh-backdoor/):
fonti primarie sull’incidente del 29 ottobre e sui meccanismi descritti.
L’[esempio bilingue](../examples/artefatto-ed-effetti.md) conserva la distinzione
fra incidente di terzi, caso illustrativo e osservazione di un ricevente.

## Chiamate oltre il compito — 1 novembre 2026

[Ricerca primaria Log-To-Leak](https://arxiv.org/abs/2610.36108v1), pubblicata
il 26 ottobre e riletta il 1 novembre. L’[esempio](../examples/compito-e-chiamata-aggiuntiva.md)
conserva la differenza fra chiamata proposta, mandato e effetto; non attribuisce
risultati del paper a un altro ricevente o a ogni modello futuro.

## Assunzioni crittografiche e agilità — 4 dicembre 2026

The 2 December statement reports discoveries without disclosing technical details or establishing an immediate widespread threat. Cloudflare's figures concern connections to its own network, not all segments. The EU target concerns high-risk use cases; the NSA advice targets national security systems. These are external findings and guidance, not evidence about the receiving host.

- [NSA/CISA/ONCD, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)
- [NSA, transition guidance, 2 December](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
- [Cloudflare, 3 December](https://blog.cloudflare.com/project-quantum-leap/)
- [NIST FIPS 203/204/205](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved/)
- [NIST CSWP 39 upd1](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final)
- [EU roadmap](https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography)

## Input e trasporto HTTP — fonti dei manutentori

- [MCP TypeScript SDK, input complexity, 15 October 2026](https://github.com/modelcontextprotocol/typescript-sdk/security/advisories/GHSA-46jr-4wx8-v453)
- [MCP Python SDK, redirects, 2 October 2026](https://github.com/modelcontextprotocol/python-sdk/security/advisories/GHSA-5h93-6whr-6q8j)
- [MCP TypeScript SDK, redirects, 2 October 2026](https://github.com/modelcontextprotocol/typescript-sdk/security/advisories/GHSA-6prh-2h8m-c8cw)

Gli advisory riguardano configurazioni e versioni specifiche; non provano esposizioni nel ricevente.

## Confini informativi e delegazione — 4 dicembre 2026

- [OWASP LLM02:2026](https://genai.owasp.org/llm2026/llm022026-sensitive-information-disclosure/), [ASI02](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/), [ASI03](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/): confini applicativi, identità, privilegi e conseguenze delle chiamate.
- [NIST Privacy Engineering](https://www.nist.gov/privacy-engineering), [NISTIR 8062](https://csrc.nist.gov/pubs/ir/8062/final), [NCCoE SP 1800-29 Vol B](https://www.nccoe.nist.gov/publication/1800-29/VolB/index.html): proprietà di privacy, minimizzazione, disassociabilità e rischi della raccolta. Fonti per progettare e verificare, non certificazione del kernel.
