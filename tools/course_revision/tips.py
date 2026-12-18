"""Domain of a Tips sheet: the reflexes of a year in a subject. It is no course and has its own plan."""

from __future__ import annotations

from .domain import CoursePage, Finding, RevisionRules, TipsRules

WRONG_TIPS = 'reprise-tips'
_SECTION = '# '
_BULLET = '- '


def is_sheet(page: CoursePage, rules: RevisionRules) -> bool:
    folders = page.name.split('/')
    return rules.tips.folder in folders[:-1] and folders[-1] != rules.tips.index


def review_sheet(page: CoursePage, rules: RevisionRules) -> list[Finding]:
    tips = rules.tips
    return [Finding(WRONG_TIPS, line, message) for line, message in (*_header(page, tips), *_body(page, tips))]


def _header(page: CoursePage, tips: TipsRules) -> list[tuple[int, str]]:
    problems = []
    if not page.title.startswith(tips.title):
        problems.append((1, f'le titre commence par « {tips.title.strip()} »'))
    if page.tags[1:1 + len(tips.tags)] != tips.tags:
        problems.append((1, f'après la classe, les étiquettes sont « {", ".join(tips.tags)} »'))
    if page.diagrams != 1:
        problems.append((1, f'un seul schéma Mermaid, la méthode de la classe ; trouvé {page.diagrams}'))
    lowest, highest = tips.height
    if not lowest <= page.height <= highest:
        problems.append((1, f'une fiche a de {lowest} à {highest} lignes, trouvé {page.height}'))
    problems += [(number, f'pas de ligne « {marker} » dans une fiche') for number, text in page.lines for marker in tips.forbidden if marker in text]
    return problems


def _body(page: CoursePage, tips: TipsRules) -> list[tuple[int, str]]:
    sections: list[tuple[int, str, list[str]]] = []
    for number, text in page.lines:
        if text.startswith(_SECTION):
            sections.append((number, text.strip()[len(_SECTION):], []))
        elif sections and text.startswith(_BULLET):
            sections[-1][2].append(text.strip())
    count = len(tips.last_sections)
    if tuple(title for _n, title, _b in sections[-count:]) != tips.last_sections:
        return [(sections[-1][0] if sections else 1, f'la fiche finit par « {" », puis « ".join(tips.last_sections)} »')]
    return [problem for section in sections[:-count] for problem in _notion(section, tips)]


def _notion(section: tuple[int, str, list[str]], tips: TipsRules) -> list[tuple[int, str]]:
    line, title, bullets = section
    problems = []
    lowest, highest = tips.bullets
    if not lowest <= len(bullets) <= highest:
        problems.append((line, f'« {title} » : de {lowest} à {highest} puces, trouvé {len(bullets)}'))
    if not any(bullet.startswith(_BULLET + tips.reflex) and tips.link in bullet for bullet in bullets):
        problems.append((line, f'« {title} » : une puce « {tips.reflex} » suivie de « {tips.link}cours](lien) »'))
    if not any(bullet.startswith(_BULLET + tips.control) for bullet in bullets):
        problems.append((line, f'« {title} » : une puce « {tips.control} »'))
    return problems
