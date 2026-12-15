---
id: Timmy-RDM-CMP-CTRE-001
titre: "Critères de limite élastique : Tresca et von Mises"
niveau: avance
classe: BAC+3
tags: [licence, BC06, critère de limite élastique, Tresca, von Mises, contrainte équivalente, contraintes principales, arbre, Eurocode 3]
ordre: 4
resume: L'essai de traction donne une seule limite, Re, pour une seule contrainte. Une pièce réelle porte plusieurs contraintes à la fois. Un critère les réunit en une contrainte équivalente σéq que l'on compare à Re. Tresca limite le cisaillement maximal (σ1 − σ3 ≤ Re) ; von Mises limite l'énergie de distorsion, σéq = √(σ² + 3τ²) pour un arbre. On compare l'hexagone et l'ellipse dans le plan des contraintes principales, on dimensionne l'arbre du treuil par les deux critères, puis on revient au poteau de la potence.
---

> **Fil rouge 3 (sollicitations composées et critères)** · **Vient de** : [état de contrainte et cercle de Mohr](etat-contrainte-cercle-mohr.md), [flexion et torsion des arbres](flexion-torsion-arbres.md), [contrainte, déformation et essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md) (fil 1) · **Sert à** : fatigue des pièces (fil 5), calcul par éléments finis (fil 6)

> **Programme officiel** · Licence Mécanique, fiche nationale RNCP38977 (France compétences) · bloc BC06 « Utiliser des concepts théoriques pour résoudre des problèmes d'ingénierie mécanique en industrie ou en bureau d'études » (compétence « Utiliser les notions de champ de force, déplacement, vitesse, déformation et contrainte pour proposer des applications simples » : contraintes principales, contrainte équivalente, critères de limite élastique de Tresca et de von Mises) ; repère : ressource R5.02 « Dimensionnement des Structures » du programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022)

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

On ne peut pas faire un essai pour chaque combinaison de $\sigma$ et de $\tau$. On choisit donc une **hypothèse physique** sur ce qui déclenche la plastification, et on en tire une **contrainte équivalente** $\sigma_{\text{éq}}$ : la contrainte de traction simple qui serait aussi dangereuse que l'état réel.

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

Les deux critères ne dépendent pas du signe des contraintes ni d'une pression uniforme : une pièce plongée au fond de la mer ne plastifie pas.

```mermaid
flowchart TB
    A["Essai de traction :<br/>une limite Re"] --> C["Critère de<br/>limite élastique"]
    B["État réel :<br/>σ et τ ensemble"] --> C
    C --> T["Tresca :<br/>cisaillement max"]
    C --> M["von Mises :<br/>énergie de distorsion"]
    T --> E["σéq ≤ Rpe"]
    M --> E
```

> **À retenir** : un critère transforme un état de contrainte multiaxial en **une seule contrainte équivalente** $\sigma_{\text{éq}}$, que l'on compare à $R_e$ (ou à $R_{pe}$) comme en traction simple ; Tresca est un peu plus prudent que von Mises, avec au plus 13,4 % d'écart (rapport $\sqrt{3}/2$).

::: facile
Un acier cède quand ses atomes glissent.
Le glissement vient du cisaillement.
Tresca regarde le plus grand cisaillement.
Von Mises regarde l'énergie qui déforme la forme.
Les 2 donnent presque le même résultat.
:::

# Les formules

## Les contraintes principales

Le [cours du cercle de Mohr](etat-contrainte-cercle-mohr.md) montre qu'en tout point d'une pièce il existe trois facettes perpendiculaires sans contrainte tangentielle. Leurs contraintes normales sont les **contraintes principales**, rangées ainsi :

$$\sigma_1 \geq \sigma_2 \geq \sigma_3$$

En **contraintes planes** (état $\sigma_x$, $\sigma_y$, $\tau_{xy}$ dans le plan $(\vec{x}, \vec{y})$), la troisième direction $\vec{z}$ est principale, de contrainte nulle. Les deux contraintes principales du plan, notées $\sigma_{I}$ et $\sigma_{II}$ comme dans le cours du cercle de Mohr, valent :

$$\sigma_{I,\,II} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$$

**Ce que cela représente.**

- **Données.** Le point A de l'arbre du treuil de diamètre 45 mm : $\sigma_x = 41{,}1$ MPa, $\sigma_y = 0$, $\tau_{xy} = 27{,}4$ MPa.
- **Méthode.** Centre du cercle de Mohr $c = (\sigma_x + \sigma_y)/2 = \sigma_x / 2 = 20{,}6$ MPa et rayon $R = \sqrt{(\sigma_x/2)^2 + \tau_{xy}^2} = \sqrt{20{,}6^2 + 27{,}4^2} = 34{,}3$ MPa.
- **Résultat.** $\sigma_I = c + R \approx 54{,}8$ MPa et $\sigma_{II} = c - R \approx -13{,}7$ MPa (valeurs non arrondies) ; rangées avec la contrainte nulle : $\sigma_1 = 54{,}8$, $\sigma_2 = 0$, $\sigma_3 = -13{,}7$ MPa.
- **Interprétation.** Le rangement compte : la contrainte nulle, hors du plan, peut être $\sigma_1$, $\sigma_2$ ou $\sigma_3$ selon les signes de $\sigma_I$ et $\sigma_{II}$.

## Le critère de Tresca : le cisaillement maximal

