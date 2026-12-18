"""Infrastructure: the rules of the rework, read from format-rules.json."""

from __future__ import annotations

import re

from .domain import RevisionRules, SourceRules, SubjectRules, SystemRules, TipsRules


def load_rules(section: dict, maths: dict) -> RevisionRules:
    demonstration, system, tips = section['demonstration'], section['system'], section['tips']
    return RevisionRules(
        folders=tuple(section['folders']),
        ordinary_folders=tuple(section['ordinary_folders']),
        subjects={
            name: SubjectRules(
                first_tags={grade: tuple(tags) for grade, tags in subject['first_tags'].items()},
                first_titles=tuple(re.compile(pattern) for pattern in subject['first_titles']),
                shown_titles=tuple(subject['shown_titles']),
            )
            for name, subject in section['subjects'].items()
        },
        last_titles=tuple(maths['sections'][2:]),
        optional_titles=tuple(o.get('title') or o['prefix'] for o in maths['optional_sections']['sections']),
        opening=demonstration['opening'],
        closing=demonstration['closing'],
        formulas=demonstration['formulas'],
        constants=frozenset(demonstration['constants']),
        tool=re.compile(demonstration['tool']),
        years_above=demonstration['years_above'],
        arrows=tuple(demonstration['arrows']),
        system=SystemRules(title=system['title'], section=system['section'], link=system['link']),
        recap=section['recap'],
        sources=SourceRules(**section['sources']),
        tips=TipsRules(**{key: tuple(value) if isinstance(value, list) else value for key, value in tips.items()}),
    )
