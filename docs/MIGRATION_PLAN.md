# Incremental migration plan

Keep Flutter, React, FastAPI and MongoDB. Deliver one working workflow at a time. Each row is a release gate. P0 blocks external access. P1 restores the core product. P2 builds portfolio infrastructure.

| Order | Priority and work | Evidence required to proceed |
|---|---|---|
| 0 | P0 baseline. Pin tools, capture route schemas and representative synthetic responses, set up isolated test DB and temporary upload directory. Start CI. | Clean checkout builds web. Tests use explicit lifespan and fail closed if pointed at a shared DB. Record existing behavior for all three roles. |
| 1 | P0 protect data. Remove login overrides from active behavior, disable automatic demo creation, enforce role and resource ownership, protect files, review secrets, logs and origins. | Negative tests cover public role selection, disabled sessions, unrelated teachers, private downloads and wrong passwords. No real data in demos. |
| 2 | P0 restore Flutter. Add missing runners in place, lock dependencies, repair URLs, headers and dynamic IDs, configure device hosts and reconcile teacher routes. | Android device signs in, restores session, uploads a test document and marks a roster. Expiry and network failures have distinct recovery paths. |
| 3 | P1 attendance pilot. Introduce module boundaries, canonical identifiers, session uniqueness, versioned writes and shared design tokens. Extend React role routing. | Teacher marks on phone, admin sees records, student sees identical counts on web and phone. Retry creates one alert. Conflicting edits cannot silently overwrite. |
| 4 | P1 remaining workflows. Migrate documents then scholarships, courses and profile, guidance, interventions and notifications. Apply [redesign](UI_REDESIGN_PLAN.md) to each slice. | Review updates document status and scholarship checklist. Enrollment changes recommendations. Guidance survives provider outage. Read state persists across devices. Admin CSV totals reconcile with fixture data. |
| 5 | P2 delivery. Reproduce via Compose, deploy identical images through GitOps to local Kubernetes, then provision temporary AWS staging. | [Operations gates](DEVOPS_ROADMAP.md) pass including restore, alert and rollback drills. |

## Data protection and compatibility

1. Before any data change, inventory collection shapes, indexes, orphaned references, duplicate session keys and file locations read-only. Record counts by collection and status without exporting personal details into Git.
2. Back up MongoDB and files together under restricted access. Restore separately and compare counts, sampled relationships and file checksums. Keep existing records and volumes intact.
3. Confirm whether a course can meet twice daily, which timezone defines a day, attendance target and late policy, and whether incomplete scholarship applications can proceed. Preserve current behavior until decisions are recorded.
4. Add optional identifiers and revisions first. Dry-run mappings from college IDs to user IDs. Report unmatched or ambiguous rows for review. Backfill in restartable batches with a checkpoint and audit totals. Add unique indexes only after conflict review.
5. Keep old API shapes via adapters during mobile rollout. Compare old and new reads on synthetic fixtures and a protected restored copy. Route both versions through one writer. Roll out by role behind flags.
6. On parity failure, pause affected writes, switch back to compatible readers and previous application images, reconcile writes since checkpoint and retain additive fields. Restore only to a separate environment for investigation. Never reset a shared volume or run demo cleanup as rollback.

First change set should contain isolated fixtures and regression tests for login, role assignment and file authorization. Keep infrastructure and visual changes in separate reviews.
