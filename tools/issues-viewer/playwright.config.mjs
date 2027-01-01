import { defineConfig, devices } from '@playwright/test';

// The specs mock every request with page.route, so there is no webServer.
export default defineConfig({
  testDir: './tests',
  testMatch: '**/*.spec.mjs',
  outputDir: '../../test-results/issues-viewer',
  forbidOnly: true,
  fullyParallel: true,
  reporter: 'list',
  use: { baseURL: 'http://issues.test', actionTimeout: 5_000, trace: 'retain-on-failure' },
  projects: [
    { name: 'desktop', use: { ...devices['Desktop Chrome'] } },
    { name: 'phone', use: { ...devices['Pixel 7'] } },
  ],
});
