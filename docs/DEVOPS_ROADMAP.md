# DevOps roadmap

Separate everyday development from infrastructure demonstrations. All paths and budgets below are proposed. No cloud resources are required for the product fixes.

## Ubuntu with 16 GB RAM

- Default to existing Compose MongoDB, one host FastAPI process and Vite. Bind development ports to loopback and use a physical Android device with USB forwarding when possible. Set API_BASE_URL and VITE_API_URL explicitly. Keep external AI disabled and use the rules fallback.
- Start with a 2 GiB MongoDB container limit and a 4 GiB single-node Kubernetes budget during cluster exercises. These are trial limits. Measure peak usage with free, docker stats and kubectl top when available. Reduce parallel builds or stop optional services if swapping occurs.
- Run Flutter builds, a local cluster and monitoring separately on demand. Avoid running a second database against the same volume. Keep test data in a separate Compose project with independent volumes. Use short local metrics retention and skip a local language model by default.

## Delivery sequence

| Stage | Proposed implementation | Exit evidence |
|---|---|---|
| 1. Reproducible CI | Add root ignore rules. After clean installation is verified, plan separate repository hygiene work for tracked dependencies and local settings. Pin Python, Flutter and Node toolchains. Add GitHub Actions PR jobs for isolated API tests, Mongo integration, OpenAPI compatibility, npm ci and build, Flutter analyze and tests, secret and dependency scans. | Fresh runner succeeds without developer files. Untrusted PRs receive no deployment credentials. |
| 2. Containers | Add backend and web Dockerfiles, minimal build contexts, non-root runtime, multi-stage static web build and SPA routing. Extend Compose with API, web, private upload volume and optional observability profile. Run schema changes separately. | Fresh synthetic environment passes role smoke tests. Restart preserves files and records. Liveness stays cheap. Readiness fails if MongoDB is unavailable. |
| 3. Local Kubernetes | Use one k3d cluster, deployments, services, ingress, resource requests and limits, probes, restricted service accounts and environment overlays under deploy. Keep MongoDB outside stateless pods. Use one API replica until shared storage is verified. | Rollout and rollback work. Pod replacement preserves access to uploads. Configuration contains references to secrets only. |
| 4. GitOps | Build once on protected main, scan images, publish immutable digests to ECR and propose an overlay change. Argo CD reconciles reviewed Git state. Keep automatic pruning off initially. Distribute Flutter separately as a tested build artifact. | Trace commit to image and running revision. Revert manifest commit and verify compatibility with previous mobile client. |
| 5. AWS staging | Terraform under infra/terraform manages network, IAM, ECR, private S3 and temporary EKS. Use encrypted restricted remote state with locking, GitHub OIDC and reviewed plans. Connect to a managed MongoDB replica set through restricted networking. Use TLS, managed secrets and workload roles. | Set budget alerts before provisioning. Verify backup restore, least privilege and teardown plan. Inventory retained storage, load balancers and network charges. No automatic destruction of data. |
| 6. Reliability | Instrument API from stage 2. Add Prometheus scrape rules, Grafana dashboards and alert routing under observability. | Demonstrate a degraded dependency, visible alert, recovery and incident note using synthetic records. |

```mermaid
flowchart LR
  PR[Pull request] --> CI[GitHub Actions checks]
  CI --> B[Protected build]
  B --> E[ECR digest]
  B --> G[Reviewed deployment change]
  G --> A[Argo CD]
  A --> K[Kubernetes local or EKS]
  E --> K
  T[Terraform reviewed plan] --> AWS[AWS foundations]
  AWS --> K
  K --> P[Prometheus]
  P --> D[Grafana]
```

## Operational checks

Track request rate, error ratio and latency by route template, database latency, upload failures, AI fallback rate, stale notification intents, restart counts and memory pressure. Exclude student IDs, file names, prompts and tokens from labels and logs. Start with sustained readiness loss and elevated server errors under meaningful traffic. Tune thresholds from observed baselines.

For a failed rollout, pause promotion, compare readiness and logs with the prior revision, revert the Git digest and verify login, attendance and file access. For suspected corruption, pause writes and follow the [data recovery plan](MIGRATION_PLAN.md). Record measured recovery time and data loss window before setting service objectives.

Portfolio evidence should include a sanitized CI run, deployment diagram, two-device workflow recording, Grafana capture, rollback log and actual staging cost summary.
