"""Tests of the course layout checker (tools/check_format.py).

Each test writes a fake course repository in a temporary folder: a model
maths chapter that follows every rule, then a copy broken on one point
only. The test checks that the checker reports that point, with the right
code, and nothing else. Each test's docstring says in French what it
checks: the test inventory (tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import contextlib
import dataclasses
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))

import check_format as cf  # noqa: E402
import humanizer as hz  # noqa: E402

#: The checker reads today's date for the official sources (registry freshness,
#: texts that stop applying). The tests freeze it on the day the registry was
#: last verified, so that they do not change with the calendar.
SOURCES_DAY = max(entry.verified for entry in cf.SOURCES.texts)
_today = mock.patch.object(cf, 'today', return_value=SOURCES_DAY)
#: The track field is required only in the tests that enrol a folder themselves (TestTracks).
_tracks = mock.patch.object(cf, 'TRACK_FOLDERS', [])
#: The progression pages by track are checked only in the tests that create one (TestTrackProgression).
_track_pages = mock.patch.object(cf, 'TRACK_PAGES', [])
#: The formulas need their demonstration only in the tests that enrol the course themselves (TestFormulaProofs).
_formula_proofs = mock.patch.object(cf, 'FORMULA_PROOF_FOLDERS', [])
#: The fake chapters keep 3 exercises: the 7 difficulty levels are tested in test_exercise_levels.py.
_exercise_levels = mock.patch.object(cf, 'EXERCISE_LEVEL_FOLDERS', [])
#: The fake courses are copies of one model, with one id: the ids are tested in test_course_ids.py.
_course_ids = mock.patch.object(cf, 'check_course_ids', lambda root, report: None)
#: The fake courses are small: the size is tested in test_course_size.py.
_course_size = mock.patch.object(cf, 'check_course_size', lambda course, report: None)
#: The fake courses outside the maths model have no trap: they are tested in test_course_traps.py.
_course_traps = mock.patch.object(cf, 'COURSE_TRAPS', dataclasses.replace(cf.COURSE_TRAPS, folders=()))


def setUpModule() -> None:
    _today.start()
    _tracks.start()
    _track_pages.start()
    _formula_proofs.start()
    _exercise_levels.start()
    _course_ids.start()
    _course_size.start()
    _course_traps.start()


def tearDownModule() -> None:
    _course_ids.stop()
    _course_size.stop()
    _course_traps.stop()
    _exercise_levels.stop()
    _formula_proofs.stop()
    _track_pages.stop()
    _tracks.stop()
    _today.stop()

# --- Fake contents -----------------------------------------------------------

MODEL_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="920" height="300" viewBox="0 0 920 300">
<title>Dessin modèle</title>
<rect x="1" y="1" width="918" height="298" rx="12" fill="#fff" stroke="#d1d5db"/>
<text x="20" y="40" font-size="16" fill="#1f2937">1. Panneau<tspan baseline-shift="sub" font-size="11">i</tspan></text>
<text x="20" y="80" font-size="14" fill="#2563eb">courbe bleue</text>
</svg>
"""

MODEL_CHAPTER = """---
titre: Intégrales (F211) : calculer une aire
niveau: avance
classe: BAC+1
tags: [but-gmp, F211, intégrale]
ordre: 3
resume: L'aire sous une courbe, x² compris, et ce qu'elle sert à calculer à l'atelier.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Fiche PPN : F211 (S2)** · **Vient de** : [dérivation](derivation.md) · **Sert à** : [équations différentielles](equations.md)

# Ce que la notion représente

## Une aire faite de rectangles

On découpe l'aire en rectangles fins.

## Une somme qui se stabilise

Quand les rectangles s'affinent, la somme se stabilise.

```mermaid
flowchart TB
    A["Rectangles<br/>fins"] --> B["Aire<br/>exacte"]
```

> **À retenir** : une intégrale est une aire.

# Les formules

## L'intégrale d'une puissance

On intègre en remontant la dérivation.

$$\\int_0^1 x^2\\,\\mathrm{d}x = \\frac{1}{3}$$

**Ce que cela représente.** L'aire sous la parabole.

![1. La parabole et son aire grise de 1/3](img/integ-aire.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $x$ | position | abscisse le long de la poutre |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Dérivation"] --> N["Intégrale"]
    N --> E["Équations<br/>différentielles"]
```

La dérivation donnait la pente ; l'intégrale donne l'aire.

# Exemple travaillé

**Aire d'une plaque.** On cherche l'aire d'une plaque parabolique.

**Étape 1, poser l'intégrale.** On intègre de 0 à 2.

$$A = \\int_0^2 x^2\\,\\mathrm{d}x$$

**Étape 2, calculer.**

$$A = \\frac{8}{3} \\approx 2{,}67$$

![Graphe exact de y = x² entre 0 et 2, aire 8/3](img/integ-graphe-ex.svg)

**Sur le graphe.** L'aire grise vaut 2,67.

# Pièges classiques

> **Piège classique** : oublier les bornes.

> **Piège n°2** : confondre aire et intégrale signée.

> **Piège n°3** : oublier l'unité.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une aire simple

Calculer l'aire sous $x$ entre 0 et 1.

**Solution**

1. **Intégrer.** On remonte la dérivation.

   $$\\int_0^1 x\\,\\mathrm{d}x = \\frac{1}{2}$$

![Graphe exact de y = x, aire 1/2](img/integ-graphe-ex1.svg)

**Sur le graphe.** Le triangle a pour aire 1/2.

## Exercice 2 — Une aire de parabole

Calculer l'aire sous $x^2$ entre 0 et 3.

**Solution**

$$\\int_0^3 x^2\\,\\mathrm{d}x = 9$$

![Graphe exact de y = x², aire 9](img/integ-graphe-ex2.svg)

**Sur le graphe.** L'aire vaut 9.

## Exercice 3 — Masse d'une tôle (exercice pivot : conception)

**Énoncé.** Une tôle a un bord parabolique.

![1. La tôle à bord parabolique](img/integ-tole.svg)

**Solution**

$$m = 7{,}85 \\times 9 = 70{,}65$$

![Graphe exact du bord de la tôle](img/integ-graphe-ex3.svg)

**Sur le graphe.** L'aire vaut 9.

**On calcule une masse par une aire.**

# Ce qu'il faut retenir

- L'intégrale d'une puissance remonte la dérivation :
  - $\\boldsymbol{\\int_0^1 x^n\\,\\mathrm{d}x = \\dfrac{1}{n+1}}$
- Image mentale : des rectangles de plus en plus fins.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Une aire | Intégrale | Exemple travaillé |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : calcul intégral](https://youtu.be/pFKzXZrMVxs)
- [YouTube — intégrales](https://www.youtube.com/results?search_query=integrale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
"""

IT_COURSE = """---
titre: Les design patterns
niveau: debutant-avance
tags: [patterns]
ordre: 1
resume: Les patrons de conception courants.
---

# Introduction

Du texte.
"""

IMAGES = ['integ-aire', 'integ-graphe-ex', 'integ-graphe-ex1', 'integ-graphe-ex2', 'integ-tole', 'integ-graphe-ex3']


ROOT_INDEX = """---
nom: Cours
classes: [3ème, Seconde, Première, Terminale, BAC+1, BAC+2, BAC+3, BAC+4, BAC+5]
---
"""

GLOSSARY = """# Glossaire

Une entrée par mot.

## Intégrale

- formes : intégrale, intégrales
- apprise en : Terminale
- 3ème : L'aire sous une courbe.
- Première : La limite d'une somme de rectangles.
- source : ISO 80000-2:2019
- lien : https://www.iso.org/fr/standard/64973.html

## Dérivée

- apprise en : Première
- 3ème : La pente d'une courbe.
- source : ISO 80000-2:2019, article 2-11.11
- lien : https://www.iso.org/fr/standard/64973.html
"""


CAREERS = """# Profils métier

Une entrée par choix.

## Secteur : Aéronautique

- description : Pièces de sécurité.
- cours : [Intégrales](mathematiques/fil-1-linearite/integrales.md)

## Fonction : Méthodes

- famille : Industrie
- cours : [Design patterns](informatique/patterns/design-patterns.md)
- cours : [Intégrales](mathematiques/fil-1-linearite/integrales.md)
- cours : [Dérivation](mathematiques/fil-1-linearite/derivation.md)
- cours : [Équations](mathematiques/fil-1-linearite/equations.md)
- à venir : Bases de données, SQL

## Poste : Technicien supérieur

- description : BTS ou BUT.
- classe visée : BAC+2
"""


RESOURCES = """---
titre: Annuaire des ressources
niveau: debutant
tags: [parcours]
ordre: 9
resume: Les sites et les vidéos pour aller plus loin.
---

Les liens utiles.
"""


class FakeRepo:
    """A temporary course repository: the model chapter, its drawings, an IT course."""

    def __init__(self, chapter: str = MODEL_CHAPTER, svg: str = MODEL_SVG, it: str = IT_COURSE, glossary: str = GLOSSARY, careers: str = CAREERS):
        self._folder = tempfile.TemporaryDirectory()
        self.root = Path(self._folder.name)
        (self.root / 'index.md').write_text(ROOT_INDEX, encoding='utf-8')
        (self.root / 'glossaire.md').write_text(glossary, encoding='utf-8')
        (self.root / 'metiers.md').write_text(careers, encoding='utf-8')
        chapter_dir = self.root / 'mathematiques' / 'fil-1-linearite'
        (chapter_dir / 'img').mkdir(parents=True)
        (chapter_dir / 'index.md').write_text('---\nnom: Fil 1\n---\n', encoding='utf-8')
        (chapter_dir / 'integrales.md').write_text(chapter, encoding='utf-8')
        for name in IMAGES:
            (chapter_dir / 'img' / f'{name}.svg').write_text(svg, encoding='utf-8')
        # The neighbour courses the model links to: copies of the model, also
        # valid, and the resources page of the path folder.
        for neighbour in ('derivation.md', 'equations.md'):
            (chapter_dir / neighbour).write_text(MODEL_CHAPTER, encoding='utf-8')
        path_folder = self.root / 'mathematiques' / 'parcours'
        path_folder.mkdir(parents=True)
        (path_folder / 'ressources.md').write_text(RESOURCES, encoding='utf-8')
        it_dir = self.root / 'informatique' / 'patterns'
        it_dir.mkdir(parents=True)
        (it_dir / 'design-patterns.md').write_text(it, encoding='utf-8')

    def check(self) -> cf.Report:
        return cf.check(self.root)

    def close(self) -> None:
        self._folder.cleanup()


def codes(report: cf.Report, severity: str | None = None) -> list[str]:
    return sorted(p.code for p in report.problems if severity is None or p.severity == severity)


class BaseTest(unittest.TestCase):
    def setUp(self):
        # The fake repository keeps its model chapter in mathematiques/fil-1-linearite :
        # it follows the writing guide only in the tests that enrol it themselves.
        for name in ('WRITING_FOLDERS', 'DEMONSTRATION_FOLDERS', 'EXPLANATION_FOLDERS'):
            kept = [folder for folder in getattr(cf, name) if not cf.in_folders('mathematiques/fil-1-linearite/integrales.md', [folder])]
            patcher = mock.patch.object(cf, name, kept)
            patcher.start()
            self.addCleanup(patcher.stop)
        # The drawings agent reads the drawings only in the tests that enrol it (TestFigureAgent).
        patcher = mock.patch.object(cf, 'FIGURE_FOLDERS', [])
        patcher.start()
        self.addCleanup(patcher.stop)

    def check(self, chapter: str = MODEL_CHAPTER, svg: str = MODEL_SVG, it: str = IT_COURSE, glossary: str = GLOSSARY, careers: str = CAREERS) -> cf.Report:
        repo = FakeRepo(chapter, svg, it, glossary, careers)
        self.addCleanup(repo.close)
        return repo.check()

    def replace_in_model(self, old: str, new: str) -> str:
        self.assertIn(old, MODEL_CHAPTER, 'le modèle doit contenir le texte à remplacer')
        return MODEL_CHAPTER.replace(old, new, 1)

    def assertReports(self, report: cf.Report, code: str, severity: str = cf.ERROR) -> None:
        self.assertIn(code, codes(report, severity), cf.render(report))

    def assertOnly(self, report: cf.Report, *expected: str) -> None:
        self.assertEqual(sorted(set(codes(report))), sorted(expected), cf.render(report))


# --- The model passes ----------------------------------------------------------


class TestModel(BaseTest):
    def test_model_chapter_reports_nothing(self):
        """Le chapitre modèle ne déclenche rien."""
        report = self.check()
        self.assertEqual(report.problems, [], cf.render(report))
        self.assertEqual(report.courses, 5)  # the model, its 2 neighbours, the resources, the IT course
        self.assertEqual(report.drawings, len(IMAGES))

    def test_exit_code(self):
        """Code de sortie."""
        repo = FakeRepo()
        self.addCleanup(repo.close)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cf.main([str(repo.root)]), 0)
        broken = FakeRepo(MODEL_CHAPTER.replace('# Pièges classiques', '# Pièges'))
        self.addCleanup(broken.close)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cf.main([str(broken.root)]), 1)


# --- Common rules ----------------------------------------------------------


class TestCommon(BaseTest):
    def test_missing_required_field(self):
        """Champ obligatoire absent."""
        it = IT_COURSE.replace('resume: Les patrons de conception courants.\n', '')
        self.assertOnly(self.check(it=it), 'en-tete-champ')

    def test_missing_header(self):
        """En tête absent."""
        self.assertOnly(self.check(it='# Sans en-tête\n'), 'en-tete-absent')

    def test_level_in_title(self):
        """Niveau dans le titre."""
        it = IT_COURSE.replace('titre: Les design patterns', 'titre: Les design patterns (Débutant)')
        self.assertOnly(self.check(it=it), 'titre-niveau')

    def test_title_repeated_at_top_of_text(self):
        """Titre repete en tête du texte."""
        it = IT_COURSE.replace('# Introduction', '# Les design patterns\n\n## Introduction')
        self.assertOnly(self.check(it=it), 'titre-repete')

    def test_heading_level_jump(self):
        """Saut de niveau de titre."""
        it = IT_COURSE + '\n### Trop profond\n'
        self.assertOnly(self.check(it=it), 'titre-saut')

    def test_percent_in_text_command(self):
        """Pourcent dans text."""
        it = IT_COURSE + '\nUn taux $t = 5\\text{ %}$.\n'
        self.assertOnly(self.check(it=it), 'katex-pourcent')

    def test_escaped_percent_allowed(self):
        """Pourcent échappé permis."""
        it = IT_COURSE + '\nUn taux $t = 5\\text{ \\%}$.\n'
        self.assertOnly(self.check(it=it))

    def test_unclosed_katex_block(self):
        """Bloc KaTeX non fermé."""
        it = IT_COURSE + '\n$$x = 1\n\nFin.\n'
        self.assertOnly(self.check(it=it), 'katex-bloc-ouvert')

    def test_doubled_backslash_before_command(self):
        """Commande LaTeX précédée de deux barres obliques inverses (\\\\boldsymbol) : le site affiche « boldsymboltext… »."""
        it = IT_COURSE + '\nUne règle $\\\\boldsymbol{\\\\text{EMV} = P \\\\times I}$.\n'
        self.assertOnly(self.check(it=it), 'katex-commande')

    def test_command_without_backslash(self):
        """Commande LaTeX à accolade écrite sans barre oblique inverse (boldsymbol{…}) refusée."""
        it = IT_COURSE + '\nUne règle $boldsymbol{text{EMV} = P}$.\n'
        self.assertOnly(self.check(it=it), 'katex-commande')

    def test_line_break_then_command_allowed(self):
        """Saut de ligne KaTeX suivi d'une commande (\\\\ \\text, \\\\\\text) permis."""
        it = IT_COURSE + '\n$$\\begin{aligned}a &= 1 \\\\ \\text{b} &= 2 \\\\\\text{c} &= 3\\end{aligned}$$\n'
        self.assertOnly(self.check(it=it))

    def test_image_without_alt_text(self):
        """Image sans texte alternatif."""
        it = IT_COURSE + '\n![](img/a.png)\n'
        self.assertOnly(self.check(it=it), 'image-alt')

    def test_link_to_missing_course(self):
        """Lien vers un cours introuvable."""
        report = self.check(self.replace_in_model('(derivation.md)', '(derivee.md)'))
        self.assertOnly(report, 'lien-cours')

    def test_link_with_anchor_to_existing_course(self):
        """Lien avec ancre vers un cours present."""
        self.assertOnly(self.check(self.replace_in_model('(derivation.md)', '(derivation.md#les-formules)')))

    def test_external_link_not_checked_here(self):
        """Lien externe non verifie ici."""
        self.assertOnly(self.check(self.replace_in_model('(derivation.md)', '(https://exemple.fr/derivation)')))

    def test_diagram_box_to_missing_course(self):
        """Case de schéma cliquable vers un cours introuvable."""
        it = IT_COURSE + '\n```mermaid\nflowchart TB\n    A["Suite"]\n    click A href "absent.md"\n```\n'
        self.assertOnly(self.check(it=it), 'mermaid-lien')

    def test_diagram_box_to_unknown_box(self):
        """Lien de schéma posé sur une case qui n'existe pas."""
        it = IT_COURSE + '\n```mermaid\nflowchart TB\n    A["Suite"]\n    click B href "https://exemple.fr"\n```\n'
        self.assertOnly(self.check(it=it), 'mermaid-lien')

    def test_diagram_box_to_existing_course(self):
        """Case de schéma cliquable vers un cours present."""
        report = self.check(self.replace_in_model('flowchart TB\n', 'flowchart TB\n    click A href "derivation.md#les-formules"\n'))
        self.assertOnly(report)

    def test_code_block_not_read_as_text(self):
        """Un bloc de code n'est pas lu comme du texte."""
        it = IT_COURSE + '\n```python\n# Les design patterns\n### commentaire\n```\n'
        self.assertOnly(self.check(it=it))



