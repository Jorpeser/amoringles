// ponytail: one runnable check for the unlock/percent logic, no test framework.
// Run: node --experimental-strip-types scripts/unlock.selfcheck.ts
import assert from 'node:assert/strict'
import { computeModuleViews, aggregatePercent, globalPercent, findNextLesson } from '../src/lib/unlock.ts'
import type { Level, ModuleRow, ModuleProgressRow } from '../src/lib/types.ts'

const levels: Level[] = [
  { id: 1, code: 'A1', name: 'A1', sort_order: 1 },
  { id: 2, code: 'A2', name: 'A2', sort_order: 2 },
]

const modules: ModuleRow[] = [
  { id: 10, level_id: 1, position: 1, title: 'M1', description: null },
  { id: 11, level_id: 1, position: 2, title: 'M2', description: null },
  { id: 20, level_id: 2, position: 1, title: 'M1', description: null },
]

// M1 (A1) fully done, M2 (A1) untouched, M1 (A2) has no content yet.
const progress: ModuleProgressRow[] = [
  { module_id: 10, level_id: 1, position: 1, total_lessons: 5, completed_lessons: 5 },
  { module_id: 11, level_id: 1, position: 2, total_lessons: 5, completed_lessons: 2 },
]

const views = computeModuleViews(levels, modules, progress, 1)

assert.equal(views[0].unlocked, true, 'first itinerary module is always unlocked')
assert.equal(views[1].unlocked, true, 'M2 unlocks once M1 is 100% complete')
assert.equal(views[2].unlocked, false, 'A2-M1 stays locked: A1-M2 is not complete')
assert.equal(views[2].hasContent, false, 'a module with 0 lessons has no content yet')

assert.equal(aggregatePercent(views), Math.round(7 / 10 * 100), 'global % = completed/total across seeded modules')
assert.equal(globalPercent(views, 1), Math.round(7 / 10 * 100), 'start level A1: same as aggregate (no earlier levels)')

// Starting from A2 instead: A1 modules are free-browsing and excluded from %.
const viewsFromA2 = computeModuleViews(levels, modules, progress, 2)
assert.equal(viewsFromA2[0].unlocked, true, 'A1 modules stay unlocked for free browsing before the start level')
assert.equal(viewsFromA2[2].unlocked, true, 'A2-M1 is the first itinerary module when starting at A2')
assert.equal(globalPercent(viewsFromA2, 2), 0, 'A1 progress does not count toward global % when starting at A2')

const next = findNextLesson(views)
assert.equal(next?.module.id, 11, 'next lesson to resume is the first unlocked, incomplete module with content')

console.log('unlock.selfcheck: all assertions passed')
