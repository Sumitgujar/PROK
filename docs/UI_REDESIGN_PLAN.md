# UI redesign plan

Build around the next academic action. Preserve admin tools and Flutter role flows. Extend React to students and teachers so a laptop can continue the same work. These are design proposals based on source inspection, pending usability testing.

## Navigation and hierarchy

| Role | Phone | Laptop | Primary task |
|---|---|---|---|
| Student | Home, Attendance, Ask PROK, Resources, Profile. Inbox in header. | Sidebar with direct access to documents, scholarships and courses. Summary beside task detail. | Understand risk and take the next step. |
| Teacher | Today, History, Insights, Profile | Class list beside editable roster and recent sessions | Mark accurately and correct exceptions. |
| Admin | Responsive React drawer and stacked review details | Overview, Students, Attendance, Reviews, Catalog, Insights, Interventions, Reports | Clear pending work and track outcomes. |

Merge dashboard and overview entry points while preserving old links. Show only authorized navigation. Revalidate sessions on entry. Remove demo hints from normal login. Keep field values after recoverable failures except passwords.

## Workflow specifications

1. **Student home and attendance** — lead with the most urgent verified task, then upcoming deadlines and recent changes. Show attended and total classes, policy target, last update and recovery projection. Distinguish no sessions from zero attendance. Link each recommendation to its evidence and action.
2. **Teacher roster** — show course, date and session before marking. Start unmarked, offer explicit bulk actions, show missing names and preview counts. Preserve drafts on network errors. Show saved revision and explain conflicting changes before retry. Distinguish unavailable insights from no risk.
3. **Document and scholarship review** — show file constraints before selection, upload progress, review status, rejection reason and resubmission history. Link missing requirements directly to upload. Show deadline timezone and provisional status. Admin opens a protected preview alongside decision controls and confirms the recipient.
4. **Courses and Ask PROK** — surface editable interests, match reasons, missing profile fields and enrollment state. Separate recorded facts from suggestions. Label rules-only responses and offer navigation to the source record. Never imply an award or eligibility decision from a match.
5. **Admin operations** — prioritize overdue reviews and open interventions. Preserve search, filters, sort and pagination when returning from a detail view. Refresh data in place. Show export scope, record count and generation time.

## Design system and validation

Extend mobile/lib/theme/app_theme.dart, widgets and web/src/components/ui.tsx plus MainLayout. Share token names for surfaces, text, focus, success, caution and error. Use neutral backgrounds, dark navy text, teal actions and labeled status icons. Start with 16 px body text, 4 px spacing increments and 48 px touch targets. Use system fonts and scalable text.

Provide loading, empty, partial, stale, offline, forbidden, expired and retry states. Announce save results to assistive technology. Restore focus after dialogs. Test keyboard-only review, TalkBack roster entry, 200% zoom, long names and 4.5:1 normal text contrast. Check 360, 768 and 1366 px widths. Convert dense rows to labeled cards on narrow screens.

Prototype attendance first with synthetic data. Have each role complete its primary task, record missed steps and errors, then compare phone and laptop after a change. Require no lost drafts, hidden actions, unexplained status differences or duplicate submissions before extending the pattern.
