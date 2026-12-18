---
id: Timmy-PHY-MVT-MVIT-001
titre: Vitesse instantanée et vecteur vitesse
niveau: debutant
classe: Seconde
tags: [seconde, vecteur vitesse, vitesse instantanée, chronophotographie, variation de vitesse, mouvement circulaire]
ordre: 2
resume: La vitesse instantanée s'obtient en calculant une vitesse moyenne sur une durée de plus en plus courte. Le vecteur vitesse, tangent à la trajectoire, se construit à partir de deux positions successives ; sa variation renseigne sur les forces.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [mouvements et vitesse moyenne](mouvements-vitesse-moyenne.md) (3ème) · outil maths : [repères et vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md), [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md) (en Première) · **Sert à** : [mouvement uniformément accéléré et chute libre](mrua-chute-libre.md) (1ère), [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md) (même classe)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions » : décrire un mouvement, vecteur vitesse d'un point, mouvement rectiligne

# Ce que la notion représente

## Système, référentiel, point matériel

<!-- zone-niveau systeme-referentiel : 3ème → Seconde -->
::: niveau 3ème
Pour décrire un mouvement, on précise d'abord deux choses. Le **système** est l'objet dont on étudie le mouvement, par exemple le chariot de transfert de l'exemple travaillé. Le **référentiel** est l'objet par rapport auquel on décrit ce mouvement : ici, le sol de l'atelier. Le mouvement dépend de ce choix : par rapport au sol, le chariot avance ; par rapport à la pièce posée sur lui, il est immobile.

Pour simplifier, on suit un seul point du chariot, par exemple une marque peinte sur son flanc, comme si tout le chariot était concentré en ce point. Cette façon de faire, appelée « modéliser le système par un point », n'est pas au programme de 3e : elle sera présentée en Seconde.

On repère la position de ce point par la distance parcourue depuis le départ, le long de la glissière : le chariot de l'exemple travaillé est à 0,2 m du départ au bout de 1 s, et à 0,8 m au bout de 2 s. En Seconde, cette distance repérée le long d'un axe s'appellera l'**abscisse** $x$.
:::

::: niveau Seconde
En Seconde, on précise les mots employés en 3ème. Le **système** est l'objet dont on étudie le mouvement ; lorsque sa taille et sa rotation n'importent pas, on le **modélise par un point** auquel on attribue toute sa masse.

Le **référentiel** est l'objet de référence par rapport auquel on décrit le mouvement ; à l'atelier, c'est le **référentiel terrestre**.

La position du point est repérée par ses coordonnées dans un repère lié au référentiel, par exemple l'abscisse $x$ le long d'une glissière.
:::

::: facile
Le **système** est l'objet étudié.
Souvent, on le remplace par un point.
Le **référentiel** est l'objet de référence, souvent le sol.
On repère la position du point avec des coordonnées.
:::

## Le vecteur vitesse

<!-- zone-niveau vecteur-vitesse : 3ème → Seconde -->
::: niveau 3ème
La vitesse ne se réduit pas à un nombre. Au collège, on la décrit par trois informations :

- sa **direction** : la droite selon laquelle l'objet se déplace à cet instant ; sur une trajectoire courbe, c'est la droite qui touche la trajectoire en ce point sans la traverser ;
- son **sens** : vers où l'objet va sur cette droite ;
- sa **valeur** : la distance parcourue en une seconde, en m/s.

Exemple du cours (exercice 3) : une marque collée au bord d'un plateau tournant de rayon 0,2 m parcourt environ 0,104 m en 0,1 s. La valeur de sa vitesse vaut environ $0{,}104 \div 0{,}1 \approx 1{,}04$ m/s, et elle reste la même pendant tout le tour. Pourtant la vitesse change : sa direction tourne de 30° toutes les 0,1 s.

Pour montrer ces trois informations d'un seul coup, on dessine une flèche, comme pour une force : elle part du point, suit la direction du mouvement, pointe dans son sens, et sa longueur donne la valeur. En Seconde, cette flèche s'appellera le **vecteur vitesse** $\vec{v}$, et la droite qui touche la trajectoire, la **tangente** ; le vecteur vitesse n'est pas au programme de 3e.
:::

::: niveau Seconde
La vitesse ne se réduit pas à un nombre : il faut aussi savoir **dans quelle direction** et **dans quel sens** le système se déplace. On la représente donc par un **vecteur vitesse** $\vec{v}$, qui a pour :

- **direction** la tangente à la trajectoire au point considéré ;
- **sens** celui du mouvement ;
- **valeur** la vitesse $v$, en m/s.
:::

Sur une chronophotographie, où les positions $M_1, M_2, M_3, \dots$ sont relevées à intervalles de temps égaux $\Delta t$, on construit une **valeur approchée** du vecteur vitesse au point $M_i$ à partir du déplacement vers le point suivant :

$$\vec{v}_i \approx \frac{\overrightarrow{M_i M_{i+1}}}{\Delta t}$$

![Chronophotographie d'un chariot qui accélère en ligne droite : vecteurs vitesse tangents à la trajectoire, de plus en plus longs ; entre 1,5 s et 2,5 s, le vecteur variation de vitesse Δv vaut 0,4 m/s vers l'avant](img/vit-vecteurs.svg)

**Sur le dessin.** C'est le chariot de l'exemple travaillé, $x(t) = 0{,}2\,t^2$, photographié toutes les $\Delta t = 0{,}5$ s ($M_1$ à 0,5 s, $M_3$ à 1,5 s). Les flèches bleues donnent ses vitesses instantanées : 0,6 m/s à 1,5 s, 1 m/s à 2,5 s, 1,4 m/s à 3,5 s. La formule approchée donne un peu plus : en $M_3$, $M_3M_4 = 0{,}8 - 0{,}45 = 0{,}35$ m, donc :

$$v_3 \approx \frac{M_3M_4}{\Delta t} = \frac{0{,}35}{0{,}5} = 0{,}7 \text{ m/s}$$

Comme le chariot accélère, la vitesse moyenne vers le point suivant dépasse la vitesse au point de départ ; l'écart diminue quand $\Delta t$ diminue.

::: facile
La vitesse est une flèche : le **vecteur vitesse**.
Elle touche la trajectoire.
Elle montre le sens du mouvement.
Sa longueur donne la vitesse en m/s.
:::

## De la vitesse moyenne à la vitesse instantanée

