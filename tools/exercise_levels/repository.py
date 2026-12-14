"""Infrastructure: the rules of the exercises, read from format-rules.json."""

from __future__ import annotations

import re

from .domain import ExerciseRules


def load_rules(section: dict) -> ExerciseRules:
    return ExerciseRules(
        section=section['section'],
        title=re.compile(section['title']),
        count=section['count'],
        marker=re.compile(section['marker']),
        lowest=section['lowest'],
        highest=section['highest'],
        mixed_from=section['mixed_from'],
        recall_marker=section['recall_marker'],
        course_link=re.compile(section['course_link']),
    )
