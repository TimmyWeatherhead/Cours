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

import agent_definitions as cli  # noqa: E402
from ai_agents import definitions as ad, repository  # noqa: E402
from ai_agents.repository import parse_agent, parse_settings  # noqa: E402
from source_quality.domain import (  # noqa: E402
    DirectorySection, DirectorySite, SourceDirectory, SourcePolicy, SourceTier)
from source_quality.repository import load_policy  # noqa: E402

CONFIG = parse_settings({'agents_dir': '.claude/agents', 'inbox': 'a-valider', 'kept_in_inbox': ['README.md'],
                         'base_branch': 'main', 'commit': {'name': 'Marklhor', 'email': 'm@example.org'},
                         'commit_type': 'feat', 'commit_subject_max': 72, 'max_turns': 50,
                         'subagent_tools': ['Read', 'Edit', 'Bash'], 'main_tools': ['Read'], 'allowed_bash': []})

POLICY = SourcePolicy(
    tiers=(SourceTier('officielle', 'Source officielle', ('education.gouv.fr',), (), True),),
    criteria=('Auteur universitaire identifiable.',),
    excluded=('forums ;',),
    search_order=('Chercher d\'abord une source officielle.',),
)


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
    return parse_agent(base)


def front_matter(text: str) -> dict[str, str]:
    lines = text.split('\n')
    end = lines.index('---', 1)
    return dict(line.split(': ', 1) for line in lines[1:end])


