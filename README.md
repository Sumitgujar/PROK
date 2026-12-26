# PROK — Predictive and Responsible Operations For Knowledge

PROK is an AI-assisted college guide for attendance, documents, scholarships, courses and academic support. Flutter serves students and teachers. The React console serves administrators. Both use FastAPI and MongoDB. Ask PROK supports deterministic guidance when no external model is configured.

## Local development

Use synthetic data only. Public role assignment, document access and attendance authorization still require security work before shared deployment.

From the repository root with Docker Compose, uv and Node 24 installed, run

```bash
scripts/prok setup
scripts/prok seed
scripts/prok start
```

Open [the admin console](http://127.0.0.1:5173) or [interactive API documentation](http://127.0.0.1:8000/docs). Local sign-in instructions and Android prerequisites are in [Local setup](docs/LOCAL_SETUP.md). Run `scripts/prok test` with the mobile SDK installed. Use `scripts/prok stop` in another terminal to stop the local stack.

The isolated development service uses `compose.local.yaml`. The original Compose file and existing volumes remain separate. Avoid mixing the two setups.

## Project guide

- [Testing and contract checks](docs/TESTING.md)
- [Phase 1 results and limitations](docs/PHASE_1_REPORT.md)
- [Original audit](docs/PROJECT_AUDIT.md) and [migration gates](docs/MIGRATION_PLAN.md)
- [Target architecture](docs/TARGET_ARCHITECTURE.md), [UI plan](docs/UI_REDESIGN_PLAN.md) and [DevOps roadmap](docs/DEVOPS_ROADMAP.md)

The audit describes the original revision. Use the phase report for current verification. No cloud deployment is configured.
