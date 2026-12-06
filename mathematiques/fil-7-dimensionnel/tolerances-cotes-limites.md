---
titre: Cotes limites et tolérances : ce que le plan promet
niveau: debutant
classe: Seconde
tags: [seconde, tolérances, cotes limites, écarts, ajustement, ISO 286, dessin de définition]
ordre: 1
resume: Une cote de plan n'est jamais une valeur exacte : c'est un intervalle. On lit la cote nominale et ses deux écarts, on en tire les cotes limites et la tolérance, puis le jeu entre un arbre et son alésage.
---

> **Fil rouge 7 (du plan à la pièce)** · **Point de départ du fil** · **Vient de** : [proportionnalité et nombres décimaux](../fil-1-linearite/proportionnalite-fonctions.md) (fil 1) · **Sert à** : [chaînes de cotes](chaine-de-cotes-extremes-rss.md) (Tle), [incertitude de mesure](incertitude-gum-budget.md) (BUT), [décision de conformité](decision-conformite-capabilite-mesure.md) (BUT), [capabilité](../fil-4-statistiques/msp-capabilite.md) (fil 4)

# Ce que la notion représente

## Un intervalle, pas une valeur

Aucune machine ne fabrique deux pièces exactement identiques : l'outil s'use, la matière chauffe, la mesure elle-même hésite au micromètre près. Un dessin de définition ne demande donc **jamais** une valeur exacte. Quand il porte « Ø 50 g6 », il ne dit pas « 50,000 mm » : il dit « le diamètre réel devra rester entre 49,975 et 49,991 mm ».

Cet intervalle est un **contrat** entre le bureau d'études, qui sait ce dont la pièce a besoin pour fonctionner, et l'atelier, qui doit le tenir. Plus l'intervalle est étroit, plus la pièce coûte cher à fabriquer et à contrôler.

![1. Un arbre coté Ø 50 g6 : diamètre entre 49,975 et 49,991 mm. 2. Le même intervalle agrandi autour de la ligne zéro 50,000 : écart supérieur −9 µm, écart inférieur −25 µm, tolérance 16 µm](img/tol-cote.svg)

::: facile
Une machine fait des pièces un peu différentes.
Le dessin donne donc un **intervalle** pour chaque cote.
La pièce est bonne si sa cote est dans l'intervalle.
Un intervalle étroit rend la pièce plus chère.
:::

## Une nominale et deux écarts

Une cote se lit en trois morceaux :

- la **cote nominale**, valeur de référence du plan, ici 50 mm ;
- l'**écart supérieur** $es$, qui dit de combien on peut monter au plus par rapport à la nominale ;
- l'**écart inférieur** $ei$, qui dit de combien on peut descendre au plus.

Les écarts ont un **signe**. Pour Ø 50 g6, les deux écarts sont négatifs (−0,009 et −0,025) : tout l'intervalle est **sous** 50 mm. C'est voulu : cet arbre doit tourner librement dans un alésage de 50 mm.

```mermaid
flowchart TB
    N["Cote nominale<br/>50,000"] --> S["Écart supérieur<br/>es = −0,009"]
    N --> I["Écart inférieur<br/>ei = −0,025"]
    S --> M["Cote max<br/>49,991"]
    I --> P["Cote min<br/>49,975"]
    M --> T["Tolérance<br/>T = 16 µm"]
    P --> T
```

::: facile
Une cote a 3 parties.
La **cote nominale** est la valeur de référence.
L'**écart supérieur** dit de combien on peut monter.
L'**écart inférieur** dit de combien on peut descendre.
Les écarts peuvent être positifs ou négatifs.
:::

## Le vocabulaire

| Terme | Signification | Exemple (Ø 50 g6) |
|---|---|---|
| cote nominale | valeur de référence écrite sur le plan | 50,000 mm |
| écart supérieur $es$ | cote max moins nominale | −0,009 mm |
| écart inférieur $ei$ | cote min moins nominale | −0,025 mm |
| cotes limites | bornes de l'intervalle accepté | 49,975 et 49,991 mm |
| tolérance $T$ | largeur de l'intervalle | 0,016 mm = 16 µm |
| ajustement | couple de tolérances d'un alésage et d'un arbre | H7/g6 |
| jeu | alésage moins arbre, quand il est positif | de 9 à 50 µm pour H7/g6 |

