# Use the locker room

## Overview

The *locker room* is where a child chooses her hero, dino teammate, outfit and court style, and sees her stickers. Every hero and dino is available from the start. Outfits, ball trails, court styles and stickers are earned only by playing.

Choices change looks and moves. They never change learning, points or rewards. A *reward rule* states how one item is earned in a way that a child can predict.

## Description

### Components

- **`LockerRoomScreen`** — route `locker-room.html`. The dressed hero is the main control and opens the heroes. The dino beside her opens the dinos, and the closet opens the wardrobe.
- **`WardrobeLayer`** — second layer with shoes, jerseys, hair accessories, ball trails and court styles, one kind at a time. It also holds the sticker book.
- **`StickerLayer`** — third layer with the 24 stickers.
- **`CharacterView`** — layered SVG used here and on every court.
- **`RewardService`** — pure evaluator of reward rules after a round or match.
- **`content/heroes.json`, `dinos.json`, `rewards.json`** — the roster and the collection.

### Interfaces

```ts
interface Hero {
  id: string; name: string; skinTone: string; hair: HairKind; traits: string[];
  playStyle: string; signatureMove: MoveId; celebration: MoveId; accessoryAnchor: AnchorId;
}
interface RewardItem { id: string; kind: RewardKind; art: string; howToEarn: Utterance; rule: RewardRule }
type RewardRule =
  | { kind: 'firstBigGame'; courtId: string }
  | { kind: 'trophy'; league: LeagueId }
  | { kind: 'totalStars'; count: number };
function award(rewards: Rewards, event: PlayFinished, catalog: RewardCatalog): Rewards;
```

The rule type has no form for chance, money, dates or visits, so content cannot express a forbidden rule.

### Starting roster

Names are working content. The brief requires varied skin tones, braids, curls, a hijab and varied abilities.

| Hero | Look | Play style | Signature move |
| --- | --- | --- | --- |
| Nia | Deep brown skin, long box braids | Strong dunker | Thunder-step dunk |
| Amara | Dark brown skin, big curls | Clever passer | No-look pass |
| Safiya | Olive skin, sport hijab | Long-range shooter | Rainbow shot |
| Mei | Light skin, straight bob | Quick dribbler | Crossover spin |
| Tala | Medium brown skin, one long braid, uses a sport wheelchair | Fast finisher | Wheel-spin lay-up |
| Rosie | Fair skin with freckles, red ponytail, wears a hearing aid | Joker of the team | Bounce-and-wink shot |

The four dinos are Trike, a triceratops; Stretch, a long-necked brachiosaurus; Plates, a stegosaurus; and Swoop, a pteranodon. None is a raptor, which keeps distance from the Toronto team's identity.

### Collection

| Source | Unlocks |
| --- | --- |
| First Big Game on each of 12 courts | 12 wearable items and 12 stickers, one of each a court |
| Each of 4 trophies | 4 court styles, one a league |
| Star totals of 6, 12, 20 and 30 | 4 wearable items |
| Star totals from 3 to 90, in 12 steps | 12 stickers |

The 16 wearable items are four shoes, four jerseys, four hair accessories and four ball trails. With four court styles and 24 stickers, 44 things can be earned.

### Data

`choices` stores the hero, dino, one item for each wearable kind and the court style. The default outfit needs no unlock. Hair accessories attach to each hero's `accessoryAnchor`. Safiya's anchor places a clip or band on the edge of her hijab.

### Failure handling

- If one layer of a character fails to load, the character appears without it and the choice stays saved.
- A saved choice that no longer exists falls back to the default.
- A locked item cannot be applied, even through an edited save, because the loader checks choices against unlocked items.

### Security

Names, art and rules come only from validated content. There is no purchase code, price field or link.

### Test design

`LockerRoomPage` exposes `openSection(name)`, `wear(item)`, `tapLocked(item)` and `wornItems()`. `SaveBuilder.withRewards()` supplies unlocked sets. Every anchor and item pair is rendered by a visual check at one size. The recovery path aborts one art file and then reloads.

