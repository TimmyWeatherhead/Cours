#!/usr/bin/env python3
"""Demonstrations on a function, detailed step by step (règle de Timmy, 2026-12-06).

A « ::: demonstration » block that speaks of a function (a pattern of the
« function_demonstrations » section of format-rules.json) holds a « :::: calcul »
block with steps at every required detail level ([3] Détaillé, [4] Toutes les étapes).

check_format.py blocks the enrolled folders (code « demo-fonction »). This script
lists the courses that are still to rework in the demonstration folders:

    python3 tools/function_demonstrations.py [dossier…]
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

RULES = json.loads(Path(__file__).with_name('format-rules.json').read_text(encoding='utf-8'))
SECTION = RULES['function_demonstrations']
FUNCTION_PATTERNS = [re.compile(pattern) for pattern in SECTION['patterns']]
REQUIRED_LEVELS = set(SECTION['required_levels'])
DEMONSTRATION_OPENING = RULES['demonstrations']['opening']
DEMONSTRATION_CLOSING = RULES['demonstrations']['closing']
CALCULATION_OPENING = RULES['calculation_steps']['opening']
CALCULATION_STEP = re.compile(RULES['calculation_steps']['step'])


@dataclass
class Demonstration:
    """One « ::: demonstration » block: its opening line and its text."""

    line: int
    lines: list[str]

    @property
    def speaks_of_a_function(self) -> bool:
        text = '\n'.join(self.lines)
        return any(pattern.search(text) for pattern in FUNCTION_PATTERNS)

    @property
    def detail_levels(self) -> set[int]:
        """Levels of the steps written inside « :::: calcul » blocks of the demonstration."""
        levels: set[int] = set()
        inside = False
        for line in self.lines:
            stripped = line.strip()
            if stripped.startswith(CALCULATION_OPENING):
                inside = True
            elif stripped == RULES['calculation_steps']['closing']:
                inside = False
            elif inside and (m := CALCULATION_STEP.match(line)):
                levels.add(int(m.group(1)))
        return levels

    @property
    def is_detailed(self) -> bool:
        return not self.speaks_of_a_function or REQUIRED_LEVELS <= self.detail_levels


def demonstrations(text: str) -> list[Demonstration]:
    """The demonstration blocks of a course, numbered from line 1."""
    found: list[Demonstration] = []
    current: Demonstration | None = None
    for number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith(DEMONSTRATION_OPENING):
            current = Demonstration(number, [])
        elif current is not None and stripped == DEMONSTRATION_CLOSING:
            found.append(current)
            current = None
        elif current is not None:
            current.lines.append(line)
    return found


def undetailed(text: str) -> list[int]:
    """Opening lines of the demonstrations on a function that are not detailed step by step."""
    return [demo.line for demo in demonstrations(text) if not demo.is_detailed]


@dataclass
class CourseToRework:
    """A course and the opening lines of its demonstrations to detail."""

    name: str
    lines: list[int] = field(default_factory=list)


def courses_to_rework(root: Path, folders: list[str]) -> list[CourseToRework]:
    """Courses of the folders (relative to root) that still have a demonstration on a function to detail."""
    listing: list[CourseToRework] = []
    seen: set[Path] = set()
    for folder in folders:
        for path in sorted((root / folder).rglob('*.md')):
            if path in seen:
                continue
            seen.add(path)
            lines = undetailed(path.read_text(encoding='utf-8'))
            if lines:
                listing.append(CourseToRework(path.relative_to(root).as_posix(), lines))
    return listing


def main(arguments: list[str]) -> int:
    root = Path(__file__).resolve().parent.parent
    folders = arguments or RULES['demonstrations']['folders']
    listing = courses_to_rework(root, folders)
    for course in listing:
        print(f'{course.name} : {len(course.lines)} démonstration(s) à détailler (lignes {", ".join(map(str, course.lines))})')
    total = sum(len(course.lines) for course in listing)
    print(f'{len(listing)} cours, {total} démonstrations sur une fonction à détailler pas à pas.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
