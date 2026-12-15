---
id: Timmy-MAT-DIM-TCOT-001
titre: Cotes limites et tolérances : ce que le plan promet
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, tolérances, cotes limites, écarts, ajustement, ISO 286, dessin de définition]
ordre: 1
resume: Une cote de plan n'est jamais une valeur exacte : c'est un intervalle. On lit la cote nominale et ses deux écarts, on en tire les cotes limites et la tolérance, puis le jeu entre un arbre et son alésage.
---

> **Fil rouge 7 (du plan à la pièce)** · **Point de départ du fil** · **Vient de** : [proportionnalité et nombres décimaux](../fil-1-linearite/proportionnalite-fonctions.md) (fil 1) · **Sert à** : [chaînes de cotes](chaine-de-cotes-extremes-rss.md) (Tle), [incertitude de mesure](incertitude-gum-budget.md) (BUT), [décision de conformité](decision-conformite-capabilite-mesure.md) (BUT), [capabilité](../fil-4-statistiques/msp-capabilite.md) (fil 4)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · nombres et calculs : intervalles de ℝ, appartenance d'un réel à un intervalle, distance entre deux réels, inéquation |x − a| ≤ r et intervalle [a − r ; a + r], somme d'inégalités, produit d'une inégalité par un réel négatif · les tolérances ISO 286 (H7, g6) sont un repère technique de l'atelier, hors programme

# Ce que la notion représente

## Un intervalle, pas une valeur

Aucune machine ne fabrique deux pièces exactement identiques. L'outil s'use, la matière chauffe, la mesure elle-même hésite au micromètre près. Un dessin de définition ne demande donc **jamais** une valeur exacte.

<!-- zone-niveau cote-intervalle : 3ème → Seconde -->
::: niveau 3ème
Quand il porte « Ø 50 g6 », il ne dit pas « 50,000 mm ». Il dit : le diamètre réel $d$ de l'arbre, en millimètres, devra être **compris entre 49,975 et 49,991**, ces deux valeurs étant acceptées. On l'écrit avec deux inégalités : $49{,}975 \leq d \leq 49{,}991$, où le signe $\leq$ se lit « inférieur ou égal à ».

- **Exemple.** Un arbre de 49,981 mm est bon : 49,981 est plus grand que 49,975 et plus petit que 49,991. Un arbre de 49,973 mm est trop petit.
- **Ordre de grandeur.** Toutes ces valeurs ne diffèrent qu'au troisième chiffre après la virgule, c'est-à-dire au millième de millimètre. Avec le préfixe micro ($10^{-6}$), 1 mm = 1 000 µm : l'écart entre 49,975 et 49,991 vaut 0,016 mm, soit 16 µm, moins que l'épaisseur d'un cheveu.

L'ensemble de tous les nombres compris entre 49,975 et 49,991 s'appelle un **intervalle**. En Seconde, on l'écrira $[49{,}975\,;\,49{,}991]$ et on dira que $d$ **appartient** à cet intervalle.
:::

::: niveau Seconde
Quand il porte « Ø 50 g6 », il ne dit pas « 50,000 mm ». Il dit : le diamètre réel $d$ devra appartenir à l'intervalle $[49{,}975\,;\,49{,}991]$.
:::

Cet intervalle est un **contrat**. Le bureau d'études sait ce dont la pièce a besoin pour fonctionner ; l'atelier doit le tenir. Plus l'intervalle est étroit, plus la pièce coûte cher à fabriquer et à contrôler.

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

<!-- zone-niveau ecarts-signes : 3ème → Seconde -->
::: niveau 3ème
Les écarts sont des **nombres relatifs** : ils ont un signe. Un écart positif fait monter au-dessus de la nominale, un écart négatif fait descendre en dessous. Pour Ø 50 g6, les deux écarts sont négatifs : $es = -0{,}009$ et $ei = -0{,}025$.

