#!/usr/bin/env python3
"""Check that the document on the order and structure of a course is up to date (format-rules.json, « course_structure »).

Run: python3 tools/course_structure_guide.py [root] [--copy-to PATH]
  fails (CI) if the document no longer cites an element of the rules, the
  sections in their order, or a code of the verifier on the structure;
  --copy-to  also copies the document there (the folder « nouveaux cours à valider » of Timmy's computer)
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from course_structure import elements_from_rules, load_rules, read_codes, review


def main(arguments: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Document « ordonnancement et structure d'un cours ».")
    parser.add_argument('root', nargs='?', default='.')
    parser.add_argument('--copy-to', type=Path)
    options = parser.parse_args(arguments)

    root = Path(options.root)
    format_rules = json.loads((root / 'tools/format-rules.json').read_text(encoding='utf-8'))
    rules = load_rules(format_rules['course_structure'])
    guide_path = root / rules.guide
    if not guide_path.exists():
        print(f'{rules.guide} est introuvable', file=sys.stderr)
        return 1

    elements, findings = elements_from_rules(format_rules, rules.rule_paths)
    findings += review(guide_path.read_text(encoding='utf-8'), elements, format_rules, rules, read_codes(root, rules))
    for finding in findings:
        print(f'{rules.guide} : {finding.code} : {finding.message}', file=sys.stderr)
    if findings:
        return 1
    print(f'{rules.guide} : à jour ({len(elements)} éléments des règles)')
    if options.copy_to:
        options.copy_to.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(guide_path, options.copy_to)
        print(f'copie : {options.copy_to}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
