#!/usr/bin/env python3
"""Drawings agent: read the drawings of a course as an image reader would.

Usage:
    python3 tools/check_figures.py <course.md> [--sheet <page.html>] [--root .]

Prints the automatic findings on each drawing of the course (label outside
the frame, labels covering each other, typo, value announced by the text
and absent from the drawing). With --sheet, also writes the contact sheet
of the course: every drawing, numbered, under the text the course gives it.
The agent renders that page as an image with a browser (for instance
Chromium headless: chromium --headless --screenshot=planche.png
--window-size=1000,4000 page.html), reads the image, corrects what is
wrong, then records its pass:
    python3 tools/agent_pass.py schemas <course.md> "<findings>"
"""

from __future__ import annotations

import sys
from pathlib import Path

import check_format as cf
import figure_reading


def main(arguments: list[str]) -> int:
    root = Path('.')
    sheet: Path | None = None
    if '--root' in arguments:
        i = arguments.index('--root')
        root = Path(arguments[i + 1])
        arguments = arguments[:i] + arguments[i + 2:]
    if '--sheet' in arguments:
        i = arguments.index('--sheet')
        sheet = Path(arguments[i + 1])
        arguments = arguments[:i] + arguments[i + 2:]
    if len(arguments) != 1:
        print(__doc__)
        return 2
    root = root.resolve()
    course = Path(arguments[0]).as_posix()
    drawings = cf.course_drawings(root, course)
    problems = 0
    for number, (alt, path) in enumerate(drawings, start=1):
        for finding in figure_reading.review(figure_reading.read_drawing(path), alt, cf.FIGURE_RULES, cf.drawing_typos):
            marker = 'ERREUR' if finding.severity == figure_reading.ERROR else 'avert.'
            print(f'{number}. {path.name}: {marker} [{finding.code}] {finding.message}')
            problems += finding.severity == figure_reading.ERROR
    if sheet:
        sheet.write_text(figure_reading.contact_sheet(course, drawings), encoding='utf-8')
        print(f'planche de {len(drawings)} dessin(s) : {sheet}')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
