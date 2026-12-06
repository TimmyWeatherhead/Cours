"""Tests of the commit message checker (tools/check_commits.py).

Each test's docstring says in French what it checks.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent / 'tools'
sys.path.insert(0, str(TOOLS))

import check_commits as cc  # noqa: E402


class TestMessage(unittest.TestCase):
    def test_conventional_header_accepted(self):
        """Un en-tête conventionnel est accepté."""
        self.assertEqual(cc.problems('feat(maths): add the Taylor course\n\nBody.'), [])

    def test_git_headers_accepted(self):
        """Les en-têtes écrits par Git (fusion, annulation) sont acceptés."""
        self.assertEqual(cc.problems("Merge branch 'main' into topic"), [])
        self.assertEqual(cc.problems('Revert "feat: add"'), [])

    def test_header_without_type(self):
        """Un en-tête sans type est refusé."""
        self.assertEqual(cc.problems('Ajoute le cours'), ['header'])

    def test_co_author(self):
        """Une ligne de coauteur est refusée : Marklhor est le seul auteur."""
        self.assertEqual(cc.problems('fix: a\n\nCo-Authored-By: X <x@example.com>'), ['co-author'])

    def test_session_link(self):
        """Une ligne de lien de session est refusée."""
        self.assertEqual(cc.problems('fix: a\n\nClaude-Session: https://claude.ai/x'), ['co-author'])


class TestRange(unittest.TestCase):
    def setUp(self) -> None:
        self._folder = tempfile.TemporaryDirectory()
        self.addCleanup(self._folder.cleanup)
        self.repo = Path(self._folder.name)
        self.git('init', '-q', '-b', 'main')
        self.git('config', 'user.name', 'Owner')
        self.git('config', 'user.email', 'owner@example.com')
        self.commit('chore: start')

    def git(self, *args: str) -> None:
        subprocess.run(['git', *args], cwd=self.repo, check=True, capture_output=True)

    def commit(self, message: str) -> None:
        (self.repo / 'file.txt').write_text(message, encoding='utf-8')
        self.git('add', 'file.txt')
        self.git('commit', '-q', '-m', message)

    def check(self, base: str) -> int:
        return subprocess.run([sys.executable, str(TOOLS / 'check_commits.py'), base], cwd=self.repo, capture_output=True).returncode

    def test_valid_commits_pass(self):
        """Des commits conformes après la base passent."""
        self.commit('feat: add a course')
        self.assertEqual(self.check('HEAD~1'), 0)

    def test_one_bad_commit_fails(self):
        """Un seul commit avec un coauteur fait échouer."""
        self.commit('feat: add a course\n\nCo-Authored-By: X <x@example.com>')
        self.commit('fix: a')
        self.assertEqual(self.check('HEAD~2'), 1)

    def test_commits_in_base_ignored(self):
        """Les commits déjà dans la base ne sont pas relus."""
        self.commit('Ancien message')
        self.commit('fix: a')
        self.assertEqual(self.check('HEAD~1'), 0)


if __name__ == '__main__':
    unittest.main()
