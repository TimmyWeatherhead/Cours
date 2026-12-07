"""Domain of the prompt library: the groups of prompts.md and their review.

prompts.md has a « ## Name » title per group, then « - key : value » lines:
a description, whether the front matter of the files is kept (the AI agents
of Claude Code need theirs) and one « prompt » line per file, as a Markdown
link. The library is the aggregate: it keeps its own invariants (each group
described and not empty, no group or file twice) and, reviewed against the
files of the repository, says which listed file is missing and which prompt
of the repository is forgotten.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from fnmatch import fnmatchcase

LINE = 'prompts-ligne'
KEY = 'prompts-cle'
LINK = 'prompts-lien'
DESCRIPTION = 'prompts-description'
EMPTY = 'prompts-vide'
TWICE = 'prompts-doublon'
FORGOTTEN = 'prompts-absent'

_GROUP_TITLE = re.compile(r'^##[ \t]+(.+?)[ \t]*$')
_KEY_LINE = re.compile(r'^[-*][ \t]+([^:]+?)[ \t]*:[ \t]*(.+?)[ \t]*$')
_LIST_LINE = re.compile(r'^[-*][ \t]')
_MARKDOWN_LINK = re.compile(r'^\[([^\]]+)\]\(([^)\s]+)\)$')


@dataclass(frozen=True)
class PromptRules:
    """The words of prompts.md and the patterns of the files that are prompts (format-rules.json)."""

    file: str
    description_key: str
    prompt_key: str
    front_matter_key: str
    keep_value: str
    drop_value: str
    patterns: tuple[str, ...]
    not_prompts: tuple[str, ...]


@dataclass(frozen=True)
class PromptLink:
    title: str
    path: str
    line: int


@dataclass(frozen=True)
class PromptGroup:
    name: str
    line: int
    description: str | None
    keep_front_matter: bool
    prompts: tuple[PromptLink, ...]


@dataclass(frozen=True)
class PromptLibrary:
    groups: tuple[PromptGroup, ...]

    def links(self) -> tuple[PromptLink, ...]:
        return tuple(link for group in self.groups for link in group.prompts)


@dataclass(frozen=True)
class Finding:
    code: str
    line: int
    message: str


def _plain(word: str) -> str:
    decomposed = unicodedata.normalize('NFD', word.strip().lower())
    return ''.join(char for char in decomposed if not unicodedata.combining(char))


def read_library(text: str, rules: PromptRules) -> tuple[PromptLibrary, list[Finding]]:
    """The groups of prompts.md, in the order of the file, and the problems of its lines."""
    findings: list[Finding] = []
    groups: list[PromptGroup] = []
    current: dict | None = None
    keys = {_plain(rules.description_key): 'description', _plain(rules.prompt_key): 'prompt', _plain(rules.front_matter_key): 'front_matter'}
    choices = {_plain(rules.keep_value): True, _plain(rules.drop_value): False}

    def close() -> None:
        if current is not None:
            groups.append(PromptGroup(current['name'], current['line'], current['description'], current['keep'], tuple(current['prompts'])))

    for number, raw in enumerate(text.split('\n'), start=1):
        title = _GROUP_TITLE.match(raw)
        if title:
            close()
            current = {'name': title.group(1), 'line': number, 'description': None, 'keep': False, 'prompts': []}
            continue
        if current is None or not raw.strip():
            continue
        keyed = _KEY_LINE.match(raw)
        if not keyed:
            if _LIST_LINE.match(raw):
                findings.append(Finding(LINE, number, 'ligne de liste sans « clé : valeur »'))
            continue
        key = keys.get(_plain(keyed.group(1)))
        value = keyed.group(2)
        if key is None:
            allowed = ', '.join((rules.description_key, rules.front_matter_key, rules.prompt_key))
            findings.append(Finding(KEY, number, f'clé « {keyed.group(1)} » inconnue ; clés possibles : {allowed}'))
        elif key == 'description':
            current['description'] = value
        elif key == 'front_matter':
            if _plain(value) not in choices:
                findings.append(Finding(KEY, number, f'« {rules.front_matter_key} » vaut « {rules.keep_value} » ou « {rules.drop_value} »'))
            else:
                current['keep'] = choices[_plain(value)]
        else:
            link = _MARKDOWN_LINK.match(value)
            if link is None:
                findings.append(Finding(LINK, number, f'« {rules.prompt_key} » attend un lien [titre](chemin du fichier)'))
            else:
                current['prompts'].append(PromptLink(link.group(1), link.group(2), number))
    close()
    return PromptLibrary(tuple(groups)), findings


def expected_prompts(files: set[str], rules: PromptRules) -> set[str]:
    """The files of the repository that are prompts and must be in the library."""
    return {
        path for path in files
        if path.rsplit('/', 1)[-1] not in rules.not_prompts
        and any(fnmatchcase(path, pattern) for pattern in rules.patterns)
    }


def review(library: PromptLibrary, files: set[str], expected: set[str]) -> list[Finding]:
    """The invariants of the library, and its links checked against the files of the repository."""
    findings: list[Finding] = []
    names: set[str] = set()
    for group in library.groups:
        if _plain(group.name) in names:
            findings.append(Finding(TWICE, group.line, f'le groupe « {group.name} » est déjà écrit plus haut'))
        names.add(_plain(group.name))
        if group.description is None:
            findings.append(Finding(DESCRIPTION, group.line, f'« {group.name} » : ligne « description : … » absente'))
        if not group.prompts:
            findings.append(Finding(EMPTY, group.line, f'« {group.name} » : aucun prompt'))
    listed: set[str] = set()
    for link in library.links():
        if link.path in listed:
            findings.append(Finding(TWICE, link.line, f'{link.path} est déjà listé plus haut'))
        listed.add(link.path)
        if link.path not in files:
            findings.append(Finding(LINK, link.line, f'{link.path} : fichier introuvable'))
    for path in sorted(expected - listed):
        findings.append(Finding(FORGOTTEN, 1, f'{path} est un prompt du dépôt : ajoute une ligne « prompt : [titre]({path}) »'))
    return findings
