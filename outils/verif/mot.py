"""Tous les passages d'un mot dans Projetmina, pour rédiger son article.
Usage : python3 outils/verif/mot.py kpɔ            (lignes les plus courtes d'abord)
        python3 outils/verif/mot.py kpɔ 'déjà|jamais'   (filtrer sur le français)"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import MOTS,PROJET
import json,re,glob,os,unicodedata as U
def k(s):
    s=U.normalize('NFD',s.lower()).replace('\u0303','\u0330').replace('dj','j').replace('ts','c')
    return ''.join(c for c in s if c not in '\u0300\u0301\u0302\u030c*`\\')
q=k(sys.argv[1]); filtre=sys.argv[2] if len(sys.argv)>2 else ''
motif=re.compile(r'(?<![\w\u0330-])'+re.escape(q)+r'(?:na|wo|woa|a)?(?![\w\u0330-])')
print('--- fiches du dictionnaire')
for e in json.load(open(MOTS,encoding='utf-8')):
    if motif.search(k(e['mot'])): print(e['mot'],e.get('num',''),'|',e['cat'],'|',e['sens'][:90],'|',e['ref'],'|',e['statut'])
r=[]
for f in sorted(glob.glob(PROJET+'BFC/*.md')+glob.glob(PROJET+'Semeur/*.md')):
    v=''
    for l in open(f,encoding='utf-8'):
        m=re.match(r'#+ (?:Versets?|Phrase) (\S+)',l)
        if m: v=m[1]
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if l[0]=='|' and len(c)>2 and motif.search(k(c[0])) and (not filtre or re.search(filtre,c[1],re.I)): r.append((len(c[0]),os.path.basename(f)[:-3]+':'+v,c))
print('---',len(r),'lignes d\'alignement (ne jamais tirer un sens d\'une ligne « (?) »)')
for _,v,c in sorted(r,key=lambda x:x[0]): print(v,'|',c[0],'|',c[1][:240])
