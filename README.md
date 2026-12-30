# DeepShield-AI

**Detect. Protect. Report. Recover.**

A Privacy-Preserving Multi-Agent Framework for Generalizable Deepfake Detection, Digital Forensics, Victim Assistance and Content Takedown Support.

Week 1 provides a local status API only. No media processing, detection, reporting or victim services are available. Never send personal information to this development server.

## Run locally

Use Python 3.12 and uv 0.13.9 from the repository root. If the default cache is read-only, export UV_CACHE_DIR=/tmp/deepshield-uv first.

```sh
uv sync --locked
uv pip check
uv run --locked pytest -q
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked uvicorn backend.app.main:create_app --factory --no-access-log
```

In another shell run `curl -fsS http://127.0.0.1:8000/health` and repeat with /api/v1/info. See the [API contract](docs/api/status.md). Export DEEPSHIELD_LOG_LEVEL as INFO (default), WARNING or ERROR before startup. The example file is illustrative and never loaded automatically.

## Navigate

- backend/app and backend/tests contain the service and tests. Empty directories marked by .gitkeep reserve future work.
- frontend, agents, ml and knowledge_base follow the [system design](docs/architecture/system-architecture.md) and [research plan](docs/research/experiment-plan.md).
- configs, scripts, infrastructure, notebooks and tests reserve shared tooling and integration checks.
- Read the [requirements](docs/requirements/functional-requirements.md), [threat model](docs/security/threat-model.md), [status](docs/progress/project-status.md) and [contributor rules](AGENTS.md) before contributing.
