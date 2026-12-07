"""Tests of the text adapted to the reading level (tools/level_text/).

A passage of a course may be written several times, once per school year
(« ::: niveau <classe> » blocks next to each other); the site shows the one
of the year chosen in « Lire au niveau ». Each test's docstring says in
French what it checks: the test inventory (tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent / 'tools'
sys.path.insert(0, str(TOOLS))

from level_text import (  # noqa: E402
    ALONE, NOT_FOR_COURSE, NOT_IN_ORDER, UNCLOSED, UNKNOWN_GRADE, GradeScale, passages, review)

SCALE = GradeScale(('3ème', 'Seconde', 'Première', 'Terminale', 'BAC+1'))
OPEN = '::: niveau'
CLOSE = ':::'


def lines(*text: str) -> list[tuple[int, str]]:
    return list(enumerate(text, 1))


def two_variants(first: str = '3ème', second: str = 'Terminale') -> list[tuple[int, str]]:
    return lines(f'{OPEN} {first}', 'Simple.', CLOSE, '', f'{OPEN} {second}', 'Précis.', CLOSE)


def codes(text: list[tuple[int, str]], grade: str = 'Terminale') -> list[str]:
    found, problems = passages(text, OPEN, CLOSE)
    return [finding.code for finding in problems + review(found, SCALE, grade)]


class TestLevelText(unittest.TestCase):
    def test_passage_in_two_years(self):
        """Niveau de lecture : un passage écrit pour la 3e et pour la terminale, dans un cours de terminale, rien à signaler."""
        self.assertEqual(codes(two_variants()), [])

    def test_variants_apart_are_two_passages(self):
        """Niveau de lecture : deux blocs séparés par du texte sont deux passages (chacun seul : erreur « niveau-seul »)."""
        text = lines(f'{OPEN} 3ème', 'Simple.', CLOSE, 'Texte.', f'{OPEN} Terminale', 'Précis.', CLOSE)
        found, _ = passages(text, OPEN, CLOSE)
        self.assertEqual(len(found), 2)
        self.assertEqual(codes(text), [ALONE, ALONE])

    def test_unknown_grade(self):
        """Niveau de lecture : classe absente de l'échelle de index.md (« niveau-classe »)."""
        self.assertEqual(codes(two_variants(second='BTS')), [UNKNOWN_GRADE])

    def test_grades_not_increasing(self):
        """Niveau de lecture : variantes d'un passage rangées de la plus jeune classe à la plus avancée (« niveau-ordre »)."""
        self.assertEqual(codes(two_variants('Terminale', '3ème')), [NOT_IN_ORDER])
        self.assertEqual(codes(two_variants('Seconde', 'Seconde')), [NOT_IN_ORDER])

    def test_no_variant_for_the_course_year(self):
        """Niveau de lecture : un lecteur de la classe du cours doit avoir une variante écrite pour sa classe ou avant (« niveau-cours »)."""
        self.assertEqual(codes(two_variants('Terminale', 'BAC+1'), grade='Seconde'), [NOT_FOR_COURSE])

    def test_unclosed_block(self):
        """Niveau de lecture : bloc « ::: niveau » jamais refermé (« niveau-bloc »)."""
        self.assertEqual(codes(lines(f'{OPEN} 3ème', 'Simple.')), [UNCLOSED])

    def test_rank_ignores_spelling(self):
        """Niveau de lecture : la classe s'écrit comme on veut (« bac+1 » = « BAC+1 »)."""
        self.assertEqual(SCALE.rank('bac+1'), 4)
        self.assertIsNone(SCALE.rank('BTS'))


if __name__ == '__main__':
    unittest.main()
