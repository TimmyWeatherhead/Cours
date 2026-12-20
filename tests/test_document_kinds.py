"""Tests of the kinds of documents (tools/document_kinds/).

Asked by Timmy (2026-12-20): a path (parcours) is a kind of document, not a
course with an exemption. The domain is tested on paths, then
check_format.py on the folders where the rules of a course apply. Each
test's docstring says in French what it checks: the test inventory
(tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))

import check_format  # noqa: E402
from document_kinds import DocumentKind, is_course, kind_of  # noqa: E402


class TestDomain(unittest.TestCase):
    """Le domaine lit le type d'un document dans son chemin, sans ouvrir de fichier."""

    def test_kind_comes_from_the_folder(self):
        """Types de documents : une page de « parcours » est un parcours, une page de « tips » est une fiche, le reste est un cours."""
        self.assertIs(kind_of('physique/parcours/progression.md'), DocumentKind.PATH)
        self.assertIs(kind_of('mathematiques/tips/3eme.md'), DocumentKind.TIPS)
        self.assertIs(kind_of('physique/fil-2-mouvement/mrua-chute-libre.md'), DocumentKind.COURSE)

    def test_file_name_does_not_decide(self):
        """Types de documents : un cours dont le nom contient « parcours » reste un cours."""
        self.assertTrue(is_course('mathematiques/fil-6-graphes-reseaux/graphes-parcours-largeur-profondeur.md'))
        self.assertTrue(is_course('mathematiques/fil-6-graphes-reseaux/parcours.md'))

    def test_careers_file(self):
        """Types de documents : « metiers.md », à la racine, est le document des métiers ; ailleurs, ce nom est celui d'un cours."""
        self.assertIs(kind_of('metiers.md'), DocumentKind.CAREERS)
        self.assertIs(kind_of('physique/fil-2-mouvement/metiers.md'), DocumentKind.COURSE)

    def test_windows_path(self):
        """Types de documents : un chemin écrit à la manière de Windows donne le même type."""
        self.assertIs(kind_of('physique\\parcours\\progression.md'), DocumentKind.PATH)


class TestCheckFormat(unittest.TestCase):
    """check_format.py n'applique les règles d'un cours qu'aux cours."""

    def test_course_rules_skip_the_other_kinds(self):
        """Types de documents : dans une matière inscrite en entier, les règles d'un cours visent le cours, pas le parcours ni la fiche."""
        enrolled = ['conception-industrielle']
        self.assertTrue(check_format.in_folders('conception-industrielle/fil-1-analyse-besoin/besoin.md', enrolled))
        self.assertFalse(check_format.in_folders('conception-industrielle/parcours/progression.md', enrolled))
        self.assertFalse(check_format.in_folders('conception-industrielle/tips/but.md', enrolled))

    def test_same_kinds_as_the_ids(self):
        """Types de documents : les dossiers sans identifiant obligatoire sont ceux des parcours et des fiches."""
        rules = json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))
        folders = {DocumentKind.PATH.value, DocumentKind.TIPS.value}
        self.assertEqual(set(rules['course_ids']['exempt_folder_names']), folders)


if __name__ == '__main__':
    unittest.main()
