---
id: Timmy-RDM-BAS-TCOM-001
titre: Traction et compression : dimensionner une pièce tendue
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, R2.02, traction, compression, contrainte normale, allongement, condition de résistance, raideur]
metiers: [Conception mécanique et calcul, Outillage]
ordre: 4
resume: Une tige de suspension, un tirant ou une cale travaillent dans leur axe : on les tire ou on les pousse. Ce cours calcule la contrainte σ = N/S dans la matière et l'allongement ΔL = N L/(E S). Il montre ensuite comment choisir une section assez solide et assez raide, et comment traiter plusieurs barres, le poids propre ou une dilatation empêchée.
---

> **Fil rouge 1 (bases de la résistance des matériaux, RDM)** · **Vient de** : [torseur de cohésion](torseur-cohesion.md), [contrainte, déformation et essai de traction](contrainte-deformation-essai-traction.md) · outils mathématiques : [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) (isoler $S$ ou $d$), [trigonométrie dans le triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) (tirant incliné) · **Sert à** : [cisaillement](cisaillement.md), [treillis plans](../fil-4-stabilite-energie/treillis-plans.md), [flambement](../fil-4-stabilite-energie/flambement.md), [flexion et traction](../fil-3-composees/flexion-traction-deviee.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures », point « Dimensionner à l'effort normal (traction/compression) » ; mots clés « Traction » et « loi de Hooke » ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

**À la fin de ce cours, vous saurez :**

- calculer la contrainte et l'allongement d'une barre tendue ou comprimée (exercices 1 et 2) ;
- choisir une section, pour la résistance puis pour la rigidité (exercices 3 et 6) ;
- tenir compte du poids propre d'une longue tige (exercice 4) ;
- partager une charge entre deux barres en parallèle (exercice 5) ;
- régler un jeu pour limiter une dilatation empêchée (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une pièce tirée ou poussée dans son axe

Au bout de la flèche de la potence d'atelier, une tige d'acier porte le palan et sa charge de 500 kg. Cette tige est tirée vers le bas par la charge et vers le haut par la flèche : les deux forces sont sur son axe.

On néglige le poids du palan et celui de la tige : la charge vaut $F = 500 \times 9{,}81 = 4\,905$ N.

On coupe la tige par la pensée et on écrit le [torseur de cohésion](torseur-cohesion.md) en $G$. Il ne reste qu'une composante : l'**effort normal** $N$, porté par $\vec{x}$. Les efforts tranchants ($T_y$, $T_z$), le moment de torsion ($M_t$) et les moments de flexion ($M_{fy}$, $M_{fz}$) sont nuls.

On dit alors que la pièce est sollicitée en **traction** si $N > 0$ (elle s'allonge) et en **compression** si $N < 0$ (elle se raccourcit).

::: facile
La tige est tirée dans son axe.
On la coupe par la pensée.
Il ne reste qu'une force intérieure : l'**effort normal** N.
N > 0 : la pièce est tendue (**traction**).
N < 0 : la pièce est écrasée (**compression**).
:::

## La contrainte est la même partout dans la section

L'effort normal $N$ se répartit sur toute la section droite, d'aire $S$. Chaque millimètre carré en porte la même part : c'est la **contrainte normale** $\sigma$, en MPa (N/mm²).

Cette répartition uniforme n'est vraie que **loin des points d'application des charges**. Près d'une chape, d'un filetage ou d'un trou, la contrainte se concentre. C'est le **principe de Saint-Venant**, vu avec les [hypothèses du modèle poutre](hypotheses-modele-poutre.md). Cet effet local disparaît à une distance voisine de la plus grande dimension de la section.

::: facile
L'effort N se partage sur toute la section.
Chaque mm² porte la même part.
Cette part s'appelle la **contrainte** σ.
Elle se mesure en MPa, c'est-à-dire en N/mm².
Près des charges, c'est moins régulier.
:::

## La barre s'allonge comme un ressort

Dans le domaine élastique, l'[essai de traction](contrainte-deformation-essai-traction.md) a montré que la contrainte est proportionnelle à la déformation : c'est la **loi de Hooke**, $\sigma = E\,\varepsilon$.

Une barre tendue s'allonge donc d'une longueur proportionnelle à l'effort, comme un ressort. Sa **raideur** dépend du matériau ($E$), de la section ($S$) et de la longueur ($L$).

::: facile
La barre s'allonge un peu sous l'effort.
Effort 2 fois plus grand : allongement 2 fois plus grand.
La barre se comporte comme un **ressort**.
Une barre épaisse et courte est raide.
:::

## Dimensionner : assez solide et assez raide

Dimensionner une pièce tendue, c'est choisir sa section. Deux conditions la fixent :

- la **condition de résistance** : la contrainte reste sous la **résistance pratique** $R_{pe} = R_e / s$ ;
- la **condition de rigidité** : l'allongement reste sous une valeur admise par le fonctionnement.

On garde la plus grande des deux sections minimales, puis on prend la dimension du commerce **au-dessus**.

```mermaid
flowchart TB
    A["Charges sur<br/>l'axe de la pièce"] --> B["Torseur de cohésion<br/>réduit à N"]
    B --> C["Contrainte<br/>σ = N / S"]
    B --> D["Allongement<br/>ΔL = N L / (E S)"]
    C --> E["Résistance :<br/>|σ| ≤ Rpe"]
    D --> F["Rigidité :<br/>|ΔL| ≤ ΔL lim"]
    E --> G["Section<br/>minimale"]
    F --> G
```

> **À retenir** : en traction ou en compression, tout part de l'effort normal $N$. On en tire la contrainte $\sigma = N/S$, qu'on compare à $R_{pe}$, et l'allongement $\Delta L = NL/(ES)$, qu'on compare à la valeur admise.

::: facile
On choisit la section de la pièce.
Rpe est la contrainte permise, avec une marge.
La contrainte doit rester sous Rpe.
L'allongement doit rester petit.
Chaque règle donne une section.
On prend la plus grande des 2.
:::

# Les formules

## La contrainte normale

Loin des charges, la contrainte est uniforme dans la section :

$$\sigma = \frac{N}{S}$$

- $N$ est l'effort normal, en N, positif en traction ;
- $S$ est l'aire de la section droite, en mm² ;
- $\sigma$ est la contrainte normale, en MPa, car 1 MPa = 1 N/mm².

**Ce que cela représente.**

- **Données.** La tige du palan, de diamètre $d = 10$ mm, transmet $N = F = 4\,905$ N.
- **Méthode.** Aire de la section, puis contrainte :

  $$S = \frac{\pi d^2}{4} = \frac{\pi \times 10^2}{4} \approx 78{,}54 \text{ mm}^2$$

- **Résultat.** $\sigma = N/S = 4\,905 / 78{,}54 \approx 62{,}5$ MPa.
- **Interprétation.** Chaque millimètre carré de la tige porte environ 62,5 N, sauf près des extrémités.

![Une tige de 400 mm, de section 78,54 mm² (d = 10 mm), tirée par deux forces de 4 905 N ; zones perturbées près des extrémités ; sur la partie I isolée, la contrainte est uniforme, σ = N / S = 62,5 MPa](img/tra-barre.svg)

::: demonstration De l'effort normal à la contrainte

**Données.** Une section droite d'aire $S$, loin des charges, transmet l'effort normal $N$. D'après l'hypothèse des sections planes, toutes les fibres s'allongent de la même quantité : la contrainte $\sigma$ est la même en tout point.

**On cherche.** La contrainte $\sigma$ en fonction de $N$ et de $S$.

**Raisonnement.** Démonstration directe : l'effort normal est la somme des petites forces portées par chaque morceau de la section.

:::: calcul De la somme des petites forces à σ = N / S
- [3] Un petit morceau d'aire $\mathrm{d}S$ porte la force $\sigma\,\mathrm{d}S$. On additionne sur toute la section :

  $$N = \int_S \sigma\,\mathrm{d}S$$

- [4] La contrainte est la même partout, elle sort de l'intégrale. Il reste l'aire de la section :

  $$N = \sigma \int_S \mathrm{d}S = \sigma\,S$$

- [1] On divise par $S$, qui est positif :

  $$\sigma = \frac{N}{S}$$

::::

**Conclusion.** La contrainte normale vaut $N/S$, en MPa si $N$ est en N et $S$ en mm².

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relations contraintes – effort normal »](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

## La loi de Hooke et l'allongement

La déformation est l'allongement relatif, et la loi de Hooke la relie à la contrainte :

$$\varepsilon = \frac{\Delta L}{L} \qquad \sigma = E\,\varepsilon$$

On en déduit l'allongement d'une barre de section constante, de longueur $L$, soumise à un effort normal constant :

$$\Delta L = \frac{N L}{E S}$$

::: demonstration L'allongement d'une barre

**Données.** Une barre de longueur $L$, de section constante $S$, en matériau de module d'Young $E$, soumise à un effort normal constant $N$, dans le domaine élastique.

**On cherche.** L'allongement $\Delta L$ en fonction de $N$, $L$, $E$ et $S$.

**Raisonnement.** Démonstration directe : on écrit la contrainte, puis la loi de Hooke, puis la définition de la déformation.

**Étape 1, la contrainte.** Loin des charges, la contrainte est uniforme :

$$\sigma = \frac{N}{S}$$

**Étape 2, la loi de Hooke et la définition de la déformation.**

:::: calcul De σ = E ε à l'allongement
- [3] Dans le domaine élastique, la loi de Hooke s'écrit $\sigma = E\,\varepsilon$.
- [4] On divise les deux membres par $E$, qui est non nul :

  $$\varepsilon = \frac{\sigma}{E}$$

- [3] On remplace $\sigma$ par l'expression de l'étape 1 :

  $$\varepsilon = \frac{N}{E S}$$

- [3] Par définition, la déformation est l'allongement relatif : $\varepsilon = \Delta L / L$.
- [4] On multiplie les deux membres par $L$, qui est positif :

  $$\Delta L = \varepsilon\,L$$

- [1] On remplace $\varepsilon$ par son expression :

  $$\Delta L = \frac{N L}{E S}$$

::::

**Conclusion.** Une barre de section constante, sous un effort normal constant, s'allonge de $\Delta L = NL/(ES)$. Le résultat est en mm avec $N$ en N, $L$ en mm, $E$ en MPa et $S$ en mm².

**Source.** [F. Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Allongement de la poutre », relations (5) à (7)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

**Ce que cela représente.**

- **Données.** Tige du palan : $N = 4\,905$ N, $L = 400$ mm, $E = 210\,000$ MPa, $S = 78{,}54$ mm².
- **Méthode.** On applique la formule, toutes les longueurs en mm :

  $$\Delta L = \frac{N L}{E S} = \frac{4\,905 \times 400}{210\,000 \times 78{,}54} \approx 0{,}119 \text{ mm}$$

- **Résultat.** $\Delta L \approx 0{,}119$ mm, soit $\varepsilon = \Delta L / L \approx 0{,}000\,30$.
- **Interprétation.** L'allongement est invisible à l'œil : 0,03 % de la longueur. La formule s'applique à toute la tige : on néglige l'effet local des deux bouts.

## La raideur : la barre est un ressort

L'allongement est proportionnel à l'effort : $N = k\,\Delta L$, avec la **raideur**

$$k = \frac{E S}{L}$$

Elle se donne en N/mm, avec $E$ en MPa, $S$ en mm² et $L$ en mm.

::: demonstration La raideur d'une barre

**Données.** Une barre de section constante $S$, de longueur $L$ et de module $E$, dans le domaine élastique. On connaît $\Delta L = N L / (E S)$.

**On cherche.** Le coefficient $k$ tel que $N = k\,\Delta L$.

**Raisonnement.** Démonstration directe : on isole $N$ dans la formule de l'allongement.

:::: calcul Isoler N
- [3] On part de l'allongement :

  $$\Delta L = \frac{N L}{E S}$$

- [4] On multiplie les deux membres par $E S$, puis on divise par $L$ ; ces grandeurs sont positives :

  $$N = \frac{E S}{L}\,\Delta L$$

- [1] On reconnaît la forme $N = k\,\Delta L$ :

  $$k = \frac{E S}{L}$$

::::

**Conclusion.** La barre suit la loi d'un ressort, avec $k = E S / L$ en N/mm.

**Source.** [F. Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Allongement de la poutre », relation (7), réécrite ici sous la forme d'un ressort](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

**Ce que cela représente.**

- **Données.** Tige du palan : $E = 210\,000$ MPa, $S \approx 78{,}5398$ mm², $L = 400$ mm. On garde ici 4 décimales pour $S$, car $E$ est très grand.
- **Méthode.** On applique la formule, en N/mm :

  $$k = \frac{E S}{L} = \frac{210\,000 \times 78{,}5398}{400} \approx 41\,233 \text{ N/mm}$$

- **Résultat.** $k \approx 41\,233$ N/mm : il faut environ 41 kN pour allonger la tige de 1 mm.
- **Interprétation.** Doubler la longueur divise la raideur par 2 ; doubler la section la multiplie par 2.

![La force F en fonction de l'allongement ΔL de la tige (acier, d = 10 mm, L = 400 mm) : une droite de pente k ≈ 41 233 N/mm ; 4 905 N pour 0,119 mm ; à la limite pratique Rpe × S = 6 152 N, 0,149 mm](img/tra-ressort.svg)

## La condition de résistance et le dimensionnement

La contrainte, en valeur absolue, ne doit pas dépasser la résistance pratique :

$$|\sigma| = \frac{|N|}{S} \leq R_{pe} = \frac{R_e}{s}$$

On en tire la section minimale :

$$S \geq S_{\min} = \frac{|N|}{R_{pe}}$$

- $R_e$ est la limite d'élasticité du matériau, en MPa ;
- $s$ est le **coefficient de sécurité**, un nombre sans unité, plus grand que 1. Il vient du cahier des charges ou de la norme de l'appareil : ici, il est toujours donné ;
- $S$ est la section **la plus faible** de la pièce, trous et filetages déduits.

::: demonstration La section minimale

**Données.** Une pièce transmet l'effort normal $N$. Sa résistance pratique vaut $R_{pe} = R_e / s$, positive.

**On cherche.** Les sections $S$ qui respectent la condition de résistance.

**Raisonnement.** Démonstration directe : on isole $S$ dans l'inégalité.

:::: calcul Isoler S dans la condition de résistance
- [3] On part de la condition de résistance :

  $$\frac{|N|}{S} \leq R_{pe}$$

- [4] On multiplie les deux membres par $S$, qui est positif : le sens de l'inégalité ne change pas.

  $$|N| \leq R_{pe}\,S$$

- [4] On divise les deux membres par $R_{pe}$, qui est positif : le sens ne change pas.
- [1] Résultat :

  $$S \geq S_{\min} = \frac{|N|}{R_{pe}}$$

::::

**Conclusion.** La section doit valoir au moins $|N| / R_{pe}$, en mm² si $N$ est en N et $R_{pe}$ en MPa.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Critère de dimensionnement »](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour le critère de résistance.

:::

**Ce que cela représente.**

- **Données.** Acier S235 : $R_e = 235$ MPa. Le cahier des charges impose $s = 3$. Effort $N = 4\,905$ N.
- **Méthode.** Résistance pratique, puis section minimale :

  $$R_{pe} = \frac{R_e}{s} = \frac{235}{3} \approx 78{,}33 \text{ MPa} \qquad S_{\min} = \frac{|N|}{R_{pe}} = \frac{4\,905}{78{,}33} \approx 62{,}62 \text{ mm}^2$$

- **Résultat.** La tige doit avoir au moins $S_{\min} \approx 62{,}62$ mm² de section.
- **Interprétation.** Le coefficient $s = 3$ garde une marge pour ce que le calcul ignore : chocs, défauts du matériau, écarts du modèle.

## La condition de rigidité

Quand le fonctionnement impose une variation de longueur maximale $\Delta L_{\lim}$ :

$$|\Delta L| = \frac{|N|\,L}{E S} \leq \Delta L_{\lim}$$

On isole $S$ comme pour la résistance :

$$S \geq \frac{|N|\,L}{E\,\Delta L_{\lim}}$$

::: demonstration La section qui limite l'allongement

**Données.** Une barre de longueur $L$, de section constante $S$ et de module $E$ transmet $N$. On admet au plus $\Delta L_{\lim}$, positif.

**On cherche.** Les sections $S$ qui respectent la condition de rigidité.

**Raisonnement.** Démonstration directe : on isole $S$ dans l'inégalité.

:::: calcul Isoler S dans la condition de rigidité
- [3] On part de la condition de rigidité :

  $$\frac{|N|\,L}{E S} \leq \Delta L_{\lim}$$

- [4] On multiplie les deux membres par $S$, qui est positif : le sens de l'inégalité ne change pas.

  $$\frac{|N|\,L}{E} \leq S\,\Delta L_{\lim}$$

- [4] On divise les deux membres par $\Delta L_{\lim}$, qui est positif : le sens ne change pas.
- [1] Résultat :

  $$S \geq \frac{|N|\,L}{E\,\Delta L_{\lim}}$$

::::

**Conclusion.** Cette section minimale est en mm², avec $N$ en N, $L$ et $\Delta L_{\lim}$ en mm et $E$ en MPa.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Critère de dimensionnement »](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour le critère de rigidité.

:::

**Ce que cela représente.**

- **Données.** On admet $\Delta L_{\lim} = 0{,}2$ mm pour la tige : $N = 4\,905$ N, $L = 400$ mm, $E = 210\,000$ MPa.
- **Méthode.** On applique la formule :

  $$\frac{|N|\,L}{E\,\Delta L_{\lim}} = \frac{4\,905 \times 400}{210\,000 \times 0{,}2} \approx 46{,}71 \text{ mm}^2$$

- **Résultat.** La rigidité demande environ 46,71 mm², la résistance 62,62 mm² : on retient la plus grande, $S \geq 62{,}62$ mm².
- **Interprétation.** Ici, la résistance décide. La section de rigidité croît avec $L$ : pour une tige plus longue et le même $\Delta L_{\lim}$, c'est la rigidité qui déciderait.

## Les barres en série

Une barre faite de tronçons de sections, de longueurs ou de matériaux différents s'allonge de la somme des allongements des tronçons :

$$\Delta L = \sum_i \frac{N_i L_i}{E_i S_i}$$

L'indice $i$ numérote les tronçons. Dans chacun, $N_i$, $E_i$ et $S_i$ sont constants.

::: demonstration L'allongement d'une barre à plusieurs tronçons

**Données.** Une barre droite est faite de tronçons mis bout à bout. Le tronçon $i$ a la longueur $L_i$, la section $S_i$, le module $E_i$ et l'effort normal $N_i$.

**On cherche.** L'allongement total $\Delta L$.

**Raisonnement.** Démonstration directe : la longueur totale est la somme des longueurs des tronçons.

:::: calcul Additionner les allongements
- [3] Sous la charge, le tronçon $i$ prend la longueur $L_i + \Delta L_i$. La longueur totale devient :

  $$\sum_i (L_i + \Delta L_i) = \sum_i L_i + \sum_i \Delta L_i$$

- [4] On retranche la longueur de départ, qui est la somme des $L_i$ :

  $$\Delta L = \sum_i \Delta L_i$$

- [1] On remplace chaque $\Delta L_i$ par la formule d'une barre de section constante :

  $$\Delta L = \sum_i \frac{N_i L_i}{E_i S_i}$$

::::

**Conclusion.** Les allongements s'additionnent, avec leur signe, en mm.

**Source.** [F. Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Allongement de la poutre », relation (6), dont cette somme est le cas par tronçons](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

**Ce que cela représente.**

- **Données.** Une tige de 400 mm : 300 mm de diamètre 10 mm ($S_1 = 78{,}54$ mm²), puis 100 mm de diamètre 12 mm ($S_2 = 113{,}1$ mm²), sous $N = 4\,905$ N.
- **Méthode.** On additionne les deux tronçons :

  $$\Delta L = \frac{N L_1}{E S_1} + \frac{N L_2}{E S_2} = \frac{4\,905 \times 300}{210\,000 \times 78{,}54} + \frac{4\,905 \times 100}{210\,000 \times 113{,}1} \approx 0{,}089 + 0{,}021$$

- **Résultat.** $\Delta L \approx 0{,}110$ mm ; la contrainte maximale est dans le tronçon le plus fin.
- **Interprétation.** Ici, rien ne charge la tige entre ses bouts : les deux tronçons portent le même effort, comme des ressorts en série. Une charge intermédiaire changerait $N$ d'un tronçon à l'autre (exercice 2).

## La compression

Pour une pièce **courte**, les mêmes formules s'appliquent avec $N < 0$ :

$$\sigma = \frac{N}{S} < 0 \qquad \Delta L = \frac{N L}{E S} < 0$$

La contrainte est négative et la pièce se raccourcit. La condition de résistance porte sur $|\sigma|$.

Une pièce **élancée** (longue et fine) peut céder pour une contrainte bien plus faible : elle fléchit brusquement sur le côté. C'est le [flambement](../fil-4-stabilite-energie/flambement.md). Le cours de F. Golay, cité ci-dessous, le vérifie dès que la longueur dépasse environ 8 fois la plus grande dimension de la section.

::: demonstration Le signe en compression

**Données.** Une pièce courte, de section constante $S$, de longueur $L$ et de module $E$, est poussée à ses deux bouts : $N < 0$. Elle reste droite et élastique.

**On cherche.** Les signes de $\sigma$ et de $\Delta L$.

**Raisonnement.** Démonstration directe : les deux formules ont été établies sans supposer le signe de $N$.

**Étape 1, la contrainte.** On divise $N$, négatif, par $S$, positif : $\sigma = N/S$ est négative.

**Étape 2, la longueur.** On multiplie $N$ par $L/(ES)$, positif : $\Delta L = N L/(ES)$ est négatif.

**Conclusion.** La matière est comprimée et la pièce se raccourcit de $|N| L / (E S)$, en mm.

**Source.** [F. Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Traction ou compression », p. 36-37, pour les formules et le seuil de 8](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

**Ce que cela représente.**

- **Données.** Une cale cylindrique en S235, de diamètre 30 mm et de hauteur 50 mm, porte 20 kN : $N = -20\,000$ N, $S = \pi \times 30^2 / 4 \approx 706{,}9$ mm², $R_{pe} \approx 78{,}3$ MPa ($s = 3$).
- **Méthode.** On applique les mêmes formules avec le signe de $N$ :

  $$\sigma = \frac{N}{S} = \frac{-20\,000}{706{,}9} \approx -28{,}3 \text{ MPa} \qquad \Delta L = \frac{N L}{E S} = \frac{-20\,000 \times 50}{210\,000 \times 706{,}9} \approx -0{,}0067 \text{ mm}$$

- **Résultat.** $|\sigma| \approx 28{,}3$ MPa $\leq 78{,}3$ MPa : la cale tient, et se raccourcit de 0,0067 mm.
- **Interprétation.** La hauteur ne fait que 1,7 fois le diamètre : le flambement n'est pas à craindre. Mais les deux bouts sont proches : la contrainte est une valeur moyenne, moins régulière que dans une longue tige.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $N$ | effort normal (N), positif en traction | 4 905 N dans la tige du palan |
| $S$ | aire de la section droite (mm²) | 78,54 mm² pour un rond de 10 mm |
| $\sigma = N/S$ | contrainte normale (MPa) | 62,5 MPa dans la tige |
| $E$ | module d'Young (MPa) | 210 000 MPa pour l'acier |
| $\Delta L = NL/(ES)$ | allongement (mm) | 0,119 mm pour la tige de 400 mm |
| $k = ES/L$ | raideur (N/mm) | 41 233 N/mm pour la tige |
| $R_{pe} = R_e/s$ | résistance pratique (MPa) | 235 / 3 ≈ 78,3 MPa |
| $S_{\min} = \lvert N \rvert / R_{pe}$ | section minimale (mm²) | 62,62 mm² pour la tige |
| $\Delta L_{\lim}$ | variation de longueur admise (mm) | 0,2 mm pour la tige |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Torseur de cohésion"] --> T["Traction et<br/>compression"]
    B["Contrainte, déformation,<br/>essai de traction"] --> T
    T --> C["Cisaillement"]
    T --> D["Treillis et<br/>flambement (fil 4)"]
    T --> E["Flexion et<br/>traction (fil 3)"]
```

Ce cours est la **première sollicitation simple** du fil 1. Il utilise directement les deux cours qui le précèdent :

- le [torseur de cohésion](torseur-cohesion.md) donne l'effort normal $N$ dans chaque section ;
- l'[essai de traction](contrainte-deformation-essai-traction.md) donne $E$ pour l'allongement et $R_e$ pour la condition de résistance.

La même démarche (effort intérieur, contrainte, comparaison à une résistance pratique) sert ensuite au [cisaillement](cisaillement.md), avec $\tau$ à la place de $\sigma$.

Au fil 4, les barres d'un [treillis](../fil-4-stabilite-energie/treillis-plans.md) sont toutes en traction ou en compression. Les barres comprimées élancées se vérifient au [flambement](../fil-4-stabilite-energie/flambement.md). Au fil 3, on ajoute la contrainte de traction à celle de [flexion](../fil-3-composees/flexion-traction-deviee.md).

# Exemple travaillé

**La tige de suspension du palan est un rond plein en acier S235, de longueur 400 mm. Elle porte la charge maximale, $F = 4\,905$ N. Le cahier des charges impose un coefficient de sécurité $s = 3$. Choisir son diamètre, puis calculer sa contrainte et son allongement.**

![La potence d'atelier avec sa flèche de 2 m ; au bout, la tige de suspension porte le palan et la charge de 500 kg, F = 4 905 N ; à droite, la tige isolée de 400 mm, de diamètre d à choisir, tirée par F à chaque bout, N = 4 905 N](img/tra-palan.svg)

On néglige le poids de la tige et celui du palan. On étudie la partie courante de la tige ; ses attaches demandent une vérification à part.

**Étape 1, l'effort normal.** On isole la tige : elle est tirée par la charge vers le bas et retenue par la flèche vers le haut. On coupe en une section courante ; la partie basse porte la charge, donc $N = F = 4\,905$ N. Comme $N > 0$, la tige travaille en traction.

**Étape 2, la résistance pratique.** On divise la limite d'élasticité par $s = 3$ :

$$R_{pe} = \frac{R_e}{s} = \frac{235}{3} \approx 78{,}33 \text{ MPa}$$

**Étape 3, la section minimale.** La condition de résistance donne :

$$S_{\min} = \frac{N}{R_{pe}} = \frac{4\,905}{78{,}33} \approx 62{,}62 \text{ mm}^2$$

**Étape 4, le diamètre minimal.** Pour un rond plein, $S = \pi d^2 / 4$. On isole $d$ :

:::: calcul Diamètre minimal d'un rond plein
- [3] On écrit que l'aire du rond vaut la section minimale :

  $$\frac{\pi d_{\min}^2}{4} = S_{\min}$$

- [4] On multiplie les deux membres par 4, puis on divise par $\pi$ :

  $$d_{\min}^2 = \frac{4 S_{\min}}{\pi}$$

- [4] Un diamètre est positif : on prend la racine carrée positive.

  $$d_{\min} = \sqrt{\frac{4 S_{\min}}{\pi}}$$

- [1] Application numérique :

  $$d_{\min} = \sqrt{\frac{4 \times 62{,}62}{\pi}} \approx 8{,}93 \text{ mm}$$

::::

**Étape 5, le choix.** Un rond de 9 mm suffirait tout juste. On prend 10 mm, plus courant et avec un peu de marge : $d = 10$ mm, soit $S \approx 78{,}54$ mm².

**Étape 6, la vérification.** Contrainte réelle, puis allongement :

$$\sigma = \frac{N}{S} = \frac{4\,905}{78{,}54} \approx 62{,}5 \text{ MPa} \leq 78{,}3 \text{ MPa}$$

On applique la formule de l'allongement :

$$\Delta L = \frac{F L}{E S} = \frac{4\,905 \times 400}{210\,000 \times 78{,}54} \approx 0{,}119 \text{ mm}$$

Le programme reprend le calcul pour plusieurs diamètres. Changez la liste pour en essayer d'autres.

```python run
from math import pi

FORCE = 4905  # N
LENGTH = 400  # mm
YOUNG_MODULUS = 210000  # MPa
ALLOWED_STRESS = 235 / 3  # MPa

for diameter in (8, 9, 10, 12):  # mm
    area = pi * diameter**2 / 4
    stress = FORCE / area
    elongation = FORCE * LENGTH / (YOUNG_MODULUS * area)
    verdict = "convient" if stress <= ALLOWED_STRESS else "trop fin"
    line = f"d = {diameter} mm : σ = {stress:.1f} MPa, "
    line += f"ΔL = {elongation:.3f} mm, {verdict}"
    print(line.replace(".", ","))
```

![La contrainte σ = 4F / (π d²) en fonction du diamètre d, de 6 à 16 mm, pour F = 4 905 N ; la droite Rpe = 78,3 MPa coupe la courbe en d min ≈ 8,93 mm ; pour d = 10 mm, σ ≈ 62,5 MPa](img/tra-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** $\sigma = 4F/(\pi d^2)$ baisse vite quand $d$ augmente : la section croît comme $d^2$.
- **Droite rouge.** C'est $R_{pe} = 78{,}3$ MPa ; elle coupe la courbe en $d_{\min} \approx 8{,}93$ mm.
- **Zone rouge.** À gauche de $d_{\min}$, la tige est trop fine.
- **Point orange.** Avec $d = 10$ mm, $\sigma \approx 62{,}5$ MPa, sous la limite.
- **Interprétation.** Passer de 8,93 à 10 mm met la contrainte environ 20 % sous $R_{pe}$ : $(78{,}3 - 62{,}5)/78{,}3 \approx 0{,}20$.

# Pièges classiques

> **Piège classique** : mélanger les unités. Avec $N$ en N et $S$ en mm², $\sigma$ sort en MPa ; mais $L$ doit alors être en mm. Écrire $L = 0{,}4$ (en m) dans $\Delta L = NL/(ES)$ donne un allongement 1 000 fois trop petit. On convertit tout en N, mm, MPa avant de calculer.

> **Piège n°2** : comparer $\sigma$ à $R_e$ au lieu de $R_{pe}$. La condition est $|\sigma| \leq R_e / s$ : comparer à $R_e$ supprime toute la marge. Pour la tige du palan, on accepterait 235 MPa au lieu de 78,3 MPa. Autre oubli coûteux : écrire $\pi d^2$ au lieu de $\pi d^2 / 4$ multiplie la section par 4.

> **Piège n°3** : dimensionner une pièce comprimée élancée avec $|\sigma| \leq R_{pe}$ seulement. Une biellette longue et fine peut flamber bien avant d'atteindre $R_{pe}$. La condition de résistance ne suffit que pour une pièce courte ; sinon, on vérifie aussi le [flambement](../fil-4-stabilite-energie/flambement.md).

> **Piège n°4** : oublier le trou ou le filetage. Un plat de 40 mm sur 5 mm a une section de 200 mm² ; percé d'un trou de 10 mm, il n'en garde que $(40 - 10) \times 5 = 150$ mm². Sous 15 kN, la contrainte moyenne passe de 75 à 100 MPa, et elle est encore plus forte [au bord du trou](../fil-5-fatigue/concentrations-contraintes.md).

> **Piège n°5** : partager une charge à parts égales entre deux barres en parallèle. Elles ont le même allongement, pas le même effort : la plus raide porte le plus (exercice 5).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La tige du vérin de bridage en compression

**Difficulté : 1/5**

**Énoncé.** Un vérin bride une pièce sur la table d'une fraiseuse, avec une force de 30 kN. Sa tige, un rond plein en S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa) de diamètre 25 mm, dépasse de $L = 150$ mm.

Cette longueur ne fait que 6 fois le diamètre : on ne craint pas le flambement. On prend $s = 2$.

1. Donner l'effort normal dans la tige. Est-elle tendue ou comprimée ?
2. Calculer la contrainte et vérifier la condition de résistance.
3. De combien la partie de 150 mm se raccourcit-elle ?

**Solution**

1. **Effort normal.** La tige est poussée à ses deux bouts : $N = -30\,000$ N, elle est **comprimée**.
2. **Contrainte.** $S = \pi \times 25^2 / 4 \approx 490{,}87$ mm², $\sigma = N / S \approx -61{,}1$ MPa. $R_{pe} = 235 / 2 = 117{,}5$ MPa et $|\sigma| \leq R_{pe}$ : la tige **tient**.
3. **Raccourcissement.** $\Delta L = N L / (E S) \approx -0{,}044$ mm.

::: demonstration

**Données.** $d = 25$ mm ; $L = 150$ mm ; $N = -30\,000$ N ; $R_e = 235$ MPa ; $E = 210\,000$ MPa ; $s = 2$.

**On cherche.** $\sigma$, la vérification de résistance et $\Delta L$.

**Raisonnement.** Démonstration directe : définition de la contrainte, condition de résistance en valeur absolue, puis formule de l'allongement, qui garde le signe de $N$.

**Étape 1, les formules.** La section d'un rond plein vaut $S = \pi d^2 / 4$. La condition compare la valeur absolue de la contrainte à $R_e / s$ :

$$\sigma = \frac{N}{S} \qquad |\sigma| \leq \frac{R_e}{s} \qquad \Delta L = \frac{N\,L}{E\,S}$$

**Étape 2, la contrainte.** La section vaut $S \approx 490{,}87$ mm², donc :

$$\sigma = \frac{-30\,000}{490{,}87} \approx -61{,}1 \text{ MPa}$$

La résistance pratique vaut 235 / 2 = 117,5 MPa. Comme 61,1 est plus petit, la condition est vérifiée.

**Étape 3, le raccourcissement.** Avec N, mm et MPa, $\Delta L$ sort en mm :

$$\Delta L = \frac{-30\,000 \times 150}{210\,000 \times 490{,}87} \approx -0{,}044 \text{ mm}$$

**Conclusion.** La tige est comprimée à $\sigma \approx -61{,}1$ MPa, sous les 117,5 MPa admis, et raccourcit d'environ 0,044 mm.

:::

```python run
from math import pi

DIAMETER = 25  # mm
LENGTH = 150  # mm
NORMAL_FORCE = -30000  # N, compression
YIELD_STRENGTH = 235  # MPa
YOUNG_MODULUS = 210000  # MPa
SAFETY_FACTOR = 2


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


area = pi * DIAMETER**2 / 4
stress = NORMAL_FORCE / area
allowed = YIELD_STRENGTH / SAFETY_FACTOR
shortening = NORMAL_FORCE * LENGTH / (YOUNG_MODULUS * area)
print(f"S = {fr(area, 2)} mm² ; σ = {fr(stress)} MPa")
print(f"Rpe = {fr(allowed)} MPa")
print("la tige tient" if abs(stress) <= allowed else "la tige ne tient pas")
print(f"ΔL = {fr(shortening, 3)} mm")
```

![Exercice 1 : tige de vérin de Ø 25 mm, 150 mm hors du corps, poussant la pièce avec 30 kN ; N = −30 000 N, σ ≈ −61,1 MPa pour Rpe = 117,5 MPa ; raccourcissement ≈ 0,044 mm](img/tra-verin.svg)

**Sur le schéma.**

- **Flèches rouges.** La pièce repousse la tige, le corps du vérin la pousse : les deux flèches se font face, la tige est comprimée.
- **Jauge.** La contrainte, 61,1 MPa en valeur absolue, n'atteint qu'à peu près la moitié de $R_{pe}$.
- **Interprétation.** Le raccourcissement, 0,044 mm, est invisible : la tige se comporte comme une cale très raide. La contrainte donnée est une moyenne, valable au milieu de la tige.

## Exercice 2 — Une barre étagée en série

**Difficulté : 2/5**

Une barre en acier S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa) est encastrée en $A$. Le tronçon $AB$ mesure 300 mm, de diamètre 20 mm ; le tronçon $BC$ mesure 200 mm, de diamètre 12 mm.

Un collier serré sur la barre en $B$ la tire avec 6 kN, et la charge tire l'extrémité $C$ avec 8 kN, toutes deux selon $+\vec{x}$. L'abscisse $x$ part de $A$ ; on néglige le poids de la barre.

1. Donner l'effort normal $N(x)$ le long de la barre.
2. Calculer la contrainte dans chaque tronçon et vérifier la résistance avec $s = 3$.
3. Calculer l'allongement total de la barre.

**Solution**

1. **Effort normal.** On coupe en une abscisse $x$ et on garde la partie droite (II). Sur $BC$, elle ne porte que 8 kN : $N = 8$ kN. Sur $AB$, elle porte les deux efforts : $N = 14$ kN.
2. **Contraintes.** $S_{AB} \approx 314{,}2$ mm² et $S_{BC} \approx 113{,}1$ mm², d'où $\sigma_{AB} \approx 44{,}6$ MPa et $\sigma_{BC} \approx 70{,}7$ MPa. Les deux restent sous $R_{pe} \approx 78{,}3$ MPa.
3. **Allongement.** $\Delta L \approx 0{,}064 + 0{,}067 \approx 0{,}131$ mm.

::: demonstration

**Données.** $E = 210\,000$ MPa ; tronçon $AB$ : $L_1 = 300$ mm, $d_1 = 20$ mm ; tronçon $BC$ : $L_2 = 200$ mm, $d_2 = 12$ mm ; efforts $F_B = 6\,000$ N et $F_C = 8\,000$ N ; $R_{pe} = 235 / 3$ MPa.

**On cherche.** $N(x)$, $\sigma$ dans chaque tronçon, l'allongement total $\Delta L$.

**Raisonnement.** Démonstration directe : l'effort normal par la coupure, puis la contrainte et l'allongement tronçon par tronçon, additionnés.

**Étape 1, l'effort normal $N(x)$.** Le torseur de cohésion se calcule avec les actions extérieures sur la partie droite II :

:::: calcul Effort normal N(x) dans la barre étagée
- [3] On coupe entre $B$ et $C$ : la partie II ne porte que la force $F_C$, selon $+\vec{x}$.
- [4] Cette force est sur l'axe : elle n'a pas de moment, seul $N$ est non nul.

  $$N_2 = F_C$$

- [3] On coupe entre $A$ et $B$ : la partie II porte le collier et l'extrémité $C$. On additionne :

  $$N_1 = F_B + F_C$$

- [4] Les deux valeurs sont positives : toute la barre est en traction.
- [1] Résultat :

  $$N(x) = F_B + F_C \text{ sur } AB \qquad N(x) = F_C \text{ sur } BC$$

::::

**Étape 2, les formules de chaque tronçon.** Pour un rond plein, $S_i = \pi d_i^2 / 4$. La contrainte et l'allongement total s'écrivent :

$$\sigma_i = \frac{N_i}{S_i} \qquad \Delta L = \frac{N_1 L_1}{E S_1} + \frac{N_2 L_2}{E S_2}$$

**Étape 3, les efforts et les sections.** On obtient $N_1 = 6\,000 + 8\,000 = 14\,000$ N et $N_2 = 8\,000$ N. Les sections valent $S_1 \approx 314{,}16$ mm² et $S_2 \approx 113{,}10$ mm².

**Étape 4, les contraintes.** On divise chaque effort par sa section :

$$\sigma_{AB} = \frac{14\,000}{314{,}16} \approx 44{,}6 \text{ MPa} \qquad \sigma_{BC} = \frac{8\,000}{113{,}10} \approx 70{,}7 \text{ MPa}$$

La résistance pratique vaut 235 / 3 ≈ 78,3 MPa : les deux contraintes vérifient la condition.

**Étape 5, les allongements.** Le tronçon $AB$ s'allonge de :

$$\Delta L_1 = \frac{14\,000 \times 300}{210\,000 \times 314{,}16} \approx 0{,}0637 \text{ mm}$$

Le tronçon $BC$, plus fin, s'allonge de :

$$\Delta L_2 = \frac{8\,000 \times 200}{210\,000 \times 113{,}10} \approx 0{,}0674 \text{ mm}$$

On additionne : $\Delta L \approx 0{,}0637 + 0{,}0674 \approx 0{,}131$ mm.

**Conclusion.** $N = 14$ kN sur $AB$ et 8 kN sur $BC$ ; $\sigma_{AB} \approx 44{,}6$ MPa et $\sigma_{BC} \approx 70{,}7$ MPa, sous $R_{pe} \approx 78{,}3$ MPa ; allongement total $\Delta L \approx 0{,}131$ mm.

:::

```python run
from math import pi

YOUNG_MODULUS = 210000  # MPa
ALLOWED_STRESS = 235 / 3  # MPa
# name, normal force (N), length (mm), diameter (mm)
SEGMENTS = [("AB", 14000, 300, 20), ("BC", 8000, 200, 12)]


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


total = 0
print(f"Rpe = {fr(ALLOWED_STRESS, 1)} MPa")
for name, force, length, diameter in SEGMENTS:
    area = pi * diameter**2 / 4
    elongation = force * length / (YOUNG_MODULUS * area)
    total += elongation
    print(f"{name} : S = {fr(area, 2)} mm², σ = {fr(force / area, 1)} MPa, "
          f"ΔL = {fr(elongation, 4)} mm")
print(f"allongement total : {fr(total, 3)} mm")
```

![Barre étagée encastrée en A : AB de 300 mm (d = 20 mm), BC de 200 mm (d = 12 mm), 6 kN en B et 8 kN en C ; N(x) vaut 14 kN sur AB et 8 kN sur BC ; σ(x) vaut 44,6 MPa sur AB et 70,7 MPa sur BC, sous Rpe = 78,3 MPa](img/tra-graphe-ex1.svg)

**Sur le graphe.**

- **Barre.** Les deux tronçons et les deux efforts, à la même échelle que les graphes.
- **Effort normal.** $N(x)$ saute de 14 à 8 kN en $B$, là où l'effort de 6 kN est appliqué.
- **Contrainte.** $\sigma(x)$ monte de 44,6 à 70,7 MPa : l'effort baisse, mais la section baisse plus vite.
- **Interprétation.** Le tronçon fin porte moins d'effort, mais sa contrainte est la plus forte : c'est lui qui fixe la résistance.

## Exercice 3 — Même raideur en acier et en aluminium

**Difficulté : 3/5**

On veut remplacer la tige d'acier du palan ($E = 210\,000$ MPa, $d = 10$ mm, $L = 400$ mm) par une tige en alliage d'aluminium ($E = 70\,000$ MPa) de même longueur.

1. Calculer la raideur de la tige d'acier.
2. Calculer l'allongement sous $F = 4\,905$ N d'une tige d'aluminium de même diamètre.
3. Quel diamètre faut-il en aluminium pour retrouver la raideur de l'acier ?

**Solution**

1. **Raideur de l'acier.** $k = ES/L \approx 41\,233$ N/mm.
2. **Aluminium de 10 mm.** $k \approx 13\,744$ N/mm, trois fois moins : $\Delta L \approx 0{,}357$ mm, trois fois plus que les 0,119 mm de l'acier.
3. **Même raideur.** Avec les indices « ac » pour l'acier et « al » pour l'aluminium, il faut $E_{\text{al}} S_{\text{al}} = E_{\text{ac}} S_{\text{ac}}$, soit une section trois fois plus grande : $d_{\text{al}} = 10\sqrt{3} \approx 17{,}32$ mm.

::: demonstration

**Données.** $L = 400$ mm ; acier (indice « ac ») : $E_{\text{ac}} = 210\,000$ MPa, $d_{\text{ac}} = 10$ mm ; aluminium (indice « al ») : $E_{\text{al}} = 70\,000$ MPa ; $F = 4\,905$ N.

**On cherche.** $k_{\text{ac}}$, l'allongement $\Delta L_{\text{al}}$ de l'aluminium de 10 mm, le diamètre $d_{\text{al}}$ de même raideur.

**Raisonnement.** Démonstration directe : la formule de la raideur $k = ES/L$, puis l'égalité des raideurs.

**Étape 1, le diamètre de même raideur.** On cherche $S_{\text{al}}$ tel que les deux raideurs soient égales :

:::: calcul Diamètre d'aluminium de même raideur
- [3] On écrit l'égalité des raideurs, avec la même longueur $L$ :

  $$\frac{E_{\text{al}} S_{\text{al}}}{L} = \frac{E_{\text{ac}} S_{\text{ac}}}{L}$$

- [4] On multiplie les deux membres par $L$, qui est positif :

  $$E_{\text{al}} S_{\text{al}} = E_{\text{ac}} S_{\text{ac}}$$

- [4] On remplace chaque section par $\pi d^2 / 4$, puis on simplifie par $\pi / 4$ :

  $$E_{\text{al}}\,d_{\text{al}}^2 = E_{\text{ac}}\,d_{\text{ac}}^2$$

- [3] On divise par $E_{\text{al}}$, qui est positif :

  $$d_{\text{al}}^2 = \frac{E_{\text{ac}}}{E_{\text{al}}}\,d_{\text{ac}}^2$$

- [1] Un diamètre est positif, on prend la racine carrée positive :

  $$d_{\text{al}} = d_{\text{ac}} \sqrt{\frac{E_{\text{ac}}}{E_{\text{al}}}}$$

::::

**Étape 2, la raideur de l'acier.** La section d'un rond de 10 mm vaut $S \approx 78{,}5398$ mm², donc :

$$k_{\text{ac}} = \frac{210\,000 \times 78{,}5398}{400} \approx 41\,233 \text{ N/mm}$$

**Étape 3, l'aluminium de 10 mm.** La section est la même, le module trois fois plus petit :

$$k_{\text{al}} = \frac{70\,000 \times 78{,}5398}{400} \approx 13\,744 \text{ N/mm}$$

On divise l'effort par la raideur :

$$\Delta L_{\text{al}} = \frac{4\,905}{13\,744} \approx 0{,}357 \text{ mm}$$

**Étape 4, l'aluminium de même raideur.** Le rapport des modules vaut 210 000 / 70 000 = 3 :

$$d_{\text{al}} = 10 \times \sqrt{3} \approx 17{,}32 \text{ mm}$$

**Conclusion.** La tige d'acier a une raideur de 41 233 N/mm environ. En aluminium de 10 mm, elle s'allonge de 0,357 mm. Il faut 17,32 mm de diamètre pour la même raideur, en pratique 18 mm.

:::

```python run
from math import pi, sqrt

FORCE = 4905  # N
LENGTH = 400  # mm
DIAMETER = 10  # mm
MODULI = {"acier": 210000, "aluminium": 70000}  # MPa


def fr(value, digits):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


area = pi * DIAMETER**2 / 4
for name, modulus in MODULI.items():
    stiffness = modulus * area / LENGTH
    print(f"{name}, d = 10 mm : k = {fr(stiffness, 0)} N/mm, "
          f"ΔL = {fr(FORCE / stiffness, 3)} mm")
same = DIAMETER * sqrt(MODULI["acier"] / MODULI["aluminium"])
print(f"aluminium de même raideur : d = {fr(same, 2)} mm")
```

![La force F en fonction de l'allongement ΔL pour trois tiges de 400 mm : acier d = 10 mm, aluminium d = 10 mm, aluminium d = 17,32 mm (même droite que l'acier) ; sous F = 4 905 N, 0,119 mm pour l'acier et 0,357 mm pour l'aluminium de 10 mm](img/tra-graphe-ex2.svg)

**Sur le graphe.**

- **Droite bleue.** La tige d'acier : pente 41 233 N/mm, 0,119 mm sous 4 905 N.
- **Droite orange.** L'aluminium de même diamètre : pente trois fois plus faible, 0,357 mm sous la même charge.
- **Pointillés verts.** L'aluminium de 17,32 mm se superpose exactement à l'acier.
- **Interprétation.** Ce qui compte pour la raideur est le produit $E S$, pas le matériau seul.

## Exercice 4 — La suspente de 40 m et son poids propre

**Difficulté : 3/5**

**Énoncé.** Une pompe pèse 15 kN. Elle est descendue dans un puits au bout d'une **suspente**, une longue tige verticale : un rond plein en acier de Ø 20 mm et de $L = 40$ m.

L'acier a $E = 210\,000$ MPa et une masse volumique $\rho = 7\,850$ kg/m³ ; on prend $g = 9{,}81$ N/kg. L'axe $\vec{x}$ part du haut ($x = 0$) et descend. Sur 40 m, le poids de la suspente n'est plus négligeable. Le puits est à sec : pas de poussée d'Archimède.

1. Exprimer l'effort normal $N(x)$, poids propre compris. Où est-il maximal ?
2. Calculer la contrainte maximale.
3. Calculer l'allongement de la suspente, en séparant la part de la pompe et celle du poids propre.

**Solution**

1. **Effort normal.** Sous la coupure, la partie basse porte la pompe et la suspente restante : $N(x) = F + \rho\,g\,S\,(L - x)$. Il est maximal en haut : $N(0) \approx 15\,968$ N.
2. **Contrainte.** $\sigma_{\max} = N(0) / S \approx 15\,968 / 314{,}16 \approx 50{,}8$ MPa.
3. **Allongement.** Pompe : $F L / (E S) \approx 9{,}095$ mm ; poids propre : $\rho\,g\,L^2 / (2E) \approx 0{,}293$ mm ; total $\approx 9{,}39$ mm.

::: demonstration

**Données.** $F = 15\,000$ N ; $d = 20$ mm, $S \approx 314{,}16$ mm² ; $L = 40\,000$ mm ; $E = 210\,000$ MPa ; $\rho\,g = 7\,850 \times 9{,}81 \approx 77\,009$ N/m³, soit $7{,}70 \times 10^{-5}$ N/mm³.

**On cherche.** $N(x)$, $\sigma_{\max}$ et l'allongement total.

**Raisonnement.** Démonstration directe : on coupe en $x$ et on isole la partie basse. Ensuite, on additionne les allongements de tranches minces, chacune sous son propre effort normal.

**Étape 1, l'effort normal.** La partie basse, de longueur $L - x$, pèse $\rho\,g\,S\,(L - x)$ et porte la pompe :

$$N(x) = F + \rho\,g\,S\,(L - x)$$

Cette fonction affine décroît : son maximum est en $x = 0$, où $N(0) \approx 15\,000 + 968 = 15\,968$ N.

**Étape 2, l'allongement.** Une tranche de longueur $\mathrm{d}x$ s'allonge de $N(x)\,\mathrm{d}x / (E S)$ ; on additionne de 0 à $L$.

:::: calcul Allongement de la suspente
- [3] Somme des allongements des tranches :

  $$\Delta L = \int_0^L \frac{F + \rho\,g\,S\,(L - x)}{E\,S}\,\mathrm{d}x$$

- [4] Le terme constant donne $F L / (E S)$ ; le second s'intègre en $\rho\,g\,S\,L^2 / 2$, divisé par $E S$ : il reste $\rho\,g\,L^2 / (2E)$.
- [4] Pompe : $15\,000 \times 40\,000 / (210\,000 \times 314{,}16) \approx 9{,}095$ mm.
- [4] Poids propre : $7{,}70 \times 10^{-5} \times 40\,000^2 / 420\,000 \approx 0{,}293$ mm.
- [1] Résultat :

  $$\Delta L \approx 9{,}095 + 0{,}293 \approx 9{,}39 \text{ mm}$$

::::

**Conclusion.** $N$ décroît de 15 968 N en haut à 15 000 N en bas, et $\sigma_{\max} \approx 50{,}8$ MPa. La suspente s'allonge d'environ 9,39 mm, dont 0,293 mm dus à son poids.

:::

```python run
from math import pi

PUMP_WEIGHT = 15000  # N
DIAMETER = 20  # mm
LENGTH = 40000  # mm
YOUNG_MODULUS = 210000  # MPa
DENSITY = 7850  # kg/m³
GRAVITY = 9.81  # m/s²
MM3_PER_M3 = 1e9


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


area = pi * DIAMETER**2 / 4
specific_weight = DENSITY * GRAVITY / MM3_PER_M3  # N/mm³
top_force = PUMP_WEIGHT + specific_weight * area * LENGTH
pump_part = PUMP_WEIGHT * LENGTH / (YOUNG_MODULUS * area)
weight_part = specific_weight * LENGTH**2 / (2 * YOUNG_MODULUS)
print(f"N(0) = {fr(top_force, 0)} N ; σ max = {fr(top_force / area, 1)} MPa")
print(f"ΔL pompe = {fr(pump_part, 3)} mm")
print(f"ΔL poids propre = {fr(weight_part, 3)} mm")
print(f"ΔL total = {fr(pump_part + weight_part)} mm")
```

![Exercice 4 : effort normal exact le long de la suspente de 40 m, N(x) = 15 000 + 24,19 (40 − x), en N : ≈ 15 968 N en haut (x = 0), 15 000 N en bas ; allongement total ≈ 9,39 mm](img/tra-suspente.svg)

**Sur le graphe.**

- **Droite bleue.** $N$ baisse régulièrement de 15 968 N en haut à 15 000 N au niveau de la pompe. Chaque mètre de suspente pèse environ 24,19 N.
- **Triangle gris.** Il va de la droite en pointillé, à 15 000 N, jusqu'à la droite bleue. C'est la part du poids propre : nulle en bas, 968 N en haut.
- **Interprétation.** Le poids propre ne fait que 6 % de l'effort en haut, mais il croît avec $L$. Il égalerait le poids de la pompe pour environ 620 m de suspente.

## Exercice 5 — Deux tiges en parallèle : qui porte quoi ?

**Difficulté : 4/5**

**Énoncé.** Une plaque rigide de 20 kN est suspendue par deux tiges verticales de même longueur, $L = 500$ mm :

- une tige en acier S235 de Ø 10 mm ($E = 210\,000$ MPa, $R_e = 235$ MPa) ;
- une tige en aluminium 6060 T6 de Ø 14 mm ($E = 70\,000$ MPa, $R_{p0,2} = 150$ MPa).

$R_{p0,2}$ est la contrainte qui laisse une déformation permanente de 0,2 %. Elle remplace $R_e$ quand l'essai ne montre pas de palier.

La charge est placée pour que la plaque descende sans tourner : les deux tiges s'allongent de la même quantité. On néglige le poids des tiges et on prend $s = 1{,}5$.

1. Un technicien suppose que chaque tige porte 10 kN. Pourquoi est-ce faux ?
2. Calculer la raideur de chaque tige, puis l'effort dans chacune.
3. Calculer les contraintes et vérifier les deux tiges.

**Solution**

1. **Hypothèse fausse.** Les deux tiges ont le même allongement, pas forcément le même effort : la plus raide en prend davantage. Le principe fondamental de la statique (PFS) donne $N_{\text{ac}} + N_{\text{al}} = 20$ kN : une équation pour deux inconnues. L'équation des moments sert à placer la charge.
2. **Raideurs et efforts.** $k_{\text{ac}} = E_{\text{ac}} S_{\text{ac}} / L \approx 32\,987$ N/mm et $k_{\text{al}} \approx 21\,551$ N/mm. Même allongement : $N_{\text{ac}} \approx 12\,097$ N et $N_{\text{al}} \approx 7\,903$ N.
3. **Contraintes.** $\sigma_{\text{ac}} \approx 154{,}0$ MPa pour $R_{pe} \approx 156{,}7$ MPa : l'acier tient, tout juste. $\sigma_{\text{al}} \approx 51{,}3$ MPa pour 100 MPa : l'aluminium tient largement.

::: demonstration

**Données.** $F = 20\,000$ N ; $L = 500$ mm ; acier : $d = 10$ mm, $E_{\text{ac}} = 210\,000$ MPa, $R_e = 235$ MPa ; aluminium : $d = 14$ mm, $E_{\text{al}} = 70\,000$ MPa, $R_{p0,2} = 150$ MPa ; $s = 1{,}5$.

**On cherche.** $N_{\text{ac}}$, $N_{\text{al}}$, $\sigma_{\text{ac}}$, $\sigma_{\text{al}}$.

**Raisonnement.** Démonstration directe : le PFS donne une équation, la compatibilité des allongements la seconde ; chaque tige se comporte comme un ressort de raideur $k = E S / L$.

**Étape 1, les deux équations.** Équilibre de la plaque, puis même allongement $\Delta L$ :

$$N_{\text{ac}} + N_{\text{al}} = F \qquad \frac{N_{\text{ac}}}{k_{\text{ac}}} = \frac{N_{\text{al}}}{k_{\text{al}}}$$

**Étape 2, la résolution.**

:::: calcul Partage de la charge entre les deux tiges
- [4] La seconde équation donne $N_{\text{al}} = N_{\text{ac}}\,k_{\text{al}} / k_{\text{ac}}$.
- [3] On remplace dans la première, puis on isole $N_{\text{ac}}$ :

  $$N_{\text{ac}} = F\,\frac{k_{\text{ac}}}{k_{\text{ac}} + k_{\text{al}}}$$

- [3] Raideurs, avec $k = E S / L$ : $S_{\text{ac}} \approx 78{,}540$ mm² et $S_{\text{al}} \approx 153{,}938$ mm², d'où $k_{\text{ac}} \approx 32\,987$ N/mm et $k_{\text{al}} \approx 21\,551$ N/mm. Leur somme vaut 54 538 N/mm.
- [4] $N_{\text{ac}} = 20\,000 \times 32\,987 / 54\,538 \approx 12\,097$ N, puis $N_{\text{al}} = 20\,000 - 12\,097 = 7\,903$ N.
- [4] Allongement commun : $\Delta L = F / (k_{\text{ac}} + k_{\text{al}}) \approx 0{,}367$ mm.
- [1] Résultat :

  $$N_{\text{ac}} \approx 12\,097 \text{ N} \quad \text{et} \quad N_{\text{al}} \approx 7\,903 \text{ N}$$

::::

**Étape 3, les contraintes.** $\sigma_{\text{ac}} = 12\,097 / 78{,}54 \approx 154{,}0$ MPa, sous $235 / 1{,}5 \approx 156{,}7$ MPa ; $\sigma_{\text{al}} = 7\,903 / 153{,}94 \approx 51{,}3$ MPa, sous $150 / 1{,}5 = 100$ MPa.

**Conclusion.** L'acier, plus raide, porte ≈ 12 097 N à ≈ 154,0 MPa, presque à sa limite ; l'aluminium porte ≈ 7 903 N à ≈ 51,3 MPa. Les deux tiges tiennent, mais l'acier n'a presque plus de marge.

:::

```python run
from math import pi

LOAD = 20000  # N
LENGTH = 500  # mm
SAFETY_FACTOR = 1.5
RODS = {
    "acier": {"diameter": 10, "modulus": 210000, "yield": 235},
    "aluminium": {"diameter": 14, "modulus": 70000, "yield": 150},
}


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


for rod in RODS.values():
    rod["area"] = pi * rod["diameter"] ** 2 / 4
    rod["stiffness"] = rod["modulus"] * rod["area"] / LENGTH
total_stiffness = sum(rod["stiffness"] for rod in RODS.values())
print(f"allongement commun = {fr(LOAD / total_stiffness, 3)} mm")
for name, rod in RODS.items():
    force = LOAD * rod["stiffness"] / total_stiffness
    stress = force / rod["area"]
    allowed = rod["yield"] / SAFETY_FACTOR
    print(f"{name} : k = {fr(rod['stiffness'], 0)} N/mm, "
          f"N = {fr(force, 0)} N")
    print(f"  σ = {fr(stress)} MPa, Rpe = {fr(allowed)} MPa")
```

![Exercice 5 : plaque rigide de 20 kN suspendue par une tige d'acier de Ø 10 mm et une tige d'aluminium de Ø 14 mm, toutes deux de 500 mm ; même allongement ≈ 0,367 mm ; l'acier porte ≈ 12 097 N (≈ 154,0 MPa), l'aluminium ≈ 7 903 N (≈ 51,3 MPa)](img/tra-parallele.svg)

**Sur le schéma.**

- **Deux ressorts.** L'acier (gris) et l'aluminium (bleu) descendent de la même hauteur, 0,367 mm.
- **Barres de contrainte.** L'acier frôle sa limite de 156,7 MPa ; l'aluminium reste à la moitié de la sienne.
- **Interprétation.** En parallèle, la tige la plus raide prend la plus grande part. Supposer la charge partagée moitié-moitié sous-estime la contrainte de l'acier : 127,3 MPa au lieu de 154,0 MPa.

## Exercice 6 — Le tirant de la potence

**Difficulté : 4/5**

Pour soulager la flèche, on la monte **articulée** sur le poteau en $O$. Un **tirant** $BA$ la soutient : un rond plein en S235, articulé à ses deux bouts.

Le poteau est vertical et la flèche horizontale. $B$ est sur le poteau, 1 m au-dessus de $O$ ; $A$ est au bout de la flèche, à 2 m de $O$. Le palan charge $A$ de $F = 4\,905$ N. On néglige le poids de la flèche et du tirant.

![Exercice 6 : la flèche OA de 2 m, articulée sur le poteau en O ; le tirant BA relie le point B du poteau, 1 m au-dessus de O, au bout A de la flèche ; F = 4 905 N en A ; β est l'angle entre le tirant et la flèche](img/tra-tirant.svg)

1. Le tirant est articulé à ses deux bouts et non chargé entre eux. Quelle est la direction de l'effort qu'il exerce ?
2. Par le PFS appliqué à la flèche, calculer l'effort $T$ dans le tirant.
3. Dimensionner le tirant avec $s = 3$ et choisir un diamètre entier en mm.
4. Calculer son allongement.
5. Comment $T$ varie-t-il avec la hauteur d'attache $h = OB$ ?

**Solution**

1. **Direction.** Un solide soumis à deux forces seulement est en équilibre si elles sont opposées et sur la même droite. Cette droite joint les deux points d'application : l'effort du tirant est porté par $BA$. Le tirant est en traction pure.
2. **Effort.** $\tan\beta = 1/2$, d'où $\sin\beta = 1/\sqrt{5}$. Le moment en $O$ donne $T = F / \sin\beta = F\sqrt{5} \approx 10\,968$ N.
3. **Section.** $S_{\min} \approx 140{,}02$ mm² et $d_{\min} \approx 13{,}352$ mm : il faut au moins 13,4 mm. On prend $d = 14$ mm ($S \approx 153{,}9$ mm², $\sigma \approx 71{,}2$ MPa).
4. **Allongement.** $L = \sqrt{5} \approx 2{,}236$ m, $\Delta L \approx 0{,}76$ mm.
5. **Hauteur.** $T = F\sqrt{h^2 + 4}/h$, avec $h$ en m, baisse quand $h$ augmente et tend vers $F$.

::: demonstration

**Données.** $OA = a = 2$ m ; $OB = h = 1$ m ; $F = 4\,905$ N en $A$ ; tirant S235 : $R_e = 235$ MPa, $E = 210\,000$ MPa ; $s = 3$.

**On cherche.** L'effort $T$ dans le tirant, son diamètre minimal, son allongement.

**Raisonnement.** Démonstration directe : PFS sur la flèche (moment en $O$), puis condition de résistance et formule de l'allongement pour le tirant.

**Étape 1, l'angle.** Le poteau est vertical et la flèche horizontale : le triangle $OAB$ est rectangle en $O$. D'après le théorème de Pythagore, l'hypoténuse vaut :

$$AB = \sqrt{a^2 + h^2}$$

On en déduit le sinus de l'angle $\beta$ entre la flèche et le tirant :

$$\sin\beta = \frac{OB}{AB} = \frac{h}{\sqrt{a^2 + h^2}}$$

**Étape 2, le PFS sur la flèche.** On isole la flèche $OA$. Elle subit l'action du pivot en $O$, la charge $F$ en $A$ et l'effort $T$ du tirant en $A$, dirigé de $A$ vers $B$. Le pivot a un moment nul en $O$ : on écrit les moments en $O$, positifs dans le sens trigonométrique.

:::: calcul Effort dans le tirant T(h)
- [3] La composante verticale de $T$ vaut $T\sin\beta$, vers le haut. La charge $F$ tire vers le bas. Les deux ont le même bras de levier $a$.
- [4] La composante horizontale de $T$ passe par $O$ : son moment en $O$ est nul.
- [2] Somme des moments en $O$ :

  $$a\,T\sin\beta - a\,F = 0$$

- [4] On divise les deux membres par $a$, qui est positif, puis on ajoute $F$ :

  $$T\sin\beta = F$$

- [4] On divise les deux membres par $\sin\beta$, qui est positif :

  $$T = \frac{F}{\sin\beta}$$

- [1] On remplace le sinus. Diviser par une fraction revient à multiplier par son inverse :

  $$T(h) = F \times \frac{\sqrt{a^2 + h^2}}{h}$$

::::

**Étape 3, les formules du tirant.** Dans le tirant, $N = T$. La section minimale donne le diamètre minimal :

$$S_{\min} = \frac{T}{R_{pe}} \qquad d_{\min} = \sqrt{\frac{4 S_{\min}}{\pi}}$$

Le tirant a la longueur $AB$, donc son allongement vaut :

$$\Delta L = \frac{T \times AB}{E\,S}$$

**Étape 4, l'effort.** Avec $a = 2$ m et $h = 1$ m, $AB = \sqrt{5} \approx 2{,}236$ m :

$$T = 4\,905 \times \sqrt{5} \approx 10\,968 \text{ N}$$

Les forces horizontales donnent l'action du pivot : $X_O = T\cos\beta = 2F = 9\,810$ N. Elle comprime la flèche.

**Étape 5, le diamètre.** La résistance pratique vaut 235 / 3 ≈ 78,33 MPa :

$$S_{\min} = \frac{10\,968}{78{,}33} \approx 140{,}02 \text{ mm}^2$$

On en tire le diamètre minimal :

$$d_{\min} = \sqrt{\frac{4 \times 140{,}02}{\pi}} \approx 13{,}352 \text{ mm}$$

On choisit $d = 14$ mm, donc $S \approx 153{,}94$ mm². On vérifie :

$$\sigma = \frac{10\,968}{153{,}94} \approx 71{,}2 \text{ MPa} \leq 78{,}3 \text{ MPa}$$

**Étape 6, l'allongement.** Avec $AB = 2\,236$ mm :

$$\Delta L = \frac{10\,968 \times 2\,236}{210\,000 \times 153{,}94} \approx 0{,}759 \text{ mm}$$

**Conclusion.** Le tirant porte $T \approx 10\,968$ N. Il lui faut environ 140,02 mm², soit un diamètre d'au moins 13,4 mm. On choisit un rond de 14 mm : il travaille à 71,2 MPa et s'allonge de 0,76 mm.

:::

```python run
from math import hypot, pi, sqrt

LOAD = 4905  # N
ALLOWED_STRESS = 235 / 3  # MPa
YOUNG_MODULUS = 210000  # MPa
ARM = 2  # m, jib length
CHOSEN_DIAMETER = 14  # mm


def fr(value, digits):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def tie_force(height):
    return LOAD * hypot(ARM, height) / height


force = tie_force(1)
length = hypot(ARM, 1) * 1000  # mm
min_area = force / ALLOWED_STRESS
min_diameter = sqrt(4 * min_area / pi)
area = pi * CHOSEN_DIAMETER**2 / 4
elongation = force * length / (YOUNG_MODULUS * area)
print(f"T = {fr(force, 0)} N ; X_O = {fr(force * ARM / hypot(ARM, 1), 0)} N")
print(f"S min = {fr(min_area, 2)} mm² ; d min = {fr(min_diameter, 3)} mm")
print(f"d = 14 mm : σ = {fr(force / area, 1)} MPa, "
      f"ΔL = {fr(elongation, 3)} mm")
for height in (0.5, 1, 2, 3):  # m
    print(f"h = {fr(height, 1)} m : T = {fr(tie_force(height), 0)} N")
```

![L'effort dans le tirant T = F √(h² + 4) / h en fonction de la hauteur d'attache h : 10 968 N pour h = 1 m, 6,94 kN pour h = 2 m, 5,90 kN pour h = 3 m ; la courbe tend vers F = 4,905 kN](img/tra-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** L'effort $T(h)$ baisse vite quand on attache le tirant plus haut.
- **Point orange.** Le montage étudié, $h = 1$ m : 10,97 kN, plus de deux fois la charge.
- **Points bleus.** 6,94 kN à 2 m, 5,90 kN à 3 m.
- **Droite grise.** $T$ ne descend jamais sous $F$ : un tirant vertical porterait juste la charge.
- **Interprétation.** Monter le point $B$ allège le tirant, mais allonge le poteau ; $h = 1$ m est un compromis.

**Décision : un tirant en rond de 14 mm en S235, attaché 1 m au-dessus de la flèche.** Il travaille à 71,2 MPa et s'allonge de 0,76 mm sous la charge maximale. Ses articulations se vérifient à part, au [cisaillement](cisaillement.md).

## Exercice 7 — La barre d'écartement d'un four (exercice pivot : dilatation empêchée, puis choix du jeu)

**Difficulté : 5/5**

**Énoncé.** Dans un four de séchage, une barre d'écartement tient deux parois rigides, qui ne bougent pas. Elle est en acier S235 : $R_e = 235$ MPa, $E = 210\,000$ MPa et $\alpha = 12 \times 10^{-6}$ par °C. La barre mesure $L = 1\,200$ mm et a un diamètre de 20 mm. On la monte à 20 °C ; en service, elle monte à 120 °C.

On la monte avec un jeu $j$ entre son bout et la paroi. Le bureau d'études limite la contrainte de compression à $R_{pe} = R_e / 2$, et le guidage impose $j \leq 1$ mm.

Des guides répartis sur toute la longueur empêchent la barre de fléchir : on ne vérifie pas le flambement. On néglige aussi le frottement des guides et la variation de $E$ et de $R_e$ avec la température.

![Exercice 7 : barre d'écartement de 1 200 mm et Ø 20 mm entre deux parois rigides, montée à 20 °C avec un jeu j à droite ; en service à 120 °C, elle s'allonge librement de α L Δθ ; si l'allongement dépasse j, les parois la compriment](img/tra-four-montage.svg)

**Rappel.** [Dilatation thermique](../../physique/fil-6-thermique/dilatation-thermique.md) : une barre de longueur $L$ chauffée de $\Delta\theta$ s'allonge librement de $\Delta L = \alpha\,L\,\Delta\theta$.

**Rappel.** [Proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : une fonction affine $f(x) = a\,x + b$ se représente par une droite de pente $a$ ; elle s'annule en $x = -b / a$.

1. Calculer l'allongement libre de la barre entre 20 °C et 120 °C.
2. Sans jeu, quelle contrainte la barre subirait-elle ? Conclure.
3. Exprimer la contrainte en service en fonction du jeu $j$.
4. Quel jeu minimal respecte $R_{pe}$ ? Choisir $j$ parmi 0,5 ; 0,8 ; 1,0 et 1,5 mm.

**Solution**

1. **Allongement libre.** $\Delta L_{th} = 12 \times 10^{-6} \times 1\,200 \times 100 = 1{,}44$ mm.
2. **Sans jeu.** Les parois annulent tout l'allongement : $\sigma = -E\,\alpha\,\Delta\theta = -252$ MPa. En valeur absolue, c'est plus que $R_e$ : la barre garderait une déformation permanente. La loi de Hooke ne vaut plus à ce niveau, 252 MPa est donc une valeur de calcul.
3. **Avec jeu.** Les parois ne reprennent que l'excès $1{,}44 - j$ : $\sigma(j) = -E\,(1{,}44 - j) / L = 175\,j - 252$, en MPa avec $j$ en mm, pour $j < 1{,}44$ mm. Au-delà, $\sigma = 0$.
4. **Jeu minimal.** $|\sigma| \leq 117{,}5$ MPa donne $j \geq 0{,}769$ mm. Le jeu de 0,5 mm est trop petit, celui de 1,5 mm dépasse le guidage ; 0,8 et 1,0 mm conviennent.

**Décision : jeu de montage de 1,0 mm.** À 120 °C, la barre est comprimée à ≈ 77,0 MPa, sous les 117,5 MPa admis, et pousse les parois avec ≈ 24,2 kN. Le jeu de 0,8 mm tiendrait aussi, avec une marge de 5,5 MPa seulement.

::: demonstration

**Données.** $L = 1\,200$ mm ; $d = 20$ mm ; $E = 210\,000$ MPa ; $\alpha = 12 \times 10^{-6}$ par °C ; $\Delta\theta = 120 - 20 = 100$ °C ; $R_{pe} = 235 / 2 = 117{,}5$ MPa ; $j \leq 1$ mm.

**On cherche.** L'allongement libre, la contrainte sans jeu, la contrainte $\sigma(j)$ et le jeu minimal.

**Raisonnement.** Démonstration directe : on calcule l'allongement libre par la loi de dilatation. Les parois empêchent la part qui dépasse le jeu : la loi de Hooke traduit ce raccourcissement en contrainte.

**Étape 1, l'allongement libre.** La loi de dilatation donne :

$$\Delta L_{th} = \alpha\,L\,\Delta\theta$$

**Étape 2, la contrainte en fonction du jeu.** Si $j < \Delta L_{th}$, la barre touche la paroi. Les parois lui imposent un raccourcissement élastique $\Delta L_{th} - j$, que l'on compare à $L$ : la différence avec la longueur chaude est négligeable.

:::: calcul Contrainte dans la barre selon le jeu
- [3] Loi de Hooke, avec un raccourcissement de $\Delta L_{th} - j$ :

  $$\sigma(j) = -E\,\frac{\Delta L_{th} - j}{L}$$

- [3] Condition de résistance en compression, $|\sigma(j)| \leq R_{pe}$ :

  $$E\,\frac{\Delta L_{th} - j}{L} \leq R_{pe}$$

- [4] On multiplie par $L / E$, qui est positif : le sens ne change pas.

  $$\Delta L_{th} - j \leq \frac{R_{pe}\,L}{E}$$

- [1] On ajoute $j$ et on retranche le membre de droite :

  $$j \geq j_{\min} = \Delta L_{th} - \frac{R_{pe}\,L}{E}$$

::::

L'effort dans la barre vaut ensuite $N = \sigma\,S$.

**Étape 3, les nombres.** L'allongement libre vaut :

$$\Delta L_{th} = 12 \times 10^{-6} \times 1\,200 \times 100 = 1{,}44 \text{ mm}$$

Le rapport $E / L$ vaut 210 000 / 1 200 = 175 MPa par mm. Donc $\sigma(j) = 175\,j - 252$, en MPa : une fonction affine de $j$, de pente 175. Sans jeu, $\sigma = -252$ MPa, au-delà de $R_e$ en valeur absolue. Le jeu minimal vaut :

$$j_{\min} = 1{,}44 - \frac{117{,}5}{175} \approx 0{,}769 \text{ mm}$$

Avec $j = 1{,}0$ mm, $\sigma = 175 - 252 = -77{,}0$ MPa. La section vaut 314,16 mm², d'où l'effort :

$$N = -77{,}0 \times 314{,}16 \approx -24\,190 \text{ N}$$

**Étape 4, le choix.** Le jeu de 0,5 mm est sous le minimum : refusé. Celui de 1,5 mm dépasse la limite du guidage : refusé. Entre 0,8 mm ($\sigma = -112{,}0$ MPa) et 1,0 mm ($\sigma = -77{,}0$ MPa), on prend 1,0 mm, qui laisse la plus grande marge.

**Conclusion.** Bloquée sans jeu, la barre dépasserait sa limite d'élasticité. Avec un jeu de 1,0 mm, elle travaille à ≈ 77,0 MPa en compression et pousse les parois avec ≈ 24,2 kN.

:::

```python run
from math import pi

LENGTH = 1200  # mm
DIAMETER = 20  # mm
YOUNG_MODULUS = 210000  # MPa
EXPANSION = 12e-6  # per °C
MOUNTING_TEMPERATURE, SERVICE_TEMPERATURE = 20, 120  # °C
YIELD_STRENGTH = 235  # MPa
SAFETY_FACTOR = 2
MAX_GAP = 1.0  # mm, guiding limit
GAPS = (0.5, 0.8, 1.0, 1.5)  # mm


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


heating = SERVICE_TEMPERATURE - MOUNTING_TEMPERATURE
free_elongation = EXPANSION * LENGTH * heating
allowed = YIELD_STRENGTH / SAFETY_FACTOR
area = pi * DIAMETER**2 / 4


def stress(gap):
    return -YOUNG_MODULUS * max(free_elongation - gap, 0) / LENGTH


print(f"allongement libre = {fr(free_elongation, 2)} mm")
print(f"sans jeu : σ = {fr(stress(0))} MPa")
min_gap = free_elongation - allowed * LENGTH / YOUNG_MODULUS
print(f"jeu minimal = {fr(min_gap, 3)} mm")
for gap in GAPS:
    ok = abs(stress(gap)) <= allowed and gap <= MAX_GAP
    force = stress(gap) * area / 1000  # kN
    verdict = "accepté" if ok else "refusé"
    print(f"j = {fr(gap)} mm : σ = {fr(stress(gap))} MPa, "
          f"N = {fr(force)} kN, {verdict}")
```

![Exercice 7 : contrainte exacte dans la barre à 120 °C en fonction du jeu de montage, σ(j) = 175 j − 252 MPa jusqu'à j = 1,44 mm, puis 0 ; limite −117,5 MPa atteinte pour j ≈ 0,769 mm ; guidage j ≤ 1 mm ; jeu retenu 1,0 mm, σ ≈ −77,0 MPa](img/tra-four-jeu.svg)

**Sur le graphe.**

- **Droite bleue.** La contrainte remonte de $-252$ MPa sans jeu jusqu'à 0 pour $j = 1{,}44$ mm, avec une pente de 175 MPa par mm.
- **Bande verte.** Les jeux acceptables : au-dessus de la limite $-117{,}5$ MPa ($j \geq 0{,}769$ mm) et à gauche du guidage ($j \leq 1$ mm).
- **Point rouge.** Le jeu retenu, 1,0 mm, à $-77{,}0$ MPa, au bord droit de la bande.
- **Limite du calcul.** La barre est 60 fois plus longue que large. Sans ses guides, elle serait exposée au [flambement](../fil-4-stabilite-energie/flambement.md).
- **Interprétation.** Un dixième de millimètre de jeu vaut 17,5 MPa : au montage, le jeu se règle à la cale, pas à l'œil.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une tige de 100 mm² de section transmet un effort de traction de 12 kN. Calculez la contrainte.
2. On double la longueur d'une barre tendue, sans changer l'effort ni la section. Que deviennent la contrainte et l'allongement ?
3. Un acier a une limite d'élasticité de 300 MPa. Avec un coefficient de sécurité de 2, quelle section faut-il au moins pour porter 30 kN ?
4. Samir affirme : « Une tige d'acier et une tige d'aluminium de mêmes dimensions, montées en parallèle, portent la même charge. » Vrai ou faux ? Justifiez par une phrase.
5. Cette question vient du cours sur l'essai de traction. Une barre d'acier de 2 m s'allonge de 1 mm, dans le domaine élastique. Calculez sa déformation, puis sa contrainte, avec un module d'Young de 210 000 MPa.

**Solution**

1. **120 MPa.** On divise 12 000 N par 100 mm². À revoir : [La contrainte normale](#la-contrainte-normale).
2. **La contrainte ne change pas, l'allongement double.** La contrainte ne dépend pas de la longueur, l'allongement lui est proportionnel. À revoir : [La loi de Hooke et l'allongement](#la-loi-de-hooke-et-l-allongement).
3. **200 mm².** La résistance pratique vaut 150 MPa, et 30 000 divisé par 150 donne 200. À revoir : [La condition de résistance](#la-condition-de-resistance-et-le-dimensionnement).
4. **Faux.** Elles ont le même allongement ; l'acier, trois fois plus raide, porte trois fois plus. À revoir : [La raideur](#la-raideur-la-barre-est-un-ressort).
5. **0,0005, puis 105 MPa.** On divise 1 mm par 2 000 mm, puis on multiplie par 210 000 MPa. À revoir : [contrainte, déformation et essai de traction](contrainte-deformation-essai-traction.md).

## L'essentiel

- Traction ou compression : le torseur de cohésion se réduit à l'effort normal, positif en traction.
  - $\boldsymbol{N > 0 \text{ traction}, \ N < 0 \text{ compression}}$
- Loin des charges, la contrainte est uniforme (Saint-Venant) :
  - $\boldsymbol{\sigma = N / S}$
- La loi de Hooke donne l'allongement, en mm avec N, mm et MPa :
  - $\boldsymbol{\Delta L = N L / (E S)}$
- La barre est un ressort de raideur :
  - $\boldsymbol{k = E S / L}$
- Condition de résistance et section minimale :
  - $\boldsymbol{|\sigma| \leq R_{pe} = R_e / s}$
  - $\boldsymbol{S \geq |N| / R_{pe}}$
- Condition de rigidité :
  - $\boldsymbol{|\Delta L| \leq \Delta L_{\lim}}$
- Barres en série, on additionne les allongements :
  - $\boldsymbol{\Delta L = \sum N_i L_i / (E_i S_i)}$
- Barres en parallèle : même allongement, la plus raide porte le plus.
- Compression : mêmes formules pour une pièce courte ; une pièce élancée se vérifie au flambement.
- Image mentale : la tige du palan, un ressort très raide qui s'allonge de 0,1 mm.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si une pièce est tendue ou comprimée | signe de $N$ dans le torseur de cohésion | Ce que la notion représente |
| Calculer la contrainte | $\sigma = N/S$, loin des charges | Les formules |
| Calculer un allongement | $\Delta L = NL/(ES)$, en N, mm, MPa | Les formules |
| Choisir une section | $S \geq \lvert N \rvert / R_{pe}$, puis diamètre du commerce | Exemple travaillé |
| Vérifier une pièce comprimée courte | $\lvert \sigma \rvert \leq R_{pe}$, $\Delta L < 0$ | Exercice 1 |
| Comparer deux matériaux en raideur | $k = ES/L$ | Exercice 3 |
| Traiter une barre à plusieurs tronçons | $N(x)$ par tronçon, allongements additionnés | Exercice 2 |
| Tenir compte du poids propre | $N(x) = F + \rho g S (L - x)$, $\Delta L = FL/(ES) + \rho g L^2/(2E)$ | Exercice 4 |
| Limiter un allongement | $S \geq \lvert N \rvert L / (E\,\Delta L_{\lim})$ | Les formules |
| Partager une charge entre barres en parallèle | même allongement : $N_i = F\,k_i / \sum k$ | Exercice 5 |
| Trouver l'effort dans un tirant | PFS sur la pièce soutenue, moment à l'articulation | Exercice 6 |
| Régler un jeu $j$ contre la dilatation | $\sigma = -E(\alpha L \Delta\theta - j)/L$ tant qu'il y a contact | Exercice 7 |

# Ressources et liens

## Sources du cours

- [F. Golay, *Résistance des matériaux*, SeaTech, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : « L'allongement d'une barre », « La raideur d'une barre », « L'allongement d'une barre à plusieurs tronçons » et « Le signe en compression ».
- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : « De l'effort normal à la contrainte », « La section minimale » et « La section qui limite l'allongement » ; principe de Saint-Venant.

## Vidéos et liens

- [Vidéo — Frédéric Bruyère : déplacement d'une barre en traction avec la loi de Hooke](https://www.youtube.com/watch?v=CmTEHPe8I4g)
- [Vidéo — La mécanique mais pas que : barre en traction à section variable, exercice](https://www.youtube.com/watch?v=Bw5OJeDmmE4)
- [Vidéos : traction et compression, cours et exercices de RDM (YouTube)](https://www.youtube.com/results?search_query=RDM+traction+compression+cours+exercice)
- [Vidéos : loi de Hooke et allongement d'une barre (YouTube)](https://www.youtube.com/results?search_query=loi+de+Hooke+allongement+barre+RDM)
- [Vidéos : dimensionnement d'un tirant, condition de résistance (YouTube)](https://www.youtube.com/results?search_query=dimensionnement+tirant+condition+de+r%C3%A9sistance+RDM)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
