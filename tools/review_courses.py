#!/usr/bin/env python3
"""Show every rule a course still breaks before its thread is enrolled (asked by Timmy, 2026-12-18).

Usage:
    python3 tools/review_courses.py <folder or course.md>... [--root .] [--summary]

Reads the courses as if they were enrolled in every section of
tools/format-rules.json: the rules of the rework (tools/course_revision/) and
the older ones that are enrolled thread by thread (traps, exercises, size,
welcome, proofs, programme, steps). It changes nothing and no workflow runs it: a
thread that passes is then enrolled, and check_format.py keeps it so.
--summary counts the findings per code instead of listing them.

Exit status: 0 nothing to rework, 1 findings, 2 no course found.
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from dataclasses import replace
from pathlib import Path

import check_format as cf
import course_size
import course_traps
import course_welcome
import exercise_levels


def review_older_rules(course: cf.Course, root: Path, report: cf.Report) -> None:
    """The rules that check_format.py only applies to enrolled courses, applied to this one."""
    name = Path(course.name).as_posix()
    section = course_traps.traps_section(course.text, cf.SECTION['traps'])
    line = section[0][0] if section else 1
    for finding in course_traps.review(cf.trap_names(section), cf.COURSE_TRAPS):
        report.error(finding.code, course.name, line, finding.message)
    for finding in exercise_levels.review(course.text, cf.EXERCISE_LEVELS):
        report.error(finding.code, course.name, finding.line, finding.message)
    for finding in course_size.review(name, course.path.stat().st_size, replace(cf.COURSE_SIZE, folders=(name,))):
        report.error(finding.code, course.name, 1, finding.message)
    for finding in course_welcome.review(course.text, cf.COURSE_WELCOME):
        report.error(finding.code, course.name, finding.line, finding.message)
    cf.check_writing(course, report, formulas=not cf.is_maths_chapter(course.path, root))
    cf.check_demonstration_reasoning(course, report)
    cf.check_function_demonstrations(course, report)
    cf.check_explanations(course, report)
    cf.check_justified_steps(course, report)
    cf.check_proof_sources(course, report, True)
    cf.check_formula_proofs(course, report)


def review_course(course: cf.Course, root: Path, scale: cf.level_text.GradeScale) -> cf.Report:
    report = cf.Report(courses=1)
    cf.check_course_revision(course, scale, report)
    if course.header.get(cf.COURSE_IDS.field) or not set(Path(course.name).parts[:-1]) & set(cf.COURSE_IDS.exempt_folder_names):
        review_older_rules(course, root, report)
    unique = {(p.code, p.line, p.message): p for p in report.problems}
    report.problems = list(unique.values())
    return report


def wanted_courses(root: Path, wanted: list[str]) -> list[cf.Course]:
    paths = (path for path in sorted(root.rglob('*.md')) if cf.is_course_file(path.relative_to(root)))
    inside = [path for path in paths if cf.in_folders(path.relative_to(root).as_posix(), wanted)]
    return [course for path in inside if path.name != 'index.md' and (course := cf.read_course(path, root)) is not None]


def main(arguments: list[str]) -> int:
    parser = argparse.ArgumentParser(description='Ce qu\'il reste à reprendre dans des cours, sans rien modifier.')
    parser.add_argument('paths', nargs='+', help='dossiers ou cours, depuis la racine du dépôt')
    parser.add_argument('--root', default='.')
    parser.add_argument('--summary', action='store_true', help='compter par code au lieu de lister')
    options = parser.parse_args(arguments)
    root = Path(options.root).resolve()
    courses = wanted_courses(root, [path.replace('\\', '/').rstrip('/') for path in options.paths])
    if not courses:
        print(f'aucun cours trouvé dans {", ".join(options.paths)}', file=sys.stderr)
        return 2
    scale = cf.grade_scale(root)
    reports = {Path(course.name).as_posix(): review_course(course, root, scale) for course in courses}
    for name, report in reports.items():
        if options.summary:
            counts = Counter(p.code for p in report.problems)
            print(f'{name}: ' + (', '.join(f'{code} {count}' for code, count in sorted(counts.items())) or 'rien à reprendre'))
        else:
            for p in sorted(report.problems, key=lambda p: (p.line, p.code)):
                print(f'{name}:{p.line}: [{p.code}] {p.message}')
    ready = sum(not report.problems for report in reports.values())
    total = sum(len(report.problems) for report in reports.values())
    print(f'{len(reports)} cours lus : {ready} sans rien à reprendre, {total} point(s) à reprendre.')
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
