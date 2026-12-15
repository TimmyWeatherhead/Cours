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

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 10 du 5 mars 2026) · organisation et gestion de données : moyenne, médiane, effectifs cumulés, quartiles, boîte à moustaches, étendue ; l'écart type est au programme de seconde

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

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une valeur aberrante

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

**Étape 1.** Avec les cinq valeurs :

$$\bar{x} = \frac{44{,}7}{5} = 8{,}94 \text{ N·m}$$

Rangées : 7,9 ; 8,0 ; 8,1 ; 8,2 ; 12,5. L'effectif est impair, la médiane est la 3e valeur : 8,1 N·m. L'étendue vaut $12{,}5 - 7{,}9 = 4{,}6$ N·m.

**Étape 2.** Sans 12,5 :

$$\bar{x} = \frac{32{,}2}{4} = 8{,}05 \text{ N·m}$$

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
    print(f"{nom} : moyenne {mean(x):.2f}, médiane {median(x):.2f}, étendue {max(x) - min(x):.1f} N·m")
```

![1. Les cinq couples sur une droite de 7,5 à 13 N·m : médiane 8,1, moyenne 8,94 tirée vers 12,5, étendue 4,6. 2. Les quatre couples restants, à l'échelle agrandie dix fois : moyenne et médiane confondues en 8,05, étendue 0,3](img/desc-graphe-ex1.svg)

**Sur le graphe.**

- **En haut.** Les quatre bonnes mesures forment un paquet serré autour de 8 N·m ; la valeur 12,5 est isolée à droite.
- **Moyenne et médiane.** La moyenne (pointillé violet) quitte le paquet ; la médiane (trait orange) y reste.
- **En bas.** Sans l'erreur, l'échelle est agrandie dix fois : moyenne et médiane tombent toutes deux en 8,05.
- **Interprétation.** Une seule valeur aberrante suffit à fausser la moyenne, pas la médiane.

## Exercice 2 — Vingt pièces regroupées en tableau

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
print(f"n = {n}, moyenne = {m:.3f} mm, écart type = {s:.4f} mm")
print(f"entre x̄ − σ et x̄ + σ : {dedans} pièces sur {n} ({dedans / n:.0%})")
```

::: demonstration

**Données.** Vingt diamètres : 24,97 (effectif 1) ; 24,98 (2) ; 24,99 (4) ; 25,00 (6) ; 25,01 (4) ; 25,02 (2) ; 25,03 (1).

**On cherche.** La moyenne, la médiane, les quartiles, puis l'écart type.

**Raisonnement.** Démonstration directe : les écarts à 25,00 simplifient la moyenne, les effectifs cumulés donnent la médiane et les quartiles.

**Étape 1.** En écarts à 25,00, en centièmes, la somme pondérée vaut :

$$-3 - 4 - 4 + 0 + 4 + 4 + 3 = 0$$

donc $\bar{x} = 25{,}00$ mm.

**Étape 2.** Les effectifs cumulés croissants sont 1 ; 3 ; 7 ; 13 ; 17 ; 19 ; 20. Les 10e et 11e valeurs valent 25,00 : la médiane est 25,00 mm.

**Étape 3.** Le quart de 20 est 5 et la 5e valeur est 24,99 : $Q_1 = 24{,}99$ mm. Les trois quarts de 20 font 15 et la 15e valeur est 25,01 : $Q_3 = 25{,}01$ mm. L'écart interquartile vaut 0,02 mm.

**Étape 4.** La somme pondérée des carrés des écarts vaut 42 centièmes au carré, donc :

$$\sigma = \sqrt{\frac{42}{20}} \approx 1{,}45 \text{ centième}$$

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
print(f"médiane {mediane:.2f} ; Q1 {q1:.2f} ; Q3 {q3:.2f} ; écart interquartile {q3 - q1:.2f} mm")
```

![Histogramme des 20 diamètres de 24,97 à 25,03 mm, effectifs 1, 2, 4, 6, 4, 2, 1 ; moyenne = médiane = 25,00 ; bande de x̄ − σ = 24,9855 à x̄ + σ = 25,0145 contenant les trois barres vertes (14 pièces)](img/desc-graphe-ex2.svg)

**Sur le graphe.**

- **Forme.** L'histogramme est symétrique autour de 25,00 : moyenne et médiane sont confondues.
- **Quartiles.** La 5e pièce est dans la barre 24,99 ($Q_1$), la 15e dans la barre 25,01 ($Q_3$).
- **Bande orange.** De $\bar{x} - \sigma$ à $\bar{x} + \sigma$, elle contient trois barres vertes : 14 pièces sur 20, soit 70 %.
- **Interprétation.** Cette forme en cloche et cette proportion proche de 68 % annoncent la [loi normale](loi-normale-echantillonnage.md).

## Exercice 3 — Quelle machine pour une cote serrée ? (exercice pivot : contrôle qualité)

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
    print(f"{nom} : moyenne {m:.3f}, σ {s:.4f}, ±3σ de {bas:.3f} à {haut:.3f} -> {'dans' if ok else 'hors'} tolérance")
```

