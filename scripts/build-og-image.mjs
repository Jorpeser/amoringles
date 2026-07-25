// Renders a single 1200×630 OG/Twitter-card image from an HTML template using
// the system Chrome in headless mode — same approach as build-pdfs.mjs.
// ponytail: shells out to Chrome instead of a canvas/sharp dependency, one
// image, no need for an image-generation library.
import { execFileSync } from 'node:child_process'
import { mkdtempSync, rmSync, existsSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { tmpdir } from 'node:os'
import { fileURLToPath, pathToFileURL } from 'node:url'

const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const OUT = fileURLToPath(new URL('../app/public/og-image.png', import.meta.url))
const PROFILE_DIR = mkdtempSync(join(tmpdir(), 'amoringles-og-build-'))

const html = `<!doctype html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body { width: 1200px; height: 630px; }
  body {
    background: oklch(97% 0.008 75);
    color: oklch(20% 0.014 55);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    font-family: -apple-system, sans-serif;
  }
  .rule {
    width: 220px;
    height: 3px;
    background: oklch(47% 0.155 40);
    margin-bottom: 40px;
  }
  h1 {
    font-family: Georgia, serif;
    font-weight: 700;
    font-size: 88px;
    letter-spacing: -0.02em;
  }
  p {
    margin-top: 20px;
    font-size: 30px;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: oklch(48% 0.014 60);
  }
</style>
</head>
<body>
  <div class="rule"></div>
  <h1>Amor en Inglés</h1>
  <p>Curso de inglés · A1 — B2</p>
</body>
</html>`

const tmpHtml = join(PROFILE_DIR, 'og.html')
writeFileSync(tmpHtml, html)

try {
  execFileSync(CHROME, [
    '--headless=new',
    '--disable-gpu',
    '--disk-cache-dir=/dev/null',
    `--user-data-dir=${PROFILE_DIR}`,
    '--window-size=1200,630',
    '--hide-scrollbars',
    '--force-device-scale-factor=1',
    `--screenshot=${OUT}`,
    pathToFileURL(tmpHtml).href,
  ], { timeout: 20000 })
} catch (err) {
  if (!existsSync(OUT)) throw err
}

rmSync(PROFILE_DIR, { recursive: true, force: true })
console.log(`OG image -> ${OUT}`)
