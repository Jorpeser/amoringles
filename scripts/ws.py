"""Worksheet authoring helpers. Each exercise helper returns an Ex that carries
its own HTML, answer-key HTML and point value, so the score boxes, the total
and the key can never drift apart. sheet() assembles one worksheet .html under
content/pdfs/src/ (the file build-pdfs.mjs renders). Levels A1-B1 get score
boxes, a can-do box and an answer key; B2 gets none of those (spec: no key).

Mini-syntax inside item strings:
  fill/dialog   [word]  short gap   [[words]] long gap   [a|b] either accepted
  circle        {a|b*|c} options, * marks the correct one
"""
import os, re, random, html as _h

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../content/pdfs/src')
SHORT = '<span class="blank short"></span>'
MID = '<span class="blank"></span>'
LONG = '<span class="blank long"></span>'


def esc(s):
    return re.sub(r'&(?!amp;|nbsp;|lt;|gt;|#)', '&amp;', s)


class Ex:
    def __init__(self, title, instr, body, key, pts, stage=None, tip=None, example=None, pre=''):
        self.title, self.instr, self.body, self.key, self.pts = title, instr, body, key, pts
        self.stage, self.tip, self.example, self.pre = stage, tip, example, pre


def _keyhtml(k):
    if isinstance(k, (list, tuple)):
        return '<ol>' + ''.join(f'<li>{x}</li>' for x in k) + '</ol>'
    return f'<p>{k}</p>'


def _rng(seed):
    return random.Random(seed)


def _shuffled(n, seed):
    idx = list(range(n))
    r = _rng(seed)
    for _ in range(50):
        r.shuffle(idx)
        if n < 3 or idx != list(range(n)):
            break
    return idx


def _gaps(s, counter, long_default=False):
    """Replace [..] gaps in s; return (html, answers). counter: list with next gap number or None."""
    ans = []

    def rep(m):
        raw = m.group(1) or m.group(2)
        is_long = m.group(1) is not None or long_default
        alts = raw.split('|')
        ans.append(alts[0] + (f' (or {" / ".join(alts[1:])})' if len(alts) > 1 else ''))
        pre = ''
        if counter is not None:
            pre = f'({counter[0]}) '
            counter[0] += 1
        return pre + (LONG if is_long else SHORT)

    out = re.sub(r'\[\[(.+?)\]\]|\[(.+?)\]', rep, s)
    return out, ans


# ---------------------------------------------------------------- exercises
def match(title, instr, pairs, stage=None, extra=(), tip=None):
    """pairs [(left, right)] in correct order; extra = distractor right items."""
    rights = [r for _, r in pairs] + list(extra)
    order = _shuffled(len(rights), title)
    letters = 'abcdefghijklmnop'
    pos = {orig: letters[i] for i, orig in enumerate(order)}  # orig index -> letter
    left = ''.join(f'<li>{i + 1}. {l}</li>' for i, (l, _) in enumerate(pairs))
    right = ''.join(f'<li>{letters[i]}. {rights[orig]}</li>' for i, orig in enumerate(order))
    body = f'<div class="match"><ul>{left}</ul><ul>{right}</ul></div>'
    key = ', '.join(f'{i + 1}-{pos[i]}' for i in range(len(pairs)))
    return Ex(title, instr or 'Draw a line from each item on the left to its match on the right.', body, key, len(pairs), stage, tip)


def circle(title, instr, items, cols=2, stage=None, sep=' / ', example=None, tip=None):
    keys = []

    def rep(m):
        opts = [o.strip() for o in m.group(1).split('|')]
        right = [o.rstrip('*') for o in opts if o.endswith('*')]
        keys.append(right[0] if right else '?')
        return '<b>' + sep.join(o.rstrip('*') for o in opts) + '</b>'

    lis = []
    for it in items:
        n0 = len(keys)
        lis.append('<li>' + re.sub(r'\{(.+?)\}', rep, it) + '</li>')
    cls = 'items two-col' if cols == 2 else 'items'
    body = f'<ol class="{cls}">' + ''.join(lis) + '</ol>'
    return Ex(title, instr or 'Circle the correct option.', body, keys, len(keys), stage, tip, example)


def fill(title, instr, items, bank=None, cols=1, stage=None, example=None, tip=None, long=False):
    """Each item string has [gaps]. One point per gap."""
    lis, keys, pts = [], [], 0
    for it in items:
        h, a = _gaps(it, None, long)
        lis.append(f'<li>{h}</li>')
        keys.append(' / '.join(a))
        pts += len(a)
    cls = 'items two-col' if cols == 2 else 'items'
    body = (f'<div class="word-bank">{bank}</div>' if bank else '') + f'<ol class="{cls}">' + ''.join(lis) + '</ol>'
    return Ex(title, instr, body, keys, pts, stage, tip, example)


