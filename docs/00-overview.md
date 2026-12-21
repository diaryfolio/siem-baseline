# Overview

## Agent do and don't

- Read [AGENTS.md](../AGENTS.md), the approved roadmap and relevant ADRs.
- Use the complete versioned MITRE ATT&CK® knowledge base for detection and telemetry discovery.
- Review source mapping, applicability and requirement decisions before making a baseline mandatory.
- Keep actual collection evidence distinct from upstream detection guidance.
- Use approved synthetic or sanitised metadata, report unresolved items, and comply with phase and review gates.

## Purpose

For any application stack, identify required security telemetry, verified onboarding and outstanding gaps. The project supports security architects, SIEM/platform teams, application owners and management with a reproducible, product-aware assessment.

ATT&CK already describes adversary techniques, detection strategies, platform analytics, Data Components and granular log-source references. This repository consumes the complete Enterprise, Mobile and ICS knowledge graph and adds local decisions and operational evidence to determine what must be collected for a particular deployment.

## Core architecture

![ATT&CK-first architecture](diagrams/attack-first-pipeline.svg)

The complete official KB is retrieved from one pinned release, verified and indexed locally. The source extraction retains upstream log-reference identity, analytic relationships, platform information and provenance. A reviewed local mapping resolves that input to concrete product streams and event selectors under the taxonomy.

A logging profile determines which applicable ATT&CK inputs are required. Reusable local product requirements supplement ATT&CK for business audit, supplier security, AI telemetry, collection health, investigation and retention. The compiler combines these with the application's actual component inventory, roles and choices. It emits independent required and candidate/discovery views.

The gap report joins compiled mandatory requirements to dated source/event/field evidence for the selected application and SIEM target. It reports collection status, coverage priority, supplier linkage and affected ATT&CK analytics. Detection validation requires separate test evidence.

```mermaid
flowchart LR
  KB["Complete pinned ATT&CK KB"] --> Extract["Log-source and context index"]
  Extract --> Candidate["Discovery candidates"]
  Mapping["Reviewed product/source mappings"] --> Candidate
  Profile["Approved logging profile"] --> Compiler["Baseline compiler"]
  Candidate --> Compiler
  Local["Local supplemental requirements"] --> Compiler
  App["Selected application, role and supplier inventory"] --> Compiler
  Compiler --> Required["Required telemetry"]
  Compiler --> Review["Unreviewed or unresolved candidates"]
  Evidence["Dated collection evidence"] --> Gap["Gap report"]
  Required --> Gap
  Review --> Gap
  Gap --> Summary["Domain, layer, D6 and ATT&CK views"]
```

## Project scope

The complete upstream KB includes tactics, techniques, sub-techniques, detection strategies, analytics, Data Components, groups, software, campaigns, mitigations, relationships and collection metadata. Preserve all of it in the verified knowledge cache. Use detection/log-source relationships for candidate extraction and threat-context relationships for profile selection and explanation. Active objects participate in current views; historical/revoked/deprecated content remains available for traceability.

The local taxonomy has seven management domains, fourteen producing layers and three cross-cutting categories. It covers identity, edge/network, application/data, hosting, software delivery, supply chain/third parties and AI/agent systems. Each source has one producing-layer or cross-cutting ID.

Splunk is the first SIEM binding target. Elastic and Sentinel are possible later bindings. Library products, requirement profiles, application identities and source IDs remain platform-neutral.

The first worked example is a fictional mortgage application with React, Node.js and Java/Tomcat, MongoDB and Oracle, Kubernetes and AWS. Other applications can use different products, including Mobile, ICS or AI/MCP components where applicable. The example guides the initial catalog increment, and the same compiler and gap-report contracts serve any valid app mapping.

The design stays focused on source requirements and verifiable collection. Use existing ATT&CK tools for threat knowledge, Splunk/Elastic fixtures where approved, and existing emulation projects for execution tests.

## Repository structure

```text
siem-baseline/
  README.md, AGENTS.md, CLAUDE.md, SECURITY.md, NOTICE, LICENSES/
  docs/
  knowledge/
    attack.lock.yaml
  model/
    domains.yaml, layers.yaml, crosscutting.yaml, tiers.yaml, schema/
  catalog/
    products/<vendor>/<product>/
      product.yaml, sources.yaml, events.yaml, requirements.yaml
    paired-sources.yaml
  mappings/
    attack/<vendor>/<product>.yaml
    fixtures/<provider>.yaml
  profiles/<profile>.yaml
  apps/<application>.yaml
  data/
    vendor/<provider>/
    vendor.lock.yaml
    own/<vendor>/<product>/<log-type>/<format>/
  scenarios/{benign,adversarial,cross-layer}/
  siem/{splunk,elastic,sentinel}/
  policy/
    sanitisation/
    freshness.yaml
  tools/
    attack-kb/, compile-baseline/, lint/, gap-report/
    sanitiser/, sync/, scenario-render/, replay/
  reports/
  .github/
```

In Phase 1 these directories are scaffolding. The YAML files and tools land at their roadmap gates. The complete raw ATT&CK bundles and generated index reside in an approved external cache, and generated local reports are ignored by Git. Production captures, sensitive working files and pseudonymisation keys/maps also remain outside the repository.

## Glossary

| Term | Meaning |
| --- | --- |
| ATT&CK collection | Enterprise, Mobile or ICS knowledge collection. Separate from local D1–D7 reporting domains. |
| Detection strategy (DET) | Upstream detection approach linked to a technique; groups relevant platform analytics. |
| Analytic (AN) | Upstream platform-specific detection description and log-reference metadata. |
| Data Component (DC) | Upstream telemetry concept and log-source permutations. |
| Upstream reference | Exact collection, Data Component ID, source name and channel, associated analytic(s) and pinned release. |
| Source | Local product stream with stable ID and producing layer/category. |
| Event | Reviewed product-native observable/selector, mapped from upstream or defined as a local supplement. |
| Discovery candidate | Potentially relevant ATT&CK input awaiting mapping, applicability or requirement review. |
| Logging profile | Approved ATT&CK selections and local requirement groups with priorities and decisions. |
| Compiled baseline | Generated set of required source/event/field assessments for one application and collection target. |
| Collection evidence | Dated safe evidence of source presence, event coverage, accepted fields and quality. |
| Detection evidence | Results of an actual detection-validation test with its conditions. |
| Supplier relationship | External service or dependency linked to existing producing-layer coverage, shown in D6. |

## Design and delivery

Start with [the complete ATT&CK KB](10-attack-knowledge-base.md), [taxonomy](01-taxonomy.md), [baseline method](02-baseline-method.md) and [data model](03-data-model.md). [Datasets](04-datasets-and-vendoring.md), [sanitisation](05-sanitisation.md) and [scenarios](06-scenarios.md) describe supplementary validation. [Governance](07-governance-and-gates.md), [roadmap](08-roadmap.md) and [open questions](09-open-questions.md) control delivery and review. See [ADRs](adr/) and the [diagram library](diagrams/README.md).
