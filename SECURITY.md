# Security and data handling

This repository contains an application-agnostic logging design, reviewed configuration and synthetic or sanitised evidence. Repository access does not authorise sharing production or supplier-confidential information.

## Data boundaries

- Retrieve official MITRE ATT&CK® STIX material through its pinned release into an approved external knowledge cache. The repository tracks the release lock and attribution references. The full KB may contain public threat intelligence, example URLs or other public identifiers; keep the original bundles outside application evidence and sample zones.
- Never commit production captures, credentials, API keys, bearer tokens, private keys, live internal addresses/hostnames, real usernames, customer or employee records, confidential supplier relationships, tenant IDs, sensitive prompts, model responses, retrieved content, tool arguments/results, or unsanitised working files.
- Keep raw captures, secrets, pseudonymisation mappings and keys outside the checkout. Never paste unsanitised logs into external tools or automated AI review.
- Use synthetic or approved sanitised summary evidence for app mappings and report inputs. Source identifiers, application aliases and supplier aliases must be safe to share. Public product/repository references may be retained in documentation/provenance.
- Keep any selected upstream fixture snapshot verbatim under data/vendor/ and only after licence/safety review. Derivatives live under data/own/ and pass strict sanitisation. Public ATT&CK knowledge does not establish approval to copy unrelated datasets or execute tests.

## Reporting a problem

If prohibited information reaches Git, logs, reports or another artifact, stop the affected workflow and notify the security owner via the approved incident channel. Redact diagnostic content and provide only location and category. Follow approved incident procedures for credential revocation, access restriction and coordinated removal. For KB integrity or mapping conflicts, retain the last approved snapshot and report the discrepancy without silently rewriting the upstream data.

Security exceptions require a narrow scope, reason, named approver and expiry. They cannot authorise prohibited credentials or production/customer information.

See [sanitisation](docs/05-sanitisation.md), [governance](docs/07-governance-and-gates.md) and [the ATT&CK knowledge base](docs/10-attack-knowledge-base.md). Deterministic checks and branch controls land in approved implementation phases. Incident contacts and tool choices remain in [open questions](docs/09-open-questions.md).
