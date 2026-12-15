---
id: Timmy-MAT-LIN-DVIT-001
titre: La dérivation : de la vitesse moyenne à la vitesse instantanée
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, dérivation, tangente, vitesse, accélération, profil de mouvement]
ordre: 4
resume: Le nombre dérivé est la pente de la tangente, limite des pentes des sécantes. Il donne la vitesse instantanée, le sens de variation et les extremums ; appliqué deux fois, il vérifie qu'un axe de machine respecte ses limites de vitesse et d'accélération.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [proportionnalité et fonctions](proportionnalite-fonctions.md), [fonctions de référence et second degré](fonctions-reference-second-degre.md), [polynômes du second degré](polynomes-second-degre.md) · **Sert à** : [suites et limites](suites-limites.md), [exponentielle et logarithme](exponentielle-logarithme.md), [intégrales](integrales.md), [dérivées et différentielles (F111)](derivees-differentielles.md), [équations différentielles](equations-differentielles.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · dérivation : taux de variation, sécante, nombre dérivé, tangente, approximation affine, fonction dérivée, dérivées des fonctions usuelles, opérations, sens de variation et extremums · la dérivée seconde est utilisée ici comme en physique ; elle est étudiée en terminale

# Ce que la notion représente

## La vitesse moyenne est la pente d'une sécante

Un chariot avance sur un rail. Sa position, en mètres, est donnée à chaque instant $t$ (en secondes) par $x(t) = 3t^2 - t$. À $t = 2$ s il est à $x(2) = 10$ m ; à $t = 3$ s, à $x(3) = 24$ m. Il a parcouru 14 m en 1 s : sa **vitesse moyenne** entre ces deux instants est de 14 m/s.

<!-- zone-niveau vitesse-moyenne-secante : 3ème → Première -->
::: niveau 3ème
La vitesse moyenne est une distance divisée par une durée :

$$v_{\text{moy}} = \frac{24 - 10}{3 - 2} = \frac{14}{1} = 14 \text{ m/s}$$

Sur le graphique de la position, on trace la droite qui passe par les points $(2 \,; 10)$ et $(3 \,; 24)$.

- **Pente.** Quand le temps avance de 1, cette droite monte de 14 : la vitesse moyenne est sa « pente », comme le coefficient $a$ d'une fonction affine $t \mapsto at + b$.
- **Sécante.** Cette droite coupe la courbe en deux points : on l'appelle une **sécante**.
:::

::: niveau Seconde
Sur la courbe de la position, la vitesse moyenne est le **coefficient directeur** de la droite qui passe par $A(2 \,; 10)$ et $B(3 \,; 24)$ :

$$m = \frac{y_B - y_A}{x_B - x_A} = \frac{24 - 10}{3 - 2} = 14$$

Cette droite, qui coupe la courbe en deux points, s'appelle une **sécante**. Son coefficient directeur dit de combien la position augmente quand le temps augmente de 1 : c'est le $a$ d'une fonction affine, vu au chapitre [proportionnalité et fonctions](proportionnalite-fonctions.md).
:::

::: niveau Première
Sur la courbe représentative de la position, ce calcul a un sens très simple : c'est le **coefficient directeur** (la **pente**) **de la droite qui joint les deux points** $(2 \,; 10)$ et $(3 \,; 24)$.

- **Sécante.** Une telle droite, qui coupe la courbe en deux points, s'appelle une **sécante**.
- **Taux de variation.** Le quotient est le **taux de variation** de $x$ entre 2 et 3.
- **Lien.** C'est le coefficient directeur $a$ d'une fonction affine, vu au chapitre [proportionnalité et fonctions](proportionnalite-fonctions.md) : « de combien monte-t-on quand on avance de 1 ».
:::

::: facile
Un chariot roule sur un rail.
En 1 seconde, il avance de 14 m.
Sa **vitesse moyenne** est donc 14 m/s.
Sur la courbe, on relie 2 points par une droite.
Cette droite s'appelle une **sécante**.
La vitesse moyenne est la **pente** de cette droite.
:::

## Raccourcir la durée : la sécante devient tangente

Mais la vitesse change sans cesse : le chariot accélère. La vitesse moyenne sur une seconde ne dit pas à quelle vitesse il roule **à l'instant** $t = 2$.

Pour s'en approcher, on raccourcit la durée de mesure : entre 2 s et 2,5 s, puis 2,1 s, puis 2,01 s. Les vitesses moyennes valent 12,5 m/s, 11,3 m/s, 11,03 m/s : elles se rapprochent de **11 m/s**.

<!-- zone-niveau tangente-nombre-derive : 3ème → Première -->
::: niveau 3ème
Sur le graphique, la droite qui relie les deux points **tourne** autour du point $(2 \,; 10)$ quand le second point s'en approche. Elle finit par « frôler » la courbe en ce point : c'est la **tangente**.

Sa pente, 11, est la vitesse du chariot **à l'instant** $t = 2$ s : 11 m/s, la **vitesse instantanée**. Au lycée, ce nombre s'appellera le **nombre dérivé** et se notera $x'(2)$.
:::

::: niveau Seconde
Sur le graphe, la sécante **pivote** autour du point $A(2 \,; 10)$ quand le second point se rapproche de $A$. Elle se rapproche d'une droite qui « frôle » la courbe en $A$ : la **tangente**. Son coefficient directeur est la **vitesse instantanée** à $t = 2$ :

$$\text{vitesses moyennes (m/s)} : \quad 12{,}5 \;\to\; 11{,}3 \;\to\; 11{,}03 \;\to\; 11$$

Ce nombre s'appelle le **nombre dérivé** de $x$ en 2, noté $x'(2) = 11$ ; on l'étudie en première.
:::

::: niveau Première
Sur le graphe, la sécante **pivote** autour du point $(2 \,; 10)$ et se rapproche d'une droite qui touche la courbe en ce seul point, en la « frôlant » : la **tangente**. La pente de la tangente est la **vitesse instantanée** à $t = 2$. On l'appelle le **nombre dérivé** de $x$ en 2, noté $x'(2)$.
:::

::: facile
Le chariot accélère.
On veut sa vitesse à 1 instant précis.
On mesure sur des durées de plus en plus courtes.
La sécante tourne et touche la courbe en 1 seul point.
Cette droite s'appelle la **tangente**.
Sa pente est le **nombre dérivé**.
:::

## La dérivée dit si la fonction monte ou descend

<!-- zone-niveau derivee-variations : 3ème → Première -->
::: niveau 3ème
En chaque point de la courbe, on peut tracer la tangente et lire sa pente. Le **signe** de cette pente dit comment évolue la fonction :

- **Pente positive.** La courbe monte : la fonction augmente.
- **Pente négative.** La courbe descend : la fonction diminue.
- **Pente nulle.** La tangente est horizontale : la courbe peut passer par un **sommet** ou un **creux**.
:::

::: niveau Seconde
En chaque point, la tangente a un coefficient directeur : on obtient une nouvelle fonction, la **fonction dérivée** $x'$, étudiée en première. Son **signe** donne le sens de variation vu en seconde :

- **Coefficient positif.** La fonction est croissante.
- **Coefficient négatif.** La fonction est décroissante.
- **Coefficient nul qui change de signe.** La fonction atteint un **maximum** ou un **minimum**.
:::

::: niveau Première
En chaque point, la tangente a une pente : on obtient ainsi une nouvelle fonction, la **fonction dérivée** $x'$. Son **signe** dit tout du sens de variation :

- **Pente positive.** La courbe monte.
- **Pente négative.** La courbe descend.
- **Pente nulle qui change de signe.** La courbe passe par un **sommet** ou un **creux**.
:::

Lire les variations sur un graphique devient un **calcul**.

```mermaid
flowchart TB
    P["Position x(t)"] --> S["Deux instants :<br/>pente de la sécante"]
    S --> M["Vitesse moyenne"]
    M --> L["Durée h → 0"]
    L --> T["Pente de la tangente :<br/>vitesse instantanée x′(t)"]
    T --> V["Signe de x′ :<br/>variations, extremums"]
```

> **À retenir** : le nombre dérivé $f'(a)$ est la **pente de la tangente** à la courbe au point d'abscisse $a$. C'est la limite des pentes des sécantes quand le second point se rapproche du premier, c'est-à-dire un **taux de variation instantané** : une vitesse si $f$ est une position.

::: facile
On calcule la pente en chaque point.
On obtient une nouvelle fonction : la **dérivée**.
Pente positive : la courbe **monte**.
Pente négative : la courbe **descend**.
Pente égale à 0 : la courbe peut avoir un sommet ou un creux.
:::

# Les formules

## Le nombre dérivé

Le taux de variation de $f$ entre $a$ et $a + h$ est la pente de la sécante :

$$\frac{f(a+h) - f(a)}{h}$$

Le nombre dérivé est sa limite quand $h$ tend vers 0 :

$$f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}$$

