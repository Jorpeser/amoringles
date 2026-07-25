// One-off admin script: uploads every rendered PDF under content/pdfs/dist
// to the lesson-pdfs bucket via the Storage REST API directly.
// ponytail: @supabase/storage-js's upload() 403s with RLS violations on
// this project even with a wide-open policy, but a raw POST with the same
// key works fine — bypass the client for this script rather than chase
// the library incompatibility. Also skips x-upsert: true, which triggers
// an internal existence check that 403s here too; fine since every path
// below is a first-time upload.
// Run: node --env-file=.env.local scripts/upload-pdfs.mjs
import { readdirSync, readFileSync, statSync } from 'node:fs'
import { join, relative } from 'node:path'

const url = process.env.VITE_SUPABASE_URL
const key = process.env.VITE_SUPABASE_PUBLISHABLE_KEY
if (!url || !key) {
  console.error('Missing VITE_SUPABASE_URL / VITE_SUPABASE_PUBLISHABLE_KEY (run with --env-file=.env.local)')
  process.exit(1)
}

const DIST = new URL('../../content/pdfs/dist', import.meta.url).pathname

function walk(dir) {
  return readdirSync(dir).flatMap((name) => {
    const full = join(dir, name)
    return statSync(full).isDirectory() ? walk(full) : [full]
  })
}

const files = walk(DIST).filter((f) => f.endsWith('.pdf'))

for (const file of files) {
  const path = relative(DIST, file)
  const res = await fetch(`${url}/storage/v1/object/lesson-pdfs/${path}`, {
    method: 'POST',
    headers: {
      apikey: key,
      Authorization: `Bearer ${key}`,
      'Content-Type': 'application/pdf',
    },
    body: readFileSync(file),
  })
  console.log(res.ok ? `OK ${path}` : `FAILED ${path}: ${res.status} ${await res.text()}`)
}

console.log(`\nUploaded ${files.length} file(s).`)
