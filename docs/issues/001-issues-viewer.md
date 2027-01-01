# 001 — Issues viewer

**Status:** Completed · **Type:** Slice · **Journey:** n/a · **Effort:** 1 day · **Depends on:** none

## Goal

Anyone working on the project can browse its epics and issues in a browser, and see
what is done, what is open and what each issue needs.

## Acceptance criteria

The tests in `tools/issues-viewer/tests/` name these criteria.

- [x] AC1. Given no issues, when the viewer opens, then it says so and shows 0 of 0 complete.
- [x] AC2. Given epics and issues, when the viewer opens, then each appears in number order with its type, status and checklist count, without the template.
- [x] AC3. Given open and completed issues, when the viewer opens, then completion counts slices, effort and checklist items, and leaves out epics.
- [x] AC4. Given an issue, when it is opened, then its text appears, its address reopens it, and its links to documents open in place. A missing document is reported.
- [x] AC5. Given a status filter, **Hide epics** or a search, when it is used, then only matching issues are listed.
- [x] AC6. Given an open viewer, when an issue file changes, then the page updates by itself.
- [x] AC7. Given no server, when the page opens, then the repository folder can be chosen and read instead. Reloading works once the server is back.
- [x] AC8. Given any screen, when it opens, then it carries this project's name, follows the light or dark setting, remembers a chosen theme and requests nothing outside its own API.
- [x] AC9. Given a request for a file outside `docs/`, another file type or a write, when the server receives it, then it refuses.
- [x] AC10. Given an issue that depends on others, when it is listed and opened, then it shows what it depends on, whether each is done, and whether it is blocked.

## Definition of done

See [the definition of done](../../AGENTS.md#definition-of-done).

- [x] 1. Requirements: N/A. L1 and L2 describe the game, and this is a developer tool. Its criteria are above.
- [x] 2. Journeys: N/A. No player or parent uses it.
- [x] 3. Magic Patterns design: N/A. The screen comes from the template's `creating-issues-viewer` skill.
- [x] 4. HTML mocks: N/A, for the same reason.
- [x] 5. Design system: N/A. The viewer keeps its own small set of colours and sizes, separate from the game's.
- [x] 6. Detailed design: N/A. The skill documents the files, API and issue format.
- [x] 7. Acceptance tests written and failing, then passing; `npm test` green
- [x] 8. This issue's status updated; pushed to `main`

## Notes

AC9 is tested against the request handler with file access mocked, because a browser
test must not start the server.
