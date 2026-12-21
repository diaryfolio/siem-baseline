# Roadmap and decisions

The user requested a smaller ATT&CK-first project. The design on test uses the entire canonical KB and three types of authored YAML records. Existing repository history and the user's test2 backup retain the previous detailed plans.

```mermaid
flowchart TD
  P1["1 · Minimal design"] --> G1{"User approval"}
  G1 --> P2["2 · Pinned KB and first gap report"]
  P2 --> G2{"User reviews report"}
  G2 --> P3["3 · Required governance controls"]
  P3 --> G3{"User approval"}
  G3 --> Optional["Optional validation using existing tools"]
```

## Phase 1 — Design

- [x] Verify all three v20.1 bundle digests, reference relationships, anomalies and licence.
- [x] Consolidate documentation, classification, source rules and app evidence into one minimal contract.
- [x] Remove redundant registries, speculative module scaffolds and duplicated ADRs.
- [x] Retain the local taxonomy, generic application examples, data-handling rules and approved gates.
- [x] Verify final documentation, examples, diagrams and scaffolding.

Verification on 2026-12-21 covered five design documents, 29 local links, three YAML examples, eight rendered Mermaid diagrams, four SVGs and the three placeholder-only working directories. Ignore rules preserve future YAML and ignore local KB cache and generated reports.

Gate: explicit user approval.

## Phase 2 — One working assessment

- [ ] Confirm the starting release/cache/licence and choose existing STIX tools. Create attack.lock.yaml, retrieve and verify the three complete collections, support offline queries and preserve anomaly diagnostics.
- [ ] Create baseline.yaml and validate taxonomy, source rules, required selections and local policy. Generate relevant discovery data and native selectors from upstream refs, review only the necessary local producer scope.
- [ ] Create apps/mortgage-app.yaml starting with the D3 stack, then other applicable components and suppliers. Exercise a second synthetic Windows app. Verify producer capabilities, evidence and exclusions.
- [ ] Build one tool entry point for acquisition, query, validation and report generation. Produce requirements and a gap report with all upstream lineage, unresolved selected inputs, deduplicated source totals and linked supplier views. Check deterministic/offline operation, integrity failure, partial/unknown gaps and coverage across different applications.

Gate: the user reviews and approves the first gap report.

## Phase 3 — Guardrails

- [ ] Add required review/CODEOWNERS, PR attestation, main branch protection, schema/semantic integrity and whole-repo secrets checks. Prevent direct pushes and admin bypass, confirm supported GitHub plan controls and owners.
- [ ] Make knowledge updates reviewable against the last approved release: compare changed/deprecated objects, source-rule and selection impact and report findings. Require owner approval. Surface freshness as a warning; integrity and required policy/secret failures block.
- [ ] Verify control behaviour, safe evidence and security exception handling.

Gate: user approval.

## Optional later validation

Reuse pinned external fixtures or executable tests only where the first report establishes a validation need. Splunk attack_data and Elastic integrations are potential fixture sources. Atomic Red Team and Stratus Red Team provide existing execution tests and Attack Flow provides sequence narratives. Links and checked licence sources are in [licence record](../LICENSES/README.md).

The core repository requires no fixture library, custom scenario format, runner, replay engine or provider adapters. Before copying fixtures, require explicit approval of the exact path licence/provenance and a separately approved fail-closed sanitisation gate with seeded synthetic tests, consistent pseudonymisation and approved network/entity/org rules. Before running tests, require an approved lab target, pinned test ID/version, prerequisites and cleanup. Use external results as safe evidence. Future additions are scoped and approved separately.

## Decisions and open questions

| Decision or assumption | Confirmation needed |
| --- | --- |
| Full upstream knowledge with a pinned external cache and one root lock | Approve v20.1 or verify a newer release, cache location and intended licence handling |
| One shared policy and one inventory/evidence file per app | Approve schema shape and implementation language/existing STIX library |
| Derive native requirements by reviewed reusable rules, without allocated source/event IDs | Confirm real product scope, role, version, native syntax, upstream reference anomalies and review owners |
| D1–D7, L01–L14 and X1–X3 classify telemetry producers | Confirm applicable supplier links and managed-service pairs |
| Apply approved technique/strategy/analytic selections and local supplements | Confirm initial profile scope, priorities, policy drivers, quality and evidence thresholds (90 days proposed) |
| Evaluate safe evidence and show unresolved selected inputs distinctly | Confirm target, evidence workflow and report acceptance criteria |
| Reuse validation tools on demand | Confirm future fixture/test scope and applicable rights when needed |
| Keep the existing GPL project licence and separate upstream attribution | Complete applicable licence and distribution review |
| Phase 3 controls and human review | Confirm review owners, incident/security contact and GitHub plan |

The upstream facts are recorded in [knowledge base](10-attack-knowledge-base.md). All local examples are fictional or illustrative pending actual review.
