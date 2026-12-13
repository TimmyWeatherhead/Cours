#!/usr/bin/env python3
"""Guard of the agents' web searches, called by Claude Code before each WebSearch (accord de Timmy, 2026-12-13).

Hook PreToolUse of tools/agents-ci-settings.json (workflow agents-new-course.yml).
Reads the event on standard input; a search that does not keep, through
« allowed_domains », to the recognised sites (tools/source-quality.json,
the authorities of tools/official-sources.json, the web sources of the
agents) is refused: exit code 2, reason on standard error, given to Claude.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from ai_agents import repository
from ai_agents.domain import search_refusal
from source_quality.repository import load_policy

BLOCK = 2


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    event = json.loads(sys.stdin.read() or '{}')
    recognised = repository.web_domains(root, repository.load_agents(root), load_policy(root))
    reason = search_refusal(event.get('tool_input', {}), recognised)
    if reason:
        print(reason, file=sys.stderr)
        return BLOCK
    return 0


if __name__ == '__main__':
    sys.exit(main())
