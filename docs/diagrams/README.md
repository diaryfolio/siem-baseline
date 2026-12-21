# Diagram library

These diagrams describe the planned model and workflows. Illustrative stack and evidence examples are synthetic design sketches.

| Diagram | Purpose | Location |
| --- | --- | --- |
| Layer model (SVG and Mermaid) | Domains, L01–L14 and the cross-cutting band | [Layer model](layer-model.md) |
| Mortgage application worked example (SVG) | Example component-to-layer mapping for one application | [Baseline method](../02-baseline-method.md#mortgage-app-worked-example) |
| Gap analysis (SVG) | Compare required events with verified observations | [Baseline method](../02-baseline-method.md#gap-calculation) |
| Project overview (Mermaid) | Catalog, application mapping and validation | [Overview](../00-overview.md#how-the-pieces-fit) |
| Delivery and supply-chain classification (Mermaid) | Pipeline, trust, registry and scanner sources | [Taxonomy](../01-taxonomy.md#distinguish-the-producing-streams) |
| Third-party dependency classification (Mermaid) | Supplier-specific and functional-layer coverage | [Taxonomy](../01-taxonomy.md#classifying-saas-and-third-party-vendors) |
| AI models, agents and MCP (Mermaid) | Inference, tool access, credential and supplier source boundaries | [Taxonomy](../01-taxonomy.md#ai-models-agents-and-mcp) |
| Managed and self-hosted brokers (Mermaid) | Data/control-plane sources and producer classification | [Taxonomy](../01-taxonomy.md#kafka-event-hubs-and-sqs-worked-example) |
| Gap-report calculation (Mermaid) | Required versus observed coverage and rollups | [Baseline method](../02-baseline-method.md#gap-calculation) |
| Entity relationships (Mermaid) | Taxonomy, sources, events, application evidence and samples | [Data model](../03-data-model.md#entity-relationships) |
| ATT&CK relationships (Mermaid) | Optional event context, baseline links and separately tested detection evidence | [Data model](../03-data-model.md#mitre-attck-relationships) |
| Repository and data flow (Mermaid) | Repository zones, inputs and outputs | [Repository and data flow](repo-data-flow.md) |
| Sample provenance and vendor sync (Mermaid) | Traceable imports, derived samples and human review | [Datasets](../04-datasets-and-vendoring.md#sample-provenance-flow) |
| Sanitisation and correlation (Mermaid) | External working zone, deterministic checks and preserved relationships | [Sanitisation](../05-sanitisation.md#pseudonymisation) |
| Windows and cross-layer scenarios (Mermaid) | Event sequence, timings and expected correlation | [Scenarios](../06-scenarios.md) |
| Review and merge (Mermaid) | Blocking PR checks, advisory findings and approvals | [Governance](../07-governance-and-gates.md#review-and-merge-flow) |
| Delivery sequence (Mermaid) | Six-phase roadmap and approval gates | [Roadmap](../08-roadmap.md#delivery-sequence) |

SVGs are standalone text-based diagrams embedded with relative paths. Mermaid definitions live in the relevant design pages so changes to the design and diagram can be reviewed together.
