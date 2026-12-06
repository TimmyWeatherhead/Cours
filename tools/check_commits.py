#!/usr/bin/env python3
"""Check the commits of a pull request against the commit message rules.

Usage:
    python3 tools/check_commits.py <base-ref>

Rules (asked by Timmy): a Conventional Commits header, and Marklhor as the
only author, so no Co-Authored-By or Claude-Session line. Git's own merge
and revert headers are accepted. Exits with 1 when a commit breaks a rule.
"""

from __future__ import annotations

import re
import subprocess
import sys

TYPES = ('feat', 'fix', 'docs', 'style', 'refactor', 'perf', 'test', 'build', 'ci', 'chore', 'revert')
HEADER = re.compile(rf'^({"|".join(TYPES)})(\([a-z0-9-]+\))?!?: \S.{{0,71}}$')
GIT_HEADER = re.compile(r'^(Merge |Revert "|fixup! |squash! )')
FOREIGN_AUTHOR = re.compile(r'^(co-authored-by|claude-session):', re.I | re.M)
RECORD, FIELD = '\x1e', '\x1f'


def problems(message: str) -> list[str]:
    """The codes of the rules a commit message breaks: 'header', 'co-author'."""
    header = message.split('\n', 1)[0].strip()
    found = []
    if not GIT_HEADER.match(header) and not HEADER.match(header):
        found.append('header')
    if FOREIGN_AUTHOR.search(message):
        found.append('co-author')
    return found


def main(arguments: list[str]) -> int:
    if not arguments:
        print('Usage : python3 tools/check_commits.py <base>', file=sys.stderr)
        return 2
    log = subprocess.run(['git', 'log', f'--format=%h{FIELD}%B{RECORD}', f'{arguments[0]}..HEAD'],
                         capture_output=True, text=True, check=True).stdout
    failures = 0
    for record in filter(None, (r.strip() for r in log.split(RECORD))):
        commit, message = record.split(FIELD, 1)
        if found := problems(message):
            failures += 1
            print(f'{commit} « {message.splitlines()[0]} » : {", ".join(found)}', file=sys.stderr)
    if failures:
        print('Commits attendus : en-tête conventionnel (feat:, fix:…), sans ligne Co-Authored-By.', file=sys.stderr)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
