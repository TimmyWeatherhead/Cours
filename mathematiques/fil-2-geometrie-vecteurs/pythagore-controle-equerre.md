---
id: Timmy-MAT-GEO-PCON-001
titre: Le théorème de Pythagore : vérifier un angle droit
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, pythagore, réciproque, contrôle, équerrage, méthode 3-4-5]
ordre: 1
resume: Dans un triangle rectangle, le carré de l'hypoténuse vaut la somme des carrés des deux autres côtés. La réciproque détecte un angle droit avec un simple mètre ruban : c'est la méthode 3-4-5 du contrôle d'équerrage.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Point de départ du fil** · **Sert à** : [Thalès et mise à l'échelle](thales-mise-a-lechelle.md), [repères et vecteurs](reperes-vecteurs.md) (distance entre deux points), [produit scalaire](produit-scalaire.md), [géométrie dans l'espace](geometrie-espace.md), [torseurs et statique](torseurs-statique.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · espace et géométrie : théorème de Pythagore et sa réciproque (vus en 4e, réinvestis en 3e), lignes trigonométriques dans le triangle rectangle

# Ce que la notion représente

## Trois carrés autour d'un triangle rectangle

Prenez un triangle rectangle dont les côtés de l'angle droit mesurent 3 et 4, et construisez un carré sur chacun de ses trois côtés :

- le carré construit sur le côté 3 contient 9 petits carreaux ;
- celui construit sur le côté 4 en contient 16 ;
- celui construit sur le grand côté, l'**hypoténuse** (le côté opposé à l'angle droit), en contient exactement $9 + 16 = 25$ : l'hypoténuse mesure 5.

Ce n'est pas un hasard de ces nombres : dans **tout** triangle rectangle, l'aire du carré construit sur l'hypoténuse est égale à la somme des aires des deux autres carrés. C'est le **théorème de Pythagore**.

::: facile
On prend un triangle rectangle.
On dessine un carré sur chaque côté.
On additionne les aires des 2 petits carrés.
On trouve l'aire du grand carré.
C'est le **théorème de Pythagore** : $c^2 = a^2 + b^2$.
:::

## Pourquoi c'est vrai

Dans un grand carré de côté $a + b$, on place quatre copies du triangle rectangle (côtés $a$, $b$, hypoténuse $c$) :

- **Première façon.** Les quatre triangles laissent au centre un carré incliné de côté $c$ : la place libre vaut $c^2$.
- **Deuxième façon.** Rangés deux par deux dans les coins, ils laissent deux carrés, de côtés $a$ et $b$ : la place libre vaut $a^2 + b^2$.

Le grand carré et les quatre triangles sont les mêmes, donc la place libre aussi :

$$c^2 = a^2 + b^2$$

::: facile
On place 4 triangles pareils dans un grand carré.
On les range de 2 façons.
La place libre reste la même.
D'un côté, elle vaut $c^2$.
De l'autre côté, elle vaut $a^2 + b^2$.
:::

## La réciproque : détecter un angle droit avec un mètre

Le théorème part d'un angle droit pour calculer une longueur. La **réciproque** fait le chemin inverse : si les trois longueurs vérifient l'égalité, alors l'angle est droit. C'est un outil de contrôle très puissant, parce qu'un mètre ruban mesure une longueur bien plus facilement et bien plus finement qu'un rapporteur ne mesure un angle.

Et si l'égalité n'est pas vérifiée, on sait de quel côté l'angle s'écarte : quand le grand côté est **trop long**, l'angle est trop ouvert (obtus) ; quand il est **trop court**, l'angle est trop fermé (aigu).

```mermaid
flowchart TB
    T["Triangle ABC,<br/>BC le plus grand côté"] --> M["Mesurer AB, AC, BC"]
    M --> C["Comparer BC²<br/>et AB² + AC²"]
    C --> E["Égalité :<br/>angle droit en A"]
    C --> G["BC² plus grand :<br/>angle obtus"]
    C --> P["BC² plus petit :<br/>angle aigu"]
```

> **À retenir** : dans un triangle rectangle, **hypoténuse² = côté² + côté²**. La réciproque transforme un contrôle d'angle en un contrôle de longueur : on mesure une diagonale au lieu de mesurer un angle.

::: facile
On mesure les 3 côtés d'un triangle avec un mètre.
On vérifie l'égalité de Pythagore.
Si l'égalité est vraie, l'angle est **droit**.
C'est la **réciproque** du théorème.
Grand côté trop long : l'angle est trop ouvert.
:::

# Les formules

## Le théorème

Si le triangle $ABC$ est rectangle en $A$, alors

$$BC^2 = AB^2 + AC^2$$

On en tire l'hypoténuse, ou un côté de l'angle droit :

$$BC = \sqrt{AB^2 + AC^2} \qquad AB = \sqrt{BC^2 - AC^2}$$

**Ce que cela représente.**

- **Données.** Premier dessin : un triangle 3-4-5 et un carré quadrillé sur chaque côté. Deuxième dessin : un grand carré de côté $a + b = 7$ et quatre triangles.
- **Méthode.** On compte les carreaux, puis la place libre des deux rangements : $(a + b)^2 - 4 \times \dfrac{ab}{2} = c^2$ et $(a + b)^2 - 4 \times \dfrac{ab}{2} = a^2 + b^2$.
- **Résultat.** $3^2 + 4^2 = 9 + 16 = 25 = 5^2$, et la place libre vaut $c^2 = a^2 + b^2$.
- **Interprétation.** Les deux rangements laissent la même place libre : un carré incliné de 25, ou deux carrés de 9 et de 16.

