# Score the first basket

## Overview

This feature takes a child who cannot read from an opened page to a scored basket in at most two taps and under 10 seconds. It is the first thing she sees, so nothing competes with it: no form, menu, banner or hero choice.

The *opening screen* shows a court and one giant play button. The *first shot* is a real shot that always scores. After it, she picks a hero and a dino teammate. A returning child taps play once and lands where she left off.

## Description

### Components

- **`TipOffScreen`** — route `index.html`. It owns the opening, first-shot and celebration states.
- **`PlayButton`** — prerendered button of at least 120 × 120 px with a moving pointing hand.
- **`earlyTap`** — small inline script, allowed by hash. It records a tap made before hydration and resumes the `AudioContext` inside that tap.
- **`firstShot`** — pure reducer with the phases `opening`, `ready`, `flying` and `scored`.
- **`ChooseTeamScreen`** — route `choose.html`. It shows the hero choice and then the dino choice.
- **`resolveReturn`** — decides where the play button leads.

### Interfaces

```ts
type FirstShotPhase = 'opening' | 'ready' | 'flying' | 'scored';
type FirstShotEvent =
  | { type: 'play' } | { type: 'shoot'; via: 'tap' | 'drag' | 'key' }
  | { type: 'demoDue' } | { type: 'landed' };
function firstShot(s: FirstShotPhase, e: FirstShotEvent): FirstShotPhase;

type ReturnTarget =
  | { kind: 'firstShot' } | { kind: 'resume'; route: RouteId }
  | { kind: 'choice'; route: RouteId } | { kind: 'map' };
function resolveReturn(save: Save, today: string): ReturnTarget;
```

### Time budget

The criterion allows 10 s from navigation to the basket. This budget leaves 3.3 s of slack.

| Step | Budget |
| --- | ---: |
| Navigation to a working play button | 3.0 s |
| First tap to a ready shot | 1.0 s |
| Test reaction before the second tap | 1.5 s |
| Ball flight to the hoop | 1.2 s |

### Behaviour rules

- `shoot` has an effect only in `ready`, so rapid taps register one basket.
- The whole play area is the target during the first shot, and any tap, drag, Enter or Space shoots.
- After 4 s without input a ghost ball shows the shot and the instruction repeats. Later repeats are at least 8 s apart.
- Input is ignored for 600 ms after the celebration, so a tap meant for the shot never chooses a hero.
- The hero choice shows one featured hero, one other and a cue that opens the rest. The dino choice works the same way. One tap chooses.
- The cheer and confetti finish before the spoken praise, and the praise finishes before the hero choice opens.
- Leaving before a choice keeps the default hero and dino, which the content names.

### Data

`choices.introDone` becomes true when the first basket lands. `heroId` and `dinoId` stay `null` until chosen, and readers substitute the defaults. The first shot is not a learning item and records no outcome.

### Failure handling

- If the hero art is late, the static court and a simple ball remain usable and the shot still scores.
- If sound is blocked or a clip fails, the hand and ghost ball carry the instruction, and its caption appears.
- If storage is blocked, the flow is the same and the next visit starts as a first visit.

### Security

The inline script reads no address or stored text into the page. Its hash appears in the content security policy described in [Protect privacy](../../platform/protect-privacy/README.md).

### Test design

`TipOffPage` exposes `tapPlay()`, `tapHoop()`, `dragBallToHoop()` and `pressShoot()`. `ChooseTeamPage` exposes `choose(name)` and `showMore()`. The taps-only spec uses `hasTouch` and `tap()`, with the reference connection and a CPU slowed 4 times through Chromium's developer protocol. Recovery specs abort the hero art and voice clips with `page.route`.

### Dependencies

[Static build](../../platform/build-static-game/README.md), [speech](../../experience/speak-and-sound/README.md), [animation](../../experience/animate-basketball/README.md) and [save and resume](../../platform/save-and-resume/README.md).

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-001`](../../../specs/L2.md#l2-001-reach-the-first-basket-in-two-taps) | [`L1-001`](../../../specs/L1.md#l1-001-tip-off-and-first-basket) | The opening screen must lead a new player from page load to a first basket without reading, typing, an account or setup. |
| [`L2-002`](../../../specs/L2.md#l2-002-make-the-first-shot-welcoming) | [`L1-001`](../../../specs/L1.md#l1-001-tip-off-and-first-basket) | The first shot must be a real basketball action that always succeeds. |
| [`L2-003`](../../../specs/L2.md#l2-003-choose-a-hero-after-scoring-and-return-quickly) | [`L1-001`](../../../specs/L1.md#l1-001-tip-off-and-first-basket) | The first choice of hero must follow the first basket. A returning player must get back to playing in one tap. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-001 AC1 | `e2e/first-basket.spec.ts` | An empty profile on the reference connection and device | The test taps play, then the hoop | The basket is visible after at most two taps, less than 10 s from navigation start |
| L2-001 AC2 | `e2e/first-basket.spec.ts` | A first visit | The opening screen appears | One button of at least 120 × 120 px is the only control, and no dialog, form or banner exists |
| L2-001 AC3 | `e2e/first-basket.spec.ts`, `review/opening-without-words.md` | The opening screen with its text hidden by test styles and sound blocked | The screen is observed before any tap | The pointing hand or ball is visible and changes position, or shows a still pointing pose in reduced motion |
| L2-001 AC4 | `e2e/first-basket.spec.ts` | The opening screen | Play is tapped once | The shot is ready within 1 s, its instruction starts, and the address is unchanged |
| L2-002 AC1 | `unit/first-shot.test.ts`, `e2e/first-basket.spec.ts` | The first shot is ready | It is taken by tap anywhere, click, drag, Enter and Space, one run each | The ball passes through the hoop each time |
| L2-002 AC2 | `e2e/first-basket.spec.ts` | A ready shot and a controlled clock | 4 s pass, then 30 s | The demonstration and instruction play once at 4 s, then at gaps of at least 8 s |
| L2-002 AC3 | `unit/first-shot.test.ts`, `e2e/first-basket.spec.ts` | A ready shot | Ten rapid taps are made | One basket registers, and the hero choice opens with nothing chosen |
| L2-002 AC4 | `e2e/first-basket.spec.ts` | The ball is in flight | It lands | The cheer plays with confetti or its still form, and the spoken praise follows when they end |
| L2-003 AC1 | `e2e/choose-team.spec.ts` | The first basket just landed | The celebration ends | The hero choice opens and speaks; after it, the dino choice opens and speaks |
| L2-003 AC2 | `e2e/choose-team.spec.ts` | Each choice | One character is tapped once | The choice is saved and the next step opens |
| L2-003 AC3 | `e2e/choose-team.spec.ts` | The hero choice is open | The child leaves, returns and taps play | The default hero appears in play, and the locker room still offers every hero |
| L2-003 AC4 | `unit/resolve-return.test.ts`, `e2e/resume.spec.ts` | A save with an activity from today | Play is tapped once | That activity opens and no introduction appears |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

The opening page and first-shot files come from the static files. Nothing else is requested first.

![Containers](diagrams/c4-container.png)

### Components

`earlyTap` runs before React, so a tap made during loading still counts.

![Components](diagrams/c4-component.png)

### Class structure

The phase type limits each input to one valid effect.

![Class structure](diagrams/class-structure.png)

### Behaviour: first visit to first basket

Two taps lead to a basket. The hero choice opens only afterwards.

![Behaviour: first visit to first basket](diagrams/sequence-first-basket.png)

### Behaviour: return in one tap

A child with saved progress skips the introduction.

![Behaviour: return in one tap](diagrams/sequence-return.png)
