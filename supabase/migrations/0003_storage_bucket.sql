-- Public bucket for lesson PDFs (openspec/spec.md §3.6).
insert into storage.buckets (id, name, public) values ('lesson-pdfs', 'lesson-pdfs', true)
on conflict (id) do nothing;
