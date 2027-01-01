// Acceptance tests for docs/issues/001-issues-viewer.md. ACn names its criteria.
import { mkdir, writeFile } from 'node:fs/promises';
import { test, expect } from './support/fixtures.mjs';
import { issueRecord } from './support/mock-issues-api.mjs';

const backlog = () => [
  issueRecord({ number: '001', title: 'Tip-off epic', type: 'Epic', effort: 3, checked: 1, unchecked: 1 }),
  issueRecord({ number: '002', title: 'Play button', status: 'completed', effort: 1, checked: 2 }),
  issueRecord({
    number: '003', title: 'First shot', effort: 2, checked: 1, unchecked: 3,
    body: '## Goal\n\nScore the **first** basket.\n\n- [Shot rules](../specs/L2.md#l2-001)\n- [Lost page](../specs/gone.md)',
  }),
];

test('AC1: an empty folder explains that there are no issues', async ({ api, viewer }) => {
  api.issues = [];
  await viewer.goto();
  await expect(viewer.list).toContainText('No issues yet.');
  await expect(viewer.document).toContainText('No issues found in docs/issues/.');
  await expect(viewer.stats).toContainText('0 / 0 (0%)');
});

test('AC2: the list shows each epic and issue with its status and checklist', async ({ api, viewer }) => {
  api.issues = backlog();
  await viewer.goto();
  await expect(viewer.rows).toHaveCount(3);
  await expect(viewer.row('Tip-off epic').root).toContainText('Epic');
  await expect(viewer.row('Tip-off epic').root).toContainText('1/2');
  await expect(viewer.row('Play button').status).toHaveText('Completed');
  await expect(viewer.row('First shot').status).toHaveText('Open');
  await expect(viewer.row('First shot').root).toContainText('1/4');
});

test('AC3: completion counts slices, effort and checklist items but not epics', async ({ api, viewer }) => {
  api.issues = backlog();
  await viewer.goto();
  await expect(viewer.progress).toHaveAttribute('aria-valuenow', '50');
  await expect(viewer.stats).toContainText('1 / 2 (50%)');
  await expect(viewer.stats).toContainText('1 / 3 days');
  await expect(viewer.stats).toContainText('3 / 6');
});

test('AC4: opening an issue shows its detail, and its address opens it again', async ({ api, viewer, page }) => {
  api.issues = backlog();
  await viewer.goto();
  await viewer.row('First shot').open();
  await expect(viewer.heading('First shot')).toBeVisible();
  await expect(viewer.document).toContainText('Score the first basket.');
  await expect(viewer.documentPath).toHaveText('docs/issues/003-first-shot.md');
  await expect(viewer.row('First shot').root).toHaveAttribute('aria-current', 'true');
  await page.reload();
  await expect(viewer.heading('First shot')).toBeVisible();
});

test('AC4: a linked document opens in place and leads back to the issue', async ({ api, viewer }) => {
  api.issues = backlog();
  api.docs['docs/specs/L2.md'] = '# Detailed requirements\n\n## L2-001\n\nA tap scores.';
  await viewer.goto('#/issue/003-first-shot.md');
  await viewer.openLink('Shot rules');
  await expect(viewer.heading('Detailed requirements')).toBeVisible();
  await viewer.backButton.click();
  await expect(viewer.heading('First shot')).toBeVisible();
});

test('AC4: a missing linked document is reported, and the issue can be reopened', async ({ api, viewer }) => {
  api.issues = backlog();
  await viewer.goto('#/issue/003-first-shot.md');
  await viewer.openLink('Lost page');
  await expect(viewer.document).toContainText('Could not open docs/specs/gone.md');
  await viewer.backButton.click();
  await expect(viewer.heading('First shot')).toBeVisible();
});

test('AC5: filters and search narrow the list', async ({ api, viewer }) => {
  api.issues = backlog();
  await viewer.goto();
  await viewer.filterBy('Completed');
  await expect(viewer.rows).toHaveText([/Play button/]);
  await viewer.filterBy('Open');
  await viewer.hideEpics();
  await expect(viewer.rows).toHaveText([/First shot/]);
  await viewer.search('nothing like this');
  await expect(viewer.list).toContainText('No issues match the filters.');
  await viewer.search('');
  await expect(viewer.rows).toHaveText([/First shot/]);
});

test('AC6: a change on disk updates the open page', async ({ api, viewer }) => {
  api.issues = backlog();
  await viewer.goto();
  await expect(viewer.row('First shot').status).toHaveText('Open');
  api.issues = backlog().map((x) => (x.number === '003' ? { ...x, status: 'completed' } : x));
  api.announceChange();
  await expect(viewer.row('First shot').status).toHaveText('Completed');
  await expect(viewer.stats).toContainText('2 / 2 (100%)');
});

