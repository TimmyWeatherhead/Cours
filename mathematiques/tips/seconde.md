---
titre: Tips Seconde : vecteurs, fonctions, boucles, graphes, tolérances
niveau: debutant
classe: Seconde
tags: [seconde, tips, astuces, vecteurs, variations, algorithmique, graphes, tolérances]
ordre: 2
resume: Les réflexes de 2nde : vecteurs et repères, variations et extremums, algorithmique, graphes et premières tolérances dimensionnelles.
---



Réflexes, contrôles de cohérence et pièges désamorcés pour le niveau 2nde. Chaque tip renvoie au chapitre complet.

```mermaid
flowchart TB
    D["Dessiner<br/>la situation"] --> S["Nommer les objets :<br/>points, flèches"]
    S --> C["Calculer"] --> T["Tester<br/>un cas particulier"]
```

## Repères et vecteurs

- **Réflexe** : un vecteur se lit « départ → arrivée » : $\vec{AB} = (x_B - x_A \,; y_B - y_A)$ : **toujours** arrivée moins départ, jamais l'inverse. → [Repères, coordonnées et vecteurs : le plan cartésien](../fil-2-geometrie-vecteurs/reperes-vecteurs.md)
- **Astuce Chasles** : pour un chemin en plusieurs étapes, écrire la somme des flèches bout à bout et les intermédiaires **s'annulent** : $\vec{AB} + \vec{BC} + \vec{CD} = \vec{AD}$. En GMP : le jeu d'un montage est la somme des flèches de la chaîne de cotes.
- **Contrôle** : deux vecteurs colinéaires ⇒ leurs coordonnées **proportionnelles** : $xy' - x'y = 0$ (produit en croix des composantes).

## Variations, extremums, fonctions de référence

- **Réflexe** : reconnaître **d'abord** la fonction de référence (carré, inverse, racine, affine), puis décrire son déplacement : ne jamais tracer au hasard. → [Fonctions de référence et second degré : carré, inverse, racine, parabole](../fil-1-linearite/fonctions-reference-second-degre.md)
- **Contrôle** : un extremum se donne **en deux parties** : où (abscisse) et combien (valeur) : $f(30) = 400$, jamais « le maximum est 400 » seul.
- **Piège désamorcé** : variations ≠ signe. $x^2 - 10$ est négatif près de 0 **et** croissant après 0 : deux tableaux distincts.

## Algorithmique : variables, boucles, tests

- **Réflexe** : **exécuter sa boucle à la main** sur un petit cas (3 tours, avec un tableau des valeurs de chaque variable à chaque tour) avant de déclarer l'algorithme juste. → [Algorithmique et boucles : faire répéter la machine](../fil-5-algorithmique/algorithmique-boucles.md)
- **Contrôle** : une boucle « pour i de 1 à n » s'arrête **toujours** ; une boucle « tant que » peut ne **jamais** s'arrêter : vérifier que la condition finit par devenir fausse.
- **Piège désamorcé** : initialiser la variable **avant** la boucle : une somme commence à 0, un produit à 1.

## Graphes : sommets, arêtes, degrés

- **Réflexe** : compter les degrés **sommet par sommet** : $\sum \deg = 2 \times$ nombre d'arêtes : le moyen le plus rapide de vérifier que le dessin du graphe est complet. → [Modéliser des relations avec des graphes : sommets, arêtes, degrés](../fil-6-graphes-reseaux/graphes-modeles-relations.md)
- **Astuce** : un graphe se dessine en 10 secondes et se lit mieux qu'un texte : la structure seule compte (points, traits), la géométrie du dessin n'a pas d'importance.

## Tolérances et cotes limites

- **Réflexe** : écrire les **trois lignes** avant tout : nominale, $L_{\max}$, $L_{\min}$ : puis $T = es - ei = L_{\max} - L_{\min}$. → [Cotes limites et tolérances : ce que le plan promet](../fil-7-dimensionnel/tolerances-cotes-limites.md)
- **Contrôle** : un ajustement H7/g6 doit donner un **jeu minimal positif ou nul** : jeu minimal = $L_{\min}$(alésage) − $L_{\max}$(arbre) = 50,000 − 49,991 = 0,009 mm. Un jeu minimal négatif sur un ajustement glissant signale une erreur de lecture des bornes.
- **Piège désamorcé** : les écarts es et ei comptent **depuis la ligne zéro** (la cote nominale), avec leur signe : $L_{\max} = 50 + (-0{,}009) = 49{,}991$ pour un arbre g6.

## Contrôles express avant de rendre

| Ce que je viens de faire | Contrôle en 10 secondes |
|---|---|
| Coordonnées de vecteur | arrivée − départ (et pas l'inverse) |
| Colinéarité | $xy' - x'y = 0$ |
| Tableau de variations | extremum noté (où ; combien) |
| Boucle | testée à la main sur un petit cas |
| Graphe | $\sum \deg = 2 \times$ arêtes |
| Tolérance | $T = L_{\max} - L_{\min}$, jeu minimal ≥ 0 |

## Ressources et liens

- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
