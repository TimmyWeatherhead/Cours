#!/usr/bin/env python3
"""Check the layout of the Markdown courses against Timmy's writing rules.

Usage:
    python3 tools/check_format.py [courses folder] [--json report.json]

The rules come from the writing prompt and the chapter template
(mathematiques/parcours/prompt-redaction-cours.md and modele-chapitre.md)
and from the requests made while the courses were reviewed. Every value
tied to the content (sections, classes, palette, markers...) lives in
tools/format-rules.json; this file only holds the logic.

Two families of rules:
- common rules: every course (any .md except index.md and README.md);
- chapter rules: the courses in mathematiques/fil-* and physique/fil-* (same model);
  in physique, each solution also has a hideable step-by-step demonstration
  (« ::: demonstration ») and a Python check (```python run).

Each problem has a code ("maths-sections", "svg-titre"...), a file, a line
and a message. Messages are in French: they are the tool's interface.
The script exits with 1 when it finds at least one error, 0 otherwise.
Warnings are printed without failing.

Only the Python standard library is used.
"""

from __future__ import annotations

import hashlib
import textwrap
import json
import os
import posixpath
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass, field
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import unquote

import humanizer
from french_text import review as french_review

import check_python
from official_sources import CitationCheck, load_registry
from source_quality import repository as source_quality
from source_quality.domain import proof_findings
from prompt_library import expected_prompts, load_rules as load_prompt_rules, read_library, repository_files, review as review_prompts
from tracks import CourseCard, load_catalog, progression_by_track, render_progression
import career_membership
import course_ids
import course_revision
import course_size
import course_traps
import course_welcome
from document_kinds import is_course
import exercise_levels
import level_text
import figure_reading
import function_demonstrations
from french_text import usage as french_usage

# --- Rules ---------------------------------------------------------------------

RULES = json.loads(Path(__file__).with_name('format-rules.json').read_text(encoding='utf-8'))
FIELDS = RULES['fields']
REQUIRED_FIELDS = RULES['required_fields']
SKIPPED_FILES = set(RULES['skipped_files'])
SKIPPED_FOLDERS = set(RULES['skipped_folders'])
LEVEL_WORDS = re.compile(r'\b(' + '|'.join(map(re.escape, RULES['level_words'])) + r')\b')

MATHS = RULES['maths']
KATEX_COMMANDS = '|'.join(RULES['katex']['brace_commands'])
# A backslash run of even length (0 or 2…) before a command name: KaTeX prints the name as text.
MISSING_BACKSLASH = re.compile(r'(?<![\\A-Za-z])((?:\\\\)*)(?:(' + KATEX_COMMANDS + r')\{|(?<=\\\\)([A-Za-z]+))')
MODEL_FOLDERS = set(MATHS['subject_folders'])
CHAPTER_PREFIX = MATHS['chapter_folder_prefix']
MATHS_SECTIONS = MATHS['sections']
OPTIONAL_SECTIONS = MATHS['optional_sections']['sections']


def section_order() -> list[dict]:
    """Every section « # » of a course in its order: the required ones, each followed by the optional ones placed after it."""
    order: list[dict] = []
    for title in MATHS_SECTIONS:
        order.append({'title': title, 'required': True})
        order.extend({**optional, 'required': False} for optional in OPTIONAL_SECTIONS if optional['after'] == title)
    return order


def section_place(title: str, order: list[dict]) -> int | None:
    """The place of a section title in the order (exact title, or optional title by its prefix), None when unknown."""
    for place, section in enumerate(order):
        if section.get('title') == title or ('prefix' in section and title.startswith(section['prefix'])):
            return place
    return None
SECTION = dict(zip(MATHS['section_keys'], MATHS_SECTIONS))
LEVEL_BY_CLASS = MATHS['level_by_class']
EXERCISES_SENTENCE = MATHS['exercises_sentence']
CHEAT_SHEET_HEADER = MATHS['cheat_sheet_header']
DIRECTORY_LINKS = MATHS['directory_links']
#: A chosen video of « Ressources et liens », in addition to the YouTube searches.
CHOSEN_VIDEO = re.compile(MATHS['chosen_video'])
MARK = MATHS['markers']
ON_THE_GRAPH = re.compile(MARK['on_the_graph'])
EXERCISE_TITLE = re.compile(MARK['exercise_title'])
SHEET_IN_TITLE = re.compile(MARK['sheet_in_title'])
TRAP_NAME = re.compile(r'> \*\*(' + re.escape(MARK['trap'][len('> **'):]) + r'[^*]*)\*\*')

DEMONSTRATIONS = RULES['demonstrations']
DEMONSTRATION_FOLDERS = DEMONSTRATIONS['folders']
DEMONSTRATION_OPENING = DEMONSTRATIONS['opening']
DEMONSTRATION_CLOSING = DEMONSTRATIONS['closing']

CALCULATIONS = RULES['calculation_steps']
CALCULATION_OPENING = CALCULATIONS['opening']
CALCULATION_CLOSING = CALCULATIONS['closing']
CALCULATION_STEP = re.compile(CALCULATIONS['step'])
CALCULATION_INDENT = ' ' * CALCULATIONS['continuation_indent']
DETAIL_LEVELS = {level['rank']: level['name'] for level in CALCULATIONS['levels']}
RESULT_LEVEL = CALCULATIONS['result_level']
REQUIRED_DETAIL_LEVELS = CALCULATIONS['required_levels']
FUNCTION_DEMONSTRATION_FOLDERS = RULES['function_demonstrations']['folders']

FORMULA_PROOFS = RULES['formula_proofs']
FORMULA_PROOF_FOLDERS = FORMULA_PROOFS['folders']
FORMULA_SECTION = '# ' + FORMULA_PROOFS['section']
PROOF_SOURCE_MARKER = FORMULA_PROOFS['source_marker']
SOURCE_POLICY = source_quality.load_policy(Path(__file__).resolve().parent.parent)
WEB_LINK = re.compile(r'\]\((https?://[^)\s]+)\)')

WRITING = RULES['writing']
WRITING_FOLDERS = WRITING['folders']
PROGRAMME_MARKER = WRITING['programme_marker']
PROGRAMMES_BY_GRADE = WRITING['programmes_by_grade']
CONCLUSION = WRITING['demonstration_conclusion']
REASONING_MARKER = WRITING['reasoning_marker']
REASONING_KINDS = WRITING['reasoning_kinds']
REASONING_FOLDERS = WRITING['reasoning_folders']
EXPLANATION = WRITING['explanation']
EXPLANATION_FOLDERS = EXPLANATION['folders']
EXPLANATION_MARKERS = EXPLANATION['markers']
# « **Sur le graphe** (dessin 3). » : a marker written another way.
MARKER_START = re.compile('^(?:' + '|'.join(re.escape(m.rstrip('.*')) for m in EXPLANATION_MARKERS) + ')')
LITERAL = EXPLANATION['literal']
STEPS = EXPLANATION['steps']
FORMULA = re.compile(r'\$\$(.+?)\$\$|\$(.+?)\$', re.S)
LABEL = re.compile(r'^- \*\*([^*]+?)\.\*\*(?:\s|$)')
LIST_ITEM = re.compile(r'^(?:[-*]|\d+\.)\s+')
NOT_PROSE = ('#', '|', '!', ':::', '<', '$$')
VOCABULARY = [
    (re.compile(term['avoid']), term['use'], set(term.get('grades', [])))
    for term in WRITING['vocabulary']
]
UNIT_GLUED = re.compile(r'(?<![\w,.])\d+(?:,\d+)?(' + '|'.join(map(re.escape, WRITING['units'])) + r')(?![\w/])')
DECIMAL_POINT = re.compile(r'(?<![\w.,/-])\d+\.\d+(?!\w|\.\d)')
LINK_TARGET = re.compile(r'\]\([^)]*\)')
URL = re.compile(r'https?://\S+')
QUOTED = re.compile(r'«[^»]*»')

OFFICIAL_SOURCES = RULES['official_sources']
TRACKS_RULES = RULES['tracks']
TRACK_FIELD = TRACKS_RULES['field']
TRACK_FOLDERS = TRACKS_RULES['required_folders']
TRACKS = load_catalog(TRACKS_RULES)
TRACK_PROGRESSION = TRACKS_RULES['progression']
TRACK_PAGES = TRACK_PROGRESSION['pages']
SOURCES_FILE = OFFICIAL_SOURCES['registry']
SOURCES = load_registry(Path(__file__).with_name(SOURCES_FILE))
OFFICIAL_MARKERS = tuple(OFFICIAL_SOURCES['official_markers'])

AGENTS = RULES['agents']
REGISTRY = json.loads(Path(__file__).with_name(AGENTS['registry']).read_text(encoding='utf-8'))
JOURNAL_FILE = AGENTS['journal']
FINGERPRINT_LENGTH = AGENTS['fingerprint_length']
FINGERPRINT_IGNORED_FIELDS = tuple(AGENTS['fingerprint_ignored_fields'])
#: Lines that do not count in a course's fingerprint (chosen videos: external links no agent reviews).
FINGERPRINT_IGNORED_LINES = re.compile(AGENTS['fingerprint_ignored_lines'].encode())
AGENT_FIELDS = AGENTS['required_fields']
DISTRIBUTION_FIELDS = AGENTS['distribution_fields']
ORIGIN_FIELDS = AGENTS['origin_fields']
MCP_FIELDS = AGENTS['mcp_fields']

HUMANIZER = RULES['humanizer']
HUMANIZER_FOLDERS = HUMANIZER['folders']

FRENCH_TEXT = RULES['french_text']
FRENCH_TEXT_FOLDERS = FRENCH_TEXT['folders']
FRENCH_TEXT_PROFILE = 'standard'

FIGURE_RULES = figure_reading.load_rules()
FIGURE_FOLDERS = list(FIGURE_RULES.folders)
#: An agent whose passes must also cover the course's drawings (« watches » in tools/agents.json).
WATCHES_DRAWINGS = 'drawings'

MERMAID_MAX_WORDS_PER_LINE = RULES['mermaid']['max_words_per_line']

DRAWINGS = RULES['drawings']
LIGHTEST_TEXT = DRAWINGS['lightest_text']
DRAWING_PALETTE = set(DRAWINGS['palette'])
MIN_TEXT_SIZE = float(DRAWINGS['min_text_size'])
MIN_INDEX_SIZE = float(DRAWINGS['min_index_size'])

READING = RULES['reading']
LEVEL_TEXT = RULES['level_text']
EXERCISE_LEVELS = exercise_levels.load_rules(RULES['exercise_levels'])
EXERCISE_LEVEL_FOLDERS = RULES['exercise_levels']['folders']
COURSE_IDS = course_ids.load_rules(RULES['course_ids'])
COURSE_SIZE = course_size.load_rules(RULES['course_size'])
COURSE_REVISION = course_revision.load_rules(RULES['course_revision'], MATHS)
COURSE_TRAPS = course_traps.load_rules(RULES['course_traps'])
COURSE_WELCOME = course_welcome.load_rules(RULES['course_welcome'])
ZONE_MARKER = level_text.ZoneMarker(**{k: v for k, v in LEVEL_TEXT['zone_marker'].items() if not k.startswith('$')})
ROOT_INDEX = READING['root_index']
GRADES_FIELD = READING['grades_field']
GRADE_FIELD = READING['grade_field']
GRADES_BY_CLASS_TAG = READING['grade_by_class_tag']
GLOSSARY_FILE = READING['glossary_file']
GLOSSARY_KEYS = READING['glossary_keys']
#: The link to the standard that defines a glossary word: a web address.
GLOSSARY_LINK = re.compile(READING['glossary_link_pattern'])
DEEP_SECTION_PREFIX = READING['deep_section_prefix']
DEEP_SECTION_TITLE = re.compile(READING['deep_section_title'])
#: A glossary entry: "## Mot".
GLOSSARY_TITLE = re.compile(r'^##[ \t]+(.+?)[ \t]*$')
#: A glossary line "- key : value" (the key holds no colon).
GLOSSARY_KEY_LINE = re.compile(r'^[-*][ \t]+([^:]+?)[ \t]*:[ \t]*(.+?)[ \t]*$')
GLOSSARY_LIST_LINE = re.compile(r'^[-*][ \t]')

CAREERS = RULES['careers']
CAREERS_FILE = CAREERS['file']
CAREER_KINDS = CAREERS['kinds']
CAREER_MEMBERSHIP = career_membership.load_rules(CAREERS)
CAREER_KEYS = CAREERS['keys']
CAREER_KEYS_BY_KIND = CAREERS['keys_by_kind']
CAREER_REQUIRED = CAREERS['required_by_kind']
CAREER_NEEDS_COURSE = set(CAREERS['needs_course'])
#: A career entry: "## Secteur : Aéronautique".
CAREER_TITLE = re.compile(r'^##[ \t]+([^:]+?)[ \t]*:[ \t]*(.+?)[ \t]*$')

