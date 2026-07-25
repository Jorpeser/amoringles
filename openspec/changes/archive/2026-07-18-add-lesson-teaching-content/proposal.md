# Add lesson teaching content (capability + A1)

## Why

Las 155 lecciones de Amor en Inglés tienen worksheet PDF pero `lessons.content_md` está vacío: la página de lección muestra "Contenido próximamente". El contenido didáctico —la explicación que permite a un castellanoparlante aprender de forma autodidacta antes de practicar con el PDF— es la parte de mayor valor pedagógico de la aplicación y no existe todavía, ni existe una capability que lo defina.

## What Changes

- Nueva capability `lesson-teaching-content`: contenido de enseñanza en castellano para cada lección, con plantilla obligatoria por tipo de lección (grammar/vocabulary/reading/writing/review), enfoque contrastivo español→inglés, política de traducción gradual por nivel y pronunciación en las lecciones de vocabulario.
- La app pasa a renderizar `content_md` como Markdown real (GFM: tablas, encabezados) en `LessonPage`, en lugar de texto plano.
- El contenido vive en el repo (`content/lessons/<nivel>/<módulo>/<nn>-slug.md`, espejo de la estructura de los PDFs) y se sincroniza a `lessons.content_md` con un script.
- Este cambio cubre la infraestructura + el contenido completo de A1 (35 lecciones), empezando por una lección piloto que el usuario revisa antes de redactar el resto. A2, B1 y B2 llegarán en cambios posteriores (`extend-lesson-teaching-content-to-*`), como se hizo con los PDFs.

## Impact

- Affected specs: `lesson-teaching-content` (nueva).
- Affected code: `app/src/pages/LessonPage.tsx` (render Markdown), `app/package.json` (react-markdown, remark-gfm, @tailwindcss/typography), nuevo `scripts/sync-lesson-content.mjs`, nuevo árbol `content/lessons/`.
- Decisiones ya aprobadas por el usuario: profundidad exhaustiva (~900–1.400 palabras/lección), traducción gradual por nivel, pronunciación aproximada en A1–A2 + IPA desde B1.
