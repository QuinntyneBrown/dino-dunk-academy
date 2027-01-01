# Dino Dunk Academy: agent instructions

This file is the single source of truth for every coding agent working in this
repository, and the only instruction file anyone updates.

**Shared instructions belong here.** The other agent files are pointers. Each
contains exactly one line, `@AGENTS.md`, and must not be edited:

| File | Agent |
| --- | --- |
| [CLAUDE.md](CLAUDE.md) | Claude Code |
| [GEMINI.md](GEMINI.md) | Gemini CLI |
| [.github/copilot-instructions.md](.github/copilot-instructions.md) | GitHub Copilot |
| [.cursorrules](.cursorrules) | Cursor |
| [.windsurfrules](.windsurfrules) | Windsurf |

Codex reads `AGENTS.md` directly and has no pointer file. If you were sent here
by a pointer that your tool did not expand, read this whole file before starting.
If another agent ever needs its own file, make it the same one-line pointer, as a
regular file and not a symbolic link.

After touching any agent file, run this from the repository root. It prints
nothing when every pointer is correct:

```sh
node -e "for (const f of ['CLAUDE.md','GEMINI.md','.github/copilot-instructions.md','.cursorrules','.windsurfrules']) require('assert').equal(require('fs').readFileSync(f,'utf8').trimEnd(), '@AGENTS.md', f)"
```

## Which instruction wins

