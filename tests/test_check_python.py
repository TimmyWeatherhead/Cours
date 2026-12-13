"""Tests of the Python checker (tools/check_python.py) and of its agent.

Every ```python run block of a course runs in the visitor's browser
(Pyodide). The checker runs each block for real, twice, in an isolated
Python, and reports what would break or mislead on the site. Each test's
docstring says in French what it checks: the test inventory
(tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_format as cf  # noqa: E402
import check_python as cp  # noqa: E402
from test_check_format import IT_COURSE, FakeRepo  # noqa: E402

GOOD = 'import math\nrayon = 0.5\nprint(f"aire = {math.pi * rayon ** 2:.3f} m²")\n'


def codes(findings: list[cp.Finding]) -> list[str]:
    return sorted({f.code for f in findings})


class TestBlock(unittest.TestCase):
    """One block of Python, checked alone."""

    def test_good_block_reports_nothing(self):
        """Python : bloc correct (bibliothèque standard, sortie arrondie, déterministe) : rien à signaler."""
        self.assertEqual(cp.check_code(GOOD), [])

    def test_syntax_error(self):
        """Python : erreur de syntaxe (parenthèse non fermée)."""
        self.assertEqual(codes(cp.check_code('print((1 + 2)\n')), ['python-syntaxe'])

    def test_invalid_escape_breaks_latex(self):
        """Python : chaîne non brute avec « \\s » (séquence d'échappement invalide, qui casse le LaTeX) refusée."""
        self.assertEqual(codes(cp.check_code('print("\\sigma = 2")\n')), ['python-syntaxe'])

    def test_module_not_available(self):
        """Python : module hors de la liste permise (numpy n'est pas chargé dans le navigateur)."""
        self.assertIn('python-module', codes(cp.check_code('import numpy\nprint(1)\n')))
        self.assertIn('python-module', codes(cp.check_code('from os import path\nprint(1)\n')))

    def test_forbidden_call(self):
        """Python : appel interdit dans le navigateur (input, open, eval, exec…)."""
        self.assertIn('python-interdit', codes(cp.check_code('x = input()\nprint(x)\n')))
        self.assertIn('python-interdit', codes(cp.check_code('print(eval("1 + 1"))\n')))

    def test_browser_modules_refused(self):
        """Python : modules qui ouvrent le navigateur ou installent des paquets (js, pyodide, micropip) refusés."""
        for code in ('import js\nprint(1)\n', 'from pyodide.http import pyfetch\nprint(1)\n', 'import micropip\nprint(1)\n'):
            with self.subTest(code=code):
                self.assertIn('python-module', codes(cp.check_code(code)))

    def test_dynamic_code_refused(self):
        """Python : code construit à l'exécution (exec, compile, __import__, globals, vars) refusé."""
        for code in ('exec("print(1)")\n', '__import__("os")\nprint(1)\n', 'print(globals())\n',
                     'print(vars())\n', 'c = compile("1", "x", "eval")\nprint(1)\n'):
            with self.subTest(code=code):
                self.assertIn('python-interdit', codes(cp.check_code(code)))

    def test_escape_through_dunders_refused(self):
        """Python : détours vers l'intérieur de Python (__subclasses__, __globals__, __builtins__, print.__self__, cadres) refusés."""
        for code in (
            'print(().__class__.__base__.__subclasses__())\n',
            'def f():\n    pass\nprint(f.__globals__)\n',
            'print(__builtins__)\n',
            'b = print.__self__\nprint(b)\n',
            'try:\n    1 / 0\nexcept ZeroDivisionError as e:\n    print(e.__traceback__.tb_frame.f_globals)\n',
        ):
            with self.subTest(code=code):
                self.assertIn('python-interdit', codes(cp.check_code(code)))

    def test_getattr_detour_refused(self):
        """Python : getattr / setattr avec un nom calculé ou un nom spécial (« ev » + « al », « __globals__ ») refusés."""
        for code in ('f = getattr(__builtins__, "ev" + "al")\nprint(1)\n',
                     'name = "x"\nprint(getattr(int, name, 0))\n',
                     'print(getattr(print, "__self__"))\n',
                     'class A:\n    pass\nsetattr(A, "__init__", None)\nprint(1)\n'):
            with self.subTest(code=code):
                self.assertIn('python-interdit', codes(cp.check_code(code)))

    def test_ordinary_object_code_still_allowed(self):
        """Python : code objet ordinaire accepté (getattr avec un nom écrit, __name__, __mro__, __init__)."""
        code = ('class Machine:\n    def __init__(self):\n        self.speed = 2\n'
                'm = Machine()\nprint(getattr(m, "speed"), type(m).__name__, [c.__name__ for c in Machine.__mro__])\n')
        self.assertEqual(cp.check_code(code), [])

    def test_exception_at_run_time(self):
        """Python : bloc qui lève une exception à l'exécution (division par zéro)."""
        self.assertEqual(codes(cp.check_code('print(1 / 0)\n')), ['python-execution'])

    def test_warning_at_run_time(self):
        """Python : bloc qui déclenche un avertissement de Python (fonction dépréciée), traité comme une erreur."""
        code = 'import datetime\nprint(datetime.datetime.utcnow().year > 2000)\n'
        self.assertEqual(codes(cp.check_code(code)), ['python-execution'])

    def test_endless_loop(self):
        """Python : boucle sans fin, arrêtée par la durée maximale."""
        with mock.patch.dict(cp.RULES, timeout_seconds=1):
            self.assertEqual(codes(cp.check_code('while True:\n    pass\n')), ['python-duree'])

    def test_no_output(self):
        """Python : bloc qui n'affiche rien (pas de print)."""
        self.assertEqual(codes(cp.check_code('x = 2 * 3\n')), ['python-sortie'])

    def test_too_long_output(self):
        """Python : sortie trop longue pour être lue sous le cours."""
        code = f'for i in range({cp.RULES["max_output_lines"] + 1}):\n    print(i)\n'
        self.assertEqual(codes(cp.check_code(code)), ['python-sortie'])

    def test_random_without_seed(self):
        """Python : hasard sans graine (random.seed) : le résultat change d'une visite à l'autre."""
        code = 'import random\nprint(round(random.random(), 3))\n'
        self.assertIn('python-hasard', codes(cp.check_code(code)))

    def test_random_with_seed(self):
        """Python : hasard avec graine fixée : accepté."""
        code = 'import random\nrandom.seed(3)\nprint(round(random.random(), 3))\n'
        self.assertEqual(cp.check_code(code), [])

    def test_random_with_seeded_generator(self):
        """Python : hasard tiré d'un générateur à graine fixe (random.Random(1)) : accepté."""
        code = 'import random\nrng = random.Random(1)\nprint(round(rng.random(), 3))\n'
        self.assertEqual(cp.check_code(code), [])

    def test_random_generator_without_seed(self):
        """Python : générateur random.Random() créé sans graine : refusé."""
        code = 'import random\nrng = random.Random()\nprint(round(rng.random(), 3))\n'
        self.assertIn('python-hasard', codes(cp.check_code(code)))

    def test_output_that_depends_on_hashing(self):
        """Python : sortie qui change d'une exécution à l'autre (ordre d'un ensemble de chaînes)."""
        code = 'print(list({"alpha", "beta", "gamma", "delta", "epsilon", "zeta"}))\n'
        self.assertIn('python-hasard', codes(cp.check_code(code)))

    def test_unrounded_float_is_a_warning(self):
        """Python : nombre affiché avec trop de décimales (2842.6395939086296) : avertissement."""
        findings = cp.check_code('print(28426395939086296 / 10 ** 13)\n')
        self.assertEqual(codes(findings), ['python-arrondi'])
        self.assertEqual({f.severity for f in findings}, {cf.WARNING})

    def test_line_of_the_problem(self):
        """Python : le problème est signalé à la ligne du bloc où il se produit."""
        findings = cp.check_code('a = 1\nb = 0\nprint(a / b)\n')
        self.assertEqual(findings[0].line, 3)


class TestConcordance(unittest.TestCase):
    """The block finds again a value of the conclusion just above it."""

    def test_value_found(self):
        """Python : une valeur de la conclusion (0,966) est retrouvée dans la sortie (0.9659…, arrondie comme le texte)."""
        self.assertTrue(cp.agrees('**Conclusion.** $\\sin 75° \\approx 0{,}966$.', 'sin 75° = 0.96593\n'))

    def test_percentage_found(self):
        """Python : une valeur en pourcentage (99,73 %) est retrouvée dans une sortie en fraction (0.9973)."""
        self.assertTrue(cp.agrees('**Conclusion.** 99,73 % des pièces sont conformes.', 'conformes 0.9973\n'))

    def test_value_not_found(self):
        """Python : aucune valeur de la conclusion n'est retrouvée dans la sortie : avertissement."""
        self.assertFalse(cp.agrees('**Conclusion.** $L \\approx 193{,}8$ mm.', 'L = 150.2 mm\n'))

    def test_conclusion_without_value(self):
        """Python : conclusion sans valeur numérique : rien à comparer."""
        self.assertTrue(cp.agrees('**Conclusion.** On choisit la machine Y.', 'Y\n'))


class TestCourses(unittest.TestCase):
    """The checker of the courses runs every ```python run block."""

    def check(self, body: str):
        repo = FakeRepo(it=IT_COURSE + body)
        self.addCleanup(repo.close)
        return repo.check()

    def test_course_with_good_block(self):
        """Python : cours dont le bloc ```python run est correct : rien à signaler."""
        report = self.check(f'\n```python run\n{GOOD}```\n')
        self.assertEqual([p.code for p in report.problems if p.code.startswith('python')], [])

    def test_course_with_broken_block(self):
        """Python : cours dont le bloc ```python run plante : erreur à la ligne du bloc."""
        report = self.check('\n```python run\nprint(1 / 0)\n```\n')
        problems = [p for p in report.problems if p.code == 'python-execution']
        self.assertEqual(len(problems), 1)
        self.assertEqual(problems[0].file, 'informatique/patterns/design-patterns.md')
        self.assertEqual(problems[0].line, IT_COURSE.count('\n') + 3)

    def test_indented_block_in_a_list(self):
        """Python : bloc ```python run indenté dans une liste numérotée : exécuté sans l'indentation."""
        body = '\n1. Le calcul :\n\n   ```python run\n   x = 2\n   print(x * 3)\n   ```\n'
        report = self.check(body)
        self.assertEqual([p.code for p in report.problems if p.code.startswith('python')], [])

    def test_plain_python_block_is_not_run(self):
        """Python : un bloc ```python sans « run » est un exemple, il n'est pas exécuté."""
        report = self.check('\n```python\nprint(1 / 0)\n```\n')
        self.assertEqual([p.code for p in report.problems if p.code.startswith('python')], [])

    def test_conclusion_not_found_is_a_warning(self):
        """Python : bloc qui ne retrouve aucune valeur de la conclusion de la démonstration au-dessus : avertissement."""
        body = '\n::: demonstration\n\n**Conclusion.** $L = 193{,}8$ mm.\n\n:::\n\n```python run\nprint("L =", 150.2)\n```\n'
        report = self.check(body)
        warnings = [p for p in report.problems if p.code == 'python-concordance']
        self.assertEqual([p.severity for p in warnings], [cf.WARNING])


class TestPythonAgent(unittest.TestCase):
    """The Python checking agent in the registry (tools/agents.json)."""

    def test_registry_lists_the_python_agent(self):
        """Agents IA : le registre nomme l'agent vérificateur de Python, ses 3 passes, ses sources (documentation Python, Pyodide, PEP 8) et le contrôle automatique."""
        agent = cf.agent('verificateur-python')
        self.assertEqual(agent['passes'], 3)
        for site in ('docs.python.org', 'pyodide.org', 'peps.python.org/pep-0008'):
            self.assertTrue(any(site in source for source in agent['sources']), site)
        self.assertEqual(agent['tool'], 'tools/check_python.py')
        self.assertEqual(cf.check_registry(cf.REGISTRY), [])


if __name__ == '__main__':
    unittest.main()
