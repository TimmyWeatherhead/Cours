---
id: Timmy-TEC-1RE-MINC-001
titre: Mesures et incertitudes — méthode GUM, étalonnage et traçabilité
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, technologie, sti2d, GUM, incertitude-type, incertitude élargie, propagation, Welch-Satterthwaite, type A, type B, étalonnage, traçabilité, COFRAC, k = 2]
ordre: 7
resume: La méthode GUM (JCGM 100) exprime un résultat de mesure avec son incertitude : modèle Y = f(X1…Xn), incertitudes-types u(xi) de type A (s/√n) ou B (a/√3, a/k), loi de propagation uc² = Σ ci² ui², puis incertitude élargie U = k uc (k = 2, niveau de confiance ≈ 95 %). Résultat : p = 0,505 ± 0,002 bar. Fil rouge : la mesure de dépression du capteur de vide de la cellule, étalonnée en 2de.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [mesures, étalonnage, incertitudes (2de)](../technologie-seconde/07-mesures-etalonnage-incertitudes.md) · [capteurs, chaîne de mesure, métrologie (1re)](05-capteurs-metrologie.md) · [chaîne d'information : CAN, Shannon (2de)](../technologie-seconde/03-chaine-information-capteurs-can.md) · **Sert à** : [conduite de projet technologique](09-projet-technologique.md) (décision de conformité) · [sécurité](10-securite-systemes-durabilite.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de première STI2D (BO spécial n° 1 du 22 janvier 2019) · mesure et incertitudes : variabilité de la mesure, incertitude-type de type A et de type B, incertitude-type composée, écriture du résultat

> **Au-delà du programme** · La dérivée partielle, la loi de propagation générale et les degrés de liberté effectifs sont étudiés en BUT. En première, on calcule les coefficients de sensibilité avec une calculatrice ou un programme.

**À la fin de ce cours, vous saurez :**

- écrire un résultat de mesure avec son incertitude (exercice 5) ;
- calculer une incertitude-type à partir de mesures répétées (exercice 1) ;
- calculer une incertitude-type à partir d'une notice (exercice 2) ;
- combiner plusieurs incertitudes (exercices 3 et 4) ;
- savoir quand le facteur 2 convient (exercice 6) ;
- conduire un bilan complet (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un résultat de mesure s'écrit avec son incertitude

Dire « la dépression vaut 0,505 bar » est incomplet : toute mesure comporte une **incertitude**. Le bon résultat s'écrit **$p = 0{,}505 \pm 0{,}002\,\text{bar}$ (k = 2)**, c'est-à-dire que l'on attend la vraie valeur entre 0,503 et 0,507 bar, avec environ 95 % de confiance. La méthode officielle est le **GUM** (Guide pour l'expression de l'incertitude de mesure, JCGM 100, BIPM).

::: facile
Toute mesure a une incertitude.
On écrit : résultat ± incertitude élargie.
k = 2 signifie environ 95 % de confiance.
L'incertitude se calcule, elle ne se devine pas.
:::

## Le modèle de mesure et les incertitudes-types

Le mesurande $Y$ dépend de grandeurs d'entrée $X_1, \dots, X_n$ par un **modèle de mesure** $Y = f(X_1, \dots, X_n)$ : ici $p = (I - b)/a$ (droite d'étalonnage du capteur de vide). Chaque entrée a une **incertitude-type** $u(x_i)$ : **type A** (statistique, sur $n$ mesures : $u_A = s/\sqrt n$) ou **type B** (notice, résolution du convertisseur analogique-numérique, CAN : $u_B = a/\sqrt 3$ en loi uniforme).

Un **coefficient de sensibilité** $c_i$ dit de combien le résultat change quand une seule entrée change d'une unité. La **loi de propagation** combine le tout en une incertitude-type composée $u_c(y)$, puis on élargit : $U = k \, u_c$ avec $k = 2$.

::: facile
Le résultat se calcule à partir de plusieurs nombres.
Chaque nombre a sa propre incertitude.
On peut l'estimer en répétant la mesure.
On peut aussi la lire dans la notice.
Ensuite, on réunit toutes ces incertitudes.
:::

## Étalonnage et traçabilité

L'**étalonnage** compare le capteur à un **étalon** raccordé au Système international par une suite de comparaisons : c'est la **traçabilité**. Il fournit la droite $y = a x + b$ et ses incertitudes $u(a)$, $u(b)$.

![Trois sources, le courant, la pente et l'ordonnée, comptent pour 0,68, 0,63 et 0,63 mbar ; la racine de la somme des carrés donne 1,12 mbar, puis 2,24 mbar après multiplication par 2](img/07-gum-bilan.svg)

::: facile
Le modèle dit comment calculer le résultat.
Chaque entrée a une incertitude : type A (mesures répétées) ou type B (constructeur, résolution).
On combine : uc au carré égale la somme des carrés.
On élargit avec k = 2 pour 95 % de confiance.
:::

> **À retenir** : un résultat de mesure s'écrit $Y = y \pm U$ (unité, k = 2) ; $U$ vient de la loi de propagation GUM appliquée au modèle $Y = f(X_i)$.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Écart type expérimental | $s$ | $s = \sqrt{\dfrac{\sum (x_i - \bar{x})^2}{n - 1}}$ | unité de x |
| Incertitude-type A | $u_A$ | $u_A = \dfrac{s}{\sqrt n}$ | unité de x |
| Incertitude-type B (uniforme) | $u_B$ | $u_B = \dfrac{a}{\sqrt 3}$ (ou $\dfrac{a}{k}$) | unité de x |
| Coefficient de sensibilité | $c_i$ | $c_i = \dfrac{\partial f}{\partial x_i}$ | unité de Y / unité de $x_i$ |
| Incertitude-type composée | $u_c$ | $u_c^2(y) = \sum_i c_i^2 \, u^2(x_i)$ | unité de Y |
| Incertitude élargie | $U$ | $U = k \, u_c$ (k = 2) | unité de Y |
| Degrés de liberté effectifs | $\nu_{eff}$ | $\nu_{eff} = \dfrac{u_c^4}{\sum_i \dfrac{u_i^4}{\nu_i}}$ | sans unité |
| Résultat | — | $Y = y \pm U$ (k = 2) | unité de Y |

## La loi de propagation des incertitudes

Pour $Y = f(X_1, \dots, X_n)$, au voisinage du point de mesure :

$$u_c^2(y) = \sum_{i=1}^{n} c_i^2 \, u^2(x_i) \qquad c_i = \frac{\partial f}{\partial x_i}\Big|_{\text{point de mesure}}$$

**Ce que cela représente.**

- **Données.** Modèle $p = (I - b)/a$ ; $I = 12{,}10\,\text{mA}$, $a = 15{,}96\,\text{mA/bar}$, $b = 4{,}038\,\text{mA}$. Incertitudes : $u(I) = 0{,}0108\,\text{mA}$, $u(a) = 0{,}02\,\text{mA/bar}$, $u(b) = 0{,}01\,\text{mA}$.
- **Méthode.** Coefficients : $c_I = 1/a = 0{,}06266\,\text{bar/mA}$ ; $c_a = -(I-b)/a^2 = -p/a = -0{,}03165\,\text{bar}/(mA/bar)$ ; $c_b = -1/a = -0{,}06266\,\text{bar/mA}$.
- **Résultat.** $u_c^2 = (0{,}06266 \times 0{,}0108)^2 + (0{,}03165 \times 0{,}02)^2 + (0{,}06266 \times 0{,}01)^2 = 1{,}255 \times 10^{-6}\,bar^2$, donc $u_c = 1{,}12\,\text{mbar}$.
- **Interprétation.** Chaque source contribue au carré ; la plus forte (ici la mesure de I) domine, mais les autres ne sont pas négligeables.

::: demonstration Loi de propagation (cas linéaire)
**Données.** $Y = f(X_1, \dots, X_n)$, incertitudes-types $u(x_i)$ indépendantes.

**On cherche.** $u_c(y)$.

**Raisonnement.** Démonstration directe : développement de Taylor à l'ordre 1, $y - y_0 \approx \sum c_i (x_i - x_{i0})$ ; en passant aux variances (indépendance) : $\mathrm{Var}(y) = \sum c_i^2 \mathrm{Var}(x_i)$.
**Étape 1, linéarisation.** $c_i = \partial f/\partial x_i$ au point de mesure.
**Étape 2, variances.** $u_c^2(y) = \sum c_i^2 u^2(x_i)$.

**Conclusion.** $u_c^2(y) = \sum c_i^2 u^2(x_i)$ (unité de Y au carré). Analyse d'unités : $(U_y/U_{x_i})^2 \times U_{x_i}^2 = U_y^2$ ✓.

**Source.** [BIPM, *Guide pour l'expression de l'incertitude de mesure* (GUM), JCGM 100:2008, en français](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812)
:::

## Type A, type B et degrés de liberté effectifs

$$u_A = \frac{s}{\sqrt n} \qquad u_B = \frac{a}{\sqrt 3} \text{ (loi uniforme, demi-étendue } a) \qquad \nu_{eff} = \frac{u_c^4}{\sum_i \dfrac{u_i^4}{\nu_i}}$$

**Ce que cela représente.**

- **Données.** 5 mesures de $I$ donnent $s = 0{,}0237\,\text{mA}$, donc $u_A = 0{,}0237/\sqrt 5 = 0{,}0106\,\text{mA}$. Le CAN 12 bits couvre 20 mA : son pas vaut $q = 4{,}88\,\mu A$ et $u_{CAN} = q/(2\sqrt 3) = 1{,}41\,\mu A$.
- **Résultat.** $u(I) = \sqrt{0{,}0106^2 + 0{,}00141^2} = 0{,}0107\,\text{mA}$. On retient 0,0108 mA, par prudence. Seule la mesure répétée a peu de degrés de liberté : $5 - 1 = 4$. On trouve $\nu_{eff} \approx 30$, et $k = 2$ donne environ 95 % de confiance.
- **Interprétation.** Type A = ce qu'on a mesuré ; type B = ce que dit le constructeur ou la résolution de l'appareil. On combine les deux en sommant les carrés.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $Y$, $y$ | mesurande, valeur estimée | pression p = 0,505 bar |
| $X_i$, $x_i$ | grandeurs d'entrée | I, a, b |
| $u(x_i)$ | incertitude-type | 0,0108 mA |
| $c_i$ | coefficient de sensibilité | 0,06266 bar/mA |
| $u_c$ | incertitude-type composée | 1,12 mbar |
| $U = k u_c$ | incertitude élargie (k = 2) | 2,24 mbar ≈ 0,002 bar |
| $\nu_{eff}$ | degrés de liberté effectifs | environ 30 |

## Le regard du Système international

Les formules du GUM s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute des unités dérivées : $1\text{Pa} = 1\text{N/m}^2$ avec $1\text{ bar} = 10^5\text{ Pa}$ et $1\text{ mbar} = 100\text{ Pa}$, et $1\text{A}$ (la boucle 4–20 mA se lit en mA = $10^{-3}\text{ A}$). Toute incertitude se convertit dans l'unité du mesurande avant d'être combinée.

**La pression du capteur de vide, bar convertie en Pa avant le calcul.** Le modèle $p = (I - b)/a$ donne $p = 0{,}505\text{ bar}$ avec $u_c = 1{,}12\text{ mbar}$ :

$$p = 0{,}505\,\text{bar} \times 10^5\,\frac{\text{Pa}}{\text{bar}} = 50\,500\,\text{Pa} \qquad U = k\,u_c = 2 \times 1{,}12\,\text{mbar} \times 100\,\frac{\text{Pa}}{\text{mbar}} = 224\,\text{Pa} \;✓$$

Vérification : $\frac{U}{p} = \frac{224}{50\,500} = 0{,}44\,\%$ (soit 2,24 mbar ≈ 0,002 bar, comme au chapitre) ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $s = \sqrt{\dfrac{\sum (x_i - \bar{x})^2}{n - 1}}$ | unité de $x$ | unité de $x$ ✓ |
| $u_A = \dfrac{s}{\sqrt n}$ | unité de $x$ | unité de $x$ ✓ |
| $u_B = \dfrac{a}{\sqrt 3}$ | $a$ demi-étendue, unité de $x$ | unité de $x$ ✓ |
| $c_i = \dfrac{\partial f}{\partial x_i}$ | — | $\frac{U_Y}{U_{x_i}}$ ✓ |
| $u_c^2(y) = \sum_i c_i^2\, u^2(x_i)$ | — | $\left(\frac{U_Y}{U_{x_i}}\right)^2 \times U_{x_i}^2 = U_Y^2$ ✓ |
| $U = k\,u_c$ (k = 2) | unité de Y | unité de Y ✓ |
| $\nu_{eff} = \dfrac{u_c^4}{\sum_i \dfrac{u_i^4}{\nu_i}}$ | — | sans unité ✓ |
| $Y = y \pm U$ (k = 2) | unité de Y | unité de Y ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Une donnée dans une autre unité (mbar, mA, °C…) se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : étalonnage, droite<br/>des moindres carrés (ch. 7)"] --> B["1re : GUM, incertitude<br/>élargie U = k uc"]
    B --> C["Projet (ch. 9) :<br/>décision de conformité ± U"]
    B --> D["Sécurité (ch. 10) :<br/>marge de sécurité"]
```

Le chapitre 7 de 2de donnait la droite d'étalonnage $I = 15{,}96 p + 4{,}038$ et l'incertitude élargie simplifiée $U = 2s$. Ce chapitre applique le **GUM complet** : modèle de mesure, incertitudes-types A et B de chaque entrée, loi de propagation . C'est la méthode de référence des laboratoires.

# Exemple travaillé

**Bilan GUM complet de la mesure de dépression du capteur de vide de la cellule.** Modèle : $p = (I - b)/a$ avec $a = 15{,}96\,\text{mA/bar}$, $b = 4{,}038\,\text{mA}$ (étalonnage 2de), mesure $I = 12{,}10\,\text{mA}$. Incertitudes : $u(I) = 0{,}0108\,\text{mA}$ (5 mesures, $s = 0{,}0237\,\text{mA}$, plus CAN), $u(a) = 0{,}02\,\text{mA/bar}$, $u(b) = 0{,}01\,\text{mA}$ (certificat d'étalonnage, k = 2 → divisé par 2). Calculer $p$, les trois contributions, $u_c$, $U$ (k = 2) et écrire le résultat.

**Étape 1, la valeur estimée.**

$$p = \frac{12{,}10 - 4{,}038}{15{,}96} = \frac{8{,}062}{15{,}96} = 0{,}50514\,\text{bar} \approx 0{,}505\,\text{bar}$$

**Étape 2, les coefficients de sensibilité.**

$$c_I = \frac{1}{a} = \frac{1}{15{,}96} = 0{,}062657\,\text{bar/mA} \qquad c_a = -\frac{I - b}{a^2} = -\frac{p}{a} = -0{,}031648 \qquad c_b = -\frac{1}{a} = -0{,}062657\,\text{bar/mA}$$

**Étape 3, les trois contributions.**

$$c_I u(I) = 0{,}062657 \times 0{,}0108 = 6{,}767 \times 10^{-4}\,\text{bar}$$

$$|c_a| u(a) = 0{,}031648 \times 0{,}02 = 6{,}330 \times 10^{-4}\,\text{bar} \qquad |c_b| u(b) = 0{,}062657 \times 0{,}01 = 6{,}266 \times 10^{-4}\,\text{bar}$$

**Étape 4, l'incertitude-type composée.**

$$u_c^2 = (6{,}767 \times 10^{-4})^2 + (6{,}330 \times 10^{-4})^2 + (6{,}266 \times 10^{-4})^2 = 1{,}255 \times 10^{-6}\,bar^2$$

$$u_c = 1{,}120 \times 10^{-3}\,\text{bar} = 1{,}12\,\text{mbar}$$

**Étape 5, l'incertitude élargie et le résultat.** $U = 2 \times 1{,}12 = 2{,}24\,\text{mbar} \approx 0{,}002\,\text{bar}$ (un chiffre significatif, et $p$ s'arrête à la même décimale) :

$$\boxed{p = 0{,}505 \pm 0{,}002\,\text{bar} \; (k = 2)}$$

**Étape 6, interpréter.** L'intervalle à 95 % va de 0,503 à 0,507 bar. Le chapitre 5 demande au moins 0,6246 bar. Tout l'intervalle est en dessous : ce jour-là, la dépression ne suffit pas. On compare toujours l'intervalle entier à l'exigence.

```python run
import math
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")
I, a, b = 12.10, 15.96, 4.038
uI, ua, ub = 0.0108, 0.02, 0.01
p = (I - b) / a
cI = 1 / a
ca = -(I - b) / a ** 2
cb = -1 / a
contrib = [cI * uI, abs(ca) * ua, abs(cb) * ub]
uc = math.sqrt(sum(c * c for c in contrib))
U = 2 * uc
print("p = (12,10 - 4,038)/15,96 =", fr(p, 5), "bar")
print("contributions (bar) : I :", fr(contrib[0], 7), "; a :",
      fr(contrib[1], 7), "; b :", fr(contrib[2], 7))
print("uc =", fr(uc * 1000, 3), "mbar ; U = 2 uc =", fr(U * 1000, 2), "mbar =",
      fr(U, 4), "bar")
print("résultat : p =", fr(p, 3), "+/-", fr(U, 3),
      "bar (k = 2) ; intervalle [", fr(p - U, 3), ";", fr(p + U, 3), "] bar")
```

![Une courbe en cloche centrée sur 505,1 mbar ; la zone bleue, à 1,12 mbar près, contient 68 % de l'aire ; avec les zones vertes, à 2,24 mbar près, on atteint 95 %](img/07-graphe-incertitudes.svg)

**Sur le graphe.**

- **Centre.** Le sommet est à 505,1 mbar : c'est la valeur calculée.
- **Lecture.** À une incertitude-type du centre, on couvre 68 % de l'aire. À deux incertitudes-types, on en couvre 95 %.
- **Interprétation.** Élargir avec $k = 2$ rend l'annonce bien plus sûre. C'est l'intervalle large que l'on compare à l'exigence de 0,6246 bar.

# Pièges classiques

> **Piège classique** : confondre incertitude-type $u$ et incertitude élargie $U$. $u_c = 1{,}12\,\text{mbar}$ est l'écart type ; le résultat s'écrit avec $U = 2 u_c = 2{,}24\,\text{mbar}$. Écrire « ± 1,12 mbar (95 %) » est faux : 1,12 mbar ne couvre que 68 %. **Détection** : le résultat final s'écrit toujours avec $U = k u_c$, ici avec $k = 2$.

> **Piège n°2** : appliquer la propagation sans les coefficients de sensibilité. Traiter $p = (I-b)/a$ « à l'aveugle » en mettant $u(p) = (u(I) + u(b))/a$ surestime (somme au lieu de somme quadratique) ; oublier le terme en $a$ sous-estime. **Détection** : toujours calculer $c_i = \partial f/\partial x_i$ pour chaque entrée.

> **Piège n°3** : arrondir avant la fin. Garder $u_c = 1{,}1201 \times 10^{-3}$ jusqu'au bout, et n'arrondir que $U$ à la fin (1 chiffre significatif, ou 2 si le premier est 1), en alignant $y$ sur la même décimale. **Détection** : « valeur approchée » sur la dernière ligne seulement.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Type A

**Difficulté : 1/5**

Une autre série de 5 mesures de $I$ donne 12,08 ; 12,12 ; 12,10 ; 12,09 ; 12,11 mA. Calculer $\bar{x}$, $s$ et $u_A$.

**Solution**

$\bar{x} = 12{,}10\,\text{mA}$ ; $s = \sqrt{\dfrac{(0{,}02)^2 + (0{,}02)^2 + 0 + (0{,}01)^2 + (0{,}01)^2}{4}} = \sqrt{\dfrac{0{,}001}{4}} = 0{,}0158\,\text{mA}$ ; $u_A = 0{,}0158/\sqrt 5 = 0{,}00707\,\text{mA}$.

```python run
import math
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")
xs = [12.08, 12.12, 12.10, 12.09, 12.11]
n = len(xs)
xb = sum(xs) / n
s = math.sqrt(sum((x - xb) ** 2 for x in xs) / (n - 1))
print("moyenne =", fr(xb, 3), "mA ; s =", fr(s, 4), "mA ; u_A = s/racine(5) =",
      fr(s / math.sqrt(n), 5), "mA")
```

::: demonstration
**Données.** $n = 5$ mesures $x_i$.

**On cherche.** $\bar{x}$, $s$, $u_A$.

**Raisonnement.** Démonstration directe : moyenne ; écart type (n−1 au dénominateur) ; $u_A = s/\sqrt n$.

**Conclusion.** $u_A = 0{,}00707\,\text{mA}$. Analyse d'unités : mA ✓.
:::

## Exercice 2 — Type B (CAN)

**Difficulté : 2/5**

Un CAN 12 bits couvre 20 mA. Son quantum vaut $q = 20/4096\,\text{mA}$. Calculer l'incertitude-type de quantification $u = q/(2\sqrt 3)$ (loi uniforme).

**Solution**

$$q = 4{,}8828 \times 10^{-3}\,\text{mA} \qquad u = \frac{q}{2\sqrt 3} = \frac{4{,}8828 \times 10^{-3}}{3{,}464} = 1{,}410 \times 10^{-3}\,\text{mA} = 1{,}41\,\mu A$$

```python run
import math
def fr(x, nd=6):
    return format(x, "." + str(nd) + "f").replace(".", ",")
q = 20 / 2**12
u = q / (2 * math.sqrt(3))
print("q =", fr(q, 6), "mA ; u = q/(2 racine 3) =", fr(u * 1000, 2), "µA")
```

::: demonstration
**Données.** CAN 12 bits, plage 20 mA.

**On cherche.** $u$ de quantification.

**Raisonnement.** Démonstration directe : $q = \Delta/2^n$ ; loi uniforme sur $[-q/2, q/2]$ : $u = (q/2)/\sqrt 3 = q/(2\sqrt 3)$.

**Conclusion.** $u = 1{,}41\,\mu A$. Analyse d'unités : mA ✓.
:::

## Exercice 3 — Propagation sur une somme

**Difficulté : 3/5**

$Y = X_1 + X_2$ avec $u(x_1) = 0{,}3\,\text{mm}$, $u(x_2) = 0{,}4\,\text{mm}$ indépendantes. Calculer $u_c(y)$. Que vaudrait une somme directe (sans les carrés) ?

**Solution**

$$u_c = \sqrt{0{,}3^2 + 0{,}4^2} = \sqrt{0{,}25} = 0{,}5\,\text{mm}$$

Somme directe : $0{,}3 + 0{,}4 = 0{,}7\,\text{mm}$ (surestime de 40 %).

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("uc = racine(0,3^2 + 0,4^2) =", fr(math.sqrt(0.3 ** 2 + 0.4 ** 2), 2),
      "mm ; somme directe =", fr(0.3 + 0.4, 1), "mm (surestime)")
```

::: demonstration
**Données.** $Y = X_1 + X_2$, $u_1 = 0{,}3$, $u_2 = 0{,}4$ (mm), indépendantes.

**On cherche.** $u_c$.

**Raisonnement.** Démonstration directe : $c_1 = c_2 = 1$ ; $u_c^2 = 1^2 u_1^2 + 1^2 u_2^2$.

**Conclusion.** $u_c = 0{,}5\,\text{mm}$. Analyse d'unités : mm ✓.
:::

## Exercice 4 — Propagation sur un produit

**Difficulté : 3/5**

$Y = X_1 \times X_2$, $x_1 = 10\,\text{mm}$, $u_1 = 0{,}1\,\text{mm}$ ; $x_2 = 5\,\text{mm}$, $u_2 = 0{,}05\,\text{mm}$. Calculer $y$ et $u_c(y)$ (indépendantes).

**Solution**

$y = 50\,\text{mm}^2$ ; $c_1 = x_2 = 5$, $c_2 = x_1 = 10$ ;

$$u_c = \sqrt{(5 \times 0{,}1)^2 + (10 \times 0{,}05)^2} = \sqrt{0{,}25 + 0{,}25} = 0{,}707\,\text{mm}^2$$

(Remarque : $u_c/y = \sqrt{(u_1/x_1)^2 + (u_2/x_2)^2} = \sqrt{0{,}01^2 + 0{,}01^2} = 1{,}41\,\%$.)

```python run
import math
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
y = 10 * 5
uc = math.sqrt((5 * 0.1) ** 2 + (10 * 0.05) ** 2)
print("y =", y, "mm2 ; uc =", fr(uc, 3), "mm2 ; uc/y =", fr(uc / y * 100, 2),
      "%")
```

::: demonstration
**Données.** $Y = X_1 X_2$, $x_1 = 10$, $x_2 = 5$, $u_1 = 0{,}1$, $u_2 = 0{,}05$.

**On cherche.** $u_c$.

**Raisonnement.** Démonstration directe : $c_1 = \partial f/\partial x_1 = x_2$ ; $c_2 = x_1$ ; puis somme quadratique.

**Conclusion.** $u_c = 0{,}707\,\text{mm}^2$. Analyse d'unités : mm × mm = mm² ✓.
:::

## Exercice 5 — Incertitude élargie

**Difficulté : 4/5**

$u_c = 1{,}12\,\text{mbar}$ (exemple travaillé). Calculer $U$ avec k = 2, puis le niveau de confiance approximatif avec k = 1. Écrire le résultat complet si $y = 0{,}505\,\text{bar}$.

**Solution**

$U = 2 \times 1{,}12 = 2{,}24\,\text{mbar} \approx 0{,}002\,\text{bar}$ (arrondi à 1 chiffre significatif). Résultat : $p = 0{,}505 \pm 0{,}002\,\text{bar}$ (k = 2, ≈ 95 %). Avec k = 1 : ± 1,12 mbar, ≈ 68 % seulement.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
uc = 1.12
print("U = 2 x", fr(uc, 2), "=", fr(2 * uc, 2),
      "mbar ~ 0,002 bar (k=2, 95 %) ; k=1 :", fr(uc, 2), "mbar (68 %)")
print("résultat : 0,505 +/- 0,002 bar (k = 2)")
```

::: demonstration
**Données.** $u_c = 1{,}12\,\text{mbar}$, $y = 0{,}505\,\text{bar}$.

**On cherche.** $U$ et le résultat.

**Raisonnement.** Démonstration directe : $U = k u_c$ ; k = 2 ↔ loi normale ↔ 95,4 %.

**Conclusion.** $p = 0{,}505 \pm 0{,}002\,\text{bar}$ (k = 2). Analyse d'unités : bar ✓.
:::

## Exercice 6 — Welch-Satterthwaite

**Difficulté : 4/5**

Trois contributions indépendantes : $u_1 = 0{,}6$ (ν₁ = 4), $u_2 = 0{,}4$ (ν₂ = 20), $u_3 = 0{,}3$ (ν₃ = ∞). Calculer $u_c$ et $\nu_{eff}$. k = 2 est-il justifié ?

**Solution**

$u_c^2 = 0{,}36 + 0{,}16 + 0{,}09 = 0{,}61$ → $u_c = 0{,}781$.

$$\nu_{eff} = \frac{0{,}61^2}{\dfrac{0{,}6^4}{4} + \dfrac{0{,}4^4}{20} + 0} = \frac{0{,}3721}{0{,}0324 + 0{,}00128} = \frac{0{,}3721}{0{,}03368} = 11{,}05$$

$\nu_{eff} \approx 11$ : k = 2 donne un peu moins de 95 % (≈ 93 % avec la loi de Student) ; on le note dans le rapport.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
u = [0.6, 0.4, 0.3]
nu = [4, 20, 10**9]
uc2 = sum(x * x for x in u)
uc = math.sqrt(uc2)
nueff = uc2 ** 2 / sum(u[i] ** 4 / nu[i] for i in range(3))
print("uc =", fr(uc, 3), "; nu_eff =", fr(nueff, 1), "(k=2 → ~93-95 %)")
```

::: demonstration
**Données.** $u_i$, $\nu_i$.

**On cherche.** $u_c$, $\nu_{eff}$.

**Raisonnement.** Démonstration directe : $u_c^2 = \sum u_i^2$ ; formule de Welch-Satterthwaite.

**Conclusion.** $u_c = 0{,}781$ ; $\nu_{eff} = 11$. Analyse d'unités : sans unité ✓.

**Source.** [BIPM, *Guide pour l'expression de l'incertitude de mesure* (GUM), JCGM 100:2008, en français](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812)
:::

## Exercice 7 — Bilan GUM de la position du convoyeur (exercice pivot : métrologie complète)

**Difficulté : 5/5**

On mesure la position du carton sur le convoyeur avec le codeur incrémental du chapitre 5 ($N = 1024$, roue $D = 100\,\text{mm}$). Le modèle est $x = n \, r_{lin}$ avec $r_{lin} = \pi D/(4N)$ et $n$ = nombre de fronts comptés. Le fabricant donne le diamètre de roue avec $u(D) = 0{,}05\,\text{mm}$ (k = 2). Le comptage est exact (incertitude nulle). À un instant donné, $n = 35\,000$ fronts.

![Une roue de codeur de 100 mm de diamètre, connue à 0,025 mm près, roule sur le convoyeur ; le carton est à 2 684,5 mm, avec une incertitude élargie de 1,34 mm](img/07-pivot-gum.svg)

1. Calculer $r_{lin}$ et $x$.
2. Calculer $u(D) = 0{,}05/2$ (k = 2) puis $u(r_{lin}) = \dfrac{\pi}{4N} u(D)$ (propagation, $c_D = \pi/(4N)$).
3. Calculer $u_c(x) = n \, u(r_{lin})$ (le comptage est exact : $u(n) = 0$), puis $U = 2 u_c$, et écrire le résultat complet.
4. Le carton fait 600 mm de long : la résolution 0,0767 mm suffit-elle pour détecter le front avant ? Et l'incertitude élargie $U$ est-elle négligeable devant 600 mm ?

**Rappel.** La résolution linéaire du codeur vaut $r_{lin} = \pi D/(4N)$ et le quantum du CAN $q = U_{max}/2^n$ ([capteurs, métrologie](05-capteurs-metrologie.md) ; [chaîne d'information, 2de](../technologie-seconde/03-chaine-information-capteurs-can.md)).

**Solution**

1. $r_{lin} = \pi \times 100/4096 = 0{,}076699\,\text{mm}$ ; $x = 35\,000 \times 0{,}076699 = 2684{,}46\,\text{mm} = 2{,}6845\,\text{m}$.

2. $u(D) = 0{,}05/2 = 0{,}025\,\text{mm}$. $c_D = \partial x/\partial D = n \pi/(4N) = 35\,000 \times \pi/4096 = 26{,}845\,\text{mm/mm}$. Donc $u(x)$ via D : $c_D \, u(D) = 26{,}845 \times 0{,}025 = 0{,}6711\,\text{mm}$. (Autre écriture : $u(r_{lin}) = \pi u(D)/(4N) = 1{,}9175 \times 10^{-5}\,\text{mm}$, et $u_c(x) = n \, u(r_{lin}) = 0{,}6711\,\text{mm}$.)

3. $u_c = 0{,}6711\,\text{mm}$ ; $U = 2 \times 0{,}6711 = 1{,}34\,\text{mm} = 0{,}00134\,\text{m}$, arrondi à deux chiffres significatifs (le premier est 1) : $U \approx 0{,}0013\,\text{m}$. Résultat :

   $$x = 2{,}6845 \pm 0{,}0013\,\text{m} \; (k = 2)$$

4. Résolution 0,0767 mm ≪ 600 mm ✓ (le front avant est détecté environ 7800 fois plus finement que la longueur du carton). $U = 1{,}34\,\text{mm} \ll 600\,\text{mm}$ ✓ : l'incertitude vaut 0,22 % de la cote du carton, négligeable ici.

```python run
import math
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")
N, D, n = 1024, 100.0, 35000
uD = 0.05 / 2
r_lin = math.pi * D / (4 * N)
x = n * r_lin
u_r = math.pi * uD / (4 * N)
uc = n * u_r
U = 2 * uc
print("r_lin =", fr(r_lin, 4), "mm ; x =", fr(x / 1000, 4), "m")
print("u(D) =", fr(uD, 3), "mm ; u(r_lin) =", fr(u_r, 7),
      "mm ; uc = n u(r_lin) =", fr(uc, 4), "mm ; U =", fr(U, 3), "mm")
print("résultat : x =", fr(x / 1000, 4), "+/-", fr(U / 1000, 4),
      "m (k = 2) ; U/600 mm =", fr(U / 600 * 100, 3), "%")
```

::: demonstration
**Données.** $x = n\pi D/(4N)$, $n = 35\,000$ (exact), $D = 100\,\text{mm}$, $u(D) = 0{,}025\,\text{mm}$.

**On cherche.** $x$, $u_c$, $U$, le résultat.

**Raisonnement.** Démonstration directe : modèle linéaire en D ; $c_D = n\pi/(4N)$ ; $u_c = c_D u(D)$ (u(n) = 0) ; $U = 2 u_c$.
**Étape 1, valeur.** $x = 2{,}6845\,\text{m}$.
**Étape 2, sensibilité.** $c_D = n\pi/(4N) = 26{,}845$.
**Étape 3, incertitude.** $u_c = c_D u(D) = 0{,}671\,\text{mm}$ ; $U = 1{,}34\,\text{mm} = 0{,}0013\,\text{m}$.

**Conclusion.** $x = 2{,}6845 \pm 0{,}0013\,\text{m}$ (k = 2) ; U vaut 0,22 % de la cote du carton (600 mm), négligeable. Analyse d'unités : m ✓.

**Source.** [BIPM, *Guide pour l'expression de l'incertitude de mesure* (GUM), JCGM 100:2008, en français](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que manque-t-il à « p = 0,505 bar » ?
2. Comment passe-t-on d'une incertitude composée à une incertitude élargie ?
3. Quelle incertitude-type pour une demi-étendue de 0,3 mm en loi uniforme ?
4. Combien vaut la combinaison de 0,3 mm et 0,4 mm ?
5. Une dépression de 0,505 bar suffit-elle s'il en faut 0,6246 ?

**Solution**

1. L'incertitude et son facteur d'élargissement. À revoir : [Un résultat de mesure s'écrit avec son incertitude](#un-resultat-de-mesure-s-ecrit-avec-son-incertitude).
2. On la multiplie par le facteur $k$, le plus souvent 2. À revoir : [Type A, type B et degrés de liberté effectifs](#type-a-type-b-et-degres-de-liberte-effectifs).
3. $0{,}3/\sqrt{3} = 0{,}17\,\text{mm}$. À revoir : [Type A, type B et degrés de liberté effectifs](#type-a-type-b-et-degres-de-liberte-effectifs).
4. $0{,}5\,\text{mm}$, et non 0,7 mm. À revoir : [Exercice 3 — Propagation sur une somme](#exercice-3-propagation-sur-une-somme).
5. Non : même la borne haute, 0,507 bar, reste en dessous. À revoir : [Exemple travaillé](#exemple-travaille).

## L'essentiel

- Résultat complet : $\boldsymbol{Y = y \pm U}$ (unité, k = 2, ≈ 95 %) avec $\boldsymbol{U = k\,u_c}$.
- Modèle de mesure $Y = f(X_i)$ ; incertitudes-types :
  - $\boldsymbol{u_A = \dfrac{s}{\sqrt n}}$ \quad $\boldsymbol{u_B = \dfrac{a}{\sqrt 3}}$ (uniforme) ou $\dfrac{a}{k}$
- Loi de propagation (GUM) :
  - $\boldsymbol{u_c^2(y) = \sum_i c_i^2 u^2(x_i)}$ \quad $\boldsymbol{c_i = \dfrac{\partial f}{\partial x_i}}$
- Degrés de liberté effectifs : $\boldsymbol{\nu_{eff} = \dfrac{u_c^4}{\sum u_i^4/\nu_i}}$ (Welch-Satterthwaite).
- Fil rouge : capteur de vide — $p = 0{,}505 \pm 0{,}002\,\text{bar}$ (k = 2) ; codeur — $x = 2{,}6845 \pm 0{,}0013\,\text{m}$.
- Image mentale : la mesure au centre, et autour une zone de rayon $U$ où l'on attend la vraie valeur.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Incertitude-type A (n mesures) | $u_A = s/\sqrt n$, $s = \sqrt{\sum(x_i-\bar x)^2/(n-1)}$ | Ex. 1 |
| Incertitude-type B (CAN, constructeur) | $u_B = a/\sqrt 3$ ou $a/k$ | Ex. 2 |
| Combiner des incertitudes indépendantes | $u_c^2 = \sum c_i^2 u_i^2$ | Ex. 3, 4 |
| Écrire le résultat final | $Y = y \pm U$, $U = 2u_c$ | Ex. 5 |
| Degrés de liberté effectifs | $\nu_{eff} = u_c^4 / \sum u_i^4/\nu_i$ | Ex. 6 |
| Bilan GUM complet (ex. position) | modèle + sensibilités + U | Ex. 7 |

# Ressources et liens

## Sources du cours

- [BIPM, *Guide pour l'expression de l'incertitude de mesure* (GUM), JCGM 100:2008, en français](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812) : type A, type B, propagation et annexe G.
- [BIPM, *Vocabulaire international de métrologie* (VIM), JCGM 200:2012](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf/f0e1ad45-d337-bbeb-53a6-15fe649d0ff1) : vocabulaire de la mesure.

## Vidéos et liens

- [Mesures, étalonnage, incertitudes (2de)](../technologie-seconde/07-mesures-etalonnage-incertitudes.md) · [capteurs, métrologie (1re)](05-capteurs-metrologie.md)
- [Cours — GUM, propagation des incertitudes, k = 2 (recherche YouTube)](https://www.youtube.com/results?search_query=GUM+propagation+incertitudes+incertitude+%C3%A9largie+k=2+cours)
