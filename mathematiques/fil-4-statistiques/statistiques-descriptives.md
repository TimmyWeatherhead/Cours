---
titre: Statistiques descriptives : moyenne, médiane, écart-type
niveau: debutant
tags: [3eme, statistiques, moyenne, médiane, écart-type, contrôle qualité]
ordre: 1
resume: Décrire une série de mesures par quelques nombres — centre (moyenne, médiane) et dispersion (étendue, écart-type) — premier outil du contrôle qualité.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : calcul numérique · **Sert à** : probabilités simples → loi binomiale → loi normale → estimation et tests (BUT) → MSP et capabilité (BUT)

# Ce que la notion représente

Une série de mesures se décrit par deux familles de nombres : **où est le centre** et **combien ça s'écarte du centre**.

```mermaid
flowchart LR
    M["Série de mesures<br/>(ex. : 5 diamètres mesurés)"] --> C["CENTRE<br/>moyenne x̄ : le point d'équilibre<br/>médiane : la valeur du milieu"]
    M --> D["DISPERSION<br/>étendue : max − min<br/>écart-type σ : écart moyen au centre"]
```

Deux lots peuvent avoir **la même moyenne et des qualités différentes** : ce qui les distingue, c'est la dispersion.

```mermaid
flowchart LR
    subgraph LotA["Lot A : σ petit"]
        A1["24,98 · 25,00 · 25,02<br/>moyenne 25,00 — pièces régulières"]
    end
    subgraph LotB["Lot B : σ grand"]
        B1["24,80 · 25,00 · 25,20<br/>moyenne 25,00 — pièces irrégulières"]
    end
    C["Même moyenne ≠ même qualité :<br/>l'écart-type mesure la dispersion"] --- LotA
    C --- LotB
```

> **À retenir** : la moyenne dit *où* on vise, l'écart-type dit *à quel point* on est régulier.

# La formule

$$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i \qquad \text{étendue} = x_{\max} - x_{\min} \qquad \sigma = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(x_i - \bar{x})^2}$$

| Symbole | Signification | Remarque |
|---|---|---|
| $x_i$ | la i-ème mesure | en mm, N, s… |
| $n$ | nombre de mesures | taille de l'échantillon |
| $\bar{x}$ | moyenne | le "point d'équilibre" de la série |
| médiane | valeur centrale des données **ordonnées** | insensible aux valeurs extrêmes |
| $\sigma$ | écart-type | petit σ = process régulier ; vu en 2nde, il prolonge l'étendue |

Pour la médiane : on **ordonne** les valeurs, puis on prend celle du milieu (ou la moyenne des deux du milieu si $n$ est pair).

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Calcul numérique<br/>(3ème)"] --> N["Statistiques<br/>descriptives"] --> E1["Probabilités simples<br/>(P(A))"]
    N --> E2["Écart-type → loi normale<br/>(Tle)"]
    E1 --> E3["Estimation, tests (F115)<br/>MSP, capabilité (BUT)"]
