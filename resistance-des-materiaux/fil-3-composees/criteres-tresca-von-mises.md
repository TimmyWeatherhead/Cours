---
id: Timmy-RDM-CMP-CTRE-001
titre: "Critères de limite élastique : Tresca et von Mises"
niveau: avance
classe: BAC+3
tags: [licence, BC06, critère de limite élastique, Tresca, von Mises, contrainte équivalente, contraintes principales, arbre, Eurocode 3]
metiers: [Conception mécanique et calcul]
ordre: 4
resume: L'essai de traction donne une seule limite, pour une seule contrainte. Une pièce réelle en porte plusieurs à la fois. Un critère les réunit en une contrainte équivalente, que l'on compare à cette limite. Ce cours démontre les deux critères des métaux ductiles, montre qu'ils diffèrent d'au plus 13,4 %, puis les applique à un arbre, une charpente, un réservoir et une vis.
---

> **Fil rouge 3 (sollicitations composées et critères)** · **Vient de** : [état de contrainte et cercle de Mohr](etat-contrainte-cercle-mohr.md), [flexion et torsion des arbres](flexion-torsion-arbres.md), [contrainte, déformation et essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md) · **Sert à** : [fatigue des pièces](../fil-5-fatigue/haigh-goodman-miner.md), [éléments finis en deux dimensions](../fil-6-elements-finis/elements-finis-plans.md)

> **Programme officiel** · Licence Mécanique, fiche nationale RNCP38977 (France compétences) · bloc BC06 « Utiliser des concepts théoriques pour résoudre des problèmes d'ingénierie mécanique en industrie ou en bureau d'études » (compétence « Utiliser les notions de champ de force, déplacement, vitesse, déformation et contrainte pour proposer des applications simples » : contraintes principales, contrainte équivalente, critères de limite élastique de Tresca et de von Mises) ; repère : ressource R4.02 « Dimensionnement des Structures », point « Caractériser et interpréter un état de contraintes et de déformation 1D, 2D, 3D local et valider la tenue mécanique », du programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022)

**À la fin de ce cours, vous saurez :**

- calculer la contrainte équivalente de Tresca et celle de von Mises (exercices 1 et 3) ;
- choisir la bonne formule pour un point qui porte $\sigma$ et $\tau$ (exercices 2, 4 et 7) ;
- dire quand les deux critères donnent des avis différents (exercices 3, 4 et 5) ;
- dimensionner un arbre ou une paroi avec chaque critère (exercices 5 et 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une limite mesurée pour une seule contrainte

L'[essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md) donne la **limite élastique** $R_e$ d'un acier : 235 MPa pour le S235. Pendant l'essai, chaque petit cube de l'éprouvette ne porte qu'**une seule contrainte**, la contrainte normale $\sigma$ dans l'axe. On dit que l'état de contrainte est **uniaxial**.

Une pièce de machine travaille autrement. À la surface de l'arbre du treuil, la flexion donne une contrainte normale $\sigma$ et la torsion une contrainte tangentielle $\tau$, **en même temps**. L'état de contrainte est **multiaxial**. Le dessin 1 montre les deux situations.

![Pourquoi un critère : 1. dans l'essai de traction, l'éprouvette ne porte qu'une contrainte normale σ, et la limite est σ = Re ; 2. à la surface de l'arbre du treuil, la matière porte à la fois σ (flexion) et τ (torsion) : on ne sait pas les comparer à Re sans critère, qui les réunit en une contrainte équivalente σéq](img/cri-essai-multiaxial.svg)

::: facile
L'essai de traction tire dans un seul sens.
Il donne une seule limite : Re = 235 MPa.
Une vraie pièce porte souvent σ et τ ensemble.
Pour comparer 2 contraintes à 1 seule limite,
il faut une règle qui les réunit.
:::

## La contrainte équivalente

On ne peut pas faire un essai pour chaque combinaison de $\sigma$ et de $\tau$. On choisit donc une **hypothèse physique** sur ce qui déclenche la plastification. On en tire une **contrainte équivalente** $\sigma_{\text{éq}}$ : la contrainte de traction simple qui serait aussi dangereuse que l'état réel.

Un **critère de limite élastique** s'écrit alors comme une condition de résistance du fil 1 :

$$\sigma_{\text{éq}} \leq R_e \qquad \text{ou, en calcul,} \qquad \sigma_{\text{éq}} \leq R_{pe} = \frac{R_e}{s}$$

::: facile
On invente une contrainte de traction « équivalente ».
Elle est aussi dangereuse que l'état réel.
On la note σéq.
On la compare à Re, comme en traction simple.
:::

## Deux hypothèses pour les métaux ductiles

Les aciers de construction sont **ductiles** : ils plastifient par **glissement** de plans d'atomes, et ce glissement est piloté par le cisaillement. Deux hypothèses le traduisent.

- **Tresca** (1864) : la plastification commence quand le **cisaillement maximal** atteint celui de l'essai de traction à la limite.
- **von Mises** (1913) : elle commence quand l'**énergie de distorsion**, l'énergie qui change la forme sans changer le volume, atteint celle de l'essai à la limite.

Les deux critères ne dépendent ni du signe des contraintes ni d'une pression uniforme : une bille d'acier pleine plongée au fond de la mer ne plastifie pas.

```mermaid
flowchart TB
    A["Essai de traction :<br/>une limite Re"] --> C["Critère de<br/>limite élastique"]
    B["État réel :<br/>σ et τ ensemble"] --> C
    C --> T["Tresca :<br/>cisaillement max"]
    C --> M["von Mises :<br/>énergie de distorsion"]
    T --> E["σéq ≤ Rpe"]
    M --> E
```

> **À retenir** : un critère transforme un état de contrainte multiaxial en **une seule contrainte équivalente** $\sigma_{\text{éq}}$. On la compare à $R_e$ (ou à $R_{pe}$) comme en traction simple. Tresca est un peu plus prudent que von Mises, avec au plus 13,4 % d'écart (rapport $\sqrt{3}/2$).

::: facile
Un acier se déforme pour de bon quand ses atomes glissent.
Le glissement vient du cisaillement.
Tresca regarde le plus grand cisaillement.
Von Mises regarde l'énergie qui change la forme.
Les 2 donnent presque le même résultat.
:::

# Les formules

## Les contraintes principales

Le [cours du cercle de Mohr](etat-contrainte-cercle-mohr.md) montre qu'en tout point d'une pièce il existe trois facettes perpendiculaires sans contrainte tangentielle. Leurs contraintes normales sont les **contraintes principales**, rangées ainsi :

$$\sigma_1 \geq \sigma_2 \geq \sigma_3$$

En **contraintes planes** (état $\sigma_x$, $\sigma_y$, $\tau_{xy}$ dans le plan $(\vec{x}, \vec{y})$), la troisième direction $\vec{z}$ est principale, de contrainte nulle. Les deux contraintes principales du plan, notées $\sigma_{I}$ et $\sigma_{II}$ comme dans le cours du cercle de Mohr, valent :

$$\sigma_{I,\,II} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$$

::: demonstration Les contraintes principales du plan

**Données.** Un état plan $\sigma_x$, $\sigma_y$, $\tau_{xy}$.

**On cherche.** Les contraintes normales $\lambda$ des facettes sans contrainte tangentielle.

**Raisonnement.** Démonstration directe : ces contraintes sont les valeurs propres du tableau des contraintes. On résout l'équation du second degré qui les donne.

:::: calcul Valeurs propres du tableau des contraintes
- [3] Les valeurs propres annulent le déterminant :

  $$(\sigma_x - \lambda)(\sigma_y - \lambda) - \tau_{xy}^2 = 0$$

- [4] On développe : $\lambda^2 - (\sigma_x + \sigma_y)\,\lambda + \sigma_x\,\sigma_y - \tau_{xy}^2 = 0$.
- [3] Le discriminant se met sous la forme d'une somme de carrés :

  $$\Delta = (\sigma_x + \sigma_y)^2 - 4\,(\sigma_x\,\sigma_y - \tau_{xy}^2) = (\sigma_x - \sigma_y)^2 + 4\,\tau_{xy}^2$$

- [4] $\Delta \geq 0$ : il y a toujours deux solutions réelles, $(\sigma_x + \sigma_y \pm \sqrt{\Delta})/2$. On fait entrer le facteur $1/2$ sous la racine.
- [1] Résultat :

  $$\sigma_{I,\,II} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$$

::::

**Conclusion.** Les deux contraintes principales du plan, en MPa, sont le centre du cercle de Mohr plus ou moins son rayon.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Symétrie du tenseur des contraintes, contraintes principales », p. 18 et 19](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

**Ce que cela représente.**

- **Données.** Le point A de l'arbre du treuil de diamètre 45 mm : $\sigma_x = 41{,}1$ MPa, $\sigma_y = 0$, $\tau_{xy} = 27{,}4$ MPa.
- **Méthode.** Centre du cercle de Mohr $c = (\sigma_x + \sigma_y)/2 = \sigma_x / 2 = 20{,}6$ MPa et rayon $R = \sqrt{(\sigma_x/2)^2 + \tau_{xy}^2} = \sqrt{20{,}6^2 + 27{,}4^2} = 34{,}3$ MPa.
- **Résultat.** $\sigma_I = c + R \approx 54{,}8$ MPa et $\sigma_{II} = c - R \approx -13{,}7$ MPa (valeurs non arrondies) ; rangées avec la contrainte nulle : $\sigma_1 = 54{,}8$, $\sigma_2 = 0$, $\sigma_3 = -13{,}7$ MPa.
- **Interprétation.** Le rangement compte : la contrainte nulle, hors du plan, peut être $\sigma_1$, $\sigma_2$ ou $\sigma_3$ selon les signes de $\sigma_I$ et $\sigma_{II}$.

## Le critère de Tresca : le cisaillement maximal

Sur le cercle de Mohr, le **cisaillement maximal** en un point est le rayon du plus grand des trois cercles, celui qui va de $\sigma_3$ à $\sigma_1$ : $\tau_{\max} = (\sigma_1 - \sigma_3)/2$. C'est démontré dans le cours sur le [cercle de Mohr](etat-contrainte-cercle-mohr.md#le-cisaillement-maximal). Le critère de Tresca compare ce cisaillement à celui de l'essai de traction :

$$\sigma_{\text{éq,T}} = \sigma_1 - \sigma_3 \leq R_e$$

::: demonstration La contrainte équivalente de Tresca

**Données.** L'hypothèse de Tresca : la matière reste élastique tant que $\tau_{\max}$ ne dépasse pas sa valeur dans l'essai de traction à la limite.

**On cherche.** La contrainte de traction simple qui donne le même cisaillement maximal.

**Raisonnement.** Démonstration directe : on calcule $\tau_{\max}$ dans l'essai, puis on écrit l'hypothèse.

:::: calcul Du cisaillement maximal à la contrainte équivalente
- [3] Dans l'essai, $\sigma_1 = \sigma$ et $\sigma_2 = \sigma_3 = 0$, donc $\tau_{\max} = \sigma/2$. À la limite, $\tau_{\max} = R_e/2$.
- [3] L'hypothèse s'écrit :

  $$\frac{\sigma_1 - \sigma_3}{2} \leq \frac{R_e}{2}$$

- [4] On multiplie les deux membres par 2, positif : le sens de l'inégalité ne change pas.
- [1] Résultat :

  $$\sigma_1 - \sigma_3 \leq R_e$$

::::

**Conclusion.** Une traction simple de valeur $\sigma_1 - \sigma_3$, en MPa, est aussi dangereuse que l'état réel, au sens de Tresca.

**Source.** [David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), 2001, p. 2 à 4, en anglais](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf)

:::

**Ce que cela représente.**

- **Données.** Un état triaxial $\sigma_1 = 150$ MPa, $\sigma_2 = 50$ MPa, $\sigma_3 = -50$ MPa, acier S235.
- **Méthode.** On ne garde que les deux contraintes extrêmes : $\sigma_{\text{éq,T}} = \sigma_1 - \sigma_3 = 150 - (-50) = 200$ MPa.
- **Résultat.** $\sigma_{\text{éq,T}} = 200 \text{ MPa} \leq 235$ MPa, soit $\tau_{\max} = 100 \text{ MPa} \leq 117{,}5$ MPa : élastique.
- **Interprétation.** La contrainte intermédiaire $\sigma_2$ n'intervient pas : c'est la faiblesse du critère, et aussi sa simplicité.

![Critère de Tresca sur les cercles de Mohr (demi-cercles τ ≥ 0, même échelle sur σ et τ) : 1. essai de traction à la limite, cercle de 0 à Re = 235 MPa, cisaillement maximal Re/2 = 117,5 MPa ; 2. état σ1 = 150 MPa, σ2 = 50 MPa, σ3 = −50 MPa : le plus grand cercle, de σ3 à σ1, a pour rayon τmax = 100 MPa, sous la limite 117,5 MPa](img/cri-tresca-mohr.svg)

Les cercles de Mohr suivent la convention du cours du cercle de Mohr ($\sigma$ en abscisse, $\tau$ en ordonnée, même échelle). Chaque cercle est symétrique par rapport à l'axe $\sigma$. On n'en dessine que la moitié haute, car seuls les rayons comptent ici.

## Le critère de von Mises : l'énergie de distorsion

Un cube de matière chargé stocke une énergie élastique. Une partie change son **volume**, l'autre change sa **forme** : c'est l'**énergie de distorsion**. Par unité de volume, elle vaut :

