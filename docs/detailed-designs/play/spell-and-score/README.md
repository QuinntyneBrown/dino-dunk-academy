# Spell and score

## Overview

*Spell and Score* is the spelling activity. The game speaks a word, a sentence that uses it, and the word again. Letter balls lie on the court, and the child sends them to the hoop in order. A completed word earns a bigger finishing move. A round has five words.

A *letter ball* is one draggable, tappable letter. An *extra letter* is a ball the word does not need. A *letter-sound item* is the one Rookie form that shows a word with a single letter missing. Until the word is complete, no text, caption or accessible name reveals its spelling.

## Description

### Components

- **`SpellAndScoreScreen`** — route `spell-and-score.html`.
- **`spellingAttempt`** — pure reducer that owns placed letters, misses and the remaining balls.
- **`buildLetterBalls`** — pure function that adds zero to two extra letters and shuffles the balls.
- **`LetterBall`** — button of at least 64 px. It supports tap, drag and the matching letter key.
- **`useDragToHoop`** — pointer-event hook with one active pointer and a drop zone around the hoop.
- **`WordSlots`** — row of places. An empty place has the accessible name "Letter 2 of 4, empty".
- **`PictureClue`** — picture with the alternative text "Picture clue for the word".

### Interfaces

```ts
interface LetterBallModel { id: string; letter: string; used: boolean }
interface SpellingState {
  balls: LetterBallModel[]; placed: string[]; misses: number;
  phase: 'open' | 'guided' | 'done';
}
type SpellingEvent =
  | { type: 'shoot'; ballId: string } | { type: 'typeLetter'; letter: string }
  | { type: 'hintRequested' } | { type: 'dropOutside'; ballId: string };
function spellingAttempt(word: string, s: SpellingState, e: SpellingEvent): SpellingState;
```

### Rules

- A shot is correct when its letter equals the next needed letter. The ball's identity does not matter, so either of two equal balls works.
- Level 1 has no extra letters. Levels 2 to 6 have one, and levels 7 to 12 have two. An extra letter never forms another valid word with the same length from the word bank.
- After a second miss the phase is `guided`: one ball at a time is highlighted, and only that ball can be shot.
- A word is a first-try success only with no miss, no hint and no guided letters.
- A typed letter works only while focus is in the play area.
- The letter-sound item offers three balls and fills one place.

### Layout of 12 balls

On a 320 × 568 screen, four columns and three rows of 64 px balls with 8 px gaps use 280 × 208 px. On 568 × 320 the same block sits beside the court.

### Data

Only the outcome and letter count are saved. An interrupted word restarts from its first letter with no miss recorded.

### Failure handling

- If a picture fails, the word is played without one.
- If neither clip nor browser speech can present a word with no picture, `SpellAndScoreScreen` asks the engine for another word and records nothing.
- A cancelled pointer, such as an incoming call, acts as `dropOutside`.

### Security

The word is present in memory and in the content chunk, which an adult could inspect. That is acceptable, because the rule protects learning and not a secret. Typed input is limited to one letter from a to z.

### Test design

`SpellAndScorePage` exposes `hearWord()`, `shootLetter(letter)`, `dragLetter(letter)`, `dropAway(letter)` and `slots()`. The spec finds the expected word by running the engine in Node with the same save, because the page never shows it. Test words are fixtures with repeated letters, ten letters, a homophone and a missing picture. Content responses are fulfilled through `page.route`. The recovery path fails the word clip and the browser voice, and expects a different word.

### Dependencies

