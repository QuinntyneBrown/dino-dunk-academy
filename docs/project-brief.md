- **Display name:** Dino Dunk Academy
- **Repository name:** dino-dunk-academy
- **Repository:** https://github.com/QuinntyneBrown/dino-dunk-academy
- **Template:** QuinntyneBrown/bozza
- **Brief source:** supplied by the owner and preserved below as written

---

# Dino Dunk Academy

A beautiful, joyful basketball game that teaches numbers and spelling to children aged 6 to 9. It is designed first for girls who love basketball. The player joins a dino basketball academy in Toronto, trains with friendly dinosaur teammates and wins games by solving number and spelling plays.

## Who it is for
- Primary: a 6-year-old who is only starting to read. She must be able to open the game and be having fun within 10 seconds, alone, with no typing, account, setup or reading.
- Also: children of 7, 8 and 9, who need real challenge. The same child should be able to grow through the game for three years.
- Secondary: a parent who wants to see progress and change settings.

## Look and feel
- Toronto Raptors inspired: red, black, white and silver with throwback purple, dinosaurs, claw marks, a Toronto skyline, a roaring home crowd and the excitement of a first big-arena game. Make it beautiful, warm and sparkling, with confetti, glowing courts, expressive characters and satisfying motion.
- Use original artwork, names and marks only. Do not include official Raptors or NBA logos, wordmarks, jerseys, mascot, player names, likenesses, broadcast audio or photos, and do not imply endorsement.
- Girl heroes lead the team, with varied skin tones, hair (including braids, curls, hijab), abilities and play styles. Heroes are strong, funny and skilled. Let the player choose a hero and dino teammate, and unlock shoes, jerseys, hair accessories, ball trails and courts through play.
- Reference for feel: https://github.com/QuinntyneBrown/RIMLIGHT, a street basketball game this audience already enjoys. Study its energy, character select, courts, shot timing, tricks, specials, crowd and sound, and bring that arcade excitement here in a gentler form. Do not copy its code or assets unless the repository's licence notices allow it.
- It must feel like a real game, not a worksheet with a basketball picture. Every answer causes basketball action: a pass, dribble move, alley-oop, dunk or buzzer beater.

## Art quality: the owner rejected round 0
The first "Round 0 Game" design was rejected outright on 31 December 2026, above all the girl. She and the dinosaur were flat clip art coded from basic shapes, stiff, with the same face and pose on every hero, in an empty lilac scene. Do not refine that design. Replace it. This section wins over any earlier art or style choice.
- Never draw characters, courts or scenery from hand-coded SVG, CSS or basic shapes, not even as a stand-in. Code draws only simple controls and icons.
- Heroes, dinosaurs and courts are rendered 3D art at the level of a modern animated film: soft skin, real hair, cloth, strong light and a clear silhouette. Each hero has her own face, body, pose, attitude and sense of humour.
- The player is inside the action: a packed arena with lights, glossy floor, crowd, depth and a low, moving camera. An empty pale background is a failure.
- Learn from the best, side by side in every round: see "Art bar" in the design benchmark. Take their quality, never their characters or artwork.
- Start from the rendered hero, dinosaur and play scene in [docs/art](art/README.md). Use those pictures in the designs. They replace every round 0 character and scene.
- The owner has seen them but has not approved them yet. Design the other screens in the meantime, and apply the owner's feedback when it arrives.
- If a screen needs art that cannot be made to this level with the tools available, reuse the rendered art, list the missing picture and continue with the rest. Do not fill the gap with clip art.

## Simple first, deeper on request
The owner's rule for every screen, and it wins over any wish to show more. Build the interface like an onion and reveal one layer at a time.
- Layer 1, play: one focal point, one main action and only what is needed right now. During a play, that is the court, the question and its answers.
- Layer 2, one tap deeper: hints, hero choices, the map's court details and rewards. Show them when the child asks or when they become useful.
- Layer 3, for adults: skill detail, settings and explanations stay in the parent corner, which also opens with a short summary and reveals detail by section.
- At most two choices on a first layer, besides the answers or letters of a play, plus two small, quiet controls: home, and hear it again. Introduce features as they are earned, never all at once.
- Every deeper layer has an obvious picture cue to open it and one tap to go back to the same place. Never hide something the child needs to finish the play.
- No filler, on any screen or layer. Every word, picture, number and control must help the player play, understand or choose something right now. If removing it changes nothing for her, remove it. That means no slogans, welcome text, subtitles that repeat a title, sample statistics, made-up numbers, placeholder content, decorative cards, icons or badges, "coming soon" items or controls that do nothing. Leave empty space empty.
- No captions unless absolutely needed. No text under or beside pictures, buttons, titles or sections that explains what they already show. Captions for speech are off at first. A parent can turn them on, and they appear by themselves only when the voice cannot be heard, because then the game cannot be played without them.
- One thing happens at a time. While the game waits for an answer, the scene is calm and only the thing to act on may move. Never run an animation, a message and a reward together. When unsure, show less.
- Put energy into characters, motion and sound, not into panels, badges, counters, borders and text. Keep backgrounds calm behind questions, and save confetti and sparkle for celebrations.
- When a screen feels busy, remove or move something deeper before restyling it. Judge every design round on this, and do not accept a busier version as an improvement.

