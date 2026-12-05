---
titre: Probabilités simples : quantifier le hasard d'un lot
niveau: debutant
tags: [3eme, probabilités, cas favorables, rebut, lot]
ordre: 2
resume: Calculer la probabilité d'un événement à partir d'un décompte — taux de rebut, tirage au hasard — et lire la relation entre probabilité et statistiques.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [statistiques descriptives](statistiques-descriptives.md) · **Sert à** : probabilités conditionnelles et loi binomiale (1ère) → estimation et tests (F115, BUT) → fiabilité (BUT)

# Ce que la notion représente

Une probabilité, c'est une **proportion annoncée à l'avance** : sur tous les cas possibles, combien réalisent l'événement.

```mermaid
flowchart LR
    D["Lot de 200 pièces<br/>196 conformes · 4 défectueuses"] --> P1["P(conforme) = 196/200 = 0,98"]
    D --> P2["P(défectueuse) = 4/200 = 0,02"]
    S["Toutes les cases du lot"] --> F["On colorie les cases 'favorables'<br/>P = cases colorées / cases totales"]
```

> **À retenir** : une probabilité est toujours entre 0 et 1, et $P(\text{événement}) + P(\text{son contraire}) = 1$.

# La formule

$$P(A) = \frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}} \qquad P(\bar{A}) = 1 - P(A)$$

| Symbole | Signification | Remarque |
|---|---|---|
| $P(A)$ | probabilité de l'événement $A$ | entre 0 et 1, souvent en % |
| cas possibles | **tous** les résultats envisageables | équiprobables |
| $\bar{A}$ | l'événement contraire ("non $A$") | $P(\bar{A}) = 1 - P(A)$ |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Statistiques<br/>descriptives"] --> N["Probabilités<br/>simples"] --> E1["Probas conditionnelles<br/>et arbres (1ère)"]
    N --> E2["Loi binomiale<br/>(1ère)"]
    E2 --> E3["Fiabilité : R(t)<br/>(BUT)"]
```

Les statistiques descriptives **regardent en arrière** (décrire ce qui a été mesuré) ; les probabilités **regardent en avant** (prédire ce qui va arriver). C'est le même décompte : le taux de rebut observé hier devient la probabilité de rebut de demain.

# Exemple travaillé

Sur 500 pièces contrôlées, 12 sont hors tolérance.

1. Probabilité qu'une pièce prise au hasard soit hors tolérance :

$$P(\text{défectueuse}) = \frac{12}{500} = 0{,}024 = 2{,}4\ \%$$

2. Probabilité qu'elle soit conforme (événement contraire) :

$$P(\text{conforme}) = 1 - 0{,}024 = 0{,}976 = 97{,}6\ \%$$

3. Sur un échantillon de 20 pièces, nombre **attendu** de défectueuses :

$$20 \times 0{,}024 = 0{,}48 \text{ pièce (en moyenne — pas forcément un nombre entier sur un lot précis)}$$

# Pièges classiques

> **Piège classique** : donner une probabilité supérieure à 1 (ou en %, supérieure à 100 %). Si tu trouves 1,2, tu as divisé les cas possibles par les favorables : la formule est $\frac{\text{favorables}}{\text{possibles}}$, jamais l'inverse.

> **Piège n°2** : additionner les probabilités d'événements qui se recouvrent. "P(problème de diamètre) = 0,05, P(problème de rugosité) = 0,03, donc P(problème) = 0,08" est faux si une pièce peut avoir les deux défauts.

> **Piège n°3** : confondre "probabilité" et "certitude sur un petit lot". Avec $P = 0{,}024$, un lot de 10 pièces n'aura jamais "0,24 pièce défectueuse" : il en aura 0, 1 ou plus. Le nombre 0,24 est une **moyenne sur beaucoup de lots de 10**.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Décompte et contraire

Un lot de 250 vis contient 8 vis à tête abîmée et 15 vis trop longues (aucune vis n'a les deux défauts).

1. Probabilité qu'une vis prise au hasard soit abîmée ? trop longue ? défectueuse (au moins un défaut) ?
2. Probabilité qu'elle soit bonne ?

**Solution**

1. $P(\text{abîmée}) = 8/250 = 0{,}032$ ; $P(\text{trop longue}) = 15/250 = 0{,}06$ ; les défauts sont exclusifs, donc $P(\text{défectueuse}) = 0{,}032 + 0{,}06 = 0{,}092$.
2. $P(\text{bonne}) = 1 - 0{,}092 = 0{,}908 = 90{,}8\ \%$.

## Exercice 2 — Taux de rebut et cadence (exercice pivot : production)

**Énoncé.** Une presse produit 400 pièces par heure avec un taux de rebut de 1,5 %.

1. Quelle est la probabilité qu'une pièce prise au hasard soit bonne ?
2. Combien de pièces bonnes espérer sur une journée de 7 heures ?
3. Le client exige 2 800 pièces bonnes livrées. La journée suffit-elle ? Que proposez-vous ?

**Solution**

1. $P(\text{bonne}) = 1 - 0{,}015 = 0{,}985$.
2. Production : $400 \times 7 = 2\,800$ pièces ; pièces bonnes attendues : $2\,800 \times 0{,}985 = 2\,758$.
3. Non : il manque 42 pièces bonnes. Il faut augmenter la cadence (produire environ $2\,800/0{,}985 \approx 2\,843$ pièces, soit environ 1,5 % de plus) ou réduire le rebut. **C'est le réflexe productique : raisonner en probabilités pour dimensionner la production.**

# Ce qu'il faut retenir

- $P(A) = \frac{\text{favorables}}{\text{possibles}}$ : toujours entre 0 et 1.
- $P(\bar{A}) = 1 - P(A)$ : passer par le contraire est souvent plus rapide.
- Image mentale : colorier les cases favorables dans toutes les cases possibles.
- En GMP : taux de rebut, probabilité de conformité, dimensionnement de production.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une probabilité simple | favorables / possibles | La formule |
| Passer par le contraire | $P(\bar{A}) = 1 - P(A)$ | La formule |
| Additionner des probabilités | seulement si événements **exclusifs** | Pièges classiques |
| Estimer un nombre attendu | nombre de tirages × probabilité | Exemple travaillé |
| Dimensionner une production | production ÷ P(bonne) | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Probabilités (3ème)](https://www.youtube.com/results?search_query=yvan+monka+probabilit%C3%A9s+troisi%C3%A8me)
- [Ilemaths — exercices sur les probabilités](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
