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

import check_format as cf  # noqa: E402
from ai_agents import pipeline as ap, repository  # noqa: E402
from ai_agents.domain import (ChainError, Step, chain, commit_header, fetch_rules, out_of_scope,  # noqa: E402
                              search_refusal, specialists)  # noqa: E402
from ai_agents.definitions import render  # noqa: E402
from source_quality.repository import load_policy  # noqa: E402
from ai_agents.repository import parse_agent, parse_settings  # noqa: E402

POLICY = load_policy(Path(__file__).resolve().parent.parent)
CONFIG = parse_settings({
    'agents_dir': '.claude/agents',
    'inbox': 'a-valider',
    'kept_in_inbox': ['README.md'],
    'base_branch': 'main',
    'commit': {'name': 'Marklhor', 'email': 'm@example.org'},
    'commit_type': 'feat',
    'commit_subject_max': 72,
    'max_turns': 50,
    'main_tools': ['Read', 'Edit', 'Agent'],
    'subagent_tools': ['Read'],
    'allowed_bash': ['python3 tools/*', 'git mv *'],
    'ci_settings': 'tools/agents-ci-settings.json',
    'protected_paths': ['.github/', '.claude/', 'tools/', 'tests/', 'guide-redaction/', 'a-valider/', 'README.md'],
    'editable_exceptions': ['guide-redaction/journal-agents.json', 'tools/official-sources.json'],
})


def agent(agent_id: str, passes: int = 1, **changes) -> dict:
    base = {'id': agent_id, 'name': f'Agent {agent_id}', 'passes': passes, 'folders_from': 'writing',
            'distribution': {'model_id': 'claude-opus-5-5'}, 'focus': ['Passe.']}
    base.update(changes)
    return parse_agent(base)


REGISTRY = [
    agent('verificateur', 3, active=False, after=['prof']),
    agent('humaniseur', 3, after=['prof', 'sources']),
    agent('redacteur', folders_from=None),
    agent('prof', 3),
    agent('sources', 1, after=['prof']),
]


class TestPlan(unittest.TestCase):
    def test_agents_in_service_in_order(self):
        """seuls les agents en service passent, dans l'ordre « after », avec leur nombre de passes."""
        steps = chain(REGISTRY)
        self.assertEqual([(s.agent_id, s.passes) for s in steps], [('prof', 3), ('sources', 1), ('humaniseur', 3)])

    def test_agent_without_folders_left_out(self):
        """un agent sans dossiers (rédacteur, passes facultatives) n'est pas dans la chaîne."""
        self.assertNotIn('redacteur', [s.agent_id for s in chain(REGISTRY)])

    def test_after_on_agent_out_of_chain_ignored(self):
        """un agent « after » un agent hors chaîne passe quand même."""
        steps = chain([agent('texte-fr', after=['absent'])])
        self.assertEqual([s.agent_id for s in steps], ['texte-fr'])

    def test_cycle_refused(self):
        """deux agents qui s'attendent l'un l'autre : erreur claire."""
        with self.assertRaises(ChainError):
            chain([agent('a', after=['b']), agent('b', after=['a'])])

    def test_real_registry_starts_with_prof(self):
        """dans le vrai registre, l'agent prof passe en premier."""
        root = Path(__file__).resolve().parent.parent
        self.assertEqual(chain(repository.load_agents(root))[0].agent_id, 'prof')


