---
id: Timmy-MAT-STA-SDES-001
titre: Statistiques descriptives : moyenne, médiane, quartiles
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, statistiques, moyenne, médiane, quartiles, boîte à moustaches, contrôle qualité]
ordre: 1
resume: Décrire une série de mesures par quelques nombres : le centre (moyenne, médiane) et la dispersion (étendue, quartiles, boîte à moustaches ; l'écart type en approfondissement). C'est le premier outil du contrôle qualité, celui qui permet de comparer deux machines.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Point de départ du fil** · **Sert à** : [probabilités simples](probabilites-simples.md), [loi normale](loi-normale-echantillonnage.md) (l'écart type devient son paramètre σ), [estimation et tests](estimation-tests-hypothese.md), [MSP et capabilité](msp-capabilite.md), [budget d'incertitude](../fil-7-dimensionnel/incertitude-gum-budget.md) (fil 7)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · organisation et gestion de données : moyenne, médiane, étendue ; les effectifs cumulés, les quartiles et la boîte à moustaches sont au programme de 3e à partir de la rentrée 2028 ; l'écart type est au programme de seconde

# Ce que la notion représente

## Résumer une série par deux idées

Quand on contrôle cinq pièces, on obtient cinq nombres : 25,02 · 24,97 · 25,01 · 24,99 · 25,01 mm. Ces nombres forment une **série statistique** ; chaque pièce est un **individu**, et le diamètre est le **caractère** étudié. Personne ne retient une liste. On la résume par deux idées :

- **le centre** : autour de quelle valeur les mesures se regroupent-elles ? C'est le rôle de la **moyenne** et de la **médiane** ;
- **la dispersion** : à quel point les mesures s'écartent-elles de ce centre ? C'est le rôle de l'**étendue** et des **quartiles** (puis, en seconde, de l'**écart type**).

::: facile
On mesure 5 pièces : on obtient 5 nombres.
Ces nombres forment une **série statistique**.
On résume la série avec 2 idées.
Le **centre** : autour de quelle valeur sont les mesures ?
La **dispersion** : les mesures sont-elles proches les unes des autres ?
:::

## La moyenne, un point d'équilibre

Posez les cinq mesures comme des masses égales sur une règle graduée. La règle tient en équilibre sur un seul point : la moyenne. À cet endroit, les écarts des mesures placées à gauche compensent exactement ceux des mesures placées à droite.

::: facile
On additionne toutes les mesures.
On divise par le nombre de mesures.
On obtient la **moyenne**.
La moyenne est le point d'équilibre des mesures.
:::

## La médiane, la valeur du milieu

On range les mesures dans l'ordre, et on prend celle du milieu. La médiane ne regarde que l'**ordre** des valeurs, pas leur grandeur : une mesure aberrante, même énorme, ne la déplace presque pas. La moyenne, elle, est tirée par cette valeur.

::: facile
On range les mesures de la plus petite à la plus grande.
On prend la mesure du milieu.
C'est la **médiane**.
Une mesure très bizarre change peu la médiane.
Elle change beaucoup la moyenne.
:::

## La dispersion : même moyenne ne veut pas dire même qualité

Deux lots peuvent avoir la même moyenne et des qualités très différentes :

- **Lot A.** 24,98 · 25,00 · 25,02 mm, de moyenne 25,00 mm.
- **Lot B.** 24,80 · 25,00 · 25,20 mm, de moyenne 25,00 mm aussi, mais dix fois plus dispersé.

Trois outils mesurent cette dispersion :

- **Étendue.** La plus grande valeur moins la plus petite : une idée rapide.
- **Quartiles.** Ils disent où se trouve la moitié centrale des mesures.
- **Écart type.** En seconde, il tiendra compte de toutes les valeurs.

```mermaid
flowchart TB
    S["Série de mesures"] --> C["Centre"]
    S --> D["Dispersion"]
    C --> M["Moyenne :<br/>point d'équilibre"]
    C --> E["Médiane :<br/>valeur du milieu"]
    D --> T["Étendue :<br/>max − min"]
    D --> Q["Quartiles :<br/>la moitié centrale"]
```

> **À retenir** : la moyenne et la médiane disent **où l'on vise**, l'étendue et les quartiles disent **à quel point on est régulier**. Pour juger une production, il faut toujours les deux.

::: facile
2 lots peuvent avoir la même moyenne.
Les pièces d'un lot peuvent être plus écartées.
L'**étendue** : la plus grande mesure moins la plus petite.
Les **quartiles** montrent où est la moitié du milieu des mesures.
L'**écart type** utilise toutes les mesures.
:::

# Les formules

## La moyenne

Pour $n$ mesures $x_1, x_2, \ldots, x_n$ :

$$\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n}$$

On additionne toutes les valeurs, puis on divise par l'**effectif total** $n$. Quand une valeur apparaît plusieurs fois, on la multiplie par son **effectif** : c'est une **moyenne pondérée**.

**Ce que cela représente.**

- **Données.** Les cinq diamètres de l'exemple, posés sur une règle graduée.
- **Méthode.** On calcule l'écart $x_i - \bar{x}$ de chacun à $\bar{x} = 25{,}00$ : $-0{,}03$ et $-0{,}01$ à gauche ; $+0{,}02$, $+0{,}01$ et $+0{,}01$ à droite.
- **Résultat.** La somme des écarts est nulle :

  $$\sum_{i=1}^{5} (x_i - \bar{x}) = (-0{,}03 - 0{,}01) + (0{,}02 + 0{,}01 + 0{,}01) = -0{,}04 + 0{,}04 = 0$$

- **Interprétation.** La règle tient en équilibre sur 25,00 : la moyenne est le point d'équilibre des mesures.

![Cinq diamètres posés sur une règle en équilibre sur un triangle placé en 25,00 ; les écarts −0,03 et −0,01 à gauche compensent +0,02, +0,01 et +0,01 à droite](img/desc-equilibre.svg)

::: demonstration La moyenne équilibre les écarts

**Données.** $n$ mesures $x_1, x_2, \ldots, x_n$, de moyenne $\bar{x}$.

**On cherche.** À montrer que la somme des écarts $x_i - \bar{x}$ est nulle, et que $\bar{x}$ est la seule valeur qui a cette propriété.

**Raisonnement.** Démonstration directe : on additionne les $n$ écarts à un nombre $m$ quelconque, puis on cherche quand cette somme est nulle.

**Étape 1, la somme des écarts à un nombre $m$.** On regroupe les mesures d'un côté ; le nombre $m$ est retiré $n$ fois :

$$(x_1 - m) + (x_2 - m) + \cdots + (x_n - m) = (x_1 + x_2 + \cdots + x_n) - n\,m$$

**Étape 2, la somme nulle.** Cette somme est nulle quand les deux termes sont égaux :

$$n\,m = x_1 + x_2 + \cdots + x_n$$

On divise les deux membres par $n$, qui n'est pas nul :

$$m = \frac{x_1 + x_2 + \cdots + x_n}{n}$$

C'est exactement la définition de $\bar{x}$.

**Conclusion.** La moyenne est le seul nombre autour duquel les écarts se compensent. Elle a la même unité que les mesures, par exemple le millimètre.

