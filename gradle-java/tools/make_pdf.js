// Prints LEARNING_ORDER.html to LEARNING_ORDER.pdf. Links to projects point to GitHub, so the PDF also works on its own.
// Usage: node tools/make_pdf.js (needs Playwright and Google Chrome)
const { chromium } = require('playwright');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const REPO = 'https://github.com/jk-boot-up/problems/blob/master/gradle-java/';

(async () => {
  const browser = await chromium.launch({ channel: 'chrome' });
  const page = await browser.newPage();
  await page.goto('file://' + path.join(ROOT, 'LEARNING_ORDER.html'));
  await page.click('button[data-theme="light"]');
  await page.evaluate(repo => document.querySelectorAll('a[href]').forEach(a => {
    const h = a.getAttribute('href');
    if (!h.startsWith('#')) a.href = repo + h;
  }), REPO);
  await page.pdf({
    path: path.join(ROOT, 'LEARNING_ORDER.pdf'), format: 'A4', printBackground: true, outline: true, tagged: true,
    margin: { top: '14mm', bottom: '16mm', left: '12mm', right: '12mm' }, displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;text-align:center;font-size:8px;color:#5d6880"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
  });
  await browser.close();
})();
