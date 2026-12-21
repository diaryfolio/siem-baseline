# ADR 0003 — Three security logging tiers

Status: proposed for Phase 1 approval.

## Context

Collection costs and delivery priorities differ across detection, investigation and retention requirements. Priority must be consistent across products and independent of taxonomy.

## Decision

Use Tier 1 for detection-critical, Tier 2 for investigation and Tier 3 for compliance/retention. Every baseline row includes one tier, minimum events, owner and documented driver (an ATT&CK Data Component, technique or Detection Strategy, PCI-DSS, CIS or internal policy). Choose the highest required tier when drivers overlap. Determine priority using the security event and documented driver across all layers, including delivery, artifact integrity and third-party services. ATT&CK relationships are optional reviewed metadata in the events registry; baseline rows link to those events and may use an ATT&CK reference as a requirement driver.

## Consequences

Gap reports can prioritise detection-critical findings and retain compliance visibility. Product and security owners must verify applicability, event capabilities and acceptance criteria. Specific retention and response targets require policy approval.

## Alternatives

A binary mandatory/optional model hides differences in priority. A numeric risk score without consistent policy drivers is harder to audit.

See [baseline method](../02-baseline-method.md).
