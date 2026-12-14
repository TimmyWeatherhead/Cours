"""Tests of the reference document on the order and structure of a course (tools/course_structure/).

The document guide-redaction/ordonnancement-structure-cours-pour-affichage-web.md
says, for a course file, in which order its parts come and how the site shows
each of them. It is written by hand; the tool checks that it stays up to date:
every element of the rules (format-rules.json, section « course_structure »)
is cited, the sections of a course are cited in their order, and every code
of the verifier on the structure is cited between backquotes. The domain is
tested with small texts, the command on a temporary repository, and the real
repository at the end. Each test's docstring says in French what it checks:
the test inventory (tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))

from course_structure import (  # noqa: E402
    ABSENT_CODE,
    ABSENT_ELEMENT,
    UNKNOWN_CODE,
    UNKNOWN_PATH,
    WRONG_ORDER,
    codes_in_source,
    elements_from_rules,
    load_rules,
    review,
)

FORMAT_RULES = {
    'required_fields': ['titre', 'niveau'],
    'maths': {
        'sections': ['Ce que la notion représente', 'Les formules', 'Exercices corrigés'],
        'markers': {'solution': '**Solution**', 'pivot': '(exercice pivot'},
    },
    'calculation_steps': {'levels': [{'rank': 1, 'name': 'Résultat seul'}, {'rank': 2, 'name': 'Étapes clés'}]},
    'demonstrations': {'$comment': 'ignoré', 'opening': '::: demonstration'},
}

SECTION = {
    'guide': 'guide-redaction/ordre.md',
    'rule_paths': ['required_fields', 'maths.sections', 'maths.markers', 'calculation_steps.levels[].name', 'demonstrations'],
    'ordered_paths': ['maths.sections'],
    'codes': {'sources': ['tools/*.py'], 'prefixes': ['maths-'], 'exact': ['calcul']},
}
RULES = load_rules(SECTION)

GUIDE = """# Ordre d'un cours

Champs `titre` et `niveau`.

1. Ce que la notion représente
2. Les formules
3. Exercices corrigés

