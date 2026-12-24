---
id: Timmy-PHY-THE-DTHE-001
titre: Dilatation thermique
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, dilatation, coefficient de dilatation, allongement, tolérance, montage par retrait, contrainte thermique]
metiers: [Conception mécanique et calcul, Maintenance, Qualité]
ordre: 1
resume: Chauffer un solide l'agrandit dans toutes ses dimensions, trous compris. L'allongement ΔL = α L Δθ est proportionnel à la longueur et à l'écart de température. Si la pièce est bloquée, il devient une contrainte σ = E α Δθ. On s'en sert pour corriger une mesure faite à chaud, monter une couronne sur un arbre et choisir un jeu.
---

> **Fil rouge 6 (thermique)** · **Point de départ du fil** · **Vient de** : [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (fil 3 : les pertes chauffent) · outil mathématique : [proportionnalité et fonctions linéaires](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [chaleur et transferts thermiques](chaleur-transferts.md) (BUT), puis l'[incertitude thermique de mesure](incertitude-thermique-mesure.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · « L'énergie : conversions et transferts » : température et bilans d'énergie d'un système ; la dilatation thermique n'est pas nommée dans ce programme, ce cours la présente en plus

**À la fin de ce cours, vous saurez :**

- calculer l'allongement d'une pièce chauffée et la course d'un joint (exercices 1 et 4) ;
- calculer la contrainte d'une pièce bloquée entre deux appuis (exercices 2 et 7) ;
- corriger une mesure faite à chaud, puis décider si la pièce est bonne (exercice 3) ;
- suivre un serrage ou un jeu quand la température change (exercices 5 et 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

**Place dans les programmes.** Aucun programme de physique-chimie du lycée général (2019) ne nomme la dilatation des solides, ni celui de la série STI2D (sciences et technologies de l'industrie et du développement durable). Ce cours la présente en plus, parce que l'atelier la rencontre tous les jours.

**Ce qu'il faut savoir avant.** La proportionnalité et le calcul d'un écart de température suffisent pour commencer. La contrainte et le module d'Young viennent du cours sur la [loi de Hooke](../fil-4-matiere-contrainte/hooke-traction.md).

## Chauffer, c'est agrandir

<!-- zone-niveau agitation-dilatation : Seconde → Terminale -->
::: niveau Seconde
Un solide est un ensemble d'entités (atomes, ions ou molécules) rangées et très proches les unes des autres. Elles ne sont pas immobiles : chacune vibre autour de sa place. Quand on chauffe le solide, ces vibrations deviennent plus fortes, et les entités s'écartent un tout petit peu.

Comme toutes les entités s'écartent, **toutes** les dimensions de la pièce augmentent : sa longueur, sa largeur, son diamètre, son épaisseur. Ce phénomène s'appelle la **dilatation thermique**.

Le lien entre la température et le mouvement des entités n'est pas au programme de Seconde : il est vu en Première.
:::

::: niveau Première
En Première, on relie la température au comportement microscopique : plus la température est élevée, plus les entités s'agitent. Dans un solide, elles restent à leur place, mais elles vibrent autour d'elle. Quand on chauffe, ces vibrations s'amplifient et les entités s'écartent un peu les unes des autres.

Toutes les dimensions de la pièce augmentent alors : longueur, largeur, diamètre, épaisseur. C'est la **dilatation thermique**.
:::

::: niveau Terminale
Quand on chauffe un solide, ses atomes vibrent davantage. Les forces entre voisins s'opposent plus au rapprochement qu'à l'écartement : en moyenne, les atomes s'écartent donc un peu.

Toutes les dimensions de la pièce augmentent : longueur, largeur, diamètre, épaisseur. C'est la **dilatation thermique**.
:::

<!-- zone-niveau ordre-de-grandeur : Seconde → Terminale -->
::: niveau Seconde
L'effet est minuscule. Une barre d'acier de 1 m, soit 1 000 mm, est chauffée de 20 °C à 60 °C. Elle s'allonge de 0,48 mm, à peine un demi-millimètre : sa longueur passe à 1 000,48 mm.

Pourtant, l'atelier de mécanique travaille au **micromètre** : 1 µm = 0,001 mm = $10^{-6}$ m. Quand on emboîte un arbre dans un trou, chaque diamètre doit rester dans un intervalle très étroit, la **tolérance**. Pour le trou de 50 mm de l'exemple travaillé, cet intervalle mesure 25 µm, soit 0,025 mm.

L'allongement de la barre vaut $0{,}48 \div 0{,}025 = 19{,}2$ fois cette tolérance, soit environ vingt fois.

C'est une situation de proportionnalité. Une barre deux fois plus longue s'allongerait deux fois plus, de 0,96 mm. Chauffée deux fois moins, de 20 °C à 40 °C, la barre de 1 m s'allongerait deux fois moins, de 0,24 mm.
:::

::: niveau Première
L'effet est minuscule : une barre d'acier de 1 m chauffée de 20 °C à 60 °C s'allonge de 0,48 mm. Rapporté à sa longueur, cet allongement ne vaut que $0{,}48 \div 1\,000 = 4{,}8 \times 10^{-4}$, soit environ 0,05 %.

Mais l'atelier travaille au micromètre (1 µm = $10^{-6}$ m). Un diamètre doit rester dans un intervalle étroit, la **tolérance** : 25 µm pour le trou de 50 mm de l'exemple travaillé. L'allongement de la barre en vaut $0{,}48 \div 0{,}025 = 19{,}2$ fois.

L'allongement est proportionnel à la longueur et à l'écart de température : 0,96 mm pour 2 m, 0,24 mm pour un échauffement de 20 °C.
:::

::: niveau Terminale
L'effet est minuscule, mais l'atelier travaille au micromètre (1 µm = 0,001 mm). Une barre d'acier de 1 m chauffée de 20 °C à 60 °C s'allonge d'environ un demi-millimètre. C'est près de vingt fois la **tolérance** du trou de l'exemple travaillé, c'est-à-dire l'écart permis entre son plus petit et son plus grand diamètre, 25 µm.
:::

![Dilatation d'une barre d'acier de 1 m chauffée de 20 °C à 60 °C : elle s'allonge de ΔL = 12 × 10⁻⁶ × 1 000 × 40 = 0,48 mm ; l'allongement est exagéré sur le dessin](img/dil-barre.svg)

L'allongement dépend de trois choses.

```mermaid
flowchart TB
    L["Longueur L<br/>2 fois plus grande :<br/>2 fois plus d'allongement"] --> D["Allongement ΔL"]
    T["Écart de température Δθ<br/>2 fois plus grand :<br/>2 fois plus d'allongement"] --> D
    A["Matériau : coefficient α<br/>aluminium : ≈ 2 fois l'acier"] --> D
```

> **À retenir** : l'allongement est proportionnel à la longueur, à l'écart de température et au coefficient de dilatation du matériau.

::: facile
Quand on chauffe une pièce en métal, elle grandit un peu.
Plus la pièce est longue, plus elle grandit.
Plus on chauffe, plus elle grandit.
Ce phénomène s'appelle la **dilatation**.
:::

## Un trou s'agrandit aussi

<!-- zone-niveau trou-retrait : Seconde → Terminale -->
::: niveau Seconde
La dilatation multiplie **toutes** les longueurs de la pièce par le même nombre, comme une photo que l'on agrandit. Pour de l'acier chauffé de 20 °C à 60 °C, ce nombre vaut 1,00048. Le trou d'une plaque percée s'agrandit donc avec le métal qui l'entoure : 40 mm deviennent $40 \times 1{,}00048 = 40{,}0192$ mm.

C'est le principe du **montage par retrait**. Il sert à fixer une couronne (une bague percée) sur un arbre, sans vis ni colle.

Dans l'exercice 6, le trou de la couronne, appelé **alésage**, mesure 79,96 mm à 20 °C, et l'arbre 80,00 mm : la couronne ne peut pas entrer. Chauffée jusqu'à environ 166 °C, elle a un alésage de 80,10 mm et glisse sur l'arbre. En refroidissant, elle voudrait revenir à 79,96 mm. L'arbre l'en empêche : elle le serre très fort.
:::

::: niveau Première
La dilatation multiplie toutes les longueurs de la pièce par le même coefficient, comme une photo que l'on agrandit. Pour de l'acier chauffé de 20 °C à 60 °C, il vaut 1,00048. Le trou d'une plaque percée s'agrandit avec le métal qui l'entoure : 40 mm deviennent 40,0192 mm.

C'est le principe du **montage par retrait** : on chauffe une couronne, son **alésage** (le trou usiné) s'agrandit, on la glisse sur l'arbre. En refroidissant, elle serre l'arbre. Dans l'exercice 6, un alésage de 79,96 mm doit entrer sur un arbre de 80,00 mm : chauffé à environ 166 °C, il mesure 80,10 mm.
:::

::: niveau Terminale
La dilatation agrandit toute la pièce dans la même proportion, comme une photo que l'on agrandit. Le trou d'une plaque percée ne se referme pas : il s'agrandit avec le métal qui l'entoure.

C'est le principe du **montage par retrait** : on chauffe une couronne (une bague percée), son **alésage** (le trou usiné) s'agrandit, on la glisse sur l'arbre. En refroidissant, elle serre l'arbre.
:::

![Une plaque percée chauffée : la plaque et son trou s'agrandissent dans la même proportion ; le trou de 40 mm passe à 40 × (1 + α Δθ) ; dessin exagéré](img/dil-trou.svg)

Cette image suppose une pièce faite d'un seul matériau, à la même température partout et libre de s'agrandir.

::: facile
Une plaque chaude devient plus grande.
Son trou devient plus grand aussi.
Tout grandit de la même façon.
:::

## La dilatation empêchée

<!-- zone-niveau dilatation-empechee : Seconde → Terminale -->
::: niveau Seconde
Parfois, la pièce est **bridée** : fixée entre deux appuis, elle ne peut pas s'allonger. Dans l'exercice 2, un rail d'acier de 2 m, libre, s'allongerait de 0,72 mm entre 20 °C et 50 °C. Bloqué, il pousse sur les montants. D'après le principe des actions réciproques, les montants le poussent en retour et le compriment.

Pour comparer des pièces de tailles différentes, on divise la force par l'aire de la section. On obtient la **contrainte**, en mégapascals (1 MPa = 1 N par mm²). Pour ce rail, elle vaut 75,6 MPa : chaque millimètre carré de section supporte 75,6 N, quelle que soit la longueur du rail.

Trop comprimé, un rail long peut **flamber** : il se courbe brusquement sur le côté. C'est pourquoi beaucoup de longues structures ont des **joints de dilatation**, des espaces laissés libres.
:::

::: niveau Première
Si la pièce est bridée et ne peut pas s'allonger, elle pousse sur ses appuis, qui la compriment en retour. Comme pour une pression, $P = F / S$, on divise la force par une surface : c'est la **contrainte**, en mégapascals (1 MPa = 1 N/mm² = $10^6$ Pa).

Pour un rail d'acier bridé chauffé de 30 °C, elle vaut 75,6 MPa, quelle que soit sa longueur.

Un rail trop comprimé peut **flamber**, c'est-à-dire se courber brusquement sur le côté. C'est pourquoi beaucoup de longues structures ont des **joints de dilatation**, des espaces où les pièces peuvent s'allonger librement.
:::

::: niveau Terminale
Si la pièce est **bridée** (fixée entre deux appuis) et ne peut pas s'allonger, elle pousse sur ses appuis, qui la compriment. Il apparaît une **contrainte**, une force par unité de surface à l'intérieur de la matière.

Trop comprimé, un rail long peut **flamber**, c'est-à-dire se courber brusquement sur le côté. C'est pourquoi beaucoup de longues structures ont des **joints de dilatation**, des espaces laissés libres.
:::

::: facile
Parfois, la pièce est bloquée entre 2 murs.
Elle reste à la même taille.
Alors elle pousse très fort sur les murs.
:::

# Les formules

## L'allongement d'un solide chauffé

Une longueur $L$ dont la température change de $\Delta\theta$ varie de :

$$\Delta L = \alpha \, L \, \Delta\theta$$

- $L$ est la longueur de départ, en mm ;
- $\Delta\theta$ (« delta thêta ») est la température finale moins la température de départ, en °C ;
- $\alpha$ (« alpha ») est le **coefficient de dilatation linéique** du matériau, en « par °C » ; linéique veut dire « pour une longueur » ;
- $\Delta L$ est la variation de longueur, en mm : positive quand on chauffe, négative quand on refroidit.

Cette loi vient de l'expérience : on l'**admet**. Elle est précise pour un écart de température modéré, car $\alpha$ change un peu avec la température. Par exemple, 1 m d'acier chauffé de 1 °C s'allonge de 0,012 mm.

**Ce que cela représente.**

- **Données.** Une barre d'acier de 1 m, $\alpha = 12 \times 10^{-6}$ par °C, chauffée de 10 °C.
- **Méthode.** On multiplie les trois grandeurs : $\Delta L = \alpha \, L \, \Delta\theta$.
- **Résultat.** $\Delta L = 12 \times 10^{-6} \times 1\,000 \times 10 = 0{,}12$ mm.
- **Interprétation.** L'écart $\Delta\theta$ est le même en degrés Celsius et en kelvins : pas de conversion à faire.

![Coefficients de dilatation linéique et allongement d'une barre de 1 m chauffée de 10 °C : invar 1,2 × 10⁻⁶ par °C, 0,012 mm ; carbure de tungstène 5, 0,05 mm ; acier 12, 0,12 mm ; cuivre 17, 0,17 mm ; aluminium 23, 0,23 mm](img/dil-alpha.svg)

Ce sont des valeurs usuelles : elles changent un peu d'un alliage à l'autre, et l'énoncé ou la fiche du matériau fait foi. L'invar, alliage de fer et de nickel, est choisi parce qu'il se dilate très peu.

::: demonstration Pourquoi l'allongement est proportionnel à la longueur

**Données.** Un petit morceau de barre, de longueur $\ell$, s'allonge de $e$ quand on le chauffe de $\Delta\theta$. On met $n$ morceaux identiques bout à bout ; ils sont libres et à la même température.

**On cherche.** L'allongement $\Delta L$ de la grande barre, de longueur $L$.

**Raisonnement.** Démonstration directe : on additionne les longueurs, puis les allongements, et on forme leur quotient.

**Étape 1, additionner.** Les $n$ longueurs s'ajoutent, et les $n$ allongements aussi :

$$L = n \times \ell \qquad \Delta L = n \times e$$

**Étape 2, former le quotient.** Le nombre $n$ se simplifie :

$$\frac{\Delta L}{L} = \frac{n \times e}{n \times \ell} = \frac{e}{\ell}$$

**Étape 3, utiliser l'expérience.** Le quotient $e / \ell$ ne dépend que du matériau et de l'écart de température. Les mesures montrent qu'il est proportionnel à $\Delta\theta$ ; on note $\alpha$ le coefficient :

$$\frac{\Delta L}{L} = \alpha \, \Delta\theta$$

**Conclusion.** En multipliant par $L$, on obtient $\Delta L = \alpha \, L \, \Delta\theta$, dans l'unité de $L$ : ici le millimètre.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Linear Expansion » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/thermo/thexp.html)

:::

## La nouvelle dimension, trou compris

Un diamètre $D$, plein ou percé, devient $D'$ après l'échauffement :

$$D' = D \, (1 + \alpha \, \Delta\theta)$$

Le nombre $1 + \alpha \, \Delta\theta$ est le même pour toutes les dimensions de la pièce. Par exemple, 100 mm d'acier chauffés de 10 °C deviennent 100,012 mm.

**Ce que cela représente.**

- **Données.** Une plaque d'acier percée d'un trou de 40 mm, chauffée de 40 °C.
- **Méthode.** On ajoute l'agrandissement au diamètre de départ : $D' = D + \alpha \, D \, \Delta\theta$.
- **Résultat.** $D' = 40 \times (1 + 12 \times 10^{-6} \times 40) = 40 \times 1{,}00048 = 40{,}0192$ mm.
- **Interprétation.** Le trou gagne environ 19 µm : il se dilate comme s'il était plein du même métal.

::: demonstration Pourquoi un trou s'agrandit comme le métal

**Données.** Une plaque pleine, d'un seul matériau, de température uniforme et libre. On y trace un cercle de diamètre $D$. Une plaque identique est percée selon ce cercle.

**On cherche.** Le diamètre $D'$ du trou quand la température change de $\Delta\theta$.

**Raisonnement.** Démonstration directe : on étudie d'abord le disque dans la plaque pleine, puis on l'enlève.

**Étape 1, la plaque pleine.** Le diamètre du disque est une longueur de la plaque. Il varie de $\Delta D = \alpha \, D \, \Delta\theta$, donc :

$$D' = D + \Delta D = D \, (1 + \alpha \, \Delta\theta)$$

**Étape 2, retirer le disque.** Le disque et le reste de la plaque s'agrandissent dans la même proportion. Ils restent exactement ajustés, sans se pousser : le disque n'exerce aucune force sur le reste.

**Étape 3, la plaque percée.** Enlever un disque qui n'exerce aucune force ne change pas le reste de la plaque. Le bord du trou garde donc le diamètre du disque.

**Conclusion.** Le trou mesure $D' = D \, (1 + \alpha \, \Delta\theta)$, en mm si $D$ est en mm : il s'agrandit quand on chauffe.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Area Expansion » et « Volume Expansion » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/thermo/thexp2.html)

:::

## La dilatation du volume

La variation relative du volume vaut environ trois fois celle d'une longueur :

$$\Delta V \approx 3 \, \alpha \, V \, \Delta\theta$$

$V$ est le volume de départ et $\Delta V$ sa variation, dans la même unité. Le matériau doit se dilater autant dans toutes les directions, ce qui est le cas des métaux courants.

**Ce que cela représente.**

- **Données.** Un bloc d'acier de 1 dm³, soit 1 000 cm³, chauffé de 50 °C.
- **Méthode.** On triple le coefficient : $\Delta V \approx 3 \, \alpha \, V \, \Delta\theta$.
- **Résultat.** $\Delta V \approx 3 \times 12 \times 10^{-6} \times 1\,000 \times 50 = 1{,}8$ cm³.
- **Interprétation.** Le calcul exact donne 1,801 cm³ : l'approximation suffit largement.

::: demonstration D'où vient le facteur 3

**Données.** Un pavé droit de côtés $a$, $b$ et $c$, de volume $V = a \, b \, c$. On pose $x = \alpha \, \Delta\theta$, un nombre très petit devant 1.

**On cherche.** La variation $\Delta V$ du volume.

**Raisonnement.** Démonstration directe : on multiplie chaque côté par $1 + x$, on développe, puis on néglige les termes minuscules.

:::: calcul Du côté au volume
- [3] Chaque côté est multiplié par $1 + x$, donc le nouveau volume $V'$ vaut :

  $$V' = a(1 + x) \times b(1 + x) \times c(1 + x) = V \, (1 + x)^3$$

- [4] On développe d'abord $(1 + x)^2 = 1 + 2x + x^2$, puis on multiplie par $1 + x$ :

  $$(1 + x)^3 = 1 + 3x + 3x^2 + x^3$$

- [2] On retranche le volume de départ :

  $$\Delta V = V' - V = V \, (3x + 3x^2 + x^3)$$

- [4] Comme $x$ est très petit, $3x^2$ et $x^3$ sont négligeables devant $3x$ : le quotient $3x^2 / 3x$ vaut $x$.
- [1] Il reste $\Delta V \approx 3x \, V$.

::::

**Conclusion.** En remplaçant $x$, on trouve $\Delta V \approx 3 \, \alpha \, V \, \Delta\theta$, dans l'unité de $V$. Un solide de forme quelconque se découpe en petits pavés : le résultat reste le même.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Area Expansion » et « Volume Expansion » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/thermo/thexp2.html)

:::

## La contrainte d'une dilatation empêchée

Une pièce bridée entre deux appuis rigides garde sa longueur. Quand on la chauffe, elle est comprimée par la contrainte :

$$\sigma = E \, \alpha \, \Delta\theta$$

- $\sigma$ (« sigma ») est la contrainte de compression, en MPa ;
- $E$ est le module d'Young du matériau, en MPa : environ 210 000 MPa pour l'acier.

Cette formule suppose des appuis rigides, aucun jeu, une pièce qui reste droite et une contrainte sous la limite élastique. Par exemple, une pièce d'acier bridée chauffée de 1 °C subit 2,52 MPa.

**Ce que cela représente.**

- **Données.** Un rail d'acier bridé, $E = 210\,000$ MPa, chauffé de 30 °C.
- **Méthode.** On multiplie les trois grandeurs : $\sigma = E \, \alpha \, \Delta\theta$.
- **Résultat.** $\sigma = 210\,000 \times 12 \times 10^{-6} \times 30 = 75{,}6$ MPa.
- **Interprétation.** La contrainte ne dépend pas de la longueur. Mais à contrainte égale, un rail long et fin flambe plus facilement qu'un rail court.

::: demonstration De l'allongement empêché à la contrainte

**Données.** Une barre de longueur $L$, bridée sans jeu entre deux appuis rigides, est chauffée de $\Delta\theta$. Elle reste droite et élastique : la loi de Hooke $\sigma = E \, \varepsilon$ s'applique, où $\varepsilon$ est la déformation.

**On cherche.** La contrainte de compression $\sigma$.

**Raisonnement.** Démonstration directe : on imagine deux étapes, laisser la barre s'allonger, puis la ramener à sa longueur.

**Étape 1, libérer la barre.** Sans appui, elle s'allongerait de :

$$\Delta L = \alpha \, L \, \Delta\theta$$

**Étape 2, la ramener à sa longueur.** Les appuis doivent la raccourcir de $\Delta L$. Comme $\Delta L$ est minuscule devant $L$, la déformation à produire vaut :

$$\varepsilon = \frac{\Delta L}{L} = \alpha \, \Delta\theta$$

**Étape 3, appliquer la loi de Hooke.** La longueur $L$ a disparu :

$$\sigma = E \, \varepsilon = E \, \alpha \, \Delta\theta$$

**Conclusion.** La contrainte de compression vaut $E \, \alpha \, \Delta\theta$, en MPa quand $E$ est en MPa. Si l'on refroidit une barre fixée aux deux bouts, elle est tendue au lieu d'être comprimée.

**Source.** [F. Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Thermoélasticité », relation (43) : la déformation est la somme d'une part élastique et de la dilatation](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\alpha$ | coefficient de dilatation linéique, en par °C | acier : $12 \times 10^{-6}$ ; aluminium : $23 \times 10^{-6}$ |
| $L$, $D$ | longueur ou diamètre de départ, en mm | alésage de 50 mm |
| $\theta$, $\Delta\theta$ | température et écart de température, en °C | de 20 °C à 35 °C : 15 °C |
| $\Delta L$, $\Delta D$ | variation de longueur ou de diamètre, en mm | 9 µm pour 50 mm d'acier et 15 °C |
| $V$, $\Delta V$ | volume et sa variation | 1,8 cm³ pour 1 dm³ d'acier et 50 °C |
| $E$ | module d'Young, en MPa | acier : 210 000 MPa |
| $\varepsilon$ | déformation, sans unité | $3{,}6 \times 10^{-4}$ pour un rail bridé chauffé de 30 °C |
| $\sigma$ | contrainte d'une dilatation empêchée, en MPa | 75,6 MPa pour ce rail |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Puissance et<br/>rendement (fil 3)"] --> N["Dilatation<br/>thermique (Tle)"]
    M["Proportionnalité<br/>(maths)"] --> N
    H["Loi de Hooke<br/>(fil 4)"] --> N
    N --> C["Chaleur et<br/>transferts (BUT)"]
    N --> I["Incertitude thermique<br/>de mesure (BUT)"]
    T["Tolérances<br/>(maths)"] --> I
    click P href "../fil-3-energie-puissance/puissance-rendement.md"
    click M href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click H href "../fil-4-matiere-contrainte/hooke-traction.md"
    click C href "chaleur-transferts.md"
    click I href "incertitude-thermique-mesure.md"
    click T href "../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md"
```

Le [fil 3](../fil-3-energie-puissance/puissance-rendement.md) a montré que les pertes d'une machine finissent en chaleur. Ici, cette chaleur change les dimensions des pièces. La relation $\Delta L = \alpha L \Delta\theta$ est une [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) ; bloquée, la dilatation rejoint la [loi de Hooke](../fil-4-matiere-contrainte/hooke-traction.md) du fil 4.

Au BUT, le cours [chaleur et transferts](chaleur-transferts.md) explique d'où vient l'écart de température et combien de temps il dure. L'[incertitude thermique de mesure](incertitude-thermique-mesure.md) chiffre son effet sur le contrôle des [tolérances](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md).

# Exemple travaillé

**Un alésage de 50 mm est contrôlé dans un atelier à 35 °C.** Le dessin indique « Ø 50 H7 » : H7 est un code normalisé de tolérance. Il impose ici un diamètre de 50,000 à 50,025 mm. Cette cote est définie à 20 °C, la température de référence des mesures de dimensions (norme ISO 1).

La pièce est en acier, $\alpha = 12 \times 10^{-6}$ par °C. Elle est à 35 °C partout, et l'instrument de mesure est resté à 20 °C. On cherche l'erreur due à la chaleur.

**Étape 1, l'écart de température.**

$$\Delta\theta = 35 - 20 = 15 \text{ °C}$$

**Étape 2, l'agrandissement du diamètre.**

$$\Delta D = \alpha \, D \, \Delta\theta = 12 \times 10^{-6} \times 50 \times 15 = 0{,}009 \text{ mm} = 9 \text{ µm}$$

**Étape 3, la comparaison avec la tolérance.** La tolérance mesure 25 µm : $9 / 25 = 0{,}36$. La dilatation représente 36 % de la tolérance.

À 35 °C, l'alésage est 9 µm plus grand qu'à 20 °C. Une pièce bonne, près du maximum, peut être refusée. Une pièce trop petite peut être acceptée. Deux parades existent : amener la pièce et l'instrument à 20 °C, ou retrancher 9 µm à la lecture.

![Écart de diamètre d'un alésage Ø 50 en acier mesuré au-dessus de 20 °C : ΔD = 0,6 µm par °C × (θ − 20) ; à 35 °C, ΔD = 9 µm, soit 36 % de la tolérance de 25 µm](img/dil-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** L'agrandissement du diamètre croît de 0,6 µm par degré au-dessus de 20 °C.
- **Le point orange.** À 35 °C, il vaut 9 µm.
- **Les tirets rouges.** La tolérance H7 mesure 25 µm : un écart d'environ 42 °C suffirait à la dépasser.
- **Interprétation.** Sauf indication contraire, les cotes d'un dessin sont définies à 20 °C : une mesure faite à une autre température se corrige.

# Pièges classiques

> **Piège classique** : croire qu'un trou se referme quand le métal chauffe. **Copie fautive :** « le métal gonfle vers l'intérieur, le trou de 40 mm passe à 39,98 mm ». **Diagnostic :** la dilatation multiplie toutes les longueurs par le même nombre. **Correction :** le trou s'agrandit, à 40,0192 mm pour 40 °C de plus.

> **Piège n°2** : convertir un écart de température en kelvins. **Copie fautive :** « $\Delta\theta = 15 + 273 = 288$ K ». **Diagnostic :** le décalage de 273 disparaît dans une différence. **Correction :** un écart de 15 °C est un écart de 15 K. La conversion ne sert que pour une température, par exemple dans la loi du gaz parfait.

> **Piège n°3** : dilater une seule des deux pièces d'un ajustement. **Copie fautive :** « le trou d'aluminium de 62 mm gagne 0,086 mm pour 60 °C, donc le serrage diminue de 0,086 mm ». **Diagnostic :** la bague d'acier s'est agrandie aussi, de 0,045 mm. **Correction :** seule compte la différence, 0,041 mm.

> **Piège n°4** : mélanger les mètres et les millimètres. **Copie fautive :** « rail de 2 m : $\Delta L = 12 \times 10^{-6} \times 2 \times 30 = 0{,}00072$ mm ». **Diagnostic :** l'allongement sort dans l'unité de la longueur, ici le mètre. **Correction :** 0,00072 m valent 0,72 mm ; en partant de 2 000 mm, on trouve directement 0,72 mm.

> **Piège n°5** : calculer une contrainte pour une pièce libre. **Copie fautive :** « la barre posée sur l'établi chauffe de 30 °C, elle subit 75,6 MPa ». **Diagnostic :** rien n'empêche cette barre de s'allonger. **Correction :** une pièce libre, chauffée partout pareil, s'allonge sans contrainte. La formule $\sigma = E \, \alpha \, \Delta\theta$ demande une pièce bridée sans jeu.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le profilé au soleil

**Difficulté : 1/5**

Un profilé d'aluminium (une barre de section constante) de 1,5 m, posé librement près d'une verrière, passe de 20 °C à 35 °C dans la journée. On donne $\alpha_{\text{alu}} = 23 \times 10^{-6}$ par °C et $\alpha_{\text{acier}} = 12 \times 10^{-6}$ par °C.

1. Calculer l'allongement du profilé.
2. Calculer l'allongement d'un profilé d'acier de même longueur dans les mêmes conditions.

**Solution**

1. **Aluminium.** $\Delta L = \alpha \, L \, \Delta\theta = 23 \times 10^{-6} \times 1\,500 \times 15 \approx 0{,}52$ mm.
2. **Acier.** $\Delta L = 12 \times 10^{-6} \times 1\,500 \times 15 = 0{,}27$ mm, presque deux fois moins.

::: demonstration

**Données.** $L = 1\,500$ mm ; $\Delta\theta = 35 - 20 = 15$ °C ; $\alpha_{\text{alu}} = 23 \times 10^{-6}$ par °C ; $\alpha_{\text{acier}} = 12 \times 10^{-6}$ par °C.

**On cherche.** L'allongement $\Delta L$ de chaque profilé.

**Raisonnement.** Démonstration directe : on applique $\Delta L = \alpha L \Delta\theta$ à chaque matériau.

**Étape 1, aluminium.**

$$\Delta L = \alpha \, L \, \Delta\theta = 23 \times 10^{-6} \times 1\,500 \times 15 \approx 0{,}52 \text{ mm}$$

**Étape 2, acier.** Le même calcul avec $\alpha_{\text{acier}}$ donne $12 \times 10^{-6} \times 1\,500 \times 15 = 0{,}27$ mm.

**Conclusion.** Le profilé d'aluminium s'allonge d'environ 0,52 mm, celui d'acier de 0,27 mm.

:::

```python run
LENGTH_MM = 1500
TEMPERATURE_RISE = 35 - 20
ALPHAS = {"aluminium": 23e-6, "acier": 12e-6}


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


for material, alpha in ALPHAS.items():
    elongation = alpha * LENGTH_MM * TEMPERATURE_RISE
    print(f"{material} : allongement {fr(elongation)} mm")
```

![Exercice 1 : allongement d'un profilé de 1,5 m en fonction de l'échauffement ; droite de l'aluminium, 0,52 mm pour 15 °C ; droite de l'acier, 0,27 mm pour 15 °C](img/dil-profile.svg)

**Sur le graphe.**

- **Les deux droites.** L'allongement est proportionnel à l'échauffement ; la pente vaut $\alpha L$.
- **Les deux points.** À 15 °C d'échauffement : 0,52 mm pour l'aluminium, 0,27 mm pour l'acier.
- **Interprétation.** La droite de l'aluminium monte presque deux fois plus vite : son coefficient est presque double.

## Exercice 2 — Le rail bridé

**Difficulté : 2/5**

Un rail de guidage en acier de 2 m est fixé sans jeu entre deux montants supposés rigides. À 20 °C, il n'est pas comprimé. L'atelier passe de 20 °C à 50 °C. On donne $\alpha = 12 \times 10^{-6}$ par °C et $E = 210\,000$ MPa.

1. De combien le rail s'allongerait-il s'il était libre ?
2. Bridé, quelle contrainte de compression subit-il ?
3. Comparer cette contrainte à la limite élastique de l'acier du rail, un S235 : 235 MPa. Quel écart de température l'atteindrait ?

**Solution**

1. **Rail libre.** $\Delta L = \alpha \, L \, \Delta\theta = 12 \times 10^{-6} \times 2\,000 \times 30 = 0{,}72$ mm.

2. **Rail bridé.** $\sigma = E \, \Delta L / L = 210\,000 \times 0{,}72 / 2\,000 = 75{,}6$ MPa.

3. **Comparaison.** $75{,}6 / 235 \approx 0{,}32$ : presque un tiers de la limite élastique, créé par la seule chaleur. Chaque degré ajoute $E \, \alpha = 2{,}52$ MPa : la limite serait atteinte pour $\Delta\theta = 235 / 2{,}52 \approx 93$ °C, soit un rail à 113 °C.

   Un rail long et fin peut flamber bien avant. Ce contrôle est vu au BUT, dans le cours sur le [flambement](../../resistance-des-materiaux/fil-4-stabilite-energie/flambement.md).

::: demonstration

**Données.** $L = 2\,000$ mm ; $\Delta\theta = 50 - 20 = 30$ °C ; $\alpha = 12 \times 10^{-6}$ par °C ; $E = 210\,000$ MPa ; $R_e = 235$ MPa.

**On cherche.** L'allongement libre $\Delta L$, la contrainte $\sigma$ du rail bridé et le rapport $\sigma / R_e$.

**Raisonnement.** Démonstration directe : des données au résultat, par la loi de dilatation, puis la loi de Hooke.

:::: calcul Allongement libre
- [3] L'allongement vaut :

  $$\Delta L = \alpha \, L \, \Delta\theta$$

- [4] $12 \times 10^{-6} \times 2\,000 \times 30 = 0{,}72$ mm.
- [1] Libre, le rail s'allongerait de 0,72 mm.

::::

:::: calcul Contrainte du rail bridé
- [3] Bridé, l'allongement empêché devient une contrainte :

  $$\sigma = E \, \frac{\Delta L}{L} = E \, \alpha \, \Delta\theta$$

- [4] $210\,000 \times 12 \times 10^{-6} = 2{,}52$ MPa par °C, et $2{,}52 \times 30 = 75{,}6$ MPa.
- [2] Rapport à la limite élastique : $75{,}6 / 235 \approx 0{,}32$.
- [1] Le rail subit 75,6 MPa de compression, environ 32 % de sa limite élastique.

::::

**Conclusion.** Libre, le rail s'allongerait de 0,72 mm. Bridé, il subit 75,6 MPa, soit environ 32 % de sa limite élastique ; elle serait atteinte vers 93 °C d'écart.

:::

```python run
ALPHA = 12e-6                   # α, acier, par °C
YOUNG_MODULUS = 210000          # E, en MPa
LENGTH = 2000                   # L, en mm
TEMPERATURE_RISE = 50 - 20      # Δθ, en °C
YIELD_STRENGTH = 235            # Re de l'acier S235, en MPa


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


free_elongation = ALPHA * LENGTH * TEMPERATURE_RISE
stress_per_degree = YOUNG_MODULUS * ALPHA
stress = stress_per_degree * TEMPERATURE_RISE
yield_ratio = stress / YIELD_STRENGTH
yield_temperature_rise = YIELD_STRENGTH / stress_per_degree
print(f"allongement libre : {fr(free_elongation)} mm")
print(f"contrainte : {fr(stress, 1)} MPa, soit ≈ {100 * yield_ratio:.0f} % de Re")
print(f"Re atteinte pour Δθ ≈ {yield_temperature_rise:.0f} °C")
```

![Contrainte dans un rail d'acier bridé chauffé : σ = E α Δθ = 2,52 MPa par °C ; pour Δθ = 30 °C, σ = 75,6 MPa ; la limite élastique d'un acier S235, 235 MPa, serait atteinte pour Δθ ≈ 93 °C](img/dil-graphe-ex1.svg)

**Sur le graphe.**

- **La droite bleue.** La contrainte croît de 2,52 MPa par degré d'écart.
- **Le point orange.** À 30 °C d'écart, 75,6 MPa.
- **Les tirets rouges.** La limite élastique du S235, atteinte vers 93 °C.
- **Interprétation.** Une structure longue doit pouvoir s'allonger : on prévoit des trous de fixation allongés ou des joints de dilatation.

## Exercice 3 — Corriger une mesure faite à chaud

**Difficulté : 3/5**

On contrôle des alésages de 50 mm en acier, comme dans l'exemple travaillé : $\alpha = 12 \times 10^{-6}$ par °C. La tolérance, définie à 20 °C, va de 50,000 à 50,025 mm. Les pièces sont à 35 °C. L'instrument est resté à 20 °C : il donne le vrai diamètre à chaud.

1. La pièce A est lue à 50,021 mm. Quelle est sa cote à 20 °C ? Est-elle conforme ?
2. La pièce B est lue à 50,028 mm. Faut-il la refuser ?
3. On remplace l'instrument par un tampon en acier, un cylindre de diamètre connu que l'on présente dans le trou. Il est lui aussi à 35 °C. Faut-il encore corriger ?

**Solution**

1. **Pièce A.** La dilatation vaut 9 µm (exemple travaillé). À 20 °C : $50{,}021 - 0{,}009 = 50{,}012$ mm, conforme.

2. **Pièce B.** À 20 °C : $50{,}028 - 0{,}009 = 50{,}019$ mm. La pièce B est conforme : la refuser sur la mesure brute serait une erreur.

3. **Tampon.** Non. Le tampon et la pièce sont en acier, à la même température : ils se dilatent dans la même proportion. L'écart entre eux reste presque exactement celui de 20 °C. On retient la règle : même température pour tout ce que l'on compare. Un tampon d'un autre matériau demanderait une correction.

::: demonstration

**Données.** $D = 50$ mm ; $\Delta\theta = 15$ °C ; $\alpha = 12 \times 10^{-6}$ par °C ; diamètres lus à 35 °C, notés $D_{35}$ : 50,021 et 50,028 mm.

**On cherche.** Les cotes $D_{20}$ des pièces A et B à 20 °C, et leur conformité.

**Raisonnement.** Démonstration directe : on retranche la dilatation calculée par la loi de dilatation, puis on compare aux limites de la tolérance.

:::: calcul Correction des lectures
- [3] La cote à 20 °C vaut la lecture moins la dilatation :

  $$D_{20} = D_{35} - \alpha \, D \, \Delta\theta$$

- [4] $\alpha \, D \, \Delta\theta = 12 \times 10^{-6} \times 50 \times 15 = 0{,}009$ mm.
- [4] Pièce A : $50{,}021 - 0{,}009 = 50{,}012$ mm ; pièce B : $50{,}028 - 0{,}009 = 50{,}019$ mm.
- [1] Les deux cotes à 20 °C sont entre 50,000 et 50,025 mm.

::::

**Tampon.** Un tampon en acier de même diamètre gagne lui aussi $0{,}009$ mm à 35 °C : l'écart entre pièce et tampon est le même qu'à 20 °C.

**Conclusion.** À 20 °C, les pièces A et B mesurent 50,012 et 50,019 mm. Les deux sont conformes, alors que B semblait hors tolérance à chaud.

:::

```python run
ALPHA = 12e-6                   # α, acier, par °C
DIAMETER = 50                   # D, en mm
TEMPERATURE_RISE = 35 - 20      # Δθ, en °C
LOWER_LIMIT = 50.000            # plus petit diamètre à 20 °C, en mm
UPPER_LIMIT = 50.025            # plus grand diamètre à 20 °C, en mm
READINGS = (("A", 50.021), ("B", 50.028))   # lectures à 35 °C, en mm


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


correction = ALPHA * DIAMETER * TEMPERATURE_RISE
for part, reading in READINGS:
    size_at_20 = reading - correction
    within = LOWER_LIMIT <= size_at_20 <= UPPER_LIMIT
    verdict = "conforme" if within else "non conforme"
    print(f"pièce {part} : lue {fr(reading)}, "
          f"à 20 °C {fr(size_at_20)} mm -> {verdict}")
```

![Correction des mesures faites à 35 °C : chaque diamètre est diminué de 9 µm ; la pièce A, lue 50,021 mm, vaut 50,012 mm à 20 °C ; la pièce B, lue 50,028 mm hors tolérance, vaut 50,019 mm à 20 °C et est conforme ; tolérance de 50,000 à 50,025 mm](img/dil-graphe-ex2.svg)

**Sur le schéma.**

- **Les points rouges.** Les lectures à 35 °C ; B tombe hors de la bande verte.
- **Les flèches violettes.** La correction de 9 µm ramène chaque lecture à 20 °C.
- **Les points bleus.** Les cotes à 20 °C : toutes deux dans la tolérance.
- **Interprétation.** Sans correction, on aurait mis au rebut une pièce bonne.

## Exercice 4 — Le joint de dilatation d'un châssis de convoyeur

**Difficulté : 3/5**

Le châssis d'acier d'un convoyeur extérieur mesure 30 m. Il est monté à 15 °C. Sur l'année, sa température varie de −5 °C à 35 °C. On donne $\alpha = 12 \times 10^{-6}$ par °C. Une extrémité est fixe ; l'autre glisse dans un joint de dilatation.

1. Calculer l'allongement du châssis entre son montage et la plus forte chaleur.
2. Calculer son raccourcissement entre son montage et le plus grand froid.
3. Quelle course totale (la distance entre ses deux positions extrêmes) le joint doit-il permettre ?

**Solution**

1. **Été.** $\Delta L = \alpha \, L \, \Delta\theta = 12 \times 10^{-6} \times 30\,000 \times 20 = 7{,}2$ mm.
2. **Hiver.** $\Delta L = 12 \times 10^{-6} \times 30\,000 \times (-20) = -7{,}2$ mm.
3. **Course.** De −7,2 mm à +7,2 mm, soit 14,4 mm : le joint doit glisser de ±7,2 mm autour de sa position de montage.

::: demonstration

**Données.** $L = 30\,000$ mm ; $\alpha = 12 \times 10^{-6}$ par °C ; montage à 15 °C ; températures extrêmes −5 °C et 35 °C.

**On cherche.** Les variations de longueur extrêmes et la course du joint.

**Raisonnement.** Démonstration directe : on applique $\Delta L = \alpha L \Delta\theta$ avec un écart compté depuis la température de montage, positif à chaud et négatif à froid.

**Étape 1, plus forte chaleur.** $\Delta\theta = 35 - 15 = 20$ °C :

$$\Delta L = \alpha \, L \, \Delta\theta = 12 \times 10^{-6} \times 30\,000 \times 20 = 7{,}2 \text{ mm}$$

**Étape 2, plus grand froid.** $\Delta\theta = -5 - 15 = -20$ °C, donc $\Delta L = -7{,}2$ mm.

**Étape 3, course.** Le joint passe de −7,2 mm à +7,2 mm : sa course vaut $7{,}2 + 7{,}2 = 14{,}4$ mm, ce qui est aussi $\alpha L \times 40$ °C.

**Conclusion.** Le châssis s'allonge de 7,2 mm l'été et raccourcit de 7,2 mm l'hiver. Le joint doit offrir une course de 14,4 mm, centrée sur la position de montage.

:::

```python run
LENGTH_MM = 30_000
ALPHA = 12e-6
MOUNTING_C = 15
EXTREMES_C = (-5, 35)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


changes = [ALPHA * LENGTH_MM * (t - MOUNTING_C) for t in EXTREMES_C]
for temperature, change in zip(EXTREMES_C, changes):
    print(f"à {temperature} °C : variation {fr(change)} mm")
print(f"course du joint : {fr(max(changes) - min(changes))} mm")
```

![Exercice 4 : variation de longueur du châssis de 30 m en fonction de la température, droite qui passe par 0 à 15 °C ; −7,2 mm à −5 °C et +7,2 mm à 35 °C ; course du joint 14,4 mm](img/dil-convoyeur.svg)

**Sur le graphe.**

- **La droite bleue.** Elle passe par zéro à la température de montage, 15 °C.
- **Les deux points.** −7,2 mm au plus froid, +7,2 mm au plus chaud.
- **Interprétation.** Monter le châssis à une température proche du milieu de la plage partage la course du joint en deux moitiés égales.

## Exercice 5 — Un roulement dans un carter en aluminium

**Difficulté : 4/5**

La bague extérieure d'acier d'un roulement, de Ø 62 mm, est montée serrée dans l'alésage d'un carter en aluminium. À 20 °C, le serrage vaut 0,02 mm : c'est le diamètre de la bague moins celui de l'alésage, mesurés avant montage. On donne $\alpha_{\text{alu}} = 23 \times 10^{-6}$ par °C et $\alpha_{\text{acier}} = 12 \times 10^{-6}$ par °C. Le carter et la bague restent à la même température.

1. Quand la température monte de $\Delta\theta$, de combien le serrage diminue-t-il ?
2. À quelle température le serrage s'annule-t-il ?
3. En service, l'ensemble est à 80 °C. Que se passe-t-il ?

**Solution**

1. **Écart de dilatation.** L'alésage gagne $23 \times 10^{-6} \times 62 \times \Delta\theta$, la bague $12 \times 10^{-6} \times 62 \times \Delta\theta$. Le serrage diminue de la différence : $11 \times 10^{-6} \times 62 \times \Delta\theta = 6{,}82 \times 10^{-4} \, \Delta\theta$ mm.
2. **Serrage nul.** $\Delta\theta = 0{,}02 / (6{,}82 \times 10^{-4}) \approx 29{,}3$ °C, soit vers 49 °C.
3. **À 80 °C.** Le serrage diminue de $6{,}82 \times 10^{-4} \times 60 \approx 0{,}041$ mm : il devient un jeu d'environ 0,021 mm. La bague peut tourner dans le carter et l'user. Il faut un serrage de départ d'au moins 0,041 mm, ou un fourreau d'acier fixé dans le carter pour recevoir le roulement.

::: demonstration

**Données.** $D = 62$ mm ; serrage à 20 °C : $s_0 = 0{,}02$ mm ; $\alpha_{\text{alu}} = 23 \times 10^{-6}$ par °C ; $\alpha_{\text{acier}} = 12 \times 10^{-6}$ par °C ; service à 80 °C.

**On cherche.** La loi du serrage en fonction de l'échauffement, la température où il s'annule, puis l'état du montage à 80 °C.

**Raisonnement.** Démonstration directe : le serrage est la différence entre le diamètre de la bague et celui de l'alésage ; on soustrait leurs deux dilatations.

:::: calcul Loi du serrage
- [3] Les deux diamètres partent presque de $D$. La bague, plus dilatée, augmente le serrage ; l'alésage, plus dilaté, le diminue :

  $$s = s_0 + \alpha_{\text{acier}} \, D \, \Delta\theta - \alpha_{\text{alu}} \, D \, \Delta\theta$$

- [4] On met $D \, \Delta\theta$ en facteur :

  $$s = s_0 - (\alpha_{\text{alu}} - \alpha_{\text{acier}}) \, D \, \Delta\theta$$

- [1] Avec les nombres, $s = 0{,}02 - 6{,}82 \times 10^{-4} \, \Delta\theta$, en mm : c'est une fonction affine décroissante de $\Delta\theta$.

::::

**Serrage nul.** On résout $s = 0$ :

$$\Delta\theta = \frac{s_0}{(\alpha_{\text{alu}} - \alpha_{\text{acier}}) \, D} = \frac{0{,}02}{11 \times 10^{-6} \times 62} \approx 29{,}3 \text{ °C}$$

**À 80 °C.** $\Delta\theta = 60$ °C, donc $s = 0{,}02 - 6{,}82 \times 10^{-4} \times 60 \approx -0{,}021$ mm : le serrage négatif est un jeu.

**Conclusion.** Le serrage disparaît vers 49 °C ; à 80 °C, il laisse place à un jeu d'environ 0,021 mm, et la bague n'est plus tenue.

:::

```python run
DIAMETER_MM = 62
INITIAL_FIT_MM = 0.02
ALPHA_ALU = 23e-6
ALPHA_STEEL = 12e-6
START_C = 20
SERVICE_C = 80


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


loss_per_degree = (ALPHA_ALU - ALPHA_STEEL) * DIAMETER_MM
zero_rise = INITIAL_FIT_MM / loss_per_degree
fit_service = INITIAL_FIT_MM - loss_per_degree * (SERVICE_C - START_C)
print(f"perte de serrage : {fr(loss_per_degree * 1e4, 2)} × 10^-4 mm par °C")
print(f"serrage nul : échauffement de {fr(zero_rise, 1)} °C, "
      f"soit {fr(START_C + zero_rise, 1)} °C")
print(f"à {SERVICE_C} °C : serrage {fr(fit_service)} mm (négatif = jeu)")
```

![Exercice 5 : serrage de la bague dans le carter en fonction de la température ; 0,02 mm à 20 °C, nul vers 49,3 °C, jeu de 0,021 mm à 80 °C](img/dil-carter.svg)

**Sur le graphe.**

- **La droite rouge.** Le serrage baisse de 6,82 × 10⁻⁴ mm par degré, parce que l'aluminium se dilate plus que l'acier.
- **Le passage par zéro.** Vers 49 °C, la bague n'est plus serrée.
- **Interprétation.** Sous l'axe, le serrage devient un jeu : à 80 °C, la bague a environ 0,021 mm de jeu dans son logement.

## Exercice 6 — Le montage par retrait

**Difficulté : 4/5**

Une couronne en acier doit être montée sur un arbre de Ø 80,00 mm avec un serrage de 0,04 mm. Son alésage mesure donc 79,96 mm à 20 °C. Pour l'enfiler sans forcer, on veut un jeu de montage de 0,10 mm. On chauffe la couronne seule : l'arbre reste à 20 °C. On donne $\alpha = 12 \times 10^{-6}$ par °C.

![Montage par retrait : la couronne d'acier, d'alésage 79,96 mm, est chauffée pour s'agrandir au-delà de l'arbre de Ø 80 mm ; elle glisse sur l'arbre avec un jeu de 0,10 mm, puis serre de 0,04 mm en refroidissant](img/dil-montage.svg)

1. De combien l'alésage doit-il s'agrandir ?
2. De combien faut-il chauffer la couronne ? À quelle température ?
3. À quelle température l'alésage égale-t-il juste le diamètre de l'arbre ?

**Solution**

1. **Agrandissement.** Il faut rattraper le serrage puis créer le jeu : $\Delta D = 0{,}04 + 0{,}10 = 0{,}14$ mm.

2. **Température.** $\Delta\theta = \Delta D / (\alpha \, D) = 0{,}14 / (12 \times 10^{-6} \times 79{,}96) \approx 146$ °C : on chauffe la couronne à environ $20 + 146 = 166$ °C.

   En pratique, on chauffe un peu plus, car la couronne refroidit pendant qu'on la porte. Mais on reste sous la température maximale indiquée pour son acier : trop chauffé, un acier durci par trempe perd une partie de sa dureté.

3. **Contact.** $\Delta\theta = 0{,}04 / (12 \times 10^{-6} \times 79{,}96) \approx 42$ °C, soit environ 62 °C.

::: demonstration

**Données.** Alésage à 20 °C : $D = 79{,}96$ mm ; arbre : $d = 80{,}00$ mm ; jeu voulu : $j = 0{,}10$ mm ; $\alpha = 12 \times 10^{-6}$ par °C.

**On cherche.** L'agrandissement $\Delta D$, l'écart de température $\Delta\theta$ et la température de chauffe.

**Raisonnement.** Démonstration directe : des données au résultat, en isolant $\Delta\theta$ dans la loi de dilatation.

:::: calcul Agrandissement nécessaire
- [3] L'alésage doit dépasser l'arbre du jeu voulu :

  $$\Delta D = (d - D) + j$$

- [4] $(80{,}00 - 79{,}96) + 0{,}10 = 0{,}04 + 0{,}10 = 0{,}14$ mm.
- [1] L'alésage doit s'agrandir de 0,14 mm.

::::

:::: calcul Température de chauffe
- [3] La loi de dilatation donne $\Delta D = \alpha \, D \, \Delta\theta$ ; on divise les deux membres par $\alpha \, D$, non nul :

  $$\Delta\theta = \frac{\Delta D}{\alpha \, D}$$

- [4] $\alpha \, D = 12 \times 10^{-6} \times 79{,}96 = 9{,}5952 \times 10^{-4} \approx 9{,}60 \times 10^{-4}$ mm par °C, et $\Delta\theta = 0{,}14 / (9{,}5952 \times 10^{-4}) \approx 145{,}9$ °C.
- [2] Température : $20 + 145{,}9 \approx 166$ °C.
- [4] Contact juste : $\Delta\theta = 0{,}04 / (9{,}5952 \times 10^{-4}) \approx 41{,}7$ °C, soit $20 + 41{,}7 \approx 62$ °C.
- [1] Il faut chauffer la couronne à environ 166 °C. L'alésage égale l'arbre vers 62 °C.

::::

**Conclusion.** L'alésage doit gagner 0,14 mm : on chauffe la couronne d'environ 146 °C, jusqu'à 166 °C. Il égale l'arbre dès 62 °C environ.

:::

```python run
ALPHA = 12e-6                   # α, acier, par °C
BORE = 79.96                    # D, diamètre de l'alésage à 20 °C, en mm
SHAFT = 80.00                   # diamètre de l'arbre, en mm
CLEARANCE = 0.10                # jeu de montage voulu, en mm
REFERENCE_TEMPERATURE = 20      # en °C


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


interference = SHAFT - BORE
growth = interference + CLEARANCE
growth_per_degree = ALPHA * BORE
heating = growth / growth_per_degree
contact_heating = interference / growth_per_degree
heating_temperature = REFERENCE_TEMPERATURE + heating
contact_temperature = REFERENCE_TEMPERATURE + contact_heating
print(f"agrandissement : {fr(growth)} mm")
print(f"chauffer de ≈ {heating:.0f} °C, soit ≈ {heating_temperature:.0f} °C")
print(f"contact juste à ≈ {contact_temperature:.0f} °C")
```

![Diamètre de l'alésage de la couronne en fonction de la température : 79,96 mm à 20 °C, croissance de ≈ 0,96 µm par °C ; il égale le diamètre de l'arbre, 80,00 mm, à ≈ 62 °C, et atteint 80,10 mm, jeu de 0,10 mm, à ≈ 166 °C](img/dil-graphe-ex3.svg)

**Sur le graphe.**

- **La droite rouge.** Le diamètre de l'alésage croît de ≈ 0,96 µm par degré.
- **Le point noir.** Vers 62 °C, l'alésage égale l'arbre : c'est la limite entre serrage et jeu.
- **Le point violet.** Vers 166 °C, le jeu atteint 0,10 mm : on peut monter la couronne.
- **Interprétation.** En refroidissant sur l'arbre, la couronne voudrait revenir à 79,96 mm. L'arbre l'en empêche : sous 62 °C, elle le serre, et le serrage prévu de 0,04 mm est atteint à 20 °C.

## Exercice 7 — Le jeu de pose d'un rail de pont roulant (exercice pivot : ni trop serré, ni trop ouvert)

**Difficulté : 5/5**

On pose, à 10 °C, un tronçon de rail d'acier de 12 m entre deux butées fixes, supposées rigides. En service, le rail peut atteindre 45 °C l'été et descendre à −10 °C l'hiver. On donne $\alpha = 12 \times 10^{-6}$ par °C et $E = 210\,000$ MPa.

On laisse, à la pose, un jeu total $j$ : c'est la somme des espaces laissés aux deux bouts du rail. Le cahier des charges impose deux exigences :

- la contrainte de compression du rail ne dépasse pas 60 MPa ;
- le jeu total ne dépasse jamais 5 mm, sinon les galets (les roues) du pont roulant cognent au passage.

![Exercice 7 : rail d'acier de 12 m posé à 10 °C entre deux butées fixes, avec un jeu j ; l'été, à 45 °C, le rail s'allonge et peut buter ; l'hiver, à −10 °C, il raccourcit et le jeu s'ouvre](img/dil-pont-roulant.svg)

**Rappel.** [Fonctions affines](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : une fonction $x \mapsto a x + b$ avec $a > 0$ est croissante ; sa représentation est une droite de pente $a$.

**Rappel.** [Loi de Hooke](../fil-4-matiere-contrainte/hooke-traction.md) : si l'on raccourcit de $e$ une barre de longueur $L$, sa contrainte de compression vaut $\sigma = E \, e / L$.

**Rappel.** [Équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) : pour isoler une inconnue, on fait la même opération des deux côtés de l'égalité. Dans une inégalité, multiplier par un nombre négatif en change le sens.

1. Sans jeu ($j = 0$), calculer la contrainte du rail à 45 °C. Est-ce acceptable ?
2. Avec un jeu $j$, le rail s'allonge librement jusqu'à toucher les butées, puis il est comprimé. Montrer qu'à 45 °C, $\sigma = E \left(\alpha \times 35 - j / L\right)$. En déduire le jeu minimal.
3. Calculer le jeu à −10 °C en fonction de $j$. En déduire le jeu maximal.
4. Choisir un jeu de pose en millimètres entiers et vérifier les deux exigences.

**Solution**

1. **Sans jeu.** $\sigma = 210\,000 \times 12 \times 10^{-6} \times 35 = 88{,}2$ MPa : plus que 60 MPa, refusé.
2. **Jeu minimal.** L'allongement libre vaut $\alpha L \times 35 = 5{,}04$ mm. Seule la part qui dépasse $j$ est empêchée : $\sigma = E (\alpha L \times 35 - j) / L$, ce qui est bien $E (\alpha \times 35 - j / L)$.

   La condition $\sigma \le 60$ MPa donne $j \ge 5{,}04 - 60 \times 12\,000 / 210\,000 = 1{,}611…$ mm. On arrondit par excès : il faut au moins 1,62 mm.
3. **Jeu maximal.** À −10 °C, le rail raccourcit de $\alpha L \times 20 = 2{,}88$ mm : le jeu vaut $j + 2{,}88$ mm. Il reste sous 5 mm si $j \le 2{,}12$ mm.
4. **Choix.** $j = 2$ mm : $\sigma = 210\,000 \times (5{,}04 - 2) / 12\,000 = 53{,}2$ MPa et jeu d'hiver $2 + 2{,}88 = 4{,}88$ mm.

**Décision : poser le rail à 10 °C avec un jeu total de 2 mm. Il subit 53,2 MPa au plus l'été, et le jeu atteint 4,88 mm au plus l'hiver.**

::: demonstration

**Données.** $L = 12\,000$ mm ; pose à 10 °C ; extrêmes 45 °C et −10 °C ; $\alpha = 12 \times 10^{-6}$ par °C ; $E = 210\,000$ MPa ; $\sigma \le 60$ MPa ; jeu ≤ 5 mm.

**On cherche.** L'intervalle des jeux de pose qui tiennent les deux exigences, puis un jeu en millimètres entiers.

**Raisonnement.** Démonstration directe : on écrit la contrainte d'été et le jeu d'hiver comme des fonctions affines de $j$, puis on encadre $j$ par les deux exigences.

:::: calcul L'été : jeu minimal
- [3] Les butées laissent passer $j$, donc l'allongement empêché vaut $\alpha \, L \, \Delta\theta - j$. La loi de Hooke donne :

  $$\sigma = E \, \frac{\alpha \, L \, \Delta\theta - j}{L} = E \left(\alpha \, \Delta\theta - \frac{j}{L}\right)$$

- [4] $\sigma$ diminue quand $j$ augmente. On isole $j$ dans $\sigma \le \sigma_{\max}$, avec $\sigma_{\max} = 60$ MPa :

  $$j \ge \alpha \, L \, \Delta\theta - \frac{\sigma_{\max} \, L}{E}$$

- [4] $\alpha \, L \, \Delta\theta = 12 \times 10^{-6} \times 12\,000 \times 35 = 5{,}04$ mm et $60 \times 12\,000 / 210\,000 = 3{,}428…$ mm.
- [1] Il faut $j \ge 1{,}611…$ mm : au moins 1,62 mm, arrondi par excès.

::::

:::: calcul L'hiver : jeu maximal
- [3] Le rail raccourcit de $\alpha \, L \times 20$, et le jeu s'ouvre d'autant : il vaut $j + \alpha \, L \times 20$.
- [4] $12 \times 10^{-6} \times 12\,000 \times 20 = 2{,}88$ mm, et $j + 2{,}88 \le 5$ donne $j \le 5 - 2{,}88$.
- [1] Il faut $j \le 2{,}12$ mm.

::::

**Sans jeu.** Avec $j = 0$ :

$$\sigma = E \, \alpha \, \Delta\theta = 210\,000 \times 12 \times 10^{-6} \times 35 = 88{,}2 \text{ MPa}$$

**Choix.** Le seul jeu entier entre 1,62 et 2,12 mm est $j = 2$ mm. L'été, $\sigma = 210\,000 \times 3{,}04 / 12\,000 = 53{,}2$ MPa ; l'hiver, le jeu vaut 4,88 mm.

**Conclusion.** Un jeu de pose de 2 mm respecte les deux exigences : 53,2 MPa de compression au plus et 4,88 mm de jeu au plus. La marge est étroite : si l'on pose le rail à une autre température que 10 °C, il faut recalculer le jeu.

:::

```python run
from math import ceil

LENGTH_MM = 12_000
ALPHA = 12e-6
YOUNG_MPA = 210_000
MOUNTING_C = 10
SUMMER_C = 45
WINTER_C = -10
MAX_STRESS_MPA = 60
MAX_GAP_MM = 5


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


summer_growth = ALPHA * LENGTH_MM * (SUMMER_C - MOUNTING_C)
winter_shrink = ALPHA * LENGTH_MM * (MOUNTING_C - WINTER_C)
print(f"sans jeu : {fr(YOUNG_MPA * summer_growth / LENGTH_MM, 1)} MPa")
gap_min = summer_growth - MAX_STRESS_MPA * LENGTH_MM / YOUNG_MPA
gap_max = MAX_GAP_MM - winter_shrink
gap_min = ceil(100 * gap_min) / 100     # arrondi par excès
print(f"jeu de pose entre {fr(gap_min)} mm et {fr(gap_max)} mm")
gap = 2
stress = YOUNG_MPA * max(summer_growth - gap, 0) / LENGTH_MM
print(f"jeu {gap} mm : été {fr(stress, 1)} MPa ; hiver {fr(gap + winter_shrink)} mm")
```

![Exercice 7 : contrainte du rail en fonction de la température ; sans jeu, droite de 0 à 10 °C jusqu'à 88,2 MPa à 45 °C ; avec un jeu de 2 mm, contrainte nulle jusqu'à ≈ 23,9 °C puis 53,2 MPa à 45 °C ; limite 60 MPa](img/dil-pont-roulant-graphe.svg)

**Sur le graphe.**

- **La droite rouge.** Sans jeu, le rail est comprimé dès 10 °C et dépasse 60 MPa vers 33,8 °C.
- **La ligne verte.** Avec 2 mm de jeu, le rail reste libre jusqu'à ≈ 23,9 °C, puis il est comprimé à la même vitesse.
- **Interprétation.** Le jeu retarde la compression : la courbe se décale vers les températures plus hautes. À 45 °C, la contrainte n'est plus que de 53,2 MPa, sous la limite.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit. Pour l'acier, prenez un coefficient de dilatation de $12 \times 10^{-6}$ par °C et un module d'Young de 210 000 MPa.

1. Une barre d'acier de 3 m est chauffée de 20 °C. Calculez son allongement.
2. Une plaque d'aluminium (coefficient $23 \times 10^{-6}$ par °C) est percée d'un trou de 100 mm. On la chauffe de 10 °C. Quel est le nouveau diamètre du trou ?
3. Une tige d'acier est bridée sans jeu, puis chauffée de 40 °C. Calculez sa contrainte de compression.
4. Léa affirme : « Bridé et chauffé pareil, un rail de 4 m est deux fois plus comprimé qu'un rail de 2 m. » Vrai ou faux ? Justifiez par une phrase.
5. Cette question vient du cours de Première sur la loi de Hooke. Une tige d'acier est tendue à 105 MPa. Calculez sa déformation.

**Solution**

1. **0,72 mm.** On multiplie le coefficient par 3 000 mm, puis par 20 °C. À revoir : [L'allongement d'un solide chauffé](#l-allongement-d-un-solide-chauffe).
2. **100,023 mm.** Le trou s'agrandit comme le métal, de 0,023 mm. À revoir : [La nouvelle dimension, trou compris](#la-nouvelle-dimension-trou-compris).
3. **100,8 MPa.** Chaque degré ajoute 2,52 MPa, et 40 fois 2,52 donne 100,8. À revoir : [La contrainte d'une dilatation empêchée](#la-contrainte-d-une-dilatation-empechee).
4. **Faux : la contrainte est la même.** Le rail de 4 m voudrait s'allonger deux fois plus, mais sur une longueur double. À revoir : [La contrainte d'une dilatation empêchée](#la-contrainte-d-une-dilatation-empechee).
5. **0,0005, sans unité.** On divise 105 MPa par 210 000 MPa. À revoir : [loi de Hooke et essai de traction](../fil-4-matiere-contrainte/hooke-traction.md).

## L'essentiel

- L'allongement est proportionnel à la longueur, à l'écart de température et au coefficient du matériau.
  - $\boldsymbol{\Delta L = \alpha \, L \, \Delta\theta}$
- Toutes les dimensions d'une pièce libre sont multipliées par le même nombre, trous compris.
  - $\boldsymbol{D' = D \, (1 + \alpha \, \Delta\theta)}$
- Le volume se dilate environ trois fois plus, en proportion.
  - $\boldsymbol{\Delta V \approx 3 \, \alpha \, V \, \Delta\theta}$
- Une dilatation empêchée devient une contrainte, qui ne dépend pas de la longueur.
  - $\boldsymbol{\sigma = E \, \alpha \, \Delta\theta}$
- Les cotes d'un dessin sont définies à 20 °C : on mesure à 20 °C, ou l'on corrige. Pièce et instrument doivent être à la même température.
- Image mentale : une photo que l'on agrandit. Tout grandit ensemble, y compris les trous.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un allongement | $\Delta L = \alpha L \Delta\theta$, avec $\Delta\theta$ = température finale moins température de départ | Exercice 1 |
| Trouver un nouveau diamètre, trou compris | $D' = D (1 + \alpha \Delta\theta)$ | Les formules |
| Calculer une variation de volume | $\Delta V \approx 3\alpha V \Delta\theta$ | Les formules |
| Calculer la contrainte d'une pièce bridée sans jeu | $\sigma = E \alpha \Delta\theta$, à comparer à la limite élastique | Exercice 2 |
| Corriger une mesure faite à chaud | retrancher $\alpha D \Delta\theta$ à la lecture, si l'instrument est à 20 °C | Exercice 3 |
| Dimensionner un joint de dilatation | course $= \alpha L (\theta_{\max} - \theta_{\min})$ | Exercice 4 |
| Suivre un serrage entre deux matériaux | serrage de départ moins $(\alpha_{\text{trou}} - \alpha_{\text{arbre}}) D \Delta\theta$ ; négatif, c'est un jeu | Exercice 5 |
| Choisir une température de montage | $\Delta\theta = \Delta D / (\alpha D)$, à ajouter à la température de départ | Exercice 6 |
| Calculer la contrainte avec un jeu de pose $j$ | $\sigma = E (\alpha L \Delta\theta - j) / L$ si $\alpha L \Delta\theta > j$, sinon 0 | Exercice 7 |

# Ressources et liens

## Sources du cours

- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Linear Expansion » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/thermo/thexp.html) : preuve « Pourquoi l'allongement est proportionnel à la longueur ».
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Area Expansion » et « Volume Expansion » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/thermo/thexp2.html) : preuves « Pourquoi un trou s'agrandit comme le métal » et « D'où vient le facteur 3 ».
- [F. Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Thermoélasticité »](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : preuve « De l'allongement empêché à la contrainte ».
- [Organisation internationale de normalisation, *ISO 1:2022, Température normale de référence*](https://cdn.standards.iteh.ai/samples/80702/ad05ae1d8e764d49b10d4ce3465fe71e/ISO-1-2022.pdf) : extrait public, pour la température de 20 °C à laquelle les cotes sont définies.

## Vidéos et liens

- [Vidéo — Unisciel : Le fil qui s'allonge](https://youtu.be/KMY-CTU0xj4)
- [Vidéo — Maths-Sciences Villeneuve-sur-Lot : Dilatation d'une tige métallique](https://youtu.be/Hs5pSEEI8W8)
- [Vidéo — Christophe Finot : Relation entre coefficients de dilatation linéaire et volumique](https://youtu.be/HGPIkUQhwZU)
- [Vidéo — Stéphane Genouel : Assemblage d'une bague par frettage](https://youtu.be/dEjWezV4ydk)
- [OpenStax, université Rice : cours « Thermal Expansion », avec un tableau de coefficients et la contrainte thermique (en anglais)](https://openstax.org/books/university-physics-volume-2/pages/1-3-thermal-expansion)
- [Vidéos : la dilatation thermique des solides (YouTube)](https://www.youtube.com/results?search_query=dilatation+thermique+solides+coefficient)
- [Vidéos : montage par retrait, frettage à chaud (YouTube)](https://www.youtube.com/results?search_query=frettage+%C3%A0+chaud+montage+roulement+chauffage)
- [Vidéos : contrainte thermique d'une barre bloquée (YouTube)](https://www.youtube.com/results?search_query=contrainte+thermique+barre+encastr%C3%A9e+dilatation)
- [Vidéos : température de référence 20 °C en métrologie (YouTube)](https://www.youtube.com/results?search_query=m%C3%A9trologie+temp%C3%A9rature+de+r%C3%A9f%C3%A9rence+20+%C2%B0C)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
