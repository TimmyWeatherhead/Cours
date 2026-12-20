---
id: Timmy-RDM-BAS-HMOD-001
titre: Hypothèses de la RDM et modèle poutre
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, poutre, hypothèses, Saint-Venant, Navier-Bernoulli, élasticité]
ordre: 1
resume: La statique suppose les pièces indéformables ; la résistance des matériaux les laisse se déformer, pour savoir si elles cassent ou fléchissent trop. On réduit une pièce longue à sa ligne moyenne, on vérifie les hypothèses (matériau élastique, petites déformations, Navier-Bernoulli, Saint-Venant), on modélise charges et liaisons, puis on calcule les réactions.
---

> **Fil rouge 1 (bases de la RDM)** · **Vient de** : [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) (liaisons, principe fondamental de la statique) · outil mathématique : [torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) · **Sert à** : [torseur de cohésion](torseur-cohesion.md), [traction et compression](traction-compression.md) (Saint-Venant), toute la RDM

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures », point « Modéliser une structure avec les hypothèses “poutre” » ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

**À la fin de ce cours, vous saurez :**

- décider si une pièce se calcule comme une poutre (exercices 2 et 7) ;
- remplacer une charge répartie par sa résultante (exercices 1 et 5) ;
- choisir les liaisons d'une poutre et calculer ses réactions (exercices 1, 4 et 5) ;
- additionner les effets de plusieurs charges (exercice 6) ;
- vérifier que les hypothèses tiennent, et dire où elles ne tiennent plus (exercices 3 et 5).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations servent à approfondir : vous pouvez les passer à la première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## De la statique à la résistance des matériaux

En statique, chaque pièce est un **solide indéformable**. Le principe fondamental de la statique (PFS) donne les actions dans les liaisons, et la pièce ne change pas de forme.

Une potence peut pourtant être en équilibre et **casser**, ou plier tellement que le palan devient inutilisable. La statique ne voit ni l'un ni l'autre.

La **résistance des matériaux** (RDM) étudie le **solide déformable**. Elle répond à deux questions :

- la pièce **résiste**-t-elle, sans rupture ni déformation permanente ?
- est-elle assez **rigide**, c'est-à-dire sa déformation reste-t-elle acceptable ?

::: facile
En statique, la pièce garde toujours sa forme.
Une vraie pièce se déforme un peu.
Elle peut casser ou trop plier.
La résistance des matériaux (RDM) vérifie 2 choses.
La pièce résiste.
La pièce reste assez rigide.
:::

## Ce qu'est une poutre

Une **poutre** est un solide dont la longueur est grande devant les deux autres dimensions. On la décrit avec trois mots :

- la **section droite** est la coupe de la pièce perpendiculaire à sa longueur ;
- $G$ est le **centre de gravité** de la section droite ;
- la **ligne moyenne** relie les centres de gravité $G$ de toutes les sections droites.

Le repère est $(G, \vec{x}, \vec{y}, \vec{z})$ : $\vec{x}$ le long de la ligne moyenne, $\vec{y}$ vers le haut dans le plan des charges, $\vec{z}$ vers vous.

![Une poutre : longueur L, section droite de plus grande dimension h, centre de gravité G, ligne moyenne qui relie les centres de gravité ; repère x le long de la ligne moyenne, y vers le haut, z vers le lecteur](img/hyp-poutre.svg)

**Sur le schéma.**

- **Ligne rouge.** C'est la ligne moyenne : la poutre entière se dessine comme ce trait.
- **Trait violet.** C'est une section droite, de centre $G$ ; à droite, on la voit de face.
- **Cote h.** C'est la plus grande dimension de la section.
- **Interprétation.** Une seule longueur et une seule section suffisent à décrire la pièce : le calcul devient simple.

::: facile
Une poutre est une pièce longue et fine.
On la coupe en travers : c'est la **section droite**.
Le centre de la section s'appelle $G$.
La **ligne moyenne** relie tous les points $G$.
On dessine la poutre par sa ligne moyenne.
:::

## Les hypothèses du modèle

Le modèle poutre repose sur quatre hypothèses. On les vérifie avant chaque calcul.

- **Matériau.** Il est **homogène** (le même partout), **isotrope** (les mêmes propriétés dans toutes les directions) et **élastique linéaire** : sa déformation est proportionnelle à l'effort et disparaît au déchargement.
- **Petites déformations.** Les déplacements sont petits devant les dimensions : on écrit l'équilibre sur la forme **non déformée**.
- **Navier-Bernoulli.** Une section droite plane reste plane et perpendiculaire à la ligne moyenne après déformation.
- **Saint-Venant.** Loin des points où l'on applique une charge, son effet ne dépend que de sa résultante et de son moment, pas de la façon dont on l'applique.

Un acier courant respecte la première hypothèse. Le bois, dont les fibres ont une direction, n'est pas isotrope.

![Hypothèse de Navier-Bernoulli : avant chargement, sections droites planes et perpendiculaires à la ligne moyenne ; après flexion, elles restent planes et perpendiculaires à la ligne moyenne courbée](img/hyp-navier.svg)

**Sur le schéma.**

- **Panneau de gauche.** Avant chargement, les sections droites, en violet, sont perpendiculaires à la ligne moyenne.
- **Panneau de droite.** Après flexion, la ligne moyenne se courbe ; les sections tournent mais restent droites et perpendiculaires à elle.
- **Interprétation.** Grâce à ces sections planes, quelques nombres suffiront pour calculer les contraintes dans toute la section.

![Principe de Saint-Venant sur une barre tendue de hauteur h : contraintes perturbées sur environ h près des extrémités, où F est appliquée en un point ; contraintes uniformes loin des extrémités](img/hyp-saint-venant.svg)

**Sur le schéma.**

- **Zones orange.** Près des bouts, les flèches violettes sont inégales : la matière proche du point de traction est plus chargée.
- **Milieu.** Loin des bouts, elles sont toutes égales.
- **Interprétation.** Les formules de la RDM sont justes au milieu, pas tout près d'une charge ou d'un appui.

::: facile
Le matériau est le même partout.
Il revient à sa forme quand on enlève la charge.
Les déformations sont petites.
Une section plane reste plane.
Loin des charges, seule compte leur somme.
:::

## La démarche de la RDM

Chaque calcul de RDM suit le même chemin, de la pièce réelle jusqu'à la décision.

```mermaid
flowchart TB
    A["Pièce réelle"] --> B["Modéliser :<br/>poutre, charges,<br/>liaisons"]
    B --> C["Statique :<br/>PFS, réactions"]
    C --> D["Torseur de<br/>cohésion"]
    D --> E["Contraintes et<br/>déformations"]
    E --> F["Vérifier résistance<br/>et rigidité"]
```

Ce cours couvre les deux étapes qui suivent la pièce réelle : modéliser, puis calculer les réactions. Le [torseur de cohésion](torseur-cohesion.md) ouvre la suite.

> **À retenir** : la RDM remplace une pièce longue par sa **ligne moyenne**, sous quatre hypothèses que l'on vérifie. Elle calcule d'abord les réactions, puis regarde ce qui se passe à l'intérieur.

::: facile
On dessine un modèle de la pièce.
On calcule les réactions avec le principe fondamental de la statique (PFS).
On regarde l'intérieur de la poutre.
On calcule les contraintes.
On vérifie que la pièce tient.
:::

# Les formules

