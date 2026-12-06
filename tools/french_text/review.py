"""A whole review of a text with one profile of the French text agent."""

from __future__ import annotations

from . import acronyms, easy_read, rules, text, typography, usage
from .findings import Finding


def review(course_text: str, profile_name: str) -> list[Finding]:
    """The findings of the prose of a course (header, code and display formulas left out) for that profile."""
    return review_lines(text.prose_lines(course_text), profile_name)


def review_lines(lines: list[tuple[int, str]], profile_name: str) -> list[Finding]:
    """The findings of numbered lines of prose for that profile, sorted by line."""
    profile = rules.profile(profile_name)
    found: list[Finding] = []
    if 'typography' in profile.checks:
        found += typography.review(lines)
    if 'usage' in profile.checks:
        found += usage.review(lines)
    if 'acronyms' in profile.checks:
        found += acronyms.review(lines, 'sigle', acronyms.known_acronyms())
    if 'easy_read' in profile.checks:
        found += easy_read.review(lines, profile)
    return sorted(found, key=lambda f: (f.line, f.code))
