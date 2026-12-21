# Roadmap and approval gates

Each phase requires explicit user approval before work on the next phase begins. Track the phase list, verify the deliverable through its normal entry point, reread the relevant docs and ADRs for contradictions and report assumptions and open questions at each gate.

## Delivery sequence

```mermaid
flowchart TD
  P1["1 • Documentation and ADRs"] --> G1{"User approval"}
  G1 --> P2["2 • Model, catalog and gap report"]
  P2 --> G2{"First gap-report review and approval"}
  G2 --> P3["3 • Governance guardrails"]
  P3 --> G3{"User approval"}
  G3 --> P4["4 • Sanitiser and strict gate"]
  P4 --> G4{"Red-team validation and user approval"}
  G4 --> P5["5 • Vendor sync"]
  Lic["Legal / OSS approval"] --> P5
  P5 --> G5{"User approval"}
  G5 --> P6["6 • Own samples, bindings and scenarios"]
  P6 --> G6{"Review completed validation"}
```

## Phase 1 — Documentation and instructions

Status: complete on 2026-12-21; approval pending.

- [x] Write docs/00 through docs/09 in full.
- [x] Write ADRs 0001 through 0011 and the linked SVG and Mermaid diagrams.
- [x] Create AGENTS.md, CLAUDE.md, SECURITY.md, README.md, NOTICE and LICENSES/ placeholder.
- [x] Establish directory placeholders and .gitignore.
- [x] Check licence and provider facts against primary sources, with dated findings and explicit UNVERIFIED items where needed.
- [x] Record unresolved decisions and assumptions.
- [x] Finish the consistency and deliverable verification.

Verification on 2026-12-21: checked the requested paths and ADR numbering, local Markdown links and fences, YAML example syntax, Git ignore rules and phase scope. Re-read the documentation and ADRs for consistency with the brief. Verified the application-agnostic design, D1–D7/L01–L14/X1–X3 identifiers, retired X4 convention, cloud-managed pairing and SaaS supplier classification throughout all ten design docs and eleven ADRs. Checked 103 local links and 24 illustrative YAML blocks, including the optional ATT&CK mapping and AI/MCP taxonomy design, rendered all 18 Mermaid diagrams, and inspected the three SVG diagrams.

Definition of done: the design, decisions and repository skeleton are ready to review. The phase contains no implemented tooling, CI workflow, catalog records or sample payloads. Gate: explicit user approval to start Phase 2.

## Phase 2 — Model, catalog and gap report

Status: pending approval.

- [ ] Finalise schemas and model/domains.yaml, layers.yaml, crosscutting.yaml and tiers.yaml for D1–D7, L01–L14 and X1–X3. Reserve retired X4 against reuse.
- [ ] Start with D3 (L04–L06). Verify product versions, documentation sources, event availability, drivers and owner roles. Author reusable product baselines and event registries for Node.js, React/Java service application audit as appropriate, Tomcat, MongoDB and Oracle, using the first worked example to select the initial products. Add lightweight reviewed ATT&CK Data Component/technique mappings to selected events when useful; keep mapping optional and derive telemetry context through baseline event references.
- [ ] Extend the initial reusable product catalog to Kubernetes audit, AWS CloudTrail, CloudWatch and GuardDuty and the message-broker placeholder, including applicable paired sources. Record unsupported or unresolved sources.
- [ ] Create apps/mortgage-app.yaml as the initial worked-example mapping, with evidence or explicit unknown/unmapped statuses for all relevant components. Assess applicable L10 software delivery, L11 artifact-integrity and L12 SaaS/supplier-specific producers independently, recording third-party relationships and discovery gaps where their products or sources are unresolved. Assess L13 model/inference and L14 agent/tool producers when an application uses AI or MCP; record unresolved applicability without assuming AI is deployed in the worked example. Support application-specific mappings under apps/ using the same generic schema.
- [ ] Implement generic schema validation and the gap-report tool accepting a selected application mapping. Produce the first report in reports/ and validate classification, tier, paired sources, the D6 supplier view and coverage calculations without duplicate source counts. Exercise the same tooling against a second small synthetic mapping with a different component set to confirm reusable baseline resolution.

Definition of done: the approved taxonomy is machine-readable, reusable baseline events resolve against application-specific evidence, and the same report tool evaluates different valid application mappings. The report surfaces missing, partial, unknown and unresolved applicability with owner and priority. Gate: user reviews and approves the first gap report before Phase 3.

## Phase 3 — Governance guardrails

Status: pending approval.

- [ ] Confirm ownership, GitHub settings availability and security reporting contacts.
- [ ] Add .github/CODEOWNERS and pull_request_template.md with sanitisation attestation.
- [ ] Document/configure main branch protection, required reviews/checks and no admin bypass.
- [ ] Enable secret scanning/push protection and schema/lint CI workflow; document verification commands.

Definition of done: core PR policy and deterministic secret/schema checks work, with branch protections verified and security-owned changes reviewed. Gate: user approval.

## Phase 4 — Sanitiser and strict gate

Status: pending approval.

- [ ] Confirm entity rules, disallowed terms, allowlisted synthetic network ranges/hostnames and external mapping-store policy.
- [ ] Implement local deterministic sanitiser, consistent pseudonymisation, pre-commit and strict required CI gate.
- [ ] Add policy/sanitisation files and exceptions workflow, scheduled rescan and redacted diagnostics.
- [ ] Run red-team tests with seeded synthetic secrets, PII, disallowed identifiers and forced scanner failures; prove clean compatible records and correlated pseudonyms.

Definition of done: fail-closed strict controls are operational and the documented red-team checks pass. Gate: user approval and successful red-team validation.

## Phase 5 — Vendor sync

Status: pending approval and licence review.

- [ ] Obtain legal/OSS approval of pinned licence scope, compatibility and any fallback in docs/04.
- [ ] Implement reusable provider adapters and an approved product-source allowlist for Tier 1 and 2 items. Seed it with the initial worked-example products and extend it when additional catalog requirements are approved.
- [ ] Add vendor.lock.yaml, immutable retained upstream bytes, mapped source IDs and attribution/licence files.
- [ ] Implement scheduled diff PR and reviewed changes, integrity checks, provenance and non-blocking freshness policy.

Definition of done: approved provider files reproduce from pinned revisions, unsafe or unlicensed files are rejected, and the next sync is a human-reviewed diff PR without auto-merge. Gate: user approval.

## Phase 6 — Samples, bindings and scenarios

Status: pending approval.

- [ ] Create reviewed synthetic/sanitised atomic samples and manifests under data/own/.
- [ ] Create Splunk bindings first, with parser and field acceptance checks.
- [ ] Implement thin scenario renderer/replay adapters and benign, adversarial and cross-layer scenarios, reusing external tools as appropriate.
- [ ] Validate sanitisation, own-only sample references, stable correlation, timing and expected outcomes.
- [ ] Use validated SIEM evidence to update the selected application’s gap report, starting with the worked example, and document findings. Add Elastic or Sentinel bindings only when approved and needed.

Definition of done: approved representative Tier 1/2 product sources have safe reusable fixture and validation coverage; the team can reproduce parsing, collection and scenario expectations in an authorised test environment. Gate: user reviews the completed validation results and approves any further expansion.
