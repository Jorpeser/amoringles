import { useEffect, useState, type ReactNode } from 'react'
import { Link, Navigate, useParams } from 'react-router-dom'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { supabase } from '../lib/supabase'
import { useProgress } from '../hooks/useProgress'
import { useModuleLessons } from '../hooks/useModuleLessons'
import { setLessonComplete } from '../lib/progressMutations'
import { LESSON_TYPE_LABEL } from '../lib/lessonType'
import { AppShell } from '../components/AppShell'
import { CheckIcon, ChevronLeftIcon, ChevronRightIcon } from '../components/icons'
import type { Lesson } from '../lib/types'

/** Keeps <table> semantics while letting wide paradigms scroll in-column. */
function TableWrap({ children }: { children?: ReactNode }) {
  return (
    <div className="lesson-table-wrap">
      <table>{children}</table>
    </div>
  )
}

export function LessonPage({ userId }: { userId: string }) {
  const { id } = useParams<{ id: string }>()
  const lessonId = Number(id)

  const [lesson, setLesson] = useState<Lesson | null>(null)
  const [loadingLesson, setLoadingLesson] = useState(true)
  const [busy, setBusy] = useState(false)

  useEffect(() => {
    setLoadingLesson(true)
    supabase
      .from('lessons')
      .select('*')
      .eq('id', lessonId)
      .single()
      .then(({ data }) => {
        setLesson(data)
        setLoadingLesson(false)
      })
  }, [lessonId])

  const { views, loading: progressLoading, refresh: refreshProgress } = useProgress(userId)
  const { lessons, refresh } = useModuleLessons(lesson?.module_id ?? -1)

  if (loadingLesson || progressLoading) {
    return (
      <AppShell trail={[{ label: 'Itinerario', to: '/app/lessons' }]}>
        <p className="label">Cargando…</p>
      </AppShell>
    )
  }
  if (!lesson) {
    return (
      <AppShell trail={[{ label: 'Itinerario', to: '/app/lessons' }]}>
        <p className="label">Lección no encontrada.</p>
      </AppShell>
    )
  }

  const view = views.find((v) => v.module.id === lesson.module_id)
  if (!view) {
    return (
      <AppShell trail={[{ label: 'Itinerario', to: '/app/lessons' }]}>
        <p className="label">Módulo no encontrado.</p>
      </AppShell>
    )
  }
  if (!view.unlocked) return <Navigate to={`/app/level/${view.level.code}`} replace />

  const idx = lessons.findIndex((l) => l.id === lesson.id)
  const current = lessons[idx]
  const prev = idx > 0 ? lessons[idx - 1] : undefined
  const next = idx >= 0 && idx < lessons.length - 1 ? lessons[idx + 1] : undefined
  const completed = current?.completed ?? false
  const pdfUrl = lesson.pdf_path
    ? supabase.storage.from('lesson-pdfs').getPublicUrl(lesson.pdf_path).data.publicUrl
    : null

  async function toggle() {
    setBusy(true)
    try {
      await setLessonComplete(userId, lesson!.id, !completed)
      await Promise.all([refresh(), refreshProgress()])
    } finally {
      setBusy(false)
    }
  }

  return (
    <AppShell
      /* The lesson title is the <h1> directly below — repeating it in the trail
         only forces a truncation. Level + module is the orientation needed. */
      trail={[
        { label: view.level.name, to: `/app/level/${view.level.code}` },
        { label: view.module.title, to: `/app/module/${lesson.module_id}` },
      ]}
    >
      <article className="mx-auto max-w-read">
        <p className="label">{LESSON_TYPE_LABEL[lesson.type]}</p>
        <h1 className="mt-2xs text-3xl font-bold">{lesson.title}</h1>

        <div className="lesson-prose prose mt-xl max-w-none">
          {lesson.content_md ? (
            <ReactMarkdown remarkPlugins={[remarkGfm]} components={{ table: TableWrap }}>
              {lesson.content_md}
            </ReactMarkdown>
          ) : (
            <p className="text-muted">Contenido próximamente.</p>
          )}
        </div>

        <div className="mt-2xl flex flex-wrap items-center justify-between gap-lg border-t border-rule pt-lg">
          {pdfUrl && (
            <a href={pdfUrl} target="_blank" rel="noreferrer" className="tlink text-sm">
              Descargar PDF de práctica
              <ChevronRightIcon className="h-4 w-4" />
            </a>
          )}

          <button onClick={toggle} aria-pressed={completed} disabled={busy} className="mark">
            <span className="check" aria-hidden="true">
              <CheckIcon className="h-4 w-4" />
            </span>
            {completed ? 'Leída' : 'Marcar como leída'}
          </button>
        </div>

        <nav
          aria-label="Lecciones del módulo"
          className="mt-lg flex items-center justify-between gap-md border-t border-rule pt-md text-sm"
        >
          {prev ? (
            <Link to={`/app/lesson/${prev.id}`} className="flex min-w-0 items-center gap-2xs text-muted hover:text-accent">
              <ChevronLeftIcon className="h-4 w-4 flex-none" />
              <span className="truncate">{prev.title}</span>
            </Link>
          ) : (
            <span />
          )}
          {next ? (
            <Link
              to={`/app/lesson/${next.id}`}
              className="flex min-w-0 items-center gap-2xs text-right text-muted hover:text-accent"
            >
              <span className="truncate">{next.title}</span>
              <ChevronRightIcon className="h-4 w-4 flex-none" />
            </Link>
          ) : (
            <span />
          )}
        </nav>
      </article>
    </AppShell>
  )
}
