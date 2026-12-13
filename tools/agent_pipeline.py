#!/usr/bin/env python3
"""The agents' chain on a course dropped in a-valider/ (asked by Timmy, 2026-12-06).

Usage (from the workflow agents-new-course.yml):
    python3 tools/agent_pipeline.py plan              agents in order, with their passes
    python3 tools/agent_pipeline.py inbox             files waiting in a-valider/
    python3 tools/agent_pipeline.py prompt <base>     the prompt given to Claude
    python3 tools/agent_pipeline.py claude-args       the arguments of the Claude CLI (sites it may read included)
    python3 tools/agent_pipeline.py verify <base>     checks the result (nothing changed out of the course);
                                                      exits with 1 on a problem
    python3 tools/agent_pipeline.py commit-message <base>

Command line over the service ai_agents.pipeline; settings in
tools/agents-pipeline.json.
"""

from __future__ import annotations

import sys
from pathlib import Path

import check_format as cf
from ai_agents import pipeline, repository
from ai_agents.domain import PipelineSettings, chain, commit_header
from source_quality.repository import load_policy


def placed(root: Path, base: str, settings: PipelineSettings) -> list[str]:
    return pipeline.placed_courses(repository.changed_files(root, base), settings,
                                   lambda name: cf.is_course_file(Path(name)))


def main(arguments: list[str]) -> int:
    root = Path('.')
    agents, settings = repository.load_agents(root), repository.load_settings(root)
    command = arguments[0] if arguments else ''
    if command == 'plan':
        for step in chain(agents):
            print(f'{step.agent_id} {step.passes}')
    elif command == 'inbox':
        print('\n'.join(repository.inbox_files(root, settings)))
    elif command == 'prompt' and len(arguments) == 2:
        print(pipeline.prompt(repository.inbox_files(root, settings), chain(agents), settings, arguments[1], agents))
    elif command == 'claude-args':
        print(pipeline.claude_arguments(agents, settings, repository.web_domains(root, agents, load_policy(root))))
    elif command == 'verify' and len(arguments) == 2:
        courses = placed(root, arguments[1], settings)
        journals = [repository.load_journal(root, cf.JOURNAL_FILE, c) for c in courses]
        fingerprints = {c: cf.fingerprint(root / c) for c in courses}
        problems = pipeline.verify(repository.inbox_files(root, settings), journals, fingerprints,
                                   chain(agents), settings, repository.touched_files(root, arguments[1]))
        print('Cours rangés : ' + (', '.join(courses) or 'aucun'))
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1 if problems else 0
    elif command == 'commit-message' and len(arguments) == 2:
        print(commit_header(placed(root, arguments[1], settings), settings))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
