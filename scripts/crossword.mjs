// Builds a verified crossword <table> for a worksheet from word placements.
// Usage: node scripts/crossword.mjs 'THEY:0,1,A TIRED:0,1,D YOU:0,4,D'
//   each entry = WORD:row,col,A|D (A = across, D = down)
// Fails loudly if two words disagree on a shared cell, or if letters touch
// without belonging to a declared word (accidental extra "words").
const entries = process.argv[2].trim().split(/\s+/).map((e) => {
  const [word, pos] = e.split(':')
  const [r, c, dir] = pos.split(',')
  return { word: word.toUpperCase(), r: +r, c: +c, dir }
})

const grid = new Map() // "r,c" -> letter
const owners = new Map() // "r,c" -> Set of dirs covering the cell
for (const { word, r, c, dir } of entries) {
  ;[...word].forEach((ch, i) => {
    const key = dir === 'A' ? `${r},${c + i}` : `${r + i},${c}`
    if (grid.has(key) && grid.get(key) !== ch) throw new Error(`Clash at ${key}: ${grid.get(key)} vs ${ch} (${word})`)
    grid.set(key, ch)
    owners.set(key, (owners.get(key) ?? new Set()).add(dir))
  })
}

const cells = [...grid.keys()].map((k) => k.split(',').map(Number))
const rows = Math.max(...cells.map(([r]) => r)) + 1
const cols = Math.max(...cells.map(([, c]) => c)) + 1
const has = (r, c) => grid.has(`${r},${c}`)

// Any horizontal/vertical run of 2+ letters must be covered by a declared word in that direction.
for (const [r, c] of cells) {
  const own = owners.get(`${r},${c}`)
  if ((has(r, c - 1) || has(r, c + 1)) && !own.has('A')) throw new Error(`Accidental across run at ${r},${c}`)
  if ((has(r - 1, c) || has(r + 1, c)) && !own.has('D')) throw new Error(`Accidental down run at ${r},${c}`)
}

// Number start cells in reading order.
const starts = [...new Set(entries.map(({ r, c }) => `${r},${c}`))]
  .map((k) => k.split(',').map(Number))
  .sort(([r1, c1], [r2, c2]) => r1 - r2 || c1 - c2)
const num = new Map(starts.map(([r, c], i) => [`${r},${c}`, i + 1]))

const html = ['<table class="crossword">']
for (let r = 0; r < rows; r++) {
  let row = '  <tr>'
  for (let c = 0; c < cols; c++) {
    const k = `${r},${c}`
    if (!grid.has(k)) row += '<td class="blocked"></td>'
    else row += num.has(k) ? `<td><span class="num">${num.get(k)}</span></td>` : '<td></td>'
  }
  html.push(row + '</tr>')
}
html.push('</table>')
console.log(html.join('\n'))
console.error(entries.map((e) => `${num.get(`${e.r},${e.c}`)}-${e.dir === 'A' ? 'Across' : 'Down'}: ${e.word}`).join('\n'))