[Speech](../../experience/speak-and-sound/README.md), [captions](../../experience/meet-accessibility/README.md), [input](../../experience/fit-devices-and-themes/README.md) and the [word bank](../../learning/bank-curriculum-content/README.md).

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-007`](../../../specs/L2.md#l2-007-hear-and-see-the-word) | [`L1-003`](../../../specs/L1.md#l1-003-spell-and-score) | Spell and Score must introduce each word by voice, in a sentence and with a picture where one exists. |
| [`L2-008`](../../../specs/L2.md#l2-008-put-the-letters-in-the-hoop-in-order) | [`L1-003`](../../../specs/L1.md#l1-003-spell-and-score) | The player must spell the word by sending letter balls into the hoop one at a time, in order. |
| [`L2-009`](../../../specs/L2.md#l2-009-finish-a-word-and-help-with-wrong-letters) | [`L1-003`](../../../specs/L1.md#l1-003-spell-and-score) | A wrong letter must lead to help, and a finished word must lead to a bigger basketball moment. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-007 AC1 | `e2e/spell-and-score.spec.ts` | A seeded word | The play area becomes ready | Clips are requested and played in the order word, sentence, word |
| L2-007 AC2 | `e2e/spell-and-score.spec.ts` | A word with a picture and one without | Each begins | The picture has the text "Picture clue for the word", and the other word shows no empty frame |
| L2-007 AC3 | `e2e/spell-and-score.spec.ts` | A word that is not complete | Visible text, captions, accessible names and page title are read | None contains the word, and a caption, when captions are on, shows a blank |
| L2-007 AC4 | `content/word-bank.test.ts`, `review/homophones.md` | Every homophone record | Its sentence review is read | A dated record confirms that the sentence shows which word is meant |
| L2-007 AC5 | `e2e/spell-and-score.spec.ts` | A word in progress | Replay is tapped four times | Word and sentence play each time and the outcome has no miss |
| L2-008 AC1 | `unit/letter-balls.test.ts` | Every word in the bank | Balls are built | All needed letters are present, repeats are separate, and extras are zero at level 1 and at most two elsewhere |
| L2-008 AC2 | `e2e/spell-and-score.spec.ts` | A word in three runs | Its letters are sent by tap, by drag and by typing | Each run shows the hero dribble and shoot each letter and completes the word |
| L2-008 AC3 | `unit/spelling-attempt.test.ts`, `e2e/spell-and-score.spec.ts` | The correct next letter | It goes in | Its place is filled, its sound or name is spoken, and the ball is disabled |
| L2-008 AC4 | `unit/spelling-attempt.test.ts`, `e2e/spell-and-score.spec.ts` | The word "ball" | The second L ball is shot first | It is accepted for the third place |
| L2-008 AC5 | `unit/spelling-attempt.test.ts`, `e2e/spell-and-score.spec.ts` | An open word | A ball is dragged and released away from the hoop | It returns to its place and the miss count is 0 |
| L2-008 AC6 | `e2e/layout.spec.ts` | A ten-letter word with two extras on both small-phone sizes | It is shown | All 12 balls are at least 64 px, do not overlap and lie in the viewport |
| L2-008 AC7 | `unit/letter-balls.test.ts`, `e2e/spell-and-score.spec.ts` | A Rookie letter-sound item | It is played | The word is spoken and pictured with one gap, and one of three balls fills it |
| L2-009 AC1 | `unit/spelling-attempt.test.ts`, `e2e/spell-and-score.spec.ts` | Two letters are placed | A wrong letter is shot | It bounces back, both letters stay, and the needed sound or name is spoken |
| L2-009 AC2 | `unit/spelling-attempt.test.ts`, `e2e/spell-and-score.spec.ts` | One miss in the word | A second wrong letter is shot | Each remaining ball is highlighted in turn, and the child completes the word |
| L2-009 AC3 | `e2e/spell-and-score.spec.ts` | One letter remains | It goes in | The full word is visible and spoken, and a finishing move plays |
| L2-009 AC4 | `unit/spelling-attempt.test.ts` | Words completed after a miss, a hint and guidance | Each is recorded | None is a first-try success, and the two with misses enter review |
| L2-009 AC5 | `unit/round-session.test.ts`, `e2e/spell-and-score.spec.ts` | Four words are complete | The fifth is completed | Stars appear with a spoken result, and play again and map are offered |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Words, sentences, pictures and clips arrive as static files for the league in play.

![Containers](diagrams/c4-container.png)

### Components

Tap, drag and typing all become the same `shoot` event.

![Components](diagrams/c4-component.png)

### Class structure

`SpellingState` refers to balls by identity but checks them by letter.

![Class structure](diagrams/class-structure.png)

### Behaviour: spell a word

Correct letters stay in place through every miss.

![Behaviour: spell a word](diagrams/sequence-spell-word.png)
