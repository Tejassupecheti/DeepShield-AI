# Week 1 release audit

**Overall PASS for the local Week 1 scope. Hosted CI pending.** The release criterion requires a workflow definition and successful local checks. No claim of deployment or model readiness follows.

## 1. Repository integrity — PASS

On work at 85984f4, HEAD contained only README.md. The initial unstaged diff covered that file alone. Inventory with git ls-files -co --exclude-standard found 59 additional Week 1 files. Staged the full foundation and this audit for review. Checked the index diff, whitespace, local documentation links, file types and duplicate nonempty content. Empty package initializers and .gitkeep files serve distinct paths. No required directory was missing. AGENTS.md covers milestone limits, dependency discipline, truthful results, privacy, human approval, research isolation and review.

## 2. Backend — PASS

Started the FastAPI factory on loopback with Uvicorn access logging disabled. GET /health returned 200 with status ok. GET /api/v1/info returned 200 with detection and agents both not_implemented. An unknown path returned generic JSON and 404. Only event and status appeared in request logs. A synthetic path and query marker did not appear. SIGTERM produced application shutdown completion and server exit. Invalid configuration fails initialization. Test-only routes exercised validation and internal exceptions without adding public functionality.

## 3. Automated testing — PASS

Original assertions covered exact health and info bodies, invalid settings, 404, 405 and Allow, sanitized errors and log fields. The startup title assertion alone was weak, so the live process check independently verified lifespan. Added explicit HEAD checks on both routes, three absent-route cases and per-app logging coverage. Strengthened the 422 response assertion. Ruff lint and format checks passed.

## 4. Research architecture — PASS for design

Reviewed the ML diagram, binary decision record and research documents. Frozen DINOv2 ViT-S/14, selective ConvNeXt V2 Tiny, FFT/DCT and SRM residual streams feed proposed gated cross-attention and a single binary logit (real 0, fake 1). Separate calibration, uncertainty and abstention are specified. Dataset and generator holdouts, identity, original and frame grouping, duplicate checks, sealed final tests, baseline comparisons and branch ablations are explicit. No model accuracy claim or training evidence was found. Dataset rights remain unverified.

## 5. Multi-agent architecture — PASS for design

All twelve roles have input, output and tool boundaries in the [node table](../architecture/agent-architecture.md). Supervisor and privacy gates separate safety assistance from identity, detection, forensics, preservation and monitoring. Risk and support can proceed without a prediction. Legal retrieval requires dated official sources. Takedown produces drafts with no removal guarantee. Response verification and action-specific human approval remain mandatory. No agents run today.

## 6. Security and privacy — PASS for Week 1

Implemented controls include status-only application logs, hidden configuration inputs in validation messages, generic error bodies, repository exclusions and no upload or storage routes. Scanned the full proposed tree for common credential assignments, embedded URL credentials, key headers and token patterns. Found no matches or sensitive media. Pattern matching and ignore rules cannot guarantee secret detection or prevent forced additions.

Planned controls only include owner authorization, separate revocable consent, encryption, expiry and deletion, original hashes and custody records, isolated file validation, SSRF restrictions, prompt isolation and approval checks. Child-safety guidance stops ordinary intake, discourages redistribution and routes to verified local services and trained personnel. No operational enforcement of these future workflows was tested.

## 7. CI and reproducibility — PENDING hosted / PASS local

Parsed the push and pull-request workflow and reviewed read-only permissions, credential handling and Python 3.12 consistency. Checked lock sources and SHA-256 metadata. Installed uv 0.13.9 with pip in a separate tool environment. Exported the staged source via git checkout-index into an empty directory, used an empty UV_CACHE_DIR and Python 3.12.14, then ran the README sequence.

| Command | Result |
|---|---|
| uv sync --locked | 23 packages installed in a fresh virtual environment |
| uv pip check | All compatible |
| uv run --locked pytest -q | 14 passed |
| uv run --locked ruff check . | Passed |
| uv run --locked ruff format --check . | 36 files already formatted |
| uv run --locked uvicorn backend.app.main:create_app --factory --no-access-log | Startup, HTTP smoke checks and shutdown passed |

No GitHub-hosted execution was verified.

## 8–9. Defects and corrections

- Reproduced shared logger configuration interference. Creating a WARNING app suppressed an existing default app's INFO event. Moved the threshold into each factory closure.
- Git initially missed case.JPG, raw.heic, clip.webm and dataset/sample.json. Added case-insensitive media and archive patterns and more sensitive paths. Checked 15 excluded examples with git check-ignore --no-index and confirmed .env.example stays eligible.
- The graph context implied public assistance required a case. Clarified anonymous inputs and private grant requirements. Made the single binary head explicit in the diagram.
- Added dependency compatibility checks to CI and README. Closed test gaps described above.

## 10. Actual test counts

| Run | Passed | Failed | Skipped |
|---|---:|---:|---:|
| Original suite | 8 | 0 | 0 |
| Expanded suite before logging fix | 13 | 1 | 0 |
| Corrected workspace | 14 | 0 | 0 |
| Clean install | 14 | 0 | 0 |

## 11–13. Release decision

No remaining local Week 1 blocker. Ready for pull request review and subsequent Week 2 planning upon authorization. Check hosted Actions on the proposed change before merging. No push, merge, deployment or Week 2 implementation was performed.
