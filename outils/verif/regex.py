"""Cherche une expression régulière dans les mots et variantes.
Usage : python3 outils/verif/regex.py '^kpɔ'"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
import json,sys,re,unicodedata as U
N=lambda s:U.normalize('NFC',s)
L=json.load(open(MOTS))
for q in sys.argv[1:]:
    print('##',q,' ;; '.join(f"{e['mot']}={e['sens'][:45]} ({e['ref']},{e['statut'][:3]})" for e in L if re.search(N(q),N(e['mot'])+' '+' '.join(N(a.get('var','')) for a in e.get('acceptions',[]))))[:900])
