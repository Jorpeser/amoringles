## Why

B2's curriculum now has full lesson-level detail (7 modules × 6 lessons = 42 lessons, seeded in the DB as module ids 20-26 / lesson ids 114-155), following the same design pass A1/A2/B1 already went through. The user also explicitly asked for a format change starting with this batch: worksheet PDFs should contain **only the exercises**, with no embedded answer key, going forward. A1/A2/B1's 113 already-shipped PDFs keep their existing answer keys unchanged — this isn't a retroactive rewrite, it's a policy change for newly authored content.

## What Changes

- Author 42 B2 worksheet HTML sources (`content/pdfs/src/b2/m1..m7/`), reusing the shared `worksheet.css` and exercise conventions, stepped up to FCE (B2 First) formats: narrative tenses, third/mixed conditionals, advanced passive/causative, reporting-verb patterns, word formation, non-defining relatives, inversion.
- **New for this change and all future levels: no answer-key section in the PDF.** Every worksheet ends after the last exercise — no "Answer Key" div, no model answers, no self-check checklist.
- The last module's review is an FCE-style checkpoint covering the whole level (exercises only, same as every other B2 worksheet).
- Render, upload, and link all 42 the same way as A1/A2/B1 (`scripts/build-pdfs.mjs`, `app/scripts/upload-pdfs.mjs`, `scripts/link-lesson-pdfs.mjs B2`).

## Capabilities

### New Capabilities
(none)

### Modified Capabilities
- `lesson-practice-pdfs`: reverses the "Worksheet includes an answer key" requirement. From this change forward, worksheets SHALL NOT include an answer key, model answer, or self-check checklist — exercises only. A1/A2/B1's existing PDFs are unaffected (not regenerated); this governs newly authored worksheets from B2 onward.

## Impact

- New files only under `content/pdfs/src/b2/**` and `content/pdfs/dist/b2/**` (generated).
- Supabase: 42 new objects in the `lesson-pdfs` Storage bucket; `UPDATE lessons.pdf_path` for the 42 B2 lesson rows (ids 114-155).
- `docs/curriculum.md` and `content/curriculum.mjs` already updated with B2's lesson-level detail (this change's prerequisite).
- No schema migrations, no app code changes — the lesson page already just renders whatever `pdf_path` points to; it has no awareness of whether a PDF contains an answer key.