Sur le cercle de Mohr, le **cisaillement maximal** en un point est le rayon du plus grand des trois cercles, celui qui va de $\sigma_3$ à $\sigma_1$ : $\tau_{\max} = (\sigma_1 - \sigma_3)/2$. Dans l'essai de traction à la limite, $\sigma_1 = R_e$ et $\sigma_2 = \sigma_3 = 0$, donc $\tau_{\max} = R_e / 2$. Le critère de Tresca égale ces deux cisaillements :

$$\sigma_{\text{éq,T}} = \sigma_1 - \sigma_3 \leq R_e$$

**Ce que cela représente.**

- **Données.** Un état triaxial $\sigma_1 = 150$ MPa, $\sigma_2 = 50$ MPa, $\sigma_3 = -50$ MPa, acier S235.
- **Méthode.** On ne garde que les deux contraintes extrêmes : $\sigma_{\text{éq,T}} = \sigma_1 - \sigma_3 = 150 - (-50) = 200$ MPa.
- **Résultat.** $\sigma_{\text{éq,T}} = 200 \text{ MPa} \leq 235$ MPa, soit $\tau_{\max} = 100 \text{ MPa} \leq 117{,}5$ MPa : élastique.
- **Interprétation.** La contrainte intermédiaire $\sigma_2$ n'intervient pas : c'est la faiblesse du critère, et aussi sa simplicité.

![Critère de Tresca sur les cercles de Mohr (demi-cercles τ ≥ 0, même échelle sur σ et τ) : 1. essai de traction à la limite, cercle de 0 à Re = 235 MPa, cisaillement maximal Re/2 = 117,5 MPa ; 2. état σ1 = 150 MPa, σ2 = 50 MPa, σ3 = −50 MPa : le plus grand cercle, de σ3 à σ1, a pour rayon τmax = 100 MPa, sous la limite 117,5 MPa](img/cri-tresca-mohr.svg)

Les cercles de Mohr suivent la convention du cours du cercle de Mohr ($\sigma$ en abscisse, $\tau$ en ordonnée, même échelle) ; chaque cercle est symétrique par rapport à l'axe $\sigma$, on n'en dessine que la moitié haute : ici seuls les rayons comptent.

## Le critère de von Mises : l'énergie de distorsion

Un cube de matière chargé stocke une énergie élastique. Une partie change son **volume**, l'autre change sa **forme** : c'est l'**énergie de distorsion**. On admet son expression par unité de volume, établie en mécanique des milieux continus :

$$W_d = \frac{1 + \nu}{6\,E}\left[(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right]$$

Le critère de von Mises égale $W_d$ à sa valeur dans l'essai de traction à la limite. On obtient la contrainte équivalente de von Mises :

$$\sigma_{\text{éq,VM}} = \sqrt{\frac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}} \leq R_e$$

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

**Ce que cela représente.**

- **Données.** Le même état $\sigma_1 = 150$, $\sigma_2 = 50$, $\sigma_3 = -50$ MPa.
- **Méthode.** Les trois écarts valent 100, 100 et $-200$ MPa : $\sigma_{\text{éq,VM}} = \sqrt{(100^2 + 100^2 + 200^2)/2} = \sqrt{30\,000}$.
- **Résultat.** $\sigma_{\text{éq,VM}} \approx 173{,}2 \text{ MPa} < 200$ MPa (Tresca).
- **Interprétation.** Von Mises tient compte de $\sigma_2$ et donne ici une contrainte équivalente plus faible : il est moins sévère que Tresca.

## Les deux critères dans le cas σ et τ

Dans un arbre ou une poutre, le point le plus sollicité porte une contrainte normale $\sigma$ et une contrainte tangentielle $\tau$ (état $\sigma_x = \sigma$, $\sigma_y = 0$, $\tau_{xy} = \tau$). Les deux critères prennent alors une forme simple, qu'on utilise sans calculer les contraintes principales :

$$\sigma_{\text{éq,T}} = \sqrt{\sigma^2 + 4\,\tau^2} \qquad \sigma_{\text{éq,VM}} = \sqrt{\sigma^2 + 3\,\tau^2}$$

:::: calcul Des contraintes principales à la forme en σ et τ
- [3] Avec $\sigma_y = 0$, la formule des contraintes principales donne, en posant $R = \sqrt{\sigma^2/4 + \tau^2}$ :

  $$\sigma_I = \frac{\sigma}{2} + R \qquad \sigma_{II} = \frac{\sigma}{2} - R$$

- [4] $R \geq |\sigma|/2$, donc $\sigma_I \geq 0 \geq \sigma_{II}$ : la contrainte nulle hors du plan est au milieu, et $\sigma_1 = \sigma_I$, $\sigma_2 = 0$, $\sigma_3 = \sigma_{II}$.
- [3] Tresca : on soustrait les deux contraintes extrêmes, les termes $\sigma/2$ s'annulent.

  $$\sigma_1 - \sigma_3 = 2\,R = \sqrt{\sigma^2 + 4\,\tau^2}$$