## Le critère de la poutre

On compare la longueur $L$ à $h$, la plus grande dimension de la section droite. Le rapport $L/h$ s'appelle l'**élancement géométrique**.

| Rapport $L/h$ | Décision |
|---|---|
| 10 ou plus | la pièce est une poutre |
| entre 5 et 10 | modèle approché, à confirmer par un autre calcul |
| moins de 5 | pièce trop trapue : pas de modèle poutre |

Ces limites sont des ordres de grandeur usuels, pas une loi qui se démontre. La théorie demande seulement que les dimensions de la section soient négligeables devant la longueur.

**Ce que cela représente.**

- **Données.** La poutre de pont roulant de l'atelier : $L = 6\,000$ mm, en IPE 300, un profilé en forme de I de $h = 300$ mm de haut.
- **Résultat.** $L/h = 6\,000/300 = 20$.
- **Interprétation.** 20 dépasse 10 : c'est une poutre. Le rapport n'a pas d'unité, à condition de prendre les deux longueurs dans la même.

## L'erreur des petites déformations

La **flèche** $f$ est le déplacement vertical d'un point de la ligne moyenne. Quand une charge $F$ fait fléchir une poutre encastrée de longueur $L$, son bout descend de $f$. Son bras de levier devient un peu plus court que $L$.

On garde pourtant $L$ dans les calculs. L'erreur relative $e$ commise sur le moment est alors :

$$e = 1 - \sqrt{1 - \left(\frac{f}{L}\right)^2} \approx \frac{1}{2}\left(\frac{f}{L}\right)^2$$

**Ce que cela représente.**

- **Données.** Le bras de la potence : $L = 2\,000$ mm et $f = 6$ mm au bout. C'est une valeur arrondie vers le haut : le cours sur la [flèche](../fil-2-flexion/deformee-fleche.md) calcule 4,7 mm.
- **Résultat.** $f/L = 6/2\,000 = 0{,}003$, donc $e \approx 0{,}003^2/2 = 4{,}5 \times 10^{-6}$.
- **Interprétation.** L'erreur est de 4,5 millionièmes : on peut l'oublier. L'hypothèse des petites déformations est vérifiée.

