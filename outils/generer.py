#!/usr/bin/env python3
"""Écrit une liste simple des mots dans docs/index.html (pour Google et les navigateurs sans JavaScript),
met à jour le nombre de mots dans le titre et la description, et le plan du site.
La présentation complète des articles est faite par la page elle-même, à partir de docs/mots.json.
À lancer après chaque modification de docs/mots.json :  python3 outils/generer.py"""
import json, re, html, unicodedata, pathlib, datetime
R = pathlib.Path(__file__).resolve().parent.parent / "docs"
mots = json.loads((R / "mots.json").read_text(encoding="utf-8"))
page = (R / "index.html").read_text(encoding="utf-8")
ALPHA = "a b d ɖ dj e ɛ f g gb ɣ h x i k kp l m n ny ŋ o ɔ p r s t ts u v w y z".split()
def cle(m):
    b = re.sub(r"[\u0300-\u036f]", "", unicodedata.normalize("NFD", m)).lower(); b = re.sub(r"^[^a-zɖɛɣŋɔ]+", "", b); out = []; i = 0
    while i < len(b):
        k = 2 if b[i:i+2] in ALPHA else 1
        out.append(ALPHA.index(b[i:i+k]) if b[i:i+k] in ALPHA else 99); i += k
    return out
e = html.escape
def entree(m):
    acc = m.get("acceptions") or [{"sens": m["sens"], "exemples": [{"mina": m["exemple"], "trad": m.get("trad")}] if m.get("exemple") else []}]
    s = f'<article><h2>{e(m["mot"])}</h2><span class="cat">{e(m.get("nature") or m["cat"])}</span>'
    for a in acc:
        s += f'<p><b>{e(a["sens"])}</b>' + "".join(f' <i>{e(x["mina"])}</i> {e(x.get("trad") or "")}' for x in a["exemples"]) + '</p>'
    return s + '</article>'
liste = "".join(entree(m) for m in sorted(mots, key=lambda m: cle(m["mot"])))
n = len(mots); nb = f"{n:,}".replace(",", " ")
page, k = re.subn(r'<div id="liste">.*?</div>\n\n  <button id="plus"', lambda _: f'<div id="liste">{liste}</div>\n\n  <button id="plus"', page, flags=re.S)
assert k == 1, "liste introuvable dans index.html"
page = re.sub(r"\d[\d  ]* mots mina", f"{nb} mots mina", page)
(R / "index.html").write_text(page, encoding="utf-8")
URL = "https://miss-mina-ewe.github.io/dictionnaire-mina/"
(R / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{URL}clavier/</loc></url>\n  <url><loc>{URL}</loc><lastmod>{datetime.date.today()}</lastmod></url>\n</urlset>\n', encoding="utf-8")
print(n, "mots écrits dans la page")