**Source.** [J.-P. Lenoir, *Statistique descriptive*, cours de probabilités et statistiques, université Paris-Saclay, partie « La moyenne », analogue d'un centre de gravité](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf)

:::

::: demonstration La moyenne avec les effectifs

**Données.** Des valeurs différentes $v_1, v_2, \ldots, v_k$, d'effectifs $n_1, n_2, \ldots, n_k$ ; l'effectif total $n = n_1 + n_2 + \cdots + n_k$.

**On cherche.** La moyenne de la série avec les valeurs et les effectifs.

**Raisonnement.** Démonstration directe : on additionne les mesures par paquets de valeurs égales.

**Étape unique, additionner par paquets.** La valeur $v_1$ apparaît $n_1$ fois. Ces $n_1$ mesures ont pour somme $n_1\,v_1$. On fait de même avec les autres valeurs, puis on divise la somme totale par l'effectif total :

$$\bar{x} = \frac{n_1 v_1 + n_2 v_2 + \cdots + n_k v_k}{n}$$

**Conclusion.** Multiplier chaque valeur par son effectif donne la même moyenne que l'addition de toutes les mesures, dans la même unité.

**Source.** [J.-P. Lenoir, *Statistique descriptive*, cours de probabilités et statistiques, université Paris-Saclay, partie « La moyenne », observations groupées](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf)

:::

## La médiane

On **range** les $n$ valeurs dans l'ordre croissant :

- si $n$ est impair, la médiane est la valeur du rang $\frac{n+1}{2}$ ;
- si $n$ est pair, c'est la moyenne des deux valeurs du milieu, de rangs $\frac{n}{2}$ et $\frac{n}{2} + 1$.

**Ce que cela représente.**

- **Données.** Cinq couples de serrage : 8,2 · 7,9 · 8,1 · 12,5 · 8,0 N·m.
- **Méthode.** On les range : $x_1 = 7{,}9$, $x_2 = 8{,}0$, $x_3 = 8{,}1$, $x_4 = 8{,}2$, $x_5 = 12{,}5$. Comme $n = 5$ est impair, la médiane est la valeur de rang $(n + 1)/2 = 3$.
- **Résultat.** On obtient :

  $$\text{Me} = x_3 = 8{,}1 \text{ N·m} \qquad \bar{x} = \frac{7{,}9 + 8{,}0 + 8{,}1 + 8{,}2 + 12{,}5}{5} = \frac{44{,}7}{5} = 8{,}94 \text{ N·m}$$

- **Interprétation.** La valeur 12,5, très éloignée, tire la moyenne vers le haut ; la médiane, elle, reste au milieu du paquet.

![Les cinq couples rangés dans des cases, de 7,9 à 12,5, la case du rang 3 (8,1) en évidence ; sur une droite graduée, la médiane 8,1 reste au milieu du paquet, la moyenne 8,94 est tirée vers la valeur aberrante 12,5](img/desc-mediane.svg)

::: demonstration La médiane coupe la série en deux

**Données.** $n$ valeurs rangées dans l'ordre croissant, $x_1 \leq x_2 \leq \ldots \leq x_n$.

**On cherche.** À montrer qu'il y a autant de valeurs avant la médiane qu'après.

**Raisonnement.** Démonstration directe : on traite séparément $n$ impair, puis $n$ pair.

**Étape 1, $n$ impair.** On écrit $n = 2k + 1$. Le rang du milieu est :

$$\frac{n + 1}{2} = \frac{2k + 2}{2} = k + 1$$

Avant ce rang, il y a $k$ valeurs. Après, il en reste $2k + 1 - (k + 1) = k$ : c'est le même nombre.

**Étape 2, $n$ pair.** On écrit $n = 2k$. Les deux valeurs du milieu ont les rangs $k$ et $k + 1$. Les $k$ premières valeurs sont au plus égales à $x_k$, les $k$ dernières au moins égales à $x_{k+1}$.

La moyenne de $x_k$ et $x_{k+1}$ est entre ces deux valeurs. Elle sépare donc la série en deux groupes de $k$ valeurs.

**Conclusion.** Dans les deux cas, la moitié des valeurs au moins est inférieure ou égale à la médiane, et la moitié au moins lui est supérieure ou égale. La médiane a l'unité des mesures.

**Source.** [J.-P. Lenoir, *Statistique descriptive*, cours de probabilités et statistiques, université Paris-Saclay, partie « La médiane »](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf)

:::

## L'étendue, les quartiles et la boîte à moustaches

$$\text{étendue} = x_{\max} - x_{\min}$$

Les valeurs étant **rangées dans l'ordre croissant** :

- le **premier quartile** $Q_1$ est la plus petite valeur de la série telle qu'au moins 25 % des valeurs lui soient inférieures ou égales ;
- le **troisième quartile** $Q_3$ est la plus petite valeur de la série telle qu'au moins 75 % des valeurs lui soient inférieures ou égales.

L'**écart interquartile** $Q_3 - Q_1$ mesure l'étalement de la moitié centrale des valeurs. Pour trouver les rangs, on calcule le quart et les trois quarts de l'effectif total $n$, que l'on arrondit à l'entier supérieur s'ils ne sont pas entiers ; avec un tableau d'effectifs, on s'aide des **effectifs cumulés croissants**.

**Ce que cela représente.**

- **Données.** Une opératrice chronomètre 12 cycles d'un poste d'assemblage. Rangés, en secondes : 41 · 42 · 42 · 43 · 44 · 44 · 45 · 45 · 46 · 47 · 49 · 52.
- **Méthode.** Avec $n = 12$ valeurs rangées $x_1 \leq x_2 \leq \ldots \leq x_{12}$, on calcule les rangs :

  $$\frac{n}{4} = \frac{12}{4} = 3 \qquad \frac{3n}{4} = \frac{3 \times 12}{4} = 9$$

- **Résultat.** On lit les valeurs de ces rangs ; $n$ est pair, la médiane est la moyenne de $x_6$ et $x_7$ :

  $$Q_1 = x_3 = 42 \text{ s} \qquad Q_3 = x_9 = 46 \text{ s} \qquad \text{Me} = \frac{x_6 + x_7}{2} = \frac{44 + 45}{2} = 44{,}5 \text{ s}$$

- **Interprétation.** La boîte à moustaches résume ces nombres (dessin). La boîte est étroite (4 s) : la moitié des cycles sont réguliers. La moustache de droite est longue : deux cycles lents, 49 et 52 s, sont à expliquer.

![Les 12 temps de cycle en points au-dessus d'une droite graduée de 40 à 54 s, et leur boîte à moustaches : minimum 41, Q1 = 42, médiane 44,5, Q3 = 46, maximum 52 ; écart interquartile 4 s et étendue 11 s](img/desc-boite.svg)

::: demonstration Le rang des quartiles

**Données.** $n$ valeurs rangées dans l'ordre croissant, $x_1 \leq x_2 \leq \ldots \leq x_n$.

**On cherche.** Le plus petit rang $k$ pour lequel au moins un quart des valeurs sont inférieures ou égales à $x_k$, puis la même chose avec trois quarts.

**Raisonnement.** Démonstration directe : on compte les valeurs jusqu'au rang $k$, puis on compare leur part à un quart.

**Étape 1, la part des valeurs jusqu'au rang $k$.** Les valeurs $x_1$ à $x_k$ sont inférieures ou égales à $x_k$. Elles sont $k$ parmi $n$. Leur part vaut :

$$\frac{k}{n}$$

**Étape 2, la condition sur le rang.** On veut que cette part soit au moins un quart :

$$\frac{k}{n} \geq \frac{1}{4}$$

On multiplie les deux membres par $n$, qui est positif :

$$k \geq \frac{n}{4}$$

Un rang est un nombre entier. Le plus petit qui convient est $n / 4$ s'il est entier, sinon l'entier juste au-dessus.

**Étape 3, le troisième quartile.** Avec trois quarts à la place d'un quart, la condition devient :

$$k \geq \frac{3n}{4}$$

**Conclusion.** $Q_1$ et $Q_3$ sont les valeurs de rangs $n/4$ et $3n/4$, arrondis à l'entier supérieur si besoin. Ce sont des valeurs de la série, avec la même unité ; l'étendue et l'écart interquartile aussi.

**Source.** [J.-P. Lenoir, *Statistique descriptive*, cours de probabilités et statistiques, université Paris-Saclay, parties « Quantiles » et « Caractéristiques de dispersion »](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf)

:::

## Approfondissement : l'écart type (classe de seconde)

En seconde, on mesure la dispersion avec **toutes** les valeurs. Pour $n$ valeurs $x_1, \ldots, x_n$ de moyenne $\bar{x}$, la **variance** $V$ et l'**écart type** $\sigma$ sont :

$$V = \frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \cdots + (x_n - \bar{x})^2}{n}$$

$$\sigma = \sqrt{V}$$

On calcule l'écart de chaque mesure à la moyenne, on l'élève au carré (pour que les écarts négatifs ne compensent plus les positifs), on fait la moyenne de ces carrés (c'est la variance), puis on prend la racine carrée pour revenir à l'unité des mesures.

**Ce que cela représente.**

- **Données.** Les écarts à la moyenne de l'exemple travaillé : +2, −3, +1, −1 et +1 centièmes de mm.
- **Méthode.** Sur chaque écart, on construit un carré : aires 4, 9, 1, 1 et 1, soit 16 en tout. Le **carré moyen** a pour aire :

  $$V = \frac{16}{5} = 3{,}2$$

- **Résultat.** L'écart type est le côté de ce carré moyen :

  $$\sigma = \sqrt{3{,}2} \approx 1{,}79 \text{ centième de mm} \approx 0{,}018 \text{ mm}$$

- **Interprétation.** L'écart type est l'écart « typique » d'une mesure à la moyenne.

![Cinq carrés construits sur les écarts +2, −3, +1, −1, +1 centièmes, d'aires 4, 9, 1, 1, 1 ; à droite, le carré moyen d'aire 16/5 = 3,2, de côté √3,2 ≈ 1,79 : c'est l'écart type](img/desc-carres.svg)

**Ce que cela représente.**

- **Données.** Les deux lots de même moyenne, A et B (deuxième dessin).
- **Méthode.** Pour le lot A, les écarts sont −0,02, 0 et +0,02 :

  $$\sigma_A = \sqrt{\frac{0{,}02^2 + 0 + 0{,}02^2}{3}} \approx 0{,}016 \text{ mm}$$

- **Résultat.** Les écarts de B sont dix fois plus grands, donc $\sigma_B \approx 0{,}163$ mm.
- **Interprétation.** Le cadre de $\bar{x} - \sigma$ à $\bar{x} + \sigma$ est dix fois plus large pour B.

![Lot A (24,98 ; 25,00 ; 25,02) et lot B (24,80 ; 25,00 ; 25,20) sur la même droite graduée : même moyenne 25,00, cadre de x̄ − σ à x̄ + σ dix fois plus large pour B (σ ≈ 0,163 mm contre 0,016 mm)](img/desc-lots.svg)

::: demonstration La variance par les carrés

**Données.** $n$ mesures $x_1, \ldots, x_n$, de moyenne $\bar{x}$ et de variance $V$.

**On cherche.** Une écriture de $V$ plus rapide à calculer.

**Raisonnement.** Démonstration directe : on développe chaque carré, puis on additionne terme à terme.

**Étape 1, développer un carré.** L'identité remarquable du carré d'une différence donne, pour chaque mesure :

$$(x_i - \bar{x})^2 = x_i^2 - 2\,\bar{x}\,x_i + \bar{x}^2$$

**Étape 2, faire la moyenne.** On fait la moyenne des $n$ égalités, en trois morceaux :

- la moyenne des $x_i^2$ reste telle quelle ;
- la moyenne des $2\,\bar{x}\,x_i$ vaut $2\,\bar{x}$ fois la moyenne des $x_i$, donc $2\,\bar{x}^2$ ;
- la moyenne de $n$ termes tous égaux à $\bar{x}^2$ vaut $\bar{x}^2$.

**Étape 3, regrouper.** On obtient :

$$V = \frac{x_1^2 + x_2^2 + \cdots + x_n^2}{n} - 2\,\bar{x}^2 + \bar{x}^2$$

Les deux derniers termes se regroupent :

$$V = \frac{x_1^2 + x_2^2 + \cdots + x_n^2}{n} - \bar{x}^2$$

**Conclusion.** La variance est la moyenne des carrés, moins le carré de la moyenne. Elle est positive, car c'est une moyenne de carrés, donc $\sigma = \sqrt{V}$ existe. $V$ est en millimètres carrés quand les mesures sont en millimètres ; $\sigma$ revient au millimètre.

**Source.** [J.-P. Lenoir, *Statistique descriptive*, cours de probabilités et statistiques, université Paris-Saclay, partie « La variance », théorème de Koenig](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf)

:::

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $x_i$ | la $i$-ème mesure | un diamètre, un couple de serrage |
| $n$ | nombre de mesures | 5 pièces prélevées |
| $\bar{x}$ | moyenne | la cote autour de laquelle la machine produit |
| médiane | valeur du milieu, après tri | repère qui résiste aux erreurs de saisie |
| étendue | $x_{\max} - x_{\min}$ | dispersion rapide, cartes de contrôle |
| $Q_1$, $Q_3$ | premier et troisième quartiles | la moitié centrale des cotes |
| $Q_3 - Q_1$ | écart interquartile | largeur de la boîte à moustaches |
| $\sigma$ | écart type (seconde) | régularité de la machine |
| $V$ | variance (seconde) | moyenne des carrés des écarts |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    N["Statistiques<br/>descriptives"] --> P["Probabilités<br/>simples"]
    P --> B["Loi binomiale"]
    N --> L["Loi normale :<br/>σ devient un paramètre"]
    B --> L
    L --> E["Estimation, tests<br/>(BUT)"]
    L --> C["MSP, capabilité<br/>(BUT)"]
```

C'est le **premier maillon du fil rouge 4**, celui qui mène au cœur du métier : contrôler une production, décider si une machine est bien réglée, choisir une tolérance.

- **Probabilités.** Les [probabilités](probabilites-simples.md) transforment les fréquences observées en chances de tirer une pièce défectueuse.
- **Loi normale.** La [loi normale](loi-normale-echantillonnage.md) reprend la moyenne et l'écart type comme paramètres : environ 68 % des pièces tombent entre $\bar{x} - \sigma$ et $\bar{x} + \sigma$.
- **Estimation.** Au BUT, [l'estimation](estimation-tests-hypothese.md) dira ce qu'on peut affirmer de toute la production à partir de quelques pièces.
- **Capabilité.** La [capabilité](msp-capabilite.md) comparera directement $6\sigma$ à l'intervalle de tolérance.

# Exemple travaillé

**On contrôle un alésage de diamètre nominal 25 mm sur 5 pièces : 25,02 · 24,97 · 25,01 · 24,99 · 25,01 mm. Calculer la moyenne, la médiane, les quartiles et l'étendue, puis (approfondissement de seconde) l'écart type.**

**Étape 1, la moyenne.** On additionne les cinq mesures et on divise par 5 :

$$\bar{x} = \frac{25{,}02 + 24{,}97 + 25{,}01 + 24{,}99 + 25{,}01}{5}$$

$$\bar{x} = \frac{125{,}00}{5} = 25{,}00 \text{ mm}$$

**Étape 2, la médiane.** On range les valeurs : 24,97 · 24,99 · **25,01** · 25,01 · 25,02. Avec $n = 5$, la médiane est au rang 3 : 25,01 mm.

**Étape 3, les quartiles et l'étendue.** Le quart de 5 est 1,25, arrondi à 2 : $Q_1$ est la 2e valeur, 24,99 mm. Les trois quarts de 5 font 3,75, arrondi à 4 : $Q_3$ est la 4e valeur, 25,01 mm. L'étendue vaut

$$25{,}02 - 24{,}97 = 0{,}05 \text{ mm}$$

**Étape 4, l'écart type (approfondissement, seconde).** Les écarts à la moyenne sont +0,02, −0,03, +0,01, −0,01, +0,01. La somme de leurs carrés vaut

$$0{,}0004 + 0{,}0009 + 0{,}0001 + 0{,}0001 + 0{,}0001 = 0{,}0016$$

donc

$$\sigma = \sqrt{\frac{0{,}0016}{5}} = \sqrt{0{,}00032} \approx 0{,}0179 \text{ mm}$$

**Étape 5, interpréter.** La machine vise juste (moyenne 25,00 mm) et elle est régulière : la moitié centrale des pièces tient entre 24,99 et 25,01 mm, et ses pièces s'écartent typiquement de 0,018 mm de la cote visée.

![Les cinq diamètres sur une droite graduée de 24,96 à 25,03 : moyenne 25,00 (trait plein), médiane 25,01 (pointillé), cadre de x̄ − σ = 24,982 à x̄ + σ = 25,018, étendue de 24,97 à 25,02](img/desc-graphe-ex.svg)

**Sur le graphe.**

- **Points.** Chaque point est une pièce ; 25,01 apparaît deux fois, les points sont empilés.
- **Moyenne.** 25,00, au centre de gravité des points.
- **Médiane.** 25,01, un peu à droite : trois pièces sur cinq sont au-dessus de 25,00.
- **Cadre.** De $\bar{x} - \sigma$ à $\bar{x} + \sigma$ (24,982 à 25,018), il contient trois pièces sur cinq.
- **Interprétation.** La flèche du bas mesure l'étendue, 0,05 mm : toute la série tient dans 5 centièmes.

**Diviser par n ou par n − 1.** Ici, on divise par $n$ pour **décrire** les pièces mesurées. Au BUT, pour **estimer** l'écart type de toute la production à partir d'un échantillon, on divisera par $n - 1$ (voir [estimation et tests](estimation-tests-hypothese.md)).

# Pièges classiques

> **Piège classique** : calculer la médiane sans **ranger** les valeurs. La médiane de 25,02 · 24,97 · 25,01 n'est pas la deuxième valeur de la liste (24,97), mais la valeur du milieu **après tri** : 25,01.

> **Piège n°2** : croire qu'une même moyenne signifie une même qualité. Deux machines peuvent produire à 25,00 mm de moyenne, l'une avec σ = 0,01 mm, l'autre avec σ = 0,10 mm : la seconde produira des rebuts que la première ne produira jamais.

> **Piège n°3** : prendre les quartiles pour les « quarts » de l'étendue. $Q_1$ n'est pas le milieu entre le minimum et la médiane.
>
> C'est une **valeur de la série** : celle dont le rang est le quart de $n$, arrondi à l'entier supérieur, une fois les valeurs rangées. Pour les 12 temps de cycle, $Q_1 = 42$ s, et non 42,75 s (milieu de 41 et 44,5).

> **Piège n°4** : faire la moyenne des moyennes de groupes d'effectifs différents. Une équipe a produit 120 axes de moyenne 25,02 mm, une autre 80 axes de moyenne 24,97 mm. La moyenne des 200 axes est 25,00 mm, et non 24,995 mm. Chaque moyenne compte autant de fois que son effectif.

> **Piège n°5** : lire une médiane dans un tableau sans regarder les effectifs. Le milieu de la liste des valeurs 0, 1, 2, 3, 4 est 2. Pourtant, si les effectifs sont 5, 7, 4, 3 et 1, la médiane est 1. Il faut chercher le rang du milieu dans les effectifs cumulés.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'épaisseur de six plaques

**Difficulté : 1/5**

**Énoncé.** Un contrôleur mesure l'épaisseur de six plaques découpées dans la même tôle, en mm : 2,03 · 2,00 · 1,98 · 2,01 · 2,05 · 1,99.

1. Calculer l'épaisseur moyenne.
2. Ranger les valeurs et donner la médiane.
3. Calculer l'étendue.

**Solution**

1. **Moyenne.** La somme vaut 12,06 mm, et $12{,}06 / 6 = 2{,}01$ mm.
2. **Médiane.** Rangées : 1,98 · 1,99 · **2,00** · **2,01** · 2,03 · 2,05. L'effectif est pair : la médiane est la moyenne des deux valeurs du milieu, 2,005 mm.
3. **Étendue.** $2{,}05 - 1{,}98 = 0{,}07$ mm.

::: demonstration

**Données.** Six épaisseurs, en mm : 2,03 ; 2,00 ; 1,98 ; 2,01 ; 2,05 ; 1,99.

**On cherche.** La moyenne $\bar{x}$, la médiane et l'étendue.

**Raisonnement.** Démonstration directe : on applique les définitions de la moyenne, de la médiane et de l'étendue.

**Étape 1, les formules.** La moyenne est la somme des $n$ mesures divisée par leur nombre :

$$\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n}$$

Ici $n$ est pair. Une fois les valeurs rangées, la médiane est la moyenne des deux valeurs du milieu, de rangs $\frac{n}{2}$ et $\frac{n}{2} + 1$. L'étendue est l'écart entre les valeurs extrêmes :

$$e = x_{\max} - x_{\min}$$

**Étape 2, la moyenne en nombres.** On additionne les six mesures et on divise par 6 :

$$\frac{2{,}03 + 2{,}00 + 1{,}98 + 2{,}01 + 2{,}05 + 1{,}99}{6} = \frac{12{,}06}{6} = 2{,}01 \text{ mm}$$

**Étape 3, la médiane en nombres.** On range : 1,98 ; 1,99 ; 2,00 ; 2,01 ; 2,03 ; 2,05. Les rangs du milieu sont 3 et 4 :

$$\frac{2{,}00 + 2{,}01}{2} = 2{,}005 \text{ mm}$$

**Étape 4, l'étendue en nombres.**

$$2{,}05 - 1{,}98 = 0{,}07 \text{ mm}$$

**Conclusion.** Moyenne 2,01 mm, médiane 2,005 mm, étendue 0,07 mm.

:::

```python run
from statistics import mean, median

THICKNESSES = [2.03, 2.00, 1.98, 2.01, 2.05, 1.99]  # mm


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")

print(f"rangées : {' ; '.join(fr(x) for x in sorted(THICKNESSES))}")
print(f"moyenne {fr(mean(THICKNESSES))} mm ; médiane {fr(median(THICKNESSES), 3)} mm")
print(f"étendue {fr(max(THICKNESSES) - min(THICKNESSES))} mm")
```

![Exercice 1 : les six épaisseurs de plaques, en mm, sur une droite graduée de 1,97 à 2,06 : 1,98 ; 1,99 ; 2,00 ; 2,01 ; 2,03 ; 2,05 ; moyenne 2,01 (trait violet) ; médiane 2,005 (pointillé orange) ; étendue 0,07 mm](img/desc-epaisseurs.svg)

**Sur le graphe.**

- **Points bleus.** Les six plaques, placées à leur épaisseur exacte.
- **Médiane.** Le pointillé orange coupe la série en deux : trois plaques de chaque côté.
- **Moyenne.** Le trait violet est un peu à droite de la médiane, tiré par la plaque de 2,05 mm.
- **Interprétation.** Toutes les plaques tiennent dans une bande de 0,07 mm : la tôle est régulière.

## Exercice 2 — Une valeur aberrante

**Difficulté : 2/5**

Une visseuse produit des couples de serrage mesurés (N·m) : 8,2 · 7,9 · 8,1 · 12,5 · 8,0.

1. Calculer la moyenne, la médiane et l'étendue.
2. La valeur 12,5 est une erreur de saisie. Recalculer sans elle. Que remarque-t-on ?

**Solution**

1. **Avec les cinq valeurs.**

   $$\bar{x} = \frac{8{,}2 + 7{,}9 + 8{,}1 + 12{,}5 + 8{,}0}{5} = \frac{44{,}7}{5} = 8{,}94 \text{ N·m}$$

   Rangées : 7,9 · 8,0 · **8,1** · 8,2 · 12,5, donc médiane 8,1 N·m. Étendue : $12{,}5 - 7{,}9 = 4{,}6$ N·m.

2. **Sans 12,5.**

   $$\bar{x} = \frac{32{,}2}{4} = 8{,}05 \text{ N·m}$$

   Avec 4 valeurs, la médiane est la moyenne des rangs 2 et 3 :

   $$\frac{8{,}0 + 8{,}1}{2} = 8{,}05 \text{ N·m}$$

   L'étendue tombe à $8{,}2 - 7{,}9 = 0{,}3$ N·m. Une seule valeur aberrante a fait dérailler la moyenne (8,94 au lieu de 8,05) et l'étendue (4,6 au lieu de 0,3), alors que la médiane n'a presque pas bougé (8,1 au lieu de 8,05). **Un grand écart entre moyenne et médiane signale une valeur à vérifier.**

::: demonstration

**Données.** Les couples 8,2 ; 7,9 ; 8,1 ; 12,5 ; 8,0 N·m ; la valeur 12,5 est une erreur de saisie.

**On cherche.** La moyenne, la médiane et l'étendue, avec puis sans 12,5.

**Raisonnement.** Démonstration directe : on calcule les trois indicateurs avec puis sans la valeur aberrante, et on compare.

**Étape 1, les formules.** Les deux séries se traitent avec les mêmes définitions :

$$\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n} \qquad e = x_{\max} - x_{\min}$$

La médiane est la valeur de rang $\frac{n + 1}{2}$ si $n$ est impair, et la moyenne des deux valeurs du milieu si $n$ est pair.

**Étape 2, avec les cinq valeurs.** La somme vaut 44,7 N·m :

$$\frac{44{,}7}{5} = 8{,}94 \text{ N·m}$$

Rangées : 7,9 ; 8,0 ; 8,1 ; 8,2 ; 12,5. L'effectif est impair, la médiane est la 3e valeur : 8,1 N·m. L'étendue vaut $12{,}5 - 7{,}9 = 4{,}6$ N·m.

**Étape 3, sans 12,5.** Il reste quatre valeurs, de somme 32,2 N·m :

$$\frac{32{,}2}{4} = 8{,}05 \text{ N·m}$$

L'effectif est pair, la médiane est la moyenne des 2e et 3e valeurs :

$$\frac{8{,}0 + 8{,}1}{2} = 8{,}05 \text{ N·m}$$

L'étendue vaut $8{,}2 - 7{,}9 = 0{,}3$ N·m.

**Conclusion.** La valeur aberrante fait passer la moyenne de 8,05 à 8,94 N·m et l'étendue de 0,3 à 4,6 N·m, alors que la médiane passe seulement de 8,05 à 8,1 N·m.

:::

```python run
from statistics import mean, median
avec = [8.2, 7.9, 8.1, 12.5, 8.0]
sans = [8.2, 7.9, 8.1, 8.0]
for nom, x in (("avec 12,5", avec), ("sans 12,5", sans)):
    print(f"{nom} : moyenne {mean(x):.2f}, médiane {median(x):.2f}, étendue {max(x) - min(x):.1f} N·m".replace(".", ","))
```

![1. Les cinq couples sur une droite de 7,5 à 13 N·m : médiane 8,1, moyenne 8,94 tirée vers 12,5, étendue 4,6. 2. Les quatre couples restants, à l'échelle agrandie dix fois : moyenne et médiane confondues en 8,05, étendue 0,3](img/desc-graphe-ex1.svg)

**Sur le graphe.**

- **En haut.** Les quatre bonnes mesures forment un paquet serré autour de 8 N·m ; la valeur 12,5 est isolée à droite.
- **Moyenne et médiane.** La moyenne (pointillé violet) quitte le paquet ; la médiane (trait orange) y reste.
- **En bas.** Sans l'erreur, l'échelle est agrandie dix fois : moyenne et médiane tombent toutes deux en 8,05.
- **Interprétation.** Une seule valeur aberrante suffit à fausser la moyenne, pas la médiane.

## Exercice 3 — Vingt pièces regroupées en tableau

**Difficulté : 3/5**

On a mesuré 20 diamètres et regroupé les résultats :

| Diamètre (mm) | 24,97 | 24,98 | 24,99 | 25,00 | 25,01 | 25,02 | 25,03 |
|---|---|---|---|---|---|---|---|
| Effectif | 1 | 2 | 4 | 6 | 4 | 2 | 1 |

1. Calculer la moyenne et la médiane.
2. Calculer les effectifs cumulés croissants, puis le premier quartile, le troisième quartile et l'écart interquartile.
3. Approfondissement (seconde) : calculer l'écart type (travailler en centièmes de mm, en écart à 25,00), puis compter les pièces situées entre $\bar{x} - \sigma$ et $\bar{x} + \sigma$.

**Solution**

1. **Moyenne.** Chaque valeur compte autant de fois que son effectif. En écart à 25,00, en centièmes :

   $$1 \times (-3) + 2 \times (-2) + 4 \times (-1) + 6 \times 0 + 4 \times 1 + 2 \times 2 + 1 \times 3 = 0$$

   La somme des écarts est nulle, donc $\bar{x} = 25{,}00$ mm. **Médiane** : avec 20 valeurs, c'est la moyenne des valeurs de rangs 10 et 11. Les effectifs cumulés valent 1, 3, 7, 13… : les rangs 8 à 13 valent 25,00, donc la médiane est 25,00 mm.

2. **Quartiles.** Les effectifs cumulés croissants sont 1 ; 3 ; 7 ; 13 ; 17 ; 19 ; 20.

   - **Premier quartile.** Le quart de 20 est 5 : $Q_1$ est la 5e valeur. Les rangs 4 à 7 valent 24,99, donc $Q_1 = 24{,}99$ mm.
   - **Troisième quartile.** Les trois quarts de 20 font 15 : $Q_3$ est la 15e valeur. Les rangs 14 à 17 valent 25,01, donc $Q_3 = 25{,}01$ mm.
   - **Interprétation.** L'écart interquartile vaut $25{,}01 - 24{,}99 = 0{,}02$ mm : la moitié centrale des pièces tient dans 2 centièmes.

3. **Écart type (approfondissement).** Somme des carrés des écarts, pondérés par les effectifs :

   $$1 \times 9 + 2 \times 4 + 4 \times 1 + 0 + 4 \times 1 + 2 \times 4 + 1 \times 9 = 42$$

   $$\sigma = \sqrt{\frac{42}{20}} = \sqrt{2{,}1} \approx 1{,}45 \text{ centième} \approx 0{,}0145 \text{ mm}$$

   **Pièces proches du centre.** L'intervalle va de 24,9855 à 25,0145 mm : il contient les valeurs 24,99, 25,00 et 25,01, soit $4 + 6 + 4 = 14$ pièces sur 20, **70 %**.

```python run
diam = [24.97, 24.98, 24.99, 25.00, 25.01, 25.02, 25.03]
eff = [1, 2, 4, 6, 4, 2, 1]
n = sum(eff)
m = sum(d * e for d, e in zip(diam, eff)) / n
var = sum(e * (d - m) ** 2 for d, e in zip(diam, eff)) / n
s = var ** 0.5
dedans = sum(e for d, e in zip(diam, eff) if abs(d - m) <= s)
print(f"n = {n}, moyenne = {m:.3f} mm, écart type = {s:.4f} mm".replace(".", ","))
print(f"entre x̄ − σ et x̄ + σ : {dedans} pièces sur {n} ({dedans / n:.0%})")
```

::: demonstration

**Données.** Vingt diamètres : 24,97 (effectif 1) ; 24,98 (2) ; 24,99 (4) ; 25,00 (6) ; 25,01 (4) ; 25,02 (2) ; 25,03 (1).

**On cherche.** La moyenne, la médiane, les quartiles, puis l'écart type.

**Raisonnement.** Démonstration directe : les écarts à une valeur centrale simplifient la moyenne, les effectifs cumulés donnent la médiane et les quartiles.

**Étape 1, la moyenne avec les écarts.** On choisit une valeur $c$ et on pose $d_i = x_i - c$, d'effectif $n_i$. Chaque mesure vaut $c + d_i$, donc :

$$\bar{x} = c + \frac{n_1 d_1 + n_2 d_2 + \cdots + n_k d_k}{n}$$

**Étape 2, l'écart type avec les écarts.** Si $\bar{x} = c$, les $d_i$ sont les écarts à la moyenne :

$$\sigma = \sqrt{\frac{n_1 d_1^2 + n_2 d_2^2 + \cdots + n_k d_k^2}{n}}$$

**Étape 3, la moyenne en nombres.** On prend 25,00 pour valeur centrale. En centièmes, la somme pondérée des écarts vaut :

$$-3 - 4 - 4 + 0 + 4 + 4 + 3 = 0$$

La moyenne est donc la valeur centrale, 25,00 mm.

**Étape 4, la médiane et les quartiles en nombres.** Les effectifs cumulés croissants sont 1 ; 3 ; 7 ; 13 ; 17 ; 19 ; 20. Les 10e et 11e valeurs valent 25,00 : la médiane est 25,00 mm.

Le quart de 20 est 5 et la 5e valeur est 24,99 : $Q_1 = 24{,}99$ mm. Les trois quarts de 20 font 15 et la 15e valeur est 25,01 : $Q_3 = 25{,}01$ mm. L'écart interquartile vaut 0,02 mm.

**Étape 5, l'écart type en nombres.** La somme pondérée des carrés des écarts vaut 42 centièmes au carré :

$$\sqrt{\frac{42}{20}} \approx 1{,}45 \text{ centième}$$

**Conclusion.** $\bar{x} = 25{,}00$ mm, médiane 25,00 mm, $Q_1 = 24{,}99$ mm, $Q_3 = 25{,}01$ mm, et $\sigma \approx 0{,}0145$ mm ; 14 pièces sur 20 sont entre $\bar{x} - \sigma$ et $\bar{x} + \sigma$.

:::

```python run
import math
diam = [24.97, 24.98, 24.99, 25.00, 25.01, 25.02, 25.03]
eff = [1, 2, 4, 6, 4, 2, 1]
serie = [d for d, e in zip(diam, eff) for _ in range(e)]
n = len(serie)
q1 = serie[math.ceil(n / 4) - 1]
q3 = serie[math.ceil(3 * n / 4) - 1]
mediane = (serie[n // 2 - 1] + serie[n // 2]) / 2
print("effectifs cumulés :", [sum(eff[:k + 1]) for k in range(len(eff))])
print(f"médiane {mediane:.2f} ; Q1 {q1:.2f} ; Q3 {q3:.2f} ; écart interquartile {q3 - q1:.2f} mm".replace(".", ","))
```

![Histogramme des 20 diamètres de 24,97 à 25,03 mm, effectifs 1, 2, 4, 6, 4, 2, 1 ; moyenne = médiane = 25,00 ; bande de x̄ − σ = 24,9855 à x̄ + σ = 25,0145 contenant les trois barres vertes (14 pièces)](img/desc-graphe-ex2.svg)

**Sur le graphe.**

- **Forme.** L'histogramme est symétrique autour de 25,00 : moyenne et médiane sont confondues.
- **Quartiles.** La 5e pièce est dans la barre 24,99 ($Q_1$), la 15e dans la barre 25,01 ($Q_3$).
- **Bande orange.** De $\bar{x} - \sigma$ à $\bar{x} + \sigma$, elle contient trois barres vertes : 14 pièces sur 20, soit 70 %.
- **Interprétation.** Cette forme en cloche et cette proportion proche de 68 % annoncent la [loi normale](loi-normale-echantillonnage.md).

## Exercice 4 — Les pièces défectueuses de la journée

**Difficulté : 3/5**

**Énoncé.** Pendant 20 jours, un atelier note chaque soir le nombre de pièces défectueuses sorties d'une presse.

| Défauts dans la journée | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Nombre de jours | 5 | 7 | 4 | 3 | 1 |

1. Calculer le nombre moyen de défauts par jour.
2. Calculer les effectifs cumulés croissants, puis la médiane, $Q_1$ et $Q_3$.
3. Le responsable vise « au plus un défaut par jour, au moins 3 jours sur 4 ». L'objectif est-il atteint ?

**Solution**

1. **Moyenne.** Il y a $0 \times 5 + 1 \times 7 + 2 \times 4 + 3 \times 3 + 4 \times 1 = 28$ défauts en 20 jours : $28 / 20 = 1{,}4$ défaut par jour.
2. **Effectifs cumulés.** 5 ; 12 ; 16 ; 19 ; 20. La médiane est la moyenne des valeurs de rangs 10 et 11, toutes deux égales à 1 : médiane 1. Le rang de $Q_1$ est $20 / 4 = 5$, donc $Q_1 = 0$ ; celui de $Q_3$ est 15, donc $Q_3 = 2$.
3. **Objectif.** Il y a eu au plus un défaut pendant 12 jours sur 20, soit 60 %. C'est moins que 75 % : l'objectif n'est pas atteint.

::: demonstration

**Données.** Série de 20 jours : 0 défaut (5 jours), 1 (7 jours), 2 (4 jours), 3 (3 jours), 4 (1 jour).

**On cherche.** La moyenne, la médiane, $Q_1$, $Q_3$, puis la part des jours avec au plus un défaut.

**Raisonnement.** Démonstration directe : moyenne pondérée par les effectifs, puis lecture des rangs dans les effectifs cumulés.

**Étape 1, les formules.** Chaque valeur $v_i$ compte autant de fois que son effectif $n_i$ :

$$\bar{x} = \frac{n_1 v_1 + n_2 v_2 + \cdots + n_k v_k}{n}$$

La part des jours qui ont au plus $v$ défauts est l'effectif cumulé $N_v$ divisé par l'effectif total :

$$f = \frac{N_v}{n}$$

**Étape 2, la moyenne en nombres.** On remplace les valeurs et les effectifs :

$$\frac{0 \times 5 + 1 \times 7 + 2 \times 4 + 3 \times 3 + 4 \times 1}{20} = \frac{28}{20} = 1{,}4$$

**Étape 3, les effectifs cumulés.** On additionne les effectifs de gauche à droite : 5, puis $5 + 7 = 12$, puis 16, 19 et 20.

**Étape 4, la médiane.** L'effectif 20 est pair : la médiane est la moyenne des valeurs de rangs 10 et 11. Les rangs 6 à 12 valent 1, donc la médiane vaut 1.

**Étape 5, les quartiles.** Le quart de 20 est 5 : $Q_1$ est la valeur de rang 5, qui vaut 0 (rangs 1 à 5). Les trois quarts de 20 font 15 : $Q_3$ est la valeur de rang 15, qui vaut 2 (rangs 13 à 16).

**Étape 6, l'objectif.** Les jours à 0 ou 1 défaut sont au nombre de 12, l'effectif cumulé sous la valeur 1 :

$$\frac{12}{20} = 0{,}6 = 60\ \%$$

**Conclusion.** Moyenne 1,4 défaut par jour, médiane 1, $Q_1 = 0$, $Q_3 = 2$ ; 60 % des jours ont au plus un défaut, moins que les 75 % visés.

:::

```python run
DEFECTS = [0, 1, 2, 3, 4]
DAYS = [5, 7, 4, 3, 1]
TARGET_SHARE = 0.75


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")

series = [d for d, n in zip(DEFECTS, DAYS) for _ in range(n)]
size = len(series)
cumulated = [sum(DAYS[:k + 1]) for k in range(len(DAYS))]
median_value = (series[size // 2 - 1] + series[size // 2]) / 2
q1 = series[-(-size // 4) - 1]
q3 = series[-(-3 * size // 4) - 1]
share = cumulated[1] / size
print(f"moyenne {fr(sum(series) / size)} défaut par jour ; effectifs cumulés {cumulated}")
print(f"médiane {fr(median_value, 0)} ; Q1 = {q1} ; Q3 = {q3}")
print(f"au plus un défaut : {fr(100 * share, 0)} % des jours ; objectif atteint : {'oui' if share >= TARGET_SHARE else 'non'}")
```

![Exercice 4 : diagramme en bâtons du nombre de pièces défectueuses par jour, sur 20 jours : 0 défaut 5 jours, 1 défaut 7 jours, 2 défauts 4 jours, 3 défauts 3 jours, 4 défauts 1 jour ; effectifs cumulés 5, 12, 16, 19, 20 ; Q1 = 0, médiane 1, Q3 = 2](img/desc-defauts.svg)

**Sur le graphe.**

- **Bâtons.** La hauteur de chaque bâton est le nombre de jours ; le cumul est écrit dessous.
- **Repères.** $Q_1$, la médiane et $Q_3$ tombent sur les bâtons 0, 1 et 2 : la moitié centrale des jours compte de 0 à 2 défauts.
- **Interprétation.** Les deux premiers bâtons ne réunissent que 12 jours sur 20 : il faudrait au moins 15 jours pour tenir l'objectif.

## Exercice 5 — La moyenne de trois équipes

**Difficulté : 4/5**

**Énoncé.** Un tour produit des axes de diamètre visé 25,00 mm. L'équipe du matin a produit 120 axes, de diamètre moyen 25,02 mm ; l'équipe de l'après-midi 80 axes, de diamètre moyen 24,97 mm.

1. Un technicien annonce : « la moyenne des deux équipes vaut $(25{,}02 + 24{,}97) / 2 = 24{,}995$ mm ». Pourquoi est-ce faux ? Calculer la vraie moyenne des 200 axes.
2. L'équipe de nuit va produire 50 axes. Quel diamètre moyen doit-elle obtenir pour que la moyenne des 250 axes de la journée vaille 25,01 mm ?

**Solution**

1. **Moyenne des 200 axes.** Les deux équipes n'ont pas produit autant d'axes : chaque moyenne doit compter autant de fois que son effectif. La somme des diamètres vaut $120 \times 25{,}02 + 80 \times 24{,}97 = 5\,000$ mm, et $5\,000 / 200 = 25{,}00$ mm.
2. **Équipe de nuit.** La journée doit totaliser $250 \times 25{,}01 = 6\,252{,}5$ mm. La nuit doit donc apporter $6\,252{,}5 - 5\,000 = 1\,252{,}5$ mm, soit une moyenne de $1\,252{,}5 / 50 = 25{,}05$ mm.

::: demonstration

**Données.** Matin : 120 axes, moyenne 25,02 mm ; après-midi : 80 axes, moyenne 24,97 mm ; nuit : 50 axes ; moyenne voulue sur la journée : 25,01 mm.

**On cherche.** La moyenne des 200 premiers axes, puis la moyenne $m$ que doit obtenir l'équipe de nuit.

**Raisonnement.** Démonstration directe : une moyenne multipliée par son effectif redonne la somme des valeurs ; on additionne les sommes, puis on divise par l'effectif total.

**Étape 1, la moyenne de deux groupes.** On note $n_1$ et $n_2$ les effectifs, $\bar{x}_1$ et $\bar{x}_2$ les moyennes. La somme des valeurs d'un groupe est son effectif fois sa moyenne :

$$\bar{x} = \frac{n_1\bar{x}_1 + n_2\bar{x}_2}{n_1 + n_2}$$

**Étape 2, la moyenne du troisième groupe.** On veut la moyenne $M$ sur les trois groupes, avec $n_3$ axes de nuit. On écrit l'égalité des sommes :

$$n_1\bar{x}_1 + n_2\bar{x}_2 + n_3 m = (n_1 + n_2 + n_3)M$$

On retranche la somme des deux premiers groupes, puis on divise par $n_3$ :

$$m = \frac{(n_1 + n_2 + n_3)M - (n_1\bar{x}_1 + n_2\bar{x}_2)}{n_3}$$

**Étape 3, les 200 axes en nombres.** Les sommes valent $120 \times 25{,}02 = 3\,002{,}4$ mm et $80 \times 24{,}97 = 1\,997{,}6$ mm :

$$\frac{3\,002{,}4 + 1\,997{,}6}{200} = \frac{5\,000}{200} = 25{,}00 \text{ mm}$$

La demi-somme 24,995 mm donnerait autant de poids aux 80 axes qu'aux 120 : elle est fausse.

**Étape 4, la nuit en nombres.** La somme voulue sur 250 axes est $250 \times 25{,}01 = 6\,252{,}5$ mm :

$$\frac{6\,252{,}5 - 5\,000}{50} = \frac{1\,252{,}5}{50} = 25{,}05 \text{ mm}$$

**Conclusion.** Les 200 premiers axes ont une moyenne de 25,00 mm ; l'équipe de nuit doit obtenir 25,05 mm de moyenne pour que la journée soit à 25,01 mm.

:::

```python run
TEAMS = {"matin": (120, 25.02), "après-midi": (80, 24.97)}  # (axes, mean in mm)
NIGHT_COUNT = 50
DAY_TARGET = 25.01  # mm


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")

count = sum(n for n, _ in TEAMS.values())
total = sum(n * m for n, m in TEAMS.values())
naive = sum(m for _, m in TEAMS.values()) / len(TEAMS)
print(f"demi-somme {fr(naive, 3)} mm ; vraie moyenne des {count} axes : {fr(total / count)} mm")
night_mean = (DAY_TARGET * (count + NIGHT_COUNT) - total) / NIGHT_COUNT
print(f"moyenne à obtenir par l'équipe de nuit : {fr(night_mean)} mm")
```

![Exercice 5 : la moyenne de la journée est le point d'équilibre ; chaque équipe est un poids placé à sa moyenne, de hauteur proportionnelle à son nombre de pièces : matin : 120 pièces à 25,02 mm, après-midi : 80 pièces à 24,97 mm, nuit : 50 pièces à 25,05 mm ; journée : 25,01 mm ; matin + après-midi : 25,00 mm](img/desc-equipes.svg)

**Sur le graphe.**

- **Poids.** Chaque équipe est un bloc posé à son diamètre moyen ; sa hauteur est son nombre d'axes.
- **Pointillé gris.** Sans la nuit, la barre s'équilibre à 25,00 mm, plus près du gros bloc du matin que la demi-somme 24,995.
- **Triangle violet.** Avec le bloc de nuit à 25,05 mm, l'équilibre glisse à 25,01 mm.
- **Interprétation.** Une moyenne est un point d'équilibre : les effectifs jouent le rôle des masses.

## Exercice 6 — Quelle machine pour une cote serrée ?

**Difficulté : 4/5**

**Énoncé.** Deux centres d'usinage produisent la même cote, 40,00 mm avec une tolérance de ±0,10 mm (de 39,90 à 40,10 mm). On mesure 5 pièces sur chacun.

- Machine A : 40,02 · 39,97 · 40,01 · 39,99 · 40,01 mm
- Machine B : 40,09 · 39,92 · 40,05 · 39,98 · 40,06 mm

1. Calculer la moyenne, la médiane, les quartiles et l'étendue de chaque machine, puis tracer les deux boîtes à moustaches face à la tolérance.
2. Les 10 pièces sont-elles conformes ? Cela suffit-il à juger les machines ?
3. Approfondissement (seconde) : calculer l'écart type de chaque machine. En pratique, presque toutes les pièces tombent à moins de $3\sigma$ de la moyenne (on le justifiera avec la [loi normale](loi-normale-echantillonnage.md)). Calculer $\bar{x} - 3\sigma$ et $\bar{x} + 3\sigma$ pour chaque machine et conclure.

![Une cote de 40,00 ± 0,10 mm (de 39,90 à 40,10 mm), produite par deux centres d'usinage A et B ; on mesure 5 pièces sur chacun au pied à coulisse. A : 40,02 ; 39,97 ; 40,01 ; 39,99 ; 40,01. B : 40,09 ; 39,92 ; 40,05 ; 39,98 ; 40,06](img/desc-pivot.svg)

**Solution**

1. **Machine A.** Les mesures sont celles de l'exemple travaillé, décalées de 15 mm. Rangées : 39,97 ; 39,99 ; 40,01 ; 40,01 ; 40,02.

   $$\bar{x}_A = 40{,}00 \text{ mm} \qquad \text{étendue} = 0{,}05 \text{ mm}$$

   La médiane est la 3e valeur, 40,01 mm ; $Q_1$ est la 2e valeur, 39,99 mm, et $Q_3$ la 4e, 40,01 mm.

   **Machine B.** Rangées : 39,92 ; 39,98 ; 40,05 ; 40,06 ; 40,09.

   $$\bar{x}_B = \frac{200{,}10}{5} = 40{,}02 \text{ mm} \qquad \text{étendue} = 40{,}09 - 39{,}92 = 0{,}17 \text{ mm}$$

   La médiane vaut 40,05 mm, $Q_1 = 39{,}98$ mm et $Q_3 = 40{,}06$ mm.

   ![Les boîtes à moustaches des machines A et B entre les limites de tolérance 39,90 et 40,10 mm : A, de 39,97 à 40,02, boîte de 39,99 à 40,01 ; B, de 39,92 à 40,09, boîte de 39,98 à 40,06](img/desc-graphe-ex3-boites.svg)

   La boîte de A est étroite (0,02 mm) et loin des limites ; celle de B est quatre fois plus large (0,08 mm) et ses moustaches touchent presque les deux limites.

   **Écart type (approfondissement).** Pour A, $\sigma_A \approx 0{,}018$ mm (exemple travaillé). Pour B, écarts à 40,02 : +0,07, −0,10, +0,03, −0,04, +0,04. Somme des carrés :

   $$0{,}0049 + 0{,}0100 + 0{,}0009 + 0{,}0016 + 0{,}0016 = 0{,}0190$$

   $$\sigma_B = \sqrt{\frac{0{,}0190}{5}} = \sqrt{0{,}0038} \approx 0{,}062 \text{ mm}$$

2. **Conformité.** Les 10 pièces sont entre 39,90 et 40,10 : toutes conformes. Mais les pièces de B frôlent les deux limites (39,92 et 40,09).

   - **Centre.** Les moyennes sont presque égales.
   - **Dispersion.** Étendue 0,17 mm pour B contre 0,05 mm pour A ; écart interquartile 0,08 mm contre 0,02 mm ; σ 3,5 fois plus grand pour B.
   - **Interprétation.** C'est la dispersion qui fait la différence entre les deux machines.

3. **Zone à ±3σ (approfondissement).**

   $$A : 40{,}00 \pm 3 \times 0{,}018 \text{, de } 39{,}946 \text{ à } 40{,}054 \text{ mm}$$

   $$B : 40{,}02 \pm 3 \times 0{,}062 \text{, de } 39{,}835 \text{ à } 40{,}205 \text{ mm}$$

   La zone de A tient largement dans la tolérance. Celle de B déborde des deux côtés : sur une série, B produira des pièces trop petites **et** trop grandes, même si les 5 premières étaient bonnes.

```python run
from statistics import mean, pstdev
machines = {"A": [40.02, 39.97, 40.01, 39.99, 40.01],
            "B": [40.09, 39.92, 40.05, 39.98, 40.06]}
for nom, x in machines.items():
    m, s = mean(x), pstdev(x)
    bas, haut = m - 3 * s, m + 3 * s
    ok = 39.90 <= bas and haut <= 40.10
    print(f"{nom} : moyenne {m:.3f}, σ {s:.4f}, ±3σ de {bas:.3f} à {haut:.3f} -> {'dans' if ok else 'hors'} tolérance".replace(".", ","))
```

::: demonstration

**Données.** A : 40,02 ; 39,97 ; 40,01 ; 39,99 ; 40,01 mm. B : 40,09 ; 39,92 ; 40,05 ; 39,98 ; 40,06 mm. Tolérance : de 39,90 à 40,10 mm.

**On cherche.** Les indicateurs de chaque machine et la machine à choisir.

**Raisonnement.** Démonstration directe : on calcule les mêmes indicateurs pour les deux machines, puis on compare leur dispersion à la tolérance.

**Étape 1, les formules.** Pour chaque machine, la moyenne et l'étendue sont :

$$\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n} \qquad e = x_{\max} - x_{\min}$$

L'écart type (seconde) mesure la dispersion avec toutes les valeurs :

$$\sigma = \sqrt{\frac{(x_1 - \bar{x})^2 + \cdots + (x_n - \bar{x})^2}{n}}$$

Presque toutes les pièces sont entre $\bar{x} - 3\sigma$ et $\bar{x} + 3\sigma$. On compare cette zone à la tolérance.

**Étape 2, les moyennes en nombres.** Les sommes valent 200,00 mm pour A et 200,10 mm pour B :

$$\frac{200{,}00}{5} = 40{,}00 \text{ mm} \qquad \frac{200{,}10}{5} = 40{,}02 \text{ mm}$$

**Étape 3, les rangs en nombres.** Le quart de 5 vaut 1,25, arrondi à l'entier supérieur : rang 2 pour $Q_1$. Les trois quarts de 5 valent 3,75 : rang 4 pour $Q_3$. La médiane est au rang 3.

Pour A : $Q_1 = 39{,}99$, médiane 40,01, $Q_3 = 40{,}01$. Pour B : $Q_1 = 39{,}98$, médiane 40,05, $Q_3 = 40{,}06$.

**Étape 4, la dispersion en nombres.** Étendues : $40{,}02 - 39{,}97 = 0{,}05$ mm pour A et $40{,}09 - 39{,}92 = 0{,}17$ mm pour B. Écarts interquartiles : 0,02 mm pour A et 0,08 mm pour B.

**Étape 5, les écarts types en nombres (seconde).** On trouve environ 0,018 mm pour A et $\sqrt{0{,}0038} \approx 0{,}062$ mm pour B. Les zones sont $40{,}00 \pm 0{,}054$ et $40{,}02 \pm 0{,}185$ mm ; seule celle de A est entre 39,90 et 40,10.

**Conclusion.** Les deux machines ont presque la même moyenne, mais B est trois à quatre fois plus dispersée : on usine la cote serrée sur la machine A.

:::

```python run
import math
from statistics import mean, pstdev
machines = {"A": [40.02, 39.97, 40.01, 39.99, 40.01],
            "B": [40.09, 39.92, 40.05, 39.98, 40.06]}
for nom, x in machines.items():
    r = sorted(x)
    q1, me, q3 = r[math.ceil(len(r) / 4) - 1], r[len(r) // 2], r[math.ceil(3 * len(r) / 4) - 1]
    print(f"{nom} : Q1 {q1:.2f}, médiane {me:.2f}, Q3 {q3:.2f}, écart interquartile {q3 - q1:.2f}, étendue {r[-1] - r[0]:.2f} mm".replace(".", ","))
```

![Les mesures des machines A et B sur une droite de 39,80 à 40,22 mm, avec les limites de tolérance 39,90 et 40,10 en rouge : la zone x̄ ± 3σ de A (39,946 à 40,054) est dans la tolérance, celle de B (39,835 à 40,205) déborde des deux côtés](img/desc-graphe-ex3.svg)

**Sur le graphe.**

- **Traits rouges.** Ce sont les limites de tolérance.
- **Machine A.** Ses points sont groupés autour de 40,00 ; leur cadre à ±3σ reste loin des limites.
- **Machine B.** Ses points sont étalés de 39,92 à 40,09 ; leur cadre à ±3σ traverse les deux traits rouges.
- **Interprétation.** C'est là, hors des limites, que tomberont les futurs rebuts de B.

**Décision : on usine la cote 40,00 ± 0,10 sur la machine A (zone à ±3σ de 39,946 à 40,054 mm, dans la tolérance) ; la machine B (σ ≈ 0,062 mm, zone de 39,835 à 40,205 mm) est réservée aux cotes larges et part en contrôle (jeux, usure de broche) avant toute cote serrée.**

## Exercice 7 — Quand changer l'outil qui s'use ? (exercice pivot : production)

**Difficulté : 5/5**

**Énoncé.** Un tour automatique produit des bagues de cote 20,00 ± 0,05 mm, donc de 19,95 à 20,05 mm. L'outil s'use, et les pièces grossissent peu à peu. Toutes les heures, le régleur mesure 5 pièces, en mm.

| Heure $t$ | Mesures (mm) |
|---|---|
| 0 h | 19,97 · 19,99 · 19,98 · 19,96 · 20,00 |
| 1 h | 19,99 · 19,97 · 20,01 · 19,99 · 19,99 |
| 2 h | 20,00 · 20,02 · 19,98 · 20,01 · 19,99 |
| 3 h | 20,01 · 20,03 · 19,99 · 20,02 · 20,00 |
| 4 h | 20,03 · 20,01 · 20,02 · 20,04 · 20,00 |

![Exercice 7, les mesures : toutes les heures, 5 pièces mesurées, en mm, de t = 0 à t = 4 h ; la cote est 20,00 ± 0,05 mm (limites rouges mini 19,95 et maxi 20,05) ; les nuages de points montent d'heure en heure : l'outil s'use](img/desc-derive.svg)

**Rappel.** Une [fonction affine](../fil-1-linearite/proportionnalite-fonctions.md) s'écrit $f(t) = a\,t + b$ : quand $t$ augmente de 1, $f(t)$ augmente de $a$, et $b = f(0)$. Sa représentation graphique est une droite.

1. Calculer la moyenne et l'étendue de chaque prélèvement. Toutes les pièces mesurées sont-elles conformes ?
2. Montrer que la moyenne $m(t)$ est une fonction affine du temps, et donner son expression.
3. Dans chaque prélèvement, les pièces restent à au plus 0,02 mm de la moyenne. En supposant que l'usure continue au même rythme, à quel instant la plus grosse pièce atteindra-t-elle 20,05 mm ?
4. Le régleur peut recentrer l'outil à tout moment, ce qui ramène la moyenne à 19,98 mm. Quand doit-il le faire ?

**Solution**

1. **Prélèvements.** Les moyennes valent 19,98 ; 19,99 ; 20,00 ; 20,01 et 20,02 mm, et chaque étendue vaut 0,04 mm. Toutes les mesures sont entre 19,96 et 20,04 mm : elles sont conformes.
2. **Fonction affine.** La moyenne augmente de 0,01 mm chaque heure, à partir de 19,98 mm : $m(t) = 19{,}98 + 0{,}01\,t$, avec $t$ en heures.
3. **Instant limite.** La plus grosse pièce mesure environ $m(t) + 0{,}02$. On résout $19{,}98 + 0{,}01\,t + 0{,}02 = 20{,}05$ : $t = 5$ h.
4. **Recentrage.** À 5 h, des pièces seraient au maxi. Le régleur recentre l'outil un peu avant, à la mesure de 4 h, puis toutes les 4 heures.

::: demonstration

**Données.** Cote 20,00 ± 0,05 mm ; cinq prélèvements de 5 pièces, à $t = 0, 1, 2, 3, 4$ h ; écart des pièces à la moyenne : au plus 0,02 mm.

**On cherche.** Les moyennes et étendues, l'expression de $m(t)$, l'instant où la plus grosse pièce atteint 20,05 mm, puis le moment du recentrage.

**Raisonnement.** Démonstration directe : on calcule les moyennes, on vérifie que leurs accroissements sont constants, puis on résout une équation du premier degré.

**Étape 1, la fonction affine.** Si la moyenne augmente toujours de la même valeur $a$ d'une heure à la suivante, c'est une fonction affine du temps, d'ordonnée à l'origine $b = m(0)$ :

$$m(t) = a\,t + b$$

**Étape 2, l'instant limite.** On note $d$ l'écart maximal d'une pièce à la moyenne et $L$ la cote maximale.

:::: calcul L'heure où la plus grosse pièce atteint la limite
- [3] La plus grosse pièce mesure au plus $m(t) + d$. Elle atteint la limite quand :

  $$a\,t + b + d = L$$

- [4] On retranche $b + d$ aux deux membres :

  $$a\,t = L - b - d$$

- [1] On divise par $a$, qui n'est pas nul :

  $$t = \frac{L - b - d}{a}$$

::::

**Étape 3, les moyennes en nombres.** On additionne les 5 mesures de chaque heure et on divise par 5 :

$$\frac{99{,}90}{5} = 19{,}98 \qquad \frac{99{,}95}{5} = 19{,}99 \qquad \frac{100{,}00}{5} = 20{,}00 \qquad \frac{100{,}05}{5} = 20{,}01 \qquad \frac{100{,}10}{5} = 20{,}02$$

Chaque étendue vaut 0,04 mm : par exemple, à 0 h, $20{,}00 - 19{,}96 = 0{,}04$. La plus petite mesure est 19,96 mm et la plus grande 20,04 mm, toutes deux entre 19,95 et 20,05 mm.

**Étape 4, la fonction en nombres.** D'une heure à la suivante, la moyenne augmente toujours de 0,01 mm. Le coefficient vaut donc 0,01 mm/h et l'ordonnée à l'origine 19,98 mm.

**Étape 5, l'instant limite en nombres.** On remplace dans la formule :

$$\frac{20{,}05 - 19{,}98 - 0{,}02}{0{,}01} = \frac{0{,}05}{0{,}01} = 5 \text{ h}$$

**Étape 6, le recentrage.** Un recentrage ramène la moyenne à 19,98 mm, donc la plus petite pièce à 19,96 mm, au-dessus du mini. Les pièces restent conformes pendant 5 h après chaque recentrage ; en recentrant toutes les 4 heures, on garde une heure de marge.

**Conclusion.** $m(t) = 19{,}98 + 0{,}01\,t$ ; la plus grosse pièce atteindrait 20,05 mm à $t = 5$ h. Le régleur recentre l'outil toutes les 4 heures, à chaque mesure de 4 h.

:::

```python run
SAMPLES = [
    [19.97, 19.99, 19.98, 19.96, 20.00],
    [19.99, 19.97, 20.01, 19.99, 19.99],
    [20.00, 20.02, 19.98, 20.01, 19.99],
    [20.01, 20.03, 19.99, 20.02, 20.00],
    [20.03, 20.01, 20.02, 20.04, 20.00],
]
LOWER, UPPER = 19.95, 20.05  # mm, tolerance
HALF_SPREAD = 0.02           # mm, pieces around the mean


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")

means = [sum(s) / len(s) for s in SAMPLES]
for hour, (sample, m) in enumerate(zip(SAMPLES, means)):
    ok = all(LOWER <= x <= UPPER for x in sample)
    print(f"{hour} h : moyenne {fr(m)} mm, étendue {fr(max(sample) - min(sample))} mm, conformes : {'oui' if ok else 'non'}")
steps = {round(b - a, 4) for a, b in zip(means, means[1:])}
slope, start = steps.pop(), means[0]
print(f"accroissement constant : {'oui' if not steps else 'non'} ; m(t) = {fr(start)} + {fr(slope)} t")
limit = (UPPER - HALF_SPREAD - start) / slope
print(f"la plus grosse pièce atteint {fr(UPPER)} mm à t = {fr(limit, 1)} h")
```

![Exercice 7 : moyennes horaires, de 19,98 mm à 0 h à 20,02 mm à 4 h, alignées sur la droite m(t) = 19,98 + 0,01 t ; les pièces restent à 0,02 mm au plus de la moyenne (bande bleue) ; le haut de la bande, m(t) + 0,02, atteint le maxi 20,05 mm à t = 5 h](img/desc-derive-graphe.svg)

**Sur le graphe.**

- **Points violets.** Les cinq moyennes sont alignées : c'est la droite de la fonction affine $m$, prolongée en pointillé après 4 h.
- **Bande bleue.** Elle contient les pièces, à 0,02 mm au plus de la moyenne ; son bord haut, $m(t) + 0{,}02$, monte avec l'usure.
- **Point orange.** Le bord haut touche la limite rouge de 20,05 mm à $t = 5$ h.
- **Interprétation.** Partir de 19,98 mm, sous la cote nominale, laisse à l'outil le temps de s'user avant de sortir de la tolérance.

**Décision : on recentre l'outil toutes les 4 heures, à chaque prélèvement de 4 h, pour ramener la moyenne à 19,98 mm ; les pièces ne dépassent jamais 20,04 mm.**

# Ce qu'il faut retenir

- Le centre d'une série :
  - $\boldsymbol{\bar{x} = \dfrac{x_1 + \cdots + x_n}{n}}$
  - la moyenne est le point d'équilibre
  - médiane : la valeur du milieu **après tri**, insensible aux valeurs aberrantes
- La dispersion :
  - $\boldsymbol{\text{étendue} = x_{\max} - x_{\min}}$
  - $\boldsymbol{Q_3 - Q_1}$
  - quartiles : des valeurs de la série, au quart et aux trois quarts de la série rangée ; la boîte à moustaches les montre avec la médiane, le minimum et le maximum
  - en seconde, l'écart type σ : le côté du carré moyen des écarts
- Image mentale : la moyenne est le point où la règle tient en équilibre, la boîte à moustaches montre où se tient la moitié centrale des masses.
- En GMP : décrire un lot contrôlé, repérer une erreur de saisie, comparer deux machines.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le centre d'une série | $\bar{x} = \frac{x_1 + \cdots + x_n}{n}$ | Les formules, exercice 1 |
| Trouver la valeur du milieu | médiane : trier, prendre le milieu | Les formules, exercice 1 |
| Mesurer la dispersion rapidement | étendue = max − min | Les formules, exercice 1 |
| Décrire la moitié centrale | quartiles $Q_1$, $Q_3$, boîte à moustaches | Les formules, exercices 3 et 4 |
| Mesurer la dispersion finement (seconde) | écart type $\sigma$ | Approfondissement, exemple travaillé |
| Repérer une valeur aberrante | comparer moyenne et médiane | Exercice 2 |
| Traiter un tableau d'effectifs | pondérer chaque valeur par son effectif | Exercices 3 et 4 |
| Regrouper plusieurs moyennes | pondérer chaque moyenne par son effectif | Exercice 5 |
| Choisir une machine | moyenne **et** dispersion : boîtes à moustaches, zone à ±3σ | Exercice 6 |
| Suivre l'usure d'un outil | moyennes horaires sur une droite affine | Exercice 7 |

# Ressources et liens

## Sources du cours

- [J.-P. Lenoir, *Statistique descriptive*, université Paris-Saclay](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf) : preuves « La moyenne équilibre les écarts », « La moyenne avec les effectifs », « La médiane coupe la série en deux », « Le rang des quartiles », « La variance par les carrés ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Statistiques : tout le cours en vidéo](https://youtu.be/DtJAwfouGfY)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer et interpréter une moyenne](https://youtu.be/a-RRUlS_CR8)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Moyenne pondérée](https://youtu.be/U1NamiLxBaI)
- [YouTube — moyenne, médiane, étendue (3ème)](https://www.youtube.com/results?search_query=moyenne+m%C3%A9diane+%C3%A9tendue+3%C3%A8me+cours)
- [YouTube — quartiles et boîte à moustaches (3ème)](https://www.youtube.com/results?search_query=quartiles+bo%C3%AEte+%C3%A0+moustaches+3%C3%A8me)
- [YouTube — écart type et variance (seconde)](https://www.youtube.com/results?search_query=%C3%A9cart-type+variance+seconde+cours)
- [YouTube — moyenne pondérée par les effectifs](https://www.youtube.com/results?search_query=moyenne+pond%C3%A9r%C3%A9e+effectifs+statistiques)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
