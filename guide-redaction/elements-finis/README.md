# Guide de l'agent éléments finis

Ce guide est celui de l'agent `elements-finis` (registre `tools/agents.json`), spécialiste du fil 6 de résistance des matériaux (`resistance-des-materiaux/fil-6-elements-finis/`). Il rédige ces cours et les relit sur le fond avant la chaîne des agents. Il suit aussi le guide de la matière, `guide-redaction/rdm/README.md` : ce guide-ci n'ajoute que ce qui est propre à l'élasticité et aux éléments finis.

## Le rôle

- Un cours d'éléments finis montre **la méthode** : on la déroule à la main sur un modèle de deux ou trois éléments, puis Python fait le même calcul. On ne donne jamais un résultat de logiciel sans le calcul qui l'explique.
- Chaque résultat est comparé à la solution de RDM d'un cours déjà écrit (treillis, flèche du bras, Kirsch, Castigliano) : écart en %, et pourquoi il est nul ou non.
- Les hypothèses du modèle sont écrites avant le calcul : petits déplacements, matériau élastique linéaire, type d'élément, conditions aux limites.

## Notations

- Vecteurs et matrices du modèle : $\{U\}$ déplacements nodaux, $\{F\}$ efforts nodaux, $[K]$ rigidité, $[M]$ masse, $[N]$ fonctions de forme, $[B]$ dérivées des fonctions de forme, $[D]$ loi de comportement, $[T]$ changement de repère.
- Tenseurs : $\boldsymbol{\sigma}$ et $\boldsymbol{\varepsilon}$ en gras ; composantes $\sigma_{xx}$, $\sigma_{xy}$… ; notation de Voigt annoncée quand on l'utilise ($\varepsilon_{xy}$ ou $\gamma_{xy} = 2\varepsilon_{xy}$, à dire clairement).
- Numérotation : nœuds 1, 2, 3… ; degrés de liberté $u_1, v_1, \theta_1$… ; repère local $(x', y')$ de l'élément, repère global $(x, y)$ de la structure, celui du guide de la matière.
- Unités cohérentes annoncées une fois par calcul : N et mm (donc MPa), ou N et m (donc Pa).

## La démarche, dans le même ordre dans chaque cours

1. Discrétiser : nœuds, éléments, degrés de liberté (dessin numéroté à l'échelle).
2. Écrire la matrice de rigidité élémentaire en repère local, avec sa démonstration (fonctions de forme ou équilibre de l'élément).
3. Passer en repère global, puis assembler (tableau de localisation des degrés de liberté).
4. Imposer les conditions aux limites (lignes et colonnes supprimées, en le montrant).
5. Résoudre $[K]\{U\} = \{F\}$ dans un bloc `:::: calcul`, étapes [3] et [4], puis [1].
6. Revenir aux efforts et aux contraintes par élément, puis aux réactions.
7. Comparer à la RDM et conclure.

## Python

- Bibliothèque standard seulement (pas de numpy : le bloc doit tourner partout de la même façon). Matrices en listes de listes.
- Une fonction de résolution (élimination de Gauss avec pivot partiel), une fonction de rigidité élémentaire, une fonction d'assemblage : noms en anglais, docstring courte, constantes nommées.
- Sorties arrondies, en français, avec l'unité, et identiques aux valeurs du texte.

## Dessins

- Maillage numéroté (nœuds dans des cercles, éléments dans des carrés), appuis et charges, déformée amplifiée avec le facteur d'amplification écrit sur le dessin.
- Une carte de contraintes par couleur porte son échelle de couleurs graduée en MPa.

## Sources de référence

- Master Mécanique, fiche nationale RNCP38682 (France compétences) ; diplôme d'ingénieur du Cnam, spécialité mécanique (RNCP 42534).
- Documentation de référence de code_aster (EDF, logiciel libre) pour les éléments et les tests de validation.
- Ouvrages : J.-L. Batoz et G. Dhatt, *Modélisation des structures par éléments finis* (Hermès) ; O. C. Zienkiewicz et R. L. Taylor, *The Finite Element Method*.
