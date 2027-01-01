# Adapt the level and bring missed items back

## Overview

The learning engine decides which question or word a child meets next. It keeps her at about 80% first-try success and brings missed items back until she knows them. The child never sees the engine, its measures or a drop in level.

Terms used here:

- **track** — numbers or spelling, each with its own level
- **level** — step from 1 to 12, three in each league
- **quick answer** — first-try success inside the time limit for its track
- **review entry** — missed item with a date or item count at which it returns
- **game day** — counter that grows by calendar days and never goes backward

The engine is pure TypeScript in `src/engine/`. It takes the learner's state, the content, a clock reading and a random source, and returns new state. It imports no React, browser or storage code, so unit tests cover it directly.

## Description

### Components

- **`LearningEngine`** — the only entry point for play code. `next` selects an item and `record` applies its outcome.
- **`adaptLevel`** — applies the rise and drop rules to one `TrackState`.
- **`ReviewScheduler`** — adds, orders and retires review entries.
- **`ItemSelector`** — chooses between a due review entry and a fresh item, then applies the repeat rules of [L2-032](../bank-curriculum-content/README.md).
- **`GameCalendar`** — converts a wall date to a game day.
- **`SimulatedChild`** — test-only model with an ability and a speed.
- **`content/adaptation.json`** — every threshold below, validated by `AdaptationSchema`.

### Interfaces

```ts
interface LearningEngine {
  next(state: LearnerState, track: TrackId, at: Moment): Selection;
  record(state: LearnerState, outcome: ItemOutcome, at: Moment): LearnerState;
}
interface Moment { epochMs: number; localDate: string }        // passed in, never read
interface ItemOutcome {
  track: TrackId; itemKey: string; skillId: string; level: Level;
  misses: 0 | 1 | 2; hintUsed: boolean; activeMs: number; letters?: number;
}
interface TrackState {
  level: Level; quickRun: number; cleanRun: number; missRun: number;
  placing: boolean; offerHint: boolean; itemsServed: number; reviewsServed: number;
}
```

`next` derives its random source from a hash of the track and the number of items served. The same save therefore produces the same next item, and no random identifier is stored.

### Level rules

| Event | Effect on the track |
| --- | --- |
| First-try success, quick | `quickRun` and `cleanRun` grow by 1; `missRun` becomes 0 |
| First-try success, not quick | `cleanRun` grows by 1; `quickRun` and `missRun` become 0 |
| `quickRun` reaches 5, or `cleanRun` reaches 8 | Level rises by 1; all runs restart |
| `placing` is true and `quickRun` reaches 3 | Level rises by 1; all runs restart; `placing` stays true |
| Each miss | `missRun` grows by 1; `quickRun` and `cleanRun` become 0; `placing` becomes false |
| `missRun` reaches 2 | Level drops by 1 after the item; runs restart; `offerHint` becomes true |
| Hint used without a miss | `quickRun` and `cleanRun` become 0; `missRun` is unchanged |

Levels clamp to 1 and 12. A rise from level 3, 6 or 9 enters the next league, and a drop from level 4, 7 or 10 enters the league below. A quick answer takes at most 12 000 ms, or 5 000 ms for each letter of a word. The session supplies `activeMs`, which stops while the game is paused or a prompt replays.

### Review rules

| Stage | Returns | On first-try success | On another miss |
| --- | --- | --- | --- |
| 0 | After 4 to 8 other items on the track, or first in the next session | Stage 1 | Stage 0 |
| 1 | 1 game day later | Stage 2 | Stage 0 |
| 2 | 3 game days later | Stage 3 | Stage 0 |
| 3 | 7 game days later | Leaves review | Stage 0 |

A completion that needed a hint but had no miss keeps its stage and returns the next game day. The stage 0 gap is chosen from 4 to 8 by the derived random source.

Before item `n` of a session, reviews served stay at or below `floor(0.3 × max(10, n))`. Stage 0 entries whose gap has passed take the first free review slot. Dated entries follow, oldest due game day first.

### Data

`LearnerState` holds both `TrackState` records, the review entries, the recently seen items and the per-skill results. [Save and resume](../../platform/save-and-resume/README.md) stores it as part of the save.

`GameCalendar` stores `gameDay` and `lastLocalDate`. A later date advances `gameDay` by the difference, up to 30. An earlier date advances it by 0 and becomes the new `lastLocalDate`. Entries are never deleted by a date change.

### Failure handling

