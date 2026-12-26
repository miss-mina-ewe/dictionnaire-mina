"""Fiches et sens « attesté » dont une glose sûre existe dans au moins deux passages : à passer en « confirmé ».
Usage : python3 outils/verif/statuts.py"""
import sys,io,contextlib,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI
sys.argv=['restes.py','rien']
with contextlib.redirect_stdout(io.StringIO()): exec(open(ICI+'restes.py',encoding='utf-8').read())
n=0
for e in L:
    q=e.get('acceptions') or []
    if e.get('article'): S=[(a,a['sens'],a.get('var','')) for a in q if a.get('statut')=='attesté']
    elif e['statut']=='attesté': S=[(e,e['sens'],', '.join(a.get('var','') for a in q))]
    else: S=[]
    for o,s,v in S:
        P={}
        for f in [e['mot'],e['mot']+' '+e.get('suite','')]+v.split(', '):
            for g,li in D.get(k(f),{}).items():
                if w(g)&w(s):
                    for x in li: P.setdefault(x,(g,ex[k(f),g][0]))
        if len(P)>1:
            n+=1; print(f"{e['mot']} | {s[:55]} | {e['ref']} ||",' ; '.join(f"{a}:{b} {m}={g[:35]}" for (a,b),(g,m) in sorted(P.items())[:3]))
print(n)
