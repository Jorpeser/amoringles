import { useCallback, useEffect, useMemo, useState } from 'react'
import { supabase } from '../lib/supabase'
import { aggregatePercent, computeModuleViews, findNextLesson, globalPercent, levelPercent } from '../lib/unlock'
import type { Level, ModuleProgressRow, ModuleRow, Profile } from '../lib/types'

/** The single query set that drives the whole dashboard (openspec/spec.md §3.4). */
export function useProgress(userId: string | undefined) {
  const [profile, setProfile] = useState<Profile | null>(null)
  const [levels, setLevels] = useState<Level[]>([])
  const [modules, setModules] = useState<ModuleRow[]>([])
  const [progressRows, setProgressRows] = useState<ModuleProgressRow[]>([])
  const [loading, setLoading] = useState(true)

  const refresh = useCallback(async () => {
    if (!userId) return
    setLoading(true)
    const [profileRes, levelsRes, modulesRes, progressRes] = await Promise.all([
      supabase.from('profiles').select('*').eq('id', userId).single(),
      supabase.from('levels').select('*').order('sort_order'),
      supabase.from('modules').select('*'),
      supabase.from('my_module_progress').select('*'),
    ])
    setProfile(profileRes.data)
    setLevels(levelsRes.data ?? [])
    setModules(modulesRes.data ?? [])
    setProgressRows(progressRes.data ?? [])
    setLoading(false)
  }, [userId])

  useEffect(() => {
    refresh()
  }, [refresh])

  const views = useMemo(
    () => (profile ? computeModuleViews(levels, modules, progressRows, profile.start_level_id) : []),
    [levels, modules, progressRows, profile]
  )

  return {
    loading,
    profile,
    levels,
    views,
    refresh,
    global: profile ? globalPercent(views, profile.start_level_id) : 0,
    percentForLevel: (levelId: number) => levelPercent(views, levelId),
    percentForModule: (moduleId: number) => aggregatePercent(views.filter((v) => v.module.id === moduleId)),
    nextLesson: findNextLesson(views),
  }
}
