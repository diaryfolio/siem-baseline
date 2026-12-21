# Baseline method

A baseline is a reusable set of minimum security logging requirements per product. It applies to every relevant application deployment and is measurable independently of the target SIEM. Separate product baseline authoring from application onboarding assessment, so the same product and source IDs can be reused across industries and architectures.

## Authoring process

1. Inventory the product's producing streams and identify each applicable layer using the taxonomy. Verify vendor documentation for supported events, versions, editions and required logging configuration. For a cloud-managed service, assess the applicable paired L09 control-plane source. For SaaS, inventory functional and supplier-specific audit streams separately and verify their availability according to the [classification rules](01-taxonomy.md#classifying-saas-and-third-party-vendors).
2. Define the minimum security events for each source, including outcome, actor, target, timestamp and correlation fields where meaningful. Register the events and document enablement and constraints. Select the tier and accountable owner.
3. Attach a requirement driver to every baseline item. Cite an applicable MITRE ATT&CK Data Component, technique or Detection Strategy, PCI-DSS control, CIS recommendation or approved internal policy with a version or date and an explanation of relevance. Where an event has reviewed ATT&CK context, record it once in the events registry as described in the [data model](03-data-model.md#mitre-attck-relationships). Treat legal and regulatory applicability as an explicit review item.
4. Attach the target SIEM binding separately under siem/. Specify source matching, parser, field mapping and validation procedure using the neutral source/event IDs. Multiple SIEMs can implement the same requirement. In Phase 2, capture neutral acceptance criteria and available safe onboarding evidence; new binding files and sample-driven validation are scheduled for Phase 6.
5. Define quality criteria, including freshness, parsing, timestamp consistency, field completeness, event coverage and evidence requirements. Record tests for a positive event and, where appropriate, a failure or missing event. Make thresholds explicit and obtain owner approval. Use sanitised evidence and, in later phases, samples/scenarios.
6. Review with the security architect and product/log owner, including the responsible service owner for an external dependency. Record unsupported or unverified event capabilities as gaps requiring investigation.

## Tiers

| Tier | Definition | Implication |
| --- | --- | --- |
| Tier 1 | Detection-critical | Required for timely security detection and triage. Gaps receive the highest remediation priority. |
| Tier 2 | Investigation | Required for investigation, incident context or correlation. Prioritise after detection-critical gaps. |
| Tier 3 | Compliance/retention | Required for an approved compliance, retention or policy purpose. Maintain documented retention and access expectations. |

Assign a single tier per baseline item and record its driver. Where multiple drivers apply, choose the highest required tier and keep all relevant drivers. The tier indicates priority and purpose, and does not change layer classification. Approval of thresholds, retention and target remediation times belongs to the relevant policy owners.

## Gap calculation

![Illustrative baseline requirements, collection evidence and partial coverage for a source](diagrams/gap-analysis.svg)

The catalog is the left-hand side (LHS): expected items and event/field requirements. The application mapping is the right-hand side (RHS): inventory, component-to-product linkage, applicable sources and observed collection with evidence. Expand expectations per component and collection target, and join using stable catalog source IDs and component IDs. Run the calculation for the selected application mapping; each application has its own applicability, evidence dates and owner responsibilities. Resolve only the products and relevant shared services used by that application, and record discovery gaps for unresolved components.

```mermaid
flowchart TD
  Catalog["LHS: product baseline + events"] --> Expand["Resolve requirements for app components"]
  Inventory["RHS: app inventory and applicability"] --> Expand
  Expand --> Compare["Compare required versus evidenced source/event coverage"]
  Evidence["RHS: collection evidence and acceptance results"] --> Compare
  Compare --> Detail["Gap rows by component, source and tier"]
  Detail --> Rollup["Domain/layer and cross-cutting summaries"]
  Inventory --> Suppliers["D6 supplier dependency view"]
  Detail -->|"Linked source coverage"| Suppliers
```

| Status | Rule |
| --- | --- |
| onboarded | All required events, fields and agreed acceptance checks have current passing evidence for the collection target. |
| partial | The source has confirmed collection of at least some required events, but other requirements fail or lack evidence. |
| missing | The required source or all of its must-have events are confirmed absent from collection. |
| unknown | No reliable current evidence, catalogue applicability unresolved, or evidence has expired. |
| not_applicable | Documented approved reason with reviewer; omit from the required coverage denominator. |

A source with confirmed absence is missing. List missing events within each source row. Evidence gaps without confirmed absence or partial coverage are unknown. A source accompanied by a management-plane pair can be onboarded independently, with the paired gap still visible. Unknown and partial are open gaps. A component without a catalog product/baseline must produce an unmapped finding, never disappear from the report.

The proposed report includes the app and evidence date, instance/source ID, product, layer or cross-cutting category, derived domain, tier, minimum and observed events, failed checks, status, reason, evidence reference, owner and action. Show counts by domain, layer, tier and status, and a separate cross-cutting band. In D6 include a supplier dependency view with the synthetic or sanitised supplier reference, component, service owner, resolved source statuses, and discovery findings. Link to the existing functional-layer and L12 coverage rows using their component, source and collection-target keys. Count an assessed source once per applicable component and collection target in the producing-domain totals. Supplier-view links do not add rows to the coverage denominator. An unresolved supplier relationship or unavailable supplier-specific stream stays visible as a discovery or collection gap. Use onboarded divided by applicable items for evidenced coverage; expose unknown and unmapped items separately so incomplete discovery is visible. Show counts and an undefined percentage when the denominator is zero. Protect stable source IDs and ensure generation is repeatable from the same reviewed inputs. Where reviewed event-level ATT&CK mappings exist, expose an optional telemetry view of linked Data Components and techniques with required and observed event status. Detection-test results are separate validation evidence.

For example, if a SaaS identity provider has an evidenced L01 authentication source and a required L12 supplier-support audit source with confirmed absence, count one onboarded assessment under D1 and one missing assessment under D6. The supplier dependency view displays both rows, and the overall coverage denominator includes only those two assessments.

## AI-enabled application examples

For applications that use model inference or AI agents, assess the AI-specific producing streams and their functional dependencies. The examples below are candidate requirements for a separate AI-enabled application, subject to product capabilities and requirement-driver review.

| Layer | Example source candidate | Minimum security-relevant events | Illustrative tier and owner |
| --- | --- | --- | --- |
| L13 | Model gateway or inference audit | Invocation outcomes, model-policy/guardrail decisions, security-relevant usage or quota events, model selection or policy changes | Tier 1 · AI platform owner |
| L14 | Agent runtime or MCP/tool gateway audit | Tool/resource invocation and outcome, delegated actor, authorization and approval/denial, tool configuration/permission changes | Tier 1 · Agent platform owner |
| L01 | Identity or secrets system supporting the AI service | Credential lifecycle changes and authentication/validation outcomes | Tier 1 · Identity owner |
| L12 | External AI provider security streams, if supplied | Supplier-specific notification, integration changes and vendor support access | Tier 2 · Service/supplier owner |

Tier values are illustrative and depend on the actual requirement driver. Assess one source per producing stream, record supplier links for externally hosted services, and keep prompts and tool contents out of raw repository data.

## Mortgage app worked example

![Illustrative mortgage application stack with the React, Node.js, Java/Tomcat, MongoDB and Oracle components mapped to layers and AWS/Kubernetes foundations](diagrams/mortgage-stack.svg)

This fictional mortgage stack is one example of the application-agnostic model. The following rows demonstrate candidate product requirements and application-specific coverage statuses. Product-version capabilities, applicable standards, owners and collection thresholds need confirmation in Phase 2. The first catalog increment focuses on D3, with reusable product baselines that can support other applications. This example makes no assumption about deployed AI or MCP components; assess D7 where an application has applicable producers or unresolved AI discovery.

| Layer | Component / source candidate | Minimum security events | Tier | Owner role | Proposed driver | Illustrative RHS status |
| --- | --- | --- | --- | --- | --- | --- |
| L01 | Identity provider (discovery) | Sign-in success/failure, MFA and privilege change | 1 | Identity | Internal detection policy | unknown |
| L02 | Ingress/API edge (discovery) | Denied requests, security-rule actions | 1 | Edge | Internal detection policy | unknown |
| L03 | Cloud/network flows (discovery) | Flow accept/reject and security-rule actions | 2 | Network | Internal investigation policy | unknown |
| L04 | React frontend business audit via trusted backend | Authentication and significant customer workflow actions, outcome and correlation ID | 1 | Application | Internal audit policy | unknown |
| L04 | Node.js API access/security audit | Auth failure/success, denied sensitive actions, privilege or workflow changes | 1 | Application | Internal detection policy | partial |
| L04 | Java service application audit | Access decisions, account and workflow changes | 1 | Application | Internal detection policy | unknown |
| L05 | Tomcat container access/runtime | Administrative authentication, access errors, deployment changes | 2 | Middleware | Internal investigation policy | missing |
| L05 | Message broker placeholder (discovery) | Auth failures, access denials, topic/queue operations | 2 | Middleware | Internal investigation policy | unknown |
| L06 | MongoDB audit | Authentication, authorisation, role changes and sensitive access | 1 | Database | Internal detection policy | missing |
| L06 | Oracle audit | Login attempts, privilege changes and sensitive data access | 1 | Database | Internal detection policy | partial |
| L07 | Kubernetes audit | RBAC changes, exec requests and workload mutations | 1 | Platform | Internal detection policy | unknown |
| L08 | Kubernetes workers/container runtime | Privileged operations, runtime start/stop, host authentication | 1 | Compute | Internal detection policy | unknown |
| L09 | AWS CloudTrail | IAM and security-sensitive API/control-plane changes | 1 | Cloud | Internal detection policy | unknown |
| L09 | AWS Config/GuardDuty findings (Config discovery) | Security-relevant changes and findings | 1 | Cloud security | Internal detection policy | unknown |
| L10 | Source control and CI/CD (discovery) | Privilege changes, pipeline changes, build and deployment approvals | 2 | Delivery platform | Internal investigation policy | unknown |
| L11 | Dependency and artifact integrity services (discovery) | Integrity verification failures, signature and attestation decisions, dependency trust-policy actions | 1 | Software supply-chain owner | Internal detection policy | unknown |
| L12 | SaaS and third-party services (discovery) | Supplier-specific support access, integration trust changes and provider security notifications | 2 | Service / supplier owner | Internal risk policy | unknown |
| X1 | Time quality | Clock drift and time-sync failure | 1 | Platform | Internal correlation policy | unknown |
| X2 | AWS CloudWatch collection and pipeline health | Delivery failures, source silence, ingestion lag and parser failures | 1 | SIEM platform | Internal collection policy | unknown |
| X3 | Security tooling (discovery) | EDR/vulnerability/CSPM finding and coverage change | 2 | Security tooling | Internal investigation policy | unknown |

If a Node.js source has passing authentication events but privilege changes are absent, report partial. If Tomcat has no onboarded access/runtime stream, report missing. With no reliable CloudTrail evidence, report unknown. Resolve unknown discovery items with the application owner before treating the stack as complete.

Phase 2 first resolves reusable D3 product baselines with product owners and verifies requirements, then extends the initial example mapping to its Kubernetes/AWS components and remaining in-scope sources. Review the resulting evidence-based gap report at the Phase 2 gate. Exercise the same report mechanism with another small synthetic application mapping that selects a different subset of the catalog to demonstrate that coverage calculation is application-agnostic.
