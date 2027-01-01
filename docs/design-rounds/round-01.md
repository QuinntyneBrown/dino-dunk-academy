# Design round 1: one court, one ball

2027-01-01. Focus: remove steps, decisions and fields until the first right answer comes as
fast as possible. Scores use the [research rubric](../research/design-benchmark.md#scoring-rubric).

**Result: 74 of 100, against 69 for round 0.** Every step before the first right answer
that could go is gone, the ball now really goes in, and round 1 is **the best version so far**. It does
not pass: a pass is 90, with no criterion below 75% of its points. Pok Pok, the best similar app, scored 84.

![Round 0 and round 1 on desktop](round-1/compare-desktop.webp)

## The five biggest weaknesses before this round

Round 0 was the best version. Looking at it afresh:

1. **Seven taps and three decisions came before the first right answer.** Play, shoot, pick a
   hero, pick a dino, open the map, pick a game, and then answer.
2. **The ball never left her hand.** An answer changed the picture, but no shot went in, so a
   sum did not feel like a basket.
3. **Menus stood between plays.** After a round came a result, then the map, then a dialog. A
   won match needed about five "next" taps.
4. **The cast were stickers.** They floated above the floor, and the dino cheered even at a miss.
5. **The logo looked like a cracked ball, not a dinosaur**, and "academy" was lost in the crowd.

## The idea

**The whole game happens on one court, with one hoop and one ball.** You never leave it to
reach the next play. Every choice is a pass: pass to a girl, pass to a dino, pass the answer.

| Step | Round 0 | Round 1 |
| --- | --- | --- |
| Open the game | Tap Play, then shoot | Tap the giant ball. It flies in |
| Choose a hero | Arrows, then a tick | Tap one of four girls. The ball flies to her |
| First question | Dino, map and game first | It is already there |
| Right answer | She holds a ball and the net moves | The answer ball goes to her, to the rim and through the net |
| Near miss | The dino cheers | The ball rattles out, and both make a kind "nearly!" face |
| Shown answer | Wrong answers stay, faded | Only the right ball is left |
| End of a round | Result, map, dialog | The ball is the way on |
| Choose a dino | Before the first play | After the first round, when a helper means something |

## Steps

Counted by the same kind of script in Chromium. Figures marked * were read from the flow, not run.

| Measure | Round 0 | Round 1 |
| --- | --: | --: |
| Taps to the first basket | 2 | **1** |
| Taps to the first right learning answer | 7 | **3** |
| Decisions before that answer, not counting the answer | 3 | **1** |
| Typed fields before play | 0 | 0 |
| Taps from the end of a round to the next answer | 4* | **2** |
| Taps from winning a match to playing the next court | 8* | **1** |

The tap on the ball scores by itself, so there is nothing to learn before the first basket.

## Against the tenfold measures

From the [research](../research/design-benchmark.md#the-tenfold-goal).

| # | Measure | Target | Round 1 |
| --- | --- | --- | --- |
| 1 | Actions to the first basket | 2 | 1, against 20 in Mathsframe |
| 2 | Wait until the child can act | 1 s | Not measured. The prototype loads its pictures from the internet |
| 3 | Actions between an answer and its basketball | 0 | 0 |
| 4 | Decisions before the first basket | 0 | 0 |
| 5 | Typed fields before play | 0 | 0 |
| 6 | Time to the first basket | Under 10 s | About 1.5 s by script, after loading. Not timed with a child |
| 7 | Words a child must read in Rookie | 0 | 0. Everything is spoken or shown |
| 8 | Taps to continue after a break | 1 | 1 |
| 9 | Prompts to pay, sign up or watch adverts | 0 | 0 |
| 10 | Misses offered a hint and another try | 100% | 100% of the ten question types and five words |

## Interface, UX, logo and wordmark

- **Interface.** One camera for every play, by day or at night. Everyone stands on the floor at one
  scale, the balls lie on free floor, and a basket clears the court.
- **UX.** Direct choices replace arrows, ticks and dialogs. The dino is the hint button, and it
  listens, worries or cheers with the play.
- **Logo.** New. The **d is a dinosaur**: its round body is the ball and its neck is the stem. It works
  in one colour. At 24 px and below it drops the seams and smile and keeps the eye.
- **Wordmark.** The first d is the same dinosaur, looking over at the ball that drops into the u.
  "academy" is heavier, and by day a white edge lifts the name off the towers.

| Logo | Wordmark |
| --- | --- |
| ![The d-shaped dinosaur logo at several sizes](round-1/logo.webp) | ![The wordmark](round-1/wordmark.webp) |

## Score

Three AI reviewers, working separately, scored it four times from pictures, slowed frames and logs.
They did not play the build or hear it, and were not shown the scores already on record.

- **A and B** scored the first build.
- Then we fixed the near miss, the dunk, the shown answer, the small logo and the name by day.
- **A** scored again. **C**, who was new, scored both rounds.

The recorded score is the lower final mark on each row, as in round 0. Two small fixes came later
and are not counted: she asks for the ball while the answer is shown, and Rex stands clear of the answers.

| Criterion | Points | Round 0 | A, first | B, first | A, final | C, final | **Recorded** | Why |
| --- | --: | --: | --: | --: | --: | --: | --: | --- |
| Start | 10 | 9 | 10 | 10 | 10 | 10 | **10** | One tap scores, with no choice before it |
| Core loop | 10 | 7 | 8 | 8 | 8 | 8 | **8** | The answer is the ball that goes in. She picks it, then watches |
| Recovery | 8 | 7 | 7 | 6 | 8 | 7 | **7** | Both friends react kindly, and the shown answer leaves one ball |
| Independence | 7 | 5 | 5 | 6 | 5 | 6 | **5** | Nothing to read, but the voice is a stand-in and the map icon is hard to guess |
| Focus | 10 | 8 | 8 | 8 | 8 | 8 | **8** | One question and big balls. Arena lights still compete |
| Craft | 10 | 5 | 6 | 7 | 6 | 7 | **6** | On the floor and at one scale, but the girls look like one model |
| Type and colour | 5 | 4 | 4 | 4 | 4 | 4 | **4** | Large, clear numbers on busy backgrounds |
| Motion and sound | 5 | 2 | 3 | 3 | 3 | 3 | **3** | Real flight, net and bounce. Bodies still swap poses |
| Logo | 10 | 6 | 7 | 7 | 7 | 7 | **7** | Clearly a dinosaur with a ball body. Weak at 16 px |
| Wordmark | 10 | 7 | 7 | 8 | 7 | 8 | **7** | The dino d belongs to the game. Its head fills in when small |
| Accessibility | 10 | 6 | 6 | 5 | 7 | 6 | **6** | Keyboard, reduced motion and no layout faults. Never tested with people |
| Originality | 5 | 3 | 4 | 3 | 4 | 3 | **3** | A fresh join of two known ideas |
| **Total** | **100** | **69** | **75** | **75** | **77** | **77** | **74** | |

B and C also scored round 0 from the same pictures, and both gave it 66. So side by side the gain
was **9 points, then 11**, and both called round 1 significantly better. Against the
recorded scores it is 5. No criterion fell.

Below 75% of their points: independence, craft, motion and sound, logo, wordmark, accessibility and originality.

**Where round 0 is still better**, according to the reviewers: its packed arena opening is more exciting
than the daytime park, one large hero has more presence than four small ones, and its spelling balls are larger.

## Checks

All in Chromium, on the final build.

| Check | Result |
| --- | --- |
| Whole flow: opening, a miss, number round, dino, three spelling words, Big Game, next court | Finished by taps on a phone, by keyboard on desktop and with reduced motion. 24 actions each, no errors and nothing covered |
| First basket | 1 tap, and "You scored!" 1.4 to 1.6 s after the page was ready |
| Layout, 123 states each on desktop, upright phone, landscape phone and upright tablet | Every control is on screen, uncovered and at least 43 px. Answers ready to tap are at least 64 px. Nothing covers the rim |
| Automated WCAG 2.2 A and AA rules, 123 states on desktop (Home Court) and phone (Night Game) | One report, on the outlined question in 16 states. It is the same false alarm as in round 0: the letters against their own outline measure 17.7:1 and 10.9:1 |
| Magic Patterns type check | Clean |
| Pictures load from this repository, with no local copies | All three walkthroughs above ran this way, and no request failed |

Nobody has tested it with children, or with people who use assistive technology. No person has reviewed it.

## Requirements to update

These need the owner's decision. Neither the brief nor the requirements have changed.

| Requirement | It says | Round 1 |
| --- | --- | --- |
| [L2-001](../specs/L2.md#l2-001-reach-the-first-basket-in-two-taps) | One play button, then one tap to shoot | The ball is the play button. One tap does both |
| [L2-003](../specs/L2.md) | The dino is chosen straight after the hero | The dino is chosen after the first round |
| Opening in a packed arena | The first scene is the arena | Home Court opens by day on the neighbourhood court. Night Game opens in the arena |

## Still weak

- The four girls share nearly one face and build, and Mei's ponytail looks like a loose cap.
- She waits with both arms up, which looks like winning before she has answered.
- The dunk is two still poses. At the rim she hides the hoop for a moment.
- Nothing but the voice says "tap a girl" on the choosing screen, and on phones the front pair
  cover the feet of the pair behind.
- The daytime opening is calmer than the packed arena.
- After a spelling miss the other letters shrink sharply and leave a gap.
- The jerseys are lumpy, and a chosen one is not worn by the hero.
- The logo at 16 px is a small orange shape, with no ball to see.
- With captions on, a caption can cover part of the rim on upright phones.
- Sound is browser speech and simple tones.

## Next

1. Give each girl her own face, build and way of moving. They still look like one model.
2. Render real movement: a run, a jump and a landing, not two still poses.
3. Use recorded voice, crowd and net sounds.
4. Bring the excitement of the packed arena to the daytime opening.
5. Match the light on the characters to the day court, where their red rim light looks wrong.

## Designs

| Item | Link |
| --- | --- |
| Every screen | [Round 1 One Court](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=knwmZQpJZxXM7wHDiUttLD) |
| Every state, both themes, phone and desktop | [Round 1 States](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=hn52qAMVqKkkWmgiku4hx6) |
| The playable flow | [Round 1 Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=rSwAxfe1BAAuUTVw19PgQm) |
| Logo and wordmark | [Round 1 Brand](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=wzPDA3ubMHZdtVZgPJjmBo) |
| Rules, components, characters and courts | [Round 1 Design System](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=q7EZbsVpnEqvo9cWG33Gi9) |

The [design index](../designs.md) links each screen. Round 0 is unchanged:
[Baseline](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=eDHEXJBGN7s1gSs5ugfVhE) and
[States](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=kdHGvF3azNwEEYTx8EANQw).

## Pictures

| Picture | Shows |
| --- | --- |
| [compare-desktop.webp](round-1/compare-desktop.webp), [compare-phone.webp](round-1/compare-phone.webp) | Both rounds side by side |
| [desktop-play.webp](round-1/desktop-play.webp) | Opening, choosing and Number Dunk |
| [desktop-rounds.webp](round-1/desktop-rounds.webp) | Round end, spelling and Big Game |
| [desktop-rest.webp](round-1/desktop-rest.webp) | Map, locker room, parent corner and an error |
| [phone.webp](round-1/phone.webp), [landscape-phone.webp](round-1/landscape-phone.webp) | Phones |
| [flight.webp](round-1/flight.webp) | A right answer becoming a dunk, slowed down |