def cloze(title, instr, text, bank=None, stage=None, tip=None, paras=None):
    """Running text with numbered gaps. text may be a list of paragraphs."""
    c = [1]
    ps = text if isinstance(text, (list, tuple)) else [text]
    out, keys = [], []
    for p in ps:
        h, a = _gaps(p, c)
        out.append(f'<p>{h}</p>')
        keys += a
    body = (f'<div class="word-bank">{bank}</div>' if bank else '') + '<div class="reading-text">' + ''.join(out) + '</div>'
    return Ex(title, instr, body, keys, len(keys), stage, tip)


def dialog(title, instr, lines, stage=None, tip=None):
    """lines [(speaker, text with [gaps])]; gaps are numbered across the dialogue."""
    c = [1]
    out, keys = [], []
    for who, t in lines:
        h, a = _gaps(t, c)
        out.append(f'<p><b>{who}:</b> {h}</p>')
        keys += a
    return Ex(title, instr, '<div class="dialogue">' + ''.join(out) + '</div>', keys, len(keys), stage, tip)


def rewrite(title, instr, items, example=None, cols=1, stage=None, tip=None, arrow=' → ', pts_each=1):
    """items [(prompt, answer)] -> prompt + long line. Key = answer."""
    lis = ''.join(f'<li>{p}{arrow}{LONG}</li>' for p, _ in items)
    cls = 'items two-col' if cols == 2 else 'items'
    return Ex(title, instr, f'<ol class="{cls}">{lis}</ol>', [a for _, a in items], len(items) * pts_each, stage, tip, example)


def order(title, instr, items, example=None, stage=None, tip=None):
    """items [(scrambled, answer)]."""
    lis = ''.join(f'<li>{s} →<br>{LONG}</li>' for s, _ in items)
    return Ex(title, instr or 'Put the words in order to make a sentence.', f'<ol class="items">{lis}</ol>', [a for _, a in items], len(items), stage, tip, example)


def tf(title, instr, items, cols=2, stage=None, tip=None, pre=''):
    """items [(statement, True/False, why-or-None)]."""
    lis = ''.join(f'<li>{s} {SHORT}</li>' for s, _, _ in items)
    keys = [('T' if v else 'F') + (f' ({w})' if w else '') for _, v, w in items]
    cls = 'items two-col' if cols == 2 else 'items'
    return Ex(title, instr or 'Write T (true) or F (false). Careful: some sentences are almost true!', f'<ol class="{cls}">{lis}</ol>', keys, len(items), stage, tip, pre=pre)


def mcq(title, instr, items, cols=2, stage=None, tip=None, pre=''):
    """items [(question, [options], correct_index)]."""
    lis, keys = [], []
    for q, opts, ix in items:
        o = ''.join(f'<span>{"ABCD"[i]}) {t}</span>' for i, t in enumerate(opts))
        lis.append(f'<li>{q}<span class="opts">{o}</span></li>')
        keys.append("ABCD"[ix])
    cls = 'items two-col' if cols == 2 else 'items'
    return Ex(title, instr or 'Circle the correct answer: A, B or C.', f'<ol class="{cls}">' + ''.join(lis) + '</ol>', keys, len(items), stage, tip, pre=pre)


def grid(title, instr, head, rows, key, pts, stage=None, tip=None, widths=None):
    """rows: list of rows; '' cells are left blank for the learner."""
    th = ''.join(f'<th>{h}</th>' for h in head)
    trs = ''.join('<tr>' + ''.join(f'<td>{c}</td>' if c else '<td style="height:8mm"></td>' for c in r) + '</tr>' for r in rows)
    return Ex(title, instr, f'<table class="grid-table"><tr>{th}</tr>{trs}</table>', key, pts, stage, tip)


def sort(title, instr, bank, columns, stage=None, tip=None):
    """columns {name: [words]}; learner writes each word of the bank in its column."""
    words = [w for ws_ in columns.values() for w in ws_]
    r = _rng(title)
    shown = words[:]
    r.shuffle(shown)
    th = ''.join(f'<th>{c}</th>' for c in columns)
    rows = max(len(v) for v in columns.values())
    tb = f'<table class="grid-table"><tr>{th}</tr><tr>' + ''.join(f'<td style="height:{max(rows, 3) * 6}mm"></td>' for _ in columns) + '</tr></table>'
    body = f'<div class="word-bank">{" · ".join(shown)}</div>' + tb
    key = '<br>'.join(f'<b>{c}:</b> ' + ', '.join(v) for c, v in columns.items())
    return Ex(title, instr, body, key, len(words), stage, tip)


