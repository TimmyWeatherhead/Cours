"""Tests of the Claude Code agent files (tools/agent_definitions.py).

Each agent of tools/agents.json gets a file .claude/agents/<id>.md that
Claude Code reads (on Timmy's computer and in the GitHub workflow). The
files are generated, never written by hand: the check mode tells when one
is missing, different or no longer in the registry. Tests run on a fake
repository written in a temporary folder. Each test's docstring says in
French what it checks.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))

import agent_definitions as ad  # noqa: E402

CONFIG = {'agents_dir': '.claude/agents', 'subagent_tools': ['Read', 'Edit', 'Bash']}


def entry(**changes) -> dict:
    base = {
        'id': 'prof',
        'name': 'Agent prof',
        'function': 'Réécrit chaque cours comme un professeur : « programme » cité.',
        'distribution': {'model': 'Claude Opus 5.5', 'model_id': 'claude-opus-5-5'},
        'guide': 'guide-redaction/README.md',
        'passes': 2,
        'focus': ['Passe 1, réécriture.', 'Passe 2, exactitude.'],
        'folders_from': 'writing',
        'sources': ['https://exemple.gouv.fr/programme', 'guide-redaction/README.md'],
    }
    base.update(changes)
    return base


def front_matter(text: str) -> dict[str, str]:
    lines = text.split('\n')
    end = lines.index('---', 1)
    return dict(line.split(': ', 1) for line in lines[1:end])


class TestRender(unittest.TestCase):
    def test_front_matter_for_claude_code(self):
        """l'en-tête donne le nom, la description sur une ligne, le modèle du registre et les outils."""
        fields = front_matter(ad.render(entry(), CONFIG))
        self.assertEqual(fields['name'], 'prof')
        self.assertEqual(fields['description'], '"Réécrit chaque cours comme un professeur : « programme » cité."')
        self.assertEqual(fields['model'], 'claude-opus-5-5')
        self.assertEqual(fields['tools'], 'Read, Edit, Bash')

    def test_description_is_safe_yaml(self):
        """une fonction avec guillemets et retours à la ligne reste une seule chaîne YAML valide."""
        fields = front_matter(ad.render(entry(function='Dit "bonjour"\net part.'), CONFIG))
        self.assertEqual(fields['description'], '"Dit \\"bonjour\\" et part."')

    def test_model_inherited_without_model_id(self):
        """sans identifiant de modèle dans le registre, l'agent prend le modèle de la session."""
        fields = front_matter(ad.render(entry(distribution={'model': 'X'}), CONFIG))
        self.assertEqual(fields['model'], 'inherit')

    def test_body_lists_passes_and_recording(self):
        """le corps donne le guide, chaque passe dans l'ordre et la commande qui l'enregistre."""
        text = ad.render(entry(), CONFIG)
        self.assertIn('guide-redaction/README.md', text)
        self.assertLess(text.index('Passe 1, réécriture.'), text.index('Passe 2, exactitude.'))
        self.assertIn('python3 tools/agent_pass.py prof <cours.md>', text)
        self.assertIn('python3 tools/check_format.py .', text)

    def test_body_says_generated(self):
        """le fichier dit qu'il est généré et comment le refaire."""
        self.assertIn('python3 tools/agent_definitions.py', ad.render(entry(), CONFIG))

    def test_sources_listed(self):
        """chaque source de la fonction de l'agent est listée."""
        text = ad.render(entry(), CONFIG)
        self.assertIn('- https://exemple.gouv.fr/programme', text)
        self.assertIn('- guide-redaction/README.md', text)

    def test_order_and_amends(self):
        """les agents qui passent avant lui et ceux qu'il peut corriger sont nommés."""
        text = ad.render(entry(after=['prof', 'sources'], amends=['prof']), CONFIG)
        self.assertIn('prof, sources', text)
        self.assertIn('corriger', text)

    def test_invariants_rule(self):
        """un agent qui garde le sens doit comparer les invariants avant et après."""
        self.assertIn('humanizer.py --compare', ad.render(entry(keeps_invariants=True), CONFIG))
        self.assertNotIn('humanizer.py --compare', ad.render(entry(), CONFIG))

    def test_inactive_agent_warned(self):
        """un agent pas encore en service le dit, avec sa mise en service."""
        text = ad.render(entry(active=False, activation='À la fin de la réécriture.'), CONFIG)
        self.assertIn("pas encore en service", text)
        self.assertIn('À la fin de la réécriture.', text)

    def test_tool_named(self):
        """l'outil automatique de l'agent est donné."""
        self.assertIn('tools/check_python.py', ad.render(entry(tool='tools/check_python.py'), CONFIG))


class TestFiles(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)
        self.registry = {'agents': [entry(), entry(id='sources', name='Agent des sources')]}

    def tearDown(self):
        self.folder.cleanup()

    def test_one_file_per_agent(self):
        """un fichier .claude/agents/<id>.md par agent du registre."""
        files = ad.expected_files(self.registry, CONFIG)
        self.assertEqual(sorted(files), ['.claude/agents/prof.md', '.claude/agents/sources.md'])

    def test_write_then_up_to_date(self):
        """après génération, la vérification ne trouve rien à refaire."""
        ad.write(self.root, self.registry, CONFIG)
        self.assertEqual(ad.stale(self.root, self.registry, CONFIG), [])

    def test_missing_file(self):
        """un fichier d'agent absent est signalé."""
        ad.write(self.root, self.registry, CONFIG)
        (self.root / '.claude/agents/sources.md').unlink()
        self.assertEqual(ad.stale(self.root, self.registry, CONFIG), ['.claude/agents/sources.md : absent'])

    def test_hand_edited_file(self):
        """un fichier modifié à la main (ou un registre changé sans régénérer) est signalé."""
        ad.write(self.root, self.registry, CONFIG)
        path = self.root / '.claude/agents/prof.md'
        path.write_text(path.read_text(encoding='utf-8') + 'ajout\n', encoding='utf-8')
        self.assertEqual(ad.stale(self.root, self.registry, CONFIG), ['.claude/agents/prof.md : pas à jour'])

    def test_agent_removed_from_registry(self):
        """un fichier d'agent qui n'est plus dans le registre est signalé, et la génération le retire."""
        ad.write(self.root, self.registry, CONFIG)
        smaller = {'agents': self.registry['agents'][:1]}
        self.assertEqual(ad.stale(self.root, smaller, CONFIG), ['.claude/agents/sources.md : agent absent du registre'])
        ad.write(self.root, smaller, CONFIG)
        self.assertFalse((self.root / '.claude/agents/sources.md').exists())

    def test_check_mode_exit_code(self):
        """le mode --check sort en erreur tant qu'un fichier n'est pas à jour."""
        self.assertEqual(ad.main(['--check', '--root', str(self.root)], self.registry, CONFIG), 1)
        self.assertEqual(ad.main(['--root', str(self.root)], self.registry, CONFIG), 0)
        self.assertEqual(ad.main(['--check', '--root', str(self.root)], self.registry, CONFIG), 0)

    def test_real_registry_files_are_up_to_date(self):
        """les fichiers du dépôt sont à jour avec le vrai registre."""
        root = Path(__file__).resolve().parent.parent
        self.assertEqual(ad.stale(root, ad.load_registry(root), ad.load_config(root)), [])


if __name__ == '__main__':
    unittest.main()
