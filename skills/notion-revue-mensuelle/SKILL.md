---
name: "notion-revue-mensuelle"
description: "Revue mensuelle de l'espace Notion de Christophe (graphe des liens, orphelins, tags, projets clos, Guide de l'espace, indicateurs). Pour « revue mensuelle », « maintenance Notion », ou quand une tâche programmée du 1er du mois la lance."
---

# Revue mensuelle du jardin Notion

Objectif : les « 30 minutes du 1er du mois » de l'article. Rafraîchir le graphe, contrôler les orphelins, consolider les tags, archiver les projets clos et mettre à jour le Guide, pour que l'espace reste vivant.

## Socle commun aux skills de jardinage

1. **Lire d'abord « 🧭 Guide de l'espace »** et les entrées du mois écoulé dans « Journal de jardinage » (sous « 🌱 Jardin Notion »).
2. **Standard de métadonnées** : propriétés pour les pages en base ; bloc de métadonnées YAML en premier bloc pour les pages hors base (`domaine`, `type`, `statut`, `projet`, `tags`, `mis_a_jour`, plus `liens_entrants`, `liens_sortants`, `graphe_mis_a_jour` écrits par `notion-graphe`).
3. **Test du graphe** : compteurs `Liens entrants` / `Liens sortants` de `notion-graphe` ; orpheline = 0 et 0 (la hiérarchie ne compte pas).
4. **Économie de tokens**, **données sensibles** : mêmes règles que `notion-data-gardening`.
5. **Journal de jardinage** : ajouter une ligne à la fin de la revue.

Forfait Notion : pas de recherche IA, SQL plafonné (réserver aux comptages d'indicateurs), mode view illimité.

## Périmètre

Les pages créées ou modifiées depuis la dernière revue, plus les indicateurs globaux. Pas de réanalyse complète : c'est le rôle de `notion-data-gardening` et de `notion-mece-audit`.

## Checklist

1. **Rafraîchir le graphe** : demander à Christophe de lancer (ou lancer sur son ordinateur si c'est possible dans la session) `python3 notion_graphe.py api` puis `python3 notion_graphe.py ecrire --appliquer` (voir `notion-graphe`). Si ce n'est pas possible, travailler avec les compteurs existants et indiquer leur date.
2. **Nouvelles pages** : lister les pages créées dans le mois (mode view, filtre sur la date de création). Pour chacune : métadonnées ? domaine ? liens ?
3. **Orphelins** : nouvelles orphelines et évolution du total ; proposer relier ou archiver.
4. **Tags** : tags hors liste fermée et variantes apparues ; proposer leur fusion.
5. **Projets clos** : pages de type projet dont l'échéance ou le rappel est dépassé, ou sans modification depuis plus de 3 mois ; proposer `Statut` = archivée.
6. **Références** : dans « Références », lister les références cochées « À promouvoir ».
7. **Pages sensibles** : signaler toute nouvelle page contenant des identifiants en clair.
8. **Guide de l'espace** : proposer les mises à jour nécessaires (hubs, tags, skills, règles de décision) ; vérifier qu'il reste court.
9. **Skills émergents** : relire les réponses à « faut-il en faire un skill ? » dans le Journal de jardinage et les notes de clôture du mois ; proposer les skills qui reviennent.
10. **Indicateurs** : pages totales, liens, % orphelines, % sans métadonnées, nombre de tags ; comparer au mois précédent.

## Livrable

« Revue mensuelle – AAAA-MM » sous « 🌱 Jardin Notion » : indicateurs et tendance (avec la date du graphe), puis une liste de décisions à valider (cases à cocher), groupées par point de la checklist.

## Mode programmé et mode interactif

- **Lancée par une tâche programmée** (personne n'est là) : produire uniquement la page de revue et la ligne de journal, avec les compteurs existants. **Ne rien modifier d'autre.** Rappeler en tête de page de relancer le script si les compteurs ont plus de 30 jours.
- **Lancée par Christophe** : après la revue, appliquer les décisions cochées, en déléguant à `notion-orphan-grouping` (rattachements, archivage) et à `notion-mece-audit` (tags, Guide).
- Si aucune tâche programmée n'existe, proposer d'en créer une le 1er de chaque mois au matin (heure de Paris), qui lance ce skill.

## Règles

- Jamais de suppression. Archiver = `Statut` archivée ou déplacement sous « 🗄 Archives », après accord.
- Terminer par une ligne de bilan et le lien vers la revue.