---
name: "notion-post-compost"
description: "Condenser une page Notion de Christophe en gardant l'essentiel, la relier aux pages existantes, lui appliquer le standard de métadonnées et tenir une base de références scorée par citations. Pour « post compost », « condenser », « alléger une page »."
---

# Post compost : condenser une page et relier ses références

Objectif : transformer une page longue en une version courte, dense, bien classée et bien reliée. Les références qui existent en pages deviennent des mentions ; les autres vont dans une base « Références » dont le score monte à chaque citation. Une page compostée n'est jamais orpheline.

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

- **Test du graphe** : la page sort du traitement avec au moins un lien sortant et un lien entrant. Ses compteurs indiquent l'état avant traitement ; ils seront recalculés au prochain passage de `notion-graphe`.
- **Économie de tokens** : lire la page cible en entier, mais chercher les références avec des mots-clés courts.
- **Données sensibles** : ne pas composter une page qui en contient ; la signaler.

## La base « Références »

Au premier passage, chercher la base « Références » sous « 🌱 Jardin Notion » ; sinon la créer après accord :

- `Nom` (titre) ; `Type` (Personne, Livre/Article, Concept, Organisation, Outil, Lien web) ; `URL` ;
- `Pages citantes` (texte, mentions) ; `Nb pages citantes` (nombre) ; `Occurrences` (nombre) ; `Dernière citation` (date) ;
- `Score` (nombre, écrit par le skill) = `Nb pages citantes × 3 + Occurrences + 2 si citée dans les 90 derniers jours` ;
- `À promouvoir` (case à cocher, écrite par le skill) : cochée si `Score ≥ 10`.

Les mentions placées dans `Pages citantes` sont de vrais liens : `notion-graphe` les compte, ce qui relie aussi les pages citées à la base « Références ».

## Démarche

1. **Lire** la page cible avec fetch (vérifier `truncated`), y compris ses métadonnées et ses compteurs de liens.
2. **Qualifier** : domaine, type, statut. Un projet clos relève plutôt de l'archivage ; un contenu pérenne, de la Bibliothèque ou des Méthodes.
3. **Extraire l'essentiel** : idées clés, décisions, chiffres, citations à garder mot pour mot, questions ouvertes.
4. **Relier les références** (personnes, œuvres, concepts, organisations, outils, liens) : page existante trouvée avec `notion-search` → mention ; sinon, ligne créée ou complétée dans « Références ».
5. **Mettre à jour les scores** : +1 `Occurrences` par citation ; si la page n'est pas déjà dans `Pages citantes`, l'ajouter et +1 `Nb pages citantes` ; `Dernière citation` = aujourd'hui ; recalculer `Score` et `À promouvoir`. Ne jamais compter deux fois la même page.
6. **Garantir le lien entrant** : si `Liens entrants` vaut 0, proposer de mentionner la page dans le hub de sa famille ou la page parente de son domaine.
7. **Proposer la nouvelle version** avant d'écrire : texte condensé, taux de réduction, métadonnées proposées, références reliées et ajoutées, et la ligne prévue pour le Journal de jardinage : page réécrite, action (condensation), et annulation (« restaurer depuis le bloc Version originale (AAAA-MM-JJ) »).
8. **Après validation**, réécrire la page :
   - métadonnées : propriétés si la page est en base, sinon bloc de métadonnées en premier bloc ;
   - le texte condensé ;
   - une section « Références » : mentions des pages liées, puis autres références triées par score ;
   - un bloc repliable « Version originale (AAAA-MM-JJ) » avec le texte d'origine intégral ;
   - puis la ligne du Journal de jardinage annoncée à l'étape 7.
9. **Signaler les promotions** : références au score ≥ 10, candidates à leur propre page (créée seulement sur accord).

## Règles

- Ne jamais supprimer d'information sans la conserver dans « Version originale ».
- Garder la langue d'origine ; viser environ 60 % de réduction, sauf autre consigne.
- Pour plusieurs pages, un point toutes les 5 pages.
- Terminer par une ligne de bilan, le lien vers la page, et la question : « Un motif récurrent mérite-t-il de devenir un skill ? »