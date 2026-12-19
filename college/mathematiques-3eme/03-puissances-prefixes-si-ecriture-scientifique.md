---
id: Timmy-MAT-3EM-PPRE-001
titre: Puissances, préfixes du SI et écriture scientifique
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, puissances, puissances de 10, notation scientifique, préfixes SI, ordres de grandeur]
ordre: 3
resume: Une puissance est une multiplication abrégée — et un outil de compression : les préfixes du Système international (milli, kilo, méga…) et l'écriture scientifique tiennent dans une seule écriture les grandeurs qui vont du micron usiné au gigajoule. Ce chapitre donne les règles de calcul, leur justification, et le réflexe d'homogénéité des unités du SI.
---

> **Fil rouge 2 (grandeurs & mesures, SI)** · **Vient de** : [fractions](02-nombres-rationnels-calcul-fractionnaire.md) (chapitre 2) · **Sert à** : [développer et factoriser](05-developper-factoriser-identites-remarquables.md) (ch. 5) → [équations](06-equations-calcul-litteral.md) (ch. 6) → écriture scientifique et ordres de grandeur (2de) → unités et incertitudes (lycée)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · puissances à exposant entier naturel, exposants négatifs, puissances de 10, notation scientifique, grands nombres et unités du Système international

# Ce que la notion représente

## Une puissance est une multiplication abrégée

Écrire $2^5$, c'est abréger « 2 multiplié 5 fois par lui-même » :

$$2^5 = 2 \times 2 \times 2 \times 2 \times 2 = 32$$

Le nombre 2 est la **base**, le nombre 5 est l'**exposant** : il compte les facteurs. Pour $2^3 = 8$, on dit « 2 puissance 3 » ou « 2 au cube » ; pour $2^2 = 4$, « 2 au carré ». Cette abréviation est indispensable dès que les nombres deviennent grands ou petits : une année compte $31\,536\,000$ s, une cote d'usinage fine vaut $0{,}000025$ m — personne ne veut écrire ni lire ces zéros en pleine chaîne.

**Le cas des exposants négatifs.** Les règles de calcul (ci-dessous) forcent la définition :

$$a^{-n} = \frac{1}{a^n}$$

Par exemple $10^{-3} = \dfrac{1}{10^3} = \dfrac{1}{1000} = 0{,}001$ : un exposant négatif « divise par la puissance positive ». Et $a^0 = 1$ pour tout $a \neq 0$, car diviser une puissance par elle-même doit donner 1 : $a^3 \div a^3 = a^{3-3} = a^0$, et toute valeur divisée par elle-même vaut 1.

