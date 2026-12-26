#!/usr/bin/env python3
"""Écrit la liste des mots directement dans docs/index.html (pour Google),
met à jour le nombre de mots dans le titre et la description, et le plan du site.
À lancer après chaque modification de docs/mots.json :  python3 outils/generer.py"""
import json, re, html, unicodedata, pathlib, datetime
R = pathlib.Path(__file__).resolve().parent.parent / "docs"
mots = json.loads((R / "mots.json").read_text(encoding="utf-8"))
page = (R / "index.html").read_text(encoding="utf-8")

ALPHA = "a b d ɖ dj e ɛ f g gb ɣ h x i k kp l m n ny ŋ o ɔ p r s t ts u v w y z".split()
ABREV = dict(re.findall(r'"([^"]+)":"([^"]+)"', re.search(r"const ABREV = \{(.*?)\};", page, re.S).group(1)))
def base(s): return re.sub(r"[̀-ͯ]", "", unicodedata.normalize("NFD", s)).lower()
def lettres(m):
    b = re.sub(r"^[-…( ]+", "", base(m)); out = []; i = 0
    while i < len(b):
        if b[i:i+2] in ALPHA: out.append(b[i:i+2]); i += 2
        else: out.append(b[i]); i += 1
    return out
cle = lambda m: [ALPHA.index(c) if c in ALPHA else 99 for c in lettres(m)]
def abrev(cat):
    doute = cat.endswith("?"); c = re.sub(r"\s*\?$", "", cat)
    return (ABREV.get(c, c) + (" ?" if doute else ""), c + (" (à vérifier)" if doute else ""))
e = html.escape
def phrase(t):  # majuscule au début, point à la fin
    t = t.strip()
    return t[:1].upper() + t[1:] + ("" if re.search(r"[.!?…]\)?$", t) else ".")
# un syntagme verbal est rangé sous son nom, juste après lui
mots.sort(key=lambda m: cle(m.get("nom") or m["mot"]) + [-1] + cle(m.get("verbe") or "") + [-1] + cle(m.get("suite") or ""))
# expression rangée sous son mot principal (champ sous) : même calcul dans la page, fonction ranger
def tete(m, mots):
    h = m["sous"]
    return next((x for x in mots if x is not m and x["mot"] == h["mot"] and (not h.get("cat") or x["cat"] == h["cat"]) and (not h.get("sens") or x["sens"].startswith(h["sens"]))), None)
def ranger(mots):
    par = {}
    for m in mots: par.setdefault(m["mot"], []).append(m)
    for m in mots:
        t = tete(m, par.get(m["sous"]["mot"], [])) if m.get("sous") else None
        if t: t.setdefault("_sous", []).append(m); m["_tete"] = t
ranger(mots)
groupes = {}
for m in mots:
    if not m.get("_tete"): groupes.setdefault((lettres(m.get("nom") or m["mot"]) or [""])[0], []).append(m)
ordre = [l for l in ALPHA if l in groupes]
maj = lambda l: l[:1].upper() + l[1:]
# expressions reliées à chaque mot (même calcul dans la page, fonction relier)
def forme(s): return re.sub(r"[\u0301\u0302\u030c]", "", unicodedata.normalize("NFD", s)).lower()
SANS = re.compile(r"^(particule|pronom|déterminant|conjonction|postposition|numéral)")
def relier(mots):
    par, der, pris = {}, {}, set()
    for m in mots:
        f = [x for x in re.split(r"[\s…,/()!?-]+", forme(m["mot"])) if x]
        if len(f) > 1:
            for x in dict.fromkeys(f): par.setdefault(x, []).append(m)
        else:
            k = forme(m["mot"])
            if m.get("locutions"): pris.add(k)
            if k not in der or not SANS.match(m.get("cat", "")): der[k] = (m, (der[k][1] if k in der else 0) + 1)
            else: der[k] = (der[k][0], der[k][1] + 1)
    for k, (m, n) in der.items():
        l = par.get(k, [])
        if k in pris or not l or len(l) > 120 or SANS.match(m.get("cat", "")): continue
        m["_liees"] = [{"titre": "tous sens confondus" if n > 1 else "", "mots": [{"mot": x["mot"], "sens": x["sens"].split(",")[0].split(";")[0].strip()} for x in l if x.get("_tete") is not m]}]
        if not m["_liees"][0]["mots"]: del m["_liees"]
