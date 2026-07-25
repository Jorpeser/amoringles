-- Lets signed-in users upload/replace worksheet PDFs into the public
-- lesson-pdfs bucket. There's no admin role yet (see openspec/spec.md), so
-- this is scoped to "authenticated" for now — the bucket itself stays the
-- only place this matters, and reads are already public.
-- ponytail: tighten to an admin-only role once one exists.
create policy "authenticated upload" on storage.objects
  for insert to authenticated
  with check (bucket_id = 'lesson-pdfs');

create policy "authenticated update" on storage.objects
  for update to authenticated
  using (bucket_id = 'lesson-pdfs');
