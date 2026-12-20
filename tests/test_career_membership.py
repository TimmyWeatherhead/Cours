"""Tests of the careers of a course (tools/career_membership/).

Asked by Timmy (2026-12-20): a new course joins the careers its header
declares. Each test's docstring says in French what it checks: the test
inventory (tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))

import check_format  # noqa: E402
from career_membership import CourseCareers, MembershipRules, review  # noqa: E402

RULES = MembershipRules('metiers', frozenset({'college'}))
CAREERS = {'Maintenance', 'Qualité'}
A, B, C = 'rdm/fil-1/a.md', 'rdm/fil-1/b.md', 'rdm/fil-1/c.md'


def found(pages: list[CourseCareers], named: set[str] = frozenset()) -> list[tuple[str, str]]:
    return [(f.code, f.file) for f in review(pages, set(named), CAREERS, RULES)]


class TestDomain(unittest.TestCase):
    """Un cours sert un métier par son en-tête, par metiers.md ou par les prérequis."""

    def test_declared_career(self):
        """un cours qui déclare un métier connu passe, quelle que soit la casse."""
        self.assertEqual(found([CourseCareers(A, ('maintenance', 'QUALITÉ'))]), [])

    def test_unknown_career_blocks(self):
        """un métier absent de metiers.md est une erreur."""
        findings = review([CourseCareers(A, ('Astronaute',))], set(), CAREERS, RULES)
        self.assertEqual([(f.code, f.blocking) for f in findings], [('metier-inconnu', True)])

    def test_course_in_no_career(self):
        """un cours dans aucun métier donne un avertissement, pas une erreur."""
        findings = review([CourseCareers(A)], set(), CAREERS, RULES)
        self.assertEqual([(f.code, f.blocking) for f in findings], [('metier-absent', False)])

    def test_named_course_and_its_prerequisites(self):
        """un cours nommé par metiers.md passe, et tous ceux qu'il faut lire avant aussi, même en boucle."""
        pages = [CourseCareers(A, prerequisites=(B,)), CourseCareers(B, prerequisites=(C,)), CourseCareers(C, prerequisites=(A,))]
        self.assertEqual(found(pages, {A}), [])

    def test_other_pages_and_official_courses(self):
        """un parcours, une fiche et un cours officiel du collège n'ont pas besoin d'un métier."""
        pages = [CourseCareers('rdm/parcours/x.md'), CourseCareers('rdm/tips/memo-a.md'), CourseCareers('college/maths/y.md')]
        self.assertEqual(found(pages), [])


class TestChecker(unittest.TestCase):
    """check_format.py lit le champ « metiers » et les liens « Vient de » des vrais fichiers."""

    def check(self, header: str, line: str = '') -> list[tuple[str, str]]:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'rdm' / 'fil-1').mkdir(parents=True)
            (root / 'metiers.md').write_text('# Profils\n\n## Fonction : Maintenance\n\n- famille : Industrie\n- à venir : Vannes\n', encoding='utf-8')
            (root / A).write_text(f'---\ntitre: A\n{header}---\n\n{line}\n', encoding='utf-8')
            (root / B).write_text('---\ntitre: B\n---\n\nTexte.\n', encoding='utf-8')
            report = check_format.Report()
            check_format.check_course_careers(root, report)
            return [(p.code, p.file) for p in report.problems]

    def test_header_and_prerequisite(self):
        """le champ fait entrer le cours et celui d'où il vient ; un lien « Sert à » ne compte pas."""
        self.assertEqual(self.check('metiers: [Maintenance]\n', '> **Fil rouge 1 (Essai)** · **Vient de** : [B](b.md)'), [])
        self.assertEqual(self.check('metiers: [Maintenance]\n', '> **Point de départ du fil** · **Sert à** : [B](b.md)'), [('metier-absent', B)])

    def test_without_the_field(self):
        """sans le champ, les deux cours sont signalés."""
        self.assertEqual(self.check(''), [('metier-absent', A), ('metier-absent', B)])

    def test_field_outside_the_fingerprint(self):
        """ajouter le champ à un cours déjà relu ne demande pas de refaire les passes des agents."""
        plain = b'---\ntitre: A\n---\nTexte'
        self.assertEqual(check_format.content_fingerprint(plain),
                         check_format.content_fingerprint(plain.replace(b'A\n', b'A\nmetiers: [Maintenance]\n')))


if __name__ == '__main__':
    unittest.main()
