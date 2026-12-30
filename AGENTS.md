# Instructions for every Codex task

- Read README.md, docs/progress/project-status.md and the relevant requirements, architecture, decisions and security documents first. Inspect git status. Preserve existing changes and work in the current checkout.
- Follow the authorized milestone only. Stop at its acceptance criteria. Never merge to main, publish, spend money, perform destructive operations or submit reports without explicit approval.
- Use Python 3.12 and uv sync --locked. Justify new dependencies, verify compatibility, refresh uv.lock intentionally and review its sources. Keep heavy ML tools out of the API environment.
- Run the README test, lint and format checks, exercise changed behavior and inspect diffs including new files. Record actual failures, skips, risks and commands in progress docs. Never weaken tests or invent evidence.
- Use synthetic fixtures only. Never commit secrets, personal data, media, datasets or notebook outputs. Never log request content or identifiers. Check consent and ownership in deterministic code. Default to denied access. Require human approval bound to each external action. Do not scrape or fetch submitted links.
- Keep help independent of model scores. Distinguish uncertainty from proof. Ground guidance in dated, verified official sources and withhold unsupported claims. Follow child-safety and deletion rules.
- No dataset downloads, real media, training, uploads, external integrations or database work in Week 1. Later research requires approved rights, provenance, grouped splits, isolated tests and reproducible baseline comparisons. Never claim unmeasured accuracy or novelty.
- Document changed interfaces, decisions and remaining limitations. Mark future designs as planned until implemented and verified.
