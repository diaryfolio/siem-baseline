# Sanitisation

Sanitisation is a mandatory, fail-closed deterministic gate for sample and scenario content. Public ATT&CK knowledge is acquired separately into a verified external cache; its full original threat-intelligence text is kept outside tracked fixtures and application evidence. AI-assisted review may flag suspicious text for humans; its output cannot pass, waive or replace a required control.

## Threat model

Applications across industries may handle identity, contact, financial, health, commercial and other confidential information. Logs may contain customer or employee names, identifiers, addresses, account details, application or transaction IDs, documents, session or authentication tokens, query text and request payloads. The fictional mortgage example illustrates sector-specific risks such as income, loan and bank details. Apply shared sanitisation controls to every application and configure approved entity rules for any additional sector-specific sensitive fields. Infrastructure events may expose internal hosts/IPs, namespaces, tenant or cloud account IDs, network topology, certificate details and service usernames. Software supply-chain and SaaS/third-party audit may additionally expose internal package names, artifact identifiers, supplier relationships, tenant or integration IDs, OAuth secrets and vendor support session details. Apply the same sensitive-data rules to the L11 and L12 sources and to supplier metadata in application mappings. AI model and agent/MCP audit may expose prompts and completions, retrieved documents, embeddings, agent memory, tool arguments and results, model/tenant identifiers, or credentials. Keep raw production content outside the repository. Prefer safe event metadata, synthetic correlation IDs, policy outcomes and numeric model-token usage for L13 and L14 examples. Credential tokens and API keys remain prohibited. Credential leakage enables unauthorised access, and correlated records may identify individuals even after direct identifiers are removed.

Risk arises during capture, preprocessing, agent review, Git commits, pull requests, CI logs or artifacts, vendoring, generated reports and replay. Git history and copied artifacts can retain material after a file is removed. Production raw logs and reversible maps stay in approved external storage. App evidence, D6 supplier aliases and compiled-report inputs use safe synthetic or sanitised identifiers and redacted counts/check results. ATT&CK references recorded in mappings use public IDs and exact upstream labels as provenance only. Source material containing real identifiers never enters the working tree or external AI or scanning services. Public upstream fixtures are also untrusted until reviewed.

## Layered controls

| Stage | Control and failure handling |
| --- | --- |
| External workspace | Use approved isolated storage for raw material and mappings. Restrict access to authorised operators. Keep public KB cache separate from sensitive working files and keys. |
| Local preparation | Run the deterministic sanitiser, review substitutions and test parsing before copying outputs to the repository. Local pre-commit checks mirror required deterministic checks. |
| Push | Enable GitHub secret scanning and push protection for supported secret patterns and custom patterns; security owns findings and configuration that prevents bypass of the required gates. |
| Pull request | Require schema/lint, whole-repo secrets, strict sanitisation, integrity, provenance and visible freshness results. Source errors and missing policy fail closed for gated zones. |
| Merge | Protect main, require CODEOWNERS and appropriate security reviewers, required blocking checks, prohibit direct pushes and admin bypass. |
| Review | AI/Copilot review is advisory, operates only on eligible sanitised content, and may raise further questions. |
| Scheduled operation | Rescan all versioned files and reviewed evidence on a schedule, using current rules, with redacted findings and security escalation. |

These are target controls for Phases 3–5. Until the guardrails are in place, sample imports and scenarios remain gated. See [governance](07-governance-and-gates.md).

## Deterministic checks

Apply format-aware parsing and bounded decoding of supported JSON, XML, text/syslog and any declared structured content. Check both values and keys, file names and relevant paths and metadata. Reject malformed or unsupported gated files and scanner errors, timeouts, missing policy files or unapproved binary/archive content. Do not silently skip a file because a detector cannot interpret it.

- Secrets: scan the whole repository for supported formats, high-confidence credential patterns, private-key markers and configured organisation-specific patterns. Run on proposed changes and scheduled full rescans; redact findings.
- PII and entities: recognise common email, phone, postal, account, financial and national identifier patterns, plus context-specific fields and approved dictionaries. Require schema/entity-specific review of request payloads and free text. Use deterministic rules as the gate, with any model-based entity discovery advisory.
- Network identifiers: extract IPv4, IPv6, host names, URLs and embedded identifiers from structured and free-text data. Allowed IPs must be in documentation ranges 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24 or explicitly approved synthetic ranges. Hostnames/domains must match reserved domains (e.g. example.com) or bounded approved synthetic patterns. Handle ports, brackets, IPv4-mapped IPv6, canonicalisation, case and trailing dots before matching. Unknown identifiers fail closed in log/scenario payloads.
- Organisational terms: normalise case and relevant encodings before matching the denylist in org-terms.yaml and approved external rule inputs. Keep confidential names and patterns outside Git if the policy itself could expose sensitive material.
- Provenance: require source, version/revision, applicable licence, sanitiser version/date and review evidence as defined by the zone. The upstream KB lock has separate release/hash/licence metadata. Event links to ATT&CK do not replace fixture provenance or authorise copying additional logs. Own content must have sanitised=true and pass scans. The flag by itself proves nothing.
- Per-zone policy: apply strict checks to data/own/ and scenarios/, validate vendor path/hash/approval and screen all newly selected upstream material before import. Include manifest metadata and derived records in review. Documentation and provenance may legitimately contain public project URLs, ATT&CK identifiers or illustrative reserved values; handle these contexts with scoped validation while retaining whole-repo secret and sensitive-data requirements. Treat compiled and gap output as sensitive unless its inputs and generated summaries meet repository data rules. Keep the complete public KB cache out of fixture parsing/replay and strict sample-zone scans; verify its provenance and integrity separately.

