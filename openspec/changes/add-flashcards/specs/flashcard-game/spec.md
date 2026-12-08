## ADDED Requirements

### Requirement: Only cards from unlocked modules are eligible

A card SHALL be eligible for a game only if its lesson belongs to a module that is unlocked for the user (as computed by `computeModuleViews`, including free-browse modules before the start level) and the user has not dismissed it.

#### Scenario: Locked module

- **WHEN** a user's current module is A1 M3
- **THEN** cards from A1 M1–M3 can appear and cards from A1 M4 onward cannot

#### Scenario: Dismissed card

- **WHEN** a user has marked a card "Ya la domino"
- **THEN** that card never appears in later games until restored

### Requirement: Game setup

The setup screen SHALL offer a card-count slider from 10 to 50 in steps of 10, a multi-select of categories (Vocabulario, Verbos, Gramática; all selected by default, at least one required), and a direction toggle (inglés → español by default, or español → inglés). The last-used setup SHALL be restored from `localStorage`, falling back to the defaults if storage is unavailable or invalid. If fewer eligible cards exist than the chosen count, the game SHALL use all of them and the setup screen SHALL say how many are available. If none exist, the start button SHALL be disabled with an explanation.

#### Scenario: Fewer cards than requested

- **WHEN** the user picks 30 cards and only 12 eligible cards match the selected categories
- **THEN** the screen shows "Solo hay 12 tarjetas disponibles" and the game plays 12 cards

#### Scenario: No category selected

- **WHEN** the user deselects all categories
- **THEN** the start button is disabled

### Requirement: Leitner selection

Each user–card pair SHALL have a box from 1 to 5; never-seen cards have no box. When building a game, eligible cards SHALL be ordered by box ascending with never-seen cards treated as box 1, ties broken randomly; the first N SHALL be taken and then shuffled for play. The first answer to a card in a game SHALL move it: "La sabía" raises the box by one (max 5), "No la sabía" sets it to 1.

#### Scenario: Failed card returns sooner

- **WHEN** a card in box 4 is answered "No la sabía"
- **THEN** it moves to box 1 and is among the first candidates in the next game

#### Scenario: Known card climbs

- **WHEN** a never-seen card is answered "La sabía"
- **THEN** it is stored in box 2

### Requirement: Playing a card

Each card SHALL first show its front side (according to the direction toggle; grammar cards always show their prompt first) and a counter `n / total`. Tapping the card or pressing Space SHALL flip it to reveal the other side, the example (English + Spanish) and the hint if any. After flipping, the user SHALL answer with "No la sabía" (← key), "La sabía" (→ key) or a separate "Ya la domino" action. Each answer SHALL be persisted immediately, so leaving mid-game keeps what was answered.

#### Scenario: Flip and answer by keyboard

- **WHEN** the user presses Space, then →
- **THEN** the card flips, is recorded as known, and the next card appears

#### Scenario: Leaving mid-game

- **WHEN** the user answers 5 cards and leaves the page
- **THEN** those 5 answers are already reflected in their boxes

### Requirement: Dismissing and restoring cards

"Ya la domino" SHALL mark the card dismissed for that user (stored in Supabase, synced across devices) and advance to the next card. The setup screen SHALL list the user's dismissed cards and allow restoring each one, making it eligible again.

#### Scenario: Restore a dismissed card

- **WHEN** the user restores a card from the hidden list
- **THEN** it is eligible in the next game, keeping its previous box

### Requirement: Pronunciation

A speaker button SHALL read the English text of the visible side with `speechSynthesis` using an `en-GB` voice, only when pressed. If the browser has no English voice, the button SHALL NOT be shown.

#### Scenario: No English voice

- **WHEN** `speechSynthesis` reports no voice whose language starts with `en`
- **THEN** no speaker button is rendered

### Requirement: Missed-card round and summary

After the last card, cards answered "No la sabía" SHALL be shown again in one extra round; answers in that round SHALL NOT change boxes. Then a summary SHALL show how many cards were known and missed on first answer, and list the missed cards (front and back), with actions to play again or return.

#### Scenario: Game with misses

- **WHEN** a 10-card game ends with 3 cards missed
- **THEN** those 3 are shown again, then the summary shows 7 known, 3 missed and lists the 3

#### Scenario: Perfect game

- **WHEN** no card was missed
- **THEN** the summary is shown directly

### Requirement: Per-user data is private

`cards` SHALL be readable by any authenticated user and not writable from the app. Per-user card state SHALL be readable and writable only by its owner (RLS on `user_id = auth.uid()`).

#### Scenario: Another user's state

- **WHEN** a user queries card state
- **THEN** only their own rows are returned

### Requirement: Home entries use Spanish labels

The home screen's entries SHALL be labelled "Lecciones" and "Tarjetas".

#### Scenario: Home screen

- **WHEN** a user opens `/app`
- **THEN** they see "Lecciones" and "Tarjetas"
