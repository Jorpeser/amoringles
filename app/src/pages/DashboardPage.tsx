import { Link } from 'react-router-dom'
import { useProgress } from '../hooks/useProgress'
import { AppShell } from '../components/AppShell'
import { ProgressBar } from '../components/ProgressBar'
import { ChevronRightIcon } from '../components/icons'

export function DashboardPage({ userId }: { userId: string }) {
  const { loading, levels, global, percentForLevel, nextLesson } = useProgress(userId)

  if (loading) {
    return (
      <AppShell>
        <p className="label">Cargando…</p>
      </AppShell>
    )
  }

  return (
    <AppShell trail={[{ label: 'Inicio', to: '/app' }, { label: 'Itinerario' }]}>
      <h1 className="text-2xl font-bold">Tu itinerario</h1>
      <p className="mt-xs max-w-[46ch] text-sm text-muted">
        Cuatro niveles, veintiséis módulos. Cada módulo se abre cuando terminas el anterior.
      </p>

      <div className="mt-xl">
        <p className="flex items-baseline gap-xs">
          <span className="num font-display text-3xl font-bold">{global}%</span>
          <span className="label">completado</span>
        </p>
        <ProgressBar percent={global} label="Progreso global del curso" className="mt-sm" />
      </div>

      {nextLesson && (
        <p className="mt-lg">
          <Link to={`/app/module/${nextLesson.module.id}`} className="tlink">
            Continuar — {nextLesson.module.title}
            <ChevronRightIcon className="h-4 w-4" />
          </Link>
        </p>
      )}

      <h2 className="label mt-2xl">Niveles</h2>
      <ul className="index-list mt-xs">
        {levels.map((level) => {
          const percent = percentForLevel(level.id)
          return (
            <li key={level.id} className="row">
              <div className="flex items-baseline justify-between gap-md">
                <h3 className="min-w-0 text-lg font-bold">
                  <Link to={`/app/level/${level.code}`} className="row-link">
                    {level.name}
                  </Link>
                </h3>
                <span className="num flex-none text-sm text-muted">{percent}%</span>
              </div>
              <ProgressBar percent={percent} label={`Progreso de ${level.name}`} className="mt-sm" />
            </li>
          )
        })}
      </ul>
    </AppShell>
  )
}
