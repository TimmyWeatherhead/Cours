---
titre: Probabilités conditionnelles et loi binomiale
niveau: intermediaire
classe: Première
tags: [premiere, probabilités, arbres, conditionnelles, binomiale, échantillon]
ordre: 3
resume: Les arbres pondérés (probabilités conditionnelles, probabilités totales) et la loi binomiale (n tirages indépendants), l'outil du contrôle par échantillon et des règles d'acceptation d'un lot.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [probabilités simples](probabilites-simples.md), [statistiques descriptives](statistiques-descriptives.md) · **Sert à** : [loi normale et échantillonnage](loi-normale-echantillonnage.md), [estimation et tests](estimation-tests-hypothese.md), [MSP et capabilité](msp-capabilite.md)

# Ce que la notion représente

## Quand on sait déjà quelque chose

Un atelier a deux machines. La machine A fait 60 % des pièces avec 2 % de rebut ; la machine B fait 40 % des pièces avec 5 % de rebut. Si l'on sait qu'une pièce vient de B, sa probabilité d'être un rebut n'est plus la probabilité globale : c'est 5 %. On s'est placé dans une **sous-population**, les pièces de B. C'est une **probabilité conditionnelle** : la probabilité d'un événement **sachant** qu'un autre est réalisé.

## L'arbre pondéré

On représente les étapes successives par un arbre : d'abord la machine, puis le résultat du contrôle. Chaque branche porte une probabilité. Pour suivre un chemin (machine A **puis** rebut), on **multiplie** les probabilités des branches. Pour un événement atteint par plusieurs chemins (rebut, par A ou par B), on **additionne** les chemins : c'est la formule des **probabilités totales**.

## Remonter à la cause

L'arbre se lit aussi à l'envers. On trouve un rebut : de quelle machine vient-il le plus probablement ? Parmi tous les rebuts, on cherche la part qui vient de B. Cette question de diagnostic est très fréquente en atelier.

## Répéter un tirage : la loi binomiale

Un contrôle prélève 10 pièces. Chaque pièce est défectueuse avec la même probabilité $p$, indépendamment des autres. Le nombre $X$ de pièces défectueuses dans l'échantillon peut valoir 0, 1, 2… jusqu'à 10. La **loi binomiale** donne la probabilité de chacune de ces valeurs. C'est l'outil des **règles d'acceptation** : « on accepte le lot si l'échantillon contient au plus une défectueuse ».

```mermaid
flowchart TB
    Q["Deux questions"] --> C["On sait d'où<br/>vient la pièce"]
    Q --> R["On répète<br/>n tirages"]
    C --> A["Arbre : multiplier<br/>sur une branche"]
    A --> T["Additionner<br/>les chemins"]
    R --> B["Loi binomiale :<br/>compter les succès"]
    B --> E["E(X) = np"]
```

> **À retenir** : sur un arbre, on **multiplie** le long d'une branche et on **additionne** entre les branches qui mènent au même résultat. La loi binomiale compte les succès de $n$ tirages indépendants de même probabilité $p$.

# Les formules

## Probabilité conditionnelle et probabilités totales

La probabilité de $A$ sachant $B$ (avec $P(B) \neq 0$) :

$$P_B(A) = \frac{P(A \cap B)}{P(B)}$$

On en tire la probabilité d'un chemin de l'arbre :

$$P(A \cap B) = P(B) \times P_B(A)$$

Et, si $B$ et $\bar{B}$ séparent toute la production, les probabilités totales :

$$P(A) = P(B) \times P_B(A) + P(\bar{B}) \times P_{\bar{B}}(A)$$

**Ce que cela représente.** Le premier dessin est l'arbre de l'atelier. Chaque feuille porte le produit des branches : $0{,}6 \times 0{,}02 = 0{,}012$ pour « A et rebut », $0{,}4 \times 0{,}05 = 0{,}020$ pour « B et rebut ». La probabilité d'un rebut additionne ces deux chemins :

$$P(\text{rebut}) = 0{,}012 + 0{,}020 = 0{,}032$$

![Arbre pondéré : machine A (0,6) puis conforme (0,98) ou rebut (0,02), machine B (0,4) puis conforme (0,95) ou rebut (0,05) ; produits 0,588, 0,012, 0,380 et 0,020 ; P(rebut) = 0,012 + 0,020 = 0,032](img/bin-arbre.svg)

