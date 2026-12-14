"""Infrastructure: the rules (format-rules.json), the classification file and the Markdown files of the repository."""

from __future__ import annotations

import json
from pathlib import Path

from .domain import Classification, Mention, UpcomingRules, read_mentions


def load_rules(section: dict) -> UpcomingRules:
    return UpcomingRules(
        key=section['key'],
        output=section['output'],
        classifications=section['classifications'],
        labels=dict(section['labels']),
    )


def load_classifications(path: Path) -> tuple[Classification, ...]:
    data = json.loads(path.read_text(encoding='utf-8'))
    return tuple(
        Classification(item['name'], item['subject'], item['grade'], tuple(item.get('written', ())))
        for item in data['courses']
    )


def markdown_files(root: Path, skipped_folders: tuple[str, ...]) -> list[str]:
    """Every Markdown file of the repository, without hidden folders and the skipped folders (tools, tests…)."""
    files = []
    for path in root.rglob('*.md'):
        parts = path.relative_to(root).parts
        if any(part.startswith('.') for part in parts) or parts[0] in skipped_folders:
            continue
        files.append(path.relative_to(root).as_posix())
    return sorted(files)


def read_repository(root: Path, rules: UpcomingRules, skipped_folders: tuple[str, ...]) -> tuple[tuple[Mention, ...], set[str]]:
    files = markdown_files(root, skipped_folders)
    mentions: list[Mention] = []
    for file in files:
        if file != rules.output:
            mentions += read_mentions((root / file).read_text(encoding='utf-8'), file, rules)
    return tuple(mentions), set(files)
