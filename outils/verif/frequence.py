"""Liste des 300 mots les plus fréquents de Projetmina, à traiter par mot.
Écrit LISTE-300.md ; un mot est « fait » quand sa fiche porte le champ `article`.
Usage : python3 outils/verif/frequence.py"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET,DEPOT
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open(ICI+'base.py',encoding='utf-8').read())
F=collections.defaultdict(list)
for e in L:
    if ' ' in e['mot'] or '…' in e['mot'] or e['mot'].startswith('-'): continue
    F[conv(e['mot'])].append(e)
n=collections.Counter()
for (b,h),(l,rows) in V.items():
    m=re.match(r'#+ (?:Versets?|Phrase)[^:]*: ?(.*)',h)
    if not m: continue
    for w in conv(m[1]).split():
        c=next((x for x in [w]+[w[:-len(s)] for s in ('woa','wo','na','a') if w.endswith(s) and len(w)>len(s)+1] if x in F),None)
        if c: n[c]+=1
top=[c for c,_ in n.most_common(300)]
G=[('Verbes',lambda c:c.startswith('verbe')),('Noms',lambda c:c.startswith('nom')),('Autres mots',lambda c:True)]
reste=list(top); faits=0
o=['# Les 300 mots les plus fréquents','',"Comptés dans les versets alignés de Projetmina. Ordre de travail : verbes, puis noms, puis autres mots, du plus fréquent au plus rare.","Fichier écrit par `python3 outils/verif/frequence.py` : ne pas le modifier à la main. Les mots écrits de la même façon (homographes) sont comptés ensemble ; le nombre est donc une indication, pas une mesure exacte.",'']
for t,g in G:
    s=[c for c in reste if g(max(F[c],key=lambda e:e['statut']=='confirmé')['cat'])]; reste=[c for c in reste if c not in s]
    o+=[f'## {t} ({len(s)})','','| Fait | Mot | Sens actuels | Passages |','|---|---|---|---|']
    for c in s:
        fait=any(e.get('article') for e in F[c]); faits+=fait
        o.append(f"| {'✅' if fait else ''} | {' / '.join(dict.fromkeys(e['mot'] for e in F[c]))} | {' ; '.join(e['sens'][:60] for e in F[c][:3])} | {n[c]} |")
    o.append('')
o.insert(4,f'\n**Avancement : {faits} mots faits sur {len(top)}.**')
(DEPOT/'LISTE-300.md').write_text('\n'.join(o),encoding='utf-8'); print(faits,'faits sur',len(top))
