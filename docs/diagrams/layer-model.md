# Layer model

![Layered security logging taxonomy with the domain and cross-cutting band](layer-model.svg)

Domains group layers for management reporting. Producers are assigned a source ID under the producing layer, while cross-cutting categories receive their own source IDs and their own reporting band.

```mermaid
flowchart LR
  subgraph D["Domains"]
    direction TB
    D1["D1 Identity"]
    D2["D2 Edge & network"]
    D3["D3 App & data"]
    D4["D4 Platform & infra"]
    D5["D5 Software delivery"]
    D6["D6 Supply chain & third parties"]
    D7["D7 AI & agentic systems"]
  end
  subgraph L["Layers"]
    direction TB
    L01["L01 Identity & access"]
    L02["L02 Edge & perimeter"]
    L03["L03 Network"]
    L04["L04 Application"]
    L05["L05 Middleware & runtime"]
    L06["L06 Data"]
    L07["L07 Platform & orchestration"]
    L08["L08 Compute & OS"]
    L09["L09 Cloud control plane"]
    L10["L10 Development & delivery pipeline"]
    L11["L11 Dependencies & artifact integrity"]
    L12["L12 SaaS & third-party services"]
    L13["L13 AI models & inference"]
    L14["L14 Agent orchestration & tool access"]
  end
  subgraph X["Cross-cutting band · all layers"]
    direction TB
    X1["X1 Time"]
    X2["X2 Health"]
    X3["X3 Tooling"]
  end
  D1 --> L01
  D2 --> L02
  D2 --> L03
  D3 --> L04
  D3 --> L05
  D3 --> L06
  D4 --> L07
  D4 --> L08
  D4 --> L09
  D5 --> L10
  D6 --> L11
  D6 --> L12
  D7 --> L13
  D7 --> L14
  L ~~~ X
  style X fill:#e9f3fa,stroke:#43749c
```

Source IDs are prefixed by their layer or cross-cutting category (e.g., L04.03, X2.01). The independent cross-cutting band spans all layers. The invisible Mermaid ordering edge keeps the band on the right. See [taxonomy](../01-taxonomy.md).
