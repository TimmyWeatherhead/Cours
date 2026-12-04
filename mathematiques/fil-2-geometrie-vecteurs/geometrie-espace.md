---
titre: Géométrie de l'espace : vecteurs normaux et équations de plans
niveau: intermediaire
tags: [terminale, espace, plan, vecteur normal, équation de plan, 3D]
ordre: 5
resume: Passer du plan à l'espace — les coordonnées prennent une troisième cote, et un plan entier se décrit par une seule flèche perpendiculaire.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [produit scalaire](produit-scalaire.md) · [repères et vecteurs](reperes-vecteurs.md) · **Sert à** : [matrices et rotations](matrices-rotations.md) → [changement de base](changement-de-base-complexes.md) → torseurs, statique 3D, FAO (BUT)

# Ce que la notion représente

En 3D, les coordonnées gagnent une cote $(x \,; y \,; z)$ — les trois axes des machines-outils. Et un **plan** entier se résume à un point + une seule flèche : le **vecteur normal** $\vec{n}$, perpendiculaire au plan.

```mermaid
flowchart LR
    P["Plan (P)"] --- N["↑ n (vecteur normal,<br/>perpendiculaire au plan)"]
    M["M ∈ (P)"] -.-> P
    R["Caractéristique :<br/>n · AM = 0 pour tout M du plan"]
```

> **À retenir** : un point et une flèche perpendiculaire **définissent tout le plan**. Le produit scalaire est passé en mode "détecteur" : $\vec{n} \cdot \vec{AM} = 0$ dit "M est dans le plan" en une seule équation.

# La formule

**Plan de point $A$ et de vecteur normal $\vec{n}(a \,; b \,; c)$** : le point $M(x \,; y \,; z)$ appartient au plan si et seulement si

$$\vec{n} \cdot \vec{AM} = 0 \iff a\,x + b\,y + c\,z + d = 0 \qquad (d = -\vec{n} \cdot \vec{OA})$$

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\vec{n}(a\,; b\,; c)$ | vecteur normal au plan | direction de broche perpendiculaire à la surface |
| $(x \,; y \,; z)$ | coordonnées 3D | cotes X/Y/Z de la CN |
| $d$ | constante de position | où se trouve le plan dans l'espace |
| $\vec{n} \cdot \vec{AM} = 0$ | test d'appartenance | vérifier une surface d'appui |

Distance d'un point $M$ au plan : $d(M, P) = \dfrac{|\vec{n} \cdot \vec{AM}|}{\lVert\vec{n}\rVert}$ — encore le produit scalaire, en mode "projection".

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Produit scalaire :<br/>projeter (1ère)"] --> N["Espace : plans et<br/>normales (Tle)"] --> E1["Matrices : tourner<br/>(Tle maths expertes)"]
    N --> E2["Changement de base :<br/>eⁱᶿ puis 3×3 (Tle-BUT)"]
    N --> E3["Torseurs : mise en position,<br/>statique 3D (BUT)"]
