"""Fonctions pour corriger docs/mots.json par script (après accord de l'autrice).
Exemple :
    import sys; sys.path.insert(0,'outils/verif')
    from edition import *
    merge(F('mot'),F('mot2'),'sens commun','mot2')          # réunir un doublon
    new(F('repère'),'mot','nom','sens','exemple','trad','Luc 12:1','attesté')
    F('mot')['statut']='confirmé'
    enregistrer('Luc 1-11. Prochain : Luc 12.','Luc 1-12. Prochain : Luc 13.')
Puis : python3 outils/generer.py"""
import json,unicodedata as U
from chemins import MOTS,DEPOT
raw=open(MOTS,encoding='utf-8').read(); L=json.loads(raw)
N=lambda s:U.normalize('NFC',s)
cur=lambda e:dict(mina=N(e['exemple']),trad=e['trad'],ref=e['ref'])
ex=lambda mina,trad,ref:dict(mina=N(mina),trad=trad,ref=ref)
def F(mot,**filtres):
    "La fiche de ce mot ; erreur s'il y en a zéro ou plusieurs."
    r=[e for e in L if N(e['mot'])==N(mot) and all(e.get(a)==b for a,b in filtres.items())]; assert len(r)==1,(mot,len(r)); return r[0]
def new(repere,mot,cat,sens,exemple,trad,ref,statut):
    "Ajoute une fiche après la fiche repère ; erreur si le mot existe déjà."
    assert not [e for e in L if N(e['mot'])==N(mot) and e['cat']==cat],mot
    d=dict(mot=N(mot),cat=cat,sens=sens,exemple=N(exemple),trad=trad,ref=ref,statut=statut); L.insert(L.index(repere)+1,d); return d
def merge(a,b,sens,var):
    "Réunit b dans a, b devenant une variante."
    a['sens']=sens
    if 'acceptions' in a:
        x=a['acceptions'][0]; x['var']=', '.join(filter(None,[x.get('var'),N(var)])); x['exemples'].append(cur(b))
    else: a['acceptions']=[dict(sens=sens,var=N(var),exemples=[cur(a),cur(b)])]
    L.remove(b)
def var(mot,variante,*exemples):
    "Ajoute une variante à une fiche sans acceptions."
    f=F(mot); assert 'acceptions' not in f,mot
    f['acceptions']=[dict(sens=f['sens'],var=N(variante),exemples=[cur(f),*exemples])]
def two(mot,sens2,exemple2):
    "Ajoute un second sens."
    f=F(mot); s1=f['sens']; f['sens']=s1+', '+sens2
    if 'acceptions' not in f: f['acceptions']=[dict(sens=s1,exemples=[cur(f)])]
    f['acceptions'].append(dict(sens=sens2,exemples=[exemple2]))
def enregistrer(ancien=None,nouveau=None):
    "Écrit mots.json et, si demandé, la ligne de suivi du README."
    R=DEPOT/'README.md'; s=R.read_text(encoding='utf-8')
    if ancien: assert ancien in s,ancien
    open(MOTS,'w',encoding='utf-8').write(json.dumps(L,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else ''))
    if ancien: R.write_text(s.replace(ancien,nouveau),encoding='utf-8')
    print(len(L),'fiches')
