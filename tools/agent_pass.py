#!/usr/bin/env python3
"""Record one pass of an AI agent on a course in the agents' journal.

Usage:
    python3 tools/agent_pass.py <agent> <course.md> "<findings>" [--root .]

The pass gets the next number, today's date, the focus of that pass (from
tools/agents.json) and the fingerprint of the course as it is now: the
checker then knows whether the course changed after its last pass.
"""

from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path

import check_format as cf


def record(root: Path, agent_id: str, course: str, findings: str, date: str | None = None) -> dict:
    """Append the next pass of the agent on the course; returns the new journal entry."""
    entry = cf.agent(agent_id)
    if not findings.strip():
        raise ValueError('une passe doit dire ce que l\'agent a relu et corrigé')
    path = root / cf.JOURNAL_FILE
    journal = json.loads(path.read_text(encoding='utf-8')) if path.is_file() else {'courses': {}}
    passes = journal.setdefault('courses', {}).setdefault(course, [])
    number = 1 + sum(1 for p in passes if p.get('agent') == agent_id)
    new = {
        'agent': agent_id,
        'pass': number,
        'date': date or datetime.date.today().isoformat(),
        'focus': entry['focus'][(number - 1) % len(entry['focus'])],
        'findings': findings.strip(),
        'fingerprint': cf.fingerprint(root / course),
    }
    passes.append(new)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(journal, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return new


def main(arguments: list[str]) -> int:
    root = Path('.')
    if '--root' in arguments:
        i = arguments.index('--root')
        root = Path(arguments[i + 1])
        arguments = arguments[:i] + arguments[i + 2:]
    if len(arguments) != 3:
        print(__doc__)
        return 2
    agent_id, course, findings = arguments
    new = record(root.resolve(), agent_id, Path(course).as_posix(), findings)
    print(f'{course} : passe {new["pass"]} de « {agent_id} » enregistrée ({new["fingerprint"]}).')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
