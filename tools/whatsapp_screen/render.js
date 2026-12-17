// Renders each chat state of chat.html to a 1080x2340 PNG.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const dir = __dirname;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 2340 }, deviceScaleFactor: 1 });
  for (const s of ['typing', 'sent1', 'sent2', 'reply']) {
    await page.goto('file://' + path.join(dir, 'chat.html') + '?s=' + s);
    await page.waitForTimeout(300);
    await page.screenshot({ path: path.join(dir, `screen_${s}.png`) });
  }
  await browser.close();
})();
