"""Paires qui ne diffèrent que par la voyelle initiale (e-/a-), avec un sens voisin.
Usage : python3 outils/verif/initiales.py"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
import json,re,unicodedata as U
from collections import defaultdict
L=json.load(open(MOTS))
def k(s):
    s=U.normalize('NFD',s.lower()); s=''.join(c for c in s if not U.combining(c)); return re.sub(r'[^\w]','',s)
w=lambda s:set(re.findall(r'\w{4,}',s.lower()))
d=defaultdict(list)
for e in L: d[k(e['mot'])].append(e)
n=0
for a in d:
    for p in 'ea':
        if len(a)>2 and p+a in d:
            for x in d[a]:
                for y in d[p+a]:
                    if w(x['sens'])&w(y['sens']):
                        n+=1; print(' || '.join(f"{z['mot']} ({z['cat']}) {z['sens'][:60]} [{z['ref'][:35]}, {z['statut']}]" for z in (x,y)))
print(n,'paires')
