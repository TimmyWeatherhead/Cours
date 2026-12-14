"""Infrastructure: the rules (format-rules.json), the source files of the verifier and the document."""

from __future__ import annotations

from pathlib import Path

from .domain import StructureRules, codes_in_source


def load_rules(section: dict) -> StructureRules:
    codes = section['codes']
    return StructureRules(
        guide=section['guide'],
        rule_paths=tuple(section['rule_paths']),
        ordered_paths=tuple(section['ordered_paths']),
        code_sources=tuple(codes['sources']),
        code_prefixes=tuple(codes['prefixes']),
        exact_codes=tuple(codes['exact']),
    )


def read_codes(root: Path, rules: StructureRules) -> set[str]:
    """Every code of the verifier written in the source files of « codes.sources »."""
    found: set[str] = set()
    for pattern in rules.code_sources:
        for path in sorted(root.glob(pattern)):
            found |= codes_in_source(path.read_text(encoding='utf-8'), rules.code_prefixes, rules.exact_codes)
    return found
