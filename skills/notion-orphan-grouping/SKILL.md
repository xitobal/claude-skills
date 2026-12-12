---
name: "notion-orphan-grouping"
description: "Proposer puis, après validation, rattacher les pages orphelines du Notion de Christophe à des familles de sujets et à un domaine MECE unique, ou les archiver. Pour « orphelins », « regrouper », « rattacher »."
---

# Regrouper les pages orphelines

Objectif : qu'aucune page ne reste un nœud isolé. Chaque orpheline est soit **reliée** (famille, page hub, domaine), soit **archivée**. Toujours en deux temps : un plan validé par Christophe, puis son application avec un journal pour revenir en arrière.

## Socle commun aux skills de jardinage

1. **Lire d'abord « 🧭 Guide de l'espace »** (sous « 🌱 Jardin Notion ») : domaines, conventions, métadonnées, liste fermée des tags. Sans cette page, utiliser les valeurs par défaut ci-dessous.
2. **Domaines MECE par défaut** : Activités, Contexte, Journal, Bibliothèque, Projets, Méthodes & skills, Réseau & équipe, Personnel. Chaque page appartient à un seul domaine.
3. **Standard de métadonnées** : `Domaine`, `Type`, `Statut` (active, en veille, archivée), `Projet`, `Tags` (liste fermée), `Mis à jour` ; dates AAAA-MM-JJ.
   - **Pages dans une base** : propriétés de la base. Si elles manquent, proposer une fois de les ajouter à la base (après accord).
   - **Pages hors base** : bloc de métadonnées en premier bloc de la page, en bloc de code YAML :
     ```yaml
     ---
     domaine: Bibliothèque
     type: note
     statut: active
     projet:
     tags: [ia, gouvernance]
     mis_a_jour: 2026-09-27
     liens_entrants: 3
     liens_sortants: 5
     graphe_mis_a_jour: 2026-09-27
     ---
     ```
     Les trois dernières lignes sont écrites par `notion-graphe` ; les autres skills ne les modifient pas.
4. **Test du graphe** : lire les compteurs de `notion-graphe` (propriétés `Liens entrants` / `Liens sortants`, ou champs du bloc). Orpheline = 0 et 0 (la hiérarchie ne compte pas). Compteurs absents ou de plus de 30 jours : proposer d'abord de relancer `notion-graphe` ; en dernier recours, estimer par `notion-search` sur le titre exact, en le signalant.
5. **Économie de tokens** : titres et métadonnées d'abord ; contenu seulement si nécessaire.
6. **Données sensibles** : ne pas déplacer ni recopier les pages de santé, de deuil, d'identifiants ou d'administratif personnel ; les signaler, proposer au mieux un tag.
7. **Journal de jardinage** : ajouter une ligne datée à « Journal de jardinage » à la fin de chaque passage.

## Contexte de l'espace

Import Evernote, bases au schéma `Name`, `Tags`, `URL`, `Created`, `Updated`, `Reminder`. Base principale : GTD - Inbox (`collection://1f8da466-677a-82e7-9f90-076d3a153b64`). Arborescences d'accueil : « Recherches / … », « #Leplusimportant / Ia au travail / … », « I4T Knowledge / Recensions ». Forfait : pas de recherche IA, SQL plafonné, mode view illimité (filtrer une vue sur `Liens entrants = 0` et `Liens sortants = 0` donne les orphelines d'une base).

## Étape 1 : le plan (sans rien modifier)

1. Partir de `orphelins.csv` de `notion-graphe` ou du dernier « Rapport de jardinage » ; sinon, inventorier comme `notion-data-gardening`.
2. Pour chaque orpheline, trancher : **relier** ou **archiver** (projets clos, notes vides, doublons moins complets, contenus périmés).
3. Regrouper les pages à relier en familles de 5 à 25 pages, chacune affectée à **un seul domaine**. Préférer comme point d'ancrage les pages déjà très citées (hubs naturels révélés par le graphe).
4. Mode de rattachement, du moins au plus intrusif :
   - **Métadonnées** : `Domaine`, `Type` et un tag de la liste fermée. Attention : cela classe la page mais ne crée pas de lien ; elle reste orpheline au sens du graphe tant qu'aucun lien n'est ajouté ;
   - **Page hub** : page d'accueil de famille qui mentionne chaque page (lien entrant garanti) ; elle porte elle-même un bloc de métadonnées ;
   - **Lien croisé** : mentionner la page depuis une page existante très proche ;
   - **Déplacement** : sous une page parente existante du même domaine. Une page qui quitte une base perd ses propriétés : les recopier d'abord dans un bloc de métadonnées.
5. **Pas de nouvelle catégorie de premier niveau** sans au moins 30 pages pour la justifier. Une page qui hésite entre deux domaines révèle un défaut de structure : la signaler pour `notion-mece-audit`.
6. Rédiger « Plan de regroupement – AAAA-MM-JJ » sous « 🌱 Jardin Notion » : par famille, libellé, domaine, pages (mentions), mode, destination, justification ; puis les pages à archiver avec leur raison.
7. **Ne rien appliquer sans validation explicite** de Christophe.

## Étape 2 : l'application

1. Appliquer ce qui est validé : `notion-update-page` (propriétés, bloc, liens croisés), `notion-create-pages` (hubs), `notion-move-pages` (déplacements).
2. **Archiver** = `Statut` à « archivée » ou déplacement sous « 🗄 Archives ». Jamais de suppression.
3. Journal dans le plan : pour chaque page, emplacement, domaine et tags avant et après.
4. Lots de 20 pages au plus, puis un point.
5. En fin d'application, proposer de relancer `notion-graphe` pour vérifier que les pages traitées ne sont plus orphelines, et de mettre à jour le Guide si des hubs ou des tags ont été créés.

## Règles

- Réutiliser les tags de la liste fermée ; tout nouveau tag est ajouté au Guide (10 au plus par passage).
- Terminer par une ligne de bilan, le lien vers le plan, et la question : « Un motif récurrent mérite-t-il de devenir un skill ? »