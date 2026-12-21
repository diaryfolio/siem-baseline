# Governance and gates

The user approves each phase, and maintainers own repository stewardship. Security architecture owns the logging model and requirements. Security owns sensitive-data controls and their policy files. App and product owners own inventory and evidence, including supplier relationships and the responsible service owner for external dependencies, and model/agent platform owners for applicable AI components. SIEM platform owners own bindings and collection validation. Named GitHub teams and reviewers will be confirmed before CODEOWNERS is created in Phase 3.

## Directory zones

| Zone | Editors | Required checks | Required reviewers |
| --- | --- | --- | --- |
| docs/, agent instructions, root metadata | Contributors | Documentation consistency and whole-repo secret scan | Design/maintainer owner; security for data-handling changes |
| model/, catalog/ | Contributors with security architecture ownership | Schema, unique stable IDs, references, requirement drivers, no SIEM syntax in catalog | Security architecture |
| apps/ | App/log owners and contributors | Schema, component and source references, supplier relationship metadata, evidence status and safe metadata | Application owner and security architecture |
| data/vendor/, data/vendor.lock.yaml | Sync tool only. Human reviewers approve additions/removals | Byte hashes and pinned provenance, licence and pre-import sensitive-data screening | Provider maintainer, security and legal/OSS as licence changes warrant |
| data/own/, scenarios/ | Contributors | Strict PII/entity, network allowlist, org-term and provenance checks; own-only scenario references | CODEOWNERS and security |
| mappings/, siem/ | Contributors | Schema, valid neutral references and binding validation | Platform owner |
| policy/ | Security owners only | Policy schema, approved narrow exceptions, regression and fail-closed tests | Security |
| tools/, .github/ | Maintainers | Tool tests, schema/lint and security controls, protected workflow review | Maintainer, security and platform as applicable |
| reports/ | Gap-report generation | Reproducibility and sanitised output | App/security reviewers of generated evidence |
| NOTICE, LICENSES/ | Maintainers | Applicable licence and attribution consistency | Legal/OSS and maintainers |

The public project licence already exists at root. Foreign licence texts, notices and imported material require the provider-specific review in [datasets](04-datasets-and-vendoring.md).

## Required PR checks

Enforce checks when their phase delivers the corresponding control (schema and secrets in Phase 3, strict sanitisation in Phase 4, vendor integrity and freshness in Phase 5). Provenance enforcement is required for each active data zone. All blocking checks must report successfully. Use narrow path-sensitive inputs while ensuring each required check reports a success/failure on every PR, including an explicit verified empty-zone result where applicable.

1. **Schema and lint.** Validate YAML/JSON shape, unique IDs, valid references, prefix-layer agreement against the active taxonomy (retired X4 is invalid), cloud-control-plane pair constraints, supplier relationship and source-link consistency, optional ATT&CK mapping shape and identifier format, absence of SIEM-specific syntax in catalog and scenario references only to samples under data/own/.
2. **Secrets.** Deterministic whole-repository secret scanning, with private pattern configuration supplied securely where needed.
3. **Strict sanitisation.** Deterministic PII/entity, IP/hostname allowlist and org-term checks on data/own/ and scenarios/, including metadata, fail closed on errors.
4. **Vendor integrity.** Compare retained bytes and metadata against data/vendor.lock.yaml, require valid entries and reviewed sync provenance, reject manual or unexpected changes.
5. **Provenance.** Require source, licence, sanitiser version and date for owned samples and scenario definitions, including their referenced inputs, plus provider-specific source, revision, hash, licence and review evidence for vendor material. Reject missing required fields.
6. **Freshness.** Warn on overdue evidence, upstream review or policy dates according to policy/freshness.yaml. This check is informational/non-blocking; expired sanitisation exceptions still fail the strict gate.

Review adverse examples that exercise each gate, including representative credential-bearing and sensitive AI/MCP payloads constructed entirely from synthetic values. Verify that a supplier view links existing source coverage rows without adding duplicate items to the reported domain or overall totals. AI/Copilot review remains advisory.

## Review and merge flow

```mermaid
flowchart TD
  PR["Proposed PR"] --> Zone["Identify changed zones and required reviewers"]
  Zone --> Checks{"All active blocking checks pass?"}
  Checks -->|No or error| Fix["Address findings and re-run"]
  Fix --> Checks
  Checks -->|Yes| Review{"Required human approvals?"}
  PR -.-> Fresh["Freshness warning and advisory AI review"]
  Fresh -.-> Review
  Review -->|Pending or rejected| Fix
  Review -->|Approved| Merge["Merge through protected main"]
```

The blocking checks expand as their phases are implemented. Freshness and AI findings inform the human review.

## Main branch protection

Phase 3 will set branch protection or equivalent required rules for main. Require pull requests with CODEOWNERS review, required blocking checks, security approval for security-controlled zones, and re-review when relevant content changes. Disable direct pushes and force pushes to main, prevent deletion, require checks for the reviewed revision and disallow administrative bypass. Validate and document the GitHub plan, permissions and protection settings available before relying on them. Confirm that policy-changing PRs cannot weaken the required checks they are being evaluated against.

Use a PR template with change purpose, phase, related docs/ADRs, verification results, open questions, applicable zones and a sanitisation attestation. Required checkbox wording for Phase 3: “I attest that this PR contains only synthetic or approved sanitised content and no prohibited production data, credentials or real identifiers.” Add a CODEOWNERS file after the team names are confirmed and implement policy/security path ownership. The files and workflows belong to Phase 3 rather than this documentation phase.

## Phase review

A phase ends with the relevant approval milestone in [roadmap](08-roadmap.md). Phase approval is separate from PR acceptance. Each phase needs a task list, test/verification results, reread of design and ADRs, and explicit handling of open decisions. The next phase starts only on the user's approval. Keep policy exceptions narrow under the workflow in [sanitisation](05-sanitisation.md).
