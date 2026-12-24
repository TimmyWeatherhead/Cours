---
id: Timmy-PHY-MFL-PCHA-001
titre: Écoulement d'un fluide réel : nombre de Reynolds et pertes de charge
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, mécanique des fluides, fluide réel, viscosité, nombre de Reynolds, pertes de charge, diagramme de Moody, pompe]
metiers: [Conception mécanique et calcul, Maintenance]
ordre: 3
resume: Un fluide réel frotte sur les parois et sur lui-même ; le nombre de Reynolds, Re = v D / ν, dit si l'écoulement est laminaire, Re < 2 000, ou turbulent, Re > 4 000. Le long d'une conduite, la charge baisse : pertes régulières Δh = λ (L / D) v² / (2 g), avec λ = 64 / Re en laminaire et λ lu sur le diagramme de Moody en turbulent ; pertes singulières Δh = K v² / (2 g) aux coudes, vannes et entrées. La pompe doit fournir la hauteur géométrique, la vitesse et toutes les pertes.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [Bernoulli pour un fluide parfait](bernoulli-fluide-parfait.md) (BUT), [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) (BUT) · outil mathématique : [logarithme décimal](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) · **Sert à** : le choix d'une pompe sur un réseau réel, [les efforts sur les coudes et les jets](quantite-mouvement-pompes-reseau.md) (BAC+3)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R5.05 « Ingénierie de construction mécanique » (« Notions élémentaires d'hydraulique industrielle »), vue en 3e année ; les pertes de charge n'y sont pas nommées, ce cours les présente en plus

**À la fin de ce cours, vous saurez :**

- dire si un écoulement est laminaire ou turbulent (exercices 1 et 2) ;
- calculer les pertes régulières et singulières d'une conduite (exercices 1 et 3) ;
- prévoir l'effet du débit et du diamètre sur les pertes (exercices 4 et 5) ;
- choisir le moteur d'une pompe réelle (exercice 6) ;
- trouver le débit réel d'une pompe sur sa conduite (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Le matin, la presse hydraulique est lente. Une heure plus tard, l'huile a chauffé et tout va mieux. La pompe n'a pas changé : c'est l'huile froide qui frotte davantage dans les tuyaux.

**Place dans les programmes.** La Terminale étudie un fluide sans frottement. En série STI2D, les pertes de charge sont citées parmi les pertes d'énergie à limiter. Ce cours les calcule pour les conduites de l'atelier.

**Le fluide de ce cours est réel.** Il a une viscosité et il frotte, contrairement à celui du cours de [Bernoulli](bernoulli-fluide-parfait.md).

## Un fluide réel frotte

<!-- zone-niveau viscosite : Terminale → BAC+2 -->
::: niveau Terminale
La relation de Bernoulli de Terminale décrit un fluide qui ne frotte pas. Un fluide réel, lui, frotte : ses couches glissent les unes sur les autres, comme les cartes d'un paquet que l'on pousse du plat de la main. La couche qui touche la paroi y reste collée : sa vitesse y est nulle.

Cette résistance au glissement s'appelle la **viscosité**. On la chiffre par la **viscosité cinématique** $\nu$ (la lettre grecque « nu »), en m²/s.

L'eau à 20 °C a $\nu = 1{,}0 \times 10^{-6}$ m²/s. Une huile hydraulique ISO VG (classe de viscosité) 46 à 40 °C a $\nu = 46 \times 10^{-6}$ m²/s, 46 fois plus. À 5 °C, la même huile monte à environ $400 \times 10^{-6}$ m²/s.
:::

::: niveau BAC+1
Un fluide réel a une **viscosité** : ses couches frottent les unes sur les autres, et celle qui touche la paroi y reste collée, avec une vitesse nulle. Le cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) en montre un effet : une huile trop chaude devient trop fluide.

On mesure ce frottement par la **viscosité cinématique** $\nu$, en m²/s : $1{,}0 \times 10^{-6}$ pour l'eau à 20 °C, $46 \times 10^{-6}$ pour une huile ISO VG 46 à 40 °C. La même huile à 5 °C atteint environ $400 \times 10^{-6}$ m²/s.
:::

::: niveau BAC+2
Un fluide réel a une **viscosité** : ses couches glissent les unes sur les autres en frottant, et la couche au contact de la paroi y reste collée. Sa vitesse y est nulle.

On mesure ce frottement interne par la **viscosité cinématique** $\nu$, en m²/s. L'eau à 20 °C a $\nu = 1{,}0 \times 10^{-6}$ m²/s. Une huile hydraulique ISO VG 46 à 40 °C a $\nu = 46 \times 10^{-6}$ m²/s. Une huile froide est bien plus visqueuse : environ $400 \times 10^{-6}$ m²/s à 5 °C.
:::

<!-- zone-niveau vitesse-moyenne : Terminale → BAC+2 -->
::: niveau Terminale
En Terminale, on prend une seule vitesse pour toute la section, $Q = S \times v$. Pour un fluide réel, la vitesse change d'un point à l'autre : nulle contre la paroi, maximale au centre.

On garde la relation en précisant son sens : $v = Q / S$ est la **vitesse moyenne** sur la section. En régime laminaire, la vitesse au centre vaut le double de cette moyenne.
:::

::: niveau BAC+1
La vitesse d'un fluide réel varie dans la section : nulle à la paroi, maximale au centre. Les formules utilisent la **vitesse moyenne** $v = Q / S$ du cours de [débit et continuité](../fil-7-fluides/debit-continuite.md). En régime laminaire, la vitesse sur l'axe vaut deux fois la vitesse moyenne.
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

En 1883, Osborne Reynolds injecte un filet de colorant dans une conduite d'eau.

- **Régime laminaire.** À faible vitesse, le filet reste droit : les couches glissent sans se mélanger.
- **Transition.** Quand la vitesse augmente, le filet ondule.
- **Régime turbulent.** À grande vitesse, le filet se brise en tourbillons et colore toute la conduite.

<!-- zone-niveau nombre-reynolds : Terminale → BAC+2 -->
::: niveau Terminale
Le régime dépend d'un seul nombre, le **nombre de Reynolds** : $Re = v \, D / \nu$. On multiplie la vitesse moyenne par le diamètre intérieur, puis on divise par la viscosité cinématique. Les unités se simplifient : ce nombre n'a pas d'unité.

Il compare l'inertie du fluide, sa tendance à poursuivre son mouvement, à sa viscosité, qui calme l'écoulement.

L'eau à 0,5 m/s dans un tube de Ø 20 mm donne $Re = 0{,}5 \times 0{,}02 / (1{,}0 \times 10^{-6}) = 10\,000$ : l'écoulement est turbulent. L'huile à 40 °C, à 4 m/s dans un tube de Ø 16 mm, donne $Re \approx 1\,391$ : il est laminaire.
:::

::: niveau BAC+1
Le régime dépend d'un seul nombre sans unité, le **nombre de Reynolds**, $Re = v \, D / \nu$. Il compare l'inertie du fluide, qui pousse au désordre, à sa viscosité, qui calme l'écoulement.