<!-- zone-niveau vitesse-instantanee : 3ème → Seconde -->
::: niveau 3ème
En 3e, la vitesse moyenne est la distance parcourue divisée par la durée du parcours : $v = \dfrac{d}{\Delta t}$, avec $d$ en mètres et $\Delta t$ en secondes. Le chariot de l'exemple travaillé est à 0,2 m du départ à 1 s et à 0,8 m à 2 s : il parcourt $0{,}8 - 0{,}2 = 0{,}6$ m en 1 s, sa vitesse moyenne vaut $0{,}6 \div 1 = 0{,}6$ m/s.

Mais le chariot accélère : cette moyenne mélange le début de la seconde, plus lent, et la fin, plus rapide. Pour connaître sa vitesse **à l'instant** 2 s, celle qu'indiquerait un compteur, on refait le même calcul sur des durées de plus en plus courtes qui finissent à 2 s :

- entre 1,9 s et 2 s, le chariot parcourt $0{,}8 - 0{,}722 = 0{,}078$ m en 0,1 s, soit $0{,}078 \div 0{,}1 = 0{,}78$ m/s ;
- entre 1,99 s et 2 s, il parcourt 0,00798 m en 0,01 s, soit $0{,}00798 \div 0{,}01 = 0{,}798$ m/s.

Les résultats se rapprochent de 0,80 m/s : c'est la **vitesse instantanée** du chariot à 2 s. Cette notion n'est pas au programme de 3e : elle est étudiée à partir de la Seconde.

Sur le graphique de la distance en fonction du temps, la vitesse moyenne se lit sur le segment qui relie deux points de la courbe : c'est la hauteur dont il monte pour chaque seconde, 0,6 m par seconde entre 1 s et 2 s. Plus le segment est raide, plus la vitesse moyenne est grande. Quand les deux instants se rapprochent, le segment finit par se confondre avec la droite qui touche la courbe en 2 s, qui monte de 0,80 m par seconde. En Seconde, ce segment s'appellera une **corde**, cette droite la **tangente**, et la hauteur gagnée par seconde sa **pente**. Ces mots seront employés en Seconde de façon intuitive ; la tangente à une courbe ne sera définie précisément qu'en Première, en mathématiques.
:::

::: niveau Seconde
La vitesse moyenne entre deux instants mélange tout ce qui s'est passé entre eux. Pour connaître la vitesse **à un instant précis**, celle qu'indiquerait un compteur, on calcule la vitesse moyenne sur une durée $\Delta t$ de plus en plus courte autour de cet instant. Les valeurs obtenues se stabilisent : leur limite est la **vitesse instantanée**.

Graphiquement, sur la courbe de la position $x$ en fonction du temps, la vitesse moyenne est la pente d'une **corde** reliant deux points de la courbe. Quand les deux instants se rapprochent, la corde tend vers la **tangente** à la courbe, et sa pente vers la vitesse instantanée.
:::

::: facile
On veut la vitesse à 1 instant précis.
On mesure sur des durées de plus en plus courtes.
On obtient la **vitesse instantanée**.
C'est la vitesse d'un compteur.
:::

**Repère de programme.** En Seconde, on approche la vitesse instantanée par la vitesse moyenne entre deux instants voisins ; les mots « limite » et « tangente » y sont employés de façon intuitive. Leur définition mathématique, avec le nombre dérivé, vient en Première.

## La variation du vecteur vitesse

<!-- zone-niveau variation-vitesse : 3ème → Seconde -->
::: niveau 3ème
Chaque action d'un objet sur le système est modélisée par une **force**, avec une direction, un sens et une valeur en newtons (N). Quand les forces qui s'exercent sur un objet se compensent, sa vitesse ne change pas : ni sa valeur, ni sa direction, ni son sens. Inversement, dès que la vitesse change, **en valeur ou en direction**, les forces ne se compensent pas. Cette règle n'est pas au programme de 3e : elle sera énoncée en Seconde sous le nom de [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md).

Deux exemples du cours :

- le chariot de l'exemple travaillé roule à 0,6 m/s à 1,5 s et à 1,0 m/s à 2,5 s : sa vitesse a augmenté de $1{,}0 - 0{,}6 = 0{,}4$ m/s vers l'avant, donc la poussée qu'il reçoit n'est pas compensée ;
- la marque du plateau tournant garde une vitesse d'environ 1,04 m/s, mais sa direction tourne : les forces ne se compensent pas non plus, c'est le plateau qui la retient sur son cercle.

En Seconde, ce changement s'appellera la **variation du vecteur vitesse** ; on le représentera par une flèche, le **vecteur variation de vitesse** $\Delta\vec{v}$. En Première, on le reliera aux forces et à la masse.
:::

::: niveau Seconde
D'après le [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md), si les forces qui s'exercent sur un système se compensent, son vecteur vitesse ne varie pas. Inversement, dès que le vecteur vitesse change, **en valeur ou en direction**, les forces ne se compensent pas. On mesure ce changement par le **vecteur variation de vitesse** $\Delta\vec{v} = \vec{v}_{i+1} - \vec{v}_i$.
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
Les forces se compensent mal : la vitesse change.
La vitesse peut changer de valeur ou de direction.
:::

# Les formules

## Vitesse moyenne entre deux instants

Pour un mouvement rectiligne repéré par l'abscisse $x$ :

$$v_{\text{moy}} = \frac{x(t_2) - x(t_1)}{t_2 - t_1} = \frac{\Delta x}{\Delta t}$$

## Vitesse instantanée

On l'approche par la vitesse moyenne sur une durée $\Delta t$ très courte :

$$v(t) \approx \frac{x(t + \Delta t) - x(t)}{\Delta t}$$

L'approximation est d'autant meilleure que $\Delta t$ est petit. En Première, les mathématiques donneront à cette limite le nom de **nombre dérivé**.

**Ce que cela représente.**

- **Données.** Un chariot dont la position vaut $x(t) = 0{,}2\,t^2$, en mètres.
- **Méthode.** Pente de la corde : $v_{\text{moy}} = \Delta x / \Delta t$, sur des intervalles de plus en plus courts autour de 2 s.
- **Résultat.** Entre 1 s et 2 s, $v_{\text{moy}} = 0{,}6$ m/s ; sur 0,2 s autour de 2 s, $v_{\text{moy}} = 0{,}80$ m/s.
- **Interprétation.** La corde est alors presque confondue avec la tangente : 0,80 m/s est la vitesse instantanée à 2 s.

