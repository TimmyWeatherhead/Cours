"""Domain of the reference document on the order and structure of a course.

The document (guide-redaction/ordonnancement-structure-cours-pour-affichage-web.md)
is written by hand. It stays up to date when it cites every element of the
rules that a course is made of (front matter fields, sections, markers,
blocks), the sections in the order the rules give them, and, between
backquotes, every code of the verifier on the structure. The rules say which
elements and which codes (format-rules.json, section « course_structure »);
this module only compares texts: it reads no file.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

ABSENT_ELEMENT = 'structure-element-absent'
WRONG_ORDER = 'structure-ordre'
ABSENT_CODE = 'structure-code-absent'
UNKNOWN_CODE = 'structure-code-inconnu'
UNKNOWN_PATH = 'structure-chemin'

_LIST_STEP = '[]'
_PATH_SEPARATOR = '.'
_COMMENT_PREFIX = '$'
_STRING_LITERAL = re.compile(r"'([a-z][a-z0-9-]*)'")


@dataclass(frozen=True)
class StructureRules:
    """Section « course_structure » of format-rules.json."""

    guide: str
    rule_paths: tuple[str, ...]
    ordered_paths: tuple[str, ...]
    code_sources: tuple[str, ...]
    code_prefixes: tuple[str, ...]
    exact_codes: tuple[str, ...]


@dataclass(frozen=True)
class Element:
    """A text the document must cite, and the rule it comes from."""

    text: str
    path: str


@dataclass(frozen=True)
class Finding:
    code: str
    message: str


class _AbsentStep(Exception):
    pass


def _texts(value: object) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [text for item in value for text in _texts(item)]
    if isinstance(value, dict):
        return [text for key, item in value.items() if not key.startswith(_COMMENT_PREFIX) for text in _texts(item)]
    return []


def _resolve(value: object, steps: list[str]) -> object:
    if not steps:
        return value
    step, rest = steps[0], steps[1:]
    if step.endswith(_LIST_STEP):
        items = _resolve(value, [step[: -len(_LIST_STEP)]])
        if not isinstance(items, list):
            raise _AbsentStep
        return [_resolve(item, rest) for item in items]
    if not isinstance(value, dict) or step not in value:
        raise _AbsentStep
    return _resolve(value[step], rest)


def resolve_path(rules: dict, path: str) -> list[str]:
    """The texts at a dotted path of the rules; « name[] » walks a list. Raises KeyError when absent."""
    try:
        return _texts(_resolve(rules, path.split(_PATH_SEPARATOR)))
    except _AbsentStep as missing:
        raise KeyError(path) from missing


def elements_from_rules(rules: dict, paths: tuple[str, ...]) -> tuple[tuple[Element, ...], tuple[Finding, ...]]:
    elements: list[Element] = []
    findings: list[Finding] = []
    for path in paths:
        try:
            elements.extend(Element(text, path) for text in resolve_path(rules, path))
        except KeyError:
            findings.append(Finding(UNKNOWN_PATH, f'« {path} » n\'existe plus dans format-rules.json : corriger course_structure.rule_paths'))
    return tuple(elements), tuple(findings)


def codes_in_source(text: str, prefixes: tuple[str, ...], exact: tuple[str, ...]) -> set[str]:
    """The codes of the verifier written in a source text: a quoted string equal to an exact code or with a known prefix."""
    return {
        word for word in _STRING_LITERAL.findall(text)
        if word in exact or any(word.startswith(prefix) for prefix in prefixes)
    }


def _order_findings(guide: str, sections: list[str], path: str) -> list[Finding]:
    position = 0
    for previous, section in zip(['le début'] + sections, sections):
        found = guide.find(section, position)
        if found < 0:
            return [Finding(WRONG_ORDER, f'« {section} » ({path}) n\'est pas cité après « {previous} » : le document doit donner les sections dans l\'ordre des règles')]
        position = found + len(section)
    return []


def review(guide: str, elements: tuple[Element, ...], rules: dict, structure: StructureRules, codes: set[str]) -> tuple[Finding, ...]:
    findings = [
        Finding(ABSENT_ELEMENT, f'« {element.text} » ({element.path}) n\'est pas cité dans le document')
        for element in elements if element.text not in guide
    ]
    for path in structure.ordered_paths:
        try:
            findings.extend(_order_findings(guide, resolve_path(rules, path), path))
        except KeyError:
            findings.append(Finding(UNKNOWN_PATH, f'« {path} » n\'existe plus dans format-rules.json : corriger course_structure.ordered_paths'))
    findings.extend(
        Finding(UNKNOWN_CODE, f'le code « {code} » de course_structure.codes.exact n\'est plus émis par le vérificateur')
        for code in structure.exact_codes if code not in codes
    )
    findings.extend(
        Finding(ABSENT_CODE, f'le code `{code}` du vérificateur n\'est pas expliqué dans le document (écrit entre accents graves)')
        for code in sorted(codes) if f'`{code}`' not in guide
    )
    return tuple(findings)
