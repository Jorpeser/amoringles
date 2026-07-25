# Design — lesson teaching content

## Context

La progresión estrictamente lineal de la app (BR-2/BR-3) da una garantía única: en cada lección sabemos exactamente qué gramática y vocabulario ha visto ya el alumno. El contenido didáctico explota esa garantía como principio de diseño central.

## Goals / Non-Goals

- **Goal**: que un castellanoparlante sin profesor pueda entender cada punto leyendo la lección en pantalla, y llegar al worksheet PDF con todo lo necesario para resolverlo.
- **Goal**: calidad de libro de texto + notas de profesor: exhaustivo (~900–1.400 palabras), contrastivo, con ejemplos verificados.
- **Non-goal**: ejercicios en pantalla (restricción central del producto: la práctica vive solo en el PDF).
- **Non-goal**: audio. La pronunciación se enseña por escrito (aproximaciones y, desde B1, IPA).

## Decisions

### Principios pedagógicos

1. **Enfoque contrastivo español→inglés.** Cada lección de gramática dedica una sección a los errores típicos del hispanohablante, con pares ❌/✅ y la explicación de por qué el español induce el error (❌ *She have* — en español la 3ª persona no se marca igual; ❌ *I have 25 years* — calco de "tengo 25 años"). Es la ventaja diferencial frente a un libro genérico.
2. **Solo lenguaje ya enseñado.** Los ejemplos de una lección usan exclusivamente gramática y vocabulario de lecciones anteriores; si un ejemplo necesita una palabra nueva, se glosa entre paréntesis en su primera aparición. Los ejemplos reciclan deliberadamente vocabulario de módulos anteriores (repaso espaciado implícito).
3. **Forma → Uso → Contraste.** Orden fijo de presentación gramatical: tablas de forma completas (afirmativa/negativa/interrogativa, contracciones, reglas ortográficas), después cada uso con 2–3 ejemplos contextualizados, después el contraste con el español.
4. **Traducción gradual por nivel** (decisión del usuario): A1–A2 todo ejemplo traducido; B1 solo lo no evidente; B2 solo matices difíciles. Inmersión progresiva.
5. **Pronunciación** (decisión del usuario): A1–A2 aproximaciones legibles para hispanohablantes + avisos de sonidos trampa (th, /h/ aspirada, vocales largas: *beach* vs *bitch*); desde B1 se añade IPA real.
6. **Sin ejercicios en pantalla.** El contenido es expositivo; cierra dirigiendo al PDF. Preguntas retóricas sí; ejercicios con respuesta, no.

### Plantillas por tipo (resumen; el detalle normativo va en el spec)

- **Grammar**: Qué vas a aprender → La forma → El uso → Contraste con el español / errores típicos → Matices y registro (B1+) → Resumen visual → Ahora practica.
- **Vocabulary**: bloques semánticos (EN — pronunciación — ES — ejemplo) → guía de pronunciación → colocaciones/chunks → false friends → palabras integradas en contexto → resumen.
- **Reading**: contexto y estrategia → vocabulario clave pre-enseñado → pasos de lectura → qué comprobar (el texto está en el PDF).
- **Writing**: género y estructura → texto modelo anotado → frases útiles por función → errores típicos al escribir → proceso planificar-escribir-revisar.
- **Review**: mapa del módulo → tablas-resumen → lista "Puedo…" (MCER) → consejos para el worksheet/Checkpoint.

### Técnica

- **Fuente de verdad en el repo**: `content/lessons/<nivel>/<módulo>/<nn>-slug.md`, espejo exacto de `content/pdfs/src/`. El emparejamiento archivo→lesson id reutiliza la lógica de orden de `link-lesson-pdfs.mjs` (posición dentro del nivel + offset del nivel).
- **Sincronización**: `scripts/sync-lesson-content.mjs <NIVEL>` genera `update lessons set content_md = $md$...$md$ where id = N;` (dollar-quoting para no escapar el Markdown) y se aplica por el pooler, una sentencia por query (el pooler rechaza multi-statement), en lotes para respetar el timeout de 2 minutos.
- **Render**: `react-markdown` + `remark-gfm` en `LessonPage`, estilado con `@tailwindcss/typography` (clase `prose`). Única dependencia nueva del cambio; justificada porque el contenido usa tablas y jerarquía real.
- **Pilot gate**: se redacta 1 lección piloto (A1 M1, grammar "to be") y se enseña al usuario en el navegador antes de redactar las otras 34. El contenido es la parte más crítica de la app; el formato se valida antes de escalar.

### Verificación (sin profesor que corrija)

Igual que en los worksheets B2 sin clave: la verificación es proactiva durante la redacción — cada ejemplo se comprueba contra el currículo acumulado (¿usa algo no enseñado aún?), cada tabla de forma se rellena completa (no "…"), cada traducción se relee como castellano natural. Tras sincronizar, se verifica en el navegador con la cuenta de prueba que el Markdown renderiza bien (tablas, ❌/✅, longitud).

## Risks / Trade-offs

- **Volumen**: ~155 × ~1.200 palabras ≈ 190k palabras. Mitigación: entrega por niveles con gate piloto, mismo patrón que los PDFs.
- **Deriva plantilla↔spec**: la plantilla se fija como requirements con scenarios verificables, no como guía informal.
- **`content_md` en DB podría divergir del repo**: el script de sync es idempotente (update completo por lección); el repo siempre gana.
