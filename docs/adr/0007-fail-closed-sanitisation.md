# ADR 0007 — Mandatory deterministic sanitisation

Status: proposed for Phase 1 approval.

## Context

Production audit records, supplier names, AI prompt/tool payloads and credential values can expose confidential or personal information. The full public ATT&CK KB can also contain public threat references that are unsuitable as actual synthetic fixtures.

## Decision

Keep original public KB bytes in a separate verified external cache. Use deterministic secret, entity/PII, network allowlist, organisational term, provenance and applicable safety checks for owned and scenario content. Require approved safe application evidence and redacted reports. Fail closed on violations and unprocessable gated content. Operate local checks, GitHub push protection, mandatory PR checks, protected main and scheduled rescans. AI-assisted review remains advisory.

## Consequences

KB integrity checks and sample sanitisation have different inputs. Public knowledge references never authorise copying sensitive logs. Security owns scanner coverage and narrow expiring exceptions.

## Alternatives

Manual-only or model-only review cannot reliably enforce mandatory reproducible controls. Fail-open processing may expose data.

See [sanitisation](../05-sanitisation.md).
