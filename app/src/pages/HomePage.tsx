import { Link } from 'react-router-dom'
import { AppShell } from '../components/AppShell'
import { BookIcon, CardsIcon } from '../components/icons'

const sections = [
  { to: '/app/lessons', title: 'Lessons', Icon: BookIcon },
  { to: '/app/cards', title: 'Cards', Icon: CardsIcon },
]

export function HomePage() {
  return (
    <AppShell trail={[{ label: 'Inicio' }]}>
      <h1 className="sr-only">Inicio</h1>
      <ul className="grid grid-cols-2 gap-md">
        {sections.map(({ to, title, Icon }) => (
          <li key={to}>
            <Link
              to={to}
              className="flex aspect-square flex-col items-center justify-center gap-sm rounded-md border border-rule text-ink no-underline transition-colors hover:border-accent hover:text-accent focus-visible:border-accent focus-visible:text-accent"
            >
              <Icon className="h-12 w-12" />
              <span className="font-display text-xl font-bold">{title}</span>
            </Link>
          </li>
        ))}
      </ul>
    </AppShell>
  )
}

export function CardsPage() {
  return (
    <AppShell trail={[{ label: 'Inicio', to: '/app' }, { label: 'Cards' }]}>
      <h1 className="text-2xl font-bold">Cards</h1>
      <p className="mt-xs text-sm text-muted">Próximamente.</p>
    </AppShell>
  )
}
