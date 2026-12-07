#!/usr/bin/env python3
"""Write the Claude Code agent files from the agents' registry.

Usage:
    python3 tools/agent_definitions.py [--check] [--root .]

Each agent of tools/agents.json gets .claude/agents/<id>.md (service
ai_agents.definitions). --check lists what is missing, different or no
longer in the registry, and exits with 1 (CI).
"""

from __future__ import annotations

import sys
from pathlib import Path

from ai_agents import definitions, repository
from ai_agents.domain import AgentProfile, PipelineSettings
from source_quality.domain import SourcePolicy
from source_quality.repository import load_policy


def main(arguments: list[str], agents: list[AgentProfile] | None = None,
         settings: PipelineSettings | None = None, policy: SourcePolicy | None = None) -> int:
    root = Path(arguments[arguments.index('--root') + 1]) if '--root' in arguments else Path('.')
    agents = agents if agents is not None else repository.load_agents(root)
    settings = settings if settings is not None else repository.load_settings(root)
    policy = policy if policy is not None else load_policy(root)
    expected = definitions.expected_files(agents, settings, policy)
    if '--check' in arguments:
        problems = definitions.stale(expected, repository.read_agent_files(root, settings))
        for problem in problems:
            print(problem, file=sys.stderr)
        if problems:
            print(f'Fichiers d\'agents à régénérer : {definitions.GENERATOR}', file=sys.stderr)
        return 1 if problems else 0
    repository.replace_agent_files(root, settings, expected)
    print(f'{len(agents)} fichiers d\'agents écrits dans {settings.agents_dir}/.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
