---
id: Timmy-MAT-STA-PCON-001
titre: Probabilités conditionnelles et loi binomiale
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, probabilités, arbres, conditionnelles, binomiale, échantillon]
ordre: 3
resume: Les arbres pondérés (probabilités conditionnelles, probabilités totales) et la loi binomiale (n tirages indépendants), l'outil du contrôle par échantillon et des règles d'acceptation d'un lot.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [probabilités simples](probabilites-simples.md), [statistiques descriptives](statistiques-descriptives.md) · **Sert à** : [loi normale et échantillonnage](loi-normale-echantillonnage.md), [estimation et tests](estimation-tests-hypothese.md), [MSP et capabilité](msp-capabilite.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · probabilités : probabilité conditionnelle P_A(B), arbre pondéré, probabilités totales, indépendance, variable aléatoire, espérance, répétition d'épreuves de Bernoulli (n ≤ 4) ; la loi binomiale pour n quelconque est au programme de terminale

# Ce que la notion représente

## Quand on sait déjà quelque chose

Un atelier a deux machines :

- **Machine A.** Elle fait 60 % des pièces, avec 2 % de rebut.
- **Machine B.** Elle fait 40 % des pièces, avec 5 % de rebut.

<!-- zone-niveau sachant-sous-population : 3ème → Première -->
::: niveau 3ème
Prenons 1 000 pièces : 600 viennent de A et 400 de B. A donne 2 % de 600, soit 12 rebuts ; B donne 5 % de 400, soit 20 rebuts. En tout, 32 rebuts sur 1 000 : la probabilité qu'une pièce soit un rebut vaut 0,032, soit 3,2 %.

Si l'on sait que la pièce vient de B, on ne regarde plus que les 400 pièces de B : 20 rebuts sur 400, soit 5 %. L'information a changé la probabilité. En Seconde, on parle de **probabilité conditionnelle** : la probabilité d'un événement **sachant** qu'un autre est réalisé.
:::

::: niveau Seconde
Rangeons 1 000 pièces dans un tableau croisé d'effectifs : 600 de A dont 12 rebuts, 400 de B dont 20 rebuts, soit 32 rebuts en tout. La probabilité qu'une pièce prise au hasard soit un rebut vaut :

$$P(\text{rebut}) = \frac{32}{1000} = 0{,}032$$

Si l'on sait que la pièce vient de B, on se limite à la ligne B. On obtient la **probabilité conditionnelle** de l'événement « rebut » **sachant** B, notée $P_B(\text{rebut})$ :

$$P_B(\text{rebut}) = \frac{20}{400} = 0{,}05$$

:::

::: niveau Première
Si l'on sait qu'une pièce vient de B, sa probabilité d'être un rebut n'est plus la probabilité globale : c'est 5 %. On s'est placé dans une **sous-population**, les pièces de B. C'est une **probabilité conditionnelle** : la probabilité d'un événement **sachant** qu'un autre est réalisé.
:::

::: facile
Un atelier a 2 machines : A et B.
On sait qu'une pièce vient de la machine B.
On regarde seulement les pièces de B.
La probabilité change : c'est une **probabilité conditionnelle**.
:::

## L'arbre pondéré

<!-- zone-niveau arbre-multiplier-additionner : 3ème → Première -->
::: niveau 3ème
On suit les étapes dans l'ordre : d'abord la machine, puis le contrôle. Les rebuts de A sont 2 % des 60 % de pièces faites par A. Prendre un pourcentage d'un pourcentage revient à **multiplier** : $0{,}6 \times 0{,}02 = 0{,}012$. De même pour B : $0{,}4 \times 0{,}05 = 0{,}020$.

Un rebut vient de A ou de B : on **additionne**, $0{,}012 + 0{,}020 = 0{,}032$. On retrouve les 32 rebuts sur 1 000. En Seconde, on dessine ces étapes sous forme d'**arbre** ; en Première, l'addition s'appelle la formule des **probabilités totales**.
:::

::: niveau Seconde
On construit un **arbre pondéré** : une première série de branches pour la machine (A : 0,6 ; B : 0,4), puis, au bout de chacune, le résultat du contrôle (rebut : 0,02 après A, 0,05 après B). Ces deuxièmes branches portent des probabilités conditionnelles, comme $P_B(\text{rebut}) = 0{,}05$.