Ajouter un nombre négatif revient à soustraire son opposé :

- **Cote la plus grande.** $50 + (-0{,}009) = 50 - 0{,}009 = 49{,}991$ mm.
- **Cote la plus petite.** $50 + (-0{,}025) = 50 - 0{,}025 = 49{,}975$ mm.

Les deux cotes sont **sous** 50 mm. C'est voulu : cet arbre doit tourner librement dans un trou (un alésage) de 50 mm, il doit donc être un peu plus fin que lui.
:::

::: niveau Seconde
Les écarts ont un **signe**. Pour Ø 50 g6, les deux écarts sont négatifs (−0,009 et −0,025) : tout l'intervalle est **sous** 50 mm. C'est voulu : cet arbre doit tourner librement dans un alésage de 50 mm.
:::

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

## Une cote ±, c'est une distance

<!-- zone-niveau cote-distance : 3ème → Seconde -->
::: niveau 3ème
Une cote symétrique comme 60 ± 0,1 se lit « 60 plus ou moins 0,1 » : la cote $x$ de la pièce, en millimètres, peut s'éloigner de 60 d'au plus 0,1, vers le haut comme vers le bas.

- **Les deux bornes.** On accepte de $60 - 0{,}1 = 59{,}9$ jusqu'à $60 + 0{,}1 = 60{,}1$, ces deux valeurs comprises : $59{,}9 \leq x \leq 60{,}1$.
- **La tolérance.** C'est la longueur de cette plage : $60{,}1 - 59{,}9 = 0{,}2$ mm, le double de 0,1.
- **Tester une pièce.** On calcule l'écart entre sa cote et 60, en retirant le plus petit nombre du plus grand pour qu'il soit positif. Une pièce à 60,15 mm est à $60{,}15 - 60 = 0{,}15$ de la nominale ; comme $0{,}15 > 0{,}1$, elle est refusée. Une pièce à 60,1 mm est exactement à 0,1 de la nominale : elle est acceptée.

En Seconde, cet écart toujours positif s'appellera la **distance** entre $x$ et 60 et s'écrira avec la **valeur absolue** : $|x - 60|$. La règle « s'éloigner d'au plus 0,1 » deviendra l'inéquation $|x - 60| \leq 0{,}1$.
:::

::: niveau Seconde
Une cote symétrique comme 60 ± 0,1 se lit avec la **valeur absolue** de seconde. La pièce est bonne quand la distance entre sa cote $x$ et la nominale 60 ne dépasse pas 0,1 :

$$|x - 60| \leq 0{,}1$$

L'ensemble des solutions est l'intervalle de centre 60 et de rayon 0,1, soit $[59{,}9\,;\,60{,}1]$. Le rayon $r$ est la moitié de la tolérance.
:::

## Le vocabulaire

| Terme | Signification | Exemple (Ø 50 g6) |
|---|---|---|
| cote nominale | valeur de référence écrite sur le plan | 50,000 mm |
| écart supérieur $es$ | cote max moins nominale | −0,009 mm |
| écart inférieur $ei$ | cote min moins nominale | −0,025 mm |
| cotes limites | bornes de l'intervalle accepté | 49,975 et 49,991 mm |
| tolérance $T$ | longueur de l'intervalle | 0,016 mm = 16 µm |
| ajustement | couple de tolérances d'un alésage et d'un arbre | H7/g6 |
| jeu | alésage moins arbre, quand il est positif | de 9 à 50 µm pour H7/g6 |

> **À retenir** : une cote de plan est une cote nominale et deux écarts signés. Les cotes limites sont la nominale plus chaque écart ; la tolérance est la longueur de l'intervalle, l'écart supérieur moins l'écart inférieur.

# Les formules

## Les cotes limites

Chaque cote limite s'obtient en ajoutant un écart, avec son signe, à la cote nominale :

$$\text{cote}_{\max} = \text{nominale} + es$$

