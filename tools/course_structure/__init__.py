"""Reference document on the order and structure of a course, and its check."""

from .domain import (
    ABSENT_CODE,
    ABSENT_ELEMENT,
    UNKNOWN_CODE,
    UNKNOWN_PATH,
    WRONG_ORDER,
    Element,
    Finding,
    StructureRules,
    codes_in_source,
    elements_from_rules,
    resolve_path,
    review,
)
from .repository import load_rules, read_codes

__all__ = [
    'ABSENT_CODE', 'ABSENT_ELEMENT', 'UNKNOWN_CODE', 'UNKNOWN_PATH', 'WRONG_ORDER', 'Element', 'Finding',
    'StructureRules', 'codes_in_source', 'elements_from_rules', 'load_rules', 'read_codes', 'resolve_path', 'review',
]
