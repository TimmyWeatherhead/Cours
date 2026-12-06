"""Tests of the French text agent's tools (tools/french_text/, tools/check_french.py).

The French text agent proofreads every course like a professional French
editor: spelling and usage checked in the reference dictionaries (TLFi on the
CNRTL portal, Le Robert, Larousse), French typography, acronyms spelled out at
their first use, professional register. Its second profile, « accessible »,
holds the easy-to-read text for readers recognised by the MDPH (intellectual
disability, dyslexia, illiteracy): short affirmative sentences, active voice,
digits, no italics, every acronym explained, aimed at CEFR level A2 and the
third degree of the ANLCI framework. The rules are in tools/format-rules.json,
section « french_text ».

Each test's docstring says in French what it checks: the test inventory
(tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))

import check_french  # noqa: E402
from french_text import rules as fr_rules  # noqa: E402
from french_text.findings import ERROR, WARNING, Finding  # noqa: E402
from french_text.blocks import easy_read_blocks  # noqa: E402
from french_text.review import review, review_easy_read, review_lines  # noqa: E402

HEADER = '---\ntitre: Nombres complexes\nclasse: Terminale\n---\n\n'

PROFESSIONAL_TEXT = HEADER + """# Ce que la notion représente

Multiplier par $-1$, c'est faire un demi-tour : le point passe de l'autre côté de l'origine. Le nombre $i$ est un quart de tour ; on l'appelle « unité imaginaire ».

Le bureau des méthodes (BM) prépare la gamme. Le BM la transmet ensuite à l'atelier.

Le livre *Design Patterns: Elements of Reusable Object-Oriented Software* reste une référence.

```python run
print("deux points:rien")
```

Voir [la trigonométrie](radians-cercle-trigo.md) et https://www.cnrtl.fr/definition/vecteur.
"""

EASY_TEXT = [
    (1, 'Un vecteur est une flèche.'),
    (2, 'La flèche montre un déplacement.'),
    (3, 'Elle a une direction, un sens et une longueur.'),
]


def codes(findings: list[Finding], severity: str | None = None) -> list[str]:
    return sorted(f.code for f in findings if severity is None or f.severity == severity)


def standard(body: str) -> list[Finding]:
    return review(HEADER + body, 'standard')


def accessible(*sentences: str) -> list[Finding]:
    return review_lines(list(enumerate(sentences, start=1)), 'accessible')


class TestProfiles(unittest.TestCase):
    """Les deux profils de l'agent texte français et leurs repères (CECRL, ANLCI)."""

    def test_professional_text_reports_nothing(self):
        """Texte français : un texte professionnel (typographie, sigle expliqué, titre d'œuvre en italique, code, lien) ne déclenche rien."""
        self.assertEqual(review(PROFESSIONAL_TEXT, 'standard'), [])

    def test_two_profiles_with_their_reader(self):
        """Texte français : deux profils, « standard » (lecteur B2 du CECRL) et « accessible » (A2 du CECRL, degré 3 de l'ANLCI), chacun avec ses sources."""
        self.assertEqual(sorted(fr_rules.profile_names()), ['accessible', 'standard'])
        self.assertEqual(fr_rules.profile('standard').cefr_level, 'B2')
        accessible_profile = fr_rules.profile('accessible')
        self.assertEqual(accessible_profile.cefr_level, 'A2')
        self.assertEqual(accessible_profile.anlci_degree, 3)
        for name in fr_rules.profile_names():
            with self.subTest(profile=name):
                self.assertTrue(fr_rules.profile(name).sources)

    def test_unknown_profile_is_refused(self):
        """Texte français : un profil inconnu est refusé avec un message clair."""
        with self.assertRaisesRegex(ValueError, 'profil inconnu'):
            fr_rules.profile('falc-plus')

    def test_every_usage_rule_names_its_dictionary(self):
        """Texte français : chaque règle d'orthographe, d'usage ou de registre cite le dictionnaire ou l'ouvrage qui la fonde."""
        for rule in fr_rules.usage_rules():
            with self.subTest(pattern=rule.pattern):
                self.assertTrue(rule.source.strip())
                self.assertTrue(rule.advice.strip())


