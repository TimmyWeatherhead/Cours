"""Tests of the rules a reworked course follows (tools/course_revision/, tools/review_courses.py).

Asked by Timmy (2026-12-18): the rules of the course prompts that had no
check get one, with its tests. They block nobody as long as
course_revision.folders is empty: tools/review_courses.py reports them on the
threads being reworked, then a thread that passes is enrolled. The domain is
tested on lines, then check_format.py and the report on a fake repository.
Each test's docstring says in French what it checks: the test inventory
(tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(ROOT / 'tests'))

import check_format as cf  # noqa: E402
import review_courses  # noqa: E402
import test_check_format as fake  # noqa: E402
from course_revision import CoursePage, load_rules, review  # noqa: E402

FORMAT_RULES = json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))
RULES = load_rules(FORMAT_RULES['course_revision'], FORMAT_RULES['maths'])
GRADES = ('3ème', 'Seconde', 'Première', 'Terminale', 'BAC+1', 'BAC+2', 'BAC+3')
LAST_SEVEN = FORMAT_RULES['maths']['sections'][2:]


def page(text: str, name: str = 'mathematiques/fil-1/a.md', **fields) -> CoursePage:
    values = {'title': 'Un cours', 'grade': 'Première', 'tags': ('premiere',), 'diagrams': 1, 'height': 70}
    return CoursePage(name=name, lines=tuple(enumerate(text.split('\n'), start=1)), **{**values, **fields})


def found(course: CoursePage) -> list[str]:
    return [finding.code for finding in review(course, GRADES, RULES)]


def proof(*lines: str, section: str = 'Exercices corrigés') -> str:
    return '\n'.join([f'# {section}', '', '::: demonstration', '', *lines, '', ':::'])


class TestFirstTag(unittest.TestCase):
    """La première étiquette dit la classe ou la filière, et le secteur en management."""

    def check(self, name: str, grade: str, tag: str) -> list[str]:
        course = page('', name, grade=grade, tags=(tag, 'notion'))
        return [code for code in found(course) if code == 'reprise-etiquette']

    def test_sector_in_management(self):
        """Reprise, étiquette : en management, « industrie » passe et « but-gmp » est signalé."""
        self.assertEqual(self.check('management-de-projet/fil-1/a.md', 'BAC+1', 'industrie'), [])
        self.assertEqual(self.check('management-de-projet/fil-1/a.md', 'BAC+1', 'but-gmp'), ['reprise-etiquette'])

    def test_grade_in_computing(self):
        """Reprise, étiquette : en informatique, « terminale » vaut pour la Terminale, « but-informatique » ou « but-gmp » après le bac ; une notion en tête est signalée."""
        self.assertEqual(self.check('informatique/python/a.md', 'Terminale', 'terminale'), [])
        self.assertEqual(self.check('informatique/python/a.md', 'BAC+1', 'but-gmp'), [])
        self.assertEqual(self.check('informatique/python/a.md', 'BAC+1', 'terminale'), ['reprise-etiquette'])
        self.assertEqual(self.check('informatique/python/a.md', 'Terminale', 'python'), ['reprise-etiquette'])

    def test_other_subjects_have_their_own_check(self):
        """Reprise, étiquette : en maths, physique et RDM, la règle reste celle de « maths-classe »."""
        self.assertEqual(self.check('mathematiques/fil-1/a.md', 'Première', 'notion'), [])


class TestSections(unittest.TestCase):
    """Les 9 sections, avec les titres propres à la conception, à l'informatique et au management."""

    def check(self, name: str, *titles: str) -> list[str]:
        return [code for code in found(page('\n\n'.join(f'# {t}' for t in titles), name)) if code == 'reprise-sections']

    def test_titles_of_each_subject(self):
        """Reprise, sections : « Les règles et les outils » passe en conception, « Les règles et les indicateurs » en management, « Le langage SQL » en informatique."""
        for name, first, second in (
            ('conception-industrielle/fil-1/a.md', 'Ce que la méthode représente', 'Les règles et les outils'),
            ('management-de-projet/fil-1/a.md', 'Ce que la méthode représente', 'Les règles et les indicateurs'),
            ('informatique/sql/a.md', 'Ce que la notion représente', 'Le langage SQL'),
        ):
            self.assertEqual(self.check(name, first, second, *LAST_SEVEN), [], name)

    def test_missing_moved_or_unknown_section(self):
        """Reprise, sections : une section absente, déplacée ou inconnue est signalée."""
        first = ('Ce que la méthode représente', 'Les règles et les outils')
        for titles in ((first[0], *LAST_SEVEN), (*reversed(first), *LAST_SEVEN), (*first, 'Divers', *LAST_SEVEN)):
            self.assertEqual(self.check('conception-industrielle/fil-1/a.md', *titles), ['reprise-sections'])

    def test_track_page_is_no_course(self):
        """Reprise, sections : une page de parcours n'est pas un cours, elle n'est pas contrôlée."""
        self.assertEqual(found(page('# Divers', 'management-de-projet/parcours/a.md', tags=())), [])

    def test_optional_section_is_accepted(self):
        """Reprise, sections : une section facultative du modèle est acceptée."""
        optional = next(o['title'] for o in FORMAT_RULES['maths']['optional_sections']['sections'] if 'title' in o)
        self.assertEqual(self.check('conception-industrielle/fil-1/a.md', 'Ce que la méthode représente', 'Les règles et les outils', *LAST_SEVEN, optional), [])