```

Ce chapitre est **le premier maillon du fil rouge 4**, celui qui mène au cœur du métier productique : contrôler une production, décider si une machine est réglée, tolérancer une pièce. Tout commence par savoir résumer une série de mesures.

# Exemple travaillé

Contrôle d'un alésage nominal 25 mm sur 5 pièces : 25,02 · 24,97 · 25,01 · 24,99 · 25,01 (mm).

1. **Moyenne** : $\bar{x} = \dfrac{25{,}02 + 24{,}97 + 25{,}01 + 24{,}99 + 25{,}01}{5} = \dfrac{125{,}00}{5} = 25{,}00$ mm.
2. **Médiane** : ordonnée → 24,97 · 24,99 · **25,01** · 25,01 · 25,02, donc médiane = 25,01 mm.
3. **Étendue** : $25{,}02 - 24{,}97 = 0{,}05$ mm.
4. **Écart-type** : écarts au carré : $(0{,}02)^2 + (-0{,}03)^2 + (0{,}01)^2 + (-0{,}01)^2 + (0{,}01)^2 = 0{,}0016$ ; $\sigma = \sqrt{0{,}0016/5} = \sqrt{0{,}00032} \approx 0{,}018$ mm.

Le process vise juste (moyenne = 25,00) et est régulier (σ ≈ 0,02 mm).

> **À retenir** : ici on divise par $n$ pour décrire la série mesurée. Au BUT, pour **estimer** l'écart-type de toute la production à partir d'un échantillon, on divisera par $n-1$ (voir [estimation et tests](estimation-tests-hypothese.md)).

# Pièges classiques

> **Piège classique** : calculer la médiane sans **ordonner** les valeurs. La médiane de 25,02 · 24,97 · 25,01 n'est pas "la deuxième de la liste" mais la valeur du milieu **après tri** : 25,01.

> **Piège n°2** : croire qu'une moyenne identique signifie un process identique. Deux machines peuvent produire à 25,00 mm de moyenne, l'une avec σ = 0,01, l'autre avec σ = 0,10 : la seconde produira des rebuts que la première ne produira jamais.

> **Piège n°3** : oublier de diviser par $n$ **sous** la racine carrée de l'écart-type. $\sigma = \sqrt{\frac{\sum(x_i-\bar{x})^2}{n}}$, pas $\sqrt{\sum(x_i-\bar{x})^2} : n$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Décrire une série (moyenne, médiane, étendue, écart-type)

Une visseuse produit des couples de serrage mesurés (Nm) : 8,2 · 7,9 · 8,1 · 12,5 · 8,0.

1. Calculer moyenne, médiane, étendue.
2. La valeur 12,5 est une erreur de saisie. Recalculer sans elle. Que remarque-t-on ?

**Solution**

1. $\bar{x} = 44{,}7/5 = 8{,}94$ Nm ; ordonnée : 7,9 · 8,0 · **8,1** · 8,2 · 12,5 → médiane 8,1 Nm ; étendue $12{,}5 - 7{,}9 = 4{,}6$ Nm.
2. Sans 12,5 : $\bar{x} = 32{,}2/4 = 8{,}05$ Nm ; médiane $(8{,}0+8{,}1)/2 = 8{,}05$ Nm ; étendue 0,3 Nm. **Une seule valeur aberrante a fait dérailler la moyenne (8,94 au lieu de 8,05) et l'étendue (4,6 au lieu de 0,3), mais la médiane n'a presque pas bougé.** D'où l'intérêt de la médiane pour détecter les anomalies.

## Exercice 2 — Comparer deux machines (exercice pivot : contrôle qualité)

**Énoncé.** Deux centres d'usinage produisent la même cote nominale 40,00 mm (tolérance ±0,10 mm).

- Machine A : 40,02 · 39,97 · 40,01 · 39,99 · 40,01 (mm)
- Machine B : 40,09 · 39,92 · 40,05 · 39,98 · 40,06 (mm)

1. Calculer moyenne et étendue de chaque machine.
2. Laquelle semble la plus régulière ? Lesquelles produisent au moins une pièce hors tolérance ?
3. Une seule mesure suffit-elle à juger un lot ? Justifier avec les mots *moyenne* et *dispersion*.

**Solution**

1. A : $\bar{x} = 40{,}00$ mm, étendue 0,05 mm. B : $\bar{x} = 40{,}02$ mm, étendue 0,17 mm.
2. La machine A est la plus régulière. Les limites de tolérance sont 39,90 et 40,10 mm : les 5 pièces de B sont conformes (39,92 et 40,09 restent dedans), mais elles frôlent les limites. Avec une telle dispersion, B produira bientôt des pièces hors tolérance ; A en est loin.
3. Non : la moyenne de B (40,02) est proche de celle de A, c'est la **dispersion** (étendue 0,17 vs 0,05) qui révèle le risque. C'est exactement pourquoi on étudie les deux à la fois — et ce sera l'enjeu de la capabilité au BUT.

# Ce qu'il faut retenir

- $\bar{x} = \frac{1}{n}\sum x_i$ : le centre ; médiane : la valeur du milieu **après tri**.
- Étendue = max − min ; $\sigma$ = écart **moyen** au centre : petit σ = process régulier.
- Image mentale : la moyenne est le point d'équilibre, l'écart-type mesure les oscillations autour.
- En GMP : décrire un lot contrôlé, comparer deux machines — la première brique du contrôle qualité.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le centre d'une série | $\bar{x} = \frac{1}{n}\sum x_i$ | La formule |
| Trouver la valeur centrale | médiane : trier, prendre le milieu | La formule |
| Mesurer la dispersion rapide | étendue = max − min | La formule |
| Mesurer la dispersion fine | $\sigma = \sqrt{\frac{1}{n}\sum(x_i - \bar{x})^2}$ | La formule |
| Détecter une valeur aberrante | comparer moyenne et médiane | Exercice 1 |
| Comparer deux machines | moyenne **et** dispersion ensemble | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Statistiques descriptives](https://www.youtube.com/results?search_query=yvan+monka+statistiques+descriptives+seconde)
- [Ilemaths — exercices sur les statistiques](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