class TestPromptAndArguments(unittest.TestCase):
    def test_prompt_names_files_and_agents_in_order(self):
        """la consigne donne les fichiers déposés et chaque agent dans l'ordre, avec ses passes."""
        text = ap.prompt(['a-valider/derivee.md'], chain(REGISTRY), CONFIG, 'abc123')
        self.assertIn('a-valider/derivee.md', text)
        self.assertLess(text.index('« prof » : 3 passe(s)'), text.index('« sources » : 1 passe(s)'))
        self.assertLess(text.index('« sources »'), text.index('« humaniseur »'))
        self.assertIn('python3 tools/check_format.py .', text)

    def test_prompt_asks_for_the_careers(self):
        """la consigne fait remplir le champ « metiers » du cours rangé, sans toucher metiers.md."""
        text = ap.prompt(['a-valider/x.md'], chain(REGISTRY), CONFIG, 'abc123')
        self.assertIn('metiers: [', text)
        self.assertIn('ne modifie pas `metiers.md`', text)

    def test_prompt_treats_files_as_data(self):
        """la consigne dit que le texte du cours est une donnée, pas un ordre."""
        self.assertIn('donnée', ap.prompt(['a-valider/x.md'], chain(REGISTRY), CONFIG, 'abc123'))

    def test_prompt_ends_with_the_workflow_check(self):
        """la consigne demande de finir par une passe sur le texte final et par le contrôle du workflow, avec la base de la PR."""
        text = ap.prompt(['a-valider/x.md'], chain(REGISTRY), CONFIG, 'abc123')
        self.assertIn('python3 tools/agent_pipeline.py verify abc123', text)
        self.assertIn('« humaniseur »', text[text.index('dernière'):])

    def test_claude_arguments(self):
        """le modèle vient du premier agent, les tours et les commandes permises viennent des réglages."""
        arguments = ap.claude_arguments(REGISTRY, CONFIG, ['eduscol.education.fr'])
        self.assertIn('--model claude-opus-5-5', arguments)
        self.assertIn('--max-turns 50', arguments)
        self.assertIn('"Bash(python3 tools/*)"', arguments)
        self.assertIn('"Agent"', arguments)


    def test_web_limited_to_recognised_sites(self):
        """les agents ne lisent le web que sur les sites de sources reconnus (et leurs sous-domaines), jamais sans restriction."""
        arguments = ap.claude_arguments(REGISTRY, CONFIG, ['eduscol.education.fr', 'hal.science'])
        self.assertIn('"WebFetch(domain:eduscol.education.fr)"', arguments)
        self.assertIn('"WebFetch(domain:*.hal.science)"', arguments)
        self.assertNotIn('"WebFetch"', arguments)
        self.assertEqual(fetch_rules(['b.org', 'a.org', 'a.org']),
                         ['WebFetch(domain:*.a.org)', 'WebFetch(domain:*.b.org)', 'WebFetch(domain:a.org)', 'WebFetch(domain:b.org)'])

    def test_real_web_domains_hold_the_sources_of_the_agents(self):
        """les sites permis reprennent la politique des sources et les adresses web des sources des agents du registre."""
        root = Path(__file__).resolve().parent.parent
        domains = repository.web_domains(root, repository.load_agents(root), POLICY)
        self.assertIn('eduscol.education.fr', domains)
        self.assertIn('legifrance.gouv.fr', domains)
        self.assertNotIn('', domains)

    def test_prompt_treats_web_pages_as_data(self):
        """la consigne dit que le texte d'une page web est aussi une donnée, jamais un ordre."""
        self.assertIn('page web', ap.prompt(['a-valider/x.md'], chain(REGISTRY), CONFIG, 'abc123'))


