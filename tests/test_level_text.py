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
    ALONE, DUPLICATE_ZONE, NOT_FOR_COURSE, NOT_IN_ORDER, OUT_OF_RANGE, UNCLOSED, UNKNOWN_GRADE, ZONE_MARKER,
    ZONE_RANGE, GradeScale, ZoneMarker, passages, review)

SCALE = GradeScale(('3ème', 'Seconde', 'Première', 'Terminale', 'BAC+1'))
OPEN = '::: niveau'
CLOSE = ':::'
MARKER = ZoneMarker(opening='<!-- zone-niveau', closing='-->', separator='→')
LOWEST = 2


def zone(name: str = 'definition', low: str = 'Seconde', high: str = 'Terminale') -> str:
    return f'<!-- zone-niveau {name} : {low} → {high} -->'


def lines(*text: str) -> list[tuple[int, str]]:
    return list(enumerate(text, 1))


def two_variants(first: str = 'Seconde', second: str = 'Terminale', name: str = 'definition') -> list[tuple[int, str]]:
    return lines(zone(name, first, second), f'{OPEN} {first}', 'Simple.', CLOSE, '', f'{OPEN} {second}', 'Précis.', CLOSE)


def codes(text: list[tuple[int, str]], grade: str = 'Terminale') -> list[str]:
    found, problems = passages(text, OPEN, CLOSE, MARKER)
    return [finding.code for finding in problems + review(found, SCALE, grade, LOWEST)]


class TestLevelText(unittest.TestCase):
    def test_passage_in_two_years(self):
        """Niveau de lecture : une zone repérée, écrite pour la seconde et pour la terminale, dans un cours de terminale, rien à signaler."""
        self.assertEqual(codes(two_variants()), [])

    def test_variants_apart_are_two_passages(self):
        """Niveau de lecture : deux blocs séparés par du texte sont deux passages (chacun seul : erreur « niveau-seul »)."""
        text = lines(zone('a', 'Seconde', 'Seconde'), f'{OPEN} Seconde', 'Simple.', CLOSE, 'Texte.',
                     zone('b', 'Terminale', 'Terminale'), f'{OPEN} Terminale', 'Précis.', CLOSE)
        found, _ = passages(text, OPEN, CLOSE, MARKER)
        self.assertEqual(len(found), 2)
        self.assertEqual(codes(text), [ALONE, ALONE])

    def test_unknown_grade(self):
        """Niveau de lecture : classe absente de l'échelle de index.md (« niveau-classe »)."""
        self.assertEqual(codes(two_variants(second='BTS')), [UNKNOWN_GRADE, NOT_FOR_COURSE])

    def test_grades_not_increasing(self):
        """Niveau de lecture : variantes d'un passage rangées de la plus jeune classe à la plus avancée (« niveau-ordre »)."""
        self.assertEqual(codes(two_variants('Terminale', 'Première')), [NOT_IN_ORDER])
        self.assertEqual(codes(two_variants('Terminale', 'Terminale')), [NOT_IN_ORDER])

    def test_no_variant_for_the_course_year(self):
        """Niveau de lecture : chaque zone a une variante écrite pour la classe du cours, la plus avancée (« niveau-cours »)."""
        self.assertEqual(codes(two_variants('Seconde', 'Première')), [NOT_FOR_COURSE])

    def test_unclosed_block(self):
        """Niveau de lecture : bloc « ::: niveau » jamais refermé (« niveau-bloc »)."""
        self.assertEqual(codes(lines(zone(), f'{OPEN} Seconde', 'Simple.')), [UNCLOSED])

    def test_rank_ignores_spelling(self):
        """Niveau de lecture : la classe s'écrit comme on veut (« bac+1 » = « BAC+1 »)."""
        self.assertEqual(SCALE.rank('bac+1'), 4)
        self.assertIsNone(SCALE.rank('BTS'))


    def test_variant_below_two_years_before(self):
        """Niveau de lecture : variantes limitées de N-2 à la classe du cours ; une 3e dans un cours de terminale est trop loin (« niveau-plage »)."""
        self.assertEqual(codes(two_variants('3ème', 'Terminale')), [OUT_OF_RANGE])

    def test_variant_above_the_course_year(self):
        """Niveau de lecture : aucune variante au-dessus de la classe du cours (« niveau-plage »)."""
        text = lines(zone('d', 'Seconde', 'BAC+1'), f'{OPEN} Seconde', 'Simple.', CLOSE, '',
                     f'{OPEN} Terminale', 'Précis.', CLOSE, '', f'{OPEN} BAC+1', 'Savant.', CLOSE)
        self.assertEqual(codes(text), [OUT_OF_RANGE])

    def test_zone_without_marker(self):
        """Niveau de lecture : une zone sans repère caché « <!-- zone-niveau nom : classe → classe --> » juste avant est signalée (« niveau-repere »)."""
        text = lines(f'{OPEN} Seconde', 'Simple.', CLOSE, '', f'{OPEN} Terminale', 'Précis.', CLOSE)
        self.assertEqual(codes(text), [ZONE_MARKER])

    def test_marker_may_be_followed_by_a_blank_line(self):
        """Niveau de lecture : le repère peut être séparé de sa zone par une ligne vide, et le passage garde son nom."""
        text = lines(zone('pente'), '', f'{OPEN} Seconde', 'Simple.', CLOSE, '', f'{OPEN} Terminale', 'Précis.', CLOSE)
        found, _ = passages(text, OPEN, CLOSE, MARKER)
        self.assertEqual(found[0].zone.name, 'pente')
        self.assertEqual(codes(text), [])

    def test_marker_without_zone(self):
        """Niveau de lecture : un repère qui n'est suivi d'aucune zone est signalé (« niveau-repere »)."""
        self.assertEqual(codes(lines(zone(), 'Texte ordinaire.')), [ZONE_MARKER])

    def test_badly_written_marker(self):
        """Niveau de lecture : un repère sans nom ou sans plage « classe → classe » est signalé (« niveau-repere »)."""
        text = lines('<!-- zone-niveau definition -->', f'{OPEN} Seconde', 'Simple.', CLOSE, '', f'{OPEN} Terminale', 'Précis.', CLOSE)
        self.assertEqual(codes(text), [ZONE_MARKER])

    def test_same_name_twice(self):
        """Niveau de lecture : deux zones du même cours ne portent pas le même nom (« niveau-repere-double »)."""
        text = two_variants(name='pente') + [(n + 20, l) for n, l in two_variants(name='pente')]
        self.assertEqual(codes(text), [DUPLICATE_ZONE])

    def test_marker_range_matches_variants(self):
        """Niveau de lecture : la plage écrite dans le repère est celle des variantes, de la première à la dernière (« niveau-repere-plage »)."""
        text = lines(zone('pente', 'Première', 'Terminale'), f'{OPEN} Seconde', 'Simple.', CLOSE, '', f'{OPEN} Terminale', 'Précis.', CLOSE)
        self.assertEqual(codes(text), [ZONE_RANGE])

    def test_course_without_year_has_no_range(self):
        """Niveau de lecture : un cours sans classe n'a pas de plage à respecter."""
        self.assertEqual(codes(two_variants('3ème', 'BAC+1'), grade=None), [])


if __name__ == '__main__':
    unittest.main()
