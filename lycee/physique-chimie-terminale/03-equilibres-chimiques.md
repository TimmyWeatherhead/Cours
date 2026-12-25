---
id: Timmy-PHY-TLE-ECHI-001
titre: Équilibres chimiques : quotient de réaction et constante d'équilibre
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, physique-chimie, équilibre chimique, quotient de réaction, constante d'équilibre, pKa, critère d'évolution, taux d'avancement]
ordre: 3
resume: Toute réaction chimique atteint un état d'équilibre caractérisé par la constante d'équilibre K, valeur du quotient de réaction Q_r à l'équilibre. Le critère d'évolution (Q_r < K : sens direct ; Q_r > K : sens inverse) prévoit le sens d'évolution, et le taux d'avancement final τ = x_f/x_max caractérise un équilibre (τ < 1). En atelier, ce chapitre sert à prévoir si un bain de traitement atteindra le pH exigé.
---

> **Fil rouge 2 (constitution et transformations de la matière)** · **Vient de** : [synthèses organiques et rendement](02-syntheses-organiques.md) · [acides, bases, pH et pKa (1re)](../physique-chimie-premiere/03-acides-bases-ph-pka-titrage.md) · **Sert à** : [titrages et suivi cinétique](04-titrages-suivi-cinetique.md)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Constitution et transformations de la matière » : état final d'un système, taux d'avancement final, quotient de réaction, constante d'équilibre, critère d'évolution spontanée, constante d'acidité, solution tampon

**À la fin de ce cours, vous saurez :**

- calculer un quotient de réaction (exercice 1) ;
- prévoir le sens d'évolution (exercices 2 et 5) ;
- calculer un taux d'avancement final (exercices 3 et 6) ;
- calculer le pH d'un acide faible (exercice 4) ;
- régler le pH d'un bain et décider (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une réaction « totale » est un cas particulier

En seconde, vous avez mené des réactions « totales » : le réactif limitant disparaît, $x_f = x_{max}$. En réalité, la plupart des réactions sont **limites** : réactifs et produits coexistent à l'état final. L'état du système cesse d'évoluer macroscopiquement quand la réaction directe et la réaction inverse se compensent : c'est l'**état d'équilibre chimique**.

![1. Échelle du quotient de réaction : à gauche de K, Q_r < K, le système évolue dans le sens direct (formation des produits) ; à droite, Q_r > K, sens inverse ; en K, équilibre. 2. L'état final contient toujours réactifs et produits : τ = x_f/x_max < 1](img/03-quotient-criteres.svg)

À l'atelier GMP, le bain de décapage des pièces repose sur un équilibre acide-base ; prévoir la concentration finale en ions H₃O⁺ dit si le bain décape encore assez vite.

::: facile
Une réaction atteint souvent un équilibre.
À l'équilibre, il reste des réactifs et des produits.
Le quotient de réaction Q_r se compare à K.
Si Q_r est plus petit que K, la réaction avance.
La constante K caractérise l'équilibre à une température donnée.
:::

## Le quotient de réaction Q_r et la constante K

Pour une réaction d'équation $a\,A + b\,B \rightleftharpoons c\,C + d\,D$, le **quotient de réaction** vaut :

$$Q_r = \frac{([C]/C^{\circ})^{c} \times ([D]/C^{\circ})^{d}}{([A]/C^{\circ})^{a} \times ([B]/C^{\circ})^{b}}$$

avec $C^{\circ} = 1\ \text{mol/L}$ la concentration standard (qui rend $Q_r$ sans unité). À l'état d'équilibre, $Q_r$ prend une valeur fixe, la **constante d'équilibre** :

$$K = Q_{r,\text{éq}}$$

$K$ ne dépend que de la température : elle caractérise la réaction, pas les quantités initiales.

::: facile
Le quotient compare les produits aux réactifs.
Au début, il est souvent petit.
Il évolue jusqu'à la valeur K.
À ce moment, les quantités ne changent plus.
K dépend seulement de la température.
:::

> **À retenir** : à l'équilibre, $Q_r = K$. Avant l'équilibre, on compare $Q_{r,i}$ à $K$ : plus petit, sens direct ; plus grand, sens inverse. L'état final d'un équilibre contient toujours réactifs et produits ($\tau = x_f/x_{max} < 1$).

# Les formules

## Le quotient de réaction : Q_r = Π (c_i/C°)^ν_i

**Ce que cela représente.**

- **Données.** Les concentrations à l'instant considéré des espèces en solution (mol/L), les coefficients stœchiométriques.
- **Méthode.** Produits au numérateur, réactifs au dénominateur, chaque concentration divisée par $C^{\circ}$ et élevée à son coefficient.
- **Résultat.** $Q_r$ sans unité.
- **Interprétation.** $Q_r$ mesure « où en est » la réaction : très petit au départ (pas de produits), il croît dans le sens direct jusqu'à $K$.

::: demonstration Le quotient de réaction est sans unité
**Données.** Une réaction $a\,A + b\,B \rightleftharpoons c\,C + d\,D$ en solution, $C^{\circ} = 1\ \text{mol/L}$.

**On cherche.** Montrer que $Q_r = \prod (c_i/C^{\circ})^{\nu_i}$ est sans unité.

**Raisonnement.** Démonstration directe : chaque rapport $c_i/C^{\circ}$ est un rapport de deux concentrations, donc sans unité.
**Étape 1, rapport standard.** $c_i/C^{\circ}$ : (mol/L)/(mol/L) = sans unité.

:::: calcul Homogénéité de Q_r
- [4] Chaque facteur $(c_i/C^{\circ})^{\nu_i}$ est sans unité, quelle que soit la puissance $\nu_i$.
- [3] Le produit et le quotient de facteurs sans unité restent sans unité.
- [2] $Q_r = \dfrac{([C]/C^{\circ})^{c}([D]/C^{\circ})^{d}}{([A]/C^{\circ})^{a}([B]/C^{\circ})^{b}}$.
- [1] $Q_r$ est sans unité ✓.
::::

**Conclusion.** $Q_r$ est un nombre sans unité, ce qui permet de le comparer directement à $K$.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf)
:::

