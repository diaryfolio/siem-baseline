# Agent instructions

## Purpose

Build an application-agnostic, SIEM-neutral security logging assessment.
Use the complete version-pinned MITRE ATT&CK® KB as the primary detection and telemetry knowledge source.
Map upstream log references to local producing streams, apply reviewed policy and resolve application scope.
Compile required telemetry and compare it with verified collection evidence to produce gap reports.
Add reviewed fixture samples and detection validation in later approved phases.

## Workflow

- Read [the roadmap](docs/08-roadmap.md), [the ATT&CK design](docs/10-attack-knowledge-base.md) and relevant docs/ADRs before editing.
- Work docs first. Update affected docs and ADRs in the same PR if a change contradicts them, or stop and ask.
- Start each roadmap phase only after explicit user approval. Keep a phase task list, verify deliverables, reread for consistency, report assumptions/questions, and stop at each gate.
- Propose significant design changes for review. Record open decisions in [docs/09-open-questions.md](docs/09-open-questions.md).
- Verify external facts against primary sources with dates and URLs. Mark unsupported facts UNVERIFIED.

## Knowledge and baseline rules

- Preserve all objects and relationships from the pinned Enterprise, Mobile and ICS STIX collections. Use ATT&CK's canonical IDs, relationships, object versions and original log-reference strings. Keep the public KB in an external verified cache; track its lock metadata. Never hand-edit upstream KB content.
- Extract current detection strategy → analytic → log-source/Data Component relationships automatically. Keep deprecated and revoked objects for history, outside active candidate selection.
- Use the complete KB for discovery; apply reviewed platform/role/product mappings, profile selections and local policy to establish the required baseline. Never infer a mandatory requirement from an upstream reference alone. Unresolved references or applicability remain visible.
- Do not recreate ATT&CK technique, tactic, analytic, data-component or threat-group registries by hand. Product events and source identities are the minimal reviewed native selectors needed for local classification, supplements and collection verification.
- Derive ATT&CK coverage from compiled source/event requirements and observed evidence. Detection coverage requires actual validated detection evidence.

## Prohibitions

- Never commit real production data, credentials, real internal hostnames/IPs/usernames, confidential supplier or tenant values, customer data or raw captures. Keep raw prompts, tool payloads and unsanitised logs outside the checkout.
- Never paste unsanitised logs into external tools or AI assistants. Keep pseudonymisation maps and keys outside the repository.
- Never hand-edit data/vendor/ or reference it from scenarios. Scenario replay uses reviewed data/own/ sample IDs.
- Never put SIEM sourcetypes or query syntax in the neutral catalog. Preserve original upstream log labels as provenance in mappings; platform bindings belong in siem/.
- Never bypass CI controls or edit policy/sanitisation/exceptions.yaml without a recorded reason and security approver.

## Conventions

- Domain IDs D1–D7; producing layers L01–L14 with fixed two-digit numbering; cross-cutting X1–X3. X4 is retired and reserved.
- Source IDs such as L04.03 and X2.01 inherit one producing layer/category. Stable IDs remain unique and are never reused. Apply the paired-source rule for applicable cloud management streams. Classify L10 delivery, L11 artifact integrity, L12 supplier audit, L13 AI inference and L14 agent/tool access independently.
- The application inventory records supplier relationships and functional source evidence. D6 views link assessed source rows without duplicating totals. Record AI token counts as numeric usage; credentials are secrets and their lifecycle audit follows the producing identity system.
- ATT&CK tuple identity comprises collection, Data Component ID, exact source name and channel, plus analytic-specific mapping scope if required. Local source/event keys stay stable when the KB version changes.
- Sample IDs use `<vendor>.<product>.<log-type>.<event>.<format>[.<variant>]`. Use lowercase slugs.
- Use UTF-8 YAML, two-space indentation, quoted ISO dates, no duplicate keys or aliases. Use sentence case and no emoji in docs. Keep Mermaid/SVG diagrams consistent with the design.

## Zones

| Zone | Purpose | Editors / review |
| --- | --- | --- |
| docs/, agent instructions | Design, decisions, conventions | Contributors and designated owners |
| knowledge/ | Pinned ATT&CK release lock and attribution references | KB sync maintenance and human review |
| model/, catalog/ | Taxonomy, local product/source/event definitions and supplements | Security architecture review |
| mappings/attack/ | Reviewed ATT&CK log-reference mappings | Product/log owners and security architecture |
| profiles/ | Threat/telemetry selections, local policy sets and decisions | Security architecture and applicable policy owners |
| apps/ | Component inventory, applicability and collection evidence | App/log/supplier owners and security architecture |
| mappings/fixtures/, siem/ | Sample provenance mappings and SIEM bindings | Platform owner review |
| data/vendor/, vendor lock | Approved fixture snapshots | Fixture sync tool, human review |
| data/own/, scenarios/ | Sanitised samples and sequences | CODEOWNERS and security |
| policy/ | Sanitisation/freshness configuration | Security owners |
| tools/, .github/ | Automation, validation and governance | Maintainers, platform/security owners |
| reports/ | Generated baseline, discovery and gap output | Compiler/report tools |
| LICENSES/, NOTICE | Source attribution | Maintainers and applicable legal/OSS review |

## Verification

| Check | Command |
| --- | --- |
| Resolve and verify ATT&CK release / query the KB | Not yet available (Phase 2). |
| Lint and schema validation | Not yet available (Phases 2–3). |
| Compile baseline and run selected application gap report | Not yet available (Phase 2). |
| Strict sanitisation and fixture integrity | Not yet available (Phases 4–5). |

Record real commands here when they land. During Phase 1, check docs, diagrams, links, YAML examples, directory scope and data safety.

When unsure, ask and record the question in [open questions](docs/09-open-questions.md).