# --- Detail of the calculations (« :::: calcul ») -----------------------------

CALCULATION = """
:::: calcul Dérivée de √(1 + x²)
- [3] On repère une fonction composée : l'intérieur est $u(x) = 1 + x^2$.
- [4] La constante 1 a pour dérivée 0 et $(x^2)' = 2x$.
- [3] Dérivée de l'intérieur : $u'(x) = 2x$.
- [2] On remplace $u$ et $u'$ :

  $$\\left(\\sqrt{1 + x^2}\\right)' = \\frac{2x}{2\\sqrt{1 + x^2}}$$

- [4] On simplifie par 2, en haut et en bas.
- [1] $\\left(\\sqrt{1 + x^2}\\right)' = \\frac{x}{\\sqrt{1 + x^2}}$
::::
"""


class TestCalculationSteps(BaseTest):
    def test_calculation_with_every_level(self):
        """Bloc « :::: calcul » bien formé : une puce par étape, niveaux 1 à 4, résultat en dernier."""
        self.assertOnly(self.check(it=IT_COURSE + CALCULATION))

    def test_unclosed_calculation(self):
        """Bloc « :::: calcul » jamais refermé par « :::: »."""
        it = IT_COURSE + CALCULATION.replace('\n::::\n', '\n')
        self.assertOnly(self.check(it=it), 'calcul')

    def test_line_outside_a_step(self):
        """Ligne d'un calcul qui n'est pas une étape « - [niveau] … »."""
        it = IT_COURSE + CALCULATION.replace('- [4] On simplifie', 'On simplifie')
        self.assertOnly(self.check(it=it), 'calcul')

    def test_unknown_detail_level(self):
        """Niveau de détail hors de la liste (1 à 4)."""
        it = IT_COURSE + CALCULATION.replace('- [4] On simplifie', '- [5] On simplifie')
        self.assertOnly(self.check(it=it), 'calcul')

    def test_result_not_last(self):
        """La dernière étape d'un calcul n'est pas le résultat (niveau 1)."""
        it = IT_COURSE + CALCULATION.replace('- [1] $', '- [2] $')
        self.assertOnly(self.check(it=it), 'calcul')

    def test_deepest_level_missing(self):
        """Calcul sans aucune étape au niveau « Toutes les étapes »."""
        it = IT_COURSE + CALCULATION.replace('- [4] ', '- [3] ')
        self.assertOnly(self.check(it=it), 'calcul')

    def test_empty_step(self):
        """Étape sans texte ni formule."""
        it = IT_COURSE + CALCULATION.replace('- [4] On simplifie par 2, en haut et en bas.', '- [4]')
        self.assertOnly(self.check(it=it), 'calcul')

    def test_calculation_inside_a_demonstration(self):
        """Un calcul dans une démonstration ne referme pas la démonstration."""
        it = IT_COURSE + '\n::: demonstration\n' + CALCULATION + '\nFin de la démonstration.\n\n:::\n'
        self.assertOnly(self.check(it=it))

# --- Header and chapter line of maths chapters ----------------------


class TestMathsHeader(BaseTest):
    def test_class_missing_as_first_tag(self):
        """Classe absente en première étiquette."""
        self.assertReports(self.check(self.replace_in_model('tags: [but-gmp, F211', 'tags: [F211, but-gmp')), 'maths-classe')

    def test_level_inconsistent_with_class(self):
        """Niveau incohérent avec la classe."""
        self.assertOnly(self.check(self.replace_in_model('niveau: avance', 'niveau: debutant')), 'maths-niveau')

    def test_level_range_starting_at_right_level(self):
        """Plage de niveaux qui commence au bon niveau."""
        chapter = self.replace_in_model('niveau: avance', 'niveau: avance-expert')
        self.assertOnly(self.check(chapter))

    def test_title_sheet_missing_from_tags(self):
        """Fiche du titre absente des étiquettes."""
        self.assertOnly(self.check(self.replace_in_model('[but-gmp, F211,', '[but-gmp, intégrale, F211,')), 'maths-fiche')

    def test_katex_in_summary(self):
        """KaTeX dans le résumé."""
        self.assertOnly(self.check(self.replace_in_model('x² compris', '$x^2$ compris')), 'maths-entete-katex')

    def test_missing_chapter_line(self):
        """Ligne fil rouge absente."""
        chapter = self.replace_in_model('> **Fil rouge 1', 'Fil rouge 1')
        self.assertReports(self.check(chapter), 'maths-fil-rouge')

    def test_chapter_line_without_comes_from(self):
        """Ligne fil rouge sans vient de."""
        self.assertOnly(self.check(self.replace_in_model('**Vient de** : [dérivation](derivation.md) · ', '')), 'maths-fil-rouge')

    def test_first_link_is_starting_point(self):
        """Premier maillon point de départ."""
        chapter = self.replace_in_model('**Vient de** : [dérivation](derivation.md)', '**Point de départ du fil**')
        self.assertOnly(self.check(chapter))


# --- Sections and content -------------------------------------------------------


class TestSections(BaseTest):
    def test_missing_section(self):
        """Section manquante."""
        chapter = self.replace_in_model('# Récapitulatif / antisèche\n', '')
        self.assertReports(self.check(chapter), 'maths-sections')

    def test_sections_out_of_order(self):
        """Sections dans le désordre."""
        chapter = MODEL_CHAPTER.replace('# Les formules', '# TEMP').replace('# Le lien dans le fil rouge', '# Les formules').replace('# TEMP', '# Le lien dans le fil rouge')
        self.assertReports(self.check(chapter), 'maths-sections')

    def test_optional_sections_in_their_place(self):
        """Sections facultatives : « Bonnes pratiques », FAQ, glossaire, « Pour aller plus loin », veille et projet guidé, chacune à sa place, sont acceptées."""
        chapter = self.replace_in_model('# Exemple travaillé\n', '# Bonnes pratiques\n\n- **Règle.** Une bonne pratique.\n\n# Exemple travaillé\n')
        extra = ('# Questions fréquentes (FAQ)\n\n**Une question ?**\nUne réponse.\n\n# Glossaire\n\n- **Mot** : définition.\n\n'
                 '# Pour aller plus loin\n\n- Une piste.\n\n# Veille et lectures recommandées\n\nUne lecture.\n\n'
                 '# Projet guidé : monter le banc de mesure\n\n(1) Une étape.\n\n# Ressources et liens\n')
        self.assertIn('# Ressources et liens\n', chapter)
        chapter = chapter.replace('# Ressources et liens\n', extra, 1)
        self.assertOnly(self.check(chapter))

    def test_optional_section_out_of_place(self):
        """Sections facultatives : une section facultative hors de sa place (la FAQ avant les exercices) est signalée."""
        chapter = self.replace_in_model('# Exercices corrigés\n', '# Questions fréquentes (FAQ)\n\nUne réponse.\n\n# Exercices corrigés\n')
        self.assertReports(self.check(chapter), 'maths-sections')

    def test_single_sub_part_in_representation(self):
        """Une seule sous partie dans représentation."""
        chapter = self.replace_in_model('## Une somme qui se stabilise\n', '')
        self.assertOnly(self.check(chapter), 'maths-representation')

    def test_no_mermaid_in_representation(self):
        """Pas de mermaid dans représentation."""
        chapter = self.replace_in_model('```mermaid\nflowchart TB\n    A["Rectangles<br/>fins"] --> B["Aire<br/>exacte"]\n```\n', '')
        self.assertOnly(self.check(chapter), 'maths-representation')

    def test_two_key_points(self):
        """Deux à retenir."""
        chapter = self.replace_in_model('La dérivation donnait', '> **À retenir** : encore.\n\nLa dérivation donnait')
        self.assertOnly(self.check(chapter), 'maths-a-retenir')

    def test_unexpected_quote(self):
        """Citation non prévue."""
        chapter = self.replace_in_model('La dérivation donnait', '> Une remarque.\n\nLa dérivation donnait')
        self.assertOnly(self.check(chapter), 'maths-citation')

    def test_formulas_without_meaning(self):
        """Formules sans ce que cela représente."""
        chapter = self.replace_in_model('**Ce que cela représente.** L\'aire', 'L\'aire')
        self.assertOnly(self.check(chapter), 'maths-formules')

    def test_formulas_without_drawing(self):
        """Formules sans dessin."""
        chapter = self.replace_in_model('![1. La parabole et son aire grise de 1/3](img/integ-aire.svg)\n', '')
        self.assertOnly(self.check(chapter), 'maths-formules')

    def test_formulas_without_symbols_table_is_a_warning(self):
        """Formules sans tableau des symboles est un avertissement."""
        chapter = self.replace_in_model('| Symbole | Signification | Exemple GMP |', '| Lettre | Sens | Exemple |')
        report = self.check(chapter)
        self.assertOnly(report, 'maths-symboles')
        self.assertEqual(report.errors, [])

    def test_chapter_link_without_diagram(self):
        """Lien fil rouge sans schéma."""
        chapter = self.replace_in_model('```mermaid\nflowchart TB\n    P["Dérivation"] --> N["Intégrale"]\n    N --> E["Équations<br/>différentielles"]\n```\n', '')
        self.assertOnly(self.check(chapter), 'maths-lien-fil')

    def test_example_without_steps(self):
        """Exemple sans étapes."""
        chapter = self.replace_in_model('**Étape 1, poser', '**Poser')
        self.assertOnly(self.check(chapter), 'maths-exemple')

    def test_example_without_on_the_graph(self):
        """Exemple sans sur le graphe."""
        chapter = self.replace_in_model('**Sur le graphe.** L\'aire grise', 'L\'aire grise')
        self.assertOnly(self.check(chapter), 'maths-exemple')

    def test_only_two_traps(self):
        """Deux pièges seulement."""
        chapter = self.replace_in_model('> **Piège n°3** : oublier l\'unité.\n', '')
        self.assertOnly(self.check(chapter), 'maths-pieges')


class TestExercises(BaseTest):
    def test_missing_introduction_sentence(self):
        """Phrase d'introduction absente."""
        chapter = self.replace_in_model('Mettez en pratique. Essayez chaque exercice avant de regarder la solution.\n', '')
        self.assertOnly(self.check(chapter), 'maths-exercices')

    def test_malformed_exercise_title(self):
        """Titre d'exercice mal formé."""
        chapter = self.replace_in_model('## Exercice 2 — Une aire de parabole', '## Exercice 2 : Une aire de parabole')
        self.assertReports(self.check(chapter), 'maths-exercices')

    def test_badly_numbered_exercises(self):
        """Exercices mal numérotés."""
        chapter = self.replace_in_model('## Exercice 2 — ', '## Exercice 4 — ')
        self.assertOnly(self.check(chapter), 'maths-exercices')

    def test_last_exercise_not_pivot(self):
        """Dernier exercice pas pivot."""
        chapter = self.replace_in_model(' (exercice pivot : conception)', '')
        self.assertOnly(self.check(chapter), 'maths-pivot')

    def test_pivot_without_drawing_before_solution(self):
        """Pivot sans dessin avant la solution."""
        chapter = self.replace_in_model('![1. La tôle à bord parabolique](img/integ-tole.svg)\n', '')
        self.assertOnly(self.check(chapter), 'maths-pivot')

    def test_solution_without_graph(self):
        """Correction sans graphe."""
        chapter = self.replace_in_model('![Graphe exact de y = x², aire 9](img/integ-graphe-ex2.svg)\n', '')
        self.assertOnly(self.check(chapter), 'maths-graphe-exact')

    def test_graph_in_statement_drawing(self):
        """Graphe dans le dessin de l'énoncé."""
        chapter = self.replace_in_model('![Graphe exact du bord de la tôle](img/integ-graphe-ex3.svg)\n\n**Sur le graphe.** L\'aire vaut 9.',
                                  '**Sur le graphe** (dessin 2). L\'aire vaut 9.')
        self.assertOnly(self.check(chapter))

    def test_solution_without_on_the_graph(self):
        """Correction sans sur le graphe."""
        chapter = self.replace_in_model('**Sur le graphe.** Le triangle', 'Le triangle')
        self.assertOnly(self.check(chapter), 'maths-graphe-exact')

    def test_alt_text_with_brackets_and_plural_graphs(self):
        """Texte alternatif avec crochets et graphes au pluriel."""
        chapter = self.replace_in_model('![Graphe exact de y = x², aire 9](img/integ-graphe-ex2.svg)\n\n**Sur le graphe.** L\'aire vaut 9.',
                                  '![Graphe exact de y = x² sur [0 ; 3], aire 9](img/integ-graphe-ex2.svg)\n\n**Sur les graphes.** L\'aire vaut 9.')
        self.assertOnly(self.check(chapter))

    def test_exercise_without_solution(self):
        """Exercice sans solution."""
        chapter = self.replace_in_model('Calculer l\'aire sous $x$ entre 0 et 1.\n\n**Solution**', 'Calculer l\'aire sous $x$ entre 0 et 1.\n\n**Réponse**')
        self.assertOnly(self.check(chapter), 'maths-solution')


class TestCourseEnd(BaseTest):
    def test_formula_not_bold(self):
        """Formule pas en gras."""
        chapter = self.replace_in_model('  - $\\boldsymbol{\\int_0^1 x^n\\,\\mathrm{d}x = \\dfrac{1}{n+1}}$', '  - $\\int_0^1 x^n\\,\\mathrm{d}x = \\dfrac{1}{n+1}$')
        self.assertOnly(self.check(chapter), 'maths-retenir-gras')

    def test_formula_in_bullet_sentence(self):
        """Formule dans la phrase d'une puce."""
        chapter = self.replace_in_model('- Image mentale : des rectangles', '- On a $A = 1$ : des rectangles')
        self.assertOnly(self.check(chapter), 'maths-retenir-ligne')

    def test_text_next_to_bold_formula_is_a_warning(self):
        """Texte à côté de la formule en gras est un avertissement."""
        chapter = self.replace_in_model('  - $\\boldsymbol{\\int_0^1 x^n\\,\\mathrm{d}x = \\dfrac{1}{n+1}}$', '  - $\\boldsymbol{\\int_0^1 x^n\\,\\mathrm{d}x = \\dfrac{1}{n+1}}$ si $\\boldsymbol{n > 0}$')
        report = self.check(chapter)
        self.assertOnly(report, 'maths-retenir-ligne')
        self.assertEqual(report.errors, [])

    def test_cheat_sheet_without_table(self):
        """Antisèche sans son tableau."""
        chapter = self.replace_in_model('| Ce que je veux faire | Outil / formule | Section |', '| Action | Outil | Où |')
        self.assertOnly(self.check(chapter), 'maths-antiseche')

    def test_directory_not_on_last_line(self):
        """Annuaire pas en dernière ligne."""
        chapter = MODEL_CHAPTER + '- [Un autre lien](https://exemple.fr)\n'
        self.assertOnly(self.check(chapter), 'maths-ressources')

    def test_video_in_course_body(self):
        """Vidéo dans le corps du cours."""
        chapter = self.replace_in_model('On découpe l\'aire', '[Vidéo](https://www.youtube.com/watch?v=abc) On découpe l\'aire')
        self.assertOnly(self.check(chapter), 'maths-video')

    def test_course_without_chosen_video(self):
        """Ressources sans vidéo choisie (seulement des recherches YouTube) : avertissement."""
        chapter = self.replace_in_model('- [Vidéo — Yvan Monka (« maths-et-tiques ») : calcul intégral](https://youtu.be/pFKzXZrMVxs)\n', '')
        report = self.check(chapter)
        self.assertOnly(report, 'maths-video-choisie')
        self.assertReports(report, 'maths-video-choisie', cf.WARNING)

    def test_chosen_video_must_name_its_author(self):
        """Vidéo choisie sans « Vidéo — Auteur » : non reconnue."""
        chapter = self.replace_in_model('[Vidéo — Yvan Monka (« maths-et-tiques ») : calcul intégral]', '[calcul intégral]')
        self.assertOnly(self.check(chapter), 'maths-video-choisie')

    def test_chosen_video_from_exo7_lille_pod(self):
        """Vidéo choisie hébergée par l'Université de Lille (Exo7, Lille.Pod) : reconnue."""
        chapter = self.replace_in_model('https://youtu.be/pFKzXZrMVxs', 'https://pod.univ-lille.fr/exo7/video/1017-developpements-limites-partie-1-formules-de-taylor/')
        self.assertOnly(self.check(chapter))

    def test_chosen_video_from_another_site(self):
        """Vidéo choisie hébergée ailleurs que sur YouTube ou Lille.Pod : non reconnue."""
        chapter = self.replace_in_model('https://youtu.be/pFKzXZrMVxs', 'https://example.com/video/1017')
        self.assertOnly(self.check(chapter), 'maths-video-choisie')

    def test_embedded_video(self):
        """Vidéo intégrée."""
        chapter = self.replace_in_model('On découpe l\'aire', '<iframe src="x"></iframe>\n\nOn découpe l\'aire')
        self.assertReports(self.check(chapter), 'maths-video')


