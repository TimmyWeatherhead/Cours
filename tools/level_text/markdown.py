"""Reading the passages of a course: « ::: niveau <classe> » … « ::: » blocks.

Blocks separated only by blank lines are the variants of one passage.
"""

from __future__ import annotations

from .domain import UNCLOSED, LevelFinding, Passage, Variant


def passages(text: list[tuple[int, str]], opening: str, closing: str) -> tuple[list[Passage], list[LevelFinding]]:
    """The passages of the body lines (number, text), and the blocks never closed."""
    found: list[list[Variant]] = []
    problems: list[LevelFinding] = []
    current: list[Variant] = []
    inside: Variant | None = None
    for number, line in text:
        stripped = line.strip()
        if inside is not None:
            if stripped == closing:
                current.append(inside)
                inside = None
            continue
        if stripped.startswith(opening + ' ') or stripped == opening:
            inside = Variant(stripped[len(opening):].strip(), number)
        elif stripped and current:
            found.append(current)
            current = []
    if inside is not None:
        problems.append(LevelFinding(UNCLOSED, inside.line, f'bloc « {opening} » jamais refermé par « {closing} »'))
    if current:
        found.append(current)
    return [Passage(tuple(variants)) for variants in found], problems
