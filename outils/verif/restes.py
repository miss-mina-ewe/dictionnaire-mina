"""Relevé de toutes les gloses sûres (sans « (?) ») des alignements, comparées au dictionnaire :
mots absents, puis sens dont aucun mot n'est dans les fiches du même mot.
Usage : python3 outils/verif/restes.py absents|sens [début de nom de chapitre …]   (ex. : absents luc-2 actes)"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import MOTS,PROJET
import json,re,glob,os,unicodedata as U
from collections import defaultdict
L=json.load(open(MOTS,encoding='utf-8'))
def k(s):
    s=U.normalize('NFD',s.lower()).replace('đ','ɖ'); s=''.join(c for c in s if not U.combining(c))
    s=re.sub(r'dj','j',s); s=re.sub(r'ts','c',s)
    return re.sub(r'\bx\b|\by\b|[^\w]','',s)
VIDE=set('avoir être faire quelque chose quelqu sens forme pour dans avec sans leur leurs cette celui celle ceux même plus litt'.split())
def w(s): return {x[:5] for x in re.findall(r'\w{3,}',U.normalize('NFC',s.lower())) if x not in VIDE}
idx=defaultdict(list)
for e in L:
    fs=[e['mot'],e['mot']+' '+e.get('suite','')]
    for a in e.get('acceptions',[]):
        for c in('var','lome'): fs+=(a.get(c) or '').split(', ')
    for f in fs:
        for p in {f,*re.split(r' / ',f)}:
            if k(p) and e not in idx[k(p)]: idx[k(p)].append(e)
mode=sys.argv[1]; pre=tuple(sys.argv[2:])
D=defaultdict(lambda:defaultdict(set)); ex={}
for f in sorted(glob.glob(PROJET+'BFC/*.md')+glob.glob(PROJET+'Semeur/*.md')):
    b=os.path.basename(f)[:-3]; v='?'
    for l in open(f,encoding='utf-8'):
        m=re.match(r'#+ .*?[Vv]ersets? (\d+)',l)
        if m: v=m[1]
        if not l.startswith('|'): continue
        c=[x.strip() for x in l.strip().strip('|').split(' | ')]
        if len(c)<2: continue
        for m in re.finditer(r"\*([^*=]+)\*(?: \([^)]*\))? = ([^;+()*]+)",c[1]):
            q='(?)' in c[1] or '?' in m[2]
            if q: continue
            g=m[2].strip(' ,.—»«'); K=k(m[1])
            if not K or m[1].strip().endswith('-') : continue
            D[K][g].add((b,v)); ex.setdefault((K,g),(m[1],c[0]))
n=0
for K in D:
    lieux={x for g in D[K] for x in D[K][g]}
    if pre and not any(x[0].startswith(pre) for x in lieux): continue
    if mode=='absents':
        if K in idx: continue
        n+=1; g=max(D[K],key=lambda g:len(D[K][g])); m,c=ex[K,g]
        print(f"{m} = {g[:60]} [{len(lieux)}: {' '.join(a+':'+b for a,b in sorted(lieux)[:3])}] {c[:70]}")
    elif K in idx:
        s=set().union(*(w(e['sens']+' '+' '.join(a['sens'] for a in e.get('acceptions',[]))) for e in idx[K]))
        for g,li in D[K].items():
            if pre and not any(x[0].startswith(pre) for x in li): continue
            if w(g) and not w(g)&s:
                n+=1; print(f"{ex[K,g][0]} = {g[:50]} [{len(li)}: {' '.join(a+':'+b for a,b in sorted(li)[:2])}] <> {' ; '.join(e['sens'][:40] for e in idx[K][:4])}")
print(n)
