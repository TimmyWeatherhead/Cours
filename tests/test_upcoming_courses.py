"""Tests of the list of upcoming courses (tools/upcoming_courses/).

A file of the repository announces a course that is not written yet with a
« - à venir : Nom » line (metiers.md today, any course tomorrow). The tool
gathers these lines, merges the same course cited several times, adds the
subject and the grade from tools/upcoming-courses.json, and writes the list
guide-redaction/cours-a-venir.md. The domain is tested with small texts, the
command on a temporary repository, and the real repository at the end. Each
test's docstring says in French what it checks: the test inventory
(tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
sys.path.insert(0, str(TOOLS))

from upcoming_courses import (  # noqa: E402
    Classification,
    gather,
    link_written,
    load_classifications,
    load_rules,
    read_mentions,
    render,
    review_written,
)

FORMAT_RULES = json.loads((TOOLS / 'format-rules.json').read_text(encoding='utf-8'))
RULES = load_rules(FORMAT_RULES['upcoming_courses'])

CAREERS = """# Profils métier

- `à venir` : le nom d'un cours qui n'est pas encore écrit.

## Fonction : Achats industriels

- famille : Industrie
- cours : [Contrats et achats](management-de-projet/fil-1-predictif/contrats-achats.md)
- à venir : Négociation et coût complet d'achat

## Fonction : Maintenance

- à venir : Électricité, lois de base
"""

COURSE = """---
titre: Kanban
---

# Ressources et liens

- à venir : negociation  et cout complet d'achat
"""

NEGOTIATION = Classification("Négociation et coût complet d'achat", 'Management de projet', 'BAC+2', ())
ELECTRICITY = Classification('Électricité, lois de base', 'Physique', 'Seconde', ('physique/ohm.md',))
FILES = {'metiers.md', 'management-de-projet/kanban.md', 'physique/ohm.md'}


def all_mentions():
    return read_mentions(CAREERS, 'metiers.md', RULES) + read_mentions(COURSE, 'management-de-projet/kanban.md', RULES)


def codes(findings) -> list[str]:
    return [finding.code for finding in findings]


class TestReadMentions(unittest.TestCase):
    """Lecture des lignes « - à venir : Nom »."""

    def test_reads_each_line_with_its_title(self):
        """Cours à venir : chaque ligne « - à venir : Nom » est lue avec sa ligne et le titre « ## » qui la précède."""
        mentions = read_mentions(CAREERS, 'metiers.md', RULES)
        self.assertEqual([(m.name, m.line, m.cited_by) for m in mentions], [
            ("Négociation et coût complet d'achat", 9, 'Fonction : Achats industriels'),
            ('Électricité, lois de base', 13, 'Fonction : Maintenance'),
        ])

    def test_explanation_in_backquotes_is_not_a_mention(self):
        """Cours à venir : l'explication du format (« `à venir` » entre accents graves) n'est pas un cours."""
        self.assertEqual(read_mentions('- `à venir` : le nom d\'un cours\n', 'metiers.md', RULES), ())

    def test_course_without_section_is_cited_by_its_file(self):
        """Cours à venir : une ligne avant tout titre « ## » est citée par le fichier seul."""
        mentions = read_mentions('- à venir : Hydraulique\n', 'physique/index.md', RULES)
        self.assertEqual(mentions[0].cited_by, '')

    def test_key_without_accent_or_capital(self):
        """Cours à venir : « - A venir : Nom » (sans accent, avec capitale) est lu aussi."""
        self.assertEqual(read_mentions('* A venir : Hydraulique\n', 'x.md', RULES)[0].name, 'Hydraulique')


