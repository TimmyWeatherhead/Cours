#!/usr/bin/env python3
"""Rewrite the generated section of the progression pages by track (tracks.progression in format-rules.json).

Run: python3 tools/track_progression.py [root]
"""

from __future__ import annotations

import sys
from pathlib import Path

import check_format as cf


def main(arguments: list[str]) -> int:
    root = Path(arguments[0]) if arguments else Path('.')
    for page in cf.TRACK_PAGES:
        path = root / page['page']
        text = path.read_text(encoding='utf-8')
        updated = cf.replace_progression_section(text, cf.track_progression_section(root, page))
        if updated is None:
            print(f'{page["page"]} : partie « {cf.TRACK_PROGRESSION["section"]} » absente', file=sys.stderr)
            return 1
        path.write_text(updated, encoding='utf-8')
        print(f'{page["page"]} : à jour')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
