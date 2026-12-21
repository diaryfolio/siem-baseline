# ADR 0006 — Replaceable fixture providers

Status: proposed for Phase 1 approval.

## Context

The user reported finding OTRF Mordor / Security-Datasets outdated, recorded on 2026-12-21. The original assessment date and independent current recency are UNVERIFIED.

## Decision

Keep OTRF out of initial scope. Evaluate Splunk attack_data and Elastic integrations for supplemental approved fixtures. Use a small shared discovery, metadata, licensing, byte-retrieval and revision contract for adapter implementations. Keep the canonical MITRE ATT&CK release acquisition separate.

## Consequences

Fixture providers can be added or removed without altering KB identity, native source IDs, profile selections or scenario semantics. Source-specific issues stay within adapters. Revisit exclusions only through a reviewed decision.

## Alternatives

A monolithic provider implementation complicates source evolution. Importing every dataset increases maintenance before coverage reporting is proven.

See [datasets](../04-datasets-and-vendoring.md).