class TestSymbolsFirst(unittest.TestCase):
    """Une démonstration se fait en symboles, les chiffres arrivent à la fin."""

    def check(self, text: str) -> list[str]:
        return [code for code in found(page(text)) if code == 'reprise-demo-chiffres']

    def test_symbols_then_numbers(self):
        """Reprise, démonstration : une formule littérale puis l'application numérique passe, les données chiffrées aussi."""
        self.assertEqual(self.check(proof('**Données.** $m = 12{,}5$ kg.', '$$P = m \\, g$$', 'On remplace :', '$$P = 12{,}5 \\times 9{,}81 = 122{,}6 \\text{ N}$$')), [])

    def test_numbers_before_symbols(self):
        """Reprise, démonstration : des chiffres sans formule littérale avant, ou une formule littérale après les chiffres, sont signalés une seule fois."""
        self.assertEqual(self.check(proof('$$P = 12{,}5 \\times 9{,}81$$')), ['reprise-demo-chiffres'])
        self.assertEqual(self.check(proof('$$P = m g$$', '$$P = 12{,}5 \\times 9{,}81$$', '$$F = P \\sin \\alpha$$')), ['reprise-demo-chiffres'])

    def test_proof_of_a_formula_has_no_number(self):
        """Reprise, démonstration : sous une formule du cours, toute valeur chiffrée est signalée ; un coefficient comme 12 ou 60 000 ne l'est pas."""
        self.assertEqual(self.check(proof('$$I = \\frac{b h^3}{12}$$', '$$P = \\frac{M N}{60\\,000}$$', section='Les formules')), [])
        self.assertEqual(self.check(proof('$$P = m g$$', '$$P = 12{,}5 \\times 9{,}81$$', section='Les formules')), ['reprise-demo-chiffres'])

    def test_given_function_is_no_application(self):
        """Reprise, démonstration : une fonction donnée par ses coefficients (« v(t) = 150t − 75t² ») n'est pas une application numérique."""
        self.assertEqual(self.check(proof('$$v(t) = 150t - 75t^2$$', 'On dérive :', '$$a(t) = 150 - 150t$$')), [])

    def test_formula_and_values_on_one_line(self):
        """Reprise, démonstration : « U = R I = 47 × 0,5 » écrit la formule avant les valeurs et passe ; une seconde formule littérale derrière est signalée."""
        one, two = '$$U = R \\times I = 47 \\times 0{,}5$$', '$$P = U \\times I = 23{,}5 \\times 0{,}5$$'
        self.assertEqual(self.check(proof(one)), [])
        self.assertEqual(self.check(proof('$$m_p = 2\\,m_c + m_g = 2 \\times 12 + 19 = 43$$')), [])
        self.assertEqual(self.check(proof(one, two)), ['reprise-demo-chiffres'])

    def test_indices_and_units_are_not_numbers(self):
        """Reprise, démonstration : un indice, un exposant ou une unité ne compte pas comme un chiffre."""
        self.assertEqual(self.check(proof('$$F_{12} = k x^{10}$$', section='Les formules')), [])


