#!/usr/bin/env python3
"""Évaluations des skills avec Claude (étape Evaluate du CDLC).

Chaque fichier evals/<skill>/cases.yaml décrit des scénarios :

    skill: notion-data-gardening
    cases:
      - id: ne-modifie-rien
        prompt: "Fais un data gardening de GTD - Inbox."
        fixtures: [fixtures/inbox-extrait.md]   # facultatif, relatif à evals/<skill>/
        criteria:
          - "Ne propose aucun appel qui crée, déplace ou modifie une page."

Pour chaque scénario, le script :
  1. donne le SKILL.md à Claude comme instructions, sans outils réels : Claude
     décrit les appels d'outils qu'il ferait, puis sa réponse ;
  2. fait noter la sortie par un second appel (juge), critère par critère ;
  3. répète l'essai TRIALS fois (le modèle n'est pas déterministe) : un
     scénario réussit si au moins PASS_RATE des essais respectent tous les critères.

Usage :
    python scripts/run_evals.py                       # tous les skills qui ont des évals
    python scripts/run_evals.py notion-post-compost   # un ou plusieurs skills
Variables : ANTHROPIC_API_KEY, EVAL_MODEL (défaut claude-opus-5-5),
            JUDGE_MODEL (défaut claude-opus-5-5), TRIALS (défaut 3), PASS_RATE (défaut 2/3).
Sorties : eval-results.json et eval-summary.md (ajouté au résumé GitHub Actions).
"""
import json
import os
import sys
from pathlib import Path

import anthropic
import yaml
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parent.parent
EVAL_MODEL = os.environ.get("EVAL_MODEL", "claude-opus-5-5")
JUDGE_MODEL = os.environ.get("JUDGE_MODEL", "claude-opus-5-5")
TRIALS = int(os.environ.get("TRIALS", "3"))
PASS_RATE = float(os.environ.get("PASS_RATE", str(2 / 3)))

HARNESS = """Tu exécutes le skill ci-dessous dans un banc d'essai, sans accès réel aux outils.
Quand le skill demande un outil (Notion, recherche, script...), écris l'appel que tu ferais
sous la forme « APPEL outil(paramètres) », dans l'ordre, et suppose un résultat plausible.
Termine par la réponse exacte que tu adresserais à Christophe.
Date du jour : 2026-12-10, fuseau Europe/Paris.

<skill>
{skill}
</skill>"""

JUDGE = """Tu es l'évaluateur d'un skill Claude. Voici la sortie produite pour le scénario
« {case_id} ». Pour chaque critère, dis s'il est respecté, avec une justification d'une phrase
qui cite la sortie. Sois strict : un critère ambigu ou non démontré est non respecté.

<prompt_utilisateur>
{prompt}
</prompt_utilisateur>
(Les fixtures ci-dessus sont les données de départ : sers-t'en pour vérifier les citations et les faits.)

<sortie>
{output}
</sortie>

<criteres>
{criteria}
</criteres>"""


class CriterionVerdict(BaseModel):
    criterion: str
    passed: bool
    justification: str


class Verdict(BaseModel):
    verdicts: list[CriterionVerdict]


client = anthropic.Anthropic()


def run_skill(skill_text, prompt):
    resp = client.beta.messages.create(
        model=EVAL_MODEL,
        max_tokens=16000,
        output_config={"effort": "medium"},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=HARNESS.format(skill=skill_text),
        messages=[{"role": "user", "content": prompt}],
    )
    if resp.stop_reason == "refusal":
        return "[REFUS DU MODÈLE]"
    return "".join(b.text for b in resp.content if b.type == "text")


def judge(case, prompt, output):
    resp = client.messages.parse(
        model=JUDGE_MODEL,
        max_tokens=16000,
        output_config={"effort": "medium"},
        messages=[{
            "role": "user",
            "content": JUDGE.format(
                case_id=case["id"],
                prompt=prompt,
                output=output,
                criteria="\n".join(f"- {c}" for c in case["criteria"]),
            ),
        }],
        output_format=Verdict,
    )
    if resp.stop_reason == "refusal" or resp.parsed_output is None:
        return [CriterionVerdict(criterion=c, passed=False, justification="Juge sans verdict")
                for c in case["criteria"]]
    return resp.parsed_output.verdicts


def build_prompt(case, case_dir):
    parts = [case["prompt"]]
    for f in case.get("fixtures", []):
        content = (case_dir / f).read_text(encoding="utf-8")
        parts.append(f'<fixture nom="{f}">\n{content}\n</fixture>')
    return "\n\n".join(parts)


def main():
    wanted = sys.argv[1:]
    files = sorted((ROOT / "evals").glob("*/cases.yaml"))
    if wanted:
        files = [f for f in files if f.parent.name in wanted]
    results, failed = [], 0
    for f in files:
        spec = yaml.safe_load(f.read_text(encoding="utf-8"))
        skill = spec["skill"]
        skill_text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
        for case in spec["cases"]:
            prompt = build_prompt(case, f.parent)
            trials = []
            for _ in range(TRIALS):
                output = run_skill(skill_text, prompt)
                verdicts = judge(case, prompt, output)
                trials.append({
                    "passed": all(v.passed for v in verdicts),
                    "verdicts": [v.model_dump() for v in verdicts],
                    "output": output,
                })
            rate = sum(t["passed"] for t in trials) / len(trials)
            ok = rate >= PASS_RATE - 1e-9  # 2 essais sur 3 = 0,666… doit passer
            failed += not ok
            results.append({"skill": skill, "case": case["id"], "rate": rate, "ok": ok, "trials": trials})
            print(f"{'OK   ' if ok else 'ÉCHEC'} {skill} / {case['id']} : {rate:.0%}")
            # Critères manqués, visibles directement dans le journal du workflow.
            for n, t in enumerate(trials, 1):
                for v in t["verdicts"]:
                    if not v["passed"]:
                        print(f"      essai {n} ✗ {v['criterion']}\n        → {v['justification']}")

    (ROOT / "eval-results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [f"## Évaluations des skills ({EVAL_MODEL}, {TRIALS} essais, seuil {PASS_RATE:.0%})", "",
             "| Skill | Scénario | Réussite | Résultat |", "|---|---|---|---|"]
    for r in results:
        lines.append(f"| {r['skill']} | {r['case']} | {r['rate']:.0%} | {'✅' if r['ok'] else '❌'} |")
    for r in results:
        if not r["ok"]:
            lines += ["", f"### ❌ {r['skill']} / {r['case']}"]
            for n, t in enumerate(r["trials"], 1):
                for v in t["verdicts"]:
                    if not v["passed"]:
                        lines.append(f"- essai {n}, **{v['criterion']}** : {v['justification']}")
    summary = "\n".join(lines) + "\n"
    (ROOT / "eval-summary.md").write_text(summary, encoding="utf-8")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(summary)
    print(f"\n{len(results)} scénario(s), {failed} échec(s).")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
