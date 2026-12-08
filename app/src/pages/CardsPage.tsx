import { useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { AppShell } from '../components/AppShell'
import { SpeakerIcon } from '../components/icons'
import { useCards } from '../hooks/useCards'
import { pickCards } from '../lib/leitner'
import type { Card, CardCategory } from '../lib/types'

type Direction = 'en' | 'es'
type Setup = { count: number; categories: CardCategory[]; direction: Direction }

const CATEGORIES: { value: CardCategory; label: string }[] = [
  { value: 'vocabulary', label: 'Vocabulario' },
  { value: 'verbs', label: 'Verbos' },
  { value: 'grammar', label: 'Gramática' },
]
const DEFAULT_SETUP: Setup = { count: 20, categories: ['vocabulary', 'verbs', 'grammar'], direction: 'en' }
const SETUP_KEY = 'amoringles.cards.setup'

function loadSetup(): Setup {
  try {
    const s = JSON.parse(localStorage.getItem(SETUP_KEY) ?? 'null')
    const valid =
      s && [10, 20, 30, 40, 50].includes(s.count) && Array.isArray(s.categories) &&
      s.categories.every((c: string) => CATEGORIES.some((k) => k.value === c)) && ['en', 'es'].includes(s.direction)
    return valid ? s : DEFAULT_SETUP
  } catch {
    return DEFAULT_SETUP
  }
}

function saveSetup(setup: Setup) {
  try {
    localStorage.setItem(SETUP_KEY, JSON.stringify(setup))
  } catch {
    // ponytail: preferences are a convenience; private mode just forgets them.
  }
}

// Daniel (macOS/iOS) first; elsewhere the best British voices Chrome/Edge ship.
const PREFERRED_VOICES = [/^Daniel\b/, /^Google UK English/, /^Microsoft .*Natural.*United Kingdom/]
// macOS lists novelty voices under en-GB/en-US; never pick them.
const NOVELTY = /Grandma|Grandpa|Rocko|Eddy|Flo|Reed|Sandy|Shelley|Bad News|Good News|Bahh|Bells|Boing|Bubbles|Cellos|Wobble|Jester|Organ|Superstar|Trinoids|Whisper|Zarvox|Albert|Fred|Junior|Ralph|Kathy/
const SPEECH_RATE = 0.9

/** Picks Daniel when present, then other good en-GB voices; null when the browser has no English voice. */
function useEnglishVoice() {
  const [voice, setVoice] = useState<SpeechSynthesisVoice | null>(null)
  useEffect(() => {
    if (!('speechSynthesis' in window)) return
    const pick = () => {
      const english = speechSynthesis.getVoices().filter((v) => v.lang.replace('_', '-').startsWith('en') && !NOVELTY.test(v.name))
      const preferred = PREFERRED_VOICES.map((re) => english.find((v) => re.test(v.name))).find(Boolean)
      setVoice(preferred ?? english.find((v) => v.lang.replace('_', '-') === 'en-GB') ?? english[0] ?? null)
    }
    pick()
    speechSynthesis.addEventListener('voiceschanged', pick)
    return () => speechSynthesis.removeEventListener('voiceschanged', pick)
  }, [])
  return voice
}

type Game = {
  deck: Card[]
  index: number
  flipped: boolean
  round: 'main' | 'review'
  misses: Card[]
  known: number
}

export function CardsPage({ userId }: { userId: string }) {
  const { loading, cards, states, answer, dismiss, restore } = useCards(userId)
  const [setup, setSetup] = useState<Setup>(loadSetup)
  const [game, setGame] = useState<Game | null>(null)
  const [done, setDone] = useState<Game | null>(null)
  const [saveError, setSaveError] = useState(false)
  const voice = useEnglishVoice()

  const available = useMemo(
    () => cards.filter((c) => setup.categories.includes(c.category) && !states.get(c.id)?.dismissed).length,
    [cards, states, setup.categories]
  )
  const hidden = cards.filter((c) => states.get(c.id)?.dismissed)

  function update(patch: Partial<Setup>) {
    const next = { ...setup, ...patch }
    setSetup(next)
    saveSetup(next)
  }

  function start() {
    setDone(null)
    setSaveError(false)
    setGame({ deck: pickCards(cards, states, setup), index: 0, flipped: false, round: 'main', misses: [], known: 0 })
  }

  function advance(g: Game) {
    if (g.index + 1 < g.deck.length) return setGame({ ...g, index: g.index + 1, flipped: false })
    if (g.round === 'main' && g.misses.length) return setGame({ ...g, deck: g.misses, index: 0, flipped: false, round: 'review' })
    setGame(null)
    setDone(g)
  }

  function respond(known: boolean) {
    if (!game?.flipped) return
    const card = game.deck[game.index]
    if (game.round === 'review') return advance(game)
    answer(card.id, known).catch(() => setSaveError(true))
    advance(known ? { ...game, known: game.known + 1 } : { ...game, misses: [...game.misses, card] })
  }

  function master() {
    if (!game) return
    dismiss(game.deck[game.index].id).catch(() => setSaveError(true))
    advance(game)
  }

  // Space flips; ←/→ answer once flipped.
  useEffect(() => {
    if (!game) return
    const onKey = (e: KeyboardEvent) => {
      if (e.target instanceof HTMLElement && e.target.closest('input, textarea, select')) return
      if (e.key === ' ') {
        e.preventDefault()
        if (!game.flipped) setGame({ ...game, flipped: true })
      } else if (e.key === 'ArrowLeft') respond(false)
      else if (e.key === 'ArrowRight') respond(true)
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  })

  const trail = [{ label: 'Inicio', to: '/app' }, { label: 'Tarjetas' }]

  if (loading) {
    return (
      <AppShell trail={trail}>
        <p className="label">Cargando…</p>
      </AppShell>
    )
  }

  if (game) {
    const card = game.deck[game.index]
    const grammar = card.category === 'grammar'
    const enFirst = grammar || setup.direction === 'en'
    const [shown, hiddenSide] = enFirst ? [card.front, card.back] : [card.back, card.front]
    // English on screen: the front when it leads, otherwise only after the flip.
    const speakText = game.flipped ? (grammar ? card.example_en : card.front) : enFirst && !grammar ? card.front : null
    const speak = () => {
      if (!voice || !speakText) return
      speechSynthesis.cancel()
      const u = new SpeechSynthesisUtterance(speakText)
      u.voice = voice
      u.lang = voice.lang
      u.rate = SPEECH_RATE
      speechSynthesis.speak(u)
    }

    return (
      <AppShell trail={trail}>
        <div className="mx-auto max-w-read">
          <div className="flex items-baseline justify-between gap-md">
            <p className="label">{game.round === 'review' ? 'Repaso de fallos' : 'Partida'}</p>
            <p className="num text-sm text-muted">
              {game.index + 1} / {game.deck.length}
            </p>
          </div>

          <button
            type="button"
            className="flashcard mt-sm"
            data-flipped={game.flipped || undefined}
            onClick={() => !game.flipped && setGame({ ...game, flipped: true })}
            aria-label={game.flipped ? undefined : `${shown}. Pulsa para girar la tarjeta`}
          >
            <span className="flashcard__inner">
              <span className="flashcard__face" aria-hidden={game.flipped}>
                <span className="font-display text-2xl font-bold">{shown}</span>
                <span className="label mt-md">Toca o pulsa espacio para girar</span>
              </span>
              <span className="flashcard__face flashcard__face--back" aria-hidden={!game.flipped} aria-live="polite">
                {game.flipped && (
                  <>
                    <span className="text-sm text-muted">{shown}</span>
                    <span className="mt-2xs font-display text-2xl font-bold text-accent">{hiddenSide}</span>
                    <span className="mt-md text-sm">
                      <em>{card.example_en}</em>
                      <br />
                      <span className="text-muted">{card.example_es}</span>
                    </span>
                    {card.hint && (
                      <span className="mt-sm text-xs text-ink-2">
                        <span className="label">Ojo · </span>
                        {card.hint}
                      </span>
                    )}
                  </>
                )}
              </span>
            </span>
          </button>

          <div className="mt-sm flex min-h-11 items-center justify-between gap-md">
            {voice && speakText ? (
              <button type="button" onClick={speak} className="tlink" aria-label={`Escuchar: ${speakText}`}>
                <SpeakerIcon className="h-5 w-5" /> Escuchar
              </button>
            ) : (
              <span />
            )}
            {game.flipped && game.round === 'main' && (
              <button type="button" onClick={master} className="label underline-offset-4 hover:text-accent hover:underline">
                Ya la domino
              </button>
            )}
          </div>

          {game.flipped && (
            <div className="mt-md grid grid-cols-2 gap-sm">
              <button type="button" onClick={() => respond(false)} className="btn btn--quiet">
                ← No la sabía
              </button>
              <button type="button" onClick={() => respond(true)} className="btn">
                La sabía →
              </button>
            </div>
          )}

          {saveError && <p className="mt-md text-sm text-accent">No se pudo guardar alguna respuesta. Revisa tu conexión.</p>}
        </div>
      </AppShell>
    )
  }

  if (done) {
    const missed = done.misses.length
    return (
      <AppShell trail={trail}>
        <div className="mx-auto max-w-read">
          <h1 className="text-2xl font-bold">Partida terminada</h1>
          <p className="mt-md flex gap-lg">
            <span>
              <span className="num font-display text-3xl font-bold">{done.known}</span> <span className="label">sabidas</span>
            </span>
            <span>
              <span className="num font-display text-3xl font-bold">{missed}</span> <span className="label">falladas</span>
            </span>
          </p>
          {missed > 0 && (
            <>
              <h2 className="label mt-xl">Para repasar</h2>
              <ul className="index-list mt-xs">
                {done.misses.map((c) => (
                  <li key={c.id} className="row flex justify-between gap-md">
                    <span className="font-bold">{c.front}</span>
                    <span className="text-right text-ink-2">{c.back}</span>
                  </li>
                ))}
              </ul>
            </>
          )}
          <div className="mt-xl flex flex-wrap gap-sm">
            <button type="button" onClick={start} className="btn">
              Jugar otra vez
            </button>
            <button type="button" onClick={() => setDone(null)} className="btn btn--quiet">
              Cambiar opciones
            </button>
          </div>
        </div>
      </AppShell>
    )
  }

  const noCategory = setup.categories.length === 0
  return (
    <AppShell trail={trail}>
      <div className="mx-auto max-w-read">
        <h1 className="text-2xl font-bold">Tarjetas</h1>
        <p className="mt-xs text-sm text-muted">
          Repasa lo que ya has visto. Las tarjetas que fallas vuelven antes.
        </p>

        <label className="mt-xl block">
          <span className="flex items-baseline justify-between">
            <span className="label">Número de tarjetas</span>
            <span className="num font-bold">{setup.count}</span>
          </span>
          <input
            type="range"
            min={10}
            max={50}
            step={10}
            value={setup.count}
            onChange={(e) => update({ count: Number(e.target.value) })}
            className="mt-xs w-full accent-accent"
          />
        </label>

        <fieldset className="mt-lg border-0 p-0">
          <legend className="label">Tipo</legend>
          <div className="mt-xs flex flex-wrap gap-x-lg gap-y-xs">
            {CATEGORIES.map(({ value, label }) => (
              <label key={value} className="flex min-h-11 cursor-pointer items-center gap-xs">
                <input
                  type="checkbox"
                  className="accent-accent"
                  checked={setup.categories.includes(value)}
                  onChange={(e) =>
                    update({
                      categories: e.target.checked
                        ? [...setup.categories, value]
                        : setup.categories.filter((c) => c !== value),
                    })
                  }
                />
                {label}
              </label>
            ))}
          </div>
        </fieldset>

        <fieldset className="mt-lg border-0 p-0">
          <legend className="label">Sentido</legend>
          <div className="mt-xs flex flex-wrap gap-x-lg gap-y-xs">
            {(
              [
                ['en', 'Inglés → español'],
                ['es', 'Español → inglés'],
              ] as const
            ).map(([value, label]) => (
              <label key={value} className="flex min-h-11 cursor-pointer items-center gap-xs">
                <input
                  type="radio"
                  name="direction"
                  className="accent-accent"
                  checked={setup.direction === value}
                  onChange={() => update({ direction: value })}
                />
                {label}
              </label>
            ))}
          </div>
          <p className="text-xs text-muted">Las de gramática salen siempre igual.</p>
        </fieldset>

        <p className="field-note mt-lg text-muted" aria-live="polite">
          {noCategory
            ? 'Elige al menos un tipo.'
            : available === 0
              ? 'Aún no hay tarjetas para lo que has desbloqueado.'
              : available < setup.count
                ? `Solo hay ${available} tarjetas disponibles.`
                : ''}
        </p>
        <button type="button" onClick={start} disabled={noCategory || available === 0} className="btn mt-xs w-full">
          Empezar
        </button>

        {hidden.length > 0 && (
          <details className="mt-2xl">
            <summary className="label cursor-pointer">Tarjetas ocultas ({hidden.length})</summary>
            <ul className="index-list mt-xs">
              {hidden.map((c) => (
                <li key={c.id} className="row flex items-center justify-between gap-md">
                  <span className="min-w-0">
                    <span className="font-bold">{c.front}</span> <span className="text-ink-2">— {c.back}</span>
                  </span>
                  <button
                    type="button"
                    onClick={() => restore(c.id).catch(() => setSaveError(true))}
                    className="tlink flex-none"
                  >
                    Recuperar
                  </button>
                </li>
              ))}
            </ul>
            {saveError && <p className="mt-xs text-sm text-accent">No se pudo guardar. Revisa tu conexión.</p>}
          </details>
        )}

        <p className="mt-xl">
          <Link to="/app" className="tlink">
            Volver al inicio
          </Link>
        </p>
      </div>
    </AppShell>
  )
}
