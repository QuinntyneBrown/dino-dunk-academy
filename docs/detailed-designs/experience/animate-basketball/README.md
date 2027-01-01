# Turn every answer into basketball

## Overview

Every accepted answer causes a basketball action on a Toronto-inspired court. This feature owns the court, characters, moves and celebrations, and the rule that all of them are original work.

A *move* is a timed sequence of character and ball animation. The *shot beat* is a moving marker that lets a child tap in time for extra flair. Missing it changes nothing. The *asset register* lists the author, source, licence and date of each shipped file.

## Description

### Components

- **`CourtStage`** — the court scene with hero, teammate, hoop and ball.
- **`MoveDirector`** — pure function that picks the next move and avoids repetition.
- **`MovePlayer`** — runs a move with the Web Animations API. Time drives it, so refresh rate does not.
- **`ShotBeat`** — marker and target that accept one tap.
- **`MomentQueue`** — runs celebration, message and reward in order, never together.
- **`ParticleCanvas`** — one canvas for confetti, sparkle and ball trail.
- **`CharacterView`** — layered SVG with the poses `wait`, `cheer`, `think` and `celebrate`.
- **`content/assets.json`** — the asset register.

### Interfaces

```ts
type ActionKind = 'pass' | 'dribble' | 'alleyOop' | 'dunk' | 'jumpShot' | 'layUp' | 'buzzerBeater' | 'special';
interface Move { id: MoveId; kind: ActionKind; durationMs: number; tracks: MoveTrack[]; sounds: SoundCue[] }
function directMove(c: { hero: Hero; recent: ActionKind[]; occasion: Occasion }, rng: Rng): MoveId;
interface StagePort { play(move: MoveId, options: MoveOptions): Promise<void>; finish(): void }
interface AssetRecord { path: string; author: string; source: string; licence: string; date: string; sha256: string }
```

### Rendering choice

The stage uses SVG layers moved with CSS transforms, and one 2D canvas for particles. Play controls are HTML buttons above the stage. This keeps controls accessible and avoids a game engine in the first download. Only `transform` and `opacity` animate during play.

### Move rules

- `directMove` removes every kind used in the last three moves, then picks by weight from the rest. At least five kinds suit an ordinary success, so a choice always remains.
- Any four moves in a row therefore differ, and ten successes show at least four kinds. A unit test confirms this over 10 000 seeds.
- A move starts within 100 ms of the answer. Its wind-up is part of the move.
- While a question waits, hero, teammate and crowd hold still poses, and only the thing to act on may move.
- The action, a message and a reward play one after another. `MomentQueue` starts each when the one before ends.
- The shot beat runs from 300 to 1 200 ms. A tap inside the target adds a trail and a brighter sound. No tap ends in the same basket.
- Points, stars and learning results never depend on the shot beat.

### RIMLIGHT as a reference

RIMLIGHT is a reference for feel. Its code and assets are not copied, because it has no licence that allows it.

| RIMLIGHT point | Gentler counterpart here |
| --- | --- |
| Energy and crowd | Crowd swells with success and never jeers |
| Character select | A featured hero and one tap to choose |
| Courts | 12 Toronto-inspired courts |
| Shot timing | Optional shot beat; every shot still scores |
| Tricks | A signature move for each hero |
| Specials | Earned at three in a row and never lost |
| Sound | Crowd, court and music below the voice |

### Visual identity

Brand colours are red, black, white, silver and throwback purple in both themes. Brand energy lives in characters, motion and sound. Backgrounds stay calm behind a question, and confetti appears only in celebrations. Logos, wordmarks, jerseys, mascots, player likenesses and business signs are excluded. The approved Magic Patterns designs, linked from `docs/designs.md`, fix the final look.

### Data

Moves are data in `content/moves.json`. The last three action kinds stay in the play session and are not stored across visits.

### Failure handling

- If a pose or court layer fails, `CourtStage` draws a simple stand-in and the move still resolves.
- If an animation never ends, `MovePlayer` resolves after the move's length plus 500 ms, so play cannot stall.
- A hidden page pauses animations. They continue after the resume tap.

### Security

SVG files are checked at build time for scripts, event attributes and external references. They load as images or as compiled components, never as stored text.

