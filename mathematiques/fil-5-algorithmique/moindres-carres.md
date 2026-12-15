---
id: Timmy-MAT-ALG-MCAR-001
titre: Moindres carrés (F115) : ajuster une droite à des mesures
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, F115, moindres carrés, régression linéaire, étalonnage, résidus, capteur]
ordre: 4
resume: Quand les mesures sont bruitées, il n'y a plus d'équation exacte à résoudre ; on cherche la droite qui passe au plus près de tous les points, celle qui rend minimale la somme des carrés des écarts. À l'atelier, c'est l'étalonnage d'un capteur.
---

> **Fil rouge 5 (logique & algorithmique)** · **Fiche PPN : F115** · **Vient de** : [dichotomie](dichotomie.md) · [statistiques descriptives](../fil-4-statistiques/statistiques-descriptives.md) (fil 4) · [fonctions de référence et second degré](../fil-1-linearite/fonctions-reference-second-degre.md) (fil 1) · **Sert à** : [polynômes d'interpolation et d'ajustement](polynomes-interpolation-ajustement.md) · [estimation et tests](../fil-4-statistiques/estimation-tests-hypothese.md), [MSP et capabilité](../fil-4-statistiques/msp-capabilite.md) (fil 4), [mesure sur MMT](../fil-7-dimensionnel/mmt-incertitude-mesure.md) et [contrôle géométrique](../fil-7-dimensionnel/controle-geometrique-mmt.md) (fil 7), étalonnage

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.03 « Mathématiques appliquées et outils scientifiques » (statistiques) et R1.07 « Métrologie » ; repère : fiche F115 « Mathématiques : probabilités / statistiques » (statistique descriptive ; l'ajustement affine n'y est pas nommé) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

# Ce que la notion représente

## Des mesures qui ne s'alignent jamais tout à fait

<!-- zone-niveau mesures-presque-alignees : Première → BAC+1 -->
::: niveau Première
Pour étalonner un capteur de force, on lui applique des forces connues, 0, 100, 200 et 300 N, et on lit la tension qu'il affiche : 0 ; 1,52 ; 3,05 et 4,56 V.

On place ces quatre points dans un repère, la force en abscisse et la tension en ordonnée, comme pour un tableau de valeurs. Ces points isolés, qu'aucune courbe ne relie, forment ce qu'on appelle un **nuage de points**.

Si la tension était proportionnelle à la force, elle augmenterait de la même quantité à chaque palier de 100 N. Or elle augmente de 1,52 V, puis de 1,53 V, puis de 1,51 V : chaque lecture a une petite erreur. Les points sont **presque** alignés, mais aucune droite ne passe par les quatre.

On cherche donc la droite qui passe **au plus près** de tous les points à la fois. Il faut alors dire précisément ce que veut dire « au plus près ».
:::

::: niveau Terminale
Pour étalonner un capteur de force, on applique 0, 100, 200 et 300 N et on lit 0 ; 1,52 ; 3,05 et 4,56 V. En théorie, la tension est proportionnelle à la force, $U = aF$ : les quatre points placés dans un repère, la force en abscisse et la tension en ordonnée, devraient être **alignés**.

En pratique, les accroissements valent 1,52 V, 1,53 V puis 1,51 V au lieu d'être égaux : chaque lecture porte une petite erreur (bruit électrique, frottement, arrondi de l'appareil). Aucune droite ne passe par les quatre points : le problème n'a pas de solution exacte.

On cherche un **compromis** : la droite la plus proche de tous les points à la fois, en précisant ce que « la plus proche » veut dire.
:::

::: niveau BAC+1
Pour étalonner un capteur de force, on lui applique des efforts connus (0, 100, 200, 300 N) et on lit la tension qu'il donne. En théorie, la tension est proportionnelle à la force : les points devraient être **alignés**. En pratique, chaque lecture a une petite erreur (bruit électrique, frottement, arrondi de l'appareil) : les points sont **presque** alignés.

Aucune droite ne passe par tous les points. On ne peut donc plus « résoudre » ; on cherche la droite qui passe **au plus près** de tous les points à la fois. C'est un **compromis**, et il faut dire précisément ce qu'on appelle « au plus près ».
:::

::: facile
On mesure plusieurs points.
Les points sont presque sur une droite.
Une droite passe rarement par tous les points.
On cherche la droite la plus proche de tous les points.
:::

## Mesurer l'écart : le résidu

<!-- zone-niveau residu : Première → BAC+1 -->
::: niveau Première
Prenons quatre points simples, $(1 ; 2)$, $(2 ; 4{,}1)$, $(3 ; 5{,}9)$ et $(4 ; 8{,}2)$, et une droite. Pour chaque point, on calcule l'ordonnée du point moins l'ordonnée de la droite à la même abscisse : c'est l'écart **vertical**, appelé **résidu**. Il est positif si le point est au-dessus de la droite, négatif s'il est en dessous.