Pour suivre un chemin, on **multiplie** : $0{,}4 \times 0{,}05 = 0{,}020$ pour « B et rebut ». Les deux chemins menant à un rebut s'**additionnent** : $0{,}012 + 0{,}020 = 0{,}032$. En Première, cette addition devient la formule des **probabilités totales**.
:::

::: niveau Première
On représente les étapes successives par un arbre : d'abord la machine, puis le résultat du contrôle. Chaque branche porte une probabilité. Pour suivre un chemin (machine A **puis** rebut), on **multiplie** les probabilités des branches. Pour un événement atteint par plusieurs chemins (rebut, par A ou par B), on **additionne** les chemins : c'est la formule des **probabilités totales**.
:::

::: facile
On dessine un **arbre**.
1re étape : la machine.
2e étape : la pièce est bonne ou mauvaise.
On **multiplie** les probabilités le long d'un chemin.
:::

## Remonter à la cause

<!-- zone-niveau remonter-a-la-cause : 3ème → Première -->
::: niveau 3ème
On peut aussi poser la question à l'envers. On trouve un rebut : de quelle machine vient-il le plus probablement ?

On ne regarde plus que les 32 rebuts sur 1 000 pièces ; 20 d'entre eux viennent de B. La part de B est de 20 sur 32, soit 0,625 ou 62,5 %, alors que B ne fait que 40 % des pièces.
:::

::: niveau Seconde
La question se pose aussi à l'envers. On trouve un rebut : de quelle machine vient-il le plus probablement ? Dans le tableau croisé, on se limite à la colonne des 32 rebuts, dont 20 viennent de B :

$$P_{\text{rebut}}(B) = \frac{20}{32} = 0{,}625$$

Ce n'est pas $P_B(\text{rebut}) = 0{,}05$ : l'événement que l'on sait change.
:::

::: niveau Première
L'arbre se lit aussi à l'envers. On trouve un rebut : de quelle machine vient-il le plus probablement ? Parmi tous les rebuts, on cherche la part qui vient de B. Cette question de diagnostic est très fréquente en atelier.
:::

::: facile
On trouve une pièce mauvaise.
On cherche de quelle machine elle vient.
On lit l'arbre à l'envers.
Cela aide à trouver la cause d'un problème.
:::

## Répéter un tirage : vers la loi binomiale

<!-- zone-niveau repeter-epreuves : 3ème → Première -->
::: niveau 3ème
Un contrôle prélève 10 pièces, l'une après l'autre. Pour chaque pièce, l'expérience aléatoire n'a que deux issues : défectueuse ou bonne. On suppose que le résultat d'une pièce ne change pas les chances des autres.

On compte le nombre de pièces défectueuses : il peut valoir 0, 1, 2… jusqu'à 10. En Première, ce nombre s'appelle une **variable aléatoire** et chaque prélèvement une **épreuve de Bernoulli** ; en Terminale, la **loi binomiale** donne la probabilité de chaque valeur.
:::

::: niveau Seconde
Un contrôle prélève 10 pièces. On répète 10 fois la même expérience aléatoire, à deux issues : « la pièce est défectueuse », de probabilité $p$, ou son contraire. Les répétitions sont **identiques et indépendantes** : le résultat d'une pièce ne change pas la probabilité des autres.

On compte les pièces défectueuses : de 0 à 10. En Première, ce nombre est une **variable aléatoire** $X$, et l'on calcule sa loi avec un arbre pour 4 répétitions au plus ; en Terminale, la **loi binomiale** donne $P(X = k)$ pour $n$ quelconque.
:::

::: niveau Première
Un contrôle prélève 10 pièces.

- **Épreuve de Bernoulli.** Chaque prélèvement a deux issues : « succès » (la pièce est défectueuse) avec la probabilité $p$, ou « échec ».
- **Indépendance.** Le résultat d'une pièce ne change pas la probabilité des autres.
- **Variable aléatoire.** Le nombre $X$ de pièces défectueuses de l'échantillon peut valoir 0, 1, 2… jusqu'à 10.
- **En première.** On calcule sa loi avec un arbre, pour 4 épreuves au plus.
- **En terminale.** La **loi binomiale** donne $P(X = k)$ pour $n$ quelconque.
:::

C'est l'outil des **règles d'acceptation** : « on accepte le lot si l'échantillon contient au plus une défectueuse ».

