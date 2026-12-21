# Security and data handling

- Keep the complete public ATT&CK bundles in a verified external cache and track their release lock. Check the applicable licence and preserve attribution.
- Never commit production logs, credentials, API keys, OAuth tokens, private keys, real internal hostnames/IPs/usernames, customer or employee information, confidential supplier/tenant identifiers, raw prompts, model responses, embeddings, retrieved documents or agent tool arguments/results.
- Application inventory and evidence use synthetic or approved sanitised aliases, dates, counts, field names and check results. Keep any reversible pseudonymisation maps, keys and raw material outside the checkout. Never send unsanitised logs to external tools or AI assistants.
- Use scoped evidence references and keep report output local unless its inputs and content meet the same safety rules. Keep SIEM credentials outside policy and application files.
- Before any sample copying or execution work, obtain the applicable licence, safety and target approvals. Strict sanitisation must fail closed on prohibited values, invalid data or scanner errors. Exceptions require reason, limited scope, security approver and expiry, and cannot allow prohibited production data or secrets.
- Protect main through required review, schema/integrity checks and whole-repository secret scanning, with no direct pushes or admin bypass. These controls are Phase 3 deliverables.

If sensitive data is exposed, stop the affected workflow, report the location/category without repeating the value, and use the designated security incident process. On an ATT&CK integrity error retain the last approved release and report the failure. Incident contacts and pending controls are tracked in the [roadmap](docs/08-roadmap.md).
