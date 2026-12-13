"""Domain of the text adapted to the reading level (asked by Timmy, 2026-12-06).

A passage of a course may be written several times, once per school year.
The site shows the reader the variant written for their year or the latest
one before it; a reader younger than every variant gets the easiest one.
A passage keeps its invariants: each variant names a year of the scale, the
years go up from one variant to the next, there are at least two variants,
and the last one is written for the course's own year.

Since 2026-12-13 (Timmy): each passage is a named zone, announced by a hidden
marker « <!-- zone-niveau <name> : <first year> → <last year> --> » that the
writing prompt refers to; the variants go from two years before the course's
year (N-2) up to the course's year (N), never above.
"""

from __future__ import annotations

from dataclasses import dataclass

UNKNOWN_GRADE = 'niveau-classe'
NOT_IN_ORDER = 'niveau-ordre'
ALONE = 'niveau-seul'
NOT_FOR_COURSE = 'niveau-cours'
UNCLOSED = 'niveau-bloc'
OUT_OF_RANGE = 'niveau-plage'
ZONE_MARKER = 'niveau-repere'
DUPLICATE_ZONE = 'niveau-repere-double'
ZONE_RANGE = 'niveau-repere-plage'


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
class ZoneMarker:
    """How the hidden marker of a zone is written (section level_text of tools/format-rules.json)."""

    opening: str
    closing: str
    separator: str


@dataclass(frozen=True)
class Zone:
    """The name of a zone and the years its marker announces."""

    name: str
    first: str
    last: str
    line: int


@dataclass(frozen=True)
class Passage:
    """The variants of one passage, in reading order, with the zone that names it (None: no marker)."""

    variants: tuple[Variant, ...]
    zone: Zone | None = None

    @property
    def line(self) -> int:
        return self.variants[0].line


@dataclass(frozen=True)
class LevelFinding:
    code: str
    line: int
    message: str


def review(found: list[Passage], scale: GradeScale, course_grade: str | None, lowest_offset: int) -> list[LevelFinding]:
    """The problems of the passages of one course; variants go from « lowest_offset » years before the course's year up to it."""
    findings: list[LevelFinding] = []
    course_rank = scale.rank(course_grade) if course_grade else None
    names: set[str] = set()
    for passage in found:
        findings += review_zone(passage, names)
        findings += review_passage(passage, scale, course_rank, lowest_offset)
    return findings


def review_zone(passage: Passage, names: set[str]) -> list[LevelFinding]:
    zone = passage.zone
    if zone is None:
        return [LevelFinding(ZONE_MARKER, passage.line, 'zone sans repère : écrire juste avant « <!-- zone-niveau <nom> : <classe> → <classe> --> »')]
    if not zone.name:
        return []  # badly written marker, already reported where it was read
    findings: list[LevelFinding] = []
    if zone.name in names:
        findings.append(LevelFinding(DUPLICATE_ZONE, zone.line, f'zone « {zone.name} » déjà nommée plus haut : donner un nom unique dans le cours'))
    names.add(zone.name)
    grades = [variant.grade for variant in passage.variants]
    if grade_key(zone.first) != grade_key(grades[0]) or grade_key(zone.last) != grade_key(grades[-1]):
        findings.append(LevelFinding(ZONE_RANGE, zone.line, f'le repère annonce {zone.first} → {zone.last}, les variantes vont de {grades[0]} à {grades[-1]}'))
    return findings


def review_passage(passage: Passage, scale: GradeScale, course_rank: int | None, lowest_offset: int) -> list[LevelFinding]:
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
    if course_rank is None or not ranks:
        return findings
    lowest = max(course_rank - lowest_offset, 0)
    outside = [v for v in passage.variants if (r := scale.rank(v.grade)) is not None and not lowest <= r <= course_rank]
    for variant in outside:
        findings.append(LevelFinding(OUT_OF_RANGE, variant.line, f'« {variant.grade} » hors de la plage du cours : de {scale.names[lowest]} à {scale.names[course_rank]} (N-{lowest_offset} à N)'))
    if course_rank not in ranks:
        findings.append(LevelFinding(NOT_FOR_COURSE, passage.line, f'aucune variante pour la classe du cours ({scale.names[course_rank]}) : l\'écrire, en dernier'))
    return findings
