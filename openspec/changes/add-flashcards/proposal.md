## Why

The course teaches vocabulary, verbs and grammar through prose lessons and printable worksheets, but offers no way to *retain* what was taught. A flashcard game with light spaced repetition turns the 155 lessons into active recall practice, limited to what the learner has already reached, so the home screen's "Cards" entry (today a placeholder) becomes a real study tool.

## What Changes

- New card content: one JSON file per lesson in `content/cards/<level>/mN/<lesson-file>.json`, authored from each lesson with as many cards as learning requires. Each card has a stable hand-written id (e.g. `a1-m1-02-kitchen`), a category (`vocabulary` | `verbs` | `grammar`), `front`, `back`, an `example` (English sentence + Spanish translation) and an optional `hint`. Vocabulary lessons yield vocabulary + verbs cards; grammar lessons yield grammar + verbs; reading/writing lessons yield the new vocabulary of their text; review lessons yield none.
- New sync script (`scripts/sync-cards.mjs`) that upserts cards by id and deletes cards removed from a lesson's JSON — the repo is the source of truth, like `sync-lesson-content.mjs`.
- Rollout by level: A1 complete with the game working first; A2, B1 and B2 follow in reviewed batches.
- New Supabase tables: `cards` (readable by any authenticated user) and per-user card state (Leitner box, dismissed flag), protected by RLS so each user reads/writes only their own rows.
- New flashcards game at `/app/cards`, replacing the placeholder:
  - Setup screen: card-count slider (10–50, steps of 10; if fewer cards are available the game uses all of them and says so), multi-select categories (all on by default), direction toggle (EN→ES default; grammar cards ignore it), list of hidden cards with restore. The last setup is remembered in `localStorage`.
  - Only cards from lessons in unlocked modules are eligible.
  - Selection by Leitner boxes (1–5): lowest boxes first, mixed with never-seen cards, then shuffled.
  - Play: tap (or Space) to flip, example on the back, `7 / 20` counter, "No la sabía" / "La sabía" (← / →) and a separate "Ya la domino" that hides the card permanently. A speaker button reads the English side with `speechSynthesis` (`en-GB`), hidden when no English voice exists. Each answer is saved immediately; only the first answer per card per game moves its box.
  - End: an extra round with the missed cards, then a summary of hits/misses listing the missed cards.
- Home screen entries renamed "Lecciones" and "Tarjetas" to match the Spanish UI.

## Capabilities

### New Capabilities
- `flashcard-content`: authored card data per lesson — format, categories, which lesson types contribute, stable ids, sync to the database, level-by-level rollout.
- `flashcard-game`: the game itself — eligibility by unlocked modules, setup options, Leitner selection, play interactions, dismissal and restore, pronunciation, missed-card round and summary, persistence.

### Modified Capabilities
<!-- None: lesson teaching content and PDFs are unchanged. -->

## Impact

- **DB**: new migration `supabase/migrations/0006_flashcards.sql` (tables + RLS). Applied with `npx supabase db query` against the session pooler, as with previous migrations.
- **Content**: new `content/cards/` tree (A1 first, ~27 lessons with cards).
- **Scripts**: new `scripts/sync-cards.mjs`.
- **App**: `app/src/pages/HomePage.tsx` (labels; `CardsPage` replaced by a new `CardsPage.tsx`), new hook for card data, reuse of `useProgress` / `computeModuleViews` for eligibility, new icon(s) in `components/icons.tsx`, styles in `index.css`.
- **No new dependencies**: `speechSynthesis`, `localStorage` and CSS transforms are native.
