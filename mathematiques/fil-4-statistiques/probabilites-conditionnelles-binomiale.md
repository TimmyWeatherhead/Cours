---
titre: Probabilités conditionnelles et loi binomiale
niveau: intermediaire
tags: [premiere, probabilités, arbres, conditionnelles, binomiale, échantillon]
ordre: 3
resume: Les arbres pondérés (probas conditionnelles, probabilités totales) et la loi binomiale (n tirages indépendants) — l'outil du contrôle par échantillon.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [probabilités simples](probabilites-simples.md) · [statistiques descriptives](statistiques-descriptives.md) · **Sert à** : loi normale et échantillonnage (Tle) → estimation et tests (F115, BUT) → MSP (BUT)

# Ce que la notion représente

Deux questions se posent dès qu'un lot passe par plusieurs machines ou plusieurs contrôles :

1. **Et si on sait d'où vient la pièce ?** → probabilité **conditionnelle** : on se place sur une branche de l'arbre.
2. **Et si on répète le tirage n fois ?** → loi **binomiale** : on compte les succès sur $n$ branches indépendantes.

```mermaid
flowchart LR
    R["Pièce au hasard"] --> A{"Machine ?"}
    A -- "0,6 : machine A" --> C{"Conforme ?"}
    A -- "0,4 : machine B" --> D{"Conforme ?"}
    C -- "0,98" --> O1["A et conforme : 0,588"]
    C -- "0,02" --> O2["A et défectueuse : 0,012"]
    D -- "0,95" --> O3["B et conforme : 0,38"]
    D -- "0,05" --> O4["B et défectueuse : 0,02"]
    T["P(défectueuse) = 0,012 + 0,02 = 0,032<br/>= probabilités totales"]
    O2 --- T
    O4 --- T
```

> **À retenir** : sur un arbre, on **multiplie** le long d'une branche, on **additionne** entre branches qui mènent au même résultat.

# La formule

**Probabilités conditionnelles et totales :**

$$P_B(A) = \frac{P(A \cap B)}{P(B)} \qquad P(A \cap B) = P(B) \cdot P_B(A) \qquad P(A) = P(B)\,P_B(A) + P(\bar{B})\,P_{\bar{B}}(A)$$

**Loi binomiale** ($n$ répétitions indépendantes, probabilité de succès $p$) :

$$P(X = k) = \binom{n}{k}\,p^k\,(1-p)^{n-k} \qquad E(X) = np \qquad \sigma(X) = \sqrt{np(1-p)}$$

| Symbole | Signification | Remarque |
|---|---|---|
| $P_B(A)$ | probabilité de $A$ **sachant** $B$ | on lit $P_B(A)$ sur la branche partant de $B$ |
| $n$ | nombre de tirages | ex. : nombre de pièces contrôlées |
| $k$ | nombre de succès comptés | ex. : nombre de défectueuses |
| $p$ | probabilité de succès à chaque tirage | constante, tirages indépendants |
| $\binom{n}{k}$ | nombre de façons de placer les $k$ succès | $\binom{5}{2} = 10$ |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Probas simples<br/>(3ème)"] --> N["Arbres pondérés<br/>et binomiale"] --> E1["Loi normale et<br/>échantillonnage (Tle)"]
    N --> E2["Diagnostic : la pièce est<br/>défectueuse, de quelle machine ?"]
    E1 --> E3["Estimation et tests (F115),<br/>MSP (BUT)"]
