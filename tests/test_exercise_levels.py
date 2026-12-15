"""Tests of the difficulty levels of the exercises (tools/exercise_levels/).

Asked by Timmy (2026-12-14): a course has 7 exercises, of difficulty 1 to 5
for the school year of the course; 1 is easy for that year, 5 is very hard
and mixes one or two notions of other courses, with a reminder and a link to
the other course. Under its title, each exercise says « **Difficulté : N/5** ».
The domain is tested on small texts, then check_format.py on a course of its
fake repository. Each test's docstring says in French what it checks: the
test inventory (tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))

from exercise_levels import (  # noqa: E402
    BAD_COUNT,
    BAD_DIFFICULTY,
    BAD_PROGRESSION,
    MISSING_RECALL,
    load_rules,
    review,
)

RULES = load_rules(json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))['exercise_levels'])
LEVELS = (1, 2, 3, 3, 4, 4, 5)
RECALL = ('**Rappel.** Le théorème de Pythagore ([cours](../fil-2-geometrie-vecteurs/pythagore.md)) '
          'donne la longueur du troisième côté.')


def course(levels=LEVELS, recall: str = RECALL, extra: str = '') -> list[tuple[int, str]]:
    lines = ['# Exercices corrigés', '', 'Mettez en pratique.', '']
    for number, level in enumerate(levels, start=1):
        lines += [f'## Exercice {number} — Titre {number}', '']
        if level is not None:
            lines += [f'**Difficulté : {level}/5**', '']
        lines += ['Énoncé.', '']
        if level == 5:
            lines += [recall, '']
        lines += ['**Solution**', '', 'La solution.', '']
    lines += ['# Ce qu\'il faut retenir', '', extra]
    return list(enumerate(lines, start=1))


def codes(findings) -> list[str]:
    return [finding.code for finding in findings]


class TestReview(unittest.TestCase):
    """Contrôle des sept exercices et de leur difficulté."""

    def test_seven_exercises_from_1_to_5_pass(self):
        """Difficulté des exercices : sept exercices de 1 à 5, sans baisse, le 5 avec rappel et lien, ne déclenchent rien."""
        self.assertEqual(review(course(), RULES), ())

    def test_number_of_exercises(self):
        """Difficulté des exercices : un cours inscrit qui n'a pas sept exercices est signalé."""
        self.assertEqual(codes(review(course((1, 2, 3, 4, 5)), RULES)), [BAD_COUNT])

    def test_missing_or_out_of_range_difficulty(self):
        """Difficulté des exercices : un exercice sans ligne « **Difficulté : N/5** » sous son titre, ou avec un niveau hors de 1 à 5, est signalé."""
        self.assertIn(BAD_DIFFICULTY, codes(review(course((1, 2, None, 3, 4, 4, 5)), RULES)))
        self.assertIn(BAD_DIFFICULTY, codes(review(course((1, 2, 3, 3, 4, 6, 5)), RULES)))

    def test_difficulty_never_goes_down(self):
        """Difficulté des exercices : les exercices vont du plus facile au plus difficile ; une baisse est signalée."""
        self.assertEqual(codes(review(course((1, 3, 2, 3, 4, 4, 5)), RULES)), [BAD_PROGRESSION])

    def test_every_level_is_used(self):
        """Difficulté des exercices : chaque niveau de 1 à 5 est donné au moins une fois."""
        self.assertEqual(codes(review(course((1, 2, 2, 4, 4, 5, 5)), RULES)), [BAD_PROGRESSION])

    def test_hardest_exercise_needs_a_recall_and_a_link(self):
        """Difficulté des exercices : un exercice de difficulté 5 sans paragraphe « **Rappel.** » ou sans lien vers un autre cours est signalé."""
        self.assertEqual(codes(review(course(recall='Énoncé seul.'), RULES)), [MISSING_RECALL])
        no_link = '**Rappel.** Le théorème de Pythagore donne la longueur du troisième côté.'
        self.assertEqual(codes(review(course(recall=no_link), RULES)), [MISSING_RECALL])
        web_link = '**Rappel.** Voir [Wikipédia](https://fr.wikipedia.org/wiki/Pythagore.md).'
        self.assertEqual(codes(review(course(recall=web_link), RULES)), [MISSING_RECALL])

    def test_course_without_exercises_section_is_left_alone(self):
        """Difficulté des exercices : un fichier sans section « Exercices corrigés » (une fiche, un parcours) ne déclenche rien."""
        self.assertEqual(review([(1, '# Une fiche'), (2, 'Du texte.')], RULES), ())

    def test_domain_reads_no_file(self):
        """Difficulté des exercices : le domaine ne lit aucun fichier (DDD, règle de Timmy)."""
        domain = (TOOLS / 'exercise_levels' / 'domain.py').read_text(encoding='utf-8')
        for forbidden in ('open(', 'read_text', 'Path(', 'import os'):
            self.assertNotIn(forbidden, domain)


class TestCheckFormat(unittest.TestCase):
    """Le vérificateur appelle le contrôle dans les cours inscrits seulement."""

    def test_checker_reports_only_enrolled_courses(self):
        """Difficulté des exercices : check_format.py signale un cours inscrit dans exercise_levels.folders, et laisse les autres."""
        import check_format as cf
        from unittest import mock
        text = course((1, 2, 3, 4, 5))
        cf_course = mock.Mock(text=text, name='mathematiques/fil-1/cours.md')
        cf_course.name = 'mathematiques/fil-1/cours.md'
        report = cf.Report()
        with mock.patch.object(cf, 'EXERCISE_LEVEL_FOLDERS', ['mathematiques/fil-1']):
            cf.check_exercise_levels(cf_course, report)
        self.assertEqual([p.code for p in report.problems], [BAD_COUNT])
        report = cf.Report()
        with mock.patch.object(cf, 'EXERCISE_LEVEL_FOLDERS', []):
            cf.check_exercise_levels(cf_course, report)
        self.assertEqual(report.problems, [])


if __name__ == '__main__':
    unittest.main()
