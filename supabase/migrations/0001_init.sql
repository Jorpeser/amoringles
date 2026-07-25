-- Schema per openspec/spec.md §3. Progress is a fact table; percentages are
-- always derived, never stored (BR-6).

create table levels (
  id          smallint primary key,
  code        text unique not null,        -- 'A1' | 'A2' | 'B1' | 'B2'
  name        text not null,
  sort_order  smallint unique not null
);

create table modules (
  id          serial primary key,
  level_id    smallint not null references levels,
  position    smallint not null,           -- order within the level
  title       text not null,
  description text,
  unique (level_id, position)
);

create type lesson_type as enum ('grammar','vocabulary','reading','writing','review');

create table lessons (
  id          serial primary key,
  module_id   int not null references modules,
  position    smallint not null,           -- order within the module
  type        lesson_type not null,
  title       text not null,
  content_md  text,
  pdf_path    text,                        -- path in the lesson-pdfs bucket
  unique (module_id, position)
);

create table profiles (
  id             uuid primary key references auth.users on delete cascade,
  display_name   text,
  start_level_id smallint not null default 1 references levels,
  created_at     timestamptz not null default now()
);

create table lesson_progress (
  user_id      uuid not null references profiles on delete cascade,
  lesson_id    int  not null references lessons  on delete cascade,
  completed_at timestamptz not null default now(),
  primary key (user_id, lesson_id)
);

create index on modules (level_id);
create index on lessons (module_id);
create index on lesson_progress (user_id);

-- One query drives the whole dashboard: per-module totals for the caller.
create view my_module_progress
with (security_invoker = on) as
select
  m.id        as module_id,
  m.level_id,
  m.position,
  count(l.id)::int          as total_lessons,
  count(lp.lesson_id)::int  as completed_lessons
from modules m
join lessons l on l.module_id = m.id
left join lesson_progress lp
       on lp.lesson_id = l.id
      and lp.user_id   = auth.uid()
group by m.id, m.level_id, m.position;

-- Auto-create a profile row when a user signs up.
create function public.handle_new_user()
returns trigger
language plpgsql
security definer set search_path = public
as $$
begin
  insert into public.profiles (id) values (new.id);
  return new;
end;
$$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute procedure public.handle_new_user();

-- RLS

alter table levels  enable row level security;
alter table modules enable row level security;
alter table lessons enable row level security;

create policy "read content" on levels  for select to authenticated using (true);
create policy "read content" on modules for select to authenticated using (true);
create policy "read content" on lessons for select to authenticated using (true);

alter table profiles enable row level security;
create policy "own profile" on profiles
  for all using (id = auth.uid()) with check (id = auth.uid());

alter table lesson_progress enable row level security;
create policy "own progress" on lesson_progress
  for all using (user_id = auth.uid()) with check (user_id = auth.uid());
