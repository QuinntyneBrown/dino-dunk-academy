# Design scoreboard

Each round is scored with the [research rubric](../research/design-benchmark.md#scoring-rubric).
A round passes at 90 or more, with no criterion below 75% of its points.

| Round | Date | Score | Result | Designs |
| --- | --- | --: | --- | --- |
| 0 | 2026-12-31 | **69** | Does not pass | [Baseline](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=eDHEXJBGN7s1gSs5ugfVhE), [states](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=kdHGvF3azNwEEYTx8EANQw) |
| 1 | 2027-01-01 | **74** | Does not pass | [One Court](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=knwmZQpJZxXM7wHDiUttLD), [states](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=hn52qAMVqKkkWmgiku4hx6) |
| 2 | 2027-01-01 | **76** | Does not pass. Best so far | [First Play](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=mrNi43bqypEQ65QXf8sb1g), [states](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=fjPUtjyyffWqiXtVjYBH3R) |

For comparison, the best similar apps scored 84 (Pok Pok) and 82 (Sago Mini Jinja's Garden).
**Round 2 is the best version so far.** Start the next round from it. It starts faster than both of
those apps and is behind them on craft, sound and a distinctive world.

## Round 2

A new logo and wordmark, and the logo comes to life as Bounce, the dinosaur a child taps to start.
The [round 2 record](round-02.md) has the concepts, changes, scores, checks and next steps.

| | Round 1 | Round 2 |
| --- | --: | --: |
| Recorded score, the lowest mark on each row | 74 | **76** |
| The same rule, with only this round's final reviewers | 70 | 76 |
| Side by side, reviewer A | 71 | 77 |
| Side by side, reviewer B | 71 | 79 |
| Side by side, reviewer C | 71 | 76 |
| Logo, all three reviewers | 6 | 8 |
| Taps to the first right answer | 3 | 3 |

## Round 1

The whole game now happens on one court with one ball. The first right answer takes 3 taps, not 7.
The [round 1 record](round-01.md) has the weaknesses, changes, scores, checks and next steps.

| | Round 0 | Round 1 |
| --- | --: | --: |
| Recorded score, the lowest mark on each row | 69 | **74** |
| Side by side, first paired reviewer | 66 | 75 |
| Side by side, second paired reviewer, after fixes | 66 | 77 |
| Taps to the first basket | 2 | 1 |
| Taps to the first right answer | 7 | 3 |

## Round 0

This is the version that replaced the one the owner rejected. The owner has not reviewed it.

Three AI reviewers scored it. The second and third saw the pictures and the rubric, but not
the earlier scores. The third came after a round of fixes to dragging, hints, error pages and
the hoop, and judged from pictures without playing the build. The recorded score is the lowest
of the three. No criterion differed by more than a quarter, and the fixes did not raise the total.

| Criterion | Points | First | Second | Third | Recorded | Why |
| --- | --: | --: | --: | --: | --: | --- |
| Start | 10 | 9 | 10 | 9 | 9 | Two taps to the first basket and no choices before it. Not yet timed with a child |
| Core loop | 10 | 8 | 7 | 7 | 7 | The answer is the shot, but the ball never leaves her hand and every answer plays the same move |
| Recovery | 8 | 7 | 7 | 7 | 7 | A kind miss, a hint, another try and a shown answer. The dino cheers even after a miss |
| Independence | 7 | 5 | 5 | 5 | 5 | Almost nothing to read, but the voice is a stand-in and two icons are hard to guess |
| Focus | 10 | 8 | 8 | 8 | 8 | One thing to do on each screen. The trail shows many locks, and arena lights compete with the sum |
| Craft | 10 | 6 | 5 | 6 | 5 | Rendered characters and places, but faces are alike, poses are few and the light does not match the scene |
| Type and colour | 5 | 4 | 4 | 4 | 4 | Large, clear numbers and letters. The arena and daytime palettes do not fully join up |
| Motion and sound | 5 | 2 | 2 | 2 | 2 | Still pictures that hop. Simple tones, no crowd and no music |
| Logo | 10 | 6 | 6 | 6 | 6 | Works in one colour and at 16 px. It reads as a cracked ball before a dino |
| Wordmark | 10 | 8 | 7 | 7 | 7 | Custom letters, with the ball dropping into the u. "academy" is weaker |
| Accessibility | 10 | 7 | 6 | 6 | 6 | Keyboard, captions, reduced motion and no automated faults. Never tested with people |
| Originality | 5 | 4 | 3 | 3 | 3 | Girls, dinos and answers that are the ball. The map, stars and locks are familiar |
| **Total** | **100** | **74** | **70** | **70** | **69** | |

Below 75% of their points: Core loop, independence, craft, motion and sound, logo, wordmark, accessibility and originality.

### Checked

All checks ran in Chromium against the same final build.

| Check | Result |
| --- | --- |
| First basket, by taps only | 2 taps and about 2 seconds on phone and desktop, by script |
| Whole flow on phone, desktop and keyboard | 20 of 20 checks passed |
| Dragging, hints and shown answers | 176 of 176 checks passed. Letters were dropped on the visible rim and net in Spell and Score, by day and by night, and in Big Game, at eight screen sizes: two laptops, two upright phones, two landscape phones and a tablet each way. The version before these fixes passed 65 |
| Automated WCAG 2.2 A and AA rules, 92 states | The tool reports seven states in each theme, all false alarms. It compares the outline of the large question with what is behind it. The letters against their own outline measure 17.7:1 in white and 10.9:1 in purple |
| Layout, 92 states on desktop, upright phone, landscape phone and tablet | Every control is inside the screen, and every active one is at least 43 px |

A script cannot show whether a child enjoys it or understands it. Nobody has watched one play.

### Most valuable next steps

1. Animate a real shot, from release to net, with a different move for each answer.
2. Give the dinos asking, thinking and near-miss poses, and each hero her own face and attitude.
3. Match the light on the characters to each court, and keep their feet on the floor in Number Dunk.
4. Use recorded voice, crowd, ball and net sounds.
5. Show fewer locks on the whole trail, and make the hint button easier to understand.
6. Make the dino in the logo easier to see.

### Faults to fix

| Screen | Fault |
| --- | --- |
| First Shot, Number Dunk, Big Game | The ball is still in her hand as she shoots and after she scores. On phones she also covers part of the hoop |
| All play screens | The dino cheers when it asks, when she misses and when she scores, because it has only one pose |
| Number Dunk | A long hint covers part of the rim on upright phones and tablets |
| Tip-off | On an upright tablet the play ball touches the hero and the dino |
| Season Map, `trail` | On a landscape phone the locks cover the courts |
| Locker Room, `jerseys` | On a phone the large jersey runs behind the choices |
| Locker Room, `courts` | The two open courts look almost the same |
| Adult Gate | On a landscape phone most of the keypad is below the fold |
| Choose Hero | Mei's ponytail looks solid, and Juno has a pale mark beside one eye |

### Fixed in round 0 after review

- A letter dropped on the hoop now counts. Before, the drop target was away from the picture, and a fast flick was lost.
- The whole rim and net show on landscape phones, and hang clear of the question on upright ones.
- A spelling miss keeps two letters large, and captions name them. The other letters step back at
  full colour, because a faded ball means a wrong answer.
- A shown answer fills in every "?".
- The error pages show Juno's surprised face and a ball that rolled away, not a cheering dino.
- The waiting player and the teammate stay inside the screen.
- The hint button is no longer cut off on phones, and moving on is larger than replay after a good round.

### Pictures

| Screen | Picture |
| --- | --- |
| [Tip-off](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jabJ5dacdYjrWf9NXLKaaN) | [tip-off.webp](round-0/tip-off.webp) |
| [First Shot](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jXHN9r1w6NtCjuzNam7tRN) | [first-shot.webp](round-0/first-shot.webp) |
| [Choose Hero](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jZmt5sGqQwcYWrv5TG8PCa) | [choose-hero.webp](round-0/choose-hero.webp) |
| [Choose Teammate](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=nYfQrBR4JACCfRoBiSh1yu) | [choose-teammate.webp](round-0/choose-teammate.webp) |
| [Season Map](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=o5PFi6xuAvMduertagWtTn) | [season-map.webp](round-0/season-map.webp) |
| [Season Map, whole trail](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=o5PFi6xuAvMduertagWtTn) | [season-trail.webp](round-0/season-trail.webp) |
| [Number Dunk](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=tMjRaiazSYaLHbUCkiLNDQ) | [number-dunk.webp](round-0/number-dunk.webp) |
| [Spell and Score](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=mawJ4zUkFiR5KYYZfL7miL) | [spell-and-score.webp](round-0/spell-and-score.webp) |
| [Spell and Score, hint after a miss](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=mawJ4zUkFiR5KYYZfL7miL) | [spelling-hint.webp](round-0/spelling-hint.webp) |
| [Big Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=m2yPNWaDRyojHyxKdYv8pM) | [big-game.webp](round-0/big-game.webp) |
| [Round Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=b1eYfrRYbRtsUc5jcMkhD4) | [round-result.webp](round-0/round-result.webp) |
| [Match Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jecAD57ykqqqxoNw2jAHZs) | [match-result.webp](round-0/match-result.webp) |
| [Locker Room](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=fNeGz7hWmNkjqHjD5wLPVz) | [locker-room.webp](round-0/locker-room.webp) |
| [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE) | [parent-corner.webp](round-0/parent-corner.webp) |
| [Time Out](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=pikhnaG9vhRAEQSZTQgrs3) | [time-out.webp](round-0/time-out.webp) |
| [Logo](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ip6LgJ7f4BXtpnupS3MX2H) | [logo.webp](round-0/logo.webp) |
| [Wordmark](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=wkYEdVEHcTFeNf4TmgNz99) | [wordmark.webp](round-0/wordmark.webp) |
| [Eight screens on a phone, Night Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vKkjjajgGyehWuzfmwqg8T) | [phone-night.webp](round-0/phone-night.webp) |
| [Four screens on a landscape phone](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vKkjjajgGyehWuzfmwqg8T) | [landscape-phone.webp](round-0/landscape-phone.webp) |
