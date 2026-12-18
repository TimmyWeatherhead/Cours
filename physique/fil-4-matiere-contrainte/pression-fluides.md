---
id: Timmy-PHY-MAC-PFLU-001
titre: Pression d'un gaz et force d'un vérin
niveau: debutant
classe: Seconde
tags: [seconde, pression, gaz, air comprimé, vérin, force pressante, bar, pression relative]
ordre: 2
resume: Un gaz sous pression pousse sur toutes les parois qu'il touche, perpendiculairement à chacune. Un vérin transforme cette pression en force, F = p × S, sur la face pleine du piston en sortie et sur la face annulaire, plus petite, en rentrée. Le manomètre lit une pression relative, au-dessus de l'atmosphère.
---

> **Fil rouge 4 (matière sous contrainte)** · **Vient de** : [pression, appuis et écrasement](pression-appuis.md) (3ème) · outil maths : [proportionnalité et racine carrée](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [loi de Hooke et traction](hooke-traction.md) et la [statique des fluides](../fil-7-fluides/pression-statique-fluides.md) (1ère), puis la [traction et la compression en résistance des matériaux](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) (BUT)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions » : modéliser une action par une force ; la pression d'un fluide n'est pas au programme de seconde, ce cours la présente en avance sur la première

# Ce que la notion représente

**Place dans les programmes.** Le programme de physique-chimie de Seconde (2019) modélise une action par une force, représentée par un vecteur, mais ne traite pas la pression d'un gaz. La pression d'un fluide, son interprétation par les chocs des molécules et les forces pressantes, avec la relation $F = P \times S$, sont au programme de l'enseignement de spécialité de physique-chimie de Première générale (partie « Description d'un fluide au repos ») : ce cours les emploie en avance, pour l'air comprimé de l'atelier.

## Un gaz pousse sur toutes les parois

<!-- zone-niveau gaz-parois : 3ème → Seconde -->
::: niveau 3ème
Au collège, une action exercée sur un objet est modélisée par une **force**, avec un point d'application, une direction, un sens et une valeur en newtons (N). Dans le cours de 3e [Pression, appuis et écrasement](pression-appuis.md), une **force pressante** est une force qui appuie sur une surface, perpendiculairement à elle, par exemple une pièce posée sur un établi.

Un gaz enfermé exerce lui aussi des forces pressantes, sans être un solide : l'air comprimé d'un réservoir pousse sur le fond, sur les côtés et sur le couvercle. Ces forces existent **partout** où l'air touche une paroi, et chacune est **perpendiculaire** à la paroi : elle fait un angle droit avec elle et pousse vers l'extérieur du réservoir. Exemple du cours (exercice 2) : le couvercle d'un réservoir à 6 bar, un disque de 200 mm de diamètre, est poussé vers le haut avec une force nette de ≈ 18 850 N, le poids d'une masse de ≈ 1 921 kg. Le calcul de la force exercée par un gaz sur une paroi n'est pas au programme de 3e : elle est étudiée en Première générale, dans l'enseignement de spécialité de physique-chimie.
:::

::: niveau Seconde
Dans le cours de 3ème, la pression décrivait un appui entre deux solides. Un gaz enfermé exerce lui aussi des forces pressantes : l'air comprimé d'un réservoir pousse sur le fond, sur les côtés et sur le couvercle. Ces forces existent **partout** où le gaz touche une paroi, et chacune est **perpendiculaire** à la paroi.
:::

<!-- zone-niveau chocs-molecules : 3ème → Seconde -->
::: niveau 3ème
Au collège, on décrit un gaz à l'échelle microscopique : il est fait de molécules très éloignées les unes des autres, qui s'agitent dans tous les sens et dans tout le volume offert. En s'agitant, elles heurtent sans arrêt les parois du réservoir. Chaque choc donne une toute petite poussée ; des milliards de chocs à chaque instant produisent la poussée de l'air sur la paroi.

Pour gonfler le réservoir de 0 à 6 bar lus au manomètre, on y fait entrer de plus en plus d'air sans changer son volume : il y a plus de molécules dans le même espace, donc plus de chocs sur chaque millimètre carré de paroi, et la pression augmente. Le lien entre les chocs des molécules et la pression n'est pas au programme de 3e : il est vu en Première générale, dans l'enseignement de spécialité de physique-chimie.
:::

::: niveau Seconde
À l'échelle microscopique, ce sont les chocs incessants des molécules du gaz contre la paroi qui produisent cette poussée. Plus on comprime l'air dans le même volume, plus les chocs sont nombreux, et plus la pression est grande.
:::

