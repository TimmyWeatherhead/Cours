---
titre: Vitesse instantanée et vecteur vitesse
niveau: debutant
classe: Seconde
tags: [seconde, vecteur vitesse, vitesse instantanée, chronophotographie, variation de vitesse, mouvement circulaire]
ordre: 2
resume: La vitesse instantanée s'obtient en calculant une vitesse moyenne sur une durée de plus en plus courte. Le vecteur vitesse, tangent à la trajectoire, se construit à partir de deux positions successives ; sa variation renseigne sur les forces.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [mouvements et vitesse moyenne](mouvements-vitesse-moyenne.md) (3ème) · outil maths : [repères et vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md), [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md) (en Première) · **Sert à** : [mouvement uniformément accéléré et chute libre](mrua-chute-libre.md) (1ère), [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md) (même classe)

# Ce que la notion représente

## Système, référentiel, point matériel

En Seconde, on précise les mots employés en 3ème. Le **système** est l'objet dont on étudie le mouvement ; lorsque sa taille et sa rotation n'importent pas, on le **modélise par un point** auquel on attribue toute sa masse.

Le **référentiel** est l'objet de référence par rapport auquel on décrit le mouvement ; à l'atelier, c'est le **référentiel terrestre**.

La position du point est repérée par ses coordonnées dans un repère lié au référentiel, par exemple l'abscisse $x$ le long d'une glissière.

::: facile
Le **système** est l'objet étudié.
Souvent, on le remplace par un point.
Le **référentiel** est l'objet de référence, souvent le sol.
On repère la position du point avec des coordonnées.
:::

## Le vecteur vitesse

La vitesse ne se réduit pas à un nombre : il faut aussi savoir **dans quelle direction** et **dans quel sens** le système se déplace. On la représente donc par un **vecteur vitesse** $\vec{v}$, qui a pour :

- **direction** la tangente à la trajectoire au point considéré ;
- **sens** celui du mouvement ;
- **valeur** la vitesse $v$, en m/s.

Sur une chronophotographie, où les positions $M_1, M_2, M_3, \dots$ sont relevées à intervalles de temps égaux $\Delta t$, on construit une **valeur approchée** du vecteur vitesse au point $M_i$ à partir du déplacement vers le point suivant :

$$\vec{v}_i \approx \frac{\overrightarrow{M_i M_{i+1}}}{\Delta t}$$

![Chronophotographie d'un chariot qui accélère en ligne droite : vecteurs vitesse tangents à la trajectoire, de plus en plus longs ; entre 1,5 s et 2,5 s, le vecteur variation de vitesse Δv vaut 0,4 m/s vers l'avant](img/vit-vecteurs.svg)

::: facile
La vitesse est une flèche : le **vecteur vitesse**.
Elle touche la trajectoire.
Elle montre le sens du mouvement.
Sa longueur donne la vitesse en m/s.
:::

## De la vitesse moyenne à la vitesse instantanée

La vitesse moyenne entre deux instants mélange tout ce qui s'est passé entre eux. Pour connaître la vitesse **à un instant précis**, celle qu'indiquerait un compteur, on calcule la vitesse moyenne sur une durée $\Delta t$ de plus en plus courte autour de cet instant. Les valeurs obtenues se stabilisent : leur limite est la **vitesse instantanée**.

Graphiquement, sur la courbe de la position $x$ en fonction du temps, la vitesse moyenne est la pente d'une **corde** reliant deux points de la courbe. Quand les deux instants se rapprochent, la corde tend vers la **tangente** à la courbe, et sa pente vers la vitesse instantanée.

::: facile
On veut la vitesse à 1 instant précis.
On mesure sur des durées de plus en plus courtes.
On obtient la **vitesse instantanée**.
C'est la vitesse d'un compteur.
:::

## La variation du vecteur vitesse

D'après le [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md), si les forces qui s'exercent sur un système se compensent, son vecteur vitesse ne varie pas. Inversement, dès que le vecteur vitesse change, **en valeur ou en direction**, les forces ne se compensent pas. On mesure ce changement par le **vecteur variation de vitesse** $\Delta\vec{v} = \vec{v}_{i+1} - \vec{v}_i$.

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

