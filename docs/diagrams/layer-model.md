# Layer model

Domains group layers for management reporting. Producers are assigned a source ID under the producing layer, while cross-cutting categories receive their own source IDs and their own reporting band.

```mermaid
flowchart LR
  subgraph D["Domains"]
    direction TB
    D1["D1 Identity"]
    D2["D2 Edge & network"]
    D3["D3 App & data"]
    D4["D4 Platform & infra"]
    D5["D5 Engineering"]
  end
  subgraph L["Layers"]
    direction TB
    L1["L1 Identity & access"]
    L2["L2 Edge & perimeter"]
    L3["L3 Network"]
    L4["L4 Application"]
    L5["L5 Middleware & runtime"]
    L6["L6 Data"]
    L7["L7 Platform & orchestration"]
    L8["L8 Compute & OS"]
    L9["L9 Cloud control plane"]
    L10["L10 DevSecOps & supply chain"]
  end
  subgraph X["Cross-cutting band · all layers"]
    direction TB
    X1["X1 Time"]
    X2["X2 Health"]
    X3["X3 Tooling"]
    X4["X4 External"]
  end
  D1 --> L1
  D2 --> L2
  D2 --> L3
  D3 --> L4
  D3 --> L5
  D3 --> L6
  D4 --> L7
  D4 --> L8
  D4 --> L9
  D5 --> L10
  L ~~~ X
  style X fill:#e9f3fa,stroke:#43749c
```

Source IDs are prefixed by their layer or cross-cutting category (e.g., L4.03, X2.01). The independent cross-cutting band spans all layers. The invisible Mermaid ordering edge keeps the band on the right. See [taxonomy](../01-taxonomy.md).