class TestToolLevel(unittest.TestCase):
    """Un outil annoncé dans une démonstration ne dépasse pas deux classes au-dessus du cours."""

    def check(self, grade: str) -> list[str]:
        return [code for code in found(page(proof(f'**Outil ({grade}).** la dérivée d\'un produit.'))) if code == 'reprise-demo-niveau']

    def test_two_years_above_at_most(self):
        """Reprise, démonstration : dans un cours de Première, un outil de BAC+1 passe, un outil de BAC+2 est signalé."""
        self.assertEqual(self.check('BAC+1'), [])
        self.assertEqual(self.check('BAC+2'), ['reprise-demo-niveau'])

    def test_unknown_year(self):
        """Reprise, démonstration : un outil dont la classe n'existe pas est signalé."""
        self.assertEqual(self.check('Maternelle'), ['reprise-demo-niveau'])


class TestArrows(unittest.TestCase):
    """Les flèches d'implication sont refusées dans toute la démonstration."""

    def test_arrow_inside_a_sentence(self):
        """Reprise, flèches : une flèche au milieu d'une phrase d'une démonstration est signalée ; ailleurs dans le cours, elle est acceptée."""
        self.assertIn('reprise-fleche', found(page(proof('$v = 0 \\iff t = 3$.'))))
        self.assertNotIn('reprise-fleche', found(page('# Les formules\n\n$v = 0 \\iff t = 3$.')))


class TestInternationalSystem(unittest.TestCase):
    """La partie « Le regard du Système international » est facultative ; si elle est là, sa forme est contrôlée."""

    BIPM = '[BIPM](https://www.bipm.org/fr/measurement-units/si-base-units)'

    def check(self, *lines: str) -> list[str]:
        return [code for code in found(page('\n'.join(lines))) if code == 'reprise-si']

    def test_absent_part_is_accepted(self):
        """Reprise, Système international : un cours sans cette partie passe."""
        self.assertEqual(self.check('# Les formules', '## Le poids', '# Pièges classiques'), [])

    def test_place_table_and_link(self):
        """Reprise, Système international : à la fin de « Les formules », avec un tableau et le lien du BIPM, la partie passe ; sans tableau, sans lien ou suivie d'une autre partie, elle est signalée."""
        title, table = '## Le regard du Système international', '| Grandeur | Unité |'
        self.assertEqual(self.check('# Les formules', '## Le poids', title, table, self.BIPM, '# Pièges classiques'), [])
        self.assertEqual(self.check('# Les formules', title, self.BIPM), ['reprise-si'])
        self.assertEqual(self.check('# Les formules', title, table), ['reprise-si'])
        self.assertEqual(self.check('# Les formules', title, table, self.BIPM, '## Le poids'), ['reprise-si'])
        self.assertEqual(self.check('# Pièges classiques', title, table, self.BIPM), ['reprise-si'])


