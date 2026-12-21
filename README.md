# siem-baseline

An application-agnostic, SIEM-neutral assessment of required security telemetry and actual onboarding, powered by the complete MITRE ATT&CK® knowledge base.

![ATT&CK-first logging assessment](docs/diagrams/attack-first-pipeline.svg)

ATT&CK already maintains techniques, detection strategies, analytics, Data Components and log-source references. Use all three pinned collections (Enterprise, Mobile and ICS) to discover telemetry automatically. A small local policy classifies and selects requirements, including any genuine gaps in the upstream knowledge. Compare those requirements with application-specific evidence to identify missing or incomplete collection.

## Minimal repository

| Path | Purpose |
| --- | --- |
| attack.lock.yaml | Pinned ATT&CK release and integrity metadata |
| baseline.yaml | Shared reporting taxonomy, policy, reusable source rules and local additions |
| apps/&lt;app&gt;.yaml | Inventory, scope decisions and dated collection evidence for any application |
| tools/ | One acquisition, query and assessment tool |
| reports/ | Generated requirements, discovery findings and gap report |
| docs/ | Design and implementation gates |

The YAML files and tool are Phase 2 deliverables. Public STIX bundles and derived indexes live in a verified external cache. Generated reports are ignored by Git.

## Reporting taxonomy

![Seven domains, fourteen producing layers and three cross-cutting categories](docs/diagrams/layer-model.svg)

The local taxonomy classifies actual telemetry producers. ATT&CK references and native stream/selectors identify the requirements. The initial example is a fictional mortgage application, and the same inputs support any application.

## Design

- [Taxonomy](docs/01-taxonomy.md)
- [Baseline and gap assessment](docs/02-baseline-method.md)
- [Minimal data contracts](docs/03-data-model.md)
- [ATT&CK source verification and acquisition](docs/10-attack-knowledge-base.md)
- [Roadmap, decisions and approval gates](docs/08-roadmap.md)
- [Security and data handling](SECURITY.md)

Phase 1 is design and scaffolding. Implementation starts upon explicit Phase 2 approval. See [AGENTS.md](AGENTS.md) and [NOTICE](NOTICE).
