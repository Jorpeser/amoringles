# OpenSpec — Amor en Inglés, plataforma de aprendizaje de inglés

- **Estado:** v0.2 (decisiones cerradas) · 2026-07-16
- **Stack:** React (SPA con Vite + React Router) + Supabase (Auth, Postgres, Storage)
- **Documento hermano:** [docs/curriculum.md](../docs/curriculum.md) (contenido pedagógico y seed)

## 1. Resumen y objetivos

Plataforma web de autoestudio de inglés (A1→B2). El contenido teórico se lee en pantalla; **toda la práctica se descarga como PDF** para imprimir y resolver a mano. La progresión es **lineal y estricta**: cada módulo se desbloquea al completar el anterior al 100 %.

### Objetivos
1. Itinerario curricular completo A1–B2 (26 módulos, ~155 lecciones) navegable por nivel → módulo → lección.
2. Lecciones con contenido en Markdown + PDF de práctica descargable; PDF de repaso al final de cada módulo.
3. Progreso persistente en Supabase con porcentajes por módulo, por nivel y global.
4. Desbloqueo lineal calculado a partir del progreso, sin estado redundante.

### No-objetivos (v1)
- Test de nivel inicial (el usuario elige nivel).
- Ejercicios interactivos, corrección automática, gamificación, spaced repetition.
- Pagos/suscripciones, app móvil, CMS de administración (el contenido se carga por seed SQL).

## 2. Reglas de negocio

- **BR-1 — Sin placement test.** En el onboarding el usuario elige nivel de inicio (A1 por defecto, "empezar desde cero").
- **BR-2 — Progresión lineal estricta.** El módulo N+1 se desbloquea cuando el módulo N está al 100 % (todas sus lecciones, incluido el repaso, marcadas como completadas).
- **BR-3 — Salto de nivel.** El módulo 1 del nivel L+1 se desbloquea al completar el último módulo del nivel L.
- **BR-4 — Nivel de inicio.** Los módulos anteriores al nivel de inicio quedan desbloqueados para consulta libre y **no cuentan** en el % global. El itinerario obligatorio empieza en el módulo 1 del nivel elegido.
- **BR-5 — Completitud explícita.** Una lección está completa si existe su fila en `lesson_progress` (acción "Marcar como leída"). La acción es reversible: al desmarcar, los porcentajes y desbloqueos se recalculan (módulos posteriores pueden volver a bloquearse).
- **BR-6 — Porcentajes derivados.** % módulo = lecciones completadas / total del módulo. % nivel = ídem sobre las lecciones del nivel. % global = ídem sobre las lecciones desde el nivel de inicio. Nunca se almacenan porcentajes: siempre se calculan.
- **BR-7 — PDFs.** Cada lección enlaza un PDF en Supabase Storage, descargable si la lección está desbloqueada. El repaso de módulo es una lección de tipo `review` cuyo contenido es esencialmente su PDF.

## 3. Modelo de datos (Supabase / Postgres)

### 3.1 Razonamiento de diseño

1. **El progreso es un hecho, no un contador.** Se guarda solo la marca "usuario X completó lección Y" (`lesson_progress`, PK compuesta). Los porcentajes y el desbloqueo se **derivan** con agregaciones; no hay contadores denormalizados que puedan desincronizarse.
2. **El repaso de módulo es una lección más** (`type = 'review'`). Así "módulo completo = todas sus lecciones completadas" es una sola regla uniforme, sin casos especiales.
3. **Orden por `position`.** `levels.sort_order` y `modules.position` / `lessons.position` (únicos por padre) definen el itinerario lineal. El desbloqueo de un módulo depende solo del módulo inmediatamente anterior en ese orden global.
4. **Una sola query para todo el dashboard.** Una vista agregada por módulo (`my_module_progress`, filtrando `lesson_progress` por `auth.uid()`) devuelve ~26 filas con `total` y `completed`. El cliente deriva de ese único resultado: % de módulo, % de nivel, % global y el estado bloqueado/desbloqueado (recorrido O(n) del array ordenado).
5. **Seguridad.** RLS: el contenido es legible por cualquier usuario autenticado; el progreso solo por su dueño. El desbloqueo se valida en cliente en v1; queda anotado el endurecimiento opcional en BD.

### 3.2 DDL

