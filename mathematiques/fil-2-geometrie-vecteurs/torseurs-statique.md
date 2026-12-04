---
titre: Torseurs et statique : les vecteurs qui poussent et qui tournent
niveau: avance
tags: [but-gmp, torseur, statique, IsoStat, moment, mise en position]
ordre: 8
resume: Le torseur — résultante et moment en un seul objet — le langage officiel de la mécanique du BUT, alimenté par le produit scalaire, les plans et les systèmes linéaires.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **BUT — via mécanique (F113 : statique du solide)** · **Vient de** : [produit scalaire](produit-scalaire.md) · [géométrie de l'espace](geometrie-espace.md) · [matrices et rotations](matrices-rotations.md) · **Sert à** : dynamique du solide, RDM, dimensionnement des outillages (BUT)

# Ce que la notion représente

Une action mécanique sur un solide fait deux choses : elle **pousse** (résultante) et elle **tourne** (moment). Le **torseur** regroupe les deux en un seul objet.

```mermaid
flowchart LR
    S["Solide S"] -- "R→ : résultante<br/>(flèche glissante : POUSSER)" --> T["Torseur complet"]
    S -- "M→(O) : moment<br/>(flèche tournante : TOURNER)" --> T
    T --> U["Changement de point :<br/>M(P) = M(O) + OP ∧ R<br/>déplacer la flèche en la faisant tourner"]
```

> **À retenir** : la résultante dit **de combien ça pousse**, le moment dit **autour de quoi et combien ça tourne**. Le même effort peut pousser fort sans tourner (effort centré) ou surtout tourner (couple).

# La formule

**Éléments de réduction au point O** (base $B$) :

$$\mathcal{T}_{A \to S} = \begin{Bmatrix} \vec{R} \\ \vec{M}(O) \end{Bmatrix}_B \qquad \text{avec } \vec{M}(O) = \vec{OA} \wedge \vec{F} \ \text{pour une force } \vec{F} \text{ en } A$$

**Changement de point** (le cœur du calcul des torseurs) :

$$\vec{M}(P) = \vec{M}(O) + \vec{OP} \wedge \vec{R}$$

**IsoStat** (équilibre statique d'un solide) :

$$\sum \vec{R} = \vec{0} \qquad \sum \vec{M}(O) = \vec{0} \qquad \text{(3 + 3 = 6 équations scalaires en 3D)}$$

| Symbole | Signification | Remarque |
|---|---|---|
| $\vec{R}$ | résultante : somme des forces | $\vec{R} = \sum \vec{F}_i$ |
| $\vec{M}(O)$ | moment en O : tendance à tourner | **dépend du point choisi** |
| $\wedge$ | produit vectoriel | $\vec{a} \wedge \vec{b}$ perpendiculaire aux deux |
| IsoStat | équilibre : rien ne se déplace ni ne tourne | se ramène à un système linéaire (F212) |

Le changement de point explique la physique du levier : déplacer le point de calcul le long de $\vec{R}$ ($\vec{OP}$ colinéaire à $\vec{R}$) ne change rien ($\vec{R} \wedge \vec{R} = \vec{0}$) ; s'en éloigner change le moment — une petite force loin du pivot tourne autant qu'une grande force près.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Produit scalaire et<br/>projections (1ère)"] --> Q["Espace : plans et<br/>appuis (Tle)"] --> R["Matrices et systèmes<br/>linéaires (Tle-F212)"] --> N["Torseurs et statique"] --> E1["Dynamique du solide,<br/>RDM (BUT)"]
    N --> E2["Mise en position et<br/>dimensionnement d'outillages"]
```

C'est **l'aboutissement du fil rouge 2** : les vecteurs du collège portent désormais des efforts mécaniques, le produit scalaire sépare effort normal et tangentiel sur les appuis, l'équation de plan décrit les surfaces de mise en position, et la résolution des IsoStat est un système linéaire (fiche F212). Les 6 équations d'équilibre se résolvent exactement comme l'exercice de matrices de Tle.

# Exemple travaillé

Une plaque horizontale est tenue par deux appuis : $A(0 \,; 0 \,; 0)$ et $B(0{,}8 \,; 0 \,; 0)$ (m), exerçant des réactions verticales $R_A$ et $R_B$. Une charge $\vec{F}(0 \,; 0 \,; -900)$ N s'applique en $C(0{,}3 \,; 0 \,; 0)$.

1. **IsoStat résultante** (z) : $R_A + R_B - 900 = 0$.
2. **IsoStat moment** en A (axe y) : $-0{,}8\,R_B + 0{,}3 \times 900 = 0$ (le bras de levier de B est 0,8 m, celui de F est 0,3 m).
3. **Résolution** : $R_B = \dfrac{270}{0{,}8} = 337{,}5$ N ; $R_A = 900 - 337{,}5 = 562{,}5$ N.
4. **Lecture** : l'appui le plus proche de la charge porte le plus — la logique du levier, écrite en torseurs.

# Pièges classiques

> **Piège classique** : additionner des moments en des points différents. $\vec{M}(O)$ et $\vec{M}(P)$ ne s'additionnent qu'après **changement de point** ($\vec{M}(P) = \vec{M}(O) + \vec{OP} \wedge \vec{R}$). Sommer directement les moments de deux torseurs calculés en deux points est faux.

> **Piège n°2** : oublier que le moment **dépend du point** alors que la résultante n'en dépend pas. $\vec{R}$ est un invariant du torseur ; le moment non. D'où la notation $\begin{Bmatrix} \vec{R} \\ \vec{M}(O) \end{Bmatrix}$ : le point fait partie de la définition.

> **Piège n°3** : négliger les moments des forces "évidentes". Chaque force compte dans les **deux** IsoStat, avec son bras de levier. Une force dont la ligne d'action passe par O a un moment nul en O — mais pas ailleurs : choisir le point de calcul pour annuler un maximum d'inconnues est la technique de base.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Couple et produit vectoriel

Une clé de longueur 0,25 m reçoit $\vec{F}(0 \,; -80 \,; 0)$ N à son extrémité $\vec{r}(0{,}25 \,; 0 \,; 0)$ depuis le centre de la vis. Calculer le moment en la vis. Qu'obtient-on si la force est appliquée au même point mais selon $\vec{F}(0 \,; 0 \,; -80)$ N ?

**Solution**

- $\vec{M} = \vec{r} \wedge \vec{F} = (0 \,; 0 \,; 0{,}25 \times (-80)) = (0 \,; 0 \,; -20)$ N·m : un couple de 20 N·m autour de l'axe Z (axe de la vis) — la clé serre.
- Avec $\vec{F}(0 \,; 0 \,; -80)$ : $\vec{M} = \vec{r} \wedge \vec{F} = (0 \times (-80) - 0 \times 0 \,; 0 \times 0 - 0{,}25 \times (-80) \,; 0) = (0 \,; 20 \,; 0)$ N·m : le moment est **perpendiculaire à l'axe de la vis** — la clé plie la vis au lieu de la serrer. Le produit vectoriel encode la "bonne direction" de l'effort.

## Exercice 2 — Bridage d'une pièce en usinage (exercice pivot : mise en position)

**Énoncé.** Une pièce est maintenue par deux brides verticales en A(0 ; 0) et B(0,5 ; 0) (m, en repère de la table), exerçant chacune un serrage vertical descendant de 400 N. L'effort d'usinage est $\vec{F}_u = (200 \,; 0 \,; -150)$ N appliqué en C(0,2 ; 0 ; 0).

1. Vérifier l'équilibre vertical (IsoStat résultante z).
2. La pièce peut-elle basculer autour de B (IsoStat moment z, en B) ? Calculer le moment de basculement dû à $\vec{F}_u$ et le moment de maintien des brides.
3. Conclure sur le serrage minimal.

**Solution**

1. Vertical z : $-400 - 400 - 150 + R_{\text{table}} = 0 \Rightarrow R_{\text{table}} = 950$ N : l'équilibre vertical est assuré par la table.
2. Basculement autour de B (axe z) : la force horizontale $\vec{F}_u$ (composante x = 200 N, bras de levier 0,5 m depuis B) crée un moment de basculement $200 \times 0{,}5 = 100$ N·m (autour de z). Les brides, verticales en A et B sur la ligne z de B, ont un **bras de levier nul** pour ce basculement : elles ne peuvent **pas** retenir ce moment à elles seules.
3. Il faut soit une **butée latérale** (appui contre lequel la composante 200 N pousse, créant un moment opposé), soit déplacer une bride hors de l'axe B. **Conclusion type d'étude de bridage : vérifier chaque IsoStat séparément — un serrage fort ne compense pas un mauvais plan d'appui.**

# Ce qu'il faut retenir

- Torseur = résultante $\vec{R}$ + moment $\vec{M}(O)$ : pousser et tourner en un objet.
- $\vec{M}(P) = \vec{M}(O) + \vec{OP} \wedge \vec{R}$ : le changement de point est la règle du levier.
- IsoStat : $\sum\vec{R} = \vec{0}$ et $\sum\vec{M} = \vec{0}$ — 6 équations, résolues comme un système linéaire (F212).
- Image mentale : la flèche glissante (pousser) et la flèche tournante (faire tourner).
- En GMP : statique, mise en position, bridage, dimensionnement — le langage officiel de la mécanique du BUT.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Décrire une action mécanique | $\mathcal{T} = \begin{Bmatrix}\vec{R} \\ \vec{M}(O)\end{Bmatrix}$ | La formule |
| Calculer un moment de force | $\vec{M} = \vec{r} \wedge \vec{F}$ (bras de levier) | Exercice 1 |
| Déplacer le point de calcul | $\vec{M}(P) = \vec{M}(O) + \vec{OP} \wedge \vec{R}$ | La formule |
| Vérifier un équilibre | IsoStat : $\sum\vec{R} = \vec{0}$, $\sum\vec{M} = \vec{0}$ | Exemple travaillé |
| Étudier un bridage | IsoStat moment par axe, bras de levier des brides | Exercice 2 |

# Ressources et liens

- [YouTube — torseurs et statique du solide](https://www.youtube.com/results?search_query=torseur+statique+du+solide+cours)
- [YouTube — PFS et IsoStat](https://www.youtube.com/results?search_query=principe+fondamental+de+la+statique+isostatique+torseurs)
- [Revise ton BUT — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
