---
titre: Progression en résistance des matériaux, du BAC+1 au BAC+5
niveau: avance-expert
tags: [parcours, progression, but-gmp, licence, master, ingenieur]
ordre: 1
resume: Les 28 cours de résistance des matériaux rangés par année d'études, avec le programme officiel de chaque palier : BUT GMP, licence et master Mécanique, diplôme d'ingénieur du Cnam.
---

> Une seule histoire relie tous les cours : la **potence de levage d'atelier** (poteau tube, bras IPE 180, palan de 500 kg). Chaque palier reprend les valeurs déjà calculées et les pousse plus loin, de la contrainte de traction au calcul par éléments finis.

Les programmes cités : programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) ; Licence Mécanique (RNCP38977) ; Master Mécanique (RNCP38682) ; diplôme d'ingénieur du Cnam, spécialité mécanique (CYC9403A, RNCP 42534). Licence, master et diplôme d'ingénieur sont des référentiels de compétences : chaque établissement fixe le détail de ses cours.

# Les six fils rouges

```mermaid
flowchart TB
    F1["Fil 1 · Bases<br/>BAC+1"] --> F2["Fil 2 · Flexion<br/>BAC+1 à 2"]
    F2 --> F3["Fil 3 · Composées<br/>BAC+2 à 3"]
    F3 --> F4["Fil 4 · Stabilité, énergie<br/>BAC+2 à 4"]
    F4 --> F5["Fil 5 · Fatigue<br/>BAC+3 à 4"]
    F5 --> F6["Fil 6 · Éléments finis<br/>BAC+4 à 5"]
```

# BAC+1

Première année de BUT GMP : la ressource R2.02 « Dimensionnement des structures » pose le modèle poutre et les sollicitations simples.

