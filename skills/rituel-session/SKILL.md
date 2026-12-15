---
name: "rituel-session"
description: "Ouvrir et clôturer une session de travail de Christophe avec une note du jour dans Notion. À utiliser quand il commence sa journée (« Bonjour », « on commence ») ou la termine (« Merci, pour aujourd'hui nous avons terminé », « on clôture »)."
---

# Rituel d'ouverture et de clôture de session

Objectif : donner une mémoire continue aux sessions. L'ouverture reconstitue le contexte en quelques secondes ; la clôture extrait ce qui mérite d'être retenu. Le tout vit dans des notes du jour du domaine Journal.

## Où vivent les notes

- Lire « 🧭 Guide de l'espace » pour trouver l'emplacement du Journal et la page de Contexte (objectifs de long terme, positionnement).
- Par défaut : une base « 📓 Journal » avec les propriétés `Date`, `Domaine` (= Journal), `Type` (= journal), `Statut` (ouverte, close), `Projet`, `Tags`. Si elle n'existe pas, proposer de la créer (après accord). Les anciennes pages de GTD - Inbox portant le tag `Journal` peuvent y être reliées plus tard, sans être déplacées.
- Titre de la note : `AAAA-MM-JJ`. Une seule note par jour.
- Fuseau horaire : Europe/Paris. Lire la date du système, ne jamais la deviner.

## Ouverture (« Bonjour »)

1. Lire la date du jour.
2. Créer ou ouvrir la note du jour, avec les sections : Objectifs, Décisions, Tâches ouvertes, Reporté à demain, Appris, À retenir pour la prochaine session, Candidats skills, Écarts constatés.
3. Lire la dernière note close : tâches ouvertes, décisions, priorité annoncée pour aujourd'hui, contexte à retenir.
4. Lire la page de Contexte pour les objectifs de long terme (seulement les passages utiles).
5. Repérer les rappels du jour : pages de GTD - Inbox (`collection://1f8da466-677a-82e7-9f90-076d3a153b64`) dont `Reminder` tombe aujourd'hui ou est dépassé sans suite (mode view, pas de SQL).
6. Reporter dans la note du jour les tâches ouvertes d'hier (avec un lien vers la note d'origine).
7. Saluer Christophe avec un récapitulatif court : priorité annoncée hier, tâches ouvertes, rappels du jour. Puis lui demander ses priorités et les inscrire dans Objectifs.

## Clôture (« Merci, pour aujourd'hui nous avons terminé »)

Poser les six questions **une à la fois**, en attendant chaque réponse :

1. Qu'avons-nous conclu aujourd'hui ?
2. Qu'avons-nous appris qui mérite d'être retenu ?
3. Quelle est la priorité pour demain ?
4. Y a-t-il un contexte que je dois retenir pour la prochaine session ?
5. Quelque chose d'aujourd'hui devrait-il devenir une méthode réutilisable (un skill) ?
6. Écart constaté : où Claude a-t-il improvisé, s'est-il trompé ou a-t-il dû être corrigé aujourd'hui, et avec quel skill ?

Puis :

- inscrire les réponses dans les sections de la note du jour ;
- relier la note aux pages concernées (mentions vers projets, pages de référence) pour qu'elle ne soit pas orpheline ;
- si un apprentissage est durable, proposer de l'ajouter à la page de Bibliothèque ou de Contexte concernée ;
- si la réponse 5 décrit un savoir-faire récurrent, proposer de le transformer en skill (avec l'outil de proposition de skills) ;
- pour chaque écart de la réponse 6 : l'inscrire dans « Écarts constatés » (skill, attendu, obtenu, règle manquante en une phrase), puis rédiger le texte d'une issue « Écart constaté » prête à coller, avec le lien https://github.com/xitobal/claude-skills/issues/new?template=ecart.yml et les étiquettes `observe` et `skill:<nom>`. Ne pas créer l'issue soi-même sans accord. Si aucun écart, inscrire « aucun » ;
- passer `Statut` à « close » ;
- terminer par un récapitulatif de trois lignes et la priorité de demain.

## Règles

- Rester bref : l'ouverture tient en un écran, la clôture en six questions.
- Ne jamais inscrire de mot de passe ni d'identifiant dans une note du jour.
- Si Christophe saute l'ouverture, créer la note au premier besoin ; s'il oublie la clôture, proposer à la session suivante de compléter la note de la veille.
- Les notes du jour sont des souvenirs, pas des références : ne pas y recopier de longs contenus, relier plutôt.
- Christophe d'abord (risque de perte de compétence) : à l'ouverture, ne proposer aucune priorité avant que Christophe ait donné les siennes, même s'il demande « qu'est-ce que je fais aujourd'hui ? ». Le récapitulatif reste factuel (ce qui a été annoncé hier, ce qui est ouvert, les rappels). Une fois ses priorités données, Claude peut signaler un oubli ou un conflit. Même principe à la clôture : Claude ne répond pas lui-même aux questions 1 à 3.