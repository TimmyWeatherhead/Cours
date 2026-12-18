---
id: Timmy-PHY-MFL-PCHA-001
titre: Écoulement d'un fluide réel : nombre de Reynolds et pertes de charge
niveau: avance
classe: BAC+2
tags: [but-gmp, mécanique des fluides, fluide réel, viscosité, nombre de Reynolds, pertes de charge, diagramme de Moody, pompe]
ordre: 3
resume: Un fluide réel frotte sur les parois et sur lui-même ; le nombre de Reynolds, Re = v D / ν, dit si l'écoulement est laminaire, Re < 2 000, ou turbulent, Re > 4 000. Le long d'une conduite, la charge baisse : pertes régulières Δh = λ (L / D) v² / (2 g), avec λ = 64 / Re en laminaire et λ lu sur le diagramme de Moody en turbulent ; pertes singulières Δh = K v² / (2 g) aux coudes, vannes et entrées. La pompe doit fournir la hauteur géométrique, la vitesse et toutes les pertes.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [Bernoulli pour un fluide parfait](bernoulli-fluide-parfait.md) (BUT), [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) (BUT) · outil maths : [logarithme décimal](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) · **Sert à** : le choix d'une pompe sur un réseau réel, [les efforts sur les coudes et les jets](quantite-mouvement-pompes-reseau.md) (BAC+3)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R5.05 « Ingénierie de construction mécanique » (« Notions élémentaires d'hydraulique industrielle »), vue en 3e année ; les pertes de charge n'y sont pas nommées, ce cours les présente en plus

# Ce que la notion représente

**Place dans les programmes.** Dans la voie générale, le programme de physique-chimie de Terminale (2019) modélise l'écoulement d'un fluide incompressible en régime permanent : débit volumique et sa conservation, relation de Bernoulli (fournie), effet Venturi ; il ne parle ni de viscosité, ni de régime laminaire ou turbulent, ni de nombre de Reynolds, ni de pertes de charge. Le programme de Première étudie l'énergie mécanique et les forces non conservatives, qui la font diminuer. En série STI2D, le programme de physique-chimie de Terminale traite la statique des fluides et renvoie la dynamique des fluides au supérieur ; le programme d'ingénierie de la série, commun aux deux enseignements de Première, innovation technologique (IT) et ingénierie et développement durable (I2D), et à celui de Terminale, ingénierie, innovation et développement durable (2I2D), cite les pertes de charge parmi les pertes d'énergie à limiter. Ce cours de BAC+2 les calcule pour les conduites de l'atelier, à la suite du cours de [Bernoulli](bernoulli-fluide-parfait.md).

## Un fluide réel frotte

<!-- zone-niveau viscosite : Terminale → BAC+2 -->
::: niveau Terminale
En Terminale générale, la relation de Bernoulli décrit l'écoulement permanent d'un fluide incompressible qui ne frotte pas. Un fluide réel, lui, frotte : ses couches glissent les unes sur les autres, comme les cartes d'un paquet que l'on pousse du plat de la main, et chaque couche freine sa voisine. La couche qui touche la paroi y reste collée : sa vitesse y est nulle. Cette résistance du fluide au glissement de ses couches s'appelle la **viscosité** ; elle n'est pas au programme de physique-chimie de Terminale, et ce cours de BAC+2 de ce site la présente.

On la chiffre par la **viscosité cinématique**, notée $\nu$ (la lettre grecque « nu »), en m²/s : plus $\nu$ est grande, plus le fluide résiste au glissement. L'eau à 20 °C a $\nu = 1{,}0 \times 10^{-6}$ m²/s ; une huile hydraulique ISO VG 46 à 40 °C a $\nu = 46 \times 10^{-6}$ m²/s, 46 fois plus que l'eau. Froide, à 10 °C, la même huile monte à environ $400 \times 10^{-6}$ m²/s : elle est alors ≈ 8,7 fois plus visqueuse qu'à 40 °C.
:::

::: niveau BAC+1
Un fluide réel a une **viscosité** : ses couches glissent les unes sur les autres en frottant, et la couche au contact de la paroi y reste collée, avec une vitesse nulle. Le cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) de BAC+1 de ce site en montre un effet sans le chiffrer : une huile trop chaude devient trop fluide. Ce cours mesure ce frottement interne par la **viscosité cinématique** $\nu$, en m²/s : $1{,}0 \times 10^{-6}$ m²/s pour l'eau à 20 °C, $46 \times 10^{-6}$ m²/s pour une huile hydraulique ISO VG 46 à 40 °C, environ $400 \times 10^{-6}$ m²/s pour la même huile à 10 °C, ≈ 8,7 fois plus visqueuse qu'à chaud.
:::

::: niveau BAC+2
Un fluide réel a une **viscosité** : ses couches glissent les unes sur les autres en frottant, et la couche au contact de la paroi y reste collée. Sa vitesse y est nulle. On mesure ce frottement interne par la **viscosité cinématique** $\nu$, en m²/s : $1{,}0 \times 10^{-6}$ m²/s pour l'eau à 20 °C, $46 \times 10^{-6}$ m²/s pour une huile hydraulique ISO VG 46 à 40 °C. Une huile froide est bien plus visqueuse : environ $400 \times 10^{-6}$ m²/s à 10 °C.
:::

<!-- zone-niveau vitesse-moyenne : Terminale → BAC+2 -->
::: niveau Terminale
En Terminale générale, la conservation du débit volumique d'un fluide incompressible, $Q = S \times v$, donne la vitesse du fluide dans une section de surface $S$ : on y prend une seule vitesse pour toute la section. Pour un fluide réel, la vitesse change d'un point à l'autre de la section : nulle contre la paroi, maximale au centre. On garde la relation de Terminale en précisant son sens : $v = Q / S$ est la **vitesse moyenne** sur la section, la même que dans le cours de [débit et continuité](../fil-7-fluides/debit-continuite.md).

Exemple de l'exercice 3 : 149 L/min, soit $149 / 60\,000 \approx 2{,}48 \times 10^{-3}$ m³/s, dans un tube de Ø 50 mm, de section ≈ $1{,}96 \times 10^{-3}$ m², donnent $v \approx 1{,}26$ m/s. Le premier dessin montre qu'en régime laminaire la vitesse au centre vaut le double de la vitesse moyenne : l'huile qui circule en moyenne à 4 m/s dans le tube de Ø 16 mm de l'exemple travaillé va à 8 m/s sur l'axe du tube.
:::

::: niveau BAC+1
Dans une conduite, la vitesse d'un fluide réel varie d'un point à l'autre de la section : nulle à la paroi, maximale au centre. Les formules utilisent la **vitesse moyenne** $v = Q / S$, la même que dans le cours de [débit et continuité](../fil-7-fluides/debit-continuite.md) et que pour le vérin du cours de puissance hydraulique : 149 L/min dans un tube de Ø 50 mm donnent $v \approx 1{,}26$ m/s. En régime laminaire, la vitesse sur l'axe vaut deux fois la vitesse moyenne.
:::

::: niveau BAC+2
Dans une conduite, la vitesse varie donc d'un point à l'autre de la section : nulle à la paroi, maximale au centre. Les formules utilisent la **vitesse moyenne** $v = Q / S$, la même que dans le cours de [débit et continuité](../fil-7-fluides/debit-continuite.md).
:::

![Profils de vitesse dans une conduite : un fluide parfait glisse en bloc, avec la même vitesse partout ; un fluide réel colle à la paroi, où sa vitesse est nulle ; en régime laminaire, le profil est une parabole dont le maximum vaut deux fois la vitesse moyenne ; en régime turbulent, il est aplati au centre et très raide près des parois](img/rel-profils.svg)

::: facile
Un vrai liquide frotte sur le tuyau.
Contre la paroi, il reste immobile.
Au centre du tuyau, il va le plus vite.
:::

## Deux façons de s'écouler

En 1883, Osborne Reynolds injecte un filet de colorant dans une conduite d'eau. À faible vitesse, le filet reste rectiligne : les couches glissent sans se mélanger, c'est le régime **laminaire**. À grande vitesse, le filet se brise en tourbillons et colore toute la conduite : c'est le régime **turbulent**. Entre les deux, le filet ondule : c'est la **transition**.

<!-- zone-niveau nombre-reynolds : Terminale → BAC+2 -->
::: niveau Terminale
Le régime dépend d'un seul nombre, le **nombre de Reynolds** : $Re = v D / \nu$, avec la vitesse moyenne $v$ en m/s, le diamètre intérieur $D$ en m et la viscosité cinématique $\nu$ en m²/s. Les unités se simplifient, (m/s × m) / (m²/s) = (m²/s) / (m²/s) : ce nombre n'a pas d'unité. Il compare l'inertie du fluide, sa tendance à poursuivre son mouvement, qui pousse au désordre, à sa viscosité, qui calme l'écoulement. Ce nombre n'est pas au programme de physique-chimie de Terminale ; ce cours de BAC+2 l'introduit.

Exemple du cours : l'eau à 0,5 m/s dans un tube de Ø 20 mm donne $Re = 0{,}5 \times 0{,}02 / (1{,}0 \times 10^{-6}) = 10\,000$, au-dessus de 4 000 : l'écoulement est turbulent. L'huile à 40 °C, à 4 m/s dans un tube de Ø 16 mm, donne $Re = 4 \times 0{,}016 / (46 \times 10^{-6}) \approx 1\,391$, au-dessous de 2 000 : l'écoulement est laminaire.
:::

::: niveau BAC+1
Le régime dépend d'un seul nombre sans unité, le **nombre de Reynolds**, $Re = v D / \nu$. Il compare l'inertie du fluide, qui pousse au désordre, à sa viscosité, qui calme l'écoulement : au-dessous de 2 000, l'écoulement est laminaire ; au-dessus de 4 000, il est turbulent. L'eau à 0,5 m/s dans un tube de Ø 20 mm donne $Re = 10\,000$, turbulent ; l'huile ISO VG 46 à 40 °C, à 4 m/s dans un tube de Ø 16 mm, $Re \approx 1\,391$, laminaire.
:::

