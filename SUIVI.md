# Suivi du dictionnaire

À lire en premier, avec le `README.md`, pour reprendre le travail dans une nouvelle conversation. Pas besoin des anciens échanges.

## Une seule conversation à la fois
**Précision du 27 décembre 2026 :** l'autrice change de conversation tous les un ou deux chapitres, pour alléger sa consommation. La même conversation fait l'alignement puis le dictionnaire (marche à suivre : partie « Méthode » du `README.md` de `Projetmina`). Tout ce qu'il faut savoir est dans les dépôts : lire peu, seulement les lignes utiles.

Depuis le 26 décembre 2026, à la demande de l'autrice, le travail des deux conversations est réuni : **une seule conversation travaille sur ce dépôt**, avec une seule méthode, celle de ce fichier. Au début : `git pull` des deux dépôts, puis lire ce fichier. Si une autre conversation a envoyé quelque chose entre-temps, repartir de sa version ; ne jamais l'écraser, ne jamais utiliser `push --force`.

## Où on en est (2 janvier 2027)
- **5089 fiches**, dont 394 fiches rédigées en articles (champ `article`). Mots les plus fréquents : 298 faits sur 300 (`LISTE-300.md`).
- **Chapitres** : Marc 1-16, Luc 1-19, Actes 11-28, Tobit 1-14 et 1 Samuel 1-20 relus ligne par ligne ; Luc 20-24, Actes 1-10, Genèse 1-50 et passages isolés passés au relevé (`restes.py`, `statuts.py`), puis triés à la main. Les sens de Marc et Luc 1-19 signalés par le relevé sont triés aussi.
- **Actes terminé** (chapitres 1 à 28). **Tobit terminé** (chapitres 1 à 14, versés le 29 décembre 2026). **1 Samuel terminé** (chapitres 1 à 31, versés le 29 décembre 2026). **2 Samuel terminé** (chapitres 1 à 24, versés le 31 décembre 2026). **1 Rois terminé** (chapitres 1 à 22, versés le 2 janvier 2027). Prochain livre : les Proverbes, à partir du chapitre 1 (textes déjà dans `Projetmina`, dans les zips `Elododo.zip` et `Proverbes.zip`).
- **En attendant : perfectionner les articles un à un**, verbes d'abord (expressions classées par thème dans `locutions`, comme *do* et *kpɔ* ; exemples plus parlants), dans l'ordre de `LISTE-300.md`. Faits avec 1 Rois 5-6 : *àŋɛ̀*, *àmì*, *àgbó*, *vɔsa*. Faits avec 1 Rois 7-8 : *ènyì*, *hotu*, *zòɖùɖu*, *hṵbonɔ*, *àgɔ̀*. Faits avec 1 Rois 9-10 : *sumɔ*, *èwui*, *nana*, *sìká*. Faits avec 1 Rois 11-12 : *àhùa*, *àhùaga*, *dogò*, *àhùakɔ̰*, *ɖèkadjɛ*. Faits avec 1 Rois 13-14 : *ga̰kea*, *ɖì³* (enterrer), *vòdu*, *gba̰da̰gba̰*, *blibo*. Faits avec 1 Rois 15-16 : *nɔ̀tè*, *fɔ̰̌*, *tsrɔ̰*, *àkpa*. Faits avec 1 Rois 17-18 : *kuefa̰*, *wla*, *ze*, *vɔsakpe* (pris hors de la liste : tous les mots de `LISTE-300.md` présents dans ces chapitres étaient déjà faits). Faits avec 1 Rois 19-20 : *fàfa* et *bùbùtɔ* (nouveaux articles), *si¹* (fuir), *gble*, *kpe* et *bla* (articles complétés : sens, preuves, expressions classées dans `locutions`). Faits avec 1 Rois 21-22 : *xómá* et *gba̰* (nouveaux articles, tous deux entrés dans la liste avec ces chapitres), *kplɔ̀¹* (conduire), *djèsi* et *gblɔ̰* (articles complétés).

