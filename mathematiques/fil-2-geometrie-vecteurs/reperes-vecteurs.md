---
titre: Repères, coordonnées et vecteurs : le plan cartésien
niveau: debutant
tags: [seconde, repère, coordonnées, vecteurs, Chasles, CN, machine]
ordre: 3
resume: Placer et déplacer — les coordonnées des machines à commandes numériques, les vecteurs comme déplacements, la relation de Chasles pour enchaîner les mouvements.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [Pythagore](pythagore-controle-equerre.md) · [Thalès](thales-mise-a-lechelle.md) · **Sert à** : [produit scalaire (1ère)](produit-scalaire.md) → espace (Tle) → matrices et torseurs (BUT)

# Ce que la notion représente

Un **repère** donne une adresse à chaque point : deux nombres, deux axes. Un **vecteur** est un déplacement : "de combien avancer, de combien monter" — indépendamment du point de départ.

```mermaid
flowchart LR
    O["Origine O (0 ; 0)<br/>= point zéro machine"] --- X["axe X<br/>(longitudinal)"]
    O --- Y["axe Y<br/>(transversal)"]
    M["Point M (120 ; 45)<br/>= position de l'outil"]
```

```mermaid
flowchart LR
    A["A"] -- "AB→ = (30 ; 40)" --> B["B"] -- "BC→ = (−10 ; 25)" --> C["C"]
    A -. "AC→ = AB→ + BC→ = (20 ; 65)<br/>(Chasles : mettre bout à bout)" .-> C
```

> **À retenir** : un point est une **adresse**, un vecteur est un **déplacement**. Le même vecteur peut partir de n'importe où — seule compte la différence de coordonnées.

# La formule

$$M(x_M \,; y_M) \qquad \vec{AB} = \begin{pmatrix} x_B - x_A \\ y_B - y_A \end{pmatrix} \qquad \vec{AB} + \vec{BC} = \vec{AC} \ \text{(Chasles)} \qquad AB = \lVert\vec{AB}\rVert = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$$

Deux vecteurs sont **colinéaires** si l'un est multiple de l'autre : $\vec{u} = k\,\vec{v}$ — ils ont la même direction (parallèles, éventuellement opposés).

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $(x\,; y)$ | coordonnées d'un point | cotes X/Y du programme d'usinage |
| $\vec{AB}$ | déplacement de A vers B | mouvement élémentaire de la table |
| $\lVert\vec{u}\rVert$ | norme : longueur du déplacement | distance parcourue (via Pythagore) |
| colinéarité | même direction | trajectoire rectiligne, alignement de trous |

La formule de la distance est **Pythagore déguisé** : le déplacement $(\Delta x \,; \Delta y)$ est l'hypoténuse d'un triangle rectangle de côtés $\Delta x$ et $\Delta y$ — le maillon 1 du fil revient ici en formule.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Pythagore et Thalès<br/>(3ème)"] --> N["Repères et<br/>vecteurs (2nde)"] --> E1["Produit scalaire<br/>(1ère) : projeter"]
    N --> E2["Complexes : le vecteur<br/>devient un nombre (Tle)"]
    E1 --> E3["Torseurs : les vecteurs<br/>portent les forces (BUT)"]
