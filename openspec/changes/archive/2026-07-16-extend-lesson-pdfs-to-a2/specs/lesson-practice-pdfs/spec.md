## ADDED Requirements

### Requirement: Content lesson has a downloadable PDF worksheet
Every content lesson (grammar, vocabulary, reading, or writing) whose worksheet has been authored SHALL have its rendered PDF uploaded to the `lesson-pdfs` Storage bucket and linked via `lessons.pdf_path`, so the lesson page can offer it for download.

#### Scenario: User opens a lesson with an authored worksheet
- **WHEN** a user opens an unlocked lesson page whose `pdf_path` is set
- **THEN** the app shows a "Descargar PDF de práctica" link pointing to a publicly downloadable PDF file

### Requirement: Worksheet includes an answer key
Every worksheet PDF SHALL end with an answer key covering every exercise on that worksheet. Open-ended writing exercises SHALL include a model answer and a self-check list instead of a single fixed answer.

#### Scenario: Learner reaches the end of a worksheet
- **WHEN** a learner reaches the final page(s) of any lesson's worksheet PDF
- **THEN** they find the correct answer for every numbered exercise, or a model answer plus checklist for writing tasks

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