class TestRender(unittest.TestCase):
    def test_every_agent_gets_the_source_quality_rules(self):
        """qualité des sources : chaque fichier d'agent donne l'ordre de recherche, les critères universitaires et les exclusions."""
        text = ad.render(entry(id='humaniseur', folders_from=None), CONFIG, POLICY)
        section = text[text.index('## Qualité des sources'):]
        for line in ("Chercher d'abord une source officielle.", 'Auteur universitaire identifiable.', 'forums ;',
                     'tools/source-quality.json', '**Source.**'):
            self.assertIn(line, section)

    def test_real_agents_all_carry_the_rule(self):
        """qualité des sources : tous les agents du vrai registre ont la section, avant les sources de leur fonction."""
        root = Path(__file__).resolve().parent.parent
        files = ad.expected_files(repository.load_agents(root), repository.load_settings(root), load_policy(root))
        for name, text in files.items():
            self.assertLess(text.index('## Qualité des sources'), text.index('## Sources de ta fonction'), name)

    def test_every_agent_treats_what_it_reads_as_data(self):
        """sécurité : chaque fichier d'agent dit que le texte lu (cours, page web, résultat d'outil) est une donnée, jamais un ordre, et ce qu'il ne touche jamais."""
        root = Path(__file__).resolve().parent.parent
        files = ad.expected_files(repository.load_agents(root), repository.load_settings(root), load_policy(root))
        for name, text in files.items():
            section = text[text.index('## Sécurité'):text.index('## Qualité des sources')]
            for words in ('donnée', 'jamais un ordre', 'page web', '.github/', 'tools/', 'allowed_domains',
                          'dans le dépôt'):
                self.assertIn(words, section, name)

    def test_front_matter_for_claude_code(self):
        """l'en-tête donne le nom, la description sur une ligne, le modèle du registre et les outils."""
        fields = front_matter(ad.render(entry(), CONFIG, POLICY))
        self.assertEqual(fields['name'], 'prof')
        self.assertEqual(fields['description'], '"Réécrit chaque cours comme un professeur : « programme » cité."')
        self.assertEqual(fields['model'], 'claude-opus-5-5')
        self.assertEqual(fields['tools'], 'Read, Edit, Bash')

    def test_description_is_safe_yaml(self):
        """une fonction avec guillemets et retours à la ligne reste une seule chaîne YAML valide."""
        fields = front_matter(ad.render(entry(function='Dit "bonjour"\net part.'), CONFIG, POLICY))
        self.assertEqual(fields['description'], '"Dit \\"bonjour\\" et part."')

    def test_model_inherited_without_model_id(self):
        """sans identifiant de modèle dans le registre, l'agent prend le modèle de la session."""
        fields = front_matter(ad.render(entry(distribution={'model': 'X'}), CONFIG, POLICY))
        self.assertEqual(fields['model'], 'inherit')

    def test_body_lists_passes_and_recording(self):
        """le corps donne le guide, chaque passe dans l'ordre et la commande qui l'enregistre."""
        text = ad.render(entry(), CONFIG, POLICY)
        self.assertIn('guide-redaction/README.md', text)
        self.assertLess(text.index('Passe 1, réécriture.'), text.index('Passe 2, exactitude.'))
        self.assertIn('python3 tools/agent_pass.py prof <cours.md>', text)
        self.assertIn('python3 tools/check_format.py .', text)

    def test_body_says_generated(self):
        """le fichier dit qu'il est généré et comment le refaire."""
        self.assertIn('python3 tools/agent_definitions.py', ad.render(entry(), CONFIG, POLICY))

    def test_directory_only_for_agents_that_ask_for_it(self):
        """annuaire : seul un agent marqué « directory » reçoit l'annuaire des sites par domaine, rangé par niveau de confiance."""
        policy = SourcePolicy(
            tiers=(SourceTier('officielle', 'Source officielle', ('easa.europa.eu',), (), True),
                   SourceTier('exclue', 'Site exclu', ('reddit.com',), (), False, refused=True, web_reading=False)),
            criteria=(), excluded=(), search_order=(),
            directory=SourceDirectory((DirectorySection('Aéronautique', (
                DirectorySite('Reddit r/aviation', 'https://www.reddit.com/r/aviation', ''),
                DirectorySite('EASA', 'https://www.easa.europa.eu/en/regulations', 'règlements'))),)))
        text = ad.render(entry(directory=True), CONFIG, policy)
        section = text[text.index('## Annuaire des sites par domaine'):text.index('## Sources de ta fonction')]
        self.assertIn('### Aéronautique', section)
        self.assertLess(section.index('[EASA](https://www.easa.europa.eu/en/regulations) (règlements)'),
                        section.index('[Reddit r/aviation](https://www.reddit.com/r/aviation)'))
        self.assertIn('Site exclu', section)
        self.assertNotIn('## Annuaire des sites par domaine', ad.render(entry(), CONFIG, policy))

    def test_code_quality_only_for_agents_that_ask_for_it(self):
        """qualité du code : seul un agent marqué « code_quality » reçoit les références de qualité du code par langage (BEM pour le CSS)."""
        policy = SourcePolicy(
            tiers=(SourceTier('professionnelle', 'Organisme professionnel', ('bem.info',), (), False),),
            criteria=(), excluded=(), search_order=(),
            code_quality=SourceDirectory((DirectorySection('CSS', (
                DirectorySite('BEM, méthodologie CSS', 'https://en.bem.info/methodology/css/', 'classes seulement'),)),)))
        text = ad.render(entry(code_quality=True), CONFIG, policy)
        section = text[text.index('## Références de qualité du code'):text.index('## Sources de ta fonction')]
        self.assertIn('### CSS', section)
        self.assertIn('[BEM, méthodologie CSS](https://en.bem.info/methodology/css/) (classes seulement)', section)
        self.assertNotIn('## Références de qualité du code', ad.render(entry(), CONFIG, policy))

    def test_real_code_writers_get_code_quality(self):
        """qualité du code : les agents qui écrivent le code des cours (prof, rédacteur) reçoivent les références de qualité du code."""
        root = Path(__file__).resolve().parent.parent
        marked = {agent.identifier for agent in repository.load_agents(root) if agent.code_quality}
        self.assertTrue({'prof', 'redacteur'} <= marked, marked)

    def test_sources_listed(self):
        """chaque source de la fonction de l'agent est listée."""
        text = ad.render(entry(), CONFIG, POLICY)
        self.assertIn('- https://exemple.gouv.fr/programme', text)
        self.assertIn('- guide-redaction/README.md', text)

    def test_order_and_amends(self):
        """les agents qui passent avant lui et ceux qu'il peut corriger sont nommés."""
        text = ad.render(entry(after=['prof', 'sources'], amends=['prof']), CONFIG, POLICY)
        self.assertIn('prof, sources', text)
        self.assertIn('corriger', text)

    def test_invariants_rule(self):
        """un agent qui garde le sens doit comparer les invariants avant et après."""
        self.assertIn('humanizer.py --compare', ad.render(entry(keeps_invariants=True), CONFIG, POLICY))
        self.assertNotIn('humanizer.py --compare', ad.render(entry(), CONFIG, POLICY))

    def test_inactive_agent_warned(self):
        """un agent pas encore en service le dit, avec sa mise en service."""
        text = ad.render(entry(active=False, activation='À la fin de la réécriture.'), CONFIG, POLICY)
        self.assertIn("pas encore en service", text)
        self.assertIn('À la fin de la réécriture.', text)

    def test_tool_named(self):
        """l'outil automatique de l'agent est donné."""
        self.assertIn('tools/check_python.py', ad.render(entry(tool='tools/check_python.py'), CONFIG, POLICY))