Security owns policy/sanitisation/org-terms.yaml, network-allowlist.yaml, entity-rules.yaml and exceptions.yaml. Record rule versions with validation results. Keep diagnostics limited to path, rule, location and category. Avoid printing the matched content or raw file excerpts.

## Pseudonymisation

Use consistent, typed, collision-safe pseudonyms across correlated samples and scenarios. Define a versioned scope such as a scenario or reviewed fixture collection. Canonicalise inputs by entity type before resolving a pseudonym; the same scoped original value maps to the same synthetic value whenever it reappears. Different entities should keep distinct identifiers where equality matters. Format-preserving substitutions are appropriate when parsers depend on shape, while values must remain demonstrably synthetic. Example substitutions include a reserved documentation IP, a controlled synthetic username, and a reserved domain.

Use a deterministic keyed derivation or explicitly maintained lookup with collision checks. The key and mapping table are sensitive assets in approved external storage. Do not use unkeyed hashes of low-entropy identifiers or include reversible material in the manifest. For the transformation, retain the non-sensitive algorithm/rule version and run date alongside the required source provenance. Scope identifiers deliberately to limit linkage across unrelated data sets. Security must approve scope, storage, retention and access management.

Preserve parser-relevant field types, outcome and event semantics. Shift timestamps within a sequence using one offset and preserve relative timing when meaningful; remove unrelated embedded original dates and values safely. Remove sensitive payloads that have no required semantics; preserve correlation using synthetic equivalents where required. Validate that repeated IDs still match across records after transformation, no unsafe content remains, and the sample still parses. When supplier, integration, model, agent or tool-run identifiers are necessary to reproduce a correlation, use the same approved synthetic identifier across the relevant records and application evidence summaries. Numeric inference token counts may be preserved or generated synthetically when approved and meaningful; never substitute or retain actual authentication bearer tokens as fixture content.

```mermaid
flowchart LR
  Raw["Raw input in approved external workspace"] --> Transform["Local typed substitutions"]
  Map["External protected mapping/key"] <--> Transform
  Transform --> Checks["Deterministic scan + parser checks"]
  Checks -->|pass| Own["Reviewed data/own/"]
  Checks -->|fail or error| Reject["Quarantine outside checkout"]
  Own --> CI["Strict CI and human review"]
```

## Correlation across sanitised events

```mermaid
flowchart LR
  subgraph Raw["Approved external workspace"]
    direction TB
    A["Event A • original actor"]
    B["Event B • same original actor"]
  end
  Map["Protected typed mapping"]
  A --> Map
  B --> Map
  Map --> SafeA["Event A • demo-user-01"]
  Map --> SafeB["Event B • demo-user-01"]
  SafeA --> Assert["Verify same actor and valid field format"]
  SafeB --> Assert
  Assert --> Scan{"Deterministic checks pass?"}
  Scan -->|Yes| Own["Reviewed owned samples"]
  Scan -->|No or error| Reject["Keep outside checkout"]
```

The two events retain their common actor without carrying the original identifier into Git.

## Exceptions and incident handling

An exception is narrow, documented and time-limited. It can address a demonstrated synthetic false positive or parsing ambiguity. It cannot authorise real secrets, customer data or other prohibited real identifiers. The submitter proposes the precise rule, file/field scope, reason, compensating checks, reviewer and expiry. Security approves in advance, and a reviewed change to exceptions.yaml records the approver and rationale. Exceptions must be machine-validated, reported and rescanned at expiry. Broad patterns, expired exceptions or missing approvals fail closed.

If a prohibited value reaches Git or an artifact, stop the workflow, handle the exposure through the security incident process and coordinate revocation/removal. Keep incident details and affected contents in approved internal systems. See [SECURITY.md](../SECURITY.md).

## Known limits and acceptance

Scanners may miss obfuscation, new credential formats, unstructured entities or logically identifying combinations of otherwise harmless fields. Pseudonyms and timing may still leak relationships. False positives can occur in synthetic data or public metadata. Automated checks supplement human review, synthetic generation and data minimisation.

The Phase 4 gate requires a red-team test using seeded fake credentials and PII, disallowed network identifiers, representative synthetic SaaS tenant/integration values that violate the approved rules, missing policies, invalid files, expired exceptions and scanner failures. Every prohibited or unprocessable case must block the gate, clean fixtures must pass, and a correlated multi-record fixture must retain intended equivalence and parseability. Do not stage actual production or customer material for testing.
