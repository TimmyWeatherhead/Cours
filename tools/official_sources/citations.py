"""Application service: check the official sources cited by a course.

- The programme cited in the « > **Programme officiel** · … » line must be a
  text of the registry that applies today; a replaced text is refused with
  the name of its replacement.
- A link whose text names an official text (BO, arrêté, Journal officiel…)
  must point to an official domain of the registry, not to a copy.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date

from .domain import OfficialText, SourceRegistry

LINK = re.compile(r'\[([^\]]+)\]\((https?://[^)\s]+)\)')
FIELD_SEPARATOR = ' · '


@dataclass(frozen=True)
class Finding:
    """One problem found in a course: checker code, line number, message in French."""

    code: str
    line: int
    message: str


class CitationCheck:
    """Checks the programme line and the links to official texts of one course."""

    def __init__(self, registry: SourceRegistry, programme_marker: str, official_markers: tuple[str, ...]) -> None:
        self.registry = registry
        self.programme_marker = programme_marker
        self.official_markers = official_markers
        alternatives = '|'.join(re.escape(marker) for marker in official_markers)
        self._names_official_text = re.compile(rf'(?<!\w)(?:{alternatives})(?!\w)', re.I)

    def findings(self, lines: list[tuple[int, str]], day: date) -> list[Finding]:
        found: list[Finding] = []
        for number, line in lines:
            if line.startswith(self.programme_marker):
                found.extend(self._programme(number, line, day))
            found.extend(self._links(number, line))
        return found

    def _programme(self, number: int, line: str, day: date) -> list[Finding]:
        fields = line.split(FIELD_SEPARATOR)
        programme = fields[1] if len(fields) > 1 else ''
        entry = self.registry.cited_in(programme)
        if entry is None:
            return [Finding('source-officielle', number,
                            f'programme absent du registre des sources officielles : « {programme.strip()} »')]
        if entry.applies_on(day):
            return []
        return [Finding('source-officielle', number, self._not_applicable(entry, day))]

    def _not_applicable(self, entry: OfficialText, day: date) -> str:
        if entry.applies_from and day < entry.applies_from:
            return f'« {entry.citation} » ne s\'applique qu\'à partir du {entry.applies_from.isoformat()}'
        replacement = self.registry.by_id(entry.replaced_by or '')
        if replacement:
            return f'« {entry.citation} » est {entry.status} : citer « {replacement.citation} »'
        return f'« {entry.citation} » est {entry.status} depuis le {entry.applies_until.isoformat()}'

    def _links(self, number: int, line: str) -> list[Finding]:
        found = []
        for label, url in LINK.findall(line):
            if self._names_official_text.search(label) and not self.registry.is_official(url):
                found.append(Finding('source-lien', number,
                                     f'« {label} » renvoie à {url}, qui n\'est pas un site officiel : '
                                     'lier le texte sur le site de l\'autorité qui le publie'))
        return found
