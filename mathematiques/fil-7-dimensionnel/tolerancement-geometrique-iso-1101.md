---
titre: Tolérancement géométrique : les zones de tolérance ISO 1101
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, ISO 1101, tolérance géométrique, zone de tolérance, références, perpendicularité, coaxialité, position]
ordre: 6
resume: Une cote ne dit pas tout. Une pièce aux cotes justes peut être inutilisable si un alésage penche ou si deux alésages ne sont pas alignés. La norme ISO 1101 ajoute des zones de tolérance, définies par rapport à des références, dans lesquelles un axe ou une surface réelle doit rester.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [tolérances et cotes limites](tolerances-cotes-limites.md) (Seconde) · [chaînes de cotes](chaine-de-cotes-extremes-rss.md) (Tle) · [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) (fil 2) · [trigonométrie dans le triangle](../fil-3-trigonometrie/trigonometrie-triangle.md) (fil 3) · **Sert à** : [état de surface](etat-surface-rugosite.md), [contrôle géométrique sur MMT](controle-geometrique-mmt.md) (BUT)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · géométrie dans l'espace : droites et plans, orthogonalité d'une droite et d'un plan, repère orthonormé, distance entre deux points, produit scalaire ; la tangente d'un angle aigu est au programme du cycle 4 · la norme ISO 1101 est un repère technique de l'atelier, hors programme

# Ce que la notion représente

## Des cotes justes, une pièce inutilisable

Un carter de réducteur porte deux alésages Ø 50 H7 dans lesquels tourne un arbre. Les deux alésages peuvent avoir le bon diamètre et pourtant ne pas être alignés. L'arbre, forcé de passer dans les deux, fléchit, et les roulements s'usent en quelques heures.

La [cote](tolerances-cotes-limites.md) contrôle la **taille** ; elle ne dit rien de l'**orientation**, de la **position** ou de la **forme**.

::: facile
Un carter a 2 trous pour un arbre.
Les 2 trous ont le bon diamètre.
Pourtant, ils peuvent être mal alignés.
Alors l'arbre tourne mal.
Les diamètres seuls suffisent donc rarement.
:::

## Une zone, pas un chiffre

La norme ISO 1101 ajoute au plan des **tolérances géométriques**. Chacune définit une **zone de tolérance** : un volume réel, comme un cylindre de diamètre 0,05 mm ou l'espace entre deux plans distants de 0,05 mm. L'élément réel (un axe, une surface) doit rester tout entier dans cette zone.

La zone est placée par rapport à des **références**, les surfaces qui tiennent la pièce au montage.

```mermaid
flowchart TB
    C["Cote :<br/>Ø 50 H7<br/>(taille)"] --> P["Pièce<br/>fonctionnelle"]
    G["Cadre ISO 1101 :<br/>⊥ Ø 0,05 | A<br/>(orientation)"] --> Z["Zone de tolérance :<br/>un cylindre<br/>de Ø 0,05"]
    R["Référence A :<br/>la face d'appui"] --> Z
    Z --> P
```

::: facile
Une norme ajoute des **tolérances géométriques**.
Chaque tolérance définit une **zone**.
Par exemple, un cylindre très fin.
La surface ou l'axe de la pièce doit rester dans cette zone.
:::

## Le vocabulaire

| Terme | Signification | Exemple |
|---|---|---|
| tolérance géométrique | exigence de forme, d'orientation ou de position | alésage perpendiculaire à une face |
| cadre de tolérance | rectangle à cases : symbole, valeur, références | ⊥ │ Ø 0,05 │ A |
| zone de tolérance | volume où l'élément réel doit rester | cylindre de Ø 0,05 mm |
| élément tolérancé | axe ou surface que vise la flèche du cadre | l'axe de l'alésage 1 |
| référence | surface ou axe qui sert de base, marqué d'une lettre | A : face d'appui du carter |
| système de références | références dans l'ordre : primaire, secondaire, tertiaire | A, puis B, puis C |
| position théorique | emplacement exact donné par des cotes encadrées | perçage à (30 ; 20) |

