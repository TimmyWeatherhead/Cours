"""Infrastructure: the rules of the course ids, read from format-rules.json."""

from __future__ import annotations

import re

from .domain import CourseIdRules


def load_rules(section: dict) -> CourseIdRules:
    return CourseIdRules(
        field=section['field'],
        pattern=re.compile(section['pattern']),
        example=section['example'],
        exempt_folder_names=frozenset(section['exempt_folder_names']),
    )