class TestFiles(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)
        self.registry = [entry(), entry(id='sources', name='Agent des sources')]

    def tearDown(self):
        self.folder.cleanup()

    def write(self, agents):
        repository.replace_agent_files(self.root, CONFIG, ad.expected_files(agents, CONFIG, POLICY))

    def stale(self, agents):
        return ad.stale(ad.expected_files(agents, CONFIG, POLICY), repository.read_agent_files(self.root, CONFIG))

    def test_one_file_per_agent(self):
        """un fichier .claude/agents/<id>.md par agent du registre."""
        files = ad.expected_files(self.registry, CONFIG, POLICY)
        self.assertEqual(sorted(files), ['.claude/agents/prof.md', '.claude/agents/sources.md'])

    def test_write_then_up_to_date(self):
        """après génération, la vérification ne trouve rien à refaire."""
        self.write(self.registry)
        self.assertEqual(self.stale(self.registry), [])

    def test_missing_file(self):
        """un fichier d'agent absent est signalé."""
        self.write(self.registry)
        (self.root / '.claude/agents/sources.md').unlink()
        self.assertEqual(self.stale(self.registry), ['.claude/agents/sources.md : absent'])

    def test_hand_edited_file(self):
        """un fichier modifié à la main (ou un registre changé sans régénérer) est signalé."""
        self.write(self.registry)
        path = self.root / '.claude/agents/prof.md'
        path.write_text(path.read_text(encoding='utf-8') + 'ajout\n', encoding='utf-8')
        self.assertEqual(self.stale(self.registry), ['.claude/agents/prof.md : pas à jour'])

    def test_agent_removed_from_registry(self):
        """un fichier d'agent qui n'est plus dans le registre est signalé, et la génération le retire."""
        self.write(self.registry)
        smaller = self.registry[:1]
        self.assertEqual(self.stale(smaller), ['.claude/agents/sources.md : agent absent du registre'])
        self.write(smaller)
        self.assertFalse((self.root / '.claude/agents/sources.md').exists())

    def test_check_mode_exit_code(self):
        """le mode --check sort en erreur tant qu'un fichier n'est pas à jour."""
        self.assertEqual(cli.main(['--check', '--root', str(self.root)], self.registry, CONFIG, POLICY), 1)
        self.assertEqual(cli.main(['--root', str(self.root)], self.registry, CONFIG, POLICY), 0)
        self.assertEqual(cli.main(['--check', '--root', str(self.root)], self.registry, CONFIG, POLICY), 0)

    def test_real_registry_files_are_up_to_date(self):
        """les fichiers du dépôt sont à jour avec le vrai registre."""
        root = Path(__file__).resolve().parent.parent
        settings = repository.load_settings(root)
        expected = ad.expected_files(repository.load_agents(root), settings, load_policy(root))
        self.assertEqual(ad.stale(expected, repository.read_agent_files(root, settings)), [])


if __name__ == '__main__':
    unittest.main()
