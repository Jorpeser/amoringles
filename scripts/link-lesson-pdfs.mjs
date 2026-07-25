// Prints the SQL to set lessons.pdf_path for every lesson of one level, by
// pairing curriculum.mjs's lesson order (which matches lessons.id assignment
// order in generate-seed.mjs — global, sequential across all levels in
// curriculum order) with the sorted PDF files already rendered per module
// folder in content/pdfs/dist/<level>/mN/.
// Run: node scripts/link-lesson-pdfs.mjs A2
import { readdirSync } from 'node:fs'
import { curriculum } from '../content/curriculum.mjs'

const levelCode = process.argv[2]
if (!levelCode) {
  console.error('Usage: node scripts/link-lesson-pdfs.mjs <LEVEL-CODE>  (e.g. A2)')
  process.exit(1)
}

const levelIndex = curriculum.findIndex((l) => l.code === levelCode)
if (levelIndex === -1) {
  console.error(`Unknown level code: ${levelCode}`)
  process.exit(1)
}
const level = curriculum[levelIndex]

// lessons.id is a global serial: sum every earlier level's lesson count to
// find where this level's ids start.
let lessonId = curriculum
  .slice(0, levelIndex)
  .reduce((sum, lvl) => sum + lvl.modules.reduce((s, m) => s + m.lessons.length, 0), 0)

const lines = []
const slug = levelCode.toLowerCase()

level.modules.forEach((mod, mi) => {
  const dir = new URL(`../content/pdfs/dist/${slug}/m${mi + 1}/`, import.meta.url)
  const files = readdirSync(dir).filter((f) => f.endsWith('.pdf')).sort()
  if (files.length !== mod.lessons.length) {
    throw new Error(`Module ${mi + 1}: ${mod.lessons.length} lessons but ${files.length} PDFs`)
  }
  files.forEach((file) => {
    lessonId += 1
    const path = `${slug}/m${mi + 1}/${file}`
    lines.push(`update lessons set pdf_path = '${path}' where id = ${lessonId};`)
  })
})

console.log(lines.join('\n'))