![Courbe x(t) = 0,2 t² : corde entre 1 s et 2 s de pente 0,6 m/s ; tangente en 2 s de pente 0,8 m/s ; avec Δt = 0,2 s, la vitesse moyenne vaut déjà 0,80 m/s](img/vit-corde.svg)

## Vecteur vitesse et vecteur variation de vitesse

$$\vec{v}_i \approx \frac{\overrightarrow{M_i M_{i+1}}}{\Delta t} \qquad \Delta\vec{v} = \vec{v}_{i+1} - \vec{v}_i$$

**Ce que cela représente.**

- **Données.** Deux positions successives $M_i$ et $M_{i+1}$, séparées par la durée $\Delta t$.
- **Méthode.** $\vec{v}_i = \overrightarrow{M_i M_{i+1}} / \Delta t$ et $\Delta\vec{v} = \vec{v}_{i+1} - \vec{v}_i$, construit à partir d'un même point.
- **Résultat.** $\vec{v}_i$ a la direction et le sens du déplacement, et pour valeur $v_i = M_i M_{i+1} / \Delta t$.
- **Interprétation.** Si $\Delta\vec{v}$ n'est pas nul, le mouvement n'est pas rectiligne uniforme.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $x(t)$ | abscisse du système à l'instant $t$, en m | position d'un chariot de transfert |
| $\Delta t$ | durée entre deux relevés, en s | 0,1 s entre deux images d'une caméra |
| $v_{\text{moy}}$ | vitesse moyenne sur un intervalle, en m/s | pente d'une corde de $x(t)$ |
| $v(t)$ | vitesse instantanée, en m/s | pente de la tangente à $x(t)$ |
| $\vec{v}$ | vecteur vitesse, tangent à la trajectoire | point de la périphérie d'un plateau |
| $\Delta\vec{v}$ | variation du vecteur vitesse | démarrage, freinage, virage |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Vitesse moyenne<br/>(3ème)"] --> I["Vitesse instantanée,<br/>vecteur vitesse (2nde)"]
    F["Principe d'inertie<br/>(2nde)"] --> I
    I --> A["Mouvement accéléré,<br/>chute libre (1ère)"]
    D["Dérivée<br/>(maths, 1ère)"] --> A
    A --> C["Cinématique<br/>(BUT)"]
```

En 3ème, la [vitesse moyenne](mouvements-vitesse-moyenne.md) résumait tout le trajet par un seul nombre. Ici, la vitesse devient une grandeur **instantanée** et **vectorielle**, et sa variation se relie aux forces par le [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md).

En Première, la limite de la vitesse moyenne prendra le nom de [dérivée](../../mathematiques/fil-1-linearite/derivation-vitesse.md), et la variation du vecteur vitesse sera reliée quantitativement aux forces par une forme approchée de la [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md), où intervient la masse. Le [mouvement uniformément accéléré](mrua-chute-libre.md) prolonge cette étude ; le **vecteur accélération**, lui, ne sera défini qu'en Terminale.

# Exemple travaillé

**Un chariot de transfert démarre sur sa glissière.** Sa position, mesurée par un codeur, vaut $x(t) = 0{,}2\,t^2$, avec $x$ en mètres et $t$ en secondes. On veut sa vitesse moyenne entre 1 s et 2 s, puis sa vitesse instantanée à 2 s, qui doit rester sous 1 m/s pour la sécurité.

**Étape 1, calculer les positions.**

$$x(1) = 0{,}2 \times 1^2 = 0{,}2 \text{ m} \qquad x(2) = 0{,}2 \times 2^2 = 0{,}8 \text{ m}$$

**Étape 2, calculer la vitesse moyenne entre 1 s et 2 s.**

$$v_{\text{moy}} = \frac{0{,}8 - 0{,}2}{2 - 1} = 0{,}6 \text{ m/s}$$

**Étape 3, approcher la vitesse instantanée à 2 s.** On calcule la vitesse moyenne sur $[2 - \Delta t \,;\, 2]$ pour des durées de plus en plus courtes. Pour $\Delta t = 0{,}1$ s :

$$v \approx \frac{x(2) - x(1{,}9)}{0{,}1} = \frac{0{,}8 - 0{,}722}{0{,}1} = 0{,}78 \text{ m/s}$$

Avec $\Delta t = 0{,}01$ s, on trouve 0,798 m/s : les valeurs se rapprochent de **0,80 m/s**.

**Étape 4, conclure.** La vitesse instantanée à 2 s vaut 0,80 m/s, inférieure à 1 m/s : le chariot respecte la consigne. La vitesse moyenne, 0,6 m/s, aurait sous-estimé la vitesse atteinte, parce que le chariot accélère.

![Courbe x(t) = 0,2 t² : corde de 1 s à 2 s (0,6 m/s) et tangente en 2 s (0,8 m/s) ; tableau des vitesses moyennes sur [2 − Δt ; 2] : 0,600 ; 0,700 ; 0,780 ; 0,798 m/s](img/vit-graphe-ex.svg)

**Sur le graphe.**

- **Corde orange.** De 1 s à 2 s, elle est moins pentue que la tangente bleue en 2 s : la courbe se redresse.
- **Tableau.** Les vitesses moyennes, calculées sur des intervalles de plus en plus courts, se rapprochent de 0,80 m/s, la pente de la tangente.
- **Interprétation.** Le chariot va de plus en plus vite ; un intervalle centré sur 2 s donne directement 0,80 m/s.

# Pièges classiques

> **Piège classique** : confondre vitesse moyenne et vitesse instantanée. Pour un mouvement accéléré, la vitesse moyenne sur un intervalle est inférieure à la vitesse atteinte à la fin de cet intervalle. Pour vérifier une vitesse maximale, c'est la vitesse instantanée qu'il faut calculer.

> **Piège n°2** : lire une position au lieu d'une vitesse. Sur la courbe $x(t)$, l'ordonnée est une **position** ; la vitesse est la **pente**. Un point d'ordonnée 0,8 m à 2 s ne signifie pas que le chariot va à 0,8 m/s : c'est une coïncidence de cet exemple.

> **Piège n°3** : croire qu'une vitesse de valeur constante implique des forces qui se compensent. Dans un mouvement circulaire uniforme, la valeur de la vitesse ne change pas, mais sa **direction** change : $\Delta\vec{v}$ n'est pas nul, et les forces ne se compensent pas (exercice 3).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Construire un vecteur vitesse

**Difficulté : 1/5**

**Énoncé.** Une caméra filme le coulisseau d'un vérin qui avance en ligne droite vers la droite. Deux positions successives $M_1$ et $M_2$, séparées de 0,05 s, sont distantes de 3 cm.

1. Calculer la valeur $v_1$ de la vitesse du coulisseau en $M_1$.
2. Avec l'échelle 1 cm pour 0,2 m/s, quelle longueur donner au vecteur $\vec{v}_1$ ?
3. Donner la direction et le sens de $\vec{v}_1$.

**Solution**

1. **Valeur.** $v_1 = M_1M_2 / \Delta t = 0{,}03 / 0{,}05 = 0{,}6$ m/s.
2. **Longueur.** $0{,}6 / 0{,}2 = 3$ cm.
3. **Direction et sens.** Celle de la droite $(M_1M_2)$, de $M_1$ vers $M_2$, c'est-à-dire vers la droite.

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
- **Flèche orange.** Le vecteur $\vec{v}_1$, tracé à partir de $M_1$ : 3 cm à l'échelle choisie.
- **Interprétation.** Pour un mouvement rectiligne, le vecteur vitesse est porté par la trajectoire elle-même.

## Exercice 2 — Le bras d'un manipulateur

**Difficulté : 2/5**

La position du bras d'un manipulateur, le long de son axe, vaut $x(t) = 0{,}1\,(t^2 + t)$, avec $x$ en mètres et $t$ en secondes.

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

**Raisonnement.** Démonstration directe : des données au résultat, par la définition de la vitesse moyenne, appliquée ensuite sur un intervalle très court.

**Étape 1, positions.**

$$x(0) = 0{,}1 \times (0^2 + 0) = 0 \qquad x(3) = 0{,}1 \times (3^2 + 3) = 1{,}2 \text{ m}$$

**Étape 2, vitesse moyenne** sur $[t_1 \,;\, t_2]$ :

$$v_{\text{moy}} = \frac{x(t_2) - x(t_1)}{t_2 - t_1} = \frac{1{,}2 - 0}{3 - 0} = 0{,}4 \text{ m/s}$$

**Étape 3, vitesse instantanée approchée** en $t_2$.

:::: calcul Vitesse instantanée à 3 s
- [3] On prend la vitesse moyenne sur un intervalle très court, qui finit en $t_2$ :

  $$v(t_2) \approx \frac{x(t_2) - x(t_2 - \Delta t)}{\Delta t}$$

- [4] On calcule la position juste avant, en remplaçant $t$ par $2{,}99$ dans $x(t) = 0{,}1 \, (t^2 + t)$ :

  $$x(2{,}99) = 0{,}1 \times (8{,}9401 + 2{,}99) = 0{,}1 \times 11{,}9301 = 1{,}19301 \text{ m}$$

- [4] Le déplacement pendant les dernières 0,01 s vaut $1{,}2 - 1{,}19301 = 0{,}00699$ m.
- [1] La vitesse instantanée à 3 s vaut environ :

  $$v(3) \approx \frac{0{,}00699}{0{,}01} = 0{,}699 \text{ m/s}$$

::::

**Conclusion.** $v_{\text{moy}} = 0{,}4$ m/s et $v(3) \approx 0{,}7$ m/s. Leur rapport vaut :

$$\frac{v(3)}{v_{\text{moy}}} \approx \frac{0{,}7}{0{,}4} \approx 1{,}75$$

À 3 s, le bras va environ 1,75 fois plus vite que sa vitesse moyenne.

:::

```python run
def position(t):
    """Position of the arm, in m, at time t in s."""
    return 0.1 * (t**2 + t)


