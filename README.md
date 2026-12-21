# siem-baseline

An application-agnostic, SIEM-neutral security logging baseline and coverage catalog. For any application, establish which security events must be collected, which sources are onboarded with evidence, and where gaps remain.

Reusable product baselines, event definitions and source IDs are shared across application stacks. Each application supplies its own component inventory, supplier relationships, applicability decisions and collection evidence.

The initial worked example is a fictional mortgage application using React, Node.js, Java/Tomcat, MongoDB and Oracle on Kubernetes and AWS. It demonstrates the generic model. Splunk is the first SIEM target. Elastic and Sentinel bindings may follow.

## Security logging taxonomy

The current design has seven domains, fourteen producing layers (L01–L14) and three cross-cutting categories (X1–X3). D6 covers supply chain and third parties, with related functional-layer coverage linked for each SaaS or supplier dependency. D7 covers AI models, inference, agents and tool integrations where applicable.

![Security logging taxonomy with domains, layers L01–L14 and cross-cutting controls](docs/diagrams/layer-model.svg)

## Getting started

- [Overview](docs/00-overview.md)
- [Taxonomy](docs/01-taxonomy.md)
- [Baseline method and mortgage example](docs/02-baseline-method.md)
- [Data model](docs/03-data-model.md)
- [Datasets and licensing](docs/04-datasets-and-vendoring.md)
- [Sanitisation](docs/05-sanitisation.md)
- [Scenarios](docs/06-scenarios.md)
- [Governance and gates](docs/07-governance-and-gates.md)
- [Roadmap and phase checklist](docs/08-roadmap.md)
- [Open questions](docs/09-open-questions.md)
- [Architecture decisions](docs/adr/)
- [Diagram library](docs/diagrams/README.md)

Phase 1 is documentation and directory scaffolding only. The model, catalog, app mapping and gap-report tooling will be implemented after explicit Phase 2 approval. See [agent instructions](AGENTS.md) before editing.

Only synthetic or sanitised information may enter this repository. See [SECURITY.md](SECURITY.md) for data-handling and incident procedures. Existing project licence is in [LICENSE](LICENSE); third-party notices and licences have a separate review process described in [NOTICE](NOTICE) and [docs/04](docs/04-datasets-and-vendoring.md).
