"""Tests of the traps of the courses (tools/course_traps/).

Asked by Timmy (2026-12-19): a course has three traps at least, five are
aimed at, and more are allowed when the subject needs them. The subjects
outside the maths model are only checked once enrolled in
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
from course_traps import is_enrolled, load_rules, review, traps_section  # noqa: E402

FORMAT_RULES = json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))
THREE = ['Piège classique', 'Piège n°2', 'Piège n°3']
FIVE = [*THREE, 'Piège n°4', 'Piège n°5']
SEVEN = [*FIVE, 'Piège n°6', 'Piège n°7']
RULES = load_rules({'required_titles': THREE, 'next_title': 'Piège n°{number}', 'folders': ['maths/fil-1', 'maths/fil-2/b.md']})
LAST_TRAP = '> **Piège n°3** : oublier l\'unité.\n'
TWO_MORE = LAST_TRAP + '\n> **Piège n°4** : arrondir trop tôt.\n\n> **Piège n°5** : lire la mauvaise ligne.\n'


class TestDomain(unittest.TestCase):
    """Le domaine compare les noms des pièges aux noms attendus, sans lire de fichier."""

    def test_rules_file_asks_for_three(self):
        """Pièges : format-rules.json impose 3 pièges nommés et le nom des suivants."""
        rules = load_rules(FORMAT_RULES['course_traps'])
        self.assertEqual((list(rules.required_titles), rules.next_title), (THREE, 'Piège n°{number}'))

    def test_three_five_or_more_pass(self):
        """Pièges : un cours passe avec 3, 4, 5 ou 7 pièges numérotés sans trou."""
        for found in (THREE, FIVE[:4], FIVE, SEVEN):
            self.assertEqual(review(found, RULES), [])

    def test_fewer_than_three_is_reported(self):
        """Pièges : un cours sans piège, ou avec 2 pièges, est signalé."""
        for found in ([], THREE[:2]):
            (finding,) = review(found, RULES)
            self.assertIn('au moins 3 pièges', finding.message)

    def test_names_and_order_are_imposed(self):
        """Pièges : cinq pièges dans le désordre, dont un nom se répète, ou dont un numéro manque, sont signalés."""
        for found in (FIVE[::-1], [*FIVE[:4], 'Piège n°4'], [*THREE, 'Piège n°5']):
            self.assertEqual(len(review(found, RULES)), 1)

    def test_enrolment_by_thread_or_by_file(self):
        """Pièges : un cours est inscrit par son fil ou par son fichier ; « fil-10 » n'est pas « fil-1 »."""
        names = ('maths/fil-1/a.md', 'maths/fil-2/b.md', 'maths/fil-10/a.md', 'maths/fil-2/a.md')
        self.assertEqual([is_enrolled(name, RULES) for name in names], [True, True, False, False])

    def test_section_stops_at_the_next_one(self):
        """Pièges : la section s'arrête au titre « # » suivant, pas à un sous-titre « ## » ; sans section, rien n'est lu."""
        lines = list(enumerate(['# Avant', 'a', '# Pièges classiques', 'b', '## Suite', 'c', '# Après', 'd'], start=1))
        self.assertEqual(traps_section(lines, 'Pièges classiques'), [(4, 'b'), (5, '## Suite'), (6, 'c')])
        self.assertEqual(traps_section(lines[:2], 'Pièges classiques'), [])


class TestCheckFormat(fake.BaseTest):
    """Le vérificateur lit les pièges des cours au modèle, et des autres cours une fois inscrits."""

    def setUp(self):
        super().setUp()
        fake.setUpModule()
        self.addCleanup(fake.tearDownModule)

    def enrol(self, *folders: str) -> None:
        patch = mock.patch.object(cf, 'COURSE_TRAPS', replace(cf.COURSE_TRAPS, folders=folders))
        patch.start()
        self.addCleanup(patch.stop)

    def test_checker_on_the_maths_model(self):
        """Pièges : check_format.py accepte 3 ou 5 pièges dans un cours au modèle, même non inscrit."""
        self.enrol()
        self.assertOnly(self.check(fake.MODEL_CHAPTER))
        self.assertOnly(self.check(self.replace_in_model(LAST_TRAP, TWO_MORE)))

    def test_checker_on_other_subjects(self):
        """Pièges : hors maths, physique et RDM, un cours inscrit avec 2 pièges ou sans section est signalé, avec 3 ou 5 il passe ; non inscrit, il n'est pas contrôlé."""
        def course(names: list[str]) -> str:
            return fake.IT_COURSE + '\n# Pièges classiques\n' + ''.join(f'\n> **{name}** : une erreur.\n' for name in names)

        self.enrol('informatique')
        self.assertOnly(self.check(it=course(FIVE)))
        self.assertOnly(self.check(it=course(THREE)))
        self.assertOnly(self.check(it=course(THREE[:2])), 'maths-pieges')
        self.assertOnly(self.check(it=fake.IT_COURSE), 'maths-pieges')
        self.enrol()
        self.assertOnly(self.check(it=course(THREE[:2])))


if __name__ == '__main__':
    unittest.main()
