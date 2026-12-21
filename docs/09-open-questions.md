# Open questions and assumptions

Phase 1 review record — 2026-12-21. The following questions remain open and are associated with their approval stage. A placeholder or UNVERIFIED item does not establish a fact, requirement capability or completed control.

## Approval and core catalog

| ID | Question | Needed by |
| --- | --- | --- |
| Q01 | Approve the Phase 1 documentation, revised seven-domain/fourteen-layer/three-cross-cutting taxonomy, retired X4, ADRs and proposed schemas/ID allocation conventions. Is the illustrative gap status model adequate for the initial report? | Phase 1 gate |
| Q02 | Confirm product versions/editions, identity, perimeter, network, delivery, software supply-chain, SaaS/third-party and security-tooling dependencies, role owners and managed vs self-hosted services for the initial fictional stack. Is a message broker deployed, and which one? | Phase 2 |
| Q03 | Which React/Node.js/Java business and authentication events exist in trusted producers, and which Tomcat, MongoDB and Oracle audit capabilities/configuration are available? Verify native event names and access/licensing constraints. | Phase 2 |
| Q04 | Confirm internal requirement drivers and applicable ATT&CK, PCI-DSS, CIS and other control versions; confirm the initial optional event-level Data Component/technique mappings and reviewed ATT&CK release; confirm required event fields, evidence windows, ingestion lag and clock drift thresholds, retention obligations and tier escalation. | Phase 2 |
| Q05 | How will app owners provide sanitised evidence of onboarded sources, quality checks and last verification? Confirm report grouping, target format, D6 supplier view and gap remediation owner/priority expectations. | Phase 2 |
| Q06 | Approve proposed JSON Schema Draft 2020-12, global source ID allocation/retirement, per-product event IDs, application evidence fields and implementation language/tooling. | Phase 2 |
| Q07 | Confirm which CloudTrail data/control-plane events, CloudWatch health metrics, GuardDuty findings and Kubernetes audit streams are required and available. Which cloud-managed services need paired-source mappings, and which SaaS/third-party services expose distinct supplier-specific audit streams? | Phase 2 |
| Q21 | For AI-enabled applications, confirm model gateways/providers, agent or MCP hosts and servers, applicable L13/L14 security streams, identity and supplier relationships, available audit fields, usage/approval policies and sensitive-content constraints. | Phase 2 when applicable |

## Governance and sanitisation

| ID | Question | Needed by |
| --- | --- | --- |
| Q08 | Identify actual GitHub teams, CODEOWNERS, branch protection/ruleset permissions and plan support. Confirm security incident reporting contact and approved review path. | Phase 3 |
| Q09 | Which repository and CI secret scanners and secure configuration mechanisms are approved? Verify deterministic detector coverage and no-bypass branch protections. | Phases 3–4 |
| Q10 | Approve network values beyond the documentation IPv4 ranges, including any IPv6, synthetic single-label host patterns and reserved domains. Confirm shared organisation term rules and entity types, including sector-specific sensitive fields required for each approved application context. | Phase 4 |
| Q11 | Confirm approved external storage, mapping/key access, correlation scope, retention and incident response for pseudonymisation; confirm timestamp transformation and sanitiser formats. | Phase 4 |
| Q12 | Name the security exception approver(s) and confirm expiry, compensation and red-team acceptance cases for the fail-closed gate. | Phase 4 |

## Provider verification and licensing

| ID | Question | Needed by |
| --- | --- | --- |
| Q13 | UNVERIFIED: selected Splunk data-file licence scope and notices. Legal/OSS must confirm that intended copying, derivatives and distribution align with the existing root GPL v3 project licence. | Phase 5 |
| Q14 | UNVERIFIED: Elastic integration raw log and expected-output fixture licences, any path-specific notices and third-party rights for the selected sample paths, and compatibility with root GPL v3. Confirm whether to vendor, use approved private internal use with attribution, or use reference-only metadata. | Phase 5 |
| Q15 | UNVERIFIED: exact fixture availability for the initial worked-example products, selected payload safety, byte size thresholds and relevance for each provider. Confirm the allowlisted Tier 1/2 subset; verify all candidates at the pinned revision. | Phase 5 |
| Q16 | UNVERIFIED: independent recency of excluded OTRF Mordor / Security-Datasets and the original date of the user's finding. Out of scope per user brief, recorded on 2026-12-21. Confirm the original date only if needed for future review. | On reconsideration |
| Q17 | Confirm provider folder names, sync schedule, freshness/evidence thresholds and human reviewer ownership. Reverify upstream heads and manifest variants when the adapters are implemented. | Phase 5 |

## Scenarios and SIEM bindings

| ID | Question | Needed by |
| --- | --- | --- |
| Q18 | Confirm approved Splunk test environment, ingestion path and field mappings, expected detection labels, parser acceptance fields and sanitised evidence approach. | Phase 6 |
| Q19 | Confirm Atomic Red Team and Stratus Red Team pinned release compatibility, permitted lab execution targets and credentials/cleanup, plus actual event outcomes for the Windows and cross-layer examples. No emulation has been executed. | Phase 6 |
| Q20 | Confirm the timing window, allowable repeat overlap, binding syntax, correlation assertions and own sample ID variants needed for each scenario. Establish which linking fields actually exist in different products. | Phase 6 |