> **À retenir** : une cote de plan est une cote nominale et deux écarts signés. Les cotes limites sont la nominale plus chaque écart ; la tolérance est la largeur de l'intervalle, l'écart supérieur moins l'écart inférieur.

# Les formules

## Les cotes limites

Chaque cote limite s'obtient en ajoutant un écart, avec son signe, à la cote nominale :

$$\text{cote}_{\max} = \text{nominale} + es$$

$$\text{cote}_{\min} = \text{nominale} + ei$$

Pour un alésage Ø 50 H7, la norme ISO 286 donne $es = +0{,}025$ mm et $ei = 0$ :

$$\text{cote}_{\max} = 50 + 0{,}025 = 50{,}025 \text{ mm}$$

$$\text{cote}_{\min} = 50 + 0 = 50{,}000 \text{ mm}$$

**Ce que cela représente.** Sur le dessin, la ligne zéro est la nominale. L'écart supérieur est la flèche qui monte jusqu'au haut de la zone, l'écart inférieur celle qui va jusqu'au bas. Pour H7, le bas de la zone est posé sur la ligne zéro : un alésage H n'est jamais plus petit que la nominale.

## La tolérance

La tolérance est la largeur de l'intervalle :

$$T = \text{cote}_{\max} - \text{cote}_{\min} = es - ei$$

$$T_{H7} = 0{,}025 - 0 = 0{,}025 \text{ mm} = 25 \text{ µm}$$

$$T_{g6} = -0{,}009 - (-0{,}025) = 0{,}016 \text{ mm} = 16 \text{ µm}$$

**Ce que cela représente.** La tolérance est la hauteur du rectangle, pas sa position. Deux cotes peuvent avoir la même tolérance et des écarts très différents : 50 ± 0,008 et Ø 50 g6 ont toutes les deux une tolérance de 16 µm, mais la première est centrée sur 50 et la seconde est entièrement en dessous.

![Les écarts se lisent depuis la cote nominale : cote max = nominale + es, cote min = nominale + ei ; la tolérance est la largeur T = es − ei ; exemple Ø 50 H7 : es = +25 µm, ei = 0, T = 25 µm, cotes limites 50,000 et 50,025](img/tol-ecarts.svg)

## Le jeu d'un ajustement

Un arbre monté dans un alésage laisse un **jeu**, la différence des deux diamètres. Comme chaque diamètre varie dans son intervalle, le jeu varie aussi. Ses deux valeurs extrêmes sont les **pires cas** :

$$J_{\min} = \text{alésage}_{\min} - \text{arbre}_{\max}$$

$$J_{\max} = \text{alésage}_{\max} - \text{arbre}_{\min}$$

Pour l'ajustement H7/g6 de diamètre 50 :

$$J_{\min} = 50{,}000 - 49{,}991 = 0{,}009 \text{ mm} = 9 \text{ µm}$$

$$J_{\max} = 50{,}025 - 49{,}975 = 0{,}050 \text{ mm} = 50 \text{ µm}$$

**Ce que cela représente.** Les deux zones ne se chevauchent pas : la zone de l'arbre est entièrement sous celle de l'alésage. Le jeu minimal est l'écart entre le bas de l'alésage et le haut de l'arbre ; le jeu maximal va du haut de l'alésage au bas de l'arbre. Le jeu minimal est positif : l'arbre tourne toujours, quelles que soient les pièces tirées.

