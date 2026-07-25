## MODIFIED Requirements

### Requirement: Every lesson has Spanish teaching content

Every lesson SHALL have teaching content stored in `lessons.content_md`, written in castellano for a self-taught Spanish speaker, rendered on the lesson page as real Markdown (headings, tables, bold, lists via GFM) before the practice-PDF download link. Target depth is exhaustive: roughly 900–1,400 words per lesson, equivalent to a textbook section plus the teacher's notes. This requirement is fulfilled for A1 and A2; B1 and B2 will extend it in follow-up changes.

#### Scenario: User opens a lesson with authored content

- **WHEN** a user opens an unlocked lesson whose `content_md` is set
- **THEN** the page renders the content as formatted Markdown (tables display as tables, headings as headings), followed by the "Descargar PDF de práctica" link
