# Save and resume

## Overview

The game saves by itself on the child's device. She can leave at any moment and return to the same play. If the saved data is missing, damaged or blocked, play continues and the best remaining copy is used.

A *save* is one versioned record of progress, settings and the activity in progress. A *slot* is one of two storage places that take turns, so the last good copy always survives a broken write. A *resume point* describes the unfinished activity.

## Description

### Components

- **`ProgressService`** — holds the current save in memory, applies changes and notifies screens.
- **`ProgressStore`** — port for reading, writing and erasing. All data access goes through it.
- **`LocalProgressStore`** — adapter over `localStorage` with two slots.
- **`MemoryProgressStore`** — adapter for blocked storage and for unit tests.
- **`parseSave`** — checks untrusted data and repairs it section by section.
- **`migrations`** — one pure function for each past format.
- **`mergeSaves`** — combines the saves of two tabs.

### Interfaces

```ts
interface ProgressStore {
  read(): ReadResult;                       // newest valid slot, or why none
  write(save: Save): WriteResult;           // 'saved' | 'blocked' | 'newerFormat'
  clear(): 'cleared' | 'blocked';
  onExternalChange(listener: (save: Save | null) => void): () => void;
}
interface ReadResult { save: Save | null; state: 'none' | 'ok' | 'recovered' | 'unreadable' | 'newerFormat' | 'blocked' }
```

Unit tests mock `ProgressStore`. No database exists, and no test uses one.

### Data

```ts
interface Save {
  format: 1; revision: number; lastPlayed: string;
  learner: LearnerState; rewards: Rewards; choices: Choices; settings: Settings;
  resume: ResumePoint | null;
}
interface ResumePoint {
  activity: 'numberDunk' | 'spellAndScore' | 'bigGame'; courtId: string; startedOn: string;
  itemKey: string; round?: RoundState; match?: MatchState;
}
```

Keys are `dda:<base folder>:a`, `:b`, `:theme` and `:faults`, so two copies on one host stay apart. Each slot holds the JSON text and its checksum. A full save is estimated at 60 kB. The build tests measure a worst case against a limit of 500 kB.

### Saving rules

- `commit` writes at once after a completed play, an unlock or a settings change.
- It writes again on `visibilitychange` to hidden and on `pagehide`. `localStorage` is synchronous, so the write finishes before the page closes.
- Each write replaces the older slot and raises `revision`. A crash during a write damages at most that slot.
- An unfinished item restarts from the beginning and records no miss.
- An activity from today resumes at once. One from an earlier day opens a spoken choice: continue or map.

### Two tabs

Before each write, the store reads the newest slot. If its revision is not the one this tab last saw, `mergeSaves` runs first.

| Part | Merge |
| --- | --- |
| Courts, trophies, items and stickers | Union |
| Stars | Larger value for each activity |
| Learner state, choices, settings and resume | The tab that writes |

Each tab also merges when the `storage` event arrives. An item earned in either tab therefore returns to storage on the next write. A reset is broadcast and not merged.

### Failure handling

| Condition | Child sees | Parent corner says |
| --- | --- | --- |
| No save | First visit | Nothing |
| One slot damaged | Normal game from the other slot | Nothing |
| Both damaged | Every valid section is kept; the rest uses defaults | Nothing, if any section survives |
| Nothing recoverable | Normal opening screen | Earlier progress could not be read |
| Storage blocked or full | Normal game for this session | Progress is not being saved |
| Save from a newer release | Normal game for this session | A newer version saved this progress; it is unchanged |

`write` first tests storage with a read-back. After a failure the service continues with `MemoryProgressStore` and tries the real store again after each play.

### Security

Saved text is untrusted. `parseSave` rejects text over 500 kB before parsing it. Zod copies only known fields into new objects, so `__proto__` and similar keys never reach game state. Identifiers are checked against the catalog, numbers against their limits and scores against outcomes.

### Test design

`SaveBuilder` creates valid saves for browser specs and writes them with an init script before the page loads. `BrokenSaves` holds cut text, wrong types, unknown identifiers, impossible values and a future format. Specs read storage only to prove persistence. The visible result is always asserted as well. Recovery specs restore storage in the middle of a session and expect saving to continue.

### Dependencies

Schemas from [content validation](../validate-content/README.md) supply known identifiers. Uncertain requirement U-04 in [L1](../../../specs/L1.md#uncertain-requirements) asks about sharing between siblings; this design keeps one save a browser.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-047`](../../../specs/L2.md#l2-047-save-and-resume-by-itself) | [`L1-014`](../../../specs/L1.md#l1-014-automatic-progress) | Progress must be saved without any action, so that the child can leave at any time. |
| [`L2-048`](../../../specs/L2.md#l2-048-recover-damaged-or-blocked-storage) | [`L1-014`](../../../specs/L1.md#l1-014-automatic-progress) | Missing, damaged or unavailable saved data must never stop play. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-047 AC1 | `unit/progress-service.test.ts`, `e2e/resume.spec.ts` | A completed play, an unlock and a changed setting | 1 s passes after each | The change is in storage |
| L2-047 AC2 | `e2e/resume.spec.ts` | Each activity at its third play | The page is hidden and closed, then reopened, and play is tapped | The same activity, play, score, streak and special show; the item restarts and no miss is saved |
| L2-047 AC3 | `e2e/resume.spec.ts` | Play in progress | The page is killed with no closing events | On reopening, at most the unfinished play is missing |
| L2-047 AC4 | `unit/resolve-return.test.ts`, `e2e/resume.spec.ts` | A resume point from yesterday | Play is tapped | Continue and map are both visible and spoken, and each works |
| L2-047 AC5 | `unit/merge-saves.test.ts`, `e2e/two-tabs.spec.ts` | Two tabs of one game | Each earns a different star, item and court, and both save | The stored save is valid and holds all of them |
| L2-048 AC1 | `unit/progress-store.test.ts`, `e2e/save-recovery.spec.ts` | Empty storage | The game opens | The first-visit screen shows with no message |
| L2-048 AC2 | `unit/parse-save.test.ts`, `e2e/save-recovery.spec.ts` | One bad slot, then two bad slots with a valid rewards section | The game opens | The good copy loads in the first case, and the rewards survive in the second |
| L2-048 AC3 | `e2e/save-recovery.spec.ts` | Two slots of random text | The game opens, and then the parent corner | The child sees the normal opening, and the corner says that earlier progress could not be read |
| L2-048 AC4 | `unit/progress-service.test.ts`, `e2e/save-recovery.spec.ts` | Storage that throws on access, on write and when full | Each activity is played | All work, and the corner says that progress is not being saved; after storage recovers, saving resumes |
| L2-048 AC5 | `unit/migrations.test.ts` | One stored example of each past format | It is read | It converts to the current format with equal progress |
| L2-048 AC6 | `unit/progress-store.test.ts`, `e2e/save-recovery.spec.ts` | A save with format 2 | The game is played for three plays | Storage is byte for byte the same, and the session runs |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Progress stays in the browser's storage on the device.

![Containers](diagrams/c4-container.png)

### Components

Every read and write passes through the `ProgressStore` port.

![Components](diagrams/c4-component.png)

### Class structure

`ProgressService` depends on the port only, so tests supply the memory version.

![Class structure](diagrams/class-structure.png)

### Behaviour: save a play

The write replaces the older slot, so one good copy always remains.

![Behaviour: save a play](diagrams/sequence-save.png)

### Behaviour: open a damaged save

Each section is judged alone, so one bad value does not cost the rest.

![Behaviour: open a damaged save](diagrams/sequence-recover.png)