En Première, la limite de la vitesse moyenne prendra le nom de [dérivée](../../mathematiques/fil-1-linearite/derivation-vitesse.md), et la variation du vecteur vitesse sera reliée quantitativement aux forces par la [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md), dans l'étude du [mouvement uniformément accéléré](mrua-chute-libre.md).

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

> **Piège n°3** : croire qu'une vitesse de valeur constante implique des forces qui se compensent. Dans un mouvement circulaire uniforme, la valeur de la vitesse ne change pas, mais sa **direction** change : $\Delta\vec{v}$ n'est pas nul, et les forces ne se compensent pas (exercice 2).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le bras d'un manipulateur

La position du bras d'un manipulateur, le long de son axe, vaut $x(t) = 0{,}1\,(t^2 + t)$, avec $x$ en mètres et $t$ en secondes.

1. Calculer la vitesse moyenne du bras entre 0 s et 3 s.
2. Estimer sa vitesse instantanée à 3 s en calculant la vitesse moyenne entre 2,99 s et 3 s.
3. Le bras est-il plus rapide à la fin qu'en moyenne ? Pourquoi ?

**Solution**

1. $x(0) = 0$ m et $x(3) = 0{,}1 \times (9 + 3) = 1{,}2$ m, donc :

   $$v_{\text{moy}} = \frac{1{,}2 - 0}{3 - 0} = 0{,}4 \text{ m/s}$$

2. $x(2{,}99) = 0{,}1 \times (8{,}9401 + 2{,}99) = 1{,}19301$ m, donc :

   $$v(3) \approx \frac{1{,}2 - 1{,}19301}{0{,}01} = 0{,}699 \approx 0{,}7 \text{ m/s}$$

3. Oui : 0,7 m/s contre 0,4 m/s en moyenne. Le bras accélère, sa courbe $x(t)$ se redresse, et la tangente en 3 s est plus pentue que la corde.

::: demonstration

**Données.** $x(t) = 0{,}1 \, (t^2 + t)$, en mètres ; $t_1 = 0$ ; $t_2 = 3$ s ; $\Delta t = 0{,}01$ s.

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

**Conclusion.** $v_{\text{moy}} = 0{,}4$ m/s et $v(3) \approx 0{,}7$ m/s : à 3 s, le chariot va presque deux fois plus vite que sa vitesse moyenne.

:::

```python run
x = lambda t: 0.1 * (t**2 + t)
print(f"vitesse moyenne sur [0 ; 3] : {(x(3) - x(0)) / 3:.2f} m/s")
for dt in (1, 0.1, 0.01, 0.001):
    print(f"Δt = {dt} s : v(3) ≈ {(x(3) - x(3 - dt)) / dt:.4f} m/s")
```

![Courbe x(t) = 0,1 (t² + t) : corde de 0 à 3 s de pente 0,4 m/s ; tangente en 3 s de pente 0,7 m/s](img/vit-graphe-ex1.svg)

**Sur le graphe.**

- **Corde orange.** Elle relie l'origine au point (3 s ; 1,2 m) : sa pente est la vitesse moyenne, 0,4 m/s.
- **Tangente bleue.** En 3 s, elle est nettement plus pentue : 0,7 m/s.
- **Interprétation.** Plus la courbe est incurvée, plus l'écart entre vitesse moyenne et vitesse instantanée est grand.

## Exercice 2 — Un point d'un plateau tournant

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

**Étape 3, variation du vecteur vitesse.** $\vec{v}_1$ et $\vec{v}_2$ ont la même valeur $v$ et font entre eux l'angle $\theta$ ; le triangle formé par $\vec{v}_1$, $\vec{v}_2$ et $\Delta\vec{v}$ est isocèle :

$$\|\Delta\vec{v}\| = 2 \, v \sin \frac{\theta}{2} = 2 \times 1{,}035 \times \sin 15° \approx 0{,}54 \text{ m/s}$$

**Conclusion.** $\|\Delta\vec{v}\| \neq 0$ : la valeur de la vitesse est constante, mais le vecteur vitesse change.