$$W_d = \frac{1 + \nu}{6\,E}\left[(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right]$$

::: demonstration L'énergie de distorsion

**Données.** Un cube de matière élastique et isotrope, de module d'Young $E$ et de coefficient de Poisson $\nu$, porte $\sigma_1$, $\sigma_2$ et $\sigma_3$. La [loi de Hooke en trois dimensions](../fil-6-elements-finis/elasticite-3d.md) donne $\varepsilon_1 = (\sigma_1 - \nu\sigma_2 - \nu\sigma_3)/E$, et de même pour les deux autres.

**On cherche.** La part de l'énergie qui change la forme sans changer le volume.

**Raisonnement.** Démonstration directe : on sépare chaque contrainte en une moyenne, qui agit comme une pression, et un écart à cette moyenne.

:::: calcul Séparation de l'énergie élastique
- [3] Énergie par unité de volume, demi-somme des produits contrainte par déformation :

  $$W = \frac{\sigma_1^2 + \sigma_2^2 + \sigma_3^2 - 2\nu\,(\sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1)}{2E}$$

- [3] On pose $\sigma_i = \sigma_m + s_i$, où $\sigma_m$ est la moyenne des trois contraintes. La somme des écarts $s_i$ est donc nulle.
- [4] L'allongement relatif de volume vaut $\varepsilon_1 + \varepsilon_2 + \varepsilon_3 = (1 - 2\nu)(\sigma_1 + \sigma_2 + \sigma_3)/E$. Les écarts $s_i$, de somme nulle, ne changent pas le volume : ils ne font que changer la forme.
- [4] Dans $W$, les produits qui mêlent $\sigma_m$ et les $s_i$ ont pour somme $(1 - 2\nu)\,\sigma_m\,(s_1 + s_2 + s_3)/E = 0$. L'énergie est donc la somme de celle de $\sigma_m$ et de celle des $s_i$.
- [3] Énergie des écarts seuls :

  $$W_d = \frac{s_1^2 + s_2^2 + s_3^2 - 2\nu\,(s_1 s_2 + s_2 s_3 + s_3 s_1)}{2E}$$

- [4] Le carré de $s_1 + s_2 + s_3 = 0$ donne $2\,(s_1 s_2 + s_2 s_3 + s_3 s_1) = -(s_1^2 + s_2^2 + s_3^2)$. Donc $W_d = (1 + \nu)(s_1^2 + s_2^2 + s_3^2)/(2E)$.
- [4] De même, $(s_1 - s_2)^2 + (s_2 - s_3)^2 + (s_3 - s_1)^2 = 3\,(s_1^2 + s_2^2 + s_3^2)$. Et $s_1 - s_2 = \sigma_1 - \sigma_2$ : la moyenne s'élimine.
- [1] Résultat :

  $$W_d = \frac{1 + \nu}{6\,E}\left[(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right]$$

::::

**Conclusion.** L'énergie de distorsion, en J/m³, ne dépend que des écarts entre contraintes principales. Une pression uniforme ne la change pas.

**Source.** [David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), 2001, p. 5, en anglais](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf) pour l'hypothèse sur l'énergie des écarts à la moyenne ; le calcul est mené pour ce cours.

:::

Le critère de von Mises égale $W_d$ à sa valeur dans l'essai de traction à la limite. On obtient la contrainte équivalente de von Mises :

$$\sigma_{\text{éq,VM}} = \sqrt{\frac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}} \leq R_e$$

::: demonstration La contrainte équivalente de von Mises

**Données.** L'énergie de distorsion $W_d$ ; sa valeur limite est celle de l'essai de traction à $\sigma = R_e$.

**On cherche.** La contrainte de traction simple qui donne la même énergie de distorsion.

**Raisonnement.** Démonstration directe : on calcule la valeur limite, on écrit l'hypothèse, puis on simplifie.

:::: calcul Contrainte équivalente de von Mises à partir de l'énergie de distorsion
- [3] Dans l'essai de traction à la limite, $\sigma_1 = R_e$ et $\sigma_2 = \sigma_3 = 0$ ; les trois carrés valent $R_e^2$, $0$ et $R_e^2$ :

  $$W_{d,\text{lim}} = \frac{1 + \nu}{6\,E} \times 2\,R_e^2$$

- [3] Le critère s'écrit $W_d \leq W_{d,\text{lim}}$ :

  $$\frac{1 + \nu}{6\,E}\left[(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right] \leq \frac{1 + \nu}{6\,E} \times 2\,R_e^2$$

- [4] Le facteur $(1 + \nu)/(6\,E)$ est strictement positif : on divise les deux membres par lui sans changer le sens de l'inégalité, puis on divise par 2.
- [4] Les deux membres sont positifs et la racine carrée est croissante sur les nombres positifs : on prend la racine des deux membres.
- [1] Résultat :

  $$\sqrt{\frac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}} \leq R_e$$

::::

**Conclusion.** La contrainte équivalente, en MPa, ne dépend ni de $E$ ni de $\nu$.

**Source.** [David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), 2001, p. 5, en anglais](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf)

:::

**Ce que cela représente.**

- **Données.** Le même état $\sigma_1 = 150$, $\sigma_2 = 50$, $\sigma_3 = -50$ MPa.
- **Méthode.** Les trois écarts valent 100, 100 et $-200$ MPa : $\sigma_{\text{éq,VM}} = \sqrt{(100^2 + 100^2 + 200^2)/2} = \sqrt{30\,000}$.
- **Résultat.** $\sigma_{\text{éq,VM}} \approx 173{,}2 \text{ MPa} < 200$ MPa (Tresca).
- **Interprétation.** Von Mises tient compte de $\sigma_2$ et donne ici une contrainte équivalente plus faible : il est moins sévère que Tresca.

## Les deux critères dans le cas σ et τ

Dans un arbre ou une poutre, le point le plus sollicité porte une contrainte normale $\sigma$ et une contrainte tangentielle $\tau$ (état $\sigma_x = \sigma$, $\sigma_y = 0$, $\tau_{xy} = \tau$). Les deux critères prennent alors une forme simple, qu'on utilise sans calculer les contraintes principales :

$$\sigma_{\text{éq,T}} = \sqrt{\sigma^2 + 4\,\tau^2} \qquad \sigma_{\text{éq,VM}} = \sqrt{\sigma^2 + 3\,\tau^2}$$

::: demonstration Les deux critères pour un arbre ou une poutre

**Données.** Un état $\sigma_x = \sigma$, $\sigma_y = 0$, $\tau_{xy} = \tau$, avec une troisième contrainte principale nulle.

**On cherche.** $\sigma_{\text{éq,T}}$ et $\sigma_{\text{éq,VM}}$ en fonction de $\sigma$ et $\tau$.

**Raisonnement.** Démonstration directe : on calcule les contraintes principales, on les range, puis on applique chaque critère.

:::: calcul Des contraintes principales à la forme en σ et τ
- [3] Avec $\sigma_y = 0$, la formule des contraintes principales donne, en posant $R = \sqrt{\sigma^2/4 + \tau^2}$ :

  $$\sigma_I = \frac{\sigma}{2} + R \qquad \sigma_{II} = \frac{\sigma}{2} - R$$

- [4] $R \geq |\sigma|/2$, donc $\sigma_I \geq 0 \geq \sigma_{II}$ : la contrainte nulle hors du plan est au milieu, et $\sigma_1 = \sigma_I$, $\sigma_2 = 0$, $\sigma_3 = \sigma_{II}$.
- [3] Tresca : on soustrait les deux contraintes extrêmes, les termes $\sigma/2$ s'annulent.

  $$\sigma_1 - \sigma_3 = 2\,R = \sqrt{\sigma^2 + 4\,\tau^2}$$