ERROR = 'error'
WARNING = 'warning'

#: The courses to read before this one: the links between « Vient de » and « Sert à ».
PREREQUISITES = re.compile(r'\*\*Vient de\*\*(.*?)(?:\*\*Sert|$)')

#: A Markdown link that is not an image: [text](target).
TEXT_LINK = re.compile(r'(?<!!)\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
#: An SVG image; the alt text may hold brackets ("sur [0 ; 10]").
SVG_IMAGE = re.compile(r'!\[.*\]\(([^)\s]+\.svg)\)')
# The alternative text may hold brackets, as in « sur [0 ; 5] ».
SVG_FIGURE = re.compile(r'!\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(([^)\s]+\.svg)\)')
#: A formula ending with a numeric result ("= 12{,}5", "≈ 34{,}7 mm").
FINAL_RESULT = re.compile(r'(=|\\approx)\s*[-−]?\s*[\d{},.\\ ]+(\\[,;! ]*\\?(text|mathrm)\{[^}]*\}|\s*\\%|\s*°)?\s*$')
INLINE_CODE = re.compile(r'`[^`]*`')
# `click N11 href "../x.md"` or `click N11 "../x.md"`: a box of a diagram that opens a course.
DIAGRAM_CLICK = re.compile(r'^\s*click\s+(\S+)\s+(?:href\s+)?"([^"]+)"')
EXTERNAL_TARGET = re.compile(r'^(?:[a-z][a-z0-9+.-]*:|#|/)', re.I)


@dataclass
class Problem:
    code: str
    file: str
    line: int
    message: str
    severity: str = ERROR


@dataclass
class Report:
    problems: list[Problem] = field(default_factory=list)
    courses: int = 0
    drawings: int = 0

    def error(self, code: str, file: str, line: int, message: str) -> None:
        self.problems.append(Problem(code, file, line, message, ERROR))

    def warning(self, code: str, file: str, line: int, message: str) -> None:
        self.problems.append(Problem(code, file, line, message, WARNING))

    @property
    def errors(self) -> list[Problem]:
        return [p for p in self.problems if p.severity == ERROR]


# --- Reading a course ---------------------------------------------------------


def grade_key(grade: str) -> str:
    """A school year compared without accents, case or spaces (« BAC + 1 » = « bac+1 »)."""
    return strip_accents(grade).replace(' ', '')


def strip_accents(text: str) -> str:
    decomposed = unicodedata.normalize('NFD', text)
    return ''.join(c for c in decomposed if unicodedata.category(c) != 'Mn').lower()


@dataclass
class Block:
    """A fenced code block (```), with its language and lines."""

    language: str
    start: int  # number of the opening line (1 = first line of the file)
    lines: list[str]


@dataclass
class Course:
    path: Path
    name: str  # relative path shown in the report
    header: dict[str, str]
    header_end: int  # number of the "---" line closing the header
    lines: list[str]  # every line of the file
    text: list[tuple[int, str]]  # body lines outside code blocks, with their number
    blocks: list[Block]


def read_course(path: Path, root: Path) -> Course | None:
    lines = path.read_text(encoding='utf-8').split('\n')
    if not lines or lines[0].strip() != '---':
        return None
    header: dict[str, str] = {}
    header_end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            header_end = i + 1
            break
        m = re.match(r'^([A-Za-z_]+)\s*:\s*(.*)$', lines[i])
        if m:
            header[m.group(1)] = m.group(2).strip()
    if header_end is None:
        return None
    text: list[tuple[int, str]] = []
    blocks: list[Block] = []
    current: Block | None = None
    fence = ''
    for number in range(header_end + 1, len(lines) + 1):
        line = lines[number - 1]
        bare = line.strip()
        if current is None:
            m = re.match(r'^(`{3,}|~{3,})\s*([\w+-]*)', bare)
            if m:
                fence = m.group(1)
                current = Block(m.group(2), number, [])
                continue
            text.append((number, line))
        else:
            if bare.startswith(fence) and bare.strip('`~') == '':
                blocks.append(current)
                current = None
                continue
            current.lines.append(line)
    if current is not None:
        blocks.append(current)
    return Course(path, path.relative_to(root).as_posix(), header, header_end, lines, text, blocks)


def yaml_list(value: str) -> list[str]:
    value = value.strip()
    if value.startswith('[') and value.endswith(']'):
        value = value[1:-1]
    return [v.strip().strip('"\'') for v in value.split(',') if v.strip()]


def maths_pieces(line: str) -> list[str]:
    """The $…$ formulas of a line (or its $$…$$ ones), without inline `code`."""
    line = INLINE_CODE.sub('', line).replace('\\$', '')
    if '$$' in line:
        return re.findall(r'\$\$(.+?)\$\$', line)
    return re.findall(r'\$([^$]+)\$', line)


# --- Common rules -------------------------------------------------------------


def check_common(course: Course, report: Report) -> None:
    name = course.name
    for field_name in REQUIRED_FIELDS:
        if not course.header.get(field_name):
            report.error('en-tete-champ', name, 1, f'champ « {field_name} » absent ou vide dans l\'en-tête')

    title = course.header.get(FIELDS['title'], '')
    if LEVEL_WORDS.search(strip_accents(title)):
        report.error('titre-niveau', name, 2, f'le titre contient un niveau (« {title} ») : le site l\'affiche déjà')

    first = next(((n, l) for n, l in course.text if l.strip()), None)
    if first and first[1].startswith('# ') and strip_accents(first[1][2:].strip()) == strip_accents(title):
        report.error('titre-repete', name, first[0], 'le texte recommence par « # titre » : le site affiche déjà le titre')

    check_heading_levels(course, report)
    check_demonstration_blocks(course, report)
    check_calculation_blocks(course, report)
    check_katex(course, report)
    check_images_and_links(course, report)


def demonstration_spans(course: Course) -> list[tuple[int, list[tuple[int, str]]]]:
    """Each « ::: demonstration » block of the body: its opening line and its lines."""
    spans: list[tuple[int, list[tuple[int, str]]]] = []
    current: list[tuple[int, str]] | None = None
    for number, line in course.text:
        stripped = line.strip()
        if stripped.startswith(DEMONSTRATION_OPENING):
            current = []
            spans.append((number, current))
        elif current is not None and stripped == DEMONSTRATION_CLOSING:
            current = None
        elif current is not None:
            current.append((number, line))
    return spans


def formula_section_lines(course: Course) -> set[int]:
    """Numbers of the body lines inside the formulas' section (« # Les formules »)."""
    inside, found = False, set()
    for number, line in course.text:
        if line.startswith('# '):
            inside = line.strip() == FORMULA_SECTION
        elif inside:
            found.add(number)
    return found


def check_proof_sources(course: Course, report: Report, enrolled: bool) -> None:
    """A demonstration that cites its source cites an official or university one (tools/source-quality.json).

    In an enrolled course, every demonstration of the formulas' section must cite one on a « **Source.** » line.
    """
    in_formulas = formula_section_lines(course)
    for opened, lines in demonstration_spans(course):
        source_lines = [(n, l) for n, l in lines if l.strip().startswith(PROOF_SOURCE_MARKER)]
        if not source_lines and not (enrolled and opened in in_formulas):
            continue
        urls = [url for _n, line in source_lines for url in WEB_LINK.findall(line)]
        for finding in proof_findings(SOURCE_POLICY, urls):
            report.error('source-demonstration', course.name, source_lines[0][0] if source_lines else opened,
                         f'{finding} sur une ligne « {PROOF_SOURCE_MARKER} [titre](adresse) »')


def check_formula_proofs(course: Course, report: Report) -> None:
    """In an enrolled course, each « ## » part of the formulas' section that shows a display formula holds its demonstration."""
    inside, part, has_formula, has_proof = False, None, False, False

    def close() -> None:
        if part is not None and has_formula and not has_proof:
            report.error('preuve-formule', course.name, part[0], f'« {part[1]} » : chaque formule a sa démonstration dépliable « {DEMONSTRATION_OPENING} <titre> » tirée d\'une source officielle ou universitaire')

    for number, line in course.text:
        stripped = line.strip()
        if line.startswith('# '):
            close()
            inside, part = stripped == FORMULA_SECTION, None
        elif inside and line.startswith('## '):
            close()
            part, has_formula, has_proof = (number, stripped[3:]), False, False
        elif inside and part is not None:
            has_formula = has_formula or stripped.startswith('$$')
            has_proof = has_proof or stripped.startswith(DEMONSTRATION_OPENING)
    close()



def check_demonstration_blocks(course: Course, report: Report) -> None:
    """Every « ::: demonstration » block is closed by a « ::: » line."""
    opened = None
    for n, line in course.text:
        stripped = line.strip()
        if stripped.startswith(DEMONSTRATION_OPENING):
            if opened is not None:
                report.error('demonstration', course.name, opened, f'bloc « {DEMONSTRATION_OPENING} » non refermé avant le suivant')
            opened = n
        elif stripped == DEMONSTRATION_CLOSING and opened is not None:
            opened = None
    if opened is not None:
        report.error('demonstration', course.name, opened, f'bloc « {DEMONSTRATION_OPENING} » jamais refermé par « {DEMONSTRATION_CLOSING} »')


@dataclass
class CalculationStep:
    """One step of a « :::: calcul » block: its line, its detail level, whether it says something."""

    line: int
    level: int
    filled: bool


def check_calculation_blocks(course: Course, report: Report) -> None:
    """Every « :::: calcul » block is closed and made of steps « - [level] … », the result last."""
    opened: int | None = None
    steps: list[CalculationStep] = []
    for n, line in course.text:
        stripped = line.strip()
        if stripped.startswith(CALCULATION_OPENING):
            if opened is not None:
                report.error('calcul', course.name, opened, f'bloc « {CALCULATION_OPENING} » non refermé avant le suivant')
            opened, steps = n, []
        elif opened is None:
            continue
        elif stripped == CALCULATION_CLOSING:
            check_calculation_steps(course, report, opened, steps)
            opened = None
        elif m := CALCULATION_STEP.match(line):
            steps.append(CalculationStep(n, int(m.group(1)), bool((m.group(2) or '').strip())))
        elif line.startswith(CALCULATION_INDENT) and stripped and steps:
            steps[-1].filled = True
        elif stripped:
            report.error('calcul', course.name, n, f'ligne hors étape dans un calcul : chaque étape est une puce « - [niveau] … » (niveaux {", ".join(map(str, DETAIL_LEVELS))}), une suite de ligne est décalée de {len(CALCULATION_INDENT)} espaces')
    if opened is not None:
        report.error('calcul', course.name, opened, f'bloc « {CALCULATION_OPENING} » jamais refermé par « {CALCULATION_CLOSING} »')


def check_calculation_steps(course: Course, report: Report, opened: int, steps: list[CalculationStep]) -> None:
    """The levels are known, each step says something, the result comes last, the required levels are all there."""
    choices = ' ; '.join(f'[{rank}] {name}' for rank, name in DETAIL_LEVELS.items())
    for step in steps:
        if step.level not in DETAIL_LEVELS:
            report.error('calcul', course.name, step.line, f'niveau de détail [{step.level}] inconnu : {choices}')
        if not step.filled:
            report.error('calcul', course.name, step.line, 'étape vide : écrire la phrase ou la formule de cette étape')
    if not steps or steps[-1].level != RESULT_LEVEL:
        report.error('calcul', course.name, opened, f'la dernière étape d\'un calcul est le résultat, au niveau [{RESULT_LEVEL}] {DETAIL_LEVELS[RESULT_LEVEL]}')
    levels = {step.level for step in steps}
    for rank in REQUIRED_DETAIL_LEVELS:
        if rank not in levels:
            report.error('calcul', course.name, opened, f'aucune étape au niveau [{rank}] {DETAIL_LEVELS[rank]} : le lecteur qui le choisit ne verrait rien de plus')


def check_heading_levels(course: Course, report: Report) -> None:
    """No jump in heading levels (# then ###)."""
    previous = 0
    for n, line in course.text:
        m = re.match(r'^(#{1,6})\s', line)
        if m:
            level = len(m.group(1))
            if previous and level > previous + 1:
                report.error('titre-saut', course.name, n, f'titre de niveau {level} après un titre de niveau {previous}')
            previous = level


def check_katex(course: Course, report: Report) -> None:
    """Paired $$ and no % inside \\text{}."""
    opened = None
    for n, line in course.text:
        bare = INLINE_CODE.sub('', line).replace('\\$', '')
        if bare.count('$$') % 2 == 1:
            opened = n if opened is None else None
        for formula in maths_pieces(line) + ([bare.strip()] if opened and '$$' not in bare else []):
            if re.search(r'\\text\{[^}]*(?<!\\)%[^}]*\}', formula):
                report.error('katex-pourcent', course.name, n, 'un « % » dans \\text{} casse KaTeX : écrire \\ \\% hors du \\text{}')
            for match in MISSING_BACKSLASH.finditer(formula):
                command = match.group(2) or match.group(3)
                report.error('katex-commande', course.name, n,
                             f'commande « {command} » sans une seule barre oblique inverse : KaTeX affiche son nom en texte (écrire \\{command})')
    if opened is not None:
        report.error('katex-bloc-ouvert', course.name, opened, 'bloc $$ jamais refermé')


def check_images_and_links(course: Course, report: Report) -> None:
    """Images have an alt text; links to other courses lead to a file.

    The link rule runs at every site update: a renamed or deleted course
    breaks the links that point to it.
    """
    for n, line in course.text:
        for alt, target in re.findall(r'!\[([^\]]*)\]\(([^)\s]+)\)', line):
            if not alt.strip():
                report.error('image-alt', course.name, n, f'image sans texte alternatif : {target}')
        for link_text, target in TEXT_LINK.findall(INLINE_CODE.sub('', line)):
            if EXTERNAL_TARGET.match(target):
                continue
            target_path = unquote(target.split('#', 1)[0])
            if target_path and not (course.path.parent / target_path).exists():
                report.error('lien-cours', course.name, n, f'lien « {link_text} » vers {target} : fichier introuvable')
    for block in (b for b in course.blocks if b.language == 'mermaid'):
        check_diagram_links(block, course, report)


def check_diagram_links(block: Block, course: Course, report: Report) -> None:
    """A clickable box (`click <box> href "<link>"`) names a box of the diagram
    and leads to a course that exists, like a link of the text."""
    drawn = '\n'.join(line for line in block.lines if not DIAGRAM_CLICK.match(line))
    for i, line in enumerate(block.lines, start=block.start + 1):
        m = DIAGRAM_CLICK.match(line)
        if not m:
            continue
        box, target = m.groups()
        if not re.search(rf'(?<![\w-]){re.escape(box)}(?![\w-])', drawn):
            report.error('mermaid-lien', course.name, i, f'lien de schéma sur la case « {box} », absente du schéma')
        elif not EXTERNAL_TARGET.match(target):
            target_path = unquote(target.split('#', 1)[0])
            if target_path and not (course.path.parent / target_path).exists():
                report.error('mermaid-lien', course.name, i, f'case « {box} » du schéma vers {target} : fichier introuvable')


# --- Maths chapter rules ------------------------------------------------------

Lines = list[tuple[int, str]]


def split_sections(course: Course) -> list[tuple[str, int, Lines]]:
    """Split the body into "# " sections: (title, line, lines of the section)."""
    result: list[tuple[str, int, Lines]] = []
    for n, line in course.text:
        if line.startswith('# '):
            result.append((line[2:].strip(), n, []))
        elif result:
            result[-1][2].append((n, line))
    return result


def blocks_between(course: Course, start: int, end: int, language: str) -> list[Block]:
    return [b for b in course.blocks if b.language == language and start < b.start < end]


def quotes(lines: Lines) -> Lines:
    """The quotes ("> ") of a run of lines: (line number, first line)."""
    result = []
    inside = False
    for n, line in lines:
        if line.startswith('>'):
            if not inside:
                result.append((n, line))
            inside = True
        else:
            inside = False
    return result


def is_fraction_calculation(formula: str) -> bool:
    """True for a numeric calculation with a fraction, which goes in a block.

    A fraction naming a function ($\\frac{1}{x}$) or a literal relation
    ($\\rho = \\frac{m}{V}$) may stay in the sentence; a calculation ending
    with a number ($\\frac{600}{3{,}24} \\approx 185$) goes on its own line.
    """
    return has_numeric_fraction(formula) and bool(FINAL_RESULT.search(formula))


def fraction_arguments(formula: str) -> list[str]:
    """Numerator and denominator of each \\frac, nested braces included."""
    result = []
    for m in re.finditer(r'\\[dt]?frac\s*', formula):
        i = m.end()
        for _ in range(2):
            if i >= len(formula) or formula[i] != '{':
                break
            depth, start = 0, i
            while i < len(formula):
                if formula[i] == '{':
                    depth += 1
                elif formula[i] == '}':
                    depth -= 1
                    if depth == 0:
                        break
                i += 1
            result.append(formula[start + 1:i])
            i += 1
            while i < len(formula) and formula[i] == ' ':
                i += 1
    return result


def has_numeric_fraction(formula: str) -> bool:
    """True when a fraction has a number in its numerator or denominator."""
    return any(re.search(r'\d', argument) for argument in fraction_arguments(formula))


class MathsChapter:
    """The checks of one maths chapter course, section by section."""

    def __init__(self, course: Course, report: Report) -> None:
        self.course = course
        self.report = report
        self.name = course.name
        self.split = split_sections(course)
        self.by_title = {t: (n, lines) for t, n, lines in self.split}
        self.bounds = {
            t: (n, self.split[i + 1][1] if i + 1 < len(self.split) else len(course.lines) + 1)
            for i, (t, n, _) in enumerate(self.split)
        }
        first = next(((n, l) for n, l in course.text if l.strip()), (course.header_end + 1, ''))
        self.first_line_number, self.first_line = first

    def error(self, code: str, line: int, message: str) -> None:
        self.report.error(code, self.name, line, message)

    def warning(self, code: str, line: int, message: str) -> None:
        self.report.warning(code, self.name, line, message)

    def section(self, key: str) -> tuple[int, Lines] | None:
        return self.by_title.get(SECTION[key])

    def section_bounds(self, key: str) -> tuple[int, int] | None:
        return self.bounds.get(SECTION[key])

    def check(self) -> None:
        self.check_header()
        self.check_chapter_line()
        self.check_section_order()
        self.check_quotes()
        self.check_representation()
        self.check_formulas()
        self.check_chapter_link()
        self.check_worked_example()
        self.check_traps()
        self.check_exercises()
        self.check_key_points()
        self.check_cheat_sheet()
        self.check_resources()
        self.check_videos()
        self.check_formula_layout()
        for block in (b for b in self.course.blocks if b.language == 'mermaid'):
            check_mermaid(block, self.name, self.report)
        self.check_drawings_exist()

    def check_header(self) -> None:
        """Class as first tag, level matching the class, PPN sheet as second tag."""
        header = self.course.header
        tags = yaml_list(header.get(FIELDS['tags'], ''))
        school_class = tags[0] if tags else ''
        level = header.get(FIELDS['level'], '')
        if school_class not in LEVEL_BY_CLASS:
            self.error('maths-classe', 4, f'la première étiquette doit être la classe ({", ".join(LEVEL_BY_CLASS)}), pas « {school_class} »')
        elif level.split('-')[0] != LEVEL_BY_CLASS[school_class]:
            # A course spanning two classes may declare a range
            # ("debutant-intermediaire"): it starts at the first class's level.
            self.error('maths-niveau', 3, f'classe « {school_class} » : le niveau doit être « {LEVEL_BY_CLASS[school_class]} », pas « {level} »')
        grade = header.get(GRADE_FIELD, '')
        expected = GRADES_BY_CLASS_TAG.get(school_class, [])
        if grade_key(grade) not in {grade_key(g) for g in expected}:
            choices = ' ou '.join(expected) or 'la classe de l\'étiquette'
            self.error('maths-classe-lecture', 2, f'champ « {GRADE_FIELD} » : « {choices} » attendu pour la classe « {school_class} », pas « {grade} »')
        sheet = SHEET_IN_TITLE.search(header.get(FIELDS['title'], ''))
        if sheet and (len(tags) < 2 or tags[1] != sheet.group(1)):
            self.error('maths-fiche', 4, f'titre avec la fiche {sheet.group(1)} : la deuxième étiquette doit être {sheet.group(1)}')
        for key in ('title', 'summary'):
            value = header.get(FIELDS[key], '')
            if '$' in value or re.search(r'\^|\\[a-zA-Z]+', value):
                self.error('maths-entete-katex', 2, f'« {FIELDS[key]} » contient du KaTeX : écrire les exposants en Unicode (x², eⁱᶿ)')

    def check_chapter_line(self) -> None:
        """The "fil rouge" line right after the header."""
        n, line = self.first_line_number, self.first_line
        if not line.startswith(MARK['chapter_line']):
            self.error('maths-fil-rouge', n, 'le cours doit commencer par la ligne « > **Fil rouge N (…)** · … »')
            return
        # The first link of a chapter has no prerequisite: it says
        # "chapter_start" instead of "comes_from".
        expected = [MARK['leads_to']]
        if MARK['chapter_start'] not in line:
            expected.insert(0, MARK['comes_from'])
        for piece in expected:
            if piece not in line:
                self.error('maths-fil-rouge', n, f'la ligne « fil rouge » doit contenir {piece}')

    def check_section_order(self) -> None:
        """The required sections, in their order; an optional section only in its place (maths.optional_sections)."""
        titles = [t for t, _, _ in self.split]
        order = section_order()
        places = [section_place(t, order) for t in titles]
        if [t for t in titles if t in MATHS_SECTIONS] == MATHS_SECTIONS and None not in places and places == sorted(places):
            return
        missing = [t for t in MATHS_SECTIONS if t not in titles]
        extra = [t for t, place in zip(titles, places) if place is None]
        detail = []
        if missing:
            detail.append('manquantes : ' + ', '.join(missing))
        if extra:
            detail.append('en trop : ' + ', '.join(extra))
        if not detail:
            detail.append('ordre attendu : ' + ' → '.join(MATHS_SECTIONS) + ' (sections facultatives à leur place : ' + ', '.join(o.get('title') or o['prefix'] + '…' for o in OPTIONAL_SECTIONS) + ')')
        line = self.split[0][1] if self.split else self.first_line_number
        self.error('maths-sections', line, 'sections « # » ' + ' ; '.join(detail))

    def check_quotes(self) -> None:
        """Quotes: the chapter line, one key point, the traps, nothing else."""
        every = quotes(self.course.text)
        key_points = [q for q in every if q[1].startswith(MARK['key_point'])]
        traps = [q for q in every if q[1].startswith(MARK['trap'])]
        heads = (MARK['chapter_line'], PROGRAMME_MARKER)
        others = [q for q in every if q not in key_points and q not in traps and not q[1].startswith(heads)]
        bounds = self.section_bounds('representation')
        if len(key_points) != 1:
            line = key_points[1][0] if len(key_points) > 1 else self.first_line_number
            self.error('maths-a-retenir', line, f'il faut une seule citation « > **À retenir** : … », trouvé {len(key_points)}')
        elif bounds and not bounds[0] < key_points[0][0] < bounds[1]:
            self.error('maths-a-retenir', key_points[0][0], '« À retenir » doit être dans « Ce que la notion représente »')
        for n, _ in others:
            self.error('maths-citation', n, 'citation non prévue : seules la ligne fil rouge, la ligne « Programme officiel », « À retenir » et les pièges sont des citations')

    def check_representation(self) -> None:
        """Section 1: sub-parts and a Mermaid diagram."""
        if not (s := self.section('representation')):
            return
        n, lines = s
        if len([l for _, l in lines if l.startswith('## ')]) < 2:
            self.error('maths-representation', n, '« Ce que la notion représente » doit avoir au moins deux sous-parties « ## »')
        if not blocks_between(self.course, *self.section_bounds('representation'), 'mermaid'):
            self.error('maths-representation', n, '« Ce que la notion représente » doit avoir un schéma Mermaid')

    def check_formulas(self) -> None:
        """Section 2: meaning of each formula, a drawing, the symbols table."""
        if not (s := self.section('formulas')):
            return
        n, lines = s
        if not contains(lines, MARK['formula_meaning']):
            self.error('maths-formules', n, '« Les formules » doit expliquer chaque formule par « **Ce que cela représente.** »')
        if not svg_lines(lines):
            self.error('maths-formules', n, '« Les formules » doit avoir au moins un dessin SVG')
        if not any(l.startswith(MARK['symbols_table']) for _, l in lines):
            self.report.warning('maths-symboles', self.name, n, '« Les formules » devrait finir par un tableau « | Symbole | Signification | Exemple GMP | »')

    def check_chapter_link(self) -> None:
        """Section 3: a Mermaid diagram prerequisites → notion → extensions."""
        bounds = self.section_bounds('chapter_link')
        if bounds and not blocks_between(self.course, *bounds, 'mermaid'):
            self.error('maths-lien-fil', bounds[0], '« Le lien dans le fil rouge » doit avoir un schéma Mermaid prérequis → notion → extensions')

    def check_worked_example(self) -> None:
        """Section 4: named steps, an exact graph, an "on the graph" paragraph."""
        if not (s := self.section('worked_example')):
            return
        n, lines = s
        if not contains(lines, MARK['first_step']):
            self.error('maths-exemple', n, 'l\'exemple travaillé doit avancer par étapes nommées en gras (« **Étape 1, …** »)')
        if not svg_lines(lines):
            self.error('maths-exemple', n, 'l\'exemple travaillé doit avoir un dessin et un graphe exact')
        if not any(ON_THE_GRAPH.search(l) for _, l in lines):
            self.error('maths-exemple', n, 'l\'exemple travaillé doit avoir un paragraphe « **Sur le graphe.** »')

    def check_traps(self) -> None:
        """Section 5: named trap quotes, three at least (asked by Timmy, 2026-12-19)."""
        if not (s := self.section('traps')):
            return
        n, lines = s
        for finding in course_traps.review(trap_names(lines), COURSE_TRAPS):
            self.error(finding.code, n, finding.message)

    def check_exercises(self) -> None:
        """Section 6: the sentence, three exercises, the pivot, graphs."""
        if not (s := self.section('exercises')):
            return
        n, lines = s
        if not contains(lines, EXERCISES_SENTENCE):
            self.error('maths-exercices', n, f'la section doit commencer par « {EXERCISES_SENTENCE} »')
        exercises = [(k, l) for k, l in lines if l.startswith('## ')]
        numbers = []
        for k, l in exercises:
            m = EXERCISE_TITLE.match(l)
            if m:
                numbers.append(int(m.group(1)))
            else:
                self.error('maths-exercices', k, f'titre d\'exercice attendu « ## Exercice N — Titre », trouvé « {l.strip()} »')
        if numbers and numbers != list(range(1, len(numbers) + 1)):
            self.error('maths-exercices', n, f'exercices mal numérotés : {numbers}')
        if len(exercises) < 3:
            self.error('maths-exercices', n, f'il faut trois exercices corrigés, trouvé {len(exercises)}')
        if exercises and MARK['pivot'] not in exercises[-1][1]:
            self.error('maths-pivot', exercises[-1][0], 'le dernier exercice doit être l\'exercice pivot : « ## Exercice 3 — Titre (exercice pivot : discipline) »')
        section_end = self.section_bounds('exercises')[1]
        for i, (k, l) in enumerate(exercises):
            end = exercises[i + 1][0] if i + 1 < len(exercises) else section_end
            self.check_exercise(k, l, [(m, t) for m, t in lines if k < m < end])

    def check_exercise(self, line_number: int, title_line: str, body: Lines) -> None:
        title = title_line.strip()
        solution = next((m for m, t in body if t.strip() == MARK['solution']), None)
        if solution is None:
            self.error('maths-solution', line_number, f'« {title} » : pas de ligne « **Solution** »')
            return
        after = [(m, t) for m, t in body if m > solution]
        reads_graph = any(ON_THE_GRAPH.search(t) for _, t in after)
        # The graph may be a panel of the statement's drawing, which
        # "on the graph (drawing 3)" reads again after the solution.
        if not svg_lines(after) and not (svg_lines(body) and reads_graph):
            self.error('maths-graphe-exact', line_number, f'« {title} » : la correction doit finir par un graphe exact (dessin SVG)')
        if not reads_graph:
            self.error('maths-graphe-exact', line_number, f'« {title} » : la correction doit avoir un paragraphe « **Sur le graphe.** »')
        if MARK['pivot'] in title_line and not svg_lines([(m, t) for m, t in body if m < solution]):
            self.error('maths-pivot', line_number, 'l\'exercice pivot doit avoir un vrai dessin de la pièce ou du montage avant la solution')

    def check_key_points(self) -> None:
        """Section 7: formulas in bold, one per line."""
        if not (s := self.section('key_points')):
            return
        for k, l in s[1]:
            formulas = maths_pieces(l)
            if not formulas:
                continue
            if re.match(r'^\s{2,}[-*]\s', l):
                # Sub-bullet: one bold formula, alone.
                if any(not f.strip().startswith('\\boldsymbol') for f in formulas):
                    self.error('maths-retenir-gras', k, 'dans « Ce qu\'il faut retenir », chaque formule est en gras : $\\boldsymbol{…}$')
                rest = re.sub(r'\$[^$]+\$', '', l).strip()
                if len(formulas) > 1 or rest not in ('-', '*'):
                    self.report.warning('maths-retenir-ligne', self.name, k, 'une formule en gras seule sur sa sous-puce : « - $\\boldsymbol{…}$ »')
                continue
            # Idea bullet: a sentence; a real formula (with "=") goes down
            # to its own bold sub-bullet.
            for f in formulas:
                if re.search(r'=|\\approx|\\le|\\ge|<|>', f) and not f.strip().startswith('\\boldsymbol'):
                    self.error('maths-retenir-ligne', k, f'formule « ${f[:50]}$ » dans la phrase : la mettre en gras sur sa propre sous-puce')
                    break

    def check_cheat_sheet(self) -> None:
        """Section 8: the cheat sheet table."""
        if (s := self.section('cheat_sheet')) and not any(l.strip() == CHEAT_SHEET_HEADER for _, l in s[1]):
            self.error('maths-antiseche', s[0], f'tableau attendu : « {CHEAT_SHEET_HEADER} »')

    def check_resources(self) -> None:
        """Section 9: links only, the directory on the last line."""
        if not (s := self.section('resources')):
            return
        n, lines = s
        filled = [(k, l) for k, l in lines if l.strip()]
        subject = Path(self.name).parts[0]
        directory = DIRECTORY_LINKS[subject]
        if not filled or filled[-1][1].strip() != '- ' + directory:
            self.error('maths-ressources', filled[-1][0] if filled else n, f'la dernière ligne doit être le lien vers l\'annuaire : « - {directory} »')
        if not any(CHOSEN_VIDEO.match(l.strip()) for _k, l in filled):
            self.warning('maths-video-choisie', n, 'ajouter au moins une vidéo choisie : « - [Vidéo — Auteur : sujet](https://youtu.be/…) » (YouTube ou Exo7 sur Lille.Pod), en plus des recherches YouTube')

    def check_videos(self) -> None:
        """Videos only as links, at the end of the course."""
        body_end = (self.section_bounds('resources') or (len(self.course.lines) + 1,))[0]
        for k, l in self.course.text:
            if k < body_end and re.search(r'youtube\.com|youtu\.be', l):
                self.error('maths-video', k, 'les vidéos vont seulement dans « Ressources et liens »')
            if re.search(r'<iframe|<video', l):
                self.error('maths-video', k, 'pas de vidéo intégrée : seulement un lien dans « Ressources et liens »')

    def check_formula_layout(self) -> None:
        """Fractions on their own line, spaced blocks, decimal comma."""
        text = self.course.text
        for i, (k, l) in enumerate(text):
            bare = l.strip()
            if bare.startswith('|') or bare.startswith('#'):
                continue
            # A statement question ("2. $\\frac{x}{4} + 2 = 9$") is an
            # equation to solve, not a calculation: it stays in the list.
            if re.fullmatch(r'(\d+\.|[-*])\s*\$[^$]+\$\s*', bare):
                continue
            for formula in maths_pieces(l) if '$$' not in l else []:
                if is_fraction_calculation(formula):
                    self.error('maths-fraction', k, f'calcul avec une fraction au milieu d\'une phrase (« ${formula[:60]}$ ») : le mettre dans un bloc $$…$$ sur sa propre ligne')
                    break
            if bare.startswith('$$'):
                self.check_block_spacing(i, k, bare)
        for k, l in text:
            for formula in maths_pieces(l):
                without_text = re.sub(r'\\(text|mathrm|operatorname)\{[^}]*\}', '', formula)
                if re.search(r'(?<![\w.{])\d+\.\d', without_text):
                    self.error('maths-virgule', k, 'virgule décimale en KaTeX : écrire 0{,}75, pas 0.75')
                    break

    def check_block_spacing(self, i: int, line_number: int, bare: str) -> None:
        """A $$ block starts here: the line before and the line after its end are empty."""
        text = self.course.text
        before = text[i - 1][1].strip() if i > 0 else ''
        if before and not re.match(r'^(\d+\.|[-*])$', before):
            self.error('maths-espace', line_number, 'un bloc $$ doit être précédé d\'une ligne vide')
        j = i
        if not (bare.endswith('$$') and len(bare) > 2):
            j = i + 1
            while j < len(text) and not text[j][1].strip().endswith('$$'):
                j += 1
        if j + 1 < len(text) and text[j + 1][1].strip():
            self.error('maths-espace', text[j + 1][0], 'un bloc $$ doit être suivi d\'une ligne vide')

    def check_drawings_exist(self) -> None:
        for k, l in self.course.text:
            for target in SVG_IMAGE.findall(l):
                if not (self.course.path.parent / target).resolve().is_file():
                    self.error('svg-absent', k, f'dessin introuvable : {target}')


def trap_names(lines: Lines) -> list[str]:
    """The bold names of the trap quotes; the whole line when its name is not well written."""
    found = [l for _, l in quotes(lines) if l.startswith(MARK['trap'])]
    return [m.group(1).strip() if (m := TRAP_NAME.match(l)) else l for l in found]


def contains(lines: Lines, marker: str) -> bool:
    return any(marker in l for _, l in lines)


def svg_lines(lines: Lines) -> list[int]:
    return [n for n, l in lines if SVG_IMAGE.search(l)]


def check_maths(course: Course, report: Report) -> None:
    MathsChapter(course, report).check()


def check_mermaid(block: Block, name: str, report: Report) -> None:
    """Top-down diagrams, short label lines, no KaTeX."""
    first = next((l.strip() for l in block.lines if l.strip()), '')
    m = re.match(r'^(flowchart|graph)\s+(\w+)', first)
    if m and m.group(2) not in ('TB', 'TD'):
        report.error('mermaid-sens', name, block.start + 1, f'schéma « {m.group(1)} {m.group(2)} » : il se lit de haut en bas, « flowchart TB »')
    for i, line in enumerate(block.lines, start=block.start + 1):
        if '$' in line:
            report.error('mermaid-katex', name, i, 'pas de KaTeX dans un schéma Mermaid : caractères Unicode (θ, ², √)')
        for label in re.findall(r'\["([^"]*)"\]|\("([^"]*)"\)|\{"([^"]*)"\}', line):
            text = next((part for part in label if part), '')
            for piece in re.split(r'<br\s*/?>', text):
                words = [w for w in re.split(r'\s+', piece.strip()) if re.search(r'[^\W\d_]{2,}', w)]
                if len(words) > MERMAID_MAX_WORDS_PER_LINE:
                    report.warning('mermaid-ligne-longue', name, i, f'ligne d\'étiquette de {len(words)} mots (« {piece.strip()} ») : 2 à 4 mots, puis <br/>')


# --- SVG drawings ---------------------------------------------------------------


def hex_colour(value: str) -> str | None:
    value = value.strip().lower()
    if value in ('#fff', 'white'):
        return '#ffffff'
    if value == 'black':
        return '#000000'
    if re.fullmatch(r'#[0-9a-f]{3}', value):
        return '#' + ''.join(c * 2 for c in value[1:])
    if re.fullmatch(r'#[0-9a-f]{6}', value):
        return value
    return None


def luminance(hex_value: str) -> float:
    def channel(c: float) -> float:
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (int(hex_value[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def style_of(element: ET.Element, name: str) -> str | None:
    if element.get(name) is not None:
        return element.get(name)
    m = re.search(rf'(?:^|;)\s*{name}\s*:\s*([^;]+)', element.get('style', ''))
    return m.group(1).strip() if m else None


def check_svg(path: Path, name: str, report: Report) -> None:
    report.drawings += 1
    source = path.read_text(encoding='utf-8')
    try:
        root = ET.fromstring(source)
    except ET.ParseError as e:
        report.error('svg-invalide', name, getattr(e, 'position', (1, 0))[0], f'fichier SVG mal formé ({e}) : un « < » dans un texte s\'écrit &lt;')
        return
    namespace = '{http://www.w3.org/2000/svg}'

    def tag_name(e: ET.Element) -> str:
        return e.tag.replace(namespace, '')

    if not any(tag_name(e) == 'title' for e in root):
        report.error('svg-titre', name, 1, 'le dessin doit avoir un <title> qui le décrit')
    if not figure_reading.DisplayedSize(root.get('width'), root.get('height'), root.get('viewBox')).fits_frame():
        report.error('svg-taille', name, 1, 'la balise <svg> doit porter width et height, égales aux dimensions du viewBox (width="920" height="330" viewBox="0 0 920 330") : sans elles, le dessin est minuscule sur le site')
    if re.search(r'(xlink:)?href="https?://', source) or '@import' in source:
        report.error('svg-externe', name, 1, 'le dessin doit être autonome (aucun lien externe)')
    first_rect = next((e for e in root.iter() if tag_name(e) == 'rect'), None)
    background = hex_colour(style_of(first_rect, 'fill') or '') if first_rect is not None else None
    if background != '#ffffff':
        report.error('svg-fond', name, 1, 'le dessin doit commencer par un fond blanc (rectangle fill="#fff")')

    # Text size and colour, inherited from enclosing groups.
    lightest = luminance(LIGHTEST_TEXT)
    reported: set[str] = set()

    def walk(e: ET.Element, size: str | None, colour: str | None) -> None:
        size = style_of(e, 'font-size') or size
        colour = style_of(e, 'fill') or colour
        if tag_name(e) in ('text', 'tspan') and (e.text or '').strip():
            # A shifted tspan (index or exponent) may be smaller.
            minimum = MIN_INDEX_SIZE if e.get('baseline-shift') else MIN_TEXT_SIZE
            value = re.match(r'[\d.]+', size) if size else None
            if value and float(value.group()) < minimum and 'size' not in reported:
                reported.add('size')
                report.error('svg-texte-petit', name, 1, f'texte de {size} : {minimum:g} px minimum (« {e.text.strip()[:30]} »)')
            hex_value = hex_colour(colour or '#000')
            # White is allowed: text laid on a coloured shape.
            too_light = hex_value and hex_value != '#ffffff' and hex_value not in DRAWING_PALETTE and luminance(hex_value) > lightest + 1e-9
            if too_light and hex_value not in reported:
                reported.add(hex_value)
                report.error('svg-texte-clair', name, 1, f'texte en {hex_value}, trop clair : {LIGHTEST_TEXT} au plus clair, ou une couleur de la palette (« {e.text.strip()[:30]} »)')
        for child in e:
            walk(child, size, colour)

    walk(root, None, None)


# --- Program --------------------------------------------------------------------


# --- Reading levels ------------------------------------------------------------


def declared_grades(root: Path) -> set[str]:
    """The school years listed in the root index.md (field « classes »)."""
    index = root / ROOT_INDEX
    course = read_course(index, root) if index.is_file() else None
    return {grade_key(g) for g in yaml_list(course.header.get(GRADES_FIELD, ''))} if course else set()


def grade_scale(root: Path) -> level_text.GradeScale:
    """The school years of the root index.md, youngest first (text adapted to the reading level)."""
    index = root / ROOT_INDEX
    course = read_course(index, root) if index.is_file() else None
    return level_text.GradeScale(tuple(yaml_list(course.header.get(GRADES_FIELD, ''))) if course else ())


def check_level_text(course: Course, scale: level_text.GradeScale, report: Report) -> None:
    """Passages written once per school year (« ::: niveau <classe> »), in every course: the site shows the one of the reader's year."""
    found, problems = level_text.passages(course.text, LEVEL_TEXT['opening'], LEVEL_TEXT['closing'], ZONE_MARKER)
    for finding in problems + level_text.review(found, scale, course.header.get(GRADE_FIELD), LEVEL_TEXT['lowest_offset']):
        report.error(finding.code, course.name, finding.line, finding.message)


def check_exercise_levels(course: Course, report: Report) -> None:
    """Seven exercises of difficulty 1 to 5 (asked by Timmy, 2026-12-14), in the enrolled courses."""
    if not in_folders(course.name, EXERCISE_LEVEL_FOLDERS):
        return
    for finding in exercise_levels.review(course.text, EXERCISE_LEVELS):
        report.error(finding.code, course.name, finding.line, finding.message)


def check_reworked_traps(course: Course, report: Report) -> None:
    """The traps in a reworked course outside the maths model (design, computing, management; asked by Timmy, 2026-12-18)."""
    name = Path(course.name).as_posix()
    if not course_traps.is_enrolled(name, COURSE_TRAPS):
        return
    section = course_traps.traps_section(course.text, SECTION['traps'])
    line = section[0][0] if section else 1
    for finding in course_traps.review(trap_names(section), COURSE_TRAPS):
        report.error(finding.code, course.name, line, finding.message)


def check_course_welcome(course: Course, report: Report) -> None:
    """The aims, the path and the final questions of a reworked course (asked by Timmy, 2026-12-19)."""
    if not course_welcome.is_enrolled(Path(course.name).as_posix(), COURSE_WELCOME):
        return
    for finding in course_welcome.review(course.text, COURSE_WELCOME):
        report.error(finding.code, course.name, finding.line, finding.message)


def check_course_revision(course: Course, scale: level_text.GradeScale, report: Report) -> None:
    """The rules of the rework of the published courses (tools/course_revision/; asked by Timmy, 2026-12-18)."""
    page = course_revision.CoursePage(
        name=Path(course.name).as_posix(),
        title=course.header.get(FIELDS['title'], ''),
        grade=course.header.get(GRADE_FIELD, ''),
        tags=tuple(yaml_list(course.header.get(FIELDS['tags'], ''))),
        lines=tuple(course.text),
        diagrams=sum(block.language == 'mermaid' for block in course.blocks),
        height=len(course.path.read_text(encoding='utf-8').splitlines()),
    )
    for finding in course_revision.review(page, scale.names, COURSE_REVISION):
        report.error(finding.code, course.name, finding.line, finding.message)


def check_course_size(course: Course, report: Report) -> None:
    """A course weighs 100 Ko at most (asked by Timmy, 2026-12-17 and 2026-12-19): an error in course_size.folders, a warning elsewhere."""
    for finding in course_size.review(course.name, course.path.stat().st_size, COURSE_SIZE):
        add = report.error if finding.blocking else report.warning
        add(finding.code, course.name, 1, finding.message)


def check_course_ids(root: Path, report: Report) -> None:
    """Every course has its catalogue id, in the shared format, never used twice (asked by Timmy, 2026-12-16)."""
    entries = []
    for path in sorted(root.rglob('*.md')):
        relative = path.relative_to(root)
        if not is_course_file(relative):
            continue
        course = read_course(path, root)
        if course is not None:
            entries.append(course_ids.CourseEntry(relative.as_posix(), course.header.get(COURSE_IDS.field)))
    for finding in course_ids.review(entries, COURSE_IDS):
        report.error(finding.code, finding.file, 1, finding.message)


def check_grade(course: Course, grades: set[str], report: Report) -> None:
    grade = course.header.get(GRADE_FIELD)
    if grade and grade_key(grade) not in grades:
        report.error('classe-inconnue', course.name, 1, f'classe « {grade} » absente du champ « {GRADES_FIELD} » de {ROOT_INDEX}')


def check_deep_sections(course: Course, report: Report) -> None:
    """A folded section is titled « ## Approfondissement : <titre> »."""
    for number, line in course.text:
        if line.startswith('#') and line.lstrip('#').strip().startswith(DEEP_SECTION_PREFIX) and not DEEP_SECTION_TITLE.match(line):
            report.error('approfondissement-titre', course.name, number, f'écrire « ## {DEEP_SECTION_PREFIX} : <titre> » (ou ###)')


def check_glossary(root: Path, grades: set[str], report: Report) -> None:
    """The shared glossary: one « ## Mot » per entry, then « - clé : valeur » lines."""
    path = root / GLOSSARY_FILE
    if not path.is_file():
        return
    name = GLOSSARY_FILE
    owner_of_form: dict[str, str] = {}
    entry: dict | None = None

    def close() -> None:
        if entry is None:
            return
        term, line = entry['term'], entry['line']
        if not entry['learned'] and not entry['learned_unknown']:
            report.error('glossaire-apprise', name, line, f'« {term} » : ligne « {GLOSSARY_KEYS["learned_at"]} : <classe> » absente')
        if not entry['definitions']:
            report.error('glossaire-definition', name, line, f'« {term} » : aucune définition « - <classe> : <texte> »')
        if not entry['source']:
            report.error('glossaire-source', name, line, f'« {term} » : ligne « {GLOSSARY_KEYS["source"]} : <norme> » absente')
        if not entry['link']:
            report.error('glossaire-lien', name, line, f'« {term} » : ligne « {GLOSSARY_KEYS["link"]} : <adresse https de la norme> » absente')
        for form in entry['forms'] or [term]:
            key = strip_accents(form)
            if key in owner_of_form:
                report.error('glossaire-doublon', name, line, f'« {form} » est déjà une forme de « {owner_of_form[key]} »')
            else:
                owner_of_form[key] = term

    for number, raw in enumerate(path.read_text(encoding='utf-8').split('\n'), start=1):
        title = GLOSSARY_TITLE.match(raw)
        if title:
            close()
            entry = {'term': title.group(1), 'line': number, 'forms': [], 'learned': False, 'learned_unknown': False, 'definitions': 0, 'source': False, 'link': False}
            continue
        if entry is None or not raw.strip():
            continue
        keyed = GLOSSARY_KEY_LINE.match(raw)
        if not keyed:
            if GLOSSARY_LIST_LINE.match(raw):
                report.error('glossaire-ligne', name, number, 'ligne de liste sans « clé : valeur »')
            continue
        key, value = keyed.group(1), keyed.group(2)
        if strip_accents(key) == strip_accents(GLOSSARY_KEYS['forms']):
            entry['forms'] = [f.strip() for f in value.split(',') if f.strip()]
        elif strip_accents(key) == strip_accents(GLOSSARY_KEYS['source']):
            entry['source'] = True
        elif strip_accents(key) == strip_accents(GLOSSARY_KEYS['link']):
            entry['link'] = True
            if not GLOSSARY_LINK.match(value.strip()):
                report.error('glossaire-lien', name, number, f'« {value} » : le lien doit être une adresse https')
        elif strip_accents(key) == strip_accents(GLOSSARY_KEYS['learned_at']):
            if grade_key(value) in grades:
                entry['learned'] = True
            else:
                entry['learned_unknown'] = True
                report.error('glossaire-classe', name, number, f'classe « {value} » absente du champ « {GRADES_FIELD} » de {ROOT_INDEX}')
        elif grade_key(key) in grades:
            entry['definitions'] += 1
        else:
            report.error('glossaire-classe', name, number, f'« {key} » n\'est ni une classe de {ROOT_INDEX} ni une clé du glossaire')
    close()


# --- Career profiles -------------------------------------------------------------


PROMPT_RULES = load_prompt_rules(RULES['prompts'])


def check_prompts(root: Path, report: Report) -> None:
    """The prompt library (prompts.md): its groups, and every prompt of the repository listed once."""
    path = root / PROMPT_RULES.file
    if not path.is_file():
        return
    library, findings = read_library(path.read_text(encoding='utf-8'), PROMPT_RULES)
    files = repository_files(root)
    findings += review_prompts(library, files, expected_prompts(files, PROMPT_RULES))
    for finding in findings:
        report.error(finding.code, PROMPT_RULES.file, finding.line, finding.message)


def check_careers(root: Path, grades: set[str], report: Report) -> None:
    """The career profiles: « ## Genre : Nom » entries, then « - clé : valeur » lines."""
    path = root / CAREERS_FILE
    if not path.is_file():
        return
    name = CAREERS_FILE
    kind_by_word = {strip_accents(word): kind for kind, word in CAREER_KINDS.items()}
    key_by_word = {strip_accents(word): key for key, word in CAREER_KEYS.items()}
    seen: set[tuple[str, str]] = set()
    entry: dict | None = None

    def close() -> None:
        if entry is None or entry['kind'] is None:
            return
        label = f'« {CAREER_KINDS[entry["kind"]]} : {entry["name"]} »'
        for key in CAREER_REQUIRED.get(entry['kind'], []):
            if key not in entry['keys']:
                report.error(f'metier-{CAREER_KEYS[key]}', name, entry['line'], f'{label} : ligne « {CAREER_KEYS[key]} : … » absente')
        if entry['kind'] in CAREER_NEEDS_COURSE and not ({'course', 'upcoming'} & entry['keys']):
            report.error('metier-vide', name, entry['line'], f'{label} : aucun « {CAREER_KEYS["course"]} » ni « {CAREER_KEYS["upcoming"]} »')

    for number, raw in enumerate(path.read_text(encoding='utf-8').split('\n'), start=1):
        if raw.startswith('## '):
            close()
            title = CAREER_TITLE.match(raw)
            kind = kind_by_word.get(strip_accents(title.group(1))) if title else None
            entry = {'kind': kind, 'name': title.group(2) if title else raw[3:].strip(), 'line': number, 'keys': set()}
            if kind is None:
                words = ', '.join(CAREER_KINDS.values())
                report.error('metier-genre', name, number, f'titre « ## <genre> : <nom> » attendu, genre parmi : {words}')
                continue
            identity = (kind, strip_accents(entry['name']))
            if identity in seen:
                report.error('metier-doublon', name, number, f'« {raw[3:].strip()} » est déjà écrit plus haut')
            seen.add(identity)
            continue
        if entry is None or entry['kind'] is None or not raw.strip():
            continue
        keyed = GLOSSARY_KEY_LINE.match(raw)
        if not keyed:
            if GLOSSARY_LIST_LINE.match(raw):
                report.error('metier-ligne', name, number, 'ligne de liste sans « clé : valeur »')
            continue
        key = key_by_word.get(strip_accents(keyed.group(1)))
        value = keyed.group(2)
        if key not in CAREER_KEYS_BY_KIND[entry['kind']]:
            allowed = ', '.join(CAREER_KEYS[k] for k in CAREER_KEYS_BY_KIND[entry['kind']])
            report.error('metier-cle', name, number, f'clé « {keyed.group(1)} » inconnue ici ; clés possibles : {allowed}')
            continue
        entry['keys'].add(key)
        if key == 'target_grade' and grade_key(value) not in grades:
            report.error('metier-classe', name, number, f'classe « {value} » absente du champ « {GRADES_FIELD} » de {ROOT_INDEX}')
        elif key == 'course':
            link = TEXT_LINK.fullmatch(value)
            target = (root / link.group(2)) if link else None
            if target is None or EXTERNAL_TARGET.match(link.group(2)) or not target.is_file():
                report.error('metier-cours', name, number, f'« {value} » : un lien « [titre](chemin/du/cours.md) » vers un cours existant est attendu')
    close()


def career_entries(root: Path) -> tuple[set[str], set[str]]:
    """The names of the careers of metiers.md, and the courses its lines name."""
    names: set[str] = set()
    courses: set[str] = set()
    for raw in (root / CAREERS_FILE).read_text(encoding='utf-8').split('\n'):
        if title := CAREER_TITLE.match(raw):
            names.add(title.group(2))
        elif (keyed := GLOSSARY_KEY_LINE.match(raw)) and strip_accents(keyed.group(1)) == strip_accents(CAREER_KEYS['course']):
            courses |= {target for _text, target in TEXT_LINK.findall(keyed.group(2))}
    return names, courses


def prerequisite_pages(course: Course, root: Path) -> tuple[str, ...]:
    """The pages the « Vient de » line of the course links to, written from the root."""
    line = next((m.group(1) for _n, text in course.text if (m := PREREQUISITES.search(text))), '')
    folder = course.path.parent.relative_to(root).as_posix()
    return tuple(posixpath.normpath(posixpath.join(folder, target.split('#')[0]))
                 for _text, target in TEXT_LINK.findall(line) if not EXTERNAL_TARGET.match(target))


def check_course_careers(root: Path, report: Report) -> None:
    """Every course serves a career of metiers.md, and declares only known ones (asked by Timmy, 2026-12-20)."""
    if not (root / CAREERS_FILE).is_file():
        return
    names, named = career_entries(root)
    pages = []
    for path in sorted(root.rglob('*.md')):
        relative = path.relative_to(root)
        course = read_course(path, root) if is_course_file(relative) else None
        if course is not None:
            declared = tuple(yaml_list(course.header.get(CAREER_MEMBERSHIP.field, '')))
            pages.append(career_membership.CourseCareers(relative.as_posix(), declared, prerequisite_pages(course, root)))
    for finding in career_membership.review(pages, named, names, CAREER_MEMBERSHIP, strip_accents):
        add = report.error if finding.blocking else report.warning
        add(finding.code, finding.file, 1, finding.message)


# --- Writing guide (courses rewritten to the official curricula) ----------------


def in_folders(name: str, folders: list[str]) -> bool:
    """The course lies in one of the folders (a subject or a chapter: « physique », « mathematiques/fil-3-… »).

    A path page or a tips sheet is another kind of document: the rules of a course never apply to it.
    """
    path = Path(name).as_posix()
    return is_course(path) and any(path == folder or path.startswith(folder.rstrip('/') + '/') for folder in folders)


def without_targets(line: str) -> str:
    """The line without inline code, link targets and web addresses."""
    return URL.sub('', LINK_TARGET.sub(']', INLINE_CODE.sub('', line)))


def without_formulas(line: str) -> str:
    return re.sub(r'\$\$.+?\$\$|\$[^$]+\$', '', line.replace('\\$', ''))


def check_writing(course: Course, report: Report, formulas: bool) -> None:
    """Rules of guide-redaction/README.md: official programme, vocabulary, French number and unit writing.

    formulas: also look for decimal points in the formulas (the maths chapters
    already have their own rule, « maths-virgule »).
    """
    name = course.name
    check_programme_line(course, report)
    for number, line in course.text:
        text = without_targets(line)
        grade = course.header.get(GRADE_FIELD, '')
        for pattern, official, grades in VOCABULARY:
            if (not grades or grade in grades) and (m := pattern.search(QUOTED.sub('', text))):
                report.error('vocabulaire', name, number, f'« {m.group(0)} » : écrire « {official} » (voir le guide de rédaction)')
        prose = without_formulas(text)
        if m := DECIMAL_POINT.search(prose):
            report.error('virgule-decimale', name, number, f'« {m.group(0)} » : en français, la virgule sépare les décimales ({m.group(0).replace(".", ",")})')
        for formula in maths_pieces(line) if formulas else []:
            if m := DECIMAL_POINT.search(formula):
                report.error('virgule-decimale', name, number, f'« {m.group(0)} » dans une formule : écrire {m.group(0).replace(".", "{,}")}')
        if m := UNIT_GLUED.search(prose):
            report.error('unite-espace', name, number, f'« {m.group(0)} » : une espace sépare le nombre de son unité')
    check_demonstration_conclusions(course, report)
    if in_folders(course.name, REASONING_FOLDERS):
        check_demonstration_reasoning(course, report)
    if in_folders(course.name, FUNCTION_DEMONSTRATION_FOLDERS):
        check_function_demonstrations(course, report)


def check_function_demonstrations(course: Course, report: Report) -> None:
    """A demonstration on a function is detailed step by step: a « :::: calcul » block with steps [3] and [4]."""
    levels = ' et '.join(f'[{rank}] {DETAIL_LEVELS[rank]}' for rank in sorted(function_demonstrations.REQUIRED_LEVELS))
    for line in function_demonstrations.undetailed('\n'.join(course.lines)):
        report.error('demo-fonction', course.name, line, f'démonstration sur une fonction sans détail pas à pas : y écrire chaque transformation dans un bloc « {CALCULATION_OPENING} » avec des étapes {levels} (guide § 4 ter)')


def word_count(text: str) -> int:
    """Words of a prose text: a formula $…$ and a link count as what they show, one word for a formula."""
    text = re.sub(r'\$[^$]+\$', 'F', text.replace('\\$', ''))
    return len(LINK_TARGET.sub(']', text).replace('[', '').replace(']', '').split())


def prose_units(course: Course) -> list[tuple[int, int, str]]:
    """Paragraphs and list items of the body, with their first line and indentation, display formulas left out."""
    units: list[tuple[int, int, str]] = []
    in_display = False
    current: list | None = None
    for number, line in course.text:
        stripped = line.strip()
        if stripped.startswith('$$') or in_display:
            if stripped.startswith('$$') and not (len(stripped) > 2 and stripped.endswith('$$')):
                in_display = not in_display
            elif in_display and stripped.endswith('$$'):
                in_display = False
            current = None
            continue
        if stripped in ('', '>') or stripped.startswith(NOT_PROSE):
            current = None
            continue
        indent = len(line) - len(line.lstrip())
        if current is None or LIST_ITEM.match(stripped) or stripped.startswith('>') != current[3]:
            current = [number, indent, stripped, stripped.startswith('>')]
            units.append(current)
        else:
            current[2] += ' ' + stripped.lstrip('> ')
    return [(n, i, t) for n, i, t, _q in units]


def check_explanations(course: Course, report: Report) -> None:
    """Guide § 4: a result is explained by a marker alone on its line and short labelled items, never a block of text."""
    units = prose_units(course)
    headings = [number for number, line in course.text if line.startswith('#')]
    explained: set[int] = set()
    for k, (number, indent, text) in enumerate(units):
        if not MARKER_START.match(text):
            continue
        explained.add(k)
        marker = text if text in EXPLANATION_MARKERS else None
        if marker is None:
            report.error('explication', course.name, number, f'« {text[:40]}… » : le marqueur ({" ; ".join(EXPLANATION_MARKERS)}) est seul sur sa ligne, suivi d\'une liste de puces étiquetées')
            continue
        items = []
        end = course.text[-1][0] + 1 if course.text else number
        for j in range(k + 1, len(units)):
            n2, indent2, text2 = units[j]
            closed = any(units[j - 1][0] < h < n2 for h in headings)
            if closed or indent2 < indent or (indent2 == indent and not text2.startswith('- ')):
                end = n2
                break
            if indent2 == indent:
                items.append((n2, text2))
                explained.add(j)
        check_explanation_items(course, report, number, marker, items)
        check_literal_calculation(course, report, items, end)
    limit = EXPLANATION['paragraph_max_words']
    for k, (number, _indent, text) in enumerate(units):
        if k in explained or text.startswith(tuple(EXPLANATION['header_quotes'])):
            continue
        body = LIST_ITEM.sub('', text.lstrip('> '))
        if (words := word_count(body)) > limit:
            report.error('paragraphe-long', course.name, number, f'paragraphe de {words} mots (au plus {limit}) : le découper en étapes courtes ou en liste étiquetée')


def check_justified_steps(course: Course, report: Report) -> None:
    """In a demonstration, one transformation per display formula, each announced by a short sentence; no implication arrow."""
    inside, previous_display, sentence_since = False, False, True
    for number, line in course.text:
        stripped = line.strip()
        if stripped.startswith(DEMONSTRATION_OPENING):
            inside, previous_display, sentence_since = True, False, True
            continue
        if not inside:
            continue
        if stripped == DEMONSTRATION_CLOSING:
            inside = False
        elif stripped.startswith('$$'):
            if any(arrow in stripped for arrow in STEPS['implications']):
                report.error('etape-justifiee', course.name, number, 'flèche d\'implication dans un calcul : écrire chaque transformation sur sa ligne, annoncée par une courte phrase (« on ajoute … aux deux membres »)')
            if previous_display and not sentence_since:
                report.error('etape-justifiee', course.name, number, 'deux formules se suivent sans phrase : dire en une courte phrase ce que fait cette étape')
            previous_display, sentence_since = True, False
        elif stripped:
            sentence_since = True


def has_literal_calculation(text: str) -> bool:
    """True when the text holds a formula that states a relation (a calculation written with symbols)."""
    return any(relation in (m.group(1) or m.group(2)) for m in FORMULA.finditer(text) for relation in LITERAL['relations'])


def check_literal_calculation(course: Course, report: Report, items: list[tuple[int, str]], end: int) -> None:
    """« Méthode » and « Résultat » items write the calculation with symbols, inline or in a display formula below them."""
    starts = [n for n, _text in items] + [end]
    for (n, text), stop in zip(items, starts[1:]):
        if not (m := LABEL.match(text)) or m.group(1) not in LITERAL['labels']:
            continue
        lines = '\n'.join(line for number, line in course.text if n <= number < stop)
        if not has_literal_calculation(lines):
            report.error('calcul-litteral', course.name, n, f'« {m.group(1)} » : écrire le calcul littéral avec les symboles (formule $…$ avec =, ≈, <…), pas en phrases')


def check_explanation_items(course: Course, report: Report, number: int, marker: str, items: list[tuple[int, str]]) -> None:
    rule = EXPLANATION_MARKERS[marker]
    if not items:
        report.error('explication', course.name, number, f'« {marker} » doit être suivi d\'une liste de puces « - **Étiquette.** … »')
        return
    labels = []
    for n, text in items:
        if not (m := LABEL.match(text)):
            report.error('explication', course.name, n, f'puce sans étiquette en gras finie par un point (« - **Données.** … ») : « {text[:40]}… »')
            continue
        labels.append(m.group(1))
        limit = EXPLANATION['item_max_words']
        if (words := word_count(text[2:])) > limit:
            report.error('explication', course.name, n, f'puce de {words} mots (au plus {limit}) : la découper')
    if allowed := rule.get('labels'):
        ranks = [allowed.index(label) if label in allowed else -1 for label in labels]
        missing = [label for label in rule.get('required', []) if label not in labels]
        if -1 in ranks or ranks != sorted(ranks) or missing:
            report.error('explication', course.name, number, f'« {marker} » : étiquettes {" → ".join(allowed)} dans cet ordre, au moins {", ".join(rule.get("required", []))} ; trouvé {labels}')
    if (last := rule.get('last')) and labels and labels[-1] != last:
        report.error('explication', course.name, number, f'« {marker} » : la dernière puce est « **{last}.** »')


def check_programme_line(course: Course, report: Report) -> None:
    """Under the chapter line, « > **Programme officiel** · <programme of the course's grade> · <part of it> »."""
    grade = course.header.get(GRADE_FIELD, '')
    allowed = PROGRAMMES_BY_GRADE.get(grade, [])
    head = []
    for number, line in course.text:
        if line.startswith('# '):
            break
        if line.startswith(PROGRAMME_MARKER):
            head.append((number, line))
    if not head:
        report.error('programme', course.name, course.header_end, f'ligne « {PROGRAMME_MARKER} · … » absente sous la ligne du fil rouge')
        return
    number, line = head[0]
    if not any(label in line for label in allowed):
        choices = ' ; '.join(f'« {label} »' for label in allowed) or 'aucun programme connu pour cette classe'
        report.error('programme', course.name, number, f'le programme cité n\'est pas celui de la classe « {grade} » : {choices}')


def check_demonstration_conclusions(course: Course, report: Report) -> None:
    """Each demonstration ends, like a written answer, with a « **Conclusion.** » line."""
    opened, concluded = None, False
    for number, line in course.text:
        stripped = line.strip()
        if stripped.startswith(DEMONSTRATION_OPENING):
            opened, concluded = number, False
        elif opened is not None and stripped == DEMONSTRATION_CLOSING:
            if not concluded:
                report.error('demonstration', course.name, opened, f'la démonstration doit finir par une ligne « {CONCLUSION} … »')
            opened = None
        elif opened is not None and stripped.startswith(CONCLUSION):
            concluded = True


def check_demonstration_reasoning(course: Course, report: Report) -> None:
    """Each demonstration names its kind of reasoning: « **Raisonnement.** <kind> … » (kinds of the Acadomia page)."""
    opened, kind = None, None
    for number, line in course.text:
        stripped = line.strip()
        if stripped.startswith(DEMONSTRATION_OPENING):
            opened, kind = number, None
        elif opened is not None and stripped == DEMONSTRATION_CLOSING:
            if kind is None:
                report.error('raisonnement', course.name, opened, f'la démonstration doit nommer son raisonnement : « {REASONING_MARKER} {REASONING_KINDS[0]} … »')
            opened = None
        elif opened is not None and stripped.startswith(REASONING_MARKER):
            kind = stripped[len(REASONING_MARKER):].strip()
            if not any(kind.lower().startswith(known.lower()) for known in REASONING_KINDS):
                choices = ' ; '.join(f'« {known} »' for known in REASONING_KINDS)
                report.error('raisonnement', course.name, number, f'raisonnement inconnu « {kind} » : {choices}')


# --- Python blocks (tools/check_python.py) ------------------------------------


def check_python_blocks(course: Course, report: Report) -> None:
    """Every ```python run block runs in the visitor's browser: run it, and compare it with the conclusion above it."""
    marker = check_python.RULES['marker']
    previous_end = 0
    for block in course.blocks:
        if course.lines[block.start - 1].strip() != marker:
            continue
        code = textwrap.dedent('\n'.join(block.lines)) + '\n'
        findings = check_python.check_code(code)
        for f in findings:
            add = report.error if f.severity == ERROR else report.warning
            add(f.code, course.name, block.start + f.line, f.message)
        conclusion = last_conclusion(course, previous_end, block.start)
        if conclusion and not findings:
            output = check_python.run(code, check_python.RULES['hash_seeds'][0]).output
            if not check_python.agrees(conclusion, output):
                report.warning('python-concordance', course.name, block.start, 'aucune valeur de la conclusion ci-dessus n\'est retrouvée dans la sortie du bloc')
        previous_end = block.start + len(block.lines) + 1


def last_conclusion(course: Course, start: int, end: int) -> str:
    """The text of the last « **Conclusion.** » between two lines, up to the end of its demonstration or its « **Source.** » line."""
    marker = check_python.RULES['conclusion']
    found: list[str] = []
    for number, line in course.text:
        if not start < number < end:
            continue
        stripped = line.strip()
        if stripped.startswith(marker):
            found = [stripped]
        elif found and (stripped == DEMONSTRATION_CLOSING or stripped.startswith(PROOF_SOURCE_MARKER)):
            break
        elif found:
            found.append(stripped)
    return '\n'.join(found)
# --- Official sources: cited programmes, links to official texts, fresh registry --


def today() -> date:
    """Today's date, for the official sources (frozen by the tests)."""
    return date.today()


def check_official_sources(course: Course, report: Report) -> None:
    """The programme cited must be a registered official text that applies today; links to official texts go to official sites."""
    check = CitationCheck(SOURCES, PROGRAMME_MARKER, OFFICIAL_MARKERS)
    for finding in check.findings(course.text, today()):
        report.error(finding.code, course.name, finding.line, finding.message)


def check_tracks(course: Course, report: Report) -> None:
    """The tracks (filières) of the course: known, with the course's grade, each one's programme cited; required in some folders."""
    value = course.header.get(TRACK_FIELD)
    if value is None:
        if in_folders(course.name, TRACK_FOLDERS):
            report.error('filiere-absente', course.name, 2, f'champ « {TRACK_FIELD} » absent : liste des filières du cours ({", ".join(TRACKS.names())})')
        return
    line = next((line for _n, line in course.text if line.startswith(PROGRAMME_MARKER)), None)
    for finding in TRACKS.review(yaml_list(value), course.header.get(GRADE_FIELD, ''), line):
        report.error(finding.code, course.name, 2, finding.message)


def track_progression_section(root: Path, page: dict) -> str:
    """The generated section of a progression page: the courses of its folders, listed in each of their tracks."""
    cards = []
    for path in sorted(p for folder in page['folders'] for p in (root / folder).rglob('*.md')):
        relative = path.relative_to(root)
        course = read_course(path, root) if is_course_file(relative) else None
        if course is None or TRACK_FIELD not in course.header:
            continue
        tracks = tuple(dict.fromkeys(yaml_list(course.header[TRACK_FIELD])))
        cards.append(CourseCard(relative.as_posix(), course.header.get('titre', ''), course.header.get(GRADE_FIELD, ''), tracks))
    groups = progression_by_track(TRACKS, cards)
    body = render_progression(TRACKS, groups, page['page'], tuple(TRACK_PROGRESSION['columns']))
    return f"{TRACK_PROGRESSION['section']}\n\n{body}"


def replace_progression_section(text: str, section: str) -> str | None:
    """The page with its generated section replaced (up to the next « # » heading); None when the page has no such section."""
    heading = TRACK_PROGRESSION['section']
    lines = text.split('\n')
    if heading not in lines:
        return None
    start = lines.index(heading)
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith('# ')), len(lines))
    tail = '\n'.join(lines[end:])
    return '\n'.join(lines[:start]) + '\n' + section + ('\n' + tail if tail else '')


def check_track_progressions(root: Path, report: Report) -> None:
    """Each progression page by track lists, in its generated section, every course of its folders in each of its tracks."""
    for page in TRACK_PAGES:
        path = root / page['page']
        if not path.exists():
            report.error('filiere-progression', page['page'], 1, 'page de progression par filière absente : la créer, puis python3 tools/track_progression.py')
            continue
        text = path.read_text(encoding='utf-8')
        expected = replace_progression_section(text, track_progression_section(root, page))
        if expected is None:
            report.error('filiere-progression', page['page'], 1, f'partie « {TRACK_PROGRESSION["section"]} » absente')
        elif expected != text:
            report.error('filiere-progression', page['page'], 1, 'page pas à jour avec les filières des cours : lancer python3 tools/track_progression.py')


def check_sources_registry(report: Report) -> None:
    """The registry of official sources keeps its invariants and is re-verified in time."""
    for message in SOURCES.problems(today()):
        report.error('source-registre', f'tools/{SOURCES_FILE}', 1, message)
    for message in TRACKS.problems({text.citation for text in SOURCES.texts}):
        report.error('filiere-registre', 'tools/format-rules.json', 1, message)


# --- AI agents: registry and journal of passes ----------------------------------


def agent(agent_id: str) -> dict:
    """The registry entry of an agent; ValueError when the registry does not know it."""
    for entry in REGISTRY['agents']:
        if entry['id'] == agent_id:
            return entry
    raise ValueError(f'agent inconnu du registre : « {agent_id} »')


def agent_folders(entry: dict) -> list[str]:
    """The folders where every course must have had all the passes of the agent (none while the agent is not in service)."""
    if not entry.get('active', True):
        return []
    lists = {'writing': WRITING_FOLDERS, 'demonstrations': DEMONSTRATION_FOLDERS, 'humanizer': HUMANIZER_FOLDERS, 'french_text': FRENCH_TEXT_FOLDERS, 'figures': FIGURE_FOLDERS}
    return lists.get(entry.get('folders_from') or '', [])


def fingerprint(path: Path) -> str:
    """A short fingerprint of a course's text: it changes as soon as the course changes (classification fields of the header excepted)."""
    return content_fingerprint(path.read_bytes())


def content_fingerprint(content: bytes) -> str:
    """The short fingerprint of a course's content (classification fields of the header excepted)."""
    return hashlib.sha256(without_ignored_fields(content)).hexdigest()[:FINGERPRINT_LENGTH]


def same_line_ends(content: bytes) -> bytes:
    """The content with the line ends git records (« \\n »), whatever the system wrote."""
    return content.replace(b'\r\n', b'\n')


def without_ignored_fields(content: bytes) -> bytes:
    """The course without the header lines of FINGERPRINT_IGNORED_FIELDS and the lines of FINGERPRINT_IGNORED_LINES (a course without them is unchanged).

    The line ends count as « \\n » on every system, so a pass made on Windows is found again elsewhere.
    """
    lines = same_line_ends(content).split(b'\n')
    has_header = bool(lines) and lines[0].strip() == b'---'
    end = next((i for i, line in enumerate(lines[1:], 1) if line.strip() == b'---'), 0) if has_header else 0
    prefixes = tuple(f'{field}:'.encode() for field in FINGERPRINT_IGNORED_FIELDS)
    kept = [
        line for i, line in enumerate(lines)
        if not (0 < i < end and line.startswith(prefixes)) and not FINGERPRINT_IGNORED_LINES.match(line.strip())
    ]
    return b'\n'.join(kept)


def course_drawings(root: Path, name: str) -> list[tuple[str, Path]]:
    """The drawings of a course, each with the text the course gives it (its alternative text), in reading order."""
    path = root / name
    found: list[tuple[str, Path]] = []
    for alt, target in SVG_FIGURE.findall(path.read_text(encoding='utf-8')):
        drawing = (path.parent / target).resolve()
        if drawing.is_file():
            found.append((alt, drawing))
    return found


def drawings_fingerprint(root: Path, name: str) -> str:
    """A short fingerprint of a course and of its drawings: it changes as soon as the text or one drawing changes.

    The drawings are sorted by the characters of their path: Windows ignores the case when it compares two paths.
    """
    digest = hashlib.sha256(without_ignored_fields((root / name).read_bytes()))
    for drawing in sorted({path for _, path in course_drawings(root, name)}, key=lambda path: path.parts):
        digest.update(same_line_ends(drawing.read_bytes()))
    return digest.hexdigest()[:FINGERPRINT_LENGTH]


def drawing_typos(text: str) -> list[str]:
    """The typos of a drawing's text: vocabulary of the writing guide, decimal point, French usage."""
    found = []
    for pattern, official, grades in VOCABULARY:
        if not grades and (m := pattern.search(text)):
            found.append(f'« {m.group(0)} » : écrire « {official} »')
    if m := DECIMAL_POINT.search(text):
        found.append(f'« {m.group(0)} » : écrire {m.group(0).replace(".", ",")}')
    found += [f.message for f in french_usage.review([(1, text)])]
    return found


def check_figures(root: Path, name: str, report: Report, read: set[Path]) -> None:
    """The drawings agent's automatic reading of each drawing of the course (tools/figure_reading/)."""
    for alt, drawing in course_drawings(root, name):
        if drawing in read:
            continue
        read.add(drawing)
        try:
            figure = figure_reading.read_drawing(drawing)
        except ValueError:
            continue  # reported by check_svg (svg-invalide)
        label = drawing.relative_to(root.resolve()).as_posix()
        for finding in figure_reading.review(figure, alt, FIGURE_RULES, drawing_typos):
            if finding.severity == figure_reading.ERROR:
                report.error(finding.code, label, 1, finding.message)
            else:
                report.warning(finding.code, label, 1, finding.message)


def check_registry(registry: dict) -> list[str]:
    """The problems of the agents' registry: missing fields, no sources, no distribution, origin, nationality or MCP stack, passes below 1."""
    problems = []
    for entry in registry.get('agents', []):
        label = entry.get('id', '?')
        missing = [field for field in AGENT_FIELDS if field not in entry]
        if missing:
            problems.append(f'agent « {label} » : champs absents : {", ".join(missing)}')
            continue
        if not entry['sources']:
            problems.append(f'agent « {label} » : aucune source pour sa fonction')
        problems += [f'agent « {label} » : distribution sans « {key} » (modèle et éditeur)' for key in DISTRIBUTION_FIELDS if not str(entry['distribution'].get(key, '')).strip()]
        problems += [f'agent « {label} » : origine sans « {key} »' for key in ORIGIN_FIELDS if not str(entry['origin'].get(key, '')).strip()]
        if not str(entry['nationality']).strip():
            problems.append(f'agent « {label} » : nationalité absente')
        if not entry['mcp_stack']:
            problems.append(f'agent « {label} » : pile MCP vide')
        problems += [f'agent « {label} » : serveur MCP sans « {key} »' for server in entry['mcp_stack'] for key in MCP_FIELDS if not str(server.get(key, '')).strip()]
        if not isinstance(entry['passes'], int) or entry['passes'] < 1:
            problems.append(f'agent « {label} » : nombre de passes invalide ({entry["passes"]})')
        if len(entry['focus']) < entry['passes']:
            problems.append(f'agent « {label} » : chaque passe doit avoir son objet (« focus »)')
        if 'subjects' in entry:
            problems += specialist_problems(label, entry)
    return problems


def specialist_problems(label: str, entry: dict) -> list[str]:
    """A specialist names its folders as a list of paths, and stays out of the chain of passes (no « folders_from »)."""
    subjects = entry['subjects']
    if not isinstance(subjects, list) or not subjects:
        return [f'agent « {label} » : « subjects » doit être une liste de dossiers']
    problems = [f'agent « {label} » : dossier de spécialité invalide « {s} »'
                for s in subjects if not isinstance(s, str) or not s.strip() or s.endswith('/')]
    if entry.get('folders_from'):
        problems.append(f'agent « {label} » : un spécialiste n\'a pas de passes obligatoires (« folders_from » vide)')
    return problems


def check_agents(root: Path, courses: set[str], report: Report) -> None:
    """Each course of an agent's folders has all the agent's passes, the last one made on its current text."""
    registry_name = f'tools/{AGENTS["registry"]}'
    for message in check_registry(REGISTRY):
        report.error('agents', registry_name, 1, message)
    known = {entry['id']: entry for entry in REGISTRY['agents']}
    path = root / JOURNAL_FILE
    journal: dict = {'courses': {}}
    if path.is_file():
        try:
            journal = json.loads(path.read_text(encoding='utf-8'))
        except json.JSONDecodeError as error:
            report.error('agents', JOURNAL_FILE, error.lineno, f'journal des agents illisible : {error.msg}')
            journal = {'courses': {}}
    entries_by_course = journal.get('courses', {})
    for name, entries in sorted(entries_by_course.items()):
        if name not in courses:
            report.error('agents', JOURNAL_FILE, 1, f'le journal parle d\'un cours qui n\'existe pas : {name}')
        for entry in entries:
            if entry.get('agent') not in known:
                report.error('agents', JOURNAL_FILE, 1, f'{name} : agent absent du registre « {entry.get("agent")} »')
    for agent_id, entry in known.items():
        treated = sorted(c for c in courses if in_folders(c, agent_folders(entry)))
        if entry.get('watches') == WATCHES_DRAWINGS:
            treated = [c for c in treated if course_drawings(root, c)]
        for name in treated:
            check_agent_passes(root, name, entry, [e for e in entries_by_course.get(name, []) if e.get('agent') == agent_id], report, entries_by_course.get(name, []))


def check_agent_passes(root: Path, name: str, entry: dict, passes: list[dict], report: Report, journal_entries: list[dict]) -> None:
    label = entry['name']
    expected = entry['passes']
    if len(passes) < expected:
        report.error('agents', name, 1, f'{len(passes)} passe(s) de l\'{label} sur les {expected} demandées (tools/agent_pass.py)')
        return
    numbers = [p.get('pass') for p in passes]
    if numbers != list(range(1, len(passes) + 1)):
        report.error('agents', name, 1, f'passes de l\'{label} mal numérotées : {numbers}')
    for p in passes:
        if not str(p.get('findings', '')).strip():
            report.error('agents', name, 1, f'passe {p.get("pass")} de l\'{label} sans constats')
    if entry.get('watches') == WATCHES_DRAWINGS:
        if passes[-1].get('drawings') != drawings_fingerprint(root, name):
            report.error('agents', name, 1, f'cours ou dessins modifiés depuis la dernière passe de l\'{label} : faire une nouvelle passe')
    elif not vouched(root, name, entry['id'], journal_entries):
        report.error('agents', name, 1, f'cours modifié depuis la dernière passe de l\'{label} : faire une nouvelle passe')
    check_agent_order(name, entry, journal_entries, report)
    if entry.get('keeps_invariants'):
        check_kept_meaning(name, entry, journal_entries, report)


def check_agent_order(name: str, entry: dict, entries: list[dict], report: Report) -> None:
    """The agent's last series of passes comes after every pass of the agents it follows (« after »), when those passed on the course; an older series, made before a later pass of those agents, no longer counts."""
    own = [i for i, e in enumerate(entries) if e.get('agent') == entry['id']]
    first = own[-entry['passes']] if len(own) >= entry['passes'] else own[0]
    for previous in entry.get('after', []):
        last = max((i for i, e in enumerate(entries) if e.get('agent') == previous), default=-1)
        if last > first:
            report.error('agents', name, 1, f'les passes de l\'{entry["name"]} doivent venir après celles de l\'{agent(previous)["name"]}')


def is_older_series(current: dict, entry: dict, entries: list[dict]) -> bool:
    """True when the agent made a whole series of passes after this one: the older series no longer counts (same rule as in check_agent_order)."""
    own = [e for e in entries if e.get('agent') == entry['id']]
    return len(own) - entry['passes'] > next(i for i, e in enumerate(own) if e is current)


def check_kept_meaning(name: str, entry: dict, entries: list[dict], report: Report) -> None:
    """Each pass of an agent that must keep the meaning (« keeps_invariants ») left the invariants of the course as the pass before it found them."""
    for index, current in enumerate(entries):
        if current.get('agent') != entry['id']:
            continue
        before = next((e['invariants'] for e in reversed(entries[:index]) if e.get('invariants')), None)
        if index == 0 and is_older_series(current, entry, entries):
            continue
        if not current.get('invariants') or before is None:
            report.error('sens-modifie', name, 1, f'passe {current.get("pass")} de l\'{entry["name"]} : empreinte des invariants absente, avant ou après la passe (tools/agent_pass.py)')
        elif current['invariants'] != before:
            report.error('sens-modifie', name, 1, f'passe {current.get("pass")} de l\'{entry["name"]} : formules, nombres, code, liens ou titres changés (python3 tools/humanizer.py --compare)')


def check_humanized(course: Course, report: Report) -> None:
    """The humanizer's rules (tools/humanizer.py): no AI tic, no sentence too long, a varied rhythm."""
    language = course.header.get(HUMANIZER['language_field'], HUMANIZER['default_language'])
    for finding in humanizer.review(course.path.read_text(encoding='utf-8'), language):
        if finding.severity == ERROR:
            report.error(finding.code, course.name, finding.line, finding.message)
        else:
            report.warning(finding.code, course.name, finding.line, finding.message)


def check_french_text(course: Course, report: Report) -> None:
    """The French text agent's rules (tools/french_text/): French typography, spelling and usage, register, acronyms explained."""
    for finding in french_review.review(course.path.read_text(encoding='utf-8'), FRENCH_TEXT_PROFILE):
        if finding.severity == ERROR:
            report.error(finding.code, course.name, finding.line, finding.message)
        else:
            report.warning(finding.code, course.name, finding.line, finding.message)


def check_easy_read(course: Course, report: Report) -> None:
    """Easy-to-read blocks (« ::: facile »), in every course: closed, and written for readers recognised by the MDPH (accessible profile)."""
    for finding in french_review.review_easy_read(course.path.read_text(encoding='utf-8')):
        if finding.severity == ERROR:
            report.error(finding.code, course.name, finding.line, finding.message)
        else:
            report.warning(finding.code, course.name, finding.line, finding.message)


def vouched(root: Path, name: str, agent_id: str, entries: list[dict]) -> bool:
    """The current text of the course was read by the agent, or corrected after its last pass by agents allowed to amend its courses (« amends »).

    A later pass that leaves the text as it found it (same fingerprint as the pass before) only read the course: any agent may make it.
    """
    current = fingerprint(root / name)
    last = max(i for i, e in enumerate(entries) if e.get('agent') == agent_id)
    if entries[last].get('fingerprint') == current:
        return True
    later = entries[last + 1:]
    amending = {e['id'] for e in REGISTRY['agents'] if agent_id in e.get('amends', [])}
    changes = [
        entry for before, entry in zip(entries[last:], later)
        if entry.get('fingerprint') != before.get('fingerprint')
    ]
    return bool(later) and all(e.get('agent') in amending for e in changes) and later[-1].get('fingerprint') == current


def is_maths_chapter(path: Path, root: Path) -> bool:
    parts = path.relative_to(root).parts
    return len(parts) == 3 and parts[0] in MODEL_FOLDERS and parts[1].startswith(CHAPTER_PREFIX)


def is_course_file(relative: Path) -> bool:
    top = relative.parts[0]
    return not top.startswith('.') and top not in SKIPPED_FOLDERS and relative.name not in SKIPPED_FILES


def check(root: Path) -> Report:
    report = Report()
    drawings: set[Path] = set()
    grades = declared_grades(root)
    scale = grade_scale(root)
    courses: set[str] = set()
    figures_read: set[Path] = set()
    check_glossary(root, grades, report)
    check_careers(root, grades, report)
    check_prompts(root, report)
    for path in sorted(root.rglob('*.md')):
        relative = path.relative_to(root)
        if not is_course_file(relative):
            continue
        course = read_course(path, root)
        if course is None:
            report.error('en-tete-absent', str(relative), 1, 'le cours doit commencer par un en-tête « --- … --- »')
            continue
        report.courses += 1
        courses.add(relative.as_posix())
        check_common(course, report)
        check_grade(course, grades, report)
        check_deep_sections(course, report)
        check_python_blocks(course, report)
        if in_folders(course.name, WRITING_FOLDERS):
            check_writing(course, report, formulas=not is_maths_chapter(path, root))
        if in_folders(course.name, HUMANIZER_FOLDERS):
            check_humanized(course, report)
        check_official_sources(course, report)
        enrolled = in_folders(course.name, FORMULA_PROOF_FOLDERS)
        check_proof_sources(course, report, enrolled)
        if enrolled:
            check_formula_proofs(course, report)
        check_tracks(course, report)
        if in_folders(course.name, EXPLANATION_FOLDERS):
            check_explanations(course, report)
            check_justified_steps(course, report)
        if in_folders(course.name, FRENCH_TEXT_FOLDERS):
            check_french_text(course, report)
        if in_folders(course.name, FIGURE_FOLDERS):
            check_figures(root, course.name, report, figures_read)
        check_easy_read(course, report)
        check_level_text(course, scale, report)
        check_exercise_levels(course, report)
        check_course_welcome(course, report)
        if in_folders(course.name, COURSE_REVISION.folders):
            check_course_revision(course, scale, report)
        if course.header.get(COURSE_IDS.field):
            check_course_size(course, report)
        if is_maths_chapter(path, root):
            check_maths(course, report)
        else:
            check_reworked_traps(course, report)
            if relative.parts[0] in MODEL_FOLDERS:
                for block in (b for b in course.blocks if b.language == 'mermaid'):
                    check_mermaid(block, course.name, report)
        # The drawings of every course follow the same rules.
        for _n, line in course.text:
            for target in SVG_IMAGE.findall(line):
                drawing = (path.parent / target).resolve()
                if drawing.is_file():
                    drawings.add(drawing)
    for drawing in sorted(drawings):
        check_svg(drawing, drawing.relative_to(root.resolve()).as_posix(), report)
    check_sources_registry(report)
    check_course_ids(root, report)
    check_course_careers(root, report)
    check_track_progressions(root, report)
    check_agents(root, courses, report)
    return report


def render(report: Report) -> str:
    lines = []
    for p in sorted(report.problems, key=lambda p: (p.file, p.line, p.code)):
        marker = 'ERREUR' if p.severity == ERROR else 'avert.'
        lines.append(f'{p.file}:{p.line}: {marker} [{p.code}] {p.message}')
    error_count = len(report.errors)
    warning_count = len(report.problems) - error_count
    lines.append(f'{report.courses} cours et {report.drawings} dessins vérifiés : {error_count} erreur(s), {warning_count} avertissement(s).')
    return '\n'.join(lines)


def main(arguments: list[str]) -> int:
    json_output = None
    if '--json' in arguments:
        i = arguments.index('--json')
        json_output = arguments[i + 1]
        arguments = arguments[:i] + arguments[i + 2:]
    root = Path(arguments[0] if arguments else '.').resolve()
    report = check(root)
    print(render(report))
    if json_output:
        Path(json_output).write_text(json.dumps([asdict(p) for p in report.problems], ensure_ascii=False, indent=2), encoding='utf-8')
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        with open(summary, 'a', encoding='utf-8') as f:
            f.write('## Mise en forme des cours\n\n```\n' + render(report) + '\n```\n')
    return 1 if report.errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
