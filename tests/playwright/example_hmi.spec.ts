import { test, expect } from '@playwright/test';

test('example hmi placeholder smoke test', async ({ page }) => {
  await page.goto('/');
  await expect(page).toHaveTitle(/.*/);
});
