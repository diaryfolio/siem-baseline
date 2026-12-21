# Baseline and gap assessment

The baseline is the required telemetry for a selected application and collection target. Generate candidates from the complete pinned ATT&CK KB. Local reviewed decisions establish applicability, priority and quality. Dated evidence establishes collection status.

## Assessment flow

![ATT&CK-first architecture](diagrams/attack-first-pipeline.svg)

```mermaid
flowchart TD
  KB["Complete ATT&CK STIX collections"] --> Discover["Derive active telemetry candidates"]
  App["Application inventory"] --> Discover
  Discover --> Review["Apply reviewed shared source rules and selections"]
  Policy["One baseline policy"] --> Review
  Review --> Required["Deduplicated required native telemetry"]
  Review --> Open["Unresolved or excluded inputs"]
  Required --> Report["Application gap report"]
  App --> Evidence["Dated collection evidence"]
  Evidence --> Report
  Open --> Report
```

1. Resolve active techniques, strategies, analytics and Data Component source permutations from the pinned KB. Include broader threat context and preserve all source reference lineage.
2. Match the inventory's collection/platform/role and actual producer streams to upstream references. Use a reviewed source rule to recognise upstream source names and extract native selectors from supported channel syntax. Keep ambiguous inputs and standalone Data Component permutations as discovery candidates.
3. Apply approved technique, strategy or analytic selections and local supplemental requirements. High-level selections expand through active relationships. One scoped rule can reuse the same source across many analytics. A selected input with uncertain scope or no usable mapping remains unresolved, including selections with no active analytics or log references.
4. Group overlapping requirements by application, component, native stream, canonical native selector and target. Preserve every ATT&CK and local policy driver, use the highest applicable priority and combine compatible required fields. Report conflicting policies or ambiguous mappings for review.
5. Compare against current evidence by that same key. Record missing data, failed checks, unknown evidence and approved scope exclusions.

A platform match establishes possible relevance. Source rules and the application's reviewed applicability must establish a producer and acceptable native selector before the requirement is assessable. A selection scoped to a product absent from a reviewed complete inventory is recorded as outside scope. Uncertain inventory or scope remains unresolved. Structured event-code hints can be split by a reviewed grammar. Preserve exact original references and surface free text or unsupported syntax for review. Exclusions and approved alternatives require reasons and reviewers. Alternatives identify the replacement telemetry and retain original lineage.

## Local policy

The shared policy can select relevant ATT&CK behaviours and state local requirements for business audit, retention, time/collection health, supplier and AI controls. Use local additions only where upstream references and approved selections leave a need. Every requirement has a driver, owner and priority.

| Tier | Meaning |
| --- | --- |
| 1 | Detection-critical |
| 2 | Investigation |
| 3 | Compliance/retention |

## Evidence and report

| Status | Rule |
| --- | --- |
| onboarded | All applicable required events, fields and quality checks pass with current evidence |
| partial | Some required observations/checks pass and other requirements remain incomplete |
| missing | Source or all required observations are confirmed absent |
| unknown | Evidence is unavailable, stale or unreliable |
| not_applicable | Scope exclusion is documented and approved |

Use a source-level row per component, native stream and collection target, and show required versus observed event counts. Coverage is onboarded rows divided by applicable assessable source rows, including unknown rows and excluding approved exclusions. With no applicable rows, the percentage is undefined. Show unresolved selected inputs separately so the denominator cannot conceal a gap. Flag contradictory evidence. Derive domain/layer/cross-cutting and tier summaries, link affected DET/AN/DC references and supplier relationships to the same rows, and retain discovery findings for unselected inputs.

Report the pinned release/lock hash, input revisions, target, as-of time and evidence dates. Same inputs and as-of time yield the same assessments. An actual detection test is separate evidence of detection behaviour.

## Worked input example

ATT&CK v20.1 [DET0210](https://attack.mitre.org/detectionstrategies/DET0210/) / AN0590 references DC0088 with WinEventLog:Security and EventCode=4624, 4625, 4768, 4769. A reviewed local rule can resolve the appropriate subset for a known Windows role, while unresolved hints remain findings. The example below is illustrative. The upstream reference is verified.

![Illustrative partial collection gap](diagrams/gap-analysis.svg)

## First application example

![Fictional mortgage application stack](diagrams/mortgage-stack.svg)

The fictional mortgage application has React, Node.js, Java/Tomcat, MongoDB and Oracle on Kubernetes and AWS. Inventory the relevant producers, start with D3, and reuse ATT&CK input discovery across the rest of the stack. Discover identity, edge, brokers, delivery and external dependencies as applicable. Include AI/MCP only when the application uses those producers. The first report also exercises a small synthetic Windows app to demonstrate support for different applications.
