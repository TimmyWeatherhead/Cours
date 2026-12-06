"""Tests of the drawings agent's automatic reading (tools/figure_reading/).

A drawing is read as an image reader would: its labels, where they sit,
whether they stay in the frame, whether two of them cover each other,
whether a typo slipped into them, and whether the values the course text
announces for the drawing can be seen on it. The contact sheet gathers the
drawings of a course in one page that the agent renders and reads. Each
test's docstring says in French what it checks: the test inventory
(tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))

from figure_reading import (  # noqa: E402
    ERROR,
    WARNING,
    Drawing,
    FigureRules,
    Label,
    contact_sheet,
    load_rules,
    read_drawing,
    review,
)

RULES = FigureRules(
    folders=('mathematiques',),
    char_width=0.55,
    ascent=0.75,
    descent=0.2,
    overlap_margin=2.0,
    value_pattern=r'\d+,\d+',
)
METRICS = {'regular': {'i': 222, 'W': 944}, 'bold': {'i': 278, 'W': 944}}

SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 200">
<title>Triangle ABC, MN = 2,8</title>
<rect x="1" y="1" width="398" height="198" fill="#fff"/>
<g font-size="14" text-anchor="middle">
<text x="100" y="40">A</text>
<text x="200" y="120" font-size="16">MN = 2,8</text>
</g>
</svg>
"""


def drawing(*labels: Label, title: str = 'Un dessin') -> Drawing:
    return Drawing(title=title, view_box=(0.0, 0.0, 400.0, 200.0), labels=tuple(labels))


def codes(findings) -> list[str]:
    return sorted(f.code for f in findings)


def no_typo(_: str) -> list[str]:
    return []


class TestReadDrawing(unittest.TestCase):
    """Lecture d'un dessin : titre, cadre et étiquettes avec leur place."""

    def read(self, source: str) -> Drawing:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'dessin.svg'
            path.write_text(source, encoding='utf-8')
            return read_drawing(path)

    def test_reads_title_frame_and_labels(self):
        """Schémas : le dessin lu donne son titre, son cadre et chaque étiquette avec sa position."""
        found = self.read(SVG)
        self.assertEqual(found.title, 'Triangle ABC, MN = 2,8')
        self.assertEqual(found.view_box, (0.0, 0.0, 400.0, 200.0))
        self.assertEqual([label.text for label in found.labels], ['A', 'MN = 2,8'])

    def test_labels_inherit_size_and_anchor(self):
        """Schémas : une étiquette hérite la taille et l'ancrage du groupe qui l'entoure."""
        first, second = self.read(SVG).labels
        self.assertEqual((first.size, first.anchor), (14.0, 'middle'))
        self.assertEqual(second.size, 16.0)

    def test_labels_inherit_bold(self):
        """Schémas : une étiquette hérite le gras (font-weight) du groupe qui l'entoure."""
        source = SVG.replace('<g font-size="14"', '<g font-weight="bold" font-size="14"')
        self.assertTrue(all(label.bold for label in self.read(source).labels))
        self.assertFalse(any(label.bold for label in self.read(SVG).labels))

    def test_white_halo_does_not_count_twice(self):
        """Schémas : le contour blanc d'une étiquette (halo) ne compte pas comme une seconde étiquette."""
        source = SVG.replace('<text x="100" y="40">A</text>', '<text x="100" y="40" stroke="#ffffff" stroke-width="5" paint-order="stroke">A</text>')
        self.assertEqual(len(self.read(source).labels), 2)

    def test_malformed_drawing_is_refused(self):
        """Schémas : un dessin mal formé est refusé avec un message clair."""
        with self.assertRaises(ValueError):
            self.read(SVG.replace('MN = 2,8', 'x < 3'))


class TestLabelWidth(unittest.TestCase):
    """Place d'une étiquette à l'image : largeur calculée caractère par caractère dans la police des dessins."""

    def test_width_follows_the_font(self):
        """Schémas : la largeur d'une étiquette suit la police, caractère par caractère (« W » est plus large que « i »)."""
        narrow = Label('iiii', 0, 20, 10).width(METRICS, 0.55)
        wide = Label('WWWW', 0, 20, 10).width(METRICS, 0.55)
        self.assertAlmostEqual(narrow, 4 * 2.22)
        self.assertAlmostEqual(wide, 4 * 9.44)

    def test_bold_is_wider(self):
        """Schémas : une étiquette en gras prend la largeur du gras."""
        self.assertAlmostEqual(Label('i', 0, 20, 10, bold=True).width(METRICS, 0.55), 2.78)

    def test_unknown_character_uses_the_mean_width(self):
        """Schémas : un caractère absent des métriques compte pour la largeur moyenne des règles."""
        self.assertAlmostEqual(Label('§', 0, 20, 10).width(METRICS, 0.55), 5.5)

    def test_metrics_of_the_repository(self):
        """Schémas : les métriques du dépôt sont celles d'Arial (« a » vaut 556 millièmes, « W » 944)."""
        rules = load_rules()
        self.assertEqual(rules.metrics['regular']['a'], 556)
        self.assertEqual(rules.metrics['regular']['W'], 944)


