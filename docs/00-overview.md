# Overview

## Agent do and don't

- Do read [AGENTS.md](../AGENTS.md), the roadmap and relevant ADRs before editing.
- Do record requirement drivers, stable IDs, review evidence and open questions.
- Do work in the current approved phase and stop at its gate.
- Do use synthetic or approved sanitised information.
- Don't commit raw captures, secrets or real customer or infrastructure identifiers.
- Don't edit vendored bytes by hand, use them directly in scenarios, or bypass a CI control.

## Purpose

The security blitz needs a repeatable way to answer which security logs an application stack must collect, which are onboarded and what is missing. Operations teams need a product-level checklist; security architects need coverage across layers; management needs a domain-level view of gaps and accountability.

The first deliverable is a baseline catalog, an application mapping and a gap report. Reviewed atomic log samples and sequenced scenarios later support parsing, detection and collection validation. Splunk is the initial SIEM. Elastic and Sentinel are possible targets, using separate bindings over the same baseline.

## Scope and non-goals

The catalog covers identity, edge/network, application/data, platform/infrastructure and engineering domains plus cross-cutting time, health, tooling and external sources. Model each deployed component and resolve the sources it produces or relies on. Require minimum event types and evidence of usable collection for each applicable baseline item.

The reference stack is a mortgage web application with a React frontend, Node.js and Java/Tomcat services, MongoDB and Oracle databases, hosted on Kubernetes on AWS. Surrounding identity, network, delivery and security tooling are discovery items for the worked example.

This project does not build a SIEM, detection engine, log shipper, attack-technique-organised dataset collection or general-purpose upstream replay framework. Existing upstream projects supply reusable artifacts and emulation where appropriate.

## How the pieces fit

```mermaid
flowchart LR
  Model["Taxonomy and tiers"] --> Catalog["Product baseline and events"]
  Catalog --> Gap["Gap report"]
  App["Application stack and collection evidence"] --> Gap
  Binding["SIEM bindings"] --> App
  Gap --> Decision["Coverage priorities and owners"]
  Catalog --> Curate["Curated samples"]
  Curate --> Scenario["Scenario expectations"]
  Scenario -. "Validation evidence" .-> App
```

The catalog is the left-hand side of the coverage calculation. The right-hand side is an application's component inventory, source applicability and evidence of onboarding. A baseline or binding alone cannot prove collection. The gap report highlights missing, incomplete and unverified items. Samples, ingestion checks and scenario assertions can strengthen the evidence during later phases.

## Glossary

| Term | Meaning |
| --- | --- |
| Domain | Management grouping of related layers (D1–D5). |
| Layer | Technical producing system category (L01–L10). |
| Cross-cutting | Independent category applicable across layers (X1–X4). |
| Log source | A distinct stream or producer-defined family of logs with a stable ID. |
| Baseline item | Required source with minimum events, tier, accountable owner and requirement driver. |
| Event registry | Product-specific definitions of security events and required fields. |
| Requirement driver | Documented reason for collection, such as an ATT&CK data source, PCI-DSS control, CIS recommendation or internal policy. |
| SIEM binding | Platform-specific representation of a neutral source or event with parser and validation details. |
| Onboarded | Required events are arriving and meet the agreed acceptance checks, supported by dated evidence. |
| Atomic sample | A small, traceable, sanitised log example representing one event. |
| Scenario | A time-ordered set of events or emulation actions with expectations and correlated bindings. |
| Vendor zone | Immutable, reviewed snapshots of selected upstream files. |
| Own zone | Project-controlled synthetic or sanitised samples with provenance. |

## Design and delivery

Read [taxonomy](01-taxonomy.md), [baseline method](02-baseline-method.md) and [data model](03-data-model.md) for the core design. [Datasets](04-datasets-and-vendoring.md), [sanitisation](05-sanitisation.md) and [scenarios](06-scenarios.md) govern later fixture work. [Governance](07-governance-and-gates.md) establishes repository ownership and required checks. The [roadmap](08-roadmap.md) defines the phase gates, with unresolved decisions in [open questions](09-open-questions.md). See the [architecture decisions](adr/) and [diagram library](diagrams/README.md) for supporting rationale and relationships.
