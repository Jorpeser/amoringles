// Emits one .sql file per authored lesson of a level, each containing a single
// `update lessons set content_md = ...` statement (the pooler rejects
// multi-statement files, and statements span many lines of Markdown so they
// can't be split line-by-line in shell). Pairing of content/lessons/<level>/mN/*.md
// (sorted) with lesson ids matches link-lesson-pdfs.mjs. Markdown goes in a
// dollar-quoted string so nothing needs escaping. The repo is the source of
// truth: reruns are idempotent full overwrites.
//
// Run:   node scripts/sync-lesson-content.mjs A1 /tmp/sync-a1
// Apply: for f in /tmp/sync-a1/*.sql; do npx supabase db query --db-url "$DB_URL" -f "$f"; done
import { readdirSync, readFileSync, existsSync, mkdirSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { curriculum } from '../content/curriculum.mjs'

const levelCode = process.argv[2]
const outDir = process.argv[3]
if (!levelCode || !outDir) {
  console.error('Usage: node scripts/sync-lesson-content.mjs <LEVEL-CODE> <out-dir>')
  process.exit(1)
}

const levelIndex = curriculum.findIndex((l) => l.code === levelCode)
if (levelIndex === -1) {
  console.error(`Unknown level code: ${levelCode}`)
  process.exit(1)
}
const level = curriculum[levelIndex]

let lessonId = curriculum
  .slice(0, levelIndex)
  .reduce((sum, lvl) => sum + lvl.modules.reduce((s, m) => s + m.lessons.length, 0), 0)

mkdirSync(outDir, { recursive: true })
const slug = levelCode.toLowerCase()
let written = 0

level.modules.forEach((mod, mi) => {
  const dir = fileURLToPath(new URL(`../content/lessons/${slug}/m${mi + 1}/`, import.meta.url))
  // ponytail: partial sync on purpose — while authoring level-by-level (and
  // during the pilot), modules without .md files yet are simply skipped.
  const files = existsSync(dir) ? readdirSync(dir).filter((f) => f.endsWith('.md')).sort() : []
  mod.lessons.forEach((_, li) => {
    lessonId += 1
    const file = files[li]
    if (!file) return
    const md = readFileSync(join(dir, file), 'utf8')
    if (md.includes('$md$')) throw new Error(`${file} contains the dollar-quote tag $md$`)
    const sql = `update lessons set content_md = $md$${md}$md$ where id = ${lessonId};\n`
    writeFileSync(join(outDir, `${String(lessonId).padStart(3, '0')}.sql`), sql)
    written += 1
  })
})

console.log(`Wrote ${written} update file(s) to ${outDir}`)
