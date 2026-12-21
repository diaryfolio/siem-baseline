# Agent instructions

## Purpose

Build an application-agnostic, SIEM-neutral catalog of required security log sources for any application stack.
Use a Domain → Layer → Log source taxonomy and the independent cross-cutting band.
Map application components and verified collection coverage to the catalog.
Deliver the catalog, application mapping and gap report first.
Add curated atomic logs and correlated scenarios in later approved phases.

## Workflow

- Keep product baselines, schemas, identifiers, reporting and fixture tooling reusable across applications, industries and deployment models. The mortgage application is the first worked example. Record each application’s inventory, applicability and collection evidence under apps/.
- Read [the roadmap](docs/08-roadmap.md) and the relevant documentation and ADR before any change.
- Work docs first. Update the affected documentation and ADR in the same PR if an implementation contradicts them, or stop and ask.
- Start a roadmap phase only after its explicit user approval. Maintain a phase task list, verify deliverables, reread for contradictions and stop at each gate.
- Propose design changes before implementing them. Record undecided items in [open questions](docs/09-open-questions.md).
- Verify external facts against primary sources and record the date and URL. Mark unsupported claims UNVERIFIED.

## Prohibitions

- Never commit real production data, credentials, real hostnames, IPs, usernames, customer data or raw captures.
- Never paste unsanitised logs into external tools, including AI assistants.
- Never hand-edit data/vendor/ or reference it directly from a scenario. Use reviewed samples in data/own/.
- Never put sourcetypes, SIEM query syntax or SIEM-specific bindings in catalog/.
- Never weaken or bypass a CI gate. Never edit policy/sanitisation/exceptions.yaml without a stated reason and named approver.
- Keep raw captures, unsanitised working files and pseudonymisation mappings outside the repository.

## Conventions

- Domain IDs D1–D7, cross-cutting IDs X1–X3. Layer IDs use a fixed two-digit number (L01–L14 today, L15 onward in sequence). Source IDs inherit the padded layer prefix, for example L04.03 or X2.01. Preserve published IDs and sort by layer ID.
- Source IDs identify one producing layer or one cross-cutting category. Derive the domain from the layer. Classify delivery pipeline audit (L10), dependency and artifact-integrity audit (L11), and supplier-specific SaaS/third-party audit (L12) independently. Record the third-party relationship in the app inventory, retain the functional layer of its other streams, and link their coverage in D6 without duplicating source counts. X4 External is retired and reserved against reuse. Use the producing-stream and paired-source rules in [ADR 0002](docs/adr/0002-classification-and-paired-sources.md).
- Classify model and inference security telemetry (L13) independently from agent and tool-access telemetry, including MCP (L14). Preserve the functional layer of credential lifecycle, cloud, data and supplier audit. Record only approved safe audit metadata and synthetic examples; distinguish model token counts from confidential credentials.
- Optional reviewed ATT&CK event mappings use current Data Components and relevant techniques, with release/date and rationale. Baselines reference events and may cite ATT&CK as a requirement driver. Keep other requirement drivers and actual onboarding/detection evidence independent. Use the [data model](docs/03-data-model.md#mitre-attck-relationships).
- Sample ID: `<vendor>.<product>.<log-type>.<event>.<format>[.<variant>]`. Use lowercase slugs. Treat published IDs as stable.
- Use YAML with two-space indentation, UTF-8, explicit keys, quoted date strings, no duplicate keys or aliases, and stable ordering where order has no semantic meaning.
- Use sentence case and avoid emoji in documentation. Prefer clear descriptions and repository-relative links. Use SVG or Mermaid diagrams for taxonomy, workflows, relationships and examples where they aid understanding; keep diagram labels consistent with the catalog and design docs.

## Zones

| Zone | Purpose | Who or what may edit |
| --- | --- | --- |
| docs/, AGENTS.md, CLAUDE.md | Design, decisions and instructions | Contributors, subject to designated owner review |
| model/, catalog/ | Canonical taxonomy and baseline | Contributors with security architecture review |
| apps/ | Component inventory and collection evidence | App/log owners, including the responsible supplier/service owner where applicable, with security architecture review |
| data/vendor/, data/vendor.lock.yaml | Pinned upstream snapshots and integrity metadata | Sync tool only, human review required |
| data/own/, scenarios/ | Sanitised samples and sequences | Contributors with security and CODEOWNERS review |
| mappings/, siem/ | External IDs and SIEM bindings | Contributors with platform owner review |
| policy/ | Sanitisation and freshness controls | Security owners only |
| tools/, .github/ | Automation and governance | Maintainers with security/platform review as applicable |
| reports/ | Generated coverage output | Gap-report tool only |
| LICENSES/, NOTICE | Reviewed upstream attribution | Maintainers with legal/OSS review |

See [governance](docs/07-governance-and-gates.md) for required checks.

## Verification

| Check | Command |
| --- | --- |
| Lint | Not yet available (Phase 2/3). |
| JSON Schema validation | Not yet available (Phase 2/3). |
| Gap report for a selected application | Not yet available (Phase 2). |
| Strict sanitisation, vendor integrity | Not yet available (Phases 4 and 5). |

Update this table with verified commands as tooling lands. Until then, manually review documentation, references, file boundaries and data safety.

When unsure, ask the user and record the question in [docs/09-open-questions.md](docs/09-open-questions.md).
