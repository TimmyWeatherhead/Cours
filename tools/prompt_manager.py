#!/usr/bin/env python3
"""Write the marked parts of the prompt manager (guide-redaction/gestionnaire-des-prompts-cours.md).

Run: python3 tools/prompt_manager.py [root] [--check] [--copy-to PATH] [--compare FOLDER]
  --check    fails if the document no longer follows the registry of the agents (CI)
  --copy-to  also writes the document there (MesAgents\\claude-code on Timmy's computer)
  --compare  lists the copies of FOLDER (MesAgents\\claude-code) missing or older than the repository
Settings: tools/prompt-manager.json; agents: tools/agents.json, chain of tools/agent_pipeline.py.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ai_agents.domain import chain
from ai_agents.repository import load_agents, load_settings as load_pipeline_settings
from prompt_manager import compare_copies, copied_files, fill, fingerprints, load_settings, local_fingerprints, render_blocks

FOLDER_END = '/'


def main(arguments: list[str]) -> int:
    parser = argparse.ArgumentParser(description='Gestionnaire des prompts de cours.')
    parser.add_argument('root', nargs='?', default='.')
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--copy-to', type=Path)
    parser.add_argument('--compare', type=Path)
    options = parser.parse_args(arguments)

    root = Path(options.root)
    settings = load_settings(root)
    agents = load_agents(root)
    agents_source = load_pipeline_settings(root).agents_dir.rstrip(FOLDER_END) + FOLDER_END
    blocks = render_blocks(agents, chain(agents), settings.copies, settings.local_only, agents_source)
    path = root / settings.document
    current = path.read_text(encoding='utf-8')
    text, findings = fill(current, blocks)
    for finding in findings:
        print(f'{settings.document} : {finding.code} : {finding.message}', file=sys.stderr)
    if findings:
        return 1

    if options.compare:
        expected = fingerprints(copied_files(root, settings.copies))
        stale = compare_copies(expected, local_fingerprints(options.compare, list(expected)))
        for finding in stale:
            print(f'{finding.code} : {finding.message}', file=sys.stderr)
        print(f'{len(expected) - len(stale)} copie(s) à jour sur {len(expected)}')
        return 1 if stale else 0
    if options.check:
        if text != current:
            print(f'{settings.document} n\'est pas à jour : lancer python3 tools/prompt_manager.py', file=sys.stderr)
            return 1
        return 0

    path.write_text(text, encoding='utf-8')
    print(f'{settings.document} : à jour')
    if options.copy_to:
        options.copy_to.parent.mkdir(parents=True, exist_ok=True)
        options.copy_to.write_text(text, encoding='utf-8')
        print(f'copie : {options.copy_to}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
