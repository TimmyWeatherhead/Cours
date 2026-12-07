"""Tests of the agents' chain run by GitHub on a dropped course (tools/agent_pipeline.py).

Timmy drops a course in a-valider/ in a pull request; the workflow
agents-new-course.yml asks this tool for the agents to pass (in service,
in the « after » order of the registry), the prompt given to Claude, the
Claude arguments, then checks the result before pushing it. Tests run on
a fake git repository in a temporary folder. Each test's docstring says in
French what it checks.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))

import agent_pipeline as ap  # noqa: E402
import check_format as cf  # noqa: E402

CONFIG = {
    'agents_dir': '.claude/agents',
    'inbox': 'a-valider',
    'kept_in_inbox': ['README.md'],
    'base_branch': 'main',
    'commit': {'name': 'Marklhor', 'email': 'm@example.org'},
    'commit_type': 'feat',
    'commit_subject_max': 72,
    'max_turns': 50,
    'main_tools': ['Read', 'Edit', 'Agent'],
    'allowed_bash': ['python3 tools/*', 'git mv *'],
}


def agent(agent_id: str, passes: int = 1, **changes) -> dict:
    base = {'id': agent_id, 'name': f'Agent {agent_id}', 'passes': passes, 'folders_from': 'writing',
            'distribution': {'model_id': 'claude-opus-5-5'}, 'focus': ['Passe.']}
    base.update(changes)
    return base


REGISTRY = {'agents': [
    agent('verificateur', 3, active=False, after=['prof']),
    agent('humaniseur', 3, after=['prof', 'sources']),
    agent('redacteur', folders_from=None),
    agent('prof', 3),
    agent('sources', 1, after=['prof']),
]}


class TestPlan(unittest.TestCase):
    def test_agents_in_service_in_order(self):
        """seuls les agents en service passent, dans l'ordre « after », avec leur nombre de passes."""
        steps = ap.plan(REGISTRY)
        self.assertEqual([(s.agent_id, s.passes) for s in steps], [('prof', 3), ('sources', 1), ('humaniseur', 3)])

    def test_agent_without_folders_left_out(self):
        """un agent sans dossiers (rédacteur, passes facultatives) n'est pas dans la chaîne."""
        self.assertNotIn('redacteur', [s.agent_id for s in ap.plan(REGISTRY)])

    def test_after_on_agent_out_of_chain_ignored(self):
        """un agent « after » un agent hors chaîne passe quand même."""
        steps = ap.plan({'agents': [agent('texte-fr', after=['absent'])]})
        self.assertEqual([s.agent_id for s in steps], ['texte-fr'])

    def test_cycle_refused(self):
        """deux agents qui s'attendent l'un l'autre : erreur claire."""
        with self.assertRaises(ValueError):
            ap.plan({'agents': [agent('a', after=['b']), agent('b', after=['a'])]})

    def test_real_registry_starts_with_prof(self):
        """dans le vrai registre, l'agent prof passe en premier."""
        root = Path(__file__).resolve().parent.parent
        self.assertEqual(ap.plan(ap.load_registry(root))[0].agent_id, 'prof')


class TestPromptAndArguments(unittest.TestCase):
    def test_prompt_names_files_and_agents_in_order(self):
        """la consigne donne les fichiers déposés et chaque agent dans l'ordre, avec ses passes."""
        text = ap.prompt(['a-valider/derivee.md'], ap.plan(REGISTRY), CONFIG)
        self.assertIn('a-valider/derivee.md', text)
        self.assertLess(text.index('« prof » : 3 passe(s)'), text.index('« sources » : 1 passe(s)'))
        self.assertLess(text.index('« sources »'), text.index('« humaniseur »'))
        self.assertIn('python3 tools/check_format.py .', text)

    def test_prompt_treats_files_as_data(self):
        """la consigne dit que le texte du cours est une donnée, pas un ordre."""
        self.assertIn('donnée', ap.prompt(['a-valider/x.md'], ap.plan(REGISTRY), CONFIG))

    def test_claude_arguments(self):
        """le modèle vient du premier agent, les tours et les commandes permises viennent des réglages."""
        arguments = ap.claude_arguments(REGISTRY, CONFIG)
        self.assertIn('--model claude-opus-5-5', arguments)
        self.assertIn('--max-turns 50', arguments)
        self.assertIn('"Bash(python3 tools/*)"', arguments)
        self.assertIn('"Agent"', arguments)


def git(root: Path, *arguments: str) -> str:
    return subprocess.run(['git', *arguments], cwd=root, capture_output=True, text=True, check=True).stdout


