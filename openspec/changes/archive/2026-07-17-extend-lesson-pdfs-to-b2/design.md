## Context

A1, A2, and B1 (113 lessons total) all shipped through the same pipeline, each worksheet ending in an "Answer Key" section (or model answer + checklist for writing tasks). The user has now asked, explicitly, for a change: newly generated worksheets should contain exercises only, no embedded answers. B2's curriculum detail and 42 DB lesson rows already exist (ids 114-155); this change authors the worksheets themselves under the new format.

## Goals / Non-Goals

**Goals:**
- Reuse the exact A1/A2/B1 authoring/render/upload/link pipeline, unchanged mechanically.
- Drop the `<div class="answer-key">...</div>` block from every new worksheet — the PDF ends right after the last exercise.
- Keep exercise design rigor identical to previous levels even without printing the key: every gap/question still needs one clear, unambiguous intended answer — I just don't render it. The verification step changes from "reread the printed key against the exercises" to "reread each exercise and confirm it has exactly one correct answer", done mentally/in the source rather than against a rendered key.
- Step exercises up to FCE format: narrative tenses, mixed/third conditionals, advanced passive/causative, reporting-verb + preposition/gerund patterns, word formation, non-defining relatives, inversion.

**Non-Goals:**
- No retroactive change to A1/A2/B1's 113 already-shipped PDFs — they keep their answer keys.
- No schema or app code changes. `lessons.pdf_path` and the app's PDF download link are format-agnostic; nothing about the app needs to know whether a given PDF has a key or not.
- No separate "teacher's answer key" file introduced — the user asked for exercises-only, not a split into two files per lesson. If a separate teacher key is wanted later, that's a new, distinct proposal.

## Decisions

- **Just omit the answer-key block, don't add a flag/config for it.** Every worksheet from this change forward has no key; there's no per-lesson toggle to build or maintain. If a future need arises to bring keys back selectively, that's a new decision made when that need is real, not a speculative switch built now.
- **`worksheet.css`'s `.answer-key` rules stay in the shared stylesheet, untouched.** A1/A2/B1 source HTML still reference that class and get re-rendered from the same `worksheet.css`; removing the CSS would break their answer-key styling. B2's HTML simply never uses the class — dead-but-still-needed-elsewhere CSS, not dead code.
- **Verification changes shape, not rigor.** Previously I re-read *the rendered PDF's key* against its exercises (which is how 3 real A1 errors were caught). Without a key to render, I instead re-derive the correct answer for each gap while reading the exercise text itself, catching the same class of ambiguity (e.g. two grammatically valid options for one blank) before ever generating the PDF.

## Risks / Trade-offs

- [Without a printed key, a subtle ambiguous-gap error (like A1's `have`/`'ve` cloze mistake) is harder to catch after the fact, since there's no key text to cross-check against.] → Mitigation: apply the "does this gap have exactly one grammatically correct fill" check while writing each exercise, not as a separate pass — same discipline the B1 Checkpoint's cloze already used successfully (0 errors found there vs A1's 3).
- [A student working alone has no way to self-correct.] → Mitigation: this is the user's explicit, informed choice for this batch; noted here for the record, not a mistake to fix.

## Open Questions

None.
