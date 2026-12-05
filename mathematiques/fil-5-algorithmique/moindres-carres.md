---
titre: Moindres carrés : ajuster quand on ne peut pas résoudre
niveau: avance
tags: [but-gmp, moindres carrés, régression linéaire, étalonnage, régression, fiche F115]
ordre: 4
resume: Quand les données sont bruitées, on ne résout plus : on ajuste la droite qui minimise l'erreur globale. Le point d'arrivée du fil 5 et le pont vers l'estimation (fil 4).
---

> **Fil rouge 5 (algorithmique & résolution)** · **Vient de** : [dichotomie](dichotomie.md) · **Sert à** : [estimation et tests](../fil-4-statistiques/estimation-tests-hypothese.md) (fil 4, fiche PPN F115) et [MSP / capabilité](../fil-4-statistiques/msp-capabilite.md) — tout ajustement de modèle sur données réelles

# Ce que la notion représente

La dichotomie résolvait une équation **exacte**. Mais les données d'atelier sont **bruitées** : chaque mesure a une petite erreur. Il n'y a alors plus de solution exacte — seulement une **meilleure droite**, celle qui passe "au plus près" de tous les points. Le critère "au plus près" : minimiser la somme des **carrés** des écarts verticaux.

```mermaid
flowchart LR
    M["Mesures bruitées<br/>(force, tension)"] --> R["Droite y = ax + b<br/>qui passe au plus près"]
    E["Écarts verticaux<br/>mesure ↔ droite"] --> R
    R --> U["Utilisation :<br/>inverser la droite<br/>(tension → force)"]
```

> **À retenir** : élever au carré fait deux services — les écarts positifs et négatifs **ne se compensent pas**, et les gros écarts sont **pénalisés** davantage. C'est le même esprit que l'écart-type du fil 4 : le carré est la signature de la rigueur statistique.

# Les formules

Pour n points $(x_i, y_i)$, la droite des moindres carrés $y = ax + b$ :

$$a = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} = \frac{\text{covariance}}{\text{variance de } x} \qquad b = \bar{y} - a\,\bar{x}$$

**Qualité de l'ajustement** (coefficient de détermination, entre 0 et 1) :

$$r^2 = 1 - \frac{\sum (y_i - (ax_i+b))^2}{\sum (y_i - \bar{y})^2} \qquad r^2 \to 1 \ \text{= ajustement excellent}$$

| Notion | Signification | Exemple GMP |
|---|---|---|
| pente a | sensibilité de l'étalonnage | mV par N |
| ordonnée b | décalage (offset) du capteur | dérive à zéro |
| r² | linéarité du capteur | critère de fiche technique |
| résidus | ce que la droite n'explique pas | bruit, non-linéarité |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Dichotomie : résoudre<br/>une équation exacte (Tle)"] --> N["Moindres carrés : ajuster<br/>des données bruitées (BUT)"]
    S["Statistiques : moyenne,<br/>variance (fil 4)"] --> N
    N --> E["Estimation et tests<br/>(fil 4, BUT)"]
    N --> M["MSP : la droite de contrôle<br/>des dérives"]
