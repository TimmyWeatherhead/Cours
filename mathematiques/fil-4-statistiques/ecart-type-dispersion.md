---
id: Timmy-MAT-STA-ETYP-001
titre: Écart type : mesurer la dispersion d'une série
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, statistiques, écart type, variance, dispersion, moyenne, contrôle qualité]
ordre: 3
resume: Deux séries peuvent avoir la même moyenne et la même étendue sans être aussi régulières. L'écart type tient compte de toutes les valeurs : il dit à quelle distance de la moyenne elles se trouvent d'habitude. C'est l'outil de base du contrôle d'une production et de l'incertitude de mesure.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [statistiques descriptives](statistiques-descriptives.md) (3ème) · **Sert à** : [loi normale](loi-normale-echantillonnage.md), [estimation et tests](estimation-tests-hypothese.md), [contrôle d'une production](msp-capabilite.md), [incertitude de mesure](../fil-7-dimensionnel/incertitude-gum-budget.md) (fil 7)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · statistiques et probabilités : moyenne, écart type, médiane, quartiles

**À la fin de ce cours, vous saurez :**

- calculer un écart type à partir d'une liste ou d'un tableau d'effectifs (exercices 1, 2 et 3) ;
- prévoir ce que devient l'écart type quand on change d'unité ou de point de départ (exercice 4) ;
- repérer une valeur suspecte et choisir une machine avec l'écart type (exercices 5 et 6) ;
- relier l'écart type au réglage d'une machine et à une parabole (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : les exercices 1 à 6 se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Même moyenne, même étendue, et pourtant

Deux joueurs de basket marquent des points pendant cinq matchs :

- **Ana.** 6 · 10 · 10 · 10 · 14 points.
- **Bruno.** 6 · 6 · 10 · 14 · 14 points.

Tous les deux marquent 10 points en moyenne, et leur étendue est la même : 8 points. Pourtant, Ana est plus régulière : elle marque 10 points trois fois sur cinq, Bruno une seule fois.

L'étendue ne voit pas cette différence, car elle regarde seulement la plus petite et la plus grande valeur. Il faut un nombre qui tienne compte de **toutes** les valeurs : c'est l'**écart type**, noté $\sigma$ (la lettre grecque « sigma »).

![Les points d'Ana (6, 10, 10, 10, 14) et de Bruno (6, 6, 10, 14, 14) sur la même droite graduée : même moyenne 10 et même étendue 8 ; l'écart type vaut 2,5 points pour Ana et 3,6 points pour Bruno](img/etyp-joueurs.svg)

::: facile
Ana et Bruno ont la même moyenne : 10 points.
Ils ont aussi la même étendue : 8 points.
Mais Ana marque presque toujours 10 points.
Elle est plus régulière.
L'**écart type** montre cette différence.
:::

## Une distance typique à la moyenne

Chaque valeur est à une certaine distance de la moyenne : c'est son **écart**. L'écart type résume tous ces écarts par une seule distance, l'écart « typique ».

- **Petit écart type.** Les valeurs sont serrées autour de la moyenne : la production est régulière.
- **Grand écart type.** Les valeurs sont éparpillées.
- **Écart type nul.** Toutes les valeurs sont égales.

Pour Ana, l'écart type vaut environ 2,5 points ; pour Bruno, environ 3,6 points. L'écart type a la même unité que les valeurs : ici, des points.

::: facile
On regarde la distance entre chaque nombre et la moyenne.
L'écart type est la distance habituelle.
Petit écart type : les nombres sont proches.
Grand écart type : les nombres sont loin les uns des autres.
:::

## Pourquoi élever les écarts au carré

Faire la moyenne des écarts ne marche pas. Pour Ana, les écarts sont −4, 0, 0, 0 et +4 : leur somme est nulle. C'est toujours le cas, car la moyenne est le point d'équilibre de la série ([statistiques descriptives](statistiques-descriptives.md)).

On élève donc chaque écart au carré : un carré n'est jamais négatif, et plus rien ne se compense. On fait la moyenne de ces carrés, puis on prend la racine carrée pour revenir à l'unité de départ.

```mermaid
flowchart TB
    A["Écarts<br/>à la moyenne"] --> B["Carrés<br/>des écarts"]
    B --> C["Moyenne des carrés :<br/>la variance V"]
    C --> D["Racine carrée :<br/>l'écart type σ"]
```

> **À retenir** : l'écart type est la racine carrée de la moyenne des carrés des écarts. La moyenne dit **où l'on vise**, l'écart type dit **à quelle distance on tombe d'habitude**.

::: facile
Les écarts positifs et négatifs s'annulent.
On met donc chaque écart au carré.
On fait la moyenne des carrés : c'est la **variance**.
On prend la racine carrée : c'est l'**écart type**.
:::

# Les formules

## La variance et l'écart type

Pour $n$ valeurs $x_1, x_2, \ldots, x_n$ de moyenne $\bar{x}$, la **variance** $V$ est la moyenne des carrés des écarts :

$$V = \frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \cdots + (x_n - \bar{x})^2}{n}$$

L'**écart type** est la racine carrée de la variance :

$$\sigma = \sqrt{V}$$

Si les valeurs sont en millimètres, la variance est en millimètres **carrés**. La racine carrée ramène l'écart type en millimètres.

**Ce que cela représente.**

- **Données.** Cinq diamètres mesurés à l'atelier, de moyenne 25,00 mm. Leurs écarts à la moyenne sont +2, −3, +1, −1 et +1 centièmes de millimètre.
- **Méthode.** Sur chaque écart, on construit un carré, d'aire $(x_i - \bar{x})^2$. On cherche le **carré moyen**, d'aire $V$ :

  $$V = \frac{4 + 9 + 1 + 1 + 1}{5} = \frac{16}{5} = 3{,}2$$

- **Résultat.** L'écart type est le côté de ce carré moyen :

  $$\sigma = \sqrt{3{,}2} \approx 1{,}79 \text{ centième de mm}$$

- **Interprétation.** D'habitude, un diamètre tombe à un peu moins de 2 centièmes de la moyenne.

![Cinq carrés construits sur les écarts +2, −3, +1, −1, +1 centièmes, d'aires 4, 9, 1, 1, 1 ; à droite, le carré moyen d'aire 16/5 = 3,2, de côté √3,2 ≈ 1,79 : c'est l'écart type](img/desc-carres.svg)

**Vérifier un résultat.** Un écart type est toujours compris entre 0 et l'étendue. Ici, 1,79 est bien entre 0 et 5 centièmes. Un écart type négatif, ou plus grand que l'étendue, signale une erreur de calcul.

**Comparer deux séries.** On compare directement deux écarts types seulement si les séries mesurent la même chose, dans la même unité, avec des moyennes proches. Un écart type de 2 g est énorme pour des comprimés de 5 g ; il ne compte presque pas pour des sacs de 25 kg.

::: demonstration L'écart type est compris entre 0 et l'étendue

**Données.** $n$ valeurs $x_1, x_2, \ldots, x_n$, de moyenne $\bar{x}$, d'étendue $e$ et d'écart type $\sigma$.

**On cherche.** À montrer que $0 \leq \sigma \leq e$.

**Raisonnement.** Démonstration directe : on encadre chaque carré, puis leur moyenne, puis la racine carrée.

**Étape 1, encadrer un écart.** La moyenne est comprise entre la plus petite et la plus grande valeur, comme chaque $x_i$. La distance entre $x_i$ et $\bar{x}$ ne dépasse donc pas l'étendue :

$$0 \leq |x_i - \bar{x}| \leq e$$

**Étape 2, passer aux carrés.** La fonction carré est croissante sur les nombres positifs, donc elle garde l'ordre :

$$0 \leq (x_i - \bar{x})^2 \leq e^2$$

**Étape 3, faire la moyenne.** La moyenne de $n$ nombres compris entre $0$ et $e^2$ est aussi entre $0$ et $e^2$ :

$$0 \leq V \leq e^2$$

**Étape 4, prendre la racine.** La fonction racine carrée est croissante, et $e$ est positif :

$$0 \leq \sqrt{V} \leq e$$

**Conclusion.** L'écart type est compris entre 0 et l'étendue, dans l'unité des valeurs. Il est nul seulement si tous les carrés sont nuls, donc si toutes les valeurs sont égales.

**Source.** [B. Patouille et J. Poix, *Statistique descriptive*, université de Bordeaux, 2016-2017, parties « La variance » et « L'écart-type » (définitions, unités, cas d'une variance nulle)](https://www.math.u-bordeaux.fr/~jbigot/Site/Enseignement_files/Statistique_Descriptive.pdf)

:::

## La formule rapide

Calculer tous les écarts est long quand la moyenne ne tombe pas juste. On peut utiliser une autre écriture de la variance :

$$V = \frac{x_1^2 + x_2^2 + \cdots + x_n^2}{n} - \bar{x}^2$$

On la retient par une phrase : **la moyenne des carrés, moins le carré de la moyenne**.

**Ce que cela représente.**

- **Données.** Les points d'Ana : 6 · 10 · 10 · 10 · 14, de moyenne 10.
- **Méthode.** On élève chaque valeur $x_i$ au carré, on fait la moyenne des $x_i^2$, puis on retire $\bar{x}^2$ :

  $$V = \frac{36 + 100 + 100 + 100 + 196}{5} - 10^2 = \frac{532}{5} - 100 = 6{,}4$$

- **Résultat.** L'écart type vaut :

  $$\sigma = \sqrt{6{,}4} \approx 2{,}5 \text{ points}$$

- **Interprétation.** Avec les écarts −4, 0, 0, 0 et +4, la somme des carrés vaut 32, et 32 divisé par 5 donne aussi 6,4. Les deux écritures mènent au même résultat.

**Pourquoi cela mesure la dispersion.** Si Ana marquait 10 points à chaque match, la moyenne des carrés serait 100, comme le carré de la moyenne : la différence serait nulle. Les matchs à 6 et à 14 points font monter la moyenne des carrés à 106,4. Ce qui dépasse, 6,4, vient seulement des écarts.

**Ne pas confondre.** Pour la **moyenne des carrés**, on élève d'abord chaque valeur au carré. Pour le **carré de la moyenne**, on fait d'abord la moyenne. La variance ne peut pas être négative : si vous trouvez un nombre négatif, vous avez inversé les deux.

::: demonstration La moyenne des carrés moins le carré de la moyenne

**Données.** $n$ valeurs $x_1, x_2, \ldots, x_n$, de moyenne $\bar{x}$ et de variance $V$.

**On cherche.** Une écriture de $V$ sans les écarts.

**Raisonnement.** Démonstration directe : on développe chaque carré, puis on fait la moyenne des $n$ égalités.

**Étape 1, développer un carré.** L'identité remarquable du carré d'une différence donne, pour chaque valeur :

$$(x_i - \bar{x})^2 = x_i^2 - 2\,\bar{x}\,x_i + \bar{x}^2$$

**Étape 2, faire la moyenne.** On fait la moyenne des $n$ égalités, en trois morceaux :

- la moyenne des $x_i^2$ reste telle quelle ;
- la moyenne des $2\,\bar{x}\,x_i$ vaut $2\,\bar{x}$ fois la moyenne des $x_i$, donc $2\,\bar{x}^2$ ;
- la moyenne de $n$ termes tous égaux à $\bar{x}^2$ vaut $\bar{x}^2$.

**Étape 3, regrouper.** On obtient :

$$V = \frac{x_1^2 + x_2^2 + \cdots + x_n^2}{n} - 2\,\bar{x}^2 + \bar{x}^2$$

Les deux derniers termes se regroupent :

$$V = \frac{x_1^2 + x_2^2 + \cdots + x_n^2}{n} - \bar{x}^2$$

**Conclusion.** La variance est la moyenne des carrés, moins le carré de la moyenne. Les deux termes sont dans l'unité des valeurs au carré.

**Source.** [J.-P. Lenoir, *Statistique descriptive*, cours de probabilités et statistiques, université Paris-Saclay, partie « La variance », théorème de Koenig](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf)

:::

## Avec un tableau d'effectifs

Quand les valeurs différentes $v_1, v_2, \ldots, v_k$ ont pour effectifs $n_1, n_2, \ldots, n_k$, et que l'effectif total est $n$ :

$$V = \frac{n_1 (v_1 - \bar{x})^2 + n_2 (v_2 - \bar{x})^2 + \cdots + n_k (v_k - \bar{x})^2}{n}$$

Chaque carré compte autant de fois que l'effectif de sa valeur, comme dans une moyenne pondérée.

**Exemple.** On demande à 20 élèves combien de livres ils ont lus ce mois-ci. La moyenne est 1 livre.

| Livres lus | 0 | 1 | 2 | 3 | Total |
|---|---|---|---|---|---|
| Effectif | 7 | 8 | 3 | 2 | 20 |
| Écart à la moyenne | −1 | 0 | 1 | 2 | |
| Carré de l'écart | 1 | 0 | 1 | 4 | |
| Effectif × carré | 7 | 0 | 3 | 8 | 18 |

On divise le total de la dernière ligne par 20, puis on prend la racine :

$$V = \frac{18}{20} = 0{,}9 \qquad \text{et} \qquad \sigma = \sqrt{0{,}9} \approx 0{,}95 \text{ livre}$$

::: demonstration La variance avec les effectifs

**Données.** Des valeurs différentes $v_1, v_2, \ldots, v_k$, d'effectifs $n_1, n_2, \ldots, n_k$ ; l'effectif total $n = n_1 + n_2 + \cdots + n_k$ ; la moyenne $\bar{x}$.

**On cherche.** La variance de la série avec les valeurs et les effectifs.

**Raisonnement.** Démonstration directe : on additionne les carrés par paquets de valeurs égales.

**Étape unique, additionner par paquets.** La valeur $v_1$ apparaît $n_1$ fois. Son carré $(v_1 - \bar{x})^2$ apparaît donc aussi $n_1$ fois, et ce paquet a pour somme $n_1 (v_1 - \bar{x})^2$. On fait de même avec les autres valeurs, puis on divise par l'effectif total :

$$V = \frac{n_1 (v_1 - \bar{x})^2 + n_2 (v_2 - \bar{x})^2 + \cdots + n_k (v_k - \bar{x})^2}{n}$$

**Conclusion.** Multiplier chaque carré par son effectif donne la même variance que la liste complète des valeurs, dans l'unité des valeurs au carré.

**Source.** [J.-P. Lenoir, *Statistique descriptive*, cours de probabilités et statistiques, université Paris-Saclay, partie « La variance », série classée](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf)

:::

## Changer d'unité ou de point de départ

On transforme chaque valeur $x$ en $y = a\,x + b$. La moyenne et l'écart type deviennent :

$$\bar{y} = a\,\bar{x} + b \qquad \text{et} \qquad \sigma_y = |a|\,\sigma_x$$

- **Ajouter $b$ ne change pas l'écart type.** Toutes les valeurs se décalent ensemble, donc les écarts restent les mêmes.
- **Multiplier par $a$ multiplie l'écart type** par $|a|$, la valeur absolue de $a$ : une distance reste positive.

**Ce que cela représente.**

- **Données.** Trois pièces : 25,02 · 24,97 · 25,01 mm.
- **Méthode.** On avance en deux temps :
  - on retire 25 mm, la cote voulue : il reste 0,02 · −0,03 · 0,01 mm, et l'écart type ne change pas ;
  - on multiplie par 100 pour compter en centièmes : on obtient 2 · −3 · 1, et l'écart type est multiplié par 100.

  En une seule formule, $y = 100\,(x - 25)$.
- **Résultat.** La moyenne des $y$ est 0, donc leur écart type est facile à calculer. On divise ensuite par 100 pour revenir aux millimètres :

  $$\sigma_y = \sqrt{\frac{4 + 9 + 1}{3}} \approx 2{,}16 \text{ centièmes}$$

  donc $\sigma_x = \sigma_y / 100 \approx 0{,}022$ mm.
- **Interprétation.** Travailler en centièmes, à partir de la cote voulue, évite les calculs avec beaucoup de décimales.

::: demonstration L'écart type après un changement d'unité

**Données.** $n$ valeurs $x_1, \ldots, x_n$ de moyenne $\bar{x}$ et d'écart type $\sigma_x$ ; deux nombres $a$ et $b$ ; les valeurs $y_i = a\,x_i + b$.

**On cherche.** La moyenne $\bar{y}$ et l'écart type $\sigma_y$ des nouvelles valeurs.

**Raisonnement.** Démonstration directe : on calcule la moyenne, puis chaque écart, puis la variance.

**Étape 1, la moyenne.** On additionne les $y_i$ : le nombre $a$ se met en facteur, et $b$ est ajouté $n$ fois. On divise par $n$ :

$$\bar{y} = \frac{a\,(x_1 + \cdots + x_n) + n\,b}{n} = a\,\bar{x} + b$$

**Étape 2, un écart.** Le nombre $b$ disparaît dans la soustraction :

$$y_i - \bar{y} = (a\,x_i + b) - (a\,\bar{x} + b) = a\,(x_i - \bar{x})$$

**Étape 3, la variance.** Chaque carré est multiplié par $a^2$, donc leur moyenne aussi :

$$V_y = a^2\,V_x$$

**Étape 4, l'écart type.** On prend la racine carrée. La racine carrée de $a^2$ est la valeur absolue de $a$ :

$$\sigma_y = \sqrt{a^2\,V_x} = |a|\,\sigma_x$$

**Conclusion.** Décaler toutes les valeurs ne change pas l'écart type ; les multiplier par $a$ le multiplie par $|a|$. L'écart type $\sigma_y$ est dans l'unité des $y$.

**Source.** [B. Patouille et J. Poix, *Statistique descriptive*, université de Bordeaux, 2016-2017, partie « Propriétés de la variance », remarque sur le caractère Y = aX](https://www.math.u-bordeaux.fr/~jbigot/Site/Enseignement_files/Statistique_Descriptive.pdf)

:::

## Écart type ou quartiles ? Un exemple réel

Le ministère de l'Éducation nationale publie les [résultats du brevet](https://data.education.gouv.fr/explore/dataset/fr-en-resultats-detailles-au-dnb/information/). Pour la session 2024, on calcule le taux de réussite de chacune des 30 académies, c'est-à-dire le nombre d'admis divisé par le nombre de présents. Deux académies sont loin des autres : la Guyane, 69,0 %, et Mayotte, 69,6 %.

| Résumé des taux | Les 30 académies | Sans les deux plus basses |
|---|---|---|
| Moyenne | 85,0 % | 86,2 % |
| Écart type | 4,9 points | 2,7 points |
| Médiane | 86,0 % | 86,4 % |
| Écart interquartile $Q_3 - Q_1$ | 2,8 points | 2,5 points |

![Les taux de réussite au brevet 2024 des 30 académies, en points sur une droite de 68 à 92 % : deux points isolés vers 69 %, les autres entre 80 et 92 % ; la bande d'un écart type va de 80,1 à 90,0 %, la boîte des quartiles de 84,4 à 87,2 %](img/etyp-brevet.svg)

**Sur le graphe.**

- **Deux points isolés.** Ces deux académies sur 30 suffisent à presque doubler l'écart type.
- **Boîte des quartiles.** Elle ne change presque pas : les quartiles regardent l'ordre des valeurs, pas leur éloignement.
- **Interprétation.** Le bon résumé dépend de la forme de la série.

| Ce que montre le graphique | Résumé à choisir | Pourquoi |
|---|---|---|
| Des valeurs réparties à peu près pareil des deux côtés, sans valeur isolée | moyenne et écart type | ils utilisent toutes les valeurs |
| Quelques valeurs très éloignées | médiane et écart interquartile | ils bougent peu quand une valeur est extrême |
| Des valeurs étalées d'un seul côté, comme des salaires | médiane et écart interquartile | la moyenne est tirée vers le côté étalé |

On peut aussi donner les deux résumés : s'ils racontent une histoire différente, on cherche pourquoi.

Attention : la moyenne de ces 30 taux, 85,0 %, n'est pas le taux de toute la France, 85,6 %. Ici, chaque académie compte autant que les autres, même si elle a beaucoup moins d'élèves.

## Diviser par n ou par n − 1

Une calculatrice affiche souvent deux écarts types, notés $\sigma$ (ou $\sigma_x$) et $s$ (ou $s_x$).

- **$\sigma$ divise par $n$.** Il **décrit** les valeurs que l'on a. C'est celui de ce cours.
- **$s$ divise par $n - 1$.** Il sert, après le bac, à **estimer** l'écart type de toute une production à partir de quelques pièces ([estimation et tests](estimation-tests-hypothese.md)).

## Avec une calculatrice ou un tableur

Dès que la série est longue, on laisse la machine calculer. Il reste à bien entrer les valeurs et à lire la bonne ligne.

**À la calculatrice.**

1. Ouvrez le menu des statistiques, puis une liste vide.
2. Tapez les valeurs dans la première liste. Si vous avez un tableau, tapez les effectifs dans la deuxième.
3. Demandez les calculs « à une variable ». Si vous avez un tableau, indiquez que la deuxième liste contient les effectifs. Sinon, vérifiez que le réglage des effectifs est revenu à 1 : la calculatrice garde souvent celui de l'exercice précédent.
4. Vérifiez d'abord $n$, le nombre de valeurs : s'il est faux, ou si la calculatrice parle de dimensions différentes, le réglage des effectifs est à revoir.
5. Lisez la moyenne $\bar{x}$, puis l'écart type $\sigma$.

**Pour s'entraîner.** Entrez les points de Bruno : 6 · 6 · 10 · 14 · 14. La calculatrice doit afficher $n = 5$, une moyenne de 10, puis $\sigma \approx 3{,}58$ et $s = 4$. Si vous lisez 4, vous avez pris la ligne qui divise par $n - 1$. Si vous lisez 12,8, vous avez pris la variance.

**Au tableur.** Pour des valeurs placées dans les cellules A1 à A5 :

| Ce que l'on veut | Formule | Résultat pour les cinq diamètres |
|---|---|---|
| La moyenne | `=MOYENNE(A1:A5)` | 25,00 mm |
| L'écart type $\sigma$, qui divise par $n$ | `=ECARTYPE.PEARSON(A1:A5)` | 0,018 mm |
| L'écart type $s$, qui divise par $n - 1$ | `=ECARTYPE.STANDARD(A1:A5)` | 0,020 mm |

**Vérifier d'un coup d'œil.** L'écart type doit être plus petit que l'étendue. Si la machine affiche 25 ou 2,5 mm pour ces cinq diamètres, une virgule a été oubliée dans une valeur.

**Les notations du cours**

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $x_i$ | la $i$-ème valeur | un diamètre en mm |
| $n$ | nombre de valeurs | 5 pièces prélevées |
| $\bar{x}$ | moyenne | la dimension autour de laquelle la machine produit |
| $x_i - \bar{x}$ | écart à la moyenne | +0,02 mm |
| $V$ | variance, en unité au carré | 0,000 32 mm² |
| $\sigma$ | écart type, dans l'unité des valeurs | 0,018 mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statistiques descriptives<br/>(3ème)"] --> E["Écart type<br/>(seconde)"]
    E --> N["Loi normale<br/>(BUT)"]
    N --> C["Contrôle d'une production<br/>(BUT)"]
    E --> I["Incertitude de mesure<br/>(BUT)"]
```

Le cours de 3ème mesurait la dispersion avec l'étendue et les quartiles. L'écart type utilise toutes les valeurs : c'est lui que la suite du fil emploie partout.

- **Loi normale.** La [loi normale](loi-normale-echantillonnage.md) décrit une forme de cloche avec deux nombres : sa moyenne et son écart type.
- **Contrôle d'une production.** La [maîtrise statistique des procédés](msp-capabilite.md) compare l'écart type d'une machine à la tolérance demandée.
- **Incertitude de mesure.** L'[incertitude](../fil-7-dimensionnel/incertitude-gum-budget.md) part de l'écart type de mesures répétées.

# Exemple travaillé

**On veut un trou de 25 mm de diamètre. On mesure 5 pièces : 25,02 · 24,97 · 25,01 · 24,99 · 25,01 mm. Calculer l'écart type, puis dire combien de pièces sont à moins d'un écart type de la moyenne.**

**Étape 1, la moyenne.** On additionne les cinq mesures et on divise par 5 :

$$\bar{x} = \frac{125{,}00}{5} = 25{,}00 \text{ mm}$$

**Étape 2, les écarts et leurs carrés.** On range les calculs dans un tableau.

| Mesure (mm) | 25,02 | 24,97 | 25,01 | 24,99 | 25,01 | Total |
|---|---|---|---|---|---|---|
| Écart (mm) | +0,02 | −0,03 | +0,01 | −0,01 | +0,01 | 0 |
| Carré (mm²) | 0,0004 | 0,0009 | 0,0001 | 0,0001 | 0,0001 | 0,0016 |

La somme des écarts est nulle : la moyenne est juste.

**Étape 3, la variance.** C'est la moyenne des carrés :

$$V = \frac{0{,}0016}{5} = 0{,}00032 \text{ mm}^2$$

**Étape 4, l'écart type.** On prend la racine carrée :

$$\sigma = \sqrt{0{,}00032} \approx 0{,}018 \text{ mm}$$

**Étape 5, compter les pièces proches.** À moins d'un écart type de la moyenne, on va de 24,982 à 25,018 mm. Trois pièces y sont : 24,99, 25,01 et 25,01 mm, soit 60 % de la série.

![Les cinq diamètres sur une droite graduée, la moyenne 25,00 mm et la bande orange de 24,982 à 25,018 mm, large d'un écart type de chaque côté ; trois points sur cinq sont dans la bande](img/etyp-exemple.svg)

**Sur le graphe.**

- **Trait violet.** La moyenne, 25,00 mm.
- **Bande orange.** Elle va d'un écart type sous la moyenne à un écart type au-dessus.
- **Interprétation.** Les deux points hors de la bande, 24,97 et 25,02, sont les plus éloignés : ce sont eux qui pèsent le plus dans l'écart type.

# Pièges classiques

> **Piège classique** : s'arrêter à la variance. Pour les cinq diamètres, 0,000 32 est la variance, en mm². L'écart type est sa racine carrée, 0,018 mm. On vérifie l'**unité** : un écart type est dans l'unité des mesures.

> **Piège n°2** : faire la moyenne des écarts sans les carrés. On trouve toujours 0, car les écarts positifs et négatifs se compensent. Ce zéro ne veut pas dire que la série est régulière.

> **Piège n°3** : oublier les parenthèses à la calculatrice. La touche carré passe avant le signe moins : `−3²` donne −9, alors que `(−3)²` donne 9. Un carré négatif dans le tableau signale cette erreur.

> **Piège n°4** : lire la mauvaise ligne de la calculatrice. Pour les cinq diamètres, $\sigma \approx 0{,}018$ mm et $s = 0{,}020$ mm. Pour **décrire** les pièces mesurées, on prend $\sigma$, qui divise par $n$.

> **Piège n°5** : arrondir la moyenne trop tôt. Avec la formule rapide, on soustrait deux grands nombres très proches : un petit arrondi sur $\bar{x}$ fausse tout. On garde la valeur exacte, et on arrondit seulement à la fin.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

**Les mots de l'atelier** utilisés dans les exercices :

- **cote** : une dimension écrite sur le plan de la pièce, par exemple 40 mm ;
- **tolérance** : l'écart accepté autour de la cote ; « 40,00 ± 0,10 mm » accepte de 39,90 à 40,10 mm ;
- **couple de serrage** : l'effort de rotation appliqué à une vis, en newtons-mètres (N·m).

## Exercice 1 — Les retards du bus

**Difficulté : 1/5**

**Énoncé.** Pendant huit jours, un élève note le retard de son bus, en minutes : 2 · 4 · 4 · 4 · 5 · 5 · 7 · 9.

1. Calculer le retard moyen.
2. Calculer l'écart de chaque retard à la moyenne.
3. Calculer la variance.
4. Calculer l'écart type.
5. Combien de jours le retard est-il à au plus un écart type de la moyenne ?

**Solution**

1. **Moyenne.** La somme des retards est 40, pour 8 jours :

   $$\bar{x} = \frac{40}{8} = 5 \text{ min}$$

2. **Écarts.** −3 ; −1 ; −1 ; −1 ; 0 ; 0 ; 2 ; 4. Leur somme est nulle : la moyenne est juste.
3. **Variance.** Les carrés sont 9 ; 1 ; 1 ; 1 ; 0 ; 0 ; 4 et 16. Leur somme est 32 :

   $$V = \frac{32}{8} = 4 \text{ min}^2$$

4. **Écart type.** $\sigma = \sqrt{4} = 2$ min.
5. **Six jours.** À au plus 2 minutes de 5, on va de 3 à 7 minutes : 4, 4, 4, 5, 5 et 7.

![Exercice 1 : les huit retards sur une droite graduée de 0 à 10 minutes, la moyenne 5 et la bande de 3 à 7 minutes ; six points sur huit sont dans la bande](img/etyp-bus.svg)

**Sur le graphe.**

- **Bande orange.** Elle va de 3 à 7 minutes, un écart type de chaque côté de la moyenne.
- **Points hors de la bande.** Ce sont les retards de 2 et de 9 minutes.
- **Interprétation.** Attendre 5 minutes, à 2 minutes près : voilà ce que résument la moyenne et l'écart type.

## Exercice 2 — Deux machines à remplir

**Difficulté : 2/5**

**Énoncé.** Deux machines remplissent des sachets de 250 g de riz. On pèse quatre sachets de chaque machine, en grammes.

- **Machine A.** 248 · 250 · 250 · 252.
- **Machine B.** 244 · 248 · 252 · 256.

1. Calculer la moyenne de chaque machine.
2. Calculer l'écart type de chaque machine.
3. Quelle machine est la plus régulière ? Justifier.
4. Un sachet de moins de 246 g est refusé. Quelle machine faut-il surveiller ? Justifier.

**Solution**

1. **Moyennes.** Les deux sommes valent 1 000 g, pour 4 sachets : 250 g pour A et 250 g pour B.
2. **Écarts types.** On calcule les écarts à 250 g, puis leurs carrés.
   - **Machine A.** Les écarts sont −2 ; 0 ; 0 ; 2 :

     $$\sigma_A = \sqrt{\frac{4 + 0 + 0 + 4}{4}} = \sqrt{2} \approx 1{,}4 \text{ g}$$

   - **Machine B.** Les écarts sont −6 ; −2 ; 2 ; 6 :

     $$\sigma_B = \sqrt{\frac{36 + 4 + 4 + 36}{4}} = \sqrt{20} \approx 4{,}5 \text{ g}$$

3. **La machine A.** Les moyennes sont égales, mais son écart type est environ trois fois plus petit.
4. **La machine B.** Un de ses sachets pèse 244 g, moins de 246 g. Son écart type est grand : d'autres sachets trop légers sont à prévoir.

![Exercice 2 : les quatre sachets de chaque machine sur une droite de 242 à 258 g ; la bande d'un écart type est étroite pour A (1,4 g) et large pour B (4,5 g), autour de la même moyenne 250 g](img/etyp-sachets.svg)

**Sur le graphe.**

- **Moyenne.** Le trait violet est au même endroit pour les deux machines : 250 g.
- **Bandes.** Celle de B est environ trois fois plus large que celle de A.
- **Interprétation.** Régler la moyenne ne suffit pas : il faut aussi réduire la dispersion de B.

## Exercice 3 — Vingt pièces dans un tableau

**Difficulté : 3/5**

**Énoncé.** On reprend les 20 diamètres du cours de [statistiques descriptives](statistiques-descriptives.md). Leur moyenne est 25,00 mm.

| Diamètre (mm) | 24,97 | 24,98 | 24,99 | 25,00 | 25,01 | 25,02 | 25,03 |
|---|---|---|---|---|---|---|---|
| Effectif | 1 | 2 | 4 | 6 | 4 | 2 | 1 |

1. Écrire l'écart de chaque diamètre à la moyenne, en centièmes de millimètre.
2. Calculer la variance, en centièmes de millimètre au carré.
3. Calculer l'écart type, en millimètres.
4. Calculer la part des pièces situées à moins d'un écart type de la moyenne.
5. Calculer la part des pièces situées dans l'intervalle $[\bar{x} - 2\sigma\,;\,\bar{x} + 2\sigma]$.

**Solution**

1. **Écarts.** −3 ; −2 ; −1 ; 0 ; 1 ; 2 ; 3 centièmes.
2. **Variance.** On multiplie chaque carré par son effectif :

   $$1 \times 9 + 2 \times 4 + 4 \times 1 + 6 \times 0 + 4 \times 1 + 2 \times 4 + 1 \times 9 = 42$$

   On divise par l'effectif total :

   $$V = \frac{42}{20} = 2{,}1$$

3. **Écart type.** On prend la racine, puis on divise par 100 pour passer en millimètres :

   $$\sigma = \sqrt{2{,}1} \approx 1{,}45 \text{ centième} = 0{,}0145 \text{ mm}$$

4. **70 %.** À moins de 1,45 centième de la moyenne, on garde les diamètres 24,99, 25,00 et 25,01 mm. Cela fait $4 + 6 + 4 = 14$ pièces sur 20.
5. **90 %.** Deux écarts types valent environ 2,9 centièmes : l'intervalle va de 24,971 à 25,029 mm. Seuls 24,97 et 25,03 mm sont dehors. Il reste 18 pièces sur 20.

**Avec Python.** Le programme calcule l'écart type à partir du tableau. Changez les effectifs pour mettre plus de pièces aux deux bouts, puis relancez : l'écart type augmente.

```python run
from math import sqrt

deviations = [-3, -2, -1, 0, 1, 2, 3]  # écarts à 25,00 mm, en centièmes
counts = [1, 2, 4, 6, 4, 2, 1]


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


total = sum(counts)
mean = sum(n * d for n, d in zip(counts, deviations)) / total
variance = sum(n * (d - mean) ** 2 for n, d in zip(counts, deviations)) / total
sigma = sqrt(variance)
print("variance :", fr(variance), "centièmes au carré")
print("écart type :", fr(sigma), "centième, soit", fr(sigma / 100, 4), "mm")
```

![Exercice 3 : diagramme en barres des 20 diamètres, de 24,97 à 25,03 mm, effectifs 1, 2, 4, 6, 4, 2, 1 ; la bande d'un écart type autour de 25,00 mm contient les trois barres du milieu, soit 14 pièces sur 20](img/etyp-vingt-pieces.svg)

**Sur le graphe.**

- **Bande orange.** Elle contient les trois barres du milieu : 14 pièces sur 20.
- **Forme.** Les barres montent jusqu'à la moyenne, puis redescendent.
- **Interprétation.** Cette forme en cloche et cette part proche de 68 % annoncent la [loi normale](loi-normale-echantillonnage.md).

## Exercice 4 — Des degrés Celsius aux degrés Fahrenheit

**Difficulté : 3/5**

**Énoncé.** On relève la température d'un atelier cinq matins de suite : 10 · 12 · 14 · 16 · 18 °C. Pour un client américain, on la convertit en degrés Fahrenheit avec $y = 1{,}8\,x + 32$.

1. Calculer la moyenne et l'écart type, en °C.
2. Sans convertir les cinq valeurs, calculer la moyenne en °F.
3. Sans convertir les cinq valeurs, calculer l'écart type en °F.
4. Le thermomètre affichait en fait 1 °C de trop chaque matin. Que deviennent la moyenne et l'écart type en °C ?

**Solution**

1. **En °C.** La somme est 70, donc la moyenne est $70 / 5 = 14$ °C. Les écarts sont −4 ; −2 ; 0 ; 2 ; 4 :

   $$\sigma_x = \sqrt{\frac{16 + 4 + 0 + 4 + 16}{5}} = \sqrt{8} \approx 2{,}83 \text{ °C}$$

2. **Moyenne en °F.** On applique la formule à la moyenne : $1{,}8 \times 14 + 32 = 57{,}2$ °F.
3. **Écart type en °F.** On multiplie par 1,8 ; ajouter 32 ne change rien :

   $$\sigma_y = 1{,}8 \times \sqrt{8} \approx 5{,}09 \text{ °F}$$

4. **Thermomètre décalé.** On retire 1 à chaque valeur. La moyenne devient 13 °C ; l'écart type ne change pas, 2,83 °C.

![Exercice 4 : les cinq températures en °C, de 10 à 18, puis les mêmes en °F, de 50 à 64,4 ; la moyenne passe de 14 à 57,2 et la bande d'un écart type de 2,83 à 5,09](img/etyp-temperatures.svg)

**Sur le graphe.**

- **En haut.** Les températures en °C, espacées de 2 degrés.
- **En bas.** Les mêmes en °F, sur la même échelle : elles sont espacées de 3,6 degrés, 1,8 fois plus.
- **Interprétation.** Le décalage de 32 déplace les points sans les écarter ; seule la multiplication change l'écart type.

## Exercice 5 — La mesure qui se cache

**Difficulté : 4/5**

**Énoncé.** On mesure cinq couples de serrage, en N·m : 8,2 · 7,9 · 8,1 · 12,5 · 8,0. Un contrôleur propose cette règle : « une valeur à plus de deux écarts types de la moyenne est suspecte ».

1. Calculer la moyenne et l'écart type des cinq couples.
2. Appliquer la règle : la valeur 12,5 est-elle suspecte ?
3. Calculer la moyenne et l'écart type des quatre autres couples.
4. Appliquer la règle avec ces nouveaux nombres.
5. Expliquer pourquoi la règle échoue à la question 2.

**Solution**

1. **Avec les cinq couples.** La moyenne est $44{,}7 / 5 = 8{,}94$ N·m. La somme des carrés des écarts vaut 15,892 :

   $$\sigma = \sqrt{\frac{15{,}892}{5}} \approx 1{,}783 \text{ N·m}$$

2. **Non, de justesse.** La limite haute est $8{,}94 + 2 \times 1{,}783 \approx 12{,}51$ N·m, un peu plus que 12,5.
3. **Sans 12,5.** La moyenne est $32{,}2 / 4 = 8{,}05$ N·m. Les écarts sont 0,15 ; −0,15 ; 0,05 ; −0,05 :

   $$\sigma = \sqrt{\frac{0{,}05}{4}} \approx 0{,}112 \text{ N·m}$$

4. **Oui, très nettement.** La zone va de 7,83 à 8,27 N·m : 12,5 en est très loin.
5. **La valeur suspecte fausse la règle.** Elle tire la moyenne vers elle et gonfle l'écart type, car son écart est élevé au carré. On calcule donc la moyenne et l'écart type **sans** la valeur dont on doute.

**Avec Python.** Remplacez `12.5` par `50`, puis relancez : même une erreur énorme reste dans la zone calculée avec elle.

```python run
from statistics import mean, pstdev

good = [8.2, 7.9, 8.1, 8.0]  # N·m
suspect = 12.5


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


for label, values in (("avec", good + [suspect]), ("sans", good)):
    limit = mean(values) + 2 * pstdev(values)
    answer = "suspecte" if suspect > limit else "acceptée"
    print(label, "la valeur : écart type", fr(pstdev(values), 3))
    print("   limite haute", fr(limit), "-> valeur", answer)
```

![Exercice 5 : en haut, les cinq couples et la zone de deux écarts types calculée avec eux, jusqu'à 12,51 N·m, qui contient encore 12,5 ; en bas, la zone calculée sans 12,5, de 7,83 à 8,27 N·m, très étroite](img/etyp-couples.svg)

**Sur le graphe.**

- **En haut.** La valeur 12,5 élargit la zone jusqu'à elle : elle s'y cache.
- **En bas.** Sans elle, la zone se resserre autour des quatre bonnes mesures.
- **Interprétation.** L'écart type est sensible aux valeurs aberrantes ; la médiane et les quartiles y résistent mieux.

## Exercice 6 — Choisir une machine avec l'écart type

**Difficulté : 4/5**

**Énoncé.** Une cote de 40,00 ± 0,10 mm peut être usinée sur deux machines. On mesure cinq pièces de chacune, en mm.

- **Machine A.** 40,02 · 39,97 · 40,01 · 39,99 · 40,01.
- **Machine B.** 40,09 · 39,92 · 40,05 · 39,98 · 40,06.

Règle de l'atelier : presque toutes les pièces d'une machine sont à moins de **trois** écarts types de sa moyenne.

1. Les dix pièces mesurées sont-elles dans la tolérance ?
2. Calculer la moyenne et l'écart type de chaque machine.
3. Calculer la zone de trois écarts types de chaque machine.
4. Quelle machine faut-il choisir ? Justifier.

**Solution**

1. **Oui.** Toutes les mesures sont entre 39,90 et 40,10 mm. Mais celles de B frôlent les deux limites : 39,92 et 40,09.
2. **Moyennes et écarts types.**
   - **Machine A.** La moyenne est 40,00 mm. La somme des carrés des écarts vaut 0,0016 mm² :

     $$\sigma_A = \sqrt{\frac{0{,}0016}{5}} \approx 0{,}018 \text{ mm}$$

   - **Machine B.** La moyenne est 40,02 mm. Les écarts sont +0,07 ; −0,10 ; +0,03 ; −0,04 ; +0,04, et la somme de leurs carrés vaut 0,0190 mm² :

     $$\sigma_B = \sqrt{\frac{0{,}0190}{5}} \approx 0{,}062 \text{ mm}$$

3. **Zones de trois écarts types.** On garde les valeurs exactes des écarts types jusqu'au bout.
   - **Machine A.** De 39,946 à 40,054 mm.
   - **Machine B.** De 39,835 à 40,205 mm.
4. **La machine A.** Sa zone tient dans la tolérance. Celle de B dépasse des deux côtés : elle produira des pièces trop petites et des pièces trop grandes.

![Les mesures des machines A et B sur une droite de 39,80 à 40,22 mm, avec les limites de tolérance 39,90 et 40,10 en rouge : la zone de trois écarts types de A (39,946 à 40,054) est dans la tolérance, celle de B (39,835 à 40,205) déborde des deux côtés](img/desc-graphe-ex3.svg)

**Sur le graphe.**

- **Traits rouges.** Ce sont les limites de tolérance, 39,90 et 40,10 mm.
- **Machine A.** Sa zone reste loin des limites.
- **Machine B.** Sa zone traverse les deux traits rouges.
- **Interprétation.** Cinq bonnes pièces ne suffisent pas à choisir : l'écart type prévoit les futures pièces refusées.

**Décision : on usine la cote 40,00 ± 0,10 mm sur la machine A ; on fait contrôler la machine B avant de lui confier une cote précise.**

## Exercice 7 — Régler la machine au moindre coût (exercice pivot : production)

**Difficulté : 5/5**

**Énoncé.** Une machine produit des axes de cote 10,00 mm. On mesure quatre axes : 10,01 · 10,02 · 10,04 · 10,05 mm. Leurs écarts à la cote sont donc $x$ = 1 ; 2 ; 4 ; 5 centièmes de millimètre.

![Exercice 7 : un axe cylindrique vu de côté, de diamètre prévu 10,00 mm, et les quatre diamètres mesurés, 10,01 ; 10,02 ; 10,04 et 10,05 mm](img/etyp-axe.svg)

Plus un axe s'éloigne de la cote, plus il s'use vite. L'entreprise estime ce coût à 0,02 € par axe, multiplié par le **carré** de l'écart en centièmes.

Le régleur peut corriger la machine : tous les écarts diminuent alors du même nombre $r$, en centièmes.

**Rappel.** Une [fonction du second degré](../fil-1-linearite/fonctions-reference-second-degre.md) écrite $f(r) = (r - \alpha)^2 + \beta$ a pour courbe une parabole. Son minimum est $\beta$, atteint pour $r = \alpha$.

1. Calculer la moyenne et la variance des quatre écarts $x$.
2. On note $f(r)$ la moyenne des carrés $(x - r)^2$ des quatre axes.
   - Développer $(1 - r)^2$, $(2 - r)^2$, $(4 - r)^2$ et $(5 - r)^2$.
   - Additionner les quatre résultats, puis diviser par 4. Montrer que $f(r) = r^2 - 6r + 11{,}5$.
3. Montrer que $f(r) = (r - 3)^2 + 2{,}5$.
4. Quel réglage $r$ rend le coût le plus petit ?
5. Calculer le coût moyen par axe avant le réglage, puis après.
6. La machine produit 400 axes par jour. Calculer l'économie par jour.

**Solution**

1. **Moyenne et variance.** La somme des écarts est 12 : la moyenne est 3 centièmes. Les écarts à 3 sont −2 ; −1 ; 1 ; 2 :

   $$V = \frac{4 + 1 + 1 + 4}{4} = 2{,}5$$

2. **Expression de $f(r)$.** On développe chaque carré.
   - $(1 - r)^2 = 1 - 2r + r^2$
   - $(2 - r)^2 = 4 - 4r + r^2$
   - $(4 - r)^2 = 16 - 8r + r^2$
   - $(5 - r)^2 = 25 - 10r + r^2$

   On additionne les quatre lignes, puis on divise par 4 :

   $$f(r) = \frac{46 - 24r + 4r^2}{4} = r^2 - 6r + 11{,}5$$

3. **Autre écriture.** On développe $(r - 3)^2 + 2{,}5$ et on obtient $r^2 - 6r + 9 + 2{,}5$, donc $r^2 - 6r + 11{,}5$. C'est bien $f(r)$.
4. **Réglage $r = 3$ centièmes.** Le carré $(r - 3)^2$ est positif ou nul, et il vaut 0 seulement pour $r = 3$. Le minimum est 2,5 : la **variance**.
5. **Coût par axe.**
   - **Avant.** Sans réglage, $r = 0$ et $f(0) = 11{,}5$ : le coût est $0{,}02 \times 11{,}5 = 0{,}23$ €.
   - **Après.** $f(3) = 2{,}5$ : le coût est $0{,}02 \times 2{,}5 = 0{,}05$ €.
6. **Économie.** $400 \times (0{,}23 - 0{,}05) = 72$ € par jour.

::: demonstration La moyenne est le réglage qui rend les carrés les plus petits

**Données.** $n$ valeurs $x_1, \ldots, x_n$, de moyenne $\bar{x}$ et de variance $V$ ; la fonction $f$ qui donne, pour chaque nombre $r$, la moyenne des carrés $(x_i - r)^2$.

**On cherche.** Le nombre $r$ qui rend $f(r)$ le plus petit possible, pour n'importe quelle série.

**Raisonnement.** Démonstration directe : on fait apparaître la moyenne dans chaque écart, puis on lit le minimum.

**Étape 1, écrire $f$ avec la moyenne.** On part de l'écart de $x_i$ à $r$ et on passe par $\bar{x}$.

:::: calcul La moyenne des carrés autour de r
- [4] On ajoute et on retire $\bar{x}$ dans chaque écart :

  $$x_i - r = (x_i - \bar{x}) + (\bar{x} - r)$$

- [3] On élève au carré avec l'identité remarquable du carré d'une somme :

  $$(x_i - r)^2 = (x_i - \bar{x})^2 + 2\,(x_i - \bar{x})(\bar{x} - r) + (\bar{x} - r)^2$$

- [3] On fait la moyenne des $n$ égalités. La moyenne des écarts $x_i - \bar{x}$ est nulle, donc le terme du milieu disparaît.

- [1] Il reste la variance et un carré :

  $$f(r) = V + (\bar{x} - r)^2$$

::::

**Étape 2, trouver le minimum.** Un carré est positif ou nul, donc $f(r)$ est toujours supérieur ou égal à $V$. L'égalité a lieu quand ce carré est nul, donc pour $r = \bar{x}$.

**Conclusion.** Le meilleur réglage est $r = \bar{x}$, et la moyenne des carrés vaut alors $V$, dans l'unité des valeurs au carré. Régler la machine annule l'erreur de centrage ; seule la dispersion reste.

:::

**Avec Python.** Le programme essaie les réglages de 0 à 6 centièmes. Changez les écarts de la liste, puis relancez : le coût le plus bas est toujours près de la moyenne.

```python run
deviations = [1, 2, 4, 5]  # écarts à la cote, en centièmes de mm
unit_cost = 0.02           # euros par centième au carré


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


for setting in range(7):
    squares = [(x - setting) ** 2 for x in deviations]
    cost = unit_cost * sum(squares) / len(squares)
    print("réglage de", setting, ": coût", fr(cost), "€ par axe")
```

![Exercice 7 : la parabole de f(r) = (r − 3)² + 2,5 pour r de 0 à 6 centièmes ; elle part de 11,5 pour r = 0 et descend jusqu'à son minimum 2,5 pour r = 3](img/etyp-parabole.svg)

**Sur le graphe.**

- **Point rouge.** Sans réglage, la moyenne des carrés vaut 11,5.
- **Point vert.** Le sommet de la parabole est en $r = 3$ : c'est la moyenne des écarts.
- **Interprétation.** Même bien réglée, la machine garde une moyenne des carrés de 2,5 : c'est sa variance. Pour descendre plus bas, il faut réduire la dispersion. On change alors d'outil ou de machine, pas de réglage.

**Décision : on corrige la machine de 0,03 mm ; le coût passe de 0,23 € à 0,05 € par axe, soit 72 € économisés par jour.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Calculez l'écart type de la série 1 · 3 · 5 · 7. Donnez la valeur arrondie au dixième.
2. Un élève trouve un écart type de 12 minutes pour des trajets qui durent tous entre 10 et 18 minutes. Pourquoi est-ce impossible ?
3. Un professeur ajoute 2 points à toutes les notes d'une classe. Pour chacun de ces nombres, écrivez « change » ou « ne change pas » : la moyenne, l'écart type. Expliquez chaque réponse en une phrase.
4. Deux ascenseurs ont la même attente moyenne, 40 secondes. L'écart type est de 5 secondes pour le premier et de 20 secondes pour le second. Lequel choisissez-vous pour attendre rarement plus d'une minute ? Justifiez.
5. Cette question vient du cours de statistiques descriptives. Donnez la médiane de la série 8 · 3 · 10 · 5 · 4.

**Solution**

1. **Environ 2,2.** La moyenne est 4, les carrés des écarts sont 9, 1, 1 et 9. La variance est 20 divisé par 4, soit 5, et la racine de 5 vaut environ 2,2. À revoir : [La variance et l'écart type](#la-variance-et-l-ecart-type).
2. **L'écart type ne peut pas dépasser l'étendue.** Ici, l'étendue vaut au plus 8 minutes. À revoir : la vérification dans [La variance et l'écart type](#la-variance-et-l-ecart-type).
3. **La moyenne change, l'écart type ne change pas.** À revoir : [Changer d'unité ou de point de départ](#changer-d-unite-ou-de-point-de-depart).
   - **Moyenne.** Elle augmente de 2 points.
   - **Écart type.** Toutes les notes se décalent ensemble, donc leurs distances à la moyenne restent les mêmes.
4. **Le premier.** Une minute est à 20 secondes de la moyenne : quatre écarts types pour le premier ascenseur, un seul pour le second. À revoir : [Une distance typique à la moyenne](#une-distance-typique-a-la-moyenne).
5. **Médiane 5.** Rangées, les valeurs sont 3, 4, **5**, 8 et 10. À revoir : [statistiques descriptives](statistiques-descriptives.md).

## L'essentiel

- La variance, moyenne des carrés des écarts :
  - $\boldsymbol{V = \dfrac{\textbf{somme des } (x_i - \bar{x})^2}{n}}$
- L'écart type, dans l'unité des valeurs :
  - $\boldsymbol{\sigma = \sqrt{V}}$
- La formule rapide : moyenne des carrés, moins carré de la moyenne
- Un changement d'unité ou de point de départ :
  - $\boldsymbol{\sigma_y = |a|\,\sigma_x}$
- Un écart type est compris entre 0 et l'étendue ; il est sensible aux valeurs aberrantes.
- Image mentale : l'écart type est le côté du carré moyen.
- À quoi cela sert : comparer deux productions, choisir une machine, estimer une incertitude.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Mesurer la dispersion avec toutes les valeurs | écarts, carrés, moyenne, racine | Les formules, exercice 1 |
| Calculer un écart type dans un tableau | multiplier chaque carré par son effectif | Les formules, exercice 3 |
| Aller plus vite | moyenne des carrés − carré de la moyenne | La formule rapide |
| Éviter les décimales | compter en centièmes, à partir de la cote | Exercice 3 |
| Changer d'unité | multiplier $\sigma$ par la valeur absolue de $a$ ; ajouter un nombre ne change rien | Exercice 4 |
| Contrôler un résultat | $0 \leq \sigma \leq$ étendue, unité des valeurs | Les formules |
| Tester une valeur suspecte | recalculer sans elle | Exercice 5 |
| Résumer une série qui a des valeurs isolées | médiane et écart interquartile | Écart type ou quartiles ? |
| Choisir une machine | zone de trois écarts types dans la tolérance | Exercice 6 |
| Régler une machine | corriger de la moyenne des écarts à la cote | Exercice 7 |

# Ressources et liens

## Sources du cours

- [B. Patouille et J. Poix, *Statistique descriptive*, université de Bordeaux, 2016-2017](https://www.math.u-bordeaux.fr/~jbigot/Site/Enseignement_files/Statistique_Descriptive.pdf) : preuves « L'écart type est compris entre 0 et l'étendue » et « L'écart type après un changement d'unité ».
- [J.-P. Lenoir, *Statistique descriptive*, université Paris-Saclay](https://www.imo.universite-paris-saclay.fr/~pierre.pansu/web_ifips/Statistique_descriptive_ch1.pdf) : preuves « La moyenne des carrés moins le carré de la moyenne » et « La variance avec les effectifs ».

## Vidéos et liens

- [Ministère de l'Éducation nationale : résultats détaillés au brevet, données ouvertes](https://data.education.gouv.fr/explore/dataset/fr-en-resultats-detailles-au-dnb/information/)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer la variance et l'écart type, seconde](https://youtu.be/CiFoBkipJQk)
- [YouTube — écart type et variance (seconde)](https://www.youtube.com/results?search_query=%C3%A9cart+type+variance+seconde+cours)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