## La constante d'équilibre : K = Q_r,éq

À l'état d'équilibre, le quotient de réaction cesse d'évoluer et vaut $K$ :

$$K = Q_{r,\text{éq}}$$

**Ce que cela représente.**

- **Données.** Les concentrations à l'équilibre de toutes les espèces.
- **Résultat.** $K$ sans unité, propre à la réaction et à la température.
- **Interprétation.** $K \gg 1$ : équilibre très déplacé vers les produits (réaction quasi totale) ; $K \ll 1$ : très peu de produits ; $K \approx 1$ : réactifs et produits en quantités comparables.

## Le critère d'évolution : comparer Q_r,i à K

À l'instant initial (ou à tout instant), on calcule $Q_{r,i}$ avec les concentrations courantes :

$$Q_{r,i} < K : \text{ sens direct} \qquad Q_{r,i} > K : \text{ sens inverse} \qquad Q_{r,i} = K : \text{ équilibre}$$

**Ce que cela représente.**

- **Données.** $Q_{r,i}$ à l'instant $t$ et $K$ à la température du système.
- **Résultat.** Le sens d'évolution spontanée du système.
- **Interprétation.** Si $Q_{r,i} < K$, la réaction forme des produits ($Q_r$ augmente) jusqu'à atteindre $K$ ; si $Q_{r,i} > K$, elle consomme des produits ($Q_r$ diminue) jusqu'à $K$. Dans les deux cas, $Q_r$ évolue **vers** $K$ : c'est le critère d'évolution.

::: demonstration Le quotient de réaction évolue vers K
**Données.** Un système hors équilibre avec $Q_{r,i} < K$ ; la réaction directe a pour constante de vitesse $k_+$ et la réaction inverse $k_-$.

**On cherche.** Le sens d'évolution.

**Raisonnement.** Démonstration directe : la vitesse globale $v = v_{\text{directe}} - v_{\text{inverse}}$ est positive tant que $Q_r < K = k_+/k_-$.
**Étape 1, vitesses.** $v = v_{\text{directe}} - v_{\text{inverse}}$.
**Étape 2, signe.** $v > 0$ équivaut à $Q_{r,i} < k_+/k_- = K$.
**Étape 3, conclusion.** Tant que $Q_r < K$, $v > 0$ : le système évolue dans le sens direct et $Q_r$ croît vers $K$.

**Conclusion.** $Q_r$ évolue toujours vers $K$ ; à l'équilibre $Q_r = K$ et $v = 0$.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf)
:::

## Le taux d'avancement final : τ = x_f / x_max

Pour un équilibre, l'état final contient encore des réactifs : on définit le **taux d'avancement final** :

$$\tau = \frac{x_f}{x_{max}}$$

**Ce que cela représente.**

- **Données.** L'avancement final $x_f$ (lu sur le tableau d'avancement à l'équilibre) et l'avancement maximal $x_{max}$ (réactif limitant disparu).
- **Résultat.** $\tau$ sans unité, $0 < \tau \leq 1$ ; $\tau = 1$ pour une réaction totale, $\tau < 1$ pour un équilibre.
- **Unités.** mol/mol = sans unité ✓.

## Constante d'acidité : K_a et pKa

Pour un couple acide/base $AH/A^-$ dans l'eau, $AH + H_2O \rightleftharpoons A^- + H_3O^+$, la constante d'équilibre de cette réaction est la **constante d'acidité** :

$$K_a = \frac{([A^-]/C^{\circ}) \times ([H_3O^+]/C^{\circ})}{[AH]/C^{\circ}} \qquad \text{et} \qquad pK_a = -\log_{10}(K_a)$$

**Ce que cela représente.**

