"""The prose of a course as the reader reads it, built on the humanizer's reading functions (tools/humanizer.py)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import humanizer  # noqa: E402

from . import rules  # noqa: E402

ITALIC = re.compile(r'(?<![*\w])\*(?!\*)[^*\n]+\*(?!\*)|(?<![_\w])_(?!_)[^_\n]+_(?!_)')
WORD = humanizer.WORD
DIRECTIVE = ':::'
ENTITY = re.compile(r'&#?\w+;')


def prose_lines(text: str) -> list[tuple[int, str]]:
    """The lines of a course a reader reads as text (no header, code or display formula), with their number."""
    imposed = rules.imposed_texts()
    lines = [(number, without_imposed(line, imposed)) for number, line, kind in humanizer.body_lines(text) if kind == 'text']
    return [(number, line) for number, line in lines if line.strip() and not line.lstrip().startswith(DIRECTIVE)]


def without_imposed(line: str, imposed: list[str]) -> str:
    for text in imposed:
        line = line.replace(text, ' ')
    return line


def readable(line: str) -> str:
    """The words of a line: formulas become one word; inline code, link targets, addresses and « quotes » go."""
    return humanizer.prose(line)


def without_works(words: str) -> str:
    """The words without titles of works in italics (*A Pattern Language*), which keep their own language and typography."""
    return ITALIC.sub(' ', words.replace('**', ''))


def sentences(line: str) -> list[str]:
    return humanizer.sentences(line)


def word_count(sentence: str) -> int:
    return humanizer.word_count(sentence)


def reading_ease(words: str) -> float:
    return humanizer.reading_ease(words)


def typographic(line: str) -> str:
    """The characters of a line whose typography is French: like readable(), but « quotes » are kept and works in italics go."""
    line = humanizer.INLINE_CODE.sub(' ', line.replace('\\$', ''))
    line = humanizer.DISPLAY_FORMULA.sub(humanizer.FORMULA_WORD, line)
    line = humanizer.INLINE_FORMULA.sub(humanizer.FORMULA_WORD, line)
    line = humanizer.LINK.sub(lambda m: m.group(2), line)
    line = humanizer.URL.sub(' ', line)
    line = ENTITY.sub(' ', re.sub(r'<[^>]+>', ' ', line))
    return without_works(line)


def structure_free(line: str) -> str:
    """The line without its Markdown markers (heading, list, quote, table), which are not punctuation."""
    line = re.sub(r'^\s*(?:>\s*)*(?:#{1,6}\s+|[-*+]\s+|\d+[.)]\s+)?', '', line)
    return line.replace('|', ' ')
