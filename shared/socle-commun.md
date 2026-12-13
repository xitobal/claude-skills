## Socle commun aux skills de jardinage

<!-- Généré depuis shared/socle-commun.md par scripts/sync_socle.py : modifier ce fichier-là, pas cette copie. -->

1. **Lire d'abord « 🧭 Guide de l'espace »** (sous « 🌱 Jardin Notion »), l'équivalent Notion d'un CLAUDE.md : carte des domaines, conventions, standard de métadonnées, liste fermée des tags, liste des skills. Sans cette page, utiliser les valeurs par défaut ci-dessous et le signaler. **En cas de contradiction entre ce socle et le Guide, le Guide fait foi.**
2. **Domaines MECE par défaut** : Activités, Contexte, Journal, Bibliothèque, Projets, Méthodes & skills, Réseau & équipe, Personnel. Chaque page appartient à un seul domaine.
3. **Standard de métadonnées** : `Domaine`, `Type` (note, article, recension, compte rendu, projet, référence, méthode, journal), `Statut` (active, en veille, archivée), `Projet` (facultatif), `Tags` (liste fermée), `Mis à jour` ; dates AAAA-MM-JJ.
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
     liens_entrants: 3
     liens_sortants: 5
     graphe_mis_a_jour: 2026-09-27
     ---
     ```
     Mêmes clés et valeurs que les propriétés. Les trois dernières lignes sont écrites par `notion-graphe` seul : les autres skills les conservent telles quelles, y compris lors d'une réécriture. Toute modification par un skill met à jour `mis_a_jour`.
4. **Test du graphe** : lire les compteurs calculés par `notion-graphe`, propriétés `Liens entrants` / `Liens sortants` (pages en base) ou champs `liens_entrants` / `liens_sortants` du bloc (pages hors base). Orpheline = 0 et 0 (la hiérarchie ne compte pas). Si les compteurs manquent ou datent de plus de 30 jours, proposer d'abord de relancer `notion-graphe`. En dernier recours seulement, estimer par `notion-search` sur le titre exact, en le signalant comme approximation.
5. **Économie de tokens** : titres et métadonnées d'abord ; n'ouvrir le contenu que des pages ambiguës, retenues ou ciblées par le skill.
6. **Données sensibles** : ne jamais recopier de mots de passe, d'identifiants, de données de santé ou de deuil. Ne pas déplacer, condenser ni modifier ces pages sans accord explicite. Les signaler ; pour des identifiants en clair, recommander un gestionnaire de mots de passe.
7. **Portabilité** : préférer des structures qui survivent à un export Markdown (titres, listes, mentions, tableaux simples) ; toute valeur calculée est écrite en clair.
8. **Forfait Notion** : pas de recherche IA (`notion-search` avec des mots-clés courts) ; SQL de `notion-query-data-sources` plafonné, réservé aux comptages ; lister les pages en base en mode view (illimité, 100 lignes par appel, suivre `next_cursor`).
9. **Journal de jardinage** : à la fin de chaque passage, ajouter une ligne datée à « Journal de jardinage » (skill, périmètre, résultat, lien).
