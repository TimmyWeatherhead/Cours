"""Tests of the prompt manager (tools/prompt_manager/).

The document guide-redaction/gestionnaire-des-prompts-cours.md says how to use
the files of Timmy's local folder MesAgents\\claude-code (agents, guides,
writing prompts, registry) to write a course, a thread of courses (fil rouge)
or a course that follows a French official programme. Its prose is written
by hand; the parts that follow the registry of the agents (tools/agents.json)
and the list of the copies (tools/prompt-manager.json) are written between
« <!-- debut:nom --> » and « <!-- fin:nom --> » markers by the tool, which
fails in CI when they are no longer up to date, and compares the local copies
with the files of the repository (--compare). The domain is tested with
small data, the command on a temporary repository, and the real repository
at the end. Each test's docstring says in French what it checks: the test
inventory (tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))

from ai_agents.domain import AgentProfile, chain  # noqa: E402
from prompt_manager import (  # noqa: E402
    MISSING_COPY,
    MISSING_MARKER,
    STALE_COPY,
    Copy,
    LocalPrompt,
    compare_copies,
    fill,
    render_blocks,
)


def agent(identifier: str, passes: int = 1, folders: str | None = 'writing', after: tuple[str, ...] = (),
          subjects: tuple[str, ...] = (), active: bool = True) -> AgentProfile:
    return AgentProfile(
        identifier=identifier, name=f'Agent {identifier}', function=f'Fait le travail {identifier}.',
        model_id=None, guide=f'guide-redaction/{identifier}.md', passes=passes,
        focus=tuple(f'Passe {n}, objet {n}' for n in range(1, passes + 1)), folders_from=folders,
        after=after, subjects=subjects, active=active,
    )


AGENTS = [
    agent('prof', passes=2),
    agent('humaniseur', after=('prof',)),
    agent('redacteur', folders=None),
    agent('redacteur-rdm', folders=None, subjects=('resistance-des-materiaux',)),
]
COPIES = (
    Copy('agents/', '.claude/agents/', ('*.md',)),
    Copy('registre-prompts-cours.md', 'prompts.md', ()),
)
LOCAL = (LocalPrompt('redaction/management/prompt-redaction-cours.md', 'Prompt de rédaction du management.'),)

TEMPLATE = """# Gestionnaire

Texte écrit à la main.

<!-- debut:chaine -->
ancien contenu
<!-- fin:chaine -->

<!-- debut:specialistes -->
<!-- fin:specialistes -->

<!-- debut:copies -->
<!-- fin:copies -->

<!-- debut:locaux -->
<!-- fin:locaux -->

Fin écrite à la main.
"""


def codes(findings) -> list[str]:
    return [finding.code for finding in findings]


class TestRenderBlocks(unittest.TestCase):
    """Les parties écrites par l'outil depuis le registre des agents et la liste des copies."""

    def setUp(self):
        self.blocks = render_blocks(AGENTS, chain(AGENTS), COPIES, LOCAL)

    def test_chain_lists_agents_in_order_with_their_passes(self):
        """Gestionnaire des prompts : la chaîne donne les agents en service dans l'ordre du registre (« after »), avec chaque passe et son objet, et le fichier local de l'agent."""
        text = self.blocks['chaine']
        self.assertLess(text.index('Agent prof'), text.index('Agent humaniseur'))
        self.assertIn('Passe 2, objet 2', text)
        self.assertIn('agents/prof.md', text)
        self.assertNotIn('Agent redacteur', text)

    def test_specialists_are_the_agents_out_of_the_chain(self):
        """Gestionnaire des prompts : les agents hors de la chaîne (rédacteurs, spécialistes) sont listés à part, avec les dossiers qu'ils relisent."""
        text = self.blocks['specialistes']
        self.assertIn('Agent redacteur', text)
        self.assertIn('`resistance-des-materiaux`', text)
        self.assertIn('agents/redacteur-rdm.md', text)
        self.assertNotIn('Agent prof', text)

    def test_copies_and_local_prompts_are_listed(self):
        """Gestionnaire des prompts : chaque copie dit son original dans le dépôt Cours ; chaque prompt seulement local dit son rôle."""
        self.assertIn('`registre-prompts-cours.md`', self.blocks['copies'])
        self.assertIn('`prompts.md`', self.blocks['copies'])
        self.assertIn('Prompt de rédaction du management.', self.blocks['locaux'])

    def test_render_is_stable(self):
        """Gestionnaire des prompts : deux écritures donnent le même texte (ni date ni ordre au hasard)."""
        self.assertEqual(self.blocks, render_blocks(AGENTS, chain(AGENTS), COPIES, LOCAL))


class TestFill(unittest.TestCase):
    """Remplissage des parties marquées du document écrit à la main."""

    def test_replaces_only_the_marked_parts(self):
        """Gestionnaire des prompts : seules les parties entre « <!-- debut:nom --> » et « <!-- fin:nom --> » changent ; le texte écrit à la main reste."""
        text, findings = fill(TEMPLATE, {'chaine': 'nouveau', 'specialistes': 'a', 'copies': 'b', 'locaux': 'c'})
        self.assertEqual(findings, ())
        self.assertIn('<!-- debut:chaine -->\nnouveau\n<!-- fin:chaine -->', text)
        self.assertNotIn('ancien contenu', text)
        self.assertTrue(text.startswith('# Gestionnaire\n\nTexte écrit à la main.'))
        self.assertTrue(text.endswith('Fin écrite à la main.\n'))

    def test_fill_twice_gives_the_same_text(self):
        """Gestionnaire des prompts : remplir un document déjà rempli ne change rien."""
        blocks = {'chaine': 'x', 'specialistes': 'y', 'copies': 'z', 'locaux': 'w'}
        once, _ = fill(TEMPLATE, blocks)
        twice, _ = fill(once, blocks)
        self.assertEqual(once, twice)

    def test_missing_marker_is_reported(self):
        """Gestionnaire des prompts : une partie dont les repères ont disparu du document est signalée."""
        _, findings = fill(TEMPLATE.replace('<!-- fin:locaux -->\n', ''), {'chaine': 'x', 'specialistes': 'y', 'copies': 'z', 'locaux': 'w'})
        self.assertEqual(codes(findings), [MISSING_MARKER])
        self.assertIn('locaux', findings[0].message)


