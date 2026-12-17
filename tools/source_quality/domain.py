"""Domain of the quality of the sources: tiers of sources and the policy that sorts them.

A tier is a kind of source: official (the State, the EU, the UN: programmes,
official texts), academic (universities, research bodies, peer-reviewed
publishers) or complement (teaching sites, useful beside a stronger source,
never alone). The policy sorts a web address into the first tier whose domains
or host patterns hold its host, and says what is missing from the sources of
a demonstration. Lower tiers (professional bodies, technology watch) are never
enough alone; a refused tier (forums, questions and answers) is never cited,
and the agents read the web only on the tiers marked for reading.

The directory lists trusted sites by field (aeronautics, logistics…); the tier
of each site comes from the policy, never from the directory itself. The code
quality references (BEM for CSS…) are a directory too, by language.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from urllib.parse import urlparse

OFFICIAL = 'officielle'
ACADEMIC = 'universitaire'
COMPLEMENT = 'complement'
PROFESSIONAL = 'professionnelle'
WATCH = 'veille'
EXCLUDED = 'exclue'


def host_of(url: str) -> str:
    """The host of a web address, lower case, without « www. » nor port."""
    host = (urlparse(url).hostname or '').lower()
    return host[4:] if host.startswith('www.') else host


@dataclass(frozen=True)
class SourceTier:
    """One kind of source: its domains (subdomains included), its host patterns, and whether it is enough alone."""

    identifier: str
    label: str
    domains: tuple[str, ...]
    host_patterns: tuple[str, ...]
    sufficient: bool
    refused: bool = False
    web_reading: bool = True

    def covers(self, host: str) -> bool:
        if any(host == domain or host.endswith('.' + domain) for domain in self.domains):
            return True
        return any(re.search(pattern, host) for pattern in self.host_patterns)


@dataclass(frozen=True)
class DirectorySite:
    """One site of the directory: its name, its address and a short note (may be empty)."""

    name: str
    url: str
    note: str

    @property
    def key(self) -> str:
        """Host and path without the final slash: two sites with the same key are the same site."""
        path = urlparse(self.url).path.rstrip('/')
        return host_of(self.url) + path


@dataclass(frozen=True)
class DirectorySection:
    """The sites of one field (aeronautics, logistics…)."""

    field: str
    sites: tuple[DirectorySite, ...]


@dataclass(frozen=True)
class SourceDirectory:
    """The trusted sites, by field."""

    sections: tuple[DirectorySection, ...] = ()

    @property
    def sites(self) -> tuple[DirectorySite, ...]:
        return tuple(site for section in self.sections for site in section.sites)

    def duplicates(self) -> list[str]:
        """Sites written more than once in the directory."""
        seen: set[str] = set()
        twice: list[str] = []
        for site in self.sites:
            if site.key in seen and site.key not in twice:
                twice.append(site.key)
            seen.add(site.key)
        return twice


@dataclass(frozen=True)
class SourcePolicy:
    """The tiers in order of preference, the guidance given to every agent, the directory of sites and the
    code quality references by language."""

    tiers: tuple[SourceTier, ...]
    criteria: tuple[str, ...]
    excluded: tuple[str, ...]
    search_order: tuple[str, ...]
    directory: SourceDirectory = SourceDirectory()
    code_quality: SourceDirectory = SourceDirectory()

    def tier_of(self, url: str) -> SourceTier | None:
        """The first tier that holds the address's host; None for an unknown site."""
        host = host_of(url)
        return next((tier for tier in self.tiers if host and tier.covers(host)), None)

    def by_tier(self, section: DirectorySection) -> list[tuple[SourceTier, list[DirectorySite]]]:
        """The classified sites of a field, grouped by tier in the policy's order."""
        groups = [(tier, [site for site in section.sites if self.tier_of(site.url) == tier]) for tier in self.tiers]
        return [(tier, sites) for tier, sites in groups if sites]

    def unclassified(self, directory: SourceDirectory) -> list[DirectorySite]:
        """Sites of the directory that no tier holds."""
        return [site for site in directory.sites if self.tier_of(site.url) is None]

    @property
    def sufficient_labels(self) -> str:
        return ' ou '.join(tier.label.lower() for tier in self.tiers if tier.sufficient)


def proof_findings(policy: SourcePolicy, urls: list[str]) -> list[str]:
    """What is wrong with the sources of a demonstration (French messages); empty when they are good."""
    if not urls:
        return [f'la démonstration doit citer sa source ({policy.sufficient_labels})']
    findings: list[str] = []
    tiers = [policy.tier_of(url) for url in urls]
    for url, tier in zip(urls, tiers):
        if tier is not None and tier.refused:
            findings.append(f'source « {host_of(url)} » exclue ({tier.label.lower()}) : la remplacer par une source '
                            f'{policy.sufficient_labels}')
        elif tier is None:
            findings.append(f'source « {host_of(url) or url} » inconnue : la remplacer par une source '
                            f'{policy.sufficient_labels}, ou la classer dans tools/source-quality.json '
                            'si elle répond aux critères de qualité universitaire')
    if not findings and not any(tier and tier.sufficient for tier in tiers):
        findings.append(f'un site pédagogique, professionnel ou de veille n\'est qu\'un complément : citer aussi une source '
                        f'{policy.sufficient_labels}')
    return findings