```sql
create table levels (
  id          smallint primary key,        -- 1..4
  code        text unique not null,        -- 'A1' | 'A2' | 'B1' | 'B2'
  name        text not null,
  sort_order  smallint unique not null
);

create table modules (
  id          serial primary key,
  level_id    smallint not null references levels,
  position    smallint not null,           -- orden dentro del nivel
  title       text not null,
  description text,
  unique (level_id, position)
);

create type lesson_type as enum ('grammar','vocabulary','reading','writing','review');

create table lessons (
  id          serial primary key,
  module_id   int not null references modules,
  position    smallint not null,           -- orden dentro del módulo
  type        lesson_type not null,
  title       text not null,
  content_md  text,                        -- cuerpo de la lección (Markdown)
  pdf_path    text,                        -- ruta en Storage del PDF de práctica
  unique (module_id, position)
);

create table profiles (
  id             uuid primary key references auth.users on delete cascade,
  display_name   text,
  start_level_id smallint not null default 1 references levels,
  onboarded      boolean not null default false, -- added in 0002: distinguishes "never chose" from "chose A1"
  created_at     timestamptz not null default now()
);
-- se crea vía trigger on insert en auth.users (patrón estándar de Supabase)

create table lesson_progress (
  user_id      uuid not null references profiles on delete cascade,
  lesson_id    int  not null references lessons  on delete cascade,
  completed_at timestamptz not null default now(),
  primary key (user_id, lesson_id)
);

-- Postgres no indexa FKs automáticamente:
create index on modules (level_id);
create index on lessons (module_id);
create index on lesson_progress (user_id);
```

### 3.3 Vista de progreso (la query única del dashboard)

```sql
create view my_module_progress
with (security_invoker = on) as
select
  m.id        as module_id,
  m.level_id,
  m.position,
  count(l.id)::int          as total_lessons,
  count(lp.lesson_id)::int  as completed_lessons
from modules m
join lessons l on l.module_id = m.id
left join lesson_progress lp
       on lp.lesson_id = l.id
      and lp.user_id   = auth.uid()
group by m.id, m.level_id, m.position;
```

### 3.4 Lógica de desbloqueo (cliente, función pura)

```ts
// Entrada: filas de my_module_progress ordenadas por (level.sort_order, position)
// + start_level_id del perfil. Salida: estado por módulo.
// Un módulo está DESBLOQUEADO si:
//   a) su nivel es anterior al nivel de inicio (consulta libre, BR-4), o
//   b) es el primer módulo del itinerario (módulo 1 del nivel de inicio), o
//   c) el módulo anterior del itinerario tiene completed_lessons == total_lessons.
// % módulo = completed/total · % nivel y % global = sumas sobre el mismo array.
```

```sql
-- ponytail: v1 valida el desbloqueo en cliente. Endurecimiento opcional:
-- función is_lesson_unlocked(lesson_id) usada en el WITH CHECK de la
-- política de INSERT de lesson_progress.
```

### 3.5 RLS

```sql
-- Contenido: lectura para autenticados
alter table levels  enable row level security;
alter table modules enable row level security;
alter table lessons enable row level security;
create policy "read content" on levels  for select to authenticated using (true);
create policy "read content" on modules for select to authenticated using (true);
create policy "read content" on lessons for select to authenticated using (true);

-- Perfil: cada uno el suyo
alter table profiles enable row level security;
create policy "own profile" on profiles
  for all using (id = auth.uid()) with check (id = auth.uid());

-- Progreso: cada uno el suyo (select/insert/delete)
alter table lesson_progress enable row level security;
create policy "own progress" on lesson_progress
  for all using (user_id = auth.uid()) with check (user_id = auth.uid());
```

### 3.6 Storage

- Bucket `lesson-pdfs`, **público en lectura** (el material no es dato personal). Convención de rutas: `a1/m1/01-grammar-to-be.pdf`.
- `lessons.pdf_path` guarda la ruta relativa; el cliente construye la URL pública.
- Upgrade path: si el contenido pasa a ser de pago, cambiar a bucket privado + signed URLs (solo cambia la obtención de la URL).

## 4. Historias de usuario

