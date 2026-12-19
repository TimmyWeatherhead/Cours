---
id: Timmy-TEC-3EM-CENE-001
titre: La chaîne d'énergie — alimenter, distribuer, convertir, transmettre
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, chaîne d'énergie, travail, puissance, rendement, palettiseur]
ordre: 2
resume: Tout objet technique fait passer l'énergie par quatre fonctions — alimenter, distribuer, convertir, transmettre. On y calcule le travail W = F × d, la puissance P = W/t = F × v et le rendement η, en unités SI (J, W, V, A, Pa). Fil rouge : le convoyeur et les ventouses de la cellule de palettisation.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [l'objet technique et le besoin](01-objet-technique-besoin-bete-a-cornes.md) · **Sert à** : [l'énergie : sources, conversions, rendement](06-energie-sources-conversions-rendement.md) · [programmation et robotique](09-programmation-robotique.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · fonctions, solutions et constituants de la chaîne d'énergie

# Ce que la notion représente

## Quatre fonctions pour faire passer l'énergie

La **chaîne d'énergie** d'un objet décrit le trajet de l'énergie, de la source jusqu'à l'action sur la matière. Elle comporte quatre fonctions, toujours dans le même ordre :

1. **ALIMENTER** : apporter l'énergie (le réseau électrique $230\,V$, l'air comprimé à $6\,bar$).
2. **DISTRIBUER** : doser et acheminer l'énergie (variateur de vitesse, distributeur pneumatique).
3. **CONVERTIR** : transformer l'énergie en mouvement (moteur électrique, vérin, ventouse).
4. **TRANSMETTRE** : conduire le mouvement jusqu'à la matière (poulie-courroie, bras du robot).

![La chaîne d'énergie de la cellule : ALIMENTER (230 V~, air 6 bar), DISTRIBUER (variateur, distributeurs), CONVERTIR (moteur, vérins, ventouses), TRANSMETTRE (poulie, bras), jusqu'aux cartons de 12 kg déplacés avec W = 72 J par carton](img/02-chaine-energie.svg)

::: facile
L'énergie fait un trajet en quatre étapes.
Alimenter : on branche la source.
Distribuer : on dose.
Convertir : on transforme en mouvement.
Transmettre : le mouvement arrive sur la matière.
:::

## Travail, puissance, rendement

Quand le tapis exerce une force $F$ sur un carton qui avance de $d$, il fournit un **travail** :

$$W = F \times d$$

Plus ce travail est fait vite, plus la **puissance** est grande :

$$P = \frac{W}{t} = F \times v$$

car $d = v \times t$. Aucune conversion n'est parfaite : le **rendement** compare l'utile à l'absorbé :

$$\eta = \frac{P_{utile}}{P_{absorbée}} \leq 1$$

::: facile
Travail W = F × d, en joules (N·m).
Puissance P = W/t = F × v, en watts (J/s).
Rendement η = utile / absorbé, sans unité, ≤ 1.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité SI |
|---|---|---|---|
| Travail (énergie mécanique) | $W$ | $W = F \times d$ | joule (J) = N·m |
| Puissance | $P$ | $P = \dfrac{W}{t} = F \times v$ | watt (W) = J/s |
| Rendement | $\eta$ | $\eta = \dfrac{P_{utile}}{P_{absorbée}}$ | sans unité |
| Pertes | $P_{pertes}$ | $P_{pertes} = P_{absorbée} - P_{utile}$ | W |
| Intensité (récepteur purement résistif) | $I$ | $I = \dfrac{P}{U}$ | ampère (A) |
| Force de préhension d'une ventouse | $F_v$ | $F_v = \Delta p \times S$ | N (Pa × m²) |
| Poids | $P_g$ | $P_g = m \times g$ avec $g = 9{,}81\,m/s^{2}$ | N |

## Le regard du Système international