::: facile
$2^5$ veut dire : multiplier 2 par lui-même 5 fois.
L'exposant compte les facteurs.
Exposant négatif : $\frac{1}{a^n}$, on divise.
Exposant 0 : ça vaut 1 (toujours, si la base n'est pas 0).
:::

# Les formules

## Les règles de calcul, et pourquoi elles sont vraies

La règle fondamentale se voit en comptant les facteurs :

$$a^3 \times a^2 = \underbrace{(a \times a \times a)}_{3} \times \underbrace{(a \times a)}_{2} = a^{3+2} = a^5$$

Les facteurs se mettent bout à bout : **les exposants s'ajoutent** quand on multiplie. De là découlent toutes les autres, qu'on démontre au fil des exercices :

| Règle | Exemple | Pourquoi |
|---|---|---|
| $a^m \times a^n = a^{m+n}$ | $10^4 \times 10^3 = 10^7$ | les facteurs se mettent bout à bout |
| $\dfrac{a^m}{a^n} = a^{m-n}$ | $\dfrac{10^6}{10^2} = 10^4$ | les facteurs du bas « rayent » ceux du haut |
| $\left(a^m\right)^n = a^{m \times n}$ | $\left(10^2\right)^3 = 10^6$ | $n$ paquets de $m$ facteurs |
| $(a \times b)^n = a^n \times b^n$ | $(2 \times 5)^3 = 2^3 \times 5^3$ | distributivité, chaque facteur répété |
| $a^{-n} = \dfrac{1}{a^n}$ | $2^{-3} = \dfrac{1}{8}$ | conséquence de la règle du quotient |
| $a^0 = 1$ ($a \neq 0$) | $7^0 = 1$ | $\frac{a^3}{a^3} = a^0 = 1$ |

**Attention** : ces règles ne mélangent **jamais** l'addition et les exposants. $2^3 \times 2^4 = 2^7$ mais $2^3 + 2^4 = 8 + 16 = 24$, qui ne s'écrit pas comme une puissance de 2. Et la base doit rester la même pour additionner les exposants : $2^3 \times 5^2$ ne se simplifie pas.

::: facile
Multiplier deux puissances de même base :
ajouter les exposants.
Diviser : soustraire les exposants.
Puissance de puissance : multiplier les exposants.
Base différente : on ne mélange pas.
:::

## Les puissances de 10 : compter les zéros

Pour la base 10, l'exposant compte les zéros :

$$10^3 = 1000 \qquad 10^{-3} = 0{,}001 \qquad 10^6 = 1\,000\,000$$

Multiplier par $10^n$ **décale la virgule de $n$ rangs vers la droite** (ou vers la gauche si $n < 0$) : $3{,}5 \times 10^3 = 3500$ ; $3{,}5 \times 10^{-3} = 0{,}0035$. C'est exactement ce que font les préfixes du SI, écrits en toutes lettres : **milli** = $10^{-3}$, **kilo** = $10^3$, **méga** = $10^6$.

## L'écriture scientifique : un chiffre, la virgule, la puissance

Un nombre s'écrit en **notation scientifique** sous la forme

$$a \times 10^n \quad\text{avec}\quad 1 \leq a < 10$$

un seul chiffre non nul avant la virgule. Cette écriture est **unique** pour chaque nombre, c'est ce qui la rend échangeable entre machines, fiches techniques et laboratoires :

$$45\,000\,000 = 4{,}5 \times 10^7 \qquad 0{,}000\,072 = 7{,}2 \times 10^{-5}$$

Pour trouver l'exposant : de combien de rangs décale-t-on la virgule ? Pour $45\,000\,000$, la virgule remonte de 7 rangs : exposant 7. Pour $0{,}000\,072$, elle descend de 5 rangs : exposant $-5$. **L'ordre de grandeur** est la puissance de 10 : $45\,000\,000$ est « de l'ordre de $10^7$ ». Deux nombres du même ordre de grandeur se comparent d'un coup d'œil — l'ordre de grandeur dit « à quelle échelle on joue », le coefficient $a$ dit « où exactement dans cette échelle ».

![Deux droites des échelles : de 10⁻⁶ à 10⁶ ; sur l'une les préfixes SI (µ, m, k, M), sur l'autre des grandeurs atelier : cote au micron 25×10⁻⁶ m, cote au millimètre 12×10⁻³ m, vitesse 3 m/s, broche 200 s⁻¹, énergie annuelle 10⁹ J](img/puissances-echelles.svg)

## Le regard du Système international

**Les préfixes SI sont des puissances de 10** normalisées (BIPM, https://www.bipm.org/fr/measurement-units/si-base-units) :

| Préfixe | Symbole | Facteur | Exemple usuel |
|---|---|---|---|
| téra | T | $10^{12}$ | 1 TWh = $10^{12}$ Wh |
| giga | G | $10^9$ | 1 GHz = $10^9$ Hz |
| méga | M | $10^6$ | 1 MPa = $10^6$ Pa |
| kilo | k | $10^3$ | 1 kW = $10^3$ W |
| (unité) | — | $10^0 = 1$ | 1 m, 1 s, 1 kg |
| centi | c | $10^{-2}$ | 1 cm = $10^{-2}$ m |
| milli | m | $10^{-3}$ | 1 mm = $10^{-3}$ m |
| micro | µ | $10^{-6}$ | 1 µm = $10^{-6}$ m |
| nano | n | $10^{-9}$ | 1 nm = $10^{-9}$ m |

**Convertir d'un préfixe à l'autre**, c'est convertir les exposants : passer de µm à mm, c'est passer de $10^{-6}$ à $10^{-3}$, soit multiplier par $10^{-6-(-3)} = 10^{-3}$ : $25\ \mu\text{m} = 0{,}025\ \text{mm}$. La règle générale :

$$1\ \text{unité avec préfixe } p = 10^{p} \text{ unités} \quad\Longrightarrow\quad \text{de } p_1 \text{ vers } p_2 \text{, on multiplie par } 10^{p_1 - p_2}$$

**Homogénéité.** L'analyse d'unités du [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md) s'écrit maintenant en puissances : le newton vaut $1\,\text{N} = 1\,\text{kg·m·s}^{-2}$, le joule $1\,\text{J} = 1\,\text{kg·m}^2\text{·s}^{-2}$, le watt $1\,\text{W} = 1\,\text{J·s}^{-1} = 1\,\text{kg·m}^2\text{·s}^{-3}$. Une formule physique est homogène seulement si les exposants de chaque unité de base (kg, m, s…) se recomposent pareil des deux côtés du signe $=$ — on le pratique à l'exercice 6.

| Symbole | Signification | Unité SI | Exemple atelier |
|---|---|---|---|
| $a^n$ | $a$ multiplié $n$ fois par lui-même | — | $10^3$ mm = 1 m |
| $a^{-n}$ | l'inverse de $a^n$ | — | 1 ms = $10^{-3}$ s |
| Hz | s⁻¹ | $\text{s}^{-1}$ | broche : 200 s⁻¹ = 12 000 tr/min |
| µm | micronètre | $10^{-6}$ m | épaisseur de copeau |
| MPa | mégapascal | $10^6$ Pa | contrainte de l'acier |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Puissances & préfixes SI<br/>(ce chapitre)"] --> DF["Développer / factoriser<br/>(ch. 5)"]
    P --> EQ["Remonter une formule<br/>(ch. 6, fil 5)"]
    P --> ST["Statistiques : grandes séries<br/>(ch. 8, fil 4)"]
    DF --> IR["Identités remarquables<br/>carrés et cubes"]
    EQ --> H["Homogénéité des unités<br/>en écriture scientifique"]
    P --> LYC["Puissances réelles et<br/>notation exponentielle (lycée)"]
```

Ce chapitre complète l'outillage commencé aux [fractions](02-nombres-rationnels-calcul-fractionnaire.md) : les préfixes milli et kilo n'y étaient que des facteurs $\frac{1}{1000}$ et 1000, ils deviennent ici $10^{-3}$ et $10^3$. L'écriture scientifique servira dès le [chapitre 8](08-statistiques.md) pour les grandes séries de mesures, et l'analyse d'unités en exposants deviendra au lycée le réflexe des incertitudes et de l'homogénéité.

# Exemple travaillé

**Le débit de copeaux, du micron au SI.** Sur une fraiseuse, la coupe enlève une couche de matière : largeur de passe $w = 12$ mm, épaisseur de copeau $e = 25$ µm, vitesse d'avance $v = 3$ m/s. Cette vitesse sert au calcul de la puissance de coupe $P = F \times v$ dans la [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md). Quel est le débit de matière enlevée, en m³/s (SI), puis en mm³/s ?

**Étape 1, tout convertir en unités SI de base.** On décale les virgules en comptant les rangs :

$$w = 12\ \text{mm} = 12 \times 10^{-3}\ \text{m} = 0{,}012\ \text{m}$$

$$e = 25\ \mu\text{m} = 25 \times 10^{-6}\ \text{m} = 0{,}000\,025\ \text{m}$$

($v$ est déjà en m/s, unité SI.)

**Étape 2, la formule.** La matière enlevée par seconde est un pavé de section $w \times e$ avancé à la vitesse $v$ :

$$Q = w \times e \times v$$

**Étape 3, le calcul en notation scientifique.** On regroupe les coefficients et les puissances de 10 :

$$Q = (1{,}2 \times 10^{-2}) \times (2{,}5 \times 10^{-5}) \times 3 = (1{,}2 \times 2{,}5 \times 3) \times 10^{-2-5} = 9 \times 10^{-7}\ \text{m}^3/\text{s}$$

**Contrôle d'homogénéité.** m × m × m/s = m³/s ✓ — le résultat est bien un volume par unité de temps, ce qui confirme que la formule relie les bonnes grandeurs.

**Étape 4, conversion en mm³/s.** $1\ \text{m}^3 = 10^9\ \text{mm}^3$ (un cube de 1000 mm d'arête) :

$$Q = 9 \times 10^{-7} \times 10^{9} = 9 \times 10^{2} = 900\ \text{mm}^3/\text{s}$$

Lecture physique : chaque seconde, la fraise arrache un petit dé de matière de $900\ \text{mm}^3$ — moins d'un sucre, mais 900 fois par seconde.

```python run
import math
w, e, v = 12e-3, 25e-6, 3.0     # m, m, m/s
Q = w * e * v
print(f"Q = {Q:.2e} m³/s")        # notation scientifique
print(f"Q = {Q*1e9:.0f} mm³/s")
print(f"contrôle d'ordre de grandeur : ~1e-6, obtenu {10**round(math.log10(Q)):.0e}")
```

![Pavé de copeaux : section 12 mm × 25 µm à l'échelle, avancée de 3 m en 1 s ; le volume enlevé 9×10⁻⁷ m³/s entouré, avec les trois unités écrites m·m·m/s = m³/s](img/puissances-debit.svg)

**Sur le graphe.**

- **Pavé.** La section est exagérée en hauteur pour être visible : 25 µm, c'est l'épaisseur d'un cheveu.
- **Échelles.** Les trois cotes portées en écriture scientifique : $1{,}2 \times 10^{-2}$, $2{,}5 \times 10^{-5}$, $3 \times 10^0$.
- **Interprétation.** Multiplier les coefficients et **additionner** les exposants : $-2 + (-5) + 0 = -7$. Le calcul et l'écriture scientifique font le même geste.

**Étape 5, interpréter.** Un atelier qui tourne 6 h par jour enlève ainsi $9 \times 10^{-7} \times 21\,600 \approx 0{,}019$ m³ d'acier par jour — l'exercice 7 chiffre l'année et la masse correspondante.

# Pièges classiques

> **Piège 1 — Multiplier les exposants ou les bases.** $10^4 \times 10^3 = 10^7$ (les exposants **s'additionnent**), pas $10^{12}$ (ils ne se multiplient pas) ; et $2^4 \times 2^3 = 2^7$, pas $4^7$ : la base ne se multiplie jamais, et on n'additionne les exposants qu'à base égale **Détection :** dans un produit de puissances de même base, ce sont les exposants qui s'additionnent, jamais les bases.

> **Piège 2 — Virgule mal placée en écriture scientifique.** $45\,000 = 4{,}5 \times 10^4$, pas $45 \times 10^3$ : un seul chiffre avant la virgule. $0{,}0025 = 2{,}5 \times 10^{-3}$, l'exposant est **négatif** dès que le nombre est plus petit que 1 **Détection :** en écriture scientifique, un seul chiffre avant la virgule ; l'exposant compte les décalages de virgule.

> **Piège 3 — Confondre préfixe et unité.** mm n'est pas « milli-mètre-de-moins » : $1\ \text{mm} = 10^{-3}$ m, donc convertir mm → m **divise** par 1000. Le sens de la conversion s'inverse avec le sens du préfixe — c'est le piège n°1 des contrôles de physique **Détection :** un préfixe se colle à l'unité ($1\ \text{mm} = 10^{-3}$ m) ; convertir, c'est changer la puissance de 10.

> **Piège 4 — $a^0 \neq 0$.** Quelle que soit la base non nulle, $a^0 = 1$. La règle ne vient pas d'une convention arbitraire : c'est la règle du quotient $\frac{a^m}{a^n} = a^{m-n}$ qui l'impose **Détection :** $a^0 = 1$ pour toute base non nulle ; un 0 obtenu signale une erreur de règle des signes.

> **Piège 5 — Écrire un résultat sans unité ni ordre de grandeur.** « Le débit est 9 » ne veut rien dire ; « $9 \times 10^{-7}$ m³/s » se vérifie, se compare, se convertit. En SI, un résultat = coefficient × puissance de 10 × unité **Détection :** tout résultat chiffré s'écrit coefficient × puissance de 10 × unité, sinon il ne se vérifie pas.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Calculer des puissances (×1)

1. Calculer : $2^3$, $5^2$, $10^4$, $(-3)^2$, $(-2)^3$.
2. Simplifier sous la forme d'une seule puissance : $3^5 \times 3^2$ ; $\dfrac{7^8}{7^5}$ ; $2^3 \times 5^3$.

**Solution**

1. **Écrire la multiplication abrégée, puis calculer.**

   $$2^3 = 2 \times 2 \times 2 = 8$$

   $$5^2 = 5 \times 5 = 25$$

   $$10^4 = 10 \times 10 \times 10 \times 10 = 10\,000$$

   $$(-3)^2 = (-3) \times (-3) = 9 \qquad (\text{moins } \times \text{ moins} = \text{plus})$$

   $$(-2)^3 = (-2) \times (-2) \times (-2) = 4 \times (-2) = -8$$

   Le signe d'une puissance dépend de la **parité** de l'exposant : un nombre négatif élevé à un exposant pair donne un positif, à un exposant impair un négatif.

2. **Appliquer les règles, base égale seulement.**

   $$3^5 \times 3^2 = 3^{5+2} = 3^7$$

   $$\frac{7^8}{7^5} = 7^{8-5} = 7^3$$

   $$2^3 \times 5^3 = (2 \times 5)^3 = 10^3 = 1000$$

   (règle inverse de $(a \times b)^n = a^n b^n$ : deux bases différentes, mais **même exposant**, donc on recombine les bases).

::: demonstration

**Données.** Un nombre $a \neq 0$ et des exposants entiers naturels $m$, $n$.

**On cherche.** La règle du produit des puissances, et celles qui en découlent.

**Raisonnement.** Démonstration directe : on écrit les puissances comme des multiplications abrégées et on compte les facteurs.

**Étape 1, le produit.** $a^m$ est un produit de $m$ facteurs égaux à $a$, $a^n$ un produit de $n$ facteurs. Leur produit met bout à bout les deux paquets :

$$\underbrace{a \times \dots \times a}_{m \text{ fois}} \times \underbrace{a \times \dots \times a}_{n \text{ fois}} = \underbrace{a \times \dots \times a}_{m+n \text{ fois}} = a^{m+n}$$

**Étape 2, le quotient.** $n$ facteurs $a$ du dénominateur rayent $n$ des $m$ facteurs du numérateur :

$$\frac{\overbrace{a \times \dots \times a}^{m \text{ fois}}}{\underbrace{a \times \dots \times a}_{n \text{ fois}}} = \underbrace{a \times \dots \times a}_{m-n \text{ fois}} = a^{m-n}$$

**Étape 3, la puissance de puissance.** $\left(a^m\right)^n$ est un produit de $n$ paquets de $m$ facteurs :

$$\underbrace{a^m \times a^m \times \dots \times a^m}_{n \text{ paquets}} = a^{\overbrace{m + m + \dots + m}^{n \text{ fois}}} = a^{m \times n}$$

**Étape 4, le cas $(ab)^n$.** Chaque paquet contient $n$ facteurs $a$ **et** $n$ facteurs $b$, qu'on peut regrouper :

$$(ab)^n = \underbrace{(ab)(ab)\dots(ab)}_{n \text{ fois}} = \underbrace{a \times \dots \times a}_{n} \times \underbrace{b \times \dots \times b}_{n} = a^n b^n$$

**Conclusion.** Toutes les règles se réduisent à une seule idée : **compter les facteurs**. Elles s'appliquent à base égale (produit, quotient) ou exposant égal (produit de bases).

:::

```python run
print(2**3, 5**2, 10**4, (-3)**2, (-2)**3)
print(3**5 * 3**2 == 3**7, 7**8 // 7**5 == 7**3, 2**3 * 5**3 == 10**3)
```

![Table des puissances : cinq petites barres de facteurs (2³ = 8, (−3)² = 9, (−2)³ = −8) et les trois simplifications fléchées vers 3⁷, 7³ et 10³](img/puissances-graphe-ex1.svg)

**Sur le graphe.**

- **Barres de facteurs.** Chaque puissance se voit comme une rangée de facteurs : compter, c'est calculer.
- **Flèches.** Les simplifications ne recalculent rien : elles réorganisent les facteurs.
- **Interprétation.** $(-3)^2$ et $(-2)^3$ montrent la règle des signes : pair = positif, impair = négatif.

## Exercice 2 — Puissances de 10 (×1)

Écrire sous la forme d'une seule puissance de 10, puis en écriture décimale :

1. $10^5 \times 10^2$
2. $\dfrac{10^8}{10^3}$
3. $\left(10^2\right)^4$
4. $10^{-4} \times 10^9$
5. $\dfrac{10^5}{10^9}$

**Solution**

1. **Additionner les exposants.** $10^5 \times 10^2 = 10^{5+2} = 10^7 = 10\,000\,000$.

2. **Soustraire.** $\dfrac{10^8}{10^3} = 10^{8-3} = 10^5 = 100\,000$.

3. **Multiplier les exposants.** $\left(10^2\right)^4 = 10^{2 \times 4} = 10^8 = 100\,000\,000$.

4. **Exposants négatifs inclus.** $10^{-4} \times 10^9 = 10^{-4+9} = 10^5 = 100\,000$. Un exposant négatif s'additionne comme un autre : $-4 + 9 = 5$.

5. **Résultat négatif possible.** $\dfrac{10^5}{10^9} = 10^{5-9} = 10^{-4} = 0{,}0001$. Diviser par $10^9$ (un milliard) rend le résultat très petit : l'exposant négatif le dit.

::: demonstration

**Données.** Des puissances de 10 d'exposants entiers quelconques.

**On cherche.** Les règles de combinaison, valables aussi pour les exposants négatifs.

**Raisonnement.** Démonstration directe : on prolonge le comptage des facteurs aux nombres plus petits que 1.

**Étape 1, le sens de l'exposant négatif.** La règle du quotient $\frac{a^m}{a^n} = a^{m-n}$, appliquée à $m = 0$, donne :

$$\frac{1}{a^n} = \frac{a^0}{a^n} = a^{0-n} = a^{-n}$$

L'écriture $a^{-n}$ est donc **forcée** par la règle des exposants : c'est l'inverse de $a^n$. Pour la base 10 : $10^{-3} = \frac{1}{1000}$.

**Étape 2, cohérence avec les fractions.** Multiplier par $10^{-3}$, c'est multiplier par $\frac{1}{1000}$, c'est-à-dire diviser par 1000 : la virgule recule de 3 rangs. Les deux descriptions — « exposant négatif » et « fraction de puissance » — disent la même chose.

**Étape 3, les règles restent vraies.** Le comptage des facteurs de l'exercice 1 ne suppose pas $m, n$ positifs : il suffit que l'écriture $a^{-n} = 1/a^n$ soit admise. Donc $10^m \times 10^n = 10^{m+n}$ et $\left(10^m\right)^n = 10^{mn}$ pour **tout** entier $m$, $n$.

**Conclusion.** Une seule famille de règles, des exposants positifs comme négatifs : additionner, soustraire, multiplier. Le signe de l'exposant dit seulement de quel côté de 1 se trouve la puissance.

:::

```python run
print(f"{10**5 * 10**2:,} = 10^7")
print(f"{10**8 // 10**3:,} = 10^5")
print(f"{(10**2)**4:,} = 10^8")
print(f"{10**-4 * 10**9:,} = 10^5")
print(f"{10**5 / 10**9} = 10^-4")
```

![Droite des puissances de 10 de 10⁻⁴ à 10⁸, graduée d'une puissance à l'autre ; chaque résultat de l'exercice repéré par une flèche partant de ses deux facteurs](img/puissances-graphe-ex2.svg)

**Sur le graphe.**

- **Droite.** Chaque cran vaut un facteur 10 : les exposants sont une échelle, pas des valeurs.
- **Flèches.** Multiplier avance sur l'échelle, diviser recule, de la somme des exposants.
- **Interprétation.** $10^{-4} \times 10^9$ : partir de $10^{-4}$ et avancer de 9 crans — l'addition des exposants est un déplacement sur l'échelle.

## Exercice 3 — Simplifier des expressions littérales (×2)

Simplifier (les lettres désignent des nombres non nuls) :

1. $x^5 \times x^3 \times x$
2. $\dfrac{x^9}{x^4 \times x^2}$
3. $\left(2x^3\right)^2 \times x^4$
4. $\dfrac{5x^7}{10x^2}$

**Solution**

1. **Base $x$ partout : additionner les exposants.** Attention, $x$ tout seul vaut $x^1$ (un seul facteur) :

   $$x^5 \times x^3 \times x = x^{5+3+1} = x^9$$

2. **Décomposer le bas d'abord, puis soustraire.** $x^4 \times x^2 = x^{4+2} = x^6$, puis :

   $$\frac{x^9}{x^6} = x^{9-6} = x^3$$

3. **Puissance de produit : tout s'élève au carré.** Le coefficient 2 aussi :

   $$\left(2x^3\right)^2 = 2^2 \times x^{3 \times 2} = 4x^6$$

   Puis le produit final :

   $$4x^6 \times x^4 = 4x^{10}$$

4. **Coefficients et exposants séparément.** Les nombres entre eux, les $x$ entre eux :

   $$\frac{5x^7}{10x^2} = \frac{5}{10} \times \frac{x^7}{x^2} = \frac{1}{2}\,x^5 = \frac{x^5}{2}$$

::: demonstration

**Données.** Une expression littérale faite de produits et quotients de puissances d'une même variable $x \neq 0$ et de nombres.

**On cherche.** Une écriture réduite de la forme $k \, x^n$.

**Raisonnement.** Démonstration directe : on sépare le calcul des coefficients de celui des exposants, puis on applique les règles.

**Étape 1, la commutativité.** Dans un produit, on peut regrouper les facteurs à volonté : les nombres d'un côté, les puissances de $x$ de l'autre. C'est ce qui autorise à traiter « $5$ et $10$ » séparément des « $x^7$ et $x^2$ » dans le quotient.

**Étape 2, les exposants.** Pour les puissances de $x$, les règles du comptage s'appliquent terme à terme :

$$\frac{x^7}{x^2} = x^{7-2} = x^5$$

**Étape 3, les coefficients.** $\frac{5}{10} = \frac{1}{2}$, en simplifiant par le facteur commun 5 (chapitre 2).

**Conclusion.** Toute expression à base unique se réduit à $k\,x^n$ : les coefficients forment une fraction de nombres, les exposants se combinent entre eux. Si les puissances de $x$ disparaissent entièrement ($n = 0$), le résultat est le coefficient seul, car $x^0 = 1$.

:::

```python run
# lois des puissances sur les exposants : x^a * x^b = x^(a+b) ; x^a / x^b = x^(a-b) ; (x^a)^b = x^(a*b)
print("x^5 * x^3 * x = x^%d" % (5 + 3 + 1))                    # x^9
print("x^9 / (x^4 * x^2) = x^%d" % (9 - (4 + 2)))               # x^3
print("(2 x^3)^2 * x^4 = %d x^%d" % (2**2, 3*2 + 4))            # 4 x^10
print("5 x^7 / (10 x^2) = %s x^%d" % (5/10, 7 - 2))             # 0.5 x^5
# contre-vérif numérique avec x = 2
x = 2.0
print("vérif x=2 :", x**5 * x**3 * x, "=", x**9,
      "|", x**9 / (x**4 * x**2), "=", x**3,
      "|", (2*x**3)**2 * x**4, "=", 4 * x**10,
      "|", 5*x**7 / (10*x**2), "=", 0.5 * x**5)
```

![Quatre expressions réduites : x⁹, x³, 4x¹⁰ et x⁵/2, chaque simplification montrée avec les exposants additionnés ou soustraits en couleur](img/puissances-graphe-ex3.svg)

**Sur le graphe.**

- **Réductions.** Chaque ligne part de l'expression complète et arrive à la forme $k x^n$.
- **Couleurs.** Les exposants combinés d'un côté, les coefficients de l'autre.
- **Interprétation.** $x$ tout seul cachait un exposant 1 : l'oublier fausse le premier calcul.

## Exercice 4 — Écriture scientifique (×2)

1. Écrire en notation scientifique : $45\,000\,000$ ; $3100$ ; $0{,}000\,072$ ; $0{,}5$.
2. Calculer en notation scientifique : $\left(3{,}5 \times 10^4\right) \times \left(2 \times 10^3\right)$.
3. Calculer en notation scientifique : $\dfrac{6 \times 10^{-3}}{1{,}5 \times 10^{-6}}$.
4. Classer par ordre de grandeur croissant : $7{,}2 \times 10^{-5}$ ; $3 \times 10^7$ ; $8{,}9 \times 10^{-3}$ ; $5 \times 10^8$.

**Solution**

1. **Un chiffre non nul avant la virgule, l'exposant compte les rangs.**

   $$45\,000\,000 = 4{,}5 \times 10^7$$

   (la virgule a reculé de 7 rangs). De même :

   $$3100 = 3{,}1 \times 10^3 \qquad 0{,}000\,072 = 7{,}2 \times 10^{-5} \qquad 0{,}5 = 5 \times 10^{-1}$$

2. **Coefficients ensemble, puissances ensemble.**

   $$\left(3{,}5 \times 10^4\right) \times \left(2 \times 10^3\right) = (3{,}5 \times 2) \times 10^{4+3} = 7 \times 10^7$$

   Le produit des coefficients ($3{,}5 \times 2 = 7$) reste entre 1 et 10 : pas besoin de réajuster.

3. **Diviser les coefficients, soustraire les exposants.**

   $$\frac{6 \times 10^{-3}}{1{,}5 \times 10^{-6}} = \frac{6}{1{,}5} \times 10^{-3-(-6)} = 4 \times 10^{3} = 4000$$

   **Vérification de sens** : diviser un petit nombre par un encore plus petit donne un grand nombre ✓.

4. **Comparer d'abord les exposants, puis les coefficients.** Les ordres de grandeur sont, dans l'ordre : $10^{-5}$, $10^{-3}$, $10^7$, $10^8$. Donc :

   $$7{,}2 \times 10^{-5} \;<\; 8{,}9 \times 10^{-3} \;<\; 3 \times 10^7 \;<\; 5 \times 10^8$$

::: demonstration

**Données.** Des nombres écrits sous la forme $a \times 10^n$ avec $1 \leq a < 10$, et leurs produits ou quotients.

**On cherche.** Les règles de calcul en notation scientifique, et le fait que l'écriture est unique.

**Raisonnement.** Démonstration directe : on applique les règles des puissances et la commutativité, puis on réajuste l'écriture.

**Étape 1, le produit.** Par commutativité et associativité :

$$\left(a \times 10^m\right) \times \left(b \times 10^n\right) = (a \times b) \times 10^{m+n}$$

Si $a \times b$ n'est plus entre 1 et 10 (par exemple $a = 6$, $b = 5$, $ab = 30$), on réécrit $30 = 3 \times 10$ et on ajuste l'exposant : le résultat se remet toujours en écriture scientifique.

**Étape 2, le quotient.**

$$\frac{a \times 10^m}{b \times 10^n} = \frac{a}{b} \times 10^{m-n}$$

**Étape 3, l'unicité.** Si un nombre s'écrivait $a \times 10^n = a' \times 10^{n'}$ avec $1 \leq a, a' < 10$ et $n \neq n'$, alors en supposant $n < n'$ :

$$a = a' \times 10^{n'-n} \geq a' \times 10 \geq 10$$

ce qui contredit $a < 10$. Donc $n = n'$ puis $a = a'$ : **l'écriture scientifique est unique**.

**Conclusion.** Le calcul en notation scientifique se fait en deux colonnes — coefficients d'un côté, exposants de l'autre — suivie d'un réajustement. L'unicité la rend adaptée aux échanges : même nombre, même écriture, partout.

:::

```python run
vals = [45_000_000, 3100, 0.000072, 0.5]
for v in vals:
    print(f"{v} = {v:.1e}")
print(f"{(3.5e4)*(2e3):.0e} ; {(6e-3)/(1.5e-6):.0e}")
```

![Axe des échelles de 10⁻⁵ à 10⁸ : les quatre nombres de la question 4 repérés, les deux à gauche de 1 et les deux à droite, avec leurs coefficients écrits](img/puissances-graphe-ex4.svg)

**Sur le graphe.**

- **Axe.** Chaque nombre tombe dans son « créneau » $[10^n\,;\,10^{n+1}]$ : l'exposant est l'adresse, le coefficient la position dans l'adresse.
- **Lecture.** Deux nombres très proches en coefficient ($7{,}2$ et $8{,}9$) sont très loin l'un de l'autre si leurs exposants diffèrent.
- **Interprétation.** Comparer en notation scientifique : exposants d'abord, coefficients ensuite — jamais l'inverse.

## Exercice 5 — Les préfixes du SI au poste de travail (×3, exercice pivot : usinage)

**Énoncé.** Une machine de mesure d'atelier affiche :

- une cote de $25\ \mu\text{m}$ (micromètres) ;
- une rugosité de $0{,}8\ \mu\text{m}$ ;
- une fréquence de broche de $12\,000$ tr/min, à convertir en s⁻¹ (hertz) ;
- une contrainte admissible de l'acier de $250\ \text{MPa}$ (mégapascals) — la résistance à la traction Rm de l'acier se mesure à l'essai : [matériaux et essais](../technologie-3eme/05-materiaux-essais.md).

![Échelle verticale des préfixes de n à T : les quatre grandeurs de l'énoncé placées à leur cran (0,8 µm, 25 µm, 200 s⁻¹, 250 MPa = 2,5×10⁸ Pa), chaque flèche de conversion annotée de la puissance de 10 utilisée](img/puissances-prefixes.svg)

1. Convertir $25\ \mu\text{m}$ en mm, puis en m, en détaillant chaque décalage.
2. La rugosité vaut quelle fraction de la cote ? Donner le résultat en pourcentage.
3. Convertir $12\,000$ tr/min en tours par seconde (s⁻¹). Une rotation dure combien de temps ?
4. Convertir $250\ \text{MPa}$ en Pa (pascals), puis en $\text{N/m}^2$ en utilisant $1\ \text{Pa} = 1\ \text{N/m}^2$ et $1\,\text{N} = 1\,\text{kg·m/s}^2$.

**Solution**

1. **Deux décalages successifs, chaque cran = un facteur 10.** De µ ($10^{-6}$) vers m ($10^0$), on multiplie par $10^{-6}$ :

   $$25\ \mu\text{m} = 25 \times 10^{-6}\ \text{m} = 0{,}000\,025\ \text{m}$$

   De µ vers m : millimètre d'abord ($10^{-3}$) :

   $$25\ \mu\text{m} = 0{,}025\ \text{mm}$$

   Contrôle de cohérence : $0{,}025\ \text{mm} \times 10^{-3} = 0{,}000\,025$ m ✓ — les deux chemins (µm → m direct, ou µm → mm → m) donnent le même résultat, car $10^{-3} \times 10^{-3} = 10^{-6}$.

2. **Un quotient de cotes — sans unité.**

   $$\frac{0{,}8\ \mu\text{m}}{25\ \mu\text{m}} = \frac{0{,}8}{25} = 0{,}032 = 3{,}2\ \%$$

   Les unités se simplifient (µm/µm) : le rapport est un nombre pur, comme le produit en croix du [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md). Trois pour cent de la cote en rugosité : c'est beaucoup pour une pièce de précision, d'où les exigences en % souvent notées sur les plans.

3. **Du minute à la seconde, une division par 60.**

   $$12\,000\ \text{tr/min} = \frac{12\,000\ \text{tours}}{60\ \text{s}} = 200\ \text{s}^{-1} = 200\ \text{Hz}$$

   L'unité hertz est le s⁻¹ du SI (une « grandeur quotient » du [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md)). Une rotation dure donc :

   $$\frac{1}{200}\ \text{s} = 0{,}005\ \text{s} = 5 \times 10^{-3}\ \text{s} = 5\ \text{ms}$$

   (l'inverse d'une fréquence en s⁻¹ est une durée en s : l'exposant change de signe).

4. **Descendre les préfixes, monter les unités de base.**

   $$250\ \text{MPa} = 250 \times 10^{6}\ \text{Pa} = 2{,}5 \times 10^{8}\ \text{Pa}$$

   Puis, avec $1\ \text{Pa} = 1\ \text{N/m}^2$ :

   $$2{,}5 \times 10^{8}\ \text{Pa} = 2{,}5 \times 10^{8}\ \frac{\text{N}}{\text{m}^2}$$

   Et avec $1\,\text{N} = 1\,\text{kg·m/s}^2$ :

   $$2{,}5 \times 10^{8}\ \frac{\text{N}}{\text{m}^2} = 2{,}5 \times 10^{8}\ \frac{\text{kg·m/s}^2}{\text{m}^2} = 2{,}5 \times 10^{8}\ \frac{\text{kg}}{\text{m·s}^2}$$

   (un mètre du haut se simplifie avec un mètre du bas). Contrôle : c'est bien l'écriture du pascal en unités de base du SI, kg/(m·s²) — un kilogramme par mètre et par seconde carrée.

::: demonstration

**Données.** Une grandeur $G$ mesurée avec un préfixe $p_1$ (facteur $10^{p_1}$), et deux préfixes $p_1$, $p_2$ quelconques de la table du SI.

**On cherche.** La règle générale de conversion entre préfixes, et le sens de lecture des unités dérivées.

**Raisonnement.** Démonstration directe : chaque préfixe est un facteur $10^p$ devant l'unité, et les facteurs se simplifient comme des fractions.

**Étape 1, la conversion.** La même grandeur s'écrit :

$$G = g \times 10^{p_1}\ \text{unités} = g' \times 10^{p_2}\ \text{unités}$$

En égalant et en divisant par $10^{p_2}$ :

$$g' = g \times 10^{p_1 - p_2}$$

C'est la règle « on multiplie par la puissance de 10 du préfixe de départ **moins** celle d'arrivée ». Pour µm → mm : $10^{-6-(-3)} = 10^{-3}$, on multiplie par 0,001 ✓.

**Étape 2, les unités dérivées.** Une unité dérivée est une expression fractionnaire d'unités de base. La lire en « par » : le newton par mètre carré (N/m²) se lit « des newtons sur chaque mètre carré ». Simplifier une unité composée suit les règles du calcul fractionnaire :

$$\frac{\text{kg·m/s}^2}{\text{m}^2} = \frac{\text{kg}}{\text{m·s}^2}$$

**Étape 3, l'inverse d'une fréquence.** Si $f = N/t$ (en s⁻¹), alors la durée d'un événement est $t = \dfrac{1}{f}$ :

$$f = 200\ \text{s}^{-1} \quad\Longrightarrow\quad t = \frac{1}{200\ \text{s}^{-1}} = \frac{1}{200}\ \text{s}$$

**Conclusion.** Les préfixes du SI sont une échelle en puissances de 10 : convertir, c'est additionner ou soustraire des exposants. Une unité dérivée se lit, se simplifie et se convertit comme une fraction de grandeurs.

:::

```python run
print(f"25 µm = {25e-6} m = {25e-6*1e3} mm")
print(f"rugosité/cote = {0.8/25:.3f} = {0.8/25*100} %")
print(f"12000 tr/min = {12000/60} s⁻¹ ; 1 tour = {1/200*1e3:.0f} ms")
print(f"250 MPa = {250e6:.1e} Pa = {250e6:.1e} N/m² = {250e6:.1e} kg/(m·s²)")
```

**Sur le graphe.**

- **Échelle.** Les quatre grandeurs se placent sur les crans successifs : de $10^{-9}$ (nano) à $10^{12}$ (téra) ; la rugosité ($0{,}8\ \mu\text{m} \approx 8 \times 10^{-7}$ m) et la contrainte ($250\ \text{MPa} = 2{,}5 \times 10^{8}$ Pa) sont séparées de plus de 14 ordres de grandeur ($10^{14{,}49}$ au calcul).
- **Flèches.** Chaque conversion est un déplacement de crans, annoté de sa puissance de 10.
- **Interprétation.** Un poste d'usinage joue sur **toute** l'échelle du SI en une même opération : des microns de copeaux aux mégapascals de contrainte.

## Exercice 6 — Homogénéité des formules (×4)

**Énoncé.** Rappels d'unités de base du SI : masse kg, longueur m, temps s. On note $m$ une masse, $v$ une vitesse (m/s), $a$ une accélération (m/s²), $F$ une force (N), $W$ une énergie (J), $P$ une puissance (W). On donne $1\,\text{N} = 1\,\text{kg·m/s}^2$ et $1\,\text{J} = 1\,\text{N·m}$.

![Trois formules en colonnes : F = m × a (homogène, N = kg·m/s² cochée en vert), W = m × v (incohérente, cochée en rouge avec l'analyse kg·m/s ≠ kg·m²/s²), P = F × v (homogène, W = kg·m²/s³ cochée en vert)](img/puissances-homogeneite.svg)

1. Montrer que la formule $F = m \times a$ est homogène, c'est-à-dire que les unités des deux côtés coïncident.
2. La formule $W = m \times v$ prétend donner une énergie. Vérifier son homogénéité. Que manque-t-il ?
3. Montrer que $P = F \times v$ (puissance = force × vitesse) est homogène avec le watt.
4. La formule $\rho = \dfrac{m}{V}$ est homogène (kg/m³). Un élève écrit la réciproque $V = \dfrac{m}{\rho}$ puis $V = \rho \times m$. Vérifier laquelle des deux est homogène.

**Solution**

1. **Substituer les unités et simplifier.** À droite : kg × m/s². L'unité du newton est précisément $1\,\text{N} = 1\,\text{kg·m/s}^2$. Donc :

   $$[\text{kg}] \times \left[\frac{\text{m}}{\text{s}^2}\right] = \frac{\text{kg·m}}{\text{s}^2} = \text{N}$$

   Les deux côtés portent des newtons : formule **homogène** ✓.

2. **Substituer, constater le décalage.** À droite : kg × m/s = kg·m/s (une **quantité de mouvement**, au passage). À gauche, le joule :

   $$1\ \text{J} = 1\ \text{N·m} = 1\ \frac{\text{kg·m}}{\text{s}^2} \times \text{m} = 1\ \frac{\text{kg·m}^2}{\text{s}^2}$$

   Comparons : kg·m/s à droite, kg·m²/s² à gauche. Les unités **ne coïncident pas** : il manque un facteur vitesse. La bonne formule est $W = \dfrac{1}{2}\,m\,v^2$ — en effet :

   $$\text{kg} \times \left(\frac{\text{m}}{\text{s}}\right)^2 = \frac{\text{kg·m}^2}{\text{s}^2} = \text{J}\ ✓$$

3. **Force × vitesse.** À droite :

   $$\frac{\text{kg·m}}{\text{s}^2} \times \frac{\text{m}}{\text{s}} = \frac{\text{kg·m}^2}{\text{s}^3}$$

   Et le watt : $1\,\text{W} = 1\,\text{J/s} = \dfrac{\text{kg·m}^2/\text{s}^2}{\text{s}} = \dfrac{\text{kg·m}^2}{\text{s}^3}$ ✓. Homogène : une puissance est une énergie **par** seconde, et multiplier une force par une vitesse donne bien des joules par seconde.

4. **Tester chaque réciproque.** La bonne réciproque, $V = \dfrac{m}{\rho}$ :

   $$\frac{\text{kg}}{\text{kg/m}^3} = \text{kg} \times \frac{\text{m}^3}{\text{kg}} = \text{m}^3\ ✓$$

   (diviser par une fraction, c'est multiplier par l'inverse — chapitre 2). L'écriture fausse, $V = \rho \times m$ :

   $$\frac{\text{kg}}{\text{m}^3} \times \text{kg} = \frac{\text{kg}^2}{\text{m}^3}$$

   Des kg²/m³ ne sont pas des m³ : **incohérent** ✗. C'est le même piège n°4 du [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md), désormais repérable en une ligne d'analyse d'unités.

::: demonstration

**Données.** Une formule reliant des grandeurs physiques, chacune munie de son unité SI, elle-même écrite en unités de base (kg, m, s…).

**On cherche.** Un test d'homogénéité, et ce qu'il garantit — ou non.

**Raisonnement.** Démonstration par substitution : on remplace chaque grandeur par son unité, on simplifie comme une fraction, puis on compare les deux côtés.

**Étape 1, le principe.** Si une formule $Y = f(X_1, \dots, X_k)$ est physiquement correcte, elle reste vraie quelles que soient les unités de mesure choisies : sa structure ne peut pas dépendre d'un choix humain. On montre alors que les unités des deux membres se recomposent identiquement :

$$[Y] = \left[f(X_1, \dots, X_k)\right]$$

**Étape 2, le test.** On écrit chaque unité en base SI, on simplifie les facteurs comme dans un calcul fractionnaire (chapitre 2), puis on compare exposant par exposant : l'exposant de kg, celui de m, celui de s. Un seul décalage invalide la formule.

**Étape 3, ce que le test garantit.** L'homogénéité est **nécessaire** : une formule non homogène est certainement fausse. Elle n'est pas **suffisante** : $W = m\,v^2$ est homogène (c'est 2 fois l'énergie cinétique) mais fausse sans le facteur $\frac{1}{2}$. Le test filtre les fautes d'unités, pas les fautes de physicien.

**Conclusion.** Substituer les unités, simplifier, comparer : trois gestes de calcul fractionnaire appliqués aux unités du SI. Toute formule retenue dans ce fil rouge passe ce test — et tout résultat numérique s'accompagne de son unité vérifiée.

:::

```python run
# analyse d'unités symbolique : exposants (kg, m, s)
N   = (1, 1, -2)   # kg·m/s²
J   = (1, 2, -2)   # kg·m²/s²
W   = (1, 2, -3)   # kg·m²/s³
def mul(u, v): return tuple(a+b for a, b in zip(u, v))
def div(u, v): return tuple(a-b for a, b in zip(u, v))
print("F = m·a :", mul((1,0,0), (0,1,-2)) == N)          # True
print("W = m·v :", mul((1,0,0), (0,1,-1)) == J)          # False
print("W = ½mv²:", mul((1,0,0), mul((0,1,-1),(0,1,-1))) == J)  # True
print("P = F·v :", mul(N, (0,1,-1)) == W)                # True
print("V = m/ρ :", div((1,0,0), (1,-3,0)) == (0,3,0))    # True
print("V = ρ·m :", mul((1,-3,0), (1,0,0)) == (0,3,0))    # False
```

**Sur le graphe.**

- **Colonnes.** Chaque formule porte son analyse d'unités écrite dessous, verdict à droite.
- **Rouge.** La formule $W = m \times v$ : le décalage kg·m/s contre kg·m²/s² se voit exposant par exposant.
- **Interprétation.** L'homogénéité se vérifie **sans aucun nombre** : c'est le premier contrôle d'une formule, avant tout calcul.

## Exercice 7 — L'année de copeaux (×5, synthèse)

**Énoncé.** On reprend l'exemple travaillé : débit de matière $Q = 9 \times 10^{-7}$ m³/s. La machine usine 6 h par jour, 220 jours par an. L'énergie annuelle se calcule avec $E = P \times t$ et se facture en kWh : voir le chapitre [énergie, conversions et rendement](../technologie-3eme/06-energie-sources-conversions-rendement.md). La masse volumique de l'acier est $\rho = 7{,}85\ \text{g/cm}^3$.

![Chronologie : 6 h/jour × 220 jours ; le volume annuel de copeaux V = 4,2768 m³ comparé à un cube équivalent de côté ≈ 1,6232 m ; la masse finale M ≈ 33 573 kg = 33,6 t d'acier transformée en copeaux](img/puissances-annee.svg)

1. Calculer le temps d'usinage annuel, en secondes, en écriture scientifique.
2. En déduire le volume de copeaux annuel, en m³, en écriture scientifique.
3. L'acier : convertir $\rho$ en kg/m³ (détailler comme au [chapitre 2](02-nombres-rationnels-calcul-fractionnaire.md)).
4. Calculer la masse d'acier transformée en copeaux sur l'année, en kg, puis en tonnes. La comparer au volume : le cube équivalent aurait quel côté ?
5. Le prix de l'acier est de 1,20 €/kg. Combien de matière coûte la transformation (avant valorisation des copeaux) ?
6. **Synthèse.** L'année suivante, le débit augmente de 25 % et la durée d'usinage annuelle augmente de 10 % (prix et masse volumique inchangés). Quel est le **coefficient multiplicateur global** du coût, et le nouveau coût annuel, en écriture scientifique ? Le vérifier par les unités.

**Solution**

1. **Secondes par jour, puis par an.** $6\ \text{h} = 6 \times 3600 = 21\,600$ s par jour. Par an :

   $$T = 21\,600 \times 220 = 4\,752\,000\ \text{s} \approx 4{,}752 \times 10^{6}\ \text{s}$$

2. **Volume = débit × temps** (proportionnalité du [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md) : $Q$ constante). On regroupe coefficients et exposants :

   $$V = Q \times T = 9 \times 10^{-7} \times 4{,}752 \times 10^{6} = (9 \times 4{,}752) \times 10^{-7+6}$$

   $$V = 42{,}768 \times 10^{-1} = 4{,}2768\ \text{m}^3 \quad (\text{affiché} \approx 4{,}28\ \text{m}^3\ ;\ \text{la valeur exacte } 4{,}2768 \text{ sert pour la suite})$$

   Réajustement d'écriture : $42{,}768 \times 10^{-1}$ n'est pas en notation scientifique (deux chiffres avant la virgule), on décale d'un rang vers l'exposant.

3. **Conversion détaillée.** Haut et bas séparément :

   $$7{,}85\ \frac{\text{g}}{\text{cm}^3} = \frac{7{,}85 \times 10^{-3}\ \text{kg}}{(10^{-2}\ \text{m})^3} = \frac{7{,}85 \times 10^{-3}}{10^{-6}}\ \frac{\text{kg}}{\text{m}^3} = 7{,}85 \times 10^{3}\ \frac{\text{kg}}{\text{m}^3} = 7850\ \text{kg/m}^3$$

4. **Masse = masse volumique × volume, avec la valeur exacte de V.**

   $$M = \rho \times V = 7{,}85 \times 10^{3} \times 4{,}2768 = 33\,572{,}88\ \text{kg} \approx 33\,573\ \text{kg} = 33{,}6\ \text{t}$$

   L'arrondi ne porte que sur l'affichage final ; le calcul a utilisé $V = 4{,}2768$ m³ sans arrondir. **Contrôle d'ordre de grandeur** : $4{,}2768$ m³ d'acier, c'est plus de 4 cubes d'un mètre cube, chacun pesant 7,85 t ; on attend donc plusieurs dizaines de tonnes ✓. **Le cube équivalent** : un cube de volume $4{,}2768$ m³ a pour côté :

   $$c = \sqrt[3]{4{,}2768} \approx 1{,}6232\ \text{m}$$

   (aperçu de la racine cubique ; contrôle sans arrondir : $1{,}6232^3 \approx 4{,}2769$ ✓). Un cube d'acier de hauteur d'épaule transformé entièrement en copeaux en un an.

5. **Coût matière.** Avec la masse exacte $M \approx 33\,573\ \text{kg}$ :

   $$C = 1{,}20\ \text{€/kg} \times 33\,573\ \text{kg} \approx 40\,287\ \text{€} \approx 4{,}0 \times 10^4\ \text{€}$$

   (calculer avec la valeur non arrondie, arrondir seulement à la fin). Une part importante part en copeaux : les copeaux se revendent (quelques centimes au kg), d'où l'intérêt de limiter la matière brute — chaque micron d'épaisseur de copeau compte à cette échelle.

6. **Coefficients successifs sur une chaîne complète.** Le débit passe de $Q$ à $1{,}25\,Q$ et le temps de $T$ à $1{,}10\,T$. Dans la chaîne de la démonstration, $C = p \times \rho \times Q \times T$ : les grandeurs $p$ et $\rho$ ne changent pas, les deux autres sont multipliées, donc le coût l'est par le **produit des coefficients** :

   $$k = 1{,}25 \times 1{,}10 = 1{,}375$$

   Nouveau coût, avec la valeur exacte $C = 40\,287{,}456$ € :

   $$C' = 1{,}375 \times 40\,287{,}456 = 55\,395{,}252\ \text{€} \approx 5{,}5 \times 10^{4}\ \text{€}$$

   **Contrôle par les unités** : 1,25 et 1,10 sont des coefficients **sans unité** (rapports de deux débits, de deux durées), donc le produit $k = 1{,}375$ est sans unité et $C'$ reste en euros ✓. Remarquer la composition : deux évolutions de +25 % et +10 % ne font pas +35 % mais **+37,5 %**, car les coefficients se multiplient — la règle des évolutions successives du [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md), appliquée ici à une chaîne complète débit → volume → masse → coût.

::: demonstration

**Données.** Un débit volumique $Q$ (en m³/s), constant pendant une durée $T$ ; une masse volumique $\rho$ (en kg/m³) ; un prix massique $p$ (en €/kg).

**On cherche.** Le volume, la masse et le coût annuels, en écriture scientifique, avec contrôle d'homogénéité à chaque étape.

**Raisonnement.** Démonstration directe : chaque grandeur s'obtient par un produit de grandeurs connues, et chaque produit se vérifie par ses unités.

**Étape 1, le volume.** $Q$ et $T$ sont proportionnelles au volume enlevé :

$$V = Q \times T, \qquad \frac{\text{m}^3}{\text{s}} \times \text{s} = \text{m}^3\ ✓$$

**Étape 2, la masse.** La masse volumique relie masse et volume :

$$M = \rho \times V, \qquad \frac{\text{kg}}{\text{m}^3} \times \text{m}^3 = \text{kg}\ ✓$$

**Étape 3, le coût.** Le prix au kilogramme relie masse et prix :

$$C = p \times M, \qquad \frac{\text{€}}{\text{kg}} \times \text{kg} = \text{€}\ ✓$$

**Étape 4, la chaîne.** La chaîne complète relie le temps au coût :

$$C = p \times \rho \times Q \times T$$

et son unité se recompose en une ligne : $\frac{\text{€}}{\text{kg}} \cdot \frac{\text{kg}}{\text{m}^3} \cdot \frac{\text{m}^3}{\text{s}} \cdot \text{s} = \text{€}$ — les kg et les m³ se simplifient en croix comme dans un produit de fractions (chapitre 2).

**Conclusion.** Une chaîne de proportionnalités se compose en multipliant les coefficients — et son homogénéité se vérifie en simplifiant les unités comme une fraction. Le résultat, en écriture scientifique, se compare d'un coup d'œil à n'importe quelle autre grandeur du SI.

:::

```python run
Q = 9e-7            # m³/s
T = 6 * 3600 * 220  # s/an
rho = 7.85e3        # kg/m³
prix = 1.20         # €/kg
V = Q * T
M = rho * V
C = prix * M
print(f"T = {T:.3e} s ; V = {V:.2e} m³")
print(f"M = {M:.2e} kg = {M/1000:.0f} t ; cube équivalent ~{M/1000/7.85:.2f} m³")
print(f"C = {C:,.0f} €")
# Question 6 : débit +25 %, durée +10 %
k = 1.25 * 1.10
C2 = prix * rho * (Q * 1.25) * (T * 1.10)
print(f"k = {k} (sans unité) ; C' = {C2} € = {C2/1000:.1f} k€")
```

![La chaîne complète : T → V (× Q) → M (× ρ) → C (× p), chaque flèche étiquetée de sa formule et son contrôle d'unités m³/s×s, kg/m³×m³, €/kg×kg ; au bout, 4×10⁴ €](img/puissances-graphe-ex7.svg)

**Sur le graphe.**

- **Chaîne.** Quatre grandeurs reliées par trois multiplications : le temps d'usinage finit en euros.
- **Contrôles.** Chaque flèche porte son analyse d'unités : elles se simplifient toutes.
- **Interprétation.** C'est la synthèse du fil 2 : puissance de 10 pour le temps (étape 1), préfixes pour la masse volumique (étape 3), et une chaîne homogène qui relie le micron au tonne — avec, à chaque étape, la proportionnalité du [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md).

**Une écriture scientifique n'est pas un style : c'est un contrat — un chiffre avant la virgule, un exposant qui dit l'échelle, une unité qui dit la grandeur.**

# Ce qu'il faut retenir

- $a^n$ = $a$ multiplié $n$ fois par lui-même ; $a^0 = 1$ ; $a^{-n} = \boldsymbol{\dfrac{1}{a^n}}$.
- Règles (base égale) : $\boldsymbol{a^m a^n = a^{m+n}}$ · $\boldsymbol{\frac{a^m}{a^n} = a^{m-n}}$ · $\boldsymbol{(a^m)^n = a^{mn}}$ ; et $\boldsymbol{(ab)^n = a^n b^n}$.
- Puissances de 10 : l'exposant compte les zéros, ou les rangs de décalage de la virgule.
- Écriture scientifique : $\boldsymbol{a \times 10^n}$ avec $1 \leq a < 10$ — unique pour chaque nombre.
- Préfixes SI : k = $10^3$, M = $10^6$, G = $10^9$, T = $10^{12}$ ; m = $10^{-3}$, µ = $10^{-6}$, n = $10^{-9}$. Convertir : multiplier par $10^{p_{\text{départ}} - p_{\text{arrivée}}}$.
- Unités de base du SI : s, m, kg, A, K, mol, cd ; dérivées : $1\,\text{N} = 1\,\text{kg·m/s}^2$, $1\,\text{J} = 1\,\text{kg·m}^2/\text{s}^2$, $1\,\text{W} = 1\,\text{kg·m}^2/\text{s}^3$, $1\,\text{Pa} = 1\,\text{kg/(m·s}^2)$.
- Homogénéité : substituer les unités, simplifier, comparer — nécessaire mais pas suffisant.
- Image mentale : une échelle où chaque cran est un facteur 10 ; les préfixes en sont les étiquettes.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Multiplier / diviser des puissances | additionner / soustraire les exposants | Exercices 1 et 2 |
| Élever une puissance à une puissance | multiplier les exposants | Exercice 2 |
| Réduire une expression littérale | coefficients d'un côté, $x^n$ de l'autre | Exercice 3 |
| Écrire en notation scientifique | $a \times 10^n$, $1 \leq a < 10$ | Exercice 4 |
| Comparer des grandes échelles | exposants d'abord, coefficients ensuite | Exercice 4 |
| Convertir un préfixe SI | $10^{p_{\text{départ}} - p_{\text{arrivée}}}$ | Exercice 5 |
| Vérifier une formule physique | analyse d'unités en base SI | Exercice 6 |
| Enchaîner conversions et grandeurs | écrire tout en base SI, puis composer | Exemple travaillé, exercice 7 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Les puissances](https://www.youtube.com/results?search_query=yvan+monka+puissances+3%C3%A8me)
- [Vidéo — Yvan Monka : Écriture scientifique](https://www.youtube.com/results?search_query=yvan+monka+%C3%A9criture+scientifique+3%C3%A8me)
- [Mathovore — Puissances et écriture scientifique 3e](https://mathovore.fr/les-puissances-de-10-cours-maths-38)
- [BIPM — Préfixes SI](https://www.bipm.org/fr/measurement-units/si-prefixes)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
