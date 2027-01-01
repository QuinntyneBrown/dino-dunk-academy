# Fit every device, input and theme

## Overview

A child may play on a phone, tablet or laptop, upright or sideways, by touch, mouse or keyboard. This feature gives each screen one layout system, each action one input path and each colour one place in a theme.

The game has a light theme, *Home Court*, and a dark theme, *Night Game*. A *design token* is a named value, such as a colour or size, that components use in place of a raw value.

## Description

### Components

- **`PlayLayout`** — grid with areas for the court, choices, captions and utility controls.
- **`useAction`** — hook that turns tap, click, Enter and Space into one event.
- **`useDragToHoop`** — drag as an extra way to cause the same event.
- **`usePlayKeys`** — letter and digit shortcuts that work only inside the play area.
- **`PointerGuard`** — accepts one active pointer for each item.
- **`ThemeProvider`** and **`themeBoot`** — the second is a small inline script that sets the theme before first paint.
- **`src/styles/tokens.css`** — tokens for both themes.

### Interfaces

```ts
type Theme = 'home' | 'night';
function resolveTheme(saved: 'home' | 'night' | 'device', deviceDark: boolean): Theme;
interface ActionProps { onAction(): void; label: string; picture: PictureId; disabled?: boolean }
interface PointerGuard { claim(pointerId: number): boolean; release(pointerId: number): void }
```

### Layout rules

| Condition | Layout |
| --- | --- |
| Width below 576 px, portrait | One column: court, then choices |
| Landscape, or width from 992 px | Court with choices beside it |
| Other widths | One column with a larger court |

- A caption, when needed, overlays a calm strip at the foot of the court. The strip is kept clear of controls, hoop and answers, so nothing moves when it appears.
- Play screens use `100dvh` and never scroll. Parent pages scroll vertically.
- Play targets are at least 64 × 64 px with 8 px gaps. Parent targets are at least 44 × 44 px.
- Padding uses `env(safe-area-inset-*)`, and the viewport meta tag sets `viewport-fit=cover`.
- Pinch zoom stays available on parent pages. The play area sets `touch-action: none` only on draggable balls and `manipulation` elsewhere.
- Order in the page equals reading order, so focus order needs no positive `tabindex`.

Rotation changes only CSS grid areas. The React tree keeps its keys, so state and focus stay.

### Theme rules

`themeBoot` reads the saved theme, or the device preference, and sets `data-theme` on the root element before styles apply. Components use tokens only, and a lint rule rejects raw colours outside `tokens.css`. A theme change swaps one attribute and leaves the play alone.

### Data

The theme is part of the settings. A separate small key repeats it, so `themeBoot` does not parse the save.

### Failure handling

- An unreadable theme key means that the device preference applies.
- A cancelled or second pointer leaves the item unchanged.
- A browser without `dvh` uses `vh` with a measured correction.

### Security

`themeBoot` compares the stored value with three known words and writes one of two known words to the page.

### Test design

`layout.spec.ts` walks every route and state at the seven viewports and compares bounding boxes. `input-matrix.spec.ts` runs each journey by taps, mouse and keyboard through the same page objects, which take an `InputDriver`. Theme specs take the first painted frame from a trace. Playwright projects cover Chromium, Edge, Firefox and WebKit. The recovery path rotates in the middle of a drag.

### Dependencies

The design system in `docs/design-system/` and approved screens. Physical iPad, iPhone and Android checks need a person.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-040`](../../../specs/L2.md#l2-040-play-with-any-input) | [`L1-012`](../../../specs/L1.md#l1-012-devices-input-and-themes) | Every action must work by touch, mouse and keyboard, and none must need dragging. |
| [`L2-041`](../../../specs/L2.md#l2-041-fit-phones-tablets-and-laptops) | [`L1-012`](../../../specs/L1.md#l1-012-devices-input-and-themes) | Every screen must fit every supported size, orientation and browser. |
| [`L2-042`](../../../specs/L2.md#l2-042-offer-home-court-and-night-game) | [`L1-012`](../../../specs/L1.md#l1-012-devices-input-and-themes) | Both themes must be complete and easy to keep. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-040 AC1 | `e2e/layout.spec.ts` | Every play and parent control at the seven viewports | Each box is measured | Play targets are at least 64 px with 8 px gaps, and parent targets at least 44 px |
| L2-040 AC2 | `e2e/input-matrix.spec.ts` | Each activity | It is played from opening to result by taps, by mouse and by keyboard | Each of the three runs completes |
| L2-040 AC3 | `e2e/input-matrix.spec.ts` | Each drag action | A tap replaces it | The saved outcome is the same |
| L2-040 AC4 | `unit/pointer-guard.test.ts`, `e2e/input-matrix.spec.ts` | Two touch points on two answers | Both press and release | One answer is accepted, and the page scale and scroll stay at 1 and 0 during a drag |
| L2-040 AC5 | `e2e/input-matrix.spec.ts` | Focus on the map control | Letter and digit keys are pressed | Nothing changes; with focus in the play area the same keys work |
| L2-040 AC6 | `e2e/input-matrix.spec.ts` | Each play screen ready for input | Its highlighted controls are listed | They all serve one action, which is the one being spoken |
| L2-041 AC1 | `e2e/layout.spec.ts` | Each route at the five reference viewports | It is shown | Nothing is cut off or overlaps, no horizontal scroll exists, and play screens have no vertical scroll |
| L2-041 AC2 | `e2e/layout.spec.ts` | A play screen at 360 × 640, 640 × 360 and 1366 × 768 | It opens | The court is above the choices in the first, and beside them in the others |
| L2-041 AC3 | `e2e/rotation.spec.ts` | A word with two letters placed, and a match in progress | The viewport rotates and resizes | Item, letters, score and focused control are the same |
| L2-041 AC4 | `e2e/layout.spec.ts`, `review/physical-devices.md` | Simulated safe-area insets, and a notched phone | The game fills the screen | Every control is inside the safe area |
| L2-041 AC5 | `e2e/first-basket.spec.ts`, `e2e/big-game.spec.ts`, `review/physical-devices.md` | Current browser projects, and the previous Playwright release for earlier versions | Both journeys run | Both pass, and each physical device is recorded as checked or unverified |
| L2-042 AC1 | `unit/resolve-theme.test.ts`, `e2e/themes.spec.ts` | No saved theme | The game opens with a light and with a dark device | Home Court and Night Game appear in turn |
| L2-042 AC2 | `e2e/themes.spec.ts` | A saved theme unlike the device's | Each route loads | The first painted frame has the saved theme |
| L2-042 AC3 | `e2e/themes.spec.ts`, `e2e/accessibility.spec.ts` | Every screen and state in both themes | Colours and contrast are checked | Limits are met and no raw colour is used outside the tokens |
| L2-042 AC4 | `e2e/themes.spec.ts` | A play with two letters placed | The theme changes | The item, letters, speech and focus continue |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Layout and themes live in the app. The device supplies its preferences.

![Containers](diagrams/c4-container.png)

### Components

All input becomes one action event before it reaches game rules.

![Components](diagrams/c4-component.png)

### Class structure

`PlayLayout` and the input hooks know nothing about answers or words.

![Class structure](diagrams/class-structure.png)

### Behaviour: one action from any input

A second finger and a cancelled drag have no effect on the item.

![Behaviour: one action from any input](diagrams/sequence-one-action.png)
