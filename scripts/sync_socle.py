#!/usr/bin/env python3
"""Recopie shared/socle-commun.md dans chaque skill qui contient la section
« ## Socle commun aux skills de jardinage ».

Le socle a une seule source (shared/socle-commun.md) ; chaque SKILL.md en garde
une copie, parce qu'un skill téléversé dans claude.ai doit se suffire à lui-même.

Usage :
    python scripts/sync_socle.py           # met à jour les copies
    python scripts/sync_socle.py --check   # échoue si une copie diffère (utilisé par lint_skills.py)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "shared" / "socle-commun.md"
SECTION = re.compile(r"## Socle commun aux skills de jardinage\n.*?(?=\n## )", re.S)


def targets():
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        if SECTION.search(path.read_text(encoding="utf-8")):
            yield path


def main():
    check = "--check" in sys.argv
    socle = SOURCE.read_text(encoding="utf-8").strip() + "\n"
    stale = []
    for path in targets():
        text = path.read_text(encoding="utf-8")
        current = SECTION.search(text).group(0)
        if current.strip() != socle.strip():
            new = SECTION.sub(lambda _: socle, text, count=1)
            stale.append(path.parent.name)
            if not check:
                path.write_text(new, encoding="utf-8")
    if check:
        for name in stale:
            print(f"ERREUR  skills/{name}/SKILL.md : socle commun différent de shared/socle-commun.md "
                  f"(lancer python scripts/sync_socle.py)")
        sys.exit(1 if stale else 0)
    print(f"{len(stale)} skill(s) mis à jour : {', '.join(stale) or 'aucun'}")


if __name__ == "__main__":
    main()
