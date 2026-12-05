"""Tests du vérificateur de mise en forme (tools/check_format.py).

Chaque test écrit un faux dépôt de cours dans un dossier temporaire : un
chapitre de maths modèle, qui respecte toutes les règles, puis une version
abîmée sur un seul point. Le test vérifie que le vérificateur signale ce
point, avec le bon code, et rien d'autre.

Lancer : python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))

import check_format as cf  # noqa: E402

# --- Faux contenus -----------------------------------------------------------

SVG_MODELE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 300">
<title>Dessin modèle</title>
<rect x="1" y="1" width="918" height="298" rx="12" fill="#fff" stroke="#d1d5db"/>
<text x="20" y="40" font-size="16" fill="#1f2937">1. Panneau<tspan baseline-shift="sub" font-size="11">i</tspan></text>
<text x="20" y="80" font-size="14" fill="#2563eb">courbe bleue</text>
</svg>
"""

CHAPITRE_MODELE = """---
titre: Intégrales (F211) : calculer une aire
niveau: avance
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

- [YouTube — intégrales](https://www.youtube.com/results?search_query=integrale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
"""

COURS_INFO = """---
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


RESSOURCES = """---
titre: Annuaire des ressources
niveau: debutant
tags: [parcours]
ordre: 9
resume: Les sites et les vidéos pour aller plus loin.
---

Les liens utiles.
"""


class FauxDepot:
    """Un dépôt de cours temporaire : le chapitre modèle, ses dessins, un cours d'info."""

    def __init__(self, chapitre: str = CHAPITRE_MODELE, svg: str = SVG_MODELE, info: str = COURS_INFO):
        self._dossier = tempfile.TemporaryDirectory()
        self.racine = Path(self._dossier.name)
        fil = self.racine / 'mathematiques' / 'fil-1-linearite'
        (fil / 'img').mkdir(parents=True)
        (fil / 'index.md').write_text('---\nnom: Fil 1\n---\n', encoding='utf-8')
        (fil / 'integrales.md').write_text(chapitre, encoding='utf-8')
        for nom in IMAGES:
            (fil / 'img' / f'{nom}.svg').write_text(svg, encoding='utf-8')
        # Les cours voisins cités par les liens du modèle : des copies du modèle,
        # elles aussi conformes, et la page de ressources du parcours.
        for voisin in ('derivation.md', 'equations.md'):
            (fil / voisin).write_text(CHAPITRE_MODELE, encoding='utf-8')
        parcours = self.racine / 'mathematiques' / 'parcours'
        parcours.mkdir(parents=True)
        (parcours / 'ressources.md').write_text(RESSOURCES, encoding='utf-8')
        info_dir = self.racine / 'informatique' / 'patterns'
        info_dir.mkdir(parents=True)
        (info_dir / 'design-patterns.md').write_text(info, encoding='utf-8')

    def verifier(self) -> cf.Rapport:
        return cf.verifier(self.racine)

    def fermer(self) -> None:
        self._dossier.cleanup()


def codes(rapport: cf.Rapport, gravite: str | None = None) -> list[str]:
    return sorted(p.code for p in rapport.problemes if gravite is None or p.gravite == gravite)


class BaseTest(unittest.TestCase):
    def verifier(self, chapitre: str = CHAPITRE_MODELE, svg: str = SVG_MODELE, info: str = COURS_INFO) -> cf.Rapport:
        depot = FauxDepot(chapitre, svg, info)
        self.addCleanup(depot.fermer)
        return depot.verifier()

    def remplacer(self, ancien: str, nouveau: str) -> str:
        self.assertIn(ancien, CHAPITRE_MODELE, 'le modèle doit contenir le texte à remplacer')
        return CHAPITRE_MODELE.replace(ancien, nouveau, 1)

    def assertSignale(self, rapport: cf.Rapport, code: str, gravite: str = 'erreur') -> None:
        self.assertIn(code, codes(rapport, gravite), cf.afficher(rapport))

    def assertSeulement(self, rapport: cf.Rapport, *attendus: str) -> None:
        self.assertEqual(sorted(set(codes(rapport))), sorted(attendus), cf.afficher(rapport))


# --- Le modèle passe ----------------------------------------------------------


