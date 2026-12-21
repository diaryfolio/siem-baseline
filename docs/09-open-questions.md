# Open questions, design assumptions and verification record

The redesign on test is based on the user's direction to leverage the complete MITRE ATT&CK® KB. The user identifies test2 as the backup branch. Phase 1 remains a documentation gate. Unverified local configurations, approvals, implementation choices and product capabilities must stay visible.

## Approval and knowledge acquisition

| ID | Open question | Needed by |
| --- | --- | --- |
| Q01 | Approve the ATT&CK-first redesign, D1–D7/L01–L14/X1–X3 taxonomy, the reviewed-mapping/compiled-baseline model and development roadmap. | Phase 1 gate |
| Q02 | Approve an external cache location and knowledge licence handling/attribution for all three official ATT&CK collections. Confirm v20.1 as the starting lock or reverify a newer release. | Phase 2A |
| Q03 | Select implementation language and suitable official STIX/ATT&CK tooling for full collection lookup and relationships. Confirm offline query/index and refresh approach. | Phase 2A |
| Q04 | Review handling of analytics with no log references, unmatched Data Component permutations and unresolved platforms. Preserve as diagnostics and unresolved requirements where applicable. | Phase 2A–B |

## Requirements, ownership and collection assessment

| ID | Open question | Needed by |
| --- | --- | --- |
| Q05 | Confirm risk/profile ownership and the initial approved technique, strategy and analytic selections, including scope decisions and whether useful threat-group/software/campaign context should propose candidates. | Phase 2B |
| Q06 | Confirm product versions, audit capabilities, ATT&CK platform and deployment-role scope for the worked stack. Establish whether broker, SaaS/supplier, delivery, AI/MCP and other discovery components apply. | Phase 2B |
| Q07 | Confirm source/event ID allocation, product-native selector mappings, applicable document references, and reviewer handling of partially mapped inputs and legitimate alternatives. | Phase 2B |
| Q08 | Confirm policy drivers (internal policy, data component/detection reference where relevant, CIS, PCI-DSS or others), required fields, tier priorities, event/ingestion/clock quality thresholds and retention. | Phase 2B |
| Q09 | Identify required cloud service pairs and available supplier-specific audit streams for SaaS. Confirm D6 links and AI/MCP source ownership when relevant. | Phase 2B–C |
| Q10 | Confirm redacted evidence workflow, collection target naming, report outputs, owner/priority fields, unmapped selected-input handling and coverage calculation. Validate the first compiled report and second synthetic application. | Phase 2C |

## Governance and knowledge lifecycle

| ID | Open question | Needed by |
| --- | --- | --- |
| Q11 | Confirm GitHub teams and plan support, required check/approval configuration, security incident contact and no-bypass controls. | Phase 3 |
| Q12 | Confirm ATT&CK release comparison schedule, reviewer, change impact and revalidation rules for affected mappings/profiles; agree report and lock retention. | Phase 3 |
| Q13 | Confirm approved secrets/entity/network/org-term rules including sector-specific values and synthetic AI/MCP identifiers, approved external storage, pseudonymisation scope and security exception approvers. | Phase 4 |

## Supplementary fixtures and scenarios

| ID | Open question | Needed by |
| --- | --- | --- |
| Q14 | UNVERIFIED: actual Splunk attack_data data-file rights and notices for the selected subset, plus project GPL compatibility and intended derivatives/distribution. | Phase 5 |
| Q15 | UNVERIFIED: Elastic integration fixture-level rights, subtree terms and exact relevant candidate safety. Confirm vendoring or approved fallback. | Phase 5 |
| Q16 | UNVERIFIED: exact fixture paths, payload safety, file size and relevant product/event applicability. Select only approved Tier 1/2 requirements. | Phase 5 |
| Q17 | UNVERIFIED: excluded OTRF Mordor/Security-Datasets independent recency and the user's original investigation date. The exclusion stands by user instruction. Reconsider only on request. | On reconsideration |
| Q18 | Confirm fixture update cadence/owners, Splunk test target and mappings, executable test versions/cleanup and approved scenarios for actual detections. | Phases 5–6 |

## Recorded design decisions and assumptions

- The complete KB means all three official Enterprise, Mobile and ICS collections, preserving every upstream object and relationship in a verified release cache. Current discovery uses active objects. Context objects support profile selection and queries; the compiler does not classify every technique as a mandatory collection obligation.
- The official v20.1 bundles were verified by primary-source release metadata, full in-memory retrieval and SHA-256 comparison. No ATT&CK bundle is committed. Cache design, lock and adapters are implementation contracts awaiting Phase 2 approval.
- The verified release contains 935 active detection strategies, 2,286 active analytics and 5,268 analytic log-reference occurrences across collections. There are 74 active analytics without log references and six source tuple mismatches. Handle them visibly; do not patch upstream or assume coverage.
- The taxonomy is generic: seven domains, fourteen padded layers and three cross-cutting categories. X4 is retired. D6 includes supplier/SaaS with functional coverage links; D7 covers AI models and agent/MCP producers only when applicable.
- Product, source and event definitions describe reviewed native identities. ATT&CK relationships remain in the KB and exact mapping references. Local policy selects requirements and fills genuine gaps rather than copying a parallel technique/analytic database.
- Profile selection uses technique, detection-strategy and analytic IDs. Broader KB context is queryable and may suggest profile choices. Approved applicability and mapped input decisions determine mandatory requirements; candidate discovery remains broader.
- Coverage is computed from required event-level assessments grouped by source per component/target. Deduplicate repeated analytic inputs, retain every driver and keep unresolved selected inputs explicit. Detection tests supply distinct evidence.
- The mortgage application is fictional and drives the first product increment. A second synthetic app demonstrates reuse. No real onboarding status, product version, partner relationships, event configuration, threshold, approval or detection result is asserted by the examples.
- Proposed defaults are monthly release/fixture review and a 90-day evidence review window, pending owner approval. Source, event and supplier identifiers remain safe synthetic/sanitised values.
- The root project GPL v3 licence is retained; MITRE's licence is reviewed from the pinned release, and supplementary Splunk/Elastic fixture rights remain file-specific legal/OSS decisions.
- Raw captures, live credentials, prompt/tool payloads, mapping secrets and the complete upstream KB cache remain outside the versioned checkout. Scaffolding and illustrative documentation examples are the Phase 1 outputs.

## Verified source record

| Evidence | Checked |
| --- | --- |
| [ATT&CK v20.1 release, three collection hashes, licence and actual graph/reference counts](10-attack-knowledge-base.md#verified-release) | 2026-12-21 |
| [DET0210/AN0590 upstream example](10-attack-knowledge-base.md#verified-example-and-practical-implications) | 2026-12-21 |
| [Splunk and Elastic pinned licences, manifests, layouts and commit dates](04-datasets-and-vendoring.md#provider-facts) | 2026-12-21 |
| [Attack Flow, Atomic Red Team and Stratus Red Team upstream references](06-scenarios.md#reuse-and-verified-upstream-state) | 2026-12-21 |
| [MCP protocol and model-token terminology](01-taxonomy.md#token-terminology-and-producer-boundaries) | 2026-12-21 |

Review new upstream versions during their implementation phases. Phase 1 does not run emulation tests, import log datasets or implement project tools.
