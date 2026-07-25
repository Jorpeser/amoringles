# Extend lesson teaching content to B2 (final level)

## Why

`lesson-teaching-content` está cumplida para A1–B1 (113/113). Las 42 lecciones de B2 son las últimas sin contenido. Con este cambio, las 155 lecciones del curso quedan completas.

## What Changes

- Redactar el contenido de las 42 lecciones de B2 (7 módulos), cada una con su worksheet delante, aplicando las políticas B2 del spec:
  - **Traducción solo en matices difíciles** (los ejemplos van sin traducción por defecto).
  - **IPA** en headwords de vocabulario; **Matices y registro** en gramática.
  - **Sin referencias a la clave de respuestas**: los worksheets B2 no llevan clave (decisión del usuario en `extend-lesson-pdfs-to-b2`), así que las lecciones no pueden decir "corrige con la clave" — en su lugar, orientan a la auto-verificación (releer el criterio de la lección, verificar contra el texto, etc.).
- Sincronizar a `lessons.content_md` (ids 114–155) y verificar el render.

## Impact

- Affected specs: `lesson-teaching-content` (MODIFIED: requisito principal — capability completa para los 4 niveles).
- Affected code: solo `content/lessons/b2/**`.
