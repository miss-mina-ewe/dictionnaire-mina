"""Signale les traductions sans mot commun avec le français du verset.
Usage : python3 outils/verif/traductions.py"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
# traductions sans aucun mot commun avec le français du verset
import io,contextlib,re,unicodedata as U
with contextlib.redirect_stdout(io.StringIO()): exec(open(ICI+'exemples.py').read())
fr=collections.defaultdict(set)
w5=lambda s:{x[:4] for x in re.findall(r'\w+',U.normalize('NFC',s.lower())) if len(x)>2}
for f in glob.glob(R+'*/*.md'):
    b=os.path.basename(f)[:-3];k=[]
    for l in open(f,encoding='utf-8'):
        if l.startswith('#'):
            m=re.match(r'#+ .*?[Vv]erse[tc]s? (\d+)(?:\s*[-–]\s*(\d+))?',l); k=range(int(m[1]),int(m[2] or m[1])+1) if m else []
        else:
            for n in k: fr[b,n]|=w5(l)
n0=0
for e in L:
    for x,t,r in dict.fromkeys([(e['exemple'],e['trad'],e['ref'])]+[(x.get('mina'),x.get('trad'),x.get('ref')) for a in e.get('acceptions',[]) for x in a.get('exemples',[])]):
        m=re.match(r'(.+?) (\d+):(\d+)',r or '')
        if not m or not t: continue
        b=B.get(m[1]); f=f'{b}-{int(m[2]):02d}' if b else O.get(m[1],m[1]); v=fr.get((f,int(m[3])))
        if not v: continue
        W=w5(t); 
        if W and len(W&v)/len(W)<.5: n0+=1; print(e['mot'],'|',x,'|',t,'|',r,'|',round(len(W&v)/len(W),2))
print(n0)
