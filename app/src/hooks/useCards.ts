import { useCallback, useEffect, useState } from 'react'
import { supabase } from '../lib/supabase'
import { nextBox } from '../lib/leitner'
import { useProgress } from './useProgress'
import type { Card, CardState } from '../lib/types'

/** Eligible cards (lessons in unlocked modules) + the user's card_state, with writers. */
export function useCards(userId: string) {
  const { loading: progressLoading, views } = useProgress(userId)
  const [cards, setCards] = useState<Card[]>([])
  const [states, setStates] = useState<Map<string, CardState>>(new Map())
  const [loading, setLoading] = useState(true)

  const unlockedKey = views.filter((v) => v.unlocked).map((v) => v.module.id).join(',')

  useEffect(() => {
    if (progressLoading) return
    const moduleIds = unlockedKey ? unlockedKey.split(',').map(Number) : []
    // ponytail: loads every eligible card client-side; move to an RPC if B2-scale pools get slow.
    Promise.all([
      supabase
        .from('cards')
        .select('id, lesson_id, category, front, back, example_en, example_es, hint, lessons!inner(module_id)')
        .in('lessons.module_id', moduleIds),
      supabase.from('card_state').select('card_id, box, dismissed'),
    ]).then(([cardsRes, statesRes]) => {
      setCards((cardsRes.data ?? []).map(({ lessons: _, ...c }) => c as Card))
      setStates(new Map((statesRes.data ?? []).map((s) => [s.card_id, s as CardState])))
      setLoading(false)
    })
  }, [progressLoading, unlockedKey])

  const save = useCallback(
    async (cardId: string, patch: Partial<CardState>) => {
      const prev = states.get(cardId) ?? { card_id: cardId, box: null, dismissed: false }
      const next = { ...prev, ...patch }
      setStates((m) => new Map(m).set(cardId, next))
      const { error } = await supabase.from('card_state').upsert({
        user_id: userId,
        card_id: cardId,
        box: next.box,
        dismissed: next.dismissed,
        updated_at: new Date().toISOString(),
      })
      if (error) throw error
    },
    [states, userId]
  )

  return {
    loading: loading || progressLoading,
    cards,
    states,
    answer: (cardId: string, known: boolean) => save(cardId, { box: nextBox(states.get(cardId)?.box ?? null, known) }),
    dismiss: (cardId: string) => save(cardId, { dismissed: true }),
    restore: (cardId: string) => save(cardId, { dismissed: false }),
  }
}
