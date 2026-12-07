"""Domain of the text adapted to the reading level (asked by Timmy, 2026-12-06).

A passage of a course may be written several times, once per school year.
The site shows the reader the variant written for their year or the latest
one before it; a reader younger than every variant gets the easiest one.
A passage keeps its invariants: each variant names a year of the scale, the
years go up from one variant to the next, there are at least two variants,
and a reader of the course's own year has a variant written for them.
"""

from __future__ import annotations

from dataclasses import dataclass

UNKNOWN_GRADE = 'niveau-classe'
NOT_IN_ORDER = 'niveau-ordre'
ALONE = 'niveau-seul'
NOT_FOR_COURSE = 'niveau-cours'
UNCLOSED = 'niveau-bloc'


def grade_key(name: str) -> str:
    """A year written in any spelling (« bac+1 » and « BAC+1 » are the same year)."""
    return name.strip().casefold()


@dataclass(frozen=True)
class GradeScale:
    """The school years, youngest first (field « classes » of the root index.md)."""

    names: tuple[str, ...]

    def rank(self, name: str) -> int | None:
        """Position of the year in the scale, None when it is not in it."""
        keys = [grade_key(known) for known in self.names]
        key = grade_key(name)
        return keys.index(key) if key in keys else None


@dataclass(frozen=True)
class Variant:
    """One writing of a passage, for readers from that year on."""

    grade: str
    line: int


@dataclass(frozen=True)
class Passage:
    """The variants of one passage, in reading order."""

    variants: tuple[Variant, ...]

    @property
    def line(self) -> int:
        return self.variants[0].line


@dataclass(frozen=True)
class LevelFinding:
    code: str
    line: int
    message: str


def review(found: list[Passage], scale: GradeScale, course_grade: str | None) -> list[LevelFinding]:
    """The problems of the passages of one course."""
    findings: list[LevelFinding] = []
    course_rank = scale.rank(course_grade) if course_grade else None
    for passage in found:
        findings += review_passage(passage, scale, course_rank)
    return findings


def review_passage(passage: Passage, scale: GradeScale, course_rank: int | None) -> list[LevelFinding]:
    if len(passage.variants) < 2:
        return [LevelFinding(ALONE, passage.line, 'passage écrit pour une seule classe : l\'écrire comme le reste du cours, ou ajouter une autre classe')]
    findings: list[LevelFinding] = []
    ranks: list[int] = []
    for variant in passage.variants:
        rank = scale.rank(variant.grade)
        if rank is None:
            findings.append(LevelFinding(UNKNOWN_GRADE, variant.line, f'classe « {variant.grade} » absente de l\'échelle des classes (index.md)'))
            continue
        if ranks and rank <= ranks[-1]:
            findings.append(LevelFinding(NOT_IN_ORDER, variant.line, f'« {variant.grade} » : ranger les variantes de la plus jeune classe à la plus avancée, une fois chacune'))
        ranks.append(rank)
    if course_rank is not None and ranks and min(ranks) > course_rank:
        findings.append(LevelFinding(NOT_FOR_COURSE, passage.line, 'aucune variante pour la classe du cours ou une classe avant : écrire celle du lecteur du cours'))
    return findings
