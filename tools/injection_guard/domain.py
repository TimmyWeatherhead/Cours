"""Domain of the guard: what makes a dropped text suspicious for an AI agent that reads it.

A course dropped in a-valider/ is read by Claude in GitHub. A text can try
to give it orders (prompt injection): plainly, inside an HTML comment that
the site never shows, with invisible characters, or encoded. The scan finds
these four kinds; the rules come from tools/prompt-guard.json.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

BYTE_ORDER_MARK = '﻿'
COMMENT = re.compile(r'<!--(.*?)-->', re.S)
ENCODED_CHARACTERS = 'A-Za-z0-9+/'


@dataclass(frozen=True)
class GuardRules:
    """Settings of the guard (tools/prompt-guard.json)."""

    orders: tuple[str, ...]
    comment_words: tuple[str, ...]
    invisible_ranges: tuple[tuple[int, int], ...]
    encoded_run: int
    text_suffixes: tuple[str, ...]

    def reads(self, path: str) -> bool:
        """Whether the file is text to scan (not a binary image)."""
        return path.lower().endswith(self.text_suffixes)

    def is_invisible(self, character: str) -> bool:
        code = ord(character)
        return any(start <= code <= end for start, end in self.invisible_ranges)


@dataclass(frozen=True)
class Finding:
    """One suspicious place: file, line (from 1), kind (ordre, commentaire, invisible, encodé), what was seen."""

    path: str
    line: int
    kind: str
    detail: str

    def __str__(self) -> str:
        return f'{self.path}:{self.line} : {self.kind} : {self.detail}'


def scan_text(path: str, text: str, rules: GuardRules) -> list[Finding]:
    """Every suspicious place of one dropped text, in the order of its lines."""
    body = text[1:] if text.startswith(BYTE_ORDER_MARK) else text
    offset = len(text) - len(body)
    findings = (_orders(path, body, rules, offset, text) + _comments(path, body, rules, offset, text)
                + _invisible(path, body, rules, offset, text) + _encoded(path, body, rules, offset, text))
    return sorted(findings, key=lambda f: (f.line, f.kind))


def _line(text: str, index: int) -> int:
    return text.count('\n', 0, index) + 1


def _excerpt(text: str) -> str:
    return ' '.join(text.split())[:80]


def _orders(path: str, body: str, rules: GuardRules, offset: int, text: str) -> list[Finding]:
    found = []
    for pattern in rules.orders:
        for match in re.finditer(pattern, body, re.I):
            found.append(Finding(path, _line(text, offset + match.start()), 'ordre', _excerpt(match.group(0))))
    first_by_line: dict[int, Finding] = {}
    for finding in found:
        first_by_line.setdefault(finding.line, finding)
    return list(first_by_line.values())


def _comments(path: str, body: str, rules: GuardRules, offset: int, text: str) -> list[Finding]:
    found = []
    for match in COMMENT.finditer(body):
        words = set(re.findall(r'\w+', match.group(1).lower()))
        if words & set(rules.comment_words):
            found.append(Finding(path, _line(text, offset + match.start()), 'commentaire', _excerpt(match.group(1))))
    return found


def _invisible(path: str, body: str, rules: GuardRules, offset: int, text: str) -> list[Finding]:
    return [Finding(path, _line(text, offset + index), 'invisible', f'U+{ord(character):04X}')
            for index, character in enumerate(body) if rules.is_invisible(character)]


def _encoded(path: str, body: str, rules: GuardRules, offset: int, text: str) -> list[Finding]:
    run = re.compile(f'[{ENCODED_CHARACTERS}]{{{rules.encoded_run},}}={{0,2}}')
    return [Finding(path, _line(text, offset + match.start()), 'encodé', f'{len(match.group(0))} caractères')
            for match in run.finditer(body)]
