---
id: Timmy-MAT-DIM-TCOT-001
titre: Cotes limites et tolérances : ce que le plan promet
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, tolérances, cotes limites, écarts, ajustement, ISO 286, dessin de définition]
metiers: [Réglage machine, Qualité, Conception mécanique et calcul, Méthodes]
ordre: 1
resume: Aucune machine ne fabrique deux pièces parfaitement identiques. Un plan donne donc, pour chaque dimension, une valeur minimale et une valeur maximale. Ce cours apprend à les calculer, à dire si une pièce est bonne et à prévoir si un arbre tournera dans son trou ou s'il y restera serré.
---

> **Fil rouge 7 (du plan à la pièce)** · **Point de départ du fil** · **Vient de** : [proportionnalité et nombres décimaux](../fil-1-linearite/proportionnalite-fonctions.md) (fil 1) · **Sert à** : [chaînes de cotes](chaine-de-cotes-extremes-rss.md) (Tle), [incertitude de mesure](incertitude-gum-budget.md) (BUT), [décision de conformité](decision-conformite-capabilite-mesure.md) (BUT), [capabilité](../fil-4-statistiques/msp-capabilite.md) (fil 4)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · nombres et calculs : intervalles de ℝ, appartenance d'un réel à un intervalle, distance entre deux réels, inéquation |x − a| ≤ r et intervalle [a − r ; a + r], somme d'inégalités, produit d'une inégalité par un réel négatif · les tolérances ISO 286 (H7, g6) sont un repère technique de l'atelier, hors programme

**À la fin de ce cours, vous saurez :**

