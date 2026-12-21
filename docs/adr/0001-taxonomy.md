# ADR 0001 — Three-level taxonomy and cross-cutting band

Status: proposed for Phase 1 approval.

## Context

Management needs grouped coverage reporting while architects and log owners require producing-system detail. Development and release workflows concern changes and deployments, while software supply-chain controls concern the integrity and provenance of dependencies and artifacts. Independent coverage reports make both areas visible. Supplier and external service relationships introduce related security risks that merit coverage within the supply-chain domain. AI model inference and agent-mediated tool actions introduce distinct observable decisions and security controls that benefit from independent coverage. Time quality, collection health and security tooling span domains.

## Decision

Use Domain → Layer → Log source for D1–D7 and L01–L14, with a separate X1–X3 cross-cutting band. Use D5 Software delivery for L10 Development & delivery pipeline and D6 Supply chain & third parties for L11 Dependencies & artifact integrity and L12 SaaS & third-party services. Retire X4 External and report its supplier-specific scope under L12. Use D7 AI & agentic systems for L13 AI models & inference and L14 Agent orchestration & tool access where applicable. Derive the domain from a layer and report cross-cutting categories independently. Allocate layer IDs in fixed two-digit form (L01–L99), preserving ascending lexical order for future layers. Use stable source IDs such as L04.03 and X2.01, with the complete layer or cross-cutting prefix. The taxonomy applies to arbitrary application stacks; applicability and evidence are established per application. Encode the authoritative assignments in model/ after approval.

## Consequences

Management roll-ups and technical ownership share a common taxonomy. D7 reports model/inference and agent/tool audit coverage independently of ordinary application, identity, platform and supplier sources. D5 reports source-control and pipeline coverage; D6 independently reports dependency, signing, provenance, integrity-verification and supplier-specific SaaS/third-party coverage, linking to related functional-layer evidence without duplicating source counts. The cross-cutting band avoids double counting the same assurance function across domains. Published IDs require deliberate governance and must not be recycled.

## Alternatives

A flat product catalog has weak coverage reporting. Grouping software delivery and supply chain in a single domain reduces the number of management categories but combines their distinct coverage responsibilities. Retaining a separate external cross-cutting category would duplicate supplier-specific scope in D6. Adding AI-specific telemetry only as a layer under D3 would simplify a primarily model-calling application; D7 supports independent model and agent coverage reporting across applications with distinct AI producers. Embedding cross-cutting sources within each domain duplicates shared responsibilities. Additional mandatory levels would increase classification overhead.

See [taxonomy](../01-taxonomy.md).
