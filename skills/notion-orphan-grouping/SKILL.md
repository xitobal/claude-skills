---
name: "notion-orphan-grouping"
description: "Proposer puis, après validation, rattacher les pages orphelines du Notion de Christophe à des familles de sujets et à un domaine MECE unique, ou les archiver. Pour « orphelins », « regrouper », « rattacher »."
---

# Regrouper les pages orphelines

Objectif : qu'aucune page ne reste un nœud isolé. Chaque orpheline est soit **reliée** (famille, page hub, domaine), soit **archivée**. Toujours en deux temps : un plan validé par Christophe, puis son application avec un journal pour revenir en arrière.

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

- Pages sensibles ou d'administratif personnel : ne pas les rattacher ni les archiver ; au mieux, proposer un tag.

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