- [3] Von Mises : avec $\sigma_2 = 0$, on développe les trois carrés et on regroupe :

  $$\frac{(\sigma_1 - 0)^2 + (0 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2} = \sigma_1^2 - \sigma_1\,\sigma_3 + \sigma_3^2$$

- [4] On écrit $\sigma_1^2 - \sigma_1\sigma_3 + \sigma_3^2 = (\sigma_1 + \sigma_3)^2 - 3\,\sigma_1\sigma_3$, avec la somme $\sigma_1 + \sigma_3 = \sigma$ et le produit $\sigma_1\sigma_3 = \sigma^2/4 - R^2 = -\tau^2$ (identité $(a + b)(a - b) = a^2 - b^2$).
- [3] On remplace la somme et le produit :

  $$\sigma_1^2 - \sigma_1\,\sigma_3 + \sigma_3^2 = \sigma^2 + 3\,\tau^2$$

- [1] Résultat :

  $$\sigma_{\text{éq,T}} = \sqrt{\sigma^2 + 4\,\tau^2} \qquad \sigma_{\text{éq,VM}} = \sqrt{\sigma^2 + 3\,\tau^2}$$

::::

**Conclusion.** Les deux contraintes équivalentes, en MPa, ne diffèrent que par le coefficient de $\tau^2$ : 4 ou 3.

**Source.** [David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), 2001, p. 5 et 6, en anglais](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf) ; [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « La flexion torsion : champ des contraintes », p. 48](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

**Ce que cela représente.**

- **Données.** Arbre du treuil de 45 mm : $\sigma = 41{,}1$ MPa, $\tau = 27{,}4$ MPa.
- **Méthode.** $\sigma_{\text{éq,T}} = \sqrt{41{,}1^2 + 4 \times 27{,}4^2}$ et $\sigma_{\text{éq,VM}} = \sqrt{41{,}1^2 + 3 \times 27{,}4^2}$.
- **Résultat.** $\sigma_{\text{éq,T}} \approx 68{,}5$ MPa et $\sigma_{\text{éq,VM}} \approx 62{,}8$ MPa, avec les valeurs non arrondies.
- **Interprétation.** Le coefficient de $\tau^2$ fait toute la différence : 4 pour Tresca, 3 pour von Mises. Sans $\tau$, les deux critères redonnent $|\sigma|$.

![Cas σ et τ (arbre, poutre) : limite élastique dans le plan (σ/Re ; τ/Re), même échelle ; Tresca √(σ² + 4τ²) = Re, courbe bleue, coupe l'axe τ en 0,5 ; von Mises √(σ² + 3τ²) = Re, courbe violette, le coupe en 0,577 ; les deux courbes partent de σ = Re en τ = 0](img/cri-sigma-tau.svg)

## Comparer les critères dans le plan des contraintes principales

En contraintes planes, on place chaque état par le point $(\sigma_I \,;\, \sigma_{II})$. Ce plan s'appelle souvent « plan $(\sigma_1, \sigma_2)$ » dans les livres ; on garde ici $\sigma_I$, $\sigma_{II}$ pour ne pas confondre avec le rangement $\sigma_1 \geq \sigma_2 \geq \sigma_3$. La troisième contrainte est nulle. Le critère de von Mises devient :

$$\sigma_I^2 - \sigma_I\,\sigma_{II} + \sigma_{II}^2 \leq R_e^2$$

::: demonstration L'ellipse de von Mises et l'hexagone de Tresca

**Données.** Un état de contraintes principales $\sigma_I$, $\sigma_{II}$ et 0.

**On cherche.** Les limites des deux critères dans le plan $(\sigma_I \,;\, \sigma_{II})$.

**Raisonnement.** Démonstration directe : on remplace la troisième contrainte par 0 dans chaque critère.

:::: calcul Limites des critères en contraintes planes
- [3] Von Mises, avec les trois écarts $\sigma_I - \sigma_{II}$, $\sigma_{II}$ et $\sigma_I$ :

  $$\frac{(\sigma_I - \sigma_{II})^2 + \sigma_{II}^2 + \sigma_I^2}{2} = \sigma_I^2 - \sigma_I\,\sigma_{II} + \sigma_{II}^2$$

- [3] On pose $\sigma_I = (u + v)/\sqrt{2}$ et $\sigma_{II} = (u - v)/\sqrt{2}$, c'est-à-dire que l'on tourne les axes de 45° :

  $$\sigma_I^2 - \sigma_I\,\sigma_{II} + \sigma_{II}^2 = \frac{u^2}{2} + \frac{3\,v^2}{2}$$

- [4] La limite $u^2/2 + 3v^2/2 = R_e^2$ est une ellipse de demi-axes $\sqrt{2}\,R_e$ et $\sqrt{2/3}\,R_e$.
- [3] Tresca : le plus grand écart entre $\sigma_I$, $\sigma_{II}$ et 0 est la plus grande des trois valeurs $|\sigma_I|$, $|\sigma_{II}|$ et $|\sigma_I - \sigma_{II}|$. Chacune est limitée par deux droites parallèles.
- [4] Ces six droites découpent un hexagone de sommets $(R_e \,;\, 0)$, $(R_e \,;\, R_e)$, $(0 \,;\, R_e)$ et leurs opposés. Chaque sommet vérifie l'équation de l'ellipse.
- [1] Résultat :

  $$\sigma_I^2 - \sigma_I\,\sigma_{II} + \sigma_{II}^2 \leq R_e^2$$

::::

**Conclusion.** L'ellipse passe par les six sommets de l'hexagone, aux contraintes $R_e$ en MPa. Un domaine limité par une ellipse est convexe : il contient donc tout l'hexagone.

**Source.** [David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), 2001, p. 4 à 6, en anglais](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf)

:::

**Ce que cela représente.**

- **Données.** Les états limites de Tresca, $\max(|\sigma_I|, |\sigma_{II}|, |\sigma_I - \sigma_{II}|) = R_e$, et de von Mises, $\sigma_I^2 - \sigma_I\sigma_{II} + \sigma_{II}^2 = R_e^2$.
- **Méthode.** Tresca donne six segments, donc un **hexagone** ; von Mises, une forme quadratique positive, donc une **ellipse** d'axes à 45°. Sur la bissectrice $\sigma_I = \sigma_{II} = a$ : $a^2 = R_e^2$, soit $a = R_e$.
- **Résultat.** Au point $(R_e \,;\, R_e)$, von Mises donne $R_e^2 - R_e^2 + R_e^2 = R_e^2$ : les deux courbes passent par les six sommets de l'hexagone, qui est **inscrit** dans l'ellipse.
- **Interprétation.** Un point dans l'hexagone est aussi dans l'ellipse : un état accepté par Tresca est toujours accepté par von Mises.

![Critères de Tresca et de von Mises en contraintes planes, axes σI/Re et σII/Re (contraintes principales du plan) à la même échelle : l'hexagone bleu de Tresca est inscrit dans l'ellipse violette de von Mises ; ils se touchent en traction simple (1 ; 0) et en traction biaxiale égale (1 ; 1) ; sur la droite du cisaillement pur σII = −σI, Tresca s'arrête à 0,5 et von Mises à 0,577 : rapport √3/2 = 0,866](img/cri-plan-criteres.svg)

## Le cisaillement pur : le plus grand écart, √3/2

En **cisaillement pur** ($\sigma = 0$, seule $\tau$), les deux formules en $\sigma$ et $\tau$ donnent $2\,\tau$ et $\sqrt{3}\,\tau$. La limite élastique en cisaillement, $R_{eg}$, s'obtient en égalant à $R_e$ :

$$R_{eg,\text{T}} = \frac{R_e}{2} \qquad R_{eg,\text{VM}} = \frac{R_e}{\sqrt{3}}$$

::: demonstration Le plus grand écart entre les deux critères

**Données.** Trois contraintes principales rangées, $\sigma_1 \geq \sigma_2 \geq \sigma_3$.

**On cherche.** Les valeurs possibles du rapport $\sigma_{\text{éq,VM}}/\sigma_{\text{éq,T}}$, puis la limite élastique en cisaillement.

**Raisonnement.** Démonstration directe : on écrit les deux critères avec les écarts $a = \sigma_1 - \sigma_2$ et $b = \sigma_2 - \sigma_3$, positifs ou nuls.

:::: calcul Encadrement du rapport des deux critères
- [3] Avec $\sigma_1 - \sigma_3 = a + b$ :

  $$\sigma_{\text{éq,T}} = a + b \qquad \sigma_{\text{éq,VM}}^2 = \frac{a^2 + b^2 + (a + b)^2}{2} = (a + b)^2 - a\,b$$

- [4] $a\,b \geq 0$, donc $\sigma_{\text{éq,VM}} \leq \sigma_{\text{éq,T}}$ : un état admis par Tresca l'est toujours par von Mises.
- [4] $(a - b)^2 \geq 0$ donne $a\,b \leq (a + b)^2/4$, avec égalité si $a = b$.
- [3] On obtient l'encadrement :

  $$\frac{\sqrt{3}}{2}\,\sigma_{\text{éq,T}} \leq \sigma_{\text{éq,VM}} \leq \sigma_{\text{éq,T}}$$

- [4] En cisaillement pur, $\sigma_1 = \tau$, $\sigma_2 = 0$ et $\sigma_3 = -\tau$ : $a = b = \tau$, l'écart est le plus grand.
- [4] On isole $\tau$ dans $2\,\tau \leq R_e$ et dans $\sqrt{3}\,\tau \leq R_e$.
- [1] Résultat :

  $$R_{eg,\text{T}} = \frac{R_e}{2} \qquad R_{eg,\text{VM}} = \frac{R_e}{\sqrt{3}}$$

::::

**Conclusion.** Von Mises est toujours compris entre 86,6 % et 100 % de Tresca. L'écart est le plus grand quand la contrainte du milieu est à égale distance des deux autres.

**Source.** [David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), 2001, p. 5 et 6, en anglais](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf) pour les limites en cisaillement pur ; l'encadrement est démontré pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Acier S235, $R_e = 235$ MPa.
- **Méthode.** $R_{eg,\text{T}} = 235 / 2$ et $R_{eg,\text{VM}} = 235 / \sqrt{3}$ ; leur rapport vaut $R_{eg,\text{T}} / R_{eg,\text{VM}} = \sqrt{3}/2$.
- **Résultat.** $R_{eg,\text{T}} = 117{,}5$ MPa, $R_{eg,\text{VM}} \approx 135{,}7$ MPa ; rapport $\sqrt{3}/2 \approx 0{,}866$.
- **Interprétation.** C'est l'écart maximal entre les deux critères : 13,4 %. La règle $R_{eg} \approx 0{,}5\,R_e$ du [cours de cisaillement](../fil-1-bases/cisaillement.md) est celle de Tresca.

## La règle de l'Eurocode 3 pour les charpentes

Pour les charpentes métalliques, la norme européenne NF EN 1993-1-1 (Eurocode 3, partie 1-1, édition de 2005) autorise une **vérification élastique** au point critique d'une section.

Son § 6.2.1 (5) y applique le **critère de von Mises en contraintes planes**, écrit avec des contraintes divisées par $f_y / \gamma_{M0}$. On en reprend ici le sens, pas le texte. Avec une contrainte transversale $\sigma_{z,Ed}$ nulle, cela revient à :

$$\sqrt{\sigma_{x,Ed}^2 + 3\,\tau_{Ed}^2} \leq \frac{f_y}{\gamma_{M0}}$$

::: demonstration La règle de l'Eurocode 3 est celle de von Mises

**Données.** Un état plan $\sigma_x$, $\sigma_z$, $\tau$ dans l'âme d'une poutre, et la limite $f_y/\gamma_{M0}$.

**On cherche.** La forme du critère de von Mises pour cet état.

**Raisonnement.** Démonstration directe : on exprime le critère du plan avec la somme et le produit des contraintes principales.

:::: calcul Von Mises en contraintes planes
- [3] On réécrit le critère du plan :

  $$\sigma_I^2 - \sigma_I\,\sigma_{II} + \sigma_{II}^2 = (\sigma_I + \sigma_{II})^2 - 3\,\sigma_I\,\sigma_{II}$$

- [4] La somme des contraintes principales vaut $\sigma_x + \sigma_z$ et leur produit $\sigma_x\,\sigma_z - \tau^2$ : ce sont la somme et le produit des solutions de l'équation du second degré.
- [3] On remplace et on développe :

  $$\sigma_{\text{éq,VM}}^2 = \sigma_x^2 + \sigma_z^2 - \sigma_x\,\sigma_z + 3\,\tau^2$$

- [4] Sans charge posée sur la semelle au droit de la section, $\sigma_z = 0$.
- [1] Résultat, comparé à $f_y/\gamma_{M0}$ :

  $$\sqrt{\sigma_x^2 + 3\,\tau^2} \leq \frac{f_y}{\gamma_{M0}}$$

::::

**Conclusion.** La règle de la charpente, en MPa, est le critère de von Mises avec une limite divisée par $\gamma_{M0}$ au lieu de $s$.

**Source.** [David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), 2001, p. 5, en anglais](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf) pour la forme générale du critère.

:::

**Ce que cela représente.**

- **Données.** $f_y$ est la limite d'élasticité (notre $R_e$), $\gamma_{M0}$ le coefficient partiel de la section (valeur recommandée 1,0), $Ed$ veut dire « valeur de calcul ».
- **Méthode.** C'est $\sigma_{\text{éq,VM}} \leq R_e / \gamma_{M0}$, avec des charges déjà majorées par les coefficients de l'Eurocode 0 (NF EN 1990).
- **Résultat.** Pour le S235 :

  $$\frac{f_y}{\gamma_{M0}} = \frac{235}{1{,}0} = 235 \text{ MPa}$$

- **Interprétation.** La sécurité est dans les charges majorées et dans $\gamma_{M0}$, pas dans un $s = 3$. Lisez la formule exacte dans l'édition de la norme que vous utilisez : la nouvelle génération d'Eurocodes change la numérotation.

## Approfondissement : les matériaux fragiles (Rankine, Mohr-Coulomb)

Une fonte grise, un béton ou une céramique ne plastifient presque pas : ils **rompent** sans prévenir. Ils résistent bien mieux en compression qu'en traction. Leur rupture est pilotée par la **contrainte normale de traction**, pas par le cisaillement. Le **critère de Rankine** (contrainte normale maximale) compare chaque contrainte principale à sa limite :

$$\sigma_1 \leq R_{t} \qquad -\sigma_3 \leq R_{c}$$

Rankine ne tient pas compte de l'action simultanée d'une traction et d'une compression. Le **critère de Mohr-Coulomb** les relie :

$$\frac{\sigma_1}{R_t} - \frac{\sigma_3}{R_c} \leq 1$$

::: demonstration La droite de Mohr-Coulomb

**Données.** L'hypothèse de Mohr-Coulomb : la rupture dépend de $\sigma_1$ et de $\sigma_3$ seulement, et sa limite est une droite $\alpha\,\sigma_1 + \beta\,\sigma_3 = 1$. Deux essais donnent $R_t$ et $R_c$.

**On cherche.** Les coefficients $\alpha$ et $\beta$, puis la limite en cisaillement pur.

**Raisonnement.** Démonstration directe : on écrit que la droite passe par les deux essais.

:::: calcul Droite passant par les deux essais
- [3] Rupture en traction simple : $\sigma_1 = R_t$ et $\sigma_3 = 0$. Donc $\alpha = 1/R_t$.
- [3] Rupture en compression simple : $\sigma_1 = 0$ et $\sigma_3 = -R_c$. Donc $\beta = -1/R_c$.
- [3] En cisaillement pur, $\sigma_1 = \tau$ et $\sigma_3 = -\tau$ :

  $$\tau\left(\frac{1}{R_t} + \frac{1}{R_c}\right) \leq 1 \qquad \tau \leq \frac{R_t\,R_c}{R_t + R_c}$$

- [4] Si $R_c$ est très grand devant $R_t$, cette limite tend vers $R_t$ : on retrouve Rankine. Si $R_c = R_t = R_e$, elle vaut $R_e/2$ : on retrouve Tresca.
- [1] Résultat :

  $$\frac{\sigma_1}{R_t} - \frac{\sigma_3}{R_c} \leq 1$$

::::

**Conclusion.** Le critère se compare à 1, sans unité. Il ne demande que deux essais de rupture, dont les résultats sont en MPa.

**Source.** [David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), 2001, p. 2, en anglais](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf) pour la rupture pilotée par les contraintes normales ; la droite est établie pour ce cours à partir de l'hypothèse.

:::

**Ce que cela représente.**

- **Données.** Une fonte grise, avec $R_t = 250$ MPa en traction et $R_c = 840$ MPa en compression. On utilise les résistances à la rupture, faute de palier élastique.
- **Méthode.** En cisaillement pur, Rankine limite $\tau$ à $R_t$ ; Mohr-Coulomb à $R_t\,R_c/(R_t + R_c) = 250 \times 840/1\,090$.
- **Résultat.** $\tau_{\text{lim}} = 250$ MPa selon Rankine et $\tau_{\text{lim}} \approx 193$ MPa selon Mohr-Coulomb.
- **Interprétation.** Mohr-Coulomb est plus prudent, car il tient compte de la compression qui accompagne la traction. Il sert aussi pour les sols et les roches.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\sigma_1 \geq \sigma_2 \geq \sigma_3$ | contraintes principales rangées (MPa) | 54,8 ; 0 ; −13,7 MPa au point A de l'arbre de 45 mm |
| $\sigma_I$, $\sigma_{II}$ | contraintes principales du plan, sans rangement (MPa) | axes du plan des critères |
| $s_i$, $\sigma_m$ | écart à la moyenne et moyenne des contraintes principales (MPa) | $\sigma_m = 13{,}7$ MPa au point A |
| $\sigma_{\text{éq,T}}$ | contrainte équivalente de Tresca, $\sigma_1 - \sigma_3$ (MPa) | 68,5 MPa, arbre de 45 mm |
| $\sigma_{\text{éq,VM}}$ | contrainte équivalente de von Mises (MPa) | 62,8 MPa, arbre de 45 mm |
| $\tau_{\max}$ | cisaillement maximal, $(\sigma_1 - \sigma_3)/2$ (MPa) | 34,3 MPa, arbre de 45 mm |
| $W_d$ | énergie de distorsion par unité de volume (J/m³, ou N·mm/mm³) | celle de l'essai de traction à $R_e$ |
| $R_e$, $f_y$ | limite élastique (MPa) | 235 MPa pour le S235 |
| $R_{pe}$ | résistance pratique, $R_e / s$ (MPa) | 78,3 MPa avec $s = 3$ |
| $R_{eg}$ | limite élastique en cisaillement (MPa) | 117,5 MPa (Tresca), 135,7 MPa (von Mises) |
| $\gamma_{M0}$ | coefficient partiel de l'Eurocode 3 | 1,0, valeur recommandée |
| $R_t$, $R_c$ | résistances à la rupture en traction et en compression (MPa) | 250 et 840 MPa pour une fonte grise |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Essai de traction :<br/>Re (fil 1)"] --> C["Critères de<br/>Tresca et von Mises"]
    B["Cercle de Mohr :<br/>σ1, σ2, σ3"] --> C
    D["Flexion et torsion<br/>des arbres"] --> C
    C --> F["Fatigue<br/>(fil 5)"]
    C --> G["Éléments finis :<br/>carte de von Mises (fil 6)"]
