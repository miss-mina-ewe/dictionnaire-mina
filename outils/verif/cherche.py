"""Cherche des mots sans tenir compte des tons, espaces, traits d'union ; j/c = dj/ts.
À lancer AVANT d'annoncer un mot absent.
Usage : python3 outils/verif/cherche.py 'mot1|mot2|mot3'"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
import json,re,sys,unicodedata as U
L=json.load(open(MOTS))
def k(s):
    s=U.normalize('NFD',s.lower().replace('j','dj').replace('ddj','dj') ); s=re.sub(r'(?<!t)c','ts',s)
    s=''.join(c for c in s if not U.combining(c)); return re.sub(r'[^\w]','',s)
def forms(e): return [e['mot']]+[v for a in e.get('acceptions',[]) for v in (a.get('var') or '').split(', ')+(a.get('lome') or '').split(', ') if v]
idx=[(e,[k(f) for f in forms(e)]) for e in L]
for w in sys.argv[1].split('|'):
    q=k(w); ex=[e for e,f in idx if q in f]
    if not ex: # variantes e-/na initial/final
        q2={re.sub('^e','',q),'e'+q,re.sub('na$','',q),q+'na',re.sub('be$','',q)}
        near=[e for e,f in idx if q2&set(f)]
        cont=[e for e,f in idx if len(q)>5 and any((q in g or (len(g)>4 and g in q)) for g in f)]
        print(w,'→ ABSENT','| proche: '+' ; '.join(e['mot']+'='+e['sens'][:35]+' ('+e['ref'][:14]+')' for e in near+[c for c in cont if c not in near][:7]) if near or cont else '')
    else: print(w,'→',' ## '.join(e['mot']+' = '+e['sens'][:70]+' ('+e['ref'][:14]+','+e['statut'][:3]+')' for e in ex))