Au-dessous de 2 000, l'écoulement est laminaire ; au-dessus de 4 000, il est turbulent. L'eau des conduites d'atelier est presque toujours turbulente, l'huile souvent laminaire.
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
Sans frottement, la **charge** $H = z + p / (\rho g) + v^2 / (2 g)$ reste la même d'un bout à l'autre de la conduite. En Première, on a vu qu'un frottement fait diminuer l'énergie mécanique : l'énergie perdue chauffe les objets.

Un fluide réel subit le même sort. La baisse de sa charge, notée $\Delta h$ et comptée en mètres de fluide, est la **perte de charge**. Elle a deux origines :

- les **pertes régulières**, le long des tronçons droits, proportionnelles à la longueur ;
- les **pertes singulières**, concentrées en un point : entrée, coude, vanne, rétrécissement, sortie.
:::

::: niveau BAC+1
Sans frottement, la **charge** reste la même d'un bout à l'autre. Un fluide réel en perd une partie en chaleur : c'est la **perte de charge** $\Delta h$, en mètres de fluide. Multipliée par $\rho \, g$, elle donne la chute de pression du cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md). Elle a deux origines :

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

$$Re = \frac{v \, D}{\nu}$$

- $v$ est la vitesse moyenne, en m/s ;
- $D$ est le diamètre intérieur, en m ;
- $\nu$ est la viscosité cinématique, en m²/s.

On compare $Re$ à deux seuils mesurés : sous 2 000, l'écoulement est **laminaire** ; au-dessus de 4 000, il est **turbulent**. Les auteurs ne donnent pas tous les mêmes valeurs, car la transition est progressive.

Par exemple, de l'eau à 1 m/s dans un tube de Ø 10 mm donne $Re = 1 \times 0{,}01 / 10^{-6} = 10\,000$.

**Ce que cela représente.**

- **Données.** De l'eau à 20 °C, $\nu = 1{,}0 \times 10^{-6}$ m²/s, circule à 0,5 m/s dans un tube de Ø 20 mm.
- **Méthode.** On applique $Re = v \, D / \nu$, avec toutes les grandeurs en unités du Système international (SI).
- **Résultat.** $Re = 0{,}5 \times 0{,}02 / 10^{-6} = 10\,000$ : l'écoulement est turbulent.
- **Interprétation.** L'eau, peu visqueuse, est presque toujours turbulente dans les conduites d'atelier. L'huile hydraulique, 46 fois plus visqueuse à 40 °C, est souvent laminaire.

::: demonstration Ce que compare le nombre de Reynolds

**Données.** Un fluide de masse volumique $\rho$ et de viscosité dynamique $\mu$ circule à la vitesse $v$ dans un tube de diamètre $D$. La viscosité cinématique vaut $\nu = \mu / \rho$.

**On cherche.** Le rapport entre l'effet de l'inertie et l'effet de la viscosité.

**Raisonnement.** Démonstration directe : on compare deux pressions, l'une due à l'inertie, l'autre au frottement.

**Étape 1, l'inertie.** La pression liée au mouvement est de l'ordre de $\rho \, v^2$.

**Étape 2, la viscosité.** Le frottement entre deux couches est de l'ordre de $\mu \, v / D$, car la vitesse varie de $v$ sur une distance de l'ordre de $D$.

**Étape 3, le rapport.** On divise, puis on simplifie par $v$ :

$$\frac{\rho \, v^2}{\mu \, v / D} = \frac{\rho \, v \, D}{\mu} = \frac{v \, D}{\nu}$$

**Conclusion.** Ce rapport est le nombre de Reynolds, sans unité. S'il est grand, l'inertie l'emporte et l'écoulement devient turbulent.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne, « Bilan d'énergie », pour la définition du nombre de Reynolds](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf)

:::

## Les pertes de charge régulières

La formule de **Darcy-Weisbach** donne la perte le long d'un tronçon droit :

$$\Delta h_r = \lambda \, \frac{L}{D} \, \frac{v^2}{2 \, g} \qquad \Delta p_r = \rho \, g \, \Delta h_r$$

- $L$ et $D$ sont la longueur et le diamètre intérieur du tronçon, en m ;
- $\lambda$ est le **coefficient de perte de charge**, sans unité ;
- $\Delta h_r$ est en mètres de fluide, $\Delta p_r$ en pascals.

Le coefficient $\lambda$ dépend du régime. En laminaire, il se calcule :

$$\lambda = \frac{64}{Re}$$

Cette relation est admise ici. Elle se démontre dans le cours de [Navier-Stokes](navier-stokes-poiseuille-couche-limite.md) (BAC+4), avec l'écoulement de Poiseuille.

En turbulent, $\lambda$ suit la formule de **Colebrook**, ajustée sur des mesures :

$$\frac{1}{\sqrt{\lambda}} = -2 \log_{10}\left(\frac{\varepsilon / D}{3{,}7} + \frac{2{,}51}{Re \, \sqrt{\lambda}}\right)$$

- $\varepsilon$ est la hauteur moyenne des aspérités de la paroi : environ 0,0015 mm pour un tube étiré, 0,05 mm pour un tube d'acier neuf ;
- $\varepsilon / D$ est la **rugosité relative**, sans unité.

Comme $\lambda$ figure des deux côtés, on procède par essais successifs. À la main, on lit $\lambda$ sur le **diagramme de Moody**.

Par exemple, pour $Re = 1\,000$, $\lambda = 64 / 1\,000 = 0{,}064$.

**Ce que cela représente.**

- **Données.** L'eau de l'exemple précédent, $Re = 10\,000$, parcourt 10 m de tube lisse de Ø 20 mm à 0,5 m/s.
- **Méthode.** On lit $\lambda$ sur la courbe « lisse », puis on applique $\Delta h_r = \lambda \, (L / D) \, v^2 / (2 g)$.
- **Résultat.** $\lambda \approx 0{,}0309$ et $\Delta h_r = 0{,}0309 \times 500 \times 0{,}25 / 19{,}62 \approx 0{,}197$ m, soit 1,93 kPa.
- **Interprétation.** Dans ce tube lisse, doubler le débit multiplie la perte par 3,4 environ, car $\lambda$ baisse. Dans un tube très rugueux, ce serait par 4.

![Diagramme de Moody : coefficient de perte de charge λ en fonction du nombre de Reynolds, en échelles logarithmiques ; en laminaire, λ = 64 / Re ; en turbulent, λ dépend de Re et de la rugosité relative ε / D : pour un tube lisse, ≈ 0,0309 à Re = 10⁴ et ≈ 0,0116 à 10⁶ ; pour ε / D = 0,001, ≈ 0,0233 à Re ≈ 63 200 ; pour ε / D = 0,01, λ tend vers ≈ 0,038](img/rel-moody.svg)

::: demonstration La formule de Darcy-Weisbach

**Données.** Un tronçon horizontal a la longueur $L$ et le diamètre $D$ constant. La paroi freine le fluide avec une force $\tau$ par mètre carré, appelée contrainte de paroi. Par définition de $\lambda$, on pose $\tau = \lambda \, \rho \, v^2 / 8$.

