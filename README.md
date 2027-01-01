# Dino Dunk Academy

A joyful basketball game that will teach numbers and spelling to children aged 6
to 9. The player joins a dino basketball academy in Toronto, trains with friendly
dinosaur teammates and wins games by solving number and spelling plays.

> **Status: planning. There is no game to play yet.** This repository holds the
> project brief, requirements, detailed designs, a link to the design project,
> instructions for coding agents and a local issues viewer. It has no game code or
> build. Anything marked *planned* below
> does not exist yet.

## Contents

- [Purpose](#purpose)
- [What works today](#what-works-today)
- [Planned features](#planned-features)
- [Prerequisites](#prerequisites)
- [Quick start](#quick-start)
- [Local development](#local-development)
- [Testing](#testing)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [Security](#security)
- [License](#license)

## Purpose

The game is designed first for girls who love basketball.

- **A 6-year-old who is only starting to read** should be able to open the game
  alone and be having fun within 10 seconds, with no typing, account or setup.
- **Children aged 7 to 9** should find real challenge, and be able to grow through
  the game for three years.
- **Parents** should be able to see progress and change settings.

Every answer will cause basketball action: a pass, a dribble move, a dunk or a
buzzer beater. A miss will bring a hint and another try, never a failure screen.

The artwork, names and marks will be original. This project is not affiliated with
or endorsed by the Toronto Raptors or the NBA.

## What works today

| Available now | Not built yet |
| --- | --- |
| [Project brief](docs/project-brief.md) | The game itself |
| [Link to the design project](docs/designs.md) | Screen designs |
| [Instructions for coding agents](AGENTS.md) | Game build, tests and launchers |
| [Requirements](docs/specs/L1.md) and [acceptance criteria](docs/specs/L2.md) | |
| [Detailed designs](docs/detailed-designs/README.md) | |
| [User journeys](docs/journeys.md) and [estimates](docs/estimates/README.md) | |
| [Issues](docs/issues/README.md) and their local viewer | |
| [Agent skills](.agents/skills/) | |

## Planned features

| Feature | What it will do |
| --- | --- |
| Tip-off | Go from one giant play button straight to a first shot |
| Number Dunk | Solve a number play to pass, shoot or dunk |
| Spell and Score | Hear a word, then dribble its letters into the hoop in order |
| Big Game | Play a match of about three minutes that mixes both skills |
| Season map | Travel through four leagues on Toronto-inspired courts |
| Locker room | Choose heroes, dino teammates and outfits earned by playing |
| Parent corner | See progress and change settings behind a simple adult gate |

The four leagues will follow the Ontario curriculum for grades 1 to 4:

| League | Age |
| --- | --- |
| Rookie | 6 |
| Starter | 7 |
| All-Star | 8 |
| Champion | 9 |

The game will be built with React 18 and TypeScript as a folder of static files,
with no server. It will work offline after the first load, save progress only in
the browser, and have no accounts, ads, tracking or purchases.

The [project brief](docs/project-brief.md) has the full scope, including what is
left out of this version.

## Prerequisites

| Tool | Needed for |
| --- | --- |
| [Git](https://git-scm.com/downloads) | Getting the repository |
| [Node.js](https://nodejs.org/en/download) | The issues viewer, the checks and the planned build. Use version 24 or later |

## Quick start

Get the repository:

```sh
git clone https://github.com/QuinntyneBrown/dino-dunk-academy.git
cd dino-dunk-academy
```

There is no game to start yet. Browse the project's issues with:

```sh
npm run issues
```

Then open <http://127.0.0.1:4321>. Nothing needs installing first. See
[docs/issues/README.md](docs/issues/README.md) to add an issue or change the port.

## Local development

| Command | What it does |
| --- | --- |
| `npm ci` | Install the locked dependencies |
| `npm test` | Run every required check |
| `npm run issues` | Browse the project's issues in a local viewer |

`npm run build`, which will build the complete game, is **planned** and does not work
yet.

Launchers for Windows and macOS are also planned. Each will open the built game in
the default browser with a double-click.

## Testing

Install the test tools once:

```sh
npm ci
npx playwright install chromium
```

Then run every automated check. Today these cover the issues viewer:

```sh
npm test
```

Before you commit a documentation change, also run both checks below from the
repository root. Each prints nothing when it passes.

Check uncommitted changes for whitespace errors:

```sh
git diff HEAD --check
```

Check that each agent file still points to `AGENTS.md`:

```sh
node -e "for (const f of ['CLAUDE.md','GEMINI.md','.github/copilot-instructions.md','.cursorrules','.windsurfrules']) require('assert').equal(require('fs').readFileSync(f,'utf8').trimEnd(), '@AGENTS.md', f)"
```

Also open every link you added or changed.

Once there is game code, unit tests will cover the learning engine, and
[Playwright](https://playwright.dev/) tests will cover every journey against the
static build. Each test will be written before the code it covers. See the
[test rules](AGENTS.md#mandatory-test-rules).

## Documentation

| Path | Contents |
| --- | --- |
| [docs/project-brief.md](docs/project-brief.md) | What the game is, who it is for and its constraints |
| [docs/specs/L1.md](docs/specs/L1.md) | High-level requirements, assumptions and open questions |
| [docs/specs/L2.md](docs/specs/L2.md) | Detailed requirements with acceptance criteria |
| [docs/detailed-designs/](docs/detailed-designs/README.md) | Architecture, feature designs, build order and requirement coverage |
| [docs/journeys.md](docs/journeys.md) | What each kind of user can do, most valuable first, with estimates and completion |
| [docs/estimates/](docs/estimates/README.md) | Effort and completion for each design, and the roadmap |
| [docs/issues/README.md](docs/issues/README.md) | The issues, how to browse them and how to add one |
| [docs/designs.md](docs/designs.md) | The Magic Patterns design project, which needs the owner's sign-in |
| [docs/research/design-benchmark.md](docs/research/design-benchmark.md) | Similar apps compared, with a scoring rubric and design targets |
| [AGENTS.md](AGENTS.md) | Conventions, test rules and delivery steps |
| [.agents/skills/](.agents/skills/) | Step-by-step guides for coding agents |
| [.claude/skills/](.claude/skills/) | The same guides for Claude Code |

## Contributing

These steps are for people and coding agents with write access. There is no
process for outside contributions yet.

1. Read the [project brief](docs/project-brief.md) and [AGENTS.md](AGENTS.md).
   The brief is the owner's text, so do not edit it.
2. Update your copy with `git pull --ff-only`.
3. For a software change, start from a numbered issue file.
   [docs/issues/README.md](docs/issues/README.md) explains how to add one. Do not use
   GitHub Issues.
4. Make one small, complete change. For software, write the failing acceptance test
   first.
5. Run the [checks](#testing), then commit and push to `main`. Do not open a branch
   or pull request unless the owner asks, and never force-push.

Change shared agent instructions only in `AGENTS.md`. The other agent files are
one-line pointers to it. When you add something marked *planned*, update this file
and `AGENTS.md` in the same commit.

## Security

There is no private channel for reporting vulnerabilities yet. Please do not post
the details of one publicly. Never commit passwords, keys or personal information.

## License

The repository has an [MIT License](LICENSE). It came with the project template,
along with the agent skills from
[Tutti](https://github.com/QuinntyneBrown/tutti/tree/e83b92fd05e8845a076bf3abd3ac275365aa8529).
The `implementing-incrementally` skill has its own
[MIT License](.agents/skills/implementing-incrementally/LICENSE).
