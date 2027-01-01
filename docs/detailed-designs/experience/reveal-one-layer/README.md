# Reveal one layer at a time

## Overview

Every screen starts simple. It has one focal point and one main action, shows more only when asked, and lets one thing happen at a time. This is the owner's rule for every screen, and it wins over any wish to show more.

A *first layer* is what a screen shows on arrival. A *deeper layer* opens with one tap on a picture cue and closes with one tap. The *utility controls* are the two small ones, map and replay. *Filler* is anything that changes nothing for the player when removed.

## Description

### Components

- **`LayerHost`** — shows at most one deeper layer above a screen and keeps the screen mounted beneath.
- **`useLayer`** — opens and closes a layer together with the browser history.
- **`ScreenInventory`** — typed record, in `content/screens.json`, of each screen's main action, choices, utilities and elements with their purpose.
- **`MomentQueue`** — plays celebrations, messages and rewards one after another. See [animation](../animate-basketball/README.md).
- **`featureVisibility`** — pure function that lists controls the child has reached.

### Interfaces

```ts
interface ScreenInventory {
  route: RouteId; mainAction: ControlId;
  choices: ControlId[];            // at most 2
  utilities: ('map' | 'replay')[];
  helperText: { text: TextId; neededBecause: string }[];   // normally empty
  layers: { id: LayerId; cue: ControlId }[];
  elements: { id: string; purpose: 'play' | 'understand' | 'choose'; why: string }[];
}
function featureVisibility(save: Save): Set<FeatureId>;
```

### First layers

| Screen | Main action | Choices, at most two | Utilities |
| --- | --- | --- | --- |
| Opening | Play | None | None |
| First shot | Shoot | None | None |
| Choose hero | Featured hero | One other hero, more heroes | Map, replay |
| Choose dino | Featured dino | One other dino, more dinos | Map, replay |
| Map | Recommended court | Next closed court, which opens the whole trail; locker room | Replay |
| Court layer | Recommended activity | Two other activities | Map, replay |
| Number Dunk, Spell and Score | Answer the play | None | Map, replay |
| Big Game | Answer the play | Special, once ready | Map, replay |
| Round or match result | Highlighted next step | Play again, map | Replay |
| Locker room | Dressed hero, opens heroes | Dino beside her, opens dinos; closet, opens outfits and stickers | Map, replay |
| Continue an earlier activity | Continue | Map | Replay |
| Parent gate | Answer the question | None | Map |
| Parent summary | Open progress | Settings, game information | Map |
| Not found, or unexpected error | Back to the game | None | None |

The dino teammate on the court is the cue for a hint. The dino is a court character, so the utilities stay map and replay. The way in to the parent corner sits in the trail layer, one tap deeper than the map. Every layer also has one control that closes it. Scrolling is never the only way to reach a control.

### Text and movement

- No picture, button, title or section has a caption or helper text. An exception needs an entry in `helperText` with its reason. Accessible names are always present and are not visible text.
- Parent pages may show text, because their content is words and numbers. The same rule still bars text that repeats a title or control.
- While a play waits, only the thing to act on moves. The ball or choices may move gently. Crowd, lights and characters hold still.
- On a result, the celebration ends before the stars appear, the stars before a new reward, and the reward before the next step is highlighted.

### When features appear

| Feature | Appears after |
| --- | --- |
| Map, hero choice and locker room | The first basket |
| Big Game on a court | One finished round on any court |
| Trail trophies | The first trophy |
| Special | The first streak of three in a match |

L2-015 requires all three activities on an open court. The court layer therefore always offers Big Game. Before the first round it is a plain choice and not the recommended one.

### Data

Open layers live in the history state and not in the save. A reload opens the first layer.

### Failure handling

- If a layer's files fail, the layer closes and the screen remains usable.
- If a layer's opener disappears, focus moves to the screen heading.

### Security

The inventory is validated content. A control absent from it cannot be rendered by `LayerHost`, and the schema refuses helper text without a reason.

### Test design

`first-layers.spec.ts` reads `content/screens.json`, visits each screen with `SaveBuilder` states and compares visible controls with the record. Page objects share `LayerComponent` with `open(cue)`, `close()` and `escape()`. Five-second reviews are recorded beside each design. The recovery path fails a layer's file and expects a working first layer.

### Dependencies

Every screen in the other designs follows this table. Mocks and Magic Patterns designs use it as their starting point.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-070`](../../../specs/L2.md#l2-070-reveal-one-layer-at-a-time) | [`L1-021`](../../../specs/L1.md#l1-021-simple-first-deeper-on-request) | Every screen must show only what its main action needs and reveal the rest when asked. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-070 AC1 | `content/screen-inventory.test.ts`, `e2e/first-layers.spec.ts` | Every screen at its first layer | Visible controls are counted | One main action and at most two choices are present, the only utilities are map and replay, and all equal the inventory |
| L2-070 AC2 | `e2e/first-layers.spec.ts` | Each activity waiting for an answer | All visible elements are listed | Only court, characters, question, answers, map and replay show, with a caption only when needed, plus score and a ready special in Big Game |
| L2-070 AC3 | `e2e/first-layers.spec.ts` | Screens with hints, heroes, court details, rewards and skill detail | Each opens, then its cue is tapped once | The content is absent before and visible after, except a hint offered after a miss |
| L2-070 AC4 | `e2e/first-layers.spec.ts` | Each open layer with a play in progress | It is closed by tap, by Escape and by Back | The same screen, state and focused control return |
| L2-070 AC5 | `unit/feature-visibility.test.ts`, `e2e/first-layers.spec.ts` | A new save, then saves at each step of the table | The screens open | Unreached features are absent, and each appears at its step |
| L2-070 AC6 | `e2e/parent-gate.spec.ts` | The gate passed | The corner opens | The summary shows first and each section opens separately |
| L2-070 AC7 | `review/five-second-review.md` | Each screen in both themes at 360 × 640 and 1366 × 768 | A reviewer looks for five seconds | The reviewer names the main action, and the result is recorded with the design |
| L2-070 AC8 | `content/screen-inventory.test.ts`, `review/five-second-review.md` | Every element of every screen and layer | Its purpose is read and reviewed | Each helps to play, understand or choose, and a planted element with no purpose fails |
| L2-070 AC9 | `content/screen-inventory.test.ts`, `e2e/first-layers.spec.ts` | Every screen and layer, and a planted helper text with no reason | Visible text is compared with the inventory | No caption or helper text shows beyond listed exceptions, every control has an accessible name, and the planted one fails |
| L2-070 AC10 | `unit/moment-queue.test.ts`, `e2e/calm-waiting.spec.ts` | Each activity waiting for an answer, then a result with stars and a reward | Running animations are listed for five seconds, and the result is observed | Only the thing to act on moves, and celebration, message and reward never overlap |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

The inventory is content. The same record drives the build check and the browser test.

![Containers](diagrams/c4-container.png)

### Components

`LayerHost` keeps the screen mounted, so closing a layer returns to the same place.

![Components](diagrams/c4-component.png)

### Class structure

The limit of two choices and the reason for helper text are part of the schema, so a busier screen fails the build.

![Class structure](diagrams/class-structure.png)

### Behaviour: open and close a layer

The play is untouched while a layer is open.

![Behaviour: open and close a layer](diagrams/sequence-open-and-close.png)
