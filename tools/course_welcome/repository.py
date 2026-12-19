"""Infrastructure: the welcome rules of the courses, read from format-rules.json."""

from __future__ import annotations

from .domain import AimRules, PathRules, QuestionRules, WelcomeRules


def load_rules(section: dict) -> WelcomeRules:
    return WelcomeRules(
        folders=tuple(section['folders']),
        aims=AimRules(**section['aims']),
        path=PathRules(marker=section['path']['marker'], readers=tuple(section['path']['readers'])),
        questions=QuestionRules(**section['questions']),
    )
