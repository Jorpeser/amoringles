// Prints INSERT statements for every lesson of one level, for levels whose
// modules already exist in the DB (created by the original seed) but whose
// lessons array in curriculum.mjs was empty at seed time. module_id is a
// global serial assigned in curriculum order — sum earlier levels' module
// counts to find where this level's module ids start (mirrors the lessonId
// math in scripts/link-lesson-pdfs.mjs).
// Run: node scripts/insert-level-lessons.mjs B1
import { curriculum } from '../content/curriculum.mjs'

const levelCode = process.argv[2]
if (!levelCode) {
  console.error('Usage: node scripts/insert-level-lessons.mjs <LEVEL-CODE>  (e.g. B1)')
  process.exit(1)
}

const levelIndex = curriculum.findIndex((l) => l.code === levelCode)
if (levelIndex === -1) {
  console.error(`Unknown level code: ${levelCode}`)
  process.exit(1)
}
const level = curriculum[levelIndex]

let moduleId = curriculum.slice(0, levelIndex).reduce((sum, lvl) => sum + lvl.modules.length, 0)

const esc = (s) => `'${s.replace(/'/g, "''")}'`
const lines = []

level.modules.forEach((mod) => {
  moduleId += 1
  mod.lessons.forEach((lesson, pi) => {
    lines.push(
      `insert into lessons (module_id, position, type, title) values (${moduleId}, ${pi + 1}, ${esc(lesson.type)}, ${esc(lesson.title)});`
    )
  })
})

console.log(lines.join('\n'))