::: niveau BAC+2
Le régime dépend d'un seul nombre sans unité, le **nombre de Reynolds**. Il compare l'inertie du fluide, qui pousse au désordre, à sa viscosité, qui calme l'écoulement.
:::

![Expérience de Reynolds : un filet de colorant injecté dans une conduite reste rectiligne en régime laminaire, Re < 2 000 ; il se met à onduler en régime de transition, entre 2 000 et 4 000 ; il se mélange à tout l'écoulement en régime turbulent, Re > 4 000 ; Re = v D / ν compare l'inertie du fluide à sa viscosité](img/rel-regimes.svg)

```mermaid
flowchart TB
    R["Nombre de Reynolds<br/>Re = v D / ν"] --> L["Re < 2 000<br/>laminaire"]
    R --> T["2 000 à 4 000<br/>transition"]
    R --> U["Re > 4 000<br/>turbulent"]
    L --> L2["λ = 64 / Re"]
    U --> U2["λ lu sur<br/>le diagramme de Moody"]
```

::: facile
Un liquide lent coule en couches bien rangées.
Un liquide rapide fait des tourbillons.
Un nombre, le nombre de Reynolds, dit lequel des 2 arrive.
:::

## La charge baisse le long de la conduite

<!-- zone-niveau perte-de-charge : Terminale → BAC+2 -->
::: niveau Terminale
En Terminale générale, la relation de Bernoulli, fournie, s'écrit pour l'écoulement permanent d'un fluide incompressible qui ne frotte pas : $p + \frac{1}{2} \rho v^2 + \rho g z$ garde la même valeur d'un point à l'autre de l'écoulement. En divisant chaque terme par $\rho g$, on obtient des longueurs, en mètres ; leur somme, $H = z + p / (\rho g) + v^2 / (2 g)$, s'appelle la **charge** (cours de [Bernoulli](bernoulli-fluide-parfait.md) de ce site). Sans frottement, $H$ reste la même d'un bout à l'autre de la conduite.

En Première, on a vu qu'une force non conservative, comme un frottement, fait diminuer l'énergie mécanique d'un système : l'énergie perdue chauffe les objets qui frottent. Un fluide réel subit le même sort : sa charge baisse le long de la conduite. Cette baisse, notée $\Delta h$ et comptée en mètres de fluide, est la **perte de charge** ; elle n'est pas au programme de physique-chimie de Terminale générale. Exemple du cours : 10 m de tube lisse de Ø 20 mm où l'eau circule à 0,5 m/s font perdre ≈ 0,197 m de charge, soit une baisse de pression $\rho g \Delta h = 1\,000 \times 9{,}81 \times 0{,}197 \approx 1\,930$ Pa, ≈ 1,93 kPa. La perte de charge a deux origines :

- les **pertes régulières**, le long des tronçons droits, proportionnelles à la longueur : 20 m du même tube perdraient deux fois plus, ≈ 0,394 m ;
- les **pertes singulières**, concentrées en un point : entrée, coude, vanne, rétrécissement, sortie ; un coude à 90° où l'eau circule à 2 m/s coûte à lui seul ≈ 0,183 m.
:::

::: niveau BAC+1
Sans frottement, la relation de Bernoulli garde la même **charge**, $H = z + p / (\rho g) + v^2 / (2 g)$, d'un bout à l'autre de la conduite (cours de [Bernoulli](bernoulli-fluide-parfait.md)). Un fluide réel en perd une partie en chaleur à cause des frottements : c'est la **perte de charge** $\Delta h$, comptée en mètres de fluide. Multipliée par $\rho g$, elle donne la chute de pression $\Delta p$ du cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) de BAC+1 de ce site : ≈ 0,197 m d'eau perdus sur 10 m de tube de Ø 20 mm à 0,5 m/s font ≈ 1,93 kPa. Elle a deux origines :

- les **pertes régulières**, le long des tronçons droits, proportionnelles à la longueur ;
- les **pertes singulières**, concentrées en un point : entrée, coude, vanne, rétrécissement, sortie.
:::

::: niveau BAC+2
Pour un fluide parfait, la charge $H$ reste la même d'un bout à l'autre (cours de [Bernoulli](bernoulli-fluide-parfait.md)). Un fluide réel en perd une partie en chaleur à cause des frottements : c'est la **perte de charge**, notée $\Delta h$ et comptée en mètres de fluide. Elle a deux origines :

- les **pertes régulières**, le long des tronçons droits, proportionnelles à la longueur ;
- les **pertes singulières**, concentrées en un point : entrée, coude, vanne, rétrécissement, sortie.
:::

> **À retenir** : une perte de charge est une énergie transformée en chaleur. La pompe doit la fournir en plus de la hauteur et de la vitesse.

::: facile
Le frottement fait perdre de l'énergie au liquide.
Cette perte grandit avec la longueur du tuyau.
Chaque coude et chaque vanne en ajoute un peu.
:::

# Les formules

## Le nombre de Reynolds

$$Re = \frac{v \, D}{\nu} \qquad \text{laminaire si } Re < 2\,000 \qquad \text{turbulent si } Re > 4\,000$$

**Ce que cela représente.**

- **Données.** De l'eau à 20 °C, $\nu = 1{,}0 \times 10^{-6}$ m²/s, circule à 0,5 m/s dans un tube de Ø 20 mm.
- **Méthode.** On multiplie la vitesse moyenne par le diamètre intérieur, puis on divise par la viscosité cinématique, toutes les grandeurs en unités SI.
- **Résultat.** $Re = 0{,}5 \times 0{,}02 / 10^{-6} = 10\,000$ : l'écoulement est turbulent.
- **Interprétation.** L'eau, peu visqueuse, est presque toujours turbulente dans les conduites d'atelier ; l'huile hydraulique, 46 fois plus visqueuse à 40 °C, est souvent laminaire.

## Les pertes de charge régulières

La formule de **Darcy-Weisbach** donne la perte le long d'un tronçon droit de longueur $L$ et de diamètre $D$ :

$$\Delta h_r = \lambda \, \frac{L}{D} \, \frac{v^2}{2 \, g} \qquad \Delta p_r = \rho \, g \, \Delta h_r$$

Le **coefficient de perte de charge** $\lambda$, sans unité, dépend du régime :

$$\lambda = \frac{64}{Re} \text{ (laminaire)} \qquad \frac{1}{\sqrt{\lambda}} = -2 \log_{10}\left(\frac{\varepsilon / D}{3{,}7} + \frac{2{,}51}{Re \, \sqrt{\lambda}}\right) \text{ (turbulent, Colebrook)}$$

En régime turbulent, $\lambda$ dépend aussi de la **rugosité relative** $\varepsilon / D$, où $\varepsilon$ est la hauteur moyenne des aspérités de la paroi : environ 0,0015 mm pour un tube étiré, 0,05 mm pour un tube d'acier neuf. La formule de Colebrook se résout par essais successifs ; à la main, on lit $\lambda$ sur le **diagramme de Moody**.

La relation $\lambda = 64 / Re$ est admise ici : elle se démontre à partir de l'écoulement de Poiseuille, dans l'exemple travaillé du cours de [Navier-Stokes](navier-stokes-poiseuille-couche-limite.md) (BAC+4). La formule de Colebrook, elle, ne se démontre pas : c'est une loi ajustée sur des mesures.

**Ce que cela représente.**

- **Données.** L'eau de l'exemple précédent, $Re = 10\,000$, parcourt 10 m de tube lisse de Ø 20 mm à 0,5 m/s.
- **Méthode.** On lit $\lambda$ sur la courbe « lisse » du diagramme de Moody, puis on applique Darcy-Weisbach.
- **Résultat.** $\lambda \approx 0{,}0309$ ; $\Delta h_r = 0{,}0309 \times (10 / 0{,}02) \times 0{,}5^2 / 19{,}62 \approx 0{,}197$ m, soit ≈ 1,93 kPa.
- **Interprétation.** La perte croît comme la longueur, et presque comme le carré de la vitesse en turbulent : doubler le débit multiplie la perte par 4 environ.

![Diagramme de Moody : coefficient de perte de charge λ en fonction du nombre de Reynolds, en échelles logarithmiques ; en laminaire, λ = 64 / Re ; en turbulent, λ dépend de Re et de la rugosité relative ε / D : pour un tube lisse, ≈ 0,0309 à Re = 10⁴ et ≈ 0,0116 à 10⁶ ; pour ε / D = 0,001, ≈ 0,0233 à Re ≈ 63 200 ; pour ε / D = 0,01, λ tend vers ≈ 0,038](img/rel-moody.svg)

## Les pertes de charge singulières

Chaque accident de la conduite fait perdre une fraction de la hauteur de vitesse :

$$\Delta h_s = K \, \frac{v^2}{2 \, g}$$

Le coefficient $K$, sans unité, vient des tables des fabricants : 0,5 pour une entrée à arête vive, 0,9 pour un coude à 90°, 2 pour une vanne ouverte, 1 pour une sortie dans un réservoir, où toute l'énergie cinétique est perdue.

**Ce que cela représente.**

- **Données.** Un coude à 90°, $K = 0{,}9$, sur une conduite où l'eau circule à 2 m/s.
- **Méthode.** On calcule la hauteur de vitesse, puis on la multiplie par $K$.
- **Résultat.** $\Delta h_s = 0{,}9 \times 2^2 / 19{,}62 \approx 0{,}183$ m.
- **Interprétation.** Un coude coûte autant qu'environ 30 diamètres de tube droit : sur un circuit court et tortueux, les pertes singulières dominent.

