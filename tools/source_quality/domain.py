"""Domain of the quality of the sources: tiers of sources and the policy that sorts them.

A tier is a kind of source: official (the State, the EU, the UN: programmes,
official texts), academic (universities, research bodies, peer-reviewed
publishers) or complement (teaching sites, useful beside a stronger source,
never alone). The policy sorts a web address into the first tier whose domains
or host patterns hold its host, and says what is missing from the sources of
a demonstration.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from urllib.parse import urlparse

OFFICIAL = 'officielle'
ACADEMIC = 'universitaire'
COMPLEMENT = 'complement'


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

    def covers(self, host: str) -> bool:
        if any(host == domain or host.endswith('.' + domain) for domain in self.domains):
            return True
        return any(re.search(pattern, host) for pattern in self.host_patterns)


@dataclass(frozen=True)
class SourcePolicy:
    """The tiers in order of preference, and the guidance given to every agent."""

    tiers: tuple[SourceTier, ...]
    criteria: tuple[str, ...]
    excluded: tuple[str, ...]
    search_order: tuple[str, ...]

    def tier_of(self, url: str) -> SourceTier | None:
        """The first tier that holds the address's host; None for an unknown site."""
        host = host_of(url)
        return next((tier for tier in self.tiers if host and tier.covers(host)), None)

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
        if tier is None:
            findings.append(f'source « {host_of(url) or url} » inconnue : la remplacer par une source '
                            f'{policy.sufficient_labels}, ou la classer dans tools/source-quality.json '
                            'si elle répond aux critères de qualité universitaire')
    if not findings and not any(tier and tier.sufficient for tier in tiers):
        findings.append(f'un site pédagogique n\'est qu\'un complément : citer aussi une source {policy.sufficient_labels}')
    return findings
