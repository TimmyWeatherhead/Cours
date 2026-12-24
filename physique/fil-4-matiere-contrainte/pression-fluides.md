---
id: Timmy-PHY-MAC-PFLU-001
titre: Pression d'un gaz et force d'un vérin
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, pression, gaz, air comprimé, vérin, force pressante, bar, pression relative]
metiers: [Automatisme, Maintenance]
ordre: 2
resume: Un gaz sous pression pousse sur toutes les parois qu'il touche, perpendiculairement à chacune. Un vérin transforme cette pression en force, F = p × S, sur la face pleine du piston en sortie et sur la face annulaire, plus petite, en rentrée. Le manomètre lit une pression relative, au-dessus de l'atmosphère.
---

> **Fil rouge 4 (matière sous contrainte)** · **Vient de** : [pression, appuis et écrasement](pression-appuis.md) (3ème) · outil mathématique : [proportionnalité et racine carrée](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [loi de Hooke et traction](hooke-traction.md) et la [statique des fluides](../fil-7-fluides/pression-statique-fluides.md) (1ère), puis la [traction et la compression en résistance des matériaux](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) (BUT)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions » : modéliser une action par une force ; la pression d'un fluide n'est pas au programme de seconde, ce cours la présente en avance sur la première

**À la fin de ce cours, vous saurez :**

- calculer la force qu'un gaz exerce sur une surface (exercices 1 et 2) ;
- distinguer pression relative et pression absolue (exercices 2, 4 et 5) ;
- choisir le diamètre d'un vérin pour une force demandée (exercices 3 et 7) ;
- comparer la force de sortie et la force de rentrée d'un vérin (exercice 6) ;
- prévoir la pression d'un gaz que l'on comprime (exercice 5).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Quand vous gonflez un pneu de vélo, l'air pousse partout à l'intérieur, et le pneu durcit. À l'atelier, le même air comprimé serre des pièces, ouvre des portes et soulève des charges.

**Place dans les programmes.** La pression d'un gaz et la relation $F = p \times S$ sont au programme de la spécialité physique-chimie de Première générale. Ce cours les emploie en avance, pour l'air comprimé de l'atelier.

## Un gaz pousse sur toutes les parois

<!-- zone-niveau gaz-parois : 3ème → Seconde -->
::: niveau 3ème
Une **force pressante** est une force qui appuie sur une surface, perpendiculairement à elle. Dans le cours de 3e [Pression, appuis et écrasement](pression-appuis.md), c'était une pièce posée sur un établi.

Un gaz enfermé exerce lui aussi des forces pressantes. L'air comprimé d'un réservoir pousse sur le fond, sur les côtés et sur le couvercle. Chaque poussée fait un angle droit avec la paroi et va vers l'extérieur du réservoir.

Ces forces peuvent être énormes. Dans l'exercice 2, l'air à 6 bar pousse le couvercle d'un réservoir avec environ 18 850 N : c'est presque le poids de deux tonnes.
:::

::: niveau Seconde
En 3ème, la pression décrivait un appui entre deux solides. Un gaz enfermé exerce lui aussi des forces pressantes : l'air comprimé d'un réservoir pousse sur le fond, sur les côtés et sur le couvercle.

Ces forces existent **partout** où le gaz touche une paroi. Chacune est **perpendiculaire** à la paroi et dirigée du gaz vers l'extérieur.
:::

<!-- zone-niveau chocs-molecules : 3ème → Seconde -->
::: niveau 3ème
Un gaz est fait de molécules très éloignées les unes des autres, qui s'agitent dans tous les sens. Elles heurtent sans arrêt les parois. Chaque choc donne une toute petite poussée ; des milliards de chocs font la poussée de l'air.

Quand on gonfle un réservoir, on y ajoute de l'air sans changer son volume. Il y a plus de molécules dans le même espace, donc plus de chocs sur chaque millimètre carré : la pression augmente.
:::

::: niveau Seconde
À l'échelle microscopique, ce sont les chocs incessants des molécules contre la paroi qui produisent cette poussée. Plus il y a d'air dans un même volume, plus les chocs sont nombreux, et plus la pression est grande.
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
Un **vérin pneumatique** est un tube fermé dans lequel glisse un disque, le **piston**. Le piston est relié à une barre, la **tige**. L'air comprimé pousse le piston : la tige sort ou rentre, et déplace ou serre une pièce.

En 3e, on divise la force par la surface pour trouver la pression : $p = F / S$. Ici, on fait le chemin inverse. Chaque millimètre carré du piston reçoit la même force, donc on multiplie : $F = p \times S$.

Un vérin **double effet** peut pousser et tirer :

- **En sortie**, l'air pousse sur tout le disque, la **face pleine**.
- **En rentrée**, l'air pousse de l'autre côté, où la tige cache une partie du disque. Il reste une couronne, la **face annulaire**.

La couronne est plus petite que le disque : à la même pression, le vérin tire moins fort qu'il ne pousse.
:::

::: niveau Seconde
Un **vérin pneumatique** est un tube fermé dans lequel glisse un **piston** relié à une **tige**. L'air comprimé pousse sur une face du piston : la tige déplace une pièce, serre une bride ou pousse un chariot.

Un vérin **double effet** a deux orifices :

- **En sortie**, l'air entre derrière le piston et pousse sur la **face pleine**, un disque entier.
- **En rentrée**, l'air entre côté tige et pousse sur la **face annulaire** : la face pleine moins la section de la tige.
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
L'air qui nous entoure pousse lui aussi sur tout ce qu'il touche. Sa pression, la **pression atmosphérique**, vaut environ 1 bar, soit 100 000 Pa.

Le **manomètre** est l'appareil qui affiche la pression. Sur le réseau de l'atelier, il lit 6 bar. C'est ce que l'air du réseau a **en plus** de l'air autour de nous : la **pression relative**.

Comptée à partir du vide, où il n'y a plus d'air du tout, la pression vaut $6 + 1 = 7$ bar : c'est la **pression absolue**.

Pour la force d'un vérin, on prend les 6 bar du manomètre. L'air du réseau pousse d'un côté avec 7 bar, l'air de l'atelier pousse de l'autre avec 1 bar : il reste l'effet de 6 bar.
:::

::: niveau Seconde
Le **manomètre** du réseau d'atelier affiche 6 bar. Il mesure l'écart entre la pression de l'air du réseau et la pression atmosphérique, d'environ 1 bar : c'est la **pression relative**. La **pression absolue**, comptée à partir du vide, vaut $6 + 1 = 7$ bar.

Pour la force d'un vérin, c'est la pression relative qui compte : l'air du réseau pousse d'un côté du piston, l'atmosphère de l'autre. Les deux poussées se retranchent.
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

La pression est la force reçue par chaque unité de surface. Pour obtenir la force totale, on la multiplie donc par la surface :

$$F = p \times S$$

- $p$ est la pression relative, en pascals (Pa) ou en N/mm² ;
- $S$ est l'aire qui reçoit l'air, en m² si $p$ est en Pa, en mm² si $p$ est en N/mm² ;
- $F$ est la force pressante, en newtons (N).

À l'atelier, on convertit les bars en N/mm² et on garde la surface en mm² :

$$1 \text{ bar} = 100\,000 \text{ Pa} = 0{,}1 \text{ N/mm}^2$$

Par exemple, de l'air à 5 bar pousse avec 0,5 N sur chaque mm². Sur 200 mm², cela fait $0{,}5 \times 200 = 100$ N.

**Ce que cela représente.**

- **Données.** Un vérin de diamètre 50 mm, dont la face pleine mesure environ 1 963,5 mm².
- **Méthode.** On calcule $F = p \times S$, avec la pression en N/mm² et la surface en mm².
- **Résultat.** Chaque bar de plus ajoute $0{,}1 \times 1\,963{,}5 \approx 196$ N : la force est **proportionnelle** à la pression. À 6 bar, $F \approx 1\,178$ N.
- **Interprétation.** Pour doubler la force d'un vérin, on peut doubler la pression ou doubler la surface du piston.

![Droite F ≈ 196,35 × p pour un vérin de diamètre 50 mm : à 6 bar, la force vaut ≈ 1 178 N](img/vrn-droite.svg)

::: demonstration Force nette d'un gaz sur un piston

**Données.** Une face du piston, d'aire $S$, reçoit le gaz à la pression absolue $p_{\text{abs}}$. L'atmosphère, à la pression $p_{\text{atm}}$, pousse de l'autre côté sur la même aire totale : la couronne et le bout de la tige. La pression relative est $p = p_{\text{abs}} - p_{\text{atm}}$. On néglige les frottements.

**On cherche.** La force nette $F$ que reçoit l'ensemble piston et tige.

**Raisonnement.** Démonstration directe : on écrit chaque force pressante avec la définition de la pression, puis on retranche les deux forces de sens contraires.

**Étape 1, écrire les deux forces.** La pression est une force divisée par une aire. En multipliant par $S$, on trouve la poussée du gaz, puis celle de l'atmosphère :

$$F_{\text{gaz}} = p_{\text{abs}} \times S \qquad F_{\text{atm}} = p_{\text{atm}} \times S$$

**Étape 2, retrancher.** Les deux forces ont la même direction et des sens contraires :

$$F = p_{\text{abs}} \times S - p_{\text{atm}} \times S$$

**Étape 3, factoriser par l'aire.**

$$F = (p_{\text{abs}} - p_{\text{atm}}) \times S = p \times S$$

**Conclusion.** La force nette vaut $F = p \times S$, en newtons, avec la pression **relative**, celle du manomètre.

**Source.** [Manon Leconte, *Description d'un fluide au repos*, École normale supérieure de Lyon, 2020, « Force pressante et pression »](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/description_fluide_repos.pdf)

:::

## La surface des deux faces

La face pleine est un disque. On mesure son **diamètre** $d$, pas son rayon, et l'aire s'écrit :

$$S_{\text{pleine}} = \frac{\pi \times d^2}{4}$$

La face annulaire est ce disque, moins le disque caché par la tige de diamètre $d_t$ :

$$S_{\text{annulaire}} = \frac{\pi \times (d^2 - d_t^2)}{4}$$

- $d$ et $d_t$ sont les diamètres du piston et de la tige, en mm ;
- les deux aires sont en mm².

Par exemple, un piston de 20 mm a une face pleine de $\pi \times 400 / 4 \approx 314{,}2$ mm². Avec une tige de 10 mm, il reste $\pi \times (400 - 100) / 4 \approx 235{,}6$ mm² en rentrée.

**Ce que cela représente.**

- **Données.** Un vérin de diamètre $d = 50$ mm, avec une tige de diamètre $d_t = 20$ mm.
- **Méthode.** On calcule $S_{\text{pleine}} = \pi \times d^2 / 4$, puis on retire l'aire de la tige, $\pi \times d_t^2 / 4$.
- **Résultat.** $S_{\text{pleine}} \approx 1\,963{,}5$ mm² et $S_{\text{annulaire}} \approx 1\,963{,}5 - 314{,}2 = 1\,649{,}3$ mm².
- **Interprétation.** Ici, la face annulaire vaut 84 % de la face pleine : la force de rentrée est 16 % plus faible que la force de sortie.

![Face pleine d'un piston de diamètre 50 mm (≈ 1 963,5 mm²) et face annulaire avec une tige de 20 mm (≈ 1 649,3 mm²)](img/vrn-faces.svg)

::: demonstration Aires de la face pleine et de la face annulaire

**Données.** Un disque de rayon $r$ a pour aire $\pi \times r^2$. Le piston a pour diamètre $d$ et la tige a pour diamètre $d_t$.

**On cherche.** L'aire de la face pleine et celle de la face annulaire, avec les diamètres.

**Raisonnement.** Démonstration directe : on remplace le rayon par la moitié du diamètre, puis on retranche deux aires.

**Étape 1, face pleine.** Le rayon vaut $d / 2$, et son carré vaut $d^2 / 4$ :

$$S_{\text{pleine}} = \pi \times \left(\frac{d}{2}\right)^2 = \frac{\pi \times d^2}{4}$$

**Étape 2, section de la tige.** Le même calcul donne l'aire cachée :

$$S_{\text{tige}} = \frac{\pi \times d_t^2}{4}$$

**Étape 3, face annulaire.** On retranche, puis on met $\pi / 4$ en facteur :

$$S_{\text{annulaire}} = \frac{\pi \times d^2}{4} - \frac{\pi \times d_t^2}{4} = \frac{\pi \times (d^2 - d_t^2)}{4}$$

**Conclusion.** Les deux aires sont en mm² quand les diamètres sont en mm.

**Source.** [Daniel Perrin, *Longueur d'arc, aire de secteur, fonctions trigonométriques*, université Paris-Saclay, « L'aire du disque », pour l'aire du disque](https://www.imo.universite-paris-saclay.fr/~daniel.perrin/CAPES/geometrie/trigo.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression relative de l'air, en bar ou en N/mm² | 6 bar, soit 0,6 N/mm² |
| $p_{\text{abs}}$ | pression absolue, comptée à partir du vide | 7 bar pour un réseau à 6 bar |
| $F$ | force pressante sur le piston, en N | force de sortie d'un vérin de bridage |
| $S$ | surface du piston qui reçoit l'air, en mm² | environ 1 963,5 mm² pour un diamètre de 50 mm |
| $d$ | diamètre du piston, en mm | diamètres normalisés : 32, 40, 50, 63, 80 mm |
| $d_t$ | diamètre de la tige, en mm | 20 mm pour un vérin de diamètre 50 ou 63 mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pression d'un appui<br/>p = F / S (3ème)"] --> N["Pression d'un gaz<br/>F = p × S (2nde)"]
    M["Proportionnalité<br/>(mathématiques, 3ème)"] --> N
    N --> H["Loi de Hooke<br/>et traction (1ère)"]
    H --> R["Traction et<br/>compression (BUT)"]
    click P href "pression-appuis.md"
    click M href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click H href "hooke-traction.md"
    click R href "../../resistance-des-materiaux/fil-1-bases/traction-compression.md"
```

En 3ème, la [pression d'un appui](pression-appuis.md) disait si un contact marque la matière. Ici, la même relation sert dans l'autre sens : on part d'une pression et on obtient une force. Cette force est [proportionnelle](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) à la pression, et aussi à la surface du piston.

En Première, la [loi de Hooke](hooke-traction.md) dit de combien une tige s'allonge quand un vérin la tire. Au BUT, la [traction et la compression](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) vérifient que la tige résiste à cette force.

# Exemple travaillé

**Un vérin pneumatique de diamètre 50 mm est alimenté à 6 bar sur sa face pleine.** On cherche la force de sortie de la tige.

**Étape 1, convertir la pression.** 1 bar vaut 0,1 N/mm², donc :

$$p = 6 \times 0{,}1 = 0{,}6 \text{ N/mm}^2$$

**Étape 2, calculer la surface de la face pleine.** Le rayon vaut 25 mm :

$$S = \pi \times r^2 = \pi \times 25^2 \approx 1\,963{,}5 \text{ mm}^2$$

**Étape 3, calculer la force.**

$$F = p \times S = 0{,}6 \times 1\,963{,}5 \approx 1\,178 \text{ N}$$

**Étape 4, vérifier avec les unités du système international.** On a $p = 6 \times 10^5$ Pa et $S \approx 1{,}9635 \times 10^{-3}$ m² :

$$F = p \times S = 6 \times 10^5 \times 1{,}9635 \times 10^{-3} \approx 1\,178 \text{ N}$$

Les deux routes donnent le même résultat. Cette force équivaut au poids d'une masse d'environ 120 kg.

![Vérin de diamètre 50 mm à 6 bar : la pression de 0,6 N/mm² agit sur ≈ 1 963,5 mm², la tige sort avec ≈ 1 178 N](img/vrn-graphe-ex.svg)

**Sur le schéma.**

- **Les flèches bleues.** Elles représentent la poussée de l'air, perpendiculaire à la face pleine du piston.
- **La flèche violette.** C'est la force de sortie de la tige, ≈ 1 178 N.
- **Interprétation.** Le vérin multiplie une pression modeste, 0,6 N sur chaque mm², par près de 2 000 mm² : c'est ce qui lui donne sa force.

# Pièges classiques

> **Piège classique** : se tromper d'un facteur 10 entre bar et N/mm². **Copie fautive :** « à 6 bar, $F = 6 \times 1\,963{,}5 \approx 11\,781$ N ». **Diagnostic :** 6 bar ne font pas 6 N/mm². **Correction :** 1 bar vaut 0,1 N/mm², donc $F = 0{,}6 \times 1\,963{,}5 \approx 1\,178$ N. Avec l'erreur, on choisit un vérin bien trop petit.

> **Piège n°2** : ajouter la pression atmosphérique dans la force d'un vérin. **Copie fautive :** « l'air est à 7 bar absolus, donc $F = 0{,}7 \times S$ ». **Diagnostic :** l'atmosphère pousse aussi de l'autre côté du piston. **Correction :** on prend la pression relative, celle du manomètre : $F = 0{,}6 \times S$.

> **Piège n°3** : oublier la tige en rentrée. **Copie fautive :** « le vérin tire avec 1 178 N, comme il pousse ». **Diagnostic :** l'air ne touche pas la partie du piston cachée par la tige. **Correction :** on prend la face annulaire, soit environ 990 N avec une tige de 20 mm.

> **Piège n°4** : retrancher les diamètres avant de mettre au carré. **Copie fautive :** « face annulaire : $\pi \times (50 - 20)^2 / 4 \approx 707$ mm² ». **Diagnostic :** $(50 - 20)^2 = 900$, alors que $50^2 - 20^2 = 2\,100$. **Correction :** on met chaque diamètre au carré, puis on retranche : $\pi \times 2\,100 / 4 \approx 1\,649{,}3$ mm².

> **Piège n°5** : utiliser la pression du manomètre dans la loi de Mariotte. **Copie fautive :** « 1 bar au manomètre, volume divisé par 2, donc 2 bar au manomètre ». **Diagnostic :** cette loi compte la pression à partir du vide. **Correction :** on part de 2 bar absolus, on arrive à 4, soit 3 bar au manomètre.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La force d'un petit vérin

**Difficulté : 1/5**

Un vérin pneumatique de diamètre 40 mm est alimenté à 5 bar sur sa face pleine. On prend $g = 9{,}81$ N/kg.

1. Convertir la pression en N/mm².
2. Calculer la surface de la face pleine du piston.
3. Calculer la force de sortie.
4. Calculer la masse dont le poids vaut cette force.

**Solution**

1. **Conversion.** 1 bar vaut 0,1 N/mm², donc $p = 5 \times 0{,}1 = 0{,}5$ N/mm².

2. **Surface.** Le rayon vaut 20 mm :

   $$S = \pi \times r^2 = \pi \times 20^2 \approx 1\,256{,}6 \text{ mm}^2$$

3. **Force.** On multiplie la pression par la surface :

   $$F = p \times S = 0{,}5 \times 1\,256{,}6 \approx 628{,}3 \text{ N}$$

4. **Masse.** Le poids s'écrit $P = m \times g$. On divise par $g$ : $m = 628{,}3 / 9{,}81 \approx 64$ kg.

![Exercice 1 : vérin de diamètre 40 mm alimenté à 5 bar (0,5 N/mm²) ; l'air agit sur ≈ 1256,6 mm² ; la tige sort avec ≈ 628,3 N, le poids d'environ 64 kg](img/vrn-petit.svg)

**Sur le schéma.**

- **Les flèches bleues.** L'air pousse perpendiculairement à la face pleine du piston.
- **La flèche violette.** La tige transmet la force de sortie, ≈ 628,3 N.
- **Interprétation.** Une pression de 0,5 N par mm² suffit à équilibrer le poids de 64 kg, parce qu'elle agit sur plus de 1 200 mm².

## Exercice 2 — Le couvercle du réservoir

**Difficulté : 2/5**

Un réservoir d'air comprimé est fermé par un couvercle circulaire de diamètre 200 mm. Le manomètre du réservoir affiche 6 bar. On prend $g = 9{,}81$ N/kg.

1. Donner la pression absolue de l'air dans le réservoir.
2. Calculer la surface du couvercle.
3. Calculer la force nette que l'air exerce sur le couvercle.
4. Quelle masse a un poids égal à cette force ? Pourquoi le couvercle est-il fixé par de nombreuses vis ?

**Solution**

1. **Pression absolue.** On ajoute l'atmosphère, environ 1 bar : $6 + 1 = 7$ bar.

2. **Surface.** Le couvercle est un disque de rayon 100 mm :

   $$S = \pi \times r^2 = \pi \times 100^2 \approx 31\,415{,}9 \text{ mm}^2$$

3. **Force nette.** L'air intérieur pousse avec 7 bar, l'atmosphère retient avec 1 bar. Il reste 6 bar, soit 0,6 N/mm² :

   $$F = p \times S = 0{,}6 \times 31\,415{,}9 \approx 18\,850 \text{ N}$$

4. **Masse.** $m = F / g \approx 18\,850 / 9{,}81 \approx 1\,921$ kg, près de 2 tonnes. Une seule vis ne tiendrait pas : on partage cette force entre toutes les vis.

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
3. Choisir un diamètre normalisé.
4. Calculer la force de sortie du vérin choisi.

**Solution**

1. **Surface.** 6 bar valent 0,6 N/mm². On isole la surface dans $F = p \times S$ :

   $$S = \frac{F}{p} = \frac{1\,500}{0{,}6} = 2\,500 \text{ mm}^2$$

2. **Diamètre.** On isole le diamètre dans $S = \pi \times d^2 / 4$ :

   $$d = \sqrt{\frac{4 \times S}{\pi}} = \sqrt{\frac{4 \times 2\,500}{\pi}} \approx 56{,}4 \text{ mm}$$

3. **Choix.** 50 mm est trop petit. On prend le diamètre normalisé juste au-dessus : 63 mm.

4. **Force obtenue.** Le rayon vaut 31,5 mm, et la surface $\pi \times 31{,}5^2 \approx 3\,117{,}2$ mm² :

   $$F = p \times S = 0{,}6 \times 3\,117{,}2 \approx 1\,870 \text{ N}$$

   C'est plus que les 1 500 N demandés.

::: demonstration

**Données.** Une force de sortie $F$ est demandée, à la pression relative $p$. La face pleine a pour aire $\pi \times d^2 / 4$. Les trois grandeurs sont positives.

**On cherche.** Une formule qui donne directement le diamètre minimal $d$.

**Raisonnement.** Démonstration directe : on remplace la surface dans $F = p \times S$, puis on isole $d$.

:::: calcul Isoler le diamètre
- [3] On remplace la surface par son expression :

  $$F = p \times \frac{\pi \times d^2}{4}$$

- [4] On multiplie les deux membres par 4, puis on les divise par $\pi \times p$ :

  $$d^2 = \frac{4 \times F}{\pi \times p}$$

- [1] Le diamètre est positif, on prend la racine carrée :

  $$d = \sqrt{\frac{4 \times F}{\pi \times p}}$$

::::

**Conclusion.** Avec $F$ en N et $p$ en N/mm², le diamètre est en mm. Il dépend de la racine carrée de la force. Pour une force 4 fois plus grande, il suffit d'un diamètre 2 fois plus grand.

:::

Le programme choisit le vérin. Changez la force ou la pression du réseau pour traiter un autre poste.

```python run
from math import pi, sqrt

required_force = 1500  # force de sortie demandée, en N
pressure = 6 * 0.1     # 6 bar, en N/mm²

min_diameter = sqrt(4 * required_force / (pi * pressure))
shown = f"{min_diameter:.1f}".replace(".", ",")
print(f"diamètre minimal : {shown} mm")

for diameter in [32, 40, 50, 63, 80]:
    force = pressure * pi * diameter ** 2 / 4
    verdict = "suffit" if force >= required_force else "trop petit"
    print(f"vérin de {diameter} mm : {force:.0f} N, {verdict}")
```

![Force de sortie à 6 bar selon le diamètre : la courbe dépasse 1 500 N à partir de ≈ 56,4 mm ; le diamètre normalisé de 63 mm donne ≈ 1 870 N](img/vrn-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe violette.** Elle donne la force de sortie à 6 bar pour chaque diamètre : elle monte comme le carré du diamètre.
- **La ligne rouge.** C'est le besoin, 1 500 N ; la courbe la croise à ≈ 56,4 mm.
- **Les points.** Les points gris sont les autres diamètres normalisés ; le point vert est le vérin choisi, 63 mm, à ≈ 1 870 N.
- **Interprétation.** La force dépend du carré du diamètre : passer de 50 à 63 mm fait gagner près de 60 % de force.

## Exercice 4 — La ventouse qui soulève une tôle

**Difficulté : 3/5**

Une ventouse soulève une tôle de 15 kg. Son diamètre vaut 80 mm. L'appareil qui mesure le vide affiche $-0{,}6$ bar sous la ventouse : la pression relative y est négative. Par sécurité, la force de maintien doit valoir au moins 2 fois le poids de la tôle. On prend $g = 9{,}81$ N/kg et une pression atmosphérique de 1 bar.

1. Calculer la pression absolue sous la ventouse.
2. Expliquer pourquoi la tôle est plaquée contre la ventouse.
3. Calculer la surface de la ventouse.
4. Calculer la force de maintien, avec l'écart de pression de 0,6 bar.
5. La ventouse respecte-t-elle la règle de sécurité ? Justifier par un calcul.

**Solution**

1. **Pression absolue.** On ajoute l'atmosphère à la pression relative : $1 + (-0{,}6) = 0{,}4$ bar.

2. **Explication.** Sous la tôle, l'atmosphère pousse vers le haut avec 1 bar. Dans la ventouse, l'air ne repousse qu'avec 0,4 bar. La poussée vers le haut l'emporte.

3. **Surface.** Le rayon vaut 40 mm : $S = \pi \times 40^2 \approx 5\,026{,}5$ mm².

4. **Force de maintien.** L'écart de 0,6 bar vaut 0,06 N/mm² :

   $$F = p \times S = 0{,}06 \times 5\,026{,}5 \approx 301{,}6 \text{ N}$$

5. **Sécurité.** Le poids vaut $P = m \times g = 15 \times 9{,}81 = 147{,}15$ N. La règle demande $2 \times 147{,}15 = 294{,}3$ N. La ventouse donne 301,6 N : la règle est respectée, de justesse.

![Exercice 4 : ventouse de diamètre 80 mm sur une tôle de 15 kg ; 1 bar d'atmosphère sous la tôle, 0,4 bar absolu dans la ventouse ; force de maintien ≈ 301,6 N pour 294,3 N exigés (2 fois le poids de 147,15 N)](img/vrn-ventouse.svg)

**Sur le schéma.**

- **Les flèches bleues du bas.** L'atmosphère pousse la tôle vers le haut avec 1 bar.
- **Les flèches bleues du haut, plus courtes.** L'air de la ventouse ne repousse qu'avec 0,4 bar.
- **Interprétation.** La ventouse n'aspire pas la tôle : c'est l'atmosphère qui la plaque, parce qu'on a retiré de l'air au-dessus.

## Exercice 5 — Comprimer l'air d'un cylindre

**Difficulté : 4/5**

Un cylindre fermé par un piston de diamètre 50 mm contient 400 cm³ d'air à la pression atmosphérique, 1 bar absolu. On pousse le piston lentement jusqu'à 100 cm³. La température reste constante.

**Loi donnée.** La quantité d'air et la température ne changent pas. D'après la **loi de Mariotte**, étudiée en Première, le produit $p \times V$ de la pression absolue par le volume ne change pas non plus. Cette loi vient de l'expérience et vaut pour les pressions faibles, au-dessous d'une dizaine de bars.

1. Calculer la pression absolue finale.
2. Quelle pression lit-on alors au manomètre ?
3. Calculer la force nette de l'air sur le piston à la fin.
4. À quel volume lit-on 1 bar au manomètre ?
5. On retire deux fois 100 cm³ : de 400 à 300 cm³, puis de 200 à 100 cm³. La pression augmente-t-elle autant les deux fois ? Justifier par un calcul.

**Solution**

1. **Pression absolue.** Le produit ne change pas : $p_1 \times V_1 = p_2 \times V_2$. On isole $p_2$ :

   $$p_2 = \frac{p_1 \times V_1}{V_2} = \frac{1 \times 400}{100} = 4 \text{ bar}$$

2. **Manomètre.** Il retire l'atmosphère : $4 - 1 = 3$ bar.

3. **Force nette.** 3 bar valent 0,3 N/mm², et le piston mesure $\pi \times 25^2 \approx 1\,963{,}5$ mm² :

   $$F = p \times S = 0{,}3 \times 1\,963{,}5 \approx 589 \text{ N}$$

4. **Volume.** 1 bar au manomètre fait 2 bar absolus : $V = 400 / 2 = 200$ cm³.

5. **Non.** De 400 à 300 cm³, la pression passe de 1 à $400 / 300 \approx 1{,}33$ bar : elle gagne 0,33 bar. De 200 à 100 cm³, elle passe de 2 à 4 bar : elle gagne 2 bar, 6 fois plus.

::: demonstration

**Données.** Un gaz suit la loi de Mariotte : sa pression absolue vaut $p = k / V$, où $k$ est un nombre positif qui ne change pas. On retire un volume $v$ à partir du volume $V$, avec $v$ plus petit que $V$.

**On cherche.** L'augmentation de pression, notée $\Delta p$.

**Raisonnement.** Démonstration directe : on écrit la pression après et avant, puis on retranche en réduisant au même dénominateur.

**Étape 1, écrire la différence.** Le volume passe de $V$ à $V - v$ :

$$\Delta p = \frac{k}{V - v} - \frac{k}{V}$$

**Étape 2, réduire au même dénominateur.**

$$\Delta p = \frac{k \times V - k \times (V - v)}{V \times (V - v)} = \frac{k \times v}{V \times (V - v)}$$

**Conclusion.** Pour un même volume $v$ retiré, le dénominateur est plus petit quand $V$ est plus petit. L'augmentation de pression, en bar, est donc plus grande en fin de course : le gaz devient de plus en plus dur à comprimer.

:::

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
2. Calculer la surface annulaire.
3. Calculer la force de rentrée.
4. Calculer la marge, en pourcentage de l'effort à vaincre. Ce vérin convient-il ?
5. On essaie un vérin de 63 mm, avec la même tige de 20 mm. Calculer sa force de rentrée et sa marge.

**Solution**

1. **Sortie.** La face pleine mesure $\pi \times 25^2 \approx 1\,963{,}5$ mm² :

   $$F_{\text{sortie}} = p \times S_{\text{pleine}} = 0{,}6 \times 1\,963{,}5 \approx 1\,178 \text{ N}$$

2. **Surface annulaire.** On met chaque diamètre au carré, puis on retranche :

   $$S_{\text{annulaire}} = \frac{\pi \times (d^2 - d_t^2)}{4} = \frac{\pi \times (2\,500 - 400)}{4} \approx 1\,649{,}3 \text{ mm}^2$$

3. **Rentrée.**

   $$F_{\text{rentrée}} = p \times S_{\text{annulaire}} = 0{,}6 \times 1\,649{,}3 \approx 989{,}6 \text{ N}$$

4. **Marge.** On compare l'excédent de force à l'effort à vaincre :

   $$\frac{989{,}6 - 981}{981} \times 100 \approx 0{,}9 \text{ \%}$$

   Le vérin ne convient pas : à la moindre baisse de pression, le chariot ne revient plus.

5. **Vérin de 63 mm.** La surface annulaire vaut $\pi \times (3\,969 - 400) / 4 \approx 2\,803$ mm² :

   $$F_{\text{rentrée}} = 0{,}6 \times 2\,803 \approx 1\,682 \text{ N}$$

   La marge vaut $(1\,682 - 981) / 981 \times 100 \approx 71$ % : ce vérin ramène le chariot sans difficulté.

::: demonstration

**Données.** Un vérin de diamètre $d$, à tige de diamètre $d_t$, reçoit la même pression $p$ en sortie et en rentrée.

**On cherche.** Le quotient de la force de rentrée par la force de sortie.

**Raisonnement.** Démonstration directe : on écrit les deux forces, on les divise, puis on simplifie par ce qui est commun.

**Étape 1, écrire le quotient.** La pression $p$ et le facteur $\pi / 4$ sont les mêmes en haut et en bas, on simplifie :

$$\frac{F_{\text{rentrée}}}{F_{\text{sortie}}} = \frac{p \times \pi \times (d^2 - d_t^2) / 4}{p \times \pi \times d^2 / 4} = \frac{d^2 - d_t^2}{d^2}$$

**Étape 2, séparer la fraction.**

$$\frac{F_{\text{rentrée}}}{F_{\text{sortie}}} = 1 - \left(\frac{d_t}{d}\right)^2$$

**Étape 3, remplacer par les valeurs.** Pour $d = 50$ mm et $d_t = 20$ mm, on trouve $1 - 0{,}4^2 = 0{,}84$.

**Conclusion.** Le quotient, sans unité, ne dépend pas de la pression : le vérin de 50 mm rentre toujours avec 84 % de sa force de sortie. On vérifie : $0{,}84 \times 1\,178 \approx 990$ N.

:::

![Forces à 6 bar : vérin de 50 mm, sortie ≈ 1 178 N et rentrée ≈ 990 N, à peine au-dessus des 981 N ; vérin de 63 mm, sortie ≈ 1 870 N et rentrée ≈ 1 682 N, marge de ≈ 71 %](img/vrn-graphe-ex3.svg)

**Sur le schéma.**

- **La ligne orange.** C'est l'effort à vaincre, 981 N.
- **La barre rouge.** La rentrée du vérin de 50 mm, ≈ 990 N, touche presque la ligne : la marge n'est que de ≈ 0,9 %.
- **La barre verte.** La rentrée du vérin de 63 mm, ≈ 1 682 N, dépasse largement la ligne.
- **Interprétation.** Chaque vérin rentre moins fort qu'il ne sort. Quand l'effort utile se fait en rentrée, c'est la face annulaire qui décide du choix.

## Exercice 7 — Le vérin d'un plateau élévateur (exercice pivot : choisir avec une marge)

**Difficulté : 5/5**

Un vérin vertical soulève un plateau chargé, de 90 kg en tout, en sortant sa tige. Le réseau affiche 6 bar en temps normal, mais il descend à 5 bar quand toutes les machines tournent : on calcule donc à 5 bar.

Le bureau des méthodes impose une force de sortie au moins 50 % plus grande que le poids à soulever. Les diamètres normalisés sont 32, 40, 50, 63 et 80 mm. On prend $g = 9{,}81$ N/kg.

![Exercice 7 : vérin vertical sous un plateau de 90 kg ; poids 882,9 N vers le bas ; l'air, à 5 bar au plus bas, pousse la face pleine du piston vers le haut](img/vrn-plateau.svg)

**Rappel.** [Augmenter une grandeur de 50 %](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md), c'est la multiplier par $1 + 50 / 100 = 1{,}5$.

**Rappel.** [La fonction carré](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) est croissante sur $[0 \,; +\infty[$ : pour des nombres positifs, $d^2 \geq a$ équivaut à $d \geq \sqrt{a}$.

1. Calculer le poids du plateau.
2. Calculer la force de sortie exigée.
3. Calculer la surface minimale du piston, puis son diamètre minimal.
4. Choisir le diamètre normalisé et calculer sa force de sortie à 5 bar.
5. Calculer sa marge, en pourcentage du poids.
6. Un technicien propose le vérin de 50 mm, « puisqu'à 6 bar il donne 1 178 N ». Que lui répondre ?

**Solution**

1. **Poids.** $P = m \times g = 90 \times 9{,}81 = 882{,}9$ N.

2. **Force exigée.** $1{,}5 \times 882{,}9 \approx 1\,324{,}4$ N.

3. **Dimensions.** 5 bar valent 0,5 N/mm² :

   $$S = \frac{F}{p} = \frac{1\,324{,}4}{0{,}5} \approx 2\,648{,}7 \text{ mm}^2$$

   On en tire le diamètre :

   $$d = \sqrt{\frac{4 \times S}{\pi}} = \sqrt{\frac{4 \times 2\,648{,}7}{\pi}} \approx 58{,}1 \text{ mm}$$

4. **Choix.** Le diamètre normalisé suivant est 63 mm. Sa face mesure environ 3 117,2 mm² :

   $$F = p \times S = 0{,}5 \times 3\,117{,}2 \approx 1\,558{,}6 \text{ N}$$

5. **Marge.** $(1\,558{,}6 - 882{,}9) / 882{,}9 \times 100 \approx 76{,}5$ %, plus que les 50 % exigés.

6. **Réponse.** Le calcul à 6 bar oublie la baisse du réseau. À 5 bar, le vérin de 50 mm ne donne que $0{,}5 \times 1\,963{,}5 \approx 981{,}7$ N, soit 11,2 % de marge. Même à 6 bar, il n'aurait que 33 % de marge.

**Décision : monter un vérin de 63 mm ; celui de 50 mm n'a plus que 11 % de marge quand le réseau baisse.**

Le programme calcule la marge de chaque vérin. Changez la masse ou la pression la plus basse pour dimensionner un autre plateau.

```python run
from math import pi

mass = 90             # masse du plateau chargé, en kg
gravity = 9.81        # intensité de la pesanteur, en N/kg
pressure = 5 * 0.1    # pression la plus basse, 5 bar, en N/mm²

weight = mass * gravity
for diameter in [32, 40, 50, 63, 80]:
    force = pressure * pi * diameter ** 2 / 4
    margin = (force - weight) / weight * 100
    shown = f"{margin:.1f}".replace(".", ",")
    verdict = "convient" if margin >= 50 else "refusé"
    print(f"vérin de {diameter} mm : {force:.0f} N, marge {shown} %, {verdict}")
```

![Exercice 7 : force de sortie à 5 bar en fonction du diamètre du piston, F = 0,5 × π × d² / 4 ; force exigée 1324,4 N ; diamètre minimal ≈ 58,1 mm ; 50 mm donne 981,7 N, insuffisant ; 63 mm donne 1558,6 N](img/vrn-plateau-graphe.svg)

**Sur le graphe.**

- **La parabole bleue.** La force grandit comme le carré du diamètre : passer de 50 à 63 mm multiplie la force par $(63 / 50)^2 \approx 1{,}59$.
- **La droite rouge.** Elle coupe la courbe vers 58,1 mm, le diamètre minimal.
- **Interprétation.** Le premier diamètre normalisé au-delà de 58,1 mm est 63 mm : c'est le bon choix, et 80 mm serait surdimensionné.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. De l'air à 4 bar pousse sur un piston de 500 mm². Calculez la force, en newtons.
2. Le manomètre d'un pneu affiche 2,5 bar. Donnez la pression absolue de l'air.
3. Inès affirme : « À la même pression, un vérin double effet tire aussi fort qu'il pousse. » Vrai ou faux ? Justifiez par une phrase.
4. On double le diamètre d'un piston sans changer la pression. Par combien la force est-elle multipliée ?
5. Cette question vient du cours de 3ème sur la pression. Une force de 600 N appuie sur un patin de 200 mm². Calculez la pression, en MPa.

**Solution**

1. **200 N.** 4 bar valent 0,4 N/mm², et 0,4 fois 500 donne 200. À revoir : [La force pressante sur un piston](#la-force-pressante-sur-un-piston).
2. **3,5 bar.** On ajoute 1 bar d'atmosphère à la pression du manomètre. À revoir : [Pression relative et pression absolue](#pression-relative-et-pression-absolue).
3. **Faux : il tire moins fort.** En rentrée, la tige cache une partie du piston, donc la surface est plus petite. À revoir : [Le vérin, convertisseur de pression en force](#le-verin-convertisseur-de-pression-en-force).
4. **Par 4.** L'aire dépend du carré du diamètre, et la force est proportionnelle à l'aire. À revoir : [La surface des deux faces](#la-surface-des-deux-faces).
5. **3 MPa.** On divise 600 N par 200 mm² ; des newtons sur des mm² donnent des MPa. À revoir : [pression, appuis et écrasement](pression-appuis.md).

## L'essentiel

- Un gaz sous pression pousse sur toutes les parois qu'il touche, perpendiculairement à chacune.
- Un vérin transforme une pression en force.
  - $\boldsymbol{F = p \times S}$
  - $\boldsymbol{1 \text{ bar} = 0{,}1 \text{ N/mm}^2}$
- En sortie, l'air pousse sur la face pleine ; en rentrée, sur la face annulaire, plus petite.
  - $\boldsymbol{S_{\text{pleine}} = \dfrac{\pi \times d^2}{4}}$
  - $\boldsymbol{S_{\text{annulaire}} = \dfrac{\pi \times (d^2 - d_t^2)}{4}}$
- Le manomètre lit la pression relative. La pression absolue vaut environ 1 bar de plus. La force d'un vérin se calcule avec la pression relative.
- Pour choisir un vérin, on calcule le diamètre minimal, puis on prend le diamètre normalisé au-dessus.
  - $\boldsymbol{d = \sqrt{\dfrac{4 \times S}{\pi}}}$
- Image mentale : une foule de petites mains, une par millimètre carré, qui poussent toutes pareil. Plus le piston est grand, plus il y a de mains.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir une pression | 1 bar = 100 000 Pa = 0,1 N/mm² | Les formules |
| Calculer la force d'un gaz | $F = p \times S$, avec $p$ en N/mm² et $S$ en mm² | Exercice 1 |
| Calculer directement la force de sortie | $F = p \times \pi \times d^2 / 4$ | Exemple travaillé |
| Passer du manomètre à la pression absolue | ajouter 1 bar | Exercices 2, 4 et 5 |
| Calculer la force sur une paroi | $F = p \times S$, avec $p$ relative | Exercice 2 |
| Calculer la force d'une ventouse | écart de pression avec l'atmosphère × surface | Exercice 4 |
| Comprimer un gaz à température constante | $p_1 \times V_1 = p_2 \times V_2$, en pression absolue | Exercice 5 |
| Choisir un diamètre de vérin | $S = F / p$, puis $d = \sqrt{4 \times S / \pi}$ | Exercices 3 et 7 |
| Calculer la force de rentrée | face annulaire : $\pi \times (d^2 - d_t^2) / 4$ | Exercice 6 |
| Juger un choix | marge = (force − effort) ÷ effort × 100 | Exercices 6 et 7 |

# Ressources et liens

## Sources du cours

- [Manon Leconte, *Description d'un fluide au repos*, École normale supérieure de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/description_fluide_repos.pdf) : preuve « Force nette d'un gaz sur un piston » ; énoncé et domaine de validité de la loi de Mariotte.
- [Daniel Perrin, *Longueur d'arc, aire de secteur, fonctions trigonométriques*, université Paris-Saclay](https://www.imo.universite-paris-saclay.fr/~daniel.perrin/CAPES/geometrie/trigo.pdf) : preuve « Aires de la face pleine et de la face annulaire ».

## Vidéos et liens

- [Vidéos : la pression d'un gaz et la force pressante, Seconde (YouTube)](https://www.youtube.com/results?search_query=pression+d%27un+gaz+force+pressante+seconde)
- [Vidéos : le fonctionnement d'un vérin pneumatique double effet (YouTube)](https://www.youtube.com/results?search_query=v%C3%A9rin+pneumatique+double+effet+fonctionnement)
- [Vidéos : calculer la force d'un vérin (YouTube)](https://www.youtube.com/results?search_query=calcul+force+v%C3%A9rin+pneumatique)
- [Vidéos : pression absolue et pression relative (YouTube)](https://www.youtube.com/results?search_query=pression+absolue+pression+relative)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
