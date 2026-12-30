# Privacy design proposal

Offer help without an account. Use plain-language purpose notices with separate opt-ins for analysis, preservation and sharing. Record policy version, scope, expiry and withdrawal. Provide authenticated access, correction and deletion requests. Never infer identity from faces. Avoid biometric templates. Require separate lawful review before any biometric processing.

Use TLS in transit and managed encryption at rest with rotated keys. Delete transient copies on completion or failure, with a cleanup watchdog for abandoned jobs. Require an explicit expiry before preservation. Revoke access immediately on withdrawal, cancel jobs and purge derivatives, replicas and caches. Track backup expiry and replay deletions on restoration. Document exceptions and notify owners where lawful. Set jurisdiction-specific maximum periods before launch.

No names, IPs, URLs, tokens, media, prompts or raw exceptions in general logs. Segregate restricted custody records. Review provider retention and regional transfers before enabling any provider. This is a design, not a published policy.
