# AccountOps architecture diagrams

## System and frontend communication

```mermaid
flowchart LR
  B[React console] -->|Same-origin JSON| A[Account API]
  A -->|HTML, assets and OpenAPI| B
  A -->|Account plus outbox transaction| D[(Account store)]
  D --> W[Outbox worker]
  W -->|Internal HTTP and shared key| S[Activity API]
  A -->|Activity reads| S
  S --> E[(Activity store)]
```

## REST request and response flow

```mermaid
sequenceDiagram
  Browser->>Account: POST /api/accounts with JSON
  Account->>Account: Validate fields and origin
  Account->>Database: Insert account and event in one transaction
  alt New email
    Database-->>Account: Commit succeeds
    Account-->>Browser: 201 with account
  else Duplicate email
    Database-->>Account: Unique constraint fails
    Account-->>Browser: 409 JSON error
  end
```

## Service interaction and retry

```mermaid
sequenceDiagram
  participant W as Outbox worker
  participant S as Activity API
  participant D as Activity database
  W->>S: POST /internal/events with UUID
  S->>D: Persist if UUID is absent
  D-->>S: Commit
  S-->>W: 201 or duplicate-safe 200
  W->>W: Remove acknowledged queue entry
  Note over W,S: Failed delivery leaves the event queued for a retry
```

## Database relationships

```mermaid
erDiagram
  ACCOUNTS {
    integer id PK
    string name
    string email UK
    string company
    string status
  }
  OUTBOX {
    uuid id PK
    string payload
    string queued_at
  }
  ACTIVITY_EVENTS {
    uuid id PK
    integer account_id
    string action
    string occurred_at
  }
  ACCOUNTS ||..o{ OUTBOX : "account ID inside JSON"
  OUTBOX ||..o| ACTIVITY_EVENTS : "logical event UUID"
  ACCOUNTS ||..o{ ACTIVITY_EVENTS : "logical account identifier"
```

Logical links between stores are correlation fields. The deployment uses no cross-database foreign key.

## Container and Kubernetes architecture

```mermaid
flowchart LR
  Operator[Browser :8080] --> Compose[Compose account container]
  Compose --> CA[(PostgreSQL accounts)]
  Compose --> Audit[Compose audit container]
  Audit --> AU[(PostgreSQL audit)]
  Operator2[kubectl port-forward] --> KS[Accounts Service]
  KS --> KAC[Accounts Deployment]
  KAC --> KP1[(Accounts PVC)]
  KAC --> KAS[Audit Service]
  KAS --> KAD[Audit Deployment]
  KAD --> KP2[(Audit PVC)]
  Config[ConfigMap and Secret] --> KAC
  Config --> KAD
```

## CI/CD pipeline

```mermaid
flowchart LR
  G[Git source] --> I[Install and lint]
  I --> T[Tests and coverage]
  T --> S[Security checks]
  S --> B[Build image]
  B --> C[Scan image]
  C --> D[Compose deploy]
  D --> V[HTTP and browser smoke]
  V --> R[Deployment verification]
```

## Metrics and logs

```mermaid
flowchart LR
  W[Controlled request workload] --> A[Account API]
  A --> M[/metrics exposition/]
  A --> L[JSON request logs]
  P[Prometheus] -->|Scrape| M
  P -->|PromQL results| G[Grafana dashboard]
```

The ASGI implementation executed the workload and metric exposition. Compose would provide the Prometheus and Grafana runtime.