- $1\,J = 1\,N·m = 1\,kg·m^{2}/s^{2}$ et $1\,W = 1\,J/s$ : le travail et la puissance sont des unités dérivées du SI (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Le bar n'est pas une unité SI : $1\,bar = 10^5\,Pa$. On convertit avant le calcul : $0{,}6\,bar = 60\,000\,Pa$. Le cm² non plus : $1\,cm^2 = 10^{-4}\,m^2$, donc $20\,cm^2 = 0{,}002\,m^2$ (conversions par puissances de 10 et préfixes : [chapitre maths 3](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md)).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $W = F d$ | N × m | J ✓ |
| $P = F v$ | N × m/s = J/s | W ✓ |
| $I = P/U$ | W / V = (J/s)/(J/C) = C/s | A ✓ |
| $F_v = \Delta p \, S$ | Pa × m² = N/m² × m² | N ✓ |
| $P_g = m g$ | kg × m/s² | N ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Besoin + CdCF<br/>(chapitre 1)"] --> B["Chaîne d'énergie<br/>W, P, η"]
    B --> C["Bilan énergétique<br/>sources, conversions, pertes (ch. 6)"]
    B --> D["Actionneurs pilotés<br/>par la chaîne d'information (ch. 3, 9)"]
```

La chaîne d'énergie est la partie « muscle » de la cellule de palettisation ; la chaîne d'information (chapitre 3) est sa partie « cerveau », qui envoie les ordres à la fonction DISTRIBUER.

# Exemple travaillé

**Quelle puissance électrique le moteur du tapis absorbe-t-il ?** Le tapis exerce $F = 120\,N$ sur un carton, avance à $v = 0{,}30\,m/s$, le carton est déplacé de $d = 0{,}60\,m$. Le moteur a un rendement $\eta = 0{,}75$ et est alimenté sous $U = 230\,V$. Calculer le travail fourni par carton, la puissance mécanique, la puissance absorbée, les pertes et l'intensité du courant.

**Étape 1, durée du déplacement.** $t = d/v$ :

$$t = \frac{0{,}60}{0{,}30} = 2{,}0\,s$$

**Étape 2, travail fourni.** On multiplie la force par le déplacement :

$$W = F \times d = 120 \times 0{,}60 = 72\,J$$

Contrôle par l'autre chemin : $W = P \times t = (F \times v) \times t = 36 \times 2{,}0 = 72\,J$ ✓.

**Étape 3, puissance mécanique.** $P = F \times v$ :

$$P_{utile} = 120 \times 0{,}30 = 36\,W$$

**Étape 4, puissance absorbée et pertes.** On inverse le rendement, $\eta = P_{utile}/P_{absorbée}$ :

$$P_{absorbée} = \frac{P_{utile}}{\eta} = \frac{36}{0{,}75} = 48\,W \qquad P_{pertes} = 48 - 36 = 12\,W$$

**Étape 5, intensité.** Pour un récepteur sous tension $U$ consommant $P$ : $I = P/U$ :

$$I = \frac{48}{230} = 0{,}2087\,A \approx 0{,}21\,A \text{ (valeur approchée)}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
F, v, d, eta, U = 120, 0.30, 0.60, 0.75, 230
t = d / v
W = F * d
P_meca = F * v
P_abs = P_meca / eta
I = P_abs / U
print("t =", fr(t, 1), "s ; W = F x d =", fr(W, 0), "J ; controle W = P x t =", fr(P_meca * t, 0), "J")
print("P meca = F x v =", fr(P_meca, 0), "W ; P abs = P/eta =", fr(P_abs, 0), "W ; pertes =", fr(P_abs - P_meca, 0), "W")
print("I = P abs / U =", fr(I, 4), "A (valeur approchée :", fr(I, 2), "A)")
```

![Bilan de puissance : 48 W absorbés se répartissent en 12 W de pertes et 36 W utiles (rendement 0,75 ; contrôle 48 = 36 + 12)](img/02-bilan-puissance.svg)

![La droite W = F × d (F = 120 N) : le point (0,6 m ; 72 J) correspond au déplacement d'un carton](img/02-graphe-travail.svg)

**Sur le graphe.**

- **Droite.** $W = F \times d = 120 \times d$ : une droite passant par l'origine, de pente $120\,J/m$.
- **Lecture.** Au déplacement $d = 0{,}6\,m$, on lit $W = 72\,J$ : c'est le travail fourni par carton.
- **Interprétation.** La pente, c'est la force : plus elle est raide, plus il faut d'énergie par mètre parcouru.

# Pièges classiques

> **Piège 1 — Confondre travail et puissance.** $W$ se mesure en joules (une quantité d'énergie), $P$ en watts (un débit d'énergie). « Le moteur fait 36 J » est faux ; il développe $36\,W$. **Détection** : vérifier l'unité avant de conclure.

> **Piège 2 — Oublier de convertir le bar et le cm².** Avec $\Delta p = 0{,}6$ (bar) et $S = 20$ (cm²), le calcul $F = 0{,}6 \times 20 = 12$ est faux : il faut $60\,000\,Pa \times 0{,}002\,m^2 = 120\,N$. **Détection** : convertir d'abord, calculer ensuite.

> **Piège 3 — Inverser le rendement.** $\eta = P_{utile}/P_{absorbée}$, donc $P_{absorbée} = P_{utile}/\eta$ et non $P_{utile} \times \eta$. Avec $\eta = 0{,}75$, $36 \times 0{,}75 = 27\,W$ serait faux (c'est $48\,W$). **Détection** : le rendement est toujours $\leq 1$, donc l'absorbé est toujours $\geq$ l'utile.

> **Piège 4 — Mélanger m/s et km/h.** $v = 0{,}30\,m/s$ vaut $1{,}08\,km/h$ ; dans $P = F \times v$, il faut des m/s. **Détection** : le SI demande m/s.

> **Piège 5 — Oublier g dans le poids.** La masse $12\,kg$ n'est pas une force : le poids est $P_g = m \times g = 12 \times 9{,}81 = 117{,}72\,N$ (proportionnel à la masse, coefficient g : [proportionnalité, maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md)). **Détection** : kg est une masse, N est une force.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Travail d'une poussée

On pousse un carton avec une force $F = 150\,N$ sur $d = 0{,}50\,m$. Calculer le travail $W$ en joules.

**Solution.** $W = F \times d = 150 \times 0{,}50 = 75\,J$. Unités : N × m = J ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
F, d = 150, 0.50
print("W = F x d =", fr(F * d, 0), "J")
```

::: demonstration
**Données.** Une force $F$ (N) et un déplacement $d$ (m) dans la direction de la force.
**On cherche.** Le travail $W$.
**Raisonnement.** Définition du travail d'une force constante colinéaire au déplacement : $W = F \, d$.
**Conclusion.** $W = F d$ (J). Analyse d'unités : N × m = kg·m/s² × m = kg·m²/s² = J ✓.
:::

## Exercice 2 (×2) — Puissance, deux chemins

Le travail de l'exercice 1 ($W = 75\,J$) est fourni en $t = 2{,}5\,s$. Calculer la puissance par $P = W/t$, puis vérifier par $P = F \times v$ avec $v = 0{,}20\,m/s$.

**Solution.** Chemin 1 : $P = W/t = 75/2{,}5 = 30\,W$. Chemin 2 : $P = F \times v = 150 \times 0{,}20 = 30\,W$ ✓. Les deux chemins coïncident car $d = v \times t$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
W, t, F, v = 75, 2.5, 150, 0.20
print("P = W/t =", fr(W / t, 0), "W ; chemin 2 : P = F x v =", fr(F * v, 0), "W")
```

::: demonstration
**Données.** $W$, $t$, $F$, $v$ avec $d = v t$.
**On cherche.** $P$.
**Raisonnement.** $P = W/t = F d / t = F (v t)/t = F v$.
**Conclusion.** $P = W/t = F v$ (W). Analyse d'unités : J/s = W ; N × m/s = W ✓.
:::

## Exercice 3 (×2) — Rendement d'un moteur

Un moteur fournit $P_{utile} = 36\,W$ avec un rendement $\eta = 0{,}75$. Calculer la puissance absorbée et les pertes.

**Solution.** $\eta = P_{utile}/P_{absorbée}$ donc $P_{absorbée} = P_{utile}/\eta = 36/0{,}75 = 48\,W$. Pertes : $P_{pertes} = 48 - 36 = 12\,W$. Contrôle : $\eta = 36/48 = 0{,}75$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
P_u, eta = 36, 0.75
P_a = P_u / eta
print("P abs = P utile / eta =", fr(P_a, 0), "W ; pertes =", fr(P_a - P_u, 0), "W")
```

::: demonstration
**Données.** $P_{utile}$, $\eta \leq 1$.
**On cherche.** $P_{absorbée}$ et $P_{pertes}$.
**Raisonnement.** $\eta = P_{utile}/P_{absorbée} \Rightarrow P_{absorbée} = P_{utile}/\eta$ ; conservation de l'énergie : $P_{absorbée} = P_{utile} + P_{pertes}$.
**Conclusion.** $P_{absorbée} = P_{utile}/\eta$ et $P_{pertes} = P_{utile}(1/\eta - 1)$. Analyse d'unités : W/W = sans unité ✓.
:::

## Exercice 4 (×3) — Une ventouse tient-elle le carton ?

Une ventouse a une section $S = 20\,cm^2$ et règne une dépression $\Delta p = 0{,}6\,bar$. Le carton a une masse $m = 12\,kg$. Calculer la force de préhension d'une ventouse, le poids du carton, et dire combien de ventouses il faut (coefficient de sécurité visé : au moins 2).

**Solution.** Conversions SI d'abord : $\Delta p = 0{,}6\,bar = 60\,000\,Pa$ ; $S = 20\,cm^2 = 0{,}002\,m^2$. Force d'une ventouse :

$$F_v = \Delta p \times S = 60\,000 \times 0{,}002 = 120\,N$$

Poids du carton : $P_g = m \times g = 12 \times 9{,}81 = 117{,}72\,N$. Une ventouse donne un coefficient $120/117{,}72 \approx 1{,}02 < 2$ : insuffisant. Avec deux ventouses : $F = 240\,N$, coefficient $240/117{,}72 \approx 2{,}04 \geq 2$ ✓. **Décision** : deux ventouses.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
dp_bar, S_cm2, m, g = 0.6, 20, 12, 9.81
dp = dp_bar * 1e5
S = S_cm2 * 1e-4
F_v = dp * S
P_g = m * g
print("dp =", fr(dp, 0), "Pa ; S =", fr(S, 3), "m2 ; F ventouse = dp x S =", fr(F_v, 0), "N")
print("poids du carton P_g = m x g =", fr(P_g, 2), "N ; 2 ventouses :", fr(2 * F_v, 0), "N ; coef =", fr(2 * F_v / P_g, 2))
```

::: demonstration
**Données.** $\Delta p$ (Pa), $S$ (m²), $m$ (kg), $g$ (m/s²).
**On cherche.** $F_v$, $P$, le nombre de ventouses $n$.
**Raisonnement.** $F_v = \Delta p \, S$ ; $P_g = m g$ ; condition $n \, F_v \geq 2 P_g$.
**Conclusion.** $n \geq \dfrac{2 m g}{\Delta p \, S}$. Analyse d'unités : Pa × m² = N ; kg × m/s² = N ✓.
:::

## Exercice 5 (×3) — Intensité du courant

Calculer l'intensité $I = P/U$ pour un récepteur de $48\,W$ sous $230\,V$, puis pour un récepteur de $1150\,W$ sous $230\,V$. Arrondir à $2$ décimales en annonçant « valeur approchée ».

**Solution.** $I_1 = 48/230 = 0{,}2087\,A \approx 0{,}21\,A$ (valeur approchée) ; $I_2 = 1150/230 = 5\,A$ exactement.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
for P, U in ((48, 230), (1150, 230)):
    print("P =", P, "W sous U =", U, "V : I = P/U =", fr(P / U, 4), "A (approche", fr(P / U, 2), "A)")
```

::: demonstration
**Données.** Puissance $P$ (W), tension $U$ (V).
**On cherche.** $I$.
**Raisonnement.** Pour un récepteur résistif, $P = U \, I$, donc $I = P/U$.
**Conclusion.** $I = P/U$ (A). Analyse d'unités : W/V = (J/s)/(J/C) = C/s = A ✓.
:::

## Exercice 6 (×4) — Pivot SI : tout convertir avant de calculer

Reprendre la ventouse de l'exercice 4 en partant des unités usuelles ($0{,}6\,bar$, $20\,cm^2$) et montrer, par le tableau d'homogénéité, que $F_v$ s'exprime bien en newtons. Vérifier aussi que le travail $W = 72\,J$ de l'exemple travaillé est bien homogène à des N·m.

**Solution.** Conversions : $1\,bar = 10^5\,Pa$ donc $\Delta p = 60\,000\,Pa$ ; $1\,cm^2 = 10^{-4}\,m^2$ donc $S = 0{,}002\,m^2$. Alors $F_v = 60\,000 \times 0{,}002 = 120\,N$ ; homogénéité : Pa × m² = (N/m²) × m² = N ✓. Travail : $W = F d = 120\,N \times 0{,}60\,m = 72\,N·m = 72\,J$ car $1\,J = 1\,N·m$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
F, d, U = 120, 0.60, 230
print("W =", fr(F * d, 0), "J =", fr(F * d, 0), "N.m (homogene : 1 J = 1 N.m)")
print("0,6 bar =", fr(0.6 * 1e5, 0), "Pa ; 20 cm2 =", fr(20 * 1e-4, 4), "m2 ; F =", fr(0.6 * 1e5 * 20 * 1e-4, 0), "N")
```

::: demonstration
**Données.** $\Delta p$ en bar, $S$ en cm², $F$ en N, $d$ en m.
**On cherche.** $F_v$ en N, $W$ en J, par les unités.
**Raisonnement.** $1\,bar = 10^5\,Pa$ ; $1\,cm^2 = 10^{-4}\,m^2$ ; $1\,J = 1\,N·m$.
**Conclusion.** $F_v = \Delta p_{bar} \times 10^5 \times S_{cm^2} \times 10^{-4}$ N et $W = F d$ J. Analyse d'unités : le produit des conversions ramène exactement aux unités SI.
:::

## Exercice 7 (×5) — Généralisation littérale

Un tapis exerce une force $F$ à la vitesse $v$, le moteur a un rendement $\eta$, l'alimentation est $U$. Donner littéralement : la puissance mécanique $P_{utile}$, la puissance absorbée $P_{absorbée}$, les pertes, l'intensité $I$, et le travail $W$ fourni pendant une durée $t$. Application : retrouver l'exemple travaillé.

**Solution.** $P_{utile} = F v$ ; $P_{absorbée} = F v / \eta$ ; $P_{pertes} = F v (1/\eta - 1)$ ; $I = F v / (\eta U)$ ; $W = F v t$. Application : $F = 120\,N$, $v = 0{,}30\,m/s$, $\eta = 0{,}75$, $U = 230\,V$, $t = 2{,}0\,s$ → $P_{utile} = 36\,W$, $P_{absorbée} = 48\,W$, $I \approx 0{,}21\,A$, $W = 72\,J$ : on retrouve l'exemple. **Ouverture** : sur une journée, cette puissance devient une énergie en kWh — chapitre 6.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def P_abs(F, v, eta):
    return F * v / eta
print("P meca = F x v ; P abs = F v / eta ; pour F = 120 N, v = 0,30 m/s, eta = 0,75 :", fr(P_abs(120, 0.30, 0.75), 0), "W")
```

::: demonstration
**Données.** $F$, $v$, $\eta$, $U$, $t$.
**On cherche.** $P_{utile}$, $P_{absorbée}$, $P_{pertes}$, $I$, $W$.
**Raisonnement.** $P_{utile} = F v$ ; $\eta = P_{utile}/P_{absorbée}$ ; $P = U I$ ; $W = P t$.
**Conclusion.** $P_{absorbée} = Fv/\eta$, $P_{pertes} = Fv(1-\eta)/\eta$, $I = Fv/(\eta U)$, $W = F v t$. Analyse d'unités : N·m/s = W ; W/V = A ; W·s = J ✓.
:::

# Ce qu'il faut retenir

- La chaîne d'énergie : **alimenter → distribuer → convertir → transmettre**.
- $W = F \times d$ (J) ; $P = W/t = F \times v$ (W) ; $\eta = P_{utile}/P_{absorbée} \leq 1$ ; $I = P/U$ (A) ; $F_v = \Delta p \times S$ (N) ; $P_g = m g$ (N).
- Convertir dans le SI **avant** : $1\,bar = 10^5\,Pa$, $1\,cm^2 = 10^{-4}\,m^2$, $1\,J = 1\,N·m$, $1\,W = 1\,J/s$.
- Deux chemins de calcul (ex. $W = F d$ et $W = P t$) doivent coïncider : c'est le contrôle.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Travail d'une force | $W = F d$ | J | Exemple travaillé |
| Puissance mécanique | $P = F v = W/t$ | W | Exemple, ex. 2 |
| Puissance absorbée | $P_{abs} = P_{utile}/\eta$ | W | Ex. 3 |
| Intensité | $I = P/U$ | A | Ex. 5 |
| Force d'une ventouse | $F_v = \Delta p \, S$ (SI d'abord) | N | Ex. 4, 6 |
| Poids | $P_g = m g$ | N | Ex. 4 |
| Bilan | $P_{abs} = P_{utile} + P_{pertes}$ | W | Exemple |

# Ressources et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Unités dérivées du SI : J, W, Pa, V, A (BIPM)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Cours de technologie — chaîne d'énergie (recherche YouTube)](https://www.youtube.com/results?search_query=technologie+3eme+cha%C3%AEne+d%27%C3%A9nergie+travail+puissance)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
