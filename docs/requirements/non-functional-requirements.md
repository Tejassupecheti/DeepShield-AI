# Quality gates

- Privacy and security. Minimize fields, encrypt in transit and at rest, isolate owners and verify deletion including replicas. No personal data in telemetry.
- Accessibility target. WCAG 2.2 AA, keyboard-only completion, visible focus, labelled controls, screen-reader error announcements, text alternatives to colors and language switching without losing progress.
- Reliability. Apply bounded timeouts and idempotent writes. Preserve confirmed state on failure. Keep static assistance available during inference outages.
- Research. Version inputs and policies. Document uncertainty and per-domain errors before release. Establish latency and memory budgets from measured baselines before setting service objectives.
- Scope. These are planned gates except local log minimization and repeatable API checks.