```

Les trois maillons précédents du fil **résolvaient** : inverser (exact), boucler (essais), diviser (essais malins). Ici la question change : il n'y a **pas** de solution, il y a un **compromis optimal**. Et la formule de la pente est faite de moyenne, variance et covariance — les outils du fil 4, qui reprend le relais : l'estimation par intervalle de confiance dira à quel point la pente mesurée est fiable.

# Exemple travaillé

**Étalonnage d'un capteur de force.** On applique des masses connues et on lit la tension :

| Force F (N) | 0 | 100 | 200 | 300 |
|---|---|---|---|---|
| Tension U (V) | 0,00 | 1,52 | 3,05 | 4,56 |

1. **Moyennes** : $\bar{F} = 150$ N ; $\bar{U} = 2{,}2825$ V.
2. **Pente** : $a = \dfrac{\sum (F_i - \bar{F})(U_i - \bar{U})}{\sum (F_i - \bar{F})^2}$.

Détail des produits :

| $F_i - \bar{F}$ | $-150$ | $-50$ | $+50$ | $+150$ |
|---|---|---|---|---|
| $U_i - \bar{U}$ | $-2{,}2825$ | $-0{,}7625$ | $+0{,}7675$ | $+2{,}2775$ |
| produit | 342,4 | 38,1 | 38,4 | 341,6 |

Somme des produits = 760,5 ; somme des $(F_i-\bar F)^2 = 22\,500 + 2\,500 + 2\,500 + 22\,500 = 50\,000$.

$$a = \frac{760{,}5}{50\,000} \approx 0{,}01521 \ \text{V/N} \qquad b = 2{,}2825 - 0{,}01521 \times 150 \approx 0{,}001 \ \text{V}$$

3. **Droite étalonnée** : $U \approx 0{,}01521\,F + 0{,}001$.
4. **Inversion** (le geste du fil 5 !) : une mesure donne U = 2,40 V → $F = \dfrac{2{,}40 - 0{,}001}{0{,}01521} \approx 158$ N.
5. **r² ≈ 0,99999** : capteur quasi parfaitement linéaire. L'offset $b \approx 0{,}001$ V (moins de 0,1 N) est négligeable ici ; l'exercice 2 montre un capteur où il ne l'est plus.

# Pièges classiques

> **Piège classique** : inverser les axes. Ajuster U en fonction de F donne la pente "sensibilité" ; ajuster F en fonction de U donne une **autre droite** (car les écarts comptés sont verticaux, donc différents). Avant de cliquer "régression" dans le tableur : savoir **quel axe on explique**.

> **Piège n°2** : interpréter r² comme une preuve de causalité ou de linéarité hors plage. r² = 0,9999 sur [0 ; 300] N ne garantit rien à 500 N : la linéarité est une propriété **de la plage mesurée**. Toute extrapolation au-delà de l'étalonnage est une hypothèse, pas un résultat.

> **Piège n°3** : oublier le b. Un capteur n'a jamais exactement zéro en sortie. Forcer b = 0 "parce que c'est plus simple" biaise toute la pente : l'offset se propage dans toutes les mesures. La tare matérielle (remise à zéro) ne remplace pas l'offset de l'ajustement.

# Exercices corrigés

## Exercice 1 — Estimer sans calculer tout

**Énoncé.** Points : (1 ; 2), (2 ; 4,1), (3 ; 5,9), (4 ; 8,2).

1. Estimer la pente à vue.
2. Vérifier avec la formule (moyennes $\bar{x} = 2{,}5$, $\bar{y} = 5{,}05$).

**Solution**

1. À vue : de (1;2) à (4;8,2), Δy ≈ 6,2 pour Δx = 3 → pente ≈ 2,07.
2. Produits $(x_i-\bar x)(y_i-\bar y)$ : (−1,5)(−3,05) = 4,575 ; (−0,5)(−0,95) = 0,475 ; (0,5)(0,85) = 0,425 ; (1,5)(3,15) = 4,725 → somme 10,2. Somme $(x_i-\bar x)^2 = 5$. $a = 10{,}2/5 = 2{,}04$ ; $b = 5{,}05 - 2{,}04 \times 2{,}5 = -0{,}05$. Droite : $y = 2{,}04x - 0{,}05$. L'estimation à vue (2,07) était à 1,5 % près : toujours estimer avant de calculer, pour détecter les erreurs de saisie.

## Exercice 2 — Étalonnage d'une cellule de charge (exercice pivot)

**Énoncé.** Un pont de jauges donne les relevés : 0 N → 0,02 V ; 250 N → 2,03 V ; 500 N → 4,01 V ; 750 N → 6,04 V.

1. Droite des moindres carrés (pente et offset).
2. Force lue pour U = 3,10 V.
3. L'offset de 0,02 V correspond à combien de force ?

**Solution**

1. $\bar{F} = 375$, $\bar{U} = 3{,}025$. Produits : (−375)(−3,005) = 1126,9 ; (−125)(−0,995) = 124,4 ; (125)(0,985) = 123,1 ; (375)(3,015) = 1130,6 → somme 2505. Somme des carrés : 2×(375² + 125²) = 312 500. $a = 2505/312\,500 = 0{,}008016$ V/N ; $b = 3{,}025 - 0{,}008016 \times 375 = 0{,}019$ V. Droite : $U = 0{,}008016\,F + 0{,}019$.
2. $F = \dfrac{3{,}10 - 0{,}019}{0{,}008016} \approx 384{,}3$ N.
3. $0{,}019/0{,}008016 \approx 2{,}4$ N. C'est la **force parasite à zéro** : poids des éléments de transmission du capteur ou dérive électronique. On la corrige par tare, mais la connaître chiffrée fait partie de la fiche d'étalonnage.

## Exercice 3 — Le lien avec le fil 4

**Énoncé.** Sur le capteur de l'exemple travaillé, les résidus (U mesuré − U droite) sont : −0,001 ; −0,002 ; +0,007 ; −0,004 V. On refait l'étalonnage 10 fois : la pente varie entre 0,0151 et 0,0153 V/N.

1. Que représente la variation de la pente entre étalonnages ?
2. Quel outil du fil 4 permet de la quantifier ?

**Solution**

1. Elle représente la **répétabilité** de l'étalonnage : le bruit aléatoire de la mesure, indépendant du biais (offset) qui, lui, est reproductible.
2. L'**intervalle de confiance** sur la pente (et l'écart-type des pentes mesurées) : avec 10 étalonnages, on estime l'écart-type de la pente, puis l'intervalle à 95 %. C'est exactement le chapitre [estimation et tests](../fil-4-statistiques/estimation-tests-hypothese.md) : la méthode des moindres carrés produit la meilleure estimation, les statistiques disent **à quel point on peut lui faire confiance**.

# Ce qu'il faut retenir

- Données bruitées ⇒ pas de solution exacte, mais une droite optimale.
- $a = \frac{\text{cov}(x,y)}{\text{var}(x)}$, $b = \bar{y} - a\bar{x}$ ; r² mesure la linéarité.
- Élever au carré empêche les compensations et pénalise les gros écarts.
- L'étalonnage s'utilise dans les deux sens : mesurer, puis **inverser** pour revenir à la grandeur physique.
- Image mentale : les résidus sont les petites flèches verticales entre les points et la droite — leur somme des carrés, c'est ce qu'on a minimisé.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Ajuster une droite | $a = \frac{\text{cov}}{\text{var}}$, $b = \bar y - a \bar x$ | Les formules |
| Juger la linéarité | r² proche de 1 | Les formules |
| Revenir à la force | inverser la droite : $F = \frac{U-b}{a}$ | Exemple travaillé |
| Chiffrer un offset | b converti en unités physiques | Exercice 2 |
| Fiabiliser une pente | intervalle de confiance (fil 4) | Exercice 3 |

# Ressources et liens

- [Yvan Monka — Ajustement affine, moindres carrés](https://www.youtube.com/results?search_query=yvan+monka+ajustement+affine+moindres+carr%C3%A9s)
- [Revisetonbut.fr — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