T_START = 0  # s
T_END = 3  # s

mean_speed = (position(T_END) - position(T_START)) / (T_END - T_START)
print(f"vitesse moyenne sur [0 ; 3] : {mean_speed:.2f} m/s")
for dt in (1, 0.1, 0.01, 0.001):
    speed = (position(T_END) - position(T_END - dt)) / dt
    print(f"Δt = {dt} s : v(3) ≈ {speed:.4f} m/s")
```

![Courbe x(t) = 0,1 (t² + t) : corde de 0 à 3 s de pente 0,4 m/s ; tangente en 3 s de pente 0,7 m/s](img/vit-graphe-ex1.svg)

**Sur le graphe.**

- **Corde orange.** Elle relie l'origine au point (3 s ; 1,2 m) : sa pente est la vitesse moyenne, 0,4 m/s.
- **Tangente bleue.** En 3 s, elle est nettement plus pentue : 0,7 m/s.
- **Interprétation.** Plus la courbe est incurvée, plus l'écart entre vitesse moyenne et vitesse instantanée est grand.

## Exercice 3 — Un point d'un plateau tournant

**Difficulté : 3/5**

Une caméra filme un repère collé au bord d'un plateau de rayon 0,2 m qui tourne régulièrement. Les positions sont relevées toutes les 0,1 s ; deux positions successives sont séparées d'un angle de 30°.

1. Calculer la longueur $M_1M_2$ entre deux positions successives.
2. En déduire la valeur approchée de la vitesse du repère.
3. Représenter les vecteurs vitesse $\vec{v}_1$ et $\vec{v}_2$. Ont-ils la même valeur ? La même direction ?
4. Que peut-on dire des forces qui s'exercent sur le repère ?

**Solution**

1. $M_1$, $M_2$ et le centre $O$ forment un triangle isocèle de sommet $O$, d'angle 30° et de côtés 0,2 m. La corde vaut :

   $$M_1M_2 = 2 \times 0{,}2 \times \sin 15° \approx 0{,}104 \text{ m}$$

2. La valeur approchée de la vitesse est :

   $$v \approx \frac{0{,}104}{0{,}1} = 1{,}04 \text{ m/s}$$

3. Les positions sont régulièrement espacées sur le cercle : les vecteurs vitesse ont tous la même valeur. Mais ils sont tangents au cercle, donc leur direction tourne de 30° d'une position à la suivante.

4. La direction du vecteur vitesse change, donc $\Delta\vec{v} \neq \vec{0}$ : d'après le principe d'inertie, les forces qui s'exercent sur le repère **ne se compensent pas**. Le vecteur $\Delta\vec{v}$ est dirigé vers le centre du plateau ; c'est le plateau qui retient le repère sur sa trajectoire circulaire.

::: demonstration

**Données.** $R = 0{,}2$ m ; angle entre deux positions $\theta = 30°$ ; $\Delta t = 0{,}1$ s.

**On cherche.** La corde $M_1M_2$, la valeur approchée $v$ de la vitesse, et la variation $\Delta\vec{v}$ du vecteur vitesse.

**Raisonnement.** Démonstration directe : des données au résultat, par le sinus dans un triangle rectangle, puis le principe d'inertie.

**Étape 1, corde.** Dans le triangle isocèle $OM_1M_2$, la hauteur issue de $O$ coupe l'angle $\theta$ en deux.

:::: calcul Longueur de la corde
- [3] Dans le triangle rectangle formé par $O$, $M_1$ et le pied $H$ de la hauteur, le sinus de l'angle en $O$ est le côté opposé sur l'hypoténuse.
- [4] L'angle en $O$ vaut $\dfrac{\theta}{2}$, l'hypoténuse $OM_1 = R$ et le côté opposé $M_1H = \dfrac{M_1M_2}{2}$ :

  $$\sin \frac{\theta}{2} = \frac{M_1H}{OM_1} = \frac{M_1M_2 / 2}{R}$$

- [4] On multiplie les deux membres par $2 \, R$.
- [2] La corde s'écrit :

  $$M_1M_2 = 2 \, R \sin \frac{\theta}{2}$$

- [1] Application numérique :

  $$M_1M_2 = 2 \times 0{,}2 \times \sin 15° \approx 0{,}1035 \text{ m}$$

::::

**Étape 2, vitesse approchée.**

$$v \approx \frac{M_1M_2}{\Delta t} = \frac{0{,}1035}{0{,}1} \approx 1{,}035 \text{ m/s}$$

**Étape 3, variation du vecteur vitesse.** $\vec{v}_1$ et $\vec{v}_2$ ont la même valeur $v$ et font entre eux l'angle $\theta$ ; le triangle formé par $\vec{v}_1$, $\vec{v}_2$ et $\Delta\vec{v}$ est isocèle. Le même calcul qu'à l'étape 1, avec $v$ à la place de $R$, donne :

$$\|\Delta\vec{v}\| = 2 \, v \sin \frac{\theta}{2} = 2 \times 1{,}035 \times \sin 15° \approx 0{,}54 \text{ m/s}$$

**Conclusion.** $\|\Delta\vec{v}\| \approx 0{,}54$ m/s, donc $\Delta\vec{v} \neq \vec{0}$ : la valeur de la vitesse est constante, mais le vecteur vitesse change. D'après le principe d'inertie, les forces qui s'exercent sur le repère ne se compensent pas.

:::

```python run
from math import cos, hypot, radians, sin

