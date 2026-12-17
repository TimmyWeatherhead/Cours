"""Domain of the size of a course file (asked by Timmy, 2026-12-17).

A course weighs between a lower and an upper bound, in kilobytes (« Ko »),
measured on its Markdown file. A course outside the bounds is reported:
as an error in the enrolled folders, as a warning elsewhere, so that the
existing courses can be brought into the bounds folder by folder. This
module only reads the numbers it is given.
"""

from __future__ import annotations

from dataclasses import dataclass

TOO_SMALL = 'taille-petite'
TOO_LARGE = 'taille-grande'


@dataclass(frozen=True)
class SizeRules:
    """Section « course_size » of format-rules.json."""

    lowest_kb: float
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
    """The size finding of one course, if it is outside the bounds."""
    size = kilobytes(size_bytes, rules)
    bounds = f'{fmt(rules.lowest_kb)} à {fmt(rules.highest_kb)} Ko attendus'
    blocking = is_enrolled(name, rules)
    if size < rules.lowest_kb:
        return [Finding(TOO_SMALL, f'cours de {fmt(size)} Ko, trop court ({bounds})', blocking)]
    if size > rules.highest_kb:
        return [Finding(TOO_LARGE, f'cours de {fmt(size)} Ko, trop long ({bounds}) : le découper ou l\'alléger', blocking)]
    return []


def fmt(value: float) -> str:
    return f'{value:.1f}'.replace('.', ',').replace(',0', '')
