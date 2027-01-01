# Play a Big Game

## Overview

A *Big Game* is a match of ten plays against a friendly rival dino team. It lasts about three minutes, mixes number and spelling plays, and ends with a buzzer-beater that every child completes.

A *streak* is a run of first-try successes. Three in a row earn a *special*, a showy move with extra points. The child's team always finishes ahead, because the brief rules out a failure screen. Challenge comes from the plays themselves.

## Description

### Components

- **`BigGameScreen`** — route `big-game.html`. It shows the introduction, plays, finale and result.
- **`matchSession`** — pure reducer that owns plays, scores, streak and special.
- **`buildPlayOrder`** — pure function that orders number and spelling plays.
- **`rivalScore`** — pure function that returns the rival's score after each play.
- **`Scoreboard`** — numerals with a dino shape for each team.
- **`SpecialButton`** — appears only when a special is ready.
- **`MatchResult`** — celebration, then stars, then a new reward, then the next step. Each waits for the one before.

### Interfaces

```ts
interface MatchState {
  matchKey: string; order: TrackId[]; index: number; phase: MatchPhase;
  playerScore: number; rivalScore: number; streak: number;
  special: 'none' | 'ready' | 'armed'; firstTry: number; outcomes: ItemOutcome[];
}
type MatchPhase = 'intro' | 'play' | 'action' | 'finale' | 'result';
function matchSession(s: MatchState, e: MatchEvent): MatchState;
function buildPlayOrder(rng: Rng): TrackId[];
function rivalScore(playsDone: number, playerScore: number): number;
```

### Match rules

| Rule | Value |
| --- | --- |
| Plays | 10, of which 4 to 6 are number plays |
| Longest run of one kind | 2 |
| Points | 2 for a number play, 3 for a word, 2 extra for a special, 1 for a speed bonus |
| Special | Earned at a streak of 3; at most one is held; the streak then restarts |
| Stars | 3 for at least 8 first-try successes, 2 for 5 to 7, 1 for fewer |

`rivalScore` trails the player by a fixed gap after each of plays one to nine: 0, 2, 1, 3, 2, 4, 2, 1 and 0. No gap grows by more than 2, and every completed play scores at least 2, so the rival's score never falls. The teams are level after play nine, so the final basket decides the match. The player scores on every play, including with a shown solution, so the result is always a lead of at least 2.

A special is used when the child taps `SpecialButton` or when the next play begins with it ready. A miss on that play leaves it armed.

### Pace

The test player answers 10 s after each prompt. With prompts of about 4 s for numbers and 6 s for words, and 3 s of action, five plays of each kind last about 180 s. The accepted range is 150 to 210 s. `content/problem-settings.json` holds the action length, so content can correct the pace without code.

### Data

The whole `MatchState` is the resume point. It holds item keys, not question text. A finished match clears it and passes the result to `RewardService`.

### Failure handling

- Leaving the match keeps the resume point and records no result.
- If timers are on and the finale's time ends, only the speed bonus is lost.
- If a play cannot be presented, another item of the same track replaces it, so the match still has ten plays.

### Security

A saved match passes the schema, and scores are recomputed from outcomes. An edited save therefore cannot create an impossible score.

### Test design

`BigGamePage` composes `NumberPlay`, `SpellingPlay`, `Scoreboard`, `SpecialButton` and `MatchResult` component objects. `TestPlayer` answers 10 s after each prompt with `page.clock`. Unit tests time 20 seeded matches from clip lengths. One browser match for each league confirms the same timing. The recovery path closes the page during play six and resumes there.

### Dependencies

