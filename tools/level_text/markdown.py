"""Reading the passages of a course: « ::: niveau <classe> » … « ::: » blocks.

Blocks separated only by blank lines are the variants of one passage. The
hidden marker « <!-- zone-niveau <name> : <year> → <year> --> » just before
(blank lines allowed) names the passage.
"""

from __future__ import annotations

from .domain import UNCLOSED, ZONE_MARKER, LevelFinding, Passage, Variant, Zone, ZoneMarker


def read_zone(stripped: str, number: int, marker: ZoneMarker) -> Zone | None:
    """The zone of a marker line « <!-- zone-niveau name : first → last --> », None when it is badly written."""
    inner = stripped[len(marker.opening):-len(marker.closing)].strip()
    name, colon, years = inner.partition(':')
    first, arrow, last = years.partition(marker.separator)
    if not (colon and arrow and name.strip() and ' ' not in name.strip() and first.strip() and last.strip()):
        return None
    return Zone(name.strip(), first.strip(), last.strip(), number)


def passages(text: list[tuple[int, str]], opening: str, closing: str,
             marker: ZoneMarker) -> tuple[list[Passage], list[LevelFinding]]:
    """The passages of the body lines (number, text), with their zone, and the blocks or markers that are wrong."""
    found: list[Passage] = []
    problems: list[LevelFinding] = []
    current: list[Variant] = []
    zone: Zone | None = None
    pending: tuple[int, Zone | None] | None = None
    inside: Variant | None = None

    def close_passage() -> None:
        nonlocal current, zone
        if current:
            found.append(Passage(tuple(current), zone))
        current, zone = [], None

    for number, line in text:
        stripped = line.strip()
        if inside is not None:
            if stripped == closing:
                current.append(inside)
                inside = None
            continue
        if stripped.startswith(marker.opening) and stripped.endswith(marker.closing):
            close_passage()
            if pending is not None:
                problems.append(LevelFinding(ZONE_MARKER, pending[0], 'repère suivi d\'aucune zone « ::: niveau »'))
            pending = (number, read_zone(stripped, number, marker))
            if pending[1] is None:
                problems.append(LevelFinding(ZONE_MARKER, number, f'repère mal écrit : « {marker.opening} <nom> : <classe> {marker.separator} <classe> {marker.closing} »'))
        elif stripped.startswith(opening + ' ') or stripped == opening:
            if not current and pending is not None:
                zone = pending[1]
                if zone is None:
                    zone = Zone('', '', '', pending[0])
                pending = None
            inside = Variant(stripped[len(opening):].strip(), number)
        elif stripped:
            close_passage()
            if pending is not None:
                problems.append(LevelFinding(ZONE_MARKER, pending[0], 'repère suivi d\'aucune zone « ::: niveau »'))
                pending = None
    if inside is not None:
        problems.append(LevelFinding(UNCLOSED, inside.line, f'bloc « {opening} » jamais refermé par « {closing} »'))
    close_passage()
    if pending is not None:
        problems.append(LevelFinding(ZONE_MARKER, pending[0], 'repère suivi d\'aucune zone « ::: niveau »'))
    return found, problems
