---
id: Timmy-MAT-TRI-TTRI-001
titre: Trigonométrie dans le triangle rectangle : cosinus, sinus, tangente
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, cosinus, sinus, tangente, angle, triangle rectangle, force inclinée]
metiers: [Méthodes, Réglage machine, Outillage]
ordre: 1
resume: Dans un triangle rectangle, le cosinus, le sinus et la tangente relient un angle aigu aux longueurs des côtés. On s'en sert pour calculer une hauteur sans grimper, trouver l'angle d'une rampe ou savoir quelle part d'une force inclinée est utile.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) (fil 2) · **Sert à** : [radians et cercle trigonométrique](radians-cercle-trigo.md) → [formules d'addition](formules-addition.md) → [nombres complexes](nombres-complexes.md) → [transmissions et vibrations](transmissions-engrenages-vibrations.md) · sert aussi au [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) (fil 2)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · lignes trigonométriques (cosinus, sinus, tangente) dans le triangle rectangle

**À la fin de ce cours, vous saurez :**

- calculer une longueur avec un angle et un côté (exercices 1, 2 et 4) ;
- retrouver un angle avec deux longueurs (exercices 3, 5 et 7) ;
- partager une force inclinée en deux parts (exemple travaillé et exercice 6) ;
- décider si une installation respecte un angle limite (exercices 3, 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une force inclinée ne tire pas tout droit

Quand on tire une caisse par une poignée inclinée, une partie de la force la fait **avancer** et une autre partie la **soulève**. Plus la poignée est relevée, moins la force sert à avancer.

À l'atelier, on rencontre cette situation partout : un vérin monté de biais, une charge posée sur une rampe, un outil qui attaque la pièce en biais. Les techniciens appellent ces forces des « efforts ».

Pour savoir quelle part de la force va dans chaque direction, on la partage en deux parts perpendiculaires. La flèche de la force et ses deux parts forment un **triangle rectangle**. La force en est le plus grand côté ; les deux parts sont les deux autres côtés.

![Une force F de 500 N inclinée de 30° sur l'horizontale, partagée en une part horizontale de 433 N qui fait avancer et une part verticale de 250 N qui soulève ; les trois flèches forment un triangle rectangle](img/trigo-triangle-decomposition.svg)

::: facile
On tire une caisse avec une poignée penchée.
Une partie de la force fait **avancer** la caisse.
Une autre partie **soulève** la caisse.
On coupe la force en 2 parts.
Les 2 parts et la force forment un **triangle rectangle**.
:::

## Les trois côtés d'un triangle rectangle

Dans un triangle rectangle, le côté opposé à l'angle droit est le plus long : c'est l'**hypoténuse**. Les deux autres côtés se nomment **par rapport à l'angle aigu que l'on étudie**. Dans le triangle $ABC$ rectangle en $B$, pour l'angle $\widehat{BAC}$ :

- le **côté adjacent** à l'angle $\widehat{BAC}$ est le côté $[AB]$ : il a pour extrémité le sommet $A$ et ce n'est pas l'hypoténuse ;
- le **côté opposé** à l'angle $\widehat{BAC}$ est le côté $[BC]$ : il est en face du sommet $A$.

Si l'on étudie l'autre angle aigu, $\widehat{BCA}$, les deux noms s'**échangent** : le côté adjacent à $\widehat{BAC}$ est le côté opposé à $\widehat{BCA}$ (dessin 2). C'est la source de la plupart des erreurs.

![1. Le triangle ABC rectangle en B, vu depuis l'angle A : hypoténuse AC, côté adjacent AB, côté opposé BC. 2. Le même triangle vu depuis l'angle C : l'hypoténuse ne change pas, mais adjacent et opposé s'échangent](img/trigo-triangle-cotes.svg)

::: facile
Le côté en face de l'angle droit est le plus long.
Il s'appelle l'**hypoténuse**.
On regarde un autre angle, l'angle A.
On voit 2 côtés qui partent de A : l'hypoténuse et le **côté adjacent**.
Le **côté opposé** est en face de l'angle A.
Attention : avec l'autre angle, ces 2 noms changent de place.
:::

## Des quotients qui ne dépendent que de l'angle

Agrandir un triangle rectangle sans changer ses angles multiplie toutes ses longueurs par le même nombre : c'est le théorème de [Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md).

Le **quotient** de deux de ses longueurs, lui, ne change pas : il ne dépend **que de l'angle**. Ces quotients sont le cosinus, le sinus et la tangente de l'angle ; le programme les appelle les **lignes trigonométriques**.

C'est ce qui les rend si utiles. Connaître l'angle suffit pour connaître la proportion de la force dans chaque direction, quelle que soit la valeur de la force.

```mermaid
flowchart TB
    T["Triangle rectangle<br/>angle A étudié"] --> H["Hypoténuse<br/>le plus long"]
    T --> D["Côté adjacent<br/>part de A"]
    T --> O["Côté opposé<br/>en face de A"]
    D --> C["cos A =<br/>adjacent / hyp."]
    O --> S["sin A =<br/>opposé / hyp."]
    O --> TG["tan A =<br/>opposé / adjacent"]
```

> **À retenir** : dans un triangle rectangle, pour un angle aigu :
>
> - **Cosinus.** Le côté adjacent divisé par l'hypoténuse.
> - **Sinus.** Le côté opposé divisé par l'hypoténuse.
> - **Tangente.** Le côté opposé divisé par le côté adjacent.
> - **Exemple.** Pour une force inclinée de 30°, la part qui fait avancer vaut environ 87 % de la force, car $\cos 30° \approx 0{,}87$.

::: facile
On prend 2 côtés du triangle.
On divise un côté par l'autre.
Le résultat dépend de l'angle.
Il reste le même si le triangle est plus grand.
Le **cosinus** = côté adjacent divisé par hypoténuse.
Le **sinus** = côté opposé divisé par hypoténuse.
La **tangente** = côté opposé divisé par côté adjacent.
:::

# Les formules

## Le cosinus : la part qui va dans la direction voulue

Dans le triangle $ABC$ rectangle en $B$ :

$$\cos \widehat{BAC} = \frac{\text{côté adjacent à } \widehat{BAC}}{\text{hypoténuse}} = \frac{AB}{AC}$$

Le cosinus est un nombre **sans unité**, compris entre 0 et 1 pour un angle aigu. En multipliant les deux membres par l'hypoténuse, on obtient le côté adjacent :

$$AB = AC \times \cos \widehat{BAC}$$

Par exemple, une hypoténuse de 10 cm et un angle de 60° donnent un côté adjacent de $10 \times \cos 60° = 10 \times 0{,}5 = 5$ cm.

On note souvent un angle par une lettre grecque : $\theta$ (thêta), $\alpha$ (alpha) ou $\beta$ (bêta). Pour une force de valeur $F$ inclinée d'un angle $\theta$ sur la direction voulue, la part utile vaut $F \times \cos\theta$.

::: demonstration Le cosinus ne dépend que de l'angle

**Données.** $ABC$ et $AB'C'$, deux triangles rectangles en $B$ et en $B'$, avec le même angle aigu $\widehat{A}$. On les pose l'un sur l'autre : $B'$ est sur $[AB)$ et $C'$ sur $[AC)$.

**On cherche.** À montrer que le quotient du côté adjacent par l'hypoténuse est le même dans les deux triangles.

**Raisonnement.** Démonstration directe : les côtés opposés à $\widehat{A}$ sont parallèles, donc le théorème de Thalès s'applique.

**Étape 1, deux droites parallèles.** $(BC)$ et $(B'C')$ sont toutes les deux perpendiculaires à $(AB)$. Deux droites perpendiculaires à une même droite sont parallèles.

**Étape 2, l'égalité des quotients.**

:::: calcul Le même quotient dans les deux triangles
- [3] Le théorème de Thalès, avec $(BC)$ parallèle à $(B'C')$, donne :

  $$\frac{AB'}{AB} = \frac{AC'}{AC}$$

- [4] On multiplie les deux membres par $AB$, qui n'est pas nul :

  $$AB' = \frac{AC' \times AB}{AC}$$

- [1] On divise les deux membres par $AC'$, qui n'est pas nul :

  $$\frac{AB'}{AC'} = \frac{AB}{AC}$$

::::

**Conclusion.** Le quotient ne change pas quand on agrandit le triangle : il ne dépend que de l'angle. On peut donc lui donner un nom, $\cos \widehat{A}$ ; c'est un nombre sans unité.

**Source.** [Daniel Perrin, *Autour du théorème de Thalès*, université Paris-Saclay, première partie, théorème-définition du cosinus](https://www.imo.universite-paris-saclay.fr/~daniel.perrin/Conferences/ThalesDP.pdf). L'égalité de l'étape 2 est le théorème 13 de la [leçon 18 de préparation au CAPES, *Proportionnalité et géométrie*, université Lyon 1](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L18_proportionalite_geometrie.pdf)

:::

## Le sinus : la part perpendiculaire

$$\sin \widehat{BAC} = \frac{\text{côté opposé à } \widehat{BAC}}{\text{hypoténuse}} = \frac{BC}{AC}$$

De même, $BC = AC \times \sin \widehat{BAC}$, et la part perpendiculaire d'une force vaut $F \times \sin\theta$.

**Ce que cela représente.**

- **Données.** Un triangle rectangle d'hypoténuse $AC = 1$ et d'angle $\widehat{A}$.
- **Méthode.** On remplace l'hypoténuse par 1 dans les quotients : $\cos \widehat{A} = AB / 1 = AB$ et $\sin \widehat{A} = BC / 1 = BC$.
- **Résultat.** Pour $\widehat{A} = 30°$ : $AB = \cos 30° \approx 0{,}87$ et $BC = \sin 30° = 0{,}5$ (dessin 1).
- **Interprétation.** Le cosinus et le sinus **sont** des longueurs : quand l'angle augmente, le côté adjacent raccourcit et le côté opposé s'allonge (dessin 2).

![1. Un triangle rectangle d'hypoténuse 1 et d'angle 30° : le côté adjacent mesure cos 30° ≈ 0,87, le côté opposé sin 30° = 0,5. 2. Le même triangle pour 10°, 30°, 50° et 70° : plus l'angle augmente, plus le côté adjacent (cosinus) raccourcit et plus le côté opposé (sinus) s'allonge](img/trigo-triangle-unite.svg)

::: demonstration Le sinus ne dépend que de l'angle

**Données.** Les deux triangles précédents : $ABC$ rectangle en $B$, $AB'C'$ rectangle en $B'$, avec le même angle aigu $\widehat{A}$ et $(BC)$ parallèle à $(B'C')$.

**On cherche.** À montrer que le quotient du côté opposé par l'hypoténuse est le même dans les deux triangles.

**Raisonnement.** Démonstration directe : on utilise le troisième quotient du théorème de Thalès, celui des côtés parallèles.

**Étape unique, l'égalité des quotients.**

:::: calcul Le côté opposé et l'hypoténuse
- [3] Le théorème de Thalès donne aussi :

  $$\frac{B'C'}{BC} = \frac{AC'}{AC}$$

- [4] On multiplie les deux membres par $BC$, qui n'est pas nul :

  $$B'C' = \frac{AC' \times BC}{AC}$$

- [1] On divise les deux membres par $AC'$, qui n'est pas nul :

  $$\frac{B'C'}{AC'} = \frac{BC}{AC}$$

::::

**Conclusion.** Le quotient du côté opposé par l'hypoténuse ne dépend que de l'angle : c'est $\sin \widehat{A}$, un nombre sans unité.

**Source.** [Préparation au CAPES, *Leçon 18, Proportionnalité et géométrie*, université Lyon 1, théorème 13, « Théorème de Thalès, forme usuelle »](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L18_proportionalite_geometrie.pdf) pour l'égalité des trois quotients.

:::

## La tangente : la pente

$$\tan \widehat{BAC} = \frac{\text{côté opposé à } \widehat{BAC}}{\text{côté adjacent à } \widehat{BAC}} = \frac{BC}{AB}$$

La tangente compare les deux côtés de l'angle droit : c'est une **pente**, la hauteur dont on monte quand on avance de 1.

**Ce que cela représente.**

- **Données.** Une rampe : on avance de 1 à l'horizontale et on monte de $\tan \widehat{A}$.
- **Méthode.** $\tan \widehat{A} = \text{montée} / \text{avancée}$, la pente de la rampe.
- **Résultat.** $\tan 45° = 1$ : on monte autant qu'on avance. Une pente de 10 % donne $\tan \widehat{A} = 0{,}1$, soit $\widehat{A} \approx 5{,}7°$.
- **Interprétation.** Plus l'angle se rapproche de 90°, plus la rampe est raide et plus la tangente est grande (dessin).

![Une rampe : on avance de 1 et on monte de tan A. Pour 20°, la montée vaut 0,36 ; pour 45°, elle vaut 1 ; pour 60°, elle vaut 1,73](img/trigo-triangle-tangente.svg)

::: demonstration La tangente est le quotient du sinus par le cosinus

**Données.** Un triangle $ABC$ rectangle en $B$, d'hypoténuse $AC$.

**On cherche.** Un lien entre $\tan \widehat{A}$, $\sin \widehat{A}$ et $\cos \widehat{A}$.

**Raisonnement.** Démonstration directe : on écrit les deux côtés de l'angle droit avec l'hypoténuse, puis on simplifie.

**Étape unique, le quotient.**

:::: calcul De la définition au quotient
- [3] On part de la définition de la tangente :

  $$\tan \widehat{A} = \frac{BC}{AB}$$

- [4] On remplace $BC$ par $AC \times \sin \widehat{A}$ et $AB$ par $AC \times \cos \widehat{A}$ :

  $$\tan \widehat{A} = \frac{AC \times \sin \widehat{A}}{AC \times \cos \widehat{A}}$$

- [1] On simplifie par $AC$, qui n'est pas nul :

  $$\tan \widehat{A} = \frac{\sin \widehat{A}}{\cos \widehat{A}}$$

::::

**Conclusion.** La tangente est le quotient du sinus par le cosinus. Comme eux, elle ne dépend que de l'angle et n'a pas d'unité.

**Source.** [Préparation au CAPES, *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1, diapositive 5](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf)

:::

## Retrouver un angle à la calculatrice

Si l'on connaît deux côtés d'un triangle rectangle, on calcule d'abord le quotient, puis on retrouve l'angle avec la touche Arccos, Arcsin ou Arctan de la calculatrice, **réglée en degrés**. Sur une copie, on écrit :

$$\tan \widehat{A} = 0{,}3 \quad \text{donc, à la calculatrice,} \quad \widehat{A} \approx 16{,}7°$$

Quelques valeurs approchées à reconnaître :

| Angle | 30° | 45° | 60° |
|---|---|---|---|
| $\cos$ | $\approx 0{,}87$ | $\approx 0{,}71$ | $0{,}5$ |
| $\sin$ | $0{,}5$ | $\approx 0{,}71$ | $\approx 0{,}87$ |
| $\tan$ | $\approx 0{,}58$ | $1$ | $\approx 1{,}73$ |

| Symbole | Ce qu'il donne | Exemple à l'atelier |
|---|---|---|
| $\cos \widehat{A}$ | part **le long** de la direction voulue | force utile d'un vérin incliné |
| $\sin \widehat{A}$ | part **perpendiculaire** | force reprise par le guidage |
| $\tan \widehat{A}$ | pente : montée pour une avancée de 1 | chanfrein, fraisure, rampe |

::: demonstration Une tangente donnée correspond à un seul angle aigu

**Données.** Un nombre positif $q$.

**On cherche.** À montrer qu'il existe un angle aigu de tangente $q$, et un seul.

**Raisonnement.** Démonstration directe : on construit une rampe d'avancée 1, puis on compare deux rampes.

**Étape 1, un angle existe.**

:::: calcul La rampe de montée q
- [3] On trace un triangle $ABC$ rectangle en $B$, avec $AB = 1$ et $BC = q$.
- [4] La tangente est le quotient du côté opposé par le côté adjacent :

  $$\tan \widehat{A} = \frac{BC}{AB} = \frac{q}{1}$$

- [1] L'angle $\widehat{A}$ convient :

  $$\tan \widehat{A} = q$$

::::

**Étape 2, il n'y en a qu'un.** Gardons $A$, $B$ et l'avancée $AB = 1$. Si l'angle augmente, la rampe passe au-dessus de la précédente et coupe la verticale de $B$ plus haut. La montée, donc la tangente, est plus grande. Deux angles aigus différents ont donc deux tangentes différentes.

**Conclusion.** À chaque nombre positif $q$ correspond un seul angle aigu : c'est lui que donne la touche Arctan, en degrés.

**Source.** [Jérôme Germoni, *Fonctions trigonométriques*, université Lyon 1, 2011, § 1.0.6, proposition 3](https://licence-math.univ-lyon1.fr/lib/exe/fetch.php?media=pmi%3Aalgebre_trigonometrie.pdf) pour l'énoncé, démontré là avec les outils de la licence.

:::

## Approfondissement : cos² + sin² = 1 et les valeurs exactes

Dans le triangle d'hypoténuse 1, les côtés de l'angle droit mesurent $\cos \widehat{A}$ et $\sin \widehat{A}$. Le [théorème de Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md#le-theoreme) donne donc une égalité vraie pour tout angle aigu. On écrit $\cos^2 \widehat{A}$ pour le carré de $\cos \widehat{A}$ :

$$\cos^2 \widehat{A} + \sin^2 \widehat{A} = 1$$

Par exemple, avec $\cos 30° \approx 0{,}866$ et $\sin 30° = 0{,}5$ :

$$0{,}866^2 + 0{,}5^2 \approx 0{,}75 + 0{,}25 = 1$$

Les valeurs exactes $\cos 30° = \sqrt{3} / 2$ et $\cos 45° = \sqrt{2} / 2$ s'obtiennent avec le triangle équilatéral et le carré ; elles seront utilisées en Première, avec le cercle trigonométrique.

::: demonstration La somme des carrés du cosinus et du sinus

**Données.** Un triangle $ABC$ rectangle en $B$.

**On cherche.** La valeur de $\cos^2 \widehat{A} + \sin^2 \widehat{A}$.

**Raisonnement.** Démonstration directe : on divise l'égalité de Pythagore par le carré de l'hypoténuse.

**Étape unique, de Pythagore à la relation.**

:::: calcul Diviser par le carré de l'hypoténuse
- [3] Le triangle est rectangle en $B$, donc d'après le théorème de Pythagore :

  $$AB^2 + BC^2 = AC^2$$

- [3] On divise chaque terme par $AC^2$, qui n'est pas nul :

  $$\frac{AB^2}{AC^2} + \frac{BC^2}{AC^2} = 1$$

- [4] Un quotient de carrés est le carré du quotient :

  $$\left(\frac{AB}{AC}\right)^2 + \left(\frac{BC}{AC}\right)^2 = 1$$

- [1] On reconnaît le cosinus et le sinus de $\widehat{A}$ :

  $$\cos^2 \widehat{A} + \sin^2 \widehat{A} = 1$$

::::

**Conclusion.** Pour tout angle aigu, la somme des carrés du cosinus et du sinus vaut 1, un nombre sans unité.

**Source.** [Préparation au CAPES, *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1, diapositive 5](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf)

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pythagore<br/>(fil 2)"] --> N["cos, sin, tan<br/>triangle rectangle"]
    T["Thalès<br/>(fil 2)"] --> N
    N --> R["Radians et<br/>cercle trigo"]
    N --> PS["Produit scalaire<br/>(fil 2)"]
    R --> V["Complexes,<br/>vibrations"]
```

Le théorème de [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) relie les trois **longueurs** d'un triangle rectangle. Le théorème de [Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md) dit que les quotients de longueurs ne changent pas quand on agrandit la figure. La trigonométrie ajoute l'**angle** : avec un côté et un angle aigu, on retrouve tout le triangle.

La suite du fil prolonge cette idée. Le [cercle trigonométrique](radians-cercle-trigo.md) fait tourner l'hypoténuse de longueur 1 au-delà de 90°. Le [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) (fil 2) étend $F \times \cos\theta$ à deux vecteurs quelconques. Les [nombres complexes](nombres-complexes.md) et les [vibrations](transmissions-engrenages-vibrations.md) font varier l'angle avec le temps.

# Exemple travaillé

**Tirer une caisse par une poignée inclinée.** Un opérateur tire une caisse avec une force de 500 N, par une poignée inclinée de 30° sur l'horizontale. Quelle part de la force fait avancer la caisse, et quelle part la soulève ?

**Étape 1, repérer le triangle rectangle.** La flèche de la force, de 500 N, est l'**hypoténuse** (premier dessin). La part horizontale est le côté **adjacent** à l'angle de 30° ; la part verticale est le côté **opposé**.

**Étape 2, la part qui fait avancer.** Le côté adjacent est égal à l'hypoténuse multipliée par le cosinus :

$$F_h = 500 \times \cos 30° \approx 500 \times 0{,}866 \approx 433 \text{ N}$$

**Étape 3, la part qui soulève.** Le côté opposé est égal à l'hypoténuse multipliée par le sinus :

$$F_v = 500 \times \sin 30° = 500 \times 0{,}5 = 250 \text{ N}$$

**Étape 4, contrôler avec le théorème de Pythagore.** Les deux parts sont les côtés de l'angle droit, donc :

$$\sqrt{433^2 + 250^2} = \sqrt{187\,489 + 62\,500} = \sqrt{249\,989} \approx 500 \text{ N}$$

On retrouve bien la valeur de la force.

**Étape 5, et si l'angle change ?** On trace les deux parts en fonction de l'angle, de 0° à 90°.

![Les courbes de la part horizontale 500 cos θ (bleu) et de la part verticale 500 sin θ (orange) pour θ de 0° à 90° ; en 30°, 433 N et 250 N ; les deux courbes se croisent en 45° à 354 N](img/trigo-triangle-graphe-ex.svg)

**Sur le graphe.**

- **À 0°.** La poignée est horizontale et le triangle est aplati. La calculatrice donne $\cos 0° = 1$ : les 500 N font avancer, rien ne soulève. À 90°, c'est l'inverse.
- **En 30°.** On lit les valeurs calculées, 433 N (bleu) et 250 N (orange).
- **En 45°.** Les deux courbes se croisent, les deux parts sont égales :

  $$500 \times \cos 45° \approx 500 \times 0{,}707 \approx 354 \text{ N}$$

- **Interprétation.** La courbe bleue diminue lentement au début : de 0° à 30°, on ne perd que $500 - 433 = 67$ N. Relever un peu la poignée coûte peu ; la relever beaucoup coûte cher.

# Pièges classiques

> **Piège classique** : confondre le côté adjacent et le côté opposé.
>
> - **Copie fautive.** « Le triangle $ABC$ est rectangle en $B$, donc $\cos \widehat{BCA} = AB / AC$. »
> - **Diagnostic.** $AB$ est le côté adjacent à $\widehat{BAC}$. Pour l'angle $\widehat{BCA}$, c'est le côté **opposé**.
> - **Correction.** $\cos \widehat{BCA} = BC / AC$. Avant d'écrire un quotient, nommez les trois côtés pour l'angle choisi.

> **Piège n°2** : prendre un cosinus pour un angle.
>
> - **Copie fautive.** « $\cos \widehat{A} = 0{,}5$, donc l'angle mesure 0,5°. »
> - **Diagnostic.** 0,5 est un quotient de longueurs, un nombre sans unité.
> - **Correction.** On utilise la touche Arccos de la calculatrice : elle donne $\widehat{A} = 60°$.

> **Piège n°3** : calculer avec une calculatrice réglée en radians.
>
> - **Copie fautive.** « $500 \times \cos 30° \approx 77$ N. »
> - **Diagnostic.** En radians, une autre unité d'angle, la calculatrice affiche $\cos 30 \approx 0{,}154$ au lieu de $0{,}866$.
> - **Correction.** On passe en degrés : $500 \times 0{,}866 \approx 433$ N. Le test : en degrés, $\cos 60$ donne exactement $0{,}5$.

> **Piège n°4** : utiliser le cosinus, le sinus ou la tangente dans un triangle qui n'est pas rectangle.
>
> - **Copie fautive.** « Un triangle a un angle de 50° et un grand côté de 8 cm, donc un côté mesure $8 \times \cos 50°$. »
> - **Diagnostic.** Rien ne dit que le triangle a un angle droit. Sans lui, il n'y a pas d'hypoténuse.
> - **Correction.** On trace d'abord une hauteur, pour travailler dans un triangle rectangle.

> **Piège n°5** : croire qu'un angle deux fois plus grand donne une pente deux fois plus grande.
>
> - **Copie fautive.** « $\tan 30° \approx 0{,}58$, donc $\tan 60° \approx 1{,}16$. »
> - **Diagnostic.** La pente et l'angle ne sont pas proportionnels.
> - **Correction.** On refait le calcul : $\tan 60° \approx 1{,}73$, soit trois fois plus que $\tan 30°$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Hauteur atteinte par une échelle

**Difficulté : 1/5**

Une échelle de 3 m est appuyée contre un mur vertical. Elle fait un angle de 70° avec le sol horizontal. À quelle hauteur arrive-t-elle sur le mur ? À quelle distance du mur se trouve son pied ?

**Solution**

L'échelle, le mur et le sol forment un triangle rectangle ; l'échelle en est l'hypoténuse.

1. **Hauteur.** La hauteur est le côté **opposé** à l'angle de 70° : on utilise le sinus.

   $$h = 3 \times \sin 70° \approx 3 \times 0{,}940 \approx 2{,}82 \text{ m}$$

2. **Distance au mur.** La distance est le côté **adjacent** à l'angle de 70° : on utilise le cosinus.

   $$d = 3 \times \cos 70° \approx 3 \times 0{,}342 \approx 1{,}03 \text{ m}$$

::: demonstration

**Données.** Triangle rectangle au pied du mur ; hypoténuse (l'échelle) $L = 3$ m ; angle avec le sol $\alpha = 70°$.

**On cherche.** La hauteur $h$ atteinte sur le mur et la distance $d$ du pied au mur.

**Raisonnement.** Démonstration directe : on nomme les côtés pour l'angle $\alpha$, puis on applique le sinus et le cosinus.

**Étape 1, les formules.**

:::: calcul La hauteur et la distance en fonction de L
- [3] $h$ est le côté opposé à $\alpha$ et $L$ l'hypoténuse :

  $$\sin\alpha = \frac{h}{L}$$

- [4] On multiplie les deux membres par $L$ :

  $$h = L \times \sin\alpha$$

- [3] $d$ est le côté adjacent à $\alpha$ :

  $$\cos\alpha = \frac{d}{L}$$

- [1] On multiplie les deux membres par $L$ :

  $$d = L \times \cos\alpha$$

::::

**Étape 2, application numérique.** La calculatrice est en degrés :

$$h = 3 \times \sin 70° \approx 2{,}82 \text{ m}$$

Pour la distance, on remplace de même :

$$d = 3 \times \cos 70° \approx 1{,}03 \text{ m}$$

**Conclusion.** L'échelle arrive à environ 2,82 m de haut, et son pied est à environ 1,03 m du mur.

:::

```python run
from math import sin, cos, radians

LADDER = 3     # m, length of the ladder
ANGLE = 70     # degrees, angle with the floor


def fr(value):
    return f"{value:.2f}".replace(".", ",")


height = LADDER * sin(radians(ANGLE))
distance = LADDER * cos(radians(ANGLE))
print(f"hauteur atteinte : {fr(height)} m")
print(f"distance du pied au mur : {fr(distance)} m")
```

![Exercice 1 : échelle de 3 m appuyée contre un mur vertical, à l'échelle, inclinée de 70° sur le sol ; hauteur atteinte 3 × sin 70° ≈ 2,82 m (côté opposé) ; pied à 3 × cos 70° ≈ 1,03 m du mur (côté adjacent)](img/trigo-triangle-echelle.svg)

**Sur le graphe.**

- **Hypoténuse.** L'échelle (bleu), en face de l'angle droit marqué au pied du mur.
- **Côté opposé.** La hauteur sur le mur (orange), 2,82 m.
- **Côté adjacent.** La distance au sol (vert), 1,03 m : elle touche l'angle de 70°.
- **Interprétation.** Plus l'échelle est droite, plus elle monte haut, mais plus elle risque de basculer en arrière. Trop penchée, elle risque de glisser.

## Exercice 2 — Largeur d'une fraisure

**Difficulté : 2/5**

Une fraisure est le logement conique d'une vis à tête fraisée. Son demi-angle est l'angle entre l'axe de la vis et le flanc du cône. Il mesure 45°, et la profondeur est de 3 mm. De combien s'élargit-elle de chaque côté, à la surface ? Même question avec un demi-angle de 30°.

**Solution**

1. **Repérer le triangle rectangle.** On le voit dans la coupe, le long du flanc de la fraisure. La profondeur (3 mm) est le côté **adjacent** au demi-angle $\alpha$ ; l'élargissement est le côté **opposé**. Leur quotient est la tangente de $\alpha$ :

   $$\tan\alpha = \frac{\text{élargissement}}{\text{profondeur}} \qquad \text{donc} \qquad \text{élargissement} = 3 \times \tan\alpha$$

2. **À 45°.** $\tan 45° = 1$ :

   $$3 \times 1 = 3 \text{ mm}$$

3. **À 30°.** $\tan 30° \approx 0{,}577$ :

   $$3 \times 0{,}577 \approx 1{,}73 \text{ mm}$$

   Une fraisure plus pointue (30°) s'élargit moins qu'une fraisure à 45°.

::: demonstration

**Données.** Profondeur $p = 3$ mm ; demi-angle $\alpha = 45°$, puis $\alpha = 30°$.

**On cherche.** L'élargissement $e$ de chaque côté.

**Raisonnement.** Démonstration directe : de la définition de la tangente à la valeur de $e$.

**Étape 1, la formule.**

:::: calcul L'élargissement en fonction de la profondeur
- [3] Dans le triangle rectangle de la coupe, $p$ est le côté adjacent à $\alpha$ et $e$ le côté opposé :

  $$\tan\alpha = \frac{e}{p}$$

- [4] On multiplie les deux membres par $p$, qui n'est pas nul :

  $$\tan\alpha \times p = e$$

- [1] On obtient l'élargissement :

  $$e = p \times \tan\alpha$$

::::

**Étape 2, demi-angle de 45°.** La tangente de 45° vaut 1 :

$$e = 3 \times \tan 45° = 3 \text{ mm}$$

**Étape 3, demi-angle de 30°.** La calculatrice, en mode degrés, donne $\tan 30° \approx 0{,}577$ :

$$e \approx 3 \times 0{,}577 \approx 1{,}73 \text{ mm}$$

**Conclusion.** La fraisure s'élargit de 3 mm de chaque côté avec un demi-angle de 45°, et d'environ 1,73 mm avec un demi-angle de 30°.

:::

```python run
from math import tan, radians

DEPTH = 3  # mm, depth of the countersink

for half_angle in (45, 30):
    widening = DEPTH * tan(radians(half_angle))  # Python uses radians
    text = f"{widening:.2f}".replace(".", ",")
    print(f"demi-angle {half_angle}° : élargissement {text} mm")
```

![1. Coupe d'une fraisure de profondeur 3 mm et de demi-angle α : l'élargissement est le côté opposé. 2. La courbe de l'élargissement 3 tan α pour α de 0° à 60° : 1,73 mm à 30°, 3 mm à 45°, 5,2 mm à 60°](img/trigo-triangle-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe.** Celle de $3 \times \tan\alpha$ part de 0 (une fraisure de demi-angle nul serait un simple trou droit).
- **Lectures.** $3 \times \tan 30° \approx 1{,}73$ mm ; $3 \times \tan 45° = 3$ mm ; $3 \times \tan 60° \approx 3 \times 1{,}732 \approx 5{,}2$ mm.
- **Interprétation.** La tangente augmente très vite quand l'angle se rapproche de 90° : une fraisure très ouverte devient très large.

## Exercice 3 — Angle d'une rampe de chargement

**Difficulté : 3/5**

Une rampe permet de monter un chariot sur un quai de 1,2 m de haut. Elle commence à 4 m du quai, mesurés à l'horizontale.

1. Calculer l'angle de la rampe avec le sol, arrondi au dixième de degré.
2. Calculer la longueur de la rampe.
3. Les chariots de l'atelier ne montent pas une rampe de plus de 20° : la rampe convient-elle ?

**Solution**

1. **Angle.** On connaît le côté opposé à l'angle (la hauteur, 1,2 m) et le côté adjacent (l'avancée, 4 m) : on utilise la tangente.

   On remplace par les longueurs de l'énoncé, en mètres :

   $$\tan\alpha = \frac{1{,}2}{4} = 0{,}3$$

   À la calculatrice, $\alpha \approx 16{,}7°$.

2. **Longueur.** La rampe est l'hypoténuse. D'après le théorème de Pythagore :

   $$L = \sqrt{4^2 + 1{,}2^2} = \sqrt{16 + 1{,}44} = \sqrt{17{,}44} \approx 4{,}18 \text{ m}$$

   Contrôle par le cosinus :

   $$L = \frac{4}{\cos 16{,}7°} \approx \frac{4}{0{,}958} \approx 4{,}18 \text{ m}$$

3. **Contrôle.** $16{,}7° < 20°$ : la rampe convient. L'angle limite de 20° correspond à une pente $\tan 20° \approx 0{,}36$, soit une hauteur de $4 \times 0{,}36 \approx 1{,}46$ m pour la même avancée.

::: demonstration

**Données.** Triangle rectangle : hauteur $h = 1{,}2$ m (côté opposé à $\alpha$), avancée $d = 4$ m (côté adjacent à $\alpha$).

**On cherche.** L'angle $\alpha$, puis la longueur $L$ de la rampe.

**Raisonnement.** Démonstration directe : la tangente donne l'angle, le théorème de Pythagore la longueur.

**Étape 1, les formules.**

:::: calcul L'angle et la longueur avec h et d
- [3] On connaît le côté opposé et le côté adjacent :

  $$\tan\alpha = \frac{h}{d}$$

- [3] Le triangle est rectangle, donc d'après le théorème de Pythagore :

  $$L^2 = d^2 + h^2$$

- [4] $L$ est une longueur, donc positive : on prend la racine carrée.
- [1] La longueur de la rampe :

  $$L = \sqrt{d^2 + h^2}$$

::::

**Étape 2, l'angle.** On remplace par les longueurs de l'énoncé, en mètres :

$$\tan\alpha = \frac{1{,}2}{4} = 0{,}3$$

À la calculatrice (touche Arctan, en degrés), l'angle mesure environ 16,7°. Or $16{,}7° < 20°$.

**Étape 3, la longueur.** On remplace de même :

$$L = \sqrt{4^2 + 1{,}2^2} = \sqrt{17{,}44} \approx 4{,}18 \text{ m}$$

**Conclusion.** La rampe fait un angle d'environ 16,7° avec le sol et mesure environ 4,18 m ; elle convient aux chariots de l'atelier.

:::

```python run
from math import atan, degrees, sqrt

HEIGHT = 1.2    # m, height of the platform
ADVANCE = 4     # m, horizontal length
MAX_ANGLE = 20  # degrees, limit of the carts


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


angle = degrees(atan(HEIGHT / ADVANCE))
ramp = sqrt(ADVANCE**2 + HEIGHT**2)
print(f"angle : {fr(angle, 1)}° ; longueur : {fr(ramp, 2)} m")
print("la rampe convient" if angle <= MAX_ANGLE else "trop raide")
```

![La courbe de la pente tan α pour α de 0° à 30° : la pente 0,3 correspond à 16,7°, et l'angle limite 20° à une pente de 0,36](img/trigo-triangle-graphe-ex2.svg)

**Sur le graphe.**

- **Lecture à l'envers.** On part de la pente 0,3 sur l'axe vertical, on rejoint la courbe, on descend : $\tan\alpha = 0{,}3$ donne $\alpha \approx 16{,}7°$.
- **Calculatrice.** C'est exactement ce que fait la touche Arctan.
- **Limite des chariots.** $\tan 20° \approx 0{,}36 > 0{,}3$ : elle est plus à droite.
- **Interprétation.** $16{,}7° < 20°$ : il reste de la marge.

## Exercice 4 — Mesurer la hauteur d'un silo

**Difficulté : 3/5**

Pour vérifier la hauteur d'un silo, un technicien se place à 25 m de sa paroi, sur un sol horizontal. Son œil est à 1,6 m du sol. Avec un clinomètre (un rapporteur à viseur), il voit le sommet du silo sous un angle de 38° au-dessus de l'horizontale.

1. Calculer la hauteur du silo, arrondie au centimètre.
2. Un collègue fait la même visée à 40 m du silo. Quel angle doit-il lire ?

**Solution**

1. **Hauteur.** Le triangle rectangle part de l'œil. Le côté adjacent à l'angle de 38° est la distance horizontale, 25 m. Le côté opposé est la partie du silo au-dessus de l'œil. On utilise la tangente :

   $$25 \times \tan 38° \approx 25 \times 0{,}7813 \approx 19{,}53 \text{ m}$$

   On ajoute la hauteur de l'œil : $1{,}6 + 19{,}53 \approx 21{,}13$ m.

2. **À 40 m.** La partie au-dessus de l'œil ne change pas, 19,53 m ; le côté adjacent devient 40 m :

   $$\tan\beta \approx \frac{19{,}53}{40} \approx 0{,}488$$

   À la calculatrice (touche Arctan), $\beta \approx 26{,}0°$.

::: demonstration

**Données.** Distance horizontale $D = 25$ m ; hauteur de l'œil $e = 1{,}6$ m ; angle de visée $\alpha = 38°$ ; seconde distance $D' = 40$ m.

**On cherche.** La hauteur $H$ du silo, puis l'angle $\beta$ lu à 40 m.

**Raisonnement.** Démonstration directe : la tangente dans le triangle rectangle de visée, puis l'Arctan.

**Étape 1, le triangle de visée.** L'horizontale de l'œil est perpendiculaire à la paroi verticale. Le triangle formé par l'œil, le pied de cette horizontale sur la paroi et le sommet est donc rectangle. Pour l'angle $\alpha$, $D$ est le côté adjacent et la partie $u$ du silo au-dessus de l'œil est le côté opposé.

**Étape 2, les formules.**

:::: calcul La hauteur du silo et le second angle
- [3] On applique la tangente dans le triangle de visée :

  $$\tan\alpha = \frac{u}{D}$$

- [4] On multiplie les deux membres par $D$ :

  $$u = D \times \tan\alpha$$

- [3] L'œil est à la hauteur $e$ du sol, donc on l'ajoute :

  $$H = e + D \times \tan\alpha$$

- [1] À la distance $D'$, le côté opposé vaut toujours $u$ :

  $$\tan\beta = \frac{u}{D'}$$

::::

**Étape 3, la hauteur du silo.** On remplace par les valeurs :

$$u = 25 \times \tan 38° \approx 19{,}53 \text{ m}$$

On ajoute la hauteur de l'œil :

$$H \approx 1{,}6 + 19{,}53 \approx 21{,}13 \text{ m}$$

**Étape 4, l'angle à 40 m.** On remplace dans la dernière formule :

$$\tan\beta \approx \frac{19{,}53}{40} \approx 0{,}488$$

La touche Arctan donne environ 26,0°.

**Conclusion.** Le silo mesure environ 21,13 m ; à 40 m, le collègue doit lire un angle d'environ 26,0°.

:::

```python run
from math import tan, atan, radians, degrees

DISTANCE = 25        # m, horizontal distance to the silo
EYE = 1.6            # m, height of the eye
SIGHT_ANGLE = 38     # degrees, read on the clinometer
FAR_DISTANCE = 40    # m, second position


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


above_eye = DISTANCE * tan(radians(SIGHT_ANGLE))
height = EYE + above_eye
far_angle = degrees(atan(above_eye / FAR_DISTANCE))
print(f"partie au-dessus de l'œil : {fr(above_eye)} m")
print(f"hauteur du silo : {fr(height)} m")
print(f"angle à lire à {FAR_DISTANCE} m : {fr(far_angle, 1)}°")
```

![Exercice 4 : mesure de la hauteur d'un silo, à l'échelle ; l'œil de l'opérateur est à 1,6 m du sol, à 25 m du silo ; il voit le sommet sous un angle de 38° ; partie au-dessus de l'œil 25 × tan 38° ≈ 19,53 m ; hauteur du silo ≈ 21,13 m](img/trigo-triangle-silo.svg)

**Sur le graphe.**

- **Triangle de visée.** Il part de l'œil, à 1,6 m du sol ; son angle droit est sur la paroi du silo.
- **Côté adjacent.** L'horizontale de 25 m (tirets verts).
- **Côté opposé.** La partie du silo au-dessus de l'œil (orange), 19,53 m.
- **Précision.** Avec 39° au lieu de 38°, on trouverait environ 0,71 m de plus. Le résultat au centimètre est un arrondi de calcul, pas la précision de la mesure.
- **Interprétation.** L'oubli le plus courant est la hauteur de l'œil : sans elle, on trouverait 19,53 m au lieu de 21,13 m.

## Exercice 5 — Installer un convoyeur incliné

**Difficulté : 4/5**

Un convoyeur à bande droit doit monter des cartons du sol jusqu'à une mezzanine, 2,5 m plus haut. Au-delà de 18° d'inclinaison, les cartons glissent sur la bande. Au sol, on dispose de 7 m de place, mesurés à l'horizontale.

1. Avec 7 m d'avancée, quel serait l'angle du convoyeur ? Convient-il ?
2. Quelle avancée faut-il au minimum pour respecter 18° ? Quelle est alors la longueur de la bande ?
3. Avec 7 m d'avancée et 18°, à quelle hauteur maximale pourrait-on monter ?

**Solution**

1. **Angle avec 7 m.** On connaît le côté opposé (2,5 m) et le côté adjacent (7 m) :

   $$\tan\alpha = \frac{2{,}5}{7} \approx 0{,}357$$

   La touche Arctan donne $\alpha \approx 19{,}7°$, plus que 18° : les cartons glisseraient.

2. **Avancée minimale.** À 18°, la hauteur reste le côté opposé. On isole le côté adjacent :

   $$d = \frac{2{,}5}{\tan 18°} \approx \frac{2{,}5}{0{,}3249} \approx 7{,}69 \text{ m}$$

   La bande est l'hypoténuse, donc on divise la hauteur par le sinus :

   $$L = \frac{2{,}5}{\sin 18°} \approx \frac{2{,}5}{0{,}3090} \approx 8{,}09 \text{ m}$$

3. **Hauteur maximale.** Avec 7 m et 18° : $7 \times \tan 18° \approx 7 \times 0{,}3249 \approx 2{,}27$ m, moins que les 2,5 m demandés.

   Il manque environ 0,7 m de place au sol. Sur le chantier, on arrondit l'avancée au-dessus : avec 7,70 m, l'angle reste sous 18°. Sinon, on monte en deux tronçons, avec un virage entre les deux.

::: demonstration

**Données.** Hauteur à monter $h = 2{,}5$ m ; place au sol $D = 7$ m ; angle maximal $\alpha_{\max} = 18°$.

**On cherche.** L'angle avec 7 m d'avancée, l'avancée $d$ et la longueur $L$ à 18°, puis la hauteur maximale $h_{\max}$ avec 7 m.

**Raisonnement.** Démonstration directe : dans le triangle rectangle du convoyeur, la tangente relie hauteur et avancée, le sinus relie hauteur et longueur de bande.

**Étape 1, les formules.**

:::: calcul Angle, avancée, longueur et hauteur
- [3] La hauteur est le côté opposé à $\alpha$ et la place au sol $D$ le côté adjacent :

  $$\tan\alpha = \frac{h}{D}$$

- [3] À l'angle maximal, avec l'avancée $d$, la même égalité s'écrit :

  $$\tan\alpha_{\max} = \frac{h}{d}$$

- [4] On multiplie par $d$, puis on divise par $\tan\alpha_{\max}$ :

  $$d = \frac{h}{\tan\alpha_{\max}}$$

- [4] La bande est l'hypoténuse : $\sin\alpha_{\max} = h / L$. On isole $L$ de la même façon :

  $$L = \frac{h}{\sin\alpha_{\max}}$$

- [1] Avec toute la place au sol et l'angle maximal, le côté opposé vaut :

  $$h_{\max} = D \times \tan\alpha_{\max}$$

::::

**Étape 2, l'angle avec 7 m.** On remplace par les longueurs de l'énoncé :

$$\tan\alpha = \frac{2{,}5}{7} \approx 0{,}357$$

La touche Arctan donne environ 19,7°. Or $19{,}7° > 18°$ : cette installation ne convient pas.

**Étape 3, l'installation à 18°.** L'avancée d'abord, la longueur de bande ensuite :

$$d = \frac{2{,}5}{\tan 18°} \approx 7{,}69 \text{ m}$$

La bande mesure :

$$L = \frac{2{,}5}{\sin 18°} \approx 8{,}09 \text{ m}$$

Contrôle par le théorème de Pythagore : $7{,}69^2 + 2{,}5^2 \approx 59{,}14 + 6{,}25 = 65{,}39$ et $8{,}09^2 \approx 65{,}45$, égalité à l'arrondi près.

**Étape 4, la hauteur maximale.** Dans 7 m, à 18° :

$$h_{\max} = 7 \times \tan 18° \approx 2{,}27 \text{ m}$$

**Conclusion.** Avec 7 m, le convoyeur serait incliné de 19,7° : trop raide. Pour 18°, il faut 7,69 m au sol et une bande de 8,09 m ; dans 7 m, on ne monte qu'à 2,27 m.

:::

```python run
from math import tan, sin, atan, radians, degrees

HEIGHT = 2.5       # m, height of the mezzanine
FLOOR = 7          # m, available horizontal length
MAX_ANGLE = 18     # degrees, beyond it the boxes slide


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


angle_7m = degrees(atan(HEIGHT / FLOOR))
verdict = "oui" if angle_7m <= MAX_ANGLE else "non"
print(f"angle avec {FLOOR} m : {fr(angle_7m, 1)}° ; convient : {verdict}")
floor_needed = HEIGHT / tan(radians(MAX_ANGLE))
belt = HEIGHT / sin(radians(MAX_ANGLE))
print(f"à {MAX_ANGLE}° : avancée {fr(floor_needed)} m ; bande {fr(belt)} m")
max_height = FLOOR * tan(radians(MAX_ANGLE))
print(f"hauteur maximale avec {FLOOR} m : {fr(max_height)} m")
```

![Exercice 5 : avancée au sol nécessaire, 2,5 / tan α, pour monter des cartons à 2,5 m de haut, quand l'angle α du convoyeur va de 10° à 30° ; la place disponible est de 7 m (ligne verte) ; à l'angle maximal de 18°, il faut 7,69 m ; avec 7 m, l'angle serait de 19,7°](img/trigo-triangle-convoyeur.svg)

**Sur le graphe.**

- **Courbe bleue.** L'avancée $2{,}5 / \tan\alpha$ diminue quand l'angle augmente : un convoyeur plus raide prend moins de place.
- **Zone verte.** Les angles permis, jusqu'à 18° (ligne violette).
- **Point orange.** À 18°, il faut 7,69 m, au-dessus de la ligne verte des 7 m disponibles.
- **Point rouge.** La courbe coupe la ligne des 7 m en 19,7°, hors de la zone permise.
- **Interprétation.** Aucun point de la courbe n'est à la fois dans la zone verte et sous les 7 m : un seul tronçon droit ne peut pas convenir.

## Exercice 6 — Retenir un chariot sur un banc incliné

**Difficulté : 4/5**

Un banc d'essai est incliné de 20° sur l'horizontale. Un chariot de poids 200 N (force verticale) y est retenu par un vérin **parallèle au plan incliné**. Les roulements du chariot reprennent la part du poids perpendiculaire au plan. On ne tient pas compte des frottements.

![Le banc incliné de 20° : le chariot, son poids P = 200 N vertical, partagé en une part le long du plan, P sin 20° ≈ 68 N, retenue par le vérin, et une part perpendiculaire au plan, P cos 20° ≈ 188 N, reprise par les roulements ; l'angle de 20° se retrouve entre le poids et la perpendiculaire au plan](img/trigo-triangle-banc.svg)

1. Quelle part du poids le vérin doit-il retenir ?
2. Quelle part du poids s'appuie sur les roulements ?
3. Le vérin développe une force de 100 N. Convient-il à 20° ? Jusqu'à quel angle peut-on incliner le banc ?

**Solution**

1. **Le long du plan.** L'angle entre le poids (vertical) et la perpendiculaire au plan mesure lui aussi 20° (voir la démonstration). Dans le triangle rectangle des forces, la part le long du plan est le côté **opposé** à cet angle :

   $$F_{\text{vérin}} = 200 \times \sin 20° \approx 200 \times 0{,}342 \approx 68{,}4 \text{ N}$$

2. **Perpendiculaire au plan.** C'est le côté **adjacent** :

   $$F_{\text{roulements}} = 200 \times \cos 20° \approx 200 \times 0{,}9397 \approx 187{,}9 \text{ N}$$

   Contrôle par le théorème de Pythagore : $68{,}4^2 + 187{,}9^2 \approx 4\,679 + 35\,306 = 39\,985$, très proche de $200^2 = 40\,000$.

3. **Le vérin.** À 20°, $68{,}4 \text{ N} < 100$ N : le vérin retient le chariot. L'angle limite est celui pour lequel la part le long du plan atteint 100 N :

   $$200 \times \sin\alpha = 100$$

   On divise les deux membres par 200 :

   $$\sin\alpha = \frac{100}{200} = 0{,}5$$

   La touche Arcsin donne $\alpha = 30°$. À cet angle, le vérin travaille à sa limite, **sans aucune marge**. On garde donc une réserve : un vérin 1,5 fois plus fort, soit 150 N, laisserait de la marge à 30°.

::: demonstration

**Données.** Poids $P = 200$ N, vertical ; plan incliné de $\alpha = 20°$ sur l'horizontale ; vérin de force maximale $F_{\max} = 100$ N, parallèle au plan.

**On cherche.** Les parts du poids le long du plan et perpendiculairement au plan, puis l'angle limite.

**Raisonnement.** Démonstration directe : la somme des angles d'un triangle place l'angle $\alpha$ dans le triangle des forces, puis le sinus et le cosinus donnent les deux parts.

**Étape 1, l'angle entre le poids et la perpendiculaire au plan.** On nomme $O$ le pied du plan incliné. La verticale qui passe par le chariot coupe le sol en $H$ et le plan en $K$ (points à ajouter au dessin).

:::: calcul L'angle α dans le triangle des forces
- [3] Le triangle $OHK$ a un angle $\alpha$ en $O$ et un angle droit en $H$. La somme de ses angles vaut 180°, donc :

  $$\widehat{OKH} = 90° - \alpha$$

- [4] La perpendiculaire au plan fait 90° avec le plan. On retire $\widehat{OKH}$ pour obtenir l'angle $\theta$ entre elle et la verticale :

  $$\theta = 90° - (90° - \alpha)$$

- [1] L'angle cherché est celui du plan :

  $$\theta = \alpha$$

::::

**Étape 2, les deux parts du poids.** Dans le triangle rectangle des forces, le poids est l'hypoténuse.

:::: calcul La part du vérin et celle des roulements
- [3] La part le long du plan est le côté opposé à $\alpha$ :

  $$\sin\alpha = \frac{F_{\text{vérin}}}{P}$$

- [4] On multiplie les deux membres par $P$ :

  $$F_{\text{vérin}} = P \times \sin\alpha$$

- [3] La part perpendiculaire est le côté adjacent :

  $$F_{\text{roulements}} = P \times \cos\alpha$$

- [1] Le vérin tient jusqu'à l'angle limite $\alpha_{\lim}$, où sa part atteint $F_{\max}$ :

  $$\sin\alpha_{\lim} = \frac{F_{\max}}{P}$$

::::

**Étape 3, application numérique.** Avec $\sin 20° \approx 0{,}342$ :

$$F_{\text{vérin}} \approx 200 \times 0{,}342 \approx 68{,}4 \text{ N}$$

Avec $\cos 20° \approx 0{,}9397$ :

$$F_{\text{roulements}} \approx 200 \times 0{,}9397 \approx 187{,}9 \text{ N}$$

**Étape 4, l'angle limite.** On remplace les deux forces :

$$\sin\alpha_{\lim} = \frac{100}{200} = 0{,}5$$

À la calculatrice (touche Arcsin), l'angle limite mesure 30°.

**Conclusion.** Le vérin retient 68,4 N et les roulements portent 187,9 N ; le vérin de 100 N convient jusqu'à 30°, sans marge à cet angle.

:::

```python run
from math import sin, cos, asin, radians, degrees

WEIGHT = 200    # N, weight of the cart
SLOPE = 20      # degrees, angle of the bench
CYLINDER = 100  # N, maximal force of the cylinder


def fr(value):
    return f"{value:.1f}".replace(".", ",")


along = WEIGHT * sin(radians(SLOPE))
across = WEIGHT * cos(radians(SLOPE))
max_angle = degrees(asin(CYLINDER / WEIGHT))
print(f"vérin : {fr(along)} N ; roulements : {fr(across)} N")
print(f"angle limite pour un vérin de {CYLINDER} N : {max_angle:.0f}°")
```

![Les courbes de la part retenue par le vérin, 200 sin α (orange), et de la part sur les roulements, 200 cos α (bleu), pour α de 0° à 60° ; en 20°, 68,4 N et 187,9 N ; la ligne des 100 N du vérin coupe la courbe orange en 30°](img/trigo-triangle-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe orange.** $200 \times \sin\alpha$, la force que le vérin doit retenir ; elle augmente avec l'angle.
- **Ligne violette.** La force du vérin, 100 N ; elle coupe la courbe orange en $\alpha = 30°$, car $200 \times \sin 30° = 100$ N.
- **Courbe bleue.** $200 \times \cos\alpha$ diminue : plus le banc est incliné, moins les roulements sont chargés.
- **Interprétation.** Tant que la courbe orange reste sous la ligne violette, le vérin tient.

**Le vérin se choisit avec le sinus, les roulements avec le cosinus** : partager la force en deux donne les deux cahiers des charges.

## Exercice 7 — Tracer et découper les parois d'une trémie (exercice pivot : fabrication)

**Difficulté : 5/5**

Une trémie distribue des granulés de plastique à une presse à injecter. Elle est faite de deux parois en tôle inclinées, fermées par deux flasques verticaux : sa coupe est un trapèze isocèle. L'ouverture du haut mesure 1,2 m, la sortie du bas 0,3 m, et la hauteur 0,9 m.

Les granulés ne s'écoulent bien que si chaque paroi fait **au moins 60°** avec l'horizontale. Un capteur de niveau bas $C$ doit être percé dans une paroi, à l'endroit où la largeur intérieure de la trémie vaut 0,6 m.

![Exercice 7, la trémie (coupe à l'échelle) : ouverture du haut 1,2 m, sortie 0,3 m, hauteur 0,9 m ; chaque paroi avance de 0,45 m ; angle α de la paroi avec l'horizontale ; les parois prolongées (tirets) se coupent en S, 0,3 m sous la sortie ; le capteur de niveau C est là où la largeur vaut 0,6 m, 0,3 m au-dessus de la sortie](img/trigo-triangle-tremie.svg)

**Rappel.** Le [théorème de Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) : dans un triangle rectangle, le carré de l'hypoténuse est égal à la somme des carrés des deux autres côtés.

**Rappel.** Le [théorème de Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md) : si deux droites parallèles coupent les côtés d'un triangle, elles forment un triangle réduit. Ses côtés sont proportionnels à ceux du grand triangle.

1. Calculer l'angle $\alpha$ d'une paroi avec l'horizontale. Les granulés s'écoulent-ils ?
2. Calculer la longueur d'une paroi, du bord bas au bord haut, pour la découpe de la tôle.
3. Les parois prolongées se coupent en un point $S$. Avec le théorème de Thalès, calculer la distance de $S$ à la sortie, puis la hauteur du capteur au-dessus de la sortie.
4. À quelle distance du bord bas, **mesurée le long de la tôle**, faut-il percer le trou du capteur ?

**Solution**

1. **Angle.** Chaque paroi avance de $(1{,}2 - 0{,}3) / 2 = 0{,}45$ m pour une hauteur de 0,9 m. Dans le triangle rectangle sous la paroi, $\tan\alpha = 0{,}9 / 0{,}45 = 2$, d'où $\alpha \approx 63{,}4°$. C'est plus que 60° : les granulés s'écoulent.
2. **Longueur de paroi.** D'après le théorème de Pythagore, $\sqrt{0{,}9^2 + 0{,}45^2} = \sqrt{1{,}0125} \approx 1{,}006$ m, soit 1 006 mm.
3. **Point $S$ et capteur.** Les largeurs sont horizontales, donc parallèles. On note $s$ la distance de $S$ à la sortie. Le théorème de Thalès donne :

   $$\frac{s}{s + 0{,}9} = \frac{0{,}3}{1{,}2}$$

   Le produit en croix donne $1{,}2\,s = 0{,}3\,s + 0{,}27$, puis $0{,}9\,s = 0{,}27$ et $s = 0{,}3$ m. L'ouverture est donc à 1,2 m de $S$.

   La largeur 0,6 m est la moitié de l'ouverture. Elle est donc à la moitié de cette distance, 0,6 m de $S$ : le capteur est 0,3 m au-dessus de la sortie.
4. **Perçage.** Le long de la tôle, la hauteur 0,3 m correspond à $0{,}3 / \sin\alpha \approx 0{,}335$ m : on perce à 335 mm du bord bas.

::: demonstration

**Données.** Ouverture $B = 1{,}2$ m ; sortie $b = 0{,}3$ m ; hauteur $H = 0{,}9$ m ; angle minimal 60° ; largeur au capteur $\ell = 0{,}6$ m.

**On cherche.** L'angle $\alpha$ et la longueur $p$ de la paroi. Puis la distance $s$ de $S$ à la sortie, la hauteur $h_C$ du capteur et la distance $c$ du perçage le long de la tôle.

**Raisonnement.** Démonstration directe : la tangente donne l'angle et le théorème de Pythagore la longueur de paroi. Le théorème de Thalès place le capteur, puis le sinus donne le report sur la tôle.

**Étape 1, l'angle et la longueur de paroi.**

:::: calcul La paroi en fonction de B, b et H
- [3] La trémie est symétrique : chaque paroi avance de la moitié de la différence des largeurs.

  $$a = \frac{B - b}{2}$$

- [3] Sous la paroi, le triangle rectangle a pour côté opposé à $\alpha$ la hauteur $H$ et pour côté adjacent l'avancée $a$ :

  $$\tan\alpha = \frac{H}{a}$$

- [4] La paroi est l'hypoténuse de ce triangle. D'après le théorème de Pythagore, $p^2 = H^2 + a^2$, et $p$ est positive.
- [1] La longueur de la paroi :

  $$p = \sqrt{H^2 + a^2}$$

::::

**Étape 2, le point $S$ et le capteur.** La sortie, la largeur $\ell$ et l'ouverture sont horizontales, donc parallèles. Le théorème de Thalès s'applique dans les triangles de sommet $S$.

:::: calcul Les hauteurs comptées depuis S
- [3] Le théorème de Thalès relie la sortie et l'ouverture :

  $$\frac{s}{s + H} = \frac{b}{B}$$

- [4] On fait le produit en croix, $B\,s = b\,s + b\,H$, puis on regroupe les termes en $s$ :

  $$s = \frac{b\,H}{B - b}$$

- [3] Le même théorème donne la distance $x$ de $S$ à la largeur $\ell$ :

  $$x = \frac{\ell}{B} \times (s + H)$$

- [4] Le capteur est à la hauteur $h_C$ au-dessus de la sortie :

  $$h_C = x - s$$

- [1] Le long de la tôle, $c$ est l'hypoténuse du petit triangle de côté opposé $h_C$, donc $\sin\alpha = h_C / c$ et :

  $$c = \frac{h_C}{\sin\alpha}$$

::::

**Étape 3, l'angle et la paroi en nombres.** L'avancée d'abord :

$$a = \frac{1{,}2 - 0{,}3}{2} = 0{,}45 \text{ m}$$

La tangente de l'angle :

$$\tan\alpha = \frac{0{,}9}{0{,}45} = 2$$

La touche Arctan donne environ 63,4°. Or $63{,}4° \geq 60°$ : les granulés s'écoulent. La longueur de paroi :

$$p = \sqrt{0{,}9^2 + 0{,}45^2} = \sqrt{1{,}0125} \approx 1{,}006 \text{ m}$$

**Étape 4, le point $S$ et le capteur en nombres.** La distance de $S$ à la sortie :

$$s = \frac{0{,}3 \times 0{,}9}{1{,}2 - 0{,}3} = 0{,}3 \text{ m}$$

La distance de $S$ au capteur :

$$x = \frac{0{,}6}{1{,}2} \times (0{,}3 + 0{,}9) = 0{,}6 \text{ m}$$

Le capteur est donc à $0{,}6 - 0{,}3 = 0{,}3$ m au-dessus de la sortie.

**Étape 5, le report sur la tôle.** Avec un sinus d'environ 0,894 :

$$c \approx \frac{0{,}3}{0{,}894} \approx 0{,}335 \text{ m}$$

Contrôle avec le théorème de Thalès le long de la paroi : $1{,}006 \times 0{,}3 / 0{,}9 \approx 0{,}335$ m.

**Conclusion.** Les parois font environ 63,4° avec l'horizontale : les granulés s'écoulent. Chaque paroi mesure 1 006 mm. Le point $S$ est 0,3 m sous la sortie. Le trou du capteur se perce à 335 mm du bord bas, le long de la tôle.

:::

```python run
from math import atan, sin, sqrt, degrees

TOP = 1.2          # m, upper opening
OUTLET = 0.3       # m, lower outlet
HEIGHT = 0.9       # m, height of the hopper
MIN_ANGLE = 60     # degrees, the pellets flow above it
SENSOR_WIDTH = 0.6  # m, inner width at the sensor


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


offset = (TOP - OUTLET) / 2
angle = atan(HEIGHT / offset)
flows = "oui" if degrees(angle) >= MIN_ANGLE else "non"
print(f"avancée : {fr(offset, 2)} m ; angle : {fr(degrees(angle), 1)}°")
print(f"écoulement : {flows}")
wall = sqrt(HEIGHT ** 2 + offset ** 2)
print(f"longueur de paroi : {fr(wall)} m")
apex = OUTLET * HEIGHT / (TOP - OUTLET)
sensor_height = SENSOR_WIDTH / TOP * (apex + HEIGHT) - apex
print(f"S est à {fr(apex, 1)} m sous la sortie")
print(f"capteur à {fr(sensor_height, 1)} m au-dessus de la sortie")
drill = sensor_height / sin(angle)
print(f"perçage à {round(drill * 1000)} mm du bord bas, le long de la tôle")
```

![Exercice 7 : angle α de la paroi, Arctan(0,9 / ((1,2 − b) / 2)), selon la largeur b de la sortie, de 0 à 0,8 m ; la limite d'écoulement des granulés, 60°, est atteinte pour b ≈ 0,16 m ; la trémie prévue (b = 0,3 m) a des parois à 63,4°](img/trigo-triangle-tremie-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** L'angle de paroi augmente avec la largeur $b$ de la sortie : à hauteur égale, une sortie plus large rend les parois plus raides.
- **Zone rouge.** Sous 60°, les granulés restent collés aux parois.
- **Point violet.** La limite est atteinte pour une sortie d'environ 0,16 m.
- **Point orange.** La trémie prévue, avec sa sortie de 0,3 m, a des parois à 63,4°.
- **Interprétation.** La marge est de 3,4°. À 0,16 m, l'angle vaut 59,98°, juste sous la limite : on garde au moins 0,17 m, où l'angle vaut 60,2°.

**Décision : on découpe deux parois de 1 006 mm, inclinées à 63,4°. On perce le trou du capteur à 335 mm du bord bas de la tôle. La sortie de 0,3 m peut être réduite, mais jamais sous 0,17 m.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Il faut une calculatrice réglée en degrés.

1. Un triangle $DEF$ est rectangle en $E$. Pour l'angle $\widehat{EDF}$, quel côté est l'hypoténuse, lequel est le côté adjacent, lequel est le côté opposé ?
2. On tire un chariot avec une force de 200 N, inclinée de 60° sur l'horizontale.
   - **Question a.** Quelle part de la force fait avancer le chariot ?
   - **Question b.** Quelle part le soulève ?
3. Une rampe monte de 1 m pour une avancée horizontale de 5 m. Quel est son angle avec le sol, au dixième de degré ?
4. Léa tape $\cos 60$ sur sa calculatrice et lit environ $-0{,}95$. Que s'est-il passé, et quel nombre doit-elle trouver ?
5. Cette question vient du cours sur le théorème de Pythagore. Un triangle rectangle a une hypoténuse de 13 cm et un côté de 12 cm. Combien mesure le troisième côté ?

**Solution**

1. **L'hypoténuse est $\boldsymbol{DF}$, le côté adjacent $\boldsymbol{DE}$, le côté opposé $\boldsymbol{EF}$.** L'hypoténuse est en face de l'angle droit, et le côté adjacent part du sommet $D$. À revoir : [Les trois côtés d'un triangle rectangle](#les-trois-cotes-d-un-triangle-rectangle).
2. **100 N, et environ 173 N.** La force est l'hypoténuse. À revoir : [Exemple travaillé](#exemple-travaille).
   - **Réponse a.** On multiplie 200 par le cosinus de 60°, qui vaut 0,5.
   - **Réponse b.** On multiplie 200 par le sinus de 60°, environ 0,866.
3. **Environ 11,3°.** La tangente vaut 1 divisé par 5, soit 0,2, et la touche Arctan donne l'angle. À revoir : [Retrouver un angle à la calculatrice](#retrouver-un-angle-a-la-calculatrice).
4. **La calculatrice est réglée en radians ; en degrés, elle affiche 0,5.** Le cosinus d'un angle aigu est toujours entre 0 et 1. À revoir : le piège n°3 dans [Pièges classiques](#pieges-classiques).
5. **5 cm.** 169 moins 144 donne 25, et la racine carrée de 25 est 5. À revoir : [Le théorème de Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md).

## L'essentiel

- Les côtés se nomment pour l'angle étudié : hypoténuse, côté adjacent, côté opposé.
- Trois quotients qui ne dépendent que de l'angle, dans un triangle rectangle :
  - $\boldsymbol{\cos \widehat{A} = \dfrac{\text{adjacent}}{\text{hypoténuse}}}$
  - $\boldsymbol{\sin \widehat{A} = \dfrac{\text{opposé}}{\text{hypoténuse}}}$
  - $\boldsymbol{\tan \widehat{A} = \dfrac{\text{opposé}}{\text{adjacent}}}$
- Partager une force $F$ inclinée de $\theta$ sur l'horizontale : la part horizontale, puis la part verticale :
  - $\boldsymbol{F_h = F \times \cos\theta}$
  - $\boldsymbol{F_v = F \times \sin\theta}$
- Retrouver un angle : touches Arccos, Arcsin, Arctan de la calculatrice, réglée en degrés.
- À quoi cela sert : mesurer une hauteur sans grimper, régler une rampe, choisir un vérin, tracer une tôle inclinée.
- Image mentale : le triangle d'hypoténuse 1, dont les côtés de l'angle droit mesurent le cosinus et le sinus.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Partager une force inclinée | $F \times \cos\theta$ et $F \times \sin\theta$ | Exemple travaillé |
| Calculer un côté à partir de l'hypoténuse | opposé : hypoténuse $\times \sin\alpha$ ; adjacent : hypoténuse $\times \cos\alpha$ | Exercice 1 |
| Calculer une largeur à partir d'une profondeur | largeur = profondeur $\times \tan\alpha$, avec $\alpha$ le demi-angle | Exercice 2 |
| Retrouver un angle | touche Arctan, Arccos ou Arcsin, en degrés | Exercice 3 |
| Mesurer une hauteur inaccessible | distance $\times \tan$ (angle de visée), plus la hauteur de l'œil | Exercice 4 |
| Respecter un angle maximal avec une place limitée | avancée = hauteur $/ \tan\alpha$ ; longueur = hauteur $/ \sin\alpha$ | Exercice 5 |
| Dimensionner un vérin | poids $\times \sin\alpha$ le long du plan incliné, puis une marge | Exercice 6 |
| Tracer une pièce en tôle inclinée | angle par la tangente, longueur par Pythagore ; report sur la tôle : hauteur $/ \sin\alpha$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Daniel Perrin, *Autour du théorème de Thalès*, université Paris-Saclay](https://www.imo.universite-paris-saclay.fr/~daniel.perrin/Conferences/ThalesDP.pdf) : preuve « Le cosinus ne dépend que de l'angle ».
- [Préparation au CAPES, *Leçon 18, Proportionnalité et géométrie*, université Lyon 1](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L18_proportionalite_geometrie.pdf) : théorème de Thalès, dans les preuves « Le cosinus ne dépend que de l'angle » et « Le sinus ne dépend que de l'angle ».
- [Préparation au CAPES, *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf) : preuves « La tangente est le quotient du sinus par le cosinus », « La somme des carrés du cosinus et du sinus ».
- [Jérôme Germoni, *Fonctions trigonométriques*, université Lyon 1, 2011](https://licence-math.univ-lyon1.fr/lib/exe/fetch.php?media=pmi%3Aalgebre_trigonometrie.pdf) : preuve « Une tangente donnée correspond à un seul angle aigu ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Trigonométrie : tout le cours en vidéo](https://youtu.be/DfgUYXB5_jg)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer un angle avec cosinus, sinus ou tangente](https://youtu.be/md7hgVVKVI0)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer une longueur avec cosinus, sinus ou tangente](https://youtu.be/BscM5Iti3zI)
- [Yvan Monka — Cosinus, sinus, tangente (3ème)](https://www.youtube.com/results?search_query=yvan+monka+cosinus+sinus+tangente+3%C3%A8me)
- [YouTube — décomposer une force sur un plan incliné](https://www.youtube.com/results?search_query=d%C3%A9composer+une+force+plan+inclin%C3%A9)
- [Ilemaths — exercices de mathématiques par classe](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
