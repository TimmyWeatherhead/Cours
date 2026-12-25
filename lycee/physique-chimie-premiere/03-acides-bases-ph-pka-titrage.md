---
id: Timmy-PHY-1RE-ABAS-001
titre: Acides et bases, pH, pKa et titrages
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, physique-chimie, acide, base, pH, pKa, titrage, équivalence, Brønsted]
ordre: 3
resume: Selon Brønsted, un acide AH cède un proton H⁺ à l'eau (AH + H₂O → A⁻ + H₃O⁺) ; sa base conjuguée A⁻ le capte. Le pH vaut pH = −log[H₃O⁺]. La force d'un acide se mesure par sa constante d'acidité Ka et pKa = −log Ka. Un titrage dose une espèce par une réaction totale : à l'équivalence, C_A V_A = C_B V_E.
---

> **Fil rouge 2 (constitution et transformations de la matière)** · **Vient de** : [solutions et concentration C = n/V (1re)](01-quantite-matiere-solutions-avancees.md) · [équation bilan (2de)](../physique-chimie-seconde/04-reaction-chimique-equation-bilan.md) · **Sert à** : [cinétique chimique : suivi d'une réaction acide-base](04-cinetique-chimique.md) · [oxydoréduction : titrage redox](02-oxydoreduction-piles.md)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · partie « Constitution et transformations de la matière » : titrage direct, réaction support du titrage, équivalence, réactifs en proportions stœchiométriques

> **Au-delà du programme** · le titrage de première s'appuie sur une réaction d'oxydo-réduction avec changement de couleur. Les acides, les bases, le pH, la constante $K_a$ et le suivi au pH-mètre sont au programme de terminale. Le raisonnement à l'équivalence est le même.

**À la fin de ce cours, vous saurez :**

- passer du pH à la concentration en ions oxonium, et retour (exercices 1 et 2) ;
- calculer un pKa (exercice 3) ;
- trouver un volume équivalent (exercice 4) ;
- lire un pKa sur une courbe de titrage (exercice 5) ;
- doser un bain industriel et prendre une décision (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un acide cède un proton à l'eau

Selon la théorie de **Brønsted**, un **acide** est une espèce capable de céder un proton H⁺ ; une **base** est une espèce capable d'en capter. Dans l'eau, la réaction d'un acide AH s'écrit :

$$\text{AH} + \text{H}_2\text{O} \rightleftharpoons \text{A}^{-} + \text{H}_3\text{O}^{+}$$

L'espèce A⁻ est la **base conjuguée** de l'acide AH ; le couple se note **AH/A⁻**. Exemple : l'acide éthanoïque CH₃COOH (vinaigre) et sa base conjuguée l'ion éthanoate CH₃COO⁻.

![1. L'acide AH cède un proton H⁺ à l'eau : CH₃COOH + H₂O → CH₃COO⁻ + H₃O⁺. 2. La base conjuguée A⁻ capte un proton : CH₃COO⁻ + H⁺ → CH₃COOH. Constante d'acidité Ka et pKa = −log Ka](img/03-couple-acide-base.svg)

::: facile
Un acide cède un proton H⁺.
Une base capte un proton H⁺.
Ils forment un couple, noté AH (acide) / A⁻ (base).
Dans l'eau : AH + H₂O → A⁻ + H₃O⁺.
Exemple : le vinaigre CH₃COOH.
:::

## Le pH mesure la concentration en ions oxonium

En solution aqueuse, les ions H⁺ s'hydratent en ions **oxonium** H₃O⁺. Le **pH** (potentiel hydrogène) vaut :

$$\text{pH} = -\log[\text{H}_3\text{O}^{+}] \qquad \text{soit} \qquad [\text{H}_3\text{O}^{+}] = 10^{-\text{pH}}$$

- pH < 7 : solution **acide** ([H₃O⁺] > 10⁻⁷ mol/L) ;
- pH = 7 : solution **neutre** ;
- pH > 7 : solution **basique**.

Exemple : une solution d'acide chlorhydrique à 0,050 mol/L est totalement dissociée (acide fort), donc [H₃O⁺] = 0,050 mol/L et pH = −log(0,050) = 1,30.

![Échelle de pH de 0 à 14 : HCl à 0,050 mol/L a pH = 1,30 (point orange) ; eau pure pH = 7,0 ; NaOH à 0,025 mol/L a pH = 12,4 (point bleu). [H₃O⁺] = 10^(−pH)](img/03-echelle-ph.svg)

::: facile
Le pH va de 0 à 14 pour les solutions courantes.
pH sous 7 : la solution est acide, à 25 °C.
pH au-dessus de 7 : elle est basique.
Quand le pH baisse de 1, l'acidité est multipliée par 10.
:::

## La force d'un acide : Ka et pKa

Un acide faible ne se dissocie pas totalement : il s'établit un **équilibre** caractérisé par la **constante d'acidité** du couple AH/A⁻ :

$$K_a = \frac{[\text{A}^{-}]\,[\text{H}_3\text{O}^{+}]}{[\text{AH}]} \qquad \text{et} \qquad \text{p}K_a = -\log K_a$$

Plus $K_a$ est grand (plus pKa est petit), plus l'acide est fort. L'acide éthanoïque a pKa = 4,76, donc $K_a = 10^{-4{,}76} = 1{,}7 \times 10^{-5}$.

::: facile
Un acide fort cède tous ses ions H⁺.
Un acide faible en cède une partie.
Le pKa mesure cette force.
Plus le pKa est petit, plus l'acide est fort.
:::

## Le titrage dose une espèce en solution

Pour connaître la concentration $C_A$ d'un acide dans une solution inconnue, on le fait réagir avec une base de concentration connue $C_B$ (solution titrante), versée progressivement : c'est un **titrage**. La réaction support est totale :

$$\text{H}_3\text{O}^{+} + \text{HO}^{-} \to 2\,\text{H}_2\text{O}$$

À l'**équivalence** (volume versé $V_E$), les réactifs ont été introduits dans les proportions stœchiométriques :

$$C_A \, V_A = C_B \, V_E$$

::: facile
Titrer, c'est mesurer une concentration inconnue.
On verse goutte à goutte une solution connue.
À l'équivalence, tout l'acide a réagi.
Le pH saute d'un coup : on lit le volume versé.
:::

> **À retenir** : pH = −log[H₃O⁺] ; un acide faible a une constante d'acidité $K_a$ avec pKa = −log Ka ; à l'équivalence d'un titrage acide fort/base forte, $C_A V_A = C_B V_E$.

# Les formules

## Le pH

$$\text{pH} = -\log[\text{H}_3\text{O}^{+}]$$

**Ce que cela représente.**

- **Données.** La concentration en ions oxonium [H₃O⁺], en mol/L.
- **Résultat.** pH sans unité (entre 0 et 14 en solution aqueuse diluée).
- **Interprétation.** pH = 1,30 pour HCl 0,050 mol/L ; pH = 12,4 pour NaOH 0,025 mol/L (car [HO⁻] = 0,025, pOH = 1,60, pH = 14 − 1,60).
- **Piège.** Chaque unité de pH divise [H₃O⁺] par 10 : pH 3 → 10⁻³ mol/L.

## La constante d'acidité Ka et le pKa

$$K_a = \frac{[\text{A}^{-}]\,[\text{H}_3\text{O}^{+}]}{[\text{AH}]} \qquad \text{p}K_a = -\log K_a$$

**Ce que cela représente.**

- **Données.** Les concentrations à l'équilibre du couple AH/A⁻.
- **Résultat.** $K_a$ sans unité (en pratique) ; pKa sans unité.
- **Interprétation.** pKa = 4,76 pour CH₃COOH/CH₃COO⁻ ; plus pKa est faible, plus l'acide est fort (HCl : pKa ≈ −7, acide fort, totalement dissocié).

::: demonstration Le lien entre Ka et pKa
**Données.** La constante d'acidité $K_a$ d'un couple AH/A⁻.

**On cherche.** pKa.

**Raisonnement.** Démonstration directe : par définition, pKa = −log Ka, donc Ka = 10^(−pKa).
**Étape 1, définition.** pKa = −log₁₀ Ka.

:::: calcul De Ka à pKa et retour
- [4] Par définition, $\text{p}K_a = -\log K_a$.
- [3] On change de signe : $\log K_a = -\text{p}K_a$.
- [2] On prend la puissance de 10 des deux côtés : $10^{\log K_a} = 10^{-\text{p}K_a}$.
- [1] Donc $K_a = 10^{-\text{p}K_a}$.
::::

**Conclusion.** $\text{p}K_a = -\log K_a$ ; pour pKa = 4,76, $K_a = 10^{-4{,}76} = 1{,}7 \times 10^{-5}$.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf)
:::

## L'équivalence d'un titrage acide fort / base forte

À l'équivalence, $n(\text{H}_3\text{O}^{+})_{\text{initial}} = n(\text{HO}^{-})_{\text{versé}}$, soit :

$$C_A \, V_A = C_B \, V_E \qquad \text{donc} \qquad V_E = \frac{C_A \, V_A}{C_B}$$

**Ce que cela représente.**

- **Données.** $C_A$ (inconnue), $V_A$ (volume de l'échantillon prélevé), $C_B$ connue.
- **Méthode.** Repérer le saut de pH sur la courbe pH = f(V) (méthode des tangentes parallèles) ou utiliser l'indicateur coloré dont la zone de virage encadre le saut.
- **Résultat.** $V_E$, puis $C_A = C_B V_E / V_A$.
- **Interprétation.** Pour 20,0 mL de HCl à 0,050 mol/L titré par NaOH à 0,10 mol/L : $V_E = 0{,}050 \times 0{,}0200/0{,}10 = 0{,}0100$ L = 10,0 mL.

::: demonstration La relation à l'équivalence C_A V_A = C_B V_E
**Données.** Titrage d'un volume $V_A$ d'acide fort à $C_A$ par une base forte à $C_B$ ; réaction $\text{H}_3\text{O}^{+} + \text{HO}^{-} \to 2\,\text{H}_2\text{O}$ (stœchiométrie 1:1).

**On cherche.** La relation entre $C_A$, $V_A$, $C_B$, $V_E$.

**Raisonnement.** Démonstration directe : à l'équivalence, les quantités de matière des deux réactifs sont égales (coefficients 1 et 1).
**Étape 1, quantités de matière.** $n(\text{H}_3\text{O}^{+}) = C_A V_A$ (acide fort, totalement dissocié) ; $n(\text{HO}^{-}) = C_B V_E$.

:::: calcul Égalité des réactifs à l'équivalence
- [4] La réaction consomme H₃O⁺ et HO⁻ en proportions 1:1.
- [3] À l'équivalence, ils sont entièrement consommés tous les deux.
- [2] Donc $n(\text{H}_3\text{O}^{+}) = n(\text{HO}^{-})$.
- [1] D'où $C_A V_A = C_B V_E$.
::::

**Conclusion.** $C_A V_A = C_B V_E$, donc $V_E = C_A V_A / C_B$ et $C_A = C_B V_E / V_A$ (volumes dans la même unité).

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf)
:::

## Approfondissement : la relation de Henderson-Hasselbalch

Pour un acide faible, à la **demi-équivalence** ($V = V_E/2$), la moitié de AH a réagi : $[\text{A}^{-}] = [\text{AH}]$, donc $K_a = [\text{H}_3\text{O}^{+}]$ et :

$$\text{pH} = \text{p}K_a + \log\frac{[\text{A}^{-}]}{[\text{AH}]}$$

Cette relation permet de lire le pKa directement sur la courbe de titrage d'un acide faible : au point de demi-équivalence, pH = pKa.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| AH / A⁻ | couple acide/base | CH₃COOH / CH₃COO⁻ |
| [H₃O⁺] | concentration en ions oxonium (mol/L) | 0,050 mol/L dans HCl 0,050 mol/L |
| pH | −log[H₃O⁺] | 1,30 pour le bain acide |
| $K_a$, pKa | constante d'acidité et son −log | pKa = 4,76 pour l'acide éthanoïque |
| $V_E$ | volume équivalent (mL) | 10,0 mL dans l'exemple travaillé |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ici, les concentrations s'expriment en mol/L (usuel) ou en $\text{mol/m}^3$ (SI) ; le **pH** et le **pKa** sont sans unité.

**Exemple — titrage du bain acide de décapage de la cellule de palettisation.** On prélève $V_A = 20{,}0\,\text{mL}$ d'acide, titré par NaOH à $C_B = 0{,}10\,\text{mol/L}$ ; le volume équivalent lu est $V_E = 10{,}0\,\text{mL}$. On convertit **avant** de calculer : $V_A = 0{,}0200\,\text{L}$ et $V_E = 0{,}0100\,\text{L}$. Calcul : $C_A = C_B\,V_E/V_A = 0{,}10 \times 0{,}0100/0{,}0200 = 0{,}050\,\text{mol/L}$. **Vérification en SI** : $C_B = 100\,\text{mol/m}^3$, $V_E = 1{,}00 \times 10^{-5}\,\text{m}^3$, $V_A = 2{,}00 \times 10^{-5}\,\text{m}^3$ donnent $C_A = 100 \times 1{,}00 \times 10^{-5}/2{,}00 \times 10^{-5} = 50\,\text{mol/m}^3 = 0{,}050\,\text{mol/L}$ ✓. Le pH du bain vaut $\text{pH} = -\log 0{,}050 = 1{,}30$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\text{pH} = -\log[\text{H}_3\text{O}^{+}]$ | $[\text{H}_3\text{O}^{+}]$ en mol/L | pH sans unité (logarithme d'un rapport) ✓ |
| $K_a = [\text{A}^{-}][\text{H}_3\text{O}^{+}]/[\text{AH}]$ ; $\text{p}K_a = -\log K_a$ | concentrations en mol/L | $K_a$ sans unité (en pratique) ; pKa sans unité ✓ |
| $C_A\,V_A = C_B\,V_E$ ; $V_E = C_A V_A/C_B$ | $C$ en mol/L, $V$ en L | $(\text{mol/L}) \times \text{L} = \text{mol}$ des deux côtés ✓ |
| $\text{pH} = \text{p}K_a + \log([\text{A}^{-}]/[\text{AH}])$ | concentrations en mol/L | logarithme d'un rapport sans unité ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $C \times V$ exige $V$ en litres si $C$ est en mol/L. Une donnée arrivée en mL se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["1re ch1 : solutions<br/>C = n/V"] --> B["1re ch3 : acides/bases<br/>pH, pKa, titrage"]
    C["2de : équation bilan<br/>réaction totale"] --> B
    B --> D["ch4 : cinétique<br/>suivi pH d'une réaction"]
    B --> E["ch2 : titrage redox<br/>à l'équivalence"]
```

Le chapitre [01](01-quantite-matiere-solutions-avancees.md) donnait la concentration $C = n/V$ d'une solution ; ce chapitre l'applique au dosage : on cherche précisément cette concentration inconnue par un titrage. L'équation bilan du [cours de 2de](../physique-chimie-seconde/04-reaction-chimique-equation-bilan.md) devient ici la réaction support du titrage, totale et rapide.

Ce cours sert au [chapitre 04](04-cinetique-chimique.md) (on peut suivre une réaction acide-base par son pH au cours du temps). Il sert aussi au [chapitre 02](02-oxydoreduction-piles.md) (les titrages redox fonctionnent sur le même principe d'équivalence).

# Exemple travaillé

**On titre V_A = 20,0 mL d'une solution d'acide chlorhydrique HCl à C_A = 0,050 mol/L par une solution de soude NaOH à C_B = 0,10 mol/L.** Quel est le volume équivalent V_E ? Quel est le pH initial ?

**Étape 1, le pH initial.** HCl est un acide fort, totalement dissocié : [H₃O⁺] = C_A = 0,050 mol/L.

$$\text{pH}_{initial} = -\log(0{,}050) = 1{,}30$$

**Étape 2, le volume équivalent.** À l'équivalence, $C_A V_A = C_B V_E$ :

$$V_E = \frac{C_A \, V_A}{C_B} = \frac{0{,}050 \times 0{,}0200}{0{,}10} = 0{,}0100\ \text{L} = 10{,}0\ \text{mL}$$

**Étape 3, le pH à l'équivalence.** Tout l'acide a réagi avec la soude : la solution ne contient plus que NaCl (neutre), donc pH = 7,0.

**Étape 4, la courbe.** On verse la soude mL par mL et on relève le pH :

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

C_A, C_B, V_A = 0.050, 0.10, 0.0200
V_E = C_A * V_A / C_B
print("pH initial = -log(0,050) =", fr(-math.log10(0.050), 2))
print("V_E = C_A.V_A/C_B =", fr(V_E * 1000, 1), "mL")
print("pH a l'equivalence = 7,0 (acide fort / base forte)")
for V in (0.0, 5.0, 9.9, 10.0, 10.1, 15.0, 20.0):
    Vt = V_A + V / 1000
    if V < V_E * 1000 - 1e-9:
        h = (C_A * V_A - C_B * V / 1000) / Vt
        ph = -math.log10(h)
    elif abs(V - V_E * 1000) < 1e-9:
        ph = 7.0
    else:
        oh = (C_B * V / 1000 - C_A * V_A) / Vt
        ph = 14 + math.log10(oh)
    print("V =", fr(V, 1), "mL -> pH =", fr(ph, 2))
```

![Courbe de titrage exacte pH = f(V) : 20,0 mL de HCl 0,050 mol/L titrés par NaOH 0,10 mol/L ; V_E = 10,0 mL (saut de pH), pH initial = 1,30, pH à l'équivalence = 7,0](img/03-courbe-titrage.svg)

**Sur le graphe.**

- **Allure.** Le pH démarre à 1,30, augmente lentement, puis **saute** brutalement autour de V_E = 10,0 mL, et termine vers pH ≈ 12,3.
- **Lecture.** Le point d'équivalence se lit au milieu du saut vertical : $V_E = 10{,}0$ mL et pH = 7,0 ✓ (étape 2).
- **Interprétation.** C'est le saut de pH qui repère l'équivalence. Un indicateur coloré (bleu de bromothymol, zone de virage 6,0-7,6, ou phénolphtaléine, 8,2-10,0) change de couleur dans ce saut.

# Pièges classiques

> **Piège classique** : confondre pH et [H₃O⁺], ou oublier le signe « − » dans pH = −log[H₃O⁺]. Avec [H₃O⁺] = 10⁻² mol/L, pH = 2 (pas −2). **Détection** : pH est toujours positif en solution aqueuse diluée ; [H₃O⁺] = 10^(−pH) redonne la concentration.

> **Piège n°2** : appliquer C_A V_A = C_B V_E avec des volumes en mL d'un côté et en L de l'autre. La relation est homogène : les deux volumes dans la **même unité** (mL des deux côtés, ou L). Exemple : $V_A = 20{,}0$ en mL et $V_E = 0{,}0100$ en L. On trouve alors $C_A = 5{,}0 \times 10^{-5}$ mol/L au lieu de 0,050 mol/L, mille fois trop peu. **Détection** : écrire l'unité à côté de chaque volume et convertir avant.

> **Piège n°3** : croire qu'à l'équivalence le pH vaut toujours 7. C'est vrai pour un acide **fort** titré par une base **forte** ; pour un acide faible, le pH à l'équivalence est > 7 (la base conjuguée A⁻ réagit avec l'eau). **Détection** : regarder la force de l'acide titré avant de conclure.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — pH d'une solution acide

**Difficulté : 1/5**

Une solution a pour concentration en ions oxonium $[\text{H}_3\text{O}^{+}] = 1{,}0 \times 10^{-2}$ mol/L. Calculer son pH. La solution est-elle acide, neutre ou basique ?

**Solution**

$$\text{pH} = -\log(1{,}0 \times 10^{-2}) = 2{,}0$$

pH = 2,0 < 7 : la solution est **acide**.

::: demonstration
**Données.** $[\text{H}_3\text{O}^{+}] = 1{,}0 \times 10^{-2}$ mol/L.

**On cherche.** pH.

**Raisonnement.** Démonstration directe : pH = −log[H₃O⁺] = −log(10⁻²) = 2.

**Conclusion.** pH = 2,0 ; solution acide (pH < 7).
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

h = 1.0e-2
print("pH = -log(1,0x10^-2) =", fr(-math.log10(h), 2), ";  acide car pH < 7")
```

## Exercice 2 — Concentration connaissant le pH

**Difficulté : 2/5**

Une solution de détergent a un pH = 5,3. Quelle est sa concentration en ions oxonium ?

**Solution**

$$[\text{H}_3\text{O}^{+}] = 10^{-\text{pH}} = 10^{-5{,}3} = 5{,}0 \times 10^{-6}\ \text{mol/L}$$

Vérification : pH = −log(5,0×10⁻⁶) = 6 − log(5,0) = 6 − 0,70 = 5,3 ✓. La solution est acide (pH < 7).

::: demonstration
**Données.** pH = 5,3.

**On cherche.** [H₃O⁺].

**Raisonnement.** Démonstration directe : [H₃O⁺] = 10^(−pH).

**Conclusion.** $[\text{H}_3\text{O}^{+}] = 5{,}0 \times 10^{-6}$ mol/L.
:::

```python run
import math
ph = 5.3
h = 10 ** (-ph)
print("[H3O+] = 10^-5,3 =", format(h, ".1e").replace(".", ","), "mol/L")
```

## Exercice 3 — pKa de l'acide éthanoïque

**Difficulté : 3/5**

La constante d'acidité du couple CH₃COOH/CH₃COO⁻ vaut $K_a = 1{,}8 \times 10^{-5}$. Calculer pKa. L'acide est-il fort ou faible ?

**Solution**

$$\text{p}K_a = -\log(1{,}8 \times 10^{-5}) = 5 - \log(1{,}8) = 5 - 0{,}26 = 4{,}74$$

Vérification : $10^{-4{,}74} = 1{,}8 \times 10^{-5}$ ✓. pKa = 4,74 > 0 : l'acide éthanoïque est un acide **faible** (partiellement dissocié).

::: demonstration
**Données.** $K_a = 1{,}8 \times 10^{-5}$.

**On cherche.** pKa.

**Raisonnement.** Démonstration directe : pKa = −log Ka = −(log 1,8 + log 10⁻⁵) = −(0,26 − 5) = 4,74.

**Conclusion.** pKa = 4,74 ; acide faible.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

Ka = 1.8e-5
pKa = -math.log10(Ka)
print("pKa = -log(1,8x10^-5) =", fr(pKa, 2), ";  acide faible car pKa > 0")
```

## Exercice 4 — Volume équivalent d'un titrage

**Difficulté : 3/5**

On titre $V_A = 25{,}0$ mL d'acide chlorhydrique à $C_A = 0{,}040$ mol/L par de la soude à $C_B = 0{,}10$ mol/L. Calculer le volume équivalent $V_E$.

**Solution**

$$V_E = \frac{C_A \, V_A}{C_B} = \frac{0{,}040 \times 25{,}0}{0{,}10} = 10{,}0\ \text{mL}$$

(volumes en mL des deux côtés). Vérification : $n(\text{H}_3\text{O}^{+}) = 0{,}040 \times 0{,}0250 = 1{,}0 \times 10^{-3}$ mol et $n(\text{HO}^{-}) = 0{,}10 \times 0{,}0100 = 1{,}0 \times 10^{-3}$ mol ✓.

::: demonstration
**Données.** $C_A = 0{,}040$ mol/L ; $V_A = 25{,}0$ mL ; $C_B = 0{,}10$ mol/L.

**On cherche.** $V_E$.

**Raisonnement.** Démonstration directe : à l'équivalence $C_A V_A = C_B V_E$.

**Conclusion.** $V_E = 10{,}0$ mL. Unités : (mol/L × mL)/(mol/L) = mL ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

C_A, V_A, C_B = 0.040, 25.0, 0.10
V_E = C_A * V_A / C_B
print("V_E = C_A.V_A/C_B =", fr(V_E, 1), "mL")
print("verif : n(H3O+) =", fr(C_A * V_A / 1000, 6), "mol = n(HO-) =",
      fr(C_B * V_E / 1000, 6), "mol")
```

## Exercice 5 — pH à la demi-équivalence d'un acide faible

**Difficulté : 4/5**

On titre 20,0 mL d'acide éthanoïque à 0,050 mol/L par de la soude à 0,10 mol/L. Le pKa du couple vaut 4,76.

1. Calculer $V_E$.
2. À la demi-équivalence ($V = V_E/2$), que vaut le pH ? Justifier avec la relation de Henderson (section Approfondissement).

**Solution**

1. $V_E = C_A V_A / C_B = 0{,}050 \times 20{,}0 / 0{,}10 = 10{,}0$ mL.
2. À $V = V_E/2 = 5{,}0$ mL, la moitié de l'acide a réagi : $[\text{A}^{-}] = [\text{AH}]$. La relation de Henderson donne pH = pKa + log(1) = pKa :

$$\text{pH} = 4{,}76$$

C'est la méthode graphique de lecture du pKa sur une courbe de titrage d'acide faible.

::: demonstration
**Données.** $C_A = 0{,}050$ mol/L ; $V_A = 20{,}0$ mL ; $C_B = 0{,}10$ mol/L ; pKa = 4,76.

**On cherche.** $V_E$ et le pH à la demi-équivalence.

**Raisonnement.** Démonstration directe : $V_E = C_A V_A/C_B$ ; à la demi-équivalence, [A⁻] = [AH], donc Ka = [H₃O⁺] et pH = pKa.

**Conclusion.** $V_E = 10{,}0$ mL ; pH = 4,76 à V = 5,0 mL.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

C_A, V_A, C_B = 0.050, 20.0, 0.10
V_E = C_A * V_A / C_B
print("V_E =", fr(V_E, 1), "mL ;  demi-equivalence V =", fr(V_E / 2, 1), "mL")
print("pH a la demi-equivalence = pKa = 4,76  (car [A-] = [AH])")
```

## Exercice 6 — Dosage d'un bain acide industriel

**Difficulté : 4/5**

Pour contrôler un bain de décapage, on prélève $V_A = 10{,}0$ mL que l'on titre par une soude à $C_B = 0{,}20$ mol/L. Le virage de l'indicateur est obtenu pour $V_E = 12{,}5$ mL. Quelle est la concentration en acide du bain ?

**Solution**

$$C_A = \frac{C_B \, V_E}{V_A} = \frac{0{,}20 \times 12{,}5}{10{,}0} = 0{,}25\ \text{mol/L}$$

Vérification : $n(\text{H}_3\text{O}^{+}) = 0{,}25 \times 0{,}0100 = 2{,}5 \times 10^{-3}$ mol et $n(\text{HO}^{-}) = 0{,}20 \times 0{,}0125 = 2{,}5 \times 10^{-3}$ mol ✓. Le bain est à 0,25 mol/L d'acide.

::: demonstration
**Données.** $V_A = 10{,}0$ mL ; $C_B = 0{,}20$ mol/L ; $V_E = 12{,}5$ mL.

**On cherche.** $C_A$.

**Raisonnement.** Démonstration directe : de $C_A V_A = C_B V_E$, on isole $C_A = C_B V_E / V_A$.

**Conclusion.** $C_A = 0{,}25$ mol/L. Unités : (mol/L × mL)/mL = mol/L ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

V_A, C_B, V_E = 10.0, 0.20, 12.5
C_A = C_B * V_E / V_A
print("C_A = C_B.V_E/V_A =", fr(C_A, 2), "mol/L")
print("verif : n(H3O+) =", fr(C_A * V_A / 1000, 4), "mol = n(HO-) =",
      fr(C_B * V_E / 1000, 4), "mol")
```

## Exercice 7 — Contrôle du bain de décapage de la cellule de palettisation (exercice pivot : titrage en atelier)

**Difficulté : 5/5**

Dans la cellule de palettisation, les caisses sont décapées dans un bain d'acide chlorhydrique. On prélève $V_A = 10{,}0$ mL de bain que l'on dilue dans un bécher, et on titre par une soude à $C_B = 0{,}10$ mol/L. Le saut de pH est repéré à $V_E = 18{,}0$ mL.

![1. Le montage de titrage : burette de NaOH 0,10 mol/L, bécher de 10,0 mL de bain, pH-mètre. 2. La courbe pH = f(V) : saut à V_E = 18,0 mL ; C_acide = 0,10 × 18,0/10,0 = 0,18 mol/L](img/03-pivot-titrage.svg)

**Rappel.** La concentration se calcule par $C = n/V$ ([solutions, chapitre 01](01-quantite-matiere-solutions-avancees.md)) ; la réaction support du titrage est l'équation bilan $\text{H}_3\text{O}^{+} + \text{HO}^{-} \to 2\,\text{H}_2\text{O}$ ([équation bilan, cours de 2de](../physique-chimie-seconde/04-reaction-chimique-equation-bilan.md)).

1. Quelle est la concentration $C_A$ du bain en acide ?
2. Quelle quantité de matière d'ions H₃O⁺ contenait le prélèvement de 10,0 mL ?
3. Le fabricant préconise de renouveler le bain quand sa concentration descend sous 0,15 mol/L. Faut-il renouveler le bain ? Justifier.

**Solution**

1. **Concentration du bain.**

$$C_A = \frac{C_B \, V_E}{V_A} = \frac{0{,}10 \times 18{,}0}{10{,}0} = 0{,}18\ \text{mol/L}$$

2. **Quantité d'ions H₃O⁺ dans le prélèvement.**

$$n(\text{H}_3\text{O}^{+}) = C_A \times V_A = 0{,}18 \times 0{,}0100 = 1{,}8 \times 10^{-3}\ \text{mol}$$

   Vérification : $n(\text{HO}^{-})_{versé} = 0{,}10 \times 0{,}0180 = 1{,}8 \times 10^{-3}$ mol ✓.

3. **Décision.** Le bain est à 0,18 mol/L, au-dessus du seuil 0,15 mol/L : **on garde le bain** (il reste assez d'acide pour décaper). Si un titrage ultérieur donnait C_A < 0,15 mol/L, il faudrait renouveler.

::: demonstration
**Données.** $V_A = 10{,}0$ mL ; $C_B = 0{,}10$ mol/L ; $V_E = 18{,}0$ mL ; seuil 0,15 mol/L.

**On cherche.** $C_A$, $n(\text{H}_3\text{O}^{+})$, et la décision.

**Raisonnement.** Démonstration directe : $C_A = C_B V_E / V_A$ à l'équivalence (réaction 1:1), puis $n = C_A V_A$, puis comparaison au seuil.
**Étape 1, concentration.** $C_A = 0{,}10 \times 18{,}0/10{,}0 = 0{,}18$ mol/L.
**Étape 2, quantité.** $n = 0{,}18 \times 0{,}0100 = 1{,}8 \times 10^{-3}$ mol.
**Étape 3, décision.** 0,18 > 0,15 : le bain est conservé.

**Conclusion.** $C_A = 0{,}18$ mol/L ; $n(\text{H}_3\text{O}^{+}) = 1{,}8 \times 10^{-3}$ mol ; bain à garder. Unités : mol/L, mol ✓.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf)
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

V_A, C_B, V_E = 10.0, 0.10, 18.0
C_A = C_B * V_E / V_A
n = C_A * V_A / 1000
print("C_A = C_B.V_E/V_A =", fr(C_A, 2), "mol/L")
print("n(H3O+) = C_A.V_A =", format(n, ".1e").replace(".", ","), "mol")
print("seuil 0,15 mol/L :", fr(C_A, 2), "> 0,15 -> bain conserve")
```

**Sur le schéma.**

- **Interprétation.** La courbe pH = f(V) montre le saut de pH à $V_E = 18{,}0$ mL. La burette contient la soude à 0,10 mol/L et le bécher le prélèvement de 10,0 mL de bain. La concentration lue, 0,18 mol/L, dépasse le seuil de renouvellement 0,15 mol/L.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que fait un acide selon Brønsted ?
2. Quel est le pH d'une solution où $[\text{H}_3\text{O}^{+}] = 10^{-3}\,\text{mol/L}$ ?
3. Que se passe-t-il à l'équivalence ?
4. De deux acides, pKa 3 et pKa 5, lequel est le plus fort ?
5. Le pH à l'équivalence vaut-il toujours 7 ?

**Solution**

1. Il cède un ion H⁺. La base en capte un. À revoir : [Un acide cède un proton à l'eau](#un-acide-cede-un-proton-a-l-eau).
2. $-\log(10^{-3}) = 3$ : la solution est acide. À revoir : [Le pH mesure la concentration en ions oxonium](#le-ph-mesure-la-concentration-en-ions-oxonium).
3. Les deux réactifs ont été apportés dans les proportions de l'équation : il ne reste ni l'un ni l'autre. À revoir : [L'équivalence d'un titrage acide fort / base forte](#l-equivalence-d-un-titrage-acide-fort-base-forte).
4. Celui de pKa 3 : son $K_a$ est plus grand. À revoir : [La force d'un acide : Ka et pKa](#la-force-d-un-acide-ka-et-pka).
5. Non. C'est vrai pour un acide fort titré par une base forte, à 25 °C. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Acide selon Brønsted : cède H⁺ à l'eau :
  - $\boldsymbol{\text{AH} + \text{H}_2\text{O} \rightleftharpoons \text{A}^{-} + \text{H}_3\text{O}^{+}}$
- Le pH et son inverse :
  - $\boldsymbol{\text{pH} = -\log[\text{H}_3\text{O}^{+}] \qquad [\text{H}_3\text{O}^{+}] = 10^{-\text{pH}}}$
- Constante d'acidité du couple AH/A⁻ :
  - $\boldsymbol{K_a = \dfrac{[\text{A}^{-}]\,[\text{H}_3\text{O}^{+}]}{[\text{AH}]} \qquad \text{p}K_a = -\log K_a}$
- À l'équivalence d'un titrage acide fort / base forte (réaction 1:1) :
  - $\boldsymbol{C_A \, V_A = C_B \, V_E \qquad V_E = \dfrac{C_A V_A}{C_B}}$
- Acide faible à la demi-équivalence : pH = pKa (relation de Henderson).
- Image mentale : le titrage est une « pesée chimique » — on verse la base jusqu'à neutraliser tout l'acide, le saut de pH dit « c'est fini ».

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| pH d'une solution | pH = −log[H₃O⁺] | Exercice 1 |
| [H₃O⁺] connaissant le pH | [H₃O⁺] = 10^(−pH) | Exercice 2 |
| pKa d'un couple | pKa = −log Ka | Exercice 3 |
| Volume équivalent | $V_E = C_A V_A / C_B$ (mêmes unités) | Exemple, exercice 4 |
| pH à la demi-équivalence (acide faible) | pH = pKa | Exercice 5 |
| Concentration dosée | $C_A = C_B V_E / V_A$ | Exercices 6-7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de physique-chimie de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/43/2/spe635_annexe_1063432.pdf) : titrage et relation à l'équivalence.
- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : acides, bases, pH, constante d'acidité et suivi pH-métrique.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « pH as a Measure of Acid and Base Properties » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Chemical/ph.html) : définition du pH et exemples.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Acid-Base Reactions » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Chemical/acidbase.html) : réaction entre un acide et une base.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — acides et bases selon Brønsted, pH et pKa, cours de première](https://www.youtube.com/results?search_query=acides+bases+Br%C3%B8nsted+pH+pKa+cours+premi%C3%A8re)
- [YouTube — titrage acide-base, courbe pH et volume équivalent](https://www.youtube.com/results?search_query=titrage+acide+base+courbe+pH+volume+%C3%A9quivalent+V_E)
- [Équation bilan — cours de 2de](../physique-chimie-seconde/04-reaction-chimique-equation-bilan.md)