**Ce que cela représente.**

- **Données.** La courbe $x(t) = 3t^2 - t$ et trois sécantes issues du point $(2 \,; 10)$, pour $h = 1$, $0{,}5$ et $0{,}1$.
- **Méthode.** La pente de chaque sécante est le taux de variation. Par exemple, pour $h = 0{,}5$ :

  $$\frac{x(2{,}5) - x(2)}{0{,}5} = \frac{16{,}25 - 10}{0{,}5} = 12{,}5$$

  On calcule toutes les pentes d'un coup, en développant $3(2 + h)^2 = 12 + 12h + 3h^2$ :

  $$\frac{x(2+h) - x(2)}{h} = \frac{3(2+h)^2 - (2+h) - 10}{h} = \frac{11h + 3h^2}{h} = 11 + 3h$$

- **Résultat.** Pentes $11 + 3 \times 1 = 14$, $11 + 3 \times 0{,}5 = 12{,}5$ et $11 + 3 \times 0{,}1 = 11{,}3$ ; quand $h \to 0$, il reste $x'(2) = 11$.
- **Interprétation.** Les sécantes pivotent vers la tangente, en rouge orangé sur le dessin, de pente 11.

![La courbe x(t) = 3t² − t et trois sécantes issues du point (2 ; 10) : h = 1 (pente 14), h = 0,5 (pente 12,5), h = 0,1 (pente 11,3) ; elles pivotent vers la tangente de pente 11](img/deriv-secantes.svg)

## L'équation de la tangente

La tangente au point d'abscisse $a$ passe par $(a \,; f(a))$ et a pour pente $f'(a)$ :

$$y = f'(a)\,(x - a) + f(a)$$

Pour le chariot en $t = 2$ : $y = 11(t - 2) + 10 = 11t - 12$. Près de $t = 2$, cette droite et la courbe sont presque confondues : **la tangente est la meilleure approximation affine** de la fonction autour du point. C'est l'idée qu'on retrouvera au BUT avec les [différentielles](derivees-differentielles.md).

## Les dérivées à connaître

| Fonction $f(x)$ | Dérivée $f'(x)$ | Remarque |
|---|---|---|
| $k$ (constante) | $0$ | une droite horizontale a une pente nulle |
| $a\,x + b$ | $a$ | la pente d'une droite est la même partout |
| $x^2$ | $2x$ | |
| $x^n$ | $n\,x^{n-1}$ | on abaisse l'exposant, puis on lui retire 1 |
| $\dfrac{1}{x}$ | $-\dfrac{1}{x^2}$ | $x \neq 0$ |
| $\sqrt{x}$ | $\dfrac{1}{2\sqrt{x}}$ | $x > 0$ |

Et les règles de calcul, pour deux fonctions $u$ et $v$ et un nombre $k$ :

$$(k\,u)' = k\,u'$$

$$(u + v)' = u' + v'$$

$$(u\,v)' = u'\,v + u\,v'$$

**Ce que cela représente.**

- **Données.** Un carré de côté $x$, d'aire $x^2$, dont on allonge le côté de $h$ (dessin : $x = 4$, $h = 0{,}5$).
- **Méthode.** L'aire gagne deux bandes de $x \times h$ et un petit coin de $h \times h$ :

  $$(x + h)^2 - x^2 = 2xh + h^2$$

  On divise par $h$, non nul : le taux de variation vaut $2x + h$.
- **Résultat.** Quand $h \to 0$, il reste $(x^2)' = 2x$. Sur le dessin, les bandes valent $2 \times 4 \times 0{,}5 = 4$ et le coin $0{,}5^2 = 0{,}25$.
- **Interprétation.** Le petit coin $h^2$ devient négligeable devant les deux bandes.