test('AC7: when the server is not running, the repository folder can be read instead', async ({ api, viewer }, testInfo) => {
  api.failing = true;
  const issues = testInfo.outputPath('repo', 'docs', 'issues');
  await mkdir(issues, { recursive: true });
  await writeFile(`${issues}/TEMPLATE.md`, '# NNN — Title\n');
  await writeFile(`${issues}/001-from-disk.md`, '# 001 — From disk\n\n**Status:** Completed · **Type:** Slice · **Effort:** 1 day\n\n- [x] Done\n');
  await viewer.goto();
  await expect(viewer.document).toContainText('local folder mode');
  await viewer.folderInput.focus();
  await expect(viewer.folderInput).toBeFocused();
  await viewer.chooseFolder(testInfo.outputPath('repo'));
  await expect(viewer.rows).toHaveText([/From disk.*Completed/]);
  await expect(viewer.heading('From disk')).toBeVisible();
});

test('AC7: reloading after the server recovers shows the issues', async ({ api, viewer, page }) => {
  api.failing = true;
  api.issues = backlog();
  await viewer.goto();
  await expect(viewer.document).toContainText('local folder mode');
  api.failing = false;
  await page.reload();
  await expect(viewer.rows).toHaveCount(3);
});

test('AC8: the page carries this project\'s name and remembers the chosen theme', async ({ api, viewer, page }) => {
  api.issues = backlog();
  await page.emulateMedia({ colorScheme: 'light' });
  await viewer.goto();
  await expect(page).toHaveTitle(/Dino Dunk Academy/);
  await expect(viewer.brand).toContainText('Dino Dunk Academy');
  await expect(viewer.canvas).toHaveCSS('background-color', 'rgb(246, 245, 248)');
  await viewer.switchTheme('dark');
  await expect(viewer.canvas).toHaveCSS('background-color', 'rgb(17, 16, 20)');
  await page.reload();
  await expect(viewer.canvas).toHaveCSS('background-color', 'rgb(17, 16, 20)');
});

const dependent = () => [
  ...backlog(),
  issueRecord({ number: '004', title: 'Alley-oop', dependsOn: '002, 003' }),
  issueRecord({ number: '005', title: 'Crowd cheer', dependsOn: '002' }),
  issueRecord({ number: '006', title: 'Season map', dependsOn: 'none' }),
  issueRecord({ number: '007', title: 'Trophies', dependsOn: '099' }),
  issueRecord({ number: '008', title: 'Dunk', status: 'completed', dependsOn: '003' }),
];

test('AC10: an issue lists what it depends on with each status, and opens it', async ({ api, viewer }) => {
  api.issues = dependent();
  await viewer.goto('#/issue/004-alley-oop.md');
  await expect(viewer.dependencyItems).toHaveText([/#002.*Play button.*Completed/, /#003.*First shot.*Open/]);
  await viewer.openDependency('First shot');
  await expect(viewer.heading('First shot')).toBeVisible();
  await expect(viewer.row('First shot').root).toHaveAttribute('aria-current', 'true');
  await expect(viewer.dependencies).toBeHidden();
});

test('AC10: only an unfinished issue with unfinished dependencies is blocked', async ({ api, viewer }) => {
  api.issues = dependent();
  await viewer.goto();
  await expect(viewer.row('Alley-oop').blocked).toBeVisible();
  await expect(viewer.row('Trophies').blocked).toBeVisible();
  for (const name of ['First shot', 'Crowd cheer', 'Season map', 'Dunk']) {
    await expect(viewer.row(name).blocked).toBeHidden();
  }
});

test('AC10: a dependency that does not exist is reported', async ({ api, viewer }) => {
  api.issues = dependent();
  await viewer.goto('#/issue/007-trophies.md');
  await expect(viewer.dependencyItems).toHaveText([/#099.*Not found/]);
});

test('AC10: an issue stops being blocked when its last dependency is completed', async ({ api, viewer }) => {
  api.issues = dependent();
  await viewer.goto('#/issue/004-alley-oop.md');
  await expect(viewer.row('Alley-oop').blocked).toBeVisible();
  api.issues = dependent().map((x) => (x.number === '003' ? { ...x, status: 'completed' } : x));
  api.announceChange();
  await expect(viewer.row('Alley-oop').blocked).toBeHidden();
  await expect(viewer.dependencyItems).toHaveText([/Completed/, /#003.*Completed/]);
});
