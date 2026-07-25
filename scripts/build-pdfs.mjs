// Renders every worksheet in content/pdfs/src/**/*.html to a matching PDF
// under content/pdfs/dist/, using the system Chrome in headless mode.
// ponytail: shells out to Chrome directly instead of adding puppeteer —
// one binary already on the machine, no new dependency for 150-odd files.
import { execFileSync } from 'node:child_process'
import { readdirSync, statSync, mkdirSync, mkdtempSync, rmSync, existsSync } from 'node:fs'
import { join, relative, dirname, extname } from 'node:path'
import { tmpdir } from 'node:os'
import { fileURLToPath, pathToFileURL } from 'node:url'

const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const SRC = fileURLToPath(new URL('../content/pdfs/src', import.meta.url))
const DIST = fileURLToPath(new URL('../content/pdfs/dist', import.meta.url))
// ponytail: a fresh profile per run avoids Chrome serving a stale disk-cached
// copy of a just-edited file:// source (bit us once with two runs sharing
// the default profile) — cheap enough for ~150 files, no need to scope it
// per-file.
const PROFILE_DIR = mkdtempSync(join(tmpdir(), 'amoringles-pdf-build-'))

function walk(dir) {
  return readdirSync(dir).flatMap((name) => {
    const full = join(dir, name)
    return statSync(full).isDirectory() ? walk(full) : [full]
  })
}

const filter = process.argv[2] // optional subfolder, e.g. "b2"
const htmlFiles = walk(SRC)
  .filter((f) => extname(f) === '.html')
  .filter((f) => !filter || relative(SRC, f).startsWith(`${filter}/`))

for (const file of htmlFiles) {
  const rel = relative(SRC, file)
  const outPath = join(DIST, rel.replace(/\.html$/, '.pdf'))
  mkdirSync(dirname(outPath), { recursive: true })
  try {
    // ponytail: newer Chrome versions (150.x) linger after writing the PDF
    // instead of exiting, so execFileSync would hang forever waiting for
    // process exit. The file is written within a couple seconds, so a
    // timeout + SIGTERM (which does kill the lingering process, verified
    // manually) plus an existsSync check stands in for a clean exit.
    execFileSync(CHROME, [
      '--headless=new',
      '--disable-gpu',
      '--disk-cache-dir=/dev/null',
      `--user-data-dir=${PROFILE_DIR}`,
      '--no-pdf-header-footer',
      `--print-to-pdf=${outPath}`,
      '--no-margins',
      pathToFileURL(file).href,
    ], { timeout: 20000 })
  } catch (err) {
    if (!existsSync(outPath)) throw err
  }
  console.log(`${rel} -> ${relative(process.cwd(), outPath)}`)
}

rmSync(PROFILE_DIR, { recursive: true, force: true })
console.log(`\nRendered ${htmlFiles.length} worksheet(s).`)
