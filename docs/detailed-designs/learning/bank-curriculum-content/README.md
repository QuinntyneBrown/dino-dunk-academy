# Bank checked curriculum content

## Overview

The game needs enough checked content for three years of play. This feature defines the skills of each league, the spelling word bank, the number question generators and the rules that prevent obvious repeats.

A *skill* is one teachable topic tied to an Ontario expectation code. A *generator* is a pure function that builds number questions for one skill. A *word record* is one spelling word with its sentence, clips and optional picture. Spelling order follows the project brief, which places some patterns later than the curriculum does.

## Description

### Components

- **`content/skills.json`** — each skill with its league, levels, expectation code and review date.
- **`content/words/<league>.json`** — word records, one file for each league.
- **`content/problem-settings.json`** — number ranges and generator weights for each level.
- **`content/reviews.json`** — dated results of curriculum, suitability and listening reviews.
- **`QuestionGenerator`** — one implementation for each question type, in `src/engine/numbers/`.
- **`ItemSelector`** — picks unseen items and applies the repeat rules.
- **`SeenItems`** — ordered record of the last 400 item keys for each track, with their game day.

### Interfaces

```ts
interface Skill {
  id: string; track: TrackId; league: LeagueId; levels: Level[];
  ontarioCode: string; reviewId: string; label: string;
}
interface WordRecord {
  id: string; word: string; league: LeagueId; level: Level; pattern: string; skillId: string;
  sentence: string; wordClip: string; sentenceClip: string; picture?: string; homophoneOf?: string;
}
interface QuestionGenerator {
  readonly type: QuestionType;
  generate(level: Level, settings: ProblemSettings, rng: Rng): NumberItem;
}
```

### Number levels

| Level | Topics | Range |
| ---: | --- | --- |
| 1 | Count objects; compare by counting | To 10, then 20 |
| 2 | Compare numbers; add and subtract with objects | Compare to 50; sums to 10 |
| 3 | Count on; add and subtract | Count to 50; sums to 20 |
| 4 | Read and compare numbers; skip count by 2, 5 and 10 | To 100 |
| 5 | Skip count by 20, 25 and 50; add and subtract without regrouping | Numbers to 200; sums to 100 |
| 6 | Compare to 200; add and subtract with regrouping | Sums to 100 |
| 7 | Place value; equal groups | To 500 |
| 8 | Facts for 2, 5 and 10 | Products to 100; numbers to 1000 |
| 9 | Related division; place value and compare | To 1000 |
| 10 | Facts to 10 × 10; compare numbers | Numbers to 10 000 |
| 11 | Related division; unit fractions and fraction pictures | Halves to tenths |
| 12 | Two-step problems; fraction comparison; mixed facts | At least 45% two-step or fraction comparison by weight |

### Spelling levels

| Level | Patterns |
| ---: | --- |
| 1 | Letter sounds (one missing letter); short-vowel three-letter words |
| 2 | Three-letter words across all five vowels |
| 3 | Three-letter words; first sight words, spelled letter by letter |
| 4, 5, 6 | Blends; digraphs; long vowels with common words |
| 7, 8, 9 | Vowel teams with plurals; two-syllable words; silent letters |
| 10, 11, 12 | Prefixes; suffixes with homophones; tricky words of three or more syllables |

Each level holds 50 words, so each league holds 150 and the bank holds 600. Review sets aside spare words, because a rejected word cannot be replaced by lowering a limit.

### Repeat rules

1. Exclude every item key already served on the current game day.
2. Prefer items not served in the last seven game days at the current level.
3. If none remains, take an unseen item from a neighbouring level in the same league.
4. If none remains there, take the item served longest ago.
5. Reject a candidate whose answer and question type both equal the previous item's, and take the next one.

A number item's key is its type and operands, such as `add:7+5`. Commuted sums share a key. A letter-sound key includes the missing position.

### Data

A content change that removes a word leaves its key in old saves. The save loader drops unknown keys. The seen list holds 400 keys a track, which exceeds seven days at the assumed 25 and 15 items a day.

### Failure handling

The [content build](../../platform/validate-content/README.md) fails if a league has fewer than 150 words or a level fewer than 40. At run time, a word that cannot be presented is replaced as [L2-036](../../experience/speak-and-sound/README.md) defines.

### Security

Words and sentences pass the schema, the Canadian dictionary and the kind-words list before they ship. The renderer treats them as plain text.

### Test design

Content tests run over every record, not a sample. Generators run 10 000 seeded questions for each type and level. The suite splits by league so that the four parts run at the same time.

### Dependencies

