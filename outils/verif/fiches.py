"""Liste les fiches qui citent un chapitre.
Usage : python3 outils/verif/fiches.py Luc 12"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
LIV,CHAP=sys.argv[1],int(sys.argv[2]); REF=f'{LIV} {CHAP}:'
import json,re
L=json.load(open(MOTS))
for e in L:
    xs=[(e['sens'],e['exemple'],e['trad'],e['ref'])]+[(a['sens'],x.get('mina'),x.get('trad'),x.get('ref')) for a in e.get('acceptions',[]) for x in a.get('exemples',[])]
    for s,x,t,r in dict.fromkeys(xs):
        if r and r.startswith(REF): print(r[len(REF):],'|',e['mot'],'|',e['cat'],'|',s,'|',x,'|',t,'|',e['statut'][:4])
