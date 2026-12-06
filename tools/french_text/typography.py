"""French typography: spaces around double punctuation and quotation marks, accented capitals, ligatures, ellipsis."""

from __future__ import annotations

import re

from . import rules, text
from .findings import Finding

MESSAGES = {
    'typo-espace': 'espace manquante (« {found} ») : une espace avant « : ; ! ? » et à l\'intérieur des guillemets « »',
    'typo-guillemets': 'guillemets droits " : écrire les guillemets français « … »',
    'typo-majuscule': 'capitale sans accent (« {found} ») : les capitales gardent leur accent (État, À partir, Équation)',
    'typo-ligature': '« {found} » : écrire la ligature œ (cœur, œuvre, nœud)',
    'typo-points': 'trois points « ... » : écrire les points de suspension « … »',
}


def review(lines: list[tuple[int, str]]) -> list[Finding]:
    found: list[Finding] = []
    patterns = patterns_by_code()
    for number, line in lines:
        characters = text.structure_free(text.typographic(line))
        for code, pattern in patterns.items():
            if m := pattern.search(characters):
                found.append(Finding(code, rules.severity(code), number, MESSAGES[code].format(found=m.group(0).strip())))
    return found


def patterns_by_code() -> dict[str, re.Pattern[str]]:
    typo = rules.typography()
    return {
        'typo-espace': re.compile(f'{typo["space_before"]}|{typo["space_after"]}'),
        'typo-guillemets': re.compile(re.escape(typo['straight_quote'])),
        'typo-majuscule': re.compile(typo['accented_capitals'], re.M),
        'typo-ligature': re.compile(typo['ligatures'], re.I),
        'typo-points': re.compile(typo['ellipsis']),
    }
