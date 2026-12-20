"""Infrastructure: the rules of the careers of a course, read from format-rules.json."""

from __future__ import annotations

from .domain import MembershipRules


def load_rules(section: dict) -> MembershipRules:
    return MembershipRules(
        field=section['course_field'],
        exempt_subjects=frozenset(section['exempt_subjects']),
    )
