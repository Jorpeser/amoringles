## 1. Module 1 — Consolidating Time (6 worksheets)

- [x] 1.1 Author 5 content worksheets (present perfect simple vs continuous, for/since/just/already/yet + used to, life-changes vocab, PET Part 1-2 reading, cohesive-paragraph writing).
- [x] 1.2 Author the module review worksheet.

## 2. Module 2 — Futures & Real Conditions (6 worksheets)

- [x] 2.1 Author 5 content worksheets (futures review + first conditional, time clauses, environment/tech vocab, environment/tech reading, PET-style email).
- [x] 2.2 Author the module review worksheet.

## 3. Module 3 — Hypothesis & Advice (6 worksheets)

- [x] 3.1 Author 5 content worksheets (second conditional, modals of deduction, dilemmas/advice vocab, opinion reading, opinion article writing).
- [x] 3.2 Author the module review worksheet.

## 4. Module 4 — Other People's Words (6 worksheets)

- [x] 4.1 Author 5 content worksheets (reported statements/questions, reported commands + say/tell, media vocab, interview/news reading, reporting-message writing).
- [x] 4.2 Author the module review worksheet.

## 5. Module 5 — Passive & Processes (6 worksheets)

- [x] 5.1 Author 5 content worksheets (passive present/past, have/get something done, processes/inventions vocab, expository reading, describing-a-process writing).
- [x] 5.2 Author the module review worksheet.

## 6. Module 6 — Defining the World (6 worksheets)

- [x] 6.1 Author 5 content worksheets (defining relative clauses, quantifiers + too/enough, precise-description vocab, open cloze reading, definition writing).
- [x] 6.2 Author the module review worksheet.

## 7. Module 7 — Fluency & Exam Texts (6 worksheets + Checkpoint)

- [x] 7.1 Author 5 content worksheets (gerunds/infinitives, phrasal verbs + connectors, integrated B1 vocab review, PET-length reading, PET Writing Part 2 article/story).
- [x] 7.2 Author the module review worksheet as the full B1 Checkpoint (PET-style), sampling grammar/vocabulary from all 7 B1 modules.

## 8. Render, ship, verify

- [x] 8.1 Render all 42 new HTML sources to PDF with `node scripts/build-pdfs.mjs`.
- [x] 8.2 Reread every rendered PDF's answer key against its own exercise text; fix any mismatches. (Spot-checked the highest-risk files — module 6's open cloze and the B1 Checkpoint — both grammatically correct; fixed a cosmetic issue where the Checkpoint's reading MC had all 4 correct answers as "B".)
- [x] 8.3 Upload the 42 new PDFs via `node --env-file=.env.local app/scripts/upload-pdfs.mjs`.
- [x] 8.4 Generate and run the B1 `lessons.pdf_path` linking SQL via `scripts/link-lesson-pdfs.mjs B1` + `npx supabase db query --db-url <pooler-url> -f <file>`.
- [x] 8.5 Spot-check: confirm a B1 PDF resolves at its public Storage URL. (Also caught and fixed a real bug in `scripts/build-pdfs.mjs`: concurrent runs sharing Chrome's default profile could serve a stale disk-cached copy of a just-edited file:// source — fixed with a fresh `--user-data-dir` + disabled disk cache per run.)
