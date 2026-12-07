"""Infrastructure: the rules from tools/format-rules.json (section « prompts ») and the files of the repository."""

from __future__ import annotations

from pathlib import Path

from .domain import PromptRules


def load_rules(section: dict) -> PromptRules:
    keys = section['keys']
    values = section['front_matter_values']
    return PromptRules(
        file=section['file'],
        description_key=keys['description'],
        prompt_key=keys['prompt'],
        front_matter_key=keys['front_matter'],
        keep_value=values['keep'],
        drop_value=values['drop'],
        patterns=tuple(section['patterns']),
        not_prompts=tuple(section['not_prompts']),
    )


def repository_files(root: Path) -> set[str]:
    """Every Markdown file of the repository, hidden folders included (.claude/agents), but not .git."""
    return {
        path.relative_to(root).as_posix()
        for path in root.rglob('*.md')
        if '.git' not in path.relative_to(root).parts
    }
