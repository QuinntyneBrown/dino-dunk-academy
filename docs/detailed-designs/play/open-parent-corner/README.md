# Open the parent corner

## Overview

The *parent corner* is the adult part of the game. It shows progress by skill, changes settings, explains privacy and can reset everything. An *adult gate* keeps a young child from opening it by accident. The gate is a written multiplication beyond the game's own content. It is a deterrent and not a security control.

The corner follows the same layer rule as the rest of the game. It opens with a short summary, and each section opens its own detail.

## Description

### Components

- **`ParentScreen`** — route `parent.html`. It renders `AdultGate` until the gate is passed.
- **`AdultGate`** — question, keypad and keyboard entry.
- **`gateSession`** — in-memory state with the time of the last activity. It is never stored.
- **`ParentSummary`** — first layer: both current leagues and the items played this week. Progress is the main action, and settings and game information are the two choices. The map control leads back to the game.
- **`ProgressSection`**, **`SettingsSection`**, **`GameInfoSection`** — the second layers.
- **`progressReport`** — pure function that turns learner state into rows.
- **`ResetDialog`** — two-step confirmation with Cancel focused first.

### Interfaces

```ts
interface GateQuestion { a: number; b: number }              // 13 to 19, and 6 to 9
function isGateOpen(s: GateSession, now: number): boolean;   // false after 5 minutes away
interface SkillRow {
  skill: string; league: LeagueId; level: Level; items: number;
  firstTryShare: number | 'justStarted'; lastPlayed: string;
}
interface ProgressReport { skills: SkillRow[]; waitingWords: string[]; waitingFacts: string[] }
interface Settings {
  startingLeague: LeagueId; effects: Volume; music: Volume; voice: Volume;
  captions: boolean; reducedMotion: boolean | 'device'; timers: boolean;
  theme: 'home' | 'night' | 'device';
}
```

### Behaviour rules

- The gate question uses `Math.random`, because its value is neither stored nor part of learning.
- Leaving the screen, reloading, or five minutes without activity or with the page hidden closes the gate.
- A wrong answer shows a new question with no count of attempts.
- Captions are off for a new child. Settings say that captions appear by themselves when the voice cannot be heard, including at a voice volume of zero.
- A setting applies through `ProgressService` and every subscriber updates at once.
- A new starting league sets both tracks to its first level, sets `placing` to true and opens its first court. Rewards stay.
- A skill with fewer than five items shows "Just started" and no percentage.
- The share covers the last 20 items. The engine stores them as a list of outcomes for each skill.
- Waiting words and facts are the first ten review entries of each track, in due order.

### Data

The report is computed on opening and never stored. Reset removes both save slots, the settings, the fault log and the session markers for this copy of the game. The offline files stay, because they hold no progress. Other tabs receive the reset through `BroadcastChannel` and return to the opening screen.

### Failure handling

- If storage is blocked, the summary says that progress is not being saved.
- If a reset fails, `ResetDialog` says so and explains how to clear the site's data in the browser.
- If earlier progress could not be read, the summary says so once.

### Security

Gate entry accepts up to three digits. External links exist only in `GameInfoSection`, open with `rel="noopener noreferrer"` and sit behind the gate. The prerendered `parent.html` contains only the gate, so a direct request reveals no corner content.

### Test design

`AdultGatePage` exposes `readQuestion()`, `answer(n)` and `solve()`. `ParentPage` exposes `openSection(name)`, `skillRows()` and `setting(name)`. `ResetDialog` exposes `confirmTwice()` and `cancel()`. A seeded save holds known outcomes, and the spec compares each row with values that it computes independently. The recovery path makes `removeItem` throw through an init script.

### Dependencies