## La note « À lire avant d'utiliser ce dictionnaire » (29 décembre 2026)
- **Demande de l'autrice :** n'y garder que ce dont le lecteur a réellement besoin. Ne pas y remettre la méthode d'alignement, l'ordre alphabétique, l'origine des tons ni les détails sur l'autrice.
- **Contenu actuel :** Fiabilité, Orthographe, Tons, Écriture pédagogique et écriture courante, Lire un article, Mina de Lomé, Sources (la mention que la Bible « a été d'une grande aide » reste).
- **Tons :** le dictionnaire sera, avec le temps, entièrement en écriture pédagogique. En attendant, une voyelle sans accent a un ton pas encore vérifié ; elle n'est pas forcément basse. La règle de l'écriture courante vient de la charte (`4_charte/charte_gbe_nlonlo.md`, dépôt `projet-ewe-mina`).
- **Retiré de la page :** les six règles de lecture des tons dans une phrase (Ako et de Barros, § 7 et § 125-128). Elles se retrouvent dans l'ancienne page : `git show df22f5d:docs/index.html`. Une petite page à part pour les apprenants a été proposée, sans réponse de l'autrice.

## *à¹* et *à²* (29 décembre 2026)
La fiche *à* est séparée en deux, avec l'accord de l'autrice : *à¹*, `particule interrogative` (Marc 14:19, Marc 7:18, Actes 12:15) ; *à²*, `particule de subordination` (part. sub.), qui ferme un groupe en « si » ou « quand » (Luc 18:26, Luc 16:27). À vérifier : le nom de la catégorie de *à²* dans la grammaire d'Ako et de Barros, et un exemple de *à²* avec « quand ».

## Google et la suite du site (28 décembre 2026)
Décisions de l'autrice : **on continue comme avant, avec le lien GitHub.** Ne pas lui reproposer ces sujets tant qu'elle n'en parle pas.
- **État :** Google a lu la page le 17 décembre 2026 et ne l'a pas gardée (« Explorée, actuellement non indexée »). Rien ne bloque côté technique (robots, sitemap, titre, description, balise de vérification contrôlés). Le lien du dictionnaire est aussi sur la chaîne YouTube de l'autrice.
- **Ne jamais supprimer ni remplacer le dictionnaire** (la page unique avec la recherche) : d'autres pages ne peuvent que s'y ajouter.
- **En réserve, non publié :** 30 pages en plus, écrites par script à partir de `docs/mots.json` et reliées depuis le bas de la page d'accueil (nombres, famille, corps, 26 pages de lettres, une page de lettres rares). Pas dans le dépôt ; à refaire si elle le demande.
- **En réserve :** adresse à elle (nom de domaine), à voir quand le dictionnaire sera plus avancé ; page « Eto en mina » (*èto* oreille, *èto* montagne, *ètó* beau-père, *ètɔ́* père, *ètɔ̀* rivière), car la réponse de Google mélange ces mots.
- **Wiktionnaire :** pas maintenant. La langue y est appelée « gen » ; sa licence CC BY-SA permet l'usage commercial, sans retour possible : rien n'y est mis sans l'accord exprès de l'autrice.
- **Tons, avis de l'autrice :** dans l'écriture courante, noter seulement les accents autres que le bas. Le dictionnaire garde tous les accents.

## La méthode : le chapitre pour trouver, le mot pour rédiger
0. **Avant de verser un chapitre, relire ses gloses** : comparer chaque mot connu avec les autres chapitres et corriger d'abord `Projetmina` (Actes 15-16 contenaient environ 65 gloses fausses ou douteuses).
1. **Lire un chapitre** ligne par ligne et comparer chaque fiche (`fiches.py`, `compare.py`, `cherche.py`).
2. **Classer ce qu'on trouve** : mot nouveau et simple = petite fiche ; sens vu une 2ᵉ fois = verset ajouté aux `preuves` et `confirmé` ; mot important à plusieurs sens = son article est perfectionné, à partir de tous les chapitres (2 ou 3 par chapitre, pas plus), en suivant « Le trajet d'un mot ».
3. **Appliquer, contrôler, publier** directement, sans attendre l'accord de l'autrice.
4. **Lui donner un court bilan** après la publication.

## Le rôle de chaque dépôt
- **`Projetmina` (privé, lecture seule ici) : la source.** `BFC/` = les mots, leurs sens et leurs versets ; *Remarques* des chapitres et `README.md` = les règles de la langue ; `sources/` et `outils/tons-ako-de-barros.md` = la grammaire et les tons ; `INCERTITUDES.md` = les lignes « (?) » par fichier.
- **`dictionnaire-mina` (public) : le résultat.** `docs/mots.json` = les articles ; le site = ce que les gens lisent.

**Règle :** aucun sens tiré de la Bible n'entre ici s'il n'est pas dans `Projetmina`. Une erreur se corrige d'abord dans `Projetmina`, puis ici. Les mots de Lomé (`usage`), de la grammaire (`grammaire`) et des contributeurs (`proposé`) gardent leur propre statut.

## Le trajet d'un mot
1. **Choisir** le mot suivant de `LISTE-300.md`. S'il a des homographes, les traiter ensemble.
2. **Chercher** tous ses passages : `mot.py`, puis les remarques des chapitres et la grammaire.
3. **Trier les sens**, un numéro par sens, du plus courant au plus rare. Une forme conjuguée n'est pas un sens. Le sens d'une expression n'est pas un sens du mot.
4. **Classer chaque sens** : vu dans deux passages = `confirmé` ; vu une fois = `attesté` ; marqué « (?) » = il reste dans `Projetmina`. Noter les versets dans `preuves`.
5. **Rédiger** : un ou deux exemples courts et traduits par sens (moins de 10 mots) ; expressions reliées dans `locutions`. La fiche complète d'une expression verbe + nom reste sous le nom.
6. **Contrôler** : `articles.py`, `exemples.py`, `traductions.py`, `doublons.py`.
7. **Publier** directement : `generer.py`, `frequence.py`, envoi sur `main`, mise à jour de ce fichier.

## Nouveau chapitre aligné
- **Sens nouveau et sûr d'un mot existant :** ajouter une acception à son article, en `attesté`. Pas de nouvelle fiche.
- **Sens déjà là, vu une seule fois :** ajouter le verset aux `preuves` et passer en `confirmé`.
- **Sens marqué « (?) » :** il reste dans `Projetmina`.
- **Passage qui contredit un sens :** corriger `Projetmina`, puis l'article, et le dire dans le résumé.
- **Sens sans aucun lien avec les autres :** c'est sans doute un homographe (*ènu* bouche / *ènu* chose) : article à part.
- **Mot nouveau :** fiche simple, puis article complet s'il devient fréquent.

Un article « fait » est à jour avec les chapitres déjà alignés ; il n'est jamais fermé.

## Accord de l'autrice
- **Publier sans attendre son « oui »** (décision du 26 décembre 2026). Elle apprend aussi le mina avec ce dictionnaire : ce sont les preuves qui garantissent les sens, pas elle.
- Après chaque publication : un court résumé (mots faits, sens douteux mis de côté, contradictions).
- **Demander son accord seulement** pour supprimer ou fusionner des fiches, retirer un sens, ou changer une règle (écriture, tons, statuts).

## Outils (`outils/verif/`)
Cloner `Projetmina` à côté de ce dépôt (ou définir la variable `PROJETMINA`). Lancer depuis la racine du dépôt :

| Commande | Rôle |
|---|---|
| `python3 outils/verif/mot.py kpɔ` | **tous les passages d'un mot** dans Projetmina, et ses fiches |
| `python3 outils/verif/articles.py` | contrôle des articles : statuts, preuves, expressions reliées |
| `python3 outils/verif/frequence.py` | refait `LISTE-300.md` |
| `python3 outils/verif/fiches.py Luc 19` | fiches qui citent le chapitre |
| `python3 outils/verif/compare.py Luc 19` | gloses absentes du dictionnaire ; sens et statuts comparés |
| `python3 outils/verif/cherche.py 'mot1\|mot2'` | un mot existe-t-il déjà (sans tenir compte des tons et des espaces) ? |
| `python3 outils/verif/regex.py '^kpɔ'` | recherche par expression régulière |
| `python3 outils/verif/preuves.py luc-19 'mot' 'nom=>regex'` | autres passages, pour passer en `confirmé` |
| `python3 outils/verif/exemples.py` | chaque exemple contre son verset |
| `python3 outils/verif/traductions.py` | chaque traduction contre le français du verset |
| `python3 outils/verif/restes.py absents actes` | gloses sûres absentes du dictionnaire (`absents`) ou dont le sens n'y est pas (`sens`), par début de nom de chapitre |
| `python3 outils/verif/statuts.py` | fiches `attesté` vues dans deux passages ou plus : à relire avant de passer en `confirmé` |
| `python3 outils/verif/doublons.py` | mots qui ne diffèrent que par les tons ou les espaces |
| `python3 outils/verif/initiales.py` | mots qui ne diffèrent que par la voyelle du début |

`edition.py` contient les fonctions pour corriger `mots.json` par script (exemple en tête du fichier).

### Fausses alertes connues
- `exemples.py` : 16 signalements (Genèse 10:19, Jérémie 49:10, Job 33:23, Luc 10:1, Marc 1:12, 1:22, 1:35, 3:19, 4:33, 4:41 ×2, 6:56 ×3, Psaumes 142:7 ×2). Au-delà de 16, il y a une vraie erreur à chercher. Les 3 signaux de 1 Rois 7:31 ont disparu quand le chapitre 7 a été aligné.
- `traductions.py` : 11 signalements (*àgla djèdje* 1 Samuel 13, titre ; *ŋùgbenya* Tobit 14, *èvèdotɔ* Tobit 5, *èhɔ̰pòpo* Tobit 7, *èsrɔ̰ɖètɔ* Tobit 8, titres ; *èdjì mè trɔtrɔ* Actes 22:6, titre ; *ɖo* Genèse 1:1 ; *bubu* Luc 15:1, titre ; *màdjè* Luc 14:15, titre ; *we ènu na* Luc 6:35 ; *hṵ … mè* Luc 9:18, titre).

## Paires : voyelle du début (trié le 25 décembre 2026)
Règle : même mot et même nature = une seule fiche, sous la forme avec voyelle, l'autre en variante (`var`, ou `lome` pour l'usage de Lomé).
`initiales.py` affichait 10 paires (9 depuis le relevé), gardées séparées d'accord avec l'autrice : *ɖewo / èɖéwó*, *dji / èdji*, *godo / égódó*, *hia̰ / èhia̰*, *xòmètɔ / àxomètɔ*, *tǎmè / ètǎmè*, *tǎmè / èta mè*, *vuɛ̰ / èvuɛ̰*, *yómè / e yomè*, *za̰ gbè / àzǎ̰gbè*. Au-delà de 10, il y a un nouveau doublon à trier.