Additionner les résidus ne suffit pas. Pour la droite mal placée $y = 2{,}5x - 1{,}2$, ils valent 0,7 ; 0,3 ; −0,4 et −0,6 : leur somme est nulle, alors que la droite passe loin des points. On élève donc chaque résidu **au carré** : $0{,}49 + 0{,}09 + 0{,}16 + 0{,}36 = 1{,}1$.

Sur le dessin, chaque carré est tracé entre le point et la droite. La meilleure droite est celle dont la **surface totale des carrés** est la plus petite : d'où le nom de **moindres carrés**. Pour la droite $y = 2{,}04x - 0{,}05$, cette somme tombe à 0,042.
:::

::: niveau Terminale
Pour un point $(x_i ; y_i)$ et une droite $y = ax + b$, le **résidu** est l'écart vertical $e_i = y_i - (ax_i + b)$ : positif si le point est au-dessus de la droite, négatif s'il est en dessous.

La somme des résidus ne mesure rien. Pour les points $(1 ; 2)$, $(2 ; 4{,}1)$, $(3 ; 5{,}9)$, $(4 ; 8{,}2)$ et la droite mal placée $y = 2{,}5x - 1{,}2$, les résidus 0,7 ; 0,3 ; −0,4 et −0,6 ont une somme nulle. On additionne donc leurs carrés : $S = e_1^2 + e_2^2 + e_3^2 + e_4^2 = 1{,}1$.

On cherche les réels $a$ et $b$ qui rendent $S$ **minimale** : c'est un problème d'optimisation. Sur le dessin, $S$ est la surface totale des carrés, d'où le nom de **moindres carrés** ; pour $y = 2{,}04x - 0{,}05$, elle tombe à 0,042.
:::

::: niveau BAC+1
Pour chaque point, on mesure l'écart **vertical** entre la valeur mesurée et la valeur que donne la droite. C'est le **résidu**. Il est positif si le point est au-dessus de la droite, négatif s'il est en dessous.

On ne peut pas simplement additionner les résidus : les positifs et les négatifs se compenseraient, et une très mauvaise droite pourrait avoir une somme nulle. On les élève donc **au carré** avant d'additionner.

Géométriquement, chaque résidu devient un **carré** dessiné entre le point et la droite. On cherche la droite qui rend la **surface totale des carrés** la plus petite possible : d'où le nom de **moindres carrés**.
:::

![1. Une droite mal placée, y = 2,5x − 1,2 : les carrés des résidus sont grands, leur somme vaut 1,1. 2. La droite des moindres carrés, y = 2,04x − 0,05 : les carrés sont minuscules, leur somme vaut 0,042](img/mc-residus.svg)

::: facile
Pour chaque point, on mesure l'écart avec la droite.
Cet écart s'appelle le **résidu**.
On met chaque résidu au **carré**.
On additionne ces carrés.
On cherche la droite qui donne la plus petite somme.
:::

## Pourquoi le carré

<!-- zone-niveau pourquoi-le-carre : Première → BAC+1 -->
::: niveau Première
Le carré rend deux services. D'abord, un carré est toujours positif ou nul : les écarts au-dessus et au-dessous de la droite **ne se compensent plus**.

Ensuite, il punit les **gros écarts**. Avec la droite mal placée, le point situé 0,6 sous la droite est deux fois plus loin que celui situé 0,3 au-dessus, mais $(-0{,}6)^2 = 0{,}36$ vaut quatre fois $0{,}3^2 = 0{,}09$. La méthode réduit donc surtout les grands écarts.
:::

::: niveau Terminale
Le carré rend deux services. Un carré est positif ou nul, donc les résidus positifs et négatifs **ne se compensent plus**. Et les **gros écarts** pèsent plus lourd : un résidu doublé, de 0,3 à 0,6 en valeur absolue, a un carré quadruplé, de 0,09 à 0,36.

C'est le même choix que pour la variance d'une série : la moyenne des carrés des écarts à la moyenne.
:::

::: niveau BAC+1
Le carré rend service deux fois. Les écarts positifs et négatifs **ne se compensent plus**, puisqu'un carré est toujours positif. Et les **gros écarts** sont punis plus fort : un écart deux fois plus grand pèse quatre fois plus. C'est le même choix que pour l'écart type, au fil 4.
:::

```mermaid
flowchart TB
    M["Mesures<br/>bruitées"] --> R["Résidus<br/>écarts verticaux"]
    R --> C["Carrés<br/>des résidus"]
    C --> S["Somme<br/>minimale"]
    S --> D["Droite<br/>y = a x + b"]
    D --> I["Inverser :<br/>tension → force"]
```