:::

```python run
from math import sin, cos, radians, pi
R, dt, pas = 0.2, 0.1, radians(30)
corde = 2 * R * sin(pas / 2)
v = corde / dt
print(f"M1M2 = {corde:.4f} m ; v ≈ {v:.3f} m/s (valeur exacte : {pas / dt * R:.3f} m/s)")
v1 = (v, 0)                                  # tangent en haut du cercle
v2 = (v * cos(-pas), v * sin(-pas))          # tourné de 30° vers le bas
dv = (v2[0] - v1[0], v2[1] - v1[1])
print(f"Δv = ({dv[0]:.3f} ; {dv[1]:.3f}) m/s, de valeur {(dv[0]**2 + dv[1]**2) ** 0.5:.2f} m/s")
```

![Plateau tournant de rayon 0,2 m, une position toutes les 0,1 s, tous les 30° ; v1 et v2 tangents de même longueur ; placés depuis un même point, Δv est dirigé vers le centre ; v ≈ 1,04 m/s](img/vit-graphe-ex2.svg)

**Sur le schéma.**

- **Points.** Ils sont également espacés sur le cercle : la valeur de la vitesse est constante.
- **Vecteurs $\vec{v}_1$ et $\vec{v}_2$.** Tangents au cercle, ils ont la même longueur mais pas la même direction.
- **Vecteur orange.** Reportés à partir d'un même point, ils font apparaître $\Delta\vec{v}$, orienté vers le centre du plateau.
- **Interprétation.** Un mouvement de valeur constante n'est pas forcément un mouvement sans force.

## Exercice 3 — La table en fin de course (exercice pivot : usinage)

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

**Données.** $x(t) = 5 \, t - t^2$, en mm ; $\Delta t = 0{,}5$ s.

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

**Conclusion.** $x(t) \leq 6{,}25$ mm, avec égalité seulement pour $t = 2{,}5$ s : c'est la position d'arrêt.

:::

```python run
x = lambda t: 5 * t - t**2
ts = [0.5 * k for k in range(6)]
print("positions (mm) :", [x(t) for t in ts])
print("vitesses moyennes (mm/s) :", [(x(b) - x(a)) / 0.5 for a, b in zip(ts, ts[1:])])
dt = 0.001
for t in (0, 2, 2.5):
    print(f"v({t}) ≈ {(x(t + dt) - x(t - dt)) / (2 * dt):.3f} mm/s")
```

![Position de la table x(t) = 5 t − t² : la courbe monte jusqu'à 6,25 mm à 2,5 s, tangente horizontale ; tangentes de pente 5 mm/s en 0 et 1 mm/s en 2 s ; vitesses moyennes 4,5 ; 3,5 ; 2,5 ; 1,5 ; 0,5 mm/s](img/vit-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle est de moins en moins pentue.
- **Tangentes.** La verte, en 0 s, a une pente de 5 mm/s ; la violette, en 2 s, de 1 mm/s seulement ; l'orange, en 2,5 s, est horizontale.
- **Partie grise.** En pointillés, elle montre ce que ferait la table si on la laissait repartir en arrière.
- **Interprétation.** La symétrie de la courbe situe le sommet au milieu de $[0 \,;\, 5]$ : la table s'arrête à 2,5 s.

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
| Repérer des forces non compensées | $\Delta\vec{v} \neq \vec{0}$ | Exercice 2 |
| Trouver l'instant d'arrêt | tangente horizontale, sommet de la courbe | Exercice 3 |

# Ressources et liens

- [Vidéos : le vecteur vitesse en Seconde (YouTube)](https://www.youtube.com/results?search_query=vecteur+vitesse+seconde+physique+chronophotographie)
- [Vidéos : vecteur variation de vitesse et principe d'inertie (YouTube)](https://www.youtube.com/results?search_query=vecteur+variation+de+vitesse+seconde)
- [Vidéos : tracer des vecteurs vitesse avec Python (YouTube)](https://www.youtube.com/results?search_query=python+vecteurs+vitesse+seconde+physique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
