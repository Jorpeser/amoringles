## 1. Module 1 — Advanced Narrative (6 worksheets, exercises only)

- [x] 1.1 Author 5 content worksheets (narrative tenses, used to/would, storytelling vocab, FCE Part 5 reading, story writing).
- [x] 1.2 Author the module review worksheet.

## 2. Module 2 — Degrees of Certainty (6 worksheets, exercises only)

- [x] 2.1 Author 5 content worksheets (future perfect/continuous, past speculation modals, science/society vocab, inference reading, speculative essay).
- [x] 2.2 Author the module review worksheet.

## 3. Module 3 — Full Conditionals (6 worksheets, exercises only)

- [x] 3.1 Author 5 content worksheets (third conditional, mixed conditionals + wish/if only, regret vocab, key word transformations, opinion essay).
- [x] 3.2 Author the module review worksheet.

## 4. Module 4 — Advanced Passive & Causative (6 worksheets, exercises only)

- [x] 4.1 Author 5 content worksheets (passive all tenses, impersonal passive + advanced causative, news/services vocab, formal-register reading, formal report writing).
- [x] 4.2 Author the module review worksheet.

## 5. Module 5 — Advanced Reporting (6 worksheets, exercises only)

- [x] 5.1 Author 5 content worksheets (reporting verb + -ing patterns, reporting verb + prep + -ing patterns, debate vocab, debate/opinion reading, discursive essay).
- [x] 5.2 Author the module review worksheet.

## 6. Module 6 — Lexical Precision (6 worksheets, exercises only)

- [x] 6.1 Author 5 content worksheets (word formation, collocations/phrasal verbs, FCE Use of English Parts 1-2 battery, precision-vocabulary reading, review writing).
- [x] 6.2 Author the module review worksheet. (Caught and fixed two real design errors while authoring: a word-family table asking for noun/verb forms that don't naturally exist, and a collocation set with overlapping valid answers — both fixed by choosing cleaner, less ambiguous word sets.)

## 7. Module 7 — Exam Writing Mastery (6 worksheets + Checkpoint, exercises only)

- [x] 7.1 Author 5 content worksheets (non-defining relatives, inversion, integrated B2 vocab review, FCE-length reading, guided FCE writing task choice).
- [x] 7.2 Author the module review worksheet as the full B2 Checkpoint (FCE-style), sampling grammar/vocabulary from all 7 B2 modules.

## 8. Render, ship, verify

- [x] 8.1 Render all 42 new HTML sources to PDF with `node scripts/build-pdfs.mjs` (single run only — do not overlap concurrent runs, which previously caused Chrome to serve a stale cached copy of a just-edited source). Also fixed a new issue this batch: Chrome auto-updated to 150.x and now lingers after writing the PDF instead of exiting, hanging `execFileSync`; the script now uses a timeout + checks the output file was written instead of waiting on process exit, and accepts an optional level filter (`node scripts/build-pdfs.mjs b2`) so re-renders don't redo all 155 files.
- [x] 8.2 Reread every exercise (not a printed key — there isn't one) to confirm each gap/question has exactly one unambiguous correct answer.
- [x] 8.3 Upload the 42 new PDFs via `node --env-file=.env.local app/scripts/upload-pdfs.mjs`.
- [x] 8.4 Generate and run the B2 `lessons.pdf_path` linking SQL via `scripts/link-lesson-pdfs.mjs B2` + `npx supabase db query --db-url <pooler-url> "<statement>"` (the pooler's transaction-mode PgBouncer rejects multi-statement files, so each of the 42 updates ran as its own query, split into two batches of 21 to stay under the 2-minute tool timeout).
- [x] 8.5 Spot-check: confirm a B2 PDF resolves at its public Storage URL and genuinely has no answer-key section. Confirmed via `curl -I` (200, correct byte count) on the Module 7 Checkpoint, and by rereading its rendered PDF (no answer-key div, all exercises verified single-answer).