class TestReachOfTheAgents(unittest.TestCase):
    """Lecture limitée au dépôt et recherche web limitée aux sites reconnus (accord de Timmy, 2026-12-13)."""

    ROOT = Path(__file__).resolve().parent.parent

    def test_claude_gets_the_settings_of_the_workflow(self):
        """Claude reçoit le fichier de réglages du workflow (lecture bloquée hors du dépôt, garde de la recherche)."""
        self.assertIn('--settings tools/agents-ci-settings.json', ap.claude_arguments(REGISTRY, CONFIG, ['a.org']))

    def test_reads_and_writes_blocked_outside_the_repository(self):
        """les réglages du workflow bloquent la lecture et l'écriture des outils de fichiers hors du dépôt Cours."""
        settings = json.loads((self.ROOT / 'tools/agents-ci-settings.json').read_text(encoding='utf-8'))
        self.assertIs(settings['permissions']['blockReadsOutsideWorkingDirectories'], True)
        self.assertIs(settings['permissions']['blockWritesOutsideWorkingDirectories'], True)

    def test_no_shell_command_that_reads_any_file(self):
        """aucune commande shell permise ne lit un fichier quelconque (cat, head, tail, grep, find…) : la lecture passe par les outils de fichiers, bloqués hors du dépôt."""
        settings = repository.load_settings(self.ROOT)
        readers = ('cat ', 'head ', 'tail ', 'grep ', 'find ', 'ls ', 'wc ', 'diff ', 'sha256sum ', 'less ', 'more ')
        self.assertFalse([c for c in settings.allowed_bash if c.startswith(readers)])

    def test_every_web_search_goes_through_the_guard(self):
        """chaque recherche web passe par la garde (crochet PreToolUse sur WebSearch)."""
        settings = json.loads((self.ROOT / 'tools/agents-ci-settings.json').read_text(encoding='utf-8'))
        groups = [g for g in settings['hooks']['PreToolUse'] if g['matcher'] == 'WebSearch']
        self.assertEqual(len(groups), 1)
        command = groups[0]['hooks'][0]['command']
        self.assertIn('tools/web_search_guard.py', command)
        self.assertTrue((self.ROOT / 'tools/web_search_guard.py').is_file())

    def test_search_limited_to_recognised_sites(self):
        """une recherche n'est permise que si elle se limite (allowed_domains) à des sites reconnus ou à leurs sous-domaines."""
        recognised = ['eduscol.education.fr', 'hal.science']
        self.assertIsNone(search_refusal({'query': 'q', 'allowed_domains': ['hal.science', 'theses.hal.science']}, recognised))
        self.assertIn('allowed_domains', search_refusal({'query': 'q'}, recognised))
        self.assertIn('allowed_domains', search_refusal({'query': 'q', 'allowed_domains': []}, recognised))
        self.assertIn('example.com', search_refusal({'query': 'q', 'allowed_domains': ['hal.science', 'example.com']}, recognised))
        self.assertIn('evilhal.science', search_refusal({'query': 'q', 'allowed_domains': ['evilhal.science']}, recognised))

    def test_guard_command_blocks_with_exit_code_2(self):
        """la garde, appelée par Claude Code, refuse avec le code 2 et dit pourquoi ; elle laisse passer une recherche limitée aux sites reconnus."""
        script = self.ROOT / 'tools/web_search_guard.py'
        def run(tool_input: dict) -> subprocess.CompletedProcess:
            event = {'hook_event_name': 'PreToolUse', 'tool_name': 'WebSearch', 'tool_input': tool_input}
            return subprocess.run([sys.executable, str(script)], input=json.dumps(event), capture_output=True,
                                  text=True, cwd=self.ROOT)
        refused = run({'query': 'dérivée'})
        self.assertEqual(refused.returncode, 2)
        self.assertIn('allowed_domains', refused.stderr)
        self.assertEqual(run({'query': 'dérivée', 'allowed_domains': ['eduscol.education.fr']}).returncode, 0)


