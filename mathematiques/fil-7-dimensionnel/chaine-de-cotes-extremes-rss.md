---
id: Timmy-MAT-DIM-CCOT-001
titre: Chaînes de cotes : le pire cas et la méthode statistique RSS
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, chaîne de cotes, tolérance, pire cas, RSS, Monte-Carlo, loi normale]
ordre: 2
resume: Un jeu fonctionnel dépend de plusieurs cotes qui s'enchaînent. En pire cas, leurs tolérances s'additionnent ; avec la méthode statistique RSS, ce sont leurs carrés qui s'additionnent, ce qui laisse plus de marge à la fabrication, à condition que les cotes soient indépendantes.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [cotes limites et tolérances](tolerances-cotes-limites.md) (2nde) · [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) (fil 4) · [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) (fil 2) · **Sert à** : [incertitude de mesure, budget GUM](incertitude-gum-budget.md) (BUT), [capabilité](../fil-4-statistiques/msp-capabilite.md) (fil 4)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · somme de deux variables aléatoires, linéarité de l'espérance, variance d'une somme de variables aléatoires indépendantes V(X + Y) = V(X) + V(Y), écart type ; simulation d'un échantillon (algorithmique) · la loi normale et la règle T = 6σ sont un approfondissement, hors programme de terminale générale (ni en spécialité ni en mathématiques complémentaires)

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

- **Le parcours.** On avance de $A$, on revient de $L$, puis de $B$, et l'on retombe sur la paroi de départ.
- **L'équation.** Le déplacement total est donc nul : $A - L - B = 0$.
- **La valeur nominale.** Avec les valeurs du dessin, $80 - L - 76 = 0$, d'où $L = 4$ mm.

En isolant $L$, on obtient l'équation de la cote fonctionnelle :
:::

::: niveau Terminale
Les cotes se suivent comme les maillons d'une chaîne : on part d'une surface, on avance de $A$, on revient de $L$, puis de $B$, et l'on retombe sur la surface de départ. Cette boucle donne l'équation de la cote fonctionnelle :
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

Le jeu est donc dans l'intervalle $[3{,}75\,;\,4{,}25]$ : c'est garanti à 100 %, quelles que soient les pièces. Mais c'est pessimiste, car il faut que les deux pièces soient au pire en même temps.
:::

::: niveau Première
**Première réponse, le pire cas.** On suppose que toutes les cotes tombent ensemble au bout le plus défavorable de leur intervalle. Les cotes donnent deux encadrements : $79{,}9 \leq A \leq 80{,}1$ et $75{,}85 \leq B \leq 76{,}15$.

- **Encadrer $-B$.** Multiplier par $-1$ change le sens des inégalités : $-76{,}15 \leq -B \leq -75{,}85$.
- **Ajouter membre à membre.** $79{,}9 - 76{,}15 \leq A - B \leq 80{,}1 - 75{,}85$, soit $3{,}75 \leq L \leq 4{,}25$.

Ce résultat est garanti à 100 %, mais il est pessimiste : les bornes ne sont atteintes que si les deux pièces sont au pire en même temps.
:::

::: niveau Terminale
- Le **pire cas** suppose que toutes les cotes tombent ensemble au bout le plus défavorable de leur intervalle. Le résultat est garanti à 100 %, mais il est pessimiste.
:::

<!-- zone-niveau methode-rss : Seconde → Terminale -->
::: niveau Seconde
**Deuxième réponse, la méthode statistique RSS** (*root sum square*, « racine de la somme des carrés »).

Le carter et l'arbre sont faits sur deux machines différentes : l'erreur de l'un n'a rien à voir avec l'erreur de l'autre. On dit que ces erreurs sont **indépendantes**. Il est alors très rare qu'un carter de 79,9 mm tombe justement sur un arbre de 76,15 mm.

- **Le calcul.** Au lieu d'ajouter les écarts 0,1 et 0,15 (ce qui donne 0,25), on ajoute leurs carrés, puis on prend la racine carrée : $\sqrt{0{,}1^2 + 0{,}15^2} = \sqrt{0{,}0325} \approx 0{,}18$. C'est le calcul de l'hypoténuse d'un triangle rectangle de côtés 0,1 et 0,15, avec le théorème de Pythagore.
- **Le résultat.** Le jeu reste entre $4 - 0{,}18 \approx 3{,}82$ mm et $4 + 0{,}18 \approx 4{,}18$ mm pour 99,7 % des montages : l'intervalle est plus étroit que $[3{,}75\,;\,4{,}25]$.
- **D'où cela vient.** L'écart type d'une série, vu en Seconde, mesure la dispersion des valeurs autour de la moyenne. En Terminale, on verra (propriété admise) que, pour des erreurs indépendantes, ce sont les **carrés** des écarts types qui s'ajoutent, et non les écarts types eux-mêmes.
- **Le lien avec les tolérances.** Si chaque écart toléré (ici 0,1 et 0,15) vaut le même nombre de fois l'écart type de sa cote, les carrés de ces écarts s'ajoutent de la même façon : c'est le calcul ci-dessus. La proportion de 99,7 % vient de la loi normale, hors programme du lycée général.
:::

::: niveau Première
**Deuxième réponse, la méthode statistique RSS** (*root sum square*, « racine de la somme des carrés »).

On regarde la cote d'une pièce prise au hasard dans la production comme une **variable aléatoire** ; sa dispersion se mesure par sa variance et son écart type, vus en Première.

Le carter et l'arbre viennent de deux machines différentes : leurs erreurs sont **indépendantes**, et il est très rare qu'elles soient toutes les deux au pire en même temps.

