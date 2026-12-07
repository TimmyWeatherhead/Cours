"""Tests of the tracks (filières) of the courses (tools/tracks/).

A course may belong to several tracks (lycée, BUT, prépa, licence, master,
ingénieur...): it then cites, in its « Programme officiel » line, the
official text of each of them. The domain is tested with a small hand-made
catalogue, the real catalogue (tools/format-rules.json, section « tracks »)
against the registry of official sources. Each test's docstring says in
French what it checks: the test inventory (tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent / 'tools'
sys.path.insert(0, str(TOOLS))

from official_sources import load_registry  # noqa: E402
from tracks import CourseCard, Track, TrackCatalog, load_catalog, progression_by_track, render_progression  # noqa: E402

BUT = Track('BUT', 'Bachelor universitaire de technologie', ('BAC+1', 'BAC+2', 'BAC+3'), ('Programme national du BUT',))
PREPA = Track('prépa', 'Classes préparatoires', ('BAC+1', 'BAC+2'), ('classes préparatoires de première année', 'classes préparatoires MP'))
CATALOG = TrackCatalog((BUT, PREPA))
BOTH = '> **Programme officiel** · Programme national du BUT · R1.03 ; Programme des classes préparatoires de première année · algèbre'


def codes(findings) -> list[str]:
    return [finding.code for finding in findings]


class TestTrack(unittest.TestCase):
    """Une filière : ses classes et les programmes qui la citent."""

    def test_track_teaches_its_grades(self):
        """Filière : elle enseigne ses classes et pas les autres (la prépa n'a pas de BAC+3)."""
        self.assertTrue(PREPA.teaches('BAC+2'))
        self.assertFalse(PREPA.teaches('BAC+3'))

    def test_track_cited_by_one_of_its_programmes(self):
        """Filière : elle est citée quand la ligne contient l'un de ses programmes."""
        self.assertTrue(PREPA.cited_in('… Programme des classes préparatoires MP …'))
        self.assertFalse(PREPA.cited_in('… Programme national du BUT …'))


class TestTrackCatalog(unittest.TestCase):
    """Le catalogue des filières relit la filière déclarée par un cours."""

    def test_common_course_citing_each_track_passes(self):
        """Catalogue : un cours commun (BUT et prépa) qui cite le programme de chacune ne déclenche rien."""
        self.assertEqual(CATALOG.review(['BUT', 'prépa'], 'BAC+1', BOTH), [])

    def test_unknown_track(self):
        """Catalogue : filière inconnue du catalogue."""
        self.assertEqual(codes(CATALOG.review(['BTS'], 'BAC+1', BOTH)), ['filiere-inconnue'])

    def test_track_without_the_grade(self):
        """Catalogue : filière qui n'enseigne pas la classe du cours (prépa en BAC+3)."""
        self.assertEqual(codes(CATALOG.review(['prépa'], 'BAC+3', BOTH)), ['filiere-classe'])

    def test_track_programme_not_cited(self):
        """Catalogue : cours commun qui ne cite pas le programme de l'une de ses filières."""
        line = '> **Programme officiel** · Programme national du BUT · R1.03'
        self.assertEqual(codes(CATALOG.review(['BUT', 'prépa'], 'BAC+1', line)), ['filiere-programme'])

    def test_track_programme_without_line(self):
        """Catalogue : filière déclarée sans ligne « Programme officiel »."""
        self.assertEqual(codes(CATALOG.review(['BUT'], 'BAC+1', None)), ['filiere-programme'])

    def test_track_listed_twice(self):
        """Catalogue : la même filière écrite deux fois."""
        self.assertEqual(codes(CATALOG.review(['BUT', 'BUT'], 'BAC+1', BOTH)), ['filiere-double'])

    def test_catalog_programmes_must_be_registered(self):
        """Catalogue : un programme d'une filière absent du registre des sources officielles est signalé."""
        problems = CATALOG.problems({'Programme national du BUT'})
        self.assertEqual(len(problems), 2)
        self.assertIn('prépa', problems[0])


class TestProgression(unittest.TestCase):
    """La page de progression par filière : chaque cours rangé dans chacune de ses filières, sans copie."""

    CARDS = (
        CourseCard('mathematiques/fil-1/taylor.md', 'Taylor', 'BAC+1', ('BUT', 'prépa')),
        CourseCard('mathematiques/fil-1/edo.md', 'Équations différentielles', 'BAC+2', ('BUT',)),
        CourseCard('mathematiques/fil-2/algebre.md', 'Algèbre linéaire', 'BAC+1', ('BUT',)),
    )

    def test_common_course_listed_in_each_track(self):
        """Progression : un cours commun BUT et prépa apparaît dans les deux filières."""
        groups = dict(progression_by_track(CATALOG, self.CARDS))
        self.assertEqual([card.title for card in groups['prépa']], ['Taylor'])
        self.assertIn('Taylor', [card.title for card in groups['BUT']])

    def test_courses_sorted_by_grade_then_path(self):
        """Progression : dans une filière, les cours sont rangés par classe, puis par fil."""
        groups = dict(progression_by_track(CATALOG, self.CARDS))
        self.assertEqual([card.title for card in groups['BUT']], ['Taylor', 'Algèbre linéaire', 'Équations différentielles'])

    def test_track_without_course_is_left_out(self):
        """Progression : une filière sans cours n'a pas de partie."""
        groups = dict(progression_by_track(CATALOG, self.CARDS[1:]))
        self.assertNotIn('prépa', groups)

    def test_render_links_relative_to_the_page(self):
        """Progression : le tableau donne la classe, le lien relatif vers le cours et les autres filières du cours."""
        text = render_progression(CATALOG, progression_by_track(CATALOG, self.CARDS[:1]), 'mathematiques/parcours/progression.md', ('Classe', 'Cours', 'Aussi en'))
        self.assertIn('## Classes préparatoires', text)
        self.assertIn('| BAC+1 | [Taylor](../fil-1/taylor.md) | prépa |', text)
        self.assertIn('| BAC+1 | [Taylor](../fil-1/taylor.md) | BUT |', text)


class TestRealCatalog(unittest.TestCase):
    """Le vrai catalogue (format-rules.json) et le vrai registre des sources."""

    @classmethod
    def setUpClass(cls):
        rules = json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))
        cls.catalog = load_catalog(rules['tracks'])
        cls.registry = load_registry(TOOLS / 'official-sources.json')
        cls.grades = rules['writing']['programmes_by_grade']

    def test_real_catalog_programmes_are_registered(self):
        """Vrai catalogue : chaque programme de filière est une citation exacte du registre des sources officielles."""
        citations = {text.citation for text in self.registry.texts}
        self.assertEqual(self.catalog.problems(citations), [])

    def test_real_catalog_lists_the_six_tracks(self):
        """Vrai catalogue : collège, lycée, BUT, prépa, licence, master et ingénieur."""
        self.assertEqual(self.catalog.names(), ('collège', 'lycée', 'BUT', 'prépa', 'licence', 'master', 'ingénieur'))

    def test_real_catalog_programmes_allowed_for_their_grades(self):
        """Vrai catalogue : le programme d'une filière est accepté pour chaque classe de la filière (programmes_by_grade)."""
        for track in self.catalog.tracks:
            for grade in track.grades:
                allowed = ' '.join(self.grades.get(grade, []))
                self.assertTrue(any(programme in allowed for programme in track.programmes), f'{track.identifier} {grade}')


if __name__ == '__main__':
    unittest.main()
