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
| Current round | Round 0, scored in the [scoreboard](design-rounds/scoreboard.md) |

The link uses the project ID, not its name. Use this project for all design work,
and do not create a second one.

Round 0 is the second version. The owner rejected the first on 31 December 2026, and
none of its characters, courts or scenes remain. The owner has not reviewed this one.

## Start here

| Item | Kind | Notes |
| --- | --- | --- |
| [Round 0 Baseline](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=eDHEXJBGN7s1gSs5ugfVhE) | Canvas | Brand, design system and every screen |
| [Round 0 States](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=kdHGvF3azNwEEYTx8EANQw) | Canvas | One row per screen: every state below, then phone, other theme, keyboard focus and captions |
| [Round 0 Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vKkjjajgGyehWuzfmwqg8T) | Design | The screens joined into one playable flow |
| [Round 0 Brand](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=aPCTpYusbbRQfSbuYRraet) | Design | [Logo](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ip6LgJ7f4BXtpnupS3MX2H) and [Wordmark](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=wkYEdVEHcTFeNf4TmgNz99) |
| [Round 0 Design System](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=mYcBwynZ5WAUkHcJxkYyUY) | Design | [Foundations](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=eK6XH6dhcEN9q4zcP2pfQD), [Characters and Courts](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=qY8oXAZWU7dfUxGX3aeHSh) and [Components](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=tNKX17KYwjWNGPn4g5AMV6) |
| [Project Brief](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=d7qDqCCapf6WBbMkK8ETp2) | Document | Copy of the [project brief](project-brief.md). The repository's file is the original |

Pictures of the main screens are in [design-rounds/round-0](design-rounds/round-0/). The
characters, courts and prizes come from [art/cutouts](art/cutouts/), described in the
[art notes](art/README.md).

## Pages

Open a screen and pick a state from its `state` control. Every state is also laid out on
[Round 0 States](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=kdHGvF3azNwEEYTx8EANQw).

| Page | States | Main action |
| --- | --- | --- |
| [Tip-off](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jabJ5dacdYjrWf9NXLKaaN) | `first-visit`, `loading`, `returning`, `continue` | Start the first shot, or carry on |
| [First Shot](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jXHN9r1w6NtCjuzNam7tRN) | `ready`, `demo`, `shooting`, `scored` | Tap the ball and score |
| [Choose Hero](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jZmt5sGqQwcYWrv5TG8PCa) | `choosing`, `chosen`, for each of four heroes | Keep this hero, or see another |
| [Choose Teammate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=nYfQrBR4JACCfRoBiSh1yu) | `choosing`, `chosen`, for each of two dinos | Keep this teammate, or see another |
| [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=o5PFi6xuAvMduertagWtTn) | `first-visit`, `playing`, `trail`, `court-details`, `closed-court`, `league-finished`, `league-trail`, `early-league`, `season-finished` | Play the next court |
| [Number Dunk](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=tMjRaiazSYaLHbUCkiLNDQ) | `loading`, `ask`, `nudge`, `hint`, `miss`, `shown`, `flair`, `scored`, with ten question types and an optional timer | Answer, and the answer is the shot |
| [Spell and Score](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=mawJ4zUkFiR5KYYZfL7miL) | `listen`, `ready`, `partway`, `dragging`, `hint`, `miss`, `shown`, `complete`, with five words | Put the next letter in the hoop |
| [Big Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=m2yPNWaDRyojHyxKdYv8pM) | `intro`, `number`, `spelling`, `special-earned`, `special-ready`, `special-move`, `final`, `final-basket` | Answer each play of the match |
| [Round Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=b1eYfrRYbRtsUc5jcMkhD4) | One, two and three stars | Next play, or the map |
| [Match Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jecAD57ykqqqxoNw2jAHZs) | `celebrate`, `stars`, `reward`, `trophy`, `next` | Go on, one thing at a time |
| [Locker Room](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=fNeGz7hWmNkjqHjD5wLPVz) | `home`, `heroes`, `teammates`, `outfits`, `jerseys`, `shoes`, `hair`, `trails`, `courts`, `how-to-earn`, `stickers`, `no-stickers` | Open one shelf and choose |
| [Adult Gate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vLu4P7ENsg5uFGe1H8Kqsv) | `empty`, `typed`, `wrong` | An adult answers a sum |
| [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE) | `summary`, `no-progress`, `progress`, `settings`, `details`, `details-copied`, `reset`, `reset-busy`, `reset-failed`, `not-saving`, `unreadable-progress`, `offline-ready`, `offline-unavailable` | Read the summary, or open one section |
| [Time Out](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=pikhnaG9vhRAEQSZTQgrs3) | `loading`, `paused`, `not-ready`, `game-error`, `error-again`, `not-found`, `no-script` | Carry on, try again or go to the map |

## Dialogs

| Dialog | Opens from | Design and state |
| --- | --- | --- |
| Court details | An open court on the trail | [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=o5PFi6xuAvMduertagWtTn), `court-details` |
| Closed court | A closed court on the trail | [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=o5PFi6xuAvMduertagWtTn), `closed-court` |
| How to earn it | A dashed item in the locker room | [Locker Room](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=fNeGz7hWmNkjqHjD5wLPVz), `how-to-earn` |
| Erase progress | Settings in the parent corner | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE), `reset`, `reset-busy`, `reset-failed` |

Each closes with one tap or Escape, and focus returns to where it was.

## Notifications

