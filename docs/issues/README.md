# Issues

Work is tracked as numbered Markdown files in this folder. Do not use GitHub
Issues.

## Browse them

With [Node.js](https://nodejs.org/en/download) 24 or later, run this from the
repository root:

```sh
npm run issues
```

Then open <http://127.0.0.1:4321>. There is nothing to install first. The page
updates when a file changes, and Ctrl+C stops it.

- **Port in use:** choose another with `PORT=5000 npm run issues`, or in
  PowerShell `$env:PORT=5000; npm run issues`.
- **No server:** open `tools/issues-viewer/index.html` in a browser and choose the
  repository folder.

## Index

Add a row for every new issue. The viewer shows the current status of each one.

| Issue | Type |
| --- | --- |
| [001 — Issues viewer](001-issues-viewer.md) | Slice |

## Add an issue

1. Copy [TEMPLATE.md](TEMPLATE.md) to `NNN-short-slug.md`, using the next number
   from `001`. Never reuse a number.
2. Write the title as `# NNN — Title`.
3. Fill in the status line. The viewer reads the first line that holds
   `**Status:**`, with fields separated by ` · `:

   ```markdown
   **Status:** Open · **Type:** Slice · **Journey:** J01 · **Effort:** 2 days · **Depends on:** 001, 002
   ```

   | Field | Values | In the viewer |
   | --- | --- | --- |
   | `Status` | `Open`, `In progress` or `Completed` | Status label, filter and completion. In progress counts as open |
   | `Type` | `Slice` or `Epic` | Epics are labelled, can be hidden and do not count towards completion |
   | `Journey` | A code such as `J01`, or `n/a` | Label |
   | `Effort` | A number of days, at most 3 for a slice | Effort totals |
   | `Depends on` | Issue numbers, or `none` | Listed at the top of the issue with each status. An open issue is labelled **Blocked** until all of them are completed |

4. Write steps as `- [ ]` and tick them as `- [x]`. The viewer counts them.
5. In an epic, list its issues as a checklist of links instead of the definition of
   done. Tick each one when it is completed.

Link to other files in `docs/` with relative paths. The viewer opens those Markdown
files in place. It does not open files outside `docs/`.
