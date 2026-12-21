# siem-baseline

An application-agnostic, SIEM-neutral security logging baseline and onboarding assessment built around the complete MITRE ATT&CK® knowledge base.

**Purpose:** determine which security telemetry an application requires, which sources and events are actually collected and usable, and what gaps remain. ATT&CK supplies the maintained detection, analytic and telemetry knowledge. This repository supplies local classification, requirement decisions, application inventory and collection evidence.

## Architecture

![ATT&CK-first logging assessment](docs/diagrams/attack-first-pipeline.svg)

Use a version-pinned complete ATT&CK knowledge base for Enterprise, Mobile and ICS. Reuse techniques, detection strategies, analytics, Data Components and log-source references to discover candidate requirements. Review mappings to concrete product streams, apply local policy and priority, and compile the baseline for each application. Additional requirements such as business audit, supplier assurance, collection health and retention can be defined locally.

The initial worked example is a fictional mortgage application using React, Node.js, Java/Tomcat, MongoDB and Oracle on Kubernetes and AWS. Any application can use the same catalog and reporting model.

## Security logging taxonomy

![Seven domains, fourteen producing layers and three cross-cutting categories](docs/diagrams/layer-model.svg)

## Design documents

- [Overview and repository structure](docs/00-overview.md)
- [Complete ATT&CK knowledge base and acquisition](docs/10-attack-knowledge-base.md)
- [Taxonomy](docs/01-taxonomy.md)
- [Baseline compilation and gap calculation](docs/02-baseline-method.md)
- [Data model and YAML contracts](docs/03-data-model.md)
- [Supplementary datasets and vendoring](docs/04-datasets-and-vendoring.md)
- [Sanitisation](docs/05-sanitisation.md)
- [Scenarios and detection validation](docs/06-scenarios.md)
- [Governance and gates](docs/07-governance-and-gates.md)
- [Roadmap](docs/08-roadmap.md)
- [Open questions and verification](docs/09-open-questions.md)
- [Architecture decisions](docs/adr/)
- [Diagram library](docs/diagrams/README.md)

## Project status

Phase 1 redesign covers documentation and directory scaffolding. Implementation of the complete KB acquisition and indexing, mappings, baseline compiler and gap report begins after explicit Phase 2 approval. See [AGENTS.md](AGENTS.md) before editing.

Keep upstream ATT&CK knowledge in a versioned, integrity-checked external cache. Keep raw production logs, credentials and sensitive working files outside the repository. See [SECURITY.md](SECURITY.md), [NOTICE](NOTICE) and [LICENSES](LICENSES/) for data handling and attribution.
