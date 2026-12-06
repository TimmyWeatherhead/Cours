"""A whole review of a text with one profile of the French text agent."""

from __future__ import annotations

from . import acronyms, blocks, easy_read, rules, text, typography, usage
from .findings import Finding

ACCESSIBLE = 'accessible'


def review(course_text: str, profile_name: str) -> list[Finding]:
    """The findings of the prose of a course (header, code, display formulas and easy-to-read blocks left out) for that profile."""
    inside = blocks.block_line_numbers(course_text)
    return review_lines([(n, line) for n, line in text.prose_lines(course_text) if n not in inside], profile_name)


def review_easy_read(course_text: str) -> list[Finding]:
    """The findings of each easy-to-read block of a course, read with the accessible profile; an unclosed or empty block is an error."""
    found: list[Finding] = []
    opening = rules.section()['easy_read_block']['opening']
    for block in blocks.easy_read_blocks(course_text):
        if not block.closed:
            found.append(Finding('facile-bloc', rules.severity('facile-bloc'), block.start, f'bloc « {opening} » jamais refermé par « ::: »'))
        elif not block.lines:
            found.append(Finding('facile-bloc', rules.severity('facile-bloc'), block.start, f'bloc « {opening} » vide : écrire le texte facile à lire de la section'))
        else:
            found += review_lines(block.lines, ACCESSIBLE)
    return sorted(found, key=lambda f: (f.line, f.code))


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
