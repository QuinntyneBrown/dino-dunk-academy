# Validate content behind one interface

## Overview

All words, sentences, characters, rewards, courts and interface text live in content files. The build checks every file before it makes a page. Game code reaches content through one small interface, so a later content system can replace the files without a change to game code.

A *schema* states the shape and limits of one kind of record. A *content source* is anything that can return the whole content. The *catalog* is the read-only view that game code uses.

## Description

### Components

- **`ContentSource`** — build-time port with one method.
- **`FileContentSource`** — the only module that reads `content/`.
- **`InMemoryContentSource`** — test version of the port.
- **`contentSchemas`** — Zod schemas. Every content type in the game is inferred from them.
- **`validateContent`** — checks shape, then identifiers, references, media and language rules.
- **`compileContent`** — writes one core chunk and one chunk for each league.
- **`ContentCatalog`** — run-time port used by the engine and screens.
- **`ChunkCatalog`** — adapter that loads compiled chunks through `AssetLoader`.

### Interfaces

```ts
interface ContentSource { load(): Promise<unknown> }           // build time only
interface ContentCatalog {
  text(id: TextId): string;
  utterance(id: UtteranceId, values?: Record<string, string>): Utterance;
  words(league: LeagueId): readonly WordRecord[];
  skills(): readonly Skill[];
  settings(): AdaptationSettings & ProblemSettings;
  roster(): Roster; courts(): readonly Court[]; rewards(): readonly RewardItem[];
}
interface ContentIssue { file: string; entry: string; field: string; message: string }
function validateContent(raw: unknown, media: MediaIndex): Content | ContentIssue[];
```

### Content files

| File | Holds |
| --- | --- |
| `text.json`, `utterances.json` | Interface text; spoken lines with clips and captions |
| `skills.json`, `words/<league>.json` | Skills and the word bank |
| `problem-settings.json`, `adaptation.json` | Number ranges, pace and level rules |
| `heroes.json`, `dinos.json`, `rewards.json`, `courts.json`, `moves.json` | Characters, collection, places and moves |
| `screens.json` | Each screen's controls and their purpose |
| `discouraging-words.json`, `pronunciations.json` | Language and voice rules |
| `assets.json`, `reviews.json` | Asset register and dated reviews |
| `media/` | Clips, sounds, pictures and art |

### Validation order

1. Parse each file and apply its schema. Unknown fields are errors.
2. Check that identifiers are unique within their kind.
3. Check that every reference resolves, such as a skill, clip, court or anchor.
4. Check that every media file exists, matches its registered hash and has an allowed type.
5. Apply content rules: counts, sentence length, kind words and Canadian spelling.

All issues are collected and printed together, one a line, as file, entry, field and expectation.

### Data

The core chunk holds interface text, the roster, courts and the first-shot content. A league chunk holds its words and utterances. Chunks are JSON files with hashed names.

### Failure handling

- An invalid file stops the build, as described in [Build the static game](../build-static-game/README.md).
- At run time, a chunk that fails to load is retried and then follows [L2-064](../recover-from-errors/README.md).
- `isAnswerable` guards the engine against an invalid item that still reaches the browser.

### Security

Content is data and never code. Identifiers match `^[a-z0-9-]+$`, and media paths cannot leave `content/media/`. SVG files with scripts, event attributes or outside references are rejected.

### Test design

Each schema rule has one valid and one broken fixture. The loader and engine run once with `InMemoryContentSource`, which proves that the port is enough. Browser specs fulfil chunk requests with fixture content through `page.route`. The recovery test breaks a file, reads the named issue, repairs it and validates again.

### Dependencies

Lint rules `react/jsx-no-literals` and `no-restricted-imports` enforce the boundary. No content system is chosen or prepared.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-054`](../../../specs/L2.md#l2-054-validate-content-files) | [`L1-016`](../../../specs/L1.md#l1-016-static-application-and-replaceable-content) | All content must sit in typed files that are checked before every build. |
| [`L2-055`](../../../specs/L2.md#l2-055-read-content-through-one-interface) | [`L1-016`](../../../specs/L1.md#l1-016-static-application-and-replaceable-content) | Game code must not know where content comes from. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-054 AC1 | `build/lint-rules.test.ts`, `content/content-files.test.ts` | The source, plus a planted component with written text | Lint and a listing of content kinds run | The source passes, every kind is in `content/`, and the planted text fails |
| L2-054 AC2 | `content/schema-errors.test.ts`, `build/failed-build.test.ts` | Fixtures with a missing field, wrong type, duplicate, unknown reference and missing media file | Validation and the build run | Each fails and names the file, entry and field |
| L2-054 AC3 | `build/technology.test.ts`, `content/schema-errors.test.ts` | The content types | The type check compares them with the schemas | Each game type is inferred from a schema, and no second declaration exists |
| L2-054 AC4 | `build/new-word.test.ts`, `e2e/spell-and-score.spec.ts` | A valid new word with media in a copy of the content | The game is rebuilt | The word is in the chunk and appears in play with no source change |
| L2-055 AC1 | `build/lint-rules.test.ts` | The source, plus a planted import of a content file | The import rule runs | Only `FileContentSource` reads content, and the planted import fails |
| L2-055 AC2 | `unit/content-source.test.ts` | `InMemoryContentSource` with a small valid set | The loader compiles it and the engine plays 50 items | Both work with no other change |
| L2-055 AC3 | `build/static-output.test.ts`, `e2e/privacy.spec.ts` | The bundle and the traffic of a full journey | They are searched | Only built chunks are requested, and no content system client or setting exists |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Content flows one way, from files through the build to static chunks.

![Containers](diagrams/c4-container.png)

### Components

The left side runs at build time and the right side in the browser. They share only schemas and chunk files.

![Components](diagrams/c4-component.png)

### Class structure

Two sources implement the build port. The engine knows only the catalog.

![Class structure](diagrams/class-structure.png)

### Behaviour: validate and compile

Every issue is reported in one run.

![Behaviour: validate and compile](diagrams/sequence-validate.png)