### Test design

`CourtStageComponent` exposes `currentAction()`, read from the accessible status and a `data-action` attribute. Unit tests cover `directMove`. Visual comparisons use the reference viewports in both themes with still poses. The recovery path aborts court and hero files and completes a play.

### Dependencies

Approved designs and original artwork come first. [Performance](../../platform/perform-smoothly/README.md) sets the frame and size limits.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-037`](../../../specs/L2.md#l2-037-turn-every-answer-into-basketball) | [`L1-011`](../../../specs/L1.md#l1-011-arcade-feel-and-original-identity) | The game must feel like arcade basketball, never like a worksheet. |
| [`L2-038`](../../../specs/L2.md#l2-038-use-only-original-identity) | [`L1-011`](../../../specs/L1.md#l1-011-arcade-feel-and-original-identity) | The game must not copy or imply a link with any team, league or other game. |
| [`L2-039`](../../../specs/L2.md#l2-039-look-beautiful-and-alive) | [`L1-011`](../../../specs/L1.md#l1-011-arcade-feel-and-original-identity) | The visual style must be warm, sparkling and recognizably Toronto and dinosaur themed. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-037 AC1 | `unit/move-director.test.ts`, `e2e/basketball-actions.spec.ts` | A seeded Big Game and both rounds | Every answer is accepted | A visible action follows each, and pass, dribble, alley-oop, dunk and buzzer-beater all occur |
| L2-037 AC2 | `unit/move-director.test.ts`, `e2e/basketball-actions.spec.ts` | 10 000 seeds in unit, one seeded run in the browser | Ten successes happen in a row | At least four kinds appear and none three times in a row |
| L2-037 AC3 | `e2e/basketball-actions.spec.ts` | A correct answer | The child taps on the beat, off the beat and not at all, in three runs | All three score the same points, and only the first shows extra flair |
| L2-037 AC4 | `e2e/layout.spec.ts` | Each activity at every reference viewport | A question or word is visible | The hero, teammate and hoop are in the viewport and not covered |
| L2-037 AC5 | `review/rimlight-feel.md` | The finished game and RIMLIGHT | The owner compares the eight named points | A dated record shows a gentler counterpart for each |
| L2-038 AC1 | `content/asset-register.test.ts`, `build/asset-register.test.ts` | Every file in the build and every character name | Each is matched by path and hash | Each has author or source, licence and date; an unregistered planted file fails |
| L2-038 AC2 | `review/original-identity.md`, `content/names.test.ts` | All assets and text | A reviewer checks them, and a word list checks the text | No official team or league identity and no claim of endorsement is present |
| L2-038 AC3 | `review/original-identity.md` | The skyline and courts | The reviewer checks each | No business name, sign or logo is present |
| L2-038 AC4 | `build/no-rimlight-copies.test.ts` | File hashes and code of both projects | They are compared | No file hash or block of 20 equal code lines is shared, unless the register records a licence |
| L2-039 AC1 | `content/design-tokens.test.ts` | The tokens of both themes | They are read | Red, black, white, silver and throwback purple are the brand colours in each |
| L2-039 AC2 | `review/approved-designs.md` | Opening, court, map and result designs | They are reviewed together | Dinosaurs, claw marks, skyline, crowd, glowing courts and confetti all appear |
| L2-039 AC3 | `e2e/basketball-actions.spec.ts` | A hero on each play screen | She waits, succeeds and misses | Her pose and accessible status differ each time, and the waiting pose is still |
| L2-039 AC4 | `e2e/visual-comparison.spec.ts`, `review/approved-designs.md` | Each screen at every reference viewport and theme | It is compared with its approved design | The reviewer records a match, or the differences as issues |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Art and move data are static files, loaded when a court needs them.

![Containers](diagrams/c4-container.png)

### Components

`MoveDirector` decides and `MovePlayer` performs, so variety can be tested without a browser.

![Components](diagrams/c4-component.png)

### Class structure

A move is data: tracks and sound cues on one timeline.

![Class structure](diagrams/class-structure.png)

### Behaviour: turn an answer into a basket

The result is fixed before the animation starts. The shot beat adds only flair.

![Behaviour: turn an answer into a basket](diagrams/sequence-basket.png)
