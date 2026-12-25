"""Affiche des fiches, puis les lignes d'alignement des AUTRES chapitres (graphie de la Bible : j, c, tilde au-dessus).
Usage : python3 outils/verif/preuves.py luc-12 'mot1,mot2' 'nom=>regex' …"""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
import json,re,glob,sys,unicodedata as U
N=lambda s:U.normalize('NFC',s)
a=[x.split('=>') for x in sys.argv[3:]]
W=[N(x) for x in sys.argv[2].split(',')]
for e in json.load(open(MOTS)):
    if N(e['mot']) in W: print(json.dumps(e,ensure_ascii=False)[:480])
for k,q in a:
    r=[]
    for f in sorted(glob.glob(PROJET+'BFC/*.md')):
        if sys.argv[1] in f: continue
        v=''
        for l in open(f):
            l=N(l)
            if l.startswith('### '): v=l.split()[2] if 'Verset' in l else ''
            if l[0]=='|' and re.search(N(q),l): r.append(f.split('/')[-1][:-3]+':'+v+' '+l[:260].strip())
    print('==',k,len(r)); print('\n'.join(r[:7]))