```

Ce cours réunit quatre outils déjà vus :

- l'[essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md) donne la seule limite mesurée, $R_e$ ;
- l'[état de contrainte et le cercle de Mohr](etat-contrainte-cercle-mohr.md) donnent les contraintes principales et le cisaillement maximal ;
- la [flexion et torsion des arbres](flexion-torsion-arbres.md) donne $\sigma$ et $\tau$ au point le plus sollicité, et le moment idéal ; on en justifie ici les formules ;
- la [flexion composée et flexion déviée](flexion-traction-deviee.md) donne la contrainte normale au pied du poteau en tube 150 × 150 × 8 ; on vérifie ici qu'un état uniaxial ne demande pas de critère.

La suite s'appuie sur la contrainte équivalente :

- en [fatigue](../fil-5-fatigue/fatigue-wohler.md), le point A de l'arbre qui tourne passe de la traction à la compression à chaque tour. On compare l'amplitude d'une contrainte équivalente à une limite d'endurance ;
- en [éléments finis](../fil-6-elements-finis/elements-finis-plans.md), le logiciel affiche une carte de la contrainte de von Mises, à lire avec ce cours.

# Exemple travaillé

**Le cours de torsion du fil 1 donnait 40 mm à l'arbre du tambour, en ne regardant que la torsion. Or l'arbre est aussi fléchi par la charge. L'arbre de 40 mm, en S235 avec $s = 3$, est-il admis selon Tresca et selon von Mises ?**

![Exemple travaillé : 1. l'arbre du tambour (d = 40 mm) sur deux paliers distants de 300 mm, tambour au milieu, F = 4 905 N, d'où Mf max = 367,9 N·m au milieu et Mt = 490,5 N·m ; le point A est sur la fibre inférieure, tendue ; 2. l'élément de matière en A porte σ = 58,5 MPa (flexion) et τ = 39,0 MPa (torsion)](img/cri-treuil.svg)

**Étape 1, les actions dans la section du milieu.** On regarde la section du tambour, juste du côté du réducteur, qui transmet le couple. Le tambour est au milieu des paliers ($\ell = 300$ mm) : le moment fléchissant y est maximal, comme pour une poutre sur deux appuis chargée en son milieu.

$$M_f = \frac{F\,\ell}{4} = \frac{4\,905 \times 300}{4} = 367\,875 \text{ N·mm}$$

Le moment de torsion est la charge fois le rayon du tambour, $r = 100$ mm :

$$M_t = F\,r = 4\,905 \times 100 = 490\,500 \text{ N·mm}$$

**Étape 2, les contraintes au point A.** A est sur la fibre inférieure, tendue, à la surface : la flexion et la torsion y sont maximales ensemble. On écrit les formules avec les symboles, puis on remplace $d = 40$ mm.

$$\sigma = \frac{32\,M_f}{\pi d^3} = \frac{32 \times 367\,875}{\pi \times 40^3} \approx 58{,}5 \text{ MPa}$$

La torsion donne, à la surface :

$$\tau = \frac{16\,M_t}{\pi d^3} = \frac{16 \times 490\,500}{\pi \times 40^3} \approx 39{,}0 \text{ MPa}$$

**Étape 3, la résistance pratique.** Avec $s = 3$, choix pédagogique pour un appareil de levage :

$$R_{pe} = \frac{R_e}{s} = \frac{235}{3} \approx 78{,}3 \text{ MPa}$$

**Étape 4, les deux critères.** On applique les formules en $\sigma$ et $\tau$ :

$$\sigma_{\text{éq,T}} = \sqrt{\sigma^2 + 4\,\tau^2} = \sqrt{58{,}5^2 + 4 \times 39{,}0^2} \approx 97{,}6 \text{ MPa}$$

Puis le critère de von Mises :

$$\sigma_{\text{éq,VM}} = \sqrt{\sigma^2 + 3\,\tau^2} = \sqrt{58{,}5^2 + 3 \times 39{,}0^2} \approx 89{,}4 \text{ MPa}$$

**Étape 5, vérifier par les contraintes principales.** Le rayon du cercle de Mohr vaut $R = \sqrt{(\sigma/2)^2 + \tau^2} = \sqrt{29{,}3^2 + 39{,}0^2} \approx 48{,}8$ MPa, d'où $\sigma_1 = \sigma/2 + R = 29{,}3 + 48{,}8 = 78{,}1$ MPa et $\sigma_3 = \sigma/2 - R = 29{,}3 - 48{,}8 = -19{,}5$ MPa. On retrouve Tresca :

$$\sigma_1 - \sigma_3 = 78{,}1 - (-19{,}5) = 97{,}6 \text{ MPa} \;✓$$

![Exemple travaillé, plan (σI ; σII) en MPa, même échelle : hexagone de Tresca et ellipse de von Mises tracés pour Rpe = 78,3 MPa ; le point A de l'arbre de 40 mm, (σI ; σII) = (78,1 ; −19,5), est dehors pour les deux critères : σéq = 97,6 MPa (Tresca) et 89,4 MPa (von Mises), plus que 78,3 MPa](img/cri-graphe-ex.svg)

**Sur le graphe.**

- **Hexagone bleu et ellipse violette.** Ils sont tracés pour $R_{pe} = 78{,}3$ MPa : le domaine où l'arbre est jugé sûr.
- **Point A.** $(78{,}1 \,;\, -19{,}5)$ : il est au-delà du bord oblique de l'hexagone, où $\sigma_I - \sigma_{II} = 78{,}3$ (ici 97,6), et hors de l'ellipse.
- **Interprétation.** Les deux critères refusent l'arbre de 40 mm : 97,6 et 89,4 MPa dépassent 78,3 MPa.

**Étape 6, conclure.** L'arbre de 40 mm, juste suffisant en torsion seule, **est refusé** quand on ajoute la flexion, quel que soit le critère. Il faut un diamètre plus grand : c'est l'exercice 6.

# Pièges classiques

> **Piège classique** : oublier la contrainte nulle hors du plan. **Copie fautive :** « exercice 3 : Tresca donne $131{,}1 - 38{,}9 = 92{,}2$ MPa, donc admis ». **Diagnostic :** la troisième contrainte principale, 0, est la plus petite. **Correction :** on range 131,1, 38,9 et 0 avant de soustraire : 131,1 MPa, refusé.

> **Piège n°2** : additionner $\sigma$ et $\tau$. **Copie fautive :** « exemple travaillé : $58{,}5 + 39{,}0 = 97{,}5$ MPa, comme Tresca ». **Diagnostic :** l'accord est un hasard. Avec $\sigma = 0$ et $\tau = 50$ MPa, la somme donne 50 MPa au lieu de 100 MPa. **Correction :** on calcule $\sqrt{\sigma^2 + 4\,\tau^2}$.

> **Piège n°3** : appliquer von Mises à une fonte grise. **Copie fautive :** « $\sqrt{3}\,\tau \leq 840$ MPa, donc $\tau = 400$ MPa convient ». **Diagnostic :** la fonte casse en traction, bien avant sa limite de compression. **Correction :** Mohr-Coulomb limite $\tau$ à environ 193 MPa pour $R_t = 250$ MPa et $R_c = 840$ MPa.

> **Piège n°4** : échanger les coefficients 3 et 4. **Copie fautive :** « exercice 4 : von Mises donne $\sqrt{180^2 + 4 \times 80^2} = 240{,}8$ MPa, donc refusé ». **Diagnostic :** le 4 est celui de Tresca. **Correction :** von Mises prend 3 : 227,2 MPa, admis. Pour s'en souvenir : le critère le plus prudent a le plus grand coefficient.

> **Piège n°5** : oublier la torsion du serrage. **Copie fautive :** « exercice 7 : 415,2 MPa sous 576 MPa, la vis a 28 % de marge ». **Diagnostic :** la clé tord aussi la tige pendant le serrage. **Correction :** la contrainte équivalente vaut 547,5 MPa : la marge n'est que de 5 %.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un état triaxial au fond d'une gorge

**Difficulté : 1/5**

**Énoncé.** Au fond d'une gorge d'un arbre en acier S235, le calcul donne les trois contraintes principales $\sigma_1 = 90$ MPa, $\sigma_2 = 30$ MPa et $\sigma_3 = -20$ MPa. On prend $s = 2$, soit $R_{pe} = 117{,}5$ MPa.

1. Calculer la contrainte équivalente de Tresca et le cisaillement maximal.
2. Calculer la contrainte équivalente de von Mises.
3. Le point est-il élastique pour chacun des deux critères ?

**Solution**

1. **Tresca.** $\sigma_{\text{éq,T}} = \sigma_1 - \sigma_3 = 110$ MPa et $\tau_{\max} = 55$ MPa.
2. **Von Mises.** $\sigma_{\text{éq,VM}} = \sqrt{(60^2 + 50^2 + 110^2)/2} = \sqrt{9\,100} \approx 95{,}4$ MPa.
3. **Vérification.** $110 \leq 117{,}5$ et $95{,}4 \leq 117{,}5$ MPa : le point est élastique pour les deux critères.

::: demonstration

**Données.** $\sigma_1 = 90$ MPa ; $\sigma_2 = 30$ MPa ; $\sigma_3 = -20$ MPa ; $R_{pe} = 235/2 = 117{,}5$ MPa.

**On cherche.** $\sigma_{\text{éq,T}}$, $\tau_{\max}$ et $\sigma_{\text{éq,VM}}$.

**Raisonnement.** Démonstration directe : on applique les deux définitions avec les contraintes principales rangées.

:::: calcul Deux critères pour un état triaxial
- [3] Tresca ne garde que les contraintes extrêmes :

  $$\sigma_{\text{éq,T}} = \sigma_1 - \sigma_3 = 90 - (-20) = 110 \text{ MPa} \qquad \tau_{\max} = \frac{110}{2} = 55 \text{ MPa}$$

- [4] Von Mises fait intervenir les trois écarts : $\sigma_1 - \sigma_2 = 60$, $\sigma_2 - \sigma_3 = 50$ et $\sigma_3 - \sigma_1 = -110$ MPa.
- [3] Somme des carrés, divisée par 2 :

  $$\sigma_{\text{éq,VM}} = \sqrt{\frac{60^2 + 50^2 + 110^2}{2}} = \sqrt{\frac{18\,200}{2}} = \sqrt{9\,100} \approx 95{,}39 \text{ MPa}$$

- [4] Comparaison : $110 \leq 117{,}5$ et $95{,}39 \leq 117{,}5$.
- [1] Résultat :

  $$\sigma_{\text{éq,T}} = 110 \text{ MPa} \qquad \sigma_{\text{éq,VM}} \approx 95{,}4 \text{ MPa} \qquad R_{pe} = 117{,}5 \text{ MPa}$$

::::

**Conclusion.** Tresca donne 110 MPa ($\tau_{\max} = 55$ MPa), von Mises 95,4 MPa : sous $R_{pe} = 117{,}5$ MPa, le point est élastique pour les deux critères ; Tresca est le plus prudent.

:::

```python run
import math

SIGMA_1 = 90.0    # MPa
SIGMA_2 = 30.0    # MPa
SIGMA_3 = -20.0   # MPa
ALLOWED = 235 / 2  # MPa, S235 steel, safety factor 2


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


tresca = SIGMA_1 - SIGMA_3
von_mises = math.sqrt(((SIGMA_1 - SIGMA_2) ** 2 + (SIGMA_2 - SIGMA_3) ** 2
                       + (SIGMA_3 - SIGMA_1) ** 2) / 2)
