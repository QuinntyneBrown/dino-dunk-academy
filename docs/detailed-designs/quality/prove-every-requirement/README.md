# Prove every requirement

## Overview

Automated tests prove the learning rules and each journey, and one command runs all required checks. This feature defines the test suites, shared test objects and network rules that the other designs use.

An *acceptance test* is the executable form of one criterion. It is written first and seen to fail because the behaviour is missing. A *page object* holds the locators and actions of one screen. A *component object* does the same for a shared part, such as the caption bar.

## Description

### Suites

| Path under `tests/` | Runs in | Proves |
| --- | --- | --- |
| `unit/` | Vitest, Node | Engine, reducers, ports with in-memory versions |
| `content/` | Vitest, Node | Every content record, clip and generator |
| `build/` | Vitest, Node | `dist/`, configuration, launcher, repository rules |
| `e2e/` | Playwright | Journeys and visible behaviour on the static build |
| `perf/` | Playwright, Chromium | Load, size, frames and memory |
| `docs/reviews/` | A person | Criteria that need judgment or a device |

### Components

- **`tests/e2e/pages/`** — one page object for each route: `TipOffPage`, `ChooseTeamPage`, `SeasonMapPage`, `NumberDunkPage`, `SpellAndScorePage`, `BigGamePage`, `LockerRoomPage`, `AdultGatePage`, `ParentPage` and `NotFoundPage`.
- **`tests/e2e/components/`** — `PlayChromeComponent`, `CaptionBarComponent`, `CourtStageComponent`, `HintLayer`, `LayerComponent`, `ScoreboardComponent`, `ResetDialog` and `RecoverySceneComponent`.
- **`tests/e2e/fixtures.ts`** — extended Playwright `test` with the page objects, `NetworkGuard`, `AudioProbe`, `BrowserApiProbe`, `FailureInjector` and a console check.
- **`tests/support/`** — `SaveBuilder`, `BrokenSaves`, `TestPlayer`, `InputDriver`, `expectedItem`, `SimulatedChild`, `independentSolver` and `InMemoryContentSource`.
- **`tests/support/static-server.mjs`** — serves `dist/` at chosen folders. It is not a backend: it has no route, logic or data.
- **`scripts/check-traceability.mjs`** — lists each L2 criterion without a test.
- **`scripts/test.mjs`** — runs every check and prints one summary.

### Interfaces

```ts
abstract class GamePage {
  constructor(protected page: Page, readonly input: InputDriver) {}
  abstract open(save?: Save): Promise<void>;
  readonly captions: CaptionBarComponent; readonly chrome: PlayChromeComponent;
}
interface InputDriver { activate(target: Locator): Promise<void> }      // taps, mouse or keyboard
interface FailureInjector {
  abort(glob: string, times?: number): Promise<void>;
  corrupt(glob: string): Promise<void>;
  delay(glob: string, until: Promise<void>): Promise<void>;
  fulfil(glob: string, body: unknown): Promise<void>;
}
```

### Network rules

1. For the game, Playwright starts only `static-server.mjs`. No backend exists or is started. The issues viewer's own tests already mock its API with `page.route`.
2. `NetworkGuard` registers `page.route('**/*')` for each test. A request to another origin is aborted and fails the test.
3. The game has no API. Content chunks are its only data responses, and specs replace them with `page.route` and fixture JSON.
4. If an API call is ever added, `page.route` mocks it.
5. Service workers are blocked except in offline and update specs, because a worker can answer a request before `page.route` sees it.

### How a spec knows the answer

`SaveBuilder` writes a save before the page loads. The engine derives its choices from that save, so `expectedItem` runs the same engine in Node and returns the same item. Number specs also solve the visible question with `independentSolver`. The game has no test mode or hidden answer.

### Test data

| Fixture | Use |
| --- | --- |
| `saves/new`, `rookie`, `starter`, `all-star`, `champion`, `season-complete` | Journeys at each stage |
| `saves/mid-round`, `mid-match`, `yesterday` | Resume |
| `BrokenSaves` | Damaged, hostile, future and past formats |
| `content/small` | 12 words, 4 question types, one homophone and one word without a picture |
| `content/two-answers` | An invalid item for the run-time guard |

### Writing rules

- Each test title starts with its criterion, such as `L2-004 AC2`. The file header names its requirements.
- Assertions about visible results stay in specs. Page objects return locators and values and never assert.
- Time moves with `page.clock` or web-first assertions. Fixed waits, `skip`, `only`, `fixme` and retries are lint errors.
- Locators use roles and accessible names. `data-action` is read only to identify a court action.

### Journeys

| Journey | Success | Failure | Recovery |
| --- | --- | --- | --- |
| First basket | Two taps score | Voice and hero art fail | The shot still scores and the next visit works |
| Number Dunk | A round ends with stars | Two misses | The shown solution scores |
| Spell and Score | A word is completed | Wrong letters, failed clip | Guided letters; browser speech |
| Big Game | The team wins at the buzzer | A miss on every play | The result is still a win |
| Season map | The next court opens | Court art fails | A stand-in shows and the court opens |
| Locker room | An item is worn | One art layer fails | The choice stays and the art returns later |
| Parent corner | Settings change | Wrong gate answer; blocked reset | New question; plain instructions |
| Resume | The same play returns | A damaged slot | The good copy loads |
| Offline | Everything works unplugged | Network drops halfway | The download continues |

### One command

`npm test` runs the checks below. Groups A and B run their checks at the same time, limited to half of the processor cores. Group C needs the build. Group D runs beside A and B, and keeps the tests that `npm test` runs today.

