# Taxonomy

The authoritative local taxonomy has three levels, Domain → Layer → Log source, and an independent band of cross-cutting categories. Phase 2 will encode it in model/domains.yaml, model/layers.yaml, model/crosscutting.yaml and model/tiers.yaml. MITRE ATT&CK® Enterprise, Mobile and ICS collections and Data Components are upstream knowledge categories; they are distinct from these management domains. Map reviewed upstream log references to local producing streams without redefining ATT&CK objects.

## Domains and layers

![Security logging taxonomy showing domains on the left, numbered layers in the centre, and cross-cutting controls on the right](diagrams/layer-model.svg)

| Domain | Layer | Scope and typical producers |
| --- | --- | --- |
| D1 Identity | L01 Identity & access | Identity providers (IdP), MFA, PAM, secrets |
| D2 Edge & network (Perimeter & network) | L02 Edge & perimeter | DNS, CDN, WAF, API gateway |
| D2 Edge & network | L03 Network | Firewall, load balancer, flow logs, IDS |
| D3 App & data (Application & data) | L04 Application | Web services, APIs, business audit events |
| D3 App & data | L05 Middleware & runtime | App servers, message brokers (Kafka, Event Hubs, SQS), cache |
| D3 App & data | L06 Data | Databases, object storage, DLP |
| D4 Platform & infra (Platform & infrastructure) | L07 Platform & orchestration | Kubernetes control plane and audit, registry, service mesh |
| D4 Platform & infra | L08 Compute & OS | Hosts, nodes, container runtime |
| D4 Platform & infra | L09 Cloud control plane | CloudTrail, Config, IAM, GuardDuty and equivalents |
| D5 Software delivery | L10 Development & delivery pipeline | Source control, CI/CD, IaC workflows, release and deployment approvals |
| D6 Supply chain & third parties | L11 Dependencies & artifact integrity | Dependency and package provenance, SBOM and attestation events, artifact signing and integrity verification |
| D6 Supply chain & third parties | L12 SaaS & third-party services | Supplier-specific access and integration audit, vendor support activity, provider security notifications and third-party trust decisions |
| D7 AI & agentic systems | L13 AI models & inference | Model gateways and serving endpoints, inference security audit, model policy decisions and security-relevant usage/quota outcomes |
| D7 AI & agentic systems | L14 Agent orchestration & tool access | Agent runtimes, tool gateways, MCP hosts/clients/servers, delegated actions, resource access, approvals and tool-policy decisions |

## Cross-cutting band

| ID | Category | Scope |
| --- | --- | --- |
| X1 | Time | NTP synchronisation, clock drift, timestamp quality and consistency |
| X2 | Health | Silent sources, ingestion lag, parse failures and SIEM transport pipeline health |
| X3 | Tooling | EDR, vulnerability scans, CSPM |

Report these separately from domains because they affect multiple layers concurrently. For X2, the telemetry about a Kafka/Event Hubs instance used to transport SIEM data concerns collection health when that telemetry measures the SIEM pipeline itself. The general-purpose broker audit remains L05. Apply the distinct producer/stream rule to avoid duplication.

See the [layer diagram](diagrams/layer-model.md).

## Stable source identifiers

Layer IDs use an uppercase L followed by exactly two decimal digits, from L01 to L99. The current layers are L01 through L14, and a future layer is allocated the next ID, such as L15. This preserves ascending order in ordinary text sorting. Current domain IDs are D1–D7, and active cross-cutting IDs are X1–X3. The former X4 External category is retired following the move of supplier-specific telemetry into D6/L12; reserve its identifier against reuse.

A log-source ID uses its full layer or cross-cutting prefix, a dot and a positive sequence number padded to at least two digits, for example L04.03 or X2.01. Allocate IDs centrally in the local source registry, unique across all products. The same source can participate in multiple ATT&CK analytic relationships; those links derive from reviewed mappings and the pinned knowledge graph rather than the source ID. A layer ID determines the domain through the model. Cross-cutting IDs determine their independent category. Never encode vendor, SIEM or tier in the ID, and preserve a retired ID against reuse. Logically identical sources across application instances share their catalog ID. Product variants with different required streams have distinct IDs.

## Classification and paired sources

