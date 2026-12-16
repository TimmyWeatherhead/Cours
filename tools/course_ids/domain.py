"""Domain of the catalogue ids of the courses (asked by Timmy, 2026-12-16).

Every course carries, in its header, an id in the shared format
« Timmy-…-001 », and no two documents of the repository share one. The
pages of a path (parcours) and the tips are not courses: they may go
without an id, but one they declare follows the same rules. This module
only reads the list it is given.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

MISSING = 'id-absent'
BAD_FORMAT = 'id-format'
DUPLICATE = 'id-doublon'


@dataclass(frozen=True)
class CourseIdRules:
    """Section « course_ids » of format-rules.json."""

    field: str
    pattern: re.Pattern[str]
    example: str
    exempt_folder_names: frozenset[str]


@dataclass(frozen=True)
class CourseEntry:
    """A document of the repository and the id its header declares (None if none)."""

    file: str
    course_id: str | None


@dataclass(frozen=True)
class Finding:
    code: str
    file: str
    message: str


def is_exempt(file: str, rules: CourseIdRules) -> bool:
    """A path or tips page: one of its folders is exempt."""
    return any(part in rules.exempt_folder_names for part in file.split('/')[:-1])


def review(entries: list[CourseEntry], rules: CourseIdRules) -> list[Finding]:
    """Missing, malformed and duplicate ids, in the order of the entries."""
    findings: list[Finding] = []
    first_owner: dict[str, str] = {}
    for entry in entries:
        course_id = (entry.course_id or '').strip()
        if not course_id:
            if not is_exempt(entry.file, rules):
                findings.append(Finding(MISSING, entry.file, f'champ « {rules.field} » absent ou vide : chaque cours a son identifiant ({rules.example})'))
            continue
        if not rules.pattern.fullmatch(course_id):
            findings.append(Finding(BAD_FORMAT, entry.file, f'identifiant « {course_id} » hors du format attendu ({rules.example})'))
        owner = first_owner.setdefault(course_id, entry.file)
        if owner != entry.file:
            findings.append(Finding(DUPLICATE, entry.file, f'identifiant « {course_id} » déjà pris par {owner}'))
    return findings
