---
id: Timmy-MAT-LIN-PSEC-001
titre: Polynômes du second degré : trois écritures d'une même parabole
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, second degré, forme canonique, forme factorisée, discriminant, somme et produit des racines, signe, inéquation, profil parabolique]
ordre: 3
resume: Une fonction polynôme du second degré s'écrit sous forme développée, canonique ou factorisée ; chaque écriture répond à une question. Le discriminant donne les racines, leur somme et leur produit les contrôlent, le signe résout les inéquations, jusqu'au profil parabolique d'un carter découpé au laser.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [Fonctions de référence et second degré](fonctions-reference-second-degre.md) · **Sert à** : [La dérivation](derivation-vitesse.md), [Polynômes et racines complexes](../fil-3-trigonometrie/polynomes-racines-complexes.md) (terminale, maths expertes), [Polynômes d'interpolation et d'ajustement](../fil-5-algorithmique/polynomes-interpolation-ajustement.md) (BAC+1)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · Algèbre, « Équations, fonctions polynômes du second degré » : « Fonction polynôme du second degré donnée sous forme factorisée. Racines, signe, expression de la somme et du produit des racines. Forme canonique d'une fonction polynôme du second degré. Discriminant. Factorisation éventuelle. Résolution d'une équation du second degré. Signe. » ; capacités attendues : étudier le signe d'une forme factorisée, déterminer les fonctions polynômes du second degré s'annulant en deux nombres réels distincts, factoriser « en diversifiant les stratégies », choisir une forme adaptée « (développée réduite, canonique, factorisée) » ; démonstration : « Résolution de l'équation du second degré » · le signe de ax + b est un rappel de seconde ; deux nombres de somme s et de produit p sont un approfondissement possible

# Ce que la notion représente

## Le premier degré : une racine, un changement de signe

Avant le second degré, on reprend le premier. Une fonction affine $g(x) = ax + b$, avec $a \neq 0$, a pour courbe une droite. Elle s'annule en un seul nombre, sa **racine** :

$$ax + b = 0 \iff x = -\frac{b}{a}$$

De part et d'autre de la racine, $g(x)$ change de signe. Le **signe de $a$** dit dans quel sens :

- **Si $a > 0$.** La droite monte : $g(x)$ est négatif avant la racine, positif après.
- **Si $a < 0$.** La droite descend : $g(x)$ est positif avant la racine, négatif après.

On résume ce résultat dans un **tableau de signes**, comme sous chaque panneau du dessin.

**Ce que cela représente.**

- **Données.** $g(x) = 2x - 6$ (panneau 1) et $h(x) = -0{,}5x + 2$ (panneau 2).
- **Méthode.** Racines par $x = -\dfrac{b}{a}$ :

  $$-\frac{-6}{2} = 3 \qquad -\frac{2}{-0{,}5} = 4$$

- **Résultat.** $g(x) < 0$ pour $x < 3$ et $g(x) > 0$ pour $x > 3$ ; $h(x) > 0$ pour $x < 4$ et $h(x) < 0$ pour $x > 4$.
- **Interprétation.** Après la racine, $ax + b$ a toujours le signe de $a$ : vert au-dessus de l'axe, orange au-dessous.

![1. La droite g(x) = 2x − 6 coupe l'axe en x = 3 : orange (négative) avant 3, verte (positive) après, avec son tableau de signes − 0 +. 2. La droite h(x) = −0,5x + 2 coupe l'axe en x = 4 : verte avant 4, orange après, tableau de signes + 0 −](img/poly2-premier-degre.svg)

::: facile
Une fonction affine dessine une droite.
La droite coupe l'axe en un seul point : la **racine**.
La racine vaut $-b/a$.
Avant et après la racine, le signe change.
Après la racine, le signe est celui de $a$.
:::

## Une même fonction, trois écritures

<!-- zone-niveau definition-trinome : 3ème → Première -->
::: niveau 3ème
Une fonction du second degré calcule une image avec un carré, par exemple $f(x) = x^2 - 2x - 3$. Sa courbe n'est pas une droite : c'est une courbe en forme d'arche, la **parabole**. Elle descend jusqu'à un point bas, le sommet, puis remonte.
:::

::: niveau Seconde
Une fonction du second degré s'écrit $f(x) = ax^2 + bx + c$, avec $a \neq 0$. Sa courbe est une **parabole**, comme celle de la fonction carré $x \mapsto x^2$, fonction de référence de seconde. Le signe de $a$ dit si elle est tournée vers le haut ($a > 0$) ou vers le bas ($a < 0$).
:::

::: niveau Première
Une **fonction polynôme du second degré** (on dit aussi un trinôme) est une fonction $f(x) = ax^2 + bx + c$, avec $a \neq 0$. Sa courbe est une **parabole**, déjà rencontrée en seconde, tournée vers le haut si $a > 0$, vers le bas si $a < 0$.
:::

La même fonction peut s'écrire de trois façons. Par exemple, pour tout réel $x$ :

$$x^2 - 2x - 3 = (x - 1)^2 - 4 = (x + 1)(x - 3)$$

On le vérifie en développant chaque écriture. Chaque écriture répond à une question différente :

- **Forme développée** $ax^2 + bx + c$. Elle donne l'image de 0 : $f(0) = c = -3$.
- **Forme canonique** $a(x - \alpha)^2 + \beta$. Elle donne le sommet $S(\alpha \,;\, \beta) = S(1 \,;\, -4)$.
- **Forme factorisée** $a(x - x_1)(x - x_2)$. Elle donne les racines $-1$ et $3$.

![La parabole f(x) = x² − 2x − 3, avec trois points colorés : en bleu (0 ; −3) lu sur la forme développée, en violet le sommet S(1 ; −4) lu sur la forme canonique (axe x = 1), en orange les racines −1 et 3 lues sur la forme factorisée](img/poly2-trois-ecritures.svg)

::: facile
La même fonction peut s'écrire de 3 façons.
La forme développée donne le point sur l'axe vertical.
La forme canonique donne le sommet.
La forme factorisée donne les racines.
On choisit la forme qui répond à la question.
:::

## Choisir la bonne écriture

Le savoir-faire de première tient en une phrase : **choisir l'écriture adaptée à la question**.

```mermaid
flowchart TB
    Q["Question posée"] --> D["Image de 0 ?<br/>forme développée"]
    Q --> C["Maximum, minimum ?<br/>forme canonique"]
    Q --> F["Racines, signe ?<br/>forme factorisée"]
    C --> DL["Pas de forme factorisée ?<br/>discriminant Δ"]
    DL --> F
```

<!-- zone-niveau outils-forme-canonique : Seconde → Première -->
::: niveau Seconde
Souvent, on ne connaît que la forme développée. On peut alors faire apparaître un carré, comme dans une identité remarquable : c'est la **forme canonique**. Elle donne le sommet. Un nombre, le **discriminant** $\Delta = b^2 - 4ac$, dit ensuite si la courbe coupe l'axe des abscisses.
:::

::: niveau Première
Quand on ne connaît que la forme développée, deux outils donnent les autres. La **forme canonique** s'obtient en faisant apparaître un carré. Le **discriminant** $\Delta = b^2 - 4ac$ dit si la parabole coupe l'axe des abscisses, et où.
:::

::: facile
On regarde d'abord la question.
Pour un sommet, on prend la forme canonique.
Pour des racines, on prend la forme factorisée.
Le nombre $\Delta$ aide à trouver les racines.
:::

## Le signe, pour résoudre les inéquations

Une inéquation comme $f(x) \ge 0$ demande où la parabole est **au-dessus de l'axe des abscisses**. Avec la forme factorisée, c'est un produit de deux facteurs du premier degré : on retrouve le tableau de signes du premier degré, ligne par ligne.

> **À retenir** : une fonction polynôme du second degré a trois écritures pour une seule parabole. La forme développée donne $f(0)$, la forme canonique donne le **sommet**, la forme factorisée donne les **racines** et le **signe**. Le discriminant $\Delta$ fait le lien entre elles.

::: facile
Une inéquation demande où la courbe est au-dessus de l'axe.
Avec la forme factorisée, on fait un tableau de signes.
:::

# Les formules

## La forme canonique

On part de la forme développée $f(x) = ax^2 + bx + c$ et on fait apparaître un carré, comme dans l'identité remarquable $(x + k)^2 = x^2 + 2kx + k^2$.

:::: calcul De la forme développée à la forme canonique
- [3] On met $a$ en facteur dans les deux premiers termes, ce qui est possible car $a \neq 0$ :

  $$f(x) = a\left(x^2 + \frac{b}{a}\,x\right) + c$$

- [4] L'identité remarquable avec $k = \dfrac{b}{2a}$ donne le début du carré :

  $$\left(x + \frac{b}{2a}\right)^2 = x^2 + \frac{b}{a}\,x + \frac{b^2}{4a^2}$$

- [4] On retire le terme en trop :

  $$x^2 + \frac{b}{a}\,x = \left(x + \frac{b}{2a}\right)^2 - \frac{b^2}{4a^2}$$

- [3] On remplace dans $f(x)$ et on redistribue $a$ :

  $$f(x) = a\left(x + \frac{b}{2a}\right)^2 - \frac{b^2}{4a} + c$$

- [4] On réduit au même dénominateur $4a$ :

  $$-\frac{b^2}{4a} + c = -\frac{b^2 - 4ac}{4a}$$

- [1] Forme canonique :

  $$f(x) = a\left(x + \frac{b}{2a}\right)^2 - \frac{b^2 - 4ac}{4a}$$

::::

On l'écrit $f(x) = a(x - \alpha)^2 + \beta$, avec les coordonnées du sommet :

