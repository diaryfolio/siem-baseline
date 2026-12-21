# ADR 0009 — Network identifier allowlist

Status: proposed for Phase 1 approval.

## Context

Logs include infrastructure addresses, SaaS endpoints, AI/MCP URLs and hostnames. Known private/organisational deny lists cannot enumerate every real identifier.

## Decision

Allow documentation IPv4 ranges 192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24, reserved domains and explicitly approved synthetic ranges/hostnames in sample/scenario content. Canonicalise identifiers and fail closed on unknown values. Treat public source links and upstream KB metadata according to their provenance context rather than copying them into sample payloads.

## Consequences

Known synthetic network constraints reduce accidental infrastructure and supplier topology leakage. Other ranges, IPv6 use and synthetic hostname rules require security approval.

## Alternatives

Deny-only rules depend on exhaustive knowledge of real addresses and encodings.

See [sanitisation](../05-sanitisation.md).
