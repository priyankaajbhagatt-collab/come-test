# come-test

come-test

| | |
|---|---|
| **Flavor** | FastAPI (Python 3.12) |
| **Tier** | api |
| **Domain** | cart |
| **Product** | cart |
| **Owner** | group:default/nextgen-search-team |
| **CI/CD** | aws-codepipeline |

Scaffolded from the Amway service template via Projen.

## Local development

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 3000   # local dev server
pytest                                      # pytest
ruff check .                                # ruff check .
```

## Seed infrastructure (provisioned at scaffold-time)

_Seed-infra (CDK app-infra) lives in the Node/TypeScript service repo only. This flavor delegates infrastructure to the platform repo._

## Adding MORE infrastructure later

This service follows Amway's pattern: **infra is defined in code, not via the Backstage UI**. To add a new service-scoped resource:

1. Edit `cdk/app-infra/service-stack.ts` (Node service) or open a PR to the platform `app-infra` repo (Python / Java services).
2. Re-run `npx projen` if you re-render this template — the `<PROJEN:USER-CONSTRUCTS-START>` block is preserved across regenerations.

## Pipelines

- **Lint stage**: true
- **Test stage**: true
- **Security scan stage**: true
- **Container build stage**: true
- **Deploy stage**: true

## Deployment topology — what is deployed, where

Below is the exact env × region matrix this service will land in. Every cell corresponds to one ArgoCD `Application` (one Kubernetes deployment instance) and one CodePipeline stage. The same container image SHA flows through every cell — no rebuilds per region/env.

| Env | us-east-1 |
|---|---|
| **dev** | [`come-test-dev-us-east-1`](https://argocd.dep.altimetrik.io/applications/come-test-dev-us-east-1) |
| **qa** | [`come-test-qa-us-east-1`](https://argocd.dep.altimetrik.io/applications/come-test-qa-us-east-1) |
| **uat** | [`come-test-uat-us-east-1`](https://argocd.dep.altimetrik.io/applications/come-test-uat-us-east-1) |
| **prod** | [`come-test-prod-us-east-1`](https://argocd.dep.altimetrik.io/applications/come-test-prod-us-east-1) |

🛡️ = manual approval gate before this env deploys.

### Quick links (also surfaced as clickable links on the Backstage entity page)

| Resource | Where |
|---|---|
| Source repo | [`priyankaajbhagatt-collab/come-test`](https://github.com/priyankaajbhagatt-collab/come-test) |
| Pull requests | [Open PRs](https://github.com/priyankaajbhagatt-collab/come-test/pulls) |
| Slack — general | `#cart-general` |
| Slack — approvals | `#cart-approval` |
| CodePipeline (us-east-1) | [`come-test-us-east-1-main`](https://us-east-1.console.aws.amazon.com/codesuite/codepipeline/pipelines/come-test-us-east-1-main/view?region=us-east-1) |
| ECR repo (us-east-1) | [`come-test`](https://us-east-1.console.aws.amazon.com/ecr/repositories/private/come-test?region=us-east-1) |
| CloudWatch logs (us-east-1) | [`/aws/ecs/come-test`](https://us-east-1.console.aws.amazon.com/cloudwatch/home?region=us-east-1#logsV2:log-groups/log-group/%2Faws%2Fecs%2Fcome-test) |

Environments enabled (with approval gates):
- **dev** — approval required: false
- **qa** — approval required: false
- **uat** — approval required: false
- **prod** — approval required: false

## Auto-approve + auto-merge

PRs on this repo are **auto-approved and auto-merged** when CI is green — no manual approval click required.

