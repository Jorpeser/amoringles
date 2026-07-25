## Context

A1 (35 lessons) already ships full worksheets through a working pipeline: author HTML in `content/pdfs/src/<level>/<module>/`, render with `scripts/build-pdfs.mjs` (system Chrome headless, no puppeteer), upload with `app/scripts/upload-pdfs.mjs` (raw `fetch` to the Storage REST API — `@supabase/storage-js`'s client `.upload()` 403s on this project even with a wide-open RLS policy, and `x-upsert: true` 403s too), then link `lessons.pdf_path` with a generated SQL script run via `npx supabase db query --db-url <pooler-url> -f file.sql`. A2 needs the same pipeline run again, with 36 new worksheets.

## Goals / Non-Goals

**Goals:**
- Reuse the exact A1 pipeline unchanged — same CSS template, same render/upload/link scripts (parameterized for A2 instead of hardcoded to A1).
- A2 worksheets hit the same quality bar as A1: real Cambridge-format exercises, verified answer keys, verified crossword grids (no more "clue list mislabeled as crossword").
- Module 6's review doubles as an A2 Key (KET)-style checkpoint covering the whole level, matching A1's pattern.

**Non-Goals:**
- No schema or app code changes — `lessons.pdf_path` and the Storage bucket already exist and the app already renders whatever is set there.
- No `content_md` authoring — stays `null` ("Contenido próximamente"), same as A1 today; out of scope for this change.
- No fix to the underlying `@supabase/storage-js` upload bug itself — just keep working around it as A1 did.

## Decisions

- **Generalize `scripts/link-a1-pdfs.mjs` → `scripts/link-lesson-pdfs.mjs <level-code>`** instead of writing a second near-duplicate script, since the only thing that changes is which level of `content/curriculum.mjs` to walk and where the running lesson-id offset starts. Alternative considered: copy-paste a `link-a2-pdfs.mjs` — rejected, it's the same logic with one parameter.
- **Reuse `app/scripts/upload-pdfs.mjs` as-is** — it already walks the whole `content/pdfs/dist` tree recursively, so it uploads any new A2 files automatically without modification.
- **Keep worksheets as static HTML+CSS, not a templating engine** — 36 more files by hand, same as A1's 30; still cheaper than standing up a template system for one-time content authoring.

## Risks / Trade-offs

- [Answer-key mistakes are easy to introduce at this volume — A1 had 3 real errors caught only by rereading the rendered PDFs, not by generation.] → Mitigation: reread every generated PDF's answer key against its own exercise text before treating a module as done, same as A1's fix pass.
- [Crossword grids are the highest-error exercise type (letter-by-letter grid math).] → Mitigation: hand-verify each crossword's letter intersections before writing the HTML grid, same method used for A1's three crosswords.
- [`lessons.pdf_path` linking depends on file-order-matches-curriculum-order between `content/curriculum.mjs` and the sorted PDF filenames per module — silent mis-link if they drift.] → Mitigation: the link script asserts `files.length === mod.lessons.length` per module and throws on mismatch before writing any SQL.

## Open Questions

None — this is a straight continuation of the A1 pattern with no new unknowns.