```

Jusqu'ici la géométrie décrivait des **figures**. Avec les repères, elle décrit des **positions et des mouvements** — le langage exact des machines à commandes numériques. La suite du fil fera des vecteurs des objets calculables (produit scalaire), puis des nombres (complexes), puis des opérateurs mécaniques (torseurs).

# Exemple travaillé

Un programme de perçage contient les points A(20 ; 15), B(90 ; 75) et C(150 ; 75) (mm).

1. **Vecteur AB** : $\begin{pmatrix} 90 - 20 \\ 75 - 15 \end{pmatrix} = \begin{pmatrix} 70 \\ 60 \end{pmatrix}$.
2. **Distance AB** (Pythagore) : $\sqrt{70^2 + 60^2} = \sqrt{8500} \approx 92{,}2$ mm.
3. **Déplacement BC** : $\begin{pmatrix} 60 \\ 0 \end{pmatrix}$ — horizontal pur.
4. **Chasles** : $\vec{AC} = \vec{AB} + \vec{BC} = \begin{pmatrix} 130 \\ 60 \end{pmatrix}$, et C(150 ; 75) vérifie : $20 + 130 = 150$ ✓, $15 + 60 = 75$ ✓.

# Pièges classiques

> **Piège classique** : confondre point et vecteur. B(90 ; 75) est une **adresse** ; $\vec{AB}(70 \,; 60)$ est un **déplacement**. Écrire $\vec{AB} = (90 \,; 75)$ est faux : il faut la **différence** des coordonnées.

> **Piège n°2** : inverser l'ordre dans Chasles. $\vec{AB} + \vec{BC} = \vec{AC}$ : la **fin** du premier est le **début** du second. $\vec{AB} + \vec{AC}$ ne se simplifie pas.

> **Piège n°3** : additionner des longueurs au lieu de vecteurs. $AB + BC \ne AC$ en général (le chemin détourné est plus long que la ligne droite) : on additionne les **coordonnées**, puis on calcule les longueurs si besoin.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Distances et alignements

Trois trous : P(10 ; 20), Q(50 ; 80), R(70 ; 110).

1. Distance PQ ? PR ?
2. Les trois centres sont-ils alignés ?

**Solution**

1. $\vec{PQ} = (40 \,; 60)$, $PQ = \sqrt{1600 + 3600} = \sqrt{5200} \approx 72{,}1$ mm ; $\vec{PR} = (60 \,; 90)$, $PR = \sqrt{3600 + 8100} = \sqrt{11700} \approx 108{,}2$ mm.
2. $\vec{PQ} = (40 \,; 60)$ et $\vec{PR} = (60 \,; 90)$ : $\vec{PR} = 1{,}5\,\vec{PQ}$ — **colinéaires**, donc P, Q, R sont alignés (le trou R est dans le prolongement de PQ : à vérifier si l'alignement est voulu !).

## Exercice 2 — Programme de détourage (exercice pivot : commande numérique)

**Énoncé.** Un détourage part de O(0 ; 0), va en A(40 ; 0), puis B(40 ; 30), puis C(10 ; 30), puis revient en O.

1. Décomposer le programme en vecteurs et vérifier que le chemin est **fermé** (somme des vecteurs = $\vec{0}$).
2. Longueur totale du parcours ?
3. Pour un déplacement rapide hors matière, l'opérateur veut aller directement de O à B. Quel vecteur ? Quel gain de longueur sur O→A→B ?

**Solution**

1. $\vec{OA} = (40 \,; 0)$, $\vec{AB} = (0 \,; 30)$, $\vec{BC} = (-30 \,; 0)$, $\vec{CO} = (-10 \,; -30)$. Somme : $(40 - 30 - 10 \,; 0 + 30 - 30) = (0 \,; 0)$ ✓ — fermé, cohérent.
2. $40 + 30 + 30 + \sqrt{10^2 + 30^2} \approx 100 + 31{,}6 = 131{,}6$ mm.
3. $\vec{OB} = (40 \,; 30)$, longueur $\sqrt{1600 + 900} = 50$ mm au lieu de $40 + 30 = 70$ mm : **gain de 20 mm** (Pythagore dans le triangle rectangle OAB). C'est le calcul d'un déplacement rapide — et la preuve que la décomposition vectorielle vérifie les programmes avant l'usinage.

# Ce qu'il faut retenir

- Point = adresse ; vecteur = déplacement : $\vec{AB} = (x_B - x_A \,; y_B - y_A)$.
- Chasles : mettre **bout à bout** ; distance = Pythagore sur les coordonnées.
- Colinéarité : $\vec{u} = k\,\vec{v}$ — même direction.
- Image mentale : les flèches enchaînées du programme d'usinage.
- En GMP : cotes CN, trajectoires, vérification de fermeture de parcours.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le déplacement de A vers B | $\vec{AB} = (x_B - x_A \,; y_B - y_A)$ | La formule |
| Enchaîner des déplacements | Chasles : $\vec{AB} + \vec{BC} = \vec{AC}$ | La formule |
| Calculer une distance | $\sqrt{(\Delta x)^2 + (\Delta y)^2}$ | La formule |
| Vérifier un alignement | colinéarité $\vec{u} = k\vec{v}$ | Exercice 1 |
| Vérifier un parcours fermé | somme des vecteurs = $\vec{0}$ | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Vecteurs et repérage (2nde)](https://www.youtube.com/results?search_query=yvan+monka+vecteurs+rep%C3%A8re+seconde)
- [Ilemaths — exercices sur les vecteurs](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