> **À retenir** : la droite des moindres carrés est celle dont **la somme des carrés des résidus** est la plus petite. Elle passe toujours par le point moyen $(\bar{x} ; \bar{y})$, et sa pente se calcule avec les écarts aux moyennes.

::: facile
Un carré est toujours positif ou nul.
Les carrés ne se compensent donc pas.
Un grand écart donne un très grand carré.
La méthode corrige donc surtout les grands écarts.
:::

# Les formules

## La pente et l'ordonnée à l'origine

Pour $n$ points $(x_i ; y_i)$, on calcule d'abord les moyennes $\bar{x}$ et $\bar{y}$. La droite des moindres carrés $y = ax + b$ a pour pente

$$a = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$$

et pour ordonnée à l'origine

$$b = \bar{y} - a\,\bar{x}$$

Le numérateur, divisé par $n$, est la **covariance** de $x$ et $y$ ; le dénominateur, divisé par $n$, est la **variance** de $x$. La seconde formule dit que la droite passe par le **point moyen** $(\bar{x} ; \bar{y})$.

**Ce que cela représente.**

- **Données.** Les points $(1 \,;\, 2)$, $(2 \,;\, 4{,}1)$, $(3 \,;\, 5{,}9)$, $(4 \,;\, 8{,}2)$ et leur point moyen $(\bar{x} \,;\, \bar{y}) = (2{,}5 \,;\, 5{,}05)$, marqué d'une croix.
- **Méthode.** La croix découpe le plan en quatre quarts : en haut à droite ou en bas à gauche, $(x_i - \bar{x})(y_i - \bar{y}) > 0$ ; dans les deux autres, ce produit est $< 0$.
- **Résultat.** Les quatre produits sont positifs :

  $$(-1{,}5)(-3{,}05) = 4{,}575 \quad (-0{,}5)(-0{,}95) = 0{,}475 \quad 0{,}5 \times 0{,}85 = 0{,}425 \quad 1{,}5 \times 3{,}15 = 4{,}725$$

- **Interprétation.** Les points sont dans les quarts « positifs » : la pente est positive (dessin).

![Les quatre points autour du point moyen (2,5 ; 5,05) : ils sont tous dans les quarts en haut à droite et en bas à gauche, où le produit des écarts est positif ; produits 4,575 ; 0,475 ; 0,425 ; 4,725](img/mc-centre.svg)

## Pourquoi c'est un minimum : une parabole

Si on fait passer la droite par le point moyen et qu'on fait varier sa pente $a$, la somme des carrés des résidus $S(a)$ est un **polynôme du second degré** en $a$. Pour les quatre points ci-dessus :

$$S(a) = 0{,}042 + 5\,(a - 2{,}04)^2$$

**Ce que cela représente.**

- **Données.** La courbe de $S(a) = 0{,}042 + 5\,(a - 2{,}04)^2$, une **parabole** tournée vers le haut.
- **Méthode.** Un carré est positif ou nul, donc $S(a) \geq 0{,}042$, avec égalité pour $a = 2{,}04$.
- **Résultat.** Le sommet est $(2{,}04 \,;\, 0{,}042)$ ; la droite mal placée du premier dessin donne $S(2{,}5) = 0{,}042 + 5 \times 0{,}46^2 = 1{,}1$.
- **Interprétation.** La pente des moindres carrés est l'abscisse du sommet de cette parabole, comme au [second degré](../fil-1-linearite/fonctions-reference-second-degre.md).

![La somme des carrés S(a) = 0,042 + 5 (a − 2,04)² pour a de 1,4 à 2,7 : une parabole de sommet (2,04 ; 0,042) ; S(2) = 0,05 et S(2,5) = 1,1](img/mc-parabole.svg)

## La qualité de l'ajustement

On compare ce que la droite n'explique pas (la somme des carrés des résidus) à la dispersion totale des $y_i$ autour de leur moyenne. C'est le **coefficient de détermination** :

$$r^2 = 1 - \frac{\sum \big(y_i - (a x_i + b)\big)^2}{\sum (y_i - \bar{y})^2}$$

Il est compris entre 0 et 1. Plus il est proche de 1, plus les points sont proches de la droite.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $a$ | pente : sensibilité | 0,01521 V par newton |
| $b$ | ordonnée à l'origine : décalage | tension à vide d'un capteur |
| $y_i - (a x_i + b)$ | résidu | erreur de linéarité en un point |
| $r^2$ | qualité de l'ajustement | 0,99999 pour un bon capteur |
| $F = \frac{U - b}{a}$ | droite inversée | lire une force à partir d'une tension |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dichotomie :<br/>résoudre"] --> M["Moindres carrés :<br/>ajuster"]
    S["Moyenne, variance<br/>(fil 4)"] --> M
    P["Parabole<br/>(fil 1)"] --> M
    M --> E["Estimation<br/>(fil 4)"]
    M --> Q["MSP,<br/>métrologie"]