class TestGather(unittest.TestCase):
    """Regroupement des cours cités plusieurs fois et classement par matière."""

    def test_same_course_cited_twice_is_listed_once(self):
        """Cours à venir : le même cours cité deux fois (accents, capitales, espaces près) n'apparaît qu'une fois, avec ses deux citations."""
        courses, _ = gather(all_mentions(), (NEGOTIATION, ELECTRICITY), FILES)
        negotiation = [course for course in courses if course.name == NEGOTIATION.name]
        self.assertEqual(len(negotiation), 1)
        self.assertEqual([m.file for m in negotiation[0].mentions], ['management-de-projet/kanban.md', 'metiers.md'])

    def test_subject_and_grade_come_from_the_classification(self):
        """Cours à venir : la matière et la classe viennent du fichier de classement."""
        courses, findings = gather(all_mentions(), (NEGOTIATION, ELECTRICITY), FILES)
        self.assertEqual([(c.name, c.subject, c.grade) for c in courses], [
            ("Négociation et coût complet d'achat", 'Management de projet', 'BAC+2'),
            ('Électricité, lois de base', 'Physique', 'Seconde'),
        ])
        self.assertEqual(findings, ())

    def test_unclassified_course_is_reported(self):
        """Cours à venir : un cours sans matière ni classe dans le fichier de classement est signalé, et listé « à classer »."""
        courses, findings = gather(all_mentions(), (NEGOTIATION,), FILES)
        self.assertEqual(codes(findings), ['a-venir-non-classe'])
        self.assertEqual([c.subject for c in courses if c.name == ELECTRICITY.name], [''])
        self.assertIn(f"## {RULES.labels['unclassified']}", render(courses, RULES))

    def test_classification_never_cited_is_reported(self):
        """Cours à venir : un classement qu'aucun fichier ne cite plus (cours écrit et relié) est signalé."""
        extra = Classification('Hydraulique', 'Physique', 'BAC+2', ())
        _, findings = gather(all_mentions(), (NEGOTIATION, ELECTRICITY, extra), FILES)
        self.assertEqual(codes(findings), ['a-venir-classement-inutile'])

    def test_written_course_must_exist(self):
        """Cours à venir : un « déjà écrit » qui mène à un fichier absent est signalé."""
        _, findings = gather(all_mentions(), (NEGOTIATION, ELECTRICITY), {'metiers.md'})
        self.assertEqual(codes(findings), ['a-venir-ecrit-introuvable'])


class TestRender(unittest.TestCase):
    """Écriture de la liste cours-a-venir.md."""

    def test_list_by_subject_then_already_written(self):
        """Cours à venir : la liste range les cours par matière, avec classe et citations, puis ceux qui semblent déjà écrits."""
        courses, _ = gather(all_mentions(), (NEGOTIATION, ELECTRICITY), FILES)
        text = render(courses, RULES)
        self.assertIn('## Management de projet', text)
        self.assertIn("| Négociation et coût complet d'achat | BAC+2 | `management-de-projet/kanban.md` ligne 7 ; `metiers.md` ligne 9 (Fonction : Achats industriels) |", text)
        self.assertIn('physique/ohm.md', text)
        self.assertLess(text.index('## Management de projet'), text.index(RULES.labels['written_title']))
        self.assertIn('**2 cours à venir**', text)

    def test_render_is_stable(self):
        """Cours à venir : la liste ne contient ni date ni ordre au hasard : deux écritures donnent le même texte."""
        courses, _ = gather(all_mentions(), (ELECTRICITY, NEGOTIATION), FILES)
        again, _ = gather(tuple(reversed(all_mentions())), (NEGOTIATION, ELECTRICITY), FILES)
        self.assertEqual(render(courses, RULES), render(again, RULES))

    def test_domain_reads_no_file(self):
        """Cours à venir : le domaine ne lit aucun fichier (DDD, règle de Timmy)."""
        domain = (TOOLS / 'upcoming_courses/domain.py').read_text(encoding='utf-8')
        imports = [line for line in domain.splitlines() if line.startswith(('import ', 'from '))]
        self.assertFalse([line for line in imports if any(word in line for word in ('json', 'pathlib', 'repository', ' os'))])


