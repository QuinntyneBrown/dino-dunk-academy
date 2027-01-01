# Design scoreboard

Each round is scored with the [research rubric](../research/design-benchmark.md#scoring-rubric).
A round passes at 90 or more, with no criterion below 75% of its points.

| Round | Date | Score | Result | Designs |
| --- | --- | --: | --- | --- |
| 0 | 2026-12-31 | **69** | Does not pass | [Baseline](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=eDHEXJBGN7s1gSs5ugfVhE), [states](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=kdHGvF3azNwEEYTx8EANQw) |

For comparison, the best similar apps scored 84 (Pok Pok) and 82 (Sago Mini Jinja's Garden).
Round 0 starts faster than both and is behind on craft, motion and sound.

## Round 0

This is the version that replaced the one the owner rejected. The owner has not reviewed it.

Two AI reviewers scored it. The second saw the pictures and the rubric, but not the first
scores. No criterion differed by more than a quarter, and the recorded score is the lower
of the two.

| Criterion | Points | First | Second | Recorded | Why |
| --- | --: | --: | --: | --: | --- |
| Start | 10 | 9 | 10 | 9 | Two taps to the first basket and no choices before it. Not yet timed with a child |
| Core loop | 10 | 8 | 7 | 7 | The answer is the shot, but the ball never leaves her hand and every answer plays the same move |
| Recovery | 8 | 7 | 7 | 7 | A kind miss, a hint, another try and a shown answer. A spelling miss has only a spoken hint |
| Independence | 7 | 5 | 5 | 5 | Almost nothing to read, but the voice is a stand-in and two icons are hard to guess |
| Focus | 10 | 8 | 8 | 8 | One thing to do on each screen. The trail shows many locks, and arena lights compete with the sum |
| Craft | 10 | 6 | 5 | 5 | Rendered characters and places, but faces are alike, poses are few and the light does not match the scene |
| Type and colour | 5 | 4 | 4 | 4 | Large, clear numbers and letters. The arena and daytime palettes do not fully join up |
| Motion and sound | 5 | 2 | 2 | 2 | Still pictures that hop. Simple tones, no crowd and no music |
| Logo | 10 | 6 | 6 | 6 | Works in one colour and at 16 px. It reads as a cracked ball before a dino |
| Wordmark | 10 | 8 | 7 | 7 | Custom letters, with the ball dropping into the u. "academy" is weaker |
| Accessibility | 10 | 7 | 6 | 6 | Keyboard, captions, reduced motion and no automated faults. Never tested with people |
| Originality | 5 | 4 | 3 | 3 | Girls, dinos and answers that are the ball. The map, stars and locks are familiar |
| **Total** | **100** | **74** | **70** | **69** | |

Below 75% of their points: Core loop, independence, craft, motion and sound, logo, wordmark, accessibility and originality.

### Checked

| Check | Result |
| --- | --- |
| First basket, by taps only | 2 taps and about 1.5 seconds on phone and desktop, by script |
| Whole flow on phone, desktop and keyboard | 20 of 20 checks passed |
| Automated WCAG 2.2 A and AA rules, 87 states | No faults on a phone in Home Court. In Night Game on a desktop, one false alarm: the tool compares the outline of the white numbers with their shadow, not the numbers with the outline |
| Layout, 90 states on desktop and 87 on a phone; 30 key states on a landscape phone and a tablet | Every control inside the screen, except that the waiting player's button passes the edge by up to 8 px on upright phones and tablets |

A script cannot show whether a child enjoys it or understands it. Nobody has watched one play.

### Most valuable next steps

1. Animate a real shot, from release to net, with a different move for each answer.
2. Give each hero her own face and attitude, and the dinos more than one pose.
3. Match the light on the characters to each court, and keep their feet on the floor in Number Dunk.
4. Use recorded voice, crowd, ball and net sounds.
5. Show a hint for a spelling miss, and make the hint button easier to understand.
6. Make the dino in the logo easier to see.

### Faults to fix

| Screen | Fault |
| --- | --- |
| Number Dunk, Big Game | The ball is still in her hand after she scores |
| Number Dunk, `shown` with skip counting | The number line still ends in "?" |
| Number Dunk, Spell and Score | The hoop is mostly cut off on a landscape phone |
| Choose Hero | Mei's ponytail looks solid, and Juno has a pale mark beside one eye |
| Locker Room, `courts` | The two open courts look almost the same |
| Time Out | The dino cheers when something has gone wrong, because it has only one pose |

The second reviewer also found the hint button cut off on phones, and replay shown larger
than moving on after a good round. Both are fixed in round 0.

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
| [Big Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=m2yPNWaDRyojHyxKdYv8pM) | [big-game.webp](round-0/big-game.webp) |
| [Round Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=b1eYfrRYbRtsUc5jcMkhD4) | [round-result.webp](round-0/round-result.webp) |
| [Match Result](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=jecAD57ykqqqxoNw2jAHZs) | [match-result.webp](round-0/match-result.webp) |
| [Locker Room](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=fNeGz7hWmNkjqHjD5wLPVz) | [locker-room.webp](round-0/locker-room.webp) |
| [Parent Corner](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=egaaHDfL1tD4ZmqY1S4BdE) | [parent-corner.webp](round-0/parent-corner.webp) |
| [Time Out](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=pikhnaG9vhRAEQSZTQgrs3) | [time-out.webp](round-0/time-out.webp) |
| [Logo](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=ip6LgJ7f4BXtpnupS3MX2H) | [logo.webp](round-0/logo.webp) |
| [Wordmark](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=wkYEdVEHcTFeNf4TmgNz99) | [wordmark.webp](round-0/wordmark.webp) |
| [Eight screens on a phone, Night Game](https://www.magicpatterns.com/os/wh2Ct4B5odTSuhJCEh5cgE?file=vKkjjajgGyehWuzfmwqg8T) | [phone-night.webp](round-0/phone-night.webp) |
