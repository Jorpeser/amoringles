## MODIFIED Requirements

### Requirement: Worksheet includes an answer key
Worksheets already authored for A1, A2, and B1 SHALL keep the answer key embedded in their PDFs — that existing content is not regenerated or changed by this requirement. Worksheets authored from B2 onward SHALL NOT include an answer key, model answer, or self-check checklist in the PDF — the PDF SHALL contain exercises and instructions only.

#### Scenario: Learner reaches the end of a worksheet
- **WHEN** a learner reaches the final page(s) of a worksheet PDF authored for A1, A2, or B1
- **THEN** they find the correct answer for every numbered exercise, or a model answer plus checklist for writing tasks, as before

#### Scenario: Learner reaches the end of a B2 (or later) worksheet
- **WHEN** a learner reaches the final page of a worksheet PDF authored for B2 or a later level
- **THEN** there is no answer key, model answer, or checklist anywhere in the PDF — only the lesson's exercises and their instructions

### Requirement: Worksheets support open cloze exercises without answer options
In addition to 3-option multiple-choice cloze, a worksheet MAY include an open cloze exercise where the learner fills each gap with no options provided. For worksheets that include an answer key (A1, A2, B1), the key SHALL state the correct word(s) for each gap and SHALL note explicitly when more than one word is genuinely acceptable. For worksheets authored from B2 onward (which have no answer key), each gap SHALL still have exactly one clearly intended correct answer, verified by the author before the worksheet is treated as complete, even though that answer is never printed.

#### Scenario: Worksheet includes an open cloze exercise
- **WHEN** a worksheet authored for A1, A2, or B1 includes an open cloze exercise
- **THEN** the exercise gives no answer options for the learner to choose from, and the answer key lists the correct word for every gap (or every acceptable alternative, when more than one exists)

#### Scenario: Worksheet includes an open cloze exercise (no key)
- **WHEN** a worksheet authored for B2 or later includes an open cloze exercise
- **THEN** the exercise gives no answer options and no printed answer, but each gap still has exactly one unambiguous correct fill
