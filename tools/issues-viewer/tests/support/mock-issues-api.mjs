import { readFile } from 'node:fs/promises';

const PAGE_FILE = new URL('../../index.html', import.meta.url);
const json = (body, status = 200) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });

/** One record as GET /api/issues returns it. handler.test.mjs checks the real shape. */
export function issueRecord({ number, title, status = 'open', type = 'Slice', effort = 1, dependsOn, checked = 0, unchecked = 0, body = '' }) {
  const word = status === 'completed' ? 'Completed' : 'Open';
  const metaLine = `**Status:** ${word} · **Type:** ${type} · **Journey:** J01 · **Effort:** ${effort} days` +
    (dependsOn === undefined ? '' : ` · **Depends on:** ${dependsOn}`);
  const boxes = [...Array(checked).fill('- [x] Finished step'), ...Array(unchecked).fill('- [ ] Waiting step')].join('\n');
  return {
    filename: `${number}-${title.toLowerCase().replace(/\W+/g, '-')}.md`,
    number, title, status,
    isTracking: type === 'Epic',
    isReadme: false,
    effortDays: effort,
    journey: 'J01',
    checkedCount: checked,
    uncheckedCount: unchecked,
    totalChecks: checked + unchecked,
    metaLine,
    content: `# ${number} — ${title}\n\n${metaLine}\n\n${body}\n\n${boxes}\n`,
  };
}

/** Serves the viewer page and mocks its whole API. No server runs. */
export class MockIssuesApi {
  issues = [];
  docs = {};
  failing = false;
  unexpectedRequests = [];
  #change = Promise.withResolvers();

  async install(page) {
    await page.route('**/*', (route) => {
      this.unexpectedRequests.push(route.request().url());
      return route.abort();
    });
    await page.route('http://issues.test/', async (route) => {
      const body = await readFile(PAGE_FILE, 'utf8').catch(() => null);
      return route.fulfill(body === null ? { status: 404, body: 'Not Found' } : { contentType: 'text/html', body });
    });
    await page.route('**/api/issues', (route) =>
      route.fulfill(this.failing ? json({ error: 'Internal Server Error' }, 500) : json({ issuesDir: 'docs/issues', deployedAt: null, issues: this.issues })));
    await page.route('**/api/doc?*', (route) => {
      const path = new URL(route.request().url()).searchParams.get('path');
      const content = this.docs[path];
      return route.fulfill(content === undefined ? json({ error: 'Bad Request' }, 400) : json({ path, content }));
    });
    // The first connection waits for announceChange(); 204 then tells EventSource to stop.
    let connections = 0;
    await page.route('**/api/events', async (route) => {
      if (connections++) return route.fulfill({ status: 204 });
      await this.#change.promise;
      return route.fulfill({ contentType: 'text/event-stream', body: 'event: change\ndata: 1\n\n' });
    });
  }

  announceChange() {
    this.#change.resolve();
  }
}