![Un carré de côté x = 4 agrandi de h = 0,5 : l'aire gagne deux bandes de 4 × 0,5 = 2 chacune et un petit coin de 0,5 × 0,5 = 0,25 ; quand h tend vers 0, le coin disparaît et le gain vaut 2x × h](img/deriv-carre.svg)

## Signe de la dérivée et variations

Sur un intervalle :

$$f'(x) > 0 \;\Longrightarrow\; f \text{ croissante}$$

$$f'(x) < 0 \;\Longrightarrow\; f \text{ décroissante}$$

Si $f'$ s'annule en $c$ **en changeant de signe**, $f$ a un extremum en $c$ : un maximum si $f'$ passe de + à −, un minimum si elle passe de − à +.

## Position, vitesse, accélération

En mécanique, on dérive deux fois : la vitesse est la dérivée de la position, l'accélération la dérivée de la vitesse. La dérivée de la dérivée s'appelle la **dérivée seconde** ; elle sera étudiée en terminale (convexité), mais la physique l'utilise dès la première.

$$v(t) = x'(t)$$

$$a(t) = v'(t) = x''(t)$$

**Ce que cela représente.**

- **Données.** Les trois courbes de l'exercice 6 : position $x$, vitesse $v = x'$, accélération $a = v' = x''$.
- **Méthode.** On les lit l'une sur l'autre, à la même abscisse, avec $v = x'$ et $a = v'$.
- **Résultat.** Là où $v$ est maximale, $a = v' = 0$ et la position a sa pente la plus forte ; là où $v = 0$, la position a une tangente horizontale.
- **Interprétation.** Chaque courbe est la pente de la précédente.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $h$ | petite durée (ou petit écart) de mesure | 0,01 s entre deux lectures de règle |
| $\frac{f(a+h)-f(a)}{h}$ | pente de la sécante, taux moyen | vitesse moyenne sur un trajet |
| $f'(a)$ | pente de la tangente, taux instantané | vitesse lue par le codeur à un instant |
| $x''(t)$ | dérivée de la dérivée | accélération d'un axe, en mm/s² |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Fonction affine :<br/>une seule pente"] --> D["Dérivation :<br/>pente en chaque point"]
    S["Second degré :<br/>sommet de parabole"] --> D
    D --> I["Intégrales :<br/>l'opération inverse"]
    D --> E["Exponentielle :<br/>f′ = f"]
    D --> F["Différentielles<br/>(BUT, F111)"]
    D --> Q["Équations<br/>différentielles (BUT)"]
```

Pour une fonction affine, la pente est la même partout : c'est $a$. Pour une courbe, la pente change d'un point à l'autre ; la dérivée donne **la pente en chaque point**. Le sommet d'une parabole, qu'on trouvait au chapitre [second degré](fonctions-reference-second-degre.md) avec $-\frac{b}{2a}$, est simplement l'endroit où la dérivée s'annule.

Ensuite, les [intégrales](integrales.md) font le chemin inverse (de la vitesse à la position), l'[exponentielle](exponentielle-logarithme.md) est la fonction égale à sa propre dérivée, et au BUT les [différentielles](derivees-differentielles.md) et les [équations différentielles](equations-differentielles.md) généralisent tout cela aux fonctions de plusieurs variables et aux lois du mouvement.

# Exemple travaillé

**La vitesse d'un chariot.** La position d'un chariot est $x(t) = 3t^2 - t$, en mètres, pour $t$ en secondes. On cherche sa vitesse à l'instant $t = 2$ s.

**Étape 1, la vitesse moyenne entre 2 s et 3 s.** On calcule les deux positions, puis la pente de la sécante :

$$x(2) = 12 - 2 = 10 \qquad x(3) = 27 - 3 = 24$$

$$\frac{x(3) - x(2)}{3 - 2} = \frac{14}{1} = 14 \text{ m/s}$$

**Étape 2, raccourcir la durée.** On a vu que la pente de la sécante entre $2$ et $2 + h$ vaut $11 + 3h$. Un petit programme confirme la tendance :

```python run
def x(t):
    return 3 * t**2 - t


for h in [1, 0.5, 0.1, 0.01, 0.001]:
    slope = (x(2 + h) - x(2)) / h
    print(f"h = {h:<6} vitesse moyenne = {slope:.4f} m/s")
```

Les vitesses moyennes descendent vers 11 m/s.

**Étape 3, dériver.** Avec les règles : $(3t^2)' = 6t$ et $(t)' = 1$, donc

$$x'(t) = 6t - 1$$

**Étape 4, évaluer.** On remplace $t$ par 2 seulement maintenant :

$$x'(2) = 6 \times 2 - 1 = 11 \text{ m/s}$$

**Étape 5, l'accélération.** On dérive encore la vitesse : la **dérivée seconde** (notion de terminale, d'usage courant en physique) vaut $x''(t) = 6$ m/s². L'accélération est constante, le chariot gagne 6 m/s chaque seconde.

![1. La position x(t) = 3t² − t pour t de 0 à 3,5 avec la sécante entre t = 2 et t = 3 (pente 14) et la tangente en t = 2 (pente 11). 2. La vitesse v(t) = 6t − 1 : v(2) = 11 m/s, v(3) = 17 m/s, et la vitesse moyenne 14 m/s atteinte à t = 2,5 s](img/deriv-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** La sécante orange, de pente 14, est plus raide que la tangente violette, de pente 11 : la courbe se redresse entre 2 et 3 s.
- **Panneau 2.** La vitesse $v(t) = 6t - 1$ est une droite de pente 6, l'accélération : $v(2) = 11$ m/s, $v(3) = 17$ m/s, et $v(2{,}5) = 6 \times 2{,}5 - 1 = 14$ m/s, la vitesse moyenne.
- **Aire.** Sous la droite entre 2 et 3, l'aire du trapèze vaut $(11 + 17) / 2 \times 1 = 14$ m : la distance parcourue, idée que reprendra le chapitre [intégrales](integrales.md).
- **Interprétation.** Le chariot accélère : la vitesse moyenne est atteinte à mi-parcours du temps.

**Étape 6, interpréter.** La vitesse moyenne (14 m/s) dépasse la vitesse à 2 s (11 m/s) parce que le chariot accélère pendant la seconde de mesure. Les deux ne coïncident que pour un mouvement uniforme, dont la position est une droite.

# Pièges classiques

> **Piège classique** : confondre vitesse moyenne et vitesse instantanée. $\frac{x(b) - x(a)}{b - a}$ est une moyenne sur $[a \,; b]$ ; la vitesse à l'instant $t$ exige la dérivée $x'(t)$. Ici, 14 m/s de moyenne contre 11 m/s à $t = 2$.

> **Piège n°2** : remplacer avant de dériver. $x(2) = 10$ est un nombre, et la dérivée d'un nombre est 0. On calcule d'abord la **fonction** $x'(t) = 6t - 1$, puis on remplace $t$ par 2.

> **Piège n°3** : mal dériver $k\,x^n$. $(3t^2)' = 6t$, pas $3t$ ni $6t^2$ : on multiplie par l'exposant, puis on retire 1 à l'exposant. Et $(u\,v)' \neq u'\,v'$ : pour $t \times t$, on trouverait 1 au lieu de $2t$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dérivées de base et sommet

**Difficulté : 1/5**

1. Dériver $f(x) = 5x^3$, $g(t) = 4t - 7t^2$ et $h(x) = 3 - \dfrac{x^4}{2}$.
2. Pour quelle valeur de $t$ la fonction $g$ est-elle maximale ? Quel est ce maximum ?

**Solution**

1. **Abaisser l'exposant, retirer 1.**

   $$f'(x) = 5 \times 3x^2 = 15x^2$$

   $$g'(t) = 4 - 14t$$

   $$h'(x) = -\frac{4x^3}{2} = -2x^3$$

2. **Chercher où la dérivée s'annule.**

   $$4 - 14t = 0$$

   $$t = \frac{4}{14} = \frac{2}{7} \approx 0{,}286$$

   Avant, $g'(t) > 0$ ($g$ monte) ; après, $g'(t) < 0$ ($g$ descend) : c'est un **maximum**.

   $$g\!\left(\frac{2}{7}\right) = \frac{8}{7} - \frac{4}{7} = \frac{4}{7} \approx 0{,}571$$

::: demonstration

**Données.** $f(x) = 5x^3$, $g(t) = 4t - 7t^2$, $h(x) = 3 - \dfrac{x^4}{2}$.

**On cherche.** Les fonctions dérivées, puis le maximum de $g$.

**Raisonnement.** Démonstration directe : les règles de dérivation, puis le signe de $g'$ donne les variations et le maximum.

**Étape 1.** Par $(x^n)' = n\,x^{n-1}$, $(k\,u)' = k\,u'$ et $(u + v)' = u' + v'$ :

$$f'(x) = 5 \times 3x^2 = 15x^2 \qquad g'(t) = 4 - 7 \times 2t = 4 - 14t \qquad h'(x) = 0 - \frac{4x^3}{2} = -2x^3$$

**Étape 2.** $g'(t) = 4 - 14t$ est une fonction affine de coefficient directeur $-14 < 0$ qui s'annule pour

$$t = \frac{4}{14} = \frac{2}{7}$$

donc $g'(t) > 0$ si $t < \dfrac{2}{7}$ et $g'(t) < 0$ si $t > \dfrac{2}{7}$.

**Étape 3.** $g$ est croissante puis décroissante : elle admet un maximum en $\dfrac{2}{7}$, égal à

$$g\left(\frac{2}{7}\right) = \frac{8}{7} - 7 \times \frac{4}{49} = \frac{8}{7} - \frac{4}{7} = \frac{4}{7}$$

**Conclusion.** $f'(x) = 15x^2$, $g'(t) = 4 - 14t$, $h'(x) = -2x^3$ ; $g$ atteint son maximum $\frac{4}{7}$, environ 0,571, pour $t = \frac{2}{7}$, environ 0,286.

:::

```python run
from fractions import Fraction


def f(x):
    return 5 * x**3


def g(t):
    return 4 * t - 7 * t**2


def h(x):
    return 3 - x**4 / 2


STEP = 1e-6   # pas du taux de variation
POINT = 1.5

t_max = Fraction(4, 14)
g_max = g(t_max)
print(f"t = {t_max} ≈ {float(t_max):.3f}")
print(f"g(t) = {g_max} ≈ {float(g_max):.3f}")
checks = [("f", f, 15 * POINT**2), ("h", h, -2 * POINT**3)]
for name, function, formula in checks:
    rate = (function(POINT + STEP) - function(POINT)) / STEP
    print(f"{name}'(1,5) : taux de variation {rate:.3f}, formule {formula}")
```

![1. La parabole g(t) = 4t − 7t² avec son sommet (2/7 ; 4/7) ≈ (0,286 ; 0,571) et sa tangente horizontale. 2. La droite g′(t) = 4 − 14t, positive avant 0,286, nulle en 0,286, négative après](img/deriv-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** La parabole $g$ monte jusqu'au sommet, où la tangente est horizontale, puis redescend.
- **Panneau 2.** La dérivée $g'(t) = 4 - 14t$ coupe l'axe sous le sommet : $4 - 14t = 0$ pour $t = 2/7 \approx 0{,}286$.
- **Signe.** $g' > 0$ : $g$ monte ; $g' < 0$ : $g$ descend.
- **Interprétation.** On retrouve l'abscisse du sommet $-b/(2a) = -4/(2 \times (-7)) = 2/7$ du chapitre [second degré](fonctions-reference-second-degre.md).

## Exercice 2 — Tangente et variations

**Difficulté : 2/5**

Pour $f(x) = x^2 - 4x + 3$ :

1. Calculer $f'(x)$ et l'équation de la tangente au point d'abscisse 1.
2. Étudier le signe de $f'$ et en déduire les variations de $f$.

**Solution**

1. **Dériver, puis appliquer la formule de la tangente.**

   $$f'(x) = 2x - 4$$

   $f(1) = 1 - 4 + 3 = 0$ et $f'(1) = -2$, donc

   $$y = -2(x - 1) + 0 = -2x + 2$$

2. **Signe de la dérivée.** $2x - 4 > 0 \iff x > 2$. Donc $f$ est décroissante sur $]-\infty \,; 2]$ et croissante sur $[2 \,; +\infty[$. Son minimum vaut

   $$f(2) = 4 - 8 + 3 = -1$$

| $x$ | $-\infty$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|
| signe de $f'(x)$ | | − | 0 | + | |
| variations de $f$ | | ↘ | $-1$ | ↗ | |

::: demonstration

**Données.** $f(x) = x^2 - 4x + 3$ sur $\mathbb{R}$.

**On cherche.** $f'(x)$, la tangente au point d'abscisse 1, les variations de $f$.

**Raisonnement.** Démonstration directe : la dérivée donne la pente de la tangente, puis son signe donne les variations.

**Étape 1.** Par les dérivées usuelles, $f'(x) = 2x - 4$.

**Étape 2.** $f(1) = 1 - 4 + 3 = 0$ et $f'(1) = 2 - 4 = -2$. La tangente a pour équation $y = f'(1)(x - 1) + f(1)$, soit :

$$y = -2(x - 1) = -2x + 2$$

**Étape 3.** $f'(x) = 2x - 4 < 0$ pour $x < 2$ et $f'(x) > 0$ pour $x > 2$ : $f$ est décroissante sur $]-\infty \,; 2]$ et croissante sur $[2 \,; +\infty[$.

**Étape 4.** La dérivée s'annule en 2 en passant de − à + : $f$ admet un minimum en 2, égal à $f(2) = 4 - 8 + 3 = -1$.

**Conclusion.** $f'(x) = 2x - 4$ ; la tangente au point d'abscisse 1 est $y = -2x + 2$ ; $f$ décroît jusqu'à son minimum $-1$ atteint en 2, puis croît.

:::

```python run
def f(x):
    return x**2 - 4 * x + 3


STEP = 1e-6   # pas du taux de variation
POINT = 1     # abscisse du point de tangence


def derivative(x):
    """Taux de variation de f entre x et x + STEP, arrondi à l'entier."""
    return round((f(x + STEP) - f(x)) / STEP)


def affine(a, b):
    """Écrit ax + b avec le bon signe : « -2x + 2 »."""
    sign = "+" if b >= 0 else "-"
    return f"{a}x {sign} {abs(b)}"


constant = derivative(0)
coefficient = derivative(1) - derivative(0)
print(f"f'(x) = {affine(coefficient, constant)}")
slope = derivative(POINT)
intercept = f(POINT) - slope * POINT
print(f"tangente en {POINT} : y = {affine(slope, intercept)}")
grid = [k / 100 for k in range(-200, 601)]
x_min = min(grid, key=f)
print(f"minimum sur la grille : f({x_min:g}) = {f(x_min):g}")
```

![1. La parabole f(x) = x² − 4x + 3, la tangente y = −2x + 2 au point (1 ; 0) et le minimum (2 ; −1). 2. La droite f′(x) = 2x − 4, négative avant 2, positive après, qui vaut −2 en x = 1](img/deriv-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** La tangente en $(1 \,; 0)$, $y = -2x + 2$, descend de 2 quand on avance de 1 ; au minimum $(2 \,; -1)$, la tangente est horizontale.
- **Panneau 2.** La valeur $f'(1) = 2 \times 1 - 4 = -2$ se lit sur la droite dérivée : c'est la pente de la tangente du panneau 1.
- **Interprétation.** $f'$ passe de négative à positive en $x = 2$ : c'est le creux de la parabole.

## Exercice 3 — Sensibilité de la vitesse de broche au diamètre

**Difficulté : 3/5**

La vitesse de rotation d'une broche vaut $N(D) = \dfrac{30\,000}{D}$ (en tr/min, $D$ diamètre de l'outil en mm).

1. Pour $h \neq 0$, montrer que le taux de variation de $N$ entre 50 et $50 + h$ vaut $-\dfrac{600}{50 + h}$.
2. En déduire le nombre dérivé $N'(50)$. Que signifie-t-il pour l'atelier ?
3. Écrire l'équation de la tangente en 50 et s'en servir pour estimer $N(51)$ et $N(48)$. Comparer aux valeurs exactes.

**Solution**

1. **Taux de variation.** On réduit au même dénominateur :

   $$\frac{N(50 + h) - N(50)}{h} = \frac{1}{h}\left(\frac{30\,000}{50 + h} - 600\right) = \frac{30\,000 - 600(50 + h)}{h\,(50 + h)} = \frac{-600\,h}{h\,(50 + h)} = -\frac{600}{50 + h}$$

2. **Limite.** Quand $h$ tend vers 0, $50 + h$ tend vers 50 :

   $$N'(50) = -\frac{600}{50} = -12$$

   Autour d'un outil de 50 mm, chaque millimètre de diamètre en plus fait perdre environ **12 tr/min**.

3. **Tangente.** $y = N'(50)(D - 50) + N(50) = -12(D - 50) + 600$.

   - Pour $D = 51$ : $y = 588$, et la valeur exacte est $N(51) \approx 588{,}2$ tr/min.
   - Pour $D = 48$ : $y = 624$, et la valeur exacte est $N(48) = 625$ tr/min.

   L'approximation affine est excellente à 1 ou 2 mm du point.

::: demonstration

**Données.** $N(D) = \dfrac{30\,000}{D}$ pour $D > 0$.

**On cherche.** Le taux de variation entre 50 et $50 + h$, le nombre dérivé en 50, la tangente et deux estimations.

**Raisonnement.** Démonstration directe : on calcule le taux de variation, puis sa limite quand $h$ tend vers 0, qui est le nombre dérivé par définition.

**Étape 1.** $N(50) = 600$. Pour $h \neq 0$ et $50 + h > 0$ :

$$N(50 + h) - N(50) = \frac{30\,000 - 600\,(50 + h)}{50 + h} = \frac{-600\,h}{50 + h}$$

**Étape 2.** On divise par $h \neq 0$ :

$$\frac{N(50 + h) - N(50)}{h} = -\frac{600}{50 + h}$$

**Étape 3.** Quand $h$ tend vers 0, ce quotient tend vers

$$-\frac{600}{50} = -12$$

donc $N$ est dérivable en 50 et $N'(50) = -12$.

**Étape 4.** La tangente en 50 a pour équation $y = N'(50)(D - 50) + N(50)$, soit $y = -12(D - 50) + 600$. Elle donne 588 pour $D = 51$ et 624 pour $D = 48$.

**Conclusion.** Le taux de variation vaut $-\dfrac{600}{50 + h}$, $N'(50) = -12$ tr/min par mm, et la tangente $y = -12(D - 50) + 600$ estime $N(51) \approx 588$ et $N(48) \approx 624$, pour des valeurs exactes de 588,2 et 625.

:::

```python run
def vitesse(d):
    return 30_000 / d


for h in (1, 0.1, 0.01, 0.001):
    taux = (vitesse(50 + h) - vitesse(50)) / h
    print(f"h = {h} : taux de variation {taux:.4f}")
for d in (51, 48):
    print(f"D = {d} : tangente {-12 * (d - 50) + 600}, valeur exacte {vitesse(d):.1f}")
```

![La courbe N(D) = 30 000 / D pour D de 30 à 70 mm et sa tangente en (50 ; 600), de pente −12 ; le point (48 ; 625) de la courbe est presque sur la tangente](img/deriv-broche.svg)

**Sur le graphe.**

- **Courbe bleue.** La vitesse de rotation baisse quand le diamètre augmente.
- **Tangente orange.** Elle touche la courbe en (50 ; 600) avec une pente de $-12$ : c'est $N'(50)$.
- **Point vert.** $N(48) = 625$ est presque sur la tangente, qui donne 624.
- **Interprétation.** Loin du point, la tangente s'écarte de la courbe : l'approximation affine ne vaut que près de $D = 50$.

## Exercice 4 — La puissance maximale d'un générateur

**Difficulté : 3/5**

Un générateur de chantier fournit une tension $U(I) = 12 - 0{,}5\,I$ (en V) quand il débite un courant $I$ (en A), pour $0 \le I \le 24$. La puissance fournie est $P(I) = U(I) \times I$.

1. Calculer $P'(I)$ avec la formule de dérivation d'un produit.
2. Étudier les variations de $P$ sur $[0 \,; 24]$.
3. Quelle puissance maximale le générateur peut-il fournir ? Sous quelle tension ?

**Solution**

1. **Dérivée d'un produit.** Avec $u(I) = 12 - 0{,}5\,I$ et $v(I) = I$, on a $u' = -0{,}5$ et $v' = 1$ :

   $$P'(I) = u'\,v + u\,v' = -0{,}5\,I + 12 - 0{,}5\,I = 12 - I$$

2. **Signe de la dérivée.** $12 - I > 0$ pour $I < 12$ et $12 - I < 0$ pour $I > 12$ : $P$ est croissante sur $[0 \,; 12]$ et décroissante sur $[12 \,; 24]$.

3. **Maximum.** Il est atteint en $I = 12$ A :

   $$U(12) = 12 - 6 = 6 \text{ V} \qquad P(12) = 6 \times 12 = 72 \text{ W}$$

   Le générateur donne au plus **72 W**, sous 6 V : la moitié de sa tension à vide.

::: demonstration

**Données.** $U(I) = 12 - 0{,}5\,I$ et $P(I) = U(I) \times I$ pour $0 \le I \le 24$.

**On cherche.** $P'(I)$, les variations de $P$ et son maximum.

**Raisonnement.** Démonstration directe : la dérivée d'un produit donne $P'$ ; son signe donne les variations et le maximum.

**Étape 1.** $P = u\,v$ avec $u(I) = 12 - 0{,}5\,I$ et $v(I) = I$, dérivables sur $[0 \,; 24]$. D'après la formule $(u\,v)' = u'\,v + u\,v'$ :

$$P'(I) = -0{,}5 \times I + (12 - 0{,}5\,I) \times 1 = 12 - I$$

**Étape 2.** $P'(I) > 0$ sur $[0 \,; 12[$, $P'(12) = 0$ et $P'(I) < 0$ sur $]12 \,; 24]$ : $P$ est croissante puis décroissante.

**Étape 3.** La dérivée s'annule en 12 en changeant de signe, du positif au négatif : $P$ admet un maximum en 12, qui vaut $P(12) = (12 - 6) \times 12 = 72$.

**Conclusion.** $P'(I) = 12 - I$ ; $P$ croît sur $[0 \,; 12]$ et décroît sur $[12 \,; 24]$ ; la puissance maximale est 72 W, pour 12 A sous 6 V.

:::

```python run
def puissance(i):
    return (12 - 0.5 * i) * i


courants = [k / 10 for k in range(0, 241)]
meilleur = max(courants, key=puissance)
print(f"maximum : P({meilleur:.1f}) = {puissance(meilleur):.1f} W, sous {12 - 0.5 * meilleur:.1f} V")
print(f"dérivée approchée en 12 : {(puissance(12.001) - puissance(11.999)) / 0.002:.3f}")
```

![La parabole P(I) = 12 I − 0,5 I² pour I de 0 à 24 A, de sommet (12 ; 72) où la tangente est horizontale](img/deriv-generateur.svg)

**Sur le graphe.**

- **Courbe.** Une parabole tournée vers le bas : la puissance est nulle à vide ($I = 0$) et en court-circuit ($I = 24$ A).
- **Sommet.** (12 ; 72) : la puissance maximale.
- **Tangente orange.** Elle est horizontale au sommet : $P'(12) = 0$.
- **Interprétation.** Avant 12 A, la dérivée est positive et la courbe monte ; après, elle est négative et la courbe descend.

## Exercice 5 — Le bénéfice d'un atelier de découpe

**Difficulté : 4/5**

Un atelier découpe $q$ centaines de pièces par mois, avec $0 \le q \le 15$. Son bénéfice, en centaines d'euros, est

$$B(q) = -q^3 + 12\,q^2 + 60\,q - 200$$

1. Calculer $B'(q)$ et vérifier que $B'(q) = -3(q - 10)(q + 2)$.
2. Dresser le tableau de variations de $B$ sur $[0 \,; 15]$.
3. Combien de pièces faut-il produire pour un bénéfice maximal ? Quel est ce bénéfice ?

**Solution**

1. **Dériver.**

   $$B'(q) = -3\,q^2 + 24\,q + 60$$

   On développe la forme proposée : $-3(q - 10)(q + 2) = -3(q^2 - 8q - 20) = -3q^2 + 24q + 60$ ✓.

2. **Signe de $B'$.** Sur $[0 \,; 15]$, $q + 2 > 0$, donc $B'(q)$ a le signe de $-3(q - 10)$ : positif pour $q < 10$, négatif pour $q > 10$. $B$ croît sur $[0 \,; 10]$ et décroît sur $[10 \,; 15]$, avec

   $$B(0) = -200 \qquad B(10) = -1\,000 + 1\,200 + 600 - 200 = 600 \qquad B(15) = 25$$

3. **Maximum.** Il faut produire **1 000 pièces** par mois ($q = 10$), pour un bénéfice de 600 centaines d'euros, soit **60 000 €**.

::: demonstration

**Données.** $B(q) = -q^3 + 12\,q^2 + 60\,q - 200$ pour $0 \le q \le 15$.

**On cherche.** $B'(q)$, les variations de $B$ et son maximum.

**Raisonnement.** Démonstration directe : on dérive, on factorise la dérivée, on étudie son signe, puis on lit le maximum.

**Étape 1.** Par les formules des puissances et la somme, $B'(q) = -3\,q^2 + 24\,q + 60$.

**Étape 2.** En développant, $-3(q - 10)(q + 2) = -3q^2 + 24q + 60 = B'(q)$.

**Étape 3.** Pour $0 \le q \le 15$, $q + 2 > 0$. Donc $B'(q) > 0$ si $q < 10$, $B'(10) = 0$, et $B'(q) < 0$ si $q > 10$.

**Étape 4.** $B$ est croissante sur $[0 \,; 10]$ et décroissante sur $[10 \,; 15]$ : son maximum est $B(10) = 600$.

**Conclusion.** $B'(q) = -3(q - 10)(q + 2)$ ; $B$ croît jusqu'à $q = 10$ puis décroît ; le bénéfice maximal est de 600 centaines d'euros, soit 60 000 €, pour 1 000 pièces par mois.

:::

```python run
def benefice(q):
    return -q ** 3 + 12 * q ** 2 + 60 * q - 200


quantites = [k / 100 for k in range(0, 1501)]
meilleure = max(quantites, key=benefice)
print(f"maximum en q = {meilleure:.2f} : B = {benefice(meilleure):.0f} centaines d'euros")
print(f"B(0) = {benefice(0)}, B(15) = {benefice(15)}")
```

![La courbe B(q) = −q³ + 12 q² + 60 q − 200 pour q de 0 à 15 : départ (0 ; −200), maximum (10 ; 600), arrivée (15 ; 25)](img/deriv-benefice.svg)

**Sur le graphe.**

- **Départ.** $B(0) = -200$ : sans production, l'atelier paie ses frais fixes.
- **Montée.** De 0 à 10 centaines de pièces, la dérivée est positive : le bénéfice augmente.
- **Sommet.** (10 ; 600) : la tangente y est horizontale, $B'(10) = 0$.
- **Interprétation.** Au-delà de 1 000 pièces, produire plus coûte plus que cela ne rapporte : la courbe redescend.

## Exercice 6 — Profil de mouvement d'un axe

**Difficulté : 4/5**

**Énoncé.** L'axe X d'une machine de transfert doit déplacer une pièce de 100 mm en $T = 2$ s, en partant et en arrivant à l'arrêt. Le programme suit la loi de position (mm, s) :

$$x(t) = 75\,t^2 - 25\,t^3 \qquad t \in [0 \,; 2]$$

Le constructeur limite la vitesse de l'axe à 5 m/min et son accélération à 0,2 m/s².

![Axe X d'une machine de transfert : un chariot porte-pièce sur un rail, entraîné par un moteur et une vis à billes, déplacé de 0 à 100 mm ; plaque du moteur : vitesse maxi 5 m/min, accélération maxi 0,2 m/s²](img/deriv-axe.svg)

1. Vérifier que l'axe arrive bien à 100 mm, et calculer la vitesse $v(t)$ et l'accélération $a(t)$.
2. Vérifier que l'axe part et arrive à vitesse nulle.
3. Calculer la vitesse maximale et l'accélération maximale. Le profil respecte-t-il les limites ?
4. Le méthodiste veut gagner du temps. Pour une durée $T$ quelconque, la même forme de profil donne une vitesse maximale de $\frac{150}{T}$ mm/s et une accélération maximale de $\frac{600}{T^2}$ mm/s². Peut-on passer à $T = 1{,}5$ s ? Quelle est la durée la plus courte possible ?

**Solution**

1. **Position finale, puis dériver deux fois.**

   $$x(2) = 75 \times 4 - 25 \times 8 = 300 - 200 = 100 \text{ mm}$$

   $$v(t) = x'(t) = 150\,t - 75\,t^2$$

   $$a(t) = v'(t) = 150 - 150\,t$$

2. **Vitesses aux extrémités.**

   $$v(0) = 0 \qquad v(2) = 300 - 300 = 0$$

   L'axe démarre et s'arrête sans à-coup de vitesse.

3. **Vitesse maximale : là où sa dérivée, l'accélération, s'annule.** $a(t) = 0$ pour $t = 1$ s, et $a$ passe de + à − : c'est un maximum.

   $$v(1) = 150 - 75 = 75 \text{ mm/s}$$

   On convertit la limite : 5 m/min = 5000 mm en 60 s.

   $$\frac{5000}{60} \approx 83{,}3 \text{ mm/s}$$

   **Accélération maximale.** $a(t)$ est une droite décroissante : sa plus grande valeur absolue est aux bouts, $a(0) = 150$ mm/s² et $a(2) = -150$ mm/s² (freinage). La limite vaut 0,2 m/s² = 200 mm/s².

   75 ≤ 83,3 mm/s et 150 ≤ 200 mm/s² : **le profil est conforme**.

4. **Pour $T = 1{,}5$ s.**

   $$v_{\max} = \frac{150}{1{,}5} = 100 \text{ mm/s} > 83{,}3$$

   La vitesse dépasse la limite : **refusé** (l'accélération aussi : $\frac{600}{1{,}5^2} \approx 266{,}7 > 200$ mm/s²). **Durée la plus courte** : il faut les deux conditions.

   $$\frac{150}{T} \le \frac{250}{3} \;\Longrightarrow\; T \ge \frac{3 \times 150}{250} = 1{,}8 \text{ s}$$

   $$\frac{600}{T^2} \le 200 \;\Longrightarrow\; T \ge \sqrt{3} \approx 1{,}73 \text{ s}$$

   La plus exigeante est la vitesse : $T_{\min} = 1{,}8$ s. À cette durée, $v_{\max} = 83{,}3$ mm/s (pile la limite) et

   $$a_{\max} = \frac{600}{3{,}24} \approx 185\text{ mm/s²}$$

```python run
SPEED_LIMIT = 5000 / 60      # mm/s (5 m/min)
ACCELERATION_LIMIT = 200     # mm/s² (0,2 m/s²)
TOLERANCE = 1e-9             # 150 / 1,8 = 5000 / 60 aux arrondis près

for duration in [2, 1.8, 1.5]:
    max_speed = 150 / duration              # mm/s, atteinte à t = T/2
    max_acceleration = 600 / duration**2    # mm/s², aux extrémités
    compliant = (max_speed <= SPEED_LIMIT + TOLERANCE
                 and max_acceleration <= ACCELERATION_LIMIT)
    verdict = "conforme" if compliant else "refusé"
    print(f"T = {duration} s : vmax = {max_speed:.1f} mm/s, "
          f"amax = {max_acceleration:.1f} mm/s² -> {verdict}")
```

::: demonstration

**Données.** $x(t) = 75t^2 - 25t^3$ (mm, s) pour $t \in [0 \,; 2]$ ; limites 5 m/min et 0,2 m/s².

**On cherche.** $v$, $a$, les vitesses aux bornes, les maximums et la durée $T$ la plus courte.

**Raisonnement.** Démonstration directe : on dérive deux fois, on étudie les maximums, puis on résout les deux inéquations en $T$.

**Étape 1.** $x(2) = 300 - 200 = 100$. En dérivant deux fois :

$$v(t) = 150t - 75t^2 \qquad a(t) = 150 - 150t$$

**Étape 2.** $v(0) = 0$ et $v(2) = 300 - 300 = 0$.

**Étape 3.** $v'(t) = a(t)$ est positive sur $[0 \,; 1[$, nulle en 1, négative sur $]1 \,; 2]$ : $v$ est maximale en 1, $v(1) = 75$ mm/s. La fonction affine $a$ est décroissante, donc $|a(t)| \le \max(|a(0)|, |a(2)|) = 150$ mm/s².

**Étape 4.** La limite d'accélération vaut 200 mm/s² et celle de vitesse :

$$\frac{5000}{60} = \frac{250}{3} \approx 83{,}3 \text{ mm/s}$$

Pour une durée $T$, le même profil s'écrit $x(t) = 100\left[3\left(\frac{t}{T}\right)^2 - 2\left(\frac{t}{T}\right)^3\right]$ ; pour $T = 2$, on retrouve $75t^2 - 25t^3$. En dérivant comme aux étapes 1 et 3 :

$$v(t) = \frac{600\,t}{T^2} - \frac{600\,t^2}{T^3} \qquad a(t) = \frac{600}{T^2} - \frac{1200\,t}{T^3}$$

$a$ est affine décroissante et s'annule en $t = \frac{T}{2}$ : $v$ est maximale au milieu, $v\left(\frac{T}{2}\right) = \frac{300}{T} - \frac{150}{T}$, et $|a|$ est maximale aux extrémités, $a(0) = \frac{600}{T^2}$ et $a(T) = -\frac{600}{T^2}$ :

$$v_{\max} = \frac{150}{T} \qquad a_{\max} = \frac{600}{T^2}$$

Pour $T = 2$, on retrouve 75 mm/s et 150 mm/s². Condition sur la vitesse :

$$\frac{150}{T} \le \frac{250}{3}$$

On multiplie les deux membres par $\frac{3T}{250}$, qui est positif : le sens de l'inégalité ne change pas.

$$T \ge \frac{3 \times 150}{250} = 1{,}8$$

Condition sur l'accélération :

$$\frac{600}{T^2} \le 200$$

On multiplie les deux membres par $\frac{T^2}{200}$, positif :

$$T^2 \ge \frac{600}{200} = 3$$

$T$ est positif, on prend la racine carrée, fonction croissante :

$$T \ge \sqrt{3} \approx 1{,}73$$

Comme $\sqrt{3} \approx 1{,}73 < 1{,}8$, la condition sur la vitesse est la plus forte.

**Conclusion.** Le profil de 2 s est conforme (75 mm/s et 150 mm/s²) ; $T = 1{,}5$ s est refusé (100 mm/s) ; la durée la plus courte est $T = 1{,}8$ s.

:::

```python run
import math


def position(t):
    return 75 * t**2 - 25 * t**3


def speed(t):
    return 150 * t - 75 * t**2


def acceleration(t):
    return 150 - 150 * t


DURATION = 2                 # s
SPEED_LIMIT = 5000 / 60      # mm/s (5 m/min)
ACCELERATION_LIMIT = 200     # mm/s² (0,2 m/s²)

times = [k / 1000 for k in range(DURATION * 1000 + 1)]   # pas de 1 ms
print(f"x(2) = {position(DURATION)} mm")
print(f"v(0) = {speed(0)}, v(2) = {speed(DURATION)}")
max_speed = max(speed(t) for t in times)
max_acceleration = max(abs(acceleration(t)) for t in times)
print(f"vmax = {max_speed} mm/s, |a|max = {max_acceleration} mm/s²")
t_min_speed = 150 / SPEED_LIMIT
t_min_acceleration = math.sqrt(600 / ACCELERATION_LIMIT)
print(f"Tmin vitesse = {t_min_speed:.3g} s")
print(f"Tmin accélération = {t_min_acceleration:.3f} s")
```

![Trois graphes pour T = 2 s (trait plein) et T = 1,8 s (pointillés) : 1. la position monte de 0 à 100 mm ; 2. la vitesse, maximale à 75 mm/s (T = 2) et 83,3 mm/s (T = 1,8), sous la limite de 83,3 mm/s ; 3. l'accélération, droite de 150 à −150 mm/s² (T = 2) et de 185 à −185 (T = 1,8), entre les limites ±200](img/deriv-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** La position démarre à plat, monte le plus vite au milieu et finit à plat : $v(0) = v(T) = 0$, les vitesses nulles de la question 2.
- **Panneau 2.** La vitesse est une parabole de sommet $150/T$ : 75 mm/s pour $T = 2$ s, $150/1{,}8 \approx 83{,}3$ mm/s pour $T = 1{,}8$ s, exactement la limite.
- **Panneau 3.** L'accélération est une droite qui s'annule au milieu : $\pm 150$ mm/s² pour $T = 2$ s, $\pm 600/1{,}8^2 \approx \pm 185$ mm/s² pour $T = 1{,}8$ s.
- **Interprétation.** L'accélération reste entre les limites ±200 mm/s² dans les deux cas : c'est la vitesse qui fixe $T = 1{,}8$ s.

**Décision : on programme $T = 1{,}8$ s, soit 10 % de temps gagné sur chaque transfert ; descendre plus bas ferait dépasser la vitesse maximale de l'axe.**

## Exercice 7 — La boîte en tôle de plus grand volume (exercice pivot : conception d'un bac)

**Difficulté : 5/5**

Pour ranger la visserie, l'atelier plie des bacs ouverts dans des carrés de tôle de 30 cm de côté. On découpe un carré de côté $x$ cm dans chaque coin, puis on relève les quatre rabats.

![1. Le patron : une tôle carrée de 30 cm de côté, un carré de côté x découpé dans chaque coin, rabats repliés selon les pointillés autour d'un fond de côté 30 − 2x. 2. La boîte ouverte obtenue : fond carré de côté 30 − 2x, hauteur x](img/deriv-boite.svg)

1. Montrer que le volume du bac est $V(x) = x(30 - 2x)^2 = 4x^3 - 120x^2 + 900x$ (en cm³). Pour quelles valeurs de $x$ le bac existe-t-il ?
2. Calculer $V'(x)$ et étudier son signe.
3. Quelle découpe donne le bac le plus grand ? Quel est son volume ?
4. Le dessinateur propose $x = 4$ cm, puis $x = 6$ cm. Combien de volume perd-on ?

**Rappel.** Un polynôme du second degré $ax^2 + bx + c$ de discriminant $\Delta > 0$ et de racines $x_1 < x_2$ est du signe de $a$ à l'extérieur des racines, et du signe opposé entre elles (voir le cours [Polynômes du second degré](polynomes-second-degre.md)).

**Solution**

1. **Volume.** Le fond est un carré de côté $30 - 2x$ et la hauteur vaut $x$ :

   $$V(x) = x(30 - 2x)^2 = x(900 - 120x + 4x^2) = 4x^3 - 120x^2 + 900x$$

   Il faut $x > 0$ et $30 - 2x > 0$ : le bac existe pour $0 < x < 15$.

2. **Dérivée.**

   $$V'(x) = 12x^2 - 240x + 900 = 12(x^2 - 20x + 75)$$

   Pour $x^2 - 20x + 75$ :

   $$\Delta = 400 - 300 = 100 \qquad x_1 = \frac{20 - 10}{2} = 5 \qquad x_2 = \frac{20 + 10}{2} = 15$$

   $a = 1 > 0$ : le trinôme est positif à l'extérieur des racines. Sur $]0 \,; 15[$, $V'(x) > 0$ pour $x < 5$ et $V'(x) < 0$ pour $5 < x < 15$.

3. **Maximum.** $V$ croît puis décroît, avec un maximum en $x = 5$ :

   $$V(5) = 5 \times 20^2 = 2\,000 \text{ cm}^3$$

   On découpe des carrés de **5 cm** : le bac mesure 20 cm sur 20 cm sur 5 cm et contient **2 litres**.

4. **Écart.** $V(4) = 4 \times 22^2 = 1\,936$ cm³ et $V(6) = 6 \times 18^2 = 1\,944$ cm³ : on ne perd que 64 et 56 cm³, environ 3 %. Le sommet est plat, la cote de découpe tolère un écart d'un centimètre.

::: demonstration

**Données.** Tôle carrée de 30 cm ; carrés de côté $x$ découpés aux coins ; bac ouvert de fond $(30 - 2x)^2$ et de hauteur $x$.

**On cherche.** $V(x)$ et son domaine, le signe de $V'(x)$, le maximum de $V$, puis $V(4)$ et $V(6)$.

**Raisonnement.** Démonstration directe : on dérive le volume, on étudie le signe de la dérivée grâce au signe d'un trinôme du second degré, puis on lit le maximum.

**Étape 1.** Le volume d'un pavé est l'aire du fond fois la hauteur :

$$V(x) = (30 - 2x)^2 \times x = 4x^3 - 120x^2 + 900x$$

avec $x > 0$ et $30 - 2x > 0$, soit $0 < x < 15$.

**Étape 2.** On dérive terme à terme :

$$V'(x) = 12x^2 - 240x + 900 = 12(x^2 - 20x + 75)$$

**Étape 3.** Le trinôme $x^2 - 20x + 75$ a pour discriminant $\Delta = 100 > 0$ et pour racines 5 et 15. Son coefficient $a = 1$ est positif : il est négatif entre 5 et 15, positif en dehors. Donc $V'(x) > 0$ sur $]0 \,; 5[$ et $V'(x) < 0$ sur $]5 \,; 15[$.

**Étape 4.** $V'$ s'annule en 5 en passant du positif au négatif : $V$ admet un maximum en 5, égal à $V(5) = 5 \times 20^2 = 2\,000$.

**Étape 5.** $V(4) = 4 \times 22^2 = 1\,936$ et $V(6) = 6 \times 18^2 = 1\,944$.

**Conclusion.** $V(x) = 4x^3 - 120x^2 + 900x$ pour $0 < x < 15$ ; $V$ croît sur $]0 \,; 5]$ et décroît sur $[5 \,; 15[$ ; le bac le plus grand s'obtient avec des carrés de 5 cm et contient 2 000 cm³ ; à 4 cm ou 6 cm, il contient encore 1 936 ou 1 944 cm³.

:::

```python run
def volume(x):
    return x * (30 - 2 * x) ** 2


cotes = [k / 100 for k in range(1, 1500)]
meilleure = max(cotes, key=volume)
print(f"découpe optimale : x = {meilleure:.2f} cm, volume {volume(meilleure):.0f} cm³")
for x in (4, 6):
    print(f"x = {x} cm : {volume(x):.0f} cm³, perte {volume(5) - volume(x):.0f} cm³")
```

![La courbe V(x) = x (30 − 2x)² pour x de 0 à 15 cm, de maximum (5 ; 2 000), avec les points (4 ; 1 936) et (6 ; 1 944) presque à la même hauteur](img/deriv-boite-graphe.svg)

**Sur le graphe.**

- **Courbe.** Le volume est nul pour $x = 0$ (pas de rabats) et pour $x = 15$ (plus de fond).
- **Sommet.** (5 ; 2 000) : le bac de 2 litres, là où la tangente est horizontale.
- **Points verts.** $V(4) = 1\,936$ et $V(6) = 1\,944$ sont presque à la hauteur du sommet.
- **Interprétation.** La courbe est plate près de son sommet : une petite erreur de découpe coûte peu de volume.

**Optimiser une pièce, c'est dériver une fonction et étudier le signe de sa dérivée, souvent un trinôme du second degré.**

# Ce qu'il faut retenir

- Le nombre dérivé est la pente de la tangente, limite des pentes des sécantes :
  - $\boldsymbol{f'(a) = \lim\limits_{h \to 0} \dfrac{f(a+h) - f(a)}{h}}$
- La tangente est la meilleure approximation affine près du point :
  - $\boldsymbol{y = f'(a)(x - a) + f(a)}$
- Dériver une puissance : abaisser l'exposant, puis lui retirer 1 :
  - $\boldsymbol{(x^n)' = n\,x^{n-1}}$
  - $\boldsymbol{(u\,v)' = u'\,v + u\,v'}$
- Le signe de $f'$ donne les variations ; $f'$ nulle en changeant de signe donne un extremum.
- En mécanique, on dérive deux fois :
  - $\boldsymbol{v(t) = x'(t)}$
  - $\boldsymbol{a(t) = x''(t)}$
- Image mentale : la sécante qui pivote autour du point jusqu'à frôler la courbe.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une vitesse moyenne | $\frac{x(b) - x(a)}{b - a}$ | Exemple travaillé |
| Calculer une vitesse instantanée | dériver, puis remplacer : $x'(t)$ | Exemple travaillé |
| Dériver une puissance, un produit | $(x^n)' = n\,x^{n-1}$, $(uv)' = u'v + uv'$ | Les formules |
| Calculer un nombre dérivé par la définition | limite du taux de variation | Exercice 3 |
| Écrire une tangente, approcher une valeur | $y = f'(a)(x - a) + f(a)$ | Exercices 2 et 3 |
| Trouver un maximum, un minimum | résoudre $f'(x) = 0$, vérifier le changement de signe | Exercices 1, 4, 5 et 7 |
| Vérifier un profil d'axe | $v = x'$, $a = x''$, comparer aux limites | Exercice 6 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Dérivation : tout le cours en vidéo](https://youtu.be/uMSNllPBFhQ)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer graphiquement le nombre dérivé](https://youtu.be/f7AuwNAagAQ)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer l'équation d'une tangente](https://youtu.be/fKEGoo50Xmo)
- [YouTube — nombre dérivé et tangente, 1ère](https://www.youtube.com/results?search_query=nombre+d%C3%A9riv%C3%A9+tangente+premi%C3%A8re)
- [YouTube — dérivées des fonctions usuelles](https://www.youtube.com/results?search_query=d%C3%A9riv%C3%A9es+fonctions+usuelles+premi%C3%A8re)
- [YouTube — dérivée et variations d'une fonction](https://www.youtube.com/results?search_query=d%C3%A9riv%C3%A9e+sens+de+variation+premi%C3%A8re)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