![Petites déformations : le bras de 2 000 mm fléchit de f = 6 mm sous F = 4 905 N (déformée exagérée 15 fois) ; on écrit l'équilibre sur la forme non déformée, bras de levier L = 2 000 mm](img/hyp-petites-def.svg)

**Sur le schéma.**

- **Tirets gris.** La forme non déformée, celle sur laquelle on écrit le PFS.
- **Courbe bleue.** La forme déformée, exagérée 15 fois pour être visible.
- **Interprétation.** À l'échelle réelle, les deux tracés se confondraient.

::: demonstration L'erreur sur le bras de levier

**Données.** Une poutre encastrée de longueur $L$, dont le bout descend de $f$, avec $f$ inférieur à $L$. On suppose que le bout reste à la distance $L$ de l'encastrement.

**On cherche.** L'erreur relative $e$ commise en prenant $L$ à la place du bras de levier réel $b$.

**Raisonnement.** Démonstration directe. Le segment de longueur $L$, la descente $f$ et le bras horizontal $b$ forment un triangle rectangle.

**Étape 1, l'erreur exacte.**

:::: calcul Le bras de levier réel

- [3] Le théorème de Pythagore donne, $L$ étant l'hypoténuse :

  $$b^2 + f^2 = L^2$$

- [4] On retire $f^2$ aux deux membres :

  $$b^2 = L^2 - f^2$$

- [3] Une longueur est positive : on prend la racine carrée, puis on met $L$ en facteur.

  $$b = L\,\sqrt{1 - \left(\frac{f}{L}\right)^2}$$

- [3] L'erreur relative compare l'écart $L - b$ à $L$ :

  $$e = \frac{L - b}{L}$$

- [1] Résultat, en remplaçant $b$ :

  $$e = 1 - \sqrt{1 - \left(\frac{f}{L}\right)^2}$$

::::

**Étape 2, la valeur approchée.** On pose $u = (f/L)^2$.

:::: calcul L'approximation pour une petite flèche

- [2] L'erreur s'écrit :

  $$e = 1 - \sqrt{1 - u}$$

- [3] On multiplie et on divise par $1 + \sqrt{1 - u}$, qui n'est pas nul :

  $$e = \frac{(1 - \sqrt{1 - u})(1 + \sqrt{1 - u})}{1 + \sqrt{1 - u}}$$

- [4] Au numérateur, l'identité $(a - b)(a + b) = a^2 - b^2$ donne $1 - (1 - u)$, c'est-à-dire $u$ :

  $$e = \frac{u}{1 + \sqrt{1 - u}}$$

- [3] Quand $u$ est très petit, $\sqrt{1 - u}$ est proche de 1 et le dénominateur est proche de 2.

- [1] Résultat, en remplaçant $u$ :

  $$e \approx \frac{1}{2}\left(\frac{f}{L}\right)^2$$

::::

**Conclusion.** L'erreur $e$ est un nombre sans unité. Elle varie comme le carré de $f/L$ : diviser la flèche par 10 divise l'erreur par 100.

**Source.** [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon, hypothèse des petites perturbations, p. 25](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) ; le calcul lui-même n'utilise que le théorème de Pythagore.

:::

## La charge répartie et sa résultante

Une **charge répartie** $q$ est la force portée par chaque mètre de poutre, en N/m. Le poids propre en est une. Si elle est uniforme sur une longueur $\ell$, le PFS peut la remplacer par une seule force $Q$. On la place au milieu de la zone chargée, à la distance $d_Q$ de son début :

$$Q = q\,\ell \qquad d_Q = \frac{\ell}{2}$$

**Ce que cela représente.**

- **Données.** L'IPE 300 pèse 42,2 kg par mètre, sur $\ell = 6$ m.
- **Méthode.** On passe d'abord des kilogrammes aux newtons : $q = 42{,}2 \times 9{,}81 \approx 414$ N/m.
- **Résultat.** $Q = 414 \times 6 = 2\,484$ N, à $d_Q = 6/2 = 3$ m du début.
- **Interprétation.** Cette force unique sert au PFS de la poutre entière. Elle ne remplace pas la charge répartie quand on coupe la poutre.

![Charge ponctuelle F appliquée en un point ; charge répartie q = 414 N/m sur 6 m, équivalente pour la statique à Q = q ℓ = 2 484 N au milieu](img/hyp-charges.svg)

::: demonstration La résultante d'une charge uniforme

**Données.** Une charge uniforme $q$ sur une longueur $\ell$. On mesure $x$ depuis le début de la zone chargée.

**On cherche.** Une force unique $Q$, à la distance $d_Q$, qui a la même somme et le même moment que la charge répartie.

**Raisonnement.** Démonstration directe. On découpe la charge en petits morceaux de longueur $\mathrm{d}x$, qui portent chacun la force $q\,\mathrm{d}x$, puis on les additionne par une intégrale.

**Étape 1, la somme des forces.**

:::: calcul La résultante

- [2] On additionne les forces de tous les morceaux :

  $$Q = \int_0^{\ell} q\,\mathrm{d}x$$

- [3] La charge $q$ est constante : elle sort de l'intégrale, et une primitive de 1 est $x$.

  $$Q = q\,\bigl[x\bigr]_0^{\ell}$$

- [4] On remplace par les bornes :

  $$Q = q\,(\ell - 0)$$

- [1] Résultat :

  $$Q = q\,\ell$$

::::

**Étape 2, la somme des moments.** Autour du début de la zone, un morceau placé en $x$ a le moment $x\,q\,\mathrm{d}x$.

:::: calcul La position de la résultante

- [2] La force unique doit avoir le même moment que la somme des morceaux :

  $$Q\,d_Q = \int_0^{\ell} q\,x\,\mathrm{d}x$$

- [3] Une primitive de $x$ est $x^2/2$ :

  $$Q\,d_Q = q\left[\frac{x^2}{2}\right]_0^{\ell}$$

- [4] On remplace par les bornes, et $Q$ par $q\,\ell$ :

  $$q\,\ell\,d_Q = \frac{q\,\ell^2}{2}$$

- [1] Résultat, en divisant par $q\,\ell$, qui n'est pas nul :

  $$d_Q = \frac{\ell}{2}$$

::::

**Conclusion.** Avec $q$ en N/m et $\ell$ en m, $Q$ est en N et $d_Q$ en m. La résultante passe par le milieu de la zone chargée.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Le chargement », p. 6](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la charge répartie ; l'intégrale est détaillée ici.

:::

## La zone de Saint-Venant

Près d'une charge ou d'un appui, les formules de la RDM sont fausses. Cette zone perturbée s'étend de part et d'autre sur une longueur $d$ voisine de la hauteur de la section : $d \approx h$. C'est un ordre de grandeur, admis ici : sa preuve demande la théorie de l'élasticité.

**Ce que cela représente.**

- **Données.** L'IPE 300 du pont roulant, $h = 300$ mm.
- **Résultat.** $d \approx h = 300$ mm, soit $300/1\,000 = 0{,}3$ m autour de chaque appui et du palan.
- **Interprétation.** Ces zones demandent un calcul local : pression de contact, ou éléments finis, vus plus tard.

## Les liaisons et les équations du PFS

Une liaison bloque des mouvements. À chaque mouvement bloqué correspond une inconnue : une force pour une translation, un moment pour une rotation.

![Les trois liaisons d'une poutre en plan : appui simple (Y), articulation (X, Y), encastrement (X, Y, M)](img/hyp-liaisons.svg)

**Sur le schéma.**

- **Appui simple.** Il empêche de descendre, et laisse la poutre s'allonger : 1 inconnue.
- **Articulation.** Elle bloque les deux translations, et laisse tourner : 2 inconnues.
- **Encastrement.** Il bloque tout : 3 inconnues.
- **Interprétation.** Plus une liaison bloque la poutre, plus elle ajoute d'inconnues à trouver.

Dans le plan, le PFS donne **trois équations**. La somme des forces est nulle selon $\vec{x}$ et selon $\vec{y}$. La somme des moments est nulle en un point au choix. On compte donc les inconnues avant de calculer :

- **3 inconnues** : la poutre est **isostatique**, le PFS suffit ;
- **plus de 3** : elle est **hyperstatique**, il manque des équations et il faudra les déformations ;
- **moins de 3** : elle peut bouger.

**Ce que cela représente.**

- **Données.** Une poutre sur une articulation en $A$ et un appui simple en $B$.
- **Résultat.** $2 + 1 = 3$ inconnues, $X_A$, $Y_A$ et $Y_B$, pour 3 équations.
- **Interprétation.** Le PFS suffit. Avec deux articulations, on aurait $2 + 2 = 4$ inconnues : il manquerait une équation.

## Les réactions d'une poutre sur deux appuis

Une poutre de longueur $L$ repose sur une articulation en $A$ et un appui simple en $B$. Une force verticale $P$, vers le bas, agit à la distance $a$ de $A$. Les réactions verticales sont :

$$R_A = P\,\frac{L - a}{L} \qquad R_B = P\,\frac{a}{L}$$

La charge se partage comme sur une planche portée par deux personnes : la plus proche de la charge porte le plus.

**Ce que cela représente.**

- **Données.** Le pont roulant : $L = 6$ m, $P = 10\,000$ N à $a = 2$ m de $A$.
- **Résultat.** $R_A = 10\,000 \times (6 - 2)/6 \approx 6\,667$ N et $R_B = 10\,000 \times 2/6 \approx 3\,333$ N.
- **Interprétation.** Le total fait bien 10 000 N. L'appui $A$, deux fois plus proche, porte deux fois plus.

**Plusieurs charges : la superposition.** On calcule les réactions de chaque charge seule, puis on additionne. Cela marche parce que les équations sont linéaires. La règle vaut aussi pour les contraintes et les déplacements, tant que le matériau reste élastique linéaire et les déformations petites.

::: demonstration Les deux réactions

**Données.** Une poutre de longueur $L$, articulée en $A$, en appui simple en $B$. Une force $P$ vers le bas à la distance $a$ de $A$. Le sens positif des moments est le sens trigonométrique.

**On cherche.** Les réactions verticales $R_A$ et $R_B$, comptées vers le haut.

**Raisonnement.** Démonstration directe. On écrit le PFS en choisissant le point $A$ pour les moments : $R_A$ y a un moment nul.

:::: calcul Les réactions

- [2] La somme des moments en $A$ est nulle :

  $$R_B\,L - P\,a = 0$$

- [3] On ajoute $P\,a$ aux deux membres, puis on divise par $L$ :

  $$R_B = P\,\frac{a}{L}$$

- [2] La somme des forces verticales est nulle :

  $$R_A + R_B - P = 0$$

- [3] On isole $R_A$ et on remplace $R_B$ :

  $$R_A = P - P\,\frac{a}{L}$$

- [4] On met $P$ en facteur, et on écrit 1 sous la forme $L/L$ :

  $$R_A = P\left(\frac{L}{L} - \frac{a}{L}\right)$$

- [1] Résultat :

  $$R_A = P\,\frac{L - a}{L}$$

::::

**Conclusion.** Les réactions sont en N, comme $P$. Chacune est proportionnelle à $P$ : c'est cette proportionnalité qui permet d'additionner les charges.

**Source.** [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon, systèmes isostatiques et PFS, p. 51-52, et théorème de superposition, p. 24](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

## Tableau des symboles

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $L$ | longueur de la poutre (mm ou m) | bras de la potence : 2 m |
| $h$ | plus grande dimension de la section droite (mm) | IPE 300 : 300 mm |
| $G$ | centre de gravité de la section droite | point de la ligne moyenne |
| $f$ | flèche : déplacement vertical d'un point (mm) | 6 mm au bout du bras |
| $e$ | erreur relative sur le bras de levier | 4,5 millionièmes |
| $q$ | charge répartie (N/m) | poids propre : 414 N/m |
| $\ell$, $Q$ | longueur chargée (m), résultante (N) | 6 m et 2 484 N |
| $d$ | longueur de la zone de Saint-Venant, voisine de $h$ | 0,3 m autour d'un appui |
| $X$, $Y$, $M$ | inconnues de liaison (N, N, N·m) | encastrement de la potence |
| $P$, $a$ | charge (N) et sa distance à l'appui $A$ (m) | 10 000 N à 2 m |
| $R_A$, $R_B$ | réactions verticales des appuis (N) | 6 667 N et 3 333 N |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statique du solide :<br/>liaisons, PFS"] --> H["Hypothèses RDM<br/>et modèle poutre"]
    T["Torseurs<br/>(maths)"] --> H
    H --> C["Torseur de<br/>cohésion"]
    C --> R["Traction, cisaillement,<br/>torsion, flexion"]
```

Ce cours ouvre la résistance des matériaux. Il reprend deux outils :

- la [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) donne les liaisons et le PFS ;
- les [torseurs](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) donnent le moment d'une force en un point.

La suite, le [torseur de cohésion](torseur-cohesion.md), coupe la poutre pour voir les efforts **à l'intérieur**. La traction, le cisaillement, la torsion et la flexion en découlent.

# Exemple travaillé

La potence de levage de l'atelier suit toute la matière. Son poteau mesure 3 m et son bras 2 m. Le palan, au bout du bras, porte 500 kg. On cherche l'action du sol sur le pied. Le poids de la potence est négligé.

![La potence de levage : poteau de 3 m encastré dans le sol, bras horizontal de 2 m, palan au bout qui porte 500 kg, soit F = 4 905 N](img/hyp-potence.svg)

**Étape 1, vérifier le modèle.** Le bras est un IPE 180 : $L/h = 2\,000/180 \approx 11{,}1$. Le poteau est un tube carré de 150 mm de côté : $L/h = 3\,000/150 = 20$. Ce sont deux poutres.

**Étape 2, dessiner le modèle.**

- Le poteau devient la ligne $OB$, le bras devient la ligne $BC$.
- Le pied, scellé dans le sol, est un **encastrement** en $O$ : 3 inconnues, $X$, $Y$ et $M$.
- Le palan applique $F$ en $C$, au bout du bras.

Trois inconnues, trois équations : la potence est isostatique.

![Modèle poutre de la potence : lignes moyennes OB (3 m) et BC (2 m), encastrement en O, F = 4 905 N en C ; potence isolée : X = 0, Y = 4 905 N, M = 9 810 N·m en O](img/hyp-potence-modele.svg)

**Étape 3, écrire le PFS.** On isole la potence entière. On note $m$ la masse portée et $L$ la longueur du bras.

- **Forces selon $\vec{x}$.** Seul le sol agit horizontalement : $X = 0$.
- **Forces selon $\vec{y}$.** $Y - F = 0$, donc $Y = F$.
- **Moments en $O$.** $F$ fait tourner la potence vers la droite, donc dans le sens négatif : $M - F\,L = 0$, et $M = F\,L$.

La hauteur du poteau n'intervient pas : $F$ est verticale, et son bras de levier en $O$ est la longueur du bras.

**Étape 4, calculer.** Le poids de la charge vaut :

$$F = m\,g = 500 \times 9{,}81 = 4\,905 \text{ N}$$

Le sol pousse donc vers le haut avec $Y = 4\,905$ N, et il retient la potence avec le moment :

$$M = 4\,905 \times 2 = 9\,810 \text{ N·m}$$

**Étape 5, chercher le cas le plus défavorable.** Si le palan roule sur le bras, à la distance $a$ du poteau, le moment devient $M = F\,a$.

![Moment d'encastrement au sol M = F a en fonction de la position a du palan, de 0 à 2 m, pour F = 4 905 N : 4 905 N·m à a = 1 m, 9 810 N·m à a = 2 m](img/hyp-graphe-ex.svg)

**Sur le graphe.**

- **Droite bleue.** Le moment est proportionnel à la position du palan.
- **Lectures.** 4 905 N·m au milieu du bras, 9 810 N·m au bout.
- **Interprétation.** Le pied se calcule avec le palan au bout : c'est le cas que l'on garde pour toute la suite du fil.

# Pièges classiques

> **Piège classique** : appliquer le modèle poutre à une pièce trapue.
>
> **Copie fautive.** « La bride de serrage mesure 80 mm, je la calcule comme une poutre. »
>
> **Diagnostic.** On n'a pas regardé la section. Elle mesure 30 mm de haut : $80/30 \approx 2{,}7$, bien en dessous de 5.
>
> **Correction.** On calcule $L/h$ avant de modéliser. Ici, il faut un calcul local ou par éléments finis.

> **Piège n°2** : garder la résultante de toute la charge après avoir coupé la poutre.
>
> **Copie fautive.** Sur le pont roulant, on isole les 2 premiers mètres : « $Q = 2\,484$ N est à 3 m, donc ce morceau ne porte pas de poids. »
>
> **Diagnostic.** Le morceau a bien un poids ! La résultante au milieu ne vaut que pour la poutre **entière**.
>
> **Correction.** On reprend la charge portée par le morceau : $414 \times 2 = 828$ N, à 1 m du bout.

> **Piège n°3** : utiliser les formules de poutre sous une charge ou sur un appui.
>
> **Copie fautive.** « Les galets du palan appuient à 2 m de $A$ : je calcule la contrainte juste en dessous avec la formule de poutre. »
>
> **Diagnostic.** On est dans la zone de Saint-Venant, à moins de 0,3 m de la charge pour un IPE 300.
>
> **Correction.** La formule de poutre sert en dehors de cette zone. Sous les galets, on ajoute un calcul local.

> **Piège n°4** : confondre kg/m et N/m.
>
> **Copie fautive.** Le catalogue donne 42,2 pour l'IPE 300. On écrit $Q = 42{,}2 \times 6 = 253$ N.
>
> **Diagnostic.** Le catalogue donne une masse, en kg/m. Le contrôle est rapide : 6 m d'IPE 300 pèsent plus de 250 kg, donc environ 2 500 N.
>
> **Correction.** On multiplie par $g$ : $42{,}2 \times 9{,}81 \approx 414$ N/m, puis $Q = 414 \times 6 = 2\,484$ N.

> **Piège n°5** : mettre une articulation aux deux bouts.
>
> **Copie fautive.** On modélise une poutre par deux articulations, puis on cherche $X_A$ et $X_B$ avec le PFS.
>
> **Diagnostic.** On compte $2 + 2 = 4$ inconnues pour 3 équations : l'équation horizontale ne donne que la somme des deux forces.
>
> **Correction.** Si un bout peut glisser un peu, on y met un appui simple. La poutre peut alors se dilater, et le PFS suffit.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La lisse d'un rayonnage

**Difficulté : 1/5**

La lisse d'un rayonnage mesure 1,8 m entre ses deux montants. On la modélise par une poutre $AB$ sur deux appuis. Des cartons y forment une charge répartie $q = 1\,200$ N/m, de 0,2 m à 1,4 m depuis $A$.

1. Calculer la résultante de la charge répartie.
2. À quelle distance de $A$ cette résultante s'applique-t-elle ?
3. Calculer les réactions $R_A$ et $R_B$ des montants.

**Solution**

1. La zone chargée mesure $\ell = 1{,}4 - 0{,}2 = 1{,}2$ m. Donc $Q = 1\,200 \times 1{,}2 = 1\,440$ N.

2. Au milieu de la zone chargée, à $1{,}2/2 = 0{,}6$ m de son début. Depuis $A$ : $a = 0{,}2 + 0{,}6 = 0{,}8$ m.

3. On applique les formules de la poutre sur deux appuis, avec $L = 1{,}8$ m :

$$R_B = 1\,440 \times \frac{0{,}8}{1{,}8} = 640 \text{ N}$$

Les forces verticales donnent le reste : $R_A = 1\,440 - 640 = 800$ N.

![Exercice 1 : lisse de rayonnage de 1,8 m sur deux appuis A et B ; charge répartie q = 1 200 N/m sur 1,2 m, à 0,2 m de A ; résultante Q = 1 440 N à 0,8 m de A ; réactions R_A = 800 N et R_B = 640 N](img/hyp-lisse.svg)

**Sur le schéma.**

- **Rectangle orange.** La charge répartie, de 0,2 m à 1,4 m.
- **Flèche rouge.** Sa résultante, au milieu de la zone chargée et non au milieu de la lisse.
- **Interprétation.** La résultante est plus près de $A$ : ce montant porte davantage.

## Exercice 2 — Cette pièce est-elle une poutre ?

**Difficulté : 2/5**

Voici six pièces de l'atelier, avec leur longueur $L$ et la plus grande dimension $h$ de leur section droite.

| Pièce | $L$ (mm) | $h$ (mm) |
|---|---|---|
| bride de serrage, section 30 × 25 mm | 80 | 30 |
| axe de chape, Ø 20 mm | 60 | 20 |
| bras de manivelle, section 25 × 12 mm | 150 | 25 |
| arbre de transmission, Ø 40 mm | 600 | 40 |
| poutre de pont roulant, IPE 300 | 6 000 | 300 |
| tirant, Ø 16 mm | 1 200 | 16 |

1. Calculer le rapport $L/h$ de chaque pièce.
2. Classer chaque pièce : poutre, modèle approché, ou pas une poutre.
3. L'axe de chape est raccourci ou allongé selon la chape. À partir de quelle longueur serait-il une poutre ?

**Solution**

| Pièce | $L/h$ | Décision |
|---|---|---|
| bride de serrage | $80/30 \approx 2{,}67$ | pas une poutre |
| axe de chape | $60/20 = 3$ | pas une poutre |
| bras de manivelle | $150/25 = 6$ | modèle approché |
| arbre de transmission | $600/40 = 15$ | poutre |
| poutre de pont roulant | $6\,000/300 = 20$ | poutre |
| tirant | $1\,200/16 = 75$ | poutre |

Pour l'axe de chape, il faut $L \geq 10\,h$, soit $L \geq 10 \times 20 = 200$ mm. À 60 mm, on le calcule au [cisaillement](cisaillement.md).

![Rapport L / h en échelle logarithmique pour six pièces : bride de serrage 2,67, axe de chape 3, bras de manivelle 6, arbre de transmission 15, poutre de pont roulant 20, tirant 75 ; zone limite entre 5 et 10](img/hyp-graphe-ex1.svg)

**Sur le graphe.**

- **Barres rouges.** La bride et l'axe restent sous 5.
- **Barre orange.** La manivelle tombe dans la zone limite.
- **Barres vertes.** L'arbre, le pont roulant et le tirant dépassent 10.
- **Interprétation.** Seul le rapport compte, pas la taille : un tirant de 16 mm est « plus poutre » qu'un IPE 300.

## Exercice 3 — Jusqu'où les déformations sont-elles petites ?

**Difficulté : 3/5**

Le bras de la potence ($L = 2\,000$ mm) porte $F = 4\,905$ N à son bout. On écrit le moment avec $L$, sans tenir compte de la flèche $f$.

1. Pour $f = 6$ mm, calculer le bras de levier réel, au millième de millimètre.
2. En déduire l'erreur commise sur le moment, en N·m.
3. Quelle flèche donnerait une erreur de 5 ‰ ?

**Solution**

1. Par le théorème de Pythagore, $b = \sqrt{2\,000^2 - 6^2} = \sqrt{3\,999\,964} \approx 1\,999{,}991$ mm.

2. Le moment calculé vaut $4\,905 \times 2 = 9\,810$ N·m. L'erreur relative est $e \approx 4{,}5 \times 10^{-6}$. L'erreur sur le moment est donc $9\,810 \times 4{,}5 \times 10^{-6} \approx 0{,}04$ N·m.

3. La démonstration donne $f \approx 199{,}7$ mm, soit un dixième de la longueur. Aucune potence en service ne fléchit autant.

::: demonstration

**Données.** Une erreur relative $e$, comprise entre 0 et 1, et une longueur $L$.

**On cherche.** La flèche $f$ qui produit cette erreur.

**Raisonnement.** Démonstration directe. On part de la formule exacte de l'erreur et on isole $f$.

:::: calcul La flèche pour une erreur donnée

- [2] La formule du cours s'écrit :

  $$e = 1 - \sqrt{1 - \left(\frac{f}{L}\right)^2}$$

- [4] On isole la racine carrée :

  $$\sqrt{1 - \left(\frac{f}{L}\right)^2} = 1 - e$$

- [3] Les deux membres sont positifs : on les élève au carré.

  $$1 - \left(\frac{f}{L}\right)^2 = (1 - e)^2$$

- [4] On isole le carré de $f/L$ :

  $$\left(\frac{f}{L}\right)^2 = 1 - (1 - e)^2$$

- [1] Résultat, $f$ et $L$ étant des longueurs positives :

  $$f = L\,\sqrt{1 - (1 - e)^2}$$

::::

On remplace maintenant par les valeurs, $L = 2\,000$ mm et $e = 0{,}005$ :

$$f = 2\,000 \times \sqrt{1 - 0{,}995^2} = 2\,000 \times \sqrt{0{,}009\,975} \approx 199{,}7 \text{ mm}$$

**Conclusion.** Il faudrait une flèche d'environ 199,7 mm pour une erreur de 5 ‰.

:::

![Erreur relative sur le bras de levier (en ‰) en fonction de la flèche f, de 0 à 200 mm, pour la poutre de 2 000 mm : 0,0045 ‰ pour f = 6 mm, 1,25 ‰ pour f = 100 mm, 5,01 ‰ pour f = 200 mm](img/hyp-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** L'erreur croît comme le carré de la flèche.
- **Point vert.** À 6 mm, l'erreur se confond avec l'axe.
- **Points orange.** 1,25 ‰ à 100 mm, puis 5,01 ‰ à 200 mm : deux fois plus de flèche, quatre fois plus d'erreur.
- **Interprétation.** L'hypothèse des petites déformations est ici vérifiée avec une très large marge.

## Exercice 4 — La poutre de convoyeur tirée en biais

**Difficulté : 3/5**

Une poutre de convoyeur de 2,5 m repose en $A$ sur une articulation et en $B$ sur un appui simple, à rouleau. Un câble, fixé à 1,5 m de $A$, tire sur elle avec $F = 2\,000$ N, à 30° sous l'horizontale, vers $B$. Le poids propre est négligé.

1. Compter les inconnues de liaison et dire si la poutre est isostatique.
2. Décomposer $F$ en une composante horizontale et une composante verticale.
3. Calculer les réactions en $A$ et en $B$.
4. On remplace l'appui à rouleau par une seconde articulation. Que devient la réponse à la question 1 ?

**Solution**

1. L'articulation apporte 2 inconnues et l'appui simple 1 : cela fait 3, comme le nombre d'équations. La poutre est isostatique.

2. $F_x = 2\,000 \cos 30° \approx 1\,732$ N, vers $B$ ; $F_y = 2\,000 \sin 30° = 1\,000$ N, vers le bas.

3. L'appui à rouleau ne retient rien horizontalement. Seule l'articulation s'oppose à $F_x$ : $X_A \approx 1\,732$ N, de $B$ vers $A$. Pour les forces verticales, on applique les formules de la poutre sur deux appuis :

$$R_B = 1\,000 \times \frac{1{,}5}{2{,}5} = 600 \text{ N}$$

Donc $Y_A = 1\,000 - 600 = 400$ N.

4. Il y aurait 4 inconnues pour 3 équations : la poutre serait hyperstatique. De plus, elle ne pourrait plus s'allonger quand elle chauffe, et les deux articulations la comprimeraient.

![Exercice 4 : poutre de convoyeur de 2,5 m, articulation en A, appui à rouleau en B ; câble F = 2 000 N à 1,5 m de A, à 30° sous l'horizontale ; composantes ≈ 1 732 N et 1 000 N ; réactions X_A ≈ 1 732 N, Y_A = 400 N, R_B = 600 N](img/hyp-convoyeur.svg)

**Sur le schéma.**

- **Flèche rouge.** La traction du câble, 2 000 N à 30°.
- **Flèches vertes.** Les réactions : l'horizontale n'existe qu'en $A$.
- **Interprétation.** C'est la liaison, et non la charge, qui décide où passe l'effort horizontal.

## Exercice 5 — Le pont roulant de l'atelier

**Difficulté : 4/5**

La poutre du pont roulant est un IPE 300 de 6 m de portée (42,2 kg/m). Elle repose sur deux chemins de roulement. Le palan, avec sa charge, pèse $P = 10\,000$ N et se trouve à 2 m du chemin de gauche, $A$.

![Le pont roulant : poutre IPE 300 de 6 m de portée posée par ses chariots d'extrémité sur deux chemins de roulement ; palan et charge P = 10 000 N à 2 m du chemin de gauche](img/hyp-pont-roulant.svg)

1. Justifier le modèle poutre par un rapport.
2. Choisir les liaisons en $A$ et en $B$ pour que la poutre soit isostatique et puisse se dilater.
3. Calculer les réactions $R_A$ et $R_B$, poids propre compris.
4. Le palan peut aller d'un bout à l'autre. Quelle réaction maximale chaque chemin doit-il supporter ?
5. Donner les zones où les formules de poutre ne valent pas.

**Solution**

1. $L/h = 6\,000/300 = 20$ : c'est une poutre.

2. Une articulation en $A$, qui empêche la poutre de glisser, et un appui simple en $B$, qui la laisse se dilater. On compte $2 + 1 = 3$ inconnues.

3. On additionne deux cas.

   - **Le palan.** $R_A \approx 6\,666{,}7$ N et $R_B \approx 3\,333{,}3$ N, calculés dans « Les formules ».
   - **Le poids propre.** $Q = 414 \times 6 = 2\,484$ N au milieu, soit $2\,484/2 = 1\,242$ N de chaque côté.
   - **Le total.** $R_A \approx 7\,908{,}7$ N et $R_B \approx 4\,575{,}3$ N.

4. Quand le palan arrive sur un chemin, ce chemin porte toute la charge $P$ et la moitié du poids propre : $10\,000 + 1\,242 = 11\,242$ N.

5. À moins de 0,3 m de $A$, de $B$ et du palan, donc entre 1,7 m et 2,3 m pour ce dernier.

Vérification critique : la somme des réactions vaut $7\,908{,}7 + 4\,575{,}3 = 12\,484$ N. C'est bien $P + Q = 10\,000 + 2\,484$.

![Modèle du pont roulant : ligne moyenne AB de 6 m, articulation en A, appui simple en B, q = 414 N/m, P = 10 000 N à 2 m de A ; réactions R_A = 7 908,7 N et R_B = 4 575,3 N ; zones de Saint-Venant d'environ 0,3 m autour de A, de B et du palan](img/hyp-pont-modele.svg)

![Réactions R_A et R_B en fonction de la position a du palan, de 0 à 6 m : R_A descend de 11 242 à 1 242 N, R_B monte de 1 242 à 11 242 N ; à a = 2 m, R_A = 7 908,7 N et R_B = 4 575,3 N](img/hyp-graphe-ex3.svg)

**Sur le graphe.**

- **Droite verte.** $R_A$ descend de 11 242 N, palan sur $A$, à 1 242 N, palan sur $B$.
- **Droite violette.** $R_B$ fait l'inverse ; la somme reste toujours 12 484 N.
- **Interprétation.** Chaque chemin de roulement se dimensionne avec le palan contre lui, pas au milieu.

## Exercice 6 — Deux palans sur le pont roulant

**Difficulté : 4/5**

On reprend le pont roulant de l'exercice 5 : 6 m entre les appuis $A$ et $B$, poids propre $q = 414$ N/m. Il porte maintenant deux palans : $P_1 = 10\,000$ N à 2 m de $A$, et $P_2 = 6\,000$ N à 4,5 m de $A$.

1. Calculer les réactions dues à $P_2$ seul.
2. En déduire les réactions totales, par superposition, avec les résultats de l'exercice 5.
3. Vérifier $R_B$ par une seule équation de moments en $A$.
4. Quelles sont les deux hypothèses qui permettent d'additionner aussi les contraintes et les flèches ?
5. $P_1$ ne bouge pas. Où placer $P_2$ pour que les deux chemins soient également chargés ?

**Solution**

1. $R_A = 6\,000 \times (6 - 4{,}5)/6 = 1\,500$ N et $R_B = 6\,000 \times 4{,}5/6 = 4\,500$ N.

2. $R_A \approx 7\,908{,}7 + 1\,500 = 9\,408{,}7$ N et $R_B \approx 4\,575{,}3 + 4\,500 = 9\,075{,}3$ N.

3. Les moments en $A$ donnent $6\,R_B = 10\,000 \times 2 + 6\,000 \times 4{,}5 + 2\,484 \times 3 = 54\,452$. Donc $R_B = 54\,452/6 \approx 9\,075{,}3$ N : les deux méthodes s'accordent.

4. Le matériau reste élastique linéaire, et les déformations restent petites.

5. La démonstration donne 4,667 m de $A$, soit 17 cm plus près de $B$ que sa place actuelle.

::: demonstration

**Données.** Une poutre de longueur $L$ sur deux appuis. Une charge $P_1$ à la distance $a_1$ de $A$, une charge $P_2$ à la distance $x$. Un poids propre uniforme.

**On cherche.** La distance $x$ qui rend $R_A$ égale à $R_B$.

**Raisonnement.** Démonstration directe. Quand les réactions sont égales, chacune vaut la moitié de la charge totale. Les charges se compensent alors autour du milieu de la poutre.

**Étape 1, les moments au milieu.** Les réactions égales ont des moments opposés autour du milieu, et le poids propre y a un moment nul. Il reste les deux palans.

:::: calcul La position de la seconde charge

- [2] Les moments des deux charges autour du milieu se compensent :

  $$P_2\left(x - \frac{L}{2}\right) = P_1\left(\frac{L}{2} - a_1\right)$$

- [3] On divise par $P_2$, qui n'est pas nul :

  $$x - \frac{L}{2} = \frac{P_1}{P_2}\left(\frac{L}{2} - a_1\right)$$

- [4] On ajoute $L/2$ aux deux membres.

- [1] Résultat :

  $$x = \frac{L}{2} + \frac{P_1}{P_2}\left(\frac{L}{2} - a_1\right)$$

::::

**Étape 2, remplacer par les valeurs.** Avec $L = 6$ m, $a_1 = 2$ m, $P_1 = 10\,000$ N et $P_2 = 6\,000$ N :

$$x = 3 + \frac{10\,000}{6\,000} \times (3 - 2) \approx 4{,}667 \text{ m}$$

**Conclusion.** Avec $P_2$ à environ 4,667 m de $A$, chaque chemin porte 9 242 N, la moitié de 18 484 N.

:::

Ce programme additionne autant de charges que vous voulez. Changez la liste pour votre poutre :

```python run
SPAN = 6.0  # m, entre A et B
LOADS = [  # (force en N, distance à A en m)
    (10000, 2.0),  # premier palan
    (6000, 4.5),  # second palan
    (414 * SPAN, SPAN / 2),  # poids propre
]

total_a = total_b = 0
for force, distance in LOADS:
    total_a += force * (SPAN - distance) / SPAN
    total_b += force * distance / SPAN

for name, value in (("R_A", total_a), ("R_B", total_b)):
    print(f"{name} = {value:.1f} N".replace(".", ","))
print(f"somme = {total_a + total_b:.0f} N")
```

![Exercice 6 : superposition sur le pont roulant de 6 m ; P₁ = 10 000 N à 2 m donne 6 666,7 N et 3 333,3 N ; P₂ = 6 000 N à 4,5 m donne 1 500 N et 4 500 N ; le poids propre, 2 484 N, donne 1 242 N de chaque côté ; total R_A ≈ 9 408,7 N et R_B ≈ 9 075,3 N](img/hyp-superposition.svg)

**Sur le graphe.**

- **Couleurs.** Chaque couleur est la part d'une charge dans la réaction.
- **Totaux.** 9 408,7 N en $A$ et 9 075,3 N en $B$ : l'écart n'est que de 333 N.
- **Interprétation.** Le second palan, près de $B$, compense le premier, près de $A$.

## Exercice 7 — La potence à tirant (exercice pivot : modéliser, puis choisir)

**Difficulté : 5/5**

Une potence murale porte un palan au-dessus d'un poste de soudage. Son bras horizontal $AB$ est un IPE 120 de 2 m (10,4 kg/m, 120 mm de haut), articulé au mur en $A$.

Un tirant rond relie le bout $B$ du bras à un point $C$ du mur, situé 1 m au-dessus de $A$. Il est articulé à ses deux bouts. Le palan et sa charge pèsent $F = 4\,905$ N, accrochés en $B$.

L'atelier a des ronds de Ø 8, 10 et 12 mm, et limite la contrainte de traction du tirant à 160 MPa. Le poids du tirant est négligé.

![Exercice 7 : potence murale ; bras IPE 120 de 2 m articulé au mur en A ; tirant de B à C, 1 m au-dessus de A, articulé à ses deux bouts ; palan F = 4 905 N en B ; ronds de Ø 8, 10 ou 12 mm, contrainte limite 160 MPa](img/hyp-potence-tirant.svg)

1. Le bras est-il une poutre ? Justifier par un rapport.
2. Dans quelle direction le tirant tire-t-il sur le bras ?
3. Calculer la tension $T$ du tirant.
4. Calculer les réactions $X_A$ et $Y_A$ du mur sur le bras.
5. Choisir le plus petit diamètre de tirant qui convient.

**Rappel.** [Trigonométrie dans le triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) : dans le triangle $ABC$ rectangle en $A$, l'angle $\alpha$ en $B$ vérifie $\sin \alpha = AC/BC$ et $\tan \alpha = AC/AB$.

**Rappel.** [Traction et compression](traction-compression.md) : une barre de section $S$ tendue par une force $T$ subit la contrainte $\sigma = T/S$, en MPa si $T$ est en N et $S$ en mm².

**Solution**

1. Oui : $L/h = 2\,000/120 \approx 16{,}7$, plus de 10.

2. Le tirant n'est chargé qu'à ses deux bouts. Pour qu'il soit en équilibre, les deux forces doivent être opposées et portées par la même droite : $BC$. Il tire donc de $B$ vers $C$.

3. Le poids propre du bras vaut $Q = 10{,}4 \times 9{,}81 \times 2 \approx 204$ N, au milieu. La longueur du tirant est $BC = \sqrt{2^2 + 1^2} \approx 2{,}236$ m, d'où $\sin \alpha = 1/2{,}236 \approx 0{,}4472$. La démonstration donne :

$$T = \frac{F + Q/2}{\sin \alpha} = \frac{4\,905 + 102}{0{,}4472} \approx 11\,196 \text{ N}$$

4. Les formules de la démonstration donnent :

$$X_A = \frac{F + Q/2}{\tan \alpha} = \frac{5\,007}{0{,}5} \approx 10\,014 \text{ N}$$

Le mur pousse donc le bras, qui est comprimé. Verticalement, $Y_A = Q/2 \approx 102$ N.

5. Il faut une section d'au moins $11\,196/160 \approx 70{,}0$ mm². Le Ø 8 n'offre que 50,3 mm². Le Ø 10 offre 78,5 mm², et travaille à $11\,196/78{,}5 \approx 142{,}6$ MPa.

**Décision : un tirant de Ø 10 mm.** Vérification critique : il travaille à 89 % de la limite, donc la charge ne peut plus guère augmenter. Le Ø 12 laisserait de la marge.

::: demonstration

**Données.** Un bras horizontal $AB$ articulé en $A$, de poids $Q$ au milieu. Une charge $F$ en $B$. Un tirant $BC$ qui fait l'angle $\alpha$ avec le bras. Une contrainte limite $\sigma_{\text{adm}}$.

**On cherche.** La tension $T$, les réactions $X_A$ et $Y_A$, puis le diamètre minimal $d$.

**Raisonnement.** Démonstration directe. On isole le bras et on écrit les moments en $A$ : les réactions du mur y ont un moment nul.

**Étape 1, les moments en A.** Seule la partie verticale de la tension, $T \sin \alpha$, fait tourner le bras.

:::: calcul La tension du tirant

- [2] La somme des moments en $A$ est nulle :

  $$T \sin \alpha \times AB - F \times AB - Q \times \frac{AB}{2} = 0$$

- [3] On divise par $AB$, qui n'est pas nul :

  $$T \sin \alpha - F - \frac{Q}{2} = 0$$

- [4] On ajoute $F + Q/2$ aux deux membres :

  $$T \sin \alpha = F + \frac{Q}{2}$$

- [1] Résultat, en divisant par $\sin \alpha$ :

  $$T = \frac{F + Q/2}{\sin \alpha}$$

::::

**Étape 2, les réactions.** Horizontalement, le mur équilibre la partie horizontale de la tension : $X_A = T \cos \alpha$. Avec la formule de $T$ et $\tan \alpha = \sin \alpha / \cos \alpha$ :

$$X_A = \frac{F + Q/2}{\tan \alpha}$$

Verticalement, $Y_A + T \sin \alpha - F - Q = 0$. On remplace $T \sin \alpha$ par $F + Q/2$ :

$$Y_A = \frac{Q}{2}$$

**Étape 3, le diamètre.** La section d'un rond est $S = \pi d^2/4$. La condition $T/S \leq \sigma_{\text{adm}}$ devient :

:::: calcul Le diamètre minimal

- [2] On remplace $S$ dans la condition de résistance :

  $$\frac{4\,T}{\pi d^2} \leq \sigma_{\text{adm}}$$

- [4] On multiplie par $d^2$ et on divise par $\sigma_{\text{adm}}$, tous deux positifs :

  $$\frac{4\,T}{\pi\,\sigma_{\text{adm}}} \leq d^2$$

- [3] La fonction racine carrée est croissante : elle garde le sens de l'inégalité.

- [1] Résultat :

  $$d \geq \sqrt{\frac{4\,T}{\pi\,\sigma_{\text{adm}}}}$$

::::

**Étape 4, remplacer par les valeurs.** Avec $T \approx 11\,196$ N et $\sigma_{\text{adm}} = 160$ MPa :

$$d \geq \sqrt{\frac{4 \times 11\,196}{\pi \times 160}} \approx 9{,}44 \text{ mm}$$

**Conclusion.** Le premier diamètre disponible au-dessus de 9,44 mm est 10 mm.

:::

Ce programme refait le choix pour votre potence. Changez la hauteur du point $C$ pour voir la tension baisser :

```python run
from math import hypot, pi

ARM = 2.0  # m, longueur AB
HEIGHT = 1.0  # m, hauteur AC
LOAD = 4905  # N
ARM_WEIGHT = 10.4 * 9.81 * ARM  # N
LIMIT = 160  # MPa

tie = hypot(ARM, HEIGHT)  # longueur BC
tension = (LOAD + ARM_WEIGHT / 2) * tie / HEIGHT
print(f"tension : {tension:.0f} N")
for diameter in (8, 10, 12):
    stress = tension / (pi * diameter**2 / 4)
    verdict = "convient" if stress <= LIMIT else "trop faible"
    value = f"{stress:.1f}".replace(".", ",")
    print(f"diamètre {diameter} mm : {value} MPa, {verdict}")
```

![Exercice 7 : bras isolé AB de 2 m ; tension du tirant T ≈ 11 196 N, inclinée de ≈ 26,57° vers C ; charge F = 4 905 N en B et poids propre Q ≈ 204 N au milieu ; réactions en A : X_A ≈ 10 014 N et Y_A ≈ 102 N ; contrainte du tirant de Ø 10 mm ≈ 142,6 MPa](img/hyp-potence-pfs.svg)

**Sur le schéma.**

- **Flèche rouge.** La tension du tirant, plus du double de la charge : le tirant est très couché.
- **Flèches vertes.** Le mur pousse fortement le bras et ne le porte presque pas.
- **Interprétation.** Placer $C$ à 2 m au lieu de 1 m diviserait la tension par 1,6 environ : remonter l'attache vaut mieux que grossir le tirant.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Une pièce de 1 m de long est toujours une poutre. » Répondez par vrai ou faux et justifiez par une phrase.
2. Un arbre de 320 mm de long a un diamètre de 40 mm. Le modèle poutre convient-il, est-il approché, ou ne convient-il pas ?
3. Une charge uniforme de 500 N/m s'étend sur 4 m. Calculez sa résultante, en N.
4. Une poutre de 4 m repose sur deux appuis, $A$ et $B$. Une force de 2 000 N vers le bas agit à 1 m de $A$. Calculez la réaction en $A$, en N.
5. Une poutre en IPE 200 mesure 200 mm de haut. Sur quelle longueur environ, autour d'un appui, les formules de poutre sont-elles fausses ?

**Solution**

1. **Faux : tout dépend de la section.** Avec 300 mm de haut, le rapport vaut environ 3,3 : la pièce est trop trapue. À revoir : [Le critère de la poutre](#le-critere-de-la-poutre).
2. **Approché.** 320 ÷ 40 = 8, entre 5 et 10. À revoir : [Le critère de la poutre](#le-critere-de-la-poutre).
3. **2 000 N.** 500 × 4 = 2 000, au milieu de la zone chargée. À revoir : [La charge répartie](#la-charge-repartie-et-sa-resultante).
4. **1 500 N.** 2 000 × 3 ÷ 4 = 1 500 ; l'appui le plus proche porte le plus. À revoir : [Les réactions](#les-reactions-d-une-poutre-sur-deux-appuis).
5. **Environ 200 mm**, la hauteur de la section. À revoir : [La zone de Saint-Venant](#la-zone-de-saint-venant).

## L'essentiel

- La RDM étudie le solide déformable : elle vérifie la résistance et la rigidité.
- Une poutre est une pièce longue, réduite à sa ligne moyenne :
  - $\boldsymbol{L \geq 10\,h}$
- Le matériau est homogène, isotrope et élastique linéaire ; les sections restent planes (Navier-Bernoulli).
- Les déformations sont petites : on écrit l'équilibre sur la forme non déformée, avec une erreur :
  - $\boldsymbol{e \approx \dfrac{1}{2}\left(\dfrac{f}{L}\right)^2}$
- Une charge uniforme se remplace, pour la poutre entière, par une force au milieu de la zone chargée :
  - $\boldsymbol{Q = q\,\ell}$
- Près d'une charge ou d'un appui, les formules sont fausses (Saint-Venant) sur environ :
  - $\boldsymbol{d \approx h}$
- Dans le plan, 3 inconnues de liaison pour 3 équations : la poutre est isostatique.
- Une charge se partage entre deux appuis ; le plus proche porte le plus :
  - $\boldsymbol{R_A = P\,\dfrac{L - a}{L}}$
  - $\boldsymbol{R_B = P\,\dfrac{a}{L}}$
- Image mentale : une règle en plastique. Longue et fine, elle plie comme un trait ; une gomme, courte et épaisse, s'écrase.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si une pièce est une poutre | longueur ÷ plus grande dimension de la section : 10 ou plus | Le critère de la poutre |
| Passer d'une masse par mètre à une charge | $q$ = masse par mètre (kg/m) × 9,81, en N/m | La charge répartie |
| Remplacer une charge uniforme | $Q = q\,\ell$, au milieu de la zone chargée | La charge répartie |
| Choisir une liaison | appui simple : 1 inconnue ; articulation : 2 ; encastrement : 3 | Les liaisons |
| Savoir si le PFS suffit | compter les inconnues de liaison : 3 au plus dans le plan | Les liaisons |
| Calculer deux réactions | charge × distance à l'**autre** appui ÷ longueur | Les réactions |
| Additionner plusieurs charges | une charge à la fois, puis la somme | Exercice 6 |
| Vérifier les petites déformations | erreur voisine de la moitié du carré de $f/L$ | L'erreur des petites déformations |
| Repérer où le modèle ne vaut pas | une hauteur de section de part et d'autre de chaque charge et appui | La zone de Saint-Venant |
| Isoler une barre articulée à ses deux bouts | l'effort suit la barre ; moments autour de l'autre articulation | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : définition d'une poutre, hypothèses de Bernoulli, superposition ; preuves « L'erreur sur le bras de levier » et « Les deux réactions ».
- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : matériau, principe de Saint-Venant, liaisons et chargements ; preuve « La résultante d'une charge uniforme ».

## Vidéos et liens

- [Vidéos : hypothèses de la résistance des matériaux et modèle poutre (YouTube)](https://www.youtube.com/results?search_query=hypoth%C3%A8ses+r%C3%A9sistance+des+mat%C3%A9riaux+poutre)
- [Vidéos : réactions d'une poutre sur deux appuis, charge répartie (YouTube)](https://www.youtube.com/results?search_query=r%C3%A9actions+poutre+sur+deux+appuis+charge+r%C3%A9partie+PFS)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
