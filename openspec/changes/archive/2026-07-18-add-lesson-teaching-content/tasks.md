## 1. Infraestructura + piloto (gate de usuario)

- [x] 1.1 Añadir render Markdown real a `LessonPage.tsx`: `react-markdown` + `remark-gfm` + `@tailwindcss/typography` (clase `prose`).
- [x] 1.2 Crear `scripts/sync-lesson-content.mjs <NIVEL> <out-dir>`: empareja `content/lessons/<nivel>/**` con lesson ids (misma lógica de offset que `link-lesson-pdfs.mjs`) y emite un `.sql` por lección con dollar-quoting (el pooler rechaza multi-sentencia y los updates ocupan varias líneas, así que se aplican con `-f` uno a uno).
- [x] 1.3 Redactar la lección piloto: A1 M1 `01-grammar-to-be.md` (plantilla grammar completa, exhaustiva, todo traducido).
- [x] 1.4 Sincronizar el piloto, verificar el render en el navegador con la cuenta de prueba, y **enseñárselo al usuario para aprobación antes de redactar el resto**. (Aprobado por el usuario: "Está genial, adelante con todas las lecciones".)

## 2. Contenido A1 — Módulo 1 (5 lecciones)

- [x] 2.1 Redactar las 4 lecciones de contenido del módulo 1 (la primera es el piloto de la tarea 1.3).
- [x] 2.2 Redactar la lección de repaso del módulo 1.

## 3. Contenido A1 — Módulo 2 (6 lecciones)

- [x] 3.1 Redactar las 5 lecciones de contenido del módulo 2.
- [x] 3.2 Redactar la lección de repaso del módulo 2.

## 4. Contenido A1 — Módulo 3 (6 lecciones)

- [x] 4.1 Redactar las 5 lecciones de contenido del módulo 3.
- [x] 4.2 Redactar la lección de repaso del módulo 3.

## 5. Contenido A1 — Módulo 4 (6 lecciones)

- [x] 5.1 Redactar las 5 lecciones de contenido del módulo 4.
- [x] 5.2 Redactar la lección de repaso del módulo 4.

## 6. Contenido A1 — Módulo 5 (6 lecciones)

- [x] 6.1 Redactar las 5 lecciones de contenido del módulo 5.
- [x] 6.2 Redactar la lección de repaso del módulo 5.

## 7. Contenido A1 — Módulo 6 (6 lecciones, incluye Checkpoint)

- [x] 7.1 Redactar las 5 lecciones de contenido del módulo 6.
- [x] 7.2 Redactar la lección de repaso/Checkpoint del módulo 6.

## 8. Sincronizar y verificar

- [x] 8.1 Ejecutar `sync-lesson-content.mjs A1` (35 updates, en lotes de 18+17 por el timeout del pooler; verificado en DB: 35/35 con contenido, media ~4.470 caracteres).
- [x] 8.2 Verificar en el navegador varias lecciones de tipos distintos: tablas renderizadas, ❌/✅ legibles, traducciones presentes, cierre hacia el PDF. (Verificadas grammar del piloto, vocabulary M2.3 y review M1.5; la progresión lineal redirige correctamente las lecciones bloqueadas.)
- [x] 8.3 Repaso de calidad: hecho proactivamente durante la redacción — cada lección se escribió con su worksheet delante (extraído y leído antes de redactar cada módulo), verificando que los ejemplos usan solo lenguaje ya enseñado (o glosado) y que las tablas de forma están completas; barrido final sin artefactos de borrador (grep TODO/notas: limpio).
