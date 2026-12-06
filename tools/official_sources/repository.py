"""Infrastructure: read the registry from tools/official-sources.json."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from .domain import Authority, OfficialText, Policy, SourceRegistry


def _day(value: str | None) -> date | None:
    return date.fromisoformat(value) if value else None


def load_registry(path: Path) -> SourceRegistry:
    data = json.loads(path.read_text(encoding='utf-8'))
    authorities = tuple(Authority(entry['id'], entry['name'], tuple(entry['domains'])) for entry in data['authorities'])
    texts = tuple(
        OfficialText(
            identifier=entry['id'],
            citation=entry['citation'],
            authority=entry['authority'],
            url=entry['url'],
            status=entry['status'],
            applies_from=_day(entry.get('applies_from')),
            applies_until=_day(entry.get('applies_until')),
            replaced_by=entry.get('replaced_by'),
            verified=date.fromisoformat(entry['verified']),
            note=entry.get('note', ''),
        )
        for entry in data['texts']
    )
    return SourceRegistry(authorities, texts, Policy(**data['policy']))
