"""Verse dans docs/mots.json les phrases validées du lot en cours (docs/valider/lot.json).
Usage : python3 outils/verif/verser.py reponses.txt   (le texte copié depuis la page Oui / Non)
Oui : la phrase est versée. Non avec correction (→) : la correction est versée, sa traduction reste à relire.
Dit (question « Comment le dis-tu ? ») : listé, à verser à la main après avoir vérifié les tons.
Non sans correction ou phrase passée : rien n'est versé, la phrase est listée."""
import json,re,sys
from edition import *
lot=json.load(open(DEPOT/'docs/valider/lot.json',encoding='utf-8')); t=N(open(sys.argv[1],encoding='utf-8').read())
assert re.search(r'Lot (\d+)',t).group(1)==str(lot['lot']),'réponses d’un autre lot'
R={int(n):(r,m.strip(),(c or '').strip()) for n,r,m,c in re.findall(r'^(\d+)\. (OUI|NON|DIT) \| (.*?)(?: → (.*))?$',t,re.M)}
k=0
for p in lot['phrases']:
    r,m,c=R.get(p['n'],('PASSÉE',p['mina'],'')); assert m==(p['mina'] or p['trad']) or r=='PASSÉE',p['n']
    if p.get('q'): print('À VERSER À LA MAIN |' if c else 'SANS RÉPONSE |',p['mot'],'|',p['trad'],'→',c); continue
    if r!='OUI' and not c: print(r,'|',m); continue
    if c: print('CORRIGÉE |',m,'→',c,'|',p['trad'])
    L2=[(e,a) for e in L if N(e['mot'])==p['mot'] for a in (e.get('acceptions') or [None]) if (a or e)['sens']==p['sens'] or not p['sens']]
    assert len(L2)==1,(p['n'],len(L2)); e,a=L2[0]; x=ex(c or m,p['trad'],'')
    if a is None:
        a=dict(sens=e['sens'],statut=e['statut'],exemples=[x]+([cur(e)] if e['exemple'] else [])); e['acceptions']=[a]
    elif x not in a['exemples']: a['exemples'].insert(0,x)
    if e['acceptions'][0] is a: e['exemple'],e['trad'],e['ref']=x['mina'],x['trad'],''
    k+=1
print(k,'phrases versées'); enregistrer()