- **Données.** Les concentrations à l'équilibre du couple et $C^{\circ} = 1\ \text{mol/L}$.
- **Résultat.** $K_a$ sans unité, et $pK_a = -\log_{10} K_a$ (plus l'acide est fort, plus $K_a$ est grand et plus $pK_a$ est petit).
- **Lien.** [pH et pKa, cours de 1re](../physique-chimie-premiere/03-acides-bases-ph-pka-titrage.md) : $pH = pK_a + \log_{10}\!\left(\dfrac{[A^-]}{[AH]}\right)$ à l'équilibre.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $Q_r$ | quotient de réaction (sans unité) | $Q_{r,i} = 5{,}0 \times 10^{-8} < K$ : sens direct |
| $K$ | constante d'équilibre (sans unité) | $K_a = 1{,}6 \times 10^{-5}$ pour CH₃COOH/H₂O |
| $C^{\circ}$ | concentration standard, $1\ \text{mol/L} = 10^{3}\ \text{mol/m}^3$ | normalise $Q_r$ |
| $\tau$ | taux d'avancement final (sans unité) | $\tau = 0{,}013$ pour l'acide éthanoïque à 0,10 mol/L |
| $x_f$ | avancement à l'équilibre (mol) | lu sur le tableau d'avancement |
| $K_a$, $pK_a$ | constante d'acidité, son −log | $pK_a = 4{,}8$ pour CH₃COOH |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ici, la **mole (mol)** est centrale : la concentration se mesure en mol/m³ en SI, et la concentration standard vaut $C^{\circ} = 1\ \text{mol/L} = 10^{3}\ \text{mol/m}^3$. Le litre n'est pas une unité SI ($1\ \text{L} = 10^{-3}\ \text{m}^3$).

**Exemple — le bain de décapage de la cellule de palettisation.** Le bain contient de l'acide éthanoïque à $C = 0{,}10\ \text{mol/L}$. On convertit **avant** de calculer : $C = 0{,}10\ \text{mol/L} = 100\ \text{mol/m}^3$. À l'équilibre, on mesure $pH = 2{,}9$, donc $[H_3O^+] = 10^{-2{,}9}\ \text{mol/L} = 1{,}26 \times 10^{-3}\ \text{mol/L} = 1{,}26\ \text{mol/m}^3$. Calcul de $K_a$ en unités usuelles :

$$K_a = \frac{([A^-]/C^{\circ})([H_3O^+]/C^{\circ})}{[AH]/C^{\circ}} = \frac{(1{,}26 \times 10^{-3}) \times (1{,}26 \times 10^{-3})}{0{,}10 - 1{,}26 \times 10^{-3}} = 1{,}6 \times 10^{-5}$$

**Vérification en SI** : avec $C^{\circ} = 10^{3}\ \text{mol/m}^3$, $[H_3O^+] = 1{,}26\ \text{mol/m}^3$, $[AH] = 98{,}7\ \text{mol/m}^3$ : $K_a = \dfrac{(1{,}26/10^{3})(1{,}26/10^{3})}{98{,}7/10^{3}} = 1{,}6 \times 10^{-5}$ ✓ (même valeur : les $C^{\circ}$ se simplifient, $K_a$ est sans unité).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $Q_r = \prod (c_i/C^{\circ})^{\nu_i}$ | $c_i$ en mol/L (ou mol/m³), $C^{\circ} = 1\ \text{mol/L}$ | (mol/L)/(mol/L) à une puissance = sans unité ✓ |
| $K = Q_{r,\text{éq}}$ | sans unité | $K$ sans unité ✓ |
| $\tau = x_f/x_{max}$ | $x$ en mol | mol/mol = sans unité ✓ |
| $K_a = \dfrac{([A^-]/C^{\circ})([H_3O^+]/C^{\circ})}{[AH]/C^{\circ}}$ | concentrations en mol/L, $C^{\circ} = 1\ \text{mol/L}$ | sans unité ✓ |
| $pK_a = -\log_{10} K_a$ | $K_a$ sans unité | log d'un nombre sans unité ✓ |
| $pH = -\log_{10}([H_3O^+]/C^{\circ})$ | $[H_3O^+]$ en mol/L | sans unité ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Dans $Q_r$, chaque concentration doit être exprimée dans l'unité de $C^{\circ}$ (mol/L avec $C^{\circ} = 1\ \text{mol/L}$ ; mol/m³ avec $C^{\circ} = 10^{3}\ \text{mol/m}^3$). Convertir **avant** de calculer : $0{,}10\ \text{mol/L} = 100\ \text{mol/m}^3$.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Avancement, réactif<br/>limitant (2de)"] --> B["État final :<br/>équilibre ou total ?"]
    C["pH, pKa (1re)"] --> D["K_a, constante<br/>d'acidité"]
    B --> E["Quotient Q_r<br/>critère d'évolution"]
    D --> E
    E --> F["Titrage à l'équivalence<br/>(chap. 4)"]
```

En seconde, le [réactif limitant](../physique-chimie-seconde/05-avancement-reactif-limitant-rendement.md) donnait $x_{max}$ pour une réaction totale. En première, le [pH et le pKa](../physique-chimie-premiere/03-acides-bases-ph-pka-titrage.md) ont introduit les acides faibles. Ce chapitre unifie les deux. L'état final se prévoit en comparant $Q_{r,i}$ à $K$, et le taux d'avancement final $\tau$ dit si la réaction est quasi totale ($\tau \approx 1$) ou un vrai équilibre ($\tau < 1$).

Ce cours sert au [chapitre 4](04-titrages-suivi-cinetique.md) : à la demi-équivalence du titrage d'un acide faible, les concentrations de l'acide et de sa base sont égales. Donc le pH vaut $pK_a$ ; il sert aussi à prévoir la composition des bains de traitement de la cellule de palettisation.

# Exemple travaillé

**Le bain de décapage de la cellule de palettisation contient-il assez d'ions H₃O⁺ ?** On introduit $C_0 = 0{,}10\ \text{mol/L}$ d'acide éthanoïque dans l'eau : $CH_3COOH + H_2O \rightleftharpoons CH_3COO^- + H_3O^+$, avec $pK_a = 4{,}8$. Calculer le pH à l'équilibre et le taux d'avancement final $\tau$.

![1. Tableau d'avancement de la réaction acide-eau : C0 = 0,10 mol/L ; à l'équilibre [H₃O⁺] = [CH₃COO⁻] = 1,26×10⁻³ mol/L et [CH₃COOH] = 0,0987 mol/L. 2. Lecture du pH = 2,9 et calcul du taux τ = 1,26×10⁻³/0,10 = 0,0126 ≈ 1,3 %](img/03-exemple-ka.svg)

**Étape 1, poser l'équilibre.** À l'équilibre, $[H_3O^+] = [CH_3COO^-] = x_f/V$ et $[CH_3COOH] = C_0 - x_f/V$.

**Étape 2, écrire K_a.**

$$K_a = 10^{-4{,}8} = 1{,}58 \times 10^{-5} = \frac{([H_3O^+]/C^{\circ})\,([CH_3COO^-]/C^{\circ})}{[CH_3COOH]/C^{\circ}} = \frac{[H_3O^+]^2}{C^{\circ}\,(C_0 - [H_3O^+])}$$

**Étape 3, résoudre (approximation $[H_3O^+] \ll C_0$).** $[H_3O^+]^2 \approx K_a\, C^{\circ}\, C_0$ :

$$[H_3O^+] = \sqrt{K_a\, C^{\circ}\, C_0} = \sqrt{1{,}58 \times 10^{-5} \times 1 \times 0{,}10} = \sqrt{1{,}58 \times 10^{-6}} = 1{,}26 \times 10^{-3}\ \text{mol/L}$$

Vérification de l'approximation : $1{,}26 \times 10^{-3} \ll 0{,}10$ ✓ (1,3 %).

**Étape 4, pH et taux d'avancement.**

$$pH = -\log_{10}\!\left(\frac{[H_3O^+]}{C^{\circ}}\right) = -\log_{10}(1{,}26 \times 10^{-3}) = 2{,}9$$

$$\tau = \frac{x_f}{x_{max}} = \frac{[H_3O^+]}{C_0} = \frac{1{,}26 \times 10^{-3}}{0{,}10} = 0{,}0126 \approx 1{,}3\ \%$$

**Étape 5, interpréter.** $\tau \ll 1$ : l'acide éthanoïque est un acide faible, très peu dissocié. Le bain contient $[H_3O^+] = 1{,}26 \times 10^{-3}\ \text{mol/L}$ d'ions oxonium.

```python run
import math
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

C0, pKa = 0.10, 4.8                     # mol/L
Ka = 10 ** (-pKa)
h3o = math.sqrt(Ka * 1.0 * C0)          # C° = 1 mol/L, approximation
h3o_exact = (-Ka + math.sqrt(Ka * Ka + 4 * Ka * C0)) / 2   # trinôme exact
print("Ka =", format(Ka, ".2e").replace(".", ","))
print("[H3O+] approx =", fr(h3o, 4), "mol/L ;  exact =", fr(h3o_exact, 4),
      "mol/L")
print("pH =", fr(-math.log10(h3o), 2), ";  tau =", fr(h3o / C0 * 100, 2), "%")
```

**Sur le schéma.**

- **Interprétation.** Le panneau 1 donne les concentrations à l'équilibre lues dans le tableau d'avancement ($[H_3O^+] = [CH_3COO^-] = 1{,}26 \times 10^{-3}\ \text{mol/L}$). Le panneau 2 les retrouve : $pH = 2{,}9$ et $\tau = 1{,}3\ \%$, bien inférieur à 1 : la réaction acide-eau est un équilibre, pas une réaction totale.

# Pièges classiques

> **Piège classique** : oublier $C^{\circ}$ dans $Q_r$ et croire que $Q_r$ a une unité. Sans $C^{\circ}$, le quotient d'une réaction $A \rightleftharpoons 2B$ vaudrait des mol/L, incomparable à $K$. **Détection** : chaque concentration du quotient est divisée par $C^{\circ} = 1\ \text{mol/L}$ ; $Q_r$ et $K$ sont sans unité.

> **Piège n°2** : confondre sens d'évolution et valeur de K. $Q_{r,i} < K$ signifie que le système évolue dans le sens direct, même si $K$ est petit (équilibre peu déplacé vers les produits). **Détection** : toujours comparer $Q_{r,i}$ à $K$ à la même température, jamais $Q_{r,i}$ à 1.

> **Piège n°3** : écrire $\tau = 1$ pour toute réaction, ou calculer $x_f$ comme si le réactif limitant disparaissait. Dans un équilibre, $x_f < x_{max}$ et $\tau < 1$ (ici 1,3 %). **Détection** : à l'état final, il reste toujours du réactif limitant ; le tableau d'avancement se remplit avec $x_f$, pas $x_{max}$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quotient de réaction initial

**Difficulté : 1/5**

Pour $2\,NO_2(g) \rightleftharpoons N_2O_4(g)$, à un instant on a $[NO_2] = 0{,}20\ \text{mol/L}$ et $[N_2O_4] = 0{,}050\ \text{mol/L}$. Calculer $Q_r$ (avec $C^{\circ} = 1\ \text{mol/L}$).

**Solution**

$$Q_r = \frac{[N_2O_4]/C^{\circ}}{([NO_2]/C^{\circ})^2} = \frac{0{,}050}{(0{,}20)^2} = \frac{0{,}050}{0{,}040} = 1{,}25$$

Vérification d'homogénéité : chaque concentration est divisée par $C^{\circ}$, donc $Q_r$ est sans unité ✓.

::: demonstration
**Données.** $[NO_2] = 0{,}20\ \text{mol/L}$ ; $[N_2O_4] = 0{,}050\ \text{mol/L}$ ; $C^{\circ} = 1\ \text{mol/L}$.

**On cherche.** $Q_r$.

**Raisonnement.** Démonstration directe : définition du quotient, produits au numérateur.

**Conclusion.** $Q_r = 1{,}25$, sans unité.
:::

```python run
Q = 0.050 / (0.20 ** 2)
print("Q_r = [N2O4]/[NO2]^2 =", format(Q, ".2f").replace(".", ","),
      "(sans unite)")
```

## Exercice 2 — Sens d'évolution

**Difficulté : 2/5**

La constante d'équilibre de $2\,NO_2 \rightleftharpoons N_2O_4$ vaut $K = 8{,}1$ à la température de l'essai (valeur choisie pour l'exercice). Avec $Q_{r,i} = 1{,}25$ (exercice 1), dans quel sens évolue le système ?

**Solution**

$Q_{r,i} = 1{,}25 < K = 8{,}1$, donc le système évolue dans le **sens direct** (formation de $N_2O_4$, $Q_r$ augmente vers $K$) ✓.

::: demonstration
**Données.** $Q_{r,i} = 1{,}25$ ; $K = 8{,}1$.

**On cherche.** Le sens d'évolution.

**Raisonnement.** Démonstration directe : critère d'évolution $Q_{r,i} < K$ → sens direct.

**Conclusion.** Sens direct : $2\,NO_2 \rightarrow N_2O_4$ jusqu'à $Q_r = K$.
:::

```python run
Q, K = 1.25, 8.1
print("Q < K :", Q < K, "-> sens direct (formation de N2O4)")
```

## Exercice 3 — Constante d'équilibre et taux d'avancement

**Difficulté : 3/5**

La dissociation $N_2O_4(g) \rightleftharpoons 2\,NO_2(g)$ a pour constante d'équilibre $K = 6{,}4$ à la température de l'essai. C'est une valeur choisie pour l'exercice, à chaud : à 25 °C, la dissociation est bien plus faible. On introduit $n_0 = 1{,}0$ mol de $N_2O_4$ dans un récipient de $V = 2{,}0$ L. À l'équilibre, $[N_2O_4]_{éq} = 0{,}10\ \text{mol/L}$. Calculer $[NO_2]_{éq}$, vérifier que $Q_{r,\text{éq}} = K$, et calculer le taux d'avancement final $\tau$.

**Solution**

- **Tableau d'avancement.** $C_0 = n_0/V = 1{,}0/2{,}0 = 0{,}50\ \text{mol/L}$ ; à l'équilibre $[N_2O_4]_{éq} = C_0 - x_f/V = 0{,}10\ \text{mol/L}$, donc $x_f/V = 0{,}40\ \text{mol/L}$ et $[NO_2]_{éq} = 2x_f/V = 0{,}80\ \text{mol/L}$.

$$Q_{r,\text{éq}} = \frac{([NO_2]_{éq}/C^{\circ})^2}{[N_2O_4]_{éq}/C^{\circ}} = \frac{(0{,}80)^2}{0{,}10} = \frac{0{,}64}{0{,}10} = 6{,}4 = K \;\checkmark$$

- **Taux d'avancement.** $x_{max} = n_0 = 1{,}0$ mol (si tout le $N_2O_4$ se dissociait) ; $x_f = 0{,}40 \times 2{,}0 = 0{,}80$ mol :

$$\tau = \frac{x_f}{x_{max}} = \frac{0{,}80}{1{,}0} = 0{,}80$$

Vérification : $\tau = 0{,}80 < 1$ ✓ (équilibre, pas réaction totale).

::: demonstration
**Données.** $n_0 = 1{,}0$ mol ; $V = 2{,}0$ L ; $[N_2O_4]_{éq} = 0{,}10\ \text{mol/L}$ ; $K = 6{,}4$ pour $N_2O_4 \rightleftharpoons 2\,NO_2$.

**On cherche.** $[NO_2]_{éq}$, la vérification de $K$ et $\tau$.

**Raisonnement.** Démonstration directe : tableau d'avancement, quotient à l'équilibre, définition de $\tau$.

**Conclusion.** $[NO_2]_{éq} = 0{,}80\ \text{mol/L}$ ; $Q_{r,\text{éq}} = 6{,}4 = K$ ; $\tau = 0{,}80$. Unités : mol/L, sans unité ✓.
:::

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

n0, V = 1.0, 2.0
C0 = n0 / V
xf_over_V = C0 - 0.10
no2 = 2 * xf_over_V
Q = no2 ** 2 / 0.10
tau = xf_over_V * V / n0
print("[NO2]eq =", fr(no2, 2), "mol/L ;  Q_eq =", fr(Q, 1), "(K = 6,4)")
print("tau =", fr(tau, 2))
```

## Exercice 4 — pH d'un bain d'acide faible (acide éthanoïque)

**Difficulté : 3/5**

Un bain de la cellule de palettisation contient de l'acide éthanoïque à $C_0 = 0{,}050\ \text{mol/L}$ ($pK_a = 4{,}8$). Calculer le pH à l'équilibre (approximation $[H_3O^+] \ll C_0$).

**Solution**

$$[H_3O^+] = \sqrt{K_a\, C^{\circ}\, C_0} = \sqrt{10^{-4{,}8} \times 0{,}050} = \sqrt{7{,}9 \times 10^{-7}} = 8{,}9 \times 10^{-4}\ \text{mol/L}$$

$$pH = -\log_{10}(8{,}9 \times 10^{-4}) = 3{,}05 \approx 3{,}1$$

Vérification : $8{,}9 \times 10^{-4} \ll 0{,}050$ (1,8 %) ✓, approximation valide.

::: demonstration
**Données.** $C_0 = 0{,}050\ \text{mol/L}$ ; $pK_a = 4{,}8$ ; $K_a = 10^{-4{,}8}$.

**On cherche.** Le pH à l'équilibre.

**Raisonnement.** Démonstration directe : équilibre acide-eau, approximation des acides faibles, $pH = -\log_{10}([H_3O^+]/C^{\circ})$.

**Conclusion.** $[H_3O^+] = 8{,}9 \times 10^{-4}\ \text{mol/L}$ ; $pH = 3{,}1$. Unités : mol/L ✓.
:::

```python run
import math
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

C0, Ka = 0.050, 10 ** (-4.8)
h3o = math.sqrt(Ka * C0)
print("[H3O+] =", fr(h3o, 4), "mol/L ;  pH =", fr(-math.log10(h3o), 2))
print("approximation valide :", h3o / C0 * 100 < 5, "(", fr(h3o / C0 * 100, 1),
      "%)")
```

## Exercice 5 — Prévoir le sens d'évolution d'un bain (critère et effet d'un ajout)

**Difficulté : 4/5**

Dans le bain de décapage (acide éthanoïque $C_0 = 0{,}10\ \text{mol/L}$, $pK_a = 4{,}8$), on mesure à un instant $[H_3O^+] = 5{,}0 \times 10^{-4}\ \text{mol/L}$ et $[CH_3COO^-] = 5{,}0 \times 10^{-4}\ \text{mol/L}$.

1. Calculer $Q_r$ de la réaction $CH_3COOH + H_2O \rightleftharpoons CH_3COO^- + H_3O^+$ et dire dans quel sens évolue le bain.
2. On ajoute alors de l'acide éthanoïque (volume inchangé). Que devient $Q_r$ juste après l'ajout ? Dans quel sens évolue alors le système ?

**Solution**

1. $Q_r = \dfrac{([CH_3COO^-]/C^{\circ})([H_3O^+]/C^{\circ})}{[CH_3COOH]/C^{\circ}} = \dfrac{(5{,}0 \times 10^{-4})^2}{0{,}10 - 5{,}0 \times 10^{-4}} = \dfrac{2{,}5 \times 10^{-7}}{0{,}0995} = 2{,}5 \times 10^{-6}$. Comme $Q_r = 2{,}5 \times 10^{-6} < K_a = 1{,}58 \times 10^{-5}$, le bain évolue dans le **sens direct** (dissociation de l'acide) ✓.

2. Juste après l'ajout, $[CH_3COOH]$ augmente. Donc $Q_r$ **diminue** encore : $Q_r \ll K_a$, le système évolue encore dans le sens direct (principe de Le Chatelier : ajouter un réactif déplace l'équilibre dans le sens qui le consomme). À l'équilibre, $[H_3O^+]$ a augmenté en valeur absolue.

::: demonstration
**Données.** $[H_3O^+] = [CH_3COO^-] = 5{,}0 \times 10^{-4}\ \text{mol/L}$ ; $C_0 = 0{,}10\ \text{mol/L}$ ; $K_a = 1{,}58 \times 10^{-5}$.

**On cherche.** $Q_r$, le sens d'évolution, puis l'effet d'un ajout d'acide.

**Raisonnement.** Démonstration directe : calcul de $Q_r$, critère d'évolution, puis effet d'une augmentation de $[CH_3COOH]$ sur $Q_r$ (principe de Le Chatelier).

**Conclusion.** $Q_r = 2{,}5 \times 10^{-6} < K_a$ : sens direct ; après ajout d'acide, $Q_r$ diminue encore puis revient à $K_a$, avec plus de $H_3O^+$ formés.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "e").replace(".", ",")

Ka = 10 ** (-4.8)
Q = (5.0e-4) ** 2 / (0.10 - 5.0e-4)
print("Q_r =", fr(Q), ";  K_a =", fr(Ka))
print("Q_r < K_a :", Q < Ka, "-> sens direct")
```

## Exercice 6 — Constante d'équilibre d'estérification (rendement lié à K)

**Difficulté : 4/5**

L'estérification (chapitre 2) $CH_3COOH + C_2H_5OH \rightleftharpoons CH_3COOCH_2CH_3 + H_2O$ a pour constante $K = 4{,}0$ à 25 °C. On mélange $n_1 = 1{,}0$ mol d'acide et $n_2 = 1{,}0$ mol d'éthanol dans $V = 1{,}0$ L. Calculer le taux d'avancement final $\tau$ (égal au rendement $\eta$ ici, puisque $x_{max} = 1{,}0$ mol).

**Solution**

À l'équilibre, $x_f$ mol de chaque espèce produite, il reste $1 - x_f$ mol de chaque réactif :

$$K = \frac{(x_f/V)^2}{((1-x_f)/V)^2} = \frac{x_f^2}{(1-x_f)^2} = 4{,}0$$

Donc $\dfrac{x_f}{1-x_f} = \sqrt{4{,}0} = 2$, d'où $x_f = 2(1 - x_f)$, soit $3x_f = 2$ et $x_f = 0{,}667$ mol.

$$\tau = \eta = \frac{x_f}{x_{max}} = \frac{0{,}667}{1{,}0} = 0{,}667 \approx 67\ \%$$

Vérification : $Q_{r,\text{éq}} = 0{,}667^2/0{,}333^2 = 4{,}0 = K$ ✓.

::: demonstration
**Données.** $n_1 = n_2 = 1{,}0$ mol ; $V = 1{,}0$ L ; $K = 4{,}0$.

**On cherche.** $\tau$.

**Raisonnement.** Démonstration directe : quotient à l'équilibre avec le tableau d'avancement, racine carrée (les deux membres sont des carrés), puis $\tau = x_f/x_{max}$.

**Conclusion.** $x_f = 0{,}667$ mol ; $\tau = \eta \approx 67\ \%$. L'équilibre limite le rendement, même avec un catalyseur (qui accélère sans déplacer K).
:::

```python run
import math
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

K = 4.0
x_f = math.sqrt(K) / (1 + math.sqrt(K))   # x/(1-x) = sqrt(K)
print("x_f =", fr(x_f, 3), "mol ;  tau = eta =", fr(x_f / 1.0 * 100, 1), "%")
print("verif Q_eq =", fr(x_f ** 2 / (1 - x_f) ** 2, 1), "= K")
```

## Exercice 7 — État final du bain de passivation de la cellule de palettisation (exercice pivot : équilibre en atelier)

**Difficulté : 5/5**

Pour passiver les pièces en acier de la cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221), on prépare un bain d'acide éthanoïque. Sa concentration est $C_0 = 0{,}20\ \text{mol/L}$ ($pK_a = 4{,}8$ à 25 °C). On y a ajouté $0{,}10\ \text{mol/L}$ d'acétate de sodium (entièrement dissocié en ions $CH_3COO^-$).

![1. La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) et son bain de passivation : C0 = 0,20 mol/L d'acide éthanoïque + 0,10 mol/L d'acétate de sodium. 2. Le bilan : Q_r,i = 5,0×10⁻⁸ < K_a = 1,58×10⁻⁵, sens direct ; à l'équilibre [H₃O⁺] = 3,2×10⁻⁵ mol/L, pH = 4,5, τ = 0,016 % ; décision : sans acétate, pH = 2,75 ≤ 3,0, conforme](img/03-pivot-bain.svg)

**Rappel.** Le quotient de réaction se calcule avec $C^{\circ} = 1\ \text{mol/L}$ (ce chapitre). Le pH se lit par $pH = -\log_{10}([H_3O^+]/C^{\circ})$ ([pH et pKa, cours de 1re](../physique-chimie-premiere/03-acides-bases-ph-pka-titrage.md)) ; la spectroscopie UV-visible dose les ions en solution ([chapitre 1](01-structure-matiere-spectroscopies.md)).

1. Calculer $Q_{r,i}$ initial (avec $[H_3O^+]_0 = 10^{-7}\ \text{mol/L}$) et prévoir le sens d'évolution.
2. Calculer $[H_3O^+]$ à l'équilibre en résolvant le trinôme, puis le pH.
3. Calculer le taux d'avancement final $\tau$ de la réaction directe.
4. Décision : le cahier des charges exige $pH \leq 3{,}0$. Le bain est-il conforme ? Que faut-il modifier ?

**Solution**

1. **Quotient initial.**

$$Q_{r,i} = \frac{([CH_3COO^-]_0/C^{\circ})\,([H_3O^+]_0/C^{\circ})}{[CH_3COOH]_0/C^{\circ}} = \frac{0{,}10 \times 10^{-7}}{0{,}20} = 5{,}0 \times 10^{-8} < K_a = 1{,}58 \times 10^{-5}$$

Le bain évolue dans le **sens direct** ✓.

2. **Équilibre.** Notons $x = [H_3O^+]_{éq}$ (formé dans le sens direct) :

$$K_a = \frac{(0{,}10 + x)\,x}{0{,}20 - x} \qquad \text{donc} \qquad x^2 + (0{,}10 + K_a)\,x - 0{,}20\,K_a = 0$$

La racine positive vaut :

$$[H_3O^+]_{éq} = x = 3{,}2 \times 10^{-5}\ \text{mol/L} \qquad pH = -\log_{10}(3{,}2 \times 10^{-5}) = 4{,}5$$

Vérification (formule des tampons) : $pH \approx pK_a + \log_{10}\!\left(\dfrac{[A^-]}{[AH]}\right) = 4{,}8 + \log_{10}\!\left(\dfrac{0{,}10}{0{,}20}\right) = 4{,}8 - 0{,}30 = 4{,}5$ ✓.

3. **Taux d'avancement.** $x_{max} = C_0 = 0{,}20\ \text{mol/L}$ (acide limitant) :

$$\tau = \frac{x}{C_0} = \frac{3{,}2 \times 10^{-5}}{0{,}20} = 1{,}6 \times 10^{-4} = 0{,}016\ \%$$

4. **Décision.** $pH = 4{,}5 > 3{,}0$ : **le bain n'est pas conforme**. L'ion acétate (base conjuguée) exerce un effet d'ion commun qui déplace l'équilibre vers la gauche et remonte le pH. **On supprime l'acétate de sodium** : alors $[H_3O^+] = \sqrt{K_a C^{\circ} C_0} = \sqrt{1{,}58 \times 10^{-5} \times 0{,}20} = 1{,}8 \times 10^{-3}\ \text{mol/L}$ et $pH = 2{,}75 \leq 3{,}0$ ✓ : bain conforme.

::: demonstration
**Données.** $C_0(CH_3COOH) = 0{,}20\ \text{mol/L}$ ; $[CH_3COO^-]_0 = 0{,}10\ \text{mol/L}$ ; $K_a = 1{,}58 \times 10^{-5}$ ; cahier des charges $pH \leq 3{,}0$.

**On cherche.** $Q_{r,i}$, $[H_3O^+]_{éq}$, pH, $\tau$, conformité.

**Raisonnement.** Démonstration directe : quotient initial, équation du second degré à l'équilibre, pH, taux d'avancement, comparaison au cahier des charges ; effet d'ion commun pour la décision.
**Étape 1, Q_r,i.** $Q_{r,i} = 0{,}10 \times 10^{-7}/0{,}20 = 5{,}0 \times 10^{-8} < K_a$ : sens direct.
**Étape 2, équilibre.** $x^2 + (0{,}10 + K_a)x - 0{,}20 K_a = 0$ → $x = 3{,}2 \times 10^{-5}\ \text{mol/L}$.
**Étape 3, pH et τ.** $pH = 4{,}5$ ; $\tau = x/C_0 = 1{,}6 \times 10^{-4}$ (0,016 %).

**Conclusion.** pH = 4,5 > 3,0 : bain non conforme ; sans acétate, pH = 2,75 ≤ 3,0 : conforme. Unités : mol/L ✓.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf)
:::

```python run
import math
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

Ka = 10 ** (-4.8)
C0, A0 = 0.20, 0.10
Q_i = A0 * 1e-7 / C0
print("Q_r,i =", format(Q_i, ".1e").replace(".", ","), "< K_a =",
      format(Ka, ".2e").replace(".", ","), "-> sens direct")
a, b, c = 1.0, A0 + Ka, -Ka * C0
x = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
print("[H3O+]eq =", fr(x, 6), "mol/L ;  pH =", fr(-math.log10(x), 2))
print("tau =", fr(x / C0 * 100, 4), "%")
h3o_sans = math.sqrt(Ka * C0)
print("sans acetate : [H3O+] =", fr(h3o_sans, 4), "mol/L ;  pH =",
      fr(-math.log10(h3o_sans), 2), "<= 3,0 :", -math.log10(h3o_sans) <= 3.0)
```

**Sur le schéma.**

- **Interprétation.** Le panneau 1 montre la cellule et son bain ($C_0 = 0{,}20\ \text{mol/L}$, $[CH_3COO^-]_0 = 0{,}10\ \text{mol/L}$). Le panneau 2 résume le calcul : $Q_{r,i} = 5{,}0 \times 10^{-8} < K_a$ (sens direct), à l'équilibre $[H_3O^+] = 3{,}2 \times 10^{-5}\ \text{mol/L}$ et $pH = 4{,}5$ (tampon : $4{,}8 + \log(0{,}10/0{,}20) = 4{,}5$ ✓), $\tau = 0{,}016\ \%$ : le bain n'est pas conforme ; sans acétate, $pH = 2{,}75$, conforme.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que vaut le quotient de réaction à l'équilibre ?
2. $Q_{r,i} = 2$ et $K = 10$. Dans quel sens évolue le système ?
3. Que signifie $\tau = 0{,}10$ ?
4. Un acide a un $K_a$ de $10^{-5}$. Quel est son pKa ?
5. Comment remonte le pH d'une solution d'acide faible quand on ajoute sa base conjuguée ?

**Solution**

1. Il vaut la constante $K$. À revoir : [Le quotient de réaction Q_r et la constante K](#le-quotient-de-reaction-q-r-et-la-constante-k).
2. Dans le sens direct : il forme des produits. À revoir : [Le critère d'évolution : comparer Q_r,i à K](#le-critere-d-evolution-comparer-q-r-i-a-k).
3. 10 % seulement de l'avancement maximal est atteint : la réaction est loin d'être totale. À revoir : [Le taux d'avancement final : τ = x_f / x_max](#le-taux-d-avancement-final-x-f-x-max).
4. 5. À revoir : [Constante d'acidité : K_a et pKa](#constante-d-acidite-k-a-et-pka).
5. L'ajout pousse la réaction en sens inverse : il reste moins d'ions H₃O⁺, donc le pH augmente. À revoir : [Exercice 7 — État final du bain de passivation de la cellule de palettisation (exercice pivot : équilibre en atelier)](#exercice-7-etat-final-du-bain-de-passivation-de-la-cellule-de-palettisation-exercice-pivot-equilibre-en-atelier).

## L'essentiel

- Le quotient de réaction se construit avec $C^{\circ} = 1\ \text{mol/L}$ :
  - $\boldsymbol{Q_r = \dfrac{\prod (c_{\text{produits}}/C^{\circ})^{\nu}}{\prod (c_{\text{réactifs}}/C^{\circ})^{\nu}}}$ (sans unité)
- À l'équilibre, $Q_r$ vaut la constante d'équilibre :
  - $\boldsymbol{K = Q_{r,\text{éq}}}$ (sans unité, ne dépend que de la température)
- Le critère d'évolution prévoit le sens :
  - $\boldsymbol{Q_{r,i} < K : \text{ sens direct} \qquad Q_{r,i} > K : \text{ sens inverse}}$
- L'état final d'un équilibre garde des réactifs :
  - $\boldsymbol{\tau = \dfrac{x_f}{x_{max}} < 1}$
- Constante d'acidité d'un couple :
  - $\boldsymbol{K_a = Q_{r,\text{éq}}(AH + H_2O \rightleftharpoons A^- + H_3O^+) \qquad pK_a = -\log_{10} K_a}$
- Image mentale : $Q_r$ est la position du système sur une échelle ; $K$ est le point d'arrivée ; le système « glisse » toujours vers $K$.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Construire le quotient de réaction | $Q_r = \prod (c_i/C^{\circ})^{\nu_i}$ | Les formules, exercice 1 |
| Prévoir le sens d'évolution | comparer $Q_{r,i}$ à $K$ | Exercice 2, exercice 5 |
| Caractériser l'équilibre | $K = Q_{r,\text{éq}}$ | Exercice 3 |
| pH d'un acide faible | $[H_3O^+] = \sqrt{K_a C^{\circ} C_0}$, $pH = -\log_{10}([H_3O^+]/C^{\circ})$ | Exemple travaillé, exercice 4 |
| Taux d'avancement final | $\tau = x_f/x_{max}$ | Exercice 3, exercice 7 |
| Rendement limité par l'équilibre | $\eta = \tau$ quand $x_{max}$ vient du limitant | Exercice 6 |
| Convertir en SI | $1\ \text{mol/L} = 10^{3}\ \text{mol/m}^3$ | Le regard du SI |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : quotient de réaction, constante d'équilibre, taux d'avancement final et constante d'acidité.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Acid-Base Reactions » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Chemical/acidbase.html) : force des acides et constantes d'acidité.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « pH as a Measure of Acid and Base Properties » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Chemical/ph.html) : définition du pH.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Vidéo — Paul Andersen (Bozeman Science) : équilibre chimique et constante d'équilibre](https://www.youtube.com/results?search_query=equilibre+chimique+constante+equilibre+Bozeman)
- [YouTube — quotient de réaction, critère d'évolution, terminale](https://www.youtube.com/results?search_query=quotient+de+reaction+critere+evolution+terminale+physique)
- [YouTube — constante d'acidité, pKa, pH d'un acide faible, terminale](https://www.youtube.com/results?search_query=pKa+acide+faible+pH+terminale+physique+chimie)