- **US-01 Registro/Login.** Como visitante quiero registrarme e iniciar sesión (Supabase Auth, email + contraseña) para que mi progreso se guarde. *AC: sesión persistente; rutas de la app protegidas.*
- **US-02 Elección de nivel.** Como usuario nuevo quiero elegir mi nivel de inicio (o "empezar desde cero" = A1) sin hacer ningún test. *AC: se guarda `start_level_id`; se me lleva al módulo 1 de ese nivel; los niveles anteriores quedan consultables.*
- **US-03 Dashboard.** Como usuario quiero ver mi % global y el % de cada nivel al entrar. *AC: una sola consulta (`my_module_progress`); % global calculado desde mi nivel de inicio (BR-6).*
- **US-04 Vista de nivel.** Como usuario quiero ver los módulos de un nivel con su estado (bloqueado / disponible / completado) y su %. *AC: los bloqueados muestran candado y no son navegables; se indica qué falta para desbloquear.*
- **US-05 Bloqueo lineal.** Como usuario no puedo abrir el módulo N+1 hasta completar el N al 100 %. *AC: navegar por URL directa a un módulo bloqueado redirige a la vista de nivel con aviso.*
- **US-06 Lección + PDF.** Como usuario quiero leer la lección en pantalla y descargar su PDF de práctica. *AC: render del Markdown; botón de descarga con el PDF correcto; funciona en móvil.*
- **US-07 Marcar como leída.** Como usuario quiero marcar/desmarcar una lección como leída y ver los porcentajes actualizarse al instante. *AC: acción idempotente (upsert/delete); UI optimista; si al desmarcar un módulo deja de estar al 100 %, los módulos posteriores vuelven a bloquearse (BR-5).*
- **US-08 Repaso de módulo.** Como usuario, al final de cada módulo tengo un PDF de Repaso General que también debo marcar como completado para desbloquear el siguiente módulo. *AC: el repaso es una lección tipo `review`; cuenta en el % igual que las demás.*
- **US-09 Continuar donde lo dejé.** Como usuario quiero un botón "Continuar" que me lleve a mi primera lección incompleta del itinerario. *AC: se deriva del mismo resultado de progreso, sin estado extra.*
- **US-10 Checkpoint de nivel.** Como usuario, al completar el último módulo de un nivel veo el desbloqueo del nivel siguiente claramente celebrado en la UI. *AC: transición A2→B1 etc. visible en dashboard.*

## 5. Interfaz (React)

### Rutas

| Ruta | Vista | Contenido |
|------|-------|-----------|
| `/login` | AuthPage | Login/registro (Supabase Auth) |
| `/onboarding` | LevelSelectPage | Elección de nivel inicial (solo primera vez) |
| `/app` | DashboardPage | % global, tarjetas de nivel con %, botón "Continuar" |
| `/app/level/:code` | LevelPage | Lista de módulos con estado (candado/%) |
| `/app/module/:id` | ModulePage | Lista de lecciones con tipo, check de completada y fila de repaso |
| `/app/lesson/:id` | LessonPage | Markdown de la lección, botón de descarga del PDF, botón "Marcar como leída", navegación anterior/siguiente |

### Componentes y estado

- Componentes: `ProgressBar`, `LevelCard`, `ModuleCard` (con `LockBadge`), `LessonRow`, `PdfDownloadButton`, `MarkCompleteButton`.
- Datos: `supabase-js` + un hook `useProgress()` que hace **una** consulta a `my_module_progress` y expone `{modules, percentByModule, percentByLevel, globalPercent, isUnlocked(moduleId), nextLesson}` mediante la función pura de §3.4 (testeable sin red).
- Contenido de lección: consulta puntual a `lessons` por id.

## 6. Decisiones cerradas (2026-07-16)

1. **Nombre:** Amor en Inglés (definitivo).
2. **Auth:** email + contraseña (Supabase Auth).
3. **PDFs:** no existen; se autoran como parte del proyecto (ver §7). Son el corazón del producto: prioridad máxima de calidad.
4. **Desmarcar lecciones:** permitido; puede re-bloquear módulos posteriores (BR-5 confirmada).
5. **Bucket público en lectura:** cualquiera que tenga el enlace directo puede descargar un PDF sin iniciar sesión. Se acepta en v1 porque el material no es dato personal y la app solo muestra los enlaces a usuarios logueados; si algún día el contenido es de pago, se cambia a bucket privado con enlaces firmados (cambio menor, solo afecta a cómo se obtiene la URL).

## 7. Producción de los PDFs (workstream de contenido)

Los ~155 PDFs se crean dentro del proyecto y son el entregable más importante.

- **Fuente en el repo:** un HTML por PDF en `content/pdfs/src/<nivel>/<módulo>/`, con una hoja de estilos de impresión compartida (`worksheet.css`) que define la plantilla única: cabecera (nivel · módulo · lección), instrucciones por ejercicio, numeración de ítems, espacio real para escribir a mano y answer key en la última página.
- **Render:** un único script `scripts/build-pdfs.mjs` que imprime cada HTML a PDF con el Chrome del sistema en modo headless. Sin dependencias nuevas; la fuente es revisable en el navegador antes de renderizar.
- **Estándar de calidad:** cada PDF implementa exactamente lo descrito en [docs/curriculum.md](../docs/curriculum.md): 3–4 tipos de ejercicio, 20–30 ítems, formatos calcados de Cambridge del nivel (A2 Key / PET / FCE), answer key completa; en Writing, modelo de respuesta + checklist en lugar de key cerrada.
- **Fases:** ① piloto con A1-M1 (5 PDFs) para aprobar plantilla, tipografía y nivel de exigencia → ② producción por módulos siguiendo el orden del itinerario (A1 completo → A2 → B1 → B2), subiendo cada lote al bucket `lesson-pdfs` y sembrando `lessons.pdf_path`.
