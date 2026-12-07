#!/usr/bin/env python3
"""Monday upkeep of the agents (asked by Timmy on 2026-12-06).

Joins the review of the official texts (tools/official-sources.json, due
for verification or ending soon) and the dead web sources of the agents
(verif-liens.json written by tools/check_links.py --sources-only). Writes
the issue « Sources des agents à revérifier » (verif-agents.md) and, when
there is work, the prompt given to Claude (agents-maintenance-prompt.md),
written by the service ai_agents.maintenance:
the official sources agent re-verifies the texts, dead sources are replaced
by the same page at its new address, then the agent files are generated
again. The workflow check-sources.yml then opens a pull request; nothing is
merged without Timmy.

Usage: python3 tools/agents_maintenance.py [folder] [--date YYYY-MM-DD]
"""

from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

from official_sources import load_registry, review_report

import check_links
from ai_agents.maintenance import issue, prompt

ISSUE_FILE = 'verif-agents.md'
PROMPT_FILE = 'agents-maintenance-prompt.md'
LINKS_REPORT = 'verif-liens.json'
REGISTRY_FILE = Path(__file__).with_name('official-sources.json')


def main(arguments: list[str]) -> int:
    day = date.fromisoformat(arguments[arguments.index('--date') + 1]) if '--date' in arguments else date.today()
    positional = [a for i, a in enumerate(arguments) if not a.startswith('--') and (i == 0 or arguments[i - 1] != '--date')]
    folder = Path(positional[0] if positional else '.')
    review = review_report(load_registry(REGISTRY_FILE), day)
    report = folder / LINKS_REPORT
    dead = json.loads(report.read_text(encoding='utf-8')).get('agent_sources_broken', []) if report.is_file() else []
    where = check_links.agent_sources(folder)
    broken = {url: where.get(url, []) for url in dead}
    (folder / ISSUE_FILE).write_text(issue(review, broken), encoding='utf-8')
    (folder / PROMPT_FILE).write_text(prompt(review, broken), encoding='utf-8')
    print(issue(review, broken))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