## Gardés séparés, d'accord avec l'autrice
*fa / fà / fǎ*, *kɔ̀* (homographes), *màma / mama̰*, *fɔ / fɔ̰*, *vɔ / vɔ̀*, *ye tɔ̀ / yè tɔ̀*, *ɖo tèpe / ɖo … tèpe*, *doŋùkpɛ̰ / do ŋùkpɛ̰*, *ènɔ̀ / ènɔ*, *àwà / àwàda* (aile), *màdje / màdjè* (grâce / indigne).

## Questions pour l'autrice
- *yìbɔ* « noir » (Cantique 5:11, *Àmèyìbɔ* Actes 13:1, 1 Rois 8:12) : la Bible ne note pas le ton bas de *bɔ*, la grammaire écrit *yìbɔ̀*. Quel ton garder ?
- *nyɔna* « bienfait » (Genèse 33:11, Actes 13:34, 1 Rois 8:66) et *nyɔ̃na* « chance » (Genèse 30:11, « (?) ») : est-ce le même mot ?
- *kpo* existe-t-il pour « regarder » (Marc 8:33), ou est-ce *kpɔ* ?

- *sàgbàdrɛ̃* (Tobit 2:10) : quel est cet oiseau qui niche dans les murs ? La BFC dit « moineau », mais Luc 12:6 dit *àfixèvi*.
- *ègbò* (Tobit 1:7) et *èvò* (Luc 6:44), « figue » : est-ce le même mot ? Deux fiches pour l'instant.
- *E la cɛ na wò* (Tobit 5) : le dit-on à Lomé pour « ça te portera bonheur » ?
- *wlui yɛyì* (Tobit 7:10) : le dit-on à Lomé pour « prendre du bon temps » ou « prendre l'air » ?
- *Kplà* (Tobit 8:10) : une phrase peut-elle commencer par ce mot, au sens de « puis » ?
- *màlifi* (Tobit 3, « éternel » ?) : connaît-elle ce mot ?
- *do* veut-il dire « sortir » quand il est seul ? Seul *do àmà* (produire des feuilles) l'appuyait : sens retiré de l'article.
- « Reconnaître » a quatre fiches (*do … djèsi*, *do … djèsìdo*, *kpɔ … djèsi*, *kpɔ … do djèsi*) : les réunir sous *kpɔ … djèsi* ?
- *vlàvò* : à Lomé, « peut-être » (Tobit 10:2) ou « rarement » (grammaire) ? Et connaît-elle *kùxe* (Tobit 10:6), « empêchement, problème » ?
- *kpatima* (1 Rois 5:13) : est-ce bien l'hysope, et quelle plante est-ce à Lomé ? *àvṵgbɛ* (1 Rois 5:3, Genèse 49:21) : gazelle ou antilope ? La fiche reste « attesté ».
- *ànyiglì* (1 Rois 7:18), *àcãŋù* (1 Rois 7:24) : la BFC dit « grenade » et « coloquinte » ; quels fruits sont-ce à Lomé ? Les fiches restent « attesté ».
- *anùwɛtrɛ̀* (1 Rois 7:48), « parfum », à côté de *àmì hɔ̰hɔ̰ɛ* : le dit-on à Lomé ? *gàti* (1 Rois 7:40) est mis comme « louche » dans la fiche *gàtí* (cuillère), en « attesté » car 7:40 et 7:45 disent presque la même phrase : est-ce juste ? *ètomè fàfa* (1 Rois 5:4) : « tempe fraîche » ou « fraîcheur dans l'oreille » ?
- *klua* (Luc 13:11, 1 Rois 8:37 et 39, 10:7) : veut-il dire « tout à fait », et *mu … klua ò* « pas du tout » ?
- *keti* (1 Rois 9:26), *àklùma* (9:27), *àtigini* (10:18), *èfio* (10:22) : la BFC dit « roseau », « matelot », « éléphant » (ivoire) et « singe ». Ces mots se disent-ils à Lomé ? Les fiches restent « attesté ».
- *èkposɔ* (1 Rois 10:2), à côté de *èsɔ-kponɔ̀* et *èsɔ kpovènɔ̀*, « chameau » : lequel dit-on à Lomé ?
- *àlɔ̀vi kɔ̀tɛ* (1 Rois 12:10), « petit doigt » d'après la BFC : le dit-on à Lomé ? La fiche reste « attesté ».
- *fò* (1 Rois 12:4, 9, 10), « alléger (une charge) », ajouté comme second sens à *fò* « léger » (Lomé) : est-ce bien le même mot ?
- *èba* (2 Samuel 7:14), « fouet », et *àta̰ŋù* (Actes 5:40) : lequel dit-on à Lomé ?
- *ga̰ke* et *ga̰kea* (« cependant »), *tso ga̰ke* et *tso ga̰kea* (« et pourtant ») ont chacun leur fiche : les réunir, avec la forme courte en variante ?
- *èhṵkpa* (1 Rois 13:33) et *vòdukpa* (14:23), « lieu sacré, enclos d'un vodou » : dit-on l'un ou l'autre à Lomé ? Les fiches restent « attesté ».
- *àtisu* (1 Rois 14:23, des arbres sur les collines ; 15:22, du bois pour bâtir) : « grand arbre, gros bois », ou « arbre mâle » ? *kplikpa̰* (15:16) et *kòɖò* (15:32), dits d'une guerre : « sans cesse » ?
- *nɔ̀ àdjòxa mè na* (1 Rois 16:16) : « tendre un piège à » ? La fiche *àdjòha* dit « bande de pillards » (Genèse 49:19) : est-ce le même mot ?
- *ne … kpòa* et *ne … gbe … kpò* (« dès que ») ont chacun leur fiche : les réunir ?
- *ta̰ku* (1 Rois 17:3, 18:5), « torrent », et *àgbà* (18:26, 32), « autel » : ces mots se disent-ils à Lomé, et *ta̰ku* est-il plutôt un marigot ?
- *kpakpla* (1 Rois 17:7, avec *pu*, sécher) et *kpɛ̰nyè* (18:35, avec *pò*, mouiller) : « complètement » ? *lebe* (17:17, dit d'une maladie) : « s'acharner sur » ? *kè fḭ* (18:21) : « souffler mot » ?
- *flawà* (1 Rois 6:18), « fleur », à côté de *èse* et *sepòpo* : le dit-on à Lomé ?
- *hɛ̀hɛ̀* (1 Rois 19:12, dit du feu) : « ardent » ? *ɖè èkà* (19:19) : « labourer une bande de terre » ? *gla̰la̰a* (20:7) : « clairement » ? *àfɔsi-àfɔsi* (20:30, avec *si*, fuir) : « à toutes jambes » ou « à pied » ?
- *èlonɔ̀* (1 Rois 20:11) : « crocodile » ? Et le proverbe « celui qui n'a pas encore traversé la rivière n'insulte pas le crocodile » se dit-il à Lomé ?
- *kpɔ gaglasu ɖo … dji* (1 Rois 20:23), « avoir le dessus sur », *lè àvṵ klìka̰ mè* (20:39), « en pleine bataille », *kɔpedjikpɔtɔ* (20:14), « chef de village » : sens donnés d'après la BFC et le contexte ; se disent-ils à Lomé ?
- *vlevle* (1 Rois 16:9 et 20:16), « complètement », toujours avec *mu* (être ivre) : le dit-on à Lomé ? La fiche reste « attesté », car la BFC ne traduit pas le mot à part.
- *kpò* (1 Rois 21:13, *ŋúsù kpò èvèawo*) : « mauvais, de rien », comme *àmè kpòtoe* (1 Samuel 10:27) ? *kakaka* (22:6) : « absolument » ? *ètò* (22:11) : le buffle ? *vḭ* (22:17) : « être éparpillé » ? *wli ɖo … dji* (22:32) : « s'élancer en criant sur » ? *lɔ* (22:34, dit d'une flèche) : « atteindre » ?
- *àmè gblɔ̀ɛ* (1 Rois 21:10), « vaurien », *gba̰ ètomè na* (22:24), « gifler », *bɔ̀ ɖokoe* (22:6), « se tenir tranquille » : sens donnés d'après la BFC et le contexte ; se disent-ils à Lomé ? Les fiches restent « attesté ».
- *èku ɖì* (1 Rois 18:2) : « la famine sévit », d'après *èkuɖìɖi* « famine » (Tobit 4:13) ?
- *do²* et *kpɔ²* (employés après un verbe) : catégorie « particule ? » à confirmer.