**On cherche.** La perte de charge $\Delta h_r$ entre l'entrée et la sortie.

**Raisonnement.** Démonstration directe : on écrit l'équilibre des forces sur le fluide du tronçon, dont la vitesse ne change pas.

**Étape 1, les deux forces.** La différence de pression $\Delta p_r$ pousse le fluide sur la section $\pi D^2 / 4$. Le frottement agit sur la surface latérale $\pi D L$ :

$$\Delta p_r \, \frac{\pi \, D^2}{4} = \tau \, \pi \, D \, L$$

**Étape 2, la perte de pression.** On isole $\Delta p_r$, puis on remplace $\tau$ :

$$\Delta p_r = \frac{4 \, L}{D} \, \tau = \frac{4 \, L}{D} \times \frac{\lambda \, \rho \, v^2}{8} = \lambda \, \frac{L}{D} \, \frac{\rho \, v^2}{2}$$

**Étape 3, la perte de charge.** L'altitude et la vitesse ne changent pas : seule la pression baisse. On divise par $\rho \, g$ :

$$\Delta h_r = \frac{\Delta p_r}{\rho \, g} = \lambda \, \frac{L}{D} \, \frac{v^2}{2 \, g}$$

**Conclusion.** La perte de charge est en mètres de fluide. Le coefficient $\lambda$ contient tout ce que la formule ne dit pas du frottement : le régime et la rugosité.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne, « Bilan d'énergie » et « Coefficient de frottement f »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf)

:::

## Les pertes de charge singulières

Chaque accident de la conduite fait perdre une fraction de la hauteur de vitesse :

$$\Delta h_s = K \, \frac{v^2}{2 \, g}$$

- $K$ est le coefficient de l'accessoire, sans unité ;
- $v$ est la vitesse moyenne dans la conduite, en m/s ;
- $\Delta h_s$ est en mètres de fluide.

Les valeurs de $K$ viennent des tables des fabricants. Ce cours prend 0,5 pour une entrée à arête vive, 0,9 pour un coude à 90° et 2 pour une vanne ouverte. Une sortie dans un réservoir a $K = 1$ : toute l'énergie cinétique est perdue.

Par exemple, une vanne ouverte traversée à 1 m/s fait perdre $2 \times 1 / 19{,}62 \approx 0{,}10$ m.

**Ce que cela représente.**

- **Données.** Un coude à 90°, $K = 0{,}9$, sur une conduite où l'eau circule à 2 m/s.
- **Méthode.** On calcule la hauteur de vitesse $v^2 / (2 g)$, puis $\Delta h_s = K \, v^2 / (2 g)$.
- **Résultat.** $\Delta h_s = 0{,}9 \times 2^2 / 19{,}62 \approx 0{,}183$ m.
- **Interprétation.** Avec $\lambda = 0{,}03$, ce coude coûte autant que 30 diamètres de tube droit. Sur un circuit court et tortueux, les pertes singulières dominent.

![Pertes de charge singulières : chacune vaut K v² / (2 g), avec un coefficient K tiré des tables ; entrée de conduite à arête vive K = 0,5 ; coude à 90° K = 0,9 ; vanne ouverte K = 2 ; sortie dans un réservoir K = 1, car toute l'énergie cinétique est perdue](img/rel-singulieres.svg)

::: demonstration Pourquoi une sortie dans un réservoir a K = 1

**Données.** Une conduite de section constante débouche à la vitesse $v$ dans un grand réservoir. Le régime est turbulent : on prend la même vitesse $v$ dans toute la section. À la sortie, la pression du jet est celle du liquide voisin, à la même altitude.

**On cherche.** La perte de charge entre la sortie du tube et le réservoir.

**Raisonnement.** Démonstration directe : on compare les charges aux deux points.

**Étape 1, les deux charges.** Les altitudes et les pressions sont égales. Dans le réservoir, le liquide est au repos :

$$H_1 = z + \frac{p}{\rho \, g} + \frac{v^2}{2 \, g} \qquad H_2 = z + \frac{p}{\rho \, g}$$

**Étape 2, la différence.** On soustrait :

$$\Delta h_s = H_1 - H_2 = \frac{v^2}{2 \, g}$$

**Conclusion.** On lit $K = 1$ : la perte, en mètres, est toute la hauteur de vitesse. Les autres valeurs de $K$ sont mesurées.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne, « Pertes de charge singulières » et « Élargissement et rétrécissement »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf)

:::

## Bernoulli généralisé

Entre deux points 1 et 2, avec une pompe de hauteur manométrique $H_m$ entre les deux, le bilan de charge devient :

$$H_1 + H_m = H_2 + \Delta h_r + \Delta h_s \qquad P_h = \rho \, g \, Q \, H_m$$

- $H_1$ et $H_2$ sont les charges aux deux points, en m ;
- $\Delta h_r$ et $\Delta h_s$ sont les pertes entre les deux points, en m ;
- $P_h$ est la puissance donnée au fluide, en W.

Par exemple, pour monter de l'eau de 5 m avec 2 m de pertes, la pompe doit fournir $5 + 2 = 7$ m.

La **ligne de charge** descend en pente le long des tronçons droits et chute d'un coup à chaque accident. La **ligne piézométrique**, $z + p / (\rho g)$, la suit à $v^2 / (2 g)$ en dessous.

**Ce que cela représente.**

- **Données.** Une pompe monte 1 L/s d'eau d'un bac vers un autre, 5 m plus haut, avec 2 m de pertes en tout.
- **Méthode.** Aux deux surfaces, $H = z$. Donc $H_m = z_2 - z_1 + \Delta h$, puis $P_h = \rho \, g \, Q \, H_m$.
- **Résultat.** $H_m = 7$ m et $P_h = 9\,810 \times 0{,}001 \times 7 \approx 69$ W.
- **Interprétation.** Deux septièmes de l'énergie, soit 29 %, ne servent qu'à vaincre les frottements.

![Ligne de charge d'un fluide réel dans une conduite horizontale de diamètre constant : la charge baisse régulièrement le long des tronçons droits, ce sont les pertes de charge régulières, proportionnelles à la longueur ; elle chute d'un coup à chaque coude, vanne ou rétrécissement, ce sont les pertes singulières ; la ligne piézométrique reste parallèle, à v² / (2 g) en dessous](img/rel-ligne.svg)

::: demonstration Le bilan de charge d'une conduite réelle

**Données.** Une conduite relie les points 1 et 2 en régime permanent. Elle contient une pompe et des accessoires. La charge est l'énergie d'un volume de fluide, divisée par son poids.

**On cherche.** La relation entre les charges $H_1$ et $H_2$.

**Raisonnement.** Démonstration directe : on suit l'énergie d'un volume $V$ de fluide entre les deux points.

**Étape 1, les échanges.** Ce volume a l'énergie $\rho \, g \, V \, H_1$ au départ. Il reçoit $\rho \, g \, V \, H_m$ de la pompe et perd $\rho \, g \, V \, (\Delta h_r + \Delta h_s)$ en chaleur.

