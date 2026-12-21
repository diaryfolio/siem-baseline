# ADR 0008 — Consistent pseudonymisation

Status: proposed for Phase 1 approval.

## Context

Parsing, correlation and scenario assertions depend on shared actor, host, session, supplier, tool and run identifiers. Removing all identifiers damages those relationships.

## Decision

Replace sensitive values with deterministic, typed, collision-safe synthetic substitutes within approved scope. Preserve required field types, correlations and relative timing. Retain keys, original captures and mapping tables only in approved external storage. Store non-sensitive transform versions and dates with owned provenance.

## Consequences

Samples can be correlated without exposing original identities. Security reviews correlation scope, access and retention. Sanitisation and parser checks remain required.

## Alternatives

Blanking or unrelated random replacements damage event correlation. Unkeyed hashing of predictable inputs exposes identifiers to guessing.

See [sanitisation](../05-sanitisation.md).
