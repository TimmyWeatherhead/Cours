"""Tests of the welcome of a reader (tools/course_welcome/).

Asked by Timmy (2026-12-19): a course opens with its aims and the path to
follow, and ends with five questions whose answers say what to read again.
The rule blocks the courses enrolled in course_welcome.folders only. The
domain is tested on lines, then check_format.py on a fake course. Each test's
docstring says in French what it checks: the test inventory (tests/README.md)
is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import sys
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))

import check_format as cf  # noqa: E402
from course_welcome import load_rules, review  # noqa: E402

RULES = load_rules(json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))['course_welcome'])
COURSE = """> **Fil rouge 4** · **Point de départ du fil**

**À la fin de ce cours, vous saurez :**

- calculer une moyenne (exercice 1) ;
- comparer deux séries (exercices 2 et 3) ;
- repérer une erreur (exercice 4).

**Par où passer :**

- **Vous découvrez.** Lisez la première partie.
- **Vous apprenez.** Continuez avec les formules.
- **Vous révisez.** Répondez aux questions.

# Ce que la notion représente

Un texte.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

1. Une ?
2. Deux ?
3. Trois ?
4. Quatre ?
   - **Question a.** Quatre a ?
5. Cinq ?

**Solution**

1. **Un.** À revoir : la moyenne.
2. **Deux.** À revoir : la moyenne.
3. **Trois.** À revoir : la moyenne.
4. **Quatre.** Voici pourquoi.
   - **Réponse a.** Oui. À revoir : la médiane.
5. **Cinq.** À revoir : la moyenne.

## L'essentiel

- Une idée.
"""


def codes(text: str) -> list[str]:
    return [finding.code for finding in review(list(enumerate(text.splitlines(), start=1)), RULES)]


class TestDomain(unittest.TestCase):
    """Le domaine lit les lignes d'un cours, sans ouvrir de fichier."""

    def without(self, *parts: str) -> str:
        text = COURSE
        for part in parts:
            self.assertIn(part, text)
            text = text.replace(part, '', 1)
        return text

    def test_complete_course_passes(self):
        """Accueil : un cours avec 3 objectifs, les 3 parcours et 5 questions corrigées ne déclenche rien ; une sous-puce compte avec sa réponse."""
        self.assertEqual(codes(COURSE), [])

    def test_aims(self):
        """Accueil, objectifs : absents, trop peu nombreux ou sans exercice cité, ils sont signalés."""
        self.assertEqual(codes(self.without('**À la fin de ce cours, vous saurez :**')), ['reprise-objectifs'])
        self.assertEqual(codes(self.without('- comparer deux séries (exercices 2 et 3) ;\n')), ['reprise-objectifs'])
        self.assertEqual(codes(self.without(' (exercice 1)')), ['reprise-objectifs'])

    def test_too_many_aims(self):
        """Accueil, objectifs : 5 objectifs passent, 6 sont signalés."""
        aim = '- calculer une moyenne (exercice 1) ;\n'
        self.assertEqual(codes(COURSE.replace(aim, aim * 3)), [])
        self.assertEqual(codes(COURSE.replace(aim, aim * 4)), ['reprise-objectifs'])

    def test_aims_after_the_first_section_do_not_count(self):
        """Accueil, objectifs : écrits après la première section, ils sont signalés comme absents."""
        self.assertIn('reprise-objectifs', codes('# Ce que la notion représente\n\n' + COURSE))

    def test_path(self):
        """Accueil, parcours : absent, incomplet ou dans le désordre, il est signalé."""
        learn, revise = '- **Vous apprenez.** Continuez avec les formules.\n', '- **Vous révisez.** Répondez aux questions.\n'
        block = COURSE[COURSE.index('**Par où passer :**'):COURSE.index('# Ce que la notion')]
        self.assertEqual(codes(self.without(block)), ['reprise-parcours'])
        self.assertEqual(codes(self.without(learn)), ['reprise-parcours'])
        self.assertEqual(codes(COURSE.replace(learn + revise, revise + learn)), ['reprise-parcours'])

    def test_questions(self):
        """Accueil, questions : partie absente, sans solution, avec 4 questions ou 4 réponses, elle est signalée."""
        for part in ('## Cinq questions pour vérifier\n', '**Solution**\n', '5. Cinq ?\n', '5. **Cinq.** À revoir : la moyenne.\n'):
            self.assertEqual(codes(self.without(part)), ['reprise-questions'], part)

    def test_answer_says_what_to_read_again(self):
        """Accueil, questions : une réponse qui ne dit pas quoi relire est signalée."""
        self.assertEqual(codes(self.without(' À revoir : la médiane.')), ['reprise-questions'])


class TestCheckFormat(unittest.TestCase):
    """Le vérificateur n'applique la règle qu'aux cours inscrits."""

    def test_checker_blocks_enrolled_courses_only(self):
        """Accueil : check_format.py refuse un cours inscrit sans accueil et ne dit rien du même cours non inscrit."""
        course = mock.Mock(text=[(1, '# Ce que la notion représente')])
        course.name = 'maths/fil-1/a.md'
        for folders, expected in ((('maths/fil-1',), ['reprise-objectifs', 'reprise-parcours', 'reprise-questions']), ((), [])):
            report = cf.Report()
            with mock.patch.object(cf, 'COURSE_WELCOME', replace(RULES, folders=folders)):
                cf.check_course_welcome(course, report)
            self.assertEqual([p.code for p in report.problems], expected)


if __name__ == '__main__':
    unittest.main()
