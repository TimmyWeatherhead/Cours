"""Infrastructure: the size rules of the courses, read from format-rules.json."""

from __future__ import annotations

from .domain import SizeRules


def load_rules(section: dict) -> SizeRules:
    return SizeRules(
        lowest_kb=section['lowest_kb'],
        highest_kb=section['highest_kb'],
        bytes_per_kb=section['bytes_per_kb'],
        folders=tuple(section['folders']),
    )
