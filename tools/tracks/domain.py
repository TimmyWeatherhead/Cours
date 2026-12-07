"""Domain of the tracks (filières): which studies a course belongs to.

A track (collège, lycée, BUT, prépa, licence, master, ingénieur) teaches
some grades and is defined by official texts. A course declares the list of
its tracks: a course shared by several tracks cites, in its « Programme
officiel » line, a text of each of them, and appears in the progression page
of each one without being copied. The catalogue is the aggregate: it reviews
the tracks declared by a course and keeps its own invariant (each programme
is a citation of the registry of official sources).
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

UNKNOWN = 'filiere-inconnue'
WRONG_GRADE = 'filiere-classe'
NOT_CITED = 'filiere-programme'
TWICE = 'filiere-double'


@dataclass(frozen=True)
class Track:
    """A track of studies, its grades and the official texts that define it."""

    identifier: str
    label: str
    grades: tuple[str, ...]
    programmes: tuple[str, ...]

    def teaches(self, grade: str) -> bool:
        """True when the track has that grade."""
        return grade in self.grades

    def cited_in(self, line: str) -> bool:
        """True when the line cites one of the track's programmes."""
        return any(programme in line for programme in self.programmes)


@dataclass(frozen=True)
class TrackFinding:
    """A problem in the tracks declared by a course."""

    code: str
    message: str


class TrackCatalog:
    """The tracks known by the courses, in reading order."""

    def __init__(self, tracks: tuple[Track, ...]) -> None:
        self.tracks = tracks
        self._by_name = {track.identifier: track for track in tracks}

    def names(self) -> tuple[str, ...]:
        """The identifiers of the tracks, in reading order."""
        return tuple(track.identifier for track in self.tracks)

    def find(self, name: str) -> Track | None:
        """The track of that name, or None."""
        return self._by_name.get(name)

    def review(self, declared: list[str], grade: str, programme_line: str | None) -> list[TrackFinding]:
        """The problems of the tracks declared by a course of that grade, with its programme line."""
        findings = [TrackFinding(TWICE, f'filière « {name} » écrite deux fois') for name, count in Counter(declared).items() if count > 1]
        for name in dict.fromkeys(declared):
            track = self.find(name)
            if track is None:
                findings.append(TrackFinding(UNKNOWN, f'filière « {name} » inconnue : {", ".join(self.names())}'))
            elif not track.teaches(grade):
                findings.append(TrackFinding(WRONG_GRADE, f'la filière « {name} » n\'a pas la classe « {grade} » ({", ".join(track.grades)})'))
            elif not track.cited_in(programme_line or ''):
                choices = ' ou '.join(f'« {programme} »' for programme in track.programmes)
                findings.append(TrackFinding(NOT_CITED, f'filière « {name} » : la ligne « Programme officiel » doit citer {choices}'))
        return findings

    def problems(self, known_citations: set[str]) -> list[str]:
        """The programmes of the tracks that are not citations of the registry of official sources."""
        return [
            f'filière « {track.identifier} » : « {programme} » absent du registre des sources officielles'
            for track in self.tracks
            for programme in track.programmes
            if programme not in known_citations
        ]