RADIUS = 0.2  # m
TIME_STEP = 0.1  # s
ANGLE_STEP = radians(30)  # angle between two successive positions

chord = 2 * RADIUS * sin(ANGLE_STEP / 2)
speed = chord / TIME_STEP
arc_speed = ANGLE_STEP * RADIUS / TIME_STEP  # length of the arc over the duration
print(f"M1M2 = {chord:.4f} m ; v ≈ {speed:.3f} m/s (valeur exacte : {arc_speed:.3f} m/s)")

v1 = (speed, 0)  # tangent at the top of the circle
v2 = (speed * cos(-ANGLE_STEP), speed * sin(-ANGLE_STEP))  # turned 30° downwards
dv = (v2[0] - v1[0], v2[1] - v1[1])
dv_value = hypot(dv[0], dv[1])
print(f"Δv = ({dv[0]:.3f} ; {dv[1]:.3f}) m/s, de valeur {dv_value:.2f} m/s")
```

![Plateau tournant de rayon 0,2 m, une position toutes les 0,1 s, tous les 30° ; v1 et v2 tangents de même longueur ; placés depuis un même point, Δv est dirigé vers le centre ; v ≈ 1,04 m/s](img/vit-graphe-ex2.svg)

**Sur le schéma.**

- **Points.** Ils sont également espacés sur le cercle : la valeur de la vitesse est constante.
- **Vecteurs $\vec{v}_1$ et $\vec{v}_2$.** Tangents au cercle, ils ont la même longueur mais pas la même direction.
- **Vecteur orange.** Reportés à partir d'un même point, ils font apparaître $\Delta\vec{v}$, orienté vers le centre du plateau.
- **Interprétation.** Un mouvement de valeur constante n'est pas forcément un mouvement sans force.

## Exercice 4 — Un convoyeur qui démarre

**Difficulté : 3/5**

**Énoncé.** Au démarrage, la position d'un carton posé sur un convoyeur vaut $x(t) = 0{,}05\,t^2$, avec $x$ en mètres et $t$ en secondes.

1. Calculer la vitesse moyenne du carton entre 0 et 4 s.
2. Estimer sa vitesse instantanée à 4 s par la vitesse moyenne entre 3,9 s et 4,1 s.
3. Comparer les deux résultats et expliquer l'écart.

**Solution**

1. **Vitesse moyenne.** $x(4) = 0{,}05 \times 16 = 0{,}8$ m, donc $v_{\text{moy}} = 0{,}8 / 4 = 0{,}2$ m/s.
2. **Vitesse instantanée.** $x(4{,}1) = 0{,}8405$ m et $x(3{,}9) = 0{,}7605$ m, donc $v(4) \approx 0{,}08 / 0{,}2 = 0{,}4$ m/s.
3. **Comparaison.** La vitesse atteinte à 4 s est le double de la vitesse moyenne : le carton accélère, il va de plus en plus vite.

::: demonstration

**Données.** $x(t) = 0{,}05\,t^2$ ; intervalles $[0 \,;\, 4]$ et $[3{,}9 \,;\, 4{,}1]$.

**On cherche.** La vitesse moyenne sur 4 s et la vitesse instantanée à 4 s.

**Raisonnement.** Démonstration directe : la vitesse moyenne est la pente d'une corde ; sur un intervalle très court autour de 4 s, elle approche la vitesse instantanée.

**Étape 1, la vitesse moyenne.**

$$v_{\text{moy}} = \frac{x(4) - x(0)}{4 - 0} = \frac{0{,}8 - 0}{4} = 0{,}2 \text{ m/s}$$

**Étape 2, les positions autour de 4 s.** $x(4{,}1) = 0{,}05 \times 16{,}81 = 0{,}8405$ m et $x(3{,}9) = 0{,}05 \times 15{,}21 = 0{,}7605$ m.

**Étape 3, la vitesse instantanée.**

$$v(4) \approx \frac{0{,}84050 - 0{,}76050}{4{,}1 - 3{,}9} = \frac{0{,}08}{0{,}2} = 0{,}4 \text{ m/s}$$

**Conclusion.** Le carton passe à 0,4 m/s à 4 s, alors que sa vitesse moyenne sur 4 s n'est que de 0,2 m/s.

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
instant_speed = (position(TIME_S + HALF_STEP_S) - position(TIME_S - HALF_STEP_S)) / (2 * HALF_STEP_S)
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

**Énoncé.** Un véhicule autoguidé roule à la vitesse constante de 1 m/s. Il prend un virage d'un quart de tour : avant le virage, il roule vers l'est ; après, vers le nord. On prend un repère orthonormé, $\vec{i}$ vers l'est et $\vec{j}$ vers le nord.

1. Donner les coordonnées du vecteur vitesse $\vec{v}_1$ avant le virage, puis $\vec{v}_2$ après.
2. Calculer les coordonnées et la valeur du vecteur variation de vitesse $\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$.
3. La valeur de la vitesse n'a pas changé. Les forces qui s'exercent sur le véhicule se compensent-elles pendant le virage ?

**Solution**

1. **Vecteurs.** $\vec{v}_1\,(1 \,;\, 0)$ et $\vec{v}_2\,(0 \,;\, 1)$, en m/s.
2. **Variation.** $\Delta\vec{v}\,(-1 \,;\, 1)$, de valeur $\sqrt{2} \approx 1{,}41$ m/s, dirigée vers le nord-ouest, c'est-à-dire vers l'intérieur du virage.
3. **Forces.** Non : $\Delta\vec{v}$ n'est pas nul, car la direction de la vitesse a changé. Les forces ne se compensent pas ; leur somme est orientée vers l'intérieur du virage.

::: demonstration

**Données.** Vitesse de valeur 1 m/s, vers l'est puis vers le nord ; repère $(\vec{i}, \vec{j})$ orthonormé.

**On cherche.** $\Delta\vec{v}$, sa valeur, puis la conclusion sur les forces.

**Raisonnement.** Démonstration directe : on soustrait les coordonnées des deux vecteurs, puis on applique le principe d'inertie par contraposée.

**Étape 1, les coordonnées.** $\vec{v}_1 = 1\,\vec{i}$, soit $(1 \,;\, 0)$ ; $\vec{v}_2 = 1\,\vec{j}$, soit $(0 \,;\, 1)$.

**Étape 2, la différence.** On soustrait coordonnée par coordonnée :

$$\Delta\vec{v}\,(0 - 1 \,;\, 1 - 0) = (-1 \,;\, 1)$$

**Étape 3, la valeur.** Dans un repère orthonormé :

$$\Delta v = \sqrt{(-1)^2 + 1^2} = \sqrt{2} \approx 1{,}41 \text{ m/s}$$

**Étape 4, les forces.** D'après le principe d'inertie, si les forces se compensaient, le vecteur vitesse resterait constant. Il change, donc elles ne se compensent pas.

**Conclusion.** Pendant le virage, $\Delta\vec{v}$ vaut environ 1,41 m/s vers l'intérieur : les forces ne se compensent pas, bien que la valeur de la vitesse reste 1 m/s.

:::

```python run
from math import hypot

