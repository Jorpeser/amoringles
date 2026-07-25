import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { supabase } from '../lib/supabase'
import { useProfile } from '../hooks/useProfile'
import type { Level } from '../lib/types'

export function LevelSelectPage({ userId }: { userId: string }) {
  const [levels, setLevels] = useState<Level[]>([])
  const [selected, setSelected] = useState<number | null>(null)
  const [busy, setBusy] = useState(false)
  const { completeOnboarding } = useProfile(userId)
  const navigate = useNavigate()

  useEffect(() => {
    supabase
      .from('levels')
      .select('*')
      .order('sort_order')
      .then(({ data }) => {
        setLevels(data ?? [])
        setSelected(data?.[0]?.id ?? null)
      })
  }, [])

  async function handleStart() {
    if (selected === null) return
    setBusy(true)
    try {
      await completeOnboarding(selected)
      navigate('/app')
    } finally {
      setBusy(false)
    }
  }

  return (
    <div className="flex min-h-dvh flex-col justify-center bg-paper px-gutter py-2xl text-ink">
      <div className="mx-auto w-full max-w-entry">
        <header className="text-center">
          <p className="font-display text-2xl font-bold tracking-[-0.02em]">Amor en Inglés</p>
          <p className="label mt-3xs">Curso de inglés · A1 — B2</p>
          <div className="rule-double mt-md" />
        </header>

        <h1 className="mt-xl text-xl font-bold">¿Por dónde empiezas?</h1>
        <p className="mt-xs text-sm text-ink-2">
          No hay test de nivel. Elige tu punto de partida — si dudas, empieza desde cero en A1.
        </p>

        <fieldset className="index-list mt-lg border-0 p-0">
          <legend className="sr-only">Nivel de partida</legend>
          {levels.map((level) => {
            const active = selected === level.id
            return (
              <label
                key={level.id}
                className={`row flex cursor-pointer items-center gap-sm ${active ? 'text-accent' : 'text-ink'}`}
              >
                <input
                  type="radio"
                  name="level"
                  className="accent-accent"
                  checked={active}
                  onChange={() => setSelected(level.id)}
                />
                <span className={`font-display text-lg ${active ? 'font-bold' : ''}`}>{level.name}</span>
              </label>
            )
          })}
        </fieldset>

        <button
          onClick={handleStart}
          disabled={selected === null || busy}
          data-state={busy ? 'loading' : undefined}
          className="btn mt-xl w-full"
        >
          {busy ? 'Un momento…' : 'Empezar'}
        </button>
      </div>
    </div>
  )
}
