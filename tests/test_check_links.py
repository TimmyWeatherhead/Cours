"""Tests of the external link checker (tools/check_links.py).

No network access: the answers of the sites, of YouTube and of archive.org
are mocked (unittest.mock) and the courses are written in a temporary fake
repository. Each test's docstring says in French what it checks.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))

import check_links as cl  # noqa: E402

COURSE = """---
titre: Un cours
---

Voir [la norme](https://exemple.fr/norme), [la vidéo](https://www.youtube.com/watch?v=abc123),
[une recherche](https://www.youtube.com/results?search_query=derivee) et [le site mort](https://mort.fr/page).
"""

# Mocked answers: HTTP status by address.
RESPONSES = {
    'https://exemple.fr/norme': 200,
    'https://mort.fr/page': 404,
}
ARCHIVE = 'https://web.archive.org/web/20250101000000/https://mort.fr/page'


def fake_status(url: str) -> int:
    if url.startswith('https://www.youtube.com/oembed'):
        return 404 if 'abc123' in url and FakeNetwork.video_morte else 200
    return RESPONSES.get(url, 200)


class FakeNetwork:
    dead_video = False


class BaseTest(unittest.TestCase):
    def setUp(self) -> None:
        self._folder = tempfile.TemporaryDirectory()
        self.addCleanup(self._folder.cleanup)
        self.root = Path(self._folder.name)
        (self.root / 'maths').mkdir()
        self.course = self.root / 'maths' / 'cours.md'
        self.course.write_text(COURSE, encoding='utf-8')
        self._cwd = os.getcwd()
        os.chdir(self.root)  # the reports are written in the current folder
        self.addCleanup(os.chdir, self._cwd)
        FakeNetwork.video_morte = False

    def run_checker(self, *options: str, archive: str | None = ARCHIVE) -> tuple[int, dict]:
        with mock.patch.object(cl, 'status', side_effect=fake_status), \
             mock.patch.object(cl, 'archived', return_value=archive) as fake_archive, \
             mock.patch.object(sys, 'argv', ['check_links.py', str(self.root), *options]), \
             contextlib.redirect_stdout(io.StringIO()):
            code = cl.main()
        self.fake_archive = fake_archive
        return code, json.loads((self.root / 'verif-liens.json').read_text(encoding='utf-8'))


class TestVerdicts(BaseTest):
    def test_classifies_links(self):
        """Classe les liens (bons, morts, recherches)."""
        _, report = self.run_checker()
        self.assertEqual(report['broken'], ['https://mort.fr/page'])
        self.assertIn('https://exemple.fr/norme', report['ok'])
        self.assertIn('https://www.youtube.com/watch?v=abc123', report['ok'])
        self.assertEqual(report['search'], ['https://www.youtube.com/results?search_query=derivee'])

    def test_deleted_video_is_dead(self):
        """Vidéo supprimée est morte."""
        FakeNetwork.video_morte = True
        _, report = self.run_checker()
        self.assertIn('https://www.youtube.com/watch?v=abc123', report['broken'])

    def test_site_refusing_robots_needs_manual_check(self):
        """Site qui refuse les robots est à vérifier."""
        RESPONSES['https://exemple.fr/norme'] = 403
        self.addCleanup(RESPONSES.__setitem__, 'https://exemple.fr/norme', 200)
        _, report = self.run_checker()
        self.assertEqual(report['robots'], ['https://exemple.fr/norme'])


class TestHandling(BaseTest):
    def test_nothing_blocked_by_default(self):
        """Rien n'est bloqué par défaut."""
        code, _ = self.run_checker()
        self.assertEqual(code, 0)

    def test_strict_fails_on_dead_link(self):
        """Avec --strict, un lien mort fait échouer."""
        code, _ = self.run_checker('--strict')
        self.assertEqual(code, 1)

    def test_without_repair_course_unchanged(self):
        """Sans réparer le cours ne change pas."""
        self.run_checker()
        self.assertEqual(self.course.read_text(encoding='utf-8'), COURSE)
        self.fake_archive.assert_not_called()

    def test_repair_replaces_with_archived_copy(self):
        """Réparer remplace par la copie archivée."""
        _, report = self.run_checker('--repair')
        text = self.course.read_text(encoding='utf-8')
        self.assertIn(f'[le site mort]({ARCHIVE})', text)
        self.assertNotIn('](https://mort.fr/page)', text)
        self.assertEqual(report['archive'], [{'before': 'https://mort.fr/page', 'after': ARCHIVE}])
        self.assertEqual(report['broken'], [])

    def test_repair_without_archive_keeps_dead_link(self):
        """Réparer sans copie archivée laisse le lien mort."""
        _, report = self.run_checker('--repair', archive=None)
        self.assertIn('](https://mort.fr/page)', self.course.read_text(encoding='utf-8'))
        self.assertEqual(report['broken'], ['https://mort.fr/page'])

    def test_video_never_replaced_by_archive(self):
        """Une vidéo n'est jamais remplacée par une archive."""
        FakeNetwork.video_morte = True
        _, report = self.run_checker('--repair')
        self.assertIn('https://www.youtube.com/watch?v=abc123', report['broken'])
        self.assertIn('](https://www.youtube.com/watch?v=abc123)', self.course.read_text(encoding='utf-8'))

    def test_report_for_issue(self):
        """Rapport pour le ticket."""
        self.run_checker('--repair')
        issue = (self.root / 'verif-liens.md').read_text(encoding='utf-8')
        self.assertIn('Remplacés par leur copie sur archive.org (1)', issue)
        self.assertIn('Liens cassés (0)', issue)


class TestArchive(unittest.TestCase):
    def response(self, data: dict):
        fake = mock.MagicMock()
        fake.__enter__.return_value = io.BytesIO(json.dumps(data).encode())
        return fake

    def test_reads_closest_copy(self):
        """Lit la copie la plus proche."""
        data = {'archived_snapshots': {'closest': {'available': True, 'status': '200', 'url': 'http://web.archive.org/web/1/https://mort.fr/page'}}}
        with mock.patch.object(cl.urllib.request, 'urlopen', return_value=self.response(data)):
            self.assertEqual(cl.archived('https://mort.fr/page'), 'https://web.archive.org/web/1/https://mort.fr/page')

    def test_no_copy(self):
        """Aucune copie."""
        with mock.patch.object(cl.urllib.request, 'urlopen', return_value=self.response({'archived_snapshots': {}})):
            self.assertIsNone(cl.archived('https://mort.fr/page'))

    def test_archive_unreachable(self):
        """Archive injoignable."""
        with mock.patch.object(cl.urllib.request, 'urlopen', side_effect=OSError('réseau')):
            self.assertIsNone(cl.archived('https://mort.fr/page'))


AGENTS = {'agents': [{'id': 'prof', 'sources': ['https://mort.fr/programme', 'guide-redaction/README.md']},
                     {'id': 'humaniseur', 'sources': ['https://exemple.fr/norme']}]}
OFFICIAL = {'texts': [{'id': 'cycle4', 'url': 'https://mort.fr/bo'}]}


class TestAgentSources(BaseTest):
    """Sources of the agents (tools/agents.json) and official texts (tools/official-sources.json), asked by Timmy on 2026-12-06."""

    def setUp(self) -> None:
        super().setUp()
        RESPONSES.update({'https://mort.fr/programme': 404, 'https://mort.fr/bo': 410})
        self.addCleanup(RESPONSES.pop, 'https://mort.fr/programme')
        self.addCleanup(RESPONSES.pop, 'https://mort.fr/bo')
        (self.root / 'tools').mkdir()
        self.agents = self.root / 'tools' / 'agents.json'
        self.agents.write_text(json.dumps(AGENTS), encoding='utf-8')
        (self.root / 'tools' / 'official-sources.json').write_text(json.dumps(OFFICIAL), encoding='utf-8')

    def test_dead_sources_listed_apart(self):
        """Les sources mortes des agents et des textes officiels sont listées à part, avec leur agent ou leur texte."""
        _, report = self.run_checker()
        self.assertEqual(report['agent_sources_broken'], ['https://mort.fr/bo', 'https://mort.fr/programme'])
        issue = (self.root / 'verif-liens.md').read_text(encoding='utf-8')
        self.assertIn('tools/agents.json · prof', issue)
        self.assertIn('tools/official-sources.json · cycle4', issue)

    def test_sources_never_replaced_by_archive(self):
        """Une source d'agent morte n'est jamais remplacée par une archive : l'agent des sources la traite."""
        _, report = self.run_checker('--repair')
        self.assertEqual(json.loads(self.agents.read_text(encoding='utf-8')), AGENTS)
        self.assertIn('https://mort.fr/programme', report['agent_sources_broken'])

    def test_sources_only(self):
        """Avec --sources-only, seuls les registres des agents sont vérifiés, pas les cours."""
        _, report = self.run_checker('--sources-only')
        self.assertNotIn('https://mort.fr/page', report['broken'])
        self.assertEqual(len(report['agent_sources_broken']), 2)

    def test_no_registry(self):
        """Sans registres, la liste des sources mortes est vide."""
        self.agents.unlink()
        (self.root / 'tools' / 'official-sources.json').unlink()
        _, report = self.run_checker()
        self.assertEqual(report['agent_sources_broken'], [])


if __name__ == '__main__':
    unittest.main()