- A review entry whose item no longer exists in the content is dropped when the save loads, and the rest remain.
- An item that fails `isAnswerable` is skipped, and `next` tries the next candidate. After 20 failed candidates it returns the first valid item in the league.
- A child who misses almost every item creates more stage 0 entries than the 30% limit admits. The limit wins, and each late entry keeps its place in the queue. The [design index](../../README.md#specification-tensions) records this tension.

### Security

State comes from storage that the engine does not trust. The save schema bounds every number before the engine sees it, so the engine receives only levels from 1 to 12 and known identifiers.

### Test design

Unit tests pass a fixed `Moment` and an in-memory content source. No test reads the real clock. The simulation runs 16 children, four abilities by four speeds, for 2 000 items each. Ability sets the success probability at the child's own level and a fixed fall for each level above it, as in the L1 evidence. Seeds are fixed, so a failure reproduces.

### Dependencies

[Content files](../../platform/validate-content/README.md) supply items and thresholds. [Help after a miss](../help-after-miss/README.md) supplies outcomes. The simulation needs the real generators from [curriculum content](../bank-curriculum-content/README.md).

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-024`](../../../specs/L2.md#l2-024-adapt-the-level) | [`L1-008`](../../../specs/L1.md#l1-008-adaptive-and-kind-learning) | The learning engine must move each track up or down through its 12 levels, within and across leagues. |
| [`L2-025`](../../../specs/L2.md#l2-025-bring-missed-items-back) | [`L1-008`](../../../specs/L1.md#l1-008-adaptive-and-kind-learning) | Missed items must return through spaced review until the child knows them. |
| [`L2-026`](../../../specs/L2.md#l2-026-aim-for-about-80-success) | [`L1-008`](../../../specs/L1.md#l1-008-adaptive-and-kind-learning) | The difficulty rules must keep different children near 80% first-try success. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-024 AC1 | `unit/adapt-level.test.ts` | A track at level 4 | Five quick successes are recorded, then in a second case eight slow ones | The level is 5 in both cases and both runs are 0; after four quick or seven slow it is still 4 |
| L2-024 AC2 | `unit/adapt-level.test.ts`, `e2e/number-dunk.spec.ts` | A track at level 5 | Two misses are recorded with no first-try success between them, on one item and across two | The level is 4 only after the item completes, and the next item opens with a hint offered |
| L2-024 AC3 | `unit/adapt-level.test.ts` | A new learner, and one whose starting league was just chosen | Three quick successes are recorded before any miss; then a miss and three more | The level rises after the first three and not after the later three |
| L2-024 AC4 | `unit/adapt-level.test.ts` | Tracks at levels 3, 6, 9 and at 4, 7, 10 | The rise rule or the drop rule is met | The league changes to the next or the one below |
| L2-024 AC5 | `unit/adapt-level.test.ts` | Tracks at levels 1 and 12 | The drop or rise rule is met | The level is unchanged and the runs restart |
| L2-024 AC6 | `unit/adapt-level.test.ts`, `unit/active-time.test.ts` | Answers at 12 000 and 12 001 ms, and a four-letter word at 20 000 and 20 001 ms | Outcomes are recorded, with a 30 s pause and a replay inside one of them | Only the answers at the limit or below are quick, and paused time is excluded |
| L2-024 AC7 | `unit/adapt-level.test.ts`, `e2e/number-dunk.spec.ts` | A number track one miss from a drop | The child misses twice and completes the play | No text, caption or speech mentions a level, and the spelling track is identical before and after |
| L2-025 AC1 | `unit/review-scheduler.test.ts`, `e2e/number-dunk.spec.ts` | An item is missed | Play continues on the track; in a second case the session ends after two items | The item returns after four to eight others, or first in the next session |
| L2-025 AC2 | `unit/review-scheduler.test.ts` | A stage 0 entry | It is a first-try success on each return | It is due 1, then 3, then 7 game days later, and is then absent |
| L2-025 AC3 | `unit/review-scheduler.test.ts` | An entry at each of stages 1 to 3 | It is missed again | It returns to stage 0 |
| L2-025 AC4 | `unit/review-scheduler.test.ts` | 40 due entries with different dates | Sessions of 10, 14, 25 and 60 items are played | Reviews are at most 30% of each, in order of due day |
| L2-025 AC5 | `unit/game-calendar.test.ts` | Entries at every stage | The date moves back 400 days, then forward 4 000 | Every entry still exists, and a session stays within 30% |
| L2-026 AC1 | `unit/success-simulation.test.ts` | 16 seeded children and the real content | Each completes 2 000 items | Mean first-try success after item 200 is from 75% to 85% |
| L2-026 AC2 | `unit/success-simulation.test.ts` | The same run | Each child is checked alone | Each is from 70% to 90%, except a child held at level 1 or 12 |
| L2-026 AC3 | `unit/success-simulation.test.ts` | A child who knows every item through level 9 and answers quickly | She starts in Rookie | She reaches level 10 within 40 items on each track |
| L2-026 AC4 | `unit/success-simulation.test.ts` | `adaptation.json` changed in memory to rise after two quick answers | The same simulation runs | It fails the limits, which proves that the test guards the settings |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

The engine runs inside the game app. Its thresholds arrive as content, and its state leaves through the progress store.

![Containers](diagrams/c4-container.png)

### Components

Play sessions call `LearningEngine`, which delegates each rule to one pure module.

![Components](diagrams/c4-component.png)

### Class structure

`LearnerState` owns one `TrackState` for each track and any number of `ReviewEntry` records.

![Class structure](diagrams/class-structure.png)

### Behaviour: record an outcome

The engine returns one new state that holds the level change and the review entry together, so a save never holds half of an outcome.

![Behaviour: record an outcome](diagrams/sequence-record-outcome.png)

### Behaviour: select the next item

Review items come first only while the 30% limit leaves a slot.

![Behaviour: select the next item](diagrams/sequence-select-item.png)
