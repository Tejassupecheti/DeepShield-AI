# Data lifecycle

Today a bodyless request yields static JSON and a status-only application event. Future flow follows.

```mermaid
flowchart TD
  User --> Help[Anonymous help]
  User --> Consent[Purpose-specific consent]
  Consent --> Q[Quarantine]
  Q --> Check{Safe and authorized}
  Check -->|No| Drop[Delete temporary data]
  Check -->|Yes| Work[Ephemeral analysis]
  Work --> Drop
  Work --> Summary[Minimized assessment]
  Check -->|Separate preservation grant| Vault[Encrypted original]
  Vault --> Receipt[Restricted custody record]
  Summary --> Draft[Private draft]
  Draft --> Review[Human review]
  Review -->|Approved export| User
  Vault --> Expiry[Expiry or deletion workflow]
```

Never route originals to text providers, general logs or training. Resolve case references inside the service boundary. Recheck grants at job execution and export. Failed validation cancels downstream work. Expire derivatives, cached summaries and object versions alongside the original unless a separately authorized retention rule applies.
