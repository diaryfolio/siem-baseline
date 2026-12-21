# ADR 0006 — Provider scope and replaceable adapters

Status: proposed for Phase 1 approval.

## Context

The user reported finding OTRF Mordor / Security-Datasets outdated. The finding was supplied in the bootstrap brief and recorded on 2026-12-21; the date of the user's original investigation was unspecified. Independent recency of that excluded provider is UNVERIFIED.

## Decision

Keep OTRF Mordor / Security-Datasets out of scope. Initially target Splunk attack_data and Elastic integrations, subject to approved licensing and relevant baseline items. Design provider adapters behind a shared discovery, manifest normalisation, licensing, byte retrieval and revision interface.

## Consequences

The sync pipeline can add or remove a provider without changing neutral IDs, the baseline or scenario execution model. Provider-specific changes stay confined to adapters. Dataset providers are upstream fixture sources, distinct from application supplier relationships in the D6 reporting view. An excluded provider can be reconsidered through an explicit decision and review.

## Alternatives

A provider-specific monolithic sync increases the cost of changes. Including every available dataset would expand maintenance before the core gap-report model is proven.

See [datasets](../04-datasets-and-vendoring.md) and [open questions](../09-open-questions.md).
