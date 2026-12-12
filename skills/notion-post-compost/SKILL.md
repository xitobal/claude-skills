---
name: "notion-post-compost"
description: "Condenser une page Notion de Christophe en gardant l'essentiel, la relier aux pages existantes, lui appliquer le standard de métadonnées et tenir une base de références scorée par citations. Pour « post compost », « condenser », « alléger une page »."
---

# Post compost : condenser une page et relier ses références

Objectif : transformer une page longue en une version courte, dense, bien classée et bien reliée. Les références qui existent en pages deviennent des mentions ; les autres vont dans une base « Références » dont le score monte à chaque citation. Une page compostée n'est jamais orpheline.

## Socle commun aux skills de jardinage

1. **Lire d'abord « 🧭 Guide de l'espace »** (sous « 🌱 Jardin Notion »). Sans cette page, utiliser les valeurs par défaut ci-dessous.
2. **Domaines MECE par défaut** : Activités, Contexte, Journal, Bibliothèque, Projets, Méthodes & skills, Réseau & équipe, Personnel.
3. **Standard de métadonnées** : `Domaine`, `Type`, `Statut`, `Projet`, `Tags` (liste fermée), `Mis à jour` ; dates AAAA-MM-JJ.
   - **Pages dans une base** : propriétés de la base.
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
     Les trois dernières lignes sont écrites par `notion-graphe` : les conserver telles quelles lors d'une réécriture.
4. **Test du graphe** : la page sort du traitement avec au moins un lien sortant et un lien entrant. Les compteurs de `notion-graphe` (propriétés `Liens entrants` / `Liens sortants` ou champs du bloc) indiquent l'état avant traitement ; ils seront recalculés au prochain passage de `notion-graphe`.
5. **Économie de tokens** : lire la page cible en entier, mais chercher les références avec des mots-clés courts.
6. **Données sensibles** : ne pas composter une page qui contient des identifiants, des données de santé ou de deuil ; la signaler.
7. **Portabilité** : préférer des structures qui survivent à un export Markdown (titres, listes, mentions, tableaux simples) ; toute valeur calculée est écrite en clair.
8. **Journal de jardinage** : ajouter une ligne datée à « Journal de jardinage » à la fin de chaque passage.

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
7. **Proposer la nouvelle version** avant d'écrire : texte condensé, taux de réduction, métadonnées proposées, références reliées et ajoutées.
8. **Après validation**, réécrire la page :
   - métadonnées : propriétés si la page est en base, sinon bloc de métadonnées en premier bloc ;
   - le texte condensé ;
   - une section « Références » : mentions des pages liées, puis autres références triées par score ;
   - un bloc repliable « Version originale (AAAA-MM-JJ) » avec le texte d'origine intégral.
9. **Signaler les promotions** : références au score ≥ 10, candidates à leur propre page (créée seulement sur accord).

## Règles

- Ne jamais supprimer d'information sans la conserver dans « Version originale ».
- Garder la langue d'origine ; viser environ 60 % de réduction, sauf autre consigne.
- Pour plusieurs pages, un point toutes les 5 pages.
- Terminer par une ligne de bilan, le lien vers la page, et la question : « Un motif récurrent mérite-t-il de devenir un skill ? »