```

Les cours précédents du fil **résolvaient** : [remonter une formule](equations-calcul-litteral.md) exactement, [boucler](algorithmique-boucles.md) par essais, [couper en deux](dichotomie.md). Ici, la question change : il n'y a **pas** de solution exacte, il y a un compromis optimal. Les outils viennent d'ailleurs : la moyenne et la variance des [statistiques descriptives](../fil-4-statistiques/statistiques-descriptives.md), et la parabole du [second degré](../fil-1-linearite/fonctions-reference-second-degre.md).

Ce cours est le point d'arrivée du fil 5 et le pont vers le fil 4. Une pente obtenue par moindres carrés est une **estimation** : l'[estimation et les tests](../fil-4-statistiques/estimation-tests-hypothese.md) diront à quel point on peut lui faire confiance. Et la [MSP](../fil-4-statistiques/msp-capabilite.md) utilise des droites de tendance pour repérer la dérive d'une machine.

# Exemple travaillé

**Étalonner un capteur de force.** On applique des forces connues et on lit la tension :

| Force $F$ (N) | 0 | 100 | 200 | 300 |
|---|---|---|---|---|
| Tension $U$ (V) | 0,00 | 1,52 | 3,05 | 4,56 |

On cherche la droite $U = aF + b$, puis la force qui correspond à une lecture de 2,40 V.

**Étape 1, les moyennes.**

$$\bar{F} = \frac{0 + 100 + 200 + 300}{4} = 150 \text{ N} \qquad \bar{U} = \frac{0 + 1{,}52 + 3{,}05 + 4{,}56}{4} = 2{,}2825 \text{ V}$$

**Étape 2, les écarts aux moyennes et leurs produits.**

| $F_i - \bar{F}$ | −150 | −50 | +50 | +150 |
|---|---|---|---|---|
| $U_i - \bar{U}$ | −2,2825 | −0,7625 | +0,7675 | +2,2775 |
| produit | 342,375 | 38,125 | 38,375 | 341,625 |
| $(F_i - \bar{F})^2$ | 22 500 | 2 500 | 2 500 | 22 500 |

La somme des produits vaut 760,5 ; la somme des carrés vaut 50 000.

**Étape 3, la pente et l'ordonnée à l'origine.**

$$a = \frac{760{,}5}{50\,000} = 0{,}01521 \text{ V/N}$$

$$b = 2{,}2825 - 0{,}01521 \times 150 = 0{,}001 \text{ V}$$

La droite d'étalonnage est $U = 0{,}01521\,F + 0{,}001$.

**Étape 4, inverser la droite** (le geste du premier cours du fil). Pour une lecture $U = 2{,}40$ V :

$$F = \frac{U - b}{a} = \frac{2{,}40 - 0{,}001}{0{,}01521} \approx 157{,}7 \text{ N}$$

**Étape 5, vérifier.** Le point moyen est sur la droite : $0{,}01521 \times 150 + 0{,}001 = 2{,}2825$ ✓. Les résidus valent −0,001 ; −0,002 ; +0,007 ; −0,004 V, et leur somme est nulle, comme toujours avec les moindres carrés.

```python run
F = [0, 100, 200, 300]
U = [0.00, 1.52, 3.05, 4.56]
n = len(F)
mF, mU = sum(F) / n, sum(U) / n
sxy = sum((f - mF) * (u - mU) for f, u in zip(F, U))
sxx = sum((f - mF) ** 2 for f in F)
a = sxy / sxx
b = mU - a * mF
res = [u - (a * f + b) for f, u in zip(F, U)]
r2 = 1 - sum(r * r for r in res) / sum((u - mU) ** 2 for u in U)
print(f"U = {a:.5f} F + {b:.4f}   r² = {r2:.6f}")
print(f"U = 2,40 V  ->  F = {(2.40 - b) / a:.1f} N")
```

![1. Les quatre points d'étalonnage et la droite U = 0,01521 F + 0,001. 2. Zoom de 140 à 165 N : le point moyen (150 ; 2,2825), marqué d'une croix, est sur la droite ; la lecture U = 2,40 V, un peu plus haut, renvoyée sur la droite donne F ≈ 157,7 N](img/mc-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Les points sont si proches de la droite qu'on ne voit pas les résidus (le plus grand vaut 7 mV).
- **Panneau 2.** Zoom sur le rectangle violet : la droite passe par le point moyen $(150 \,;\, 2{,}2825)$, marqué d'une croix.
- **Lecture.** On part de $U = 2{,}40$ V, on rejoint la droite, on descend : $F = (2{,}40 - 0{,}001) / 0{,}01521 \approx 157{,}7$ N.
- **Interprétation.** C'est la droite lue **à l'envers**. Le point moyen n'est pas la lecture : $157{,}7 - 150 \approx 7{,}7$ N d'écart.

**Étape 6, interpréter.** Le coefficient $r^2 \approx 0{,}999994$ dit que le capteur est presque parfaitement linéaire sur 0 à 300 N. Le décalage $b = 0{,}001$ V correspond à

$$\frac{0{,}001}{0{,}01521} \approx 0{,}07\text{ N}$$

négligeable ici. L'exercice 3 montre un capteur où il ne l'est plus.

# Pièges classiques

> **Piège classique** : échanger les axes. Ajuster $U$ en fonction de $F$ minimise les écarts **verticaux** en tension ; ajuster $F$ en fonction de $U$ minimise les écarts en force, et donne une droite **un peu différente** quand les points ne sont pas parfaitement alignés.
>
> On met en $x$ la grandeur qu'on impose (la force connue), en $y$ celle qu'on mesure (la tension).

> **Piège n°2** : extrapoler hors de la plage. $r^2 \approx 0{,}99999$ sur 0 à 300 N ne dit rien de ce qui se passe à 500 N : le capteur peut saturer. La droite d'étalonnage ne vaut **que** sur la plage étalonnée.

> **Piège n°3** : forcer $b = 0$. Un capteur n'a jamais exactement 0 V à vide. Imposer une droite qui passe par l'origine, « parce que c'est plus simple », reporte ce décalage dans la pente et fausse **toutes** les mesures. On laisse les moindres carrés calculer $b$, puis on décide s'il est négligeable.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Estimer, puis calculer

On a relevé les points $(1 ; 2)$, $(2 ; 4{,}1)$, $(3 ; 5{,}9)$, $(4 ; 8{,}2)$.

1. Estimer la pente à vue, à partir du premier et du dernier point.
2. Calculer la droite des moindres carrés.

**Solution**

1. **À vue.** Du premier au dernier point, $y$ monte de $8{,}2 - 2 = 6{,}2$ quand $x$ avance de 3 :

   $$a \approx \frac{6{,}2}{3} \approx 2{,}07$$

2. **Par la formule.** Les moyennes valent $\bar{x} = 2{,}5$ et $\bar{y} = 5{,}05$. Les produits des écarts sont :

   $$(-1{,}5)(-3{,}05) = 4{,}575 \qquad (-0{,}5)(-0{,}95) = 0{,}475$$

   $$(0{,}5)(0{,}85) = 0{,}425 \qquad (1{,}5)(3{,}15) = 4{,}725$$

   Leur somme vaut 10,2, et $\sum (x_i - \bar{x})^2 = 2{,}25 + 0{,}25 + 0{,}25 + 2{,}25 = 5$ :

   $$a = \frac{10{,}2}{5} = 2{,}04 \qquad b = 5{,}05 - 2{,}04 \times 2{,}5 = -0{,}05$$

   La droite est $y = 2{,}04x - 0{,}05$. L'estimation à vue, $6{,}2 / 3 \approx 2{,}07$, s'écarte d'environ 1,3 % de la pente calculée : estimer avant de calculer permet de repérer une erreur de saisie.

::: demonstration

**Données.** Les points $(1 ; 2)$, $(2 ; 4{,}1)$, $(3 ; 5{,}9)$, $(4 ; 8{,}2)$.

**On cherche.** La droite d'ajustement $y = ax + b$ par la méthode des moindres carrés.

**Raisonnement.** Démonstration directe : le point moyen et les sommes des écarts donnent $a$, puis $b$.

**Étape 1.** Le point moyen a pour coordonnées $\bar{x} = 2{,}5$ et :

$$\bar{y} = \frac{2 + 4{,}1 + 5{,}9 + 8{,}2}{4} = 5{,}05$$

**Étape 2.** $\sum (x_i - \bar{x})(y_i - \bar{y}) = 4{,}575 + 0{,}475 + 0{,}425 + 4{,}725 = 10{,}2$ et $\sum (x_i - \bar{x})^2 = 5$, donc :

$$a = \frac{10{,}2}{5} = 2{,}04$$

**Étape 3.** La droite passe par le point moyen :

$$b = \bar{y} - a\bar{x} = 5{,}05 - 5{,}1 = -0{,}05$$

**Conclusion.** La droite des moindres carrés a pour équation $y = 2{,}04x - 0{,}05$.

:::

```python run
x = [1, 2, 3, 4]
y = [2, 4.1, 5.9, 8.2]
mx, my = sum(x) / 4, sum(y) / 4
sxy = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
sxx = sum((xi - mx) ** 2 for xi in x)
a = sxy / sxx
b = my - a * mx
print("pente à vue :", round((8.2 - 2) / 3, 2))
print(f"y = {a:.2f} x {b:+.2f}")
print("résidus :", [round(yi - (a * xi + b), 2) for xi, yi in zip(x, y)])
```

![Les quatre points, la droite des moindres carrés y = 2,04x − 0,05 en bleu et la droite à vue passant par le premier et le dernier point, de pente ≈ 2,07, en pointillés ; les résidus 0,01 ; 0,07 ; −0,17 ; 0,09](img/mc-graphe-ex1.svg)

**Sur le graphe.**

- **Droite à vue.** En pointillés, elle passe exactement par le premier et le dernier point, mais ignore les deux du milieu.
- **Droite des moindres carrés.** En bleu, elle ne passe par aucun point : elle tient compte des quatre.
- **Plus grand résidu.** Au point $(3 \,;\, 5{,}9)$ : $5{,}9 - (2{,}04 \times 3 - 0{,}05) = -0{,}17$, sous la droite.
- **Interprétation.** La meilleure droite n'est pas celle qui touche le plus de points.

## Exercice 2 — Juger un étalonnage par ses résidus

On reprend le capteur de l'exemple travaillé, dont la droite est $U = 0{,}01521\,F + 0{,}001$.

1. Calculer les quatre résidus et vérifier que leur somme est nulle.
2. Calculer $r^2$.
3. Les résidus montrent-ils une tendance (une courbure) ?

**Solution**

1. **Résidus.** Mesure moins valeur de la droite :

   | $F$ (N) | 0 | 100 | 200 | 300 |
   |---|---|---|---|---|
   | droite (V) | 0,001 | 1,522 | 3,043 | 4,564 |
   | résidu (mV) | −1 | −2 | +7 | −4 |

   $$-1 - 2 + 7 - 4 = 0 \;✓$$

2. **$r^2$.** La somme des carrés des résidus vaut $(1 + 4 + 49 + 16) \times 10^{-6} = 7 \times 10^{-5}$ V². La dispersion totale vaut $\sum (U_i - \bar{U})^2 = 2{,}2825^2 + 0{,}7625^2 + 0{,}7675^2 + 2{,}2775^2 \approx 11{,}567$ V² :

   $$r^2 = 1 - \frac{7 \times 10^{-5}}{11{,}567} \approx 0{,}999994$$

3. **Tendance.** Les signes alternent sans ordre (−, −, +, −) et restent sous 10 mV : pas de courbure visible. Si les résidus dessinaient un arc (négatifs aux bouts, positifs au milieu), le capteur ne serait pas linéaire, même avec un $r^2$ très proche de 1.

::: demonstration

**Données.** Les mesures $(0 ; 0)$, $(100 ; 1{,}52)$, $(200 ; 3{,}05)$, $(300 ; 4{,}56)$ ($F$ en N, $U$ en V) et la droite $U = 0{,}01521\,F + 0{,}001$.

**On cherche.** Les résidus, leur somme et le coefficient de détermination $r^2$.

**Raisonnement.** Démonstration directe : on calcule chaque résidu, puis la somme de leurs carrés donne $r^2$.

**Étape 1.** Le résidu est $e_i = U_i - (0{,}01521\,F_i + 0{,}001)$, soit $-0{,}001$ ; $-0{,}002$ ; $+0{,}007$ ; $-0{,}004$ V. Leur somme est nulle, car la droite passe par le point moyen.

**Étape 2.** La somme des carrés des résidus vaut :

$$\sum e_i^2 = (1 + 4 + 49 + 16) \times 10^{-6} = 7 \times 10^{-5} \text{ V}^2$$

**Étape 3.** Avec $\sum (U_i - \bar{U})^2 \approx 11{,}567$ V² :

$$r^2 = 1 - \frac{7 \times 10^{-5}}{11{,}567} \approx 0{,}999994$$

**Conclusion.** Les résidus valent −1, −2, +7 et −4 mV, de somme nulle, sans tendance, et $r^2 \approx 0{,}999994$ : l'ajustement affine est validé.

:::

```python run
F = [0, 100, 200, 300]
U = [0.000, 1.520, 3.050, 4.560]
res = [u - (0.01521 * f + 0.001) for f, u in zip(F, U)]
print("résidus (mV) :", [round(1000 * r) for r in res], " somme (mV) :", round(1000 * sum(res)))
mU = sum(U) / 4
r2 = 1 - sum(r * r for r in res) / sum((u - mU) ** 2 for u in U)
print("r² =", round(r2, 6))
```

![Les résidus du capteur en millivolts, en fonction de la force : −1, −2, +7, −4 mV, sans tendance ; la ligne zéro est la droite d'étalonnage](img/mc-graphe-ex2.svg)

**Sur le graphe.**

- **Loupe.** La droite devient l'axe horizontal ; on voit les écarts en millivolts : −1, −2, +7, −4.
- **Allure.** Ils sont petits et dispersés au hasard autour de zéro, sans tendance.
- **Interprétation.** C'est le signe d'un bon ajustement : on juge un étalonnage sur ce graphe, et non sur $r^2$ seul.

## Exercice 3 — Étalonner une cellule de charge (exercice pivot : métrologie)

**Énoncé.** Une cellule de charge (un pont de jauges) équipe un banc d'essai de traction. On l'étalonne avec des masses étalons et on relève :

| $F$ (N) | 0 | 250 | 500 | 750 |
|---|---|---|---|---|
| $U$ (V) | 0,02 | 2,03 | 4,01 | 6,04 |

Le cahier des charges impose une **erreur de linéarité** (le plus grand résidu, converti en newtons) inférieure à 0,5 % de la pleine échelle, 750 N.

![1. La cellule de charge sous le banc, les masses étalons, le pont de jauges et le voltmètre. 2. La chaîne : force F, tension U = a F + b, puis force lue F = (U − b) / a](img/mc-cellule.svg)

1. Calculer la droite des moindres carrés $U = aF + b$.
2. Quelle force correspond à une lecture de 3,10 V ?
3. Que vaut le décalage à vide, en newtons ?
4. Le capteur respecte-t-il le cahier des charges ?

**Solution**

1. **La droite.** Les moyennes valent $\bar{F} = 375$ N et $\bar{U} = 3{,}025$ V. Les produits des écarts :

   $$(-375)(-3{,}005) = 1126{,}875 \qquad (-125)(-0{,}995) = 124{,}375$$

   $$(125)(0{,}985) = 123{,}125 \qquad (375)(3{,}015) = 1130{,}625$$

   Leur somme vaut 2505, et $\sum (F_i - \bar{F})^2 = 2 \times (375^2 + 125^2) = 312\,500$ :

   $$a = \frac{2505}{312\,500} = 0{,}008016 \text{ V/N}$$

   La droite passe par le point moyen, donc $b = \bar{U} - a\,\bar{F}$ :

   $$b = 3{,}025 - 0{,}008016 \times 375 = 0{,}019 \text{ V}$$

2. **Lecture.** On inverse la droite :

   $$F = \frac{3{,}10 - 0{,}019}{0{,}008016} \approx 384{,}4 \text{ N}$$

3. **Décalage à vide.** À force nulle, le capteur donne 0,019 V, ce qui correspond à

   $$\frac{0{,}019}{0{,}008016} \approx 2{,}4 \text{ N}$$

   C'est le poids des pièces montées sur la cellule, ou une dérive de l'électronique. On le compense par une tare, mais il doit figurer sur la fiche d'étalonnage.

4. **Linéarité.** Les résidus valent +1, +7, −17 et +9 mV. Le plus grand, −17 mV, correspond à

   $$\frac{0{,}017}{0{,}008016} \approx 2{,}12 \text{ N}$$

   On divise par l'étendue de mesure, 750 N, pour obtenir l'erreur de linéarité relative :

   $$\frac{2{,}12}{750} \approx 0{,}28\,\%$$

   de la pleine échelle. C'est sous 0,5 % : **le capteur est conforme**, avec une marge. On retient la droite $U = 0{,}008016\,F + 0{,}019$ et on note sur la fiche la sensibilité (8,016 mV/N), le décalage (≈ 2,4 N) et l'erreur de linéarité (≈ 0,28 %).

::: demonstration

**Données.** $F$ (N) : 0 ; 250 ; 500 ; 750 et $U$ (V) : 0,02 ; 2,03 ; 4,01 ; 6,04 ; erreur de linéarité admise : 0,5 % de 750 N.

**On cherche.** La droite $U = aF + b$, la force lue pour 3,10 V, le décalage à vide et l'erreur de linéarité.

**Raisonnement.** Démonstration directe : la droite des moindres carrés, puis sa lecture inverse et son plus grand résidu.

**Étape 1.** $\bar{F} = 375$ N, $\bar{U} = 3{,}025$ V, $\sum (F_i - \bar{F})(U_i - \bar{U}) = 2505$ et $\sum (F_i - \bar{F})^2 = 312\,500$, donc :

$$a = \frac{2505}{312\,500} = 0{,}008016 \text{ V/N}$$

La droite passe par le point moyen, donc $b = \bar{U} - a\,\bar{F}$ :

$$b = 3{,}025 - 0{,}008016 \times 375 = 0{,}019 \text{ V}$$

**Étape 2.** Pour $U = 3{,}10$ V :

$$F = \frac{U - b}{a} = \frac{3{,}081}{0{,}008016} \approx 384{,}4 \text{ N}$$

**Étape 3.** À vide, le décalage vaut :

$$\frac{b}{a} = \frac{0{,}019}{0{,}008016} \approx 2{,}4 \text{ N}$$

**Étape 4.** Le plus grand résidu, en valeur absolue, vaut 0,017 V (à 500 N), soit :

$$\frac{0{,}017}{0{,}008016} \approx 2{,}12 \text{ N}$$

On divise par l'étendue de mesure, 750 N, pour obtenir l'erreur de linéarité relative :

$$\frac{2{,}12}{750} \approx 0{,}0028$$

c'est-à-dire ≈ 0,28 % de la pleine échelle, inférieur à 0,5 %.

**Conclusion.** $U = 0{,}008016\,F + 0{,}019$ ; 3,10 V correspond à ≈ 384,4 N ; le décalage à vide vaut ≈ 2,4 N ; l'erreur de linéarité, ≈ 0,28 %, respecte le cahier des charges : le capteur est conforme.

:::

```python run
F = [0, 250, 500, 750]
U = [0.02, 2.03, 4.01, 6.04]
mF, mU = sum(F) / 4, sum(U) / 4
a = sum((f - mF) * (u - mU) for f, u in zip(F, U)) / sum((f - mF) ** 2 for f in F)
b = mU - a * mF
res = [u - (a * f + b) for f, u in zip(F, U)]
print(f"U = {a:.6f} F + {b:.3f}")
print("lecture 3,10 V :", round((3.10 - b) / a, 1), "N")
print("décalage à vide :", round(b / a, 1), "N")
print("résidus (mV) :", [round(1000 * r) for r in res])
e = max(abs(r) for r in res) / a
print("erreur de linéarité :", round(e, 2), "N, soit", round(100 * e / 750, 2), "%")
```

![Les quatre points d'étalonnage de la cellule et la droite U = 0,008016 F + 0,019 ; le décalage 0,019 V à F = 0 ; la lecture 3,10 V donne ≈ 384,4 N ; en encart, les résidus +1, +7, −17, +9 mV](img/mc-graphe-ex3.svg)

**Sur le graphe.**

- **Décalage.** La droite ne passe pas par l'origine : $U(0) = b = 0{,}019$ V, le décalage de la question 3.
- **Lecture.** $F = (3{,}10 - 0{,}019) / 0{,}008016 \approx 384{,}4$ N.
- **Encart.** Il grossit les résidus : le point à 500 N est 17 mV sous la droite.
- **Interprétation.** C'est ce point qui fixe l'erreur de linéarité.

**Un étalonnage, ce n'est pas seulement une droite : c'est une sensibilité, un décalage et une erreur de linéarité, chacun converti dans l'unité de la grandeur mesurée.**

# Ce qu'il faut retenir

- Des mesures bruitées n'ont pas de solution exacte : on ajuste la droite qui minimise la somme des carrés des résidus.
- La pente et l'ordonnée à l'origine :
  - $\boldsymbol{a = \dfrac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}}$
  - $\boldsymbol{b = \bar{y} - a\,\bar{x}}$
- La qualité de l'ajustement :
  - $\boldsymbol{r^2 = 1 - \dfrac{\sum \text{résidus}^2}{\sum (y_i - \bar{y})^2}}$
- Une droite d'étalonnage s'utilise à l'envers :
  - $\boldsymbol{F = \dfrac{U - b}{a}}$
- Image mentale : les carrés dessinés entre chaque point et la droite ; la bonne droite est celle dont les carrés ont la plus petite surface totale.
- En GMP : étalonnage de capteurs, métrologie, droites de tendance en MSP.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Ajuster une droite | $a = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$, $b = \bar{y} - a\bar{x}$ | Exemple travaillé, exercice 1 |
| Lire une grandeur à partir du capteur | $F = \frac{U - b}{a}$ | Exemple travaillé, exercice 3 |
| Juger l'ajustement | $r^2$ et graphe des résidus | Exercice 2 |
| Chiffrer un décalage à vide | $\frac{b}{a}$ dans l'unité mesurée | Exercice 3 |
| Chiffrer l'erreur de linéarité | plus grand résidu ÷ $a$, en % de la pleine échelle | Exercice 3 |

# Ressources et liens

- [YouTube — méthode des moindres carrés, ajustement affine](https://www.youtube.com/results?search_query=m%C3%A9thode+des+moindres+carr%C3%A9s+ajustement+affine)
- [YouTube — étalonnage d'un capteur, droite d'étalonnage](https://www.youtube.com/results?search_query=%C3%A9talonnage+capteur+droite+d%27%C3%A9talonnage)
- [Revisetonbut.fr — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
