---
id: Timmy-RDM-FLX-MQUA-001
titre: Moments quadratiques : la forme de la section compte
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, moment quadratique, Huygens, section, profilé, module de flexion]
metiers: [Conception mécanique et calcul]
ordre: 2
resume: Une règle plie facilement à plat, presque pas sur la tranche. En flexion, la matière travaille d'autant mieux qu'elle est loin de l'axe. Le moment quadratique mesure cet éloignement. Ce cours montre comment le calculer pour un rectangle, un disque ou une section composée, puis comment lire un catalogue de profilés et choisir une forme qui résiste sans alourdir la pièce.
---

> **Fil rouge 2 (flexion)** · **Vient de** : [torsion](../fil-1-bases/torsion.md) (moment quadratique polaire), [efforts tranchants et moments fléchissants](efforts-tranchants-moments-flechissants.md) · outil mathématique : [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) · **Sert à** : [contraintes normales en flexion](contraintes-flexion.md), [déformée et flèche](deformee-fleche.md), flambement (fil 4)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.02 « Dimensionnement des Structures », point « Dimensionner en sollicitation simple de flexion », vue en 2e année ; ce cours la prépare dès la 1re année ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

**À la fin de ce cours, vous saurez :**

- placer le centre de gravité d'une section composée (exercices 2 et 5) ;
- calculer le moment quadratique d'un rectangle, d'un disque ou d'un tube (exercices 1, 3 et 4) ;
- transporter un moment quadratique avec le théorème de Huygens (exercices 2, 5 et 6) ;
- calculer un module de flexion et lire un catalogue de profilés (exercices 1 à 7) ;
- choisir une forme ou une épaisseur qui résiste sans alourdir la pièce (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Pourquoi les poutres d'acier ont-elles la forme d'un I, et pas celle d'une barre pleine ? Une règle d'écolier suffit pour le comprendre.

## Une règle plie à plat, pas sur la tranche

Prenez une règle en acier de 30 mm × 3 mm et appuyez au milieu. Posée à plat, elle plie sous le doigt. Posée sur la tranche, on dit **sur chant**, elle ne bouge presque pas.

La matière est la même, l'aire aussi : 90 mm². Seule change la **position de la matière** par rapport à l'axe autour duquel la section tourne quand la poutre fléchit.

![Une règle de 30 mm × 3 mm, même aire S = 90 mm² : 1. posée à plat, I_Gz = 67,5 mm⁴ ; 2. posée sur chant, I_Gz = 6 750 mm⁴, 100 fois plus ; l'axe z de flexion est horizontal et passe par G](img/mqu-regle.svg)

::: facile
Une règle à plat plie facilement.
La même règle sur la tranche ne plie presque pas.
La matière est la même, l'aire aussi.
Ce qui change : où est la matière.
Loin de l'axe, elle aide beaucoup plus.
:::

## L'axe de flexion et la distance à cet axe

Dans le [cours sur les efforts](efforts-tranchants-moments-flechissants.md), le bras de la potence porte un moment fléchissant $M_{fz}$, porté par $\vec{z}$. Sous ce moment, chaque section droite tourne autour de l'axe $(G, \vec{z})$, horizontal, qui passe par son centre de gravité $G$.

Une **fibre**, mince filet de matière parallèle à la ligne moyenne, placée à la hauteur $y$ au-dessus de cet axe, s'allonge ou se raccourcit d'autant plus que $y$ est grand. Elle résiste donc d'autant plus. Son effet compte même deux fois : une fois par sa déformation, une fois par son bras de levier. D'où le carré $y^2$.

::: facile
La section tourne autour d'un axe horizontal z.
Cet axe passe par G, le centre de gravité.
Une fibre loin de l'axe s'allonge beaucoup.
Elle a aussi un grand bras de levier.
D'où le carré de la distance, y².
:::

## Un nombre qui résume la forme : le moment quadratique

On découpe la section en petits morceaux d'aire $dS$. Chacun apporte $y^2\,dS$ ; on fait la somme sur toute la section. Ce nombre s'appelle le **moment quadratique** de la section par rapport à l'axe $(G, \vec{z})$, noté $I_{Gz}$, en mm⁴.

Pour la règle, il passe de 67,5 mm⁴ à plat à 6 750 mm⁴ sur chant : 100 fois plus, pour la même aire. C'est pour cela que les poutres d'acier ont la forme d'un I : la matière est mise loin de l'axe, dans les **semelles**, reliées par une **âme** mince.

```mermaid
flowchart TB
    A["Section droite<br/>de la poutre"] --> B["Centre de<br/>gravité G"]
    B --> C["Moment quadratique<br/>I_Gz = ∫ y² dS"]
    C --> D["Huygens :<br/>sections composées"]
    C --> E["Module de flexion<br/>W_el = I_Gz / v"]
    E --> F["Choix d'un profilé<br/>dans un catalogue"]
```

> **À retenir** : en flexion, ce n'est pas l'aire qui compte mais la **distance de la matière à l'axe de flexion**, au carré. Le moment quadratique $I_{Gz}$ mesure cette répartition. Un profil en I en tire un bon parti.

::: facile
On coupe la section en petits morceaux.
Chaque morceau compte pour y² fois son aire.
On additionne tout : c'est le moment quadratique I.
Il se mesure en mm⁴.
Une poutre en I met la matière loin de l'axe.
:::

# Les formules

## Le centre de gravité d'une section composée

L'axe de flexion passe par le centre de gravité $G$ : il faut donc le placer avant tout calcul. Une section composée se découpe en rectangles d'aires $S_i$, dont les centres $G_i$ sont à la hauteur $y_i$ d'une base choisie. La hauteur de $G$ est la moyenne des $y_i$, pondérée par les aires :

$$y_G = \frac{\sum_i S_i\,y_i}{\sum_i S_i}$$

**Ce que cela représente.**

- **Données.** T renversé : semelle 100 × 10 en bas ($S_1 = 1\,000$ mm², $y_1 = 5$ mm), âme 10 × 90 au-dessus ($S_2 = 900$ mm², $y_2 = 10 + 45 = 55$ mm).
- **Méthode.** $y_G = (S_1\,y_1 + S_2\,y_2)/(S_1 + S_2) = (1\,000 \times 5 + 900 \times 55)/1\,900$.
- **Résultat.** $y_G = 54\,500 / 1\,900 \approx 28{,}68$ mm au-dessus de la base.
- **Interprétation.** $G$ est entre $G_1$ et $G_2$, plus près de la semelle, dont l'aire est la plus grande. Une section symétrique a son $G$ sur l'axe de symétrie, sans calcul.

![Centre de gravité d'une section en T renversé : semelle 100 × 10 en bas (S1 = 1 000 mm², G1 à y1 = 5 mm), âme 10 × 90 au-dessus (S2 = 900 mm², G2 à y2 = 55 mm) ; G est à yG = 28,68 mm de la base, plus près de la semelle](img/mqu-centre.svg)

::: demonstration Le centre de gravité est une moyenne pondérée

**Données.** Une section plane, homogène, d'aire $S$, découpée en morceaux d'aires $S_i$ et de centres $G_i$ à la hauteur $y_i$ de la base.

**On cherche.** La hauteur $y_G$ de son centre de gravité.

**Raisonnement.** Démonstration directe : on part de la définition du centre de gravité, puis on coupe l'intégrale morceau par morceau.

:::: calcul Découper l'intégrale
- [3] Définition : $y_G$ est la hauteur moyenne des petites aires $dS$.

  $$S\,y_G = \int_S y\,dS$$

- [4] L'intégrale sur la section est la somme des intégrales sur ses morceaux.
- [3] Sur chaque morceau, la même définition donne $S_i\,y_i$ :

  $$S\,y_G = \sum_i \int_{S_i} y\,dS = \sum_i S_i\,y_i$$

- [4] On divise par l'aire totale, $S = \sum_i S_i$, qui n'est pas nulle.
- [1] Résultat :

  $$y_G = \frac{\sum_i S_i\,y_i}{\sum_i S_i}$$

::::

**Conclusion.** Avec des aires en mm² et des hauteurs en mm, $y_G$ est en mm. Un trou se compte avec une aire négative.

**Source.** [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon, définition d'une poutre et de sa ligne moyenne, p. 25](https://freddy.univ-tln.fr/en/Doc/RDM.pdf), pour le rôle du centre de gravité ; la preuve est rédigée pour ce cours.

:::

## Le moment quadratique : définition

Le **moment quadratique** de la section $S$ par rapport à l'axe $(G, \vec{z})$ se calcule en deux temps. On multiplie chaque petite aire $dS$ par le carré de sa distance $y$ à l'axe, puis on additionne sur toute la section :

$$I_{Gz} = \int_S y^2 \, dS$$

**Ce que cela représente.**

- **Données.** Une section quelconque et son axe $(G, \vec{z})$ ; $y$ est la distance d'un point à cet axe, en mm.
- **Méthode.** On découpe la section en bandes parallèles à l'axe, de hauteur $dy$, où $y$ est constant : $I_{Gz} = \int y^2\,dS$, somme des $y^2\,dS$.
- **Résultat.** Un nombre positif en mm⁴, souvent donné en cm⁴ dans les catalogues : 1 cm⁴ $= 10^4$ mm⁴.
- **Interprétation.** Un morceau 2 fois plus loin de l'axe compte 4 fois plus : $I_{Gz}$ récompense la matière éloignée.

![1. Rectangle b × h découpé en bandes horizontales : la bande à la hauteur y, d'épaisseur dy, a pour aire dS = b dy et apporte y² dS ; 2. disque : le point M est à la distance ρ de G, avec ρ² = y² + z², d'où I0 = I_Gy + I_Gz](img/mqu-bandes.svg)

::: demonstration Pourquoi le carré de la distance

**Données.** Une section fléchie autour de $(G, \vec{z})$ ; l'allongement relatif d'une fibre est proportionnel à sa hauteur $y$. L'acier reste élastique : la contrainte est proportionnelle à l'allongement relatif, donc $\sigma = k\,y$, avec $k$ constant sur la section.

**On cherche.** Le moment, autour de $(G, \vec{z})$, des petites forces $\sigma\,dS$.

**Raisonnement.** Démonstration directe : chaque petite force a pour bras de levier $y$ ; on somme sur la section. On raisonne sur les intensités, sans le signe.

:::: calcul Sommer les petits moments
- [3] Petite force sur $dS$, puis son moment, de bras $y$ :

  $$k\,y\,dS \qquad k\,y^2\,dS$$

- [3] On somme sur la section et on sort la constante $k$ :

  $$|M_{fz}| = |k| \int_S y^2\,dS$$

- [4] L'intégrale ne dépend que de la forme de la section : on lui donne un nom et une notation.
- [1] Résultat :

  $$I_{Gz} = \int_S y^2\,dS$$

::::

**Conclusion.** $I_{Gz}$ est une aire fois le carré d'une longueur : il s'exprime en mm⁴. Le cours suivant reprend ce calcul avec les signes.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-effort intérieur », p. 28](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

## Le rectangle et le disque

Pour un rectangle de largeur $b$ (parallèle à l'axe) et de hauteur $h$, puis pour un disque de diamètre $d$, l'intégrale donne :

$$I_{Gz} = \frac{b\,h^3}{12} \qquad I_{Gz} = \frac{\pi\,d^4}{64}$$

**Ce que cela représente.**

- **Données.** Règle de $b = 30$ mm et $h = 3$ mm à plat ; la même avec $b = 3$ mm et $h = 30$ mm sur chant ; disque de $d = 40$ mm.
- **Méthode.** $I_{Gz} = 30 \times 3^3/12$, puis $I_{Gz} = 3 \times 30^3/12$, puis $I_{Gz} = \pi \times 40^4/64$.
- **Résultat.** $I_{Gz} = 67{,}5$ mm⁴ à plat, $I_{Gz} = 6\,750$ mm⁴ sur chant, $I_{Gz} \approx 125\,664$ mm⁴ pour le disque.
- **Interprétation.** La hauteur $h$, dans la direction de $y$, est au cube : c'est elle qui compte. La largeur $b$ n'est qu'à la puissance 1.

::: demonstration Moments quadratiques du rectangle et du disque

**Données.** Rectangle $b \times h$ centré en $G$ ; disque de diamètre $d$ centré en $G$ ; moment quadratique polaire du disque, vu en [torsion](../fil-1-bases/torsion.md) : $I_0 = \int_S \rho^2\,dS = \pi d^4/32$.

**On cherche.** $I_{Gz} = \int_S y^2\,dS$ pour chacune des deux sections.

**Raisonnement.** Démonstration directe : pour le rectangle, on intègre la fonction $y \mapsto b\,y^2$ en bandes ; pour le disque, on utilise $\rho^2 = y^2 + z^2$ et la symétrie.

:::: calcul Moment quadratique du rectangle et du disque
- [3] La bande du rectangle à la hauteur $y$, d'épaisseur $dy$, a pour aire sa largeur fois son épaisseur :

  $$dS = b \, dy$$

- [4] Tous les points de cette bande sont à la même distance $y$ de l'axe : ils apportent tous $y^2$.
- [3] On somme de $y = -h/2$ (bas) à $y = h/2$ (haut), en sortant la constante $b$ :

  $$I_{Gz} = \int_{-h/2}^{h/2} b\,y^2 \, dy = b \left[\frac{y^3}{3}\right]_{-h/2}^{h/2}$$

- [4] Une primitive de $y \mapsto y^2$ est $y \mapsto y^3/3$ ; aux bornes, $(h/2)^3 = h^3/8$ et $(-h/2)^3 = -h^3/8$.
- [2] La différence des deux valeurs vaut $h^3/8 + h^3/8 = h^3/4$ :

  $$I_{Gz} = b \times \frac{h^3}{4 \times 3}$$

- [3] Disque : un point $M$ de coordonnées $(y, z)$ est à la distance $\rho$ de $G$, et Pythagore donne $\rho^2 = y^2 + z^2$. On intègre sur la section :

  $$I_0 = \int_S y^2\,dS + \int_S z^2\,dS = I_{Gz} + I_{Gy}$$

- [4] Le disque est inchangé par un quart de tour autour de $G$, qui échange les axes $\vec{y}$ et $\vec{z}$ : donc $I_{Gy} = I_{Gz}$.
- [4] On en déduit $I_0 = 2\,I_{Gz}$, donc $I_{Gz} = I_0/2$, avec $I_0 = \pi d^4/32$.
- [1] Résultat :

  $$I_{Gz} = \frac{b\,h^3}{12} \qquad I_{Gz} = \frac{\pi\,d^4}{64}$$

::::

**Conclusion.** Rectangle : $I_{Gz} = b\,h^3/12$ ; disque : $I_{Gz} = \pi d^4/64$, la moitié du moment quadratique polaire $I_0$ ; les deux en mm⁴ avec $b$, $h$, $d$ en mm.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Calcul d'un moment quadratique d'une section droite », p. 28](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : elle donne les deux formules, l'intégration est rédigée pour ce cours.

:::

```python run
import math

RULER_WIDTH = 30.0  # mm
RULER_THICKNESS = 3.0  # mm
DIAMETER = 40.0  # mm
flat = RULER_WIDTH * RULER_THICKNESS ** 3 / 12
edge = RULER_THICKNESS * RULER_WIDTH ** 3 / 12
disc = math.pi * DIAMETER ** 4 / 64
polar = math.pi * DIAMETER ** 4 / 32
print(f"règle à plat : I = {flat:.1f} mm⁴".replace(".", ","))
print(f"règle sur chant : I = {edge:.0f} mm⁴")
print(f"disque : I = {disc:.0f} mm⁴, I0 = {polar:.0f} mm⁴")
```

Pour l'arbre de 40 mm du cours de torsion, $I_0 = 251\,327$ mm⁴ et $I_{Gz} = 125\,664$ mm⁴ : on retrouve bien la moitié.

## Le théorème de Huygens

Une section composée est faite de rectangles dont les centres $G_i$ ne sont pas sur l'axe $(G, \vec{z})$. On connaît le moment quadratique de chaque rectangle par rapport à **son propre** axe. Il faut le transporter sur un axe $\Delta$ parallèle, à la distance $d$. Le théorème de Huygens donne :

$$I_\Delta = I_{Gz} + S\,d^2$$

**Ce que cela représente.**

- **Données.** Plat de 100 × 10 mm ($S = 1\,000$ mm²) dont le centre $G$ est à $d = 50$ mm d'un axe $\Delta$ parallèle à $\vec{z}$.
- **Méthode.** $I_{Gz} = 100 \times 10^3/12 \approx 8\,333$ mm⁴ ; $S\,d^2 = 1\,000 \times 50^2$ ; on additionne.
- **Résultat.** $I_\Delta = 8\,333 + 2\,500\,000 = 2\,508\,333$ mm⁴.
- **Interprétation.** Le **terme de transport** $S\,d^2$ vaut 300 fois $I_{Gz}$ : un plat mince loin de l'axe compte surtout par sa distance. C'est le rôle des semelles d'un IPE.

![Théorème de Huygens : plat de 100 × 10 mm (S = 1 000 mm²) dont le centre de gravité G est à d = 50 mm de l'axe Δ parallèle à z : I_Gz = 8 333 mm⁴, S d² = 2 500 000 mm⁴, I_Δ = 2 508 333 mm⁴](img/mqu-huygens.svg)

::: demonstration Le théorème de Huygens

**Données.** Une section $S$ de centre de gravité $G$ ; un axe $\Delta$ parallèle à $(G, \vec{z})$, à la distance $d$, placé sous $G$. Un point à la hauteur $y$ au-dessus de $G$ est donc à la distance $y + d$ de $\Delta$.

**On cherche.** $I_\Delta = \int_S (y + d)^2\,dS$ en fonction de $I_{Gz}$.

**Raisonnement.** Démonstration directe : on développe le carré, on coupe l'intégrale en trois par linéarité, et l'on utilise la définition du centre de gravité.

:::: calcul Théorème de Huygens
- [3] Distance d'un point à $\Delta$ : $y + d$. Par définition du moment quadratique :

  $$I_\Delta = \int_S (y + d)^2 \, dS$$

- [4] Identité remarquable : $(y + d)^2 = y^2 + 2\,d\,y + d^2$.
- [3] Par linéarité de l'intégrale, $d$ étant constant sur toute la section :

  $$I_\Delta = \int_S y^2 \, dS + 2\,d \int_S y \, dS + d^2 \int_S dS$$

- [3] Le premier terme est $I_{Gz}$, par définition ; le dernier vaut $d^2\,S$.
- [4] Le terme du milieu contient le **moment statique** $\int_S y\,dS = S\,y_G$. Ici $y$ est mesuré depuis l'axe $(G, \vec{z})$ : l'ordonnée de $G$ vaut donc $y_G = 0$, et $\int_S y\,dS = 0$.
- [1] Résultat :

  $$I_\Delta = I_{Gz} + S\,d^2$$

::::

**Conclusion.** À la distance $d$ de $(G, \vec{z})$, le moment quadratique vaut $I_\Delta = I_{Gz} + S\,d^2$, en mm⁴. Le terme $S\,d^2$ n'est jamais négatif : parmi des axes parallèles, celui qui passe par $G$ donne le plus petit moment quadratique.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Calcul d'un moment quadratique d'une section droite », p. 28](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : elle énonce le théorème, la preuve est rédigée pour ce cours.

:::

```python run
WIDTH = 100.0  # mm, parallel to z
HEIGHT = 10.0  # mm
DISTANCE = 50.0  # mm, from G to the delta axis
area = WIDTH * HEIGHT
i_own = WIDTH * HEIGHT ** 3 / 12
transport = area * DISTANCE ** 2
print(f"I_Gz = {i_own:.0f} mm⁴, S d² = {transport:.0f} mm⁴")
print(f"I_delta = {i_own + transport:.0f} mm⁴")
print(f"S d² / I_Gz = {transport / i_own:.0f}")
```

## Sections composées : additionner et soustraire

L'intégrale sur une section faite de plusieurs morceaux est la somme des intégrales sur chaque morceau. Par rapport au même axe $(G, \vec{z})$, les moments quadratiques **s'additionnent** ; un trou se **retranche** :

$$I_{Gz} = \sum_i \left(I_{G_i z} + S_i\,d_i^2\right)$$

où $d_i$ est la distance de $G_i$ à $G$.

**Ce que cela représente.**

- **Données.** IPE 180 dessiné sans ses congés : $h = 180$ mm, $b = 91$ mm, âme de 5,3 mm, semelles de 8 mm.
- **Méthode.** Rectangle plein $91 \times 180$, moins deux vides de $(91 - 5{,}3)/2 = 42{,}85$ mm de large et $180 - 2 \times 8 = 164$ mm de haut, tous centrés sur $G$ ($d_i = 0$) : $I_{Gz} = \left(91 \times 180^3 - 2 \times 42{,}85 \times 164^3\right)/12$.
- **Résultat.** $44{,}22 \times 10^6 - 31{,}50 \times 10^6 = 12{,}72 \times 10^6$ mm⁴.
- **Interprétation.** Le catalogue donne $13{,}17 \times 10^6$ mm⁴. L'écart, $0{,}45 \times 10^6$ mm⁴, soit 3,4 % de la valeur du catalogue, vient des congés de raccordement âme-semelle (rayon 9 mm). Pour un tube rond ou rectangulaire, on retranche de même le trou.

![Profil en I sans congés (IPE 180 simplifié : h = 180, b = 91, âme 5,3, semelles 8 mm) obtenu par soustraction : rectangle plein 91 × 180 moins deux vides de 42,85 × 164 ; I_Gz = 12,72 × 10⁶ mm⁴ contre 13,17 × 10⁶ mm⁴ au catalogue, l'écart vient des congés](img/mqu-soustraction.svg)

::: demonstration Additionner et soustraire sur le même axe

**Données.** Une section faite de morceaux $S_i$ qui ne se recouvrent pas ; $G_i$ est à la distance $d_i$ de l'axe $(G, \vec{z})$ de l'ensemble.

**On cherche.** $I_{Gz}$ de l'ensemble.

**Raisonnement.** Démonstration directe : on coupe l'intégrale, puis on applique Huygens à chaque morceau.

:::: calcul Couper l'intégrale, puis transporter
- [3] L'intégrale sur la section est la somme des intégrales sur les morceaux :

  $$I_{Gz} = \sum_i \int_{S_i} y^2\,dS$$

- [4] Chaque intégrale est le moment quadratique du morceau par rapport à l'axe commun $(G, \vec{z})$. Huygens la remplace par $I_{G_i z} + S_i\,d_i^2$.
- [4] Pour un trou, on écrit que le plein est la somme de la matière et du vide. On isole la matière : le vide se retranche.
- [1] Résultat :

  $$I_{Gz} = \sum_i \left(I_{G_i z} + S_i\,d_i^2\right)$$

::::

**Conclusion.** Les moments quadratiques, en mm⁴, s'additionnent et se soustraient dès qu'ils sont tous pris par rapport au même axe.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Calcul d'un moment quadratique d'une section droite », p. 28-29](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : exemple d'une poutre en I, par soustraction et par addition.

:::

On ne soustrait que des moments quadratiques calculés **par rapport au même axe**. Si le trou n'est pas centré sur $G$, on transporte d'abord son moment par Huygens.

## Le module de flexion

Le [cours suivant](contraintes-flexion.md) montre que la contrainte normale est la plus grande sur la fibre la plus éloignée de l'axe, à la distance $v$. On prend pour $v$ la plus grande des deux distances, de $G$ au bord haut et de $G$ au bord bas. On regroupe $I_{Gz}$ et $v$ en un seul nombre, le **module de flexion élastique** :

$$W_{el} = \frac{I_{Gz}}{v}$$

**Ce que cela représente.**

- **Données.** IPE 180 : $I_{Gz} = 13{,}17 \times 10^6$ mm⁴, section symétrique, $v = h/2 = 90$ mm.
- **Méthode.** $W_{el} = 13{,}17 \times 10^6 / 90$.
- **Résultat.** $W_{el} \approx 146{,}3 \times 10^3$ mm³ $= 146{,}3$ cm³, la valeur du catalogue.
- **Interprétation.** $W_{el}$ s'exprime en mm³. Le cours suivant écrit $\sigma_{\max} = |M_{fz}|/W_{el}$ : plus $W_{el}$ est grand, plus la contrainte est faible.

Pour un rectangle et pour un disque, on remplace $I_{Gz}$ et $v$ par leurs expressions.

::: demonstration Le module de flexion et ses deux cas simples

**Données.** La contrainte normale a pour intensité $|\sigma| = |M_{fz}|\,|y| / I_{Gz}$, résultat admis ici et démontré au cours suivant. La fibre la plus éloignée est à la distance $v$.

**On cherche.** Le nombre qui relie $|M_{fz}|$ à la plus grande contrainte, puis sa valeur pour un rectangle et un disque.

**Raisonnement.** Démonstration directe : la contrainte la plus grande est en $|y| = v$, donc $\sigma_{\max} = |M_{fz}| / (I_{Gz} / v)$ ; on calcule ce quotient $I_{Gz} / v$.

:::: calcul Module de flexion du rectangle et du disque
- [3] Rectangle : $I_{Gz} = b\,h^3/12$ et $v = h/2$. Diviser par $h/2$ revient à multiplier par $2/h$ :

  $$W_{el} = \frac{b\,h^3}{12} \times \frac{2}{h} = \frac{2\,b\,h^3}{12\,h}$$

- [4] On simplifie par $2\,h$, non nul, en haut et en bas : $h^3/h = h^2$ et $2/12 = 1/6$.
- [3] Disque : $I_{Gz} = \pi d^4/64$ et $v = d/2$. On multiplie de même par $2/d$ :

  $$W_{el} = \frac{\pi\,d^4}{64} \times \frac{2}{d} = \frac{2\,\pi\,d^4}{64\,d}$$

- [4] On simplifie par $2\,d$, non nul : $d^4/d = d^3$ et $2/64 = 1/32$.
- [1] Résultat :

  $$W_{el} = \frac{b\,h^2}{6} \qquad W_{el} = \frac{\pi\,d^3}{32}$$

::::

**Conclusion.** $W_{el} = I_{Gz} / v$, en mm³ : on divise le moment fléchissant par lui pour obtenir la plus grande contrainte.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-effort intérieur », p. 28](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la contrainte et les moments quadratiques ; les deux quotients sont calculés pour ce cours.

:::

Une section non symétrique, comme un T, a deux distances $v$ : on garde la plus grande, qui donne le plus petit $W_{el}$.

## Lire un catalogue de profilés

Les fabricants européens de poutrelles publient des tableaux de profilés laminés. On y lit les dimensions et la masse, fixées par la norme européenne EN 10365 (révisée en 2026), et les caractéristiques de section qui s'en déduisent.

Voici un extrait pour deux IPE. Les valeurs sont relevées sur le catalogue British Steel « European IPE sections » et la fiche STAD (liens dans « Ressources et liens ») :

| Profilé | $h$ (mm) | $b$ (mm) | $t_w$ (mm) | $t_f$ (mm) | $A$ (cm²) | $I_y$ (cm⁴) | $W_{el,y}$ (cm³) |
|---|---|---|---|---|---|---|---|
| IPE 160 | 160 | 82 | 5,0 | 7,4 | 20,09 | 869,3 | 108,7 |
| IPE 180 | 180 | 91 | 5,3 | 8,0 | 23,95 | 1 317 | 146,3 |

**Ce que cela représente.**

- **Données.** $t_w$ : épaisseur d'âme ; $t_f$ : épaisseur de semelle ; $A$ : aire ; $I_y$ et $W_{el,y}$ : moment quadratique et module de flexion autour de l'axe fort.
- **Méthode.** On convertit en mm : 1 cm² $= 100$ mm², 1 cm⁴ $= 10^4$ mm⁴, 1 cm³ $= 10^3$ mm³.
- **Résultat.** IPE 180 : $S = 2\,395$ mm², $I_{Gz} = 13{,}17 \times 10^6$ mm⁴, $W_{el} = 146{,}3 \times 10^3$ mm³.
- **Interprétation.** L'axe $y$ du catalogue est l'axe **parallèle aux semelles** : c'est notre axe $(G, \vec{z})$. Le $I_y$ du catalogue est donc notre $I_{Gz}$.

## Le rendement géométrique d'une section

Pour comparer des **formes** sans tenir compte de leur taille, on divise $I_{Gz}$ par l'aire $S$ et par les distances $v$ et $v'$. Ce sont les distances de $G$ aux fibres du haut et du bas. Ce nombre sans unité s'appelle le **rendement géométrique** de la section :

$$\rho = \frac{I_{Gz}}{S\,v\,v'}$$

Le programme ne le demande pas : c'est un **indicateur de comparaison**. Ici, $\rho$ n'est ni la distance au centre vue en torsion, ni le rayon de courbure du cours suivant.

**Ce que cela représente.**

- **Données.** Rectangle, disque, IPE 180 : trois sections symétriques, donc $v' = v$ et $\rho = I_{Gz}/(S\,v^2)$.
- **Méthode.** Rectangle : on simplifie $b$ et $h$ ; disque : on simplifie $\pi$ et $d$ ; IPE 180 : $\rho = 13{,}17 \times 10^6 / (2\,395 \times 90^2)$.
- **Résultat.** $\rho = 1/3$ pour tout rectangle, $1/4$ pour tout disque, $0{,}679$ pour l'IPE 180.
- **Interprétation.** $I_{Gz}/S$ est le moment quadratique par mm² de matière. Des trois, le rond plein a le plus mauvais rendement : sa matière est près de l'axe. L'IPE 180 a le double de celui du rectangle.

::: demonstration Le rendement va de 0 à 1

**Données.** Une section dont les fibres extrêmes sont à $v$ d'un côté de $G$ et à $v'$ de l'autre : $-v' \le y \le v$.

**On cherche.** Les valeurs possibles de $\rho = I_{Gz} / (S\,v\,v')$, puis celles du rectangle et du disque.

**Raisonnement.** Démonstration directe : on écrit une quantité toujours positive ou nulle, on l'intègre, puis on utilise la définition de $G$.

:::: calcul Majorer le moment quadratique
- [3] Pour chaque point, $v - y$ et $y + v'$ sont positifs ou nuls, donc leur produit aussi :

  $$(v - y)\,(y + v') = v\,v' + (v - v')\,y - y^2 \ge 0$$

- [3] On intègre sur la section :

  $$S\,v\,v' + (v - v') \int_S y\,dS - I_{Gz} \ge 0$$

- [4] $y$ est mesuré depuis $G$ : $\int_S y\,dS = 0$. Il reste $I_{Gz} \le S\,v\,v'$, donc $\rho \le 1$.
- [3] Rectangle, avec $S = b\,h$ et $v = v' = h / 2$ :

  $$\rho = \frac{b\,h^3}{12} \times \frac{4}{b\,h \times h^2} = \frac{1}{3}$$

- [3] Disque, avec $S = \pi\,d^2 / 4$ et $v = v' = d / 2$ :

  $$\rho = \frac{\pi\,d^4}{64} \times \frac{16}{\pi\,d^2 \times d^2} = \frac{1}{4}$$

- [1] Résultat :

  $$0 < \rho \le 1$$

::::

**Conclusion.** $\rho$ est sans unité. Il vaudrait 1 si toute la matière était sur les deux fibres extrêmes : un profil en I s'en approche.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Calcul d'un moment quadratique d'une section droite », p. 28](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour les deux moments quadratiques ; l'inégalité est démontrée pour ce cours.

:::

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $G$, $y_G$ | centre de gravité de la section, sa hauteur (mm) | 28,68 mm au-dessus de la base du T renversé |
| $S$ | aire de la section (mm²) | 2 395 mm² pour l'IPE 180 |
| $I_{Gz}$ | moment quadratique par rapport à $(G, \vec{z})$ (mm⁴) | $13{,}17 \times 10^6$ mm⁴ pour l'IPE 180 |
| $I_0$ | moment quadratique polaire (mm⁴), $I_0 = I_{Gy} + I_{Gz}$ | 251 327 mm⁴ pour un arbre de 40 mm |
| $d$ | distance entre deux axes parallèles (mm) | 84 mm entre $G$ et un plat de renfort |
| $S\,d^2$ | terme de transport de Huygens (mm⁴) | $4{,}52 \times 10^6$ mm⁴ par plat de renfort |
| $v$ | distance de $G$ à la fibre la plus éloignée (mm) | 90 mm pour l'IPE 180 |
| $W_{el}$ | module de flexion élastique (mm³) | $146{,}3 \times 10^3$ mm³ pour l'IPE 180 |
| $\rho$ | rendement géométrique $I_{Gz}/(S\,v\,v')$ (sans unité) | 0,679 pour l'IPE 180, 1/3 pour un rectangle |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Torsion :<br/>I0 = ∫ ρ² dS"] --> Q["Moments<br/>quadratiques"]
    B["Efforts tranchants,<br/>moments fléchissants"] --> Q
    C["Calcul intégral"] --> Q
    Q --> D["Contraintes normales<br/>en flexion"]
    Q --> E["Déformée<br/>et flèche"]
    Q --> F["Flambement<br/>(fil 4)"]
```

Ce cours réunit trois outils déjà vus :

- la [torsion](../fil-1-bases/torsion.md) a défini le moment quadratique polaire $I_0 = \int_S \rho^2\,dS$ ; on le coupe ici en deux, $I_0 = I_{Gy} + I_{Gz}$ ;
- le cours [efforts tranchants et moments fléchissants](efforts-tranchants-moments-flechissants.md) donne $M_{fz}$, qui fait tourner la section autour de $(G, \vec{z})$ ;
- le [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) donne les intégrales en bandes.

La suite utilise $I_{Gz}$ partout. Les [contraintes normales en flexion](contraintes-flexion.md) s'écrivent $\sigma = -M_{fz}\,y/I_{Gz}$ et se dimensionnent avec $W_{el}$. La [déformée](deformee-fleche.md) vient de $E\,I_{Gz}\,y'' = M_{fz}$. Le flambement (fil 4) se calcule avec le plus petit moment quadratique de la section.

# Exemple travaillé

**Pour le bras de la potence, on compare quatre formes de même aire $S = 2\,395$ mm², celle d'un IPE 180. Elles ont donc la même masse. Ce sont un rond plein, un carré, un rectangle de rapport 2:1 posé sur chant et l'IPE 180. Calculer $I_{Gz}$ et $W_{el}$ de chacune.**

![Quatre sections de même aire S = 2 395 mm², dessinées à la même échelle : 1. rond plein d = 55,2 mm ; 2. carré de 48,9 mm ; 3. rectangle 34,6 × 69,2 mm sur chant ; 4. IPE 180 (h = 180 mm, b = 91 mm, congés non dessinés) ; l'axe de flexion z passe par G](img/mqu-sections.svg)

**Étape 1, les dimensions à aire donnée.** On isole la dimension dans chaque formule d'aire.

- Rond : $S = \pi d^2/4$, donc $d = \sqrt{4S/\pi} = \sqrt{4 \times 2\,395/\pi} \approx 55{,}22$ mm.
- Carré : $S = a^2$, donc $a = \sqrt{2\,395} \approx 48{,}94$ mm.
- Rectangle 2:1 : $h = 2b$ et $S = 2b^2$, donc $b = \sqrt{2\,395/2} \approx 34{,}60$ mm et $h \approx 69{,}21$ mm.

**Étape 2, les moments quadratiques.** On écrit chaque formule en fonction de $S$, puis on remplace.

:::: calcul Moments quadratiques à aire donnée
- [3] Rond : on part de $I_{Gz} = \pi d^4/64$ et de l'aire $S = \pi d^2/4$, d'où $d^2 = 4S/\pi$.
- [4] On élève au carré, $d^4 = (d^2)^2 = 16\,S^2/\pi^2$, puis on remplace et l'on simplifie par $16\,\pi$ :

  $$I_{Gz} = \frac{\pi}{64} \times \frac{16\,S^2}{\pi^2} = \frac{S^2}{4\,\pi}$$

- [3] Carré de côté $a$ : $I_{Gz} = a \times a^3/12 = a^4/12$, et $a^4 = (a^2)^2 = S^2$, donc $I_{Gz} = S^2/12$.
- [3] Rectangle sur chant : $I_{Gz} = b\,h^3/12 = (b\,h) \times h^2/12 = S\,h^2/12$.
- [4] Avec $h = 2b$ : $S = b\,h = 2\,b^2$ et $h^2 = 4\,b^2 = 2\,S$, donc $I_{Gz} = S \times 2\,S/12 = S^2/6$.
- [2] Application numérique, avec $S^2 = 2\,395^2 = 5\,736\,025$ mm⁴ :

  $$I_{Gz,\text{rond}} = \frac{5\,736\,025}{4\,\pi} \approx 456\,458 \text{ mm}^4$$

- [1] Résultat : rond $\approx 456\,458$ mm⁴ ; carré $S^2/12 \approx 478\,002$ mm⁴ ; rectangle $S^2/6 \approx 956\,004$ mm⁴ ; IPE 180, au catalogue, $13{,}17 \times 10^6$ mm⁴.

::::

**Étape 3, les modules de flexion.** $W_{el} = I_{Gz}/v$, avec $v$ la demi-hauteur, car les quatre sections sont symétriques :

$$W_{el,\text{rond}} = \frac{456\,458}{27{,}61} \approx 16\,532 \text{ mm}^3$$

De même : carré, $478\,002/24{,}47 \approx 19\,535$ mm³ ; rectangle, $956\,004/34{,}60 \approx 27\,626$ mm³ ; IPE 180, $146{,}3 \times 10^3$ mm³.

**Étape 4, vérifier.** Les sections sont symétriques ($v' = v$) : le rendement $\rho = I_{Gz}/(S\,v^2)$ doit valoir 1/4 pour le rond et 1/3 pour le carré :

$$\rho_{\text{rond}} = \frac{456\,458}{2\,395 \times 27{,}61^2} \approx 0{,}250 \;✓$$

Pour le carré, $478\,002/(2\,395 \times 24{,}47^2) \approx 0{,}333$ ✓.

```python run
import math

AREA = 2395.0  # mm², IPE 180
IPE_INERTIA = 13.17e6  # mm⁴, IPE 180 (catalogue)
IPE_HALF_HEIGHT = 90.0  # mm, v = h/2
d = math.sqrt(4 * AREA / math.pi)
a = math.sqrt(AREA)
b = math.sqrt(AREA / 2)
h = 2 * b
sections = {
    "rond": (math.pi * d ** 4 / 64, d / 2),
    "carré": (a ** 4 / 12, a / 2),
    "rectangle 2:1": (b * h ** 3 / 12, h / 2),
    "IPE 180": (IPE_INERTIA, IPE_HALF_HEIGHT),
}
for name, (inertia, v) in sections.items():
    w_el = inertia / v
    rho = inertia / (AREA * v ** 2)
    rho_fr = f"{rho:.3f}".replace(".", ",")
    print(f"{name} : I = {inertia:.0f} mm⁴, W = {w_el:.0f} mm³,"
          f" rendement = {rho_fr}")
```

![Graphe en barres exact, quatre sections de même aire 2 395 mm² : I_Gz en 10⁶ mm⁴ = 0,456 (rond), 0,478 (carré), 0,956 (rectangle 2:1), 13,17 (IPE 180) ; W_el en 10³ mm³ = 16,5 ; 19,5 ; 27,6 ; 146,3](img/mqu-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Le rond et le carré sont presque égaux ; le rectangle sur chant double le carré ; l'IPE 180 vaut 27,6 fois le carré.
- **Panneau 2.** L'écart se réduit pour $W_{el}$, car l'IPE est haut ($v = 90$ mm) : 7,5 fois le carré.
- **Interprétation.** À masse égale, l'IPE 180 supporte un moment 7,5 fois plus grand que le carré plein, à contrainte égale. Encore faut-il le tenir pour qu'il ne se couche pas de côté.

**Étape 5, interpréter.** Pour la même masse d'acier, la forme seule multiplie la résistance à la flexion par 7,5 et la rigidité par 27,6. C'est pourquoi les bras de potence, les poutres de pont roulant et les bâtis de machines sont des profilés ou des caissons, presque jamais des barres pleines.

# Pièges classiques

> **Piège classique** : confondre la largeur et la hauteur. **Copie fautive :** « règle à plat : $I_{Gz} = 3 \times 30^3 / 12 = 6\,750$ mm⁴ ». **Diagnostic :** la dimension au cube est celle qui est perpendiculaire à l'axe de flexion, ici 3 mm. **Correction :** $30 \times 3^3 / 12 = 67{,}5$ mm⁴, soit 100 fois moins.

> **Piège n°2** : additionner des moments pris sur des axes différents. **Copie fautive :** « exercice 2 : $1\,109\,167 + 10\,000 \approx 1{,}12 \times 10^6$ mm⁴ ». **Diagnostic :** chaque terme est pris sur l'axe de son propre rectangle. **Correction :** on transporte d'abord par Huygens ; on trouve $3{,}19 \times 10^6$ mm⁴.

> **Piège n°3** : prendre le $I_z$ du catalogue. **Copie fautive :** « IPE 180 debout : 100,9 cm⁴ ». **Diagnostic :** l'axe $y$ des catalogues européens est parallèle aux semelles. **Correction :** notre $I_{Gz}$ est leur $I_y$, 1 317 cm⁴, 13 fois plus. La valeur 100,9 est celle du profilé couché.

> **Piège n°4** : soustraire des modules de flexion. **Copie fautive :** « tube de l'exercice 3 : $W_{el} = 40 \times 80^2 / 6 - 34 \times 74^2 / 6 \approx 11\,636$ mm³ ». **Diagnostic :** les deux rectangles n'ont pas le même $v$. **Correction :** on soustrait les moments quadratiques, puis on divise par 40 mm : 13 963 mm³.

> **Piège n°5** : prendre le plus petit $v$ d'une section non symétrique. **Copie fautive :** « exercice 2 : $W_{el} = 3\,185\,254 / 33{,}70 \approx 94\,518$ mm³ ». **Diagnostic :** la fibre du bas est bien plus loin de $G$. **Correction :** on divise par 86,30 mm : 36 907 mm³. L'erreur surestime la résistance 2,6 fois.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le bastaing de la mezzanine posé sur chant

**Difficulté : 1/5**

**Énoncé.** Une solive de mezzanine est un bastaing, une grosse planche de charpente, en sapin de 63 × 175 mm. On le pose **sur chant** : la hauteur de 175 mm est perpendiculaire à l'axe de flexion $(G, \vec{z})$, la largeur de 63 mm lui est parallèle.

1. Calculer l'aire de la section et placer son centre de gravité $G$.
2. Calculer $I_{Gz}$ avec la formule du rectangle, en mm⁴ puis en cm⁴.
3. Calculer $v$ et le module de flexion $W_{el}$.

**Solution**

1. **Aire et centre.** $S = 63 \times 175 = 11\,025$ mm². La section a deux axes de symétrie : $G$ est en son centre, à 87,5 mm de chaque face.
2. **Moment quadratique.** $I_{Gz} = 63 \times 175^3/12 \approx 28\,136\,719$ mm⁴, soit environ 2 814 cm⁴.
3. **Module.** $v = 175/2 = 87{,}5$ mm et $W_{el} = I_{Gz}/v = 321\,562{,}5$ mm³, soit environ 321,6 cm³.

::: demonstration

**Données.** Rectangle de largeur $b = 63$ mm parallèle à l'axe et de hauteur $h = 175$ mm perpendiculaire à l'axe.

**On cherche.** $S$, la position de $G$, $I_{Gz}$, $v$ et $W_{el}$.

**Raisonnement.** Démonstration directe : on applique la formule du rectangle, établie dans la partie « Les formules » en sommant les bandes $b\,y^2\,dy$.

:::: calcul Rectangle posé sur chant
- [3] Moment quadratique du rectangle, la hauteur $h$ étant perpendiculaire à l'axe :

  $$I_{Gz} = \frac{b\,h^3}{12}$$

- [3] La fibre la plus éloignée de $G$ est la face haute ou la face basse, $v = h/2$. On divise :

  $$W_{el} = \frac{b\,h^2}{6}$$

- [4] La fonction $y \mapsto b\,y^2$ vaut 0 sur l'axe et grandit vers les faces : les deux quarts extérieurs de la hauteur apportent $1 - (1/2)^3 = 7/8$ de l'intégrale.
- [2] Application numérique : $I_{Gz} = 63 \times 175^3 / 12 \approx 28\,136\,719$ mm⁴, soit environ 2 814 cm⁴, car 1 cm⁴ $= 10^4$ mm⁴.
- [1] Résultat :

  $$W_{el} = \frac{63 \times 175^2}{6} = 321\,562{,}5 \text{ mm}^3$$

::::

**Conclusion.** $S = 11\,025$ mm², $G$ au centre ; $I_{Gz} \approx 28\,136\,719$ mm⁴ (environ 2 814 cm⁴) ; $v = 87{,}5$ mm et $W_{el} = 321\,562{,}5$ mm³.

:::

```python run
WIDTH = 63.0  # mm, parallel to the bending axis
HEIGHT = 175.0  # mm, perpendicular to the bending axis
BANDS = 1000  # number of strips for the numerical sum
MM4_PER_CM4 = 1e4


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


area = WIDTH * HEIGHT
inertia = WIDTH * HEIGHT ** 3 / 12
v = HEIGHT / 2
dy = HEIGHT / BANDS
strips = [-v + (k + 0.5) * dy for k in range(BANDS)]
numeric = sum(WIDTH * y ** 2 * dy for y in strips)
outer = sum(WIDTH * y ** 2 * dy for y in strips if abs(y) > v / 2)
print(f"S = {fr(area)} mm²")
print(f"I_Gz = {fr(inertia)} mm⁴ (somme de {BANDS} bandes : {fr(numeric)})")
print(f"I_Gz ≈ {fr(inertia / MM4_PER_CM4)} cm⁴")
print(f"v = {fr(v, 1)} mm, W_el = {fr(inertia / v, 1)} mm³")
print(f"part des deux quarts extérieurs = {fr(100 * outer / numeric, 1)} %")
```

![Exercice 1 : graphe exact de la fonction b y² = 63 y² pour y de −87,5 à 87,5 mm, en 10³ mm³ ; l'aire sous la courbe vaut I_Gz ≈ 28 136 719 mm⁴ ; la courbe vaut 482,3 × 10³ mm³ sur les faces et 0 sur l'axe ; les deux quarts extérieurs, au-delà de |y| = 43,75 mm, portent 87,5 % de l'aire](img/mqu-bastaing.svg)

**Sur le graphe.**

- **Parabole bleue.** Chaque bande d'épaisseur $dy$ apporte $63\,y^2\,dy$ : rien sur l'axe, 482,3 × 10³ mm³ par millimètre de hauteur sur les faces.
- **Aire colorée.** L'aire sous la parabole est exactement $I_{Gz} \approx 28\,136\,719$ mm⁴ ; la partie foncée, au-delà de $|y| = 43{,}75$ mm, en représente 87,5 %.
- **Interprétation.** Le bois du milieu de la hauteur travaille peu en flexion : c'est pourquoi on pose le bastaing sur chant et non à plat.

## Exercice 2 — Section en T soudée

**Difficulté : 2/5**

Une poutre de support de rail est faite d'une semelle de 120 × 10 mm soudée en haut d'une âme de 10 × 110 mm (hauteur totale 120 mm).

1. Placer le centre de gravité $G$ depuis la base.
2. Calculer $I_{Gz}$ par le théorème de Huygens.
3. Calculer $v$ en haut et en bas, puis $W_{el}$.

**Solution**

1. **Centre de gravité.** Âme : $S_1 = 1\,100$ mm², $y_1 = 55$ mm ; semelle : $S_2 = 1\,200$ mm², $y_2 = 115$ mm. Donc $y_G = 198\,500/2\,300 \approx 86{,}30$ mm.
2. **Moment quadratique.** $I_{Gz} \approx 3{,}185 \times 10^6$ mm⁴, dont 65 % viennent des termes de transport.
3. **Fibres extrêmes.** $v_{\text{haut}} = 33{,}70$ mm, $v_{\text{bas}} = 86{,}30$ mm ; on garde $v = 86{,}30$ mm et $W_{el} \approx 36\,907$ mm³.

::: demonstration

**Données.** Âme $10 \times 110$, de la base à 110 mm ; semelle $120 \times 10$, de 110 à 120 mm.

**On cherche.** $y_G$, $I_{Gz}$, $v_{\text{haut}}$, $v_{\text{bas}}$ et $W_{el}$.

**Raisonnement.** Démonstration directe : barycentre des aires pour $G$, puis Huygens pour chaque rectangle, puis somme sur l'axe commun.

:::: calcul Section en T par Huygens
- [3] Barycentre des deux rectangles, hauteurs mesurées depuis la base :

  $$y_G = \frac{S_1\,y_1 + S_2\,y_2}{S_1 + S_2}$$

- [3] Huygens pour chaque rectangle, puis somme sur l'axe commun $(G, \vec{z})$, avec $d_1 = y_G - y_1$ et $d_2 = y_2 - y_G$ :

  $$I_{Gz} = \left(I_{G_1 z} + S_1\,d_1^2\right) + \left(I_{G_2 z} + S_2\,d_2^2\right)$$

- [2] Application numérique : $y_G = (1\,100 \times 55 + 1\,200 \times 115)/2\,300 \approx 86{,}30$ mm.
- [4] Distances au centre $G$ : $d_1 = 86{,}30 - 55 = 31{,}30$ mm pour l'âme, $d_2 = 115 - 86{,}30 = 28{,}70$ mm pour la semelle ; dans les produits, on garde les valeurs non arrondies.
- [3] Âme, moment propre puis transport :

  $$I_1 = \frac{10 \times 110^3}{12} + 1\,100 \times 31{,}30^2 \approx 1\,109\,167 + 1\,077\,958$$

- [3] Semelle, moment propre puis transport :

  $$I_2 = \frac{120 \times 10^3}{12} + 1\,200 \times 28{,}70^2 \approx 10\,000 + 988\,129$$

- [2] $I_{Gz} = I_1 + I_2 \approx 3\,185\,254$ mm⁴.
- [4] Fibres extrêmes : $v_{\text{haut}} = 120 - 86{,}30 = 33{,}70$ mm et $v_{\text{bas}} = 86{,}30$ mm ; la plus grande est en bas.
- [1] Résultat :

  $$I_{Gz} \approx 3{,}185 \times 10^6 \text{ mm}^4 \qquad W_{el} = \frac{3\,185\,254}{86{,}30} \approx 36\,907 \text{ mm}^3$$

::::

**Conclusion.** $G$ est à 86,30 mm de la base ; $I_{Gz} \approx 3{,}185 \times 10^6$ mm⁴ ; $v = 86{,}30$ mm (fibre du bas) et $W_{el} \approx 36\,907$ mm³.

:::

```python run
TOTAL_HEIGHT = 120.0  # mm
web = (10.0, 110.0, 55.0)  # b, h, centre height (mm)
flange = (120.0, 10.0, 115.0)
parts = [web, flange]
area = sum(b * h for b, h, _ in parts)
y_g = sum(b * h * y for b, h, y in parts) / area
inertia = sum(b * h ** 3 / 12 + b * h * (y - y_g) ** 2
              for b, h, y in parts)
v_top = TOTAL_HEIGHT - y_g
v_bottom = y_g
print(f"yG = {y_g:.2f} mm".replace(".", ","))
print(f"I_Gz = {inertia:.0f} mm⁴")
print(f"v haut = {v_top:.2f} mm, v bas = {v_bottom:.2f} mm"
      .replace(".", ","))
print(f"W_el = {inertia / max(v_top, v_bottom):.0f} mm³")
```

![Section en T soudée : semelle 120 × 10 en haut, âme 10 × 110 ; G à 86,30 mm de la base, v haut = 33,70 mm, v bas = 86,30 mm ; graphe en barres exact des quatre termes de I_Gz en 10⁶ mm⁴ : âme propre 1,109, transport âme 1,078, semelle propre 0,010, transport semelle 0,988 ; total 3,185](img/mqu-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** $G$ est haut, près de la semelle ; la fibre du bas est 2,6 fois plus loin que celle du haut.
- **Panneau 2.** Le moment propre de la semelle (0,010) est négligeable ; son transport (0,988) compte 99 fois plus.
- **Interprétation.** Sans Huygens, on oublierait 2,07 × 10⁶ mm⁴, soit 65 % du total.

## Exercice 3 — Tube rectangulaire contre plat

**Difficulté : 3/5**

Un montant fléchit autour d'un axe horizontal. On compare un plat de 80 × 3 mm et un tube rectangulaire de 80 × 40 × 3 mm : hauteur 80 mm, largeur 40 mm, paroi 3 mm, angles vifs.

1. Calculer $I_{Gz}$ et $W_{el}$ du plat posé à plat, puis sur chant.
2. Calculer $I_{Gz}$ et $W_{el}$ du tube, par soustraction.
3. Comparer le tube et le plat sur chant, à masse rapportée.

**Solution**

1. **Plat.** À plat ($b = 80$, $h = 3$) : 180 mm⁴ et 120 mm³. Sur chant ($b = 3$, $h = 80$) : 128 000 mm⁴ et 3 200 mm³.
2. **Tube.** $I_{Gz} = (40 \times 80^3 - 34 \times 74^3)/12 \approx 558\,532$ mm⁴ ; $W_{el} \approx 13\,963$ mm³.
3. **Comparaison.** Aires 684 mm² et 240 mm² : le tube pèse 2,85 fois plus, mais son $W_{el}$ est 4,36 fois plus grand. À masse égale, il fait donc $4{,}36 / 2{,}85 \approx 1{,}53$ fois mieux.

::: demonstration

**Données.** Plat $80 \times 3$ ; tube extérieur $40 \times 80$, intérieur $(40 - 6) \times (80 - 6) = 34 \times 74$, tous deux centrés sur $G$.

**On cherche.** $I_{Gz}$ et $W_{el}$ de chaque section ; la fonction $I_{Gz}(h)$ d'un plat de base $b = 3$ mm.

**Raisonnement.** Démonstration directe : formule du rectangle pour le plat, soustraction de deux rectangles de même centre pour le tube.

:::: calcul Plat et tube rectangulaire
- [3] Rectangle, avec $v = h/2$ ; puis tube, vide de $b_i \times h_i$ sur le même axe :

  $$I_{Gz} = \frac{b\,h^3}{12} \qquad I_{Gz} = \frac{b\,h^3 - b_i\,h_i^3}{12}$$

- [3] Plat à plat, la hauteur perpendiculaire à l'axe vaut 3 mm :

  $$I_{Gz} = \frac{80 \times 3^3}{12} = 180 \text{ mm}^4 \qquad W_{el} = \frac{180}{1{,}5} = 120 \text{ mm}^3$$

- [3] Plat sur chant, la hauteur vaut 80 mm ; $v = 40$ mm :

  $$I_{Gz} = \frac{3 \times 80^3}{12} = 128\,000 \text{ mm}^4 \qquad W_{el} = \frac{128\,000}{40} = 3\,200 \text{ mm}^3$$

- [4] Base fixée $b = 3$ mm : la fonction $I_{Gz}(h) = 3\,h^3/12$ est en $h^3$ ; doubler $h$ (40 → 80 mm) multiplie $I_{Gz}$ par $2^3 = 8$.
- [3] Tube : le rectangle plein et le vide ont le même centre $G$ ; on soustrait :

  $$I_{Gz} = \frac{40 \times 80^3 - 34 \times 74^3}{12}$$

- [4] $40 \times 512\,000 = 20\,480\,000$ et $34 \times 405\,224 = 13\,777\,616$ ; la différence vaut $6\,702\,384$, divisée par 12.
- [2] $I_{Gz} \approx 558\,532$ mm⁴ et $W_{el} = 558\,532/40 \approx 13\,963$ mm³.
- [4] Aires : $80 \times 3 = 240$ mm² pour le plat, $40 \times 80 - 34 \times 74 = 684$ mm² pour le tube.
- [1] Résultat :

  $$\frac{W_{el,\text{tube}}}{W_{el,\text{plat}}} = \frac{13\,963}{3\,200} \approx 4{,}36 \qquad \frac{S_{\text{tube}}}{S_{\text{plat}}} = \frac{684}{240} = 2{,}85$$

::::

**Conclusion.** Plat à plat : 180 mm⁴ et 120 mm³. Sur chant : 128 000 mm⁴ et 3 200 mm³. Tube : 558 532 mm⁴ et 13 963 mm³, soit 4,36 fois le plat sur chant pour 2,85 fois sa masse.

:::

```python run
FLAT_WIDTH = 80.0  # mm
FLAT_THICKNESS = 3.0  # mm
TUBE_WIDTH = 40.0  # mm
TUBE_HEIGHT = 80.0  # mm
WALL = 3.0  # mm


def rect_inertia(b, h):
    """Second moment of area of a b × h rectangle about its own axis, mm⁴."""
    return b * h ** 3 / 12


inner_width = TUBE_WIDTH - 2 * WALL  # 34 mm
inner_height = TUBE_HEIGHT - 2 * WALL  # 74 mm
flat = rect_inertia(FLAT_WIDTH, FLAT_THICKNESS)
edge = rect_inertia(FLAT_THICKNESS, FLAT_WIDTH)
tube = (rect_inertia(TUBE_WIDTH, TUBE_HEIGHT)
        - rect_inertia(inner_width, inner_height))
w_flat = flat / (FLAT_THICKNESS / 2)
w_edge = edge / (FLAT_WIDTH / 2)
w_tube = tube / (TUBE_HEIGHT / 2)
print(f"plat à plat : I = {flat:.0f} mm⁴, W = {w_flat:.0f} mm³")
print(f"plat sur chant : I = {edge:.0f} mm⁴, W = {w_edge:.0f} mm³")
print(f"tube : I = {tube:.0f} mm⁴, W = {w_tube:.0f} mm³")
print(f"rapport des W = {w_tube / w_edge:.2f}".replace(".", ","))
flat_area = FLAT_WIDTH * FLAT_THICKNESS
tube_area = TUBE_WIDTH * TUBE_HEIGHT - inner_width * inner_height
ratio = tube_area / flat_area
print(f"rapport des aires = {ratio:.2f}".replace(".", ","))
for h in (40, 80):
    print(f"h = {h} mm : I = {rect_inertia(FLAT_THICKNESS, h):.0f} mm⁴")
```

![Graphe exact I_Gz(h) = b h³ / 12 d'un plat de base b = 3 mm, pour h de 0 à 100 mm : 16 000 mm⁴ pour h = 40 mm et 128 000 mm⁴ pour h = 80 mm ; doubler h multiplie I_Gz par 8](img/mqu-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** $I_{Gz}$ croît comme $h^3$ : la courbe reste plate pour les petites hauteurs puis monte vite.
- **Points orange.** 16 000 mm⁴ à $h = 40$ mm, 128 000 mm⁴ à $h = 80$ mm : hauteur doublée, $I_{Gz}$ multiplié par 8.
- **Interprétation.** Le plat sur chant est efficace mais très mince : il se couche de côté sous charge (**déversement**, instabilité voisine du flambement du fil 4). Le tube garde la hauteur et ajoute des parois qui le tiennent.

## Exercice 4 — L'axe de la poulie : rond plein ou tube de même masse ?

**Difficulté : 3/5**

**Énoncé.** L'axe qui porte la poulie du palan travaille en flexion. Le bureau d'études compare deux solutions de même longueur, dans le même acier. L'une est un rond plein de diamètre 40 mm. L'autre est un tube de diamètre extérieur $D = 50$ mm et de diamètre intérieur $d = 30$ mm.

1. Vérifier que les deux sections ont la même aire, donc la même masse.
2. Calculer $I_{Gz}$ et $W_{el}$ de chacune.
3. On garde l'aire $S = 400\,\pi$ mm² et l'on fait varier le diamètre intérieur $d$. Exprimer $I_{Gz}$ en fonction de $d$, puis dire ce qui limite l'évidement.

**Solution**

1. **Aires.** Rond plein : $\pi \times 40^2/4 = 400\,\pi \approx 1\,256{,}6$ mm². Tube : $\pi\,(50^2 - 30^2)/4 = \pi \times 1\,600/4 = 400\,\pi$ mm² : les deux aires sont égales.
2. **Modules.** Rond plein : $I_{Gz} = 40\,000\,\pi \approx 125\,664$ mm⁴ et $W_{el} \approx 6\,283$ mm³. Tube : $I_{Gz} = 85\,000\,\pi \approx 267\,035$ mm⁴ et $W_{el} \approx 10\,681$ mm³. Le tube est 2,125 fois plus raide et son module est 1,70 fois plus grand.
3. **Fonction.** $D^2 = 1\,600 + d^2$, d'où $I_{Gz}(d) = \pi\,(40\,000 + 50\,d^2)$ mm⁴ : plus le tube est creux, plus il est raide. La limite est la paroi, $e = (D - d)/2$, qui devient mince et se cabosse sous le moyeu de la poulie.

::: demonstration

**Données.** Rond plein de diamètre 40 mm ; tube $D = 50$ mm, $d = 30$ mm ; les deux cercles du tube ont le même centre $G$.

**On cherche.** Les aires, $I_{Gz}$ et $W_{el}$ des deux sections, puis la fonction $I_{Gz}(d)$ à aire constante.

**Raisonnement.** Démonstration directe : formule du disque, puis soustraction du disque vide, qui a le même axe $(G, \vec{z})$ que le disque plein.

:::: calcul Rond plein, tube, puis tube à aire constante
- [3] Moment quadratique d'un disque de diamètre $D$, puis d'un tube :

  $$I_{Gz} = \frac{\pi\,D^4}{64} \qquad I_{Gz} = \frac{\pi\,(D^4 - d^4)}{64}$$

- [4] Rond plein : $40^4 = 2\,560\,000$ et $2\,560\,000/64 = 40\,000$, donc $I_{Gz} = 40\,000\,\pi$ ; avec $v = 20$ mm, $W_{el} = 2\,000\,\pi$ mm³.
- [4] Tube : $50^4 - 30^4 = 6\,250\,000 - 810\,000 = 5\,440\,000$ et $5\,440\,000/64 = 85\,000$, donc $I_{Gz} = 85\,000\,\pi$ ; avec $v = 25$ mm, $W_{el} = 3\,400\,\pi$ mm³.
- [4] Aire constante : $\pi\,(D^2 - d^2)/4 = 400\,\pi$ donne $D^2 = 1\,600 + d^2$ ; on remplace $D^4$ par $(1\,600 + d^2)^2$.
- [3] Le terme $d^4$ disparaît dans la différence :

  $$(1\,600 + d^2)^2 - d^4 = 1\,600^2 + 3\,200\,d^2$$

- [4] On divise par 64 : $1\,600^2/64 = 40\,000$ et $3\,200/64 = 50$. La fonction obtenue croît avec $d$.
- [1] Résultat :

  $$I_{Gz}(d) = \pi\,(40\,000 + 50\,d^2) \text{ mm}^4$$

::::

**Conclusion.** À masse égale, le tube 50 × 30 a $I_{Gz} \approx 267\,035$ mm⁴ contre 125 664 mm⁴ pour le rond plein (× 2,125). Son module est $W_{el} \approx 10\,681$ mm³ contre 6 283 mm³ (× 1,70) ; à aire fixée, $I_{Gz}(d) = \pi\,(40\,000 + 50\,d^2)$.

:::

```python run
import math

SOLID_D = 40.0  # mm
TUBE_D = 50.0  # mm, outer diameter
TUBE_d = 30.0  # mm, inner diameter


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


def tube_inertia(outer, inner):
    """Second moment of area of a tube about a diameter, mm⁴."""
    return math.pi * (outer ** 4 - inner ** 4) / 64


area_solid = math.pi * SOLID_D ** 2 / 4
area_tube = math.pi * (TUBE_D ** 2 - TUBE_d ** 2) / 4
i_solid = tube_inertia(SOLID_D, 0.0)
i_tube = tube_inertia(TUBE_D, TUBE_d)
w_solid = i_solid / (SOLID_D / 2)
w_tube = i_tube / (TUBE_D / 2)
print(f"aires : {fr(area_solid, 1)} et {fr(area_tube, 1)} mm²")
print(f"rond plein : I = {fr(i_solid)} mm⁴, W = {fr(w_solid)} mm³")
print(f"tube : I = {fr(i_tube)} mm⁴, W = {fr(w_tube)} mm³")
print(f"rapports : I × {fr(i_tube / i_solid, 3)}, W × {fr(w_tube / w_solid, 2)}")
for d in (0, 10, 20, 30, 40):
    outer = math.sqrt(SOLID_D ** 2 + d ** 2)
    wall = (outer - d) / 2
    print(f"d = {d} mm : D = {fr(outer, 2)} mm, paroi = {fr(wall, 2)} mm, "
          f"I = {fr(tube_inertia(outer, d))} mm⁴")
```

![Exercice 4 : graphe exact de I_Gz(d) = π (40 000 + 50 d²) mm⁴ à aire constante S = 400 π mm², pour d de 0 à 40 mm ; 125 664 mm⁴ pour le rond plein (d = 0) et 267 035 mm⁴ pour le tube 50 × 30 (d = 30 mm) ; paroi de 10 mm en d = 30 mm et de 8,28 mm en d = 40 mm](img/mqu-axe-poulie.svg)

**Sur le graphe.**

- **Courbe bleue.** $I_{Gz}(d)$ part de 125 664 mm⁴ avec une tangente horizontale, puis monte de plus en plus vite : la fonction est en $d^2$.
- **Points orange.** Le tube 50 × 30, en $d = 30$ mm, a 267 035 mm⁴ pour la même masse que le rond plein.
- **Interprétation.** Évider l'axe déplace la matière vers l'extérieur, là où elle travaille ; la paroi, qui passe de 10 mm à 8,28 mm entre $d = 30$ et $d = 40$ mm, fixe la limite.

## Exercice 5 — La poutre reconstituée soudée du chemin de roulement

**Difficulté : 4/5**

**Énoncé.** Le chemin de roulement d'un pont roulant est une poutre reconstituée soudée (PRS). Elle a une semelle inférieure de 150 × 12 mm, une âme de 8 × 300 mm et une semelle supérieure de 200 × 12 mm. Celle-ci est plus large parce qu'elle reçoit le rail. La hauteur totale vaut 324 mm.

La section n'est symétrique que par rapport à l'axe vertical.

1. Placer le centre de gravité $G$ depuis la base.
2. Calculer $I_{Gz}$ par le théorème de Huygens.
3. Calculer $v_{\text{haut}}$ et $v_{\text{bas}}$, puis le module $W_{el}$ à retenir.
4. Quelle part de $I_{Gz}$ les deux semelles portent-elles ? Calculer le rendement $\rho = I_{Gz}/(S\,v\,v')$.

**Solution**

1. **Centre.** $S = 1\,800 + 2\,400 + 2\,400 = 6\,600$ mm² et $y_G = 1\,162\,800/6\,600 \approx 176{,}18$ mm : $G$ est un peu au-dessus de la mi-hauteur, côté grande semelle.
2. **Moment quadratique.** $I_{Gz} \approx 118{,}93 \times 10^6$ mm⁴.
3. **Fibres extrêmes.** $v_{\text{haut}} \approx 147{,}82$ mm et $v_{\text{bas}} \approx 176{,}18$ mm ; on retient $v = 176{,}18$ mm, d'où $W_{el} \approx 675\,065$ mm³.
4. **Semelles.** Elles portent 84,5 % de $I_{Gz}$ avec 64 % de l'aire ; $\rho \approx 0{,}69$, comme un profilé IPE.

::: demonstration

**Données.** Depuis la base : semelle inférieure $150 \times 12$ ($y_1 = 6$ mm), âme $8 \times 300$ ($y_2 = 12 + 150 = 162$ mm), semelle supérieure $200 \times 12$ ($y_3 = 312 + 6 = 318$ mm).

**On cherche.** $y_G$, $I_{Gz}$, $v_{\text{haut}}$, $v_{\text{bas}}$, $W_{el}$, la part des semelles et $\rho$.

**Raisonnement.** Démonstration directe : barycentre des trois rectangles, puis, pour chacun, moment propre et transport sur l'axe commun $(G, \vec{z})$.

:::: calcul Poutre reconstituée soudée dissymétrique
- [3] Barycentre des trois rectangles, hauteurs mesurées depuis la base :

  $$y_G = \frac{S_1\,y_1 + S_2\,y_2 + S_3\,y_3}{S_1 + S_2 + S_3}$$

- [3] Huygens pour chaque rectangle, avec $d_i$ la distance de $G_i$ à $G$ :

  $$I_{Gz} = \sum_{i=1}^{3} \left(\frac{b_i\,h_i^3}{12} + S_i\,d_i^2\right)$$

- [2] Application numérique : $S = 6\,600$ mm². Le numérateur vaut $10\,800 + 388\,800 + 763\,200 = 1\,162\,800$, d'où $y_G \approx 176{,}18$ mm.
- [4] Distances à $G$ : $d_1 = 170{,}18$ mm, $d_2 = 14{,}18$ mm, $d_3 = 141{,}82$ mm ; dans les produits, on garde les valeurs non arrondies.
- [4] Semelle inférieure : $150 \times 12^3/12 = 21\,600$ et $1\,800 \times d_1^2 \approx 52\,131\,332$, total $\approx 52\,152\,932$ mm⁴.
- [4] Âme : $8 \times 300^3/12 = 18\,000\,000$ et $2\,400 \times d_2^2 \approx 482\,698$, total $\approx 18\,482\,698$ mm⁴.
- [4] Semelle supérieure : $200 \times 12^3/12 = 28\,800$ et $2\,400 \times d_3^2 \approx 48\,269\,752$, total $\approx 48\,298\,552$ mm⁴.
- [2] Les trois termes sont pris sur le même axe : $I_{Gz} \approx 118\,934\,182$ mm⁴. Les semelles en portent $(52\,152\,932 + 48\,298\,552)/118\,934\,182 \approx 84{,}5$ %.
- [4] Fibres extrêmes : $v_{\text{haut}} = 324 - 176{,}18 \approx 147{,}82$ mm et $v_{\text{bas}} \approx 176{,}18$ mm ; la plus grande est en bas.
- [4] Rendement : $S\,v\,v' = 6\,600 \times 176{,}18 \times 147{,}82 \approx 171{,}88 \times 10^6$ mm⁴, d'où $\rho \approx 0{,}69$.
- [1] Résultat :

  $$W_{el} = \frac{I_{Gz}}{v_{\text{bas}}} = \frac{118\,934\,182}{176{,}18} \approx 675\,065 \text{ mm}^3$$

::::

**Conclusion.** $G$ est à 176,18 mm de la base ; $I_{Gz} \approx 118{,}93 \times 10^6$ mm⁴ ; $v = 176{,}18$ mm (fibre du bas) et $W_{el} \approx 675\,065$ mm³ ; les semelles portent 84,5 % de $I_{Gz}$ et $\rho \approx 0{,}69$.

:::

```python run
TOTAL_HEIGHT = 324.0  # mm
# (width, height, centre height from the base), mm
BOTTOM_FLANGE = (150.0, 12.0, 6.0)
WEB = (8.0, 300.0, 162.0)
TOP_FLANGE = (200.0, 12.0, 318.0)
PARTS = {"semelle basse": BOTTOM_FLANGE, "âme": WEB, "semelle haute": TOP_FLANGE}


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


area = sum(b * h for b, h, _ in PARTS.values())
y_g = sum(b * h * y for b, h, y in PARTS.values()) / area
terms = {name: b * h ** 3 / 12 + b * h * (y - y_g) ** 2
         for name, (b, h, y) in PARTS.items()}
inertia = sum(terms.values())
v_top = TOTAL_HEIGHT - y_g
v_bottom = y_g
flanges = terms["semelle basse"] + terms["semelle haute"]
print(f"S = {fr(area)} mm², yG = {fr(y_g, 2)} mm")
for name, value in terms.items():
    print(f"{name} : {fr(value)} mm⁴")
print(f"I_Gz = {fr(inertia)} mm⁴")
print(f"v haut = {fr(v_top, 2)} mm, v bas = {fr(v_bottom, 2)} mm")
print(f"W_el = {fr(inertia / max(v_top, v_bottom))} mm³")
print(f"part des semelles = {fr(100 * flanges / inertia, 1)} %")
print(f"rendement = {fr(inertia / (area * v_top * v_bottom), 2)}")
```

![Exercice 5 : graphe exact de la fonction b(y) y² de la poutre reconstituée soudée, y mesuré depuis G de −176,18 à 147,82 mm, en 10⁶ mm³ ; deux pics étroits aux semelles (jusqu'à 4,66 en bas et 4,37 en haut), l'âme reste sous 0,22 ; l'aire totale vaut I_Gz ≈ 118,93 × 10⁶ mm⁴, dont 84,5 % sous les deux pics](img/mqu-prs.svg)

**Sur le graphe.**

- **Pics bleus.** Les semelles, larges et loin de $G$, donnent $b\,y^2$ jusqu'à 4,66 × 10⁶ mm³ en bas et 4,37 × 10⁶ mm³ en haut. Leurs deux aires font 84,5 % de $I_{Gz}$.
- **Plateau de l'âme.** Avec 8 mm de largeur, l'âme reste sous 0,22 × 10⁶ mm³ : elle relie surtout les semelles et reprend l'effort tranchant.
- **Interprétation.** La forme en I met la matière là où $y^2$ est grand : avec $\rho \approx 0{,}69$, la PRS est aussi bien dessinée qu'un IPE du commerce.

## Exercice 6 — Renforcer le bras de la potence

**Difficulté : 4/5**

Une potence plus ancienne de l'atelier a les mêmes dimensions que la nôtre ($L = 2$ m, charge $F = 4\,905$ N au bout), mais son bras est un IPE 160 en acier S235. Plutôt que de changer ce bras, on envisage de souder deux plats de 80 × 8 mm sur les faces extérieures des semelles.

- **Résistance pratique.** Coefficient de sécurité $s = 3$, choix pédagogique pour un appareil de levage : $R_{pe} = 235/3 \approx 78{,}3$ MPa.
- **Contrainte maximale.** On admet, ce que montre le [cours suivant](contraintes-flexion.md), que $\sigma_{\max} = |M_{fz}|_{\max}/W_{el}$.

![Exercice 6 : 1. potence, bras de 2 m encastré en haut du poteau, palan au bout avec F = 4 905 N ; 2. section du bras : IPE 160 (h = 160, b = 82) avec deux plats de 80 × 8 mm soudés sur les semelles, axe z par G](img/mqu-renfort.svg)

1. Calculer la contrainte maximale dans l'IPE 160 seul ; conclure.
2. Calculer le nouveau $I_{Gz}$ par Huygens, puis le nouveau $W_{el}$ et son gain.
3. Vérifier la résistance du bras renforcé et comparer avec le passage à un IPE 180.

**Solution**

1. **IPE 160 seul.** $|M_{fz}|_{\max} = F\,L = 9{,}81 \times 10^6$ N·mm à l'encastrement ; $\sigma_{\max} = 9{,}81 \times 10^6/108{,}7 \times 10^3 \approx 90{,}2$ MPa $> 78{,}3$ MPa : le bras ne convient pas.
2. **Bras renforcé.** $I_{Gz} \approx 17{,}73 \times 10^6$ mm⁴ ; $v = 88$ mm ; $W_{el} \approx 201{,}5 \times 10^3$ mm³, soit 1,85 fois plus.
3. **Décision.** $\sigma_{\max} \approx 48{,}7$ MPa $\leq 78{,}3$ MPa : le renfort convient. Un IPE 180 neuf ($\sigma_{\max} \approx 67{,}1$ MPa) conviendrait aussi, avec moins d'acier.

::: demonstration

**Données.** IPE 160 : $I_{Gz} = 8{,}693 \times 10^6$ mm⁴, $W_{el} = 108{,}7 \times 10^3$ mm³, $h = 160$ mm, $S = 2\,009$ mm² ; plats $80 \times 8$ ; $F = 4\,905$ N ; $L = 2\,000$ mm ; $R_{pe} = 78{,}3$ MPa ; poids propre du bras négligé devant $F$.

**On cherche.** $\sigma_{\max}$ avant renfort, $I_{Gz}$ et $W_{el}$ après, la fonction $W_{el}(t)$ pour une épaisseur de plat $t$, et la décision.

**Raisonnement.** Démonstration directe : le moment maximal de la console est à l'encastrement ; chaque plat est transporté sur l'axe $(G, \vec{z})$ par Huygens.

:::: calcul Bras de potence renforcé par deux plats
- [3] Console chargée au bout : le moment est maximal à l'encastrement, avec le bras de levier $L$ :

  $$|M_{fz}|_{\max} = F\,L = 4\,905 \times 2\,000 = 9{,}81 \times 10^6 \text{ N·mm}$$

- [2] IPE 160 seul : $\sigma_{\max} = 9{,}81 \times 10^6 / 108\,700 \approx 90{,}2$ MPa, supérieur à 78,3 MPa.
- [4] La section renforcée reste symétrique : $G$ ne bouge pas. Le centre d'un plat est à $d = 80 + 8/2 = 84$ mm de $G$.
- [3] Un plat, moment propre puis transport, avec $S_p = 80 \times 8 = 640$ mm² :

  $$I_p = \frac{80 \times 8^3}{12} + 640 \times 84^2 \approx 3\,413 + 4\,515\,840$$

- [3] On ajoute les deux plats à l'IPE, tous calculés sur l'axe $(G, \vec{z})$ :

  $$I_{Gz} = 8{,}693 \times 10^6 + 2 \times 4\,519\,253 \approx 17{,}73 \times 10^6 \text{ mm}^4$$

- [4] La fibre la plus éloignée est la face extérieure d'un plat : $v = 80 + 8 = 88$ mm.
- [2] $W_{el} = 17{,}73 \times 10^6 / 88 \approx 201{,}5 \times 10^3$ mm³, et $201{,}5/108{,}7 \approx 1{,}85$.
- [4] Pour une épaisseur $t$ quelconque, chaque plat a son centre à $80 + t/2$ mm de $G$, et la fibre extrême est à $80 + t$ mm. La même démarche donne la fonction :

  $$W_{el}(t) = \frac{I_{\text{IPE}} + 2\left(80\,t^3/12 + 80\,t\,(80 + t/2)^2\right)}{80 + t}$$

- [4] Le module requis vaut $|M_{fz}|_{\max}/R_{pe}$, avec $R_{pe} = 235/3$ MPa non arrondi : $9{,}81 \times 10^6 \times 3/235 \approx 125{,}2 \times 10^3$ mm³.
- [1] Résultat :

  $$\sigma_{\max} = \frac{9{,}81 \times 10^6}{201{,}5 \times 10^3} \approx 48{,}7 \text{ MPa} \leq 78{,}3 \text{ MPa}$$

::::

Pour l'IPE 180, $\sigma_{\max} = 9{,}81 \times 10^6/146{,}3 \times 10^3 \approx 67{,}1$ MPa : il convient aussi. Son aire, 2 395 mm², vaut 1,19 fois celle de l'IPE 160 ; le bras renforcé en a $2\,009 + 1\,280 = 3\,289$ mm², 1,64 fois.

**Conclusion.** Le bras en IPE 160 seul travaille à 90,2 MPa, au-dessus de 78,3 MPa. Avec deux plats de 80 × 8, $I_{Gz} \approx 17{,}73 \times 10^6$ mm⁴, $W_{el} \approx 201{,}5 \times 10^3$ mm³ (gain × 1,85) et $\sigma_{\max} \approx 48{,}7$ MPa : le bras renforcé résiste.

:::

```python run
I_IPE = 8.693e6  # mm⁴, IPE 160 (catalogue)
W_IPE = 108.7e3  # mm³, IPE 160 (catalogue)
W_IPE_180 = 146.3e3  # mm³, IPE 180 (catalogue)
HALF_H = 80.0  # mm, h/2 of the IPE 160
PLATE_B = 80.0  # mm, plate width
PLATE_T = 8.0  # mm, chosen thickness
FORCE = 4905.0  # N
ARM = 2000.0  # mm
SAFETY_FACTOR = 3
RE = 235.0  # MPa, S235 steel
RPE = RE / SAFETY_FACTOR


def plate_inertia(t):
    """One plate of thickness t, own term plus Huygens transport, mm⁴."""
    distance = HALF_H + t / 2
    return PLATE_B * t ** 3 / 12 + PLATE_B * t * distance ** 2


def w_el(t):
    """Elastic section modulus of the reinforced IPE 160, mm³."""
    return (I_IPE + 2 * plate_inertia(t)) / (HALF_H + t)


moment = FORCE * ARM
i_new = I_IPE + 2 * plate_inertia(PLATE_T)
w_new = w_el(PLATE_T)
print(f"M max = {moment:.0f} N·mm")
print(f"sigma IPE 160 seul = {moment / W_IPE:.1f} MPa".replace(".", ","))
print(f"I renforcé = {i_new:.0f} mm⁴")
gain = f"{w_new / W_IPE:.2f}".replace(".", ",")
print(f"W renforcé = {w_new:.0f} mm³, gain = {gain}")
print(f"sigma renforcé = {moment / w_new:.1f} MPa".replace(".", ","))
print(f"W requis = {moment / RPE:.0f} mm³")
print(f"sigma IPE 180 = {moment / W_IPE_180:.1f} MPa".replace(".", ","))
```

![Graphe exact W_el(t) de l'IPE 160 renforcé par deux plats de 80 mm d'épaisseur t, de 0 à 12 mm : 108,7 × 10³ mm³ sans plat, 201,5 × 10³ mm³ pour t = 8 mm ; la droite W_el requis = 125,2 × 10³ mm³ est atteinte pour t = 1,45 mm](img/mqu-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** $W_{el}(t)$ croît presque linéairement : chaque millimètre de plat ajoute environ $11{,}6 \times 10^3$ mm³.
- **Droite rouge.** Le module requis, $125{,}2 \times 10^3$ mm³, est atteint dès $t \approx 1{,}45$ mm.
- **Points orange.** $108{,}7 \times 10^3$ mm³ sans plat, $201{,}5 \times 10^3$ mm³ avec 8 mm : la marge est large.
- **Interprétation.** L'épaisseur de 8 mm est un choix d'atelier, bien au-dessus du minimum. La marge servira pour ce que ce calcul oublie : le poids propre, les soudures et la fatigue.

**Décision : on renforce le bras de l'ancienne potence par deux plats de 80 × 8 mm (48,7 MPa). Pour une potence neuve, un IPE 180 seul (67,1 MPa) est plus léger et évite les soudures.**

Le calcul ne suffit pas à autoriser le travail. Souder sur un appareil de levage modifie sa structure : une personne compétente doit valider le projet, puis contrôler l'appareil avant sa remise en service.

C'est le profilé retenu dans le cours sur les [contraintes normales](contraintes-flexion.md) ; sa flèche au bout se calcule dans le cours sur la [déformée](deformee-fleche.md).

## Exercice 7 — Le bras en tube de la potence neuve (exercice pivot : épaisseur de tôle, poids propre compris)

**Difficulté : 5/5**

**Énoncé.** Pour la potence neuve ($L = 2$ m, $F = 4\,905$ N au bout), le bureau d'études chiffre une variante de l'IPE 180 de l'exercice 6. C'est un tube rectangulaire de 200 × 100 mm, hauteur verticale, angles supposés vifs, en acier S235 ($R_{pe} = 235/3 \approx 78{,}3$ MPa). Il reste à choisir l'épaisseur $t$ parmi celles du commerce : 3, 4, 5 ou 6 mm.

Le poids propre du bras n'est plus négligé : acier de masse volumique 7 850 kg/m³, $g = 9{,}81$ m/s². On admet $\sigma_{\max} = |M_{fz}|_{\max}/W_{el}$.

![Exercice 7 : 1. potence, bras de 2 m encastré en haut du poteau, palan au bout avec F = 4 905 N, poids propre q(t) réparti sur le bras ; 2. section du bras : tube rectangulaire 200 × 100 d'épaisseur t, axe z par G, v = 100 mm](img/mqu-tube-potence.svg)

**Rappel.** [Efforts tranchants et moments fléchissants](efforts-tranchants-moments-flechissants.md) : pour une console de longueur $L$ chargée au bout par $F$ et par son poids propre $q$, le moment à l'encastrement vaut $M_{fz}(0) = -F\,L - q\,L^2/2$ (exercice 2).

**Rappel.** [Dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md) : si $f$ est continue et change de signe sur $[a\,;\,b]$, on garde la moitié où le signe change ; après $n$ étapes, l'intervalle mesure $(b - a)/2^n$.

1. Exprimer l'aire $S(t)$, le moment quadratique $I_{Gz}(t)$ et le module $W_{el}(t)$.
2. Exprimer $|M_{fz}|_{\max}(t)$, poids propre compris.
3. On pose $f(t) = W_{el}(t) - |M_{fz}|_{\max}(t)/R_{pe}$. Vérifier que $f$ change de signe sur $[3\,;\,6]$, puis trouver son zéro $t^*$ à 0,01 mm près par dichotomie.
4. Choisir l'épaisseur du commerce et vérifier la contrainte.

**Solution**

1. **Section.** $S(t) = 200 \times 100 - (200 - 2t)(100 - 2t) = 600\,t - 4\,t^2$ mm² ; $I_{Gz}(t) = [100 \times 200^3 - (100 - 2t)(200 - 2t)^3]/12$ ; $W_{el}(t) = I_{Gz}(t)/100$.
2. **Moment.** $|M_{fz}|_{\max}(t) = F\,L + q(t)\,L^2/2$, avec $q(t) = \rho\,g\,S(t)$ ; pour $t = 5$ mm, $q \approx 0{,}223$ N/mm et $|M_{fz}|_{\max} \approx 10{,}26 \times 10^6$ N·mm.
3. **Zéro.** $f(3) \approx -33\,977$ mm³ et $f(6) \approx +47\,362$ mm³. Neuf étapes de dichotomie donnent $t^* \in [4{,}207\,;\,4{,}213]$, soit $t^* \approx 4{,}21$ mm.
4. **Choix.** L'épaisseur du commerce juste au-dessus est 5 mm : $\sigma_{\max} \approx 67{,}4$ MPa $\leq 78{,}3$ MPa. Avec 4 mm, $\sigma_{\max} \approx 82{,}0$ MPa : refusé.

**Décision : si la variante tube est retenue, ce sera le tube 200 × 100 × 5 (67,4 MPa). À 22,8 kg/m contre 18,8 kg/m, l'IPE 180 reste la solution la plus légère pour la potence neuve.** Avec son poids propre, il travaille à $10{,}18 \times 10^6 / 146{,}3 \times 10^3 \approx 69{,}6$ MPa : il convient toujours.

::: demonstration

**Données.** Tube $200 \times 100$, épaisseur $t$ ; $v = 100$ mm ; $F = 4\,905$ N ; $L = 2\,000$ mm ; $\rho = 7{,}85 \times 10^{-6}$ kg/mm³ ; $g = 9{,}81$ m/s² ; $R_{pe} = 235/3$ MPa.

**On cherche.** Les fonctions $S(t)$, $W_{el}(t)$, $|M_{fz}|_{\max}(t)$ et $f(t)$, le zéro $t^*$, puis l'épaisseur à retenir.

**Raisonnement.** Démonstration directe : soustraction du vide pour la section, moment de la console avec poids propre, puis encadrement du zéro de $f$ par dichotomie.

:::: calcul Épaisseur du tube par dichotomie
- [3] Le rectangle plein et le vide ont le même centre $G$ ; on soustrait :

  $$I_{Gz}(t) = \frac{100 \times 200^3 - (100 - 2t)(200 - 2t)^3}{12}$$

- [4] L'aire se développe : $20\,000 - (20\,000 - 600\,t + 4\,t^2) = 600\,t - 4\,t^2$ ; pour $t = 5$ mm, $S = 2\,900$ mm².
- [3] Console chargée au bout et par son poids propre, au même encastrement :

  $$|M_{fz}|_{\max}(t) = F\,L + \frac{\rho\,g\,S(t)\,L^2}{2}$$

- [4] Pour $t = 5$ mm : $q = 7{,}85 \times 10^{-6} \times 9{,}81 \times 2\,900 \approx 0{,}223$ N/mm et $q\,L^2/2 \approx 446\,649$ N·mm, soit 4,6 % de $F\,L = 9{,}81 \times 10^6$ N·mm.
- [4] La fonction $f$ est continue ; $f(3) \approx 94\,725 - 128\,702 < 0$ et $f(6) \approx 179\,391 - 132\,029 > 0$ : elle s'annule sur $[3\,;\,6]$.
- [4] Pour un intervalle de 3 mm ramené sous 0,01 mm, il faut $3/2^n \leq 0{,}01$, soit $n = 9$, car $3/512 \approx 0{,}006$.
- [2] Après les neuf étapes, $t^* \in [4{,}207\,;\,4{,}213]$, d'où $t^* \approx 4{,}21$ mm ; sans poids propre, on trouverait 4,04 mm.
- [4] Épaisseur du commerce juste au-dessus de $t^*$ : $t = 5$ mm, avec $W_{el}(5) \approx 152\,242$ mm³.
- [1] Résultat :

  $$\sigma_{\max} = \frac{10\,256\,649}{152\,242} \approx 67{,}4 \text{ MPa} \leq 78{,}3 \text{ MPa}$$

::::

**Conclusion.** Le zéro de $f$ est $t^* \approx 4{,}21$ mm ; le tube 200 × 100 × 5 travaille à 67,4 MPa et convient ; avec 4 mm, 82,0 MPa dépasse 78,3 MPa.

:::

```python run
OUTER_H = 200.0  # mm
OUTER_B = 100.0  # mm
FORCE = 4905.0  # N
ARM = 2000.0  # mm
DENSITY = 7850e-9  # kg/mm³
GRAVITY = 9.81  # m/s²
RPE = 235.0 / 3  # MPa
TOLERANCE = 0.01  # mm
LOW, HIGH = 3.0, 6.0  # mm, bracket of the root
STOCK = (3, 4, 5, 6)  # mm, commercial thicknesses
CHOSEN = 5  # mm, retained thickness
MM_PER_M = 1000


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


def area(t):
    return OUTER_H * OUTER_B - (OUTER_H - 2 * t) * (OUTER_B - 2 * t)


def modulus(t):
    inner = (OUTER_B - 2 * t) * (OUTER_H - 2 * t) ** 3
    return (OUTER_B * OUTER_H ** 3 - inner) / 12 / (OUTER_H / 2)


def moment(t, with_weight=True):
    q = DENSITY * GRAVITY * area(t) if with_weight else 0.0
    return FORCE * ARM + q * ARM ** 2 / 2


def f(t, with_weight=True):
    return modulus(t) - moment(t, with_weight) / RPE


def bisect(with_weight=True):
    low, high, steps = LOW, HIGH, 0
    while high - low > TOLERANCE:
        mid = (low + high) / 2
        if f(low, with_weight) * f(mid, with_weight) <= 0:
            high = mid
        else:
            low = mid
        steps += 1
    return low, high, steps


print(f"f(3) = {fr(f(LOW))} mm³, f(6) = {fr(f(HIGH))} mm³")
low, high, steps = bisect()
print(f"{steps} étapes : t* entre {fr(low, 3)} et {fr(high, 3)} mm")
print(f"sans poids propre : t* ≈ {fr(bisect(False)[0], 2)} mm")
for t in STOCK:
    sigma = moment(t) / modulus(t)
    verdict = "convient" if sigma <= RPE else "refusé"
    print(f"t = {t} mm : W = {fr(modulus(t))} mm³, "
          f"sigma = {fr(sigma, 1)} MPa, {verdict}")
print(f"t* ≈ {fr((low + high) / 2, 2)} mm, R_pe = {fr(RPE, 1)} MPa")
mass = area(CHOSEN) * DENSITY * MM_PER_M
print(f"masse du tube de {CHOSEN} mm = {fr(mass, 1)} kg/m")
```

![Exercice 7 : graphe exact, en fonction de l'épaisseur t de 2 à 7 mm, du module W_el(t) du tube 200 × 100 et du module requis M(t)/R_pe, poids propre compris, en 10³ mm³ ; les courbes se coupent en t* ≈ 4,21 mm (130,0 × 10³ mm³) ; pour t = 4 mm, W = 124,0 sous le requis 129,8 ; pour t = 5 mm, W = 152,2 au-dessus du requis 130,9](img/mqu-tube-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** $W_{el}(t)$ monte presque en ligne droite : environ 28 × 10³ mm³ par millimètre de tôle.
- **Courbe rouge.** Le module requis monte aussi, lentement, car le tube s'alourdit : de 128,7 à 132,0 × 10³ mm³ entre 3 et 6 mm.
- **Points orange.** Pour 4 mm, le module (124,0) reste sous le requis (129,8) ; pour 5 mm, il le dépasse nettement (152,2 contre 130,9).
- **Interprétation.** Le zéro $t^* \approx 4{,}21$ mm n'est pas une épaisseur du commerce ; on prend la suivante, 5 mm : la contrainte reste 14 % sous $R_{pe}$.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un plat de 60 × 10 mm fléchit autour d'un axe horizontal. Calculez son moment quadratique posé à plat, puis sur chant.
2. Deux morceaux ont la même aire. Leurs centres sont à 10 mm et à 30 mm de la base. Où est le centre de gravité de l'ensemble ?
3. Un petit plat de 500 mm² est à 40 mm de l'axe. Son moment quadratique propre est négligeable. Combien apporte-t-il ?
4. Une section a pour moment quadratique 2 000 000 mm⁴. Ses fibres extrêmes sont à 40 mm et à 50 mm de $G$. Calculez son module de flexion.
5. Cette question vient du cours sur les efforts tranchants et moments fléchissants. Une console de 2 m porte 3 000 N à son bout. On néglige son poids. Où est le plus grand moment, et combien vaut-il ?

**Solution**

1. **5 000 mm⁴ à plat, 180 000 mm⁴ sur chant.** La hauteur au cube passe de 10 à 60 mm. À revoir : [Le rectangle et le disque](#le-rectangle-et-le-disque).
2. **À 20 mm de la base.** Les aires sont égales : on prend la moyenne simple. À revoir : [Le centre de gravité d'une section composée](#le-centre-de-gravite-d-une-section-composee).
3. **800 000 mm⁴.** On multiplie 500 par 40 au carré. À revoir : [Le théorème de Huygens](#le-theoreme-de-huygens).
4. **40 000 mm³.** On divise par la plus grande distance, 50 mm. À revoir : [Le module de flexion](#le-module-de-flexion).
5. **À l'encastrement, 6 000 N·m.** On multiplie la force par toute la longueur. À revoir : [efforts tranchants et moments fléchissants](efforts-tranchants-moments-flechissants.md#la-methode-par-troncons).

## L'essentiel

- En flexion, la forme de la section compte plus que son aire : la matière loin de l'axe $(G, \vec{z})$ travaille le plus.
- Le centre de gravité d'une section composée est le barycentre des aires :
  - $\boldsymbol{y_G = \sum S_i\,y_i / \sum S_i}$
- Le moment quadratique, en mm⁴ :
  - $\boldsymbol{I_{Gz} = \int_S y^2\,dS}$
- Rectangle (hauteur $h$ perpendiculaire à l'axe) et disque :
  - $\boldsymbol{I_{Gz} = b\,h^3/12}$
  - $\boldsymbol{I_{Gz} = \pi d^4/64 = I_0/2}$
- Théorème de Huygens, puis somme sur l'axe commun :
  - $\boldsymbol{I_\Delta = I_{Gz} + S\,d^2}$
- Module de flexion, en mm³, avec $v$ la plus grande distance de $G$ à une fibre :
  - $\boldsymbol{W_{el} = I_{Gz}/v}$
- Rendement géométrique, indicateur de comparaison : 1/4 pour le disque, 1/3 pour le rectangle, environ 0,68 pour l'IPE 180.
  - $\boldsymbol{\rho = I_{Gz}/(S\,v\,v')}$
- Catalogue européen : le $I_y$ des tables est notre $I_{Gz}$ ; 1 cm⁴ = 10⁴ mm⁴.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Placer $G$ d'une section composée | $y_G = \sum S_i\,y_i / \sum S_i$ | Les formules, exercice 2 |
| Calculer $I_{Gz}$ d'un rectangle, d'un disque | $b\,h^3/12$, $\pi d^4/64$ | Les formules, exercices 1 et 4 |
| Transporter un moment quadratique | $I_\Delta = I_{Gz} + S\,d^2$ | Exercice 2, exercice 6 |
| Traiter un tube, un profil en I | soustraire le vide, même axe | Les formules, exercices 3 et 4 |
| Passer à la contrainte maximale | $W_{el} = I_{Gz}/v$, $v$ le plus grand | Exercices 1, 2, 5 et 6 |
| Lire un profilé dans un catalogue | $I_y$ (cm⁴) = notre $I_{Gz}$, $W_{el,y}$ (cm³) | Les formules |
| Comparer des formes à aire égale | rendement $\rho = I_{Gz}/(S\,v\,v')$ | Exemple travaillé |
| Renforcer une poutre existante | plats soudés loin de l'axe, Huygens | Exercice 6 |
| Voir où la matière travaille | aire sous $b(y)\,y^2$ égale à $I_{Gz}$ | Exercices 1 et 5 |
| Choisir une épaisseur de tube | zéro de $W_{el}(t) - \lvert M_{fz}\rvert_{\max}(t)/R_{pe}$ par dichotomie | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : moment quadratique, rectangle, disque, théorème de Huygens, poutre en I (p. 28 et 29).
- [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : définition d'une poutre et de sa ligne moyenne (p. 25).

## Vidéos et liens

- [Vidéo — La mécanique mais pas que : caractéristiques géométriques des sections planes](https://www.youtube.com/watch?v=lH104rxYv1w)
- [Vidéo — Bâtisseurs du Futur : moment quadratique et théorème de Huygens](https://www.youtube.com/watch?v=6LfeAi4t3zw)
- [YouTube — moment quadratique d'une section, cours de résistance des matériaux](https://www.youtube.com/results?search_query=moment+quadratique+section+rdm+cours)
- [YouTube — théorème de Huygens, section en T](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+huygens+moment+quadratique+section+en+T)
- [YouTube — lire un catalogue de profilés IPE](https://www.youtube.com/results?search_query=catalogue+profil%C3%A9s+IPE+module+de+flexion)
- [ArcelorMittal — poutrelles en I (gamme IPE 80 à 750 selon EN 10365)](https://constructalia.arcelormittal.com/en/products/i-sections)
- [British Steel — fiche des profilés européens IPE (h, b, A, Iy, Wel,y)](https://www.britishsteel.co.uk/wp-content/uploads/2026/02/british-steel-european-ipe-sections-datasheet.pdf)
- [STAD — fiche IPE 160](https://www.stad.fr/en/steel-beams-columns-stock-profile-ipe-160)
- [STAD — fiche IPE 180](https://www.stad.fr/en/steel-beams-columns-stock-profile-ipe-180)
- [Calcul intégral (cours de mathématiques du dépôt)](../../mathematiques/fil-1-linearite/calcul-integral.md)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
