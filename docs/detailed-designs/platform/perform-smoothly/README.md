# Start fast and run smoothly

## Overview

The game starts within 3 seconds, downloads under 2 MB before the first shot and animates at 60 frames per second on an ordinary laptop or tablet.

The *first-shot pack* is the set of files that the opening screen and first shot need. A *frame budget* is the 16.7 ms in which the browser prepares one picture. The *quality governor* reduces decoration when a device falls behind.

## Description

### Components

- **`first-shot-pack.json`** — build output that lists the files allowed before the first shot.
- **`AssetLoader`** — port for every file request, with groups and priorities.
- **`QualityGovernor`** — watches frame times and lowers decoration by one step.
- **`FrameClock`** — one `requestAnimationFrame` loop for canvas particles.
- **`ActivityCurtain`** — moving character shown while an activity loads.
- **`scripts/check-size.mjs`** — adds compressed sizes and lists the largest files.

### Interfaces

```ts
type AssetGroup = 'firstShot' | `activity:${ActivityId}` | `league:${LeagueId}` | 'rest';
interface AssetLoader {
  ready(group: AssetGroup, timeoutMs: number): Promise<'ready' | 'failed'>;
  get(path: string): Promise<AssetResult>;
}
type Quality = 'full' | 'lighter' | 'plain';
interface QualityGovernor { sample(frameMs: number): void; readonly quality: Quality }
```

### Download budget

Limits below are working targets, in compressed kilobytes. Their sum is 1 200, which leaves 800 before the requirement's limit. The trial build measured 73 for React, the router and the generator's client code.

| Part | Limit |
| --- | ---: |
| HTML and CSS | 30 |
| Scripts | 200 |
| Core content | 60 |
| Court, one hero and one dino | 450 |
| Voice for the first shot | 120 |
| Sound effects | 260 |
| One font, limited to the needed letters | 80 |

### Frame rules

- Moves animate only `transform` and `opacity`.
- React does not render during a move. It renders before the move and after it.
- At most 120 particles exist, in one canvas, taken from a fixed pool.
- Time drives every move, so 30, 60 and 120 Hz displays show the same length.
- Background downloads pause while a move runs.
- Frames slower than 45 a second for 3 s lower the quality by one step. It rises again only at the next activity.

| Quality | Removes |
| --- | --- |
| `full` | Nothing |
| `lighter` | Ball trail and half of the particles |
| `plain` | All particles and background movement |

### Data

Decoded clips and art are kept for the current activity and the map. Leaving an activity releases the rest, which bounds memory.

### Failure handling

- A group that misses its limit follows [L2-064](../recover-from-errors/README.md).
- A tap before hydration is kept by `earlyTap` and handed over.
- If frame timing is unavailable, the quality stays `full`.

### Security

Measurements stay in memory. Nothing is sent or stored.

### Test design

Load specs use the reference connection and a CPU slowed 4 times, five times each, and compare medians. `PerformanceProbe` records taps, frames and heap size. The frame-rate criterion also needs a named laptop and a named tablet. Their results are recorded in `docs/reviews/`. The automatic run on a shared machine is a warning signal and not proof. Display rates are simulated in unit tests by driving the clock at 30, 60 and 120 steps a second. The recovery path slows a device and then opens a new activity at full quality.

### Dependencies

The owner names the two devices, as uncertain requirement U-05 in [L1](../../../specs/L1.md#uncertain-requirements) records: laptop `<TO SUPPLY>`, tablet `<TO SUPPLY>`.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-061`](../../../specs/L2.md#l2-061-become-playable-within-3-seconds) | [`L1-018`](../../../specs/L1.md#l1-018-performance) | The opening screen must respond quickly on a first visit. |
| [`L2-062`](../../../specs/L2.md#l2-062-keep-the-first-download-small) | [`L1-018`](../../../specs/L1.md#l1-018-performance) | Little must be downloaded before the first shot. |
| [`L2-063`](../../../specs/L2.md#l2-063-animate-at-60-frames-per-second) | [`L1-018`](../../../specs/L1.md#l1-018-performance) | Play must be smooth on ordinary devices. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-061 AC1 | `perf/first-load.spec.ts` | Five first visits on the reference connection and device | Navigation to a working play button is timed | The median is at most 3 s |
| L2-061 AC2 | `e2e/first-basket.spec.ts` | Scripts delayed through `page.route` | Play is tapped before hydration | After hydration the shot appears with no second tap |
| L2-061 AC3 | `perf/input-latency.spec.ts` | 50 taps on play controls on the reference device | Time to visible feedback is measured | The 95th percentile is at most 100 ms |
| L2-061 AC4 | `perf/activity-load.spec.ts` | Each activity with its files not yet stored | It is opened on the reference connection | It is ready within 3 s and the moving character shows meanwhile |
| L2-062 AC1 | `perf/first-download.spec.ts`, `build/size-limits.test.ts` | An empty cache and a gzip server | Every transfer before the first shot is ready is added | The sum is under 2 000 000 bytes, with voice and sound included |
| L2-062 AC2 | `perf/first-download.spec.ts` | The same visit | Requests before the first shot is ready are listed | All belong to the first-shot pack |
| L2-062 AC3 | `build/size-limits.test.ts` | A planted 2 MB file in the pack | The size check runs | It fails and lists the largest files; without the file it passes |
| L2-063 AC1 | `perf/frame-rate.spec.ts`, `review/named-devices.md` | A scripted Big Game on the named laptop and tablet | 60 s are recorded | The average is at least 58 frames a second, 95% take at most 20 ms and none over 100 ms |
| L2-063 AC2 | `perf/memory.spec.ts` | Five Big Games without a reload | Heap size is measured after each, following a forced collection | The fifth is at most 20% above the second |
| L2-063 AC3 | `unit/quality-governor.test.ts`, `perf/frame-rate.spec.ts` | Frames held below 45 a second for 3 s | Play continues | Decoration is reduced, while input, speech and results are the same |
| L2-063 AC4 | `unit/move-timing.test.ts` | One shot driven at 30, 60 and 120 Hz | Each is timed | Lengths differ by at most 5% |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Files arrive in groups, so the first shot waits for little.

![Containers](diagrams/c4-container.png)

### Components

The governor changes decoration only. It has no path to rules or input.

![Components](diagrams/c4-component.png)

### Class structure

`QualityGovernor` is pure and takes frame times as numbers.

![Class structure](diagrams/class-structure.png)

### Behaviour: start within the limits

A tap is useful from the first paint, before React is ready.

![Behaviour: start within the limits](diagrams/sequence-first-load.png)