```mermaid
flowchart TB
    Q["Deux questions"] --> C["On sait d'où<br/>vient la pièce"]
    Q --> R["On répète<br/>n tirages"]
    C --> A["Arbre : multiplier<br/>sur une branche"]
    A --> T["Additionner<br/>les chemins"]
    R --> B["Compter les succès :<br/>arbre, puis loi binomiale"]
    B --> E["Espérance E(X) :<br/>nombre moyen"]
```

> **À retenir** : sur un arbre, on **multiplie** le long d'une branche et on **additionne** entre les branches qui mènent au même résultat. Pour des épreuves indépendantes, la probabilité d'un chemin est le produit des probabilités de ses branches.

::: facile
On prend 10 pièces.
Chaque pièce est bonne ou mauvaise.
Chaque pièce est indépendante des autres pièces.
On compte les pièces mauvaises.
La **loi binomiale** donne la probabilité de chaque nombre.
:::

# Les formules

## Probabilité conditionnelle et probabilités totales

La probabilité de $A$ sachant $B$ (avec $P(B) \neq 0$) :

$$P_B(A) = \frac{P(A \cap B)}{P(B)}$$

On en tire la probabilité d'un chemin de l'arbre :

$$P(A \cap B) = P(B) \times P_B(A)$$

Et, si $B$ et $\bar{B}$ séparent toute la production, les probabilités totales :

$$P(A) = P(B) \times P_B(A) + P(\bar{B}) \times P_{\bar{B}}(A)$$

**Ce que cela représente.**

- **Données.** L'arbre de l'atelier (premier dessin) : A (0,6) puis rebut (0,02) ; B (0,4) puis rebut (0,05).
- **Méthode.** Chaque feuille porte le produit des branches : $0{,}6 \times 0{,}02 = 0{,}012$ pour « A et rebut », $0{,}4 \times 0{,}05 = 0{,}020$ pour « B et rebut ».
- **Résultat.** La probabilité d'un rebut additionne ces deux chemins :

  $$P(\text{rebut}) = 0{,}012 + 0{,}020 = 0{,}032$$

- **Interprétation.** Un rebut sur 31 environ, toutes machines confondues.

![Arbre pondéré : machine A (0,6) puis conforme (0,98) ou rebut (0,02), machine B (0,4) puis conforme (0,95) ou rebut (0,05) ; produits 0,588, 0,012, 0,380 et 0,020 ; P(rebut) = 0,012 + 0,020 = 0,032](img/bin-arbre.svg)

**Ce que cela représente.**

- **Données.** Toute la production est un carré d'aire 1 (second dessin) : deux colonnes de largeurs 0,6 (A) et 0,4 (B).
- **Méthode.** Chaque rectangle rouge a pour aire largeur × hauteur, soit $P(A \cap \text{rebut}) = P(A) \times P_A(\text{rebut})$. Le panneau 2 agrandit ces bandes dix fois en hauteur.
- **Résultat.** La part de l'aire rouge qui est dans la colonne B vaut :

  $$P_{\text{rebut}}(B) = \frac{0{,}020}{0{,}032} = 0{,}625$$

- **Interprétation.** B fait 40 % des pièces mais 62,5 % des rebuts.

![1. Un carré d'aire 1 partagé en deux colonnes de largeurs 0,6 (A) et 0,4 (B), avec une fine bande rouge en bas de chacune : aires 0,012 et 0,020. 2. Les bandes rouges agrandies dix fois en hauteur ; la part de B dans l'aire rouge vaut 0,020 / 0,032 = 0,625](img/bin-aires.svg)

## Répétition d'épreuves indépendantes

Quand on répète $n$ fois, de façon indépendante, une épreuve de Bernoulli de paramètre $p$, chaque chemin de l'arbre a pour probabilité le produit de ses branches. En particulier, le chemin « aucun succès » a pour probabilité :

$$P(X = 0) = (1 - p)^n$$

et, par l'événement contraire :

$$P(X \geq 1) = 1 - (1 - p)^n$$

L'**espérance** de $X$ est la moyenne de ses valeurs pondérées par leurs probabilités, $E(X) = 0 \times P(X = 0) + 1 \times P(X = 1) + \cdots$ : c'est le nombre moyen de succès.

## Approfondissement : la loi binomiale (classe de terminale)

