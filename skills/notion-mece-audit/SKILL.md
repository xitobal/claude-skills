---
name: "notion-mece-audit"
description: "Auditer l'arborescence Notion de Christophe selon le principe MECE, proposer un remembrement (domaines cibles, fusion des tags, plan de migration) et rédiger le Guide de l'espace. Pour « audit MECE », « remembrement », « restructurer Notion »."
---

# Audit MECE et remembrement de l'arborescence

Objectif : vérifier que la structure de premier niveau est **mutuellement exclusive** (pas de chevauchement) et **collectivement exhaustive** (pas de trou), puis proposer une arborescence cible et un plan de migration par étapes. C'est la fondation des autres skills de jardinage : il crée et tient à jour « 🧭 Guide de l'espace ».

## Socle commun aux skills de jardinage

1. **Lire d'abord « 🧭 Guide de l'espace »** (sous « 🌱 Jardin Notion ») s'il existe.
2. **Domaines MECE par défaut** (point de départ, à ajuster par l'audit) : Activités, Contexte, Journal, Bibliothèque, Projets, Méthodes & skills, Réseau & équipe, Personnel.
3. **Standard de métadonnées** : `Domaine`, `Type`, `Statut` (active, en veille, archivée), `Projet`, `Tags` (liste fermée), `Mis à jour` ; dates AAAA-MM-JJ. Propriétés pour les pages en base ; bloc de métadonnées (bloc de code YAML en premier bloc, mêmes clés, plus `liens_entrants`, `liens_sortants`, `graphe_mis_a_jour` écrits par `notion-graphe`) pour les pages hors base.
4. **Test du graphe** : lire les compteurs de `notion-graphe` (propriétés `Liens entrants` / `Liens sortants` ou champs du bloc) ; s'ils manquent ou datent de plus de 30 jours, proposer de relancer `notion-graphe` avant l'audit.
5. **Économie de tokens**, **données sensibles** (jamais recopiées, jamais déplacées sans accord explicite).
6. **Journal de jardinage** : une ligne datée à la fin de chaque passage.

## Contexte de l'espace

Import Evernote : bases GTD - Inbox (`collection://1f8da466-677a-82e7-9f90-076d3a153b64`, environ 1 740 pages dont 87 % sans tag), Inductio (`collection://91cda466-677a-82ac-b4cd-87db29af1abf`), Carnet de notes de xitobal, I4T Knowledge [not shared], recherche. Arborescences hors base : « Recherches », « #Leplusimportant », « I4T Knowledge / Recensions », « Secafi Saison 2025 ». Les tags se recoupent entre bases (`santé`, `TransfoNum`, `SiteWeb`, `kimsufi`, `@Acheter`, `!Maintenant`…). Forfait : pas de recherche IA, SQL plafonné, mode view illimité. Pour lister les pages de premier niveau, utiliser les outils de liste de pages privées et partagées du connecteur Notion.

## Phase 1 : l'audit (sans rien modifier)

1. **Cartographier le premier niveau** : chaque base et chaque page racine, avec son volume, sa période d'activité, ses tags dominants et, si `graphe.json` est disponible, sa part d'orphelines. S'appuyer sur le dernier « Rapport de jardinage » s'il existe.
2. **Tester l'exclusion mutuelle** : familles de sujets présentes dans plusieurs conteneurs ; tags de même sens dans plusieurs bases ; pages dont on ne sait pas où elles vont. Dans le graphe, beaucoup de liens entre deux conteneurs signalent souvent un découpage artificiel d'un même sujet. Règle de l'article : si on hésite sur l'endroit où ranger une page, la structure est à revoir.
3. **Tester l'exhaustivité** : pages qui n'entrent dans aucun domaine ; part des « boîtes de réception » (GTD - Inbox) qui servent de fourre-tout.
4. **Tester la granularité** : conteneurs de moins de 30 pages (à fusionner ?), conteneurs de plusieurs centaines de pages sans sous-structure (à découper ?), profondeur excessive.
5. **Séparer pérenne et temporaire** : contexte et références durables d'un côté, projets à échéance de l'autre ; repérer les projets clos restés mêlés au pérenne.
6. **Auditer les tags** : inventaire complet, variantes, doublons, tags de contexte GTD (`@Maison`, `!Next`) mêlés aux tags de sujet. Viser une liste fermée de 30 à 50 tags de sujet, les tags de contexte GTD formant une liste à part.
7. **Mesurer** : taux de pages sans métadonnées, taux d'orphelins, nombre de tags, pour suivre l'évolution.

## Phase 2 : la proposition de remembrement

1. **Arborescence cible** de 6 à 8 domaines. Pour chacun : rôle, ce qu'il **contient**, ce qu'il **ne contient pas**, exemples, conteneurs actuels qui s'y rattachent. Ne créer un domaine que si au moins 30 pages le justifient.
2. **Règles de décision** pour les cas ambigus (par exemple : un plan stratégique va dans Activités, jamais dans Projets ; une note datée va dans Journal, jamais dans Bibliothèque).
3. **Table de correspondance** : emplacement actuel → domaine cible, avec l'action (renseigner `Domaine`, déplacer, garder la base telle quelle).
4. **Fusion des tags** : ancien tag → nouveau tag, tags à supprimer, liste fermée finale.
5. **Plan de migration par vagues** : commencer par le domaine le plus simple ; lots de 20 pages ; ajouter d'abord les propriétés `Domaine`, `Type`, `Statut` aux bases (une modification de schéma par base, après accord) avant tout déplacement. Préférer renseigner `Domaine` plutôt que déplacer : les bases importées peuvent rester en place.
6. Rédiger « Audit MECE – AAAA-MM-JJ » sous « 🌱 Jardin Notion » avec le diagnostic, la cible, la correspondance, la fusion des tags et le plan. **Rien n'est appliqué sans validation explicite, vague par vague.**

## Phase 3 : le Guide de l'espace

Créer ou mettre à jour « 🧭 Guide de l'espace ». Il dit où trouver quoi, sans contenir le savoir lui-même ; le garder court (l'article fixe 500 lignes comme maximum) :

- la carte des domaines avec leur périmètre en une ligne et un lien ;
- les règles de décision ;
- les conventions de nommage (dates AAAA-MM-JJ, titres explicites) ;
- le standard de métadonnées et le modèle du bloc YAML pour les pages hors base ;
- la liste fermée des tags ;
- la liste des skills de jardinage avec une ligne de description, dont `notion-graphe` et l'emplacement du script ;
- la date de dernière mise à jour.

## Phase 4 : l'application (vague par vague, après validation)

- Modifier les schémas, renseigner les métadonnées, fusionner les tags, déplacer les pages selon le plan validé.
- Une page qui quitte une base reçoit d'abord un bloc de métadonnées reprenant ses propriétés.
- Journal de migration dans la page d'audit : avant, après, date. Jamais de suppression.
- Après chaque vague, proposer de relancer `notion-graphe` pour mesurer l'effet (orphelins, liens entre domaines).

## Règles

- Le MECE naît de la réalité, pas de la théorie : partir des volumes observés, pas d'un schéma idéal.
- Terminer par une ligne de bilan, le lien vers l'audit, et la question : « Un motif récurrent mérite-t-il de devenir un skill ? »