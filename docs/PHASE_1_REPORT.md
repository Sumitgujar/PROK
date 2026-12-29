# Phase 1 — Foundation

Branch prok-v2 starts from 87c0e40. The five untracked planning documents were preserved. No commit, push, cloud resources or system package installation was performed.

## Implemented

- **Backend** — backend/requirements.in, requirements.lock, requirements.txt, .python-version and setup.sh provide a separate uv environment. Configuration, database connection and initialization, main, health, AI provider, user model and auth now support explicit settings, database readiness, scoped local origins and deterministic fixtures. The alternate demo password path and startup account insertion were removed to make seeding reliable.
- **Data** — compose.local.yaml isolates development from docker-compose.yml. backend/scripts/seed.py uses insert-only upserts. seed_demo.py claims its optional scenario once and no longer removes prior data. Development and test uploads are separate.
- **Web** — web/package.json, Vite config, API service, LoginPage, InterventionsPage and tests use strict app and tooling checks, configurable URLs and a separate .local/web-dist output. The working lockfile was retained. Generated dependencies, legacy dist files and .env.local were already tracked. A future repository hygiene review should untrack them.
- **Mobile** — restored the Android runner from a temporary template. Fixed URL and token interpolation, provider calls, model fields, Material imports, theme types and Ask PROK syntax. Added a dependency lock, loopback request test and startup widget test. Removed unused plugins, including the unused picker dependency. The existing upload button remains a placeholder.
- **Local operations** — scripts/prok and scripts/local.py manage setup, ports, foreground processes, test commands and USB forwarding. A read-only GitHub Actions workflow defines checks without deployment. Local setup and test documents replace obsolete instructions in README.

## Verified on Ubuntu 26.04

| Evidence | Result |
|---|---|
| Clean isolated Python environment and dependency check | 39 packages compatible on Python 3.12.16. Existing backend/.venv unchanged. |
| Backend suite | 26 passed, including the original 16 guidance tests, four auth/health tests, three role cases, upload, index and route checks. One dependency warning from Passlib's deprecated crypt import. |
| Live service | Root covered by ASGI tests. HTTP /health and /ready responded. Second start rejected occupied port 8000. Alternate ports 8100 and 5273 worked with correct browser origin and Vite API URL. |
| Live roles | Signed in using each local synthetic account. All 13 authenticated reads returned HTTP 200 across profile, student dashboard, risk, courses, scholarships, notifications, documents, teacher courses and admin views. |
| Development MongoDB | 15 core collections verified before optional story. Checked index names and tested unique flags. Two base seed runs left three users. Repeated story and restart retained four users, five courses and 100 attendance records. No original database was inspected or modified. |
| React | Clean npm ci installed 159 packages. Two tests passed. Both TypeScript configurations and Vite production build passed. |
| Clean reproduction | Repeated setup, backend suite, web tests and build in a separate directory without original dependencies or environment files. |
| Flutter | Flutter 3.50.4 with Dart 3.14.4 reported no analysis issues. Both tests passed after resolving initial compile errors. |
| Android | Debug build succeeded twice. apksigner verified the APK. Application ID edu.prok.prok_mobile, minimum API 24. Output mobile/build/app/outputs/flutter-apk/app-debug.apk. |
| Final combined run | scripts/prok test exited successfully. 30 tests passed, zero failed. Strict TypeScript, Vite, Flutter analysis and APK generation succeeded. |

## Scope and next gate

Hosted CI, live AI, physical phone interaction and full end-to-end workflows remain unverified. No device was listed by adb during the check. The API is local-development only. Phase 2 must enforce server-controlled signup roles, disabled account checks, scoped attendance access and private authorized document retrieval. Later integration work includes the missing teacher risk endpoint and the document picker UI. Do not expose this stack to real student data.

Phase 1 is ready for the Phase 2 security work. Run the handset smoke test when USB debugging is authorized. The Flutter snap remains unusable in this execution environment, so scripts/prok prefers the ignored workspace SDK. No manual software installation is needed on this workstation while those tools remain available.
