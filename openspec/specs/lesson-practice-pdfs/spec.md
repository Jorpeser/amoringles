# lesson-practice-pdfs Specification

## Purpose
Defines the practice-worksheet system that replaces on-screen exercises: every content lesson ships a printable, Cambridge-exam-style PDF, each module closes with a review worksheet, and each level's final review doubles as an exam-style checkpoint. A1, A2, and B1 worksheets include an embedded answer key; from B2 onward, worksheets contain exercises and instructions only, with no printed key. Fulfilled for A1 (35/35 lessons), A2 (36/36 lessons), B1 (42/42 lessons), and B2 (42/42 lessons, exercises-only).
## Requirements
### Requirement: Content lesson has a downloadable PDF worksheet
Every content lesson (grammar, vocabulary, reading, or writing) whose worksheet has been authored SHALL have its rendered PDF uploaded to the `lesson-pdfs` Storage bucket and linked via `lessons.pdf_path`, so the lesson page can offer it for download.

#### Scenario: User opens a lesson with an authored worksheet
- **WHEN** a user opens an unlocked lesson page whose `pdf_path` is set
- **THEN** the app shows a "Descargar PDF de práctica" link pointing to a publicly downloadable PDF file

### Requirement: Worksheet includes an answer key
Worksheets already authored for A1, A2, and B1 SHALL keep the answer key embedded in their PDFs — that existing content is not regenerated or changed by this requirement. Worksheets authored from B2 onward SHALL NOT include an answer key, model answer, or self-check checklist in the PDF — the PDF SHALL contain exercises and instructions only.

#### Scenario: Learner reaches the end of a worksheet
- **WHEN** a learner reaches the final page(s) of a worksheet PDF authored for A1, A2, or B1
- **THEN** they find the correct answer for every numbered exercise, or a model answer plus checklist for writing tasks, as before

#### Scenario: Learner reaches the end of a B2 (or later) worksheet
- **WHEN** a learner reaches the final page of a worksheet PDF authored for B2 or a later level
- **THEN** there is no answer key, model answer, or checklist anywhere in the PDF — only the lesson's exercises and their instructions

### Requirement: Module ends with a general review worksheet
Every module with authored lessons SHALL include one additional `review`-type lesson whose worksheet mixes a grammar cloze, a vocabulary matching/gap-fill exercise, a short reading with comprehension questions, and a writing task, drawn only from that module's own content.

#### Scenario: Learner completes all content lessons in a module
- **WHEN** a learner has completed every grammar/vocabulary/reading/writing lesson in a module
- **THEN** the module's review lesson worksheet exercises cover only grammar and vocabulary points taught earlier in that same module

### Requirement: Level's final module review is an exam-style checkpoint
The review worksheet of a level's last module SHALL additionally function as a Cambridge-style checkpoint (A2 Key/KET for A1 and A2, B1 Preliminary/PET for B1, B2 First/FCE for B2) covering grammar, vocabulary, reading, and writing from the whole level, not only the final module.

#### Scenario: Learner reaches the last module of a level
- **WHEN** a learner opens the review lesson of a level's last module
- **THEN** the worksheet's exercises sample grammar and vocabulary points from across the whole level, in the target exam's task formats

### Requirement: Worksheet crosswords are real, verified grids
Any crossword exercise in a worksheet SHALL be an interlocking letter grid where every across and down answer shares the correct letter at each intersection cell — not a plain numbered clue list presented as a "crossword".

#### Scenario: Worksheet includes a crossword exercise
- **WHEN** a worksheet's vocabulary exercise is labelled as a crossword
- **THEN** its grid has correctly interlocking across/down words, matching letters at every crossing cell, verified before the worksheet is treated as complete

### Requirement: Worksheets support open cloze exercises without answer options
In addition to 3-option multiple-choice cloze, a worksheet MAY include an open cloze exercise where the learner fills each gap with no options provided. For worksheets that include an answer key (A1, A2, B1), the key SHALL state the correct word(s) for each gap and SHALL note explicitly when more than one word is genuinely acceptable. For worksheets authored from B2 onward (which have no answer key), each gap SHALL still have exactly one clearly intended correct answer, verified by the author before the worksheet is treated as complete, even though that answer is never printed.

#### Scenario: Worksheet includes an open cloze exercise
- **WHEN** a worksheet authored for A1, A2, or B1 includes an open cloze exercise
- **THEN** the exercise gives no answer options for the learner to choose from, and the answer key lists the correct word for every gap (or every acceptable alternative, when more than one exists)

#### Scenario: Worksheet includes an open cloze exercise (no key)
- **WHEN** a worksheet authored for B2 or later includes an open cloze exercise
- **THEN** the exercise gives no answer options and no printed answer, but each gap still has exactly one unambiguous correct fill

