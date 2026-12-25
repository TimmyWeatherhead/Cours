---
id: Timmy-PHY-2DE-SCON-001
titre: Solutions aqueuses et concentration molaire C = n/V, dilution
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, physique-chimie, solution aqueuse, dissolution, concentration molaire, concentration massique, dilution, fiole jaugée]
ordre: 3
resume: Dissoudre un soluté dans l'eau donne une solution aqueuse. Sa concentration molaire C = n/V (mol/L) dit combien de moles de soluté dissous contient un litre de solution ; la concentration massique Cm = m/V (g/L) vaut Cm = C×M. Préparer une solution, c'est peser m = C×V×M ; diluer, c'est ajouter du solvant en conservant n : C_mère×V_mère = C_fille×V_fille.
---

> **Fil rouge 2 (grandeurs & mesures SI) et 1 (proportionnalité)** · **Vient de** : [molécules et quantité de matière n = m/M](02-molecules-quantite-matiere.md) · [équations : remonter une formule](../../college/mathematiques-3eme/06-equations-calcul-litteral.md) (3e maths) · **Sert à** : [l'équation bilan et l'avancement](04-reaction-chimique-equation-bilan.md) · [avancement, réactif limitant](05-avancement-reactif-limitant-rendement.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · partie « Constitution et transformations de la matière » : solvant, soluté, concentration en masse, préparation d'une solution par dissolution ou par dilution

> **Au-delà du programme** · la concentration en quantité de matière $C = n/V$, en mol/L, est au programme de première. La seconde demande la concentration en masse, en g/L.

**À la fin de ce cours, vous saurez :**

- calculer une concentration en masse et en quantité de matière (exercices 1 et 2) ;
- lire la masse à peser sur un graphique (exercice 3) ;
- préparer une solution par dilution (exercice 4) ;
- convertir une concentration (exercice 5) ;
- choisir la bonne relation dans un tableau (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Dissoudre : soluté, solvant, solution

Quand on verse du sulfate de cuivre (solide bleu) dans l'eau, il se **dissout** : on obtient une **solution aqueuse** limpide et bleue. L'eau est le **solvant**, le sulfate de cuivre le **soluté**, le mélange homogène est la **solution**. Au niveau microscopique (chapitres 1-2), les entités de soluté se dispersent parmi les molécules d'eau.

::: facile
Dissoudre = disperser un soluté dans un solvant.
Eau = solvant le plus courant (solution aqueuse).
La solution est homogène : elle a le même aspect partout.
On caractérise la solution par sa concentration.
:::

## Deux façons de dire « combien il y a dedans »

- La **concentration massique** $C_m$ (en g/L) : masse de soluté dissous par litre de solution, $C_m = m/V$.
- La **concentration molaire** $C$ (en mol/L) : quantité de matière de soluté dissous par litre de solution, $C = n/V$.

Elles sont liées par la masse molaire $M$ du soluté : comme $n = m/M$, on a $C = n/V = m/(M \, V)$, donc :

$$C_m = C \times M \qquad \text{et} \qquad C = \frac{C_m}{M}$$

::: facile
On peut compter en grammes par litre.
C'est la concentration en masse.
On peut compter en moles par litre.
C'est la concentration molaire.
La masse molaire M relie les deux.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité usuelle |
|---|---|---|---|
| Concentration molaire | $C$ | $C = \dfrac{n}{V}$ | mol/L (SI : mol/m³) |
| Concentration massique | $C_m$ | $C_m = \dfrac{m}{V} = C \, M$ | g/L (SI : kg/m³) |
| Masse à peser pour préparer | $m$ | $m = C \times V \times M$ | g |
| Dilution | — | $C_{mère} \, V_{mère} = C_{fille} \, V_{fille}$ | — |

## Le regard du Système international

- Le litre **n'est pas une unité SI** : $1\,L = 10^{-3}\,m^3$. Donc $1\,mol/L = 10^3\,mol/m^3$ : **1 mol/L = 1000 mol/m³** (SI). On convertit avant le calcul.
- Par contre $1\,g/L = 1\,kg/m^3$ : la concentration massique a la même valeur numérique en g/L et en kg/m³.
- Conversions usuelles : $200\,mL = 0{,}200\,L = 2{,}0 \times 10^{-4}\,m^3$ ; $10\,mL = 0{,}010\,L$.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Vérification d'homogénéité | Résultat |
|---|---|---|
| $C = n/V$ | mol / L | mol/L ✓ (SI : mol/m³) |
| $C_m = m/V$ | g / L | g/L ✓ (= kg/m³) |
| $C_m = C \, M$ | (mol/L) × (g/mol) | g/L ✓ |
| $m = C \, V \, M$ | (mol/L) × L × (g/mol) | g ✓ |
| $C_{mère} V_{mère} = C_f V_f$ | (mol/L) × L = mol des deux côtés | mol ✓ (n conservée) |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2 · n = m/M, la mole"] --> B["3 · Solutions<br/>C = n/V, Cm = m/V"]
    E["Équations 3e maths<br/>(remonter une formule)"] --> B
    B --> C["4-5 · Réactions en solution<br/>n initial = C×V, avancement x"]
    B --> D["Dilution<br/>n est conservée"]
```

Le chapitre 2 comptait les entités (n en mol) ; ce chapitre les met en solution : diviser n par le volume V donne la concentration C.

C'est encore une proportionnalité (fil 1) : à V fixé, n et m sont proportionnelles à C. La dilution repose sur la conservation de n, et remonter $V_{mère} = C_f V_f / C_{mère}$ se fait exactement comme [remonter une formule en maths de 3e](../../college/mathematiques-3eme/06-equations-calcul-litteral.md).

# Exemple travaillé

**Préparer 200 mL d'une solution de sulfate de cuivre CuSO₄ à $C = 0{,}050\,mol/L$.** On donne $M(CuSO_4) = 159{,}61\,g/mol$. Quelle masse de poudre faut-il peser ?

**Étape 1, convertir le volume.** $200\,mL = 0{,}200\,L = 2{,}0 \times 10^{-4}\,m^3$ (conversion avant le calcul).

**Étape 2, la quantité de matière visée.** $n = C \times V = 0{,}050 \times 0{,}200 = 0{,}0100\,mol$.

**Étape 3, la masse à peser.** $m = n \times M = 0{,}0100 \times 159{,}61 = 1{,}5961\,g$.

**Étape 4, contrôle par un deuxième chemin.** Concentration massique visée : $C_m = C \times M = 0{,}050 \times 159{,}61 = 7{,}9805\,g/L$. Alors $m = C_m \times V = 7{,}9805 \times 0{,}200 = 1{,}5961\,g$ ✓ (les deux chemins coïncident, car $C \, V \, M = (C \, M) \, V$).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
M = 63.55 + 32.06 + 4 * 16.00     # CuSO4, g/mol
C, V = 0.050, 0.200              # mol/L, L (200 mL convertis AVANT)
n = C * V
m = n * M
Cm = C * M
print("M(CuSO4) =", fr(M, 2), "g/mol")
print("n = C.V =", fr(n, 4), "mol")
print("m = n.M =", fr(m, 4), "g")
print("chemin 2 : Cm = C.M =", fr(Cm, 4), "g/L ; m = Cm.V =", fr(Cm * V, 4),
      "g")
```

![Préparation en 3 étapes : peser 1,5961 g de CuSO₄, dissoudre, compléter la fiole jaugée de 200 mL au trait de jauge ; C = 0,050 mol/L, Cm = 7,9805 g/L](img/03-prepa-solution.svg)

![Droite m = C·M·V à C fixée (pente 7,9805 g/L) : 0,10 L → 0,7981 g ; 0,20 L → 1,5961 g](img/03-droite-m-v.svg)

**Sur le graphe.**

- **Droite.** À $C$ fixée, la masse à peser est proportionnelle au volume : droite de pente $C \times M = 7{,}9805\,g/L$.
- **Lecture.** Le point $V = 0{,}200\,L$ se lit à $m = 1{,}5961\,g$ — c'est l'étape 3 relue sur le dessin.
- **Interprétation.** Pour 100 mL, il faudrait deux fois moins : $0{,}7981\,g$.

**Étape 5, la verrerie.** On pèse 1,5961 g à la balance. On dissout dans un bécher avec un peu d'eau distillée. On transvase dans une **fiole jaugée de 200 mL**, puis on complète au trait de jauge. La solution est prête.

# Pièges classiques

> **Piège classique** : calculer avec des mL. $C = n/V$ s'utilise avec $V$ en **L** (car C est en mol/L) : 200 mL = 0,200 L. Avec 200 directement, on se trompe d'un facteur 1000. **Détection** : convertir le volume avant le calcul, écrire l'unité.

> **Piège n°2** : confondre C et Cm. $C$ est en mol/L, $C_m$ en g/L. Les relier par $C_m = C \times M$ (et non l'inverse). **Détection** : regarder l'unité demandée dans l'énoncé.

> **Piège n°3** : oublier le facteur 1000 entre mol/L et mol/m³. $1\,mol/L = 10^3\,mol/m^3$ car $1\,L = 10^{-3}\,m^3$. **Détection** : écrire $1\,L = 10^{-3}\,m^3$ avant de convertir.

> **Piège n°4** : inverser mère et fille dans la dilution. La mère est plus concentrée ($C_{mère} > C_f$) et on en prélève peu ($V_{mère} < V_f$) : $V_{mère} = C_f V_f / C_{mère}$. **Détection** : $V_{mère}$ doit être plus petit que $V_f$.

> **Piège n°5** : croire que la dilution ajoute de la matière. On ajoute seulement du solvant : la quantité de matière de soluté est **conservée**, $C_{mère} V_{mère} = C_f V_f$. **Détection** : vérifier l'égalité des deux produits en mol.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Eau sucrée

**Difficulté : 1/5**

On dissout 20 g de glucose (C₆H₁₂O₆, $M = 180{,}156\,g/mol$) pour obtenir 500 mL de solution. Calculer $n$, puis la concentration molaire $C$ et la concentration massique $C_m$ de la solution.

**Solution.** $n = m/M = 20/180{,}156 = 0{,}11101\,mol$. Volume : $500\,mL = 0{,}500\,L$. $C = n/V = 0{,}11101/0{,}500 = 0{,}2220\,mol/L$. $C_m = m/V = 20/0{,}500 = 40{,}0\,g/L$ (et on vérifie $C \times M = 0{,}2220 \times 180{,}156 = 40{,}0\,g/L$ ✓).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
M = 6*12.01 + 12*1.008 + 6*16.00
n = 20.0 / M
print("20 g de sucre dans 500 mL : n =", fr(n, 5), "mol ; C = n/V =",
      fr(n / 0.500, 4), "mol/L ; Cm =", fr(20.0 / 0.500, 1), "g/L")
```

::: demonstration
**Données.** Masse $m$ de soluté de masse molaire $M$, volume $V$ de solution (en L).

**On cherche.** $n$, $C$, $C_m$.

**Raisonnement.** Démonstration directe : $n = m/M$ ; $C = n/V$ ; $C_m = m/V = (n \, M)/V = C \, M$.

**Conclusion.** $C = m/(M \, V)$, $C_m = m/V = C \, M$. Analyse d'unités : g/(g/mol × L) = mol/L ; g/L ✓.
:::

## Exercice 2 — Le sérum physiologique

**Difficulté : 2/5**

Le sérum physiologique contient 9,0 g de chlorure de sodium NaCl ($M = 58{,}44\,g/mol$) par litre de solution. Calculer $n$, $C_m$ puis $C$.

**Solution.** $n = 9{,}0/58{,}44 = 0{,}15400\,mol$ ; $C_m = 9{,}0\,g/L$ ; $C = n/V = 0{,}15400/1{,}0 = 0{,}1540\,mol/L$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
M = 22.99 + 35.45
n = 9.0 / M
print("sérum physiologique : n = 9,0/58,44 =", fr(n, 5),
      "mol ; Cm = 9,0 g/L ; C = n/V =", fr(n / 1.0, 4), "mol/L")
```

::: demonstration
**Données.** Concentration massique $C_m$ d'une solution de soluté de masse molaire $M$.

**On cherche.** $C$.

**Raisonnement.** Démonstration directe : $C_m = m/V$ et $C = n/V = (m/M)/V = C_m / M$.

**Conclusion.** $C = C_m / M$. Analyse d'unités : (g/L) / (g/mol) = mol/L ✓.
:::

## Exercice 3 — Lecture graphique

**Difficulté : 3/5**

Sur le graphe de l'exemple travaillé (droite $m = C \, M \, V$ à $C = 0{,}050\,mol/L$) :

1. Lire la masse à peser pour $V = 0{,}10\,L$.
2. Quelle est la pente de la droite ? Que représente-t-elle ?

**Solution.**

1. Le point $V = 0{,}10\,L$ se lit à $m = 0{,}7981\,g$.
2. Pente $= C \times M = 7{,}9805\,g/L$ : c'est la concentration massique $C_m$ — la masse de soluté par litre de solution.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
M = 159.61
C = 0.050
pente = C * M
for V in (0.10, 0.20):
    print("lecture graphe : V =", fr(V, 2), "L -> m =", fr(pente * V, 4), "g")
print("pente = C.M =", fr(pente, 4), "g/L")
```

::: demonstration
**Données.** Concentration $C$ fixée, masse molaire $M$.

**On cherche.** $m$ en fonction de $V$.

**Raisonnement.** Démonstration directe : $n = C \, V$ puis $m = n \, M = C \, M \, V$ : $m$ est proportionnelle à $V$, de pente $C \, M$.

**Conclusion.** $m = (C \, M) \, V$, pente $= C \, M = C_m$. Analyse d'unités : (mol/L)×(g/mol)×L = g ✓.
:::

## Exercice 4 — Pivot SI inter-matières : préparer une solution diluée

**Difficulté : 4/5**

On dispose d'une solution mère de chlorure de sodium à $C_{mère} = 1{,}0\,mol/L$. On veut préparer $V_f = 250\,mL$ d'une solution fille à $C_f = 0{,}10\,mol/L$. Quel volume $V_{mère}$ de solution mère faut-il prélever à la pipette jaugée ? (Méthode de remontée de formule : [équations, maths 3e](../../college/mathematiques-3eme/06-equations-calcul-litteral.md).)

**Solution.** La dilution conserve la quantité de matière : $C_{mère} \, V_{mère} = C_f \, V_f$. On isole $V_{mère}$ (comme on remontait une formule) :

$$V_{mère} = \frac{C_f \, V_f}{C_{mère}} = \frac{0{,}10 \times 250}{1{,}0} = 25{,}0\,mL$$

Contrôle : $n = C_{mère} V_{mère} = 1{,}0 \times 0{,}0250 = 0{,}0250\,mol$ et $n = C_f V_f = 0{,}10 \times 0{,}250 = 0{,}0250\,mol$ ✓ (mêmes unités des deux côtés : mL, ou L).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Cm_, Cf, Vf = 1.0, 0.10, 250.0     # mol/L, mol/L, mL
Vm = Cf * Vf / Cm_
print("V mère = C_f.V_f / C mère =", fr(Vm, 1), "mL")
print("contrôle n : C mère x V mère =", fr(Cm_ * Vm / 1000, 4),
      "mol = C_f.V_f =", fr(Cf * Vf / 1000, 4), "mol")
```

![Dilution : prélèvement de 10,0 mL de mère à 0,50 mol/L pour 100 mL de fille à 0,050 mol/L ; C mère × V mère = C fille × V fille = 5,0×10⁻³ mol](img/03-dilution.svg)

**Sur le graphe.**

- **Interprétation.** Le schéma illustre le même calcul avec d'autres valeurs : $V_m = C_f V_f / C_m = 0{,}050 \times 100 / 0{,}50 = 10{,}0\,mL$, et la quantité de matière prélevée vaut $n = 0{,}50 \times 0{,}0100 = 5{,}0 \times 10^{-3}\,mol$, exactement celle de la solution fille.

::: demonstration
**Données.** Concentrations $C_{mère}$, $C_f$ et volume fille $V_f$.

**On cherche.** $V_m$.

**Raisonnement.** Démonstration directe : diluer = ajouter du solvant, donc $n$ est conservée : $C_{mère} V_{mère} = C_f V_f$ ; on divise les deux membres par $C_{mère}$ (non nulle) : $V_{mère} = C_f V_f / C_{mère}$.

**Conclusion.** $V_{mère} = \dfrac{C_f \, V_f}{C_{mère}}$ (volumes dans la même unité). Analyse d'unités : (mol/L × L)/(mol/L) = L ✓.
:::

## Exercice 5 — Conversions d'unités de concentration

**Difficulté : 2/5**

1. Convertir $C = 0{,}050\,mol/L$ en mol/m³ (SI).
2. Une solution de glucose contient $2{,}5\,g/L$ ($M = 180{,}156\,g/mol$). Donner $C$ en mol/L puis en mol/m³.

**Solution.**

1. $1\,L = 10^{-3}\,m^3$, donc $1\,mol/L = 10^3\,mol/m^3$ : $C = 0{,}050 \times 1000 = 50{,}0\,mol/m^3$.
2. $C = C_m/M = 2{,}5/180{,}156 = 0{,}01388\,mol/L = 13{,}88\,mol/m^3$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("0,050 mol/L =", fr(0.050 * 1000, 1),
      "mol/m3 (1 L = 10^-3 m3, donc 1 mol/L = 10^3 mol/m3)")
M = 180.156
Cg = 2.5 / M
print("2,5 g/L de glucose : C =", fr(Cg, 5), "mol/L =", fr(Cg * 1000, 2),
      "mol/m3")
```

::: demonstration
**Données.** Une concentration $C$ en mol/L, ou $C_m$ en g/L avec $M$.

**On cherche.** La même grandeur en unités SI.

**Raisonnement.** Démonstration directe : $1\,L = 10^{-3}\,m^3$ donc $1\,mol/L = 10^3\,mol/m^3$ ; et $C = C_m / M$.

**Conclusion.** $C_{SI} = 1000 \, C_{mol/L}$ ; $C = C_m/M$. Analyse d'unités : mol/L × L/m³ = mol/m³ ✓.
:::

## Exercice 6 — Tableau récapitulatif

**Difficulté : 3/5**

Compléter le tableau (n, C, Cm) pour les trois solutions :

| Solution | $n$ (mol) | $C$ (mol/L) | $C_m$ (g/L) |
|---|---|---|---|
| CuSO₄ : préparation de l'exemple (200 mL à 0,050 mol/L) | ? | 0,050 | ? |
| Sérum physiologique NaCl (1,0 L, 9,0 g) | ? | ? | 9,0 |
| Eau sucrée (20 g dans 500 mL) | ? | ? | ? |

**Solution.** CuSO₄ : $n = 0{,}0100\,mol$, $C_m = 7{,}9805\,g/L$. Sérum : $n = 0{,}15400\,mol$, $C = 0{,}1540\,mol/L$. Sucre : $n = 0{,}11101\,mol$, $C = 0{,}2220\,mol/L$, $C_m = 40{,}0\,g/L$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
M_CuSO4 = 159.61
rows = [("CuSO4 0,050 mol/L, 200 mL", 0.050, 0.200, 0.050 * 159.61),
        ("NaCl sérum, 1,0 L", 0.1540, 1.0, 9.0),
        ("sucre 20 g dans 500 mL", 20.0 / 180.156 / 0.500, 0.500, 40.0)]
for nom, C, V, Cm in rows:
    n = C * V
    print(nom, "-> n =", fr(n, 4), "mol ; C =", fr(C, 4), "mol/L ; Cm =",
          fr(Cm, 4), "g/L")
```

::: demonstration
**Données.** Pour une solution : deux des trois grandeurs $n$, $C$, $C_m$ (et $M$).

**On cherche.** La troisième.

**Raisonnement.** Démonstration directe : $C = n/V$, $C_m = m/V$, $n = m/M$, $C_m = C \, M$ : trois relations pour trois inconnues.

**Conclusion.** $n = C \, V$ ; $C = n/V$ ; $C_m = C \, M = m/V$. Analyse d'unités : mol/L × L = mol ; (mol/L)×(g/mol) = g/L ✓.
:::

## Exercice 7 — Généralisation littérale : préparer et diluer

**Difficulté : 5/5**

Soit une solution de soluté de masse molaire $M$, de concentration $C$ et de volume $V$.

1. Exprimer littéralement : $n$, $C_m$ et la masse $m$ à peser. Puis exprimer le volume $V_{mère}$ à prélever, à la concentration $C_{mère}$, pour obtenir un volume $V_f$ à la concentration $C_f$.
2. Application : retrouver l'exemple travaillé ($C = 0{,}050\,mol/L$, $V = 0{,}200\,L$, $M = 159{,}61\,g/mol$) et la dilution ($C_{mère} = 0{,}50\,mol/L$, $C_f = 0{,}050\,mol/L$, $V_f = 100\,mL$).
3. Ouverture vers les chapitres 4-5 : quelle quantité de matière $n_0$ de soluté apporte la solution avant toute réaction ?

**Solution.**

1. $n = C \, V$ ; $C_m = C \, M$ ; $m = C \, V \, M$ ; $V_{mère} = C_f \, V_f / C_{mère}$.
2. $m = 0{,}050 \times 0{,}200 \times 159{,}61 = 1{,}5961\,g$ ✓ ; $V_m = 0{,}050 \times 100 / 0{,}50 = 10{,}0\,mL$ ✓.
3. $n_0 = C \, V$ : c'est la quantité initiale de réactif, point de départ du tableau d'avancement (chapitre 5).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def fr_sci(x, nd=4):
    import math
    e = int(math.floor(math.log10(abs(x)) + 1e-12))
    return fr(x / 10.0**e, nd) + "×10^" + str(e)
M = 159.61
C, V = 0.050, 0.200
m = C * V * M
print("généralisation : m = C.V.M =", fr(m, 4), "g (retrouve l'exemple)")
print("et C = m / (M.V) =", fr(m / (M * V), 4), "mol/L ; Cm = C.M =",
      fr(C * M, 4), "g/L")
Vm = 0.050 * 100.0 / 0.50
print("dilution : V_m =", fr(Vm, 1), "mL ; n conservée =",
      fr_sci(0.50 * Vm / 1000), "mol")
```

::: demonstration
**Données.** $C$, $V$, $M$ d'une solution ; $C_{mère}$, $C_f$, $V_f$ pour la dilution.

**On cherche.** $n$, $C_m$, $m$, $V_{mère}$.

**Raisonnement.** Démonstration directe : $n = C V$ ; $C_m = m/V = n M / V = C M$ ; $m = n M = C V M$ ; dilution : $n$ conservée donc $C_{mère} V_{mère} = C_f V_f$, d'où $V_{mère} = C_f V_f / C_{mère}$.

**Conclusion.** $n = C V$, $C_m = C M$, $m = C V M$, $V_{mère} = C_f V_f / C_{mère}$. Analyse d'unités : (mol/L)×L = mol ; (mol/L)×(g/mol) = g/L ; (mol/L)×L×(g/mol) = g ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle différence entre soluté et solvant ?
2. On dissout 10 g de sel pour obtenir 2 L de solution. Quelle est la concentration en masse ?
3. Pendant une dilution, qu'est-ce qui ne change pas ?
4. Quel volume de solution mère à 1,0 mol/L faut-il pour 100 mL à 0,10 mol/L ?
5. Dissoudre dans 500 mL d'eau ou obtenir 500 mL de solution : est-ce pareil ?

**Solution**

1. Le soluté est ce qu'on dissout ; le solvant est le liquide qui dissout. À revoir : [Dissoudre : soluté, solvant, solution](#dissoudre-solute-solvant-solution).
2. $10/2 = 5\,g/L$. À revoir : [Deux façons de dire « combien il y a dedans »](#deux-facons-de-dire-combien-il-y-a-dedans).
3. La quantité de matière de soluté prélevée. À revoir : [Exercice 4 — Pivot SI inter-matières : préparer une solution diluée](#exercice-4-pivot-si-inter-matieres-preparer-une-solution-diluee).
4. $0{,}10 \times 100/1{,}0 = 10\,mL$. À revoir : [Exercice 4 — Pivot SI inter-matières : préparer une solution diluée](#exercice-4-pivot-si-inter-matieres-preparer-une-solution-diluee).
5. Non. La concentration utilise le volume final de la solution, lu au trait de jauge. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Solution aqueuse = soluté dissous dans l'eau (solvant) ; homogène.
- **Concentration molaire** : $C = n/V$ en mol/L (SI : mol/m³ ; $1\,mol/L = 1000\,mol/m^3$).
- **Concentration massique** : $C_m = m/V$ en g/L ; lien : $C_m = C \times M$.
- Préparer : $m = C \times V \times M$ (V en L !), fiole jaugée, trait de jauge.
- Diluer : $C_{mère} V_{mère} = C_{fille} V_{fille}$ (n conservée) ; $V_{mère} = C_f V_f / C_{mère}$.
- Toujours convertir les unités avant le calcul (mL → L, L → m³).

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Concentration molaire | $C = n/V$ | mol/L | Exemple, ex. 1-2 |
| Concentration massique | $C_m = m/V = C \, M$ | g/L | Ex. 1-2 |
| Masse à peser | $m = C \, V \, M$ | g | Exemple, ex. 3 |
| Volume de mère à prélever | $V_{mère} = C_f V_f / C_{mère}$ | mL ou L | Ex. 4 (pivot) |
| Conversion mol/L → mol/m³ | × 1000 | mol/m³ | Ex. 5 |
| Quantité de matière d'une solution | $n_0 = C \, V$ | mol | Ex. 7 (ouverture ch. 4-5) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de physique-chimie de seconde générale et technologique*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/98/9/spe634_annexe_1062989.pdf) : solutions, dissolution, dilution et concentration en masse.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités mol/m³ et kg/m³ des concentrations.
- [Commission internationale des masses atomiques, *Standard Atomic Weights* (en anglais)](https://ciaaw.org/atomic-weights.htm) : masses atomiques utilisées pour les masses molaires.

## Vidéos et liens

- [Équations : remonter une formule — 3e maths](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)
