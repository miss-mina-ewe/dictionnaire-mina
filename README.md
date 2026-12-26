# Petit dictionnaire mina – français

Site : https://miss-mina-ewe.github.io/dictionnaire-mina/

## Auteur et licence
- © 2026 Miss Mina Éwé. Licence CC BY-NC-SA 4.0 (voir `LICENSE`) : citer l'autrice, pas d'usage commercial, partage sous la même licence.
- Les extraits de la Bible Gɛ̃gbe (© Bible Society of Togo, 2014) ne sont pas couverts par cette licence.

## Contributions
- Le site renvoie vers un formulaire Tally (https://tally.so/r/QoAy7X, sans compte) ; les réponses arrivent dans le compte Tally de l'autrice. Le modèle d'issue GitHub (étiquette `proposition`) reste possible.
- En envoyant, le contributeur accepte que sa proposition soit publiée sous CC BY-NC-SA 4.0 et que Miss Mina Éwé puisse l'utiliser librement, y compris dans une future édition.
- Une proposition retenue entre avec `statut` = `proposé`, `ref` = « Proposé par NOM » (ou « Proposition d'un locuteur » sans nom). Elle passe en `attesté` ou `confirmé` quand une autre source (Bible, grammaire, autre locuteur) la vérifie.

## Méthode (depuis le 26 décembre 2026)
**`Projetmina` est la source, ce dépôt est le résultat.** Une seule méthode : on lit un chapitre pour trouver les mots, et on rédige les mots importants à partir de tous les passages alignés dans `Projetmina`. La méthode complète est dans `SUIVI.md`, la liste de travail dans `LISTE-300.md`, et le retour à l'ancienne méthode dans `RETOUR.md`.

## Fichiers
- `SUIVI.md` : où en est la vérification, méthode, outils, points en attente. **À lire en premier pour reprendre le travail.**
- `outils/verif/` : outils de contrôle contre les alignements.
- `LISTE-300.md` : les 300 mots les plus fréquents et ceux qui sont faits (écrit par `outils/verif/frequence.py`).
- `RETOUR.md`, `outils/retour.py`, `archives/` : revenir à l'ancienne version, en tout ou en partie.
- `docs/index.html` : la page (recherche mina / français, tri alphabétique).
- `docs/mots.json` : les entrées. Une entrée = `mot`, `cat`, `sens`, `exemple`, `trad` (traduction française de l'exemple, tirée de l'alignement), `ref`, `statut`.
- Mot à plusieurs sens ou à plusieurs exemples : champ facultatif `acceptions`, une liste de `{ "sens", "var" (facultatif), "exemples": [{ "mina", "trad", "ref" }] }`. La page numérote les sens et range chaque exemple sous le sien. La page met d'elle-même une majuscule au début et un point à la fin de chaque exemple et de sa traduction (pas de guillemets autour de la traduction). Un extrait coupé en cours de phrase se termine par « … », sans point. `sens` garde tous les sens (pour la recherche). Homographes d'origine différente (ex. *èto* montagne / *èto* oreille) : une entrée chacun.
- **Expression rangée sous son mot principal** : champ `sous` = `{ "mot" }`, plus `cat` puis `sens` (début du sens) si des homographes l'exigent. Il vaut pour les `expression` et les `syntagme verbal`. Règle de rangement et cas à décider : `EXPRESSIONS.md`. Contrôle : `outils/verif/sous.py`, à relancer si on change le `mot`, la `cat` ou le `sens` d'un mot principal.
- `nature` (pour `cat` = `expression`) : `nom composé` (a son propre article dans la liste A–Z), `locution verbale`, `adverbiale`, `adjectivale`, `prépositive`, `conjonctive`, `pronominale`, `tournure négative`, `tournure interrogative`, `phrase`, `numéral`. À remplir pour chaque nouvelle expression.
- `masque` = `true` : bout de phrase au sens évident. La fiche reste dans les données et dans la recherche, mais pas dans la liste ni dans les articles.
- `variante_de` = le `mot` de la forme principale : la fiche s'affiche « Se dit aussi » dans l'article principal.
- **Présentation (style dictionnaire bilingue)** : `index.html` construit tout à partir de `mots.json` : sens numérotés, expressions par thème (`locutions`, sinon par `nature`), chiffres des homographes, « Sens proche » (même premier sens et même catégorie), « À ne pas confondre » (mots qui ne diffèrent que par les tons ou le tilde) et la partie français → mina. `generer.py` n'écrit plus qu'une liste simple pour Google. Les paragraphes ci-dessous sur l'affichage (badges, « – », volet Expressions) décrivent l'ancienne page.
- **Article rédigé par mot** : champ `article` = date de rédaction. Chaque acception a alors son propre `statut` et ses `preuves` (liste de versets, au moins deux pour `confirmé` ; elles ne s'affichent pas). `num` (1, 2…) distingue deux emplois ou deux mots de même forme (*do¹* verbe, *do²* après un verbe). `locutions` = liste de groupes `{ "titre", "mots": [{ "mot", "sens" }] }` : chaque `mot` doit avoir sa propre fiche, que la page ouvre quand on touche l'expression. Sans `locutions`, la page relie d'elle-même au mot toutes les expressions qui le contiennent (fonction `relier`, écrite à l'identique dans `generer.py` et `index.html`). `repris` = statut repris de l'ancienne vérification. `lie` = élément de mots composés (*-vi*, *-nu*).
- Expression verbe + nom : `cat` = `syntagme verbal` (s.v.), `mot` = l'expression entière (*ɖù àgbè*), `nom` = *àgbè*, `verbe` = *ɖù*. La page l'affiche et la classe sous le nom : **àgbè (ɖù –)**. Avec un *na* final, ajouter `suite` = *na* : **èse (do – na)**. `litt` (facultatif) = mot à mot « verbe/nom », seulement si les deux mots ont ce sens, sûr, dans le dictionnaire. Les tournures avec « … » ou adverbiales (*ku ŋusɛ̰*, « avec force ») restent en `expression`.

## Mettre à jour le site
- Après chaque modification de `docs/mots.json`, lancer `python3 outils/generer.py` : il écrit les mots directement dans `docs/index.html` (pour que Google les lise), met à jour le nombre de mots et `docs/sitemap.xml`.

## Police
- Le site utilise la police **Andika** (SIL International, licence libre OFL), hébergée dans `docs/fonts/` : version complète, qui affiche correctement ɛ, ɔ, ɖ, ŋ et le tilde souscrit (a̰, ɛ̰, ɔ̰).

## Règles
- Source : l'alignement mot à mot de la Bible Gɛ̃gbe avec la Bible en français courant (dépôt privé `Projetmina`).
- On ne met que les sens sûrs (jamais ceux marqués « (?) »).
- `statut` : `confirmé` = vérifié dans au moins deux passages ; `attesté` = sens sûr, vu dans un seul contexte ; `proposé` = apporté par un contributeur, pas encore vérifié.
- La *Grammaire mina* d'Ako et de Barros (1969) compte comme second témoin : un sens vu dans la Bible et dans cette grammaire passe en `confirmé`. On ne reprend de la grammaire que le mot et son sens, jamais ses phrases d'exemple (un mot cité seul pour illustrer une règle peut être repris, avec son sens), ses tableaux ou son texte (document à usage personnel).
- Les mots qui ne sont attestés que par cette grammaire ont `statut` = `grammaire`, `exemple` et `trad` vides, et `ref` = « Grammaire Ako & de Barros (1969), § N ». Leur graphie suit les règles du dictionnaire (*dj*, *ts*, tilde sous la voyelle) ; leurs tons sont ceux du livre imprimé (PDF), pas d'une transcription (règle du § 7 : syllabe initiale non marquée = basse, syllabe non marquée = ton de la précédente), écrits en écriture pédagogique : chaque voyelle porte son accent (grave, aigu, ǎ, â) ; le ŋ́ syllabique haut garde son aigu. Les mots `confirmé` par la grammaire reçoivent ses tons quand toutes ses formes concordent avec les tons bas de la Bible.
- Phrases d'exemple écrites pour le dictionnaire (pour remplacer peu à peu la Bible) : `ref` est vide (la page n'affiche alors aucune référence) ; la note « Sources » de la page couvre ces phrases.
- Exemples : courts extraits (moins de 10 mots) de la Bible Gɛ̃gbe (© Bible Society of Togo, 2014), avec leur référence. Jamais de verset complet.
- Graphie : *j* et *c* n'existent pas en mina. Là où la Bible Gɛ̃gbe écrit *j* et *c*, on écrit *dj* et *ts* (dans `mot`, `exemple` et les mots mina cités dans `sens`). Le *o* nasal s'écrit *ɔ̰* (comme la Bible), jamais *o̰* : le *õ* de la grammaire devient *ɔ̰*. Tons en **écriture pédagogique** : accent grave = bas, aigu = haut, *ǎ* = montant, *â* = descendant ; **une voyelle sans accent a un ton non vérifié** (la Bible ne note que les bas).
- Après chaque nouveau chapitre aligné : compléter les articles existants, ajouter les mots nouveaux et sûrs, passer en `confirmé` ce qui le devient (voir « Nouveau chapitre » dans `SUIVI.md`).
- `cat` : sur la page, la catégorie est abrégée ; la liste « Abréviations » donne leur sens complet, et toucher une abréviation l'affiche. Valeurs : nom, verbe, adjectif, adverbe, pronom, numéral, conjonction, postposition, particule, interjection, idéophone ou expression (tournure de plusieurs mots) ; pronoms, déterminants et particules précisés (ex. `pronom possessif`, `déterminant démonstratif`, `particule de négation`). Sur la page, affichées en abrégé : n., v., a., adv., pr., num., conj., postp., part., intj., id., loc. Suivre l'emploi vu dans l'exemple ; ajouter « ? » en cas de doute (ex. `verbe ?`).
- `ref` : un seul verset (ex. `Marc 4:41`), pas une plage ; pour un titre de section, `Genèse 32:23-33 (titre)`.
- L'exemple doit contenir tous les éléments d'une tournure en plusieurs morceaux (ex. pour *dà ɖo … dji*, l'exemple va jusqu'au *dji*).
- Ordre alphabétique : a b d ɖ dj e ɛ f g gb ɣ h x i k kp l m n ny ŋ o ɔ p r s t ts u v w y z ; *dj*, *gb*, *kp*, *ny*, *ts* comptent comme une seule lettre (accents et « … » initiaux ignorés). Pas de *ƒ* ni de *ʋ* en mina ; *ɣ* est rare (souvent dit *h*).
- Nasales : tilde **sous** la voyelle (*a̰, ɛ̰, ɔ̰*), jamais au-dessus, pour garder le dessus pour les tons.

Statut `usage` (avec `ref` = `usage de Lomé`) : mot courant donné par l'autrice, sans exemple pour l'instant.

Champ `lome` (facultatif, dans une acception) : forme entendue à Lomé, affichée « à Lomé : … » et trouvée par la recherche (ex. *tù*, à Lomé : *tsù*). `var` reste pour les autres variantes.

La Bible Gɛ̃gbe ne met aucun accent sur les voyelles nasales : une nasale sans accent n'y dit rien du ton (bas compris).

Alignements versés : Marc 1-16, Genèse 1-50, Luc 1-24, Actes 1-14 et passages isolés. Prochaine mise à jour : à partir d'Actes 15.

Chapitres vérifiés ligne par ligne : Marc 1-16, Luc 1-19. Luc 20-24, Actes 1-10, Genèse 1-50 et passages isolés : relevé automatique de toutes les gloses, puis tri à la main (voir `SUIVI.md`). Actes 11-14 : récoltés ligne par ligne (méthode mélangée). Prochain chapitre : Actes 15, quand il sera aligné.
