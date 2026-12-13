---
titre: Dérivées et différentielles (F111)
niveau: avance
classe: BAC+1
filiere: [BUT, prépa, licence]
tags: [but-gmp, F111, différentielle, développement limité, fonctions réciproques, hyperboliques, incertitude]
ordre: 8
resume: Près d'un point, toute courbe ressemble à sa tangente. La différentielle dy = f′(x) dx en tire la propagation des incertitudes ; le développement limité ajoute la courbure. Avec la dérivée des composées, arcsin, arctan, cosh et sinh, c'est la fiche F111.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Fiche PPN : F111 (S1)** · **Vient de** : [dérivation](derivation-vitesse.md), [exponentielle et logarithme](exponentielle-logarithme.md) · **Sert à** : [formule de Taylor](formule-taylor.md), [calcul intégral (F211)](calcul-integral.md), [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md), [équations différentielles](equations-differentielles.md), [statistiques descriptives](../fil-4-statistiques/statistiques-descriptives.md) (fil 4, incertitudes)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.03 « Mathématiques appliquées et outils scientifiques » (fonctions, dérivées) ; repère : fiche F111 (dérivées et différentielles : dérivée d'une composée, fonctions réciproques arcsin, arccos, arctan, fonctions hyperboliques, différentielle, développements limités, calcul d'incertitudes) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021 ; Programmes de mathématiques des classes préparatoires scientifiques de première année (BO spécial n° 1 du 11 février 2021) · MPSI et MP2I, chapitre « Fonctions d'une variable réelle : limites et continuité, dérivabilité, convexité » ; Licence Mathématiques, fiche nationale RNCP40113 (France compétences) · bloc BC06 « Manipuler les concepts fondamentaux des mathématiques »

# Ce que la notion représente

## Zoomer sur une courbe : elle devient droite

<!-- zone-niveau linearisation-tangente : Première → BAC+1 -->
::: niveau Première
Zoomons sur le point $A(a \,; f(a))$ de la courbe d'une fonction $f$ dérivable en $a$. À chaque zoom, la courbe paraît plus droite ; au bout de quelques zooms, elle se confond avec la **tangente** en $A$, la droite de coefficient directeur $f'(a)$ :

$$y = f(a) + f'(a)\,(x - a)$$

Près de $a$, on remplace $f$ par cette fonction affine : c'est l'**approximation affine** de $f$ en $a$.
:::

::: niveau Terminale
Zoomons sur le point d'abscisse $a$ de la courbe d'une fonction $f$ dérivable : elle paraît de moins en moins courbée et finit par se confondre avec sa **tangente** $y = f(a) + f'(a)\,(x - a)$. Avec $x = a + h$ et $h$ proche de 0 :

$$f(a + h) \approx f(a) + f'(a)\,h$$

Près d'un point, une fonction dérivable se comporte comme une fonction affine : on la **linéarise**.
:::

::: niveau BAC+1
Prenez n'importe quelle courbe lisse et zoomez sur un de ses points, comme avec une loupe de plus en plus forte. À chaque grossissement, la courbe paraît moins courbée ; au bout de quelques zooms, on ne la distingue plus de sa **tangente**.

C'est l'idée centrale de la fiche F111 : **près d'un point, toute fonction dérivable se comporte comme une fonction affine**. On dit qu'on la **linéarise**.
:::

C'est ce que fait sans le dire tout métrologue : un comparateur, une jauge de contrainte, un capteur inductif donnent une sortie proportionnelle à un petit déplacement, parce que, sur une petite plage, leur loi physique est presque droite.

::: facile
On regarde une courbe avec une loupe.
On zoome de plus en plus sur 1 point.
La courbe ressemble de plus en plus à une droite.
Cette droite est la **tangente**.
Près du point, on remplace la courbe par la tangente.
:::

## La différentielle : petite cause, petit effet

<!-- zone-niveau differentielle-incertitude : Première → BAC+1 -->
::: niveau Première
Un rayon est mesuré à $R = 25{,}0$ mm, à $0{,}1$ mm près. De combien cette erreur fausse-t-elle l'aire $A(R) = \pi R^2$ ? Avec l'approximation affine, $A'(R) = 2\pi R$ et $h = 0{,}1$ :

$$A(25{,}1) - A(25) \approx A'(25) \times 0{,}1 = 5\pi \approx 15{,}7 \text{ mm}^2$$

Le calcul exact donne environ 15,74 mm². **Plus le nombre dérivé est grand, plus l'erreur est amplifiée.** En BAC+1, le produit $f'(x)\,\mathrm{d}x$ s'appelle la **différentielle**.
:::

::: niveau Terminale
Si $x$ est connu à $\mathrm{d}x$ près, l'erreur sur $y = f(x)$ se lit sur la tangente : une avance de $\mathrm{d}x$ la fait monter de

$$\mathrm{d}y = f'(x)\,\mathrm{d}x$$

C'est la **différentielle** (programme du supérieur). Elle diffère un peu de la variation réelle $\Delta y$ : pour l'aire $A = \pi R^2$, avec $R = 25$ mm et $\mathrm{d}R = 0{,}1$ mm, $\mathrm{d}A \approx 15{,}71$ mm² et $\Delta A \approx 15{,}74$ mm². **Plus la pente est forte, plus l'incertitude est amplifiée.**
:::