## Recorded assumptions for Phase 1

- The repository is private as described by the user. Settings and named owner/reviewer teams were not verified. The existing root GPL v3 licence is retained, with separate upstream attribution subject to review.
- The current gate authorises documentation and scaffolding. Machine-readable model/catalog/app/YAML contracts, actual tools, CODEOWNERS, the PR template and workflows will be created in their respective later phases. Workflow directories are reserved for Phase 3.
- Directory scaffolding is tracked via .gitkeep, with named provider directories proposed as splunk-attack-data and elastic-integrations. A local .gitignore covers common workspace artifacts and generated reports; sensitive working files must reside outside the checkout.
- The repository supports any application, as confirmed by the user. The mortgage stack is the initial fictional worked example from the brief. Additional identity, network, CI/CD, supply-chain integrity, compute, Config, security tooling and SaaS entries are discovery candidates, not statements about the estate. D7 applies to applications with relevant AI or agent/tool producers; AI deployment is not asserted for the fictional mortgage stack. Product logs, standards references, tiers, owner roles, statuses and numeric quality thresholds in example tables/YAML are illustrative and require verification/approval.
- Layer IDs use a fixed two-digit numbering convention from L01 through L99, as confirmed by the user. Catalog source IDs retain the padded layer prefix and use globally unique positive ordinals padded to at least two digits, with no reuse. Event IDs are scoped by product. Published IDs, approved exclusions and pairs require review.
- Coverage reporting is proposed at component/source/target granularity, with a D6 supplier relationship view referencing the existing source coverage rows independently of their producing-domain counts, with onboarded, partial, missing, unknown and approved not_applicable statuses. Unmapped products and missing/expired evidence remain visible. Proposed coverage uses all applicable catalog rows in the denominator.
- Proposed contract choices include lowercase slugs, named field/event references, one manifest per format directory with samples entries, Draft 2020-12 schemas, semantic lint, and repository-relative paths. The examples describe design only.
- Provider snapshots use exact approved whole files; atomic extraction and sanitisation occur in the own zone. The project sample manifest follows the requested names and translates the observed upstream Splunk keys.
- Proposed timing includes scenario-start-relative offsets, deterministic repeats and named field correlations; illustrative producer capabilities and synthetic hostnames/identities require validation.
- Monthly provider review and 90-day evidence review targets, plus example lag/clock targets, are provisional. Final thresholds, storage arrangements, reviewer roles, exact scanners and testing tools await owner approval.
- Licence and provider facts were checked against pinned upstream sources on 2026-12-21. OTRF exclusion is the user's finding. Its original date and independent recency are unverified. No dataset or executable test was imported or executed.

## Review log

- 2026-12-21 — Phase 1 checked both provider default-branch heads, licence files, real Splunk dataset template and manifest, Elastic package/stream manifests and file layouts, and current Attack Flow, Atomic Red Team and Stratus Red Team sources. Findings and pinned references are in [datasets](04-datasets-and-vendoring.md) and [scenarios](06-scenarios.md). Phase 1 documentation and consistency review complete; pending explicit Phase 1 approval.
- 2026-12-21 — User confirmed two-digit layer IDs (L01–L10 in the initial taxonomy). Updated source IDs, schema conventions, ADRs and all examples; expanded the linked diagram library and checked rendering. Phase 1 approval remains pending.
- 2026-12-21 — User clarified application-agnostic scope. The catalog and tooling are shared across applications, with independent application mappings and evidence. The mortgage stack remains the first worked example, and a second synthetic mapping is planned for Phase 2 verification.
- 2026-12-21 — Proposed D5 Software delivery (L10 Development & delivery pipeline) and a dedicated D6 Software supply chain (L11 Dependencies & artifact integrity), reflecting the user’s requested separation. The revised taxonomy is part of the Phase 1 approval review.
- 2026-12-21 — Proposed broadening D6 to Supply chain & third parties with L11 for artifact integrity and L12 for supplier-specific SaaS and vendor security activity. The former X4 External category is retired in the proposed model. Functional SaaS sources retain their producing layers and are linked to the third-party relationship in application mappings.
- 2026-12-21 — Completed the design-wide consistency review after the taxonomy revisions. Aligned all ten design documents, eleven ADRs, agent instructions, supplier metadata, classification and coverage rules, fixture handling, sanitisation, governance and diagrams. Verified active IDs, 24 YAML examples, 16 Mermaid diagrams, three SVGs and local links. Phase 1 remains pending explicit approval.
- 2026-12-21 — Proposed lightweight optional MITRE ATT&CK event mappings, with baseline requirement drivers and derived telemetry relevance. Verified the v18 Data Sources deprecation, current v20.1 release and DC0002, T1078 and T1110 example references against the primary ATT&CK site. Phase 1 approval remains pending.
- 2026-12-21 — Proposed D7 AI & agentic systems with L13 AI models & inference and L14 Agent orchestration & tool access. Verified current MCP protocol and model-token terminology from the primary specifications and API documentation. Identity credential audit, supplier relationships and ordinary functional source classifications retain their existing roles.
