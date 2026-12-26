# Suivi de la vérification

À lire en premier, avec le `README.md`, pour reprendre le travail dans une nouvelle conversation. Pas besoin des anciens échanges.

## Où on en est (26 décembre 2026)
- Marc 1-16 et Luc 1-18 vérifiés, appliqués et envoyés. **Prochain chapitre : Luc 19.**
- 3241 fiches.
- Paires qui ne diffèrent que par la voyelle du début : triées et appliquées (voir plus bas).

## Méthode, chapitre par chapitre
1. Lire l'alignement du chapitre ligne par ligne (`Projetmina/BFC/luc-19.md`, dépôt privé, en lecture seule) et comparer chaque fiche.
2. Montrer à l'autrice les corrections proposées, en français (tableau ou listes courtes), **sans rien modifier**, et finir par une seule question d'accord.
3. Seulement après son « oui » : appliquer, lancer `python3 outils/generer.py`, recontrôler, envoyer sur `main`, mettre à jour la dernière ligne du README et ce fichier.
4. Court compte rendu, puis proposer le chapitre suivant.

Avant l'envoi, relire aussi les règles du README pour chaque ajout : exemple de moins de 10 mots, verbe + nom = `syntagme verbal`, `confirmé` seulement si le mot lui-même est vu dans deux passages.

Ne jamais tirer un sens d'une ligne marquée « (?) ». Avant d'annoncer un mot absent, toujours le chercher avec `cherche.py` (des doublons ont été créés autrefois faute de l'avoir fait).

## Outils (`outils/verif/`)
Cloner `Projetmina` à côté de ce dépôt (ou définir la variable `PROJETMINA`). Lancer depuis la racine du dépôt :

| Commande | Rôle |
|---|---|
| `python3 outils/verif/fiches.py Luc 19` | fiches qui citent le chapitre |
| `python3 outils/verif/compare.py Luc 19` | gloses absentes du dictionnaire ; sens et statuts comparés |
| `python3 outils/verif/cherche.py 'mot1\|mot2'` | un mot existe-t-il déjà (sans tenir compte des tons et des espaces) ? |
| `python3 outils/verif/regex.py '^kpɔ'` | recherche par expression régulière |
| `python3 outils/verif/preuves.py luc-19 'mot' 'nom=>regex'` | autres passages, pour passer en `confirmé` |
| `python3 outils/verif/exemples.py` | chaque exemple contre son verset |
| `python3 outils/verif/traductions.py` | chaque traduction contre le français du verset |
| `python3 outils/verif/doublons.py` | mots qui ne diffèrent que par les tons ou les espaces |
| `python3 outils/verif/initiales.py` | mots qui ne diffèrent que par la voyelle du début |

`edition.py` contient les fonctions pour corriger `mots.json` par script (exemple en tête du fichier).

### Fausses alertes connues
- `exemples.py` : 19 signalements (1 Rois 7:31 ×3, Genèse 10:19, Jérémie 49:10, Job 33:23, Luc 10:1, Marc 1:12, 1:22, 1:35, 3:19, 4:33, 4:41 ×2, 6:56 ×3, Psaumes 142:7 ×2). Au-delà de 19, il y a une vraie erreur à chercher.
- `traductions.py` : 5 signalements (*ɖo* Genèse 1:1 ; *bubu* Luc 15:1, titre ; *màdjè* Luc 14:15, titre ; *we ènu na* Luc 6:35 ; *hṵ … mè* Luc 9:18, titre).

## Paires : voyelle du début (trié le 25 décembre 2026)
Règle : même mot et même nature = une seule fiche, sous la forme avec voyelle, l'autre en variante (`var`, ou `lome` pour l'usage de Lomé).
`initiales.py` affiche encore 10 paires, gardées séparées d'accord avec l'autrice : *ɖewo / èɖéwó*, *dji / èdji*, *godo / égódó*, *hia̰ / èhia̰*, *xòmètɔ / àxomètɔ*, *tǎmè / ètǎmè*, *tǎmè / èta mè*, *vuɛ̰ / èvuɛ̰*, *yómè / e yomè*, *za̰ gbè / àzǎ̰gbè*. Au-delà de 10, il y a un nouveau doublon à trier.

## Gardés séparés, d'accord avec l'autrice
*fa / fà / fǎ*, *kɔ̀* (homographes), *màma / mama̰*, *fɔ / fɔ̰*, *vɔ / vɔ̀*, *ye tɔ̀ / yè tɔ̀*, *ɖo tèpe / ɖo … tèpe*, *doŋùkpɛ̰ / do ŋùkpɛ̰*, *ènɔ̀ / ènɔ*, *àwà / àwàda* (aile), *màdje / màdjè* (grâce / indigne).

## Questions pour l'autrice
- Dit-on *ŋlɔ̀ àba* pour « rouler la natte » (Marc 2:9, Luc 5:24, marqué « (?) ») ?
- *kpo* existe-t-il pour « regarder » (Marc 8:33), ou est-ce *kpɔ* ?

## À revoir plus tard
- *-nɔ̀* (propriétaire) : fiche à revoir à Genèse 16.
- *ɖo*, Genèse 1:1 : traduction de l'exemple.
- *xe* « rattraper » : à Genèse 44.
- *àgɔ̀sɔ* « fiancée » : à Cantique 1.
- Luc 11, laissés de côté car « (?) » : *ɖo ènutè*, *va tù*, *da̰ to*, *djɔ̀ vuɛ̰*, *ɖèti mu … ò*, *ɖè èkɔ̀ lè … ŋuti*, *nɔ̀ èxa mè na*.
- Luc 12, laissés de côté car « (?) » : *ɖèkpa*, *àgṵ tòpò*, *vlo*, *ɖì ɖo e mè*, *ɖe xòmèku*, *gbèsɔ̀sɔɛ*, *hɔ̰nuvi*.
- Luc 13, laissés de côté car « (?) » : *xa gòbà*, *klu*, *àɖìkunuwɔ̀tɔ*.
- Luc 14, laissé de côté car « (?) » : *ɖe kpò ye*.
- Luc 18, laissés de côté car « (?) » : *èdjì ɖè lè pò na*, *mu sɔ èɖe lè e mè na*.