relier(mots)
def entree(m):
    c, l = abrev(m["cat"]) if m.get("cat") else ("", "")
    acc = m.get("acceptions") or [{"sens": m["sens"], "exemples": [{"mina": m["exemple"], "trad": m.get("trad"), "ref": m.get("ref")}] if m.get("exemple") else []}]
    s = f'<div class="entree"><span class="mot">{e(m.get("nom") or m["mot"])}</span>'
    if m.get("num"): s += f'<sup class="num">{m["num"]}</sup>'
    if m.get("verbe"): s += f' <span class="verbe">({e(m["verbe"])} –{" " + e(m["suite"]) if m.get("suite") else ""})</span>'
    if c: s += f' · <abbr class="cat" title="{e(l)}" data-long="{e(l)}">{e(c)}</abbr>'
    par_sens = any(a.get("statut") for a in acc)  # article par mot : un statut par sens
    if par_sens: pass
    elif m["statut"] == "confirmé": s += ' <span class="badge">confirmé</span>'
    elif m["statut"] == "proposé": s += ' <span class="badge prop">proposé</span>'
    if m.get("litt"): s += f' <span class="litt">({e(m["litt"])})</span>'
    for i, a in enumerate(acc, 1):
        s += '<div class="sens">' + (f'<b>{i}</b> ' if len(acc) > 1 else "") + e(a["sens"])
        if a.get("var"): s += f' <span class="var">(var. {e(a["var"])})</span>'
        if a.get("lome"): s += f' <span class="var">(à Lomé : {e(a["lome"])})</span>'
        if a.get("statut") in ("confirmé", "attesté"): s += f' <span class="badge{" att" if a["statut"] == "attesté" else ""}">{a["statut"]}</span>'
        s += '</div>'
        if a["exemples"]:
            s += '<ul class="ex">'
            for x in a["exemples"]:
                s += f'<li><i>{e(phrase(x["mina"]))}</i>'
                if x.get("trad"): s += f' <span class="trad">{e(phrase(x["trad"]))}</span>'
                if x.get("ref"): s += f' <span class="ref">{e(x["ref"])}</span>'
                s += '</li>'
            s += '</ul>'
    if not any(a["exemples"] for a in acc): s += f'<div class="ref">Source : {e(m["ref"])}</div>'
    locs = m.get("locutions") or m.get("_liees")
    if locs:
        n = sum(len(g["mots"]) for g in locs)
        s += f'<details class="locs"><summary>{"Par thème" if m.get("locutions") else "Voir aussi"} ({n})</summary>'
        for g in locs:
            s += '<p>' + (f'<b>{e(g["titre"])} :</b> ' if g["titre"] else "") + " · ".join(f'<button type="button" class="loc" data-mot="{e(x["mot"])}">{e(x["mot"])}</button> {e(x["sens"])}' for x in g["mots"]) + '</p>'
        s += '</details>'
    if m.get("_sous"): s += f'<details class="locs"><summary>Expressions ({len(m["_sous"])})</summary>' + "".join(entree(x) for x in m["_sous"]) + '</details>'
    return s + '</div>'
liste = "".join(f'<h2 id="l-{l}">{maj(l)}</h2>' + "".join(entree(m) for m in groupes[l]) for l in ordre)
boutons = "".join(f'<a href="#l-{l}">{maj(l)}</a>' for l in ordre)
n = len(mots); nb = f"{n:,}".replace(",", " ")
page = re.sub(r'<div class="compte" id="compte">.*?</div>', f'<div class="compte" id="compte">{n} mots dans le dictionnaire</div>', page, flags=re.S)
page = re.sub(r'<div class="lettres" id="lettres">.*?</div>\n', f'<div class="lettres" id="lettres">{boutons}</div>\n', page, flags=re.S)
page = re.sub(r'<div id="liste">.*?</div>\n\n  <footer>', lambda _: f'<div id="liste">{liste}</div>\n\n  <footer>', page, flags=re.S)
page = re.sub(r"\d[\d  ]* mots mina", f"{nb} mots mina", page)
(R / "index.html").write_text(page, encoding="utf-8")
URL = "https://miss-mina-ewe.github.io/dictionnaire-mina/"
(R / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{URL}clavier/</loc></url>\n  <url><loc>{URL}</loc><lastmod>{datetime.date.today()}</lastmod></url>\n</urlset>\n', encoding="utf-8")
print(n, "mots écrits dans la page")