::: niveau BAC+1
Si une grandeur $x$ est connue à $\mathrm{d}x$ près (l'incertitude du micromètre), de combien est faussée une grandeur calculée $y = f(x)$ ? Sur la tangente, une avance de $\mathrm{d}x$ fait monter de

$$\mathrm{d}y = f'(x)\,\mathrm{d}x$$

C'est la **différentielle**. Elle n'est pas exactement la variation réelle $\Delta y$ de la courbe, mais l'écart est minuscule quand $\mathrm{d}x$ est petit, ce qui est toujours le cas d'une incertitude de mesure. **Plus la pente est forte, plus l'incertitude est amplifiée.**

:::

::: facile
On mesure une longueur $x$ avec une petite erreur $\mathrm{d}x$.
On calcule une autre grandeur $y$ avec cette mesure.
L'erreur sur $y$ vaut environ $f'(x)\,\mathrm{d}x$.
Cette petite erreur s'appelle la **différentielle**.
Si la pente est forte, l'erreur grandit beaucoup.
:::

## Aller plus loin que la tangente : le développement limité

<!-- zone-niveau developpement-limite : Première → BAC+1 -->
::: niveau Première
Parfois, une approximation affine ne suffit pas. Pour un réel $x$ proche de 0 (en radians), le cosinus de $x$ est proche de 1, mais remplacer $\cos x$ par 1 (une fonction affine, ici constante) reste grossier. Une expression du second degré fait beaucoup mieux :

$$\cos x \approx 1 - \frac{x^2}{2}$$

En $x = 0{,}5$, la calculatrice donne $\cos 0{,}5 \approx 0{,}8776$, contre $0{,}875$ pour $1 - \frac{x^2}{2}$ et $1$ pour l'approximation grossière : l'écart passe d'environ $0{,}12$ à environ $0{,}003$. En BAC+1, ce polynôme s'appelle un **développement limité**.
:::

::: niveau Terminale
Quand la tangente ne suffit plus, on tient compte de la **convexité**. Près de 0, la fonction cosinus est concave : sa courbe passe sous sa tangente $y = 1$. Cette parabole, concave elle aussi, épouse la **courbure** :

$$y = 1 - \frac{x^2}{2}$$

En $x = 0{,}5$, elle vaut $0{,}875$, pour $\cos 0{,}5 \approx 0{,}8776$. Remplacer une fonction par un polynôme près d'un point, c'est le **développement limité** (programme du supérieur).
:::

::: niveau BAC+1
Quand la tangente ne suffit plus (un angle qui n'est pas si petit, une précision exigeante), on ajoute un terme qui épouse la **courbure** : on remplace la courbe par une parabole qui la colle encore mieux. C'est le **développement limité** : une fonction compliquée remplacée, près d'un point, par un polynôme simple.
:::

::: facile
Parfois, la tangente est trop simple.
On utilise alors une parabole.
La parabole suit aussi la **courbure** de la courbe.
On remplace une fonction difficile par une fonction simple.
C'est le **développement limité**.
:::

## De nouvelles fonctions à dériver

La fiche ajoute la dérivée d'une **fonction composée** (une fonction d'une fonction, comme $\cosh(3x)$), les fonctions **réciproques** des fonctions trigonométriques ($\arcsin$, $\arctan$ : retrouver un angle à partir d'un sinus ou d'une pente) et les fonctions **hyperboliques** ($\cosh$, $\sinh$), qui décrivent la forme d'un câble suspendu.

```mermaid
flowchart TB
    C["Courbe f<br/>près de a"] --> T["Tangente :<br/>f(a) + f′(a) h"]
    T --> D["Différentielle :<br/>dy = f′(x) dx"]
    D --> I["Propagation<br/>des incertitudes"]
    T --> P["+ courbure :<br/>développement limité"]
    P --> A["Approximations :<br/>sin h ≈ h, √(1+h) ≈ 1 + h/2"]
```

> **À retenir** : près d'un point, une courbe se confond avec sa tangente. La différentielle $\mathrm{d}y = f'(x)\,\mathrm{d}x$ dit combien une petite erreur sur $x$ se répercute sur $y$ : **la dérivée est le coefficient d'amplification de l'incertitude**.

::: facile
Ce cours dérive aussi de nouvelles fonctions.
Une **fonction composée** est une fonction dans une autre fonction.
Les fonctions $\arcsin$ et $\arctan$ retrouvent un angle.
Les fonctions $\cosh$ et $\sinh$ décrivent un câble qui pend.
:::

# Les formules

## Dérivée d'une fonction composée

Si $y = f(u)$ avec $u$ elle-même fonction de $x$ :

$$\big(f(u(x))\big)' = u'(x) \times f'\big(u(x)\big)$$

On dérive « l'extérieur » en gardant l'intérieur, puis on multiplie par la dérivée de l'intérieur. Exemples :

$$\left(e^{-3t}\right)' = -3\,e^{-3t}$$

$$\big(\sin(\omega t)\big)' = \omega \cos(\omega t)$$

$$\left(\sqrt{1 + x^2}\right)' = \frac{2x}{2\sqrt{1 + x^2}} = \frac{x}{\sqrt{1 + x^2}}$$

## La différentielle et l'incertitude

$$\mathrm{d}y = f'(x)\,\mathrm{d}x$$

Pour une puissance $y = k\,x^n$, on divise par $y$ et on obtient l'incertitude **relative** :

$$\frac{\mathrm{d}y}{y} = n\,\frac{\mathrm{d}x}{x}$$

Un carré double l'incertitude relative, un cube la triple.

**Ce que cela représente.**

- **Données.** Premier dessin : on avance de $\mathrm{d}x$ sur la courbe ; deuxième dessin : un disque d'aire $A = \pi R^2$.
- **Méthode.** La tangente monte de $\mathrm{d}y = f'(x)\,\mathrm{d}x$, la courbe de $\Delta y$ ; pour le disque, $A'(R) = 2\pi R$.
- **Résultat.** $\Delta y \approx \mathrm{d}y$, et pour le disque $\mathrm{d}A = 2\pi R\,\mathrm{d}R$.
- **Interprétation.** L'écart entre $\Delta y$ et $\mathrm{d}y$ (la petite flèche violette) disparaît beaucoup plus vite que $\mathrm{d}x$. $\mathrm{d}A$ est l'aire d'un **anneau** d'épaisseur $\mathrm{d}R$, déroulé en une bande de longueur $2\pi R$.

![Sur une courbe, à partir du point (x ; f(x)), une avance dx fait monter la tangente de dy = f′(x) dx et la courbe de Δy ; l'écart entre les deux est très petit devant dx](img/diff-dy.svg)

![Un disque de rayon R entouré d'un anneau d'épaisseur dR ; l'anneau déroulé est une bande de longueur 2πR et de largeur dR, d'aire dA = 2πR dR](img/diff-anneau.svg)

## Le développement limité

Au voisinage de $a$, à l'ordre 1 (la tangente), puis à l'ordre 2 (on ajoute la courbure) :

$$f(a + h) \approx f(a) + f'(a)\,h$$

$$f(a + h) \approx f(a) + f'(a)\,h + \frac{f''(a)}{2}\,h^2$$

Les développements à connaître, au voisinage de 0 :

$$e^h \approx 1 + h + \frac{h^2}{2} \qquad \sin h \approx h - \frac{h^3}{6} \qquad \cos h \approx 1 - \frac{h^2}{2}$$

$$\sqrt{1 + h} \approx 1 + \frac{h}{2} - \frac{h^2}{8} \qquad \ln(1 + h) \approx h - \frac{h^2}{2}$$

**Ce que cela représente.**

- **Données.** La courbe de $\cos x$, la droite $y = 1$ (ordre 1) et la parabole $y = 1 - x^2/2$ (ordre 2).
- **Méthode.** On compare en $x = 0{,}5$ : $\cos 0{,}5 \approx 0{,}8776$ et $1 - 0{,}5^2/2 = 0{,}875$.
- **Résultat.** L'écart vaut $0{,}8776 - 0{,}875 \approx 0{,}003$.
- **Interprétation.** La tangente horizontale n'est bonne que tout près de 0 ; la parabole colle à la courbe jusqu'à $x \approx \pm 0{,}8$.

![La courbe cos x entre −2 et 2, sa tangente y = 1 en 0 (ordre 1) et la parabole 1 − x²/2 (ordre 2) qui la suit de près jusqu'à environ ±0,8 ; à x = 0,5 : 0,8776 contre 0,875](img/diff-dl.svg)

## Fonctions réciproques et hyperboliques

$\arcsin x$ est l'angle de $\left[-\frac{\pi}{2} \,; \frac{\pi}{2}\right]$ dont le sinus vaut $x$ ; $\arctan x$ est l'angle de $\left]-\frac{\pi}{2} \,; \frac{\pi}{2}\right[$ dont la tangente vaut $x$.

$$(\arcsin x)' = \frac{1}{\sqrt{1 - x^2}} \quad (-1 < x < 1) \qquad (\arctan x)' = \frac{1}{1 + x^2}$$

Les fonctions hyperboliques sont construites avec l'exponentielle :

$$\cosh x = \frac{e^x + e^{-x}}{2} \qquad \sinh x = \frac{e^x - e^{-x}}{2}$$

$$(\cosh x)' = \sinh x \qquad (\sinh x)' = \cosh x \qquad \cosh^2 x - \sinh^2 x = 1$$

**Ce que cela représente.**

- **Données.** Panneau 1 : la courbe de $\arctan$. Panneau 2 : $\cosh x$, $\sinh x$, $e^x$ et $e^{-x}$.
- **Méthode.** On lit la pente de $\arctan$ en 0 avec $(\arctan x)' = 1/(1 + x^2)$, et on prend la moyenne de $e^x$ et $e^{-x}$.
- **Résultat.** $(\arctan)'(0) = 1$, $\arctan x \to \pi/2$ quand $x \to +\infty$, et $\cosh 0 = (1 + 1)/2 = 1$.
- **Interprétation.** Une pente très forte donne un angle proche de 90° ; $\cosh$ a la forme d'une **chaînette**, la courbe d'un câble pendu entre deux points.

![1. La courbe arctan x qui part de −π/2, passe par 0 avec une pente 1 et tend vers π/2. 2. cosh x, moyenne de eˣ et e⁻ˣ, en forme de chaînette, et sinh x qui passe par l'origine](img/diff-arc-ch.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\mathrm{d}x$ | petite variation, incertitude de mesure | ±0,05 mm au pied à coulisse |
| $\mathrm{d}y$ | variation de $y$ lue sur la tangente | incertitude sur un volume calculé |
| $\frac{\mathrm{d}y}{y}$ | incertitude relative | 0,42 % sur une masse |
| $h$ | petit écart au point de référence | petit angle d'une règle sinus |
| $\cosh$, $\sinh$ | cosinus, sinus hyperboliques | câble de levage, ligne suspendue |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dérivation :<br/>pente de la tangente"] --> F["Différentielle,<br/>développement (F111)"]
    E["Exponentielle"] --> F
    F --> TY["Formule de Taylor :<br/>ordre n + reste"]
    F --> C["Calcul intégral<br/>(F211)"]
    F --> P["Plusieurs variables (F311) :<br/>dV = ∂V/∂D dD + ∂V/∂L dL"]
    F --> Q["Équations différentielles :<br/>linéariser sin θ ≈ θ"]
    F --> M["Métrologie :<br/>budget d'incertitude (fil 4)"]
```

Au lycée, la [dérivée](derivation-vitesse.md) servait à étudier des variations. Ici, elle devient un **outil de mesure** : la pente dit combien d'erreur sur $x$ atterrit sur $y$.

Quand la grandeur dépend de plusieurs cotes (un volume dépend de $D$ et de $L$), on additionne une différentielle par cote : c'est l'exercice 3, et c'est la porte des [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md), où l'on combine les incertitudes en somme quadratique.

Le développement limité sert aussi dans les [équations différentielles](equations-differentielles.md) : remplacer $\sin\theta$ par $\theta$ pour un petit angle rend linéaire l'équation d'un pendule ou d'un bras oscillant.

# Exemple travaillé

**Incertitude sur l'aire d'une face.** Le rayon d'une face circulaire est mesuré à $R = 25{,}0 \pm 0{,}1$ mm. On calcule son aire $A = \pi R^2$. Quelle est l'incertitude sur $A$ ?

**Étape 1, l'aire.**

$$A = \pi \times 25{,}0^2 \approx 1\,963{,}5 \text{ mm}^2$$

**Étape 2, la différentielle.** $A'(R) = 2\pi R$, donc

$$\mathrm{d}A = 2\pi R\,\mathrm{d}R = 2\pi \times 25{,}0 \times 0{,}1 \approx 15{,}7 \text{ mm}^2$$

**Étape 3, en relatif.** C'est un carré, donc l'incertitude relative double :

$$\frac{\mathrm{d}A}{A} = 2\,\frac{\mathrm{d}R}{R} = 2 \times \frac{0{,}1}{25{,}0} = 0{,}8\,\%$$

**Étape 4, comparer avec le calcul exact.** Si $R$ passe vraiment à 25,1 mm :

$$\Delta A = \pi\,(25{,}1^2 - 25{,}0^2) = \pi \times 5{,}01 \approx 15{,}74 \text{ mm}^2$$

La différentielle (15,71) ne se trompe que de $\pi \times 0{,}1^2 \approx 0{,}03$ mm², le petit coin $(\mathrm{d}R)^2$ négligé.

![1. L'aire A(R) = πR² autour de R = 25 mm et sa tangente de pente 2π × 25 ≈ 157 mm²/mm. 2. De R = 25 à 25,1 : une seule flèche, en R = 25,1, monte de 15,7 mm² ; à cette échelle, courbe et tangente se confondent. 3. Zoom en R = 25,1 : la tangente est à 1979,20 (dA ≈ 15,71), la courbe à 1979,23 (ΔA ≈ 15,74) ; l'écart est de 0,03 mm²](img/diff-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Autour de 25 mm, la parabole $\pi R^2$ et sa tangente, de pente $2\pi \times 25 \approx 157$ mm² par mm, sont indiscernables.
- **Panneau 2.** La flèche verticale, placée exactement en $R = 25{,}1$, monte de 15,7 mm² ; courbe et tangente restent confondues.
- **Panneau 3.** Le zoom montre l'écart : tangente à $1\,963{,}495 + 15{,}708 \approx 1\,979{,}20$ mm², courbe à $\pi \times 25{,}1^2 \approx 1\,979{,}23$ mm².
- **Interprétation.** 0,03 mm² de différence : pour une incertitude de mesure, la différentielle suffit toujours.

# Pièges classiques

> **Piège classique** : utiliser l'approximation loin du point. $f(a + h) \approx f(a) + f'(a)\,h$ n'est valable que pour $h$ **petit** devant l'échelle où la courbe tourne. Pour $\sin\theta \approx \theta$, l'erreur est de 0,02 % à 2°, de 0,13 % à 5°, de 0,5 % à 10°. Toujours chiffrer l'erreur avant d'approximer.

> **Piège n°2** : oublier la dérivée intérieure d'une composée. $\left(\cosh(3x)\right)' = 3\sinh(3x)$, pas $\sinh(3x)$ ; $\left(e^{-t/\tau}\right)' = -\frac{1}{\tau}\,e^{-t/\tau}$. Le réflexe : « dérivée de l'extérieur, fois dérivée de l'intérieur ».

> **Piège n°3** : dériver $\cosh$ comme $\cos$. $(\cosh x)' = \sinh x$ et $(\sinh x)' = \cosh x$, **sans** signe moins. Et $\cosh^2 - \sinh^2 = 1$ (signe moins), alors que $\cos^2 + \sin^2 = 1$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dérivées de la fiche

Dériver $f(x) = \arcsin(2x)$, $g(x) = \cosh(3x)$ et $h(x) = \ln(\cosh x)$. Donner l'équation de la tangente à $h$ en $x = 1$.

**Solution**

1. **Composées : extérieur, fois intérieur.**

   $$f'(x) = \frac{2}{\sqrt{1 - 4x^2}} \quad \left(-\tfrac{1}{2} < x < \tfrac{1}{2}\right)$$

   $$g'(x) = 3\sinh(3x)$$

   $$h'(x) = \frac{\sinh x}{\cosh x} = \tanh x$$

2. **Tangente en 1.** $h(1) = \ln(\cosh 1) \approx 0{,}434$ et $h'(1) = \tanh 1 \approx 0{,}762$ :

   $$y \approx 0{,}762\,(x - 1) + 0{,}434$$

::: demonstration

**Données.** $f(x) = \arcsin(2x)$, $g(x) = \cosh(3x)$, $h(x) = \ln(\cosh x)$.

**On cherche.** $f'$, $g'$, $h'$ et la tangente à la courbe de $h$ au point d'abscisse 1.

**Raisonnement.** Démonstration directe : la dérivée d'une composée donne chaque dérivée, puis la formule de la tangente.

**Étape 1.** Par la dérivée d'une composée $(v \circ u)' = u' \times (v' \circ u)$ et $\arcsin'(u) = \dfrac{1}{\sqrt{1 - u^2}}$, avec $u = 2x$ et $|2x| < 1$ :

$$f'(x) = \frac{2}{\sqrt{1 - 4x^2}}$$

**Étape 2.** Comme $\cosh' = \sinh$ : $g'(x) = 3\sinh(3x)$. Comme $\ln'(u) = \dfrac{u'}{u}$ et $\cosh x > 0$ :

$$h'(x) = \frac{\sinh x}{\cosh x} = \tanh x$$

**Étape 3.** La tangente en 1 a pour équation $y = h'(1)(x - 1) + h(1)$, avec $h(1) = \ln(\cosh 1) \approx 0{,}434$ et $h'(1) = \tanh 1 \approx 0{,}762$.

**Conclusion.** $f'(x) = \dfrac{2}{\sqrt{1 - 4x^2}}$ sur $]-\frac{1}{2} \,; \frac{1}{2}[$, $g'(x) = 3\sinh(3x)$, $h'(x) = \tanh x$, et la tangente en 1 est $y \approx 0{,}762\,(x - 1) + 0{,}434$.

:::

```python run
from math import asin, cosh, log, sqrt, tanh

STEP = 1e-6  # step of the central difference
X_F = 0.2  # point where f' is checked
X_H = 1  # abscissa of the tangent to h


def derivative(function, x):
    return (function(x + STEP) - function(x - STEP)) / (2 * STEP)


def f(x):
    return asin(2 * x)


def h(x):
    return log(cosh(x))


numeric_f = derivative(f, X_F)
formula_f = 2 / sqrt(1 - 4 * X_F**2)
print(f"f'(0,2) : dérivée numérique {numeric_f:.3f}, formule {formula_f:.3f}")
height = h(X_H)
slope = derivative(h, X_H)
print(f"h(1) ≈ {height:.3f} ; h'(1) ≈ {slope:.3f} ; tanh 1 ≈ {tanh(X_H):.3f}")
print(f"tangente : y ≈ {slope:.3f} (x - 1) + {height:.3f}")
```

![1. La courbe h(x) = ln(cosh x) entre −3 et 3, en forme de U arrondi, et sa tangente en x = 1 de pente 0,762. 2. Sa dérivée tanh x, qui passe de −1 à 1 et vaut 0,762 en x = 1](img/diff-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** $\ln(\cosh x)$ est arrondie près de 0 et presque droite plus loin ; la tangente en 1 a la pente $h'(1) \approx 0{,}762$.
- **Panneau 2.** La dérivée se lit au même endroit : $\tanh 1 \approx 0{,}762$, et $-1 < \tanh x < 1$.
- **Interprétation.** La pente de $h$ ne dépasse jamais 1.

## Exercice 2 — Approximation des petits angles sur une règle sinus

Une règle sinus de longueur $L = 100$ mm, posée sur une cale de hauteur $H$, s'incline d'un angle $\theta$ tel que $H = L \sin\theta$.

1. Pour $\theta = 5°$, calculer $H$ exactement, puis avec l'approximation $\sin\theta \approx \theta$ (en radians). Quelle est l'erreur ?
2. Avec le développement $\sin\theta \approx \theta - \frac{\theta^3}{6}$, estimer l'erreur commise en remplaçant $L\sin\theta$ par $L\theta$.
3. Jusqu'à quel angle l'erreur reste-t-elle sous 0,01 mm ?

**Solution**

1. **Convertir en radians.**

   $$5° = 5 \times \frac{\pi}{180} \approx 0{,}08727\text{ rad}$$

   $$H = 100 \sin 5° \approx 8{,}7156 \text{ mm}$$

   $$L\,\theta \approx 8{,}7266 \text{ mm}$$

   Erreur : 0,0111 mm.

2. **Le terme négligé.** $L\theta - L\sin\theta \approx L\,\frac{\theta^3}{6}$. Pour 5° :

   $$100 \times \frac{0{,}08727^3}{6} \approx 0{,}0111\text{ mm}$$

   ✓, le développement prévoit l'erreur au dix-millième de millimètre près.

3. **Seuil de 0,01 mm.**

   $$\frac{L\,\theta^3}{6} \le 0{,}01$$

   $$\theta \le \sqrt[3]{\frac{6 \times 0{,}01}{100}} \approx 0{,}0843 \text{ rad} \approx 4{,}8°$$

::: demonstration

**Données.** $L = 100$ mm, $H = L\sin\theta$, $\theta = 5°$ ; tolérance d'erreur 0,01 mm.

**On cherche.** L'erreur de l'approximation $\sin\theta \approx \theta$, son estimation par le développement limité et l'angle limite.

**Raisonnement.** Démonstration directe : le calcul direct de l'erreur, son estimation par le développement limité, puis une inéquation en $\theta$.

**Étape 1.** En radians :

$$\theta = \frac{5\pi}{180} \approx 0{,}087266$$

On calcule $L\sin\theta \approx 8{,}7156$ et $L\theta \approx 8{,}7266$, d'où une erreur de 0,0111 mm.

**Étape 2.** Le développement limité à l'ordre 3 en 0 s'écrit $\sin\theta = \theta - \dfrac{\theta^3}{6} + o(\theta^3)$, donc :

$$L\theta - L\sin\theta = L\,\frac{\theta^3}{6} + o(\theta^3) \approx 100 \times \frac{0{,}087266^3}{6} \approx 0{,}0111$$

**Étape 3.** On cherche les angles positifs tels que l'erreur reste sous 0,01 mm :

$$\frac{100\,\theta^3}{6} \le 0{,}01$$

On multiplie les deux membres par $6/100$, un nombre positif, ce qui garde le sens de l'inégalité :

$$\theta^3 \le 0{,}0006$$

La fonction racine cubique est croissante : on l'applique aux deux membres sans changer le sens.

$$\theta \le \sqrt[3]{0{,}0006} \approx 0{,}0843 \text{ rad}$$

On convertit en degrés en multipliant par $180/\pi$ : environ 4,8°.

**Conclusion.** À 5°, l'approximation $\sin\theta \approx \theta$ fait une erreur de 0,0111 mm, prévue par le terme $\frac{L\theta^3}{6}$ ; l'erreur reste sous 0,01 mm jusqu'à 4,8° environ.

:::

```python run
from math import degrees, radians, sin

LENGTH = 100  # mm
ANGLE = radians(5)  # rad
TOLERANCE = 0.01  # mm

exact_height = LENGTH * sin(ANGLE)
approx_height = LENGTH * ANGLE
error = approx_height - exact_height
predicted_error = LENGTH * ANGLE**3 / 6
print(f"H ≈ {exact_height:.4f} mm ; Lθ ≈ {approx_height:.4f} mm")
print(f"erreur ≈ {error:.4f} mm ; Lθ³/6 ≈ {predicted_error:.4f} mm")
max_angle = (6 * TOLERANCE / LENGTH) ** (1 / 3)
error_at_max = LENGTH * (max_angle - sin(max_angle))
print(f"θmax ≈ {max_angle:.4f} rad ≈ {degrees(max_angle):.1f}°")
print(f"erreur exacte à θmax ≈ {error_at_max:.4f} mm")
```

![1. H = 100 sin θ (exact) et 100 θ (approché) pour θ de 0 à 12° : les deux courbes se séparent peu à peu. 2. L'erreur 100 θ − 100 sin θ, qui croît comme θ³ : 0,0007 mm à 2°, 0,011 mm à 5°, 0,088 mm à 10° ; elle passe la ligne des 0,01 mm à 4,8°](img/diff-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** La droite $100\,\theta$ (la tangente en 0) et la courbe $100\sin\theta$ sont confondues au début, puis la courbe passe en dessous.
- **Panneau 2.** L'erreur $100\,\theta - 100\sin\theta \approx 100\,\theta^3/6$ grandit très lentement puis très vite : 0,0007 mm à 2°, 0,011 mm à 5°, 0,088 mm à 10°.
- **Interprétation.** La ligne des 0,01 mm est franchie à 4,8° : au-delà, l'approximation des petits angles ne suffit plus.

## Exercice 3 — Incertitude sur le volume d'un arbre (exercice pivot : plan de contrôle)

**Énoncé.** Le volume d'un arbre cylindrique sert à calculer sa masse pour un équilibrage. Les cotes sont mesurées au pied à coulisse : $D = 40{,}0 \pm 0{,}05$ mm et $L = 120{,}0 \pm 0{,}2$ mm. Le volume vaut

$$V = \frac{\pi D^2}{4}\,L$$

Le bureau d'études exige une incertitude sur $V$ d'au plus **0,25 %**.

![Arbre cylindrique de diamètre D = 40,0 ± 0,05 mm et de longueur L = 120,0 ± 0,2 mm ; à côté, les deux moyens de mesure possibles : pied à coulisse (±0,05 mm) et micromètre (±0,005 mm)](img/diff-arbre.svg)

1. Écrire la différentielle $\mathrm{d}V$ en fonction de $\mathrm{d}D$ et $\mathrm{d}L$.
2. Calculer $V$, l'incertitude sur $V$ et l'incertitude relative. L'exigence est-elle tenue ?
3. On peut améliorer une seule mesure : soit mesurer $D$ au micromètre (±0,005 mm), soit mesurer $L$ sur un banc (±0,02 mm). Laquelle choisir ?

**Solution**

1. **Une différentielle par cote**, l'autre étant fixée (ce sont les dérivées partielles de la fiche F311) :

   $$\mathrm{d}V = \frac{\pi D L}{2}\,\mathrm{d}D + \frac{\pi D^2}{4}\,\mathrm{d}L$$

2. **Valeurs.**

   $$V = \frac{\pi \times 1600}{4} \times 120 \approx 150\,796 \text{ mm}^3$$

   $$\frac{\pi \times 40 \times 120}{2} \times 0{,}05 \approx 377 \text{ mm}^3 \quad (\text{part de } D)$$

   $$\frac{\pi \times 1600}{4} \times 0{,}2 \approx 251 \text{ mm}^3 \quad (\text{part de } L)$$

   $$\mathrm{d}V \approx 377 + 251 = 628 \text{ mm}^3 \qquad \frac{\mathrm{d}V}{V} \approx 0{,}42\,\%$$

   L'exigence de 0,25 %, soit $0{,}0025 \times 150\,796 \approx 377$ mm³, **n'est pas tenue**. En relatif, on retrouve la règle des puissances :

   $$\frac{\mathrm{d}V}{V} = 2\,\frac{\mathrm{d}D}{D} + \frac{\mathrm{d}L}{L} \approx 2 \times 0{,}125\,\% + 0{,}167\,\% \approx 0{,}42\,\%$$

   Le diamètre compte double, à cause du carré.

3. **Comparer les deux options.**

   - Micromètre sur $D$ : part de $D$ :

     $$377 \times \frac{0{,}005}{0{,}05} \approx 38\text{ mm³}$$

     total $38 + 251 = 289$ mm³ (0,19 %) : **tenu**.
   - Banc sur $L$ : part de $L$ :

     $$251 \times \frac{0{,}02}{0{,}2} \approx 25\text{ mm³}$$

     total $377 + 25 = 402$ mm³ (0,27 %) : **non tenu**.

```python run
from math import pi

DIAMETER = 40.0  # mm
LENGTH = 120.0  # mm
REQUIREMENT = 0.0025  # 0,25 %
PLANS = [  # (plan, dD in mm, dL in mm)
    ("pied à coulisse", 0.05, 0.2),
    ("micromètre sur D", 0.005, 0.2),
    ("banc sur L", 0.05, 0.02),
]

volume = pi * DIAMETER**2 / 4 * LENGTH
print(f"V ≈ {volume:.0f} mm³")
for plan, d_diameter, d_length in PLANS:
    diameter_part = pi * DIAMETER * LENGTH / 2 * d_diameter
    length_part = pi * DIAMETER**2 / 4 * d_length
    d_volume = diameter_part + length_part
    relative = d_volume / volume
    verdict = "tenu" if relative <= REQUIREMENT else "non tenu"
    print(f"{plan} : dV ≈ {diameter_part:.0f} + {length_part:.0f} = {d_volume:.0f} mm³, "
          f"soit {100 * relative:.2f} % -> {verdict}")
```

::: demonstration

**Données.** $V = \dfrac{\pi D^2}{4}\,L$ ; $D = 40{,}0 \pm 0{,}05$ mm, $L = 120{,}0 \pm 0{,}2$ mm ; exigence $\dfrac{\Delta V}{V} \le 0{,}25\,\%$.

**On cherche.** $\mathrm{d}V$, l'incertitude relative et la mesure à améliorer.

**Raisonnement.** Raisonnement par disjonction de cas : après la différentielle, on compare l'amélioration du diamètre et celle de la longueur.

**Étape 1.** On différencie par rapport à chaque variable, l'autre étant fixée :

$$\mathrm{d}V = \frac{\pi D L}{2}\,\mathrm{d}D + \frac{\pi D^2}{4}\,\mathrm{d}L$$

**Étape 2.** En majorant chaque terme par sa valeur absolue :

$$\Delta V = \frac{\pi \times 40 \times 120}{2} \times 0{,}05 + \frac{\pi \times 1600}{4} \times 0{,}2 \approx 377 + 251 = 628$$

**Étape 3.** En divisant par $V$, on obtient la forme logarithmique :

$$\frac{\Delta V}{V} = 2\,\frac{\Delta D}{D} + \frac{\Delta L}{L} = 2 \times \frac{0{,}05}{40} + \frac{0{,}2}{120} \approx 0{,}42\,\%$$

**Étape 4.** Avec $\Delta D = 0{,}005$ : $\dfrac{\Delta V}{V} \approx 0{,}025\,\% + 0{,}167\,\% \approx 0{,}19\,\%$. Avec $\Delta L = 0{,}02$ : $\dfrac{\Delta V}{V} \approx 0{,}25\,\% + 0{,}017\,\% \approx 0{,}27\,\%$.

**Conclusion.** $V \approx 150\,796$ mm³ à 628 mm³ près (0,42 %) : l'exigence n'est pas tenue ; il faut mesurer le diamètre au micromètre (0,19 %), car améliorer la longueur ne suffit pas (0,27 %).

:::

```python run
from math import pi

DIAMETER = 40.0  # mm
LENGTH = 120.0  # mm
PLANS = [  # (plan, dD in mm, dL in mm)
    ("pied à coulisse", 0.05, 0.2),
    ("micromètre sur D", 0.005, 0.2),
    ("banc sur L", 0.05, 0.02),
]

volume = pi * DIAMETER**2 / 4 * LENGTH
print(f"V ≈ {volume:.0f} mm³")
for plan, d_diameter, d_length in PLANS:
    diameter_term = 2 * d_diameter / DIAMETER
    length_term = d_length / LENGTH
    relative = diameter_term + length_term
    print(f"{plan} : ΔV/V ≈ {100 * diameter_term:.3f} % + {100 * length_term:.3f} % "
          f"≈ {100 * relative:.2f} %, ΔV ≈ {relative * volume:.0f} mm³")
```

![Barres empilées de l'incertitude sur V pour trois plans de mesure : pied à coulisse 377 (D) + 251 (L) = 628 mm³ ; micromètre sur D 38 + 251 = 289 mm³ ; banc sur L 377 + 25 = 402 mm³ ; ligne de l'exigence à 377 mm³ (0,25 %)](img/diff-graphe-ex3.svg)

**Sur le graphe.**

- **Barres.** Chaque barre empile la part du diamètre (bleu) et celle de la longueur (orange) : $\Delta V = 377 + 251 = 628$ mm³ au pied à coulisse.
- **Banc sur L.** Seule la petite part orange baisse : $\Delta V = 377 + 25 = 402 > 377$ mm³.
- **Micromètre sur D.** La grande part bleue s'écrase : $\Delta V = 38 + 251 = 289 < 377$ mm³.
- **Interprétation.** On améliore la cote qui pèse le plus, celle qui est au carré.

**Décision : on mesure le diamètre au micromètre et on garde le pied à coulisse pour la longueur ; l'incertitude tombe à 0,19 %, sous l'exigence de 0,25 %. On investit en précision sur la cote qui pèse le plus, celle qui est au carré.**

# Ce qu'il faut retenir

- Dérivée d'une composée : extérieur, fois intérieur :
  - $\boldsymbol{\big(f(u)\big)' = u' \times f'(u)}$
- La différentielle propage une petite variation, ou une incertitude :
  - $\boldsymbol{\mathrm{d}y = f'(x)\,\mathrm{d}x}$
  - $\boldsymbol{\dfrac{\mathrm{d}y}{y} = n\,\dfrac{\mathrm{d}x}{x} \quad \text{pour } y = k\,x^n}$
- Le développement limité remplace la courbe par un polynôme près d'un point :
  - $\boldsymbol{f(a + h) \approx f(a) + f'(a)\,h + \dfrac{f''(a)}{2}\,h^2}$
- Réciproques et hyperboliques :
  - $\boldsymbol{(\arctan x)' = \dfrac{1}{1 + x^2}}$
  - $\boldsymbol{(\cosh x)' = \sinh x}$
- Image mentale : la loupe qui zoome sur la courbe jusqu'à ne plus voir que sa tangente.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Dériver une fonction composée | $u' \times f'(u)$ | Exercice 1 |
| Propager une incertitude | $\mathrm{d}y = f'(x)\,\mathrm{d}x$ | Exemple travaillé |
| Incertitude relative d'une puissance | $\frac{\mathrm{d}y}{y} = n\,\frac{\mathrm{d}x}{x}$ | Exemple, exercice 3 |
| Approximer près d'un point | développement limité, ordre 1 ou 2 | Exercice 2 |
| Chiffrer l'erreur d'une approximation | le premier terme négligé | Exercice 2 |
| Choisir quelle cote mesurer plus finement | comparer les parts de chaque cote | Exercice 3 |

# Ressources et liens

- [Vidéo — Exo7 (Université de Lille) : Dérivées, partie 1 : définition](https://pod.univ-lille.fr/exo7/derivees/video/1021-derivees-partie-1-definition/)
- [Vidéo — Exo7 (Université de Lille) : Dérivées, partie 2 : calculs](https://pod.univ-lille.fr/exo7/derivees/video/1022-derivees-partie-2-calculs/)
- [YouTube — différentielle et propagation d'incertitude](https://www.youtube.com/results?search_query=diff%C3%A9rentielle+propagation+incertitudes+m%C3%A9trologie)
- [YouTube — développements limités, cours](https://www.youtube.com/results?search_query=d%C3%A9veloppements+limit%C3%A9s+cours+premi%C3%A8re+ann%C3%A9e)
- [YouTube — fonctions hyperboliques](https://www.youtube.com/results?search_query=fonctions+hyperboliques+cosh+sinh+cours)
- [L'Université Numérique — module maths](https://moodle.luniversitenumerique.fr/course/section.php?id=3291)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