class TestTips(unittest.TestCase):
    """Une fiche Tips suit son propre plan, et pas celui d'un cours."""

    SHEET = '\n'.join([
        'Une fiche de réflexes.', '',
        '# Pythagore', '', '- **Réflexe** : dessiner. → [cours](../fil-2/pythagore.md)', '- **Contrôle** : le plus grand côté.', '',
        '# Contrôles express avant de rendre', '', '| Ce que je viens de faire | Contrôle en 10 secondes |', '',
        '# Ressources et liens', '', '- [Annuaire](../parcours/ressources.md)',
    ])

    def check(self, text: str, **fields) -> list[str]:
        values = {'title': 'Tips 3ème : les réflexes', 'grade': '3ème', 'tags': ('3eme', 'tips', 'astuces'), **fields}
        return found(page(text, 'mathematiques/tips/3eme.md', **values))

    def test_model_sheet_passes(self):
        """Reprise, Tips : une fiche complète passe ; le sommaire du dossier n'est pas une fiche."""
        self.assertEqual(self.check(self.SHEET), [])
        self.assertEqual(found(page('Sommaire.', 'mathematiques/tips/index.md', tags=())), [])

    def test_each_part_is_checked(self):
        """Reprise, Tips : un réflexe sans lien, un contrôle absent, une section finale absente, un mauvais titre, une étiquette absente, deux schémas ou une fiche trop courte sont signalés."""
        for text in (
            self.SHEET.replace(' → [cours](../fil-2/pythagore.md)', ''),
            self.SHEET.replace('- **Contrôle** : le plus grand côté.', '- **Astuce** : 3-4-5.'),
            self.SHEET.replace('# Contrôles express avant de rendre', '# Autre'),
        ):
            self.assertIn('reprise-tips', self.check(text))
        for fields in ({'title': 'Réflexes'}, {'tags': ('3eme', 'astuces')}, {'diagrams': 2}, {'height': 20}):
            self.assertEqual(self.check(self.SHEET, **fields), ['reprise-tips'])


class TestRecap(unittest.TestCase):
    """L'antisèche donne un outil pour le prochain problème, pas le résultat d'un exercice."""

    def check(self, tool: str, section: str = 'Récapitulatif / antisèche') -> list[str]:
        table = f'# {section}\n\n| Ce que je veux faire | Outil / formule | Section |\n|---|---|---|\n| Compter | {tool} | Exercice 2 |'
        return [code for code in found(page(table)) if code == 'reprise-antiseche']

    def test_worked_out_calculation_is_reported(self):
        """Reprise, antisèche : « N = 3 × 3 + 2 = 11 », « 204 / 34 = 6 » ou une fraction de nombres avec son résultat sont signalés."""
        for tool in (r'$N = 3 \times 3 + 2 = 11$', r'$N = \lceil B / V \rceil$ : $204 / 34 = 6$', r'$x = \dfrac{12{,}5}{5} = 2{,}5$'):
            self.assertEqual(self.check(tool), ['reprise-antiseche'], tool)

    def test_reusable_tool_passes(self):
        """Reprise, antisèche : une méthode, une formule en symboles, une valeur à connaître ou une conversion passent ; un calcul ailleurs dans le cours aussi."""
        for tool in ('passages × messages par branche', r'$N = n_1 m_1 + n_2 m_2$', r'$i^2 = -1$', r'$g \approx 9{,}81$ m/s²', r'1 L/min $\approx 1{,}667 \times 10^{-5}$ m³/s', r'$f / f_0 > \sqrt{2}$'):
            self.assertEqual(self.check(tool), [], tool)
        self.assertEqual(self.check(r'$3 \times 3 + 2 = 11$', section='Exemple travaillé'), [])


