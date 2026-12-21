# Governance and gates

The user approves roadmap phases; maintainers implement the reviewed design. Security architecture owns local classification, requirement policy and source-map approval. App/product owners own accurate producer and deployment information and dated observation evidence, including supplier and AI service owners where applicable. SIEM platform owners maintain bindings and validation. The designated GitHub teams and permissions are confirmed before CODEOWNERS and branch protections are configured.

## Repository zones

| Zone | Editor | Required checks | Review |
| --- | --- | --- | --- |
| docs/, agent instructions, root metadata | Contributors | Design consistency, whole-repo secrets | Maintainer, applicable design/security owner |
| knowledge/attack.lock.yaml | KB acquisition/update tool | Entire release verified, three collections, hashes, licence/notice, reviewed release diff | KB maintainer and security architecture; legal/OSS for terms |
| External KB cache/index | Verified acquisition and index tools | Lock digests, structure/version, non-destructive activation, anomaly diagnostics | Maintainers |
| model/, catalog/ | Contributors | Schema, stable IDs, producer/event applicability and documentation, no platform-specific SIEM syntax | Security architecture and log owners |
| mappings/attack/ | Contributors / candidate generator | Exact pinned input references, scope, mapping review, native event/source consistency, partial/unresolved handling | Product/log owner and security architecture |
| profiles/ | Contributors | Valid selected IDs, rationale, tier, reviewed exclusions and local groups | Security architecture and policy owners |
| apps/ | App/log owners | Product/role/supplier scope, profile/evidence references, dated safe metadata and applicability decisions | Application owner and security architecture |
| mappings/fixtures/, siem/ | Contributors | Valid neutral source/event references, licence provenance/binding validation | Platform owner |
| data/vendor/, data/vendor.lock.yaml | Fixture sync tool | Exact file hashes, pinned licence and provenance and pre-import safety | Fixture maintainer, security, OSS/legal as applicable |
| data/own/, scenarios/ | Contributors | Strict PII/entities, network allowlist, org terms, provenance and own-only replay references | CODEOWNERS and security |
| policy/ | Security owners | Approved rules and exceptions, fail-closed tests | Security |
| tools/, .github/ | Maintainers | Relevant regression, schema/lint and security controls | Maintainer, security/platform as applicable |
| reports/ | Compiler and gap-report tools | Reproducible outputs, supplier-view deduplication, sanitised evidence | Application/security reviewers of generated evidence |
| NOTICE, LICENSES/ | Maintainers | Correspondence to pinned licences and attribution | Legal/OSS and maintainers |

KB release metadata and fixture lock metadata have independent lifecycles. No raw KB bundle, unapproved dataset or sensitive evidence belongs in tracked application data.

## Required checks

Activate mandatory checks as the approved implementation phases deliver them. Every required check reports success or failure on every relevant PR, with an explicit empty-zone result where applicable.

1. **Schema and semantic lint.** Validate project YAML/JSON, active taxonomy and stable IDs, exact pinned KB references, map scope and review status, selected external IDs, local source/event ownership and native selectors, product applicability, paired controls, profile and evidence metadata, own-only replay and absence of SIEM configuration in the neutral catalog. Valid unresolved mappings remain findings, while malformed approvals or invalid references fail validation.
2. **KB release integrity.** Verify all three collections against a reviewed release lock and maintain auditable candidate-diff handling. Preserve original bytes and report upstream missing/unmatched log references. Never substitute an unverified release or silently drop a required input. Validate generated compiler lineage and deduplication against the verified KB.
3. **Secrets.** Deterministic whole-repository secret scanning, including documentation and evidence metadata.
4. **Strict sanitisation.** Deterministic PII/entity, IP/hostname allowlist and org-term checks on owned samples and scenarios, including metadata. Fail closed for errors or uncovered content. Ensure application/evidence summaries meet the same safe-data policy.
5. **Fixture vendor integrity.** Compare retained fixture bytes and metadata to data/vendor.lock.yaml, requiring reviewed sync provenance and licence.
6. **Provenance.** Require release/pin and source references for mapped knowledge and appropriate product verification; require approved source, licence, sanitiser version/date for owned fixtures/scenarios and commit/hash/licence/review for copied fixture files.
7. **Freshness (informational).** Warn of new upstream knowledge/fixture releases, overdue reviews and evidence ages according to policy/freshness.yaml. Expired evidence affects coverage status; expired sanitisation exceptions still fail the strict gate.

No live ATT&CK service call is required for reproducible local lint/report execution when the pinned cache is present. Validate coverage counters and D6 links so the same source/event contributes once per component and collection target even when referenced by several analytics. Keep approved mandatory inputs separate from discovery candidates.

## Review and merge flow

```mermaid
flowchart TD
  PR["Proposed change"] --> Zones["Identify knowledge, mapping, policy or data owners"]
  Zones --> Checks{"Active blocking checks pass?"}
  Checks -->|Failure/error| Fix["Resolve failure and re-run"]
  Fix --> Checks
  Checks -->|Yes| Impact["Review compiled baseline/coverage impact"]
  PR -.-> Warnings["Freshness warnings / advisory AI review"]
  Warnings -.-> Impact
  Impact --> Approve{"Required human approval?"}
  Approve -->|Pending/rejected| Fix
  Approve -->|Approved| Merge["Merge through protected main"]
```

A KB upgrade PR must list changed/deprecated/added objects or inputs that affect current mappings and profiles, unresolved matches and baseline diff impact. Retain old results and cache until activation is approved. Changes to requirement policy need rationale and review; upstream additions do not automatically become mandatory.

## Main branch protection

Phase 3 adds .github/CODEOWNERS, a PR template with sanitisation attestation, required branch checks and secret scanning/push protection. Protect main against direct pushes and force pushes, require applicable CODEOWNERS/security review, checks against the reviewed revision and no administrative bypass. Confirm the GitHub plan and available controls before relying on them. Required security policy cannot be weakened by PRs changing the check itself.

The PR template records change purpose, current phase, relevant ADRs, KB release/hash impact (where applicable), mapping or policy decisions, verification results and this attestation:

- [ ] I attest that this PR contains only synthetic or approved sanitised content and no prohibited production data, credentials or real identifiers.

AI review is advisory. Deterministic checks and human authorisation determine acceptance.

## Phase gates

Every phase has a task list, definition of done, verification and explicit user approval before progressing. See [roadmap](08-roadmap.md). License/attribution, sanitisation and owner review are applied to the appropriate input zones and never replaced by successful ATT&CK mapping.
