# Protezioni che evolvono / Evolving protections

## Caso illustrativo IT

Un'organizzazione usa una CDN. Il browser negozia uno scambio di chiavi ibrido post-quantistico; il certificato è classico e non conosciamo il trasporto CDN-origin. Non dichiarare l'intero servizio post-quantistico. Una protezione può perdere adeguatezza anche a codice e configurazione invariati: nuove capacità di calcolo o conoscenze possono modificare le assunzioni da cui dipende. Quando pertinente, distingui confidenzialità, autenticità e integrità; durata del segreto e della fiducia, tempo di migrazione, assunzione tecnica, implementazione reale, segmenti, dipendenze e sostituibilità. Un canale con scambio chiavi post-quantistico può mantenere certificati classici o un tratto successivo non qualificato. Una scoperta teorica non equivale a un attacco pratico né a un incidente locale. L'owner tecnico osserva in modo autorizzato librerie, configurazioni, protocolli, firme, radici di fiducia e vendor; usa standard supportati e prove isolate di compatibilità, negoziazione, autenticazione, continuità e recupero per formare la transizione.

Per un inventario autorizzato: risorsa e proprietà; uso e algoritmo; versione/configurazione osservata e fonte; segmento; owner; durata richiesta; dipendenza/aggiornabilità; evidenza e prossimo test. Nessun segreto va nel registro. La migrazione è una decisione dell'owner; esercizio isolato con rollback e dati sintetici. ML-KEM (FIPS 203) stabilisce chiavi; ML-DSA (204) e SLH-DSA (205) sono firme. Nessuna rottura generale di RSA/ECC o immunità futura PQC dimostrata dalle notizie.

## Illustrative case EN

An organization uses a CDN. The browser negotiates hybrid post-quantum key establishment; the certificate is classical and the CDN-origin transport is unknown. Do not label the entire service post-quantum. A protection mechanism may become inadequate even if code and configuration do not change: new computational capabilities or knowledge can alter its assumptions. Where relevant, distinguish confidentiality, authenticity and integrity; the lifetime of secrets and trust, migration time, technical assumptions, actual implementation, segments, dependencies and replaceability. Post-quantum key establishment can coexist with classical certificates or an unverified subsequent connection. A theoretical discovery is not a practical attack or evidence of a local incident. The technical owner makes authorized observations of libraries, configurations, protocols, signatures, trust roots and vendors; uses supported standards and isolated interoperability, negotiation, authentication, continuity and recovery tests to shape a transition.

For an authorized inventory record resource and property; use and algorithm; observed version/configuration and source; segment; owner; required lifetime; dependency/updateability; evidence and next test. Keep secrets out of the register. Migration is the owner's decision; isolate exercises and use synthetic data and controlled rollback. ML-KEM (FIPS 203) establishes keys; ML-DSA (204) and SLH-DSA (205) are signature standards. No general break of RSA/ECC or future immunity of PQC is demonstrated by the news.

## Sources / Fonti

The 2 December statement reports discoveries without disclosing technical details or establishing an immediate widespread threat. Cloudflare's figures concern connections to its own network, not all segments. The EU target concerns high-risk use cases; the NSA advice targets national security systems. These are external findings and guidance, not evidence about the receiving host.

- [NSA/CISA/ONCD, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)
- [NSA, transition guidance, 2 December](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
- [Cloudflare, 3 December](https://blog.cloudflare.com/project-quantum-leap/)
- [NIST FIPS 203/204/205](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved/)
- [NIST CSWP 39 upd1](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final)
- [EU roadmap](https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography)
