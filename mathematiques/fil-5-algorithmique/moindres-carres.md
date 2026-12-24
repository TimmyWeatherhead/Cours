---
id: Timmy-MAT-ALG-MCAR-001
titre: Moindres carrés (F115) : ajuster une droite à des mesures
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, F115, moindres carrés, régression linéaire, étalonnage, résidus, capteur]
metiers: [Maintenance, Qualité, Méthodes, Développement avec l'IA]
ordre: 4
resume: Des mesures ne tombent presque jamais toutes sur une même droite. Ce cours apprend à calculer la droite qui passe au plus près de tous les points, puis à juger si elle est bonne. On s'en sert pour étalonner un capteur, prévoir l'usure d'un outil ou suivre une dérive.
---

> **Fil rouge 5 (logique & algorithmique)** · **Fiche PPN : F115** · **Vient de** : [dichotomie](dichotomie.md) · [statistiques descriptives](../fil-4-statistiques/statistiques-descriptives.md) (fil 4) · [fonctions de référence et second degré](../fil-1-linearite/fonctions-reference-second-degre.md) (fil 1) · **Sert à** : [polynômes d'interpolation et d'ajustement](polynomes-interpolation-ajustement.md) · [estimation et tests](../fil-4-statistiques/estimation-tests-hypothese.md), [maîtrise statistique des processus (MSP) et capabilité](../fil-4-statistiques/msp-capabilite.md) (fil 4), [mesure sur machine à mesurer tridimensionnelle (MMT)](../fil-7-dimensionnel/mmt-incertitude-mesure.md) et [contrôle géométrique](../fil-7-dimensionnel/controle-geometrique-mmt.md) (fil 7), étalonnage

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.03 « Mathématiques appliquées et outils scientifiques » (statistiques) et R1.07 « Métrologie » ; repère : fiche F115 « Mathématiques : probabilités / statistiques » (statistique descriptive ; l'ajustement affine n'y est pas nommé) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

**À la fin de ce cours, vous saurez :**

- calculer la droite des moindres carrés d'une série de points (exercices 1 et 2) ;
- juger un ajustement avec ses résidus et son coefficient $r^2$ (exercice 3) ;
- choisir un modèle adapté : droite par l'origine, loi en puissance (exercices 4 et 5) ;
- étalonner un capteur et l'utiliser pour lire une force (exercices 3 et 6) ;
- prévoir une dérive avec une marge de sécurité (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des mesures qui ne s'alignent jamais tout à fait

<!-- zone-niveau mesures-presque-alignees : Première → BAC+1 -->
::: niveau Première
Un capteur de force traduit une force en tension électrique. Pour savoir lire cette tension, on l'**étalonne** : on lui applique des forces connues, 0, 100, 200 et 300 N. On lit alors 0 ; 1,52 ; 3,05 et 4,56 V.

On place ces quatre points dans un repère, la force en abscisse et la tension en ordonnée, comme pour un tableau de valeurs. Ces points isolés, qu'aucune courbe ne relie, forment ce qu'on appelle un **nuage de points**.

Si la tension était proportionnelle à la force, elle augmenterait de la même quantité à chaque palier de 100 N. Or elle augmente de 1,52 V, puis de 1,53 V, puis de 1,51 V : chaque lecture a une petite erreur. Les points sont **presque** alignés, mais aucune droite ne passe par les quatre.

On cherche donc la droite qui passe **au plus près** de tous les points à la fois. Il faut alors dire précisément ce que veut dire « au plus près ».
:::

::: niveau Terminale
**Étalonner** un capteur de force, c'est lui appliquer des forces connues et noter la tension qu'il donne. Pour 0, 100, 200 et 300 N, on lit 0 ; 1,52 ; 3,05 et 4,56 V.

En théorie, la tension est proportionnelle à la force, $U = aF$. On place la force en abscisse et la tension en ordonnée : les quatre points devraient être **alignés**.

En pratique, les accroissements valent 1,52 V, 1,53 V puis 1,51 V au lieu d'être égaux. Chaque lecture porte une petite erreur : bruit électrique, frottement, arrondi de l'appareil. Aucune droite ne passe par les quatre points : le problème n'a pas de solution exacte.

On cherche un **compromis** : la droite la plus proche de tous les points à la fois, en précisant ce que « la plus proche » veut dire.
:::

::: niveau BAC+1
**Étalonner** un capteur de force, c'est lui appliquer des forces connues et noter la tension qu'il donne. Pour 0, 100, 200 et 300 N, on lit 0 ; 1,52 ; 3,05 et 4,56 V.

En théorie, la tension est proportionnelle à la force : les points devraient être **alignés**. En pratique, chaque lecture a une petite erreur (bruit électrique, frottement, arrondi de l'appareil) : les points sont **presque** alignés.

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

> **À retenir** :
>
> - **Résidu.** C'est l'écart vertical entre un point et la droite.
> - **Droite des moindres carrés.** Parmi toutes les droites, c'est celle dont la somme des carrés des résidus est la plus petite.
> - **Point moyen.** Elle passe toujours par le point $(\bar{x} \,; \bar{y})$, dont les coordonnées sont les deux moyennes.

::: facile
Un carré est toujours positif ou nul.
Les carrés ne se compensent donc pas.
Un grand écart donne un très grand carré.
La méthode corrige donc surtout les grands écarts.
:::

# Les formules

## La pente et l'ordonnée à l'origine

Pour $n$ points $(x_i ; y_i)$ dont les abscisses ne sont pas toutes égales, on calcule d'abord les moyennes $\bar{x}$ et $\bar{y}$. La droite des moindres carrés $y = ax + b$ a pour pente

$$a = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$$

et pour ordonnée à l'origine

$$b = \bar{y} - a\,\bar{x}$$

- $x_i$ et $y_i$ : l'abscisse et l'ordonnée du point numéro $i$ ;
- $\bar{x}$ et $\bar{y}$ (« x barre » et « y barre ») : les moyennes des abscisses et des ordonnées ;
- $\sum$ (lettre grecque « sigma ») : on additionne pour tous les points.

Le numérateur, divisé par $n$, est la **covariance** de $x$ et $y$ : elle est positive si $x$ et $y$ augmentent plutôt ensemble. Le dénominateur, divisé par $n$, est la **variance** de $x$. La seconde formule dit que la droite passe par le **point moyen** $(\bar{x} ; \bar{y})$.

Par exemple, les points $(0 \,; 0)$, $(1 \,; 2)$ et $(2 \,; 1)$ ont pour moyennes $\bar{x} = 1$ et $\bar{y} = 1$. La somme des produits vaut $1 + 0 + 0 = 1$ et celle des carrés $1 + 0 + 1 = 2$. Donc $a = 1 / 2 = 0{,}5$ et $b = 1 - 0{,}5 \times 1 = 0{,}5$.

**Ce que cela représente.**

- **Données.** Les points $(1 \,;\, 2)$, $(2 \,;\, 4{,}1)$, $(3 \,;\, 5{,}9)$, $(4 \,;\, 8{,}2)$ et leur point moyen $(\bar{x} \,;\, \bar{y}) = (2{,}5 \,;\, 5{,}05)$, marqué d'une croix.
- **Méthode.** La croix découpe le plan en quatre quarts : en haut à droite ou en bas à gauche, $(x_i - \bar{x})(y_i - \bar{y}) > 0$ ; dans les deux autres, ce produit est $< 0$.
- **Résultat.** Les quatre produits sont positifs :

  $$(-1{,}5)(-3{,}05) = 4{,}575 \quad (-0{,}5)(-0{,}95) = 0{,}475 \quad 0{,}5 \times 0{,}85 = 0{,}425 \quad 1{,}5 \times 3{,}15 = 4{,}725$$

- **Interprétation.** Les points sont dans les quarts « positifs » : la pente est positive (dessin).

![Les quatre points autour du point moyen (2,5 ; 5,05) : ils sont tous dans les quarts en haut à droite et en bas à gauche, où le produit des écarts est positif ; produits 4,575 ; 0,475 ; 0,425 ; 4,725](img/mc-centre.svg)

::: demonstration La pente et l'ordonnée à l'origine

**Données.** $n$ points $(x_i \,;\, y_i)$, dont les abscisses ne sont pas toutes égales, et la somme des carrés des résidus $S(a, b) = \sum (y_i - a\,x_i - b)^2$.

**On cherche.** Les nombres $a$ et $b$ qui rendent $S(a, b)$ minimale.

**Raisonnement.** Démonstration directe : on écrit tout avec les écarts aux moyennes, pour séparer $S$ en deux morceaux que l'on minimise l'un après l'autre.

**Étape 1, les écarts aux moyennes.** On pose $X_i = x_i - \bar{x}$ et $Y_i = y_i - \bar{y}$. La somme des écarts à une moyenne est nulle : $\sum X_i = 0$ et $\sum Y_i = 0$. On note aussi $d = \bar{y} - a\,\bar{x} - b$.

:::: calcul Séparer S en deux morceaux
- [3] On remplace $x_i$ par $X_i + \bar{x}$ et $y_i$ par $Y_i + \bar{y}$ dans un résidu :

  $$y_i - a\,x_i - b = (Y_i - a\,X_i) + d$$

- [4] On développe le carré, puis on additionne les $n$ points :

  $$S(a, b) = \sum (Y_i - a\,X_i)^2 + 2d \sum (Y_i - a\,X_i) + n\,d^2$$

- [4] La somme du milieu est nulle, car $\sum Y_i = 0$ et $\sum X_i = 0$.
- [1] Il reste deux morceaux positifs ou nuls :

  $$S(a, b) = \sum (Y_i - a\,X_i)^2 + n\,d^2$$

::::

**Étape 2, choisir $b$.** Seul le second morceau dépend de $b$. Il est le plus petit possible quand $d = 0$, c'est-à-dire :

$$b = \bar{y} - a\,\bar{x}$$

La droite passe donc par le point moyen.

**Étape 3, choisir $a$.** Il reste à minimiser le premier morceau.

:::: calcul Le minimum en a
- [3] On développe, et on range selon les puissances de $a$ :

  $$\sum (Y_i - a\,X_i)^2 = a^2 \sum X_i^2 - 2a \sum X_i Y_i + \sum Y_i^2$$

- [4] C'est un polynôme du second degré en $a$. Son coefficient dominant, $\sum X_i^2$, est strictement positif, car les abscisses ne sont pas toutes égales : la parabole est tournée vers le haut.
- [4] Son minimum est au sommet, d'abscisse $-\frac{B}{2A}$ avec $A = \sum X_i^2$ et $B = -2\sum X_i Y_i$ :

  $$a = \frac{2\sum X_i Y_i}{2\sum X_i^2}$$

- [1] On simplifie par 2 et on revient aux écarts :

  $$a = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$$

::::

**Conclusion.** Il existe une seule droite des moindres carrés, et ses coefficients sont ceux de la formule. La pente $a$ a l'unité de $y$ divisée par celle de $x$ ; $b$ a l'unité de $y$.

**Source.** [Chantal Menini, *Séries statistiques à deux variables numériques*, préparation au Capes, université de Bordeaux, 2015, partie « Ajustement affine par la méthode des moindres carrés »](https://www.math.u-bordeaux.fr/~cmenini/ressourcesCapes/expose11.pdf), avec la même preuve par le sommet d'une parabole

:::

## Pourquoi c'est un minimum : une parabole

On fait passer la droite par le point moyen et on fait varier sa pente $a$. La somme des carrés des résidus $S(a)$ est alors un **polynôme du second degré** en $a$ :

$$S(a) = S(\hat{a}) + (a - \hat{a})^2 \sum (x_i - \bar{x})^2$$

- $\hat{a}$ (« a chapeau ») : la pente des moindres carrés, donnée par la formule précédente ;
- $S(\hat{a})$ : la plus petite somme possible.

Par exemple, pour les quatre points du dessin précédent, $\hat{a} = 2{,}04$ et $S(\hat{a}) = 0{,}042$ :

$$S(a) = 0{,}042 + 5\,(a - 2{,}04)^2$$

**Ce que cela représente.**

- **Données.** La courbe de $S(a) = 0{,}042 + 5\,(a - 2{,}04)^2$, une **parabole** tournée vers le haut.
- **Méthode.** Un carré est positif ou nul, donc $S(a) \geq 0{,}042$, avec égalité pour $a = 2{,}04$.
- **Résultat.** Le sommet est $(2{,}04 \,;\, 0{,}042)$ ; la droite mal placée du premier dessin donne $S(2{,}5) = 0{,}042 + 5 \times 0{,}46^2 = 1{,}1$.
- **Interprétation.** La pente des moindres carrés est l'abscisse du sommet de cette parabole, comme au [second degré](../fil-1-linearite/fonctions-reference-second-degre.md).

![La somme des carrés S(a) = 0,042 + 5 (a − 2,04)² pour a de 1,4 à 2,7 : une parabole de sommet (2,04 ; 0,042) ; S(2) = 0,05 et S(2,5) = 1,1](img/mc-parabole.svg)

::: demonstration La forme canonique de S(a)

**Données.** Une droite de pente $a$ qui passe par le point moyen ; $X_i = x_i - \bar{x}$, $Y_i = y_i - \bar{y}$ ; la pente des moindres carrés $\hat{a} = \frac{\sum X_i Y_i}{\sum X_i^2}$.

**On cherche.** Une écriture de $S(a)$ qui montre son minimum.

**Raisonnement.** Démonstration directe : on écrit chaque résidu à partir de celui de la meilleure droite, puis on développe.

**Étape 1, écrire le résidu autrement.** On ajoute et on retire $\hat{a}\,X_i$ :

$$Y_i - a\,X_i = (Y_i - \hat{a}\,X_i) - (a - \hat{a})\,X_i$$

**Étape 2, développer la somme des carrés.**

:::: calcul La forme canonique
- [3] On développe chaque carré, puis on additionne :

  $$S(a) = \sum (Y_i - \hat{a}\,X_i)^2 - 2(a - \hat{a})\sum X_i(Y_i - \hat{a}\,X_i) + (a - \hat{a})^2 \sum X_i^2$$

- [4] La somme du milieu vaut $\sum X_i Y_i - \hat{a}\sum X_i^2$. Elle est nulle, par définition de $\hat{a}$.
- [4] La première somme est la valeur de $S$ en $\hat{a}$.
- [1] Il reste :

  $$S(a) = S(\hat{a}) + (a - \hat{a})^2 \sum X_i^2$$

::::

**Conclusion.** Le second terme est un carré multiplié par un nombre positif : $S(a) \geq S(\hat{a})$, avec égalité seulement pour $a = \hat{a}$. Dans l'exemple, les trois nombres de la formule sont $S(\hat{a})$, $\sum X_i^2$ et $\hat{a}$.

**Source.** [Chantal Menini, *Séries statistiques à deux variables numériques*, préparation au Capes, université de Bordeaux, 2015, partie « Ajustement affine par la méthode des moindres carrés »](https://www.math.u-bordeaux.fr/~cmenini/ressourcesCapes/expose11.pdf), pour le polynôme du second degré en $a$

:::

## La qualité de l'ajustement

On compare la somme des carrés des résidus à la dispersion totale des $y_i$ autour de leur moyenne. On suppose que les $y_i$ ne sont pas tous égaux. Le résultat est le **coefficient de détermination** :

$$r^2 = 1 - \frac{\sum \big(y_i - (a x_i + b)\big)^2}{\sum (y_i - \bar{y})^2}$$

- le numérateur : la somme des carrés des résidus de la droite des moindres carrés ;
- le dénominateur : la somme des carrés des écarts à la moyenne $\bar{y}$.

Il est compris entre 0 et 1. Plus il est proche de 1, plus les résidus sont petits **par rapport à la dispersion des $y_i$**. Un $r^2$ élevé ne prouve ni que la relation est une droite (piège n°4), ni que $x$ est la cause de $y$.

Par exemple, les points $(0 \,; 0)$, $(1 \,; 2)$ et $(2 \,; 1)$ ont pour droite $y = 0{,}5x + 0{,}5$. Les résidus valent $-0{,}5$ ; $1$ ; $-0{,}5$, de somme des carrés 1,5. La dispersion totale vaut 2, donc $r^2 = 1 - 1{,}5 / 2 = 0{,}25$ : ces points sont loin d'être alignés.

**Ce que cela représente.**

- **Données.** La dispersion totale des $y_i$, et la part que la droite laisse dans les résidus.
- **Méthode.** On retire de 1 la part non expliquée : $r^2 = 1 - \frac{S(\hat{a})}{\sum (y_i - \bar{y})^2}$.
- **Résultat.** Pour les quatre points du cours, $S(\hat{a}) = 0{,}042$ et $\sum (y_i - \bar{y})^2 = 20{,}85$, donc $r^2 \approx 0{,}998$.
- **Interprétation.** La droite rend compte de 99,8 % de la dispersion des ordonnées ; les résidus gardent le reste.

::: demonstration Le coefficient r² est compris entre 0 et 1

**Données.** $X_i = x_i - \bar{x}$, $Y_i = y_i - \bar{y}$, la droite des moindres carrés de pente $a = \frac{\sum X_i Y_i}{\sum X_i^2}$ ; les $y_i$ ne sont pas tous égaux.

**On cherche.** Une autre écriture de $r^2$, qui donne ses valeurs possibles.

**Raisonnement.** Démonstration directe : on calcule la somme des carrés des résidus de la meilleure droite, puis on la compare à la dispersion totale.

**Étape 1, la somme des carrés des résidus.** La droite passe par le point moyen, donc le résidu du point $i$ vaut $Y_i - a\,X_i$.

:::: calcul Les résidus de la meilleure droite
- [3] On développe la somme des carrés :

  $$\sum (Y_i - a\,X_i)^2 = \sum Y_i^2 - 2a \sum X_i Y_i + a^2 \sum X_i^2$$

- [4] Par définition de la pente, $\sum X_i Y_i = a \sum X_i^2$. On remplace dans le terme du milieu :

  $$\sum (Y_i - a\,X_i)^2 = \sum Y_i^2 - 2a^2 \sum X_i^2 + a^2 \sum X_i^2$$

- [1] On regroupe les deux derniers termes :

  $$\sum (Y_i - a\,X_i)^2 = \sum Y_i^2 - a^2 \sum X_i^2$$

::::

**Étape 2, remplacer dans la définition.** On divise par $\sum Y_i^2$, qui n'est pas nul, et on retire le résultat de 1 :

$$r^2 = \frac{a^2 \sum X_i^2}{\sum Y_i^2}$$

**Étape 3, encadrer.** Cette écriture est un quotient de nombres positifs ou nuls, donc $r^2 \geq 0$. La définition retire de 1 un quotient lui aussi positif ou nul, donc $r^2 \leq 1$.

**Conclusion.** On a $0 \leq r^2 \leq 1$. La valeur 1 correspond à des résidus tous nuls : les points sont alignés. Le numérateur et le dénominateur ont la même unité, donc $r^2$ n'a pas d'unité.

**Source.** [Chantal Menini, *Séries statistiques à deux variables numériques*, préparation au Capes, université de Bordeaux, 2015, partie « Coefficient de corrélation »](https://www.math.u-bordeaux.fr/~cmenini/ressourcesCapes/expose11.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $a$ | pente : sensibilité | 0,01521 V par newton |
| $b$ | ordonnée à l'origine : décalage | tension à vide d'un capteur |
| $y_i - (a x_i + b)$ | résidu | écart entre une mesure et la droite, en volts |
| $r^2$ | qualité de l'ajustement | 0,999994 pour le capteur de l'exemple |
| $F = \frac{U - b}{a}$ | droite inversée | lire une force à partir d'une tension |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dichotomie :<br/>résoudre"] --> M["Moindres carrés :<br/>ajuster"]
    S["Moyenne, variance<br/>(fil 4)"] --> M
    P["Parabole<br/>(fil 1)"] --> M
    M --> E["Estimation<br/>(fil 4)"]
    M --> Q["Étalonnage,<br/>dérive"]
    M --> C["Courbes :<br/>polynômes"]
```

Les cours précédents du fil **résolvaient** : [remonter une formule](equations-calcul-litteral.md) exactement, [boucler](algorithmique-boucles.md) par essais, [couper en deux](dichotomie.md). Ici, la question change : il n'y a **pas** de solution exacte, il y a un compromis optimal. Les outils viennent d'ailleurs : la moyenne et la variance du cours sur l'[écart type](../fil-4-statistiques/ecart-type-dispersion.md), et la parabole du [second degré](../fil-1-linearite/fonctions-reference-second-degre.md).

La suite du fil remplace la droite par une courbe : ce sont les [polynômes d'interpolation et d'ajustement](polynomes-interpolation-ajustement.md).

Ce cours mène aussi au fil 4. Une pente obtenue par moindres carrés est une **estimation** : l'[estimation et les tests](../fil-4-statistiques/estimation-tests-hypothese.md) diront à quel point on peut lui faire confiance. La [MSP](../fil-4-statistiques/msp-capabilite.md) repère qu'une machine dérive ; une droite des moindres carrés dit à quelle vitesse, comme dans l'exercice 7.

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
print(f"U = {a:.5f} F + {b:.4f}   r² = {r2:.6f}".replace(".", ","))
print(f"U = 2,40 V  ->  F = {(2.40 - b) / a:.1f} N".replace(".", ","))
```

![1. Les quatre points d'étalonnage et la droite U = 0,01521 F + 0,001. 2. Zoom de 140 à 165 N : le point moyen (150 ; 2,2825), marqué d'une croix, est sur la droite ; la lecture U = 2,40 V, un peu plus haut, renvoyée sur la droite donne F ≈ 157,7 N](img/mc-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Les points sont si proches de la droite qu'on ne voit pas les résidus (le plus grand vaut 7 mV).
- **Panneau 2.** Zoom sur le rectangle violet : la droite passe par le point moyen $(150 \,;\, 2{,}2825)$, marqué d'une croix.
- **Lecture.** On part de $U = 2{,}40$ V, on rejoint la droite, on descend : $F = (2{,}40 - 0{,}001) / 0{,}01521 \approx 157{,}7$ N.
- **Interprétation.** C'est la droite lue **à l'envers**. Le point moyen n'est pas la lecture : $157{,}7 - 150 \approx 7{,}7$ N d'écart.

**Étape 6, interpréter.** Le coefficient $r^2 \approx 0{,}999994$ dit que les résidus sont minuscules devant l'étendue des tensions. Le décalage $b = 0{,}001$ V et le plus grand résidu, 0,007 V, se convertissent en newtons :

$$\frac{0{,}001}{0{,}01521} \approx 0{,}07\text{ N} \qquad \frac{0{,}007}{0{,}01521} \approx 0{,}46\text{ N}$$

Le décalage est bien plus petit que le plus grand résidu : on peut le négliger ici. L'exercice 6 montre un capteur où il ne l'est plus.

# Pièges classiques

> **Piège classique** : échanger les axes.
>
> - **Copie fautive.** « Ajuster $E$ selon $x$, ou $x$ selon $E$, donne la même droite. »
> - **Diagnostic.** L'une réduit les écarts verticaux, l'autre les horizontaux. À l'exercice 1, elles valent $E = 1{,}6x + 1{,}5$ et $E = 1{,}625x + 1{,}4375$.
> - **Correction.** On met en abscisse la grandeur imposée, connue presque sans erreur (la force), et en ordonnée celle qu'on mesure (la tension).

> **Piège n°2** : prévoir hors de la plage mesurée.
>
> - **Copie fautive.** « $r^2 \approx 0{,}999994$ de 0 à 300 N, donc la droite vaut aussi à 500 N. »
> - **Diagnostic.** Aucune mesure n'a été faite à 500 N. Le capteur peut y saturer, c'est-à-dire ne plus répondre.
> - **Correction.** On utilise la droite d'étalonnage dans la plage étalonnée. Au-delà, on refait des mesures.

> **Piège n°3** : forcer $b = 0$ sans raison.
>
> - **Copie fautive.** « Je fais passer la droite du capteur par l'origine, c'est plus simple. »
> - **Diagnostic.** Un capteur a souvent une petite tension à vide. L'ignorer la reporte dans la pente et fausse les forces lues.
> - **Correction.** On calcule $b$, puis on décide s'il est négligeable. On impose l'origine seulement si la physique le demande (exercice 4).

> **Piège n°4** : juger sur $r^2$ seul.
>
> - **Copie fautive.** « $r^2 \approx 0{,}92$, donc la droite convient. »
> - **Diagnostic.** Les points de $y = x^2$ d'abscisses 0 à 4 ont pour droite $y = 4x - 2$, avec ce $r^2$. Les résidus, $2$ ; $-1$ ; $-2$ ; $-1$ ; $2$, dessinent un arc.
> - **Correction.** On regarde toujours le graphe des résidus.

> **Piège n°5** : garder un point aberrant sans le voir.
>
> - **Copie fautive.** « J'ai saisi 15,2 V au lieu de 1,52 V. Ce n'est qu'un point sur quatre. »
> - **Diagnostic.** Au carré, un grand écart pèse énormément. La pente du capteur passe de 0,01521 à 0,00153 V/N.
> - **Correction.** On trace le nuage avant de calculer. On supprime un point seulement si on connaît la cause.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La consommation d'une machine

**Difficulté : 1/5**

**Énoncé.** On relève l'énergie $E$ (en kWh) consommée par une machine selon sa durée de marche $x$ (en heures) :

| $x$ (h) | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $E$ (kWh) | 3 | 5 | 6 | 8 |

1. Calculer le point moyen.
2. Calculer la droite des moindres carrés $E = ax + b$.
3. Que représentent $a$ et $b$ pour la machine ?

**Solution**

1. **Point moyen.** $\bar{x} = 2{,}5$ et $\bar{E} = 22 / 4 = 5{,}5$.
2. **La droite.** Les écarts de $x$ valent $-1{,}5$ ; $-0{,}5$ ; $0{,}5$ ; $1{,}5$ et ceux de $E$ valent $-2{,}5$ ; $-0{,}5$ ; $0{,}5$ ; $2{,}5$. La somme des produits vaut 8 et celle des carrés des écarts de $x$ vaut 5 : $a = 8 / 5 = 1{,}6$, puis $b = 5{,}5 - 1{,}6 \times 2{,}5 = 1{,}5$. La droite est $E = 1{,}6x + 1{,}5$.
3. **Sens physique.** Chaque heure de marche consomme $a = 1{,}6$ kWh. $b = 1{,}5$ kWh est l'énergie que la droite prévoit pour 0 heure : on peut y voir la mise en route. C'est une prévision hors des mesures, qui commencent à 1 h : il faudrait la vérifier.

::: demonstration

**Données.** Les $n = 4$ points $(1 \,;\, 3)$, $(2 \,;\, 5)$, $(3 \,;\, 6)$, $(4 \,;\, 8)$.

**On cherche.** La droite des moindres carrés $E = ax + b$.

**Raisonnement.** Démonstration directe : on écrit les formules du cours pour ces deux grandeurs, puis on remplace.

**Étape 1, les formules.** La pente est la somme des produits des écarts divisée par la somme des carrés des écarts de $x$ :

$$a = \frac{\sum (x_i - \bar{x})(E_i - \bar{E})}{\sum (x_i - \bar{x})^2}$$

La droite passe par le point moyen :

$$b = \bar{E} - a\,\bar{x}$$

**Étape 2, application au point moyen.**

$$\bar{x} = \frac{1 + 2 + 3 + 4}{4} = 2{,}5 \qquad \bar{E} = \frac{3 + 5 + 6 + 8}{4} = 5{,}5$$

**Étape 3, application aux sommes.** La somme des produits des écarts vaut $3{,}75 + 0{,}25 + 0{,}25 + 3{,}75 = 8$. La somme des carrés des écarts de $x$ vaut $2{,}25 + 0{,}25 + 0{,}25 + 2{,}25 = 5$.

**Étape 4, application aux coefficients.**

$$a = \frac{8}{5} = 1{,}6 \qquad b = 5{,}5 - 1{,}6 \times 2{,}5 = 1{,}5$$

**Conclusion.** La droite des moindres carrés est $E = 1{,}6x + 1{,}5$, avec $a$ en kWh par heure et $b$ en kWh ; ses résidus valent $-0{,}1$ ; $0{,}3$ ; $-0{,}3$ ; $0{,}1$.

:::

```python run
HOURS = [1, 2, 3, 4]
ENERGY = [3, 5, 6, 8]     # kWh


def fr(value):
    return f"{round(value, 3):g}".replace(".", ",").replace("-", "−")

mean_x = sum(HOURS) / len(HOURS)
mean_e = sum(ENERGY) / len(ENERGY)
sxy = sum((x - mean_x) * (e - mean_e) for x, e in zip(HOURS, ENERGY))
sxx = sum((x - mean_x) ** 2 for x in HOURS)
slope = sxy / sxx
intercept = mean_e - slope * mean_x
print(f"point moyen ({fr(mean_x)} ; {fr(mean_e)})")
print(f"E = {fr(slope)} x + {fr(intercept)}")
residuals = [e - (slope * x + intercept) for x, e in zip(HOURS, ENERGY)]
print("résidus :", " ; ".join(fr(r) for r in residuals))
```

![Exercice 1 : consommation E en kWh selon la durée de marche x en heures : points (1 ; 3), (2 ; 5), (3 ; 6), (4 ; 8) ; droite des moindres carrés E = 1,6x + 1,5 passant par le point moyen (2,5 ; 5,5) ; résidus −0,1 ; 0,3 ; −0,3 ; 0,1](img/mc-energie.svg)

**Sur le graphe.**

- **Points orange.** Les quatre relevés.
- **Croix violette.** Le point moyen $(2{,}5 \,;\, 5{,}5)$, par lequel passe la droite.
- **Traits rouges.** Les résidus, de $-0{,}3$ à $0{,}3$ kWh ; ils sont si courts que les points les cachent presque.
- **Interprétation.** L'ordonnée à l'origine, 1,5 kWh, se lit sur l'axe : c'est la consommation prévue à la mise en route.

## Exercice 2 — Estimer, puis calculer

**Difficulté : 2/5**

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

   La droite est $y = 2{,}04x - 0{,}05$. L'estimation à vue, $6{,}2 / 3 \approx 2{,}07$, s'écarte de moins de 2 % de la pente calculée : estimer avant de calculer permet de repérer une erreur de saisie.

::: demonstration

**Données.** Les points $(1 \,;\, 2)$, $(2 \,;\, 4{,}1)$, $(3 \,;\, 5{,}9)$, $(4 \,;\, 8{,}2)$.

**On cherche.** La droite d'ajustement $y = ax + b$ par la méthode des moindres carrés.

**Raisonnement.** Démonstration directe : on rappelle les deux formules, puis le point moyen et les sommes des écarts donnent $a$ et $b$.

**Étape 1, les formules.**

$$a = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$$

La droite passe par le point moyen :

$$b = \bar{y} - a\,\bar{x}$$

**Étape 2, application au point moyen.** On a $\bar{x} = 2{,}5$ et :

$$\bar{y} = \frac{2 + 4{,}1 + 5{,}9 + 8{,}2}{4} = 5{,}05$$

**Étape 3, application à la pente.** La somme des produits des écarts vaut $4{,}575 + 0{,}475 + 0{,}425 + 4{,}725 = 10{,}2$, et celle des carrés des écarts de $x$ vaut 5 :

$$a = \frac{10{,}2}{5} = 2{,}04$$

**Étape 4, application à l'ordonnée à l'origine.**

$$b = 5{,}05 - 2{,}04 \times 2{,}5 = -0{,}05$$

**Conclusion.** La droite des moindres carrés a pour équation $y = 2{,}04x - 0{,}05$ ; l'énoncé ne donne pas d'unité.

:::

```python run
x = [1, 2, 3, 4]
y = [2, 4.1, 5.9, 8.2]
mx, my = sum(x) / 4, sum(y) / 4
sxy = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
sxx = sum((xi - mx) ** 2 for xi in x)
a = sxy / sxx
b = my - a * mx
print(f"pente à vue : {(8.2 - 2) / 3:.2f}".replace(".", ","))
print(f"y = {a:.2f} x {b:+.2f}".replace(".", ",").replace("-", "− "))
residuals = [yi - (a * xi + b) for xi, yi in zip(x, y)]
texts = [f"{e:.2f}".replace(".", ",").replace("-", "−") for e in residuals]
print("résidus :", " ; ".join(texts))
```

![Les quatre points, la droite des moindres carrés y = 2,04x − 0,05 en bleu et la droite à vue passant par le premier et le dernier point, de pente ≈ 2,07, en pointillés ; les résidus 0,01 ; 0,07 ; −0,17 ; 0,09](img/mc-graphe-ex1.svg)

**Sur le graphe.**

- **Droite à vue.** En pointillés, elle passe exactement par le premier et le dernier point, mais ignore les deux du milieu.
- **Droite des moindres carrés.** En bleu, elle ne passe par aucun point : elle tient compte des quatre.
- **Plus grand résidu.** Au point $(3 \,;\, 5{,}9)$ : $5{,}9 - (2{,}04 \times 3 - 0{,}05) = -0{,}17$, sous la droite.
- **Interprétation.** La meilleure droite n'est pas celle qui touche le plus de points.

## Exercice 3 — Juger un étalonnage par ses résidus

**Difficulté : 3/5**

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

3. **Tendance.** Les signes sont mêlés (−, −, +, −) et les écarts restent sous 10 mV : pas de courbure visible. Un arc, par exemple négatif aux bouts et positif au milieu, montrerait un capteur non linéaire, même avec un $r^2$ très proche de 1. Avec quatre points seulement, on reste prudent.

::: demonstration

**Données.** Les mesures $(0 \,;\, 0)$, $(100 \,;\, 1{,}52)$, $(200 \,;\, 3{,}05)$, $(300 \,;\, 4{,}56)$ ($F$ en N, $U$ en V) et la droite $U = aF + b$ avec $a = 0{,}01521$ V/N et $b = 0{,}001$ V.

**On cherche.** Les résidus, leur somme et le coefficient de détermination $r^2$.

**Raisonnement.** Démonstration directe : on écrit un résidu et sa somme avec des lettres, puis on remplace.

**Étape 1, la somme des résidus.** Le résidu est $e_i = U_i - (a\,F_i + b)$. On additionne les $n$ points et on fait apparaître les moyennes :

$$\sum e_i = n\,(\bar{U} - a\,\bar{F} - b) = 0$$

Elle est nulle, car la droite passe par le point moyen.

**Étape 2, le coefficient de détermination.**

$$r^2 = 1 - \frac{\sum e_i^2}{\sum (U_i - \bar{U})^2}$$

**Étape 3, application aux résidus.** On trouve $-0{,}001$ ; $-0{,}002$ ; $+0{,}007$ ; $-0{,}004$ V, de somme nulle. La somme de leurs carrés, en V², vaut :

$$(1 + 4 + 49 + 16) \times 10^{-6} = 7 \times 10^{-5}$$

**Étape 4, application à $r^2$.** La dispersion totale vaut environ 11,567 V² :

$$r^2 = 1 - \frac{7 \times 10^{-5}}{11{,}567} \approx 0{,}999994$$

**Conclusion.** Les résidus valent −1, −2, +7 et −4 mV, de somme nulle, sans tendance visible, et $r^2 \approx 0{,}999994$, sans unité. Rien ne contredit la droite entre 0 et 300 N.

:::

```python run
F = [0, 100, 200, 300]
U = [0.000, 1.520, 3.050, 4.560]
res = [u - (0.01521 * f + 0.001) for f, u in zip(F, U)]
texts = [str(round(1000 * r)).replace("-", "−") for r in res]
print("résidus (mV) :", " ; ".join(texts))
print("somme (mV) :", round(1000 * sum(res)))
mU = sum(U) / 4
r2 = 1 - sum(r * r for r in res) / sum((u - mU) ** 2 for u in U)
print(f"r² = {r2:.6f}".replace(".", ","))
```

![Les résidus du capteur en millivolts, en fonction de la force : −1, −2, +7, −4 mV, sans tendance ; la ligne zéro est la droite d'étalonnage](img/mc-graphe-ex2.svg)

**Sur le graphe.**

- **Loupe.** La droite devient l'axe horizontal ; on voit les écarts en millivolts : −1, −2, +7, −4.
- **Allure.** Ils sont petits et de signes mêlés : aucun arc n'apparaît.
- **Interprétation.** La droite convient sur cette plage. On juge un étalonnage sur ce graphe, et non sur $r^2$ seul.

## Exercice 4 — La raideur d'un ressort : une droite par l'origine

**Difficulté : 3/5**

**Énoncé.** On charge un ressort et on mesure son allongement $x$ (en mm) et la force $F$ (en N) :

| $x$ (mm) | 2 | 4 | 6 | 8 |
|---|---|---|---|---|
| $F$ (N) | 41 | 79 | 122 | 158 |

L'allongement est mesuré à partir du ressort au repos. La loi de Hooke impose alors $F = kx$, où $k$ est la **raideur** du ressort : la droite doit passer par l'origine.

1. Montrer que la somme $S(k) = \sum (F_i - kx_i)^2$ est minimale pour $k = \frac{\sum x_i F_i}{\sum x_i^2}$.
2. Calculer $k$.
3. La droite libre des moindres carrés vaut $F = 19{,}7x + 1{,}5$. Laquelle retenir ?

**Solution**

1. **Le minimum.** $S$ est un polynôme du second degré en $k$, de coefficient dominant $\sum x_i^2 > 0$. Sa dérivée $S'(k) = -2\sum x_i(F_i - kx_i)$ s'annule pour $k = \sum x_i F_i / \sum x_i^2$, où $S$ est minimale.
2. **La raideur.** $\sum x_i F_i = 2\,394$ et $\sum x_i^2 = 120$ : $k = 19{,}95$ N/mm.
3. **Le choix.** On retient $F = 19{,}95x$. Le décalage de 1,5 N de la droite libre n'a pas de sens physique : sans allongement, le ressort n'exerce aucune force. Si le zéro de la règle était mal placé, il faudrait au contraire garder ce décalage.

::: demonstration

**Données.** Quatre couples $(x_i \,;\, F_i)$ ; modèle $F = kx$.

**On cherche.** La valeur de $k$ qui rend minimale $S(k) = \sum (F_i - kx_i)^2$.

**Raisonnement.** Démonstration directe : $S$ est une fonction du second degré en $k$ ; on étudie le signe de sa dérivée, puis on remplace.

**Étape 1, la dérivée et son signe.**

:::: calcul La dérivée de S et son signe
- [3] Chaque terme est un carré $u^2$ avec $u = F_i - kx_i$, de dérivée $-x_i$ par rapport à $k$. On applique $(u^2)' = 2uu'$ :

  $$S'(k) = \sum 2(F_i - kx_i)(-x_i)$$

- [4] On développe et on sépare les deux sommes :

  $$S'(k) = -2\sum x_i F_i + 2k\sum x_i^2$$

- [4] C'est une fonction affine de $k$, de coefficient directeur $2\sum x_i^2 > 0$ : elle est négative, puis positive.
- [1] Elle s'annule en un seul point, où $S$ atteint son minimum :

  $$k = \frac{\sum x_i F_i}{\sum x_i^2}$$

::::

**Étape 2, application aux sommes.**

$$\sum x_i F_i = 82 + 316 + 732 + 1\,264 = 2\,394 \qquad \sum x_i^2 = 4 + 16 + 36 + 64 = 120$$

**Étape 3, application à la raideur.**

$$k = \frac{2\,394}{120} = 19{,}95 \text{ N/mm}$$

**Conclusion.** La droite par l'origine des moindres carrés est $F = 19{,}95x$, avec $k$ en N/mm ; c'est le modèle conforme à la loi de Hooke.

:::

```python run
STRETCH = [2, 4, 6, 8]          # mm
FORCE = [41, 79, 122, 158]      # N


def fr(value):
    return f"{round(value, 3):g}".replace(".", ",").replace("-", "−")

k = sum(x * f for x, f in zip(STRETCH, FORCE)) / sum(x * x for x in STRETCH)
print(f"par l'origine : F = {fr(k)} x")
mean_x = sum(STRETCH) / len(STRETCH)
mean_f = sum(FORCE) / len(FORCE)
sxy = sum((x - mean_x) * (f - mean_f) for x, f in zip(STRETCH, FORCE))
sxx = sum((x - mean_x) ** 2 for x in STRETCH)
a = sxy / sxx
b = mean_f - a * mean_x
print(f"droite libre : F = {fr(a)} x + {fr(b)}")
residuals = [f - k * x for x, f in zip(STRETCH, FORCE)]
print("résidus par l'origine :", " ; ".join(fr(r) for r in residuals))
print("leur somme :", fr(sum(residuals)))
```

![Exercice 4 : force F en newtons selon l'allongement x en mm : points (2 ; 41), (4 ; 79), (6 ; 122), (8 ; 158) ; droite par l'origine F = 19,95x (bleu) ; droite libre F = 19,7x + 1,5 (pointillés gris)](img/mc-ressort.svg)

**Sur le graphe.**

- **Points orange.** Les quatre mesures, presque alignées avec l'origine.
- **Droite bleue.** $F = 19{,}95x$, qui passe par l'origine.
- **Pointillés gris.** La droite libre, presque confondue : elle coupe l'axe à 1,5 N au lieu de 0.
- **Résidus.** Ils valent $1{,}1$ ; $-0{,}8$ ; $2{,}3$ ; $-1{,}6$ N. Leur somme vaut 1 N : elle n'est plus forcément nulle quand on impose l'origine.
- **Interprétation.** Quand la physique impose un point, on l'impose aussi au modèle : il reste un seul coefficient à calculer, et la raideur garde son sens.

## Exercice 5 — La loi de Taylor d'un outil de coupe

**Difficulté : 4/5**

**Énoncé.** Des essais de tournage donnent la durée de vie $T$ (en min) d'un outil selon la vitesse de coupe $V$ (en m/min) :

| $V$ (m/min) | 100 | 150 | 200 | 300 |
|---|---|---|---|---|
| $T$ (min) | 98 | 30 | 13 | 3,6 |

On cherche une **loi de Taylor** $T = C\,V^{-n}$, avec $C$ et $n$ positifs. Elle est utilisée pour les vitesses de coupe courantes. Certains cours l'écrivent $T = C\,V^k$, avec $k$ négatif ([université de Lille](https://analyse-fabrication.univ-lille.fr/res/F5_usure_outils_coupe.pdf)) : c'est la même loi, avec $k = -n$. Ici, $n$ est un exposant, pas un nombre de points.

1. Montrer que $X = \ln V$ et $Y = \ln T$ sont liés par une relation affine.
2. Ajuster une droite $Y = \alpha X + \beta$ par les moindres carrés ; en déduire $n$ et $C$.
3. Quelle durée de vie prévoir à 250 m/min ? À quelle vitesse faut-il couper pour qu'un outil dure 15 min ?

**Solution**

1. **Linéarisation.** $\ln T = \ln C - n\ln V$ : $Y = -nX + \ln C$, une droite.
2. **Ajustement.** Sur les quatre points $(\ln V_i \,;\, \ln T_i)$, on trouve $\alpha \approx -3{,}001$ et $\beta \approx 18{,}427$ : $n \approx 3{,}001$ et $C = e^{18{,}427} \approx 1{,}006 \times 10^8$.
3. **Prévisions.** $T(250) \approx 6{,}4$ min. Pour $T = 15$ min : $V = (C / 15)^{1/n} \approx 188$ m/min. Ces deux vitesses sont dans la plage des essais, 100 à 300 m/min.

::: demonstration

**Données.** Quatre couples $(V_i \,;\, T_i)$ ; modèle $T = C\,V^{-n}$ avec $C > 0$ et $n > 0$ ; $T$ en minutes et $V$ en m/min.

**On cherche.** $n$ et $C$ par les moindres carrés sur les logarithmes, puis $T(250)$ et la vitesse pour 15 min.

**Raisonnement.** Démonstration directe : le logarithme transforme la puissance en relation affine. On applique les formules de la droite des moindres carrés, puis on revient au modèle par l'exponentielle.

**Étape 1, les formules littérales.**

:::: calcul Linéariser, puis isoler la vitesse
- [3] $\ln$ transforme un produit en somme et une puissance en produit :

  $$\ln T = \ln C + \ln V^{-n} = \ln C - n\ln V$$

- [4] On pose $X = \ln V$ et $Y = \ln T$. La droite $Y = \alpha X + \beta$ a pour coefficients $\alpha = -n$ et $\beta = \ln C$, donc :

  $$n = -\alpha \qquad C = e^{\beta}$$

- [4] La droite passe par le point moyen :

  $$\beta = \bar{Y} - \alpha\,\bar{X}$$

- [4] Pour trouver $V$ quand $T$ est imposée, on multiplie $T = C\,V^{-n}$ par $V^n$, puis on divise par $T$ :

  $$V^n = \frac{C}{T}$$

- [1] On élève à la puissance $\frac{1}{n}$ :

  $$V = \left(\frac{C}{T}\right)^{1/n}$$

::::

**Étape 2, les points transformés.** On garde 4 décimales : $X_i \approx 4{,}6052$ ; $5{,}0106$ ; $5{,}2983$ ; $5{,}7038$ et $Y_i \approx 4{,}5850$ ; $3{,}4012$ ; $2{,}5649$ ; $1{,}2809$. Les moyennes valent $\bar{X} \approx 5{,}1545$ et $\bar{Y} \approx 2{,}9580$.

**Étape 3, application à la droite.** La somme des produits des écarts vaut environ $-1{,}9352$, et celle des carrés des écarts de $X$ environ $0{,}6448$ :

$$\alpha \approx \frac{-1{,}9352}{0{,}6448} \approx -3{,}001$$

On remplace dans la formule de $\beta$ :

$$\beta \approx 2{,}9580 + 3{,}001 \times 5{,}1545 \approx 18{,}427$$

Donc $n \approx 3{,}001$ et $C = e^{18{,}427} \approx 1{,}006 \times 10^8$.

**Étape 4, application à la prévision.** À 250 m/min :

$$T(250) = C \times 250^{-3{,}001} \approx 6{,}4 \text{ min}$$

**Étape 5, application à la vitesse.** Pour une durée de vie de 15 min :

$$V = \left(\frac{1{,}006 \times 10^8}{15}\right)^{1/3{,}001} \approx 188 \text{ m/min}$$

**Conclusion.** La loi ajustée est $T \approx 1{,}006 \times 10^8\,V^{-3{,}001}$, avec $T$ en minutes et $V$ en m/min. Elle prévoit 6,4 min à 250 m/min, et une durée de 15 min à environ 188 m/min.

:::

```python run
from math import exp, log

SPEEDS = [100, 150, 200, 300]     # m/min
LIVES = [98, 30, 13, 3.6]         # min
PROBE_SPEED = 250                 # m/min
TARGET_LIFE = 15                  # min


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")

xs = [log(v) for v in SPEEDS]
ys = [log(t) for t in LIVES]
mean_x, mean_y = sum(xs) / len(xs), sum(ys) / len(ys)
sxy = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
sxx = sum((x - mean_x) ** 2 for x in xs)
alpha = sxy / sxx
beta = mean_y - alpha * mean_x
n, c = -alpha, exp(beta)
print(f"ln T = {fr(alpha)} ln V + {fr(beta)}")
print(f"n ≈ {fr(n)} ; C ≈ {fr(c / 1e8)} × 10⁸")
print(f"T({PROBE_SPEED}) ≈ {fr(c * PROBE_SPEED ** -n, 1)} min")
print(f"V pour {TARGET_LIFE} min ≈ {fr((c / TARGET_LIFE) ** (1 / n), 0)} m/min")
```

![Exercice 5 : loi de Taylor linéarisée ; ln T en fonction de ln V pour V = 100, 150, 200, 300 m/min et T = 98, 30, 13, 3,6 min ; droite des moindres carrés ln T = −3,001 ln V + 18,427, soit T ≈ 1,006 × 10⁸ V puissance −3,001 ; T(250) ≈ 6,4 min ; T = 15 min pour V ≈ 188 m/min](img/mc-taylor.svg)

**Sur le graphe.**

- **Points orange.** Les essais, en coordonnées logarithmiques : ils sont presque alignés.
- **Droite bleue.** Sa pente vaut $-3{,}001$ : c'est l'opposé de l'exposant $n$.
- **Point violet.** La prévision à 250 m/min, $T \approx 6{,}4$ min.
- **Point vert.** La vitesse qui donne 15 min de durée de vie, environ 188 m/min.
- **Interprétation.** Une loi en puissance devient une droite quand on trace $\ln T$ selon $\ln V$. On réduit alors les écarts sur $\ln T$, c'est-à-dire les écarts relatifs sur $T$, et non les écarts en minutes.

## Exercice 6 — Étalonner une cellule de charge

**Difficulté : 4/5**

**Énoncé.** Une cellule de charge est un capteur de force : des **jauges** collées dessus mesurent sa très petite déformation. Elle équipe un banc d'essai de traction. On l'étalonne avec des masses étalons, dont le poids est connu, et on relève :

| $F$ (N) | 0 | 250 | 500 | 750 |
|---|---|---|---|---|
| $U$ (V) | 0,02 | 2,03 | 4,01 | 6,04 |

La **pleine échelle** est la plus grande force mesurée, ici 750 N. Dans cet exercice, l'**erreur de linéarité** est le plus grand résidu en valeur absolue, converti en newtons. Le cahier des charges la veut inférieure à 0,5 % de la pleine échelle.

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

   Il peut venir du poids des pièces montées sur la cellule, ou de l'électronique. On peut le compenser par une tare, c'est-à-dire une remise à zéro à vide. On le note aussi avec l'étalonnage.

4. **Linéarité.** Les résidus valent +1, +7, −17 et +9 mV. Le plus grand en valeur absolue, −17 mV, correspond à

   $$\frac{0{,}017}{0{,}008016} \approx 2{,}12 \text{ N}$$

   On divise par la pleine échelle, 750 N, pour obtenir l'erreur de linéarité relative :

   $$\frac{2{,}12}{750} \approx 0{,}28\,\%$$

   de la pleine échelle. C'est sous 0,5 % : **le capteur respecte l'exigence de linéarité**. On retient la droite $U = 0{,}008016\,F + 0{,}019$. On note aussi la sensibilité (8,016 mV/N), le décalage (≈ 2,4 N) et l'erreur de linéarité (≈ 0,28 %).

::: demonstration

**Données.** $F$ (N) : 0 ; 250 ; 500 ; 750 et $U$ (V) : 0,02 ; 2,03 ; 4,01 ; 6,04. La pleine échelle est $E = 750$ N et l'erreur de linéarité admise, 0,5 % de $E$.

**On cherche.** La droite $U = aF + b$, la force lue pour 3,10 V, le décalage à vide et l'erreur de linéarité.

**Raisonnement.** Démonstration directe : on écrit les quatre résultats avec des lettres, puis on remplace.

**Étape 1, la droite.**

$$a = \frac{\sum (F_i - \bar{F})(U_i - \bar{U})}{\sum (F_i - \bar{F})^2}$$

Elle passe par le point moyen :

$$b = \bar{U} - a\,\bar{F}$$

**Étape 2, la lecture inverse.** On retire $b$ aux deux membres de $U = aF + b$, puis on divise par $a$, qui n'est pas nul :

$$F = \frac{U - b}{a}$$

**Étape 3, les écarts en newtons.** Une tension se convertit en force en la divisant par $a$. Le décalage à vide vaut donc $\frac{b}{a}$. Avec $e_{\max}$ le plus grand résidu en valeur absolue, l'erreur de linéarité relative vaut :

$$\lambda = \frac{e_{\max}}{a\,E}$$

**Étape 4, application à la droite.** On a $\bar{F} = 375$ N et $\bar{U} = 3{,}025$ V ; la somme des produits vaut 2505 et celle des carrés $312\,500$ :

$$a = \frac{2505}{312\,500} = 0{,}008016 \text{ V/N}$$

puis :

$$b = 3{,}025 - 0{,}008016 \times 375 = 0{,}019 \text{ V}$$

**Étape 5, application à la lecture.** Pour 3,10 V :

$$F = \frac{3{,}10 - 0{,}019}{0{,}008016} \approx 384{,}4 \text{ N}$$

Le décalage à vide vaut :

$$\frac{0{,}019}{0{,}008016} \approx 2{,}4 \text{ N}$$

**Étape 6, application à la linéarité.** Le plus grand résidu vaut 0,017 V, à 500 N :

$$\lambda = \frac{0{,}017}{0{,}008016 \times 750} \approx 0{,}0028$$

c'est-à-dire ≈ 0,28 % de la pleine échelle, inférieur à 0,5 %.

**Conclusion.** La droite est $U = 0{,}008016\,F + 0{,}019$. Une tension de 3,10 V correspond à ≈ 384,4 N, et le décalage à vide vaut ≈ 2,4 N. L'erreur de linéarité, ≈ 0,28 %, respecte le cahier des charges.

:::

```python run
F = [0, 250, 500, 750]
U = [0.02, 2.03, 4.01, 6.04]
mF, mU = sum(F) / 4, sum(U) / 4
sxy = sum((f - mF) * (u - mU) for f, u in zip(F, U))
a = sxy / sum((f - mF) ** 2 for f in F)
b = mU - a * mF
res = [u - (a * f + b) for f, u in zip(F, U)]
print(f"U = {a:.6f} F + {b:.3f}".replace(".", ","))
print(f"lecture 3,10 V : {(3.10 - b) / a:.1f} N".replace(".", ","))
print(f"décalage à vide : {b / a:.1f} N".replace(".", ","))
texts = [str(round(1000 * r)).replace("-", "−") for r in res]
print("résidus (mV) :", " ; ".join(texts))
e = max(abs(r) for r in res) / a
share = 100 * e / 750
print(f"erreur de linéarité : {e:.2f} N, soit {share:.2f} %".replace(".", ","))
```

![Les quatre points d'étalonnage de la cellule et la droite U = 0,008016 F + 0,019 ; le décalage 0,019 V à F = 0 ; la lecture 3,10 V donne ≈ 384,4 N ; en encart, les résidus +1, +7, −17, +9 mV](img/mc-graphe-ex3.svg)

**Sur le graphe.**

- **Décalage.** La droite ne passe pas par l'origine : $U(0) = b = 0{,}019$ V, le décalage de la question 3.
- **Lecture.** $F = (3{,}10 - 0{,}019) / 0{,}008016 \approx 384{,}4$ N.
- **Encart.** Il grossit les résidus : le point à 500 N est 17 mV sous la droite.
- **Interprétation.** C'est ce point qui fixe l'erreur de linéarité.

**Décision : on garde ce capteur pour des forces de 0 à 750 N, avec la conversion F = (U − 0,019) / 0,008016.**

## Exercice 7 — Quand réétalonner un capteur qui dérive ? (exercice pivot : métrologie)

**Difficulté : 5/5**

**Énoncé.** Le décalage à vide d'un capteur de force grandit avec le temps. On le mesure chaque mois, en mV :

| mois $t$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| décalage $y$ (mV) | 0,3 | 0,8 | 1,5 | 2,4 | 3,0 | 3,7 |

La procédure qualité fixe une limite de 4,5 mV. Au moment du réétalonnage, la probabilité que le décalage soit encore sous cette limite doit être d'au moins 97,5 %.

![Exercice 7 : décalage à vide d'un capteur en mV, mesuré chaque mois de 0 à 5 : 0,3 ; 0,8 ; 1,5 ; 2,4 ; 3,0 ; 3,7 ; limite admise 4,5 mV en rouge](img/mc-derive.svg)

**Rappel.** La [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) : si $Y \sim \mathcal{N}(\mu \,;\, \sigma^2)$, alors $P(Y > L) = P\big(Z > (L - \mu)/\sigma\big)$ avec $Z \sim \mathcal{N}(0 \,;\, 1)$ ; $P(Z \leq 1{,}96) \approx 0{,}975$ et $P(Z > 1) \approx 0{,}159$.

**Rappel.** L'[estimation](../fil-4-statistiques/estimation-tests-hypothese.md) d'une variance : pour une série, on divise la somme des carrés des écarts par $n - 1$, car la moyenne est calculée avec les mêmes mesures. Ici, deux coefficients, $a$ et $b$, sont calculés avec les mêmes mesures : on divise par $n - 2$ ([Wikistat, université de Toulouse](https://www.math.univ-toulouse.fr/~besse/Wikistat/pdf/st-l-inf-regsim.pdf)).

1. Calculer la droite des moindres carrés $y = at + b$ et ses résidus.
2. Estimer l'écart type $s$ des résidus.
3. On admet que la dérive continue au même rythme et que le décalage au mois $t$ suit $\mathcal{N}(at + b \,;\, s^2)$. Au mois 6, quelle est la probabilité de dépasser 4,5 mV ?
4. Jusqu'à quel mois entier peut-on attendre ? Comparer avec la réponse obtenue sans tenir compte de la dispersion.

**Solution**

1. **La droite.** $\bar{t} = 2{,}5$ et $\bar{y} = 11{,}7 / 6 = 1{,}95$ ; la somme des produits des écarts vaut 12,25 et celle des carrés des écarts de $t$ vaut 17,5. Donc $a = 0{,}7$ mV par mois et $b = 1{,}95 - 0{,}7 \times 2{,}5 = 0{,}2$ mV. Résidus : $0{,}1$ ; $-0{,}1$ ; $-0{,}1$ ; $0{,}1$ ; $0$ ; $0$.
2. **L'écart type.** La somme des carrés des résidus vaut 0,04 ; $s = \sqrt{0{,}04 / 4} = 0{,}1$ mV.
3. **Au mois 6.** La moyenne vaut $0{,}7 \times 6 + 0{,}2 = 4{,}4$ mV. $P(Y > 4{,}5) = P(Z > 1) \approx 0{,}159$ : 16 % de risque, trop.
4. **Le délai.** Il faut $0{,}7t + 0{,}2 + 1{,}96 \times 0{,}1 \leq 4{,}5$, soit $t \leq 5{,}86$ : on réétalonne au mois 5. Sans la dispersion, on aurait trouvé $t \leq 6{,}14$, donc le mois 6, avec 16 % de risque de dépassement.

**La limite du modèle.** Avec six mesures, $a$, $b$ et $s$ sont eux-mêmes incertains, et l'exercice n'en tient pas compte. Le calcul complet utilise la loi de Student : il donne environ 25 % de risque au mois 6 et $t \leq 5{,}62$. La décision reste la même : le mois 5.

::: demonstration

**Données.** $n = 6$ couples $(t_i \,;\, y_i)$ ; limite $L = 4{,}5$ mV ; niveau 97,5 %, qui correspond à $z = 1{,}96$ ; mois étudié $t = 6$.

**On cherche.** La droite de dérive, l'écart type des résidus, le risque au mois 6 et le dernier mois sûr.

**Raisonnement.** Démonstration directe : on calcule avec des lettres la droite, la dispersion, le risque et le délai, puis on remplace.

**Étape 1, la droite.** Les formules du cours donnent :

$$a = \frac{\sum (t_i - \bar{t})(y_i - \bar{y})}{\sum (t_i - \bar{t})^2} \qquad b = \bar{y} - a\,\bar{t}$$

**Étape 2, l'écart type.** On note $e_i$ les résidus. Le modèle a 2 coefficients :

$$s = \sqrt{\frac{\sum e_i^2}{n - 2}}$$

**Étape 3, le risque au mois $t$.** Le décalage $Y$ suit la loi normale de moyenne $a\,t + b$ et d'écart type $s$. On centre et on réduit :

$$P(Y > L) = P\left(Z > \frac{L - a\,t - b}{s}\right)$$

**Étape 4, le dernier mois sûr.**

:::: calcul Isoler t dans la condition de sécurité
- [3] On veut $P(Y \leq L) \geq P(Z \leq z)$, donc la limite doit être au moins $z$ écarts types au-dessus de la moyenne :

  $$\frac{L - a\,t - b}{s} \geq z$$

- [4] On multiplie par $s$, qui est positif :

  $$L - a\,t - b \geq z\,s$$

- [4] On ajoute $a\,t$ aux deux membres et on leur retire $z\,s$, puis on divise par $a$, qui est positif.
- [1] La limite de temps :

  $$t \leq \frac{L - b - z\,s}{a}$$

::::

**Étape 5, application à la droite.** On a $\bar{t} = 2{,}5$ et $\bar{y} = 1{,}95$. La somme des carrés des écarts de $t$ vaut 17,5, et celle des produits :

$$4{,}125 + 1{,}725 + 0{,}225 + 0{,}225 + 1{,}575 + 4{,}375 = 12{,}25$$

Donc :

$$a = \frac{12{,}25}{17{,}5} = 0{,}7 \qquad b = 1{,}95 - 0{,}7 \times 2{,}5 = 0{,}2$$

**Étape 6, application à l'écart type.** Les résidus valent $0{,}1$ ; $-0{,}1$ ; $-0{,}1$ ; $0{,}1$ ; 0 ; 0 :

$$s = \sqrt{\frac{4 \times 0{,}01}{6 - 2}} = 0{,}1 \text{ mV}$$

**Étape 7, application au mois 6.** La moyenne vaut $0{,}7 \times 6 + 0{,}2 = 4{,}4$ mV :

$$P(Y > 4{,}5) = P\left(Z > \frac{4{,}5 - 4{,}4}{0{,}1}\right) = P(Z > 1) \approx 0{,}159$$

**Étape 8, application au dernier mois sûr.**

$$t \leq \frac{4{,}5 - 0{,}2 - 0{,}196}{0{,}7} \approx 5{,}86$$

Sans la dispersion, la droite seule atteint la limite plus tard :

$$\frac{4{,}5 - 0{,}2}{0{,}7} \approx 6{,}14$$

**Conclusion.** La dérive vaut 0,7 mV par mois, avec $s = 0{,}1$ mV. Au mois 6, le risque de dépasser la limite est d'environ 16 % ; il faut réétalonner au plus tard au mois 5.

:::

```python run
from math import floor, sqrt
from statistics import NormalDist

MONTHS = [0, 1, 2, 3, 4, 5]
OFFSETS = [0.3, 0.8, 1.5, 2.4, 3.0, 3.7]    # mV
LIMIT = 4.5                                 # mV
CONFIDENCE = 0.975
PROBE_MONTH = 6
COEFFICIENTS = 2


def fr(value, digits=3):
    return f"{round(value, digits):g}".replace(".", ",").replace("-", "−")

mean_t = sum(MONTHS) / len(MONTHS)
mean_y = sum(OFFSETS) / len(OFFSETS)
sty = sum((t - mean_t) * (y - mean_y) for t, y in zip(MONTHS, OFFSETS))
stt = sum((t - mean_t) ** 2 for t in MONTHS)
a = sty / stt
b = mean_y - a * mean_t
residuals = [y - (a * t + b) for t, y in zip(MONTHS, OFFSETS)]
s = sqrt(sum(r * r for r in residuals) / (len(MONTHS) - COEFFICIENTS))
print(f"y = {fr(a)} t + {fr(b)} ; s = {fr(s)} mV")
print("résidus :", " ; ".join(fr(r) for r in residuals))
risk = 1 - NormalDist(a * PROBE_MONTH + b, s).cdf(LIMIT)
print(f"risque au mois {PROBE_MONTH} : {fr(risk)}")
z = NormalDist().inv_cdf(CONFIDENCE)
safe = (LIMIT - b - z * s) / a
naive = (LIMIT - b) / a
# Loi de Student, 4 degrés de liberté : coefficient lu dans une table.
STUDENT = 2.776


def upper_bound(month):
    lever = 1 / len(MONTHS) + (month - mean_t) ** 2 / stt
    return a * month + b + STUDENT * s * sqrt(1 + lever)

print(f"avec dispersion : t ≤ {fr(safe, 2)}, soit le mois {floor(safe)}")
print(f"sans dispersion : t ≤ {fr(naive, 2)}, soit le mois {floor(naive)}")
for month in (5, 6):
    print(f"borne de Student au mois {month} : {fr(upper_bound(month), 2)} mV")
```

![Exercice 7 : droite de dérive y = 0,7t + 0,2 (bleu) et bande de sécurité y + 1,96 × 0,1 (pointillés violets) ; limite 4,5 mV atteinte par la droite en t ≈ 6,14 mois et par la bande en t ≈ 5,86 mois ; au mois 6, P(décalage > 4,5) ≈ 0,159](img/mc-derive-graphe.svg)

**Sur le graphe.**

- **Droite bleue.** La dérive moyenne, 0,7 mV par mois, qui passe au milieu des six mesures.
- **Pointillés violets.** La droite relevée de $1{,}96\,s \approx 0{,}2$ mV : dans le modèle, le décalage reste dessous avec une probabilité de 97,5 %.
- **Croisements avec la limite.** La droite atteint 4,5 mV vers 6,14 mois ; la bande, dès 5,86 mois.
- **Point vert.** Au mois 6, la moyenne, 4,4 mV, est sous la limite, mais à un seul écart type : 16 % de risque.
- **Interprétation.** Une droite des moindres carrés prévoit une moyenne ; c'est la dispersion des résidus qui fixe la marge.

**Décision : on réétalonne le capteur au mois 5. Attendre le mois 6, comme le suggère la droite seule, ferait courir environ 16 % de risque de dépasser la limite, et même 25 % avec la loi de Student.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Calculez la droite des moindres carrés des points $(0 \,; 1)$, $(1 \,; 2)$ et $(2 \,; 6)$.
2. Avec cette droite, quel est le résidu du point $(1 \,; 2)$ ? Le point est-il au-dessus ou en dessous de la droite ?
3. Un capteur a pour droite d'étalonnage $\boldsymbol{U = 0{,}02\,F + 0{,}1}$, avec $U$ en volts et $F$ en newtons. Vous lisez 0,5 V. Quelle est la force ?
4. Un ajustement donne un coefficient $r^2$ de 0,99. Ses résidus sont positifs aux deux bouts et négatifs au milieu. La droite convient-elle ?
5. Cette question vient du cours sur la dichotomie. La solution d'une équation est dans un intervalle de largeur 8. Quelle est la largeur après 3 tours ?

**Solution**

1. **y = 2,5x + 0,5.** Le point moyen est $(1 \,; 3)$. La somme des produits vaut 5 et celle des carrés 2. À revoir : [La pente et l'ordonnée à l'origine](#la-pente-et-l-ordonnee-a-l-origine).
2. **−1.** La droite donne 3 pour l'abscisse 1, et la mesure vaut 2 : le point est en dessous. À revoir : [Mesurer l'écart : le résidu](#mesurer-l-ecart-le-residu).
3. **20 N.** On retire 0,1 à 0,5, puis on divise par 0,02. À revoir : [Exemple travaillé](#exemple-travaille).
4. **Non.** Les résidus dessinent un arc : les points suivent une courbe, malgré ce $r^2$ élevé. À revoir : [Pièges classiques](#pieges-classiques).
5. **1.** On divise la largeur par 2 à chaque tour : 8, puis 4, 2 et 1. À revoir : [Dichotomie](dichotomie.md).

## L'essentiel

- Des mesures bruitées n'ont pas de solution exacte : on ajuste la droite qui minimise la somme des carrés des résidus.
- La pente et l'ordonnée à l'origine :
  - $\boldsymbol{a = \dfrac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}}$
  - $\boldsymbol{b = \bar{y} - a\,\bar{x}}$
- La droite passe toujours par le point moyen, et la somme des résidus est nulle.
- La qualité de l'ajustement, à lire avec le graphe des résidus :
  - $\boldsymbol{r^2 = 1 - \dfrac{\sum \big(y_i - (a x_i + b)\big)^2}{\sum (y_i - \bar{y})^2}}$
- Une droite d'étalonnage s'utilise à l'envers :
  - $\boldsymbol{F = \dfrac{U - b}{a}}$
- La droite ne vaut que sur la plage des mesures.
- À quoi cela sert : étalonner un capteur, trouver une raideur, prévoir l'usure d'un outil ou une dérive.
- Image mentale : les carrés dessinés entre chaque point et la droite ; la bonne droite est celle dont les carrés ont la plus petite surface totale.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Ajuster une droite | $a = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$, $b = \bar{y} - a\bar{x}$ | Exemple travaillé, exercices 1 et 2 |
| Lire une grandeur à partir du capteur | $F = \frac{U - b}{a}$ | Exemple travaillé, exercice 6 |
| Juger l'ajustement | $r^2 = 1 - \frac{\sum e_i^2}{\sum (y_i - \bar{y})^2}$, avec $e_i$ les résidus, et graphe des résidus | Exercice 3 |
| Imposer le passage par l'origine | $y = kx$, avec $k = \frac{\sum x_i y_i}{\sum x_i^2}$ | Exercice 4 |
| Ajuster une loi en puissance | moindres carrés sur $\ln y$ et $\ln x$ | Exercice 5 |
| Chiffrer un décalage à vide | $\frac{b}{a}$ dans l'unité mesurée | Exercice 6 |
| Chiffrer l'erreur de linéarité | plus grand résidu ÷ $a$, en % de la pleine échelle | Exercice 6 |
| Prévoir avec une marge de 97,5 % | droite + $1{,}96\,s$, avec $s^2 = \frac{\sum e_i^2}{n - 2}$ ; loi de Student si les mesures sont peu nombreuses | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Chantal Menini, *Séries statistiques à deux variables numériques*, préparation au Capes, université de Bordeaux, 2015](https://www.math.u-bordeaux.fr/~cmenini/ressourcesCapes/expose11.pdf) : preuves « La pente et l'ordonnée à l'origine », « La forme canonique de S(a) » et « Le coefficient r² est compris entre 0 et 1 ».
- [*Régression linéaire simple*, Wikistat, université de Toulouse](https://www.math.univ-toulouse.fr/~besse/Wikistat/pdf/st-l-inf-regsim.pdf) : division par $n - 2$, prévision avec la loi de Student, graphe des résidus (exercice 7 et piège n°4).
- [*L'usure des outils de coupe*, université de Lille](https://analyse-fabrication.univ-lille.fr/res/F5_usure_outils_coupe.pdf) : modèle de Taylor (exercice 5).

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer et tracer la droite d'ajustement (moindres carrés)](https://youtu.be/vdEL0MOKAIg)
- [YouTube — méthode des moindres carrés, ajustement affine](https://www.youtube.com/results?search_query=m%C3%A9thode+des+moindres+carr%C3%A9s+ajustement+affine)
- [YouTube — étalonnage d'un capteur, droite d'étalonnage](https://www.youtube.com/results?search_query=%C3%A9talonnage+capteur+droite+d%27%C3%A9talonnage)
- [Revisetonbut.fr — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
