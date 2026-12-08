## Context

`/app/cards` is a placeholder (`CardsPage` in `app/src/pages/HomePage.tsx`). Lessons exist only as Markdown prose (`lessons.content_md`, synced from `content/lessons/` by `scripts/sync-lesson-content.mjs`); there is no structured word list anywhere, so card content must be authored. Module unlocking is already derived client-side by the pure `computeModuleViews` (`app/src/lib/unlock.ts`), fed by `useProgress`. DB changes are applied by hand with `npx supabase db query` against the session pooler. The app is a Vite SPA talking to Supabase directly under RLS; there is no backend of our own.

## Goals / Non-Goals

**Goals:**
- Card content in git, keyed by stable ids so user history survives edits.
- A complete game loop (setup → play → missed round → summary) on top of A1 content first.
- Light spaced repetition that is easy to explain ("las que fallas vuelven antes").

**Non-Goals:**
- Typed-answer mode, per-level/module filters, streaks or stats dashboards (later, if usage asks for them).
- A date-based SRS (SM-2/FSRS) or scheduling reviews by day.
- Offline play.

## Decisions

**1. One per-user table, not two.** `card_state(user_id, card_id, box smallint null, dismissed bool default false, updated_at)`, PK `(user_id, card_id)`, both FKs `on delete cascade`. Box and dismissal are the same user–card fact; a separate `card_dismissals` table would duplicate the key and need two queries. `box` is null for a card that was dismissed before ever being answered; restoring keeps the box (spec requirement).
*Alternative:* `card_progress` + `card_dismissals` as first sketched — dropped, no behaviour needs them apart.

**2. Schema.** `cards(id text pk, lesson_id int references lessons on delete cascade, category card_category, front text, back text, example_en text, example_es text, hint text)`, enum `card_category ('vocabulary','verbs','grammar')`, index on `lesson_id`. RLS: `cards` select for `authenticated`, no write policies (sync runs with the DB URL, bypassing RLS); `card_state` all operations `using/with check (user_id = auth.uid())`. Migration `supabase/migrations/0006_flashcards.sql`.

**3. Sync mirrors `sync-lesson-content.mjs`.** Same lesson-id pairing (curriculum order + sorted `.md` filenames per module); a card file is matched to its lesson by sharing the Markdown file's basename. Emits one SQL file per lesson (the pooler rejects multi-statement files, so each file holds a single `with … insert … on conflict (id) do update` plus a separate file for the delete), using dollar-quoting. Delete scope: cards whose `lesson_id` belongs to the level and whose id isn't in the JSON. The script validates ids are unique across all of `content/cards/` and fields are present before writing anything.

**4. Eligibility and selection client-side.** The page reuses `useProgress` to get unlocked module ids, then one query: `cards` joined to `lessons!inner(module_id)` filtered by those modules, plus the user's `card_state` rows. The pure function `pickCards(cards, states, { count, categories })` in `app/src/lib/leitner.ts` filters dismissed/categories, sorts by `box ?? 1` with a random tiebreak, takes N and shuffles. It gets an assert-based selfcheck (`app/scripts/leitner.selfcheck.ts`) like `unlock.selfcheck.ts`.
*Ceiling:* fetches every eligible card (a few thousand at B2) on each setup load; move selection into an RPC if that ever shows up as slow.

**5. Writes per answer.** First answer of a card in a game → `upsert card_state` with the new box computed client-side (`known ? min(box+1, 5) : 1`, never-seen counts as 1 → known gives 2). Dismiss → upsert `dismissed = true`. Restore → update `dismissed = false`. Box maths on the client is fine: the only data a user can corrupt is their own. A failed write shows a quiet inline error and the game continues; nothing else depends on it.

**6. One page, phase state.** `CardsPage.tsx` holds `phase: 'setup' | 'play' | 'review' | 'summary'` in `useState`; no router sub-routes, no global store. Setup preferences in `localStorage` under one key, read/written inside try/catch with defaults on failure.

**7. Flip with CSS.** Two faces, `transform: rotateY(180deg)` with `backface-visibility: hidden` and `--dur-short`/`--ease-out` tokens; under `prefers-reduced-motion` the flip becomes an instant swap. The card is a `<button>` (keyboard + screen reader); `aria-live="polite"` announces the revealed side.

**8. Pronunciation.** `speechSynthesis.getVoices()` (re-read on `voiceschanged`); prefer `en-GB`, else any `en-*`; no button if none. Reads the English text of the visible side (front for EN→ES, back once flipped for ES→EN; for grammar, the example sentence after flip).

**9. Keyboard.** One `keydown` listener on the page during play: Space flips; ←/→ answer only once flipped; ignored when focus is in a form control.

## Risks / Trade-offs

- [Authoring volume: ~120 lessons with cards, likely thousands of cards] → level-by-level rollout; A1 first and reviewed before continuing.
- [Card id collisions or typos in hand-written ids] → sync validates uniqueness and required fields and refuses to emit SQL otherwise.
- [Deleting a card from JSON erases user history for it] → intended (spec); the sync prints the ids it will delete so the operator sees it.
- [`speechSynthesis` voices vary by OS; some load asynchronously] → listen to `voiceschanged`; hide the button rather than speak with a Spanish voice.
- [Client-side selection loads all eligible cards] → acceptable at this scale; RPC is the upgrade path (decision 4).

## Migration Plan

1. Apply `0006_flashcards.sql` with `npx supabase db query --db-url <pooler-url> -f …`.
2. Author A1 cards, run `node scripts/sync-cards.mjs A1 <tmp>` and apply the emitted files.
3. Deploy the app. Rollback: revert the app commit; the tables are additive and can stay.
4. Repeat step 2 for A2, B1, B2, one reviewed level at a time.

## Open Questions

None — all product decisions were settled with the user before this proposal.