class TestModele(BaseTest):
    def test_le_chapitre_modele_ne_declenche_rien(self):
        rapport = self.verifier()
        self.assertEqual(rapport.problemes, [], cf.afficher(rapport))
        self.assertEqual(rapport.cours, 5)  # le modèle, ses 2 voisins, les ressources, le cours d'info
        self.assertEqual(rapport.dessins, len(IMAGES))

    def test_code_de_sortie(self):
        depot = FauxDepot()
        self.addCleanup(depot.fermer)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cf.main([str(depot.racine)]), 0)
        abime = FauxDepot(CHAPITRE_MODELE.replace('# Pièges classiques', '# Pièges'))
        self.addCleanup(abime.fermer)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cf.main([str(abime.racine)]), 1)


# --- Règles communes ----------------------------------------------------------


class TestCommun(BaseTest):
    def test_champ_obligatoire_absent(self):
        info = COURS_INFO.replace('resume: Les patrons de conception courants.\n', '')
        self.assertSeulement(self.verifier(info=info), 'en-tete-champ')

    def test_en_tete_absent(self):
        self.assertSeulement(self.verifier(info='# Sans en-tête\n'), 'en-tete-absent')

    def test_niveau_dans_le_titre(self):
        info = COURS_INFO.replace('titre: Les design patterns', 'titre: Les design patterns (Débutant)')
        self.assertSeulement(self.verifier(info=info), 'titre-niveau')

    def test_titre_repete_en_tete_du_texte(self):
        info = COURS_INFO.replace('# Introduction', '# Les design patterns\n\n## Introduction')
        self.assertSeulement(self.verifier(info=info), 'titre-repete')

    def test_saut_de_niveau_de_titre(self):
        info = COURS_INFO + '\n### Trop profond\n'
        self.assertSeulement(self.verifier(info=info), 'titre-saut')

    def test_pourcent_dans_text(self):
        info = COURS_INFO + '\nUn taux $t = 5\\text{ %}$.\n'
        self.assertSeulement(self.verifier(info=info), 'katex-pourcent')

    def test_pourcent_echappe_permis(self):
        info = COURS_INFO + '\nUn taux $t = 5\\text{ \\%}$.\n'
        self.assertSeulement(self.verifier(info=info))

    def test_bloc_katex_non_ferme(self):
        info = COURS_INFO + '\n$$x = 1\n\nFin.\n'
        self.assertSeulement(self.verifier(info=info), 'katex-bloc-ouvert')

    def test_image_sans_texte_alternatif(self):
        info = COURS_INFO + '\n![](img/a.png)\n'
        self.assertSeulement(self.verifier(info=info), 'image-alt')

    def test_lien_vers_un_cours_introuvable(self):
        rapport = self.verifier(self.remplacer('(derivation.md)', '(derivee.md)'))
        self.assertSeulement(rapport, 'lien-cours')

    def test_lien_avec_ancre_vers_un_cours_present(self):
        self.assertSeulement(self.verifier(self.remplacer('(derivation.md)', '(derivation.md#les-formules)')))

    def test_lien_externe_non_verifie_ici(self):
        self.assertSeulement(self.verifier(self.remplacer('(derivation.md)', '(https://exemple.fr/derivation)')))

    def test_un_bloc_de_code_n_est_pas_lu_comme_du_texte(self):
        info = COURS_INFO + '\n```python\n# Les design patterns\n### commentaire\n```\n'
        self.assertSeulement(self.verifier(info=info))


# --- En-tête et ligne fil rouge des chapitres de maths ----------------------


