# lesson-teaching-content Specification

## Purpose
Defines the teaching content of every lesson: an exhaustive explanation in castellano (~900–1,400 words) stored in `lessons.content_md`, rendered as Markdown on the lesson page before the practice-PDF link. Content follows a per-type template (grammar/vocabulary/reading/writing/review), takes a Spanish-contrastive approach with typical Spanish-speaker errors, uses only previously taught language in examples, grades translations by level, and contains no on-screen exercises. Source of truth lives in `content/lessons/`, synced to the DB by `scripts/sync-lesson-content.mjs`. Fulfilled for all four levels of the course: A1 (35 lessons), A2 (36), B1 (42) and B2 (42) — 155/155 lessons. From B2 onward, worksheets have no answer key, so B2 lesson content offers self-verification guidance instead of directing learners to a printed key.
## Requirements
### Requirement: Every lesson has Spanish teaching content

Every lesson SHALL have teaching content stored in `lessons.content_md`, written in castellano for a self-taught Spanish speaker, rendered on the lesson page as real Markdown (headings, tables, bold, lists via GFM) before the practice-PDF download link. Target depth is exhaustive: roughly 900–1,400 words per lesson, equivalent to a textbook section plus the teacher's notes. This requirement is fulfilled for all four levels (A1, A2, B1 and B2 — 155/155 lessons). B2 lesson content additionally SHALL NOT direct the learner to a printed answer key, since B2 worksheets contain exercises only; self-verification guidance replaces key-checking advice.

#### Scenario: User opens a lesson with authored content

- **WHEN** a user opens an unlocked lesson whose `content_md` is set
- **THEN** the page renders the content as formatted Markdown (tables display as tables, headings as headings), followed by the "Descargar PDF de práctica" link

#### Scenario: B2 lesson closes toward its worksheet

- **WHEN** a B2 lesson's content directs the learner to the practice PDF
- **THEN** it does not mention checking answers against a printed key, and instead offers self-verification guidance where relevant

### Requirement: Content follows the per-type pedagogical template

Each lesson's content SHALL follow the template for its type. Grammar: qué vas a aprender (linking back to prior lessons), la forma (complete tables: affirmative/negative/interrogative, contractions, spelling rules), el uso (each use with 2–3 contextualised examples), contraste con el español with typical Spanish-speaker errors, matices y registro (B1+ only), resumen visual, and a closing pointer to the PDF. Vocabulary: semantic blocks (English — pronunciation — Spanish — example sentence), pronunciation guidance, collocations/chunks, false friends, the words integrated in a short context, resumen. Reading: context and level-appropriate strategy, pre-taught key vocabulary, concrete reading steps, what to check after (the text itself lives in the PDF). Writing: the text genre and its structure, a complete annotated model text, useful phrases by function, typical Spanish-speaker writing errors, a plan-write-revise process. Review: module map, summary tables per point, an MCER "Puedo…" checklist, and worksheet/Checkpoint advice.

#### Scenario: Grammar lesson content is authored

- **WHEN** a grammar lesson's content is written
- **THEN** it contains, in order: learning goal, complete form tables, uses with translated contextualised examples, a Spanish-contrast section with ❌/✅ typical errors, (B1+ only) register notes, a visual summary, and a closing pointer to the practice PDF

#### Scenario: Vocabulary lesson content is authored

- **WHEN** a vocabulary lesson's content is written
- **THEN** it presents words in semantic blocks with pronunciation and Spanish equivalents, covers collocations and false friends where they exist, and shows the words used together in a short context

### Requirement: Examples use only previously taught language

Examples in a lesson SHALL use only grammar and vocabulary taught in earlier lessons of the linear progression; any genuinely new word an example needs SHALL be glossed in parentheses at first use. Examples SHOULD deliberately recycle vocabulary from earlier modules as implicit spaced review.

#### Scenario: An example needs a word not yet taught

- **WHEN** an example sentence requires a word the learner has not yet seen in the progression
- **THEN** the word appears glossed in parentheses with its Spanish meaning at first use, or the example is rewritten to use already-taught language

### Requirement: Grammar lessons include a Spanish-contrastive error section

Every grammar lesson SHALL include a section of typical Spanish-speaker errors for that grammar point, presented as ❌ incorrect / ✅ correct pairs, each with a one-line explanation of why Spanish induces the error.

#### Scenario: Learner reads the contrast section

- **WHEN** a learner reaches the "contraste con el español" section of any grammar lesson
- **THEN** they find at least two ❌/✅ pairs specific to that grammar point, each explaining the Spanish-interference cause

### Requirement: Translation of examples is graded by level

English examples SHALL carry Spanish translations following the graded policy: in A1 and A2 lessons every example is translated; in B1 lessons only non-obvious examples are translated; in B2 lessons translation appears only for difficult nuances.

#### Scenario: A1 lesson example

- **WHEN** an example sentence appears in an A1 or A2 lesson
- **THEN** its Spanish translation appears with it

#### Scenario: B2 lesson example

- **WHEN** an example sentence appears in a B2 lesson
- **THEN** it carries no translation unless it illustrates a nuance a B2 learner would likely miss

### Requirement: Vocabulary lessons teach pronunciation

Vocabulary lessons SHALL include pronunciation guidance: in A1 and A2, readable approximations for Spanish speakers plus warnings for trap sounds that do not exist in Spanish; from B1 onward, IPA transcription is added for headwords.

#### Scenario: A1–A2 vocabulary lesson

- **WHEN** a vocabulary lesson at A1 or A2 presents a headword
- **THEN** it shows a Spanish-readable approximation of its pronunciation, and flags trap sounds where relevant

#### Scenario: B1+ vocabulary lesson

- **WHEN** a vocabulary lesson at B1 or B2 presents a headword
- **THEN** it shows the word's IPA transcription

### Requirement: Teaching content contains no on-screen exercises

Lesson content SHALL be expository only: no exercises, no questions with expected answers, no self-check quizzes on screen. All practice SHALL live exclusively in the lesson's PDF worksheet, and each lesson's content SHALL close by directing the learner to it.

#### Scenario: Learner reaches the end of a lesson's content

- **WHEN** a learner reads a lesson's teaching content to the end
- **THEN** they encounter no on-screen exercise anywhere in it, and the content closes by pointing them to the practice PDF

### Requirement: Repo Markdown files are the source of truth

Lesson content SHALL live in the repository as one Markdown file per lesson under `content/lessons/<level>/<module>/`, mirroring the PDF source tree structure, and SHALL be synced to `lessons.content_md` by an idempotent script; the repository version always wins.

#### Scenario: A lesson's content is edited in the repo

- **WHEN** a lesson's Markdown file is edited and the sync script runs for its level
- **THEN** that lesson's `content_md` in the database matches the repository file exactly

