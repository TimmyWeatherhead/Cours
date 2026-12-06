---
titre: Tips 3ème : les réflexes des fondamentaux
niveau: debutant
classe: 3ème
tags: [3eme, tips, astuces, proportionnalité, pythagore, trigo, équations, statistiques]
ordre: 1
resume: Les réflexes, contrôles de cohérence et pièges désamorcés pour les notions de 3ème : ce qu'on vérifie avant de rendre sa copie.
---



Fiche de réflexes : pour chaque notion, **l'astuce qui fait gagner du temps**, le **contrôle de cohérence** à faire avant de rendre, et le **piège** déjà vu en classe. Chaque tip renvoie au chapitre complet.

```mermaid
flowchart TB
    L["1 · Lire :<br/>que demande-t-on ?"] --> E["2 · Estimer<br/>un ordre<br/>de grandeur"]
    E --> C["3 · Calculer"] --> V["4 · Vérifier :<br/>l'ordre de grandeur<br/>tient-il ?"]
```

## Proportionnalité et pourcentages

- **Réflexe** : avant le produit en croix, se demander « grandir ou rapetisser ? ». Un élargissement de plan fait grandir les cotes, une réduction les fait rapetisser : le sens du coefficient se choisit **avant** le calcul. → [De la proportionnalité aux fonctions : décrire une dépendance](../fil-1-linearite/proportionnalite-fonctions.md)
- **Contrôle** : une augmentation de 20 % puis une baisse de 20 % **ne revient pas** au point de départ (×1,2 puis ×0,8 = ×0,96 : on perd 4 %). Les pourcentages se multiplient, ils ne s'additionnent pas.
- **Piège désamorcé** : « hausse de 50 % » ne signifie pas « la nouvelle valeur est la moitié » mais l'**ancienne fois 1,5**.

## Pythagore

- **Réflexe** : l'hypoténuse est **toujours** le plus grand côté : si ton calcul donne une hypoténuse plus petite qu'un autre côté, c'est le carré qui a sauté : $c^2 = a^2 + b^2$, pas $a^2 = c^2 + b^2$. → [Le théorème de Pythagore : vérifier un angle droit](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md)
- **Contrôle** : la réciproque avant de dire « rectangle » : si $c^2 \neq a^2 + b^2$, le triangle **n'est pas** rectangle : ne jamais utiliser cos/sin sur un triangle qui n'est pas prouvé rectangle.
- **Astuce GMP** : 3-4-5 pour contrôler une équerre sur un banc de contrôle : si les côtés mesurent 300 et 400 mm, la diagonale doit faire **exactement** 500 mm.

## Thalès et mise à l'échelle

- **Réflexe** : repérer la configuration (papillon ou emboîté) **en dessinant** les deux triangles séparés : les rapports s'écrivent toujours « côté du petit / côté du grand ». → [Le théorème de Thalès : proportions et mises à l'échelle](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)
- **Contrôle** : l'échelle 1:50 fait des cotes **50 fois plus petites** : une pièce de 2 m de long mesure 2 000 / 50 = 40 mm sur le plan.

## Trigonométrie du triangle rectangle

- **Réflexe** : SOH-CAH-TOA : **S**inus = **O**pposé/**H**ypoténuse, **C**osinus = **A**djacent/**H**ypoténuse, **T**angente = **O**pposé/**A**djacent. Écrire les trois lignes au brouillon, rayer ce qui manque. → [Trigonométrie du triangle rectangle : cos, sin, tan](../fil-3-trigonometrie/trigonometrie-triangle.md)
- **Contrôle** : cosinus et sinus sont **toujours** entre 0 et 1 pour un angle aigu ; si tu trouves 2,3, l'angle ou le côté a été mal identifié. La tangente, elle, peut dépasser 1.

## Équations et calcul littéral

- **Réflexe** : la balance : la même opération **des deux côtés** à chaque étape, une ligne par étape. Pour les fractions, tout multiplier par le dénominateur d'abord. → [Équations et calcul littéral : remonter une formule](../fil-5-algorithmique/equations-calcul-litteral.md)
- **Contrôle** : **remplacer** la solution dans l'équation de départ : si $x = 5$ ne rend pas l'égalité vraie, la solution est fausse : ce contrôle coûte 10 secondes.

## Statistiques descriptives

- **Réflexe** : **trier** les valeurs avant de chercher la médiane : la médiane est la valeur du **milieu de la liste triée**, pas « la deuxième » de la liste en vrac. → [Statistiques descriptives : moyenne, médiane, écart-type](../fil-4-statistiques/statistiques-descriptives.md)
- **Contrôle** : la moyenne est toujours **entre** le min et le max, généralement plus près des valeurs nombreuses. Une moyenne en dehors de l'étendue = erreur de calcul.

## Probabilités simples

- **Réflexe** : dessiner **l'arbre** avant tout calcul : une branche = un cas, les produits sur un chemin, les sommes entre chemins. → [Probabilités simples : quantifier le hasard d'un lot](../fil-4-statistiques/probabilites-simples.md)
- **Contrôle** : la somme des probabilités des branches d'un nœud vaut **1** : sinon une branche manque.

## Contrôles express avant de rendre

| Ce que je viens de faire | Contrôle en 10 secondes |
|---|---|
| Produit en croix | re-multiplier : le sens de proportionnalité tient ? |
| Pythagore | hypoténuse = plus grand côté ? |
| Trigo | sinus ou cosinus entre 0 et 1 ? |
| Équation | je remplace et je teste l'égalité |
| Moyenne | entre min et max ? |
| Probabilité | la somme au nœud vaut 1 ? |

## Ressources et liens

- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