```

En 3ème, une probabilité décrivait **un** tirage. Ici, on enchaîne : la pièce vient d'une machine **puis** est contrôlée, ou on prélève $n$ pièces **une par une**. Ces deux idées (conditionner, répéter) sont les briques de base du contrôle qualité ; la loi normale les prolongera quand on passera du comptage à la mesure continue.

# Exemple travaillé

Un contrôle prélève 5 pièces dans un lot où $p = 0{,}02$ de pièces défectueuses. Probabilité d'avoir **exactement 1** défectueuse ?

$$P(X = 1) = \binom{5}{1}\,(0{,}02)^1\,(0{,}98)^4 = 5 \times 0{,}02 \times 0{,}9224 \approx 0{,}092$$

Soit environ 9,2 %. Et l'espérance : $E(X) = 5 \times 0{,}02 = 0{,}1$ défectueuse par échantillon de 5 — sur 100 échantillons, on en attend environ 10.

# Pièges classiques

> **Piège classique** : additionner le long de l'arbre au lieu de multiplier. La probabilité d'un **chemin** (machine A **puis** conforme) est un produit $P(A) \times P_A(\text{conforme})$ ; on n'additionne qu'entre chemins **distincts** qui réalisent le même événement.

> **Piège n°2** : utiliser la binomiale quand les tirages ne sont pas indépendants ou que $p$ change. Prélever **sans remise** dans un petit lot change $p$ à chaque tirage : la binomiale ne s'applique plus telle quelle.

> **Piège n°3** : confondre $P(X = 1)$ et $P(X \ge 1)$. "Au moins une pièce défectueuse" se calcule par le contraire : $P(X \ge 1) = 1 - P(X = 0) = 1 - (0{,}98)^5 \approx 0{,}096$, un peu plus que $P(X = 1) \approx 0{,}092$ : la différence vient des cas à 2, 3, 4 ou 5 défectueuses.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Arbre à deux machines

L'atelier a deux tours : T1 (60 % de la production, 3 % de rebut) et T2 (40 %, 5 % de rebut).

1. Probabilité qu'une pièce prise au hasard soit un rebut ?
2. On trouve un rebut : probabilité qu'il vienne de T2 ?

**Solution**

1. $P(\text{rebut}) = 0{,}6 \times 0{,}03 + 0{,}4 \times 0{,}05 = 0{,}018 + 0{,}02 = 0{,}038$.
2. $P_{\text{rebut}}(\text{T2}) = \dfrac{P(\text{T2} \cap \text{rebut})}{P(\text{rebut})} = \dfrac{0{,}02}{0{,}038} \approx 0{,}53$. Bien que T2 ne produise que 40 % des pièces, elle produit **plus de la moitié des rebuts** : c'est l'intérêt du conditionnement.

## Exercice 2 — Échantillon de contrôle (exercice pivot : contrôle qualité)

**Énoncé.** Un lot a un taux de défectueux de $p = 0{,}04$. On contrôle un échantillon de 10 pièces.

1. Quelle loi suit $X$, le nombre de pièces défectueuses de l'échantillon ?
2. Probabilité d'avoir exactement 0 défectueuse ? Exactement 2 ?
3. Probabilité d'avoir **au moins une** défectueuse ? Le client refuse tout lot dont un échantillon de 10 contient au moins une défectueuse : quelle est la probabilité de rejet ?

**Solution**

1. $X \sim \mathcal{B}(10 \,; 0{,}04)$ : 10 tirages indépendants, même $p$, on compte les succès.
2. $P(X = 0) = (0{,}96)^{10} \approx 0{,}665$ ; $P(X = 2) = \binom{10}{2}(0{,}04)^2(0{,}96)^8 = 45 \times 0{,}0016 \times 0{,}7214 \approx 0{,}052$.
3. $P(X \ge 1) = 1 - P(X = 0) = 1 - 0{,}665 \approx 0{,}335$. **Un tiers des échantillons rejetteront le lot**, alors que le lot n'a que 4 % de défectueux : voilà pourquoi les plans d'échantillonnage (au BUT) calculent soigneusement ce risque — et pourquoi on agrandit l'échantillon quand l'enjeu est grand.

# Ce qu'il faut retenir

- Arbre : **multiplier** le long d'une branche, **additionner** entre branches.
- $P_B(A) = \frac{P(A \cap B)}{P(B)}$ : le conditionnement réaligne les proportions sur une sous-population.
- $X \sim \mathcal{B}(n\,; p)$ : compter les succès de $n$ tirages indépendants ; $E(X) = np$.
- Image mentale : l'arbre pondéré pour un parcours, les bâtons de la binomiale pour n tirages.
- En GMP : plans d'échantillonnage, risque de rejet d'un lot, diagnostic de machine.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Probabilité d'un parcours | $P(A) \times P_A(B)$ | La formule |
| Probabilité "globale" | probabilités totales : somme des chemins | La formule |
| Retrouver la cause | $P_B(A) = \frac{P(A \cap B)}{P(B)}$ | Exercice 1 |
| "Exactement k succès" | $\binom{n}{k}p^k(1-p)^{n-k}$ | La formule |
| "Au moins un" | $1 - P(X = 0)$ | Pièges classiques |
| Nombre moyen de succès | $E(X) = np$ | La formule |

# Ressources et liens

- [Yvan Monka — Probabilités conditionnelles](https://www.youtube.com/results?search_query=yvan+monka+probabilit%C3%A9s+conditionnelles+arbres)
- [Yvan Monka — Loi binomiale](https://www.youtube.com/results?search_query=yvan+monka+loi+binomiale)
- [Ilemaths — exercices sur les probabilités](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