class TestFormulas(BaseTest):
    def test_fraction_calculation_in_sentence(self):
        """Calcul à fraction dans la phrase."""
        chapter = self.replace_in_model('On découpe l\'aire en rectangles fins.', 'On trouve $\\frac{600}{3{,}24} \\approx 185$ tr/min.')
        self.assertOnly(self.check(chapter), 'maths-fraction')

    def test_fraction_naming_a_function_allowed(self):
        """Fraction qui nomme une fonction permise."""
        chapter = self.replace_in_model('On découpe l\'aire en rectangles fins.', 'La fonction $\\frac{1}{x}$ et la relation $\\rho = \\frac{m}{V}$.')
        self.assertOnly(self.check(chapter))

    def test_is_fraction_calculation(self):
        """Est calcul à fraction."""
        self.assertTrue(cf.is_fraction_calculation('\\frac{16{,}25 - 10}{0{,}5} = 12{,}5'))
        self.assertTrue(cf.is_fraction_calculation('\\mu = \\frac{200}{10} = 20\\text{ min}'))
        self.assertFalse(cf.is_fraction_calculation('\\frac{1}{t}'))
        self.assertFalse(cf.is_fraction_calculation('\\rho = \\dfrac{4\\,m}{\\pi D^2 L}'))

    def test_statement_question_allowed(self):
        """Question d'énoncé permise."""
        chapter = self.replace_in_model('Calculer l\'aire sous $x$ entre 0 et 1.', 'Résoudre :\n\n1. $\\frac{x}{4} + 2 = 9$')
        self.assertOnly(self.check(chapter))

    def test_block_stuck_to_text(self):
        """Bloc collé au texte."""
        chapter = self.replace_in_model('On intègre en remontant la dérivation.\n\n$$', 'On intègre en remontant la dérivation.\n$$')
        self.assertOnly(self.check(chapter), 'maths-espace')

    def test_block_followed_without_empty_line(self):
        """Bloc suivi sans ligne vide."""
        chapter = self.replace_in_model('= \\frac{1}{3}$$\n\n**Ce que', '= \\frac{1}{3}$$\n**Ce que')
        self.assertOnly(self.check(chapter), 'maths-espace')

    def test_decimal_point(self):
        """Point décimal."""
        chapter = self.replace_in_model('$$m = 7{,}85 \\times 9', '$$m = 7.85 \\times 9')
        self.assertOnly(self.check(chapter), 'maths-virgule')


class TestMermaid(BaseTest):
    def test_left_to_right_diagram(self):
        """Schéma de gauche à droite."""
        chapter = self.replace_in_model('flowchart TB\n    A["Rectangles', 'flowchart LR\n    A["Rectangles')
        self.assertOnly(self.check(chapter), 'mermaid-sens')

    def test_katex_in_label(self):
        """KaTeX dans une étiquette."""
        chapter = self.replace_in_model('A["Rectangles<br/>fins"]', 'A["$x^2$<br/>fins"]')
        self.assertOnly(self.check(chapter), 'mermaid-katex')

    def test_label_line_too_long_is_a_warning(self):
        """Ligne d'étiquette trop longue est un avertissement."""
        chapter = self.replace_in_model('A["Rectangles<br/>fins"]', 'A["Des rectangles de plus en plus fins sous la courbe"]')
        report = self.check(chapter)
        self.assertOnly(report, 'mermaid-ligne-longue')
        self.assertEqual(report.errors, [])

    def test_path_diagrams_also_top_down(self):
        """Parcours aussi de haut en bas."""
        repo = FakeRepo()
        self.addCleanup(repo.close)
        path_folder = repo.root / 'mathematiques' / 'parcours'
        path_folder.mkdir(exist_ok=True)
        (path_folder / 'fils.md').write_text(IT_COURSE + '\n```mermaid\nflowchart LR\n    A --> B\n```\n', encoding='utf-8')
        self.assertOnly(repo.check(), 'mermaid-sens')


class TestDrawings(BaseTest):
    def test_missing_drawing(self):
        """Dessin introuvable."""
        chapter = self.replace_in_model('(img/integ-tole.svg)', '(img/absent.svg)')
        self.assertOnly(self.check(chapter), 'svg-absent')

    def test_malformed_svg(self):
        """SVG mal formé."""
        report = self.check(svg=MODEL_SVG.replace('courbe bleue', 'x < 3'))
        self.assertOnly(report, 'svg-invalide')

    def test_svg_without_title(self):
        """SVG sans titre."""
        self.assertOnly(self.check(svg=MODEL_SVG.replace('<title>Dessin modèle</title>\n', '')), 'svg-titre')

    def test_svg_without_white_background(self):
        """SVG sans fond blanc."""
        self.assertOnly(self.check(svg=MODEL_SVG.replace('fill="#fff" stroke', 'fill="#111827" stroke')), 'svg-fond')

    def test_svg_without_size(self):
        """SVG sans taille (width et height) : minuscule sur le site."""
        self.assertOnly(self.check(svg=MODEL_SVG.replace(' width="920" height="300"', '', 1)), 'svg-taille')

    def test_svg_size_other_than_its_frame(self):
        """SVG dont la taille n'est pas celle du viewBox, ou est en pour cent."""
        for size in ('width="92" height="30"', 'width="100%" height="300"', 'width="920"'):
            with self.subTest(size=size):
                self.assertOnly(self.check(svg=MODEL_SVG.replace('width="920" height="300"', size, 1)), 'svg-taille')

    def test_svg_with_external_link(self):
        """SVG avec lien externe."""
        svg = MODEL_SVG.replace('</svg>', '<image href="https://exemple.fr/a.png"/></svg>')
        self.assertOnly(self.check(svg=svg), 'svg-externe')

    def test_text_too_small(self):
        """Texte trop petit."""
        self.assertOnly(self.check(svg=MODEL_SVG.replace('font-size="14"', 'font-size="11"')), 'svg-texte-petit')

    def test_smaller_index_allowed(self):
        """Indice plus petit permis."""
        self.assertOnly(self.check(svg=MODEL_SVG.replace('baseline-shift="sub" font-size="11"', 'baseline-shift="sub" font-size="9"')))

    def test_text_too_light(self):
        """Texte trop clair."""
        self.assertOnly(self.check(svg=MODEL_SVG.replace('fill="#2563eb"', 'fill="#9ca3af"')), 'svg-texte-clair')

    def test_colour_inherited_from_group(self):
        """Couleur héritée d'un groupe."""
        svg = MODEL_SVG.replace('<text x="20" y="80" font-size="14" fill="#2563eb">courbe bleue</text>', '<g fill="#d1d5db"><text x="20" y="80" font-size="14">gris clair</text></g>')
        self.assertOnly(self.check(svg=svg), 'svg-texte-clair')

    def test_white_text_on_coloured_shape_allowed(self):
        """Texte blanc sur forme colorée permis."""
        self.assertOnly(self.check(svg=MODEL_SVG.replace('fill="#2563eb"', 'fill="#fff"')))


class TestReading(BaseTest):
    """Niveaux de lecture : classe des cours, glossaire commun, approfondissements."""

    def test_grade_not_in_root_list(self):
        """Classe d'un cours absente de la liste « classes » de index.md."""
        it = IT_COURSE.replace('ordre: 1\n', 'ordre: 1\nclasse: BTS\n')
        self.assertOnly(self.check(it=it), 'classe-inconnue')

    def test_grade_from_the_list_accepted(self):
        """Classe d'un cours prise dans la liste : rien à signaler."""
        it = IT_COURSE.replace('ordre: 1\n', 'ordre: 1\nclasse: Terminale\n')
        self.assertOnly(self.check(it=it))

    def test_maths_chapter_without_grade(self):
        """Cours de maths sans champ « classe »."""
        self.assertOnly(self.check(self.replace_in_model('classe: BAC+1\n', '')), 'maths-classe-lecture')

    def test_maths_grade_inconsistent_with_class_tag(self):
        """Classe de lecture incohérente avec la classe en étiquette."""
        self.assertOnly(self.check(self.replace_in_model('classe: BAC+1', 'classe: Terminale')), 'maths-classe-lecture')

    def test_glossary_entry_without_learned_grade(self):
        """Mot du glossaire sans « apprise en »."""
        glossary = GLOSSARY.replace('- apprise en : Première\n', '')
        self.assertOnly(self.check(glossary=glossary), 'glossaire-apprise')

    def test_glossary_definition_for_unknown_grade(self):
        """Définition écrite pour une classe inconnue."""
        glossary = GLOSSARY.replace('- Première : La limite', '- CM2 : La limite')
        self.assertOnly(self.check(glossary=glossary), 'glossaire-classe')

    def test_glossary_entry_without_definition(self):
        """Mot du glossaire sans aucune définition."""
        glossary = GLOSSARY.replace('- 3ème : La pente d\'une courbe.\n', '')
        self.assertOnly(self.check(glossary=glossary), 'glossaire-definition')

    def test_glossary_form_listed_twice(self):
        """Même forme de mot dans deux entrées du glossaire."""
        glossary = GLOSSARY.replace('- apprise en : Première', '- formes : dérivée, intégrale\n- apprise en : Première')
        self.assertOnly(self.check(glossary=glossary), 'glossaire-doublon')

    def test_glossary_line_without_key(self):
        """Ligne de liste du glossaire sans « clé : valeur »."""
        glossary = GLOSSARY.replace("- 3ème : L'aire sous une courbe.", "- 3ème L'aire sous une courbe.")
        self.assertOnly(self.check(glossary=glossary), 'glossaire-ligne')

    def test_glossary_entry_without_source(self):
        """Mot du glossaire sans la norme qui le définit (ligne « source »)."""
        glossary = GLOSSARY.replace('- source : ISO 80000-2:2019, article 2-11.11\n', '')
        self.assertOnly(self.check(glossary=glossary), 'glossaire-source')

    def test_glossary_entry_without_link(self):
        """Mot du glossaire sans le lien vers la norme qui le définit (ligne « lien »)."""
        glossary = GLOSSARY.replace('- source : ISO 80000-2:2019\n- lien : https://www.iso.org/fr/standard/64973.html\n', '- source : ISO 80000-2:2019\n')
        self.assertOnly(self.check(glossary=glossary), 'glossaire-lien')

    def test_glossary_link_not_https(self):
        """Lien vers la norme qui n'est pas une adresse https."""
        glossary = GLOSSARY.replace('2-11.11\n- lien : https://', '2-11.11\n- lien : http://')
        self.assertOnly(self.check(glossary=glossary), 'glossaire-lien')

    def test_deep_section_with_title(self):
        """Section « Approfondissement : titre » acceptée."""
        chapter = self.replace_in_model("## Une somme qui se stabilise", "## Approfondissement : une somme qui se stabilise")
        self.assertOnly(self.check(chapter))

    def test_deep_section_without_title(self):
        """Section d'approfondissement sans « : titre »."""
        chapter = self.replace_in_model("## Une somme qui se stabilise", "## Approfondissement")
        self.assertOnly(self.check(chapter), 'approfondissement-titre')


class TestCareers(BaseTest):
    """Profils métier : secteurs, fonctions et postes de metiers.md, liés aux cours."""

    def careers(self, old: str, new: str) -> str:
        self.assertIn(old, CAREERS, 'le fichier modèle doit contenir le texte à remplacer')
        return CAREERS.replace(old, new, 1)

    def test_unknown_kind(self):
        """Titre d'entrée qui n'est ni Secteur, ni Fonction, ni Poste."""
        self.assertOnly(self.check(careers=self.careers('## Poste : Technicien', '## Métier : Technicien')), 'metier-genre')

    def test_link_to_missing_course(self):
        """Lien « cours » qui ne mène à aucun cours."""
        self.assertOnly(self.check(careers=self.careers('fil-1-linearite/integrales.md', 'fil-1-linearite/inconnu.md')), 'metier-cours')

    def test_course_without_link(self):
        """Ligne « cours » sans lien Markdown."""
        self.assertOnly(self.check(careers=self.careers('[Intégrales](mathematiques/fil-1-linearite/integrales.md)', 'Intégrales')), 'metier-cours')

    def test_unknown_target_grade(self):
        """Classe visée absente de la liste « classes » de index.md."""
        self.assertOnly(self.check(careers=self.careers('classe visée : BAC+2', 'classe visée : BTS')), 'metier-classe')

    def test_function_without_family(self):
        """Fonction sans « famille »."""
        self.assertOnly(self.check(careers=self.careers('- famille : Industrie\n', '')), 'metier-famille')

    def test_function_with_subfamily(self):
        """Fonction rangée dans un sous-domaine de sa famille (« sous-famille »), acceptée."""
        self.assertOnly(self.check(careers=self.careers('- famille : Industrie\n', '- famille : Industrie\n- sous-famille : Production\n')))

    def test_subfamily_on_a_sector(self):
        """« sous-famille » réservée aux fonctions, refusée sur un secteur."""
        self.assertOnly(self.check(careers=self.careers('- description : Pièces', '- sous-famille : Production\n- description : Pièces')), 'metier-cle')

    def test_key_of_another_kind(self):
        """Clé réservée à un autre genre (classe visée sur un secteur)."""
        self.assertOnly(self.check(careers=self.careers('- description : Pièces', '- classe visée : BAC+1\n- description : Pièces')), 'metier-cle')

    def test_line_without_key(self):
        """Ligne de liste sans « clé : valeur »."""
        self.assertOnly(self.check(careers=self.careers('- description : BTS ou BUT.', '- BTS ou BUT')), 'metier-ligne')

    def test_entry_without_course(self):
        """Secteur sans aucun cours ni cours à venir."""
        self.assertOnly(self.check(careers=self.careers('- cours : [Intégrales](mathematiques/fil-1-linearite/integrales.md)\n', '')), 'metier-vide')

    def test_entry_written_twice(self):
        """Même entrée écrite deux fois."""
        twice = CAREERS + '\n## Secteur : Aéronautique\n\n- cours : [Intégrales](mathematiques/fil-1-linearite/integrales.md)\n'
        self.assertOnly(self.check(careers=twice), 'metier-doublon')

    def test_post_without_course_accepted(self):
        """Poste sans cours propre : accepté (il garde ceux de la fonction)."""
        self.assertOnly(self.check(careers=self.careers('- classe visée : BAC+2\n', '')))


class TestPhysics(BaseTest):
    """The physics chapters (physique/fil-*) follow the maths chapter model."""

    MATHS_DIRECTORY = '- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)'
    PHYSICS_DIRECTORY = '- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)'

    DEMONSTRATION = '**Solution**\n\n::: demonstration\n\n$$R = P$$\n\n:::\n\n```python run\nprint(1)\n```\n'

    @classmethod
    def with_demonstrations(cls, chapter: str) -> str:
        return chapter.replace('**Solution**\n', cls.DEMONSTRATION)

    def check_physics(self, chapter: str, directory: str = PHYSICS_DIRECTORY) -> cf.Report:
        repo = FakeRepo()
        self.addCleanup(repo.close)
        chapter_dir = repo.root / 'physique' / 'fil-1-forces-equilibre'
        (chapter_dir / 'img').mkdir(parents=True)
        (chapter_dir / 'index.md').write_text('---\nnom: Fil 1\n---\n', encoding='utf-8')
        for name in IMAGES:
            (chapter_dir / 'img' / f'{name}.svg').write_text(MODEL_SVG, encoding='utf-8')
        physics = chapter.replace(self.MATHS_DIRECTORY, directory)
        other = self.with_demonstrations(MODEL_CHAPTER).replace(self.MATHS_DIRECTORY, self.PHYSICS_DIRECTORY)
        for name in ('integrales.md', 'derivation.md', 'equations.md'):
            (chapter_dir / name).write_text(physics if name == 'integrales.md' else other, encoding='utf-8')
        with (repo.root / 'metiers.md').open('a', encoding='utf-8') as careers:
            careers.write(f'\n## Secteur : Énergie\n\n- cours : [Intégrales]({chapter_dir.relative_to(repo.root).as_posix()}/integrales.md)\n- cours : [Équations]({chapter_dir.relative_to(repo.root).as_posix()}/equations.md)\n')
        path_folder = repo.root / 'physique' / 'parcours'
        path_folder.mkdir(parents=True)
        (path_folder / 'ressources.md').write_text(RESOURCES, encoding='utf-8')
        return repo.check()

    def test_physics_model_reports_nothing(self):
        """Un chapitre de physique au format modèle ne déclenche rien."""
        report = self.check_physics(self.with_demonstrations(MODEL_CHAPTER))
        self.assertEqual(report.problems, [], cf.render(report))

    def test_physics_exercise_without_demonstration_is_accepted(self):
        """Exercice de physique sans démonstration pas à pas : accepté, elle est là seulement si elle est utile."""
        chapter = self.with_demonstrations(MODEL_CHAPTER).replace('::: demonstration\n\n$$R = P$$\n\n:::\n\n', '', 1)
        self.assertOnly(self.check_physics(chapter))

    def test_physics_exercise_without_python_is_accepted(self):
        """Exercice de physique sans programme Python : accepté, il est là seulement s'il est utile."""
        chapter = self.with_demonstrations(MODEL_CHAPTER).replace('```python run\nprint(1)\n```\n', '', 1)
        self.assertOnly(self.check_physics(chapter))

    def test_unclosed_demonstration(self):
        """Bloc « ::: demonstration » jamais refermé par « ::: »."""
        chapter = self.with_demonstrations(MODEL_CHAPTER).replace('$$R = P$$\n\n:::\n', '$$R = P$$\n\n', 1)
        self.assertReports(self.check_physics(chapter), 'demonstration')

    def test_physics_missing_section(self):
        """Chapitre de physique sans « Pièges classiques »."""
        report = self.check_physics(self.with_demonstrations(MODEL_CHAPTER).replace('# Pièges classiques', '# Pièges'))
        self.assertReports(report, 'maths-sections')

    def test_physics_on_the_drawing(self):
        """« Sur le schéma. » vaut « Sur le graphe. » (schémas de forces)."""
        chapter = self.with_demonstrations(MODEL_CHAPTER).replace('**Sur le graphe.**', '**Sur le schéma.**')
        report = self.check_physics(chapter)
        self.assertEqual(report.problems, [], cf.render(report))

    def test_physics_needs_its_own_directory(self):
        """Chapitre de physique qui renvoie à l'annuaire de maths."""
        report = self.check_physics(self.with_demonstrations(MODEL_CHAPTER), directory=self.MATHS_DIRECTORY)
        self.assertReports(report, 'maths-ressources')


