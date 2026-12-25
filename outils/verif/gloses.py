"""Relevé des gloses des alignements. Utilisé par compare.py."""
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from chemins import ICI,MOTS,PROJET
exec(open(ICI+'exemples.py').read().split("for f in sorted(res)")[0])
low=lambda s:no(conv(s))
idx=collections.defaultdict(list)
for e in L:
    fs=[e['mot'],e['mot']+' '+e.get('suite','')]+[a[k] for a in e.get('acceptions',[]) for k in('var','lome') if a.get(k)]+([e['lome']] if e.get('lome') else [])
    for f in fs:
        for p in [f]+re.split(r' / |, ',f): idx[low(p)].append(e)
# gloses *mot* = sens par chapitre
G=collections.defaultdict(list)
for (b,h),(l,rows) in V.items():
    m=re.match(r'#+ .*?[Vv]ersets? (\d+)',h); n=m[1] if m else '?'
    for r in rows:
        c=[x.strip() for x in r.strip().strip('|').split(' | ')]
        if len(c)<2 or c[0]=='Mina' or c[0].startswith('--'): continue
        G[b].append((n,c[0],None,c[1],'(?)' in c[1]))
        for m in re.finditer(r'\*([^*]+)\*(?: \([^)]*\))? = ([^;+()*]+)',c[1]): G[b].append((n,m[1],1,m[2].strip(' ,'),'(?)' in c[1]))
ST=set('le la les de du des un une et ou en a au aux d l se s à ce qui que dans sur pour par avec être faire il ils elle son sa ses quelque chose qn qch'.split())
def ws(s): return {w[:5] for w in re.findall(r'\w+',U.normalize('NFC',s.lower())) if w not in ST and len(w)>1}
gl=collections.defaultdict(set); unc=collections.defaultdict(list)
for b in G:
    for n,w,k,s,q in G[b]:
        gl[low(w)]|=ws(s)
        unc[low(w)].append((b,n,q,s))
bad=[];only=[]
for e in L:
    if e['statut'] in('grammaire','usage'): continue
    k=low(e['mot']); g=gl.get(k)
    if g and not (g&ws(e['sens'])): bad.append(e)
    u=unc.get(k)
    if u and all(x[2] for x in u): only.append((e,u))
print('--- sens sans recoupement',len(bad),'; toujours (?)',len(only))
for e in bad: print(e['mot'],'|',e['sens'][:80],'|',e['ref'],'||',' / '.join(x[3][:50] for x in unc[low(e['mot'])][:3]))
print('--- (?)')
for e,u in only: print(e['mot'],'|',e['sens'][:60],'|',e['ref'],e['statut'],'||',u[0][0],u[0][1],u[0][3][:110])
print('--- manquants par chapitre')
for b in sorted(G):
    s={}
    for n,w,k,g,q in G[b]:
        if k and not q and low(w) not in idx and '-' != w[0] and '…' not in w: s.setdefault(low(w),f'{n} {w}={g[:30]}')
    print(b,len(s), end='; ')
