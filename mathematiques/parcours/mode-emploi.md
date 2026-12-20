---
titre: Les fils rouges : mode d'emploi
niveau: debutant-avance
tags: [parcours, fils rouges, progression]
ordre: 1
resume: Apprendre les maths de la 3ème au BUT GMP par sept fils rouges : le principe, la carte globale et la façon de valider une notion.
---

Progression mathématique complète organisée en **7 fils rouges**, de la 3ème au BUT Génie Mécanique et Productique. Un dernier cours, au BAC+4, mène aux éléments finis.

Chaque cours est écrit en **Markdown**, affiche les **formules en KaTeX** et les **schémas en Mermaid**.
Chaque notion est visualisée (schéma de ce qu'elle *représente*), reliée à ses prérequis et à ses extensions, et ancrée par un **exercice pivot** concret de mécanique/productique.


# Le principe de validation d'une notion

Une notion n'est acquise que si les 4 conditions sont remplies :

1. **Savoir la calculer** (formules, calcul littéral) ;
2. **Savoir la dessiner** (un schéma de ce que la formule *représente*) ;
3. **Savoir la relier** (de quels prérequis elle est l'extension, vers quelle extension elle mène) ;
4. **Avoir fait son exercice pivot** (un exercice concret de GMP où la notion sert vraiment).


# Les 7 fils rouges

| # | Fil rouge | Idée directrice | Aboutissement GMP |
|---|---|---|---|
| 1 | **Linéarité & modélisation** | Décrire comment une grandeur dépend d'une autre | Équations différentielles, ajustement de courbes, calcul de coûts |
| 2 | **Géométrie & vecteurs** | Situer, orienter, transformer des objets | Torseurs, statique, changements de repères, CFAO |
| 3 | **Trigonométrie & angles** | Tourner, projeter, décomposer un mouvement | Transmissions, vibrations, courbes de Bézier |
| 4 | **Incertitude & statistiques** | Mesurer et décider avec des données imparfaites | Métrologie, tolérancement statistique, MSP, fiabilité |
| 5 | **Logique & algorithmique** | Rendre un calcul exécutable par une machine | Programmation, automatismes, industrialisation |
| 6 | **Graphes & réseaux** | Dessiner les relations d'un système pour l'optimiser | Ordonnancement, plan de production, stocks, dimensionnement des postes |
| 7 | **Du plan à la pièce** | Tenir une tolérance et prouver qu'elle est tenue malgré l'incertitude | Ajustements, réception des pièces, MMT, tolérancement géométrique, rugosité |

Détail et chaînes complètes : [Les 7 fils rouges, maillon par maillon](fils-rouges.md).

# Carte globale de la progression

```mermaid
flowchart TB
    subgraph P1["Palier 1 · 3ème → 2nde"]
        A1["Proportionnalité<br/>pourcentages, échelles"]
        A2["Fonctions<br/>lecture graphique"]
        A3["Pythagore · Thalès"]
        A4["Repères · coordonnées"]
        A5["Vecteurs : somme,<br/>colinéarité"]
        A6["Cosinus angle aigu"]
        A7["Stats descriptives<br/>moyenne, médiane"]
        A8["Probabilités simples"]
        A9["Calcul littéral<br/>équations"]
        A10["Algorithmique :<br/>variables, boucles"]
    end

    subgraph P2["Palier 2 · 2nde →<br/>Terminale"]
        B1["Dérivation"]
        B2["Suites → limites"]
        B3["Exponentielle ·<br/>logarithme"]
        B4["Intégrales"]
        B5["Produit scalaire<br/>géométrie de l'espace"]
        B6["Radians · cercle trigo"]
        B7["Complexes : forme<br/>exponentielle"]
        B8["Matrices : intro"]
        B9["Loi binomiale"]
        B10["Probas conditionnelles"]
        B11["Algorithmique :<br/>fonctions, listes"]
    end

    subgraph P3["Palier 3 · BUT GMP —<br/>ressources du BUT"]
        C1["R1.03 · Dérivées et<br/>différentielles (S1)"]
        C2["R1.03 · Loi normale,<br/>estimation, tests (S1)"]
        C3["R2.04 · Calcul<br/>intégral (S2)"]
        C4["R2.04 · Algèbre<br/>linéaire (S2)"]
        C5["R3.04 · Plusieurs<br/>variables,<br/>incertitudes (S3)"]
        C6["Courbes,<br/>CAO-FAO (2e année)"]
        C7["Via les ressources<br/>utilisatrices :<br/>torseurs, MSP, fiabilité"]
    end

    A1 --> A2
    A9 --> A2
    A3 --> A4 --> A5
    A6 --> B6
    A7 --> A8
    A10 --> B11

    A2 --> B1 --> B4 --> C3
    A2 --> B2 --> C3
    B1 --> B3 --> B7
    A5 --> B5 --> B8 --> C4
    A7 --> B9 --> C2
    B10 --> C2
    B11 --> C6
    B6 --> B7 --> C4
    B8 --> C7
    C4 --> C7
    B4 --> C6
    C1 --> C5
    C3 --> C5
    C2 --> C7
```

# Comment lire un palier

Chaque fichier de palier contient, pour chaque notion :

- **Prérequis** : les notions d'où elle *vient* (liens internes) ;
- **Extension** : vers quoi elle *mène* (palier suivant) ;
- **Application GMP** : où elle sert dans le métier ;
- **Formule clé** : en KaTeX ;
- **Schéma signature** : le schéma qui la représente ;
- **Exercice pivot** : l'exercice concret qui valide la notion.

Sur le site, chaque fil rouge est un chapitre de la matière Mathématiques, et ses cours y sont rangés dans l'ordre du fil, de la 3ème au BUT : la classe de chaque cours est sa première étiquette. Les pages de progression de ce chapitre « Parcours » relient les cours entre eux, palier par palier.
