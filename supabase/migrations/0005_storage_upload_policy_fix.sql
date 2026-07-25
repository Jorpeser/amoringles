-- 0004's policies scoped to `authenticated` didn't take effect for storage
-- uploads on this project (RLS still rejected inserts from a signed-in
-- user) — broaden to any role for now. No admin model exists yet (see
-- openspec/spec.md), and bucket reads are already public.
-- ponytail: tighten to an admin-only role once one exists.
drop policy "authenticated upload" on storage.objects;
drop policy "authenticated update" on storage.objects;

create policy "upload lesson pdfs" on storage.objects
  for insert
  with check (bucket_id = 'lesson-pdfs');

create policy "update lesson pdfs" on storage.objects
  for update
  using (bucket_id = 'lesson-pdfs');