1. Classify by the producing source and the particular log stream. One source maps to exactly one layer or one cross-cutting category, even when its product spans several layers. An ATT&CK Data Component may map to different producers in several layers; resolve the exact upstream log reference and product scope to the appropriate local source.
2. For a cloud-managed service with a separate cloud control plane, assess the data-plane/broker source plus its L09 cloud management/audit source. Link the two catalog IDs in catalog/paired-sources.yaml; control-plane sources may serve several pairs. The app inventory assesses the applicable pair members individually. For SaaS, assess the available service-management and supplier-specific audit streams according to their actual producers and retain their functional or L12 classifications. Record a gap if an expected management source is unavailable or unverified.
3. A broker used as a durable data store remains L05. Promote the tier of sensitive or detection-critical events through a documented requirement driver.
4. For self-hosted brokers on Kubernetes, the broker's own logs are L05, orchestration audit and pod lifecycle are L07, and node/OS/container runtime telemetry is L08.
5. Transport and storage location do not determine classification. A CloudWatch destination carrying a Node.js audit record leaves that producer in L04. A cloud API audit event belongs in L09.

## Software delivery, supply chain and third parties

D5 Software delivery gives management visibility into who changed, built, approved and deployed software. D6 Supply chain & third parties gives management visibility into the integrity of the components and artifacts an application consumes or releases, and into risks introduced by SaaS providers, external suppliers and integrations.

| Domain and layer | Primary question | Candidate security events |
| --- | --- | --- |
| D5 Software delivery / L10 Development & delivery pipeline | Who changed, built, approved and deployed what? | Source-control permission or protected-branch changes, pipeline execution and configuration changes, IaC workflow activity, release approvals and deployment outcomes |
| D6 Supply chain & third parties / L11 Dependencies & artifact integrity | Can we establish the trust and origin of the dependencies and artifacts? | Dependency resolution or integrity failures, artifact signing and signature verification, creation and validation of software bill of materials (SBOM) or provenance attestations, dependency or artifact trust-policy decisions |
| D6 Supply chain & third parties / L12 SaaS & third-party services | What third-party access, service integration and supplier security activity can we observe? | Vendor support access, changes to external integrations or trust relationships, provider-specific security notifications and supplier assurance audit events |

A software bill of materials inventories software components. Attestations and SBOM documents may be evidence linked from the application assessment; register the audit events generated by their creation, signing or verification as log sources where available.

### Distinguish the producing streams

The same build workflow can use several services that produce different security telemetry. Classify each distinct source independently.

| Producing stream | Classification | Reason |
| --- | --- | --- |
| Source control or CI/CD run audit, including invocation and outcome of a security check | L10 (D5) | Describes development and delivery activity |
| Dependency-resolution, signing or attestation verification audit and artifact trust-policy decisions | L11 (D6) | Describes software component and artifact provenance or integrity |
| Registry platform access, administrative changes and lifecycle audit | L07 (D4) | Describes operation of the registry platform |
| Dependency vulnerability or other security scanner findings | X3 | Describes security-tool findings across the application |
| Vendor support audit, external integration trust events or other supplier-specific security activity | L12 (D6) | Describes a third-party relationship or supplier-specific control |

When one product emits both registry audit and artifact-verification logs, classify the distinct streams separately. When only one combined log stream is available, retain its single source ID and document which relevant events are covered and which remain unverified. Determine applicable streams and actual event coverage during catalog authoring.

```mermaid
flowchart TB
  Release["One software delivery workflow"] --> Pipeline["Source control and pipeline audit"]
  Release --> Trust["Dependency, signing and provenance audit"]
  Release --> Registry["Registry platform audit"]
  Release --> Scanner["Security scanner findings"]
  Pipeline --> Delivery["D5 / L10 • Software delivery"]
  Trust --> Supply["D6 / L11 • Dependency and artifact integrity"]
  Registry --> Platform["D4 / L07 • Platform and orchestration"]
  Scanner --> Tooling["X3 • Tooling"]
  Delivery --> Report["Independent source coverage rows"]
  Supply --> Report
  Platform --> Report
  Tooling --> Report
```

### Classifying SaaS and third-party vendors

Record every relevant external service, supplier or SaaS dependency in the application's inventory, including its supplier relationship and applicable log sources. D6 owns the supplier-specific coverage assessment, and source-level classifications continue to follow the function of the producing stream.