class TestTypography(unittest.TestCase):
    """Typographie française (Lexique des règles typographiques en usage à l'Imprimerie nationale)."""

    def test_space_before_double_punctuation(self):
        """Texte français : une espace avant « : ; ! ? », sauf dans le code, les formules, les adresses et les titres d'œuvres en italique."""
        self.assertEqual(codes(standard('Le module vaut 5: on le vérifie.\n')), ['typo-espace'])
        self.assertEqual(codes(standard('Pourquoi tourner? Parce que.\n')), ['typo-espace'])
        self.assertEqual(standard('Le rapport `a:b` et $f:x$ restent ; voir https://a.fr/x:y et *Patterns: Elements*.\n'), [])

    def test_french_quotation_marks(self):
        """Texte français : les guillemets droits sont refusés dans le texte, les chevrons « » sont attendus avec leurs espaces."""
        self.assertEqual(codes(standard('On dit "module" du nombre.\n')), ['typo-guillemets'])
        self.assertEqual(codes(standard('On dit «module» du nombre.\n')), ['typo-espace'])
        self.assertEqual(standard('On dit « module » du nombre.\n'), [])

    def test_accented_capitals(self):
        """Texte français : les capitales gardent leur accent (« État », « À partir », « Équation »), sans toucher aux mots anglais."""
        for sentence in ('Etat initial du système.', 'A partir de la ligne 3, on calcule.', "Equation de la droite."):
            with self.subTest(sentence=sentence):
                self.assertEqual(codes(standard(sentence + '\n')), ['typo-majuscule'])
        self.assertEqual(standard('La méthode PERT (Program Evaluation and Review Technique) date de 1958.\n'), [])

    def test_ligatures(self):
        """Texte français : « œ » est écrit en ligature (cœur, œuvre, nœud, œil, manœuvre)."""
        for word in ('coeur', 'oeuvre', 'noeud', 'oeil', 'manoeuvre'):
            with self.subTest(word=word):
                self.assertEqual(codes(standard(f'Le {word} du calcul.\n')), ['typo-ligature'])

    def test_ellipsis(self):
        """Texte français : trois points sont un signe unique, les points de suspension « … » (avertissement)."""
        self.assertEqual(codes(standard('On ajoute 1, 2, 3...\n'), WARNING), ['typo-points'])


