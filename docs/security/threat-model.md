# Threat model and release gates

Today only local status routes exist. Bind to loopback and disable access logs. All controls below are planned requirements, unverified until exercised.

| Threat at boundary | Control | Required test |
|---|---|---|
| Abuser guesses case IDs or steals sessions | Verified sessions, MFA for sensitive exports, short lifetimes, owner checks and database row policies | Cross-account reads and writes denied |
| Malicious media reaches parser | Enforce size, signature, type, dimensions and duration limits. Randomize names, reject archives, sandbox patched decoders without network under CPU and memory quotas | Mismatch, oversized expansion and timeout fail closed |
| Submitted URL causes SSRF | Treat links as inert text. Future approved fetcher uses HTTPS allowlist, validates resolved addresses at connection, blocks private, loopback, link-local and metadata ranges, disables redirects and credentials | Reject redirects and address changes |
| Insider copies sensitive files | Private encrypted storage, separate key roles and audited time-limited grants | Expired capabilities fail |
| Prompt injection triggers sharing | Separate untrusted content from instructions and enforce tool policy outside the model | Embedded commands cannot change scope |
| Telemetry reveals identity | Allowlist event fields across API, proxy and error tracking | Synthetic markers absent from logs |

Residual risks include compromised endpoints, misclassification and third-party retention. Review before any real use.
