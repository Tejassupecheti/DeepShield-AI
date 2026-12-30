# Planned LangGraph contract

No agents are active. Public assistance accepts only locale and safety choices without a case or grant. Private nodes require a scoped context (opaque case UUID, purpose enum, grant version integer, locale string) plus the typed payload below. Return a validated payload or a failure enum (denied, invalid, timeout, unavailable, needs_review). Record node, policy version, outcome and restricted audit reference. Retry transient reads once, then route to safe help. No retry of external writes.

```mermaid
flowchart TD
  S[Supervisor] --> P[Privacy gate]
  P --> R[Risk assessment]
  R --> H[Victim support]
  P --> I[Identity verification]
  I --> D[Optional detection]
  D --> F[Forensics]
  I --> E[Evidence preservation]
  I --> M[Case monitoring]
  R --> L[Legal guidance]
  L --> T[Takedown draft]
  T --> V[Response verification]
  F --> V
  E --> V
  M --> V
  H --> V
  V --> U[Human review]
```

| Node and task | Input → output | Sole allowed tool scope |
|---|---|---|
| Supervisor routes intent | intent enum → node enum | graph router |
| Privacy Protection minimizes | field list → allowed field list | consent reader |
| Risk Assessment triages | threat flags → urgency enum | safety rules |
| Victim Support explains | urgency enum → localized text | reviewed templates |
| Identity Verification checks owner | session reference → verified bool | session verifier |
| Deepfake Detection assesses | job UUID → assessment record | inference reader |
| Digital Forensic summarizes | observation list → finding list | metadata reader |
| Evidence Preservation requests seal | approved object UUID → receipt UUID | guarded vault service |
| Legal Guidance retrieves | jurisdiction code → cited passages | official index |
| Content Takedown drafts | platform enum and facts → draft text | policy templates |
| Case Monitoring summarizes | report UUID → status enum | owner event reader |
| Response Verification checks | draft and sources → verdict enum | citation and disclosure rules |

Public support bypasses identity and runs without optional branches. Verification handles each available branch independently. A provider-neutral text interface takes redacted prompts and returns schema-validated suggestions. Gemini is a candidate only. Deterministic controls enforce grants and human approval outside the graph.