| Message | When | Design and state |
| --- | --- | --- |
| Progress is not being saved | Storage is blocked or full | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE), `not-saving` |
| Earlier progress could not be read | Storage is damaged | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE), `unreadable-progress` |
| Ready to play offline, or not | After the first load | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE), `offline-ready`, `offline-unavailable` |
| Details copied | An adult copies the problem report | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE), `details-copied` |
| Progress was not erased | Erasing fails | [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE), `reset-failed` |
| Wrong sum | An adult mistypes | [Adult Gate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vLu4P7ENsg5uFGe1H8Kqsv), `wrong` |
| Speech captions | A parent turns them on, or the voice cannot be heard | Every play screen, `captions` control |
| Basket, near miss and hint | During play, for screen readers | [Number Dunk](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=tMjRaiazSYaLHbUCkiLNDQ), `scored`, `miss`, `hint` |

## Coverage

| Condition | Where it is designed |
| --- | --- |
| Desktop and mobile | Every state on desktop, upright phone, landscape phone and tablet |
| Home Court and Night Game | Every screen has a `theme` control. The title and Big Game stay in the arena in both |
| Keyboard focus | Every screen with a `focus` control, and the focus column of [Round 0 States](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=kdHGvF3azNwEEYTx8EANQw) |
| Empty | [Locker Room](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=fNeGz7hWmNkjqHjD5wLPVz) `no-stickers`; [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE) `no-progress`; [Adult Gate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vLu4P7ENsg5uFGe1H8Kqsv) `empty`; [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=o5PFi6xuAvMduertagWtTn) `first-visit` |
| Loading | [Tip-off](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jabJ5dacdYjrWf9NXLKaaN) and [Number Dunk](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=tMjRaiazSYaLHbUCkiLNDQ) `loading`; [Time Out](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=pikhnaG9vhRAEQSZTQgrs3) `loading`, `not-ready`; [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE) `reset-busy` |
| Error | [Time Out](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=pikhnaG9vhRAEQSZTQgrs3) `game-error`, `error-again`, `not-found`, `no-script`; [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE) `reset-failed`, `not-saving`, `unreadable-progress` |
| Success | `scored`, `complete` and `final-basket` on the play screens; [Round Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=b1eYfrRYbRtsUc5jcMkhD4); [Match Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jecAD57ykqqqxoNw2jAHZs) |
| Reduced motion | The `reducedMotion` control: the same poses, held still |

## Flow audit against the brief

| Part of the [first version](project-brief.md#first-version) | Design | Result |
| --- | --- | --- |
| 1. Tip-off | [Tip-off](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jabJ5dacdYjrWf9NXLKaaN), [First Shot](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jXHN9r1w6NtCjuzNam7tRN), [Choose Hero](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jZmt5sGqQwcYWrv5TG8PCa), [Choose Teammate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=nYfQrBR4JACCfRoBiSh1yu) | Two taps to the first basket. The hero is chosen afterwards |
| 2. Number Dunk | [Number Dunk](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=tMjRaiazSYaLHbUCkiLNDQ), [Round Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=b1eYfrRYbRtsUc5jcMkhD4) | Every league has question types. A first miss gets a hint and another try, a second shows the answer |
| 3. Spell and Score | [Spell and Score](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=mawJ4zUkFiR5KYYZfL7miL), [Round Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=b1eYfrRYbRtsUc5jcMkhD4) | Tap, drag or type letters in order, with a picture where one exists. The drop target is the visible rim and net. A first miss keeps two letters large to choose from, a second shows the letter |
| 4. Big Game | [Big Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=m2yPNWaDRyojHyxKdYv8pM), [Match Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jecAD57ykqqqxoNw2jAHZs) | Mixes both skills, with one special and a last shot |
| 5. Season map | [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=o5PFi6xuAvMduertagWtTn) | Twelve courts in four leagues on one path |
| 6. Locker room | [Locker Room](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=fNeGz7hWmNkjqHjD5wLPVz) | Everything is earned. Nothing is for sale |
| 7. Parent corner | [Adult Gate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vLu4P7ENsg5uFGe1H8Kqsv), [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE) | Summary first, then progress, settings and details |

## Known gaps

- **Outfits are not shown on the heroes.** A chosen jersey or pair of shoes appears as a
  large picture beside her. Wearing it needs a render for each outfit.
- **The twelve courts look alike.** They are views of one city, and play uses two courts:
  the arena and one neighbourhood court.
- **No hero with a visible disability yet.** The detailed design asks for six heroes and
  four dinos. Round 0 has four and two, and a rival.
- **The ball stays in her hand** after it should have gone through the hoop.
- **Only Juno has a picture for a problem**, so she appears on the error pages whichever hero was chosen.
- **A long hint can cover part of the rim** in Number Dunk on upright phones and tablets. Numbers are tapped there, not dragged.
- **Sound is a stand-in.** The designs use browser speech and simple tones, not recorded
  clips, crowd or music.
- **Other faults** found in review are in the [scoreboard](design-rounds/scoreboard.md#faults-to-fix).
- **Nobody has tested it with children or with people who use assistive technology.**

Missing pictures are listed in the [art notes](art/README.md#pictures-still-missing).

## Before designing

- Take the look from the brief, [Foundations](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=eK6XH6dhcEN9q4zcP2pfQD) and the
  [art notes](art/README.md). The project started from the workspace's default environment,
  which carries another product's code and design system. Do not use those.
- Never draw a character, court or scene in code. Only small controls, hints and the logo
  are vector.
- Copy `shared/round-0` to start the next round, so that round 0 stays as it was scored.