print(f"Tresca : {fr(tresca)} MPa, τmax = {fr(tresca / 2)} MPa")
print(f"von Mises : {fr(von_mises, 1)} MPa")
elastic = max(tresca, von_mises) <= ALLOWED
verdict = "élastique pour les deux" if elastic else "dépassé"
print(f"Rpe = {fr(ALLOWED, 1)} MPa : {verdict}")
```

![Exercice 1 : les trois demi-cercles de Mohr exacts de l'état σ1 = 90, σ2 = 30, σ3 = −20 MPa (même échelle sur σ et τ) : grand cercle de σ3 à σ1, rayon τmax = 55 MPa ; droite τ = Rpe/2 = 58,75 MPa en tirets ; contraintes équivalentes : Tresca 110 MPa, von Mises 95,4 MPa](img/cri-gorge.svg)

**Sur le graphe.**

- **Grand demi-cercle.** De $\sigma_3 = -20$ à $\sigma_1 = 90$ MPa : son rayon, 55 MPa, est le cisaillement maximal.
- **Tirets.** Tresca autorise $R_{pe}/2 = 58{,}75$ MPa : le grand cercle reste dessous.
- **Interprétation.** La contrainte intermédiaire $\sigma_2$ ne change pas le grand cercle, donc pas Tresca ; elle entre dans von Mises.

## Exercice 2 — Cisaillement pur : d'où vient Reg ≈ 0,5 Re ?

**Difficulté : 2/5**

L'arbre du tambour, en ne regardant que la torsion comme au fil 1, porte $M_t = 490{,}5$ N·m. Acier S235, $s = 3$.

1. En cisaillement pur, calculer la limite élastique en cisaillement $R_{eg}$ selon Tresca, puis selon von Mises.
2. En déduire les résistances pratiques au glissement $R_{pg} = R_{eg} / s$.
3. Calculer le diamètre minimal de l'arbre en torsion seule avec chacune, et comparer.

**Solution**

1. **Limites.** $R_{eg,\text{T}} = R_e / 2 = 117{,}5$ MPa et $R_{eg,\text{VM}} = R_e / \sqrt{3} \approx 135{,}7$ MPa.
2. **Résistances pratiques.** $R_{pg,\text{T}} \approx 39{,}2$ MPa et $R_{pg,\text{VM}} \approx 45{,}2$ MPa.
3. **Diamètres.** $d \geq 40{,}0$ mm (Tresca) et $d \geq 38{,}1$ mm (von Mises) : von Mises permet un arbre 4,7 % plus fin.

::: demonstration

**Données.** $R_e = 235$ MPa ; $s = 3$ ; $M_t = 490\,500$ N·mm ; cisaillement pur, $\sigma = 0$.

**On cherche.** $R_{eg}$ et $R_{pg}$ selon chaque critère, puis le diamètre minimal $d$.

**Raisonnement.** Démonstration directe : on écrit chaque critère avec $\sigma = 0$, on isole $\tau$, puis on applique la condition de résistance en torsion du fil 1.

:::: calcul Limite en cisaillement et diamètre en torsion seule
- [3] Avec $\sigma = 0$ et $\tau \geq 0$, Tresca s'écrit $2\,\tau \leq R_e$ et von Mises $\sqrt{3}\,\tau \leq R_e$. On divise par 2 ou par $\sqrt{3}$, positifs :

  $$R_{eg,\text{T}} = \frac{R_e}{2} \qquad R_{eg,\text{VM}} = \frac{R_e}{\sqrt{3}}$$

- [3] Résistance pratique $R_{pg} = R_{eg}/s$, puis condition de résistance en torsion, isolée comme dans le cours de torsion :

  $$d \geq \sqrt[3]{\frac{16\,M_t}{\pi\,R_{pg}}}$$

- [3] Le rapport des diamètres ne dépend que du rapport des limites, à la puissance 1/3 :

  $$\frac{d_{\text{VM}}}{d_{\text{T}}} = \left(\frac{R_{eg,\text{T}}}{R_{eg,\text{VM}}}\right)^{1/3} = \left(\frac{\sqrt{3}}{2}\right)^{1/3}$$

- [2] $R_{eg,\text{T}} = 235/2 = 117{,}5$ MPa et $R_{eg,\text{VM}} = 235/\sqrt{3} \approx 135{,}7$ MPa. Divisées par 3 : 39,17 MPa et 45,23 MPa.
- [2] Tresca : $16 \times 490\,500/(\pi \times 39{,}17) \approx 63\,781$ mm³, dont la racine cubique vaut 39,95 mm.
- [2] Von Mises : $16 \times 490\,500/(\pi \times 45{,}23) \approx 55\,236$ mm³, dont la racine cubique vaut 38,08 mm.
- [4] Contrôle : $(\sqrt{3}/2)^{1/3} \approx 0{,}953$ et $38{,}08/39{,}95 \approx 0{,}953$.
- [1] Résultat :

  $$d_{\text{T}} \approx 40{,}0 \text{ mm} \qquad d_{\text{VM}} \approx 38{,}1 \text{ mm}$$

::::

**Conclusion.** $R_{eg} = 117{,}5$ MPa selon Tresca et 135,7 MPa selon von Mises, d'où $R_{pg} \approx 39{,}2$ MPa et 45,2 MPa. En torsion seule, l'arbre doit faire au moins 40,0 mm (Tresca) ou 38,1 mm (von Mises), soit 4,7 % de moins.

:::

```python run
import math

RE = 235.0        # MPa, S235
SAFETY = 3        # safety factor s
TORQUE = 490_500  # N·mm


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


reg_tresca = RE / 2              # 2 tau <= Re
reg_mises = RE / math.sqrt(3)    # sqrt(3) tau <= Re
for name, reg in (("Tresca", reg_tresca), ("von Mises", reg_mises)):
    rpg = reg / SAFETY
    d_min = (16 * TORQUE / (math.pi * rpg)) ** (1 / 3)
    print(f"{name} : Reg = {fr(reg, 1)} MPa, Rpg = {fr(rpg, 1)} MPa,"
          f" d min = {fr(d_min, 1)} mm")
reg_ratio = reg_tresca / reg_mises
diameter_ratio = reg_ratio ** (1 / 3)
print(f"rapport des Reg = {fr(reg_ratio, 3)}")
print(f"rapport des diamètres = {fr(diameter_ratio, 3)}")
```

![Exercice 2, plan (σI ; σII) en MPa pour l'acier S235 (Re = 235 MPa), même échelle : la droite du cisaillement pur σII = −σI sort de l'hexagone de Tresca en τ = 117,5 MPa et de l'ellipse de von Mises en τ = 135,7 MPa : Reg = 0,5 Re ou 0,577 Re](img/cri-graphe-ex1.svg)

**Sur le graphe.**

- **Droite verte.** Le cisaillement pur $\tau$ donne $\sigma_I = \tau$ et $\sigma_{II} = -\tau$ : le point se déplace sur la seconde bissectrice.
- **Point bleu.** Il sort de l'hexagone en $\tau = 117{,}5$ MPa, sur le bord oblique $\sigma_I - \sigma_{II} = R_e$.
- **Point violet.** Il sort de l'ellipse en $\tau = 135{,}7$ MPa ; le rapport des deux vaut $\sqrt{3}/2 \approx 0{,}866$.
- **Interprétation.** C'est sur cette droite que les deux critères s'écartent le plus : la torsion est le cas où le choix du critère compte.

## Exercice 3 — Un état plan où les deux critères ne sont pas d'accord

**Difficulté : 3/5**

Un calcul donne, en un point de la surface d'un support soudé de machine en S235, l'état plan $\sigma_x = 120$ MPa, $\sigma_y = 50$ MPa, $\tau_{xy} = 30$ MPa. Ce support n'est pas un appareil de levage : on prend $s = 2$, donc $R_{pe} = 117{,}5$ MPa.

1. Calculer les contraintes principales et les ranger.
2. Vérifier le point selon Tresca.
3. Vérifier le point selon von Mises, directement en $\sigma_x$, $\sigma_y$, $\tau_{xy}$, avec $\sigma_{\text{éq,VM}} = \sqrt{\sigma_x^2 + \sigma_y^2 - \sigma_x\sigma_y + 3\,\tau_{xy}^2}$.

**Solution**

1. **Contraintes principales.** Centre 85 MPa, rayon 46,1 MPa : $\sigma_I = 131{,}1$ MPa et $\sigma_{II} = 38{,}9$ MPa ; rangées, $\sigma_1 = 131{,}1$, $\sigma_2 = 38{,}9$, $\sigma_3 = 0$ MPa.
2. **Tresca.** $\sigma_{\text{éq,T}} = \sigma_1 - \sigma_3 = 131{,}1$ MPa $> 117{,}5$ MPa : refusé.
3. **Von Mises.** $\sigma_{\text{éq,VM}} = \sqrt{13\,600} \approx 116{,}6$ MPa $\leq 117{,}5$ MPa : accepté, de justesse.

::: demonstration

**Données.** $\sigma_x = 120$ MPa ; $\sigma_y = 50$ MPa ; $\tau_{xy} = 30$ MPa ; $\sigma_z = 0$ ; $R_{pe} = 235 / 2 = 117{,}5$ MPa.

**On cherche.** $\sigma_1$, $\sigma_2$, $\sigma_3$, puis $\sigma_{\text{éq,T}}$ et $\sigma_{\text{éq,VM}}$.

**Raisonnement.** Démonstration directe : la formule des contraintes principales donne $\sigma_I$ et $\sigma_{II}$ ; on les range avec $\sigma_z = 0$, puis on applique chaque critère.

:::: calcul Contraintes principales et contraintes équivalentes
- [3] Centre et rayon du cercle de Mohr du plan :

  $$c = \frac{\sigma_x + \sigma_y}{2} \qquad R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$$

- [3] Contraintes principales du plan, puis les deux critères :

  $$\sigma_{I,\,II} = c \pm R \qquad \sigma_{\text{éq,T}} = \sigma_1 - \sigma_3 \qquad \sigma_{\text{éq,VM}} = \sqrt{\sigma_x^2 + \sigma_y^2 - \sigma_x\sigma_y + 3\,\tau_{xy}^2}$$

- [2] $c = (120 + 50)/2 = 85$ MPa et $R = \sqrt{35^2 + 30^2} = \sqrt{2\,125} \approx 46{,}1$ MPa.
- [2] $\sigma_I \approx 131{,}1$ MPa et $\sigma_{II} \approx 38{,}9$ MPa.
- [4] Les deux sont positives : la contrainte nulle, $\sigma_z$, est la plus petite. Donc $\sigma_1 = 131{,}1$, $\sigma_2 = 38{,}9$ et $\sigma_3 = 0$ MPa.
- [2] Tresca : $131{,}1 - 0 = 131{,}1$ MPa. Von Mises : $\sqrt{14\,400 + 2\,500 - 6\,000 + 2\,700} = \sqrt{13\,600} \approx 116{,}6$ MPa.
- [4] Contrôle par les contraintes principales : $170^2 - 3 \times (85^2 - 2\,125) = 28\,900 - 15\,300 = 13\,600$.
- [1] Résultat :

  $$\sigma_{\text{éq,T}} \approx 131{,}1 \text{ MPa} \qquad \sigma_{\text{éq,VM}} \approx 116{,}6 \text{ MPa}$$

::::

**Conclusion.** $\sigma_1 = 131{,}1$ MPa, $\sigma_2 = 38{,}9$ MPa, $\sigma_3 = 0$ ; Tresca refuse le point (131,1 MPa > 117,5 MPa), von Mises l'accepte de justesse (116,6 MPa ≤ 117,5 MPa). Le bureau d'études doit dire quel critère il applique ; avec une marge de 0,8 %, un renfort reste prudent.

:::

```python run
import math

SIGMA_X = 120.0  # MPa
SIGMA_Y = 50.0   # MPa
TAU_XY = 30.0    # MPa
SIGMA_Z = 0.0    # MPa, free surface
RPE = 235 / 2    # MPa, safety factor 2


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


center = (SIGMA_X + SIGMA_Y) / 2
radius = math.hypot((SIGMA_X - SIGMA_Y) / 2, TAU_XY)
sigma_i = center + radius
sigma_ii = center - radius
sigma_1, sigma_2, sigma_3 = sorted([sigma_i, sigma_ii, SIGMA_Z], reverse=True)
sigma_eq_tresca = sigma_1 - sigma_3
sigma_eq_mises = math.sqrt(SIGMA_X**2 + SIGMA_Y**2 - SIGMA_X * SIGMA_Y
                           + 3 * TAU_XY**2)
print(f"σ1 = {fr(sigma_1, 1)} ; σ2 = {fr(sigma_2, 1)} ;"
      f" σ3 = {fr(sigma_3, 1)} MPa")
criteria = (("Tresca", sigma_eq_tresca), ("von Mises", sigma_eq_mises))
for name, value in criteria:
    verdict = "accepté" if value <= RPE else "refusé"
    print(f"{name} : {fr(value, 1)} MPa, {verdict}")
