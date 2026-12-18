"""Tests of the traps of the courses (tools/course_traps/).

Asked by Timmy (2026-12-18): a course has five traps. The courses not yet
reworked keep three, until their thread or their file is enrolled in
course_traps.folders. The domain is tested on names, then check_format.py
on a chapter of its fake repository. Each test's docstring says in French
what it checks: the test inventory (tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import sys
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(ROOT / 'tests'))

import check_format as cf  # noqa: E402
import test_check_format as fake  # noqa: E402
from course_traps import load_rules, review, traps_section  # noqa: E402

FORMAT_RULES = json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))
THREE = ['Piège classique', 'Piège n°2', 'Piège n°3']
FIVE = [*THREE, 'Piège n°4', 'Piège n°5']
RULES = load_rules(THREE, {'titles': FIVE, 'folders': ['maths/fil-1', 'maths/fil-2/b.md']})
LAST_TRAP = '> **Piège n°3** : oublier l\'unité.\n'
TWO_MORE = LAST_TRAP + '\n> **Piège n°4** : arrondir trop tôt.\n\n> **Piège n°5** : lire la mauvaise ligne.\n'


class TestDomain(unittest.TestCase):
    """Le domaine compare les noms des pièges aux noms attendus, sans lire de fichier."""

    def test_rules_file_says_three_then_five(self):
        """Pièges : format-rules.json nomme 3 pièges pour les cours non repris et 5 pour les cours repris, les 3 premiers identiques."""
        rules = load_rules(FORMAT_RULES['maths']['trap_titles'], FORMAT_RULES['course_traps'])
        self.assertEqual((list(rules.first_titles), list(rules.reworked_titles)), (THREE, FIVE))

    def test_enrolled_course_needs_five(self):
        """Pièges : un cours d'un fil inscrit, ou inscrit par son fichier, passe avec 5 pièges et est signalé avec 3."""
        for name in ('maths/fil-1/a.md', 'maths/fil-2/b.md'):
            self.assertEqual(review(name, FIVE, RULES), [])
            (finding,) = review(name, THREE, RULES)
            self.assertIn('il faut 5 pièges', finding.message)

    def test_other_course_keeps_three(self):
        """Pièges : un cours non inscrit passe avec 3 pièges et est signalé avec 5 ; « fil-10 » n'est pas « fil-1 »."""
        for name in ('maths/fil-10/a.md', 'maths/fil-2/a.md'):
            self.assertEqual(review(name, THREE, RULES), [])
            (finding,) = review(name, FIVE, RULES)
            self.assertIn('il faut 3 pièges', finding.message)

    def test_names_and_order_are_imposed(self):
        """Pièges : cinq pièges dans le désordre, ou dont un nom se répète, sont signalés."""
        for found in (FIVE[::-1], [*FIVE[:4], 'Piège n°4']):
            self.assertEqual(len(review('maths/fil-1/a.md', found, RULES)), 1)

    def test_section_stops_at_the_next_one(self):
        """Pièges : la section s'arrête au titre « # » suivant, pas à un sous-titre « ## » ; sans section, rien n'est lu."""
        lines = list(enumerate(['# Avant', 'a', '# Pièges classiques', 'b', '## Suite', 'c', '# Après', 'd'], start=1))
        self.assertEqual(traps_section(lines, 'Pièges classiques'), [(4, 'b'), (5, '## Suite'), (6, 'c')])
        self.assertEqual(traps_section(lines[:2], 'Pièges classiques'), [])


class TestCheckFormat(fake.BaseTest):
    """Le vérificateur choisit le nombre de pièges selon le chemin du cours."""

    def setUp(self):
        super().setUp()
        fake.setUpModule()
        self.addCleanup(fake.tearDownModule)

    def enrol(self, *folders: str) -> None:
        patch = mock.patch.object(cf, 'COURSE_TRAPS', replace(cf.COURSE_TRAPS, folders=folders))
        patch.start()
        self.addCleanup(patch.stop)

    def test_checker_on_enrolled_thread(self):
        """Pièges : check_format.py refuse 3 pièges dans un fil inscrit et en accepte 5 dans un cours inscrit par son fichier."""
        self.enrol('mathematiques/fil-1-linearite')
        self.assertOnly(self.check(fake.MODEL_CHAPTER), 'maths-pieges')
        # The two neighbours of the fake chapter keep three traps: only its file is enrolled.
        self.enrol('mathematiques/fil-1-linearite/integrales.md')
        self.assertOnly(self.check(self.replace_in_model(LAST_TRAP, TWO_MORE)))

    def test_checker_on_other_thread(self):
        """Pièges : check_format.py accepte 3 pièges et refuse 5 dans un fil non inscrit."""
        self.enrol()
        self.assertOnly(self.check(fake.MODEL_CHAPTER))
        self.assertOnly(self.check(self.replace_in_model(LAST_TRAP, TWO_MORE)), 'maths-pieges')

    def test_checker_on_other_subjects(self):
        """Pièges : hors maths, physique et RDM, un cours inscrit avec 3 pièges ou sans section est signalé, avec 5 il passe ; non inscrit, il n'est pas contrôlé."""
        def course(names: list[str]) -> str:
            return fake.IT_COURSE + '\n# Pièges classiques\n' + ''.join(f'\n> **{name}** : une erreur.\n' for name in names)

        self.enrol('informatique')
        self.assertOnly(self.check(it=course(FIVE)))
        self.assertOnly(self.check(it=course(THREE)), 'maths-pieges')
        self.assertOnly(self.check(it=fake.IT_COURSE), 'maths-pieges')
        self.enrol()
        self.assertOnly(self.check(it=course(THREE)))


if __name__ == '__main__':
    unittest.main()
