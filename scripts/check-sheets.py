#!/usr/bin/env python3
# QA for worksheets: 7-8 exercises, score boxes sum to the printed total (A1-B1),
# no leftover template braces, B2 has no key/checklist/score. Usage: check-sheets.py [prefix]
import re,glob,sys,os
base=os.path.join(os.path.dirname(__file__),'../content/pdfs/src')
pre=sys.argv[1] if len(sys.argv)>1 else ''
bad=0
for f in sorted(glob.glob(base+'/**/*.html',recursive=True)):
    rel=os.path.relpath(f,base)
    if not rel.startswith(pre): continue
    s=open(f).read()
    n=len(re.findall(r'class="ex-num"',s))
    errs=[]
    if not 7<=n<=8: errs.append(f'{n} exercises')
    if '{' in s.split('</style>')[-1] and re.search(r'\{[A-Za-z]+\}',s): errs.append('leftover {braces}')
    b2=rel.startswith('b2/')
    scores=[int(x) for x in re.findall(r'class="score">___ / (\d+)',s)]
    tot=re.search(r'Total: ______ / (\d+)',s)
    if b2:
        if 'answer-key' in s.split('<body>')[1] or 'can-do' in s.split('<body>')[1] or scores: errs.append('B2 must have no key/can-do/score')
    else:
        if len(scores)!=n: errs.append(f'{len(scores)} score boxes')
        if not tot or int(tot.group(1))!=sum(scores): errs.append(f'total {tot and tot.group(1)} != sum {sum(scores)}')
        if 'answer-key' not in s: errs.append('no answer key')
    if errs: bad+=1; print(rel,'->',', '.join(errs))
print('sheets with problems:',bad)
