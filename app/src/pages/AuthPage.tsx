import { useState, type FormEvent } from 'react'
import { supabase } from '../lib/supabase'

export function AuthPage() {
  const [mode, setMode] = useState<'login' | 'signup'>('login')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState<string | null>(null)
  const [busy, setBusy] = useState(false)
  const [signedUpEmail, setSignedUpEmail] = useState<string | null>(null)

  async function handleSubmit(e: FormEvent) {
    e.preventDefault()
    setError(null)
    setBusy(true)
    const { data, error } =
      mode === 'login'
        ? await supabase.auth.signInWithPassword({ email, password })
        : await supabase.auth.signUp({
            email,
            password,
            // El enlace de confirmación vuelve al origen actual (Vercel en
            // producción, localhost en local) en vez de depender del Site URL.
            options: { emailRedirectTo: `${window.location.origin}/login` },
          })
    setBusy(false)
    if (error) {
      setError(error.message)
      return
    }
    // Con confirmación por email, Supabase no da error si el email ya existe
    // (anti-enumeración): devuelve un user con identities vacío. Lo detectamos
    // para no mostrar "revisa tu correo" a alguien que ya tiene cuenta.
    if (mode === 'signup' && data.user && data.user.identities?.length === 0) {
      setError('Ya existe una cuenta con este email. Inicia sesión.')
      return
    }
    // Con confirmación por email, signUp no inicia sesión: hay que avisar al
    // usuario de que revise el correo en vez de dejar la pantalla igual.
    if (mode === 'signup') setSignedUpEmail(email)
  }

  function backToLogin() {
    setSignedUpEmail(null)
    setMode('login')
    setPassword('')
  }

  return (
    <div className="flex min-h-dvh flex-col justify-center bg-paper px-gutter py-2xl text-ink">
      <div className="mx-auto w-full max-w-entry">
        <header className="text-center">
          <p className="font-display text-2xl font-bold tracking-[-0.02em]">Amor en Inglés</p>
          <p className="label mt-3xs">Curso de inglés · A1 — B2</p>
          <div className="rule-double mt-md" />
        </header>

        {signedUpEmail ? (
          <div className="settle mt-xl">
            <p className="label">Registro completado</p>
            <h1 className="mt-2xs text-xl font-bold">Revisa tu correo</h1>
            <p className="mt-sm text-sm leading-relaxed text-ink-2">
              Te hemos enviado un mensaje a <strong className="font-semibold text-ink">{signedUpEmail}</strong>.
              Confirma tu dirección y podrás iniciar sesión.
            </p>
            <p className="mt-xs text-sm text-muted">
              Si no lo ves, mira en spam o correo no deseado.
            </p>
            <button onClick={backToLogin} className="btn mt-lg w-full">
              Ir a iniciar sesión
            </button>
          </div>
        ) : (
          <>
            <form onSubmit={handleSubmit} className="mt-xl grid gap-md" noValidate>
              <label className="grid gap-2xs">
                <span className="label">Email</span>
                <input
                  type="email"
                  required
                  autoComplete="email"
                  aria-invalid={error ? true : undefined}
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="field"
                />
              </label>

              <label className="grid gap-2xs">
                <span className="label">Contraseña</span>
                <input
                  type="password"
                  required
                  minLength={6}
                  autoComplete={mode === 'login' ? 'current-password' : 'new-password'}
                  aria-invalid={error ? true : undefined}
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  className="field"
                />
              </label>

              {/* Always rendered so an appearing error can't push the form down. */}
              <p role="alert" aria-live="polite" className="field-note font-semibold text-accent">
                {error}
              </p>

              <button
                type="submit"
                disabled={busy}
                data-state={busy ? 'loading' : undefined}
                className="btn w-full"
              >
                {busy ? 'Un momento…' : mode === 'login' ? 'Entrar' : 'Crear cuenta'}
              </button>
            </form>

            <p className="mt-lg text-center text-sm text-muted">
              {mode === 'login' ? '¿No tienes cuenta? ' : '¿Ya tienes cuenta? '}
              <button
                type="button"
                onClick={() => {
                  setMode(mode === 'login' ? 'signup' : 'login')
                  setError(null)
                }}
                className="tlink text-sm"
              >
                {mode === 'login' ? 'Regístrate' : 'Inicia sesión'}
              </button>
            </p>
          </>
        )}
      </div>
    </div>
  )
}
