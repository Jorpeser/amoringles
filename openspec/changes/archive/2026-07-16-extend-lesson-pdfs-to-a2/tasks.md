## 1. Tooling

- [x] 1.1 Generalize `scripts/link-a1-pdfs.mjs` into `scripts/link-lesson-pdfs.mjs <level-code>`, parameterized on level so it works for A2 (and future levels) without copy-pasting the script.

## 2. Module 1 — Talking About the Past (6 worksheets)

- [x] 2.1 Author 5 content worksheets (past simple regular+irregular, did-questions, life-stages vocab, biography reading, mini-biography writing).
- [x] 2.2 Author the module review worksheet.

## 3. Module 2 — Describing & Comparing (6 worksheets)

- [x] 3.1 Author 5 content worksheets (comparatives, superlatives+as...as, geography vocab, cities reading, comparison writing).
- [x] 3.2 Author the module review worksheet.

## 4. Module 3 — Plans & Futures (6 worksheets)

- [x] 4.1 Author 5 content worksheets (going to, will/won't, travel vocab, travel-website reading, planning email writing).
- [x] 4.2 Author the module review worksheet.

## 5. Module 4 — Rules & Advice (6 worksheets)

- [x] 5.1 Author 5 content worksheets (must/have to, should, health vocab, signs/notices reading, advice-note writing).
- [x] 5.2 Author the module review worksheet.

## 6. Module 5 — Experiences (6 worksheets)

- [x] 6.1 Author 5 content worksheets (present perfect+ever/never, present perfect vs past simple, transport/tech vocab, experiences blog reading, informal email writing).
- [x] 6.2 Author the module review worksheet.

## 7. Module 6 — Connecting & Storytelling (6 worksheets + Checkpoint)

- [x] 7.1 Author 5 content worksheets (past continuous, connectors, feelings vocab, short-story reading, 3-picture story writing).
- [x] 7.2 Author the module review worksheet as the full A2 Checkpoint (KET-style), sampling grammar/vocabulary from all 6 A2 modules.

## 8. Render, ship, verify

- [x] 8.1 Render all 36 new HTML sources to PDF with `node scripts/build-pdfs.mjs`.
- [x] 8.2 Reread every rendered PDF's answer key against its own exercise text; fix any mismatches (A1 had 3 real errors caught only this way).
- [x] 8.3 Upload the 36 new PDFs via `node --env-file=.env.local app/scripts/upload-pdfs.mjs` (walks the whole dist tree, so A2-only files upload fine alongside already-uploaded A1 files).
- [x] 8.4 Generate and run the A2 `lessons.pdf_path` linking SQL via `scripts/link-lesson-pdfs.mjs A2` + `npx supabase db query --db-url <pooler-url> -f <file>`.
- [x] 8.5 Spot-check in the running app: open an A2 lesson, confirm the PDF download link resolves to a public, correct file. (Confirmed via curl on the public Storage URL; the app itself correctly locked A2 for the test account since A1 isn't 100% complete yet — bonus confirmation that BR-2/BR-3 linear unlock also gates A2.)
