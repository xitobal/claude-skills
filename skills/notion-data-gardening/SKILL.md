---
name: "notion-data-gardening"
description: "Cartographier l'espace Notion de Christophe (familles de sujets, doublons, orphelins, tags en double, chevauchements MECE), sans rien modifier. Pour « data gardening », « pages proches », « doublons », « cartographie Notion »."
---

# Data gardening : cartographier et diagnostiquer

Objectif : produire un diagnostic de l'espace Notion, **sans rien modifier**. Ce skill lit, analyse et rédige un rapport. Il nourrit `notion-orphan-grouping`, `notion-post-compost`, `notion-mece-audit` et `notion-revue-mensuelle`.

## Socle commun aux skills de jardinage

1. **Lire d'abord « 🧭 Guide de l'espace »** (sous « 🌱 Jardin Notion »), l'équivalent Notion d'un CLAUDE.md : carte des domaines, conventions, standard de métadonnées, liste fermée des tags, liste des skills. Sans cette page, utiliser les valeurs par défaut ci-dessous et le signaler.
2. **Domaines MECE par défaut** : Activités, Contexte, Journal, Bibliothèque, Projets, Méthodes & skills, Réseau & équipe, Personnel. Chaque page appartient à un seul domaine.
3. **Standard de métadonnées** : `Domaine`, `Type` (note, article, recension, compte rendu, projet, référence, méthode, journal), `Statut` (active, en veille, archivée), `Projet` (facultatif), `Tags` (liste fermée), `Mis à jour` ; dates AAAA-MM-JJ.
   - **Pages dans une base** : propriétés de la base (la règle).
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
     Mêmes clés et valeurs que les propriétés. Les trois dernières lignes sont écrites par `notion-graphe`. Toute modification par un skill met à jour `mis_a_jour`.
4. **Test du graphe** : lire les compteurs calculés par `notion-graphe`, propriétés `Liens entrants` / `Liens sortants` (pages en base) ou champs `liens_entrants` / `liens_sortants` du bloc (pages hors base). Orpheline = 0 et 0 (la hiérarchie ne compte pas). Si les compteurs manquent ou datent de plus de 30 jours, proposer d'abord de relancer `notion-graphe`. En dernier recours seulement, estimer par `notion-search` sur le titre exact, en le signalant comme approximation.
5. **Économie de tokens** : titres et métadonnées d'abord ; n'ouvrir le contenu que des pages ambiguës ou retenues.
6. **Données sensibles** : ne jamais recopier de mots de passe, identifiants, données de santé ou de deuil. Signaler les pages avec des identifiants en clair et recommander un gestionnaire de mots de passe.
7. **Journal de jardinage** : à la fin de chaque passage, ajouter une ligne datée à « Journal de jardinage » (skill, périmètre, résultat, lien).

## Contexte de l'espace

Import Evernote : chaque carnet est une base au schéma `Name`, `Tags`, `URL`, `Created`, `Updated`, `Reminder`.

- GTD - Inbox : `collection://1f8da466-677a-82e7-9f90-076d3a153b64` (environ 1 740 pages, 87 % sans tag au 27/09/2026)
- Inductio : `collection://91cda466-677a-82ac-b4cd-87db29af1abf`
- Carnet de notes de xitobal : base `11cda466677a80afa125f1fac2011042`
- I4T Knowledge [not shared] : base `11cda466677a803fad3fc4d66aeb445d`
- recherche (sous « Recherches ») : base `11dda466677a80abaac7d149f996bb44`

Arborescences de pages hors base : « Recherches / … », « #Leplusimportant / Ia au travail / … », « I4T Knowledge / Recensions ».

Contraintes du forfait : pas de recherche IA (`notion-search` avec des mots-clés courts) ; SQL de `notion-query-data-sources` plafonné, réservé aux comptages ; lister les pages en base en **mode view** (illimité, 100 lignes par appel, suivre `next_cursor`).

## Démarche

1. **Cadrer** : périmètre (toutes les bases, une base, une arborescence, une période, un thème). Par défaut : GTD - Inbox.
2. **Inventorier** : si Christophe fournit `pages.csv` produit par `notion-graphe`, partir de ce fichier (titres, chemins, compteurs de liens). Sinon : pages en base en mode view ; pages hors base par fetch, niveau par niveau (3 niveaux par défaut), en lisant leur bloc de métadonnées. Pour chaque page : titre, tags, URL, dates, chemin, domaine, présence de métadonnées, liens entrants et sortants. Enregistrer l'inventaire en CSV dans l'espace de travail.
3. **Enrichir avec parcimonie** : lire l'extrait des seules pages au titre vague.
4. **Regrouper** : TF-IDF (accents normalisés, mots vides français et anglais) sur titre, tags et extraits, puis clustering hiérarchique ; nommer chaque famille. Si `graphe.json` est disponible, renforcer la proximité des pages reliées entre elles.
5. **Diagnostiquer** :
   - doublons probables (titres quasi identiques, même URL source ou similarité > 0,8), avec une confiance ;
   - orphelins selon le test du graphe ;
   - pages les plus citées (hubs naturels) ;
   - tags en double ou flous (`admin` / `administratif` / `administrateur`, `Arradon` / `@Arradon`), tags de sens différent selon les bases, tags utilisés moins de 3 fois ;
   - chevauchements MECE (familles réparties sur plusieurs domaines) ;
   - projets clos (non modifiés depuis plus d'un an ou rappel dépassé) ;
   - pages sans métadonnées, et blocs de métadonnées non conformes.
6. **Rapprocher de la structure** : pour chaque famille, le domaine et la page parente qui pourraient l'accueillir.

## Livrable

« Rapport de jardinage – AAAA-MM-JJ » sous « 🌱 Jardin Notion » (créé après accord, sinon brouillon privé) : résumé chiffré (avec la date des compteurs de liens) ; tableau des familles ; tableau des doublons ; orphelins, hubs et projets clos ; tags à fusionner ; pages sans métadonnées ; pages sensibles signalées sans contenu recopié.

## Règles

- Ne jamais déplacer, renommer, fusionner, archiver, supprimer, ni ajouter de métadonnées.
- Terminer par une ligne dans le chat, le lien vers le rapport, et la question : « Un motif récurrent de ce passage mérite-t-il de devenir un skill ? »