::: demonstration

**Données.** A : 40,02 ; 39,97 ; 40,01 ; 39,99 ; 40,01 mm. B : 40,09 ; 39,92 ; 40,05 ; 39,98 ; 40,06 mm. Tolérance : de 39,90 à 40,10 mm.

**On cherche.** Les indicateurs de chaque machine et la machine à choisir.

**Raisonnement.** Démonstration directe : on calcule les mêmes indicateurs pour les deux machines, puis on compare leur dispersion à la tolérance.

**Étape 1.** Moyennes :

$$\bar{x}_A = \frac{200{,}00}{5} = 40{,}00 \text{ mm}$$

De même pour la machine B :

$$\bar{x}_B = \frac{200{,}10}{5} = 40{,}02 \text{ mm}$$

**Étape 2.** Séries rangées et rangs : le quart de 5 vaut 1,25, arrondi à l'entier supérieur : rang 2 pour $Q_1$ ; les trois quarts de 5 valent 3,75, arrondis à l'entier supérieur : rang 4 pour $Q_3$ ; la médiane est au rang 3. Pour A : $Q_1 = 39{,}99$, médiane 40,01, $Q_3 = 40{,}01$. Pour B : $Q_1 = 39{,}98$, médiane 40,05, $Q_3 = 40{,}06$.

**Étape 3.** Étendues : $40{,}02 - 39{,}97 = 0{,}05$ mm pour A et $40{,}09 - 39{,}92 = 0{,}17$ mm pour B. Écarts interquartiles : 0,02 mm pour A et 0,08 mm pour B.

**Étape 4 (seconde).** $\sigma_A \approx 0{,}018$ mm et $\sigma_B = \sqrt{0{,}0038} \approx 0{,}062$ mm, d'où les zones $40{,}00 \pm 0{,}054$ et $40{,}02 \pm 0{,}185$ mm ; seule celle de A est entre 39,90 et 40,10.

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
    print(f"{nom} : Q1 {q1:.2f}, médiane {me:.2f}, Q3 {q3:.2f}, écart interquartile {q3 - q1:.2f}, étendue {r[-1] - r[0]:.2f} mm")
```

![Les mesures des machines A et B sur une droite de 39,80 à 40,22 mm, avec les limites de tolérance 39,90 et 40,10 en rouge : la zone x̄ ± 3σ de A (39,946 à 40,054) est dans la tolérance, celle de B (39,835 à 40,205) déborde des deux côtés](img/desc-graphe-ex3.svg)

**Sur le graphe.**

- **Traits rouges.** Ce sont les limites de tolérance.
- **Machine A.** Ses points sont groupés autour de 40,00 ; leur cadre à ±3σ reste loin des limites.
- **Machine B.** Ses points sont étalés de 39,92 à 40,09 ; leur cadre à ±3σ traverse les deux traits rouges.
- **Interprétation.** C'est là, hors des limites, que tomberont les futurs rebuts de B.

**Décision : on usine la cote 40,00 ± 0,10 sur la machine A (zone à ±3σ de 39,946 à 40,054 mm, dans la tolérance) ; la machine B (σ ≈ 0,062 mm, zone de 39,835 à 40,205 mm) est réservée aux cotes larges et part en contrôle (jeux, usure de broche) avant toute cote serrée.**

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
| Trouver le centre d'une série | $\bar{x} = \frac{x_1 + \cdots + x_n}{n}$ | Les formules |
| Trouver la valeur du milieu | médiane : trier, prendre le milieu | Les formules |
| Mesurer la dispersion rapidement | étendue = max − min | Les formules |
| Décrire la moitié centrale | quartiles $Q_1$, $Q_3$, boîte à moustaches | Les formules, exercice 2 |
| Mesurer la dispersion finement (seconde) | écart type $\sigma$ | Approfondissement, exemple travaillé |
| Repérer une valeur aberrante | comparer moyenne et médiane | Exercice 1 |
| Traiter un tableau d'effectifs | pondérer chaque valeur par son effectif | Exercice 2 |
| Choisir une machine | moyenne **et** dispersion : boîtes à moustaches, zone à ±3σ | Exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Statistiques : tout le cours en vidéo](https://youtu.be/DtJAwfouGfY)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer et interpréter une moyenne](https://youtu.be/a-RRUlS_CR8)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Moyenne pondérée](https://youtu.be/U1NamiLxBaI)
- [YouTube — moyenne, médiane, étendue (3ème)](https://www.youtube.com/results?search_query=moyenne+m%C3%A9diane+%C3%A9tendue+3%C3%A8me+cours)
- [YouTube — quartiles et boîte à moustaches (3ème)](https://www.youtube.com/results?search_query=quartiles+bo%C3%AEte+%C3%A0+moustaches+3%C3%A8me)
- [YouTube — écart type et variance (seconde)](https://www.youtube.com/results?search_query=%C3%A9cart-type+variance+seconde+cours)
- [YouTube — moyenne pondérée par les effectifs](https://www.youtube.com/results?search_query=moyenne+pond%C3%A9r%C3%A9e+effectifs+statistiques)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