class TestSourceList(unittest.TestCase):
    """La fin du cours reprend une fois chaque source citée sous une preuve, avant les vidéos et les autres liens."""

    PROOF = '**Source.** [Auteur, *Titre*, partie {}](https://www.math.univ-x.fr/{}.pdf)'
    VIDEOS = '## Vidéos et liens\n\n- [Vidéo — Auteur : sujet](https://youtu.be/a)'

    def check(self, end: str, *sources: str) -> list[str]:
        proofs = '\n'.join(self.PROOF.format(rank, source) for rank, source in enumerate(sources, start=1))
        return [code for code in found(page(f'# Les formules\n\n{proofs}\n\n{end}')) if code == 'reprise-sources']

    def listed(self, *sources: str) -> str:
        entries = '\n'.join(f'- [Auteur, *Titre*](https://www.math.univ-x.fr/{source}.pdf)' for source in sources)
        return f'# Ressources et liens\n\n## Sources du cours\n\n{entries}\n\n{self.VIDEOS}'

    def test_each_source_once(self):
        """Reprise, sources : chaque source citée sous une preuve figure une seule fois dans « Sources du cours », même citée deux fois."""
        self.assertEqual(self.check(self.listed('a', 'b'), 'a', 'b', 'a'), [])

    def test_missing_or_repeated_source(self):
        """Reprise, sources : une source oubliée dans la liste, ou écrite deux fois, est signalée."""
        self.assertEqual(self.check(self.listed('a'), 'a', 'b'), ['reprise-sources'])
        self.assertEqual(self.check(self.listed('a', 'a'), 'a'), ['reprise-sources'])

    def test_parts_of_the_last_section(self):
        """Reprise, sources : sans la liste, sans la partie « Vidéos et liens » après elle, ou dans l'ordre inverse, la section est signalée."""
        first, after = self.listed('a').split('\n\n' + self.VIDEOS)[0], self.VIDEOS
        title, part = first.split('\n\n', 1)
        for end in (f'{title}\n\n{after}', first, f'{title}\n\n{after}\n\n{part}', after):
            self.assertEqual(self.check(end, 'a'), ['reprise-sources'], end)

    def test_course_without_source(self):
        """Reprise, sources : un cours dont aucune preuve ne cite de source n'a pas besoin de la liste."""
        self.assertEqual(self.check('# Ressources et liens\n\n- [Vidéo — Auteur : sujet](https://youtu.be/a)'), [])


class TestEnrolment(fake.BaseTest):
    """Ces règles ne bloquent que les cours inscrits ; le rapport local les montre partout."""

    WRONG = fake.IT_COURSE.replace('tags: [patterns]', 'tags: [patterns]\nclasse: BAC+1')

    def setUp(self):
        super().setUp()
        fake.setUpModule()
        self.addCleanup(fake.tearDownModule)

    def enrol(self, *folders: str) -> None:
        patch = mock.patch.object(cf, 'COURSE_REVISION', replace(cf.COURSE_REVISION, folders=folders))
        patch.start()
        self.addCleanup(patch.stop)

    def test_checker_blocks_enrolled_courses_only(self):
        """Reprise, inscription : check_format.py ne dit rien d'un cours non inscrit et refuse le même cours une fois son dossier inscrit."""
        self.enrol()
        self.assertFalse([c for c in fake.codes(self.check(it=self.WRONG)) if c.startswith('reprise-')])
        self.enrol('informatique')
        self.assertReports(self.check(it=self.WRONG), 'reprise-etiquette')

    def test_local_report_reads_every_rule(self):
        """Reprise, rapport : review_courses.py montre les nouvelles règles et les anciennes (pièges, exercices, accueil du lecteur) sur un cours non inscrit, et sort en échec ; un dossier sans cours est refusé."""
        self.enrol()
        repo = fake.FakeRepo(fake.MODEL_CHAPTER, fake.MODEL_SVG, self.WRONG, fake.GLOSSARY, fake.CAREERS)
        self.addCleanup(repo.close)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = review_courses.main(['--root', str(repo.root), 'informatique'])
        self.assertEqual(status, 1)
        for code in ('reprise-etiquette', 'reprise-sections', 'maths-pieges', 'reprise-objectifs'):
            self.assertIn(f'[{code}]', output.getvalue())
        self.assertNotIn('mathematiques', output.getvalue())
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(review_courses.main(['--root', str(repo.root), 'absent']), 2)


if __name__ == '__main__':
    unittest.main()
