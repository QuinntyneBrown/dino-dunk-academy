# Protect privacy and safety

## Overview

The game collects nothing about the child. It contacts no other server during play, never asks who she is, and treats saved data, addresses and packages as possible attacks.

A *content security policy* is a list in each page that tells the browser which sources it may use. An *identifier* is any value that could single out a person or device, including a random number that is kept.

## Description

### Components

- **`contentSecurityPolicy`** — build function that writes the policy into each page.
- **`OutsideLink`** — the only component that renders an address on another site. It lives in the parent corner.
- **`PrivacyNote`** — plain explanation of what is stored, where, and how to erase it.
- **`parseSave`** and **`routeFromAddress`** — the two places where untrusted values enter.
- **`scripts/check-dependencies.mjs`** — audit with dated exceptions.
- **`NetworkGuard`** — test fixture that fails any request to another origin.

### Interfaces

```ts
function contentSecurityPolicy(inlineHashes: string[]): string;
function routeFromAddress(path: string): RouteId;                    // fixed list, otherwise '404'
interface AuditException { advisory: string; reason: string; reviewBy: string }
```

### Policy

```text
default-src 'none'; script-src 'self' <hashes>; style-src 'self' <hashes>; img-src 'self' data:;
media-src 'self'; connect-src 'self'; font-src 'self'; worker-src 'self'; manifest-src 'self';
frame-src 'none'; object-src 'none'; form-action 'none'; base-uri 'none'
```

Two libraries need care under this policy. Zod compiles checks with `Function` by default, so the app sets `z.config({ jitless: true })` before its first schema. Prerendered markup carries no `style` attribute, because the policy blocks it; moving parts set styles from script.

The policy is a `meta` element, because a plain host allows no custom headers. A `meta` policy cannot carry `frame-ancestors`, so another site could show the game inside a frame. The risk is low: the game has no account, and storage in a frame is usually separate. A host that allows headers should add `frame-ancestors 'none'`.

### Threats and controls

| Threat | Control |
| --- | --- |
| Script in saved data or an address | Schema copy of known fields, fixed routes, text rendering and the policy |
| Keys such as `__proto__` | Zod builds new objects from known fields only |
| A harmful package | Exact versions, lock file, audit, few run-time packages |
| A secret in the repository | `secretlint` on the repository and on `dist/` |
| Tracking through storage | No random or device identifier; item choice derives from counts |
| Data leaving through browser speech | Only voices marked as local |
| An outside page reaching the game | `rel="noopener noreferrer"` |

Shipped packages are limited to React, React DOM, React Router, the generator's client code and Zod.

### Data

Storage holds the save, theme word and fault list. There are no cookies. Dates of play are stored as calendar dates, without times, because review needs only days.

### Failure handling

- An unknown address opens the not-found page with its path unshown.
- A rejected save follows [L2-048](../save-and-resume/README.md) recovery.
- If the audit service cannot be reached, the check fails and says so. It never passes silently.

### Security

This feature is the security design for the whole game. The adult gate is not a security control, and nothing behind it is secret.

### Test design

`NetworkGuard` wraps every browser test with `page.route('**/*')`, aborts any request to another origin and fails the test. `BrowserApiProbe` records permission calls, cookies and new windows. Hostile values come from `BrokenSaves`. No test contacts a real outside site: the spec reads the link and fulfils its address through `page.route`. The recovery path opens a hostile save and then completes a first basket.

### Dependencies

`npm audit` needs the registry and runs in `npm test`. Every other check works offline.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-049`](../../../specs/L2.md#l2-049-contact-no-other-server) | [`L1-015`](../../../specs/L1.md#l1-015-child-privacy-and-safety) | The game must make no request to any other server while playing. |
| [`L2-050`](../../../specs/L2.md#l2-050-collect-no-personal-information) | [`L1-015`](../../../specs/L1.md#l1-015-child-privacy-and-safety) | The game must never ask for, infer or store who the child is. |
| [`L2-051`](../../../specs/L2.md#l2-051-treat-stored-data-and-dependencies-as-untrusted) | [`L1-015`](../../../specs/L1.md#l1-015-child-privacy-and-safety) | Stored values, addresses and packages must not be able to run code or break the game. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-049 AC1 | `e2e/privacy.spec.ts` | Every journey under `NetworkGuard` | It runs from first load to last screen | Every request goes to the game's own origin |
| L2-049 AC2 | `build/security-policy.test.ts` | Each built page | Its policy and inline scripts are read | Every listed source is the own origin or none, and each inline script matches a hash |
| L2-049 AC3 | `build/no-tracking.test.ts` | Source, build and dependency tree | They are searched against a deny list | No ad, analytics, tracking, chat, social or remote font code exists |
| L2-049 AC4 | `e2e/privacy.spec.ts` | Every route and the parent corner | Links are listed and one outside link is used | Outside links exist only after the gate, send no referrer and give the new page no opener |
| L2-050 AC1 | `e2e/privacy.spec.ts`, `content/screen-inventory.test.ts` | Every screen and layer | Inputs are listed | Only play letters and the gate number can be entered |
| L2-050 AC2 | `e2e/privacy.spec.ts` | A completed season | Cookies and storage are read | There are no cookies, every key is in the save schema, and two fresh profiles with equal play hold equal data |
| L2-050 AC3 | `e2e/privacy.spec.ts` | Every journey with a permission probe | It runs | No permission was requested |
| L2-050 AC4 | `e2e/parent-settings.spec.ts` | The game information section | It opens | The note says what is stored, that it stays on the device and how to erase it |
| L2-051 AC1 | `unit/parse-save.test.ts`, `e2e/hostile-input.spec.ts` | Saves and addresses with HTML, script, 1 MB text and `__proto__` | The game reads them | They are rejected or shown as plain text, no dialog or script runs, and a first basket still works |
| L2-051 AC2 | `build/lint-rules.test.ts` | The source and planted bad lines | Lint runs | `eval`, raw HTML and outside scripts are absent, and each planted line fails |
| L2-051 AC3 | `build/dependencies.test.ts` | The lock file and the exception list | The audit runs | No high or critical issue exists in shipped packages without a dated reason |
| L2-051 AC4 | `build/secrets.test.ts` | The repository and `dist/`, and a planted fake key in a temporary folder | The scan runs | The project has none and the planted key is found |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

There is no arrow to another server during play, and the policy enforces it.

![Containers](diagrams/c4-container.png)

### Components

Untrusted values enter at two checked points.

![Components](diagrams/c4-component.png)

### Class structure

Each untrusted value becomes a closed type before game code receives it.

![Class structure](diagrams/class-structure.png)

### Behaviour: open a hostile save

The hostile value never becomes markup, a key or an address.

![Behaviour: open a hostile save](diagrams/sequence-hostile-save.png)