class TestEnTeteMaths(BaseTest):
    def test_classe_absente_en_premiere_etiquette(self):
        self.assertSignale(self.verifier(self.remplacer('tags: [but-gmp, F211', 'tags: [F211, but-gmp')), 'maths-classe')

    def test_niveau_incoherent_avec_la_classe(self):
        self.assertSeulement(self.verifier(self.remplacer('niveau: avance', 'niveau: debutant')), 'maths-niveau')

    def test_plage_de_niveaux_qui_commence_au_bon_niveau(self):
        chapitre = self.remplacer('niveau: avance', 'niveau: avance-expert')
        self.assertSeulement(self.verifier(chapitre))

    def test_fiche_du_titre_absente_des_etiquettes(self):
        self.assertSeulement(self.verifier(self.remplacer('[but-gmp, F211,', '[but-gmp, intégrale, F211,')), 'maths-fiche')

    def test_katex_dans_le_resume(self):
        self.assertSeulement(self.verifier(self.remplacer('x² compris', '$x^2$ compris')), 'maths-entete-katex')

    def test_ligne_fil_rouge_absente(self):
        chapitre = self.remplacer('> **Fil rouge 1', 'Fil rouge 1')
        self.assertSignale(self.verifier(chapitre), 'maths-fil-rouge')

    def test_ligne_fil_rouge_sans_vient_de(self):
        self.assertSeulement(self.verifier(self.remplacer('**Vient de** : [dérivation](derivation.md) · ', '')), 'maths-fil-rouge')

    def test_premier_maillon_point_de_depart(self):
        chapitre = self.remplacer('**Vient de** : [dérivation](derivation.md)', '**Point de départ du fil**')
        self.assertSeulement(self.verifier(chapitre))


# --- Sections et contenu -------------------------------------------------------


class TestSections(BaseTest):
    def test_section_manquante(self):
        chapitre = self.remplacer('# Récapitulatif / antisèche\n', '')
        self.assertSignale(self.verifier(chapitre), 'maths-sections')

    def test_sections_dans_le_desordre(self):
        chapitre = CHAPITRE_MODELE.replace('# Les formules', '# TEMP').replace('# Le lien dans le fil rouge', '# Les formules').replace('# TEMP', '# Le lien dans le fil rouge')
        self.assertSignale(self.verifier(chapitre), 'maths-sections')

    def test_une_seule_sous_partie_dans_representation(self):
        chapitre = self.remplacer('## Une somme qui se stabilise\n', '')
        self.assertSeulement(self.verifier(chapitre), 'maths-representation')

    def test_pas_de_mermaid_dans_representation(self):
        chapitre = self.remplacer('```mermaid\nflowchart TB\n    A["Rectangles<br/>fins"] --> B["Aire<br/>exacte"]\n```\n', '')
        self.assertSeulement(self.verifier(chapitre), 'maths-representation')

    def test_deux_a_retenir(self):
        chapitre = self.remplacer('La dérivation donnait', '> **À retenir** : encore.\n\nLa dérivation donnait')
        self.assertSeulement(self.verifier(chapitre), 'maths-a-retenir')

    def test_citation_non_prevue(self):
        chapitre = self.remplacer('La dérivation donnait', '> Une remarque.\n\nLa dérivation donnait')
        self.assertSeulement(self.verifier(chapitre), 'maths-citation')

    def test_formules_sans_ce_que_cela_represente(self):
        chapitre = self.remplacer('**Ce que cela représente.** L\'aire', 'L\'aire')
        self.assertSeulement(self.verifier(chapitre), 'maths-formules')

    def test_formules_sans_dessin(self):
        chapitre = self.remplacer('![1. La parabole et son aire grise de 1/3](img/integ-aire.svg)\n', '')
        self.assertSeulement(self.verifier(chapitre), 'maths-formules')

    def test_formules_sans_tableau_des_symboles_est_un_avertissement(self):
        chapitre = self.remplacer('| Symbole | Signification | Exemple GMP |', '| Lettre | Sens | Exemple |')
        rapport = self.verifier(chapitre)
        self.assertSeulement(rapport, 'maths-symboles')
        self.assertEqual(rapport.erreurs, [])

    def test_lien_fil_rouge_sans_schema(self):
        chapitre = self.remplacer('```mermaid\nflowchart TB\n    P["Dérivation"] --> N["Intégrale"]\n    N --> E["Équations<br/>différentielles"]\n```\n', '')
        self.assertSeulement(self.verifier(chapitre), 'maths-lien-fil')

    def test_exemple_sans_etapes(self):
        chapitre = self.remplacer('**Étape 1, poser', '**Poser')
        self.assertSeulement(self.verifier(chapitre), 'maths-exemple')

    def test_exemple_sans_sur_le_graphe(self):
        chapitre = self.remplacer('**Sur le graphe.** L\'aire grise', 'L\'aire grise')
        self.assertSeulement(self.verifier(chapitre), 'maths-exemple')

    def test_deux_pieges_seulement(self):
        chapitre = self.remplacer('> **Piège n°3** : oublier l\'unité.\n', '')
        self.assertSeulement(self.verifier(chapitre), 'maths-pieges')


