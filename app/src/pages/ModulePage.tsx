import { useState } from 'react'
import { Link, Navigate, useParams } from 'react-router-dom'
import { useProgress } from '../hooks/useProgress'
import { useModuleLessons } from '../hooks/useModuleLessons'
import { setLessonComplete } from '../lib/progressMutations'
import { LESSON_TYPE_LABEL, LESSON_TYPE_TAG, LESSON_TYPE_TAG_CLASS } from '../lib/lessonType'
import { AppShell } from '../components/AppShell'
import { ProgressBar } from '../components/ProgressBar'
import { CheckIcon } from '../components/icons'

export function ModulePage({ userId }: { userId: string }) {
  const { id } = useParams<{ id: string }>()
  const moduleId = Number(id)
  const { loading: progressLoading, views, refresh: refreshProgress } = useProgress(userId)
  const { lessons, loading: lessonsLoading, refresh } = useModuleLessons(moduleId)
  const [pending, setPending] = useState<number | null>(null)

  if (progressLoading) {
    return (
      <AppShell trail={[{ label: 'Itinerario', to: '/app/lessons' }]}>
        <p className="label">Cargando…</p>
      </AppShell>
    )
  }

  const view = views.find((v) => v.module.id === moduleId)
  if (!view) {
    return (
      <AppShell trail={[{ label: 'Itinerario', to: '/app/lessons' }]}>
        <p className="label">Módulo no encontrado.</p>
      </AppShell>
    )
  }
  if (!view.unlocked) return <Navigate to={`/app/level/${view.level.code}`} replace />

  async function toggle(lessonId: number, next: boolean) {
    setPending(lessonId)
    try {
      await setLessonComplete(userId, lessonId, next)
      await Promise.all([refresh(), refreshProgress()])
    } finally {
      setPending(null)
    }
  }

  return (
    <AppShell
      /* Ancestors only — the <h1> already names the current page, and a third
         crumb shreds into ellipses at 320 px. */
      trail={[
        { label: 'Itinerario', to: '/app/lessons' },
        { label: view.level.name, to: `/app/level/${view.level.code}` },
      ]}
    >
      <h1 className="text-2xl font-bold">{view.module.title}</h1>
      {view.module.description && <p className="mt-xs text-sm text-ink-2">{view.module.description}</p>}

      <div className="mt-lg flex items-baseline gap-xs">
        <span className="num text-sm text-muted">{view.percent}% completado</span>
      </div>
      <ProgressBar
        percent={view.percent}
        label={`Progreso de ${view.module.title}`}
        className="mt-2xs"
      />

      {lessonsLoading ? (
        <p className="label mt-xl">Cargando lecciones…</p>
      ) : (
        <ul className="index-list mt-xl">
          {lessons.map((lesson) => {
            const busy = pending === lesson.id
            return (
              <li key={lesson.id} className="row flex items-center gap-md">
                <button
                  onClick={() => toggle(lesson.id, !lesson.completed)}
                  aria-pressed={lesson.completed}
                  aria-label={`Marcar «${lesson.title}» como leída`}
                  disabled={busy}
                  className="check"
                >
                  <CheckIcon className="h-4 w-4" />
                </button>

                <span className={LESSON_TYPE_TAG_CLASS[lesson.type]} aria-hidden="true">
                  {LESSON_TYPE_TAG[lesson.type]}
                </span>

                <Link to={`/app/lesson/${lesson.id}`} className="row-link min-w-0 grow">
                  <span className={`text-sm ${lesson.completed ? 'text-muted line-through' : 'font-semibold'}`}>
                    {lesson.title}
                  </span>
                  <span className="sr-only"> — {LESSON_TYPE_LABEL[lesson.type]}</span>
                </Link>
              </li>
            )
          })}
        </ul>
      )}
    </AppShell>
  )
}