# --- Courses rewritten to the official curricula (writing guide) --------------

WRITTEN_FOLDER = 'mathematiques/fil-1-linearite'
MASTER_PROGRAMME = 'Master Mécanique, fiche nationale RNCP38682 (France compétences)'
BUT_PROGRAMME = 'Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022)'


def demonstration(result: str) -> str:
    """A step-by-step demonstration and its Python check, as in a rewritten course."""
    return (
        '::: demonstration\n\n'
        '**Données.** La fonction et les bornes de l\'énoncé.\n\n'
        '**Raisonnement.** Démonstration directe : des données à la valeur cherchée.\n\n'
        f'$$I = {result}$$\n\n'
        f'**Conclusion.** $I = {result}$.\n\n'
        ':::\n\n'
        '```python run\n'
        f'print("I =", {result.replace(chr(92) + "frac{1}{2}", "1 / 2")})\n'
        '```\n\n'
    )


def written_model() -> str:
    """The model chapter rewritten: programme line, demonstrations and Python checks."""
    chapter = MODEL_CHAPTER.replace(
        '**Sert à** : [équations différentielles](equations.md)\n',
        '**Sert à** : [équations différentielles](equations.md)\n\n'
        f'> **Programme officiel** · {BUT_PROGRAMME} · ressource « Mathématiques appliquées et outils scientifiques »\n',
        1,
    )
    chapter = chapter.replace('ordre: 3\n', 'ordre: 3\nfiliere: [BUT]\n', 1)
    chapter = chapter.replace('![Graphe exact de y = x, aire 1/2]', demonstration('\\frac{1}{2}') + '![Graphe exact de y = x, aire 1/2]', 1)
    chapter = chapter.replace('![Graphe exact de y = x², aire 9]', demonstration('9') + '![Graphe exact de y = x², aire 9]', 1)
    chapter = chapter.replace('![Graphe exact du bord de la tôle]', demonstration('9') + '![Graphe exact du bord de la tôle]', 1)
    return chapter


def write_journal(root: Path, passes: int | None = None, findings: str = 'Vocabulaire et calculs relus.', checks: int | None = None) -> dict:
    """The agents' journal: every course of the folders the professor agent must treat, with all its passes, then the official sources agent's pass, the humanizer's passes (courses of its folders), then the French text agent's passes (courses of its folders), then the checking agent's passes and the Python checking agent's passes."""
    passes = cf.agent('prof')['passes'] if passes is None else passes
    checks = cf.agent('verificateur')['passes'] if checks is None else checks
    journal: dict = {'courses': {}}
    for path in sorted(root.rglob('*.md')):
        name = path.relative_to(root).as_posix()
        if cf.in_folders(name, cf.WRITING_FOLDERS) and path.name != 'index.md':
            kept = hz.invariants_fingerprint(path.read_text(encoding='utf-8'))
            humanized = cf.agent('humaniseur')['passes'] if cf.in_folders(name, cf.HUMANIZER_FOLDERS) else 0
            proofread = cf.agent('texte-fr')['passes'] if cf.in_folders(name, cf.FRENCH_TEXT_FOLDERS) else 0
            journal['courses'][name] = [
                {'agent': 'prof', 'pass': n, 'date': '2026-12-06', 'findings': findings, 'fingerprint': cf.fingerprint(path), 'invariants': kept}
                for n in range(1, passes + 1)
            ] + [
                # The official sources agent (every rewritten course), with all its passes.
                {'agent': 'sources', 'pass': n, 'date': '2026-12-06', 'findings': findings, 'fingerprint': cf.fingerprint(path), 'invariants': kept}
                for n in range(1, cf.agent('sources')['passes'] + 1)
            ] + [
                {'agent': 'humaniseur', 'pass': n, 'date': '2026-12-06', 'findings': 'Tics retirés, rythme varié.', 'fingerprint': cf.fingerprint(path), 'invariants': kept}
                for n in range(1, humanized + 1)
            ] + [
                {'agent': 'texte-fr', 'pass': n, 'date': '2026-12-06', 'findings': 'Typographie et orthographe relues.', 'fingerprint': cf.fingerprint(path), 'invariants': kept}
                for n in range(1, proofread + 1)
            ] + [
                {'agent': 'verificateur', 'pass': n, 'date': '2026-12-06', 'findings': 'Calculs refaits.', 'fingerprint': cf.fingerprint(path), 'invariants': kept}
                for n in range(1, checks + 1)
            ] + [
                # The Python checking agent (blocks run twice, values compared with the text), after the checking agent.
                {'agent': 'verificateur-python', 'pass': n, 'date': '2026-12-06', 'findings': 'Blocs Python lancés et comparés au texte.', 'fingerprint': cf.fingerprint(path), 'invariants': kept}
                for n in range(1, cf.agent('verificateur-python')['passes'] + 1)
            ]
    target = root / cf.JOURNAL_FILE
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(journal, ensure_ascii=False, indent=2), encoding='utf-8')
    return journal


WRITTEN_CHAPTER = written_model()


