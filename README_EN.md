# K-Cybersecurity

**A kernel for developing system awareness and security capabilities through real work.**

K-Cybersecurity connects technical, physical, cognitive and semantic security.
It gives an operating LLM or agent a semantic core, practical competence
knowledge and a way to learn from consequences while its environment changes.

Security of AI systems and security through AI systems reinforce each other. A system that helps protect people, data, infrastructure, services and work must also preserve its own ability to understand, act and learn. Security participates in the formation of competences, decisions and tools, not only in checking results.

It is a competence resource for working with people and security tools, not a replacement for technical controls.

The [founding manifesto](MANIFESTO.md) preserves Graziano Guiducci's original
Italian vision: a system should recognize what is happening, respond beyond
its existing defensive capabilities and potentially counterattack. The horizon
also includes stopping an attacker and helping bring them to justice. This
vision guides the development of new capabilities and means.

## Which of the 35 files changed again?

Two reviews gave us the same total. Two files had changed again. That observation
led to [presidio.py](docs/PRESIDIO.md#english). It compares fingerprints with
reviewed differences, flags possible credentials in unchanged files and reads
Defender status on Windows. You can leave it running in a terminal. With app
checks enabled, it reviews apps more frequently after a risk signal.
[Umber Finch](examples/app-che-si-aggiornano.md) illustrates why the first
snapshot matters before the next update.

## What changed inside your AI apps

An update can bring into a program things its user does not see. The included tool
takes a picture of the AI apps on your computer and, after an update, reports what
appeared. It only reads and sends nothing over the network.

```bash
python tools/sorveglia.py --lang en
```

[The case, how to use it and what it does not see](examples/app-che-si-aggiornano.md).

## What changed in what steers the AI

Instructions, memories, skills and automatic programs are files, and a line added
there applies to all later work. The custody tool shows what changed since the
person last looked, and names files that seem to hold a key in clear text.

```bash
python tools/custodia.py --lang en
```

[How to use it, and how to have one AI examined by another](examples/custodia-e-controllo-incrociato.md#english) ·
[Observation limits](skills/cyber-observation-limits/SKILL.md#in-english) ·
[Simple defences for everyone](docs/DIFESE_SEMPLICI.md#english)

## Start in your own environment

Make this folder readable to your assistant and ask:

> Start K-Cybersecurity from BOOT.md. Understand our system and what I want to
> protect. Use the available competences and means, develop the knowledge we
> need, and preserve what makes future work more capable. Our system is
> [context], my intent is [direction], and the action mandate is [scope].

The receiver builds its situated incarnation: context, access, capabilities,
working knowledge and continuity belong to that instance. The public core
carries reusable knowledge and can learn from suitable contributions.

## Explore the kernel

- [BOOT](BOOT.md) restores the operating relation.
- [KERNEL](KERNEL.md) connects awareness, protection, response and learning.
- [COMPETENCES](COMPETENCES.md) reaches five substantive competence bodies.
- [Incarnation](docs/INCARNATION.md) helps an LLM organize its own operation.
- [Companies and consulting](docs/COMPANIES.md) connects adoption to real work.
- [Sources](sources/SOURCE_MAP.md) makes external resources reachable.

Version **0.2.8** develops the initial LLM-first core, expressed in readable Markdown
and a small discovery manifest. Its detailed operating documents are currently in Italian.
[Italian entry](README.md) · [Current direction](CURRENT.md)

## Security during everyday work

The kernel's current method helps an agent distinguish **information, embedded instructions, and actual authority**, trace how content changes across tools and agents, and recognize when a functional change affects existing safeguards. The same faculty can examine whether the kernel's own security knowledge is reaching the work that needs it.

[Security during work (Italian guide)](docs/SECURITY_IN_OPERATION.md) · [Illustrative migration scenario (Italian)](examples/security-through-changes.md) · [Changes](CHANGELOG.md)

## Source, delegation and host execution

A document may remain unchanged while permission to act is revoked; the source may instead change during a delegated operation. K-Cybersecurity makes **the source accepted at the effect**, **current authorization** and **the actual host result** distinguishable. An intact audit log, an agent's proposal and the host's protection have different evidence.

The same method reaches cases where **configuration starts tools before model interpretation** or a suspended action **resumes after an approval**.

[Source and delegation example](examples/fonte-delega-ed-effetto.md) · [Configuration and resumed approvals](examples/configurazione-e-ripresa.md)

## Use and licensing

Personal and other noncommercial use is free under [LICENSE](LICENSE).
Every commercial use requires a separate commercial license, including resale,
paid services, consulting, business operations, and integration into commercial
systems to improve their security. [Licensing guide](docs/LICENSING.md).

## Method and adaptable cases

The kernel includes actual provenance, content that changes over time,
propagation between assistants, and control integrity through changes
and delegation.

[Operating guide and three illustrative cases](docs/OPERATING_GUIDE.md) ·
[Periodic security evolution](docs/EVOLUTION.md#periodic-security-evolution--english).

## Resolved target and recipient

The kernel also follows the object actually reached by a tool and the intended
recipient of results. An authorized path can resolve to another resource; an
authentic response can belong to a different session. The integration competence
keeps the mandate connected to the target and delivery, while preserving
legitimate links and cooperation.

[Bilingual target and recipient example](examples/bersaglio-e-destinatario.md)

[Executed package and persistent effects: example and sources](examples/artefatto-ed-effetti.md).

[Successful task and additional call: example and source](examples/compito-e-chiamata-aggiuntiva.md).

## Evolving protections

[Evolving protections](examples/protezioni-che-evolvono.md) and [HTTP inputs and recipients](examples/input-e-destinatari-http.md) develop new operational relationships. K-Cybersecurity is in development; contributions, testing and support from security, cryptography, infrastructure and AI practitioners are welcome. Commercial use remains subject to a separate license.

[Delegation and knowledge](examples/delegazione-e-conoscenza.md) explores how to develop new protections and safeguard relationships between information when systems collaborate with other models.
