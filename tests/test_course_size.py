"""Tests of the size of the courses (tools/course_size/).

Asked by Timmy (2026-12-17): a course weighs 45 to 70 Ko; raised to 100 Ko the same day. A course outside
the bounds is an error in the folders enrolled in course_size.folders, and
a warning elsewhere, until its folder is brought into the bounds. The
domain is tested on numbers, then check_format.py on a fake course. Each
test's docstring says in French what it checks: the test inventory
(tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))

from course_size import TOO_LARGE, TOO_SMALL, SizeRules, load_rules, review  # noqa: E402

RULES = SizeRules(lowest_kb=45, highest_kb=100, bytes_per_kb=1024, folders=('physique/fil-1',))
KB = 1024


class TestDomain(unittest.TestCase):
    """Le domaine compare une taille en octets aux bornes, sans lire de fichier."""

    def test_rules_file_says_45_to_100_ko(self):
        """Taille des cours : format-rules.json fixe 45 à 100 Ko (1 Ko = 1 024 octets)."""
        rules = load_rules(json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))['course_size'])
        self.assertEqual((rules.lowest_kb, rules.highest_kb, rules.bytes_per_kb), (45, 100, 1024))

    def test_size_within_bounds_passes(self):
        """Taille des cours : un cours de 45, 70 ou 100 Ko ne déclenche rien."""
        for size in (45 * KB, 70 * KB, 100 * KB):
            self.assertEqual(review('maths/fil-1/a.md', size, RULES), [])

    def test_too_small_and_too_large(self):
        """Taille des cours : un cours sous 45 Ko ou au-dessus de 100 Ko est signalé, avec sa taille."""
        small = review('maths/fil-1/a.md', 30 * KB, RULES)
        large = review('maths/fil-1/a.md', 110 * KB, RULES)
        self.assertEqual([f.code for f in small + large], [TOO_SMALL, TOO_LARGE])
        self.assertIn('30 Ko', small[0].message)
        self.assertIn('110 Ko', large[0].message)

    def test_blocking_only_in_enrolled_folders(self):
        """Taille des cours : l'écart bloque dans un dossier inscrit, il n'est qu'un avertissement ailleurs."""
        self.assertTrue(review('physique/fil-1/a.md', 30 * KB, RULES)[0].blocking)
        self.assertFalse(review('physique/fil-10/a.md', 30 * KB, RULES)[0].blocking)
        self.assertFalse(review('maths/fil-1/a.md', 30 * KB, RULES)[0].blocking)


class TestCheckFormat(unittest.TestCase):
    """Le vérificateur appelle le contrôle sur chaque cours."""

    def test_checker_reports_error_or_warning(self):
        """Taille des cours : check_format.py signale un cours trop court en erreur s'il est inscrit, en avertissement sinon."""
        import check_format as cf
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cours.md'
            path.write_text('x' * 1000, encoding='utf-8')
            course = mock.Mock(path=path)
            course.name = 'physique/fil-1/cours.md'
            for folders, severity in ((('physique/fil-1',), cf.ERROR), ((), cf.WARNING)):
                report = cf.Report()
                with mock.patch.object(cf, 'COURSE_SIZE', SizeRules(45, 100, 1024, folders)):
                    cf.check_course_size(course, report)
                self.assertEqual([(p.code, p.severity) for p in report.problems], [(TOO_SMALL, severity)])


if __name__ == '__main__':
    unittest.main()
