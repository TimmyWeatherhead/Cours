---
id: Timmy-PHY-MVT-MVIT-001
titre: Vitesse instantanée et vecteur vitesse
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, vecteur vitesse, vitesse instantanée, chronophotographie, variation de vitesse, mouvement circulaire]
metiers: [Automatisme, Programmation machine-outil]
ordre: 2
resume: Un compteur donne la vitesse à un instant précis. On la trouve en calculant une vitesse moyenne sur une durée de plus en plus courte. Une flèche, le vecteur vitesse, montre aussi la direction et le sens du mouvement ; quand elle change, les forces ne se compensent pas.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [mouvements et vitesse moyenne](mouvements-vitesse-moyenne.md) (3ème) · outil mathématique : [repères et vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md), [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md) (en Première) · **Sert à** : [mouvement uniformément accéléré et chute libre](mrua-chute-libre.md) (1ère), [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md) (même classe)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions » : décrire un mouvement, vecteur vitesse d'un point, mouvement rectiligne

**À la fin de ce cours, vous saurez :**

- construire un vecteur vitesse à partir de deux positions (exercices 1 et 3) ;
- calculer une vitesse moyenne et estimer une vitesse instantanée (exercices 2 et 4) ;
- lire une vitesse sur la courbe de la position (exercices 2, 4 et 6) ;
- construire la variation du vecteur vitesse et en tirer une conclusion sur les forces (exercices 3 et 5) ;
- trouver l'instant où un objet s'arrête, ou passe sous une vitesse donnée (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

En voiture, vous parcourez 60 km en une heure. Pourtant, le compteur n'a pas affiché 60 km/h pendant tout le trajet : il est descendu à 0 au feu rouge, puis monté à 90 sur la route. Ce cours explique ce que montre ce compteur, et comment le calculer.

## Système, référentiel, point matériel

<!-- zone-niveau systeme-referentiel : 3ème → Seconde -->
::: niveau 3ème
Pour décrire un mouvement, on précise d'abord deux choses :

- le **système** : l'objet dont on étudie le mouvement, par exemple un chariot d'atelier ;
- le **référentiel** : l'objet par rapport auquel on décrit ce mouvement, ici le sol de l'atelier.

Le mouvement dépend de ce choix. Par rapport au sol, le chariot avance. Par rapport à la pièce posée sur lui, il est immobile.

Pour simplifier, on suit un seul point du chariot, par exemple une marque peinte sur son flanc. Cette façon de faire, « modéliser le système par un point », n'est pas au programme de 3e : vous la verrez en Seconde.

On repère ce point par sa distance au départ, le long du rail. Le chariot de l'exemple travaillé est à 0,2 m au bout de 1 s, et à 0,8 m au bout de 2 s. En Seconde, cette position s'appellera l'**abscisse** $x$.
:::

::: niveau Seconde
En Seconde, on précise les mots employés en 3ème. Le **système** est l'objet dont on étudie le mouvement. Quand sa taille et sa rotation n'importent pas, on le **modélise par un point** auquel on attribue toute sa masse : c'est un **point matériel**.

Le **référentiel** est l'objet de référence par rapport auquel on décrit le mouvement. À l'atelier, c'est le **référentiel terrestre**, lié au sol.

La position du point est repérée par ses coordonnées dans un repère lié au référentiel, par exemple l'abscisse $x$ le long d'un rail.
:::

::: facile
Le **système** est l'objet étudié.
Souvent, on le remplace par un point.
Le **référentiel** est l'objet de référence, souvent le sol.
On repère la position du point avec des nombres : ses coordonnées.
:::

## Le vecteur vitesse

<!-- zone-niveau vecteur-vitesse : 3ème → Seconde -->
::: niveau 3ème
La vitesse ne se réduit pas à un nombre. Au collège, on la décrit par trois informations :

- sa **direction** : la droite que suit l'objet à cet instant ; sur une trajectoire courbe, c'est la droite qui touche juste la trajectoire en ce point ;
- son **sens** : vers où l'objet va sur cette droite ;
- sa **valeur** : la distance parcourue en une seconde, en m/s.

Exemple (exercice 3) : une marque est collée au bord d'un plateau tournant de rayon 0,2 m. Entre deux photos séparées de 0,1 s, elle se déplace d'environ 0,104 m. Sa vitesse vaut donc environ $0{,}104 \div 0{,}1 = 1{,}04$ m/s.

Cette valeur reste la même pendant tout le tour. Pourtant la vitesse change : sa direction tourne de 30° toutes les 0,1 s.

On montre ces trois informations avec une flèche, comme pour une force. Elle part du point, suit le mouvement, et sa longueur donne la valeur. En Seconde, cette flèche s'appellera le **vecteur vitesse** $\vec{v}$ ; il n'est pas au programme de 3e.
:::

::: niveau Seconde
La vitesse ne se réduit pas à un nombre : il faut aussi savoir **dans quelle direction** et **dans quel sens** le système se déplace. On la représente donc par un **vecteur vitesse** $\vec{v}$, qui a pour :

- **direction** la tangente à la trajectoire au point considéré, c'est-à-dire la droite qui touche juste la trajectoire en ce point ;
- **sens** celui du mouvement ;
- **valeur** la vitesse $v$, en m/s.
:::

Une **chronophotographie** superpose des photos prises à intervalles de temps égaux, de durée $\Delta t$ (« delta t »). On y lit les positions successives $M_1, M_2, M_3, \dots$ Au point $M_i$, on obtient une **valeur approchée** du vecteur vitesse avec le déplacement vers le point suivant :

$$\vec{v}_i \approx \frac{\overrightarrow{M_i M_{i+1}}}{\Delta t}$$

Sur une trajectoire courbe, ce déplacement coupe un peu le virage : il n'est pas exactement tangent. Plus $\Delta t$ est court, plus il se rapproche de la tangente.

![Chronophotographie d'un chariot qui accélère en ligne droite : vecteurs vitesse portés par la trajectoire, de plus en plus longs ; entre 1,5 s et 2,5 s, le vecteur variation de vitesse Δv vaut 0,4 m/s vers l'avant](img/vit-vecteurs.svg)

**Sur le dessin.** C'est le chariot de l'exemple travaillé, $x(t) = 0{,}2\,t^2$, photographié toutes les 0,5 s ($M_1$ à 0,5 s, $M_3$ à 1,5 s). Les flèches bleues donnent ses vitesses instantanées : 0,6 m/s en $M_3$, 1 m/s en $M_5$, 1,4 m/s en $M_7$.

La formule approchée donne un peu plus. En $M_3$, $M_3M_4 = 0{,}8 - 0{,}45 = 0{,}35$ m, donc :

$$v_3 \approx \frac{M_3M_4}{\Delta t} = \frac{0{,}35}{0{,}5} = 0{,}7 \text{ m/s}$$

Comme le chariot accélère, la vitesse moyenne jusqu'au point suivant dépasse la vitesse au point de départ. L'écart diminue quand $\Delta t$ diminue.

::: facile
La vitesse est une flèche : le **vecteur vitesse**.
Elle touche la trajectoire.
Elle montre le sens du mouvement.
Sa longueur donne la vitesse en m/s.
:::

## De la vitesse moyenne à la vitesse instantanée

<!-- zone-niveau vitesse-instantanee : 3ème → Seconde -->
::: niveau 3ème
En 3e, la vitesse moyenne est la distance parcourue, en mètres, divisée par la durée, en secondes. Le chariot de l'exemple travaillé est à 0,2 m du départ à 1 s, et à 0,8 m à 2 s. Il parcourt $0{,}8 - 0{,}2 = 0{,}6$ m en 1 s : sa vitesse moyenne vaut 0,6 m/s.

Mais le chariot accélère : cette moyenne mélange le début de la seconde, plus lent, et la fin, plus rapide. Pour connaître sa vitesse **à l'instant** 2 s, on refait le calcul sur des durées de plus en plus courtes :

- entre 1,9 s et 2 s, il parcourt $0{,}8 - 0{,}722 = 0{,}078$ m en 0,1 s, soit $0{,}078 \div 0{,}1 = 0{,}78$ m/s ;
- entre 1,99 s et 2 s, il parcourt 0,00798 m en 0,01 s, soit $0{,}00798 \div 0{,}01 = 0{,}798$ m/s.

Les résultats se rapprochent de 0,80 m/s : c'est la **vitesse instantanée** du chariot à 2 s, celle d'un compteur. Cette notion n'est pas au programme de 3e : vous l'étudierez en Seconde.

Sur le graphique de la distance en fonction du temps, on relie les points de la courbe à 1 s et à 2 s. Le segment monte de 0,6 m par seconde : c'est la vitesse moyenne. Plus le segment est raide, plus elle est grande.

Quand les deux instants se rapprochent, le segment finit par se confondre avec la droite qui touche la courbe à 2 s. Cette droite monte de 0,80 m par seconde. En Seconde, le segment s'appellera une **corde**, et la droite, la **tangente**.
:::

::: niveau Seconde
La vitesse moyenne entre deux instants mélange tout ce qui s'est passé entre eux. Pour connaître la vitesse **à un instant précis**, on calcule la vitesse moyenne sur une durée $\Delta t$ de plus en plus courte autour de cet instant. Les valeurs obtenues se stabilisent : leur limite est la **vitesse instantanée**, celle qu'indiquerait un compteur.

Sur la courbe de la position $x$ en fonction du temps, une **corde** est un segment qui relie deux points. Sa pente est la vitesse moyenne entre les deux instants. Quand ils se rapprochent, la corde tend vers la **tangente** à la courbe, et sa pente vers la vitesse instantanée.
:::

::: facile
On veut la vitesse à 1 instant précis.
On mesure sur des durées de plus en plus courtes.
On obtient la **vitesse instantanée**.
C'est la vitesse d'un compteur.
:::

**Repère de programme.** En Seconde, on approche la vitesse instantanée par la vitesse moyenne entre deux instants voisins. Les mots « limite » et « tangente » y gardent un sens intuitif. Leur définition mathématique, avec le nombre dérivé, vient en Première.

**Attention aux deux tangentes.** La direction de $\vec{v}$ est la tangente à la **trajectoire**, le chemin suivi par l'objet. La valeur de la vitesse se lit sur la tangente à la **courbe** de $x(t)$, qui est un graphique, pas un chemin.

## La variation du vecteur vitesse

<!-- zone-niveau variation-vitesse : 3ème → Seconde -->
::: niveau 3ème
Une action sur un objet se représente par une **force**, avec une direction, un sens et une valeur en newtons (N). Quand les forces se compensent, la vitesse ne change pas : ni sa valeur, ni sa direction, ni son sens.

Donc, dès que la vitesse change, **en valeur ou en direction**, les forces ne se compensent pas. Cette règle n'est pas au programme de 3e : elle s'appellera en Seconde le [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md).

Deux exemples du cours :

- **Le chariot.** Il roule à 0,6 m/s à 1,5 s et à 1,0 m/s à 2,5 s. Sa vitesse a augmenté de $1{,}0 - 0{,}6 = 0{,}4$ m/s vers l'avant : les forces ne se compensent pas.
- **La marque du plateau tournant.** Sa vitesse garde la même valeur, mais sa direction tourne. Les forces ne se compensent pas non plus : le plateau la retient sur son cercle.

En Seconde, ce changement sera représenté par une flèche, le **vecteur variation de vitesse** $\Delta\vec{v}$. En Première, on le reliera aux forces et à la masse.
:::

::: niveau Seconde
D'après le [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md), si les forces qui s'exercent sur un système se compensent, son vecteur vitesse ne varie pas. Donc, dès que le vecteur vitesse change, **en valeur ou en direction**, les forces ne se compensent pas.

On mesure ce changement par le **vecteur variation de vitesse** $\Delta\vec{v} = \vec{v}_{i+1} - \vec{v}_i$.
:::

```mermaid
flowchart TB
    P["Positions à<br/>intervalles égaux"] --> V["Vecteurs vitesse<br/>approchés"]
    V --> D["Variation Δv<br/>du vecteur vitesse"]
    D --> N["Δv nul : forces<br/>qui se compensent"]
    D --> O["Δv non nul : forces<br/>non compensées"]
```

> **À retenir** : le vecteur vitesse est tangent à la trajectoire et orienté dans le sens du mouvement. La vitesse instantanée est la limite de la vitesse moyenne quand la durée tend vers zéro. Un vecteur vitesse qui varie, en valeur ou en direction, signale des forces qui ne se compensent pas.

::: facile
Les forces se compensent : la vitesse reste la même.
Les forces ne se compensent pas : la vitesse change.
La vitesse peut changer de valeur ou de direction.
:::

# Les formules

## Vitesse moyenne entre deux instants

Pour un mouvement rectiligne repéré par l'abscisse $x$ :

$$v_{\text{moy}} = \frac{x(t_2) - x(t_1)}{t_2 - t_1} = \frac{\Delta x}{\Delta t}$$

- $x(t_1)$ et $x(t_2)$ sont les positions aux deux instants, en mètres ;
- $\Delta t = t_2 - t_1$ est la durée, en secondes ;
- $v_{\text{moy}}$ est la vitesse moyenne, en m/s.

Par exemple, un tapis passe de 2 m à 5 m entre 4 s et 10 s : $v_{\text{moy}} = 3 / 6 = 0{,}5$ m/s.

Cette formule suppose que l'objet avance toujours dans le sens de l'axe. S'il recule, $\Delta x$ est négatif : le signe indique le sens du mouvement. S'il fait un aller-retour, $\Delta x$ n'est plus la distance parcourue.

**Ce que cela représente.**

- **Données.** Le chariot de l'exemple travaillé : $x(1) = 0{,}2$ m et $x(2) = 0{,}8$ m.
- **Méthode.** On calcule $v_{\text{moy}} = \Delta x / \Delta t$, la pente de la corde entre 1 s et 2 s.
- **Résultat.** $v_{\text{moy}} = (0{,}8 - 0{,}2) / 1 = 0{,}6$ m/s.
- **Interprétation.** Un chariot qui roulerait à 0,6 m/s sans varier ferait le même chemin dans le même temps.

::: demonstration La vitesse moyenne est la pente de la corde

**Données.** La courbe de la position $x$ en fonction du temps. Deux de ses points, $A$ à l'instant $t_1$ et $B$ à l'instant $t_2$, avec $t_1 < t_2$.

**On cherche.** Le lien entre la pente de la corde $[AB]$ et la vitesse moyenne.

**Raisonnement.** Démonstration directe : on écrit les coordonnées des deux points, puis la pente de la droite qui les relie.

**Étape 1, les coordonnées.** L'axe horizontal porte le temps, l'axe vertical porte la position. On lit donc $A(t_1 \,;\, x(t_1))$ et $B(t_2 \,;\, x(t_2))$.

**Étape 2, la pente.** La pente d'une droite, son coefficient directeur, est la hauteur gagnée divisée par l'avancée horizontale.

:::: calcul La pente de la corde
- [3] On soustrait les ordonnées, puis les abscisses, des deux points :

  $$\text{pente de } (AB) = \frac{x(t_2) - x(t_1)}{t_2 - t_1}$$

- [4] Le numérateur est le déplacement $\Delta x$. Le dénominateur est la durée $\Delta t$.
- [1] Leur quotient est la vitesse moyenne :

  $$\text{pente de } (AB) = \frac{\Delta x}{\Delta t} = v_{\text{moy}}$$

::::

**Conclusion.** La pente de la corde est la vitesse moyenne entre $t_1$ et $t_2$, en m/s si $x$ est en mètres et $t$ en secondes.

**Source.** [T. Pardoen, *LEPL1201, cours 1 : Cinématique*, université catholique de Louvain, 2024-2025, diapositives 29 et 32](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours1-cinematique.pdf)

:::

## Vitesse instantanée

On l'approche par la vitesse moyenne sur une durée $\Delta t$ très courte :

$$v(t) \approx \frac{x(t + \Delta t) - x(t)}{\Delta t}$$

- $x(t)$ est la position à l'instant étudié, en mètres ;
- $x(t + \Delta t)$ est la position juste après ;
- $v(t)$ est la vitesse instantanée, en m/s.

L'approximation est d'autant meilleure que $\Delta t$ est petit. On peut aussi finir l'intervalle à l'instant $t$, ou le **centrer** sur $t$ : on prend alors un instant juste avant et un instant juste après. En Première, les mathématiques donneront à cette limite le nom de **nombre dérivé**.

**Ce que cela représente.**

- **Données.** Un chariot dont la position vaut $x(t) = 0{,}2\,t^2$, en mètres.
- **Méthode.** Pente de la corde : $v_{\text{moy}} = \Delta x / \Delta t$, sur des intervalles de plus en plus courts autour de 2 s.
- **Résultat.** Entre 1 s et 2 s, $v_{\text{moy}} = 0{,}6$ m/s. Entre 1,9 s et 2,1 s, $v_{\text{moy}} = (0{,}882 - 0{,}722) / 0{,}2 = 0{,}80$ m/s.
- **Interprétation.** Sur l'intervalle court, la corde a la même pente que la tangente : 0,80 m/s est la vitesse instantanée à 2 s.

![Courbe x(t) = 0,2 t² : corde entre 1 s et 2 s de pente 0,6 m/s ; tangente en 2 s de pente 0,8 m/s ; avec Δt = 0,2 s, la vitesse moyenne vaut déjà 0,80 m/s](img/vit-corde.svg)

::: demonstration Vers quelle valeur se rapproche la vitesse moyenne

**Données.** Une position de la forme $x(t) = k\,t^2$, où $k$ est un nombre positif fixé, en m/s². C'est le cas du chariot. Une durée $\Delta t$ non nulle.

**On cherche.** La valeur dont se rapproche la vitesse moyenne entre $t$ et $t + \Delta t$ quand $\Delta t$ devient très petit.

**Raisonnement.** Démonstration directe : on calcule la vitesse moyenne avec les lettres, on simplifie, puis on regarde ce qui reste.

:::: calcul La vitesse moyenne entre deux instants voisins
- [3] On remplace la position par son expression :

  $$v_{\text{moy}} = \frac{k\,(t + \Delta t)^2 - k\,t^2}{\Delta t}$$

- [4] On développe le carré avec l'identité remarquable $(a + b)^2 = a^2 + 2ab + b^2$ :

  $$v_{\text{moy}} = \frac{k\,t^2 + 2\,k\,t\,\Delta t + k\,(\Delta t)^2 - k\,t^2}{\Delta t}$$

- [4] Les termes $k\,t^2$ s'annulent, et on met $\Delta t$ en facteur :

  $$v_{\text{moy}} = \frac{\Delta t \times (2\,k\,t + k\,\Delta t)}{\Delta t}$$

- [1] La durée n'est pas nulle, on simplifie :

  $$v_{\text{moy}} = 2\,k\,t + k\,\Delta t$$

::::

**Étape finale, raccourcir la durée.** Quand $\Delta t$ se rapproche de 0, le terme $k\,\Delta t$ aussi. Il ne reste que $2\,k\,t$.

**Conclusion.** La vitesse instantanée vaut $v(t) = 2\,k\,t$, en m/s. Pour le chariot, $k = 0{,}2$ m/s² : à 2 s, $v = 2 \times 0{,}2 \times 2 = 0{,}8$ m/s.

**Source.** [T. Pardoen, *LEPL1201, cours 1 : Cinématique*, université catholique de Louvain, 2024-2025, diapositive 33](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours1-cinematique.pdf) pour la définition. [Arnaud Bodin, Niels Borne et Laura Desideri, *Dérivée d'une fonction*, Exo7, partie « Tangente »](https://exo7.emath.fr/cours/ch_derivee.pdf) pour le passage de la corde à la tangente.

:::

## Vecteur vitesse et vecteur variation de vitesse

$$\vec{v}_i \approx \frac{\overrightarrow{M_i M_{i+1}}}{\Delta t} \qquad \Delta\vec{v} = \vec{v}_{i+1} - \vec{v}_i$$

- $M_i$ et $M_{i+1}$ sont deux positions successives du point ;
- $\Delta t$ est la durée qui les sépare, en secondes ;
- $\Delta\vec{v}$ est le vecteur variation de vitesse ; sa valeur, sa longueur à l'échelle, se note $\lVert\Delta\vec{v}\rVert$, en m/s.

Par exemple, deux positions distantes de 0,06 m en 0,1 s donnent une vitesse de valeur $0{,}06 / 0{,}1 = 0{,}6$ m/s.

**Ce que cela représente.**

- **Données.** Trois positions successives $M_i$, $M_{i+1}$ et $M_{i+2}$, séparées par la même durée $\Delta t$.
- **Méthode.** On calcule $\vec{v}_i \approx \overrightarrow{M_i M_{i+1}} / \Delta t$, puis $\vec{v}_{i+1}$ de la même façon. On les trace à partir d'un même point : $\Delta\vec{v}$ va de la pointe de $\vec{v}_i$ à celle de $\vec{v}_{i+1}$.
- **Résultat.** $\vec{v}_i$ a la direction et le sens du déplacement, et pour valeur $v_i = M_i M_{i+1} / \Delta t$.
- **Interprétation.** Si $\Delta\vec{v}$ n'est pas nul, le mouvement n'est pas rectiligne uniforme.

::: demonstration Ce que dit le vecteur vitesse approché

**Données.** Trois positions successives $M_i$, $M_{i+1}$ et $M_{i+2}$, relevées à intervalles de temps égaux $\Delta t$.

**On cherche.** La direction, le sens et la valeur de $\vec{v}_i$, puis ce que signifie $\Delta\vec{v} = \vec{0}$.

**Raisonnement.** Démonstration directe : on utilise le produit d'un vecteur par un nombre, puis l'égalité de deux vecteurs.

**Étape 1, le vecteur vitesse.** Diviser par $\Delta t$, c'est multiplier par le nombre positif $1 / \Delta t$. Ce produit garde la direction et le sens, et multiplie la longueur :

$$v_i = \frac{M_i M_{i+1}}{\Delta t}$$

**Étape 2, une variation nulle.** Si $\Delta\vec{v} = \vec{0}$, alors $\vec{v}_{i+1} = \vec{v}_i$. On multiplie les deux vecteurs par $\Delta t$ :

$$\overrightarrow{M_{i+1} M_{i+2}} = \overrightarrow{M_i M_{i+1}}$$

**Étape 3, lire cette égalité.** Deux vecteurs égaux ont même direction, même sens et même longueur. Les trois points sont donc alignés, et les deux écarts sont égaux.

**Conclusion.** Sur la chronophotographie, $\Delta\vec{v} = \vec{0}$ se voit à des points alignés et régulièrement espacés : le mouvement est rectiligne uniforme. Sinon, $\lVert\Delta\vec{v}\rVert$ n'est pas nulle, en m/s.

**Source.** [T. Pardoen, *LEPL1201, cours 1 : Cinématique*, université catholique de Louvain, 2024-2025, diapositives 43, 45 et 47](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours1-cinematique.pdf) pour le vecteur vitesse et pour le changement de direction.

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $x(t)$ | abscisse du système à l'instant $t$, en m | position d'un chariot sur son rail |
| $\Delta t$ | durée entre deux relevés, en s | 0,1 s entre deux images d'une caméra |
| $\Delta x$ | déplacement pendant cette durée, en m | 0,6 m entre deux relevés |
| $v_{\text{moy}}$ | vitesse moyenne sur un intervalle, en m/s | pente d'une corde de la courbe $x(t)$ |
| $v(t)$ | vitesse instantanée, en m/s | pente de la tangente à la courbe $x(t)$ |
| $\vec{v}$ | vecteur vitesse, tangent à la trajectoire | point du bord d'un plateau tournant |
| $\Delta\vec{v}$ | variation du vecteur vitesse | démarrage, freinage, virage |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Vitesse moyenne<br/>(3ème)"] --> I["Vitesse instantanée,<br/>vecteur vitesse (2nde)"]
    F["Principe d'inertie<br/>(2nde)"] --> I
    I --> A["Mouvement accéléré,<br/>chute libre (1ère)"]
    D["Dérivée<br/>(maths, 1ère)"] --> A
    A --> C["Cinématique<br/>(BUT)"]
    click M href "mouvements-vitesse-moyenne.md"
    click F href "../fil-1-forces-equilibre/principe-inertie-forces.md"
    click A href "mrua-chute-libre.md"
    click D href "../../mathematiques/fil-1-linearite/derivation-vitesse.md"
    click C href "cinematique-point-solide.md"
```

En 3ème, la [vitesse moyenne](mouvements-vitesse-moyenne.md) résumait tout le trajet par un seul nombre. Ici, la vitesse devient une grandeur **instantanée** et **vectorielle**, et sa variation se relie aux forces par le [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md).

En Première, la limite de la vitesse moyenne prendra le nom de [dérivée](../../mathematiques/fil-1-linearite/derivation-vitesse.md). La variation du vecteur vitesse sera reliée aux forces et à la masse par une forme approchée de la [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md).

Le [mouvement uniformément accéléré](mrua-chute-libre.md) prolonge cette étude. Le **vecteur accélération**, lui, ne sera défini qu'en Terminale.

# Exemple travaillé

**Un chariot démarre sur son rail.** Un capteur mesure sa position : $x(t) = 0{,}2\,t^2$, avec $x$ en mètres et $t$ en secondes. À 2 s, il passe devant un poste de travail. Le cahier des charges limite sa vitesse à 1 m/s à cet endroit.

On calcule sa vitesse moyenne entre 1 s et 2 s, puis sa vitesse instantanée à 2 s, et on la compare à la limite.

**Étape 1, calculer les positions.**

$$x(1) = 0{,}2 \times 1^2 = 0{,}2 \text{ m} \qquad x(2) = 0{,}2 \times 2^2 = 0{,}8 \text{ m}$$

**Étape 2, calculer la vitesse moyenne entre 1 s et 2 s.**

$$v_{\text{moy}} = \frac{x(2) - x(1)}{2 - 1} = \frac{0{,}8 - 0{,}2}{2 - 1} = 0{,}6 \text{ m/s}$$

**Étape 3, approcher la vitesse instantanée à 2 s.** On calcule la vitesse moyenne sur $[2 - \Delta t \,;\, 2]$ pour des durées de plus en plus courtes. Pour $\Delta t = 0{,}1$ s, $x(1{,}9) = 0{,}2 \times 3{,}61 = 0{,}722$ m :

$$v \approx \frac{x(2) - x(1{,}9)}{0{,}1} = \frac{0{,}8 - 0{,}722}{0{,}1} = 0{,}78 \text{ m/s}$$

Avec $\Delta t = 0{,}01$ s, on trouve 0,798 m/s. Les valeurs se rapprochent de **0,80 m/s**.

**Étape 4, conclure.** La vitesse instantanée à 2 s vaut 0,80 m/s, inférieure à 1 m/s : le chariot respecte la limite devant le poste. La vitesse moyenne, 0,6 m/s, aurait sous-estimé la vitesse atteinte, parce que le chariot accélère.

![Courbe x(t) = 0,2 t² : corde de 1 s à 2 s (0,6 m/s) et tangente en 2 s (0,8 m/s) ; tableau des vitesses moyennes sur [2 − Δt ; 2] : 0,600 ; 0,700 ; 0,780 ; 0,798 m/s](img/vit-graphe-ex.svg)

**Sur le graphe.**

- **Corde orange.** De 1 s à 2 s, elle est moins pentue que la tangente bleue en 2 s : la courbe se redresse.
- **Tableau.** Les vitesses moyennes, calculées sur des intervalles de plus en plus courts, se rapprochent de 0,80 m/s, la pente de la tangente.
- **Dernière ligne.** Un intervalle centré sur 2 s donne directement 0,80 m/s : ce qui manque avant 2 s est compensé par ce qui dépasse après.
- **Interprétation.** Le chariot va de plus en plus vite : sa vitesse à la fin de la seconde dépasse sa vitesse moyenne.

# Pièges classiques

> **Piège classique** : prendre la vitesse moyenne pour la vitesse atteinte. **Copie fautive :** « 0,6 m en 1 s, donc à 2 s il roule à 0,6 m/s ». **Diagnostic :** le chariot accélère, il va plus vite à la fin qu'en moyenne. **Correction :** on calcule sur une durée très courte autour de 2 s : 0,8 m/s.

> **Piège n°2** : lire une position au lieu d'une vitesse. **Copie fautive :** « à 1 s, la courbe est à 0,2, donc le chariot va à 0,2 m/s ». **Diagnostic :** la hauteur du point est une position, 0,2 m. **Correction :** la vitesse est la **pente** de la tangente, ici 0,4 m/s.

> **Piège n°3** : croire qu'une vitesse de valeur constante suffit pour que les forces se compensent. **Copie fautive :** « le plateau tourne régulièrement, donc $\Delta\vec{v} = \vec{0}$ ». **Diagnostic :** la direction de la vitesse change. **Correction :** $\Delta\vec{v}$ n'est pas nul, et les forces ne se compensent pas (exercice 3).

> **Piège n°4** : soustraire les valeurs au lieu des vecteurs. **Copie fautive :** « 1 m/s avant le virage, 1 m/s après, donc $\Delta\vec{v} = \vec{0}$ ». **Diagnostic :** les deux flèches n'ont pas la même direction. **Correction :** on soustrait les coordonnées et on trouve environ 1,41 m/s (exercice 5).

> **Piège n°5** : oublier de convertir les centimètres. **Copie fautive :** « 3 cm en 0,05 s, donc $v = 3 / 0{,}05 = 60$ m/s ». **Diagnostic :** 60 est en cm/s ; 60 m/s feraient 216 km/h. **Correction :** 3 cm valent 0,03 m, donc $v = 0{,}03 / 0{,}05 = 0{,}6$ m/s.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Construire un vecteur vitesse

**Difficulté : 1/5**

**Énoncé.** Une caméra filme le coulisseau d'un vérin, la pièce qui glisse, pendant qu'il avance en ligne droite vers la droite. Deux positions successives $M_1$ et $M_2$, séparées de 0,05 s, sont distantes de 3 cm.

1. Calculer la valeur approchée $v_1$ de la vitesse du coulisseau en $M_1$, en m/s.
2. Avec l'échelle 1 cm pour 0,2 m/s, quelle longueur donner au vecteur $\vec{v}_1$ ?
3. Donner la direction et le sens de $\vec{v}_1$.

**Solution**

1. **Valeur.** 3 cm valent 0,03 m, donc $v_1 = M_1M_2 / \Delta t = 0{,}03 / 0{,}05 = 0{,}6$ m/s.
2. **Longueur.** Un centimètre représente 0,2 m/s, donc la flèche mesure $0{,}6 / 0{,}2 = 3$ cm.
3. **Direction et sens.** La direction est celle de la droite $(M_1M_2)$. Le sens va de $M_1$ vers $M_2$, donc vers la droite.

::: demonstration

**Données.** $M_1M_2 = 3$ cm $= 0{,}03$ m ; $\Delta t = 0{,}05$ s ; échelle 1 cm pour 0,2 m/s.

**On cherche.** La valeur, la longueur et l'orientation de $\vec{v}_1$.

**Raisonnement.** Démonstration directe : on approche $\vec{v}_1$ par $\overrightarrow{M_1M_2} / \Delta t$.

**Étape 1, la valeur.**

$$v_1 = \frac{M_1M_2}{\Delta t} = \frac{0{,}03}{0{,}05} = 0{,}6 \text{ m/s}$$

**Étape 2, la longueur.** Chaque centimètre représente 0,2 m/s, donc $0{,}6 / 0{,}2 = 3$ cm.

**Étape 3, l'orientation.** $\vec{v}_1$ a la direction et le sens de $\overrightarrow{M_1M_2}$.

**Conclusion.** $\vec{v}_1$ part de $M_1$, vers la droite, et mesure 3 cm : il représente 0,6 m/s.

:::

```python run
DISPLACEMENT_M = 0.03
TIME_STEP_S = 0.05
SCALE_MS_PER_CM = 0.2


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


speed = DISPLACEMENT_M / TIME_STEP_S
print(f"v1 = {fr(speed)} m/s")
print(f"longueur du vecteur : {fr(speed / SCALE_MS_PER_CM)} cm")
```

![Exercice 1 : positions M1 et M2 du coulisseau, distantes de 3 cm en 0,05 s ; vecteur vitesse v1 tracé en M1, vers la droite, long de 3 cm à l'échelle 1 cm pour 0,2 m/s : 0,6 m/s](img/vit-coulisseau.svg)

**Sur le schéma.**

- **Points bleus.** Les positions $M_1$ et $M_2$, séparées de 3 cm.
- **Flèche orange.** Le vecteur $\vec{v}_1$ : 3 cm à l'échelle choisie. Il part de $M_1$ ; le dessin le décale au-dessus de la trajectoire pour le montrer.
- **Longueurs.** La flèche est aussi longue que l'écart $M_1M_2$ : c'est un hasard de l'échelle. L'une mesure une vitesse, l'autre une distance.
- **Interprétation.** Pour un mouvement rectiligne, le vecteur vitesse est porté par la trajectoire elle-même.

## Exercice 2 — Le bras d'un manipulateur

**Difficulté : 2/5**

La position du bras d'un manipulateur, une machine qui déplace des pièces, vaut $x(t) = 0{,}1\,(t^2 + t)$, avec $x$ en mètres et $t$ en secondes.

1. Calculer la vitesse moyenne du bras entre 0 s et 3 s.
2. Estimer sa vitesse instantanée à 3 s en calculant la vitesse moyenne entre 2,99 s et 3 s.
3. Le bras est-il plus rapide à la fin qu'en moyenne ? Pourquoi ?

**Solution**

1. $x(0) = 0$ m et $x(3) = 0{,}1 \times (9 + 3) = 1{,}2$ m, donc :

   $$v_{\text{moy}} = \frac{1{,}2 - 0}{3 - 0} = 0{,}4 \text{ m/s}$$

2. $x(2{,}99) = 0{,}1 \times (8{,}9401 + 2{,}99) = 1{,}19301$ m, donc :

   $$v(3) \approx \frac{1{,}2 - 1{,}19301}{0{,}01} = 0{,}699 \approx 0{,}7 \text{ m/s}$$

3. Oui : $v(3) \approx 0{,}7$ m/s contre 0,4 m/s en moyenne. Le bras accélère, sa courbe $x(t)$ se redresse, et la tangente en 3 s est plus pentue que la corde.

::: demonstration

**Données.** $x(t) = 0{,}1 \, (t^2 + t)$, en mètres ; $t_1 = 0$ ; $t_2 = 3$ s ; $\Delta t = 0{,}01$ s.

**On cherche.** La vitesse moyenne $v_{\text{moy}}$ sur $[0 \,;\, 3]$, la vitesse instantanée approchée $v(3)$, et leur comparaison.

**Raisonnement.** Démonstration directe : on écrit les deux vitesses avec les lettres, puis on remplace.

**Étape 1, la vitesse moyenne** sur $[t_1 \,;\, t_2]$ :

$$v_{\text{moy}} = \frac{x(t_2) - x(t_1)}{t_2 - t_1}$$

**Étape 2, la vitesse instantanée approchée** en $t_2$, sur un intervalle très court qui finit en $t_2$ :

$$v(t_2) \approx \frac{x(t_2) - x(t_2 - \Delta t)}{\Delta t}$$

**Étape 3, remplacer.**

:::: calcul Les deux vitesses du bras
- [3] On calcule les positions aux deux bouts :

  $$x(0) = 0{,}1 \times (0^2 + 0) = 0 \qquad x(3) = 0{,}1 \times (3^2 + 3) = 1{,}2 \text{ m}$$

- [2] La vitesse moyenne vaut $1{,}2 / 3 = 0{,}4$ m/s.
- [4] On calcule la position juste avant 3 s, en remplaçant $t$ par $2{,}99$ :

  $$x(2{,}99) = 0{,}1 \times (8{,}9401 + 2{,}99) = 0{,}1 \times 11{,}9301 = 1{,}19301 \text{ m}$$

- [4] Le déplacement pendant les dernières 0,01 s vaut $1{,}2 - 1{,}19301 = 0{,}00699$ m.
- [1] La vitesse instantanée à 3 s vaut environ :

  $$v(3) \approx \frac{0{,}00699}{0{,}01} = 0{,}699 \text{ m/s}$$

::::

**Conclusion.** $v_{\text{moy}} = 0{,}4$ m/s et $v(3) \approx 0{,}7$ m/s. Comme $0{,}7 / 0{,}4 = 1{,}75$, le bras va à 3 s environ 1,75 fois plus vite que sa vitesse moyenne.

:::

```python run
def position(t):
    """Position of the arm, in m, at time t in s."""
    return 0.1 * (t**2 + t)


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


T_START = 0  # s
T_END = 3  # s

mean_speed = (position(T_END) - position(T_START)) / (T_END - T_START)
print(f"vitesse moyenne sur [0 ; 3] : {fr(mean_speed, 1)} m/s")
for digits, dt in enumerate((1, 0.1, 0.01, 0.001)):
    speed = (position(T_END) - position(T_END - dt)) / dt
    print(f"Δt = {fr(dt, digits)} s : v(3) ≈ {fr(speed, 4)} m/s")
```

![Courbe x(t) = 0,1 (t² + t) : corde de 0 à 3 s de pente 0,4 m/s ; tangente en 3 s de pente 0,7 m/s](img/vit-graphe-ex1.svg)

**Sur le graphe.**

- **Corde orange.** Elle relie l'origine au point (3 s ; 1,2 m) : sa pente est la vitesse moyenne, 0,4 m/s.
- **Tangente bleue.** En 3 s, elle est nettement plus pentue : 0,7 m/s.
- **Interprétation.** La courbe se redresse : la vitesse atteinte à 3 s dépasse la vitesse moyenne. Si la position suivait une droite, les deux vitesses seraient égales.

## Exercice 3 — Un point d'un plateau tournant

**Difficulté : 3/5**

Une caméra filme un repère collé au bord d'un plateau de rayon 0,2 m qui tourne régulièrement. Les positions sont relevées toutes les 0,1 s. Entre deux positions successives, le plateau tourne de 30°.

1. Calculer la longueur $M_1M_2$ entre deux positions successives.
2. En déduire la valeur approchée de la vitesse du repère.
3. Représenter les vecteurs vitesse $\vec{v}_1$ et $\vec{v}_2$. Ont-ils la même valeur ? La même direction ?
4. Que peut-on dire des forces qui s'exercent sur le repère ?

**Solution**

1. $M_1$, $M_2$ et le centre $O$ forment un triangle isocèle de sommet $O$, d'angle 30° et de côtés 0,2 m. La corde vaut :

   $$M_1M_2 = 2 \times 0{,}2 \times \sin 15° \approx 0{,}104 \text{ m}$$

2. La valeur approchée de la vitesse est :

   $$v \approx \frac{0{,}104}{0{,}1} = 1{,}04 \text{ m/s}$$

   La corde coupe le virage : elle est un peu plus courte que l'arc parcouru, qui donnerait 1,05 m/s.

3. Les positions sont régulièrement espacées sur le cercle : les vecteurs vitesse ont tous la même valeur. Mais ils sont tangents au cercle, donc leur direction tourne de 30° d'une position à la suivante.

4. La direction du vecteur vitesse change, donc $\Delta\vec{v} \neq \vec{0}$ : d'après le principe d'inertie, les forces qui s'exercent sur le repère **ne se compensent pas**.

   Tracé au milieu de l'arc $M_1M_2$, le vecteur $\Delta\vec{v}$ pointe vers le centre du plateau. C'est le plateau qui retient le repère sur son cercle.

::: demonstration

**Données.** Rayon $R = 0{,}2$ m ; angle entre deux positions $\theta = 30°$ (lettre grecque « thêta ») ; $\Delta t = 0{,}1$ s.

**On cherche.** La corde $M_1M_2$, la valeur approchée $v$ de la vitesse, et la valeur $\lVert\Delta\vec{v}\rVert$ de sa variation.

**Raisonnement.** Démonstration directe : on emploie le sinus dans un triangle rectangle, puis le principe d'inertie.

**Étape 1, la corde.** Dans le triangle isocèle $OM_1M_2$, la hauteur issue de $O$ coupe l'angle $\theta$ et la corde en deux parties égales. On note $H$ son pied.

:::: calcul Longueur de la corde
- [3] Le triangle $OHM_1$ est rectangle en $H$. Le sinus de l'angle en $O$ est le côté opposé divisé par l'hypoténuse.
- [4] L'angle en $O$ vaut $\theta / 2$, l'hypoténuse est $OM_1 = R$ et le côté opposé est la moitié de la corde :

  $$\sin \frac{\theta}{2} = \frac{M_1H}{OM_1} = \frac{M_1M_2 / 2}{R}$$

- [4] On multiplie les deux membres par $2 \, R$.
- [1] La corde s'écrit :

  $$M_1M_2 = 2 \, R \sin \frac{\theta}{2}$$

::::

**Étape 2, la vitesse approchée.** On divise la corde par la durée :

$$v \approx \frac{M_1M_2}{\Delta t}$$

**Étape 3, la variation du vecteur vitesse.** $\vec{v}_1$ et $\vec{v}_2$ ont la même valeur $v$ et font entre eux l'angle $\theta$. Tracés d'un même point, ils forment avec $\Delta\vec{v}$ un triangle isocèle. Le calcul de l'étape 1, avec $v$ à la place de $R$, donne :

$$\lVert\Delta\vec{v}\rVert = 2 \, v \sin \frac{\theta}{2}$$

**Étape 4, remplacer.** On garde quatre décimales pour la corde :

- corde : $M_1M_2 = 2 \times 0{,}2 \times \sin 15° \approx 0{,}1035$ m ;
- vitesse : $v \approx 0{,}1035 / 0{,}1 = 1{,}035$ m/s ;
- variation : $\lVert\Delta\vec{v}\rVert \approx 2 \times 1{,}035 \times \sin 15° \approx 0{,}54$ m/s.

**Conclusion.** $\lVert\Delta\vec{v}\rVert \approx 0{,}54$ m/s, donc $\Delta\vec{v} \neq \vec{0}$ : la valeur de la vitesse est constante, mais le vecteur vitesse change. D'après le principe d'inertie, les forces qui s'exercent sur le repère ne se compensent pas.

:::

```python run
from math import cos, hypot, radians, sin

RADIUS = 0.2  # m
TIME_STEP = 0.1  # s
ANGLE_STEP = radians(30)  # angle between two successive positions


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


chord = 2 * RADIUS * sin(ANGLE_STEP / 2)
speed = chord / TIME_STEP
arc_speed = ANGLE_STEP * RADIUS / TIME_STEP  # length of the arc / duration
print(f"M1M2 ≈ {fr(chord, 4)} m ; v ≈ {fr(speed, 3)} m/s")
print(f"avec la longueur de l'arc : {fr(arc_speed, 3)} m/s")

v1 = (speed, 0)  # tangent at the top of the circle
v2 = (speed * cos(ANGLE_STEP), -speed * sin(ANGLE_STEP))  # turned by 30°
dv = (v2[0] - v1[0], v2[1] - v1[1])
print(f"Δv ≈ ({fr(dv[0], 3)} ; {fr(dv[1], 3)}) m/s")
print(f"valeur de Δv ≈ {fr(hypot(*dv), 2)} m/s")
```

![Plateau tournant de rayon 0,2 m, une position toutes les 0,1 s, tous les 30° ; v1 et v2 tangents de même longueur ; placés depuis un même point, Δv est dirigé vers le centre ; v ≈ 1,04 m/s](img/vit-graphe-ex2.svg)

**Sur le schéma.**

- **Points.** Ils sont également espacés sur le cercle : la valeur de la vitesse est constante.
- **Vecteurs $\vec{v}_1$ et $\vec{v}_2$.** Tangents au cercle, ils ont la même longueur mais pas la même direction.
- **Vecteur orange.** Reportés à partir d'un même point, ils font apparaître $\Delta\vec{v}$, orienté vers le centre du plateau.
- **Interprétation.** Une vitesse de valeur constante ne prouve pas que les forces se compensent : il faut aussi que la direction reste la même.

## Exercice 4 — Un convoyeur qui démarre

**Difficulté : 3/5**

**Énoncé.** Un convoyeur est un tapis roulant. Au démarrage, la position d'un carton posé dessus vaut $x(t) = 0{,}05\,t^2$, avec $x$ en mètres et $t$ en secondes.

1. Calculer la vitesse moyenne du carton entre 0 et 4 s.
2. Estimer sa vitesse instantanée à 4 s par la vitesse moyenne entre 3,9 s et 4,1 s.
3. Comparer les deux résultats et expliquer l'écart.

**Solution**

1. **Vitesse moyenne.** $x(4) = 0{,}05 \times 16 = 0{,}8$ m, donc $v_{\text{moy}} = (0{,}8 - 0) / 4 = 0{,}2$ m/s.
2. **Vitesse instantanée.** $x(4{,}1) = 0{,}05 \times 16{,}81 = 0{,}8405$ m et $x(3{,}9) = 0{,}05 \times 15{,}21 = 0{,}7605$ m. L'intervalle dure 0,2 s, donc $v(4) \approx (0{,}8405 - 0{,}7605) / 0{,}2 = 0{,}4$ m/s.
3. **Comparaison.** La vitesse atteinte à 4 s est le double de la vitesse moyenne : le carton accélère, il va de plus en plus vite.

::: demonstration

**Données.** $x(t) = k\,t^2$ avec $k = 0{,}05$ m/s² ; un instant $T$ ; un petit écart de temps $h$ de part et d'autre de $T$.

**On cherche.** La vitesse moyenne entre 0 et $T$, la vitesse instantanée à l'instant $T$, et leur rapport.

**Raisonnement.** Démonstration directe : on calcule les deux vitesses avec les lettres, puis on remplace.

**Étape 1, la vitesse moyenne.** Elle se compte depuis le départ, où $x(0) = 0$ :

$$v_{\text{moy}} = \frac{x(T) - x(0)}{T - 0} = \frac{k\,T^2}{T} = k\,T$$

**Étape 2, la vitesse autour de $T$.** On prend l'intervalle centré $[T - h \,;\, T + h]$, qui dure $2h$.

:::: calcul La vitesse moyenne sur l'intervalle centré
- [3] On écrit les deux positions :

  $$v(T) \approx \frac{k\,(T + h)^2 - k\,(T - h)^2}{2h}$$

- [4] On développe les deux carrés avec les identités remarquables :

  $$v(T) \approx \frac{k\,(T^2 + 2\,T h + h^2) - k\,(T^2 - 2\,T h + h^2)}{2h}$$

- [4] Les termes en $T^2$ et en $h^2$ s'annulent :

  $$v(T) \approx \frac{4\,k\,T h}{2h}$$

- [1] On simplifie par $2h$. Le résultat ne dépend plus de $h$, il est donc exact :

  $$v(T) = 2\,k\,T$$

::::

**Étape 3, remplacer.** Pour $T = 4$ s :

- $v_{\text{moy}} = 0{,}05 \times 4 = 0{,}2$ m/s ;
- $v(4) = 2 \times 0{,}05 \times 4 = 0{,}4$ m/s.

**Conclusion.** Le carton passe à 0,4 m/s à 4 s, alors que sa vitesse moyenne n'est que de 0,2 m/s. Pour une position en $k\,t^2$, la vitesse atteinte est toujours le double de la vitesse moyenne depuis le départ.

:::

```python run
COEFFICIENT = 0.05      # x(t) = 0.05 t², in m
TIME_S = 4
HALF_STEP_S = 0.1


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def position(time):
    return COEFFICIENT * time ** 2


mean_speed = (position(TIME_S) - position(0)) / TIME_S
before = position(TIME_S - HALF_STEP_S)
after = position(TIME_S + HALF_STEP_S)
instant_speed = (after - before) / (2 * HALF_STEP_S)
print(f"vitesse moyenne sur [0 ; 4] : {fr(mean_speed, 1)} m/s")
print(f"vitesse à 4 s : {fr(instant_speed, 1)} m/s")
```

![Exercice 4 : courbe x(t) = 0,05 t² du carton ; corde de 0 à 4 s, de pente 0,2 m/s ; tangente en 4 s, de pente 0,4 m/s ; position 0,8 m à 4 s](img/vit-carton.svg)

**Sur le graphe.**

- **Courbe bleue.** La position du carton, de plus en plus pentue.
- **Corde orange.** De 0 à 4 s, sa pente est la vitesse moyenne, 0,2 m/s.
- **Tangente verte.** En 4 s, sa pente est la vitesse instantanée, 0,4 m/s.
- **Interprétation.** La tangente est deux fois plus pentue que la corde : la vitesse atteinte dépasse nettement la vitesse moyenne.

## Exercice 5 — Un véhicule autoguidé dans un virage

**Difficulté : 4/5**

**Énoncé.** Un véhicule autoguidé est un chariot sans conducteur. Il roule à 1 m/s, et cette valeur ne change pas. Il prend un virage d'un quart de tour : avant, il roule vers l'est ; après, vers le nord. On prend un repère orthonormé, $\vec{i}$ vers l'est et $\vec{j}$ vers le nord.

1. Donner les coordonnées du vecteur vitesse $\vec{v}_1$ avant le virage, puis $\vec{v}_2$ après.
2. Calculer les coordonnées du vecteur variation de vitesse $\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$, puis sa valeur $\lVert\Delta\vec{v}\rVert$.
3. La valeur de la vitesse n'a pas changé. Les forces qui s'exercent sur le véhicule se compensent-elles pendant le virage ?

**Solution**

1. **Vecteurs.** $\vec{v}_1\,(1 \,;\, 0)$ et $\vec{v}_2\,(0 \,;\, 1)$, en m/s.
2. **Variation.** On soustrait les coordonnées : $\Delta\vec{v}\,(0 - 1 \,;\, 1 - 0)$, soit $(-1 \,;\, 1)$. Sa valeur est $\lVert\Delta\vec{v}\rVert = \sqrt{(-1)^2 + 1^2} = \sqrt{2} \approx 1{,}41$ m/s. Il est dirigé vers le nord-ouest, donc vers l'intérieur du virage.
3. **Forces.** Non : $\Delta\vec{v}$ n'est pas nul, car la direction de la vitesse a changé. Les forces ne se compensent pas ; elles retiennent le véhicule vers l'intérieur du virage.

::: demonstration

**Données.** Une vitesse de valeur $v = 1$ m/s, vers l'est puis vers le nord ; un repère orthonormé, avec $\vec{i}$ vers l'est et $\vec{j}$ vers le nord.

**On cherche.** Le vecteur $\Delta\vec{v}$, sa valeur, puis la conclusion sur les forces.

**Raisonnement.** Démonstration par contraposée : on montre que le vecteur vitesse change, donc que les forces ne peuvent pas se compenser.

**Étape 1, les coordonnées.** $\vec{v}_1 = v\,\vec{i}$ a pour coordonnées $(v \,;\, 0)$. $\vec{v}_2 = v\,\vec{j}$ a pour coordonnées $(0 \,;\, v)$.

**Étape 2, la différence.** On soustrait coordonnée par coordonnée : $\Delta\vec{v}$ a pour coordonnées $(0 - v \,;\, v - 0)$, soit $(-v \,;\, v)$.

**Étape 3, la valeur.** Dans un repère orthonormé, la longueur d'un vecteur se calcule avec le théorème de Pythagore :

$$\lVert\Delta\vec{v}\rVert = \sqrt{(-v)^2 + v^2} = \sqrt{2\,v^2} = v\sqrt{2}$$

Pour $v = 1$ m/s, on trouve $\sqrt{2} \approx 1{,}41$ m/s.

**Étape 4, les forces.** D'après le principe d'inertie, si les forces se compensaient, le vecteur vitesse resterait constant. Il change, donc elles ne se compensent pas.

**Conclusion.** Pendant le virage, le vecteur vitesse varie de 1,41 m/s environ, vers l'intérieur. Les forces ne se compensent pas, alors que la valeur de la vitesse reste 1 m/s.

:::

```python run
from math import hypot

SPEED_BEFORE = (1, 0)   # m/s, towards the east
SPEED_AFTER = (0, 1)    # m/s, towards the north


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


delta = (SPEED_AFTER[0] - SPEED_BEFORE[0], SPEED_AFTER[1] - SPEED_BEFORE[1])
print(f"Δv = ({delta[0]} ; {delta[1]}) m/s")
print(f"valeur de Δv : {fr(hypot(*delta))} m/s")
print(f"vitesse avant : {fr(hypot(*SPEED_BEFORE), 0)} m/s")
print(f"vitesse après : {fr(hypot(*SPEED_AFTER), 0)} m/s")
```

![Exercice 5 : véhicule autoguidé dans un virage d'un quart de tour ; vitesse v1 de 1 m/s vers l'est avant, v2 de 1 m/s vers le nord après ; construction Δv = v2 − v1 = (−1 ; 1), de valeur 1,41 m/s, dirigée vers l'intérieur du virage](img/vit-virage.svg)

**Sur le schéma.**

- **À gauche, la trajectoire.** Le vecteur $\vec{v}_1$ avant le virage, $\vec{v}_2$ après, tous deux tangents à la trajectoire.
- **À droite, la construction.** $\vec{v}_1$ et $\vec{v}_2$ partent du même point ; $\Delta\vec{v}$ va de l'extrémité de $\vec{v}_1$ à celle de $\vec{v}_2$.
- **Interprétation.** $\Delta\vec{v}$ pointe vers l'intérieur du virage : c'est de ce côté que le sol retient les roues.

## Exercice 6 — La table en fin de course

**Difficulté : 4/5**

La table d'une fraiseuse à commande numérique porte la pièce à usiner. En fin de course, elle ralentit avant la butée, la pièce fixe qui marque la limite. Sa position, comptée à partir du début du ralentissement, vaut $x(t) = 5t - t^2$, avec $x$ en millimètres et $t$ en secondes.

![Table de fraiseuse portant une pièce sur sa glissière, en approche de la butée de fin de course ; x compté en millimètres à partir du début du ralentissement](img/vit-montage.svg)

1. Calculer les positions de la table toutes les 0,5 s, de 0 s à 2,5 s.
2. Calculer les vitesses moyennes sur chaque intervalle de 0,5 s. Comment évoluent-elles ?
3. La courbe de $x(t)$ est une parabole, symétrique par rapport à une verticale. Calculer $x(5)$, puis en déduire l'instant où la table s'arrête et la position d'arrêt.
4. La butée est placée à 7 mm. La table la touche-t-elle ?

**Solution**

1. $x(0) = 0$ ; $x(0{,}5) = 2{,}25$ ; $x(1) = 4$ ; $x(1{,}5) = 5{,}25$ ; $x(2) = 6$ ; $x(2{,}5) = 6{,}25$ (en mm).

2. Les vitesses moyennes valent successivement 4,5 ; 3,5 ; 2,5 ; 1,5 et 0,5 mm/s : elles diminuent de 1 mm/s toutes les 0,5 s. La table ralentit régulièrement.

3. $x(5) = 25 - 25 = 0$ : la courbe repasse par 0 à 5 s.
   - La parabole est à la même hauteur à 0 s et à 5 s. Elle est donc symétrique par rapport à la droite $t = 2{,}5$ s, au milieu de $[0 \,;\, 5]$.
   - Son sommet est atteint à 2,5 s. La tangente y est horizontale : la vitesse est nulle.
   - La table s'arrête à **2,5 s**, en $x = 6{,}25$ mm. Après 2,5 s, la commande numérique bloque l'axe : la partie symétrique de la courbe n'est pas parcourue.

4. $6{,}25 < 7$ : la table s'arrête 0,75 mm avant la butée.

::: demonstration

**Données.** $x(t) = 5 \, t - t^2$, en mm ; $\Delta t = 0{,}5$ s ; butée à 7 mm.

**On cherche.** Les positions et les vitesses moyennes toutes les 0,5 s, puis l'instant et la position d'arrêt, comparée à la butée.

**Raisonnement.** Démonstration directe : des données au résultat, par la définition de la vitesse moyenne, puis un calcul algébrique et le signe d'un carré.

**Étape 1, la formule.** Sur l'intervalle qui commence à l'instant $t$ :

$$v_{\text{moy}} = \frac{x(t + \Delta t) - x(t)}{\Delta t}$$

**Étape 2, les nombres.** On calcule d'abord les positions, en mm :

$$x(0{,}5) = 2{,}25 \qquad x(1) = 4 \qquad x(1{,}5) = 5{,}25 \qquad x(2) = 6 \qquad x(2{,}5) = 6{,}25$$

On en tire les vitesses moyennes, en mm/s :

$$\frac{2{,}25 - 0}{0{,}5} = 4{,}5 \quad \frac{4 - 2{,}25}{0{,}5} = 3{,}5 \quad \frac{5{,}25 - 4}{0{,}5} = 2{,}5 \quad \frac{6 - 5{,}25}{0{,}5} = 1{,}5 \quad \frac{6{,}25 - 6}{0{,}5} = 0{,}5$$

**Étape 3, symétrie.**

:::: calcul Position symétrique autour de 2,5 s
- [3] Pour tout $h$, on calcule la position à la date $2{,}5 + h$ :

  $$x(2{,}5 + h) = 5 \, (2{,}5 + h) - (2{,}5 + h)^2$$

- [4] On développe le carré : $(2{,}5 + h)^2 = 6{,}25 + 5 \, h + h^2$.
- [4] On distribue le 5 et on enlève les parenthèses, en changeant le signe de chaque terme du carré :

  $$x(2{,}5 + h) = 12{,}5 + 5 \, h - 6{,}25 - 5 \, h - h^2$$

- [3] Les termes en $5 \, h$ s'annulent :

  $$x(2{,}5 + h) = 6{,}25 - h^2$$

- [4] Le même calcul avec $-h$ donne aussi $6{,}25 - h^2$, car $(-h)^2 = h^2$.
- [2] Les positions sont symétriques autour de 2,5 s :

  $$x(2{,}5 + h) = x(2{,}5 - h) = 6{,}25 - h^2$$

- [1] Un carré est positif ou nul, donc :

  $$x(2{,}5 + h) = 6{,}25 - h^2 \leq 6{,}25$$

::::

**Étape 4, la vitesse à 2,5 s.** Les positions à $2{,}5 - h$ et à $2{,}5 + h$ sont égales. La vitesse moyenne entre ces deux instants est donc nulle, même pour $h$ très petit : la vitesse instantanée à 2,5 s est nulle.

**Conclusion.** $x(t) \leq 6{,}25$ mm, avec égalité seulement pour $t = 2{,}5$ s : la table s'arrête à 2,5 s, en $x = 6{,}25$ mm. Or $6{,}25 < 7$, donc elle ne touche pas la butée : elle s'arrête $7 - 6{,}25 = 0{,}75$ mm avant.

:::

```python run
def position(t):
    """Position of the table, in mm, at time t in s."""
    return 5 * t - t**2


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


TIME_STEP = 0.5  # s, between two positions
STEP_COUNT = 5  # from 0 s to 2.5 s
SMALL_STEP = 0.001  # s, to estimate an instantaneous speed

times = [TIME_STEP * k for k in range(STEP_COUNT + 1)]
positions = [position(t) for t in times]
print("positions (mm) :", " ; ".join(fr(x, 2) for x in positions))
mean_speeds = [(position(end) - position(start)) / TIME_STEP
               for start, end in zip(times, times[1:])]
print("vitesses moyennes (mm/s) :", " ; ".join(fr(v, 1) for v in mean_speeds))
for t in (0, 2, 2.5):
    before = position(t - SMALL_STEP)
    after = position(t + SMALL_STEP)
    speed = (after - before) / (2 * SMALL_STEP)
    shown_speed = round(speed, 1) + 0.0  # + 0.0 turns -0.0 into 0.0
    print(f"à {fr(t, 1)} s : v ≈ {fr(shown_speed, 1)} mm/s")
```

![Position de la table x(t) = 5 t − t² : la courbe monte jusqu'à 6,25 mm à 2,5 s, tangente horizontale ; tangentes de pente 5 mm/s en 0 et 1 mm/s en 2 s ; vitesses moyennes 4,5 ; 3,5 ; 2,5 ; 1,5 ; 0,5 mm/s](img/vit-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle est de moins en moins pentue.
- **Tangentes.** La verte, en 0 s, a une pente de 5 mm/s. La violette, en 2 s, n'a plus qu'une pente de 1 mm/s. L'orange, en 2,5 s, est horizontale.
- **Partie grise.** En pointillés, elle montre ce que ferait la table si on la laissait repartir en arrière.
- **Interprétation.** La symétrie de la courbe situe le sommet au milieu de $[0 \,;\, 5]$ : la table s'arrête à 2,5 s.

## Exercice 7 — Placer le point de prise d'un robot (exercice pivot : régler la prise)

**Difficulté : 5/5**

**Énoncé.** En fin de ligne, un convoyeur ralentit jusqu'à l'arrêt, puis reste immobile. Une caméra suit une pièce. À partir du début du ralentissement, sa position vaut $x(t) = 1{,}2\,t - 0{,}2\,t^2$, avec $x$ en mètres et $t$ en secondes.

Un robot doit saisir la pièce au vol, c'est-à-dire en mouvement. Sa pince n'accepte pas une pièce qui passe à plus de 0,5 m/s. On veut placer le point de prise le plus tôt possible le long du convoyeur.

![Exercice 7 : convoyeur qui ralentit en fin de ligne ; x compté à partir du début du ralentissement ; une caméra suit la pièce ; le robot la saisit au vol si elle passe à 0,5 m/s au plus](img/vit-prise.svg)

**Rappel.** [Une fonction du second degré](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) a pour courbe une parabole ; elle est symétrique par rapport à la verticale qui passe par son sommet.

**Rappel.** [Une boucle « pour »](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md) répète le même calcul pour chaque valeur d'une liste : elle remplit un tableau de valeurs.

1. Calculer $x(0)$ et $x(6)$. En déduire l'instant et la position où la pièce s'arrête.
2. Estimer la vitesse de la pièce à 1,5 s, 1,75 s et 2 s. Pour chaque instant, prendre la vitesse moyenne sur un intervalle de 0,1 s centré sur lui.
3. À partir de quel instant la pièce passe-t-elle à 0,5 m/s au plus ? Où est-elle alors ?
4. Placer le point de prise, à 10 cm près.

**Solution**

1. **Arrêt.** $x(0) = 0$ et $x(6) = 7{,}2 - 7{,}2 = 0$. La parabole est symétrique par rapport à $t = 3$ s : son sommet, où la tangente est horizontale, est en $t = 3$ s, et $x(3) = 1{,}8$ m. La pièce s'arrête à 1,8 m.
2. **Vitesses.** Pour 1,75 s, l'intervalle va de 1,7 s à 1,8 s. On calcule $x(1{,}7) = 2{,}04 - 0{,}578 = 1{,}462$ m et $x(1{,}8) = 2{,}16 - 0{,}648 = 1{,}512$ m, donc :

   $$v(1{,}75) \approx \frac{1{,}512 - 1{,}462}{0{,}1} = 0{,}5 \text{ m/s}$$

   Le même calcul donne 0,6 m/s à 1,5 s et 0,4 m/s à 2 s : la pièce ralentit régulièrement.
3. **Seuil.** La vitesse descend à 0,5 m/s à 1,75 s. La pièce est alors en $x(1{,}75) = 2{,}1 - 0{,}6125 = 1{,}4875$ m, soit environ 1,49 m.
4. **Point de prise.** Il faut le placer après 1,4875 m : à 10 cm près, on arrondit vers le haut, à 1,5 m. La pièce y passe juste après 1,75 s, à environ 0,49 m/s.

**Décision : placer le point de prise du robot à 1,5 m du début du ralentissement, où la pièce passe à environ 0,49 m/s.**

::: demonstration

**Données.** $x(t) = a\,t - b\,t^2$ avec $a = 1{,}2$ m/s et $b = 0{,}2$ m/s² ; vitesse limite de la pince $v_{\text{lim}} = 0{,}5$ m/s.

**On cherche.** L'instant d'arrêt, la vitesse à chaque instant, puis l'instant où elle descend à la limite.

**Raisonnement.** Démonstration directe : la symétrie de la parabole donne l'arrêt, puis on calcule la vitesse moyenne sur un petit intervalle centré.

**Étape 1, l'arrêt.** On met $t$ en facteur : $x(t) = t\,(a - b\,t)$. La position est nulle pour $t = 0$ et pour $t = a / b$. Le sommet de la parabole est au milieu :

$$t_{\text{arrêt}} = \frac{a}{2b}$$

**Étape 2, la vitesse à l'instant $t$.**

:::: calcul La vitesse sur un intervalle centré
- [3] On prend la vitesse moyenne entre $t - h$ et $t + h$ :

  $$v(t) \approx \frac{x(t + h) - x(t - h)}{2h}$$

- [4] La partie $a\,t$ donne $a\,(t + h) - a\,(t - h) = 2\,a\,h$.
- [4] La partie $b\,t^2$ donne $b\,(t + h)^2 - b\,(t - h)^2 = 4\,b\,t\,h$, avec les identités remarquables.
- [3] On retranche et on divise :

  $$v(t) \approx \frac{2\,a\,h - 4\,b\,t\,h}{2h}$$

- [1] On simplifie par $2h$. Le résultat ne dépend plus de $h$ :

  $$v(t) = a - 2\,b\,t$$

::::

**Étape 3, le seuil.** La vitesse diminue quand $t$ augmente. Elle atteint la limite quand $a - 2\,b\,t = v_{\text{lim}}$, donc à l'instant :

$$t_{\text{lim}} = \frac{a - v_{\text{lim}}}{2b}$$

**Étape 4, remplacer.** On trouve :

- arrêt : $t_{\text{arrêt}} = 1{,}2 / 0{,}4 = 3$ s, en $x(3) = 3{,}6 - 1{,}8 = 1{,}8$ m ;
- seuil : $t_{\text{lim}} = (1{,}2 - 0{,}5) / 0{,}4 = 1{,}75$ s, en $x(1{,}75) = 1{,}4875$ m.

**Conclusion.** Le point de prise le plus tôt possible est à 1,4875 m. On le place à 1,5 m, un peu après, et avant l'arrêt à 1,8 m.

:::

```python run
SPEED_LIMIT = 0.5        # m/s, gripper limit
HALF_STEP_S = 0.05       # centred interval of 0.1 s
TIMES_S = (1.5, 1.75, 2)
PICK_POINT_M = 1.5
SEARCH_STEP_S = 0.001
STOP_TIME_S = 3


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def position(time):
    return 1.2 * time - 0.2 * time ** 2


def speed(time):
    before = position(time - HALF_STEP_S)
    after = position(time + HALF_STEP_S)
    return (after - before) / (2 * HALF_STEP_S)


print(f"arrêt : x(3) = {fr(position(STOP_TIME_S), 1)} m")
for time in TIMES_S:
    place = fr(position(time), 4)
    print(f"t = {fr(time)} s : x = {place} m, v ≈ {fr(speed(time))} m/s")
time = 0
while position(time) < PICK_POINT_M:
    time += SEARCH_STEP_S
print(f"point de prise à {fr(PICK_POINT_M, 1)} m :")
print(f"t ≈ {fr(time)} s, v ≈ {fr(speed(time))} m/s")
```

![Exercice 7 : position de la pièce x(t) = 1,2 t − 0,2 t² ; parabole de sommet (3 s ; 1,8 m), arrêt de la pièce ; vitesses estimées 0,6 m/s à 1,5 s, 0,5 m/s à 1,75 s, 0,4 m/s à 2 s ; au-delà de 1,49 m la pièce passe sous 0,5 m/s ; point de prise à 1,5 m](img/vit-prise-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La position de la pièce ; elle s'aplatit jusqu'au sommet, à 1,8 m, où la pièce s'arrête.
- **Tangentes.** Leur pente est la vitesse : 0,6 m/s à 1,5 s, 0,5 m/s à 1,75 s, 0,4 m/s à 2 s.
- **Bande verte.** À partir de 1,49 m environ, la pièce passe à 0,5 m/s au plus : la pince peut la saisir.
- **Point orange.** Le point de prise retenu, à 1,5 m.
- **Interprétation.** Avant 1,49 m, la pièce va trop vite. Bien après, on perd du temps : 1,5 m est la première position ronde qui convient.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un chariot est à 1,2 m du départ à 3 s, et à 1,8 m à 5 s. Calculez sa vitesse moyenne entre ces deux instants, en m/s.
2. Sur une chronophotographie, deux positions successives sont distantes de 5 cm. La durée entre deux photos est 0,1 s. Calculez la valeur approchée de la vitesse, en m/s.
3. Sur la courbe de $x(t)$, la tangente à 2 s passe par les points (2 s ; 3 m) et (4 s ; 4 m). Donnez la vitesse instantanée à 2 s.
4. Noé affirme : « La pointe d'une aiguille d'horloge va toujours à la même vitesse, donc son vecteur vitesse ne change pas. » Vrai ou faux ? Justifiez par une phrase.
5. Cette question vient du cours de 3ème. Un train roule à 90 km/h. Convertissez cette vitesse en m/s.

**Solution**

1. **0,3 m/s.** Il avance de 0,6 m en 2 s. À revoir : [Vitesse moyenne entre deux instants](#vitesse-moyenne-entre-deux-instants).
2. **0,5 m/s.** On convertit 5 cm en 0,05 m, puis on divise par 0,1 s. À revoir : [Le vecteur vitesse](#le-vecteur-vitesse).
3. **0,5 m/s.** La tangente monte de 1 m en 2 s, et sa pente est la vitesse instantanée. À revoir : [De la vitesse moyenne à la vitesse instantanée](#de-la-vitesse-moyenne-a-la-vitesse-instantanee).
4. **Faux : sa direction change.** La pointe décrit un cercle, donc la flèche tourne, même si sa longueur reste la même. À revoir : [La variation du vecteur vitesse](#la-variation-du-vecteur-vitesse).
5. **25 m/s.** On divise par 3,6 pour passer des km/h aux m/s. À revoir : [mouvements et vitesse moyenne](mouvements-vitesse-moyenne.md).

## L'essentiel

- La vitesse moyenne est la pente d'une corde de la courbe $x(t)$.
  - $\boldsymbol{v_{\text{moy}} = \dfrac{x(t_2) - x(t_1)}{t_2 - t_1}}$
- La vitesse instantanée est la limite de la vitesse moyenne sur une durée de plus en plus courte. C'est la pente de la tangente à la courbe $x(t)$.
  - $\boldsymbol{v(t) \approx \dfrac{x(t + \Delta t) - x(t)}{\Delta t}}$
- Le vecteur vitesse est tangent à la trajectoire, dans le sens du mouvement. On l'approche avec deux positions successives.
  - $\boldsymbol{\vec{v}_i \approx \dfrac{\overrightarrow{M_iM_{i+1}}}{\Delta t}}$
- Un vecteur vitesse qui varie, en valeur ou en direction, signale des forces qui ne se compensent pas.
  - $\boldsymbol{\Delta\vec{v} = \vec{v}_{i+1} - \vec{v}_i}$
- Image mentale : le vecteur vitesse est une flèche collée sur le capot. Elle s'allonge quand on accélère, raccourcit quand on freine et tourne dans les virages.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une vitesse moyenne | $\Delta x / \Delta t$, pente d'une corde | Les formules |
| Construire un vecteur vitesse | $\overrightarrow{M_iM_{i+1}} / \Delta t$, tangent à la trajectoire | Ce que la notion représente |
| Tracer un vecteur vitesse à l'échelle | longueur de la flèche = vitesse ÷ vitesse représentée par 1 cm | Exercice 1 |
| Estimer une vitesse instantanée | vitesse moyenne sur une durée très courte | Exemple travaillé |
| L'estimer plus précisément | intervalle centré : $(x(t + h) - x(t - h)) / (2h)$, avec $h$ petit | Exercice 4 |
| Comparer vitesse moyenne et vitesse atteinte | pente de la corde depuis le départ, pente de la tangente à la fin | Exercice 2 |
| Calculer une corde de cercle | $2 R \sin(\theta / 2)$, avec $R$ le rayon et $\theta$ l'angle au centre | Exercice 3 |
| Repérer des forces non compensées | $\Delta\vec{v} \neq \vec{0}$ : la flèche change de longueur ou de direction | Exercices 3 et 5 |
| Calculer une variation de vitesse | soustraire les coordonnées, puis prendre la longueur du vecteur obtenu | Exercice 5 |
| Trouver l'instant d'arrêt | tangente horizontale, sommet de la courbe | Exercice 6 |
| Respecter une vitesse limite | chercher l'instant où la vitesse l'atteint, puis la position à cet instant | Exercice 7 |

# Ressources et liens

## Sources du cours

- [T. Pardoen, *LEPL1201, cours 1 : Cinématique*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours1-cinematique.pdf) : preuves « La vitesse moyenne est la pente de la corde », « Vers quelle valeur se rapproche la vitesse moyenne » et « Ce que dit le vecteur vitesse approché ».
- [Arnaud Bodin, Niels Borne et Laura Desideri, *Dérivée d'une fonction*, Exo7](https://exo7.emath.fr/cours/ch_derivee.pdf) : preuve « Vers quelle valeur se rapproche la vitesse moyenne ».

## Vidéos et liens

- [Vidéo — Eric Menonville : vecteur vitesse, tracé et variation, Seconde](https://www.youtube.com/watch?v=nJx9M8NIsHs)
- [Vidéo — Eric Menonville : vitesse d'un système, Seconde](https://www.youtube.com/watch?v=c5pVyxZJx64)
- [Vidéo — Paul Olivier : comment tracer un vecteur vitesse, Seconde](https://www.youtube.com/watch?v=EAQyfzA4DQo)
- [Vidéos : le vecteur vitesse en Seconde (YouTube)](https://www.youtube.com/results?search_query=vecteur+vitesse+seconde+physique+chronophotographie)
- [Vidéos : vecteur variation de vitesse et principe d'inertie (YouTube)](https://www.youtube.com/results?search_query=vecteur+variation+de+vitesse+seconde)
- [Vidéos : tracer des vecteurs vitesse avec Python (YouTube)](https://www.youtube.com/results?search_query=python+vecteurs+vitesse+seconde+physique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
