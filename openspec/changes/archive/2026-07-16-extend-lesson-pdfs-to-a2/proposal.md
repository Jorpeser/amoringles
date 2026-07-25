## Why

A1's 35 lessons already have real, printable Cambridge-style practice PDFs, live in Supabase Storage and linked via `lessons.pdf_path` — that's the pilot the user approved. A2 (6 modules, 36 lessons) is seeded with titles/positions but has no worksheets yet, so every A2 lesson currently shows "Contenido próximamente" with nothing to download. This is the first change tracked through OpenSpec; it also establishes the `lesson-practice-pdfs` capability spec that A1's (already-shipped) work implicitly satisfies, so future levels (B1/B2) have a spec to extend against.

## What Changes

- Author 36 A2 worksheet HTML sources (`content/pdfs/src/a2/m1..m6/`) reusing the shared `worksheet.css` template and the exercise conventions from A1 (matching/gap-fill/reading/writing, verified crosswords where used).
- The last module's review is a KET-style (A2 Key) checkpoint covering the whole level, same pattern as A1's Checkpoint.
- Render all 36 to PDF via the existing `scripts/build-pdfs.mjs` (no changes to the renderer needed).
- Upload the rendered PDFs to the real `lesson-pdfs` Storage bucket and set `lessons.pdf_path` for all 36 A2 lesson rows (same process as A1: raw `fetch` to the Storage REST API, then `supabase db query` against the pooler connection).
- Add the `lesson-practice-pdfs` capability spec, written to already describe A1's shipped behavior plus A2's new coverage (no behavior actually changes for A1 — this is spec catch-up, not a regression).

## Capabilities

### New Capabilities
- `lesson-practice-pdfs`: every content lesson has a downloadable, Cambridge-style PDF worksheet with an answer key; each module ends with a general-review PDF; each level's final module review is also a Cambridge-style checkpoint covering the whole level. (First OpenSpec-tracked capability — codifies what A1 already ships and extends coverage to A2.)

### Modified Capabilities
(none — no existing OpenSpec capability specs yet)

## Impact

- New files only under `content/pdfs/src/a2/**` and `content/pdfs/dist/a2/**` (generated).
- Supabase: 36 new objects in the `lesson-pdfs` Storage bucket; `UPDATE lessons.pdf_path` for the 36 A2 lesson rows (ids 36-71, per `scripts/link-a1-pdfs.mjs`'s sibling script for A2).
- No schema migrations, no app code changes — the React app already renders whatever `pdf_path` is set.