| Cours | Fil | Programme | Repère |
|---|---|---|---|
| [Hypothèses de la RDM et modèle poutre](../fil-1-bases/hypotheses-modele-poutre.md) | 1 · Bases | BUT GMP | ressource R2.02 |
| [Torseur de cohésion : ce qui se passe à l'intérieur d'une poutre](../fil-1-bases/torseur-cohesion.md) | 1 · Bases | BUT GMP | ressource R2.02 |
| [Contrainte, déformation et essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md) | 1 · Bases | BUT GMP | ressource R2.02 |
| [Traction et compression : dimensionner une pièce tendue](../fil-1-bases/traction-compression.md) | 1 · Bases | BUT GMP | ressource R2.02 |
| [Cisaillement : axes, goupilles et découpage](../fil-1-bases/cisaillement.md) | 1 · Bases | BUT GMP | ressource R2.02 |
| [Torsion des arbres circulaires](../fil-1-bases/torsion.md) | 1 · Bases | BUT GMP | ressource R3.02 |
| [Efforts tranchants et moments fléchissants : les diagrammes d'une poutre](../fil-2-flexion/efforts-tranchants-moments-flechissants.md) | 2 · Flexion | BUT GMP | ressource R2.02 |
| [Moments quadratiques : la forme de la section compte](../fil-2-flexion/moments-quadratiques.md) | 2 · Flexion | BUT GMP | ressource R3.02 |
| [Contraintes normales en flexion : choisir un profilé](../fil-2-flexion/contraintes-flexion.md) | 2 · Flexion | BUT GMP | ressource R3.02 |

# BAC+2

Deuxième année de BUT : la ressource R3.02 « Dimensionnement des Structures » ajoute la flèche, le cisaillement en flexion, les sollicitations composées et les treillis.

| Cours | Fil | Programme | Repère |
|---|---|---|---|
| [Déformée et flèche d'une poutre](../fil-2-flexion/deformee-fleche.md) | 2 · Flexion | BUT GMP | ressource R3.02 |
| [Cisaillement en flexion : la formule de Jourawski](../fil-2-flexion/cisaillement-flexion.md) | 2 · Flexion | BUT GMP | ressource R3.02 |
| [Flexion composée et flexion déviée](../fil-3-composees/flexion-traction-deviee.md) | 3 · Composées | BUT GMP | ressource R3.02 |
| [Flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md) | 3 · Composées | BUT GMP | ressource R3.02 |
| [Treillis plans : calculer les efforts dans les barres](../fil-4-stabilite-energie/treillis-plans.md) | 4 · Stabilité, énergie | BUT GMP | ressource R2.02 |

# BAC+3

Fin du BUT (R3.02 en approfondissement, R5.02, R6.01) ou licence Mécanique : état de contrainte, critères, flambement, hyperstatisme, concentrations de contraintes.

| Cours | Fil | Programme | Repère |
|---|---|---|---|
| [État de contrainte plan et cercle de Mohr](../fil-3-composees/etat-contrainte-cercle-mohr.md) | 3 · Composées | Licence Mécanique | bloc BC06 |
| [Critères de limite élastique : Tresca et von Mises](../fil-3-composees/criteres-tresca-von-mises.md) | 3 · Composées | Licence Mécanique | bloc BC06 |
| [Flambement des poutres comprimées](../fil-4-stabilite-energie/flambement.md) | 4 · Stabilité, énergie | BUT GMP | ressource R3.02 |
| [Poutres hyperstatiques](../fil-4-stabilite-energie/poutres-hyperstatiques.md) | 4 · Stabilité, énergie | BUT GMP | ressource R5.02 |
| [Concentrations de contraintes](../fil-5-fatigue/concentrations-contraintes.md) | 5 · Fatigue | BUT GMP | ressources R2.02 et R6.01 |

# BAC+4

Master Mécanique (bloc BC05) ou école d'ingénieurs : méthodes énergétiques, fatigue, élasticité en 3D et premiers éléments finis.

| Cours | Fil | Programme | Repère |
|---|---|---|---|
| [Énergie de déformation, théorèmes de Castigliano et de Ménabréa](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) | 4 · Stabilité, énergie | Master Mécanique | bloc RNCP38682BC05 |
| [Fatigue des métaux et courbe de Wöhler](../fil-5-fatigue/fatigue-wohler.md) | 5 · Fatigue | Master Mécanique | bloc RNCP38682BC05 |
| [Contrainte moyenne et cumul du dommage, Haigh, Goodman, Miner](../fil-5-fatigue/haigh-goodman-miner.md) | 5 · Fatigue | Master Mécanique | bloc RNCP38682BC05 |
| [Élasticité en trois dimensions](../fil-6-elements-finis/elasticite-3d.md) | 6 · Éléments finis | Master Mécanique | bloc RNCP38682BC05 |
| [Éléments finis de barre : matrice de rigidité, assemblage et treillis](../fil-6-elements-finis/elements-finis-barres.md) | 6 · Éléments finis | Master Mécanique | bloc RNCP38682BC05 |
| [Éléments finis de poutre, fonctions d'Hermite et matrice de rigidité](../fil-6-elements-finis/elements-finis-poutres.md) | 6 · Éléments finis | Master Mécanique | bloc RNCP38682BC05 |
| [Vibrations des poutres, masse équivalente et matrice de masse](../fil-6-elements-finis/vibrations-poutres.md) | 6 · Éléments finis | Master Mécanique | bloc RNCP38682BC05 |

# BAC+5

Fin de master ou d'école d'ingénieurs (Cnam CYC9403A) : éléments finis plans et comportement au-delà du linéaire.

| Cours | Fil | Programme | Repère |
|---|---|---|---|
| [Éléments finis plans, le triangle à déformation constante](../fil-6-elements-finis/elements-finis-plans.md) | 6 · Éléments finis | Master Mécanique | bloc RNCP38682BC05 |
| [Au-delà du linéaire, plasticité, effet P-Δ et méthode de Newton-Raphson](../fil-6-elements-finis/au-dela-lineaire.md) | 6 · Éléments finis | Ingénieur Cnam | unité MEC242 |

# Ressources

- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](ressources.md)
