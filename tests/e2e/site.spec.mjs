import { test, expect } from '@playwright/test';

const BASE = process.env.COSMOBORN_URL || 'https://cosmoborn.cosmoborn-tr.workers.dev';
const VIEWPORTS = [
  { name: 'desktop-1440', width: 1440, height: 900 },
  { name: 'laptop-1280', width: 1280, height: 720 },
  { name: 'mobile-390', width: 390, height: 844 },
];
const LANGS = ['tr', 'en', 'ar'];

for (const vp of VIEWPORTS) {
  for (const lang of LANGS) {
    test(`home ${vp.name} [${lang}]`, async ({ browser }) => {
      const ctx = await browser.newContext({
        viewport: { width: vp.width, height: vp.height },
        userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
      });
      const page = await ctx.newPage();
      const consoleErrors = [];
      const failed404 = [];
      const aborted = [];
      page.on('console', (m) => { if (m.type() === 'error') consoleErrors.push(m.text()); });
      page.on('pageerror', (e) => consoleErrors.push(String(e)));
      page.on('response', (r) => { if (r.status() === 404) failed404.push(r.url()); });
      page.on('requestfailed', (req) => {
        if (req.url().startsWith(BASE) && !req.url().includes('turnstile')) {
          aborted.push(`${req.url()} (${req.failure()?.errorText || 'failed'})`);
        }
      });

      await page.goto(BASE + '/', { waitUntil: 'load' });
      await page.waitForFunction(() => Boolean(window.CosmoSiteI18n?.setLang), { timeout: 10000 });
      await page.evaluate((l) => { window.CosmoSiteI18n?.setLang(l); }, lang);
      await page.waitForTimeout(300);

      // Horizontal overflow
      const ov = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      expect(ov, 'horizontal overflow').toBeLessThanOrEqual(0);

      // Language leakage check
      if (lang === 'en' || lang === 'ar') {
        const text = await page.evaluate(() =>
          (document.getElementById('announceBanner')?.innerText || '') + ' ' +
          (document.getElementById('hero')?.innerText || '') + ' ' +
          (document.querySelector('.preview-tabs')?.innerText || '')
        );
        for (const leak of ['GitHub’da Explore', 'GitHub’da استعراض', 'Doğduğun', 'Önizleme', 'İncele']) {
          expect(text, `leak "${leak}" in ${lang}`).not.toContain(leak);
        }
      }

      // RTL check
      const dir = await page.evaluate(() => document.documentElement.dir);
      expect(dir).toBe(lang === 'ar' ? 'rtl' : 'ltr');

      // Fixed/sticky header overlap check against main H1
      const overlap = await page.evaluate(() => {
        const nav = document.querySelector('.site-nav')?.getBoundingClientRect();
        const h1 = document.querySelector('h1')?.getBoundingClientRect();
        if (!nav || !h1) return false;
        return h1.top < nav.bottom - 2 && h1.bottom > nav.top;
      });
      expect(overlap, 'sticky nav overlaps h1').toBe(false);

      // Mobile drawer + 44x44 touch target gate
      if (vp.width <= 390) {
        const small = await page.evaluate(() =>
          [...document.querySelectorAll('#mobileNavToggle,#siteLangSelect,#copyShaBtn,.preview-tab')]
            .filter((el) => {
              const r = el.getBoundingClientRect();
              return r.width > 0 && r.height > 0 && r.height < 43;
            }).map((el) => el.id || el.className)
        );
        expect(small, 'touch targets < 44px').toEqual([]);
        await page.click('#mobileNavToggle');
        await expect(page.locator('#mobileNavDrawer')).toBeVisible();
        await page.keyboard.press('Escape');
        await expect(page.locator('#mobileNavDrawer')).toBeHidden();
      }

      await page.screenshot({ path: `test-results/home-${vp.name}-${lang}.png`, fullPage: false });
      expect(failed404, '404 responses').toEqual([]);
      expect(aborted, 'aborted same-origin requests').toEqual([]);
      expect(consoleErrors.filter((e) => !/turnstile|challenges\.cloudflare|font-size:0;color:transparent/i.test(e)), 'console errors').toEqual([]);
      await ctx.close();
    });

    test(`lab ${vp.name} [${lang}]`, async ({ browser }) => {
      const ctx = await browser.newContext({
        viewport: { width: vp.width, height: vp.height },
        userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
      });
      const page = await ctx.newPage();
      const failed404 = [];
      page.on('response', (r) => { if (r.status() === 404) failed404.push(r.url()); });

      await page.goto(BASE + '/lab', { waitUntil: 'load' });
      await page.waitForFunction(() => document.getElementById('kpiSamples')?.innerText === '108', { timeout: 15000 });
      await page.selectOption('#labLangSelect', lang);
      await page.waitForTimeout(300);

      const sampleTxt = await page.locator('#kpiSamples').innerText();
      expect(sampleTxt).toBe('108');
      const ovInfo = await page.evaluate(() => {
        const ov = document.documentElement.scrollWidth - window.innerWidth;
        if (ov <= 0) return { ov, culprits: [] };
        const culprits = [...document.querySelectorAll('*')]
          .map((el) => ({ tag: el.tagName, cls: el.className, r: el.getBoundingClientRect().right }))
          .filter((x) => x.r > window.innerWidth + 0.5)
          .slice(0, 5);
        return { ov, culprits };
      });
      // Allow up to 2px subpixel rounding difference on Linux font metrics, fail above 2px
      expect(ovInfo.ov, `/lab horizontal overflow: ${JSON.stringify(ovInfo.culprits)}`).toBeLessThanOrEqual(2);
      expect(failed404).toEqual([]);

      await page.screenshot({ path: `test-results/lab-${vp.name}-${lang}.png`, fullPage: false });
      await ctx.close();
    });
  }
}