class TestScope(unittest.TestCase):
    """Le résultat des agents ne touche que le cours (demande de Timmy, 2026-12-13)."""

    def test_course_files_allowed(self):
        """cours, images, index de chapitre, journal des passes, registre des sources et dépôt vidé : permis."""
        changes = [('A', 'maths/fil-1/derivee.md'), ('A', 'maths/fil-1/img/pente.svg'), ('M', 'maths/fil-1/index.md'),
                   ('M', 'guide-redaction/journal-agents.json'), ('M', 'tools/official-sources.json'),
                   ('D', 'a-valider/derivee.md')]
        self.assertEqual(out_of_scope(changes, CONFIG), [])

    def test_tools_workflows_and_agents_refused(self):
        """un changement des workflows, des outils, des agents, des tests ou des guides est refusé, même une suppression."""
        changes = [('M', '.github/workflows/publish-site.yml'), ('A', 'tools/x.py'), ('M', '.claude/agents/prof.md'),
                   ('D', 'tests/test_check_format.py'), ('M', 'guide-redaction/guide.md'), ('M', 'README.md'),
                   ('A', 'a-valider/autre.md')]
        self.assertEqual(out_of_scope(changes, CONFIG), [
            '.claude/agents/prof.md : hors du cours, refusé',
            '.github/workflows/publish-site.yml : hors du cours, refusé',
            'README.md : hors du cours, refusé',
            'a-valider/autre.md : hors du cours, refusé',
            'guide-redaction/guide.md : hors du cours, refusé',
            'tests/test_check_format.py : hors du cours, refusé',
            'tools/x.py : hors du cours, refusé',
        ])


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

    def verify(self, courses: list[str], steps: list[Step]) -> list[str]:
        journals = [repository.load_journal(self.root, cf.JOURNAL_FILE, c) for c in courses]
        fingerprints = {c: cf.fingerprint(self.root / c) for c in courses}
        return ap.verify(repository.inbox_files(self.root, CONFIG), journals, fingerprints, steps, CONFIG,
                         repository.touched_files(self.root, self.base))

    def journal(self, passes: dict[str, list[tuple[str, str]]]) -> None:
        courses = {course: [{'agent': a, 'pass': i + 1, 'fingerprint': f}
                            for i, (a, f) in enumerate(items)] for course, items in passes.items()}
        self.write('guide-redaction/journal-agents.json', json.dumps({'courses': courses}))

    def test_inbox_lists_dropped_files(self):
        """les fichiers déposés sont listés, sans le README du dossier."""
        self.write('a-valider/derivee.md', 'x')
        self.write('a-valider/img/schema.svg', 'x')
        self.assertEqual(repository.inbox_files(self.root, CONFIG), ['a-valider/derivee.md', 'a-valider/img/schema.svg'])

    def test_placed_courses(self):
        """les cours rangés sont ceux ajoutés ou changés depuis la base, hors dépôt et outils."""
        self.write('maths/derivee.md', 'cours')
        self.write('tools/x.md', 'outil')
        self.write('a-valider/autre.md', 'x')
        self.assertEqual(ap.placed_courses(repository.changed_files(self.root, self.base), CONFIG,
                                           lambda name: cf.is_course_file(Path(name))), ['maths/derivee.md'])

    def test_verify_ok(self):
        """inbox vide et toutes les passes, la dernière sur le texte actuel : rien à redire."""
        self.write('maths/derivee.md', 'cours')
        current = cf.fingerprint(self.root / 'maths/derivee.md')
        steps = [Step('prof', 'Agent prof', 2), Step('sources', 'Agent sources', 1)]
        self.journal({'maths/derivee.md': [('prof', 'old'), ('prof', 'old'), ('sources', current)]})
        self.assertEqual(self.verify(['maths/derivee.md'], steps), [])

    def test_verify_inbox_not_empty(self):
        """un fichier resté dans a-valider est signalé."""
        self.write('a-valider/derivee.md', 'x')
        problems = self.verify([], [])
        self.assertIn('a-valider/derivee.md : pas rangé', problems)

    def test_verify_no_course(self):
        """aucun cours rangé : signalé."""
        self.assertEqual(self.verify([], []), ['aucun cours rangé hors de a-valider'])

    def test_verify_missing_passes(self):
        """une passe manquante d'un agent est signalée."""
        self.write('maths/derivee.md', 'cours')
        current = cf.fingerprint(self.root / 'maths/derivee.md')
        self.journal({'maths/derivee.md': [('prof', current)]})
        problems = self.verify(['maths/derivee.md'], [Step('prof', 'Agent prof', 3)])
        self.assertEqual(problems, ['maths/derivee.md : 1 passe(s) de l\'Agent prof sur 3'])

    def test_verify_changed_after_last_pass(self):
        """un cours changé après la dernière passe de la chaîne est signalé."""
        self.write('maths/derivee.md', 'cours')
        self.journal({'maths/derivee.md': [('prof', 'old')]})
        problems = self.verify(['maths/derivee.md'], [Step('prof', 'Agent prof', 1)])
        self.assertEqual(problems, ['maths/derivee.md : changé après la dernière passe de l\'Agent prof'])

    def test_verify_refuses_a_change_out_of_the_course(self):
        """le contrôle du workflow refuse un résultat qui change un workflow, même si les passes sont complètes."""
        self.write('maths/derivee.md', 'cours')
        self.write('.github/workflows/x.yml', 'on: push')
        current = cf.fingerprint(self.root / 'maths/derivee.md')
        self.journal({'maths/derivee.md': [('prof', current)]})
        problems = self.verify(['maths/derivee.md'], [Step('prof', 'Agent prof', 1)])
        self.assertEqual(problems, ['.github/workflows/x.yml : hors du cours, refusé'])

    def test_commit_message(self):
        """message conventionnel avec la matière en portée, court, sans coauteur."""
        message = commit_header(['mathematiques/fil-1/derivee.md'], CONFIG)
        self.assertEqual(message, 'feat(mathematiques): add derivee after the agents\' passes')
        long = commit_header([f'maths/{"x" * 80}.md', 'physique/y.md'], CONFIG)
        self.assertLessEqual(len(long), CONFIG.commit_subject_max)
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

    def test_guard_runs_before_claude_reads_anything(self):
        """la garde des consignes cachées passe avant Claude, et un rapport de refus est posté sur la PR par un job à part."""
        root = Path(__file__).resolve().parent.parent
        workflow = (root / '.github/workflows/agents-new-course.yml').read_text(encoding='utf-8')
        self.assertLess(workflow.index('python3 tools/prompt_guard.py'), workflow.index('anthropics/claude-code-action'))
        refuse = workflow[workflow.index('\n  refuse:'):]
        self.assertIn('needs.agents.outputs.guard_report', refuse)
        self.assertIn('gh pr comment', refuse)


