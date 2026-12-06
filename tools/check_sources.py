"""Weekly review of the official sources registry (tools/official-sources.json).

Lists the official texts whose verification falls due soon and those that
stop applying within the year, so that the official sources agent
re-verifies them before the checker blocks (asked by Timmy on 2026-12-06:
the agent must always be up to date).

The report goes to verif-sources.md in the given folder, to the standard
output and to the summary of the GitHub run ($GITHUB_STEP_SUMMARY); the
Monday workflow posts it as the GitHub issue « Sources officielles à
revérifier ». Nothing is blocked unless --strict is given.

Usage: python3 tools/check_sources.py [folder] [--date YYYY-MM-DD] [--strict]
"""

from __future__ import annotations

import os
import sys
from datetime import date
from pathlib import Path

from official_sources import load_registry, review_report

REGISTRY_FILE = Path(__file__).with_name('official-sources.json')
REPORT_FILE = 'verif-sources.md'


def option(arguments: list[str], name: str) -> str | None:
    if name not in arguments:
        return None
    return arguments[arguments.index(name) + 1]


def main(arguments: list[str]) -> int:
    day_text = option(arguments, '--date')
    day = date.fromisoformat(day_text) if day_text else date.today()
    positional = [a for i, a in enumerate(arguments) if not a.startswith('--') and (i == 0 or arguments[i - 1] != '--date')]
    folder = Path(positional[0] if positional else '.')
    review = review_report(load_registry(REGISTRY_FILE), day)
    (folder / REPORT_FILE).write_text(review.markdown + '\n', encoding='utf-8')
    print(review.markdown)
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        with open(summary, 'a', encoding='utf-8') as handle:
            handle.write(review.markdown + '\n')
    return 1 if '--strict' in arguments and review.due else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
