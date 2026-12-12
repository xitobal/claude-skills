#!/usr/bin/env python3
"""Sensor statique des skills (étape Evaluate du CDLC, sans appel au modèle).

Vérifie, pour chaque skills/<nom>/SKILL.md :
  - un en-tête YAML avec name et description ; name = nom du dossier ;
  - une description de 1024 caractères au plus ;
  - aucun secret apparent (jetons Notion, GitHub, Anthropic) ;
  - les skills cités entre accents graves existent dans le dépôt ;
  - les blocs « Socle commun » recopiés dans plusieurs skills sont identiques.

Usage : python scripts/lint_skills.py [--strict]
  --strict : les avertissements font aussi échouer le contrôle.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
SECRET_PATTERNS = [
    (r"\bsecret_[A-Za-z0-9]{20,}", "jeton Notion (secret_)"),
    (r"\bntn_[A-Za-z0-9]{20,}", "jeton Notion (ntn_)"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}", "jeton GitHub"),
    (r"\bsk-ant-[A-Za-z0-9_-]{20,}", "clé Anthropic"),
]
# Noms qui ressemblent à des skills mais n'en sont pas (fichiers, propriétés...).
NOT_SKILLS = {
    "notion-search", "notion-fetch", "notion-query-data-sources",
    "notion-create-pages", "notion-move-pages", "notion-update-page",
}


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def socle(text):
    m = re.search(r"## Socle commun[^\n]*\n(.*?)(?=\n## )", text, re.S)
    return m.group(1).strip() if m else None


def main():
    strict = "--strict" in sys.argv
    errors, warnings = [], []
    names = sorted(p.name for p in SKILLS.iterdir() if (p / "SKILL.md").exists())
    socles = {}
    for name in names:
        path = SKILLS / name / "SKILL.md"
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        fm = frontmatter(text)
        if fm is None:
            errors.append(f"{rel} : en-tête YAML absent")
            continue
        if fm.get("name") != name:
            errors.append(f"{rel} : name « {fm.get('name')} » différent du dossier « {name} »")
        desc = fm.get("description", "")
        if not desc:
            errors.append(f"{rel} : description absente")
        elif len(desc) > 1024:
            errors.append(f"{rel} : description de {len(desc)} caractères (max 1024)")
        for pat, label in SECRET_PATTERNS:
            if re.search(pat, text):
                errors.append(f"{rel} : {label} en clair")
        for ref in sorted(set(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", text))):
            if ref in names or ref in NOT_SKILLS or ref == name:
                continue
            line = next(l for l in text.splitlines() if f"`{ref}`" in l)
            if ref.startswith("notion-") or "skill" in line.lower():
                warnings.append(f"{rel} : cite le skill `{ref}`, absent du dépôt")
        s = socle(text)
        if s:
            socles[name] = s
    if len(set(socles.values())) > 1:
        groups = {}
        for n, s in socles.items():
            groups.setdefault(s, []).append(n)
        detail = " | ".join(", ".join(g) for g in groups.values())
        warnings.append(
            f"« Socle commun » recopié dans {len(socles)} skills en {len(groups)} versions différentes : {detail}"
        )
    for e in errors:
        print(f"ERREUR  {e}")
    for w in warnings:
        print(f"ALERTE  {w}")
    print(f"\n{len(names)} skills, {len(errors)} erreur(s), {len(warnings)} alerte(s).")
    sys.exit(1 if errors or (strict and warnings) else 0)


if __name__ == "__main__":
    main()
