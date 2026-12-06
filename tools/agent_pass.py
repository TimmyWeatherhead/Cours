#!/usr/bin/env python3
"""Record one pass of an AI agent on a course in the agents' journal.

Usage:
    python3 tools/agent_pass.py <agent> <course.md> "<findings>" [--root .]

The pass gets the next number, today's date, the focus of that pass (from
tools/agents.json) and the fingerprint of the course as it is now: the
checker then knows whether the course changed after its last pass. It also
gets the fingerprint of the course's invariants (formulas, numbers, code,
links, titles: tools/humanizer.py); an older pass without it gets it back
when its text is the current one or the one git last recorded, so that the
checker can tell whether an agent that must keep the meaning changed it.
An agent that reads the drawings (« watches »: « drawings », the drawings
agent) also records the fingerprint of the course and of its drawings.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import check_format as cf
import humanizer


def record(root: Path, agent_id: str, course: str, findings: str, date: str | None = None) -> dict:
    """Append the next pass of the agent on the course; returns the new journal entry."""
    entry = cf.agent(agent_id)
    if not findings.strip():
        raise ValueError('une passe doit dire ce que l\'agent a relu et corrigé')
    path = root / cf.JOURNAL_FILE
    journal = json.loads(path.read_text(encoding='utf-8')) if path.is_file() else {'courses': {}}
    passes = journal.setdefault('courses', {}).setdefault(course, [])
    backfill_invariants(root, course, passes)
    number = 1 + sum(1 for p in passes if p.get('agent') == agent_id)
    new = {
        'agent': agent_id,
        'pass': number,
        'date': date or datetime.date.today().isoformat(),
        'focus': entry['focus'][(number - 1) % len(entry['focus'])],
        'findings': findings.strip(),
        'fingerprint': cf.fingerprint(root / course),
        'invariants': humanizer.invariants_fingerprint((root / course).read_text(encoding='utf-8')),
    }
    if entry.get('watches') == cf.WATCHES_DRAWINGS:
        new['drawings'] = cf.drawings_fingerprint(root, course)
    passes.append(new)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(journal, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return new


def backfill_invariants(root: Path, course: str, passes: list[dict]) -> None:
    """Give the invariants' fingerprint to the older passes made on the current text or on the text of the last commit."""
    texts = [(root / course).read_bytes()]
    shown = subprocess.run(['git', 'show', f'HEAD:{course}'], cwd=root, capture_output=True, check=False)
    if shown.returncode == 0:
        texts.append(shown.stdout)
    known = {hashlib.sha256(text).hexdigest()[: cf.FINGERPRINT_LENGTH]: text.decode('utf-8') for text in texts}
    for p in passes:
        if 'invariants' not in p and p.get('fingerprint') in known:
            p['invariants'] = humanizer.invariants_fingerprint(known[p['fingerprint']])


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
