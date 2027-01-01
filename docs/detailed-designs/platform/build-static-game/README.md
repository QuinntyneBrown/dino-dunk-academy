# Build the static game

## Overview

One command turns the source and content into a folder of static files. Each route is complete HTML at build time and becomes interactive in the browser, which is called *hydration*. The same folder works from a domain root or any subfolder, on a host with no rewrite rules.

A *finalize step* is the last part of the build. It makes addresses relative, adds the content security policy, checks the output and moves it into place.

## Description

### Technology choice

| Part | Exact version | Reason |
| --- | --- | --- |
| `react`, `react-dom` | 18.3.1 | Required by the brief |
| `vite-react-ssg` | 0.9.3 | Prerenders React Router routes; its peer range includes React 18 and Vite 8 |
| `react-router-dom` | 6.30.6 | The generator supports version 6 |
| `vite`, `@vitejs/plugin-react` | 8.4.6, 6.4.0 | Bundler for the generator |
| `typescript` | 6.0.3 | Newest line that `typescript-eslint` 8.79.0 supports |
| `zod` | 4.6.7 | One schema gives validation and types |
| Node.js | 24 or later in `engines`, as `package.json` already states; exact version in `.nvmrc` | Satisfies every tool |

Versions and peer ranges were read from the npm registry on 31 December 2026. Next.js was rejected because its static export fixes the base path at build time, and L2-057 needs one build for every folder.

### Evidence from a trial build

A throwaway build with these versions ran on 31 December 2026. Edge loaded it from `/` and `/games/dino/`, hydrated it, changed screens, reloaded and went back. The console stayed clean under a policy that allows inline scripts only by hash, except for the browser's request for a missing icon. The trial showed three generator behaviours that the finalize step corrects.

| Generator output | Correction |
| --- | --- |
| Links and images in prerendered HTML start with `/` | Rewrite them to `./` |
| The route `map.html` is written as `map.html.html` | Rename the file |
| Two inline scripts carry hydration data | Hash both into the policy |

### Components

- **`src/main.tsx`** — creates the app and finds its base folder from the page address.
- **`normalizeIndex`** — replaces an address that ends in `index.html` with its folder before the router starts, because the router knows the opening page as `/`.
- **`src/routes.tsx`** — the fixed route list. All pages lie side by side in one folder, so `./` is always right.
- **`assetUrl`** — resolves every media path against the base folder.
- **`scripts/build.mjs`** — runs the steps in order and stops at the first error.
- **`scripts/finalize.mjs`** — performs the corrections, policy, manifest and checks.

### Interfaces

```ts
type RouteId = 'index' | 'choose' | 'map' | 'number-dunk' | 'spell-and-score'
  | 'big-game' | 'locker-room' | 'parent' | '404';
interface RouteFile { id: RouteId; file: `${RouteId}.html`; title: string; heading: string }
interface Release { app: 'dino-dunk-academy'; release: string; builtAt: string }   // release.json
```

`release` is a hash of every other output file. `builtAt` is the date of the source commit and not the clock, so two builds of one commit match.

### Build steps

1. Delete `dist/` and any unfinished output.
2. Validate content and write content chunks.
3. Check types.
4. Build and prerender into `.build/`.
5. Finalize: relative addresses, file names, policy, `offline-manifest.json` and `release.json`.
6. Check that every route, clip and referenced file exists and that no address is absolute.
7. Rename `.build/` to `dist/`.

An error before step 7 leaves no `dist/`, so a failed build never looks complete.

### Data

The build is added to the repository's existing `package.json`, which already serves the issues viewer. The output has no runtime environment variable, source map or server file. File names carry content hashes except for pages, `release.json`, `offline-manifest.json` and `sw.js`.

### Failure handling

- With JavaScript disabled, each page shows its prerendered screen and one sentence in a `noscript` element.
- `404.html` carries its styles inline, because a host may serve it at any depth. See [Recover from errors](../recover-from-errors/README.md).
- Values known only in the browser, such as the save, render after hydration. The prerendered page shows the same neutral state to every child, which avoids a mismatch.

### Security

The build runs only pinned packages from the lock file. The output step rejects absolute addresses, other origins and inline scripts without a hash.

### Test design