**Ce que cela représente aussi.** Le second dessin représente toute la production par un carré d'aire 1. La largeur de chaque colonne est la part de la machine (0,6 et 0,4), la hauteur rouge est son taux de rebut : chaque rectangle rouge a pour aire la probabilité du chemin. À l'échelle exacte, les rebuts sont des bandes très fines ; le panneau 2 les agrandit dix fois en hauteur. La probabilité qu'un rebut vienne de B est la part de l'aire rouge qui est dans la colonne B :

$$P_{\text{rebut}}(B) = \frac{0{,}020}{0{,}032} = 0{,}625$$

![1. Un carré d'aire 1 partagé en deux colonnes de largeurs 0,6 (A) et 0,4 (B), avec une fine bande rouge en bas de chacune : aires 0,012 et 0,020. 2. Les bandes rouges agrandies dix fois en hauteur ; la part de B dans l'aire rouge vaut 0,020 / 0,032 = 0,625](img/bin-aires.svg)

## La loi binomiale

On répète $n$ fois, de façon indépendante, une épreuve qui réussit avec la probabilité $p$. Le nombre de succès $X$ suit la loi binomiale $\mathcal{B}(n \,; p)$ :

$$P(X = k) = \binom{n}{k}\, p^k\, (1-p)^{n-k}$$

Son espérance (nombre moyen de succès) et son écart-type :

$$E(X) = np \qquad \sigma(X) = \sqrt{np(1-p)}$$

**Ce que cela représente.** Pour 2 défectueuses parmi 5 pièces, chaque façon précise de les placer (par exemple D D C C C) a la probabilité $p \times p \times (1-p)^3 = p^2 (1-p)^3$. Le dessin aligne les 10 façons possibles : c'est le coefficient $\binom{5}{2} = 10$. D'où

$$P(X = 2) = 10\, p^2 (1-p)^3$$

![Les 10 façons de placer 2 pièces défectueuses (D) parmi 5 : DDCCC, DCDCC, DCCDC, DCCCD, CDDCC, CDCDC, CDCCD, CCDDC, CCDCD, CCCDD ; chacune a la probabilité p²(1 − p)³](img/bin-arrangements.svg)

**Ce que cela représente aussi.** Le diagramme en bâtons montre la loi $\mathcal{B}(10 \,; 0{,}2)$ : 10 pièces, chacune défectueuse avec la probabilité 0,2. Le bâton le plus haut est en $k = 2$ (0,302), exactement à l'espérance :

$$E(X) = 10 \times 0{,}2 = 2$$

L'écart-type vaut

$$\sigma = \sqrt{10 \times 0{,}2 \times 0{,}8} = \sqrt{1{,}6} \approx 1{,}26$$

La bande de $E - \sigma$ à $E + \sigma$, de 0,74 à 3,26, contient les bâtons 1, 2 et 3, soit $0{,}268 + 0{,}302 + 0{,}201 = 0{,}771$ de la probabilité.

