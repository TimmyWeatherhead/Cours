"""Tests of the humanizer's tools (tools/humanizer.py).

The humanizer agent makes the AI-written courses read like a real teacher
wrote them, without changing their meaning. Its tool finds the AI tics
listed in tools/format-rules.json (section « humanizer », one list per
language), the sentences too long to be read in one breath, the paragraphs
whose sentences all have the same length, gives the reading ease score of
Kandel and Moles, and takes the fingerprint of what the agent must never
change (formulas, numbers, code, links, titles, labels).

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

import humanizer as hz  # noqa: E402

HEADER = '---\ntitre: Nombres complexes\nclasse: Terminale\n---\n\n'

TEACHER_TEXT = HEADER + """# Ce que la notion représente

Multiplier par $-1$, c'est faire un demi-tour. Deux quarts de tour font aussi un demi-tour. Le nombre $i$ est ce quart de tour : $i^2 = -1$.

Sur l'axe des réels, aucun nombre n'a un carré négatif. Dans le plan, si.

```python run
print(1j ** 2)
```

Voir [la trigonométrie](radians-cercle-trigo.md) pour l'angle $\\theta = 30°$, soit 0,52 rad.
"""


def codes(findings: list[hz.Finding], severity: str | None = None) -> list[str]:
    return sorted(f.code for f in findings if severity is None or f.severity == severity)


class TestTics(unittest.TestCase):
    """Formules creuses et tics d'IA du français."""

    def review(self, body: str) -> list[hz.Finding]:
        return hz.review(HEADER + body, 'fr')

    def test_teacher_text_reports_nothing(self):
        """Humaniseur : un texte de professeur, rythmé et concret, ne déclenche rien."""
        self.assertEqual(hz.review(TEACHER_TEXT, 'fr'), [])

    def test_empty_formulas_are_tics(self):
        """Humaniseur : les formules creuses (« il est important de noter que », « force est de constater », « joue un rôle clé ») sont refusées."""
        for sentence in (
            'Il est important de noter que le module est positif.',
            "Il convient de souligner que l'argument change.",
            'Force est de constater que la somme tourne.',
            'Le cercle trigonométrique joue un rôle clé dans ce chapitre.',
            'Dans un monde en constante évolution, la vibration compte.',
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(sorted(set(codes(self.review(sentence + '\n')))), ['tic-ia'])

    def test_dramatic_antithesis_is_a_tic(self):
        """Humaniseur : l'antithèse dramatique « ce n'est pas X : c'est Y » est refusée, pas la négation simple (« ce n'est pas l'hypoténuse »)."""
        self.assertEqual(codes(self.review("Ce n'est pas une bizarrerie : c'est exactement ce que fait un demi-tour.\n")), ['tic-ia'])
        self.assertEqual(codes(self.review("Il ne s'agit pas seulement d'un calcul, mais d'une rotation.\n")), ['tic-ia'])
        self.assertEqual(self.review("Le côté adjacent n'est pas l'hypoténuse ; ce n'est pas une équation.\n"), [])

    def test_warm_ups_recaps_and_chatbot_words_are_tics(self):
        """Humaniseur : échauffements (« Plongeons dans »), récapitulatifs (« En conclusion, ») et mots de robot conversationnel sont refusés."""
        for sentence in (
            'Plongeons dans les nombres complexes.',
            'En conclusion, le module vaut 5.',
            'En résumé, on tourne de 90°.',
            "N'hésitez pas à refaire le calcul.",
            'En tant que modèle de langage, je calcule.',
            "Et c'est là toute la magie des complexes.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(codes(self.review(sentence + '\n')), ['tic-ia'])

    def test_tics_in_formulas_code_links_and_quotes_are_ignored(self):
        """Humaniseur : un tic écrit dans une formule, du code, l'adresse d'un lien ou une citation « … » n'est pas compté."""
        body = (
            '```python\nprint("En conclusion, il est important de noter que")\n```\n\n'
            'Le lien [cours](il-est-important-de-noter-que.md) et la citation « En conclusion, tout tourne ».\n'
            'Le code `en conclusion, ` reste.\n'
        )
        self.assertEqual(self.review(body), [])

    def test_frequent_connectors_are_warnings(self):
        """Humaniseur : un connecteur de remplissage (« en effet », « par ailleurs ») au-delà de son nombre permis par cours donne un avertissement."""
        twice = 'En effet, le module vaut 5. En effet, il vaut 5.\n'
        self.assertEqual(self.review(twice), [])
        thrice = twice + 'En effet, encore 5.\n'
        self.assertEqual(codes(self.review(thrice), hz.WARNING), ['tic-ia-frequent'])

    def test_hidden_comment_lines_are_not_prose(self):
        """Humaniseur : le « ! » des repères cachés `<!-- zone-niveau … -->` n'est pas compté comme un point d'exclamation."""
        markers = ''.join(f'<!-- zone-niveau z{i} : Seconde → Terminale -->\n\nLe module vaut 5.\n\n' for i in range(4))
        self.assertEqual(self.review(markers), [])

    def test_phrase_with_lookalike_is_not_a_tic(self):
        """Humaniseur : « de plus en plus », « en somme de deux termes » ne sont pas des connecteurs creux."""
        self.assertEqual(self.review('Le signal tourne de plus en plus vite. On prend la somme de deux termes.\n'), [])


class TestRhythm(unittest.TestCase):
    """Phrases trop longues et rythme uniforme."""

    def review(self, body: str) -> list[hz.Finding]:
        return hz.review(HEADER + body, 'fr')

    def test_too_long_sentence(self):
        """Humaniseur : une phrase de plus de 30 mots (impossible à lire d'un souffle) est refusée."""
        long = ' '.join(['mot'] * 31) + '.\n'
        self.assertEqual(codes(self.review(long)), ['phrase-longue'])
        self.assertEqual(self.review(' '.join(['mot'] * 30) + '.\n'), [])

    def test_formula_counts_as_one_word(self):
        """Humaniseur : une formule compte pour un seul mot dans la longueur d'une phrase."""
        formula = '$' + ' + '.join(f'a_{n}' for n in range(40)) + '$'
        self.assertEqual(self.review(f'La somme vaut {formula} ici.\n'), [])

    def test_headings_tables_and_display_formulas_are_not_sentences(self):
        """Humaniseur : titres, tableaux et formules centrées $$…$$ ne sont pas mesurés comme des phrases."""
        words = ' '.join(['mot'] * 35)
        body = f'# {words}\n\n| {words} |\n|---|\n\n$$\n{words}\n$$\n'
        self.assertEqual(self.review(body), [])

    def test_chapter_lines_are_not_sentences(self):
        """Humaniseur : les lignes de repère du chapitre (« > **Fil rouge** · … », « > **Programme officiel** · … ») ne sont pas mesurées comme des phrases."""
        words = ' · '.join(['mot de programme'] * 12)
        body = f'> **Fil rouge 3 (trigonométrie)** · {words}\n\n> **Programme officiel** · {words}\n'
        self.assertEqual(self.review(body), [])

    def test_uniform_rhythm_is_a_warning(self):
        """Humaniseur : un paragraphe dont toutes les phrases ont la même longueur donne un avertissement « rythme »."""
        same = 'Le module vaut cinq unités ici. ' * 4
        self.assertEqual(codes(self.review(same.strip() + '\n'), hz.WARNING), ['rythme'])
        varied = 'Le module vaut cinq. On le lit sur le dessin, à droite du centre. Bien. Puis on tourne de quatre-vingt-dix degrés autour de l\'origine du repère.\n'
        self.assertEqual(self.review(varied), [])

    def test_unknown_language(self):
        """Humaniseur : un cours dans une langue sans guide (anglais pour l'instant) est signalé, rien d'autre n'est inventé."""
        self.assertEqual(codes(hz.review(TEACHER_TEXT, 'en')), ['langue'])


class TestReadingEase(unittest.TestCase):
    """Indice de lisibilité de Kandel et Moles (Flesch adapté au français)."""

    def test_syllables(self):
        """Humaniseur : syllabes écrites comptées par groupes de voyelles, e muet final retiré."""
        for word, count in (('chat', 1), ('maison', 2), ('élève', 2), ('ordinateur', 4), ('table', 1), ('a', 1)):
            with self.subTest(word=word):
                self.assertEqual(hz.syllables(word), count)

    def test_reading_ease(self):
        """Humaniseur : la formule 207 − 1,015 × mots par phrase − 73,6 × syllabes par mot ; un texte court et simple est plus lisible qu'un texte long et savant."""
        self.assertAlmostEqual(hz.reading_ease('Le chat dort.'), 207 - 1.015 * 3 - 73.6 * 1, places=6)
        simple = 'Le chat dort. Il fait beau. On lit.'
        hard = 'La transformation intrinsèquement multidimensionnelle des représentations géométriques complexifie considérablement la compréhension des étudiants universitaires.'
        self.assertGreater(hz.reading_ease(simple), hz.reading_ease(hard))


class TestInvariants(unittest.TestCase):
    """Ce que le humaniseur ne doit jamais changer."""

    def test_rewording_keeps_invariants(self):
        """Humaniseur : reformuler la prose garde la même empreinte des invariants."""
        reworded = TEACHER_TEXT.replace("Sur l'axe des réels, aucun nombre n'a un carré négatif. Dans le plan, si.", 'Aucun réel n\'a un carré négatif. Un point du plan, lui, le peut.')
        self.assertNotEqual(reworded, TEACHER_TEXT)
        self.assertEqual(hz.invariants_fingerprint(reworded), hz.invariants_fingerprint(TEACHER_TEXT))

    def test_changes_that_alter_meaning(self):
        """Humaniseur : changer une formule, un nombre, du code, l'adresse d'un lien, un titre ou l'en-tête change l'empreinte."""
        for old, new in (
            ('$i^2 = -1$', '$i^2 = 1$'),
            ('0,52 rad', '0,5 rad'),
            ('print(1j ** 2)', 'print(1j ** 3)'),
            ('(radians-cercle-trigo.md)', '(trigo.md)'),
            ('# Ce que la notion représente', '# Ce que représente la notion'),
            ('classe: Terminale', 'classe: Première'),
        ):
            with self.subTest(old=old):
                self.assertIn(old, TEACHER_TEXT)
                self.assertNotEqual(hz.invariants_fingerprint(TEACHER_TEXT.replace(old, new)), hz.invariants_fingerprint(TEACHER_TEXT))

    def test_labels_are_invariants(self):
        """Humaniseur : les étiquettes de structure (« **Données.** », « **Conclusion.** ») sont des invariants, l'emphase ordinaire non."""
        text = HEADER + '- **Données.** Un angle.\n\nLe point **tourne** ici.\n'
        self.assertNotEqual(hz.invariants_fingerprint(text.replace('**Données.**', '**Hypothèses.**')), hz.invariants_fingerprint(text))
        self.assertEqual(hz.invariants_fingerprint(text.replace('**tourne**', 'tourne')), hz.invariants_fingerprint(text))

    def test_easy_read_blocks_are_not_invariants(self):
        """Humaniseur : un bloc « ::: facile » (texte facile à lire, MDPH) ajouté ou repris ne change pas l'empreinte des invariants du cours."""
        block = '\n::: facile\nLe nombre $i$ fait 1 quart de tour.\n:::\n'
        self.assertEqual(hz.invariants_fingerprint(TEACHER_TEXT + block), hz.invariants_fingerprint(TEACHER_TEXT))
        self.assertEqual(hz.invariants_fingerprint(TEACHER_TEXT + block.replace('1 quart', '2 quarts')), hz.invariants_fingerprint(TEACHER_TEXT))
        demonstration = '\n::: demonstration\n$x = 2$\n:::\n'
        self.assertNotEqual(hz.invariants_fingerprint(TEACHER_TEXT + demonstration), hz.invariants_fingerprint(TEACHER_TEXT))

    def test_compare_lists_the_changes(self):
        """Humaniseur : `humanizer.py --compare avant.md après.md` liste les invariants changés et sort en erreur."""
        with tempfile.TemporaryDirectory() as folder:
            before = Path(folder) / 'avant.md'
            after = Path(folder) / 'apres.md'
            before.write_text(TEACHER_TEXT, encoding='utf-8')
            after.write_text(TEACHER_TEXT.replace('0,52 rad', '0,5 rad'), encoding='utf-8')
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(hz.main(['--compare', str(before), str(after)]), 1)
            self.assertIn('0,52', output.getvalue())
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(hz.main(['--compare', str(before), str(before)]), 0)


class TestRules(unittest.TestCase):
    """Règles du humaniseur dans tools/format-rules.json."""

    def test_french_rules_and_guide(self):
        """Humaniseur : le français a ses règles (tics, connecteurs surveillés, phrase de 30 mots au plus) et son guide ; la structure accueille d'autres langues."""
        french = hz.language_rules('fr')
        self.assertIsNotNone(french)
        self.assertEqual(french['sentence_max_words'], 30)
        self.assertTrue(french['tics'] and french['watch'])
        root = Path(__file__).resolve().parent.parent
        self.assertTrue((root / french['guide']).is_file())
        self.assertTrue((root / hz.RULES['guide']).is_file())
        self.assertIsNone(hz.language_rules('en'))

    def test_every_tic_has_advice_and_compiles(self):
        """Humaniseur : chaque tic a une famille et un conseil de réécriture."""
        for tic in hz.language_rules('fr')['tics'] + hz.language_rules('fr')['watch']:
            with self.subTest(tic=tic['pattern']):
                self.assertTrue(tic['kind'] and tic['advice'])


if __name__ == '__main__':
    unittest.main()