print(f"écart à ne pas utiliser : {fr(sigma_i - sigma_ii, 1)} MPa")
```

![Exercice 3, plan (σI ; σII) en MPa, même échelle, critères tracés pour Rpe = 117,5 MPa : le point B (131,1 ; 38,9) est hors de l'hexagone de Tresca (σéq = 131,1 MPa) mais dans l'ellipse de von Mises (σéq = 116,6 MPa) ; l'écart σ1 − σ2 = 92,2 MPa n'est pas la contrainte de Tresca, car σ3 = 0](img/cri-graphe-ex2.svg)

**Sur le graphe.**

- **Point B.** $(131{,}1 \,;\, 38{,}9)$, dans le quart où les deux contraintes sont positives.
- **Hexagone bleu.** Dans ce quart, son bord est vertical, $\sigma_I = 117{,}5$ MPa : B est à droite, donc refusé.
- **Ellipse violette.** Elle déborde l'hexagone dans ce quart : B est juste dedans, accepté.
- **Interprétation.** Les deux critères divergent ici, et l'erreur $\sigma_I - \sigma_{II} = 92{,}2$ MPa aurait accepté B même selon Tresca.

## Exercice 4 — Le point critique d'une poutre de charpente selon l'Eurocode 3

**Difficulté : 3/5**

**Énoncé.** On étudie une poutre de charpente en S235, à la jonction de l'âme et de la semelle d'une section très chargée. Le calcul avec les charges majorées de l'Eurocode donne $\sigma_{x,Ed} = 180$ MPa et $\tau_{Ed} = 80$ MPa. On prend $\gamma_{M0} = 1{,}0$, d'où la limite $f_y/\gamma_{M0} = 235$ MPa.

1. Vérifier le point avec la règle de l'Eurocode 3 (von Mises).
2. Vérifier le même point avec Tresca. Les deux critères sont-ils d'accord ?
3. Avec $\sigma_{x,Ed} = 180$ MPa, quel cisaillement maximal chaque critère autorise-t-il ?

**Solution**

1. **Eurocode 3.** $\sqrt{180^2 + 3 \times 80^2} = \sqrt{51\,600} \approx 227{,}2$ MPa $\leq 235$ MPa : le point est vérifié.
2. **Tresca.** $\sqrt{180^2 + 4 \times 80^2} = \sqrt{58\,000} \approx 240{,}8$ MPa $> 235$ MPa : Tresca refuse ce que l'Eurocode accepte.
3. **Cisaillement admissible.** Von Mises : $\tau \leq \sqrt{(235^2 - 180^2)/3} \approx 87{,}2$ MPa. Tresca : $\tau \leq \sqrt{(235^2 - 180^2)/4} \approx 75{,}5$ MPa.

::: demonstration

**Données.** $\sigma = 180$ MPa ; $\tau = 80$ MPa ; $f_y/\gamma_{M0} = 235$ MPa ; état plan $\sigma$, $\tau$ avec $\sigma_y = 0$.

**On cherche.** $\sigma_{\text{éq,VM}}$, $\sigma_{\text{éq,T}}$ et, pour $\sigma = 180$ MPa, le $\tau$ limite de chaque critère.

**Raisonnement.** Démonstration directe : on applique les formules du cas $\sigma$ et $\tau$, puis on isole $\tau$ dans chaque condition.

:::: calcul Vérification d'un point d'âme
- [3] Les deux critères dans le cas $\sigma$ et $\tau$ :

  $$\sigma_{\text{éq,VM}} = \sqrt{\sigma^2 + 3\,\tau^2} \qquad \sigma_{\text{éq,T}} = \sqrt{\sigma^2 + 4\,\tau^2}$$

- [3] On note $L = f_y/\gamma_{M0}$. On élève la condition au carré, les deux membres étant positifs, puis on isole $\tau$ :

  $$\tau \leq \sqrt{\frac{L^2 - \sigma^2}{3}} \text{ (von Mises)} \qquad \tau \leq \sqrt{\frac{L^2 - \sigma^2}{4}} \text{ (Tresca)}$$

- [2] Von Mises : $\sqrt{32\,400 + 19\,200} = \sqrt{51\,600} \approx 227{,}2$ MPa. Tresca : $\sqrt{32\,400 + 25\,600} = \sqrt{58\,000} \approx 240{,}8$ MPa.
- [2] $L^2 - \sigma^2 = 235^2 - 180^2 = 22\,825$ MPa², d'où 87,2 MPa (von Mises) et 75,5 MPa (Tresca).
- [4] Contrôle : $\tau = 80$ MPa est entre les deux limites, donc admis par von Mises et refusé par Tresca.
- [1] Résultat :

  $$\sigma_{\text{éq,VM}} \approx 227{,}2 \text{ MPa} \leq 235 \qquad \sigma_{\text{éq,T}} \approx 240{,}8 \text{ MPa} > 235$$

::::

**Conclusion.** L'Eurocode 3 (von Mises) accepte le point, à 227,2 MPa sur 235 ; Tresca le refuse, à 240,8 MPa. Pour $\sigma = 180$ MPa, von Mises autorise 87,2 MPa de cisaillement, Tresca 75,5 MPa.

:::

```python run
import math

SIGMA = 180.0     # MPa, σx,Ed
TAU = 80.0        # MPa, τEd
LIMIT = 235 / 1.0  # MPa, fy / γM0


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


von_mises = math.sqrt(SIGMA ** 2 + 3 * TAU ** 2)
tresca = math.sqrt(SIGMA ** 2 + 4 * TAU ** 2)
for name, value in (("von Mises (Eurocode 3)", von_mises), ("Tresca", tresca)):
    sign = "≤" if value <= LIMIT else ">"
    print(f"{name} : {fr(value, 1)} MPa {sign} {fr(LIMIT)} MPa")
for name, factor in (("von Mises", 3), ("Tresca", 4)):
    tau_max = math.sqrt((LIMIT ** 2 - SIGMA ** 2) / factor)
    print(f"τ admissible ({name}) : {fr(tau_max, 1)} MPa")
```

![Exercice 4 : graphe exact des limites élastiques dans le plan (σ ; τ) en MPa pour f_y/γM0 = 235 MPa : ellipse de von Mises σ² + 3 τ² = 235² (violet), qui coupe l'axe τ en 135,7 MPa, et ellipse de Tresca σ² + 4 τ² = 235² (bleu), qui le coupe en 117,5 MPa ; point P (180 ; 80) entre les deux courbes ; pour σ = 180 MPa, τ limite 87,2 MPa (von Mises) et 75,5 MPa (Tresca)](img/cri-eurocode.svg)

**Sur le graphe.**

- **Courbe bleue.** Tresca, la plus prudente : elle passe sous le point $P$.
- **Courbe violette.** Von Mises, la règle de l'Eurocode 3 : le point $P$ est à l'intérieur.
- **Point P.** Il tombe dans la bande entre les deux critères, comme le point B de l'exercice 3.
- **Interprétation.** Pour une charpente, on applique la règle de la norme, von Mises ; Tresca reste une vérification rapide et prudente.

## Exercice 5 — L'épaisseur d'un réservoir d'air comprimé

**Difficulté : 4/5**

**Énoncé.** Un réservoir d'air comprimé d'atelier est un cylindre fermé de diamètre $D = 600$ mm, en acier S235, sous $p = 1{,}6$ MPa.

Loin des fonds, la paroi mince porte la contrainte circonférentielle $\sigma_\theta = p\,D/(2e)$ et la contrainte axiale $\sigma_x = p\,D/(4e)$. On néglige la contrainte radiale devant elles : la troisième contrainte principale vaut 0.

On prend la contrainte admissible $f = R_e/1{,}5 \approx 156{,}7$ MPa et une surépaisseur de corrosion de 1 mm. Les tôles existent en 3, 4 et 5 mm.

1. Ranger les contraintes principales, puis écrire $\sigma_{\text{éq,T}}$ et $\sigma_{\text{éq,VM}}$ en fonction de $\sigma_\theta$.
2. En déduire l'épaisseur minimale de calcul pour chaque critère.
3. Quelle tôle choisir avec chaque critère, surépaisseur comprise ? Vérifier la tôle de 4 mm corrodée (3 mm restants) avec les deux critères.

**Solution**

1. **Contraintes.** $\sigma_1 = \sigma_\theta$, $\sigma_2 = \sigma_\theta/2$, $\sigma_3 = 0$ : $\sigma_{\text{éq,T}} = \sigma_\theta$ et $\sigma_{\text{éq,VM}} = (\sqrt{3}/2)\,\sigma_\theta \approx 0{,}866\,\sigma_\theta$.
2. **Épaisseurs.** Tresca : $e \geq p\,D/(2f) \approx 3{,}06$ mm. Von Mises : $e \geq \sqrt{3}\,p\,D/(4f) \approx 2{,}65$ mm, 13,4 % de moins.
3. **Tôles.** Tresca : $3{,}06 + 1 = 4{,}06$ mm, donc 5 mm. Von Mises : $2{,}65 + 1 = 3{,}65$ mm, donc 4 mm. Tôle de 4 mm corrodée : $\sigma_\theta = 160$ MPa ; Tresca 160 MPa $> 156{,}7$, von Mises 138,6 MPa $\leq 156{,}7$.

::: demonstration

**Données.** $D = 600$ mm ; $p = 1{,}6$ MPa ; $f = 235/1{,}5 \approx 156{,}7$ MPa ; corrosion 1 mm ; tôles de 3, 4 et 5 mm.

**On cherche.** $\sigma_{\text{éq}}$ en fonction de $\sigma_\theta$ pour les deux critères, l'épaisseur minimale de calcul et la tôle à choisir.

**Raisonnement.** Démonstration directe : on range les contraintes principales, on applique les deux critères, puis on isole $e$ dans chaque condition.

:::: calcul Épaisseur d'un réservoir mince par deux critères
- [3] Avec $\sigma_x = \sigma_\theta/2$ et la contrainte radiale nulle, les contraintes rangées sont $\sigma_1 = \sigma_\theta$, $\sigma_2 = \sigma_\theta/2$ et $\sigma_3 = 0$ :

  $$\sigma_{\text{éq,T}} = \sigma_\theta \qquad \sigma_{\text{éq,VM}} = \sigma_\theta\sqrt{1 + \frac{1}{4} - \frac{1}{2}} = \frac{\sqrt{3}}{2}\,\sigma_\theta$$

- [3] On remplace $\sigma_\theta = p\,D/(2e)$ dans $\sigma_{\text{éq}} \leq f$. On multiplie par $e > 0$ et on divise par $f > 0$ :

  $$e_{\text{T}} = \frac{p\,D}{2f} \qquad e_{\text{VM}} = \frac{\sqrt{3}\,p\,D}{4f}$$

- [2] Tresca : $1{,}6 \times 600/(2 \times 156{,}7) \approx 3{,}06$ mm. Von Mises : $\sqrt{3} \times 1{,}6 \times 600/(4 \times 156{,}7) \approx 2{,}65$ mm.
- [2] Avec 1 mm de corrosion : 4,06 mm (Tresca), donc la tôle de 5 mm ; 3,65 mm (von Mises), donc la tôle de 4 mm.
- [4] Tôle de 4 mm corrodée, $e = 3$ mm : $\sigma_\theta = 1{,}6 \times 600/6 = 160$ MPa. Tresca donne 160 MPa, von Mises $0{,}866 \times 160 \approx 138{,}6$ MPa.
- [1] Résultat :

  $$e_{\text{T}} \approx 3{,}06 \text{ mm} \qquad e_{\text{VM}} \approx 2{,}65 \text{ mm}$$

::::

**Conclusion.** Tresca demande 3,06 mm de calcul et la tôle de 5 mm ; von Mises, 2,65 mm et la tôle de 4 mm. Corrodée, la tôle de 4 mm porte $\sigma_\theta = 160$ MPa : refusée par Tresca, acceptée par von Mises à 138,6 MPa.

:::

```python run
import math

PRESSURE = 1.6        # MPa
DIAMETER = 600.0      # mm
ALLOWED = 235 / 1.5   # MPa, allowable stress f
CORROSION = 1.0       # mm
SHEETS = (3.0, 4.0, 5.0)  # mm, commercial sheets
CHECKED_SHEET = 4.0   # mm, sheet checked once corroded


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def hoop(thickness):
    return PRESSURE * DIAMETER / (2 * thickness)


factor_vm = math.sqrt(3) / 2
e_tresca = PRESSURE * DIAMETER / (2 * ALLOWED)
e_von_mises = factor_vm * e_tresca
print(f"f = {fr(ALLOWED, 1)} MPa")
for name, e_min in (("Tresca", e_tresca), ("von Mises", e_von_mises)):
    sheet = min(t for t in SHEETS if t >= e_min + CORROSION)
    print(f"{name} : e ≥ {fr(e_min, 2)} mm")
    print(f"   avec corrosion {fr(e_min + CORROSION, 2)} mm :"
          f" tôle de {fr(sheet)} mm")
sigma = hoop(CHECKED_SHEET - CORROSION)
print(f"tôle de 4 mm corrodée : Tresca {fr(sigma)} MPa, "
      f"von Mises {fr(factor_vm * sigma, 1)} MPa")
