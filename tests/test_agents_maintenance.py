"""Tests of the Monday upkeep of the agents (tools/agents_maintenance.py).

Asked by Timmy on 2026-12-06: the agents' sources must be checked regularly
and what changed must be treated. The Monday workflow (check-sources.yml)
joins the review of the official texts (tools/check_sources.py) and the
dead sources of the agents found by tools/check_links.py --sources-only,
posts one issue, and gives Claude a prompt when there is work. Each test's
docstring says in French what it checks.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))

from ai_agents import maintenance as am  # noqa: E402
from official_sources.domain import OfficialText  # noqa: E402
from official_sources.review import Review  # noqa: E402

TEXT = OfficialText(identifier='cycle4', citation='Programme du cycle 4', authority='france',
                    url='https://www.education.gouv.fr/bo/x', status='en vigueur', applies_from=None,
                    applies_until=date(2027, 8, 31), replaced_by=None, verified=date(2026, 11, 1))
NOTHING = Review([], [], '# Sources officielles à revérifier\n\nRien à revérifier.')
BROKEN = {'https://mort.fr/guide': ['tools/agents.json · humaniseur']}


class TestUpkeep(unittest.TestCase):
    def test_no_work(self):
        """rien à revérifier et aucune source morte : pas de consigne, Claude ne tourne pas."""
        self.assertEqual(am.prompt(NOTHING, {}), '')

    def test_due_text_goes_to_sources_agent(self):
        """un texte à revérifier est confié au sous-agent des sources, avec son identifiant."""
        text = am.prompt(Review([TEXT], [], '…'), {})
        self.assertIn('`sources`', text)
        self.assertIn('cycle4', text)
        self.assertIn('verified', text)

    def test_ending_text_listed(self):
        """un texte qui cesse bientôt de s'appliquer est listé avec sa date de fin."""
        self.assertIn('2027-08-31', am.prompt(Review([], [TEXT], '…'), {}))

    def test_dead_source_with_its_agent(self):
        """une source morte est donnée avec l'agent qui la cite, à remplacer par la même page ailleurs."""
        text = am.prompt(NOTHING, BROKEN)
        self.assertIn('https://mort.fr/guide', text)
        self.assertIn('humaniseur', text)
        self.assertIn('python3 tools/agent_definitions.py', text)

    def test_prompt_ends_with_checks(self):
        """la consigne finit par les tests et le vérificateur, sans commit."""
        text = am.prompt(NOTHING, BROKEN)
        self.assertIn('python3 tools/check_format.py .', text)
        self.assertIn('Ne fais ni commit ni push', text)

    def test_issue_joins_both_reports(self):
        """le ticket du lundi réunit le relevé des textes officiels et les sources mortes des agents."""
        issue = am.issue(Review([TEXT], [], '# Sources officielles\n\n- Programme du cycle 4'), BROKEN)
        self.assertIn('Programme du cycle 4', issue)
        self.assertIn('https://mort.fr/guide', issue)
        self.assertIn('tools/agents.json · humaniseur', issue)

    def test_issue_without_dead_source(self):
        """sans source morte, le ticket le dit."""
        self.assertIn('Aucune source d\'agent morte', am.issue(NOTHING, {}))


if __name__ == '__main__':
    unittest.main()
