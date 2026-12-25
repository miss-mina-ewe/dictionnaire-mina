"""Emplacements. Le dépôt privé Projetmina est cherché à côté de celui-ci,
ou dans la variable d'environnement PROJETMINA."""
import os,pathlib
ICI=str(pathlib.Path(__file__).resolve().parent)+'/'
DEPOT=pathlib.Path(__file__).resolve().parents[2]
MOTS=str(DEPOT/'docs'/'mots.json')
PROJET=os.environ.get('PROJETMINA') or next((str(DEPOT.parent/n) for n in ('projetmina','Projetmina') if (DEPOT.parent/n/'BFC').is_dir()),'')
if not PROJET: raise SystemExit("Projetmina introuvable : le cloner à côté de ce dépôt ou définir PROJETMINA.")
PROJET=PROJET.rstrip('/')+'/'
