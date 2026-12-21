# ADR 0008 — Consistent pseudonymisation

Status: proposed for Phase 1 approval.

## Context

Investigation and detection scenarios rely on correlation between events containing shared identifiers, outcomes and timestamps, including shared supplier or integration identifiers across functional and supplier-specific streams. Removing every such field would damage parsing and sequence meaning.

## Decision

Replace sensitive values with deterministic, typed synthetic substitutes within an approved correlation scope using protected key material or a controlled mapping. Check collision handling, field types and preserved relative timing. Keep source captures, keys and pseudonymisation mapping tables outside the repository in approved storage.

## Consequences

Reviewed sequences retain meaningful relationships and parser shape. Correlation scope, mapping access and retention require security approval. Subsequent scans must still catch leaked or incorrectly transformed fields.

## Alternatives

Blanking removes a large amount of useful context. Random per-record values break correlation. Unkeyed hashes of predictable inputs can be guessed.

See [sanitisation](../05-sanitisation.md).