| Group | Checks |
| --- | --- |
| A | Format with Prettier, lint with ESLint 9, types, secrets, unused files with Knip, traceability, documentation commands |
| B | Content tests by league, unit tests by folder, package audit |
| C | Build, then size and build tests, then browser tests, then performance tests alone |
| D | The existing `test:issues-viewer` command |

Performance tests run alone, because shared load would distort them. Every check runs even if an earlier one fails, except those that need a failed build. The summary names each failed check, its file or requirement and what was expected.

Separate commands run parts of it: `npm run test:unit`, `npm run test:content`, `npm run test:e2e`, `npm run test:perf`, `npm run lint` and `npm run types`.

### Data

Test results go to `test-results/`, which Git ignores. Reviews are Markdown files with date, reviewer role, release and result. They hold no personal data.

### Failure handling

A missing browser or `ffmpeg` fails its check with the command that installs it. No check is skipped. A review that is missing or older than the content it covers fails the traceability check at release, and is listed as open before it.

### Security

Fixtures hold no real child's data. Tests run with no credentials. Downloaded browsers come from the pinned Playwright version.

### Test design

The checks are tested too. Each rule has one planted violation in a temporary folder, and the test expects it to be found.

### Dependencies

`vitest` 5.1.2, `@vitest/coverage-v8` 5.1.2, `@playwright/test` 1.66.1, `@axe-core/playwright` 4.14.1, `eslint` 9.39.5, `typescript-eslint` 8.79.0, `eslint-plugin-react` 7.37.5, `eslint-plugin-react-hooks` 7.1.1, `eslint-plugin-jsx-a11y` 6.10.2, `prettier` 3.10.3, `cspell` 10.7.0, `secretlint` 15.5.0 and `knip` 6.59.0. ESLint stays at version 9, because `eslint-plugin-jsx-a11y` does not list version 10. All versions were read from the npm registry on 31 December 2026.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-067`](../../../specs/L2.md#l2-067-prove-the-learning-engine-with-unit-tests) | [`L1-020`](../../../specs/L1.md#l1-020-verification-and-maintainability) | The learning engine must be separate from the interface and fully tested. |
| [`L2-068`](../../../specs/L2.md#l2-068-prove-every-journey-in-the-browser) | [`L1-020`](../../../specs/L1.md#l1-020-verification-and-maintainability) | Playwright tests must cover every journey against the static build. |
| [`L2-069`](../../../specs/L2.md#l2-069-run-all-required-checks-with-one-command) | [`L1-020`](../../../specs/L1.md#l1-020-verification-and-maintainability) | One command must decide whether a change is ready to push. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-067 AC1 | `build/lint-rules.test.ts` | `src/engine/` and `src/play/`, plus planted imports and a `Date.now()` call | The import and global rules run | The source passes, and each planted React, browser, storage, time and random use fails |
| L2-067 AC2 | `build/traceability.test.ts` | L2-005, L2-024 to L2-026 and L2-030 to L2-032 | Test titles are collected | Every criterion that can be automated has a named test |
| L2-067 AC3 | `build/coverage.test.ts` | The unit run | Branch coverage of the engine is read | It is at least 95%, and a lower number fails the command |
| L2-067 AC4 | `content/word-bank.test.ts`, `unit/question-generators.test.ts`, `build/voice-in-build.test.ts` | The complete content | The checks run | Every word's audio and every generator is covered, and the counts equal the content's |
| L2-068 AC1 | `build/traceability.test.ts`, `e2e/journeys.spec.ts` | The journey table | The specs are listed and run | Each of the nine journeys has passing success, failure and recovery tests |
| L2-068 AC2 | `e2e/first-basket.spec.ts` | The first-basket spec | It runs | It uses `tap()` only, at most twice, and checks the 10 s limit |
| L2-068 AC3 | `build/lint-rules.test.ts` | The specs and page objects, plus planted violations | Lint runs | Locators are only in page objects, `expect` only in specs, and waits, skips and retries fail |
| L2-068 AC4 | `e2e/privacy.spec.ts`, `build/test-processes.test.ts` | A full browser run | Started processes and traffic are recorded | Only the static server runs, and a planted outside request fails its test |
| L2-068 AC5 | `build/traceability.test.ts` | Every test file, plus one without a header | The check runs | Each header names its requirements, and every L2 without a test is listed |
| L2-069 AC1 | `build/test-command.test.ts` | A clean clone after `npm ci`, and one planted failure for each check | `npm test` runs | All named checks run, and each planted failure gives a non-zero exit |
| L2-069 AC2 | `build/test-command.test.ts` | Each planted failure | The summary is read | It names the check, the file or requirement and the expectation |
| L2-069 AC3 | `build/documented-commands.test.ts` | `AGENTS.md` | Each command listed as working is run | It exists and passes |
| L2-069 AC4 | `build/traceability.test.ts` | `docs/issues/` | Issues and their links are counted | There are about 20 implementation issues, and every L2 is linked from at least one |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Tests use the same static files that a parent would open.

![Containers](diagrams/c4-container.png)

### Components

Specs assert, page objects act, and fixtures guard the network.

![Components](diagrams/c4-component.png)

### Class structure

Every page object extends `GamePage`, which takes an input driver. One journey therefore runs by taps, mouse or keyboard.

![Class structure](diagrams/class-structure.png)

### Behaviour: prove one criterion first

The test fails for the missing behaviour before any production code exists.

![Behaviour: prove one criterion first](diagrams/sequence-acceptance-test.png)

### Behaviour: run every check

Independent checks run at the same time. Performance runs alone.

![Behaviour: run every check](diagrams/sequence-one-command.png)
