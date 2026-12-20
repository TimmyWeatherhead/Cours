"""Domain of the careers of a course (asked by Timmy, 2026-12-20).

A course joins the roadmap of a career in three ways: its header declares
the career (« metiers: [Maintenance, Qualité] »), metiers.md names the
course, or a course already in a roadmap comes from it (« Vient de »). A
course in none of these never shows on the « Métiers » page of the site.
This module only reads the list it is given.
"""

from __future__ import annotations

from dataclasses import dataclass

from document_kinds import is_course

ABSENT = 'metier-absent'
UNKNOWN = 'metier-inconnu'


@dataclass(frozen=True)
class MembershipRules:
    """Section « careers » of format-rules.json: the header field, and the subjects of official courses."""

    field: str
    exempt_subjects: frozenset[str]


@dataclass(frozen=True)
class CourseCareers:
    """A page of the repository, the careers its header declares and the pages it comes from."""

    file: str
    declared: tuple[str, ...] = ()
    prerequisites: tuple[str, ...] = ()


@dataclass(frozen=True)
class Finding:
    code: str
    file: str
    message: str
    blocking: bool


def in_a_roadmap(pages: list[CourseCareers], named: set[str]) -> set[str]:
    """The pages declared or named for a career, and everything to read before them."""
    prerequisites = {page.file: page.prerequisites for page in pages}
    waiting = [*named, *(page.file for page in pages if page.declared)]
    reached: set[str] = set()
    while waiting:
        file = waiting.pop()
        if file not in reached:
            reached.add(file)
            waiting += prerequisites.get(file, ())
    return reached


def review(pages: list[CourseCareers], named: set[str], careers: set[str], rules: MembershipRules,
           key=str.casefold) -> list[Finding]:
    """Careers that metiers.md does not have (error), then courses useful to no career (warning)."""
    known = {key(career) for career in careers}
    findings = [
        Finding(UNKNOWN, page.file, f'« {career} » du champ « {rules.field} » n\'est ni un secteur, ni une fonction, ni un poste de metiers.md', True)
        for page in pages for career in page.declared if key(career) not in known
    ]
    reached = in_a_roadmap(pages, named)
    return findings + [
        Finding(ABSENT, page.file, f'ce cours n\'apparaît dans aucun métier du site : ajouter « {rules.field}: [Nom, Nom] » à son en-tête, avec des noms de metiers.md', False)
        for page in pages
        if page.file not in reached and is_course(page.file) and page.file.split('/')[0] not in rules.exempt_subjects
    ]
