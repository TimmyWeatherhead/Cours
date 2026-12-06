"""Acronyms spelled out at their first use: « bureau des méthodes (BM) » or « BM (bureau des méthodes) »."""

from __future__ import annotations

import re

from . import rules, text
from .findings import Finding


def review(lines: list[tuple[int, str]], code: str, known: frozenset[str] = frozenset()) -> list[Finding]:
    """The acronyms whose first use is not explained, except the known ones."""
    settings = rules.acronym_rules()
    pattern = re.compile(settings['pattern'])
    roman = re.compile(settings['roman_numeral'])
    seen: set[str] = set(known)
    found: list[Finding] = []
    for number, line in lines:
        words = text.without_works(text.readable(line))
        for m in pattern.finditer(words):
            acronym = m.group(0)
            if acronym in seen or roman.match(acronym):
                continue
            seen.add(acronym)
            if not explained(acronym, words):
                message = f'sigle « {acronym} » sans explication à sa première apparition : écrire « mots en entier ({acronym}) » ou « {acronym} (mots en entier) »'
                found.append(Finding(code, rules.severity(code), number, message))
    return found


def explained(acronym: str, words: str) -> bool:
    escaped = re.escape(acronym)
    return bool(re.search(rf'\(\s*{escaped}\s*\)|\b{escaped}\s*\([^)]*[a-zà-ÿ]{{3}}', words))


def known_acronyms() -> frozenset[str]:
    return frozenset(rules.acronym_rules()['known'])
