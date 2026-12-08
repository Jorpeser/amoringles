// ponytail: one runnable check for the Leitner logic, no test framework.
// Run: node --experimental-strip-types scripts/leitner.selfcheck.ts
import assert from 'node:assert/strict'
import { nextBox, pickCards } from '../src/lib/leitner.ts'
import type { Card, CardState } from '../src/lib/types.ts'

assert.equal(nextBox(null, true), 2, 'never-seen + known → box 2')
assert.equal(nextBox(4, false), 1, 'miss → box 1')
assert.equal(nextBox(5, true), 5, 'box is capped at 5')

const card = (id: string, category: Card['category'] = 'vocabulary'): Card => ({
  id, lesson_id: 1, category, front: id, back: id, example_en: '', example_es: '', hint: null,
})
const cards = [card('a'), card('b'), card('c'), card('d'), card('g', 'grammar')]
const states = new Map<string, CardState>([
  ['a', { card_id: 'a', box: 5, dismissed: false }],
  ['b', { card_id: 'b', box: 3, dismissed: false }],
  ['c', { card_id: 'c', box: 1, dismissed: true }],
  // d: never seen
])

for (let i = 0; i < 50; i++) {
  const picked = pickCards(cards, states, { count: 2, categories: ['vocabulary'] }).map((c) => c.id).sort()
  assert.deepEqual(picked, ['b', 'd'], 'lowest boxes win; dismissed and other categories are excluded')
}
assert.equal(pickCards(cards, states, { count: 50, categories: ['vocabulary', 'grammar'] }).length, 4, 'fewer than count → all eligible')

console.log('leitner selfcheck: ok')
