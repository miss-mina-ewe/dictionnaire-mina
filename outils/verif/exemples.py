"""Contrôle chaque exemple du dictionnaire contre le texte du verset cité.
Usage : python3 outils/verif/exemples.py"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
import json,re,sys,unicodedata as U,collections
src=open(ICI+'base.py').read().split('C=collections')[0]; exec(src)
B={'Marc':'marc','Genèse':'genese','Luc':'luc','Actes':'actes','Tobit':'tobit','1 Samuel':'1-samuel','2 Samuel':'2-samuel'}
O={'Cantique des cantiques':'cantique','1 Rois':'1-rois','Jérémie':'jeremie','Job':'job','Psaumes':'psaumes'}
VV=collections.defaultdict(str); CH=collections.defaultdict(str)
for (b,h),(l,rows) in V.items():
    m=re.match(r'#+ .*?(?:Versets?|verset) (\d+)(?:\s*[-–]\s*(\d+))?',h)
    CH[b]+=' '+conv(h)+' '
    if m:
        for n in range(int(m[1]),int(m[2] or m[1])+1): VV[b,n]+=' '+conv(h)+' '
W=collections.defaultdict(str)
for (b,h),(l,rows) in V.items(): W[b]+=' '+conv(' '.join(rows))
import glob
FULL={os.path.basename(f)[:-3]:conv(open(f,encoding='utf-8').read()) for f in glob.glob(R+'*/*.md')}
def fich(m):   # fichier du chapitre, sinon fichier des passages isolés du livre (2-samuel.md)
    b=B.get(m[1]); f=f'{b}-{int(m[2]):02d}' if b else O.get(m[1],m[1])
    return f if f in FULL or b not in FULL else b
no=lambda s:s.replace('\u0300','')
res=collections.defaultdict(list); ok=collections.Counter(); tot=collections.Counter()
order=[]
for e in L:
    xs=[(e['exemple'],e['ref'])]+[(x.get('mina'),x.get('ref')) for a in e.get('acceptions',[]) for x in a.get('exemples',[])]
    for x,r in dict.fromkeys(xs):
        m=re.match(r'(.+?) (\d+):(\d+)',r or '')
        if not m or not x: continue
        b=B.get(m[1]); f=fich(m); n=int(m[3])
        tot[f]+=1
        parts=[conv(p) for p in re.split(r'…|\[|\]|\(…\)',x) if conv(p)]
        v=VV[f,n]; t=FULL.get(f,'')
        if '(titre)' in r: v=t
        if all(f' {p} ' in f' {v} ' for p in parts): st=None
        elif all(no(p) in no(v) for p in parts): st='tons/coupure'
        elif all(p in t for p in parts):
            st='autre verset '+str([k[1] for k in VV if k[0]==f and all(p in VV[k] for p in parts)])
        else: st='TEXTE DIFFÉRENT'
        if st: res[f].append((st,e['mot'],e['sens'][:50],x,r))
        else: ok[f]+=1
print(sum(tot.values()),sum(ok.values()),collections.Counter(re.sub(r' \[.*','',x[0]) for v in res.values() for x in v))
for f in sorted(res): 
    for x in res[f]: print(f,'|',' | '.join(x))
