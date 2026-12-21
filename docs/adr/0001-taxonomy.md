# ADR 0001 — Three-level taxonomy and cross-cutting band

Status: proposed for Phase 1 approval.

## Context

Management needs grouped coverage reporting while architects and log owners require producing-system detail. Time quality, health, security tooling and external service signals span domains.

## Decision

Use Domain → Layer → Log source for D1–D5 and L01–L10, with a separate X1–X4 cross-cutting band. Derive the domain from a layer and report cross-cutting categories independently. Allocate layer IDs in fixed two-digit form (L01–L99), preserving ascending lexical order for future layers. Use stable source IDs such as L04.03 and X2.01, with the complete layer or cross-cutting prefix. The taxonomy applies to arbitrary application stacks; applicability and evidence are established per application. Encode the authoritative assignments in model/ after approval.

## Consequences

Management roll-ups and technical ownership share a common taxonomy. The cross-cutting band avoids double counting the same assurance function across domains. Published IDs require deliberate governance and must not be recycled.

## Alternatives

A flat product catalog has weak coverage reporting. Embedding cross-cutting sources within each domain duplicates shared responsibilities. Additional mandatory levels would increase classification overhead.

See [taxonomy](../01-taxonomy.md).