![Triangle rectangle de côtés 3 et 4 et d'hypoténuse 5, avec un carré quadrillé sur chaque côté : 9 carreaux, 16 carreaux et 25 carreaux ; 9 + 16 = 25](img/pyth-carres.svg)

![1. Un carré de côté a + b contenant quatre triangles rectangles autour d'un carré incliné de côté c : place libre c². 2. Le même carré, les triangles rangés par paires dans deux coins, laissant un carré a² et un carré b² : place libre a² + b²](img/pyth-preuve.svg)

## La réciproque, et ce qui se passe sinon

Dans un triangle $ABC$ où $BC$ est le plus grand côté :

$$BC^2 = AB^2 + AC^2 \;\Longrightarrow\; \widehat{A} = 90°$$

$$BC^2 > AB^2 + AC^2 \;\Longrightarrow\; \widehat{A} > 90° \qquad BC^2 < AB^2 + AC^2 \;\Longrightarrow\; \widehat{A} < 90°$$

**Ce que cela représente.**

- **Données.** $AB = 30$ et $AC = 40$ fixés ; on ouvre ou on ferme l'angle en $A$ comme un compas (dessin).
- **Méthode.** On compare $BC^2$ à $AB^2 + AC^2 = 900 + 1\,600 = 2\,500$.
- **Résultat.** À 90°, $BC = \sqrt{2\,500} = 50$ ; ouvert à 92,4°, $BC = 51$ ; fermé à 87,6°, $BC = 49$.
- **Interprétation.** Quand l'angle s'ouvre, $B$ et $C$ s'éloignent : un centimètre sur la diagonale, c'est environ 2,4° sur l'angle.

![Trois triangles de côtés AB = 30 et AC = 40 : angle en A de 87,6° (BC = 49), de 90° (BC = 50) et de 92,4° (BC = 51) ; la diagonale BC grandit quand l'angle s'ouvre](img/pyth-reciproque.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $BC$ | hypoténuse : côté opposé à l'angle droit, le plus long | diagonale de contrôle |
| $AB$, $AC$ | côtés de l'angle droit | longueurs reportées sur montant et plateau |
| $BC^2$ | aire du carré sur l'hypoténuse | à comparer à $AB^2 + AC^2$ |
| 3-4-5 | triplet de longueurs entières formant un angle droit | 30-40-50 cm, 60-80-100 cm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pythagore"] --> T["Thalès :<br/>agrandir une figure"]
    P --> R["Repères : distance<br/>AB = √(Δx² + Δy²)"]
    R --> N["Norme d'un vecteur"]
    N --> S["Produit scalaire :<br/>Pythagore généralisé"]
    S --> E["Espace, torseurs<br/>(BUT)"]
```

C'est le **premier maillon du fil 2**. Dans un [repère](reperes-vecteurs.md), la distance entre deux points est l'hypoténuse d'un triangle rectangle dont les côtés sont les écarts de coordonnées : $AB = \sqrt{\Delta x^2 + \Delta y^2}$. La longueur d'un vecteur effort se calcule de la même façon.

Le [produit scalaire](produit-scalaire.md) généralise le théorème à n'importe quel angle : c'est la loi d'Al-Kashi, qui dit de combien $BC^2$ s'écarte de $AB^2 + AC^2$. La [géométrie dans l'espace](geometrie-espace.md) l'étend à trois dimensions : $\sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}$.

# Exemple travaillé

**Un triangle de côtés 5, 12 et 13 cm est-il rectangle ?**

**Étape 1, repérer le plus grand côté.** C'est 13 cm : s'il y a un angle droit, il est en face, et 13 est l'hypoténuse.

**Étape 2, calculer séparément les deux membres.**

$$5^2 + 12^2 = 25 + 144 = 169$$

$$13^2 = 169$$

**Étape 3, conclure avec la réciproque.** Les deux membres sont égaux : d'après la réciproque du théorème de Pythagore, le triangle est rectangle, et l'angle droit est en face du côté de 13 cm.

**Étape 4, utiliser le théorème.** Si on garde l'angle droit et le côté de 5 cm, mais qu'on veut une hypoténuse de 15 cm, l'autre côté doit mesurer

$$\sqrt{15^2 - 5^2} = \sqrt{225 - 25} = \sqrt{200} \approx 14{,}14 \text{ cm}$$

![Le triangle 5-12-13 sur un quadrillage, avec son angle droit marqué et les aires des trois carrés : 25 + 144 = 169](img/pyth-graphe-ex.svg)

**Sur le graphe.**

- **Triangle.** Il est tracé à l'échelle sur un quadrillage d'un centimètre : les côtés de 5 et 12 cm suivent les lignes du quadrillage et forment l'angle droit.
- **Carrés.** Leurs aires s'additionnent : $25 + 144 = 169$ cm², l'aire du carré construit sur l'hypoténuse.
- **Interprétation.** $169 = 13^2$ : c'est l'égalité de Pythagore, lue sur les aires.

# Pièges classiques

> **Piège classique** : se tromper d'hypoténuse. L'égalité s'écrit toujours **petit côté² + petit côté² = plus grand côté²**. Si $BC$ est l'hypoténuse, écrire $AB^2 + BC^2 = AC^2$ est faux. On commence toujours par repérer le plus grand côté.

> **Piège n°2** : confondre théorème et réciproque. Pour **calculer** une longueur, on utilise le théorème, qui suppose l'angle droit connu. Pour **prouver** un angle droit, on utilise la réciproque. La rédaction le dit : « D'après la réciproque du théorème de Pythagore… ».

> **Piège n°3** : additionner des longueurs au lieu de leurs carrés. $3 + 4 = 7$, pas 5. Tout se passe **au carré**, c'est-à-dire avec des aires ; on ne prend la racine carrée qu'à la fin.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La longueur d'un gousset

**Difficulté : 1/5**

Un gousset de renfort est une plaque en forme de triangle rectangle. Les deux côtés de l'angle droit mesurent 24 cm et 32 cm. Calculer la longueur du troisième côté.

**Solution**

Le troisième côté est l'hypoténuse, en face de l'angle droit. D'après le théorème de Pythagore :

$$24^2 + 32^2 = 576 + 1\,024 = 1\,600$$

L'hypoténuse mesure donc $\sqrt{1\,600} = 40$ cm.

::: demonstration

**Données.** Triangle rectangle ; côtés de l'angle droit : 24 cm et 32 cm.

**On cherche.** La longueur de l'hypoténuse.

**Raisonnement.** Démonstration directe : l'angle droit est connu, on applique le théorème de Pythagore.

**Étape 1.** Le triangle est rectangle : le carré de l'hypoténuse $h$ est la somme des carrés des deux autres côtés.

$$h^2 = 24^2 + 32^2 = 576 + 1\,024 = 1\,600$$

**Étape 2.** On prend la racine carrée, car une longueur est positive :

$$h = \sqrt{1\,600} = 40$$

**Conclusion.** Le troisième côté du gousset mesure 40 cm.

:::

```python run
from math import sqrt

SIDE_1 = 24    # cm, first side of the right angle
SIDE_2 = 32    # cm, second side of the right angle

square = SIDE_1 ** 2 + SIDE_2 ** 2
print(f"{SIDE_1}² + {SIDE_2}² = {SIDE_1 ** 2} + {SIDE_2 ** 2} = {square}")
print(f"hypoténuse = √{square} = {sqrt(square):g} cm")
```

![Exercice 1 : gousset triangulaire rectangle à l'échelle, côtés de l'angle droit 24 cm et 32 cm ; l'hypoténuse mesure 40 cm, car 24² + 32² = 576 + 1 024 = 1 600 = 40²](img/pyth-gousset.svg)

**Sur le graphe.**

- **Angle droit.** Il est marqué en bas à gauche, entre les côtés de 24 cm et de 32 cm.
- **Hypoténuse.** C'est le côté penché, en face de l'angle droit : 40 cm.
- **Interprétation.** Le triangle 24-32-40 est le triangle 3-4-5 agrandi 8 fois : $3 \times 8 = 24$, $4 \times 8 = 32$, $5 \times 8 = 40$.

## Exercice 2 — Rectangle ou pas ?

**Difficulté : 2/5**

Un triangle a pour côtés 8 cm, 15 cm et 17 cm. Est-il rectangle ? Même question pour 6 cm, 7 cm et 10 cm ; s'il ne l'est pas, l'angle opposé au grand côté est-il aigu ou obtus ?

**Solution**

1. **8, 15, 17.** Le plus grand côté est 17.

   $$8^2 + 15^2 = 64 + 225 = 289 \qquad 17^2 = 289$$

   Égalité : d'après la réciproque, le triangle est **rectangle**, l'angle droit étant en face du côté de 17 cm.

2. **6, 7, 10.** Le plus grand côté est 10.

   $$6^2 + 7^2 = 36 + 49 = 85 \qquad 10^2 = 100$$

   $100 > 85$ : le triangle n'est **pas** rectangle, et l'angle opposé au côté de 10 cm est **obtus** (le grand côté est trop long). Il mesure environ 100,3° (on le calculera avec la loi d'Al-Kashi au chapitre [produit scalaire](produit-scalaire.md)).

::: demonstration

**Données.** Deux triangles : côtés 8, 15 et 17 cm ; côtés 6, 7 et 10 cm.

**On cherche.** Si chaque triangle est rectangle, et sinon si l'angle opposé au grand côté est aigu ou obtus.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque triangle, l'égalité de Pythagore vérifiée donne un angle droit par la réciproque, l'égalité fausse prouve qu'il n'y en a pas.

**Étape 1.** Dans le premier triangle, le plus grand côté mesure 17 cm. On calcule séparément les deux membres :

$$8^2 + 15^2 = 64 + 225 = 289$$

On calcule ensuite le carré du grand côté :

$$17^2 = 289$$

Les deux résultats sont égaux : d'après la réciproque du théorème de Pythagore, le triangle est rectangle.

**Étape 2.** Dans le second triangle, le plus grand côté mesure 10 cm :

$$6^2 + 7^2 = 36 + 49 = 85$$

Le carré du grand côté vaut $10^2 = 100$, et $100 \neq 85$ : d'après le théorème de Pythagore, si le triangle était rectangle, on aurait l'égalité ; il n'est donc pas rectangle.

**Étape 3.** Le grand côté est trop long ($100 > 85$) : l'angle qui lui fait face est plus ouvert qu'un angle droit.

**Conclusion.** Le triangle 8-15-17 est rectangle, l'angle droit étant en face du côté de 17 cm ; le triangle 6-7-10 ne l'est pas, et son angle opposé au côté de 10 cm est obtus.

:::

```python run
for a, b, c in [(8, 15, 17), (6, 7, 10)]:
    somme, grand = a**2 + b**2, c**2
    verdict = "rectangle" if somme == grand else ("obtus" if grand > somme else "aigu")
    print(f"{a}-{b}-{c} : {a}² + {b}² = {somme}, {c}² = {grand} -> {verdict}")
```

![1. Le triangle 8-15-17 à l'échelle, avec un angle droit marqué. 2. Le triangle 6-7-10 à l'échelle : l'angle entre les côtés 6 et 7 mesure environ 100,3°, plus ouvert qu'un angle droit dessiné en pointillés](img/pyth-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** Les côtés de 8 et 15 cm se croisent exactement à angle droit.
- **Panneau 2.** Les côtés de 6 et 7 cm forment un angle plus ouvert que l'équerre en pointillés.
- **Interprétation.** Le côté opposé, 10 cm, est donc plus long que l'hypoténuse d'un triangle rectangle de mêmes côtés : $\sqrt{85} \approx 9{,}22$ cm.

## Exercice 3 — Diagonale de contrôle d'une plaque

**Difficulté : 3/5**

Une plaque rectangulaire de 600 mm × 250 mm doit être contrôlée.

1. Quelle diagonale doit-on lire si les angles sont droits ?
2. Le contrôleur mesure 640 mm. Qu'en conclure ?

**Solution**

1. **Théorème de Pythagore.**

   $$d = \sqrt{600^2 + 250^2} = \sqrt{360\,000 + 62\,500} = \sqrt{422\,500} = 650 \text{ mm}$$

2. **640 mm est trop court** : $640^2 = 409\,600 < 422\,500$. L'angle du coin concerné est **aigu** : la plaque est un parallélogramme et non un rectangle. L'angle vaut environ 87,5°. On mesure aussi la seconde diagonale : dans un rectangle, les deux sont égales ; ici, l'autre sera trop longue.

::: demonstration

**Données.** Plaque rectangulaire de 600 mm sur 250 mm ; diagonale mesurée : 640 mm.

**On cherche.** La diagonale attendue, puis ce que révèle la mesure.

**Raisonnement.** Démonstration par contraposée : si l'angle était droit, la diagonale vérifierait l'égalité de Pythagore ; elle ne la vérifie pas, donc l'angle n'est pas droit.

**Étape 1.** Si l'angle du coin est droit, le théorème de Pythagore s'applique au triangle formé par deux côtés et la diagonale $d$ :

$$d^2 = 600^2 + 250^2 = 360\,000 + 62\,500 = 422\,500$$

La diagonale est la racine carrée de ce nombre :

$$d = \sqrt{422\,500} = 650$$

**Étape 2.** On compare le carré de la mesure à cette valeur :

$$640^2 = 409\,600$$

Comme $409\,600 \neq 422\,500$, d'après le théorème de Pythagore, l'angle du coin n'est pas droit.

**Étape 3.** La diagonale est trop courte ($409\,600 < 422\,500$) : l'angle du coin est plus fermé qu'un angle droit.

**Conclusion.** Une plaque aux angles droits a une diagonale de 650 mm ; la lecture de 640 mm prouve que la plaque n'est pas rectangulaire : c'est un parallélogramme dont l'angle de ce coin est aigu.

:::

```python run
from math import sqrt, acos, degrees
L, l, mesure = 600, 250, 640
print("diagonale attendue :", sqrt(L**2 + l**2), "mm")
angle = degrees(acos((L**2 + l**2 - mesure**2) / (2 * L * l)))
print(f"angle du coin pour une diagonale de {mesure} mm : {angle:.1f}°")
```

![Le rectangle 600 × 250 de diagonale 650 mm, et en superposition le parallélogramme de mêmes côtés dont un angle mesure 87,5° : une diagonale raccourcit à 640 mm, l'autre s'allonge](img/pyth-graphe-ex2.svg)

**Sur le graphe.**

- **Rectangle bleu.** Ses deux diagonales sont égales : $\sqrt{600^2 + 250^2} = 650$ mm.
- **Parallélogramme orange.** Déformé de 2,5°, il a les mêmes côtés, mais une diagonale de 640 mm, et l'autre s'allonge.
- **Interprétation.** On contrôle **les deux** diagonales : leur différence révèle immédiatement la déformation.

## Exercice 4 — Ancrer le hauban d'un mât

**Difficulté : 3/5**

Un mât vertical de 4,8 m est maintenu par un câble de 5,2 m, tendu du haut du mât jusqu'à un ancrage au sol horizontal.

1. À quelle distance du pied du mât faut-il placer l'ancrage ?
2. Le monteur a percé l'ancrage à 2,1 m du pied. Le câble de 5,2 m est-il assez long ?

**Solution**

1. **Distance au pied.** Le mât, le sol et le câble forment un triangle rectangle au pied du mât ; le câble est l'hypoténuse. On calcule un côté de l'angle droit :

   $$d = \sqrt{5{,}2^2 - 4{,}8^2} = \sqrt{27{,}04 - 23{,}04} = \sqrt{4} = 2 \text{ m}$$

2. **Ancrage à 2,1 m.** Le câble devrait mesurer environ 5,24 m, car $4{,}8^2 + 2{,}1^2 = 27{,}45$. Le câble de 5,2 m est trop court d'environ 4 cm.

::: demonstration

**Données.** Mât vertical de 4,8 m ; sol horizontal ; câble de 5,2 m ; ancrage percé à 2,1 m du pied.

**On cherche.** La distance de l'ancrage, puis si le câble suffit pour un ancrage à 2,1 m.

**Raisonnement.** Démonstration directe : le mât vertical et le sol horizontal font un angle droit, on applique le théorème de Pythagore deux fois.

**Étape 1.** Le câble est l'hypoténuse : $5{,}2^2 = 4{,}8^2 + d^2$. On isole $d^2$ :

$$d^2 = 5{,}2^2 - 4{,}8^2 = 27{,}04 - 23{,}04 = 4$$

Une distance est positive, donc $d = \sqrt{4} = 2$ m.

**Étape 2.** Avec l'ancrage à 2,1 m, le câble nécessaire est l'hypoténuse du nouveau triangle :

$$c^2 = 4{,}8^2 + 2{,}1^2 = 23{,}04 + 4{,}41 = 27{,}45$$

On en déduit $c = \sqrt{27{,}45} \approx 5{,}24$ m, plus que les 5,2 m disponibles.

**Conclusion.** L'ancrage doit être à 2 m du pied ; à 2,1 m, il faudrait un câble d'environ 5,24 m : celui de 5,2 m est trop court d'environ 4 cm.

:::

```python run
from math import sqrt

MAST = 4.8          # m, height of the mast
CABLE = 5.2         # m, available cable
DRILLED = 2.1       # m, anchor drilled by the fitter

distance = sqrt(CABLE ** 2 - MAST ** 2)
print(f"distance de l'ancrage : {distance:.2f} m".replace(".", ","))
needed = sqrt(MAST ** 2 + DRILLED ** 2)
print(f"câble nécessaire à {DRILLED} m : {needed:.2f} m".replace(".", ","))
print(f"manque : {(needed - CABLE) * 100:.0f} cm")
```

![Exercice 4 : mât vertical de 4,8 m haubané par un câble de 5,2 m, à l'échelle ; ancré à 2 m du pied, le câble est tendu (4,8² + 2² = 5,2²) ; ancré à 2,1 m, il faudrait un câble de √27,45 ≈ 5,24 m (tirets orange)](img/pyth-hauban.svg)

**Sur le graphe.**

- **Câble violet.** Ancré à 2 m, il mesure exactement 5,2 m : $4{,}8^2 + 2^2 = 5{,}2^2$.
- **Tirets orange.** Ancré à 2,1 m, le câble devrait mesurer environ 5,24 m.
- **Interprétation.** Éloigner l'ancrage de 10 cm demande 4 cm de câble en plus : le câble de 5,2 m n'atteint plus l'ancrage percé.

## Exercice 5 — Une barre dans une caisse

**Difficulté : 4/5**

Un magasinier doit ranger une barre rigide de 110 cm dans une caisse en forme de pavé droit. La caisse mesure 80 cm de long, 60 cm de large et 50 cm de haut. On néglige l'épaisseur de la barre.

1. La barre tient-elle à plat au fond de la caisse ?
2. Calculer la longueur de la diagonale $AG$ de la caisse, d'un coin du fond au coin opposé du couvercle.
3. La barre peut-elle entrer dans la caisse fermée ?

**Solution**

1. **À plat.** La plus grande longueur au fond est la diagonale $AC$ du rectangle de 80 cm sur 60 cm :

   $$AC = \sqrt{80^2 + 60^2} = \sqrt{6\,400 + 3\,600} = \sqrt{10\,000} = 100 \text{ cm}$$

   La barre de 110 cm ne tient pas à plat.

2. **Diagonale de la caisse.** L'arête $[CG]$ est verticale, donc perpendiculaire au fond : le triangle $ACG$ est rectangle en $C$.

   $$AG = \sqrt{100^2 + 50^2} = \sqrt{12\,500} \approx 111{,}8 \text{ cm}$$

3. **Caisse fermée.** $110 < 111{,}8$ : la barre entre, posée en biais d'un coin du fond au coin opposé du couvercle.

::: demonstration

**Données.** Pavé droit de 80 cm × 60 cm × 50 cm ; barre de 110 cm d'épaisseur négligeable.

**On cherche.** La diagonale du fond, la diagonale de la caisse, puis si la barre entre.

**Raisonnement.** Démonstration directe : on applique le théorème de Pythagore dans deux triangles rectangles successifs, d'abord dans le fond, puis dans un plan vertical.

**Étape 1.** Le fond est un rectangle : le triangle $ABC$ est rectangle en $B$. D'après le théorème de Pythagore :

$$AC^2 = 80^2 + 60^2 = 6\,400 + 3\,600 = 10\,000$$

On en déduit $AC = \sqrt{10\,000} = 100$ cm, et $100 < 110$ : la barre ne tient pas à plat.

**Étape 2.** L'arête $[CG]$ est perpendiculaire au fond, donc à la droite $(AC)$ tracée dans ce fond : le triangle $ACG$ est rectangle en $C$.

$$AG^2 = AC^2 + CG^2 = 100^2 + 50^2 = 10\,000 + 2\,500 = 12\,500$$

On prend la racine carrée : $AG = \sqrt{12\,500} \approx 111{,}8$ cm.

**Étape 3.** La plus grande longueur dans la caisse est $AG \approx 111{,}8$ cm, et $110 < 111{,}8$ : la barre entre en biais.

**Conclusion.** La diagonale du fond mesure 100 cm, trop peu pour la barre ; la diagonale de la caisse mesure environ 111,8 cm : la barre de 110 cm entre dans la caisse fermée, posée de $A$ à $G$.

:::

```python run
from math import sqrt

LENGTH = 80    # cm
WIDTH = 60     # cm
HEIGHT = 50    # cm
BAR = 110      # cm, rigid bar

floor_diagonal = sqrt(LENGTH ** 2 + WIDTH ** 2)
box_diagonal = sqrt(floor_diagonal ** 2 + HEIGHT ** 2)
print(f"diagonale du fond AC = {floor_diagonal:g} cm")
print(f"diagonale de la caisse AG = {box_diagonal:.1f} cm".replace(".", ","))
print("la barre entre" if BAR <= box_diagonal else "la barre n'entre pas")
```

![Exercice 5 : caisse de 80 × 60 × 50 cm en perspective cavalière ; diagonale du fond (orange) √(80² + 60²) = 100 cm ; elle forme un angle droit avec l'arête verticale de 50 cm ; diagonale de la caisse (violet) √(100² + 50²) ≈ 111,8 cm, plus longue que la barre de 110 cm](img/pyth-caisse.svg)

**Sur le graphe.**

- **Diagonale orange.** Elle traverse le fond de $A$ à $C$ : 100 cm.
- **Angle droit en C.** L'arête verticale $[CG]$ de 50 cm est perpendiculaire à la diagonale du fond.
- **Diagonale violette.** $AG \approx 111{,}8$ cm est la plus grande longueur que la caisse peut contenir.
- **Interprétation.** La barre de 110 cm ne passe qu'en biais, en utilisant les trois dimensions.

## Exercice 6 — Équerrage d'un plateau par la méthode 3-4-5

**Difficulté : 4/5**

**Énoncé.** Un monteur fixe un plateau sur un montant vertical. Il marque le coin $A$, un point $B$ à 30 cm sur le montant, un point $C$ à 40 cm sur le plateau, et mesure la diagonale $BC$ au mètre ruban. Le plan impose un équerrage à ±0,5° près.

![Un montant vertical et un plateau horizontal fixés au coin A ; le point B est marqué à 30 cm sur le montant, le point C à 40 cm sur le plateau ; un mètre ruban mesure la diagonale BC](img/pyth-equerrage.svg)

1. Quelle valeur de $BC$ doit-il lire si l'angle est droit ?
2. Il lit $BC = 51$ cm. L'angle est-il droit ? Est-il trop ouvert ou trop fermé ?
3. L'angle vaut alors 92,4°. De combien le bout du plateau, à 1 m du coin, est-il décalé ?
4. Pour un angle de 89,5° et de 90,5°, la diagonale vaut 49,79 cm et 50,21 cm. Quelle tolérance de lecture cela fait-il sur le ruban ? Faut-il garder le triangle 30-40-50 ?

**Solution**

1. **Théorème de Pythagore.**

   $$BC = \sqrt{30^2 + 40^2} = \sqrt{900 + 1\,600} = \sqrt{2\,500} = 50 \text{ cm}$$

2. **Réciproque.** $51^2 = 2\,601 > 2\,500$ : l'angle n'est **pas** droit, il est **trop ouvert** (obtus).

3. **Décalage.** L'angle dépasse 90° de 2,4° ; sur 1 m :

   $$1\,000 \times \tan 2{,}4° \approx 42 \text{ mm}$$

   Le bout du plateau est relevé (ou abaissé) d'environ 4 cm : bien visible sur un poste de travail.

4. **Tolérance sur la diagonale.** Pour rester entre 89,5° et 90,5°, il faut lire $BC$ entre 49,79 et 50,21 cm, soit **50 cm ± 2 mm**. C'est lisible au ruban, mais serré. En doublant le triangle (60-80-100 cm), la tolérance double : $BC$ entre 99,58 et 100,42 cm, soit **100 cm ± 4 mm**, beaucoup plus confortable.

::: demonstration

**Données.** $AB = 30$ cm sur le montant, $AC = 40$ cm sur le plateau ; diagonale lue : $BC = 51$ cm ; tolérance d'équerrage : ±0,5°.

**On cherche.** La diagonale d'un angle droit, le verdict sur la lecture, le décalage au bout du plateau et la tolérance de lecture.

**Raisonnement.** Démonstration directe : le théorème de Pythagore donne la diagonale d'un angle droit, puis la tangente de l'écart donne le décalage.

**Étape 1.** Si l'angle en $A$ est droit, le théorème de Pythagore donne :

$$BC^2 = 30^2 + 40^2 = 900 + 1\,600 = 2\,500$$

On prend la racine carrée :

$$BC = \sqrt{2\,500} = 50$$

**Étape 2.** On calcule le carré de la lecture :

$$51^2 = 2\,601$$

Comme $2\,601 \neq 2\,500$, l'angle n'est pas droit ; la diagonale est trop longue, donc l'angle est trop ouvert.

**Étape 3.** L'angle vaut 92,4° : il dépasse 90° de 2,4°. Dans le triangle rectangle formé par le plateau idéal (1 000 mm) et le décalage $e$, la tangente de cet écart vaut $e / 1\,000$, d'où :

$$e = 1\,000 \times \tan 2{,}4° \approx 42 \text{ mm}$$

**Étape 4.** Les lectures limites 49,79 cm et 50,21 cm s'écartent de 50 cm de $0{,}21$ cm, soit environ 2 mm. Avec le triangle 60-80-100, les longueurs doublent et l'écart aussi : environ 4 mm.

**Conclusion.** Un angle droit donne $BC = 50$ cm ; la lecture de 51 cm montre un angle trop ouvert, qui décale le bout du plateau d'environ 42 mm ; la tolérance de ±0,5° impose de lire $50 \text{ cm} \pm 2$ mm, ou $100 \text{ cm} \pm 4$ mm avec le triangle 60-80-100.

:::

```python run
from math import sqrt, cos, radians
for k, (a, b) in [(1, (30, 40)), (2, (60, 80))]:
    mini = sqrt(a**2 + b**2 - 2*a*b*cos(radians(89.5)))
    maxi = sqrt(a**2 + b**2 - 2*a*b*cos(radians(90.5)))
    print(f"triangle {a}-{b}-{int(sqrt(a*a+b*b))} : BC entre {mini:.2f} et {maxi:.2f} cm")
```

![La diagonale BC en fonction de l'angle en A, de 85° à 95°, pour le triangle 30-40 (de 47,9 à 52,0 cm) ; bande de tolérance 89,5°–90,5° (49,79 à 50,21 cm) ; la lecture 51 cm correspond à 92,4°, hors tolérance](img/pyth-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe.** La diagonale grandit presque en ligne droite avec l'angle : $(52{,}0 - 47{,}9) / 10 \approx 0{,}42$ cm par degré.
- **Bande verte.** La zone acceptée, de 89,5° à 90,5°, ne fait que $50{,}21 - 49{,}79 \approx 0{,}4$ cm de haut.
- **Interprétation.** La lecture de 51 cm tombe à 92,4°, nettement au-dessus de la bande : le montage est refusé.

**Décision : on refuse le montage (92,4°, hors tolérance), on règle le plateau, puis on recontrôle avec un triangle 60-80-100 cm, qui donne une tolérance de lecture de ±4 mm au lieu de ±2 mm.**

## Exercice 7 — Découper la jambe de force d'une potence murale (exercice pivot : fabrication)

**Difficulté : 5/5**

**Énoncé.** Un soudeur fabrique une potence murale. Le bras $[AB]$, horizontal, mesure 1,6 m ; il est fixé au mur vertical en $A$.

La jambe de force $[BD]$ part du mur en $D$, 1,2 m sous $A$, et rejoint le bout $B$ du bras. Un raidisseur vertical $[EF]$ relie le bras, en $E$ à 0,6 m du mur, à la jambe de force, en $F$. Les longueurs sont prises d'axe en axe.

![Exercice 7, la potence murale (schéma) : bras horizontal AB de 1,6 m fixé au mur en A, jambe de force BD fixée au mur en D, 1,2 m sous A, et soudée au bout B ; raidisseur vertical EF entre le bras, en E à 0,6 m du mur, et la jambe de force, en F ; la charge pend en B](img/pyth-potence-murale.svg)

**Rappel.** Le [théorème de Thalès](thales-mise-a-lechelle.md) : si deux droites parallèles coupent les côtés d'un triangle, elles forment un triangle réduit dont les côtés sont proportionnels à ceux du grand triangle. Ici, $(EF)$ et $(AD)$ sont deux verticales, donc parallèles.

1. Calculer la longueur $BD$ de la jambe de force.
2. Avec le théorème de Thalès dans le triangle $ABD$, calculer $EF$ et $BF$.
3. Contrôler les résultats : le triangle $BEF$ vérifie-t-il l'égalité de Pythagore ?
4. Le soudeur a une barre de 3 m. Chaque coupe consomme 4 mm (trait de scie). Peut-il y tailler la jambe de force et le raidisseur ? Quelle chute reste-t-il ?

**Solution**

1. **Jambe de force.** Le mur est vertical et le bras horizontal : $ABD$ est rectangle en $A$. Avec le théorème de Pythagore, $BD = \sqrt{1{,}6^2 + 1{,}2^2} = \sqrt{4} = 2$ m.
2. **Thalès.** $E$ est sur $[BA]$, $F$ sur $[BD]$, et $(EF)$ est parallèle à $(AD)$. Le rapport de réduction vaut $BE / BA = 1 / 1{,}6 = 0{,}625$, d'où $EF = 0{,}625 \times 1{,}2 = 0{,}75$ m et $BF = 0{,}625 \times 2 = 1{,}25$ m.
3. **Contrôle.** $1^2 + 0{,}75^2 = 1{,}5625$ et $1{,}25^2 = 1{,}5625$ : l'égalité est vérifiée, les calculs sont cohérents.
4. **Découpe.** $2 + 0{,}75 = 2{,}75$ m de pièces, plus 8 mm de traits de scie : la barre de 3 m suffit, et il reste une chute de 242 mm.

::: demonstration

**Données.** $AB = 1{,}6$ m horizontal ; $AD = 1{,}2$ m vertical ; $AE = 0{,}6$ m ; $(EF)$ vertical ; barre de 3 m ; trait de scie de 4 mm par coupe.

**On cherche.** $BD$, puis $EF$ et $BF$, un contrôle de ces valeurs, et la chute de la barre.

**Raisonnement.** Démonstration directe : le théorème de Pythagore dans $ABD$, le théorème de Thalès dans les triangles emboîtés $BEF$ et $BAD$, puis la réciproque du théorème de Pythagore comme contrôle.

**Étape 1, la jambe de force.** Le triangle $ABD$ est rectangle en $A$ ; d'après le théorème de Pythagore :

$$BD^2 = AB^2 + AD^2 = 1{,}6^2 + 1{,}2^2 = 2{,}56 + 1{,}44 = 4$$

On en déduit $BD = \sqrt{4} = 2$ m.

**Étape 2, le rapport de Thalès.** $E$ est sur $[BA]$ avec $BE = 1{,}6 - 0{,}6 = 1$ m. Les droites $(EF)$ et $(AD)$ sont verticales, donc parallèles. D'après le théorème de Thalès :

$$\frac{BE}{BA} = \frac{EF}{AD} = \frac{BF}{BD} = \frac{1}{1{,}6} = 0{,}625$$

**Étape 3, les longueurs.** On multiplie chaque côté du grand triangle par 0,625 :

$$EF = 0{,}625 \times 1{,}2 = 0{,}75 \text{ m} \qquad BF = 0{,}625 \times 2 = 1{,}25 \text{ m}$$

**Étape 4, le contrôle.** On compare les deux membres de l'égalité de Pythagore dans le triangle $BEF$ :

$$BE^2 + EF^2 = 1^2 + 0{,}75^2 = 1 + 0{,}5625 = 1{,}5625$$

Or $BF^2 = 1{,}25^2 = 1{,}5625$ : d'après la réciproque du théorème de Pythagore, $BEF$ est rectangle en $E$, comme le raidisseur vertical sous le bras horizontal. Les longueurs calculées sont cohérentes.

**Étape 5, la découpe.** Deux pièces demandent deux coupes, soit $2 \times 4 = 8$ mm. On fait le bilan en millimètres :

$$3\,000 - 2\,000 - 750 - 8 = 242 \text{ mm}$$

**Conclusion.** La jambe de force mesure 2 m, le raidisseur 0,75 m, et $BF = 1{,}25$ m ; le contrôle par la réciproque confirme ces valeurs. La barre de 3 m suffit, avec une chute de 242 mm.

:::

```python run
from math import sqrt, isclose

ARM = 1.6            # m, horizontal arm AB
WALL_DROP = 1.2      # m, AD on the wall
STIFFENER_AT = 0.6   # m, AE, stiffener distance from the wall
BAR = 3000           # mm, available bar
SAW_CUT = 4          # mm, lost at each cut
PIECES = 2           # brace and stiffener


def fr(value):
    return f"{value:g}".replace(".", ",")

brace = sqrt(ARM ** 2 + WALL_DROP ** 2)
ratio = (ARM - STIFFENER_AT) / ARM
stiffener = ratio * WALL_DROP
brace_part = ratio * brace
print(f"BD = {fr(brace)} m ; rapport = {fr(ratio)} ; EF = {fr(stiffener)} m ; BF = {fr(brace_part)} m")
check = (ARM - STIFFENER_AT) ** 2 + stiffener ** 2
verdict = "égalité vérifiée" if isclose(check, brace_part ** 2) else "pas d'égalité"
print(f"BE² + EF² = {fr(check)} ; BF² = {fr(brace_part ** 2)} : {verdict}")
offcut = BAR - round(brace * 1000) - round(stiffener * 1000) - PIECES * SAW_CUT
print(f"chute = {offcut} mm")
```

![Exercice 7, résultats à l'échelle : triangle ABD rectangle en A (bleu), BD = 2 m ; petit triangle EBF (orange), réduction de ABD de rapport BE / BA = 1 / 1,6 = 0,625 ; EF = 0,75 m et BF = 1,25 m ; contrôle 1² + 0,75² = 1,5625 = 1,25² ; dans une barre de 3 m, il reste une chute de 242 mm](img/pyth-potence-murale-graphe.svg)

**Sur le graphe.**

- **Triangle bleu.** $ABD$ est rectangle en $A$ ; sa jambe de force mesure 2 m.
- **Triangle orange.** $EBF$ est une réduction de $ABD$, de rapport 0,625 : le raidisseur mesure 0,75 m.
- **Proportions.** Les côtés 1,2 ; 1,6 ; 2 sont ceux du triangle 3-4-5 multipliés par 0,4.
- **Interprétation.** Le petit triangle, lui aussi rectangle, est le triangle 3-4-5 multiplié par 0,25 : le contrôle par la réciproque le confirme.

**Décision : on taille la jambe de force (2 000 mm) et le raidisseur (750 mm) dans une seule barre de 3 m ; il reste une chute de 242 mm. Au montage, on contrôle l'équerre en A par la méthode 3-4-5.**

# Ce qu'il faut retenir

- Dans un triangle rectangle, l'hypoténuse est le plus grand côté, en face de l'angle droit :
  - $\boldsymbol{BC^2 = AB^2 + AC^2}$
  - $\boldsymbol{BC = \sqrt{AB^2 + AC^2}}$
- La réciproque prouve un angle droit à partir des longueurs ; sinon :
  - $\boldsymbol{BC^2 > AB^2 + AC^2}$ : angle obtus
  - $\boldsymbol{BC^2 < AB^2 + AC^2}$ : angle aigu
- Image mentale : trois carrés, le grand vaut la somme des deux petits.
- En GMP : méthode 3-4-5, diagonales de contrôle, distances entre points d'un repère machine.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer l'hypoténuse | $BC = \sqrt{AB^2 + AC^2}$ | Exercice 1 |
| Calculer un côté de l'angle droit | $AB = \sqrt{BC^2 - AC^2}$ | Exercice 4 |
| Prouver un angle droit | réciproque : comparer $BC^2$ et $AB^2 + AC^2$ | Exercices 2 et 7 |
| Savoir si l'angle est trop ouvert | $BC^2 > AB^2 + AC^2$ : obtus | Exercices 2 et 6 |
| Contrôler une plaque rectangulaire | mesurer les deux diagonales | Exercice 3 |
| Contrôler un équerrage en atelier | triangle 3-4-5, au plus grand possible | Exercice 6 |
| Calculer la diagonale d'un pavé | Pythagore deux fois : fond, puis hauteur | Exercice 5 |
| Calculer une pièce coupée par une parallèle | Thalès dans le triangle, contrôle par Pythagore | Exercice 7 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Démontrer qu'un triangle est rectangle](https://youtu.be/puXyHcU5Awg)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Démontrer qu'un triangle n'est pas rectangle](https://youtu.be/8vexpFayTbI)
- [YouTube — théorème de Pythagore, 3ème](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+pythagore+3%C3%A8me+cours)
- [YouTube — réciproque du théorème de Pythagore](https://www.youtube.com/results?search_query=r%C3%A9ciproque+th%C3%A9or%C3%A8me+de+pythagore)
- [YouTube — démonstration de Pythagore par découpage](https://www.youtube.com/results?search_query=d%C3%A9monstration+pythagore+puzzle+carr%C3%A9s)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
