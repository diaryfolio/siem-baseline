# ADR 0009 — Network identifier allowlist

Status: proposed for Phase 1 approval.

## Context

Logs include network addresses, internal hostnames and URLs. A list of known internal identifiers cannot enumerate every address, environment or encoding that may appear in a new fixture.

## Decision

Allow only documentation IPv4 ranges 192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24, reserved domains (e.g., example.com) and explicitly approved synthetic ranges/hostnames. Canonicalise and validate identifiers contextually; fail closed on unknown network identifiers in sample/scenario content. Security owns the allowlist.

## Consequences

This reduces accidental infrastructure exposure and creates well-defined fixture generation rules. IPv6, special-purpose addresses and synthetic single-label hostnames need explicit approved policy where required. Public reference URLs are validated in their provenance/documentation context. Apply the synthetic hostname and network-value allowlist to SaaS tenant and external service endpoint identifiers in sample or scenario content.

## Alternatives

A denylist of company systems or public networks depends on exhaustive knowledge and misses unfamiliar identifiers. Permitting every private address can expose real topology.

See [sanitisation](../05-sanitisation.md).