class TestWrittenCourses(unittest.TestCase):
    """Un cours annoncé « à venir » qui est maintenant écrit (règle de Timmy, 2026-12-14 : toujours vérifier et relier)."""

    PUBLISHED = {'physique/ohm.md': "Loi d'Ohm : tension et courant", 'physique/circuits.md': 'Circuits simples', 'outils/negociation.md': "Négociation et coût complet d'achat : le vrai prix"}

    def courses(self, classifications=(NEGOTIATION, ELECTRICITY)):
        return gather(all_mentions(), classifications, FILES | set(self.PUBLISHED))[0]

    def test_written_course_still_upcoming_is_reported(self):
        """Cours à venir : un cours classé « déjà écrit » encore annoncé « à venir » est signalé, avec le lien à mettre."""
        links, findings = review_written(self.courses((ELECTRICITY,)), {'physique/ohm.md': self.PUBLISHED['physique/ohm.md']})
        self.assertEqual(codes(findings), ['a-venir-deja-ecrit'])
        self.assertEqual(links[ELECTRICITY.name], (("Loi d'Ohm", 'physique/ohm.md'),))

    def test_course_with_the_same_title_is_found(self):
        """Cours à venir : un cours publié dont le titre (avant « : ») est le nom annoncé est trouvé sans classement."""
        links, findings = review_written(self.courses((NEGOTIATION,)), self.PUBLISHED)
        self.assertIn("Négociation et coût complet d'achat", links)
        self.assertEqual(links["Négociation et coût complet d'achat"], (("Négociation et coût complet d'achat", 'outils/negociation.md'),))
        self.assertEqual(codes(findings), ['a-venir-deja-ecrit'])

    def test_nothing_written_nothing_reported(self):
        """Cours à venir : aucun cours écrit, aucune remarque."""
        self.assertEqual(review_written(self.courses((NEGOTIATION,)), {}), ({}, ()))

    def test_link_replaces_the_line_in_metiers(self):
        """Cours à venir : la ligne « - à venir : Nom » devient une ligne « - cours : [titre](chemin) » par cours écrit, chemin depuis la racine pour metiers.md."""
        text = link_written(CAREERS, 'metiers.md', {ELECTRICITY.name: (("Loi d'Ohm", 'physique/ohm.md'), ('Circuits simples', 'physique/circuits.md'))}, RULES)
        self.assertNotIn('Électricité, lois de base', text)
        self.assertIn("- cours : [Loi d'Ohm](physique/ohm.md)\n- cours : [Circuits simples](physique/circuits.md)\n", text)

    def test_link_is_relative_in_a_course(self):
        """Cours à venir : dans un cours, le lien est écrit depuis le dossier du cours."""
        text = link_written(COURSE, 'management-de-projet/kanban.md', {NEGOTIATION.name: (('Négociation', 'outils/negociation.md'),)}, RULES)
        self.assertIn('- cours : [Négociation](../outils/negociation.md)', text)

    def test_link_already_in_the_section_is_not_doubled(self):
        """Cours à venir : un lien déjà présent dans la même section n'est pas écrit deux fois ; la ligne « à venir » part quand même."""
        careers = CAREERS + '- cours : [Ohm](physique/ohm.md)\n'
        text = link_written(careers, 'metiers.md', {ELECTRICITY.name: (("Loi d'Ohm", 'physique/ohm.md'),)}, RULES)
        self.assertEqual(text.count('physique/ohm.md'), 1)
        self.assertNotIn('à venir : Électricité', text)


