# Solve number plays

## Overview

*Number Dunk* is the number activity. A question appears on the court, the child chooses an answer, and the hero passes, shoots or dunks. A round has eight plays and ends with one to three stars.

Each question is generated, not stored. Generation therefore carries strict rules: one correct answer, plausible wrong choices, and pictures that show what the numbers mean. A *misconception* is a named common error, such as adding one extra, that produces a wrong choice.

## Description

### Components

- **`NumberDunkScreen`** — route `number-dunk.html`. It shows one question on the court.
- **`roundSession`** — pure reducer shared with Spell and Score. It counts plays, first-try successes and stars.
- **`QuestionGenerator`** — one generator for each question type: `countObjects`, `compareNumbers`, `countOn`, `addSubtract`, `skipCount`, `placeValue`, `equalGroups`, `facts`, `relatedDivision`, `fractionPicture`, `compareFractions` and `twoStep`.
- **`misconceptions`** — functions that each derive one wrong value from the operands.
- **`isAnswerable`** — run-time guard that checks for exactly one correct choice.
- **`QuantityView`** — draws objects, ten-frames, equal groups, number lines, place-value blocks or fraction bars.
- **`formatNumber`** — inserts a non-breaking space from 10 000 upward.

### Interfaces

```ts
interface Choice { value: number | Fraction; misconception?: MisconceptionId }
interface NumberItem extends Item {
  type: QuestionType; operands: number[]; answer: Choice; choices: Choice[];
  prompt: Utterance; picture?: QuantityModel; explanation: HintModel;
}
interface RoundState {
  length: number; index: number; firstTry: number; outcomes: ItemOutcome[]; done: boolean;
}
function roundSession(s: RoundState, e: RoundEvent): RoundState;
```

### Generating wrong choices

1. Compute the answer from the operands.
2. Collect every misconception value that applies to the question type.
3. Remove values that equal the answer or each other, are negative, or leave the league's range. Fractions compare by cross-multiplication.
4. Pick two for Rookie items or three for others with the seeded random source.
5. If too few remain, draw new operands. After 50 attempts the generator throws, and the content tests report the level.
6. Shuffle the choices with a Fisher–Yates shuffle, which gives each position an even share.

### Stars for a round

Stars never depend on time. A round of eight gives three stars for six or more first-try successes, two for three to five, and one for fewer. A round of five words uses four and two as its limits.

### Data

The round's index, outcomes and current item key are part of the resume point. The record enters storage after each play.

### Failure handling

- An item that fails `isAnswerable` is skipped and another is chosen.
- A failed picture is replaced with drawn shapes, because quantities are drawn from the model and need no file.
- Answers accepted during an action are ignored by `roundSession`.

### Security

The address and the save never supply a question's text. A saved item key is parsed by type and bounds, then the question is regenerated.

### Test design

Unit tests use an independent checker in `tests/support/independent-solver.ts`. It solves the question from its prompt model and shares no code with the generators. `NumberDunkPage` exposes `question()`, `choose(value)`, `replay()` and `askForHint()`. Specs derive expected answers by solving the visible question. The recovery path aborts the spelling and number content chunk once, then lets the retry succeed.

### Dependencies

[Curriculum content](../../learning/bank-curriculum-content/README.md), [adaptation](../../learning/adapt-and-review/README.md), [help after a miss](../../learning/help-after-miss/README.md) and [animation](../../experience/animate-basketball/README.md).

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-004`](../../../specs/L2.md#l2-004-solve-a-number-play-to-score) | [`L1-002`](../../../specs/L1.md#l1-002-number-dunk) | Number Dunk must present one number question at a time and turn the answer into a pass, shot or dunk. |
| [`L2-005`](../../../specs/L2.md#l2-005-generate-valid-number-questions) | [`L1-002`](../../../specs/L1.md#l1-002-number-dunk) | Every generated number question must have exactly one correct answer and plausible wrong choices. |
| [`L2-006`](../../../specs/L2.md#l2-006-show-what-the-numbers-mean) | [`L1-002`](../../../specs/L1.md#l1-002-number-dunk) | Number plays must support understanding with pictures and give useful hints. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-004 AC1 | `e2e/number-dunk.spec.ts` | Seeded saves at levels 2 and 5 | Number Dunk starts | The question is spoken and visible, with three answers at level 2 and four at level 5 |
| L2-004 AC2 | `e2e/number-dunk.spec.ts` | An open question | The correct answer is chosen | A pass, shot or dunk starts within 100 ms and the next question is visible within 4 s |
| L2-004 AC3 | `e2e/number-dunk.spec.ts` | An open question | A wrong answer is chosen | The hint appears and the same question still accepts an answer |
| L2-004 AC4 | `unit/round-session.test.ts`, `e2e/number-dunk.spec.ts` | An accepted answer whose action is playing | Every other answer is tapped | The round count, score and saved outcomes change once |
| L2-004 AC5 | `unit/round-session.test.ts`, `e2e/number-dunk.spec.ts` | A round with seven plays complete | The eighth is completed | Stars appear with a spoken result, and play again and map are offered |
| L2-005 AC1 | `unit/question-generators.test.ts` | 10 000 seeded questions for every type and level | The independent checker solves each | Exactly one choice is correct and it equals the recorded answer |
| L2-005 AC2 | `unit/question-generators.test.ts` | The same questions | Choices are compared by value | None are equal, and equivalent fractions count as equal unless the type asks for them |
| L2-005 AC3 | `unit/question-generators.test.ts` | The same questions | Each wrong choice is traced | It names a misconception, equals that function's result and lies in range |
| L2-005 AC4 | `unit/question-generators.test.ts` | The same questions | Values are checked | There is no negative result, zero divisor, unplanned remainder or comparison of equal amounts |
| L2-005 AC5 | `unit/question-generators.test.ts` | 1 000 questions at each level | The correct positions are counted | Each holds 80% to 120% of an even share |
| L2-005 AC6 | `unit/question-generators.test.ts` | One seed, level and content | Questions are generated twice | Both lists are deeply equal |
| L2-006 AC1 | `e2e/number-dunk.spec.ts` | Rookie counting and addition items | Each appears and 5 s pass | The object count matches the numbers and no object changes position |
| L2-006 AC2 | `unit/hint-models.test.ts`, `e2e/help-after-miss.spec.ts` | One item of each question type | A hint is requested | The view suited to the type appears and its speech starts |
| L2-006 AC3 | `unit/format-number.test.ts`, `e2e/number-dunk.spec.ts` | The values 999, 1000, 9999 and 10 000 | Each is displayed | Only 10 000 has a space, which is non-breaking, and none has a comma |
| L2-006 AC4 | `e2e/layout.spec.ts` | The longest item of each type on both small-phone sizes | The item and then its hint are shown | Question, answers and replay lie in the viewport without overlap or scrolling |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Questions are generated in the app from settings in the content chunk.

![Containers](diagrams/c4-container.png)

### Components

The screen depends on reducers and generators, which hold every rule.

![Components](diagrams/c4-component.png)

### Class structure

Each generator composes an item from operands, misconceptions and a hint model.

![Class structure](diagrams/class-structure.png)

### Behaviour: answer a number play

Feedback starts before the save, so storage speed never delays the action.

![Behaviour: answer a number play](diagrams/sequence-correct-answer.png)