$$\alpha = -\frac{b}{2a}$$

$$\beta = f(\alpha)$$

Si $a > 0$, le carré $(x - \alpha)^2 \ge 0$ donne $f(x) \ge \beta$ : $\beta$ est le **minimum**. Si $a < 0$, c'est le **maximum**. La droite $x = \alpha$ est l'axe de symétrie.

**Ce que cela représente.**

- **Données.** $f(x) = x^2 - 2x - 3$, soit $a = 1$, $b = -2$, $c = -3$.
- **Méthode.** Abscisse puis ordonnée du sommet :

  $$\alpha = -\frac{-2}{2 \times 1} = 1 \qquad \beta = f(1) = 1 - 2 - 3 = -4$$

- **Résultat.** $f(x) = (x - 1)^2 - 4$ : sommet $S(1 \,;\, -4)$, minimum car $a = 1 > 0$.
- **Interprétation.** La parabole $y = x^2$ est décalée de 1 vers la droite et de 4 vers le bas : c'est le point violet du dessin.

## Le discriminant et les racines

Le nombre $b^2 - 4ac$ est apparu tout seul dans la forme canonique. On l'appelle **discriminant** :

$$\Delta = b^2 - 4ac$$

Avec lui, $\beta = -\dfrac{\Delta}{4a}$ et l'équation $f(x) = 0$ se résout dans tous les cas. C'est la démonstration demandée par le programme.

::: demonstration

**Données.** Trois réels $a$, $b$, $c$ avec $a \neq 0$, la fonction $f(x) = ax^2 + bx + c$ et $\Delta = b^2 - 4ac$.

**On cherche.** Les solutions réelles de l'équation $f(x) = 0$.

**Raisonnement.** Raisonnement par disjonction de cas : on ramène l'équation à un carré, puis on traite $\Delta < 0$, $\Delta = 0$ et $\Delta > 0$, qui couvrent tous les cas.

**Étape 1, se ramener à un carré.**

:::: calcul L'équation f(x) = 0 écrite avec un carré
- [3] On part de la forme canonique, avec $\alpha = -\dfrac{b}{2a}$ et $\beta = -\dfrac{\Delta}{4a}$ :

  $$f(x) = a(x - \alpha)^2 - \frac{\Delta}{4a}$$

- [4] On résout $f(x) = 0$ ; on ajoute $\dfrac{\Delta}{4a}$ aux deux membres :

  $$a(x - \alpha)^2 = \frac{\Delta}{4a}$$

- [4] On divise les deux membres par $a$, qui n'est pas nul :

  $$(x - \alpha)^2 = \frac{\Delta}{4a^2}$$

- [1] L'équation $f(x) = 0$ équivaut à :

  $$(x - \alpha)^2 = \frac{\Delta}{4a^2}$$

::::

**Étape 2, cas $\Delta < 0$.** Comme $4a^2 > 0$, le membre de droite est strictement négatif. Or un carré est positif ou nul. L'équation n'a donc **aucune solution réelle**.

**Étape 3, cas $\Delta = 0$.** L'équation devient $(x - \alpha)^2 = 0$. Un carré est nul si et seulement si le nombre est nul, donc il y a une seule solution :

$$x_0 = \alpha = -\frac{b}{2a}$$

**Étape 4, cas $\Delta > 0$.** Le membre de droite est le carré de $\dfrac{\sqrt{\Delta}}{2a}$. Deux nombres ont le même carré si et seulement s'ils sont égaux ou opposés :

$$x - \alpha = \frac{\sqrt{\Delta}}{2a} \quad \text{ou} \quad x - \alpha = -\frac{\sqrt{\Delta}}{2a}$$

On ajoute $\alpha = -\dfrac{b}{2a}$ aux deux membres de chaque égalité :

$$x = \frac{-b + \sqrt{\Delta}}{2a} \quad \text{ou} \quad x = \frac{-b - \sqrt{\Delta}}{2a}$$

**Conclusion.** Si $\Delta < 0$, l'équation $ax^2 + bx + c = 0$ n'a pas de solution réelle ; si $\Delta = 0$, elle a une solution $x_0 = -\dfrac{b}{2a}$ ; si $\Delta > 0$, elle a deux solutions $x_1 = \dfrac{-b - \sqrt{\Delta}}{2a}$ et $x_2 = \dfrac{-b + \sqrt{\Delta}}{2a}$.

:::

```python run
import math


def solve(a, b, c):
    delta = b**2 - 4 * a * c
    if delta < 0:
        return delta, []
    if delta == 0:
        return delta, [-b / (2 * a)]
    root = math.sqrt(delta)
    return delta, [(-b - root) / (2 * a), (-b + root) / (2 * a)]


def fr(value):
    return f"{round(value, 3):g}".replace(".", ",")


for a, b, c in [(1, -2, -3), (1, -2, 1), (1, -2, 2)]:
    delta, roots = solve(a, b, c)
    shown = " et ".join(fr(r) for r in roots) or "aucune"
    print(f"a = {a}, b = {b}, c = {c} : delta = {delta}, racines : {shown}")
```

Le programme affiche $\Delta = 16$ et les racines $-1$ et $3$, puis $\Delta = 0$ et la racine $1$, puis $\Delta = -4$ et aucune racine : ce sont les trois cas de la démonstration.

**Ce que cela représente.**

- **Données.** Les trois polynômes de la première ligne du dessin : $x^2 - 2x - 3$, $x^2 - 2x + 1$ et $x^2 - 2x + 2$.
- **Méthode.** On calcule $\Delta = b^2 - 4ac$ pour chacun :

  $$4 + 12 = 16 \qquad 4 - 4 = 0 \qquad 4 - 8 = -4$$

- **Résultat.** Pour $\Delta = 16$, $\sqrt{\Delta} = 4$ et les racines sont :

  $$x_1 = \frac{2 - 4}{2} = -1 \qquad x_2 = \frac{2 + 4}{2} = 3$$

  Pour $\Delta = 0$, $x_0 = 1$ ; pour $\Delta = -4$, aucune racine.
- **Interprétation.** Le signe de $\Delta$ dit si la parabole **coupe** l'axe des abscisses (deux points), le **touche** (un point) ou reste d'un seul côté.