class TestCommand(unittest.TestCase):
    """La commande tools/upcoming_courses.py sur un dépôt temporaire."""

    def run_tool(self, root: Path, *arguments: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(TOOLS / 'upcoming_courses.py'), str(root), *arguments], capture_output=True, text=True)

    def make_repository(self, folder: str) -> Path:
        root = Path(folder)
        (root / 'tools').mkdir()
        (root / 'tools/format-rules.json').write_text(json.dumps(FORMAT_RULES), encoding='utf-8')
        (root / RULES.classifications).write_text(json.dumps({'courses': [
            {'name': NEGOTIATION.name, 'subject': 'Management de projet', 'grade': 'BAC+2'},
            {'name': ELECTRICITY.name, 'subject': 'Physique', 'grade': 'Seconde', 'written': ['physique/ohm.md']},
        ]}), encoding='utf-8')
        (root / 'metiers.md').write_text(CAREERS, encoding='utf-8')
        (root / 'physique').mkdir()
        (root / 'physique/ohm.md').write_text('---\ntitre: Ohm\n---\n', encoding='utf-8')
        (root / 'tests').mkdir()
        (root / 'tests/exemple.md').write_text('- à venir : Ne pas lire\n', encoding='utf-8')
        return root

    def test_writes_the_list_and_a_copy(self):
        """Cours à venir : la commande écrit guide-redaction/cours-a-venir.md et sa copie (--copy-to), sans lire tests/ ni tools/."""
        with tempfile.TemporaryDirectory() as folder:
            root = self.make_repository(folder)
            copy = root / 'copie/cours-a-venir.md'
            result = self.run_tool(root, '--copy-to', str(copy))
            self.assertEqual(result.returncode, 0, result.stderr)
            text = (root / RULES.output).read_text(encoding='utf-8')
            self.assertIn('Électricité, lois de base', text)
            self.assertNotIn('Ne pas lire', text)
            self.assertEqual(copy.read_text(encoding='utf-8'), text)

    def test_check_fails_when_the_list_is_old(self):
        """Cours à venir : --check échoue quand la liste n'est plus à jour, et passe une fois régénérée."""
        with tempfile.TemporaryDirectory() as folder:
            root = self.make_repository(folder)
            self.assertNotEqual(self.run_tool(root, '--check').returncode, 0)
            self.run_tool(root, '--link')
            self.assertEqual(self.run_tool(root, '--check').returncode, 0)

    def test_check_fails_until_the_written_course_is_linked(self):
        """Cours à venir : --check échoue tant qu'un cours écrit reste « à venir » ; --link met le lien, retire le classement devenu inutile, et --check passe."""
        with tempfile.TemporaryDirectory() as folder:
            root = self.make_repository(folder)
            self.run_tool(root)
            failed = self.run_tool(root, '--check')
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn('--link', failed.stderr)
            self.assertEqual(self.run_tool(root, '--link').returncode, 0)
            self.assertIn('- cours : [Ohm](physique/ohm.md)', (root / 'metiers.md').read_text(encoding='utf-8'))
            names = [item.name for item in load_classifications(root / RULES.classifications)]
            self.assertEqual(names, [NEGOTIATION.name])
            self.assertEqual(self.run_tool(root, '--check').returncode, 0, self.run_tool(root, '--check').stderr)

    def test_check_fails_on_an_unclassified_course(self):
        """Cours à venir : --check échoue sur un cours à venir non classé, en disant lequel."""
        with tempfile.TemporaryDirectory() as folder:
            root = self.make_repository(folder)
            with (root / 'metiers.md').open('a', encoding='utf-8') as careers:
                careers.write('- à venir : Hydraulique\n')
            self.run_tool(root)
            result = self.run_tool(root, '--check')
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('Hydraulique', result.stderr)


class TestRealRepository(unittest.TestCase):
    """Le vrai dépôt."""

    def test_real_list_is_up_to_date(self):
        """Cours à venir : chaque cours à venir du dépôt est classé et guide-redaction/cours-a-venir.md est à jour."""
        result = subprocess.run([sys.executable, str(TOOLS / 'upcoming_courses.py'), str(ROOT), '--check'], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_classifications_use_known_subjects_and_grades(self):
        """Cours à venir : chaque classement donne une matière du dépôt et une classe de index.md."""
        classes = next(line for line in (ROOT / 'index.md').read_text(encoding='utf-8').splitlines() if line.startswith('classes:'))
        grades = [grade.strip() for grade in classes.split(':', 1)[1].strip(' []').split(',')]
        subjects = {line.split(':', 1)[1].strip() for path in ROOT.glob('*/index.md') for line in path.read_text(encoding='utf-8').splitlines() if line.startswith('nom:')}
        for course in load_classifications(ROOT / RULES.classifications):
            self.assertIn(course.subject, subjects, course.name)
            self.assertIn(course.grade, grades, course.name)


if __name__ == '__main__':
    unittest.main()
