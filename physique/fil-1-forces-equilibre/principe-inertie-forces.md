---
id: Timmy-PHY-FOR-PINE-001
titre: Principe d'inertie et schéma des forces
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, principe d'inertie, schéma des forces, frottement, décomposition, vitesse constante]
metiers: [Méthodes, Maintenance]
ordre: 2
resume: Un objet qui avance tout droit à vitesse constante n'a pas besoin d'une force pour continuer. Les forces qu'il subit se compensent, comme pour un objet immobile. Ce principe d'inertie permet de calculer un frottement, une réaction ou la tension d'un câble, à l'aide d'un schéma des forces et de deux axes.
---

> **Fil rouge 1 (forces & équilibre)** · **Vient de** : [forces, poids et équilibre](forces-poids-equilibre.md) (3ème) · outils mathématiques : [repères et vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md), [trigonométrie du triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) · **Sert à** : [lois de Newton et équilibre d'un solide](lois-newton-equilibre.md) (1ère), [vitesse instantanée et vecteur vitesse](../fil-2-mouvement/mouvement-vitesse-instantanee.md) (même classe)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions » : modéliser une action par une force, principe d'inertie, cas de l'immobilité, du mouvement rectiligne uniforme et de la chute libre à une dimension

**À la fin de ce cours, vous saurez :**

- reconnaître des forces qui se compensent sur une chronophotographie (exercices 1 et 7) ;
- prévoir ce que devient la vitesse quand une force n'est plus compensée (exercice 2) ;
- séparer une force inclinée en une partie horizontale et une partie verticale (exercices 3 et 4) ;
- calculer un frottement, une réaction ou une tension avec deux axes (exercices 2 à 6) ;
- choisir un treuil pour monter une charge sur une rampe (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Système, référentiel et vecteur vitesse

Dans un train qui roule, votre sac est immobile pour vous, mais il file à toute allure pour quelqu'un resté sur le quai. Avant de décrire un mouvement, il faut donc dire **ce que l'on étudie** et **par rapport à quoi**.

<!-- zone-niveau systeme-referentiel : 3ème → Seconde -->
::: niveau 3ème
Le **système** est l'objet que l'on étudie, comme en 3ème avec le diagramme objet-interaction. Ici, par exemple, c'est une pièce de 25 kg poussée par un **vérin**, un cylindre dont la tige sort et pousse.

Pour simplifier, on peut remplacer cette pièce par **un seul point** qui porte toute sa masse : un point de 25 kg. On oublie sa forme et sa taille, on ne garde que sa position. Ce n'est pas encore au programme de 3ème : en Seconde, ce point s'appellera un **point matériel**.

Un mouvement se décrit toujours **par rapport à un objet de référence**. Un passager assis dans un train est immobile par rapport à son siège, mais il avance par rapport au quai. C'est la relativité du mouvement, vue au collège.

À l'atelier, on décrit les mouvements par rapport au sol, aux bâtis des machines et aux murs. En Seconde, cet objet de référence s'appellera le **référentiel**, ici le **référentiel terrestre**.
:::

::: niveau Seconde
On appelle **système** l'objet étudié ; en Seconde, on le modélise par un **point matériel**, un point unique auquel on attribue toute la masse.

On appelle **référentiel** l'objet de référence par rapport auquel on décrit le mouvement. Pour les machines d'un atelier, on choisit le **référentiel terrestre** : le sol, les bâtis, les murs.
:::

<!-- zone-niveau vecteur-vitesse : 3ème → Seconde -->
::: niveau 3ème
Au collège, on a vu qu'une vitesse a une **direction**, un **sens** et une **valeur**. Sa valeur se calcule en divisant la distance parcourue par la durée du trajet, $v = \dfrac{d}{t}$, et s'exprime en mètres par seconde (m/s).

On peut donc la dessiner comme une force, par une **flèche** qui part de l'objet. Elle suit la direction et le sens où il avance. Plus l'objet va vite, plus elle est longue.

Pour une caisse qu'un **palan**, un appareil de levage, fait descendre, la flèche de la vitesse est verticale, vers le bas. En Seconde, cette flèche s'appellera le **vecteur vitesse**, noté $\vec{v}$.

Un mouvement est **rectiligne uniforme** quand l'objet avance en ligne droite et que la valeur de sa vitesse ne change pas. La flèche garde alors la même direction, le même sens et la même longueur. Sur une suite de photos prises toutes les 0,2 s, l'objet parcourt alors la même distance entre deux photos.
:::

::: niveau Seconde
À chaque instant, la vitesse du système est décrite par un **vecteur vitesse** $\vec{v}$. Il est tangent à la trajectoire, orienté dans le sens du mouvement, et sa valeur $v$ s'exprime en m/s.

Un mouvement est dit **rectiligne uniforme** quand la trajectoire est une droite et que la valeur de la vitesse est constante. Le vecteur vitesse ne change alors ni de direction, ni de sens, ni de valeur.
:::

::: facile
Le **système** est l'objet étudié.
Le **référentiel** est l'objet de référence, souvent le sol.
On décrit le mouvement par rapport au référentiel.
Le **vecteur vitesse** est une flèche.
Il montre le sens du mouvement et la vitesse.
:::

## Le principe d'inertie

On croit spontanément qu'un objet qui avance a besoin d'une force pour continuer d'avancer. C'est une idée fausse, que Galilée puis Newton ont corrigée. Une pièce lancée sur une glace parfaite, sans aucun frottement, continuerait tout droit à la même vitesse, sans que rien ne la pousse. Un chariot lancé finit par s'arrêter, parce que des frottements le freinent.

<!-- zone-niveau principe-inertie : 3ème → Seconde -->
::: niveau 3ème
En 3ème, on a vu qu'un objet **immobile** subit des forces qui **se compensent**. Une pièce posée sur une table subit son poids, vers le bas, et la réaction de la table, vers le haut, de même valeur.

La règle va plus loin : un objet qui avance **en ligne droite à vitesse constante** subit lui aussi des forces qui se compensent. Prenons la pièce de 25 kg :

- **À l'horizontale.** Le vérin la pousse vers l'avant avec 30 N. Le plan la freine vers l'arrière avec un frottement de 30 N.
- **À la verticale.** Le poids, $25 \times 9{,}81 \approx 245{,}3$ N, est compensé par la réaction du plan, elle aussi d'environ 245,3 N.

La règle marche aussi dans l'autre sens : si les forces se compensent, l'objet reste immobile ou garde un mouvement en ligne droite à vitesse constante. En Seconde, cette règle s'appellera le **principe d'inertie**. On précisera qu'elle vaut pour les mouvements décrits par rapport au sol, le référentiel terrestre.
:::

::: niveau Seconde
Le **principe d'inertie** s'énonce ainsi, dans le référentiel terrestre :

- si les forces qui s'exercent sur un système **se compensent**, alors ce système est **immobile** ou en **mouvement rectiligne uniforme** ;
- réciproquement, si un système est immobile ou en mouvement rectiligne uniforme, alors les forces qui s'exercent sur lui se compensent.

L'objet immobile étudié en 3ème n'est donc qu'un cas particulier, celui d'une vitesse nulle.

Le choix du référentiel compte. Dans un camion qui freine, une caisse posée sur un plancher glissant part vers l'avant sans que rien ne la pousse. Par rapport à ce camion, le principe ne s'applique pas.
:::

<!-- zone-niveau contraposee-inertie : 3ème → Seconde -->
::: niveau 3ème
On se sert très souvent de la même règle **retournée**. Si la vitesse d'un objet change, parce qu'il accélère, ralentit ou tourne, alors les forces qu'il subit **ne se compensent pas**.

Exemple : une caisse de 40 kg a un poids de $40 \times 9{,}81 = 392{,}4$ N. Si le câble du palan ne la retient plus qu'avec 300 N, il reste $392{,}4 - 300 = 92{,}4$ N vers le bas que rien ne compense. Si la caisse descendait déjà, sa descente accélère. En Seconde, cette façon de retourner une règle s'appellera la **contraposée**.
:::

::: niveau Seconde
On utilise très souvent la **contraposée** de ce principe. Si le vecteur vitesse d'un système varie, alors les forces qui s'exercent sur lui **ne se compensent pas**. Le vecteur varie quand le système accélère, ralentit ou change de direction.

**La chute libre** en est un exemple. Une clé lâchée dans l'atelier ne subit que son poids, si l'on néglige l'action de l'air. Rien ne compense cette force : la vitesse, verticale, augmente vers le bas. Lancée vers le haut, la clé ralentit d'abord, puis redescend.
:::

::: facile
Les forces se compensent.
Alors l'objet reste immobile, ou il avance tout droit à vitesse constante.
C'est le **principe d'inertie**.
Sans frottement, un objet lancé continue tout seul.
:::

## Voir la vitesse sur une chronophotographie

Pour savoir si une vitesse est constante, on peut prendre des photos à la suite et les superposer. Une **chronophotographie** enregistre les positions successives du système à intervalles de temps réguliers, par exemple toutes les 0,2 s.

Si les points sont alignés et **régulièrement espacés**, le système parcourt la même distance pendant chaque intervalle. Le mouvement est rectiligne uniforme, donc les forces se compensent.

Si les écarts augmentent, la valeur de la vitesse augmente : d'après la contraposée du principe d'inertie, les forces ne se compensent pas. C'est aussi le cas si les écarts diminuent, ou si les points dessinent une courbe.

![Chronophotographie toutes les 0,2 s : 1. points également espacés, vitesse constante, forces qui se compensent. 2. écarts qui grandissent, l'objet accélère, les forces ne se compensent pas](img/ine-chrono.svg)

::: facile
On prend une photo de l'objet toutes les 0,2 s.
Cette suite de photos est une **chronophotographie**.
Les points ont le même écart : la vitesse reste la même.
Les écarts grandissent : la vitesse augmente.
Alors les forces ne se compensent pas.
:::

## Le schéma des forces en quatre gestes

Pour exploiter le principe d'inertie, on procède toujours dans le même ordre :

1. **définir le système** et le référentiel : on entoure le système d'un pointillé, car seules comptent les forces qu'il **subit** ;
2. faire l'**inventaire des forces** à l'aide du diagramme objet-interaction vu au collège : le poids, puis les forces des objets en contact. Un appui peut en exercer deux : une réaction qui porte, un frottement qui freine ;
3. choisir **deux axes** perpendiculaires, en général horizontal et vertical ;
4. écrire que, sur chaque axe, les forces se compensent.

```mermaid
flowchart TB
    I["1. Isoler<br/>l'objet"] --> L["2. Liste<br/>des forces"]
    L --> A["3. Choisir<br/>deux axes"]
    A --> E["4. Chaque axe<br/>se compense"]
    E --> R["Force inconnue<br/>trouvée"]
```

> **À retenir** : dans le référentiel terrestre, un système est immobile ou en mouvement rectiligne uniforme si et seulement si les forces qu'il subit se compensent. Un vecteur vitesse qui varie signale des forces qui ne se compensent pas.

::: facile
On suit 4 étapes.
1. On choisit le système.
2. On fait la liste des forces.
3. On choisit 2 axes.
4. On écrit que les forces se compensent sur chaque axe.
:::

# Les formules

## Écrire le principe d'inertie

On note $\sum \vec{F}$ la somme vectorielle des forces : le signe $\sum$, lettre grecque « sigma », se lit « somme ». Dire que les forces se compensent, c'est dire que cette somme est le vecteur nul :

$$\sum \vec{F} = \vec{0} \quad \text{équivaut à} \quad \vec{v} \text{ constant}$$

- $\vec{F}$ désigne chaque force que le système subit, en newtons (N) ;
- $\vec{v}$ est le vecteur vitesse du système dans le référentiel terrestre, en m/s ;
- « équivaut à » signifie que la règle marche dans les deux sens.

Le vecteur vitesse est constant quand le système est immobile ($\vec{v} = \vec{0}$) ou en mouvement rectiligne uniforme.

**Ce que cela représente.**

- **Données.** Une chronophotographie : la ligne 1 a des points également espacés, la ligne 2 des écarts qui grandissent.
- **Résultat.** La ligne 1 correspond à $\sum \vec{F} = \vec{0}$ ; la ligne 2 à $\sum \vec{F} \neq \vec{0}$.
- **Interprétation.** On peut lire sur un simple relevé de positions si les forces se compensent.

::: demonstration Une vitesse qui varie révèle des forces qui ne se compensent pas

**Données.** Le principe d'inertie lui-même. C'est une loi de la physique : elle vient de l'expérience, on ne la démontre pas. On l'admet.

**On cherche.** À justifier sa contraposée : si $\vec{v}$ varie, alors $\sum \vec{F} \neq \vec{0}$.

**Raisonnement.** Démonstration par l'absurde : on suppose que les forces se compensent alors que la vitesse varie, et on trouve une contradiction.

**Étape 1, supposer le contraire.** Supposons que le vecteur vitesse varie et que les forces se compensent quand même :

$$\sum \vec{F} = \vec{0}$$

**Étape 2, appliquer le principe.** D'après le principe d'inertie, le système est alors immobile ou en mouvement rectiligne uniforme. Son vecteur vitesse est donc constant.

**Étape 3, conclure.** Cela contredit la donnée de départ, un vecteur vitesse qui varie. La supposition est donc fausse.

**Conclusion.** Si le vecteur vitesse varie, la somme des forces, en newtons, n'est pas nulle :

$$\sum \vec{F} \neq \vec{0}$$

**Source.** [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025, diapositives 13 et 14](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf) pour l'énoncé du principe.

:::

## Décomposer une force inclinée

Une force inclinée agit à la fois horizontalement et verticalement. On la remplace par ses deux **composantes**, une sur chaque axe ; elles forment avec elle un triangle rectangle. Si $\alpha$ (lettre grecque « alpha ») est l'angle entre la force et l'axe horizontal, leurs valeurs sont :

$$F_x = F \cos \alpha \qquad F_y = F \sin \alpha$$

- $F$ est la valeur de la force, en N ;
- $F_x$ est la valeur de sa composante horizontale, $F_y$ celle de sa composante verticale, en N ;
- $\alpha$ est un angle aigu, mesuré à partir de l'**horizontale**.

Par exemple, une force de 100 N à 60° de l'horizontale a une composante horizontale de $100 \times 0{,}5 = 50$ N.

Ce calcul va plus loin que le programme de physique-chimie de Seconde, qui demande seulement de représenter la force d'un support sans la calculer. Il emprunte aux mathématiques la [trigonométrie du triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md), vue en 3ème.

**Ce que cela représente.**

- **Données.** Une poussée $F$ de 250 N, inclinée de $\alpha = 20°$ sous l'horizontale.
- **Méthode.** $F$ est l'hypoténuse du triangle rectangle : $F_x = F \cos \alpha$ (côté adjacent) et $F_y = F \sin \alpha$ (côté opposé).
- **Résultat.** $F_x \approx 234{,}9$ N et $F_y \approx 85{,}5$ N, d'après les calculs ci-dessous.
- **Interprétation.** La poussée fait avancer avec presque toute sa valeur, mais elle appuie aussi vers le bas.

La composante horizontale est le côté adjacent :

$$F_x = 250 \times \cos 20° \approx 250 \times 0{,}9397 \approx 234{,}9 \text{ N}$$

La composante verticale est le côté opposé :

$$F_y = 250 \times \sin 20° \approx 250 \times 0{,}3420 \approx 85{,}5 \text{ N}$$

![La poussée F = 250 N inclinée de 20° remplacée par Fx ≈ 234,9 N horizontale et Fy ≈ 85,5 N verticale ; le triangle rectangle de côtés adjacent et opposé](img/ine-decomp.svg)

Attention : 234,9 et 85,5 ne s'additionnent pas pour donner 250. Les composantes sont les côtés de l'angle droit, et $\sqrt{234{,}9^2 + 85{,}5^2} \approx 250$, d'après le théorème de Pythagore.

::: demonstration Les composantes d'une force inclinée

**Données.** Une force de valeur $F$ fait un angle aigu $\alpha$ avec l'axe horizontal. Ses composantes ont pour valeurs $F_x$ et $F_y$. L'axe vertical est perpendiculaire à l'axe horizontal.

**On cherche.** Les valeurs $F_x$ et $F_y$ en fonction de $F$ et de $\alpha$.

**Raisonnement.** Démonstration directe : on place les deux composantes bout à bout, puis on utilise la définition du cosinus et du sinus.

**Étape 1, reconnaître le triangle rectangle.** Les deux composantes sont perpendiculaires, et leur somme est la force. Les trois flèches forment donc un triangle rectangle : $F$ est l'hypoténuse, $F_x$ le côté adjacent à $\alpha$ et $F_y$ le côté opposé.

:::: calcul Isoler chaque composante
- [3] On écrit la définition du cosinus, puis celle du sinus :

  $$\cos \alpha = \frac{F_x}{F} \qquad \sin \alpha = \frac{F_y}{F}$$

- [4] La valeur $F$ n'est pas nulle : on multiplie les deux membres de chaque égalité par $F$.
- [1] On obtient les deux composantes :

  $$F_x = F \cos \alpha \qquad F_y = F \sin \alpha$$

::::

**Conclusion.** Les composantes valent $F \cos \alpha$ et $F \sin \alpha$, en newtons, quand $\alpha$ est mesuré à partir de l'horizontale.

**Source.** [Préparation au concours de professeur (CAPES), *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1, diapositive 5](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf) pour le cosinus et le sinus dans un triangle rectangle.

:::

## L'équilibre sur deux axes

Une fois chaque force inclinée décomposée, on écrit que les forces se compensent axe par axe :

- **À l'horizontale.** La somme des forces vers la droite est égale à la somme des forces vers la gauche.
- **À la verticale.** La somme des forces vers le haut est égale à la somme des forces vers le bas.

Pour l'écrire en une seule égalité, on choisit un sens sur chaque axe. On compte $+$ une force dans ce sens et $-$ une force dans l'autre. Cette valeur avec son signe est la **coordonnée** de la force sur l'axe :

$$\sum F_x = 0 \qquad \sum F_y = 0$$

- $\sum F_x$ est la somme des coordonnées sur l'axe horizontal, en N ;
- $\sum F_y$ est la somme des coordonnées sur l'axe vertical, en N.

**Ce que cela représente.**

- **Données.** Une caisse de poids $P = 500$ N avance en ligne droite, à vitesse constante, sur un sol horizontal. On la tire à l'horizontale avec $F = 80$ N. Elle subit un frottement $f$ et une réaction $R$.
- **Méthode.** À l'horizontale, $F - f = 0$. À la verticale, $R - P = 0$.
- **Résultat.** $f = F = 80$ N et $R = P = 500$ N.
- **Interprétation.** Deux axes donnent deux égalités : on peut trouver deux forces inconnues.

::: demonstration Une égalité par axe

**Données.** Des forces situées dans un même plan, qui se compensent. Le plan est muni de deux axes perpendiculaires $x$ et $y$. Une force $\vec{F}$ a pour coordonnées $F_x$ et $F_y$.

**On cherche.** Deux égalités entre nombres, à la place de l'égalité entre vecteurs.

**Raisonnement.** Démonstration directe : on utilise deux propriétés des [coordonnées d'un vecteur](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md), vues en Seconde.

**Étape 1, additionner.** Pour additionner des vecteurs, on additionne leurs coordonnées. La somme des forces a donc pour coordonnées :

$$\sum \vec{F} \begin{pmatrix} \sum F_x \\ \sum F_y \end{pmatrix}$$

**Étape 2, comparer au vecteur nul.** Les forces se compensent, donc cette somme est le vecteur nul, de coordonnées 0 et 0. Deux vecteurs égaux ont les mêmes coordonnées :

$$\sum F_x = 0 \qquad \sum F_y = 0$$

**Conclusion.** Des forces qui se compensent ont une somme de coordonnées égale à 0 N sur chaque axe. Réciproquement, si les deux sommes sont nulles, les forces se compensent.

**Source.** [Massachusetts Institute of Technology, *Static Equilibrium Force and Moment*, en anglais, page 32](https://web.mit.edu/1.105/emech2_04.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\vec{v}$ | vitesse (vecteur : valeur et direction) | pièce emportée par un convoyeur |
| $\sum \vec{F}$ | somme vectorielle des forces | bilan de toutes les forces sur la pièce |
| $P$ | valeur du poids, $P = m \times g$ avec $m$ en kg et $g = 9{,}81$ N/kg | 245,3 N pour une pièce de 25 kg |
| $R$ | valeur de la réaction : la force d'un appui, perpendiculaire à cet appui | le sol qui porte un chariot |
| $f$ | valeur du frottement, le long de l'appui, opposé au glissement | pièce qui glisse sur un plan |
| $T$ | valeur de la tension d'un câble, la force qu'il exerce | câble d'un palan ou d'un treuil |
| $\alpha$ | angle entre la force et l'horizontale ; sur une rampe, angle de la rampe | inclinaison d'une poussée ou d'une rampe |
| $F_x$, $F_y$ | composantes horizontale et verticale | ce qui fait avancer, ce qui appuie |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    F3["Forces, poids,<br/>équilibre (3ème)"] --> I["Principe d'inertie<br/>(2nde)"]
    T["Trigonométrie<br/>(mathématiques, 3ème)"] --> I
    I --> N["Lois de Newton<br/>(1ère)"]
    N --> F["Frottement,<br/>adhérence (Tle)"]
    click F3 href "forces-poids-equilibre.md"
    click T href "../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md"
    click N href "lois-newton-equilibre.md"
    click F href "frottement-adherence.md"
```

En 3ème, l'équilibre concernait les objets immobiles. Ce cours l'étend aux objets qui avancent **à vitesse constante** : un convoyeur, un palan qui monte régulièrement, un chariot poussé sans à-coups. Il ajoute aussi un outil décisif : la décomposition d'une force inclinée, qui vient de la [trigonométrie du triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md).

Le frottement n'est pas une notion du programme de physique-chimie de Seconde. On le traite ici comme une force de contact inconnue, que le principe d'inertie permet de calculer.

En Première, les [lois de Newton](lois-newton-equilibre.md) diront ce qui se passe quand les forces ne se compensent pas : la force qui reste fixe la variation de la vitesse.

Le cours de Terminale sur le [frottement](frottement-adherence.md) montrera que le frottement ne peut pas dépasser une valeur limite, qui décide si une pièce glisse ou non. Ce modèle, la loi de Coulomb, n'est pas au programme de physique-chimie du lycée : il est étudié en Terminale dans la spécialité sciences de l'ingénieur.

# Exemple travaillé

**Un vérin pousse une pièce de 25 kg sur un plan de glissement, à vitesse constante.** Le vérin exerce une poussée horizontale de 30 N. On cherche la force de frottement et la réaction du plan.

**Étape 1, définir le système.** Le système est la pièce, étudiée dans le référentiel terrestre. Son mouvement est rectiligne uniforme.

**Étape 2, faire l'inventaire des forces.** La pièce subit quatre forces :

- le poids $P$, vertical, vers le bas ;
- la réaction $R$ du plan, verticale, vers le haut ;
- la poussée $F$ du vérin, horizontale, vers l'avant ;
- le frottement $f$ du plan, horizontal, vers l'arrière, opposé au glissement.

Le plan exerce donc deux actions : il porte la pièce ($R$) et il la freine ($f$).

**Étape 3, calculer le poids.** On utilise la formule de 3ème, $P = m \times g$, avec $g = 9{,}81$ N/kg :

$$P = 25 \times 9{,}81 = 245{,}25 \approx 245{,}3 \text{ N}$$

**Étape 4, appliquer le principe d'inertie sur chaque axe.** Le mouvement est rectiligne uniforme, donc les forces se compensent. Sur l'axe horizontal :

$$F - f = 0$$

On ajoute $f$ aux deux membres :

$$f = F = 30 \text{ N}$$

Sur l'axe vertical :

$$R - P = 0$$

On ajoute $P$ aux deux membres :

$$R = P \approx 245{,}3 \text{ N}$$

![La pièce de 25 kg et ses quatre forces : F = 30 N du vérin vers l'avant, f = 30 N de frottement vers l'arrière, P ≈ 245,3 N vers le bas, R ≈ 245,3 N vers le haut](img/ine-graphe-ex.svg)

**Sur le schéma.**

- **Horizontale.** La poussée $F$ et le frottement $f$ se compensent.
- **Verticale.** Le poids $P$ et la réaction $R$ se compensent.
- **Interprétation.** La poussée du vérin ne sert pas à « faire avancer » la pièce : elle compense le frottement.

Si le frottement reste à 30 N, une poussée plus forte ferait accélérer la pièce. Une poussée plus faible la ferait ralentir jusqu'à l'arrêt.

# Pièges classiques

> **Piège classique** : croire qu'un objet qui avance est poussé par une force plus grande que les autres.
>
> - **Copie fautive.** « La pièce avance, donc la poussée est plus grande que le frottement : $F > f$. »
> - **Diagnostic.** C'est vrai quand la vitesse augmente. Ici, elle est constante.
> - **Correction.** À vitesse constante, en ligne droite, les forces se compensent : $f = F = 30$ N.

> **Piège n°2** : penser qu'un objet immobile ne subit aucune force.
>
> - **Copie fautive.** « La pièce posée sur la table ne bouge pas, donc aucune force n'agit sur elle. »
> - **Diagnostic.** « Immobile » veut dire « forces qui se compensent », pas « aucune force ».
> - **Correction.** La pièce subit son poids et la réaction de la table, de même valeur et de sens contraires.

> **Piège n°3** : additionner les valeurs sans regarder le sens.
>
> - **Copie fautive.** « 30 N vers la droite et 30 N vers la gauche font 60 N. »
> - **Diagnostic.** Deux forces de sens contraires se retranchent.
> - **Correction.** On compte un sens avec $+$ et l'autre avec $-$ : $30 - 30 = 0$ N.

> **Piège n°4** : échanger le cosinus et le sinus.
>
> - **Copie fautive.** « Rampe de 25° : le long de la rampe, le poids compte pour $P \cos 25°$. »
> - **Diagnostic.** L'angle de 25° sépare le poids et la **perpendiculaire** à la rampe. Le long de la rampe, c'est le côté opposé.
> - **Correction.** C'est $P \sin 25°$. Rampe à plat : $\sin 0° = 0$, rien ne tire la pièce.

> **Piège n°5** : écrire que la réaction du sol est toujours égale au poids.
>
> - **Copie fautive.** « Je tire la caisse vers le haut avec une sangle. Son poids vaut 588,6 N, donc $R = 588{,}6$ N. »
> - **Diagnostic.** La sangle porte une partie du poids : il y a trois forces à la verticale, pas deux.
> - **Correction.** Avec 100 N de la sangle vers le haut, $R = 588{,}6 - 100 = 488{,}6$ N.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. On prend $g = 9{,}81$ N/kg.

## Exercice 1 — Lire une chronophotographie

**Difficulté : 1/5**

**Énoncé.** Une pièce posée sur un convoyeur est photographiée toutes les 0,2 s. Ses positions successives, mesurées sur la photo, valent 0 ; 6 ; 12 ; 18 et 24 cm.

1. Comment évolue la distance parcourue entre deux photos ?
2. Calculer la vitesse de la pièce, en m/s.
3. Que peut-on dire des forces qui s'exercent sur elle ?

**Solution**

1. **Écarts.** La pièce avance de 6 cm entre deux photos, toujours la même distance, en ligne droite.
2. **Vitesse.** $v = 0{,}06 / 0{,}2 = 0{,}3$ m/s.
3. **Forces.** Le mouvement est rectiligne et uniforme : d'après le principe d'inertie, les forces se compensent.

::: demonstration

**Données.** Des positions en ligne droite : 0 ; 6 ; 12 ; 18 ; 24 cm. Entre deux photos, la pièce parcourt une distance $d$ pendant la durée $t = 0{,}2$ s.

**On cherche.** La nature du mouvement, la vitesse et la conclusion sur les forces.

**Raisonnement.** Démonstration directe : des écarts égaux en ligne droite signent un mouvement rectiligne uniforme, et le principe d'inertie relie ce mouvement aux forces.

**Étape 1, les écarts.** Les quatre écarts sont égaux : $6 - 0$, $12 - 6$, $18 - 12$ et $24 - 18$ valent tous 6 cm, soit 0,06 m.

**Étape 2, la vitesse.** On divise la distance par la durée :

$$v = \frac{d}{t} = \frac{0{,}06}{0{,}2} = 0{,}3 \text{ m/s}$$

**Conclusion.** La pièce va en ligne droite à 0,3 m/s constants : les forces qu'elle subit se compensent.

:::

```python run
POSITIONS_CM = [0, 6, 12, 18, 24]
INTERVAL_S = 0.2
CM_PER_M = 100


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


pairs = zip(POSITIONS_CM, POSITIONS_CM[1:])
gaps = [after - before for before, after in pairs]
print("écarts :", " ; ".join(str(gap) for gap in gaps), "cm")
uniform = len(set(gaps)) == 1
speed = gaps[0] / CM_PER_M / INTERVAL_S
print(f"vitesse : {fr(speed, 1)} m/s")
print("forces : se compensent" if uniform else "forces : ne se compensent pas")
```

![Exercice 1 : chronophotographie d'une pièce sur un convoyeur toutes les 0,2 s ; positions 0, 6, 12, 18 et 24 cm, écarts égaux de 6 cm ; vitesse 0,3 m/s constante : les forces se compensent](img/ine-convoyeur.svg)

**Sur le schéma.**

- **Points bleus.** Ce sont les positions successives de la pièce, toutes les 0,2 s.
- **Accolades.** Elles montrent des écarts tous égaux à 6 cm.
- **Interprétation.** Des points également espacés sur une droite signent un mouvement rectiligne uniforme, donc des forces qui se compensent.

## Exercice 2 — Le palan qui descend une caisse

**Difficulté : 2/5**

Un palan descend une caisse de 40 kg **à vitesse constante**.

1. Quelle force le câble exerce-t-il sur la caisse ?
2. Le câble ne tire plus que 300 N. Que se passe-t-il ?

**Solution**

1. Le poids de la caisse vaut :

   $$P = 40 \times 9{,}81 = 392{,}4 \text{ N}$$

   La caisse descend en ligne droite à vitesse constante : les forces se compensent, même si elle descend. La **tension** $T$, la force du câble, vaut donc :

   $$T = P = 392{,}4 \text{ N, vers le haut}$$

2. Il reste une force non compensée, vers le bas :

   $$P - T = 392{,}4 - 300 = 92{,}4 \text{ N}$$

   D'après le principe d'inertie, la vitesse ne peut plus rester constante : la descente **accélère**. C'est ce qui arrive, par exemple, si le frein du palan patine et ne retient plus assez la charge.

::: demonstration

**Données.** $m = 40$ kg ; $g = 9{,}81$ N/kg ; tension réduite à $T' = 300$ N dans la question 2.

**On cherche.** La tension $T$ à vitesse constante, puis l'effet d'une tension réduite.

**Raisonnement.** Démonstration directe : le système est la caisse, dans le référentiel terrestre. Elle subit deux forces verticales, le poids $\vec{P}$ et la tension $\vec{T}$ du câble. On applique le principe d'inertie, puis sa contraposée.

**Étape 1, descente à vitesse constante.** Le mouvement est rectiligne uniforme ; d'après le principe d'inertie :

$$\vec{T} + \vec{P} = \vec{0}$$

On retranche $\vec{P}$ aux deux membres :

$$\vec{T} = -\vec{P}$$

Deux vecteurs opposés ont la même valeur ; on remplace $P$ par $m \, g$ :

$$T = P = m \, g$$

**Étape 2, câble moins tendu.** Sur un axe vertical orienté vers le bas, la somme des coordonnées vaut :

$$\sum F_y = P - T' = m \, g - T'$$

**Étape 3, remplacer par les valeurs.** À vitesse constante :

$$T = 40 \times 9{,}81 = 392{,}4 \text{ N}$$

Avec le câble à 300 N :

$$\sum F_y = 392{,}4 - 300 = 92{,}4 \text{ N}$$

**Conclusion.** À vitesse constante, le câble tire avec 392,4 N. À 300 N, la somme vaut 92,4 N : elle n'est pas nulle, donc le vecteur vitesse varie. La force restante est dirigée vers le bas, dans le sens du mouvement : la descente accélère.

:::

```python run
MASS_KG = 40
GRAVITY = 9.81           # N/kg


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
print(f"descente régulière : T = P = {fr(weight)} N")
for tension in (350, 300, 250):
    print(f"câble à {tension} N : il reste {fr(weight - tension)} N vers le bas")
```

![1. Descente régulière : T = P = 392,4 N, flèches de même longueur. 2. Câble à 300 N : il reste 92,4 N vers le bas, la descente accélère](img/ine-graphe-ex1.svg)

**Sur le schéma.**

- **Dessin 1.** La flèche du câble et celle du poids ont la même longueur.
- **Dessin 2.** La flèche du câble est plus courte : la différence, 92,4 N, est la flèche rouge qui reste.
- **Interprétation.** Le sens du mouvement, ici vers le bas, ne dit rien sur les forces ; seul un **changement** de vitesse révèle une force non compensée.

## Exercice 3 — Pousser un chariot vers le bas

**Difficulté : 3/5**

Un opérateur pousse un chariot de 150 kg avec une force de 250 N, inclinée de 20° **sous** l'horizontale. Le chariot avance en ligne droite, à vitesse constante. On note $f$ l'ensemble des frottements qui le freinent.

1. Décomposer la poussée en composantes horizontale et verticale.
2. Calculer la force de frottement.
3. Calculer la réaction du sol.
4. Pourquoi vaut-il mieux tirer un chariot un peu vers le haut que le pousser vers le bas ?

**Solution**

1. Avec la décomposition :

   $$F_x = 250 \times \cos 20° \approx 234{,}9 \text{ N}$$

   La composante verticale vaut :

   $$F_y = 250 \times \sin 20° \approx 85{,}5 \text{ N, vers le bas}$$

2. Sur l'axe horizontal, à vitesse constante, le frottement compense la composante horizontale :

   $$f = F_x \approx 234{,}9 \text{ N}$$

3. Sur l'axe vertical, le sol porte le poids **et** la composante verticale de la poussée :

   $$P = 150 \times 9{,}81 = 1\,471{,}5 \text{ N}$$

   La réaction vaut donc :

   $$R = P + F_y \approx 1\,471{,}5 + 85{,}5 = 1\,557{,}0 \text{ N}$$

4. En poussant vers le bas, on appuie le chariot contre le sol : la réaction augmente, et avec elle les frottements. En tirant vers le haut, on soulage au contraire le sol. Le cours sur le [frottement](frottement-adherence.md), en Terminale, chiffrera cet effet.

::: demonstration

**Données.** $m = 150$ kg ; $g = 9{,}81$ N/kg ; $F = 250$ N ; $\alpha = 20°$ sous l'horizontale ; mouvement rectiligne à vitesse constante.

**On cherche.** Le frottement $f$ et la réaction $R$ du sol.

**Raisonnement.** Démonstration directe : le système est le chariot, dans le référentiel terrestre. Il subit $\vec{P}$, $\vec{R}$, $\vec{f}$ et la poussée $\vec{F}$. On écrit le principe d'inertie sur un axe $x$ horizontal, dans le sens du mouvement, et un axe $y$ vertical, vers le haut.

**Étape 1, coordonnées de la poussée.** Les composantes ont pour valeurs $F_x = F \cos \alpha$ et $F_y = F \sin \alpha$. La poussée est dirigée vers le bas : sur l'axe $y$, orienté vers le haut, sa coordonnée est $-F_y$.

**Étape 2, principe d'inertie sur $x$.** Le frottement est dirigé vers l'arrière :

$$F_x - f = 0$$

On ajoute $f$ aux deux membres, puis on remplace $F_x$ par $F \cos \alpha$ :

$$f = F_x = F \cos \alpha$$

**Étape 3, principe d'inertie sur $y$.** Les coordonnées sur $y$ sont $R$, $-P$ et $-F_y$ ; le frottement, horizontal, n'en a pas :

$$R - P - F_y = 0$$

:::: calcul Réaction du sol
- [3] On isole $R$ : on ajoute $P$ et $F_y$ aux deux membres :

  $$R = P + F_y$$

- [4] On remplace $P$ par $m \, g$ et $F_y$ par $F \sin \alpha$.
- [1] La réaction du sol s'écrit :

  $$R = m \, g + F \sin \alpha$$

::::

**Étape 4, remplacer par les valeurs.** Pour le frottement :

$$f = 250 \times \cos 20° \approx 234{,}9 \text{ N}$$

Pour la réaction :

$$R = 150 \times 9{,}81 + 250 \times \sin 20° \approx 1\,471{,}5 + 85{,}5 = 1\,557{,}0 \text{ N}$$

**Conclusion.** $f \approx 234{,}9$ N et $R \approx 1\,557{,}0$ N : en poussant vers le bas, l'opérateur appuie le chariot sur le sol.

:::

```python run
from math import cos, radians, sin

MASS_KG = 150
GRAVITY = 9.81           # N/kg
PUSH_N = 250


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
print(f"P = {fr(weight)} N")
for angle_deg in (0, 20, 40):
    forward = PUSH_N * cos(radians(angle_deg))
    downward = PUSH_N * sin(radians(angle_deg))
    print(f"{angle_deg}° : f = Fx = {fr(forward)} N, Fy = {fr(downward)} N,",
          f"R = {fr(weight + downward)} N")
```

![Chariot de 150 kg, toutes les flèches à la même échelle : F = 250 N inclinée de 20°, f ≈ 234,9 N, P = 1 471,5 N, R ≈ 1 557,0 N](img/ine-graphe-ex2.svg)

**Sur le schéma.**

- **Échelle.** Toutes les flèches sont à la même échelle.
- **Verticale.** La réaction $R$ est un peu plus longue que le poids $P$ : la différence, ≈ 85,5 N, est la composante verticale de la poussée.
- **Horizontale.** Le frottement $f$, très court à côté du poids, a la même longueur que la composante horizontale de $F$.
- **Interprétation.** Sur chaque axe, les forces forment une paire qui se compense.

## Exercice 4 — Tirer une caisse avec une sangle inclinée

**Difficulté : 3/5**

**Énoncé.** Un cariste tire une caisse de 60 kg sur le sol de l'atelier avec une sangle inclinée de 30° au-dessus de l'horizontale. La sangle exerce une force $F = 200$ N et la caisse avance en ligne droite, à vitesse constante.

1. Faire la liste des forces qui s'exercent sur la caisse.
2. Décomposer $\vec{F}$ en une composante horizontale $F_x$ et une composante verticale $F_y$.
3. Calculer la force de frottement $f$ et la réaction verticale $R$ du sol.

**Solution**

1. **Forces.** Le poids $P$, la réaction verticale $R$ du sol, le frottement $f$ (horizontal, vers l'arrière) et la traction $F$ de la sangle.
2. **Composantes.** $F_x = 200 \cos 30° \approx 173{,}2$ N et $F_y = 200 \sin 30° = 100$ N.
3. **Équilibre.** Horizontalement, $f = F_x \approx 173{,}2$ N. Verticalement, $R + F_y = P$, donc $R = 588{,}6 - 100 = 488{,}6$ N : la sangle soulage le sol d'une partie du poids.

::: demonstration

**Données.** $m = 60$ kg ; $g = 9{,}81$ N/kg ; $F = 200$ N à $\alpha = 30°$ au-dessus de l'horizontale ; vitesse constante en ligne droite.

**On cherche.** $F_x$, $F_y$, $f$ et $R$.

**Raisonnement.** Démonstration directe : d'après le principe d'inertie, les forces se compensent sur chacun des deux axes, horizontal et vertical.

**Étape 1, les formules.** L'angle est mesuré à partir de l'horizontale. On écrit une égalité par axe, puis on isole la force cherchée.

:::: calcul Frottement et réaction sous une traction inclinée
- [3] La force fait un angle $\alpha$ avec l'horizontale, donc $F_x = F \cos \alpha$ et $F_y = F \sin \alpha$.
- [2] À l'horizontale, puis à la verticale, les forces se compensent :

  $$F_x - f = 0 \qquad R + F_y - P = 0$$

- [4] On ajoute $f$ aux deux membres de la première égalité ; dans la seconde, on ajoute $P$ et on retranche $F_y$.
- [1] On obtient le frottement et la réaction :

  $$f = F \cos \alpha \qquad R = P - F \sin \alpha$$

::::

**Étape 2, les composantes.** On remplace par les valeurs :

$$F_x = 200 \times \cos 30° \approx 173{,}2 \text{ N} \qquad F_y = 200 \times \sin 30° = 100 \text{ N}$$

**Étape 3, le frottement et la réaction.** Le frottement a la valeur de la composante horizontale, environ 173,2 N. Le poids vaut $60 \times 9{,}81 = 588{,}6$ N, et la réaction :

$$588{,}6 - 100 = 488{,}6 \text{ N}$$

**Conclusion.** Le frottement vaut environ 173,2 N et le sol ne pousse plus qu'avec 488,6 N.

:::

```python run
from math import cos, sin, radians

MASS_KG = 60
GRAVITY = 9.81           # N/kg
PULL_N = 200
ANGLE_DEG = 30


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


horizontal = PULL_N * cos(radians(ANGLE_DEG))
vertical = PULL_N * sin(radians(ANGLE_DEG))
weight = MASS_KG * GRAVITY
print(f"Fx = {fr(horizontal)} N, Fy = {fr(vertical)} N")
print(f"frottement f = {fr(horizontal)} N")
print(f"réaction R = {fr(weight)} − {fr(vertical)} = {fr(weight - vertical)} N")
```

![Exercice 4 : caisse de 60 kg tirée par une sangle à 30° ; F = 200 N décomposée en Fx ≈ 173,2 N et Fy = 100 N ; frottement f ≈ 173,2 N vers l'arrière ; poids P = 588,6 N ; réaction du sol R = 488,6 N](img/ine-sangle.svg)

**Sur le schéma.**

- **Flèche orange.** La traction de la sangle, inclinée de 30°, avec ses deux composantes en pointillés.
- **Flèche rouge.** Le frottement, aussi long que $F_x$. Ces flèches horizontales ont la même échelle que $F$.
- **Flèches verticales, à droite.** Elles ont leur propre échelle : $R$ et $F_y$ mis bout à bout sont aussi longs que $P$.
- **Interprétation.** Tirer vers le haut allège l'appui sur le sol : la réaction n'est plus égale au poids.

## Exercice 5 — Retenir une pièce sur une rampe

**Difficulté : 4/5**

**Énoncé.** Une pièce de 10 kg est retenue immobile sur une rampe lisse, inclinée d'un angle $\alpha = 25°$, par un câble parallèle à la rampe. On néglige tout frottement.

1. Faire la liste des forces et choisir des axes adaptés.
2. Calculer la tension $T$ du câble et la réaction $R$ de la rampe.
3. Le câble casse au-delà de 50 N. Jusqu'à quel angle peut-on incliner la rampe ?

**Solution**

1. **Forces et axes.** La pièce subit son poids $P$, vertical, la réaction $R$ de la rampe et la tension $T$ du câble. La réaction est perpendiculaire à la rampe, car il n'y a pas de frottement. La tension suit la rampe, vers le haut. On prend un axe le long de la rampe et un axe perpendiculaire.
2. **Valeurs.** $T = P \sin 25° \approx 41{,}5$ N et $R = P \cos 25° \approx 88{,}9$ N, avec $P = 98{,}1$ N.
3. **Angle limite.** Il faut $98{,}1 \times \sin \alpha \leq 50$, soit $\sin \alpha \leq 50 / 98{,}1 \approx 0{,}5097$. La calculatrice (touche Arcsin) donne $\alpha \leq 30{,}6°$, arrondi vers le bas pour ne pas dépasser 50 N.

::: demonstration

**Données.** $m = 10$ kg ; $g = 9{,}81$ N/kg ; $\alpha = 25°$ ; pas de frottement ; câble limité à 50 N.

**On cherche.** $T$ et $R$, puis l'angle maximal.

**Raisonnement.** Démonstration directe : on décompose le poids sur les axes de la rampe, puis on écrit l'équilibre sur chaque axe.

**Étape 1, l'angle du poids.** Le poids est perpendiculaire à l'horizontale, et le second axe est perpendiculaire à la rampe. L'angle entre ces deux perpendiculaires est donc celui de la rampe et de l'horizontale : $\alpha$.

**Étape 2, les formules.** Le poids est l'hypoténuse d'un triangle rectangle. Sa composante perpendiculaire à la rampe est le côté adjacent à $\alpha$, sa composante le long de la rampe est le côté opposé.

:::: calcul Tension et réaction sur une rampe lisse
- [3] Les deux composantes du poids sont :

  $$P_{\text{le long}} = P \sin \alpha \qquad P_{\text{perpendiculaire}} = P \cos \alpha$$

- [4] La pièce est immobile, donc les forces se compensent sur chaque axe. Le long de la rampe, seule la tension s'oppose au poids ; perpendiculairement, seule la réaction s'y oppose.
- [1] On obtient :

  $$T = P \sin \alpha \qquad R = P \cos \alpha$$

::::

**Étape 3, les valeurs à 25°.** Le poids vaut $P = 10 \times 9{,}81 = 98{,}1$ N :

$$T = 98{,}1 \times \sin 25° \approx 41{,}5 \text{ N} \qquad R = 98{,}1 \times \cos 25° \approx 88{,}9 \text{ N}$$

**Étape 4, l'angle limite.** On veut $P \sin \alpha \leq 50$. On divise par $P$, qui est positif :

$$\sin \alpha \leq \frac{50}{98{,}1} \approx 0{,}5097$$

Pour un angle aigu, le sinus augmente avec l'angle. La calculatrice donne l'angle limite, 30,64° : on garde 30,6°.

**Conclusion.** À 25°, le câble tire avec environ 41,5 N et la rampe pousse avec environ 88,9 N. Le câble casserait au-delà d'environ 30,6° d'inclinaison.

:::

```python run
from math import asin, cos, degrees, radians, sin

MASS_KG = 10
GRAVITY = 9.81           # N/kg
ANGLE_DEG = 25
CABLE_LIMIT_N = 50


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
tension = weight * sin(radians(ANGLE_DEG))
reaction = weight * cos(radians(ANGLE_DEG))
max_angle = degrees(asin(CABLE_LIMIT_N / weight))
print(f"P = {fr(weight)} N")
print(f"T = {fr(tension)} N, R = {fr(reaction)} N")
print(f"angle maximal : {fr(max_angle)}°")
```

![Exercice 5 : pièce de 10 kg sur une rampe lisse inclinée de 25° ; poids P = 98,1 N décomposé en 41,5 N le long de la rampe et 88,9 N perpendiculairement ; tension du câble T = 41,5 N ; réaction R = 88,9 N ; le câble casse au-delà de 50 N, soit 30,6°](img/ine-rampe.svg)

**Sur le schéma.**

- **Flèche violette.** Le poids, vertical, et ses deux composantes en pointillés.
- **Flèche orange.** La tension, le long de la rampe, aussi longue que la composante du poids le long de la rampe.
- **Flèche verte.** La réaction, perpendiculaire à la rampe, aussi longue que l'autre composante.
- **Interprétation.** Plus la rampe est raide, plus la part du poids le long de la pente grandit : c'est elle que le câble doit retenir.

## Exercice 6 — La glissière d'alimentation

**Difficulté : 4/5**

Entre une presse et un poste de contrôle, les pièces de 2 kg descendent par une glissière inclinée de 10°. On constate qu'elles glissent **à vitesse constante**.

![Glissière inclinée de 10° entre la presse et le poste de contrôle ; une pièce de 2 kg glisse vers le bas à vitesse constante](img/ine-glissiere.svg)

1. Faire la liste des forces qui s'exercent sur une pièce.
2. Choisir des axes adaptés et décomposer le poids.
3. Calculer la force de frottement et la réaction de la glissière.
4. Quelle part du poids le frottement représente-t-il ?

**Solution**

1. La pièce subit trois forces :

   - le poids $P$, vertical, vers le bas ;
   - la réaction $R$ de la glissière, perpendiculaire à la glissière ;
   - le frottement $f$, le long de la glissière, opposé au glissement, donc vers le haut de la pente.

2. On choisit un axe **le long** de la pente et un axe **perpendiculaire** à la pente : ainsi, seule une force est inclinée, le poids. L'angle entre le poids et la perpendiculaire à la pente vaut 10°, comme l'angle de la pente. On décompose :

   $$P = 2 \times 9{,}81 = 19{,}62 \text{ N}$$

   Le long de la pente :

   $$P_{\text{le long}} = P \sin 10° \approx 19{,}62 \times 0{,}1736 \approx 3{,}41 \text{ N, vers le bas de la pente}$$

   L'autre composante appuie la pièce contre la glissière :

   $$P_{\text{perpendiculaire}} = P \cos 10° \approx 19{,}62 \times 0{,}9848 \approx 19{,}32 \text{ N, contre la glissière}$$

3. La pièce glisse à vitesse constante : les forces se compensent sur chaque axe. Le long de la pente :

   $$f = P \sin 10° \approx 3{,}4 \text{ N, vers le haut de la pente}$$

   Perpendiculairement à la pente :

   $$R = P \cos 10° \approx 19{,}3 \text{ N}$$

4. Le rapport vaut :

   $$\frac{f}{P} = \sin 10° \approx 0{,}17$$

   Le frottement ne vaut que ≈ 17 % du poids. Si la glissière était plus lisse, la pièce accélérerait le long de la pente. Si elle était plus rugueuse, la pièce ralentirait et pourrait s'arrêter en route.

::: demonstration

**Données.** $m = 2$ kg ; $g = 9{,}81$ N/kg ; $\alpha = 10°$ ; vitesse constante.

**On cherche.** Le frottement $f$, la réaction $R$ et le quotient $f / P$.

**Raisonnement.** Démonstration directe : le système est la pièce, dans le référentiel terrestre. Elle subit $\vec{P}$, $\vec{R}$ et $\vec{f}$. On prend un axe $x$ le long de la glissière, vers le bas de la pente, et un axe $y$ perpendiculaire, vers l'extérieur.

**Étape 1, coordonnées des forces.** Le poids est perpendiculaire à l'horizontale et l'axe $y$ à la pente : l'angle entre leurs directions est donc celui de la pente, $\alpha$. La composante de $\vec{P}$ sur $y$ est le côté adjacent, $P \cos \alpha$ ; celle sur $x$ est le côté opposé, $P \sin \alpha$ :

$$\vec{P} \begin{pmatrix} P \sin \alpha \\ -P \cos \alpha \end{pmatrix} \qquad \vec{R} \begin{pmatrix} 0 \\ R \end{pmatrix} \qquad \vec{f} \begin{pmatrix} -f \\ 0 \end{pmatrix}$$

**Étape 2, principe d'inertie.** La pièce avance à vitesse constante :

$$\vec{P} + \vec{R} + \vec{f} = \vec{0}$$

:::: calcul Frottement et réaction le long de la pente
- [3] On additionne les coordonnées sur chaque axe :

  $$\text{sur } x : \; P \sin \alpha + 0 - f = 0 \qquad \text{sur } y : \; -P \cos \alpha + R + 0 = 0$$

- [4] Sur $x$, on ajoute $f$ aux deux membres ; sur $y$, on ajoute $P \cos \alpha$ :

  $$f = P \sin \alpha \qquad R = P \cos \alpha$$

- [1] On remplace $P$ par $m \, g$ :

  $$f = m \, g \sin \alpha \qquad R = m \, g \cos \alpha$$

::::

**Étape 3, quotient.** Le poids $P$ n'est pas nul : on simplifie par $P$.

$$\frac{f}{P} = \frac{P \sin \alpha}{P} = \sin \alpha$$

**Étape 4, remplacer par les valeurs.** Pour les deux forces :

$$f = 2 \times 9{,}81 \times \sin 10° \approx 3{,}41 \text{ N} \qquad R = 2 \times 9{,}81 \times \cos 10° \approx 19{,}32 \text{ N}$$

Pour le quotient :

$$\frac{f}{P} = \sin 10° \approx 0{,}17$$

**Conclusion.** $f \approx 3{,}4$ N et $R \approx 19{,}3$ N ; à vitesse constante, le frottement vaut ≈ 17 % du poids, quelle que soit la masse de la pièce.

:::

```python run
from math import cos, radians, sin

MASS_KG = 2
GRAVITY = 9.81           # N/kg


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
print(f"P = {fr(weight)} N")
for slope_deg in (5, 10, 15):
    friction = weight * sin(radians(slope_deg))
    reaction = weight * cos(radians(slope_deg))
    print(f"{slope_deg}° : f = {fr(friction)} N, R = {fr(reaction)} N,",
          f"f/P = {fr(friction / weight)}")
```

![Les forces sur la pièce dans la glissière : P ≈ 19,6 N vertical, décomposé en ≈ 3,4 N le long de la pente et ≈ 19,3 N perpendiculairement ; f ≈ 3,4 N vers le haut de la pente ; R ≈ 19,3 N perpendiculaire à la glissière](img/ine-graphe-ex3.svg)

**Sur le schéma.**

- **Pointillés violets.** Les composantes du poids : ≈ 3,4 N le long de la pente, ≈ 19,3 N contre la glissière.
- **Flèche rouge.** Le frottement a la même longueur que la petite composante et le sens opposé.
- **Flèche orange.** La réaction a la même longueur que la grande composante.
- **Interprétation.** Avec des axes collés à la pente, l'équilibre se lit en deux paires, comme sur le plan horizontal.

## Exercice 7 — Monter un chariot au quai de chargement (exercice pivot : choisir le treuil)

**Difficulté : 5/5**

**Énoncé.** Un treuil, un tambour qui enroule un câble, monte un chariot de 150 kg au quai de chargement. La rampe est inclinée de 12° et longue de 6 m. Le câble est parallèle à la rampe. Les roues roulent sans frottement notable.

Une chronophotographie prise toutes les 0,5 s donne les positions du chariot le long de la rampe : 0 ; 0,25 ; 0,50 ; 0,75 et 1,00 m. L'atelier dispose de deux treuils : l'un tire au plus 300 N, l'autre 400 N.

![Exercice 7 : chariot de 150 kg tiré par un treuil le long d'une rampe de 6 m inclinée de 12° vers le quai de chargement ; positions relevées toutes les 0,5 s : 0 ; 0,25 ; 0,50 ; 0,75 ; 1,00 m](img/ine-quai.svg)

**Rappel.** [Dans un triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md), le sinus d'un angle aigu est le côté opposé divisé par l'hypoténuse, le cosinus le côté adjacent divisé par l'hypoténuse.

**Rappel.** [Une vitesse constante](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) rend la distance proportionnelle à la durée : $d = v \times t$, donc $t = d / v$.

1. Quel est le mouvement du chariot ? Calculer sa vitesse.
2. Calculer la tension du câble pendant la montée.
3. Quel treuil faut-il choisir ? Quel angle maximal le petit treuil permettrait-il ?
4. Combien de temps dure la montée, si le chariot garde cette vitesse sur les 6 m ?

**Solution**

1. **Mouvement.** Les écarts valent tous 0,25 m en 0,5 s, en ligne droite : mouvement rectiligne uniforme à $v = 0{,}5$ m/s. Les forces se compensent.
2. **Tension.** $P = 1\,471{,}5$ N ; le long de la rampe, la tension compense $P \sin 12° \approx 305{,}9$ N.
3. **Treuil.** 305,9 N dépasse 300 N : il faut le treuil de 400 N. Le petit treuil demande $\sin \alpha \leq 300 / 1\,471{,}5$. La calculatrice (touche Arcsin) donne 11,76° : on arrondit vers le bas, à 11,7°.
4. **Durée.** $t = L / v = 6 / 0{,}5 = 12$ s, avec $L$ la longueur de la rampe.

**Décision : monter le chariot avec le treuil de 400 N, qui garde environ 94 N de réserve ; la montée de 6 m dure 12 s.**

Cette réserve est utile au démarrage : tant que la vitesse augmente, les forces ne se compensent pas, et le câble tire plus fort que 305,9 N.

::: demonstration

**Données.** $m = 150$ kg ; $g = 9{,}81$ N/kg ; $\alpha = 12°$ ; rampe de longueur $L = 6$ m. Le chariot avance en ligne droite de $d = 0{,}25$ m entre deux photos, séparées de $t_1 = 0{,}5$ s. Les treuils tirent au plus 300 N et 400 N.

**On cherche.** La vitesse, la tension, le treuil, l'angle limite et la durée.

**Raisonnement.** Démonstration directe : la chronophotographie montre un mouvement uniforme, donc des forces qui se compensent ; on écrit l'équilibre le long de la rampe.

**Étape 1, les formules.** Le mouvement est rectiligne uniforme, donc les forces se compensent le long de la rampe.

:::: calcul Tension du câble et angle limite
- [3] Le long de la rampe, la composante du poids est $P \sin \alpha$, vers le bas. La tension $T$ est dirigée vers le haut :

  $$T - P \sin \alpha = 0$$

- [2] On ajoute $P \sin \alpha$ aux deux membres et on remplace $P$ par $m \, g$ :

  $$T = m \, g \sin \alpha$$

- [4] Pour un treuil qui tire au plus $T_{\text{max}}$, il faut $m \, g \sin \alpha \leq T_{\text{max}}$. On divise par $m \, g$, qui est positif.
- [1] La tension et la condition sur l'angle sont :

  $$T = m \, g \sin \alpha \qquad \sin \alpha \leq \frac{T_{\text{max}}}{m \, g}$$

::::

La vitesse est constante, donc la distance est proportionnelle à la durée. La vitesse $v$ et la durée $t$ de la montée s'écrivent :

$$v = \frac{d}{t_1} \qquad t = \frac{L}{v}$$

**Étape 2, la vitesse et la durée.** On remplace par les valeurs :

$$v = \frac{0{,}25}{0{,}5} = 0{,}5 \text{ m/s} \qquad t = \frac{6}{0{,}5} = 12 \text{ s}$$

**Étape 3, la tension.** Le poids vaut $150 \times 9{,}81 = 1\,471{,}5$ N :

$$T = 1\,471{,}5 \times \sin 12° \approx 1\,471{,}5 \times 0{,}2079 \approx 305{,}9 \text{ N}$$

**Étape 4, le treuil.** On compare aux deux limites : $300 < 305{,}9 \leq 400$. Pour le petit treuil, il faudrait :

$$\sin \alpha \leq \frac{300}{1\,471{,}5} \approx 0{,}2039$$

Pour un angle aigu, le sinus augmente avec l'angle. La limite est 11,76° : à 11,7° le petit treuil suffit, à 11,8° il ne suffit plus.

**Conclusion.** La montée demande environ 305,9 N : seul le treuil de 400 N convient, et elle dure 12 s.

:::

```python run
from math import asin, degrees, floor, radians, sin

MASS_KG = 150
GRAVITY = 9.81               # N/kg
SLOPE_DEG = 12
RAMP_LENGTH_M = 6
POSITIONS_M = [0, 0.25, 0.50, 0.75, 1.00]
INTERVAL_S = 0.5
WINCHES_N = [300, 400]


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


pairs = zip(POSITIONS_M, POSITIONS_M[1:])
gaps = [round(after - before, 2) for before, after in pairs]
speed = gaps[0] / INTERVAL_S
weight = MASS_KG * GRAVITY
tension = weight * sin(radians(SLOPE_DEG))
print("écarts :", " ; ".join(fr(gap, 2) for gap in gaps), "m")
print(f"vitesse : {fr(speed)} m/s, tension : {fr(tension)} N")
for limit in WINCHES_N:
    if tension <= limit:
        verdict = f"convient, réserve {fr(limit - tension)} N"
    else:
        verdict = "trop faible"
    print(f"treuil de {limit} N : {verdict}")
max_angle = degrees(asin(WINCHES_N[0] / weight))
rounded_down = floor(max_angle * 10) / 10
print(f"angle maximal pour 300 N : {fr(rounded_down)}° (arrondi vers le bas)")
print(f"durée de la montée : {fr(RAMP_LENGTH_M / speed, 0)} s")
```

![Exercice 7 : tension nécessaire selon l'inclinaison de la rampe, T = 1 471,5 × sin α ; à 12°, 305,9 N, au-dessus de la limite 300 N du petit treuil et sous la limite 400 N du grand ; le petit treuil suffirait jusqu'à 11,7°](img/ine-quai-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est la tension nécessaire, $1\,471{,}5 \sin \alpha$, selon l'angle de la rampe.
- **Tirets rouges et verts.** Ce sont les limites des deux treuils, 300 et 400 N.
- **Point orange.** À 12°, la tension vaut 305,9 N, juste au-dessus du petit treuil.
- **Interprétation.** Vers 12°, un dixième de degré de pente en plus coûte environ 2,5 N : l'angle de la rampe décide du treuil.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un chariot roule en ligne droite, sur un sol horizontal, à 1 m/s constants. On le pousse à l'horizontale avec 60 N. Combien valent les frottements qui le freinent ?
2. Léo affirme : « Un parachutiste descend tout droit à vitesse constante. Son poids est donc plus grand que la force de l'air. » Vrai ou faux ? Justifiez par une phrase.
3. Sur une chronophotographie, les écarts successifs d'un objet qui avance en ligne droite sont 8 cm, 6 cm, puis 4 cm. Les forces se compensent-elles ?
4. Une force de 100 N est inclinée de 60° au-dessus de l'horizontale. Calculez la valeur de sa composante horizontale.
5. Cette question vient du cours de 3ème sur le poids. Calculez le poids d'une caisse de 10 kg, avec une intensité de la pesanteur de 9,81 N/kg.

**Solution**

1. **60 N.** Le mouvement est rectiligne uniforme, donc les forces se compensent sur l'horizontale. À revoir : [L'équilibre sur deux axes](#l-equilibre-sur-deux-axes).
2. **Faux : les deux forces ont la même valeur.** À vitesse constante, en ligne droite, les forces se compensent, même si l'objet descend. À revoir : [Le principe d'inertie](#le-principe-d-inertie).
3. **Non.** Les écarts diminuent, donc l'objet ralentit : son vecteur vitesse varie. À revoir : [Voir la vitesse sur une chronophotographie](#voir-la-vitesse-sur-une-chronophotographie).
4. **50 N.** L'angle part de l'horizontale, on prend le cosinus : 100 fois 0,5. À revoir : [Décomposer une force inclinée](#decomposer-une-force-inclinee).
5. **98,1 N.** On multiplie la masse en kilogrammes par 9,81. À revoir : [forces, poids et équilibre](forces-poids-equilibre.md).

## L'essentiel

- Principe d'inertie : dans le référentiel terrestre, les forces se compensent si le système est immobile ou en mouvement rectiligne uniforme, et réciproquement.
  - $\boldsymbol{\sum \vec{F} = \vec{0} \text{ équivaut à } \vec{v} \text{ constant}}$
- Contraposée : si le vecteur vitesse varie (accélération, freinage, virage), les forces ne se compensent pas.
- Méthode : définir le système et le référentiel, faire l'inventaire des forces, choisir deux axes, écrire que les forces se compensent sur chaque axe.
  - $\boldsymbol{\sum F_x = 0}$
  - $\boldsymbol{\sum F_y = 0}$
- Une force inclinée d'un angle $\alpha$ sur l'horizontale se remplace par ses deux composantes.
  - $\boldsymbol{F_x = F \cos \alpha}$
  - $\boldsymbol{F_y = F \sin \alpha}$
- Sur une rampe d'angle $\alpha$, on prend un axe le long de la pente et un axe perpendiculaire. Les composantes du poids sont alors :
  - $\boldsymbol{P_{\text{le long}} = P \sin \alpha}$
  - $\boldsymbol{P_{\text{perpendiculaire}} = P \cos \alpha}$
- Image mentale : un palet sur une glace parfaite. Une fois lancé, il file tout droit, à la même vitesse, sans que rien ne le pousse.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si les forces se compensent | mouvement en ligne droite à vitesse constante, ou immobilité | Ce que la notion représente |
| Décomposer une force inclinée | $F_x = F\cos\alpha$, $F_y = F\sin\alpha$ | Les formules |
| Trouver un frottement à vitesse constante, sur sol horizontal | il compense la composante horizontale de la poussée : $f = F_x$ | Exemple travaillé |
| Lire une chronophotographie | écarts égaux en ligne droite : $v = d / t$, avec $d$ l'écart et $t$ la durée entre deux photos | Exercice 1 |
| Prévoir l'effet d'une force non compensée | la vitesse change dans le sens de la force qui reste | Exercice 2 |
| Calculer la réaction sous une poussée inclinée vers le bas | $R = P + F_y$ | Exercice 3 |
| Calculer la réaction sous une traction inclinée vers le haut | $R = P - F_y$, $f = F_x$ | Exercice 4 |
| Trouver la tension d'un câble sur une rampe lisse | $T = P \sin\alpha$, $R = P \cos\alpha$, avec $\alpha$ l'angle de la rampe | Exercice 5 |
| Étudier un plan incliné | axes le long et perpendiculaire à la pente | Exercice 6 |
| Choisir un treuil pour une rampe | $T = P \sin\alpha$ comparée à la limite du treuil | Exercice 7 |

# Ressources et liens

## Sources du cours

- [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf) : preuve « Une vitesse qui varie révèle des forces qui ne se compensent pas ».
- [Préparation au concours de professeur (CAPES), *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf) : preuve « Les composantes d'une force inclinée ».
- [Massachusetts Institute of Technology, *Static Equilibrium Force and Moment*, en anglais](https://web.mit.edu/1.105/emech2_04.pdf) : preuve « Une égalité par axe » ; la page 24 traite aussi l'équilibre sur un plan incliné.

## Vidéos et liens

- [Vidéo — Eric Menonville : Le principe d'inertie, Seconde](https://www.youtube.com/watch?v=PZxrgPvxznQ)
- [Vidéo — Florence Raffin : Comprendre le principe d'inertie, Seconde](https://www.youtube.com/watch?v=SyoGPE3ZnnA)
- [Vidéos : le principe d'inertie en Seconde (YouTube)](https://www.youtube.com/results?search_query=principe+d%27inertie+seconde+physique)
- [Vidéos : faire le bilan des forces, schéma des forces (YouTube)](https://www.youtube.com/results?search_query=bilan+des+forces+seconde)
- [Vidéos : décomposer une force sur deux axes (YouTube)](https://www.youtube.com/results?search_query=d%C3%A9composer+une+force+cos+sin+projection)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
