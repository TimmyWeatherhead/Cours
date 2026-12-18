"""Domain of the rework of the published courses (asked by Timmy, 2026-12-18).

The rules of the course prompts that no other check reads: the first tag and
the sections of the subjects outside the maths model, the demonstrations
(symbols first, tools two years above at most, no arrow), the optional part on
the International System of Units. Whether that part is useful, or whether a
tool is announced at all, stays a matter of judgement: only what is written is
checked. This module only compares the lines it is given: it reads no file.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass

WRONG_TAG = 'reprise-etiquette'
WRONG_SECTIONS = 'reprise-sections'
NUMBERS_TOO_EARLY = 'reprise-demo-chiffres'
TOOL_TOO_HIGH = 'reprise-demo-niveau'
ARROW = 'reprise-fleche'
WRONG_SI_PART = 'reprise-si'
RECAP_CALCULATION = 'reprise-antiseche'
SOURCE_LIST = 'reprise-sources'

_SECTION = '# '
_PART = '## '
_DISPLAY = '$$'
_INLINE_FORMULA = re.compile(r'\$([^$]+)\$')
_EQUALITY = re.compile(r'=|\\approx')
_INEQUALITY = re.compile(r'\\leq?\b|\\geq?\b|<|>')
_GAP = re.compile(r'\\q?quad')
_UNITS = re.compile(r'\\(?:text|mathrm|operatorname)\{[^{}]*\}')
_INDICES = re.compile(r'[_^](?:\{[^{}]*\}|\\?\w)')
_THOUSANDS = re.compile(r'(?<=\d)\\[,;](?=\d{3})')
_DECIMAL = re.compile(r'\d\{,\}\d')
_INTEGER = re.compile(r'\d+')
_OPERATION = re.compile(r'\d\s*(?:\\times|\\cdot|\\div|[-+/*])\s*\d|\\[dt]?frac\{[\d.,{}]+\}\{[\d.,{}]+\}')
_PRODUCT = re.compile(r'\d\s*(?:\\times|\\cdot|\\div)\s*\d')
_COMMAND = re.compile(r'\\([a-zA-Z]+)')
_LETTER = re.compile(r'[a-zA-Z]')
_WEB_LINK = re.compile(r'\]\((https?://[^)\s]+)\)')
_BULLET = '- '
_GREEK = frozenset('alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta kappa lambda mu nu xi rho sigma tau phi varphi chi psi omega Delta Gamma Theta Lambda Sigma Phi Psi Omega ell'.split())

Lines = tuple[tuple[int, str], ...]


@dataclass(frozen=True)
class SubjectRules:
    """What a subject outside the maths model writes its own way."""

    first_tags: dict[str, tuple[str, ...]]  # per year, the rest under « * »
    first_titles: tuple[re.Pattern[str], ...]  # sections 1 and 2
    shown_titles: tuple[str, ...]  # how a message names them


@dataclass(frozen=True)
class SystemRules:
    """The optional part « Le regard du Système international »."""

    title: str
    section: str
    link: str


@dataclass(frozen=True)
class SourceRules:
    """The list that gathers, at the end of the course, the sources cited under its proofs."""

    section: str
    title: str
    links_title: str  # the part that follows the list: videos and other links
    marker: str  # opens the line that cites a source under a proof


@dataclass(frozen=True)
class TipsRules:
    folder: str
    index: str
    title: str
    tags: tuple[str, ...]
    last_sections: tuple[str, ...]
    reflex: str
    control: str
    link: str
    bullets: tuple[int, int]
    height: tuple[int, int]
    forbidden: tuple[str, ...]


@dataclass(frozen=True)
class RevisionRules:
    """Section « course_revision » of format-rules.json, with the sections of the maths model."""

    folders: tuple[str, ...]
    ordinary_folders: tuple[str, ...]  # pages that are no course (tracks of study)
    subjects: dict[str, SubjectRules]
    last_titles: tuple[str, ...]
    optional_titles: tuple[str, ...]
    opening: str
    closing: str
    formulas: str
    constants: frozenset[int]
    tool: re.Pattern[str]
    years_above: int
    arrows: tuple[str, ...]
    system: SystemRules
    recap: str  # title of the section that sums the course up in a table
    sources: SourceRules
    tips: TipsRules


@dataclass(frozen=True)
class CoursePage:
    """A course as its rules read it: its header and its lines outside the code."""

    name: str
    title: str
    grade: str
    tags: tuple[str, ...]
    lines: Lines
    diagrams: int
    height: int

    @property
    def subject(self) -> str:
        return self.name.split('/')[0]


@dataclass(frozen=True)
class Finding:
    code: str
    line: int
    message: str


@dataclass(frozen=True)
class Demonstration:
    line: int
    section: str
    lines: Lines


def demonstrations(page: CoursePage, rules: RevisionRules) -> Iterator[Demonstration]:
    section, opened, inside = '', None, []
    for number, text in page.lines:
        stripped = text.strip()
        if opened is None and text.startswith(_SECTION):
            section = stripped[len(_SECTION):]
        elif stripped.startswith(rules.opening):
            opened, inside = number, []
        elif opened is not None and stripped == rules.closing:
            yield Demonstration(opened, section, tuple(inside))
            opened = None
        elif opened is not None:
            inside.append((number, stripped))


def review_first_tag(page: CoursePage, rules: RevisionRules) -> list[Finding]:
    """The first tag says the year or the track, the sector in project management."""
    subject = rules.subjects.get(page.subject)
    if subject is None:
        return []
    allowed = subject.first_tags.get(page.grade, subject.first_tags['*'])
    first = page.tags[0] if page.tags else ''
    if first in allowed:
        return []
    return [Finding(WRONG_TAG, 1, f'première étiquette « {first} » : écrire « {" », « ".join(allowed)} »')]


def review_sections(page: CoursePage, rules: RevisionRules) -> list[Finding]:
    """The nine sections in their order, the first two with the titles of the subject."""
    subject = rules.subjects.get(page.subject)
    if subject is None:
        return []
    expected = (*subject.first_titles, *(re.compile(re.escape(title)) for title in rules.last_titles))
    titles = [(number, text.strip()[len(_SECTION):]) for number, text in page.lines if text.startswith(_SECTION)]
    kept = [(number, title) for number, title in titles if not title.startswith(rules.optional_titles)]
    if len(kept) == len(expected) and all(rule.fullmatch(title) for rule, (_n, title) in zip(expected, kept)):
        return []
    names = (*subject.shown_titles, *rules.last_titles)
    missing = [f'« {shown} »' for rule, shown in zip(expected, names) if not any(rule.fullmatch(title) for _n, title in kept)]
    unknown = [title for _n, title in kept if not any(rule.fullmatch(title) for rule in expected)]
    detail = [f'manquantes : {", ".join(missing)}'] if missing else []
    detail += [f'inconnues : {", ".join(unknown)}'] if unknown else []
    return [Finding(WRONG_SECTIONS, kept[0][0] if kept else 1, 'sections « # » ' + (' ; '.join(detail) or 'dans le désordre ou répétées'))]


def _segments(formula: str) -> Iterator[list[str]]:
    """Each equality of the formula, cut at its « = » and « ≈ » signs, without units, indices or exponents."""
    bare = _THOUSANDS.sub('', _INDICES.sub('', _UNITS.sub('', formula)))
    for part in _GAP.split(bare):
        yield _EQUALITY.split(part)


def _letters(segment: str) -> set[str]:
    greek = {name for name in _COMMAND.findall(segment) if name in _GREEK}
    return greek | set(_LETTER.findall(_COMMAND.sub(' ', segment)))


def _has_value(segment: str, constants: frozenset[int]) -> bool:
    """A decimal number, a product of numbers, or an integer that is no usual coefficient."""
    if _DECIMAL.search(segment) or _PRODUCT.search(segment):
        return True
    return any(int(value) >= 10 and int(value) not in constants for value in _INTEGER.findall(segment))


def is_numeric(formula: str, constants: frozenset[int]) -> bool:
    """A side of an equality holds only values: « = 12,5 × 9,81 ». A given function, « v(t) = 150t », is no application."""
    return any(
        len(equality) > 1 and any(not _letters(side) and _has_value(side, constants) for side in equality)
        for equality in _segments(formula)
    )


def is_literal(formula: str, constants: frozenset[int]) -> bool:
    """Two sides that follow each other hold symbols and no value: « P = m g », even before « = 12,5 × 9,81 »."""
    for equality in _segments(formula):
        sides = [_letters(side) if not _has_value(side, constants) else set() for side in equality]
        if any(left and right for left, right in zip(sides, sides[1:])):
            return True
        if len(equality) == 1 and _INEQUALITY.search(equality[0]) and len(sides[0]) >= 2:
            return True
    return False


def _displays(lines: Lines) -> Iterator[tuple[int, str]]:
    """The display formulas, on one line or several."""
    opened, parts = None, []
    for number, text in lines:
        if opened is not None:
            parts.append(text.replace(_DISPLAY, ''))
            if text.endswith(_DISPLAY):
                yield opened, ' '.join(parts)
                opened = None
        elif text.startswith(_DISPLAY):
            if text.endswith(_DISPLAY) and len(text) > 2 * len(_DISPLAY):
                yield number, text.strip('$')
            else:
                opened, parts = number, [text.replace(_DISPLAY, '')]


def _has_literal_before(demonstration: Demonstration, line: int, constants: frozenset[int]) -> bool:
    before = tuple((n, text) for n, text in demonstration.lines if n < line)
    sentences = (m for _n, text in before if _DISPLAY not in text for m in _INLINE_FORMULA.findall(text))
    return any(is_literal(formula, constants) for formula in (*sentences, *(f for _n, f in _displays(before))))


def review_symbols_first(demonstration: Demonstration, rules: RevisionRules) -> list[Finding]:
    """Symbols from start to end, the numbers last; no number at all under a formula of the course."""
    displays = list(_displays(demonstration.lines))
    first = next(((n, f) for n, f in displays if is_numeric(f, rules.constants)), None)
    if first is None:
        return []
    line, formula = first
    if demonstration.section == rules.formulas:
        return [Finding(NUMBERS_TOO_EARLY, line, 'la démonstration d\'une formule du cours reste en symboles : mettre les valeurs dans l\'exemple ou l\'exercice')]
    if not is_literal(formula, rules.constants) and not _has_literal_before(demonstration, line, rules.constants):
        return [Finding(NUMBERS_TOO_EARLY, line, 'des chiffres avant toute formule littérale : établir d\'abord la formule avec les symboles, puis remplacer une seule fois')]
    late = next((n for n, f in displays if n > line and is_literal(f, rules.constants)), None)
    if late is None:
        return []
    return [Finding(NUMBERS_TOO_EARLY, late, f'formule littérale après les chiffres de la ligne {line} : finir le raisonnement en symboles, puis remplacer')]


def review_tools(demonstration: Demonstration, page: CoursePage, grades: tuple[str, ...], rules: RevisionRules) -> list[Finding]:
    """A tool announced with its year is at most two years above the course."""
    if page.grade not in grades:
        return []
    highest = grades.index(page.grade) + rules.years_above
    findings = []
    for number, text in demonstration.lines:
        match = rules.tool.match(text)
        if match is None:
            continue
        grade = match['grade'].strip()
        if grade not in grades:
            findings.append(Finding(TOOL_TOO_HIGH, number, f'outil de la classe « {grade} », inconnue : {", ".join(grades)}'))
        elif grades.index(grade) > highest:
            findings.append(Finding(TOOL_TOO_HIGH, number, f'outil de {grade} dans un cours de {page.grade} : au plus {rules.years_above} classes au-dessus ; sinon, annoncer la formule comme admise'))
    return findings


def review_arrows(demonstration: Demonstration, rules: RevisionRules) -> list[Finding]:
    """The reasoning is written with words: no implication arrow, in a display or in a sentence."""
    return [
        Finding(ARROW, number, 'flèche dans une démonstration : écrire « donc » ou « équivaut à »')
        for number, text in demonstration.lines if any(re.search(re.escape(arrow) + r'(?![a-zA-Z])', text) for arrow in rules.arrows)
    ]


def review_system_part(page: CoursePage, rules: RevisionRules) -> list[Finding]:
    """The optional part on the SI closes « Les formules », with its table and the link to the BIPM."""
    title = _PART + rules.system.title
    start = next((i for i, (_n, text) in enumerate(page.lines) if text.strip() == title), None)
    if start is None:
        return []
    sections = [text.strip() for _n, text in page.lines[:start] if text.startswith(_SECTION)]
    end = next((i for i in range(start + 1, len(page.lines)) if page.lines[i][1].startswith((_SECTION, _PART))), len(page.lines))
    body = [text.strip() for _n, text in page.lines[start + 1:end]]
    missing = []
    if not sections or sections[-1] != _SECTION + rules.system.section or (end < len(page.lines) and page.lines[end][1].startswith(_PART)):
        missing.append(f'à la fin de « {rules.system.section} »')
    if not any(text.startswith('|') for text in body):
        missing.append('avec un tableau d\'homogénéité')
    if not any(rules.system.link in text for text in body):
        missing.append(f'avec un lien vers {rules.system.link}')
    return [Finding(WRONG_SI_PART, page.lines[start][0], f'« {rules.system.title} » va ' + ', '.join(missing))] if missing else []


def is_worked_out(formula: str) -> bool:
    """An operation on numbers given with its result: « 3 × 3 + 2 = 11 ». A conversion, « 1 L ≈ 10⁻³ m³ », is none."""
    for equality in _segments(formula):
        values = [bool(re.search(r'\d', side)) and not _letters(side) for side in equality]
        for (left, right), (first, second) in zip(zip(equality, equality[1:]), zip(values, values[1:])):
            if first and second and (_OPERATION.search(left) or _OPERATION.search(right)):
                return True
    return False


def review_recap(page: CoursePage, rules: RevisionRules) -> list[Finding]:
    """A row of the recap table gives a tool for the next problem, not the calculation of an exercise already solved."""
    findings, inside = [], False
    for number, text in page.lines:
        if text.startswith(_SECTION):
            inside = text.strip() == _SECTION + rules.recap
        elif inside and text.startswith('|'):
            done = next((formula for formula in _INLINE_FORMULA.findall(text) if is_worked_out(formula)), None)
            if done is not None:
                findings.append(Finding(RECAP_CALCULATION, number, f'calcul tout fait « ${done}$ » dans l\'antisèche : écrire la méthode ou la formule en symboles, qui servira à un autre problème'))
    return findings

def cited_sources(page: CoursePage, rules: RevisionRules) -> list[str]:
    """The addresses of the sources cited under the proofs, each once, in reading order."""
    lines = (text for _n, text in page.lines if text.strip().startswith(rules.sources.marker))
    return list(dict.fromkeys(address for text in lines for address in _WEB_LINK.findall(text)))


def review_source_list(page: CoursePage, rules: RevisionRules) -> list[Finding]:
    """The last section opens with one entry per source cited in the course; the videos and the other links follow, in their own part."""
    cited = cited_sources(page, rules)
    if not cited:
        return []
    expected = rules.sources
    start = next((i for i, (_n, text) in enumerate(page.lines) if text.strip() == _SECTION + expected.section), None)
    if start is None:
        return [Finding(SOURCE_LIST, 1, f'« {expected.title} » : section « {expected.section} » absente')]
    parts: list[tuple[int, str, list[str]]] = []
    for number, text in page.lines[start + 1:]:
        if text.startswith(_SECTION):
            break
        if text.startswith(_PART):
            parts.append((number, text.strip()[len(_PART):], []))
        elif parts and text.startswith(_BULLET):
            parts[-1][2].extend(_WEB_LINK.findall(text))
    if [title for _n, title, _a in parts] != [expected.title, expected.links_title]:
        return [Finding(SOURCE_LIST, page.lines[start][0], f'« {expected.section} » a deux parties : « ## {expected.title} », puis « ## {expected.links_title} »')]
    line, _title, listed = parts[0]
    missing = [f'source citée sous une preuve mais absente de « {expected.title} » : {address}' for address in cited if address not in listed]
    repeated = [f'source répétée dans « {expected.title} » : {address}' for address in dict.fromkeys(listed) if listed.count(address) > 1]
    return [Finding(SOURCE_LIST, line, message) for message in (*missing, *repeated)]
