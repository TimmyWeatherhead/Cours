#!/usr/bin/env python3
"""Look for hidden instructions in the files dropped for the agents (asked by Timmy, 2026-12-13).

Usage (from the workflow agents-new-course.yml, before Claude reads anything):
    python3 tools/prompt_guard.py [--root .] [--report rapport.md] <file> [<file>…]

Exits with 1 when a file holds an order given to an AI, an HTML comment
that speaks to an agent, an invisible character or a long encoded block
(service injection_guard, rules in tools/prompt-guard.json). The report,
in French, is posted on the pull request by the workflow.
"""

from __future__ import annotations

import sys
from pathlib import Path

from injection_guard.repository import RULES_FILE, load_rules, scan_files


def option(arguments: list[str], name: str) -> str | None:
    return arguments[arguments.index(name) + 1] if name in arguments else None


def main(arguments: list[str]) -> int:
    root = Path(option(arguments, '--root') or '.')
    report = option(arguments, '--report')
    values = {option(arguments, name) for name in ('--root', '--report')}
    paths = [a for a in arguments if not a.startswith('--') and a not in values]
    findings = scan_files(root, paths, load_rules(root))
    if not findings:
        print(f'Aucune consigne cachée dans {len(paths)} fichier(s) déposé(s).')
        return 0
    lines = ['Les agents ne sont pas passés : un fichier déposé contient ce qui ressemble à une consigne '
             'cachée pour une IA (injection de prompt).', '']
    lines += [f'- `{finding}`' for finding in findings]
    lines += ['', f'Retire ou reformule ces passages, puis pousse à nouveau (règles : `{RULES_FILE}`).']
    text = '\n'.join(lines) + '\n'
    print(text, file=sys.stderr)
    if report:
        Path(report).write_text(text, encoding='utf-8')
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