Curriculum, suitability and listening reviews need a person. Until `reviews.json` holds them, L2-030 AC6, L2-031 AC5 and L2-035 AC4 stay open. A teacher's view of the spelling order is uncertain requirement U-09 in [L1](../../../specs/L1.md#uncertain-requirements).

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-030`](../../../specs/L2.md#l2-030-cover-the-league-table) | [`L1-009`](../../../specs/L1.md#l1-009-curriculum-content) | Each league must cover every topic the brief assigns to it, at three levels of rising difficulty. |
| [`L2-031`](../../../specs/L2.md#l2-031-bank-checked-spelling-words) | [`L1-009`](../../../specs/L1.md#l1-009-curriculum-content) | Each league must have at least 150 different spelling words that are complete, suitable and spelled the Canadian way. |
| [`L2-032`](../../../specs/L2.md#l2-032-avoid-obvious-repeats) | [`L1-009`](../../../specs/L1.md#l1-009-curriculum-content) | A child who plays daily must not see obvious repeats within a week. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-030 AC1 | `content/league-coverage.test.ts` | Rookie skills, settings and words | They are compared with the league table in the brief | Each listed number and spelling topic has at least one skill and one item at each level that names it |
| L2-030 AC2 | `content/league-coverage.test.ts` | Starter content | The same comparison runs | Numbers to 200, all six skip-counting steps, sums within 100 and the four spelling topics are present |
| L2-030 AC3 | `content/league-coverage.test.ts` | All-Star content | The same comparison runs | Numbers to 1000, place value, equal groups, facts with division and the four spelling topics are present |
| L2-030 AC4 | `content/league-coverage.test.ts` | Champion content | The same comparison runs | Numbers to 10 000, facts with division, halves to tenths, two-step problems and the four spelling topics are present |
| L2-030 AC5 | `content/number-ranges.test.ts` | 10 000 seeded questions in each league | Operands, steps and results are recomputed | None is outside the league's range and every topic appears |
| L2-030 AC6 | `content/curriculum-codes.test.ts`, `review/curriculum.md` | Every skill record | Its fields and review are read | League, level, code and a dated review are present, and a skill without a review fails |
| L2-030 AC7 | `content/number-ranges.test.ts` | 1 000 seeded questions at level 12 | Types are counted | At least 400 are two-step problems or fraction comparisons |
| L2-031 AC1 | `content/word-bank.test.ts` | All word files | Words are counted and compared across leagues | Each league has at least 150, each level at least 40, and none appears twice |
| L2-031 AC2 | `content/word-bank.test.ts` | Every word record, and copies with one field removed | The schema and media checks run | Real records pass; each broken copy is named with its field; each sentence has 4 to 12 words and the word once |
| L2-031 AC3 | `content/word-bank.test.ts` | Every word | Length and letters are checked | Each has 2 to 10 letters from a to z |
| L2-031 AC4 | `content/canadian-spelling.test.ts` | Words and interface text, with planted "color", "center" and "favorite" | The Canadian dictionary check runs | Real content and "colour", "centre" and "favourite" pass, and each planted form fails |
| L2-031 AC5 | `content/review-records.test.ts`, `review/word-suitability.md` | `reviews.json` | Each word is looked up | A dated record confirms suitability and pattern, and a word without one fails |
| L2-032 AC1 | `unit/repeat-rules.test.ts` | A simulated child in each league at 80% success | She plays 25 number and 15 spelling items on each of seven days | No non-review item repeats within a day, and at most 10% repeat within the week on each track |
| L2-032 AC2 | `unit/repeat-rules.test.ts` | The same week | Neighbouring items are compared | No two in a row share both answer and question type |
| L2-032 AC3 | `unit/repeat-rules.test.ts` | Every word at level 5 is marked as seen | The next word is chosen | It is unseen and from level 4 or 6, in the same league |
| L2-032 AC4 | `unit/repeat-rules.test.ts`, `e2e/resume.spec.ts` | Ten items are played | The game is closed and reopened, and play continues | None of the ten returns as a fresh item |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Authors edit content files. The build checks them, and the app reads only the compiled chunks.

![Containers](diagrams/c4-container.png)

### Components

Generators and word records meet in `ItemSelector`, which applies the repeat rules.

![Components](diagrams/c4-component.png)

### Class structure

`NumberItem` and `SpellingItem` share the identity that repeat rules and review use.

![Class structure](diagrams/class-structure.png)

### Behaviour: choose a fresh item

The selector widens its search one step at a time and reaches a repeat only at the end.

![Behaviour: choose a fresh item](diagrams/sequence-choose-fresh-item.png)