class TestExercices(BaseTest):
    def test_phrase_d_introduction_absente(self):
        chapitre = self.remplacer('Mettez en pratique. Essayez chaque exercice avant de regarder la solution.\n', '')
        self.assertSeulement(self.verifier(chapitre), 'maths-exercices')

    def test_titre_d_exercice_mal_forme(self):
        chapitre = self.remplacer('## Exercice 2 — Une aire de parabole', '## Exercice 2 : Une aire de parabole')
        self.assertSignale(self.verifier(chapitre), 'maths-exercices')

    def test_exercices_mal_numerotes(self):
        chapitre = self.remplacer('## Exercice 2 — ', '## Exercice 4 — ')
        self.assertSeulement(self.verifier(chapitre), 'maths-exercices')

    def test_dernier_exercice_pas_pivot(self):
        chapitre = self.remplacer(' (exercice pivot : conception)', '')
        self.assertSeulement(self.verifier(chapitre), 'maths-pivot')

    def test_pivot_sans_dessin_avant_la_solution(self):
        chapitre = self.remplacer('![1. La tôle à bord parabolique](img/integ-tole.svg)\n', '')
        self.assertSeulement(self.verifier(chapitre), 'maths-pivot')

    def test_correction_sans_graphe(self):
        chapitre = self.remplacer('![Graphe exact de y = x², aire 9](img/integ-graphe-ex2.svg)\n', '')
        self.assertSeulement(self.verifier(chapitre), 'maths-graphe-exact')

    def test_graphe_dans_le_dessin_de_l_enonce(self):
        chapitre = self.remplacer('![Graphe exact du bord de la tôle](img/integ-graphe-ex3.svg)\n\n**Sur le graphe.** L\'aire vaut 9.',
                                  '**Sur le graphe** (dessin 2). L\'aire vaut 9.')
        self.assertSeulement(self.verifier(chapitre))

    def test_correction_sans_sur_le_graphe(self):
        chapitre = self.remplacer('**Sur le graphe.** Le triangle', 'Le triangle')
        self.assertSeulement(self.verifier(chapitre), 'maths-graphe-exact')

    def test_texte_alternatif_avec_crochets_et_graphes_au_pluriel(self):
        chapitre = self.remplacer('![Graphe exact de y = x², aire 9](img/integ-graphe-ex2.svg)\n\n**Sur le graphe.** L\'aire vaut 9.',
                                  '![Graphe exact de y = x² sur [0 ; 3], aire 9](img/integ-graphe-ex2.svg)\n\n**Sur les graphes.** L\'aire vaut 9.')
        self.assertSeulement(self.verifier(chapitre))

    def test_exercice_sans_solution(self):
        chapitre = self.remplacer('Calculer l\'aire sous $x$ entre 0 et 1.\n\n**Solution**', 'Calculer l\'aire sous $x$ entre 0 et 1.\n\n**Réponse**')
        self.assertSeulement(self.verifier(chapitre), 'maths-solution')


