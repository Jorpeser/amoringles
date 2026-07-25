# Extend lesson teaching content to A2

## Why

La capability `lesson-teaching-content` quedó cumplida para A1 (35/35). Las 36 lecciones de A2 siguen sin contenido didáctico — muestran "Contenido próximamente" pese a tener ya su worksheet PDF.

## What Changes

- Redactar el contenido de las 36 lecciones de A2 (6 módulos) siguiendo la plantilla y requisitos existentes de `lesson-teaching-content`: exhaustivo, en castellano, contrastivo, cada lección con su worksheet delante, ejemplos solo con lenguaje ya enseñado (todo el A1 + lo acumulado de A2).
- Política de traducción para A2 (ya definida en el spec): todos los ejemplos traducidos, como en A1. Pronunciación: aproximaciones legibles (IPA empieza en B1).
- Sincronizar a `lessons.content_md` (ids 36–71) con el pipeline existente y verificar el render.
- La infraestructura no cambia. Se actualiza el Purpose del spec al archivar.

## Impact

- Affected specs: `lesson-teaching-content` (MODIFIED: requisito principal, para registrar el alcance A2 — el comportamiento no cambia).
- Affected code: solo `content/lessons/a2/**` (nuevo contenido) — sin cambios de app ni scripts.
