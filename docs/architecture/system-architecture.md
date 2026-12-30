# System boundaries

Only the local process and its [two status routes](../api/status.md) exist. The proposed product separates assistance from optional inference.

```mermaid
flowchart LR
  CLI --> Live[FastAPI status routes]
  subgraph Planned
    UI[React and Tailwind] --> API[Authenticated FastAPI boundary]
    UI --> Help[Public safety resources]
    API --> Policy[Consent and ownership checks]
    Policy --> CaseDB[(PostgreSQL)]
    Policy --> Graph[LangGraph]
    Policy --> Vault[Private object vault]
    Vault --> Worker[Isolated analysis]
    Worker --> Graph
    Graph --> Review[User review]
  end
```

The API derives the principal from a verified session. Case operations take opaque IDs and a purpose, returning scoped views. Jobs receive short-lived object capabilities. Agents consume redacted observations and cannot query storage directly. Only the owner sees the assembled draft. No automatic reporting endpoint is planned.