[Save and resume](../../platform/save-and-resume/README.md), [themes](../../experience/fit-devices-and-themes/README.md), [speech](../../experience/speak-and-sound/README.md), [offline state](../../platform/play-offline/README.md) and [fault log](../../platform/recover-from-errors/README.md).

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-020`](../../../specs/L2.md#l2-020-keep-children-out-with-an-adult-gate) | [`L1-007`](../../../specs/L1.md#l1-007-parent-corner) | The parent corner must open only after a simple task that is beyond the game's own content. |
| [`L2-021`](../../../specs/L2.md#l2-021-see-progress-by-skill) | [`L1-007`](../../../specs/L1.md#l1-007-parent-corner) | The parent corner must explain progress in plain words. |
| [`L2-022`](../../../specs/L2.md#l2-022-change-settings) | [`L1-007`](../../../specs/L1.md#l1-007-parent-corner) | A parent must control league, sound, voice, captions, motion, timers and theme. |
| [`L2-023`](../../../specs/L2.md#l2-023-reset-progress-safely) | [`L1-007`](../../../specs/L1.md#l1-007-parent-corner) | A parent must be able to erase everything, but not by accident. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-020 AC1 | `unit/adult-gate.test.ts`, `e2e/parent-gate.spec.ts` | The map's trail layer | The parent control is opened, in 1 000 unit seeds and one browser run | The question multiplies 13 to 19 by 6 to 9, and keypad and keyboard both enter digits |
| L2-020 AC2 | `e2e/parent-gate.spec.ts` | The gate | Three wrong answers are followed by the right one | Each wrong answer shows a new question with no delay, and the right one opens the summary |
| L2-020 AC3 | `e2e/parent-gate.spec.ts` | The gate opened from the trail | Back is chosen | The trail appears in its earlier state |
| L2-020 AC4 | `unit/adult-gate.test.ts`, `e2e/parent-gate.spec.ts` | An open parent corner | The adult leaves, reloads, or is away for 5 minutes on a controlled clock | The gate appears each time |
| L2-020 AC5 | `e2e/parent-gate.spec.ts` | No gate passed | `parent.html` is opened directly | Only the gate is in the page |
| L2-021 AC1 | `unit/progress-report.test.ts`, `e2e/parent-progress.spec.ts` | A seeded save with six skills | Progress opens | Each skill shows league, level, items, share of the last 20 and date |
| L2-021 AC2 | `unit/progress-report.test.ts`, `e2e/parent-progress.spec.ts` | 14 words and 12 facts in review | Progress opens | The first ten of each are listed |
| L2-021 AC3 | `unit/progress-report.test.ts`, `e2e/parent-progress.spec.ts` | Skills with four and five items | Progress opens | The first says "Just started" with no percentage, and the second shows one |
| L2-021 AC4 | `e2e/parent-progress.spec.ts` | No save | Progress opens | It says that progress will appear after the first game |
| L2-021 AC5 | `unit/progress-report.test.ts`, `e2e/parent-progress.spec.ts` | Seeded outcomes | Each row is compared with independent sums | Every number matches |
| L2-022 AC1 | `e2e/parent-settings.spec.ts` | The settings section | It opens | All ten controls are present with the listed choices |
| L2-022 AC2 | `e2e/parent-settings.spec.ts` | Each setting | It is changed and the game is reopened | The effect is visible or measured at once, and remains after reopening |
| L2-022 AC3 | `unit/settings.test.ts`, `e2e/parent-settings.spec.ts` | A Rookie save with rewards | Starter is chosen | Both tracks are at level 4, court 4 is open and every reward remains |
| L2-022 AC4 | `e2e/parent-settings.spec.ts` | Effects at zero, then voice at zero | The other is played | The other still has gain above zero, and captions appear while voice is at zero |
| L2-022 AC5 | `e2e/parent-settings.spec.ts` | Timers on and a Rookie item | It is played | No timer appears |
| L2-023 AC1 | `e2e/parent-reset.spec.ts` | Saved progress | Reset is chosen | The dialog lists what is erased, asks for a second confirmation and focuses Cancel |
| L2-023 AC2 | `e2e/parent-reset.spec.ts` | The dialog at each step | Cancel or Escape is pressed | Storage is byte for byte the same and focus returns to the reset control |
| L2-023 AC3 | `e2e/parent-reset.spec.ts` | Saved progress in two tabs | Reset is confirmed twice in one | No game key remains in storage, and both tabs show the first-visit opening screen |
| L2-023 AC4 | `e2e/parent-reset.spec.ts` | Storage that throws on removal | Reset is confirmed | The message says that it did not work and how to clear the site's data |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Every parent function works on the device. No data leaves it.

![Containers](diagrams/c4-container.png)

### Components

The gate wraps the whole corner, and each section loads only when opened.

![Components](diagrams/c4-component.png)

### Class structure

The report is derived from learner state and has no storage of its own.

![Class structure](diagrams/class-structure.png)

### Behaviour: pass the gate

The corner stays closed until the product is right, and closes again on absence.

![Behaviour: pass the gate](diagrams/sequence-open-corner.png)

### Behaviour: reset safely

Two confirmations protect the save, and a failure is reported in plain words.

![Behaviour: reset safely](diagrams/sequence-reset.png)
