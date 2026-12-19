"""Domain of the welcome of a reader (asked by Timmy, 2026-12-19).

A course first says what its reader will know (the aims, each one tied to the
exercises that train it) and where to go (the path: discover, learn, revise).
It ends with a few questions, whose answers say which part to read again. The
rule applies to the enrolled courses only, so that the existing courses can be
reworked one by one. Whether a question is clear stays a matter of judgement:
only the form is checked. This module only reads the lines it is given.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

WRONG_AIMS = 'reprise-objectifs'
WRONG_PATH = 'reprise-parcours'
WRONG_QUESTIONS = 'reprise-questions'

_SECTION = '# '
_PART = '## '
_BULLET = '- '
_NUMBERED = re.compile(r'(\d+)\. ')

Lines = list[tuple[int, str]]


@dataclass(frozen=True)
class AimRules:
    marker: str
    lowest: int
    highest: int
    exercise: str  # word that ties an aim to its exercises


@dataclass(frozen=True)
class PathRules:
    marker: str
    readers: tuple[str, ...]  # opening of each bullet, in this order


@dataclass(frozen=True)
class QuestionRules:
    section: str
    title: str
    count: int
    solution: str
    reread: str  # words that name the part of the course to read again


@dataclass(frozen=True)
class WelcomeRules:
    """Section « course_welcome » of format-rules.json."""

    folders: tuple[str, ...]
    aims: AimRules
    path: PathRules
    questions: QuestionRules


@dataclass(frozen=True)
class Finding:
    code: str
    line: int
    message: str


def is_enrolled(name: str, rules: WelcomeRules) -> bool:
    """A course is enrolled when its path is a listed folder or file, or lies under one."""
    return any(name == folder or name.startswith(folder.rstrip('/') + '/') for folder in rules.folders)


def review(lines: Lines, rules: WelcomeRules) -> list[Finding]:
    """What the welcome of one course lacks."""
    top = _before_first_section(lines)
    return [*_review_aims(top, rules.aims), *_review_path(top, rules.path), *_review_questions(lines, rules.questions)]


def _before_first_section(lines: Lines) -> Lines:
    end = next((i for i, (_n, text) in enumerate(lines) if text.startswith(_SECTION)), len(lines))
    return lines[:end]


def _bullets_after(lines: Lines, marker: str) -> Lines | None:
    """The bullets of the list under the marker; None when the marker is absent."""
    start = next((i for i, (_n, text) in enumerate(lines) if text.strip() == marker), None)
    if start is None:
        return None
    bullets: Lines = []
    for number, text in lines[start + 1:]:
        if text.startswith(_BULLET):
            bullets.append((number, text[len(_BULLET):]))
        elif text.strip() and not text.startswith(' '):
            break
    return bullets


def _review_aims(top: Lines, rules: AimRules) -> list[Finding]:
    aims = _bullets_after(top, rules.marker)
    if aims is None:
        return [Finding(WRONG_AIMS, 1, f'avant la première section, il faut « {rules.marker} » puis {rules.lowest} à {rules.highest} objectifs')]
    if not rules.lowest <= len(aims) <= rules.highest:
        line = aims[0][0] if aims else 1
        return [Finding(WRONG_AIMS, line, f'il faut {rules.lowest} à {rules.highest} objectifs, trouvé : {len(aims)}')]
    return [
        Finding(WRONG_AIMS, number, f'l\'objectif doit citer l\'exercice qui l\'entraîne (« {aim[:40]} »)')
        for number, aim in aims if rules.exercise not in aim
    ]


def _review_path(top: Lines, rules: PathRules) -> list[Finding]:
    wanted = ' », « '.join(rules.readers)
    steps = _bullets_after(top, rules.marker)
    if steps is None:
        return [Finding(WRONG_PATH, 1, f'avant la première section, il faut « {rules.marker} » puis « {wanted} »')]
    if len(steps) == len(rules.readers) and all(step.startswith(reader) for (_n, step), reader in zip(steps, rules.readers)):
        return []
    return [Finding(WRONG_PATH, steps[0][0] if steps else 1, f'il faut les puces « {wanted} », dans cet ordre')]


def _review_questions(lines: Lines, rules: QuestionRules) -> list[Finding]:
    part = _part(lines, rules.section, rules.title)
    if not part:
        return [Finding(WRONG_QUESTIONS, 1, f'« {rules.section} » doit contenir « ## {rules.title} »')]
    title_line = part[0][0]
    split = next((i for i, (_n, text) in enumerate(part) if text.strip() == rules.solution), None)
    if split is None:
        return [Finding(WRONG_QUESTIONS, title_line, f'les questions doivent être suivies de « {rules.solution} »')]
    questions, answers = _numbered_items(part[:split]), _numbered_items(part[split:])
    findings = [
        Finding(WRONG_QUESTIONS, title_line, f'il faut {rules.count} {name}, numérotées de 1 à {rules.count}, trouvé : {[n for n, _l, _t in items]}')
        for name, items in (('questions', questions), ('réponses', answers))
        if [n for n, _l, _t in items] != list(range(1, rules.count + 1))
    ]
    return findings + [
        Finding(WRONG_QUESTIONS, line, f'la réponse {number} doit dire quoi relire (« {rules.reread} »)')
        for number, line, text in answers if rules.reread not in text
    ]


def _part(lines: Lines, section: str, title: str) -> Lines:
    """The lines of « ## title » inside « # section », its title included."""
    current, part = '', []
    for number, text in lines:
        if text.startswith((_SECTION, _PART)):
            if part:
                break
            if text.startswith(_SECTION):
                current = text[len(_SECTION):].strip()
            elif current == section and text[len(_PART):].strip() == title:
                part.append((number, text))
        elif part:
            part.append((number, text))
    return part


def _numbered_items(lines: Lines) -> list[tuple[int, int, str]]:
    """The numbered items (number, line, whole text with its sub-bullets)."""
    items: list[tuple[int, int, str]] = []
    for line, text in lines:
        if start := _NUMBERED.match(text):
            items.append((int(start.group(1)), line, text))
        elif items and text.startswith(' '):
            number, first, whole = items[-1]
            items[-1] = (number, first, f'{whole}\n{text}')
    return items
