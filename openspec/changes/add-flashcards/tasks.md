## 1. Base de datos

- [x] 1.1 Crear `supabase/migrations/0006_flashcards.sql`: enum `card_category`, tabla `cards`, tabla `card_state` (PK `(user_id, card_id)`, `box` nullable, `dismissed`), índices y RLS (lectura de `cards` para `authenticated`; `card_state` solo `user_id = auth.uid()`).
- [x] 1.2 Aplicar la migración con `npx supabase db query --db-url <pooler-url> -f …` y comprobar que las tablas y políticas existen.
- [x] 1.3 Añadir los tipos `Card`, `CardCategory` y `CardState` a `app/src/lib/types.ts`.

## 2. Sincronización de contenido

- [x] 2.1 Crear `scripts/sync-cards.mjs <NIVEL> <out-dir>`: empareja `content/cards/<nivel>/mN/*.json` con lesson ids por el nombre del `.md` (misma lógica que `sync-lesson-content.mjs`), valida campos obligatorios, categorías, ids únicos y anversos únicos en todo `content/cards/`, emite un `.sql` de upsert por lección y uno de borrado de las tarjetas eliminadas, e imprime los ids que se borrarán.

## 3. Piloto de contenido (gate de usuario)

- [x] 3.1 Redactar las tarjetas piloto de A1 M1 `02-vocabulary-greetings` (vocabulario + verbos) y `01-grammar-to-be` (gramática + verbos).
- [x] 3.2 Sincronizarlas y **enseñárselas al usuario para aprobación del formato antes de redactar el resto**.

## 4. Juego

- [x] 4.1 `app/src/lib/leitner.ts`: `pickCards(cards, states, { count, categories })` y `nextBox(box, known)`, puros; selfcheck con asserts en `app/scripts/leitner.selfcheck.ts`.
- [x] 4.2 Hook de datos: tarjetas elegibles (módulos desbloqueados vía `useProgress`, join `lessons!inner(module_id)`) + `card_state` del usuario; funciones `answer`, `dismiss` y `restore` que escriben en `card_state`.
- [x] 4.3 `app/src/pages/CardsPage.tsx`, fase **setup**: slider 10–50 de 10 en 10, casillas de categorías (mínimo una), interruptor de sentido, aviso "Solo hay N tarjetas disponibles", botón deshabilitado si no hay ninguna, preferencias en `localStorage` con try/catch, lista de tarjetas ocultas con "Recuperar".
- [x] 4.4 Fase **play**: tarjeta-botón con giro CSS (instantáneo con `prefers-reduced-motion`), contador `n / total`, ejemplo y pista en el reverso, botones "No la sabía" / "La sabía" / "Ya la domino", atajos Espacio y ←/→, guardado de cada respuesta al momento con error discreto si falla.
- [x] 4.5 Botón de pronunciación con `speechSynthesis` (`en-GB` preferido, oculto sin voz inglesa, escucha `voiceschanged`).
- [x] 4.6 Fases **review** (ronda extra con las falladas, sin cambiar cajas) y **summary** (sabidas / falladas, lista de falladas, "Jugar otra vez" y "Volver").
- [x] 4.7 Sustituir el placeholder: ruta `/app/cards` a `CardsPage.tsx`, borrar el `CardsPage` de `HomePage.tsx` y renombrar las entradas del inicio a "Lecciones" y "Tarjetas".
- [ ] 4.8 Verificar en el navegador con la cuenta de prueba: partida completa, teclado, ocultar y recuperar, caja actualizada en `card_state`, móvil a 375 px. Pasar `tsc -b`, oxlint y el selfcheck.

## 5. Contenido A1 completo

- [x] 5.1 Redactar las tarjetas del resto del módulo 1 (sin la lección de repaso).
- [x] 5.2 Redactar las tarjetas del módulo 2.
- [x] 5.3 Redactar las tarjetas del módulo 3.
- [x] 5.4 Redactar las tarjetas del módulo 4.
- [x] 5.5 Redactar las tarjetas del módulo 5.
- [x] 5.6 Redactar las tarjetas del módulo 6.
- [ ] 5.7 Sincronizar A1 entero y revisar en el juego una muestra de cada módulo.

<!-- A2, B1 y B2 van en cambios propios (extend-flashcards-to-a2, …), uno por nivel y revisado antes del siguiente, como se hizo con el contenido didáctico. -->
