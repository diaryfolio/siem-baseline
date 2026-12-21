# Agent instructions

## Purpose and scope

Use the complete pinned MITRE ATT&CK® KB to discover security telemetry for any application. Apply reviewed local policy and classify native producers, then assess actual collection against resulting requirements. Keep the assessment SIEM-neutral, with Splunk as the first planned evidence target.

## Workflow

- Read [the design](README.md) and [roadmap](docs/08-roadmap.md). Work docs first and update affected contracts with changes.
- Begin each phase after explicit user approval. Record assumptions, verify deliverables and stop at its gate.
- Verify upstream facts against primary sources, with date and URL. Mark unverified facts as such.
- Prefer official STIX/data tooling and reuse existing validation tools. Add a local data structure or module only when the assessment needs it.

## Model

- Preserve every object and relationship of Enterprise, Mobile and ICS in the version-pinned external cache. Use upstream IDs, source names and channels; historical objects stay queryable.
- Generate discovery candidates from the knowledge graph. One shared baseline.yaml holds reviewed policy, source rules and genuine supplemental requirements. Each app has one inventory/evidence file.
- Keep D1–D7, L01–L14 and X1–X3 as reporting classifications. Layers use exactly two digits and X4 is reserved. Classify each stream once by its producer.
- Derive native event identities from reviewed source-specific selectors. Deduplicate by component, stream, selector and collection target. Retain every upstream driver. Keep unresolved and excluded inputs visible. Collection evidence and detection test outcomes answer different questions.
- Supplier views link existing source assessments. Include distinct managed-service data and control plane sources. Distinguish AI usage counts and secret credentials.
- Use UTF-8 YAML, two-space indentation, quoted dates, no duplicate keys or aliases.

## Security and ownership

Follow [SECURITY.md](SECURITY.md). Keep all raw captures, credentials, live identifiers, customer/supplier data and sensitive AI payloads outside the checkout and external AI tools. Use synthetic or approved sanitised evidence only. Verify source integrity and relevant licence before reuse. Require owner review of policy, scope, source rules and evidence, security review of sensitive changes, and protected-main checks once Phase 3 is approved. Never bypass an active gate.

## Verification

See [README.md](README.md) for the commands. Run the offline validation and assessment with a fixed as-of date, and run the bundled regression checks with python -m unittest discover -s tools -p 'test_*.py' -v. Verify links, diagrams, schema/reference integrity, scope and data safety with changes. Phase 3 starts only after the user reviews the first gap report.
