"""Infrastructure: the trap rules of the courses, read from format-rules.json."""

from __future__ import annotations

from .domain import TrapRules


def load_rules(section: dict) -> TrapRules:
    return TrapRules(
        required_titles=tuple(section['required_titles']),
        next_title=section['next_title'],
        folders=tuple(section['folders']),
    )
