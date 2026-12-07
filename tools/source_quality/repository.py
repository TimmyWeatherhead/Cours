"""Infrastructure: the rules of tools/source-quality.json and the official authorities."""

from __future__ import annotations

import json
from pathlib import Path

from .domain import SourcePolicy, SourceTier

RULES_FILE = 'tools/source-quality.json'
OFFICIAL_SOURCES_FILE = 'tools/official-sources.json'


def official_domains(root: Path) -> tuple[str, ...]:
    """Domains of the authorities of the official sources' registry (State, EU, UN)."""
    registry = json.loads((root / OFFICIAL_SOURCES_FILE).read_text(encoding='utf-8'))
    return tuple(domain for authority in registry['authorities'] for domain in authority['domains'])


def parse_policy(data: dict, authorities: tuple[str, ...]) -> SourcePolicy:
    tiers = tuple(
        SourceTier(
            identifier=entry['id'],
            label=entry['label'],
            domains=tuple(entry.get('domains', [])) + (authorities if entry.get('official_authorities') else ()),
            host_patterns=tuple(entry.get('host_patterns', [])),
            sufficient=entry['sufficient'],
        )
        for entry in data['tiers'])
    return SourcePolicy(tiers, tuple(data['criteria']), tuple(data['excluded']), tuple(data['search_order']))


def load_policy(root: Path) -> SourcePolicy:
    data = json.loads((root / RULES_FILE).read_text(encoding='utf-8'))
    return parse_policy(data, official_domains(root))