1. The user's current request.
2. The [mandatory test rules](#mandatory-test-rules) below. They override any
   conflicting skill or repository text.
3. The [project brief](docs/project-brief.md) for what the product is and its
   technology constraints. It is the owner's text: do not edit it.
4. The rest of this file.
5. The skills. They came from another project, so apply the
   [adjustments listed below](#adjusting-the-skills-to-this-repository).

**"Planned" means it does not exist yet.** Never report a planned command or file
as run or present. Whoever adds one updates this file in the same commit.

## Purpose

Dino Dunk Academy is a joyful browser basketball game that teaches numbers and
spelling to children aged 6 to 9. It is designed first for girls who love
basketball. The player joins a dino basketball academy in Toronto and wins games
by solving number and spelling plays.

The primary player is a 6-year-old who is only starting to read. Alone, with no
typing, account, setup or reading, she must score her first basket in at most two
taps and under 10 seconds. Children of 7 to 9 need real challenge, and a parent
wants to see progress and change settings.

Read the [project brief](docs/project-brief.md) in full before any product work.
It holds the league content table, the seven parts of the first version and the
success measures. This file only summarizes it.

## Current state and structure

The repository holds documentation, skills and the issues viewer. There is no game
code, build, linter, Git hook or CI workflow yet.

| Path | Contents |
| --- | --- |
| [docs/project-brief.md](docs/project-brief.md) | The owner's brief |
| [docs/designs.md](docs/designs.md) | Index of the Magic Patterns designs: pages, dialogs, notifications, states, coverage and gaps |
| [docs/design-rounds/](docs/design-rounds/scoreboard.md) | The score, review and pictures of each design round |
| [docs/art/](docs/art/README.md) | Rendered key art, cut-outs, their scripts and the pictures still missing |
| [docs/research/design-benchmark.md](docs/research/design-benchmark.md) | Similar apps compared, the 100-point design rubric and the tenfold measures |
| [docs/assets/](docs/assets/) | The template's `bozza` logos. Nothing uses them |
| [docs/specs/L1.md](docs/specs/L1.md) | High-level requirements, status, assumptions, uncertain requirements and curriculum check |
| [docs/specs/L2.md](docs/specs/L2.md) | Detailed requirements, acceptance criteria and brief coverage |
| [docs/journeys.md](docs/journeys.md) | User journeys, most valuable first, with fixed estimates and completion |
| [docs/estimates/](docs/estimates/README.md) | Effort and completion for each design, and the roadmap |
| [docs/issues/](docs/issues/README.md) | Numbered issues, their index and template |
| [tools/issues-viewer/](tools/issues-viewer/) | The local issues viewer and its tests |
| [package.json](package.json) | npm commands and development dependencies |
| [docs/detailed-designs/](docs/detailed-designs/README.md) | Architecture, feature designs, build order and requirement coverage |
| [.agents/skills/](.agents/skills/) | Skills for Codex and other agents |
| [.claude/skills/](.claude/skills/) | The same skills for Claude Code |
| [README.md](README.md) | Public overview, quick start, checks and contribution steps |
| [LICENSE](LICENSE) | MIT License, from the template and covering its skills |

Planned documentation, at the paths the skills use:

| Planned path | Contents |
| --- | --- |
| `docs/mocks/`, `docs/design-system/` | HTML mocks, design tokens and components |
| `docs/definition-of-done.md` | The checklist the skills link to |

The designs choose `vite-react-ssg` 0.9.3 as the static generator. They also set the
[folder layout](docs/detailed-designs/README.md#technology-and-folders), exact
versions and test doubles. Follow them, and update a design in the same commit when
the code needs to differ. None of these application folders exists yet.

## Setup

Working today:

```sh
git clone https://github.com/QuinntyneBrown/dino-dunk-academy.git
cd dino-dunk-academy
npm ci
npx playwright install chromium
```

Use Node.js 24 or later, as `package.json` requires. Only the tests need the two
install commands; `npm run issues` works without them.

## Build, test and run commands

| Command | What it does |
| --- | --- |
| `npm ci` | Install the locked dependencies |
| `npm test` | Run every required check. It must pass before each push. Add new suites to it |
| `npm run test:issues-viewer` | Run only the issues viewer's tests |
| `npm run issues` | Browse `docs/issues/` at `http://127.0.0.1:4321`. `PORT` changes the port |

**Planned:** `npm run build` must build the complete static game with one command.

Also planned: a double-click launcher for Windows and one for macOS. Each opens
the built game in the default browser with no developer tools running.

If the design picks another name for the build, change it here. Add the
development, lint, type-check, unit and single-test commands here when they exist.

Also check a documentation change by running `git diff --check`, confirming
that every path and link you wrote exists, and running the pointer check above if
you touched an agent file.

## Technology constraints

These come from the brief and are not open to change:

- React 18 (`react` and `react-dom` 18.x) with TypeScript. No Angular or other
  framework. Pin a static generator version that supports React 18.
- Fully static output: every route is prerendered at build time and hydrates in
  the browser. No server code, API, database or backend project of any kind.
- The build works from a domain root or a subfolder on any static host, and works
  offline after the first load.
- Do not deploy the site publicly in this project.
- While playing: no accounts, ads, analytics, tracking, chat or requests to other
  servers. External links are allowed only in the parent corner.
- Store progress only in the browser, save it automatically and never ask for a
  real name. Handle missing or corrupt storage.
- 60 frames per second on an ordinary laptop or tablet, interactive within 3
  seconds, and an initial download under 2 MB. Load other audio and art as needed.

## Conventions

### Content

- Keep all words, sentences, problem settings, characters and interface text in
  typed, schema-validated content files. Read them at build time through one small
  content-source interface, so a later CMS can replace the files without changes
  to game code. Never hard-code this text in components.
- Use Canadian spelling. Check learning content against the published Ontario
  curriculum expectations for grades 1 to 4.
- Each league needs at least 150 spelling words, each with a working voice clip
  and a short example sentence.
- Every generated question has exactly one correct answer and plausible wrong
  choices.
- Bundle voice clips in the build. Use a voice source whose licence allows
  redistribution and record that licence. Browser speech is only a fallback.

### Play and learning

- Every answer causes basketball action. It must never feel like a worksheet.
- Never punish: no failure screen, lost progress, shaming or pressure. A miss gets
  a kind animation, a hint, another try and then a shown solution.
- Several quick successes raise the difficulty. Two misses lower it and offer a
  hint. Aim for about 80% success, and bring missed items back later.
- Timers are optional, and off in the Rookie league.
- Reading is never required in Rookie. Speak everything needed to play, and make
  every instruction replayable.

### Interface and accessibility

- **Art:** rendered 3D art of film quality. Never characters or scenery made from hand-coded SVG or basic shapes. Start
  from the key art in [docs/art](docs/art/README.md). See "Art quality" in the [brief](docs/project-brief.md).
- Simple first, deeper on request. Each first layer has one focal point, one main
  action and at most two choices besides the answers or letters of a play.
  Reveal the rest one tap deeper, with one tap back. Follow the brief's "Simple
  first, deeper on request" section and [L2-070](docs/specs/L2.md#l2-070-reveal-one-layer-at-a-time)
  in every design, mock, screen and review. If it feels busy, take something away.
- No captions unless absolutely needed, and one thing happening at a time. Speech
  captions are off by default; they appear when a parent turns them on or the voice
  cannot be heard.
- No filler. Every word, picture, number and control must help the player play,
  understand or choose something right now. Otherwise remove it. Leave empty space
  empty.
- Meet WCAG 2.2 AA. Support reduced motion and optional captions for speech. Never rely on
  colour alone, and never flash.
- Play controls are at least 64 px. Support tap or drag, mouse, touch and
  keyboard, with one clear action at a time.
- Support phone, tablet and laptop, in portrait and landscape.
- Provide a light "Home Court" theme and a dark "Night Game" theme.

### Artwork and references

- Use original artwork, names and marks only. Do not use official Raptors or NBA
  logos, wordmarks, jerseys, mascot, player names, likenesses, broadcast audio or
  photos, and do not imply endorsement.
- Girl heroes lead the team, with varied skin tones, hair, abilities and play
  styles.
- [RIMLIGHT](https://github.com/QuinntyneBrown/RIMLIGHT) is a reference for feel
  only. Do not copy its code or assets unless its licence notices allow it. It had
  no repository licence when last checked, so assume copying is not allowed.

### Code and repository

- Build the simplest thing that meets the requirement. Change only what the task
  needs, and note unrelated problems instead of fixing them.
- Keep the learning engine (answers, adaptation, review and content validity)
  separate from the interface so unit tests can cover it directly.
- This repository is public. Never commit secrets, personal information or
  temporary files.

## Deferred work

These are not in this version. Do not build, choose or prepare tooling for them:
a CMS, accounts, online play, purchases, native apps, languages other than English
and public hosting. Keep the whole scope to about 20 implementation issues.

## Issue tracking

Issues are numbered Markdown files in `docs/issues/`. **Do not use
GitHub Issues.** Every software change needs an issue.

- Follow [docs/issues/README.md](docs/issues/README.md), which holds the index, and
  copy [TEMPLATE.md](docs/issues/TEMPLATE.md). Browse with `npm run issues`.
- Name files `NNN-short-slug.md`, starting at `001`. Never reuse a number.
- Give the issue one status line, with fields separated by ` · `:
  `**Status:** Open · **Type:** Slice · **Journey:** J01 · **Effort:** 1 day · **Depends on:** none`.
  Status is `Open`, `In progress` or `Completed`, and type is `Slice` or `Epic`.
  Depends on is `none` or issue numbers, such as `001, 002`. Do not start an issue
  that the viewer labels Blocked.
- Keep a slice to 3 days or less. Split anything larger, or make it an epic.

## Definition of done

Complete these steps in order. If one does not apply, write `N/A` and the reason
in the issue. Never skip a step silently.

1. **Requirements:** L1 and L2 entries added or updated, with acceptance criteria.
2. **Journeys:** `docs/journeys.md` updated at the start.
3. **Design (UI only):** every affected screen, dialog and state exists in Magic
   Patterns and is linked from the issue.
4. **HTML mocks (UI only):** every state, in both themes, on phone and desktop.
5. **Design system (UI only):** new or changed tokens and components documented.
6. **Detailed design:** written before the code.
7. **Acceptance tests:** each criterion has a test that failed for the right reason
   first and now passes. `npm test` is green.
8. **Close the loop:** requirement statuses, journeys, the issue and its epic are
   updated, and the work is pushed and verified on GitHub.

This section is the definition of done until `docs/definition-of-done.md` exists.
That file must then agree with it.

## Skills

Look through the skills before starting, and again whenever the scope changes.
Follow the whole of each one that applies, including its references, scripts and
checklists. If a required skill seems missing, search both skill folders first.

Each skill is at `.agents/skills/<name>/SKILL.md` and `.claude/skills/<name>/SKILL.md`.
Use the repository's own copy, even if your tool offers another with a similar
name. When you change a skill, make the same change in both folders.

| Skill | Use it to |
| --- | --- |
| [engineering-requirements](.agents/skills/engineering-requirements/SKILL.md) | Write L1 and L2 requirements |
| [writing-software-design-documents](.agents/skills/writing-software-design-documents/SKILL.md) | Write detailed designs with diagrams |
| [writing-html-mocks](.agents/skills/writing-html-mocks/SKILL.md) | Mock every screen and state before UI code |
| [extracting-design-systems](.agents/skills/extracting-design-systems/SKILL.md) | Turn mocks into tokens and components |
| [estimating-designs](.agents/skills/estimating-designs/SKILL.md) | Estimate effort and percent complete |
| [creating-issues-viewer](.agents/skills/creating-issues-viewer/SKILL.md) | Set up issue tracking and the viewer |
| [creating-issues](.agents/skills/creating-issues/SKILL.md) | File an issue |
| [implementing-issues](.agents/skills/implementing-issues/SKILL.md) | Implement an existing issue (**mandatory**) |
| [implementing-incrementally](.agents/skills/implementing-incrementally/SKILL.md) | Deliver in thin, tested slices (**mandatory**) |
| [creating-and-implementing-issues](.agents/skills/creating-and-implementing-issues/SKILL.md) | File an issue and build it in one go |
| [writing-feature-prompts](.agents/skills/writing-feature-prompts/SKILL.md) | Write a prompt for another agent to run |
| [creating-videos](.agents/skills/creating-videos/SKILL.md) | Make a narrated video |
| [grill-me](.agents/skills/grill-me/SKILL.md), [grilling](.agents/skills/grilling/SKILL.md) | Question the user to sharpen a plan |
| [time-bound-answers](.agents/skills/time-bound-answers/SKILL.md) | Answer within a word or time limit |
| [time-bound-requests](.agents/skills/time-bound-requests/SKILL.md) | Do a task within a time limit |
| [angular-developer](.agents/skills/angular-developer/SKILL.md), [angular-new-app](.agents/skills/angular-new-app/SKILL.md) | **Do not use.** This is a React project |

### Mandatory skills

- Anyone implementing a change **must** use both `implementing-issues` and
  `implementing-incrementally`, plus any skill that fits the technology. No React
  skill is included.
- Any skill a task says you must use is mandatory. Read the repository's copy
  before starting and follow all of it.

### Adjusting the skills to this repository

The skills describe other projects in places. Here:

- **Tests:** `implementing-incrementally` shows implementing before testing, plus
  database and API slices. Write the failing acceptance test first instead, and
  ignore the database and API examples.
- **Design file:** `implementing-issues` names the "Tutti Peer Network Branding"
  file in Magic Patterns. That is another product. Use the Dino Dunk Academy
  project linked in [docs/designs.md](docs/designs.md), and add each new design
  there.
- **Folders:** `frontend/projects/components` and the Angular file rules do not
  apply. Use the layout from the detailed design.
- **Issues viewer:** `tools/issues-viewer/` and `docs/issues/TEMPLATE.md` started as
  copies of the `creating-issues-viewer` assets and have changed since. Edit them
  directly, tests first, and do not copy the assets over them.
- **Versions and hooks:** there is no `VERSION` file, version-bumping hook or
  redeploying hook. Do not expect or add them because a skill mentions them.
- **Commits:** `creating-and-implementing-issues` asks for one commit per request.
  Push each tested slice instead, as described under [Delivery](#delivery).
- **Requirements:** `engineering-requirements` assumes sign-in and server concerns.
  Leave those out, but keep input, storage, privacy and dependency safety.
- **Estimates:** `estimating-designs` assumes Next.js, Postgres and API routes. Use
  this project's design and code layout as the evidence. An estimate never changes
  once written, whatever a skill says; only the completion does. Each design's days
  are shared among the journeys, so both totals match.
- **Journey codes:** `J01` in an issue means the first row of
  [docs/journeys.md](docs/journeys.md). If rows move, update the codes in the issues.
- **Missing references:** `implementing-incrementally` mentions
  `git-workflow-and-versioning`, `test-driven-development` and
  `../../references/definition-of-done.md`. None is in this repository. Use this
  file instead.
- **Time limits:** a time limit never removes a mandatory test or delivery check.

## Mandatory test rules

These override any conflicting skill or repository text.

### Acceptance tests first, for every slice

1. Map each acceptance criterion to an executable acceptance test. Name the L2
   requirement it covers in a comment.
2. Run the test before writing production code. Confirm it fails because the
   behaviour is missing, not because of setup. Resolve an unexpected pass or error
   first.
3. Make the smallest change that passes, then run it again.
4. Refactor, then run the regression checks.

### Web end-to-end tests

- Write all of them with Playwright and the Page Object Model.
- They **never** start or call a backend. Run only the frontend, and mock every API
  call with Playwright's Mock API (`page.route`).
- Run every journey against the static build. This game has no API, so a journey
  must also show that play sends no request to another server.
- Keep locators and actions in reusable page and component objects. Keep
  assertions about visible outcomes in the specs.
- Include a first-basket test that uses only taps.

### Unit and backend tests

- Cover the learning engine with unit tests: answers, adaptation, review and
  content validity.
- Backend tests **never** use a database of any kind; they mock data access. The
  brief forbids a backend, so this applies only if that ever changes.

### All tests

- Cover success, failure and recovery, such as missing or corrupt saved progress.
- No fixed sleeps, skipped tests or weakened assertions.
- Report each criterion, its test path, the commands, the failing and passing
  results, and the regression evidence. Explain any criterion that is not tested in
  a browser.

## Delivery

The repository is <https://github.com/QuinntyneBrown/dino-dunk-academy> and the
target branch is `main`. Push straight to `main`; do not open branches or pull
requests unless the user asks.

**Before editing**

1. Confirm the GitHub owner, repository, branch and your Git identity.
2. Run `git fetch origin`, then confirm push access with
   `git push --dry-run origin refs/remotes/origin/main:refs/heads/main`.
3. If the checkout is clean and behind, run
   `git merge --ff-only refs/remotes/origin/main`. Keep any uncommitted work: it
   may belong to someone else.

**While working**

- Push each tested, coherent change before starting the next independent one, and
  before handing off. Check for unpushed work at least every 15 minutes. If you
  hold something back, record why.
- Stage only your task's changes. Never publish an empty or broken commit.
- Start the message with the issue number, `NNN: <title>`. Without an issue, such
  as a documentation-only task, use a short imperative sentence.

**For every push**

1. Fetch, and rebase your own commits on the latest `origin/main`.
2. Review the outgoing commits for secrets, temporary files and unrelated work.
3. Run the required checks on that exact revision, and again after integrating
   anyone else's changes. Fix failures first.
4. Push normally. Never force-push, reset away work or bypass hooks or protections.
5. Fetch again and confirm that `origin/main` equals or contains your full commit
   ID.

Do not deploy. Leave `TUTTI_NO_DEPLOY=1` as it is when it is set.

**When reporting**, give the commit ID, the checks and their results, the skills
used and any step that did not apply, with the reason. List verified results
separately from outstanding gaps, and never claim something you did not verify.
