# PROK project audit

**Decision — keep the existing stack and restrict deployment to isolated development.** Repair identity, file access and client connectivity before using real student data.

## Evidence and limits

Baseline `87c0e40`. Inventoried 4,227 tracked files including 4,069 under web/node_modules. Reviewed first-party code paths across backend, database, mobile, web, setup, tests and README. Dependency internals were excluded. The root ai directory is empty. Guidance lives in backend/app/services.

| Check | Observed result |
|---|---|
| From backend, `python3 -B -m unittest tests.test_intelligence_rules_unittest tests.test_ask_prok_unittest` | 16 passed. Includes fake repository cases, no live provider proof. |
| From web, local TypeScript compiler with `--noEmit` and Vite production build to temporary output | Both passed using existing dependencies. Clean install unverified. |
| Separate `tsc --noEmit -p tsconfig.app.json` | TS6133 at src/pages/InterventionsPage.tsx:3, unused api import. Default config relaxes this check. |

All other findings are static. No database, seeds, live API, Flutter build, browser walkthrough or cloud deployment exercised. Startup writes data. tests/conftest.py uses ASGITransport without explicit lifespan or an isolated database fixture, so establish isolation before auth tests.

## Current system

```mermaid
flowchart LR
  F[Flutter student and teacher] -. broken URL assembly .-> A[FastAPI]
  W[React admin] --> A
  A --> M[(MongoDB)]
  A --> D[Local uploads]
  A --> R[Rules and Ask PROK]
  R -. optional .-> P[AI provider]
  B[Browser with file URL] --> D
```

## Release blockers

Paths below use backend/app unless prefixed by a repository directory.

| Priority | Evidence and consequence | Required check after repair |
|---|---|---|
| P0 | services/auth.py accepts embedded demo alternatives after hash failure and replaces the stored hash. db/init_db.py provisions demo users at startup. Login screens, seed scripts and README contain demo material. | No automatic accounts. Wrong password never changes a hash. Rotate exposed credentials and invalidate affected sessions. |
| P0 | routers/auth.py accepts models/user.py UserCreate.role and services/auth.py stores it on public signup. core/dependencies.py reloads users without checking active status. | Server assigns student role, staff provisioning is privileged, disabled accounts lose access immediately. |
| P0 | main.py serves /files without authorization. services/storage.py reads the whole file before checking size and uses a configurable directory while the mount is fixed. | Owner and authorized reviewer only. Enforce streaming limits, inspect content and test persistence across restarts. |
| P0 | routers/attendance.py passes course and session IDs to history, roster and record reads without teacher identity. services/attendance.py accepts submitted student IDs without checking roster membership. | Two teachers cannot access each other's classes. Reject off-roster writes before saving. |
| P0 | mobile/lib/services/api_service.dart lines 22, 48, 66, 82, 91 and 100–101 escape Dart interpolation. URLs and bearer values stay literal, including upload. | Capture requests with a fake HTTP client for every verb, then verify login, /auth/me and upload on device. |

## Feature coverage and gaps

| Area | Implemented and reusable | Incomplete or risky |
|---|---|---|
| Identity | JWT helpers, role dependencies, Flutter auth provider, React protected layout | web/src/hooks/useAuth.ts allows admins only. No same-student laptop session. Registration creates a user without a student profile, while admin stats count students. Alternate services/auth_service.py diverges from active auth.py. |
| Attendance | Mark/upsert, summary, history, admin session drill-down, tested recovery rules | services/attendance.py finds then inserts sessions by course/date without a matching unique index. Repeated absence saves can repeat alerts. Summary queries records per session. Marking skips the ownership check when teacher_college_id is absent, even if teacher_id exists. |
| Teacher insights | Flutter class list and insights screen | mobile/lib/screens/teacher/attendance_insights_screen.dart calls unregistered /attendance/teacher/classes and /intelligence/course/{id}/at-risk and suppresses errors. Existing /attendance/teacher/courses needs a response adapter. web/src/services/intelligence.ts also defines an unmatched studentRisk helper, with no page caller found. |
| Documents | Upload, student list, review and notifications | Overlapping admin and documents review routes need identical rules. Local files cannot reliably follow replicas. |
| Scholarships | Catalog, application, verified document comparison, review and matching rules | services/scholarship.py records missing documents and accepts pending submissions without a deadline check. Clarify provisional policy. Match explanations lack a direct Flutter match request. |
| Courses | Enrollment, profile editing and recommendations | services/course.py returns up to five unenrolled courses filtered by department when available. Separate intelligence scoring exists. No direct recommendation endpoint call found in Flutter. |
| Academic guidance | Ask PROK context, deterministic fallback, provider warnings, admin insights and interventions | Confirm provider data minimization and fallback display. No student web chat. Rule target is fixed at 75 in services/intelligence_rules.py. Confirm institutional policy before configuration. |
| Reporting and alerts | ReportsPage uses /admin/stats and CSV export. Notifications support list and read actions. | Counts alone give no trend history. MainLayout refresh reloads the page. No shared cross-device invalidation mechanism identified. |

## Operational and UX debt

- database/init.js inserts an admin and indexes attendance and documents.owner_id. Python initializes attendance_records and documents.student_id. Multiple writers complicate startup. scripts/seed_demo.py issues targeted deletes and inserts synthetic history and alerts. Never run against existing data.
- main.py uses wildcard credentialed CORS despite configured origins. core/config.py supplies a signing default. Login logs identity and match results. Seed scripts print connection details. React uses localStorage and Flutter uses SharedPreferences for bearer tokens. Review tracked web/.env.local privately. Tracking alone does not establish a secret leak.
- mobile contains lib and pubspec.yaml only. Native runners and lockfile are absent. Default HTTP host targets Android emulator. Escaped interpolation also appears in display labels and dynamic paths. Audit each occurrence individually.
- Responsive admin navigation and shared Flutter states are worth retaining. Dashboard and Overview compete for entry, teacher errors can look like empty results and demo login hints blur environment boundaries. Validate visually during redesign.
- Compose runs MongoDB alone with a named volume and published port. /health is constant. No tracked application Dockerfiles, Kubernetes manifests, Actions workflows, Terraform, Argo CD or monitoring configuration found.

Proceed through the [migration gates](MIGRATION_PLAN.md).