![Six paraboles en deux lignes. Ligne a > 0 : x² − 2x − 3 (Δ = 16, racines −1 et 3, négative entre), x² − 2x + 1 (Δ = 0, racine double 1), x² − 2x + 2 (Δ = −4, toujours positive). Ligne a < 0 : les opposés, de signe contraire. La courbe est verte au-dessus de l'axe, orange au-dessous](img/poly2-signe.svg)

## La forme factorisée, la somme et le produit des racines

Si $\Delta > 0$, la démonstration donne aussi la **forme factorisée** :

$$f(x) = a(x - x_1)(x - x_2)$$

Si $\Delta = 0$, $f(x) = a(x - x_0)^2$. Si $\Delta < 0$, $f(x)$ ne se factorise pas en facteurs du premier degré. Inversement, les fonctions polynômes du second degré qui s'annulent en deux réels distincts $x_1$ et $x_2$ sont exactement les fonctions $x \mapsto a(x - x_1)(x - x_2)$, avec $a \neq 0$.

En développant la forme factorisée, on lit la **somme** et le **produit** des racines sur les coefficients.

:::: calcul Somme et produit des racines
- [3] On développe le produit des deux facteurs :

  $$(x - x_1)(x - x_2) = x^2 - x_2\,x - x_1\,x + x_1 x_2$$

- [4] On regroupe les deux termes en $x$ :

  $$(x - x_1)(x - x_2) = x^2 - (x_1 + x_2)\,x + x_1 x_2$$

- [3] On multiplie par $a$ et on compare à $ax^2 + bx + c$, coefficient par coefficient :

  $$b = -a(x_1 + x_2) \qquad c = a\,x_1 x_2$$

- [4] On divise chaque égalité par $a$, qui n'est pas nul.
- [1] Somme et produit des racines :

  $$x_1 + x_2 = -\frac{b}{a} \qquad x_1 x_2 = \frac{c}{a}$$

::::

Ces deux formules servent à **factoriser vite** : si l'on repère une racine évidente $x_1$, le produit donne l'autre, $x_2 = \dfrac{c}{a\,x_1}$ quand $x_1 \neq 0$. Elles servent aussi à **contrôler** des racines calculées avec $\Delta$.

**Ce que cela représente.**

- **Données.** $f(x) = x^2 - 7x + 10$, de racines 2 et 5 (dessin).
- **Méthode.** Somme, produit et milieu des racines :

  $$2 + 5 = 7 = -\frac{-7}{1} \qquad 2 \times 5 = 10 = \frac{10}{1} \qquad \frac{2 + 5}{2} = 3{,}5$$

- **Résultat.** $f(x) = (x - 2)(x - 5)$ et l'axe de symétrie est $x = \alpha = 3{,}5$.
- **Interprétation.** Le sommet est au milieu des racines : $\alpha$ est la moitié de leur somme, $-\dfrac{b}{2a}$.

![La parabole f(x) = x² − 7x + 10 coupe l'axe en 2 et 5 ; l'axe de symétrie x = 3,5 passe au milieu des racines, par le sommet S(3,5 ; −2,25) ; f(0) = 10. Encadrés : somme 2 + 5 = 7 = −b/a, produit 2 × 5 = 10 = c/a, α = 7/2 = 3,5](img/poly2-somme-produit.svg)

## Approfondissement : deux nombres de somme s et de produit p

Le calcul précédent dit aussi : deux nombres $u$ et $v$ de somme $s$ et de produit $p$ sont les racines de $x^2 - sx + p$, car $(x - u)(x - v) = x^2 - sx + p$.

**Ce que cela représente.**

- **Données.** Une plaque rectangulaire a un demi-périmètre de 17 cm et une aire de 60 cm² : $s = 17$, $p = 60$.
- **Méthode.** Les côtés sont les racines de $x^2 - 17x + 60$ :

  $$\Delta = 17^2 - 4 \times 60 = 289 - 240 = 49$$

- **Résultat.** $\sqrt{\Delta} = 7$, donc :

  $$x_1 = \frac{17 - 7}{2} = 5 \qquad x_2 = \frac{17 + 7}{2} = 12$$

- **Interprétation.** La plaque mesure 12 cm sur 5 cm : $12 + 5 = 17$ et $12 \times 5 = 60$.

## Le signe d'une fonction polynôme du second degré

La forme canonique donne le signe dans les trois cas. On écrit $f(x) = a\left[(x - \alpha)^2 - \dfrac{\Delta}{4a^2}\right]$ :

- **Si $\Delta < 0$.** Le crochet est une somme de deux nombres, l'un positif ou nul, l'autre strictement positif : il est strictement positif, et $f(x)$ a le signe de $a$ pour tout $x$.
- **Si $\Delta = 0$.** $f(x) = a(x - x_0)^2$ a le signe de $a$ et s'annule seulement en $x_0$.
- **Si $\Delta > 0$.** $f(x) = a(x - x_1)(x - x_2)$ : le tableau de signes des deux facteurs du premier degré donne le signe de $a$ à l'extérieur des racines et le signe contraire entre elles.

On retient : **$f(x)$ a le signe de $a$, sauf entre les racines.**

| $x$ | $-\infty$ | | $x_1$ | | $x_2$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| signe de $f(x)$ si $\Delta > 0$ | | signe de $a$ | 0 | signe de $-a$ | 0 | signe de $a$ | |

**Ce que cela représente.**

- **Données.** Les six paraboles du dessin : $a > 0$ en haut, $a < 0$ en bas.
- **Méthode.** Pour $x^2 - 2x - 3$, on a $a = 1 > 0$ et les racines $x_1 = -1$, $x_2 = 3$.
- **Résultat.** $x^2 - 2x - 3 < 0$ pour $-1 < x < 3$ et $x^2 - 2x - 3 > 0$ hors de $[-1 \,;\, 3]$ ; pour $-x^2 + 2x + 3$, c'est l'inverse.
- **Interprétation.** La partie orange, sous l'axe, est toujours entre les racines quand $a > 0$, et à l'extérieur quand $a < 0$.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $a$, $b$, $c$ | coefficients de la forme développée, $a \neq 0$ | $-0{,}02$, $1{,}6$ et $0$ pour le profil du carter (exercice 6) |
| $\alpha$, $\beta$ | coordonnées du sommet, $\alpha = -\frac{b}{2a}$, $\beta = f(\alpha)$ | flèche de 32 mm de l'arche, en $x = 40$ mm |
| $\Delta$ | discriminant, $b^2 - 4ac$ | $\Delta = 1{,}44 > 0$ : le jet de lubrifiant retombe sur la pièce |
| $x_1$, $x_2$ | racines, solutions de $f(x) = 0$ | pieds de l'arche, en 0 et 80 mm |
| $s$, $p$ | somme $-\frac{b}{a}$ et produit $\frac{c}{a}$ des racines | contrôle rapide d'un calcul de racines |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Premier degré<br/>racine −b/a"] --> N["Second degré (1ère)<br/>trois écritures"]
    R["Parabole (2nde)<br/>sommet, allure"] --> N
    N --> D["Dérivation (1ère)<br/>f′(α) = 0 au sommet"]
    N --> P["Polynômes (terminale)<br/>degré quelconque"]
    N --> B["BUT : équation<br/>caractéristique"]
```

En seconde, le chapitre [Fonctions de référence et second degré](fonctions-reference-second-degre.md) a montré l'allure de la parabole, son sommet et le rôle de $\Delta$, en vérifiant des formes données par développement. Ce cours démontre ces formes : il les **construit** à partir de la forme développée, et y ajoute la somme et le produit des racines et le signe.

Le chapitre suivant, [La dérivation](derivation-vitesse.md), retrouve le sommet comme le point où la pente s'annule, $f'(\alpha) = 0$, pour toutes les courbes. En terminale, la factorisation par $(x - x_1)$ s'étend aux polynômes de degré quelconque. Au BUT, les [équations différentielles](equations-differentielles.md) d'un système masse-ressort passent par une équation du second degré, dont $\Delta$ décide si la pièce oscille.

# Exemple travaillé

**Le jet de lubrifiant passe-t-il au-dessus de la bride ?** Sur une fraiseuse, une buse placée à 2 cm au-dessus de la pièce envoie un jet de lubrifiant vers l'outil. On repère un point du jet par sa distance horizontale $x$ à la buse et sa hauteur $y$ au-dessus de la pièce, en centimètres. Le jet suit la parabole :

$$y(x) = -0{,}1x^2 + 0{,}8x + 2 \qquad x \ge 0$$

Une bride de serrage de 3,2 cm de haut est posée entre $x = 3$ et $x = 5$ cm. On cherche la hauteur maximale du jet, son point d'impact sur la pièce, et si la bride le coupe.

**Étape 1, lire la forme développée.** On a $a = -0{,}1$, $b = 0{,}8$ et $c = 2$. L'image de 0 est la hauteur de la buse :

$$y(0) = c = 2 \text{ cm}$$

**Étape 2, la forme canonique pour la hauteur maximale.** Comme $a < 0$, la parabole est tournée vers le bas : son sommet est un maximum.

$$\alpha = -\frac{0{,}8}{2 \times (-0{,}1)} = \frac{-0{,}8}{-0{,}2} = 4$$

On remplace $x$ par 4 :

$$\beta = y(4) = -0{,}1 \times 16 + 0{,}8 \times 4 + 2 = -1{,}6 + 3{,}2 + 2 = 3{,}6$$

Donc $y(x) = -0{,}1(x - 4)^2 + 3{,}6$ : le jet monte à 3,6 cm, à 4 cm de la buse.

**Étape 3, le discriminant pour le point d'impact.** L'impact est la racine positive de $y(x) = 0$ :

$$\Delta = 0{,}8^2 - 4 \times (-0{,}1) \times 2 = 0{,}64 + 0{,}8 = 1{,}44$$

$\Delta > 0$ et $\sqrt{\Delta} = 1{,}2$ :

$$x_1 = \frac{-0{,}8 - 1{,}2}{2 \times (-0{,}1)} = \frac{-2}{-0{,}2} = 10 \qquad x_2 = \frac{-0{,}8 + 1{,}2}{-0{,}2} = \frac{0{,}4}{-0{,}2} = -2$$

La racine $-2$ est derrière la buse : elle n'a pas de sens physique. Le jet touche la pièce à 10 cm. Forme factorisée : $y(x) = -0{,}1(x - 10)(x + 2)$.

**Étape 4, contrôler par la somme et le produit.**

$$x_1 + x_2 = 10 - 2 = 8 = -\frac{0{,}8}{-0{,}1} \qquad x_1 x_2 = -20 = \frac{2}{-0{,}1} \;✓$$

**Étape 5, l'inéquation de la bride.** Le jet passe au-dessus de 3,2 cm quand $y(x) \ge 3{,}2$. On retire 3,2 aux deux membres :

$$-0{,}1x^2 + 0{,}8x - 1{,}2 \ge 0$$

On multiplie par $-10$, nombre négatif : le sens de l'inégalité change.

$$x^2 - 8x + 12 \le 0$$

Deux nombres de somme 8 et de produit 12 : 2 et 6. Donc $x^2 - 8x + 12 = (x - 2)(x - 6)$. Ce polynôme a $a = 1 > 0$ : il est négatif entre ses racines. Le jet est au-dessus de 3,2 cm pour $2 \le x \le 6$.

![1. La situation à la même échelle sur les deux axes : la buse à 2 cm au-dessus de la pièce, la bride de 3,2 cm entre x = 3 et x = 5, le jet qui retombe à 10 cm. 2. Le graphe de y(x) = −0,1x² + 0,8x + 2 : y(0) = 2, sommet S(4 ; 3,6), racines −2 et 10, et la partie verte où y(x) ≥ 3,2, pour x de 2 à 6](img/poly2-graphe-ex.svg)

**Sur le graphe.**

- **Point bleu.** $(0 \,;\, 2)$, la buse, lu sur la forme développée : $y(0) = c = 2$.
- **Sommet violet.** $S(4 \,;\, 3{,}6)$, lu sur la forme canonique.
- **Points orange.** Les racines $-2$ et $10$ ; la partie en pointillés, $x < 0$, est derrière la buse.
- **Arc vert.** Au-dessus de la droite $y = 3{,}2$ pour $2 \le x \le 6$ ; la bride occupe $[3 \,;\, 5]$, à l'intérieur.
- **Interprétation.** Le jet passe la bride : $y(3) = y(5) = 3{,}5$, soit 0,3 cm au-dessus de ses deux arêtes.

**Étape 6, interpréter.** Les trois écritures ont chacune servi : la forme développée pour la buse, la forme canonique pour la hauteur maximale, la forme factorisée pour l'impact et l'inéquation. La bride ne doit pas être reculée au-delà de 6 cm de la buse, sinon elle coupe le jet.

# Pièges classiques

> **Piège classique** : se tromper de signe dans la forme canonique. Avec $\alpha = 1$, on écrit $(x - 1)^2$, pas $(x + 1)^2$. Contre-exemple en $x = 2$ : $f(2) = 4 - 4 - 3 = -3$ et $(2 - 1)^2 - 4 = -3$, mais $(2 + 1)^2 - 4 = 5$. Toujours contrôler la forme trouvée en remplaçant $x$ par une valeur.

> **Piège n°2** : oublier le coefficient $a$ dans la forme factorisée. $2x^2 - 12x + 10$ a pour racines 1 et 5, mais vaut $2(x - 1)(x - 5)$, pas $(x - 1)(x - 5)$. En $x = 0$, le premier vaut 10 et le second 5. Contrôle : le coefficient de $x^2$ doit être le même dans les deux écritures.

> **Piège n°3** : appliquer « positif entre les racines » sans regarder le signe de $a$. Pour $-x^2 + 4x - 3$, de racines 1 et 3, on a $a = -1 < 0$ : le polynôme est **positif** entre les racines. Contrôle en $x = 2$ : $-4 + 8 - 3 = 1 > 0$. Et multiplier une inéquation par un nombre négatif en change le sens.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Signe d'une forme factorisée

**Difficulté : 1/5**

Soit $f(x) = (2x - 6)(4 - x)$ pour tout réel $x$.

1. Dresser le tableau de signes de $f(x)$ et résoudre $f(x) > 0$.
2. Écrire $f(x)$ sous forme développée.
3. Contrôler les racines avec leur somme et leur produit.
4. Donner le maximum de $f$.

**Solution**

1. **Signe de chaque facteur.** $2x - 6$ s'annule en 3, avec $a = 2 > 0$ : négatif avant 3, positif après. $4 - x$ s'annule en 4, avec $a = -1 < 0$ : positif avant 4, négatif après. Le produit est positif quand les deux facteurs ont le même signe, donc $f(x) > 0$ sur $]3 \,;\, 4[$.

2. **Développer.**

   $$f(x) = 8x - 2x^2 - 24 + 6x = -2x^2 + 14x - 24$$

3. **Somme et produit.** On a $a = -2$, $b = 14$, $c = -24$ :

   $$-\frac{b}{a} = -\frac{14}{-2} = 7 = 3 + 4 \qquad \frac{c}{a} = \frac{-24}{-2} = 12 = 3 \times 4$$

4. **Maximum.** $a < 0$ : le sommet est un maximum, au milieu des racines, en $\alpha = 3{,}5$.

   $$f(3{,}5) = (7 - 6)(4 - 3{,}5) = 0{,}5$$

::: demonstration

**Données.** $f(x) = (2x - 6)(4 - x)$ pour tout réel $x$.

**On cherche.** Le signe de $f(x)$, sa forme développée et son maximum.

**Raisonnement.** Démonstration directe : on étudie le signe de chaque facteur du premier degré, puis on applique la règle des signes d'un produit ; on développe ensuite pour lire $a$, $b$, $c$.

**Étape 1, signe des facteurs.** Pour $2x - 6$, la racine est 3, car $2 \times 3 - 6 = 0$, et le coefficient $2 > 0$ ; pour $4 - x$, la racine est 4 et le coefficient $-1 < 0$. Donc $2x - 6 < 0$ si $x < 3$, $2x - 6 > 0$ si $x > 3$, $4 - x > 0$ si $x < 4$, $4 - x < 0$ si $x > 4$.

**Étape 2, règle des signes.** Un produit de deux facteurs non nuls est positif si et seulement si les facteurs ont le même signe. Sur $]3 \,;\, 4[$ les deux sont positifs ; avant 3 et après 4, ils sont de signes contraires.

**Étape 3, forme développée et sommet.**

:::: calcul Développement et maximum de f
- [3] On développe par double distributivité :

  $$f(x) = 2x \times 4 + 2x \times (-x) - 6 \times 4 - 6 \times (-x)$$

- [4] On calcule chaque produit :

  $$f(x) = 8x - 2x^2 - 24 + 6x$$

- [4] On regroupe les termes en $x$ :

  $$f(x) = -2x^2 + 14x - 24$$

- [3] Abscisse du sommet, avec $a = -2$ et $b = 14$ :

  $$\alpha = -\frac{14}{2 \times (-2)} = 3{,}5$$

- [4] On remplace $x$ par $3{,}5$ dans la forme factorisée :

  $$f(3{,}5) = (2 \times 3{,}5 - 6)(4 - 3{,}5) = 1 \times 0{,}5$$

- [1] Maximum :

  $$f(3{,}5) = 0{,}5$$

::::

**Étape 4, contrôle.** $-\dfrac{b}{a} = 7 = 3 + 4$ et $\dfrac{c}{a} = 12 = 3 \times 4$ : la somme et le produit des racines sont retrouvés.

**Conclusion.** $f(x) > 0$ sur $]3 \,;\, 4[$, $f(x) < 0$ pour $x < 3$ ou $x > 4$ ; $f(x) = -2x^2 + 14x - 24$ ; le maximum de $f$ vaut 0,5, atteint en $x = 3{,}5$.

:::

```python run
def f(x):
    return (2 * x - 6) * (4 - x)


def developed(x):
    return -2 * x**2 + 14 * x - 24


def fr(value):
    return f"{round(value, 3):g}".replace(".", ",")


grid = [k / 100 for k in range(100, 601)]
same = all(abs(f(x) - developed(x)) < 1e-9 for x in grid)
positive = [x for x in grid if f(x) > 0]
best = max(grid, key=f)
print("formes égales :", same)
print("f(x) > 0 sur la grille de pas 0,01 : de", fr(min(positive)), "à", fr(max(positive)))
print("maximum : f(" + fr(best) + ") =", fr(f(best)))
print("somme des racines :", fr(-14 / -2), "; produit :", fr(-24 / -2))
```

![1. Les droites 2x − 6 (bleue) et 4 − x (violette), et la parabole f(x) = (2x − 6)(4 − x) (orange) qui s'annule en 3 et 4, de sommet S(3,5 ; 0,5), avec f(2) = f(5) = −4. 2. Le tableau de signes : 2x − 6 est − 0 + +, 4 − x est + + 0 −, f(x) est − 0 + 0 −](img/poly2-graphe-ex1.svg)

**Sur le graphe.**

- **Droites.** La bleue $2x - 6$ coupe l'axe en 3, la violette $4 - x$ en 4 : ce sont les racines de $f$.
- **Parabole orange.** Au-dessus de l'axe seulement entre 3 et 4, où les deux droites sont du même côté.
- **Sommet.** $S(3{,}5 \,;\, 0{,}5)$, au milieu des racines ; $f(2) = (-2) \times 2 = -4$ et $f(5) = 4 \times (-1) = -4$, par symétrie.
- **Interprétation.** Chaque ligne du tableau lit une courbe : la ligne de $f(x)$ est la règle des signes appliquée colonne par colonne.

## Exercice 2 — Factoriser en choisissant sa stratégie

**Difficulté : 2/5**

Soit $g(x) = 2x^2 - 7x + 5$ et $h(x) = x^2 - 2x + 3$.

1. Trouver une racine évidente de $g$, puis l'autre racine par le produit des racines. Factoriser $g(x)$.
2. Contrôler avec le discriminant, puis résoudre $g(x) \le 0$.
3. Écrire $h(x)$ sous forme canonique. Résoudre $h(x) \le 0$.

**Solution**

1. **Racine évidente.** $g(1) = 2 - 7 + 5 = 0$ : 1 est racine. Le produit des racines vaut $\dfrac{c}{a} = \dfrac{5}{2}$, donc l'autre racine est $2{,}5$. Ainsi $g(x) = 2(x - 1)(x - 2{,}5) = (x - 1)(2x - 5)$.

2. **Discriminant.**

   $$\Delta = (-7)^2 - 4 \times 2 \times 5 = 49 - 40 = 9$$

   $$x_1 = \frac{7 - 3}{4} = 1 \qquad x_2 = \frac{7 + 3}{4} = 2{,}5$$

   $a = 2 > 0$ : $g(x)$ est négatif entre ses racines. $g(x) \le 0$ sur $[1 \,;\, 2{,}5]$.

3. **Forme canonique.** $x^2 - 2x$ est le début de $(x - 1)^2$ :

   $$h(x) = (x - 1)^2 - 1 + 3 = (x - 1)^2 + 2$$

   Un carré est positif ou nul, donc $h(x) \ge 2 > 0$ : l'inéquation $h(x) \le 0$ n'a **aucune solution**. On retrouve $\Delta = 4 - 12 = -8 < 0$.

::: demonstration

**Données.** $g(x) = 2x^2 - 7x + 5$ et $h(x) = x^2 - 2x + 3$ pour tout réel $x$.

**On cherche.** La forme factorisée de $g$, les solutions de $g(x) \le 0$, la forme canonique de $h$ et les solutions de $h(x) \le 0$.

**Raisonnement.** Démonstration directe : la racine évidente et le produit des racines donnent la factorisation de $g$, puis la règle du signe ; la forme canonique minore $h$.

**Étape 1, factoriser $g$.**

:::: calcul Racines et forme factorisée de g
- [3] On teste $x = 1$ dans $g$ :

  $$g(1) = 2 \times 1^2 - 7 \times 1 + 5 = 0$$

- [3] Le produit des racines vaut $\dfrac{c}{a}$ ; avec $x_1 = 1$ :

  $$1 \times x_2 = \frac{5}{2}$$

- [4] On en déduit $x_2 = 2{,}5$ ; contrôle par la somme :

  $$1 + 2{,}5 = 3{,}5 = -\frac{-7}{2}$$

- [4] On écrit la forme factorisée avec $a = 2$, puis on fait entrer 2 dans le second facteur :

  $$g(x) = 2(x - 1)(x - 2{,}5) = (x - 1)(2x - 5)$$

- [1] Forme factorisée :

  $$g(x) = (x - 1)(2x - 5)$$

::::

**Étape 2, signe de $g$.** Le coefficient $a = 2$ est positif et $g$ a deux racines 1 et 2,5 : $g(x)$ a le signe de $a$ à l'extérieur des racines et le signe contraire entre elles. Donc $g(x) \le 0$ exactement pour $1 \le x \le 2{,}5$.

**Étape 3, forme canonique de $h$.**

:::: calcul Forme canonique de h
- [3] On reconnaît le début de l'identité remarquable $(x - 1)^2 = x^2 - 2x + 1$.
- [4] On retire le 1 en trop :

  $$x^2 - 2x = (x - 1)^2 - 1$$

- [4] On remplace dans $h(x)$ :

  $$h(x) = (x - 1)^2 - 1 + 3$$

- [1] Forme canonique :

  $$h(x) = (x - 1)^2 + 2$$

::::

**Étape 4, signe de $h$.** Pour tout réel $x$, $(x - 1)^2 \ge 0$. On ajoute 2 aux deux membres :

$$h(x) \ge 2$$

Donc $h(x) > 0$ pour tout $x$.

**Conclusion.** $g(x) = (x - 1)(2x - 5)$ et $g(x) \le 0$ sur $[1 \,;\, 2{,}5]$ ; $h(x) = (x - 1)^2 + 2$, donc $h(x) \le 0$ n'a aucune solution.

:::

```python run
from fractions import Fraction


def g(x):
    return 2 * x**2 - 7 * x + 5


def h(x):
    return x**2 - 2 * x + 3


def fr(value):
    return f"{round(float(value), 3):g}".replace(".", ",")


other_root = Fraction(5, 2) / 1
print("g(1) =", g(1), "; autre racine :", fr(other_root))
print("delta de g :", (-7)**2 - 4 * 2 * 5, "; delta de h :", (-2)**2 - 4 * 1 * 3)
grid = [Fraction(k, 100) for k in range(-200, 501)]
negative = [x for x in grid if g(x) <= 0]
print("g(x) ≤ 0 de", fr(min(negative)), "à", fr(max(negative)))
print("minimum de h sur la grille :", fr(min(h(x) for x in grid)))
```

![1. La parabole g(x) = 2x² − 7x + 5 : Δ = 9, racines 1 et 2,5, sommet S(1,75 ; −1,125), partie orange sous l'axe entre 1 et 2,5. 2. La parabole h(x) = x² − 2x + 3 : Δ = −8, sommet S(1 ; 2), h(0) = 3, entièrement au-dessus de l'axe](img/poly2-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** La parabole $g$ coupe l'axe en 1 et 2,5 ; son sommet est au milieu, en $\alpha = 1{,}75$, et $g(1{,}75) = 6{,}125 - 12{,}25 + 5 = -1{,}125$.
- **Partie orange.** C'est l'ensemble $[1 \,;\, 2{,}5]$ où $g(x) \le 0$.
- **Panneau 2.** La parabole $h$ a son point le plus bas en $S(1 \,;\, 2)$, lu sur la forme canonique : elle ne descend jamais sous 2.
- **Interprétation.** $\Delta < 0$ se voit : la parabole $h$ ne rencontre pas l'axe des abscisses.

## Exercice 3 — Les dimensions d'une plaque

**Difficulté : 3/5**

Une plaque rectangulaire de tôle a un périmètre de 50 cm et une aire de 150 cm².

1. On note $x$ la longueur d'un côté, en cm. Montrer que $x$ est solution de $x^2 - 25x + 150 = 0$.
2. Résoudre cette équation et donner les dimensions de la plaque. Contrôler avec la somme et le produit des racines.
3. Peut-on découper une plaque de même périmètre et de 160 cm² ?

**Solution**

1. **Mettre en équation.** Le demi-périmètre vaut 25 cm, donc l'autre côté mesure $25 - x$ et l'aire vaut $x(25 - x) = 150$ :

   $$25x - x^2 = 150 \iff x^2 - 25x + 150 = 0$$

2. **Discriminant.**

   $$\Delta = (-25)^2 - 4 \times 1 \times 150 = 625 - 600 = 25$$

   $$x_1 = \frac{25 - 5}{2} = 10 \qquad x_2 = \frac{25 + 5}{2} = 15$$

   Si un côté mesure 10 cm, l'autre mesure 15 cm, et inversement : la plaque mesure **10 cm sur 15 cm**. Contrôle : $10 + 15 = 25 = -\dfrac{b}{a}$ et $10 \times 15 = 150 = \dfrac{c}{a}$ ✓.

3. **Même méthode avec 160 cm².** On obtient $x^2 - 25x + 160 = 0$ :

   $$\Delta = 625 - 640 = -15 < 0$$

   Pas de racine réelle : **impossible**. La plus grande aire de périmètre 50 cm est celle du carré de côté 12,5 cm, soit 156,25 cm².

::: demonstration

**Données.** Rectangle de périmètre 50 cm et d'aire 150 cm² ; $x$ est la longueur d'un côté.

**On cherche.** Les dimensions du rectangle, puis s'il existe un rectangle de périmètre 50 cm et d'aire 160 cm².

**Raisonnement.** Démonstration directe : on écrit une équation du second degré et on discute selon le signe de son discriminant.

**Étape 1.** Le périmètre vaut $2(x + y) = 50$, donc l'autre côté est $y = 25 - x$, et l'aire donne :

$$x(25 - x) = 150$$

On développe, puis on passe tous les termes à droite :

$$x^2 - 25x + 150 = 0$$

**Étape 2.** $\Delta = 625 - 600 = 25 > 0$ et $\sqrt{\Delta} = 5$ : deux racines, 10 et 15. Si $x = 10$, alors $y = 15$ ; si $x = 15$, alors $y = 10$.

**Étape 3.** Pour une aire de 160 cm², l'équation devient $x^2 - 25x + 160 = 0$, de discriminant $625 - 640 = -15 < 0$ : elle n'a pas de solution réelle.

**Étape 4.** On écrit $x(25 - x) = -(x - 12{,}5)^2 + 156{,}25$ : l'aire ne dépasse jamais 156,25 cm², atteints pour $x = 12{,}5$.

**Conclusion.** La plaque mesure 10 cm sur 15 cm ; aucune plaque de périmètre 50 cm n'a une aire de 160 cm², car l'aire maximale est 156,25 cm².

:::

```python run
from math import sqrt
delta = 25 ** 2 - 4 * 150
x1, x2 = (25 - sqrt(delta)) / 2, (25 + sqrt(delta)) / 2
print(f"Δ = {delta}, racines {x1:.0f} et {x2:.0f}, somme {x1 + x2:.0f}, produit {x1 * x2:.0f}")
print(f"aire 160 : Δ = {25 ** 2 - 4 * 160}")
print(f"aire maximale : {12.5 * (25 - 12.5)} cm²")
```

![La parabole g(x) = x² − 25 x + 150 pour x de 0 à 25 cm, qui coupe l'axe des abscisses en 10 et 15, de sommet (12,5 ; −6,25)](img/poly2-plaque.svg)

**Sur le graphe.**

- **Racines.** La parabole coupe l'axe des abscisses en 10 et 15 : ce sont les deux longueurs possibles d'un côté.
- **Symétrie.** Le sommet est au milieu, en $x = 12{,}5$, la demi-somme des racines.
- **Ordonnée du sommet.** $g(12{,}5) = -6{,}25$ : l'aire $x(25 - x) = 150 - g(x)$ vaut au plus $150 + 6{,}25 = 156{,}25$ cm².
- **Interprétation.** Pour 160 cm², il faudrait $g(x) = -10$, plus bas que le sommet : impossible.

## Exercice 4 — Retrouver une parabole par ses racines

**Difficulté : 3/5**

On cherche la fonction polynôme du second degré $f$ qui s'annule en $-2$ et en $6$ et dont la courbe passe par le point $(0 \,; 6)$.

1. Déterminer $f(x)$ sous forme factorisée, puis développée.
2. Donner la forme canonique et le maximum de $f$.
3. Résoudre $f(x) > 0$.

**Solution**

1. **Forme factorisée.** $f$ s'annule en $-2$ et $6$, donc $f(x) = a(x + 2)(x - 6)$ avec $a \neq 0$. Avec $f(0) = 6$ :

   $$a \times 2 \times (-6) = -12\,a = 6 \qquad \text{donc} \qquad a = -0{,}5$$

   $$f(x) = -0{,}5(x + 2)(x - 6) = -0{,}5\,x^2 + 2x + 6$$

2. **Sommet.** Il est au milieu des racines, en $\alpha = 2$, et $f(2) = -0{,}5 \times 4 \times (-4) = 8$ :

   $$f(x) = -0{,}5(x - 2)^2 + 8$$

   $a < 0$ : le maximum de $f$ vaut **8**, atteint en 2.

3. **Signe.** $a = -0{,}5 < 0$ : $f(x)$ est du signe de $a$ à l'extérieur des racines, donc positif entre elles. $f(x) > 0$ sur $]-2 \,;\, 6[$.

::: demonstration

**Données.** $f$ polynôme du second degré, $f(-2) = f(6) = 0$ et $f(0) = 6$.

**On cherche.** $f(x)$ sous ses trois formes, son maximum et l'ensemble des $x$ tels que $f(x) > 0$.

**Raisonnement.** Démonstration directe : une fonction polynôme du second degré qui s'annule en deux réels distincts s'écrit $a(x - x_1)(x - x_2)$ ; un point de la courbe donne $a$.

**Étape 1.** Puisque $f$ s'annule en $-2$ et $6$, $f(x) = a(x + 2)(x - 6)$. On remplace $x$ par 0 :

$$f(0) = a \times 2 \times (-6) = -12\,a = 6 \qquad \text{donc} \qquad a = -0{,}5$$

**Étape 2.** On développe : $-0{,}5(x^2 - 4x - 12) = -0{,}5\,x^2 + 2x + 6$.

**Étape 3.** On développe la forme proposée $-0{,}5(x - 2)^2 + 8$ :

$$-0{,}5(x^2 - 4x + 4) + 8 = -0{,}5\,x^2 + 2x + 6 = f(x)$$

Comme $-0{,}5(x - 2)^2 \le 0$, on a $f(x) \le 8$, avec égalité pour $x = 2$.

**Étape 4.** Pour $-2 < x < 6$, $x + 2 > 0$ et $x - 6 < 0$, donc $(x + 2)(x - 6) < 0$ et $f(x) = -0{,}5(x + 2)(x - 6) > 0$ ; hors de $[-2 \,;\, 6]$, les deux facteurs ont le même signe et $f(x) < 0$.

**Conclusion.** $f(x) = -0{,}5(x + 2)(x - 6) = -0{,}5\,x^2 + 2x + 6 = -0{,}5(x - 2)^2 + 8$ ; son maximum vaut 8, atteint en 2 ; $f(x) > 0$ sur $]-2 \,;\, 6[$.

:::

```python run
def f(x):
    return -0.5 * (x + 2) * (x - 6)


print(f"f(-2) = {f(-2):.0f}, f(6) = {abs(f(6)):.0f}, f(0) = {f(0):.0f}, f(2) = {f(2):.0f}")
xs = [k / 10 for k in range(-40, 81)]
positifs = [x for x in xs if f(x) > 0]
print(f"f(x) > 0 de {min(positifs)} à {max(positifs)} (bornes exclues : -2 et 6)")
print("formes égales :", all(abs(f(x) - (-0.5 * x ** 2 + 2 * x + 6)) < 1e-9 for x in xs))
```

![La parabole f(x) = −0,5 (x + 2)(x − 6) pour x de −3 à 7 : racines −2 et 6, point (0 ; 6), sommet (2 ; 8)](img/poly2-racines.svg)

**Sur le graphe.**

- **Racines.** La courbe coupe l'axe des abscisses en $-2$ et $6$ : la forme factorisée se lit directement.
- **Point imposé.** Elle passe par $(0 \,; 6)$ : c'est ce point qui a fixé $a = -0{,}5$.
- **Sommet.** $(2 \,; 8)$, au milieu des racines : la forme canonique se lit aussi.
- **Interprétation.** Entre $-2$ et $6$, la courbe est au-dessus de l'axe : $f(x) > 0$.

## Exercice 5 — Combien de solutions selon un paramètre

**Difficulté : 4/5**

Pour un réel $m$, on considère l'équation $x^2 + m\,x + 9 = 0$.

1. Exprimer son discriminant $\Delta(m)$ en fonction de $m$.
2. Selon les valeurs de $m$, combien l'équation a-t-elle de solutions ?
3. Résoudre l'équation pour $m = 10$, puis pour $m = 6$.

**Solution**

1. **Discriminant.** Ici $a = 1$, $b = m$, $c = 9$ :

   $$\Delta(m) = m^2 - 4 \times 1 \times 9 = m^2 - 36$$

2. **Signe de $\Delta(m)$.** C'est lui-même un second degré en $m$, de racines $-6$ et $6$, en U :

   - si $m < -6$ ou $m > 6$, $\Delta(m) > 0$ : **deux solutions** ;
   - si $m = -6$ ou $m = 6$, $\Delta(m) = 0$ : **une solution** (racine double) ;
   - si $-6 < m < 6$, $\Delta(m) < 0$ : **aucune solution** réelle.

3. **Pour $m = 10$**, $\Delta = 100 - 36 = 64$ :

   $$x_1 = \frac{-10 - 8}{2} = -9 \qquad x_2 = \frac{-10 + 8}{2} = -1$$

   Contrôle : $-9 + (-1) = -10 = -\dfrac{b}{a}$ et $(-9) \times (-1) = 9 = \dfrac{c}{a}$ ✓. **Pour $m = 6$**, $x^2 + 6x + 9 = (x + 3)^2$ : une seule solution, $x = -3$.

::: demonstration

**Données.** L'équation $x^2 + m\,x + 9 = 0$, où $m$ est un réel.

**On cherche.** Le nombre de solutions selon $m$, puis les solutions pour $m = 10$ et $m = 6$.

**Raisonnement.** Raisonnement par disjonction de cas : le nombre de solutions dépend du signe du discriminant, lui-même trinôme du second degré en $m$.

**Étape 1.** $\Delta(m) = b^2 - 4ac = m^2 - 36 = (m - 6)(m + 6)$.

**Étape 2.** Le produit $(m - 6)(m + 6)$ est strictement positif quand les deux facteurs ont le même signe, c'est-à-dire $m < -6$ ou $m > 6$ ; nul pour $m = \pm 6$ ; strictement négatif pour $-6 < m < 6$.

**Étape 3.** Pour $m = 10$, $\Delta = 64$ et $\sqrt{\Delta} = 8$ :

$$x = \frac{-10 \pm 8}{2} \qquad \text{soit} \qquad x = -9 \ \text{ou} \ x = -1$$

**Étape 4.** Pour $m = 6$, $x^2 + 6x + 9 = (x + 3)^2$, nul si et seulement si $x = -3$.

**Conclusion.** Deux solutions si $|m| > 6$, une seule si $m = \pm 6$, aucune si $-6 < m < 6$ ; pour $m = 10$, les solutions sont $-9$ et $-1$ ; pour $m = 6$, la seule solution est $-3$.

:::

```python run
from math import sqrt
for m in (-8, -6, 0, 6, 10):
    delta = m ** 2 - 36
    if delta > 0:
        r = sqrt(delta)
        print(f"m = {m} : Δ = {delta}, deux solutions {(-m - r) / 2:.2f} et {(-m + r) / 2:.2f}")
    elif delta == 0:
        print(f"m = {m} : Δ = 0, une solution {-m / 2:.0f}")
    else:
        print(f"m = {m} : Δ = {delta}, aucune solution")
```

![La parabole Δ(m) = m² − 36 pour m de −9 à 9 : nulle en −6 et 6, de sommet (0 ; −36), négative entre −6 et 6 (zone rouge, aucune racine)](img/poly2-parametre.svg)

**Sur le graphe.**

- **Courbe.** Ce n'est pas $f$ qu'on trace, mais le discriminant en fonction du paramètre $m$.
- **Zéros.** $\Delta(m)$ s'annule en $-6$ et $6$ : ce sont les valeurs qui donnent une racine double.
- **Zone rouge.** Entre $-6$ et $6$, la courbe est sous l'axe : aucune solution réelle.
- **Interprétation.** Hors de la zone, $\Delta(m) > 0$ : l'équation a deux solutions, qui se rapprochent quand $m$ approche $\pm 6$.

## Exercice 6 — Le profil parabolique d'un carter

**Difficulté : 4/5**

**Énoncé.** Un carter de protection est découpé au laser dans une tôle. Il enjambe un convoyeur par une arche à **profil parabolique** : ouverture de 80 mm au pied, flèche (hauteur au milieu) de 32 mm. Pour programmer la découpe, on place l'origine O au pied gauche de l'arche, l'axe des abscisses sur le convoyeur, en millimètres.

![1. Le carter en tôle vu de face : une arche à profil parabolique de 80 mm d'ouverture et de 32 mm de flèche, origine O au pied gauche. 2. Une pièce transportée de 36 mm × 24 mm passe sous l'arche : à 24 mm de haut, l'arche va de x = 20 à x = 60 mm, soit 40 mm de large](img/poly2-arche.svg)

1. Déterminer la fonction polynôme du second degré $f$ qui décrit le profil : elle s'annule en 0 et en 80, et vaut 32 en 40.
2. Écrire $f(x)$ sous forme développée et sous forme canonique.
3. Le métrologue contrôle la hauteur de l'arche à 10 mm de chaque pied. Quelle valeur doit-il trouver ?
4. Le convoyeur transporte des pièces de 36 mm de large et 24 mm de haut, centrées sous l'arche. Sur quelle plage d'abscisses l'arche dépasse-t-elle 24 mm ? Les pièces passent-elles ?
5. On veut faire passer des pièces de 45 mm de large. Quelle hauteur ne doivent-elles pas dépasser ?

**Solution**

1. **Forme factorisée.** $f$ s'annule en 0 et 80, donc $f(x) = a\,x(x - 80)$ avec $a \neq 0$. On écrit $f(40) = 32$ :

   $$a \times 40 \times (40 - 80) = -1600\,a = 32$$

   $$a = \frac{32}{-1600} = -0{,}02$$

2. **Deux autres écritures.** On développe : $f(x) = -0{,}02x^2 + 1{,}6x$. Le sommet est au milieu des racines, en 40, et $f(40) = 32$ : $f(x) = -0{,}02(x - 40)^2 + 32$.

3. **Cote de contrôle.** On remplace $x$ par 10 dans la forme factorisée :

   $$f(10) = -0{,}02 \times 10 \times (-70) = 14 \text{ mm}$$

   Par symétrie autour de $x = 40$, $f(70) = 14$ mm aussi.

4. **Inéquation.** On résout $f(x) \ge 24$, soit $-0{,}02x^2 + 1{,}6x - 24 \ge 0$. On multiplie par $-50$, négatif, ce qui change le sens : $x^2 - 80x + 1200 \le 0$. Deux nombres de somme 80 et de produit 1200 : 20 et 60. Donc $20 \le x \le 60$, soit 40 mm de large à 24 mm de haut.

   La pièce, centrée, va de 22 à 58 mm : elle **passe**, avec 2 mm de jeu de chaque côté.

5. **Pièce de 45 mm.** Centrée, elle va de $40 - 22{,}5 = 17{,}5$ à $62{,}5$ mm. Sous la pièce, l'arche est la plus basse aux deux bords :

   $$f(17{,}5) = -0{,}02 \times (17{,}5 - 40)^2 + 32 = -10{,}125 + 32 = 21{,}875 \text{ mm}$$

   Les pièces de 45 mm de large doivent mesurer au plus 21,875 mm de haut.

::: demonstration

**Données.** Profil parabolique, nul en 0 et en 80, égal à 32 en 40 ; pièces centrées en $x = 40$, de largeur 36 mm et hauteur 24 mm, puis de largeur 45 mm.

**On cherche.** $f(x)$ sous ses trois formes, $f(10)$ et $f(70)$, l'ensemble où $f(x) \ge 24$, et le minimum de $f$ sur $[17{,}5 \,;\, 62{,}5]$.

**Raisonnement.** Démonstration directe : une fonction polynôme du second degré qui s'annule en deux réels distincts s'écrit $a(x - x_1)(x - x_2)$ ; on choisit ensuite la forme adaptée à chaque question.

**Étape 1, trouver $f$.**

:::: calcul Le profil f(x)
- [3] La fonction s'annule en $x_1 = 0$ et $x_2 = 80$, donc :

  $$f(x) = a(x - 0)(x - 80) = a\,x(x - 80)$$

- [4] On écrit la condition $f(40) = 32$ :

  $$a \times 40 \times (-40) = 32$$

- [4] On divise les deux membres par $-1600$ :

  $$a = \frac{32}{-1600} = -0{,}02$$

- [3] On développe la forme factorisée :

  $$f(x) = -0{,}02x^2 + 1{,}6x$$

- [4] On développe la forme canonique proposée pour la contrôler :

  $$-0{,}02(x^2 - 80x + 1600) + 32 = -0{,}02x^2 + 1{,}6x - 32 + 32$$

- [1] Les trois écritures du profil :

  $$f(x) = -0{,}02x(x - 80) = -0{,}02x^2 + 1{,}6x = -0{,}02(x - 40)^2 + 32$$

::::

**Étape 2, cotes de contrôle.** Avec la forme factorisée :

$$f(10) = -0{,}02 \times 10 \times (-70) = 14$$

Avec la même forme en 70 :

$$f(70) = -0{,}02 \times 70 \times (-10) = 14$$

**Étape 3, passage des pièces de 36 mm.**

:::: calcul Résolution de f(x) ≥ 24
- [3] On retire 24 aux deux membres de $f(x) \ge 24$ :

  $$-0{,}02x^2 + 1{,}6x - 24 \ge 0$$

- [4] On multiplie les deux membres par $-50$, nombre négatif : le sens de l'inégalité change.

  $$x^2 - 80x + 1200 \le 0$$

- [3] Discriminant de $x^2 - 80x + 1200$ :

  $$\Delta = 80^2 - 4 \times 1200 = 6400 - 4800 = 1600$$

- [4] Avec $\sqrt{\Delta} = 40$, les racines sont :

  $$x_1 = \frac{80 - 40}{2} = 20 \qquad x_2 = \frac{80 + 40}{2} = 60$$

- [4] Contrôle : $20 + 60 = 80$ et $20 \times 60 = 1200$. Le coefficient de $x^2$ est $1 > 0$, donc le polynôme est négatif ou nul entre ses racines.
- [1] L'inéquation $f(x) \ge 24$ a pour solutions :

  $$20 \le x \le 60$$

::::

La pièce de 36 mm, centrée, occupe $[22 \,;\, 58]$, inclus dans $[20 \,;\, 60]$ : en tout point sous la pièce, l'arche dépasse 24 mm.

**Étape 4, pièces de 45 mm.** La forme canonique $f(x) = -0{,}02(x - 40)^2 + 32$, avec $-0{,}02 < 0$, montre que $f$ est croissante sur $[0 \,;\, 40]$ et décroissante sur $[40 \,;\, 80]$. Sur $[17{,}5 \,;\, 62{,}5]$, son minimum est donc atteint aux bords, symétriques :

$$f(17{,}5) = -0{,}02 \times (-22{,}5)^2 + 32 = -10{,}125 + 32 = 21{,}875$$

**Conclusion.** Le profil est $f(x) = -0{,}02x^2 + 1{,}6x = -0{,}02(x - 40)^2 + 32$. La cote de contrôle à 10 mm de chaque pied est 14 mm. L'arche dépasse 24 mm sur $[20 \,;\, 60]$, donc les pièces de 36 mm passent. Les pièces de 45 mm doivent mesurer au plus 21,875 mm de haut.

:::

```python run
def profile(x):
    return -0.02 * x * (x - 80)


def fr(value):
    return f"{round(value, 3):g}".replace(".", ",")


print("f(40) =", fr(profile(40)), "mm ; f(10) =", fr(profile(10)), "mm ; f(70) =", fr(profile(70)), "mm")
grid = [k / 10 for k in range(0, 801)]
above = [x for x in grid if profile(x) >= 24 - 1e-9]
print("f(x) ≥ 24 de", fr(min(above)), "à", fr(max(above)), "mm, largeur", fr(max(above) - min(above)), "mm")
left, right = 40 - 45 / 2, 40 + 45 / 2
lowest = min(profile(x) for x in grid if left <= x <= right)
print("pièce de 45 mm : hauteur au plus", fr(lowest), "mm")
```

![Graphe de f(x) = −0,02x² + 1,6x pour x de 0 à 80 mm : sommet S(40 ; 32), points de contrôle (10 ; 14) et (70 ; 14), droite y = 24 coupée en (20 ; 24) et (60 ; 24) avec l'arc vert au-dessus, et le palier orange à 21,875 mm entre 17,5 et 62,5 mm pour une pièce de 45 mm](img/poly2-graphe-ex3.svg)

**Sur le graphe.**

- **Sommet violet.** $S(40 \,;\, 32)$, la flèche de 32 mm, lue sur la forme canonique.
- **Points bleus.** $(10 \,;\, 14)$ et $(70 \,;\, 14)$, symétriques par rapport à l'axe $x = 40$ : les deux cotes de contrôle.
- **Arc vert.** Au-dessus de $y = 24$ entre 20 et 60 : $f(20) = -0{,}02 \times 20 \times (-60) = 24$.
- **Palier orange.** À $f(17{,}5) = f(62{,}5) = 21{,}875$ mm, la hauteur permise pour une pièce de 45 mm.
- **Interprétation.** Plus la pièce est large, plus ses bords s'approchent des pieds de l'arche, où le profil descend.

**Décision : les pièces de 36 mm × 24 mm passent avec 2 mm de jeu de chaque côté. Pour des pièces de 45 mm de large, le bureau des méthodes limite la hauteur à 21,8 mm, valeur arrondie par défaut de 21,875 mm.**

## Exercice 7 — Une pièce de rebut éjectée sous un carter (exercice pivot : sécurité d'un poste)

**Difficulté : 5/5**

Sur un poste de contrôle, un vérin éjecte verticalement vers le haut chaque pièce de rebut. La pièce quitte le vérin à 1 m du sol avec une vitesse de 4 m/s. Un carter de protection horizontal est placé au-dessus, son dessous à 1,6 m du sol.

On néglige l'air, on prend $g \approx 10$ m/s², et on oriente l'axe $z$ vers le haut, avec l'origine au sol.

![Poste d'éjection vu de face : un vérin vertical éjecte une pièce de rebut vers le haut à 4 m/s depuis 1 m au-dessus du sol ; le dessous du carter de protection est à 1,6 m du sol ; axe z vertical vers le haut, origine au sol](img/poly2-ejection.svg)

1. Montrer que, sans carter, l'altitude de la pièce serait $z(t) = 1 + 4t - 5t^2$ (en m, $t$ en s).
2. Sans carter, quelle hauteur maximale la pièce atteindrait-elle, et quand retomberait-elle au sol ?
3. La pièce touche-t-elle le carter ? Si oui, à quel instant ?
4. Jusqu'à quelle vitesse d'éjection $v_0$ la pièce ne touche-t-elle jamais le carter ?

**Rappel.** En chute libre, la seule action est le poids : sur un axe vertical orienté vers le haut, l'accélération vaut $a = -g$, et la position d'un mouvement rectiligne uniformément accéléré est $z = z_0 + v_0\,t + \dfrac{1}{2}\,a\,t^2$ (voir le cours [Mouvement rectiligne uniformément accéléré et chute libre](../../physique/fil-2-mouvement/mrua-chute-libre.md), physique de première).

**Solution**

1. **Mettre en équation.** $z_0 = 1$, $v_0 = 4$ et $a = -g \approx -10$ :

   $$z(t) = 1 + 4t + \frac{1}{2} \times (-10)\,t^2 = 1 + 4t - 5t^2$$

2. **Sommet et racine.** $a = -5 < 0$ : la parabole a un maximum en

   $$t = -\frac{4}{2 \times (-5)} = 0{,}4 \text{ s} \qquad z(0{,}4) = 1 + 1{,}6 - 0{,}8 = 1{,}8 \text{ m}$$

   Retour au sol : $z(t) = 0 \iff 5t^2 - 4t - 1 = 0$, de discriminant $16 + 20 = 36$ :

   $$t = \frac{4 + 6}{10} = 1 \text{ s}$$

   (l'autre racine, $-0{,}2$, est négative et ne convient pas).

3. **Le carter est à 1,6 m.** La hauteur maximale, 1,8 m, dépasse 1,6 m : **la pièce touche le carter**. On résout $z(t) = 1{,}6$ :

   $$1 + 4t - 5t^2 = 1{,}6 \iff 5t^2 - 4t + 0{,}6 = 0$$

   $$\Delta = 16 - 12 = 4 \qquad t_1 = \frac{4 - 2}{10} = 0{,}2 \qquad t_2 = \frac{4 + 2}{10} = 0{,}6$$

   La pièce atteint le carter au premier instant, **$t = 0{,}2$ s**, puis s'y arrête.

4. **Hauteur maximale en fonction de $v_0$.** Avec $z(t) = 1 + v_0\,t - 5t^2$, le sommet est en $t = \dfrac{v_0}{10}$ :

   $$z_{\max} = 1 + v_0 \times \frac{v_0}{10} - 5 \times \frac{v_0^2}{100} = 1 + \frac{v_0^2}{20}$$

   La pièce ne touche pas le carter si $z_{\max} < 1{,}6$, soit $v_0^2 < 12$ :

   $$v_0 < \sqrt{12} \approx 3{,}46 \text{ m/s}$$

::: demonstration

**Données.** Départ à $z_0 = 1$ m avec $v_0 = 4$ m/s vers le haut ; chute libre, $g \approx 10$ m/s² ; dessous du carter à 1,6 m.

**On cherche.** $z(t)$, la hauteur maximale et la date de retour au sol sans carter, la date du contact avec le carter, et la plus grande vitesse d'éjection sans contact.

**Raisonnement.** Démonstration directe : la loi du mouvement donne un polynôme du second degré en $t$ ; son sommet donne la hauteur maximale ; ses racines donnent les instants où il atteint une altitude donnée.

**Étape 1.** Le mouvement est rectiligne uniformément accéléré d'accélération $a = -g \approx -10$ :

$$z(t) = z_0 + v_0\,t + \frac{1}{2}\,a\,t^2 = 1 + 4t - 5t^2$$

**Étape 2.** On développe la forme canonique proposée :

$$-5(t - 0{,}4)^2 + 1{,}8 = -5t^2 + 4t - 0{,}8 + 1{,}8 = z(t)$$

donc $z(t) \le 1{,}8$, avec égalité pour $t = 0{,}4$. L'équation $z(t) = 0$ s'écrit, en changeant les signes :

$$5t^2 - 4t - 1 = 0$$

Or $5(t - 1)(t + 0{,}2) = 5t^2 - 4t - 1$ : les racines sont 1 et $-0{,}2$ ; comme $t \ge 0$, $t = 1$.

**Étape 3.** On retranche 1,6 aux deux membres de $z(t) = 1{,}6$ et on change les signes :

$$5t^2 - 4t + 0{,}6 = 0$$

Or $5(t - 0{,}2)(t - 0{,}6) = 5t^2 - 4t + 0{,}6$ : les racines sont 0,2 et 0,6. La fonction $z$ est croissante sur $[0 \,;\, 0{,}4]$ : la première date où la pièce atteint 1,6 m est $t = 0{,}2$ s.

**Étape 4.** Pour une vitesse $v_0 > 0$ quelconque, on écrit la forme canonique :

$$1 + v_0\,t - 5t^2 = -5\left(t - \frac{v_0}{10}\right)^2 + 1 + \frac{v_0^2}{20}$$

La hauteur maximale vaut $1 + \dfrac{v_0^2}{20}$ ; elle reste sous 1,6 m si et seulement si $v_0^2 < 12$, c'est-à-dire $v_0 < \sqrt{12}$ car $v_0 > 0$.

**Conclusion.** $z(t) = 1 + 4t - 5t^2$ ; sans carter, la pièce monterait à 1,8 m en 0,4 s et retomberait au sol en 1 s ; elle touche donc le carter, à $t = 0{,}2$ s ; elle ne le toucherait jamais pour une vitesse d'éjection inférieure à $\sqrt{12} \approx 3{,}46$ m/s.

:::

```python run
from math import sqrt


def altitude(t, v0=4):
    return 1 + v0 * t - 5 * t ** 2


print(f"sommet : z(0,4) = {altitude(0.4):.2f} m ; retour au sol : z(1) = {altitude(1):.2f} m")
dates = [k / 1000 for k in range(0, 1001)]
contact = next(t for t in dates if altitude(t) >= 1.6 - 1e-9)
print(f"première date à 1,6 m : t = {contact:.3f} s")
v_limite = sqrt(12)
print(f"vitesse limite : {v_limite:.2f} m/s, hauteur atteinte {1 + v_limite ** 2 / 20:.2f} m")
```

![La parabole z(t) = 1 + 4 t − 5 t² de la trajectoire sans carter : départ (0 ; 1), sommet (0,4 ; 1,8), ligne du carter à 1,6 m coupée en t = 0,2 et t = 0,6 s, retour au sol (1 ; 0)](img/poly2-ejection-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La trajectoire qu'aurait la pièce sans carter : elle monte, ralentit, s'arrête au sommet (0,4 ; 1,8), puis retombe.
- **Ligne orange.** Le dessous du carter, à 1,6 m, coupe la courbe en $t = 0{,}2$ s et $t = 0{,}6$ s.
- **Zone rouge.** Entre ces deux dates, la pièce serait au-dessus de 1,6 m : en réalité, elle touche le carter dès $t = 0{,}2$ s.
- **Interprétation.** Pour que le sommet reste sous la ligne orange, il faut abaisser la vitesse sous 3,46 m/s : ou bien garder le carter.

**Un second degré décide d'une mise en sécurité : le sommet donne la hauteur atteinte, les racines donnent les instants.**

# Ce qu'il faut retenir

- Le premier degré a une racine et change de signe en elle :
  - $\boldsymbol{ax + b = 0 \iff x = -\dfrac{b}{a}}$
- Trois écritures d'une même fonction polynôme du second degré :
  - $\boldsymbol{f(x) = ax^2 + bx + c}$
  - $\boldsymbol{f(x) = a(x - \alpha)^2 + \beta}$
  - $\boldsymbol{f(x) = a(x - x_1)(x - x_2)}$
- Le sommet est donné par la forme canonique :
  - $\boldsymbol{\alpha = -\dfrac{b}{2a}}$
  - $\boldsymbol{\beta = f(\alpha)}$
- Le discriminant donne le nombre de racines et leurs valeurs :
  - $\boldsymbol{\Delta = b^2 - 4ac}$
  - $\boldsymbol{x_{1,2} = \dfrac{-b \pm \sqrt{\Delta}}{2a}}$
- La somme et le produit des racines se lisent sur les coefficients :
  - $\boldsymbol{x_1 + x_2 = -\dfrac{b}{a}}$
  - $\boldsymbol{x_1 x_2 = \dfrac{c}{a}}$
- Le signe : celui de $a$, sauf entre les racines.
- Image mentale : une seule parabole, trois étiquettes ; la bonne écriture est celle qui répond à la question.
- En GMP : trajectoire d'un jet, profil parabolique d'une pièce, cote de contrôle, plage de passage.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le signe de $ax + b$ | racine $-\frac{b}{a}$, signe de $a$ après la racine | Ce que la notion représente |
| Trouver le sommet | forme canonique, $\alpha = -\frac{b}{2a}$, $\beta = f(\alpha)$ | Exemple travaillé, étape 2 |
| Résoudre $ax^2 + bx + c = 0$ | $\Delta = b^2 - 4ac$, $x = \frac{-b \pm \sqrt{\Delta}}{2a}$ | Les formules |
| Factoriser vite | racine évidente, puis produit $\frac{c}{a}$ | Exercice 2 |
| Contrôler des racines | $x_1 + x_2 = -\frac{b}{a}$, $x_1 x_2 = \frac{c}{a}$ | Exemple travaillé, étape 4 |
| Trouver deux nombres de somme et produit donnés | racines de $x^2 - s\,x + p$ | Exercice 3 |
| Trouver $f$ connaissant ses racines | $f(x) = a(x - x_1)(x - x_2)$, puis un point pour $a$ | Exercices 4 et 6 |
| Compter les solutions selon un paramètre | signe de $\Delta(m)$ | Exercice 5 |
| Trouver une hauteur maximale | forme canonique, sommet | Exercice 7 |
| Résoudre une inéquation | tout d'un côté, racines, signe de $a$ sauf entre les racines | Exercices 1, 4 et 6 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer la forme canonique d'un polynôme de degré 2](https://youtu.be/OQHf-hX9JhM)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Représenter graphiquement un polynôme de degré 2](https://youtu.be/KK76UohzUW4)
- [YouTube — forme canonique d'un polynôme du second degré, première](https://www.youtube.com/results?search_query=forme+canonique+second+degr%C3%A9+premi%C3%A8re)
- [YouTube — discriminant et racines, première](https://www.youtube.com/results?search_query=discriminant+racines+second+degr%C3%A9+premi%C3%A8re)
- [YouTube — somme et produit des racines](https://www.youtube.com/results?search_query=somme+et+produit+des+racines+second+degr%C3%A9)
- [YouTube — signe d'un trinôme et inéquations](https://www.youtube.com/results?search_query=signe+trin%C3%B4me+in%C3%A9quation+second+degr%C3%A9)
- [Bibm@th — cours et démonstrations de lycée](https://web.archive.org/web/20260809003037/https://www.bibmath.net/index.php)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
