# MITRE ATT&CK® knowledge base

## Architectural decision

Use the complete official ATT&CK knowledge base as the primary upstream source of security telemetry discovery, detection strategy references and threat context. Its analytic log-source references already identify many native telemetry channels and events that would otherwise have to be researched individually.

The full KB is version-pinned, preserved verbatim and indexed locally. The project owns a reviewed mapping from upstream references to its neutral product sources, applicability and requirement decisions, plus application-specific collection evidence. The local policy and application evidence are defined in the [minimal data contracts](03-data-model.md).

## Verified release

On 2026-12-21, MITRE's [version history](https://attack.mitre.org/resources/versions/) identified v20.1 as the current release. The [official STIX 2.1 repository](https://github.com/mitre-attack/attack-stix-data) publishes all three collections. The [v20.1 release](https://github.com/mitre-attack/attack-stix-data/releases/tag/v20.1) was published on 2026-11-05 at 16:35:43 UTC and resolves to commit [f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7](https://github.com/mitre-attack/attack-stix-data/commit/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7).

All three versioned JSON files were retrieved in memory for the design verification, parsed, counted and SHA-256 hashed. Their hashes matched the official release asset digests. No bundles were persisted in this repository.

| Collection | Pinned file | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| Enterprise | [enterprise-attack-20.1.json](https://github.com/mitre-attack/attack-stix-data/blob/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/enterprise-attack/enterprise-attack-20.1.json) | 55,277,605 | 539a843a7b53ed9749740b2123dddae3726b1a4831841c32aca740b011b910b5 |
| Mobile | [mobile-attack-20.1.json](https://github.com/mitre-attack/attack-stix-data/blob/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/mobile-attack/mobile-attack-20.1.json) | 6,144,331 | 632e2ec40848394f9873a7a3485fc32f92b861a4e7271f7e88e0cb02f11bb6af |
| ICS | [ics-attack-20.1.json](https://github.com/mitre-attack/attack-stix-data/blob/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/ics-attack/ics-attack-20.1.json) | 5,291,092 | 3f6448369f9135ade84ff6437479441530d0b262f910dca991879a7146b524ff |

### Observed content

Counts below are bundle-level records or reference occurrences, including shared objects where they occur in multiple collections. Active records exclude objects marked revoked or deprecated.

| Metric | Enterprise | Mobile | ICS |
| --- | ---: | ---: | ---: |
| All STIX objects and relationship records | 26,699 | 2,706 | 2,570 |
| Active detection strategies | 706 | 125 | 104 |
| Active analytics | 1,773 | 213 | 300 |
| Active Data Components | 106 | 29 | 40 |
| Log-source reference occurrences in active analytics | 4,209 | 624 | 435 |
| Active analytics without a log-source reference | 50 | 12 | 12 |
| Log-source references with unresolved Data Component ID | 0 | 0 | 0 |
| References without an exact name/channel tuple in the referenced component | 3 | 0 | 3 |

The observed active detection, analytic and Data Component objects use ATT&CK Specification 3.3.0. This is distinct from STIX 2.1, the ATT&CK dataset release v20.1, and the individual version on an ATT&CK object.

The presence of 74 active analytics without source references and six unmatched component tuple references matters for baseline completeness. Preserve the data unchanged and surface these as upstream data-quality findings. A missing component log permutation must never disappear via an inner join. If an affected input is required, its coverage remains unresolved pending review.

## Licensing and attribution

The [pinned LICENSE.txt](https://github.com/mitre-attack/attack-stix-data/blob/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt) was read on 2026-12-21. Its terms permit royalty-free use for research, development and commercial purposes, with the MITRE copyright designation and licence reproduced in copies. MITRE also documents how to reference the marks in its [legal and branding guidance](https://attack.mitre.org/resources/legal-and-branding/). This is a source-based terms summary for review, not a legal opinion on distribution or GPL compatibility.

Record the exact licence source, copyright designation and licence digest when installing the cache. Preserve the applicable text alongside the original bundles and in any approved distribution. The root project GPL licence and partner agreements remain separate from MITRE's grant. Confirm intended cache handling and any redistribution during Phase 2. Other dataset licences require independent review before any copying; see the [licence record](../LICENSES/README.md).

## Full knowledge coverage

Load all original STIX objects, relationships and collection metadata from Enterprise, Mobile and ICS. Preserve their original bytes, IDs, external references, version/modified dates and markings. Treat the ATT&CK release and collection as the indexing context; retain duplicate/shared STIX objects in their source context and offer a deduplicated query only when identities and versions agree.

| KB content | Project use |
| --- | --- |
| Matrices and tactics | Organise discovery and policy selection by behaviour objectives. |
| Techniques and sub-techniques | Select relevant adversary behaviours and trace detection strategies. |
| Detection strategies and analytics | Enumerate platform-specific detection guidance and linked telemetry. |
| Data Components and log-source permutations | Discover candidate producer streams and event/channel hints, including components without active analytic links. |
| Groups, campaigns, software and their relationships | Explore threat context and optionally derive candidate techniques via published relationships. |
| Mitigations, assets, references and other objects | Available as context for requirement rationale and architecture review. |
| Deprecated and revoked objects, historic Data Sources | Retain for reproducibility and reference migration. Exclude from active candidate discovery. |

ATT&CK technology collections are distinct from our application coverage domains D1–D7. Do not prune Mobile or ICS collections based on the first mortgage example. Index every object type and relationship, even where the first report only needs a subset.

## Actual STIX relationships

MITRE documents the current [detection model](https://mitre-attack.github.io/attack-data-model/docs/principles/attack-detections/) and [data access tooling](https://attack.mitre.org/resources/attack-data-and-tools/). The following object relationships were also checked against the pinned bundles:

```mermaid
flowchart LR
  DET["Detection strategy • DET ID"] -->|"detects relationship"| T["Technique • T ID"]
  DET -->|"x_mitre_analytic_refs"| AN["Platform analytic • AN ID"]
  AN -->|"x_mitre_log_source_references"| Ref["Exact source name and channel + Data Component reference"]
  Ref --> DC["Data Component • DC ID"]
  DC -->|"x_mitre_log_sources"| Perm["Source permutations"]
  AN --> Context["Platform, description and tuning context"]
```

- `x-mitre-detection-strategy` references analytic STIX IDs in `x_mitre_analytic_refs`. A STIX relationship with type detects connects the strategy to an attack-pattern.
- `x-mitre-analytic` links to Data Components and the relevant exact name/channel strings through `x_mitre_log_source_references`. Preserve analytics' platform and tuning context.
- `x-mitre-data-component` enumerates log source permutations via `x_mitre_log_sources`. Resolve the referenced component STIX ID and compare the exact name/channel tuple.
- Store the external ATT&CK ID and the STIX ID; retain the collection and object version. Use stable IDs and references rather than scraping the rendered site.
- Legacy Data Sources remain in the raw KB for compatibility/history. They were deprecated in v18; use Data Components and the detection strategy/analytic architecture for current discovery. [v18 release notes](https://attack.mitre.org/resources/updates/updates-october-2025/).

### Verified example and practical implications

[DET0210](https://attack.mitre.org/detectionstrategies/DET0210/) relates to T1078.002 and references AN0590, AN0591, AN0592 and AN0593. In the pinned Enterprise bundle, AN0590 has platform Windows and the following structured references:

| Data Component | Exact upstream name | Exact upstream channel |
| --- | --- | --- |
| DC0088 | WinEventLog:Security | EventCode=4624, 4625, 4768, 4769 |
| DC0032 | WinEventLog:Sysmon | EventCode=1 |
| DC0082 | WinEventLog:Sysmon | EventCode=3, 22 |

This is upstream detection telemetry guidance, available without maintaining a local copy manually. Channel strings can contain event-code lists, paths, predicates, free text or placeholder values; exact native product/role/edition applicability is verified and mapped locally. Preserve the original tuple even when deriving a candidate native selector. In particular, a Windows role and its audit configuration determine which authentication events a particular deployment can produce. The project does not blindly treat every list item as a required event on every Windows component.

## Acquisition and reproducibility

Track attack.lock.yaml after the Phase 2 gate. It records release, commit SHA, all three collection paths, byte counts, SHA-256 digests, recorded licence evidence and review. Retrieve the exact files from that commit rather than a moving default branch. The verified release above is the starting design choice; the approved lock establishes the actual active release.

The operator or CI job supplies an approved cache directory outside the checkout. Cache files are atomically installed after digest and structure verification. A cache miss, mismatched hash, unsupported schema or invalid JSON prevents a run from silently using a different release. Offline runs use the lock and verified local files. Keep verbatim bundles and a reproducible derived index, and record the lock hash and assessment tool version in generated reports.

Use the official STIX JSON and documented relationships, evaluating MITRE's [access/query tools](https://attack.mitre.org/resources/attack-data-and-tools/) for reusable parsing and querying. The adapter needs a complete type/ID index, detection references, platform context, relationship lookup and anomaly diagnostics. It should preserve all original object data and make it queryable, including objects the current assessment does not traverse. Avoid tying the local schema to brittle web markup or maintaining a second hand-authored ATT&CK database.

```mermaid
flowchart TD
  Lock["Reviewed release lock"] --> Fetch["Retrieve three pinned bundles"]
  Fetch --> Verify{"All hashes and JSON checks pass?"}
  Verify -->|Failed| Halt["Retain last verified release and report failure"]
  Verify -->|Passed| Cache["Verbatim external cache"]
  Cache --> Index["Derive type, ID, relationship and input indexes"]
  Index --> Graph["Complete queryable KB"]
  Index --> Anomaly["Unresolved reference and compatibility findings"]
  Graph --> Discover["All active relevant candidate streams"]
```

## Discovery, applicability and mapping

For each active analytic, derive its input references and linked detection strategy and techniques. Also enumerate the active Data Component log-source permutations, including those without an analytic link. Deduplicate exact reference keys within a collection according to the model contract while preserving every originating analytic and mapping relation.

Use reviewed application product, platform and role context to find candidate inputs for the app inventory. A platform match determines possible relevance. Reusable source rules resolve native streams and selectors; reviewed event applicability and an approved policy selection determine required telemetry. When a platform or product match is unresolved, retain a discovery finding. When an analytic is selected and a required input lacks a usable reference or mapping, report its unresolved state visibly. Do not drop it by assuming a match or by treating an unmatched tuple as a passed collection requirement.

Context queries support navigation from a group, campaign, software, tactic or technique to the associated techniques/strategies/analytics using published relationships. These can propose policy selections; the owner must approve the resulting requirements. The broad candidate view and the approved required view coexist. The latter provides the collection coverage denominator.

See [baseline method](02-baseline-method.md) and [data model](03-data-model.md).

## Release updates

Check for new official releases on the approved freshness schedule. A new release produces a reviewable change in the lock and a comparison of active objects, analytics, log references, platform/relationship changes, deprecations and source-rule impact. Re-index into a separate candidate cache; the existing approved release remains usable until review and activation.

Keep source rules and policy decisions scoped to the release or explicitly revalidated for the replacement. New or altered inputs remain candidates until reviewed. Preserve stable native stream keys, previously unresolved coverage findings and existing approved policy during upgrades. Generated outputs identify the exact lock and input versions used. No unattended upgrade or auto-merge.