```

Le produit scalaire savait dire "perpendiculaire" dans le plan ; l'espace en fait **l'outil de description des surfaces**. Toute surface plane d'une pièce est un plan de la géométrie : surface d'appui, plan d'usinage, direction d'outil en 5 axes. Le maillon suivant (matrices) apprendra à **tourner** ces objets.

# Exemple travaillé

La surface d'appui d'une pièce a pour équation $2x - y + z - 5 = 0$.

1. **Vecteur normal** : les coefficients de $x, y, z$ donnent $\vec{n}(2 \,; -1 \,; 1)$.
2. **A(1 ; 0 ; 3) est-il dans le plan ?** $2 \times 1 - 0 + 3 - 5 = 0$ ✓ — oui.
3. **Distance de B(3 ; 0 ; 2) au plan** : $\vec{n} \cdot \vec{AB} = 2(2) - 1(0) + 1(-1) = 3$ ; $\lVert\vec{n}\rVert = \sqrt{6}$ ; $d = \frac{3}{\sqrt{6}} \approx 1{,}22$.
4. **Lecture physique** : $\vec{n}$ est la direction dans laquelle la surface "résiste" — c'est elle qui porte l'effort normal d'un appui.

# Pièges classiques

> **Piège classique** : chercher "le" vecteur normal d'un plan. Tous les multiples $k\,\vec{n}$ sont des normales valables : le plan $2x - y + z - 5 = 0$ a pour normales $(2 \,; -1 \,; 1)$, $(4 \,; -2 \,; 2)$… On en choisit un et on reste cohérent.

> **Piège n°2** : confondre un vecteur **du** plan et le vecteur **normal**. Deux vecteurs directeurs du plan vérifient $\vec{u} \cdot \vec{n} = 0$ — ils sont perpendiculaires à $\vec{n}$, pas égaux à lui.

> **Piège n°3** : oublier la valeur absolue dans la distance. $d = \frac{|\vec{n} \cdot \vec{AM}|}{\lVert\vec{n}\rVert}$ contient une **valeur absolue** : sans elle, un point "sous" le plan donnerait une distance négative.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trouver l'équation d'un plan

Un plan d'usinage passe par A(1 ; 2 ; 0) et a pour vecteur normal $\vec{n}(1 \,; 0 \,; 3)$. Donner son équation. Le point B(4 ; 5 ; 1) y appartient-il ?

**Solution**

$\vec{n} \cdot \vec{AM} = 0 \iff x - 1 + 3z = 0 \iff x + 3z - 1 = 0$. Pour B : $4 + 3 - 1 = 6 \ne 0$ — B n'est pas dans le plan (il est à $\frac{6}{\sqrt{10}} \approx 1{,}9$ unité du plan, du côté vers lequel pointe $\vec{n}$).

## Exercice 2 — Surface d'appui et mise en position (exercice pivot : statique)

**Énoncé.** Une pièce repose sur un appui plan d'équation $x + 2y + 2z - 6 = 0$. Une force d'usinage $\vec{F}(300 \,; 600 \,; 0)$ N s'applique sur la pièce.

1. Donner $\vec{n}$ et $\lVert\vec{n}\rVert$.
2. Calculer la composante de $\vec{F}$ **perpendiculaire** au plan (projection sur $\vec{n}$) et celle qui **glisse** dans le plan.
3. La composante perpendiculaire est-elle reprise par l'appui ? Que représente la composante tangentielle ?

**Solution**

1. $\vec{n}(1 \,; 2 \,; 2)$, $\lVert\vec{n}\rVert = 3$.
2. $\vec{F} \cdot \vec{n} = 300 + 1200 + 0 = 1500$. Composante normale : $\vec{F}_\perp = \frac{1500}{\lVert\vec{n}\rVert^2}\,\vec{n} = \frac{1500}{9}(1 \,; 2 \,; 2) \approx (166{,}7 \,; 333{,}3 \,; 333{,}3)$, d'intensité $\frac{1500}{3} = 500$ N. Composante tangentielle : $\vec{F} - \vec{F}_\perp \approx (133{,}3 \,; 266{,}7 \,; -333{,}3)$, d'intensité $\sqrt{670{,}8^2 - 500^2} \approx 447$ N (avec $\lVert\vec{F}\rVert = \sqrt{450\,000} \approx 670{,}8$ N).
3. La composante normale (500 N) est reprise par l'appui plan, si elle presse la pièce contre lui. La composante tangentielle (≈ 447 N) tend à faire **glisser** la pièce sur l'appui : elle doit être reprise par des butées latérales, du bridage ou le frottement. **C'est le calcul de base de la mise en position** : séparer ce que l'appui reprend de ce qu'il faut retenir autrement.

# Ce qu'il faut retenir

- Un plan = un point + un vecteur normal : $\vec{n} \cdot \vec{AM} = 0$, soit $ax + by + cz + d = 0$.
- Les coefficients de l'équation **sont** le vecteur normal.
- Distance d'un point au plan : $\frac{|\vec{n} \cdot \vec{AM}|}{\lVert\vec{n}\rVert}$.
- Image mentale : la flèche qui traverse le plan à angle droit.
- En GMP : surfaces d'appui, mise en position, direction d'outil, statique 3D.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire une équation de plan | coefficients = vecteur normal $\vec{n}$ | La formule |
| Écrire l'équation d'un plan | $\vec{n} \cdot \vec{AM} = 0$ | Exercice 1 |
| Tester l'appartenance | $ax + by + cz + d \stackrel{?}{=} 0$ | Exemple travaillé |
| Distance point-plan | $\frac{|\vec{n} \cdot \vec{AM}|}{\lVert\vec{n}\rVert}$ | La formule |
| Décomposer un effort sur un appui | $\vec{F}_\perp = \frac{\vec{F}\cdot\vec{n}}{\lVert\vec{n}\rVert^2}\,\vec{n}$, puis $\vec{F} - \vec{F}_\perp$ | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Équations de plans (Tle)](https://www.youtube.com/results?search_query=yvan+monka+%C3%A9quation+de+plan+vecteur+normal)
- [Ilemaths — géométrie dans l'espace](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
