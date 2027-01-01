# Meet accessibility needs

## Overview

The game meets WCAG 2.2 level AA, so children with different sight, hearing, movement and attention can play it. This feature covers names and focus, captions, reduced motion, and effects that never flash or depend on colour alone.

*Reduced motion* replaces movement with still poses and short fades. It starts from the device preference, and a parent can set it.

## Description

### Components

- **`ScreenFrame`** — landmarks, one main heading, unique title and the `en-CA` language for each route.
- **`FocusScope`** — holds focus in an open layer or dialog and returns it on close.
- **`LiveStatus`** — one polite live region that announces results.
- **`CaptionBar`** — caption strip at the foot of the court, absent until a caption is needed.
- **`maskWord`** — pure function that replaces a hidden word with a blank.
- **`MotionPolicy`** — answers whether a movement is allowed.
- **`StateMark`** — shape and icon for correct, chosen, locked and team states.

### Interfaces

```ts
interface MotionPolicy { readonly reduced: boolean; allows(kind: MotionKind): boolean }
type MotionKind = 'essential' | 'camera' | 'parallax' | 'shake' | 'fallingConfetti' | 'ambientLoop';
function resolveReduced(saved: boolean | 'device', deviceReduced: boolean): boolean;
function maskWord(text: string, word: string): string;          // whole word, any case
```

### Rules

| Need | Rule |
| --- | --- |
| Captions | Off at first. When on or needed, they appear within 200 ms and stay until speech ends or 2 s, whichever is longer |
| Hidden word | Caption, live region and accessible names use `maskWord` until completion |
| Focus | A 3 px outline with 3:1 contrast against both neighbours; never hidden behind another element |
| Moving backgrounds | Text and controls sit on a solid token surface, so contrast does not vary |
| Announcements | `LiveStatus` speaks results. Captions are not live, which avoids double reading |
| Reduced motion | Only `essential` movement runs, as a fade or pose of equal or shorter length |
| Long decoration | No loop runs while a play waits for an answer. Elsewhere, a loop longer than 5 s stops when the game pauses |
| Flash | No effect alternates light and dark more than twice in a second. No lightning, strobe or camera flash exists |
| Colour | Every state has a shape, icon, text or position as well |

The play area has the role `group` and not `application`, so screen readers keep their normal keys.

### Data

Captions and motion are settings. Captions default to off, as the owner asked.

### Failure handling

- When speech fails or voice volume is zero, the caption shows even if captions are off.
- If the device preference cannot be read, motion is full and the setting remains available.
- When a layer closes after its opener disappeared, focus moves to the screen heading.

### Security

Captions and announcements render as text. No content string is treated as HTML.

### Test design

`accessibility.spec.ts` runs axe with WCAG 2.2 A and AA tags on every route, layer and dialog in both themes. `flash.spec.ts` records each effect and measures luminance change between frames. Greyscale checks use Chromium's vision emulation. `LiveStatusComponent` and `CaptionBar` are shared component objects. Manual checks with a screen reader and at 200% text are recorded for each release candidate.

### Dependencies