On répète $n$ fois, de façon indépendante, une épreuve qui réussit avec la probabilité $p$. Le nombre de succès $X$ suit la loi binomiale $\mathcal{B}(n \,; p)$ :

$$P(X = k) = \binom{n}{k}\, p^k\, (1-p)^{n-k}$$

Son espérance (nombre moyen de succès) et son écart type :

$$E(X) = np \qquad \sigma(X) = \sqrt{np(1-p)}$$

**Ce que cela représente.**

- **Données.** 2 pièces défectueuses (D) parmi 5 pièces.
- **Méthode.** Chaque façon précise de les placer, par exemple D D C C C, a la probabilité $p^2 (1-p)^3$. Le dessin aligne les 10 façons possibles : c'est le coefficient $\binom{5}{2} = 10$.
- **Résultat.** On additionne les 10 chemins :

  $$P(X = 2) = 10\, p^2 (1-p)^3$$

- **Interprétation.** Le coefficient binomial compte les chemins ; le reste est la probabilité d'un seul chemin.

![Les 10 façons de placer 2 pièces défectueuses (D) parmi 5 : DDCCC, DCDCC, DCCDC, DCCCD, CDDCC, CDCDC, CDCCD, CCDDC, CCDCD, CCCDD ; chacune a la probabilité p²(1 − p)³](img/bin-arrangements.svg)

**Ce que cela représente.**

- **Données.** La loi $\mathcal{B}(10 \,; 0{,}2)$ : 10 pièces, chacune défectueuse avec la probabilité 0,2.
- **Méthode.** On calcule l'espérance et l'écart type :

  $$E(X) = 10 \times 0{,}2 = 2$$

  $$\sigma = \sqrt{10 \times 0{,}2 \times 0{,}8} = \sqrt{1{,}6} \approx 1{,}26$$

- **Résultat.** Le bâton le plus haut est en $k = 2$ (≈ 0,302), à l'espérance. La bande de $E - \sigma$ à $E + \sigma$ (de ≈ 0,74 à ≈ 3,26) contient les bâtons 1, 2 et 3, soit ≈ 0,772 de la probabilité.
- **Interprétation.** Environ trois échantillons sur quatre contiennent 1 à 3 pièces défectueuses.

