---
id: Timmy-PHY-3EM-MEL-008
titre: Mélanges, dissolution et concentration massique
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, mélange, dissolution, solution, solvant, soluté, concentration massique, g/L, solubilité]
ordre: 8
resume: Un mélange peut être homogène (une seule phase visible, ex. : eau salée) ou hétérogène (ex. : eau + huile). Dissoudre un soluté dans un solvant donne une solution. La concentration massique Cm = m/V (en g/L) dit combien de grammes de soluté contient un litre de solution. Au-delà de la solubilité, le soluté ne se dissout plus (saturation).
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [matière et masse volumique](01-constitution-matiere-masse-volumique.md), [changements d'état](07-changements-etat-pression.md) · **Sert à** : [transformations chimiques](09-transformations-chimiques-bilan.md) → solutions et concentration molaire (2de) · [matériaux et essais](../technologie-3eme/05-materiaux-essais.md) (lubrifiants, bains de traitement)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · organisation et transformations de la matière : corps purs et mélanges, solubilité, miscibilité

> **Au-delà du programme** · La concentration massique se calcule au lycée. En 3ème, on attend le mélange, la solubilité et la miscibilité.

# Ce que la notion représente

## Homogène ou hétérogène

Verse de l'huile dans de l'eau et agite : deux liquides restent séparés, on voit la limite — c'est un mélange **hétérogène** (plusieurs phases visibles). Dissous du sel dans l'eau : on ne voit plus rien, une seule phase — c'est un mélange **homogène** (ou une **solution**).

::: facile
Mélange **hétérogène** : on voit plusieurs constituants (eau + huile).
Mélange **homogène** (solution) : on ne voit qu'un seul constituant (eau salée).
:::

## La dissolution

Dans une **solution**, le **solvant** est le constituant majoritaire (l'eau) et le **soluté** celui qu'on dissout (le sel). La dissolution casse le soluté en particules microscopiques réparties dans tout le solvant — c'est le modèle particulaire du [chapitre 7](07-changements-etat-pression.md).

**Solubilité.** On ne peut pas dissoudre indéfiniment : au-delà d'une certaine quantité, le soluté ne se dissout plus et tombe au fond : la solution est **saturée**. Cette quantité maximale par litre est la **solubilité** (ex. : environ 360 g/L pour le sel à 20 °C). Chauffer augmente souvent la solubilité.

## La concentration massique

La **concentration massique** $C_m$ d'un soluté dans une solution est la masse de soluté dissous par litre de solution :

$$C_m = \frac{m_{solut\acute{e}}}{V_{solution}}$$

Elle s'exprime usuellement en **g/L** (ou g/mL). Une solution physiologique est à 9 g/L de sel.

**Ce que cela représente.** $C_m = 40\,g/L$ signifie : chaque litre de solution contient 40 g de soluté. C'est une masse volumique « partielle » (celle du seul soluté), à ne pas confondre avec la masse volumique totale de la solution (fil 2, [chapitre 1](01-constitution-matiere-masse-volumique.md)).

::: facile
**Concentration massique** : Cm = m(soluté) / V(solution), en g/L.
Exemple : 20 g de sel dans 0,5 L d'eau → Cm = 40 g/L.
Solubilité du sel : ≈ 360 g/L à 20 °C (au-delà, saturation).
:::

```mermaid
flowchart TB
    M["Mélange"] --> H["Hétérogène<br/>(eau + huile)"]
    M --> O["Homogène = solution<br/>(solvant + soluté)"]
    O --> C["Concentration massique<br/>Cm = m / V (g/L)"]
    C --> S["Solubilité : au-delà,<br/>la solution est saturée"]
```

> **À retenir** : solution = solvant + soluté dissous ; $C_m = m/V$ en g/L ; au-delà de la solubilité, saturation.

# Les formules

## Concentration massique

$$C_m = \frac{m}{V} \qquad m = C_m \times V \qquad V = \frac{m}{C_m}$$

**Ce que cela représente.**

- **Données.** On dissout $m = 20\,g$ de sel dans de l'eau, et on complète jusqu'à $V = 0{,}5\,L = 500\,mL$ de solution (attention : le volume de la **solution**, pas seulement celui de l'eau ajoutée — il augmente très légèrement).
- **Méthode.** $C_m = m/V$ avec $V$ en L.
- **Résultat.**

  $$C_m = \frac{20}{0{,}5} = 40\,g/L$$

- **Interprétation.** Chaque litre de cette solution contient 40 g de sel. Pour préparer 2 L de la même solution, il faut $m = 40 \times 2 = 80\,g$ de sel.

| Symbole | Signification | Unité usuelle |
|---|---|---|
| $C_m$ | concentration massique | g/L (ou g/mL, mg/L…) |
| $m$ | masse de soluté dissous | g |
| $V$ | volume de la solution | L |

## Le regard du Système international

- Dans le SI, $C_m = m/V$ s'exprimerait en **kg/m³** : $1\,g/L = \dfrac{10^{-3}\,kg}{10^{-3}\,m^3} = 1\,kg/m^3$. Pratique : **1 g/L = 1 kg/m³** (comme la masse volumique du chapitre 1, mais pour le seul soluté).
- Conversions avant le calcul : $0{,}5\,L = 5\times 10^{-4}\,m^3$ ; $20\,g = 2\times 10^{-2}\,kg$. Alors $C_m = \dfrac{2\times 10^{-2}}{5\times 10^{-4}} = 40\,kg/m^3 = 40\,g/L$ ✓.

**Tableau d'homogénéité.**

| Formule | Vérification |
|---|---|
| $C_m = \dfrac{m}{V}$ | $\dfrac{g}{L} = kg/m^3$ ✓ |
| $m = C_m \times V$ | $(g/L) \times L = g$ ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Masse volumique ρ = m/V<br/>(ch. 1, matériau entier)"] --> C["Concentration Cm = m/V<br/>(soluté seul, g/L)"]
    C --> S["Solubilité, saturation"]
    C --> R["Réactions en solution<br/>(ch. 9)"]
    C --> T["Bains de traitement,<br/>lubrifiants (techno ch. 5)"]
```

Même forme $m/V$ que la masse volumique du [chapitre 1](01-constitution-matiere-masse-volumique.md), mais ici $m$ est la masse du **soluté seul** et $V$ celle de la **solution entière** : ce n'est pas une propriété du matériau, c'est une « recette ».

# Exemple travaillé

**Préparer 250 mL de solution de sel à 40 g/L.** Quelle masse de sel faut-il peser ?

**Étape 1, convertir le volume.** $V = 250\,mL = 0{,}25\,L$.

**Étape 2, inverser la formule.** On connaît $C_m$ et $V$, on cherche $m$ : $m = C_m \times V$.

**Étape 3, calculer.**

$$m = 40 \times 0{,}25 = 10\,g$$

**Étape 4, vérifier.** $C_m = \frac{10}{0{,}25} = 40\,g/L$ ✓. Et 10 g < 360 g × 0,25 L = 90 g (solubilité) : tout est dissous, pas de saturation.

```python run
Cm, V_L = 40, 0.25
m = Cm * V_L
print(f"m = {Cm} × {V_L} = {m} g de sel")
print(f"vérification : Cm = {m}/{V_L} = {m/V_L} g/L")
print(f"solubilité max pour {V_L} L : {360*V_L:.0f} g -> pas de saturation : {m < 360*V_L}")
```

![Une éprouvette de 250 mL remplie d'eau salée à 40 g/L : 10 g de sel dissous](img/melanges-exemple-sel.svg)

**Sur le graphe.** La balance montre 10 g de sel ; une fois dissous dans 250 mL, la concentration vaut 40 g/L.

**Étape 5, interpréter.** C'est la préparation d'un bain de nettoyage de pièces en atelier : la concentration est contrôlée avec un réfractomètre ou une pesée.

# Pièges classiques

> **Piège 1** : diviser par le volume d'eau ajoutée au lieu du volume de solution. Dissoudre 20 g de sel dans 0,5 L d'eau donne un volume final très légèrement supérieur à 0,5 L : en 3e, on confond volontairement (l'énoncé donne le volume final) **Détection :** l'énoncé dit « on complète jusqu'à V » = volume de la solution.

> **Piège 2** : confondre g/L et g. « 40 g/L » n'est pas une masse, c'est un taux. Pour 250 mL, la masse est $40 \times 0{,}25 = 10\,g$, pas 40 g **Détection :** toujours multiplier par le volume en litres.

> **Piège 3** : confondre concentration massique et masse volumique de la solution. La solution salée à 40 g/L a une masse volumique d'environ 1020 kg/m³ (eau + sel), pas 40 kg/m³ **Détection :** ρ décrit toute la solution, Cm seulement le soluté.

> **Piège 4** : oublier la solubilité. Vouloir dissoudre 100 g de sel dans 0,25 L (soit 400 g/L) dépasse les ≈ 360 g/L : il reste du sel au fond, la solution est saturée à 90 g dissous **Détection :** comparer Cm visée et solubilité.

> **Piège 5** : mélanger les unités. $C_m$ en g/L, $V$ en mL : $m = 40 \times 250 = 10\,000\,g$ est faux ; il faut $V = 0{,}25\,L$, donc $m = 10\,g$ **Détection :** g/L ↔ L, ou mg/L ↔ mL.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Calculs de concentration (×1)

1. Quelle est la concentration massique de 30 g de sucre dans 0,75 L de solution ?
2. Quelle masse de sucre dans 2 L d'une solution à 15 g/L ?

**Solution**

1. $C_m = \dfrac{30}{0{,}75} = 40\,g/L$.
2. $m = 15 \times 2 = 30\,g$.

::: demonstration

**Données.** $m$ en g, $V$ en L.

**On cherche.** $C_m$ ou $m$.

**Raisonnement.** $C_m = \dfrac{m}{V}$ et $m = C_m \times V$ (inverse) ✓.

**Conclusion.** $C_m$ en g/L, homogène ✓.

:::

```python run
print("Cm = 30/0,75 =", 30/0.75, "g/L")
print("m = 15 × 2 =", 15*2, "g")
```

## Exercice 2 — Lecture d'étiquette (×2)

Une étiquette de sérum physiologique indique « chlorure de sodium : 9 g/L ».

1. Quelle masse de sel contient une poche de 0,5 L ?
2. Un patient reçoit 3 poches par jour. Quelle masse de sel cela représente-t-il ?

**Solution.**

1. $m = 9 \times 0{,}5 = 4{,}5\,g$ par poche.
2. $m_{tot} = 3 \times 4{,}5 = 13{,}5\,g$ par jour.

::: demonstration

**Données.** $C_m = 9\,g/L$, $V = 0{,}5\,L$, $n = 3$ poches.

**On cherche.** $m$ par poche puis $m_{tot}$.

**Raisonnement.** $m = C_m V$ puis $m_{tot} = n\,m = n\,C_m\,V$ :

$$m_{tot} = n \times C_m \times V$$

**Conclusion.** $m_{tot} = n\,C_m\,V$ ✓ (g).

:::

```python run
Cm, V, n = 9, 0.5, 3
print(f"par poche : {Cm*V} g ; par jour : {n*Cm*V} g")
```

## Exercice 3 — Saturation d'une solution de sel (×3)

La solubilité du sel est d'environ 360 g/L à 20 °C. On veut dissoudre 100 g de sel dans 0,25 L d'eau.

1. Quelle concentration viserait-on ?
2. Peut-on tout dissoudre ? Quelle masse reste au fond ?
3. Quel volume minimal faut-il pour tout dissoudre ?

**Solution.**

1. $C_m$ visée $= \dfrac{100}{0{,}25} = 400\,g/L$.
2. Non : 400 > 360. Masse maximale dissous : $360 \times 0{,}25 = 90\,g$. Il reste $100 - 90 = 10\,g$ au fond : la solution est **saturée** à 360 g/L.
3. $V_{min} = \dfrac{100}{360} \approx 0{,}278\,L = 278\,mL$.

::: demonstration

**Données.** Solubilité $s$ (g/L), masse visée $m$, volume $V$.

**On cherche.** La masse non dissoute.

**Raisonnement.** Si $\dfrac{m}{V} > s$, la solution sature : masse dissoute $= s\,V$, et masse au fond $= m - s\,V$. Le volume minimal pour tout dissoudre : $V_{min} = \dfrac{m}{s}$.

**Conclusion.** Saturation si $C_m > s$ ; $V_{min} = \dfrac{m}{s}$ ✓.

:::

```python run
s, m, V = 360, 100, 0.25
print(f"Cm visée = {m/V} g/L > {s} g/L -> saturation")
print(f"dissous = {s*V} g ; au fond = {m - s*V} g ; V min = {m/s:.3f} L")
```

![Une éprouvette avec 10 g de sel au fond (non dissous) sous une solution saturée à 360 g/L](img/melanges-ex3-saturation.svg)

**Sur le graphe.** Le dépôt au fond représente les 10 g non dissous ; la solution au-dessus est à 360 g/L.

## Exercice 4 — Bain de lubrification de la cellule (×4, exercice pivot : atelier GMP)

Pour usiner des pièces en aluminium sur la cellule de palettisation, on prépare un bain de lubrification : une émulsion d'huile dans l'eau à 5 % en volume. Le bac contient 40 L.

1. Quel volume d'huile faut-il verser ?
2. On contrôle la concentration avec une éprouvette graduée : après mélange homogène, quelle masse d'huile contient 1 L de bain, sachant que la masse volumique de l'huile est 920 kg/m³ (chapitre 1) ?
3. Si on prélève 2 L de bain, quelle masse d'huile prélève-t-on ?

**Solution.**

1. $V_{huile} = 5\,\% \times 40\,L = 0{,}05 \times 40 = 2\,L$.
2. 1 L de bain contient 0,05 L d'huile, soit $m = \rho \times V = 920\,kg/m^3 \times 5\times 10^{-5}\,m^3 = 0{,}046\,kg = 46\,g$.
3. 2 L prélèvent $2 \times 46 = 92\,g$ d'huile.

::: demonstration

**Données.** Pourcentage volumique $x$ (5 % = 0,05), volume total $V_{tot}$, masse volumique de l'huile $\rho$.

**On cherche.** Les volumes et masses d'huile.

**Raisonnement.** $V_{huile} = x\,V_{tot}$. Pour 1 L de bain : $V_{huile,1L} = x \times 1\,L$, et $m = \rho \times V_{huile,1L}$. Pour $n$ litres : $m_n = n \times m$.

**Conclusion.** $V_{huile} = x\,V_{tot}$ et $m_n = n\,\rho\,x\,V_{1L}$ ✓ (homogène en m³ puis kg).

:::

```python run
x, Vtot, rho = 0.05, 40, 920
V_huile = x * Vtot
m_1L = rho * (x * 1e-3)
print(f"V huile = {x} × {Vtot} = {V_huile} L")
print(f"masse d'huile dans 1 L de bain = 920 × {x*1e-3:.4f} m³ = {m_1L*1000:.0f} g")
print(f"dans 2 L : {2*m_1L*1000:.0f} g")
```

![Le bac de 40 L avec 2 L d'huile versés (5 %) ; une éprouvette graduée de 1 L contient 50 mL d'huile, soit 46 g](img/melanges-ex4-bain.svg)

**Sur le graphe.** Le panneau 1 montre le dosage (2 L dans 40 L) ; le panneau 2 convertit 50 mL d'huile en 46 g avec ρ = 920 kg/m³.

## Exercice 5 — Concentration en lettres, dilution (×5, synthèse)

On dispose d'une solution mère de concentration $C_0$ et de volume $V_0$. On prélève un volume $v$ de cette solution mère et on complète avec du solvant jusqu'au volume final $V$.

1. Exprimer la masse de soluté prélevée $m$ en fonction de $C_0$ et $v$.
2. En déduire la concentration $C$ de la solution fille en fonction de $C_0$, $v$ et $V$.
3. Application : $C_0 = 100\,g/L$, on prélève $v = 50\,mL$ et on complète à $V = 500\,mL$. Calculer $C$. Quel est le facteur de dilution $\dfrac{V}{v}$ ?

**Solution.**

1. $m = C_0 \times v$ (avec $v$ en L).
2. $C = \dfrac{m}{V} = \dfrac{C_0 \times v}{V}$ : la dilution conserve la **masse de soluté**, pas la concentration.
3. $C = \dfrac{100 \times 0{,}05}{0{,}5} = \dfrac{5}{0{,}5} = 10\,g/L$. Facteur de dilution : $\dfrac{0{,}5}{0{,}05} = 10$ (la concentration est divisée par 10).

::: demonstration

**Théorème (dilution).** Lors d'une dilution, la masse de soluté se conserve :

$$m = C_0\,v = C\,V \Rightarrow C = C_0 \times \frac{v}{V}$$

**Démonstration.** La solution mère contient $m = C_0 v$ de soluté dans le prélèvement de volume $v$. Après ajout de solvant jusqu'à $V$, la même masse $m$ est répartie dans $V$ : $C = \dfrac{m}{V} = \dfrac{C_0 v}{V}$. Si $V = n\,v$, alors $C = \dfrac{C_0}{n}$ : diluer n fois divise la concentration par n. **Analyse d'unités** : $C$ en g/L ✓.

:::

```python run
C0, v_mL, V_mL = 100, 50, 500
C = C0 * (v_mL/1000) / (V_mL/1000)
print(f"C = {C0} × {v_mL}/{V_mL} = {C} g/L ; facteur de dilution = {V_mL/v_mL}")
```

# Ce qu'il faut retenir

- Mélange **hétérogène** (plusieurs phases visibles) / **homogène** = **solution** (solvant + soluté).
- **Concentration massique** :
  - $\boldsymbol{C_m = \dfrac{m_{solut\acute{e}}}{V_{solution}}}$ (g/L), aussi $\boldsymbol{m = C_m \times V}$
- **Solubilité** : masse maximale dissous par litre (sel ≈ 360 g/L à 20 °C) ; au-delà, **saturation**.
- Dilution : la masse de soluté se conserve, $C = C_0 \times \dfrac{v}{V}$.
- $1\,g/L = 1\,kg/m^3$ (unités SI).
- Image mentale : « g/L » = combien de grammes dans chaque litre.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une concentration | $C_m = \frac{m}{V}$ (V en L) | Exercice 1 |
| Masse de soluté pour un volume donné | $m = C_m \times V$ | Exemple travaillé |
| Lire une étiquette (g/L) | masse = Cm × V | Exercice 2 |
| Tester la saturation | comparer $C_m$ et solubilité | Exercice 3 |
| Diluer une solution | $C = C_0 \times \frac{v}{V}$ | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de physique-chimie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les 7 unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [YouTube — mélanges, dissolution, concentration massique, 3e](https://www.youtube.com/results?search_query=m%C3%A9lange+dissolution+concentration+massique+3%C3%A8me+cours)
- [YouTube — solubilité et saturation](https://www.youtube.com/results?search_query=solubilit%C3%A9+saturation+solution+3%C3%A8me)
- [Matériaux et essais (technologie 3e, ch. 5)](../technologie-3eme/05-materiaux-essais.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