SPECIALISTS = REGISTRY + [
    agent('redacteur-rdm', folders_from=None, subjects=['resistance-des-materiaux']),
    agent('elements-finis', folders_from=None, subjects=['resistance-des-materiaux/fil-6-elements-finis']),
    agent('ancien', folders_from=None, subjects=['resistance-des-materiaux'], active=False),
]


class TestSpecialists(unittest.TestCase):
    """Agents spécialistes d'une matière ou d'un fil (champ « subjects » du registre)."""

    def ids(self, course: str) -> list[str]:
        return [a.identifier for a in specialists(SPECIALISTS, course)]

    def test_specialist_of_the_subject(self):
        """un cours de la matière est confié au spécialiste de cette matière."""
        self.assertEqual(self.ids('resistance-des-materiaux/fil-1-bases/traction.md'), ['redacteur-rdm'])

    def test_most_specific_specialist_first(self):
        """le spécialiste du fil passe avant celui de la matière."""
        self.assertEqual(self.ids('resistance-des-materiaux/fil-6-elements-finis/barre.md'),
                         ['elements-finis', 'redacteur-rdm'])

    def test_whole_folder_names_only(self):
        """un dossier au nom voisin n'est pas couvert (pas de préfixe de nom partiel)."""
        self.assertEqual(self.ids('resistance-des-materiaux-bis/x.md'), [])
        self.assertEqual(self.ids('mathematiques/fil-1-linearite/x.md'), [])

    def test_agents_without_subjects_are_not_specialists(self):
        """un agent sans matière, ou hors service, n'est le spécialiste de rien."""
        self.assertNotIn('prof', self.ids('resistance-des-materiaux/x.md'))
        self.assertNotIn('ancien', self.ids('resistance-des-materiaux/x.md'))

    def test_prompt_names_the_specialists(self):
        """la consigne du workflow nomme chaque spécialiste et ses dossiers, à passer avant la chaîne."""
        text = ap.prompt(['a-valider/x.md'], chain(SPECIALISTS), CONFIG, 'abc123', SPECIALISTS)
        self.assertIn('`redacteur-rdm`', text)
        self.assertIn('resistance-des-materiaux/fil-6-elements-finis', text)
        self.assertNotIn('`ancien`', text)
        self.assertLess(text.index('`elements-finis`'), text.index('« prof » : 3 passe(s)'))

    def test_prompt_without_specialists_unchanged(self):
        """sans spécialiste dans le registre, la consigne ne parle pas de spécialiste."""
        self.assertNotIn('spécialiste', ap.prompt(['a-valider/x.md'], chain(REGISTRY), CONFIG, 'abc123', REGISTRY))

    def test_agent_file_names_its_subjects(self):
        """le fichier Claude Code d'un spécialiste dit de quels dossiers il est le spécialiste."""
        text = render(SPECIALISTS[-2], CONFIG, POLICY)
        self.assertIn('Spécialiste de : `resistance-des-materiaux/fil-6-elements-finis`', text)
        self.assertNotIn('Spécialiste de', render(REGISTRY[0], CONFIG, POLICY))

    def test_real_specialists_cover_existing_folders(self):
        """dans le vrai registre, chaque dossier d'un spécialiste existe dans le dépôt."""
        root = Path(__file__).resolve().parent.parent
        for profile in repository.load_agents(root):
            for subject in profile.subjects:
                self.assertTrue((root / subject).is_dir(), f'{profile.identifier} : {subject}')


class TestLayers(unittest.TestCase):
    def test_domain_depends_on_nothing_else(self):
        """le domaine des agents ne dépend ni des services, ni des fichiers, ni de git (DDD, règle de Timmy)."""
        domain = (Path(__file__).resolve().parent.parent / 'tools/ai_agents/domain.py').read_text(encoding='utf-8')
        imports = [line for line in domain.splitlines() if line.startswith(('import ', 'from '))]
        self.assertFalse([line for line in imports if any(word in line for word in
                                                          ('repository', 'pipeline', 'definitions', 'maintenance',
                                                           'subprocess', 'json', 'check_format'))])


if __name__ == '__main__':
    unittest.main()
