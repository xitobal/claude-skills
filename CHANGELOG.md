# Journal des changements

Format : une section par version publiée par `distribute.yml`. Cocher quand le .zip est téléversé dans claude.ai.

## Non publié

- Risques de l'IA (Mickaël Auguy, MaîtreIA, 16/09/2026) traduits en règles : socle commun (sources primaires et « à vérifier », métadonnées `Origine` / `Vérifié`, confidentialité des requêtes, journal qui dit comment annuler) ; rituel-session (Christophe donne ses priorités avant Claude) ; six-pack-of-care-audit (5 questions avant déploiement d'un agent, sortie fournisseur, contre-audit) ; plurality-policy-drafting et plurality-worldview-lens (trois objections finales). 7 scénarios d'évaluation ajoutés, dont les premiers pour les deux skills Plurality.
- [ ] À téléverser dans claude.ai : les 5 skills de jardinage, rituel-session, six-pack-of-care-audit, plurality-policy-drafting, plurality-worldview-lens.
- rituel-session : sixième question de clôture « Écart constaté », qui alimente l'étape Observe (section de la note du jour et texte d'issue prêt à coller).
- Socle commun : une seule source (`shared/socle-commun.md`), recopiée par `sync_socle.py` dans les 5 skills de jardinage, qui en avaient 5 versions ; règles propres à chaque skill dans « Précisions propres à ce skill » ; le Guide de l'espace fait foi en cas de conflit.
- notion-data-gardening : écritures permises explicites (rapport, ligne de journal, CSV d'inventaire local), y compris quand on demande de « corriger ».
- [ ] À téléverser dans claude.ai : notion-data-gardening, notion-mece-audit, notion-orphan-grouping, notion-post-compost, notion-revue-mensuelle.
- Création du dépôt : 11 skills importés depuis claude.ai (versions du 2026-09-05 au 2026-09-27), contrôles statiques, 11 scénarios d'évaluation pour 4 skills, chaîne Evaluate / Distribute / Observe.
- Évaluations : seuil de réussite fixé à 2 essais sur 3 (0,67 faisait échouer 2/3) ; critères manqués affichés dans le journal du workflow.
