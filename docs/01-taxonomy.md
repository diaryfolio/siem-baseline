# Taxonomy

The authoritative taxonomy has three levels, Domain → Layer → Log source, and an independent band of cross-cutting categories. Phase 2 will encode it in model/domains.yaml, model/layers.yaml, model/crosscutting.yaml and model/tiers.yaml.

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
| D5 Engineering | L10 DevSecOps & supply chain | Source control, CI/CD, IaC, scanners |

## Cross-cutting band

| ID | Category | Scope |
| --- | --- | --- |
| X1 | Time | NTP synchronisation, clock drift, timestamp quality and consistency |
| X2 | Health | Silent sources, ingestion lag, parse failures and SIEM transport pipeline health |
| X3 | Tooling | EDR, vulnerability scans, CSPM |
| X4 | External | SaaS, third parties, vendors |

Report these separately from domains because they affect multiple layers concurrently. For X2, the telemetry about a Kafka/Event Hubs instance used to transport SIEM data concerns collection health when that telemetry measures the SIEM pipeline itself. The general-purpose broker audit remains L05. Apply the distinct producer/stream rule to avoid duplication.

See the [layer diagram](diagrams/layer-model.md).

## Stable source identifiers

Layer IDs use an uppercase L followed by exactly two decimal digits, from L01 to L99. The current layers are L01 through L10, and a future layer is allocated the next ID, such as L11. This preserves ascending order in ordinary text sorting. Domain and cross-cutting IDs retain the D1–D5 and X1–X4 forms.

A log-source ID uses its full layer or cross-cutting prefix, a dot and a positive sequence number padded to at least two digits, for example L04.03 or X2.01. Allocate IDs centrally in the catalog, unique across all products. A layer ID determines the domain through the model. Cross-cutting IDs determine their independent category. Never encode vendor, SIEM or tier in the ID, and preserve a retired ID against reuse. Logically identical sources across application instances share their catalog ID. Product variants with different required streams have distinct IDs.

## Classification and paired sources

1. Classify by the producing source and the particular log stream. One source maps to exactly one layer or one cross-cutting category, even when its product spans several layers.
2. Managed services have a data-plane/broker source plus a cloud management/audit source in L09. Link the two catalog IDs in catalog/paired-sources.yaml; control-plane sources may serve several pairs. The app inventory must assess the applicable pair members individually.
3. A broker used as a durable data store remains L05. Promote the tier of sensitive or detection-critical events through a documented requirement driver.
4. For self-hosted brokers on Kubernetes, the broker's own logs are L05, orchestration audit and pod lifecycle are L07, and node/OS/container runtime telemetry is L08.
5. Transport and storage location do not determine classification. A CloudWatch destination carrying a Node.js audit record leaves that producer in L04. A cloud API audit event belongs in L09.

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

The decision is recorded in [ADR 0001](adr/0001-taxonomy.md) and [ADR 0002](adr/0002-classification-and-paired-sources.md). Tier rules are defined in [baseline method](02-baseline-method.md).
