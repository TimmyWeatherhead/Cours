"""Reading an SVG drawing: title, frame and labels, sizes and alignments inherited from the groups."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from .domain import Drawing, Label

NAMESPACE = '{http://www.w3.org/2000/svg}'
DEFAULT_SIZE = '16'
DEFAULT_ANCHOR = 'start'
BOLD_WEIGHTS = ('bold', 'bolder', '600', '700', '800', '900')
HALO_COLOURS = ('#fff', '#ffffff', 'white')
NUMBER = re.compile(r'-?[\d.]+')


def read_drawing(path: Path) -> Drawing:
    """The drawing as its reader sees it; ValueError when the file is not a readable SVG."""
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as error:
        raise ValueError(f'{path.name} : fichier SVG mal formé ({error})') from error
    title = root.find(NAMESPACE + 'title')
    labels: list[Label] = []
    _collect(root, DEFAULT_SIZE, DEFAULT_ANCHOR, False, labels)
    return Drawing(
        title=(title.text or '').strip() if title is not None else '',
        view_box=_view_box(root),
        labels=tuple(labels),
    )


def _view_box(root: ET.Element) -> tuple[float, float, float, float]:
    box = root.get('viewBox')
    if box:
        left, top, width, height = (float(v) for v in box.replace(',', ' ').split())
        return left, top, width, height
    return 0.0, 0.0, _number(root.get('width'), 0.0), _number(root.get('height'), 0.0)


def _collect(element: ET.Element, size: str, anchor: str, bold: bool, labels: list[Label]) -> None:
    size = element.get('font-size', size)
    anchor = element.get('text-anchor', anchor)
    weight = element.get('font-weight')
    bold = weight in BOLD_WEIGHTS if weight else bold
    if element.tag == NAMESPACE + 'text':
        words = ' '.join(''.join(element.itertext()).split())
        if words and not _is_halo(element):
            labels.append(Label(words, _number(element.get('x'), 0.0), _number(element.get('y'), 0.0), _number(size, float(DEFAULT_SIZE)), anchor, bold))
        return
    for child in element:
        _collect(child, size, anchor, bold, labels)


def _is_halo(element: ET.Element) -> bool:
    """A copy of a label drawn underneath in white only (no fill of its own) is a halo, not a second label."""
    return element.get('fill', '').lower() in HALO_COLOURS and element.get('stroke', '').lower() in HALO_COLOURS


def _number(value: str | None, default: float) -> float:
    m = NUMBER.match(value or '')
    return float(m.group()) if m else default
