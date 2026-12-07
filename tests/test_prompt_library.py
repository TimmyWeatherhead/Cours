"""Tests of the prompt library (tools/prompt_library/, file prompts.md).

prompts.md gathers every prompt of the repository (the prompt that rebuilds
the site, the prompts that write a course, the definitions of the AI agents
and their guides) so that the site shows them together on its « Prompts »
page. The domain is tested with small texts, the checker on a temporary
repository, and the real prompts.md of the repository at the end. Each test's
docstring says in French what it checks: the test inventory (tests/README.md)
is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))

from prompt_library import PromptRules, expected_prompts, load_rules, read_library, review  # noqa: E402

RULES = load_rules(json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))['prompts'])

LIBRARY = """# Prompts

Texte libre avant le premier groupe.

## Recréer le site

- description : Le prompt qui recrée ce site en une seule requête.
- prompt : [Créer le site](informatique/prompt/site.md)

## Agents IA

- description : Les agents de Claude Code.
- en-tête : garder
- prompt : [Agent prof](.claude/agents/prof.md)
"""

FILES = {'informatique/prompt/site.md', '.claude/agents/prof.md'}


def codes(findings) -> list[str]:
    return [finding.code for finding in findings]


def checked(text: str = LIBRARY, files: set[str] = FILES, expected: set[str] = FILES) -> list[str]:
    library, findings = read_library(text, RULES)
    return codes(findings) + codes(review(library, files, expected))


class TestReadLibrary(unittest.TestCase):
    """Lecture de prompts.md : groupes « ## Nom », puis lignes « - clé : valeur »."""

    def test_groups_in_order(self):
        """Les groupes sont lus dans l'ordre du fichier, avec leur description et leurs prompts."""
        library, findings = read_library(LIBRARY, RULES)
        self.assertEqual([], codes(findings))
        self.assertEqual(['Recréer le site', 'Agents IA'], [group.name for group in library.groups])
        self.assertEqual('Le prompt qui recrée ce site en une seule requête.', library.groups[0].description)
        self.assertEqual(('Créer le site', 'informatique/prompt/site.md'), (library.groups[0].prompts[0].title, library.groups[0].prompts[0].path))

    def test_keep_front_matter(self):
        """« en-tête : garder » garde l'en-tête du fichier (agents de Claude Code) ; sinon il est retiré."""
        library, _ = read_library(LIBRARY, RULES)
        self.assertEqual([False, True], [group.keep_front_matter for group in library.groups])

    def test_line_without_key(self):
        """Ligne de liste sans « clé : valeur » : signalée."""
        self.assertEqual(['prompts-ligne'], checked(LIBRARY + '- un agent de plus\n'))

    def test_unknown_key(self):
        """Clé inconnue : signalée, avec les clés possibles."""
        self.assertEqual(['prompts-cle'], checked(LIBRARY.replace('- en-tête : garder', '- format : garder')))

    def test_unknown_front_matter_value(self):
        """« en-tête » ne vaut que « garder » ou « retirer »."""
        self.assertEqual(['prompts-cle'], checked(LIBRARY.replace('- en-tête : garder', '- en-tête : peut-être')))

    def test_prompt_without_link(self):
        """Ligne « prompt » sans lien Markdown : signalée."""
        self.assertEqual(['prompts-lien'], checked(LIBRARY + '- prompt : Agent sources\n'))

    def test_group_without_description(self):
        """Groupe sans description : signalé."""
        self.assertEqual(['prompts-description'], checked(LIBRARY.replace('- description : Les agents de Claude Code.\n', '')))

    def test_group_without_prompt(self):
        """Groupe sans aucun prompt : signalé."""
        text = LIBRARY + '\n## Vide\n\n- description : Rien encore.\n'
        self.assertEqual(['prompts-vide'], checked(text))

    def test_group_twice(self):
        """Deux groupes du même nom : signalé."""
        text = LIBRARY + '\n## Agents IA\n\n- description : Encore.\n- prompt : [Autre](informatique/prompt/site.md)\n'
        self.assertIn('prompts-doublon', checked(text))


class TestReview(unittest.TestCase):
    """Les prompts listés existent, et aucun prompt du dépôt n'est oublié."""

    def test_complete_library(self):
        """Bibliothèque complète : aucune remarque."""
        self.assertEqual([], checked())

    def test_missing_file(self):
        """Prompt listé dont le fichier n'existe pas : signalé."""
        self.assertEqual(['prompts-lien'], checked(files={'informatique/prompt/site.md'}, expected={'informatique/prompt/site.md'}))

    def test_forgotten_prompt(self):
        """Prompt du dépôt absent de prompts.md (nouvel agent par exemple) : signalé."""
        self.assertEqual(['prompts-absent'], checked(files=FILES | {'.claude/agents/sources.md'}, expected=FILES | {'.claude/agents/sources.md'}))

    def test_prompt_listed_twice(self):
        """Le même fichier listé deux fois : signalé."""
        text = LIBRARY.replace('- prompt : [Agent prof]', '- prompt : [Créer le site](informatique/prompt/site.md)\n- prompt : [Agent prof]')
        self.assertEqual(['prompts-doublon'], checked(text))


class TestExpectedPrompts(unittest.TestCase):
    """Les fichiers qui sont des prompts, d'après les motifs de format-rules.json."""

    def test_patterns(self):
        """Agents, prompts et gabarits des parcours, dossier prompt et guides : attendus ; index.md et cours : non."""
        files = {
            '.claude/agents/prof.md',
            'mathematiques/parcours/prompt-redaction-cours.md',
            'mathematiques/parcours/modele-chapitre.md',
            'mathematiques/parcours/fils-rouges.md',
            'informatique/prompt/index.md',
            'informatique/prompt/site-cours-en-une-requete.md',
            'guide-redaction/humaniseur/fr.md',
            'mathematiques/fil-1-linearite/integrales.md',
        }
        self.assertEqual({
            '.claude/agents/prof.md',
            'mathematiques/parcours/prompt-redaction-cours.md',
            'mathematiques/parcours/modele-chapitre.md',
            'informatique/prompt/site-cours-en-une-requete.md',
            'guide-redaction/humaniseur/fr.md',
        }, expected_prompts(files, RULES))

    def test_rules_from_config(self):
        """Les mots du fichier et les motifs viennent de format-rules.json, section « prompts »."""
        self.assertIsInstance(RULES, PromptRules)
        self.assertEqual('prompts.md', RULES.file)


class TestCheckFormat(unittest.TestCase):
    """Le vérificateur des cours contrôle prompts.md."""

    def test_checker_reports_forgotten_agent(self):
        """check_format signale un agent de .claude/agents absent de prompts.md."""
        import check_format as cf
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'prompts.md').write_text(LIBRARY, encoding='utf-8')
            for path in FILES | {'.claude/agents/sources.md'}:
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_text('# Prompt\n', encoding='utf-8')
            report = cf.Report()
            cf.check_prompts(root, report)
        self.assertEqual(['prompts-absent'], [problem.code for problem in report.problems])

    def test_real_library(self):
        """Le vrai prompts.md du dépôt liste tous les prompts, et seulement des fichiers qui existent."""
        import check_format as cf
        self.assertTrue((ROOT / RULES.file).is_file())
        report = cf.Report()
        cf.check_prompts(ROOT, report)
        self.assertEqual([], [(problem.code, problem.message) for problem in report.problems])


if __name__ == '__main__':
    unittest.main()
