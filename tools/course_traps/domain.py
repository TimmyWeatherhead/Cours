"""Domain of the traps of a course (asked by Timmy, 2026-12-18, changed on 2026-12-19).

The section « Pièges classiques » names its traps in an imposed order: the
required ones first, then as many numbered ones as the course really needs.
Five are aimed at, but a course with three good traps is complete, and a
subject may need more than five. The courses of the maths model are all
reviewed; those of the other subjects only once reworked. This module only
reads the lines and the names it is given.
"""

from __future__ import annotations

from dataclasses import dataclass

WRONG_TRAPS = 'maths-pieges'
_SECTION_PREFIX = '# '

Lines = list[tuple[int, str]]


@dataclass(frozen=True)
class TrapRules:
    """Section « course_traps » of format-rules.json."""

    required_titles: tuple[str, ...]
    next_title: str  # with « {number} »
    folders: tuple[str, ...]


@dataclass(frozen=True)
class Finding:
    code: str
    message: str


def is_enrolled(name: str, rules: TrapRules) -> bool:
    """A course is enrolled when its path is a listed folder or file, or lies under one."""
    return any(name == folder or name.startswith(folder.rstrip('/') + '/') for folder in rules.folders)


def traps_section(lines: Lines, title: str) -> Lines:
    """The lines under « # title », up to the next section; none when the course has no such section."""
    start = next((i for i, (_n, text) in enumerate(lines) if text.strip() == _SECTION_PREFIX + title), None)
    if start is None:
        return []
    end = next((i for i in range(start + 1, len(lines)) if lines[i][1].startswith(_SECTION_PREFIX)), len(lines))
    return lines[start + 1:end]


def expected_titles(count: int, rules: TrapRules) -> tuple[str, ...]:
    """The names of that many traps: never fewer than the required ones."""
    required = rules.required_titles
    return required + tuple(rules.next_title.format(number=n) for n in range(len(required) + 1, count + 1))


def review(found: list[str], rules: TrapRules) -> list[Finding]:
    """The finding of one course, if it lacks a required trap or numbers them badly."""
    expected = expected_titles(len(found), rules)
    if tuple(found) == expected:
        return []
    titles = ' », « '.join(expected)
    return [Finding(WRONG_TRAPS, f'il faut au moins {len(rules.required_titles)} pièges, nommés dans l\'ordre « {titles} », trouvé : {found}')]
