"""Contrôle des articles rédigés par mot (champ `article`) :
statut de chaque sens, preuves retrouvées dans Projetmina, expressions reliées à une fiche.
Usage : python3 outils/verif/articles.py"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open(ICI+'exemples.py',encoding='utf-8').read())
mots={U.normalize('NFC',e['mot']) for e in L}; err=0; n=0
def dire(*a):
    global err; err+=1; print('!',*a)
for e in L:
    if not e.get('article') and not any(a.get('preuves') for a in e.get('acceptions',[])): continue
    n+=1; q=no(conv(e['mot'])); morceaux=[x for x in re.split(r'[ ]+',q) if x not in('x',)]
    for a in e['acceptions']:
        p=a.get('preuves') or []
        if a.get('statut') not in ('confirmé','attesté','usage','proposé','grammaire'): dire(e['mot'],a['sens'],': statut manquant')
        if a.get('statut')=='confirmé' and len(set(p))<2 and not a.get('repris'): dire(e['mot'],a['sens'],': confirmé avec moins de deux preuves')
        if not a['exemples'] and a.get('statut') in ('confirmé','attesté') and (e.get('ref') or '')[:4]!='Gram': dire(e['mot'],a['sens'],': pas d\'exemple')
        for r in p:
            if any(x.get('ref')==r for x in a['exemples']): continue   # déjà contrôlé par exemples.py
            m=re.match(r'(.+?) (\d+):(\d+)$',r); b=m and B.get(m[1]); f=f'{b}-{int(m[2]):02d}' if b else m and O.get(m[1],m[1])
            t=VV.get((f,int(m[3])),'') if m else ''
            if r.startswith(('Grammaire','Cantique')): continue
            if len(morceaux)>1 and all(x in no(t) for x in morceaux): continue   # expression : tous ses morceaux
            if any(a.get(c) and all(x in no(t) for x in no(conv(a[c])).split()) for c in('var','lome')): continue
            if q.strip('- ') in no(t): continue   # y compris dans un mot composé
            if not re.search(rf'(?<!\w){re.escape(q)}(na|a|wo|woa)?(?!\w)',no(t)): dire(e['mot'],a['sens'],': mot introuvable en',r)
    for g in e.get('locutions',[]):
        for x in g['mots']:
            if U.normalize('NFC',x['mot']) not in mots: dire(e['mot'],': expression sans fiche :',x['mot'])
print(n,'articles contrôlés,',err,'erreur(s)')