> **À retenir** : la cote contrôle la taille, la tolérance géométrique contrôle la forme, l'orientation ou la position. La valeur du cadre est la taille d'une zone, un volume réel, placé par rapport à des références qui reproduisent le montage de la pièce.

# Les formules

## Lire un cadre de tolérance

Un cadre se lit de gauche à droite, en trois parties : le **symbole** (quelle exigence), la **valeur** de la zone (quelle taille), puis la ou les **références** (par rapport à quoi). Le signe Ø devant la valeur indique une zone cylindrique ; sans Ø, la zone est comprise entre deux plans ou deux droites parallèles.

**Ce que cela représente.**

- **Données.** Le cadre ⊥ │ Ø 0,05 │ A posé sur un alésage.
- **Méthode.** On lit le symbole, puis la valeur, puis la référence : la zone est un cylindre de diamètre $t = 0{,}05$ mm.
- **Résultat.** L'axe de l'alésage doit rester dans ce cylindre, perpendiculaire à la face A : son rayon vaut $t / 2 = 0{,}025$ mm.
- **Interprétation.** La flèche part du cadre et désigne l'élément tolérancé ; le triangle noir marque la surface de référence.

![Lire un cadre de tolérance ISO 1101 : trois cases, le symbole (⊥, perpendicularité), la valeur (Ø 0,05 : la zone est un cylindre de diamètre 0,05 mm) et la référence (A, la face d'appui marquée par un triangle noir) ; une flèche relie le cadre à l'élément tolérancé, ici l'axe d'un alésage](img/iso-cadre.svg)

## Trois familles de zones

| Symbole | Nom | Famille | Zone de tolérance | Exemple à l'atelier |
|---|---|---|---|---|
| ⏤ | rectitude | forme | cylindre de Ø $t$ (pour un axe) | axe d'un arbre long |
| ⏥ | planéité | forme | deux plans distants de $t$ | plan d'appui du carter |
| ○ | circularité | forme | couronne de largeur $t$ dans chaque section | section de l'arbre |
| ∥ | parallélisme | orientation | deux plans distants de $t$, parallèles à la référence | glissière parallèle au banc |
| ⊥ | perpendicularité | orientation | cylindre de Ø $t$ perpendiculaire à la référence | alésage perpendiculaire à la face d'appui |
| ⌖ | position | position | cylindre de Ø $t$ centré sur la position théorique | perçage d'une bride |
| ◎ | coaxialité | position | cylindre de Ø $t$ centré sur l'axe de référence | deux alésages d'un carter |
| ↗ | battement | battement | écart lu au comparateur pendant un tour | broche de tour |

Une tolérance de **forme** n'a pas de référence : la zone se place au mieux. Une tolérance d'**orientation** fixe la direction de la zone, mais la laisse glisser. Une tolérance de **position** fixe sa direction et son emplacement.

**Sur le schéma.**

- **Forme.** À gauche, une surface ondulée tient entre deux plans distants de $t$, placés où l'on veut.
- **Orientation.** Au milieu, les deux plans doivent en plus être parallèles à la face A.
- **Position.** À droite, la zone est un disque, un cylindre vu de dessus, centré sur le point théorique repéré depuis A et B.
- **Interprétation.** Plus la famille est exigeante, moins la zone a de liberté pour se placer.

![Trois familles de tolérances géométriques et leurs zones : forme (planéité, une surface entre deux plans parallèles distants de t, sans référence) ; orientation (parallélisme, deux plans parallèles à la référence A) ; position (un cylindre de diamètre t centré sur la position théorique, repérée depuis A et B)](img/iso-familles.svg)

Pour une zone de position de diamètre $t$, l'écart du point réel $(x \,; y)$ au point théorique $(x_0 \,; y_0)$ est leur distance dans un repère orthonormé. Elle se calcule par [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md), et doit rester sous le **rayon** de la zone :

$$r = \sqrt{(x - x_0)^2 + (y - y_0)^2}$$

$$r \leq \frac{t}{2}$$

## Les références

Les références se donnent dans l'ordre du montage. La **primaire** A est ce qui appuie : la pièce la touche en 3 points. La **secondaire** B oriente : 2 points. La **tertiaire** C bloque : 1 point.

Avec ces 6 points, la pièce ne peut plus bouger, exactement comme dans son montage réel ; le contrôle reproduit ce même système.

**Ce que cela représente.**

- **Données.** Trois faces de référence A, B et C.
- **Méthode.** On compte les points de contact : $3 + 2 + 1 = 6$, autant que les mouvements possibles d'un solide.
- **Résultat.** Les 6 mouvements sont bloqués : $3 + 3 = 6$ translations et rotations.
- **Interprétation.** Changer l'ordre des références change la façon de poser la pièce, donc la zone et le verdict.

![Système de références : la pièce posée sur la face A touche trois points (appui), contre la face B deux points (orientation), contre la face C un point (blocage en translation) ; les six points fixent la pièce comme au montage réel](img/iso-refs.svg)

## De la zone à l'angle

Une zone de perpendicularité de diamètre $t$, sur un alésage de longueur $L$, autorise une inclinaison maximale $\theta$ de l'axe : l'axe le plus incliné va d'un bord du cylindre, en bas, au bord opposé, en haut. Dans ce triangle rectangle, la [tangente](../fil-3-trigonometrie/trigonometrie-triangle.md) donne :

$$\tan \theta = \frac{t}{L}$$

**Ce que cela représente.**

- **Données.** $t = 0{,}05$ mm et $L = 40$ mm.
- **Méthode.** Dans le triangle rectangle de côtés $t$ et $L$ : $\tan \theta = t / L$.
- **Résultat.** $\tan \theta = 0{,}00125$, donc $\theta \approx 0{,}07°$.
- **Interprétation.** Le cylindre vert est dessiné des centaines de fois plus large qu'en réalité. L'angle est invisible à l'œil, mais assez pour charger un roulement.

![Zone de perpendicularité, très agrandie : un cylindre de diamètre t = 0,05 mm et de hauteur L, l'axe perpendiculaire à la face A ; l'axe réel de l'alésage doit y tenir ; son inclinaison maximale θ vérifie tan θ = t / L ; pour L = 40 mm, θ ≈ 0,07°](img/iso-zone.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $t$ | valeur de la zone (diamètre si Ø, sinon largeur) | 0,05 mm |
| $L$ | longueur de l'élément tolérancé | alésage de 40 mm |
| $\theta$ | inclinaison maximale permise | 0,07° |
| $(x_0 \,; y_0)$ | position théorique | perçage à (30 ; 20) |
| $r$ | écart du point réel au point théorique | 0,036 mm |
| A, B, C | références primaire, secondaire, tertiaire | face d'appui, axe, méplat |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Cotes et<br/>tolérances (2nde)"] --> N["Zones de tolérance<br/>ISO 1101 (Tle)"]
    S["Produit scalaire,<br/>tangente (fils 2, 3)"] --> N
    N --> E["État de surface :<br/>Ra, Rz (BUT)"]
    N --> M["Contrôle géométrique<br/>sur MMT (BUT)"]
```

La [cote limite](tolerances-cotes-limites.md) bornait une taille sur une droite ; la zone ISO 1101 borne un axe ou une surface dans l'espace. La perpendicularité parfaite est celle du [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) : un vecteur $\vec{u}$ porté par l'axe est orthogonal à tout vecteur $\vec{v}$ du plan A, $\vec{u} \cdot \vec{v} = 0$. La tolérance dit de combien ce produit peut s'écarter de zéro.

L'[état de surface](etat-surface-rugosite.md) descendra à une échelle plus fine encore, celle des stries d'usinage. Le [contrôle géométrique sur MMT](controle-geometrique-mmt.md) montrera comment la machine reconstruit l'axe réel à partir de points palpés et le compare à la zone.

# Exemple travaillé

**Lire le plan du carter.** Les deux alésages Ø 50 H7 du carter, de longueur 40 mm chacun, portent deux cadres : ⊥ │ Ø 0,05 │ A sur l'alésage 1 et ◎ │ Ø 0,08 │ B sur l'alésage 2. La référence B est l'axe de l'alésage 1. Que demande ce plan ?

**Étape 1, les références.** A est la face extérieure de la paroi gauche, celle qui appuie sur le bâti. B est l'axe de l'alésage 1 ; il dépend lui-même de A, car il doit lui être perpendiculaire.

**Étape 2, la perpendicularité.** L'axe réel de l'alésage 1 doit rester dans un cylindre de diamètre 0,05 mm et de hauteur 40 mm, perpendiculaire à A. Ce cylindre peut glisser parallèlement à A : seule l'orientation compte.

**Étape 3, l'angle permis.**

:::: calcul Angle permis par la zone de l'alésage 1
- [4] L'axe le plus incliné joint deux bords opposés du cylindre : triangle rectangle de côtés $t$ et $L$.
- [3] On écrit la tangente de l'angle $\theta$ :

  $$\tan \theta = \frac{t}{L}$$

- [2] On remplace $t = 0{,}05$ et $L = 40$ :

  $$\tan \theta = \frac{0{,}05}{40} = 0{,}00125$$

- [4] La calculatrice, en mode degrés, donne l'angle dont la tangente vaut 0,00125.
- [1] Résultat :

  $$\theta \approx 0{,}072°$$

::::

**Étape 4, la coaxialité.** L'axe réel de l'alésage 2 doit rester dans un cylindre de diamètre 0,08 mm dont l'axe est B. Ce cylindre ne peut pas bouger : l'axe réel doit être à moins de $0{,}08 / 2 = 0{,}04$ mm de B, en tout point.

**Étape 5, pourquoi ces valeurs.** L'arbre traverse les deux alésages. Si leurs axes sont décalés, l'arbre doit fléchir pour passer et charge les roulements. Les valeurs 0,05 et 0,08 viennent du jeu que les roulements acceptent : elles sont choisies pour la fonction, pas au hasard.

![Exemple : le carter de réducteur en coupe ; deux alésages Ø 50 H7 ; l'alésage 1 porte le cadre perpendicularité Ø 0,05 par rapport à la face A ; son axe devient la référence B ; l'alésage 2 porte le cadre coaxialité Ø 0,08 par rapport à B](img/iso-graphe-ex.svg)

**Sur le graphe.**

- **Coupe.** Les deux parois sont hachurées, les deux alésages en orange.
- **Face A.** Le triangle noir à gauche la marque.
- **Cadres.** Le premier vise l'alésage 1 ; le triangle accroché dessous fait de son axe la référence B. Le second vise l'alésage 2 et renvoie à B.
- **Interprétation.** Les deux exigences s'enchaînent : A oriente l'alésage 1, qui sert à son tour à placer l'alésage 2.

# Pièges classiques

> **Piège classique** : croire qu'une cote juste suffit. Une section à trois lobes, mesurée avec un micromètre à deux touches, donne le même diamètre dans toutes les directions. La cote est parfaite, la circularité ne l'est pas.
>
> La taille et la géométrie sont deux exigences distinctes, contrôlées séparément ; le cours sur la [MMT](mmt-incertitude-mesure.md) montre comment voir ce défaut.

> **Piège n°2** : prendre les références dans le désordre. La référence primaire est la surface qui appuie au montage. Prendre l'axe en primaire au lieu de la face d'appui change la façon de poser la pièce au contrôle, donc la zone et le verdict.

> **Piège n°3** : confondre diamètre et rayon. ◎ │ Ø 0,08 désigne un cylindre de **diamètre** 0,08 mm : l'axe réel peut s'écarter de 0,04 mm de l'axe de référence, pas de 0,08. Le facteur 2 se perd souvent au contrôle.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une zone de position

Une bride porte un perçage avec le cadre ⌖ │ Ø 0,1 │ A │ B. Sa position théorique est $(30 \,; 20)$ en mm, repérée depuis les faces A et B.

1. Décrire la zone de tolérance.
2. Le trou 1 est mesuré en $(30{,}03 \,; 19{,}98)$. Est-il conforme ?
3. Le trou 2 est mesuré en $(30{,}045 \,; 20{,}045)$. Chaque coordonnée est à moins de 0,05 du théorique. Est-il conforme ?

**Solution**

1. L'axe réel du perçage doit rester dans un cylindre de diamètre 0,1 mm, centré sur le point $(30 \,; 20)$ et perpendiculaire à A. Vu de dessus, c'est un disque de rayon 0,05 mm.
2. Le trou 1 est à 0,036 mm du point théorique : il est conforme.
3. Le trou 2 est à 0,064 mm : il n'est pas conforme. Une tolérance carrée de ± 0,05 sur chaque cote l'accepterait, mais la zone ronde le refuse : seule la distance au point théorique compte, et elle est la même dans toutes les directions.

::: demonstration

**Données.** Zone de Ø 0,1 centrée en $(30 \,; 20)$ ; trous mesurés en $(30{,}03 \,; 19{,}98)$ et $(30{,}045 \,; 20{,}045)$.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque trou, on calcule la distance au centre et on la compare au rayon.

Le rayon de la zone est la moitié de son diamètre :

$$\frac{t}{2} = \frac{0{,}1}{2} = 0{,}05 \text{ mm}$$

Cas du trou 1 : les écarts sont 0,03 et −0,02, d'où la distance :

$$r_1 = \sqrt{0{,}03^2 + (-0{,}02)^2} = \sqrt{0{,}0013}$$

La calculatrice donne la valeur approchée :

$$r_1 \approx 0{,}036 \text{ mm} < 0{,}05$$

Cas du trou 2 : les deux écarts valent 0,045, d'où :

$$r_2 = \sqrt{0{,}045^2 + 0{,}045^2} = 0{,}045\sqrt{2}$$

On compare au rayon :

$$r_2 \approx 0{,}064 \text{ mm} > 0{,}05$$

**Conclusion.** Le trou 1, à 0,036 mm du centre, est dans la zone ; le trou 2, à 0,064 mm, est dehors.

:::

```python run
from math import hypot

centre = (30.0, 20.0)
rayon = 0.1 / 2
trous = {"trou 1": (30.03, 19.98), "trou 2": (30.045, 20.045)}
for nom, (x, y) in trous.items():
    r = hypot(x - centre[0], y - centre[1])
    verdict = "conforme" if r <= rayon else "non conforme"
    print(f"{nom} : r = {r:.3f} mm -> {verdict}")
```

![Exercice 1 : zone de position d'un perçage en vue de dessus, très agrandie ; position théorique (30 ; 20) ; zone ronde de Ø 0,1 ; le trou mesuré en (30,03 ; 19,98) est à 0,036 mm du centre : dedans ; le trou en (30,045 ; 20,045) est dans le carré ± 0,05 mais à 0,064 mm du centre : hors de la zone ronde](img/iso-graphe-ex1.svg)

**Sur le graphe.**

- **Disque vert.** La zone ronde de Ø 0,1.
- **Carré orange en tirets.** L'ancienne tolérance ± 0,05 sur chaque cote.
- **Points.** Le vert tombe dans le disque ; le rouge est dans un coin du carré, mais hors du disque.
- **Interprétation.** Les coins du carré sont à $0{,}05\sqrt{2} \approx 0{,}071$ mm du centre : la zone carrée laissait passer des trous trop loin.

## Exercice 2 — De la zone à l'angle

L'axe d'un alésage de longueur 60 mm doit rester dans une zone de perpendicularité de largeur 0,04 mm par rapport à la face A.

1. Quelle inclinaison maximale, en degrés, cela permet-il ?
2. Traduire la condition avec un produit scalaire.

**Solution**

1. L'inclinaison maximale vaut environ 0,038°.
2. Avec $\vec{u}$ unitaire porté par l'axe réel et $\vec{v}$ unitaire du plan A, la pièce est conforme si $|\vec{u} \cdot \vec{v}| \leq \sin \theta \approx 6{,}7 \times 10^{-4}$. Pour un angle aussi petit, le sinus et la tangente sont égaux à $10^{-7}$ près.

::: demonstration

**Données.** Longueur $L = 60$ mm ; zone de largeur $t = 0{,}04$ mm, perpendiculaire à A.

**Raisonnement.** Démonstration directe : un triangle rectangle donne l'angle, puis le produit scalaire de deux vecteurs unitaires donne la condition.

L'axe le plus incliné va d'un bord de la zone, en bas, au bord opposé, en haut. Dans ce triangle rectangle :

$$\tan \theta = \frac{t}{L} = \frac{0{,}04}{60} \approx 6{,}7 \times 10^{-4}$$

La calculatrice, en mode degrés, donne :

$$\theta \approx 0{,}038°$$

L'angle entre l'axe réel et le plan vaut $90° - \theta$. Le produit scalaire de deux vecteurs unitaires est le cosinus de leur angle :

$$\vec{u} \cdot \vec{v} = \cos(90° - \theta)$$

Le cosinus de $90° - \theta$ est le sinus de $\theta$ :

$$\vec{u} \cdot \vec{v} = \sin \theta$$

**Conclusion.** $\theta \approx 0{,}038°$, et la pièce est conforme si $|\vec{u} \cdot \vec{v}| \leq \sin(0{,}038°) \approx 6{,}7 \times 10^{-4}$.

:::

```python run
from math import atan, degrees, sin, tan

t, L = 0.04, 60
theta = atan(t / L)
print(f"tan θ = {t / L:.2e}")
print(f"θ = {degrees(theta):.3f}°")
print(f"sin θ = {sin(theta):.2e}")
print(f"tan θ − sin θ = {tan(theta) - sin(theta):.1e}")
```

![Exercice 2 : alésage de longueur 60 mm, bande de perpendicularité de largeur 0,04 mm à la face A, très agrandie ; l'axe le plus incliné possible va d'un coin bas de la bande au coin haut opposé : tan θ = 0,04 / 60, θ ≈ 0,038°](img/iso-graphe-ex2.svg)

**Sur le graphe.**

- **Bande verte.** Très agrandie, elle monte perpendiculairement à la face A sur 60 mm.
- **Axe rouge.** Le plus incliné possible : il joint deux coins opposés de la bande.
- **Interprétation.** L'angle $\theta$ entre cet axe et la verticale est la limite permise.

## Exercice 3 — Le contrôle du carter (exercice pivot : réception du carter)

On contrôle le carter de l'exemple avant d'y monter l'arbre. Les mesures donnent :

- l'axe de l'alésage 1 s'écarte de 0,03 mm d'une perpendiculaire parfaite à A, d'un bout à l'autre de l'alésage ;
- l'axe de l'alésage 2 passe, au pire, à 0,06 mm de l'axe B.

1. Chaque exigence est-elle respectée ?
2. Que faire si l'alésage 2 n'est pas conforme ?

![Exercice 3 : le carter monté ; l'arbre Ø 50 g6 traverse les deux alésages ; si les axes des alésages ne sont pas alignés, l'arbre est forcé de fléchir et charge les roulements ; les deux cadres du plan : perpendicularité Ø 0,05 par rapport à A, coaxialité Ø 0,08 par rapport à B](img/iso-monte.svg)

**Solution**

1. L'alésage 1 est conforme : son axe, incliné de 0,043°, tient dans la zone de perpendicularité. L'alésage 2 n'est pas conforme : son axe est à 0,06 mm de B, plus que le rayon 0,04 mm. Lire 0,06 ≤ 0,08 serait l'erreur du piège n°3.
2. On peut reprendre l'alésage 2 à l'aléseuse en s'alignant sur l'alésage 1. On peut aussi usiner les deux alésages dans la même prise de pièce, avec le même outil, pour qu'ils soient alignés par construction. On ne relâche la tolérance que si l'étude des roulements montre qu'ils acceptent ce décalage.

::: demonstration

**Données.** Perpendicularité Ø 0,05 par rapport à A, alésage de 40 mm, écart mesuré 0,03 mm ; coaxialité Ø 0,08 par rapport à B, écart mesuré 0,06 mm.

**Raisonnement.** Raisonnement par disjonction de cas : on traite chaque exigence avec sa propre zone.

Cas de la perpendicularité. La zone peut glisser parallèlement à A ; on la centre sur l'axe réel. Un segment de 0,03 mm tient dans un disque de 0,05 mm de diamètre :

$$0{,}03 \leq 0{,}05$$

L'angle correspondant vient de la tangente :

$$\tan \theta = \frac{0{,}03}{40} = 0{,}00075$$

La calculatrice donne :

$$\theta \approx 0{,}043°$$

Cas de la coaxialité. La zone est fixée sur B et ne glisse pas. L'axe réel doit rester à moins du rayon :

$$\frac{0{,}08}{2} = 0{,}04 \text{ mm}$$

L'écart mesuré dépasse ce rayon :

$$0{,}06 > 0{,}04$$

**Conclusion.** L'alésage 1 est conforme, incliné de 0,043° ; l'alésage 2 ne l'est pas, à 0,06 mm de B pour un rayon de 0,04 mm.

:::

```python run
from math import atan, degrees

L1, ecart1, t_perp = 40, 0.03, 0.05
ecart2, t_coax = 0.06, 0.08
theta = degrees(atan(ecart1 / L1))
print(f"alésage 1 : {ecart1} ≤ {t_perp} ->",
      "conforme" if ecart1 <= t_perp else "non conforme",
      f"(θ = {theta:.3f}°)")
rayon = t_coax / 2
print(f"alésage 2 : {ecart2} mm pour un rayon de {rayon:.2f} mm ->",
      "conforme" if ecart2 <= rayon else "non conforme")
```

![Exercice 3 : vues de bout très agrandies ; 1. perpendicularité de l'alésage 1 : l'axe dévie de 0,03 mm sur sa longueur, et la zone de Ø 0,05 peut se placer au mieux : il tient dedans ; 2. coaxialité de l'alésage 2 : la zone de Ø 0,08 est centrée sur l'axe B, rayon 0,04 ; l'axe réel est à 0,06 de B : hors de la zone](img/iso-graphe-ex3.svg)

**Sur le graphe.**

- **À gauche.** L'axe de l'alésage 1, vu de bout, est un petit segment de 0,03 mm ; le disque de Ø 0,05, placé au mieux, le contient.
- **À droite.** Le disque de Ø 0,08 est cloué sur B ; le point rouge de l'axe réel, à 0,06 mm, est dehors.
- **Interprétation.** Une zone qui peut glisser pardonne plus qu'une zone fixée sur une référence.

# Ce qu'il faut retenir

- La cote contrôle la taille ; le cadre ISO 1101 contrôle la forme, l'orientation ou la position.
- La valeur du cadre est la taille d'une zone ; avec Ø, c'est le diamètre d'un cylindre, et l'écart permis à l'axe est la moitié.
- Les références suivent le montage : primaire en appui (3 points), secondaire pour orienter (2 points), tertiaire pour bloquer (1 point).
- Une zone de position limite la distance au point théorique.
  - $\boldsymbol{r = \sqrt{(x - x_0)^2 + (y - y_0)^2} \leq \dfrac{t}{2}}$
- Une zone d'orientation de largeur $t$ sur une longueur $L$ limite l'angle.
  - $\boldsymbol{\tan \theta = \dfrac{t}{L}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire un cadre ISO 1101 | symbole │ valeur │ références | Les formules |
| Choisir les références | appui, puis orientation, puis blocage | Les formules |
| Contrôler une position | $r = \sqrt{\Delta x^2 + \Delta y^2} \leq t/2$ | Exercice 1 |
| Passer de la zone à l'angle | $\tan \theta = t / L$ | Exercice 2 |
| Contrôler une coaxialité | écart à l'axe de référence $\leq t/2$ | Exercice 3 |
| Contrôler une orientation | la zone glisse : écart total $\leq t$ | Exercice 3 |

# Ressources et liens

- [Vidéos : tolérances géométriques, lecture du cadre ISO 1101 (YouTube)](https://www.youtube.com/results?search_query=tol%C3%A9rances+g%C3%A9om%C3%A9triques+ISO+1101+cadre+de+tol%C3%A9rance)
- [Vidéos : système de références, mise en position 3-2-1 (YouTube)](https://www.youtube.com/results?search_query=syst%C3%A8me+de+r%C3%A9f%C3%A9rences+tol%C3%A9rancement+g%C3%A9om%C3%A9trique)
- [ISO 1101, spécification géométrique des produits, tolérancement géométrique](https://www.iso.org/fr/standard/66777.html)
- [Wikipédia, tolérance géométrique](https://fr.wikipedia.org/wiki/Tol%C3%A9rance_g%C3%A9om%C3%A9trique)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
