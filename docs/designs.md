# Designs

The designs for this game live in one Magic Patterns project. The
[project brief](project-brief.md) decides what the product is; the designs decide
how it looks.

| Item | Value |
| --- | --- |
| Project | [Dino Dunk Academy](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE) |
| Project ID | `wh2Ct4B5odTSuhJCEh5cgE` |
| Created | 2026-12-31 |
| Access | Sign in to Magic Patterns with the project owner's account |
| Current round | [Round 2](design-rounds/round-02.md), the best so far on the [scoreboard](design-rounds/scoreboard.md) |

The link uses the project ID, not its name. Use this project for all design work,
and do not create a second one.

[Round 3](design-rounds/round-03.md) is in progress: the same screens with cuter characters, on [Round 3 Cute Cast](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=aGmJFinD3mb75xHAH395Z2).

Round 2 has a new logo and wordmark, and brings the logo to life as Bounce, the small dinosaur a
child taps to start. The owner has not reviewed it. Earlier versions are kept unchanged:

- Round 1: [One Court](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=knwmZQpJZxXM7wHDiUttLD) and [States](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=hn52qAMVqKkkWmgiku4hx6)
- Round 0: [Baseline](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=eDHEXJBGN7s1gSs5ugfVhE) and [States](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=kdHGvF3azNwEEYTx8EANQw)

## Start here

| Item | Kind | Notes |
| --- | --- | --- |
| [Round 2 First Play](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=mrNi43bqypEQ65QXf8sb1g) | Canvas | Brand, design system and every screen |
| [Round 2 States](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=fjPUtjyyffWqiXtVjYBH3R) | Canvas | One row per screen: every state below, then phone, other theme, keyboard focus and captions |
| [Round 2 Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vWdD7nwr3CDpPB751VcQ5R) | Design | The screens joined into one playable flow |
| [Round 2 Brand](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=s6drW618P1EQk7D3BWqNDW) | Design | [Logo](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=wft8FumBb3sJ9b5Wprz5gD), [Wordmark](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=bmiNeGhDRRxSYwfBPHG65y) and the [concepts](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jJF456HSdyGiADfCmBWgA7) they were chosen from |
| [Round 2 Design System](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=wy1A9Zvsk3wDQ18um9pZsA) | Design | [Foundations](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=cgg6cFsLUBXgCof791tTR2), [Characters and Courts](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=btFudtpgnjUW8DBVeiiUJs) and [Components](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=c1J2vE862WMUqrCxGWEq9o) |
| [Project Brief](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=d7qDqCCapf6WBbMkK8ETp2) | Document | Copy of the [project brief](project-brief.md). The repository's file is the original |

Pictures of the main screens are in [design-rounds/round-2](design-rounds/round-2/). The
characters, courts and prizes come from [art/cutouts](art/cutouts/), described in the
[art notes](art/README.md).

## Pages

Open a screen and pick a state from its `state` control. Every state is also laid out on
[Round 2 States](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=fjPUtjyyffWqiXtVjYBH3R).