class TestReview(unittest.TestCase):
    """Relecture automatique d'un dessin, comme le ferait un lecteur de l'image."""

    def test_clean_drawing(self):
        """Schémas : un dessin propre, dont les valeurs annoncées se voient, ne déclenche rien."""
        found = drawing(Label('A', 100, 40, 14, 'middle'), Label('MN = 2,8', 200, 120, 16, 'middle'))
        self.assertEqual(review(found, 'Triangle ABC avec MN = 2,8', RULES, no_typo), [])

    def test_label_outside_the_frame(self):
        """Schémas : une étiquette posée hors du cadre du dessin est une erreur (elle n'apparaît pas à l'image)."""
        found = review(drawing(Label('B', 420, 40, 14, 'start')), '', RULES, no_typo)
        self.assertEqual(codes(found), ['schema-hors-cadre'])
        self.assertEqual(found[0].severity, ERROR)

    def test_label_cut_by_the_frame(self):
        """Schémas : une étiquette ancrée dans le cadre mais coupée par son bord est une erreur."""
        found = review(drawing(Label('longueur du segment', 380, 40, 14, 'start')), '', RULES, no_typo)
        self.assertEqual(codes(found), ['schema-hors-cadre'])

    def test_labels_covering_each_other(self):
        """Schémas : deux étiquettes qui se recouvrent sont signalées en avertissement."""
        found = review(drawing(Label('AB = 10', 100, 40, 14, 'start'), Label('AC = 8', 120, 42, 14, 'start')), '', RULES, no_typo)
        self.assertEqual(codes(found), ['schema-chevauchement'])
        self.assertEqual(found[0].severity, WARNING)

    def test_typo_in_a_label(self):
        """Schémas : une coquille dans une étiquette ou dans le titre du dessin est une erreur."""

        def typos(text: str) -> list[str]:
            return ['« écart-type » : écrire « écart type »'] if 'écart-type' in text else []

        self.assertEqual(codes(review(drawing(Label('écart-type', 100, 40, 14, 'start')), '', RULES, typos)), ['schema-coquille'])
        self.assertEqual(codes(review(drawing(title='écart-type de 0,4'), '', RULES, typos)), ['schema-coquille'])

    def test_announced_value_not_on_the_drawing(self):
        """Schémas : une valeur que le texte annonce pour le dessin et qu'on ne lit pas dessus est signalée en avertissement."""
        found = review(drawing(Label('MN = 2,8', 200, 120, 16, 'middle')), 'MN = 2,8 et AN = 3,2', RULES, no_typo)
        self.assertEqual(codes(found), ['schema-valeur'])
        self.assertIn('3,2', found[0].message)
        self.assertEqual(found[0].severity, WARNING)


class TestContactSheet(unittest.TestCase):
    """Planche de lecture : tous les dessins d'un cours sur une page que l'agent rend en image."""

    def test_sheet_numbers_every_drawing_with_its_text(self):
        """Schémas : la planche montre chaque dessin du cours, numéroté, avec le texte que le cours en donne."""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'dessin.svg'
            path.write_text(SVG, encoding='utf-8')
            page = contact_sheet('mathematiques/fil-2/thales.md', [('Triangle & papillon', path), ('Second dessin', path)])
        self.assertIn('mathematiques/fil-2/thales.md', page)
        self.assertEqual(page.count('<figure'), 2)
        self.assertIn('2. Second dessin', page)
        self.assertIn('Triangle &amp; papillon', page)
        self.assertIn('MN = 2,8', page)


class TestRules(unittest.TestCase):
    """Règles de l'agent schémas lues dans tools/format-rules.json."""

    def test_rules_cover_maths_statistics_and_physics(self):
        """Schémas : les règles du dépôt couvrent les mathématiques (statistiques comprises) et la physique."""
        rules = load_rules()
        self.assertIn('mathematiques', rules.folders)
        self.assertIn('physique', rules.folders)
        self.assertGreater(rules.char_width, 0)


if __name__ == '__main__':
    unittest.main()