- **La propriété.** En Terminale, on verra (propriété admise) que, pour deux variables aléatoires indépendantes, la variance de $A - B$ est la somme $V(A) + V(B)$ : ce sont les carrés des écarts types qui s'ajoutent, pas les écarts types.
- **Le calcul.** Si chaque tolérance vaut le même nombre de fois l'écart type de sa cote, les carrés des tolérances s'ajoutent de la même façon. La tolérance du jeu vaut donc $\sqrt{0{,}2^2 + 0{,}3^2} = \sqrt{0{,}13} \approx 0{,}36$ mm au lieu de $0{,}2 + 0{,}3 = 0{,}5$ mm. Centrée sur 4 mm, elle donne $L \approx 4 \pm 0{,}18$, soit un jeu entre $\approx 3{,}82$ et $\approx 4{,}18$ mm.
- **La promesse.** Cet intervalle plus étroit est garanti pour 99,7 % des montages ; cette proportion vient de la loi normale, hors programme du lycée général.
:::

::: niveau Terminale
- La **méthode statistique RSS** (*root sum square*, racine de la somme des carrés) suppose que les erreurs des cotes sont indépendantes : il est très rare qu'elles soient toutes au pire en même temps. Le résultat est un intervalle plus étroit, garanti pour 99,7 % des montages.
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
Cette méthode donne une tolérance plus large.
:::

## Le vocabulaire

| Terme | Signification | Exemple |
|---|---|---|
| chaîne de cotes | suite de cotes qui relie deux surfaces | $A$ puis $B$ en retour |
| cote fonctionnelle | cote utile au fonctionnement, résultat de la chaîne | jeu de fond $L$ |
| équation de la chaîne | $L$ écrite avec les cotes de la chaîne et leurs signes | $L = A - B$ |
| pire cas | toutes les cotes à leur limite défavorable | $L$ de 3,75 à 4,25 mm |
| RSS | tolérances combinées par la racine de la somme des carrés | $L$ de ≈ 3,82 à ≈ 4,18 mm |
| indépendance | les erreurs des cotes ont des causes différentes | carter et arbre faits sur deux machines |

> **À retenir** : on écrit d'abord l'équation de la chaîne. En pire cas, les tolérances s'additionnent, même quand une cote est soustraite. Avec la méthode RSS, on additionne leurs carrés puis on prend la racine : le résultat est plus étroit, mais il suppose des cotes indépendantes et centrées.

# Les formules

## Le pire cas : les tolérances s'additionnent

Pour $L = A - B$, $L$ est le plus grand quand $A$ est au maximum et $B$ au minimum, et le plus petit dans le cas inverse :

$$L_{\max} = A_{\max} - B_{\min} = 80{,}1 - 75{,}85 = 4{,}25$$

$$L_{\min} = A_{\min} - B_{\max} = 79{,}9 - 76{,}15 = 3{,}75$$

La largeur de l'intervalle de $L$ est la somme des largeurs :

$$T_L = L_{\max} - L_{\min} = (A_{\max} - A_{\min}) + (B_{\max} - B_{\min}) = T_A + T_B$$

$$T_L = 0{,}2 + 0{,}3 = 0{,}5 \text{ mm}$$

Pour une chaîne de $n$ cotes, avec des plus ou des moins :

$$T_L = \sum_{i=1}^{n} T_i$$

**Ce que cela représente.**

- **Données.** $A = 80 \pm 0{,}1$ et $B = 76 \pm 0{,}15$, donc $T_A = 0{,}2$ et $T_B = 0{,}3$.
- **Méthode.** On écrit $L_{\max} - L_{\min}$ et on regroupe : $T_L = T_A + T_B$.
- **Résultat.** $T_L = 0{,}5$ mm, soit $L \in [3{,}75\,;\,4{,}25]$.
- **Interprétation.** La soustraction de $B$ ne retire rien à la largeur : un $B$ trop court augmente $L$, un $B$ trop long le diminue, et les deux sens comptent.

