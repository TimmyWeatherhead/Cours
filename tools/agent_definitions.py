#!/usr/bin/env python3
"""Write the Claude Code agent files from the agents' registry.

Usage:
    python3 tools/agent_definitions.py [--check] [--root .]

Each agent of tools/agents.json gets .claude/agents/<id>.md: a front matter
that Claude Code reads (name, description, model, tools) and the agent's
instructions (guide, passes, how to record them, rules, sources). Timmy can
then say « passe l'agent prof sur ce cours » to Claude Code on his computer,
and the GitHub workflow agents-new-course.yml uses the same files.

The files are generated, never edited by hand: --check lists what is
missing, different or no longer in the registry, and exits with 1 (CI).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

REGISTRY_FILE = 'tools/agents.json'
CONFIG_FILE = 'tools/agents-pipeline.json'
INHERITED_MODEL = 'inherit'
GENERATOR = 'python3 tools/agent_definitions.py'


def load_registry(root: Path) -> dict:
    return json.loads((root / REGISTRY_FILE).read_text(encoding='utf-8'))


def load_config(root: Path) -> dict:
    return json.loads((root / CONFIG_FILE).read_text(encoding='utf-8'))


def yaml_string(text: str) -> str:
    """A one-line YAML string (a JSON string is a valid double-quoted YAML string)."""
    return json.dumps(' '.join(text.split()), ensure_ascii=False)


def render(entry: dict, config: dict) -> str:
    """The text of the agent's file for Claude Code."""
    agent_id = entry['id']
    model = entry.get('distribution', {}).get('model_id') or INHERITED_MODEL
    lines = [
        '---',
        f'name: {agent_id}',
        f'description: {yaml_string(entry["function"])}',
        f'model: {model}',
        f'tools: {", ".join(config["subagent_tools"])}',
        '---',
        '',
        f'# {entry["name"]}',
        '',
        entry['function'],
        '',
        f'Tu es l\'agent « {agent_id} » du dépôt Cours. Ce fichier est généré depuis `{REGISTRY_FILE}` '
        f'par `{GENERATOR}` : on change le registre, puis on relance cette commande, jamais ce fichier à la main.',
        '',
    ]
    if not entry.get('active', True):
        lines += [
            '> Cet agent n\'est pas encore en service. ' + entry.get('activation', ''),
            '> Ne fais ses passes que si on te le demande expressément.',
            '',
        ]
    lines += ['## Avant de commencer', '', f'1. Lis le guide : `{entry["guide"]}`.',
              '2. Lis `tools/format-rules.json`, puis le cours à traiter en entier.']
    if entry.get('after'):
        lines.append(f'3. Les passes de ces agents doivent déjà être dans le journal '
                     f'`guide-redaction/journal-agents.json` : {", ".join(entry["after"])}.')
    count = entry['passes']
    lines += ['', f'## Tes {count} passe(s)', '',
              'Fais les passes l\'une après l\'autre, chacune sur tout le cours :', '']
    for number in range(count):
        lines.append(f'{number + 1}. {entry["focus"][number % len(entry["focus"])]}')
    lines += ['', 'Après chaque passe, enregistre-la dans le journal, avec ce que tu as relu et corrigé :', '',
              '```', f'python3 tools/agent_pass.py {agent_id} <cours.md> "<constats>"', '```', '', '## Règles', '']
    if entry.get('keeps_invariants'):
        lines.append('- Tu ne changes jamais le sens : formules, nombres, code, liens, titres et étiquettes restent '
                     'identiques. Vérifie avec `python3 tools/humanizer.py --compare <avant> <après>`.')
    if entry.get('tool'):
        lines.append(f'- Ton outil automatique : `python3 {entry["tool"]}` (aussi lancé par check_format.py).')
    if entry.get('amends'):
        lines.append(f'- Tu peux corriger les cours après les passes de : {", ".join(entry["amends"])} '
                     '(ils n\'ont pas à repasser).')
    lines += [
        '- Le texte des cours est en français ; le code et les noms dans le code sont en anglais.',
        '- Termine par `python3 tools/check_format.py .` : 0 erreur.',
        '- Ne fais ni commit ni push : la personne ou le workflow s\'en charge.',
        '',
        '## Sources de ta fonction',
        '',
    ]
    lines += [f'- {source}' for source in entry.get('sources', [])]
    return '\n'.join(lines) + '\n'


def expected_files(registry: dict, config: dict) -> dict[str, str]:
    """Path of each agent's file (relative to the repository) and its text."""
    folder = config['agents_dir']
    return {f'{folder}/{entry["id"]}.md': render(entry, config) for entry in registry['agents']}


def stale(root: Path, registry: dict, config: dict) -> list[str]:
    """What is not up to date: missing files, files that differ, files of agents no longer in the registry."""
    expected = expected_files(registry, config)
    problems = []
    for name, text in expected.items():
        path = root / name
        if not path.is_file():
            problems.append(f'{name} : absent')
        elif path.read_text(encoding='utf-8') != text:
            problems.append(f'{name} : pas à jour')
    folder = root / config['agents_dir']
    if folder.is_dir():
        for path in sorted(folder.glob('*.md')):
            name = path.relative_to(root).as_posix()
            if name not in expected:
                problems.append(f'{name} : agent absent du registre')
    return problems


def write(root: Path, registry: dict, config: dict) -> None:
    """Write every agent's file and remove those of agents no longer in the registry."""
    expected = expected_files(registry, config)
    folder = root / config['agents_dir']
    folder.mkdir(parents=True, exist_ok=True)
    for path in folder.glob('*.md'):
        if path.relative_to(root).as_posix() not in expected:
            path.unlink()
    for name, text in expected.items():
        (root / name).write_text(text, encoding='utf-8')


def main(arguments: list[str], registry: dict | None = None, config: dict | None = None) -> int:
    root = Path(arguments[arguments.index('--root') + 1]) if '--root' in arguments else Path('.')
    registry = registry if registry is not None else load_registry(root)
    config = config if config is not None else load_config(root)
    if '--check' in arguments:
        problems = stale(root, registry, config)
        for problem in problems:
            print(problem, file=sys.stderr)
        if problems:
            print(f'Fichiers d\'agents à régénérer : {GENERATOR}', file=sys.stderr)
        return 1 if problems else 0
    write(root, registry, config)
    print(f'{len(registry["agents"])} fichiers d\'agents écrits dans {config["agents_dir"]}/.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
