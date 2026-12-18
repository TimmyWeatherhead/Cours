"""Infrastructure: the trap rules of the courses, read from format-rules.json."""

from __future__ import annotations

from .domain import TrapRules


def load_rules(first_titles: list[str], section: dict) -> TrapRules:
    return TrapRules(
        first_titles=tuple(first_titles),
        reworked_titles=tuple(section['titles']),
        folders=tuple(section['folders']),
    )
