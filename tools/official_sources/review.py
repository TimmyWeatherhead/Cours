"""Application service: the weekly review of the registry.

Lists the texts whose verification falls due soon (older than
« warn_after_days ») and the texts that stop applying within « horizon_days »,
so that the agent re-verifies them before the checker blocks.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta

from .domain import OfficialText, SourceRegistry


@dataclass(frozen=True)
class Review:
    due: list[OfficialText]
    ending: list[OfficialText]
    markdown: str


def review_report(registry: SourceRegistry, day: date) -> Review:
    policy = registry.policy
    due = [entry for entry in registry.texts if entry.needs_review(day, policy.warn_after_days)]
    ending = [entry for entry in registry.texts if entry.ends_within(day, policy.horizon_days)]
    lines = [f'# Sources officielles à revérifier ({day.isoformat()})', '']
    if not due and not ending:
        lines.append('Rien à revérifier : tous les textes du registre sont vérifiés et aucun ne cesse bientôt de s\'appliquer.')
    if due:
        lines += ['## Vérification à refaire', '']
        for entry in due:
            limit = entry.verified + timedelta(days=policy.max_age_days)
            lines.append(f'- {entry.citation} : vérifié le {entry.verified.isoformat()}, '
                         f'à revérifier avant le {limit.isoformat()} ({entry.url})')
        lines.append('')
    if ending:
        lines += ['## Fin d\'application proche', '']
        for entry in ending:
            replacement = registry.by_id(entry.replaced_by or '')
            then = f' ; ensuite : {replacement.citation}' if replacement else ''
            lines.append(f'- {entry.citation} : s\'applique jusqu\'au {entry.applies_until.isoformat()}{then}')
        lines.append('')
    return Review(due, ending, '\n'.join(lines))