Un exercice pivot porte « (exercice pivot » dans son titre ; sa solution suit **Solution**.
Un bloc `::: demonstration` ; détail « Résultat seul », « Étapes clés ».
Codes : `maths-sections`, `calcul`.
"""

SOURCE = """report.error('maths-sections', name, 1, 'ordre')
report.error('calcul', name, 1, 'bloc')
WORD = 'mathsfoo'
KEY = 'demonstrations'
"""


def codes(findings) -> list[str]:
    return [finding.code for finding in findings]


class TestElementsFromRules(unittest.TestCase):
    """Lecture des éléments à citer dans les règles (format-rules.json)."""

    def test_reads_texts_lists_dicts_and_list_items(self):
        """Structure d'un cours : un chemin donne un texte, une liste, les valeurs d'un dictionnaire (sans « $comment ») ou un champ de chaque élément d'une liste (« [] »)."""
        elements, findings = elements_from_rules(FORMAT_RULES, RULES.rule_paths)
        self.assertEqual(findings, ())
        texts = [element.text for element in elements]
        self.assertEqual(texts, [
            'titre', 'niveau',
            'Ce que la notion représente', 'Les formules', 'Exercices corrigés',
            '**Solution**', '(exercice pivot',
            'Résultat seul', 'Étapes clés',
            '::: demonstration',
        ])
        self.assertEqual(elements[0].path, 'required_fields')

    def test_unknown_path_is_reported(self):
        """Structure d'un cours : un chemin qui n'existe plus dans les règles est signalé (le réglage doit suivre les règles)."""
        _, findings = elements_from_rules(FORMAT_RULES, ('maths.absent', 'calculation_steps.levels[].nom'))
        self.assertEqual(codes(findings), [UNKNOWN_PATH, UNKNOWN_PATH])


class TestCodesInSource(unittest.TestCase):
    """Relevé des codes du vérificateur dans son code source."""

    def test_keeps_exact_codes_and_prefixed_codes(self):
        """Structure d'un cours : seules les chaînes égales à un code « exact » ou qui commencent par un préfixe sont des codes ; « demonstrations » (une clé) n'en est pas un."""
        self.assertEqual(codes_in_source(SOURCE, RULES.code_prefixes, RULES.exact_codes), {'maths-sections', 'calcul'})


class TestReview(unittest.TestCase):
    """Contrôle du document contre les éléments et les codes."""

    def setUp(self):
        self.elements, _ = elements_from_rules(FORMAT_RULES, RULES.rule_paths)

    def run_review(self, guide: str, found_codes: set[str] | None = None):
        return review(guide, self.elements, FORMAT_RULES, RULES, {'maths-sections', 'calcul'} if found_codes is None else found_codes)

    def test_complete_guide_has_no_finding(self):
        """Structure d'un cours : un document qui cite tout, dans l'ordre, ne donne aucun constat."""
        self.assertEqual(self.run_review(GUIDE), ())

    def test_missing_element_is_reported_with_its_rule(self):
        """Structure d'un cours : un élément des règles absent du document est signalé, avec le chemin de sa règle."""
        findings = self.run_review(GUIDE.replace('**Solution**', 'la solution'))
        self.assertEqual(codes(findings), [ABSENT_ELEMENT])
        self.assertIn('maths.markers', findings[0].message)
        self.assertIn('**Solution**', findings[0].message)

    def test_sections_out_of_order_are_reported(self):
        """Structure d'un cours : les sections citées dans un autre ordre que celui des règles sont signalées."""
        swapped = GUIDE.replace('2. Les formules\n3. Exercices corrigés', '2. Exercices corrigés\n3. Les formules')
        findings = self.run_review(swapped)
        self.assertEqual(codes(findings), [WRONG_ORDER])
        self.assertIn('Les formules', findings[0].message)

    def test_code_without_backquotes_is_missing(self):
        """Structure d'un cours : un code du vérificateur doit être cité entre accents graves ; écrit sans eux, il est signalé absent."""
        findings = self.run_review(GUIDE.replace('`calcul`', 'calcul'))
        self.assertEqual(codes(findings), [ABSENT_CODE])
        self.assertIn('calcul', findings[0].message)

    def test_new_code_of_the_verifier_must_be_documented(self):
        """Structure d'un cours : un nouveau code du vérificateur (préfixe connu) absent du document est signalé."""
        findings = self.run_review(GUIDE, {'maths-sections', 'calcul', 'maths-nouveau'})
        self.assertEqual(codes(findings), [ABSENT_CODE])
        self.assertIn('maths-nouveau', findings[0].message)

    def test_exact_code_no_longer_emitted_is_reported(self):
        """Structure d'un cours : un code « exact » du réglage que le vérificateur n'émet plus est signalé (réglage à nettoyer)."""
        findings = self.run_review(GUIDE, {'maths-sections'})
        self.assertEqual(codes(findings), [UNKNOWN_CODE])

    def test_domain_reads_no_file(self):
        """Structure d'un cours : le domaine ne lit aucun fichier (DDD, règle de Timmy)."""
        domain = (TOOLS / 'course_structure' / 'domain.py').read_text(encoding='utf-8')
        for forbidden in ('open(', 'read_text', 'Path(', 'import os'):
            self.assertNotIn(forbidden, domain)


class TestCommand(unittest.TestCase):
    """La commande tools/course_structure_guide.py sur un dépôt temporaire."""

    def make_repository(self, folder: Path, guide: str) -> None:
        (folder / 'tools').mkdir()
        (folder / 'guide-redaction').mkdir()
        rules = dict(FORMAT_RULES, course_structure=SECTION)
        (folder / 'tools/format-rules.json').write_text(json.dumps(rules, ensure_ascii=False), encoding='utf-8')
        (folder / 'tools/checker.py').write_text(SOURCE, encoding='utf-8')
        (folder / 'guide-redaction/ordre.md').write_text(guide, encoding='utf-8')

    def run_command(self, folder: Path, *arguments: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOLS / 'course_structure_guide.py'), str(folder), *arguments],
            capture_output=True, text=True, encoding='utf-8',
        )

    def test_passes_on_an_up_to_date_guide_and_copies_it(self):
        """Structure d'un cours : la commande passe sur un document à jour et en écrit la copie (--copy-to)."""
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            self.make_repository(folder, GUIDE)
            copy = folder / 'copie' / 'ordre.md'
            result = self.run_command(folder, '--copy-to', str(copy))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(copy.read_text(encoding='utf-8'), GUIDE)

    def test_fails_and_says_what_is_missing(self):
        """Structure d'un cours : la commande échoue sur un document qui ne cite plus un élément, en disant lequel."""
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            self.make_repository(folder, GUIDE.replace('`maths-sections`', ''))
            result = self.run_command(folder)
            self.assertEqual(result.returncode, 1)
            self.assertIn('maths-sections', result.stderr)

    def test_fails_when_the_guide_is_missing(self):
        """Structure d'un cours : la commande échoue si le document n'existe pas."""
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            self.make_repository(folder, GUIDE)
            (folder / 'guide-redaction/ordre.md').unlink()
            result = self.run_command(folder)
            self.assertEqual(result.returncode, 1)
            self.assertIn('ordre.md', result.stderr)


class TestRealRepository(unittest.TestCase):
    """Le vrai document du dépôt."""

    def test_real_guide_is_up_to_date(self):
        """Structure d'un cours : le document guide-redaction/ordonnancement-structure-cours-pour-affichage-web.md cite tous les éléments des règles, dans l'ordre, et tous les codes du vérificateur sur la structure."""
        result = subprocess.run(
            [sys.executable, str(TOOLS / 'course_structure_guide.py'), str(ROOT)],
            capture_output=True, text=True, encoding='utf-8',
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == '__main__':
    unittest.main()
