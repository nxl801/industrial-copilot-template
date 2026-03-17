import { test, expect } from '@playwright/test';

test('engineering settings require login', async ({ page }) => {
  const baseUrl = process.env.HMI_BASE_URL ?? 'http://127.0.0.1:8080';

  await page.goto(baseUrl);

  // TODO: replace with actual stable selectors from your HMI implementation
  // await page.getByRole('button', { name: '工程设置' }).click();

  await page.screenshot({ path: 'artifacts/hmi_auth_before.png', fullPage: true });

  // Placeholder assertion; replace with real login dialog assertion
  await expect(page).toHaveTitle(/.*/);

  await page.screenshot({ path: 'artifacts/hmi_auth_after.png', fullPage: true });
});