### Dependencies

Approved character art in Magic Patterns, [animation](../../experience/animate-basketball/README.md) and [Big Game](../play-big-game/README.md) results.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-017`](../../../specs/L2.md#l2-017-use-the-locker-room) | [`L1-006`](../../../specs/L1.md#l1-006-locker-room) | The player must be able to see, choose and wear what she has. |
| [`L2-018`](../../../specs/L2.md#l2-018-offer-varied-girl-heroes-and-dino-teammates) | [`L1-006`](../../../specs/L1.md#l1-006-locker-room) | Girl heroes must lead the team, with varied looks, abilities and play styles. |
| [`L2-019`](../../../specs/L2.md#l2-019-earn-outfits-and-stickers-by-playing) | [`L1-006`](../../../specs/L1.md#l1-006-locker-room) | Unlocks must come only from play, in a way a child can predict. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-017 AC1 | `e2e/locker-room.spec.ts` | A new save | The locker room opens and each section is opened | Heroes, dinos, outfits and, inside the closet, stickers have picture controls and each speaks its name |
| L2-017 AC2 | `e2e/locker-room.spec.ts` | Unlocked items | A hero, dino and item are tapped | Each appears on the character at once and is in storage within 1 s |
| L2-017 AC3 | `e2e/locker-room.spec.ts` | A chosen hero, dino, outfit and ball trail | Each of the three activities opens | The same four are visible there |
| L2-017 AC4 | `e2e/locker-room.spec.ts` | An unlocked court style | It is chosen, then changed | Number Dunk and Spell and Score use it until the change |
| L2-018 AC1 | `content/roster.test.ts`, `e2e/locker-room.spec.ts` | The roster content | It is counted and the sections are opened with a new save | At least six heroes and four dinos exist and none is locked |
| L2-018 AC2 | `content/roster.test.ts`, `review/hero-artwork.md` | The hero records and art | They are checked against the list | At least four skin tones, braids, curls, a hijab and a visible disability are present, with a dated review |
| L2-018 AC3 | `content/roster.test.ts` | Every pair of heroes | Moves and celebrations are compared | Each hero has at least one of each that no other hero has |
| L2-018 AC4 | `unit/choices-are-cosmetic.test.ts` | One seeded match | It is replayed with every hero and dino | Items, points, stars and unlocks are identical |
| L2-018 AC5 | `e2e/locker-room.spec.ts`, `review/accessory-fit.md` | Every hero and every hair accessory | Each pair is rendered | The accessory is at its anchor, hair or hijab stays visible, and a dated review confirms the fit |
| L2-019 AC1 | `content/rewards.test.ts` | The collection content | It is counted by kind | At least four of each wearable kind, four court styles and 24 stickers exist |
| L2-019 AC2 | `e2e/locker-room.spec.ts` | A locked item | It is tapped | Its picture rule is shown and spoken |
| L2-019 AC3 | `content/rewards.test.ts`, `unit/rewards.test.ts` | Every court | Its Big Game is finished for the first time | At least one new item or sticker is unlocked |
| L2-019 AC4 | `content/rewards.test.ts` | Every reward rule | Its kind is checked | It is one of the three play rules, and a planted rule of another kind fails the schema |
| L2-019 AC5 | `unit/rewards-never-drop.test.ts`, `e2e/locker-room.spec.ts` | Unlocked items | Misses, a level drop and a league change follow | Every item is still unlocked |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Character and reward content is static, and choices are stored on the device.

![Containers](diagrams/c4-container.png)

### Components

`CharacterView` draws the same dressed hero here and on every court.

![Components](diagrams/c4-component.png)

### Class structure

A reward item owns one rule, and a hero owns one accessory anchor.

![Class structure](diagrams/class-structure.png)

### Behaviour: earn and wear an item

The rule is checked once after play. Wearing the item needs one tap.

![Behaviour: earn and wear an item](diagrams/sequence-earn-and-wear.png)
