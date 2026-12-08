-- Flashcards (openspec/changes/add-flashcards). Card content is synced from
-- content/cards/ by scripts/sync-cards.mjs; card_state is per-user Leitner box
-- + "ya la domino" flag in one row (one fact per user–card pair).

create type card_category as enum ('vocabulary','verbs','grammar');

create table cards (
  id          text primary key,              -- stable slug, e.g. 'a1-m1-02-kitchen'
  lesson_id   int  not null references lessons on delete cascade,
  category    card_category not null,
  front       text not null,
  back        text not null,
  example_en  text not null,
  example_es  text not null,
  hint        text
);

create table card_state (
  user_id    uuid not null references profiles on delete cascade,
  card_id    text not null references cards    on delete cascade,
  box        smallint check (box between 1 and 5),  -- null = dismissed before ever answered
  dismissed  boolean not null default false,
  updated_at timestamptz not null default now(),
  primary key (user_id, card_id)
);

create index on cards (lesson_id);

alter table cards enable row level security;
create policy "read content" on cards for select to authenticated using (true);

alter table card_state enable row level security;
create policy "own card state" on card_state
  for all using (user_id = auth.uid()) with check (user_id = auth.uid());
