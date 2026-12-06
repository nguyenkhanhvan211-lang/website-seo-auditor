#!/usr/bin/env node
/**
 * Capture a clean Desktop (1280x760) or Mobile (390x844) screenshot of a live URL
 * using local Google Chrome via puppeteer bundled inside unlighthouse_runner.
 *
 * Usage:
 *   node capture_screenshot.mjs --url "https://example.com" --out "/path/to/shot.jpg" [--mobile]
 */

import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const require = createRequire(
  path.join(__dirname, 'unlighthouse_runner', 'package.json')
);

const CHROME_CANDIDATES = [
  process.env.CHROME_PATH,
  process.env.PUPPETEER_EXECUTABLE_PATH,
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/Applications/Chromium.app/Contents/MacOS/Chromium',
  '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser',
].filter(Boolean);

function findChrome() {
  for (const p of CHROME_CANDIDATES) {
    if (fs.existsSync(p)) return p;
  }
  return null;
}

function parseArgs(argv) {
  const args = { url: '', out: '', mobile: false, waitMs: 2200, timeoutMs: 30000 };
  for (let i = 2; i < argv.length; i++) {
    const k = argv[i];
    if (k === '--url' && argv[i + 1]) args.url = argv[++i];
    else if (k === '--out' && argv[i + 1]) args.out = argv[++i];
    else if (k === '--mobile') args.mobile = true;
    else if (k === '--wait' && argv[i + 1]) args.waitMs = Number(argv[++i]) || 2200;
    else if (k === '--timeout' && argv[i + 1]) args.timeoutMs = Number(argv[++i]) || 30000;
  }
  return args;
}

async function main() {
  const args = parseArgs(process.argv);
  if (!args.url || !args.out) {
    console.error('Usage: node capture_screenshot.mjs --url <URL> --out <output.jpg> [--mobile]');
    process.exit(1);
  }

  let puppeteer;
  try {
    puppeteer = require('puppeteer');
  } catch (e) {
    console.error('ERROR: puppeteer not found. Run scripts/setup_unlighthouse.sh first.');
    process.exit(1);
  }

  const chromePath = findChrome();
  if (!chromePath) {
    console.error('ERROR: Local Google Chrome not found. Set CHROME_PATH env variable.');
    process.exit(1);
  }

  fs.mkdirSync(path.dirname(path.resolve(args.out)), { recursive: true });

  const width = args.mobile ? 390 : 1280;
  const height = args.mobile ? 844 : 760;

  const browser = await puppeteer.launch({
    executablePath: chromePath,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox', `--window-size=${width},${height}`],
  });

  try {
    const page = await browser.newPage();
    await page.setViewport({ width, height, deviceScaleFactor: 1, isMobile: args.mobile });
    await page.setUserAgent(
      args.mobile
        ? 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
        : 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'
    );

    const url = /^https?:\/\//i.test(args.url) ? args.url : `https://${args.url}`;
    await page.goto(url, { waitUntil: 'networkidle2', timeout: args.timeoutMs }).catch(() => {});
    await new Promise((r) => setTimeout(r, args.waitMs));

    const ext = path.extname(args.out).toLowerCase();
    const isPng = ext === '.png';
    await page.screenshot({
      path: args.out,
      type: isPng ? 'png' : 'jpeg',
      ...(isPng ? {} : { quality: 82 }),
    });

    const title = await page.title().catch(() => '');
    const finalUrl = page.url();
    console.log(JSON.stringify({
      ok: true,
      url: finalUrl,
      title,
      device: args.mobile ? 'mobile' : 'desktop',
      output: path.resolve(args.out),
    }));
  } finally {
    await browser.close();
  }
}

main().catch((err) => {
  console.error(JSON.stringify({ ok: false, error: err.message }));
  process.exit(1);
});
