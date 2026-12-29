# Testing PROK

After `scripts/prok setup`, run each target independently or run `scripts/prok test` in sequence. The combined command stops at the first failure. A missing prerequisite is an error. No development seed or running API is required.

| Command | Checks |
|---|---|
| `scripts/prok backend` | Python unit tests, live FastAPI lifespan, health, MongoDB indexes and uniqueness, repeated initialization and seeding, all three roles, file upload and API route inventory |
| `scripts/prok web` | Node test runner, strict app and Vite TypeScript configurations, production build |
| `scripts/prok mobile` | Flutter dependency lock, analysis, HTTP request and widget tests, Android debug APK |

For just the original isolated rules and Ask PROK tests, use

```bash
cd backend
PROK_ENV_FILE='' .venv-foundation/bin/python -m unittest tests.test_intelligence_rules_unittest tests.test_ask_prok_unittest
```

## Isolation contract

pytest overrides inherited connection settings before collecting application tests. A session fixture starts a pinned MongoDB image on a random loopback port, using tmpfs for its data and config. It takes the assigned port from the exact container ID. Each integration test receives a random database, generated credentials and temporary upload path. The fixture enters FastAPI lifespan and checks for an empty user collection before seeding. Teardown stops only the test container. No database drop or volume prune is used. The test process needs Docker access.

The route snapshot in backend/tests/routes.json records OpenAPI methods and paths. Review intentional API changes against both clients before updating it. It does not assert every response field. The mobile HTTP test uses a loopback fixture. It does not confirm USB or device behavior.

## Maintenance

Edit backend/requirements.in for intentional dependency changes. From backend, regenerate with `uv pip compile requirements.in --python .venv-foundation/bin/python --generate-hashes -o requirements.lock` and rerun setup and tests. The lock targets Ubuntu x86-64 and the pinned Python. Preserve package-lock.json and pubspec.lock. The Foundation workflow runs on pull requests or manual dispatch with read-only repository access. Local verification does not establish that hosted jobs passed.
