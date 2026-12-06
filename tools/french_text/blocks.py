"""Easy-to-read blocks: the text of a section written for readers recognised by the MDPH, in the course's own file.

    ::: facile
    Un vecteur est une flèche.
    :::
"""

from __future__ import annotations

from dataclasses import dataclass, field

from . import rules, text


@dataclass
class EasyReadBlock:
    """A block, from its opening line; « closed » is False when no closing line follows."""

    start: int
    lines: list[tuple[int, str]] = field(default_factory=list)
    closed: bool = False


def easy_read_blocks(course_text: str) -> list[EasyReadBlock]:
    """The easy-to-read blocks of a course, with their numbered lines (code and display formulas left out)."""
    settings = rules.section()['easy_read_block']
    blocks: list[EasyReadBlock] = []
    current: EasyReadBlock | None = None
    for number, line, kind in text.humanizer.body_lines(course_text):
        bare = line.strip()
        if kind != 'text':
            continue
        if current is None:
            if bare == settings['opening']:
                current = EasyReadBlock(number)
                blocks.append(current)
        elif bare == settings['closing']:
            current.closed = True
            current = None
        elif bare:
            current.lines.append((number, line))
    return blocks


def block_line_numbers(course_text: str) -> set[int]:
    """The numbers of every line inside an easy-to-read block, its opening and closing lines included."""
    numbers: set[int] = set()
    for block in easy_read_blocks(course_text):
        last = block.lines[-1][0] + 1 if block.lines else block.start + 1
        numbers.update(range(block.start, last + 1))
    return numbers
