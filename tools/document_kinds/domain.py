"""Domain of the kinds of documents (asked by Timmy, 2026-12-20).

A path is a path, not a course with an exemption. The folder of a document
says its kind: the pages of « parcours » guide the reader through a
subject, those of « tips » are revision sheets. « metiers.md », at the
root, says which courses each career needs. Every other page is a course. The rules of a course (official curriculum, proofs, passes of the
agents…) apply to courses only, whatever the folders they are enrolled by.
This module only reads the path it is given.
"""

from __future__ import annotations

from enum import Enum


class DocumentKind(Enum):
    """The kind of a document; the value is its name in the repository (folder, or file for the careers)."""

    COURSE = 'cours'
    PATH = 'parcours'
    TIPS = 'tips'
    CAREERS = 'metiers'


KINDS_WITH_A_FOLDER = {kind.value: kind for kind in (DocumentKind.PATH, DocumentKind.TIPS)}
CAREERS_FILE = f'{DocumentKind.CAREERS.value}.md'


def kind_of(name: str) -> DocumentKind:
    """The kind of the document at this path, relative to the root (« physique/parcours/index.md »)."""
    path = name.replace('\\', '/')
    if path == CAREERS_FILE:
        return DocumentKind.CAREERS
    for folder in path.split('/')[:-1]:
        if folder in KINDS_WITH_A_FOLDER:
            return KINDS_WITH_A_FOLDER[folder]
    return DocumentKind.COURSE


def is_course(name: str) -> bool:
    return kind_of(name) is DocumentKind.COURSE
