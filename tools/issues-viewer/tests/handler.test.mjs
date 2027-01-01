// Checks the API behind docs/issues/001-issues-viewer.md. File access is mocked.
import assert from 'node:assert/strict';
import { promises as fs } from 'node:fs';
import path from 'node:path';
import { afterEach, mock, test } from 'node:test';
import { createIssuesViewerHandler } from '../issues-viewer-handler.mjs';

const ROOT = path.resolve('/mock-repo');

/** Mock the file calls the handler makes. `files` maps repository paths to text. */
function mockFiles(files) {
  const byPath = new Map(Object.entries(files).map(([name, text]) => [path.join(ROOT, name), text]));
  const missing = () => Object.assign(new Error('missing'), { code: 'ENOENT' });
  mock.method(fs, 'readdir', async (dir) => {
    const names = [...byPath.keys()].filter((file) => path.dirname(file) === dir);
    if (!names.length) throw missing();
    return names.map((file) => ({ name: path.basename(file), isFile: () => true }));
  });
  mock.method(fs, 'readFile', async (file) => {
    if (!byPath.has(file)) throw missing();
    return byPath.get(file);
  });
  mock.method(fs, 'realpath', async (file) => file);
  mock.method(fs, 'stat', async (file) => ({ isFile: () => byPath.has(file) }));
}

async function request(url, method = 'GET') {
  const res = {
    writeHead(status) { this.status = status; },
    end(body) { this.body = String(body ?? ''); },
  };
  await createIssuesViewerHandler(ROOT)({ method, url }, res);
  return { status: res.status, body: JSON.parse(res.body) };
}

afterEach(() => mock.restoreAll());

test('AC1: a missing docs/issues folder gives an empty list', async () => {
  mockFiles({});
  const { status, body } = await request('/api/issues');
  assert.equal(status, 200);
  assert.deepEqual(body.issues, []);
});

test('AC2: issues are listed in number order with their metadata, without the template', async () => {
  mockFiles({
    'docs/issues/TEMPLATE.md': '# NNN — Title',
    'docs/issues/010-later.md': '# 010 — Later\n\n**Status:** Open · **Type:** Slice · **Journey:** n/a · **Effort:** 0.5 days',
    'docs/issues/002-tip-off.md': '# 002 — Tip-off\r\n\r\n**Status:** Completed · **Type:** Epic · **Journey:** J01 · **Effort:** 3 days\r\n\r\n- [x] One\r\n- [ ] Two\r\n',
    'docs/issues/README.md': '# Issues',
  });
  const { body } = await request('/api/issues');
  assert.deepEqual(body.issues.map((x) => x.filename), ['README.md', '002-tip-off.md', '010-later.md']);
  const { content, ...epic } = body.issues[1];
  assert.match(content, /Tip-off/);
  assert.deepEqual(epic, {
    filename: '002-tip-off.md', number: '002', title: 'Tip-off', status: 'completed',
    isTracking: true, isReadme: false, effortDays: 3, journey: 'J01',
    checkedCount: 1, uncheckedCount: 1, totalChecks: 2,
    metaLine: '**Status:** Completed · **Type:** Epic · **Journey:** J01 · **Effort:** 3 days',
  });
  assert.equal(body.issues[2].effortDays, 0.5);
  assert.equal(body.issues[2].journey, null);
});

test('AC4: a document inside docs/ is returned', async () => {
  mockFiles({ 'docs/specs/L2.md': '# L2' });
  for (const link of ['docs/specs/L2.md', '../specs/L2.md']) {
    assert.deepEqual(await request(`/api/doc?path=${link}`), { status: 200, body: { path: 'docs/specs/L2.md', content: '# L2' } });
  }
});

test('AC9: files outside docs/, other file types and writes are refused', async () => {
  mockFiles({ 'AGENTS.md': 'private', 'docs/secret.txt': 'private' });
  for (const link of ['../../AGENTS.md', 'docs/../AGENTS.md', 'docs/secret.txt', 'C:/AGENTS.md', '/AGENTS.md']) {
    assert.equal((await request(`/api/doc?path=${encodeURIComponent(link)}`)).status, 400, link);
  }
  assert.equal((await request('/api/issues', 'POST')).status, 405);
});