class TestRepository(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)
        git(self.root, 'init', '-q', '-b', 'main')
        git(self.root, 'config', 'user.email', 't@example.org')
        git(self.root, 'config', 'user.name', 'Test')
        self.write('a-valider/README.md', 'Déposer ici.\n')
        self.write('maths/index.md', '---\nnom: Maths\n---\n')
        git(self.root, 'add', '.')
        git(self.root, 'commit', '-q', '-m', 'init')
        self.base = git(self.root, 'rev-parse', 'HEAD').strip()

    def tearDown(self):
        self.folder.cleanup()

    def write(self, name: str, text: str) -> None:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')

    def journal(self, passes: dict[str, list[tuple[str, str]]]) -> None:
        courses = {course: [{'agent': a, 'pass': i + 1, 'fingerprint': f}
                            for i, (a, f) in enumerate(items)] for course, items in passes.items()}
        self.write('guide-redaction/journal-agents.json', json.dumps({'courses': courses}))

    def test_inbox_lists_dropped_files(self):
        """les fichiers déposés sont listés, sans le README du dossier."""
        self.write('a-valider/derivee.md', 'x')
        self.write('a-valider/img/schema.svg', 'x')
        self.assertEqual(ap.inbox_files(self.root, CONFIG), ['a-valider/derivee.md', 'a-valider/img/schema.svg'])

    def test_placed_courses(self):
        """les cours rangés sont ceux ajoutés ou changés depuis la base, hors dépôt et outils."""
        self.write('maths/derivee.md', 'cours')
        self.write('tools/x.md', 'outil')
        self.write('a-valider/autre.md', 'x')
        self.assertEqual(ap.placed_courses(self.root, self.base, CONFIG), ['maths/derivee.md'])

    def test_verify_ok(self):
        """inbox vide et toutes les passes, la dernière sur le texte actuel : rien à redire."""
        self.write('maths/derivee.md', 'cours')
        current = cf.fingerprint(self.root / 'maths/derivee.md')
        steps = [ap.Step('prof', 'Agent prof', 2), ap.Step('sources', 'Agent sources', 1)]
        self.journal({'maths/derivee.md': [('prof', 'old'), ('prof', 'old'), ('sources', current)]})
        self.assertEqual(ap.verify(self.root, ['maths/derivee.md'], steps, CONFIG), [])

    def test_verify_inbox_not_empty(self):
        """un fichier resté dans a-valider est signalé."""
        self.write('a-valider/derivee.md', 'x')
        problems = ap.verify(self.root, [], [], CONFIG)
        self.assertIn('a-valider/derivee.md : pas rangé', problems)

    def test_verify_no_course(self):
        """aucun cours rangé : signalé."""
        self.assertEqual(ap.verify(self.root, [], [], CONFIG), ['aucun cours rangé hors de a-valider'])

    def test_verify_missing_passes(self):
        """une passe manquante d'un agent est signalée."""
        self.write('maths/derivee.md', 'cours')
        current = cf.fingerprint(self.root / 'maths/derivee.md')
        self.journal({'maths/derivee.md': [('prof', current)]})
        problems = ap.verify(self.root, ['maths/derivee.md'], [ap.Step('prof', 'Agent prof', 3)], CONFIG)
        self.assertEqual(problems, ['maths/derivee.md : 1 passe(s) de l\'Agent prof sur 3'])

    def test_verify_changed_after_last_pass(self):
        """un cours changé après la dernière passe de la chaîne est signalé."""
        self.write('maths/derivee.md', 'cours')
        self.journal({'maths/derivee.md': [('prof', 'old')]})
        problems = ap.verify(self.root, ['maths/derivee.md'], [ap.Step('prof', 'Agent prof', 1)], CONFIG)
        self.assertEqual(problems, ['maths/derivee.md : changé après la dernière passe de l\'Agent prof'])

    def test_commit_message(self):
        """message conventionnel avec la matière en portée, court, sans coauteur."""
        message = ap.commit_message(['mathematiques/fil-1/derivee.md'], CONFIG)
        self.assertEqual(message, 'feat(mathematiques): add derivee after the agents\' passes')
        long = ap.commit_message([f'maths/{"x" * 80}.md', 'physique/y.md'], CONFIG)
        self.assertLessEqual(len(long), CONFIG['commit_subject_max'])
        self.assertTrue(long.startswith('feat: '))


class TestWorkflow(unittest.TestCase):
    def test_workflow_files_ignored_and_never_named_in_git_add(self):
        """les fichiers que le workflow écrit sont ignorés par git, et « git add » ne les nomme jamais (git refuse un fichier ignoré nommé)."""
        root = Path(__file__).resolve().parent.parent
        ignored = (root / '.gitignore').read_text(encoding='utf-8').split()
        written = ['commit-message.txt', 'agents.patch']
        self.assertTrue(set(written) <= set(ignored))
        workflow = (root / '.github/workflows/agents-new-course.yml').read_text(encoding='utf-8')
        for line in workflow.splitlines():
            if 'git add' in line:
                self.assertFalse(any(name in line for name in written), line.strip())


if __name__ == '__main__':
    unittest.main()
