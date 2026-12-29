# Target architecture

Use a modular FastAPI monolith. One deployment keeps local memory and release coordination manageable. Preserve existing routes behind adapters while moving business rules into independently tested modules.

```mermaid
flowchart TD
  F[Flutter student and teacher] --> E[HTTPS entry]
  W[React role workspaces] --> E
  E --> A[FastAPI authentication and validation]
  A --> I[Identity and profiles]
  A --> T[Courses and attendance]
  A --> D[Documents and scholarships]
  A --> G[Guidance and interventions]
  A --> N[Notifications]
  G --> R[Rules and scoped context]
  R -. optional redacted input .-> P[AI provider]
  D --> S[Private file store]
  I & T & D & N & G --> M[(MongoDB)]
  A --> O[Metrics and structured logs]
```

## Proposed boundaries

- Retain backend/app/main.py as composition root. Use core for settings, authentication and error mapping, db for client lifecycle and explicit migrations. Move one feature at a time into modules/<feature> with router, schemas, service, repository and tests. Dependencies flow from HTTP to service to repository. Inject adapters for storage, clock and AI.
- Identity owns accounts and profile links. Courses owns enrollment. Attendance validates teacher assignment and membership via course queries. Documents owns verification and private storage keys. Scholarships reads verified types at submission. Both admin and domain review routes call one service per decision.
- Guidance consumes authorized summaries, reuses intelligence_rules and Ask PROK fallback and returns reasons, source timestamps and missing inputs. Keep external AI opt-in, minimize context, bound timeouts and exclude file bodies and identifiers. Intervention decisions remain with staff.
- Consolidate client HTTP, session and error handling under mobile/lib/core and web/src/services. Group screens, state and models by feature incrementally. Reuse Provider and React hooks. Store OpenAPI snapshots and synthetic examples under contracts. Validate both parsers against them in CI.
- Keep student identity stable via user ID, with college ID as a mapped business identifier. Use consistent API string IDs, UTC timestamps and explicit campus dates. Index session plus student, enrollment plus student by course, and scholarship plus applicant. Choose a unique session key after confirming timetable rules. Paginate queues and batch summary queries.

## Phone and laptop consistency

```mermaid
sequenceDiagram
  participant P as Teacher phone
  participant A as API
  participant M as MongoDB
  participant L as Student laptop
  P->>A: Submit roster with revision and request ID
  A->>A: Validate role, assignment and entire roster
  A->>M: Conditional save and deduplicated alert intent
  M-->>A: Committed revision
  A-->>P: Canonical result
  L->>A: Revalidate personal summary on focus or poll
  A-->>L: Updated counts and revision
```

MongoDB is authoritative. Authenticate devices independently. Use secure device storage and a same-origin secure HttpOnly web session with CSRF protection. Clear account-scoped caches on logout. Never transfer tokens between clients.

Start with refetch after mutation, focus, resume and reconnect plus 30-second visible-screen polling. Proposed acceptance target is convergence within 35 seconds on a healthy connection. Measure before adding push. Display stale timestamps offline and require confirmation before resubmitting unsaved changes.

Use atomic revision comparisons for edits. Return 409 with current revision on conflict. Deduplicate retries by actor, operation and request ID. For standalone local MongoDB, keep a versioned roster and pending notification intents in one atomic session document, project legacy records idempotently and read committed rosters for summaries. Reconcile projections after interruption. If retaining multi-document transactional writes instead, require replica-set support in development and staging.

Local storage stays outside public static mounts. Authorize each download against metadata. In AWS use private S3 with short-lived access after authorization. Preserve legacy file references through a resolver until checksums and access tests pass.
