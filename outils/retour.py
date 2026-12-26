#!/usr/bin/env python3
"""Revient aux anciennes fiches pour les mots repris en articles, sans perdre les mots ajoutés depuis.
Essai sans rien écrire :  python3 outils/retour.py
Pour de vrai :            python3 outils/retour.py --oui      puis  python3 outils/generer.py
Un seul mot :             python3 outils/retour.py --mot kpɔ --oui"""
import json,sys,pathlib,unicodedata as U
R=pathlib.Path(__file__).resolve().parent.parent
N=lambda s:U.normalize('NFC',s)
seul=N(sys.argv[sys.argv.index('--mot')+1]) if '--mot' in sys.argv else None
f=R/'docs/mots.json'; brut=f.read_text(encoding='utf-8'); L=json.loads(brut)
A=json.loads((R/'archives/2026-12-26-ancienne-methode/mots.json').read_text(encoding='utf-8'))
sortie=[]; rendus=set()
for e in L:
    m=N(e['mot'])
    if not e.get('article') or (seul and m!=seul): sortie.append(e); continue
    anciennes=[a for a in A if N(a['mot'])==m]
    if not anciennes:      # mot absent de l'archive : on garde l'article
        sortie.append(e); continue
    if m not in rendus:
        rendus.add(m); garde=[x for x in L if N(x['mot'])==m and not x.get('article')]
        sortie+=[a for a in anciennes if a not in garde]
print(len(rendus),'mot(s) rendus à leur ancienne fiche :',', '.join(sorted(rendus)))
print(len(L),'→',len(sortie),'fiches')
if '--oui' in sys.argv:
    f.write_text(json.dumps(sortie,ensure_ascii=False,indent=1)+('\n' if brut.endswith('\n') else ''),encoding='utf-8'); print('Écrit. Lancer maintenant outils/generer.py')
else: print('Essai seulement, rien n\'est écrit (ajouter --oui).')