SPEED_BEFORE = (1, 0)   # m/s, towards the east
SPEED_AFTER = (0, 1)    # m/s, towards the north


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


delta = (SPEED_AFTER[0] - SPEED_BEFORE[0], SPEED_AFTER[1] - SPEED_BEFORE[1])
print(f"Δv = ({delta[0]} ; {delta[1]}) m/s")
print(f"valeur : {fr(hypot(*delta))} m/s")
print(f"valeurs de v avant et après : {fr(hypot(*SPEED_BEFORE), 0)} et {fr(hypot(*SPEED_AFTER), 0)} m/s")
```

![Exercice 5 : véhicule autoguidé dans un virage d'un quart de tour ; vitesse v1 de 1 m/s vers l'est avant, v2 de 1 m/s vers le nord après ; construction Δv = v2 − v1 = (−1 ; 1), de valeur 1,41 m/s, dirigée vers l'intérieur du virage](img/vit-virage.svg)

**Sur le schéma.**

- **À gauche, la trajectoire.** Le vecteur $\vec{v}_1$ avant le virage, $\vec{v}_2$ après, tous deux tangents à la trajectoire.
- **À droite, la construction.** $\vec{v}_1$ et $\vec{v}_2$ partent du même point ; $\Delta\vec{v}$ va de l'extrémité de $\vec{v}_1$ à celle de $\vec{v}_2$.
- **Interprétation.** $\Delta\vec{v}$ pointe vers l'intérieur du virage : c'est là que tire la somme des forces.

## Exercice 6 — La table en fin de course

**Difficulté : 4/5**

En fin de course, la table d'une fraiseuse à commande numérique ralentit avant la butée. Sa position, comptée à partir du début du ralentissement, vaut $x(t) = 5t - t^2$, avec $x$ en millimètres et $t$ en secondes.

![Table de fraiseuse portant une pièce sur sa glissière, en approche de la butée de fin de course ; x compté en millimètres à partir du début du ralentissement](img/vit-montage.svg)

1. Calculer les positions de la table toutes les 0,5 s, de 0 s à 2,5 s.
2. Calculer les vitesses moyennes sur chaque intervalle de 0,5 s. Comment évoluent-elles ?
3. Calculer $x(5)$. En utilisant la symétrie de la courbe, en déduire l'instant où la table s'arrête et la position d'arrêt.
4. La butée est placée à 7 mm. La table la touche-t-elle ?

**Solution**

1. $x(0) = 0$ ; $x(0{,}5) = 2{,}25$ ; $x(1) = 4$ ; $x(1{,}5) = 5{,}25$ ; $x(2) = 6$ ; $x(2{,}5) = 6{,}25$ (en mm).

2. Les vitesses moyennes valent successivement 4,5 ; 3,5 ; 2,5 ; 1,5 et 0,5 mm/s : elles diminuent de 1 mm/s toutes les 0,5 s. Le mouvement est ralenti, et régulièrement ralenti.

3. $x(5) = 25 - 25 = 0$ : la courbe repasse par 0 à 5 s.
   - Une courbe de la forme $5t - t^2$ est une parabole symétrique par rapport à la droite $t = 2{,}5$ s, milieu de $[0 \,;\, 5]$.
   - Son sommet est donc atteint à 2,5 s : la tangente y est horizontale, la vitesse est nulle.
   - La table s'arrête à **2,5 s**, en $x = 6{,}25$ mm. Après 2,5 s, la commande numérique bloque l'axe : la partie symétrique n'est pas parcourue.

4. $6{,}25 < 7$ : la table s'arrête 0,75 mm avant la butée.

::: demonstration

**Données.** $x(t) = 5 \, t - t^2$, en mm ; $\Delta t = 0{,}5$ s ; butée à 7 mm.

**On cherche.** Les positions et les vitesses moyennes toutes les 0,5 s, puis l'instant et la position d'arrêt, comparée à la butée.

**Raisonnement.** Démonstration directe : des données au résultat, par la définition de la vitesse moyenne, puis un calcul algébrique et le signe d'un carré.

**Étape 1, positions.**

$$x(0{,}5) = 2{,}25 \qquad x(1) = 4 \qquad x(1{,}5) = 5{,}25 \qquad x(2) = 6 \qquad x(2{,}5) = 6{,}25$$

**Étape 2, vitesses moyennes** sur chaque intervalle :

$$v_{\text{moy}} = \frac{x(t + \Delta t) - x(t)}{\Delta t}$$

Application numérique :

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

**Conclusion.** $x(t) \leq 6{,}25$ mm, avec égalité seulement pour $t = 2{,}5$ s : la table s'arrête à 2,5 s, en $x = 6{,}25$ mm. Or $6{,}25 < 7$, donc elle ne touche pas la butée : elle s'arrête $7 - 6{,}25 = 0{,}75$ mm avant.

:::

```python run
def position(t):
    """Position of the table, in mm, at time t in s."""
    return 5 * t - t**2