![Réservoir d'air comprimé à 6 bar : des flèches perpendiculaires à chaque paroi, sur le fond, les côtés et le dessus](img/vrn-fluide.svg)

::: facile
L'air comprimé pousse sur toutes les parois du réservoir.
Il pousse sur le fond, sur les côtés et sur le dessus.
Chaque poussée est **perpendiculaire** à la paroi.
Plus l'air est serré, plus il pousse fort.
:::

## Le vérin, convertisseur de pression en force

<!-- zone-niveau verin : 3ème → Seconde -->
::: niveau 3ème
Un **vérin pneumatique** est un tube fermé dans lequel glisse un **piston**, un disque relié à une **tige**. L'air comprimé entre d'un côté du piston et pousse sur sa face : la tige sort ou rentre et exerce sur la pièce une action de contact, qui la déplace, la serre ou pousse un chariot.

Dans le cours de 3e de ce site, [Pression, appuis et écrasement](pression-appuis.md), la pression se calcule par $p = F \div S$ : la force divisée par la surface. Le vérin s'en sert dans l'autre sens : chaque millimètre carré du piston reçoit la même force, et la force totale est cette force multipliée par le nombre de millimètres carrés, $F = p \times S$. Exemple du cours : à 6 bar, l'air pousse avec 0,6 N sur chaque mm² ; la face d'un piston de 50 mm de diamètre, un disque de rayon 25 mm, mesure $\pi \times 25^2 \approx 1\,963{,}5$ mm², et la tige sort avec $0{,}6 \times 1\,963{,}5 \approx 1\,178$ N.

Un vérin **double effet** a deux orifices. En **sortie**, l'air pousse sur la **face pleine**, le disque entier. En **rentrée**, il pousse sur l'autre face, d'où part la tige : la tige, un disque de 20 mm de diamètre, en cache $\pi \times 10^2 \approx 314{,}2$ mm². Il reste une couronne, la **face annulaire**, de $1\,963{,}5 - 314{,}2 = 1\,649{,}3$ mm², et la tige rentre avec $0{,}6 \times 1\,649{,}3 \approx 990$ N seulement. Les relations $p = F \div S$ et $F = p \times S$ ne sont pas au programme de physique-chimie de 3e, qui demande seulement de mesurer une pression ; les cours de 3e de ce site les présentent en avance, et $F = p \times S$ est écrite dans le programme de spécialité de physique-chimie de Première générale.
:::

::: niveau Seconde
Un **vérin pneumatique** est un tube fermé dans lequel glisse un **piston** relié à une **tige**. L'air comprimé entre d'un côté du piston et pousse sur sa face : la tige sort ou rentre avec une force qui déplace une pièce, serre une bride ou pousse un chariot.

Un vérin **double effet** a deux orifices. En **sortie**, l'air entre derrière le piston et pousse sur la **face pleine**, un disque entier. En **rentrée**, l'air entre devant le piston et pousse sur la **face annulaire** : c'est la face pleine moins la section de la tige, qui la cache en partie.
:::

![Vérin double effet en coupe : en sortie, l'air pousse sur la face pleine ; en rentrée, il pousse sur la face annulaire, autour de la tige](img/vrn-verin.svg)

La même pression agit donc sur deux surfaces différentes. Le schéma suivant en tire la conséquence.

```mermaid
flowchart TB
    A["Réseau d'air<br/>6 bar"] --> B["Sortie : face pleine<br/>grande surface"]
    A --> C["Rentrée : face annulaire<br/>surface réduite par la tige"]
    B --> D["Force de sortie<br/>la plus grande"]
    C --> E["Force de rentrée<br/>plus petite"]
```

> **À retenir** : un vérin transforme une pression en force en la multipliant par la surface du piston. En rentrée, la tige réduit la surface, et la force est plus petite.

::: facile
Un vérin est un tube avec un piston et une tige.
L'air pousse sur le piston.
La tige sort ou rentre.
Pour sortir, l'air pousse sur tout le disque du piston.
Pour rentrer, l'air pousse autour de la tige.
La surface est plus petite pour rentrer.
La force est plus petite pour rentrer.
:::

## Pression relative et pression absolue

<!-- zone-niveau pression-relative : 3ème → Seconde -->
::: niveau 3ème
Au collège, on rencontre la **pression atmosphérique** : l'air qui nous entoure pousse lui aussi sur tout ce qu'il touche, avec une pression de ≈ 1 bar, soit ≈ 100 000 Pa (le pascal, Pa, est l'unité de pression du cours de 3e : 1 Pa correspond à 1 N sur 1 m²).

Le **manomètre** du réseau d'atelier affiche 6 bar. Il ne donne pas toute la pression de l'air du réseau : il donne ce qu'elle a **en plus** de la pression atmosphérique. On l'appelle la **pression relative**. La pression comptée à partir du vide, où il n'y a plus d'air du tout, s'appelle la **pression absolue** : $6 + 1 = 7$ bar.

Pour la force d'un vérin, ce sont les 6 bar du manomètre qui comptent. L'air du réseau pousse le piston d'un côté avec 7 bar, mais l'air de l'atelier le pousse de l'autre côté avec 1 bar, en sens contraire : ces deux forces se retranchent, et il reste l'effet des $7 - 1 = 6$ bar. Les mots « pression relative » et « pression absolue » ne sont pas au programme de physique-chimie de 3e : ce sont des mots de l'atelier, que ce cours emploie dès la Seconde.
:::

::: niveau Seconde
Le **manomètre** du réseau d'atelier affiche 6 bar. Il mesure l'écart entre la pression de l'air du réseau et la pression atmosphérique, qui vaut ≈ 1 bar : c'est la **pression relative**. La **pression absolue**, comptée à partir du vide, vaut $6 + 1 = 7$ bar.

Pour la force d'un vérin, c'est la pression relative qui compte : l'air du réseau pousse d'un côté du piston, mais l'atmosphère pousse de l'autre côté. Les deux poussées se retranchent, et il reste la pression relative.
:::

![Échelle des pressions : le vide à 0, l'atmosphère à 1 bar, le réseau d'atelier à 7 bar absolus, soit 6 bar relatifs lus au manomètre](img/vrn-mano.svg)

::: facile
Le manomètre affiche 6 bar.
C'est la pression **en plus** de l'air autour de nous.
L'air autour de nous est à 1 bar.
Au total, l'air du réseau est à 7 bar.
Pour la force d'un vérin, on prend les 6 bar du manomètre.
:::

# Les formules

## La force pressante sur un piston

La force pressante exercée par un gaz à la pression $p$ sur une surface d'aire $S$ vaut :

$$F = p \times S$$

C'est la relation de la pression vue dans le cours de 3ème, écrite pour la force. À l'atelier, on convertit la pression en N/mm² et on garde la surface en mm² : la force sort en newtons.

$$1 \text{ bar} = 100\,000 \text{ Pa} = 0{,}1 \text{ N/mm}^2$$

**Ce que cela représente.**

- **Données.** Un vérin de diamètre 50 mm, dont la face pleine mesure ≈ 1 963,5 mm².
- **Méthode.** On multiplie la pression, en N/mm², par la surface, en mm².
- **Résultat.** Chaque bar de plus ajoute $0{,}1 \times 1\,963{,}5 \approx 196$ N : la force est **proportionnelle** à la pression. À 6 bar, le vérin pousse avec ≈ 1 178 N.
- **Interprétation.** Pour doubler la force d'un vérin, on peut doubler la pression ou doubler la surface du piston.

![Droite F ≈ 196,35 × p pour un vérin de diamètre 50 mm : à 6 bar, la force vaut ≈ 1 178 N](img/vrn-droite.svg)

## La surface des deux faces

La face pleine est un disque de diamètre $d$ ; la face annulaire est ce disque moins la section de la tige, de diamètre $d_t$ :

$$S_{\text{pleine}} = \frac{\pi \times d^2}{4}$$

$$S_{\text{annulaire}} = \frac{\pi \times (d^2 - d_t^2)}{4}$$

**Ce que cela représente.**

- **Données.** Un vérin de diamètre 50 mm, avec une tige de diamètre 20 mm.
- **Méthode.** On calcule le grand disque, puis on retire le disque de la tige.
- **Résultat.** La face pleine mesure ≈ 1 963,5 mm² ; la tige en cache ≈ 314,2 mm² ; la face annulaire mesure ≈ 1 649,3 mm².
- **Interprétation.** Ici, la face annulaire vaut 84 % de la face pleine : la force de rentrée est 16 % plus faible que la force de sortie.

![Face pleine d'un piston de diamètre 50 mm (≈ 1 963,5 mm²) et face annulaire avec une tige de 20 mm (≈ 1 649,3 mm²)](img/vrn-faces.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression relative de l'air, en bar ou en N/mm² | 6 bar, soit 0,6 N/mm² |
| $F$ | force pressante sur le piston, en N | force de sortie d'un vérin de bridage |
| $S$ | surface du piston qui reçoit l'air, en mm² | ≈ 1 963,5 mm² pour un diamètre de 50 mm |
| $d$ | diamètre du piston, en mm | diamètres normalisés : 32, 40, 50, 63, 80 mm |
| $d_t$ | diamètre de la tige, en mm | 20 mm pour un vérin de diamètre 50 ou 63 mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pression d'un appui<br/>p = F / S (3ème)"] --> N["Pression d'un gaz<br/>F = p × S (2nde)"]
    M["Proportionnalité<br/>(maths, 3ème)"] --> N
    N --> H["Loi de Hooke<br/>et traction (1ère)"]
    H --> R["Traction et<br/>compression (BUT)"]
    click P href "pression-appuis.md"
    click M href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click H href "hooke-traction.md"
    click R href "../../resistance-des-materiaux/fil-1-bases/traction-compression.md"
```

Dans le cours de 3ème, la [pression d'un appui](pression-appuis.md) disait si un contact marque la matière. Ici, la même relation sert dans l'autre sens : on part de la pression d'un circuit et on obtient une force. La force est [proportionnelle](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) à la pression, et aussi à la surface du piston.

En Première, la force du vérin tire ou pousse sur une tige : la [loi de Hooke](hooke-traction.md), que le cours de Première présente en avance sur le programme de physique-chimie, dit de combien cette tige s'allonge. Au BUT, la [traction et la compression](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) vérifient que la tige et les fixations résistent à cette force.

# Exemple travaillé

**Un vérin pneumatique de diamètre 50 mm est alimenté à 6 bar sur sa face pleine.** On cherche la force de sortie de la tige.

**Étape 1, convertir la pression.** 1 bar vaut 0,1 N/mm², donc :

$$p = 6 \times 0{,}1 = 0{,}6 \text{ N/mm}^2$$

**Étape 2, calculer la surface de la face pleine.** Le rayon vaut 25 mm :

$$S = \pi \times r^2 = \pi \times 25^2 \approx 1\,963{,}5 \text{ mm}^2$$

**Étape 3, calculer la force.**

$$F = p \times S = 0{,}6 \times 1\,963{,}5 \approx 1\,178 \text{ N}$$

**Étape 4, vérifier avec les unités du système international.** $p = 6 \times 10^5$ Pa et $S \approx 1{,}9635 \times 10^{-3}$ m², donc $F = 6 \times 10^5 \times 1{,}9635 \times 10^{-3} \approx 1\,178$ N ✓. Les deux routes donnent le même résultat. Cette force équivaut au poids d'une masse de ≈ 120 kg.

![Vérin de diamètre 50 mm à 6 bar : la pression de 0,6 N/mm² agit sur ≈ 1 963,5 mm², la tige sort avec ≈ 1 178 N](img/vrn-graphe-ex.svg)

**Sur le schéma.**

- **Les flèches bleues.** Elles représentent la poussée de l'air, perpendiculaire à la face pleine du piston.
- **La flèche violette.** C'est la force de sortie de la tige, ≈ 1 178 N.
- **Interprétation.** Le vérin multiplie une pression modeste, 0,6 N sur chaque mm², par près de 2 000 mm² : c'est ce qui lui donne sa force.

# Pièges classiques

> **Piège classique** : se tromper de facteur 10 entre bar et N/mm². 1 bar vaut 0,1 N/mm², pas 1 N/mm². À 6 bar, on multiplie la surface en mm² par 0,6, pas par 6 : sinon on trouve ≈ 11 781 N au lieu de ≈ 1 178 N, et on choisit un vérin bien trop petit.

> **Piège n°2** : ajouter la pression atmosphérique dans la force d'un vérin. L'atmosphère pousse aussi de l'autre côté du piston. Pour la force, on prend la pression relative, celle du manomètre.

> **Piège n°3** : oublier la tige en rentrée. La face avant est annulaire, plus petite que la face pleine : la force de rentrée est plus faible. Si l'effort utile se fait en rentrée, on calcule avec la face annulaire.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La force d'un petit vérin

**Difficulté : 1/5**

**Énoncé.** Un vérin pneumatique de diamètre 40 mm est alimenté à 5 bar sur sa face pleine. On prend $g = 9{,}81$ N/kg.

1. Convertir la pression en N/mm².
2. Calculer la surface de la face pleine du piston.
3. Calculer la force de sortie, puis la masse dont le poids vaut cette force.

**Solution**

1. **Conversion.** 1 bar = 0,1 N/mm², donc $p = 0{,}5$ N/mm².
2. **Surface.** $S = \pi \times 20^2 \approx 1\,256{,}6$ mm².
3. **Force.** $F = 0{,}5 \times 1\,256{,}6 \approx 628{,}3$ N, le poids d'une masse de $628{,}3 / 9{,}81 \approx 64$ kg.

::: demonstration

**Données.** $d = 40$ mm ; pression relative 5 bar ; $g = 9{,}81$ N/kg.

**On cherche.** La force de sortie $F$ et la masse équivalente.

**Raisonnement.** Démonstration directe : on convertit la pression en N/mm², on calcule l'aire du disque, puis on applique $F = p \times S$.

**Étape 1, conversion.** 1 bar vaut 0,1 N/mm² :

$$p = 5 \times 0{,}1 = 0{,}5 \text{ N/mm}^2$$

**Étape 2, surface.** Le rayon vaut 20 mm :

$$S = \pi \times r^2 = \pi \times 20^2 \approx 1\,256{,}6 \text{ mm}^2$$

**Étape 3, force et masse.**

$$F = p \times S = 0{,}5 \times 1\,256{,}6 \approx 628{,}3 \text{ N}$$

Une masse $m$ a pour poids $m \times g$ ; on cherche $m = F / g = 628{,}3 / 9{,}81 \approx 64$ kg.

**Conclusion.** Le vérin sort avec environ 628 N, autant que le poids d'une masse de 64 kg.

:::

```python run
from math import pi

PISTON_DIAMETER_MM = 40
PRESSURE_BAR = 5
N_PER_MM2_PER_BAR = 0.1
GRAVITY = 9.81            # N/kg


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


pressure = PRESSURE_BAR * N_PER_MM2_PER_BAR
area = pi * (PISTON_DIAMETER_MM / 2) ** 2
force = pressure * area
print(f"pression : {fr(pressure)} N/mm² ; surface : {fr(area)} mm²")
print(f"force de sortie : {fr(force)} N, le poids de {fr(force / GRAVITY, 0)} kg")
```

![Exercice 1 : vérin de diamètre 40 mm alimenté à 5 bar (0,5 N/mm²) ; l'air agit sur ≈ 1256,6 mm² ; la tige sort avec ≈ 628,3 N, le poids d'environ 64 kg](img/vrn-petit.svg)

**Sur le schéma.**

- **Les flèches bleues.** L'air pousse perpendiculairement à la face pleine du piston.
- **La flèche violette.** La tige transmet la force de sortie, ≈ 628,3 N.
- **Interprétation.** Une pression de 0,5 N par mm² suffit à soulever 64 kg, parce qu'elle agit sur plus de 1 200 mm².

## Exercice 2 — Le couvercle du réservoir

**Difficulté : 2/5**

Un réservoir d'air comprimé est fermé par un couvercle circulaire de diamètre 200 mm. Le manomètre du réservoir affiche 6 bar.

1. Quelle est la pression absolue de l'air dans le réservoir ?
2. Calculer la surface du couvercle.
3. Calculer la force nette que l'air exerce sur le couvercle. À quelle masse ce poids correspond-il, avec $g = 9{,}81$ N/kg ?

**Solution**

1. La pression absolue vaut $6 + 1 = 7$ bar : 6 bar lus au manomètre, plus 1 bar d'atmosphère.

2. Le couvercle est un disque de rayon 100 mm :

   $$S = \pi \times 100^2 \approx 31\,415{,}9 \text{ mm}^2$$

3. L'air intérieur pousse avec 7 bar, l'atmosphère retient avec 1 bar : la force nette correspond à 6 bar, soit 0,6 N/mm² :

   $$F = 0{,}6 \times 31\,415{,}9 \approx 18\,850 \text{ N}$$

   C'est le poids d'une masse $m = F \div g \approx 18\,849{,}6 \div 9{,}81 \approx 1\,921$ kg, avec la force non arrondie : près de 2 tonnes. C'est pourquoi un couvercle de réservoir est fixé par de nombreuses vis.

::: demonstration

**Données.** Pression relative $p = 6$ bar ; pression atmosphérique $p_{\text{atm}} \approx 1$ bar ; diamètre du couvercle $d = 200$ mm ; $g = 9{,}81$ N/kg.

**On cherche.** La pression absolue $p_{\text{abs}}$, l'aire $S$ du couvercle, la force nette $F$ et la masse $m$ dont le poids vaut $F$.

**Raisonnement.** Démonstration directe : des données au résultat, par l'aire du disque, la relation de la force pressante $F = p \times S$ et la relation du poids $P = m \times g$.

**Pression absolue.** Le manomètre lit l'écart à l'atmosphère, donc $p_{\text{abs}} = p + p_{\text{atm}} = 6 + 1 = 7$ bar.

**Surface du couvercle.**

:::: calcul Aire du couvercle
- [3] L'aire d'un disque de rayon $r$ vaut :

  $$S = \pi \times r^2$$

- [4] Le rayon vaut $200 \div 2 = 100$ mm, et $r^2 = 10\,000$ mm².
- [1] L'aire du couvercle vaut :

  $$S = \pi \times 10\,000 \approx 31\,415{,}9 \text{ mm}^2$$

::::

**Force nette.**

:::: calcul Force nette sur le couvercle
- [3] La force nette vient de l'écart de pression entre l'intérieur et l'extérieur :

  $$F = (p_{\text{abs}} - p_{\text{atm}}) \times S = p \times S$$

- [4] On convertit : 6 bar = $6 \times 0{,}1 = 0{,}6$ N/mm².
- [1] Application numérique, avec $S = \pi \times 10\,000$ mm² non arrondie :

  $$F = 0{,}6 \times \pi \times 10\,000 = 6\,000\,\pi \approx 18\,849{,}6 \text{ N} \approx 18\,850 \text{ N}$$

::::

**Masse équivalente.** Le poids vaut $P = m \times g$ ; on divise par $g$ : $m = F \div g \approx 18\,849{,}6 \div 9{,}81 \approx 1\,921$ kg.

**Conclusion.** L'air du réservoir est à 7 bar absolus ; sur le couvercle de ≈ 31 415,9 mm², il pousse avec une force nette de ≈ 18 850 N, le poids d'une masse de ≈ 1 921 kg, près de 2 tonnes.

:::

```python run
import math

GAUGE_PRESSURE = 6  # pression lue au manomètre (relative), en bar
ATMOSPHERIC_PRESSURE = 1  # pression atmosphérique, en bar
LID_DIAMETER = 200  # diamètre du couvercle, en mm
GRAVITY = 9.81  # intensité de la pesanteur, en N/kg
BAR_TO_N_PER_MM2 = 0.1  # 1 bar = 0,1 N/mm²

absolute_pressure = GAUGE_PRESSURE + ATMOSPHERIC_PRESSURE  # en bar
radius = LID_DIAMETER / 2  # en mm
area = math.pi * radius ** 2  # S = π × r², en mm²
pressure = GAUGE_PRESSURE * BAR_TO_N_PER_MM2  # en N/mm²
net_force = pressure * area  # F = p × S, en N
mass = net_force / GRAVITY  # m = F / g, en kg
print(f"pression absolue : {absolute_pressure} bar")
print(f"surface : {area:.1f} mm²")
print(f"force nette : {net_force:.0f} N, soit le poids de {mass:.0f} kg")
```

![Couvercle de diamètre 200 mm : l'air intérieur à 7 bar absolus pousse vers le haut, l'atmosphère à 1 bar retient ; la force nette vaut 0,6 × 31 415,9 ≈ 18 850 N](img/vrn-graphe-ex1.svg)

**Sur le schéma.**

- **Les flèches bleues.** C'est la poussée de l'air intérieur, à 7 bar absolus.
- **Les flèches grises.** C'est la poussée de l'atmosphère sur le dessus du couvercle, à 1 bar.
- **La flèche violette.** C'est la force nette, due aux 6 bar d'écart : ≈ 18 850 N vers le haut.
- **Interprétation.** Une pression qui paraît faible, 6 bar, produit une force énorme sur une grande surface.

## Exercice 3 — Choisir le diamètre d'un vérin

**Difficulté : 3/5**

Un vérin de bridage doit sortir avec une force d'au moins 1 500 N. Le réseau d'atelier fournit 6 bar. Les diamètres normalisés des vérins sont 32, 40, 50, 63 et 80 mm.

1. Calculer la surface de piston minimale.
2. En déduire le diamètre minimal.
3. Choisir un diamètre normalisé et calculer sa force de sortie.

**Solution**

1. On isole la surface dans $F = p \times S$, avec 6 bar = 0,6 N/mm² :

   $$S = \frac{F}{p} = \frac{1\,500}{0{,}6} = 2\,500 \text{ mm}^2$$

2. On isole le diamètre dans $S = \pi \times d^2 / 4$ :

   $$d = \sqrt{\frac{4 \times S}{\pi}} = \sqrt{\frac{4 \times 2\,500}{\pi}} \approx 56{,}4 \text{ mm}$$

3. Le diamètre de 50 mm est trop petit. On choisit le diamètre normalisé juste au-dessus, 63 mm :

   $$S = \pi \times 31{,}5^2 \approx 3\,117{,}2 \text{ mm}^2$$

   $$F = 0{,}6 \times 3\,117{,}2 \approx 1\,870 \text{ N}$$

   Le vérin de 63 mm donne ≈ 1 870 N, au-dessus des 1 500 N demandés.

::: demonstration

**Données.** $F = 1\,500$ N ; $p = 6$ bar = 0,6 N/mm² ; diamètres normalisés : 32, 40, 50, 63, 80 mm.

**On cherche.** La surface minimale $S_{\text{min}}$, le diamètre minimal $d_{\text{min}}$, puis le diamètre normalisé et sa force de sortie $F$.

**Raisonnement.** Démonstration directe : des données au résultat, par la relation de la force pressante $F = p \times S$ et l'aire du disque.

**Surface minimale.**

:::: calcul Surface de piston minimale
- [3] On part de la relation de la force pressante :

  $$F = p \times S$$

- [4] On divise les deux membres par $p$ : $S = F / p$.
- [1] Application numérique :

  $$S_{\text{min}} = \frac{1\,500}{0{,}6} = 2\,500 \text{ mm}^2$$

::::

**Diamètre minimal.**

:::: calcul Diamètre minimal du piston
- [3] On part de l'aire du disque :

  $$S = \frac{\pi \times d^2}{4}$$

- [4] On multiplie par 4 et on divise par $\pi$ : $d^2 = 4 \times S / \pi$.
- [4] Le diamètre est positif, on prend la racine carrée :

  $$d = \sqrt{\frac{4 \times S}{\pi}}$$

- [1] Application numérique :

  $$d_{\text{min}} = \sqrt{\frac{10\,000}{\pi}} \approx \sqrt{3\,183{,}1} \approx 56{,}4 \text{ mm}$$

::::

**Diamètre normalisé.** La force de sortie augmente avec le diamètre ; or $50 \text{ mm} < d_{\text{min}} \approx 56{,}4 \text{ mm} < 63 \text{ mm}$, donc on retient 63 mm. Sa force de sortie vaut :

$$F = p \times \frac{\pi \times d^2}{4} = 0{,}6 \times \pi \times 31{,}5^2 \approx 0{,}6 \times 3\,117{,}2 \approx 1\,870 \text{ N}$$

**Conclusion.** Il faut une surface de piston d'au moins $S_{\text{min}} = 2\,500$ mm², soit un diamètre $d_{\text{min}} \approx 56{,}4$ mm ; le vérin normalisé de 63 mm sort avec ≈ 1 870 N, au-dessus des 1 500 N demandés.

:::

```python run
import math

REQUIRED_FORCE = 1500  # force de sortie demandée, en N
SUPPLY_PRESSURE = 6  # pression du réseau, en bar
BAR_TO_N_PER_MM2 = 0.1  # 1 bar = 0,1 N/mm²
STANDARD_DIAMETERS = (32, 40, 50, 63, 80)  # diamètres normalisés, en mm

pressure = SUPPLY_PRESSURE * BAR_TO_N_PER_MM2  # en N/mm²
min_area = REQUIRED_FORCE / pressure  # S = F / p, en mm²
min_diameter = math.sqrt(4 * min_area / math.pi)  # d = √(4S / π), en mm
print(f"surface minimale : {min_area:.0f} mm²")
print(f"diamètre minimal : {min_diameter:.1f} mm")
large_enough = [d for d in STANDARD_DIAMETERS if d >= min_diameter]
if large_enough:
    chosen_diameter = min(large_enough)
    chosen_area = math.pi * chosen_diameter ** 2 / 4  # en mm²
    extension_force = pressure * chosen_area  # en N
    print(f"diamètre choisi : {chosen_diameter} mm")
    print(f"force de sortie : {extension_force:.0f} N")
else:
    print("aucun diamètre normalisé ne suffit")
```

![Force de sortie à 6 bar selon le diamètre : la courbe dépasse 1 500 N à partir de ≈ 56,4 mm ; le diamètre normalisé de 63 mm donne ≈ 1 870 N](img/vrn-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe violette.** Elle donne la force de sortie à 6 bar pour chaque diamètre : elle monte comme le carré du diamètre.
- **La ligne rouge.** C'est le besoin, 1 500 N ; la courbe la croise à ≈ 56,4 mm.
- **Les points.** Les points gris sont les autres diamètres normalisés ; le point vert est le vérin choisi, 63 mm, à ≈ 1 870 N.
- **Interprétation.** La force dépend du carré du diamètre : passer de 50 à 63 mm fait gagner près de 60 % de force.

## Exercice 4 — La ventouse qui soulève une tôle

**Difficulté : 3/5**

**Énoncé.** Un préhenseur soulève une tôle de 15 kg avec une ventouse de diamètre 80 mm. Sous la ventouse, le vacuomètre indique $-0{,}6$ bar : la pression relative y est négative. Par sécurité, la force de maintien doit valoir au moins 2 fois le poids de la tôle. On prend $g = 9{,}81$ N/kg et une pression atmosphérique de 1 bar.

1. Calculer la pression absolue sous la ventouse.
2. Expliquer pourquoi la tôle est plaquée contre la ventouse.
3. Calculer la force de maintien, avec l'écart de pression de 0,6 bar.
4. La ventouse respecte-t-elle la règle de sécurité ?

**Solution**

1. **Pression absolue.** $1 - 0{,}6 = 0{,}4$ bar.
2. **Explication.** Dessous, l'atmosphère pousse la tôle vers le haut avec 1 bar ; dans la ventouse, l'air ne repousse qu'avec 0,4 bar.
3. **Force.** $S = \pi \times 40^2 \approx 5\,026{,}5$ mm² ; $F = 0{,}06 \times 5\,026{,}5 \approx 301{,}6$ N.
4. **Sécurité.** Poids : $15 \times 9{,}81 = 147{,}15$ N ; il faut $2 \times 147{,}15 = 294{,}3$ N. Comme 301,6 N ≥ 294,3 N, la règle est respectée, de justesse.

::: demonstration

**Données.** $m = 15$ kg ; $d = 80$ mm ; pression relative sous la ventouse $-0{,}6$ bar ; pression atmosphérique 1 bar ; coefficient de sécurité 2.

**On cherche.** La force de maintien et la vérification de la règle de sécurité.

**Raisonnement.** Démonstration directe : la tôle reçoit deux forces pressantes opposées, celle de l'atmosphère et celle de l'air sous la ventouse ; la force nette vient de leur écart de pression.

**Étape 1, pression absolue.** Pression absolue = pression atmosphérique + pression relative :

$$p_{\text{abs}} = 1 + (-0{,}6) = 0{,}4 \text{ bar}$$

**Étape 2, écart de pression.** Sur la surface de la ventouse, l'atmosphère pousse avec 1 bar et l'air intérieur avec 0,4 bar. L'écart vaut 0,6 bar, soit $0{,}06$ N/mm².

**Étape 3, force de maintien.** Le rayon vaut 40 mm :

$$S = \pi \times 40^2 \approx 5\,026{,}5 \text{ mm}^2 \qquad F = 0{,}06 \times 5\,026{,}5 \approx 301{,}6 \text{ N}$$

**Étape 4, sécurité.** Le poids vaut $15 \times 9{,}81 = 147{,}15$ N. La règle demande $2 \times 147{,}15 = 294{,}3$ N, et la ventouse en donne 301,6.

**Conclusion.** La ventouse tient la tôle avec une force d'environ 301,6 N, juste au-dessus des 294,3 N exigés.

:::

```python run
from math import pi

SHEET_MASS_KG = 15
GRAVITY = 9.81             # N/kg
CUP_DIAMETER_MM = 80
GAUGE_PRESSURE_BAR = -0.6
ATMOSPHERE_BAR = 1.0
N_PER_MM2_PER_BAR = 0.1
SAFETY_FACTOR = 2


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


absolute = ATMOSPHERE_BAR + GAUGE_PRESSURE_BAR
area = pi * (CUP_DIAMETER_MM / 2) ** 2
holding = -GAUGE_PRESSURE_BAR * N_PER_MM2_PER_BAR * area
required = SAFETY_FACTOR * SHEET_MASS_KG * GRAVITY
print(f"pression absolue : {fr(absolute)} bar ; surface : {fr(area)} mm²")
print(f"force de maintien : {fr(holding)} N ; force exigée : {fr(required)} N")
print("règle respectée" if holding >= required else "règle non respectée")
```

![Exercice 4 : ventouse de diamètre 80 mm sur une tôle de 15 kg ; 1 bar d'atmosphère sous la tôle, 0,4 bar absolu dans la ventouse ; force de maintien ≈ 301,6 N pour 294,3 N exigés (2 fois le poids de 147,15 N)](img/vrn-ventouse.svg)

**Sur le schéma.**

- **Les flèches bleues du bas.** L'atmosphère pousse la tôle vers le haut avec 1 bar.
- **Les flèches bleues du haut, plus courtes.** L'air de la ventouse ne repousse qu'avec 0,4 bar.
- **Interprétation.** La ventouse n'aspire pas la tôle : c'est l'atmosphère qui la plaque, parce qu'on a retiré de l'air au-dessus.

## Exercice 5 — Comprimer l'air d'un cylindre

**Difficulté : 4/5**

**Énoncé.** Un cylindre fermé par un piston de diamètre 50 mm contient 400 cm³ d'air à la pression atmosphérique, 1 bar absolu. On pousse le piston lentement jusqu'à ce que l'air n'occupe plus que 100 cm³. La température reste constante : d'après la **loi de Mariotte**, le produit $p \times V$ de la pression absolue par le volume ne change pas. Cette loi sera étudiée en Première ; on la donne ici.

1. Calculer la pression absolue finale, puis la pression relative lue au manomètre.
2. Calculer la force nette que l'air exerce sur le piston à la fin.
3. Quel volume faudrait-il atteindre pour lire 1 bar au manomètre ?
4. La pression double-t-elle quand on enfonce le piston d'une même longueur au début et à la fin de la course ? Justifier.

**Solution**

1. **Pression.** $p \times 100 = 1 \times 400$, donc $p = 4$ bar absolus, soit 3 bar au manomètre.
2. **Force.** $S \approx 1\,963{,}5$ mm² ; $F = 0{,}3 \times 1\,963{,}5 \approx 589$ N.
3. **Volume.** 1 bar relatif = 2 bar absolus : $V = 400 / 2 = 200$ cm³.
4. **Non.** De 400 à 300 cm³, la pression passe de 1 à 1,33 bar absolu ; de 200 à 100 cm³, elle passe de 2 à 4 bar : la pression n'est pas proportionnelle à l'enfoncement.

::: demonstration

**Données.** $p_1 = 1$ bar absolu ; $V_1 = 400$ cm³ ; $V_2 = 100$ cm³ ; température constante ; piston de diamètre 50 mm ; atmosphère 1 bar.

**On cherche.** La pression finale, la force sur le piston et le volume qui donne 1 bar au manomètre.

**Raisonnement.** Démonstration directe : la loi de Mariotte s'écrit $p_1 \times V_1 = p_2 \times V_2$ en pression absolue ; on isole l'inconnue, puis on repasse en pression relative pour la force nette.

**Étape 1, pression finale.**

$$p_2 = \frac{p_1 \times V_1}{V_2} = \frac{1 \times 400}{100} = 4 \text{ bar absolus}$$

Le manomètre retire l'atmosphère : $4 - 1 = 3$ bar.

**Étape 2, force nette.** Dehors, l'atmosphère pousse le piston avec 1 bar ; dedans, l'air pousse avec 4 bar. L'écart vaut 3 bar, soit 0,3 N/mm² :

$$F = 0{,}3 \times \pi \times 25^2 \approx 0{,}3 \times 1\,963{,}5 \approx 589 \text{ N}$$

**Étape 3, volume pour 1 bar au manomètre.** Il faut 2 bar absolus :

$$V = \frac{1 \times 400}{2} = 200 \text{ cm}^3$$

**Étape 4, enfoncements égaux.** $p = 400 / V$ : la pression est inversement proportionnelle au volume. De 400 à 300 cm³, elle passe de 1 à $400 / 300 \approx 1{,}33$ bar ; de 200 à 100 cm³, elle double.

**Conclusion.** L'air comprimé au quart de son volume monte à 4 bar absolus et pousse le piston avec environ 589 N ; la fin de course est la plus dure.

:::

```python run
from math import pi

START_PRESSURE_BAR = 1.0     # absolue
START_VOLUME_CM3 = 400
END_VOLUME_CM3 = 100
ATMOSPHERE_BAR = 1.0
PISTON_DIAMETER_MM = 50
N_PER_MM2_PER_BAR = 0.1
TARGET_GAUGE_BAR = 1.0


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


product = START_PRESSURE_BAR * START_VOLUME_CM3
end_absolute = product / END_VOLUME_CM3
end_gauge = end_absolute - ATMOSPHERE_BAR
area = pi * (PISTON_DIAMETER_MM / 2) ** 2
force = end_gauge * N_PER_MM2_PER_BAR * area
print(f"pression finale : {fr(end_absolute)} bar absolus, {fr(end_gauge)} bar au manomètre")
print(f"force nette sur le piston : {fr(force, 0)} N")
print(f"volume pour 1 bar au manomètre : {fr(product / (TARGET_GAUGE_BAR + ATMOSPHERE_BAR), 0)} cm³")
for volume in (400, 300, 200, 100):
    print(f"V = {volume} cm³ → p = {fr(product / volume)} bar absolus")
```

![Exercice 5 : pression absolue de l'air en fonction du volume, p = 400 / V, de 100 à 400 cm³ ; 1 bar à 400 cm³, ≈ 1,33 bar à 300 cm³, 2 bar à 200 cm³, 4 bar à 100 cm³](img/vrn-mariotte.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est une branche d'hyperbole : le produit $p \times V$ vaut toujours 400 bar·cm³.
- **Les points.** Les 100 premiers cm³ font gagner 0,33 bar ; les 100 derniers font gagner 2 bar.
- **Interprétation.** Plus l'air est déjà comprimé, plus il résiste : un ressort à gaz durcit en fin de course.

## Exercice 6 — Ramener le chariot

**Difficulté : 4/5**

Sur un poste de transfert, un vérin horizontal fixé au bâti ramène un chariot en **rentrant** sa tige. Pour déplacer le chariot, il faut vaincre un effort de 981 N. Le réseau fournit 6 bar. On dispose d'un vérin de diamètre 50 mm, à tige de 20 mm.

![Poste de transfert : un vérin horizontal fixé au bâti tire le chariot en rentrant sa tige ; l'effort à vaincre vaut 981 N](img/vrn-montage.svg)

1. Calculer la force de sortie de ce vérin.
2. Calculer la surface annulaire, puis la force de rentrée.
3. Le vérin peut-il ramener le chariot ? Calculer la marge, en pourcentage de l'effort à vaincre.
4. On essaie un vérin de 63 mm, avec la même tige de 20 mm. Calculer sa force de rentrée et sa marge.

**Solution**

1. La face pleine mesure ≈ 1 963,5 mm², donc $F_{\text{sortie}} = 0{,}6 \times 1\,963{,}5 \approx 1\,178$ N.

2. La tige cache $\pi \times 10^2 \approx 314{,}2$ mm². La face annulaire mesure $1\,963{,}5 - 314{,}2 = 1\,649{,}3$ mm² :

   $$F_{\text{rentrée}} = 0{,}6 \times 1\,649{,}3 \approx 989{,}6 \text{ N} \approx 990 \text{ N}$$

3. La force de rentrée, ≈ 990 N, dépasse 981 N, mais de très peu. La marge se calcule avec la force non arrondie :

   $$\frac{989{,}6 - 981}{981} \times 100 \approx 0{,}9 \text{ \%}$$

   C'est beaucoup trop juste : la moindre baisse de pression du réseau ou le moindre frottement en plus, et le chariot ne revient pas.

4. La face annulaire du vérin de 63 mm mesure $3\,117{,}2 - 314{,}2 = 2\,803$ mm² :

   $$F_{\text{rentrée}} = 0{,}6 \times 2\,803 \approx 1\,682 \text{ N}$$

   La marge vaut $(1\,682 - 981) \div 981 \times 100 \approx 71$ % : le vérin de 63 mm ramène le chariot sans difficulté.

::: demonstration

**Données.** $p = 0{,}6$ N/mm² ; effort à vaincre $F_{\text{c}} = 981$ N ; tige $d_t = 20$ mm ; pistons de 50 mm puis 63 mm.

**On cherche.** Pour chaque vérin, la force de rentrée $F_{\text{rentrée}}$ et la marge par rapport à $F_{\text{c}}$ ; pour le vérin de 50 mm, aussi la force de sortie $F_{\text{sortie}}$.

**Raisonnement.** Démonstration directe : des données au résultat, par la relation de la force pressante $F = p \times S$, appliquée à la face pleine puis à la face annulaire.

**Force de sortie du vérin de 50 mm.** En sortie, l'air pousse sur la face pleine :

$$F_{\text{sortie}} = p \times \frac{\pi \times d^2}{4} = 0{,}6 \times \pi \times 625 \approx 0{,}6 \times 1\,963{,}5 \approx 1\,178 \text{ N}$$

**Vérin de 50 mm.**

:::: calcul Force de rentrée du vérin de 50 mm
- [3] On écrit la surface annulaire, puis la force :

  $$S_{\text{annulaire}} = \frac{\pi \times (d^2 - d_t^2)}{4} \qquad F = p \times S_{\text{annulaire}}$$

- [4] On calcule $d^2 - d_t^2 = 2\,500 - 400 = 2\,100$ mm², puis $2\,100 \div 4 = 525$ mm².
- [4] La surface annulaire vaut $\pi \times 525 \approx 1\,649{,}3$ mm².
- [1] Application numérique :

  $$F_{\text{rentrée}} = 0{,}6 \times 1\,649{,}3 \approx 989{,}6 \text{ N} \approx 990 \text{ N}$$

::::

**Marge du vérin de 50 mm.** La marge compare l'excédent de force à l'effort à vaincre ; on garde la force non arrondie, 989,6 N :

$$\text{marge} = \frac{F_{\text{rentrée}} - F_{\text{c}}}{F_{\text{c}}} \times 100$$

$$\text{marge} \approx \frac{989{,}6 - 981}{981} \times 100 \approx 0{,}9 \text{ \%}$$

**Vérin de 63 mm.**

:::: calcul Force de rentrée du vérin de 63 mm
- [3] On reprend les mêmes relations avec $d = 63$ mm.
- [4] On calcule $d^2 - d_t^2 = 3\,969 - 400 = 3\,569$ mm², puis $3\,569 \div 4 = 892{,}25$ mm².
- [4] La surface annulaire vaut $\pi \times 892{,}25 \approx 2\,803$ mm².
- [1] Application numérique :

  $$F_{\text{rentrée}} = 0{,}6 \times 2\,803 \approx 1\,682 \text{ N}$$

::::

**Marge du vérin de 63 mm.** Même relation :

$$\text{marge} \approx \frac{1\,682 - 981}{981} \times 100 \approx 71 \text{ \%}$$

**Conclusion.** Le vérin de 50 mm sort avec ≈ 1 178 N mais rentre avec ≈ 990 N, soit ≈ 0,9 % de marge seulement ; il peut ramener le chariot, mais beaucoup trop juste ; le vérin de 63 mm rentre avec ≈ 1 682 N, soit ≈ 71 % de marge : c'est lui qu'il faut monter.

:::

```python run
import math

SUPPLY_PRESSURE = 6  # pression du réseau, en bar
BAR_TO_N_PER_MM2 = 0.1  # 1 bar = 0,1 N/mm²
LOAD = 981  # effort à vaincre pour ramener le chariot, en N
ROD_DIAMETER = 20  # diamètre de la tige, en mm
PISTON_DIAMETERS = (50, 63)  # diamètres essayés, en mm

pressure = SUPPLY_PRESSURE * BAR_TO_N_PER_MM2  # en N/mm²
for piston_diameter in PISTON_DIAMETERS:
    full_area = math.pi * piston_diameter ** 2 / 4  # en mm²
    annular_area = math.pi * (piston_diameter ** 2 - ROD_DIAMETER ** 2) / 4
    extension_force = pressure * full_area  # en N
    retraction_force = pressure * annular_area  # en N
    margin = (retraction_force - LOAD) / LOAD * 100  # en %
    print(f"Ø {piston_diameter} : sortie {extension_force:.0f} N, "
          f"rentrée {retraction_force:.0f} N, marge {margin:.1f} %")
```

![Forces à 6 bar : vérin de 50 mm, sortie ≈ 1 178 N et rentrée ≈ 990 N, à peine au-dessus des 981 N ; vérin de 63 mm, sortie ≈ 1 870 N et rentrée ≈ 1 682 N, marge de ≈ 71 %](img/vrn-graphe-ex3.svg)

**Sur le schéma.**

- **La ligne orange.** C'est l'effort à vaincre, 981 N.
- **La barre rouge.** La rentrée du vérin de 50 mm, ≈ 990 N, touche presque la ligne : la marge n'est que de ≈ 0,9 %.
- **La barre verte.** La rentrée du vérin de 63 mm, ≈ 1 682 N, dépasse largement la ligne.
- **Interprétation.** Chaque vérin rentre moins fort qu'il ne sort. Quand l'effort utile se fait en rentrée, c'est la face annulaire qui décide du choix.

## Exercice 7 — Le vérin d'un plateau élévateur (exercice pivot : choisir avec une marge)

**Difficulté : 5/5**

**Énoncé.** Un vérin vertical soulève un plateau chargé de 90 kg en sortant sa tige. Le réseau affiche 6 bar en temps normal, mais il descend à 5 bar quand toutes les machines tournent : on dimensionne à 5 bar. Le bureau des méthodes impose une force de sortie au moins 50 % plus grande que le poids à soulever. Diamètres normalisés : 32, 40, 50, 63 et 80 mm. On prend $g = 9{,}81$ N/kg.

![Exercice 7 : vérin vertical sous un plateau de 90 kg ; poids 882,9 N vers le bas ; l'air, à 5 bar au plus bas, pousse la face pleine du piston vers le haut](img/vrn-plateau.svg)

**Rappel.** [Augmenter une grandeur de 50 %](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md), c'est la multiplier par $1 + 50 / 100 = 1{,}5$.

**Rappel.** [La fonction carré](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) est croissante sur $[0 \,; +\infty[$ : pour des nombres positifs, $d^2 \geq a$ équivaut à $d \geq \sqrt{a}$.

1. Calculer le poids du plateau et la force de sortie exigée.
2. Calculer la surface minimale du piston, puis le diamètre minimal.
3. Choisir le diamètre normalisé et calculer sa force de sortie à 5 bar, puis sa marge.
4. Un technicien propose le vérin de 50 mm, « puisqu'à 6 bar il donne 1 178 N ». Que lui répondre ?

**Solution**

1. **Forces.** $P = 90 \times 9{,}81 = 882{,}9$ N ; force exigée $1{,}5 \times 882{,}9 \approx 1\,324{,}4$ N.
2. **Dimensions.** $S \geq 1\,324{,}4 / 0{,}5 \approx 2\,648{,}7$ mm², donc $d \geq \sqrt{4 \times 2\,648{,}7 / \pi} \approx 58{,}1$ mm.
3. **Choix.** Le diamètre normalisé suivant est 63 mm : $F = 0{,}5 \times \pi \times 63^2 / 4 \approx 1\,558{,}6$ N, soit une marge d'environ 76,5 %.
4. **Réponse.** À 5 bar, le vérin de 50 mm ne donne que 981,7 N : sa marge tombe à 11,2 %, loin des 50 % exigés.

**Décision : monter un vérin de 63 mm ; celui de 50 mm, calculé à 6 bar, n'a plus que 11 % de marge quand le réseau baisse.**

::: demonstration

**Données.** $m = 90$ kg ; $g = 9{,}81$ N/kg ; pression minimale 5 bar, soit $p = 0{,}5$ N/mm² ; force exigée = 1,5 × poids ; diamètres 32, 40, 50, 63 et 80 mm.

**On cherche.** Le plus petit diamètre normalisé dont la force de sortie à 5 bar atteint la force exigée.

**Raisonnement.** Démonstration directe : on calcule la force exigée, on isole la surface dans $F = p \times S$, puis le diamètre dans $S = \pi \times d^2 / 4$, en travaillant à la pression la plus basse.

**Étape 1, force exigée.** Le poids vaut $90 \times 9{,}81 = 882{,}9$ N ; on l'augmente de 50 % :

$$F_{\min} = 1{,}5 \times 882{,}9 \approx 1\,324{,}4 \text{ N}$$

**Étape 2, surface et diamètre minimaux.**

$$S_{\min} = \frac{F_{\min}}{p} = \frac{1\,324{,}4}{0{,}5} \approx 2\,648{,}7 \text{ mm}^2$$

Il faut $\pi \times d^2 / 4 \geq 2\,648{,}7$, soit $d^2 \geq 4 \times 2\,648{,}7 / \pi \approx 3\,372{,}4$. La fonction carré est croissante sur les nombres positifs :

$$d \geq \sqrt{3\,372{,}4} \approx 58{,}1 \text{ mm}$$

**Étape 3, vérin de 63 mm.** $S = \pi \times 63^2 / 4 \approx 3\,117{,}2$ mm² :

$$F = 0{,}5 \times 3\,117{,}2 \approx 1\,558{,}6 \text{ N}$$

La marge vaut $(1\,558{,}6 - 882{,}9) / 882{,}9 \times 100 \approx 76{,}5$ %.

**Étape 4, vérin de 50 mm.** À 5 bar, $F = 0{,}5 \times 1\,963{,}5 \approx 981{,}7$ N, et la marge vaut $(981{,}7 - 882{,}9) / 882{,}9 \times 100 \approx 11{,}2$ %. Le calcul à 6 bar oubliait la baisse du réseau.

**Conclusion.** Le vérin de 63 mm est le plus petit qui garde 50 % de marge à 5 bar.

:::

```python run
from math import pi, sqrt

LOAD_KG = 90
GRAVITY = 9.81              # N/kg
LOWEST_PRESSURE_BAR = 5
N_PER_MM2_PER_BAR = 0.1
REQUIRED_MARGIN = 0.50
STANDARD_DIAMETERS_MM = (32, 40, 50, 63, 80)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = LOAD_KG * GRAVITY
required = (1 + REQUIRED_MARGIN) * weight
pressure = LOWEST_PRESSURE_BAR * N_PER_MM2_PER_BAR
minimum_area = required / pressure
minimum_diameter = sqrt(4 * minimum_area / pi)
print(f"poids : {fr(weight)} N ; force exigée : {fr(required)} N")
print(f"surface minimale : {fr(minimum_area)} mm² ; diamètre minimal : {fr(minimum_diameter)} mm")
for diameter in STANDARD_DIAMETERS_MM:
    force = pressure * pi * diameter ** 2 / 4
    margin = (force - weight) / weight * 100
    print(f"Ø {diameter} mm : {fr(force)} N, marge {fr(margin)} %")
chosen = min(d for d in STANDARD_DIAMETERS_MM if d >= minimum_diameter)
print(f"diamètre retenu : {chosen} mm")
```

![Exercice 7 : force de sortie à 5 bar en fonction du diamètre du piston, F = 0,5 × π × d² / 4 ; force exigée 1324,4 N ; diamètre minimal ≈ 58,1 mm ; 50 mm donne 981,7 N, insuffisant ; 63 mm donne 1558,6 N](img/vrn-plateau-graphe.svg)

**Sur le graphe.**

- **La parabole bleue.** La force grandit comme le carré du diamètre : passer de 50 à 63 mm multiplie la force par $(63 / 50)^2 \approx 1{,}59$.
- **La droite rouge.** Elle coupe la courbe vers 58,1 mm, le diamètre minimal.
- **Interprétation.** Le premier diamètre normalisé au-delà de 58,1 mm est 63 mm : c'est le bon choix, et 80 mm serait surdimensionné.

# Ce qu'il faut retenir

- Un gaz sous pression pousse sur toutes les parois qu'il touche, perpendiculairement à chacune.
- Un vérin transforme une pression en force.
  - $\boldsymbol{F = p \times S}$
  - $\boldsymbol{1 \text{ bar} = 0{,}1 \text{ N/mm}^2}$
- En sortie, l'air pousse sur la face pleine ; en rentrée, sur la face annulaire, plus petite.
  - $\boldsymbol{S_{\text{pleine}} = \dfrac{\pi \times d^2}{4}}$
  - $\boldsymbol{S_{\text{annulaire}} = \dfrac{\pi \times (d^2 - d_t^2)}{4}}$
- Le manomètre lit la pression relative ; la pression absolue vaut la pression relative plus 1 bar. La force d'un vérin se calcule avec la pression relative.
- Pour choisir un vérin, on calcule le diamètre minimal, puis on prend le diamètre normalisé au-dessus.
  - $\boldsymbol{d = \sqrt{\dfrac{4 \times S}{\pi}}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir une pression | 1 bar = 100 000 Pa = 0,1 N/mm² | Les formules |
| Calculer la force de sortie | $F = p \times \pi \times d^2 / 4$ | Exemple travaillé |
| Calculer une force de sortie simple | $F = p \times S$, avec $p$ en N/mm² et $S$ en mm² | Exercice 1 |
| Passer du manomètre à la pression absolue | ajouter 1 bar | Exercices 2, 4 et 5 |
| Calculer la force sur une paroi | $F = p \times S$, avec $p$ relative | Exercice 2 |
| Calculer la force d'une ventouse | écart de pression avec l'atmosphère × surface | Exercice 4 |
| Comprimer un gaz à température constante | $p_1 \times V_1 = p_2 \times V_2$, en pression absolue | Exercice 5 |
| Choisir un diamètre de vérin | $S = F / p$, puis $d = \sqrt{4 \times S / \pi}$ | Exercices 3 et 7 |
| Calculer la force de rentrée | face annulaire : $\pi \times (d^2 - d_t^2) / 4$ | Exercice 6 |
| Juger un choix | marge = (force − effort) ÷ effort × 100 | Exercices 6 et 7 |

# Ressources et liens

- [Vidéos : la pression d'un gaz et la force pressante, Seconde (YouTube)](https://www.youtube.com/results?search_query=pression+d%27un+gaz+force+pressante+seconde)
- [Vidéos : le fonctionnement d'un vérin pneumatique double effet (YouTube)](https://www.youtube.com/results?search_query=v%C3%A9rin+pneumatique+double+effet+fonctionnement)
- [Vidéos : calculer la force d'un vérin (YouTube)](https://www.youtube.com/results?search_query=calcul+force+v%C3%A9rin+pneumatique)
- [Vidéos : pression absolue et pression relative (YouTube)](https://www.youtube.com/results?search_query=pression+absolue+pression+relative)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
