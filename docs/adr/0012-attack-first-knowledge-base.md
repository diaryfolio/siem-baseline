# ADR 0012 — Complete MITRE ATT&CK® knowledge as upstream

Status: proposed for Phase 1 approval.

## Context

ATT&CK now contains detection strategies, platform analytics, Data Components and linked log-source names/channels. The earlier design proposed a largely hand-authored product/event catalog with optional ATT&CK annotations, duplicating upstream work. The user requested a redesign to leverage the knowledge base in its entirety.

The v20.1 official Enterprise, Mobile and ICS collection files were inspected on 2026-12-21. Their digests matched the published release assets; the inspected analytic input relationships include omissions and unmatched tuples that must remain visible. See [verified release](../10-attack-knowledge-base.md#verified-release).

## Decision

Use the complete versioned STIX KB as the canonical detection and telemetry knowledge layer. Preserve every collection/object/relationship in a hash-verified external cache with a tracked release lock and attributable source metadata. Query active strategies, analytics, Data Components and context relationships; retain historic objects for traceability.

Derive discovery candidates automatically from all relevant upstream references. Maintain reviewed exact mappings to local native product sources/events and their applicability. Compile mandatory baseline requirements through approved profile selections and local supplemental policy, with dated application evidence for gap reporting. Use existing ATT&CK access/validation tooling where suitable.

## Consequences

The project can reuse upstream improvements without manually copying its threat and event-reference catalog. Complete upstream discovery and local mandatory scope remain distinct, and source coverage never claims an effective detection solely from telemetry presence. The workflow must manage KB release integrity, graph anomalies, mapping ambiguity, selection review and reproducible versioned reports. Actual fixture samples remain individually curated.

## Alternatives

Hand-authoring a parallel ATT&CK catalog would duplicate maintenance and drift. Ingesting only a small technique subset would lose cross-collection/context relationships and broader discovery. Depending on a live unpinned API would weaken reproducibility. Automatically mandating every upstream log hint would ignore product/role applicability and policy.

See [knowledge base](../10-attack-knowledge-base.md), [baseline method](../02-baseline-method.md) and [data model](../03-data-model.md).
