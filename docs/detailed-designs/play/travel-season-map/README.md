# Travel the season map

## Overview

The *season map* is the home of the game. It shows a trail of 12 courts inspired by Toronto, three in each league. A child opens each new court by finishing the Big Game on her newest one. The map also records *stars*, the best result for each activity on a court, and a *trophy* for each league.

Courts are places, not difficulty settings. Plays always come from the child's own level, whichever court she picks. Navigation works without reading: each control has its own picture and speaks its name.

## Description

### Components

- **`SeasonMapScreen`** — route `map.html`. Its first layer shows the recommended court as the main action. Its two choices are the next closed court, which opens the trail, and the locker room.
- **`TrailLayer`** — second layer with all 12 courts, their stars and the trophies. It also holds the quiet way in to the parent corner.
- **`CourtLayer`** — second layer with Number Dunk, Spell and Score and Big Game.
- **`courtProgress`** — pure functions that open courts and recommend the next one.
- **`PictureButton`** — shared control with a picture, an accessible name and spoken name on focus or hold.
- **`PlayChrome`** — fixed places for the map and replay controls on every play screen.
- **`GameLink`** — relative link that keeps the page, and so sound permission, alive between screens.

### Interfaces

```ts
interface Court { id: string; order: number; league: LeagueId; name: string; art: string; clip: string }
function openAfterBigGame(courts: Court[], open: string[], finished: string): string[];
function openForLevel(courts: Court[], open: string[], level: Level): string[];
function recommendCourt(courts: Court[], rewards: Rewards): string;
function bestStars(previous: number | undefined, latest: number): number;   // the larger
```

### Courts

Names use public places and no business name. The settings are working content that the owner can edit in `content/courts.json`.

| League | Courts |
| --- | --- |
| Rookie | Lakeside Court, Island Court, High Park Court |
| Starter | Streetcar Court, Market Lane Court, Boardwalk Court |
| All-Star | Ravine Court, Bluffs Court, Bridge Court |
| Champion | Skyline Court, Winter Lights Court, Academy Arena |

### Navigation rules

| Route file | Opened directly without what it needs |
| --- | --- |
| `index.html`, `map.html`, `locker-room.html` | Opens; the map shows court 1 for a new child |
| `choose.html` | Opens the hero choice |
| `number-dunk.html`, `spell-and-score.html`, `big-game.html` | Resumes a saved activity, or starts on the recommended court |
| `parent.html` | Shows the adult gate |
| `404.html` | Shows one control back to the game |

The browser history holds one entry for each screen and each open layer. Back therefore closes a layer first and then returns to the previous screen. Play state is saved before navigation.

### Data

`rewards.courts`, `rewards.stars` and `rewards.trophies` only grow. The stars key is `<courtId>:<activity>`. A new parent-chosen league adds its first court and removes none.

### Failure handling

- A court whose art fails shows a drawn court shape and stays playable.
- A court whose activity files cannot load follows [L2-064](../../platform/recover-from-errors/README.md).
- An unknown court in a save is dropped, and the remaining courts stay open.

### Security

Routes take no parameters. The address is matched against the fixed route list, and anything else leads to the not-found page.

### Test design

`SeasonMapPage` exposes `recommendedCourt()`, `openCourt(name)`, `openTrail()` and `tapClosedCourt(name)`. `PlayChromeComponent` exposes `goToMap()` and `replay()` for every play page. Saves for each stage of the season are built by `SaveBuilder`. The recovery path reloads each route and presses Back from each layer.

### Dependencies

[Layers](../../experience/reveal-one-layer/README.md), [Big Game](../play-big-game/README.md) results and [save and resume](../../platform/save-and-resume/README.md).

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-014`](../../../specs/L2.md#l2-014-move-around-without-reading) | [`L1-005`](../../../specs/L1.md#l1-005-season-map-and-navigation) | Every screen must be easy to recognize, leave and return from. |
| [`L2-015`](../../../specs/L2.md#l2-015-follow-the-trail-of-courts) | [`L1-005`](../../../specs/L1.md#l1-005-season-map-and-navigation) | The season map must show a trail of 12 Toronto-inspired courts, three in each of the Rookie, Starter, All-Star and Champion leagues. |
| [`L2-016`](../../../specs/L2.md#l2-016-keep-stars-and-trophies) | [`L1-005`](../../../specs/L1.md#l1-005-season-map-and-navigation) | Stars and trophies must record achievement and never go down. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-014 AC1 | `e2e/navigation.spec.ts` | Each play screen | The map and replay controls are measured | Both have the same position on every screen, at least 64 px, a picture and an accessible name |
| L2-014 AC2 | `e2e/navigation.spec.ts`, `review/picture-controls.md` | Each child control with text hidden | It is focused, then held | Its picture is unlike the others on the screen, and its name is spoken |
| L2-014 AC3 | `e2e/navigation.spec.ts` | A path from map to court to play | Back is pressed at each step | The previous layer or screen opens and the save is unchanged |
| L2-014 AC4 | `e2e/navigation.spec.ts` | Every public route, with no save and with a full save | It is opened directly and reloaded | The listed screen or its safe substitute appears with no console error |
| L2-015 AC1 | `e2e/season-map.spec.ts` | A new Rookie child | The map opens | Court 1 is open, highlighted and spoken, and court 2 is visible and closed |
| L2-015 AC2 | `e2e/season-map.spec.ts` | An open court | It is chosen | Number Dunk, Spell and Score and Big Game are all available |
| L2-015 AC3 | `unit/court-progress.test.ts`, `e2e/season-map.spec.ts` | Saves at courts 1 and 3 | The Big Game on the newest court is finished | The next court is open, including the first Starter court after court 3 |
| L2-015 AC4 | `unit/court-progress.test.ts`, `e2e/season-map.spec.ts` | A track rises from level 3 to 4 | The map opens | The first Starter court is open |
| L2-015 AC5 | `unit/court-progress.test.ts`, `e2e/season-map.spec.ts` | Five open courts | A track falls one league | All five courts are still open |
| L2-015 AC6 | `e2e/season-map.spec.ts` | A closed court | It is tapped | The trail opens at that court, and a friendly voice says how to open it, and no error sound is requested |
| L2-015 AC7 | `unit/court-progress.test.ts`, `e2e/season-map.spec.ts` | A seeded season with 11 Big Games complete | The twelfth is finished | All 12 courts are playable and plays have come from four leagues' courts |
| L2-016 AC1 | `unit/rewards.test.ts`, `e2e/season-map.spec.ts` | A round that earns two stars | The trail opens | That activity on that court shows two stars |
| L2-016 AC2 | `unit/rewards.test.ts`, `e2e/season-map.spec.ts` | A best result of three stars | A later round earns one | The trail still shows three |
| L2-016 AC3 | `unit/rewards.test.ts`, `e2e/big-game.spec.ts` | Two Big Games finished in a league | The third is finished, then repeated | The trophy is awarded and shown once |
| L2-016 AC4 | `e2e/season-map.spec.ts` | Courts with one, two and three stars, in greyscale | They are viewed and focused | Shape count or numeral shows the number, and speech says it |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

The map reads rewards from storage and loads court art when a court comes into view.

![Containers](diagrams/c4-container.png)

### Components

The first layer stays small. The trail and court details open as layers.

![Components](diagrams/c4-component.png)

### Class structure

Rewards refer to courts by identifier, and every update keeps the larger value.

![Class structure](diagrams/class-structure.png)

### Behaviour: open the next court

Finishing the newest court's Big Game opens one more court.

![Behaviour: open the next court](diagrams/sequence-open-next-court.png)
