"""Infrastructure of the guard: its rules (tools/prompt-guard.json) and the dropped files."""

from __future__ import annotations

import json
from pathlib import Path

from .domain import Finding, GuardRules, scan_text

RULES_FILE = 'tools/prompt-guard.json'


def parse_rules(data: dict) -> GuardRules:
    return GuardRules(
        orders=tuple(data['orders']),
        comment_words=tuple(word.lower() for word in data['comment_words']),
        invisible_ranges=tuple((int(start, 16), int(end, 16)) for start, end in data['invisible_ranges']),
        encoded_run=int(data['encoded_run']),
        text_suffixes=tuple(suffix.lower() for suffix in data['text_suffixes']),
    )


def load_rules(root: Path) -> GuardRules:
    return parse_rules(json.loads((root / RULES_FILE).read_text(encoding='utf-8')))


def scan_files(root: Path, paths: list[str], rules: GuardRules) -> list[Finding]:
    """The findings of every dropped text file; binary images are skipped."""
    findings: list[Finding] = []
    for path in paths:
        if rules.reads(path):
            text = (root / path).read_text(encoding='utf-8', errors='replace')
            findings += scan_text(path, text, rules)
    return findings
