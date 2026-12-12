---
name: "notion-graphe"
description: "Calculer le graphe exact des liens de l'espace Notion de Christophe (liens entrants et sortants de chaque page) avec le script notion_graphe.py, et écrire les compteurs dans Notion. Pour « graphe », « rétroliens », « liens entrants », « test du graphe »."
---

# Graphe des liens Notion

Notion n'expose pas les rétroliens, mais chaque page dit vers qui elle pointe. En relevant tous les liens sortants puis en les inversant, on obtient les liens entrants exacts. Le script `notion_graphe.py` fait ce calcul et écrit le résultat dans Notion :

- pages en base : propriétés nombre `Liens entrants` et `Liens sortants` (ajoutées aux bases si besoin) ;
- pages hors base : champs `liens_entrants`, `liens_sortants` et `graphe_mis_a_jour` du bloc de métadonnées YAML (seulement si ce bloc existe déjà).

Les autres skills de jardinage lisent ensuite ces compteurs au lieu d'estimer.

## Où tourne le script

Sur l'ordinateur de Christophe (l'API Notion n'est pas joignable depuis la session cloud). Emplacement conseillé : un dossier `jardin-notion` contenant `notion_graphe.py`. Si un terminal sur son ordinateur est disponible dans la session et que ce dossier est connecté, lancer les commandes directement ; sinon, lui donner les commandes à copier.

## Mise en place (une seule fois)

1. `pip install requests`
2. Créer une intégration interne dans Notion (Paramètres → Connexions → Développer ses propres intégrations), avec les droits « lire le contenu » et « mettre à jour le contenu ». Copier son jeton.
3. Partager avec l'intégration les pages racines et les bases à analyser (menu … → Connexions → ajouter l'intégration). Les sous-pages héritent de l'accès.
4. Définir le jeton dans le terminal : `export NOTION_TOKEN=…` (Windows : `set NOTION_TOKEN=…`). **Ne jamais coller le jeton dans Notion ni dans le chat.**

## Premier graphe complet

Deux voies, au choix :

- **Par l'export** (rapide, sans quota) : Paramètres → Exporter tout l'espace de travail, format Markdown & CSV, sous-pages incluses. Puis `python3 notion_graphe.py export chemin/vers/Export.zip`.
- **Par l'API** : `python3 notion_graphe.py api`. Le premier passage lit toutes les pages (environ 3 requêtes par seconde : de quelques minutes à une heure selon la taille) ; les suivants ne relisent que les pages modifiées.

Sorties dans `graphe_notion/` : `pages.csv`, `orphelins.csv`, `graphe.json` (et `etat_api.json`, le cache du mode api).

## Écrire les compteurs dans Notion

1. Simulation : `python3 notion_graphe.py ecrire`. Montrer à Christophe le nombre de pages et de bases touchées.
2. Après son accord : `python3 notion_graphe.py ecrire --appliquer`.
3. Proposer de créer dans chaque base une vue « Orphelins » filtrée sur `Liens entrants = 0` et `Liens sortants = 0`.

## Mises à jour

`python3 notion_graphe.py api` puis `ecrire --appliquer`, à chaque revue mensuelle et avant un gros passage de jardinage. Les compteurs sont considérés comme périmés au-delà de 30 jours.

## Lire les résultats

- Deux types de liens : « lien » (mention, lien, bloc « lien vers page », relation) et « hiérarchie » (page parente → sous-page, base → ligne). **Le test du graphe ne compte que les liens** : appartenir à une base ne relie une page à rien.
- Orpheline = 0 lien entrant et 0 lien sortant.
- Synthèse à donner : nombre de pages, de liens, d'orphelines et leur part, pages les plus citées (hubs naturels), bases les plus touchées.

## Limites à signaler

- Les pages non partagées avec l'intégration sont invisibles ; les liens vers elles sont ignorés.
- Mode export : les relations entre bases (colonnes des CSV) ne sont pas lues ; le mode api les compte.
- Les commentaires ne sont pas analysés.
- Le bloc YAML n'est mis à jour que s'il existe déjà en premier bloc de la page ; le script n'en crée pas.

## Fin de passage

Ajouter une ligne datée à « Journal de jardinage » (mode, pages, liens, orphelines, compteurs écrits ou non), puis une ligne de bilan dans le chat.