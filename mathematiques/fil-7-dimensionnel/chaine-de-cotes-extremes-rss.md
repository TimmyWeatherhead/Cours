---
id: Timmy-MAT-DIM-CCOT-001
titre: Chaînes de cotes : le pire cas et la méthode statistique RSS
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, chaîne de cotes, tolérance, pire cas, RSS, Monte-Carlo, loi normale]
metiers: [Conception mécanique et calcul, Méthodes]
ordre: 2
resume: Le jeu entre deux pièces dépend de plusieurs cotes qui s'enchaînent. Si toutes tombent au pire en même temps, leurs tolérances s'additionnent. La méthode statistique RSS (racine de la somme des carrés) prévoit un jeu plus resserré et laisse plus de marge à la fabrication, avec un petit risque et à condition que les cotes soient indépendantes et bien centrées.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [cotes limites et tolérances](tolerances-cotes-limites.md) (2nde) · [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) (fil 4) · [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) (fil 2) · **Sert à** : [budget d'incertitude de mesure](incertitude-gum-budget.md) (BUT), [capabilité](../fil-4-statistiques/msp-capabilite.md) (fil 4)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · somme de deux variables aléatoires, linéarité de l'espérance, variance d'une somme de variables aléatoires indépendantes V(X + Y) = V(X) + V(Y), écart type ; simulation d'un échantillon (algorithmique) · la loi normale et la règle T = 6σ sont un approfondissement, hors programme de terminale générale (ni en spécialité ni en mathématiques complémentaires)

**À la fin de ce cours, vous saurez :**

- écrire l'équation d'une chaîne de cotes et ses valeurs extrêmes en pire cas (exercices 1 et 2) ;
- calculer une tolérance avec la méthode statistique et la comparer au pire cas (exercices 2 et 4) ;
- tester les hypothèses de cette méthode par une simulation (exercice 3) ;
- répartir une tolérance entre plusieurs cotes (exercices 5 et 6) ;
- choisir une méthode en chiffrant le risque et le coût (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un jeu qui dépend de plusieurs pièces

Dans un carter, un arbre est appuyé par son épaulement contre la paroi gauche. Entre le bout de l'arbre et le fond du logement, il doit rester un petit **jeu de fond** $L$, pour que l'arbre se dilate sans forcer.

Ce jeu n'est coté sur aucune pièce. Il résulte de deux cotes portées par deux pièces différentes : la longueur $A$ du logement, sur le carter, et la longueur $B$ de l'arbre.

<!-- zone-niveau equation-chaine : Seconde → Terminale -->
::: niveau Seconde
Les cotes se suivent comme les maillons d'une chaîne. Sur le dessin, la longueur $A$ du logement est faite de deux morceaux mis bout à bout : la longueur $B$ de l'arbre, puis le jeu $L$. On a donc $A = B + L$. Avec les valeurs du dessin, $80 = 76 + L$, d'où $L = 80 - 76 = 4$ mm : c'est la **valeur nominale** du jeu.

Pour que le calcul marche avec n'importe quelles valeurs de $A$ et de $B$, on isole $L$ en retranchant $B$ aux deux membres de $A = B + L$. On obtient l'équation de la cote fonctionnelle :
:::

::: niveau Première
Les cotes se suivent comme les maillons d'une chaîne. On part de la paroi gauche et l'on compte **positivement** une cote parcourue vers la droite, **négativement** une cote parcourue en retour.

- **Le parcours.** On avance de $A$, on revient de $L$, puis de $B$ : on retombe sur la paroi de départ.
- **L'équation.** Le déplacement total est donc nul : $A - L - B = 0$.
- **La valeur nominale.** Avec les valeurs du dessin, $80 - L - 76 = 0$, d'où $L = 4$ mm.

En isolant $L$, on obtient l'équation de la cote fonctionnelle :
:::

::: niveau Terminale
Les cotes se suivent comme les maillons d'une chaîne. On part d'une surface, on avance de $A$, on revient de $L$, puis de $B$ : on retombe sur la surface de départ. Cette boucle donne l'équation de la cote fonctionnelle :
:::

$$L = A - B$$

![Le jeu de fond : le logement du carter mesure A = 80 ± 0,1 mm, l'arbre, de l'épaulement au bout, B = 76 ± 0,15 mm ; le jeu L entre le bout de l'arbre et le fond du logement vaut L = A − B = 4 mm ; en bas, la chaîne : A vers la droite, B en retour, L ferme la boucle](img/chc-chaine.svg)

::: facile
Un arbre est dans un carter.
Il reste un petit espace au bout : le **jeu**.
Ce jeu dépend des cotes de plusieurs pièces.
On suit les cotes comme les maillons d'une **chaîne**.
On obtient une équation : $L = A - B$.
:::

## Deux réponses à la même question

Si $A$ et $B$ ont chacune leur tolérance, quelle est celle de $L$ ? Il y a deux façons de répondre.

<!-- zone-niveau pire-cas : Seconde → Terminale -->
::: niveau Seconde
**Première réponse, le pire cas.** On suppose que toutes les cotes tombent ensemble au bout le plus défavorable de leur intervalle. La cote $A = 80 \pm 0{,}1$ veut dire que $A$ est dans l'intervalle $[79{,}9\,;\,80{,}1]$, et la cote $B = 76 \pm 0{,}15$ que $B$ est dans $[75{,}85\,;\,76{,}15]$.

- **Le jeu le plus grand.** Le logement est le plus long et l'arbre le plus court : $L = 80{,}1 - 75{,}85 = 4{,}25$ mm.
- **Le jeu le plus petit.** Le logement est le plus court et l'arbre le plus long : $L = 79{,}9 - 76{,}15 = 3{,}75$ mm.

Le jeu est donc dans l'intervalle $[3{,}75\,;\,4{,}25]$. C'est garanti à 100 %, dès que chaque pièce respecte sa tolérance. Mais c'est pessimiste : ces valeurs ne sont atteintes que si les deux pièces sont au pire en même temps.
:::

::: niveau Première
**Première réponse, le pire cas.** On suppose que toutes les cotes tombent ensemble au bout le plus défavorable de leur intervalle. Les cotes donnent deux encadrements : $79{,}9 \leq A \leq 80{,}1$ et $75{,}85 \leq B \leq 76{,}15$.

- **Encadrer $-B$.** Multiplier par $-1$ change le sens des inégalités : $-76{,}15 \leq -B \leq -75{,}85$.
- **Ajouter membre à membre.** $79{,}9 - 76{,}15 \leq A - B \leq 80{,}1 - 75{,}85$, soit $3{,}75 \leq L \leq 4{,}25$.

Ce résultat est garanti à 100 % si chaque pièce respecte sa tolérance. Il est pessimiste : les bornes ne sont atteintes que si les deux pièces sont au pire en même temps.
:::

::: niveau Terminale
- Le **pire cas** suppose que toutes les cotes tombent ensemble au bout le plus défavorable de leur intervalle. Le résultat est garanti à 100 % si chaque pièce respecte sa tolérance, mais il est pessimiste.
:::

<!-- zone-niveau methode-rss : Seconde → Terminale -->
::: niveau Seconde
**Deuxième réponse, la méthode statistique** de la racine de la somme des carrés (RSS), en anglais *root sum square*.

Le carter et l'arbre sont faits sur deux machines différentes : l'erreur de l'un n'a rien à voir avec l'erreur de l'autre. On dit que ces erreurs sont **indépendantes**. Il est alors très rare qu'un carter de 79,9 mm tombe justement sur un arbre de 76,15 mm.

- **Le calcul.** Ajouter les écarts 0,1 et 0,15 donnerait 0,25. On ajoute plutôt leurs carrés, puis on prend la racine carrée : $\sqrt{0{,}1^2 + 0{,}15^2} = \sqrt{0{,}0325} \approx 0{,}18$. C'est le calcul de l'hypoténuse d'un triangle rectangle de côtés 0,1 et 0,15, avec le théorème de Pythagore.
- **Le résultat.** Le jeu reste entre $4 - 0{,}18 = 3{,}82$ mm et $4 + 0{,}18 = 4{,}18$ mm pour environ 99,7 % des montages, si les machines sont bien réglées. L'intervalle est plus étroit que $[3{,}75\,;\,4{,}25]$.
- **D'où cela vient.** L'écart type d'une série, vu en Seconde, mesure la dispersion des valeurs autour de la moyenne. En Terminale, on admet cette propriété : pour des erreurs indépendantes, ce sont les **carrés** des écarts types qui s'ajoutent, pas les écarts types.
- **Le lien avec les tolérances.** On suppose que chaque écart toléré (ici 0,1 et 0,15) vaut 3 fois l'écart type de sa cote. Les carrés de ces écarts s'ajoutent alors de la même façon. La proportion de 99,7 % vient de la loi normale, hors programme du lycée général.
:::

::: niveau Première
**Deuxième réponse, la méthode statistique** de la racine de la somme des carrés (RSS), en anglais *root sum square*.

La cote d'une pièce prise au hasard dans la production est une **variable aléatoire**. Sa dispersion se mesure par sa variance et son écart type, vus en Première.

Le carter et l'arbre viennent de deux machines différentes : on suppose leurs erreurs **indépendantes**. Il est alors très rare qu'elles soient toutes les deux au pire en même temps.

- **La propriété.** En Terminale, on admet que les variances de deux variables indépendantes s'ajoutent. On en déduit que la variance de $A - B$ est $V(A) + V(B)$. Ce sont donc les carrés des écarts types qui s'ajoutent.
- **Le calcul.** On suppose que chaque tolérance vaut 6 fois l'écart type de sa cote. Alors les carrés des tolérances s'ajoutent de la même façon. La tolérance du jeu vaut donc $\sqrt{0{,}2^2 + 0{,}3^2} = \sqrt{0{,}13} \approx 0{,}36$ mm au lieu de $0{,}2 + 0{,}3 = 0{,}5$ mm. Centrée sur 4 mm, elle donne $L \approx 4 \pm 0{,}18$, soit un jeu entre $\approx 3{,}82$ et $\approx 4{,}18$ mm.
- **La promesse.** Cet intervalle plus étroit contient environ 99,7 % des jeux, si les cotes sont centrées sur leur valeur nominale. Cette proportion vient de la loi normale, hors programme du lycée général.
:::

::: niveau Terminale
- La **méthode statistique RSS** (*root sum square*, racine de la somme des carrés) suppose que les erreurs des cotes sont indépendantes. Il est alors très rare qu'elles soient toutes au pire en même temps.
- Elle prévoit un intervalle plus étroit, qui contient environ 99,7 % des jeux si les cotes sont centrées et suivent une loi normale. Ce n'est pas une garantie : environ 0,3 % des jeux en sortent.
:::

```mermaid
flowchart TB
    A["Cote A<br/>80 ± 0,1"] --> E["Équation<br/>L = A − B"]
    B["Cote B<br/>76 ± 0,15"] --> E
    E --> W["Pire cas :<br/>tolérances ajoutées"]
    E --> R["RSS : carrés<br/>ajoutés, racine"]
    W --> D["Comparer aux<br/>limites du jeu"]
    R --> D
```

::: facile
On cherche la tolérance du jeu.
1re méthode : le **pire cas**. Toutes les cotes sont au pire en même temps.
Cette méthode est sûre, mais sévère.
2e méthode : la **méthode statistique**.
Les cotes sont rarement toutes au pire en même temps.
Elle prévoit un jeu plus resserré.
Mais il y a un petit risque de se tromper.
:::

## Le vocabulaire

| Terme | Signification | Exemple |
|---|---|---|
| chaîne de cotes | suite de cotes qui relie deux surfaces | $A$ puis $B$ en retour |
| cote nominale | valeur visée, écrite sur le plan | 80 mm pour $A$ |
| tolérance | largeur de l'intervalle permis | $A = 80 \pm 0{,}1$ : 0,2 mm |
| cote fonctionnelle | cote utile au fonctionnement, résultat de la chaîne | jeu de fond $L$ |
| équation de la chaîne | $L$ écrite avec les cotes de la chaîne et leurs signes | $L = A - B$ |
| pire cas | toutes les cotes à leur limite défavorable | $L$ de 3,75 à 4,25 mm |
| centrage | la moyenne des pièces fabriquées est la cote nominale | des carters de 80 mm en moyenne |
| RSS | tolérances combinées par la racine de la somme des carrés | $L$ de ≈ 3,82 à ≈ 4,18 mm |
| indépendance | l'erreur d'une cote ne dit rien sur celle de l'autre | carter et arbre faits sur deux machines |

> **À retenir** :
>
> - **D'abord l'équation.** On suit la chaîne de surface en surface.
> - **Pire cas.** Les tolérances s'additionnent, même quand une cote est soustraite.
> - **RSS.** On additionne les carrés, puis on prend la racine. Le résultat est plus étroit, mais il suppose des cotes indépendantes et centrées.

::: facile
La **cote nominale** est la valeur visée.
La **tolérance** est la largeur permise autour de cette valeur.
La **cote fonctionnelle** est le résultat de la chaîne.
Ici, c'est le jeu.
2 erreurs sont **indépendantes** si elles ont des causes différentes.
:::

# Les formules

## Le pire cas : les tolérances s'additionnent

Pour $L = A - B$, le jeu est le plus grand quand $A$ est au maximum et $B$ au minimum, et le plus petit dans le cas inverse :

$$L_{\max} = A_{\max} - B_{\min} = 80{,}1 - 75{,}85 = 4{,}25$$

$$L_{\min} = A_{\min} - B_{\max} = 79{,}9 - 76{,}15 = 3{,}75$$

La largeur de l'intervalle de $L$ est la somme des largeurs :

$$T_L = L_{\max} - L_{\min} = (A_{\max} - A_{\min}) + (B_{\max} - B_{\min}) = T_A + T_B$$

$$T_L = 0{,}2 + 0{,}3 = 0{,}5 \text{ mm}$$

Pour une chaîne de $n$ cotes, ajoutées ou soustraites, de tolérances $T_1, \dots, T_n$ :

$$T_L = \sum_{i=1}^{n} T_i$$

Le signe $\sum$ (« somme ») veut dire que l'on additionne toutes les tolérances, de $T_1$ à $T_n$.

::: demonstration Les tolérances s'additionnent, même pour une cote soustraite

**Données.** Des cotes $X_1, \dots, X_n$. Chaque $X_i$ va de $m_i$ (minimum) à $M_i$ (maximum), et sa tolérance est $T_i = M_i - m_i$. Le jeu $L$ est la somme des cotes, chacune avec un signe plus ou un signe moins.

**On cherche.** La tolérance $T_L = L_{\max} - L_{\min}$.

**Raisonnement.** Raisonnement par disjonction de cas : on regarde ce que chaque cote apporte au jeu, selon son signe. En pire cas, chaque cote peut prendre toutes les valeurs de son intervalle, sans tenir compte des autres.

**Étape 1, une cote ajoutée.** Elle apporte $X_i$, qui va de $m_i$ à $M_i$. Entre son apport le plus petit et son apport le plus grand, l'écart est :

$$M_i - m_i = T_i$$

**Étape 2, une cote soustraite.** Elle apporte $-X_i$. Multiplier par $-1$ change le sens des inégalités, donc cet apport va de $-M_i$ à $-m_i$. L'écart est :

$$-m_i - (-M_i) = M_i - m_i = T_i$$

**Étape 3, toute la chaîne.** $L_{\max}$ est la somme des plus grands apports, $L_{\min}$ celle des plus petits. Leur différence est la somme des écarts :

$$L_{\max} - L_{\min} = T_1 + T_2 + \dots + T_n$$

**Conclusion.** En pire cas, la tolérance du jeu est la somme des tolérances, dans l'unité des cotes (mm).

**Source.** [Fritz Scholz, *Tolerance Stack Analysis Methods*, site de l'université de Washington, 1995, partie « Arithmetic Tolerance Stack (Worst Case) » (en anglais)](https://faculty.washington.edu/fscholz/DATAFILES498B2008/TOLSTACK.pdf)

:::

**Ce que cela représente.**

- **Données.** $A = 80 \pm 0{,}1$ et $B = 76 \pm 0{,}15$, donc $T_A = 0{,}2$ et $T_B = 0{,}3$.
- **Méthode.** On écrit $L_{\max} - L_{\min}$ et on regroupe : $T_L = T_A + T_B$.
- **Résultat.** $T_L = 0{,}5$ mm, soit $L \in [3{,}75\,;\,4{,}25]$.
- **Interprétation.** Soustraire $B$ ne retire rien à la largeur. Un $B$ trop court augmente $L$, un $B$ trop long le diminue : les deux sens comptent.

![Pire cas : L = A − B ; L est le plus grand avec A au maximum (80,1) et B au minimum (75,85), soit 4,25 ; le plus petit avec A au minimum (79,9) et B au maximum (76,15), soit 3,75 ; les largeurs s'ajoutent : 0,2 + 0,3 = 0,5 mm](img/chc-pirecas.svg)

## La méthode RSS : les carrés s'additionnent

On voit maintenant $A$ et $B$ comme des **variables aléatoires** : la cote d'une pièce tirée au hasard dans la production. On note $V$ leur variance et $\sigma$ (« sigma ») leur écart type, racine carrée de la variance. Si elles sont indépendantes, ce sont les **variances** qui s'additionnent, pas les écarts types :

$$V(L) = V(A) + V(B) \quad \text{soit} \quad \sigma_L^2 = \sigma_A^2 + \sigma_B^2$$

::: demonstration La variance d'une différence

**Données.** $A$ et $B$ sont deux variables aléatoires indépendantes, et $L = A - B$.

**On cherche.** À exprimer la variance $V(L)$ avec $V(A)$ et $V(B)$.

**Raisonnement.** Démonstration directe à partir des propriétés de la variance vues en terminale.

**Étape 1, une somme.** On écrit $L$ comme une somme de deux variables indépendantes (si $A$ et $B$ sont indépendantes, $A$ et $-B$ le sont aussi) :

$$L = A + (-1) \times B$$

**Étape 2, les variances.** La variance d'une somme de variables indépendantes est la somme des variances (propriété admise en terminale) :

$$V(L) = V(A) + V(-B)$$

**Étape 3, le signe moins.** Multiplier une variable par un nombre multiplie sa variance par le carré de ce nombre. Ici, $(-1)^2 = 1$ :

$$V(-B) = (-1)^2 \, V(B) = V(B)$$

**Conclusion.** $V(A - B) = V(A) + V(B)$, en mm² pour des cotes en mm : même pour une différence, les variances s'additionnent.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de mathématiques de terminale générale*, sommes de variables aléatoires](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf) pour les deux propriétés. [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, partie « Variance d'une variable aléatoire »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) pour leur énoncé général.

:::

Pour passer aux tolérances, il faut une hypothèse de plus. On suppose que la tolérance de chaque cote vaut six écarts types, soit $\pm 3\sigma$ autour de la cote nominale : $T = 6\sigma$. C'est un choix courant, pas une loi : il dépend de la machine. On obtient la **règle RSS** :

$$T_L = \sqrt{T_A^2 + T_B^2}$$

Pour $n$ cotes indépendantes, ajoutées ou soustraites :

$$T_L = \sqrt{\sum_{i=1}^{n} T_i^2}$$

::: demonstration Des écarts types aux tolérances

**Données.** Des cotes indépendantes $X_1, \dots, X_n$, ajoutées ou soustraites pour former $L$. Chaque tolérance vaut six écarts types : $T_i = 6\sigma_i$. On convient aussi que $T_L = 6\sigma_L$.

**On cherche.** À exprimer $T_L$ avec les tolérances $T_i$.

**Raisonnement.** Démonstration directe : on additionne les variances, puis on remplace chaque écart type par la tolérance divisée par 6.

**Étape 1, les variances.** Un signe moins ne change pas la variance. Les cotes sont indépendantes, donc :

$$\sigma_L^2 = \sigma_1^2 + \sigma_2^2 + \dots + \sigma_n^2$$

**Étape 2, les tolérances.** On passe des écarts types aux tolérances.

:::: calcul Des écarts types aux tolérances
- [3] On part de $T = 6\sigma$, donc $\sigma = T / 6$. On remplace chaque écart type :

  $$\left(\frac{T_L}{6}\right)^2 = \left(\frac{T_1}{6}\right)^2 + \dots + \left(\frac{T_n}{6}\right)^2$$

- [4] Le carré d'un quotient est le quotient des carrés. On multiplie donc les deux membres par $6^2 = 36$.
- [2] Les 6 disparaissent :

  $$T_L^2 = T_1^2 + T_2^2 + \dots + T_n^2$$

- [4] Une tolérance est positive : on prend la racine carrée positive.
- [1] Résultat :

  $$T_L = \sqrt{T_1^2 + T_2^2 + \dots + T_n^2}$$

::::

**Conclusion.** Si toutes les tolérances valent le même nombre d'écarts types, la tolérance de $L$ est la racine de la somme des carrés, dans l'unité des cotes (mm).

**Source.** [Fritz Scholz, *Tolerance Stack Analysis Methods*, site de l'université de Washington, 1995, partie « Statistical Tolerancing With Normal Variation » (en anglais)](https://faculty.washington.edu/fscholz/DATAFILES498B2008/TOLSTACK.pdf)

:::

**Ce que cela représente.**

- **Données.** $T_A = 0{,}2$ mm et $T_B = 0{,}3$ mm, pour deux cotes indépendantes.
- **Méthode.** Le calcul est celui du théorème de [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) : $T_L^2 = 0{,}2^2 + 0{,}3^2 = 0{,}04 + 0{,}09 = 0{,}13$.
- **Résultat.** $T_L = \sqrt{0{,}13} \approx 0{,}36$ mm au lieu de 0,5.
- **Interprétation.** En pire cas, les deux écarts sont deux pas dans la même direction. Indépendants, ils sont comme deux pas à angle droit : on n'avance que de l'hypoténuse.

![Les écarts indépendants se combinent comme les côtés d'un triangle rectangle : à gauche, pire cas, les deux pas 0,2 et 0,3 sont dans le même sens, total 0,5 ; à droite, RSS, les pas sont à angle droit, l'hypoténuse vaut la racine de 0,2² + 0,3², soit ≈ 0,36](img/chc-rss.svg)

## Ce que promet la RSS

Cette partie est un approfondissement : elle utilise la [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md), étudiée après le bac. La RSS repose sur trois hypothèses :

- **Indépendance.** L'erreur d'une cote ne dit rien sur celle des autres.
- **Centrage.** La moyenne de chaque cote est sa valeur nominale.
- **Dispersion.** Chaque cote suit une loi normale, et sa tolérance vaut six écarts types.

Alors le jeu suit lui aussi une loi normale. On note $\mu_L$ (« mu ») sa moyenne, égale au jeu nominal :

$$P(\mu_L - 3\sigma_L \leq L \leq \mu_L + 3\sigma_L) \approx 0{,}997$$

::: demonstration Pourquoi 99,7 % des jeux

**Données.** $A$ et $B$ sont indépendantes et suivent des lois normales. Leurs moyennes sont leurs valeurs nominales $\mu_A$ et $\mu_B$, et $L = A - B$.

**On cherche.** La loi du jeu $L$, puis la probabilité que $L$ soit à moins de $3\sigma_L$ de sa moyenne.

**Raisonnement.** Démonstration directe : on trouve la loi de $L$, puis on utilise les repères de la loi normale.

**Étape 1, la moyenne.** L'espérance est linéaire :

$$\mu_L = E(A) - E(B) = \mu_A - \mu_B$$

**Étape 2, l'écart type.** Les variances s'additionnent, comme démontré plus haut :

$$\sigma_L = \sqrt{\sigma_A^2 + \sigma_B^2}$$

**Étape 3, la forme.** Une somme ou une différence de variables normales indépendantes est encore une variable normale : ce résultat est admis. Or toute variable normale est à moins de trois écarts types de sa moyenne avec une probabilité d'environ 0,997.

**Conclusion.** Environ 99,7 % des jeux, en mm, sont entre $\mu_L - 3\sigma_L$ et $\mu_L + 3\sigma_L$. Cet intervalle a pour largeur $6\sigma_L$ : c'est la tolérance RSS.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, partie « La loi normale »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

**Ce que cela représente.**

- **Données.** $T_L \approx 0{,}36$ mm et $\mu_L = 4$ mm.
- **Méthode.** L'écart type du jeu est sa tolérance divisée par 6 :

  $$\sigma_L = \frac{T_L}{6} \approx \frac{0{,}36}{6} = 0{,}06 \text{ mm}$$

- **Résultat.** $3\sigma_L \approx 0{,}18$ mm : environ 99,7 % des jeux sont entre 3,82 et 4,18 mm.
- **Interprétation.** Des jeux de 3,75 ou de 4,25 mm ne sont pas impossibles. Il faudrait pour cela que les deux pièces soient au pire en même temps, ce qui n'arrive presque jamais.

![Si chaque cote suit une loi normale centrée dont la tolérance couvre ± 3 écarts types, le jeu L suit une loi normale d'écart type ≈ 0,06 mm : 99,7 % des jeux sont entre ≈ 3,82 et ≈ 4,18 ; le pire cas, de 3,75 à 4,25, n'arrive presque jamais](img/chc-cloche.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $A$, $B$ | cotes de la chaîne | 80 ± 0,1 et 76 ± 0,15 mm |
| $L$ | cote fonctionnelle, résultat de la chaîne | jeu de fond, 4 mm |
| $T_i$ | tolérance de la cote $i$ (largeur totale) | 0,2 et 0,3 mm |
| $n$ | nombre de cotes de la chaîne | 2 cotes |
| $\sum T_i$ | tolérance de $L$ en pire cas | 0,5 mm |
| $\sqrt{\sum T_i^2}$ | tolérance de $L$ avec la méthode RSS | ≈ 0,36 mm |
| $V(L)$, $\sigma_L$ | variance et écart type du jeu | $\sigma_L$ ≈ 0,06 mm si $T = 6\sigma$ |
| $\mu_L$ | moyenne du jeu | 4 mm si les cotes sont centrées |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Cotes limites,<br/>tolérances (2nde)"] --> C["Chaînes de cotes,<br/>pire cas et RSS (Tle)"]
    N["Loi normale,<br/>variances (fil 4)"] --> C
    P["Pythagore<br/>(fil 2)"] --> C
    C --> G["Budget d'incertitude<br/>de mesure (BUT)"]
    C --> K["Capabilité<br/>(fil 4)"]
```

Le cours précédent calculait le jeu entre deux pièces seulement, par les [cotes limites](tolerances-cotes-limites.md). Ici, la chaîne peut compter autant de cotes que l'on veut, et la question devient : faut-il vraiment garantir le pire cas ?

La racine de la somme des carrés reviendra au maillon suivant. Le [budget d'incertitude](incertitude-gum-budget.md) combine de la même façon les sources d'erreur d'une **mesure**. La RSS suppose aussi que chaque cote est fabriquée centrée et sans trop de dispersion : c'est ce que mesure la [capabilité](../fil-4-statistiques/msp-capabilite.md) d'une machine.

# Exemple travaillé

**Le jeu de fond.** Le logement mesure $A = 80 \pm 0{,}1$ mm et l'arbre $B = 76 \pm 0{,}15$ mm. Le bureau d'études veut un jeu de fond d'au plus 4,2 mm. Le dessin est-il acceptable ?

**Étape 1, l'équation de la chaîne.** Sur le dessin de la chaîne :

$$L = A - B = 80 - 76 = 4 \text{ mm (valeur nominale)}$$

**Étape 2, les tolérances des cotes.** Une cote $\pm e$ a une tolérance $T = 2e$ :

$$T_A = 2 \times 0{,}1 = 0{,}2 \text{ mm} \qquad T_B = 2 \times 0{,}15 = 0{,}3 \text{ mm}$$

**Étape 3, le pire cas.**

$$T_L = 0{,}2 + 0{,}3 = 0{,}5 \text{ mm}$$

La moitié de cette tolérance va de chaque côté de 4 mm :

$$L = 4 \pm 0{,}25, \text{ soit de } 3{,}75 \text{ à } 4{,}25 \text{ mm}$$

**Étape 4, la méthode RSS.**

$$T_L = \sqrt{0{,}2^2 + 0{,}3^2} \approx 0{,}36 \text{ mm}$$

La moitié de cette tolérance va de chaque côté de 4 mm :

$$L \approx 4 \pm 0{,}18, \text{ soit de } \approx 3{,}82 \text{ à } \approx 4{,}18 \text{ mm}$$

**Étape 5, décider.** La réponse dépend de ce que veut dire « au plus 4,2 mm ».

- **Aucun dépassement permis** (sécurité, par exemple). On prend le pire cas. $L$ peut atteindre 4,25 mm, plus que 4,2 : le dessin est refusé.
- **Un petit risque accepté** (montage en série, contrôle final). On prend la RSS. L'intervalle prévu s'arrête à ≈ 4,18 mm : le dessin est accepté, si les cotes sont indépendantes et centrées.

**Étape 6, chiffrer le risque** (approfondissement). Avec la loi normale, le programme calcule la part des jeux au-dessus de 4,2 mm.

- **Tout est centré.** Elle vaut ≈ 0,04 %.
- **Les carters font en moyenne 80,05 mm au lieu de 80.** Elle monte à ≈ 0,63 % : le centrage compte beaucoup.

```python run
from math import sqrt
from statistics import NormalDist

LIMIT = 4.2  # mm, jeu maximal
SIGMA = sqrt(0.2 ** 2 + 0.3 ** 2) / 6  # mm, écart type du jeu

for housing_mean in (80, 80.05):  # mm, moyenne des carters
    clearance = NormalDist(housing_mean - 76, SIGMA)
    share = 100 * (1 - clearance.cdf(LIMIT))
    line = f"carters de {housing_mean} mm : {share:.2f} % au-dessus de 4.2"
    print(line.replace(".", ","))
```

![Exemple : sur l'axe du jeu L, le pire cas garantit de 3,75 à 4,25 mm (largeur 0,5) ; la méthode RSS donne de ≈ 3,82 à ≈ 4,18 mm (largeur ≈ 0,36) ; si le jeu doit rester sous 4,2, le pire cas refuse le dessin, la RSS l'accepte](img/chc-graphe-ex.svg)

**Sur le graphe.**

- **Barre rouge.** Le pire cas, de 3,75 à 4,25 mm, déborde à droite du trait vert de 4,2 mm.
- **Barre violette.** La RSS s'arrête juste avant, à ≈ 4,18 mm.
- **Interprétation.** Les deux barres sont centrées sur 4 mm, mais la violette est plus courte de $0{,}5 - 0{,}36 = 0{,}14$ mm. C'est assez pour passer sous la limite, avec le risque chiffré à l'étape 6.

# Pièges classiques

> **Piège classique** : soustraire les tolérances quand on soustrait les cotes.
>
> - **Copie fautive.** « $L = A - B$, avec $T_A = 0{,}3$ et $T_B = 0{,}2$, donc $T_L = 0{,}3 - 0{,}2 = 0{,}1$ mm. »
> - **Diagnostic.** Un $B$ trop court augmente le jeu, un $B$ trop long le diminue : la cote soustraite apporte aussi son incertitude.
> - **Correction.** En pire cas, $T_L = 0{,}3 + 0{,}2 = 0{,}5$ mm.

> **Piège n°2** : appliquer la RSS à des cotes liées.
>
> - **Copie fautive.** « J'empile deux cales coupées dans la même barre, de tolérance 0,2 mm chacune, donc $T = \sqrt{0{,}2^2 + 0{,}2^2} \approx 0{,}28$ mm. »
> - **Diagnostic.** Les deux cales ont la même épaisseur. Si l'une est trop épaisse, l'autre l'est aussi : leurs erreurs ne se compensent pas.
> - **Correction.** Les écarts s'ajoutent comme en pire cas : $T = 0{,}2 + 0{,}2 = 0{,}4$ mm.

> **Piège n°3** : oublier une cote de la chaîne.
>
> - **Copie fautive.** « Carter de 80 mm, arbre de 76 mm et rondelle de 2 mm : le jeu vaut $80 - 76 = 4$ mm. »
> - **Diagnostic.** La chaîne ne se referme pas : la rondelle manque.
> - **Correction.** On suit la chaîne de surface en surface, chaque cote une seule fois : $L = 80 - 76 - 2 = 2$ mm.

> **Piège n°4** : confondre l'écart $\pm e$ et la tolérance $T$.
>
> - **Copie fautive.** « $A = 80 \pm 0{,}1$ et $B = 76 \pm 0{,}15$, donc $T_L = \sqrt{0{,}1^2 + 0{,}15^2} \approx 0{,}18$ mm et $L = 4 \pm 0{,}09$. »
> - **Diagnostic.** Le calcul est fait avec les écarts : 0,18 est donc déjà un $\pm$, pas une largeur totale.
> - **Correction.** $L \approx 4 \pm 0{,}18$ mm, soit une tolérance $T_L \approx 0{,}36$ mm.

> **Piège n°5** : simplifier la racine d'une somme.
>
> - **Copie fautive.** « $\sqrt{0{,}2^2 + 0{,}3^2} = 0{,}2 + 0{,}3 = 0{,}5$ mm. La RSS ne change rien. »
> - **Diagnostic.** La racine d'une somme n'est pas la somme des racines.
> - **Correction.** On additionne d'abord : $\sqrt{0{,}04 + 0{,}09} = \sqrt{0{,}13} \approx 0{,}36$ mm.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La hauteur de trois plaques empilées

**Difficulté : 1/5**

**Énoncé.** On empile trois plaques d'épaisseurs $A = 20 \pm 0{,}05$, $B = 30 \pm 0{,}1$ et $C = 10 \pm 0{,}05$ (en mm). La hauteur de la pile est $H = A + B + C$.

1. Calculer la hauteur nominale de la pile.
2. En pire cas, entre quelles valeurs la hauteur peut-elle varier ? Quelle est sa tolérance ?

**Solution**

1. **La nominale.** $H = 20 + 30 + 10 = 60$ mm.
2. **Le pire cas.** $H_{\max} = 20{,}05 + 30{,}1 + 10{,}05 = 60{,}2$ mm et $H_{\min} = 19{,}95 + 29{,}9 + 9{,}95 = 59{,}8$ mm. La tolérance vaut $0{,}1 + 0{,}2 + 0{,}1 = 0{,}4$ mm.

::: demonstration

**Données.** $A = 20 \pm 0{,}05$, $B = 30 \pm 0{,}1$, $C = 10 \pm 0{,}05$ ; $H = A + B + C$.

**On cherche.** Les valeurs extrêmes de $H$ et sa tolérance $T_H$.

**Raisonnement.** Démonstration directe : dans une somme, $H$ est le plus grand quand chaque cote est au maximum, le plus petit quand chacune est au minimum.

**Étape 1, la hauteur maximale.**

$$H_{\max} = 20{,}05 + 30{,}1 + 10{,}05 = 60{,}2$$

**Étape 2, la hauteur minimale.**

$$H_{\min} = 19{,}95 + 29{,}9 + 9{,}95 = 59{,}8$$

**Étape 3, la tolérance.** C'est l'écart entre ces deux hauteurs :

$$T_H = 60{,}2 - 59{,}8 = 0{,}4$$

On retrouve la somme des trois tolérances : $0{,}1 + 0{,}2 + 0{,}1 = 0{,}4$.

**Conclusion.** La pile mesure $60 \pm 0{,}2$ mm en pire cas : entre 59,8 et 60,2 mm, avec une tolérance de 0,4 mm.

:::

```python run
# nominale, ± en mm
PLATES = {"A": (20.0, 0.05), "B": (30.0, 0.1), "C": (10.0, 0.05)}

nominal = sum(n for n, _ in PLATES.values())
high = sum(n + r for n, r in PLATES.values())
low = sum(n - r for n, r in PLATES.values())
print(f"hauteur nominale : {nominal:g} mm")
line = f"pire cas : de {low:.1f} à {high:.1f} mm, tolérance {high - low:.1f} mm"
print(line.replace(".", ","))
```

![Exercice 1 : trois plaques empilées A = 20 ± 0,05, B = 30 ± 0,1, C = 10 ± 0,05 ; hauteur H = A + B + C = 60 mm, entre 59,8 et 60,2 mm en pire cas, tolérance 0,4 mm](img/chc-empilage.svg)

**Sur le graphe.**

- **À droite.** Les trois cotes de la chaîne, l'une au-dessus de l'autre.
- **Flèche verte.** La hauteur $H$ va du bas de A au haut de C : c'est la somme des trois cotes.
- **Interprétation.** Dans une somme, toutes les tolérances s'ajoutent : la plaque B, la moins précise, pèse pour moitié dans les 0,4 mm.

## Exercice 2 — La distance entre deux trous

**Difficulté : 2/5**

Une plaque a une largeur $L = 100 \pm 0{,}2$ mm. Un trou est à $a = 25 \pm 0{,}1$ mm du bord gauche, un autre à $b = 40 \pm 0{,}1$ mm du bord droit. Dans cet exercice, $L$ est la largeur de la plaque, pas un jeu.

Quelle est la tolérance de la distance $d$ entre les axes des deux trous, en pire cas puis avec la méthode RSS ? Pour la RSS, on suppose les trois cotes indépendantes.

![Exercice 2 : plaque de largeur L = 100 ± 0,2 ; un trou à a = 25 ± 0,1 du bord gauche, un autre à b = 40 ± 0,1 du bord droit ; la distance entre trous vaut d = L − a − b = 35 mm](img/chc-graphe-ex1.svg)

**Solution**

La distance nominale vaut 35 mm. En pire cas, $d = 35 \pm 0{,}4$ ; avec la méthode RSS, $d \approx 35 \pm 0{,}245$ (en mm).

Si l'**entraxe**, la distance entre les axes, compte pour le montage, mieux vaut le coter directement, par exemple $d = 35 \pm 0{,}1$. Une cote directe n'hérite pas des tolérances des autres. On retire alors $a$ ou $b$ du plan, sinon la chaîne serait cotée deux fois.

::: demonstration

**Données.** $L = 100 \pm 0{,}2$, $a = 25 \pm 0{,}1$, $b = 40 \pm 0{,}1$, en mm.

**On cherche.** La tolérance $T_d$ selon les deux méthodes.

**Raisonnement.** Démonstration directe : on écrit la chaîne, puis on applique les deux règles.

La chaîne va du bord gauche au bord droit et se referme :

$$a + d + b = L$$

On isole $d$ en retranchant $a + b$ aux deux membres :

$$d = L - a - b = 100 - 25 - 40 = 35 \text{ mm}$$

Une cote $\pm e$ a une tolérance $2e$ :

$$T_L = 0{,}4, \quad T_a = 0{,}2, \quad T_b = 0{,}2$$

En pire cas, les trois tolérances s'additionnent :

$$T_d = 0{,}4 + 0{,}2 + 0{,}2 = 0{,}8 \text{ mm}$$

Avec la méthode RSS, on additionne les carrés :

$$T_d^2 = 0{,}4^2 + 0{,}2^2 + 0{,}2^2 = 0{,}24$$

On prend la racine carrée positive :

$$T_d = \sqrt{0{,}24} \approx 0{,}49 \text{ mm}$$

Une tolérance $T$ centrée correspond à $\pm T/2$ : $0{,}8 / 2 = 0{,}4$ et $\sqrt{0{,}24} / 2 \approx 0{,}245$.

**Conclusion.** $d = 35 \pm 0{,}4$ mm en pire cas et $d \approx 35 \pm 0{,}245$ mm avec la méthode RSS.

:::

```python run
from math import sqrt

PLATE_WIDTH = 100  # mm, nominal L
LEFT_HOLE_OFFSET = 25  # mm, nominal a
RIGHT_HOLE_OFFSET = 40  # mm, nominal b
TOLERANCES = {"L": 0.4, "a": 0.2, "b": 0.2}  # mm, T = 2e

distance = PLATE_WIDTH - LEFT_HOLE_OFFSET - RIGHT_HOLE_OFFSET
worst_case_tolerance = sum(TOLERANCES.values())
sum_of_squares = sum(tolerance ** 2 for tolerance in TOLERANCES.values())
rss_tolerance = sqrt(sum_of_squares)
worst_line = (f"pire cas : T = {worst_case_tolerance:.1f} mm, "
              f"soit d = {distance} ± {worst_case_tolerance / 2:.1f}")
rss_line = (f"RSS : T = {rss_tolerance:.2f} mm, "
            f"soit d = {distance} ± {rss_tolerance / 2:.3f}")
print(f"d nominale : {distance} mm")
print(worst_line.replace(".", ","))
print(rss_line.replace(".", ","))
```

**Sur le graphe.**

- **Cote bleue.** $L$ englobe toute la plaque.
- **Cotes orange.** $a$ et $b$ partent des deux bords.
- **Cote violette.** $d$ est entre les deux : elle n'est pas cotée, elle résulte des trois autres.
- **Interprétation.** Les deux bouts de $d$ dépendent de trois cotes à la fois : c'est pourquoi sa tolérance est large.

## Exercice 3 — Simuler 100 000 montages

**Difficulté : 3/5**

On suppose maintenant que chaque cote tombe **au hasard, uniformément**, dans son intervalle : $A$ entre 79,9 et 80,1, $B$ entre 75,85 et 76,15. Les deux cotes sont indépendantes. Simuler 100 000 montages avec un programme. Calculer l'écart type du jeu $L$ et la part des jeux qui sortent de l'intervalle RSS $4 \pm 0{,}18$.

**Solution**

Le programme affiche :

- un minimum de ≈ 3,75 mm et un maximum de ≈ 4,249 mm ;
- une moyenne de ≈ 4,0 mm et un écart type de ≈ 0,104 mm ;
- ≈ 8,3 % des jeux hors de $4 \pm 0{,}18$, au lieu de 0,3 %.

La règle RSS suppose des cotes en cloche, centrées et resserrées ($T = 6\sigma$). Des cotes étalées dans tout leur intervalle la mettent en défaut. Cette méthode de simulation, dite de **Monte-Carlo**, permet de tester n'importe quelle hypothèse de répartition.

::: demonstration L'écart type et la part exacts

**Données.** $A$ uniforme sur $[79{,}9\,;\,80{,}1]$, $B$ uniforme sur $[75{,}85\,;\,76{,}15]$, indépendantes, en mm.

**On cherche.** L'écart type du jeu et la part des jeux hors de $4 \pm 0{,}18$.

**Raisonnement.** Démonstration directe : on additionne les variances, en admettant la variance d'une loi uniforme (approfondissement), puis on compare des aires.

**Étape 1, les variances.** Une variable uniforme sur un intervalle de demi-largeur $e$ a pour variance (résultat admis) :

$$V = \frac{e^2}{3}$$

Pour $A$, $e = 0{,}1$ ; pour $B$, $e = 0{,}15$. Les variables sont indépendantes, donc :

$$V(L) = \frac{0{,}1^2}{3} + \frac{0{,}15^2}{3} = \frac{0{,}0325}{3}$$

L'écart type est la racine carrée de la variance :

$$\sigma_L = \sqrt{\frac{0{,}0325}{3}} \approx 0{,}104 \text{ mm}$$

On compare à l'écart type que suppose la RSS :

$$\frac{0{,}104}{0{,}06} \approx 1{,}7$$

**Étape 2, la part exacte.** On place $A$ en abscisse et $B$ en ordonnée. Les montages remplissent uniformément un rectangle de 0,2 sur 0,3, d'aire 0,06.

Le jeu dépasse 4,18 dans le coin où $A$ est grand et $B$ petit. Ce coin est un triangle rectangle isocèle. Les côtés de l'angle droit mesurent $4{,}25 - 4{,}18 = 0{,}07$. Le coin opposé, où le jeu passe sous 3,82, a la même aire. La part cherchée est le quotient des aires :

$$\frac{2 \times \frac{0{,}07^2}{2}}{0{,}06} = \frac{0{,}0049}{0{,}06} \approx 0{,}082$$

**Conclusion.** Avec des cotes uniformes, $\sigma_L \approx 0{,}104$ mm, environ 1,7 fois l'écart type de ≈ 0,06 mm supposé par la RSS. La part exacte hors de $4 \pm 0{,}18$ est ≈ 8,2 %. La simulation donne ≈ 8,3 % : l'écart vient du hasard des tirages.

:::

```python run
import random
import statistics

SEED = 1
ASSEMBLY_COUNT = 100_000
HOUSING_NOMINAL = 80  # mm, A
HOUSING_DEVIATION = 0.1  # mm, A = 80 ± 0.1
SHAFT_NOMINAL = 76  # mm, B
SHAFT_DEVIATION = 0.15  # mm, B = 76 ± 0.15
RSS_LOWER = 3.82  # mm, 4 - 0.18
RSS_UPPER = 4.18  # mm, 4 + 0.18
PERCENT = 100

rng = random.Random(SEED)
clearances = []
for _ in range(ASSEMBLY_COUNT):
    housing_error = rng.uniform(-HOUSING_DEVIATION, HOUSING_DEVIATION)
    shaft_error = rng.uniform(-SHAFT_DEVIATION, SHAFT_DEVIATION)
    housing = HOUSING_NOMINAL + housing_error
    shaft = SHAFT_NOMINAL + shaft_error
    clearances.append(housing - shaft)

def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


print("min :", fr(min(clearances), 2), " max :", fr(max(clearances), 3))
print("moyenne :", fr(statistics.mean(clearances), 1),
      " écart type :", fr(statistics.stdev(clearances), 3))
outside_count = sum(1 for clearance in clearances
                    if not RSS_LOWER <= clearance <= RSS_UPPER)
outside_share = outside_count / len(clearances)
print("hors de 4 ± 0,18 :", fr(PERCENT * outside_share, 1), "%")
```

![Exercice 3 : histogramme de 100 000 jeux simulés avec des cotes réparties uniformément dans leurs tolérances : un trapèze de 3,75 à 4,25 mm, écart type ≈ 0,104 mm ; ≈ 8,3 % des jeux sortent de 4 ± 0,18, l'intervalle RSS qui supposait des lois normales](img/chc-graphe-ex2.svg)

**Sur le graphe.**

- **Forme.** L'histogramme n'est pas une cloche mais un trapèze, plat au milieu et en pente sur les bords.
- **Pentes rouges.** Elles débordent des traits violets de l'intervalle RSS.
- **Interprétation.** Ce sont les ≈ 8,3 % de jeux hors de $4 \pm 0{,}18$ : la promesse de la RSS ne tient pas.

## Exercice 4 — Quatre rondelles : pire cas ou RSS ?

**Difficulté : 3/5**

**Énoncé.** Un empilage comprend quatre rondelles de même cote, d'épaisseur $2 \pm 0{,}1$ mm. On suppose leurs épaisseurs indépendantes. On note $E$ l'épaisseur de la pile.

1. Quelle est la tolérance de $E$ en pire cas ?
2. Quelle est-elle avec la méthode RSS ?
3. Pour $n$ rondelles de tolérance $t$, comparer les deux méthodes. Que se passe-t-il quand $n$ grandit ?

**Solution**

1. **Pire cas.** Chaque rondelle a une tolérance de 0,2 mm : $T_E = 4 \times 0{,}2 = 0{,}8$ mm.
2. **RSS.** $T_E = \sqrt{4 \times 0{,}2^2} = \sqrt{0{,}16} = 0{,}4$ mm, deux fois moins.
3. **Cas général.** Pire cas : $n \, t$. RSS : $\sqrt{n \, t^2} = \sqrt{n} \, t$. Le rapport vaut $\sqrt{n}$ : plus la chaîne est longue, plus la méthode RSS laisse de marge.

::: demonstration

**Données.** $n$ cotes indépendantes de même tolérance $t$ ; $E$ est leur somme. Ici, $n = 4$ et $t = 0{,}2$ mm.

**On cherche.** La tolérance de $E$ selon les deux méthodes, et leur rapport.

**Raisonnement.** Démonstration directe : on applique les deux formules du cours à $n$ cotes égales, puis on remplace.

**Étape 1, le pire cas.** On additionne $n$ fois la même tolérance :

$$T_E = n \, t$$

**Étape 2, la méthode RSS.** On additionne $n$ fois le même carré, puis on factorise sous la racine ($t$ est positif) :

$$T_E = \sqrt{n \, t^2} = \sqrt{n} \times \sqrt{t^2} = \sqrt{n} \, t$$

**Étape 3, le rapport.** On simplifie par $t$, puis on utilise $n = \sqrt{n} \times \sqrt{n}$ :

$$\frac{n \, t}{\sqrt{n} \, t} = \sqrt{n}$$

**Étape 4, quatre rondelles.** On remplace dans les deux formules :

$$4 \times 0{,}2 = 0{,}8 \qquad \sqrt{4} \times 0{,}2 = 0{,}4$$

**Conclusion.** La pile tient en 0,8 mm en pire cas et en 0,4 mm avec la RSS. Pour $n$ cotes égales, la RSS divise la tolérance de la pile par $\sqrt{n}$ : le gain grandit avec la longueur de la chaîne.

:::

```python run
from math import sqrt

WASHER_TOL = 0.2      # mm, tolérance d'une rondelle

for count in (2, 4, 9, 16):
    worst = count * WASHER_TOL
    rss = sqrt(count * WASHER_TOL ** 2)
    line = (f"{count:2d} rondelles : pire cas {worst:.2f} mm, "
            f"RSS {rss:.2f} mm, rapport {worst / rss:.2f}")
    print(line.replace(".", ","))
```

![Exercice 4 : quatre rondelles de tolérance 0,2 mm ; en pire cas, la pile a une tolérance de 0,8 mm ; avec la méthode RSS, √(4 × 0,2²) = 0,4 mm, deux fois moins ; en général n × t contre √n × t](img/chc-quatre.svg)

**Sur le graphe.**

- **Barre rouge.** Les quatre tolérances bout à bout : 0,8 mm, comme si toutes les rondelles étaient au pire en même temps.
- **Barre verte.** La tolérance RSS, 0,4 mm : les écarts indépendants se compensent en partie.
- **Interprétation.** Avec 16 rondelles, le rapport passerait à 4 : sur les longues chaînes, le pire cas devient très pessimiste.

## Exercice 5 — Répartir une tolérance entre trois cotes

**Difficulté : 4/5**

**Énoncé.** Un jeu fonctionnel vaut $L = A - B - C$. Il doit avoir une tolérance $T_L = 0{,}3$ mm. La cote $A$, celle d'une pièce achetée, a une tolérance imposée $T_A = 0{,}2$ mm. On veut donner la même tolérance $t$ aux cotes $B$ et $C$. Les trois cotes sont indépendantes.

1. Quelle tolérance $t$ obtient-on en pire cas ?
2. Et avec la méthode RSS ?
3. Combien de fois la méthode RSS élargit-elle la tolérance de $B$ et $C$ ?

**Solution**

1. **Pire cas.** $0{,}2 + 2t = 0{,}3$, donc $t = 0{,}05$ mm, soit $\pm 0{,}025$.
2. **RSS.** $0{,}2^2 + 2t^2 = 0{,}3^2$, donc $t^2 = 0{,}025$ et $t \approx 0{,}158$ mm, soit environ $\pm 0{,}079$.
3. **Le gain.** $0{,}158 / 0{,}05 \approx 3{,}2$ : avec la RSS, B et C sont plus de trois fois moins serrées.

::: demonstration

**Données.** $L = A - B - C$ ; $T_L = 0{,}3$ ; $T_A = 0{,}2$ ; $T_B = T_C = t$.

**On cherche.** La valeur de $t$ selon les deux méthodes.

**Raisonnement.** Démonstration directe : on écrit l'équation de chaque méthode, puis on la résout en $t$, qui est positif.

**Étape 1, le pire cas.** Les tolérances s'additionnent :

$$0{,}2 + t + t = 0{,}3$$

On isole $t$ :

$$2t = 0{,}1 \qquad t = 0{,}05$$

**Étape 2, la méthode RSS.** Les carrés s'additionnent :

$$0{,}2^2 + t^2 + t^2 = 0{,}3^2$$

On isole $t^2$ :

$$2t^2 = 0{,}09 - 0{,}04 = 0{,}05 \qquad t^2 = 0{,}025$$

Une tolérance est positive :

$$t = \sqrt{0{,}025} \approx 0{,}158$$

**Étape 3, la comparaison.**

$$\frac{0{,}158}{0{,}05} \approx 3{,}2$$

**Conclusion.** En pire cas, B et C n'ont que 0,05 mm de tolérance chacune. Avec la méthode RSS, elles ont environ 0,158 mm, soit à peu près 3,2 fois plus.

:::

```python run
from math import sqrt

GAP_TOL = 0.3       # mm, tolérance voulue sur L
BOUGHT_TOL = 0.2    # mm, tolérance imposée de A
FREE_COUNT = 2      # cotes B et C, de même tolérance

worst = (GAP_TOL - BOUGHT_TOL) / FREE_COUNT
rss = sqrt((GAP_TOL ** 2 - BOUGHT_TOL ** 2) / FREE_COUNT)
print(f"pire cas : t = {worst:.3f} mm".replace(".", ","))
print(f"RSS : t = {rss:.3f} mm".replace(".", ","))
print(f"rapport : {rss / worst:.1f}".replace(".", ","))
check = sqrt(BOUGHT_TOL ** 2 + FREE_COUNT * rss ** 2)
print(f"contrôle RSS : {check:.3f} mm".replace(".", ","))
```

![Exercice 5 : L = A − B − C avec T_L = 0,3 mm et T_A = 0,2 mm ; en pire cas, B et C ont chacune 0,05 mm ; avec la méthode RSS, chacune ≈ 0,158 mm, environ 3 fois plus](img/chc-repartition.svg)

**Sur le graphe.**

- **Ligne rouge.** En pire cas, la cote A prend déjà 0,2 des 0,3 mm : il ne reste que deux petits morceaux de 0,05.
- **Ligne verte.** Avec la RSS, A ne prend que $0{,}04$ sur les $0{,}09$ du total des carrés : B et C gardent de larges tolérances.
- **Interprétation.** En RSS, on additionne des carrés : la tolérance la plus large pèse beaucoup, les petites comptent très peu. Pour resserrer un jeu, on commence donc par la cote la moins précise.

## Exercice 6 — Resserrer l'arbre

**Difficulté : 4/5**

Reprenons le jeu de fond $L = A - B$ de l'exemple travaillé. Le client exige maintenant un jeu d'au plus 4,15 mm, en visant toujours 4 mm. Le carter reste à $A = 80 \pm 0{,}1$ et l'arbre garde sa cote nominale de 76 mm.

1. Quelle tolérance $T_L$ faut-il pour le jeu ?
2. Quelle tolérance donner à l'arbre en pire cas ?
3. Et avec la méthode RSS, si les deux cotes sont indépendantes et centrées ?

**Solution**

1. $T_L = 0{,}3$ mm.
2. En pire cas, $B = 76 \pm 0{,}05$.
3. Avec la RSS, $B \approx 76 \pm 0{,}11$.

La RSS laisse à l'arbre une tolérance plus de deux fois plus large qu'en pire cas : il est plus facile à tourner. En contrepartie, il faut vérifier que les arbres sortent bien centrés et resserrés. Sinon, la promesse ne tient plus, comme le montre l'exercice 3.

::: demonstration

**Données.** $T_A = 0{,}2$ mm ; jeu visé 4 mm, au plus 4,15 mm.

**On cherche.** La tolérance $T_L$ du jeu, puis la plus grande tolérance $T_B$ de l'arbre selon chaque méthode.

**Raisonnement.** Démonstration directe : on écrit la condition de chaque méthode, on isole $T_B$, puis on remplace.

**Étape 1, le pire cas.** La somme des tolérances ne doit pas dépasser $T_L$. On retranche $T_A$ aux deux membres :

$$T_A + T_B \leq T_L \quad \text{donc} \quad T_B \leq T_L - T_A$$

**Étape 2, la méthode RSS.** La condition porte sur les carrés.

:::: calcul Isoler la tolérance de l'arbre
- [3] La racine de la somme des carrés ne dépasse pas $T_L$. Tout est positif, on peut donc comparer les carrés :

  $$T_A^2 + T_B^2 \leq T_L^2$$

- [2] On retranche $T_A^2$ aux deux membres :

  $$T_B^2 \leq T_L^2 - T_A^2$$

- [4] La fonction racine carrée est croissante sur $[0\,;\,+\infty[$ : elle garde l'ordre.
- [1] Résultat :

  $$T_B \leq \sqrt{T_L^2 - T_A^2}$$

::::

**Étape 3, la tolérance du jeu.** On note $e$ le dépassement permis au-dessus du jeu visé. Les deux méthodes donnent un intervalle centré, donc on compte autant de l'autre côté :

$$T_L = 2e$$

**Étape 4, remplacer.** Le dépassement permis est $4{,}15 - 4 = 0{,}15$ mm, donc :

$$T_L = 2 \times 0{,}15 = 0{,}3 \text{ mm}$$

En pire cas :

$$T_B \leq 0{,}3 - 0{,}2 = 0{,}1 \text{ mm}$$

Avec la méthode RSS :

$$T_B \leq \sqrt{0{,}3^2 - 0{,}2^2} = \sqrt{0{,}05} \approx 0{,}22 \text{ mm}$$

Une tolérance centrée $T_B$ s'écrit $\pm T_B / 2$, soit $\pm 0{,}05$ en pire cas et environ $\pm 0{,}11$ avec la RSS.

**Conclusion.** $T_L = 0{,}3$ mm. L'arbre doit être coté $76 \pm 0{,}05$ mm en pire cas ; il peut l'être $76 \pm 0{,}11$ mm avec la RSS.

:::

```python run
from math import sqrt

HOUSING_TOLERANCE = 0.2  # mm, T_A
MAX_CLEARANCE_DEVIATION = 0.15  # mm, 4.15 - 4
SHAFT_NOMINAL = 76  # mm

clearance_tolerance = 2 * MAX_CLEARANCE_DEVIATION
worst_case_shaft_tolerance = clearance_tolerance - HOUSING_TOLERANCE
shaft_tolerance_squared = clearance_tolerance ** 2 - HOUSING_TOLERANCE ** 2
rss_shaft_tolerance = sqrt(shaft_tolerance_squared)
lines = [
    f"T_L = {clearance_tolerance:.1f} mm",
    f"pire cas : T_B = {worst_case_shaft_tolerance:.1f} mm, "
    f"soit B = {SHAFT_NOMINAL} ± {worst_case_shaft_tolerance / 2:.2f}",
    f"RSS : T_B = {rss_shaft_tolerance:.2f} mm, "
    f"soit B = {SHAFT_NOMINAL} ± {rss_shaft_tolerance / 2:.2f}",
]
print("\n".join(lines).replace(".", ","))
```

![Exercice 6 : 1. le carter, l'arbre et le jeu de fond L = A − B. 2. Pour garder le jeu sous 4,15 mm en visant 4, la tolérance de l'arbre B passe de ± 0,15 à ± 0,05 en pire cas, mais seulement à ≈ ± 0,11 avec la méthode RSS](img/chc-graphe-ex3.svg)

**Sur le graphe.**

- **Barre grise.** La tolérance actuelle de l'arbre, ± 0,15 mm.
- **Barre rouge.** Trois fois plus courte : ± 0,05 mm, imposée par le pire cas.
- **Barre verte.** Plus de deux fois plus longue que la rouge : ≈ ± 0,11 mm, permise par la RSS.
- **Interprétation.** Le choix de la méthode change la précision demandée au tour, donc le coût de l'arbre.

## Exercice 7 — Pire cas ou RSS pour un carter de série ? (exercice pivot : cotation fonctionnelle)

**Difficulté : 5/5**

**Énoncé.** Un carter de cote intérieure $A = 100 \pm 0{,}15$ reçoit trois pièces $B = 40 \pm 0{,}15$, $C = 30 \pm 0{,}15$ et $D = 28 \pm 0{,}15$ (en mm). Le jeu $J = A - B - C - D$ doit rester entre 1,7 et 2,3 mm. L'atelier monte 200 carters par semaine ; un montage hors jeu doit être démonté, pour 150 €.

![Exercice 7 : carter A = 100 ± 0,15 contenant trois pièces B = 40 ± 0,15, C = 30 ± 0,15, D = 28 ± 0,15 ; jeu J = A − B − C − D = 2 mm, exigé entre 1,7 et 2,3 mm ; 200 montages par semaine](img/chc-boite.svg)

**Rappel.** [La loi binomiale](../fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : si $X$ compte les succès sur $n$ épreuves indépendantes de probabilité $p$, alors $P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}$ et $E(X) = n \, p$.

1. Calculer le jeu nominal, puis l'intervalle du jeu en pire cas. La cotation est-elle acceptable en pire cas ?
2. Les cotes sont indépendantes et centrées. Calculer la tolérance du jeu avec la méthode RSS. On admet, comme dans la section « Ce que promet la RSS », que 99,7 % des jeux sont alors dans $2 \pm 0{,}3$. Quelle est la probabilité $p$ qu'un montage soit **hors jeu**, c'est-à-dire hors de l'intervalle exigé ?
3. $X$ compte les montages hors jeu sur une semaine. On suppose les montages indépendants. Calculer $E(X)$, $P(X = 0)$ et la probabilité d'au moins un démontage.
4. Pour tenir le jeu en pire cas, il faudrait passer les quatre cotes à $\pm 0{,}075$, pour 3 € de plus par cote et par montage. Quelle solution coûte le moins cher ?

**Solution**

1. **Le pire cas.** $J = 100 - 40 - 30 - 28 = 2$ mm. Sa tolérance vaut $4 \times 0{,}3 = 1{,}2$ mm : $J \in [1{,}4 \,;\, 2{,}6]$, ce qui dépasse l'exigence $[1{,}7 \,;\, 2{,}3]$. Refusée en pire cas.
2. **La RSS.** $T_J = \sqrt{4 \times 0{,}3^2} = 0{,}6$ mm, soit $2 \pm 0{,}3$ : exactement l'exigence. La probabilité d'un montage hors jeu vaut $p = 1 - 0{,}997 = 0{,}003$.
3. **La semaine.** $X$ suit la loi binomiale $\mathcal{B}(200 \,;\, 0{,}003)$. $E(X) = 0{,}6$ démontage ; $P(X = 0) = 0{,}997^{200} \approx 0{,}548$ ; $P(X \geq 1) \approx 0{,}452$.
4. **Le coût.** Démontages : $0{,}6 \times 150 = 90$ € par semaine en moyenne. Resserrer : $4 \times 3 \times 200 = 2\,400$ € par semaine. Garder les tolérances $\pm 0{,}15$ coûte bien moins cher.

::: demonstration

**Données.** Quatre cotes indépendantes de tolérance 0,3 mm ; $J = A - B - C - D$ ; exigence $[1{,}7 \,;\, 2{,}3]$ ; 200 montages par semaine ; démontage 150 € ; resserrage 3 € par cote et par montage.

**On cherche.** L'intervalle du jeu selon les deux méthodes, la loi du nombre de démontages, puis le coût de chaque solution.

**Raisonnement.** Démonstration directe : on écrit chaque formule avec des lettres, puis on remplace. On note $t$ la tolérance de chaque cote, $N$ le nombre de montages et $p$ la probabilité d'un montage hors jeu.

**Étape 1, les deux tolérances.** Pour quatre cotes de même tolérance $t$, on a $4t$ en pire cas, et avec la méthode RSS :

$$\sqrt{t^2 + t^2 + t^2 + t^2} = \sqrt{4t^2} = 2t$$

**Étape 2, la loi du nombre de démontages.** Les $N$ montages sont indépendants, chacun hors jeu avec la probabilité $p$ : $X$ suit la loi binomiale $\mathcal{B}(N \,;\, p)$. Donc :

$$E(X) = N \, p \qquad P(X = 0) = (1 - p)^N$$

L'événement « au moins un démontage » est le contraire de « aucun démontage » :

$$P(X \geq 1) = 1 - (1 - p)^N$$

**Étape 3, remplacer pour le jeu.** Le jeu nominal est $100 - 40 - 30 - 28 = 2$ mm, et $t = 0{,}3$ mm :

$$4 \times 0{,}3 = 1{,}2 \qquad 2 \times 0{,}3 = 0{,}6$$

En pire cas, le jeu va de $2 - 0{,}6 = 1{,}4$ à $2 + 0{,}6 = 2{,}6$ : il sort de $[1{,}7 \,;\, 2{,}3]$. Avec la RSS, 99,7 % des jeux sont dans $2 \pm 0{,}3$, qui est l'intervalle exigé. Il reste $p = 1 - 0{,}997 = 0{,}003$.

**Étape 4, remplacer pour la semaine.** Avec 200 montages :

$$200 \times 0{,}003 = 0{,}6 \qquad 0{,}997^{200} \approx 0{,}548 \qquad 1 - 0{,}548 = 0{,}452$$

**Étape 5, les coûts moyens par semaine.** À gauche les démontages, à droite le resserrage des quatre cotes, en euros :

$$0{,}6 \times 150 = 90 \qquad 4 \times 3 \times 200 = 2\,400$$

**Conclusion.** Le pire cas refuse la cotation ; la méthode RSS l'accepte, avec 0,3 % de montages hors jeu. On attend en moyenne 0,6 démontage par semaine, soit 90 €. Resserrer coûterait 2 400 € par semaine : on garde $\pm 0{,}15$ mm.

:::

```python run
from math import comb, sqrt

COTE_TOL = 0.3            # mm, tolérance de chaque cote (± 0,15)
COTE_COUNT = 4            # A, B, C, D
NOMINAL_GAP = 100 - 40 - 30 - 28
INSIDE_3SIGMA = 0.997     # part des jeux dans ± 3σ
WEEKLY = 200              # montages par semaine
REWORK = 150              # € par démontage
TIGHTEN = 3               # € de plus par cote et par montage


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


worst = COTE_COUNT * COTE_TOL
rss = sqrt(COTE_COUNT * COTE_TOL ** 2)
for name, tolerance in (("pire cas", worst), ("RSS", rss)):
    low = NOMINAL_GAP - tolerance / 2
    high = NOMINAL_GAP + tolerance / 2
    print(f"{name} : {fr(low, 1)} à {fr(high, 1)} mm")

p = 1 - INSIDE_3SIGMA
for k in range(4):
    chance = comb(WEEKLY, k) * p ** k * (1 - p) ** (WEEKLY - k)
    print(f"P(X = {k}) ≈ {fr(chance)}")
print(f"E(X) = {fr(WEEKLY * p, 1)} ; P(X ≥ 1) ≈ {fr(1 - (1 - p) ** WEEKLY)}")
rework_cost = WEEKLY * p * REWORK
tightening_cost = COTE_COUNT * TIGHTEN * WEEKLY
costs = f"démontages : {rework_cost:.0f} € ; resserrage : {tightening_cost:,} €"
print(costs.replace(",", " "), "par semaine")
```

![Exercice 7 : en pire cas le jeu va de 1,4 à 2,6 mm et dépasse l'exigence de 1,7 à 2,3 ; avec la méthode RSS, 2 ± 0,3 (soit ± 3σ), 0,3 % de mauvais montages ; sur 200 montages, P(0) ≈ 0,548, P(1) ≈ 0,330, P(2) ≈ 0,099, P(3) ≈ 0,020 ; au moins un ≈ 0,452](img/chc-boite-graphe.svg)

**Sur le graphe.**

- **Barre rouge.** Le pire cas déborde de la zone verte des deux côtés : 1,4 à 2,6 mm.
- **Barre bleue.** La RSS remplit exactement la zone : environ 99,7 % des jeux y tombent. Il n'y a aucune marge si une cote se décentre.
- **Barres violettes.** Une semaine sur deux environ se passe sans démontage ; trois démontages ou plus restent rares.
- **Interprétation.** Resserrer les cotes supprimerait tout démontage. Mais cette protection coûterait 2 400 € par semaine, pour en éviter 90.

**Décision.**

- **Garder** les quatre cotes à ± 0,15 et accepter environ trois démontages en cinq semaines.
- **Surveiller** le centrage et la dispersion des pièces : la RSS suppose des cotes indépendantes, centrées et dispersées sur ± 3σ.
- **Changer d'avis** si un jeu hors limites met quelqu'un en danger : le pire cas s'impose alors, quel que soit le coût.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un logement mesure 50 ± 0,3 mm et la pièce qu'il reçoit 48 ± 0,4 mm. Entre quelles valeurs le jeu varie-t-il en pire cas ?
2. Même question avec la méthode RSS, si les deux cotes sont indépendantes et centrées.
3. On empile neuf plaques indépendantes, chacune de tolérance 0,1 mm. Quelle est la tolérance de la pile en pire cas, puis avec la RSS ?
4. Deux cales de tolérance 0,1 mm sont coupées dans la même barre : elles ont toujours la même épaisseur. On les empile. Quelle est la tolérance de la pile ?
5. Cette question vient du cours sur les cotes limites. Un arbre de 20 mm a pour écarts −0,02 et −0,05 mm. Quelle est sa tolérance ?

**Solution**

1. **De 1,3 à 2,7 mm.** Le jeu nominal est 2 mm. En pire cas, les écarts 0,3 et 0,4 s'ajoutent : ± 0,7. À revoir : [Le pire cas : les tolérances s'additionnent](#le-pire-cas-les-tolerances-s-additionnent).
2. **De 1,5 à 2,5 mm.** Les carrés 0,09 et 0,16 font 0,25, dont la racine est 0,5. À revoir : [La méthode RSS : les carrés s'additionnent](#la-methode-rss-les-carres-s-additionnent).
3. **0,9 mm, puis 0,3 mm.** En pire cas, on multiplie par 9 ; avec la RSS, par la racine de 9, c'est-à-dire 3. À revoir : [Exercice 4](#exercice-4-quatre-rondelles-pire-cas-ou-rss).
4. **0,2 mm.** Les erreurs ne sont pas indépendantes : elles s'ajoutent, et la RSS ne s'applique pas. À revoir : [Pièges classiques](#pieges-classiques), piège n°2.
5. **0,03 mm.** C'est la différence entre les deux écarts, une largeur toujours positive. À revoir : [Cotes limites et tolérances](tolerances-cotes-limites.md).

## L'essentiel

- On écrit d'abord l'équation de la chaîne, en suivant les surfaces jusqu'à refermer la boucle. Pour le jeu de fond :
  - $\boldsymbol{L = A - B}$
- En pire cas, les tolérances s'additionnent, même pour une cote soustraite :
  - $\boldsymbol{T_L = \sum T_i}$
- Avec la méthode RSS, ce sont les carrés qui s'additionnent :
  - $\boldsymbol{T_L = \sqrt{\sum T_i^2}}$
- La raison : les variances de cotes indépendantes s'additionnent, même pour une différence :
  - $\boldsymbol{V(A - B) = V(A) + V(B)}$
- La RSS suppose des cotes indépendantes, centrées et en cloche, dont la tolérance vaut six écarts types. Sinon, on simule (Monte-Carlo).
- Le pire cas garantit, la RSS accepte un petit risque : environ 0,3 % des jeux hors de l'intervalle.
- Image mentale : deux pas dans le même sens pour le pire cas, deux pas à angle droit pour la RSS.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Écrire la chaîne | boucle de surface en surface, un signe par sens de parcours | Ce que la notion représente |
| Garantir un jeu à 100 % | $T_L = \sum T_i$ | Les formules |
| Prévoir un jeu en série | $T_L = \sqrt{\sum T_i^2}$, cotes indépendantes et centrées | Les formules |
| Passer d'une cote $\pm e$ à sa tolérance | $T = 2e$ | Exemple travaillé |
| Juger un dessin | comparer l'intervalle du jeu à sa limite, selon le risque accepté | Exemple travaillé |
| Trouver une cote qui n'est pas sur le plan | refermer la chaîne, isoler la cote, additionner les tolérances | Exercice 2 |
| Tester une autre répartition | simulation de Monte-Carlo | Exercice 3 |
| Comparer les deux méthodes pour $n$ cotes de tolérance $t$ | $n \, t$ contre $\sqrt{n} \, t$ | Exercice 4 |
| Répartir une tolérance | résoudre $\sum T_i \leq T_L$ ou $\sum T_i^2 \leq T_L^2$ | Exercices 5 et 6 |
| Chiffrer le risque en série | probabilité $p$ par montage, loi binomiale sur la série | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de mathématiques de terminale générale*](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf) : variance d'une somme de variables indépendantes et du produit par un nombre.
- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : additivité des variances, combinaison de variables normales indépendantes, probabilité à moins de trois écarts types.
- [Fritz Scholz, *Tolerance Stack Analysis Methods*, site de l'université de Washington, 1995](https://faculty.washington.edu/fscholz/DATAFILES498B2008/TOLSTACK.pdf) (en anglais) : pire cas, méthode RSS et ses hypothèses.

## Vidéos et liens

- [Vidéo — chaîne « ESIX Cherbourg-GSI » : Cotations fonctionnelles (tracer une chaîne des cotes)](https://youtu.be/NdT56d1bI7A)
- [Vidéo — chaîne « PTSI 1 » : réaliser une chaîne de cotes associée à un jeu fonctionnel](https://youtu.be/OMIKNjxMqAo)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer espérance et variance d'une somme de variables aléatoires, terminale](https://youtu.be/19nVXFHbmjU)
- [YouTube — chaîne de cotes, cotation fonctionnelle](https://www.youtube.com/results?search_query=cha%C3%AEne+de+cotes+cotation+fonctionnelle)
- [YouTube — tolérancement statistique, méthode RSS](https://www.youtube.com/results?search_query=tol%C3%A9rancement+statistique+RSS+chaine+de+cotes)
- [YouTube — méthode de Monte-Carlo, simulation](https://www.youtube.com/results?search_query=m%C3%A9thode+de+Monte-Carlo+simulation+explication)
- [Tolerancement.com, chaînes de cotes](https://www.tolerancement.com/CF-Chaine_de_cote.htm)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
