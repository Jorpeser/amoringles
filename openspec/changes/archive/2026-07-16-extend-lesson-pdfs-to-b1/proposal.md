## Why

A1 (35 lessons) and A2 (36 lessons) are fully authored and shipped, both fulfilling the `lesson-practice-pdfs` capability. B1's curriculum only had a high-level, module-only description (no lesson-level breakdown) — it couldn't be authored yet. That gap is now closed: `docs/curriculum.md` and `content/curriculum.mjs` have been given full lesson-level detail for B1 (7 modules × 6 lessons = 42 lessons), and the 42 corresponding `lessons` rows have been inserted into the real Supabase DB (module ids 13-19, lesson ids 72-113). What's missing is the worksheets themselves.

## What Changes

- Author 42 B1 worksheet HTML sources (`content/pdfs/src/b1/m1..m7/`), same conventions as A1/A2 (shared `worksheet.css`, verified crosswords, answer keys, model answers for writing).
- B1 exercises step up to PET (B1 Preliminary) formats: PET Part 1-2 matching reading, open cloze (no options, unlike A1/A2's 3-option cloze), PET-style ~100-word emails/articles, reported-speech and passive transformations.
- The last module's review is a PET-style checkpoint covering the whole level, same pattern as A1's and A2's checkpoints.
- Render, upload, and link all 42 the same way as A1/A2 (`scripts/build-pdfs.mjs`, `app/scripts/upload-pdfs.mjs`, `scripts/link-lesson-pdfs.mjs B1`).

## Capabilities

### New Capabilities
(none)

### Modified Capabilities
- `lesson-practice-pdfs`: adds one new requirement — B1 introduces PET-style open cloze (fill-the-gap with no options), a worksheet format A1/A2 never needed since they only used 3-option MC cloze. Everything else about the capability (checkpoint format, answer keys, crosswords, review structure) was already anticipated by the existing spec and needs no change.

## Impact

- New files only under `content/pdfs/src/b1/**` and `content/pdfs/dist/b1/**` (generated).
- Supabase: 42 new objects in the `lesson-pdfs` Storage bucket; `UPDATE lessons.pdf_path` for the 42 B1 lesson rows (ids 72-113).
- `docs/curriculum.md` and `content/curriculum.mjs` already updated (this change's prerequisite, done directly, not through a spec delta since it's curriculum data, not app-behavior).
- No schema migrations, no app code changes.
