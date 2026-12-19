---
id: Timmy-TEC-3EM-PTEC-001
titre: Le projet technique — du cahier des charges au maquettage
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, projet technique, CdCF, maquettage, échelle, prototype, recette, planning]
ordre: 10
resume: Un projet technique se conduit en quatre phases : étude (CdCF), conception et maquette, prototype, essais de recette. Chaque critère du CdCF se vérifie par une marge (exigé − mesuré ≥ 0) ; la maquette se fabrique à l'échelle (1/10) ; la recette valide le prototype (taux de conformité). Fil rouge : le projet « cellule de palettisation ».
---

> **Fil rouge 1, 2 et 5** · **Vient de** : [l'objet et le besoin](01-objet-technique-besoin-bete-a-cornes.md) · [la représentation fonctionnelle](04-representation-fonctionnelle.md) · [programmation et robotique](09-programmation-robotique.md) · **Sert à** : la voie technologique du lycée (2de → Tle)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · gestion de projet technique : planification des tâches, revue de projet, prototypage, validation

# Ce que la notion représente

## Les quatre phases d'un projet

1. **Étude** : besoin, CdCF (chapitre 1), représentations (chapitre 4) — 2 semaines.
2. **Conception et maquette** : dessins, maquette numérique ou à l'échelle — 3 semaines.
3. **Prototype** : réalisation du premier exemplaire — 3 semaines.
4. **Essais de recette** : vérification de chaque critère du CdCF — 2 semaines.

::: facile
Un projet = 4 phases : étudier, concevoir, fabriquer, vérifier.
Le **CdCF** liste les critères chiffrés.
La **recette** vérifie chaque critère (marge ≥ 0).
La **maquette** est à l'**échelle** (ex. 1/10).
:::

## Le CdCF et la recette

Chaque critère du CdCF se vérifie par une **marge**. Critère « au plus » : $\text{marge} = G_{exigée} - g_{mesurée} \geq 0 \iff$ conforme. Critère « au moins » (ex. cadence) : conforme $\iff g \geq G_{min}$, marge $= g - G_{min} \geq 0$. La recette conclut : conforme / non conforme.

![Recette du CdCF de la cellule : cadence 6 cartons/min (marge 0), masse 12 kg (0), coût 15 000 EUR (0), surface 3,0 m² sur 4,0 m² max (marge 1,0 m²), temps de palette 240 s sur 600 s (marge 360 s) — tous conformes](img/10-cdcf-recette.svg)

::: facile
Chaque critère du CdCF a une valeur et une unité.
Marge = exigé − mesuré (critère « au plus ») ; conforme si ≥ 0.
Recette = tableau exigé / mesuré / marge / conforme.
:::

## Le planning (diagramme de Gantt)

Le **planning** répartit les phases dans le temps. Ici : $2 + 3 + 3 + 2 = 10$ semaines, pour un trimestre de 12 semaines : marge de 2 semaines.

![Gantt du projet : étude 2 sem, conception 3 sem, prototype 3 sem, recette 2 sem = 10 sem ; limite du trimestre à 12 sem, marge 2 sem](img/10-planning-gantt.svg)

::: facile
Le planning répartit les phases dans le temps.
Durée totale T = somme des durées des phases.
Marge de planning = T_max − T.
:::

## La maquette à l'échelle

Une **maquette** reproduit l'objet à une **échelle** $e$ (ex. 1/10) : $L_{maquette} = e \times L$ (agrandissement-réduction de rapport e : [théorème de Thalès, maths ch. 10](../mathematiques-3eme/10-theoreme-de-thales.md)). La cellule de $2{,}0\,m \times 1{,}5\,m$ fait $200\,mm \times 150\,mm$ au 1/10.

![Maquette à l'échelle 1/10 : la cellule réelle (2,0 m × 1,5 m, soit 3,0 m²) et sa maquette (200 mm x 150 mm)](img/10-maquette-echelle.svg)

::: facile
Échelle 1/10 : la maquette est 10 fois plus petite.
L_maquette = e × L (avec e = 1/10).
Les aires vont en e², les volumes en e³.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité SI |
|---|---|---|---|
| Marge d'un critère | — | $\text{marge} = G_{exigée} - g$ | unité de $G$ |
| Durée totale du projet | $T$ | $T = \sum t_i$ | sem (ou s) |
| Échelle | $e$ | $L_{maq} = e \times L$ | m |
| Taux de conformité | $\tau$ | $\tau = \dfrac{n_{OK}}{n_{essais}} \times 100$ (fréquence en % : [maths ch. 8](../mathematiques-3eme/08-statistiques.md)) | % |
| Masse d'une pièce | $m$ | $m = \rho \times V$ | kg |
| Poids | $P$ | $P = m \times g$ (proportionnel à la masse : [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md)) | N |

## Le regard du Système international

- Longueurs en m (unité de base) : $1\,m = 1000\,mm$, $1\,m = 100\,cm$ ; surfaces : $1\,m^2 = 10^4\,cm^2 = 10^6\,mm^2$ ; volumes : $1\,m^3 = 10^6\,cm^3$. Masse en kg (unité de base), poids en N (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Conversions avant calcul : $0{,}020\,m^3 \times 7850\,kg/m^3 = 157\,kg$ ; $2{,}0\,m / 10 = 0{,}2\,m = 200\,mm$.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $m = \rho V$ | (kg/m³) × m³ | kg ✓ |
| $P = m g$ | kg × m/s² | N ✓ |
| $L_{maq} = eL$ | 1 × m | m ✓ |
| $\tau = 100 n_{OK}/n$ | 1 × 1 | % ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Besoin + CdCF<br/>(ch. 1)"] --> B["Représentations<br/>(ch. 4)"]
    B --> C["Projet : planning,<br/>maquette, recette (ch. 10)"]
    D["Programme validé<br/>(ch. 9)"] --> C
    C --> E["Voie technologique<br/>du lycée (2de, 1re, Tle)"]
```

Ce chapitre conclut le parcours 3e : le besoin (ch. 1), les chaînes (ch. 2-3), les représentations (ch. 4), les matériaux (ch. 5), l'énergie (ch. 6), l'information (ch. 7-8), la programmation (ch. 9) servent tous à conduire un projet réel.

# Exemple travaillé

**Planning et recette du projet « cellule de palettisation ».** Les 4 phases durent 2, 3, 3 et 2 semaines ; le trimestre fait 12 semaines. La recette compte 20 essais, dont 19 réussis ; le seuil de conformité est 90 %. Calculer la durée totale, la marge, le taux de conformité et conclure.

**Étape 1, durée totale.** On somme les phases :

$$T = 2 + 3 + 3 + 2 = 10\,semaines$$

**Étape 2, marge.** $\text{marge} = 12 - 10 = 2\,semaines$ : le projet tient dans le trimestre.

**Étape 3, taux de conformité.**

$$\tau = \frac{19}{20} \times 100 = 95\,\%$$

**Étape 4, conclusion.** $95\,\% \geq 90\,\%$ : **recette conforme**, le prototype est validé. Les 2 semaines de marge serviront aux corrections éventuelles.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
phases = [2, 3, 3, 2]
T = sum(phases)
print("planning :", phases, "-> T =", T, "sem ; trimestre = 12 sem ; marge =", 12 - T, "sem")
print("recette : 19/20 essais OK -> taux =", fr(19 / 20 * 100, 1), "% >= 90 % -> conforme")
```

**Sur le planning.**

- **Barres.** Chaque phase occupe sa durée sur l'axe des semaines (0 à 12).
- **Limite.** La ligne pointillée à 12 semaines : le projet s'arrête à 10, marge 2 semaines.
- **Interprétation.** Un planning se lit comme une recette : la « marge » est le temps de sécurité.

**Étape 5, interpréter.** La recette chiffrée (95 %) remplace l'impression « ça marche » : c'est la validation du CdCF, critère par critère (voir le tableau de recette plus haut).

# Pièges classiques

> **Piège 1 — Marge négative cachée.** Une marge de −1 semaine signifie que le projet déborde : il faut recouper une phase. **Détection** : marge = exigé − mesuré, et conforme si ≥ 0.

> **Piège 2 — Inverser l'échelle.** À l'échelle 1/10, la maquette est **10 fois plus petite** : $L_{maq} = L/10$, pas $L \times 10$. **Détection** : 2,0 m → 0,2 m = 200 mm.

> **Piège 3 — Taux de conformité en oubliant le ×100.** 19/20 = 0,95, soit 95 %, pas 0,95 %. **Détection** : le taux s'exprime en %.

> **Piège 4 — Masse et poids confondus.** $m = \rho V$ donne des kg (masse) ; le poids est $P = m g$ en N. **Détection** : kg ≠ N.

> **Piège 5 — Recette sans critère chiffré.** « Ça a l'air bien » n'est pas une recette : chaque critère du CdCF a une mesure et une marge. **Détection** : un tableau exigé / mesuré / marge / conforme.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Durée d'un planning

Quatre phases durent 2, 3, 3 et 2 semaines. Durée totale ? Marge sur un trimestre de 12 semaines ?

**Solution.** $T = 2+3+3+2 = 10$ semaines ; marge $= 12 - 10 = 2$ semaines.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("planning total =", 2 + 3 + 3 + 2, "sem ; marge =", 12 - 10, "sem")
```

::: demonstration
**Données.** Durées $t_i$ (sem), durée max $T_{max}$.
**On cherche.** $T$ et la marge.
**Raisonnement.** $T = \sum t_i$ ; marge $= T_{max} - T$.
**Conclusion.** $T = \sum t_i$ ; conforme si $T \leq T_{max}$. Analyse d'unités : sem ✓.
:::

## Exercice 2 (×2) — Marge d'un critère de cadence

Le CdCF exige une cadence d'au moins 6 cartons/min ; la mesure donne 5,5 cartons/min. Calculer la marge et conclure.

**Solution.** Critère « au moins 6 cartons/min » : conforme $\iff g \geq 6$. Ici $g = 5{,}5 < 6$ : **non conforme**. Marge $= g - G_{min} = 5{,}5 - 6 = -0{,}5$ cartons/min (négative = non conforme). Le projet doit être corrigé.

::: demonstration
**Données.** Critère $G \geq G_{min}$, mesure $g$.
**On cherche.** La marge et la conformité.
**Raisonnement.** conforme $\iff g \geq G_{min}$ ; marge $= G_{min} - g$ (négative si non conforme).
**Conclusion.** marge $= G_{min} - g \geq 0 \iff$ conforme. Analyse d'unités : unité de $G$ ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("marge cadence = mesuré - exigé = 5,5 - 6 =", fr(5.5 - 6, 1), "cartons/min ; marge < 0 -> non conforme")
```

## Exercice 3 (×2) — Masse et poids du châssis

Le châssis en acier a un volume $V = 0{,}020\,m^3$ et l'acier a $\rho = 7850\,kg/m^3$. Calculer sa masse $m$ puis son poids $P = m g$ ($g = 9{,}81\,m/s^2$).

**Solution.** $m = 0{,}020 \times 7850 = 157\,kg$ ; $P = 157 \times 9{,}81 = 1540{,}17\,N \approx 1540\,N$ (valeur approchée).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m = 0.020 * 7850
print("masse châssis = V x rho = 0,020 m3 x 7850 kg/m3 =", fr(m, 0), "kg ; poids P = m g =", fr(m * 9.81, 2), "N")
```

::: demonstration
**Données.** $V$ (m³), $\rho$ (kg/m³), $g$ (m/s²).
**On cherche.** $m$, $P$.
**Raisonnement.** $m = \rho V$ ; $P = m g$.
**Conclusion.** $m = \rho V$ (kg), $P = \rho V g$ (N). Analyse d'unités : (kg/m³)×m³ = kg ; kg×m/s² = N ✓.
:::

## Exercice 4 (×3) — Taux de conformité d'une recette

Sur 20 essais, 19 réussissent. Calculer le taux de conformité et conclure avec un seuil de 90 %.

**Solution.** $\tau = 19/20 \times 100 = 95\,\% \geq 90\,\%$ : conforme.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("taux = 100 x 19/20 =", fr(100 * 19 / 20, 1), "% ; conforme si >= 90 % :", 100 * 19 / 20 >= 90)
```

::: demonstration
**Données.** $n_{OK}$ essais réussis sur $n$ essais, seuil $s$.
**On cherche.** $\tau$ et la conformité.
**Raisonnement.** $\tau = 100 \, n_{OK}/n$ ; conforme $\iff \tau \geq s$.
**Conclusion.** $\tau = 100 n_{OK}/n$ %. Analyse d'unités : 1 × 100 = % ✓.
:::

## Exercice 5 (×3) — Dimensions d'une maquette au 1/10

La cellule fait $2{,}0\,m \times 1{,}5\,m$. Quelles dimensions (en mm) sur une maquette à l'échelle 1/10 ?

**Solution.** $2{,}0\,m = 2000\,mm$ → $2000/10 = 200\,mm$ ; $1{,}5\,m = 1500\,mm$ → $150\,mm$. Maquette : $200\,mm \times 150\,mm$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("maquette 1/10 : 2,0 m ->", fr(2000 / 10, 0), "mm ; 1,5 m ->", fr(1500 / 10, 0), "mm")
```

::: demonstration
**Données.** $L$ (m), échelle $e$.
**On cherche.** $L_{maq}$ en mm.
**Raisonnement.** $L_{maq} = eL$ (m) ; conversion $1\,m = 1000\,mm$.
**Conclusion.** $L_{maq} = 1000 e L$ (mm). Analyse d'unités : m × 1000 = mm ✓.
:::

## Exercice 6 (×4) — Pivot SI : conversions du projet

Convertir en unités SI : $0{,}2\,m$ en mm ; $3{,}0\,m^2$ en cm² ; $157\,kg$ en g ; et calculer le poids du châssis en N. Rappeler $1\,m^2 = 10^4\,cm^2$.

**Solution.** $0{,}2\,m = 200\,mm$ ; $3{,}0\,m^2 = 30\,000\,cm^2$ ; $157\,kg = 157\,000\,g$ ; $P = 157 \times 9{,}81 = 1540{,}17\,N \approx 1540\,N$ (valeur approchée).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("0,2 m =", fr(0.2 * 1000, 0), "mm ; 3,0 m2 =", format(int(3.0 * 1e4), ",d").replace(",", " "), "cm2 ; 157 kg =", format(157000, ",d").replace(",", " "), "g")
```

::: demonstration
**Données.** Longueurs, surfaces, masses usuelles.
**On cherche.** Les équivalents SI.
**Raisonnement.** $1\,m = 1000\,mm$ ; $1\,m^2 = 10^4\,cm^2$ ; $1\,kg = 1000\,g$ ; $P = m g$.
**Conclusion.** Conversions par puissances de 10. Analyse d'unités : mm, cm², g, N ✓.
:::

## Exercice 7 (×5) — Généralisation littérale : le modèle du projet

Donner littéralement : la marge d'un critère ; la durée totale d'un planning de $p$ phases de durées $t_i$ ; la longueur à l'échelle $e$ ; le taux de conformité. Application : retrouver l'exemple travaillé (marge 2 sem, taux 95 %, maquette 200 mm). Ouvrir vers la 2de (voie technologique) : le projet industriel y ajoute la fabrication en série et la qualité.

**Solution.** marge $= G_{exigée} - g$ ; $T = \sum_{i=1}^{p} t_i$ ; $L_{maq} = eL$ ; $\tau = 100 n_{OK}/n$. Application : marge $= 12-10 = 2$ sem ; $\tau = 95\,\%$ ; $2000/10 = 200\,mm$ ✓. **Ouverture** : en voie technologique, le CdCF inclut la série (coût unitaire, cadence de production).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def marge(G_ex, g):
    return G_ex - g
def echelle(Lx, e):
    return Lx * e
print("marge(600, 240) =", marge(600, 240), "s ; L_maquette = 2,0 m / 10 =", fr(echelle(2.0, 0.1), 1), "m =", fr(echelle(2.0, 0.1) * 1000, 0), "mm")
```

::: demonstration
**Données.** $G_{exigée}$, $g$, $t_i$, $L$, $e$, $n_{OK}$, $n$.
**On cherche.** Le modèle complet du projet.
**Raisonnement.** Définitions : marge, somme des durées, échelle, taux.
**Conclusion.** marge $= G_{ex} - g$ ; $T = \sum t_i$ ; $L_{maq} = eL$ ; $\tau = 100 n_{OK}/n$. Analyse d'unités : unité de $G$, sem, m, % ✓.
:::

# Ce qu'il faut retenir

- Projet = **étude (CdCF) → conception/maquette → prototype → recette**.
- Marge d'un critère : $\text{marge} = G_{exigée} - g \geq 0 \iff$ conforme.
- Planning : $T = \sum t_i$ ; marge $= T_{max} - T$. Maquette : $L_{maq} = eL$ (échelle 1/10 → 2,0 m donne 200 mm).
- Recette : $\tau = 100 \, n_{OK}/n$ % (seuil 90 %). Masse $m = \rho V$ (kg) ; poids $P = m g$ (N).
- Conversions SI : m ↔ mm (×1000), m² ↔ cm² (×10⁴), kg ↔ g (×1000).

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Vérifier un critère du CdCF | marge $= G_{exigée} - g \geq 0$ | unité de $G$ | Exemple, ex. 2 |
| Planifier | $T = \sum t_i$ ; marge $= T_{max} - T$ | sem | Exemple, ex. 1 |
| Maquette à l'échelle | $L_{maq} = eL$ | m, mm | Ex. 5 |
| Recette | $\tau = 100 n_{OK}/n$ % | % | Ex. 4 |
| Masse / poids d'une pièce | $m = \rho V$ ; $P = m g$ | kg, N | Ex. 3, 6 |
| Conversions SI | ×1000 (m→mm, kg→g), ×10⁴ (m²→cm²) | — | Ex. 6 (pivot) |

# Ressources et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Enseignements technologiques au lycée (voie techno)](https://eduscol.education.gouv.fr/4368/enseigner-au-lycee-generaltechnologique)
- [Unités SI : mètre, kilogramme, seconde (BIPM)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Cours — projet technique, maquette, échelle, recette (recherche YouTube)](https://www.youtube.com/results?search_query=technologie+3eme+projet+technique+maquette+%C3%A9chelle+cahier+des+charges)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
