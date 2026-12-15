---
id: Timmy-MAT-GRA-PLIN-001
titre: Programmation linéaire : le meilleur plan de production sous contraintes
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, programmation linéaire, optimisation, contraintes, région des possibles, prix dual]
ordre: 8
resume: Combien produire de chaque pièce quand les heures machine et la matière sont limitées ? Chaque contrainte coupe le plan en deux, les plans possibles forment un polygone, et le meilleur plan est toujours sur un de ses sommets. La même méthode donne aussi ce que vaut une heure de machine en plus.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [arbres couvrants, coloration, couplages](graphes-applications-industrielles.md) · [algèbre linéaire, systèmes (F212)](../fil-2-geometrie-vecteurs/algebre-lineaire.md) (fil 2) · [second degré, sommet d'une parabole](../fil-1-linearite/fonctions-reference-second-degre.md) (fil 1) · **Sert à** : [gestion des stocks, quantité de Wilson](gestion-stocks-wilson.md), plan de production, chargement des machines, affectation des ressources

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 2e année ; ce cours prépare les ressources R3.08 et R4.07 « Organisation et pilotage industriel » (semestres 3 et 4), qui suivent R2.09 (semestre 2), et s'appuie sur les ressources de mathématiques R1.03 et R2.04 (semestres 1 et 2) ; le programme range parmi les situations professionnelles la gestion d'une ligne de production « (planification et ordonnancement) » ; le contenu détaillé de ces fiches n'a pas été relu : la place de l'optimisation linéaire dans ces ressources reste à confirmer · les inéquations du premier degré à une inconnue sont vues en seconde (BO n° 14 du 2 avril 2026), qui ne cite les « parties du plan décrites par des inégalités sur les coordonnées » qu'en approfondissement possible ; les systèmes d'équations linéaires sont résolus « dans des cas simples » en terminale (spécialité 2019) ; l'optimisation linéaire est un approfondissement

# Ce que la notion représente

## Deux pièces, deux ressources limitées

Un atelier fabrique deux pièces sur le même tour :

- la pièce A, un axe épaulé, demande 2 heures de tour et 1 kg de matière ; elle rapporte 30 € ;
- la pièce B, une bague, demande 1 heure de tour et 1 kg de matière ; elle rapporte 20 €.

Chaque semaine, le tour est disponible 100 heures et le magasin fournit 60 kg de matière.

![L'atelier : la pièce A demande 2 h de tour et 1 kg de matière et rapporte 30 € ; la pièce B demande 1 h de tour et 1 kg et rapporte 20 € ; on dispose de 100 h de tour et de 60 kg de matière par semaine](img/lp-atelier.svg)

On appelle $x$ le nombre de pièces A et $y$ le nombre de pièces B produites dans la semaine. Un **plan de production** est un couple $(x \,;\, y)$. La question est : quel plan rapporte le plus, sans dépasser ni les heures de tour ni la matière ?

::: facile
Un atelier fabrique 2 pièces : A et B.
Le tour et la matière sont limités.
On choisit combien de pièces A et B fabriquer.
On cherche le choix qui rapporte le plus.
:::

## Chaque limite coupe le plan en deux

<!-- zone-niveau demi-plan : Terminale → BAC+2 -->
::: niveau Terminale
Le plan $(x \,;\, y)$ consomme $2x + y$ heures de tour : il est possible seulement si $2x + y \leq 100$. C'est une **inéquation à deux inconnues**, une inégalité où $x$ et $y$ varient tous les deux. Ce n'est pas au programme de Terminale, qui résout des inéquations à une seule inconnue ; on la lit ici point par point.

- **Un plan possible.** $(30 \,;\, 30)$ demande $2 \times 30 + 30 = 90$ heures, et $90 \leq 100$ : il tient dans la semaine.
- **Un plan impossible.** $(55 \,;\, 0)$ demande $2 \times 55 + 0 = 110$ heures, et $110 > 100$ : il dépasse.
- **La limite.** Les plans qui utilisent exactement les 100 heures vérifient $2x + y = 100$ : c'est l'équation cartésienne d'une droite, vue en Seconde, qui passe par $(0 \,;\, 100)$ et $(50 \,;\, 0)$.

Dans un repère, cette droite coupe le plan en deux parties : d'un côté tous les plans qui tiennent dans les 100 heures, comme $(30 \,;\, 30)$, de l'autre tous ceux qui les dépassent, comme $(55 \,;\, 0)$.

La partie gardée, droite comprise, s'appelle un **demi-plan** ; ce mot ne figure pas dans les programmes du lycée, on l'introduit ici.
:::

::: niveau BAC+1
Le plan $(x \,;\, y)$ consomme $2x + y$ heures de tour : il est possible seulement si $2x + y \leq 100$. C'est une **inéquation** linéaire à deux inconnues ; elle ressemble à une ligne de système linéaire, mais avec $\leq$ à la place de $=$.

Dans un repère, la **frontière** $2x + y = 100$, droite qui passe par $(0 \,;\, 100)$ et $(50 \,;\, 0)$, sépare les plans qui tiennent dans les 100 heures de ceux qui les dépassent. Le plan $(30 \,;\, 30)$ demande 90 h : il est du bon côté ; le plan $(55 \,;\, 0)$ demande 110 h : il est de l'autre.

Une inéquation à deux inconnues dessine donc un **demi-plan**, frontière comprise.
:::

::: niveau BAC+2
Le plan $(x \,;\, y)$ consomme $2x + y$ heures de tour. Il est possible seulement si $2x + y \leq 100$. Dans un repère, la droite $2x + y = 100$ sépare les plans qui tiennent dans les 100 heures (d'un côté) de ceux qui les dépassent (de l'autre). Une **inéquation** à deux inconnues dessine donc un **demi-plan**.
:::

<!-- zone-niveau region-des-possibles : Terminale → BAC+2 -->
::: niveau Terminale
La matière donne une deuxième limite, $x + y \leq 60$, et l'on ne fabrique pas de pièces en nombre négatif : $x \geq 0$ et $y \geq 0$. Un plan est **réalisable** s'il respecte les quatre conditions à la fois. Par exemple, $(10 \,;\, 55)$ ne demande que 75 heures de tour, mais 65 kg de matière : il est refusé.

Les plans réalisables forment une zone du repère, la **région des possibles**. Elle est limitée par des morceaux de droites : c'est un **polygone**, ici le quadrilatère de sommets $(0 \,;\, 0)$, $(0 \,;\, 60)$, $(40 \,;\, 20)$ et $(50 \,;\, 0)$.

Cette zone n'a pas de creux : entre deux plans réalisables, tous les points du segment qui les joint le sont aussi.

Le milieu de $(0 \,;\, 60)$ et de $(50 \,;\, 0)$ est $(25 \,;\, 30)$ : il demande $2 \times 25 + 30 = 80$ heures et $25 + 30 = 55$ kg, il est réalisable. Dans le supérieur, on dit que la région est **convexe** (en Terminale, le mot « convexe » ne s'applique qu'aux fonctions).
:::

::: niveau BAC+1
En prenant à la fois les demi-plans du tour ($2x + y \leq 100$), de la matière ($x + y \leq 60$) et des quantités positives ($x \geq 0$, $y \geq 0$), il reste leur intersection : la **région des possibles**. Tous les plans réalisables y sont, et seulement eux ; $(10 \,;\, 55)$, qui demande 65 kg de matière, n'y est pas.

Les contraintes sont linéaires (sans carré ni produit $xy$) : les bords sont des morceaux de droites et la région est un **polygone**.

Ce polygone est **convexe** : le segment qui joint deux plans réalisables reste dans la région. Le milieu $(25 \,;\, 30)$ de $(0 \,;\, 60)$ et de $(50 \,;\, 0)$ demande 80 h de tour et 55 kg de matière : il est bien réalisable.
:::

::: niveau BAC+2
En superposant les demi-plans de toutes les contraintes, il reste une zone : la **région des possibles**. Tous les plans de production réalisables y sont, et seulement eux. Avec des contraintes linéaires (sans carré ni produit $xy$), cette région est un **polygone** convexe : ses bords sont des morceaux de droites.
:::

```mermaid
flowchart TB
    T["Tour :<br/>2x + y ≤ 100"] --> R["Région des<br/>possibles"]
    M["Matière :<br/>x + y ≤ 60"] --> R
    P["Pas de production<br/>négative :<br/>x ≥ 0, y ≥ 0"] --> R
    R --> S["Un polygone :<br/>on regarde<br/>ses sommets"]
    Z["Profit :<br/>Z = 30x + 20y"] --> S
    S --> O["Meilleur plan :<br/>un sommet"]
```

::: facile
Chaque limite donne une droite.
La droite coupe le plan en 2 parties.
On garde la partie possible.
On garde toutes les parties possibles ensemble.
Il reste une zone : la **région des possibles**.
:::

## Le meilleur plan est sur un sommet

<!-- zone-niveau droite-de-profit : Terminale → BAC+2 -->
::: niveau Terminale
Le profit $Z = 30x + 20y$ dépend des deux nombres $x$ et $y$. Tous les plans qui rapportent la même somme sont sur une droite. Pour 1 200 €, c'est la droite d'équation $30x + 20y = 1\,200$, d'équation réduite $y = -1{,}5x + 60$ ; elle passe par $(0 \,;\, 60)$ et $(40 \,;\, 0)$.

Pour une somme $k$, l'équation réduite devient $y = -1{,}5x + \dfrac{k}{20}$. Le coefficient directeur reste $-1{,}5$ : toutes ces droites sont **parallèles**. Seule l'ordonnée à l'origine change : 60 pour 1 200 €, 80 pour 1 600 €. Quand on demande plus, la droite monte, parallèlement à elle-même.
:::

::: niveau BAC+1
Le profit $Z = 30x + 20y$ est lui aussi **linéaire** en $x$ et $y$. Tous les plans qui rapportent la même somme $k$ sont sur la droite $30x + 20y = k$ ; pour 1 200 €, elle passe par $(0 \,;\, 60)$ et $(40 \,;\, 0)$. Ces droites ont toutes la pente $-30/20 = -1{,}5$ : quand $k$ augmente, la droite se déplace parallèlement à elle-même, vers le haut et la droite.
:::

::: niveau BAC+2
Le profit $Z = 30x + 20y$ est lui aussi **linéaire**. Tous les plans qui rapportent la même somme, par exemple 1 200 €, sont sur une droite $30x + 20y = 1\,200$. Quand on demande plus, la droite se déplace parallèlement à elle-même, vers le haut et la droite.
:::

<!-- zone-niveau meilleur-sommet : Terminale → BAC+2 -->
::: niveau Terminale
On fait monter la droite de profit tant qu'elle touche encore la région des possibles. Le meilleur plan est le **dernier point** touché : c'est un **coin** du polygone, appelé **sommet**, ou tout un côté si la droite est parallèle à ce côté.

Ici, ce dernier point est $(40 \,;\, 20)$, où se coupent la droite du tour et celle de la matière. On le trouve en résolvant le système $2x + y = 100$ et $x + y = 60$ ; en soustrayant les deux équations, $x = 40$, puis $y = 60 - 40 = 20$. Le profit y vaut $30 \times 40 + 20 \times 20 = 1\,600$ €.
:::

::: niveau BAC+1
Le meilleur plan est le **dernier point** de la région que la droite de profit touche encore avant de la quitter. C'est toujours un **sommet** du polygone, ou toute une arête si la droite est parallèle à cette arête.

Un sommet est la solution d'un système de deux équations : celles de deux frontières. Pour le tour et la matière, $2x + y = 100$ et $x + y = 60$ ; le déterminant $2 \times 1 - 1 \times 1 = 1$ n'est pas nul, le système a une seule solution, $(40 \,;\, 20)$, où $Z = 1\,600$ €.
:::

::: niveau BAC+2
Le meilleur plan est le **dernier point** de la région que la droite touche encore avant de la quitter. C'est toujours un **sommet** du polygone, ou toute une arête si la droite est parallèle à cette arête.
:::

Il suffit donc de calculer le profit aux sommets, quelques points seulement, au lieu de tester tous les plans possibles.

::: facile
Le gain dépend de $x$ et de $y$.
On fait glisser la droite du gain.
Le meilleur choix est sur un **sommet** de la zone.
On calcule donc le gain seulement aux sommets.
:::

## Le vocabulaire

| Terme | Signification | À l'atelier |
|---|---|---|
| variables de décision | les quantités que l'on choisit | $x$ pièces A, $y$ pièces B |
| fonction objectif | ce que l'on veut maximiser (ou minimiser) | le profit $Z = 30x + 20y$ |
| contrainte | une limite écrite en inéquation | $2x + y \leq 100$ heures de tour |
| région des possibles | les plans qui respectent toutes les contraintes | un polygone dans le repère |
| contrainte active (saturée) | respectée avec égalité au plan choisi | le tour tourne ses 100 heures |
| prix dual | gain apporté par une unité de ressource en plus | ce que vaut une heure de tour |

> **À retenir** : la programmation linéaire transforme le choix d'un plan de production en géométrie. Chaque contrainte coupe le plan en deux, les plans possibles forment un polygone, et le meilleur plan est sur un de ses sommets : on calcule l'objectif aux sommets et on garde le meilleur.

# Les formules

## Le problème écrit en équations

On écrit toujours le problème de la même façon : les variables, l'objectif, puis les contraintes.

$$\max \; Z = c_1 x + c_2 y$$

$$\text{sous les contraintes} \quad a_{i1} x + a_{i2} y \leq b_i \quad (i = 1, \ldots, m) \qquad x \geq 0 \,;\; y \geq 0$$

Chaque coefficient $c_j$ est le profit d'une pièce, chaque $a_{ij}$ la quantité de la ressource $i$ consommée par une pièce, et $b_i$ ce que l'on a de cette ressource. Pour l'atelier :

$$\max \; Z = 30x + 20y \quad \text{sous} \quad 2x + y \leq 100 \,;\; x + y \leq 60 \,;\; x \geq 0 \,;\; y \geq 0$$

Pour tracer une contrainte, on trace sa **frontière**, la droite où l'inéquation devient une égalité, puis on cherche le bon côté. Le test le plus simple est l'origine $O(0 \,;\, 0)$ : si elle vérifie l'inéquation, son côté est autorisé.

**Ce que cela représente.**

- **Données.** La frontière bleue $2x + y = 100$ passe par $(0 \,;\, 100)$ et $(50 \,;\, 0)$.
- **Méthode.** On teste l'origine : $2 \times 0 + 0 = 0$.
- **Résultat.** $0 \leq 100$ : le côté de l'origine, en bleu clair, est autorisé ; l'autre est hachuré.
- **Interprétation.** Une inéquation garde un demi-plan ; le test d'un seul point suffit à savoir lequel.

![La contrainte 2x + y ≤ 100 : la droite 2x + y = 100 coupe le plan en deux ; l'origine vérifie 0 ≤ 100, donc le côté de l'origine est autorisé, l'autre est hachuré](img/lp-demiplan.svg)

## Les sommets : deux frontières qui se croisent

Un sommet du polygone est le croisement de **deux** frontières. On l'obtient en résolvant le système de deux équations, comme en [algèbre linéaire](../fil-2-geometrie-vecteurs/algebre-lineaire.md). Pour le tour et la matière :

$$\begin{cases} 2x + y = 100 \\ x + y = 60 \end{cases}$$

En soustrayant la deuxième ligne à la première, $y$ disparaît :

$$x = 100 - 60 = 40$$

$$y = 60 - 40 = 20$$

Les autres sommets sont sur les axes : $O(0 \,;\, 0)$, $P(0 \,;\, 60)$ où la frontière de la matière coupe l'axe des $y$, et $Q(50 \,;\, 0)$ où la frontière du tour coupe l'axe des $x$. Il faut vérifier chaque sommet dans **toutes** les contraintes : $(0 \,;\, 100)$, croisement du tour avec l'axe des $y$, demande 100 kg de matière, il est hors de la région.

**Ce que cela représente.**

- **Données.** La région verte est le quadrilatère $OPSQ$.
- **Méthode.** On remplace $S(40 \,;\, 20)$ dans les deux frontières : $2 \times 40 + 20 = 100$ et $40 + 20 = 60$.
- **Résultat.** Au sommet $S$, tour $= 100$ h et matière $= 60$ kg : les deux ressources sont épuisées à la fois.
- **Interprétation.** Un sommet est un plan qui sature deux limites en même temps.

![Région des possibles de l'atelier : le quadrilatère de sommets O (0 ; 0), P (0 ; 60), S (40 ; 20) et Q (50 ; 0), sous la droite du tour et sous celle de la matière](img/lp-region.svg)

## La droite de profit glisse jusqu'au dernier sommet

Les plans qui rapportent la même somme $k$ forment la droite :

$$30x + 20y = k$$

Sa pente est :

$$-\frac{30}{20} = -1{,}5$$

Toutes ces droites sont parallèles ; quand $k$ augmente, la droite s'éloigne de l'origine. Le maximum est atteint au dernier point de la région touché. Comme la pente de la droite de profit ($-1{,}5$) est entre celle de la matière ($-1$) et celle du tour ($-2$), ce dernier point est le sommet où ces deux frontières se croisent, $S$.

**Ce que cela représente.**

- **Données.** Les droites grises $Z = 600$ et $Z = 1\,200$ traversent la région : ces profits sont atteignables.
- **Méthode.** La droite $30x + 20y = k$, de pente $-30/20 = -1{,}5$, glisse quand $k$ augmente.
- **Résultat.** La droite orange $Z = 30 \times 40 + 20 \times 20 = 1\,600$ ne touche plus la région qu'en $S$.
- **Interprétation.** Plus loin, la droite sortirait de la région : 1 600 € est le maximum.

![Droites de profit 30x + 20y = 600, 1 200 et 1 600 : parallèles, elles glissent vers le haut à droite ; la dernière qui touche encore la région passe par le sommet S (40 ; 20)](img/lp-isoprofit.svg)

Si la droite de profit était parallèle à une arête, toute l'arête serait optimale : plusieurs plans donneraient le même profit maximal, et l'atelier pourrait choisir entre eux.

## Le prix dual : ce que vaut une unité de ressource en plus

Une contrainte **active** au plan optimal limite le profit. Si l'on ajoute une unité de cette ressource, le sommet se déplace et le profit augmente. Ce gain par unité s'appelle le **prix dual** (ou prix fictif) de la ressource :

$$\text{prix dual} = \frac{\Delta Z}{\Delta b}$$

Avec 110 heures de tour au lieu de 100, le sommet devient le croisement de $2x + y = 110$ et $x + y = 60$ :

$$x = 110 - 60 = 50 \qquad y = 60 - 50 = 10$$

$$Z = 30 \times 50 + 20 \times 10 = 1\,700 \text{ €}$$

$$\text{prix dual du tour} = \frac{1\,700 - 1\,600}{110 - 100} = 10 \text{ € par heure}$$

**Ce que cela représente.**

- **Données.** La droite du tour recule de 100 h à 110 h (pointillés bleus).
- **Méthode.** Le sommet glisse le long de la frontière de la matière, de $S$ à $S'$ : $\Delta Z = 1\,700 - 1\,600 = 100$ pour $\Delta b = 10$.
- **Résultat.** Prix dual du tour : $\Delta Z / \Delta b = 100 / 10 = 10$ € par heure.
- **Interprétation.** Payer une heure de sous-traitance plus de 10 € ferait perdre de l'argent.

![Prix d'une heure de tour : avec 110 h au lieu de 100, la droite du tour recule et le sommet passe de S (40 ; 20), Z = 1 600 €, à S' (50 ; 10), Z = 1 700 € ; 10 heures rapportent 100 €, soit 10 € par heure](img/lp-dual.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $x$, $y$ | quantités à produire | pièces A et B par semaine |
| $Z$ | fonction objectif | profit en euros |
| $c_1$, $c_2$ | profit d'une pièce | 30 € et 20 € |
| $a_{ij}$ | ressource $i$ consommée par une pièce $j$ | 2 h de tour pour une pièce A |
| $b_i$ | quantité disponible de la ressource $i$ | 100 h de tour, 60 kg de matière |
| $\leq$ | ne pas dépasser | $2x + y \leq 100$ |
| $\Delta Z / \Delta b$ | prix dual d'une ressource | 10 € par heure de tour |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Systèmes linéaires<br/>(F212)"] --> N["Programmation<br/>linéaire (BUT)"]
    A["Couplages,<br/>affectation (BUT)"] --> N
    E["Extremum d'une<br/>fonction (fil 1)"] --> N
    N --> W["Gestion des stocks,<br/>Wilson (BUT)"]
```

Le cours précédent, [arbres couvrants, coloration, couplages](graphes-applications-industrielles.md), affectait des opérateurs à des machines. Avec des coûts sur chaque affectation, ce problème s'écrit comme un programme linéaire : une variable par affectation, un objectif à minimiser, une contrainte par opérateur et par machine.

Les sommets du polygone sont des solutions de systèmes, ceux de l'[algèbre linéaire](../fil-2-geometrie-vecteurs/algebre-lineaire.md). On passe de $A\vec{x} = \vec{b}$ à $A\vec{x} \leq \vec{b}$, et on cherche la meilleure solution au lieu de la seule solution.

Chercher un maximum rappelle le sommet d'une parabole, vu avec le [second degré](../fil-1-linearite/fonctions-reference-second-degre.md). Ici, la fonction est linéaire et n'a pas de sommet propre : ce sont les contraintes qui arrêtent sa croissance.

Le maillon suivant, la [gestion des stocks](gestion-stocks-wilson.md), optimise la quantité à commander à chaque fois, avec une fonction de coût qui, elle, a un vrai minimum.

# Exemple travaillé

**Le plan de la semaine.** L'atelier dispose de 100 heures de tour et de 60 kg de matière. La pièce A demande 2 h de tour et 1 kg, et rapporte 30 € ; la pièce B demande 1 h et 1 kg, et rapporte 20 €. Combien produire de chaque ?

**Étape 1, écrire le problème.** Avec $x$ pièces A et $y$ pièces B :

$$\max \; Z = 30x + 20y$$

$$2x + y \leq 100 \;\text{(tour)} \qquad x + y \leq 60 \;\text{(matière)} \qquad x \geq 0 \,;\; y \geq 0$$

**Étape 2, tracer les frontières.** Chaque droite passe par deux points faciles, ses croisements avec les axes : $(0 \,;\, 100)$ et $(50 \,;\, 0)$ pour le tour, $(0 \,;\, 60)$ et $(60 \,;\, 0)$ pour la matière. L'origine vérifie les deux inéquations : la région est du côté de l'origine, sous les deux droites.

**Étape 3, trouver les sommets.** Sur les axes : $O(0 \,;\, 0)$, $P(0 \,;\, 60)$ (la matière est plus basse que le tour sur l'axe des $y$) et $Q(50 \,;\, 0)$ (le tour coupe l'axe des $x$ avant la matière). Le croisement du tour et de la matière, calculé dans les formules, est $S(40 \,;\, 20)$.

**Étape 4, calculer le profit à chaque sommet.**

$$Z(O) = 0$$

$$Z(P) = 20 \times 60 = 1\,200 \text{ €}$$

$$Z(S) = 30 \times 40 + 20 \times 20 = 1\,600 \text{ €}$$

$$Z(Q) = 30 \times 50 = 1\,500 \text{ €}$$

**Étape 5, conclure.** Le meilleur plan est 40 pièces A et 20 pièces B, pour 1 600 € par semaine. Les deux ressources sont épuisées : le tour tourne 100 heures, toute la matière est utilisée.

Produire uniquement des pièces A (plan $Q$) rapporterait 100 € de moins et laisserait 10 kg de matière au magasin. Uniquement des pièces B (plan $P$) rapporterait 400 € de moins, avec 40 heures de tour inutilisées.

Le calcul peut se vérifier en Python : on énumère les croisements de frontières deux à deux, on garde ceux qui respectent toutes les contraintes, et on calcule $Z$.

```python run
from itertools import combinations

PROFIT_A = 30                        # € par pièce A
PROFIT_B = 20                        # € par pièce B
TOLERANCE = 1e-9                     # marge pour les arrondis des flottants

# contrainte a·x + b·y <= c ; les deux dernières : x >= 0 et y >= 0
constraints = [(2, 1, 100), (1, 1, 60), (-1, 0, 0), (0, -1, 0)]


def intersection(first, second):
    a1, b1, c1 = first
    a2, b2, c2 = second
    determinant = a1 * b2 - a2 * b1
    if determinant == 0:
        return None                  # frontières parallèles
    x = (c1 * b2 - c2 * b1) / determinant
    y = (a1 * c2 - a2 * c1) / determinant
    return x + 0.0, y + 0.0          # + 0.0 : écrit 0 et non -0


def is_feasible(point):
    x, y = point
    return all(a * x + b * y <= c + TOLERANCE for a, b, c in constraints)


def profit(point):
    x, y = point
    return PROFIT_A * x + PROFIT_B * y


vertices = []
for first, second in combinations(constraints, 2):
    point = intersection(first, second)
    if point is not None and is_feasible(point):
        vertices.append(point)

for vertex in vertices:
    print(f"({vertex[0]:g} ; {vertex[1]:g}) : Z = {profit(vertex):g} €")
best = max(vertices, key=profit)
print(f"meilleur plan : {best[0]:g} pièces A et {best[1]:g} pièces B")
```

![Exemple : les quatre sommets et leur profit, O 0 €, P 1 200 €, S 1 600 €, Q 1 500 € ; la droite Z = 1 600 passe par S, 40 pièces A et 20 pièces B](img/lp-graphe-ex.svg)

**Sur le graphe.**

- **Région verte.** Elle est sous la droite bleue du tour et sous la droite violette de la matière.
- **Sommets.** Ils portent leur profit, comme dans le tableau de droite : 0, 1 200, 1 600 et 1 500 €.
- **Droite orange.** $Z = 1\,600$ ne touche la région qu'en $S$.
- **Interprétation.** $S$ est le dernier point atteint quand la droite de profit glisse : c'est le meilleur plan.

# Pièges classiques

> **Piège classique** : garder le mauvais côté d'une contrainte. Pour $2x + y \leq 100$, la région est **sous** la droite ; pour une contrainte comme $x + y \geq 20$ (une commande minimale), elle serait **au-dessus**. Testez toujours l'origine, sauf si la droite passe par elle : avec un côté inversé, tous les sommets changent et le plan proposé ne peut pas être produit.

> **Piège n°2** : oublier $x \geq 0$ et $y \geq 0$. Ce sont des contraintes à part entière : on ne fabrique pas $-10$ pièces. Sans elles, la « région » s'étend dans les quantités négatives, et le sommet $Q(50 \,;\, 0)$, qui est sur l'axe des $x$, n'existerait pas.

> **Piège n°3** : choisir la pièce la plus rentable sur une seule ressource. Par heure de tour, B rapporte 20 € et A 15 €. Mais 60 kg de matière ne donnent que 60 pièces B, pour 1 200 €, avec 40 heures de tour vides. Seul le calcul aux sommets donne le bon plan.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire une région et trouver le maximum

Les contraintes d'un problème sont :

$$x + 2y \leq 80 \qquad 3x + y \leq 90 \qquad x \geq 0 \,;\; y \geq 0$$

1. Donnez les sommets de la région des possibles.
2. Quel sommet maximise $Z = 2x + 3y$ ?

**Solution**

1. Sur les axes : $(0 \,;\, 0)$, puis $(0 \,;\, 40)$ pour la première frontière (elle coupe l'axe des $y$ plus bas que la seconde, qui le coupe en 90) et $(30 \,;\, 0)$ pour la seconde (elle coupe l'axe des $x$ avant la première, qui le coupe en 80). Le croisement des deux frontières vient de $y = 90 - 3x$, remplacé dans la première équation :

   $$x + 2(90 - 3x) = 80$$

   $$x + 180 - 6x = 80$$

   $$x = 20 \qquad y = 90 - 3 \times 20 = 30$$

   Vérification : $20 + 2 \times 30 = 80$ et $3 \times 20 + 30 = 90$. Les sommets sont $(0 \,;\, 0)$, $(0 \,;\, 40)$, $(20 \,;\, 30)$ et $(30 \,;\, 0)$.

2. On calcule $Z$ à chaque sommet :

   $$Z(0 \,;\, 40) = 120 \qquad Z(20 \,;\, 30) = 40 + 90 = 130 \qquad Z(30 \,;\, 0) = 60$$

   Le maximum est 130, au sommet $(20 \,;\, 30)$.

::: demonstration

**Données.** Contraintes $x + 2y \leq 80$, $3x + y \leq 90$, $x \geq 0$, $y \geq 0$ ; objectif $Z = 2x + 3y$.

**Raisonnement.** Démonstration directe : l'intersection des deux frontières donne un sommet, puis on compare l'objectif aux sommets du polygone.

On tire $y$ de la seconde frontière :

$$y = 90 - 3x$$

On remplace $y$ dans la première frontière :

$$x + 2(90 - 3x) = 80$$

On développe :

$$x + 180 - 6x = 80$$

On regroupe les termes en $x$ :

$$-5x = -100$$

On divise par $-5$ :

$$x = 20$$

On en déduit $y$ :

$$y = 90 - 3 \times 20 = 30$$

On calcule l'objectif au sommet trouvé et aux sommets des axes :

$$Z(20 \,;\, 30) = 2 \times 20 + 3 \times 30 = 130$$

Les autres sommets donnent $Z(0 \,;\, 40) = 120$, $Z(30 \,;\, 0) = 60$ et $Z(0 \,;\, 0) = 0$, plus petits :

$$130 > 120 > 60 > 0$$

Le maximum d'un objectif linéaire sur un polygone est atteint en un sommet (section « Le meilleur plan est sur un sommet ») : comparer les quatre sommets suffit.

**Conclusion.** Les sommets sont $(0 \,;\, 0)$, $(0 \,;\, 40)$, $(20 \,;\, 30)$ et $(30 \,;\, 0)$ ; le maximum de $Z$ vaut 130, en $(20 \,;\, 30)$.

:::

```python run
from fractions import Fraction
from itertools import combinations

PROFIT_X = 2
PROFIT_Y = 3

constraints = [(1, 2, 80), (3, 1, 90), (-1, 0, 0), (0, -1, 0)]


def intersection(first, second):
    a1, b1, c1 = first
    a2, b2, c2 = second
    determinant = a1 * b2 - a2 * b1
    if determinant == 0:
        return None                  # frontières parallèles
    x = Fraction(c1 * b2 - c2 * b1, determinant)
    y = Fraction(a1 * c2 - a2 * c1, determinant)
    return x, y


def is_feasible(point):
    x, y = point
    return all(a * x + b * y <= c for a, b, c in constraints)


vertices = set()
for first, second in combinations(constraints, 2):
    point = intersection(first, second)
    if point is not None and is_feasible(point):
        vertices.add(point)

for x, y in sorted(vertices):
    print(f"({x} ; {y}) : Z = {PROFIT_X * x + PROFIT_Y * y}")
```

![Exercice 1 : région x + 2y ≤ 80, 3x + y ≤ 90 ; sommets (0 ; 0), (0 ; 40), (20 ; 30), (30 ; 0) ; Z = 2x + 3y vaut 0, 120, 130 et 60 ; maximum 130 en (20 ; 30)](img/lp-graphe-ex1.svg)

**Sur le graphe.**

- **Droite bleue.** $x + 2y = 80$, peu pentue.
- **Droite violette.** $3x + y = 90$, très pentue ; elle croise la bleue en $(20 \,;\, 30)$.
- **Droite orange pointillée.** $Z = 130$ ne touche la région qu'en ce point.
- **Interprétation.** Elle passe juste au-dessus de $(0 \,;\, 40)$, où $Z$ ne vaut que 120.

## Exercice 2 — Acheter des heures de tour ?

Dans l'atelier de l'exemple, le plan optimal est 40 A et 20 B, pour 1 600 €. Un sous-traitant propose des heures de tour à 12 € l'heure.

1. Combien rapporte chaque heure de tour en plus ? Jusqu'à combien d'heures ce gain reste-t-il valable ?
2. L'offre à 12 € l'heure est-elle intéressante ?

**Solution**

1. Avec $h$ heures en plus, le sommet optimal reste le croisement du tour et de la matière :

   $$2x + y = 100 + h \qquad x + y = 60$$

   $$x = 40 + h \qquad y = 20 - h$$

   $$Z = 30(40 + h) + 20(20 - h) = 1\,600 + 10h$$

   Chaque heure rapporte 10 € : c'est le prix dual du tour. Cela tient tant que $y = 20 - h$ reste positif, donc jusqu'à $h = 20$ heures : le plan devient alors 60 pièces A et aucune B, pour 1 800 €.

   Au-delà, la matière est entièrement prise par les pièces A, et une heure de plus ne sert plus à rien.

2. Une heure achetée 12 € rapporte 10 € : chaque heure fait perdre 2 €. Pour 10 heures, par exemple :

   $$10 \times 10 - 10 \times 12 = -20 \text{ €}$$

   L'offre n'est intéressante qu'à moins de 10 € l'heure.

::: demonstration

**Données.** Frontières $2x + y = 100 + h$ et $x + y = 60$ ; profit $Z = 30x + 20y$ ; heure achetée 12 €.

**Raisonnement.** Démonstration directe : on résout le système des deux frontières en fonction de $h$, puis on reporte dans le profit.

On soustrait la seconde frontière à la première :

$$x = 100 + h - 60 = 40 + h$$

On en déduit $y$ :

$$y = 60 - (40 + h) = 20 - h$$

On remplace dans le profit :

$$Z = 30(40 + h) + 20(20 - h)$$

On développe et on regroupe :

$$Z = 1\,600 + 10h$$

Le plan reste possible tant que $y \geq 0$ :

$$20 - h \geq 0, \quad \text{soit} \quad h \leq 20$$

Les pentes ne dépendent pas de $h$ : celle du profit, $-1{,}5$, reste entre celle de la matière, $-1$, et celle du tour, $-2$. Tant qu'il existe, ce croisement reste donc le sommet optimal.

Le bilan d'une heure achetée vaut :

$$10 - 12 = -2$$

**Conclusion.** Une heure de tour rapporte 10 € jusqu'à 20 heures (profit plafonné à 1 800 €) ; achetée 12 €, elle fait perdre 2 €.

:::

```python run
PROFIT_A = 30                        # € par pièce A
PROFIT_B = 20                        # € par pièce B
BEST_PROFIT = 1600                   # € au plan optimal (40 ; 20)
HOUR_PRICE = 12                      # € par heure achetée
MAX_USEFUL_HOURS = 20                # au-delà de 20 h, y deviendrait négatif

for extra_hours in (0, 10, 20, 30):
    useful_hours = min(extra_hours, MAX_USEFUL_HOURS)
    x = 40 + useful_hours
    y = 20 - useful_hours
    profit = PROFIT_A * x + PROFIT_B * y
    balance = profit - BEST_PROFIT - HOUR_PRICE * extra_hours
    print(f"h = {extra_hours:2} : plan ({x} ; {y}), Z = {profit} €, "
          f"bilan à {HOUR_PRICE} €/h = {balance} €")
```

![Exercice 2 : chaque heure de tour achetée rapporte 10 € tant qu'il y en a au plus 20 ; le profit passe de 1 600 € à 1 800 € puis plafonne ; au prix de 12 € l'heure, le coût dépasse le gain dès la première heure](img/lp-graphe-ex2.svg)

**Sur le graphe.**

- **Dessin 1.** La droite du tour recule de 100 h à 120 h ; le sommet glisse sur la droite violette, de $S(40 \,;\, 20)$ à $(60 \,;\, 0)$.
- **Gain en vert.** Il monte de 10 € par heure jusqu'à 20 heures, puis reste plat à 200 €.
- **Coût en rouge.** 12 € par heure, toujours au-dessus : à 10 heures, on paie 120 € pour gagner 100 €.
- **Interprétation.** Le prix dual fixe le prix maximal à payer pour une ressource.

## Exercice 3 — La meilleure journée de tôlerie (exercice pivot : gestion de production)

Une tôlerie découpe au laser puis plie deux pièces :

- un support demande 3 min de laser et 2 min de pliage, et rapporte 4 € ;
- une équerre demande 2 min de laser et 4 min de pliage, et rapporte 5 €.

Chaque jour, le laser et la presse plieuse sont disponibles 240 minutes chacun, et le client n'achète pas plus de 50 équerres par jour.

![Atelier de tôlerie : la découpe laser (240 minutes) puis la presse plieuse (240 minutes) ; le support demande 3 min de laser et 2 min de pliage, rapporte 4 € ; l'équerre 2 min de laser et 4 min de pliage, rapporte 5 € ; au plus 50 équerres vendues](img/lp-tolerie.svg)

1. Écrivez le problème avec $x$ supports et $y$ équerres par jour.
2. Trouvez les sommets de la région des possibles.
3. Quel est le meilleur plan ? Quelles contraintes sont actives ?
4. Un commercial propose de chercher des clients pour 20 équerres de plus par jour. Le profit augmenterait-il ?

**Solution**

1. Le problème s'écrit :

   $$\max \; Z = 4x + 5y$$

   $$3x + 2y \leq 240 \;\text{(laser)} \qquad 2x + 4y \leq 240 \;\text{(pliage)} \qquad y \leq 50 \;\text{(marché)} \qquad x \geq 0 \,;\; y \geq 0$$

2. Sur les axes : $(0 \,;\, 0)$, $(0 \,;\, 50)$ (le marché coupe avant le pliage, qui donnerait $y = 60$) et $(80 \,;\, 0)$ (le laser coupe avant le pliage, qui donnerait $x = 120$). Le marché croise le pliage en :

   $$2x + 4 \times 50 = 240 \qquad x = 20$$

   Le laser croise le pliage : on multiplie la première équation par 2 et on lui soustrait la seconde,

   $$6x + 4y - (2x + 4y) = 480 - 240 \qquad x = 60$$

   $$y = \frac{240 - 3 \times 60}{2} = 30$$

   Les sommets sont $(0 \,;\, 0)$, $(0 \,;\, 50)$, $(20 \,;\, 50)$, $(60 \,;\, 30)$ et $(80 \,;\, 0)$. On vérifie par exemple $(20 \,;\, 50)$ dans le laser : $60 + 100 = 160 \leq 240$.

3. On calcule $Z$ aux sommets :

   $$Z(0 \,;\, 50) = 250 \qquad Z(20 \,;\, 50) = 80 + 250 = 330$$

   $$Z(60 \,;\, 30) = 240 + 150 = 390 \qquad Z(80 \,;\, 0) = 320$$

   Le meilleur plan est 60 supports et 30 équerres, pour 390 € par jour. Le laser ($180 + 60 = 240$ min) et la presse plieuse ($120 + 120 = 240$ min) sont saturés.

   Le marché ne l'est pas : 30 équerres pour 50 possibles.

4. Non. La contrainte du marché n'est pas active : on ne vend déjà que 30 équerres sur 50. Son prix dual est nul, et lever cette limite ne change ni le sommet optimal ni le profit. Pour gagner plus, il faudrait des minutes de laser ou de pliage.

::: demonstration

**Données.** $\max Z = 4x + 5y$ ; laser $3x + 2y \leq 240$ ; pliage $2x + 4y \leq 240$ ; marché $y \leq 50$ ; $x, y \geq 0$.

**Raisonnement.** Démonstration directe : l'intersection des frontières du laser et du pliage, puis on compare le profit aux autres sommets.

On multiplie la frontière du laser par 2 :

$$6x + 4y = 480$$

On lui soustrait la frontière du pliage :

$$(6x + 4y) - (2x + 4y) = 480 - 240$$

On simplifie :

$$4x = 240$$

On divise par 4 :

$$x = 60$$

On remplace dans la frontière du laser :

$$y = \frac{240 - 3 \times 60}{2} = 30$$

On calcule le profit en ce sommet :

$$Z(60 \,;\, 30) = 4 \times 60 + 5 \times 30 = 390$$

Les autres sommets donnent 0, 250, 330 et 320, tous plus petits que 390 ; le maximum d'un objectif linéaire sur un polygone étant atteint en un sommet, 390 est le maximum. Au plan optimal, le marché garde du jeu :

$$30 < 50$$

**Conclusion.** Le meilleur plan est 60 supports et 30 équerres, pour 390 € ; le marché n'est pas actif, son prix dual est nul.

:::

```python run
from itertools import combinations

PROFIT_SUPPORT = 4                   # € par support
PROFIT_BRACKET = 5                   # € par équerre
TOLERANCE = 1e-9                     # marge pour les arrondis des flottants

# laser, pliage, puis x >= 0 et y >= 0 ; le marché (y <= m) s'ajoute à part
machine_constraints = [(3, 2, 240), (2, 4, 240), (-1, 0, 0), (0, -1, 0)]


def intersection(first, second):
    a1, b1, c1 = first
    a2, b2, c2 = second
    determinant = a1 * b2 - a2 * b1
    if determinant == 0:
        return None                  # frontières parallèles
    x = (c1 * b2 - c2 * b1) / determinant
    y = (a1 * c2 - a2 * c1) / determinant
    return x + 0.0, y + 0.0          # + 0.0 : écrit 0 et non -0


def vertices(constraints):
    found = set()
    for first, second in combinations(constraints, 2):
        point = intersection(first, second)
        if point is None:
            continue
        x, y = point
        if all(a * x + b * y <= c + TOLERANCE for a, b, c in constraints):
            found.add(point)
    return sorted(found)


def profit(point):
    x, y = point
    return PROFIT_SUPPORT * x + PROFIT_BRACKET * y


market_50 = machine_constraints + [(0, 1, 50)]
for vertex in vertices(market_50):
    print(f"({vertex[0]:g} ; {vertex[1]:g}) : Z = {profit(vertex):g} €")

for market in (50, 70):
    constraints = machine_constraints + [(0, 1, market)]
    best_profit = max(profit(vertex) for vertex in vertices(constraints))
    print(f"marché {market} : Z max = {best_profit:g} €")
```

![Exercice 3 : région de la tôlerie, sommets (0 ; 0), (0 ; 50), (20 ; 50), (60 ; 30), (80 ; 0) ; Z = 4x + 5y vaut 0, 250, 330, 390, 320 ; maximum 390 € en (60 ; 30), 60 supports et 30 équerres](img/lp-graphe-ex3.svg)

**Sur le graphe.**

- **Région verte.** Cinq sommets, limités par la droite bleue du laser, la violette du pliage et la rouge pointillée du marché, $y = 50$.
- **Droite orange.** $Z = 390$ touche la région seulement en $(60 \,;\, 30)$, croisement du laser et du pliage.
- **Interprétation.** Ce point est bien en dessous de la limite du marché : monter la droite rouge ne changerait rien au meilleur plan.

# Ce qu'il faut retenir

- Un problème de programmation linéaire a des variables de décision, un objectif linéaire et des contraintes linéaires, sans oublier la non-négativité.
  - $\boldsymbol{\max Z = c_1 x + c_2 y \text{ sous } a_{i1} x + a_{i2} y \leq b_i \,;\; x, y \geq 0}$
- Chaque contrainte est un demi-plan ; on trouve le bon côté en testant l'origine. Les plans possibles forment un polygone.
- Un sommet est le croisement de deux frontières : il se calcule en résolvant un système de deux équations, puis se vérifie dans toutes les contraintes.
- Le meilleur plan est sur un sommet : on calcule l'objectif aux sommets et on garde le meilleur.
  - $\boldsymbol{Z_{\max} = \max_{\text{sommets}} (c_1 x + c_2 y)}$
- Une contrainte active a un prix dual, le gain d'une unité de ressource en plus ; une contrainte non active a un prix dual nul.
  - $\boldsymbol{\text{prix dual} = \dfrac{\Delta Z}{\Delta b}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Écrire le problème | $\max Z$ sous $a_{i1}x + a_{i2}y \leq b_i$, $x, y \geq 0$ | Les formules |
| Garder le bon côté d'une contrainte | tester l'origine | Les formules |
| Trouver un sommet | résoudre le système de deux frontières | Exercice 1 |
| Trouver le meilleur plan | $Z$ calculé à chaque sommet | Exemple travaillé |
| Savoir ce que vaut une ressource | prix dual $\Delta Z / \Delta b$ de la contrainte active | Exercice 2 |
| Savoir si une limite gêne | contrainte non active : prix dual nul | Exercice 3 |

# Ressources et liens

- [Vidéos : programmation linéaire, méthode graphique (YouTube)](https://www.youtube.com/results?search_query=programmation+lin%C3%A9aire+m%C3%A9thode+graphique)
- [Vidéos : programmation linéaire, exercice corrigé de production (YouTube)](https://www.youtube.com/results?search_query=programmation+lin%C3%A9aire+exercice+corrig%C3%A9+production)
- [Vidéos : prix dual et analyse de sensibilité (YouTube)](https://www.youtube.com/results?search_query=prix+dual+programmation+lin%C3%A9aire)
- [Wikipédia, optimisation linéaire](https://fr.wikipedia.org/wiki/Optimisation_lin%C3%A9aire)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