class TestWritingGuide(BaseTest):
    """Rules of the writing guide, for the folders already rewritten."""

    def setUp(self):
        # The drawings agent reads the drawings only in the tests that enrol it (TestFigureAgent).
        for name, value in (('WRITING_FOLDERS', [WRITTEN_FOLDER]), ('DEMONSTRATION_FOLDERS', [WRITTEN_FOLDER]), ('EXPLANATION_FOLDERS', []), ('FIGURE_FOLDERS', [])):
            patcher = mock.patch.object(cf, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def check(self, chapter: str = WRITTEN_CHAPTER, svg: str = MODEL_SVG, it: str = IT_COURSE, glossary: str = GLOSSARY, careers: str = CAREERS) -> cf.Report:
        repo = FakeRepo(chapter, svg, it, glossary, careers)
        self.addCleanup(repo.close)
        # The neighbour courses are rewritten too, unless the folder is not enrolled.
        neighbour = WRITTEN_CHAPTER if cf.WRITING_FOLDERS else MODEL_CHAPTER
        for name in ('derivation.md', 'equations.md'):
            (repo.root / WRITTEN_FOLDER / name).write_text(neighbour, encoding='utf-8')
        write_journal(repo.root)
        return repo.check()

    def replace_in_written(self, old: str, new: str) -> str:
        self.assertIn(old, WRITTEN_CHAPTER, 'le modèle réécrit doit contenir le texte à remplacer')
        return WRITTEN_CHAPTER.replace(old, new, 1)

    def test_written_model_reports_nothing(self):
        """Guide de rédaction : le chapitre modèle réécrit (programme, démonstrations, Python) ne déclenche rien."""
        self.assertOnly(self.check(WRITTEN_CHAPTER))

    def test_folder_not_yet_rewritten_is_not_checked(self):
        """Guide de rédaction : un dossier pas encore réécrit n'est pas soumis aux règles du guide."""
        with mock.patch.object(cf, 'WRITING_FOLDERS', []), mock.patch.object(cf, 'DEMONSTRATION_FOLDERS', []):
            self.assertOnly(self.check(MODEL_CHAPTER))

    def test_programme_line_missing(self):
        """Guide de rédaction : ligne « Programme officiel » absente."""
        line = next(l for l in WRITTEN_CHAPTER.split('\n') if l.startswith('> **Programme officiel**'))
        self.assertOnly(self.check(self.replace_in_written(line + '\n', '')), 'programme', 'filiere-programme')

    def test_programme_of_another_grade(self):
        """Guide de rédaction : programme cité qui n'est pas celui de la classe du cours."""
        chapter = self.replace_in_written(BUT_PROGRAMME, 'Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020)')
        self.assertOnly(self.check(chapter), 'programme', 'filiere-programme')

    def test_term_to_avoid(self):
        """Guide de rédaction : terme à éviter (« écart-type ») remplacé par le terme officiel."""
        chapter = self.replace_in_written('On découpe l\'aire en rectangles fins.', 'On découpe l\'aire en rectangles fins, sans écart-type.')
        self.assertOnly(self.check(chapter), 'vocabulaire')

    def test_term_to_avoid_quoted_is_accepted(self):
        """Guide de rédaction : terme à éviter cité entre guillemets (piège) accepté."""
        chapter = self.replace_in_written('On découpe l\'aire en rectangles fins.', 'On ne dit pas « écart-type » mais écart type.')
        self.assertOnly(self.check(chapter))

    def test_term_to_avoid_only_for_some_grades(self):
        """Guide de rédaction : notation P(A|B) acceptée au BUT, refusée au lycée (on écrit P_B(A))."""
        sentence = 'On découpe l\'aire en rectangles fins.'
        with_notation = 'On découpe l\'aire en rectangles fins, avec $P(A \\mid B)$.'
        self.assertOnly(self.check(self.replace_in_written(sentence, with_notation)))
        lycee = self.replace_in_written(sentence, with_notation).replace('classe: BAC+1', 'classe: Terminale', 1)
        self.assertReports(self.check(lycee), 'vocabulaire')

    def test_unit_name_with_capital(self):
        """Guide de rédaction : nom d'unité avec une majuscule (« 12 Newtons ») ; le triangle de Pascal et les lois de Newton sont acceptés."""
        sentence = 'On découpe l\'aire en rectangles fins.'
        self.assertOnly(self.check(self.replace_in_written(sentence, 'Une force de 12 Newtons.')), 'vocabulaire')
        self.assertOnly(self.check(self.replace_in_written(sentence, 'Une pression exprimée en Pascals.')), 'vocabulaire')
        self.assertOnly(self.check(self.replace_in_written(sentence, 'Le triangle de Pascal et les lois de Newton.')))

    def test_decimal_point_in_text(self):
        """Guide de rédaction : nombre décimal écrit avec un point dans le texte."""
        chapter = self.replace_in_written('**Sur le graphe.** L\'aire grise vaut 2,67.', '**Sur le graphe.** L\'aire grise vaut 2.67.')
        self.assertOnly(self.check(chapter), 'virgule-decimale')

    def test_decimal_point_in_formula(self):
        """Guide de rédaction : nombre décimal écrit avec un point dans une formule d'un cours hors maths (on écrit 2{,}67)."""
        it = IT_COURSE.replace('ordre: 1\n', 'ordre: 1\nclasse: BAC+1\n', 1).replace(
            '# Introduction', f'> **Programme officiel** · {BUT_PROGRAMME} · ressource « Informatique »\n\n# Introduction', 1)
        with mock.patch.object(cf, 'WRITING_FOLDERS', ['informatique/patterns']):
            self.assertOnly(self.check(it=it))
            self.assertOnly(self.check(it=it + '\nUn débit $q = 2.67$.\n'), 'virgule-decimale')

    def test_decimal_point_in_link_target_is_accepted(self):
        """Guide de rédaction : un point dans l'adresse d'un lien n'est pas un nombre décimal."""
        chapter = self.replace_in_written('(https://www.youtube.com/results?search_query=integrale)', '(https://exemple.fr/v1.2/integrale)')
        self.assertOnly(self.check(chapter))

    def test_unit_glued_to_number(self):
        """Guide de rédaction : unité collée au nombre (« 12kg » au lieu de « 12 kg »)."""
        chapter = self.replace_in_written('Une tôle a un bord parabolique.', 'Une tôle de 12kg a un bord parabolique.')
        self.assertOnly(self.check(chapter), 'unite-espace')

    def test_exercise_without_demonstration_is_accepted(self):
        """Guide de rédaction : solution d'exercice sans « ::: demonstration », acceptée (Timmy, 19 décembre 2026)."""
        chapter = WRITTEN_CHAPTER.replace(demonstration('9'), '```python run\nprint(9)\n```\n\n', 1)
        self.assertOnly(self.check(chapter))

    def test_exercise_without_python_is_accepted(self):
        """Guide de rédaction : solution d'exercice sans « ```python run », acceptée (Timmy, 19 décembre 2026)."""
        chapter = WRITTEN_CHAPTER.replace('```python run\nprint("I =", 1 / 2)\n```\n\n', '', 1)
        self.assertOnly(self.check(chapter))

    def test_demonstration_without_conclusion(self):
        """Guide de rédaction : démonstration qui ne finit pas par « **Conclusion.** »."""
        chapter = WRITTEN_CHAPTER.replace('**Conclusion.** $I = \\frac{1}{2}$.', 'Donc $I = \\frac{1}{2}$.', 1)
        self.assertOnly(self.check(chapter), 'demonstration')

    def test_demonstration_never_closed(self):
        """Démonstration jamais refermée par « ::: » (règle commune à tous les cours)."""
        it = IT_COURSE + '\n::: demonstration\n\nUne étape.\n'
        with mock.patch.object(cf, 'WRITING_FOLDERS', []), mock.patch.object(cf, 'DEMONSTRATION_FOLDERS', []):
            self.assertOnly(self.check(it=it), 'demonstration')


class TestTracks(BaseTest):
    """Filières d'un cours (champ « filiere », liste) : cours communs à plusieurs filières."""

    setUp = TestWritingGuide.setUp
    check = TestWritingGuide.check
    replace_in_written = TestWritingGuide.replace_in_written

    def with_tracks(self, tracks: str, chapter: str = WRITTEN_CHAPTER) -> str:
        return chapter.replace('filiere: [BUT]\n', f'filiere: [{tracks}]\n', 1)

    def test_course_of_one_track(self):
        """Filières : cours du BUT qui cite le programme du BUT, rien à signaler."""
        self.assertOnly(self.check(self.with_tracks('BUT')))

    def test_common_course_cites_each_track(self):
        """Filières : cours commun BUT et prépa qui cite le programme de chacune, rien à signaler."""
        both = f'{BUT_PROGRAMME} · R1.03 ; Programmes de mathématiques des classes préparatoires scientifiques de première année (BO spécial n° 1 du 11 février 2021)'
        self.assertOnly(self.check(self.with_tracks('BUT, prépa', self.replace_in_written(BUT_PROGRAMME, both))))

    def test_common_course_misses_a_track_programme(self):
        """Filières : cours commun BUT et prépa qui ne cite que le programme du BUT."""
        self.assertOnly(self.check(self.with_tracks('BUT, prépa')), 'filiere-programme')

    def test_unknown_track(self):
        """Filières : filière inconnue du catalogue (format-rules.json, section « tracks »)."""
        self.assertOnly(self.check(self.with_tracks('BTS')), 'filiere-inconnue')

    def test_track_without_the_grade(self):
        """Filières : filière qui n'a pas la classe du cours (master en BAC+1)."""
        self.assertOnly(self.check(self.with_tracks('master')), 'filiere-classe')

    def test_track_required_in_folder(self):
        """Filières : champ « filiere » absent dans un dossier où il est obligatoire."""
        with mock.patch.object(cf, 'TRACK_FOLDERS', [f'{WRITTEN_FOLDER}/integrales.md']):
            self.assertOnly(self.check(self.replace_in_written('filiere: [BUT]\n', '')), 'filiere-absente')
            self.assertOnly(self.check())

    def test_track_not_required_elsewhere(self):
        """Filières : champ « filiere » facultatif hors des dossiers où il est obligatoire."""
        with mock.patch.object(cf, 'TRACK_FOLDERS', []):
            self.assertOnly(self.check(self.replace_in_written('filiere: [BUT]\n', '')))


class TestTrackProgression(BaseTest):
    """Page de progression par filière : partie générée à partir du champ « filiere » des cours."""

    PAGE = {'page': 'mathematiques/parcours/progression-filieres.md', 'folders': ['mathematiques']}
    INTRO = '---\ntitre: Progression par filière\nniveau: debutant\ntags: [parcours]\nordre: 9\nresume: Les cours rangés par filière.\n---\n\nIntroduction écrite à la main.\n\n'

    def check_page(self, page: str | None) -> cf.Report:
        repo = FakeRepo(WRITTEN_CHAPTER)
        self.addCleanup(repo.close)
        target = repo.root / self.PAGE['page']
        target.parent.mkdir(parents=True, exist_ok=True)
        if page is not None:
            target.write_text(page, encoding='utf-8')
        with mock.patch.object(cf, 'TRACK_PAGES', [self.PAGE]):
            generated = cf.track_progression_section(repo.root, self.PAGE)
            self.generated = generated
            return repo.check()

    def up_to_date(self) -> str:
        repo = FakeRepo(WRITTEN_CHAPTER)
        self.addCleanup(repo.close)
        return self.INTRO + cf.track_progression_section(repo.root, self.PAGE)

    def test_page_up_to_date(self):
        """Progression par filière : page dont la partie générée liste le cours dans sa filière, rien à signaler."""
        page = self.up_to_date()
        self.assertIn('[Intégrales (F211) : calculer une aire](../fil-1-linearite/integrales.md)', page)
        self.assertOnly(self.check_page(page))

    def test_page_out_of_date(self):
        """Progression par filière : page dont la partie générée ne suit plus les filières des cours."""
        self.assertOnly(self.check_page(self.INTRO + '# Les cours par filière\n\n## Lycée\n'), 'filiere-progression')

    def test_page_missing(self):
        """Progression par filière : page absente."""
        self.assertOnly(self.check_page(None), 'filiere-progression')

    def test_page_without_section(self):
        """Progression par filière : page sans la partie « Les cours par filière »."""
        self.assertOnly(self.check_page(self.INTRO), 'filiere-progression')


class TestReasoning(BaseTest):
    """Each demonstration of a rewritten course names its kind of reasoning (page Acadomia)."""

    def setUp(self):
        TestWritingGuide.setUp(self)
        patcher = mock.patch.object(cf, 'REASONING_FOLDERS', [WRITTEN_FOLDER])
        patcher.start()
        self.addCleanup(patcher.stop)

    def check(self, chapter: str) -> cf.Report:
        repo = FakeRepo(chapter)
        self.addCleanup(repo.close)
        for name in ('derivation.md', 'equations.md'):
            (repo.root / WRITTEN_FOLDER / name).write_text(WRITTEN_CHAPTER, encoding='utf-8')
        write_journal(repo.root)
        return repo.check()

    def test_named_reasoning_reports_nothing(self):
        """Raisonnement : démonstrations qui nomment leur raisonnement (démonstration directe) : rien à signaler."""
        self.assertOnly(self.check(WRITTEN_CHAPTER))

    def test_every_kind_of_the_acadomia_page_is_accepted(self):
        """Raisonnement : les cinq types de la page Acadomia sont acceptés (directe, contraposée, récurrence, absurde, disjonction de cas)."""
        for kind in cf.REASONING_KINDS:
            chapter = WRITTEN_CHAPTER.replace('Démonstration directe', kind, 1)
            self.assertOnly(self.check(chapter))
        self.assertEqual(len(cf.REASONING_KINDS), 5)

    def test_demonstration_without_reasoning(self):
        """Raisonnement : démonstration sans ligne « **Raisonnement.** »."""
        chapter = WRITTEN_CHAPTER.replace('**Raisonnement.** Démonstration directe : des données à la valeur cherchée.\n\n', '', 1)
        self.assertOnly(self.check(chapter), 'raisonnement')

    def test_unknown_reasoning(self):
        """Raisonnement : type de raisonnement absent de la page Acadomia (« par intuition »)."""
        chapter = WRITTEN_CHAPTER.replace('Démonstration directe', 'Démonstration par intuition', 1)
        self.assertOnly(self.check(chapter), 'raisonnement')

    def test_reasoning_only_in_enrolled_folders(self):
        """Raisonnement : la règle ne vaut que pour les dossiers inscrits dans writing.reasoning_folders (fils déjà vérifiés ou réécrits avec elle)."""
        chapter = WRITTEN_CHAPTER.replace('**Raisonnement.** Démonstration directe : des données à la valeur cherchée.\n\n', '', 1)
        with mock.patch.object(cf, 'REASONING_FOLDERS', []):
            self.assertOnly(self.check(chapter))

    def test_folder_not_rewritten_needs_no_reasoning(self):
        """Raisonnement : la règle ne vaut que pour les dossiers réécrits."""
        with mock.patch.object(cf, 'WRITING_FOLDERS', []), mock.patch.object(cf, 'DEMONSTRATION_FOLDERS', []):
            repo = FakeRepo()
            self.addCleanup(repo.close)
            self.assertOnly(repo.check())


class TestOfficialSources(BaseTest):
    """The official sources agent in the checker: cited programmes, links to official texts, fresh registry."""

    setUp = TestWritingGuide.setUp
    check = TestWritingGuide.check
    replace_in_written = TestWritingGuide.replace_in_written

    def test_replaced_programme_is_refused(self):
        """Sources officielles : un cours qui cite un programme remplacé (PPN du DUT 2010) est refusé."""
        chapter = self.replace_in_written(BUT_PROGRAMME, 'PPN du DUT Génie mécanique et productique (2010)')
        report = self.check(chapter)
        self.assertIn('source-officielle', codes(report))
        message = next(p.message for p in report.problems if p.code == 'source-officielle')
        self.assertIn(BUT_PROGRAMME, message)

    def test_master_course_at_bac5_accepted(self):
        """Classes BAC+4 et BAC+5 : un cours de master (étiquette master, niveau expert, classe BAC+5) qui cite la fiche nationale du master Mécanique ne déclenche rien."""
        chapter = WRITTEN_CHAPTER.replace('niveau: avance\nclasse: BAC+1\ntags: [but-gmp,', 'niveau: expert\nclasse: BAC+5\ntags: [master,', 1)
        chapter = chapter.replace(BUT_PROGRAMME, MASTER_PROGRAMME, 1).replace('filiere: [BUT]', 'filiere: [master]', 1)
        self.assertOnly(self.check(chapter))

    def test_bac4_course_citing_the_but_refused(self):
        """Classes BAC+4 et BAC+5 : un cours de BAC+4 qui cite le programme du BUT (BAC+1 à BAC+3) est refusé."""
        chapter = WRITTEN_CHAPTER.replace('niveau: avance\nclasse: BAC+1\ntags: [but-gmp,', 'niveau: expert\nclasse: BAC+4\ntags: [master,', 1)
        self.assertOnly(self.check(chapter), 'programme', 'filiere-classe')

    def test_programme_outside_the_registry(self):
        """Sources officielles : un programme absent du registre des sources officielles est refusé."""
        with mock.patch.dict(cf.PROGRAMMES_BY_GRADE, {'BAC+1': [BUT_PROGRAMME, 'Programme inventé (BO n° 99)']}):
            chapter = self.replace_in_written(BUT_PROGRAMME, 'Programme inventé (BO n° 99)')
            self.assertOnly(self.check(chapter), 'source-officielle', 'filiere-programme')

    def test_official_text_linked_to_a_copy(self):
        """Sources officielles : un lien vers un texte officiel qui pointe vers une copie (site non officiel) est refusé."""
        copy = '[texte du BO](https://www.snes.edu/but-gmp.pdf) ; ressource « Mathématiques'
        chapter = self.replace_in_written('ressource « Mathématiques', copy)
        self.assertOnly(self.check(chapter), 'source-lien')

    def test_stale_registry(self):
        """Sources officielles : un registre qui n'a pas été revérifié depuis plus de 31 jours bloque le contrôle."""
        later = SOURCES_DAY + cf.timedelta(days=cf.SOURCES.policy.max_age_days + 1)
        with mock.patch.object(cf, 'today', return_value=later):
            self.assertOnly(self.check(), 'source-registre')

    def test_every_programme_is_registered_and_applies(self):
        """Sources officielles : chaque programme accepté par classe est dans le registre et s'applique à la date de vérification."""
        for grade, labels in cf.PROGRAMMES_BY_GRADE.items():
            for label in labels:
                entry = cf.SOURCES.by_citation(label)
                self.assertIsNotNone(entry, f'{grade} : {label}')
                self.assertTrue(entry.applies_on(SOURCES_DAY), f'{grade} : {label}')

    def test_registry_lists_the_sources_agent(self):
        """Sources officielles : le registre des agents nomme l'agent des sources officielles, ses sources (France, UE, ONU) et sa passe par cours."""
        sources = cf.agent('sources')
        self.assertTrue(sources['name'] and sources['function'])
        self.assertTrue(any('legifrance.gouv.fr' in source for source in sources['sources']))
        self.assertTrue(any('europa.eu' in source for source in sources['sources']))
        self.assertTrue(any('un.org' in source for source in sources['sources']))
        self.assertEqual(sources['passes'], 1)

class TestAgents(BaseTest):
    """The AI agents: their registry (tools/agents.json) and the passes recorded in their journal."""

    def setUp(self):
        TestWritingGuide.setUp(self)
        patcher = mock.patch.dict(cf.agent('verificateur'), active=True)
        patcher.start()
        self.addCleanup(patcher.stop)

    def repo(self) -> FakeRepo:
        repo = FakeRepo(WRITTEN_CHAPTER)
        self.addCleanup(repo.close)
        for name in ('derivation.md', 'equations.md'):
            (repo.root / WRITTEN_FOLDER / name).write_text(WRITTEN_CHAPTER, encoding='utf-8')
        return repo

    def journal_check(self, change=None) -> cf.Report:
        """Writes a complete journal, lets change() break one point, then checks."""
        repo = self.repo()
        journal = write_journal(repo.root)
        if change:
            change(repo.root, journal)
            (repo.root / cf.JOURNAL_FILE).write_text(json.dumps(journal, ensure_ascii=False), encoding='utf-8')
        return repo.check()

    def test_fingerprint_ignores_track_field(self):
        """Agents IA : ajouter le champ « filiere » (classement) ou « id » (référence du catalogue) ne change pas l'empreinte d'un cours ; changer la classe la change."""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cours.md'
            path.write_text(WRITTEN_CHAPTER, encoding='utf-8')
            before = cf.fingerprint(path)
            path.write_text(WRITTEN_CHAPTER.replace('filiere: [BUT]\n', '', 1), encoding='utf-8')
            self.assertEqual(cf.fingerprint(path), before)
            path.write_text(WRITTEN_CHAPTER.replace('---\n', '---\nid: Timmy-MAT-LIN-PFON-001\n', 1), encoding='utf-8')
            self.assertEqual(cf.fingerprint(path), before)
            path.write_text(WRITTEN_CHAPTER.replace('classe: BAC+1\n', 'classe: BAC+2\n', 1), encoding='utf-8')
            self.assertNotEqual(cf.fingerprint(path), before)

    def test_fingerprint_ignores_chosen_videos(self):
        """Agents IA : ajouter une vidéo choisie dans « Ressources et liens » (lien externe que les agents ne relisent pas) ne change pas l'empreinte ; changer une recherche YouTube la change."""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cours.md'
            path.write_text(WRITTEN_CHAPTER, encoding='utf-8')
            before = cf.fingerprint(path)
            video = '- [Vidéo — Yvan Monka (« maths-et-tiques ») : Dériver une fonction](https://youtu.be/abc-123_X)\n'
            path.write_text(WRITTEN_CHAPTER.replace('# Ressources et liens\n\n', '# Ressources et liens\n\n' + video, 1), encoding='utf-8')
            self.assertIn(video, path.read_text(encoding='utf-8'))
            self.assertEqual(cf.fingerprint(path), before)
            path.write_text(WRITTEN_CHAPTER.replace('# Ressources et liens\n\n', '# Ressources et liens\n\n- [YouTube — autre](https://www.youtube.com/results?search_query=autre)\n', 1), encoding='utf-8')
            self.assertNotEqual(cf.fingerprint(path), before)

    def test_registry_lists_the_professor_agent(self):
        """Agents IA : le registre nomme l'agent prof, sa fonction, ses sources et ses 3 passes par cours."""
        prof = cf.agent('prof')
        self.assertTrue(prof['name'] and prof['function'])
        self.assertTrue(any('education.gouv.fr' in source or 'enseignementsup-recherche' in source for source in prof['sources']))
        self.assertEqual(prof['passes'], 3)
        self.assertEqual(cf.check_registry(cf.REGISTRY), [])

    def test_registry_names_distribution_stack_origin_nationality(self):
        """Agents IA : le registre donne pour l'agent prof sa distribution (modèle et éditeur), sa pile MCP complète, son origine et sa nationalité."""
        prof = cf.agent('prof')
        self.assertEqual((prof['distribution']['model'], prof['distribution']['publisher']), ('Claude Opus 5.5', 'Anthropic'))
        self.assertTrue(all(server['server'] and server['role'] for server in prof['mcp_stack']))
        self.assertIn('hearthbot', [server['server'] for server in prof['mcp_stack']])
        self.assertTrue(prof['origin']['platform'] and prof['origin']['publisher'])
        self.assertEqual(prof['nationality'], 'États-Unis')

    def test_registry_agent_without_distribution(self):
        """Agents IA : un agent du registre sans distribution (modèle, éditeur) est refusé."""
        broken = {'agents': [dict(cf.agent('prof'), distribution={'model': 'Claude Opus 5.5'})]}
        self.assertTrue(cf.check_registry(broken))

    def test_registry_agent_without_mcp_stack(self):
        """Agents IA : un agent du registre sans pile MCP est refusé."""
        broken = {'agents': [dict(cf.agent('prof'), mcp_stack=[])]}
        self.assertTrue(cf.check_registry(broken))

    def test_registry_agent_without_nationality(self):
        """Agents IA : un agent du registre sans nationalité ni origine est refusé."""
        entry = dict(cf.agent('prof'))
        del entry['nationality']
        self.assertTrue(cf.check_registry({'agents': [entry]}))
        self.assertTrue(cf.check_registry({'agents': [dict(cf.agent('prof'), origin={'platform': ''})]}))

    def test_registry_agent_without_sources(self):
        """Agents IA : un agent du registre sans sources pour sa fonction est refusé."""
        broken = {'agents': [dict(cf.agent('prof'), sources=[])]}
        self.assertTrue(cf.check_registry(broken))

    def test_registry_specialist_subjects_must_be_folder_names(self):
        """Agents IA : les dossiers d'un spécialiste (« subjects ») sont une liste de chemins non vides, sans barre finale."""
        self.assertEqual(cf.check_registry({'agents': [dict(cf.agent('prof'), subjects=['resistance-des-materiaux'], folders_from=None)]}), [])
        for broken in ('resistance-des-materiaux', [''], ['resistance-des-materiaux/']):
            self.assertTrue(cf.check_registry({'agents': [dict(cf.agent('prof'), subjects=broken, folders_from=None)]}), broken)

    def test_registry_specialist_writes_but_is_not_in_the_chain(self):
        """Agents IA : un spécialiste de matière rédige ou relit à la demande, il n'a pas de passes obligatoires (« folders_from » vide)."""
        broken = {'agents': [dict(cf.agent('prof'), subjects=['resistance-des-materiaux'], folders_from='writing')]}
        self.assertTrue(cf.check_registry(broken))

    def test_all_passes_report_nothing(self):
        """Agents IA : cours réécrit avec ses 3 passes de l'agent prof : rien à signaler."""
        self.assertOnly(self.journal_check())

    def test_missing_pass(self):
        """Agents IA : cours qui n'a eu que 2 passes de l'agent prof sur les 3 du réglage."""
        def drop(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            journal['courses'][name] = journal['courses'][name][:2]
            journal['courses'][name][-1]['fingerprint'] = cf.fingerprint(root / name)
        self.assertOnly(self.journal_check(drop), 'agents')

    def test_global_number_of_passes(self):
        """Agents IA : le nombre de passes vient du réglage global ; à 4, les cours à 3 passes sont signalés."""
        with mock.patch.dict(cf.agent('prof'), passes=4):
            repo = self.repo()
            write_journal(repo.root, passes=3)
            self.assertOnly(repo.check(), 'agents')

    def test_course_changed_after_last_pass(self):
        """Agents IA : cours modifié après la dernière passe (empreinte différente) : il faut une nouvelle passe."""
        def edit(root, journal):
            path = root / WRITTEN_FOLDER / 'integrales.md'
            path.write_text(path.read_text(encoding='utf-8') + '\n', encoding='utf-8')
        self.assertOnly(self.journal_check(edit), 'agents')

    def test_passes_out_of_order(self):
        """Agents IA : passes mal numérotées (1, 3, 3)."""
        def renumber(root, journal):
            journal['courses'][f'{WRITTEN_FOLDER}/integrales.md'][1]['pass'] = 3
        self.assertOnly(self.journal_check(renumber), 'agents')

    def test_pass_without_findings(self):
        """Agents IA : passe sans constats (ce que l'agent a relu et corrigé)."""
        def empty(root, journal):
            journal['courses'][f'{WRITTEN_FOLDER}/integrales.md'][0]['findings'] = ' '
        self.assertOnly(self.journal_check(empty), 'agents')

    def test_unknown_agent(self):
        """Agents IA : passe d'un agent absent du registre."""
        def unknown(root, journal):
            journal['courses'][f'{WRITTEN_FOLDER}/integrales.md'][0]['agent'] = 'inconnu'
        self.assertReports(self.journal_check(unknown), 'agents')

    def test_journal_of_a_missing_course(self):
        """Agents IA : le journal parle d'un cours qui n'existe plus."""
        def ghost(root, journal):
            journal['courses']['mathematiques/fil-9/disparu.md'] = journal['courses'][f'{WRITTEN_FOLDER}/integrales.md']
        self.assertOnly(self.journal_check(ghost), 'agents')

    def test_unreadable_journal(self):
        """Agents IA : journal des agents illisible (JSON cassé)."""
        repo = self.repo()
        (repo.root / cf.JOURNAL_FILE).parent.mkdir(parents=True, exist_ok=True)
        (repo.root / cf.JOURNAL_FILE).write_text('{ pas du json', encoding='utf-8')
        self.assertReports(repo.check(), 'agents')

    def test_folder_not_rewritten_needs_no_pass(self):
        """Agents IA : un dossier pas encore réécrit ne demande aucune passe de l'agent prof."""
        with mock.patch.object(cf, 'WRITING_FOLDERS', []), mock.patch.object(cf, 'DEMONSTRATION_FOLDERS', []):
            repo = FakeRepo()
            self.addCleanup(repo.close)
            self.assertOnly(repo.check())

    def test_registry_lists_the_checking_agent(self):
        """Agents IA : le registre nomme l'agent vérificateur (calcul littéral), ses 3 passes sur chaque calcul et les sources données par Timmy."""
        checker = cf.agent('verificateur')
        self.assertEqual(checker['passes'], 3)
        self.assertEqual(checker['folders_from'], 'writing')
        self.assertIn('prof', checker['amends'])
        for site in ('bibmath.net', 'mathformulas.in', 'mathreference.org', 'demonstrations-mathematiques.com', 'acadomia.fr'):
            self.assertTrue(any(site in source for source in checker['sources']), site)
        self.assertEqual(cf.check_registry(cf.REGISTRY), [])

    def test_writer_sources_asked_by_timmy(self):
        """Agents IA : l'agent rédacteur a aussi pour sources bibmath.net, demonstrations-mathematiques.com et la page Acadomia."""
        writer = cf.agent('redacteur')
        for site in ('bibmath.net', 'demonstrations-mathematiques.com', 'acadomia.fr'):
            self.assertTrue(any(site in source for source in writer['sources']), site)

    def test_missing_checking_pass(self):
        """Agents IA : cours qui n'a eu que 2 passes de l'agent vérificateur sur les 3 demandées."""
        def drop(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            journal['courses'][name] = journal['courses'][name][:-1]
        self.assertOnly(self.journal_check(drop), 'agents')

    def test_inactive_agent_needs_no_pass(self):
        """Agents IA : agent pas encore en service (« active » à false, l'agent vérificateur jusqu'à la fin de la réécriture) : aucune passe demandée."""
        def drop(root, journal):
            for name, entries in journal['courses'].items():
                journal['courses'][name] = [e for e in entries if e['agent'] != 'verificateur']
        with mock.patch.dict(cf.agent('verificateur'), active=False):
            self.assertOnly(self.journal_check(drop))
        self.assertOnly(self.journal_check(drop), 'agents')

    def test_correction_by_the_checking_agent(self):
        """Agents IA : cours corrigé par l'agent vérificateur après les passes du prof, puis repassé par lui : rien à signaler."""
        def correct(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            path = root / name
            path.write_text(path.read_text(encoding='utf-8') + '\n', encoding='utf-8')
            for entry in journal['courses'][name]:
                if entry['agent'] in ('verificateur', 'verificateur-python'):
                    entry['fingerprint'] = cf.fingerprint(path)
        self.assertOnly(self.journal_check(correct))

    def test_change_by_an_agent_that_does_not_amend(self):
        """Agents IA : cours changé après le prof par un agent qui n'a pas le droit de corriger ses cours : le prof doit repasser."""
        def change(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            path = root / name
            path.write_text(path.read_text(encoding='utf-8') + '\n', encoding='utf-8')
            for entry in journal['courses'][name]:
                if entry['agent'] == 'verificateur':
                    entry['fingerprint'] = cf.fingerprint(path)
        with mock.patch.dict(cf.agent('verificateur'), amends=[]):
            self.assertOnly(self.journal_check(change), 'agents')

    def test_reading_pass_between_agents(self):
        """Agents IA : une passe qui laisse le texte inchangé (l'agent des sources entre le prof et le humaniseur) ne demande pas au prof de repasser."""
        def amend(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            path = root / name
            path.write_text(path.read_text(encoding='utf-8') + '\n', encoding='utf-8')
            for entry in journal['courses'][name]:
                if entry['agent'] in ('humaniseur', 'verificateur', 'verificateur-python'):
                    entry['fingerprint'] = cf.fingerprint(path)
        self.assertOnly(self.journal_check(amend))

    def test_change_by_the_sources_agent(self):
        """Agents IA : cours changé par l'agent des sources, qui n'a pas le droit de corriger les cours du prof : le prof doit repasser."""
        def change(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            path = root / name
            path.write_text(path.read_text(encoding='utf-8') + '\n', encoding='utf-8')
            for entry in journal['courses'][name]:
                if entry['agent'] != 'prof':
                    entry['fingerprint'] = cf.fingerprint(path)
        self.assertOnly(self.journal_check(change), 'agents')

    def test_course_changed_after_the_checking_agent(self):
        """Agents IA : cours modifié après la dernière passe du vérificateur : il faut une nouvelle passe."""
        def edit(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            path = root / name
            path.write_text(path.read_text(encoding='utf-8') + '\n', encoding='utf-8')
            for entry in journal['courses'][name]:
                if entry['agent'] == 'prof':
                    entry['fingerprint'] = cf.fingerprint(path)
        self.assertOnly(self.journal_check(edit), 'agents')

    def test_record_a_pass(self):
        """Agents IA : l'outil agent_pass.py ajoute la passe suivante, avec l'agent, les constats et l'empreinte du cours."""
        import agent_pass
        repo = self.repo()
        journal = write_journal(repo.root, passes=2)
        name = f'{WRITTEN_FOLDER}/integrales.md'
        entry = agent_pass.record(repo.root, 'prof', name, 'Ton du BUT relu.', date='2026-12-07')
        journal = json.loads((repo.root / cf.JOURNAL_FILE).read_text(encoding='utf-8'))
        self.assertEqual(entry['pass'], 3)
        self.assertEqual(journal['courses'][name][-1], entry)
        self.assertEqual(entry['fingerprint'], cf.fingerprint(repo.root / name))
        self.assertEqual(entry['focus'], cf.agent('prof')['focus'][2])
        with self.assertRaises(ValueError):
            agent_pass.record(repo.root, 'inconnu', name, 'x')


    def test_parallel_passes_are_all_kept(self):
        """Agents IA : des passes enregistrées en même temps par plusieurs agents (sur des cours différents) sont toutes gardées dans le journal."""
        import agent_pass
        from concurrent.futures import ProcessPoolExecutor
        repo = self.repo()
        write_journal(repo.root, passes=0)
        name = f'{WRITTEN_FOLDER}/integrales.md'
        with ProcessPoolExecutor(max_workers=4) as pool:
            list(pool.map(agent_pass.record, [repo.root] * 8, ['prof'] * 8, [name] * 8, [f'Passe {i}.' for i in range(8)], ['2026-12-13'] * 8))
        journal = json.loads((repo.root / cf.JOURNAL_FILE).read_text(encoding='utf-8'))
        mine = [p for p in journal['courses'][name] if p['agent'] == 'prof']
        self.assertEqual(sorted(p['pass'] for p in mine), list(range(1, 9)))

class TestHumanizer(BaseTest):
    """The humanizer agent: AI tics and long sentences in its folders, its passes after the professor's, meaning kept."""

    def setUp(self):
        TestAgents.setUp(self)
        patcher = mock.patch.object(cf, 'HUMANIZER_FOLDERS', [WRITTEN_FOLDER])
        patcher.start()
        self.addCleanup(patcher.stop)

    def repo(self, chapter: str = WRITTEN_CHAPTER) -> FakeRepo:
        repo = FakeRepo(chapter)
        self.addCleanup(repo.close)
        for name in ('derivation.md', 'equations.md'):
            (repo.root / WRITTEN_FOLDER / name).write_text(WRITTEN_CHAPTER, encoding='utf-8')
        return repo

    def journal_check(self, change=None, chapter: str = WRITTEN_CHAPTER) -> cf.Report:
        repo = self.repo(chapter)
        journal = write_journal(repo.root)
        if change:
            change(repo.root, journal)
            (repo.root / cf.JOURNAL_FILE).write_text(json.dumps(journal, ensure_ascii=False), encoding='utf-8')
        return repo.check()

    def entries(self, journal: dict, agent: str) -> list[dict]:
        return [e for e in journal['courses'][f'{WRITTEN_FOLDER}/integrales.md'] if e['agent'] == agent]

    def test_humanized_model_reports_nothing(self):
        """Humaniseur : le chapitre modèle réécrit, humanisé avec ses 3 passes après celles du prof, ne déclenche rien."""
        self.assertOnly(self.journal_check())

    def test_registry_lists_the_humanizer(self):
        """Humaniseur : le registre nomme l'agent, sa fonction, ses sources (believemy, justdone…), ses 3 passes, sa langue, et le place après les agents prof et sources ; les vérificateurs peuvent corriger ses cours."""
        agent = cf.agent('humaniseur')
        self.assertEqual(agent['passes'], 3)
        self.assertTrue(any('believemy.com' in source for source in agent['sources']))
        self.assertTrue(any('justdone.com' in source for source in agent['sources']))
        self.assertEqual(agent['after'], ['prof', 'sources'])
        self.assertEqual(agent['amends'], ['prof', 'sources'])
        self.assertTrue(agent['keeps_invariants'])
        self.assertEqual(agent['languages'], ['fr'])
        self.assertEqual((agent['distribution']['model'], agent['nationality']), ('Claude Opus 5.5', 'États-Unis'))
        for checker in ('verificateur', 'verificateur-python'):
            self.assertIn('humaniseur', cf.agent(checker)['amends'])
        self.assertEqual(cf.check_registry(cf.REGISTRY), [])

    def test_tic_in_a_humanized_folder(self):
        """Humaniseur : une formule creuse d'IA dans un cours humanisé est une erreur « tic-ia »."""
        chapter = WRITTEN_CHAPTER.replace('On découpe l\'aire en rectangles fins.', 'Il est important de noter que l\'on découpe l\'aire en rectangles fins.', 1)
        self.assertOnly(self.journal_check(chapter=chapter), 'tic-ia')

    def test_tic_outside_the_humanized_folders(self):
        """Humaniseur : un dossier pas encore humanisé n'est pas contrôlé sur les tics."""
        chapter = WRITTEN_CHAPTER.replace('On découpe l\'aire en rectangles fins.', 'Il est important de noter que l\'on découpe l\'aire en rectangles fins.', 1)
        with mock.patch.object(cf, 'HUMANIZER_FOLDERS', []):
            self.assertOnly(self.journal_check(chapter=chapter))

    def test_long_sentence_in_a_humanized_folder(self):
        """Humaniseur : une phrase de plus de 30 mots dans un cours humanisé est une erreur « phrase-longue »."""
        sentence = 'On ' + ' '.join(['calcule'] * 31) + '.\n\n'
        self.assertOnly(self.journal_check(chapter=WRITTEN_CHAPTER.replace('On découpe l\'aire en rectangles fins.', sentence + 'On découpe l\'aire en rectangles fins.', 1)), 'phrase-longue')

    def test_missing_humanizer_passes(self):
        """Humaniseur : un cours de ses dossiers sans ses 3 passes est une erreur « agents »."""
        def drop(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            journal['courses'][name] = [e for e in journal['courses'][name] if not (e['agent'] == 'humaniseur' and e['pass'] == 3)]
        self.assertOnly(self.journal_check(drop), 'agents')

    def test_humanizer_before_the_professor(self):
        """Humaniseur : ses passes doivent venir après toutes celles de l'agent prof (ordre du registre, « after »)."""
        def swap(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            entries = journal['courses'][name]
            journal['courses'][name] = entries[:1] + [e for e in entries if e['agent'] == 'humaniseur'] + [e for e in entries[1:] if e['agent'] != 'humaniseur']
        self.assertOnly(self.journal_check(swap), 'agents')

    def test_humanizer_changed_the_meaning(self):
        """Humaniseur : une passe dont l'empreinte des invariants (formules, nombres, code, liens, titres) diffère de la passe précédente est une erreur « sens-modifie »."""
        def alter(root, journal):
            self.entries(journal, 'humaniseur')[0]['invariants'] = 'a' * cf.FINGERPRINT_LENGTH
            for entry in self.entries(journal, 'humaniseur')[1:] + self.entries(journal, 'verificateur'):
                entry['invariants'] = 'a' * cf.FINGERPRINT_LENGTH
        self.assertOnly(self.journal_check(alter), 'sens-modifie')

    def test_humanizer_pass_without_invariants(self):
        """Humaniseur : une passe sans empreinte des invariants, ou sans passe précédente qui en ait une, est une erreur « sens-modifie »."""
        def strip(root, journal):
            for entry in journal['courses'][f'{WRITTEN_FOLDER}/integrales.md']:
                entry.pop('invariants')
        self.assertOnly(self.journal_check(strip), 'sens-modifie')

    def test_first_entry_of_an_older_series(self):
        """Humaniseur : une passe placée tout au début du journal, sans rien avant elle, ne compte plus quand une série complète a suivi."""
        def prepend(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            entries = journal['courses'][name]
            oldest = {**self.entries(journal, 'humaniseur')[0], 'pass': 1, 'invariants': entries[0]['invariants']}
            for entry in self.entries(journal, 'humaniseur'):
                entry['pass'] += 1
            journal['courses'][name] = [oldest] + entries
        self.assertOnly(self.journal_check(prepend))

    def test_humanizer_amends_the_professor(self):
        """Humaniseur : il corrige le texte après les passes du prof sans que le prof doive repasser ; les vérificateurs corrigent après lui sans qu'il repasse."""
        def humanize(root, journal):
            path = root / WRITTEN_FOLDER / 'integrales.md'
            path.write_text(path.read_text(encoding='utf-8').replace('On découpe l\'aire', 'Un mot de plus. On découpe l\'aire', 1), encoding='utf-8')
            for entry in self.entries(journal, 'humaniseur'):
                entry['fingerprint'] = cf.fingerprint(path)
            path.write_text(path.read_text(encoding='utf-8').replace('Un mot de plus.', 'Un mot.', 1), encoding='utf-8')
            for entry in self.entries(journal, 'verificateur') + self.entries(journal, 'verificateur-python'):
                entry['fingerprint'] = cf.fingerprint(path)
        self.assertOnly(self.journal_check(humanize))

    def test_record_keeps_invariants(self):
        """Humaniseur : agent_pass.py enregistre l'empreinte des invariants à chaque passe et la retrouve, pour une passe ancienne, dans la version du cours enregistrée par git."""
        import subprocess

        import agent_pass
        repo = self.repo()
        name = f'{WRITTEN_FOLDER}/integrales.md'
        path = repo.root / name
        old = [{'agent': 'prof', 'pass': n, 'date': '2026-12-06', 'findings': 'Relu.', 'fingerprint': cf.fingerprint(path)} for n in (1, 2, 3)]
        (repo.root / cf.JOURNAL_FILE).parent.mkdir(parents=True, exist_ok=True)
        (repo.root / cf.JOURNAL_FILE).write_text(json.dumps({'courses': {name: old}}), encoding='utf-8')
        for command in (['init', '-q'], ['add', '-A'], ['-c', 'user.name=T', '-c', 'user.email=t@t', 'commit', '-qm', 'docs: cours']):
            subprocess.run(['git', *command], cwd=repo.root, check=True)
        before = hz.invariants_fingerprint(path.read_text(encoding='utf-8'))
        path.write_text(path.read_text(encoding='utf-8').replace('On découpe l\'aire', 'Un mot. On découpe l\'aire', 1), encoding='utf-8')
        entry = agent_pass.record(repo.root, 'humaniseur', name, 'Tics retirés.', date='2026-12-07')
        journal = json.loads((repo.root / cf.JOURNAL_FILE).read_text(encoding='utf-8'))
        self.assertEqual(entry['invariants'], before)
        self.assertEqual(journal['courses'][name][2]['invariants'], before)
        self.assertEqual(entry['focus'], cf.agent('humaniseur')['focus'][0])


class TestFrenchText(BaseTest):
    """The French text agent: professional French in its folders, its passes after the humanizer's, meaning kept."""

    def setUp(self):
        TestAgents.setUp(self)
        for name in ('HUMANIZER_FOLDERS', 'FRENCH_TEXT_FOLDERS'):
            patcher = mock.patch.object(cf, name, [WRITTEN_FOLDER])
            patcher.start()
            self.addCleanup(patcher.stop)

    journal_check = TestHumanizer.journal_check
    repo = TestHumanizer.repo
    entries = TestHumanizer.entries

    def test_proofread_model_reports_nothing(self):
        """Texte français : le chapitre modèle, relu avec ses 3 passes après celles du prof et du humaniseur, ne déclenche rien."""
        self.assertOnly(self.journal_check())

    def test_registry_lists_the_french_text_agent(self):
        """Texte français : le registre nomme l'agent, ses sources (CNRTL, Robert, Larousse, CECRL, ANLCI), ses 3 passes, ses deux profils, et le place après le prof, l'agent des sources et le humaniseur ; les vérificateurs peuvent corriger ses cours."""
        agent = cf.agent('texte-fr')
        self.assertEqual(agent['passes'], 3)
        for site in ('cnrtl.fr', 'lerobert.com', 'larousse.fr', 'rm.coe.int', 'illettrisme.org'):
            with self.subTest(source=site):
                self.assertTrue(any(site in source for source in agent['sources']))
        self.assertEqual(agent['after'], ['prof', 'sources', 'humaniseur'])
        self.assertEqual(agent['amends'], ['prof', 'sources', 'humaniseur'])
        self.assertTrue(agent['keeps_invariants'])
        self.assertEqual(agent['profiles'], ['standard', 'accessible'])
        for checker in ('verificateur', 'verificateur-python'):
            self.assertIn('texte-fr', cf.agent(checker)['amends'])
            self.assertIn('texte-fr', cf.agent(checker)['after'])
        self.assertEqual(cf.check_registry(cf.REGISTRY), [])

    def test_spelling_mistake_in_a_proofread_folder(self):
        """Texte français : une faute d'usage (« quelque soit ») dans un cours relu est une erreur « orthographe »."""
        chapter = WRITTEN_CHAPTER.replace("On découpe l'aire en rectangles fins.", "Quelque soit la fonction, on découpe l'aire en rectangles fins.", 1)
        self.assertOnly(self.journal_check(chapter=chapter), 'orthographe')

    def test_typography_in_a_proofread_folder(self):
        """Texte français : des guillemets droits dans un cours relu sont une erreur « typo-guillemets »."""
        chapter = WRITTEN_CHAPTER.replace("On découpe l'aire en rectangles fins.", 'On découpe l\'aire en "rectangles" fins.', 1)
        self.assertOnly(self.journal_check(chapter=chapter), 'typo-guillemets')

    def test_mistake_outside_the_proofread_folders(self):
        """Texte français : un dossier pas encore relu par l'agent n'est pas contrôlé."""
        chapter = WRITTEN_CHAPTER.replace("On découpe l'aire en rectangles fins.", "Quelque soit la fonction, on découpe l'aire en rectangles fins.", 1)
        with mock.patch.object(cf, 'FRENCH_TEXT_FOLDERS', []):
            self.assertOnly(self.journal_check(chapter=chapter))

    def test_missing_french_text_passes(self):
        """Texte français : un cours de ses dossiers sans ses 3 passes est une erreur « agents »."""
        def drop(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            journal['courses'][name] = [e for e in journal['courses'][name] if not (e['agent'] == 'texte-fr' and e['pass'] == 3)]
        self.assertOnly(self.journal_check(drop), 'agents')

    def late_proofreading(self, journal: dict, new_series: bool) -> None:
        """Adds a 4th French text pass after the checkers' passes, then, when asked, a new full series of each checker."""
        name = f'{WRITTEN_FOLDER}/integrales.md'
        entries = journal['courses'][name]
        last = dict(self.entries(journal, 'texte-fr')[-1], **{'pass': 4})
        entries.append(last)
        if new_series:
            for checker in ('verificateur', 'verificateur-python'):
                done = self.entries(journal, checker)
                entries.extend(dict(e, **{'pass': len(done) + i + 1}) for i, e in enumerate(done))

    def test_checkers_new_series_after_a_late_proofreading(self):
        """Agents IA : après une passe tardive du texte français, une nouvelle série complète des vérificateurs suffit ; leur ancienne série, plus ancienne, ne compte plus pour l'ordre."""
        self.assertOnly(self.journal_check(lambda root, journal: self.late_proofreading(journal, new_series=True)))

    def test_late_proofreading_without_new_checkers_series(self):
        """Agents IA : une passe du texte français après la dernière série des vérificateurs, sans nouvelle série, est une erreur « agents »."""
        self.assertOnly(self.journal_check(lambda root, journal: self.late_proofreading(journal, new_series=False)), 'agents')

    def test_french_text_before_the_humanizer(self):
        """Texte français : ses passes doivent venir après toutes celles du humaniseur (ordre du registre, « after »)."""
        def swap(root, journal):
            name = f'{WRITTEN_FOLDER}/integrales.md'
            entries = journal['courses'][name]
            mine = [e for e in entries if e['agent'] == 'texte-fr']
            others = [e for e in entries if e['agent'] != 'texte-fr']
            journal['courses'][name] = others[:3] + mine + others[3:]
        self.assertOnly(self.journal_check(swap), 'agents')

    def test_french_text_changed_the_meaning(self):
        """Texte français : une passe dont l'empreinte des invariants (formules, nombres, code, liens, titres) diffère de la passe précédente est une erreur « sens-modifie »."""
        def alter(root, journal):
            for entry in self.entries(journal, 'texte-fr') + self.entries(journal, 'verificateur'):
                entry['invariants'] = 'a' * cf.FINGERPRINT_LENGTH
        self.assertOnly(self.journal_check(alter), 'sens-modifie')


class TestEasyRead(BaseTest):
    """Easy-to-read blocks (« ::: facile ») for readers recognised by the MDPH, in every course."""

    def chapter(self, block: str) -> cf.Report:
        return self.check(self.replace_in_model("On découpe l'aire en rectangles fins.", "On découpe l'aire en rectangles fins.\n\n" + block))

    def test_easy_block_in_a_course(self):
        """Texte facile : un bloc « ::: facile » écrit au niveau A2 dans un cours ne déclenche rien, et n'est pas pris pour une démonstration."""
        self.assertOnly(self.chapter('::: facile\nOn coupe l\'aire en bandes fines.\n:::\n'))

    def test_hard_easy_block_in_a_course(self):
        """Texte facile : une phrase de plus de 15 mots dans un bloc « ::: facile » est une erreur « facile-phrase », dans n'importe quel cours."""
        sentence = 'On coupe ' + ' '.join(['aire'] * 16) + '.'
        self.assertOnly(self.chapter(f'::: facile\n{sentence}\n:::\n'), 'facile-phrase')

    def test_unclosed_easy_block(self):
        """Texte facile : un bloc « ::: facile » jamais refermé est une erreur « facile-bloc »."""
        self.assertOnly(self.chapter('::: facile\nOn coupe l\'aire en bandes fines.\n'), 'facile-bloc')

class TestLevelText(BaseTest):
    """Text adapted to the reading level (« ::: niveau <classe> »), in every course."""

    def chapter(self, block: str) -> cf.Report:
        return self.check(self.replace_in_model("On découpe l'aire en rectangles fins.", "On découpe l'aire en rectangles fins.\n\n" + block))

    def test_passage_for_two_years(self):
        """Texte par niveau : une zone repérée, écrite pour la première et pour le BAC+1 dans un cours de BAC+1, ne déclenche rien."""
        self.assertOnly(self.chapter("<!-- zone-niveau aire : Première → BAC+1 -->\n::: niveau Première\nOn coupe l\'aire en bandes.\n:::\n\n::: niveau BAC+1\nOn subdivise l\'intervalle.\n:::\n"))

    def test_zone_without_marker(self):
        """Texte par niveau : une zone sans repère caché « <!-- zone-niveau … --> » est une erreur « niveau-repere »."""
        self.assertOnly(self.chapter('::: niveau Première\nOn coupe.\n:::\n\n::: niveau BAC+1\nOn subdivise.\n:::\n'), 'niveau-repere')

    def test_variant_too_young(self):
        """Texte par niveau : une variante plus de deux classes avant celle du cours (3e dans un cours de BAC+1) est une erreur « niveau-plage »."""
        self.assertOnly(self.chapter('<!-- zone-niveau aire : 3ème → BAC+1 -->\n::: niveau 3ème\nOn coupe.\n:::\n\n::: niveau BAC+1\nOn subdivise.\n:::\n'), 'niveau-plage')

    def test_passage_for_one_year(self):
        """Texte par niveau : un passage écrit pour une seule classe est une erreur « niveau-seul »."""
        self.assertOnly(self.chapter('<!-- zone-niveau aire : BAC+1 → BAC+1 -->\n::: niveau BAC+1\nOn coupe l\'aire en bandes.\n:::\n'), 'niveau-seul')

    def test_unknown_year(self):
        """Texte par niveau : une classe absente de l'échelle de index.md est une erreur « niveau-classe »."""
        self.assertOnly(self.chapter('<!-- zone-niveau aire : Première → BTS -->\n::: niveau Première\nOn coupe.\n:::\n\n::: niveau BTS\nOn subdivise.\n:::\n'), 'niveau-classe', 'niveau-cours')

    def test_no_variant_for_the_course_year(self):
        """Texte par niveau : sans variante pour la classe du cours, erreur « niveau-cours »."""
        self.assertOnly(self.chapter('<!-- zone-niveau aire : Première → Terminale -->\n::: niveau Première\nOn coupe.\n:::\n\n::: niveau Terminale\nOn subdivise.\n:::\n'), 'niveau-cours')

    def test_unclosed_block(self):
        """Texte par niveau : un bloc « ::: niveau » jamais refermé est une erreur « niveau-bloc »."""
        self.assertReports(self.chapter('<!-- zone-niveau aire : Première → BAC+1 -->\n::: niveau Première\nOn coupe.\n'), 'niveau-bloc')


class TestReport(BaseTest):
    def test_json_and_github_summary(self):
        """JSON et résumé GitHub."""
        repo = FakeRepo(self.replace_in_model('# Pièges classiques', '# Pièges'))
        self.addCleanup(repo.close)
        output = repo.root / 'rapport.json'
        summary = repo.root / 'resume.md'
        import json
        import os
        old = os.environ.get('GITHUB_STEP_SUMMARY')
        os.environ['GITHUB_STEP_SUMMARY'] = str(summary)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(cf.main([str(repo.root), '--json', str(output)]), 1)
        finally:
            if old is None:
                del os.environ['GITHUB_STEP_SUMMARY']
            else:
                os.environ['GITHUB_STEP_SUMMARY'] = old
        problems = json.loads(output.read_text(encoding='utf-8'))
        self.assertIn('maths-sections', [p['code'] for p in problems])
        self.assertIn('## Mise en forme des cours', summary.read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()


# --- Result explanations: formal and airy, never a block of text --------------

EXPLAINED_MEANING = (
    '**Ce que cela représente.**\n\n'
    '- **Données.** La parabole $y = x^2$ sur $[0 \\,; 2]$.\n'
    '- **Méthode.** On additionne des bandes de largeur $\\mathrm{d}x$ : $\\mathcal{A} = \\int_0^2 x^2 \\,\\mathrm{d}x$.\n'
    '- **Résultat.** $\\mathcal{A} = 8/3 \\approx 2{,}67$.\n'
    '- **Interprétation.** L\'intégrale est l\'aire sous la courbe.'
)


def explained_graph(reading: str) -> str:
    """An « on the graph » reading written as a short labelled list."""
    return (
        '**Sur le graphe.**\n\n'
        f'- **Aire grise.** {reading}\n'
        '- **Interprétation.** Le calcul et le dessin donnent le même nombre.'
    )


def explained_model() -> str:
    """The rewritten model chapter whose explanations are labelled lists."""
    chapter = WRITTEN_CHAPTER.replace("**Ce que cela représente.** L'aire sous la parabole.", EXPLAINED_MEANING, 1)
    for reading in ("L'aire grise vaut 2,67.", 'Le triangle a pour aire 1/2.', "L'aire vaut 9.", "L'aire vaut 9."):
        chapter = chapter.replace(f'**Sur le graphe.** {reading}', explained_graph(reading), 1)
    return chapter


EXPLAINED_CHAPTER = explained_model()


class TestExplanations(BaseTest):
    """Explications de résultat : marqueur seul, liste d'étiquettes en gras, puces et paragraphes courts."""

    setUp = TestWritingGuide.setUp

    def check(self, chapter: str = EXPLAINED_CHAPTER, svg: str = MODEL_SVG, it: str = IT_COURSE, glossary: str = GLOSSARY, careers: str = CAREERS) -> cf.Report:
        with mock.patch.object(cf, 'EXPLANATION_FOLDERS', [WRITTEN_FOLDER]):
            repo = FakeRepo(chapter, svg, it, glossary, careers)
            self.addCleanup(repo.close)
            for name in ('derivation.md', 'equations.md'):
                (repo.root / WRITTEN_FOLDER / name).write_text(EXPLAINED_CHAPTER, encoding='utf-8')
            write_journal(repo.root)
            return repo.check()

    def replace(self, old: str, new: str) -> str:
        self.assertIn(old, EXPLAINED_CHAPTER, 'le modèle doit contenir le texte à remplacer')
        return EXPLAINED_CHAPTER.replace(old, new, 1)

    def test_explained_model_reports_nothing(self):
        """Explications : le modèle aux explications en listes étiquetées ne déclenche rien."""
        self.assertOnly(self.check())

    def test_folder_not_enrolled_keeps_paragraphs(self):
        """Explications : un dossier non inscrit garde ses paragraphes « Ce que cela représente. »."""
        with mock.patch.object(cf, 'EXPLANATION_FOLDERS', []):
            repo = FakeRepo(WRITTEN_CHAPTER)
            self.addCleanup(repo.close)
            for name in ('derivation.md', 'equations.md'):
                (repo.root / WRITTEN_FOLDER / name).write_text(WRITTEN_CHAPTER, encoding='utf-8')
            write_journal(repo.root)
            self.assertOnly(repo.check())

    def test_text_after_marker(self):
        """Explications : du texte sur la ligne du marqueur (paragraphe en bloc)."""
        self.assertOnly(self.check(WRITTEN_CHAPTER), 'explication')

    def test_variant_marker(self):
        """Explications : marqueur écrit autrement (« **Sur le graphe** (dessin 3). »)."""
        self.assertOnly(self.check(self.replace('**Sur le graphe.**\n\n- **Aire grise.** Le triangle', '**Sur le graphe** (dessin 3).\n\n- **Aire grise.** Le triangle')), 'explication')

    def test_item_without_label(self):
        """Explications : puce sans étiquette en gras finie par un point."""
        self.assertOnly(self.check(self.replace('- **Méthode.** On additionne', '- On additionne')), 'explication')

    def test_missing_required_label(self):
        """Explications : « Ce que cela représente » sans puce « Interprétation »."""
        self.assertOnly(self.check(self.replace("\n- **Interprétation.** L'intégrale est l'aire sous la courbe.", '')), 'explication')

    def test_labels_out_of_order(self):
        """Explications : « Résultat » avant « Méthode »."""
        swapped = self.replace(
            "- **Méthode.** On additionne des bandes de largeur $\\mathrm{d}x$ : $\\mathcal{A} = \\int_0^2 x^2 \\,\\mathrm{d}x$.\n- **Résultat.** $\\mathcal{A} = 8/3 \\approx 2{,}67$.",
            "- **Résultat.** $\\mathcal{A} = 8/3 \\approx 2{,}67$.\n- **Méthode.** On additionne des bandes de largeur $\\mathrm{d}x$ : $\\mathcal{A} = \\int_0^2 x^2 \\,\\mathrm{d}x$.",
        )
        self.assertOnly(self.check(swapped), 'explication')

    def test_graph_reading_without_interpretation(self):
        """Explications : lecture du graphe dont la dernière puce n'est pas « Interprétation »."""
        self.assertOnly(self.check(self.replace('- **Aire grise.** Le triangle a pour aire 1/2.\n- **Interprétation.** Le calcul et le dessin donnent le même nombre.', '- **Aire grise.** Le triangle a pour aire 1/2.')), 'explication')

    def test_long_item(self):
        """Explications : puce de plus de mots que la limite de format-rules.json."""
        long = ' '.join(['mot'] * (cf.EXPLANATION['item_max_words'] + 1))
        self.assertOnly(self.check(self.replace('- **Résultat.** $', f'- **Résultat.** {long} $')), 'explication')

    def test_long_paragraph(self):
        """Explications : paragraphe de prose plus long que la limite de format-rules.json."""
        long = ' '.join(['mot'] * (cf.EXPLANATION['paragraph_max_words'] + 1))
        self.assertOnly(self.check(self.replace('Mettez en pratique.', f'{long}. Mettez en pratique.')), 'paragraphe-long')

    def test_heading_ends_the_list(self):
        """Explications : un titre « # … » ferme la liste ; les puces de « Ce qu'il faut retenir » ne sont pas lues comme étiquettes."""
        self.assertOnly(self.check(self.replace("\n\n**On calcule une masse par une aire.**\n\n# Ce qu'il faut retenir", "\n\n# Ce qu'il faut retenir")))

    def test_formula_counts_as_one_word(self):
        """Explications : une formule $…$ compte pour un seul mot."""
        formula = '$' + ' + '.join(['x'] * 40) + '$'
        words = ' '.join(['mot'] * (cf.EXPLANATION['paragraph_max_words'] - 15))
        self.assertOnly(self.check(self.replace('Mettez en pratique.', f'{words} {formula}. Mettez en pratique.')))


class TestLiteralCalculation(BaseTest):
    """Calcul littéral : « Méthode » et « Résultat » s'écrivent avec les symboles, pas en phrases."""

    setUp = TestWritingGuide.setUp
    check = TestExplanations.check
    replace = TestExplanations.replace

    def test_result_in_words(self):
        """Calcul littéral : un « Résultat » écrit en mots (« l'aire vaut environ 2,67 »)."""
        self.assertOnly(self.check(self.replace('- **Résultat.** $\\mathcal{A} = 8/3 \\approx 2{,}67$.', "- **Résultat.** L'aire vaut environ 2,67.")), 'calcul-litteral')

    def test_method_in_words(self):
        """Calcul littéral : une « Méthode » racontée sans formule."""
        self.assertOnly(self.check(self.replace(' : $\\mathcal{A} = \\int_0^2 x^2 \\,\\mathrm{d}x$.\n', '.\n')), 'calcul-litteral')

    def test_symbol_without_relation(self):
        """Calcul littéral : un symbole seul ($Q_1$ est la 3e valeur) n'est pas un calcul."""
        self.assertOnly(self.check(self.replace('- **Résultat.** $\\mathcal{A} = 8/3 \\approx 2{,}67$.', '- **Résultat.** $\\mathcal{A}$ est proche de 2,67.')), 'calcul-litteral')

    def test_display_formula_under_item(self):
        """Calcul littéral : une formule centrée $$…$$ placée sous la puce compte."""
        display = "- **Résultat.** L'aire vaut :\n\n  $$\\mathcal{A} = \\frac{8}{3} \\approx 2{,}67$$\n\n"
        self.assertOnly(self.check(self.replace('- **Résultat.** $\\mathcal{A} = 8/3 \\approx 2{,}67$.\n', display)))


class TestJustifiedSteps(BaseTest):
    """Étapes justifiées : dans une démonstration, une transformation par ligne, chacune annoncée par une courte phrase."""

    setUp = TestWritingGuide.setUp
    check = TestExplanations.check
    replace = TestExplanations.replace
    STEP = "**Raisonnement.** Démonstration directe : des données à la valeur cherchée.\n\n$$I = 9$$"

    def test_justified_steps_pass(self):
        """Étapes justifiées : deux formules séparées par une phrase qui dit ce que l'on fait ne déclenchent rien."""
        steps = "**Raisonnement.** Démonstration directe : des données à la valeur cherchée.\n\n$$I = \\int_0^3 x^2 \\,\\mathrm{d}x$$\n\nUne primitive de $x^2$ est $x^3/3$, donc :\n\n$$I = 9$$"
        self.assertOnly(self.check(self.replace(self.STEP, steps)))

    def test_implication_skips_steps(self):
        """Étapes justifiées : une flèche « ⟹ » entre deux relations saute les étapes du calcul."""
        jump = "**Raisonnement.** Démonstration directe : des données à la valeur cherchée.\n\n$$3I = 27 \\Longrightarrow I = 9$$"
        self.assertOnly(self.check(self.replace(self.STEP, jump)), 'etape-justifiee')

    def test_stacked_formulas_without_sentence(self):
        """Étapes justifiées : deux formules empilées sans phrase entre elles."""
        stacked = "**Raisonnement.** Démonstration directe : des données à la valeur cherchée.\n\n$$I = \\frac{27}{3}$$\n\n$$I = 9$$"
        self.assertOnly(self.check(self.replace(self.STEP, stacked)), 'etape-justifiee')

    def test_outside_demonstration_is_free(self):
        """Étapes justifiées : hors démonstration (formules du cours), deux formules peuvent se suivre."""
        stacked = "$$m = 7{,}85 \\times 9 = 70{,}65$$\n\n$$m \\approx 70{,}7$$"
        self.assertOnly(self.check(self.replace("$$m = 7{,}85 \\times 9 = 70{,}65$$", stacked)))


# --- Demonstrations on functions, step by step (règle de Timmy, 2026-12-06) ----

FUNCTION_STEPS = (
    ':::: calcul Primitive et bornes\n\n'
    '- [3] Une primitive de $x \\mapsto x^2$ est $F(x) = \\dfrac{x^3}{3}$.\n'
    '- [4] On vérifie en dérivant : $F\'(x) = \\dfrac{3x^2}{3} = x^2$.\n'
    '- [1] Résultat : $I = F(3) - F(0) = 9$.\n\n'
    '::::\n\n'
)
CONCLUSION_OF_NINE = '**Conclusion.** $I = 9$.'


class TestFunctionDemonstrations(BaseTest):
    """Démonstrations sur une fonction : chacune détaillée pas à pas, dans un bloc « :::: calcul » qui a ses étapes [3] et [4]."""

    def setUp(self):
        TestWritingGuide.setUp(self)
        patcher = mock.patch.object(cf, 'FUNCTION_DEMONSTRATION_FOLDERS', [WRITTEN_FOLDER])
        patcher.start()
        self.addCleanup(patcher.stop)

    def check(self, chapter: str) -> cf.Report:
        """The chapter and its two neighbours, all written the same way."""
        repo = FakeRepo(chapter, MODEL_SVG, IT_COURSE, GLOSSARY, CAREERS)
        self.addCleanup(repo.close)
        for name in ('derivation.md', 'equations.md'):
            (repo.root / WRITTEN_FOLDER / name).write_text(chapter, encoding='utf-8')
        write_journal(repo.root)
        return repo.check()

    def detailed(self) -> str:
        """The rewritten model, every demonstration on a function detailed in a calculation block."""
        chapter = WRITTEN_CHAPTER.replace('**Conclusion.** $I = \\frac{1}{2}$.', FUNCTION_STEPS.replace('9', '\\frac{1}{2}').replace('x^3}{3}', 'x^2}{2}').replace('3x^2}{3} = x^2', '2x}{2} = x').replace('x^2$ est', 'x$ est') + '**Conclusion.** $I = \\frac{1}{2}$.')
        return chapter.replace(CONCLUSION_OF_NINE, FUNCTION_STEPS + CONCLUSION_OF_NINE)

    def test_detailed_demonstrations_pass(self):
        """Démonstrations sur une fonction : un calcul détaillé aux niveaux [3] et [4] dans chacune ne déclenche rien."""
        self.assertOnly(self.check(self.detailed()))

    def test_function_demonstration_without_calculation(self):
        """Démonstrations sur une fonction : une démonstration qui parle d'une fonction sans bloc « :::: calcul »."""
        self.assertIn('demo-fonction', codes(self.check(WRITTEN_CHAPTER)))

    def test_calculation_without_detailed_level(self):
        """Démonstrations sur une fonction : un calcul sans étape [3] (Détaillé) ne suffit pas."""
        chapter = self.detailed().replace('- [3] Une primitive', '- [2] Une primitive')
        self.assertIn('demo-fonction', codes(self.check(chapter)))

    def test_demonstration_without_function_is_free(self):
        """Démonstrations sur une fonction : une démonstration sans fonction (dénombrement, géométrie) n'a pas besoin de calcul détaillé."""
        chapter = WRITTEN_CHAPTER.replace("La fonction et les bornes de l'énoncé.", "Les valeurs de l'énoncé.")
        self.assertOnly(self.check(chapter))

    def test_folder_not_enrolled_is_free(self):
        """Démonstrations sur une fonction : un fil pas encore repris n'est pas bloqué."""
        with mock.patch.object(cf, 'FUNCTION_DEMONSTRATION_FOLDERS', []):
            self.assertNotIn('demo-fonction', codes(self.check(WRITTEN_CHAPTER)))

    def test_listing_names_the_courses_to_rework(self):
        """Démonstrations sur une fonction : la liste des cours à reprendre donne le cours et le nombre de démonstrations à détailler."""
        import function_demonstrations as fd
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'a.md').write_text(WRITTEN_CHAPTER, encoding='utf-8')
            (root / 'b.md').write_text(self.detailed(), encoding='utf-8')
            listing = fd.courses_to_rework(root, ['.'])
        self.assertEqual([(course.name, len(course.lines)) for course in listing], [('a.md', 3)])


# --- Demonstrations of the formulas, from official or university sources ------------


FORMULA_PROOF = """
::: demonstration L'intégrale de x²

**Données.** La fonction $x \\mapsto x^2$ sur $[0 \\,; 1]$.

**Étape 1.** $\\frac{x^3}{3}$ est une primitive de $x^2$.

**Conclusion.** L'intégrale vaut $\\frac{1}{3}$.

**Source.** [J.-C. Breton, Intégrale de Riemann, université de Rennes 1](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf)

:::
"""
PROVED_MARK = '**Ce que cela représente.** L\'aire sous la parabole.'
COURSE_NAME = 'mathematiques/fil-1-linearite/integrales.md'


class TestFormulaProofs(BaseTest):
    """Démonstrations des formules : dépliables, une par formule, tirées d'une source officielle ou universitaire."""

    def enrolled(self, chapter: str) -> cf.Report:
        with mock.patch.object(cf, 'FORMULA_PROOF_FOLDERS', [COURSE_NAME]):
            return self.check(chapter)

    def proved(self, source_line: str | None = None) -> str:
        proof = FORMULA_PROOF if source_line is None else FORMULA_PROOF.replace(next(line for line in FORMULA_PROOF.split('\n') if line.startswith('**Source.**')), source_line)
        return self.replace_in_model(PROVED_MARK, PROVED_MARK + '\n' + proof)

    def test_proved_formula_passes(self):
        """Démonstrations des formules : une formule démontrée, avec une source universitaire, ne déclenche rien."""
        self.assertOnly(self.enrolled(self.proved()))

    def test_formula_without_proof(self):
        """Démonstrations des formules : dans un cours inscrit, une formule sans démonstration dépliable est signalée."""
        self.assertReports(self.enrolled(MODEL_CHAPTER), 'preuve-formule')

    def test_proof_without_source(self):
        """Démonstrations des formules : une démonstration sans ligne « **Source.** » est signalée."""
        self.assertReports(self.enrolled(self.proved('')), 'source-demonstration')

    def test_complement_alone_is_not_enough(self):
        """Démonstrations des formules : un site pédagogique seul (bibmath) ne suffit pas comme source."""
        chapter = self.proved('**Source.** [Bibm@th](https://www.bibmath.net/ressources/index.php)')
        self.assertReports(self.enrolled(chapter), 'source-demonstration')

    def test_unknown_source_anywhere(self):
        """Démonstrations des formules : une source inconnue est signalée dans tout cours, même non inscrit."""
        chapter = self.proved('**Source.** [Un blog](https://blog.example.com/integrale)')
        self.assertReports(self.check(chapter), 'source-demonstration')

    def test_exercise_demonstration_needs_no_source(self):
        """Démonstrations des formules : la démonstration d'un exercice (hors « Les formules ») n'a pas à citer de source."""
        exercise = FORMULA_PROOF.replace(next(line for line in FORMULA_PROOF.split('\n') if line.startswith('**Source.**')), '')
        chapter = self.proved().replace('# Le lien dans le fil rouge\n', '# Le lien dans le fil rouge\n' + exercise, 1)
        self.assertOnly(self.enrolled(chapter))

    def test_conclusion_stops_before_the_source(self):
        """Démonstrations des formules : la conclusion lue pour la vérification Python s'arrête avant la ligne « **Source.** »."""
        course = cf.Course(Path('x.md'), 'x.md', {}, 1, [], list(enumerate(FORMULA_PROOF.split('\n'), start=2)), [])
        conclusion = cf.last_conclusion(course, 0, 100)
        self.assertTrue(conclusion.startswith('**Conclusion.**'))
        self.assertNotIn('Breton', conclusion)

    def test_course_not_enrolled_is_free(self):
        """Démonstrations des formules : un cours pas encore inscrit n'est pas bloqué faute de démonstration."""
        self.assertNotIn('preuve-formule', codes(self.check(MODEL_CHAPTER)))


# --- Drawings agent (lecture des schémas par image) ------------------------------


class TestFigureAgent(BaseTest):
    """Agent schémas : chaque dessin des cours de maths (statistiques comprises) et de physique lu comme une image."""

    def setUp(self):
        super().setUp()
        patcher = mock.patch.object(cf, 'FIGURE_FOLDERS', ['mathematiques'])
        patcher.start()
        self.addCleanup(patcher.stop)

    def repo(self, svg: str = MODEL_SVG) -> FakeRepo:
        repo = FakeRepo(svg=svg)
        self.addCleanup(repo.close)
        return repo

    def record_all(self, repo: FakeRepo) -> None:
        import agent_pass
        for name in ('integrales.md', 'derivation.md', 'equations.md'):
            agent_pass.record(repo.root, 'schemas', f'mathematiques/fil-1-linearite/{name}', 'Dessins rendus et lus : étiquettes, valeurs et cadres conformes au texte.')

    def without_agent(self):
        patcher = mock.patch.dict(cf.agent('schemas'), active=False)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_registry_lists_the_drawings_agent(self):
        """Agent schémas : le registre nomme l'agent, sa fonction de lecture par image, sa passe par cours et les dossiers qu'il lit."""
        entry = cf.agent('schemas')
        self.assertIn('image', entry['function'])
        self.assertEqual(entry['folders_from'], 'figures')
        self.assertEqual(entry['watches'], 'drawings')
        self.assertGreaterEqual(entry['passes'], 1)
        self.assertEqual(cf.check_registry(cf.REGISTRY), [])

    def test_course_with_drawings_needs_its_pass(self):
        """Agent schémas : un cours qui a des dessins sans passe de l'agent schémas est une erreur."""
        report = self.repo().check()
        self.assertOnly(report, 'agents')
        self.assertTrue(all('schémas' in p.message for p in report.problems), cf.render(report))

    def test_course_without_drawings_needs_no_pass(self):
        """Agent schémas : un cours sans dessin n'attend pas de passe de l'agent schémas."""
        report = self.repo().check()
        self.assertNotIn('mathematiques/parcours/ressources.md', [p.file for p in report.problems])

    def test_passes_accepted(self):
        """Agent schémas : une passe enregistrée sur chaque cours à dessins suffit."""
        repo = self.repo()
        self.record_all(repo)
        self.assertOnly(repo.check())

    def test_drawing_changed_after_the_pass(self):
        """Agent schémas : un dessin modifié après la passe demande une nouvelle passe, même si le texte du cours n'a pas changé."""
        repo = self.repo()
        self.record_all(repo)
        drawing = repo.root / 'mathematiques/fil-1-linearite/img/integ-tole.svg'
        drawing.write_text(MODEL_SVG.replace('courbe bleue', 'courbe verte'), encoding='utf-8')
        report = repo.check()
        self.assertOnly(report, 'agents')
        self.assertIn('dessins', cf.render(report))

    def test_pass_records_the_drawings_fingerprint(self):
        """Agent schémas : la passe garde l'empreinte du cours et de ses dessins."""
        import agent_pass
        repo = self.repo()
        name = 'mathematiques/fil-1-linearite/integrales.md'
        entry = agent_pass.record(repo.root, 'schemas', name, 'Dessins lus.')
        self.assertEqual(entry['drawings'], cf.drawings_fingerprint(repo.root, name))

    def test_drawings_fingerprint_same_on_every_system(self):
        """Agent schémas : l'empreinte ne dépend pas du système : les majuscules passent avant les minuscules, sous Windows aussi."""
        repo = self.repo()
        name = 'mathematiques/fil-1-linearite/integrales.md'
        folder = repo.root / 'mathematiques/fil-1-linearite/img'
        capital, small = folder / 'fia-R.svg', folder / 'fia-baignoire.svg'
        capital.write_bytes(b'<svg>R</svg>')
        small.write_bytes(b'<svg>b</svg>')
        text = cf.without_ignored_fields((repo.root / name).read_bytes())
        expected = hashlib.sha256(text + b'<svg>R</svg><svg>b</svg>').hexdigest()[:cf.FINGERPRINT_LENGTH]
        with mock.patch.object(cf, 'course_drawings', return_value=[('', small), ('', capital)]):
            self.assertEqual(cf.drawings_fingerprint(repo.root, name), expected)

    def test_alternative_text_with_brackets(self):
        """Agent schémas : un dessin dont le texte contient des crochets (« sur [0 ; 5] ») est bien lu avec ce texte."""
        repo = self.repo()
        name = 'mathematiques/fil-1-linearite/integrales.md'
        path = repo.root / name
        path.write_text(path.read_text(encoding='utf-8').replace('![Graphe exact de y = x, aire 1/2]', '![Graphe exact de y = x sur [0 ; 1], aire 1/2]', 1), encoding='utf-8')
        texts = [alt for alt, _ in cf.course_drawings(repo.root, name)]
        self.assertIn('Graphe exact de y = x sur [0 ; 1], aire 1/2', texts)

    def test_label_outside_the_frame(self):
        """Agent schémas : une étiquette de dessin hors du cadre est signalée (schema-hors-cadre)."""
        self.without_agent()
        report = self.check(svg=MODEL_SVG.replace('<text x="20" y="80"', '<text x="990" y="80"'))
        self.assertOnly(report, 'schema-hors-cadre')

    def test_typo_in_a_drawing(self):
        """Agent schémas : une coquille dans un dessin (point décimal, vocabulaire) est signalée (schema-coquille)."""
        self.without_agent()
        report = self.check(svg=MODEL_SVG.replace('courbe bleue', 'pente 2.5'))
        self.assertOnly(report, 'schema-coquille')

    def test_folders_outside_the_agent_not_read(self):
        """Agent schémas : les dessins des dossiers hors de la liste « figures » ne sont pas relus."""
        self.without_agent()
        with mock.patch.object(cf, 'FIGURE_FOLDERS', ['physique']):
            report = self.check(svg=MODEL_SVG.replace('<text x="20" y="80"', '<text x="990" y="80"'))
        self.assertOnly(report)