- calculer les cotes limites et la tolérance d'une cote de plan (exercices 1 et 2) ;
- dire si une pièce mesurée est bonne (exercices 1, 2 et 3) ;
- prévoir le jeu ou le serrage entre deux pièces assemblées (exercices 4 et 6) ;
- choisir les cotes d'un arbre pour obtenir un jeu voulu (exercice 5) ;
- régler une machine à partir de pièces mesurées (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un intervalle, pas une valeur

Aucune machine ne fabrique deux pièces exactement identiques. L'outil s'use, la matière chauffe, la mesure elle-même hésite au micromètre près. Le plan d'une pièce, appelé **dessin de définition**, ne demande donc **jamais** une valeur exacte. Chaque dimension écrite sur ce plan s'appelle une **cote**.

Prenons un arbre, c'est-à-dire une pièce cylindrique qui tourne. Son plan indique « Ø 50 g6 » : Ø se lit « diamètre », 50 est en millimètres, et g6 est un code de la norme ISO 286, expliqué plus bas.

<!-- zone-niveau cote-intervalle : 3ème → Seconde -->
::: niveau 3ème
Ce plan ne dit pas « 50,000 mm ». Il dit : le diamètre réel $a$ de l'arbre, en millimètres, devra être **compris entre 49,975 et 49,991**, ces deux valeurs étant acceptées. On l'écrit avec deux inégalités : $49{,}975 \leq a \leq 49{,}991$, où le signe $\leq$ se lit « inférieur ou égal à ».

- **Exemple.** Un arbre de 49,981 mm est bon : 49,981 est plus grand que 49,975 et plus petit que 49,991. Un arbre de 49,973 mm est trop petit.
- **Ordre de grandeur.** Ces valeurs diffèrent de quelques millièmes de millimètre. Un millième de millimètre s'appelle un **micromètre**, noté µm : 1 mm = 1 000 µm.
- **Largeur.** De 49,975 à 49,991, il y a 0,016 mm, soit 16 µm. C'est moins que l'épaisseur d'un cheveu.

L'ensemble de tous les nombres compris entre 49,975 et 49,991 s'appelle un **intervalle**. En Seconde, on l'écrira $[49{,}975\,;\,49{,}991]$ et on dira que $a$ **appartient** à cet intervalle.
:::

::: niveau Seconde
Ce plan ne dit pas « 50,000 mm ». Il dit : le diamètre réel $a$ de l'arbre, en millimètres, devra appartenir à l'intervalle $[49{,}975\,;\,49{,}991]$. Les deux bornes sont acceptées. L'intervalle est large de 0,016 mm, soit 16 micromètres (µm), avec 1 mm = 1 000 µm.
:::

Cet intervalle est un **contrat**. Le bureau d'études, qui dessine la pièce, sait ce dont elle a besoin pour fonctionner ; l'atelier doit respecter l'intervalle. Plus l'intervalle est étroit, plus la pièce est difficile à fabriquer, donc chère.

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
- l'**écart supérieur** $es$, qui dit où est la limite haute par rapport à la nominale ;
- l'**écart inférieur** $ei$, qui dit où est la limite basse par rapport à la nominale.

<!-- zone-niveau ecarts-signes : 3ème → Seconde -->
::: niveau 3ème
Les écarts sont des **nombres relatifs** : ils ont un signe. Un écart positif place la limite au-dessus de la nominale, un écart négatif la place en dessous. Pour Ø 50 g6, les deux écarts sont négatifs : $es = -0{,}009$ et $ei = -0{,}025$.

Ajouter un nombre négatif revient à soustraire son opposé :

- **Cote la plus grande.** $50 + (-0{,}009) = 50 - 0{,}009 = 49{,}991$ mm.
- **Cote la plus petite.** $50 + (-0{,}025) = 50 - 0{,}025 = 49{,}975$ mm.

Les deux cotes sont **sous** 50 mm. C'est voulu : cet arbre doit tourner librement dans un trou rond, un **alésage**, d'au moins 50 mm. Il doit donc être un peu plus fin que lui.
:::

::: niveau Seconde
Les écarts ont un **signe**. Pour Ø 50 g6, les deux écarts sont négatifs (−0,009 et −0,025) : tout l'intervalle est **sous** 50 mm. C'est voulu : cet arbre doit tourner librement dans un trou rond usiné, un **alésage**, d'au moins 50 mm.
:::

Le code « g6 » remplace les deux écarts, que l'on lit dans les tableaux de la norme :

- **La lettre** donne la position de l'intervalle par rapport à la nominale. Une minuscule désigne un arbre, une majuscule un alésage, comme dans H7.
- **Le chiffre** donne sa largeur, pour un diamètre donné : plus il est petit, plus l'intervalle est étroit.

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
L'**écart supérieur** donne la limite haute.
L'**écart inférieur** donne la limite basse.
Les écarts peuvent être positifs ou négatifs.
:::

## Une cote ±, c'est une distance

<!-- zone-niveau cote-distance : 3ème → Seconde -->
::: niveau 3ème
Une cote symétrique comme 60 ± 0,1 se lit « 60 plus ou moins 0,1 ». La cote $x$ de la pièce, en millimètres, peut s'éloigner de 60 d'au plus 0,1, vers le haut comme vers le bas.

- **Les deux bornes.** On accepte de $60 - 0{,}1 = 59{,}9$ jusqu'à $60 + 0{,}1 = 60{,}1$, ces deux valeurs comprises : $59{,}9 \leq x \leq 60{,}1$.
- **La tolérance.** C'est la longueur de cette plage : $60{,}1 - 59{,}9 = 0{,}2$ mm, le double de 0,1.
- **Tester une pièce.** On calcule l'écart entre sa cote et 60, en retirant le plus petit nombre du plus grand pour qu'il soit positif.
- **Exemples.** Une pièce à 60,15 mm est à $60{,}15 - 60 = 0{,}15$ de la nominale ; comme $0{,}15 > 0{,}1$, elle est refusée. Une pièce à 60,1 mm est exactement à 0,1 : elle est acceptée.

En Seconde, cet écart toujours positif s'appellera la **distance** entre $x$ et 60 et s'écrira avec la **valeur absolue** : $|x - 60|$. La règle « s'éloigner d'au plus 0,1 » deviendra l'inéquation $|x - 60| \leq 0{,}1$.
:::

::: niveau Seconde
Une cote symétrique comme 60 ± 0,1 se lit avec la **valeur absolue** de seconde. La pièce est bonne quand la distance entre sa cote $x$ et la nominale 60 ne dépasse pas 0,1 :

$$|x - 60| \leq 0{,}1$$

L'ensemble des solutions est l'intervalle de centre 60 et de rayon 0,1, soit $[59{,}9\,;\,60{,}1]$. Le rayon $r$ de l'intervalle est la moitié de la tolérance.
:::

::: facile
60 ± 0,1 se lit « 60 plus ou moins 0,1 ».
On peut dépasser 60 de 0,1.
On peut aussi descendre de 0,1 sous 60.
La pièce est bonne entre 59,9 et 60,1.
Les 2 limites sont acceptées.
:::

## Le vocabulaire

| Terme | Signification | Exemple (Ø 50 g6) |
|---|---|---|
| cote nominale | valeur de référence écrite sur le plan | 50,000 mm |
| écart supérieur $es$ | cote max moins nominale | −0,009 mm |
| écart inférieur $ei$ | cote min moins nominale | −0,025 mm |
| cotes limites | bornes de l'intervalle accepté | 49,975 et 49,991 mm |
| tolérance $T$ | longueur de l'intervalle | 0,016 mm = 16 µm |
| ajustement | association d'un alésage et d'un arbre de même nominale | H7/g6 |
| jeu | diamètre de l'alésage moins diamètre de l'arbre | de 9 à 50 µm pour H7/g6 |

> **À retenir** :
>
> - **Une cote.** Elle s'écrit avec une cote nominale et deux écarts, chacun avec son signe.
> - **Les cotes limites.** On ajoute chaque écart à la nominale.
> - **La tolérance.** C'est la longueur de l'intervalle : l'écart supérieur moins l'écart inférieur.

::: facile
L'**arbre** est la pièce qui tourne.
L'**alésage** est le trou qui reçoit l'arbre.
Le **jeu** est l'espace entre les 2.
La **tolérance** est la largeur de l'intervalle.
:::

# Les formules

Dans cette partie, $A$ est le diamètre d'un alésage et $a$ celui d'un arbre, en millimètres. Sur un plan, les écarts d'un alésage s'écrivent souvent en majuscules, $ES$ et $EI$. Ici, on garde $es$ et $ei$ dans les deux cas.

## Les cotes limites

Chaque cote limite s'obtient en ajoutant un écart, avec son signe, à la cote nominale. Pour la plus grande cote :

$$\text{cote}_{\max} = \text{nominale} + es$$

Pour la plus petite cote :

$$\text{cote}_{\min} = \text{nominale} + ei$$

- $\text{nominale}$ : la valeur de référence du plan ;
- $es$ : l'écart supérieur ;
- $ei$ : l'écart inférieur.

Par exemple, la norme ISO 286 donne pour un alésage Ø 50 H7 les écarts $es = +0{,}025$ mm et $ei = 0$.

:::: calcul Cotes limites de Ø 50 H7
- [4] On applique la formule de la cote max avec $es = +0{,}025$ :

  $$A_{\max} = 50 + 0{,}025$$

- [2] La cote max vaut :

  $$A_{\max} = 50{,}025 \text{ mm}$$

- [4] On applique la formule de la cote min avec $ei = 0$ :

  $$A_{\min} = 50 + 0$$

- [1] Le diamètre de l'alésage, en millimètres, appartient à l'intervalle :

  $$A \in [50{,}000\,;\,50{,}025]$$

::::

::: demonstration Des écarts aux cotes limites

**Données.** Une cote nominale et ses deux écarts. Par définition, un écart est une cote limite moins la cote nominale.

**On cherche.** À exprimer chaque cote limite avec la nominale et un écart.

**Raisonnement.** Démonstration directe : on part de la définition de l'écart et on isole la cote limite.

:::: calcul De l'écart à la cote max
- [3] On écrit la définition de l'écart supérieur :

  $$es = \text{cote}_{\max} - \text{nominale}$$

- [4] On ajoute la nominale aux deux membres :

  $$es + \text{nominale} = \text{cote}_{\max} - \text{nominale} + \text{nominale}$$

- [1] La nominale moins elle-même vaut 0, donc :

  $$\text{cote}_{\max} = \text{nominale} + es$$

::::

Pour l'écart inférieur, le calcul est le même, avec la cote min à la place de la cote max.

**Conclusion.** On ajoute chaque écart, avec son signe, à la nominale. Le résultat est en millimètres si la nominale et l'écart le sont.

**Source.** [Arnaud Bodin, Niels Borne et Laura Desideri, *Les nombres réels*, Exo7, partie « Addition et multiplication »](https://exo7.emath.fr/cours/ch_reels.pdf) pour les règles de calcul. La définition des écarts est dans le cours de l'université de Biskra, cité dans les [sources du cours](#sources-du-cours).

:::

**Ce que cela représente.**

- **Données.** La nominale 50 et les écarts $es = +0{,}025$, $ei = 0$ de H7.
- **Méthode.** On ajoute chaque écart à la nominale : $\text{cote} = \text{nominale} + \text{écart}$.
- **Résultat.** $A \in [50{,}000\,;\,50{,}025]$.
- **Interprétation.** Sur le dessin, la ligne zéro est la nominale. Pour H7, le bas de la zone est posé dessus : un alésage H n'est jamais plus petit que la nominale.

## La tolérance

La tolérance est la longueur de l'intervalle :

$$T = \text{cote}_{\max} - \text{cote}_{\min} = es - ei$$

- $T$ : la tolérance, toujours positive ;
- $es$ et $ei$ : les deux écarts, avec leur signe.

Pour un alésage Ø 50 H7 :

$$T = 0{,}025 - 0 = 0{,}025 \text{ mm} = 25 \text{ µm}$$

Pour un arbre Ø 50 g6, on soustrait un nombre négatif :

$$T = -0{,}009 - (-0{,}025) = 0{,}016 \text{ mm} = 16 \text{ µm}$$

::: demonstration La tolérance ne dépend que des écarts

**Données.** Une cote nominale et ses deux écarts $es$ et $ei$.

**On cherche.** À exprimer la longueur de l'intervalle avec les deux écarts.

**Raisonnement.** Démonstration directe : on remplace les cotes limites par leurs formules, puis on simplifie.

:::: calcul La nominale disparaît
- [3] On remplace les deux cotes limites :

  $$T = (\text{nominale} + es) - (\text{nominale} + ei)$$

- [4] Soustraire une somme, c'est soustraire chacun de ses termes :

  $$T = \text{nominale} + es - \text{nominale} - ei$$

- [1] La nominale moins elle-même vaut 0 :

  $$T = es - ei$$

::::

**Conclusion.** La tolérance est l'écart supérieur moins l'écart inférieur, dans la même unité que les écarts.

**Source.** [Arnaud Bodin, Niels Borne et Laura Desideri, *Les nombres réels*, Exo7, partie « Addition et multiplication »](https://exo7.emath.fr/cours/ch_reels.pdf) pour les règles de calcul. La formule est dans le cours de l'université de Biskra, cité dans les [sources du cours](#sources-du-cours).

:::

**Ce que cela représente.**

- **Données.** Les écarts de Ø 50 H7 et de Ø 50 g6.
- **Méthode.** On soustrait les deux écarts : $T = es - ei$.
- **Résultat.** $T = 25$ µm pour H7 et $T = 16$ µm pour g6.
- **Interprétation.** La tolérance est la hauteur du rectangle, pas sa position. 50 ± 0,008 et Ø 50 g6 ont la même tolérance, 16 µm. La première est centrée sur 50, la seconde est entièrement en dessous.

![Les écarts se lisent depuis la cote nominale : cote max = nominale + es, cote min = nominale + ei ; la tolérance est la largeur T = es − ei ; exemple Ø 50 H7 : es = +25 µm, ei = 0, T = 25 µm, cotes limites 50,000 et 50,025](img/tol-ecarts.svg)

## La cote symétrique

Une cote $c \pm r$ est respectée quand la distance entre $x$ et $c$ est au plus $r$ :

$$|x - c| \leq r$$

Cela revient à dire que $x$ appartient à l'intervalle :

$$x \in [c - r \,;\, c + r]$$

- $x$ : la cote de la pièce ;
- $c$ : la cote nominale, au **centre** de l'intervalle (le programme la note $a$, lettre qui désigne ici l'arbre) ;
- $r$ : le **rayon** de l'intervalle, le nombre écrit après ±.

Par exemple, 12 ± 0,05 autorise de 11,95 à 12,05 mm. Sa tolérance est $2 \times 0{,}05 = 0{,}1$ mm.

::: demonstration De la distance à l'intervalle

**Données.** Un nombre $c$ et un nombre $r$ positif.

**On cherche.** Tous les nombres $x$ dont la distance à $c$ est au plus $r$.

**Raisonnement.** Raisonnement par disjonction de cas : la valeur absolue de $x - c$ se calcule autrement selon que $x$ est au-dessus ou au-dessous de $c$.

**Cas 1, $x$ est supérieur ou égal à $c$.** La distance vaut $x - c$. La condition s'écrit :

$$x - c \leq r$$

On ajoute $c$ aux deux membres :

$$x \leq c + r$$

Ce premier cas donne tous les nombres de $c$ à $c + r$.

**Cas 2, $x$ est inférieur à $c$.** La distance vaut $c - x$. La condition s'écrit :

$$c - x \leq r$$

On ajoute $x - r$ aux deux membres :

$$c - r \leq x$$

Ce second cas donne tous les nombres de $c - r$ jusqu'à $c$, sans $c$.

**Conclusion.** En réunissant les deux cas, on obtient l'intervalle $[c - r \,;\, c + r]$. Sa longueur est $2r$ : c'est la tolérance, dans l'unité de la cote.

**Source.** [Arnaud Bodin, Niels Borne et Laura Desideri, *Les nombres réels*, Exo7, partie « Valeur absolue »](https://exo7.emath.fr/cours/ch_reels.pdf), qui énonce la même propriété avec des inégalités strictes.

:::

**Ce que cela représente.**

- **Données.** La cote 60 ± 0,1, donc $c = 60$ et $r = 0{,}1$.
- **Méthode.** On calcule les deux bornes : $c - r = 60 - 0{,}1$ et $c + r = 60 + 0{,}1$.
- **Résultat.** $x \in [59{,}9 \,;\, 60{,}1]$.
- **Interprétation.** Une seule inégalité remplace les deux limites. Le dessin est à l'[exercice 2](#exercice-2-lire-une-cote-symetrique).

## Le jeu d'un ajustement

Un arbre monté dans un alésage laisse un **jeu** $J = A - a$, la différence entre les deux diamètres. Chaque diamètre varie dans son intervalle, donc le jeu varie aussi. Ses deux valeurs extrêmes sont les **pires cas**.

Le jeu est le plus petit avec le plus petit alésage et le plus gros arbre :

$$J_{\min} = A_{\min} - a_{\max}$$

Il est le plus grand avec le plus grand alésage et le plus petit arbre :

$$J_{\max} = A_{\max} - a_{\min}$$

- $A_{\min}$ et $A_{\max}$ : les cotes limites de l'alésage ;
- $a_{\min}$ et $a_{\max}$ : les cotes limites de l'arbre.

Par exemple, pour l'ajustement Ø 50 H7/g6, le jeu minimal vaut :

$$J_{\min} = 50{,}000 - 49{,}991 = 0{,}009 \text{ mm} = 9 \text{ µm}$$

Le jeu maximal vaut :

$$J_{\max} = 50{,}025 - 49{,}975 = 0{,}050 \text{ mm} = 50 \text{ µm}$$

::: demonstration Pourquoi les pires cas encadrent le jeu

**Données.** $A_{\min} \leq A \leq A_{\max}$ et $a_{\min} \leq a \leq a_{\max}$.

**On cherche.** Le plus petit et le plus grand jeu $J = A - a$ possibles.

**Raisonnement.** Démonstration directe : on combine deux encadrements par les règles des inégalités de seconde.

:::: calcul Encadrer une différence
- [3] On multiplie l'encadrement de l'arbre par −1, un réel négatif, ce qui change le sens des inégalités :

  $$-a_{\max} \leq -a \leq -a_{\min}$$

- [4] On rappelle l'encadrement de l'alésage :

  $$A_{\min} \leq A \leq A_{\max}$$

- [1] On ajoute les deux encadrements membre à membre ; la somme d'inégalités de même sens garde ce sens :

  $$A_{\min} - a_{\max} \leq A - a \leq A_{\max} - a_{\min}$$

::::

Le terme du milieu est le jeu $J$. Les deux bornes peuvent être atteintes. La première l'est avec le plus petit alésage et le plus gros arbre. La seconde l'est avec le plus grand alésage et le plus petit arbre.

**Conclusion.** $A_{\min} - a_{\max}$ est le plus petit jeu possible et $A_{\max} - a_{\min}$ le plus grand, dans l'unité des diamètres.

**Source.** [Arnaud Bodin, Niels Borne et Laura Desideri, *Les nombres réels*, Exo7, partie « Ordre sur ℝ », règles de calcul sur les inégalités](https://exo7.emath.fr/cours/ch_reels.pdf).

:::

**Ce que cela représente.**

- **Données.** $A \in [50{,}000\,;\,50{,}025]$ et $a \in [49{,}975\,;\,49{,}991]$.
- **Méthode.** On associe les cotes opposées : $J_{\min} = A_{\min} - a_{\max}$ et $J_{\max} = A_{\max} - a_{\min}$.
- **Résultat.** $9 \text{ µm} \leq J \leq 50 \text{ µm}$.
- **Interprétation.** La zone de l'arbre est entièrement sous celle de l'alésage. Le jeu minimal est positif : tout arbre bon entre dans tout alésage bon, à condition que les pièces soient bien rondes et bien droites.

![Ajustement H7/g6 : la zone de l'alésage H7 va de 0 à +25 µm, celle de l'arbre g6 de −25 à −9 µm ; elles ne se chevauchent pas : jeu minimal 9 µm (alésage le plus petit, arbre le plus gros), jeu maximal 50 µm (alésage le plus grand, arbre le plus petit)](img/tol-jeu.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| nominale | cote de référence du plan | 50 mm |
| $es$ | écart supérieur, avec son signe | +0,025 (H7), −0,009 (g6) |
| $ei$ | écart inférieur, avec son signe | 0 (H7), −0,025 (g6) |
| $T = es - ei$ | tolérance, longueur de l'intervalle | 25 µm (H7), 16 µm (g6) |
| $\lvert x - c \rvert \leq r$ | cote $c \pm r$ respectée | 60 ± 0,1 |
| $A$, $a$ | diamètres de l'alésage et de l'arbre | 50,012 et 49,981 mm |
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

Ce cours n'utilise que des nombres décimaux signés, des intervalles et des inégalités, mais il pose le vocabulaire de tout le fil. Le cours suivant, sur les [chaînes de cotes](chaine-de-cotes-extremes-rss.md), calcule le jeu quand il dépend de plusieurs pièces empilées.

Ensuite viendra la mesure. Une pièce mesurée à 49,989 mm est-elle vraiment sous 49,991 ? La réponse dépend de l'[incertitude de mesure](incertitude-gum-budget.md), puis de la règle de [décision de conformité](decision-conformite-capabilite-mesure.md). Le fil 4 apporte la [capabilité](../fil-4-statistiques/msp-capabilite.md), qui dit si une machine respecte la tolérance pièce après pièce.

# Exemple travaillé

**L'ajustement d'un palier.** Un palier est le support dans lequel un arbre tourne. Un arbre Ø 50 g6 tourne dans un alésage Ø 50 H7. La norme donne pour g6 les écarts −0,009 et −0,025, et pour H7 les écarts +0,025 et 0. Quelles sont les cotes limites, les tolérances et les jeux extrêmes ?

**Étape 1, les cotes limites de l'arbre.** La cote max :

$$a_{\max} = \text{nominale} + es = 50 + (-0{,}009) = 49{,}991 \text{ mm}$$

La cote min :

$$a_{\min} = \text{nominale} + ei = 50 + (-0{,}025) = 49{,}975 \text{ mm}$$

**Étape 2, les cotes limites de l'alésage.** La cote max :

$$A_{\max} = \text{nominale} + es = 50 + 0{,}025 = 50{,}025 \text{ mm}$$

La cote min :

$$A_{\min} = \text{nominale} + ei = 50 + 0 = 50{,}000 \text{ mm}$$

**Étape 3, les tolérances.** Pour l'arbre :

$$T_a = a_{\max} - a_{\min} = 49{,}991 - 49{,}975 = 0{,}016 \text{ mm} = 16 \text{ µm}$$

Pour l'alésage :

$$T_A = A_{\max} - A_{\min} = 50{,}025 - 50{,}000 = 0{,}025 \text{ mm} = 25 \text{ µm}$$

**Étape 4, le jeu le plus petit.** On prend l'alésage le plus petit et l'arbre le plus gros :

$$J_{\min} = A_{\min} - a_{\max} = 50{,}000 - 49{,}991 = 0{,}009 \text{ mm} = 9 \text{ µm}$$

**Étape 5, le jeu le plus grand.** On prend l'alésage le plus grand et l'arbre le plus petit :

$$J_{\max} = A_{\max} - a_{\min} = 50{,}025 - 49{,}975 = 0{,}050 \text{ mm} = 50 \text{ µm}$$

Il reste toujours au moins 9 µm de jeu : l'arbre peut tourner. Le jeu ne dépasse jamais 50 µm : l'arbre reste bien guidé.

![Exemple : les deux pires cas de l'ajustement Ø 50 H7/g6, jeu agrandi, arbre centré ; 1. alésage le plus petit (50,000) et arbre le plus gros (49,991) : jeu 9 µm, soit 4,5 µm de chaque côté ; 2. alésage le plus grand (50,025) et arbre le plus petit (49,975) : jeu 50 µm, soit 25 µm de chaque côté](img/tol-graphe-ex.svg)

**Sur le graphe.**

- **À gauche.** L'anneau blanc entre l'arbre bleu et l'alésage orange est fin. Le jeu de 9 µm se partage entre les deux côtés : l'anneau est large de 4,5 µm.
- **À droite.** L'anneau est large de 25 µm, car le jeu vaut 50 µm. C'est un peu plus de cinq fois plus : $50 / 9 \approx 5{,}6$.
- **Interprétation.** Le jeu est agrandi, mais dans la bonne proportion. Toute autre paire de pièces donne un anneau entre les deux.

# Pièges classiques

> **Piège classique** : oublier le signe de l'écart.
>
> - **Copie fautive.** « L'écart supérieur de Ø 50 g6 vaut 0,009, donc la cote max est 50,009 mm. »
> - **Diagnostic.** L'écart est −0,009 : la limite est **sous** la nominale.
> - **Correction.** $50 + (-0{,}009) = 49{,}991$ mm. On vérifie à la fin que la cote min est plus petite que la cote max.

> **Piège n°2** : confondre tolérance et écart.
>
> - **Copie fautive.** « Pour Ø 50 H7, l'écart inférieur est 0, donc la tolérance est 0. »
> - **Diagnostic.** Un écart est une position. La tolérance est une **longueur**.
> - **Correction.** $T = es - ei = 0{,}025 - 0 = 0{,}025$ mm, soit 25 µm.

> **Piège n°3** : mal convertir les micromètres.
>
> - **Copie fautive.** « 25 µm, c'est 0,25 mm. »
> - **Diagnostic.** Il faut 1 000 µm pour faire 1 mm, pas 100.
> - **Correction.** $25 / 1\,000 = 0{,}025$ mm. Avec 0,25 mm, la tolérance serait dix fois trop grande.

> **Piège n°4** : calculer le jeu minimal avec les deux cotes minimales.
>
> - **Copie fautive.** « Pour Ø 50 H7/g6, $J_{\min} = 50{,}000 - 49{,}975 = 0{,}025$ mm. »
> - **Diagnostic.** L'arbre le plus fin laisse plus de place, pas moins.
> - **Correction.** On prend l'arbre le plus **gros** : $J_{\min} = 50{,}000 - 49{,}991 = 0{,}009$ mm.

> **Piège n°5** : déplacer l'outil du tour de tout l'écart de diamètre.
>
> - **Copie fautive.** « Le diamètre est trop grand de 0,04 mm, donc j'avance l'outil de 0,04 mm vers l'axe. »
> - **Diagnostic.** La pièce tourne : l'outil enlève la même épaisseur des deux côtés.
> - **Correction.** On avance l'outil de la moitié : $0{,}04 / 2 = 0{,}02$ mm.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire une cote dissymétrique

**Difficulté : 1/5**

Le plan d'une pièce indique la cote $25^{+0{,}1}_{-0{,}05}$ : nominale 25 mm, écart supérieur $+0{,}1$, écart inférieur $-0{,}05$.

1. Calculer les cotes limites et la tolérance.
2. Une pièce mesure 25,08 mm. Est-elle bonne ?

**Solution**

1. **Les limites.** $\text{cote}_{\max} = 25 + 0{,}1 = 25{,}1$ mm et $\text{cote}_{\min} = 25 + (-0{,}05) = 24{,}95$ mm. La tolérance vaut $0{,}1 - (-0{,}05) = 0{,}15$ mm.
2. **La pièce.** $24{,}95 \leq 25{,}08 \leq 25{,}1$ : la pièce est bonne.

::: demonstration

**Données.** Nominale 25 mm ; $es = +0{,}1$ ; $ei = -0{,}05$ ; pièce mesurée à 25,08 mm.

**On cherche.** Les cotes limites, la tolérance et le verdict pour la pièce.

**Raisonnement.** Démonstration directe : on ajoute chaque écart, avec son signe, à la nominale, puis on teste l'appartenance de la mesure à l'intervalle.

**Étape 1, les formules.** La plus grande cote permise est :

$$\text{cote}_{\max} = \text{nominale} + es$$

La plus petite est :

$$\text{cote}_{\min} = \text{nominale} + ei$$

La tolérance est la longueur de l'intervalle :

$$T = es - ei$$

**Étape 2, les cotes limites.** On remplace par les valeurs. Pour la cote max :

$$\text{cote}_{\max} = 25 + 0{,}1 = 25{,}1$$

Pour la cote min, on ajoute un nombre négatif :

$$\text{cote}_{\min} = 25 + (-0{,}05) = 24{,}95$$

**Étape 3, la tolérance.** On soustrait un nombre négatif :

$$T = 0{,}1 - (-0{,}05) = 0{,}15$$

**Étape 4, la pièce.** Sa mesure est entre les deux cotes limites :

$$24{,}95 \leq 25{,}08 \leq 25{,}1$$

**Conclusion.** La pièce doit mesurer entre 24,95 et 25,1 mm, soit une tolérance de 0,15 mm ; la pièce à 25,08 mm est bonne.

:::

```python run
NOMINAL = 25.0       # mm
UPPER_DEV = 0.1      # écart supérieur, mm
LOWER_DEV = -0.05    # écart inférieur, mm
measured = 25.08     # mm

upper_limit = NOMINAL + UPPER_DEV
lower_limit = NOMINAL + LOWER_DEV
tolerance = UPPER_DEV - LOWER_DEV
limits = f"{lower_limit:.2f} et {upper_limit:.2f} mm"
print(f"cotes limites : {limits}".replace(".", ","))
print(f"tolérance : {tolerance:.2f} mm".replace(".", ","))
is_good = lower_limit <= measured <= upper_limit
verdict = "bonne" if is_good else "hors tolérance"
print(f"pièce à {measured:.2f} mm : {verdict}".replace(".", ","))
```

![Exercice 1 : la cote 25 (+0,1 ; −0,05) autorise de 24,95 à 25,1 mm, tolérance 0,15 mm ; la pièce mesurée à 25,08 mm est dans la zone, donc bonne](img/tol-dissym.svg)

**Sur le graphe.**

- **Zone verte.** Elle va de 24,95 à 25,1 : elle n'est pas centrée sur la nominale 25.
- **Point bleu.** La pièce à 25,08 est dans la zone, à 0,02 mm du bord droit.
- **Interprétation.** Une cote dissymétrique laisse plus de place d'un côté : ici, 0,1 mm au-dessus de la nominale contre 0,05 mm en dessous.

## Exercice 2 — Lire une cote symétrique

**Difficulté : 2/5**

La longueur d'une cale en acier est cotée 60 ± 0,1.

1. Donner les cotes limites et la tolérance.
2. Une cale mesure 60,15 mm. Est-elle bonne ? Sinon, peut-on la rattraper ?

**Solution**

1. **Les limites.** La cale est bonne si $|x - 60| \leq 0{,}1$, c'est-à-dire si $x \in [59{,}9\,;\,60{,}1]$. La tolérance vaut 0,2 mm.
2. **La cale.** Elle est à 0,15 mm de la nominale : elle est **hors tolérance**, trop longue de 0,05 mm. On peut encore enlever de la matière pour la raccourcir. Si la cote était celle d'un trou, un trou trop grand ne se rattraperait pas ainsi.

::: demonstration

**Données.** Cote 60 ± 0,1, donc $c = 60$ et $r = 0{,}1$ ; cale mesurée $x = 60{,}15$ mm.

**On cherche.** Les cotes limites, la tolérance et le verdict pour la cale.

**Raisonnement.** Démonstration directe : on traduit la cote par une inéquation en valeur absolue, puis on teste la mesure.

**Étape 1, l'intervalle.** La cote ± dit que la distance entre $x$ et $c$ ne dépasse pas $r$ :

$$|x - c| \leq r$$

Cela revient à dire que $x$ est dans l'intervalle de centre $c$ et de rayon $r$ :

$$c - r \leq x \leq c + r$$

On remplace par $c = 60$ et $r = 0{,}1$ :

$$59{,}9 \leq x \leq 60{,}1$$

**Étape 2, la tolérance.** C'est la longueur de cet intervalle :

$$T = \text{cote}_{\max} - \text{cote}_{\min} = 60{,}1 - 59{,}9 = 0{,}2 \text{ mm}$$

**Étape 3, la cale mesurée.** On calcule sa distance à la nominale :

$$|x - c| = |60{,}15 - 60| = 0{,}15$$

Cette distance dépasse le rayon :

$$0{,}15 > 0{,}1$$

Le dépassement est la différence entre cette distance et le rayon :

$$0{,}15 - 0{,}1 = 0{,}05 \text{ mm}$$

**Conclusion.** Les cotes limites sont 59,9 et 60,1 mm, et la tolérance est 0,2 mm. La cale à 60,15 mm est hors tolérance, trop longue de 0,05 mm.

:::

```python run
NOMINAL = 60.0  # mm
RADIUS = 0.1  # mm, le nombre écrit après ±
measured = 60.15  # mm

lower_limit = NOMINAL - RADIUS
upper_limit = NOMINAL + RADIUS
tolerance = upper_limit - lower_limit


def show(text):
    print(text.replace(".", ","))


show(f"cotes limites : {lower_limit:.1f} et {upper_limit:.1f} mm")
show(f"tolérance : {tolerance:.1f} mm")

distance = abs(measured - NOMINAL)
verdict = "bonne" if distance <= RADIUS else "hors tolérance"
show(f"distance à la nominale : {distance:.2f} mm, {verdict}")
excess = distance - RADIUS
show(f"dépassement : {excess:.2f} mm")
```

![Exercice 2 : la cote 60 ± 0,1 autorise de 59,9 à 60,1 mm (zone verte, tolérance 0,2 mm) ; la pièce mesurée à 60,15 mm est à droite de la zone : hors tolérance](img/tol-graphe-ex1.svg)

**Sur le graphe.**

- **Zone verte.** Elle va de 59,9 à 60,1, centrée sur la nominale 60.
- **Point rouge.** Il est à 60,15, à droite du bord de la zone, à mi-chemin de 60,2.
- **Interprétation.** La cale dépasse de 0,05 mm : elle est hors tolérance, mais on peut encore la raccourcir.

## Exercice 3 — Trier trois arbres

**Difficulté : 3/5**

On mesure trois arbres Ø 50 g6, dont les écarts sont −0,009 et −0,025.

| Arbre | Diamètre mesuré |
|---|---|
| 1 | 49,989 mm |
| 2 | 49,973 mm |
| 3 | 49,981 mm |

Lesquels sont bons ?

**Solution**

Les cotes limites sont 49,975 et 49,991 mm. Les arbres 1 et 3 sont bons. L'arbre 2 est **trop petit** de 2 µm. Il est au rebut, c'est-à-dire jeté : l'usinage enlève de la matière, il n'en remet pas.

L'arbre 1 n'est qu'à 2 µm du bord. Si l'instrument se trompe de 3 µm, cet arbre peut en réalité être hors tolérance : c'est la question de l'[incertitude de mesure](incertitude-gum-budget.md).

::: demonstration

**Données.** Intervalle g6 : $[49{,}975\,;\,49{,}991]$ ; mesures 49,989 mm, 49,973 mm et 49,981 mm.

**On cherche.** Quels arbres sont bons, et avec quelle marge.

**Raisonnement.** Raisonnement par disjonction de cas : on teste l'appartenance de chaque mesure à l'intervalle. Un arbre de diamètre $a$ est bon si :

$$a_{\min} \leq a \leq a_{\max}$$

Sa marge $m$ avant le bord supérieur est :

$$m = a_{\max} - a$$

**Cas de l'arbre 1.** La mesure est entre les deux bornes :

$$49{,}975 \leq 49{,}989 \leq 49{,}991$$

**Cas de l'arbre 2.** La mesure est sous la borne inférieure :

$$49{,}973 < 49{,}975$$

Il manque la différence :

$$49{,}975 - 49{,}973 = 0{,}002 \text{ mm} = 2 \text{ µm}$$

**Cas de l'arbre 3.** La mesure est entre les deux bornes :

$$49{,}975 \leq 49{,}981 \leq 49{,}991$$

**La marge.** Avant le bord supérieur, il reste à l'arbre 1 :

$$m = 49{,}991 - 49{,}989 = 0{,}002 \text{ mm} = 2 \text{ µm}$$

**Conclusion.** Les arbres 1 et 3 sont bons. L'arbre 2 est trop petit de 2 µm. L'arbre 1 n'a que 2 µm de marge.

:::

```python run
MICROMETRES_PER_MM = 1000
LOWER_LIMIT = 49.975  # mm, Ø 50 g6
UPPER_LIMIT = 49.991  # mm
measurements = {1: 49.989, 2: 49.973, 3: 49.981}  # mm


def show(text):
    print(text.replace(".", ","))


for number, diameter in measurements.items():
    label = f"arbre {number}, {diameter} mm"
    if diameter < LOWER_LIMIT:
        shortfall = (LOWER_LIMIT - diameter) * MICROMETRES_PER_MM
        show(f"{label} : trop petit de {shortfall:.0f} µm")
    elif diameter > UPPER_LIMIT:
        excess = (diameter - UPPER_LIMIT) * MICROMETRES_PER_MM
        show(f"{label} : trop gros de {excess:.0f} µm")
    else:
        margin = min(diameter - LOWER_LIMIT, UPPER_LIMIT - diameter)
        margin_um = margin * MICROMETRES_PER_MM
        show(f"{label} : bon, marge {margin_um:.0f} µm")
```

![Exercice 3 : zone g6 de 49,975 à 49,991 mm ; l'arbre 1 à 49,989 est dedans, à 2 µm du bord ; l'arbre 2 à 49,973 est sous la zone, trop petit ; l'arbre 3 à 49,981 est dedans](img/tol-graphe-ex2.svg)

**Sur le graphe.**

- **Points verts.** Les arbres 3 et 1 sont dans la zone bleue.
- **Point rouge.** L'arbre 2 est juste à gauche du bord de la zone.
- **Trait orange.** Il montre les 2 µm qui séparent l'arbre 1 du bord droit.
- **Interprétation.** Un écart de 2 µm suffit à changer le verdict : l'instrument doit être bien plus précis que cela.

## Exercice 4 — Un ajustement serré

**Difficulté : 3/5**

Une bague est un anneau. On veut la monter en force sur un arbre, avec une presse : on choisit l'ajustement Ø 30 H7/p6. La norme donne pour l'alésage H7 les écarts 0 et $+0{,}021$ mm, et pour l'arbre p6 les écarts $+0{,}022$ et $+0{,}035$ mm.

1. Calculer les cotes limites de l'alésage et de l'arbre.
2. Calculer les jeux extrêmes $J_{\min}$ et $J_{\max}$.
3. Que signifie le signe des résultats ? La bague peut-elle tourner librement sur l'arbre ?

**Solution**

1. **Les cotes limites.** L'alésage est le trou de la bague : $A \in [30{,}000 \,;\, 30{,}021]$. Arbre : $a \in [30{,}022 \,;\, 30{,}035]$.
2. **Les jeux.** $J_{\min} = 30{,}000 - 30{,}035 = -0{,}035$ mm et $J_{\max} = 30{,}021 - 30{,}022 = -0{,}001$ mm.
3. **Le serrage.** Les deux jeux sont négatifs : l'arbre est toujours plus gros que l'alésage. C'est un **serrage**, de 1 à 35 µm : la bague ne tourne pas librement. Avec 1 µm seulement, elle tient peu : on vérifie à part que le serrage suffit pour l'effort à transmettre.

::: demonstration

**Données.** $A \in [30{,}000 \,;\, 30{,}021]$ et $a \in [30{,}022 \,;\, 30{,}035]$, en mm ; jeu $J = A - a$.

**On cherche.** Les bornes du jeu et leur signe.

**Raisonnement.** Démonstration directe : on applique les formules des pires cas, puis on lit le signe. Le jeu vérifie :

$$A_{\min} - a_{\max} \leq J \leq A_{\max} - a_{\min}$$

**Étape 1, le jeu le plus petit.** Alésage le plus petit et arbre le plus gros :

$$J_{\min} = 30{,}000 - 30{,}035 = -0{,}035$$

**Étape 2, le jeu le plus grand.** Alésage le plus grand et arbre le plus petit :

$$J_{\max} = 30{,}021 - 30{,}022 = -0{,}001$$

**Étape 3, le signe.** On a donc :

$$-0{,}035 \leq J \leq -0{,}001 < 0$$

Quelles que soient les pièces, $A - a < 0$, c'est-à-dire $A < a$.

**Conclusion.** Le jeu est toujours négatif : l'ajustement Ø 30 H7/p6 donne un serrage compris entre 1 µm et 35 µm.

:::

```python run
NOMINAL = 30.0                    # mm
BORE_DEVS = (0.0, 0.021)          # H7 : écarts inférieur et supérieur, mm
SHAFT_DEVS = (0.022, 0.035)       # p6 : écarts inférieur et supérieur, mm
UM_PER_MM = 1000

bore_min, bore_max = (NOMINAL + d for d in BORE_DEVS)
shaft_min, shaft_max = (NOMINAL + d for d in SHAFT_DEVS)
clearance_min = bore_min - shaft_max
clearance_max = bore_max - shaft_min
print(f"alésage : {bore_min:.3f} à {bore_max:.3f} mm".replace(".", ","))
print(f"arbre : {shaft_min:.3f} à {shaft_max:.3f} mm".replace(".", ","))
low = round(clearance_min * UM_PER_MM)
high = round(clearance_max * UM_PER_MM)
print(f"jeu : de {low} à {high} µm".replace("-", "−"))
if high < 0:
    print(f"serrage : de {-high} à {-low} µm")
elif low > 0:
    print("toujours du jeu")
else:
    print("ajustement incertain : jeu ou serrage selon les pièces")
```

![Exercice 4 : Ø 30 H7/p6 ; alésage H7 de 0 à +21 µm, arbre p6 de +22 à +35 µm, au-dessus ; jeu de −35 à −1 µm : serrage de 1 à 35 µm](img/tol-serrage.svg)

**Sur le graphe.**

- **Rectangle orange.** La zone de l'alésage H7, posée sur la ligne zéro.
- **Rectangle bleu.** La zone de l'arbre p6, entièrement au-dessus de celle de l'alésage.
- **Petit écart rouge.** 1 µm seulement sépare les deux zones : c'est le serrage minimal.
- **Interprétation.** Quand la zone de l'arbre est au-dessus de celle de l'alésage, le jeu est toujours négatif. Il faut une presse, ou chauffer la bague pour l'agrandir.

## Exercice 5 — Choisir l'arbre pour un jeu imposé

**Difficulté : 4/5**

Un alésage est coté $\text{Ø}\,40^{+0{,}025}_{\;\,0}$. Le bureau d'études veut un jeu compris entre 0,010 et 0,040 mm, quelles que soient les pièces.

1. Quelle cote maximale l'arbre ne doit-il pas dépasser pour garantir le jeu minimal ?
2. Quelle cote minimale doit-il respecter pour garantir le jeu maximal ?
3. Quelle est la plus grande tolérance possible pour l'arbre ? Montrer qu'elle vaut l'écart entre les deux jeux moins la tolérance de l'alésage.

**Solution**

1. **Le jeu minimal.** Il faut $A_{\min} - a_{\max} \geq 0{,}010$, donc $a_{\max} \leq 40{,}000 - 0{,}010 = 39{,}990$ mm.
2. **Le jeu maximal.** Il faut $A_{\max} - a_{\min} \leq 0{,}040$, donc $a_{\min} \geq 40{,}025 - 0{,}040 = 39{,}985$ mm.
3. **La tolérance.** $T_a = 39{,}990 - 39{,}985 = 0{,}005$ mm, soit 5 µm. On vérifie : $0{,}040 - 0{,}010 - 0{,}025 = 0{,}005$. L'alésage prend déjà 25 µm des 30 µm permis : il n'en reste que 5 pour l'arbre.

::: demonstration

**Données.** $A \in [40{,}000 \,;\, 40{,}025]$, en mm. Jeu voulu, pour tous les couples de pièces : au moins $J_{\min} = 0{,}010$ et au plus $J_{\max} = 0{,}040$.

**On cherche.** Les cotes limites $a_{\min}$ et $a_{\max}$ de l'arbre et sa tolérance.

**Raisonnement.** Démonstration directe : on écrit chaque exigence sur le pire cas qui la menace, puis on la résout comme une inéquation.

**Étape 1, le jeu minimal.** Le pire cas est le plus petit alésage avec le plus gros arbre :

$$A_{\min} - a_{\max} \geq J_{\min}$$

On ajoute $a_{\max} - J_{\min}$ aux deux membres :

$$a_{\max} \leq A_{\min} - J_{\min}$$

**Étape 2, le jeu maximal.** Le pire cas est le plus grand alésage avec le plus petit arbre :

$$A_{\max} - a_{\min} \leq J_{\max}$$

On ajoute $a_{\min} - J_{\max}$ aux deux membres :

$$a_{\min} \geq A_{\max} - J_{\max}$$

**Étape 3, la relation générale.** L'arbre a la plus grande tolérance possible quand ses deux cotes sont exactement aux limites trouvées. On les soustrait :

$$T_a = a_{\max} - a_{\min} = (A_{\min} - J_{\min}) - (A_{\max} - J_{\max})$$

On regroupe, avec $T_A = A_{\max} - A_{\min}$ :

$$T_a = (J_{\max} - J_{\min}) - T_A$$

**Étape 4, les valeurs.** La plus grande cote de l'arbre :

$$a_{\max} = 40{,}000 - 0{,}010 = 39{,}990$$

La plus petite :

$$a_{\min} = 40{,}025 - 0{,}040 = 39{,}985$$

La tolérance :

$$T_a = (0{,}040 - 0{,}010) - 0{,}025 = 0{,}005$$

**Conclusion.** L'arbre doit mesurer entre 39,985 et 39,990 mm. Sa tolérance est de 5 µm au plus, car les deux pièces se partagent la plage de jeu de 30 µm.

:::

```python run
BORE_MIN = 40.000         # mm
BORE_MAX = 40.025         # mm
CLEARANCE_MIN = 0.010     # mm
CLEARANCE_MAX = 0.040     # mm
UM_PER_MM = 1000

shaft_max = BORE_MIN - CLEARANCE_MIN
shaft_min = BORE_MAX - CLEARANCE_MAX
shaft_tol = shaft_max - shaft_min
bore_tol = BORE_MAX - BORE_MIN
print(f"arbre : de {shaft_min:.3f} à {shaft_max:.3f} mm".replace(".", ","))
print(f"tolérance de l'arbre : {shaft_tol * UM_PER_MM:.0f} µm")
clearance_range = CLEARANCE_MAX - CLEARANCE_MIN
print(f"vérification : {clearance_range * UM_PER_MM:.0f} = "
      f"{bore_tol * UM_PER_MM:.0f} + {shaft_tol * UM_PER_MM:.0f} µm")
```

![Exercice 5 : alésage Ø 40 de 0 à +25 µm ; pour un jeu de 10 à 40 µm, l'arbre doit aller de −15 à −10 µm, soit 39,985 à 39,990 mm, tolérance 5 µm ; 25 + 5 = 30 = 40 − 10](img/tol-jeu-vise.svg)

**Sur le graphe.**

- **Flèche verte.** Le jeu minimal de 10 µm, entre le bas de l'alésage et le haut de l'arbre.
- **Flèche violette.** Le jeu maximal de 40 µm, entre le haut de l'alésage et le bas de l'arbre.
- **Rectangle bleu.** La zone de l'arbre, très étroite : 5 µm, de −15 à −10 µm.
- **Interprétation.** Une plage de jeu étroite se paie par des tolérances serrées ; pour élargir celle de l'arbre, il faudrait resserrer celle de l'alésage.

## Exercice 6 — Le jeu réel d'un palier

**Difficulté : 4/5**

Un réducteur est une boîte à engrenages, et son **carter** en est l'enveloppe. Un carter vient d'être usiné : son alésage mesure 50,012 mm. On veut y monter un arbre avec un jeu d'au moins 0,005 mm.

1. Quel diamètre l'arbre ne doit-il pas dépasser ?
2. Un arbre Ø 50 g6 convient-il ?
3. Entre quelles valeurs le jeu réel sera-t-il avec un arbre g6 ?

**Solution**

1. L'arbre ne doit pas dépasser 50,007 mm.
2. Un arbre g6 mesure au plus 49,991 mm, moins que 50,007 mm : **tout arbre g6 convient**.
3. Le jeu réel est compris entre 21 et 37 µm, bien dans la plage prévue par le plan (9 à 50 µm). Le calcul du plan prend le pire cas sur les deux pièces ; une fois l'alésage connu, la plage se resserre.

::: demonstration

**Données.** Alésage mesuré $A = 50{,}012$ mm ; jeu voulu d'au moins $j = 0{,}005$ mm ; arbre g6, $a \in [49{,}975\,;\,49{,}991]$, en mm.

**On cherche.** Le plus gros arbre permis, puis les bornes du jeu avec un arbre g6.

**Raisonnement.** Démonstration directe : on résout une inéquation du premier degré, puis on encadre le jeu.

**Étape 1, la condition.** Le jeu est l'alésage moins l'arbre :

$$A - a \geq j$$

On isole $a$ en ajoutant $a - j$ aux deux membres :

$$a \leq A - j$$

L'alésage est connu. Le jeu ne dépend plus que de l'arbre :

$$A - a_{\max} \leq J \leq A - a_{\min}$$

**Étape 2, l'arbre permis.** On remplace par les valeurs :

$$a \leq 50{,}012 - 0{,}005 = 50{,}007$$

Le plus gros arbre g6 respecte cette borne :

$$a_{\max} = 49{,}991 \leq 50{,}007$$

**Étape 3, le jeu réel.** Le jeu le plus petit vient de l'arbre le plus gros :

$$J_{\min} = 50{,}012 - 49{,}991 = 0{,}021 \text{ mm} = 21 \text{ µm}$$

Le jeu le plus grand vient de l'arbre le plus petit :

$$J_{\max} = 50{,}012 - 49{,}975 = 0{,}037 \text{ mm} = 37 \text{ µm}$$

**Conclusion.** L'arbre ne doit pas dépasser 50,007 mm. Tout arbre g6 convient, et le jeu réel est compris entre 21 et 37 µm.

:::

```python run
MICROMETRES_PER_MM = 1000
BORE = 50.012  # mm, alésage mesuré
REQUIRED_CLEARANCE = 0.005  # mm
SHAFT_MIN = 49.975  # mm, Ø 50 g6
SHAFT_MAX = 49.991  # mm

shaft_limit = BORE - REQUIRED_CLEARANCE
print(f"arbre au plus : {shaft_limit:.3f} mm".replace(".", ","))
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

![Exercice 6 : 1. le palier, un alésage usiné à 50,012 mm reçoit un arbre g6. 2. Diagramme des écarts : l'alésage réel est à +12 µm ; pour un jeu d'au moins 5 µm, l'arbre doit rester sous +7 µm ; la zone g6 (−25 à −9 µm) est bien dessous ; jeu réel de 21 à 37 µm](img/tol-graphe-ex3.svg)

**Sur le graphe.**

- **Ligne orange.** L'alésage réel est à +12 µm.
- **Ligne rouge en tirets.** Elle est à +7 µm, 5 µm plus bas : l'arbre ne doit pas la dépasser.
- **Rectangle g6.** Il va de −25 à −9 µm, bien en dessous de la limite.
- **Flèches.** De l'alésage au haut du rectangle, 21 µm en vert ; jusqu'au bas, 37 µm en violet.
- **Interprétation.** Le jeu réel tient dans une plage de 16 µm, la tolérance de l'arbre seul.

## Exercice 7 — Régler le tour d'après un lot mesuré (exercice pivot : réglage de production)

**Difficulté : 5/5**

Un tour est une machine qui fait tourner la pièce devant un outil. Celui-ci produit 400 arbres par jour, cotés Ø 20 ± 0,02. Le contrôleur mesure 20 arbres pris au hasard dans la production, au centième de millimètre.

Un arbre trop gros peut être repris, c'est-à-dire usiné une seconde fois, pour 4 €. Un arbre trop petit est jeté.

![Exercice 7 : 20 arbres Ø 20 ± 0,02 ; diamètres mesurés 20,00 (2 arbres), 20,01 (5), 20,02 (6), 20,03 (5), 20,04 (2) ; zone de 19,98 à 20,02 mm ; 400 arbres par jour, reprise à 4 €](img/tol-lot.svg)

**Rappel.** [La moyenne d'une série](../fil-4-statistiques/statistiques-descriptives.md) donnée par valeurs et effectifs : $\bar{x} = (n_1 x_1 + n_2 x_2 + \dots) / N$, où $N$ est l'effectif total.

**Rappel.** [Appliquer un pourcentage](../fil-1-linearite/proportionnalite-fonctions.md) : prendre $p\,\%$ d'une quantité, c'est la multiplier par $p / 100$.

1. Donner l'intervalle de tolérance. Combien d'arbres de l'échantillon sont hors tolérance, et de quel côté ?
2. Quel pourcentage cela représente-t-il ? Si la production a la même répartition, combien coûtent les reprises par jour ?
3. Calculer le diamètre moyen de l'échantillon. De combien faut-il baisser le diamètre pour centrer la production sur 20 mm ? De combien l'outil doit-il se rapprocher de l'axe ?
4. Après cette correction, chaque diamètre baisse de la même quantité. Les 20 arbres seraient-ils tous bons ? Quelle décision prendre ?

**Solution**

1. **Les hors tolérance.** L'intervalle est $[19{,}98 \,;\, 20{,}02]$. Les arbres à 20,03 (5) et 20,04 (2) sont au-dessus : 7 arbres trop gros, aucun trop petit.
2. **Le coût.** $7 / 20 = 0{,}35$, soit 35 %. Sur 400 arbres : $400 \times 0{,}35 = 140$ reprises, soit $140 \times 4 = 560$ € par jour.
3. **Le réglage.** La moyenne vaut 20,02 mm : il faut baisser le diamètre de 0,02 mm. Le diamètre de l'arbre vaut deux fois son rayon : l'outil doit avancer de 0,01 mm vers l'axe.
4. **Après correction.** Les diamètres iraient de 19,98 à 20,02 : les 20 arbres seraient bons, sans aucune marge. On corrige l'outil, puis on mesure un nouvel échantillon. Vingt arbres ne prouvent pas que les 380 autres seront tous bons.

::: demonstration

**Données.**

- **Tolérance.** L'intervalle $[19{,}98 \,;\, 20{,}02]$, en mm.
- **Échantillon.** 20 arbres : 20,00 (2 arbres), 20,01 (5), 20,02 (6), 20,03 (5), 20,04 (2).
- **Production.** 400 arbres par jour ; une reprise coûte 4 €.

**On cherche.** La part hors tolérance, son coût, la correction qui centre la production et le résultat de cette correction.

**Raisonnement.** Démonstration directe. On compte les arbres hors de l'intervalle, puis on passe à la production par proportionnalité. La moyenne donne ensuite le décalage du réglage.

**Étape 1, les formules.** On note $n$ le nombre d'arbres hors tolérance et $N$ l'effectif de l'échantillon. La part hors tolérance est la fréquence :

$$f = \frac{n}{N}$$

La moyenne des diamètres est :

$$\bar{x} = \frac{n_1 x_1 + n_2 x_2 + \dots}{N}$$

**Étape 2, les arbres hors tolérance.** 20,03 et 20,04 dépassent 20,02. Les autres valeurs sont dans l'intervalle. Donc $n = 5 + 2 = 7$.

**Étape 3, la part et le coût.** La part vaut :

$$f = \frac{7}{20} = 0{,}35$$

Sur 400 arbres, cela fait $400 \times 0{,}35 = 140$ reprises, soit $140 \times 4 = 560$ € par jour.

**Étape 4, la moyenne.** On écrit chaque diamètre comme 20 plus un écart, pour calculer plus simplement :

$$\bar{x} = 20 + \frac{2 \times 0 + 5 \times 0{,}01 + 6 \times 0{,}02 + 5 \times 0{,}03 + 2 \times 0{,}04}{20}$$

Le numérateur vaut $0{,}05 + 0{,}12 + 0{,}15 + 0{,}08 = 0{,}40$ :

$$\bar{x} = 20 + \frac{0{,}40}{20} = 20{,}02$$

**Étape 5, la correction.** Pour centrer sur 20, on retire $20{,}02 - 20 = 0{,}02$ mm au diamètre. Le diamètre de l'arbre vaut deux fois son rayon : l'outil avance de $0{,}02 / 2 = 0{,}01$ mm.

**Étape 6, après la correction.** Les mesures sont comprises entre 20,00 et 20,04. On retire 0,02 à chaque membre :

$$20{,}00 - 0{,}02 \leq x - 0{,}02 \leq 20{,}04 - 0{,}02$$

Donc $19{,}98 \leq x - 0{,}02 \leq 20{,}02$ : les 20 valeurs sont dans la tolérance.

**Conclusion.** 35 % des arbres de l'échantillon sont trop gros. À ce rythme, les reprises coûtent 560 € par jour. En avançant l'outil de 0,01 mm, le diamètre moyen passe de 20,02 à 20,00 mm et tout l'échantillon entre dans la tolérance.

:::

```python run
NOMINAL = 20.00             # mm
HALF_TOLERANCE = 0.02       # mm, le ± du plan
# diamètre en mm : nombre d'arbres
SAMPLE = {20.00: 2, 20.01: 5, 20.02: 6, 20.03: 5, 20.04: 2}
DAILY_OUTPUT = 400          # arbres par jour
REWORK_COST = 4             # € par arbre trop gros
ROUNDING = 6                # décimales gardées pour comparer


def is_good(diameter):
    return round(abs(diameter - NOMINAL), ROUNDING) <= HALF_TOLERANCE


def show(text):
    print(text.replace(".", ","))


total = sum(SAMPLE.values())
too_big = sum(n for d, n in SAMPLE.items() if not is_good(d) and d > NOMINAL)
share = too_big / total
reworked = DAILY_OUTPUT * share
show(f"trop gros : {too_big} sur {total}, soit {share * 100:.0f} %")
show(f"reprises : {reworked:.0f} arbres, {reworked * REWORK_COST:.0f} € par jour")

mean = sum(d * n for d, n in SAMPLE.items()) / total
shift = round(mean - NOMINAL, ROUNDING)
show(f"moyenne : {mean:.2f} mm ; diamètre à baisser de {shift:.2f} mm")
show(f"outil à avancer de {shift / 2:.2f} mm")

corrected = {round(d - shift, 2): n for d, n in SAMPLE.items()}
bad = sum(n for d, n in corrected.items() if not is_good(d))
show(f"après : de {min(corrected):.2f} à {max(corrected):.2f} mm")
print(f"hors tolérance après correction : {bad}")
```

![Exercice 7 : avant, moyenne 20,02 mm et 7 arbres sur 20 au-dessus de 20,02, soit 35 % ; après une correction de −0,02 mm sur le diamètre, valeurs de 19,98 à 20,02, moyenne 20,00, tous dans la zone ; avant la correction, 140 reprises et 560 € par jour](img/tol-lot-graphe.svg)

**Sur le graphe.**

- **À gauche.** La série est décalée vers le haut de la zone verte : les barres orange dépassent 20,02.
- **À droite.** La même série glisse de 0,02 mm vers la gauche : elle remplit toute la zone, sans en sortir.
- **Les bords.** Les deux barres extrêmes sont sur les limites 19,98 et 20,02 : il ne reste aucune marge.
- **Interprétation.** Le défaut vient d'abord du réglage : la série était mal placée. Son étalement, lui, tient tout juste dans la tolérance.

**Décision : on avance l'outil de 0,01 mm vers l'axe, puis on mesure un nouvel échantillon. Si des arbres sortent encore de la zone, le réglage ne suffit plus : il faut réduire l'écart entre les pièces, par exemple avec un outil neuf.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un plan donne une nominale de 30 mm, un écart supérieur de +0,2 et un écart inférieur de −0,1. Quelles sont les cotes limites et la tolérance ?
2. Une cale est cotée 80 ± 0,05. Elle mesure 79,94 mm. Est-elle bonne ?
3. Une tolérance vaut 0,018 mm. Combien cela fait-il de micromètres ?
4. Un alésage mesure entre 12,00 et 12,02 mm, un arbre entre 11,97 et 11,99 mm.
   - **Question a.** Quel est le jeu le plus petit ?
   - **Question b.** Quel est le jeu le plus grand ?
5. Cette question vient du cours sur la proportionnalité. Dans un lot de 40 pièces, 6 sont hors tolérance. Quel pourcentage cela fait-il ?

**Solution**

1. **29,9 mm et 30,2 mm, tolérance 0,3 mm.** On ajoute chaque écart à 30. La tolérance est 0,2 plus 0,1, car soustraire −0,1 revient à ajouter 0,1. À revoir : [Les cotes limites](#les-cotes-limites) et [La tolérance](#la-tolerance).
2. **Non.** Elle est à 0,06 mm de la nominale, plus que les 0,05 mm permis. Elle est trop petite de 0,01 mm. À revoir : [La cote symétrique](#la-cote-symetrique).
3. **18 µm.** On multiplie par 1 000. À revoir : le piège n°3 dans [Pièges classiques](#pieges-classiques).
4. **Le jeu va de 0,01 à 0,05 mm.** À revoir : [Le jeu d'un ajustement](#le-jeu-d-un-ajustement).
   - **Réponse a.** 0,01 mm : le plus petit alésage, 12,00, moins le plus gros arbre, 11,99.
   - **Réponse b.** 0,05 mm : le plus grand alésage, 12,02, moins le plus petit arbre, 11,97.
5. **15 %.** 6 divisé par 40 donne 0,15. À revoir : [Proportionnalité et fonctions](../fil-1-linearite/proportionnalite-fonctions.md).

## L'essentiel

- Une cote de plan est une cote nominale et deux écarts, chacun avec son signe ; on ajoute chaque écart à la nominale :
  - $\boldsymbol{\text{cote}_{\max} = \text{nominale} + es}$
  - $\boldsymbol{\text{cote}_{\min} = \text{nominale} + ei}$
- La tolérance est la longueur de l'intervalle, pas un écart :
  - $\boldsymbol{T = es - ei}$
- Une cote symétrique, écrite avec ±, limite la distance à la nominale :
  - $\boldsymbol{|x - c| \leq r}$
- Le jeu est le diamètre de l'alésage moins celui de l'arbre ; on calcule ses pires cas :
  - $\boldsymbol{J_{\min} = A_{\min} - a_{\max}}$
  - $\boldsymbol{J_{\max} = A_{\max} - a_{\min}}$
- Un jeu négatif est un serrage : l'arbre est plus gros que le trou.
- Les tolérances se discutent en micromètres : 1 000 µm font 1 mm.
- À quoi cela sert : lire un plan, trier des pièces, choisir un ajustement, régler une machine.
- Image mentale : une porte de garage. La voiture passe si elle est moins large que la porte ; la différence de largeur est le jeu.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver les cotes limites | nominale + $es$ et nominale + $ei$, avec les signes | Les formules, exercice 1 |
| Calculer une tolérance | $T = es - ei$ | Les formules |
| Passer des millimètres aux micromètres | multiplier par 1 000 | Pièges classiques |
| Lire une cote $c \pm r$ | $\lvert x - c \rvert \leq r$ ; tolérance $2r$ | Exercice 2 |
| Trier des pièces mesurées | comparer chaque mesure aux deux cotes limites | Exercice 3 |
| Calculer le jeu d'un ajustement | $J_{\min} = A_{\min} - a_{\max}$ et $J_{\max} = A_{\max} - a_{\min}$ | Exemple travaillé |
| Reconnaître un serrage | $J_{\max} < 0$ | Exercice 4 |
| Partager une plage de jeu | $J_{\max} - J_{\min}$ = tolérance de l'alésage + tolérance de l'arbre | Exercice 5 |
| Garantir un jeu avec un alésage déjà mesuré | arbre ≤ alésage − jeu voulu | Exercice 6 |
| Recentrer un réglage de tour | moyenne des pièces − nominale ; déplacer l'outil de la moitié | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Arnaud Bodin, Niels Borne et Laura Desideri, *Les nombres réels*, Exo7](https://exo7.emath.fr/cours/ch_reels.pdf) : règles de calcul, inégalités et valeur absolue, pour les quatre démonstrations.
- [Université de Biskra, *Tolérances dimensionnelles et ajustements*, chapitre 5](https://ar.univ-biskra.dz/enseignant/bensaada/5%20Tolerances%20et%20ajustements%2027%20pages.pdf) : définitions des cotes limites, des écarts, de la tolérance, du jeu et du serrage.
- [Édouard Rivière-Lorphèvre, *Dessin technique, métrologie dimensionnelle et CAO*, université de Mons, 2022](https://orbi.umons.ac.be/handle/20.500.12907/55546) : sens de la lettre et du chiffre, tableaux des écarts ISO, coût d'une tolérance étroite (chapitre 5).

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Le cours : Les intervalles - Seconde](https://youtu.be/mvJy4LVCmRI)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Le cours : Valeur absolue - Seconde](https://youtu.be/5-rUuceEgAE)
- [Vidéo — Hey m'sieur ! : Les ajustements (COURS)](https://youtu.be/evoyZkXsiXg)
- [Vidéo — PTSI 1 : Caractériser un ajustement, calcul des jeux mini et maxi](https://youtu.be/smQ1O4Jnnug)
- [YouTube — cotation, tolérances et cotes limites](https://www.youtube.com/results?search_query=cotation+tol%C3%A9rance+cotes+limites+%C3%A9cart+sup%C3%A9rieur+inf%C3%A9rieur)
- [YouTube — ajustements ISO H7/g6, jeu minimal et maximal](https://www.youtube.com/results?search_query=ajustement+H7+g6+jeu+mini+maxi)
- [Wikipédia, ajustement (mécanique)](https://fr.wikipedia.org/wiki/Ajustement_(m%C3%A9canique))
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