**Étape 2, le bilan.** Ce qui reste est l'énergie au point 2 :

$$\rho \, g \, V \, H_1 + \rho \, g \, V \, H_m - \rho \, g \, V \, (\Delta h_r + \Delta h_s) = \rho \, g \, V \, H_2$$

**Étape 3, la relation.** On divise par $\rho \, g \, V$, puis on fait passer les pertes à droite.

**Conclusion.** On obtient $H_1 + H_m = H_2 + \Delta h_r + \Delta h_s$, chaque terme en mètres.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne, « Exemple traité : vidange d'un réservoir » (théorème de Bernoulli généralisé) et « Pompe »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\nu$ | viscosité cinématique, en m²/s | $1{,}0 \times 10^{-6}$ pour l'eau à 20 °C |
| $Re$ | nombre de Reynolds, sans unité | 10 000 dans un tube de Ø 20 mm à 0,5 m/s |
| $\lambda$ | coefficient de perte de charge régulière, sans unité | 0,0309 en tube lisse à $Re = 10^4$ |
| $\varepsilon$ | rugosité de la paroi, en m | 0,05 mm pour un tube d'acier neuf |
| $K$ | coefficient de perte singulière, sans unité | 0,9 pour un coude à 90° |
| $\Delta h$ | perte de charge, en m de fluide | 0,197 m sur 10 m de tube |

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

Le cours de [Bernoulli](bernoulli-fluide-parfait.md) gardait la charge constante ; ce cours retire, tronçon par tronçon, ce que les frottements consomment. Le diagramme de Moody se lit en échelles logarithmiques : chaque graduation multiplie la valeur par 10 (cours de [logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md)).

En hydraulique de puissance, la perte de charge se lit en bar : c'est la chute de pression entre la pompe et le vérin (cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md)).

Le cours suivant calcule l'effort du fluide sur un coude ou sur une paroi frappée par un jet. Il étudie aussi le point de fonctionnement d'une pompe sur son réseau.

# Exemple travaillé

**La conduite d'huile qui démarre à froid.** Une conduite hydraulique de Ø 16 mm et de 5 m de long transporte de l'huile ISO VG 46, de masse volumique 870 kg/m³, à 4 m/s.

À 40 °C, sa viscosité vaut $46 \times 10^{-6}$ m²/s ; le matin, à 5 °C, elle monte à $400 \times 10^{-6}$ m²/s. On compare la perte de pression dans les deux cas.

**Étape 1, le régime.**

$$Re_{40} = \frac{4 \times 0{,}016}{46 \times 10^{-6}} \approx 1\,391 \qquad Re_{5} = \frac{4 \times 0{,}016}{400 \times 10^{-6}} = 160$$

Les deux écoulements sont laminaires.

**Étape 2, le coefficient de perte de charge.** En laminaire, $\lambda = 64 / Re$. Comme $Re_{40} = 64\,000 / 46$ exactement, $\lambda_{40} = 64 \times 46 / 64\,000 = 0{,}046$ ; et $\lambda_{5} = 64 / 160 = 0{,}40$.

**Étape 3, la perte de pression.** On multiplie la formule de Darcy-Weisbach par $\rho g$ :

$$\Delta p = \lambda \, \frac{L}{D} \, \frac{\rho \, v^2}{2}$$

Application numérique, avec $L / D = 5 / 0{,}016 = 312{,}5$ et $\rho v^2 / 2 = 870 \times 4^2 / 2 = 6\,960$ Pa :

$$\Delta p_{40} = 0{,}046 \times 312{,}5 \times 6\,960 \approx 1{,}00 \times 10^5 \text{ Pa}$$

Soit ≈ 1,00 bar à 40 °C, et $\Delta p_{5} = 0{,}40 \times 312{,}5 \times 6\,960 = 8{,}7 \times 10^5$ Pa, soit 8,7 bar à 5 °C.

**Étape 4, contrôler.** En laminaire, $\lambda v^2 = 64 \nu v / D$ : la perte est proportionnelle à la viscosité. L'huile froide est $400 / 46 \approx 8{,}7$ fois plus visqueuse, et $8{,}7 / 1{,}00 = 8{,}7$ : les deux résultats s'accordent.

![Perte de charge dans la conduite d'huile ISO VG 46 de Ø 16 mm et 5 m de long, à 4 m/s : à 40 °C, ν = 46 mm²/s, Re ≈ 1 391, régime laminaire, λ = 0,046 et Δp ≈ 1,00 bar ; à 5 °C, l'huile froide a ν = 400 mm²/s, Re = 160, λ = 0,40 et Δp = 8,7 bar, presque 9 fois plus](img/rel-graphe-ex.svg)

**Sur le graphe.**

- **Les deux barres.** La même conduite perd ≈ 1 bar à chaud et 8,7 bar à froid.
- **Le cadre.** Les deux écoulements restent laminaires : $\lambda = 64 / Re$ s'applique dans les deux cas.
- **Interprétation.** C'est pourquoi on laisse chauffer une centrale hydraulique avant de lui demander toute sa puissance : à froid, une partie de la pression se perd en chaleur dans les tuyaux.

# Pièges classiques

> **Piège classique** : confondre les deux viscosités. **Copie fautive :** « $\mu = 0{,}040$ Pa·s, donc $Re = v \, D / 0{,}040$ ». **Diagnostic :** la formule demande la viscosité cinématique $\nu$, en m²/s. **Correction :** $\nu = \mu / \rho = 0{,}040 / 870 \approx 46 \times 10^{-6}$ m²/s. Un catalogue l'écrit 46 mm²/s, ou 46 centistokes.

> **Piège n°2** : appliquer $\lambda = 64 / Re$ en régime turbulent. **Copie fautive :** « $Re = 63\,200$, donc $\lambda \approx 0{,}001$ ». **Diagnostic :** cette relation ne vaut que sous 2 000. **Correction :** le diagramme de Moody donne 0,0233 ; l'erreur divise la perte par 23.

> **Piège n°3** : oublier les pertes singulières sur un circuit court. **Copie fautive :** « 6 m de tube, donc 1,92 m de pertes ». **Diagnostic :** il manque la crépine, les coudes, la vanne et la rampe. **Correction :** on ajoute 1,75 m, presque autant que le tube droit.

> **Piège n°4** : garder le diamètre en millimètres. **Copie fautive :** « $Re = 0{,}5 \times 20 / 10^{-6} = 10^7$ ». **Diagnostic :** la viscosité est en m²/s, le diamètre doit être en mètres. **Correction :** $Re = 0{,}5 \times 0{,}020 / 10^{-6} = 10\,000$.

> **Piège n°5** : croire que la perte double avec le débit en turbulent. **Copie fautive :** « deux fois plus d'eau, donc $2 \times 3{,}67 = 7{,}34$ m ». **Diagnostic :** la perte dépend du carré de la vitesse. **Correction :** elle est multipliée par presque 4 : 14,34 m dans l'exercice 4.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le flexible d'huile hydraulique

