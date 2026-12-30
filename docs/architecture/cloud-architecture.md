# Cloud-first plan

```mermaid
flowchart LR
  Repo[Private GitHub target] --> Dev[Codex Linux]
  Repo --> CI[Actions checks]
  Dev --> Spec[Reviewed experiment specification]
  Spec --> GPU[Kaggle or Colab]
  GPU --> Registry[Reviewed artifacts and metrics]
  Registry --> Backend[Render or Cloud Run]
  Web[Vercel] --> Backend
  Backend --> Store[Supabase or PostgreSQL]
```

Only local development is verified. CI configuration exists. Verify repository visibility separately before adding collaborators. No deployment or paid resources authorized.

Keep CI on synthetic fixtures with read-only repository permissions. Separate training accounts from production. Send only licensed research data to approved GPU runtimes and sanitized metrics to MLflow or W&B. Check quotas, residency, storage expiry and dependency versions before each run. Promote only reviewed artifacts with recorded hashes. Keep service credentials in server-side secret storage. Never expose privileged keys to the browser.