![Ajustement H7/g6 : la zone de l'alésage H7 va de 0 à +25 µm, celle de l'arbre g6 de −25 à −9 µm ; elles ne se chevauchent pas : jeu minimal 9 µm (alésage le plus petit, arbre le plus gros), jeu maximal 50 µm (alésage le plus grand, arbre le plus petit)](img/tol-jeu.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| nominale | cote de référence du plan | 50 mm |
| $es$ | écart supérieur, avec son signe | +0,025 (H7), −0,009 (g6) |
| $ei$ | écart inférieur, avec son signe | 0 (H7), −0,025 (g6) |
| $T = es - ei$ | tolérance, largeur de l'intervalle | 25 µm (H7), 16 µm (g6) |
| $J_{\min}$ | jeu des pièces les plus serrées | 9 µm |
| $J_{\max}$ | jeu des pièces les plus lâches | 50 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité,<br/>décimaux (fil 1)"] --> N["Cotes limites,<br/>tolérances (2nde)"]
    N --> C["Chaînes de cotes<br/>(Tle)"]
    N --> G["Incertitude<br/>de mesure (BUT)"]
    G --> D["Décision de<br/>conformité (BUT)"]
    S["Statistiques,<br/>capabilité (fil 4)"] --> D
```

Ce cours n'utilise que des additions de nombres décimaux signés, mais il pose le vocabulaire de tout le fil. Le maillon suivant, les [chaînes de cotes](chaine-de-cotes-extremes-rss.md), calcule le jeu quand il dépend de plusieurs pièces empilées, et non plus de deux seulement.

Ensuite viendra la mesure. Une pièce mesurée à 49,989 mm est-elle vraiment sous 49,991 ? La réponse dépend de l'[incertitude de mesure](incertitude-gum-budget.md), puis de la règle de [décision de conformité](decision-conformite-capabilite-mesure.md). Le fil 4 apporte les outils statistiques de la [capabilité](../fil-4-statistiques/msp-capabilite.md), qui dit si une machine tient la tolérance en série.

# Exemple travaillé

**L'ajustement d'un palier.** Un arbre de transmission Ø 50 g6 tourne dans un alésage Ø 50 H7. La norme donne pour g6 les écarts −0,009 et −0,025, et pour H7 les écarts +0,025 et 0. Quelles sont les cotes limites, les tolérances et les jeux extrêmes ?

**Étape 1, les cotes limites de l'arbre.**

$$\text{arbre}_{\max} = 50 - 0{,}009 = 49{,}991 \text{ mm}$$

$$\text{arbre}_{\min} = 50 - 0{,}025 = 49{,}975 \text{ mm}$$

**Étape 2, les cotes limites de l'alésage.**

$$\text{alésage}_{\max} = 50 + 0{,}025 = 50{,}025 \text{ mm}$$

$$\text{alésage}_{\min} = 50 + 0 = 50{,}000 \text{ mm}$$

**Étape 3, les tolérances.**

$$T_{\text{arbre}} = 49{,}991 - 49{,}975 = 0{,}016 \text{ mm} = 16 \text{ µm}$$

$$T_{\text{alésage}} = 50{,}025 - 50{,}000 = 0{,}025 \text{ mm} = 25 \text{ µm}$$

**Étape 4, le jeu le plus petit.** On prend l'alésage le plus petit et l'arbre le plus gros :

$$J_{\min} = 50{,}000 - 49{,}991 = 0{,}009 \text{ mm} = 9 \text{ µm}$$

**Étape 5, le jeu le plus grand.** On prend l'alésage le plus grand et l'arbre le plus petit :

$$J_{\max} = 50{,}025 - 49{,}975 = 0{,}050 \text{ mm} = 50 \text{ µm}$$

L'arbre tourne toujours librement (au moins 9 µm de jeu) sans jamais flotter (au plus 50 µm).

![Exemple : les deux pires cas de l'ajustement Ø 50 H7/g6, jeu agrandi ; 1. alésage le plus petit (50,000) et arbre le plus gros (49,991) : jeu 9 µm ; 2. alésage le plus grand (50,025) et arbre le plus petit (49,975) : jeu 50 µm](img/tol-graphe-ex.svg)

**Sur le graphe.** Le jeu est agrandi, mais dans la bonne proportion : à gauche, l'anneau blanc entre l'arbre bleu et l'alésage orange est fin, c'est le jeu de 9 µm ; à droite, il est un peu plus de cinq fois plus large, c'est le jeu de 50 µm. Toutes les autres paires de pièces donnent un anneau entre les deux.

# Pièges classiques

> **Piège classique** : oublier le signe de l'écart. L'écart −0,009 est **sous** la nominale : la cote max de Ø 50 g6 est 49,991, pas 50,009. Après le calcul, toujours vérifier que la cote min est plus petite que la cote max.

> **Piège n°2** : confondre tolérance et écart. Pour Ø 50 H7, les écarts sont 0 et +0,025 ; dire « tolérance 0 » est faux. La tolérance est une **largeur** : $T = es - ei = 25$ µm.

> **Piège n°3** : mélanger les unités. Le plan écrit les écarts en millimètres (0,025), l'atelier en parle en micromètres (25 µm), avec 1 mm = 1 000 µm. Écrire 0,25 mm au lieu de 0,025 mm multiplie la tolérance par dix.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire une cote symétrique

Un plan indique 60 ± 0,1. Donner les cotes limites et la tolérance. Une pièce mesurée à 60,15 mm est-elle bonne ?

**Solution**

Les deux écarts sont +0,1 et −0,1 :

$$\text{cote}_{\max} = 60 + 0{,}1 = 60{,}1 \text{ mm}$$

$$\text{cote}_{\min} = 60 - 0{,}1 = 59{,}9 \text{ mm}$$

$$T = 0{,}1 - (-0{,}1) = 0{,}2 \text{ mm}$$

La pièce mesure 60,15 mm, plus que 60,1 mm : elle est **hors tolérance**. Elle est trop grande, donc elle peut encore être reprise en usinage.

![Exercice 1 : la cote 60 ± 0,1 autorise de 59,9 à 60,1 mm (zone verte, tolérance 0,2 mm) ; la pièce mesurée à 60,15 mm est à droite de la zone : hors tolérance](img/tol-graphe-ex1.svg)

**Sur le graphe.** La zone verte va de 59,9 à 60,1, centrée sur la nominale 60. Le point rouge à 60,15 est à droite du bord de la zone, à mi-chemin de 60,2 : il dépasse de 0,05 mm.

## Exercice 2 — Trier trois arbres

Trois arbres Ø 50 g6 (écarts −0,009 et −0,025) sont mesurés : A à 49,989 mm, B à 49,973 mm et C à 49,981 mm. Lesquels sont bons ?

**Solution**

Les cotes limites sont 49,975 et 49,991 mm.

- A : $49{,}975 \leq 49{,}989 \leq 49{,}991$, il est bon.
- B : $49{,}973 < 49{,}975$, il est **trop petit** de 2 µm. Il est au rebut, car on ne peut pas remettre de la matière.
- C : $49{,}975 \leq 49{,}981 \leq 49{,}991$, il est bon.

L'arbre A est à $49{,}991 - 49{,}989 = 0{,}002$ mm du bord. Si l'instrument se trompe de 3 µm, A peut en réalité être hors tolérance : c'est la question de l'[incertitude de mesure](incertitude-gum-budget.md).

![Exercice 2 : zone g6 de 49,975 à 49,991 mm ; l'arbre A à 49,989 est dedans, à 2 µm du bord ; l'arbre B à 49,973 est sous la zone, trop petit ; l'arbre C à 49,981 est dedans](img/tol-graphe-ex2.svg)

**Sur le graphe.** Les deux points verts (C et A) sont dans la zone bleue ; le point rouge B est juste à gauche de son bord. Le petit trait orange montre les 2 µm qui séparent A du bord droit : à cette échelle, c'est un cheveu.

## Exercice 3 — Le jeu réel d'un palier (exercice pivot : montage d'un arbre)

Un carter de réducteur a été usiné : son alésage mesure 50,012 mm. On veut y monter un arbre avec un jeu d'au moins 0,005 mm.

1. Quel diamètre l'arbre ne doit-il pas dépasser ?
2. Un arbre Ø 50 g6 convient-il ?
3. Entre quelles valeurs le jeu réel sera-t-il avec un arbre g6 ?

![Exercice 3 : 1. le palier, un alésage usiné à 50,012 mm reçoit un arbre g6. 2. Diagramme des écarts : l'alésage réel est à +12 µm ; pour un jeu d'au moins 5 µm, l'arbre doit rester sous +7 µm ; la zone g6 (−25 à −9 µm) est bien dessous ; jeu réel de 21 à 37 µm](img/tol-graphe-ex3.svg)

**Solution**

1. Le jeu est l'alésage moins l'arbre ; pour qu'il vaille au moins 0,005 mm, l'arbre ne doit pas dépasser :

$$\text{arbre} \leq 50{,}012 - 0{,}005 = 50{,}007 \text{ mm}$$

2. Un arbre g6 mesure au plus 49,991 mm, moins que 50,007 mm : **tout arbre g6 convient**.

3. L'alésage est fixé à 50,012 mm ; seul l'arbre varie :

$$J_{\min} = 50{,}012 - 49{,}991 = 0{,}021 \text{ mm} = 21 \text{ µm}$$

$$J_{\max} = 50{,}012 - 49{,}975 = 0{,}037 \text{ mm} = 37 \text{ µm}$$

Le jeu réel est compris entre 21 et 37 µm, bien dans la plage prévue par le plan (9 à 50 µm). Le calcul du plan prend le pire cas sur les deux pièces ; une fois l'alésage connu, la plage se resserre.

**Sur le graphe.** La ligne orange de l'alésage est à +12 µm. La ligne rouge en tirets, 5 µm plus bas, à +7 µm, est la limite à ne pas dépasser pour l'arbre. Le rectangle g6 est bien en dessous. Les deux flèches vont de l'alésage au haut et au bas du rectangle : 21 µm en vert, 37 µm en violet.

# Ce qu'il faut retenir

- Une cote de plan est une cote nominale et deux écarts signés ; les cotes limites s'obtiennent en ajoutant chaque écart.
  - $\boldsymbol{\text{cote}_{\max} = \text{nominale} + es}$
  - $\boldsymbol{\text{cote}_{\min} = \text{nominale} + ei}$
- La tolérance est la largeur de l'intervalle, pas un écart.
  - $\boldsymbol{T = es - ei}$
- Un ajustement fixe le jeu entre un alésage et un arbre ; on calcule ses pires cas.
  - $\boldsymbol{J_{\min} = \text{alésage}_{\min} - \text{arbre}_{\max}}$
  - $\boldsymbol{J_{\max} = \text{alésage}_{\max} - \text{arbre}_{\min}}$
- Les tolérances se discutent en micromètres : 1 mm = 1 000 µm.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire une cote avec ses écarts | nominale + $es$, nominale + $ei$ | Les formules |
| Calculer une tolérance | $T = es - ei$ | Les formules |
| Calculer le jeu d'un ajustement | $J_{\min}$ et $J_{\max}$ par les pires cas | Exemple travaillé |
| Lire une cote ± | même écart au-dessus et au-dessous | Exercice 1 |
| Trier des pièces mesurées | comparer aux deux cotes limites | Exercice 2 |
| Garantir un jeu minimal | arbre ≤ alésage − jeu visé | Exercice 3 |

# Ressources et liens

- [Vidéos : cotation, tolérances et cotes limites (YouTube)](https://www.youtube.com/results?search_query=cotation+tol%C3%A9rance+cotes+limites+%C3%A9cart+sup%C3%A9rieur+inf%C3%A9rieur)
- [Vidéos : ajustements ISO H7/g6, jeu minimal et maximal (YouTube)](https://www.youtube.com/results?search_query=ajustement+H7+g6+jeu+mini+maxi)
- [Wikipédia, ajustement (mécanique)](https://fr.wikipedia.org/wiki/Ajustement_(m%C3%A9canique))
- [Cetiso, livret de cotation ISO-GPS](https://cetiso.fr/livret-iso-gps/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
