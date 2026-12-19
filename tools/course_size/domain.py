"""Domain of the size of a course file (asked by Timmy, 2026-12-17).

A course weighs an upper bound at most, in kilobytes (« Ko »), measured on
its Markdown file. There is no lower bound any more (2026-12-19): it pushed
to pad the courses. A course that is too long is reported as an error in the
enrolled folders, as a warning elsewhere. This module only reads the numbers
it is given.
"""

from __future__ import annotations

from dataclasses import dataclass

TOO_LARGE = 'taille-grande'


@dataclass(frozen=True)
class SizeRules:
    """Section « course_size » of format-rules.json."""

    highest_kb: float
    bytes_per_kb: int
    folders: tuple[str, ...]


@dataclass(frozen=True)
class Finding:
    code: str
    message: str
    blocking: bool


def kilobytes(size_bytes: int, rules: SizeRules) -> float:
    return size_bytes / rules.bytes_per_kb


def is_enrolled(name: str, rules: SizeRules) -> bool:
    """A course is enrolled when its path is a listed folder or file, or lies under one."""
    return any(name == folder or name.startswith(folder.rstrip('/') + '/') for folder in rules.folders)


def review(name: str, size_bytes: int, rules: SizeRules) -> list[Finding]:
    """The size finding of one course, if it is too long."""
    size = kilobytes(size_bytes, rules)
    if size <= rules.highest_kb:
        return []
    message = f'cours de {fmt(size)} Ko, trop long ({fmt(rules.highest_kb)} Ko au plus) : le découper ou l\'alléger'
    return [Finding(TOO_LARGE, message, is_enrolled(name, rules))]


def fmt(value: float) -> str:
    return f'{value:.1f}'.replace('.', ',').replace(',0', '')