![Pertes de charge singulières : chacune vaut K v² / (2 g), avec un coefficient K tiré des tables ; entrée de conduite à arête vive K = 0,5 ; coude à 90° K = 0,9 ; vanne ouverte K = 2 ; sortie dans un réservoir K = 1, car toute l'énergie cinétique est perdue](img/rel-singulieres.svg)

## Bernoulli généralisé

Entre deux points 1 et 2, avec une pompe de hauteur manométrique $H_m$ entre les deux, le bilan de charge devient :

$$H_1 + H_m = H_2 + \Delta h_r + \Delta h_s \qquad P_h = \rho \, g \, Q \, H_m$$

La **ligne de charge** descend en pente douce le long des tronçons droits et chute d'un coup à chaque singularité ; la **ligne piézométrique**, $z + p / (\rho g)$, la suit à $v^2 / (2 g)$ en dessous.

![Ligne de charge d'un fluide réel dans une conduite horizontale de diamètre constant : la charge baisse régulièrement le long des tronçons droits, ce sont les pertes de charge régulières, proportionnelles à la longueur ; elle chute d'un coup à chaque coude, vanne ou rétrécissement, ce sont les pertes singulières ; la ligne piézométrique reste parallèle, à v² / (2 g) en dessous](img/rel-ligne.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\nu$ | viscosité cinématique, en m²/s | $1{,}0 \times 10^{-6}$ pour l'eau à 20 °C |
| $Re$ | nombre de Reynolds, sans unité | 10 000 dans un tube de Ø 20 mm à 0,5 m/s |
| $\lambda$ | coefficient de perte de charge régulière | ≈ 0,0309 en tube lisse à $Re = 10^4$ |
| $\varepsilon$ | rugosité de la paroi, en m | 0,05 mm pour un tube d'acier neuf |
| $K$ | coefficient de perte singulière | 0,9 pour un coude à 90° |
| $\Delta h$ | perte de charge, en m de fluide | ≈ 0,197 m sur 10 m de tube |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Bernoulli<br/>fluide parfait (BUT)"] --> R["Fluides réels<br/>pertes de charge (BUT)"]
    P["Puissance<br/>hydraulique (BUT)"] --> R
    L["Logarithme<br/>décimal (Tle)"] --> R
    R --> Q["Quantité de mouvement<br/>pompes et réseau"]
    click B href "bernoulli-fluide-parfait.md"
    click P href "../fil-7-fluides/puissance-hydraulique-verins.md"
    click L href "../../mathematiques/fil-1-linearite/exponentielle-logarithme.md"
```

Le cours de [Bernoulli](bernoulli-fluide-parfait.md) gardait la charge constante ; ce cours retire, tronçon par tronçon, ce que les frottements consomment. Le diagramme de Moody se lit en échelles logarithmiques : chaque graduation multiplie la valeur par 10 (cours de [logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md)). En hydraulique de puissance, la perte de charge se lit directement en bar : c'est la chute de pression entre la pompe et le vérin du cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md).

Le cours suivant du fil 8 complète le bilan : les efforts que le fluide exerce sur un coude ou une paroi frappée par un jet, et le point de fonctionnement d'une pompe sur son réseau.

# Exemple travaillé

**La conduite d'huile qui démarre à froid.** Une conduite hydraulique de Ø 16 mm et de 5 m de long transporte de l'huile ISO VG 46, de masse volumique 870 kg/m³, à 4 m/s. À 40 °C, sa viscosité vaut $46 \times 10^{-6}$ m²/s ; le matin, à 10 °C, elle monte à $400 \times 10^{-6}$ m²/s. On compare la perte de pression dans les deux cas.

**Étape 1, le régime.**

$$Re_{40} = \frac{4 \times 0{,}016}{46 \times 10^{-6}} \approx 1\,391 \qquad Re_{10} = \frac{4 \times 0{,}016}{400 \times 10^{-6}} = 160$$

Les deux écoulements sont laminaires.

**Étape 2, le coefficient de perte de charge.** En laminaire, $\lambda = 64 / Re$. Comme $Re_{40} = 64\,000 / 46$ exactement, $\lambda_{40} = 64 \times 46 / 64\,000 = 0{,}046$ ; et $\lambda_{10} = 64 / 160 = 0{,}40$.

**Étape 3, la perte de pression.** On multiplie la formule de Darcy-Weisbach par $\rho g$ :

$$\Delta p = \lambda \, \frac{L}{D} \, \frac{\rho \, v^2}{2}$$

Application numérique, avec $L / D = 5 / 0{,}016 = 312{,}5$ et $\rho v^2 / 2 = 870 \times 4^2 / 2 = 6\,960$ Pa :

$$\Delta p_{40} = 0{,}046 \times 312{,}5 \times 6\,960 \approx 1{,}00 \times 10^5 \text{ Pa}$$

Soit ≈ 1,00 bar à 40 °C, et $\Delta p_{10} = 0{,}40 \times 312{,}5 \times 6\,960 = 8{,}7 \times 10^5$ Pa, soit 8,7 bar à 10 °C.

**Étape 4, la lecture.** En laminaire, $\lambda v^2 = 64 \nu v / D$ : la perte est proportionnelle à la viscosité. L'huile froide, ≈ 8,7 fois plus visqueuse, perd ≈ 8,7 fois plus de pression.

![Perte de charge dans la conduite d'huile ISO VG 46 de Ø 16 mm et 5 m de long, à 4 m/s : à 40 °C, ν = 46 mm²/s, Re ≈ 1 391, régime laminaire, λ = 0,046 et Δp ≈ 1,00 bar ; à 10 °C, l'huile froide a ν = 400 mm²/s, Re = 160, λ = 0,40 et Δp = 8,7 bar, presque 9 fois plus](img/rel-graphe-ex.svg)

**Sur le graphe.**

- **Les deux barres.** La même conduite perd ≈ 1 bar à chaud et 8,7 bar à froid.
- **Le cadre.** Les deux écoulements restent laminaires : $\lambda = 64 / Re$ s'applique dans les deux cas.
- **Interprétation.** C'est pourquoi on laisse chauffer une centrale hydraulique avant de lui demander toute sa puissance : à froid, une partie de la pression se perd en chaleur dans les tuyaux.

# Pièges classiques

> **Piège classique** : prendre la viscosité dynamique $\mu$, en Pa·s, à la place de la viscosité cinématique $\nu$, en m²/s. On passe de l'une à l'autre par $\nu = \mu / \rho$ ; pour l'huile VG 46, $\mu \approx 0{,}040$ Pa·s et $\nu = 46 \times 10^{-6}$ m²/s. Un catalogue donne souvent $\nu$ en mm²/s, l'ancien centistokes : $46$ mm²/s $= 46 \times 10^{-6}$ m²/s.

> **Piège n°2** : appliquer $\lambda = 64 / Re$ en régime turbulent. Pour l'eau à $Re = 63\,200$, cette formule donne $\lambda \approx 0{,}001$, alors que le diagramme de Moody donne ≈ 0,0233 : la perte de charge serait sous-estimée d'un facteur ≈ 23.

> **Piège n°3** : oublier les pertes singulières sur un circuit court. Sur les 6 m de la conduite d'arrosage, 6 accessoires coûtent ≈ 1,75 m, presque autant que les ≈ 1,92 m de tube droit.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le flexible d'huile hydraulique

**Difficulté : 1/5**

**Énoncé.** Un flexible hydraulique de Ø 10 mm intérieur et de 4 m de long transporte de l'huile à 40 °C ($\nu = 46 \times 10^{-6}$ m²/s, $\rho = 870$ kg/m³) à la vitesse moyenne de 3 m/s.

1. Calculer le nombre de Reynolds. Quel est le régime ?
2. En déduire le coefficient de perte de charge $\lambda$.
3. Calculer la perte de charge en mètres de colonne d'huile, puis en bar.

**Solution**

1. **Régime.** $Re = 3 \times 0{,}01 / (46 \times 10^{-6}) \approx 652$ : sous 2 000, l'écoulement est laminaire.
2. **Coefficient.** En laminaire, $\lambda = 64 / Re \approx 64 / 652{,}2 \approx 0{,}0981$.
3. **Perte.** $v^2 / (2 g) = 9 / 19{,}62 \approx 0{,}459$ m ; $\Delta h = 0{,}0981 \times 400 \times 0{,}459 \approx 18{,}0$ m ; $\Delta p = 870 \times 9{,}81 \times 18{,}0 \approx 1{,}54$ bar.

::: demonstration

**Données.** $D = 0{,}01$ m ; $L = 4$ m ; $v = 3$ m/s ; $\nu = 46 \times 10^{-6}$ m²/s ; $\rho = 870$ kg/m³ ; $g = 9{,}81$ m/s².

**On cherche.** Le régime, le coefficient $\lambda$ et la perte de charge $\Delta h$, puis $\Delta p$.

**Raisonnement.** Démonstration directe : on calcule $Re$, on applique la loi laminaire $\lambda = 64 / Re$, puis la formule de Darcy-Weisbach.

**Étape 1, régime.** $Re = v \, D / \nu = 0{,}03 / (46 \times 10^{-6}) \approx 652$, sous le seuil de 2 000.

**Étape 2, perte de charge.** On remplace $\lambda$ dans la formule de Darcy-Weisbach :

$$\Delta h = \frac{64}{Re} \, \frac{L}{D} \, \frac{v^2}{2 \, g}$$

Ici, $\Delta h \approx 0{,}0981 \times 400 \times 0{,}4587 \approx 18{,}0$ m.

**Étape 3, pression.** $\Delta p = \rho \, g \, \Delta h \approx 870 \times 9{,}81 \times 18{,}0 \approx 153\,700$ Pa.

**Conclusion.** L'huile s'écoule en régime laminaire ($Re \approx 652$) et perd ≈ 18,0 m de charge, soit ≈ 1,54 bar dans les 4 m de flexible.

:::

```python run
GRAVITY = 9.81  # m/s²
OIL_DENSITY = 870  # kg/m³
OIL_VISCOSITY = 46e-6  # m²/s
HOSE_DIAMETER = 0.01  # m
HOSE_LENGTH = 4.0  # m
SPEED = 3.0  # m/s
LAMINAR_LIMIT = 2000
LAMINAR_CONSTANT = 64
PASCALS_PER_BAR = 100_000


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


reynolds = SPEED * HOSE_DIAMETER / OIL_VISCOSITY
regime = "laminaire" if reynolds < LAMINAR_LIMIT else "non laminaire"
friction = LAMINAR_CONSTANT / reynolds
head_loss = friction * HOSE_LENGTH / HOSE_DIAMETER * SPEED**2 / (2 * GRAVITY)
pressure_loss = OIL_DENSITY * GRAVITY * head_loss
print(f"Re = {fr(reynolds, 0)} : {regime} ; λ = {fr(friction, 4)}")
print(f"Δh = {fr(head_loss)} m ; Δp = {fr(pressure_loss / PASCALS_PER_BAR, 2)} bar")
```

![Exercice 1 : perte de pression dans le flexible d'huile de Ø 10 mm et de 4 m, en régime laminaire, en fonction de la vitesse ; Δp = 32 μ L v / D², proportionnelle à la vitesse ; à 3 m/s, Re ≈ 652, λ ≈ 0,0981, Δh ≈ 18,0 m, soit ≈ 1,54 bar](img/rel-flexible.svg)

**Sur le graphe.**

- **La droite bleue.** En laminaire, la perte de pression est proportionnelle à la vitesse.
- **Le point rouge.** À 3 m/s, elle vaut ≈ 1,54 bar.
- **Interprétation.** L'huile visqueuse coûte cher en pression même sur un flexible court : c'est pourquoi on évite les vitesses élevées dans les retours.

## Exercice 2 — Quel régime dans les circuits de l'atelier ?

**Difficulté : 2/5**

Calculer le nombre de Reynolds et donner le régime de chaque écoulement :

1. huile hydraulique à 40 °C, $\nu = 46 \times 10^{-6}$ m²/s, dans un tube de Ø 10 mm à 6 m/s ;
2. la même huile dans un tube de Ø 16 mm à 4 m/s ;
3. air d'aspiration des copeaux, $\nu = 15 \times 10^{-6}$ m²/s, dans une gaine de Ø 100 mm à 5 m/s ;
4. huile soluble de l'arrosage, assimilée à de l'eau, $\nu = 1{,}0 \times 10^{-6}$ m²/s, dans un tube de Ø 25 mm à 2,4576 m/s, soit ≈ 2,46 m/s (la vitesse de l'exercice 6).

**Solution**

1. $Re = 6 \times 0{,}010 / (46 \times 10^{-6}) \approx 1\,304$ : laminaire.

2. $Re = 4 \times 0{,}016 / (46 \times 10^{-6}) \approx 1\,391$ : laminaire.

3. $Re = 5 \times 0{,}1 / (15 \times 10^{-6}) \approx 33\,300$ : turbulent.

4. $Re = 2{,}4576 \times 0{,}025 / 10^{-6} \approx 61\,400$ : turbulent.

::: demonstration

**Données.** Pour chaque écoulement, la vitesse moyenne $v$, le diamètre intérieur $D$ et la viscosité cinématique $\nu$.

**On cherche.** Le nombre de Reynolds de chaque écoulement et son régime.

**Raisonnement.** Démonstration directe : on calcule $Re$ par sa définition, puis on le compare aux seuils 2 000 et 4 000.

:::: calcul Nombre de Reynolds
- [3] Le nombre de Reynolds compare l'inertie à la viscosité ; on le compare ensuite aux seuils 2 000 et 4 000 :

  $$Re = \frac{v \, D}{\nu}$$

- [4] $6 \times 0{,}010 / (46 \times 10^{-6}) \approx 1\,304$ ; $4 \times 0{,}016 / (46 \times 10^{-6}) \approx 1\,391$ ; $5 \times 0{,}1 / (15 \times 10^{-6}) \approx 33\,333$ ; $2{,}4576 \times 0{,}025 / 10^{-6} \approx 61\,440$.
- [1] Les deux écoulements d'huile sont laminaires ; l'air et l'huile soluble sont turbulents.

::::

**Conclusion.** Les deux écoulements d'huile hydraulique sont laminaires, $Re$ ≈ 1 304 et ≈ 1 391 ; l'air, ≈ 33 300, et l'arrosage, ≈ 61 400, sont turbulents.

:::

```python run
LAMINAR_LIMIT = 2000
TURBULENT_LIMIT = 4000

# name, speed v (m/s), diameter D (m), viscosity nu (m²/s)
flows = [
    ("huile Ø 10", 6.0, 0.010, 46e-6),
    ("huile Ø 16", 4.0, 0.016, 46e-6),
    ("air Ø 100", 5.0, 0.100, 15e-6),
    ("eau Ø 25", 2.4576, 0.025, 1.0e-6),
]


def flow_regime(reynolds):
    if reynolds < LAMINAR_LIMIT:
        return "laminaire"
    if reynolds > TURBULENT_LIMIT:
        return "turbulent"
    return "transition"


for name, speed, diameter, nu in flows:
    reynolds = speed * diameter / nu
    print(f"{name} : Re = {reynolds:.0f}, {flow_regime(reynolds)}")
```

![Nombres de Reynolds de quatre écoulements de l'atelier, sur une échelle logarithmique : huile hydraulique dans un tube de Ø 10 mm à 6 m/s, Re ≈ 1 304, et dans un tube de Ø 16 mm à 4 m/s, Re ≈ 1 391 : laminaires ; air dans une gaine de Ø 100 mm à 5 m/s, Re ≈ 33 300, et eau d'arrosage dans un tube de Ø 25 mm à 2,46 m/s, Re ≈ 61 400 : turbulents](img/rel-graphe-ex1.svg)

**Sur le graphe.**

- **La bande verte.** Les deux circuits d'huile restent sous 2 000 : leur écoulement est laminaire.
- **La bande rouge.** L'air et l'eau dépassent largement 4 000.
- **Interprétation.** À vitesse comparable, c'est la viscosité qui décide : l'huile, 46 fois plus visqueuse que l'eau, reste laminaire.

## Exercice 3 — Les pertes de la conduite de refroidissement

**Difficulté : 3/5**

La conduite d'eau de refroidissement de l'exercice du Venturi, en acier neuf, $\varepsilon = 0{,}05$ mm, de Ø 50 mm, mesure 30 m. Elle débite 149 L/min. Elle comporte une entrée à arête vive, $K = 0{,}5$, 3 coudes à 90°, $K = 0{,}9$ chacun, et une vanne ouverte, $K = 2$. On prend $\nu = 1{,}0 \times 10^{-6}$ m²/s.

1. Calculer la vitesse moyenne et le nombre de Reynolds.
2. Lire $\lambda$ sur le diagramme de Moody, puis calculer les pertes régulières.
3. Calculer les pertes singulières, la perte totale en kPa et la puissance perdue.

**Solution**

1. $v = 2{,}483 \times 10^{-3} / (1{,}963 \times 10^{-3}) \approx 1{,}26$ m/s ; $Re = 1{,}2648 \times 0{,}05 / 10^{-6} \approx 63\,200$ : turbulent.

2. $\varepsilon / D = 0{,}05 / 50 = 0{,}001$ ; le diagramme donne $\lambda \approx 0{,}0233$ ; $\Delta h_r = 0{,}0233 \times 600 \times 0{,}0815 \approx 1{,}14$ m.

3. $K = 0{,}5 + 3 \times 0{,}9 + 2 = 5{,}2$ ; $\Delta h_s = 5{,}2 \times 0{,}0815 \approx 0{,}42$ m ; $\Delta h \approx 1{,}56$ m, soit $\Delta p = 9\,810 \times 1{,}56 \approx 15{,}3$ kPa ; $P = \Delta p \times Q \approx 38$ W.

::: demonstration

**Données.** $Q = 149$ L/min ; $D = 0{,}05$ m ; $L = 30$ m ; $\varepsilon = 0{,}05$ mm ; $K = 0{,}5 + 3 \times 0{,}9 + 2$ ; $\nu = 1{,}0 \times 10^{-6}$ m²/s ; $\rho = 1\,000$ kg/m³ ; $g = 9{,}81$ m/s².

**On cherche.** La vitesse moyenne, le régime, les pertes régulières et singulières, la perte de pression et la puissance perdue.

**Raisonnement.** Démonstration directe : on applique la conservation du débit, la définition de $Re$, la formule de Darcy-Weisbach et celle des pertes singulières, puis la définition de la puissance hydraulique.

:::: calcul Vitesse et régime
- [3] La vitesse moyenne est le débit divisé par la section ; le nombre de Reynolds en découle :

  $$v = \frac{4 \, Q}{\pi \, D^2} \qquad Re = \frac{v \, D}{\nu}$$

- [4] $Q = 149 / 60\,000 \approx 2{,}483 \times 10^{-3}$ m³/s ; $S = \pi D^2 / 4 \approx 1{,}963 \times 10^{-3}$ m² ; avec les valeurs non arrondies, $v = Q / S \approx 1{,}2648$ m/s ; $Re = 1{,}2648 \times 0{,}05 / 10^{-6} \approx 63\,200$.
- [1] L'écoulement est turbulent.

::::

:::: calcul Pertes régulières
- [3] En turbulent, $\lambda$ se lit sur le diagramme de Moody avec $Re$ et $\varepsilon / D$ ; Darcy-Weisbach donne la perte :

  $$\Delta h_r = \lambda \, \frac{L}{D} \, \frac{v^2}{2 \, g}$$

- [4] $\varepsilon / D = 0{,}001$, $\lambda \approx 0{,}0233$ ; $v^2 / (2 g) = 1{,}2648^2 / 19{,}62 \approx 0{,}0815$ m ; $\Delta h_r = 0{,}0233 \times (30 / 0{,}05) \times 0{,}0815 \approx 1{,}14$ m.
- [1] Les 30 m de tube droit coûtent ≈ 1,14 m de charge.

::::

:::: calcul Pertes singulières et puissance perdue
- [3] Les coefficients des accessoires s'additionnent ; la perte totale, convertie en pression, multipliée par le débit, donne la puissance perdue :

  $$\Delta h_s = \left(\sum K\right) \frac{v^2}{2 \, g} \qquad \Delta p = \rho \, g \left(\Delta h_r + \Delta h_s\right) \qquad P = \Delta p \, Q$$

- [4] $\sum K = 5{,}2$ ; $\Delta h_s = 5{,}2 \times 0{,}0815 \approx 0{,}42$ m ; $\Delta h_r + \Delta h_s \approx 1{,}14 + 0{,}42 \approx 1{,}56$ m ; $\Delta p = 9\,810 \times 1{,}56 \approx 15\,300$ Pa ; $P = 15\,300 \times 2{,}483 \times 10^{-3} \approx 38$ W.
- [1] La conduite perd ≈ 15,3 kPa et ≈ 38 W.

::::

**Conclusion.** L'eau circule à ≈ 1,26 m/s en régime turbulent ; la conduite perd ≈ 1,14 m en régulier et ≈ 0,42 m en singulier, soit ≈ 1,56 m, ≈ 15,3 kPa et ≈ 38 W transformés en chaleur.

:::

```python run
from math import log10, pi, sqrt

WATER_DENSITY = 1000                              # kg/m³
GRAVITY = 9.81                                    # N/kg
WATER_VISCOSITY = 1.0e-6                          # m²/s
LITRES_PER_MINUTE = 60_000                        # 1 m³/s = 60 000 L/min
PASCALS_PER_KILOPASCAL = 1000
COLEBROOK_ROUGHNESS = 3.7                         # Colebrook constants
COLEBROOK_REYNOLDS = 2.51
LAMBDA_START = 0.02                               # first guess for Colebrook
ITERATIONS = 30

flow = 149 / LITRES_PER_MINUTE                    # m³/s
diameter = 0.05                                   # m
length = 30                                       # m
roughness = 0.05e-3                               # m
loss_coefficients = [0.5, 0.9, 0.9, 0.9, 2.0]     # inlet, 3 elbows, valve


def colebrook(relative_roughness, reynolds):
    friction = LAMBDA_START
    for _ in range(ITERATIONS):
        term = (relative_roughness / COLEBROOK_ROUGHNESS
                + COLEBROOK_REYNOLDS / (reynolds * sqrt(friction)))
        friction = (-2 * log10(term)) ** -2
    return friction


area = pi * diameter**2 / 4
speed = flow / area
reynolds = speed * diameter / WATER_VISCOSITY
friction = colebrook(roughness / diameter, reynolds)
velocity_head = speed**2 / (2 * GRAVITY)
major_loss = friction * length / diameter * velocity_head
minor_loss = sum(loss_coefficients) * velocity_head
pressure_drop = WATER_DENSITY * GRAVITY * (major_loss + minor_loss)
lost_power = pressure_drop * flow
pressure_drop_kpa = pressure_drop / PASCALS_PER_KILOPASCAL
print(f"v = {speed:.2f} m/s, Re = {reynolds:.0f}, lambda = {friction:.4f}")
print(f"régulières = {major_loss:.2f} m, singulières = {minor_loss:.2f} m")
print(f"delta p = {pressure_drop_kpa:.1f} kPa, "
      f"puissance perdue = {lost_power:.0f} W")
```

![Pertes de charge cumulées le long de la conduite d'eau de refroidissement, acier, Ø 50 mm, 30 m, débit 149 L/min : v ≈ 1,26 m/s, Re ≈ 63 200, λ ≈ 0,0233 ; pertes régulières ≈ 1,14 m ; pertes singulières, avec K = 5,2 pour l'entrée, 3 coudes et une vanne, ≈ 0,42 m ; perte totale ≈ 1,56 m, soit ≈ 15,3 kPa et ≈ 38 W](img/rel-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** Les pertes régulières montent avec la distance : ≈ 1,14 m au bout des 30 m.
- **Les marches rouges.** Chaque accessoire ajoute une marche ; la plus haute est celle de la vanne, $K = 2$.
- **Interprétation.** Sur ce long circuit, les pertes régulières dominent : ≈ 73 % du total.

## Exercice 4 — Doubler le débit de l'arrosage

**Difficulté : 3/5**

**Énoncé.** On reprend la conduite d'arrosage de l'exercice 6 : acier, $\varepsilon = 0{,}05$ mm, Ø 25 mm, 6 m de long, $\sum K = 5{,}7$, huile soluble assimilée à de l'eau ($\nu = 1{,}0 \times 10^{-6}$ m²/s). Elle débite aujourd'hui ≈ 72,4 L/min et perd ≈ 3,67 m de charge. On veut ajouter 8 buses, donc doubler le débit, sans changer la conduite.

1. Calculer la nouvelle vitesse et le nouveau nombre de Reynolds.
2. Avec la formule de Colebrook, on trouve $\lambda \approx 0{,}0248$ au lieu de 0,0260. Calculer les nouvelles pertes régulières et singulières.
3. Par combien les pertes sont-elles multipliées ? Comparer avec la règle « pertes proportionnelles au carré du débit ».

**Solution**

1. **Vitesse.** Même section, débit double : $v \approx 2 \times 2{,}457 \approx 4{,}91$ m/s ; $Re \approx 4{,}914 \times 0{,}025 / 10^{-6} \approx 122\,800$ : turbulent.
2. **Pertes.** $v^2 / (2 g) \approx 1{,}231$ m ; $\Delta h_r = 0{,}0248 \times 240 \times 1{,}231 \approx 7{,}33$ m ; $\Delta h_s = 5{,}7 \times 1{,}231 \approx 7{,}01$ m ; total ≈ 14,34 m.
3. **Rapport.** $14{,}34 / 3{,}674 \approx 3{,}90$. La règle du carré donnerait 4 : elle surestime un peu, car $\lambda$ baisse quand $Re$ augmente.

::: demonstration

**Données.** $Q_1 \approx 1{,}206 \times 10^{-3}$ m³/s et $Q_2 = 2 \, Q_1$ ; $D = 0{,}025$ m ; $L = 6$ m ; $\sum K = 5{,}7$ ; $\lambda_1 \approx 0{,}0260$ ; $\lambda_2 \approx 0{,}0248$ ; $g = 9{,}81$ m/s².

**On cherche.** Les pertes de charge au débit doublé et le rapport avec les pertes actuelles.

**Raisonnement.** Démonstration directe : la vitesse double avec le débit ; on applique Darcy-Weisbach et la formule des pertes singulières, puis on compare.

**Étape 1, vitesse.** La section ne change pas, donc $v_2 = 2 \, v_1 \approx 4{,}91$ m/s et $Re_2 = 2 \, Re_1 \approx 122\,800$.

**Étape 2, pertes.** Toutes les pertes s'écrivent avec la hauteur de vitesse :

$$\Delta h = \left(\lambda \, \frac{L}{D} + \sum K\right) \frac{v^2}{2 \, g}$$

Ici, $\Delta h_2 \approx (0{,}0248 \times 240 + 5{,}7) \times 1{,}231 \approx 14{,}34$ m.

**Étape 3, rapport.** On divise les deux pertes ; la hauteur de vitesse est multipliée par 4 :

$$\frac{\Delta h_2}{\Delta h_1} = 4 \times \frac{\lambda_2 \, L / D + \sum K}{\lambda_1 \, L / D + \sum K}$$

Ici, $4 \times 11{,}66 / 11{,}94 \approx 3{,}90$.

**Conclusion.** Au débit doublé, la conduite perd ≈ 14,34 m au lieu de ≈ 3,67 m : ≈ 3,90 fois plus, un peu moins que les 4 fois de la règle du carré.

:::

```python run
from math import log10, pi, sqrt

GRAVITY = 9.81  # m/s²
WATER_VISCOSITY = 1.0e-6  # m²/s
DIAMETER = 0.025  # m
LENGTH = 6.0  # m
ROUGHNESS = 0.05e-3  # m
MINOR_LOSS_SUM = 5.7
LITRES_PER_MINUTE = 60_000  # 1 m³/s = 60 000 L/min
CURRENT_FLOW = 72.36 / LITRES_PER_MINUTE  # m³/s
COLEBROOK_ROUGHNESS = 3.7
COLEBROOK_REYNOLDS = 2.51
LAMBDA_START = 0.02
ITERATIONS = 30


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def colebrook(relative_roughness, reynolds):
    friction = LAMBDA_START
    for _ in range(ITERATIONS):
        term = (relative_roughness / COLEBROOK_ROUGHNESS
                + COLEBROOK_REYNOLDS / (reynolds * sqrt(friction)))
        friction = (-2 * log10(term)) ** -2
    return friction


def head_loss(flow):
    speed = flow / (pi * DIAMETER**2 / 4)
    reynolds = speed * DIAMETER / WATER_VISCOSITY
    friction = colebrook(ROUGHNESS / DIAMETER, reynolds)
    velocity_head = speed**2 / (2 * GRAVITY)
    return speed, reynolds, friction, (friction * LENGTH / DIAMETER + MINOR_LOSS_SUM) * velocity_head


for flow in (CURRENT_FLOW, 2 * CURRENT_FLOW):
    speed, reynolds, friction, loss = head_loss(flow)
    print(f"{fr(LITRES_PER_MINUTE * flow, 1)} L/min : v = {fr(speed)} m/s, Re = {fr(reynolds, 0)}, "
          f"λ = {fr(friction, 4)}, Δh = {fr(loss)} m")
ratio = head_loss(2 * CURRENT_FLOW)[3] / head_loss(CURRENT_FLOW)[3]
print(f"pertes multipliées par {fr(ratio)}")
```

![Exercice 4 : pertes de charge de la conduite d'arrosage de Ø 25 mm en fonction du débit ; ≈ 3,67 m à ≈ 72,4 L/min, ≈ 14,34 m à ≈ 144,7 L/min ; la courbe reste un peu sous la parabole de la règle du carré, car λ baisse de 0,0260 à 0,0248 ; rapport ≈ 3,90 au lieu de 4](img/rel-debit-double.svg)

**Sur le graphe.**

- **La courbe bleue.** Les pertes réelles, calculées avec Colebrook, montent presque comme le carré du débit.
- **La parabole grise en pointillé.** C'est la règle du carré, partie du point actuel.
- **Les deux points.** ≈ 3,67 m aujourd'hui, ≈ 14,34 m au débit doublé.
- **Interprétation.** Doubler le débit dans la même conduite multiplie presque par 4 les pertes : il faut revoir la pompe, ou le diamètre.

## Exercice 5 — Le diamètre de la conduite du poste de lavage

**Difficulté : 4/5**

**Énoncé.** On doit amener 60 L/min d'eau ($\nu = 1{,}0 \times 10^{-6}$ m²/s) à un poste de lavage, par une conduite en acier, $\varepsilon = 0{,}05$ mm, de 40 m, avec des accessoires de $\sum K = 4$. La perte de pression ne doit pas dépasser 0,5 bar. Le magasin a des tubes de Ø 20, 25 et 32 mm intérieurs.

1. Pour chaque diamètre, calculer la vitesse et le nombre de Reynolds.
2. Avec la formule de Colebrook, on trouve $\lambda \approx 0{,}0271$, 0,0265 et 0,0262. Calculer la perte de pression pour chaque diamètre.
3. Choisir le tube. Expliquer pourquoi la perte baisse si vite avec le diamètre.

**Solution**

1. **Vitesses.** $Q = 10^{-3}$ m³/s. Ø 20 : $v \approx 3{,}18$ m/s, $Re \approx 63\,700$. Ø 25 : $v \approx 2{,}04$ m/s, $Re \approx 50\,900$. Ø 32 : $v \approx 1{,}24$ m/s, $Re \approx 39\,800$. Tous turbulents.
2. **Pertes.** Ø 20 : $\Delta h \approx (0{,}0271 \times 2\,000 + 4) \times 0{,}516 \approx 30{,}0$ m, soit ≈ 2,95 bar. Ø 25 : ≈ 9,80 m, soit ≈ 0,96 bar. Ø 32 : ≈ 2,89 m, soit ≈ 0,28 bar.
3. **Choix.** Seul le Ø 32 mm reste sous 0,5 bar. À débit fixé, $v$ varie comme $1 / D^2$, donc $v^2 / (2 g)$ comme $1 / D^4$, et $L / D$ ajoute encore un facteur $1 / D$ : la perte régulière varie à peu près comme $1 / D^5$.

::: demonstration

**Données.** $Q = 60$ L/min $= 10^{-3}$ m³/s ; $L = 40$ m ; $\varepsilon = 0{,}05$ mm ; $\sum K = 4$ ; $\rho \, g = 9\,810$ N/m³ ; limite 0,5 bar.

**On cherche.** La perte de pression pour chaque diamètre, puis le plus petit diamètre qui respecte la limite.

**Raisonnement.** Démonstration directe : pour chaque tube, on calcule la vitesse par la continuité, puis la perte totale par Darcy-Weisbach et les pertes singulières ; on compare à la limite.

**Étape 1, vitesse.** $v = 4 \, Q / (\pi \, D^2)$ : ≈ 3,18, ≈ 2,04 et ≈ 1,24 m/s.

**Étape 2, perte totale.** On regroupe pertes régulières et singulières :

$$\Delta p = \rho \, g \left(\lambda \, \frac{L}{D} + \sum K\right) \frac{v^2}{2 \, g} = \left(\lambda \, \frac{L}{D} + \sum K\right) \frac{\rho \, v^2}{2}$$

Pour Ø 32 mm : $(0{,}0262 \times 1\,250 + 4) \times 1\,000 \times 1{,}2434^2 / 2 \approx 36{,}7 \times 773 \approx 28\,400$ Pa.

**Étape 3, effet du diamètre.** Avec $v = 4 Q / (\pi D^2)$, la perte régulière s'écrit :

$$\Delta p_r = \lambda \, \frac{L}{D} \, \frac{\rho}{2} \left(\frac{4 \, Q}{\pi \, D^2}\right)^2 = \frac{8 \, \lambda \, \rho \, L \, Q^2}{\pi^2 \, D^5}$$

**Conclusion.** Ø 20 mm perd ≈ 2,95 bar et Ø 25 mm ≈ 0,96 bar : trop ; le tube de Ø 32 mm ne perd que ≈ 0,28 bar, on le retient.

:::

```python run
from math import log10, pi, sqrt

GRAVITY = 9.81  # m/s²
WATER_DENSITY = 1000  # kg/m³
WATER_VISCOSITY = 1.0e-6  # m²/s
FLOW = 60 / 60_000  # m³/s
LENGTH = 40.0  # m
ROUGHNESS = 0.05e-3  # m
MINOR_LOSS_SUM = 4.0
DIAMETERS = (0.020, 0.025, 0.032)  # m
MAX_PRESSURE_LOSS = 0.5e5  # Pa
PASCALS_PER_BAR = 100_000
COLEBROOK_ROUGHNESS = 3.7
COLEBROOK_REYNOLDS = 2.51
LAMBDA_START = 0.02
ITERATIONS = 30


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def colebrook(relative_roughness, reynolds):
    friction = LAMBDA_START
    for _ in range(ITERATIONS):
        term = (relative_roughness / COLEBROOK_ROUGHNESS
                + COLEBROOK_REYNOLDS / (reynolds * sqrt(friction)))
        friction = (-2 * log10(term)) ** -2
    return friction


for diameter in DIAMETERS:
    speed = 4 * FLOW / (pi * diameter**2)
    reynolds = speed * diameter / WATER_VISCOSITY
    friction = colebrook(ROUGHNESS / diameter, reynolds)
    head = (friction * LENGTH / diameter + MINOR_LOSS_SUM) * speed**2 / (2 * GRAVITY)
    pressure_loss = WATER_DENSITY * GRAVITY * head
    verdict = "convient" if pressure_loss <= MAX_PRESSURE_LOSS else "trop de pertes"
    print(f"Ø {fr(1000 * diameter, 0)} mm : v = {fr(speed)} m/s, Re = {fr(reynolds, 0)}, λ = {fr(friction, 4)}, "
          f"Δh = {fr(head)} m, Δp = {fr(pressure_loss / PASCALS_PER_BAR)} bar -> {verdict}")
```

![Exercice 5 : perte de pression dans la conduite de 40 m à 60 L/min selon le diamètre intérieur ; ≈ 2,95 bar pour Ø 20 mm, ≈ 0,96 bar pour Ø 25 mm, ≈ 0,28 bar pour Ø 32 mm ; limite de 0,5 bar](img/rel-diametre.svg)

**Sur le graphe.**

- **Les trois barres.** La perte chute très vite quand le diamètre augmente.
- **La ligne rouge.** C'est la limite de 0,5 bar : seule la barre de Ø 32 mm reste dessous.
- **Interprétation.** Passer de Ø 25 à Ø 32 mm, soit 28 % de diamètre en plus, divise la perte par plus de 3 : un tube un peu plus gros économise beaucoup d'énergie.

## Exercice 6 — L'arrosage centralisé, en fluide réel

**Difficulté : 4/5**

On reprend l'arrosage centralisé du cours de [Bernoulli](bernoulli-fluide-parfait.md) : 8 buses de Ø 4 mm, jets à 12 m/s, rampe à 2,5 m au-dessus de la surface du bac, pompe de rendement 0,55. En fluide parfait, on avait trouvé $H_m \approx 9{,}84$ m, ≈ 212 W, et choisi le moteur de 0,25 kW. La conduite réelle, en acier, $\varepsilon = 0{,}05$ mm, de Ø 25 mm, mesure 6 m. Elle comporte une crépine d'aspiration, $K = 0{,}5$, 3 coudes, $K = 0{,}9$ chacun, une vanne, $K = 2$, et l'entrée dans la rampe, $K = 0{,}5$. On prend $\nu = 1{,}0 \times 10^{-6}$ m²/s.

![Le circuit d'arrosage réel : conduite de Ø 25 mm en acier, ε = 0,05 mm, longue de 6 m ; une crépine d'aspiration (K = 0,5), trois coudes (K = 0,9 chacun), une vanne (K = 2) et l'entrée dans la rampe (K = 0,5), soit K = 5,7 ; débit ≈ 72,4 L/min, 8 jets à 12 m/s, rampe à 2,5 m ; pompe de rendement 0,55 ; moteurs 0,25 kW et 0,37 kW](img/rel-montage.svg)

1. Calculer la vitesse dans la conduite et le nombre de Reynolds.
2. Calculer $\lambda$, puis les pertes régulières et singulières.
3. Calculer la nouvelle hauteur manométrique.
4. Calculer la puissance absorbée et choisir le moteur entre 0,25 kW et 0,37 kW.

**Solution**

1. $Q \approx 1{,}206 \times 10^{-3}$ m³/s ; $v = 1{,}206 \times 10^{-3} / (4{,}909 \times 10^{-4}) \approx 2{,}46$ m/s ; $Re \approx 61\,400$ : turbulent.

2. $\varepsilon / D = 0{,}002$ ; $\lambda \approx 0{,}0260$ ; $v^2 / (2 g) \approx 0{,}3078$ m ; $\Delta h_r = 0{,}0260 \times 240 \times 0{,}3078 \approx 1{,}92$ m ; $\Delta h_s = 5{,}7 \times 0{,}3078 \approx 1{,}75$ m.

3. $H_m = 2{,}5 + 7{,}34 + 1{,}92 + 1{,}75 \approx 13{,}52$ m, avec les valeurs non arrondies.

4. $P_h = 9\,810 \times 1{,}206 \times 10^{-3} \times 13{,}52 \approx 160$ W ; $P_{\text{absorbée}} = 160 / 0{,}55 \approx 291$ W : le moteur de 0,25 kW ne suffit plus, on prend 0,37 kW.

::: demonstration

**Données.** $Q \approx 1{,}206 \times 10^{-3}$ m³/s ; $D = 0{,}025$ m ; $L = 6$ m ; $\varepsilon = 0{,}05$ mm ; $\sum K = 0{,}5 + 3 \times 0{,}9 + 2 + 0{,}5 = 5{,}7$ ; $z = 2{,}5$ m ; $v_{\text{jet}} = 12$ m/s ; $\eta = 0{,}55$ ; $\rho = 1\,000$ kg/m³ ; $g = 9{,}81$ m/s² ; altitudes comptées depuis la surface du bac, pressions relatives.

**On cherche.** La vitesse et le régime dans la conduite, les pertes de charge, la hauteur manométrique et le moteur.

**Raisonnement.** Démonstration directe : on applique la conservation du débit, la formule de Colebrook et celle de Darcy-Weisbach, puis Bernoulli généralisé entre la surface du bac et un jet.

:::: calcul Vitesse et régime
- [3] Même débit qu'en fluide parfait ; la vitesse moyenne et le nombre de Reynolds dans la conduite valent :

  $$v = \frac{4 \, Q}{\pi \, D^2} \qquad Re = \frac{v \, D}{\nu}$$

- [4] Les 8 buses de diamètre $d = 0{,}004$ m débitent $Q = 8 \times \pi d^2 / 4 \times v_{\text{jet}}$, et la conduite a pour section $S = \pi D^2 / 4$ ; on simplifie par $\pi / 4$ : $v = Q / S = 8 \, (d / D)^2 \, v_{\text{jet}} = 8 \times (0{,}004 / 0{,}025)^2 \times 12 = 2{,}4576$ m/s ; $Re = 2{,}4576 \times 0{,}025 / 10^{-6} \approx 61\,400$.
- [1] L'écoulement est turbulent.

::::

:::: calcul Pertes de charge
- [3] On résout Colebrook pour $\varepsilon / D = 0{,}002$, puis on applique Darcy-Weisbach et la somme des pertes singulières :

  $$\Delta h_r = \lambda \, \frac{L}{D} \, \frac{v^2}{2 \, g} \qquad \Delta h_s = \left(\sum K\right) \frac{v^2}{2 \, g}$$

- [4] $\lambda \approx 0{,}0260$ ; $v^2 / (2 g) = 2{,}4576^2 / 19{,}62 \approx 0{,}3078$ m ; $\Delta h_r = 0{,}0260 \times (6 / 0{,}025) \times 0{,}3078 \approx 1{,}92$ m ; $\Delta h_s = 5{,}7 \times 0{,}3078 \approx 1{,}75$ m.
- [1] Les frottements coûtent ≈ 3,68 m de charge.

::::

:::: calcul Hauteur manométrique et moteur
- [3] Bernoulli généralisé entre la surface du bac, $H_1 = 0$, et un jet ; puis la puissance absorbée :

  $$H_m = z + \frac{v_{\text{jet}}^2}{2 \, g} + \Delta h_r + \Delta h_s \qquad P_{\text{absorbée}} = \frac{\rho \, g \, Q \, H_m}{\eta}$$

- [4] $v_{\text{jet}}^2 / (2 g) = 12^2 / 19{,}62 \approx 7{,}339$ m ; $H_m = 2{,}5 + 7{,}339 + 1{,}922 + 1{,}755 \approx 13{,}52$ m ; $P_h = 9\,810 \times 1{,}206 \times 10^{-3} \times 13{,}52 \approx 160$ W ; $P_{\text{absorbée}} = 160 / 0{,}55 \approx 291$ W.
- [2] En fluide parfait, $H_m \approx 9{,}84$ m et $P_{\text{absorbée}} \approx 212$ W : les pertes ajoutent ≈ 37 % de puissance.
- [1] Le moteur doit fournir ≈ 291 W : on choisit 0,37 kW.

::::

**Conclusion.** Les pertes de charge portent la hauteur manométrique de ≈ 9,84 m à ≈ 13,52 m ; la pompe absorbe ≈ 291 W, plus que les 0,25 kW choisis en fluide parfait : on installe le moteur de 0,37 kW.

:::

```python run
from math import log10, pi, sqrt

WATER_DENSITY = 1000                              # kg/m³
GRAVITY = 9.81                                    # N/kg
WATER_VISCOSITY = 1.0e-6                          # m²/s
COLEBROOK_ROUGHNESS = 3.7                         # Colebrook constants
COLEBROOK_REYNOLDS = 2.51
LAMBDA_START = 0.02                               # first guess for Colebrook
ITERATIONS = 30
MOTORS = [250, 370]                               # W

nozzle_count = 8
nozzle_diameter = 0.004                           # m
jet_speed = 12                                    # m/s
ramp_height = 2.5                                 # m
diameter = 0.025                                  # m
length = 6                                        # m
roughness = 0.05e-3                               # m
efficiency = 0.55
# strainer, 3 elbows, valve, ramp inlet
loss_coefficients = [0.5, 0.9, 0.9, 0.9, 2.0, 0.5]


def colebrook(relative_roughness, reynolds):
    friction = LAMBDA_START
    for _ in range(ITERATIONS):
        term = (relative_roughness / COLEBROOK_ROUGHNESS
                + COLEBROOK_REYNOLDS / (reynolds * sqrt(friction)))
        friction = (-2 * log10(term)) ** -2
    return friction


nozzle_area = pi * nozzle_diameter**2 / 4
flow = nozzle_count * nozzle_area * jet_speed
area = pi * diameter**2 / 4
speed = flow / area
reynolds = speed * diameter / WATER_VISCOSITY
friction = colebrook(roughness / diameter, reynolds)
velocity_head = speed**2 / (2 * GRAVITY)
major_loss = friction * length / diameter * velocity_head
minor_loss = sum(loss_coefficients) * velocity_head
jet_head = jet_speed**2 / (2 * GRAVITY)
pump_head = ramp_height + jet_head + major_loss + minor_loss
hydraulic_power = WATER_DENSITY * GRAVITY * flow * pump_head
absorbed_power = hydraulic_power / efficiency
big_enough = [motor for motor in MOTORS if motor >= absorbed_power]
motor = f"{min(big_enough)} W" if big_enough else "aucun"
print(f"v = {speed:.2f} m/s, Re = {reynolds:.0f}, lambda = {friction:.4f}")
print(f"régulières = {major_loss:.2f} m, singulières = {minor_loss:.2f} m, "
      f"Hm = {pump_head:.2f} m")
print(f"P absorbée = {absorbed_power:.0f} W, moteur = {motor}")
```

![Hauteur manométrique de la pompe d'arrosage, en fluide parfait puis en fluide réel : altitude 2,5 m et vitesse des jets ≈ 7,34 m dans les deux cas ; le fluide réel ajoute ≈ 1,92 m de pertes régulières et ≈ 1,75 m de pertes singulières ; H_m passe de ≈ 9,84 m à ≈ 13,52 m ; la puissance absorbée passe de ≈ 212 W à ≈ 291 W : le moteur de 0,25 kW ne suffit plus, il faut 0,37 kW](img/rel-graphe-ex3.svg)

**Sur le graphe.**

- **La barre de gauche.** En fluide parfait, la pompe fournit l'altitude et la vitesse des jets : ≈ 9,84 m.
- **La barre de droite.** Le fluide réel ajoute ≈ 1,92 m de pertes régulières et ≈ 1,75 m de pertes singulières : ≈ 13,52 m.
- **Interprétation.** Les pertes ajoutent ≈ 37 % au besoin : un calcul en fluide parfait aurait fait choisir un moteur trop petit.

## Exercice 7 — Le débit réel du canon de lavage (exercice pivot : garder la conduite ou l'agrandir)

**Difficulté : 5/5**

**Énoncé.** Une pompe centrifuge alimente le canon de lavage des bennes à copeaux. Sa courbe, donnée par le fabricant, est $H_p = 22 - 4 \times 10^6 \, Q^2$, avec $H_p$ en mètres et $Q$ en m³/s. La sortie du canon, à l'air libre, est 6 m au-dessus de la surface du bac d'aspiration. La conduite en acier, $\varepsilon = 0{,}05$ mm, mesure 25 m, avec des accessoires de $\sum K = 6$ ; l'énergie cinétique du jet compte comme une perte de plus, $K = 1$. L'eau a une viscosité $\nu = 1{,}0 \times 10^{-6}$ m²/s. Le lavage demande au moins 80 L/min. La conduite actuelle a un Ø intérieur de 25 mm ; on peut la remplacer par du Ø 32 mm.

![Exercice 7 : pompe centrifuge de courbe H_p = 22 − 4 × 10⁶ Q², qui alimente le canon de lavage placé 6 m au-dessus du bac ; conduite en acier de 25 m, ε = 0,05 mm, ΣK = 6 plus la sortie du jet ; Ø 25 mm actuel ou Ø 32 mm ; besoin : 80 L/min au moins](img/rel-canon-lavage.svg)

**Rappel.** [Polynômes du second degré](../../mathematiques/fil-1-linearite/polynomes-second-degre.md) : l'équation $a - b \, Q^2 = c + d \, Q^2$, avec $b + d > 0$ et $a > c$, a une seule racine positive, $Q = \sqrt{(a - c) / (b + d)}$.

**Rappel.** [Dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md) : pour résoudre $f(Q) = 0$ quand $f$ change de signe sur $[a \,; b]$, on coupe l'intervalle en deux et on garde la moitié où le signe change ; chaque étape divise l'incertitude par 2.

1. Écrire la hauteur demandée par le réseau, $H_r(Q)$, en fonction de $\lambda$, $D$ et $Q$.
2. Pour le Ø 25 mm, prendre d'abord $\lambda = 0{,}026$ et résoudre $H_p(Q) = H_r(Q)$ avec le second degré.
3. Le coefficient $\lambda$ dépend de $Q$ par la formule de Colebrook : on résout alors par dichotomie. On trouve ≈ 72,4 L/min pour Ø 25 mm et ≈ 97,3 L/min pour Ø 32 mm. Vérifier ce second résultat à la main, avec $\lambda \approx 0{,}0248$.
4. Conclure.

**Solution**

1. **Réseau.** $H_r = 6 + \left(\lambda L / D + \sum K + 1\right) Q^2 / (2 g S^2)$, avec $S = \pi D^2 / 4$.
2. **Ø 25 mm.** $S \approx 4{,}909 \times 10^{-4}$ m² ; $(0{,}026 \times 1\,000 + 7) / (2 \times 9{,}81 \times S^2) \approx 6{,}98 \times 10^6$ ; $22 - 4 \times 10^6 \, Q^2 = 6 + 6{,}98 \times 10^6 \, Q^2$ donne $Q = \sqrt{16 / 10{,}98 \times 10^6} \approx 1{,}207 \times 10^{-3}$ m³/s, soit ≈ 72,4 L/min.
3. **Ø 32 mm.** $S \approx 8{,}042 \times 10^{-4}$ m² ; $(0{,}0248 \times 781{,}25 + 7) / (2 g S^2) \approx 2{,}08 \times 10^6$ ; $Q = \sqrt{16 / 6{,}08 \times 10^6} \approx 1{,}622 \times 10^{-3}$ m³/s, soit ≈ 97,3 L/min. La pompe fournit alors $22 - 4 \times 10^6 \times 1{,}622^2 \times 10^{-6} \approx 11{,}47$ m.
4. **Conclusion.** Avec le Ø 25 mm, le canon ne reçoit que ≈ 72,4 L/min, moins que les 80 L/min demandés ; avec le Ø 32 mm, il en reçoit ≈ 97,3.

**Décision : remplacer la conduite par du Ø 32 mm ; le point de fonctionnement passe de ≈ 72,4 L/min à ≈ 97,3 L/min, au-dessus des 80 L/min demandés, sans changer de pompe.**

::: demonstration

**Données.** $H_p = 22 - 4 \times 10^6 \, Q^2$ ; $z = 6$ m ; $L = 25$ m ; $\varepsilon = 0{,}05$ mm ; $\sum K + 1 = 7$ ; $\nu = 1{,}0 \times 10^{-6}$ m²/s ; $g = 9{,}81$ m/s² ; $D = 25$ ou 32 mm.

**On cherche.** Le débit au point de fonctionnement pour chaque diamètre.

**Raisonnement.** Démonstration directe : le point de fonctionnement est l'intersection de la courbe de la pompe et de la courbe du réseau ; on la calcule d'abord avec $\lambda$ fixé, par le second degré, puis on la corrige par dichotomie, avec $\lambda$ donné par Colebrook.

**Étape 1, courbe du réseau.** Bernoulli avec pompe, entre la surface du bac et la sortie du jet, avec $v = Q / S$ :

$$H_r(Q) = z + \left(\lambda \, \frac{L}{D} + \sum K + 1\right) \frac{Q^2}{2 \, g \, S^2}$$

**Étape 2, second degré.** On pose $d = (\lambda L / D + \sum K + 1) / (2 g S^2)$. L'égalité $H_p = H_r$ devient $22 - 4 \times 10^6 \, Q^2 = 6 + d \, Q^2$, d'où :

$$Q = \sqrt{\frac{22 - 6}{4 \times 10^6 + d}}$$

Pour Ø 25 mm, $d \approx 6{,}98 \times 10^6$ et $Q \approx 1{,}207 \times 10^{-3}$ m³/s ; pour Ø 32 mm, $d \approx 2{,}08 \times 10^6$ et $Q \approx 1{,}622 \times 10^{-3}$ m³/s.

**Étape 3, dichotomie.** La fonction $f(Q) = H_p(Q) - H_r(Q)$ est positive pour $Q$ petit et négative pour $Q = 3 \times 10^{-3}$ m³/s ; on coupe l'intervalle en deux 60 fois, en recalculant $\lambda$ par Colebrook à chaque essai. Le programme trouve ≈ 72,4 L/min ($\lambda \approx 0{,}0260$) et ≈ 97,3 L/min ($\lambda \approx 0{,}0248$) : les valeurs choisies à l'étape 2 étaient justes.

**Conclusion.** La conduite de Ø 25 mm limite le canon à ≈ 72,4 L/min ; avec du Ø 32 mm, la même pompe donne ≈ 97,3 L/min, ce qui couvre les 80 L/min demandés.

:::

```python run
from math import log10, pi, sqrt

GRAVITY = 9.81  # m/s²
WATER_VISCOSITY = 1.0e-6  # m²/s
PUMP_SHUTOFF_HEAD = 22.0  # m
PUMP_CURVE_COEFFICIENT = 4e6  # m per (m³/s)²
LIFT = 6.0  # m
LENGTH = 25.0  # m
ROUGHNESS = 0.05e-3  # m
MINOR_LOSS_SUM = 6.0
JET_EXIT_LOSS = 1.0
REQUIRED_FLOW = 80  # L/min
LITRES_PER_MINUTE = 60_000  # 1 m³/s = 60 000 L/min
DIAMETERS = (0.025, 0.032)  # m
LOW_FLOW, HIGH_FLOW = 1e-5, 3e-3  # m³/s, bracket for the bisection
BISECTION_STEPS = 60
COLEBROOK_ROUGHNESS = 3.7
COLEBROOK_REYNOLDS = 2.51
LAMBDA_START = 0.02
ITERATIONS = 30


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def colebrook(relative_roughness, reynolds):
    friction = LAMBDA_START
    for _ in range(ITERATIONS):
        term = (relative_roughness / COLEBROOK_ROUGHNESS
                + COLEBROOK_REYNOLDS / (reynolds * sqrt(friction)))
        friction = (-2 * log10(term)) ** -2
    return friction


def friction_factor(flow, diameter):
    speed = flow / (pi * diameter**2 / 4)
    return colebrook(ROUGHNESS / diameter, speed * diameter / WATER_VISCOSITY)


def head_gap(flow, diameter):
    """Pump head minus network head: zero at the operating point."""
    area = pi * diameter**2 / 4
    coefficient = friction_factor(flow, diameter) * LENGTH / diameter + MINOR_LOSS_SUM + JET_EXIT_LOSS
    network = LIFT + coefficient * flow**2 / (2 * GRAVITY * area**2)
    pump = PUMP_SHUTOFF_HEAD - PUMP_CURVE_COEFFICIENT * flow**2
    return pump - network


def operating_flow(diameter):
    low, high = LOW_FLOW, HIGH_FLOW
    for _ in range(BISECTION_STEPS):
        middle = (low + high) / 2
        if head_gap(middle, diameter) > 0:
            low = middle
        else:
            high = middle
    return (low + high) / 2


for diameter in DIAMETERS:
    flow = operating_flow(diameter)
    litres = LITRES_PER_MINUTE * flow
    head = PUMP_SHUTOFF_HEAD - PUMP_CURVE_COEFFICIENT * flow**2
    verdict = "suffit" if litres >= REQUIRED_FLOW else "insuffisant"
    print(f"Ø {fr(1000 * diameter, 0)} mm : Q = {fr(litres)} L/min, H = {fr(head, 2)} m, "
          f"λ = {fr(friction_factor(flow, diameter), 4)} -> {verdict}")
```

![Exercice 7 : courbe de la pompe H_p = 22 − 4 × 10⁶ Q² et courbes du réseau pour les conduites de Ø 25 mm et Ø 32 mm ; points de fonctionnement ≈ 72,4 L/min sous ≈ 16,17 m et ≈ 97,3 L/min sous ≈ 11,47 m ; besoin de 80 L/min](img/rel-point-fonctionnement.svg)

**Sur le graphe.**

- **La courbe rouge.** C'est la pompe : plus elle débite, moins elle donne de hauteur.
- **Les deux courbes du réseau.** Elles partent de 6 m, la hauteur à monter, et montent avec le carré du débit ; celle du Ø 32 mm monte bien moins vite.
- **La droite verticale verte.** C'est le besoin de 80 L/min : le point du Ø 25 mm est à gauche, celui du Ø 32 mm à droite.
- **Interprétation.** Le débit ne se choisit pas : il se lit au croisement de la pompe et du réseau. Pour l'augmenter, on peut changer la pompe ou, souvent moins cher, abaisser la courbe du réseau.

# Ce qu'il faut retenir

- Le nombre de Reynolds donne le régime d'écoulement.
  - $\boldsymbol{Re = \dfrac{v \, D}{\nu}}$
- Le long d'un tronçon droit, la charge baisse.
  - $\boldsymbol{\Delta h_r = \lambda \, \dfrac{L}{D} \, \dfrac{v^2}{2 \, g}}$
- En laminaire, λ se calcule ; en turbulent, il se lit sur le diagramme de Moody.
  - $\boldsymbol{\lambda = \dfrac{64}{Re}}$
- Chaque accessoire coûte une fraction de la hauteur de vitesse.
  - $\boldsymbol{\Delta h_s = K \, \dfrac{v^2}{2 \, g}}$
- La pompe fournit la hauteur, la vitesse et toutes les pertes.
  - $\boldsymbol{H_1 + H_m = H_2 + \Delta h_r + \Delta h_s}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Perte en laminaire | $\lambda = 64 / Re$, puis Darcy-Weisbach | Exercice 1 |
| Connaître le régime | $Re = v D / \nu$, seuils 2 000 et 4 000 | Exercice 2 |
| Perte le long d'un tube | Darcy-Weisbach, $\lambda$ par $64 / Re$ ou Moody | Exercice 3 |
| Perte d'un accessoire | $\Delta h_s = K v^2 / (2 g)$ | Exercice 3 |
| Effet du débit | pertes presque proportionnelles à $Q^2$ en turbulent | Exercice 4 |
| Choisir un diamètre | $\Delta p_r \propto \lambda L Q^2 / D^5$ | Exercice 5 |
| Effet de la température | en laminaire, $\Delta p$ proportionnelle à $\nu$ | Exemple travaillé |
| Choisir une pompe réelle | $H_m$ avec pertes, puis $P = \rho g Q H_m / \eta$ | Exercice 6 |
| Trouver le point de fonctionnement | $H_p(Q) = H_r(Q)$, second degré puis dichotomie | Exercice 7 |

# Ressources et liens

- [Vidéos : nombre de Reynolds, laminaire et turbulent (YouTube)](https://www.youtube.com/results?search_query=nombre+de+Reynolds+%C3%A9coulement+laminaire+turbulent)
- [Vidéos : pertes de charge régulières et singulières (YouTube)](https://www.youtube.com/results?search_query=pertes+de+charge+r%C3%A9guli%C3%A8res+singuli%C3%A8res+Darcy)
- [Vidéos : lire le diagramme de Moody (YouTube)](https://www.youtube.com/results?search_query=diagramme+de+Moody+lecture+coefficient+perte+de+charge)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
