# Claude Skills

Mes skills Claude (jardin Notion, rituel de session, Plurality, 6-Pack of Care), gérés comme du code
selon le **Context Development Lifecycle** (CDLC) de Patrick Debois (Tessl, février 2026) :
le contexte donné à l'agent est un artefact qu'on **génère**, **évalue**, **distribue** et **observe**, en boucle.

> « Every evaluation failure is a specification you didn't write. »

## Structure

```
skills/<nom>/SKILL.md        le contexte lui-même (source de vérité)
shared/socle-commun.md       socle commun aux 5 skills de jardinage, recopié par scripts/sync_socle.py
evals/<nom>/cases.yaml       scénarios de test du skill (+ fixtures/)
scripts/lint_skills.py       contrôles statiques, sans appel au modèle
scripts/run_evals.py         évaluations par Claude (exécution + juge, plusieurs essais)
scripts/notion_graphe.py     graphe des liens Notion (à ajouter depuis mon dossier jardin-notion)
.github/workflows/           la chaîne CI/CD : evaluate.yml, distribute.yml, observe.yml
.github/ISSUE_TEMPLATE/      « Écart constaté » : l'entrée de l'étape Observe
CHANGELOG.md                 historique et suivi des téléversements dans claude.ai
```

## La boucle CDLC dans ce dépôt

| Étape | Où | Ce qui se passe |
|---|---|---|
| **Generate** | branche + pull request | Je modifie un `SKILL.md` (souvent avec Claude, mais je relis) et j'ajoute le scénario qui prouve le nouveau comportement. |
| **Evaluate** | `evaluate.yml` | À chaque pull request : `lint_skills.py`, puis `run_evals.py` sur les skills modifiés (3 essais par scénario, réussite si au moins 2 sur 3). Le 1er du mois : tous les scénarios, pour repérer une dérive due au modèle. En lancement manuel : comparer un autre modèle avant d'en changer. |
| **Distribute** | `distribute.yml` | À chaque fusion sur `main` : version datée `vAAAA.MM.JJ-N`, avec un `.zip` par skill modifié et les notes de version. Je téléverse les `.zip` dans claude.ai (pas d'API publique pour les skills d'un compte claude.ai). |
| **Observe** | issues « Écart constaté » + `observe.yml` | Quand Claude improvise ou que je le corrige, j'ouvre une issue (étiquettes `observe` et `skill:<nom>`). Le 1er du mois, une issue « Revue Observe – AAAA-MM » regroupe les écarts par skill : chacun devient une pull request (règle + scénario). |

Le rituel de clôture (`rituel-session`) et la revue mensuelle Notion (`notion-revue-mensuelle`) sont les deux moments naturels pour ouvrir ces issues.

## Mise en route

1. **Secret** : Settings → Secrets and variables → Actions → `ANTHROPIC_API_KEY` (clé de la Console Claude, compte distinct de claude.ai). Sans elle, seuls les contrôles statiques tournent.
2. **Étiquettes** : créer `observe`, `revue` et une `skill:<nom>` par skill (ou `gh label create`).
3. **Protection de `main`** : exiger la vérification *Evaluate* avant fusion.
4. **En local** :
   ```bash
   python -m venv .venv && . .venv/bin/activate   # Windows : .venv\Scripts\activate
   pip install -r requirements.txt
   python scripts/lint_skills.py
   python scripts/run_evals.py notion-post-compost
   ```

## Coût des évaluations

Chaque scénario = 3 essais × 2 appels (exécution + juge) avec Claude Opus 5.5 (4 $ / 20 $ par million de jetons).
Les 9 scénarios initiaux coûtent de l'ordre de 1 à 2 $ par passage complet. Réduire avec `TRIALS=1` en local,
ou `JUDGE_MODEL=claude-haiku-5-5` si la qualité de notation reste bonne.

## Socle commun : une seule source

Le « Socle commun aux skills de jardinage » se modifie **uniquement** dans `shared/socle-commun.md`,
puis `python scripts/sync_socle.py` le recopie dans les 5 skills (chaque skill téléversé dans claude.ai
doit rester autonome). `lint_skills.py` échoue si une copie diverge. Ce qui est propre à un skill va
dans sa section « Précisions propres à ce skill ». En cas de conflit, le « 🧭 Guide de l'espace » fait foi.

## Points connus

- `plurality-worldview-lens` cite un skill `bridging-consensus-facilitator` qui n'existe pas ici.
