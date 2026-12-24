---
id: Timmy-PHY-FOR-FADH-001
titre: Frottement et adhérence : quand une pièce glisse-t-elle ?
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, frottement, adhérence, loi de Coulomb, cône de frottement, bridage]
metiers: [Outillage, Conception mécanique et calcul]
ordre: 4
resume: Une pièce posée, tirée ou bridée tient tant que le frottement T demandé par l'équilibre ne dépasse pas f × N : c'est le modèle de Coulomb. On mesure le coefficient f en inclinant un plan jusqu'au glissement, f = tan α. On en déduit la force qui déplace une caisse, la tenue d'un bridage et l'angle d'une goulotte.
---

> **Fil rouge 1 (forces & équilibre)** · **Vient de** : [lois de Newton et équilibre d'un solide](lois-newton-equilibre.md) (1ère) · outil mathématique : [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) (tangente d'un angle), [fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) · **Sert à** : [statique du solide](statique-solide-liaisons.md) (BUT : liaisons avec frottement, vérification d'un bridage), [plan incliné](../fil-2-mouvement/mouvement-parabolique-plan-incline.md) (même classe)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · « Mouvement et interactions » : deuxième loi de Newton, équilibre d'un système ; le modèle de Coulomb n'est pas dans ce programme, il est étudié dans la spécialité sciences de l'ingénieur

**À la fin de ce cours, vous saurez :**

- dire si une pièce adhère ou glisse, et calculer le frottement (exercices 2 et 3) ;
- mesurer un coefficient de frottement en inclinant un plan (exercices 1 et 7) ;
- trouver la force qui fait glisser, monter ou retenir une charge (exercices 2, 3 et 4) ;
- calculer l'accélération et la vitesse d'une pièce qui glisse (exercices 5 et 7) ;
- vérifier un bridage tenu par le frottement (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Poussez une armoire du bout du doigt : elle ne bouge pas. Poussez de plus en plus fort : elle part d'un coup. Entre les deux, le sol a retenu l'armoire avec une force qui suivait la vôtre, jusqu'à une limite. Ce cours calcule cette limite.

## Les deux composantes de la réaction d'un support

<!-- zone-niveau reaction-deux-composantes : Seconde → Terminale -->
::: niveau Seconde
On modélise l'action d'un support (une table, le sol) sur un objet par une **force**, représentée par un **vecteur** : une direction, un sens et une norme. Pour une pièce posée sur une table horizontale, cette force est verticale, vers le haut, donc perpendiculaire à la surface de la table.

Ce dessin ne suffit plus quand la table est un peu penchée : la pièce reste pourtant immobile. D'après le principe d'inertie, les forces qui s'exercent sur elle se compensent.

Or le poids est vertical, et une force perpendiculaire à la table penchée ne l'est pas : à elles deux, elles ne peuvent pas se compenser. Le support exerce donc aussi une action **parallèle** à la surface, qui retient la pièce le long de la pente.

On écrit alors la force du support $\vec{R}$ comme la somme de deux vecteurs, mis bout à bout :

- la **composante normale** $\vec{N}$, perpendiculaire à la surface (« normal » veut dire ici perpendiculaire), qui empêche la pièce de s'enfoncer dans la table ;
- la **composante tangentielle** $\vec{T}$, parallèle à la surface, qui s'oppose au glissement : c'est la **force de frottement**.

Le frottement n'est pas une notion du programme de physique-chimie de Seconde : le mot apparaît en Première, avec le travail d'une force de frottement.
:::

::: niveau Première
Jusqu'ici, la force exercée par un support était dessinée perpendiculaire à la surface de contact : c'est le modèle du **contact sans frottement**.

Ce modèle ne rend pas compte d'une observation banale : une pièce posée sur une table légèrement inclinée reste en place. Son vecteur vitesse ne varie pas (il reste nul), donc la somme des forces qui s'exercent sur elle est nulle.

Or le poids, vertical, et une force perpendiculaire à la table inclinée ne peuvent pas avoir une somme nulle. Le support exerce donc aussi une action **parallèle** à la surface.

On décompose la réaction totale du support en somme de deux vecteurs, $\vec{R} = \vec{N} + \vec{T}$ :

- la **composante normale** $\vec{N}$, perpendiculaire à la surface de contact, qui empêche la pièce de s'enfoncer dans le support ;
- la **composante tangentielle** $\vec{T}$, contenue dans le plan de contact, qui s'oppose au glissement : c'est la **force de frottement**.

Ces deux vecteurs sont orthogonaux : leur produit scalaire est nul, $\vec{N} \cdot \vec{T} = 0$. Quand la pièce glisse, son déplacement $\overrightarrow{AB}$ est parallèle à la table, donc orthogonal à $\vec{N}$ : le travail $\vec{N} \cdot \overrightarrow{AB}$ est nul. Celui de $\vec{T}$, opposé au déplacement, est négatif. C'est l'exemple des frottements, force non conservative, vu en Première.
:::

::: niveau Terminale
Jusqu'à présent, on a modélisé la réaction d'un support par une force perpendiculaire à la surface de contact : c'était l'hypothèse d'un **contact sans frottement**.

Ce modèle est commode, mais il ne rend pas compte d'une observation banale : une pièce posée sur une table légèrement inclinée reste en place. Le support exerce donc aussi une action **parallèle** à la surface de contact.

On décompose ainsi la réaction totale $\vec{R}$ du support en deux composantes :

- la **composante normale** $\vec{N}$, perpendiculaire à la surface de contact, qui empêche la pièce de s'enfoncer dans le support ;
- la **composante tangentielle** $\vec{T}$, contenue dans le plan de contact, qui s'oppose au glissement : c'est la **force de frottement**.
:::

<!-- zone-niveau adherence-glissement : Seconde → Terminale -->
::: niveau Seconde
Deux cas sont à distinguer. Prenons une pièce de 20 kg posée sur une table horizontale et tirée horizontalement.

- Tant que la pièce ne glisse pas, on parle d'**adhérence**. Elle reste immobile : d'après le principe d'inertie, les forces qui s'exercent sur elle se compensent. Le frottement prend donc exactement la valeur qu'il faut : si l'on tire avec 40 N, le frottement vaut 40 N, dans le sens opposé à la traction.
- Le frottement ne peut pourtant pas grandir sans fin. Il a une valeur limite, proportionnelle à la composante normale $N$ : ici ≈ 58,9 N, si le coefficient de frottement vaut 0,3. La partie suivante dit comment la calculer. Si l'on tire plus fort, les forces ne se compensent plus : l'adhérence est rompue et la pièce **glisse**.
:::

::: niveau Première
Deux régimes sont à distinguer. Tant que la pièce ne glisse pas sur son support, on parle d'**adhérence**. La somme des forces est nulle, et $T$ prend exactement la valeur qu'impose cet équilibre. C'est une inconnue du problème, comme $N$.

Une pièce de 20 kg posée sur une table horizontale et tirée horizontalement avec 40 N subit ainsi un frottement $T = 40$ N.

Mais $T$ ne peut pas dépasser une valeur limite, proportionnelle à $N$ : ≈ 58,9 N pour cette pièce, si le coefficient de frottement vaut 0,3.

Si l'on tire avec 60 N, le frottement reste à cette limite, 58,86 N : la somme des forces horizontales vaut $60 - 58{,}86 = 1{,}14$ N vers l'avant. Elle n'est plus nulle, le vecteur vitesse varie : l'adhérence est rompue et la pièce **glisse**.
:::

::: niveau Terminale
Deux régimes sont à distinguer. Tant que la pièce ne glisse pas sur son support, on parle d'**adhérence** : $T$ prend exactement la valeur qu'impose l'équilibre, comme une réaction inconnue.

Mais $T$ ne peut pas dépasser une valeur limite, proportionnelle à $N$ ; si l'équilibre exige davantage, l'adhérence est rompue et la pièce **glisse**. Le frottement est alors opposé à la vitesse de la pièce par rapport au support.
:::

::: facile
Une pièce reste en place sur une table un peu penchée.
La table la retient.
La force de la table a 2 parties.
La **composante normale** empêche la pièce d'entrer dans la table.
La **force de frottement** s'oppose au glissement.
Sans glissement, on parle d'**adhérence**.
:::

## Le modèle de Coulomb

<!-- zone-niveau valeur-limite-coulomb : Seconde → Terminale -->
::: niveau Seconde
Charles-Augustin de Coulomb a établi par l'expérience, à la fin du XVIIIe siècle, que cette valeur limite est **proportionnelle** à la composante normale $N$ : elle vaut $f \times N$. Le nombre $f$, appelé **coefficient de frottement**, est le coefficient de proportionnalité : il est sans unité et dépend des deux matériaux et de l'état des surfaces (sèches, huilées, rugueuses).

Exemple : la pièce de 20 kg posée sur la table horizontale a une composante normale égale à son poids, $N = 20 \times 9{,}81 = 196{,}2$ N. Avec $f = 0{,}3$, la valeur limite vaut $0{,}3 \times 196{,}2 = 58{,}86$ N, soit ≈ 58,9 N. Si une bride appuyait sur la pièce et doublait $N$, la valeur limite doublerait aussi.

Au repos, on mesure environ 0,1 pour de l'acier sur de l'acier graissé. De l'acier propre et sec donne de 0,6 à 0,75, et du caoutchouc sur du béton sec, environ 1. L'état des surfaces compte donc beaucoup : chaque exercice donne sa propre valeur de $f$.

Contrairement à l'intuition, cette valeur limite ne dépend presque pas de l'aire de contact. Poser une pièce sur une grande face ou sur une petite face ne change pas la force qu'il faut pour la faire glisser.

Le coefficient de frottement et la relation $f \times N$ ne sont pas au programme de physique-chimie, ni en voie générale, ni en série STI2D (technologique, industrie et développement durable). On s'en sert ici comme d'une règle de proportionnalité. Ils sont étudiés en Terminale dans la spécialité sciences de l'ingénieur, puis après le bac, en statique du solide (BUT).
:::

::: niveau Première
Charles-Augustin de Coulomb a établi expérimentalement, à la fin du XVIIIe siècle, que cette valeur limite vaut $f \times N$ : elle est proportionnelle à la norme de la composante normale.

Le nombre $f$ est le **coefficient de frottement** : il est sans unité et dépend des deux matériaux et de l'état des surfaces (sèches, huilées, rugueuses).

Pour la pièce de 20 kg sur une table horizontale, $N = 20 \times 9{,}81 = 196{,}2$ N et, avec $f = 0{,}3$, la valeur limite vaut $0{,}3 \times 196{,}2 = 58{,}86$ N, soit ≈ 58,9 N.

Au repos, on mesure environ 0,1 pour de l'acier sur de l'acier graissé. De l'acier propre et sec donne de 0,6 à 0,75, et du caoutchouc sur du béton sec, environ 1. L'état des surfaces compte donc beaucoup : chaque exercice donne sa propre valeur de $f$.

Contrairement à l'intuition, cette valeur limite ne dépend pas, en première approximation, de l'aire de contact. Poser une pièce sur une grande face ou sur une petite face ne change pas la force qu'il faut pour la faire glisser.

Pendant le glissement, on admet que le frottement garde la valeur $f \times N$ : c'est une force d'intensité constante, comme celle dont on calcule le travail en Première sur une trajectoire rectiligne.

Le coefficient $f$ lui-même n'est au programme de physique-chimie ni de la voie générale ni de la série STI2D (technologique, industrie et développement durable). Il est étudié en Terminale dans la spécialité sciences de l'ingénieur, puis après le bac, en statique du solide (BUT).
:::

::: niveau Terminale
Charles-Augustin de Coulomb a établi expérimentalement, à la fin du XVIIIe siècle, que cette valeur limite vaut $f \times N$. Le nombre $f$ est le **coefficient de frottement** : il est sans unité et dépend des deux matériaux et de l'état des surfaces (sèches, huilées, rugueuses).

Au repos, on mesure environ 0,1 pour de l'acier sur de l'acier graissé. De l'acier propre et sec donne de 0,6 à 0,75, et du caoutchouc sur du béton sec, environ 1. L'état des surfaces compte donc beaucoup : chaque exercice donne sa propre valeur de $f$.

Contrairement à l'intuition, cette valeur limite ne dépend pas, en première approximation, de l'aire de contact. Poser une pièce sur une grande face ou sur une petite face ne change pas la force qu'il faut pour la faire glisser.

**Une simplification.** Les mesures donnent deux coefficients : un au repos, et un autre, un peu plus petit, pendant le glissement. C'est pourquoi une armoire est plus dure à démarrer qu'à déplacer. Ce cours prend la même valeur $f$ dans les deux cas.

Ce modèle figure au programme de la spécialité sciences de l'ingénieur de Terminale, parmi les connaissances, sous l'intitulé « Modèle de frottement – Loi de Coulomb ».

Il n'est pas au programme de physique-chimie de Terminale. En voie générale, le frottement entre solides n'apparaît pas. En STI2D (série technologique, industrie et développement durable), la force de frottement est seulement supposée constante, sans coefficient.
:::

::: facile
Le frottement a une valeur maximale.
Cette valeur dépend du **coefficient de frottement** $f$.
Acier sur acier graissé : $f$ vaut environ 0,1.
Au-delà de cette valeur, la pièce glisse.
La taille de la surface de contact compte peu.
:::

## Le cône de frottement

<!-- zone-niveau cone-frottement : Seconde → Terminale -->
::: niveau Seconde
La force du support $\vec{R}$ est la somme de $\vec{N}$ et de $\vec{T}$. Mises bout à bout, ces deux flèches forment avec celle de $\vec{R}$ un **triangle rectangle**. L'angle droit est entre $\vec{N}$ et $\vec{T}$. Plus $T$ est grand par rapport à $N$, plus $\vec{R}$ penche par rapport à la perpendiculaire au contact.

L'inclinaison de $\vec{R}$ se calcule avec la **tangente** dans ce triangle rectangle : côté opposé sur côté adjacent, soit $T / N$. Comme $T$ ne dépasse jamais $f \times N$, ce rapport ne dépasse jamais $f$.

Le plus grand angle possible, noté $\varphi$ (la lettre grecque phi), s'appelle l'**angle de frottement** : $\tan \varphi = f$. Pour $f = 0{,}3$, $\varphi \approx 16{,}7°$ (touche « tan⁻¹ » ou « arctan » de la calculatrice).

$\vec{R}$ peut pencher dans toutes les directions autour de la perpendiculaire, d'au plus ≈ 16,7°. Toutes ces directions remplissent un **cône** de révolution : son sommet est au point de contact, son axe est la perpendiculaire.
:::

::: niveau Première
La réaction totale est la somme vectorielle $\vec{R} = \vec{N} + \vec{T}$. Comme $\vec{N} \cdot \vec{T} = 0$, les vecteurs $\vec{N}$, $\vec{T}$ et $\vec{R}$ forment un triangle rectangle. Plus $T$ est grand par rapport à $N$, plus $\vec{R}$ s'incline par rapport à la perpendiculaire au contact.

Dans ce triangle rectangle, la tangente de l'angle entre $\vec{R}$ et $\vec{N}$ vaut $T / N$ (côté opposé sur côté adjacent). Comme $T \leq fN$, elle ne dépasse pas $f$. Le plus grand angle possible, noté $\varphi$ (phi), vérifie donc $\tan \varphi = f$. C'est l'**angle de frottement** : $\varphi \approx 16{,}7°$ pour $f = 0{,}3$. Toutes les directions possibles de $\vec{R}$ forment un **cône** autour de la perpendiculaire.
:::

::: niveau Terminale
La réaction totale $\vec{R}$ du contact est la somme des vecteurs $\vec{N}$ et $\vec{T}$. Plus $T$ est grand par rapport à $N$, plus $\vec{R}$ s'incline par rapport à la perpendiculaire au contact.

Le plafond $T \leq fN$ revient à dire que $\vec{R}$ ne peut pas s'incliner au-delà d'un angle $\varphi$ (phi), l'**angle de frottement**. Toutes les directions possibles de $\vec{R}$ forment un **cône** autour de la perpendiculaire.
:::

```mermaid
flowchart TB
    D["Force qui tend<br/>à faire glisser"] --> T["Frottement T<br/>s'adapte"]
    T --> Q{"T demandé<br/>≤ f × N ?"}
    Q -->|"oui"| A["Adhérence :<br/>la pièce tient"]
    Q -->|"non"| G["Glissement :<br/>T = f × N"]
```

> **À retenir** : la composante tangentielle de la réaction s'adapte à l'équilibre jusqu'à la valeur limite $f \times N$. La pièce adhère tant que l'équilibre exige moins que cette valeur, et glisse au-delà.

::: facile
La force du support peut pencher.
Elle penche au plus d'un certain angle.
Cet angle s'appelle l'**angle de frottement**.
Toutes les directions possibles forment un **cône**.
:::

# Les formules

## Les lois de Coulomb du frottement solide

Tant que la pièce ne glisse pas, le frottement reste sous une valeur limite :

$$T \leq f \times N$$

- $T$ est la norme de la force de frottement, en newtons (N) ;
- $N$ est la norme de la réaction normale, en newtons (N) ;
- $f$ est le coefficient de frottement, sans unité.

L'égalité $T = f \times N$ n'est vraie qu'**à la limite du glissement**, ou pendant le glissement. Cette loi vient de l'expérience : on l'**admet**.

Par exemple, un contact de coefficient 0,2 pressé par 100 N retient au plus $0{,}2 \times 100 = 20$ N.

**Ce que cela représente.**

- **Données.** Une pièce de 20 kg posée sur une table, tirée horizontalement par une force $F$, avec $f = 0{,}3$.
- **Méthode.** La réaction normale vaut $N = 20 \times 9{,}81 = 196{,}2$ N ; le plafond vaut $f N = 0{,}3 \times 196{,}2 = 58{,}86 \approx 58{,}9$ N.
- **Résultat.** Si $F \leq f \, N \approx 58{,}9$ N, $T = F$ (droite bleue) ; si $F > f \, N$, $T = f \, N \approx 58{,}9$ N (palier rouge).
- **Interprétation.** Sous ≈ 58,9 N, la pièce adhère ; au-delà, elle glisse.

![Frottement T en fonction de la force de traction F, pièce de 20 kg, f = 0,3 : T = F jusqu'à ≈ 58,9 N (adhérence), puis T reste à ≈ 58,9 N (glissement)](img/frt-coulomb.svg)

::: demonstration Le frottement suit la traction, puis plafonne

**Données.** Une pièce de poids $P$, au repos sur une table horizontale, est tirée horizontalement par une force $F$. Le coefficient de frottement vaut $f$, au repos comme pendant le glissement.

**On cherche.** Le frottement $T$ pour chaque valeur de $F$.

**Raisonnement.** Raisonnement par disjonction de cas : la pièce adhère, ou bien elle glisse.

**Étape 1, la réaction normale.** Verticalement, la pièce ne bouge pas : la réaction normale compense le poids.

$$N = P$$

**Étape 2, la pièce adhère.** Elle est immobile, donc les forces horizontales se compensent :

$$T = F$$

La loi de Coulomb impose $T \leq f \times N$. Ce cas n'est donc possible que si :

$$F \leq f \times P$$

**Étape 3, la pièce glisse.** Si $F$ dépasse $f \times P$, l'équilibre est impossible. Le frottement garde alors sa valeur limite :

$$T = f \times P$$

**Conclusion.** Le frottement, en newtons, est égal à la traction $F$ jusqu'à la valeur $f \times P$, puis il ne change plus.

**Source.** [T. Pardoen, *LEPL1201, cours 5 : Forces de frottement*, université catholique de Louvain, « Frottement solide/solide (I) » à « (V) »](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours5-frottement.pdf)

:::

## L'angle de frottement

À la limite, $T = fN$ et la réaction totale fait avec la perpendiculaire au contact l'angle $\varphi$ tel que :

$$\tan \varphi = f$$

- $\varphi$ est l'angle de frottement, en degrés ;
- $f$ est le coefficient de frottement, sans unité.

Par exemple, $f = 1$ correspond à un angle de frottement de 45°.

**Ce que cela représente.**

- **Données.** Le triangle rectangle formé par $\vec{N}$, $\vec{T}$ et $\vec{R}$, et le coefficient de frottement $f$.
- **Méthode.** Côté opposé sur côté adjacent, comme en [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) : à la limite, $\tan \varphi = T / N$.
- **Résultat.** Ce rapport vaut alors $f$ : pour $f = 0{,}3$, $\varphi = \arctan 0{,}3 \approx 16{,}7°$.
- **Interprétation.** La réaction totale ne peut pas s'écarter de plus de ≈ 16,7° de la perpendiculaire au contact.

![Le cône de frottement de demi-angle φ autour de la perpendiculaire au contact : la réaction totale R = N + T reste dans le cône tant que la pièce adhère ; f = 0,3 donne φ ≈ 16,7°](img/frt-cone.svg)

::: demonstration La réaction reste dans le cône

**Données.** Un contact de coefficient $f$, avec $N > 0$. La réaction totale est $\vec{R} = \vec{N} + \vec{T}$, où $\vec{N}$ et $\vec{T}$ sont perpendiculaires. On note $\beta$ (la lettre grecque bêta) l'angle entre $\vec{R}$ et la perpendiculaire au contact.

**On cherche.** Le plus grand angle $\beta$ possible.

**Raisonnement.** Démonstration directe : on calcule la tangente de $\beta$, puis on utilise la loi de Coulomb.

**Étape 1, la tangente.** Dans le triangle rectangle formé par $\vec{N}$, $\vec{T}$ et $\vec{R}$, le côté opposé à $\beta$ est $T$, le côté adjacent est $N$ :

$$\tan \beta = \frac{T}{N}$$

**Étape 2, comparer à l'angle de frottement.** On part de la loi de Coulomb.

:::: calcul Encadrer l'angle de la réaction
- [3] La loi de Coulomb s'écrit :

  $$T \leq f \times N$$

- [4] On divise les deux membres par $N$, strictement positif, ce qui conserve le sens de l'inégalité :

  $$\frac{T}{N} \leq f$$

- [2] On remplace $T / N$ par $\tan \beta$, et $f$ par $\tan \varphi$ :

  $$\tan \beta \leq \tan \varphi$$

- [1] La tangente est croissante entre 0° et 90°, elle range donc les angles dans le même ordre :

  $$\beta \leq \varphi$$

::::

**Conclusion.** L'angle $\beta$, en degrés, ne dépasse jamais $\varphi$ : la réaction reste dans le cône de demi-angle $\varphi$. Elle est sur le bord quand $T = f \times N$.

**Source.** [Université numérique, *Lois du frottement, exemple*, énoncé de la loi et cône d'adhérence](https://moodle.luniversitenumerique.fr/pluginfile.php/1116/mod_resource/content/1/EXEMPLE-LOIS%20DU%20FROTTEMENT.pdf)

:::

## Le glissement sur un plan incliné

Une pièce est posée sur un plan incliné, sans autre force que son poids et le contact. On augmente lentement la pente. Le glissement commence à l'angle $\alpha$ tel que :

$$f = \tan \alpha$$

- $\alpha$ est l'angle du plan avec l'horizontale au début du glissement, en degrés ;
- $f$ est le coefficient de frottement, sans unité.

Cet angle est donc égal à l'angle de frottement $\varphi$. Par exemple, une pièce qui part à 45° a un coefficient de frottement égal à 1.

**Ce que cela représente.**

- **Données.** Une pièce de poids $P$ sur un plan incliné de $\alpha$.
- **Méthode.** Le poids tire le long de la pente avec $P \sin\alpha$ ; le frottement retient au plus $f N = f P \cos\alpha$.
- **Résultat.** La limite est atteinte quand $P \sin\alpha = f P \cos\alpha$, soit $\tan\alpha = f$.
- **Interprétation.** Le poids a disparu : pour mesurer $f$, il suffit de mesurer un angle.

::: demonstration La pente où la pièce part

**Données.** Une pièce de poids $P$ est immobile sur un plan incliné d'un angle $\alpha$, entre 0° et 90°. Le coefficient de frottement vaut $f$.

**On cherche.** Les angles pour lesquels la pièce peut rester immobile.

**Raisonnement.** Démonstration directe : on projette l'équilibre sur deux axes liés à la pente, puis on utilise la loi de Coulomb.

**Étape 1, le long de la pente.** Le frottement compense la composante du poids :

$$T = P \sin \alpha$$

**Étape 2, perpendiculairement à la pente.** La réaction normale compense l'autre composante :

$$N = P \cos \alpha$$

**Étape 3, la loi de Coulomb.** On l'écrit avec ces deux expressions.

:::: calcul Isoler l'angle de la pente
- [3] On remplace $T$ et $N$ dans $T \leq f \times N$ :

  $$P \sin \alpha \leq f \times P \cos \alpha$$

- [4] On divise les deux membres par $P$, strictement positif :

  $$\sin \alpha \leq f \cos \alpha$$

- [4] On divise les deux membres par $\cos \alpha$, strictement positif entre 0° et 90° :

  $$\frac{\sin \alpha}{\cos \alpha} \leq f$$

- [1] Le quotient du sinus par le cosinus est la tangente :

  $$\tan \alpha \leq f$$

::::

**Conclusion.** La pièce tient tant que $\tan \alpha \leq f$. Elle part au-delà de l'angle, en degrés, dont la tangente vaut $f$.

**Source.** [T. Pardoen, *LEPL1201, cours 5 : Forces de frottement*, université catholique de Louvain, « Application 1 (sans dynamique d'abord) »](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours5-frottement.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $N$ | réaction normale, perpendiculaire au contact, en N | appui de la table sous la pièce |
| $T$ | frottement, le long du contact, en N | ce qui empêche la pièce de glisser |
| $f$ | coefficient de frottement, sans unité | environ 0,1 pour acier sur acier graissé |
| $\varphi$ | angle de frottement, $\tan\varphi = f$ | pente où une pièce posée commence à glisser |
| $R$ | réaction totale, $\vec{R} = \vec{N} + \vec{T}$, en N | effort complet transmis par la table |
| $P$ | poids de la pièce, $P = m \times g$, en N | 196,2 N pour une pièce de 20 kg |
| $\alpha$ | angle d'un plan incliné, en degrés | goulotte inclinée de 22° |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    N["Lois de Newton,<br/>équilibre (1ère)"] --> F["Frottement,<br/>adhérence (Tle)"]
    T["Tangente d'un<br/>angle (maths)"] --> F
    F --> S["Statique<br/>du solide (BUT)"]
    F --> V["Plan incliné avec<br/>frottement (Tle)"]
    click N href "lois-newton-equilibre.md"
    click T href "../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md"
    click S href "statique-solide-liaisons.md"
    click V href "../fil-2-mouvement/mouvement-parabolique-plan-incline.md"
```

En Première, la réaction d'un contact était inconnue mais sans limite. Ici, elle devient **réaliste** : sa composante tangentielle est bornée. On garde la méthode des [lois de Newton](lois-newton-equilibre.md) (isoler, projeter, résoudre) et on ajoute une vérification : le frottement demandé est-il sous le plafond ?

Quand la pièce glisse, la deuxième loi de Newton donne son accélération : c'est le cours sur le [plan incliné](../fil-2-mouvement/mouvement-parabolique-plan-incline.md), de la même classe. Au BUT, la [statique du solide](statique-solide-liaisons.md) réutilise la loi de Coulomb pour vérifier un bridage. Les freins, les embrayages et les vis de serrage fonctionnent aussi par frottement.

# Exemple travaillé

**On veut mesurer le coefficient de frottement entre une pièce et la table d'un montage.** On incline lentement la table. La pièce commence à glisser à 17°.

**Étape 1, faire la liste des forces.** Il y a le poids $P$ et la réaction de la table. On décompose la réaction en $N$, perpendiculaire à la table, et $T$, le long de la pente et vers le haut.

**Étape 2, projeter sur des axes liés à la pente.** Juste avant le glissement, la pièce est encore en équilibre. Le long de la pente : $T = P\sin\alpha$. Perpendiculairement : $N = P\cos\alpha$.

**Étape 3, écrire la limite du glissement.** À 17°, la pièce part : le frottement atteint sa valeur limite, $T = fN$.

$$P \sin 17° = f \, P \cos 17°$$

**Étape 4, en déduire $f$.** Le poids se simplifie :

$$f = \frac{\sin 17°}{\cos 17°} = \tan 17° \approx 0{,}31$$

**Étape 5, conclure.** L'angle de frottement vaut $\varphi = 17°$. La masse de la pièce n'intervient pas : une pièce deux fois plus lourde glisserait au même angle.

![Fraction du poids en fonction de l'angle α : sin α (ce qui entraîne) croise f cos α (ce qui retient) à α = 17°, d'où f = tan 17° ≈ 0,31](img/frt-graphe-ex.svg)

**Sur le graphe.**

- **Courbe violette.** $\sin\alpha$ est ce qui entraîne la pièce vers le bas, en fraction du poids.
- **Courbe verte.** $f\cos\alpha$ est ce que le frottement peut retenir au maximum, en fraction du poids.
- **Croisement.** Tant que la violette est sous la verte, la pièce tient ; les courbes se croisent à 17°, l'angle de glissement.
- **Interprétation.** Les deux grandeurs étant proportionnelles au poids, l'angle de glissement ne dépend pas de la masse.

# Pièges classiques

> **Piège classique** : écrire $T = fN$ dans tous les cas. **Copie fautive :** « on tire la pièce de 20 kg avec 40 N, donc le frottement vaut 58,9 N ». **Diagnostic :** la pièce partirait en arrière. **Correction :** elle est immobile, donc $T = 40$ N. L'égalité $T = fN$ n'est vraie qu'à la limite du glissement ou pendant le glissement.

> **Piège n°2** : prendre $N$ égal au poids. **Copie fautive :** « la sangle tire vers le haut à 30°, et le frottement maximal reste $0{,}3 \times 196{,}2$ N ». **Diagnostic :** la sangle soulage le sol. **Correction :** on projette toutes les forces perpendiculairement au contact. Une bride augmente $N$, une sangle le diminue, une pente le réduit à $P\cos\alpha$.

> **Piège n°3** : croire qu'une plus grande surface de contact retient mieux. **Copie fautive :** « on pose la pièce sur sa grande face, donc $f$ augmente ». **Diagnostic :** l'aire n'apparaît pas dans la loi de Coulomb. **Correction :** $f$ dépend des matériaux et de l'état des surfaces. Une grande face sert à moins marquer la pièce.

> **Piège n°4** : croire qu'une pièce lourde glisse plus tôt sur une pente. **Copie fautive :** « la masse double, donc l'angle de glissement est divisé par 2 ». **Diagnostic :** le poids double, mais $N$ et le frottement maximal doublent aussi. **Correction :** le poids se simplifie : l'angle de glissement ne dépend que de $f$.

> **Piège n°5** : se tromper de sens pour le frottement. **Copie fautive :** « pour retenir la caisse, le câble compense le poids et le frottement ». **Diagnostic :** la caisse tend à descendre, le frottement la retient. **Correction :** on cherche dans quel sens la pièce glisserait ; le frottement est dans l'autre sens. Ici, il aide le câble.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Mesurer un coefficient de frottement

**Difficulté : 1/5**

**Énoncé.** On pose une pièce en laiton sur une tôle d'acier, puis on incline lentement la tôle. La pièce commence à glisser quand la tôle fait 22° avec l'horizontale.

1. Calculer le coefficient de frottement $f$ entre le laiton et l'acier.
2. Quel est l'angle de frottement $\varphi$ ?
3. On pose la même pièce dans une goulotte de même tôle, inclinée de 18°. Reste-t-elle immobile ?

**Solution**

1. **Coefficient.** À la limite du glissement, $f = \tan 22° \approx 0{,}40$.
2. **Angle de frottement.** $\varphi = 22°$, puisque $\tan\varphi = f$.
3. **Goulotte.** 18° est inférieur à l'angle de frottement de 22° : la pièce reste immobile.

::: demonstration

**Données.** Angle de début de glissement $\alpha = 22°$ ; goulotte à 18°.

**On cherche.** $f$, $\varphi$, puis l'état de la pièce dans la goulotte.

**Raisonnement.** Démonstration directe : à la limite du glissement, $T = fN$ ; on projette le poids le long de la pente et perpendiculairement.

**Étape 1, les projections.** Le long de la pente, $T = P\sin\alpha$ ; perpendiculairement, $N = P\cos\alpha$.

**Étape 2, la limite du glissement.** Le frottement atteint sa valeur limite.

:::: calcul Isoler le coefficient de frottement
- [3] On remplace $T$ et $N$ dans $T = f\,N$ :

  $$P\sin\alpha = f\,P\cos\alpha$$

- [4] On divise les deux membres par $P\cos\alpha$, non nul :

  $$\frac{\sin\alpha}{\cos\alpha} = f$$

- [1] On reconnaît la tangente :

  $$f = \tan\alpha$$

::::

**Étape 3, application numérique.** $f = \tan 22° \approx 0{,}40$. Dans la goulotte, la pièce tient si la tangente de l'angle reste sous $f$. Or $\tan 18° \approx 0{,}32$.

**Conclusion.** $f \approx 0{,}40$, $\varphi = 22°$, et la pièce reste immobile dans la goulotte à 18°.

:::

```python run
from math import radians, tan

SLIP_ANGLE_DEG = 22
CHUTE_ANGLE_DEG = 18


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


friction = tan(radians(SLIP_ANGLE_DEG))
needed = tan(radians(CHUTE_ANGLE_DEG))
print(f"f = tan {SLIP_ANGLE_DEG}° ≈ {fr(friction)}")
print(f"goulotte : tan {CHUTE_ANGLE_DEG}° ≈ {fr(needed)}")
print("la pièce tient" if needed <= friction else "la pièce glisse")
```

![Exercice 1 : tôle inclinée de 22°, la pièce en laiton commence à glisser ; f = tan 22° ≈ 0,40 ; dans une goulotte à 18°, angle inférieur à l'angle de frottement, la pièce reste immobile](img/frt-laiton.svg)

**Sur le schéma.**

- **À gauche, la tôle à 22°.** La réaction totale (verte) penche de 22° par rapport à la perpendiculaire : elle est sur le bord du cône.
- **À droite, la goulotte à 18°.** La réaction ne penche que de 18° : elle reste dans le cône, la pièce tient.
- **Interprétation.** Une pièce posée tient sur une pente tant que l'angle de la pente reste sous l'angle de frottement.

## Exercice 2 — Faire glisser une pièce sur la table

**Difficulté : 2/5**

Une pièce de 20 kg repose sur une table horizontale. Le coefficient de frottement vaut $f = 0{,}3$.

1. Calculer la réaction normale de la table.
2. Quelle force horizontale faut-il dépasser pour mettre la pièce en mouvement ?
3. Que vaut le frottement si l'on tire avec seulement 40 N ?

**Solution**

1. Rien d'autre que le poids n'agit verticalement :

   $$N = P = 20 \times 9{,}81 = 196{,}2 \text{ N}$$

2. La valeur limite du frottement vaut :

   $$T_{\max} = f \times N = 0{,}3 \times 196{,}2 = 58{,}86 \approx 58{,}9 \text{ N}$$

   Il faut dépasser **≈ 58,9 N** pour faire glisser la pièce.

3. Avec 40 N, on reste sous la valeur limite : la pièce ne bouge pas. Le frottement compense exactement la traction : $T = 40$ N, et non ≈ 58,9 N.

::: demonstration

**Données.** $m = 20$ kg ; $g = 9{,}81$ N/kg ; $f = 0{,}3$ ; traction $F = 40$ N.

**On cherche.** Le frottement $T$, et la traction à partir de laquelle la pièce glisse.

**Raisonnement.** Démonstration directe : des données à la condition d'adhérence, par le principe d'inertie et le modèle de Coulomb.

**Système.** La pièce, dans le référentiel terrestre. **Forces.** Poids $\vec{P}$, traction $\vec{F}$ horizontale, réaction de la table $\vec{R} = \vec{N} + \vec{T}$.

**Étape 1, l'équilibre vertical.**

$$N - P = 0$$

On ajoute $P$ aux deux membres, puis on remplace $P$ par $m \, g$ :

$$N = P = m \, g$$

**Étape 2, l'équilibre horizontal, tant que la pièce adhère.**

$$F - T = 0$$

On ajoute $T$ aux deux membres :

$$T = F$$

**Étape 3, la condition d'adhérence.** On reporte $T = F$ et $N = m \, g$ dans $T \leq f \, N$ :

$$F \leq f \, m \, g$$

**Étape 4, application numérique.**

$$f \, m \, g = 0{,}3 \times 20 \times 9{,}81 = 58{,}86 \text{ N}$$

**Conclusion.** La pièce glisse au-delà de 58,86 N. Comme $40 \leq 58{,}86$, elle adhère sous 40 N, et le frottement vaut $T = F = 40$ N.

:::

```python run
MASS = 20  # kg
GRAVITY = 9.81  # N/kg
FRICTION_COEFFICIENT = 0.3
PULLING_FORCES = (40, 58, 60)  # N

normal_force = MASS * GRAVITY
max_friction = FRICTION_COEFFICIENT * normal_force
line = f"N = {normal_force:.1f} N ; T_max = {max_friction:.2f} N"
print(line.replace(".", ","))
for pulling_force in PULLING_FORCES:
    if pulling_force <= max_friction:
        state = "adhère, T = F"
    else:
        state = "glisse, T = f N"
    print(f"F = {pulling_force} N : la pièce {state}")
```

![Pièce de 20 kg à la limite du glissement, flèches à la même échelle : F ≈ 58,9 N, T ≈ 58,9 N, N = P = 196,2 N ; la réaction totale R est sur le bord du cône de ≈ 16,7°](img/frt-graphe-ex1.svg)

**Sur le schéma.**

- **Flèches bleue et rouge.** À la limite, la traction et le frottement ont la même longueur.
- **Flèche orange.** La réaction totale, somme de $N$ et de $T$, est couchée exactement sur le bord vert du cône de frottement.
- **Interprétation.** Si l'on tirait plus fort, elle devrait sortir du cône, ce qui est impossible : la pièce glisse.

## Exercice 3 — Tirer une caisse avec une sangle inclinée

**Difficulté : 3/5**

Un opérateur tire une caisse de 20 kg, posée sur un sol horizontal. La sangle fait un angle $\theta$ au-dessus de l'horizontale. Le coefficient de frottement vaut $f = 0{,}3$.

1. Avec $\theta = 30°$ et une traction de 100 N, la caisse glisse-t-elle ?
2. Quelle traction faut-il dépasser à 30° pour que la caisse glisse ?
3. Pour quel angle la traction nécessaire est-elle la plus faible ? Combien vaut-elle ?

**Solution**

1. La sangle tire vers le haut, ce qui **décharge** le sol :

   $$N = P - F \sin 30° = 196{,}2 - 100 \times 0{,}5 = 146{,}2 \text{ N}$$

   $$T_{\max} = 0{,}3 \times 146{,}2 = 43{,}86 \approx 43{,}9 \text{ N}$$

   La composante horizontale de la traction vaut $F\cos 30° \approx 100 \times 0{,}866 = 86{,}6$ N, bien plus que ≈ 43,9 N : la caisse **glisse**.

2. À la limite du glissement, la composante horizontale de la traction égale la valeur limite du frottement :

   $$F \cos 30° = 0{,}3 \, (196{,}2 - F \sin 30°)$$

   On regroupe les termes en $F$ :

   $$F \, (\cos 30° + 0{,}3 \sin 30°) = 0{,}3 \times 196{,}2$$

   $$F \approx \frac{58{,}86}{0{,}866 + 0{,}15} = \frac{58{,}86}{1{,}016} \approx 57{,}93 \text{ N}$$

   Une traction de 58 N suffit donc. C'est un peu moins que les ≈ 58,9 N d'une traction horizontale.

3. Le même calcul avec un angle quelconque donne la formule générale :

   $$F = \frac{f\,P}{\cos\theta + f\sin\theta}$$

   Le dénominateur est le plus grand pour $\theta = \varphi$, l'angle de frottement : $\tan\varphi = 0{,}3$, soit $\varphi \approx 16{,}7°$. On obtient alors $F \approx 56{,}4$ N.

::: demonstration

**Données.** $P = 196{,}2$ N ; $f = 0{,}3$ ; $\theta = 30°$ ; traction disponible 100 N.

**On cherche.** La traction à la limite du glissement, puis l'angle qui la rend minimale.

**Raisonnement.** Démonstration directe : principe d'inertie et modèle de Coulomb à la limite du glissement, puis étude du signe de la dérivée du dénominateur.

**Système.** La caisse. **Forces.** $\vec{P}$, $\vec{F}$ inclinée de $\theta$ au-dessus de l'horizontale, $\vec{N}$, $\vec{T}$.

**Étape 1, l'équilibre vertical.**

$$N + F\sin\theta - P = 0$$

On retranche $F \sin \theta$ et on ajoute $P$ aux deux membres :

$$N = P - F\sin\theta$$

La caisse reste posée tant que cette réaction est positive. C'est le cas ici : $N \approx 146{,}2$ N à 30° sous 100 N.

**Étape 2, la limite du glissement.** On écrit l'équilibre horizontal avec $T = fN$ :

$$F\cos\theta = f\,(P - F\sin\theta)$$

On développe le membre de droite :

$$F\cos\theta = f\,P - f\,F\sin\theta$$

On ajoute $f \, F \sin \theta$ aux deux membres pour regrouper les termes en $F$ à gauche :

$$F\cos\theta + f\,F\sin\theta = f\,P$$

On factorise par $F$ :

$$F\,(\cos\theta + f\sin\theta) = f\,P$$

On divise les deux membres par $\cos\theta + f\sin\theta$, qui est strictement positif pour $0° \leq \theta < 90°$ :

$$F = \frac{f\,P}{\cos\theta + f\sin\theta}$$

**Étape 3, l'angle le plus favorable.** $F$ est minimale quand son dénominateur est maximal.

:::: calcul Angle qui rend la traction minimale
- [3] On étudie le dénominateur, fonction de l'angle :

  $$D(\theta) = \cos\theta + f\sin\theta$$

- [4] La dérivée de $\cos$ est $-\sin$, celle de $\sin$ est $\cos$, et $f$ est une constante.
- [2] La dérivée de $D$ est :

  $$D'(\theta) = -\sin\theta + f\cos\theta$$

- [3] On cherche où la dérivée s'annule :

  $$-\sin\theta + f\cos\theta = 0 \quad \text{soit} \quad \sin\theta = f\cos\theta$$

- [4] On divise les deux membres par $\cos\theta$, non nul entre 0° et 90°.
- [2] L'angle cherché est l'angle de frottement :

  $$\tan\theta = f \quad \text{soit} \quad \theta = \varphi$$

- [3] Comme $\cos\theta > 0$, on écrit $D'(\theta) = \cos\theta \, (f - \tan\theta)$ : $D'$ est positive avant $\varphi$ et négative après. Donc $D$ croît puis décroît : son maximum est atteint en $\varphi$.

- [4] On remplace $f$ par $\tan\varphi = \dfrac{\sin\varphi}{\cos\varphi}$, puis on met au même dénominateur :

  $$D(\varphi) = \cos\varphi + \frac{\sin\varphi}{\cos\varphi} \, \sin\varphi = \frac{\cos^2\varphi + \sin^2\varphi}{\cos\varphi} = \frac{1}{\cos\varphi}$$

- [4] Avec $\cos\varphi > 0$, la relation $1 + \tan^2\varphi = \dfrac{1}{\cos^2\varphi}$ donne $\dfrac{1}{\cos\varphi} = \sqrt{1 + \tan^2\varphi}$.
- [3] On remplace $\tan\varphi$ par $f$ :

  $$D(\varphi) = \sqrt{1 + f^2}$$

- [1] On reporte dans l'expression de $F$ :

  $$F_{\min} = \frac{f\,P}{\sqrt{1 + f^2}}$$

::::

**Étape 4, application numérique.** À 30° :

$$F \approx \frac{0{,}3 \times 196{,}2}{0{,}866 + 0{,}3 \times 0{,}5} = \frac{58{,}86}{1{,}016} \approx 57{,}93 \text{ N}$$

Le meilleur angle vaut $\varphi = \arctan 0{,}3 \approx 16{,}7°$. La traction vaut alors :

$$F_{\min} = \frac{0{,}3 \times 196{,}2}{\sqrt{1 + 0{,}3^2}} \approx \frac{58{,}86}{1{,}044} \approx 56{,}38 \text{ N}$$

**Étape 5, les autres angles.** $F$ décroît jusqu'à $\varphi$, puis croît jusqu'à $F(60°) \approx 77{,}5$ N. Elle reste donc sous 100 N de 0° à 60°. Près de 90°, ce n'est plus vrai : $F$ tend vers $P = 196{,}2$ N.

**Conclusion.** Il faut dépasser 57,93 N à 30°, et 56,38 N au meilleur angle, ≈ 16,7°. Les 100 N de la sangle font glisser la caisse.

:::

```python run
from math import atan, cos, degrees, radians, sin, sqrt

FRICTION_COEFFICIENT = 0.3
WEIGHT = 20 * 9.81  # N
STRAP_ANGLE = 30  # degrees
STRAP_FORCE = 100  # N


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


def sliding_force(angle_deg):
    """Pull F = f P / (cos θ + f sin θ) that starts the crate sliding."""
    angle = radians(angle_deg)
    denominator = cos(angle) + FRICTION_COEFFICIENT * sin(angle)
    return FRICTION_COEFFICIENT * WEIGHT / denominator


print(f"θ = 0° : {fr(sliding_force(0), 2)} N")
print(f"θ = {STRAP_ANGLE}° : {fr(sliding_force(STRAP_ANGLE), 2)} N")

friction_angle = degrees(atan(FRICTION_COEFFICIENT))
best_case = sliding_force(friction_angle)
formula = FRICTION_COEFFICIENT * WEIGHT / sqrt(1 + FRICTION_COEFFICIENT ** 2)
print(f"minimum pour θ = {fr(friction_angle, 1)}° : {fr(best_case, 2)} N")
print(f"formule du minimum : {fr(formula, 2)} N")

strap_angle = radians(STRAP_ANGLE)
normal_force = WEIGHT - STRAP_FORCE * sin(strap_angle)
max_friction = FRICTION_COEFFICIENT * normal_force
horizontal_pull = STRAP_FORCE * cos(strap_angle)
print(f"sangle à {STRAP_FORCE} N : N = {fr(normal_force, 1)} N")
print(f"f N = {fr(max_friction, 1)} N, F cos θ = {fr(horizontal_pull, 1)} N")
```

![Traction minimale F en fonction de l'angle θ de la sangle : ≈ 58,9 N à 0°, minimum ≈ 56,4 N à ≈ 16,7°, ≈ 57,9 N à 30° ; la sangle tire 100 N, au-dessus de la courbe : la caisse glisse](img/frt-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est la traction qu'il faut pour faire glisser la caisse, selon l'angle de la sangle ; elle descend légèrement jusqu'à ≈ 16,7°, puis remonte.
- **Au-delà de ≈ 16,7°.** La sangle soulage encore le sol, mais sa part dirigée vers l'avant baisse plus vite que le frottement.
- **Tirets orange.** Les 100 N sont au-dessus de la courbe sur tout le graphe : de 0° à 60°, la caisse glisse.
- **Interprétation.** Le gain du meilleur angle reste faible : ≈ 2,5 N sur ≈ 58,9 N.

## Exercice 4 — Monter ou retenir une caisse sur une rampe

**Difficulté : 3/5**

**Énoncé.** Une caisse de 30 kg est posée sur une rampe inclinée de 20°. Le coefficient de frottement vaut $f = 0{,}25$. Un câble parallèle à la rampe la relie à un treuil.

1. Sans le câble, la caisse glisserait-elle ?
2. Quelle force $F$ le câble doit-il exercer pour faire monter la caisse à vitesse constante ?
3. Quelle force minimale du câble suffit pour la retenir immobile ?

**Solution**

1. **Sans câble.** $\tan 20° \approx 0{,}36 > 0{,}25$ : la pente dépasse l'angle de frottement, la caisse glisserait.

2. **Montée.** Le poids vaut $P = 30 \times 9{,}81 = 294{,}3$ N. Le frottement s'oppose à la montée : il est dirigé vers le bas de la pente.

   $$F = P\sin 20° + fP\cos 20° \approx 100{,}66 + 69{,}14 \approx 169{,}8 \text{ N}$$

3. **Retenue.** La caisse tend à descendre. Le frottement est dirigé vers le haut de la pente et aide le câble :

   $$F_{\min} = P\sin 20° - fP\cos 20° \approx 100{,}66 - 69{,}14 = 31{,}52 \text{ N}$$

::: demonstration

**Données.** $m = 30$ kg ; $g = 9{,}81$ N/kg ; $\alpha = 20°$ ; $f = 0{,}25$.

**On cherche.** La force $F$ du câble à la montée, puis la force minimale de retenue.

**Raisonnement.** Démonstration directe : on écrit l'équilibre sur deux axes liés à la rampe. Le frottement est à sa valeur limite $fN$, dans le sens opposé au glissement, réel ou possible.

**Étape 1, la réaction normale.** Il n'y a pas de mouvement perpendiculairement à la rampe :

$$N = P\cos\alpha$$

**Étape 2, la montée.** La vitesse est constante, donc les forces se compensent. Le câble équilibre la composante du poids et le frottement, tous deux vers le bas :

$$F = P\sin\alpha + f\,P\cos\alpha$$

**Étape 3, la retenue.** Le frottement $T$ est vers le haut et s'ajoute à la force du câble.

:::: calcul Force minimale de retenue
- [3] La caisse est immobile, les forces se compensent le long de la pente :

  $$F + T = P\sin\alpha$$

- [4] On retranche $T$ aux deux membres :

  $$F = P\sin\alpha - T$$

- [2] $F$ est la plus petite quand $T$ est le plus grand, soit $T = f\,N$ :

  $$F_{\min} = P\sin\alpha - f\,N$$

- [1] On remplace $N$ par $P\cos\alpha$ :

  $$F_{\min} = P\sin\alpha - f\,P\cos\alpha$$

::::

**Étape 4, application numérique.** On calcule les deux termes, avec $P = 294{,}3$ N :

$$P\sin 20° \approx 294{,}3 \times 0{,}34202 \approx 100{,}66 \text{ N} \qquad f\,P\cos 20° \approx 0{,}25 \times 294{,}3 \times 0{,}93969 \approx 69{,}14 \text{ N}$$

**Conclusion.** Il faut environ 169,8 N pour monter la caisse, mais 31,52 N suffisent pour la retenir.

:::

```python run
from math import cos, radians, sin

MASS_KG = 30
GRAVITY = 9.81           # N/kg
SLOPE_DEG = 20
FRICTION = 0.25


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
along = weight * sin(radians(SLOPE_DEG))
grip = FRICTION * weight * cos(radians(SLOPE_DEG))
print(f"P sin α = {fr(along)} N, f N = {fr(grip)} N")
print(f"montée : F = {fr(along + grip, 1)} N")
print(f"retenue : F min = {fr(along - grip)} N")
```

![Exercice 4 : caisse de 30 kg sur une rampe à 20°, f = 0,25 ; composante du poids le long de la pente 100,66 N, frottement limite 69,14 N ; force du câble 169,8 N pour monter, 31,52 N pour retenir](img/frt-rampe.svg)

**Sur le schéma.**

- **À gauche, la montée.** Le frottement rouge pointe vers le bas de la pente, avec la composante du poids : la force orange du câble compense les deux.
- **À droite, la retenue.** Le frottement rouge pointe vers le haut et aide le câble, dont la force est bien plus courte.
- **Interprétation.** Le frottement change de sens avec le glissement possible : retenir cette caisse demande bien moins de force que la monter.

## Exercice 5 — Une pièce qui glisse sur une goulotte

**Difficulté : 4/5**

**Énoncé.** Une pièce de 10 kg est lâchée sans vitesse en haut d'une goulotte inclinée de 25°, longue de 2 m. Le coefficient de frottement vaut $f = 0{,}3$.

1. Vérifier que la pièce glisse.
2. Avec la deuxième loi de Newton, calculer son accélération.
3. Calculer la durée de la descente et la vitesse en bas de la goulotte.
4. Une pièce de 20 kg, de même matière, descendrait-elle plus vite ?

**Solution**

1. **Glissement.** $\tan 25° \approx 0{,}47 > 0{,}3$ : la pièce glisse.
2. **Accélération.** Le long de la pente, $m\,a = P\sin 25° - fP\cos 25°$, soit $a = g(\sin 25° - f\cos 25°) \approx 1{,}48$ m/s².
3. **Descente.** La pièce part sans vitesse, donc $d = \frac{1}{2}a\,t^2$. On trouve $t \approx 1{,}64$ s, puis $v = a\,t \approx 2{,}43$ m/s.
4. **Masse.** Non : la masse se simplifie dans l'accélération, qui ne dépend que de $g$, de l'angle et de $f$.

::: demonstration

**Données.** $m = 10$ kg ; $g = 9{,}81$ N/kg ; $\alpha = 25°$ ; $f = 0{,}3$ ; longueur $d = 2$ m ; départ sans vitesse.

**On cherche.** L'accélération, la durée de la descente et la vitesse finale.

**Raisonnement.** Démonstration directe : la deuxième loi, projetée le long de la pente, avec le frottement de glissement $T = fN$ ; puis les équations du mouvement uniformément accéléré.

**Étape 1, la réaction normale.** Perpendiculairement à la pente, il n'y a pas de mouvement : $N = mg\cos\alpha$.

**Étape 2, la deuxième loi.** On l'écrit le long de la pente, vers le bas.

:::: calcul De la deuxième loi à l'accélération
- [3] Le poids entraîne, le frottement retient :

  $$m\,a = mg\sin\alpha - f\,mg\cos\alpha$$

- [4] On met $m\,g$ en facteur dans le membre de droite :

  $$m\,a = m\,g\,(\sin\alpha - f\cos\alpha)$$

- [1] On divise les deux membres par $m$, non nul :

  $$a = g\,(\sin\alpha - f\cos\alpha)$$

::::

**Étape 3, la durée.** L'accélération est constante et la pièce part sans vitesse.

:::: calcul Durée de la descente
- [3] La distance parcourue s'écrit :

  $$d = \frac{1}{2}\,a\,t^2$$

- [4] On multiplie les deux membres par 2, puis on les divise par $a$, strictement positive :

  $$t^2 = \frac{2\,d}{a}$$

- [1] La durée est positive, on prend la racine carrée :

  $$t = \sqrt{\frac{2\,d}{a}}$$

::::

La vitesse finale vaut alors $v = a\,t$.

**Étape 4, application numérique.**

$$a \approx 9{,}81 \times (0{,}4226 - 0{,}3 \times 0{,}9063) \approx 1{,}48 \text{ m/s}^2$$

On en déduit la durée :

$$t \approx \sqrt{\frac{2 \times 2}{1{,}48}} \approx 1{,}64 \text{ s}$$

La vitesse finale vaut $v \approx 1{,}48 \times 1{,}64 \approx 2{,}43$ m/s.

**Conclusion.** La pièce descend en 1,64 s environ et arrive à 2,43 m/s, quelle que soit sa masse.

:::

```python run
from math import cos, radians, sin, sqrt

MASS_KG = 10
GRAVITY = 9.81           # N/kg
SLOPE_DEG = 25
FRICTION = 0.3
LENGTH_M = 2


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


slope = radians(SLOPE_DEG)
weight = MASS_KG * GRAVITY
net_force = weight * sin(slope) - FRICTION * weight * cos(slope)
acceleration = net_force / MASS_KG
duration = sqrt(2 * LENGTH_M / acceleration)
print(f"a = {fr(acceleration)} m/s²")
print(f"durée : {fr(duration)} s")
print(f"vitesse finale : {fr(acceleration * duration)} m/s")
```

![Exercice 5 : vitesse de la pièce dans la goulotte à 25°, f = 0,3 : droite v = 1,48 t, de 0 à 2,43 m/s en 1,64 s ; l'aire sous la droite vaut la longueur de la goulotte, 2 m](img/frt-goulotte.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse croît régulièrement, $v \approx 1{,}48\,t$ : sa pente est l'accélération.
- **Point orange.** La pièce sort de la goulotte à $t \approx 1{,}64$ s, à 2,43 m/s.
- **Aire bleue.** Le triangle sous la droite a une aire de 2 m, la longueur parcourue.
- **Interprétation.** Sans frottement, l'accélération vaudrait $g\sin 25° \approx 4{,}15$ m/s² : le frottement en retire près des deux tiers.

## Exercice 6 — Un bridage tenu par la seule friction

**Difficulté : 4/5**

Une pièce de 4 kg est serrée sur la table d'une fraiseuse par une bride qui appuie avec 500 N. Il n'y a **pas de butée** : seule la friction, c'est-à-dire le frottement, retient la pièce.

Le coefficient de frottement vaut 0,25 sous la bride et sur la table. Le bureau des méthodes, qui prépare la fabrication, exige une marge d'au moins 2 : le frottement disponible doit valoir au moins 2 fois l'effort de coupe.

On suppose que la bride est fixée à la table et ne bouge pas. L'effort de coupe est horizontal et ne fait pas basculer la pièce.

![Pièce de 4 kg serrée par une bride de 500 N sur la table, sans butée ; la fraise exerce un effort de coupe horizontal ; deux contacts frottants : bride sur pièce et pièce sur table](img/frt-montage.svg)

1. Calculer la réaction normale de la table, puis le frottement maximal sur la table.
2. Calculer le frottement maximal sous la bride.
3. L'effort de coupe horizontal vaut 120 N. Le bridage est-il accepté ?
4. Même question avec un effort de coupe de 200 N. Que faire ?

**Solution**

1. La table porte le poids et l'effort de la bride :

   $$N_{\text{table}} = 4 \times 9{,}81 + 500 = 39{,}24 + 500 = 539{,}24 \approx 539{,}2 \text{ N}$$

   $$T_{\text{table}} \approx 0{,}25 \times 539{,}2 = 134{,}8 \text{ N}$$

2. Sous la bride, la réaction normale vaut l'effort de serrage :

   $$T_{\text{bride}} = 0{,}25 \times 500 = 125 \text{ N}$$

   Pour glisser, la pièce doit déraper sur les deux contacts à la fois. Leurs frottements s'ajoutent :

   $$T_{\max} \approx 134{,}8 + 125 = 259{,}8 \text{ N}$$

3. La marge vaut :

   $$\frac{259{,}8}{120} \approx 2{,}2 \geq 2$$

   Le bridage est **accepté**.

4. Avec 200 N :

   $$\frac{259{,}8}{200} \approx 1{,}3 < 2$$

   Le bridage est **refusé**. Il y a deux solutions :

   - serrer plus fort : il faudrait $T_{\max} \geq 400$ N, donc un serrage d'au moins 780,4 N, que la pièce et la bride ne supportent pas toujours ;
   - **ajouter une butée** en face de l'effort de coupe : l'effort passe alors par un appui, et non plus par le frottement.

::: demonstration

**Données.** $m = 4$ kg ; serrage $S = 500$ N ; $f = 0{,}25$ sous la bride et sur la table ; effort de coupe $F_c = 120$ N puis 200 N ; marge exigée 2.

**On cherche.** Le frottement disponible $T_{\max}$, la marge $k = T_{\max} / F_c$, puis le serrage nécessaire.

**Raisonnement.** Démonstration directe : principe d'inertie, modèle de Coulomb sur chaque contact, puis comparaison avec la marge exigée.

**Système.** La pièce. **Forces verticales.** Poids $P$, serrage $S$, réaction normale de la table $N_{\text{t}}$. **Forces horizontales.** Effort de coupe $F_c$, frottements $T_{\text{t}}$ (table) et $T_{\text{b}}$ (bride).

**Étape 1, l'équilibre vertical.**

$$N_{\text{t}} - P - S = 0$$

On ajoute $P$ et $S$ aux deux membres :

$$N_{\text{t}} = P + S$$

**Étape 2, les valeurs limites.** On applique la loi de Coulomb à chaque contact. Sur la table :

$$T_{\text{t}} \leq f\,(P + S)$$

Sous la bride, la réaction normale est le serrage $S$ :

$$T_{\text{b}} \leq f\,S$$

Le frottement disponible est la somme des deux limites :

$$T_{\max} = f\,(P + S) + f\,S = f\,(P + 2\,S)$$

**Étape 3, le serrage nécessaire.** On veut que le frottement disponible vaille au moins $k$ fois l'effort de coupe :

$$f \, (P + 2 \, S) \geq k \, F_c$$

On divise les deux membres par $f$, strictement positif, ce qui conserve le sens de l'inégalité :

$$P + 2 \, S \geq \frac{k \, F_c}{f}$$

On retranche $P$, puis on divise par 2 :

$$S \geq \frac{1}{2} \left( \frac{k \, F_c}{f} - P \right)$$

**Étape 4, application numérique.** Le poids vaut $P = 4 \times 9{,}81 = 39{,}24$ N :

$$T_{\max} = 0{,}25 \times (39{,}24 + 2 \times 500) = 259{,}81 \text{ N}$$

On calcule la marge pour les deux efforts :

$$k_{120} = \frac{259{,}81}{120} \approx 2{,}17 \qquad k_{200} = \frac{259{,}81}{200} \approx 1{,}30$$

Pour une marge de 2 sous 200 N, le serrage doit vérifier :

$$S \geq \frac{1}{2} \left( \frac{2 \times 200}{0{,}25} - 39{,}24 \right) = 780{,}38 \text{ N}$$

**Conclusion.** La marge vaut ≈ 2,17 sous 120 N, mais ≈ 1,30 sous 200 N. Il faudrait alors serrer à 780,4 N au moins.

:::

```python run
MASS = 4  # kg
GRAVITY = 9.81  # N/kg
FRICTION_COEFFICIENT = 0.25
CLAMPING_FORCE = 500  # N
REQUIRED_MARGIN = 2
CUTTING_FORCES = (120, 200)  # N


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS * GRAVITY
table_normal_force = weight + CLAMPING_FORCE
table_friction = FRICTION_COEFFICIENT * table_normal_force
clamp_friction = FRICTION_COEFFICIENT * CLAMPING_FORCE
max_friction = table_friction + clamp_friction
print(f"T_max = {fr(max_friction, 1)} N")
for cutting_force in CUTTING_FORCES:
    margin = max_friction / cutting_force
    verdict = "accepté" if margin >= REQUIRED_MARGIN else "refusé"
    print(f"coupe {cutting_force} N : marge {fr(margin, 2)}, {verdict}")

largest_cut = max(CUTTING_FORCES)
needed_normal_sum = REQUIRED_MARGIN * largest_cut / FRICTION_COEFFICIENT
needed_clamping = (needed_normal_sum - weight) / 2
print(f"serrage nécessaire pour une marge de {REQUIRED_MARGIN} "
      f"à {largest_cut} N : {fr(needed_clamping, 1)} N")
```

![Frottement disponible ≈ 259,8 N (≈ 134,8 N sur la table et 125 N sous la bride) comparé aux efforts de coupe : 120 N, marge ≈ 2,2 acceptée ; 200 N, marge ≈ 1,3 refusée](img/frt-graphe-ex3.svg)

**Sur le graphe.**

- **Barre de gauche.** Elle empile les deux frottements disponibles : ≈ 134,8 N sur la table (vert) et 125 N sous la bride (orange).
- **Barre bleue.** L'effort de 120 N tient moins de la moitié de la hauteur : la marge est supérieure à 2.
- **Barre rouge.** L'effort de 200 N dépasse la moitié : la marge tombe à ≈ 1,3.
- **Interprétation.** Un peu d'huile de coupe fait baisser $f$. Si $f$ tombait à 0,1, le frottement disponible ne vaudrait plus que ≈ 103,9 N, moins que les 120 N de la coupe : la butée est plus sûre.

## Exercice 7 — Incliner une goulotte d'évacuation (exercice pivot : choisir l'angle)

**Difficulté : 5/5**

**Énoncé.** En sortie de tour, des bagues en acier descendent seules une goulotte de 1,5 m vers un bac. Elles sont posées à plat et partent sans vitesse. Elles doivent toujours glisser, sans arriver à plus de 2 m/s, sinon elles se marquent.

Pour connaître le frottement, on a posé huit bagues, l'une après l'autre, sur une tôle de la goulotte, que l'on a inclinée lentement. Elles ont commencé à glisser aux angles suivants : 16°, 17°, 18°, 17°, 16°, 19°, 17° et 18°. On prend le même coefficient $f$ au repos et pendant le glissement.

![Exercice 7 : goulotte de 1,5 m inclinée d'un angle α entre la sortie du tour et le bac ; les bagues doivent toujours glisser et arriver à 2 m/s au plus ; angles de glissement mesurés de 16° à 19°](img/frt-evacuation.svg)

**Rappel.** [La moyenne et l'étendue](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) résument une série. La moyenne est la somme des valeurs divisée par leur nombre. L'étendue est l'écart entre la plus grande et la plus petite.

**Rappel.** [La tangente d'un angle aigu](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) est le côté opposé divisé par le côté adjacent ; elle croît avec l'angle.

1. Calculer la moyenne et l'étendue des angles mesurés. En déduire les coefficients de frottement extrêmes.
2. Quel angle faut-il dépasser pour que les huit bagues glissent ?
3. Pour la bague la plus glissante, celle qui part à 16°, calculer la vitesse en bas de la goulotte à 20° puis à 24°.
4. Choisir l'angle de la goulotte.

**Solution**

1. **Statistiques.** Moyenne 17,25°, étendue 3°. Les coefficients vont de $\tan 16° \approx 0{,}287$ à $\tan 19° \approx 0{,}344$.
2. **Toujours glisser.** Il faut dépasser le plus grand angle de frottement mesuré, 19°. On prend au moins 20°.
3. **Vitesse en bas.** On utilise $f \approx 0{,}287$, $a = g(\sin\alpha - f\cos\alpha)$ et $v = \sqrt{2\,a\,d}$. On trouve environ 1,46 m/s à 20°, mais 2,06 m/s à 24°, trop vite.
4. **Choix.** La vitesse atteint 2 m/s vers 23,5° : l'angle doit rester entre 20° et 23,5°. À 22°, la bague la plus glissante arrive à 1,79 m/s.

**Décision : incliner la goulotte à 22°, près du milieu de la plage de 20° à 23,5°. Les huit bagues essayées glissent et arrivent sous 2 m/s.**

**Limite du calcul.** Huit essais ne représentent pas toutes les bagues à venir. De plus, le frottement baisse un peu pendant le glissement. S'il baissait de 10 %, la bague la plus glissante arriverait à environ 2,0 m/s à 22° : on contrôle donc la vitesse sur la vraie goulotte.

::: demonstration

**Données.** Huit angles de glissement : 16, 17, 18, 17, 16, 19, 17 et 18° ; longueur $d = 1{,}5$ m ; vitesse limite 2 m/s ; $g = 9{,}81$ N/kg ; départ sans vitesse.

**On cherche.** La plage d'angles où les huit bagues glissent et arrivent sous 2 m/s.

**Raisonnement.** Démonstration directe : chaque mesure donne un coefficient $f = \tan\alpha$. Le glissement impose le plus grand $f$, la vitesse le plus petit.

**Étape 1, le glissement.** Une bague glisse si $\tan\alpha > f$. La tangente croît avec l'angle : il suffit de dépasser le plus grand angle mesuré.

**Étape 2, l'accélération.** La deuxième loi le long de la pente donne, la masse se simplifiant :

$$a = g\,(\sin\alpha - f\cos\alpha)$$

**Étape 3, la vitesse en bas.** L'accélération est constante et la bague part sans vitesse.

:::: calcul Vitesse après une distance d
- [3] La vitesse est la primitive de l'accélération, nulle à l'instant 0 :

  $$v = a\,t$$

- [3] La distance est la primitive de la vitesse, nulle à l'instant 0 :

  $$d = \frac{1}{2}\,a\,t^2$$

- [4] On tire la durée de la première égalité, en divisant par $a$, strictement positive :

  $$t = \frac{v}{a}$$

- [4] On la remplace dans la seconde :

  $$d = \frac{1}{2}\,a \times \frac{v^2}{a^2} = \frac{v^2}{2\,a}$$

- [2] On multiplie les deux membres par $2\,a$ :

  $$v^2 = 2\,a\,d$$

- [1] La vitesse est positive, on prend la racine carrée :

  $$v = \sqrt{2\,a\,d}$$

::::

**Étape 4, les coefficients.** La somme des huit angles vaut 138°, donc la moyenne vaut $138 / 8 = 17{,}25°$ ; l'étendue vaut $19 - 16 = 3°$. Les coefficients extrêmes sont :

$$f_{\min} = \tan 16° \approx 0{,}287 \qquad f_{\max} = \tan 19° \approx 0{,}344$$

**Étape 5, les vitesses de la bague la plus glissante.** À 20°, $a \approx 0{,}71$ m/s² :

$$v \approx \sqrt{2 \times 0{,}71 \times 1{,}5} \approx 1{,}46 \text{ m/s}$$

À 24°, $a \approx 1{,}42$ m/s² et $v \approx 2{,}06$ m/s : c'est trop.

**Étape 6, l'angle maximal.** La vitesse croît avec l'angle. On essaie des valeurs entre 20° et 24° : à 23,5°, $v \approx 1{,}999$ m/s ; à 23,6°, $v \approx 2{,}012$ m/s. La limite est donc entre les deux.

**Conclusion.** L'angle doit dépasser 19° et ne pas dépasser 23,5°. À 22°, la bague la plus glissante arrive à 1,79 m/s.

:::

```python run
from math import atan, cos, degrees, radians, sin, sqrt, tan
from statistics import mean

SLIP_ANGLES_DEG = (16, 17, 18, 17, 16, 19, 17, 18)
GRAVITY = 9.81           # N/kg
LENGTH_M = 1.5
SPEED_LIMIT = 2          # m/s
TRIAL_ANGLES_DEG = (20, 22, 24)
UPPER_SEARCH_DEG = 45
SEARCH_STEPS = 60


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def exit_speed(angle_deg, friction):
    slope = radians(angle_deg)
    acceleration = GRAVITY * (sin(slope) - friction * cos(slope))
    return sqrt(2 * acceleration * LENGTH_M)


f_min = tan(radians(min(SLIP_ANGLES_DEG)))
f_max = tan(radians(max(SLIP_ANGLES_DEG)))
spread = max(SLIP_ANGLES_DEG) - min(SLIP_ANGLES_DEG)
print(f"moyenne {fr(mean(SLIP_ANGLES_DEG))}°, étendue {spread}°")
print(f"f de {fr(f_min, 3)} à {fr(f_max, 3)}")
print(f"toutes glissent au-delà de {fr(degrees(atan(f_max)), 0)}°")
for angle in TRIAL_ANGLES_DEG:
    print(f"à {angle}° : v = {fr(exit_speed(angle, f_min))} m/s")
low, high = max(SLIP_ANGLES_DEG), UPPER_SEARCH_DEG
for _ in range(SEARCH_STEPS):
    middle = (low + high) / 2
    if exit_speed(middle, f_min) <= SPEED_LIMIT:
        low = middle
    else:
        high = middle
print(f"angle maximal : {fr(low, 1)}°")
```

![Exercice 7 : vitesse d'arrivée de la bague la plus glissante, f = 0,287, selon l'angle de la goulotte ; nulle à 16°, 1,46 m/s à 20°, 1,79 m/s à 22°, 2 m/s vers 23,5°, 2,06 m/s à 24° ; plage verte de 20° à 23,5°](img/frt-evacuation-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est la vitesse d'arrivée de la bague la plus glissante selon l'angle de la goulotte.
- **Tirets rouges.** La limite de 2 m/s, franchie vers 23,5°.
- **Bande grise.** De 16° à 19°, certaines bagues restent bloquées.
- **Bande verte.** De 20° à 23,5°, les huit bagues glissent et arrivent sous 2 m/s ; le point orange marque le choix de 22°.
- **Interprétation.** La bague qui adhère le plus fixe le bas de la plage, la bague la plus glissante en fixe le haut.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Aucune calculatrice n'est nécessaire.

1. Une caisse est posée sur un sol horizontal. La réaction normale vaut 200 N et le coefficient de frottement 0,2. On tire horizontalement avec 30 N. Que vaut le frottement ?
2. On tire maintenant la même caisse avec 50 N. Glisse-t-elle ? Que vaut le frottement ?
3. Léa affirme : « Je pose la pièce sur sa plus grande face, elle glissera moins facilement. » Vrai ou faux ? Justifiez par une phrase.
4. Une plaque de caoutchouc commence à glisser quand on incline son support à 45°. Que vaut le coefficient de frottement ?
5. Cette question vient du cours de Première sur l'équilibre. Une caisse de poids 300 N est posée sur une rampe à 30°, sans frottement. Quelle force parallèle à la rampe la retient ? On rappelle que le sinus de 30° vaut 0,5.

**Solution**

1. **30 N.** La limite vaut 0,2 fois 200, soit 40 N. La caisse adhère, donc le frottement compense la traction. À revoir : [Les lois de Coulomb du frottement solide](#les-lois-de-coulomb-du-frottement-solide).
2. **Oui, elle glisse, et le frottement vaut 40 N.** L'équilibre demanderait 50 N, plus que la limite. À revoir : [Les lois de Coulomb du frottement solide](#les-lois-de-coulomb-du-frottement-solide).
3. **Faux.** La limite dépend de $f$ et de $N$, pas de l'aire de contact. À revoir : [Le modèle de Coulomb](#le-modele-de-coulomb).
4. **1.** C'est la tangente de 45°. À revoir : [Le glissement sur un plan incliné](#le-glissement-sur-un-plan-incline).
5. **150 N.** C'est la composante du poids le long de la pente : 300 fois 0,5. À revoir : [lois de Newton et équilibre d'un solide](lois-newton-equilibre.md).

## L'essentiel

- Le frottement s'adapte à l'équilibre, jusqu'à une valeur limite proportionnelle à la réaction normale.
  - $\boldsymbol{T \leq f \times N}$
- L'égalité n'est vraie qu'à la limite du glissement ou pendant le glissement.
  - $\boldsymbol{T = f \times N}$
- L'angle de frottement délimite le cône où reste la réaction totale.
  - $\boldsymbol{\tan \varphi = f}$
- Sur un plan incliné, une pièce posée commence à glisser quand la pente atteint l'angle de frottement.
  - $\boldsymbol{f = \tan \alpha}$
- La réaction normale n'est pas toujours égale au poids : une bride, une sangle ou une pente la modifient.
- Le frottement s'oppose au glissement, réel ou possible : on cherche ce sens avant de calculer.
- Image mentale : l'armoire que l'on pousse. Le sol résiste autant que l'on pousse, puis il cède d'un coup.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si une pièce glisse | calculer $T$ par l'équilibre, puis comparer à $fN$ | Les formules |
| Relier $f$ et un angle | $\tan\varphi = f$ | Les formules |
| Mesurer $f$ | incliner jusqu'au glissement : $f = \tan\alpha$ | Exemple travaillé |
| Savoir si une pièce posée tient sur une pente | elle tient si $\tan\alpha \leq f$ | Exercice 1 |
| Trouver la force qui fait glisser | dépasser $fN$ (traction horizontale) | Exercice 2 |
| Traiter une traction inclinée de $\theta$ vers le haut | $N = P - F\sin\theta$, puis $F\cos\theta = fN$ | Exercice 3 |
| Monter une charge sur une pente | $F = P\sin\alpha + fP\cos\alpha$ | Exercice 4 |
| Retenir une charge sur une pente | $F_{\min} = P\sin\alpha - fP\cos\alpha$, si $\tan\alpha > f$ | Exercice 4 |
| Calculer l'accélération d'une pièce qui glisse vers le bas | $a = g(\sin\alpha - f\cos\alpha)$ | Exercice 5 |
| Vérifier un bridage par frottement | somme des $fN$ de chaque contact ≥ marge × effort | Exercice 6 |
| Calculer une vitesse d'arrivée, départ arrêté | $v = \sqrt{2\,a\,d}$ | Exercice 7 |
| Choisir l'angle d'une goulotte | glisser : $\tan\alpha > f_{\max}$ ; vitesse : calcul avec $f_{\min}$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [T. Pardoen, *LEPL1201, cours 5 : Forces de frottement*, université catholique de Louvain](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours5-frottement.pdf) : preuves « Le frottement suit la traction, puis plafonne » et « La pente où la pièce part » ; tableau des coefficients au repos et pendant le glissement.
- [Université numérique, *Lois du frottement, exemple*](https://moodle.luniversitenumerique.fr/pluginfile.php/1116/mod_resource/content/1/EXEMPLE-LOIS%20DU%20FROTTEMENT.pdf) : preuve « La réaction reste dans le cône ».
- [A. Chauchat et V. Dorel, *Contact entre deux solides, frottements*, École normale supérieure de Lyon, 2020](https://perso.ens-lyon.fr/valentin.dorel/LPs/LP%2001%20Frottements.pdf) : coefficients de l'acier sec et de l'acier graissé.

## Vidéos et liens

- [Vidéo — Gilles Maurin : les lois de Coulomb du frottement solide (cours)](https://youtu.be/N2ntC94zLC8)
- [Vidéo — FEMTO, la physique expliquée : glissement sur un plan incliné](https://youtu.be/Defqw-ISwZ4)
- [Vidéos : frottement solide, loi de Coulomb (YouTube)](https://www.youtube.com/results?search_query=frottement+solide+loi+de+Coulomb+cours)
- [Vidéos : cône de frottement et angle de frottement (YouTube)](https://www.youtube.com/results?search_query=c%C3%B4ne+de+frottement+angle+de+frottement)
- [Vidéos : glissement sur un plan incliné avec frottement (YouTube)](https://www.youtube.com/results?search_query=plan+inclin%C3%A9+avec+frottement+coefficient)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
