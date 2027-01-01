# Recover from errors

## Overview

A missing file, a fault in the code or a wrong address never leaves a child stuck. She hears a friendly line and has one clear way back to play. An adult can read enough detail to report the problem, and nothing is sent.

A *stand-in* is a simple replacement for a file that did not load. A *fault code* is a short name for a kind of failure, such as `ASSET-404`. It holds nothing about the child.

## Description

### Components

- **`FetchAssetLoader`** — tries each file three times.
- **`StandIn`** — drawn court, character, picture or silent sound.
- **`NotReadyScene`** — friendly character who offers an activity that is ready.
- **`PlayErrorBoundary`** — React boundary around each activity.
- **`RecoveryScene`** — one large control that returns to the map.
- **`errorLoopGuard`** — counts errors in `sessionStorage` and prevents a loop.
- **`404.html`** — page that works without any other file.
- **`FaultLog`** — port that keeps the last 20 faults.
- **`isAnswerable`** — guard that skips an item without exactly one correct answer.

### Interfaces

```ts
interface FaultLog { add(code: FaultCode, screen: RouteId): void; list(): readonly Fault[]; clear(): void }
interface Fault { at: string; screen: RouteId; release: string; code: FaultCode }
type FaultCode = 'ASSET-404' | 'ASSET-TIMEOUT' | 'ASSET-DECODE' | 'VOICE-FALLBACK' | 'CONTENT-ITEM'
  | 'CODE-RENDER' | 'CODE-ASYNC' | 'STORE-BLOCKED' | 'STORE-DAMAGED' | 'OFFLINE-SPACE';
function nextRecovery(errors: number[], now: number): 'map' | 'opening';
```

### Loading limits

| Step | Time |
| --- | ---: |
| Each of three attempts | At most 2.5 s |
| Pauses between attempts | 0.25 s, then 0.5 s |
| Longest wait before a stand-in or `NotReadyScene` | 8.25 s, inside the 10 s limit |

Voice clips keep their own 2 s limit, as [L2-036](../../experience/speak-and-sound/README.md) requires, while later attempts continue.

### Recovery rules

- `PlayErrorBoundary` catches rendering errors. `window` handlers for `error` and `unhandledrejection` catch the rest and show the same scene.
- The last committed save is untouched, because a play commits only when complete.
- A second error within 10 s of returning leads to the opening screen in place of the map.
- After two errors with the same resume point, the resume point is cleared and rewards stay.
- The voice and picture of `RecoveryScene` are part of the first-shot pack, so they are already loaded.

### The not-found page

A host can serve `404.html` at any depth, so its relative links may be wrong. Its styles and picture are inline. A small script, allowed by hash, walks up the folders of the address. It requests `release.json` in each and points the control at the first one that names this game. Without JavaScript the control leads to the folder of the current address.

### Data

The fault list is stored apart from the save, so a damaged save does not hide it. A fault holds time, screen, release and code only.

### Failure handling

If `FaultLog` cannot write, it keeps the list in memory. If the clipboard is refused, `GameInfoSection` selects the text and asks the parent to copy it.

### Security

Error messages and stack traces are not stored, because they could hold saved values. Copied text comes from the fields above and leaves the device only if the parent shares it.

### Test design

`FailureInjector` is a test fixture that uses `page.route` to abort, delay or corrupt files by group. Code errors come from fixture content that the real code rejects, or from a browser function replaced in an init script, so the shipped game has no test switch. `RecoveryScenePage` exposes `goBack()`. `NotFoundPage` exposes `returnToGame()`. Each spec ends with a completed play, which proves recovery.

### Dependencies

[Save and resume](../save-and-resume/README.md), [offline](../play-offline/README.md) and the [parent corner](../../play/open-parent-corner/README.md), which shows the list.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-064`](../../../specs/L2.md#l2-064-keep-playing-when-a-file-fails) | [`L1-019`](../../../specs/L1.md#l1-019-error-handling) | A missing or slow file must not stop the child. |
| [`L2-065`](../../../specs/L2.md#l2-065-recover-from-code-errors-and-wrong-addresses) | [`L1-019`](../../../specs/L1.md#l1-019-error-handling) | An unexpected error must lead back to play in one tap. |
| [`L2-066`](../../../specs/L2.md#l2-066-help-an-adult-report-a-problem) | [`L1-019`](../../../specs/L1.md#l1-019-error-handling) | Faults must be diagnosable without sending anything from the device. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-064 AC1 | `unit/asset-loader.test.ts`, `e2e/file-failure.spec.ts` | One image, one sound and one data file that always fail | The child reaches each | Three requests are made, a stand-in shows and the activity completes |
| L2-064 AC2 | `e2e/file-failure.spec.ts` | Every file of one activity fails | The child chooses it | Within 10 s a friendly character offers another activity, which opens |
| L2-064 AC3 | `e2e/file-failure.spec.ts` | The same failure, then a working connection | The activity is chosen again | It loads without a page reload |
| L2-064 AC4 | `content/kind-words.test.ts`, `e2e/file-failure.spec.ts` | Each failure message | Speech, and the caption with voice volume at zero, are read | No technical word or code appears |
| L2-065 AC1 | `e2e/code-error.spec.ts` | An error inside each activity | It occurs | The save is unchanged, and one large control with picture and voice returns to the map |
| L2-065 AC2 | `unit/next-recovery.test.ts`, `e2e/code-error.spec.ts` | An error that repeats at once | The child tries to return | The opening screen shows, and the next tap plays |
| L2-065 AC3 | `e2e/not-found.spec.ts` | `StaticServer` at `/` and `/games/dino/` | `/nope` and `/nope/deeper/x` are opened in each | One large control returns to the game |
| L2-065 AC4 | `unit/answerable-guard.test.ts`, `e2e/file-failure.spec.ts` | A fixture chunk with an item of two correct answers | It would be next | Another item shows and `CONTENT-ITEM` is recorded |
| L2-066 AC1 | `e2e/parent-info.spec.ts` | A session with 25 faults | Game information opens | Release, build date, storage state, offline state and the newest 20 faults show |
| L2-066 AC2 | `unit/fault-log.test.ts`, `e2e/parent-info.spec.ts` | A fault during a play | It is recorded | It holds time, screen, release and code only |
| L2-066 AC3 | `e2e/parent-info.spec.ts` | The information section | Copy is chosen, and then again with the clipboard refused | The clipboard holds the details, no request is sent, and the refused case offers selected text |
| L2-066 AC4 | `e2e/console-clean.spec.ts` | Every journey in its normal form | It runs | The console shows no errors |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Faults stay on the device until a parent chooses to copy them.

![Containers](diagrams/c4-container.png)

### Components

Files, code and content each have one guard, and all report to `FaultLog`.

![Components](diagrams/c4-component.png)

### Class structure

A `Fault` has no field that could hold an answer or saved progress.

![Class structure](diagrams/class-structure.png)

### Behaviour: a file fails

The child waits at most 8.25 s and always receives something to play.

![Behaviour: a file fails](diagrams/sequence-file-failure.png)

### Behaviour: an unexpected error

A repeated error changes the destination, so there is no loop.

![Behaviour: an unexpected error](diagrams/sequence-code-error.png)