$$\text{cote}_{\min} = \text{nominale} + ei$$

Pour un alésage Ø 50 H7, la norme ISO 286 donne $es = +0{,}025$ mm et $ei = 0$.

:::: calcul Cotes limites de Ø 50 H7
- [4] On applique la formule de la cote max avec $es = +0{,}025$ :

  $$\text{cote}_{\max} = 50 + 0{,}025$$

- [2] La cote max vaut :

  $$\text{cote}_{\max} = 50{,}025 \text{ mm}$$

- [4] On applique la formule de la cote min avec $ei = 0$ :

  $$\text{cote}_{\min} = 50 + 0$$

- [1] Résultat :

  $$d \in [50{,}000\,;\,50{,}025]$$

::::

**Ce que cela représente.**

- **Données.** La nominale 50 et les écarts $es = +0{,}025$, $ei = 0$ de H7.
- **Méthode.** On ajoute chaque écart à la nominale : $\text{cote} = \text{nominale} + \text{écart}$.
- **Résultat.** $d \in [50{,}000\,;\,50{,}025]$.
- **Interprétation.** Sur le dessin, la ligne zéro est la nominale. Pour H7, le bas de la zone est posé dessus : un alésage H n'est jamais plus petit que la nominale.

## La tolérance

La tolérance est la longueur de l'intervalle :

$$T = \text{cote}_{\max} - \text{cote}_{\min} = es - ei$$

Pour H7 :

$$T_{H7} = 0{,}025 - 0 = 0{,}025 \text{ mm} = 25 \text{ µm}$$

Pour g6, on soustrait un nombre négatif :

$$T_{g6} = -0{,}009 - (-0{,}025) = 0{,}016 \text{ mm} = 16 \text{ µm}$$

**Ce que cela représente.**

- **Données.** Les deux écarts d'une cote.
- **Méthode.** La nominale disparaît de la différence : $T = (\text{nom.} + es) - (\text{nom.} + ei) = es - ei$.
- **Résultat.** $T_{H7} = 25$ µm et $T_{g6} = 16$ µm.
- **Interprétation.** La tolérance est la hauteur du rectangle, pas sa position. 50 ± 0,008 et Ø 50 g6 ont la même tolérance, 16 µm, mais la première est centrée sur 50 et la seconde est entièrement en dessous.

![Les écarts se lisent depuis la cote nominale : cote max = nominale + es, cote min = nominale + ei ; la tolérance est la largeur T = es − ei ; exemple Ø 50 H7 : es = +25 µm, ei = 0, T = 25 µm, cotes limites 50,000 et 50,025](img/tol-ecarts.svg)

## Le jeu d'un ajustement

Un arbre monté dans un alésage laisse un **jeu** $J = A - a$, la différence entre le diamètre $A$ de l'alésage et le diamètre $a$ de l'arbre. Chaque diamètre varie dans son intervalle, donc le jeu varie aussi. Ses deux valeurs extrêmes sont les **pires cas** :

$$J_{\min} = A_{\min} - a_{\max}$$

$$J_{\max} = A_{\max} - a_{\min}$$

Pour l'ajustement H7/g6 de diamètre 50 :

$$J_{\min} = 50{,}000 - 49{,}991 = 0{,}009 \text{ mm} = 9 \text{ µm}$$

$$J_{\max} = 50{,}025 - 49{,}975 = 0{,}050 \text{ mm} = 50 \text{ µm}$$

**Ce que cela représente.**

- **Données.** $A \in [A_{\min}\,;\,A_{\max}]$ et $a \in [a_{\min}\,;\,a_{\max}]$.
- **Méthode.** On multiplie l'encadrement de $a$ par −1, ce qui retourne les inégalités, puis on ajoute les deux encadrements : $A_{\min} - a_{\max} \leq A - a \leq A_{\max} - a_{\min}$.
- **Résultat.** $9 \text{ µm} \leq J \leq 50 \text{ µm}$ pour H7/g6.
- **Interprétation.** La zone de l'arbre est entièrement sous celle de l'alésage. Le jeu minimal est positif : l'arbre tourne toujours, quelles que soient les pièces tirées.