[Speech](../speak-and-sound/README.md) publishes utterances. [Animation](../animate-basketball/README.md) asks `MotionPolicy` before decorative movement. Manual review needs a person.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-043`](../../../specs/L2.md#l2-043-meet-wcag-22-aa) | [`L1-013`](../../../specs/L1.md#l1-013-accessibility) | Every screen and state must meet WCAG 2.2 level AA. |
| [`L2-044`](../../../specs/L2.md#l2-044-caption-all-speech) | [`L1-013`](../../../specs/L1.md#l1-013-accessibility) | Captions must be off at first and available when needed. They must give the same information as speech, except where that would give away a spelling. |
| [`L2-045`](../../../specs/L2.md#l2-045-reduce-motion) | [`L1-013`](../../../specs/L1.md#l1-013-accessibility) | The game must remain fun and complete with motion reduced. |
| [`L2-046`](../../../specs/L2.md#l2-046-never-flash-or-rely-on-colour) | [`L1-013`](../../../specs/L1.md#l1-013-accessibility) | Effects must be safe, and meaning must never depend on colour alone. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-043 AC1 | `e2e/accessibility.spec.ts` | Every route, layer and dialog in both themes | The automated scan runs | It reports no violation |
| L2-043 AC2 | `review/wcag-checklist.md` | A release candidate | A person checks the criteria that automation cannot | Each is met, not applicable or an issue, and no A or AA failure is open |
| L2-043 AC3 | `content/design-tokens.test.ts`, `e2e/accessibility.spec.ts` | Token pairs and rendered screens with motion running | Contrast is measured | Text, large text, controls and focus marks meet their limits |
| L2-043 AC4 | `e2e/keyboard-focus.spec.ts` | Each screen, layer and dialog | Tab, Shift+Tab and Escape are used | Focus is visible, ordered, uncovered and never trapped, and returns to the opener |
| L2-043 AC5 | `e2e/keyboard-focus.spec.ts`, `review/screen-reader.md` | The first basket, a number play and a spelling play | They are completed by role and name only | Controls have names and roles, results are announced, and decoration is hidden |
| L2-043 AC6 | `e2e/layout.spec.ts` | Each parent page at 200% text and at 320 px width | It is read from top to bottom | All content and controls are available without horizontal scrolling |
| L2-043 AC7 | `build/page-markup.test.ts` | Each HTML file | It is parsed | The language is en-CA, and each has a unique title, one main heading and landmarks |
| L2-044 AC1 | `unit/caption-needed.test.ts`, `e2e/captions.spec.ts` | A new child, then captions turned on by a parent | Speech plays in each | No caption shows at first; once on, matching text appears within 200 ms and stays for the longer of speech or 2 s |
| L2-044 AC2 | `unit/mask-word.test.ts`, `e2e/captions.spec.ts` | Captions on and a word in progress | Its sentence plays, then the word is completed | The caption shows a blank, then the full sentence |
| L2-044 AC3 | `e2e/layout.spec.ts` | The longest caption at every reference viewport | It appears | It covers no control, ball or answer |
| L2-044 AC4 | `e2e/captions.spec.ts` | The final buzzer and each cheer | The sound plays | A visible event shows at the same time |
| L2-044 AC5 | `unit/caption-needed.test.ts`, `e2e/speech-fallback.spec.ts` | Captions off, first with no working speech and then with voice volume at zero | An instruction is needed | Its caption appears both times |
| L2-045 AC1 | `unit/motion-policy.test.ts`, `e2e/reduced-motion.spec.ts` | A device that asks for reduced motion | The game opens without and with a saved choice | Reduced motion is on, then follows the saved choice |
| L2-045 AC2 | `unit/motion-policy.test.ts`, `e2e/reduced-motion.spec.ts` | Reduced motion on | Each activity is played | No camera, parallax, shake, falling confetti or looping animation runs |
| L2-045 AC3 | `unit/move-director.test.ts`, `e2e/reduced-motion.spec.ts` | Every move in both modes | An answer is chosen | The result is visible and spoken, and the reduced form is never longer |
| L2-045 AC4 | `e2e/reduced-motion.spec.ts` | A background loop in full motion | The game is paused, or reduced motion is chosen | The loop stops |
| L2-046 AC1 | `e2e/flash.spec.ts` | A recording of every effect and theme change | Its frames are analysed | No general or red flash covers more than 1% of the viewport |
| L2-046 AC2 | `review/approved-designs.md`, `content/moves.test.ts` | Designs and move data | They are reviewed, and the allowed effect list is checked | There is no lightning, camera or strobe effect |
| L2-046 AC3 | `e2e/greyscale.spec.ts`, `review/greyscale.md` | Correct, chosen, locked and team states | They are viewed in greyscale | Each still shows its shape, icon, text or position |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Accessibility is part of the app. It reads two device preferences and two settings.

![Containers](diagrams/c4-container.png)

### Components

Shared components carry the rules, so each screen receives them by composition.

![Components](diagrams/c4-component.png)

### Class structure

`MotionPolicy` is the only source of the reduced-motion decision.

![Class structure](diagrams/class-structure.png)

### Behaviour: announce a result in every form

One result reaches sight, hearing and assistive technology without giving away the word.

![Behaviour: announce a result in every form](diagrams/sequence-accessible-result.png)
