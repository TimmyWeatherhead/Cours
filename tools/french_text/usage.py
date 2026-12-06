"""Spelling, wrong turns of phrase, anglicisms and familiar register, each rule grounded on a dictionary."""

from __future__ import annotations

from . import rules, text
from .findings import Finding


def review(lines: list[tuple[int, str]]) -> list[Finding]:
    found: list[Finding] = []
    checks = [(rule, rule.regex) for rule in rules.usage_rules()]
    for number, line in lines:
        words = text.without_works(text.readable(line))
        for rule, pattern in checks:
            if m := pattern.search(words):
                message = f'« {m.group(0).strip()} » : {rule.advice} ({rule.source})'
                found.append(Finding(rule.code, rules.severity(rule.code), number, message))
    return found
