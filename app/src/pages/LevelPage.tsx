import { Link, useParams } from 'react-router-dom'
import { useProgress } from '../hooks/useProgress'
import { AppShell } from '../components/AppShell'
import { ProgressBar } from '../components/ProgressBar'
import { ChevronRightIcon, LockIcon } from '../components/icons'

export function LevelPage({ userId }: { userId: string }) {
  const { code } = useParams<{ code: string }>()
  const { loading, views } = useProgress(userId)

  if (loading) {
    return (
      <AppShell trail={[{ label: 'Itinerario', to: '/app/lessons' }]}>
        <p className="label">Cargando…</p>
      </AppShell>
    )
  }

  const levelViews = views.filter((v) => v.level.code === code)
  const levelName = levelViews[0]?.level.name ?? code ?? ''

  return (
    <AppShell trail={[{ label: 'Itinerario', to: '/app/lessons' }]}>
      <h1 className="text-2xl font-bold">{levelName}</h1>
      <p className="mt-xs text-sm text-muted">
        {levelViews.length} módulos, en orden. El último cierra el nivel con un checkpoint.
      </p>

      <ul className="index-list mt-xl">
        {levelViews.map((v, i) => {
          const locked = !v.unlocked
          const noContent = v.unlocked && !v.hasContent
          const ordinal = String(i + 1).padStart(2, '0')

          return (
            <li key={v.module.id} className="row row--stack">
              <div className="flex items-baseline justify-between gap-md">
                {v.unlocked && v.hasContent ? (
                  <h2 className="min-w-0 text-lg font-bold">
                    <Link to={`/app/module/${v.module.id}`} className="row-link">
                      <span className="num mr-xs text-sm font-normal text-muted">{ordinal}</span>
                      {v.module.title}
                    </Link>
                  </h2>
                ) : (
                  <h2 className="min-w-0 text-lg font-bold text-muted">
                    <span className="num mr-xs text-sm font-normal">{ordinal}</span>
                    {v.module.title}
                  </h2>
                )}

                {locked ? (
                  <span className="flex-none text-muted">
                    <LockIcon className="h-4 w-4" />
                    <span className="sr-only">Bloqueado</span>
                  </span>
                ) : (
                  <span className="num flex-none text-sm text-muted">{v.percent}%</span>
                )}
              </div>

              {v.module.description && (
                <p className={`mt-2xs text-sm ${locked ? 'text-muted' : 'text-ink-2'}`}>
                  {v.module.description}
                </p>
              )}

              {v.unlocked && v.hasContent && (
                <ProgressBar
                  percent={v.percent}
                  label={`Progreso de ${v.module.title}`}
                  className="mt-sm"
                />
              )}

              {locked && (
                <p className="label mt-sm">Se abre al completar el módulo anterior</p>
              )}
              {noContent && <p className="label mt-sm">Contenido próximamente</p>}
              {v.unlocked && v.hasContent && (
                <p className="mt-sm">
                  <Link to={`/app/module/${v.module.id}`} className="tlink text-sm">
                    Abrir módulo
                    <ChevronRightIcon className="h-4 w-4" />
                  </Link>
                </p>
              )}
            </li>
          )
        })}
      </ul>
    </AppShell>
  )
}