| Page | States | Main action |
| --- | --- | --- |
| [Tip-off](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=c83TMPiECbN4VkmvYVJ6XZ) | `loading`, `first-visit`, `demo`, `shooting`, `scored`, `returning`, `continue` | Tap Bounce and score, or carry on |
| [Choose Hero](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=tjfTwCsNtMJCXwWWQu6Y6p) | `choosing`, `chosen`, four heroes at once | Pass Bounce to a girl |
| [Choose Teammate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jtZnZ2f6LryAzhbbj9APrS) | `choosing`, `chosen`, two dinos at once | Pass Bounce to a dino |
| [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=v2EuUTVcX3aaSW9eHhEdde) | `first-visit`, `playing`, `trail`, `court-details`, `closed-court`, `league-finished`, `league-trail`, `early-league`, `season-finished` | Play the next court |
| [Number Dunk](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ruGLU3c8jLkbRfBS1xPGAt) | `loading`, `ask`, `nudge`, `hint`, `miss`, `shown`, `flight`, `scored`, with ten question types and an optional timer | Pass her the answer, and she scores with it |
| [Spell and Score](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ssT2GD3k4Ai6GpYpvfdiqx) | `listen`, `ready`, `partway`, `dragging`, `hint`, `miss`, `shown`, `complete`, with five words | Pass her the next letter, and it goes in the hoop |
| [Big Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=eDnjxTGrxvv3VehFGSyDqX) | `tip-off`, `number`, `spelling`, `special-ready`, `special-move`, `final`, `final-basket` | Answer each play of the match |
| [Round Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jkSykT9KDZuJqXdZpkA5nW) | One, two and three stars | Straight on to the next play |
| [Match Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=oRcDGUZoYqEXFwqWamjh1r) | `celebrate`, `reward`, `trophy`, `next` | Straight on to the new court |
| [Locker Room](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ef1PwwMcwkAVxtGCEN3waw) | `home`, `heroes`, `teammates`, `outfits`, `jerseys`, `shoes`, `hair`, `trails`, `courts`, `how-to-earn`, `stickers`, `no-stickers` | Open one shelf and choose |
| [Adult Gate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ccvbqRLGgyedVHEj4aLR6h) | `empty`, `typed`, `wrong` | An adult answers a sum |
| [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN) | `summary`, `no-progress`, `progress`, `settings`, `details`, `details-copied`, `reset`, `reset-busy`, `reset-failed`, `not-saving`, `unreadable-progress`, `offline-ready`, `offline-unavailable` | Read the summary, or open one section |
| [Time Out](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vaqzTRHVadt7gf8XPrF7PP) | `loading`, `paused`, `not-ready`, `game-error`, `error-again`, `not-found`, `no-script` | Carry on, try again or go to the map |

## Dialogs

| Dialog | Opens from | Design and state |
| --- | --- | --- |
| Court details | An open court on the trail | [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=v2EuUTVcX3aaSW9eHhEdde), `court-details` |
| Closed court | A closed court on the trail | [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=v2EuUTVcX3aaSW9eHhEdde), `closed-court` |
| How to earn it | A dashed item in the locker room | [Locker Room](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ef1PwwMcwkAVxtGCEN3waw), `how-to-earn` |
| Erase progress | Settings in the parent corner | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN), `reset`, `reset-busy`, `reset-failed` |

Each closes with one tap or Escape, and focus returns to where it was.

## Notifications

| Message | When | Design and state |
| --- | --- | --- |
| Progress is not being saved | Storage is blocked or full | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN), `not-saving` |
| Earlier progress could not be read | Storage is damaged | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN), `unreadable-progress` |
| Ready to play offline, or not | After the first load | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN), `offline-ready`, `offline-unavailable` |
| Details copied | An adult copies the problem report | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN), `details-copied` |
| Progress was not erased | Erasing fails | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN), `reset-failed` |
| Wrong sum | An adult mistypes | [Adult Gate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ccvbqRLGgyedVHEj4aLR6h), `wrong` |
| Speech captions | A parent turns them on, or the voice cannot be heard | Every play screen, `captions` control |
| Basket, near miss and hint | During play, for screen readers | [Number Dunk](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ruGLU3c8jLkbRfBS1xPGAt), `scored`, `miss`, `hint` |

## Coverage

| Condition | Where it is designed |
| --- | --- |
| Desktop and mobile | Every state on desktop, upright phone, landscape phone and tablet |
| Home Court and Night Game | Every screen has a `theme` control. Big Game stays in the arena in both |
| Keyboard focus | Every screen with a `focus` control, and the focus column of [Round 2 States](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=fjPUtjyyffWqiXtVjYBH3R) |
| Empty | [Locker Room](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ef1PwwMcwkAVxtGCEN3waw) `no-stickers`; [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN) `no-progress`; [Adult Gate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ccvbqRLGgyedVHEj4aLR6h) `empty`; [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=v2EuUTVcX3aaSW9eHhEdde) `first-visit` |
| Loading | [Tip-off](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=c83TMPiECbN4VkmvYVJ6XZ) and [Number Dunk](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ruGLU3c8jLkbRfBS1xPGAt) `loading`; [Time Out](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vaqzTRHVadt7gf8XPrF7PP) `loading`, `not-ready`; [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN) `reset-busy` |
| Error | [Time Out](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vaqzTRHVadt7gf8XPrF7PP) `game-error`, `error-again`, `not-found`, `no-script`; [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN) `reset-failed`, `not-saving`, `unreadable-progress` |
| Success | `scored`, `complete` and `final-basket` on the play screens; [Round Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jkSykT9KDZuJqXdZpkA5nW); [Match Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=oRcDGUZoYqEXFwqWamjh1r) |
| Reduced motion | The `reducedMotion` control: her pose changes and the basket counts, with no flight |

