# Overview

## Agent do and don't

- Do read [AGENTS.md](../AGENTS.md), the roadmap and relevant ADRs before editing.
- Do record requirement drivers, stable IDs, review evidence and open questions.
- Do work in the current approved phase and stop at its gate.
- Do use synthetic or approved sanitised information.
- Don't commit raw captures, secrets or real customer or infrastructure identifiers.
- Don't edit vendored bytes by hand, use them directly in scenarios, or bypass a CI control.

## Purpose

The security blitz needs a repeatable way to assess security logging across any application stack, regardless of industry, product selection, hosting model or SIEM. For each application, establish which security logs must be collected, which are onboarded and what is missing. Operations teams need a product-level checklist; security architects need coverage across layers; management needs a domain-level view of gaps and accountability.

The first deliverable is a baseline catalog, an application mapping and a gap report. Reviewed atomic log samples and sequenced scenarios later support parsing, detection and collection validation. Splunk is the initial SIEM. Elastic and Sentinel are possible targets, using separate bindings over the same baseline.

## Scope and non-goals

The catalog covers identity, edge/network, application/data, platform/infrastructure, software delivery, supply chain & third parties, and AI & agentic systems domains plus cross-cutting time, health and tooling. Model each deployed component and resolve the sources it produces or relies on. Require minimum event types and evidence of usable collection for each applicable baseline item.

The catalog describes reusable products, producing sources and security events. Software delivery and supply chain & third parties have independent domains and coverage roll-ups. The latter covers dependency/artifact integrity and supplier-specific SaaS and third-party activity; related functional-layer coverage is linked to each external dependency. D7 covers AI-specific model/inference and agent/tool-access audit streams. Conventional authentication, infrastructure, data-access and supplier-specific streams retain their own producing layers. Each application has its own mapping and evidence under apps/. An application can select any combination of registered products, versions and applicable layers. The gap-report mechanism evaluates the selected mapping and handles unresolved products or applicability as discovery findings.

The first worked example is a fictional mortgage web application with a React frontend, Node.js and Java/Tomcat services, MongoDB and Oracle databases, hosted on Kubernetes on AWS. Surrounding identity, network, delivery, artifact integrity, SaaS/third-party services and security tooling are discovery items for this example. Its component choices guide the initial catalog increment; subsequent applications can reuse existing product baselines and extend the catalog with other products.

This project does not build a SIEM, detection engine, log shipper, attack-technique-organised dataset collection or general-purpose upstream replay framework. Existing upstream projects supply reusable artifacts and emulation where appropriate.

## How the pieces fit

```mermaid
flowchart LR
  Model["Taxonomy and tiers"] --> Catalog["Product baseline and events"]
  Catalog --> Gap["Gap report per selected application"]
  AppA["Application A inventory and evidence"] --> Gap
  AppB["Application B inventory and evidence"] --> Gap
  Binding["SIEM bindings"] --> AppA
  Binding --> AppB
  Gap --> Decision["Coverage priorities and owners"]
  Gap --> Suppliers["D6 supplier dependency view"]
  Catalog --> Curate["Curated samples"]
  Curate --> Scenario["Scenario expectations"]
  Scenario -. "Validation evidence" .-> AppA
  Scenario -. "Validation evidence" .-> AppB
```

The catalog is the left-hand side of the coverage calculation. The right-hand side is the selected application’s component inventory, source applicability and evidence of onboarding. Each application is evaluated independently against the shared catalog. A baseline or binding alone cannot prove collection. The gap report highlights missing, incomplete and unverified items. Samples, ingestion checks and scenario assertions can strengthen the evidence during later phases.

## Glossary

| Term | Meaning |
| --- | --- |
| Domain | Management grouping of related layers (D1–D7). |
| Layer | Technical producing system category (L01–L14). |
| Cross-cutting | Independent category applicable across layers (X1–X3). |
| Log source | A distinct stream or producer-defined family of logs with a stable ID. |
| Baseline item | Required source with minimum events, tier, accountable owner and requirement driver. |
| Event registry | Product-specific definitions of security events, required fields and optional reviewed ATT&CK relationships. |
| ATT&CK Data Component | A telemetry concept associated with detection context, referenced by DC identifier when an event provides the relevant observable. |
| Requirement driver | Documented reason for collection, such as an ATT&CK Data Component or detection reference, PCI-DSS control, CIS recommendation or internal policy. |
| SIEM binding | Platform-specific representation of a neutral source or event with parser and validation details. |
| Onboarded | Required events are arriving and meet the agreed acceptance checks, supported by dated evidence. |
| Atomic sample | A small, traceable, sanitised log example representing one event. |
| Scenario | A time-ordered set of events or emulation actions with expectations and correlated bindings. |
| Supplier relationship | Application-specific linkage to an external service or dependency, including relevant functional-layer and supplier-specific coverage. |
| MCP | Model Context Protocol, an interface for accessing tools, resources and prompts. Classify dedicated agent/tool audit under L14. |
| Model tokens | Numeric model input/output usage units. Credential tokens grant access and are confidential secrets; their lifecycle and validation audit belong with the relevant identity producer. |
| Vendor zone | Immutable, reviewed snapshots of selected upstream dataset files. |
| Own zone | Project-controlled synthetic or sanitised samples with provenance. |

## Design and delivery

Read [taxonomy](01-taxonomy.md), [baseline method](02-baseline-method.md) and [data model](03-data-model.md) for the core design. [Datasets](04-datasets-and-vendoring.md), [sanitisation](05-sanitisation.md) and [scenarios](06-scenarios.md) govern later fixture work. [Governance](07-governance-and-gates.md) establishes repository ownership and required checks. The [roadmap](08-roadmap.md) defines the phase gates, with unresolved decisions in [open questions](09-open-questions.md). See the [architecture decisions](adr/) and [diagram library](diagrams/README.md) for supporting rationale and relationships.
