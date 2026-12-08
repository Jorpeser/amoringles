import type { ReactNode } from 'react'
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom'
import type { Session } from '@supabase/supabase-js'
import { useSession } from './hooks/useSession'
import { useProfile } from './hooks/useProfile'
import { AuthPage } from './pages/AuthPage'
import { LevelSelectPage } from './pages/LevelSelectPage'
import { DashboardPage } from './pages/DashboardPage'
import { LevelPage } from './pages/LevelPage'
import { ModulePage } from './pages/ModulePage'
import { LessonPage } from './pages/LessonPage'
import { HomePage } from './pages/HomePage'
import { CardsPage } from './pages/CardsPage'

function OnboardingRoute({ session }: { session: Session }) {
  const { profile, loading } = useProfile(session.user.id)
  if (loading) return <p>Cargando...</p>
  if (profile?.onboarded) return <Navigate to="/app" replace />
  return <LevelSelectPage userId={session.user.id} />
}

/** Gates every /app/* route: requires a session AND a completed onboarding. */
function Protected({ session, children }: { session: Session | null | undefined; children: (userId: string) => ReactNode }) {
  if (!session) return <Navigate to="/login" replace />
  const { profile, loading } = useProfile(session.user.id)
  if (loading) return <p>Cargando...</p>
  if (!profile?.onboarded) return <Navigate to="/onboarding" replace />
  return <>{children(session.user.id)}</>
}

function App() {
  const session = useSession()

  if (session === undefined) return <p style={{ margin: '2rem' }}>Cargando...</p>

  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={session ? <Navigate to="/app" replace /> : <AuthPage />} />
        <Route path="/onboarding" element={session ? <OnboardingRoute session={session} /> : <Navigate to="/login" replace />} />
        <Route path="/app" element={<Protected session={session}>{() => <HomePage />}</Protected>} />
        <Route path="/app/lessons" element={<Protected session={session}>{(userId) => <DashboardPage userId={userId} />}</Protected>} />
        <Route path="/app/cards" element={<Protected session={session}>{(userId) => <CardsPage userId={userId} />}</Protected>} />
        <Route path="/app/level/:code" element={<Protected session={session}>{(userId) => <LevelPage userId={userId} />}</Protected>} />
        <Route path="/app/module/:id" element={<Protected session={session}>{(userId) => <ModulePage userId={userId} />}</Protected>} />
        <Route path="/app/lesson/:id" element={<Protected session={session}>{(userId) => <LessonPage userId={userId} />}</Protected>} />
        <Route path="*" element={<Navigate to={session ? '/app' : '/login'} replace />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
