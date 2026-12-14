#!/usr/bin/env python3
"""Write the list of upcoming courses (format-rules.json, section « upcoming_courses »).

Run: python3 tools/upcoming_courses.py [root] [--check] [--copy-to PATH]
  --check    fails if a course is not classified or if the list is not up to date (CI)
  --copy-to  also writes the list there (the folder « nouveaux cours à valider » of Timmy's computer)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from upcoming_courses import gather, load_classifications, load_rules, read_repository, render


def main(arguments: list[str]) -> int:
    parser = argparse.ArgumentParser(description='Liste des cours à venir.')
    parser.add_argument('root', nargs='?', default='.')
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--copy-to', type=Path)
    options = parser.parse_args(arguments)

    root = Path(options.root)
    format_rules = json.loads((root / 'tools/format-rules.json').read_text(encoding='utf-8'))
    rules = load_rules(format_rules['upcoming_courses'])
    # tools/ is always skipped, even when another repository keeps its own list of folders.
    skipped = tuple(dict.fromkeys([*format_rules.get('skipped_folders', []), 'tools']))
    mentions, files = read_repository(root, rules, skipped)
    courses, findings = gather(mentions, load_classifications(root / rules.classifications), files)
    text = render(courses, rules)
    output = root / rules.output

    for finding in findings:
        print(f'{finding.code} : {finding.message}', file=sys.stderr)
    if options.check:
        current = output.read_text(encoding='utf-8') if output.exists() else None
        if current != text:
            print(f'{rules.output} n\'est pas à jour : lancer python3 tools/upcoming_courses.py', file=sys.stderr)
            return 1
        return 1 if findings else 0

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding='utf-8')
    print(f'{rules.output} : {len(courses)} cours à venir')
    if options.copy_to:
        options.copy_to.parent.mkdir(parents=True, exist_ok=True)
        options.copy_to.write_text(text, encoding='utf-8')
        print(f'copie : {options.copy_to}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
