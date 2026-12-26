# Revenir à l'ancienne méthode

Tout l'état du 26 décembre 2026, avant la méthode par mot, est gardé à trois endroits :
- la branche **`ancienne-methode`** (le dépôt entier, avec tout son historique ; ne jamais y envoyer de changement) ;
- le commit **`a3af34e`** de `main` ;
- le dossier **`archives/2026-12-26-ancienne-methode/`** (fiches, page, README, SUIVI, générateur).

## Trois façons de revenir
Il suffit de demander à Claude « reviens à l'ancienne méthode » et de dire laquelle.

1. **Un seul mot.** L'article de *kpɔ*, par exemple, ne plaît pas :
   `python3 outils/retour.py --mot kpɔ --oui`, puis `python3 outils/generer.py`.
2. **Toutes les anciennes fiches, en gardant les mots ajoutés depuis** (conseillé) :
   `python3 outils/retour.py --oui`, puis `python3 outils/generer.py`. Pour retrouver aussi l'ancienne page (sans expressions reliées), copier `index.html` et `generer.py` depuis l'archive avant de lancer `generer.py`. Remettre aussi `README.md` et `SUIVI.md`.
3. **Tout comme avant**, en perdant aussi les mots ajoutés depuis :
   `git checkout ancienne-methode -- .`, puis un nouveau commit sur `main`.

Ne jamais effacer l'historique (`push --force`) : un retour est un nouveau commit, donc on peut aussi annuler le retour.

Sans `--oui`, `retour.py` montre seulement ce qu'il ferait.

## Point de retour avant Actes 11-12
La branche **`avant-actes-11-12`** garde l'état du dictionnaire juste avant la récolte de ces deux chapitres (26 décembre 2026).