[Number plays](../solve-number-plays/README.md), [spelling plays](../spell-and-score/README.md), [rewards](../use-locker-room/README.md) and [animation](../../experience/animate-basketball/README.md).

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-010`](../../../specs/L2.md#l2-010-play-a-three-minute-match) | [`L1-004`](../../../specs/L1.md#l1-004-big-game) | Big Game must be a short, complete match that mixes both skills. |
| [`L2-011`](../../../specs/L2.md#l2-011-earn-and-use-specials) | [`L1-004`](../../../specs/L1.md#l1-004-big-game) | Streaks must earn specials, and a miss must never take one away. |
| [`L2-012`](../../../specs/L2.md#l2-012-end-with-a-buzzer-beater) | [`L1-004`](../../../specs/L1.md#l1-004-big-game) | The last play of every match must be a dramatic finale that every player can complete. |
| [`L2-013`](../../../specs/L2.md#l2-013-finish-every-match-with-celebration) | [`L1-004`](../../../specs/L1.md#l1-004-big-game) | The match result must reward effort and show no defeat. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-010 AC1 | `e2e/big-game.spec.ts` | An open court | A Big Game starts, in one run watched and in one skipped | The rival team waves and is introduced in at most 8 s, and skip opens the first play |
| L2-010 AC2 | `unit/play-order.test.ts` | 10 000 seeds | Orders are built | Each has ten plays, four to six number plays and no run of three |
| L2-010 AC3 | `unit/match-pace.test.ts`, `e2e/big-game.spec.ts` | 20 seeded matches, five from each league | The test player finishes each | Each lasts 150 to 210 s from first play to final basket |
| L2-010 AC4 | `e2e/big-game.spec.ts`, `e2e/resume.spec.ts` | A match at play six | The child opens the map, or the page closes, and she returns | The same play, score, streak and special are visible and no result is saved |
| L2-011 AC1 | `unit/match-session.test.ts`, `e2e/big-game.spec.ts` | A streak of two | The next play is a first-try success | The action ends, then the special is shown and announced |
| L2-011 AC2 | `unit/match-session.test.ts`, `e2e/big-game.spec.ts` | A ready special | It is tapped in one run and left in another | The next success shows the special move, its sound and 2 extra points in both runs |
| L2-011 AC3 | `unit/match-session.test.ts`, `e2e/big-game.spec.ts` | A ready special | The child misses | The special stays, the streak is 0, and the kind clip is the only miss sound |
| L2-011 AC4 | `unit/match-session.test.ts` | A special is ready | Three plays complete without a tap | The match continues and no point or reward is lost |
| L2-012 AC1 | `e2e/big-game.spec.ts` | Nine plays are complete | The tenth begins with timers off, then with timers on at levels 2 and 6 | Crowd, light and announcer change; a timer appears only at level 6 |
| L2-012 AC2 | `unit/match-session.test.ts`, `e2e/big-game.spec.ts` | The final play | It is completed first try, after a miss and with the solution, in three runs | The winning basket lands as the buzzer sounds |
| L2-012 AC3 | `unit/match-session.test.ts`, `e2e/big-game.spec.ts` | Timers on and the final play at level 6 | Its time runs out | The play accepts an answer and the winning basket lands |
| L2-013 AC1 | `unit/match-session.test.ts`, `e2e/big-game.spec.ts` | 1 000 random answer sequences and one with a miss on every play | The match ends | The player leads by at least 1, and both teams celebrate |
| L2-013 AC2 | `unit/match-session.test.ts` | 0 to 10 first-try successes | Stars are awarded | The result is 1 for 0 to 4, 2 for 5 to 7 and 3 for 8 to 10 |
| L2-013 AC3 | `e2e/big-game.spec.ts` | A match that earns a sticker | The result appears | The result is spoken, the sticker is visible, one next step is highlighted, and play again and map are offered |
| L2-013 AC4 | `content/kind-words.test.ts`, `review/match-artwork.md` | All match text, speech and artwork | They are compared with the discouraging list | No "lose", "lost", "fail", "game over" or equivalent is present |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

The match runs wholly in the browser, including the rival.

![Containers](diagrams/c4-container.png)

### Components

`matchSession` reuses the number and spelling attempts and adds score, streak and finale.

![Components](diagrams/c4-component.png)

### Class structure

`MatchState` holds the whole match, so saving it is enough to resume.

![Class structure](diagrams/class-structure.png)

### Behaviour: play a match to the buzzer

The finale stays open until the child completes it.

![Behaviour: play a match to the buzzer](diagrams/sequence-match.png)