## Flow audit against the brief

| Part of the [first version](project-brief.md#first-version) | Design | Result |
| --- | --- | --- |
| 1. Tip-off | [Tip-off](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=c83TMPiECbN4VkmvYVJ6XZ), [Choose Hero](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=tjfTwCsNtMJCXwWWQu6Y6p), [Choose Teammate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jtZnZ2f6LryAzhbbj9APrS) | One tap to the first basket. She picks a girl with one tap afterwards, and a dino after the first round |
| 2. Number Dunk | [Number Dunk](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ruGLU3c8jLkbRfBS1xPGAt), [Round Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jkSykT9KDZuJqXdZpkA5nW) | Every league has question types. A first miss gets a hint and another try, a second shows the answer |
| 3. Spell and Score | [Spell and Score](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ssT2GD3k4Ai6GpYpvfdiqx), [Round Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jkSykT9KDZuJqXdZpkA5nW) | Tap, drag or type letters in order, with a picture where one exists. The drop target is the visible rim and net. A first miss keeps two letters large to choose from, a second shows the letter |
| 4. Big Game | [Big Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=eDnjxTGrxvv3VehFGSyDqX), [Match Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=oRcDGUZoYqEXFwqWamjh1r) | Mixes both skills, with one special and a last shot |
| 5. Season map | [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=v2EuUTVcX3aaSW9eHhEdde) | Twelve courts in four leagues on one path |
| 6. Locker room | [Locker Room](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ef1PwwMcwkAVxtGCEN3waw) | Everything is earned. Nothing is for sale |
| 7. Parent corner | [Adult Gate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ccvbqRLGgyedVHEj4aLR6h), [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=uFqNau5dYM7uWtmLafMZGN) | Summary first, then progress, settings and details |

## Known gaps

- **Outfits are not shown on the heroes.** A chosen jersey or pair of shoes appears as a
  large picture beside her. Wearing it needs a render for each outfit.
- **The twelve courts look alike.** They are views of one city, and play uses two courts:
  the arena and one neighbourhood court.
- **No hero with a visible disability yet.** The detailed design asks for six heroes and
  four dinos. Round 2 has four and two, a rival, and Bounce.
- **The jerseys in the locker room carry three claw marks.** Keep them off anything round, and
  consider another pattern, because a ball with claw marks is a real team's mark.
- **The error pages always show Juno**, whichever hero was chosen.
- **Captions can cover part of the rim** on upright phones, when a parent has turned them on.
- **Moves are still pictures.** They slide, squash and swap. There is no running or hanging picture.
- **Sound is a stand-in.** The designs use browser speech and simple tones, not recorded
  clips, crowd or music.
- **Two requirements need a decision.** See [Requirements to update](design-rounds/round-02.md#requirements-to-update).
- **Nobody has tested it with children or with people who use assistive technology.**

Missing pictures are listed in the [art notes](art/README.md#pictures-still-missing).

## Before designing

- Take the look from the brief, [Foundations](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=cgg6cFsLUBXgCof791tTR2) and the
  [art notes](art/README.md). The project started from the workspace's default environment,
  which carries another product's code and design system. Do not use those.
- Never draw a character, court or scene in code. Only small controls, hints and the logo
  are vector.
- Copy `shared/round-2` to start the next round, so that earlier rounds stay as they were scored.
