# ADR 001 · Cloud-first development

Accepted for Week 1. A small team needs reproducible CPU development without permanent GPU costs. Use Linux, Python 3.12, a uv lock and GitHub Actions checks. Keep future accelerator experiments isolated on approved Kaggle or Colab runtimes. A single persistent GPU host would simplify transfers but increase cost and data exposure. Revisit if quotas or residency prevent compliant runs.
