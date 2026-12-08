import type { Card, CardCategory, CardState } from './types'

/** Pure Leitner logic (openspec/changes/add-flashcards, decision 4). Never-seen = box 1. */
export function nextBox(box: number | null, known: boolean): number {
  return known ? Math.min((box ?? 1) + 1, 5) : 1
}

export function shuffle<T>(items: T[], random = Math.random): T[] {
  const a = [...items]
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(random() * (i + 1))
    ;[a[i], a[j]] = [a[j], a[i]]
  }
  return a
}

/** Lowest boxes first (random tiebreak), take `count`, then shuffle for play. */
export function pickCards(
  cards: Card[],
  states: Map<string, CardState>,
  { count, categories }: { count: number; categories: CardCategory[] },
  random = Math.random
): Card[] {
  const pool = cards.filter((c) => categories.includes(c.category) && !states.get(c.id)?.dismissed)
  const ranked = shuffle(pool, random).sort((a, b) => (states.get(a.id)?.box ?? 1) - (states.get(b.id)?.box ?? 1))
  return shuffle(ranked.slice(0, count), random)
}
