import { test as base, expect } from '@playwright/test';
import { IssuesViewerPage } from '../pages/issues-viewer-page.mjs';
import { MockIssuesApi } from './mock-issues-api.mjs';

export { expect };

export const test = base.extend({
  // Every spec also checks that the viewer asks for nothing outside its own API.
  api: async ({ page }, use) => {
    const api = new MockIssuesApi();
    await api.install(page);
    await use(api);
    expect(api.unexpectedRequests).toEqual([]);
  },
  viewer: async ({ page, api }, use) => {
    await use(new IssuesViewerPage(page));
  },
});
