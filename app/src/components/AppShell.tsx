import { Fragment, type ReactNode } from 'react'
import { Link } from 'react-router-dom'
import { supabase } from '../lib/supabase'

export type Crumb = { label: string; to?: string }

/**
 * N6 Newspaper masthead + Ft2 inline-rule footer.
 * The wordmark row scrolls away like a broadsheet; the issue line — which
 * carries the reader's position through the course — pins to the top and
 * closes with the double rule.
 */
export function AppShell({ trail = [], children }: { trail?: Crumb[]; children: ReactNode }) {
  return (
    <div className="flex min-h-dvh flex-col bg-paper text-ink">
      <header>
        <div className="px-gutter pt-lg pb-sm text-center">
          <Link
            to="/app"
            className="font-display text-2xl font-bold tracking-[-0.02em] text-ink no-underline"
          >
            Amor en Inglés
          </Link>
          <p className="label mt-3xs">Curso de inglés · A1 — B2</p>
        </div>

        <div className="sticky top-0 z-sticky border-t border-rule bg-paper">
          <div className="mx-auto flex max-w-page items-center justify-between gap-md px-gutter">
            <nav aria-label="Ubicación" className="trail min-w-0">
              <ol className="label flex min-w-0 items-center gap-2xs overflow-hidden">
                {trail.length === 0 ? (
                  <li className="truncate">Itinerario</li>
                ) : (
                  trail.map((crumb, i) => (
                    <Fragment key={`${crumb.label}-${i}`}>
                      {i > 0 && <li aria-hidden="true">·</li>}
                      <li className="truncate">
                        {crumb.to ? (
                          <Link to={crumb.to} className="text-muted underline-offset-4 hover:text-accent hover:underline">
                            {crumb.label}
                          </Link>
                        ) : (
                          <span className="text-ink-2">{crumb.label}</span>
                        )}
                      </li>
                    </Fragment>
                  ))
                )}
              </ol>
            </nav>

            <button
              onClick={() => supabase.auth.signOut()}
              className="label flex min-h-11 flex-none items-center whitespace-nowrap text-muted transition-colors hover:text-accent"
            >
              Salir
            </button>
          </div>
          <div className="rule-double" />
        </div>
      </header>

      <main className="settle mx-auto w-full max-w-page grow px-gutter pt-xl pb-2xl">{children}</main>

      <footer className="border-t border-rule">
        <p className="label mx-auto max-w-page px-gutter py-md">
          Amor en Inglés · 26 módulos · 155 lecciones · A1 — B2
        </p>
      </footer>
    </div>
  )
}
