"""Tests of the catalogue ids of the courses (tools/course_ids/).

Asked by Timmy (2026-12-16): every course has its « id » in its header, in
the shared format « Timmy-…-001 », and no two documents share an id. The
pages of a path (parcours) and the tips are not courses: they may go
without one. The domain is tested on small lists, then check_format.py on
a fake repository. Each test's docstring says in French what it checks:
the test inventory (tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))

from course_ids import (  # noqa: E402
    BAD_FORMAT,
    DUPLICATE,
    MISSING,
    CourseEntry,
    load_rules,
    review,
)

RULES = load_rules(json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))['course_ids'])


def codes(entries: list[CourseEntry]) -> list[tuple[str, str]]:
    return [(f.code, f.file) for f in review(entries, RULES)]


class TestDomain(unittest.TestCase):
    """Le domaine lit une liste de cours et de leurs id, sans fichier."""

    def test_well_formed_unique_ids_pass(self):
        """Identifiants des cours : des id au bon format, tous différents, ne déclenchent rien."""
        entries = [
            CourseEntry('mathematiques/fil-1/a.md', 'Timmy-MATH-F1-A-001'),
            CourseEntry('physique/fil-2/b.md', 'Timmy-PHY-MVT-002'),
        ]
        self.assertEqual(codes(entries), [])

    def test_missing_id(self):
        """Identifiants des cours : un cours sans champ id, ou avec un id vide, est signalé."""
        entries = [CourseEntry('physique/fil-2/b.md', None), CourseEntry('physique/fil-2/c.md', '')]
        self.assertEqual(codes(entries), [(MISSING, 'physique/fil-2/b.md'), (MISSING, 'physique/fil-2/c.md')])

    def test_path_and_tips_pages_may_go_without_id(self):
        """Identifiants des cours : les pages de parcours et de tips ne sont pas des cours, elles peuvent ne pas avoir d'id."""
        entries = [CourseEntry('mathematiques/parcours/ressources.md', None), CourseEntry('physique/tips/3eme.md', None)]
        self.assertEqual(codes(entries), [])

    def test_bad_format(self):
        """Identifiants des cours : un id hors du format « Timmy-…-001 » est signalé, même sur une page de parcours."""
        entries = [
            CourseEntry('physique/fil-2/b.md', 'timmy-phy-mvt-2'),
            CourseEntry('physique/parcours/p.md', 'Timmy-PHY'),
        ]
        self.assertEqual(codes(entries), [(BAD_FORMAT, 'physique/fil-2/b.md'), (BAD_FORMAT, 'physique/parcours/p.md')])

    def test_duplicate_id(self):
        """Identifiants des cours : deux documents avec le même id sont signalés, le second nomme le premier."""
        entries = [
            CourseEntry('physique/fil-2/b.md', 'Timmy-PHY-MVT-002'),
            CourseEntry('physique/fil-3/c.md', 'Timmy-PHY-MVT-002'),
        ]
        findings = review(entries, RULES)
        self.assertEqual([(f.code, f.file) for f in findings], [(DUPLICATE, 'physique/fil-3/c.md')])
        self.assertIn('physique/fil-2/b.md', findings[0].message)


class TestCheckFormat(unittest.TestCase):
    """Le vérificateur de mise en forme appelle le contrôle sur tout le dépôt."""

    def write(self, root: Path, name: str, course_id: str | None) -> None:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        line = f'id: {course_id}\n' if course_id else ''
        path.write_text(f'---\n{line}titre: Un cours\n---\n\nTexte.\n', encoding='utf-8')

    def test_checker_reports_missing_and_duplicate_ids(self):
        """Identifiants des cours : check_format.py signale un cours sans id et un id en double, et laisse les pages de parcours."""
        import check_format as cf
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.write(root, 'physique/fil-1/a.md', 'Timmy-PHY-A-001')
            self.write(root, 'physique/fil-1/b.md', 'Timmy-PHY-A-001')
            self.write(root, 'physique/fil-1/c.md', None)
            self.write(root, 'physique/parcours/p.md', None)
            report = cf.Report()
            cf.check_course_ids(root, report)
        found = sorted((p.code, p.file) for p in report.problems)
        self.assertEqual(found, [(MISSING, 'physique/fil-1/c.md'), (DUPLICATE, 'physique/fil-1/b.md')])
        self.assertTrue(all(p.severity == cf.ERROR for p in report.problems))


if __name__ == '__main__':
    unittest.main()
