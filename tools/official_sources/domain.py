"""Domain of the official sources agent: authorities, official texts, registry.

An authority (the French State, the European Union and the euro area, the
United Nations) publishes official texts on its own web domains. An official
text is cited by the courses exactly as written in its « citation »; it
applies between two dates, may be replaced by another text, and was last
verified on a given day. The registry is the aggregate: it keeps its
invariants (official domain, known replacement, recent verification).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from urllib.parse import urlsplit

IN_FORCE = 'en vigueur'
REPLACED = 'remplacé'
REPEALED = 'abrogé'
STATUSES = (IN_FORCE, REPLACED, REPEALED)


@dataclass(frozen=True)
class Authority:
    """A public authority whose texts are authoritative, and the web domains it publishes on."""

    identifier: str
    name: str
    domains: tuple[str, ...]

    def publishes(self, url: str) -> bool:
        """True when the address is on one of the authority's domains or their subdomains."""
        host = (urlsplit(url).hostname or '').lower()
        return any(host == domain or host.endswith(f'.{domain}') for domain in self.domains)


@dataclass(frozen=True)
class Policy:
    """How fresh the registry must stay, in days."""

    max_age_days: int
    warn_after_days: int
    horizon_days: int


@dataclass(frozen=True)
class OfficialText:
    """An official text cited by the courses (a programme, a law, a regulation)."""

    identifier: str
    citation: str
    authority: str
    url: str
    status: str
    applies_from: date | None
    applies_until: date | None
    replaced_by: str | None
    verified: date
    note: str = ''

    def applies_on(self, day: date) -> bool:
        """True when the text applies on that day (both dates included)."""
        started = self.applies_from is None or self.applies_from <= day
        not_ended = self.applies_until is None or day <= self.applies_until
        return started and not_ended

    def needs_review(self, day: date, max_age_days: int) -> bool:
        """True when the last verification is older than the allowed age."""
        return day - self.verified > timedelta(days=max_age_days)

    def ends_within(self, day: date, days: int) -> bool:
        """True when the text stops applying between that day and the horizon."""
        return self.applies_until is not None and day <= self.applies_until <= day + timedelta(days=days)


class SourceRegistry:
    """The registry of authorities and official texts, with its invariants."""

    def __init__(self, authorities: tuple[Authority, ...], texts: tuple[OfficialText, ...], policy: Policy) -> None:
        self.authorities = authorities
        self.texts = texts
        self.policy = policy
        self._by_id = {entry.identifier: entry for entry in texts}
        self._by_citation = {entry.citation: entry for entry in texts}
        self._authorities = {authority.identifier: authority for authority in authorities}

    def by_id(self, identifier: str) -> OfficialText | None:
        return self._by_id.get(identifier)

    def by_citation(self, citation: str) -> OfficialText | None:
        return self._by_citation.get(citation)

    def cited_in(self, line: str) -> OfficialText | None:
        """The registered text whose citation appears in the line (the longest one when several do)."""
        found = [entry for entry in self.texts if entry.citation in line]
        return max(found, key=lambda entry: len(entry.citation)) if found else None

    def is_official(self, url: str) -> bool:
        """True when an authority of the registry publishes at that address."""
        return any(authority.publishes(url) for authority in self.authorities)

    def problems(self, day: date) -> list[str]:
        """The broken invariants of the registry, in French, as seen on that day."""
        found: list[str] = []
        citations: set[str] = set()
        for entry in self.texts:
            name = f'« {entry.identifier} »'
            if entry.citation in citations:
                found.append(f'{name} : citation en double « {entry.citation} »')
            citations.add(entry.citation)
            authority = self._authorities.get(entry.authority)
            if authority is None:
                found.append(f'{name} : autorité inconnue « {entry.authority} »')
            elif not authority.publishes(entry.url):
                found.append(f'{name} : l\'adresse {entry.url} n\'est pas sur un domaine officiel de « {authority.name} »')
            found.extend(f'{name} : {message}' for message in self._status_problems(entry))
            if entry.needs_review(day, self.policy.max_age_days):
                found.append(f'{name} : vérifié le {entry.verified.isoformat()}, à revérifier '
                             f'(au plus {self.policy.max_age_days} jours)')
        return found

    def _status_problems(self, entry: OfficialText) -> list[str]:
        if entry.status not in STATUSES:
            return [f'état inconnu « {entry.status} » (attendu : {", ".join(STATUSES)})']
        found = []
        if entry.status == IN_FORCE and entry.replaced_by:
            found.append('un texte en vigueur ne nomme pas de remplaçant')
        if entry.status == REPLACED and self.by_id(entry.replaced_by or '') is None:
            found.append(f'texte remplaçant inconnu « {entry.replaced_by} »')
        if entry.status in (REPLACED, REPEALED) and entry.applies_until is None:
            found.append('un texte remplacé ou abrogé donne sa date de fin d\'application')
        return found
