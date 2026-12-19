---
id: Timmy-TEC-3EM-MESS-001
titre: Matériaux et essais mécaniques — traction, dureté, masse volumique
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, matériaux, essai de traction, contrainte, module de Young, dureté Brinell, masse volumique]
ordre: 5
resume: Pour choisir un matériau, on le soumet à des essais : traction (contrainte de rupture Rm, allongement A%, module de Young E), dureté (essai Brinell HB) et masse volumique ρ. Toutes les grandeurs se calculent en unités SI : Pa (N/m²), MPa = N/mm², kg/m³, N. Fil rouge : l'acier de la palette et du châssis de la cellule de palettisation.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [la chaîne d'énergie](02-chaine-energie.md) · **Sert à** : [le projet technique](10-projet-technique-cdcf-maquettage.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · matériaux et procédés : caractéristiques des matériaux, choix d'un matériau, tenue mécanique

> **Au-delà du programme** · L'essai de dureté et la courbe de traction préparent le lycée. Le programme de 3ème cite la flexion, la torsion et les conductibilités électrique et thermique.

# Ce que la notion représente

## Pourquoi caractériser un matériau ?

La palette et le châssis de la cellule de palettisation sont en **acier**. Pourquoi pas en plastique ou en aluminium ? Parce qu'un matériau se choisit sur des **propriétés mesurées** : résistance (essai de traction), dureté (essai de Brinell), masse volumique. Ces propriétés se mesurent en laboratoire sur des **éprouvettes** normalisées.

::: facile
Un matériau se choisit sur des **propriétés mesurées**.
L'essai de **traction** donne la résistance (Rm, E, A%).
L'essai de **dureté** donne la dureté Brinell (HB).
La **masse volumique** ρ dit si le matériau est lourd.
:::

## L'essai de traction

On étire une éprouvette de section initiale $S_0$ et de longueur utile $L_0$ jusqu'à rupture, en traçant la courbe **contrainte σ = F/S** en fonction de **l'allongement relatif ε = ΔL/L₀**. On en déduit :

- la **contrainte de rupture** $R_m = F_m / S_0$ ;
- l'**allongement à la rupture** $A = \dfrac{\Delta L}{L_0} \times 100$ (en %) ;
- le **module de Young** $E = \dfrac{\sigma}{\varepsilon}$ dans la zone élastique (pente de la droite initiale).

![Courbe de traction de l'acier : zone élastique de pente E = 200 GPa jusqu'à 400 MPa (0,2 %), puis zone plastique, Rm = 630 MPa, rupture à A = 13,0 %](img/05-courbe-traction.svg)

::: facile
Contrainte σ = F/S, en Pa (N/m²).
Rm = contrainte de rupture (MPa = N/mm²).
E = σ/ε dans la zone élastique seulement.
A = allongement à la rupture, en %.
:::

## L'essai de dureté Brinell et la masse volumique

L'essai **Brinell** enfonce une bille de diamètre $D$ sous une force $F$ et mesure le diamètre $d$ de l'empreinte :

$$HB = \frac{2F}{\pi D \left(D - \sqrt{D^2 - d^2}\right)}$$

(avec $F$ en kgf ; en newtons, on multiplie par $0{,}102 \approx 1/9{,}81$). HB est **sans unité**.

![Essai de dureté Brinell : bille de D = 10 mm, empreinte de d = 4,27 mm sous F = 29 430 N (3 000 kgf), dureté HB = 200](img/05-durete-brinell.svg)

La **masse volumique** $\rho = m / V$ compare la masse au volume : un acier de $\rho = 7{,}85\,g/cm^3 = 7850\,kg/m^3$ (conversion par puissances de 10 : [chapitre maths 3](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md)) est presque trois fois plus lourd que l'aluminium ($2700\,kg/m^3$).

![Trois matériaux comparés : acier (Rm = 630 MPa, rho = 7 850 kg/m³), aluminium (Rm = 270 MPa, rho = 2 700 kg/m³), PVC (Rm = 50 MPa, rho = 1 400 kg/m³)](img/05-materiaux.svg)

::: facile
Brinell : dureté Brinell (HB) = 2F / (π D (D − √(D² − d²))), sans unité.
Masse volumique ρ = m/V, en kg/m³.
ρ acier = 7,85 g/cm³ = 7850 kg/m³.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité SI |
|---|---|---|---|
| Contrainte | $\sigma$ | $\sigma = F/S$ | Pa = N/m² (1 MPa = 10⁶ Pa = 1 N/mm²) |
| Contrainte de rupture | $R_m$ | $R_m = F_m/S_0$ | Pa ou MPa |
| Allongement relatif | $A$ | $A = \dfrac{\Delta L}{L_0} \times 100$ | % |
| Module de Young | $E$ | $E = \dfrac{\sigma}{\varepsilon}$ | Pa (GPa) |
| Dureté Brinell | $HB$ | $HB = \dfrac{2F}{\pi D(D - \sqrt{D^2-d^2})}$ | sans unité |
| Masse volumique | $\rho$ | $\rho = \dfrac{m}{V}$ | kg/m³ |

## Le regard du Système international

- Le pascal est l'unité SI de contrainte : $1\,Pa = 1\,N/m^2$. Pratique en mécanique : $1\,MPa = 10^6\,Pa = 1\,N/mm^2$ — donc diviser une force en N par une section en **mm²** donne directement des MPa. Le GPa vaut $10^9\,Pa$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Sections : $1\,mm^2 = 10^{-6}\,m^2$, donc $20\,mm^2 = 20 \times 10^{-6} = 2{,}0 \times 10^{-5}\,m^2$. Volumes : $1\,mm^3 = 10^{-9}\,m^3$, $1\,cm^3 = 10^{-6}\,m^3$. Masses volumiques : $1\,g/cm^3 = 1000\,kg/m^3$.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $\sigma = F/S$ | N / m² | Pa ✓ |
| $R_m = F_m/S_0$ | N / mm² | MPa ✓ |
| $E = \sigma/\varepsilon$ | Pa / (sans unité) | 1 GPa = 10⁹ Pa ✓ |
| $\rho = m/V$ | kg / m³ | kg/m³ ✓ |
| $HB$ | kgf / mm² (convention) | sans unité ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Chaîne d'énergie<br/>(ch. 2)"] --> B["Matériaux des<br/>pièces (acier, alu)"]
    B --> C["Choix du matériau<br/>dans le CdCF (ch. 10)"]
    B --> D["Masse déplacée m<br/>→ poids P = m g (ch. 2)"]
```

La chaîne d'énergie (chapitre 2) déplace des masses : le poids $P = m g$ dépend du matériau choisi (via ρ) ; le choix du matériau se fait dans le CdCF du projet (chapitre 10).

# Exemple travaillé

**Caractériser l'acier de la palette.** Une éprouvette d'acier de section $S_0 = 20\,mm^2$ et de longueur utile $L_0 = 50\,mm$ casse sous $F_m = 12{,}6\,kN$ après un allongement $\Delta L = 6{,}5\,mm$. La limite élastique est $400\,MPa$ à $\varepsilon = 0{,}2\,\%$. Calculer $R_m$ (en MPa et en Pa), $A$ (en %), $E$ (en GPa).

**Étape 1, contrainte de rupture en MPa.** Comme $1\,N/mm^2 = 1\,MPa$, on divise directement avec $S_0$ en mm² :

$$R_m = \frac{F_m}{S_0} = \frac{12\,600}{20} = 630\,N/mm^2 = 630\,MPa$$

**Étape 2, en pascals (SI).** On convertit la section : $S_0 = 20\,mm^2 = 20 \times 10^{-6}\,m^2 = 2{,}0 \times 10^{-5}\,m^2$ :

$$R_m = \frac{12\,600}{2{,}0 \times 10^{-5}} = 630 \times 10^6\,Pa = 630\,000\,000\,Pa \;✓$$

Les deux chemins coïncident : $630\,MPa = 6{,}30 \times 10^8\,Pa$.

**Étape 3, allongement.** $A = \dfrac{6{,}5}{50} \times 100 = 13{,}0\,\%$.

**Étape 4, module de Young.** Dans la zone élastique, $E = \sigma/\varepsilon$ :

$$E = \frac{400\,MPa}{0{,}002} = 200\,000\,MPa = 200\,GPa$$

**Étape 5, interpréter.** Acier mi-dur : $R_m = 630\,MPa$, $E = 200\,GPa$, $A = 13{,}0\,\%$ — il résiste bien et se déforme avant de casser (sécurité). La palette en acier tiendra les $720\,kg$ du chapitre 1.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
S0_mm2, Fm, L0, DL = 20.0, 12600.0, 50.0, 6.5
Rm_MPa = Fm / S0_mm2
Rm_Pa = Fm / (S0_mm2 * 1e-6)
A = DL / L0 * 100
print("Rm = Fm/S0 =", fr(Fm, 0), "N /", fr(S0_mm2, 0), "mm2 =", fr(Rm_MPa, 0), "MPa =", fr(Rm_Pa / 1e6, 0), "MPa (Pa:", format(int(Rm_Pa), ",d").replace(",", " "), "Pa)")
print("A% = DL/L0 x 100 =", fr(A, 1), "% ; E = 400 MPa / 0,002 =", fr(400 / 0.002 / 1000, 0), "GPa")
```

# Pièges classiques

> **Piège 1 — Section en mm², résultat en Pa.** $F_m/S_0$ avec $S_0$ en mm² donne des N/mm² = MPa, pas des Pa. Pour des Pa, convertir $S_0$ en m². **Détection** : $1\,mm^2 = 10^{-6}\,m^2$.

> **Piège 2 — Oublier le ×100 dans A%.** $A = \Delta L / L_0$ est un rapport (0,13), pas un pourcentage : $A = 0{,}13 \times 100 = 13\,\%$. **Détection** : le % est une unité d'affichage, le calcul reste sans unité.

> **Piège 3 — Calculer E hors de la zone élastique.** $E = \sigma/\varepsilon$ n'est valable que sur la partie **linéaire** initiale ; au-delà, la pente change. **Détection** : prendre un point de la droite de départ (ex. 400 MPa à 0,2 %).

> **Piège 4 — Confondre masse volumique et poids.** $\rho$ en kg/m³ est une masse par volume ; le poids est une force $P = m g$ en N (proportionnalité masse ↔ poids : [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md)). **Détection** : kg/m³ ≠ N.

> **Piège 5 — Unités mélangées dans Brinell.** D et d en mm, F en kgf (ou N avec le facteur 0,102) : sinon HB est faux d'un facteur 9,81. **Détection** : écrire les unités de chaque donnée avant le calcul.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Contrainte de rupture

Une éprouvette de section $S_0 = 25\,mm^2$ casse sous $F_m = 10\,kN$. Calculer $R_m$ en MPa.

**Solution.** $R_m = 10\,000 / 25 = 400\,N/mm^2 = 400\,MPa$ (car 1 N/mm² = 1 MPa).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("Rm =", fr(10000 / 25, 0), "N/mm2 =", fr(10000 / 25, 0), "MPa (1 N/mm2 = 1 MPa)")
```

::: demonstration
**Données.** $F_m$ (N), $S_0$ (mm²).
**On cherche.** $R_m$.
**Raisonnement.** Définition $R_m = F_m/S_0$ ; équivalence $1\,N/mm^2 = 1\,MPa$.
**Conclusion.** $R_m = F_m/S_0$ en MPa. Analyse d'unités : N/mm² = 10⁶ N/m² = MPa ✓.
:::

## Exercice 2 (×2) — Allongement à la rupture

Une éprouvette de $L_0 = 80\,mm$ s'allonge de $\Delta L = 12\,mm$ avant rupture. Calculer $A$ en %.

**Solution.** $A = \dfrac{12}{80} \times 100 = 15{,}0\,\%$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("A% = 12/80 x 100 =", fr(12 / 80 * 100, 1), "%")
```

::: demonstration
**Données.** $L_0$, $\Delta L$ (même unité).
**On cherche.** $A$ en %.
**Raisonnement.** $A = \dfrac{\Delta L}{L_0} \times 100$.
**Conclusion.** $A = \dfrac{100 \, \Delta L}{L_0}$ %. Analyse d'unités : mm/mm = sans unité, × 100 = % ✓.
:::

## Exercice 3 (×2) — Module de Young

Dans la zone élastique, on mesure $\sigma = 250\,MPa$ pour $\varepsilon = 0{,}00125$. Calculer $E$ en GPa.

**Solution.** $E = 250 \times 10^6 / 0{,}00125 = 200 \times 10^9\,Pa = 200\,GPa$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("E = sigma/epsilon =", fr(250e6 / 0.00125 / 1e9, 0), "GPa")
```

::: demonstration
**Données.** $\sigma$ (Pa), $\varepsilon$ (sans unité), zone élastique.
**On cherche.** $E$.
**Raisonnement.** Loi de Hooke dans la zone élastique : $\sigma = E \varepsilon$.
**Conclusion.** $E = \sigma/\varepsilon$ (Pa). Analyse d'unités : Pa / 1 = Pa ✓.
:::

## Exercice 4 (×3) — Dureté Brinell

Essai Brinell : bille $D = 10\,mm$, force $F = 29\,430\,N$, empreinte $d = 4{,}27\,mm$. Calculer HB par les deux chemins (F en N avec le facteur 0,102, puis F en kgf).

**Solution.** $D^2 - d^2 = 100 - 18{,}23 = 81{,}77$, $\sqrt{81{,}77} = 9{,}04$, donc $D - \sqrt{\dots} = 0{,}96\,mm$. Dénominateur : $\pi \times 10 \times 0{,}96 \approx 30{,}1\,mm^2$. Chemin 1 : $HB = 0{,}102 \times 2 \times 29\,430 / 30{,}1 \approx 199{,}5$. Chemin 2 : $F = 3000\,kgf$, $HB = 2 \times 3000 / 30{,}1 \approx 199{,}5$ ✓. Valeur approchée : **HB ≈ 200**.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
F, D, d = 29430.0, 10.0, 4.27
den = math.pi * D * (D - math.sqrt(D * D - d * d))
print("HB (F en N, facteur 1/9,81) =", fr((1 / 9.81) * 2 * F / den, 1))
print("chemin 2 (F = 3000 kgf) =", fr(2 * 3000 / den, 1))
```

::: demonstration
**Données.** $F$, $D$, $d$ (mm pour $D$ et $d$).
**On cherche.** HB.
**Raisonnement.** Définition $HB = \dfrac{2F}{\pi D (D - \sqrt{D^2 - d^2})}$ ; conversions $F_{kgf} = F_N / 9{,}81$ et facteur $0{,}102 \approx 1/9{,}81$.
**Conclusion.** $HB = \dfrac{2 F_{kgf}}{\pi D(D-\sqrt{D^2-d^2})}$ sans unité. Analyse d'unités : kgf/mm² est la convention Brinell (nombre sans unité).
:::

## Exercice 5 (×3) — Masse volumique

Une éprouvette d'acier a une masse $m = 23{,}55\,g$ et un volume $V = 3{,}0\,cm^3$. Calculer ρ en g/cm³ puis en kg/m³.

**Solution.** $\rho = 23{,}55 / 3{,}0 = 7{,}85\,g/cm^3$. Conversion : $1\,g/cm^3 = 1000\,kg/m^3$, donc $\rho = 7850\,kg/m^3$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m, V = 23.55, 3.0
print("rho =", fr(m / V, 2), "g/cm3 =", fr(m / 1000 / (V * 1e-6), 0), "kg/m3")
```

::: demonstration
**Données.** $m$ (kg ou g), $V$ (m³ ou cm³).
**On cherche.** $\rho$.
**Raisonnement.** $\rho = m/V$ ; conversion $1\,g/cm^3 = 10^{-3}\,kg / 10^{-6}\,m^3 = 10^3\,kg/m^3$.
**Conclusion.** $\rho = m/V$ (kg/m³). Analyse d'unités : kg/m³ ✓.
:::

## Exercice 6 (×4) — Pivot SI : tout en pascals et en m²

Reprendre l'exemple : $R_m = 630\,MPa$. Convertir en Pa ; convertir $S_0 = 20\,mm^2$ en m² ; revérifier $R_m = F_m/S_0$ en unités SI ; calculer le poids de l'éprouvette ($m = 7{,}85\,g$, $g = 9{,}81\,m/s^2$) en N.

**Solution.** $630\,MPa = 630 \times 10^6 = 6{,}3 \times 10^8\,Pa$. $S_0 = 20\,mm^2 = 2{,}0 \times 10^{-5}\,m^2$. Vérification : $R_m = 12\,600 / (2{,}0 \times 10^{-5}) = 6{,}3 \times 10^8\,Pa$ ✓. Poids : $P = 0{,}00785 \times 9{,}81 = 0{,}0770\,N$ (valeur approchée).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("630 MPa =", format(int(630e6), ",d").replace(",", " "), "Pa ; 20 mm2 = 2,0 x 10^-5 m2")
print("P = m g =", fr(0.00785 * 9.81, 4), "N")
```

::: demonstration
**Données.** $R_m$ en MPa, $S_0$ en mm², $m$ en g.
**On cherche.** Tout en SI.
**Raisonnement.** $1\,MPa = 10^6\,Pa$ ; $1\,mm^2 = 10^{-6}\,m^2$ ; $1\,g = 10^{-3}\,kg$ ; $P = m g$.
**Conclusion.** Conversions d'abord, calcul ensuite. Analyse d'unités : N/m² = Pa ; kg × m/s² = N ✓.
:::

## Exercice 7 (×5) — Généralisation : choisir un matériau

On donne les formules littérales $R_m = F_m/S_0$, $A = 100\,\Delta L/L_0$, $E = \sigma/\varepsilon$, $\rho = m/V$. Un cahier des charges impose $R_m \geq R_{min}$ et $\rho \leq \rho_{max}$. Donner le critère de choix littéral, puis l'appliquer : faut-il prendre l'acier ($630\,MPa$, $7850\,kg/m^3$) ou le PVC ($50\,MPa$, $1400\,kg/m^3$) si $R_{min} = 500\,MPa$ et $\rho_{max} = 8000\,kg/m^3$ ? Ouvrir vers le chapitre 10 (choix matériau au CdCF).

**Solution.** Critère : $R_m \geq R_{min}$ **et** $\rho \leq \rho_{max}$. Acier : $630 \geq 500$ ✓ et $7850 \leq 8000$ ✓ → retenu. PVC : $50 < 500$ ✗ → rejeté. **Ouverture** : ce critère entrera dans le CdCF du projet (chapitre 10), avec une marge sur chaque contrainte.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def critere(Rm, rho, Rm_min, rho_max):
    return Rm >= Rm_min and rho <= rho_max
print("acier (630 MPa, 7 850 kg/m3) avec Rm_min = 500 MPa, rho_max = 8000 :", critere(630, 7850, 500, 8000))
print("PVC (50 MPa, 1 400 kg/m3) avec Rm_min = 500 MPa :", critere(50, 1400, 500, 8000))
```

::: demonstration
**Données.** $R_m$, $\rho$, $R_{min}$, $\rho_{max}$.
**On cherche.** Le critère de choix.
**Raisonnement.** Un matériau convient si toutes les contraintes sont satisfaites : $R_m \geq R_{min}$ et $\rho \leq \rho_{max}$.
**Conclusion.** Critère : $R_m \geq R_{min} \wedge \rho \leq \rho_{max}$. Analyse d'unités : MPa et kg/m³ comparés à des seuils de même unité.
:::

# Ce qu'il faut retenir

- Essai de **traction** : $R_m = F_m/S_0$ (MPa), $A = 100\,\Delta L/L_0$ (%), $E = \sigma/\varepsilon$ (GPa).
- Essai de **dureté Brinell** : $HB = \dfrac{2F}{\pi D(D-\sqrt{D^2-d^2})}$ (sans unité).
- **Masse volumique** : $\rho = m/V$ (kg/m³) ; $1\,g/cm^3 = 1000\,kg/m^3$.
- Conversions SI : $1\,MPa = 10^6\,Pa = 1\,N/mm^2$ ; $1\,mm^2 = 10^{-6}\,m^2$ ; poids $P = m g$ (N).
- Choisir un matériau = vérifier des critères chiffrés ($R_m \geq R_{min}$, $\rho \leq \rho_{max}$) avec des marges.

# Récapitulatif / antisèche

| Ce que je veux mesurer | Formule | Unité | Section |
|---|---|---|---|
| Contrainte de rupture | $R_m = F_m/S_0$ | MPa (= N/mm²) | Exemple, ex. 1 |
| Allongement à rupture | $A = 100 \Delta L/L_0$ | % | Ex. 2 |
| Module de Young | $E = \sigma/\varepsilon$ | GPa | Ex. 3 |
| Dureté Brinell | $HB = 2F/(\pi D(D-\sqrt{D^2-d^2}))$ | — | Ex. 4 |
| Masse volumique | $\rho = m/V$ | kg/m³ | Ex. 5 |
| Conversion SI | MPa→Pa (×10⁶), mm²→m² (×10⁻⁶) | — | Ex. 6 (pivot) |
| Critère de choix | $R_m \geq R_{min}$ et $\rho \leq \rho_{max}$ | — | Ex. 7 |

# Ressources et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Unités dérivées du SI : Pa, MPa (BIPM)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Cours de technologie — essai de traction, dureté (recherche YouTube)](https://www.youtube.com/results?search_query=technologie+3eme+essai+de+traction+Rm+module+de+Young+duret%C3%A9)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