class TestFinDeCours(BaseTest):
    def test_formule_pas_en_gras(self):
        chapitre = self.remplacer('  - $\\boldsymbol{\\int_0^1 x^n\\,\\mathrm{d}x = \\dfrac{1}{n+1}}$', '  - $\\int_0^1 x^n\\,\\mathrm{d}x = \\dfrac{1}{n+1}$')
        self.assertSeulement(self.verifier(chapitre), 'maths-retenir-gras')

    def test_formule_dans_la_phrase_d_une_puce(self):
        chapitre = self.remplacer('- Image mentale : des rectangles', '- On a $A = 1$ : des rectangles')
        self.assertSeulement(self.verifier(chapitre), 'maths-retenir-ligne')

    def test_texte_a_cote_de_la_formule_en_gras_est_un_avertissement(self):
        chapitre = self.remplacer('  - $\\boldsymbol{\\int_0^1 x^n\\,\\mathrm{d}x = \\dfrac{1}{n+1}}$', '  - $\\boldsymbol{\\int_0^1 x^n\\,\\mathrm{d}x = \\dfrac{1}{n+1}}$ si $\\boldsymbol{n > 0}$')
        rapport = self.verifier(chapitre)
        self.assertSeulement(rapport, 'maths-retenir-ligne')
        self.assertEqual(rapport.erreurs, [])

    def test_antiseche_sans_son_tableau(self):
        chapitre = self.remplacer('| Ce que je veux faire | Outil / formule | Section |', '| Action | Outil | Où |')
        self.assertSeulement(self.verifier(chapitre), 'maths-antiseche')

    def test_annuaire_pas_en_derniere_ligne(self):
        chapitre = CHAPITRE_MODELE + '- [Un autre lien](https://exemple.fr)\n'
        self.assertSeulement(self.verifier(chapitre), 'maths-ressources')

    def test_video_dans_le_corps_du_cours(self):
        chapitre = self.remplacer('On découpe l\'aire', '[Vidéo](https://www.youtube.com/watch?v=abc) On découpe l\'aire')
        self.assertSeulement(self.verifier(chapitre), 'maths-video')

    def test_video_integree(self):
        chapitre = self.remplacer('On découpe l\'aire', '<iframe src="x"></iframe>\n\nOn découpe l\'aire')
        self.assertSignale(self.verifier(chapitre), 'maths-video')


class TestFormules(BaseTest):
    def test_calcul_a_fraction_dans_la_phrase(self):
        chapitre = self.remplacer('On découpe l\'aire en rectangles fins.', 'On trouve $\\frac{600}{3{,}24} \\approx 185$ tr/min.')
        self.assertSeulement(self.verifier(chapitre), 'maths-fraction')

    def test_fraction_qui_nomme_une_fonction_permise(self):
        chapitre = self.remplacer('On découpe l\'aire en rectangles fins.', 'La fonction $\\frac{1}{x}$ et la relation $\\rho = \\frac{m}{V}$.')
        self.assertSeulement(self.verifier(chapitre))

    def test_est_calcul_a_fraction(self):
        self.assertTrue(cf.est_calcul_a_fraction('\\frac{16{,}25 - 10}{0{,}5} = 12{,}5'))
        self.assertTrue(cf.est_calcul_a_fraction('\\mu = \\frac{200}{10} = 20\\text{ min}'))
        self.assertFalse(cf.est_calcul_a_fraction('\\frac{1}{t}'))
        self.assertFalse(cf.est_calcul_a_fraction('\\rho = \\dfrac{4\\,m}{\\pi D^2 L}'))

    def test_question_d_enonce_permise(self):
        chapitre = self.remplacer('Calculer l\'aire sous $x$ entre 0 et 1.', 'Résoudre :\n\n1. $\\frac{x}{4} + 2 = 9$')
        self.assertSeulement(self.verifier(chapitre))

    def test_bloc_colle_au_texte(self):
        chapitre = self.remplacer('On intègre en remontant la dérivation.\n\n$$', 'On intègre en remontant la dérivation.\n$$')
        self.assertSeulement(self.verifier(chapitre), 'maths-espace')

    def test_bloc_suivi_sans_ligne_vide(self):
        chapitre = self.remplacer('= \\frac{1}{3}$$\n\n**Ce que', '= \\frac{1}{3}$$\n**Ce que')
        self.assertSeulement(self.verifier(chapitre), 'maths-espace')

    def test_point_decimal(self):
        chapitre = self.remplacer('$$m = 7{,}85 \\times 9', '$$m = 7.85 \\times 9')
        self.assertSeulement(self.verifier(chapitre), 'maths-virgule')