print(f"économie de von Mises : {fr(100 * (1 - factor_vm), 1)} %")
```

![Exercice 5 : graphe exact de la contrainte équivalente dans la paroi du réservoir (D = 600 mm, p = 1,6 MPa) en fonction de l'épaisseur restante e, de 2 à 5 mm ; Tresca σθ = 480 / e (bleu), von Mises 0,866 σθ (violet) ; f = 156,7 MPa en tirets, atteinte en e = 3,06 mm (Tresca) et 2,65 mm (von Mises) ; à e = 3 mm (tôle de 4 mm corrodée), 160 et 138,6 MPa](img/cri-reservoir.svg)

**Sur le graphe.**

- **Courbe bleue.** Tresca croise $f$ à 3,06 mm : à 3 mm, 160 MPa, c'est refusé.
- **Courbe violette.** Von Mises, 13,4 % plus bas, croise $f$ à 2,65 mm : à 3 mm, 138,6 MPa.
- **Interprétation.** Pour une paroi en traction biaxiale, le choix du critère change la tôle : les codes de calcul des appareils à pression fixent lequel employer.

## Exercice 6 — L'arbre du treuil et le poteau de la potence

**Difficulté : 4/5**

**Énoncé.** On reprend l'arbre plein du tambour du treuil : acier S235, $s = 3$, $R_{pe} \approx 78{,}3$ MPa. Les paliers sont distants de $\ell = 300$ mm, avec un tambour de rayon $r = 100$ mm au milieu. $F = 4\,905$ N, donc $M_f = 367\,875$ N·mm et $M_t = 490\,500$ N·mm.

Puis on revient au pied du poteau de la potence. C'est le tube carré 150 × 150 × 8 retenu dans le cours de [flexion composée et flexion déviée](flexion-traction-deviee.md) : $S = 44{,}8$ cm² et $I_{Gy} = I_{Gz} = 1\,490$ cm⁴ (catalogue Tata Steel).

![Exercice 6 : 1. la potence d'atelier, poteau de 3 m et bras de 2 m, palan à treuil qui lève F = 4 905 N ; 2. l'arbre du tambour du treuil, deux paliers distants de 300 mm, tambour de rayon 100 mm au milieu ; 3. la section du poteau, tube carré 150 × 150 × 8 (EN 10210), S = 4 480 mm² et IGz = 1 490 cm⁴ (catalogue) ; Wel = IGz/75 ≈ 198 667 mm³, calculé (le catalogue arrondit à 199 cm³)](img/cri-montage.svg)

1. Écrire $\sigma_{\text{éq,T}}$ et $\sigma_{\text{éq,VM}}$ de l'arbre en fonction de $d$, sous la forme $32\,M_i / (\pi d^3)$.
2. Calculer le diamètre minimal selon chaque critère, puis choisir un diamètre de 5 en 5 mm et le vérifier.
3. Au pied du poteau, $N = -F$ et $|M_{fz}| = F \times 2\,000$ N·mm. Le bras est dans le plan $(\vec{x}, \vec{y})$. Calculer la contrainte maximale avec les valeurs du catalogue et dire ce que donnent les deux critères.

**Solution**

1. **Moments idéaux.** $M_{i,\text{T}} = \sqrt{M_f^2 + M_t^2} = 613\,125$ N·mm et $M_{i,\text{VM}} = \sqrt{M_f^2 + 0{,}75\,M_t^2} \approx 561\,938$ N·mm.
2. **Diamètres.** $d \geq 43{,}0$ mm (Tresca) et $d \geq 41{,}8$ mm (von Mises). On choisit $d = 45$ mm : 68,5 MPa et 62,8 MPa, sous 78,3 MPa.
3. **Poteau.** $\sigma \approx -50{,}5$ MPa sur la fibre comprimée, sans $\tau$ : les deux critères donnent $\sigma_{\text{éq}} = 50{,}5$ MPa $\leq 78{,}3$ MPa.

::: demonstration

**Données.** $M_f = 367\,875$ N·mm ; $M_t = 490\,500$ N·mm ; $R_{pe} = 235 / 3 \approx 78{,}33$ MPa ; poteau : $N = -4\,905$ N, $|M_{fz}| = 9{,}81 \cdot 10^6$ N·mm, tube 150 × 150 × 8, $S = 4\,480$ mm², $I_{Gz} = 1\,490 \times 10^4$ mm⁴, $v = 75$ mm.

**On cherche.** Les fonctions $\sigma_{\text{éq}}(d)$, les deux diamètres minimaux, puis la contrainte équivalente au pied du poteau.

**Raisonnement.** Démonstration directe : on remplace $\sigma$ et $\tau$ de l'arbre dans chaque critère, on isole $d$, puis on traite le poteau, où l'état est uniaxial.

:::: calcul Contrainte équivalente de l'arbre en fonction de d
- [3] On remplace $\sigma = 32\,M_f/(\pi d^3)$ et $\tau = 16\,M_t/(\pi d^3)$ dans Tresca ; $4\,\tau^2$ fait apparaître $(32\,M_t/(\pi d^3))^2$ :

  $$\sigma_{\text{éq,T}}(d) = \sqrt{\left(\frac{32\,M_f}{\pi d^3}\right)^2 + \left(\frac{32\,M_t}{\pi d^3}\right)^2}$$

- [4] On met $32/(\pi d^3)$, positif, en facteur sous la racine : $\sqrt{a^2 X} = a\sqrt{X}$ pour $a > 0$.
- [3] On obtient la forme du moment idéal de Tresca :

  $$\sigma_{\text{éq,T}}(d) = \frac{32}{\pi d^3}\sqrt{M_f^2 + M_t^2}$$

- [3] Pour von Mises, $3\,\tau^2 = 0{,}75 \times (32\,M_t/(\pi d^3))^2$, car $3 \times 16^2 = 768 = 0{,}75 \times 32^2$ :

  $$\sigma_{\text{éq,VM}}(d) = \frac{32}{\pi d^3}\sqrt{M_f^2 + 0{,}75\,M_t^2}$$

- [3] La fonction $d \mapsto 32\,M_i/(\pi d^3)$ est décroissante ; la condition $32\,M_i/(\pi d^3) \leq R_{pe}$ s'isole en multipliant par $d^3$ puis en divisant par $R_{pe}$, positifs :

  $$d \geq \sqrt[3]{\frac{32\,M_i}{\pi\,R_{pe}}}$$

- [2] Application numérique : $M_f = 0{,}75\,M_t$, donc $\sqrt{M_f^2 + M_t^2} = 1{,}25\,M_t = 613\,125$ N·mm et $\sqrt{M_f^2 + 0{,}75\,M_t^2} = M_t\sqrt{1{,}3125} \approx 561\,938$ N·mm.
- [4] Tresca : $32 \times 613\,125 / (\pi \times 78{,}33) \approx 79\,726$ mm³, racine cubique 43,04 mm. Von Mises : $32 \times 561\,938 / (\pi \times 78{,}33) \approx 73\,071$ mm³, racine cubique 41,81 mm.
- [4] Pour $d = 45$ mm : $\sigma_{\text{éq}} = 32\,M_i/(\pi d^3)$, avec $\pi \times 45^3 \approx 286\,278$ mm³, donne $\sigma_{\text{éq,T}} \approx 68{,}5$ MPa et $\sigma_{\text{éq,VM}} \approx 62{,}8$ MPa ($\sigma = 41{,}1$ MPa, $\tau = 27{,}4$ MPa).
- [1] Résultat :

  $$d_{\text{T}} \geq 43{,}0 \text{ mm} \qquad d_{\text{VM}} \geq 41{,}8 \text{ mm}$$

::::

On passe au poteau, avec les valeurs du catalogue.

:::: calcul Contrainte maximale au pied du poteau
- [3] Module de flexion du tube, de demi-largeur $v$ :

  $$W_{el} = \frac{I_{Gz}}{v}$$

- [4] La contrainte $\sigma(y) = N/S - M_{fz}\,y/I_{Gz}$ est une fonction affine de $y$ : elle est extrême sur une fibre $y = \pm v$.
- [3] Sur la fibre côté bras, la compression $N/S < 0$ et la flexion ont le même signe, leurs valeurs absolues s'ajoutent :

  $$\sigma = \frac{N}{S} - \frac{|M_{fz}|}{W_{el}}$$

- [4] Au pied, l'effort tranchant est nul ($T_y = 0$, la charge est verticale) et le bras ne tord pas le poteau ($M_t = 0$). Donc $\tau = 0$.
- [3] Avec $\tau = 0$, les deux critères redonnent la même valeur : $\sigma_{\text{éq,T}} = \sigma_{\text{éq,VM}} = |\sigma|$.
- [2] $W_{el} = 1\,490 \times 10^4/75 \approx 198\,667$ mm³, puis :

  $$\sigma = \frac{-4\,905}{4\,480} - \frac{9{,}81 \times 10^6}{198\,667} \approx -1{,}09 - 49{,}38$$

- [4] Le catalogue arrondit $W_{el}$ à 199 cm³. On garde la valeur calculée, pour rester cohérent avec $I_{Gz}$.
- [1] Résultat :

  $$\sigma \approx -50{,}5 \text{ MPa} \qquad \sigma_{\text{éq}} \approx 50{,}5 \text{ MPa pour les deux critères}$$

::::

Quand le bras tourne, le cours de [flexion déviée](flexion-traction-deviee.md) trouve au plus 70,9 MPa, au coin le plus comprimé. Ce coin ne porte, lui aussi, qu'une contrainte normale : les deux critères redonnent $|\sigma| = 70{,}9$ MPa, sous 78,3 MPa.

**Conclusion.** L'arbre doit faire au moins 43,0 mm selon Tresca et 41,8 mm selon von Mises. On choisit $d = 45$ mm (68,5 MPa et 62,8 MPa, sous 78,3 MPa). Au pied du poteau en tube 150 × 150 × 8, l'état est uniaxial et les deux critères donnent la même contrainte équivalente, 50,5 MPa, sous 78,3 MPa.

:::

```python run
import math

MASS = 500.0                # kg, hoisted load
GRAVITY = 9.81              # m/s²
SPAN = 300.0                # mm
DRUM_RADIUS = 100.0         # mm
RPE = 235 / 3               # MPa, S235 steel, safety factor 3
VON_MISES_FACTOR = 0.75     # Mi = √(Mf² + 0.75 Mt²)
CHOSEN_DIAMETER = 45        # mm, chosen standard diameter
ARM = 2000.0                # mm
AREA = 4480.0               # mm², tube 150 × 150 × 8 (Tata Steel)
INERTIA = 1490e4            # mm⁴
V_MAX = 75.0                # mm


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


force = MASS * GRAVITY      # N
m_f = force * SPAN / 4
m_t = force * DRUM_RADIUS
mi_tresca = math.hypot(m_f, m_t)
mi_mises = math.sqrt(m_f**2 + VON_MISES_FACTOR * m_t**2)
for name, m_i in (("Tresca", mi_tresca), ("von Mises", mi_mises)):
    d_min = (32 * m_i / (math.pi * RPE)) ** (1 / 3)
    sigma_eq = 32 * m_i / (math.pi * CHOSEN_DIAMETER**3)
    print(f"{name} : Mi = {fr(m_i / 1000, 1)} N·m, d min = {fr(d_min, 1)} mm")
    print(f"   avec {CHOSEN_DIAMETER} mm : σéq = {fr(sigma_eq, 1)} MPa")

w_el = INERTIA / V_MAX
normal_stress = -force / AREA
bending_stress = force * ARM / w_el
sigma = normal_stress - bending_stress
print(f"poteau : Wel = {fr(w_el)} mm³, N/S = {fr(normal_stress, 2)} MPa")
print(f"poteau : σ = {fr(sigma, 1)} MPa, σéq = {fr(abs(sigma), 1)} MPa")
sigma_max_diagonal = abs(normal_stress) + bending_stress * math.sqrt(2)
print(f"poteau, bras à 45° : σéq = {fr(sigma_max_diagonal, 1)} MPa")
```

![Exercice 6 : 1. graphes exacts de σéq en fonction de d (35 à 60 mm) pour l'arbre du treuil, Tresca (bleu) et von Mises (violet) ; ils coupent Rpe = 78,3 MPa en d = 43,0 mm et d = 41,8 mm ; pour d = 45 mm, 68,5 et 62,8 MPa ; 2. plan (σI ; σII) pour Rpe = 78,3 MPa : le point du poteau (−50,5 ; 0) est sur l'axe σI, que l'hexagone et l'ellipse coupent au même point, −78,3 ; le point de l'arbre de 45 mm (54,8 ; −13,7) est dans les deux domaines](img/cri-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** Les deux courbes décroissent comme $1/d^3$ ; la bleue (Tresca) reste au-dessus et coupe $R_{pe}$ plus tard, en 43,0 mm contre 41,8 mm.
- **Points orange.** À 45 mm, 68,5 et 62,8 MPa : les deux critères acceptent l'arbre.
- **Panneau 2.** Le point du poteau, $(-50{,}5 \,;\, 0)$, est sur l'axe $\sigma_I$, que l'hexagone et l'ellipse coupent au même point, $-78{,}3$. Le point de l'arbre de 45 mm, $(54{,}8 \,;\, -13{,}7)$, est dans les deux domaines.
- **Interprétation.** Le critère ne change le diamètre que de 3 % ici ; il ne change rien quand l'état est uniaxial.

**Décision : on retient un arbre plein de 45 mm, accepté par les deux critères (Tresca, le plus prudent, demande 43,0 mm) ; la [rigidité en torsion](../fil-1-bases/torsion.md#les-conditions-de-resistance-et-de-rigidite) peut encore imposer plus.**

**Le poteau en tube 150 × 150 × 8 est admis : 50,5 MPa, et 70,9 MPa au plus quand le bras tourne. Son état reste uniaxial. Il reste à vérifier son [flambement](../fil-4-stabilite-energie/flambement.md).**

## Exercice 7 — La vis serrée au couple (exercice pivot : vérifier une tige tendue et tordue pendant le serrage)

**Difficulté : 5/5**

**Énoncé.** Le pied de la potence est fixé par des vis M12 de classe `8.8` ($R_e = 640$ MPa).

Au serrage, la clé dynamométrique met dans chaque vis une précharge $F_0 = 35$ kN. Une partie du couple de serrage se perd en frottement sous la tête ; l'autre, $M_t = 45$ N·m, passe dans le filetage et **tord** la tige pendant le serrage. Ce couple est proportionnel à la précharge.

Dans le filetage, on calcule sur la section résistante $S_{\text{rés}} = 84{,}3$ mm² (NF EN ISO 898-1), de diamètre équivalent $d_s = \sqrt{4\,S_{\text{rés}}/\pi}$. Les règles de calcul des assemblages vissés admettent couramment, au serrage, une contrainte équivalente de 90 % de $R_e$, soit 576 MPa.

1. Calculer $d_s$, la contrainte normale $\sigma$ et la contrainte tangentielle $\tau$ dans la tige pendant le serrage.
2. Calculer $\sigma_{\text{éq,T}}$ et $\sigma_{\text{éq,VM}}$. La vis est-elle admise au serrage ?
3. Quelle précharge maximale chaque critère autorise-t-il ? Que devient la contrainte une fois la clé retirée ?

![Exercice 7 : 1. le pied de la potence fixé sur sa platine par des vis M12, coupe à travers une vis : tête, platine, filetage dans le support ; la clé applique le couple de serrage ; la précharge F0 = 35 kN tend la tige, le couple M_t = 45 N·m la tord dans le filetage ; 2. la section résistante, S_rés = 84,3 mm², d_s = 10,36 mm, avec σ uniforme et τ maximal à la surface](img/cri-vis.svg)

**Rappel.** [Traction et compression](../fil-1-bases/traction-compression.md) : dans une tige tendue, loin des points d'application des charges, la contrainte normale est uniforme : $\sigma = N/S$.

**Rappel.** [Torsion des arbres circulaires](../fil-1-bases/torsion.md) : la contrainte tangentielle est maximale à la surface, $\tau = 16\,M_t/(\pi d^3)$.

**Solution**

1. **Contraintes au serrage.** $d_s \approx 10{,}36$ mm ; $\sigma = 35\,000/84{,}3 \approx 415{,}2$ MPa ; $\tau = 16 \times 45\,000/(\pi \times 10{,}36^3) \approx 206{,}1$ MPa.
2. **Critères.** Tresca : $\sqrt{\sigma^2 + 4\tau^2} \approx 585{,}1$ MPa $> 576$. Von Mises : $\sqrt{\sigma^2 + 3\tau^2} \approx 547{,}5$ MPa $\leq 576$. La vis est admise selon von Mises, le critère des règles de calcul des vis, et refusée selon Tresca.
3. **Précharge maximale.** Les deux contraintes sont proportionnelles à $F_0$ : von Mises autorise $F_0 \leq 36{,}8$ kN, Tresca $34{,}5$ kN. Clé retirée, la torsion se relâche : il ne reste que $\sigma \approx 415{,}2$ MPa, 65 % de $R_e$.

**Décision : on serre les vis M12 à $F_0 = 35$ kN ; pendant le serrage, la tige travaille à 547,5 MPa selon von Mises, sous les 576 MPa admis. Au-delà de 36,8 kN, cette limite de 90 % de $R_e$ serait dépassée.**

::: demonstration

**Données.** $F_0 = 35\,000$ N ; $M_t = 45\,000$ N·mm ; $S_{\text{rés}} = 84{,}3$ mm² ; $R_e = 640$ MPa ; limite au serrage $0{,}9\,R_e = 576$ MPa.

**On cherche.** $d_s$, $\sigma$, $\tau$, $\sigma_{\text{éq,T}}$, $\sigma_{\text{éq,VM}}$ et la précharge maximale pour chaque critère.

**Raisonnement.** Démonstration directe : traction et torsion donnent $\sigma$ et $\tau$ ; les formules du cas $\sigma$ et $\tau$ donnent les contraintes équivalentes ; la proportionnalité à $F_0$ donne la précharge maximale.

:::: calcul Vis tendue et tordue au serrage
- [3] Diamètre équivalent de la section résistante, puis les deux contraintes :

  $$d_s = \sqrt{\frac{4\,S_{\text{rés}}}{\pi}} \qquad \sigma = \frac{F_0}{S_{\text{rés}}} \qquad \tau = \frac{16\,M_t}{\pi d_s^3}$$

- [3] Contraintes équivalentes :

  $$\sigma_{\text{éq,T}} = \sqrt{\sigma^2 + 4\,\tau^2} \qquad \sigma_{\text{éq,VM}} = \sqrt{\sigma^2 + 3\,\tau^2}$$

- [3] $M_t$ est proportionnel à $F_0$, donc $\sigma$, $\tau$ et $\sigma_{\text{éq}}$ aussi. La précharge maximale s'obtient par une règle de trois :

  $$F_{0,\max} = F_0\,\frac{0{,}9\,R_e}{\sigma_{\text{éq}}}$$

- [2] $d_s = \sqrt{4 \times 84{,}3/\pi} \approx 10{,}36$ mm ; $\sigma = 35\,000/84{,}3 \approx 415{,}2$ MPa ; $\tau = 16 \times 45\,000/(\pi \times 10{,}36^3) \approx 206{,}1$ MPa.
- [2] Tresca : $\sqrt{415{,}2^2 + 4 \times 206{,}1^2} \approx 585{,}1$ MPa. Von Mises : $\sqrt{415{,}2^2 + 3 \times 206{,}1^2} \approx 547{,}5$ MPa.
- [2] Précharge maximale : $35 \times 576/547{,}5 \approx 36{,}8$ kN (von Mises) et $35 \times 576/585{,}1 \approx 34{,}5$ kN (Tresca).
- [4] Clé retirée, $\tau$ disparaît presque : il reste $\sigma \approx 415{,}2$ MPa, soit $415{,}2/640 \approx 65$ % de $R_e$.
- [1] Résultat :

  $$\sigma_{\text{éq,VM}} \approx 547{,}5 \text{ MPa} \leq 576 \text{ MPa} \qquad F_{0,\max} \approx 36{,}8 \text{ kN (von Mises)}$$

::::

**Conclusion.** Pendant le serrage, $\sigma \approx 415{,}2$ MPa et $\tau \approx 206{,}1$ MPa ; von Mises donne 547,5 MPa, sous 576 MPa, mais Tresca 585,1 MPa.

La précharge de 35 kN est admise selon von Mises, qui tolère jusqu'à 36,8 kN ; Tresca limiterait à 34,5 kN. Une fois serrée, la vis ne porte plus que 415,2 MPa de traction.

:::

```python run
import math