![Pire cas : L = A − B ; L est le plus grand avec A au maximum (80,1) et B au minimum (75,85), soit 4,25 ; le plus petit avec A au minimum (79,9) et B au maximum (76,15), soit 3,75 ; les largeurs s'ajoutent : 0,2 + 0,3 = 0,5 mm](img/chc-pirecas.svg)

## La méthode RSS : les carrés s'additionnent

On voit maintenant $A$ et $B$ comme des **variables aléatoires** : la cote d'une pièce tirée au hasard dans la production. Si leurs erreurs sont indépendantes, ce ne sont pas les écarts types qui s'additionnent, mais leurs carrés, les **variances** :

$$V(L) = V(A) + V(B), \text{ soit } \sigma_L^2 = \sigma_A^2 + \sigma_B^2$$

::: demonstration La variance d'une différence

**Données.** $A$ et $B$ indépendantes, $L = A - B$.

**Raisonnement.** Démonstration directe à partir des propriétés de la variance vues en terminale.

On écrit $L$ comme une somme de deux variables indépendantes (si $A$ et $B$ sont indépendantes, $A$ et $-B$ le sont aussi) :

$$L = A + (-1) \times B$$

La variance d'une somme de variables indépendantes est la somme des variances (propriété admise en terminale) :

$$V(L) = V(A) + V(-B)$$

Multiplier une variable par $a$ multiplie sa variance par $a^2$, ici $(-1)^2 = 1$ :

$$V(-B) = (-1)^2 \, V(B) = V(B)$$

**Conclusion.** $V(A - B) = V(A) + V(B)$ : même pour une différence, les variances s'additionnent.

**Source.** [Programme de spécialité mathématiques de terminale, Éduscol, sommes de variables aléatoires : V(X + Y) = V(X) + V(Y) pour X et Y indépendantes (admise), V(aX) = a²V(X)](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf)

:::

En approfondissement, on suppose que chaque cote suit une loi normale centrée sur sa nominale, dont la tolérance couvre $\pm 3\sigma$, soit $T = 6\sigma$. On obtient la règle RSS :

$$T_L = \sqrt{T_A^2 + T_B^2}$$

:::: calcul Tolérance RSS du jeu de fond
- [4] On part de $T = 6\sigma$ pour chaque cote, donc $\sigma = T / 6$.
- [3] On remplace dans $\sigma_L^2 = \sigma_A^2 + \sigma_B^2$ :

  $$\left(\frac{T_L}{6}\right)^2 = \left(\frac{T_A}{6}\right)^2 + \left(\frac{T_B}{6}\right)^2$$

- [4] On multiplie les deux membres par $6^2 = 36$ :

  $$T_L^2 = T_A^2 + T_B^2$$

- [2] On remplace par les valeurs :

  $$T_L^2 = 0{,}2^2 + 0{,}3^2 = 0{,}04 + 0{,}09 = 0{,}13$$

- [4] Une tolérance est positive : on prend la racine carrée positive.
- [1] Résultat :

  $$T_L = \sqrt{0{,}13} \approx 0{,}36 \text{ mm}$$

::::

Pour $n$ cotes :

$$T_L = \sqrt{\sum_{i=1}^{n} T_i^2}$$

**Ce que cela représente.**

- **Données.** Deux écarts indépendants, de tailles 0,2 et 0,3.
- **Méthode.** C'est le théorème de [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) : $T_L^2 = T_A^2 + T_B^2$.
- **Résultat.** $T_L \approx 0{,}36$ mm au lieu de 0,5.
- **Interprétation.** En pire cas, les deux écarts sont deux pas dans la même direction. Indépendants, ils sont comme deux pas à angle droit : on n'avance que de l'hypoténuse.

![Les écarts indépendants se combinent comme les côtés d'un triangle rectangle : à gauche, pire cas, les deux pas 0,2 et 0,3 sont dans le même sens, total 0,5 ; à droite, RSS, les pas sont à angle droit, l'hypoténuse vaut la racine de 0,2² + 0,3², soit ≈ 0,36](img/chc-rss.svg)

## Ce que promet la RSS

Avec $T_L = 6\sigma_L$, l'écart type du jeu vaut :

$$\sigma_L \approx \frac{0{,}36}{6} = 0{,}06 \text{ mm}$$

En approfondissement, le jeu suit une [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) centrée sur 4 mm, et 99,7 % des montages ont un jeu entre :

$$4 - 3\sigma_L \approx 4 - 0{,}18 = 3{,}82 \text{ mm} \quad \text{et} \quad 4 + 3\sigma_L \approx 4 + 0{,}18 = 4{,}18 \text{ mm}$$

**Ce que cela représente.**

- **Données.** $T_L \approx 0{,}36$ mm, jeu centré sur 4 mm.
- **Méthode.** $\sigma_L = T_L / 6$, puis l'intervalle $4 \pm 3\sigma_L$.
- **Résultat.** $\sigma_L \approx 0{,}06$ mm et 99,7 % des jeux entre ≈ 3,82 et ≈ 4,18 mm.
- **Interprétation.** Les jeux de 3,75 ou de 4,25 mm ne sont pas impossibles, mais il faudrait que les deux pièces soient au pire en même temps : cela n'arrive presque jamais.

![Si chaque cote suit une loi normale centrée dont la tolérance couvre ± 3 écarts types, le jeu L suit une loi normale d'écart type ≈ 0,06 mm : 99,7 % des jeux sont entre ≈ 3,82 et ≈ 4,18 ; le pire cas, de 3,75 à 4,25, n'arrive presque jamais](img/chc-cloche.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $A$, $B$ | cotes de la chaîne | 80 ± 0,1 et 76 ± 0,15 mm |
| $L$ | cote fonctionnelle, résultat de la chaîne | jeu de fond, 4 mm |
| $T_i$ | tolérance de la cote $i$ (largeur totale) | 0,2 et 0,3 mm |
| $\sum T_i$ | tolérance de $L$ en pire cas | 0,5 mm |
| $\sqrt{\sum T_i^2}$ | tolérance de $L$ avec la méthode RSS | ≈ 0,36 mm |
| $\sigma_L$ | écart type du jeu, si $T = 6\sigma$ | ≈ 0,06 mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Cotes limites,<br/>tolérances (2nde)"] --> C["Chaînes de cotes,<br/>pire cas et RSS (Tle)"]
    N["Loi normale,<br/>variances (fil 4)"] --> C
    P["Pythagore<br/>(fil 2)"] --> C
    C --> G["Incertitude de<br/>mesure, GUM (BUT)"]
    C --> K["Capabilité<br/>(fil 4)"]
```

Le cours précédent calculait le jeu entre deux pièces seulement, par les [cotes limites](tolerances-cotes-limites.md). Ici, la chaîne peut compter autant de cotes que l'on veut, et la question devient : faut-il vraiment garantir le pire cas ?

La racine de la somme des carrés reviendra au maillon suivant. Le [budget d'incertitude GUM](incertitude-gum-budget.md) combine de la même façon les sources d'erreur d'une **mesure**. La RSS suppose aussi que chaque cote est fabriquée centrée et sans trop de dispersion : c'est ce que mesure la [capabilité](../fil-4-statistiques/msp-capabilite.md) d'une machine.

# Exemple travaillé

**Le jeu de fond.** Le logement mesure $A = 80 \pm 0{,}1$ mm et l'arbre $B = 76 \pm 0{,}15$ mm. Le bureau d'études veut un jeu de fond qui ne dépasse jamais 4,2 mm. Le dessin est-il acceptable ?

**Étape 1, l'équation de la chaîne.** Sur le dessin de la chaîne :

$$L = A - B = 80 - 76 = 4 \text{ mm (valeur nominale)}$$

**Étape 2, les tolérances des cotes.** Une cote $\pm e$ a une tolérance $T = 2e$ :

$$T_A = 2 \times 0{,}1 = 0{,}2 \text{ mm}$$

$$T_B = 2 \times 0{,}15 = 0{,}3 \text{ mm}$$

**Étape 3, le pire cas.**

$$T_L = 0{,}2 + 0{,}3 = 0{,}5 \text{ mm}$$

$$L = 4 \pm 0{,}25, \text{ soit de } 3{,}75 \text{ à } 4{,}25 \text{ mm}$$

**Étape 4, la méthode RSS.**

$$T_L = \sqrt{0{,}2^2 + 0{,}3^2} \approx 0{,}36 \text{ mm}$$

$$L \approx 4 \pm 0{,}18, \text{ soit de } \approx 3{,}82 \text{ à } \approx 4{,}18 \text{ mm}$$

**Étape 5, décider.** En pire cas, $L$ peut atteindre 4,25 mm, plus que 4,2 : le dessin est refusé. Avec la RSS, $L$ reste sous ≈ 4,18 mm dans 99,7 % des cas : le dessin est accepté, à condition que les pièces soient fabriquées centrées sur leur nominale.

![Exemple : sur l'axe du jeu L, le pire cas garantit de 3,75 à 4,25 mm (largeur 0,5) ; la méthode RSS donne de ≈ 3,82 à ≈ 4,18 mm (largeur ≈ 0,36) ; si le jeu doit rester sous 4,2, le pire cas refuse le dessin, la RSS l'accepte](img/chc-graphe-ex.svg)

**Sur le graphe.**

- **Barre rouge.** Le pire cas, de 3,75 à 4,25 mm, déborde à droite du trait vert de 4,2 mm.
- **Barre violette.** La RSS s'arrête juste avant, à ≈ 4,18 mm.
- **Interprétation.** Les deux barres sont centrées sur 4 mm, mais la violette est plus courte de $0{,}5 - 0{,}36 \approx 0{,}14$ mm : c'est assez pour accepter le dessin.

# Pièges classiques

> **Piège classique** : croire que la soustraction réduit la tolérance. Dans $L = A - B$, la tolérance de $L$ vaut $T_A + T_B$, comme pour une addition. Calculer $T_A - T_B$ donnerait 0,2 − 0,3 < 0 : une largeur négative, ce qui n'a pas de sens.

> **Piège n°2** : appliquer la RSS à des cotes qui ne sont pas indépendantes. Si deux cotes sont usinées dans le même réglage de machine, une même erreur les décale ensemble : leurs écarts s'ajoutent comme en pire cas. La RSS ne vaut que pour des erreurs de causes différentes (pièces, machines, lots distincts).

> **Piège n°3** : oublier une cote ou en compter une deux fois. Avant le calcul, suivre la chaîne de surface en surface et vérifier qu'elle se referme. Chaque cote doit apparaître une fois dans l'équation, avec son signe.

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

**Étape 3, la tolérance.** Elle vaut la somme des tolérances :

$$T_H = 60{,}2 - 59{,}8 = 0{,}1 + 0{,}2 + 0{,}1 = 0{,}4$$

**Conclusion.** La pile mesure $60 \pm 0{,}2$ mm en pire cas : entre 59,8 et 60,2 mm, avec une tolérance de 0,4 mm.

:::

```python run
PLATES = {"A": (20.0, 0.05), "B": (30.0, 0.1), "C": (10.0, 0.05)}   # nominale, ± en mm

nominal = sum(n for n, _ in PLATES.values())
high = sum(n + r for n, r in PLATES.values())
low = sum(n - r for n, r in PLATES.values())
print(f"hauteur nominale : {nominal:g} mm")
print(f"pire cas : de {low:.1f} à {high:.1f} mm, tolérance {high - low:.1f} mm".replace(".", ","))
```

![Exercice 1 : trois plaques empilées A = 20 ± 0,05, B = 30 ± 0,1, C = 10 ± 0,05 ; hauteur H = A + B + C = 60 mm, entre 59,8 et 60,2 mm en pire cas, tolérance 0,4 mm](img/chc-empilage.svg)

**Sur le graphe.**

- **À droite.** Les trois cotes de la chaîne, l'une au-dessus de l'autre.
- **Flèche verte.** La hauteur $H$ va du bas de A au haut de C : c'est la somme des trois cotes.
- **Interprétation.** Dans une somme, toutes les tolérances s'ajoutent : la plaque B, la moins précise, pèse pour moitié dans les 0,4 mm.

## Exercice 2 — La distance entre deux trous

**Difficulté : 2/5**

Une plaque a une largeur $L = 100 \pm 0{,}2$ mm. Un trou est à $a = 25 \pm 0{,}1$ mm du bord gauche, un autre à $b = 40 \pm 0{,}1$ mm du bord droit. Quelle est la tolérance de la distance $d$ entre les deux trous, en pire cas puis avec la méthode RSS ?

![Exercice 2 : plaque de largeur L = 100 ± 0,2 ; un trou à a = 25 ± 0,1 du bord gauche, un autre à b = 40 ± 0,1 du bord droit ; la distance entre trous vaut d = L − a − b = 35 mm](img/chc-graphe-ex1.svg)

**Solution**

La distance nominale vaut 35 mm. En pire cas, $d = 35 \pm 0{,}4$ ; avec la méthode RSS, $d \approx 35 \pm 0{,}245$.

Si l'entraxe des trous compte pour le montage, mieux vaut le coter directement, par exemple $d = 35 \pm 0{,}1$ : une cote directe n'hérite pas des tolérances des trois autres.

::: demonstration

**Données.** $L = 100 \pm 0{,}2$, $a = 25 \pm 0{,}1$, $b = 40 \pm 0{,}1$.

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
print(f"d nominale : {distance} mm")
print(f"pire cas : T = {worst_case_tolerance:.1f} mm, "
      f"soit d = {distance} ± {worst_case_tolerance / 2:.1f}")
print(f"RSS : T = {rss_tolerance:.2f} mm, "
      f"soit d = {distance} ± {rss_tolerance / 2:.3f}")
```

**Sur le graphe.**

- **Cote bleue.** $L$ englobe toute la plaque.
- **Cotes orange.** $a$ et $b$ partent des deux bords.
- **Cote violette.** $d$ est coincée entre elles et n'est portée par aucune surface.
- **Interprétation.** Les deux bouts de $d$ dépendent de trois cotes à la fois : c'est pourquoi sa tolérance est large.

## Exercice 3 — Simuler 100 000 montages

**Difficulté : 3/5**

On suppose maintenant que chaque cote tombe **au hasard, uniformément**, n'importe où dans son intervalle : $A$ entre 79,9 et 80,1, $B$ entre 75,85 et 76,15. Simuler 100 000 montages, calculer l'écart type du jeu $L$ et la part des jeux qui sortent de l'intervalle RSS $4 \pm 0{,}18$.

**Solution**

Le programme affiche un minimum de ≈ 3,75, un maximum de ≈ 4,249, une moyenne de ≈ 4,0 et un écart type de ≈ 0,104 mm, et ≈ 8,3 % des jeux sortent de $4 \pm 0{,}18$, au lieu de 0,3 %.

La règle RSS suppose des cotes en cloche, centrées et resserrées ($T = 6\sigma$). Des cotes étalées dans tout leur intervalle la mettent en défaut. Cette méthode de simulation, dite de **Monte-Carlo**, permet de tester n'importe quelle hypothèse de répartition.

::: demonstration L'écart type exact du jeu

**Données.** $A$ uniforme sur $[79{,}9\,;\,80{,}1]$, $B$ uniforme sur $[75{,}85\,;\,76{,}15]$, indépendantes.

**Raisonnement.** Démonstration directe : on additionne les variances, en admettant la variance d'une loi uniforme (approfondissement).

Une variable uniforme sur un intervalle de demi-largeur $e$ a pour variance (résultat admis) :

$$V = \frac{e^2}{3}$$

Pour $A$, $e = 0{,}1$ ; pour $B$, $e = 0{,}15$. Les variables sont indépendantes, donc :

$$V(L) = \frac{0{,}1^2}{3} + \frac{0{,}15^2}{3} = \frac{0{,}0325}{3}$$

L'écart type est la racine carrée de la variance :

$$\sigma_L = \sqrt{\frac{0{,}0325}{3}} \approx 0{,}104 \text{ mm}$$

On compare à l'écart type que suppose la RSS :

$$\frac{0{,}104}{0{,}06} \approx 1{,}7$$

**Conclusion.** Avec des cotes uniformes, $\sigma_L \approx 0{,}104$ mm, environ 1,7 fois l'écart type de ≈ 0,06 mm promis par la RSS : la simulation est confirmée.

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

print("min :", round(min(clearances), 3), " max :", round(max(clearances), 3))
print("moyenne :", round(statistics.mean(clearances), 3),
      " écart type :", round(statistics.stdev(clearances), 3))
outside_count = sum(1 for clearance in clearances
                    if not RSS_LOWER <= clearance <= RSS_UPPER)
outside_share = outside_count / len(clearances)
print("hors de 4 ± 0,18 :", round(PERCENT * outside_share, 1), "%")
```

![Exercice 3 : histogramme de 100 000 jeux simulés avec des cotes réparties uniformément dans leurs tolérances : un trapèze de 3,75 à 4,25 mm, écart type ≈ 0,104 mm ; ≈ 8,3 % des jeux sortent de 4 ± 0,18, l'intervalle RSS qui supposait des lois normales](img/chc-graphe-ex2.svg)

**Sur le graphe.**

- **Forme.** L'histogramme n'est pas une cloche mais un trapèze, plat au milieu et en pente sur les bords.
- **Pentes rouges.** Elles débordent des traits violets de l'intervalle RSS.
- **Interprétation.** Ce sont les ≈ 8,3 % de jeux hors de $4 \pm 0{,}18$ : la promesse de la RSS ne tient pas.

## Exercice 4 — Quatre rondelles : pire cas ou RSS ?

**Difficulté : 3/5**

**Énoncé.** Un empilage comprend quatre rondelles identiques d'épaisseur $2 \pm 0{,}1$ mm, fabriquées indépendamment. On note $E$ l'épaisseur de la pile.

1. Quelle est la tolérance de $E$ en pire cas ?
2. Quelle est-elle avec la méthode RSS ?
3. Pour $n$ rondelles de tolérance $t$, comparer les deux méthodes. Que se passe-t-il quand $n$ grandit ?

**Solution**

1. **Pire cas.** Chaque rondelle a une tolérance de 0,2 mm : $T_E = 4 \times 0{,}2 = 0{,}8$ mm.
2. **RSS.** $T_E = \sqrt{4 \times 0{,}2^2} = \sqrt{0{,}16} = 0{,}4$ mm, deux fois moins.
3. **Cas général.** Pire cas : $n \, t$. RSS : $\sqrt{n \, t^2} = \sqrt{n} \, t$. Le rapport vaut $\sqrt{n}$ : plus la chaîne est longue, plus la méthode RSS laisse de marge.

::: demonstration

**Données.** Quatre cotes indépendantes de tolérance $t = 0{,}2$ mm ; $E$ est leur somme.

**On cherche.** La tolérance de $E$ selon les deux méthodes, puis le cas de $n$ cotes.

**Raisonnement.** Démonstration directe : on applique les deux formules du cours, puis on factorise pour $n$ cotes égales.

**Étape 1, le pire cas.**

$$T_E = 0{,}2 + 0{,}2 + 0{,}2 + 0{,}2 = 4 \times 0{,}2 = 0{,}8$$

**Étape 2, la méthode RSS.**

$$T_E = \sqrt{0{,}2^2 + 0{,}2^2 + 0{,}2^2 + 0{,}2^2} = \sqrt{0{,}16} = 0{,}4$$

**Étape 3, $n$ cotes égales.** On factorise sous la racine :

$$\sqrt{n \, t^2} = \sqrt{n} \times \sqrt{t^2} = \sqrt{n} \, t$$

Le quotient des deux tolérances vaut donc :

$$\frac{n \, t}{\sqrt{n} \, t} = \sqrt{n}$$

**Conclusion.** Pour quatre rondelles, la pile tient en 0,8 mm en pire cas et en 0,4 mm avec la RSS ; pour $n$ cotes égales, le gain de la RSS est un facteur $\sqrt{n}$, qui grandit avec la longueur de la chaîne.

:::

```python run
from math import sqrt

WASHER_TOL = 0.2      # mm, tolérance d'une rondelle

for count in (2, 4, 9, 16):
    worst = count * WASHER_TOL
    rss = sqrt(count * WASHER_TOL ** 2)
    print(f"{count:2d} rondelles : pire cas {worst:.1f} mm, RSS {rss:.1f} mm, rapport {worst / rss:g}".replace(".", ","))
```

![Exercice 4 : quatre rondelles de tolérance 0,2 mm ; en pire cas, la pile a une tolérance de 0,8 mm ; avec la méthode RSS, √(4 × 0,2²) = 0,4 mm, deux fois moins ; en général n × t contre √n × t](img/chc-quatre.svg)

**Sur le graphe.**

- **Barre rouge.** Les quatre tolérances bout à bout : 0,8 mm, comme si toutes les rondelles étaient au pire en même temps.
- **Barre verte.** La tolérance RSS, 0,4 mm : les écarts indépendants se compensent en partie.
- **Interprétation.** Avec 16 rondelles, le rapport passerait à 4 : sur les longues chaînes, le pire cas devient très pessimiste.

## Exercice 5 — Répartir une tolérance entre trois cotes

**Difficulté : 4/5**

**Énoncé.** Un jeu fonctionnel vaut $L = A - B - C$. Il doit avoir une tolérance $T_L = 0{,}3$ mm. La cote $A$, celle d'une pièce achetée, a une tolérance imposée $T_A = 0{,}2$ mm. On veut donner la même tolérance $t$ aux cotes $B$ et $C$.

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

**Conclusion.** En pire cas, B et C n'ont que 0,05 mm de tolérance chacune ; avec la méthode RSS, environ 0,158 mm, soit à peu près 3,2 fois plus.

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
print(f"contrôle RSS : {sqrt(BOUGHT_TOL ** 2 + FREE_COUNT * rss ** 2):.3f} mm".replace(".", ","))
```

![Exercice 5 : L = A − B − C avec T_L = 0,3 mm et T_A = 0,2 mm ; en pire cas, B et C ont chacune 0,05 mm ; avec la méthode RSS, chacune ≈ 0,158 mm, environ 3 fois plus](img/chc-repartition.svg)

**Sur le graphe.**

- **Ligne rouge.** En pire cas, la cote A prend déjà 0,2 des 0,3 mm : il ne reste que deux petits morceaux de 0,05.
- **Ligne verte.** Avec la RSS, A ne prend que $0{,}04$ sur les $0{,}09$ du total des carrés : B et C gardent de larges tolérances.
- **Interprétation.** Plus une cote est grande dans la chaîne, plus elle « pèse » en RSS, car on additionne des carrés ; les petites tolérances comptent alors très peu.

## Exercice 6 — Resserrer l'arbre

**Difficulté : 4/5**

Le client exige maintenant un jeu de fond d'au plus 4,15 mm, en visant toujours 4 mm. Le carter reste à $A = 80 \pm 0{,}1$.

1. Quelle tolérance $T_L$ faut-il pour le jeu ?
2. Quelle tolérance donner à l'arbre en pire cas ?
3. Et avec la méthode RSS ?

![Exercice 6 : 1. le carter, l'arbre et le jeu de fond L = A − B. 2. Pour garder le jeu sous 4,15 mm en visant 4, la tolérance de l'arbre B passe de ± 0,15 à ± 0,05 en pire cas, mais seulement à ≈ ± 0,11 avec la méthode RSS](img/chc-graphe-ex3.svg)

**Solution**

1. $T_L = 0{,}3$ mm.
2. En pire cas, $B = 76 \pm 0{,}05$.
3. Avec la RSS, $B \approx 76 \pm 0{,}11$.

La RSS laisse à l'arbre une tolérance plus de deux fois plus large qu'en pire cas : il coûte moins cher à tourner. En contrepartie, il faut vérifier que les arbres sortent bien centrés et resserrés, sans quoi l'exercice 3 montre que la promesse ne tient plus.

::: demonstration

**Données.** $T_A = 0{,}2$ mm ; jeu visé 4 mm, au plus 4,15 mm.

**Raisonnement.** Démonstration directe : on traduit l'exigence en inéquation, puis on la résout pour chaque règle.

Le jeu peut s'écarter de 4 mm d'au plus 0,15 mm de chaque côté :

$$T_L = 2 \times 0{,}15 = 0{,}3 \text{ mm}$$

En pire cas, la condition est une somme :

$$T_A + T_B \leq 0{,}3$$

On retranche $T_A = 0{,}2$ aux deux membres :

$$T_B \leq 0{,}1 \text{ mm}$$

Avec la RSS, la condition porte sur les carrés :

$$T_A^2 + T_B^2 \leq 0{,}3^2$$

On retranche $T_A^2 = 0{,}04$ aux deux membres :

$$T_B^2 \leq 0{,}09 - 0{,}04 = 0{,}05$$

La fonction racine carrée est croissante sur $[0\,;\,+\infty[$, donc :

$$T_B \leq \sqrt{0{,}05} \approx 0{,}22 \text{ mm}$$

Une tolérance $T_B$ centrée correspond à $\pm T_B/2$ : $0{,}1 / 2 = 0{,}05$ en pire cas et $\sqrt{0{,}05} / 2 \approx 0{,}11$ avec la RSS.

**Conclusion.** $T_L = 0{,}3$ mm ; l'arbre doit être coté $76 \pm 0{,}05$ en pire cas, et peut l'être $\approx 76 \pm 0{,}11$ avec la RSS.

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
print(f"T_L = {clearance_tolerance:.1f} mm")
print(f"pire cas : T_B = {worst_case_shaft_tolerance:.1f} mm, "
      f"soit B = {SHAFT_NOMINAL} ± {worst_case_shaft_tolerance / 2:.2f}")
print(f"RSS : T_B = {rss_shaft_tolerance:.2f} mm, "
      f"soit B = {SHAFT_NOMINAL} ± {rss_shaft_tolerance / 2:.2f}")
```

**Sur le graphe.**

- **Barre grise.** La tolérance actuelle de l'arbre, ± 0,15 mm.
- **Barre rouge.** Trois fois plus courte : ± 0,05 mm, imposée par le pire cas.
- **Barre verte.** Plus de deux fois plus longue que la rouge : ≈ ± 0,11 mm, permise par la RSS.
- **Interprétation.** Le choix de la règle décide du prix de l'arbre.

## Exercice 7 — Pire cas ou RSS pour un carter de série ? (exercice pivot : cotation fonctionnelle)

**Difficulté : 5/5**

**Énoncé.** Un carter de cote intérieure $A = 100 \pm 0{,}15$ reçoit trois pièces $B = 40 \pm 0{,}15$, $C = 30 \pm 0{,}15$ et $D = 28 \pm 0{,}15$ (en mm). Le jeu $J = A - B - C - D$ doit rester entre 1,7 et 2,3 mm. L'atelier monte 200 carters par semaine ; un montage hors jeu doit être démonté, pour 150 €.

![Exercice 7 : carter A = 100 ± 0,15 contenant trois pièces B = 40 ± 0,15, C = 30 ± 0,15, D = 28 ± 0,15 ; jeu J = A − B − C − D = 2 mm, exigé entre 1,7 et 2,3 mm ; 200 montages par semaine](img/chc-boite.svg)

**Rappel.** [La loi binomiale](../fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : si $X$ compte les succès sur $n$ épreuves indépendantes de probabilité $p$, alors $P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}$ et $E(X) = n \, p$.

1. Calculer le jeu nominal, puis l'intervalle du jeu en pire cas. La cotation est-elle acceptable en pire cas ?
2. Calculer la tolérance du jeu avec la méthode RSS. On admet, comme dans la section « Ce que promet la RSS », que 99,7 % des jeux sont alors dans $2 \pm 0{,}3$. Quelle est la probabilité $p$ qu'un montage soit hors jeu ?
3. $X$ compte les montages hors jeu sur une semaine. Calculer $E(X)$, $P(X = 0)$ et la probabilité d'au moins un démontage.
4. Pour tenir le jeu en pire cas, il faudrait passer les quatre cotes à $\pm 0{,}075$, pour 3 € de plus par cote et par montage. Quelle solution choisir ?

**Solution**

1. **Le pire cas.** $J = 100 - 40 - 30 - 28 = 2$ mm. Sa tolérance vaut $4 \times 0{,}3 = 1{,}2$ mm : $J \in [1{,}4 \,;\, 2{,}6]$, ce qui dépasse l'exigence $[1{,}7 \,;\, 2{,}3]$. Refusée en pire cas.
2. **La RSS.** $T_J = \sqrt{4 \times 0{,}3^2} = 0{,}6$ mm, soit $2 \pm 0{,}3$ : exactement l'exigence. La probabilité d'un montage hors jeu vaut $p = 1 - 0{,}997 = 0{,}003$.
3. **La semaine.** $X$ suit la loi binomiale $\mathcal{B}(200 \,;\, 0{,}003)$. $E(X) = 0{,}6$ démontage ; $P(X = 0) = 0{,}997^{200} \approx 0{,}548$ ; $P(X \geq 1) \approx 0{,}452$.
4. **Le coût.** Démontages : $0{,}6 \times 150 = 90$ € par semaine en moyenne. Resserrer : $4 \times 3 \times 200 = 2\,400$ € par semaine. On garde les tolérances $\pm 0{,}15$.

::: demonstration

**Données.** Quatre cotes indépendantes de tolérance 0,3 mm ; $J = A - B - C - D$ ; exigence $[1{,}7 \,;\, 2{,}3]$ ; 200 montages par semaine ; démontage 150 € ; resserrage 3 € par cote et par montage.

**On cherche.** L'intervalle du jeu selon les deux méthodes, la loi du nombre de démontages, puis le coût de chaque solution.

**Raisonnement.** Démonstration directe : on compare les deux méthodes de cumul, puis on modélise les 200 montages indépendants par une loi binomiale et on compare les coûts moyens.

**Étape 1, le pire cas.**

$$J_{\text{nom}} = 100 - 40 - 30 - 28 = 2 \qquad T_J = 0{,}3 + 0{,}3 + 0{,}3 + 0{,}3 = 1{,}2$$

Le jeu va de $2 - 0{,}6 = 1{,}4$ à $2 + 0{,}6 = 2{,}6$ : il sort de $[1{,}7 \,;\, 2{,}3]$.

**Étape 2, la méthode RSS.**

$$T_J = \sqrt{4 \times 0{,}3^2} = \sqrt{0{,}36} = 0{,}6$$

Le jeu vaut $2 \pm 0{,}3$, soit 99,7 % des montages dans l'exigence ; il reste :

$$p = 1 - 0{,}997 = 0{,}003$$

**Étape 3, la loi binomiale.** Les 200 montages sont indépendants, chacun hors jeu avec la probabilité 0,003 :

$$E(X) = 200 \times 0{,}003 = 0{,}6$$

Aucun démontage dans la semaine :

$$P(X = 0) = (1 - 0{,}003)^{200} = 0{,}997^{200} \approx 0{,}548$$

On passe à l'événement contraire :

$$P(X \geq 1) = 1 - P(X = 0) \approx 0{,}452$$

**Étape 4, les coûts moyens par semaine.**

$$0{,}6 \times 150 = 90 \qquad 4 \times 3 \times 200 = 2\,400$$

**Conclusion.** Le pire cas refuse la cotation, mais la méthode RSS la valide à 99,7 % ; on attend 0,6 démontage par semaine, soit 90 € en moyenne, contre 2 400 € pour resserrer les quatre cotes : on garde $\pm 0{,}15$.

:::

```python run
from math import comb, sqrt

COTE_TOL = 0.3            # mm, tolérance de chaque cote (± 0,15)
COTE_COUNT = 4            # A, B, C, D
NOMINAL_GAP = 100 - 40 - 30 - 28
INSIDE_3SIGMA = 0.997     # part dans ± 3σ (section « Ce que promet la RSS »)
WEEKLY = 200              # montages par semaine
REWORK = 150              # € par démontage
TIGHTEN = 3               # € de plus par cote et par montage


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


worst = COTE_COUNT * COTE_TOL
rss = sqrt(COTE_COUNT * COTE_TOL ** 2)
print(f"pire cas : {fr(NOMINAL_GAP - worst / 2, 1)} à {fr(NOMINAL_GAP + worst / 2, 1)} mm")
print(f"RSS : {fr(NOMINAL_GAP - rss / 2, 1)} à {fr(NOMINAL_GAP + rss / 2, 1)} mm")

p = 1 - INSIDE_3SIGMA
for k in range(4):
    print(f"P(X = {k}) ≈ {fr(comb(WEEKLY, k) * p ** k * (1 - p) ** (WEEKLY - k))}")
print(f"E(X) = {fr(WEEKLY * p, 1)} ; P(X ≥ 1) ≈ {fr(1 - (1 - p) ** WEEKLY)}")
print(f"démontages : {WEEKLY * p * REWORK:.0f} € ; resserrage : {COTE_COUNT * TIGHTEN * WEEKLY:,} € par semaine".replace(",", " "))
```

![Exercice 7 : en pire cas le jeu va de 1,4 à 2,6 mm et dépasse l'exigence de 1,7 à 2,3 ; avec la méthode RSS, 2 ± 0,3 = 3σ, 0,3 % de mauvais montages ; sur 200 montages, P(0) ≈ 0,548, P(1) ≈ 0,330, P(2) ≈ 0,099, P(3) ≈ 0,020 ; au moins un ≈ 0,452](img/chc-boite-graphe.svg)

**Sur le graphe.**

- **Barre rouge.** Le pire cas déborde de la zone verte des deux côtés : 1,4 à 2,6 mm.
- **Barre bleue.** La RSS remplit exactement la zone : 99,7 % des jeux y tombent.
- **Barres violettes.** Une semaine sur deux environ se passe sans démontage ; trois démontages ou plus restent rares.
- **Interprétation.** Le pire cas protège contre un événement presque impossible, les quatre pièces au pire en même temps, et cette protection coûterait 2 400 € par semaine.

**Décision : garder les quatre cotes à ± 0,15 et accepter environ un démontage toutes les deux semaines ; surveiller le centrage des pièces, car la méthode RSS suppose des cotes indépendantes, centrées et dispersées sur ± 3σ.**

# Ce qu'il faut retenir

- On écrit toujours l'équation de la chaîne d'abord, en suivant les surfaces jusqu'à refermer la boucle.
- En pire cas, les tolérances s'additionnent, même pour une cote soustraite.
  - $\boldsymbol{T_L = \sum T_i}$
- Avec la méthode RSS, ce sont les carrés qui s'additionnent : c'est Pythagore appliqué à des écarts indépendants.
  - $\boldsymbol{T_L = \sqrt{\sum T_i^2}}$
- La RSS suppose des cotes indépendantes, centrées et en cloche, dont la tolérance couvre six écarts types. Sinon, une simulation de Monte-Carlo dit ce qui se passe vraiment.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Écrire la chaîne | boucle de surface en surface, $L = A - B$ | Ce que la notion représente |
| Garantir le jeu à 100 % | $T_L = \sum T_i$ | Les formules |
| Estimer le jeu en série | $T_L = \sqrt{\sum T_i^2}$ | Les formules |
| Juger un dessin | comparer l'intervalle de $L$ à sa limite | Exemple travaillé |
| Cumuler une somme de cotes | maximum avec toutes les cotes au maximum | Exercice 1 |
| Calculer une cote entre deux trous | $d = L - a - b$, pire cas | Exercice 2 |
| Tester une autre répartition | simulation de Monte-Carlo | Exercice 3 |
| Comparer les deux méthodes | $n \, t$ contre $\sqrt{n} \, t$ | Exercice 4 |
| Répartir une tolérance | résoudre $\sum T_i \leq T_L$ ou $\sqrt{\sum T_i^2} \leq T_L$ | Exercices 5 et 6 |
| Chiffrer le risque en série | $p$ par montage, loi binomiale sur la série | Exercice 7 |

# Ressources et liens

- [Vidéos : chaîne de cotes, cotation fonctionnelle (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+de+cotes+cotation+fonctionnelle)
- [Vidéos : tolérancement statistique, méthode RSS (YouTube)](https://www.youtube.com/results?search_query=tol%C3%A9rancement+statistique+RSS+chaine+de+cotes)
- [Vidéos : méthode de Monte-Carlo, simulation (YouTube)](https://www.youtube.com/results?search_query=m%C3%A9thode+de+Monte-Carlo+simulation+explication)
- [Tolerancement.com, chaînes de cotes](https://www.tolerancement.com/CF-Chaine_de_cote.htm)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