- [3] Von Mises : avec $\sigma_2 = 0$, on développe les trois carrés et on regroupe :

  $$\frac{(\sigma_1 - 0)^2 + (0 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2} = \sigma_1^2 - \sigma_1\,\sigma_3 + \sigma_3^2$$

- [4] On écrit $\sigma_1^2 - \sigma_1\sigma_3 + \sigma_3^2 = (\sigma_1 + \sigma_3)^2 - 3\,\sigma_1\sigma_3$, avec la somme $\sigma_1 + \sigma_3 = \sigma$ et le produit $\sigma_1\sigma_3 = \sigma^2/4 - R^2 = -\tau^2$ (identité $(a + b)(a - b) = a^2 - b^2$).
- [2] On remplace la somme et le produit :

  $$\sigma_1^2 - \sigma_1\,\sigma_3 + \sigma_3^2 = \sigma^2 + 3\,\tau^2$$

- [1] Résultat :

  $$\sigma_{\text{éq,T}} = \sqrt{\sigma^2 + 4\,\tau^2} \qquad \sigma_{\text{éq,VM}} = \sqrt{\sigma^2 + 3\,\tau^2}$$

::::

**Ce que cela représente.**

- **Données.** Arbre du treuil de 45 mm : $\sigma = 41{,}1$ MPa, $\tau = 27{,}4$ MPa.
- **Méthode.** $\sigma_{\text{éq,T}} = \sqrt{41{,}1^2 + 4 \times 27{,}4^2}$ et $\sigma_{\text{éq,VM}} = \sqrt{41{,}1^2 + 3 \times 27{,}4^2}$.
- **Résultat.** $\sigma_{\text{éq,T}} \approx 68{,}5$ MPa et $\sigma_{\text{éq,VM}} \approx 62{,}8$ MPa, avec les valeurs non arrondies.
- **Interprétation.** Le coefficient de $\tau^2$ fait toute la différence : 4 pour Tresca, 3 pour von Mises. Sans $\tau$, les deux critères redonnent $|\sigma|$.

![Cas σ et τ (arbre, poutre) : limite élastique dans le plan (σ/Re ; τ/Re), même échelle ; Tresca √(σ² + 4τ²) = Re, courbe bleue, coupe l'axe τ en 0,5 ; von Mises √(σ² + 3τ²) = Re, courbe violette, le coupe en 0,577 ; les deux courbes partent de σ = Re en τ = 0](img/cri-sigma-tau.svg)

## Comparer les critères dans le plan des contraintes principales

En contraintes planes, on place chaque état par le point $(\sigma_I \,;\, \sigma_{II})$. Ce plan s'appelle souvent « plan $(\sigma_1, \sigma_2)$ » dans les livres ; on garde ici $\sigma_I$, $\sigma_{II}$ pour ne pas confondre avec le rangement $\sigma_1 \geq \sigma_2 \geq \sigma_3$. La troisième contrainte est nulle. Le critère de von Mises devient :

$$\sigma_I^2 - \sigma_I\,\sigma_{II} + \sigma_{II}^2 \leq R_e^2$$

**Ce que cela représente.**

- **Données.** Les états limites de Tresca, $\max(|\sigma_I|, |\sigma_{II}|, |\sigma_I - \sigma_{II}|) = R_e$, et de von Mises, $\sigma_I^2 - \sigma_I\sigma_{II} + \sigma_{II}^2 = R_e^2$.
- **Méthode.** Tresca donne six segments, donc un **hexagone** ; von Mises, une forme quadratique positive, donc une **ellipse** d'axes à 45°. Sur la bissectrice $\sigma_I = \sigma_{II} = a$ : $a^2 = R_e^2$, soit $a = R_e$.
- **Résultat.** Au point $(R_e \,;\, R_e)$, von Mises donne $R_e^2 - R_e^2 + R_e^2 = R_e^2$ : les deux courbes passent par les six sommets de l'hexagone, qui est **inscrit** dans l'ellipse.
- **Interprétation.** Un point dans l'hexagone est aussi dans l'ellipse : un état accepté par Tresca est toujours accepté par von Mises.

![Critères de Tresca et de von Mises en contraintes planes, axes σI/Re et σII/Re (contraintes principales du plan) à la même échelle : l'hexagone bleu de Tresca est inscrit dans l'ellipse violette de von Mises ; ils se touchent en traction simple (1 ; 0) et en traction biaxiale égale (1 ; 1) ; sur la droite du cisaillement pur σII = −σI, Tresca s'arrête à 0,5 et von Mises à 0,577 : rapport √3/2 = 0,866](img/cri-plan-criteres.svg)

## Le cisaillement pur : le plus grand écart, √3/2

En **cisaillement pur** ($\sigma = 0$, seule $\tau$), les deux formules en $\sigma$ et $\tau$ donnent $2\,\tau$ et $\sqrt{3}\,\tau$. La limite élastique en cisaillement, $R_{eg}$, s'obtient en égalant à $R_e$ :

$$R_{eg,\text{T}} = \frac{R_e}{2} \qquad R_{eg,\text{VM}} = \frac{R_e}{\sqrt{3}}$$

**Ce que cela représente.**

- **Données.** Acier S235, $R_e = 235$ MPa.
- **Méthode.** $R_{eg,\text{T}} = 235 / 2$ et $R_{eg,\text{VM}} = 235 / \sqrt{3}$ ; leur rapport vaut $R_{eg,\text{T}} / R_{eg,\text{VM}} = \sqrt{3}/2$.
- **Résultat.** $R_{eg,\text{T}} = 117{,}5$ MPa, $R_{eg,\text{VM}} \approx 135{,}7$ MPa ; rapport $\sqrt{3}/2 \approx 0{,}866$.
- **Interprétation.** C'est l'écart maximal entre les deux critères (13,4 %). La règle $R_{eg} \approx 0{,}5\,R_e$ du [cours de cisaillement](../fil-1-bases/cisaillement.md) est celle de Tresca.

## La règle de l'Eurocode 3 pour les charpentes

Pour les charpentes métalliques, la norme NF EN 1993-1-1 (Eurocode 3, partie 1-1, édition de 2005) autorise une **vérification élastique** au point critique d'une section.

Son § 6.2.1 (5) y applique le **critère de von Mises en contraintes planes**, écrit avec des contraintes divisées par $f_y / \gamma_{M0}$ ; on en reprend ici le sens, pas le texte. Avec une contrainte transversale $\sigma_{z,Ed}$ nulle, cela revient à :

$$\sqrt{\sigma_{x,Ed}^2 + 3\,\tau_{Ed}^2} \leq \frac{f_y}{\gamma_{M0}}$$

**Ce que cela représente.**

- **Données.** $f_y$ est la limite d'élasticité (notre $R_e$), $\gamma_{M0}$ le coefficient partiel de la section (valeur recommandée 1,0), $Ed$ veut dire « valeur de calcul ».
- **Méthode.** C'est $\sigma_{\text{éq,VM}} \leq R_e / \gamma_{M0}$, avec des charges déjà majorées par les coefficients de l'Eurocode 0 (NF EN 1990).
- **Résultat.** Pour le S235 :

  $$\frac{f_y}{\gamma_{M0}} = \frac{235}{1{,}0} = 235 \text{ MPa}$$

- **Interprétation.** La sécurité est dans les charges majorées et dans $\gamma_{M0}$, pas dans un $s = 3$. Lisez la formule exacte dans l'édition de la norme que vous utilisez : la nouvelle génération d'Eurocodes change la numérotation.

## Approfondissement : les matériaux fragiles (Rankine, Mohr-Coulomb)

Une fonte grise, un béton ou une céramique ne plastifient presque pas : ils **rompent** sans prévenir, et résistent bien mieux en compression qu'en traction. Leur rupture est pilotée par la **contrainte normale de traction**, pas par le cisaillement. Le **critère de Rankine** (contrainte normale maximale) compare chaque contrainte principale à sa limite :

$$\sigma_1 \leq R_{t} \qquad |\sigma_3| \leq R_{c}$$

**Ce que cela représente.**

- **Données.** $R_t$ est la résistance à la rupture en traction, $R_c$ celle en compression, mesurées par deux essais ; on utilise $R_m$ et non $R_e$, faute de palier élastique.
- **Méthode.** En cisaillement pur, $\sigma_1 = \tau$ : Rankine donne $\tau \leq R_t$, bien plus que Tresca ($\tau \leq R_t / 2$).
- **Résultat.** En cisaillement pur, $\tau_{\text{lim}} = R_t$ ; dans le plan $(\sigma_I \,;\, \sigma_{II})$, le domaine est le carré $-R_c \leq \sigma_I \leq R_t$, $-R_c \leq \sigma_{II} \leq R_t$, décalé vers les compressions quand $R_c > R_t$.
- **Interprétation.** Le **critère de Mohr-Coulomb**, $\sigma_1 / R_t - \sigma_3 / R_c \leq 1$, relie les deux essais par une droite ; il sert aussi pour les sols et les roches.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\sigma_1 \geq \sigma_2 \geq \sigma_3$ | contraintes principales rangées (MPa) | 54,8 ; 0 ; −13,7 MPa au point A de l'arbre de 45 mm |
| $\sigma_I$, $\sigma_{II}$ | contraintes principales du plan, sans rangement (MPa) | axes du plan des critères |
| $\sigma_{\text{éq,T}}$ | contrainte équivalente de Tresca, $\sigma_1 - \sigma_3$ (MPa) | 68,5 MPa, arbre de 45 mm |
| $\sigma_{\text{éq,VM}}$ | contrainte équivalente de von Mises (MPa) | 62,8 MPa, arbre de 45 mm |
| $\tau_{\max}$ | cisaillement maximal, $(\sigma_1 - \sigma_3)/2$ (MPa) | 34,3 MPa, arbre de 45 mm |
| $W_d$ | énergie de distorsion par unité de volume (J/m³, ou N·mm/mm³) | celle de l'essai de traction à $R_e$ |
| $R_e$, $f_y$ | limite élastique (MPa) | 235 MPa pour le S235 |
| $R_{pe}$ | résistance pratique, $R_e / s$ (MPa) | 78,3 MPa avec $s = 3$ |
| $R_{eg}$ | limite élastique en cisaillement (MPa) | 117,5 MPa (Tresca), 135,7 MPa (von Mises) |
| $\gamma_{M0}$ | coefficient partiel de l'Eurocode 3 | 1,0, valeur recommandée |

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
- la [flexion et torsion des arbres](flexion-torsion-arbres.md) donne $\sigma$ et $\tau$ au point le plus sollicité, et le moment idéal ; on en justifie ici les formules.
- la [flexion composée et flexion déviée](flexion-traction-deviee.md) donne la contrainte normale au pied du poteau en tube 150 × 150 × 8 ; on vérifie ici qu'un état uniaxial ne demande pas de critère.

La suite s'appuie sur la contrainte équivalente :

- en **fatigue** (fil 5), le point A de l'arbre qui tourne passe de la traction à la compression à chaque tour ; on compare l'amplitude d'une contrainte équivalente à une limite d'endurance ;
- en **éléments finis** (fil 6), le logiciel affiche une carte de la contrainte de von Mises, à lire avec ce cours.

# Exemple travaillé

**Le cours de torsion du fil 1 donnait 40 mm à l'arbre du tambour, en ne regardant que la torsion. Or l'arbre est aussi fléchi par la charge. L'arbre de 40 mm, en S235 avec $s = 3$, tient-il selon Tresca et selon von Mises ?**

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

**Étape 6, conclure.** L'arbre de 40 mm, juste suffisant en torsion seule, **ne tient pas** quand on ajoute la flexion, quel que soit le critère. Il faut un diamètre plus grand : c'est l'exercice pivot.

# Pièges classiques

> **Piège classique** : oublier la contrainte nulle hors du plan dans Tresca. Pour $\sigma_I = 131{,}1$ MPa et $\sigma_{II} = 38{,}9$ MPa, l'écart $\sigma_I - \sigma_{II} = 92{,}2$ MPa n'est pas $\sigma_1 - \sigma_3$ : la troisième contrainte, 0, est la plus petite, et $\sigma_{\text{éq,T}} = 131{,}1 - 0 = 131{,}1$ MPa. Rangez toujours les trois contraintes avant de soustraire.

> **Piège n°2** : additionner $\sigma$ et $\tau$. Pour l'arbre de 40 mm, $58{,}5 + 39{,}0 = 97{,}5$ MPa ressemble à Tresca par hasard, mais c'est faux en général : avec $\sigma = 0$ et $\tau = 50$ MPa, la somme donne 50 MPa au lieu de $2\tau = 100$ MPa. On élève toujours au carré : $\sqrt{\sigma^2 + 4\tau^2}$ ou $\sqrt{\sigma^2 + 3\tau^2}$.

> **Piège n°3** : appliquer Tresca ou von Mises à un matériau fragile. Ces critères supposent une plastification par glissement. Une fonte grise casse en traction pour une contrainte bien plus faible qu'en compression ; on utilise Rankine ou Mohr-Coulomb, avec $R_m$ en traction et en compression, et l'on vérifie la nature du matériau sur sa norme.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Cisaillement pur : d'où vient Reg ≈ 0,5 Re ?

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
- [3] Avec $\sigma = 0$, Tresca s'écrit $\sqrt{4\,\tau^2} \leq R_e$, soit $2\,\tau \leq R_e$ pour $\tau \geq 0$.
- [4] On divise par 2, positif : le sens de l'inégalité ne change pas.

  $$\tau \leq \frac{R_e}{2} = \frac{235}{2} = 117{,}5 \text{ MPa}$$

- [3] Von Mises s'écrit $\sqrt{3\,\tau^2} \leq R_e$, soit $\sqrt{3}\,\tau \leq R_e$ ; on divise par $\sqrt{3}$, positif :

  $$\tau \leq \frac{R_e}{\sqrt{3}} = \frac{235}{\sqrt{3}} \approx 135{,}7 \text{ MPa}$$

- [4] On divise chaque limite par $s = 3$ : $R_{pg,\text{T}} = 117{,}5 / 3 \approx 39{,}17$ MPa et $R_{pg,\text{VM}} = 135{,}7 / 3 \approx 45{,}23$ MPa.
- [3] Condition de résistance en torsion, isolée au fil 1 en multipliant par $d^3$ puis en divisant par $R_{pg}$, positifs :

  $$d \geq \sqrt[3]{\frac{16\,M_t}{\pi\,R_{pg}}}$$

- [4] Application numérique avec Tresca : $16 \times 490\,500 / (\pi \times 39{,}17) \approx 63\,781$ mm³, dont la racine cubique vaut 39,95 mm.
- [4] Avec von Mises : $16 \times 490\,500 / (\pi \times 45{,}23) \approx 55\,236$ mm³, dont la racine cubique vaut 38,08 mm.
- [3] Le rapport des diamètres ne dépend que du rapport des limites, à la puissance 1/3 :

  $$\frac{d_{\text{VM}}}{d_{\text{T}}} = \left(\frac{\sqrt{3}}{2}\right)^{1/3} \approx 0{,}953$$

- [1] Résultat :

  $$d_{\text{T}} \approx 40{,}0 \text{ mm} \qquad d_{\text{VM}} \approx 38{,}1 \text{ mm}$$

::::

**Conclusion.** $R_{eg} = 117{,}5$ MPa selon Tresca et 135,7 MPa selon von Mises ; $R_{pg} \approx 39{,}2$ MPa et 45,2 MPa ; en torsion seule, l'arbre doit faire au moins 40,0 mm (Tresca) ou 38,1 mm (von Mises), soit 4,7 % de moins.

:::

```python run
import math

RE = 235.0        # MPa, S235
SAFETY = 3        # coefficient de sécurité s
TORQUE = 490_500  # N·mm

reg_tresca = RE / 2              # 2 tau <= Re
reg_mises = RE / math.sqrt(3)    # sqrt(3) tau <= Re
for name, reg in (("Tresca", reg_tresca), ("von Mises", reg_mises)):
    rpg = reg / SAFETY
    d_min = (16 * TORQUE / (math.pi * rpg)) ** (1 / 3)
    print(f"{name} : Reg = {reg:.1f} MPa, Rpg = {rpg:.1f} MPa,"
          f" d mini = {d_min:.1f} mm")
reg_ratio = reg_tresca / reg_mises
diameter_ratio = reg_ratio ** (1 / 3)
print(f"rapport des Reg = {reg_ratio:.3f}")
print(f"rapport des diamètres = {diameter_ratio:.3f}")
```

![Exercice 1, plan (σI ; σII) en MPa pour l'acier S235 (Re = 235 MPa), même échelle : la droite du cisaillement pur σII = −σI sort de l'hexagone de Tresca en τ = 117,5 MPa et de l'ellipse de von Mises en τ = 135,7 MPa : Reg = 0,5 Re ou 0,577 Re](img/cri-graphe-ex1.svg)

**Sur le graphe.**

- **Droite verte.** Le cisaillement pur $\tau$ donne $\sigma_I = \tau$ et $\sigma_{II} = -\tau$ : le point se déplace sur la seconde bissectrice.
- **Point bleu.** Il sort de l'hexagone en $\tau = 117{,}5$ MPa, sur le bord oblique $\sigma_I - \sigma_{II} = R_e$.
- **Point violet.** Il sort de l'ellipse en $\tau = 135{,}7$ MPa ; le rapport des deux vaut $\sqrt{3}/2 \approx 0{,}866$.
- **Interprétation.** C'est sur cette droite que les deux critères s'écartent le plus : la torsion est le cas où le choix du critère compte.

## Exercice 2 — Un état plan où les deux critères ne sont pas d'accord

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

  $$c = \frac{\sigma_x + \sigma_y}{2} = \frac{120 + 50}{2} = 85 \text{ MPa}$$

- [3] Le rayon combine la demi-différence et le cisaillement :

  $$R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = \sqrt{35^2 + 30^2} = \sqrt{2\,125} \approx 46{,}1 \text{ MPa}$$

- [2] $\sigma_I = c + R \approx 131{,}1$ MPa et $\sigma_{II} = c - R \approx 38{,}9$ MPa.
- [4] Les deux sont positives : la contrainte nulle, $\sigma_z$, est la plus petite. Donc $\sigma_1 = 131{,}1$, $\sigma_2 = 38{,}9$ et $\sigma_3 = 0$ MPa.
- [3] Tresca : $\sigma_{\text{éq,T}} = \sigma_1 - \sigma_3 = 131{,}1 - 0 = 131{,}1$ MPa.
- [4] Von Mises en $\sigma_x$, $\sigma_y$, $\tau_{xy}$ : on calcule chaque terme, $120^2 = 14\,400$ ; $50^2 = 2\,500$ ; $120 \times 50 = 6\,000$ ; $3 \times 30^2 = 2\,700$.
- [2] On assemble :

  $$\sigma_{\text{éq,VM}} = \sqrt{14\,400 + 2\,500 - 6\,000 + 2\,700} = \sqrt{13\,600} \approx 116{,}6 \text{ MPa}$$

- [4] Contrôle par les contraintes principales : $\sigma_I^2 - \sigma_I\sigma_{II} + \sigma_{II}^2 = (\sigma_I + \sigma_{II})^2 - 3\,\sigma_I\sigma_{II} = 170^2 - 3 \times (85^2 - 2\,125) = 28\,900 - 15\,300 = 13\,600$ ✓.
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
SIGMA_Z = 0.0    # MPa, surface libre
RPE = 235 / 2    # MPa, s = 2

center = (SIGMA_X + SIGMA_Y) / 2
radius = math.hypot((SIGMA_X - SIGMA_Y) / 2, TAU_XY)
sigma_i = center + radius
sigma_ii = center - radius
sigma_1, sigma_2, sigma_3 = sorted([sigma_i, sigma_ii, SIGMA_Z], reverse=True)
sigma_eq_tresca = sigma_1 - sigma_3
sigma_eq_mises = math.sqrt(SIGMA_X**2 + SIGMA_Y**2 - SIGMA_X * SIGMA_Y
                           + 3 * TAU_XY**2)
print(f"sigma1 = {sigma_1:.1f} ; sigma2 = {sigma_2:.1f} ;"
      f" sigma3 = {sigma_3:.1f} MPa")
criteria = (("Tresca", sigma_eq_tresca), ("von Mises", sigma_eq_mises))
for name, value in criteria:
    verdict = "accepté" if value <= RPE else "refusé"
    print(f"{name} : {value:.1f} MPa, {verdict}")
print(f"écart faux sigma_I - sigma_II = {sigma_i - sigma_ii:.1f} MPa")
```

![Exercice 2, plan (σI ; σII) en MPa, même échelle, critères tracés pour Rpe = 117,5 MPa : le point B (131,1 ; 38,9) est hors de l'hexagone de Tresca (σéq = 131,1 MPa) mais dans l'ellipse de von Mises (σéq = 116,6 MPa) ; l'écart σ1 − σ2 = 92,2 MPa n'est pas la contrainte de Tresca, car σ3 = 0](img/cri-graphe-ex2.svg)

**Sur le graphe.**

- **Point B.** $(131{,}1 \,;\, 38{,}9)$, dans le quart où les deux contraintes sont positives.
- **Hexagone bleu.** Dans ce quart, son bord est vertical, $\sigma_I = 117{,}5$ MPa : B est à droite, donc refusé.
- **Ellipse violette.** Elle déborde l'hexagone dans ce quart : B est juste dedans, accepté.
- **Interprétation.** Les deux critères divergent ici, et l'erreur $\sigma_I - \sigma_{II} = 92{,}2$ MPa aurait accepté B même selon Tresca.

## Exercice 3 — L'arbre du treuil et le poteau de la potence (exercice pivot : choisir un diamètre par deux critères)

**Énoncé.** On reprend l'arbre plein du tambour du treuil : acier S235, $s = 3$, $R_{pe} \approx 78{,}3$ MPa ; paliers distants de $\ell = 300$ mm, tambour de rayon $r = 100$ mm au milieu, $F = 4\,905$ N, donc $M_f = 367\,875$ N·mm et $M_t = 490\,500$ N·mm.

Puis on revient au pied du poteau de la potence, le tube carré 150 × 150 × 8 (NF EN 10210) retenu dans le cours de [flexion composée et flexion déviée](flexion-traction-deviee.md) : $S = 44{,}8$ cm² et $I_{Gy} = I_{Gz} = 1\,490$ cm⁴ (catalogue Tata Steel).

![Exercice pivot : 1. la potence d'atelier, poteau de 3 m et bras de 2 m, palan à treuil qui lève F = 4 905 N ; 2. l'arbre du tambour du treuil, deux paliers distants de 300 mm, tambour de rayon 100 mm au milieu ; 3. la section du poteau, tube carré 150 × 150 × 8 (EN 10210), S = 4 480 mm² et IGz = 1 490 cm⁴ (catalogue) ; Wel = IGz/75 ≈ 198 667 mm³, calculé (le catalogue arrondit à 199 cm³)](img/cri-montage.svg)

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
- [2] On obtient la forme du moment idéal de Tresca :

  $$\sigma_{\text{éq,T}}(d) = \frac{32}{\pi d^3}\sqrt{M_f^2 + M_t^2}$$

- [3] Pour von Mises, $3\,\tau^2 = 0{,}75 \times (32\,M_t/(\pi d^3))^2$, car $3 \times 16^2 = 768 = 0{,}75 \times 32^2$ :

  $$\sigma_{\text{éq,VM}}(d) = \frac{32}{\pi d^3}\sqrt{M_f^2 + 0{,}75\,M_t^2}$$

- [4] Application numérique : $M_f = 0{,}75\,M_t$, donc $\sqrt{M_f^2 + M_t^2} = 1{,}25\,M_t = 613\,125$ N·mm et $\sqrt{M_f^2 + 0{,}75\,M_t^2} = M_t\sqrt{1{,}3125} \approx 561\,938$ N·mm.
- [3] La fonction $d \mapsto 32\,M_i/(\pi d^3)$ est décroissante ; la condition $32\,M_i/(\pi d^3) \leq R_{pe}$ s'isole en multipliant par $d^3$ puis en divisant par $R_{pe}$, positifs :

  $$d \geq \sqrt[3]{\frac{32\,M_i}{\pi\,R_{pe}}}$$

- [4] Tresca : $32 \times 613\,125 / (\pi \times 78{,}33) \approx 79\,726$ mm³, racine cubique 43,04 mm. Von Mises : $32 \times 561\,938 / (\pi \times 78{,}33) \approx 73\,071$ mm³, racine cubique 41,81 mm.
- [4] Pour $d = 45$ mm : $\sigma_{\text{éq}} = 32\,M_i/(\pi d^3)$, avec $\pi \times 45^3 \approx 286\,278$ mm³, donne $\sigma_{\text{éq,T}} \approx 68{,}5$ MPa et $\sigma_{\text{éq,VM}} \approx 62{,}8$ MPa ($\sigma = 41{,}1$ MPa, $\tau = 27{,}4$ MPa).
- [1] Résultat :

  $$d_{\text{T}} \geq 43{,}0 \text{ mm} \qquad d_{\text{VM}} \geq 41{,}8 \text{ mm}$$

::::

On passe au poteau, avec les valeurs du catalogue.

:::: calcul Contrainte maximale au pied du poteau
- [3] Module de flexion du tube, avec la demi-largeur $v = 150/2 = 75$ mm :

  $$W_{el} = \frac{I_{Gz}}{v} = \frac{1\,490 \times 10^4}{75} \approx 198\,667 \text{ mm}^3$$

- [4] Le catalogue arrondit à $W_{el} = 199$ cm³ : on garde la valeur calculée, 198,7 cm³, pour rester cohérent avec $I_{Gz}$.
- [3] La contrainte normale est une fonction affine de $y$, $\sigma(y) = N/S - M_{fz}\,y/I_{Gz}$ ; elle est extrême sur une fibre $y = \pm v$.
- [4] Sur la fibre côté bras, la compression $N/S < 0$ et la flexion ont le même signe : leurs valeurs absolues s'ajoutent.

  $$\sigma = \frac{N}{S} - \frac{|M_{fz}|}{W_{el}}$$

- [2] Application numérique :

  $$\sigma = \frac{-4\,905}{4\,480} - \frac{9{,}81 \times 10^6}{198\,667} \approx -1{,}09 - 49{,}38$$

- [4] Au pied, l'effort tranchant est nul ($T_y = 0$ : la charge est verticale) et le bras ne tord pas le poteau ($M_t = 0$) : il n'y a pas de $\tau$.
- [3] Avec $\tau = 0$, les deux formules en $\sigma$ et $\tau$ donnent la même valeur :

  $$\sqrt{\sigma^2 + 4 \times 0^2} = \sqrt{\sigma^2 + 3 \times 0^2} = |\sigma|$$

- [1] Résultat :

  $$\sigma \approx -50{,}5 \text{ MPa} \qquad \sigma_{\text{éq,T}} = \sigma_{\text{éq,VM}} \approx 50{,}5 \text{ MPa}$$

::::

Quand le bras tourne, le cours de [flexion déviée](flexion-traction-deviee.md) trouve au plus 70,9 MPa, au coin le plus comprimé. Ce coin ne porte, lui aussi, qu'une contrainte normale : les deux critères redonnent $|\sigma| = 70{,}9$ MPa, sous 78,3 MPa.

**Conclusion.** L'arbre doit faire au moins 43,0 mm selon Tresca et 41,8 mm selon von Mises ; on choisit $d = 45$ mm (68,5 MPa et 62,8 MPa, sous 78,3 MPa). Au pied du poteau en tube 150 × 150 × 8, l'état est uniaxial et les deux critères donnent la même contrainte équivalente, 50,5 MPa, sous 78,3 MPa.

:::

```python run
import math

MASS = 500.0                # kg, charge du palan
GRAVITY = 9.81              # m/s²
SPAN = 300.0                # mm
DRUM_RADIUS = 100.0         # mm
RPE = 235 / 3               # MPa, S235 avec s = 3
VON_MISES_FACTOR = 0.75     # Mi = √(Mf² + 0,75 Mt²)
CHOSEN_DIAMETER = 45        # mm, diamètre usuel retenu
ARM = 2000.0                # mm
AREA = 4480.0               # mm², tube 150 x 150 x 8 (Tata Steel)
INERTIA = 1490e4            # mm⁴
V_MAX = 75.0                # mm

force = MASS * GRAVITY      # N
m_f = force * SPAN / 4
m_t = force * DRUM_RADIUS
mi_tresca = math.hypot(m_f, m_t)
mi_mises = math.sqrt(m_f**2 + VON_MISES_FACTOR * m_t**2)
for name, m_i in (("Tresca", mi_tresca), ("von Mises", mi_mises)):
    d_min = (32 * m_i / (math.pi * RPE)) ** (1 / 3)
    sigma_eq = 32 * m_i / (math.pi * CHOSEN_DIAMETER**3)
    print(f"{name} : Mi = {m_i / 1000:.1f} N·m, d mini = {d_min:.1f} mm,"
          f" sigma éq ({CHOSEN_DIAMETER} mm) = {sigma_eq:.1f} MPa")

w_el = INERTIA / V_MAX
normal_stress = -force / AREA
bending_stress = force * ARM / w_el
sigma = normal_stress - bending_stress
print(f"poteau : Wel = {w_el:.0f} mm³, N/S = {normal_stress:.2f} MPa")
print(f"poteau : sigma = {sigma:.1f} MPa, sigma éq = {abs(sigma):.1f} MPa")
sigma_max_diagonal = abs(normal_stress) + bending_stress * math.sqrt(2)
print(f"poteau, bras à 45° : |sigma| max = {sigma_max_diagonal:.1f} MPa")
```

![Exercice pivot : 1. graphes exacts de σéq en fonction de d (35 à 60 mm) pour l'arbre du treuil, Tresca (bleu) et von Mises (violet) ; ils coupent Rpe = 78,3 MPa en d = 43,0 mm et d = 41,8 mm ; pour d = 45 mm, 68,5 et 62,8 MPa ; 2. plan (σI ; σII) pour Rpe = 78,3 MPa : le point du poteau (−50,5 ; 0) est sur l'axe σI, que l'hexagone et l'ellipse coupent au même point, −78,3 ; le point de l'arbre de 45 mm (54,8 ; −13,7) est dans les deux domaines](img/cri-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** Les deux courbes décroissent comme $1/d^3$ ; la bleue (Tresca) reste au-dessus et coupe $R_{pe}$ plus tard, en 43,0 mm contre 41,8 mm.
- **Points orange.** À 45 mm, 68,5 et 62,8 MPa : les deux critères acceptent l'arbre.
- **Panneau 2.** Le point du poteau, $(-50{,}5 \,;\, 0)$, est sur l'axe $\sigma_I$, que l'hexagone et l'ellipse coupent au même point, $-78{,}3$ ; le point de l'arbre de 45 mm, $(54{,}8 \,;\, -13{,}7)$, est dans les deux domaines.
- **Interprétation.** Le critère ne change le diamètre que de 3 % ici ; il ne change rien quand l'état est uniaxial.

**Décision : on retient un arbre plein de 45 mm, accepté par les deux critères (Tresca, le plus prudent, demande 43,0 mm) ; la rigidité en torsion, vue au fil 1, peut encore imposer plus.**

**Le poteau en tube 150 × 150 × 8 tient à 50,5 MPa, et à 70,9 MPa au plus quand le bras tourne : son état reste uniaxial. Son flambement se vérifie au fil 4.**

# Ce qu'il faut retenir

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
| Trouver les contraintes principales d'un état plan | $\sigma_{I,II} = (\sigma_x + \sigma_y)/2 \pm \sqrt{((\sigma_x - \sigma_y)/2)^2 + \tau_{xy}^2}$, puis ranger avec 0 | Les formules, exercice 2 |
| Vérifier par Tresca | $\sigma_1 - \sigma_3 \leq R_{pe}$ | Exercice 2 |
| Vérifier par von Mises | $\sqrt{\sigma_x^2 + \sigma_y^2 - \sigma_x\sigma_y + 3\tau_{xy}^2} \leq R_{pe}$ | Exercice 2 |
| Vérifier un point d'arbre ou de poutre | $\sqrt{\sigma^2 + 4\tau^2}$ ou $\sqrt{\sigma^2 + 3\tau^2} \leq R_{pe}$ | Exemple travaillé |
| Dimensionner un arbre fléchi et tordu | $d \geq \sqrt[3]{32\,M_i / (\pi R_{pe})}$, $M_i$ de Tresca ou de von Mises | Exercice 3 |
| Trouver la limite en cisaillement | $R_{eg} = R_e/2$ ou $R_e/\sqrt{3}$ | Exercice 1 |
| Vérifier une section de charpente | Eurocode 3, $\sqrt{\sigma_{x,Ed}^2 + 3\tau_{Ed}^2} \leq f_y/\gamma_{M0}$ | Les formules |
| Traiter un matériau fragile | Rankine $\sigma_1 \leq R_t$ ; Mohr-Coulomb | Approfondissement |

# Ressources et liens

- [YouTube — critères de Tresca et de von Mises, cours de RDM](https://www.youtube.com/results?search_query=crit%C3%A8re+tresca+von+mises+rdm+cours)
- [YouTube — contrainte équivalente de von Mises, explication](https://www.youtube.com/results?search_query=contrainte+%C3%A9quivalente+von+mises+explication)
- [YouTube — arbre en flexion et torsion, moment idéal](https://www.youtube.com/results?search_query=arbre+flexion+torsion+moment+id%C3%A9al+tresca)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