## Learning
Four leagues, aligned with the Ontario curriculum for grades 1 to 4. Verify the content against published expectations and use Canadian spelling.
| League | Age | Numbers | Spelling |
| --- | --- | --- | --- |
| Rookie | 6 | Count and compare to 50, add and subtract within 20 | Letter sounds, three-letter words, first sight words |
| Starter | 7 | Numbers to 200, skip counting, add and subtract within 100 | Blends, digraphs, long vowels, common words |
| All-Star | 8 | Numbers to 1,000, place value, equal groups, facts for 2, 5 and 10 | Vowel teams, plurals, two-syllable words, silent letters |
| Champion | 9 | Numbers to 10,000, multiplication and division to 10 x 10, simple fractions, two-step problems | Prefixes, suffixes, homophones, tricky multi-syllable words |
- Difficulty adapts inside and across leagues. Several quick successes make it harder, and two misses make it easier and offer a hint. Aim for about 80% success. Missed items return later through spaced review.
- Never punish. There is no failure screen, lost progress, shaming or pressure. Timers are optional and off in Rookie. A miss gets a kind animation, a hint, another try and then a shown solution.
- Bank enough varied, checked content that a child does not see obvious repeats within a week of daily play: at least 150 spelling words per league with a recorded or generated voice clip and a short example sentence, and generated number problems with validated answers and plausible wrong choices.

## First version
1. Tip-off: one giant play button, then straight into a playable first shot. Choosing a hero comes after the first basket.
2. Number Dunk: solve a number play to pass, shoot or dunk.
3. Spell and Score: hear a word, see its picture where possible, and dribble the letter balls into the hoop in order.
4. Big Game: a short match of about three minutes against a friendly rival dino team that mixes both skills, with specials earned by streaks and a buzzer-beater finale.
5. Season map: a trail of Toronto-inspired courts through the four leagues, with stars, trophies and new courts.
6. Locker room: heroes, dino teammates, outfits and a sticker collection earned by playing. No purchases.
7. Parent corner behind a simple adult gate: progress by skill, starting league, sound, voice, reduced motion, timers and reset.

## Playable by a 6-year-old
- Everything needed to play is spoken in a warm, clear voice, and every instruction can be replayed. Reading is never required in Rookie. Bundle the audio clips in the build, with browser speech only as a fallback, and use a voice source whose licence allows redistribution.
- Large touch targets (at least 64 px for play controls), tap or drag, mouse, touch and keyboard. One clear action at a time.
- Tablet, laptop and phone, in portrait and landscape. Provide a light "Home Court" and a dark "Night Game" theme.
- WCAG 2.2 AA, reduced motion, captions for speech available but off at first, no colour-only meaning, no flashing.
- Progress saves automatically on the device. She can leave at any time and return to where she was.

## Technology constraints (mandatory)
- React 18 (react and react-dom 18.x) with TypeScript. This replaces any Angular or other framework in the bozza template. Angular skills do not apply. Remove unused template application code.
- Completely statically generated. Every route is prerendered to HTML at build time and hydrates in the browser. The output is a folder of static files with no server code, API, database or backend project of any kind. Choose the static generator in the detailed design and pin a version that supports React 18.
- A CMS comes in a later project. Do not build or choose one now. Keep all words, sentences, problem settings, characters and interface text in typed, schema-validated content files, read at build time through one small content-source interface, so that a CMS can replace the files later without changing game code.
- No accounts, ads, analytics, tracking, chat, external links outside the parent corner or requests to other servers while playing. Store progress only in the browser and never ask for a real name. Handle missing or corrupt storage.
- Works offline after the first load. The built site must work from the domain root or a subfolder on any static host.
- Provide one documented command that builds the game and one double-click launcher each for Windows and macOS that opens the built game in the default browser with no developer tools running. Do not deploy the site publicly in this project.
- Smooth play at 60 frames per second on an ordinary laptop or tablet, interactive within 3 seconds, and initial download under 2 MB, loading other audio and art as needed.
- Test the learning engine (answers, adaptation, review, content validity) with unit tests, and every journey with Playwright and the Page Object Model against the static build. Include a first-basket test that uses only taps.

## Success
- From opening the page, the first basket takes at most two taps and under 10 seconds, with no reading.
- A child can play all four leagues, and a 9-year-old finds Champion challenging.
- Every generated question has exactly one correct answer, and every spelling word has working audio.
- All journeys pass automated tests, and the production static build runs from the launcher.

## Not in this version
CMS, accounts, online play, purchases, native apps, languages other than English and public hosting. Keep the scope to about 20 implementation issues.
