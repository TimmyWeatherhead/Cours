"""Domain of the upcoming courses: announced, not written yet.

A Markdown file announces a course that is not written yet with a
« - à venir : Nom » line, under the « ## » title of what needs it (a profile
of metiers.md today). The same course may be announced by several files and
spelled with small differences (accents, capitals, spaces): it is one course.
The classification (subject, grade, courses that may already cover it) is
kept apart, by the admin; gathered with the mentions, it gives the list, and
the findings say which course is not classified, which classification is no
longer used and which « already written » course does not exist.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

UNCLASSIFIED = 'a-venir-non-classe'
UNUSED = 'a-venir-classement-inutile'
MISSING_WRITTEN = 'a-venir-ecrit-introuvable'

_SECTION_TITLE = re.compile(r'^##[ \t]+(.+?)[ \t]*$')
_KEY_LINE = re.compile(r'^[-*][ \t]+([^:`]+?)[ \t]*:[ \t]*(.+?)[ \t]*$')


@dataclass(frozen=True)
class UpcomingRules:
    """The marker of the lines, the generated file and its French labels (format-rules.json, « upcoming_courses »)."""

    key: str
    output: str
    classifications: str
    labels: dict[str, str]


@dataclass(frozen=True)
class Mention:
    """One « à venir » line: the course announced, where, and the section that needs it."""

    name: str
    file: str
    line: int
    cited_by: str


@dataclass(frozen=True)
class Classification:
    """What the admin knows of an upcoming course: its subject, its grade, the courses that may already cover it."""

    name: str
    subject: str
    grade: str
    written: tuple[str, ...]


@dataclass(frozen=True)
class UpcomingCourse:
    name: str
    subject: str
    grade: str
    written: tuple[str, ...]
    mentions: tuple[Mention, ...]


@dataclass(frozen=True)
class Finding:
    code: str
    message: str


def plain(text: str) -> str:
    """The comparison form of a name: no accent, no capital, single spaces."""
    decomposed = unicodedata.normalize('NFD', text.lower())
    return ' '.join(''.join(char for char in decomposed if not unicodedata.combining(char)).split())


def read_mentions(text: str, file: str, rules: UpcomingRules) -> tuple[Mention, ...]:
    marker = plain(rules.key)
    section = ''
    mentions: list[Mention] = []
    for number, line in enumerate(text.splitlines(), start=1):
        title = _SECTION_TITLE.match(line)
        if title:
            section = title.group(1)
            continue
        entry = _KEY_LINE.match(line)
        if entry and plain(entry.group(1)) == marker:
            mentions.append(Mention(entry.group(2), file, number, section))
    return tuple(mentions)


def gather(
    mentions: tuple[Mention, ...],
    classifications: tuple[Classification, ...],
    files: set[str],
) -> tuple[tuple[UpcomingCourse, ...], tuple[Finding, ...]]:
    known = {plain(item.name): item for item in classifications}
    grouped: dict[str, list[Mention]] = {}
    for mention in sorted(mentions, key=lambda item: (item.file, item.line)):
        grouped.setdefault(plain(mention.name), []).append(mention)

    findings: list[Finding] = []
    courses: list[UpcomingCourse] = []
    for key, cited in grouped.items():
        item = known.get(key)
        if item is None:
            findings.append(Finding(UNCLASSIFIED, f'« {cited[0].name} » ({cited[0].file}, ligne {cited[0].line}) : ni matière ni classe dans le fichier de classement'))
            courses.append(UpcomingCourse(cited[0].name, '', '', (), tuple(cited)))
            continue
        for path in item.written:
            if path not in files:
                findings.append(Finding(MISSING_WRITTEN, f'« {item.name} » : le cours déjà écrit {path} n\'existe pas'))
        courses.append(UpcomingCourse(item.name, item.subject, item.grade, item.written, tuple(cited)))
    for key, item in known.items():
        if key not in grouped:
            findings.append(Finding(UNUSED, f'« {item.name} » : classé, mais plus aucun fichier ne l\'annonce « à venir »'))
    return tuple(sorted(courses, key=_course_order)), tuple(findings)


def _course_order(course: UpcomingCourse) -> tuple[bool, str, str]:
    return (course.subject == '', plain(course.subject), plain(course.name))


def render(courses: tuple[UpcomingCourse, ...], rules: UpcomingRules) -> str:
    """The Markdown list: upcoming courses by subject, then those a course of the repository may already cover."""
    labels = rules.labels
    lines = [f'# {labels["title"]}', '', labels['intro'], '']
    if not courses:
        return '\n'.join([*lines, labels['none'], ''])
    mentions = sum(len(course.mentions) for course in courses)
    lines += [labels['count'].format(courses=len(courses), mentions=mentions), '']

    to_write = [course for course in courses if not course.written]
    for subject in dict.fromkeys(course.subject for course in to_write):
        lines += [f'## {subject or labels["unclassified"]}', '',
                  f'| {labels["course"]} | {labels["grade"]} | {labels["cited_by"]} |', '|---|---|---|']
        lines += [f'| {course.name} | {course.grade or "—"} | {_citations(course, labels)} |'
                  for course in to_write if course.subject == subject]
        lines.append('')

    written = [course for course in courses if course.written]
    if written:
        lines += [f'## {labels["written_title"]}', '', labels['written_intro'], '',
                  f'| {labels["course"]} | {labels["grade"]} | {labels["written"]} | {labels["cited_by"]} |', '|---|---|---|---|']
        for course in written:
            existing = ' ; '.join(f'[{path}](../{path})' for path in course.written)
            lines.append(f'| {course.name} | {course.grade or "—"} | {existing} | {_citations(course, labels)} |')
        lines.append('')
    return '\n'.join(lines)


def _citations(course: UpcomingCourse, labels: dict[str, str]) -> str:
    return ' ; '.join(
        f'`{mention.file}` {labels["line"]} {mention.line}' + (f' ({mention.cited_by})' if mention.cited_by else '')
        for mention in course.mentions
    )