def write(title, instr, lines=5, model=None, pts=8, stage=None, tip=None, tall=True, pre=''):
    ln = ''.join('<div class="line"></div>' for _ in range(lines))
    body = f'<div class="write-lines{" tall" if tall else ""}">{ln}</div>'
    key = f'<div class="model-answer">{model}</div>' if model else 'Personal answer.'
    e = Ex(title, instr, body, key, pts, stage, tip, pre=pre)
    e.raw_key = True
    return e


def raw(title, instr, body, key, pts, stage=None, tip=None, example=None, pre=''):
    e = Ex(title, instr, body, key, pts, stage, tip, example, pre)
    return e


# ---------------------------------------------------------------- crossword
def crossword_html(entries):
    """entries [(WORD, row, col, 'A'|'D')]; validated like scripts/crossword.mjs. Returns (table html, numbered answers)."""
    grid_, owners = {}, {}
    for w, r, c, d in entries:
        for i, ch in enumerate(w.upper()):
            k = (r, c + i) if d == 'A' else (r + i, c)
            if k in grid_ and grid_[k] != ch:
                raise ValueError(f'crossword clash at {k}: {grid_[k]} vs {ch} ({w})')
            grid_[k] = ch
            owners.setdefault(k, set()).add(d)
    for (r, c), own in owners.items():
        if ((r, c - 1) in grid_ or (r, c + 1) in grid_) and 'A' not in own:
            raise ValueError(f'accidental across run at {(r, c)}')
        if ((r - 1, c) in grid_ or (r + 1, c) in grid_) and 'D' not in own:
            raise ValueError(f'accidental down run at {(r, c)}')
    rows = max(r for r, _ in grid_) + 1
    cols = max(c for _, c in grid_) + 1
    starts = sorted({(r, c) for _, r, c, _ in entries})
    num = {s: i + 1 for i, s in enumerate(starts)}
    t = ['<table class="crossword">']
    for r in range(rows):
        t.append('<tr>' + ''.join(('<td class="blocked"></td>' if (r, c) not in grid_ else (f'<td><span class="num">{num[(r, c)]}</span></td>' if (r, c) in num else '<td></td>')) for c in range(cols)) + '</tr>')
    t.append('</table>')
    ans = [(num[(r, c)], d, w.upper()) for w, r, c, d in entries]
    return '\n'.join(t), ans


def cross(title, instr, entries, clues, stage=None, tip=None):
    """entries [(WORD,row,col,dir)]; clues {WORD: clue text}."""
    tbl, ans = crossword_html(entries)
    across = sorted((n, w) for n, d, w in ans if d == 'A')
    down = sorted((n, w) for n, d, w in ans if d == 'D')
    cl = lambda lst: ''.join(f'<p>{n}. {clues[w]}</p>' for n, w in lst)
    body = f'<div class="cw-wrap">{tbl}<div class="cw-clues">' + (f'<p><strong>Across</strong></p>{cl(across)}' if across else '') + (f'<p><strong>Down</strong></p>{cl(down)}' if down else '') + '</div></div>'
    key = 'Across: ' + ' · '.join(f'{n} {w}' for n, w in across) + ' &nbsp;|&nbsp; Down: ' + ' · '.join(f'{n} {w}' for n, w in down)
    return Ex(title, instr or 'Complete the crossword. One letter in each box.', body, key, len(entries), stage, tip)