**Difficulté : 1/5**

Un flexible hydraulique de Ø 10 mm intérieur et de 4 m de long transporte de l'huile à 40 °C, à la vitesse moyenne de 3 m/s. On prend $\nu = 46 \times 10^{-6}$ m²/s et $\rho = 870$ kg/m³.

1. Calculer le nombre de Reynolds et donner le régime.
2. En déduire le coefficient de perte de charge $\lambda$.
3. Calculer la perte de charge, en mètres de colonne d'huile.
4. Convertir cette perte en bar.

**Solution**

1. **Régime.** $Re = v \, D / \nu = 3 \times 0{,}01 / (46 \times 10^{-6}) \approx 652$ : sous 2 000, l'écoulement est laminaire.

2. **Coefficient.** $\lambda = 64 / Re = 64 / 652{,}2 \approx 0{,}0981$.

3. **Perte de charge.** Le rapport $L / D$ vaut 400 :

   $$\Delta h_r = \lambda \, \frac{L}{D} \, \frac{v^2}{2 g} = 0{,}0981 \times 400 \times \frac{9}{19{,}62} \approx 18{,}0 \text{ m}$$

4. **Perte de pression.** $\Delta p = \rho \, g \, \Delta h_r = 870 \times 9{,}81 \times 18{,}0 \approx 1{,}54 \times 10^5$ Pa, soit 1,54 bar.

