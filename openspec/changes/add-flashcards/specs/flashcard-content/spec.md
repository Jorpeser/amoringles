## ADDED Requirements

### Requirement: Cards are authored per lesson as JSON

Card content SHALL live in the repo as one JSON file per lesson at `content/cards/<level>/mN/<lesson-file>.json`, where `<lesson-file>` is the basename of the lesson's Markdown file in `content/lessons/<level>/mN/`. Each file SHALL contain an array of cards with: `id` (stable, hand-written, globally unique slug such as `a1-m1-02-kitchen`), `category` (`vocabulary` | `verbs` | `grammar`), `front` (English side, or the prompt for grammar cards), `back` (Spanish side, or the answer for grammar cards), `example` (`{ "en": …, "es": … }`) and optional `hint`. A lesson SHALL get as many cards as are needed to learn its content; there is no fixed count.

#### Scenario: A vocabulary lesson's cards are authored

- **WHEN** cards are written for `content/lessons/a1/m1/02-vocabulary-greetings.md`
- **THEN** they are saved to `content/cards/a1/m1/02-vocabulary-greetings.json`, every card has a unique id, a valid category, front, back and an example with English and Spanish

#### Scenario: Duplicate id across files

- **WHEN** two cards anywhere in `content/cards/` share an id
- **THEN** the sync script fails and names the duplicated id

### Requirement: Lesson types determine card categories

Vocabulary lessons SHALL contribute `vocabulary` and `verbs` cards; grammar lessons SHALL contribute `grammar` and `verbs` cards; reading and writing lessons SHALL contribute `vocabulary` cards for the new words of their text; review lessons SHALL contribute no cards. Cards SHALL follow the course's content rules: Spanish from Spain, examples using only language taught up to that lesson.

#### Scenario: Review lesson

- **WHEN** card files are authored for a module
- **THEN** its review lesson has no card file

#### Scenario: Verbs in a lesson

- **WHEN** a lesson's explanation or examples use a verb the learner has not had a card for (e.g. *meet*, *see*, *sleep* in the greetings lesson)
- **THEN** that lesson gets a `verbs` card for it, whatever the lesson type

#### Scenario: Grammar card shape

- **WHEN** a grammar card is authored
- **THEN** its front is a gapped sentence or short question (e.g. `She ___ (be) tired.`) and its back is the answer (`is`), with an example showing it in use

### Requirement: Worksheet instruction words get cards

The words learners must understand to do the worksheets (verbs such as *write*, *match*, *complete*, *circle*, *translate*; nouns such as *word*, *sentence*, *gap*, *mistake*, *column*) SHALL get cards in the lesson whose worksheet first uses them in an exercise instruction, whatever the lesson type: verbs as `verbs`, the rest as `vocabulary`. Examples SHALL be instruction-style sentences.

#### Scenario: First worksheet of the course

- **WHEN** the A1 M1 lesson 1 worksheet uses "Match the questions to the answers"
- **THEN** lesson 1 has cards for *to match*, *question* or *answer* unless an earlier lesson already has them

### Requirement: One concept, one short card

Each concept SHALL have exactly one card in the whole course: no two cards share the same front (ignoring case and punctuation), and a word or phrase already carded in an earlier lesson SHALL NOT be carded again. The back SHALL be the answer only — a translation or the missing form — with any nuance in at most one short line of `hint`. Explanations of rules belong in the lesson, not on cards. Examples SHALL vary in structure across a lesson's cards rather than repeat one sentence frame.

#### Scenario: Same phrase in two lessons

- **WHEN** "Where are you from?" is carded in the vocabulary lesson
- **THEN** the grammar lesson does not get a card with that front, and the sync script rejects it if it does

#### Scenario: Over-explained back

- **WHEN** a card's back would list a whole paradigm (e.g. "I am · he/she/it is · you/we/they are")
- **THEN** it is split into gap cards with one answer each instead

### Requirement: Cards sync to the database by stable id

`scripts/sync-cards.mjs <LEVEL-CODE> <out-dir>` SHALL emit SQL that upserts every card of the level into `cards` by `id` (resolving `lesson_id` the same way `sync-lesson-content.mjs` pairs files with lessons) and deletes cards of that level's lessons whose id no longer appears in the JSON. Reruns SHALL be idempotent; editing a card's text SHALL keep its id and therefore each user's history for it.

#### Scenario: A translation is corrected

- **WHEN** a card's `back` is edited in JSON and the sync is re-applied
- **THEN** the `cards` row with that id is updated and users' box and dismissed state for it are kept

#### Scenario: A card is removed from JSON

- **WHEN** a card is deleted from its lesson file and the sync is re-applied
- **THEN** its `cards` row and every user's state for it are deleted

### Requirement: Content rolls out level by level

A1 SHALL be fully authored and synced, with the game working end to end, before any other level. A2, B1 and B2 SHALL follow one level at a time, each reviewed before the next begins.

#### Scenario: Learner beyond A1 before later levels exist

- **WHEN** only A1 cards exist and a learner has unlocked B1 modules
- **THEN** the game offers the A1 cards they are eligible for and no error is shown