![Ajustement H7/g6 : la zone de l'alésage H7 va de 0 à +25 µm, celle de l'arbre g6 de −25 à −9 µm ; elles ne se chevauchent pas : jeu minimal 9 µm (alésage le plus petit, arbre le plus gros), jeu maximal 50 µm (alésage le plus grand, arbre le plus petit)](img/tol-jeu.svg)

::: demonstration Pourquoi les pires cas encadrent le jeu

**Données.** $A_{\min} \leq A \leq A_{\max}$ et $a_{\min} \leq a \leq a_{\max}$.

**Raisonnement.** Démonstration directe : on combine deux encadrements par les règles des inégalités de seconde.

On multiplie l'encadrement de l'arbre par −1, un réel négatif, ce qui change le sens des inégalités :

$$-a_{\max} \leq -a \leq -a_{\min}$$

On ajoute membre à membre l'encadrement de l'alésage ; la somme d'inégalités de même sens garde ce sens :

$$A_{\min} - a_{\max} \leq A - a \leq A_{\max} - a_{\min}$$

Le terme du milieu est le jeu $J$. Les deux bornes sont atteintes : la première avec le plus petit alésage et le plus gros arbre, la seconde avec le plus grand alésage et le plus petit arbre.

**Conclusion.** $J_{\min} = A_{\min} - a_{\max}$ et $J_{\max} = A_{\max} - a_{\min}$ sont le plus petit et le plus grand jeu possibles.

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| nominale | cote de référence du plan | 50 mm |
| $es$ | écart supérieur, avec son signe | +0,025 (H7), −0,009 (g6) |
| $ei$ | écart inférieur, avec son signe | 0 (H7), −0,025 (g6) |
| $T = es - ei$ | tolérance, longueur de l'intervalle | 25 µm (H7), 16 µm (g6) |
| $\lvert x - a \rvert \leq r$ | cote $a \pm r$ respectée | 60 ± 0,1 |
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

Ce cours n'utilise que des nombres décimaux signés, des intervalles et des inégalités, mais il pose le vocabulaire de tout le fil. Le maillon suivant, les [chaînes de cotes](chaine-de-cotes-extremes-rss.md), calcule le jeu quand il dépend de plusieurs pièces empilées.

Ensuite viendra la mesure. Une pièce mesurée à 49,989 mm est-elle vraiment sous 49,991 ? La réponse dépend de l'[incertitude de mesure](incertitude-gum-budget.md), puis de la règle de [décision de conformité](decision-conformite-capabilite-mesure.md). Le fil 4 apporte la [capabilité](../fil-4-statistiques/msp-capabilite.md), qui dit si une machine tient la tolérance en série.

# Exemple travaillé

**L'ajustement d'un palier.** Un arbre de transmission Ø 50 g6 tourne dans un alésage Ø 50 H7. La norme donne pour g6 les écarts −0,009 et −0,025, et pour H7 les écarts +0,025 et 0. Quelles sont les cotes limites, les tolérances et les jeux extrêmes ?

**Étape 1, les cotes limites de l'arbre.**

$$a_{\max} = \text{nominale} + es = 50 + (-0{,}009) = 49{,}991 \text{ mm}$$

$$a_{\min} = \text{nominale} + ei = 50 + (-0{,}025) = 49{,}975 \text{ mm}$$

**Étape 2, les cotes limites de l'alésage.**

$$A_{\max} = \text{nominale} + es = 50 + 0{,}025 = 50{,}025 \text{ mm}$$

$$A_{\min} = \text{nominale} + ei = 50 + 0 = 50{,}000 \text{ mm}$$

**Étape 3, les tolérances.**