![Diagramme en bâtons de la loi B(10 ; 0,2) : ≈ 0,107, 0,268, 0,302, 0,201, 0,088, 0,026, 0,006 pour k = 0 à 6 ; espérance 2 en pointillé violet ; bande E ± σ de ≈ 0,74 à ≈ 3,26](img/bin-loi.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $P_B(A)$ | probabilité de $A$ **sachant** $B$ | taux de rebut de la machine B |
| $A \cap B$ | $A$ et $B$ à la fois | la pièce vient de B **et** c'est un rebut |
| $n$ | nombre de tirages | taille de l'échantillon contrôlé |
| $p$ | probabilité de succès à chaque tirage | taux de défectueux du lot |
| $k$ | nombre de succès comptés | défectueuses trouvées |
| $\binom{n}{k}$ | nombre de façons de placer $k$ succès parmi $n$ (terminale) | $\binom{5}{2} = 10$ |
| $E(X)$ | espérance : nombre moyen de succès ($np$ pour la loi binomiale) | défectueuses attendues par échantillon |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Probabilités<br/>simples"] --> N["Arbres et<br/>loi binomiale"]
    N --> L["Loi normale :<br/>n grand"]
    N --> D["Diagnostic :<br/>quelle machine ?"]
    L --> E["Estimation, tests<br/>(BUT)"]
    L --> M["MSP, plans<br/>d'échantillonnage (BUT)"]
```

Les [probabilités simples](probabilites-simples.md) décrivaient **un** tirage. Ici on enchaîne : la pièce vient d'une machine **puis** passe au contrôle, ou l'on prélève $n$ pièces **une par une**.

- **Loi normale.** Quand $n$ devient grand, les bâtons de la binomiale dessinent une cloche : c'est la [loi normale](loi-normale-echantillonnage.md), au BUT.
- **Estimation.** [L'estimation](estimation-tests-hypothese.md) utilise la binomiale pour juger un taux de défectueux.
- **MSP.** La [MSP](msp-capabilite.md) s'en sert pour les cartes de contrôle par attributs.

# Exemple travaillé

**Un contrôle prélève 5 pièces dans une production où chaque pièce est défectueuse avec la probabilité $p = 0{,}02$, indépendamment des autres. Quelle est la probabilité de trouver exactement une pièce défectueuse ?**

**Étape 1, reconnaître la situation.** On répète 5 fois la même épreuve de Bernoulli (la pièce est-elle défectueuse ?), de façon indépendante, avec la même probabilité 0,02. $X$ compte les défectueuses (en terminale, on dira que $X$ suit la loi binomiale $\mathcal{B}(5 \,; 0{,}02)$).

**Étape 2, compter les chemins.** La pièce défectueuse peut être la 1re, la 2e… ou la 5e : il y a 5 chemins de l'arbre avec exactement un succès.

**Étape 3, calculer.** Chaque façon a la probabilité $0{,}02 \times 0{,}98^4$, avec $0{,}98^4 \approx 0{,}9224$ :

$$P(X = 1) = 5 \times 0{,}02 \times 0{,}98^4$$

$$P(X = 1) \approx 5 \times 0{,}02 \times 0{,}9224 \approx 0{,}092$$

**Étape 4, l'espérance.** Chaque pièce apporte en moyenne 0,02 défectueuse, donc pour 5 pièces :

$$E(X) = 5 \times 0{,}02 = 0{,}1$$

En moyenne, 0,1 défectueuse par échantillon de 5 : sur 100 échantillons, on en trouvera une dizaine en tout.

```python run
from math import comb
n, p = 5, 0.02
for k in range(n + 1):
    print(f"P(X = {k}) = {comb(n, k) * p**k * (1 - p)**(n - k):.6f}")
print(f"E(X) = {n * p}")
```

![1. Loi B(5 ; 0,02) : bâton de ≈ 0,904 en k = 0, ≈ 0,092 en k = 1 (en rouge), les autres invisibles. 2. Zoom sur k = 1 à 3 jusqu'à 0,1 : ≈ 0,0922, ≈ 0,0038 et ≈ 0,00008](img/bin-graphe-ex.svg)

**Sur le graphe.**

- **Bâton $k = 0$.** Il vaut ≈ 0,904 et écrase tous les autres : 9 échantillons sur 10 ne contiennent aucune défectueuse.
- **Zoom.** Il agrandit la zone de $k = 1$ à 3 : le bâton rouge, ≈ 0,0922, est la réponse.
- **Bâtons suivants.** $k = 2$ ne vaut que ≈ 0,0038 ; $k = 3$ (≈ 0,00008) est presque invisible même au zoom.
- **Interprétation.** Trouver une défectueuse arrive environ une fois sur onze.

# Pièges classiques

> **Piège classique** : additionner le long d'une branche au lieu de multiplier. La probabilité d'un **chemin** (machine A **puis** rebut) est un produit, $P(A) \times P_A(\text{rebut})$. On n'additionne qu'entre chemins **différents** qui mènent au même résultat.

> **Piège n°2** : confondre $P_B(A)$ et $P_A(B)$. Le taux de rebut de B, $P_B(\text{rebut}) = 0{,}05$, n'est pas la part de B dans les rebuts, $P_{\text{rebut}}(B) = 0{,}625$. La lettre en indice est ce que l'on **sait**.

> **Piège n°3** : confondre « exactement un » et « au moins un ». Au moins une défectueuse se calcule par le contraire :
>
> $$P(X \geq 1) = 1 - 0{,}98^5 \approx 0{,}096$$
>
> C'est un peu plus que $P(X = 1) \approx 0{,}092$ : la différence vient des cas à 2, 3, 4 ou 5 défectueuses. Ces calculs supposent des tirages **indépendants** de même $p$, ce que ne vérifie pas exactement un prélèvement sans remise dans un petit lot.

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

::: demonstration

**Données.** $P(T_1) = 0{,}6$, $P_{T_1}(R) = 0{,}03$, $P(T_2) = 0{,}4$, $P_{T_2}(R) = 0{,}05$, où $R$ est l'événement « la pièce est un rebut ».

**On cherche.** $P(R)$ puis $P_R(T_2)$.

**Raisonnement.** Démonstration directe : la formule des probabilités totales, puis la définition de la probabilité conditionnelle.

**Étape 1.** $T_1$ et $T_2$ forment une partition de la production. D'après la formule des probabilités totales :

$$P(R) = P(T_1) \times P_{T_1}(R) + P(T_2) \times P_{T_2}(R)$$

On calcule chaque produit : $0{,}6 \times 0{,}03 = 0{,}018$ et $0{,}4 \times 0{,}05 = 0{,}020$ ; on les additionne :

$$P(R) = 0{,}018 + 0{,}020 = 0{,}038$$

**Étape 2.** Par définition de la probabilité conditionnelle, avec $P(R) \neq 0$ :

$$P_R(T_2) = \frac{P(T_2 \cap R)}{P(R)} = \frac{0{,}020}{0{,}038}$$

On effectue la division et on arrondit au centième :

$$P_R(T_2) \approx 0{,}53$$

**Conclusion.** $P(R) = 0{,}038$ et $P_R(T_2) \approx 0{,}53$ : plus de la moitié des rebuts viennent de T2.

:::

```python run
p_t1, p_t2 = 0.6, 0.4          # parts de production de T1 et T2
reject_t1, reject_t2 = 0.03, 0.05  # taux de rebut de chaque tour
p_reject = p_t1 * reject_t1 + p_t2 * reject_t2
p_t2_given_reject = p_t2 * reject_t2 / p_reject
print("P(R) =", round(p_reject, 3))
print("P_R(T2) ≈", round(p_t2_given_reject, 2))
```

![1. Carré d'aire 1 : colonnes T1 (0,6) et T2 (0,4), fines bandes rouges d'aires 0,018 et 0,020. 2. Bandes agrandies dix fois en hauteur ; la part de T2 dans les rebuts vaut 0,020 / 0,038 ≈ 0,53](img/bin-graphe-ex1.svg)

**Sur le graphe.**

- **Colonne T2.** Elle est plus étroite (0,4 contre 0,6), mais sa bande rouge est plus haute (5 % contre 3 %).
- **Zoom.** Le rectangle rouge de T2 (0,020) est un peu plus grand que celui de T1 (0,018).
- **Interprétation.** T2 fournit ≈ 53 % de l'aire rouge : plus de la moitié des rebuts.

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

::: demonstration

**Données.** Chaque pièce est défectueuse avec la probabilité 0,02, indépendamment des autres ; on prélève $n$ pièces.

**On cherche.** $P(X \geq 1)$ en fonction de $n$, puis le plus petit $n$ tel que $P(X \geq 1) \geq 0{,}5$.

**Raisonnement.** Démonstration directe : l'événement contraire donne $P(X \geq 1)$, puis la décroissance de $(0{,}98^n)$ justifie la recherche du seuil.

**Étape 1.** Le chemin « aucune défectueuse » a pour probabilité $0{,}98^n$ (épreuves indépendantes). Par l'événement contraire :

$$P(X \geq 1) = 1 - 0{,}98^n$$

Pour $n = 5$ :

$$1 - 0{,}98^5 \approx 0{,}096$$

**Étape 2.** La suite $(0{,}98^n)$ est géométrique de raison $0{,}98 < 1$, donc décroissante : $1 - 0{,}98^n$ croît avec $n$. On calcule $1 - 0{,}98^{34} \approx 0{,}497 < 0{,}5$ et $1 - 0{,}98^{35} \approx 0{,}507 \geq 0{,}5$.

**Conclusion.** $P(X \geq 1) = 1 - 0{,}98^n$, environ 0,096 pour 5 pièces ; il faut prélever au moins 35 pièces.

:::

```python run
P_GOOD = 0.98  # probabilité qu'une pièce soit conforme
TARGET = 0.5   # au moins une chance sur deux


def p_at_least_one(n):
    return 1 - P_GOOD ** n


n = 1
while p_at_least_one(n) < TARGET:
    n = n + 1
print("n = 5 :", round(p_at_least_one(5), 3))
print("premier n :", n)
print(round(p_at_least_one(n - 1), 3), "puis", round(p_at_least_one(n), 3))
```

![P(X ≥ 1) = 1 − 0,98ⁿ en fonction de n de 0 à 100 : ≈ 0,096 pour 5 pièces, ≈ 0,497 pour 34, ≈ 0,507 pour 35 ; la courbe franchit la droite 0,5 entre 34 et 35](img/bin-graphe-ex2.svg)

**Sur le graphe.**

- **Points.** Chaque point est un nombre entier de pièces, de 5 en 5.
- **Courbe.** Elle monte de plus en plus lentement : les premières pièces prélevées apportent le plus.
- **Interprétation.** La droite rouge à 0,5 est franchie entre 34 pièces (≈ 0,497) et 35 pièces (≈ 0,507).

## Exercice 3 — Choisir une règle d'acceptation (exercice pivot : contrôle de réception)

**Énoncé.** Un client reçoit des lots de pièces. Un lot normal contient 4 % de défectueuses ; un lot dégradé, 20 %. À chaque livraison, il contrôle un échantillon de 10 pièces, et $X$ est le nombre de défectueuses.

1. Pour un lot normal, calculer $P(X = 0)$. Approfondissement (terminale) : quelle loi suit $X$ ? Calculer $P(X = 2)$.
2. Règle 1 : « on refuse le lot dès qu'une pièce est défectueuse ». Avec quelle probabilité refuse-t-on un lot normal ?
3. Règle 2 : « on accepte le lot si l'échantillon contient au plus 1 défectueuse ». Calculer la probabilité de refuser un lot normal, puis celle d'accepter un lot dégradé.
4. Quelle règle choisir ?

![Contrôle de réception : à chaque livraison, le client prélève 10 pièces dans le lot et compte les défectueuses X. Un lot normal contient 4 % de défectueuses, un lot dégradé 20 %. Règle 1 : refuser dès 1 défectueuse. Règle 2 : accepter si X ≤ 1](img/bin-pivot.svg)

**Solution**

1. **Aucune défectueuse.** 10 pièces indépendantes, chacune conforme avec la probabilité 0,96 : le chemin « 10 conformes » a pour probabilité

   $$P(X = 0) = 0{,}96^{10} \approx 0{,}665$$

   **Approfondissement (terminale).** $X$ suit la loi binomiale $\mathcal{B}(10 \,; 0{,}04)$ et

   $$P(X = 2) = \binom{10}{2} \times 0{,}04^2 \times 0{,}96^8 \approx 45 \times 0{,}0016 \times 0{,}7214 \approx 0{,}052$$

2. **Règle 1.** On refuse dès que $X \geq 1$ :

   $$P(X \geq 1) \approx 1 - 0{,}665 = 0{,}335$$

   **Un lot normal sur trois serait refusé** : des retours coûteux pour des lots acceptables.

3. **Règle 2.** On accepte si $X \leq 1$. Il y a 10 chemins avec exactement une défectueuse (elle peut être la 1re, la 2e… ou la 10e), chacun de probabilité $0{,}04 \times 0{,}96^9$. Pour un lot normal :

   $$P(X = 1) = 10 \times 0{,}04 \times 0{,}96^9 \approx 0{,}277$$

   $$P(X \leq 1) \approx 0{,}665 + 0{,}277 = 0{,}942$$

   On ne refuse un lot normal qu'avec la probabilité $\approx 1 - 0{,}942 = 0{,}058$. Pour un lot dégradé, de la même façon avec 0,2 et 0,8 :

   $$P(X \leq 1) = 0{,}8^{10} + 10 \times 0{,}2 \times 0{,}8^9 \approx 0{,}107 + 0{,}268 = 0{,}376$$

   Un lot dégradé est refusé avec la probabilité $\approx 1 - 0{,}376 = 0{,}624$.

4. **Choix.** La règle 1 refuse trop de bons lots (≈ 33,5 %). La règle 2 n'en refuse que ≈ 5,8 % et arrête encore près de deux lots dégradés sur trois.

```python run
from math import comb

SAMPLE_SIZE = 10


def binomial(n, p, k):
    return comb(n, k) * p**k * (1 - p)**(n - k)


for p in (0.04, 0.20):
    accept_rule_1 = binomial(SAMPLE_SIZE, p, 0)
    accept_rule_2 = accept_rule_1 + binomial(SAMPLE_SIZE, p, 1)
    print(f"p = {p:.2f} : règle 1 accepte {accept_rule_1:.3f},",
          f"règle 2 accepte {accept_rule_2:.3f}")
```

::: demonstration

**Données.** Échantillon de 10 pièces indépendantes ; probabilité d'une défectueuse 0,04 (lot normal) ou 0,2 (lot dégradé).

**On cherche.** Les probabilités de refus des deux règles, et la règle à choisir.

**Raisonnement.** Raisonnement par disjonction de cas : on étudie le lot normal, puis le lot dégradé.

**Étape 1.** Lot normal : $P(X = 0) = 0{,}96^{10} \approx 0{,}665$. La règle 1 refuse dès que $X \geq 1$ :

$$P(X \geq 1) \approx 1 - 0{,}665 = 0{,}335$$

**Étape 2.** Il y a 10 chemins avec exactement une défectueuse, donc :

$$P(X = 1) = 10 \times 0{,}04 \times 0{,}96^9 \approx 0{,}277$$

La règle 2 accepte avec la probabilité $\approx 0{,}665 + 0{,}277 = 0{,}942$ et refuse un lot normal avec la probabilité ≈ 0,058.

**Étape 3.** Lot dégradé :

$$P(X \leq 1) = 0{,}8^{10} + 10 \times 0{,}2 \times 0{,}8^9 \approx 0{,}376$$

donc la règle 2 le refuse avec la probabilité ≈ 0,624.

**Conclusion.** La règle 1 refuse ≈ 33,5 % des lots normaux ; la règle 2 n'en refuse que ≈ 5,8 % et refuse encore ≈ 62,4 % des lots dégradés : on choisit la règle 2.

:::

```python run
for p in (0.04, 0.2):
    p0 = (1 - p) ** 10
    p1 = 10 * p * (1 - p) ** 9
    print(f"p = {p} : P(X = 0) = {p0:.3f}, P(X = 1) = {p1:.3f}")
    print(f"  règle 1 refuse {1 - p0:.3f}, règle 2 refuse {1 - p0 - p1:.3f}")
```

![1. Lot normal, B(10 ; 0,04) : bâtons verts k = 0 (≈ 0,665) et k = 1 (≈ 0,277), acceptés à ≈ 0,942 ; rouges k ≥ 2, refusés à ≈ 0,058. 2. Lot dégradé, B(10 ; 0,20) : verts ≈ 0,107 et ≈ 0,268, acceptés à ≈ 0,376 ; refusés à ≈ 0,624](img/bin-graphe-ex3.svg)

**Sur le graphe.**

- **Couleurs.** En vert, les bâtons $k = 0$ et $k = 1$, que la règle 2 accepte ; en rouge, ceux qu'elle refuse.
- **Lot normal (à gauche).** Presque toute la probabilité est en vert : ≈ 0,942.
- **Lot dégradé (à droite).** La cloche s'est décalée vers $k = 2$ ; la plus grande part passe en rouge : ≈ 0,624.
- **Interprétation.** La règle 2 accepte le bon lot et refuse le plus souvent le lot dégradé.

**Décision : on adopte la règle 2 (accepter si au plus 1 défectueuse sur 10) : elle ne refuse que ≈ 5,8 % des lots normaux, contre ≈ 33,5 % avec la règle 1, et refuse encore ≈ 62 % des lots dégradés ; pour arrêter davantage de lots dégradés, il faudra un échantillon plus grand.**

# Ce qu'il faut retenir

- Arbre pondéré : on multiplie le long d'une branche, on additionne les chemins.
  - $\boldsymbol{P(A \cap B) = P(B) \times P_B(A)}$
  - $\boldsymbol{P(A) = P(B)\,P_B(A) + P(\bar{B})\,P_{\bar{B}}(A)}$
- Remonter à la cause :
  - $\boldsymbol{P_B(A) = \frac{P(A \cap B)}{P(B)}}$
- $n$ épreuves indépendantes de probabilité de succès $p$ :
  - $\boldsymbol{P(X = 0) = (1-p)^n}$
- En terminale, loi binomiale :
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

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Probabilités conditionnelles : tout le cours en vidéo](https://youtu.be/5oBnmZVrOXE)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer une probabilité conditionnelle avec la formule](https://youtu.be/SWmkdKxXf_I)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer les probabilités d'une loi binomiale](https://youtu.be/1gMq2TJwSh0)
- [YouTube — probabilités conditionnelles et arbres pondérés](https://www.youtube.com/results?search_query=probabilit%C3%A9s+conditionnelles+arbre+pond%C3%A9r%C3%A9+premi%C3%A8re)
- [YouTube — loi binomiale, première](https://www.youtube.com/results?search_query=loi+binomiale+premi%C3%A8re+cours)
- [YouTube — coefficients binomiaux et triangle de Pascal](https://www.youtube.com/results?search_query=coefficient+binomial+triangle+de+pascal)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
