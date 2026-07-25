## Context

A1 and A2 both went through the same pipeline: author HTML in `content/pdfs/src/<level>/<module>/`, render with `scripts/build-pdfs.mjs`, upload with `app/scripts/upload-pdfs.mjs` (raw `fetch`, no `x-upsert`), link with `scripts/link-lesson-pdfs.mjs <LEVEL>` + `npx supabase db query --db-url <pooler-url> -f file.sql`. B1's curriculum detail and DB lesson rows (42, ids 72-113) now exist too, so this change is purely the worksheet-authoring + ship pass, reusing the pipeline unchanged.

## Goals / Non-Goals

**Goals:**
- Reuse the exact A1/A2 pipeline, unchanged.
- Step the exercise formats up to PET level where the curriculum calls for it: open cloze (no multiple-choice options, unlike A1/A2's A2 Key-style 3-option cloze), longer readings (PET Part 3-4 length), ~90-100 word writing tasks, reported-speech and passive-voice transformation drills.
- Same quality bar as A2: verify every crossword grid and every cloze/MC answer against its own exercise text before treating a worksheet as done — this caught 3 real errors in A1 and 0 in A2 (because it was done proactively during authoring, not after).

**Non-Goals:**
- No schema or app changes.
- No `content_md` authoring.
- No B2 work (separate future change, once B2's curriculum gets the same lesson-level detail treatment B1 just got).

## Decisions

- **Open cloze format for B1 reading practice (module 6)**: unlike A1/A2's 3-option MC cloze, PET's Reading & Use of English includes a "no options, fill the gap yourself" open cloze. Module 6's reading worksheet uses this format specifically to match `docs/curriculum.md`'s spec for that lesson, giving learners exposure to both cloze styles across the level.
- **Reuse `scripts/insert-level-lessons.mjs` pattern for any future level** (already generalized while seeding B1's 42 lesson rows, ahead of this change) — not re-litigated here, just noted as already-available tooling.

## Risks / Trade-offs

- [Open cloze (no options) is harder to write an unambiguous single answer for than 3-option MC — any grammatically valid synonym could seem "wrong" if the key only lists one word.] → Mitigation: keep the answer key permissive where more than one word is genuinely correct (e.g. accept both "because" and "since" if the gap allows either), stating so explicitly in the key.
- [PET-level grammar (reported speech, passive, second conditional) has more moving parts per sentence than A1/A2 grammar, raising the chance of a subtle key error like A1's.] → Mitigation: same proactive re-verification pass used for A2's checkpoint (re-derive the correct answer independently while writing the key, not just while writing the exercise).

## Open Questions

None.
