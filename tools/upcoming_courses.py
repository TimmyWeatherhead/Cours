#!/usr/bin/env python3
"""Write the list of upcoming courses (format-rules.json, section « upcoming_courses »).

Run: python3 tools/upcoming_courses.py [root] [--check] [--link] [--copy-to PATH]
  --check    fails if a course is not classified, is written but still « à venir », or if the list is not up to date (CI)
  --link     replaces the « à venir » lines of the written courses by links, drops their classification, then writes the list
  --copy-to  also writes the list there (the folder « nouveaux cours à valider » of Timmy's computer)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from upcoming_courses import (
    gather,
    link_written,
    load_classifications,
    load_rules,
    published_courses,
    read_repository,
    render,
    review_written,
    save_classifications,
)


def main(arguments: list[str]) -> int:
    parser = argparse.ArgumentParser(description='Liste des cours à venir.')
    parser.add_argument('root', nargs='?', default='.')
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--link', action='store_true')
    parser.add_argument('--copy-to', type=Path)
    options = parser.parse_args(arguments)

    root = Path(options.root)
    format_rules = json.loads((root / 'tools/format-rules.json').read_text(encoding='utf-8'))
    rules = load_rules(format_rules['upcoming_courses'])
    # tools/ is always skipped, even when another repository keeps its own list of folders.
    skipped = tuple(dict.fromkeys([*format_rules.get('skipped_folders', []), 'tools']))
    classifications_path = root / rules.classifications
    mentions, files = read_repository(root, rules, skipped)
    classifications = load_classifications(classifications_path)
    courses, _ = gather(mentions, classifications, files)
    links, _ = review_written(courses, published_courses(root, files))

    if options.link and links:
        for file in sorted({mention.file for course in courses if course.name in links for mention in course.mentions}):
            path = root / file
            path.write_text(link_written(path.read_text(encoding='utf-8'), file, links, rules), encoding='utf-8')
            print(f'{file} : cours écrits reliés')
        linked = set(links)
        save_classifications(classifications_path, tuple(item for item in classifications if item.name not in linked))
        mentions, files = read_repository(root, rules, skipped)
        classifications = load_classifications(classifications_path)

    courses, findings = gather(mentions, classifications, files)
    findings += review_written(courses, published_courses(root, files))[1]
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