class TestCompareCopies(unittest.TestCase):
    """Comparaison des copies du dossier local avec les fichiers du dépôt."""

    def test_missing_and_stale_copies(self):
        """Gestionnaire des prompts : une copie absente ou différente de l'original est signalée ; une copie à jour ne l'est pas."""
        expected = {'agents/prof.md': 'aaa', 'agents/humaniseur.md': 'bbb', 'registre-prompts-cours.md': 'ccc'}
        present = {'agents/prof.md': 'aaa', 'registre-prompts-cours.md': 'old'}
        findings = compare_copies(expected, present)
        self.assertEqual(codes(findings), [MISSING_COPY, STALE_COPY])
        self.assertIn('agents/humaniseur.md', findings[0].message)
        self.assertIn('registre-prompts-cours.md', findings[1].message)

    def test_domain_reads_no_file(self):
        """Gestionnaire des prompts : le domaine ne lit aucun fichier (DDD, règle de Timmy)."""
        domain = (TOOLS / 'prompt_manager' / 'domain.py').read_text(encoding='utf-8')
        for forbidden in ('open(', 'read_text', 'Path(', 'import os'):
            self.assertNotIn(forbidden, domain)


class TestCommand(unittest.TestCase):
    """La commande tools/prompt_manager.py sur un dépôt temporaire."""

    def make_repository(self, folder: Path) -> None:
        for name in ('tools', '.claude/agents', 'guide-redaction'):
            (folder / name).mkdir(parents=True)
        for name in ('agents.json', 'agents-pipeline.json'):
            shutil.copy(TOOLS / name, folder / 'tools' / name)
        settings = {
            'document': 'guide-redaction/gestionnaire.md',
            'copies': [
                {'local': 'agents/', 'source': '.claude/agents/', 'patterns': ['*.md']},
                {'local': 'registre-prompts-cours.md', 'source': 'prompts.md'},
            ],
            'local_only': [{'local': 'redaction/management/prompt-redaction-cours.md', 'role': 'Management.'}],
        }
        (folder / 'tools/prompt-manager.json').write_text(json.dumps(settings, ensure_ascii=False), encoding='utf-8')
        (folder / 'guide-redaction/gestionnaire.md').write_text(TEMPLATE, encoding='utf-8')
        (folder / '.claude/agents/prof.md').write_text('prof', encoding='utf-8')
        (folder / 'prompts.md').write_text('# Prompts\n', encoding='utf-8')

    def run_command(self, folder: Path, *arguments: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOLS / 'prompt_manager.py'), str(folder), *arguments],
            capture_output=True, text=True, encoding='utf-8',
        )

    def test_writes_then_check_passes_and_copies(self):
        """Gestionnaire des prompts : la commande remplit le document et en écrit la copie (--copy-to) ; --check passe ensuite."""
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            self.make_repository(folder)
            self.assertEqual(self.run_command(folder, '--check').returncode, 1)
            copy = folder / 'local' / 'gestionnaire.md'
            result = self.run_command(folder, '--copy-to', str(copy))
            self.assertEqual(result.returncode, 0, result.stderr)
            written = (folder / 'guide-redaction/gestionnaire.md').read_text(encoding='utf-8')
            self.assertIn('Agent prof', written)
            self.assertEqual(copy.read_text(encoding='utf-8'), written)
            self.assertEqual(self.run_command(folder, '--check').returncode, 0)

    def test_compare_reports_stale_local_copies(self):
        """Gestionnaire des prompts : --compare <dossier local> signale les copies absentes ou anciennes, et passe quand elles sont à jour."""
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            self.make_repository(folder)
            local = folder / 'MesAgents'
            (local / 'agents').mkdir(parents=True)
            (local / 'agents/prof.md').write_text('ancien prof', encoding='utf-8')
            result = self.run_command(folder, '--compare', str(local))
            self.assertEqual(result.returncode, 1)
            self.assertIn('agents/prof.md', result.stderr)
            self.assertIn('registre-prompts-cours.md', result.stderr)
            (local / 'agents/prof.md').write_text('prof', encoding='utf-8')
            (local / 'registre-prompts-cours.md').write_text('# Prompts\n', encoding='utf-8')
            self.assertEqual(self.run_command(folder, '--compare', str(local)).returncode, 0)


class TestRealRepository(unittest.TestCase):
    """Le vrai document du dépôt."""

    def test_real_document_is_up_to_date(self):
        """Gestionnaire des prompts : guide-redaction/gestionnaire-des-prompts-cours.md suit le registre des agents et la liste des copies."""
        result = subprocess.run(
            [sys.executable, str(TOOLS / 'prompt_manager.py'), str(ROOT), '--check'],
            capture_output=True, text=True, encoding='utf-8',
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_every_copy_has_its_original(self):
        """Gestionnaire des prompts : chaque copie listée dans tools/prompt-manager.json a son original dans le dépôt."""
        settings = json.loads((TOOLS / 'prompt-manager.json').read_text(encoding='utf-8'))
        for copy in settings['copies']:
            self.assertTrue((ROOT / copy['source']).exists(), copy['source'])


if __name__ == '__main__':
    unittest.main()
