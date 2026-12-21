# ADR 0005 — Supplementary fixture subsets

Status: proposed; provider-specific licence/safety review is required.

## Context

MITRE ATT&CK supplies detection input guidance. Sample payloads and replay validation may benefit from existing fixture providers.

## Decision

Use the approved compiled product requirements to choose a small Tier 1/2 subset from Splunk attack_data and Elastic integrations where appropriate. Keep approved vendor files verbatim with a fixture lock; extract owned atomic derivatives following safety/legal review. Map provider IDs to reviewed local source/event IDs. Scenarios reference owned samples only. Use scheduled human-reviewed fixture diff PRs with no auto-merge.

## Consequences

The complete ATT&CK KB has its own external cache and release lock. Supplemental sample imports remain curated and independent. Exclude unsafe or unlicensed candidates; reference-only or approved alternatives may be used where appropriate.

## Alternatives

Recreating complete attack sample corpora expands storage and data-handling risk; tracking mutable upstream bytes destabilises repeatability.

See [datasets](../04-datasets-and-vendoring.md).
