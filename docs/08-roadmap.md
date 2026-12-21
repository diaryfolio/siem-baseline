# Roadmap and approval gates

Work through the phases in order. Each phase requires explicit approval before its successor begins. Maintain a task list, verify the design and deliverables, and record decisions and unresolved findings at each gate.

```mermaid
flowchart TD
  P1["1 • ATT&CK-first design"] --> G1{"User approval"}
  G1 --> KB["2A • Full pinned KB and query index"]
  KB --> Map["2B • Mappings, scoped policy and compiler"]
  Map --> Gap["2C • Application evidence and first gap report"]
  Gap --> G2{"User reviews and approves report"}
  G2 --> P3["3 • Governance and knowledge update guardrails"]
  P3 --> G3{"User approval"}
  G3 --> P4["4 • Sanitiser and strict gate"]
  P4 --> G4{"Red-team validation and approval"}
  G4 --> P5["5 • Approved supplementary fixture sync"]
  Lic["Fixture licence review"] --> P5
  P5 --> G5{"User approval"}
  G5 --> P6["6 • Own samples, SIEM bindings and scenarios"]
  P6 --> G6{"Review completed validation"}
```

## Phase 1 — ATT&CK-first documentation and scaffolding

Status: redesigned 2026-12-21; approval pending.

- [x] Establish primary complete-KB architecture and local policy/evidence responsibilities.
- [x] Verify official ATT&CK release, all three collection digests, actual detection/log-source relationships, upstream anomalies, licensing and available tools.
- [x] Update documents, schemas in design examples, ADRs, taxonomy and diagrams to the new architecture.
- [x] Establish knowledge, profile, mapping, compiler and existing directory scaffolds, agent instructions, attribution and ignore rules.
- [x] Document assumptions and decisions.
- [ ] Verify the entire revised documentation set, examples, diagrams, links and phase boundaries.

Definition of done: a complete design that uses the upstream KB, separates discovery/requirements/evidence and retains the local application-agnostic taxonomy. All model, KB lock, catalog, application, mapping, profile and tooling implementation remains pending. Gate: explicit user approval to begin Phase 2.

## Phase 2 — Full knowledge base, baseline compiler and gap report

### 2A — Knowledge acquisition and indexing

- [ ] Confirm applicable licence handling, safe external cache location and approved ATT&CK release.
- [ ] Create knowledge/attack.lock.yaml for all Enterprise, Mobile and ICS bundle files and licence evidence at the same version.
- [ ] Implement verified acquisition, offline reading, full object/relationship indexing and issue diagnostics. Reuse official STIX/data tools where suitable.
- [ ] Query techniques, strategies, analytics, Data Components, all source-reference permutations and broader threat context. Verify all three bundles, raw object counts, exact mappings and anomaly visibility against the checked release.
- [ ] Establish explicit current/deprecated/revoked handling and a release-compatible source-reference identity.

### 2B — Application-agnostic compiler

- [ ] Create model YAML and schemas for D1–D7, L01–L14 and X1–X3; reserve retired X4.
- [ ] Implement candidate discovery over the complete active KB, scoped by reviewed product platform/role context. Preserve unmatched, ambiguous, unselected and unavailable inputs.
- [ ] Start with the D3 products of the fictional mortgage stack. Verify source capabilities and product roles/versions; use upstream input hints to propose native source/event relationships. Review mappings and local supplemental requirements.
- [ ] Extend the first example to Kubernetes, AWS and other applicable inventory items or discovery findings, including cloud pairs and supplier relationships. Assess AI/MCP producers where an application uses them.
- [ ] Create reviewed logging profile examples and compile the selected required inputs with local supplemental groups, tier/owner/quality and traceable lineage. No manually duplicated ATT&CK object catalog.

### 2C — Gap assessment and reporting

- [ ] Create apps/mortgage-app.yaml as the first worked-example mapping and a second small synthetic application (including a verified ATT&CK reference example such as AN0590) to exercise generic resolution.
- [ ] Validate schemas and semantic links; model actual evidence or explicit unknown/unmapped scope for all relevant components.
- [ ] Implement the application gap report: required rows and event/quality statuses, unresolved mandatory inputs and discovery candidates, domain/layer totals, ATT&CK analytic telemetry view and linked D6 supplier view.
- [ ] Verify deterministic results from the same inputs/as-of date, deduplication across overlapping analytics, partial/missing/unknown handling, applicability and approved exclusions, and failure on integrity/reference errors. Exercise offline mode.
- [ ] Produce the first report in reports/ and review assumptions and findings.

Definition of done: the complete KB is queryable, the profile compiler derives reviewed baseline requirements from upstream and local policy, and the report resolves different application inventories without duplicating coverage counts. No actual detection result is inferred from log presence. Gate: user reviews and approves the first gap report.

## Phase 3 — Governance and knowledge lifecycle

- [ ] Add CODEOWNERS, PR template, main protection and required checks with no admin bypass.
- [ ] Document and verify secret scanning/push protection, schema/lint and pinned-KB integrity checks.
- [ ] Implement release comparison and human-reviewed lock-update workflow, including mapping/profile impact, changed/retired objects and unresolved inputs. Keep the last approved release available and avoid auto-merge.
- [ ] Verify generated baseline lineage and coverage deduplication under protected updates.

Definition of done: operational repository guards and reviewable KB release changes. Gate: user approval.

## Phase 4 — Sanitiser and strict gate

- [ ] Confirm approved synthetic identifier policy, entity rules, safe evidence, external raw-data/mapping storage and exception owners.
- [ ] Implement deterministic sanitisation, consistent pseudonymisation, pre-commit and fail-closed required CI controls with redacted findings.
- [ ] Add policy files and scheduled rescan; test seeded synthetic secrets, personal/tenant identifiers, disallowed network values, unsafe AI/MCP payloads, expired exceptions and scanner failures.
- [ ] Prove clean samples parse and correlated values remain linked.

Definition of done: strict fail-closed validation operational with successful synthetic red-team coverage. Gate: user approval and red-team review.

## Phase 5 — Supplementary fixture sync

- [ ] Complete legal/OSS and safety review for selected raw fixture files; including licence of derivatives and notices.
- [ ] Implement Splunk attack_data and Elastic integrations fixture adapters, pin approved Tier 1/2 product inputs, and record fixture lock and mappings independently of ATT&CK.
- [ ] Verify fixture integrity, provenance, freshness warnings and scheduled human-reviewed diff PRs.

Definition of done: approved immutable fixture subsets, reproducible hashes and controlled changes, driven by actual compiled baseline requirements. Gate: user approval.

## Phase 6 — Own samples, bindings and scenarios

- [ ] Add synthetic/sanitised atomic sample manifests for approved event selectors and Splunk bindings first.
- [ ] Validate parsers, event/field collection and timing using approved tests.
- [ ] Implement a thin scenario renderer and owned replay/emulation adapters; select existing executable tests where applicable.
- [ ] Validate benign, adversarial and cross-layer scenarios against reviewed requirements and relevant ATT&CK analytics. Keep detection outcome evidence separate from log onboarding status.
- [ ] Review the improved app gap report and separately decide any further SIEM targets, tooling and coverage extensions.

Definition of done: reproducible fixture and validation evidence for representative approved requirements, with independent collection and detection results. Gate: user review and approval of results.
