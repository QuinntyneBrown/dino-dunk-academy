# Play offline and update safely

## Overview

After the first load, the game downloads the rest of its files in the background. It then works with no connection. A new release arrives the same way and waits until the child next opens the game.

A *service worker* is a script that the browser runs beside the page to answer its requests. An *offline copy* is the set of files for one release. A *release* is identified by the hash in `release.json`.

## Description

### Components

- **`src/sw/sw.ts`** — service worker with no outside library.
- **`offline-manifest.json`** — every file of the release, with its hash, size and league.
- **`OfflineService`** — page-side port. It starts the download and reports its state.
- **`DownloadQueue`** — two requests at a time, paused during animation and resumable.
- **`OfflineState`** — text in the parent corner.

### Interfaces

```ts
type OfflineState =
  | { kind: 'notStarted' } | { kind: 'downloading'; done: number; total: number }
  | { kind: 'ready' } | { kind: 'unavailable'; reason: 'unsupported' | 'noSpace' };
interface OfflineService {
  start(): void; pause(): void; resume(): void;
  state(): OfflineState; subscribe(listener: (s: OfflineState) => void): () => void;
  has(activity: ActivityId, league: LeagueId): Promise<boolean>;
}
```

### Caches

| Cache | Key | Content |
| --- | --- | --- |
| Shell | `dda:<scope>:shell:<release>` | Pages, scripts, styles, core content and first-shot files |
| Media | `dda:<scope>:media` | Hashed clips, art and league chunks, shared by releases |

The scope is the game's folder, so two copies on one host stay apart. Hashed media never changes, so a new release downloads only new files.

### First load

1. The opening screen loads and becomes usable. The first-shot files finish loading.
2. After 2 s of calm, `OfflineService` registers the worker. This happens even if the child has not tapped.
3. The worker installs the shell from the browser's HTTP cache where possible.
4. `DownloadQueue` fetches the league in play first, then the others.
5. When every file matches the manifest, the state becomes `ready`.

"First shot is ready" in L2-062 therefore means that its files are loaded, whether or not play was tapped. At 10 Mbit/s, 75 MB takes about 60 s, inside the two-minute limit.

### Serving and updating

- The worker answers from the cache first. A file missing from it goes to the network and is then stored.
- A new worker installs its whole shell, or fails and is discarded. It never calls `skipWaiting` on its own.
- New media downloads only after the current session ends its activity.
- When a page opens, no other game tab exists and a worker is waiting, the old worker activates it and answers with an empty page that reloads at once. This happens before any screen appears.
- Activation deletes shells of older releases, then media that the new manifest does not list.

### Data

The queue needs no progress record. It compares the manifest with the cache and fetches what is missing, so it continues after a break. `navigator.storage.persist()` is not called, because Firefox asks the user for permission, which L2-050 AC3 rules out.

### Failure handling

| Condition | Response |
| --- | --- |
| Network drops | The queue stops and continues on the `online` event or the next visit |
| Activity files missing while offline | [L2-064](../recover-from-errors/README.md) offers an activity that `has` confirms |
| Cache quota refused | State `unavailable`, and online play continues |
| Service workers unsupported | Same as refused |
| A cached file is missing later | The worker fetches it again when online |
| Safari removes site data after long disuse | The next online visit downloads it again; the README tells parents |

### Security

The worker handles only `GET` requests in its own scope and origin. It stores a response only when the status is 200 and the hash equals the manifest.

### Test design

Most browser specs block service workers, so that `page.route` sees every request. `offline.spec.ts` and `update.spec.ts` allow them, run in Chromium and use `context.setOffline`. `StaticServer` can swap releases, delay files and cut a response, which tests updates without a backend. WebKit and Firefox run one offline journey. `OfflineStatePanel` is the component object. The recovery path cuts the network halfway and restores it.

### Dependencies

Service workers need HTTPS or `127.0.0.1`. The [launcher](../launch-by-double-click/README.md) supplies the second. [Build](../build-static-game/README.md) writes the manifest.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-058`](../../../specs/L2.md#l2-058-work-offline-after-the-first-load) | [`L1-017`](../../../specs/L1.md#l1-017-offline-play-and-launching) | Once the game has loaded and finished its background download, it must work with no connection. |
| [`L2-059`](../../../specs/L2.md#l2-059-update-without-interrupting) | [`L1-017`](../../../specs/L1.md#l1-017-offline-play-and-launching) | A new release must arrive safely. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-058 AC1 | `e2e/offline.spec.ts` | An empty profile on the reference connection | The opening screen stays open for up to 2 minutes | The corner says "Ready to play offline", and the cache equals the manifest for all four leagues |
| L2-058 AC2 | `e2e/offline.spec.ts` | The ready state | The network is off and the browser context reopens with its profile | Every route and activity works, and clips play with no browser speech |
| L2-058 AC3 | `e2e/offline.spec.ts` | Only the first league is downloaded | The network drops and the child continues | Her activity continues, and another league's activity shows the friendly stand-in |
| L2-058 AC4 | `unit/download-queue.test.ts`, `e2e/offline.spec.ts`, `perf/frame-rate.spec.ts` | A download in progress | The child plays, then the page closes and reopens | Frame limits hold, and no finished file is requested twice |
| L2-058 AC5 | `build/size-limits.test.ts`, `e2e/offline.spec.ts` | The manifest, and a browser that refuses space | Sizes are added; the game is played | The total is at most 75 MB, play works online, and the corner says that offline play is unavailable |
| L2-059 AC1 | `e2e/update.spec.ts` | A play in progress | `StaticServer` changes to a newer release | No reload happens and all files come from the current release |
| L2-059 AC2 | `e2e/update.spec.ts` | The newer release is complete | The game is closed and opened | The new release shows in game information, and progress is equal |
| L2-059 AC3 | `e2e/update.spec.ts` | The newer release fails on its tenth file | The game is opened online and offline | The earlier release works in both, and a later retry installs the new one |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

The service worker sits between the app and its files.

![Containers](diagrams/c4-container.png)

### Components

The page controls when to download, and the worker controls what to serve.

![Components](diagrams/c4-component.png)

### Class structure

The manifest is the single list of what an offline copy contains.

![Class structure](diagrams/class-structure.png)

### Behaviour: download for offline play

The download starts only after the first shot can be played.

![Behaviour: download for offline play](diagrams/sequence-first-download.png)

### Behaviour: update to a new release

The child never sees a reload during play.

![Behaviour: update to a new release](diagrams/sequence-update.png)
