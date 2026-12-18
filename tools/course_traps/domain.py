"""Domain of the traps of a course (asked by Timmy, 2026-12-18).

The section « Pièges classiques » names its traps in an imposed order. A
course already reworked has five of them; the other courses of the model
(maths, physics, strength of materials) keep the three of the first model,
so that the existing courses can be reworked thread by thread. The courses
of the other subjects are only reviewed once reworked. This module only
reads the lines and the names it is given.
"""

from __future__ import annotations

from dataclasses import dataclass

WRONG_TRAPS = 'maths-pieges'
_SECTION_PREFIX = '# '

Lines = list[tuple[int, str]]


@dataclass(frozen=True)
class TrapRules:
    """Titles of the first model (« maths.trap_titles ») and section « course_traps » of format-rules.json."""

    first_titles: tuple[str, ...]
    reworked_titles: tuple[str, ...]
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


def expected_titles(name: str, rules: TrapRules) -> tuple[str, ...]:
    return rules.reworked_titles if is_enrolled(name, rules) else rules.first_titles


def review(name: str, found: list[str], rules: TrapRules) -> list[Finding]:
    """The finding of one course, if its traps are not the expected ones, in their order."""
    expected = expected_titles(name, rules)
    if tuple(found) == expected:
        return []
    titles = ' », « '.join(expected)
    return [Finding(WRONG_TRAPS, f'il faut {len(expected)} pièges « {titles} », trouvé : {found}')]
