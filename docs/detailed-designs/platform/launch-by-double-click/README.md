# Launch with a double-click

## Overview

A parent starts the built game with a double-click on Windows or macOS. No developer tools, administrator rights or internet connection are needed.

Browsers block module scripts and service workers in pages opened as local files. The *launcher* therefore serves the `dist/` folder from the same computer and opens the default browser. Each launcher uses a tool that the system already includes.

## Description

### Components

- **`Play Dino Dunk (Windows).cmd`** — finds `dist/` beside itself and starts the server script.
- **`launcher/serve.ps1`** — file server for Windows PowerShell 5.1, which Windows 11 includes. It uses `System.Net.Sockets.TcpListener`.
- **`Play Dino Dunk (Mac).command`** — the same role on macOS.
- **`launcher/serve.pl`** — file server in Perl, which macOS includes.

### Interface

Both servers follow one contract, so one test suite covers them.

| Point | Rule |
| --- | --- |
| Address | `http://127.0.0.1:41735/`, always the same, so progress stays with the browser |
| Methods | `GET` and `HEAD`; anything else gets 405 |
| Files | Only files inside `dist/` after the path is resolved; anything else gets `404.html` with status 404 |
| Headers | Content type, length, `nosniff` and `no-cache` |
| Lifetime | Until its window is closed |

### Start sequence

1. If `dist/release.json` is missing, show a message in plain words with the build command, then wait for a key.
2. Ask `http://127.0.0.1:41735/release.json`. If it names `dino-dunk-academy`, open the browser and stop.
3. Otherwise start the server.
4. When it answers, open the default browser.
5. If another program holds the port, say so and ask the parent to close it or restart the computer.

A second port is not tried. Browser storage belongs to one address, so another port would show a child a game without her progress.

### Evidence

A trial of the PowerShell server ran on 31 December 2026 on Windows 11, as an ordinary user, with PowerShell 5.1. It served a prerendered trial build from a folder with a space and an accented letter. Edge loaded, hydrated and reloaded it. The server listened on `127.0.0.1` only, and two attempts to read a file outside the folder returned 404.

Three points are not verified: the double-click file itself, a copy downloaded from the internet, and everything on macOS.

### Data

The launcher stores nothing. Progress is in the browser under the fixed address.

### Failure handling

| Condition | Response |
| --- | --- |
| Game not built | Message with the build step |
| Already running | The browser opens again; no second server starts |
| Port held by another program | Plain message; nothing else changes |
| Scripts blocked by a work or school policy | The message names the policy, and the README suggests any static host |
| macOS blocks a downloaded file | The README explains **Open Anyway** in Privacy & Security |
| A request fails or stalls | It is dropped after 2 s and the server continues |

### Security

The server binds to the loopback address, so other computers cannot reach it. It checks that the resolved path starts with the game's folder, accepts no uploads and runs no program from a request. It rejects a `Host` header other than `127.0.0.1:41735` or `localhost:41735`, which stops another site from reaching it through a changed name record. The `.cmd` file sets the script policy for its own process only.

### Test design

`tests/build/launcher.test.ts` starts the real launcher with the browser command replaced, and checks the contract over HTTP. On Windows it runs the `.cmd` and PowerShell version. The Perl version runs wherever Perl exists. `launcher.spec.ts` runs the first basket against the address. These servers deliver static files only, so the rule against backends holds. The recovery path stops the server and launches again.

### Dependencies

A finished [build](../build-static-game/README.md). AC2 stays open until a person runs it on a Mac and records the result; this is uncertain requirement U-03 in [L1](../../../specs/L1.md#uncertain-requirements).

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-060`](../../../specs/L2.md#l2-060-launch-with-a-double-click) | [`L1-017`](../../../specs/L1.md#l1-017-offline-play-and-launching) | A parent must be able to start the built game on Windows or macOS without developer tools. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-060 AC1 | `e2e/launcher.spec.ts`, `review/launcher-windows.md` | Windows 11, a built game, no Node.js on the path and no connection | The launcher is double-clicked | The browser shows the game within 5 s and the first basket is scored |
| L2-060 AC2 | `build/launcher.test.ts`, `review/launcher-macos.md` | The Perl server under test, and a supported Mac | The macOS launcher is double-clicked | The result is the same, and the record names the version and each system warning |
| L2-060 AC3 | `build/launcher.test.ts` | The game in a folder named `Élan & jeux 2` | The launcher runs | The opening page and a clip return 200 |
| L2-060 AC4 | `e2e/launcher.spec.ts` | Progress from an earlier launch in one profile | The server stops and the launcher runs again | The progress is visible |
| L2-060 AC5 | `build/launcher.test.ts` | A running launcher | It is started again | The browser command runs again, one process listens, and no error shows |
| L2-060 AC6 | `build/launcher.test.ts` | No `dist/` folder | The launcher runs | A plain message names the build command; after a build it works |
| L2-060 AC7 | `build/launcher.test.ts` | A running server | Its address, path attempts, `Host` values and rights are checked | It listens on loopback only, returns nothing outside `dist/`, rejects other hosts and runs as an ordinary user |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

The launcher takes the place of a host on the parent's own computer.

![Containers](diagrams/c4-container.png)

### Components

A small starter and one server exist for each system, with the same contract.

![Components](diagrams/c4-component.png)

### Class structure

Both servers implement one contract.

![Class structure](diagrams/class-structure.png)

### Behaviour: launch the game

One address and one server keep progress in one place.

![Behaviour: launch the game](diagrams/sequence-launch.png)