| Example third-party service or stream | Source classification |
| --- | --- |
| SaaS identity provider authentication and privilege audit | L01 Identity & access |
| SaaS business application activity audit | L04 Application |
| Hosted source-control or CI/CD workflow audit | L10 Development & delivery pipeline |
| Hosted package integrity or signature verification service | L11 Dependencies & artifact integrity |
| Provider-specific vendor support sessions, supplier integration trust decisions or security notifications | L12 SaaS & third-party services |

Map any distinct L12 streams alongside the service's applicable functional-layer sources. The D6 reporting view lists third-party dependencies, their responsible owner, and links to the relevant source coverage rows. Each applicable source assessment for a component and collection target contributes to its producing domain exactly once. If supplier-specific logs are unavailable, record the limitation or discovery gap; if the relationship itself is unresolved, retain that discovery finding as well.

```mermaid
flowchart TB
  SaaS["Third-party service / SaaS dependency"] --> Function["Ordinary functional audit streams"]
  SaaS --> Supplier["Distinct supplier-specific security stream"]
  Function --> L["Functional layer • e.g. L01 or L04"]
  Supplier --> L12["D6 / L12 • SaaS and third-party services"]
  SaaS --> Inventory["Application mapping • supplier relationship"]
  Inventory --> Review["D6 supplier coverage view"]
  L -. "Linked functional coverage" .-> Review
  L12 --> Review
```

## AI models, agents and MCP

D7 AI & agentic systems gives management an independent coverage view for AI-specific security decisions and delegated actions. Apply it when the application uses such producers. Conventional application auditing continues to resolve to the existing functional layers. AI-enabled products may emit distinct model, agent, infrastructure, identity and supplier audit streams.

| Layer | Primary question | Candidate security events and fields |
| --- | --- | --- |
| L13 AI models & inference | Who accessed which model, what security policy was evaluated, and what was the outcome? | Model invocation allowed/denied, model or endpoint selection, model-policy/guardrail changes and outcomes, prompt-risk or output-policy alerts, unusual usage and quota decisions. Capture safe request/actor correlation, model ID, outcome, policy result, and numeric input/output token counts where relevant and available. |
| L14 Agent orchestration & tool access | Which agent invoked which tool or resource, under whose authority, and with what effect? | Agent run lifecycle, tool discovery and invocation, MCP resource/prompt retrieval, delegated-action authorization, approval or denial, tool permission/configuration changes and execution outcome. Capture safe agent/run/actor IDs, MCP server/tool identifiers, action class, policy/approval outcome, destination category and correlation IDs. |

These are proposed observables. Verify actual vendor, model gateway, AI runtime, MCP host/server and protocol instrumentation capabilities before authoring product baselines.

### Token terminology and producer boundaries

Credential tokens and API keys grant access. Numeric model token counts measure inference usage. Treat credential values as secrets; collect relevant issuance, rotation, revocation and validation outcomes from their identity or secrets producer, never the actual credential values. Model usage counts and limit decisions from the inference producer belong in L13 when required by a security driver (for example, investigating unexpected use or quota abuse).

MCP defines tool, resource and prompt interactions and an authorization mechanism for supported transports. Collect available protocol/action metadata, tool-policy and approval decisions in L14; identity-token validation events from a distinct authorization producer retain L01. Discover the relevant tool and resource activity by the actual implementation without assuming all protocol implementations expose the same audit logs.

