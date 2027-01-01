# Help after a miss

## Overview

A miss is a wrong answer or a wrong letter. The game answers each one with help that ends in a successful basketball action. The steps follow one another, so the animation, hint and next try never compete. It never shows failure, removes a reward or applies time pressure.

Help has three steps. The first miss brings a kind animation and a hint. The second brings the shown solution. The child then plays the shown answer, and the hero still scores. A *timer* is an optional bonus clock that a parent can turn on. It never closes a play.

## Description

### Components

- **`itemAttempt`** — pure reducer in `src/play/item-attempt.ts`. It owns the phase of one open item.
- **`HintPresenter`** — shows the hint view for a number item or the needed letter for a word, and speaks it.
- **`SolutionPresenter`** — shows and explains the answer, then leaves it as the only highlighted choice.
- **`HintButton`** — the dino teammate on the court. A thought bubble is its picture cue. It opens the hint layer, so the only utility controls stay map and replay.
- **`IdlePrompter`** — repeats the instruction once after 15 s without input.
- **`BonusTimer`** — optional ring around the hoop. It is absent for levels 1 to 3.
- **`content/discouraging-words.json`** — words and phrases that child-facing content never contains.

### Interfaces

```ts
type Phase = 'open' | 'hinted' | 'solution' | 'done';
type AttemptEvent =
  | { type: 'answer'; value: string } | { type: 'hintRequested' }
  | { type: 'idle' } | { type: 'bonusTimeEnded' };
interface AttemptState {
  phase: Phase; misses: 0 | 1 | 2; hintUsed: boolean; bonusAvailable: boolean;
}
type AttemptEffect =
  | 'kindMiss' | 'showHint' | 'showSolution' | 'score' | 'repeatPrompt' | 'nudgeChoices';
function itemAttempt(s: AttemptState, e: AttemptEvent): [AttemptState, AttemptEffect[]];
```

| Phase | Correct | Wrong | Hint requested |
| --- | --- | --- | --- |
| `open` | `done`, first-try success | `hinted` | `hinted`, no miss |
| `hinted` | `done`, not first-try | `hinted` if no miss yet, otherwise `solution` | Hint repeats |
| `solution` | `done`, enters review | No effect; the shown answer stays highlighted | Solution repeats |

### Timing

| Event | Limit |
| --- | --- |
| First miss to open retry, with the hint shown and speech started | 5 s |
| No input before one repeat of the instruction | 15 s |
| Bonus window when timers are on | 20 s for numbers, 8 s a letter for spelling |

The bonus window is a working value in `content/problem-settings.json`.

### Data

The attempt lives in memory. Only its final `ItemOutcome` reaches the [learning engine](../adapt-and-review/README.md). An item abandoned half way records nothing.

### Failure handling

- If the hint picture fails to load, the spoken hint remains, and the retry stays open.
- If speech fails, the hint view and caption carry the help, as [L2-036](../../experience/speak-and-sound/README.md) requires.
- Input during an animation is ignored by the reducer's `done` phase, so a late tap never causes a second miss.

### Security

Answers are compared as values from a closed list of choices. Typed input is limited to single letters and digits.

### Test design

`tests/unit/item-attempt.test.ts` covers every cell of the phase table. Browser tests use `NumberDunkPage`, `SpellAndScorePage`, `HintLayer` and `CaptionBar`. A seeded save fixes the item, so the spec knows a wrong answer. `page.clock` moves the 15 s and bonus windows without waiting. The recovery path is a hint picture that fails through `page.route`, after which the play still completes.

### Dependencies

