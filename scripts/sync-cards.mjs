// Emits SQL that syncs content/cards/<level>/mN/<lesson-file>.json into `cards`.
// A card file pairs with its lesson by sharing the lesson .md basename; lesson
// ids are resolved exactly as in sync-lesson-content.mjs (curriculum order +
// sorted .md files per module). One statement per file: the pooler rejects
// multi-statement files. Per lesson with cards: one upsert file and one delete
// file (cards of that lesson whose id is no longer in the JSON). The repo is the
// source of truth; reruns are idempotent.
//
// Run:   node scripts/sync-cards.mjs A1 /tmp/cards-a1
// Apply: for f in /tmp/cards-a1/*.sql; do npx supabase db query --db-url "$DB_URL" -f "$f"; done
import { readdirSync, readFileSync, existsSync, mkdirSync, writeFileSync } from 'node:fs'
import { join, basename } from 'node:path'
import { fileURLToPath } from 'node:url'
import { curriculum } from '../content/curriculum.mjs'

const CATEGORIES = new Set(['vocabulary', 'verbs', 'grammar'])
const root = fileURLToPath(new URL('../content/', import.meta.url))

const levelCode = process.argv[2]
const outDir = process.argv[3]
if (!levelCode || !outDir) {
  console.error('Usage: node scripts/sync-cards.mjs <LEVEL-CODE> <out-dir>')
  process.exit(1)
}
const levelIndex = curriculum.findIndex((l) => l.code === levelCode)
if (levelIndex === -1) {
  console.error(`Unknown level code: ${levelCode}`)
  process.exit(1)
}

/** Validates one card file; returns its cards. Throws naming file and card. */
function readCards(file) {
  const cards = JSON.parse(readFileSync(file, 'utf8'))
  if (!Array.isArray(cards)) throw new Error(`${file}: expected an array`)
  for (const c of cards) {
    const where = `${file} (${c.id ?? 'no id'})`
    if (typeof c.id !== 'string' || !/^[a-z0-9-]+$/.test(c.id)) throw new Error(`${where}: bad id`)
    if (!CATEGORIES.has(c.category)) throw new Error(`${where}: bad category "${c.category}"`)
    for (const k of ['front', 'back']) if (typeof c[k] !== 'string' || !c[k].trim()) throw new Error(`${where}: missing ${k}`)
    if (!c.example?.en?.trim() || !c.example?.es?.trim()) throw new Error(`${where}: example needs en and es`)
    if (c.hint != null && typeof c.hint !== 'string') throw new Error(`${where}: hint must be a string`)
  }
  return cards
}

// Uniqueness is global: check every card file of every level, not just this one.
// Same for fronts: one concept, one card in the whole course (case/punctuation-insensitive).
const seen = new Map()
const seenFront = new Map()
const norm = (s) => s.toLowerCase().replace(/[^\p{L}\p{N}_ ]+/gu, '').replace(/\s+/g, ' ').trim()
function walk(dir) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const p = join(dir, entry.name)
    if (entry.isDirectory()) walk(p)
    else if (entry.name.endsWith('.json'))
      for (const c of readCards(p)) {
        if (seen.has(c.id)) throw new Error(`Duplicate card id "${c.id}" in ${seen.get(c.id)} and ${p}`)
        const f = norm(c.front)
        if (seenFront.has(f)) throw new Error(`Duplicate card front "${c.front}" (${seenFront.get(f)} and ${c.id})`)
        seen.set(c.id, p)
        seenFront.set(f, c.id)
      }
  }
}
if (existsSync(join(root, 'cards'))) walk(join(root, 'cards'))

// Dollar-quote every text value; the tag must not appear inside it.
const q = (s) => {
  if (s == null) return 'null'
  if (s.includes('$c$')) throw new Error(`Text contains the dollar-quote tag $c$: ${s}`)
  return `$c$${s}$c$`
}

let lessonId = curriculum
  .slice(0, levelIndex)
  .reduce((sum, lvl) => sum + lvl.modules.reduce((s, m) => s + m.lessons.length, 0), 0)

mkdirSync(outDir, { recursive: true })
const slug = levelCode.toLowerCase()
let files = 0
let total = 0

curriculum[levelIndex].modules.forEach((mod, mi) => {
  const lessonDir = join(root, 'lessons', slug, `m${mi + 1}`)
  const mds = existsSync(lessonDir) ? readdirSync(lessonDir).filter((f) => f.endsWith('.md')).sort() : []
  mod.lessons.forEach((_, li) => {
    lessonId += 1
    const md = mds[li]
    // ponytail: a lesson without a card file is left untouched (not emptied), so
    // partial authoring never wipes cards; to clear a lesson, commit "[]".
    const cardFile = md && join(root, 'cards', slug, `m${mi + 1}`, `${basename(md, '.md')}.json`)
    if (!cardFile || !existsSync(cardFile)) return
    const cards = readCards(cardFile)
    const id = String(lessonId).padStart(3, '0')

    if (cards.length) {
      const rows = cards
        .map((c) => `(${q(c.id)}, ${lessonId}, ${q(c.category)}::card_category, ${q(c.front)}, ${q(c.back)}, ${q(c.example.en)}, ${q(c.example.es)}, ${q(c.hint)})`)
        .join(',\n')
      writeFileSync(
        join(outDir, `${id}-a-upsert.sql`),
        `insert into cards (id, lesson_id, category, front, back, example_en, example_es, hint) values\n${rows}\n` +
          `on conflict (id) do update set lesson_id = excluded.lesson_id, category = excluded.category, front = excluded.front, ` +
          `back = excluded.back, example_en = excluded.example_en, example_es = excluded.example_es, hint = excluded.hint;\n`
      )
      files += 1
    }
    const keep = cards.length ? cards.map((c) => q(c.id)).join(', ') : `''`
    writeFileSync(join(outDir, `${id}-b-delete.sql`), `delete from cards where lesson_id = ${lessonId} and id not in (${keep}) returning id;\n`)
    files += 1
    total += cards.length
  })
})

console.log(`${total} card(s) → ${files} file(s) in ${outDir}. Deleted ids (if any) are printed when the delete files run.`)
