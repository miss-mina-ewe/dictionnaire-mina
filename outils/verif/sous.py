"""Contrôle des expressions rangées sous leur mot principal (champ `sous`).
`sous` = {"mot"}, plus "cat" puis "sens" (début du sens) si des homographes l'exigent.
Usage : python3 outils/verif/sous.py          (n'a pas besoin de Projetmina)"""
import json,pathlib
L=json.loads((pathlib.Path(__file__).resolve().parents[2]/'docs/mots.json').read_text(encoding='utf-8'))
def tetes(m):
    h=m['sous']; return [x for x in L if x is not m and x['mot']==h['mot'] and (not h.get('cat') or x['cat']==h['cat']) and (not h.get('sens') or x['sens'].startswith(h['sens']))]
err=n=0; seules=[]
for m in L:
    if m.get('sous'):
        n+=1; t=tetes(m)
        if len(t)!=1: err+=1; print('!',m['mot'],':',len(t),'mots principaux possibles',m['sous'])
        elif t[0].get('sous'): err+=1; print('!',m['mot'],': son mot principal',t[0]['mot'],'est lui-même rangé ailleurs')
    elif m['cat']=='expression': seules.append(m['mot'])
print(n,'expressions rangées,',err,'erreur(s)'); print(len(seules),'sans mot principal :',' ; '.join(seules))
