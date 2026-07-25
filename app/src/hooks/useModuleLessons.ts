import { useCallback, useEffect, useState } from 'react'
import { supabase } from '../lib/supabase'
import type { Lesson } from '../lib/types'

export interface LessonWithStatus extends Lesson {
  completed: boolean
}

async function fetchLessons(moduleId: number): Promise<LessonWithStatus[]> {
  // RLS scopes lesson_progress to the caller, so the embedded array is
  // either empty (not done) or has exactly one row (done) per lesson.
  const { data } = await supabase
    .from('lessons')
    .select('*, lesson_progress(lesson_id)')
    .eq('module_id', moduleId)
    .order('position')
  return (data ?? []).map(({ lesson_progress, ...lesson }) => ({
    ...lesson,
    completed: (lesson_progress as unknown[]).length > 0,
  }))
}

export function useModuleLessons(moduleId: number) {
  const [lessons, setLessons] = useState<LessonWithStatus[]>([])
  const [loading, setLoading] = useState(true)

  // Ignores out-of-order responses: if moduleId changes again before this
  // fetch resolves (e.g. it starts at -1 while a lesson is still loading,
  // then flips to the real id), a stale result must not clobber the newer one.
  useEffect(() => {
    let cancelled = false
    setLoading(true)
    fetchLessons(moduleId).then((result) => {
      if (cancelled) return
      setLessons(result)
      setLoading(false)
    })
    return () => {
      cancelled = true
    }
  }, [moduleId])

  const refresh = useCallback(async () => {
    setLessons(await fetchLessons(moduleId))
  }, [moduleId])

  return { lessons, loading, refresh }
}
