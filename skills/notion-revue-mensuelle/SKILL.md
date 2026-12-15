---
name: "notion-revue-mensuelle"
description: "Revue mensuelle de l'espace Notion de Christophe (graphe des liens, orphelins, tags, projets clos, Guide de l'espace, indicateurs). Pour « revue mensuelle », « maintenance Notion », ou quand une tâche programmée du 1er du mois la lance."
---

# Revue mensuelle du jardin Notion

Objectif : les « 30 minutes du 1er du mois » de l'article. Rafraîchir le graphe, contrôler les orphelins, consolider les tags, archiver les projets clos et mettre à jour le Guide, pour que l'espace reste vivant.

## Socle commun aux skills de jardinage

<!-- Généré depuis shared/socle-commun.md par scripts/sync_socle.py : modifier ce fichier-là, pas cette copie. -->

1. **Lire d'abord « 🧭 Guide de l'espace »** (sous « 🌱 Jardin Notion »), l'équivalent Notion d'un CLAUDE.md : carte des domaines, conventions, standard de métadonnées, liste fermée des tags, liste des skills. Sans cette page, utiliser les valeurs par défaut ci-dessous et le signaler. **En cas de contradiction entre ce socle et le Guide, le Guide fait foi.**
2. **Domaines MECE par défaut** : Activités, Contexte, Journal, Bibliothèque, Projets, Méthodes & skills, Réseau & équipe, Personnel. Chaque page appartient à un seul domaine.
3. **Standard de métadonnées** : `Domaine`, `Type` (note, article, recension, compte rendu, projet, référence, méthode, journal), `Statut` (active, en veille, archivée), `Projet` (facultatif), `Tags` (liste fermée), `Mis à jour`, `Origine` (humain, ia, mixte), `Vérifié` (oui, non) ; dates AAAA-MM-JJ.
   - **Pages dans une base** : propriétés de la base (la règle). Si elles manquent, proposer une fois de les ajouter à la base, après accord.
   - **Pages hors base** : bloc de métadonnées en premier bloc de la page, en bloc de code YAML :
     ```yaml
     ---
     domaine: Bibliothèque
     type: note
     statut: active
     projet:
     tags: [ia, gouvernance]
     mis_a_jour: 2026-09-27
     origine: mixte
     verifie: non
     liens_entrants: 3
     liens_sortants: 5
     graphe_mis_a_jour: 2026-09-27
     ---
     ```
     Mêmes clés et valeurs que les propriétés. Les trois dernières lignes sont écrites par `notion-graphe` seul : les autres skills les conservent telles quelles, y compris lors d'une réécriture. Toute modification par un skill met à jour `mis_a_jour`.
   - **Origine et vérification** (risque de pollution des connaissances) : un texte rédigé ou réécrit par Claude reçoit `origine: ia` (ou `mixte` s'il part d'un texte de Christophe) et `verifie: non`. Seul Christophe passe `verifie` à `oui`. Une page `verifie: non` n'est ni rangée en Bibliothèque ni utilisée comme source d'une autre page sans le signaler.
4. **Test du graphe** : lire les compteurs calculés par `notion-graphe`, propriétés `Liens entrants` / `Liens sortants` (pages en base) ou champs `liens_entrants` / `liens_sortants` du bloc (pages hors base). Orpheline = 0 et 0 (la hiérarchie ne compte pas). Si les compteurs manquent ou datent de plus de 30 jours, proposer d'abord de relancer `notion-graphe`. En dernier recours seulement, estimer par `notion-search` sur le titre exact, en le signalant comme approximation.
5. **Économie de tokens** : titres et métadonnées d'abord ; n'ouvrir le contenu que des pages ambiguës, retenues ou ciblées par le skill.
6. **Données sensibles** : ne jamais recopier de mots de passe, d'identifiants, de données de santé ou de deuil. Ne pas déplacer, condenser ni modifier ces pages sans accord explicite. Les signaler ; pour des identifiants en clair, recommander un gestionnaire de mots de passe. **Confidentialité des requêtes** : une question révèle autant qu'un document. Ne jamais mettre dans une requête envoyée hors de Notion (recherche web, API tierce) un nom de client, de dossier ou une stratégie tirés des pages : reformuler en termes génériques, ou demander l'accord de Christophe.
7. **Portabilité** : préférer des structures qui survivent à un export Markdown (titres, listes, mentions, tableaux simples) ; toute valeur calculée est écrite en clair.
8. **Forfait Notion** : pas de recherche IA (`notion-search` avec des mots-clés courts) ; SQL de `notion-query-data-sources` plafonné, réservé aux comptages ; lister les pages en base en mode view (illimité, 100 lignes par appel, suivre `next_cursor`).
9. **Journal de jardinage** : à la fin de chaque passage, ajouter une ligne datée à « Journal de jardinage » (skill, périmètre, résultat, lien). Pour chaque écriture dans Notion, le journal dit quelle page, quelle action, sur quelle base, et comment l'annuler : une erreur doit pouvoir être remontée jusqu'à son origine.
10. **Sources et vérification** (risques d'accoutumance et de contestation des faits) : tout chiffre, citation ou fait repris garde sa source primaire (URL ou page, auteur, date de publication, date de consultation). Une affirmation dont la source primaire n'est pas trouvée est marquée « à vérifier » ; ne jamais présenter comme vérifié ce qui a seulement l'air cohérent.

## Précisions propres à ce skill

- Lire aussi les entrées du mois écoulé dans « Journal de jardinage » avant de commencer.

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