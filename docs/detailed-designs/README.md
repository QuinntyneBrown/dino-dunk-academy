# Detailed designs

These designs say how Dino Dunk Academy meets its [high-level](../specs/L1.md) and [detailed](../specs/L2.md) requirements. Each feature page covers its parts, interfaces, data, failure handling, security, diagrams and acceptance tests.

No application code exists yet. Words such as "the game saves" describe the designed behaviour. Requirement text is quoted word for word and keeps its own wording.

- [Find a design](#find-a-design)
- [Architecture](#architecture)
- [Technology and folders](#technology-and-folders)
- [Ports and test doubles](#ports-and-test-doubles)
- [Dependencies and build order](#dependencies-and-build-order)
- [Specification tensions](#specification-tensions)
- [Open points](#open-points)
- [Coverage](#coverage)

## Find a design

| Design | Requirements |
| --- | --- |
| [Score the first basket](play/score-first-basket/README.md) | L2-001, L2-002, L2-003 |
| [Solve number plays](play/solve-number-plays/README.md) | L2-004, L2-005, L2-006 |
| [Spell and score](play/spell-and-score/README.md) | L2-007, L2-008, L2-009 |
| [Play a Big Game](play/play-big-game/README.md) | L2-010, L2-011, L2-012, L2-013 |
| [Travel the season map](play/travel-season-map/README.md) | L2-014, L2-015, L2-016 |
| [Use the locker room](play/use-locker-room/README.md) | L2-017, L2-018, L2-019 |
| [Open the parent corner](play/open-parent-corner/README.md) | L2-020, L2-021, L2-022, L2-023 |
| [Adapt the level and bring missed items back](learning/adapt-and-review/README.md) | L2-024, L2-025, L2-026 |
| [Help after a miss](learning/help-after-miss/README.md) | L2-027, L2-028, L2-029 |
| [Bank checked curriculum content](learning/bank-curriculum-content/README.md) | L2-030, L2-031, L2-032 |
| [Speak, replay and fill the arena with sound](experience/speak-and-sound/README.md) | L2-033, L2-034, L2-035, L2-036 |
| [Turn every answer into basketball](experience/animate-basketball/README.md) | L2-037, L2-038, L2-039 |
| [Fit every device, input and theme](experience/fit-devices-and-themes/README.md) | L2-040, L2-041, L2-042 |
| [Meet accessibility needs](experience/meet-accessibility/README.md) | L2-043, L2-044, L2-045, L2-046 |
| [Reveal one layer at a time](experience/reveal-one-layer/README.md) | L2-070 |
| [Build the static game](platform/build-static-game/README.md) | L2-052, L2-053, L2-056, L2-057 |
| [Validate content behind one interface](platform/validate-content/README.md) | L2-054, L2-055 |
| [Save and resume](platform/save-and-resume/README.md) | L2-047, L2-048 |
| [Protect privacy and safety](platform/protect-privacy/README.md) | L2-049, L2-050, L2-051 |
| [Play offline and update safely](platform/play-offline/README.md) | L2-058, L2-059 |
| [Launch with a double-click](platform/launch-by-double-click/README.md) | L2-060 |
| [Start fast and run smoothly](platform/perform-smoothly/README.md) | L2-061, L2-062, L2-063 |
| [Recover from errors](platform/recover-from-errors/README.md) | L2-064, L2-065, L2-066 |
| [Prove every requirement](quality/prove-every-requirement/README.md) | L2-067, L2-068, L2-069 |

## Architecture

The game is a folder of static files that runs in the browser. It has no backend, API or database. Diagrams therefore show no backend tier, and colours separate interface, rules, adapters and build.

### System context

A child plays and a parent manages the game on one device. A static host or the launcher supplies the files, and browser speech is used only when a clip fails.

![System context](diagrams/c4-context.png)

### Containers

The build turns content into static files. In the browser, the app reads those files through the service worker and keeps progress in local storage.

![Containers](diagrams/c4-container.png)

### Layers inside the app

Each layer depends only on the layers below it. Lint rules enforce the direction.

Screens hold no rules, and rules hold no browser code. Adapters are the only code that touches browser features.

![Layers inside the game app](diagrams/c4-component.png)

## Technology and folders

| Concern | Choice | Design |
| --- | --- | --- |
| Interface | React 18.3.1, TypeScript 6.0.3 | [Build the static game](platform/build-static-game/README.md) |
| Static generator | `vite-react-ssg` 0.9.3 on Vite 8.4.6 | [Build the static game](platform/build-static-game/README.md) |
| Content checks | Zod 4.6.7 | [Validate content](platform/validate-content/README.md) |
| Animation | SVG, Web Animations and one 2D canvas | [Turn every answer into basketball](experience/animate-basketball/README.md) |
| Voice | Kokoro-82M, Apache 2.0, made ahead of time | [Speak and sound](experience/speak-and-sound/README.md) |
| Progress | `localStorage`, two slots | [Save and resume](platform/save-and-resume/README.md) |
| Offline | Own service worker, no library | [Play offline](platform/play-offline/README.md) |
| Launch | PowerShell 5.1 and Perl | [Launch with a double-click](platform/launch-by-double-click/README.md) |
| Tests | Vitest 5.1.2, Playwright 1.66.1 | [Prove every requirement](quality/prove-every-requirement/README.md) |

```text
content/          content files and media
src/
  screens/        one folder for each route
  ui/  stage/     shared controls, layers, court and characters
  play/           round, match, attempt and reward rules
  engine/         learning engine
  ports/          interfaces
  platform/       browser adapters
  content/        schemas, content sources and compiler
  sw/             service worker
  styles/         tokens and base styles
launcher/         file servers for Windows and macOS
scripts/          build, checks and contributor tools
tests/            unit, content, build, e2e, perf and support
docs/reviews/     dated reviews by people
dist/             built game, not in Git
```

## Ports and test doubles

All data access sits behind an interface. Unit tests use the in-memory version, so no test needs a database, a network or a real clock.

| Port | Browser adapter | Test double |
| --- | --- | --- |
| `ProgressStore` | `LocalProgressStore` | `MemoryProgressStore` |
| `ContentSource` (build) | `FileContentSource` | `InMemoryContentSource` |
| `ContentCatalog` | `ChunkCatalog` | Catalog over the in-memory content |
| `AssetLoader` | `FetchAssetLoader` | `FakeAssetLoader` |
| `SpeechPort`, `SoundPort` | `AudioEngine`, `BrowserSpeech` | Recording fakes |
| `OfflineService` | `BrowserOfflineService` | `NoOfflineService` |
| `FaultLog` | `LocalFaultLog` | `MemoryFaultLog` |
| `Moment`, `Rng` | Browser clock; seed from counts | Fixed values |

If a backend is ever added, its data access needs an interface of the same kind, and its tests mock that interface.

## Dependencies and build order

Each row is one proposed implementation issue. The order is not an issue number, because 001 is already used. A row can start when the rows it names are done.

| Order | Slice | Designs | Needs |
| ---: | --- | --- | --- |
| 1 | Empty game, added to the existing `package.json`, that builds, prerenders and passes `npm test` | Build; Prove | None |
| 2 | Launchers for Windows and macOS | Launch | 1 |
| 3 | Content schemas, source and compiler | Content | 1 |
| 4 | Themes, layouts, input and layer shell | Devices; Accessibility; Layers | 1 |
| 5 | Save, recovery and resume point | Save | 1 |
| 6 | Voice, captions, sound and fallback | Speech; Accessibility | 3, 4 |
| 7 | Court, characters, moves and reduced motion | Animation; Accessibility | 4 |
| 8 | First basket and team choice | First basket | 5, 6, 7 |
| 9 | Levels, review and simulation | Adaptation | 3 |
| 10 | Rookie and Starter number questions in Number Dunk, with help | Number plays; Help; Curriculum | 7, 8, 9 |
| 11 | All-Star and Champion number questions | Number plays; Curriculum | 10 |
| 12 | Spell and Score with the Rookie word bank | Spelling; Curriculum | 8, 9 |
| 13 | Starter, All-Star and Champion word banks | Curriculum; Speech | 12 |
| 14 | Rewards and season map | Season map | 10 |
| 15 | Big Game | Big Game | 11, 12, 14 |
| 16 | Locker room and collection | Locker room | 14 |
| 17 | Parent corner, settings and reset | Parent corner; Privacy | 5, 10 |
| 18 | Offline play and updates | Offline | 1, 13 |
| 19 | File, code and address failures, and fault list | Errors | 10, 17 |
| 20 | Performance limits, device checks and final reviews | Performance; all reviews | All |

Security policy, network guard and traceability checks start in slice 1, so every later slice runs under them. Mocks and approved Magic Patterns designs come before the code of slices 4, 7, 8, 10, 12 and 14 to 17.

Outside the code, the work depends on original artwork, a listening review of 600 words, a curriculum and suitability review, a Mac, a named laptop and a named tablet.

## Specification tensions

Some criteria pull against each other or leave a choice. The designs resolve them as follows. None of them changes the requirement text.

| Requirements | Tension | Resolution |
| --- | --- | --- |
| L2-025 AC1 and AC4 | A child who misses almost everything creates more returns after four to eight items than the 30% limit allows | The limit wins, and late entries stay queued. AC1 is tested while a review slot is free |
| L2-058 AC1 and L2-062 AC2 | The offline download runs while the opening screen waits, yet other files are not requested before the first shot is ready | "Ready" means that the first-shot files are loaded, tapped or not |
| L2-014 AC1, L2-027 AC4 and L2-070 AC1 | Map, replay and hint are three controls, and only map and replay may be utilities | The dino teammate on the court is the hint control |
| L2-001 AC2 and L2-020 AC1 | The opening screen allows one control, and a parent needs an entry | The entry is a quiet control in the map's trail layer, and `parent.html` opens directly |
| L2-015 and L2-070 AC1 | 12 courts exceed two choices | The map shows the recommended court and the next closed one, which opens the whole trail |
| L2-015 AC2 and L2-070 AC5 | Every open court offers Big Game, yet features appear when reached | Big Game is always offered and becomes the recommended choice after a first round |
| L2-017 AC1 and L2-070 AC1 | Four sections exceed one action and two choices | The hero opens heroes, the dino opens dinos, and the closet opens outfits with the sticker book inside |
| L2-002 AC4, L2-013 AC3 and L2-070 AC10 | Cheers, confetti, praise and rewards belong to one moment, yet may not run together | Cheer and confetti are one celebration. Praise, stars, a reward and the next step follow in turn |
| L2-039 AC3 and L2-070 AC10 | The hero's pose changes when she waits, yet only the thing to act on moves | Her waiting pose differs and holds still |
| L2-029 and L2-070 AC2 | A timer is not in the list of visible play content | The timer is a ring around the hoop, as part of the court |
| L2-049 AC2 and L2-057 AC2 | A full policy includes `frame-ancestors`, which a plain host cannot send | All other limits are in the page; hosts with headers should add it |
| L2-050 AC2 and seeded questions | A stored random seed could single out a device | Seeds derive from the track and the number of items served |
| L2-010 AC3 | "Answers 10 seconds after each prompt" is unclear for a word with more than one letter | The test player completes the whole word at 10 s |
| L2-041 AC5 | Playwright supplies only current browser engines | The previous Playwright release covers earlier versions, and devices are checked by hand |

## Open points

| Point | Needed | Affects |
| --- | --- | --- |
| Launcher on a real Mac, and its warning for downloaded files | A person with a Mac | L2-060 AC2 |
| Windows launcher started by double-click, and from a downloaded copy | A run with the real files | L2-060 AC1 |
| Quality of single words from the chosen voice | A listening review; recordings replace weak clips | L2-035 AC4 |
| Named laptop and tablet | The owner | L2-063 AC1 |
| Curriculum, suitability and homophone reviews | A teacher or qualified reader | L2-007 AC4, L2-030 AC6, L2-031 AC5 |
| Approved screen designs and artwork | Magic Patterns work and the owner's review | L2-018, L2-038, L2-039, L2-070 AC7 |
| A score of at least 90 on the [design benchmark](../research/design-benchmark.md#scoring-rubric) | Two reviewers, once screens exist | L2-039, L2-070 |
| One save for each browser, and a team that always wins | The owner confirms assumptions A-14 and A-09 | L2-047, L2-013 |

## Coverage

Each of the 70 detailed requirements has one design, and each of the 322 criteria has at least one test scenario.

### By high-level requirement

| L1 | Capability | Designs |
| --- | --- | --- |
| [L1-001](../specs/L1.md#l1-001-tip-off-and-first-basket) | Tip-off and first basket | [Score the first basket](play/score-first-basket/README.md) |
| [L1-002](../specs/L1.md#l1-002-number-dunk) | Number Dunk | [Solve number plays](play/solve-number-plays/README.md) |
| [L1-003](../specs/L1.md#l1-003-spell-and-score) | Spell and Score | [Spell and score](play/spell-and-score/README.md) |
| [L1-004](../specs/L1.md#l1-004-big-game) | Big Game | [Play a Big Game](play/play-big-game/README.md) |
| [L1-005](../specs/L1.md#l1-005-season-map-and-navigation) | Season map and navigation | [Travel the season map](play/travel-season-map/README.md) |
| [L1-006](../specs/L1.md#l1-006-locker-room) | Locker room | [Use the locker room](play/use-locker-room/README.md) |
| [L1-007](../specs/L1.md#l1-007-parent-corner) | Parent corner | [Open the parent corner](play/open-parent-corner/README.md) |
| [L1-008](../specs/L1.md#l1-008-adaptive-and-kind-learning) | Adaptive and kind learning | [Adapt the level and bring missed items back](learning/adapt-and-review/README.md), [Help after a miss](learning/help-after-miss/README.md) |
| [L1-009](../specs/L1.md#l1-009-curriculum-content) | Curriculum content | [Bank checked curriculum content](learning/bank-curriculum-content/README.md) |
| [L1-010](../specs/L1.md#l1-010-voice-and-sound) | Voice and sound | [Speak, replay and fill the arena with sound](experience/speak-and-sound/README.md) |
| [L1-011](../specs/L1.md#l1-011-arcade-feel-and-original-identity) | Arcade feel and original identity | [Turn every answer into basketball](experience/animate-basketball/README.md) |
| [L1-012](../specs/L1.md#l1-012-devices-input-and-themes) | Devices, input and themes | [Fit every device, input and theme](experience/fit-devices-and-themes/README.md) |
| [L1-013](../specs/L1.md#l1-013-accessibility) | Accessibility | [Meet accessibility needs](experience/meet-accessibility/README.md) |
| [L1-014](../specs/L1.md#l1-014-automatic-progress) | Automatic progress | [Save and resume](platform/save-and-resume/README.md) |
| [L1-015](../specs/L1.md#l1-015-child-privacy-and-safety) | Child privacy and safety | [Protect privacy and safety](platform/protect-privacy/README.md) |
| [L1-016](../specs/L1.md#l1-016-static-application-and-replaceable-content) | Static application and replaceable content | [Build the static game](platform/build-static-game/README.md), [Validate content behind one interface](platform/validate-content/README.md) |
| [L1-017](../specs/L1.md#l1-017-offline-play-and-launching) | Offline play and launching | [Build the static game](platform/build-static-game/README.md), [Play offline and update safely](platform/play-offline/README.md), [Launch with a double-click](platform/launch-by-double-click/README.md) |
| [L1-018](../specs/L1.md#l1-018-performance) | Performance | [Start fast and run smoothly](platform/perform-smoothly/README.md) |
| [L1-019](../specs/L1.md#l1-019-error-handling) | Error handling | [Recover from errors](platform/recover-from-errors/README.md) |
| [L1-020](../specs/L1.md#l1-020-verification-and-maintainability) | Verification and maintainability | [Prove every requirement](quality/prove-every-requirement/README.md) |
| [L1-021](../specs/L1.md#l1-021-simple-first-deeper-on-request) | Simple first, deeper on request | [Reveal one layer at a time](experience/reveal-one-layer/README.md) |

### By detailed requirement

Test paths are under `tests/`, except `review/`, which is `docs/reviews/`.

| L2 | Requirement | L1 | Design | Criteria designed | Tests |
| --- | --- | --- | --- | ---: | --- |
| [L2-001](../specs/L2.md#l2-001-reach-the-first-basket-in-two-taps) | Reach the first basket in two taps | [L1-001](../specs/L1.md#l1-001-tip-off-and-first-basket) | [Score the first basket](play/score-first-basket/README.md) | 4 of 4 | `e2e/first-basket.spec.ts`<br>`review/opening-without-words.md` |
| [L2-002](../specs/L2.md#l2-002-make-the-first-shot-welcoming) | Make the first shot welcoming | [L1-001](../specs/L1.md#l1-001-tip-off-and-first-basket) | [Score the first basket](play/score-first-basket/README.md) | 4 of 4 | `e2e/first-basket.spec.ts`<br>`unit/first-shot.test.ts` |
| [L2-003](../specs/L2.md#l2-003-choose-a-hero-after-scoring-and-return-quickly) | Choose a hero after scoring and return quickly | [L1-001](../specs/L1.md#l1-001-tip-off-and-first-basket) | [Score the first basket](play/score-first-basket/README.md) | 4 of 4 | `e2e/choose-team.spec.ts`<br>`e2e/resume.spec.ts`<br>`unit/resolve-return.test.ts` |
| [L2-004](../specs/L2.md#l2-004-solve-a-number-play-to-score) | Solve a number play to score | [L1-002](../specs/L1.md#l1-002-number-dunk) | [Solve number plays](play/solve-number-plays/README.md) | 5 of 5 | `e2e/number-dunk.spec.ts`<br>`unit/round-session.test.ts` |
| [L2-005](../specs/L2.md#l2-005-generate-valid-number-questions) | Generate valid number questions | [L1-002](../specs/L1.md#l1-002-number-dunk) | [Solve number plays](play/solve-number-plays/README.md) | 6 of 6 | `unit/question-generators.test.ts` |
| [L2-006](../specs/L2.md#l2-006-show-what-the-numbers-mean) | Show what the numbers mean | [L1-002](../specs/L1.md#l1-002-number-dunk) | [Solve number plays](play/solve-number-plays/README.md) | 4 of 4 | `e2e/help-after-miss.spec.ts`<br>`e2e/layout.spec.ts`<br>`e2e/number-dunk.spec.ts`<br>`unit/format-number.test.ts`<br>`unit/hint-models.test.ts` |
| [L2-007](../specs/L2.md#l2-007-hear-and-see-the-word) | Hear and see the word | [L1-003](../specs/L1.md#l1-003-spell-and-score) | [Spell and score](play/spell-and-score/README.md) | 5 of 5 | `content/word-bank.test.ts`<br>`e2e/spell-and-score.spec.ts`<br>`review/homophones.md` |
| [L2-008](../specs/L2.md#l2-008-put-the-letters-in-the-hoop-in-order) | Put the letters in the hoop in order | [L1-003](../specs/L1.md#l1-003-spell-and-score) | [Spell and score](play/spell-and-score/README.md) | 7 of 7 | `e2e/layout.spec.ts`<br>`e2e/spell-and-score.spec.ts`<br>`unit/letter-balls.test.ts`<br>`unit/spelling-attempt.test.ts` |
| [L2-009](../specs/L2.md#l2-009-finish-a-word-and-help-with-wrong-letters) | Finish a word and help with wrong letters | [L1-003](../specs/L1.md#l1-003-spell-and-score) | [Spell and score](play/spell-and-score/README.md) | 5 of 5 | `e2e/spell-and-score.spec.ts`<br>`unit/round-session.test.ts`<br>`unit/spelling-attempt.test.ts` |
| [L2-010](../specs/L2.md#l2-010-play-a-three-minute-match) | Play a three-minute match | [L1-004](../specs/L1.md#l1-004-big-game) | [Play a Big Game](play/play-big-game/README.md) | 4 of 4 | `e2e/big-game.spec.ts`<br>`e2e/resume.spec.ts`<br>`unit/match-pace.test.ts`<br>`unit/play-order.test.ts` |
| [L2-011](../specs/L2.md#l2-011-earn-and-use-specials) | Earn and use specials | [L1-004](../specs/L1.md#l1-004-big-game) | [Play a Big Game](play/play-big-game/README.md) | 4 of 4 | `e2e/big-game.spec.ts`<br>`unit/match-session.test.ts` |
| [L2-012](../specs/L2.md#l2-012-end-with-a-buzzer-beater) | End with a buzzer-beater | [L1-004](../specs/L1.md#l1-004-big-game) | [Play a Big Game](play/play-big-game/README.md) | 3 of 3 | `e2e/big-game.spec.ts`<br>`unit/match-session.test.ts` |
| [L2-013](../specs/L2.md#l2-013-finish-every-match-with-celebration) | Finish every match with celebration | [L1-004](../specs/L1.md#l1-004-big-game) | [Play a Big Game](play/play-big-game/README.md) | 4 of 4 | `content/kind-words.test.ts`<br>`e2e/big-game.spec.ts`<br>`review/match-artwork.md`<br>`unit/match-session.test.ts` |
| [L2-014](../specs/L2.md#l2-014-move-around-without-reading) | Move around without reading | [L1-005](../specs/L1.md#l1-005-season-map-and-navigation) | [Travel the season map](play/travel-season-map/README.md) | 4 of 4 | `e2e/navigation.spec.ts`<br>`review/picture-controls.md` |
| [L2-015](../specs/L2.md#l2-015-follow-the-trail-of-courts) | Follow the trail of courts | [L1-005](../specs/L1.md#l1-005-season-map-and-navigation) | [Travel the season map](play/travel-season-map/README.md) | 7 of 7 | `e2e/season-map.spec.ts`<br>`unit/court-progress.test.ts` |
| [L2-016](../specs/L2.md#l2-016-keep-stars-and-trophies) | Keep stars and trophies | [L1-005](../specs/L1.md#l1-005-season-map-and-navigation) | [Travel the season map](play/travel-season-map/README.md) | 4 of 4 | `e2e/big-game.spec.ts`<br>`e2e/season-map.spec.ts`<br>`unit/rewards.test.ts` |
| [L2-017](../specs/L2.md#l2-017-use-the-locker-room) | Use the locker room | [L1-006](../specs/L1.md#l1-006-locker-room) | [Use the locker room](play/use-locker-room/README.md) | 4 of 4 | `e2e/locker-room.spec.ts` |
| [L2-018](../specs/L2.md#l2-018-offer-varied-girl-heroes-and-dino-teammates) | Offer varied girl heroes and dino teammates | [L1-006](../specs/L1.md#l1-006-locker-room) | [Use the locker room](play/use-locker-room/README.md) | 5 of 5 | `content/roster.test.ts`<br>`e2e/locker-room.spec.ts`<br>`review/accessory-fit.md`<br>`review/hero-artwork.md`<br>`unit/choices-are-cosmetic.test.ts` |
| [L2-019](../specs/L2.md#l2-019-earn-outfits-and-stickers-by-playing) | Earn outfits and stickers by playing | [L1-006](../specs/L1.md#l1-006-locker-room) | [Use the locker room](play/use-locker-room/README.md) | 5 of 5 | `content/rewards.test.ts`<br>`e2e/locker-room.spec.ts`<br>`unit/rewards-never-drop.test.ts`<br>`unit/rewards.test.ts` |
| [L2-020](../specs/L2.md#l2-020-keep-children-out-with-an-adult-gate) | Keep children out with an adult gate | [L1-007](../specs/L1.md#l1-007-parent-corner) | [Open the parent corner](play/open-parent-corner/README.md) | 5 of 5 | `e2e/parent-gate.spec.ts`<br>`unit/adult-gate.test.ts` |
| [L2-021](../specs/L2.md#l2-021-see-progress-by-skill) | See progress by skill | [L1-007](../specs/L1.md#l1-007-parent-corner) | [Open the parent corner](play/open-parent-corner/README.md) | 5 of 5 | `e2e/parent-progress.spec.ts`<br>`unit/progress-report.test.ts` |
| [L2-022](../specs/L2.md#l2-022-change-settings) | Change settings | [L1-007](../specs/L1.md#l1-007-parent-corner) | [Open the parent corner](play/open-parent-corner/README.md) | 5 of 5 | `e2e/parent-settings.spec.ts`<br>`unit/settings.test.ts` |
| [L2-023](../specs/L2.md#l2-023-reset-progress-safely) | Reset progress safely | [L1-007](../specs/L1.md#l1-007-parent-corner) | [Open the parent corner](play/open-parent-corner/README.md) | 4 of 4 | `e2e/parent-reset.spec.ts` |
| [L2-024](../specs/L2.md#l2-024-adapt-the-level) | Adapt the level | [L1-008](../specs/L1.md#l1-008-adaptive-and-kind-learning) | [Adapt the level and bring missed items back](learning/adapt-and-review/README.md) | 7 of 7 | `e2e/number-dunk.spec.ts`<br>`unit/active-time.test.ts`<br>`unit/adapt-level.test.ts` |
| [L2-025](../specs/L2.md#l2-025-bring-missed-items-back) | Bring missed items back | [L1-008](../specs/L1.md#l1-008-adaptive-and-kind-learning) | [Adapt the level and bring missed items back](learning/adapt-and-review/README.md) | 5 of 5 | `e2e/number-dunk.spec.ts`<br>`unit/game-calendar.test.ts`<br>`unit/review-scheduler.test.ts` |
| [L2-026](../specs/L2.md#l2-026-aim-for-about-80-success) | Aim for about 80% success | [L1-008](../specs/L1.md#l1-008-adaptive-and-kind-learning) | [Adapt the level and bring missed items back](learning/adapt-and-review/README.md) | 4 of 4 | `unit/success-simulation.test.ts` |
| [L2-027](../specs/L2.md#l2-027-help-after-a-miss) | Help after a miss | [L1-008](../specs/L1.md#l1-008-adaptive-and-kind-learning) | [Help after a miss](learning/help-after-miss/README.md) | 5 of 5 | `e2e/help-after-miss.spec.ts`<br>`unit/item-attempt.test.ts` |
| [L2-028](../specs/L2.md#l2-028-never-punish) | Never punish | [L1-008](../specs/L1.md#l1-008-adaptive-and-kind-learning) | [Help after a miss](learning/help-after-miss/README.md) | 4 of 4 | `content/kind-words.test.ts`<br>`e2e/help-after-miss.spec.ts`<br>`e2e/resume.spec.ts`<br>`review/miss-animation.md`<br>`unit/rewards-never-drop.test.ts` |
| [L2-029](../specs/L2.md#l2-029-keep-timers-optional) | Keep timers optional | [L1-008](../specs/L1.md#l1-008-adaptive-and-kind-learning) | [Help after a miss](learning/help-after-miss/README.md) | 4 of 4 | `e2e/number-dunk.spec.ts`<br>`e2e/parent-settings.spec.ts`<br>`unit/bonus-timer.test.ts`<br>`unit/settings.test.ts` |
| [L2-030](../specs/L2.md#l2-030-cover-the-league-table) | Cover the league table | [L1-009](../specs/L1.md#l1-009-curriculum-content) | [Bank checked curriculum content](learning/bank-curriculum-content/README.md) | 7 of 7 | `content/curriculum-codes.test.ts`<br>`content/league-coverage.test.ts`<br>`content/number-ranges.test.ts`<br>`review/curriculum.md` |
| [L2-031](../specs/L2.md#l2-031-bank-checked-spelling-words) | Bank checked spelling words | [L1-009](../specs/L1.md#l1-009-curriculum-content) | [Bank checked curriculum content](learning/bank-curriculum-content/README.md) | 5 of 5 | `content/canadian-spelling.test.ts`<br>`content/review-records.test.ts`<br>`content/word-bank.test.ts`<br>`review/word-suitability.md` |
| [L2-032](../specs/L2.md#l2-032-avoid-obvious-repeats) | Avoid obvious repeats | [L1-009](../specs/L1.md#l1-009-curriculum-content) | [Bank checked curriculum content](learning/bank-curriculum-content/README.md) | 4 of 4 | `e2e/resume.spec.ts`<br>`unit/repeat-rules.test.ts` |
| [L2-033](../specs/L2.md#l2-033-speak-and-replay-every-instruction) | Speak and replay every instruction | [L1-010](../specs/L1.md#l1-010-voice-and-sound) | [Speak, replay and fill the arena with sound](experience/speak-and-sound/README.md) | 5 of 5 | `content/voice-coverage.test.ts`<br>`e2e/rookie-without-text.spec.ts`<br>`e2e/speech.spec.ts`<br>`unit/narrator.test.ts` |
| [L2-034](../specs/L2.md#l2-034-fill-the-arena-with-sound) | Fill the arena with sound | [L1-010](../specs/L1.md#l1-010-voice-and-sound) | [Speak, replay and fill the arena with sound](experience/speak-and-sound/README.md) | 4 of 4 | `content/audio-levels.test.ts`<br>`e2e/sound.spec.ts`<br>`unit/sound-board.test.ts` |
| [L2-035](../specs/L2.md#l2-035-bundle-licensed-voice-clips) | Bundle licensed voice clips | [L1-010](../specs/L1.md#l1-010-voice-and-sound) | [Speak, replay and fill the arena with sound](experience/speak-and-sound/README.md) | 4 of 4 | `build/voice-in-build.test.ts`<br>`content/licences.test.ts`<br>`content/review-records.test.ts`<br>`content/voice-coverage.test.ts`<br>`review/voice-listening.md`<br>`unit/number-speech.test.ts` |
| [L2-036](../specs/L2.md#l2-036-fall-back-when-a-clip-fails) | Fall back when a clip fails | [L1-010](../specs/L1.md#l1-010-voice-and-sound) | [Speak, replay and fill the arena with sound](experience/speak-and-sound/README.md) | 4 of 4 | `e2e/big-game.spec.ts`<br>`e2e/speech-fallback.spec.ts`<br>`unit/narrator.test.ts` |
| [L2-037](../specs/L2.md#l2-037-turn-every-answer-into-basketball) | Turn every answer into basketball | [L1-011](../specs/L1.md#l1-011-arcade-feel-and-original-identity) | [Turn every answer into basketball](experience/animate-basketball/README.md) | 5 of 5 | `e2e/basketball-actions.spec.ts`<br>`e2e/layout.spec.ts`<br>`review/rimlight-feel.md`<br>`unit/move-director.test.ts` |
| [L2-038](../specs/L2.md#l2-038-use-only-original-identity) | Use only original identity | [L1-011](../specs/L1.md#l1-011-arcade-feel-and-original-identity) | [Turn every answer into basketball](experience/animate-basketball/README.md) | 4 of 4 | `build/asset-register.test.ts`<br>`build/no-rimlight-copies.test.ts`<br>`content/asset-register.test.ts`<br>`content/names.test.ts`<br>`review/original-identity.md` |
| [L2-039](../specs/L2.md#l2-039-look-beautiful-and-alive) | Look beautiful and alive | [L1-011](../specs/L1.md#l1-011-arcade-feel-and-original-identity) | [Turn every answer into basketball](experience/animate-basketball/README.md) | 4 of 4 | `content/design-tokens.test.ts`<br>`e2e/basketball-actions.spec.ts`<br>`e2e/visual-comparison.spec.ts`<br>`review/approved-designs.md` |
| [L2-040](../specs/L2.md#l2-040-play-with-any-input) | Play with any input | [L1-012](../specs/L1.md#l1-012-devices-input-and-themes) | [Fit every device, input and theme](experience/fit-devices-and-themes/README.md) | 6 of 6 | `e2e/input-matrix.spec.ts`<br>`e2e/layout.spec.ts`<br>`unit/pointer-guard.test.ts` |
| [L2-041](../specs/L2.md#l2-041-fit-phones-tablets-and-laptops) | Fit phones, tablets and laptops | [L1-012](../specs/L1.md#l1-012-devices-input-and-themes) | [Fit every device, input and theme](experience/fit-devices-and-themes/README.md) | 5 of 5 | `e2e/big-game.spec.ts`<br>`e2e/first-basket.spec.ts`<br>`e2e/layout.spec.ts`<br>`e2e/rotation.spec.ts`<br>`review/physical-devices.md` |
| [L2-042](../specs/L2.md#l2-042-offer-home-court-and-night-game) | Offer Home Court and Night Game | [L1-012](../specs/L1.md#l1-012-devices-input-and-themes) | [Fit every device, input and theme](experience/fit-devices-and-themes/README.md) | 4 of 4 | `e2e/accessibility.spec.ts`<br>`e2e/themes.spec.ts`<br>`unit/resolve-theme.test.ts` |
| [L2-043](../specs/L2.md#l2-043-meet-wcag-22-aa) | Meet WCAG 2.2 AA | [L1-013](../specs/L1.md#l1-013-accessibility) | [Meet accessibility needs](experience/meet-accessibility/README.md) | 7 of 7 | `build/page-markup.test.ts`<br>`content/design-tokens.test.ts`<br>`e2e/accessibility.spec.ts`<br>`e2e/keyboard-focus.spec.ts`<br>`e2e/layout.spec.ts`<br>`review/screen-reader.md`<br>`review/wcag-checklist.md` |
| [L2-044](../specs/L2.md#l2-044-caption-all-speech) | Caption all speech | [L1-013](../specs/L1.md#l1-013-accessibility) | [Meet accessibility needs](experience/meet-accessibility/README.md) | 5 of 5 | `e2e/captions.spec.ts`<br>`e2e/layout.spec.ts`<br>`e2e/speech-fallback.spec.ts`<br>`unit/caption-needed.test.ts`<br>`unit/mask-word.test.ts` |
| [L2-045](../specs/L2.md#l2-045-reduce-motion) | Reduce motion | [L1-013](../specs/L1.md#l1-013-accessibility) | [Meet accessibility needs](experience/meet-accessibility/README.md) | 4 of 4 | `e2e/reduced-motion.spec.ts`<br>`unit/motion-policy.test.ts`<br>`unit/move-director.test.ts` |
| [L2-046](../specs/L2.md#l2-046-never-flash-or-rely-on-colour) | Never flash or rely on colour | [L1-013](../specs/L1.md#l1-013-accessibility) | [Meet accessibility needs](experience/meet-accessibility/README.md) | 3 of 3 | `content/moves.test.ts`<br>`e2e/flash.spec.ts`<br>`e2e/greyscale.spec.ts`<br>`review/approved-designs.md`<br>`review/greyscale.md` |
| [L2-047](../specs/L2.md#l2-047-save-and-resume-by-itself) | Save and resume by itself | [L1-014](../specs/L1.md#l1-014-automatic-progress) | [Save and resume](platform/save-and-resume/README.md) | 5 of 5 | `e2e/resume.spec.ts`<br>`e2e/two-tabs.spec.ts`<br>`unit/merge-saves.test.ts`<br>`unit/progress-service.test.ts`<br>`unit/resolve-return.test.ts` |
| [L2-048](../specs/L2.md#l2-048-recover-damaged-or-blocked-storage) | Recover damaged or blocked storage | [L1-014](../specs/L1.md#l1-014-automatic-progress) | [Save and resume](platform/save-and-resume/README.md) | 6 of 6 | `e2e/save-recovery.spec.ts`<br>`unit/migrations.test.ts`<br>`unit/parse-save.test.ts`<br>`unit/progress-service.test.ts`<br>`unit/progress-store.test.ts` |
| [L2-049](../specs/L2.md#l2-049-contact-no-other-server) | Contact no other server | [L1-015](../specs/L1.md#l1-015-child-privacy-and-safety) | [Protect privacy and safety](platform/protect-privacy/README.md) | 4 of 4 | `build/no-tracking.test.ts`<br>`build/security-policy.test.ts`<br>`e2e/privacy.spec.ts` |
| [L2-050](../specs/L2.md#l2-050-collect-no-personal-information) | Collect no personal information | [L1-015](../specs/L1.md#l1-015-child-privacy-and-safety) | [Protect privacy and safety](platform/protect-privacy/README.md) | 4 of 4 | `content/screen-inventory.test.ts`<br>`e2e/parent-settings.spec.ts`<br>`e2e/privacy.spec.ts` |
| [L2-051](../specs/L2.md#l2-051-treat-stored-data-and-dependencies-as-untrusted) | Treat stored data and dependencies as untrusted | [L1-015](../specs/L1.md#l1-015-child-privacy-and-safety) | [Protect privacy and safety](platform/protect-privacy/README.md) | 4 of 4 | `build/dependencies.test.ts`<br>`build/lint-rules.test.ts`<br>`build/secrets.test.ts`<br>`e2e/hostile-input.spec.ts`<br>`unit/parse-save.test.ts` |
| [L2-052](../specs/L2.md#l2-052-prerender-every-route) | Prerender every route | [L1-016](../specs/L1.md#l1-016-static-application-and-replaceable-content) | [Build the static game](platform/build-static-game/README.md) | 4 of 4 | `build/static-output.test.ts`<br>`e2e/hydration.spec.ts`<br>`e2e/without-javascript.spec.ts` |
| [L2-053](../specs/L2.md#l2-053-use-the-required-technology) | Use the required technology | [L1-016](../specs/L1.md#l1-016-static-application-and-replaceable-content) | [Build the static game](platform/build-static-game/README.md) | 4 of 4 | `build/technology.test.ts`<br>`review/readme.md` |
| [L2-054](../specs/L2.md#l2-054-validate-content-files) | Validate content files | [L1-016](../specs/L1.md#l1-016-static-application-and-replaceable-content) | [Validate content behind one interface](platform/validate-content/README.md) | 4 of 4 | `build/failed-build.test.ts`<br>`build/lint-rules.test.ts`<br>`build/new-word.test.ts`<br>`build/technology.test.ts`<br>`content/content-files.test.ts`<br>`content/schema-errors.test.ts`<br>`e2e/spell-and-score.spec.ts` |
| [L2-055](../specs/L2.md#l2-055-read-content-through-one-interface) | Read content through one interface | [L1-016](../specs/L1.md#l1-016-static-application-and-replaceable-content) | [Validate content behind one interface](platform/validate-content/README.md) | 3 of 3 | `build/lint-rules.test.ts`<br>`build/static-output.test.ts`<br>`e2e/privacy.spec.ts`<br>`unit/content-source.test.ts` |
| [L2-056](../specs/L2.md#l2-056-build-with-one-command) | Build with one command | [L1-017](../specs/L1.md#l1-017-offline-play-and-launching) | [Build the static game](platform/build-static-game/README.md) | 4 of 4 | `build/clean-build.test.ts`<br>`build/failed-build.test.ts`<br>`review/readme.md` |
| [L2-057](../specs/L2.md#l2-057-run-from-any-static-host-and-folder) | Run from any static host and folder | [L1-017](../specs/L1.md#l1-017-offline-play-and-launching) | [Build the static game](platform/build-static-game/README.md) | 3 of 3 | `e2e/subfolder.spec.ts` |
| [L2-058](../specs/L2.md#l2-058-work-offline-after-the-first-load) | Work offline after the first load | [L1-017](../specs/L1.md#l1-017-offline-play-and-launching) | [Play offline and update safely](platform/play-offline/README.md) | 5 of 5 | `build/size-limits.test.ts`<br>`e2e/offline.spec.ts`<br>`perf/frame-rate.spec.ts`<br>`unit/download-queue.test.ts` |
| [L2-059](../specs/L2.md#l2-059-update-without-interrupting) | Update without interrupting | [L1-017](../specs/L1.md#l1-017-offline-play-and-launching) | [Play offline and update safely](platform/play-offline/README.md) | 3 of 3 | `e2e/update.spec.ts` |
| [L2-060](../specs/L2.md#l2-060-launch-with-a-double-click) | Launch with a double-click | [L1-017](../specs/L1.md#l1-017-offline-play-and-launching) | [Launch with a double-click](platform/launch-by-double-click/README.md) | 7 of 7 | `build/launcher.test.ts`<br>`e2e/launcher.spec.ts`<br>`review/launcher-macos.md`<br>`review/launcher-windows.md` |
| [L2-061](../specs/L2.md#l2-061-become-playable-within-3-seconds) | Become playable within 3 seconds | [L1-018](../specs/L1.md#l1-018-performance) | [Start fast and run smoothly](platform/perform-smoothly/README.md) | 4 of 4 | `e2e/first-basket.spec.ts`<br>`perf/activity-load.spec.ts`<br>`perf/first-load.spec.ts`<br>`perf/input-latency.spec.ts` |
| [L2-062](../specs/L2.md#l2-062-keep-the-first-download-small) | Keep the first download small | [L1-018](../specs/L1.md#l1-018-performance) | [Start fast and run smoothly](platform/perform-smoothly/README.md) | 3 of 3 | `build/size-limits.test.ts`<br>`perf/first-download.spec.ts` |
| [L2-063](../specs/L2.md#l2-063-animate-at-60-frames-per-second) | Animate at 60 frames per second | [L1-018](../specs/L1.md#l1-018-performance) | [Start fast and run smoothly](platform/perform-smoothly/README.md) | 4 of 4 | `perf/frame-rate.spec.ts`<br>`perf/memory.spec.ts`<br>`review/named-devices.md`<br>`unit/move-timing.test.ts`<br>`unit/quality-governor.test.ts` |
| [L2-064](../specs/L2.md#l2-064-keep-playing-when-a-file-fails) | Keep playing when a file fails | [L1-019](../specs/L1.md#l1-019-error-handling) | [Recover from errors](platform/recover-from-errors/README.md) | 4 of 4 | `content/kind-words.test.ts`<br>`e2e/file-failure.spec.ts`<br>`unit/asset-loader.test.ts` |
| [L2-065](../specs/L2.md#l2-065-recover-from-code-errors-and-wrong-addresses) | Recover from code errors and wrong addresses | [L1-019](../specs/L1.md#l1-019-error-handling) | [Recover from errors](platform/recover-from-errors/README.md) | 4 of 4 | `e2e/code-error.spec.ts`<br>`e2e/file-failure.spec.ts`<br>`e2e/not-found.spec.ts`<br>`unit/answerable-guard.test.ts`<br>`unit/next-recovery.test.ts` |
| [L2-066](../specs/L2.md#l2-066-help-an-adult-report-a-problem) | Help an adult report a problem | [L1-019](../specs/L1.md#l1-019-error-handling) | [Recover from errors](platform/recover-from-errors/README.md) | 4 of 4 | `e2e/console-clean.spec.ts`<br>`e2e/parent-info.spec.ts`<br>`unit/fault-log.test.ts` |
| [L2-067](../specs/L2.md#l2-067-prove-the-learning-engine-with-unit-tests) | Prove the learning engine with unit tests | [L1-020](../specs/L1.md#l1-020-verification-and-maintainability) | [Prove every requirement](quality/prove-every-requirement/README.md) | 4 of 4 | `build/coverage.test.ts`<br>`build/lint-rules.test.ts`<br>`build/traceability.test.ts`<br>`build/voice-in-build.test.ts`<br>`content/word-bank.test.ts`<br>`unit/question-generators.test.ts` |
| [L2-068](../specs/L2.md#l2-068-prove-every-journey-in-the-browser) | Prove every journey in the browser | [L1-020](../specs/L1.md#l1-020-verification-and-maintainability) | [Prove every requirement](quality/prove-every-requirement/README.md) | 5 of 5 | `build/lint-rules.test.ts`<br>`build/test-processes.test.ts`<br>`build/traceability.test.ts`<br>`e2e/first-basket.spec.ts`<br>`e2e/journeys.spec.ts`<br>`e2e/privacy.spec.ts` |
| [L2-069](../specs/L2.md#l2-069-run-all-required-checks-with-one-command) | Run all required checks with one command | [L1-020](../specs/L1.md#l1-020-verification-and-maintainability) | [Prove every requirement](quality/prove-every-requirement/README.md) | 4 of 4 | `build/documented-commands.test.ts`<br>`build/test-command.test.ts`<br>`build/traceability.test.ts` |
| [L2-070](../specs/L2.md#l2-070-reveal-one-layer-at-a-time) | Reveal one layer at a time | [L1-021](../specs/L1.md#l1-021-simple-first-deeper-on-request) | [Reveal one layer at a time](experience/reveal-one-layer/README.md) | 10 of 10 | `content/screen-inventory.test.ts`<br>`e2e/calm-waiting.spec.ts`<br>`e2e/first-layers.spec.ts`<br>`e2e/parent-gate.spec.ts`<br>`review/five-second-review.md`<br>`unit/feature-visibility.test.ts`<br>`unit/moment-queue.test.ts` |

## Update a design

1. Edit the feature page and the `.puml` source beside its image.
2. Draw the images again with the repository's [design skill](../../.agents/skills/writing-software-design-documents/SKILL.md). PlantUML and Graphviz are needed.
3. Keep this coverage table, the feature page and the requirements in the same commit.
