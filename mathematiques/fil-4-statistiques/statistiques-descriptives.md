---
id: Timmy-MAT-STA-SDES-001
titre: Statistiques descriptives : moyenne, médiane, quartiles
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, statistiques, moyenne, médiane, quartiles, boîte à moustaches, histogramme, contrôle qualité]
ordre: 1
resume: Décrire une série de mesures par quelques nombres : le centre (moyenne, médiane) et la dispersion (étendue, quartiles, boîte à moustaches). C'est le premier outil pour comparer deux classes, deux équipes ou deux machines.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Point de départ du fil** · **Sert à** : [probabilités simples](probabilites-simples.md), [loi normale](loi-normale-echantillonnage.md), [estimation et tests](estimation-tests-hypothese.md), [contrôle d'une production](msp-capabilite.md), [incertitude de mesure](../fil-7-dimensionnel/incertitude-gum-budget.md) (fil 7)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · organisation et gestion de données : effectifs, fréquences, histogramme, moyenne, médiane, étendue ; les effectifs cumulés, les quartiles et la boîte à moustaches sont au programme de 3e à partir de la rentrée 2028

**À la fin de ce cours, vous saurez :**

- calculer une fréquence, une moyenne et une médiane, même dans un tableau d'effectifs (exercices 1, 3, 4 et 5) ;
- montrer la dispersion d'une série avec un histogramme, et la mesurer avec l'étendue et les quartiles (exercices 1, 3, 4 et 6) ;
- repérer une valeur suspecte et comparer deux productions (exercices 2 et 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Résumer une série par deux idées

Ce trimestre, vous avez eu cinq notes : 9 · 15 · 11 · 13 · 12. Ces nombres forment une **série statistique**. Chaque contrôle est un **individu**, et la note est le **caractère** étudié.

À l'atelier, c'est pareil. On mesure cinq pièces et on obtient cinq diamètres : 25,02 · 24,97 · 25,01 · 24,99 · 25,01 mm. Personne ne retient une liste. On la résume par deux idées :

- **le centre** : autour de quelle valeur les mesures se regroupent-elles ? C'est le rôle de la **moyenne** et de la **médiane** ;
- **la dispersion** : à quel point les mesures s'écartent-elles de ce centre ? C'est le rôle de l'**étendue** et des **quartiles**.

::: facile
Vous avez 5 notes : ce sont 5 nombres.
Ces nombres forment une **série statistique**.
On résume la série avec 2 idées.
Le **centre** : autour de quelle valeur sont les nombres ?
La **dispersion** : les nombres sont-ils proches les uns des autres ?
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

Un **lot** est un groupe de pièces fabriquées ensemble. Deux lots peuvent avoir la même moyenne et des qualités très différentes :

- **Lot A.** 24,98 · 25,00 · 25,02 mm, de moyenne 25,00 mm.
- **Lot B.** 24,80 · 25,00 · 25,20 mm, de moyenne 25,00 mm aussi, mais dix fois plus dispersé.

Deux outils mesurent cette dispersion :

- **Étendue.** La plus grande valeur moins la plus petite : une idée rapide.
- **Quartiles.** Ils disent où se trouve la moitié centrale des mesures.

![Lot A (24,98 ; 25,00 ; 25,02) et lot B (24,80 ; 25,00 ; 25,20) sur la même droite graduée : même moyenne 25,00 ; l'étendue vaut 0,04 mm pour A et 0,40 mm pour B, dix fois plus](img/desc-lots-etendue.svg)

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
:::

# Les formules

## L'effectif et la fréquence

On demande à 26 élèves combien ils ont de frères et sœurs :

| Frères et sœurs | 0 | 1 | 2 | 3 | 4 | Total |
|---|---|---|---|---|---|---|
| Nombre d'élèves (effectif) | 5 | 11 | 6 | 3 | 1 | 26 |
| Fréquence | 0,19 | 0,42 | 0,23 | 0,12 | 0,04 | 1 |
| Fréquence en % | 19 % | 42 % | 23 % | 12 % | 4 % | 100 % |

- **Effectif.** C'est le nombre de fois où une valeur apparaît. Ici, 11 élèves ont un frère ou une sœur : l'effectif de la valeur 1 est 11.
- **Fréquence.** C'est la part de cet effectif dans l'**effectif total** :

$$\text{fréquence} = \frac{\text{effectif}}{\text{effectif total}}$$

**Exemple.** Pour la valeur 1, on divise 11 par 26 :

$$\frac{11}{26} \approx 0{,}42$$

Donc 42 % des élèves ont un frère ou une sœur.

**Vérification.** La somme des fréquences vaut 1, soit 100 %. C'est normal : tous les effectifs additionnés donnent l'effectif total.

::: demonstration La somme des fréquences vaut 1

**Données.** Des valeurs différentes d'effectifs $n_1, n_2, \ldots, n_k$, et l'effectif total $n$.

**On cherche.** À montrer que la somme de toutes les fréquences vaut 1.

**Raisonnement.** Démonstration directe : on additionne les fréquences, qui ont toutes le même dénominateur.

**Étape 1, additionner les fréquences.** On additionne les numérateurs et on garde le dénominateur :

$$\frac{n_1}{n} + \frac{n_2}{n} + \cdots + \frac{n_k}{n} = \frac{n_1 + n_2 + \cdots + n_k}{n}$$

**Étape 2, reconnaître l'effectif total.** Chaque individu est compté une seule fois, donc la somme des effectifs est $n$ :

$$\frac{n_1 + n_2 + \cdots + n_k}{n} = \frac{n}{n} = 1$$

**Conclusion.** La somme des fréquences vaut 1, soit 100 %. Une fréquence n'a pas d'unité.

**Source.** [J.-P. Lenoir, *Statistique descriptive*, cours de probabilités et statistiques, université Paris-Saclay, définition de l'effectif et de la fréquence](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf)

:::

## L'histogramme, pour des données regroupées en classes

On demande maintenant aux 26 élèves leur temps de trajet. Presque toutes les réponses sont différentes : un tableau avec une colonne par valeur serait très long. On regroupe donc les temps en **classes**, c'est-à-dire en tranches de même largeur.

| Temps de trajet (min) | $[0\,;\,10[$ | $[10\,;\,20[$ | $[20\,;\,30[$ | $[30\,;\,40[$ | Total |
|---|---|---|---|---|---|
| Nombre d'élèves (effectif) | 6 | 10 | 7 | 3 | 26 |
| Fréquence en % | 23 % | 38 % | 27 % | 12 % | 100 % |

**Lire $[10\,;\,20[$.** Cette classe va de 10 à 20 minutes. Le crochet tourné vers l'intérieur garde 10 ; le crochet tourné vers l'extérieur laisse 20 dehors. Un trajet de 20 minutes exactement se range donc dans la classe suivante, $[20\,;\,30[$.

**Tracer l'histogramme.**

1. Sur l'axe horizontal, on place les bornes des classes : 0, 10, 20, 30 et 40 minutes.
2. Sur chaque classe, on dessine un rectangle. Sa hauteur est l'effectif de la classe.
3. Les rectangles se touchent, car les classes se suivent sans trou.

![Histogramme des temps de trajet de 26 élèves, par classes de 10 minutes : 6 élèves de 0 à 10, 10 élèves de 10 à 20, 7 élèves de 20 à 30 et 3 élèves de 30 à 40](img/desc-histogramme.svg)

**Sur le graphe.**

- **Rectangle le plus haut.** La classe $[10\,;\,20[$ réunit 10 élèves : c'est la plus fréquente.
- **Vérification.** Les hauteurs additionnées redonnent l'effectif total : $6 + 10 + 7 + 3 = 26$.
- **Interprétation.** On voit d'un coup d'œil où les valeurs se regroupent. En échange, on ne connaît plus le temps exact de chaque élève.

## La moyenne

Pour $n$ mesures $x_1, x_2, \ldots, x_n$ :

$$\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n}$$

On additionne toutes les valeurs, puis on divise par l'**effectif total** $n$. Quand une valeur apparaît plusieurs fois, on la multiplie par son **effectif** : c'est une **moyenne pondérée**.

**Ce que cela représente.**

- **Données.** Les cinq diamètres de l'exemple, posés sur une règle graduée.
- **Méthode.** On calcule l'écart de chaque mesure à la moyenne. Pour la première, $25{,}02 - 25{,}00 = +0{,}02$. On trouve $-0{,}03$ et $-0{,}01$ à gauche ; $+0{,}02$, $+0{,}01$ et $+0{,}01$ à droite.
- **Résultat.** La somme des écarts est nulle :

  $$(-0{,}03 - 0{,}01) + (0{,}02 + 0{,}01 + 0{,}01) = -0{,}04 + 0{,}04 = 0$$

- **Interprétation.** La règle tient en équilibre sur 25,00 : la moyenne est le point d'équilibre des mesures.

![Cinq diamètres posés sur une règle en équilibre sur un triangle placé en 25,00 ; les écarts −0,03 et −0,01 à gauche compensent +0,02, +0,01 et +0,01 à droite](img/desc-equilibre.svg)

**Avec un tableau d'effectifs.** Pour les 26 élèves et leurs frères et sœurs, on multiplie chaque valeur par son effectif :

$$\bar{x} = \frac{0 \times 5 + 1 \times 11 + 2 \times 6 + 3 \times 3 + 4 \times 1}{26} = \frac{36}{26} \approx 1{,}4$$

Il y a donc en moyenne 1,4 frère ou sœur par élève. **Vérification** : 1,4 est bien entre la plus petite valeur, 0, et la plus grande, 4.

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

- **Si $n$ est impair**, la médiane est la valeur du milieu. Son rang est :

  $$\frac{n + 1}{2}$$

- **Si $n$ est pair**, la médiane est la moyenne des deux valeurs du milieu. Leurs rangs sont :

  $$\frac{n}{2} \qquad \text{et} \qquad \frac{n}{2} + 1$$

**Ce que cela représente.**

- **Données.** Cinq couples de serrage (un couple mesure l'effort de rotation appliqué à la vis) : 8,2 · 7,9 · 8,1 · 12,5 · 8,0 N·m.
- **Méthode.** On les range : $x_1 = 7{,}9$, $x_2 = 8{,}0$, $x_3 = 8{,}1$, $x_4 = 8{,}2$, $x_5 = 12{,}5$. Comme $n = 5$ est impair, la médiane est la valeur de rang $(n + 1)/2 = 3$.
- **Résultat.** On obtient :

  $$\text{Me} = x_3 = 8{,}1 \text{ N·m} \qquad \bar{x} = \frac{7{,}9 + 8{,}0 + 8{,}1 + 8{,}2 + 12{,}5}{5} = \frac{44{,}7}{5} = 8{,}94 \text{ N·m}$$

- **Interprétation.** La valeur 12,5, très éloignée, tire la moyenne vers le haut ; la médiane, elle, reste au milieu du paquet.

![Les cinq couples rangés dans des cases, de 7,9 à 12,5, la case du rang 3 (8,1) en évidence ; sur une droite graduée, la médiane 8,1 reste au milieu du paquet, la moyenne 8,94 est tirée vers la valeur aberrante 12,5](img/desc-mediane.svg)

**Avec un tableau d'effectifs.** On reprend les 26 élèves et leurs frères et sœurs. L'**effectif cumulé** d'une valeur compte les élèves qui ont cette valeur **ou moins** : on additionne les effectifs de gauche à droite.

| Frères et sœurs | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Nombre d'élèves | 5 | 11 | 6 | 3 | 1 |
| Effectif cumulé | 5 | 16 | 22 | 25 | 26 |

1. **Chercher les rangs du milieu.** L'effectif total est 26, un nombre pair : ce sont les rangs 13 et 14.
2. **Lire les effectifs cumulés.** Les 5 premiers élèves ont 0 frère ou sœur. Le cumul passe ensuite de 5 à 16 : les élèves de rangs 6 à 16 en ont 1.
3. **Conclure.** Les rangs 13 et 14 sont entre 6 et 16 : ces deux élèves en ont 1. La médiane est 1.
4. **Vérifier.** 16 élèves sur 26 ont au plus 1 frère ou sœur, et 21 sur 26 en ont au moins 1. Chaque groupe réunit bien au moins la moitié des élèves.

![Les 26 réponses rangées dans une file de 26 cases : cinq 0, onze 1, six 2, trois 3 et un 4 ; les cases de rangs 13 et 14, au milieu, contiennent toutes les deux 1 : la médiane est 1](img/desc-liste-mediane.svg)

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

Le **deuxième quartile** existe aussi : c'est la médiane. Ensemble, les trois quartiles servent à partager la série rangée en quatre parts.

L'**écart interquartile** $Q_3 - Q_1$ mesure l'étalement de la moitié centrale des valeurs. Pour trouver les rangs, on calcule le quart et les trois quarts de l'effectif total $n$, que l'on arrondit à l'entier supérieur s'ils ne sont pas entiers ; avec un tableau d'effectifs, on s'aide des **effectifs cumulés croissants**.

**Ce que cela représente.**

- **Données.** Une opératrice chronomètre 12 cycles d'un poste d'assemblage. Rangés, en secondes : 41 · 42 · 42 · 43 · 44 · 44 · 45 · 45 · 46 · 47 · 49 · 52.
- **Méthode.** Avec $n = 12$ valeurs rangées $x_1 \leq x_2 \leq \ldots \leq x_{12}$, on calcule les rangs :

  $$\frac{n}{4} = \frac{12}{4} = 3 \qquad \frac{3n}{4} = \frac{3 \times 12}{4} = 9$$

- **Résultat.** On lit les valeurs de ces rangs ; $n$ est pair, la médiane est la moyenne de $x_6$ et $x_7$ :

  $$Q_1 = x_3 = 42 \text{ s} \qquad Q_3 = x_9 = 46 \text{ s} \qquad \text{Me} = \frac{x_6 + x_7}{2} = \frac{44 + 45}{2} = 44{,}5 \text{ s}$$

- **Interprétation.** La boîte à moustaches résume ces nombres (dessin). La boîte est étroite (4 s) : la moitié des cycles sont réguliers. La moustache de droite est longue : deux cycles lents, 49 et 52 s, sont à expliquer.

![Les 12 temps de cycle en points au-dessus d'une droite graduée de 40 à 54 s, et leur boîte à moustaches : minimum 41, Q1 = 42, médiane 44,5, Q3 = 46, maximum 52 ; écart interquartile 4 s et étendue 11 s](img/desc-boite.svg)

**Avec un tableau d'effectifs.** On reprend encore les 26 élèves, avec leurs effectifs cumulés 5, 16, 22, 25 et 26.

- **Rang du premier quartile.** Le quart de 26 est 6,5. Un rang est un nombre entier : est-ce 6 ou 7 ? Les 6 premiers élèves font 23 % du total, moins de 25 % : ce n'est pas assez. Les 7 premiers font 27 % : c'est le rang 7.
- **Premier quartile.** Les rangs 6 à 16 valent 1, donc le 7e élève a 1 frère ou sœur : $Q_1 = 1$.
- **Troisième quartile.** Les trois quarts de 26 font 19,5 : on prend le rang 20. Les rangs 17 à 22 valent 2 : $Q_3 = 2$.

![Les 26 réponses rangées dans une file de 26 cases, de cinq 0 à un 4 ; le rang 7 tombe dans le groupe des 1, donc Q1 = 1 ; les rangs 13 et 14 donnent la médiane 1 ; le rang 20 tombe dans le groupe des 2, donc Q3 = 2](img/desc-liste-quartiles.svg)

**Pourquoi toujours le rang au-dessus ?** Ce n'est pas l'arrondi habituel. Avec 21 élèves, le quart est 5,25 et l'on prend pourtant le rang 6 : les 5 premiers élèves feraient seulement 24 % du total. Il faut toujours **atteindre** 25 %.

**Pourquoi un tableur donne parfois un autre résultat.** Pour les 12 temps de cycle, la fonction QUARTILE.INCLURE d'un tableur donne 42,75 s et 46,25 s, au lieu de 42 s et 46 s. Elle calcule une valeur intermédiaire entre deux mesures voisines.

Ce n'est pas une erreur : c'est une autre convention. Dans ce cours, un quartile est toujours une valeur de la série.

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

**Les notations du cours**

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $x_i$ | la $i$-ème mesure | un diamètre, un couple de serrage |
| $n$ | nombre de mesures | 5 pièces prélevées |
| $\bar{x}$ | moyenne | la dimension autour de laquelle la machine produit |
| médiane | valeur du milieu, après tri | repère qui résiste aux erreurs de saisie |
| étendue | $x_{\max} - x_{\min}$ | idée rapide de la dispersion |
| $Q_1$, $Q_3$ | premier et troisième quartiles | la moitié centrale des mesures |
| $Q_3 - Q_1$ | écart interquartile | largeur de la boîte à moustaches |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    N["Statistiques<br/>descriptives"] --> P["Probabilités<br/>simples"]
    P --> L["Loi normale<br/>(BUT)"]
    N --> L
    L --> C["Contrôle d'une production<br/>(BUT)"]
```

C'est le **premier maillon du fil rouge 4**. Il mène à un métier : contrôler une production et décider si une machine est bien réglée.

- **Probabilités.** Les [probabilités](probabilites-simples.md) partent des fréquences observées pour prévoir : quelle chance a-t-on de tirer une pièce défectueuse ?
- **Loi normale.** Après le bac, la [loi normale](loi-normale-echantillonnage.md) décrit les mesures qui se regroupent autour de leur moyenne. Leur histogramme a une forme de cloche.
- **Contrôle d'une production.** Au BUT, la [maîtrise statistique des procédés](msp-capabilite.md) (MSP) surveille une machine avec quelques pièces mesurées à intervalles réguliers.

# Exemple travaillé

**Un alésage est un trou usiné avec précision. On veut un diamètre de 25 mm et on mesure 5 pièces : 25,02 · 24,97 · 25,01 · 24,99 · 25,01 mm. Calculer la moyenne, la médiane, les quartiles et l'étendue, puis dire si la machine est bien réglée.**

**Étape 1, la moyenne.** On additionne les cinq mesures et on divise par 5 :

$$\bar{x} = \frac{25{,}02 + 24{,}97 + 25{,}01 + 24{,}99 + 25{,}01}{5}$$

$$\bar{x} = \frac{125{,}00}{5} = 25{,}00 \text{ mm}$$

**Étape 2, la médiane.** On range les valeurs : 24,97 · 24,99 · **25,01** · 25,01 · 25,02. Avec $n = 5$, la médiane est au rang 3 : 25,01 mm.

**Étape 3, les quartiles et l'étendue.** Le quart de 5 est 1,25, arrondi à 2 : $Q_1$ est la 2e valeur, 24,99 mm. Les trois quarts de 5 font 3,75, arrondi à 4 : $Q_3$ est la 4e valeur, 25,01 mm. L'étendue vaut

$$25{,}02 - 24{,}97 = 0{,}05 \text{ mm}$$

**Étape 4, interpréter.** La machine vise juste : la moyenne est 25,00 mm. Elle est régulière : la moitié centrale des pièces tient entre 24,99 et 25,01 mm, et toute la série dans 0,05 mm.

![Les cinq diamètres sur une droite graduée de 24,97 à 25,02 : moyenne 25,00 (trait plein), médiane 25,01 (pointillé), étendue de 24,97 à 25,02](img/desc-exemple.svg)

**Sur le graphe.**

- **Points.** Chaque point est une pièce ; 25,01 apparaît deux fois, les points sont empilés.
- **Moyenne.** 25,00, au centre de gravité des points.
- **Médiane.** 25,01, un peu à droite : trois pièces sur cinq sont au-dessus de 25,00.
- **Interprétation.** La flèche du bas mesure l'étendue, 0,05 mm : toute la série tient dans 5 centièmes.

# Pièges classiques

> **Piège classique** : calculer la médiane sans **ranger** les valeurs. La médiane de 25,02 · 24,97 · 25,01 n'est pas la deuxième valeur de la liste (24,97), mais la valeur du milieu **après tri** : 25,01.

> **Piège n°2** : croire qu'une même moyenne signifie une même qualité. Deux machines peuvent produire à 25,00 mm de moyenne, l'une avec une étendue de 0,02 mm, l'autre avec une étendue de 0,20 mm. Les pièces de la seconde s'éloignent dix fois plus de ce que l'on veut.

> **Piège n°3** : prendre les quartiles pour les « quarts » de l'étendue. $Q_1$ n'est pas le milieu entre le minimum et la médiane.
>
> C'est une **valeur de la série** : celle dont le rang est le quart de $n$, arrondi à l'entier supérieur, une fois les valeurs rangées. Pour les 12 temps de cycle, $Q_1 = 42$ s, et non 42,75 s (milieu de 41 et 44,5).

> **Piège n°4** : faire la moyenne des moyennes de groupes d'effectifs différents. Une équipe a produit 120 axes de moyenne 25,02 mm, une autre 80 axes de moyenne 24,97 mm. La moyenne des 200 axes est 25,00 mm, et non 24,995 mm. Chaque moyenne compte autant de fois que son effectif.

> **Piège n°5** : lire une médiane dans un tableau sans regarder les effectifs. Le milieu de la liste des valeurs 0, 1, 2, 3, 4 est 2. Pourtant, si les effectifs sont 5, 7, 4, 3 et 1, la médiane est 1. Il faut chercher le rang du milieu dans les effectifs cumulés.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

**Les mots de l'atelier** utilisés dans les exercices :

- **cote** : une dimension écrite sur le plan de la pièce, par exemple 25 mm ;
- **tolérance** : l'écart accepté autour de la cote ; « 20,00 ± 0,05 mm » accepte de 19,95 à 20,05 mm ;
- **pièce conforme** : une pièce dont la mesure est dans la tolérance ;
- **tour**, **centre d'usinage** : deux machines qui enlèvent du métal pour donner sa forme à la pièce ;
- **axe**, **bague** : une pièce ronde et pleine ; une pièce ronde percée d'un trou.

## Exercice 1 — L'épaisseur de six plaques

**Difficulté : 1/5**

**Énoncé.** Un contrôleur mesure l'épaisseur de six plaques découpées dans la même tôle, en mm : 2,03 · 2,00 · 1,98 · 2,01 · 2,05 · 1,99.

1. Calculer l'épaisseur moyenne.
2. Ranger les valeurs, puis donner la médiane.
3. Calculer l'étendue.

**Solution**

1. **Moyenne.** On additionne les six mesures : $2{,}03 + 2{,}00 + 1{,}98 + 2{,}01 + 2{,}05 + 1{,}99 = 12{,}06$ mm. On divise par 6 : $12{,}06 / 6 = 2{,}01$ mm.
2. **Médiane.** Rangées : 1,98 · 1,99 · **2,00** · **2,01** · 2,03 · 2,05. L'effectif est pair : la médiane est la moyenne des deux valeurs du milieu, 2,005 mm.
3. **Étendue.** $2{,}05 - 1{,}98 = 0{,}07$ mm.

**Avec Python.** Changez une épaisseur dans la liste, puis relancez : la moyenne et la médiane changent-elles toutes les deux ?

```python run
from statistics import mean, median

thicknesses = [2.03, 2.00, 1.98, 2.01, 2.05, 1.99]  # mm

def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


spread = max(thicknesses) - min(thicknesses)
print("moyenne :", fr(mean(thicknesses)), "mm")
print("médiane :", fr(median(thicknesses), 3), "mm")
print("étendue :", fr(spread), "mm")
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

1. Calculer la moyenne des cinq couples.
2. Donner leur médiane.
3. Calculer leur étendue.
4. La valeur 12,5 est une erreur de saisie. Recalculer la moyenne, la médiane et l'étendue sans elle.
5. Lequel de ces trois nombres change le moins ?

**Solution**

1. **Moyenne.**

   $$\bar{x} = \frac{8{,}2 + 7{,}9 + 8{,}1 + 12{,}5 + 8{,}0}{5} = \frac{44{,}7}{5} = 8{,}94 \text{ N·m}$$

2. **Médiane.** Rangées : 7,9 · 8,0 · **8,1** · 8,2 · 12,5. La valeur du milieu est 8,1 N·m.
3. **Étendue.** $12{,}5 - 7{,}9 = 4{,}6$ N·m.
4. **Sans 12,5.**

   $$\bar{x} = \frac{32{,}2}{4} = 8{,}05 \text{ N·m}$$

   Avec 4 valeurs, la médiane est la moyenne des rangs 2 et 3 :

   $$\frac{8{,}0 + 8{,}1}{2} = 8{,}05 \text{ N·m}$$

   L'étendue tombe à $8{,}2 - 7{,}9 = 0{,}3$ N·m.

5. **La médiane.** Elle n'a presque pas bougé : 8,05 au lieu de 8,1. La moyenne passe de 8,94 à 8,05 et l'étendue de 4,6 à 0,3. **Un grand écart entre moyenne et médiane signale une valeur à vérifier.**

**Avec Python.** Dans la liste, remplacez `12.5` par `50`, puis relancez : la moyenne s'envole, la médiane ne bouge pas.

```python run
from statistics import mean, median

torques = [8.2, 7.9, 8.1, 12.5, 8.0]  # N·m
without_error = [8.2, 7.9, 8.1, 8.0]

def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


print("avec la valeur suspecte")
print("   moyenne", fr(mean(torques)), "; médiane", fr(median(torques)))
print("sans la valeur suspecte")
print("   moyenne", fr(mean(without_error)))
print("   médiane", fr(median(without_error)))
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

1. Calculer la moyenne des 20 diamètres.
2. Calculer les effectifs cumulés croissants.
3. Donner la médiane.
4. Donner le premier et le troisième quartile.
5. Calculer l'écart interquartile.

**Solution**

1. **Moyenne.** On multiplie chaque diamètre par son effectif, puis on additionne les produits :

   $$24{,}97 + 49{,}96 + 99{,}96 + 150{,}00 + 100{,}04 + 50{,}04 + 25{,}03 = 500{,}00 \text{ mm}$$

   On divise par l'effectif total, 20 :

   $$\bar{x} = \frac{500{,}00}{20} = 25{,}00 \text{ mm}$$

   **Pour vérifier de tête.** On compte les écarts à 25,00 mm, en centièmes :

   $$1 \times (-3) + 2 \times (-2) + 4 \times (-1) + 6 \times 0 + 4 \times 1 + 2 \times 2 + 1 \times 3 = 0$$

   Les écarts se compensent : la moyenne est bien 25,00 mm.

2. **Effectifs cumulés croissants.** 1 ; 3 ; 7 ; 13 ; 17 ; 19 ; 20.
3. **Médiane.** Avec 20 valeurs, c'est la moyenne des valeurs de rangs 10 et 11. Les rangs 8 à 13 valent 25,00, donc la médiane est 25,00 mm.
4. **Quartiles.** On calcule leur rang, puis on lit la valeur.
   - **Premier quartile.** Le quart de 20 est 5 : $Q_1$ est la 5e valeur. Les rangs 4 à 7 valent 24,99, donc $Q_1 = 24{,}99$ mm.
   - **Troisième quartile.** Les trois quarts de 20 font 15 : $Q_3$ est la 15e valeur. Les rangs 14 à 17 valent 25,01, donc $Q_3 = 25{,}01$ mm.
5. **Écart interquartile.** $25{,}01 - 24{,}99 = 0{,}02$ mm : la moitié centrale des pièces tient dans 2 centièmes.

**Avec Python.** Le programme écrit la liste déroulée des 20 pièces, puis lit les rangs 5, 10, 11 et 15.

```python run
diameters = [24.97, 24.98, 24.99, 25.00, 25.01, 25.02, 25.03]  # mm
counts = [1, 2, 4, 6, 4, 2, 1]

def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


# La liste déroulée : chaque diamètre est répété selon son effectif.
parts = []
for i in range(7):
    parts = parts + [diameters[i]] * counts[i]

# Python numérote à partir de 0 : le rang 5 est parts[4].
print("moyenne :", fr(sum(parts) / 20), "mm")
print("médiane :", fr((parts[9] + parts[10]) / 2), "mm")
print("Q1 :", fr(parts[4]), "mm ; Q3 :", fr(parts[14]), "mm")
```

![Diagramme en barres des 20 diamètres de 24,97 à 25,03 mm, effectifs 1, 2, 4, 6, 4, 2, 1 ; moyenne = médiane = 25,00 ; en vert, les barres de Q1 = 24,99 à Q3 = 25,01](img/desc-vingt-pieces.svg)

**Sur le graphe.**

- **Forme.** Le dessin est symétrique autour de 25,00 : moyenne et médiane sont confondues.
- **Quartiles.** La 5e pièce est dans la barre 24,99 ($Q_1$), la 15e dans la barre 25,01 ($Q_3$).
- **Interprétation.** Les mesures se regroupent autour du centre et deviennent rares sur les bords.

## Exercice 4 — L'histogramme de 40 axes

**Difficulté : 3/5**

**Énoncé.** Un contrôleur mesure 40 axes de diamètre prévu 20,00 mm. Il regroupe ses mesures en classes.

| Diamètre (mm) | Effectif |
|---|---|
| $[19{,}94\,;\,19{,}96[$ | 3 |
| $[19{,}96\,;\,19{,}98[$ | 8 |
| $[19{,}98\,;\,20{,}00[$ | 12 |
| $[20{,}00\,;\,20{,}02[$ | 10 |
| $[20{,}02\,;\,20{,}04[$ | 5 |
| $[20{,}04\,;\,20{,}06[$ | 2 |
| Total | 40 |

1. Calculer la largeur d'une classe, en mm.
2. Dans quelle classe se range un axe de 20,00 mm exactement ?
3. Tracer l'histogramme de cette série.
4. Calculer la fréquence, en pourcentage, des axes de moins de 20,00 mm.
5. Un axe est accepté s'il mesure au moins 19,96 mm et moins de 20,04 mm. Calculer la fréquence, en pourcentage, des axes refusés.
6. Dans quelle classe se trouve la médiane ? Justifier avec les effectifs cumulés.

**Solution**

1. **Largeur.** $19{,}96 - 19{,}94 = 0{,}02$ mm. Les autres classes ont la même largeur.
2. **Classe $[20{,}00\,;\,20{,}02[$.** Son crochet garde 20,00. La classe précédente, $[19{,}98\,;\,20{,}00[$, laisse 20,00 dehors.
3. **Histogramme.** On trace six rectangles de même largeur, qui se touchent, de hauteurs 3, 8, 12, 10, 5 et 2 (dessin plus bas).
4. **Axes de moins de 20,00 mm.** Ce sont les trois premières classes : $3 + 8 + 12 = 23$ axes sur 40.

   $$\frac{23}{40} = 0{,}575 = 57{,}5 \ \%$$

5. **Axes refusés.** Ce sont la première et la dernière classe : $3 + 2 = 5$ axes sur 40.

   $$\frac{5}{40} = 0{,}125 = 12{,}5 \ \%$$

6. **Classe $[19{,}98\,;\,20{,}00[$.** Avec 40 valeurs, les rangs du milieu sont 20 et 21. Les effectifs cumulés sont 3 ; 11 ; 23 ; 33 ; 38 ; 40. Les rangs 12 à 23 sont dans la troisième classe : la médiane aussi.

**Avec Python.** Le programme range les 40 mesures dans les classes et dessine l'histogramme couché. Remplacez la largeur `2` par `4`, puis relancez : avec moins de classes, voit-on encore le sommet aussi bien ?

```python run
# Centièmes de millimètre au-dessus de 19 mm : 94 veut dire 19,94 mm.
diameters = [94, 95, 95, 96, 96, 96, 97, 97, 97, 97, 97,
             98, 98, 98, 98, 98, 99, 99, 99, 99, 99, 99, 99,
             100, 100, 100, 100, 100, 100, 101, 101, 101, 101,
             102, 102, 102, 103, 103, 104, 105]
width = 2  # largeur d'une classe, en centièmes de mm

def fr(value):
    return f"{19 + value / 100:.2f}".replace(".", ",")


start = 94
while start < 106:
    count = 0
    for value in diameters:
        if start <= value < start + width:
            count = count + 1
    print("de", fr(start), "à", fr(start + width), "mm :", "#" * count, count)
    start = start + width
```

![Exercice 4 : histogramme des diamètres de 40 axes, par classes de 0,02 mm de 19,94 à 20,06 mm ; effectifs 3, 8, 12, 10, 5 et 2 ; les deux classes extrêmes, en orange, sont refusées](img/desc-histogramme-axes.svg)

**Sur le graphe.**

- **Forme.** Les rectangles montent jusqu'à la classe $[19{,}98\,;\,20{,}00[$, puis redescendent.
- **En orange.** Les 5 axes refusés sont aux deux bouts : 3 trop petits et 2 trop gros.
- **Interprétation.** Les mesures se regroupent près de 20,00 mm et deviennent rares sur les bords. Plus loin dans ce fil, la [loi normale](loi-normale-echantillonnage.md) décrit cette forme.

## Exercice 5 — La moyenne de trois équipes

**Difficulté : 4/5**

**Énoncé.** Un tour produit des axes de diamètre visé 25,00 mm. L'équipe du matin a produit 120 axes, de diamètre moyen 25,02 mm ; l'équipe de l'après-midi 80 axes, de diamètre moyen 24,97 mm.

1. Un technicien annonce : « la moyenne des deux équipes vaut $(25{,}02 + 24{,}97) / 2 = 24{,}995$ mm ». C'est faux. Calculer la vraie moyenne des 200 axes.
2. Expliquer en une phrase l'erreur du technicien.
3. L'équipe de nuit va produire 50 axes. Quel diamètre moyen doit-elle obtenir pour que la moyenne des 250 axes de la journée vaille 25,01 mm ?

**Solution**

1. **Moyenne des 200 axes.** Chaque moyenne compte autant de fois que son effectif. La somme des diamètres vaut $120 \times 25{,}02 + 80 \times 24{,}97 = 5\,000$ mm, et $5\,000 / 200 = 25{,}00$ mm.
2. **Erreur du technicien.** Il a compté les deux équipes à égalité, alors qu'elles n'ont pas produit le même nombre d'axes.
3. **Équipe de nuit.** La journée doit totaliser $250 \times 25{,}01 = 6\,252{,}5$ mm. La nuit doit donc apporter $6\,252{,}5 - 5\,000 = 1\,252{,}5$ mm, soit une moyenne de $1\,252{,}5 / 50 = 25{,}05$ mm.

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

**Avec Python.** Changez le nombre d'axes de la nuit, puis relancez : avec moins d'axes, la nuit doit s'écarter davantage.

```python run
night_count = 50  # axes produits la nuit
target = 25.01    # moyenne voulue sur la journée, en mm

def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


total = 120 * 25.02 + 80 * 24.97
print("moyenne des 200 axes :", fr(total / 200), "mm")

night_sum = target * (200 + night_count) - total
print("moyenne à obtenir la nuit :", fr(night_sum / night_count), "mm")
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

1. Calculer la moyenne de chaque machine.
2. Calculer l'étendue de chaque machine.
3. Donner la médiane et les quartiles de chaque machine.
4. Tracer les deux boîtes à moustaches, avec les limites de la tolérance.
5. Les 10 pièces sont-elles conformes ? Répondre par oui ou non, et justifier.
6. Choisir la machine la plus sûre pour cette cote. Justifier avec l'étendue et l'écart interquartile.

![Une cote de 40,00 ± 0,10 mm (de 39,90 à 40,10 mm), produite par deux centres d'usinage A et B ; on mesure 5 pièces sur chacun au pied à coulisse. A : 40,02 ; 39,97 ; 40,01 ; 39,99 ; 40,01. B : 40,09 ; 39,92 ; 40,05 ; 39,98 ; 40,06](img/desc-pivot.svg)

**Solution**

1. **Moyennes.** On additionne les 5 mesures de chaque machine, puis on divise par 5 :

   $$\bar{x}_A = \frac{200{,}00}{5} = 40{,}00 \text{ mm} \qquad \bar{x}_B = \frac{200{,}10}{5} = 40{,}02 \text{ mm}$$

2. **Étendues.** On retire la plus petite mesure de la plus grande.
   - **Machine A.** $40{,}02 - 39{,}97 = 0{,}05$ mm.
   - **Machine B.** $40{,}09 - 39{,}92 = 0{,}17$ mm.
3. **Médianes et quartiles.** Avec 5 valeurs rangées, $Q_1$ est la 2e, la médiane la 3e et $Q_3$ la 4e.
   - **Machine A.** 39,97 ; **39,99** ; **40,01** ; **40,01** ; 40,02. Donc $Q_1 = 39{,}99$ mm, la médiane vaut 40,01 mm et $Q_3 = 40{,}01$ mm.
   - **Machine B.** 39,92 ; **39,98** ; **40,05** ; **40,06** ; 40,09. Donc $Q_1 = 39{,}98$ mm, la médiane vaut 40,05 mm et $Q_3 = 40{,}06$ mm.
4. **Boîtes à moustaches.** On place les cinq nombres de chaque machine sur la même droite :

   ![Les boîtes à moustaches des machines A et B entre les limites de tolérance 39,90 et 40,10 mm : A, de 39,97 à 40,02, boîte de 39,99 à 40,01 ; B, de 39,92 à 40,09, boîte de 39,98 à 40,06](img/desc-graphe-ex3-boites.svg)

   **Sur le graphe.**

   - **Traits des limites.** Ce sont les bords de la tolérance, 39,90 et 40,10 mm.
   - **Machine A.** La boîte est étroite (0,02 mm) et loin des limites.
   - **Machine B.** La boîte est quatre fois plus large (0,08 mm), et ses moustaches touchent presque les deux limites.
   - **Interprétation.** Les deux machines respectent la tolérance, mais B n'a presque plus de marge.

5. **Oui.** Les 10 pièces sont entre 39,90 et 40,10 mm : elles sont toutes conformes.
6. **Choix : la machine A.** La conformité des 10 pièces ne suffit pas pour choisir, car celles de B frôlent les deux limites (39,92 et 40,09).

   - **Centre.** Les moyennes sont presque égales : 40,00 et 40,02 mm.
   - **Étendue.** 0,05 mm pour A, 0,17 mm pour B.
   - **Écart interquartile.** 0,02 mm pour A, 0,08 mm pour B : quatre fois plus.
   - **Interprétation.** C'est la dispersion qui fait la différence. Si B continue ainsi, une de ses prochaines pièces risque de sortir de la tolérance.

**Avec Python.** Le programme range les mesures, puis lit les rangs 2 et 4 : ce sont les deux quartiles.

```python run
machine_a = [40.02, 39.97, 40.01, 39.99, 40.01]  # mm
machine_b = [40.09, 39.92, 40.05, 39.98, 40.06]

def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def describe(name, parts):
    parts = sorted(parts)
    spread = parts[4] - parts[0]
    middle = parts[3] - parts[1]
    print(name, ": moyenne", fr(sum(parts) / 5), "; étendue", fr(spread))
    print("   Q1", fr(parts[1]), "; Q3", fr(parts[3]), "; écart", fr(middle))


describe("A", machine_a)
describe("B", machine_b)
```

**Décision : on usine la cote 40,00 ± 0,10 sur la machine A ; la machine B est gardée pour des pièces moins précises, et on fait vérifier son réglage.**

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

1. Calculer la moyenne de chaque prélèvement.
2. Calculer l'étendue de chaque prélèvement.
3. Toutes les pièces mesurées sont-elles conformes ? Répondre par oui ou non, et justifier.
4. Montrer que la moyenne $m(t)$ est une fonction affine du temps, puis écrire son expression.
5. Dans chaque prélèvement, les pièces restent à au plus 0,02 mm de la moyenne. En supposant que l'usure continue au même rythme, à quel instant la plus grosse pièce atteindra-t-elle 20,05 mm ?
6. Le régleur peut **recentrer** l'outil, c'est-à-dire corriger sa position : la moyenne revient à 19,98 mm. À quelle heure doit-il le faire pour ne jamais atteindre la limite de 20,05 mm ?

**Solution**

1. **Moyennes.** 19,98 ; 19,99 ; 20,00 ; 20,01 et 20,02 mm.
2. **Étendues.** Chaque étendue vaut 0,04 mm.
3. **Oui.** Toutes les mesures sont entre 19,96 et 20,04 mm, donc entre les limites 19,95 et 20,05 mm.
4. **Fonction affine.** La moyenne augmente de 0,01 mm chaque heure, à partir de 19,98 mm : $m(t) = 19{,}98 + 0{,}01\,t$, avec $t$ en heures.
5. **Instant limite.** La plus grosse pièce mesure environ $m(t) + 0{,}02$. On résout $19{,}98 + 0{,}01\,t + 0{,}02 = 20{,}05$ : $t = 5$ h.
6. **Recentrage.** À 5 h, des pièces seraient au maxi. Le régleur recentre l'outil un peu avant, à la mesure de 4 h, puis toutes les 4 heures.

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

**Avec Python.** Le programme avance heure par heure jusqu'à ce que la plus grosse pièce atteigne la limite. Changez la valeur de `wear`, l'usure en mm par heure, en gardant un nombre plus grand que 0, puis relancez.

```python run
wear = 0.01        # usure, en mm par heure
half_width = 0.02  # écart maximal d'une pièce à la moyenne, en mm
upper_limit = 20.05

def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


hour = 0
largest = 19.98 + half_width
while round(largest, 4) < upper_limit:
    print(hour, "h : plus grosse pièce", fr(largest), "mm")
    hour = hour + 1
    largest = largest + wear

print("limite de", fr(upper_limit), "mm atteinte à", hour, "h")
```

![Exercice 7 : moyennes horaires, de 19,98 mm à 0 h à 20,02 mm à 4 h, alignées sur la droite m(t) = 19,98 + 0,01 t ; les pièces restent à 0,02 mm au plus de la moyenne (bande bleue) ; le haut de la bande, m(t) + 0,02, atteint le maxi 20,05 mm à t = 5 h](img/desc-derive-graphe.svg)

**Sur le graphe.**

- **Points violets.** Les cinq moyennes sont alignées : c'est la droite de la fonction affine $m$, prolongée en pointillé après 4 h.
- **Bande bleue.** Elle contient les pièces, à 0,02 mm au plus de la moyenne ; son bord haut, $m(t) + 0{,}02$, monte avec l'usure.
- **Point orange.** Le bord haut touche la limite rouge de 20,05 mm à $t = 5$ h.
- **Interprétation.** Partir de 19,98 mm, sous la cote de 20,00 mm, laisse à l'outil le temps de s'user avant de sortir de la tolérance.

**Décision : on recentre l'outil toutes les 4 heures, à chaque prélèvement de 4 h, pour ramener la moyenne à 19,98 mm ; les pièces ne dépassent jamais 20,04 mm.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Cinq joueurs ont marqué 4, 9, 5, 30 et 7 points. Léa affirme : « La médiane est 5 points. » Vrai ou faux ? Justifiez en donnant la médiane.
2. On corrige une erreur : le joueur qui avait 30 points en a en réalité 60. Pour chacun de ces nombres, écrivez « change » ou « ne change pas » : la moyenne, la médiane, l'étendue. Expliquez chaque réponse en une phrase.
3. Dans une classe de 30 élèves, 10 élèves ont une moyenne de 12 et les 20 autres ont une moyenne de 15. Calculez la moyenne de toute la classe.
4. On a chronométré 8 clients à la caisse A. Voici leurs temps d'attente, déjà rangés, en minutes : 3, 5, 6, 8, 9, 11, 12 et 15.
   - **Question a.** Donnez le premier et le troisième quartile de la caisse A.
   - **Question b.** À la caisse B, le premier quartile est 8 minutes et le troisième 9 minutes. À quelle caisse les temps d'attente sont-ils les plus réguliers ? Justifiez par un calcul.
5. Cette question vient du cours sur la proportionnalité. Un lot contient 40 pièces, et 15 % de ces pièces sont à refaire. Combien de pièces faut-il refaire ?

**Solution**

1. **Faux : la médiane est 7 points.** Léa a pris la valeur du milieu sans ranger la liste. Rangées, les valeurs sont 4, 5, **7**, 9 et 30. À revoir : [La médiane](#la-mediane).
2. **La moyenne et l'étendue changent, la médiane ne change pas.** À revoir : [La médiane, la valeur du milieu](#la-mediane-la-valeur-du-milieu).
   - **Moyenne.** La somme augmente : la moyenne passe de 11 (55 divisé par 5) à 17 (85 divisé par 5).
   - **Médiane.** La valeur du milieu reste 7.
   - **Étendue.** Le maximum augmente : l'étendue passe de 26 à 56.
3. **Moyenne 14.** On compte chaque groupe autant de fois que son effectif : 10 fois 12 plus 20 fois 15 font 420, et 420 divisé par 30 donne 14. La réponse 13,5 oublie les effectifs. À revoir : le piège n°4 dans [Pièges classiques](#pieges-classiques).
4. **Quartiles 5 et 11 minutes ; la caisse B est la plus régulière.** À revoir : [L'étendue, les quartiles et la boîte à moustaches](#l-etendue-les-quartiles-et-la-boite-a-moustaches).
   - **Réponse a.** Le quart de 8 est 2 et les trois quarts font 6 : on lit les 2e et 6e valeurs, 5 et 11.
   - **Réponse b.** L'écart interquartile vaut 6 minutes à la caisse A et 1 minute à la caisse B. Le plus petit écart montre les temps les plus réguliers.
5. **6 pièces.** 15 % de 40, c'est 0,15 fois 40, soit 6. À revoir : [proportionnalité](../fil-1-linearite/proportionnalite-fonctions.md).

## L'essentiel

- La fréquence :
  - $\boldsymbol{\text{fréquence} = \dfrac{\text{effectif}}{\text{effectif total}}}$
- L'histogramme : des classes de même largeur, des rectangles qui se touchent, une hauteur égale à l'effectif
- Le centre d'une série :
  - $\boldsymbol{\bar{x} = \dfrac{x_1 + \cdots + x_n}{n}}$
  - la moyenne est le point d'équilibre
  - médiane : la valeur du milieu **après tri**, insensible aux valeurs aberrantes
- La dispersion :
  - $\boldsymbol{\text{étendue} = x_{\max} - x_{\min}}$
  - $\boldsymbol{Q_3 - Q_1}$
  - quartiles : des valeurs de la série, au quart et aux trois quarts de la série rangée ; la boîte à moustaches les montre avec la médiane, le minimum et le maximum
- Image mentale : la moyenne est le point où la règle tient en équilibre, la boîte à moustaches montre où se tient la moitié centrale des masses.
- À quoi cela sert : décrire un lot contrôlé, repérer une erreur de saisie, comparer deux machines.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Donner la part d'une valeur | fréquence = effectif ÷ effectif total | Les formules, exercice 4 |
| Montrer beaucoup de mesures différentes | histogramme : classes de même largeur, hauteur = effectif | Les formules, exercice 4 |
| Trouver le centre d'une série | $\bar{x} = \frac{x_1 + \cdots + x_n}{n}$ | Les formules, exercice 1 |
| Trouver la valeur du milieu | médiane : trier, prendre le milieu | Les formules, exercice 1 |
| Mesurer la dispersion rapidement | étendue = max − min | Les formules, exercice 1 |
| Décrire la moitié centrale | quartiles $Q_1$, $Q_3$, boîte à moustaches | Les formules, exercices 3 et 6 |
| Repérer une valeur aberrante | comparer moyenne et médiane | Exercice 2 |
| Calculer une moyenne dans un tableau | multiplier chaque valeur par son effectif, puis diviser par l'effectif total | Les formules, exercice 3 |
| Lire une médiane ou un quartile dans un tableau | effectifs cumulés, puis le rang | Les formules, exercice 3 |
| Regrouper plusieurs moyennes | pondérer chaque moyenne par son effectif | Exercice 5 |
| Choisir une machine | moyenne **et** dispersion : boîtes à moustaches | Exercice 6 |
| Suivre l'usure d'un outil | moyennes horaires sur une droite affine | Exercice 7 |

# Ressources et liens

## Sources du cours

- [J.-P. Lenoir, *Statistique descriptive*, université Paris-Saclay](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf) : preuves « La somme des fréquences vaut 1 », « La moyenne équilibre les écarts », « La moyenne avec les effectifs », « La médiane coupe la série en deux », « Le rang des quartiles ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Statistiques : tout le cours en vidéo](https://youtu.be/DtJAwfouGfY)
- [Vidéo — Jaicompris : Calculer la médiane d'une série statistique et l'interpréter](https://www.youtube.com/watch?v=8eqc7rqGQks)
- [YouTube — moyenne, médiane, étendue (3ème)](https://www.youtube.com/results?search_query=moyenne+m%C3%A9diane+%C3%A9tendue+3%C3%A8me+cours)
- [YouTube — quartiles et boîte à moustaches (3ème)](https://www.youtube.com/results?search_query=quartiles+bo%C3%AEte+%C3%A0+moustaches+3%C3%A8me)
- [YouTube — moyenne pondérée par les effectifs](https://www.youtube.com/results?search_query=moyenne+pond%C3%A9r%C3%A9e+effectifs+statistiques)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
