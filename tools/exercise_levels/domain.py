"""Domain of the difficulty levels of the exercises (asked by Timmy, 2026-12-14).

A course has a fixed number of exercises, each with its difficulty for the
school year of the course, from the lowest (easy for that year) to the
highest (very hard, mixing one or two notions of other courses). The
difficulty is written alone on the first line under the title of the
exercise; it never goes down from one exercise to the next, and every level
is used. A hard enough exercise recalls the notion it borrows and links to
the course that teaches it. This module only reads the lines it is given.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

BAD_COUNT = 'exercice-nombre'
BAD_DIFFICULTY = 'exercice-difficulte'
BAD_PROGRESSION = 'exercice-progression'
MISSING_RECALL = 'exercice-rappel'

_SECTION_PREFIX = '# '

Lines = list[tuple[int, str]]


@dataclass(frozen=True)
class ExerciseRules:
    """Section « exercise_levels » of format-rules.json."""

    section: str
    title: re.Pattern[str]
    count: int
    marker: re.Pattern[str]
    lowest: int
    highest: int
    mixed_from: int
    recall_marker: str
    course_link: re.Pattern[str]


@dataclass(frozen=True)
class Finding:
    code: str
    line: int
    message: str


@dataclass(frozen=True)
class Exercise:
    line: int
    title: str
    difficulty: int | None
    body: Lines


def _section(lines: Lines, title: str) -> Lines | None:
    heading = _SECTION_PREFIX + title
    start = next((i for i, (_n, text) in enumerate(lines) if text.strip() == heading), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if lines[i][1].startswith(_SECTION_PREFIX)), len(lines))
    return lines[start + 1:end]


def _exercises(section: Lines, rules: ExerciseRules) -> list[Exercise]:
    starts = [i for i, (_n, text) in enumerate(section) if rules.title.match(text)]
    exercises = []
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(section)
        body = section[start + 1:end]
        first = next((text.strip() for _n, text in body if text.strip()), '')
        level = rules.marker.match(first)
        exercises.append(Exercise(section[start][0], section[start][1].strip(), int(level.group(1)) if level else None, body))
    return exercises


def review(lines: Lines, rules: ExerciseRules) -> tuple[Finding, ...]:
    section = _section(lines, rules.section)
    if section is None:
        return ()
    exercises = _exercises(section, rules)
    first_line = section[0][0] if section else 1
    findings: list[Finding] = []
    if len(exercises) != rules.count:
        findings.append(Finding(BAD_COUNT, first_line, f'il faut {rules.count} exercices, de difficulté {rules.lowest} à {rules.highest}, trouvé {len(exercises)}'))
    levels: list[int] = []
    for exercise in exercises:
        if exercise.difficulty is None or not rules.lowest <= exercise.difficulty <= rules.highest:
            findings.append(Finding(BAD_DIFFICULTY, exercise.line, f'« {exercise.title} » : écrire sous le titre « **Difficulté : N/{rules.highest}** », N de {rules.lowest} à {rules.highest}'))
            continue
        if levels and exercise.difficulty < levels[-1]:
            findings.append(Finding(BAD_PROGRESSION, exercise.line, f'« {exercise.title} » : difficulté {exercise.difficulty} après {levels[-1]} ; ranger les exercices du plus facile au plus difficile'))
        levels.append(exercise.difficulty)
        if exercise.difficulty >= rules.mixed_from and not _recalls(exercise, rules):
            findings.append(Finding(MISSING_RECALL, exercise.line, f'« {exercise.title} » : un exercice de difficulté {exercise.difficulty} mêle une notion d\'un autre cours : paragraphe « {rules.recall_marker} » avec un lien vers ce cours'))
    missing = [level for level in range(rules.lowest, rules.highest + 1) if level not in levels]
    if levels and missing and len(exercises) == rules.count:
        findings.append(Finding(BAD_PROGRESSION, first_line, f'difficultés absentes : {", ".join(map(str, missing))} ; chaque niveau de {rules.lowest} à {rules.highest} est donné au moins une fois'))
    return tuple(findings)


def _recalls(exercise: Exercise, rules: ExerciseRules) -> bool:
    return any(text.strip().startswith(rules.recall_marker) and rules.course_link.search(text) for _n, text in exercise.body)