Build tests read `dist/` with Node. Browser tests use `StaticServer`, a small test server that mounts the same folder at `/` and `/games/dino/` and can use gzip. Each route has a page object with its title and heading. The recovery test breaks one content file, expects a non-zero exit and no `dist/`, repairs it and builds again.

### Dependencies

[Content validation](../validate-content/README.md) runs inside this build. The unused template logos in `docs/assets/` are removed by the first implementation issue, which completes L2-053 AC4.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-052`](../../../specs/L2.md#l2-052-prerender-every-route) | [`L1-016`](../../../specs/L1.md#l1-016-static-application-and-replaceable-content) | Each route must be complete HTML at build time and then become interactive in the browser. |
| [`L2-053`](../../../specs/L2.md#l2-053-use-the-required-technology) | [`L1-016`](../../../specs/L1.md#l1-016-static-application-and-replaceable-content) | The application must use React 18 and TypeScript and keep nothing unused from the template. |
| [`L2-056`](../../../specs/L2.md#l2-056-build-with-one-command) | [`L1-017`](../../../specs/L1.md#l1-017-offline-play-and-launching) | One documented command must build the complete game. |
| [`L2-057`](../../../specs/L2.md#l2-057-run-from-any-static-host-and-folder) | [`L1-017`](../../../specs/L1.md#l1-017-offline-play-and-launching) | The same build must work from a domain root or a subfolder. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-052 AC1 | `build/static-output.test.ts` | A finished build | Its files are listed and parsed | Each of the nine routes has its own file with its title, heading and main content |
| L2-052 AC2 | `e2e/without-javascript.spec.ts` | A browser with JavaScript disabled | Each route opens | The prerendered screen and the JavaScript message are visible |
| L2-052 AC3 | `e2e/hydration.spec.ts` | Each route, with an empty and a full save | It loads and becomes interactive | The console has no error or warning and the layout shift is at most 0.1 |
| L2-052 AC4 | `build/static-output.test.ts` | The output folder | Every file type and text is checked | Only static file types exist, with no server code, route handler or environment variable |
| L2-053 AC1 | `build/technology.test.ts` | The lock file | Versions and the generator's peer range are read | Both React packages are 18.x, and the generator is exact and lists React 18 |
| L2-053 AC2 | `build/technology.test.ts` | `src/` | The strict type check and a file listing run | No error is reported and no `.js` or `.jsx` file exists |
| L2-053 AC3 | `build/technology.test.ts` | Dependencies and source | They are checked against a deny list, and unused files are searched for | No other interface framework, game backend or unused template file exists. The local issues viewer in `tools/` is a contributor tool and not part of the game |
| L2-053 AC4 | `build/technology.test.ts`, `review/readme.md` | The README and its images | They are searched for template names and read | They describe this project, with no placeholder or template branding |
| L2-056 AC1 | `build/clean-build.test.ts` | A clean clone after `npm ci` with the pinned Node.js | `npm run build` runs | It exits with 0 and `dist/` holds the complete game |
| L2-056 AC2 | `build/clean-build.test.ts` | One commit | It is built twice | File names and hashes are identical |
| L2-056 AC3 | `build/failed-build.test.ts` | One planted error each in content, types and media | The build runs | It exits with a non-zero code and no `dist/` exists; after repair it succeeds |
| L2-056 AC4 | `review/readme.md` | A Windows computer and a person new to the project | They follow the README | The game opens with no unwritten step, and the run is recorded |
| L2-057 AC1 | `e2e/subfolder.spec.ts` | One build mounted at `/` and `/games/dino/` | Each route, link, sound, image and reload is used | All work in both places with no failed request |
| L2-057 AC2 | `e2e/subfolder.spec.ts` | A plain file server with no rewrites or custom headers | Each route file is opened directly | It loads |
| L2-057 AC3 | `e2e/subfolder.spec.ts` | Copies at `/a/` and `/b/` on one host | Both are played | Each keeps its own save and offline files |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

The build runs on a contributor's computer. The host needs nothing but the files.

![Containers](diagrams/c4-container.png)

### Components

The finalize step makes one build work in every folder.

![Components](diagrams/c4-component.png)

### Class structure

Each step returns a result or throws one `BuildError` that names the file to fix.

![Class structure](diagrams/class-structure.png)

### Behaviour: build the game

`dist/` appears only after every check passes.

![Behaviour: build the game](diagrams/sequence-build.png)