$$T_{\text{arbre}} = a_{\max} - a_{\min} = 49{,}991 - 49{,}975 = 0{,}016 \text{ mm} = 16 \text{ µm}$$

$$T_{\text{alésage}} = A_{\max} - A_{\min} = 50{,}025 - 50{,}000 = 0{,}025 \text{ mm} = 25 \text{ µm}$$

**Étape 4, le jeu le plus petit.** On prend l'alésage le plus petit et l'arbre le plus gros :

$$J_{\min} = A_{\min} - a_{\max} = 50{,}000 - 49{,}991 = 0{,}009 \text{ mm} = 9 \text{ µm}$$

**Étape 5, le jeu le plus grand.** On prend l'alésage le plus grand et l'arbre le plus petit :

$$J_{\max} = A_{\max} - a_{\min} = 50{,}025 - 49{,}975 = 0{,}050 \text{ mm} = 50 \text{ µm}$$

L'arbre tourne toujours librement (au moins 9 µm de jeu) sans jamais flotter (au plus 50 µm).

![Exemple : les deux pires cas de l'ajustement Ø 50 H7/g6, jeu agrandi ; 1. alésage le plus petit (50,000) et arbre le plus gros (49,991) : jeu 9 µm ; 2. alésage le plus grand (50,025) et arbre le plus petit (49,975) : jeu 50 µm](img/tol-graphe-ex.svg)

**Sur le graphe.**

- **À gauche.** L'anneau blanc entre l'arbre bleu et l'alésage orange est fin : c'est le jeu de 9 µm.
- **À droite.** L'anneau est un peu plus de cinq fois plus large : c'est le jeu de 50 µm, car $50 / 9 \approx 5{,}6$.
- **Interprétation.** Le jeu est agrandi, mais dans la bonne proportion. Toute autre paire de pièces donne un anneau entre les deux.

# Pièges classiques

> **Piège classique** : oublier le signe de l'écart. L'écart −0,009 est **sous** la nominale : la cote max de Ø 50 g6 est 49,991, pas 50,009. Après le calcul, toujours vérifier que la cote min est plus petite que la cote max.

> **Piège n°2** : confondre tolérance et écart. Pour Ø 50 H7, les écarts sont 0 et +0,025 ; dire « tolérance 0 » est faux. La tolérance est une **longueur** : $T = es - ei = 25$ µm.

> **Piège n°3** : mélanger les unités. Le plan écrit les écarts en millimètres (0,025), l'atelier en parle en micromètres (25 µm), avec 1 mm = 1 000 µm. Écrire 0,25 mm au lieu de 0,025 mm multiplie la tolérance par dix.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire une cote symétrique

Un plan indique 60 ± 0,1. Donner les cotes limites et la tolérance. Une pièce mesurée à 60,15 mm est-elle bonne ?

**Solution**

La pièce est bonne si $|x - 60| \leq 0{,}1$, c'est-à-dire si $x \in [59{,}9\,;\,60{,}1]$. La tolérance vaut 0,2 mm. La pièce à 60,15 mm est **hors tolérance** : elle est trop grande, donc elle peut encore être reprise en usinage.

::: demonstration

**Données.** Cote 60 ± 0,1 ; pièce mesurée $x = 60{,}15$ mm.

**Raisonnement.** Démonstration directe : on traduit la cote par une inéquation en valeur absolue, puis on teste la mesure.

La cote ± dit que la distance entre $x$ et 60 ne dépasse pas 0,1 :

$$|x - 60| \leq 0{,}1$$

Cette inéquation équivaut à l'appartenance à l'intervalle de centre 60 et de rayon 0,1 :

$$59{,}9 \leq x \leq 60{,}1$$

La tolérance est la longueur de cet intervalle :

$$T = \text{cote}_{\max} - \text{cote}_{\min} = 60{,}1 - 59{,}9 = 0{,}2 \text{ mm}$$

Pour la pièce mesurée, on calcule la distance à la nominale :

$$|60{,}15 - 60| = 0{,}15$$

Cette distance dépasse le rayon :

$$0{,}15 > 0{,}1$$

Le dépassement est la différence entre cette distance et le rayon :

$$0{,}15 - 0{,}1 = 0{,}05 \text{ mm}$$

**Conclusion.** Les cotes limites sont 59,9 et 60,1 mm, la tolérance est 0,2 mm, et la pièce à 60,15 mm est hors tolérance, trop grande de 0,05 mm.

:::

```python run
NOMINAL = 60.0  # mm
RADIUS = 0.1  # mm, the ± of the drawing
measured = 60.15  # mm

lower_limit = NOMINAL - RADIUS
upper_limit = NOMINAL + RADIUS
tolerance = upper_limit - lower_limit
print(f"cotes limites : {lower_limit:.1f} et {upper_limit:.1f} mm")
print(f"tolérance : {tolerance:.1f} mm")

distance = abs(measured - NOMINAL)
verdict = "bonne" if distance <= RADIUS else "hors tolérance"
print(f"distance à la nominale : {distance:.2f} mm -> {verdict}")
excess = distance - RADIUS
print(f"dépassement : {excess:.2f} mm")
```

![Exercice 1 : la cote 60 ± 0,1 autorise de 59,9 à 60,1 mm (zone verte, tolérance 0,2 mm) ; la pièce mesurée à 60,15 mm est à droite de la zone : hors tolérance](img/tol-graphe-ex1.svg)

**Sur le graphe.**

- **Zone verte.** Elle va de 59,9 à 60,1, centrée sur la nominale 60.
- **Point rouge.** Il est à 60,15, à droite du bord de la zone, à mi-chemin de 60,2.
- **Interprétation.** La pièce dépasse de 0,05 mm : elle est hors tolérance, mais reprenable.

## Exercice 2 — Trier trois arbres

Trois arbres Ø 50 g6 (écarts −0,009 et −0,025) sont mesurés : A à 49,989 mm, B à 49,973 mm et C à 49,981 mm. Lesquels sont bons ?

**Solution**

Les cotes limites sont 49,975 et 49,991 mm. A et C sont bons ; B est **trop petit** de 2 µm. Il est au rebut, car on ne peut pas remettre de la matière.

L'arbre A n'est qu'à 2 µm du bord. Si l'instrument se trompe de 3 µm, A peut en réalité être hors tolérance : c'est la question de l'[incertitude de mesure](incertitude-gum-budget.md).

::: demonstration

**Données.** Intervalle g6 : $[49{,}975\,;\,49{,}991]$ ; mesures 49,989, 49,973 et 49,981 mm.

**Raisonnement.** Raisonnement par disjonction de cas : on teste l'appartenance de chaque mesure à l'intervalle.

Cas de A : la mesure est entre les deux bornes.

$$49{,}975 \leq 49{,}989 \leq 49{,}991$$

Cas de B : la mesure est sous la borne inférieure.

$$49{,}973 < 49{,}975$$

Il manque la différence :

$$49{,}975 - 49{,}973 = 0{,}002 \text{ mm} = 2 \text{ µm}$$

Cas de C : la mesure est entre les deux bornes.

$$49{,}975 \leq 49{,}981 \leq 49{,}991$$

La marge de A avant le bord supérieur vaut :

$$49{,}991 - 49{,}989 = 0{,}002 \text{ mm} = 2 \text{ µm}$$

**Conclusion.** A et C appartiennent à l'intervalle et sont bons ; B est trop petit de 2 µm ; A n'a que 2 µm de marge.

:::

```python run
MICROMETRES_PER_MM = 1000
LOWER_LIMIT = 49.975  # mm, Ø 50 g6
UPPER_LIMIT = 49.991  # mm
measurements = {"A": 49.989, "B": 49.973, "C": 49.981}  # mm

for name, diameter in measurements.items():
    if diameter < LOWER_LIMIT:
        shortfall = (LOWER_LIMIT - diameter) * MICROMETRES_PER_MM
        print(f"{name} : {diameter} mm -> trop petit de {shortfall:.0f} µm")
    elif diameter > UPPER_LIMIT:
        excess = (diameter - UPPER_LIMIT) * MICROMETRES_PER_MM
        print(f"{name} : {diameter} mm -> trop gros de {excess:.0f} µm")
    else:
        margin = min(diameter - LOWER_LIMIT, UPPER_LIMIT - diameter)
        margin_um = margin * MICROMETRES_PER_MM
        print(f"{name} : {diameter} mm -> bon, marge {margin_um:.0f} µm")
```

![Exercice 2 : zone g6 de 49,975 à 49,991 mm ; l'arbre A à 49,989 est dedans, à 2 µm du bord ; l'arbre B à 49,973 est sous la zone, trop petit ; l'arbre C à 49,981 est dedans](img/tol-graphe-ex2.svg)

**Sur le graphe.**

- **Points verts.** C et A sont dans la zone bleue.
- **Point rouge.** B est juste à gauche du bord de la zone.
- **Trait orange.** Il montre les 2 µm qui séparent A du bord droit.
- **Interprétation.** À cette échelle, 2 µm est un cheveu : la mesure doit être sûre pour trancher.

## Exercice 3 — Le jeu réel d'un palier (exercice pivot : montage d'un arbre)

Un carter de réducteur a été usiné : son alésage mesure 50,012 mm. On veut y monter un arbre avec un jeu d'au moins 0,005 mm.

1. Quel diamètre l'arbre ne doit-il pas dépasser ?
2. Un arbre Ø 50 g6 convient-il ?
3. Entre quelles valeurs le jeu réel sera-t-il avec un arbre g6 ?

![Exercice 3 : 1. le palier, un alésage usiné à 50,012 mm reçoit un arbre g6. 2. Diagramme des écarts : l'alésage réel est à +12 µm ; pour un jeu d'au moins 5 µm, l'arbre doit rester sous +7 µm ; la zone g6 (−25 à −9 µm) est bien dessous ; jeu réel de 21 à 37 µm](img/tol-graphe-ex3.svg)

**Solution**

1. L'arbre ne doit pas dépasser 50,007 mm.
2. Un arbre g6 mesure au plus 49,991 mm, moins que 50,007 mm : **tout arbre g6 convient**.
3. Le jeu réel est compris entre 21 et 37 µm, bien dans la plage prévue par le plan (9 à 50 µm). Le calcul du plan prend le pire cas sur les deux pièces ; une fois l'alésage connu, la plage se resserre.

::: demonstration

**Données.** Alésage mesuré $A = 50{,}012$ mm ; jeu voulu $J \geq 0{,}005$ mm ; arbre g6, $a \in [49{,}975\,;\,49{,}991]$.

**Raisonnement.** Démonstration directe : on résout une inéquation du premier degré, puis on encadre le jeu.

Le jeu est l'alésage moins l'arbre ; on écrit la condition :

$$50{,}012 - a \geq 0{,}005$$

On isole $a$ en ajoutant $a - 0{,}005$ aux deux membres :

$$a \leq 50{,}012 - 0{,}005 = 50{,}007$$

Le plus gros arbre g6 respecte cette borne :

$$a_{\max} = 49{,}991 \leq 50{,}007$$

L'alésage est fixé ; le jeu le plus petit vient de l'arbre le plus gros :

$$J_{\min} = A - a_{\max} = 50{,}012 - 49{,}991 = 0{,}021 \text{ mm} = 21 \text{ µm}$$

Le jeu le plus grand vient de l'arbre le plus petit :

$$J_{\max} = A - a_{\min} = 50{,}012 - 49{,}975 = 0{,}037 \text{ mm} = 37 \text{ µm}$$

**Conclusion.** L'arbre doit rester sous 50,007 mm, tout arbre g6 convient, et le jeu réel est compris entre 21 et 37 µm.

:::

```python run
MICROMETRES_PER_MM = 1000
BORE = 50.012  # mm, measured bore
REQUIRED_CLEARANCE = 0.005  # mm
SHAFT_MIN = 49.975  # mm, Ø 50 g6
SHAFT_MAX = 49.991  # mm

shaft_limit = BORE - REQUIRED_CLEARANCE
print(f"arbre au plus : {shaft_limit:.3f} mm")
if SHAFT_MAX <= shaft_limit:
    print("tout arbre g6 convient")
else:
    print("g6 ne convient pas")

clearance_min = BORE - SHAFT_MAX
clearance_max = BORE - SHAFT_MIN
clearance_min_um = clearance_min * MICROMETRES_PER_MM
clearance_max_um = clearance_max * MICROMETRES_PER_MM
print(f"jeu réel : de {clearance_min_um:.0f} à {clearance_max_um:.0f} µm")
```

**Sur le graphe.**

- **Ligne orange.** L'alésage réel est à +12 µm.
- **Ligne rouge en tirets.** À +7 µm, 5 µm plus bas : la limite à ne pas dépasser pour l'arbre.
- **Rectangle g6.** Il va de −25 à −9 µm, bien en dessous de la limite.
- **Flèches.** De l'alésage au haut du rectangle, 21 µm en vert ; jusqu'au bas, 37 µm en violet.
- **Interprétation.** Le jeu réel tient dans une plage de 16 µm, la tolérance de l'arbre seul.

# Ce qu'il faut retenir

- Une cote de plan est une cote nominale et deux écarts signés ; les cotes limites s'obtiennent en ajoutant chaque écart.
  - $\boldsymbol{\text{cote}_{\max} = \text{nominale} + es}$
  - $\boldsymbol{\text{cote}_{\min} = \text{nominale} + ei}$
- La tolérance est la longueur de l'intervalle, pas un écart.
  - $\boldsymbol{T = es - ei}$
- Une cote $a \pm r$ est une inéquation en valeur absolue.
  - $\boldsymbol{|x - a| \leq r \iff x \in [a - r\,;\,a + r]}$
- Un ajustement fixe le jeu entre un alésage et un arbre ; on calcule ses pires cas.
  - $\boldsymbol{J_{\min} = A_{\min} - a_{\max}}$
  - $\boldsymbol{J_{\max} = A_{\max} - a_{\min}}$
- Les tolérances se discutent en micromètres : 1 mm = 1 000 µm.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire une cote avec ses écarts | nominale + $es$, nominale + $ei$ | Les formules |
| Calculer une tolérance | $T = es - ei$ | Les formules |
| Lire une cote ± | $\lvert x - a \rvert \leq r$ | Exercice 1 |
| Calculer le jeu d'un ajustement | $J_{\min}$ et $J_{\max}$ par les pires cas | Exemple travaillé |
| Trier des pièces mesurées | appartenance à l'intervalle | Exercice 2 |
| Garantir un jeu minimal | arbre ≤ alésage − jeu visé | Exercice 3 |

# Ressources et liens

- [Vidéos : cotation, tolérances et cotes limites (YouTube)](https://www.youtube.com/results?search_query=cotation+tol%C3%A9rance+cotes+limites+%C3%A9cart+sup%C3%A9rieur+inf%C3%A9rieur)
- [Vidéos : ajustements ISO H7/g6, jeu minimal et maximal (YouTube)](https://www.youtube.com/results?search_query=ajustement+H7+g6+jeu+mini+maxi)
- [Wikipédia, ajustement (mécanique)](https://fr.wikipedia.org/wiki/Ajustement_(m%C3%A9canique))
- [Cetiso, livret de cotation ISO-GPS](https://cetiso.fr/livret-iso-gps/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
