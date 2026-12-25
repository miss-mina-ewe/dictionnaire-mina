"""Mots qui ne diffèrent que par les tons, espaces ou tirets, avec un sens voisin.
Usage : python3 outils/verif/doublons.py"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
import json,re,unicodedata as U
from collections import defaultdict
L=json.load(open(MOTS))
def k(s):
    s=U.normalize('NFD',s.lower()); s=''.join(c for c in s if not U.combining(c)); return re.sub(r'[^\w]','',s)
d=defaultdict(list)
for e in L: d[k(e['mot'])].append(e)
VIDES={'une','les','des','pour','que','qui','litt','dans','sur','par','avec','être','faire','pas'}
def w(s): return set(re.findall(r'\w{3,}',s.lower()))-VIDES
for a,v in d.items():
    keep=[x for x in v if any(y is not x and w(x['sens'])&w(y['sens']) for y in v)]
    if keep:
        print('#',a)
        for x in keep: print('  ',x['mot'],'|',x['cat'],'|',x['sens'][:90],'|',x['exemple'][:60],'=',x['trad'][:50],'|',x['ref'][:22],'|',x['statut'][:4],'|',[a.get('var') for a in x.get('acceptions',[]) if a.get('var')])
