"""Prépare un lot de phrases pour la page Oui / Non (docs/valider/lot.json).
Usage : python3 outils/verif/lot.py NUMÉRO phrases.txt   (une ligne : mot|sens|phrase mina|traduction ; sens vide s'il n'y en a qu'un ;
phrase mina vide = question « Comment le dis-tu ? »)"""
import json,sys
from edition import *
o=[]; pb=0
for i,l in enumerate(open(sys.argv[2],encoding='utf-8'),1):
    m,s,a,f=l.rstrip('\n').split('|'); m=N(m)
    ok=[x['sens'] for e in L if N(e['mot'])==m for x in (e.get('acceptions') or [e]) if not s or x['sens']==s]
    if len(ok)!=1:
        pb+=1; print('À préciser :',m,'|',s,'|',[x['sens'] for e in L if N(e['mot'])==m for x in (e.get('acceptions') or [e])]); continue
    o.append(dict(n=i,mot=m,sens=ok[0],mina=N(a),trad=f,**({} if a else dict(q=True))))
assert not pb
(DEPOT/'docs/valider/lot.json').write_text(json.dumps(dict(lot=int(sys.argv[1]),phrases=o),ensure_ascii=False,indent=1),encoding='utf-8'); print(len(o),'phrases')
