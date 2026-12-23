"""Application: the progression page by track.

Each course is listed in each of its tracks (a shared course appears in
several parts of the page, never copied), sorted by grade, then by path
(thread, then file). The page keeps its handwritten introduction; only the
generated section is rewritten.
"""

from __future__ import annotations

import posixpath
from dataclasses import dataclass

from .domain import Track, TrackCatalog


@dataclass(frozen=True)
class CourseCard:
    """What the progression page shows of a course."""

    path: str
    title: str
    grade: str
    tracks: tuple[str, ...]


def progression_by_track(catalog: TrackCatalog, cards: tuple[CourseCard, ...] | list[CourseCard]) -> list[tuple[str, list[CourseCard]]]:
    """The tracks that have courses, in the catalogue's order, each with its courses sorted by grade then path."""
    groups = []
    for track in catalog.tracks:
        courses = [card for card in cards if track.identifier in card.tracks]
        if courses:
            courses.sort(key=lambda card: (_rank(track, card.grade), card.path))
            groups.append((track.identifier, courses))
    return groups


def _rank(track: Track, grade: str) -> int:
    return track.grades.index(grade) if track.teaches(grade) else len(track.grades)


def render_progression(catalog: TrackCatalog, groups: list[tuple[str, list[CourseCard]]], page: str, columns: tuple[str, str, str]) -> str:
    """The generated section: one part per track, one table row per course (grade, link, other tracks)."""
    labels = {track.identifier: track.label for track in catalog.tracks}
    folder = posixpath.dirname(page)
    parts = []
    for identifier, cards in groups:
        rows = [f'## {labels.get(identifier, identifier)}', '', f'| {columns[0]} | {columns[1]} | {columns[2]} |', '|---|---|---|']
        for card in cards:
            link = posixpath.relpath(card.path, folder)
            others = ', '.join(track for track in card.tracks if track != identifier) or '—'
            rows.append(f'| {card.grade} | [{card.title}]({link}) | {others} |')
        parts.append('\n'.join(rows))
    return '\n\n'.join(parts) + '\n'