![Exercice 1 : perte de pression dans le flexible d'huile de Ø 10 mm et de 4 m, en régime laminaire, en fonction de la vitesse ; Δp = 32 μ L v / D², proportionnelle à la vitesse ; à 3 m/s, Re ≈ 652, λ ≈ 0,0981, Δh ≈ 18,0 m, soit ≈ 1,54 bar](img/rel-flexible.svg)

**Sur le graphe.**

- **La droite bleue.** En laminaire, la perte de pression est proportionnelle à la vitesse.
- **Le point rouge.** À 3 m/s, elle vaut ≈ 1,54 bar.
- **Interprétation.** L'huile visqueuse coûte cher en pression même sur un flexible court : c'est pourquoi on évite les vitesses élevées dans les retours.

## Exercice 2 — Quel régime dans les circuits de l'atelier ?

**Difficulté : 2/5**

On étudie quatre écoulements de l'atelier :

- **A.** Huile hydraulique à 40 °C, $\nu = 46 \times 10^{-6}$ m²/s, dans un tube de Ø 10 mm à 6 m/s.
- **B.** La même huile dans un tube de Ø 16 mm à 4 m/s.
- **C.** Air d'aspiration des copeaux, $\nu = 15 \times 10^{-6}$ m²/s, dans une gaine de Ø 100 mm à 5 m/s.
- **D.** Huile soluble, assimilée à de l'eau, $\nu = 1{,}0 \times 10^{-6}$ m²/s, dans un tube de Ø 25 mm à 2,46 m/s.

1. Calculer le nombre de Reynolds des écoulements A et B, puis donner leur régime.
2. Faire de même pour C et D.
3. À partir de quelle vitesse l'écoulement B quitterait-il le régime laminaire ?

**Solution**

1. **Huile.** On applique $Re = v \, D / \nu$. Pour A, $6 \times 0{,}010 / (46 \times 10^{-6}) \approx 1\,304$. Pour B, $4 \times 0{,}016 / (46 \times 10^{-6}) \approx 1\,391$. Les deux sont laminaires.

2. **Air et huile soluble.** Pour C, $5 \times 0{,}1 / (15 \times 10^{-6}) \approx 33\,300$. Pour D, $2{,}46 \times 0{,}025 / 10^{-6} \approx 61\,500$. Les deux sont turbulents. Le graphe indique 61 400, calculé avec la vitesse non arrondie de l'exercice 6.

3. **Vitesse limite.** On isole $v$ avec $Re = 2\,000$ :

   $$v = \frac{Re \, \nu}{D} = \frac{2\,000 \times 46 \times 10^{-6}}{0{,}016} = 5{,}75 \text{ m/s}$$

![Nombres de Reynolds de quatre écoulements de l'atelier, sur une échelle logarithmique : huile hydraulique dans un tube de Ø 10 mm à 6 m/s, Re ≈ 1 304, et dans un tube de Ø 16 mm à 4 m/s, Re ≈ 1 391 : laminaires ; air dans une gaine de Ø 100 mm à 5 m/s, Re ≈ 33 300, et eau d'arrosage dans un tube de Ø 25 mm à 2,46 m/s, Re ≈ 61 400 : turbulents](img/rel-graphe-ex1.svg)

**Sur le graphe.**

- **La bande verte.** Les deux circuits d'huile restent sous 2 000 : leur écoulement est laminaire.
- **La bande rouge.** L'air et l'eau dépassent largement 4 000.
- **Interprétation.** À vitesse comparable, c'est la viscosité qui décide : l'huile, 46 fois plus visqueuse que l'eau, reste laminaire.

## Exercice 3 — Les pertes de la conduite de refroidissement

**Difficulté : 3/5**

La conduite d'eau de refroidissement est en acier neuf, $\varepsilon = 0{,}05$ mm. Elle a un diamètre de 50 mm, mesure 30 m et débite 149 L/min. Elle comporte une entrée à arête vive, $K = 0{,}5$, 3 coudes à 90°, $K = 0{,}9$ chacun, et une vanne ouverte, $K = 2$. On prend $\nu = 1{,}0 \times 10^{-6}$ m²/s.

1. Calculer la vitesse moyenne.
2. Calculer le nombre de Reynolds et la rugosité relative.
3. Lire $\lambda$ sur le diagramme de Moody, puis calculer les pertes régulières.
4. Calculer les pertes singulières.
5. Calculer la perte totale en kPa, puis la puissance perdue.

**Solution**

1. **Vitesse.** $Q = 149 / 60\,000 \approx 2{,}483 \times 10^{-3}$ m³/s et $S \approx 1{,}963 \times 10^{-3}$ m², donc $v = Q / S \approx 1{,}265$ m/s.

2. **Régime.** $Re = 1{,}265 \times 0{,}05 / 10^{-6} \approx 63\,200$ : turbulent. $\varepsilon / D = 0{,}05 / 50 = 0{,}001$.

3. **Pertes régulières.** Le diagramme donne $\lambda \approx 0{,}0233$, et $v^2 / (2 g) \approx 0{,}0815$ m :

   $$\Delta h_r = \lambda \, \frac{L}{D} \, \frac{v^2}{2 g} = 0{,}0233 \times 600 \times 0{,}0815 \approx 1{,}14 \text{ m}$$

4. **Pertes singulières.** Les coefficients s'additionnent : $0{,}5 + 3 \times 0{,}9 + 2 = 5{,}2$. Donc $\Delta h_s = 5{,}2 \times 0{,}0815 \approx 0{,}42$ m.

5. **Total.** $\Delta h \approx 1{,}56$ m, soit $\Delta p = 9\,810 \times 1{,}56 \approx 15\,300$ Pa, ou 15,3 kPa. La puissance perdue vaut $P = \Delta p \, Q \approx 38$ W.

![Pertes de charge cumulées le long de la conduite d'eau de refroidissement, acier, Ø 50 mm, 30 m, débit 149 L/min : v ≈ 1,26 m/s, Re ≈ 63 200, λ ≈ 0,0233 ; pertes régulières ≈ 1,14 m ; pertes singulières, avec K = 5,2 pour l'entrée, 3 coudes et une vanne, ≈ 0,42 m ; perte totale ≈ 1,56 m, soit ≈ 15,3 kPa et ≈ 38 W](img/rel-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** Les pertes régulières montent avec la distance : ≈ 1,14 m au bout des 30 m.
- **Les marches rouges.** Chaque accessoire ajoute une marche ; la plus haute est celle de la vanne, $K = 2$.
- **Interprétation.** Sur ce long circuit, les pertes régulières dominent : ≈ 73 % du total.

## Exercice 4 — Doubler le débit de l'arrosage

**Difficulté : 3/5**

On reprend la conduite d'arrosage de l'exercice 6 : acier, $\varepsilon = 0{,}05$ mm, Ø 25 mm, 6 m de long. Ses accessoires ont un coefficient total $\sum K = 5{,}7$. Elle transporte de l'huile soluble assimilée à de l'eau, $\nu = 1{,}0 \times 10^{-6}$ m²/s.

Elle débite aujourd'hui 72,4 L/min, à 2,457 m/s, et perd 3,67 m de charge. On veut ajouter 8 buses, donc doubler le débit, sans changer la conduite.

1. Calculer la nouvelle vitesse.
2. Calculer le nouveau nombre de Reynolds.
3. La formule de Colebrook donne $\lambda \approx 0{,}0248$, au lieu de 0,0260. Calculer les nouvelles pertes.
4. Par combien les pertes sont-elles multipliées ? Comparer avec la règle « pertes proportionnelles au carré du débit ».

**Solution**

1. **Vitesse.** La section ne change pas : $v = 2 \times 2{,}457 \approx 4{,}91$ m/s.

2. **Reynolds.** $Re = 4{,}914 \times 0{,}025 / 10^{-6} \approx 122\,900$ : turbulent.

3. **Pertes.** On regroupe les deux sortes de pertes, avec $L / D = 240$ et $v^2 / (2 g) \approx 1{,}231$ m :

   $$\Delta h = \left(\lambda \, \frac{L}{D} + \sum K\right) \frac{v^2}{2 g} = (0{,}0248 \times 240 + 5{,}7) \times 1{,}231 \approx 14{,}34 \text{ m}$$

4. **Rapport.** $14{,}34 / 3{,}67 \approx 3{,}9$. La règle du carré donnerait 4. Elle surestime un peu, car $\lambda$ baisse quand $Re$ augmente.

![Exercice 4 : pertes de charge de la conduite d'arrosage de Ø 25 mm en fonction du débit ; ≈ 3,67 m à ≈ 72,4 L/min, ≈ 14,34 m à ≈ 144,8 L/min ; la courbe reste un peu sous la parabole de la règle du carré, car λ baisse de 0,0260 à 0,0248 ; rapport ≈ 3,90 au lieu de 4](img/rel-debit-double.svg)

**Sur le graphe.**

- **La courbe bleue.** Les pertes réelles, calculées avec Colebrook, montent presque comme le carré du débit.
- **La parabole grise en pointillé.** C'est la règle du carré, partie du point actuel.
- **Les deux points.** ≈ 3,67 m aujourd'hui, ≈ 14,34 m au débit doublé.
- **Interprétation.** Doubler le débit dans la même conduite multiplie presque par 4 les pertes : il faut revoir la pompe, ou le diamètre.

## Exercice 5 — Le diamètre de la conduite du poste de lavage

**Difficulté : 4/5**

On doit amener 60 L/min d'eau, $\nu = 1{,}0 \times 10^{-6}$ m²/s, à un poste de lavage. La conduite en acier, $\varepsilon = 0{,}05$ mm, mesure 40 m, avec des accessoires de $\sum K = 4$. La perte de pression ne doit pas dépasser 0,5 bar. Le magasin a des tubes de Ø 20, 25 et 32 mm intérieurs.

1. Pour chaque diamètre, calculer la vitesse.
2. Vérifier que les trois écoulements sont turbulents.
3. La formule de Colebrook donne $\lambda \approx 0{,}0271$, 0,0265 et 0,0262. Calculer la perte de pression pour chaque diamètre.
4. Choisir le tube.
5. Expliquer pourquoi la perte baisse si vite quand le diamètre augmente.

**Solution**

1. **Vitesses.** $Q = 10^{-3}$ m³/s et $v = 4 \, Q / (\pi \, D^2)$ : 3,18 m/s, 2,04 m/s et 1,24 m/s.

2. **Régime.** $Re$ vaut environ 63 700, 50 900 et 39 800 : tous dépassent 4 000.

3. **Pertes.** On multiplie la perte de charge par $\rho \, g$ :

   $$\Delta p = \left(\lambda \, \frac{L}{D} + \sum K\right) \frac{\rho \, v^2}{2}$$

   Pour Ø 32 mm : $(0{,}0262 \times 1\,250 + 4) \times 773 \approx 28\,400$ Pa, soit 0,28 bar. De même, on trouve 2,95 bar pour Ø 20 mm et 0,96 bar pour Ø 25 mm.

4. **Choix.** Seul le tube de Ø 32 mm reste sous 0,5 bar.

5. **Effet du diamètre.** On remplace $v$ par $4 \, Q / (\pi \, D^2)$ dans la perte régulière :

   $$\Delta p_r = \frac{8 \, \lambda \, \rho \, L \, Q^2}{\pi^2 \, D^5}$$

   À débit fixé, la perte varie à peu près comme $1 / D^5$.

![Exercice 5 : perte de pression dans la conduite de 40 m à 60 L/min selon le diamètre intérieur ; ≈ 2,95 bar pour Ø 20 mm, ≈ 0,96 bar pour Ø 25 mm, ≈ 0,28 bar pour Ø 32 mm ; limite de 0,5 bar](img/rel-diametre.svg)

**Sur le graphe.**

- **Les trois barres.** La perte chute très vite quand le diamètre augmente.
- **La ligne rouge.** C'est la limite de 0,5 bar : seule la barre de Ø 32 mm reste dessous.
- **Interprétation.** Passer de Ø 25 à Ø 32 mm, soit 28 % de diamètre en plus, divise la perte par plus de 3 : un tube un peu plus gros économise beaucoup d'énergie.

## Exercice 6 — L'arrosage centralisé, en fluide réel

**Difficulté : 4/5**

On reprend l'arrosage centralisé du cours de [Bernoulli](bernoulli-fluide-parfait.md) : 8 buses de Ø 4 mm et des jets à 12 m/s. La rampe est à 2,5 m au-dessus de la surface du bac ; la pompe a un rendement de 0,55. En fluide parfait, on avait trouvé 9,84 m et 212 W, et choisi le moteur de 0,25 kW.

La conduite réelle, en acier, $\varepsilon = 0{,}05$ mm, de Ø 25 mm, mesure 6 m. Elle comporte une crépine d'aspiration, $K = 0{,}5$, 3 coudes, $K = 0{,}9$ chacun, une vanne, $K = 2$, et l'entrée dans la rampe, $K = 0{,}5$. On prend $\nu = 1{,}0 \times 10^{-6}$ m²/s.

![Le circuit d'arrosage réel : conduite de Ø 25 mm en acier, ε = 0,05 mm, longue de 6 m ; une crépine d'aspiration (K = 0,5), trois coudes (K = 0,9 chacun), une vanne (K = 2) et l'entrée dans la rampe (K = 0,5), soit K = 5,7 ; débit ≈ 72,4 L/min, 8 jets à 12 m/s, rampe à 2,5 m ; pompe de rendement 0,55 ; moteurs 0,25 kW et 0,37 kW](img/rel-montage.svg)

1. Calculer la vitesse dans la conduite et le nombre de Reynolds.
2. La formule de Colebrook donne $\lambda \approx 0{,}0260$. Calculer les pertes régulières.
3. Calculer les pertes singulières.
4. Calculer la nouvelle hauteur manométrique.
5. Calculer la puissance absorbée et choisir le moteur entre 0,25 kW et 0,37 kW.

**Solution**

1. **Régime.** $Q = 8 \times \pi \times 0{,}002^2 \times 12 \approx 1{,}206 \times 10^{-3}$ m³/s, donc $v = Q / S \approx 2{,}46$ m/s et $Re \approx 61\,400$ : turbulent.

2. **Pertes régulières.** $L / D = 240$ et $v^2 / (2 g) \approx 0{,}308$ m : $\Delta h_r = 0{,}0260 \times 240 \times 0{,}308 \approx 1{,}92$ m.

3. **Pertes singulières.** $\sum K = 0{,}5 + 2{,}7 + 2 + 0{,}5 = 5{,}7$, donc $\Delta h_s = 5{,}7 \times 0{,}308 \approx 1{,}75$ m.

4. **Hauteur manométrique.** Entre la surface du bac, de charge nulle, et un jet :

   $$H_m = z + \frac{v_{\text{jet}}^2}{2 g} + \Delta h_r + \Delta h_s = 2{,}5 + 7{,}34 + 1{,}92 + 1{,}75 \approx 13{,}5 \text{ m}$$

5. **Moteur.** $P_h = \rho \, g \, Q \, H_m \approx 160$ W et $P_{\text{absorbée}} = P_h / \eta \approx 291$ W. Le moteur de 0,25 kW ne suffit plus : on prend 0,37 kW.

![Hauteur manométrique de la pompe d'arrosage, en fluide parfait puis en fluide réel : altitude 2,5 m et vitesse des jets ≈ 7,34 m dans les deux cas ; le fluide réel ajoute ≈ 1,92 m de pertes régulières et ≈ 1,75 m de pertes singulières ; H_m passe de ≈ 9,84 m à ≈ 13,52 m ; la puissance absorbée passe de ≈ 212 W à ≈ 291 W : le moteur de 0,25 kW ne suffit plus, il faut 0,37 kW](img/rel-graphe-ex3.svg)

**Sur le graphe.**

- **La barre de gauche.** En fluide parfait, la pompe fournit l'altitude et la vitesse des jets : ≈ 9,84 m.
- **La barre de droite.** Le fluide réel ajoute ≈ 1,92 m de pertes régulières et ≈ 1,75 m de pertes singulières : ≈ 13,52 m.
- **Interprétation.** Les pertes ajoutent ≈ 37 % au besoin : un calcul en fluide parfait aurait fait choisir un moteur trop petit.

## Exercice 7 — Le débit réel du canon de lavage (exercice pivot : garder la conduite ou l'agrandir)

**Difficulté : 5/5**

Une pompe centrifuge alimente le canon de lavage des bennes à copeaux. Sa courbe, donnée par le fabricant, est $H_p = 22 - 4 \times 10^6 \, Q^2$, avec $H_p$ en mètres et $Q$ en m³/s. La sortie du canon, à l'air libre, est 6 m au-dessus de la surface du bac d'aspiration.

La conduite en acier, $\varepsilon = 0{,}05$ mm, mesure 25 m, avec des accessoires de $\sum K = 6$. L'énergie cinétique du jet compte comme une perte de plus, $K = 1$. L'eau a une viscosité $\nu = 1{,}0 \times 10^{-6}$ m²/s.

Le lavage demande au moins 80 L/min. La conduite actuelle a un diamètre intérieur de 25 mm ; on peut la remplacer par du Ø 32 mm.

![Exercice 7 : pompe centrifuge de courbe H_p = 22 − 4 × 10⁶ Q², qui alimente le canon de lavage placé 6 m au-dessus du bac ; conduite en acier de 25 m, ε = 0,05 mm, ΣK = 6 plus la sortie du jet ; Ø 25 mm actuel ou Ø 32 mm ; besoin : 80 L/min au moins](img/rel-canon-lavage.svg)

**Rappel.** [Polynômes du second degré](../../mathematiques/fil-1-linearite/polynomes-second-degre.md) : l'équation $a - b \, Q^2 = c + d \, Q^2$, avec $b + d > 0$ et $a > c$, a une seule racine positive, $Q = \sqrt{(a - c) / (b + d)}$.

**Rappel.** [Dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md) : pour résoudre $f(Q) = 0$ quand $f$ change de signe sur $[a \,; b]$, on coupe l'intervalle en deux. On garde la moitié où le signe change. Chaque étape divise l'incertitude par 2.

1. Écrire la hauteur demandée par le réseau, $H_r(Q)$, en fonction de $\lambda$, $D$ et $Q$.
2. Pour le Ø 25 mm, prendre $\lambda = 0{,}026$ et résoudre $H_p(Q) = H_r(Q)$.
3. Faire de même pour le Ø 32 mm, avec $\lambda = 0{,}0248$.
4. En réalité, $\lambda$ dépend de $Q$. Le programme ci-dessous refait le calcul par dichotomie, avec la formule de Colebrook. Les valeurs de $\lambda$ choisies étaient-elles bonnes ?
5. Faut-il changer la conduite ?

**Solution**

1. **Réseau.** On remplace $v$ par $Q / S$ dans les pertes :

   $$H_r(Q) = 6 + d \, Q^2 \qquad d = \frac{\lambda \, L / D + \sum K + 1}{2 \, g \, S^2}$$

2. **Ø 25 mm.** $S \approx 4{,}909 \times 10^{-4}$ m² et $d = (26 + 7) / (2 \, g \, S^2) \approx 6{,}98 \times 10^6$. L'égalité des hauteurs donne :

   $$Q = \sqrt{\frac{22 - 6}{4 \times 10^6 + d}} = \sqrt{\frac{16}{10{,}98 \times 10^6}} \approx 1{,}207 \times 10^{-3} \text{ m}^3/\text{s}$$

   C'est 72,4 L/min.

3. **Ø 32 mm.** $S \approx 8{,}042 \times 10^{-4}$ m² et $d \approx 2{,}08 \times 10^6$. On trouve $Q \approx 1{,}622 \times 10^{-3}$ m³/s, soit 97,3 L/min.

4. **Contrôle.** Le programme trouve 72,4 et 97,3 L/min, avec $\lambda \approx 0{,}0260$ et 0,0248 : les valeurs choisies étaient bonnes.

5. **Conclusion.** Avec le Ø 25 mm, le canon ne reçoit pas les 80 L/min demandés. Avec le Ø 32 mm, il les dépasse.

**Décision : remplacer la conduite par du Ø 32 mm.** Le débit passe de 72,4 à 97,3 L/min, sans changer de pompe.

```python run
from math import log10, pi, sqrt

NEED = 80            # débit demandé, en L/min
LENGTH = 25          # longueur de la conduite, en m
MINOR = 7            # accessoires et sortie du jet
VISCOSITY = 1e-6     # viscosité cinématique de l'eau, en m²/s
ROUGHNESS = 0.05e-3  # rugosité de l'acier, en m

def friction(speed, diameter):
    """Colebrook : on part de 0,02 et on corrige 50 fois."""
    reynolds = speed * diameter / VISCOSITY
    value = 0.02
    for _ in range(50):
        smooth = 2.51 / (reynolds * sqrt(value))
        value = (2 * log10(ROUGHNESS / diameter / 3.7 + smooth)) ** -2
    return value

def gap(flow, diameter):
    """Hauteur de la pompe moins hauteur demandée, en m."""
    speed = 4 * flow / (pi * diameter ** 2)
    losses = friction(speed, diameter) * LENGTH / diameter + MINOR
    return 22 - 4e6 * flow ** 2 - 6 - losses * speed ** 2 / 19.62

for diameter in [0.025, 0.032]:
    low, high = 1e-5, 3e-3
    for _ in range(60):
        middle = (low + high) / 2
        if gap(middle, diameter) > 0:
            low = middle
        else:
            high = middle
    speed = 4 * low / (pi * diameter ** 2)
    line = f"Ø {diameter * 1000:.0f} mm : {low * 60000:.1f} L/min, "
    line += f"lambda = {friction(speed, diameter):.4f}, "
    line += "suffisant" if low * 60000 >= NEED else "insuffisant"
    print(line.replace(".", ","))
```

![Exercice 7 : courbe de la pompe H_p = 22 − 4 × 10⁶ Q² et courbes du réseau pour les conduites de Ø 25 mm et Ø 32 mm ; points de fonctionnement ≈ 72,4 L/min sous ≈ 16,17 m et ≈ 97,3 L/min sous ≈ 11,47 m ; besoin de 80 L/min](img/rel-point-fonctionnement.svg)

**Sur le graphe.**

- **La courbe rouge.** C'est la pompe : plus elle débite, moins elle donne de hauteur.
- **Les deux courbes du réseau.** Elles partent de 6 m, la hauteur à monter, et montent avec le carré du débit ; celle du Ø 32 mm monte bien moins vite.
- **La droite verticale verte.** C'est le besoin de 80 L/min : le point du Ø 25 mm est à gauche, celui du Ø 32 mm à droite.
- **Interprétation.** Le débit ne se choisit pas : il se lit au croisement de la pompe et du réseau. Pour l'augmenter, on peut changer la pompe ou, souvent moins cher, abaisser la courbe du réseau.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une huile de viscosité 50 mm²/s circule à 2 m/s dans un tube de Ø 20 mm. Calculez le nombre de Reynolds et donnez le régime.
2. Calculez le coefficient de perte de charge de cette huile.
3. Sarah affirme : « En régime laminaire, la rugosité du tube change la perte de charge. » Vrai ou faux ? Justifiez par une phrase.
4. Des accessoires ont un coefficient total de 4, et l'eau circule à 3 m/s. Calculez la perte singulière.
5. Cette question vient du cours sur le théorème de Bernoulli. Calculez la vitesse d'un jet qui sort 3 m sous la surface d'un bac.

**Solution**

1. **800, régime laminaire.** On multiplie 2 par 0,02, puis on divise par 0,00005. À revoir : [Le nombre de Reynolds](#le-nombre-de-reynolds).
2. **0,08.** On divise 64 par 800. À revoir : [Les pertes de charge régulières](#les-pertes-de-charge-regulieres).
3. **Faux.** En laminaire, le coefficient ne dépend que du nombre de Reynolds. À revoir : [Les pertes de charge régulières](#les-pertes-de-charge-regulieres).
4. **1,83 m.** La hauteur de vitesse vaut 9 divisé par 19,62, et on la multiplie par 4. À revoir : [Les pertes de charge singulières](#les-pertes-de-charge-singulieres).
5. **7,67 m/s.** On prend la racine carrée de 2 fois 9,81 fois 3. À revoir : [Bernoulli pour un fluide parfait](bernoulli-fluide-parfait.md).

## L'essentiel

- Le nombre de Reynolds donne le régime d'écoulement.
  - $\boldsymbol{Re = \dfrac{v \, D}{\nu}}$
- Le long d'un tronçon droit, la charge baisse.
  - $\boldsymbol{\Delta h_r = \lambda \, \dfrac{L}{D} \, \dfrac{v^2}{2 \, g}}$
- En laminaire, le coefficient se calcule ; en turbulent, il se lit sur le diagramme de Moody.
  - $\boldsymbol{\lambda = \dfrac{64}{Re}}$
- Chaque accessoire coûte une fraction de la hauteur de vitesse.
  - $\boldsymbol{\Delta h_s = K \, \dfrac{v^2}{2 \, g}}$
- La pompe fournit la hauteur, la vitesse et toutes les pertes.
  - $\boldsymbol{H_1 + H_m = H_2 + \Delta h_r + \Delta h_s}$
- Image mentale : un toboggan. La charge descend en pente douce dans les tubes et saute une marche à chaque coude ; la pompe est l'échelle qui remonte.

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

## Sources du cours

- [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf) : preuves « Ce que compare le nombre de Reynolds », « La formule de Darcy-Weisbach », « Pourquoi une sortie dans un réservoir a K = 1 » et « Le bilan de charge d'une conduite réelle ».

## Vidéos et liens

- [Vidéos : nombre de Reynolds, laminaire et turbulent (YouTube)](https://www.youtube.com/results?search_query=nombre+de+Reynolds+%C3%A9coulement+laminaire+turbulent)
- [Vidéos : pertes de charge régulières et singulières (YouTube)](https://www.youtube.com/results?search_query=pertes+de+charge+r%C3%A9guli%C3%A8res+singuli%C3%A8res+Darcy)
- [Vidéos : lire le diagramme de Moody (YouTube)](https://www.youtube.com/results?search_query=diagramme+de+Moody+lecture+coefficient+perte+de+charge)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