# ---------------------------------------------------------------- word search
def wordsearch(title, instr, words, size=12, stage=None, tip=None, extra_task=None):
    words = [w.upper().replace(' ', '') for w in words]
    r = _rng(title)
    dirs = [(0, 1), (1, 0), (1, 1), (0, -1), (-1, 0)] if False else [(0, 1), (1, 0), (1, 1)]
    for attempt in range(200):
        g = [['' for _ in range(size)] for _ in range(size)]
        ok = True
        for w in sorted(words, key=len, reverse=True):
            placed = False
            for _ in range(300):
                dr, dc = r.choice(dirs)
                rr, cc = r.randrange(size), r.randrange(size)
                er, ec = rr + dr * (len(w) - 1), cc + dc * (len(w) - 1)
                if not (0 <= er < size and 0 <= ec < size):
                    continue
                if all(g[rr + dr * i][cc + dc * i] in ('', w[i]) for i in range(len(w))):
                    for i in range(len(w)):
                        g[rr + dr * i][cc + dc * i] = w[i]
                    placed = True
                    break
            if not placed:
                ok = False
                break
        if ok:
            break
    else:
        raise ValueError('wordsearch placement failed')
    for rr in range(size):
        for cc in range(size):
            if not g[rr][cc]:
                g[rr][cc] = chr(65 + r.randrange(26))
    t = '<table class="crossword" style="margin:0 auto 6pt">' + ''.join('<tr>' + ''.join(f'<td style="width:7mm;height:7mm;border:none;font-family:Helvetica,Arial,sans-serif;font-size:11pt">{c}</td>' for c in row) + '</tr>' for row in g) + '</table>'
    bank = f'<div class="word-bank">{" · ".join(words)}</div>'
    return Ex(title, instr or 'Find the words in the grid. They go across → or down ↓ or diagonally ↘.', bank + t, 'Words in the grid: ' + ', '.join(words) + '.', len(words), stage, tip)


# ---------------------------------------------------------------- sheet
def sheet(path, level, mod, modname, typ, title, n, intro, exs, cando=None, checklist=None, pre='', modelhead=False):
    lv = level.upper()
    b2 = lv == 'B2'
    if not 7 <= len(exs) <= 8:
        raise ValueError(f'{path}: {len(exs)} exercises (want 7-8)')
    total = sum(e.pts for e in exs)
    secs, keys = [], []
    for i, e in enumerate(exs, 1):
        stage = f'<div class="stage">{e.stage}</div>' if e.stage else ''
        score = '' if b2 else f'<span class="score">___ / {e.pts}</span>'
        tip = f'<div class="tip">{e.tip}</div>' if e.tip else ''
        ex = f'<p class="example">{e.example}</p>' if e.example else ''
        ins = f'<p class="instructions">{e.instr}</p>' if e.instr else ''
        secs.append(f'<section class="exercise">\n  {stage}\n  <h2><span class="ex-num">{i}</span>{e.title}{score}</h2>\n  {e.pre}{tip}{ins}{ex}\n  {e.body}\n</section>')
        k = e.key if getattr(e, 'raw_key', False) else _keyhtml(e.key)
        keys.append(f'<h2>Exercise {i}</h2>\n  {k}')
    out = [f'<p class="intro">{intro}</p>', pre] + secs
    if not b2:
        thr = int(total * 0.7)
        items = ''.join(f'<li>{c}</li>' for c in (cando or []))
        out.append(f'<div class="can-do">\n  <h3>How did I do? <span class="total">Total: ______ / {total}</span></h3>\n  <ul>{items}</ul>\n  <p class="legend">Tick one box: ☐ not yet · ☐ more or less · ☐ yes, easily. &nbsp;Under {thr}/{total}? Read the lesson again and repeat the exercises where you lost most points.</p>\n</div>')
        chk = ''
        if checklist:
            chk = '<h2>Self-check</h2>\n  <div class="checklist"><ul>' + ''.join(f'<li>{c}</li>' for c in checklist) + '</ul></div>'
        head = 'Model Answers &amp; Checklist' if checklist else 'Answer Key'
        out.append(f'<div class="answer-key">\n  <h1>{head} — {n} {esc(title)}</h1>\n  ' + '\n  '.join(keys) + f'\n  {chk}\n</div>')
    body = '\n\n'.join(x for x in out if x)
    tt = re.sub(r'&amp;', '&', title).replace('&', '&amp;')
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{lv} M{mod}.{n} — {tt}</title>
<link rel="stylesheet" href="../../worksheet.css">
</head>
<body>

<header class="sheet-header">
  <div>
    <div class="breadcrumb">Level {lv} · Module {mod} · {modname} · {typ}</div>
    <h1>{esc(title)}</h1>
  </div>
  <div class="name-line">Name:<span class="rule"></span><br>Date:<span class="rule"></span></div>
</header>

{body}

</body>
</html>
'''
    p = os.path.join(BASE, path + '.html')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(doc)
    print('wrote', path, f'({len(exs)} ex, {total} pts)')


def reading(*paras, head=None):
    h = f'<p><strong>{head}</strong></p>' if head else ''
    return '<div class="reading-text">' + h + ''.join(f'<p>{p}</p>' for p in paras) + '</div>'