class TestMermaid(BaseTest):
    def test_schema_de_gauche_a_droite(self):
        chapitre = self.remplacer('flowchart TB\n    A["Rectangles', 'flowchart LR\n    A["Rectangles')
        self.assertSeulement(self.verifier(chapitre), 'mermaid-sens')

    def test_katex_dans_une_etiquette(self):
        chapitre = self.remplacer('A["Rectangles<br/>fins"]', 'A["$x^2$<br/>fins"]')
        self.assertSeulement(self.verifier(chapitre), 'mermaid-katex')

    def test_ligne_d_etiquette_trop_longue_est_un_avertissement(self):
        chapitre = self.remplacer('A["Rectangles<br/>fins"]', 'A["Des rectangles de plus en plus fins sous la courbe"]')
        rapport = self.verifier(chapitre)
        self.assertSeulement(rapport, 'mermaid-ligne-longue')
        self.assertEqual(rapport.erreurs, [])

    def test_parcours_aussi_de_haut_en_bas(self):
        depot = FauxDepot()
        self.addCleanup(depot.fermer)
        parcours = depot.racine / 'mathematiques' / 'parcours'
        parcours.mkdir(exist_ok=True)
        (parcours / 'fils.md').write_text(COURS_INFO + '\n```mermaid\nflowchart LR\n    A --> B\n```\n', encoding='utf-8')
        self.assertSeulement(depot.verifier(), 'mermaid-sens')


class TestDessins(BaseTest):
    def test_dessin_introuvable(self):
        chapitre = self.remplacer('(img/integ-tole.svg)', '(img/absent.svg)')
        self.assertSeulement(self.verifier(chapitre), 'svg-absent')

    def test_svg_mal_forme(self):
        rapport = self.verifier(svg=SVG_MODELE.replace('courbe bleue', 'x < 3'))
        self.assertSeulement(rapport, 'svg-invalide')

    def test_svg_sans_titre(self):
        self.assertSeulement(self.verifier(svg=SVG_MODELE.replace('<title>Dessin modèle</title>\n', '')), 'svg-titre')

    def test_svg_sans_fond_blanc(self):
        self.assertSeulement(self.verifier(svg=SVG_MODELE.replace('fill="#fff" stroke', 'fill="#111827" stroke')), 'svg-fond')

    def test_svg_avec_lien_externe(self):
        svg = SVG_MODELE.replace('</svg>', '<image href="https://exemple.fr/a.png"/></svg>')
        self.assertSeulement(self.verifier(svg=svg), 'svg-externe')

    def test_texte_trop_petit(self):
        self.assertSeulement(self.verifier(svg=SVG_MODELE.replace('font-size="14"', 'font-size="11"')), 'svg-texte-petit')

    def test_indice_plus_petit_permis(self):
        self.assertSeulement(self.verifier(svg=SVG_MODELE.replace('baseline-shift="sub" font-size="11"', 'baseline-shift="sub" font-size="9"')))

    def test_texte_trop_clair(self):
        self.assertSeulement(self.verifier(svg=SVG_MODELE.replace('fill="#2563eb"', 'fill="#9ca3af"')), 'svg-texte-clair')

    def test_couleur_heritee_d_un_groupe(self):
        svg = SVG_MODELE.replace('<text x="20" y="80" font-size="14" fill="#2563eb">courbe bleue</text>', '<g fill="#d1d5db"><text x="20" y="80" font-size="14">gris clair</text></g>')
        self.assertSeulement(self.verifier(svg=svg), 'svg-texte-clair')

    def test_texte_blanc_sur_forme_coloree_permis(self):
        self.assertSeulement(self.verifier(svg=SVG_MODELE.replace('fill="#2563eb"', 'fill="#fff"')))


class TestRapport(BaseTest):
    def test_json_et_resume_github(self):
        depot = FauxDepot(self.remplacer('# Pièges classiques', '# Pièges'))
        self.addCleanup(depot.fermer)
        sortie = depot.racine / 'rapport.json'
        resume = depot.racine / 'resume.md'
        import json
        import os
        ancien = os.environ.get('GITHUB_STEP_SUMMARY')
        os.environ['GITHUB_STEP_SUMMARY'] = str(resume)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(cf.main([str(depot.racine), '--json', str(sortie)]), 1)
        finally:
            if ancien is None:
                del os.environ['GITHUB_STEP_SUMMARY']
            else:
                os.environ['GITHUB_STEP_SUMMARY'] = ancien
        problemes = json.loads(sortie.read_text(encoding='utf-8'))
        self.assertIn('maths-sections', [p['code'] for p in problemes])
        self.assertIn('## Mise en forme des cours', resume.read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