[Speech](../../experience/speak-and-sound/README.md), [basketball animation](../../experience/animate-basketball/README.md) and the hint views of [Number Dunk](../../play/solve-number-plays/README.md).

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-027`](../../../specs/L2.md#l2-027-help-after-a-miss) | [`L1-008`](../../../specs/L1.md#l1-008-adaptive-and-kind-learning) | Every miss must lead through kind help to a completed action. |
| [`L2-028`](../../../specs/L2.md#l2-028-never-punish) | [`L1-008`](../../../specs/L1.md#l1-008-adaptive-and-kind-learning) | The game must contain no failure, shame, pressure or lost progress. |
| [`L2-029`](../../../specs/L2.md#l2-029-keep-timers-optional) | [`L1-008`](../../../specs/L1.md#l1-008-adaptive-and-kind-learning) | Time must never decide whether a child can finish a play. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-027 AC1 | `unit/item-attempt.test.ts`, `e2e/help-after-miss.spec.ts` | A seeded item is open | A wrong answer is chosen | A kind animation plays, the hint is visible and spoken, and the same question accepts input within 5 s |
| L2-027 AC2 | `unit/item-attempt.test.ts`, `e2e/help-after-miss.spec.ts` | One miss on the item | A second wrong answer is chosen | The solution is visible, explained by voice and highlighted, and only choosing it completes the play |
| L2-027 AC3 | `unit/item-attempt.test.ts`, `e2e/help-after-miss.spec.ts` | The solution is shown | The child plays the shown answer | A basketball action succeeds, and the saved record holds a review entry for the item |
| L2-027 AC4 | `unit/item-attempt.test.ts`, `e2e/help-after-miss.spec.ts` | An open item | The dino teammate is tapped, then the correct answer is chosen | A hint appears, no miss is saved, and the item is not a first-try success |
| L2-027 AC5 | `unit/item-attempt.test.ts`, `e2e/help-after-miss.spec.ts` | An open item and a controlled clock | 15 s pass, then 60 s more | The instruction repeats exactly once and the choices move gently, or show a still outline in reduced motion |
| L2-028 AC1 | `unit/rewards-never-drop.test.ts`, `e2e/help-after-miss.spec.ts` | A save with stars, trophies, courts, items and stickers | 200 seeded wrong answers and a 90-day absence are applied | Every collection contains at least what it held before |
| L2-028 AC2 | `content/kind-words.test.ts` | All child-facing content | Each string is compared with `discouraging-words.json`, and a planted match is added in a second case | The real content has no match, and the planted one is reported with its file and entry |
| L2-028 AC3 | `e2e/help-after-miss.spec.ts`, `review/miss-animation.md` | A miss on each activity | The sound, animation and score are observed | The score is unchanged and the kind clip is the one requested; a dated review confirms no buzzer, red cross, sad character or lost life |
| L2-028 AC4 | `e2e/resume.spec.ts` | A save last played 30 days ago | The game opens | The greeting is the normal welcome, with no text or caption about days or streaks |
| L2-029 AC1 | `unit/settings.test.ts`, `e2e/parent-settings.spec.ts` | A new save in each league | Play starts | Timers are off and no timer element exists |
| L2-029 AC2 | `unit/bonus-timer.test.ts`, `e2e/parent-settings.spec.ts` | Timers on and a level 1 to 3 item | It is played in each activity | No timer appears |
| L2-029 AC3 | `unit/bonus-timer.test.ts`, `e2e/parent-settings.spec.ts` | Timers on and a level 4 item | The clock passes the bonus window | The item accepts the correct answer, no miss is saved, and only the speed bonus is absent |
| L2-029 AC4 | `e2e/number-dunk.spec.ts` | Timers off | A round is played | No text, caption or accessible name holds a clock, countdown or speed message |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Help runs in the game app and uses hint pictures and clips from the static files.

![Containers](diagrams/c4-container.png)

### Components

One reducer decides the phase, and presenters show its effects.

![Components](diagrams/c4-component.png)

### Class structure

`AttemptState` is immutable, and each event yields a new state and a list of effects.

![Class structure](diagrams/class-structure.png)

### Behaviour: two misses, then a shown solution

Both misses lead back to a playable state, and the last action is always a basket.

![Behaviour: two misses, then a shown solution](diagrams/sequence-two-misses.png)
