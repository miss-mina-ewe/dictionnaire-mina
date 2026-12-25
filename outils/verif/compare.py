"""Gloses du chapitre absentes du dictionnaire, puis fiches du chapitre comparées à toutes les gloses.
Usage : python3 outils/verif/compare.py Luc 12"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
LIV,CHAP=sys.argv[1],int(sys.argv[2]); REF=f'{LIV} {CHAP}:'
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open(ICI+'gloses.py').read())
print('ABSENTS',[ (n,w,s[:50],q) for n,w,k,s,q in G[B[LIV]+f'-{CHAP:02d}'] if k and low(w) not in idx])
D=collections.defaultdict(list)
for b in G:
    for n,w,k,s,q in G[b]: D[conv(w)].append((b,n,s[:55],q))
for e in L:
    if any((r or '').startswith(REF) for r in [e['ref']]+[x.get('ref') for a in e.get('acceptions',[]) for x in a['exemples']]):
        h=D[conv(e['mot'])]; seen={}
        for b,n,s,q in h: seen.setdefault(s,f"{b} {n}{' (?)' if q else ''}")
        print('*',e['mot'],'|',e['sens'],'|',e['statut'],'|',len({(b,n) for b,n,s,q in h if not q}),'|',' ; '.join(f'{s} [{r}]' for s,r in list(seen.items())[:7]))
        for f in {id(f):f for f in idx[low(e['mot'])] if f is not e}.values(): print('     autre fiche:',f['mot'],f['cat'],f['sens'][:70],f['ref'])
