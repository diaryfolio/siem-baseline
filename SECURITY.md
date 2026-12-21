# Security and data handling

This is a private repository for application-agnostic security logging design and synthetic or sanitised examples. Repository access does not authorise sharing production information.

## Prohibited content

Never commit or upload production captures, credentials or tokens, private keys, live account identifiers, internal hostnames or addresses, real usernames, customer or employee records, application forms, financial or health records, live supplier tenant or integration identifiers, confidential supplier relationships, session IDs or personal information. Keep raw captures, live AI prompts/responses, retrieved context, tool arguments/results, working files containing sensitive information and the pseudonymisation mapping table outside the checkout in approved storage. AI and MCP audit examples may contain approved synthetic or sanitised metadata, including numeric usage counts; never include actual API keys or bearer/access tokens. Never paste unsanitised logs into external tools, including AI review services.

Public upstream samples require licence, provenance and sensitive-data review before import. Vendor bytes must remain unchanged after a reviewed import. Derivatives live in data/own/ and must pass the same sanitisation requirements as any other owned sample. Reject unsafe upstream files instead of altering them in the vendor zone.

Use documentation IP ranges and reserved domains or explicitly approved synthetic identifiers. Follow [sanitisation](docs/05-sanitisation.md) and [governance](docs/07-governance-and-gates.md) when creating or reviewing examples. Local ignore patterns reduce accidental staging but have no enforcement authority.

## Reporting a problem

If sensitive data, a secret, or an unsafe file is detected, stop the affected workflow. Do not copy values into chat, issues, PRs or diagnostic messages. Notify the security owner through the organisation’s approved incident channel and include only the location and category of the exposure. Follow the incident response process to revoke exposed secrets, restrict affected access and coordinate removal from history, caches, artifacts or forks. Security owners determine required escalation and remediation.

Report gate, provenance or integrity failures using redacted findings and file paths. An exception requires security approval with a recorded reason, scope and expiry. Do not disable a control to clear a failing check.

Phase 1 has documentation only. The deterministic enforcement and protection controls are planned in Phases 3–5. Until those are implemented, avoid importing sample data and manually inspect all changes before sharing.

The reporting contact and escalation route are pending confirmation in [open questions](docs/09-open-questions.md).
