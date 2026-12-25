"""Fonctions communes (lecture des alignements). Ne pas lancer seul."""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
import json,re,glob,os,unicodedata as U,collections,difflib
R=PROJET
L=json.load(open(MOTS,encoding='utf-8'))
print(len(L),collections.Counter(e['statut'] for e in L),collections.Counter(k for e in L for k in e))
def conv(s,tones=True):
    s=U.normalize('NFD',s.lower().replace('đ','ɖ')).replace('\u0303','\u0330')
    s=s.replace('dj','j').replace('ts','c')
    s=''.join(c for c in s if c not in '\u0301\u030c\u0302' and (tones or c!='\u0300'))
    s=re.sub(r"[^\w\u0300\u0330]+",' ',s.replace('*',''))
    return re.sub(r'\s+',' ',s).strip()
V={}
for f in glob.glob(R+'BFC/*.md')+glob.glob(R+'Semeur/*.md'):
    b=os.path.basename(f)[:-3]; cur=None
    for l in open(f,encoding='utf-8'):
        if l.startswith('#'):
            cur=(b,l.strip()); V[cur]=[l,[]]
        elif cur and l.startswith('|'): V[cur][1].append(l)
C=collections.defaultdict(str)
for (b,h),(l,rows) in V.items(): C[b]+=' '+h
rf=collections.Counter()
for e in L:
    xs=[(e.get('exemple'),e.get('ref'))]+[(x.get('mina'),x.get('ref')) for a in e.get('acceptions',[]) for x in a.get('exemples',[])]
    for x,r in xs:
        m=re.match(r'(.+?) (\d+):',r or ''); rf[(m[1]+' '+m[2]) if m else (r or '')[:30]]+=1
for k,v in rf.most_common(): print(k,v,end=' ; ')
