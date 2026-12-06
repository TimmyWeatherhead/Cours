"""The automatic reading of a drawing: what an image reader would stumble on."""

from __future__ import annotations

import re
from collections.abc import Callable

from .domain import ERROR, WARNING, Drawing, FigureRules, Finding

#: Finds the typos of a text (vocabulary, decimal point, usage): one message per typo.
TypoFinder = Callable[[str], list[str]]


def review(drawing: Drawing, announced: str, rules: FigureRules, typos: TypoFinder) -> list[Finding]:
    """The findings on a drawing; « announced » is what the course says the drawing shows (its alternative text)."""
    return [
        *_outside_frame(drawing, rules),
        *_overlaps(drawing, rules),
        *_typos(drawing, typos),
        *_missing_values(drawing, announced, rules),
    ]


def _outside_frame(drawing: Drawing, rules: FigureRules) -> list[Finding]:
    left, top, width, height = drawing.view_box
    found = []
    for label in drawing.labels:
        x0, y0, x1, y1 = rules.box(label)
        if x0 < left or y0 < top or x1 > left + width or y1 > top + height:
            found.append(Finding('schema-hors-cadre', ERROR, f'« {label.text[:40]} » sort du cadre du dessin : il est coupé ou invisible à l\'image'))
    return found


def _overlaps(drawing: Drawing, rules: FigureRules) -> list[Finding]:
    boxes = [(label, rules.box(label)) for label in drawing.labels]
    found = []
    for i, (first, a) in enumerate(boxes):
        for second, b in boxes[i + 1:]:
            width = min(a[2], b[2]) - max(a[0], b[0])
            height = min(a[3], b[3]) - max(a[1], b[1])
            if width > rules.overlap_margin and height > rules.overlap_margin:
                found.append(Finding('schema-chevauchement', WARNING, f'« {first.text[:30]} » et « {second.text[:30]} » se recouvrent : regarder l\'image et les écarter'))
    return found


def _typos(drawing: Drawing, typos: TypoFinder) -> list[Finding]:
    texts = [drawing.title, *(label.text for label in drawing.labels)]
    return [Finding('schema-coquille', ERROR, f'coquille dans le dessin : {message}') for text in texts for message in typos(text)]


def _missing_values(drawing: Drawing, announced: str, rules: FigureRules) -> list[Finding]:
    shown = drawing.shown_text()
    pattern = re.compile(rules.value_pattern)
    missing = sorted({value for value in pattern.findall(announced) if value not in pattern.findall(shown)})
    if not missing:
        return []
    return [Finding('schema-valeur', WARNING, f'valeur(s) annoncée(s) par le texte mais absente(s) du dessin : {", ".join(missing)}')]