TIME_STEP = 0.5  # s, between two positions
STEP_COUNT = 5  # from 0 s to 2.5 s
SMALL_STEP = 0.001  # s, to estimate an instantaneous speed

times = [TIME_STEP * k for k in range(STEP_COUNT + 1)]
positions = [position(t) for t in times]
print("positions (mm) :", positions)
mean_speeds = [(position(end) - position(start)) / TIME_STEP
               for start, end in zip(times, times[1:])]
print("vitesses moyennes (mm/s) :", mean_speeds)
for t in (0, 2, 2.5):
    speed = (position(t + SMALL_STEP) - position(t - SMALL_STEP)) / (2 * SMALL_STEP)
    shown_speed = round(speed, 3) + 0.0  # + 0.0 turns -0.0 into 0.0
    print(f"v({t}) ≈ {shown_speed:.3f} mm/s")
```

![Position de la table x(t) = 5 t − t² : la courbe monte jusqu'à 6,25 mm à 2,5 s, tangente horizontale ; tangentes de pente 5 mm/s en 0 et 1 mm/s en 2 s ; vitesses moyennes 4,5 ; 3,5 ; 2,5 ; 1,5 ; 0,5 mm/s](img/vit-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle est de moins en moins pentue.
- **Tangentes.** La verte, en 0 s, a une pente de 5 mm/s ; la violette, en 2 s, de 1 mm/s seulement ; l'orange, en 2,5 s, est horizontale.
- **Partie grise.** En pointillés, elle montre ce que ferait la table si on la laissait repartir en arrière.
- **Interprétation.** La symétrie de la courbe situe le sommet au milieu de $[0 \,;\, 5]$ : la table s'arrête à 2,5 s.

## Exercice 7 — Placer le point de prise d'un robot (exercice pivot : régler la prise)

**Difficulté : 5/5**

**Énoncé.** En fin de ligne, un convoyeur ralentit jusqu'à l'arrêt. Une caméra suit une pièce ; à partir du début du ralentissement, sa position vaut $x(t) = 1{,}2\,t - 0{,}2\,t^2$, avec $x$ en mètres et $t$ en secondes. Un robot doit saisir la pièce au vol : sa pince n'accepte pas une pièce qui passe à plus de 0,5 m/s. On veut placer le point de prise le plus tôt possible le long du convoyeur.

![Exercice 7 : convoyeur qui ralentit en fin de ligne ; x compté à partir du début du ralentissement ; une caméra suit la pièce ; le robot la saisit au vol si elle passe à 0,5 m/s au plus](img/vit-prise.svg)

**Rappel.** [Une fonction du second degré](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) a pour courbe une parabole ; elle est symétrique par rapport à la verticale qui passe par son sommet.

**Rappel.** [Une boucle « pour »](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md) répète le même calcul pour chaque valeur d'une liste : elle remplit un tableau de valeurs.

1. Calculer $x(0)$ et $x(6)$. En déduire l'instant et la position où la pièce s'arrête.
2. Estimer la vitesse de la pièce à 1,5 s, 1,75 s et 2 s, par la vitesse moyenne sur un intervalle de 0,1 s centré sur chaque instant.
3. À partir de quel instant la pièce passe-t-elle à 0,5 m/s au plus ? Où est-elle alors ?
4. Placer le point de prise.

**Solution**

1. **Arrêt.** $x(0) = 0$ et $x(6) = 7{,}2 - 7{,}2 = 0$. La parabole est symétrique par rapport à $t = 3$ s : son sommet, où la tangente est horizontale, est en $t = 3$ s, et $x(3) = 1{,}8$ m. La pièce s'arrête à 1,8 m.
2. **Vitesses.** Environ 0,6 m/s à 1,5 s, 0,5 m/s à 1,75 s et 0,4 m/s à 2 s : la pièce ralentit régulièrement.
3. **Seuil.** La vitesse descend à 0,5 m/s à 1,75 s ; la pièce est alors en $x(1{,}75) \approx 1{,}49$ m.
4. **Point de prise.** Un point placé à 1,5 m est atteint juste après 1,75 s, à environ 0,49 m/s.

**Décision : placer le point de prise du robot à 1,5 m du début du ralentissement, où la pièce passe à environ 0,49 m/s.**

::: demonstration

**Données.** $x(t) = 1{,}2\,t - 0{,}2\,t^2$ ; vitesse limite de la pince 0,5 m/s ; intervalles de 0,1 s centrés.

**On cherche.** L'arrêt de la pièce, sa vitesse à trois instants, puis le point de prise.

**Raisonnement.** Démonstration directe : on utilise la symétrie de la parabole pour trouver l'arrêt, puis des vitesses moyennes sur des intervalles courts pour approcher les vitesses instantanées.

**Étape 1, l'arrêt.** $x(0) = 0$ et $x(6) = 1{,}2 \times 6 - 0{,}2 \times 36 = 0$. Le sommet est au milieu de $[0 \,;\, 6]$, en $t = 3$ s :

$$x(3) = 1{,}2 \times 3 - 0{,}2 \times 9 = 3{,}6 - 1{,}8 = 1{,}8 \text{ m}$$

**Étape 2, la vitesse à 1,75 s.** $x(1{,}8) = 2{,}16 - 0{,}648 = 1{,}512$ m et $x(1{,}7) = 2{,}04 - 0{,}578 = 1{,}462$ m :

$$v(1{,}75) \approx \frac{1{,}512 - 1{,}462}{0{,}1} = 0{,}5 \text{ m/s}$$

Les mêmes calculs donnent environ 0,6 m/s à 1,5 s et 0,4 m/s à 2 s.

**Étape 3, la position au seuil.** $x(1{,}75) = 2{,}1 - 0{,}6125 = 1{,}4875 \approx 1{,}49$ m.

**Étape 4, le point de prise.** La vitesse diminue avec le temps, donc au-delà de 1,49 m la pièce passe à moins de 0,5 m/s. À 1,5 m, elle passe à environ 0,49 m/s.

**Conclusion.** Le point de prise le plus tôt possible est à 1,49 m environ ; on le place à 1,5 m, avant l'arrêt à 1,8 m.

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
    return (position(time + HALF_STEP_S) - position(time - HALF_STEP_S)) / (2 * HALF_STEP_S)


print(f"arrêt : x(3) = {fr(position(STOP_TIME_S), 1)} m")
for time in TIMES_S:
    print(f"t = {fr(time)} s : x = {fr(position(time), 3)} m, v ≈ {fr(speed(time))} m/s")
time = 0
while position(time) < PICK_POINT_M:
    time += SEARCH_STEP_S
print(f"au point de prise ({fr(PICK_POINT_M, 1)} m) : t ≈ {fr(time)} s, v ≈ {fr(speed(time))} m/s")
```