## Sens retirés puis remis (26 décembre 2026)
Neuf sens avaient été retirés à tort, parce que le script cherchait le mot seul. Ils sont revenus avec leurs preuves, trouvées dans des expressions et des mots composés : *trɔ̌* « revenir » (*trɔ va*), *wɔ̀* « passer du temps » (*wɔ̀ èpè èwì*), *nɔ̀* « être », *ta* « bord » (*àpùta*), *dji* « haut », *nɔ* « sein » (*nyìnɔsi*), *èmɔ́* « place, possibilité », *tɔ́gbé* « vieil homme », *àpe* « maison » (*àpenɔ̀*).
**Règles :** chercher le mot seul, puis dans ses expressions et ses composés ; ne jamais retirer un sens sans l'accord de l'autrice, mais le noter ici « à vérifier ».

`repris: true` dans une acception : statut `confirmé` repris de l'ancienne vérification, mais une seule preuve (ou aucune) retrouvée par script. À compléter.

## À revoir plus tard
- Actes 13:8 : rôle de *ɖo* après *Elimàs kè wo yɔna be ŋùdãdɔwɔ̀tɔa* (« (?) »).
- *ɖo*, Genèse 1:1 : traduction de l'exemple.
- Luc 11, laissés de côté car « (?) » : *ɖo ènutè*, *va tù*, *djɔ̀ vuɛ̰*, *nɔ̀ èxa mè na*.
- Luc 12, laissés de côté car « (?) » : *ɖèkpa*, *ɖì ɖo e mè*, *ɖe xòmèku*, *gbèsɔ̀sɔɛ*, *hɔ̰nuvi*. *ɖèkpa* (chuchoter) versé depuis : confirmé par 1 Samuel 24:5. *ɖì ɖo e mè* (se reposer) aussi : confirmé par 2 Samuel 16:14.
- Luc 13, laissés de côté car « (?) » : *xa gòbà*, *klu*, *àɖìkunuwɔ̀tɔ*.
- Luc 14, laissé de côté car « (?) » : *ɖe kpò ye*. Versé depuis (*ɖe kpò*, seulement) : confirmé par 2 Samuel 19:37.
- Luc 18, laissé de côté car « (?) » : *èdjì ɖè lè pò na*.
- Actes 21, laissés de côté car « (?) » : *kpò ye* (« à coup sûr », versé depuis : confirmé par 1 Rois 22:32), *wu e ŋu* ; et *lèlèɖì* « purification », vu seulement dans une ligne « (?) ». *ku edji vɔ* (et plus) versé depuis : confirmé par 1 Rois 3:4.
- Actes 22, laissés de côté car « (?) » : *bu ŋùmè na*.
- Actes 23, laissé de côté car « (?) » : *fḭ tofḭ na*. Versé depuis : confirmé par 1 Samuel 22:8 (*fḭ ètofḭ na*).
- Actes 24, laissés de côté car « (?) » : *nya ènu na* (être reconnaissant à). *ègbe dji* (à l'étranger) est versé depuis Tobit 1:2.
- Actes 25, laissés de côté car « (?) » : *yì èkpavi* (se retirer pour délibérer), *àgbònùgla* (conseiller), *ku yɛyì* (en grande pompe).
- Actes 26, laissé de côté car « (?) » : *tù àfɔ̀ èhṵa nu* (donner des coups de pied contre l'aiguillon).
- Actes 27, laissés de côté car « (?) » : *lè … be àlɔ̀ji* (du côté de), *tɛ gbãŋu* (se coincer solidement).
- Actes 28, laissés de côté car « (?) » : *gblɔ̀ do* (chauffer), *hlɔ̃* (insister, s'efforcer).
- Tobit 1, laissés de côté car « (?) » : *màkponu* (perpétuel), *àsàfòcɛ* (garde du sceau).
- Tobit 2, laissés de côté car « (?) » : *le e tɔ ɖo ò ?* (qu'y a-t-il ?), *sàgbàdrɛ̃* (moineau ou autre petit oiseau), *fɛlɛ* (fin, mince), *jè àgo na èkpo* (terminer une pièce de tissu).
- Tobit 3, laissés de côté car « (?) » : *èhàmèlo* (sujet de raillerie), *màɖo kɔpe* (sans bornes), *màlifi* (éternel), *fɛlɛ* (fin, mince).
- Tobit 4, laissés de côté car « (?) » : *sùsuiɖe* (largement), versé depuis : confirmé par 1 Rois 2:23. *jajra* « proclamer » (Marc 5:20) reste « (?) » ; *jajra* « orgueil » (Tobit 4:13) est un autre mot.
- Tobit 5, laissés de côté car « (?) » : *dosia* (preuve, signe), *cɛ na* (porter bonheur à). Tobit 6 : rien, aucune ligne « (?) ».
- Tobit 7, laissé de côté car « (?) » : *wlui yɛyì* (prendre du bon temps).
- Tobit 8, laissés de côté car « (?) » : *Kplà* en tête de phrase (puis, or), *ɖù blibo* (parfait). Tobit 9 : rien, aucune ligne « (?) ».
- Tobit 10, laissés de côté car « (?) » : *vlàvò* « peut-être » (10:2 ; la grammaire donne « rarement », seul sens de la fiche), *kùxe* (empêchement ?), *kpoe* (seulement ?), *nyi kù* (retenir ?).
- Tobit 11, laissés de côté car « (?) » : *klã … va yì* (prendre à part ?), *kliko* (décoller ?), *te … zãaɖe* (laisser agir un petit moment ?).
- Tobit 12, laissé de côté car « (?) » : *èha lɔ X* (la crainte saisit X ?). *ku zĩzĩ* « avec honneur » est versé depuis Tobit 13-14.
- Tobit 13, laissé de côté car « (?) » : *ègũ tito* (profondeur ?).
- Tobit 14, laissés de côté car « (?) » : *ci toto* (rester vide ?), *ètù* (entrailles ?), *èvuɛ̃ jɔ̀jɔ* (méchanceté ?). *ètù mè* (profondeurs) versé depuis : confirmé par 1 Samuel 28:13.
- 1 Samuel 1 : rien, aucune ligne « (?) ». 1 Samuel 2, laissés de côté car « (?) » : *gli* (bondir de joie ?), *àlɛ̃ŋudà be àkɔta-dàbla* (pagne de prêtre, en laine ou en lin ?). *gli* (bondir, exulter) versé depuis : confirmé par 2 Samuel 1:20. *àlɛ̃ŋudà* (lin) aussi : confirmé par 2 Samuel 6:14.
- 1 Samuel 3, laissés de côté car « (?) » : *kpàtà-kpàtà* au sens de « facilement, souvent » (*ku ènu na*, stupéfier, versé depuis : confirmé par *nùkunu*, 1 Samuel 12:16). 1 Samuel 4 : rien, aucune ligne « (?) ».
- 1 Samuel 5, *wunu* (trop) versé depuis : confirmé par 1 Samuel 30:10. 1 Samuel 6 à 8 et 10 : rien, aucune ligne « (?) ». 1 Samuel 9, laissé de côté : *X si àlɔ̀mè lè* (avoir des moyens), versé depuis : confirmé par 2 Samuel 19:33. 1 Samuel 11 : rien. 1 Samuel 12, laissés de côté : *àɖùflui tɔ̀* (sans salaire ?), *sɛ̃ èta mè ɖo … ŋuti* (être dur envers ?), *jro* au sens de « seulement ». *sɛ̃ èta mè* (être dur) versé depuis : confirmé par 1 Samuel 25:3.
- 1 Samuel 13, laissés de côté car « (?) » : *àvũlele vɔsa* (sacrifice de communion ?), *sɔfì* (pelle ?, versé depuis : confirmé par 1 Rois 7:40), *àtifɛ̃-gà* (aiguillon, pic ?).
- 1 Samuel 14, laissés de côté car « (?) » : *yòvobòɖa-ti* (grenadier ?), *sò àmè bla* (saisir même ?), *ènugbã-hùakɔ̃* (troupe de choc ?), *ètɔ bu, ènɔ̀ bu* (sauve-qui-peut ?). Aussi *dàbla* (vêtement de prêtre) : la BFC ne le confirme pas. *dàbla* seul est versé depuis 1 Samuel 23 (vêtement du prêtre, qui sert à consulter Dieu).
- 1 Samuel 15, laissé de côté car « (?) » : *àze* (sorcellerie ? ; la BFC dit « idolâtrie »). 1 Samuel 16 : rien, aucune ligne « (?) ».
- 1 Samuel 17, laissés de côté car « (?) » : *èhũvi* (cylindre ou navette du tisserand ?), *le jɔ̀* (prendre position ?). *èhũvi* (cylindre du métier à tisser) versé depuis : confirmé par 2 Samuel 21:19. 1 Samuel 18 : *ji vɔ* versé depuis avec *ku edji vɔ*, confirmé par 1 Rois 3:4.
- 1 Samuel 19 et 20 : rien, aucune ligne « (?) ».
- 1 Samuel 21, laissé de côté car « (?) » : *gbe be* dans *èfìɔ be èdɔ kè gbe be dɔ̃ mù ɖoɖaa* (21:9). 1 Samuel 22 : rien, aucune ligne « (?) ».
- 1 Samuel 23 et 24 : rien, aucune ligne « (?) ».
- 1 Samuel 25, laissé de côté car « (?) » : *butu … ɖo … dòmè* (couvrir, mettre à l'abri ?, 25:29). 1 Samuel 26 : rien, aucune ligne « (?) ».
- 1 Samuel 27 à 31 et 2 Samuel 1 à 6 : rien, aucune ligne « (?) ».
- 2 Samuel 7, laissé de côté car « (?) » : *èba* (7:14, bâton ou fouet ?, versé depuis au sens de « fouet » : confirmé par *èsɔba* et *gàkpoba*, 1 Rois 12:11). 2 Samuel 8 à 14 : rien, aucune ligne « (?) ». 2 Samuel 15, laissé de côté car « (?) » : *ɖo ɖe* (15:10, quelque part ?). *gàjà* (15:28) n'a pas de fiche : une coquille pour *gbàjà* (2 Samuel 17:16 écrit *gbàjà*). 2 Samuel 16 : rien, aucune ligne « (?) ». 2 Samuel 17, laissé de côté car « (?) » : *èkpɔ̃* (17:10, panthère ?). 2 Samuel 18, laissés de côté car « (?) » : *fɛ̃ àti* (18:6, éclater, dit de la guerre ?), *vũ … ɖo ànyi* (18:9, laisser pendre ?). 2 Samuel 19, laissé de côté car « (?) » : *pò kpàkpàkpà* (19:1, trembler ?). *woètɔ̃* « treize » (19:18) est sans doute une coquille pour *woeàtɔ̃* « quinze » (2 Samuel 9:10). 2 Samuel 20 et 21 : rien, aucune ligne « (?) ». 2 Samuel 22, laissés de côté car « (?) » : *hlɛ̰ … to* (22:20, tirer de ?), *wɔ̀ ènu dakà* (22:27, agir de travers ?), *gɔ̰mè bi* (22:34, être agile ?), *dja* (22:39, tailler en pièces ?). 2 Samuel 23 et 24 : rien, aucune ligne « (?) ». 1 Rois 1 et 2, laissés de côté car « (?) » : *kɔ̰nà* (1:50, coin ?, versé depuis : confirmé par 1 Rois 7:30), *tù sì àgla̰ na* (2:5, faire du tort à ?), *fṵwà* (2:6, avoir les cheveux blancs ?), *yɔ !* (2:22, ah bon ?), *mà ɛ̀ kpɔ* (2:42, l'essayer ?). 1 Rois 3 et 4, laissés de côté car « (?) » : *èkɔ* au sens de « cité, quartier » (3:1, versé depuis : confirmé par 1 Rois 9:24), *fɛ̀ɖɛ̀* (4:20, tranquillité ?). 1 Rois 5 et 6, laissés de côté car « (?) » : *djɛ̰ gìgli* (5:2, moulu gros ?), *toklɛ* (6:20, carré ?). 1 Rois 7 et 8, laissés de côté car « (?) » : *lòtò* (7:20, arrondi ?), *àja* (7:30 et 32, cadre du chariot ?), *jègbà* (7:35, couronne ?), *kòɖòa* (8:12, profondément ?), *klua* (8:37 et 39, tout à fait ?), *xɔ̀lebiɔbiɔ* (8:45, appel à l'aide ?). Aussi *bèbemènu* (8:39, secret) : le sens est clair, mais le mot est dans une ligne « (?) » ; et *fìã ènu na … ku kpɛ̰sɛ̰* (8:31, faire jurer sous peine de malédiction), à revoir avec un second passage. 1 Rois 9 et 10, laissés de côté car « (?) » : *èdɔsɔvi* (9:21, homme de peine ?), *klua* avec *mu … ò* (10:7, pas du tout ?), *gba ɖo … ŋuti* (10:12, s'appuyer contre ?, dit d'une balustrade). Aussi *djèna* (10:9, *sò djɔ̀djɔɛ ku djèna*), « ce qui convient » : sens tiré de *djè* (convenir), à revoir avec un second passage. 1 Rois 11 et 12, laissés de côté car « (?) » : *do ŋùmè djɛ̰glɛ̰ na* (11:3, tourner la tête à ?), *gba̰ … ɖota na* (11:11, briser sur la tête de ?), *X be àfɔ̀ sɔ̀* (12:18, avoir le pied leste ?). Aussi *hà ɖo … ŋuti* (Genèse 18:28, 1 Rois 11:34), « même à cause de » ou « précisément à cause de » : à revoir avec un troisième passage. 1 Rois 13 : rien, aucune ligne « (?) ». 1 Rois 14, laissés de côté car « (?) » : *àɖako* (14:15, roseau ?), *àtisu* (14:23, grand arbre ?). Aussi *do ènu ɖe kpò* (14:2), « s'habiller simplement » : sens tiré du contexte, à revoir avec un second passage. *èxotùxoma* (livre d'histoire, 14:19 et 14:29) reste « attesté », car les deux versets disent presque la même phrase (de même en 1 Rois 15 et 16). 1 Rois 15, laissés de côté car « (?) » : *kplikpã* (15:16) et *kòɖò* (15:32), « sans cesse » ?, *àtisu* (15:22, gros bois pour bâtir ?, avec 14:23). Aussi la forme *ne gbe … kpò* (15:5), « sauf », ajoutée comme sens de *gbe … kpò*, en « attesté ». 1 Rois 16, laissé de côté car « (?) » : *vlevle* (16:9, complètement (ivre) ?, versé depuis : appuyé par 1 Rois 20:16, mais d'après le contexte, donc « attesté »). Aussi *ɖo ɖoɖo … nu* (16:7), « en deux points » (la BFC dit « pour deux raisons ») : à revoir avec un second passage. 1 Rois 17, laissés de côté car « (?) » : *kpakpla* (17:7, complètement (sec) ?), *lebe* (17:17, s'acharner sur ?). 1 Rois 18, laissés de côté car « (?) » : *èku ɖì* (18:2, la mort frappe ?), *kè fḭ* (18:21, souffler mot ?), *sì ŋuti* et *èla̰nu* (18:28, s'entailler le corps, lame ?), *kpɛ̰nyè* (18:35, complètement (trempé) ?). *èwɔze* et *àmìgànu* (17:14 et 17:16) restent « attesté », car les deux versets disent presque la même phrase. 1 Rois 19, laissés de côté car « (?) » : *hɛ̀hɛ̀* (19:12, ardent ?, dit du feu ; avec *hɛ̀*, Genèse 15:17), *ɖè èkà* (19:19, labourer une bande de terre ?). Aussi *za̰ ɖokoe na* (19:10 et 19:14), « attesté », car les deux versets disent la même phrase. 1 Rois 20, laissés de côté car « (?) » : *gla̰la̰a* (20:7, clairement ?), *èlonɔ̀* (20:11, crocodile ?), *àfɔsi-àfɔsi* (20:30, à toutes jambes ?). 1 Rois 21, laissé de côté car « (?) » : *kpò* au sens de « mauvais » (21:13). Aussi *ènu màdjè gà* (21:25) : *gà* est sans doute mis pour *ga̰*, « grand » ; seul *màdjè* est versé. 1 Rois 22, laissés de côté car « (?) » : *kakaka* (22:6, absolument ?), *ètò* (22:11, buffle ?), *vḭ* (22:17, être éparpillé ?), *wli ɖo … dji* (22:32, s'élancer en criant sur ?), *lɔ* (22:34, atteindre ?). *àpùdjidɔxɔ̀wɔ̀tɔ* (22:50) n'a pas de fiche : sans doute une coquille pour *àpùdjidɔwɔ̀tɔ* (1 Rois 9:27).
- Anciens « (?) » de la Genèse versés depuis 1 Rois 5 et 6 : *gba̰ ɖo* (se répandre sur, Genèse 2:6) : confirmé par 1 Rois 5:1 ; *ènyàti* (mot, Genèse 11:1) : par 1 Rois 5:14 ; *nyi … ɖèɖe* (n'être que, Genèse 14:10) : par 1 Rois 6:15 ; *zɔ̰zɔ̰ sui* (bonne marche, Genèse 24:42 et 41:45) : par 1 Rois 5:30 ; *àgbɔ̰djèpò* (sécurité, bien-être, Genèse 40:14) : par 1 Rois 5:5, noté comme second sens de *àgbɔ̰ … djèpo*, pour ne pas créer de doublon. De même *gbledo* (malheur, 1 Rois 5:18) est un sens de *gble do*.
- Anciens « (?) » versés depuis 1 Rois 7 et 8 : *hùesuvi* (sauterelle, Marc 1:6) : confirmé par 1 Rois 8:37 ; *veku-veku* (intensément, Genèse 4:5) : appuyé par 1 Rois 8:17, mais seulement par le contexte, donc « attesté » (ne pas le repasser en « confirmé » sans un autre passage) ; passé en « confirmé » depuis, par 1 Rois 20:10 (BFC « la plus terrible des punitions ») ; *kaɖi kaɖi* (violent, terrible, Genèse 49:7) : par 1 Rois 8:51 ; *gbɛjɛ* (plat, Marc 6:25) : par 1 Rois 7:35.
- Ancien « (?) » levé par 1 Rois 10 : *ta mu nyɔ òa* (peut-être, Luc 20:13), par *èta nyɔ* « avoir de la chance » (1 Rois 10:8) ; noté en variante de *èta mu nyɔ òa*.
- Anciens « (?) » levés par 1 Rois 11 et 12 : *hùe do* (manquer à, Luc 22:32) : confirmé par 1 Rois 11:22 (Genèse 4:12 reste « (?) ») ; *sò tsi* (s'installer à, Genèse 16:6) : par 1 Rois 11:24 ; *dè ŋùgblè* (réfléchir, Genèse 24:63) : par 1 Rois 12:5 ; *kpe è* (encore plus, Actes 16:5) : par 1 Rois 12:11 ; *xɔ̀* (accepter quelqu'un, Actes 15:8) : par 1 Rois 12:17.
- Anciens « (?) » levés par 1 Rois 14 : *sɔ wu* (plus que, Cantique 5:9) : confirmé par 1 Rois 14:22 ; *sɔ … na* (remettre à, Actes 15:30) : par 1 Rois 14:27. Les deux sens étaient déjà au dictionnaire.
- Anciens « (?) » levés par 1 Rois 15 et 16 : *tɔ* (s'appeler, Actes 4:36) : confirmé par 1 Rois 15:10, ajouté aux preuves de *tɔ̀* ; *gbe … kpòa* (une fois que, Genèse 24:56) : par 1 Rois 16:11, déjà au dictionnaire sous *ne … gbe … kpò* « dès que ». *nɔ̀ èxa mè na* (Luc 11:54) reste « (?) » : 1 Rois 16:16 dit *nɔ̀ àdjòxa mè na*, qui n'est pas tout à fait le même mot.
- Anciens « (?) » levés par 1 Rois 17 et 18 : *flì* (mettre en pièces, Genèse 37:33) : confirmé par 1 Rois 18:23 ; *pu* (sécher, Genèse 41:6 et 23) : par 1 Rois 17:7 ; *ŋlɔ̰* (rouler, plier, Marc 2:9 et 11, Luc 5:24) : par *èkɔ̰ ŋɔŋlɔ̰*, « poing fermé » (1 Rois 18:44) et par l'usage de Lomé, ajouté comme second sens de *ŋlɔ̀²* (Genèse 38:29 reste « (?) ») ; *kɔ … ɖo àsi* (prendre dans ses bras, Marc 9:36) : par 1 Rois 17:19, noté en variante de *kɔ … ɖo àlɔ̀wo mè* ; *pò* (mouiller, Cantique 5:2) : par 1 Rois 18:35 ; *tɔ* + verbe redoublé (se mettre à, Cantique 5:4, 2 Samuel 22:16) : par 1 Rois 18:45, déjà au dictionnaire.
- Anciens « (?) » levés par 1 Rois 20 : *vlevle* (complètement, avec *mu*, 1 Rois 16:9) : par 1 Rois 20:16 ; *gòdòo* (tout autour, Luc 6:10) : par Marc 3:5 et 1 Rois 20:27, déjà au dictionnaire sous *gòdò* ; *sa̰na* (faire la ronde, Cantique 5:7) : par 1 Rois 20:6 et 20:15, déjà au dictionnaire sous *sa̰³* (parcourir, fouiller).
- Anciens « (?) » levés par 1 Rois 21 et 22 : *tre … ɖo* (coller, Genèse 27:16) : confirmé par 1 Rois 21:8, nouvelle fiche *tre* « coller, sceller » ; *kpò ye* (à coup sûr, Actes 21:22) : par 1 Rois 22:32, ajouté comme second sens de *kpò²*. *kpoe* (Tobit 10:6) et *èha lɔ X* (Tobit 12:16) restent « (?) ».
- 2 Samuel : un fichier par chapitre (`2-samuel-01.md`) ; les passages isolés 6:20 et 22:16 restent dans `2-samuel.md`, et les contrôles cherchent d'abord le chapitre, puis ce fichier.
- *djiɖùɖu* « victoire » (1 Samuel 14:45) est noté en variante de *èdjiɖùɖu*, pour ne pas créer de doublon avec *djiɖùɖu* « règne ».
- À trancher par l'autrice : *kpà àbòbo* garde « s'inquiéter » (Actes 20:10) à côté de « pousser de grands cris » (1 Samuel 4:5) ; le premier sens est peut-être à retirer.

## Mots de Lomé à verser vendredi (notés le 28 décembre 2026)
Vus dans un texte en mina que l'autrice a relu. Absents de la Bible et de la grammaire ; tons non vérifiés.
- *aja̰*, dans *wɔ̀ aja̰ (kudo …)* : se faire des mamours, roucouler (mots doux, petits bisous, câlins d'un couple). Sens expliqué par l'autrice : statut `usage`. **S'écrit bien avec *j*, et non *dj*** (précisé par l'autrice le 28 décembre 2026) : exception à la règle « *j* n'existe pas en mina » du `README.md` ; ne pas le convertir en *dj*. Ce *j* se prononce comme dans le français « jour » : à indiquer dans la fiche.
- *djidjeme*, dans *kpɔ djidjeme* : trouver l'apaisement, la satisfaction. Sens confirmé par l'autrice le 28 décembre 2026 : statut `usage`.
- *da̰gbe* : jeter. Sens donné par l'autrice. Sans doute la forme courte de *da̰ŋùgbe* : à mettre en variante de Lomé (`lome`) de cette fiche, plutôt qu'en nouvelle fiche. Même construction : *ɖè susu da̰gbe* (chasser ses soucis) et *ɖè … da̰ŋùgbe* (Marc 10:50).

## Phrases maison à valider (page Oui / Non)

**En pause depuis le 27 décembre 2026, à la demande de l'autrice : on ne fait que l'alignement et le dictionnaire.** Ne pas lui proposer de lot tant qu'elle ne le redemande pas. 200 phrases validées ; le lot 7 reste en ligne sans réponse.

- Page : `docs/valider/` (https://miss-mina-ewe.github.io/dictionnaire-mina/valider/), non indexée. Phrases du lot en cours : `docs/valider/lot.json`.
- L'autrice clique Oui ou Non (avec une correction facultative), copie ses réponses et les colle dans la conversation.
- Une phrase du lot n'entre dans `docs/mots.json` (exemple avec `ref` vide) qu'après un « Oui » ou avec sa correction. « Non » sans correction : la phrase est écartée ou réécrite dans le lot suivant.
- Nouveau lot : changer le numéro `lot`, sinon les anciennes réponses gardées dans le navigateur s'affichent.
- 26 déc. 2026 : lot 1, 40 phrases : 34 oui (versées au dictionnaire), 4 non, 2 passées.
  - Non, à ne pas publier : « Sɔ̌ àwù nyè vá. », « Àmà dó àwù nyúíéɖé. », « Mídjó, gà sù. », « Klɔ̌ àsíwò gbɔ̀ɛ̌ ! ».
  - Passées : « Pàpá nyè múgbɔ̀ hàɖé ò. », « Dǒ àlɔ̀m. ».
- 26 déc. 2026 : lot 2, 40 phrases (1 à 12 : les six à refaire, deux façons chacune ; 13 à 40 : nouvelles) : 35 oui (versées), 5 passées (« Àmà dó àwù nyúíé. », « Míádjó, gà sù. », « Vǎ míádjó ! », « Dó àlɔ̀m víɖé. », « Mùtó fíè èsɔ̀à. »).
- 26 déc. 2026 : lot 3, 40 phrases (1 à 5 : passées, refaites ; 6 à 40 : mots courants de Lomé sans phrase) : 34 oui (versées), 1 non (« Míáyì, gà sù. »), 5 passées (« Dǒm àlɔ̀. », « Kofí dó dàdà nyè àlɔ̀. », « Mùkpɔ́ fìm̀ɖé èsɔ̀à. », « Àtsùkpá̰á gbḛ̀. », « Nyè múnyá púsì ò. »).
  - À retenir : *gà sù* n'a jamais été validé (3 essais) ; les Actes disent *gàmè sù*. *do … àlɔ̀* « aider » n'a jamais été validé (4 essais) ; *Kpé ɖó ŋ́tí nyè* l'a été. Ne plus proposer *do … àlɔ̀* sans son avis.
- 26 déc. 2026 : lot 4, 40 phrases (1 à 6 : refaites ; 7 à 40 : mots fréquents) : 33 oui et 1 corrigée par elle (versées), 1 non (« Àtsùkpá̰á nyí rɔ̀bà. »), 5 passées (« Míáyì ! », « Kofí vá èsɔ̀à. », « Èdɔ̌ sùgbɔ̌ l'àsínyè. », « Kofí kɔ́ àɖǎkèà. », « Àmà kísì ɖèvíá. »).
  - Sa correction : « Mùgbà̰ àtsùkpá̰á. » (et non *gbḛ̀*). À trancher avec elle : *gbà̰* ou *gbá̰* (« Ɖèvíá gbá̰ àgba̰á. » validée au lot 1), et si la fiche *gbḛ̀* « casser » reste.
  - *èsɔ̀à* au sens de « hier » : passé 3 fois sur 3 ; demander comment elle dit « hier ». La Bible emploie *èsɔ̀* pour « demain » et pour « hier » (*èsɔ̀ ku egbè*, 1 Samuel 20:27).
- 26 déc. 2026 : lot 5, 40 phrases : 31 oui (versées), 9 passées (« Àmè èvè lè àhómè. », « Àmè sùgbɔ̌ lè àsìmè. », « Èzòá kú. », « Kofí vá gbà. », « Ɖì só àtíá djí. », « Mùkpé kú Kofí lè àsìmè. », « Àmà lè lɔ̰́ ɖà. », « Àzǎ̰á nyó. », « Kofí bé pàpá nyí ŋkúgbà̰. »).
  - Fiche ajoutée : *ŋ́kɔ́* « nom », employée dans deux phrases validées mais absente du dictionnaire (il n'y avait que *nyikɔ*).
- 26 déc. 2026 : lot 6, 37 phrases (1 à 8 : refaites) : 32 oui (versées), 5 passées (« Àmèwó sùgbɔ̌ lè àsìmè. », « Àmà lɔ̰́ tǎ. », « Kofí nyí ŋkúgbà̰. », « Kofí ɖèɖě vá. », « Pàpá dɔ̰́m àsìmè. »).
- 26 déc. 2026 : lot 7, 32 entrées (1 à 8 : questions « Comment le dis-tu ? » sur ce qui a été refusé ou passé plusieurs fois ; 9 à 32 : phrases), en attente de ses réponses.
- Pour préparer un lot : `python3 outils/verif/lot.py NUMÉRO phrases.txt`.
- Pour verser des réponses : les coller dans un fichier, puis `python3 outils/verif/verser.py fichier.txt` et `python3 outils/generer.py`.