![Diagramme en bâtons de la loi B(10 ; 0,2) : 0,107, 0,268, 0,302, 0,201, 0,088, 0,026, 0,006 pour k = 0 à 6 ; espérance 2 en pointillé violet ; bande E ± σ de 0,74 à 3,26](img/bin-loi.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $P_B(A)$ | probabilité de $A$ **sachant** $B$ | taux de rebut de la machine B |
| $A \cap B$ | $A$ et $B$ à la fois | la pièce vient de B **et** c'est un rebut |
| $n$ | nombre de tirages | taille de l'échantillon contrôlé |
| $p$ | probabilité de succès à chaque tirage | taux de défectueux du lot |
| $k$ | nombre de succès comptés | défectueuses trouvées |
| $\binom{n}{k}$ | nombre de façons de placer $k$ succès parmi $n$ | $\binom{5}{2} = 10$ |
| $E(X) = np$ | nombre moyen de succès | défectueuses attendues par échantillon |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Probabilités<br/>simples"] --> N["Arbres et<br/>loi binomiale"]
    N --> L["Loi normale :<br/>n grand"]
    N --> D["Diagnostic :<br/>quelle machine ?"]
    L --> E["Estimation, tests<br/>(BUT)"]
    L --> M["MSP, plans<br/>d'échantillonnage (BUT)"]
```

Les [probabilités simples](probabilites-simples.md) décrivaient **un** tirage. Ici on enchaîne : la pièce vient d'une machine **puis** passe au contrôle, ou l'on prélève $n$ pièces **une par une**. Quand $n$ devient grand, les bâtons de la binomiale dessinent une cloche : c'est la [loi normale](loi-normale-echantillonnage.md), qui prend le relais en terminale. Au BUT, [l'estimation](estimation-tests-hypothese.md) utilise la binomiale pour juger un taux de défectueux, et la [MSP](msp-capabilite.md) s'en sert pour les cartes de contrôle par attributs.

# Exemple travaillé

**Un contrôle prélève 5 pièces dans une production où chaque pièce est défectueuse avec la probabilité $p = 0{,}02$, indépendamment des autres. Quelle est la probabilité de trouver exactement une pièce défectueuse ?**

**Étape 1, reconnaître la loi.** On répète 5 fois la même épreuve (la pièce est-elle défectueuse ?), de façon indépendante, avec la même probabilité 0,02. Le nombre $X$ de défectueuses suit la loi $\mathcal{B}(5 \,; 0{,}02)$.

**Étape 2, compter les façons.** La pièce défectueuse peut être la 1re, la 2e… ou la 5e : $\binom{5}{1} = 5$ façons.

**Étape 3, calculer.** Chaque façon a la probabilité $0{,}02 \times 0{,}98^4$, avec $0{,}98^4 \approx 0{,}9224$ :

$$P(X = 1) = 5 \times 0{,}02 \times 0{,}98^4$$

$$P(X = 1) \approx 5 \times 0{,}02 \times 0{,}9224 \approx 0{,}092$$

**Étape 4, l'espérance.**

$$E(X) = 5 \times 0{,}02 = 0{,}1$$

En moyenne, 0,1 défectueuse par échantillon de 5 : sur 100 échantillons, on en trouvera une dizaine en tout.

```python run
from math import comb
n, p = 5, 0.02
for k in range(n + 1):
    print(f"P(X = {k}) = {comb(n, k) * p**k * (1 - p)**(n - k):.6f}")
print(f"E(X) = {n * p}")
```

![1. Loi B(5 ; 0,02) : bâton de 0,904 en k = 0, 0,092 en k = 1 (en rouge), les autres invisibles. 2. Zoom sur k = 1 à 3 jusqu'à 0,1 : 0,0922, 0,0038 et 0,00008](img/bin-graphe-ex.svg)

**Sur le graphe.** Le bâton de $k = 0$ (0,904) écrase tous les autres : dans 9 échantillons sur 10, on ne trouve aucune défectueuse. Le zoom agrandit la zone de $k = 1$ à 3 : le bâton rouge, 0,0922, est la réponse ; celui de $k = 2$ ne vaut que 0,0038, et celui de $k = 3$ est presque invisible même à cette échelle (0,00008).

# Pièges classiques

> **Piège classique** : additionner le long d'une branche au lieu de multiplier. La probabilité d'un **chemin** (machine A **puis** rebut) est un produit, $P(A) \times P_A(\text{rebut})$. On n'additionne qu'entre chemins **différents** qui mènent au même résultat.

> **Piège n°2** : confondre $P_B(A)$ et $P_A(B)$. Le taux de rebut de B, $P_B(\text{rebut}) = 0{,}05$, n'est pas la part de B dans les rebuts, $P_{\text{rebut}}(B) = 0{,}625$. La lettre en indice est ce que l'on **sait**.

> **Piège n°3** : confondre « exactement un » et « au moins un ». Au moins une défectueuse se calcule par le contraire : $P(X \geq 1) = 1 - P(X = 0) = 1 - 0{,}98^5 \approx 0{,}096$, un peu plus que $P(X = 1) \approx 0{,}092$. La différence vient des cas à 2, 3, 4 ou 5 défectueuses. Et la binomiale suppose des tirages **indépendants** de même $p$ : un prélèvement sans remise dans un petit lot ne la vérifie pas exactement.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — D'où vient le rebut ?

L'atelier a deux tours : T1 fait 60 % de la production avec 3 % de rebut, T2 fait 40 % avec 5 % de rebut.

1. Quelle est la probabilité qu'une pièce prise au hasard soit un rebut ?
2. On trouve un rebut. Quelle est la probabilité qu'il vienne de T2 ?

**Solution**

1. **Probabilités totales.** On additionne les deux chemins qui mènent à « rebut » :

   $$P(\text{rebut}) = 0{,}6 \times 0{,}03 + 0{,}4 \times 0{,}05 = 0{,}018 + 0{,}020 = 0{,}038$$

2. **Remonter à la cause.**

   $$P_{\text{rebut}}(\text{T2}) = \frac{P(\text{T2} \cap \text{rebut})}{P(\text{rebut})} = \frac{0{,}020}{0{,}038} \approx 0{,}53$$

   T2 ne fait que 40 % des pièces, mais elle produit **plus de la moitié des rebuts** : c'est elle qu'il faut régler en premier.

![1. Carré d'aire 1 : colonnes T1 (0,6) et T2 (0,4), fines bandes rouges d'aires 0,018 et 0,020. 2. Bandes agrandies dix fois en hauteur ; la part de T2 dans les rebuts vaut 0,020 / 0,038 ≈ 0,53](img/bin-graphe-ex1.svg)

**Sur le graphe.** La colonne T2 est plus étroite (0,4 contre 0,6), mais sa bande rouge est plus haute (5 % contre 3 %). Dans le zoom, le rectangle rouge de T2 (0,020) est un peu plus grand que celui de T1 (0,018) : il représente 53 % de l'aire rouge.

## Exercice 2 — Combien de pièces prélever pour détecter un défaut ?

Une production a 2 % de pièces défectueuses. On prélève $n$ pièces.

1. Exprimer la probabilité de trouver au moins une défectueuse en fonction de $n$. La calculer pour $n = 5$.
2. Combien de pièces faut-il prélever pour avoir au moins une chance sur deux d'en trouver une ?

**Solution**

1. **Au moins une.** On passe par le contraire, aucune défectueuse :

   $$P(X \geq 1) = 1 - P(X = 0) = 1 - 0{,}98^n$$

   Pour $n = 5$ : $1 - 0{,}98^5 \approx 1 - 0{,}904 = 0{,}096$.

2. **Une chance sur deux.** On cherche le plus petit $n$ tel que $1 - 0{,}98^n \geq 0{,}5$. On essaie autour de 35 :

   $$1 - 0{,}98^{34} \approx 0{,}497 \qquad 1 - 0{,}98^{35} \approx 0{,}507$$

   Il faut prélever **35 pièces**. Avec 5 pièces, on ne détecte une production à 2 % qu'une fois sur dix.

![P(X ≥ 1) = 1 − 0,98ⁿ en fonction de n de 0 à 100 : 0,096 pour 5 pièces, 0,497 pour 34, 0,507 pour 35 ; la courbe franchit la droite 0,5 entre 34 et 35](img/bin-graphe-ex2.svg)

**Sur le graphe.** Chaque point est un nombre entier de pièces, de 5 en 5, et la courbe monte de plus en plus lentement : les premières pièces prélevées apportent le plus. La droite rouge à 0,5 est franchie entre 34 pièces (0,497) et 35 pièces (0,507).

## Exercice 3 — Choisir une règle d'acceptation (exercice pivot : contrôle de réception)

**Énoncé.** Un client reçoit des lots de pièces. Un lot normal contient 4 % de défectueuses ; un lot dégradé, 20 %. À chaque livraison, il contrôle un échantillon de 10 pièces, et $X$ est le nombre de défectueuses.

1. Quelle loi suit $X$ pour un lot normal ? Calculer $P(X = 0)$ et $P(X = 2)$.
2. Règle 1 : « on refuse le lot dès qu'une pièce est défectueuse ». Avec quelle probabilité refuse-t-on un lot normal ?
3. Règle 2 : « on accepte le lot si l'échantillon contient au plus 1 défectueuse ». Calculer la probabilité de refuser un lot normal, puis celle d'accepter un lot dégradé.
4. Quelle règle choisir ?

![Contrôle de réception : à chaque livraison, le client prélève 10 pièces dans le lot et compte les défectueuses X. Un lot normal contient 4 % de défectueuses, un lot dégradé 20 %. Règle 1 : refuser dès 1 défectueuse. Règle 2 : accepter si X ≤ 1](img/bin-pivot.svg)

**Solution**

1. **La loi.** 10 pièces, indépendantes, même probabilité 0,04 : $X \sim \mathcal{B}(10 \,; 0{,}04)$.

   $$P(X = 0) = 0{,}96^{10} \approx 0{,}665$$

   $$P(X = 2) = \binom{10}{2} \times 0{,}04^2 \times 0{,}96^8 = 45 \times 0{,}0016 \times 0{,}7214 \approx 0{,}052$$

2. **Règle 1.** On refuse dès que $X \geq 1$ :

   $$P(X \geq 1) = 1 - 0{,}665 = 0{,}335$$

   **Un lot normal sur trois serait refusé** : des retours coûteux pour des lots acceptables.

3. **Règle 2.** On accepte si $X \leq 1$. Pour un lot normal :

   $$P(X = 1) = 10 \times 0{,}04 \times 0{,}96^9 \approx 0{,}277$$

   $$P(X \leq 1) = 0{,}665 + 0{,}277 = 0{,}942$$

   On ne refuse un lot normal qu'avec la probabilité $1 - 0{,}942 = 0{,}058$. Pour un lot dégradé, $X \sim \mathcal{B}(10 \,; 0{,}2)$ :

   $$P(X \leq 1) = 0{,}8^{10} + 10 \times 0{,}2 \times 0{,}8^9 \approx 0{,}107 + 0{,}268 = 0{,}376$$

   Un lot dégradé est refusé avec la probabilité $1 - 0{,}376 = 0{,}624$.

4. **Choix.** La règle 1 refuse trop de bons lots (33,5 %). La règle 2 n'en refuse que 5,8 % et arrête encore près de deux lots dégradés sur trois.

```python run
from math import comb
def P(n, p, k): return comb(n, k) * p**k * (1 - p)**(n - k)
for p in (0.04, 0.20):
    acc0 = P(10, p, 0)
    acc1 = P(10, p, 0) + P(10, p, 1)
    print(f"p = {p:.2f} : règle 1 accepte {acc0:.3f}, règle 2 accepte {acc1:.3f}")
```

![1. Lot normal, B(10 ; 0,04) : bâtons verts k = 0 (0,665) et k = 1 (0,277), acceptés à 0,942 ; rouges k ≥ 2, refusés à 0,058. 2. Lot dégradé, B(10 ; 0,20) : verts 0,107 et 0,268, acceptés à 0,376 ; refusés à 0,624](img/bin-graphe-ex3.svg)

**Sur le graphe.** En vert, les bâtons $k = 0$ et $k = 1$, ceux que la règle 2 accepte ; en rouge, ceux qu'elle refuse. Pour le lot normal (à gauche), presque toute la probabilité est en vert (0,942). Pour le lot dégradé (à droite), la cloche s'est décalée vers $k = 2$, et la plus grande part passe en rouge (0,624).

**Décision : on adopte la règle 2 (accepter si au plus 1 défectueuse sur 10) : elle ne refuse que 5,8 % des lots normaux, contre 33,5 % avec la règle 1, et refuse encore 62 % des lots dégradés ; pour arrêter davantage de lots dégradés, il faudra un échantillon plus grand.**

# Ce qu'il faut retenir

- Arbre pondéré :
  - multiplier le long d'une branche : $\boldsymbol{P(A \cap B) = P(B) \times P_B(A)}$
  - additionner les chemins : $\boldsymbol{P(A) = P(B)\,P_B(A) + P(\bar{B})\,P_{\bar{B}}(A)}$
- Remonter à la cause :
  - $\boldsymbol{P_B(A) = \frac{P(A \cap B)}{P(B)}}$
- Loi binomiale, $n$ tirages indépendants de probabilité $p$ :
  - $\boldsymbol{P(X = k) = \binom{n}{k}\, p^k (1-p)^{n-k}}$
  - $\boldsymbol{E(X) = np}$
  - $\boldsymbol{\sigma(X) = \sqrt{np(1-p)}}$
- « Au moins un » : on passe par le contraire.
  - $\boldsymbol{P(X \geq 1) = 1 - P(X = 0)}$
- Image mentale : l'arbre pour un parcours, les bâtons pour $n$ tirages.
- En GMP : diagnostic de machine, taille d'échantillon, règle d'acceptation d'un lot.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Probabilité d'un parcours | $P(B) \times P_B(A)$ | Les formules |
| Probabilité globale d'un résultat | probabilités totales : somme des chemins | Exercice 1 |
| Retrouver la cause | $P_B(A) = \frac{P(A \cap B)}{P(B)}$ | Exercice 1 |
| « Exactement $k$ succès » | $\binom{n}{k}p^k(1-p)^{n-k}$ | Exemple travaillé |
| « Au moins un » | $1 - P(X = 0)$ | Exercice 2 |
| Nombre moyen de succès | $E(X) = np$ | Les formules |
| Choisir une règle d'acceptation | $P(X \leq c)$ pour un bon et un mauvais lot | Exercice 3 |

# Ressources et liens

- [YouTube — probabilités conditionnelles et arbres pondérés](https://www.youtube.com/results?search_query=probabilit%C3%A9s+conditionnelles+arbre+pond%C3%A9r%C3%A9+premi%C3%A8re)
- [YouTube — loi binomiale, première](https://www.youtube.com/results?search_query=loi+binomiale+premi%C3%A8re+cours)
- [YouTube — coefficients binomiaux et triangle de Pascal](https://www.youtube.com/results?search_query=coefficient+binomial+triangle+de+pascal)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
