# Extend lesson teaching content to B1

## Why

`lesson-teaching-content` está cumplida para A1 y A2 (71/71). Las 42 lecciones de B1 siguen mostrando "Contenido próximamente".

## What Changes

- Redactar el contenido de las 42 lecciones de B1 (7 módulos), cada una con su worksheet delante, aplicando por primera vez las políticas de nivel B1 ya definidas en el spec:
  - **Traducción selectiva**: solo se traducen ejemplos no evidentes (fin del "todo traducido" de A1–A2).
  - **IPA real** en los headwords de las lecciones de vocabulario (sustituye a las aproximaciones).
  - **Matices y registro** como sección activa en las lecciones de gramática (plantilla B1+).
- Sincronizar a `lessons.content_md` (ids 72–113) y verificar el render.

## Impact

- Affected specs: `lesson-teaching-content` (MODIFIED: requisito principal, registro de alcance B1 — el comportamiento no cambia).
- Affected code: solo `content/lessons/b1/**` — sin cambios de app ni scripts.
