# ADR 0005 — Curated, pinned upstream subsets

Status: proposed for Phase 1 approval; individual providers require legal/OSS review.

## Context

Upstream fixtures can support parsing and detection checks. Mutable paths and changed event content could break repeatable sequences; whole-repository copies create unnecessary cost and risk.

## Decision

Vendor a curated subset of approved upstream sources from Splunk attack_data and Elastic integrations into data/vendor/ as read-only verbatim files with a commit/hash/licence lockfile. Retain only files supporting Tier 1 or 2 catalog requirements, including approved D6 product streams where suitable upstream fixtures exist. Upstream fixture provider identity remains provenance metadata; application supplier relationships are modelled in apps/. Select small upstream fixtures where available and derive reviewed atomic samples in data/own/. Scenarios reference own-zone sample IDs only. Use a scheduled diff PR with human review of updates and no auto-merge.

## Consequences

Pinned local bytes provide stable, owned review inputs. We must maintain adapters, provenance, licence notices, data screening, sizes and freshness. Unsafe verbatim files are excluded. If legal/OSS disallows copying, use pinned reference-only metadata or explicitly authorised internal-use terms with attribution.

## Alternatives

Reference-only links reduce storage, but availability and control over sequence inputs depend on upstream. Vendoring entire datasets raises storage, licensing and review burdens.

See [datasets](../04-datasets-and-vendoring.md).
