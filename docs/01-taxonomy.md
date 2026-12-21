# Reporting taxonomy

![Local domains, producing layers and cross-cutting categories](diagrams/layer-model.svg)

The taxonomy classifies the real telemetry producer for management reporting. The ATT&CK collections (Enterprise, Mobile and ICS) describe upstream knowledge independently of these classifications.

| Domain | Layer | Typical producers |
| --- | --- | --- |
| D1 Identity | L01 Identity & access | IdP, MFA, PAM, secrets |
| D2 Edge & network | L02 Edge & perimeter | DNS, CDN, WAF, API gateway |
| D2 Edge & network | L03 Network | Firewall, load balancer, flow logs, IDS |
| D3 App & data | L04 Application | Web, API, business audit |
| D3 App & data | L05 Middleware & runtime | App server, broker, cache |
| D3 App & data | L06 Data | Database, object store, DLP |
| D4 Platform & infra | L07 Platform & orchestration | Kubernetes control plane, registry platform, mesh |
| D4 Platform & infra | L08 Compute & OS | Hosts, nodes, container runtime |
| D4 Platform & infra | L09 Cloud control plane | CloudTrail, Config, IAM, GuardDuty and equivalents |
| D5 Software delivery | L10 Development & delivery pipeline | SCM, CI/CD, IaC workflows and release approvals |
| D6 Supply chain & third parties | L11 Dependencies & artifact integrity | Package provenance, SBOM, signing, artifact verification |
| D6 Supply chain & third parties | L12 SaaS & third-party services | Supplier integration trust, external support audit, supplier-specific security notifications |
| D7 AI & agentic systems | L13 AI models & inference | Model serving, policy, inference audit and security-relevant usage |
| D7 AI & agentic systems | L14 Agent orchestration & tool access | Agent runtimes, MCP hosts/clients/servers, delegated actions and tool approvals |

| ID | Cross-cutting category | Scope |
| --- | --- | --- |
| X1 | Time | Clock synchronisation, timestamp quality |
| X2 | Health | Source silence, ingestion lag, parse failures, SIEM pipeline health |
| X3 | Tooling | EDR, vulnerability scanner, CSPM |

Layer IDs are fixed at two digits (L01–L99). Add future layers in order. X4 is retired and reserved. The table becomes one taxonomy section in the shared policy. Derive domain membership from layer. Classify each source once by its producing stream. ATT&CK references, actual product/stream and native selectors identify collection requirements without a centrally numbered source or event registry.

## Classification rules

```mermaid
flowchart LR
  Ref["ATT&CK source and channel"] --> Scope["Product and deployed role"]
  Scope --> Stream["Actual native stream"]
  Stream --> Layer["One L01–L14 or X1–X3"]
  Layer --> Report["Domain or cross-cutting summary"]
```

- Distinguish the producer from the destination. A Node.js audit log delivered through CloudWatch belongs to L04.
- Managed brokers and queues may need both L05 data-plane and L09 cloud management audit. Link them through the application inventory, assessing each actual stream once. Record unavailable or unknown management telemetry as a gap. For self-hosted Kafka on Kubernetes, broker, orchestration and node audit are L05, L07 and L08 respectively. Storing sensitive data in a broker raises its priority. X2 covers the SIEM transport pipeline itself.
- Delivery pipeline activity belongs to L10, artifact trust decisions to L11, registry platform administration to L07 and security scanner findings to X3.
- Mark SaaS and third-party dependencies in application inventory. Functional streams retain their producing layer (for example SaaS identity audit L01). Distinct supplier-specific streams use L12. D6 links to existing functional assessments without duplicating counts.

```mermaid
flowchart LR
  Service["SaaS dependency"] --> Function["Functional audit stream"]
  Service --> Vendor["Supplier-specific audit"]
  Function --> L["Producing layer"]
  Vendor --> L12["L12"]
  Service --> D6["D6 supplier view"]
  L -.-> D6
  L12 --> D6
```

## AI models, agents and MCP

Apply D7 when the application uses an AI or agentic producer. L13 covers model invocation outcomes, policy and guardrail decisions, model changes and security-relevant usage/quota events. L14 covers agent actions, tool calls, MCP resource access, delegated identity and approval or authorisation outcomes. Actual product support must be verified.

```mermaid
flowchart LR
  Identity["Identity and credential audit · L01"] --> Model["Inference and model policy · L13"]
  Model --> Agent["Agent / MCP tool audit · L14"]
  Agent --> Data["Application or data audit · L04/L06"]
  Supplier["Hosted provider · D6/L12"] -.-> Model
  Supplier -.-> Agent
```

Model input/output token counts are numeric usage metrics. API keys and MCP bearer or OAuth tokens are credentials. Credential issuance/rotation/revocation by the identity producer belongs to L01. Model usage audit and delegated tool authorisation belong to L13/L14. Hosted AI providers also appear in D6. Preserve only safe summary metadata under [security rules](../SECURITY.md).

Verified terminology references from 2026-12-21: [MCP tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), [MCP authorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), [model usage metrics](https://developers.openai.com/api/reference/python/resources/responses/methods/create).
