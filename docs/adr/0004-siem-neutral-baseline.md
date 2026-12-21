# ADR 0004 — Neutral compiled baseline and SIEM bindings

Status: proposed for Phase 1 approval.

## Context

ATT&CK source labels and channel hints may refer to particular products or tooling conventions. Splunk is the first target and other SIEMs may be added. Local requirements should survive platform changes.

## Decision

Preserve exact upstream tuples in mappings/attack/. Local catalog sources and native event selectors are SIEM-neutral. Compile the baseline from the complete pinned KB, reviewed mappings, profiles, supplements and application applicability. Keep operational sourcetypes, indexes, parsers and queries in siem/<platform>/ bindings. Application-specific evidence and target identity feed the gap report.

## Consequences

Many-to-many analytic/input relationships resolve to deduplicated native event requirements, portable between SIEMs. The generated baseline retains all drivers. D6 and ATT&CK views reference assessment rows rather than creating extra source/event counts.

## Alternatives

A hand-authored SIEM-specific or ATT&CK duplicate catalog multiplies maintenance and weakens portability. A parser mapping alone cannot prove collection.

See [data model](../03-data-model.md).