![Exercice 7 : position de la pièce x(t) = 1,2 t − 0,2 t² ; parabole de sommet (3 s ; 1,8 m), arrêt de la pièce ; vitesses estimées 0,6 m/s à 1,5 s, 0,5 m/s à 1,75 s, 0,4 m/s à 2 s ; au-delà de 1,49 m la pièce passe sous 0,5 m/s ; point de prise à 1,5 m](img/vit-prise-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La position de la pièce ; elle s'aplatit jusqu'au sommet, à 1,8 m, où la pièce s'arrête.
- **Tangentes.** Leur pente est la vitesse : 0,6 m/s à 1,5 s, 0,5 m/s à 1,75 s, 0,4 m/s à 2 s.
- **Bande verte.** Au-dessus de 1,49 m, la pièce passe à moins de 0,5 m/s : la pince peut la saisir.
- **Point orange.** Le point de prise retenu, à 1,5 m.
- **Interprétation.** Plus on prend tard, plus la pièce est lente, mais moins il reste de convoyeur avant l'arrêt : 1,5 m concilie les deux.

# Ce qu'il faut retenir

- Le vecteur vitesse est tangent à la trajectoire, orienté dans le sens du mouvement ; on l'approche à partir de deux positions successives.
  - $\boldsymbol{\vec{v}_i \approx \dfrac{\overrightarrow{M_iM_{i+1}}}{\Delta t}}$
- La vitesse instantanée est la limite de la vitesse moyenne sur une durée de plus en plus courte : c'est la pente de la tangente à la courbe $x(t)$.
  - $\boldsymbol{v(t) \approx \dfrac{x(t + \Delta t) - x(t)}{\Delta t}}$
- Un vecteur vitesse qui varie, en valeur ou en direction, signale des forces qui ne se compensent pas.
  - $\boldsymbol{\Delta\vec{v} = \vec{v}_{i+1} - \vec{v}_i}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Construire un vecteur vitesse | $\overrightarrow{M_iM_{i+1}} / \Delta t$, tangent à la trajectoire | Ce que la notion représente |
| Calculer une vitesse moyenne | $\Delta x / \Delta t$, pente d'une corde | Les formules |
| Estimer une vitesse instantanée | vitesse moyenne sur une durée très courte | Exemple travaillé |
| Tracer un vecteur vitesse à l'échelle | $v = M_1M_2 / \Delta t$, puis longueur = $v$ / échelle | Exercice 1 |
| Comparer vitesse moyenne et vitesse atteinte | corde sur $[0 \,;\, t]$, intervalle court centré en $t$ | Exercice 2 |
| Repérer des forces non compensées | $\Delta\vec{v} \neq \vec{0}$ | Exercice 3 |
| Estimer une vitesse instantanée | $v(t) \approx \dfrac{x(t + h) - x(t - h)}{2h}$ | Exercice 4 |
| Calculer une variation de vitesse dans un virage | $\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$ en coordonnées | Exercice 5 |
| Trouver l'instant d'arrêt | tangente horizontale, sommet de la courbe | Exercice 6 |
| Choisir un point de prise au vol | vitesse sous la limite, avant l'arrêt | Exercice 7 |

# Ressources et liens

- [Vidéos : le vecteur vitesse en Seconde (YouTube)](https://www.youtube.com/results?search_query=vecteur+vitesse+seconde+physique+chronophotographie)
- [Vidéos : vecteur variation de vitesse et principe d'inertie (YouTube)](https://www.youtube.com/results?search_query=vecteur+variation+de+vitesse+seconde)
- [Vidéos : tracer des vecteurs vitesse avec Python (YouTube)](https://www.youtube.com/results?search_query=python+vecteurs+vitesse+seconde+physique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
