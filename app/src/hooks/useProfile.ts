import { useCallback, useEffect, useState } from 'react'
import { supabase } from '../lib/supabase'
import type { Profile } from '../lib/types'

export function useProfile(userId: string | undefined) {
  const [profile, setProfile] = useState<Profile | null>(null)
  const [loading, setLoading] = useState(true)

  const refresh = useCallback(async () => {
    if (!userId) return
    setLoading(true)
    const { data } = await supabase.from('profiles').select('*').eq('id', userId).single()
    setProfile(data)
    setLoading(false)
  }, [userId])

  useEffect(() => {
    refresh()
  }, [refresh])

  const completeOnboarding = useCallback(
    async (startLevelId: number) => {
      if (!userId) return
      await supabase
        .from('profiles')
        .update({ start_level_id: startLevelId, onboarded: true })
        .eq('id', userId)
      await refresh()
    },
    [userId, refresh]
  )

  return { profile, loading, refresh, completeOnboarding }
}