class TestUsage(unittest.TestCase):
    """Orthographe d'usage, tournures fautives, anglicismes et registre (TLFi, Robert, Larousse)."""

    def test_common_mistakes_are_errors(self):
        """Texte français : les fautes courantes (« quelque soit », « malgré que », « pallier à », « parmis », « language », « au jour d'aujourd'hui ») sont des erreurs."""
        for sentence in (
            'Quelque soit le vecteur, la norme est positive.',
            'Malgré que le calcul soit long, il reste exact.',
            'On pallie à ce défaut par un calcul.',
            'Parmis les vecteurs, un seul est nul.',
            'Le language Python suffit.',
            "Au jour d'aujourd'hui, la méthode est connue.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(codes(standard(sentence + '\n'), ERROR), ['orthographe'])

    def test_anglicisms_and_familiar_words_are_warnings(self):
        """Texte français : anglicismes (« impacter », « deadline ») et mots familiers (« truc », « super », « maths ») sont signalés (avertissement)."""
        self.assertEqual(codes(standard('Ce choix va impacter le délai.\n')), ['anglicisme'])
        self.assertEqual(codes(standard('Respecter la deadline du lot.\n')), ['anglicisme'])
        self.assertEqual(codes(standard('Ce truc donne un super résultat.\n')), ['registre', 'registre'])
        self.assertEqual(codes(standard("L'option maths expertes de terminale.\n")), ['registre'])

    def test_correct_forms_are_not_reported(self):
        """Texte français : les formes correctes voisines (« quel que soit », « pallier ce défaut », « langage ») ne sont pas signalées."""
        self.assertEqual(standard('Quel que soit le vecteur, on pallie ce défaut ; le langage Python suffit.\n'), [])


    def test_lines_imposed_by_other_rules_are_left(self):
        """Texte français : les lignes imposées par une autre règle du vérificateur (lien de fin vers l'annuaire de ressources) ne sont pas relues."""
        self.assertEqual(standard('- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)\n'), [])

class TestAcronyms(unittest.TestCase):
    """Sigles expliqués à leur première apparition."""

    def test_unexplained_acronym_is_a_warning(self):
        """Texte français : un sigle employé sans être développé à sa première apparition est signalé (avertissement)."""
        findings = standard('Le BM prépare la gamme.\n')
        self.assertEqual(codes(findings, WARNING), ['sigle'])
        self.assertIn('BM', findings[0].message)

    def test_explained_acronym_in_either_order(self):
        """Texte français : « bureau des méthodes (BM) » et « BM (bureau des méthodes) » expliquent le sigle pour tout le cours."""
        self.assertEqual(standard('Le bureau des méthodes (BM) décide. Le BM signe.\n'), [])
        self.assertEqual(standard('Le BM (bureau des méthodes) décide. Le BM signe.\n'), [])

    def test_known_acronyms_and_roman_numerals_pass(self):
        """Texte français : les sigles d'usage courant de la liste (PDF, ISO…) et les chiffres romains (XIX, IV) passent sans explication."""
        self.assertEqual(standard('Le PDF de la norme ISO date du XIX siècle, version IV.\n'), [])


class TestAccessibleProfile(unittest.TestCase):
    """Profil accessible (MDPH) : facile à lire et à comprendre, niveau A2 du CECRL."""

    def test_easy_text_reports_nothing(self):
        """Texte accessible : des phrases courtes, actives et affirmatives ne déclenchent rien."""
        self.assertEqual(review_lines(EASY_TEXT, 'accessible'), [])

    def test_long_sentence_is_an_error(self):
        """Texte accessible : une phrase de plus de 15 mots est une erreur (une idée par phrase)."""
        long_sentence = 'Le vecteur est une flèche qui montre un déplacement avec une direction, un sens et une longueur que l\'on mesure.'
        self.assertEqual(codes(accessible(long_sentence), ERROR), ['facile-phrase'])

    def test_negation_passive_and_subjunctive_are_warnings(self):
        """Texte accessible : négation, voix passive et subjonctif sont signalés (avertissement), avec la tournure à préférer."""
        self.assertEqual(codes(accessible("La flèche n'est pas nulle.")), ['facile-negation'])
        self.assertEqual(codes(accessible('La flèche est tracée par le professeur.')), ['facile-passif'])
        self.assertEqual(codes(accessible('Il faut que la flèche soit droite.')), ['facile-subjonctif'])

    def test_italics_are_errors(self):
        """Texte accessible : l'italique est refusé (lecteurs dyslexiques) ; le gras reste permis pour l'important."""
        self.assertEqual(codes(accessible('La flèche est *droite*.')), ['facile-italique'])
        self.assertEqual(accessible('La flèche est **droite**.'), [])

    def test_acronym_must_be_explained_in_the_text(self):
        """Texte accessible : tout sigle, même courant, est expliqué dans le texte facile lui-même (erreur sinon)."""
        self.assertEqual(codes(accessible('Le PDF est prêt.')), ['facile-sigle'])
        self.assertEqual(accessible('Le PDF (document à imprimer) est prêt.'), [])

    def test_numbers_in_digits(self):
        """Texte accessible : les nombres s'écrivent en chiffres (« 3 flèches », pas « trois flèches ») ; « un » et « une » restent des mots."""
        self.assertEqual(codes(accessible('Il y a trois flèches.')), ['facile-nombre'])
        self.assertEqual(accessible('Il y a 3 flèches et une règle.'), [])

    def test_hard_punctuation_is_a_warning(self):
        """Texte accessible : point-virgule et parenthèses longues sont signalés : une phrase par idée."""
        self.assertEqual(codes(accessible('La flèche monte ; elle tourne.')), ['facile-ponctuation'])

    def test_reading_ease_of_a_long_hard_text(self):
        """Texte accessible : un passage d'au moins 20 mots à la lisibilité de Kandel et Moles sous 70 est signalé (avertissement)."""
        hard = (
            'La représentation géométrique bidimensionnelle caractérise rigoureusement les transformations.',
            'Les multiplications successives correspondent systématiquement aux rotations trigonométriques.',
            'Les correspondances algébriques déterminent invariablement les propriétés.',
        )
        self.assertIn('facile-lisibilite', codes(accessible(*hard), WARNING))


class TestEasyReadBlocks(unittest.TestCase):
    """Blocs « ::: facile » : le texte facile à lire d'une section, dans le même fichier que le cours."""

    BLOCK = HEADER + '# Ce que la notion représente\n\nTexte du cours, plus difficile à lire.\n\n::: facile\nUn vecteur est une flèche.\nLa flèche montre un déplacement.\n:::\n'

    def test_blocks_are_found_with_their_lines(self):
        """Texte facile : chaque bloc « ::: facile … ::: » est trouvé, avec ses lignes et leurs numéros."""
        blocks = easy_read_blocks(self.BLOCK)
        self.assertEqual(len(blocks), 1)
        self.assertEqual(blocks[0].start, 10)
        self.assertEqual(blocks[0].lines, [(11, 'Un vecteur est une flèche.'), (12, 'La flèche montre un déplacement.')])

    def test_easy_block_reports_nothing(self):
        """Texte facile : un bloc écrit au niveau A2 ne déclenche rien."""
        self.assertEqual(review_easy_read(self.BLOCK), [])

    def test_block_is_reviewed_with_the_accessible_profile(self):
        """Texte facile : le bloc est relu au profil accessible (phrase longue, italique, sigle non expliqué)."""
        text = self.BLOCK.replace('Un vecteur est une flèche.', 'Le BM dit que le vecteur est une *flèche* qui montre un déplacement avec une direction, un sens et une longueur.')
        self.assertEqual(sorted({f.code for f in review_easy_read(text)}), ['facile-italique', 'facile-phrase', 'facile-sigle'])

    def test_unclosed_or_empty_block_is_an_error(self):
        """Texte facile : un bloc jamais refermé, ou vide, est une erreur « facile-bloc »."""
        self.assertEqual(codes(review_easy_read(HEADER + '::: facile\nUn vecteur est une flèche.\n')), ['facile-bloc'])
        self.assertEqual(codes(review_easy_read(HEADER + '::: facile\n:::\n')), ['facile-bloc'])

    def test_standard_review_leaves_easy_blocks(self):
        """Texte français : la relecture standard du cours laisse les blocs facile à lire au profil accessible (pas de double remarque)."""
        text = self.BLOCK.replace('Un vecteur est une flèche.', 'Le BM trace une flèche.')
        self.assertEqual(review(text, 'standard'), [])
        self.assertEqual(codes(review_easy_read(text)), ['facile-sigle'])

class TestCommandLine(unittest.TestCase):
    """Outil en ligne de commande tools/check_french.py."""

    def run_tool(self, *arguments: str) -> tuple[int, str]:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = check_french.main(list(arguments))
        return status, output.getvalue()

    def test_report_of_a_course(self):
        """Texte français : l'outil liste les remarques d'un cours avec leur ligne et rend 1 s'il y a une erreur."""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cours.md'
            path.write_text(HEADER + 'Quelque soit le vecteur, on calcule.\n', encoding='utf-8')
            status, output = self.run_tool(str(path))
        self.assertEqual(status, 1)
        self.assertIn(':6: ERREUR [orthographe]', output)

    def test_clean_course_returns_zero(self):
        """Texte français : un cours sans faute rend 0 et le dit."""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cours.md'
            path.write_text(PROFESSIONAL_TEXT, encoding='utf-8')
            status, output = self.run_tool(str(path))
        self.assertEqual(status, 0)
        self.assertIn('0 remarque', output)

    def test_without_argument_prints_the_usage(self):
        """Texte français : sans argument, l'outil affiche son mode d'emploi et rend 2."""
        status, output = self.run_tool()
        self.assertEqual(status, 2)
        self.assertIn('check_french.py', output)


if __name__ == '__main__':
    unittest.main()