Primary-source protocol terminology was checked on 2026-12-21 against the [MCP 2026-07-28 server overview](https://modelcontextprotocol.io/specification/2026-07-28/server/index), [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) and [authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). As an example of separate model usage metrics, the [OpenAI API reference](https://developers.openai.com/api/reference/python/resources/responses/methods/create) describes numeric input and output token usage. Product-specific log and field availability remains to be verified during catalog authoring.

| Producing stream or relationship | Classification |
| --- | --- |
| AI API key/credential issuance, rotation, revocation or MCP OAuth token validation by an identity or secrets system | L01 Identity & access |
| Generic API gateway access, WAF decisions or transport-level request limits | L02 Edge & perimeter |
| Application business audit or database/vector-store query/access audit | L04 Application or L06 Data, respectively |
| Cloud AI resource-management API audit or underlying orchestration/runtime audit | L09 Cloud control plane or L07/L08, by producer |
| Model artifact signing, verification or provenance audit | L11 Dependencies & artifact integrity |
| External AI provider relationship and supplier-specific security notification or support-access stream | D6 supplier view; L12 for the distinct supplier-specific stream |
| Model inference and model-specific policy or security-related usage audit | L13 AI models & inference |
| Agent action, MCP tool invocation/resource access and tool authorization or approval outcome | L14 Agent orchestration & tool access |
| Generic ingestion lag, parse errors or security scanner findings | X2 Health or X3 Tooling, by producer |

```mermaid
flowchart TB
  Actor["User / service / agent identity"] --> Model["AI model or inference gateway"]
  Model --> Agent["Agent runtime or tool gateway"]
  Agent --> MCP["MCP server / tool interface"]
  MCP --> Data["Application / data service"]
  Actor -. "Credential lifecycle audit • L01" .-> Coverage["Application coverage report"]
  Model -. "Inference and usage audit • L13" .-> Coverage
  Agent -. "Tool decisions and approvals • L14" .-> Coverage
  MCP -. "MCP action audit • L14" .-> Coverage
  Data -. "Application or data audit • L04/L06" .-> Coverage
  Supplier["External AI supplier relationship"] -. "D6 links to existing coverage" .-> Coverage
```

Store the supplier relationship in application mappings for hosted AI providers. Link the functional AI and other source assessments to D6's supplier view while counting each assessment in its producing domain only once. Keep raw production prompts, completions, retrieved documents, embeddings, credentials, agent memory and tool arguments/results outside the repository. Use approved synthetic or sanitised event metadata and safe correlation identifiers, as specified in [sanitisation](05-sanitisation.md).

## Kafka, Event Hubs and SQS worked example

The managed service pair below shows how independently assessed L05 and L09 sources link to the same service. The self-hosted example distinguishes broker, orchestration and node producers.

```mermaid
flowchart TB
  subgraph Managed["Managed broker or queue"]
    direction LR
    Broker["L05 • Broker / data-plane audit"] <-->|"paired-sources link"| Control["L09 • Cloud management audit"]
  end
  subgraph SelfHosted["Self-hosted broker on Kubernetes"]
    direction LR
    Self["L05 • Broker audit"]
    K8s["L07 • Pod and orchestration events"]
    Host["L08 • Node and runtime events"]
  end
  Broker --> Gap["Independent baseline and evidence rows"]
  Control --> Gap
  Self --> Gap
  K8s --> Gap
  Host --> Gap
```

The rows below describe design-level source categories. Product-specific availability, switches, permissions and event names will be verified during catalog authoring.

| Deployment | Data plane | Management plane and supporting sources |
| --- | --- | --- |
| Self-hosted Kafka | L05 authentication, authorisation, topic and broker events | L07 Kubernetes audit/pod events and L08 node/runtime events when deployed on Kubernetes |
| Managed Kafka (AWS MSK) | L05 broker and topic access/activity | L09 CloudTrail management operations for MSK, paired to the L05 source |
| Azure Event Hubs | L05 producer/consumer access, broker activity | L09 Azure Activity Log for management operations, paired to L05 |
| AWS SQS | L05 message/queue data-plane activity | L09 CloudTrail management activity for SQS, paired to L05 |

For managed logging delivered through a shared cloud service, distinguish the data-plane and management event classes by the activity that generated them. Investigate available event coverage before declaring either class complete. If a service supports an application’s sensitive data path and requires stronger security monitoring, document the increased tier. When it also supports the SIEM pipeline, report collection lag/failures separately under X2.

## Map upstream knowledge to taxonomy

```mermaid
flowchart LR
  DC["ATT&CK Data Component"] --> Ref["Exact name/channel reference"]
  Ref --> Map["Reviewed product/role mapping"]
  Map --> Source["Stable local source ID"]
  Source --> Layer["One producing layer or cross-cutting category"]
  Source --> Event["Reviewed native event selector"]
  Layer --> Domain["Local management domain"]
```

The local layer describes the actual producer. For example, MITRE may reference a logon Data Component across Windows, Linux and SaaS sources; map each concrete stream independently. Store upstream source/channel labels as provenance in mappings/attack/, while operational SIEM bindings remain separate. Unmatched or ambiguous input references are discovery findings. Local supplemental events and ATT&CK-derived requirements use the same taxonomy.

The decision is recorded in [ADR 0001](adr/0001-taxonomy.md), [ADR 0002](adr/0002-classification-and-paired-sources.md) and [ADR 0012](adr/0012-attack-first-knowledge-base.md). Tier rules are defined in [baseline method](02-baseline-method.md).
