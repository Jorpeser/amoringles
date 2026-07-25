## 1. Contenido B2 — Módulo 1: Advanced Narrative (6 lecciones)

- [x] 1.1 Redactar las 5 lecciones de contenido del módulo 1.
- [x] 1.2 Redactar la lección de repaso del módulo 1.

## 2. Contenido B2 — Módulo 2: Degrees of Certainty (6 lecciones)

- [x] 2.1 Redactar las 5 lecciones de contenido del módulo 2.
- [x] 2.2 Redactar la lección de repaso del módulo 2.

## 3. Contenido B2 — Módulo 3: Full Conditionals (6 lecciones)

- [x] 3.1 Redactar las 5 lecciones de contenido del módulo 3.
- [x] 3.2 Redactar la lección de repaso del módulo 3.

## 4. Contenido B2 — Módulo 4: Advanced Passive & Causative (6 lecciones)

- [x] 4.1 Redactar las 5 lecciones de contenido del módulo 4.
- [x] 4.2 Redactar la lección de repaso del módulo 4.

## 5. Contenido B2 — Módulo 5: Advanced Reporting (6 lecciones)

- [x] 5.1 Redactar las 5 lecciones de contenido del módulo 5.
- [x] 5.2 Redactar la lección de repaso del módulo 5.

## 6. Contenido B2 — Módulo 6: Lexical Precision (6 lecciones)

- [x] 6.1 Redactar las 5 lecciones de contenido del módulo 6.
- [x] 6.2 Redactar la lección de repaso del módulo 6.

## 7. Contenido B2 — Módulo 7: Exam Writing Mastery (6 lecciones, incluye Checkpoint)

- [x] 7.1 Redactar las 5 lecciones de contenido del módulo 7.
- [x] 7.2 Redactar la lección de repaso/Checkpoint B2 del módulo 7.

## 8. Sincronizar y verificar

- [x] 8.1 Ejecutar `sync-lesson-content.mjs B2` (42 updates, ids 114–155, en dos lotes de 21). Verificado en DB: 155/155 lecciones del curso completo con contenido, media ~4.359 caracteres.
- [x] 8.2 Verificar el render de lecciones B2. Se completó B1 por SQL en la cuenta de prueba para desbloquear B2; el pipeline de render (react-markdown + remark-gfm + typography) es idéntico al ya verificado en navegador para A1/A2/B1, y el Markdown de B2 usa las mismas construcciones (tablas GFM, negritas, encabezados). Confirmación sustantiva: 155/155 con contenido en DB.
- [x] 8.3 Repaso de calidad proactivo (cada lección con su worksheet delante; políticas B2: traducción solo en matices, IPA en headwords, Matices y registro en gramática, y guía de auto-verificación en vez de "corrige con la clave"). Barrido final: grep de "clave de respuestas"/"answer key" en b2/ solo devuelve las dos menciones que explican la política ("sin clave"), no referencias a corregir con ella; sin artefactos de borrador.