PRELOAD = 35_000.0          # N
THREAD_TORQUE = 45_000.0    # N·mm, torque twisting the shank
STRESS_AREA = 84.3          # mm², stress area of an M12 bolt
YIELD = 640.0               # MPa, yield strength of the bolt
USAGE = 0.9                 # share of the yield strength allowed


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


diameter = math.sqrt(4 * STRESS_AREA / math.pi)
sigma = PRELOAD / STRESS_AREA
tau = 16 * THREAD_TORQUE / (math.pi * diameter ** 3)
tresca = math.sqrt(sigma ** 2 + 4 * tau ** 2)
von_mises = math.sqrt(sigma ** 2 + 3 * tau ** 2)
limit = USAGE * YIELD
print(f"ds = {fr(diameter, 2)} mm")
print(f"σ = {fr(sigma, 1)} MPa, τ = {fr(tau, 1)} MPa")
print(f"limite au serrage : {fr(limit)} MPa")
for name, value in (("von Mises", von_mises), ("Tresca", tresca)):
    print(f"{name} : {fr(value, 1)} MPa")
    print(f"F0 max ({name}) = {fr(limit / value * PRELOAD / 1000, 1)} kN")
share = 100 * sigma / YIELD
print(f"après serrage : {fr(sigma, 1)} MPa, soit {fr(share)} % de Re")
```

![Exercice 7 : graphe exact des contraintes équivalentes dans la tige de la vis M12 pendant le serrage, en fonction de la précharge F0 de 0 à 45 kN (le couple dans le filetage lui est proportionnel) : Tresca 16,72 F0 (bleu), von Mises 15,64 F0 (violet), F0 en kN ; limite 0,9 Re = 576 MPa en tirets, atteinte à 34,5 kN (Tresca) et 36,8 kN (von Mises) ; trait vertical à F0 = 35 kN : 585,1 et 547,5 MPa](img/cri-vis-graphe.svg)

**Sur le graphe.**

- **Droite violette.** Von Mises : à 35 kN, 547,5 MPa, sous la limite ; elle la croise à 36,8 kN.
- **Droite bleue.** Tresca croise la limite dès 34,5 kN : à 35 kN, 585,1 MPa.
- **Interprétation.** Pendant le serrage, la torsion ajoute 32 % à la contrainte de traction ; c'est pour cela que l'on ne serre pas une vis jusqu'à $R_e$ en traction seule.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un point porte 30 MPa de contrainte normale et 20 MPa de contrainte tangentielle. Que vaut la contrainte équivalente de Tresca ?
2. En contraintes planes, les deux contraintes principales du plan valent 100 et 60 MPa. Que vaut la contrainte équivalente de Tresca ?
3. Une bille d'acier pleine est comprimée de la même façon dans toutes les directions. Que vaut sa contrainte équivalente ?
4. Tresca donne 100 MPa en un point. Entre quelles valeurs se trouve von Mises ?
5. Cette question vient du cours sur le cercle de Mohr. Que lit-on au centre du cercle, et que vaut son rayon pour une traction simple de 80 MPa ?

**Solution**

1. **50 MPa.** La racine de 30² + 4 × 20². À revoir : [Les deux critères dans le cas σ et τ](#les-deux-criteres-dans-le-cas-et).
2. **100 MPa, et non 40.** La troisième contrainte, nulle, est la plus petite. À revoir : [Le critère de Tresca](#le-critere-de-tresca-le-cisaillement-maximal).
3. **0.** Les trois contraintes principales sont égales : aucun écart, donc aucun glissement. À revoir : [Le critère de von Mises](#le-critere-de-von-mises-l-energie-de-distorsion).
4. **Entre 86,6 et 100 MPa.** À revoir : [Le cisaillement pur](#le-cisaillement-pur-le-plus-grand-ecart-3-2).
5. **La moyenne des deux contraintes normales ; 40 MPa.** À revoir : [Le cercle de Mohr](etat-contrainte-cercle-mohr.md#le-cercle-de-mohr).

## L'essentiel

- Un critère de limite élastique réunit un état de contrainte multiaxial en une contrainte équivalente, comparée à la limite de l'essai de traction :
  - $\boldsymbol{\sigma_{\text{éq}} \leq R_{pe} = R_e / s}$
- Tresca limite le cisaillement maximal ; on range d'abord les trois contraintes principales, la contrainte nulle comprise :
  - $\boldsymbol{\sigma_{\text{éq,T}} = \sigma_1 - \sigma_3}$
- Von Mises limite l'énergie de distorsion :
  - $\boldsymbol{\sigma_{\text{éq,VM}} = \sqrt{\tfrac{1}{2}\left[(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right]}}$
- Pour un point qui porte $\sigma$ et $\tau$ (arbre, poutre) :
  - $\boldsymbol{\sigma_{\text{éq,T}} = \sqrt{\sigma^2 + 4\,\tau^2}}$
  - $\boldsymbol{\sigma_{\text{éq,VM}} = \sqrt{\sigma^2 + 3\,\tau^2}}$
- En cisaillement pur, l'écart est maximal, rapport $\sqrt{3}/2$ :
  - $\boldsymbol{R_{eg} = R_e / 2 \text{ (Tresca)}}$
  - $\boldsymbol{R_{eg} = R_e / \sqrt{3} \text{ (von Mises)}}$
- Image mentale : dans le plan $(\sigma_I \,;\, \sigma_{II})$, l'hexagone de Tresca est inscrit dans l'ellipse de von Mises ; ils se touchent en traction simple et en traction biaxiale égale.
- En état uniaxial (poteau sans cisaillement), les deux critères redonnent $|\sigma|$.
- Les métaux ductiles suivent Tresca ou von Mises (l'Eurocode 3 utilise von Mises) ; les matériaux fragiles suivent Rankine ou Mohr-Coulomb.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver les contraintes principales d'un état plan | $\sigma_{I,II} = (\sigma_x + \sigma_y)/2 \pm \sqrt{((\sigma_x - \sigma_y)/2)^2 + \tau_{xy}^2}$, puis ranger avec 0 | Les formules, exercice 3 |
| Vérifier par Tresca | $\sigma_1 - \sigma_3 \leq R_{pe}$ | Exercice 3 |
| Vérifier par von Mises | $\sqrt{\sigma_x^2 + \sigma_y^2 - \sigma_x\sigma_y + 3\tau_{xy}^2} \leq R_{pe}$ | Exercice 3 |
| Vérifier un point d'arbre ou de poutre | $\sqrt{\sigma^2 + 4\tau^2}$ ou $\sqrt{\sigma^2 + 3\tau^2} \leq R_{pe}$ | Exemple travaillé |
| Dimensionner un arbre fléchi et tordu | $d \geq \sqrt[3]{32\,M_i / (\pi R_{pe})}$, $M_i$ de Tresca ou de von Mises | Exercice 6 |
| Trouver la limite en cisaillement | $R_{eg} = R_e/2$ ou $R_e/\sqrt{3}$ | Exercice 2 |
| Vérifier un état triaxial | $\sigma_1 - \sigma_3$ et $\sqrt{((\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2)/2}$ | Exercice 1 |
| Vérifier un point de charpente (Eurocode 3) | $\sqrt{\sigma^2 + 3\tau^2} \leq f_y/\gamma_{M0}$ | Exercice 4 |
| Dimensionner la paroi d'un réservoir mince | $\sigma_{\text{éq,T}} = \sigma_\theta$, $\sigma_{\text{éq,VM}} = (\sqrt{3}/2)\,\sigma_\theta$ | Exercice 5 |
| Vérifier une vis au serrage | $\sigma = F_0/S_{\text{rés}}$, $\tau = 16\,M_t/(\pi d_s^3)$, von Mises $\leq 0{,}9\,R_e$ | Exercice 7 |
| Vérifier une section de charpente | Eurocode 3, $\sqrt{\sigma_{x,Ed}^2 + 3\tau_{Ed}^2} \leq f_y/\gamma_{M0}$ | Les formules |
| Traiter un matériau fragile | Rankine $\sigma_1 \leq R_t$ ; Mohr-Coulomb $\sigma_1/R_t - \sigma_3/R_c \leq 1$ | Approfondissement |

# Ressources et liens

## Sources du cours

- [David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), 2001 (PDF, en anglais)](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf) : rupture et glissement (p. 2), Tresca (p. 2 à 4), von Mises (p. 5 et 6).
- [Frédéric Golay, *Résistance des matériaux*, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : contraintes principales (p. 18 et 19), critères (p. 24).
- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : critère de von Mises (p. 40), flexion et torsion (p. 48).

## Vidéos et liens

- [Vidéo — Bâtisseurs du Futur : critères de résistance, Rankine, Tresca, von Mises](https://www.youtube.com/watch?v=fYCTsEptvBg)
- [Vidéo — Frederic Bruyere : sollicitations composées, critères de Tresca et de von Mises](https://www.youtube.com/watch?v=Qoqd68eZBBA)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
