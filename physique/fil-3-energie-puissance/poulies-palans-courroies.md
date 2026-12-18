---
id: Timmy-PHY-ENE-PPAL-001
titre: Poulies, palans et transmissions par courroie
niveau: avance
classe: BAC+1
tags: [but-gmp, poulie, palan, moufle, courroie, rapport de transmission, rendement, tension, adhérence]
ordre: 5
resume: Une poulie fixe change la direction d'un effort ; un palan à n brins divise l'effort par n, mais il faut tirer n fois plus de corde, car le travail se conserve, F × L = P × h. Chaque poulie retire un peu de tension, et le rendement du palan vaut (η + η² + … + ηⁿ) / n. Une courroie impose la même vitesse aux deux poulies, N₂ / N₁ = d₁ / d₂ ; le couple vient de la différence des tensions, C = (T₁ − T₂) R, limitée par l'adhérence, T₁ / T₂ ≤ exp(f θ).
---

> **Fil rouge 3 (énergie & puissance)** · **Vient de** : [puissance et rendement](puissance-rendement.md) (Tle), [travail d'une force](travail-energie.md) (1ère), [cinématique du point et du solide](../fil-2-mouvement/cinematique-point-solide.md) (BUT) · outil maths : [suites](../../mathematiques/fil-1-linearite/suites-limites.md) (somme géométrique), [exponentielle](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) · **Sert à** : [bilans de puissance et choix d'un moteur](energetique-bilans-puissance.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.01 « Mécanique » (statique) ; les poulies, les courroies et le rendement sont repris en 2e année, ressource R4.05 « Ingénierie de construction mécanique »

# Ce que la notion représente

## La poulie fixe change la direction

<!-- zone-niveau poulie-fixe-tension : Première → BAC+1 -->

::: niveau Première
En Seconde, on a appris à modéliser l'action d'un fil sur un système par une **force** : elle s'exerce le long du fil et tire vers lui. Pour une corde, la valeur de cette force s'appelle ici la **tension** de la corde, en newtons (N). Ce mot de mécanique sera employé au BUT ; au lycée, le mot « tension » désigne surtout la tension électrique. Tant que la corde glisse sans frottement, elle tire avec la même valeur à ses deux bouts : sa tension est la même tout le long.

Une **poulie fixe**, accrochée au plafond, ne fait que changer la direction de la corde. Exemple du cours : une charge de poids $P = 600$ N pend d'un côté. Elle reste immobile, donc, d'après le principe d'inertie vu en Seconde, les forces qui s'exercent sur elle se compensent : la corde la tire vers le haut avec 600 N. De l'autre côté, la main tire donc 600 N **vers le bas**. On ne gagne pas d'effort, mais on gagne une position de travail plus commode : on tire vers le bas, avec son propre poids.

Le travail d'une force, vu en Première, confirme qu'on ne gagne rien : pour monter la charge de 1 m, la main tire 1 m de corde, et le travail de sa force vaut $600 \times 1 = 600$ J, exactement ce qu'il faut pour monter un poids de 600 N de 1 m.
:::

::: niveau Terminale
La corde exerce sur chaque objet auquel elle est attachée une force dirigée le long de la corde ; sa valeur s'appelle la **tension** de la corde, en newtons (N). Ce mot de mécanique est celui du BUT : le programme de Terminale ne l'emploie que pour la tension électrique. Tant que la corde glisse sans frottement, sa tension est la même tout le long.

Une **poulie fixe**, accrochée au plafond, ne fait que changer la direction de la corde. Exemple du cours : une charge de poids $P = 600$ N est à l'équilibre dans le référentiel terrestre, considéré comme galiléen ; la somme des forces qui s'exercent sur elle est nulle, donc la corde la tire vers le haut avec 600 N. De l'autre côté de la poulie, la main tire 600 N **vers le bas**, au lieu de pousser 600 N vers le haut. On ne gagne pas d'effort, mais on gagne une position de travail plus commode : on tire vers le bas, avec son propre poids.

Pour monter la charge de $h = 1$ m, la main tire 1 m de corde : le travail de sa force, $600 \times 1 = 600$ J, est égal au travail qu'il faut fournir pour monter le poids de 600 N de 1 m.
:::

::: niveau BAC+1
Une corde tendue transmet la même tension tout le long, tant qu'elle glisse sans frottement. Une **poulie fixe**, accrochée au plafond, ne fait que la détourner. Pour tenir une charge de 600 N, on tire 600 N vers le bas au lieu de pousser 600 N vers le haut. On ne gagne pas d'effort, mais on gagne une position de travail plus commode : on tire vers le bas, avec son propre poids.
:::

![Poulie fixe : une corde passe sur une poulie accrochée au plafond ; d'un côté pend une charge de poids P = 600 N, de l'autre on tire vers le bas avec F = 600 N ; la tension est la même tout le long de la corde ; quand on tire la corde de h, la charge monte de h ; la poulie fixe ne change que la direction de l'effort](img/pou-fixe.svg)

::: facile
Une poulie fixe est accrochée au plafond.
La corde passe dessus.
On tire vers le bas, la charge monte.
L'effort reste le même : 600 N pour 600 N.
:::

## La poulie mobile partage la charge

<!-- zone-niveau poulie-mobile-equilibre : Première → BAC+1 -->

::: niveau Première
Accrochons maintenant la charge de 600 N à une **poulie mobile**, qui monte avec elle. La corde part d'un point fixe du plafond, descend sous la poulie mobile, puis remonte vers la main. Deux morceaux de corde, appelés **brins**, tiennent la poulie mobile et tirent tous les deux vers le haut, avec la même tension.

On étudie le système {poulie mobile et charge}, modélisé par un point. Immobile, il subit des forces qui se compensent (principe d'inertie, vu en Seconde) : les deux forces des brins, vers le haut, équilibrent le poids de 600 N, vers le bas. Chaque brin tire donc $600 \div 2 = 300$ N, et la main, qui tient le bout d'un brin, n'a plus que 300 N à fournir.

Le prix à payer se voit sur la corde. Pour que la charge monte de $h = 1$ m, chacun des deux brins doit raccourcir de 1 m : la main tire $2 \times 1 = 2$ m de corde. Le travail d'une force constante, vu en Première, montre que l'énergie n'a pas changé : le travail de la force de la main vaut $300 \times 2 = 600$ J, comme avec la poulie fixe ($600 \times 1 = 600$ J). On tire deux fois moins fort, mais sur une longueur deux fois plus grande.
:::

::: niveau Terminale
Accrochons maintenant la charge de 600 N à une **poulie mobile**, qui monte avec elle. La corde part d'un point fixe du plafond, descend sous la poulie mobile, puis remonte vers la main. Deux **brins** de corde portent la poulie mobile ; ils ont la même tension.

Le système {poulie mobile et charge} est à l'équilibre dans le référentiel terrestre, considéré comme galiléen : la somme des forces extérieures est nulle. Les deux brins, verticaux et dirigés vers le haut, équilibrent le poids de 600 N : chacun tire $600 / 2 = 300$ N, et la main n'a plus que 300 N à fournir.

Le prix à payer se voit sur la corde. Pour que la charge monte de $h$, chacun des deux brins doit raccourcir de $h$ : la main tire $2h$ de corde. Pour $h = 1$ m, le travail de la force de la main vaut $300 \times 2 = 600$ J, autant que le travail nécessaire pour monter 600 N de 1 m : la poulie mobile divise l'effort par 2, pas l'énergie.
:::

::: niveau BAC+1
Accrochons maintenant la charge à une **poulie mobile**. La corde part d'un point fixe, descend sous la poulie mobile, puis remonte. Deux brins portent la poulie : chacun tire 300 N, et la main n'a plus que 300 N à fournir.

Le prix à payer se voit sur la corde. Pour que la charge monte de h, chacun des deux brins doit raccourcir de h : la main tire 2h de corde.
:::

![Poulie mobile : la corde part d'un point fixe du plafond, passe sous une poulie mobile qui porte la charge de 600 N, remonte sur une poulie fixe puis redescend vers la main ; les deux brins qui portent la poulie mobile tirent chacun 300 N ; on tire avec F = 300 N, mais il faut tirer 2h de corde pour monter la charge de h](img/pou-mobile.svg)

::: facile
La charge pend à une poulie qui monte avec elle.
2 brins de corde la portent.
Chaque brin porte la moitié du poids.
On tire 2 fois moins fort, mais 2 fois plus de corde.
:::

## Le palan multiplie les brins

<!-- zone-niveau palan-brins : Première → BAC+1 -->

::: niveau Première
Un **palan** réunit plusieurs poulies dans deux blocs : la **moufle fixe**, accrochée à la poutre, et la **moufle mobile**, qui porte la charge. Entre les deux, la corde fait plusieurs allers-retours : plusieurs brins tiennent la moufle mobile, tous avec la même tension si les poulies tournent sans frottement.

Le raisonnement est celui de la poulie mobile. Exemple du cours : une charge de 1 200 N. À l'équilibre, les forces se compensent : avec 2 brins, chacun tire $1\,200 \div 2 = 600$ N ; avec 3 brins, $1\,200 \div 3 = 400$ N ; avec 4 brins, $1\,200 \div 4 = 300$ N. En notant $n$ le nombre de brins, $P$ le poids de la charge et $F$ l'effort de la main, l'effort vaut $F = P / n$.

En contrepartie, chaque brin doit raccourcir de la hauteur de levage $h$, donc la main tire $L = n \times h$ de corde : 4 m pour monter la charge de 1 m avec 4 brins. Le travail de la force de la main, $300 \times 4 = 1\,200$ J, reste égal à celui qu'il faut pour monter 1 200 N de 1 m. Cet effort est celui d'un palan **idéal**, sans frottement ; les frottements des poulies, étudiés plus bas, l'augmentent un peu.
:::

::: niveau Terminale
Un **palan** réunit plusieurs poulies dans deux blocs : la **moufle fixe**, accrochée à la poutre, et la **moufle mobile**, qui porte la charge. Entre les deux, la corde fait plusieurs allers-retours : $n$ brins portent la moufle mobile, avec la même tension si les poulies tournent sans frottement.

À l'équilibre de la moufle mobile et de la charge, la somme des forces extérieures est nulle : les $n$ brins, de tension $F$, équilibrent le poids $P$, donc $n F = P$. L'effort idéal vaut $F = P / n$ : pour 1 200 N, 600 N avec 2 brins, 400 N avec 3 brins, 300 N avec 4 brins.

Quand la charge monte de $h$, chaque brin raccourcit de $h$ : la longueur de corde tirée vaut $L = n \times h$, soit 4 m pour 1 m avec 4 brins. Le travail de la main, $F \times L = 300 \times 4 = 1\,200$ J, est égal à $P \times h = 1\,200 \times 1 = 1\,200$ J : c'est la règle d'or du palan idéal, détaillée plus bas.
:::

::: niveau BAC+1
Un **palan** réunit plusieurs poulies dans deux blocs : la **moufle fixe**, accrochée à la poutre, et la **moufle mobile**, qui porte la charge. Entre les deux, la corde fait plusieurs allers-retours. Si n brins portent la moufle mobile, l'effort idéal vaut $F = P / n$ et la longueur de corde tirée vaut $L = n \times h$.
:::

![Quatre palans qui lèvent la même charge de 1 200 N : avec 1 brin, F = 1 200 N et on tire h de corde ; avec 2 brins, F = 600 N et 2h ; avec 3 brins, F = 400 N et 3h ; avec 4 brins, F = 300 N et 4h ; on compte les brins qui portent la moufle mobile, jamais le brin sur lequel on tire](img/pou-palans.svg)

> **À retenir** : on compte les brins qui **portent la moufle mobile**. Le brin sur lequel on tire ne compte que s'il part lui-même de la moufle mobile.

::: facile
Un palan a 2 blocs de poulies.
Le bloc du bas monte avec la charge.
On compte les brins qui tiennent le bloc du bas.
Avec 4 brins, on tire 4 fois moins fort.
:::

## La courroie transmet une rotation

<!-- zone-niveau courroie-vitesse : Première → BAC+1 -->

::: niveau Première
Une **courroie** est une bande fermée qui relie deux poulies : la poulie **motrice**, entraînée par un moteur, et la poulie **menée**, qui entraîne par exemple la broche d'une machine. Si la courroie ne glisse pas, elle avance à la même vitesse $V$ sur les deux poulies.

À chaque tour, une poulie fait avancer la courroie d'une longueur égale à son périmètre, $\pi \times d$, avec $d$ son diamètre. Exemple du cours : la poulie motrice, de diamètre 90 mm, tourne à 1 450 tours par minute, soit $1\,450 \div 60 \approx 24{,}2$ tours par seconde. Son périmètre vaut $\pi \times 0{,}09 \approx 0{,}283$ m, donc la courroie avance à $V = \pi \times 0{,}09 \times 1\,450 \div 60 \approx 6{,}83$ m/s.

La poulie menée, de diamètre 180 mm, a un périmètre deux fois plus grand, $\pi \times 0{,}18 \approx 0{,}565$ m : pour suivre la même courroie à 6,83 m/s, elle ne fait qu'environ 12,1 tours par seconde, soit 725 tours par minute, deux fois moins vite. La petite poulie tourne donc plus vite que la grande : les vitesses de rotation sont dans le rapport inverse des diamètres.

On décrit aussi la rotation par la **vitesse angulaire** $\omega$, l'angle en radians dont la poulie tourne chaque seconde (le radian est vu en mathématiques de Première), et l'on écrit $V = R \, \omega$ avec $R$ le rayon. Cette grandeur n'est pas au programme de physique-chimie de Première, ni en voie générale ni en STI2D ; elle est vue en Première dans la spécialité sciences de l'ingénieur de la voie générale, en terminale STI2D et au BUT.
:::

::: niveau Terminale
Une **courroie** est une bande fermée qui relie deux poulies : la poulie **motrice**, entraînée par un moteur, et la poulie **menée**. Si elle ne glisse pas, elle avance à la même vitesse $V$ sur les deux poulies.

Le point de la poulie en contact avec la courroie a un mouvement circulaire uniforme, étudié en Terminale : sur un cercle de rayon $R$, parcouru en une période $T$, sa vitesse vaut $V = 2\pi R / T$. Exemple du cours : la poulie motrice, de rayon 45 mm, tourne à 1 450 tours par minute, donc $T = 60 / 1\,450 \approx 0{,}0414$ s, et $V = 2\pi \times 0{,}045 / 0{,}0414 \approx 6{,}83$ m/s. La poulie menée, de rayon 90 mm, deux fois plus grand, doit avoir une période deux fois plus longue pour donner la même vitesse $V$ : elle tourne à 725 tours par minute. La petite poulie tourne donc plus vite que la grande.

On écrit aussi $V = R \, \omega$, avec $\omega$ la **vitesse angulaire** en rad/s, l'angle dont la poulie tourne chaque seconde : $\omega = 2\pi / T \approx 152$ rad/s pour la poulie motrice (cours de [cinématique](../fil-2-mouvement/cinematique-point-solide.md)). La vitesse angulaire n'est pas au programme de physique-chimie de Terminale générale ; elle est vue en terminale STI2D et, dès la Première, dans la spécialité sciences de l'ingénieur de la voie générale, puis au BUT.
:::

::: niveau BAC+1
Une **courroie** relie deux poulies qui tournent. Si elle ne glisse pas, elle avance à la même vitesse $V$ sur les deux. Le point de contact d'une poulie de rayon $R$ qui tourne à $\omega$ va à $V = R \, \omega$ (cours de [cinématique](../fil-2-mouvement/cinematique-point-solide.md)) : la petite poulie doit donc tourner plus vite que la grande.
:::

```mermaid
flowchart TB
    M["Moteur<br/>vitesse N₁"] --> P1["Petite poulie<br/>d₁"]
    P1 --> C["Courroie<br/>même vitesse V"]
    C --> P2["Grande poulie<br/>d₂"]
    P2 --> B["Broche<br/>N₂ plus lente"]
```

![Transmission par poulies et courroie : la poulie motrice de diamètre 90 mm tourne à 1 450 tr/min ; la poulie menée de 180 mm tourne à 725 tr/min, dans le même sens ; la courroie a la même vitesse V ≈ 6,83 m/s sur les deux poulies ; N₂ / N₁ = d₁ / d₂ = 0,5](img/pou-courroie.svg)

::: facile
La courroie relie 2 poulies.
Elle avance à la même vitesse sur les 2.
La petite poulie tourne vite.
La grande poulie tourne lentement, avec plus de couple.
:::

# Les formules

## La règle d'or du palan idéal

$$F = \frac{P}{n} \qquad L = n \, h \qquad W = F \times L = P \times h$$

**Ce que cela représente.**

- **Données.** Un palan idéal à 4 brins lève 1 200 N de $h = 1$ m.
- **Méthode.** On divise la charge par le nombre de brins, et on multiplie la course par ce même nombre.
- **Résultat.** $F = 1\,200 / 4 = 300$ N et $L = 4 \times 1 = 4$ m ; le travail fourni vaut $300 \times 4 = 1\,200$ J, celui reçu par la charge $1\,200 \times 1 = 1\,200$ J.
- **Interprétation.** Le palan divise l'effort mais ne crée aucune énergie : ce qu'on gagne en force, on le perd en longueur de corde.

![La règle d'or des palans, pour lever 1 200 N de h = 1 m : chaque palan est un rectangle de largeur L, la corde tirée, et de hauteur F, l'effort ; 1 brin, 1 200 N sur 1 m ; 2 brins, 600 N sur 2 m ; 3 brins, 400 N sur 3 m ; 4 brins, 300 N sur 4 m ; les quatre rectangles ont la même aire, W = F × L = P × h = 1 200 J](img/pou-regle.svg)

## Le palan réel et son rendement

Une poulie qui tourne frotte sur son axe et plie la corde : la tension qui en sort vaut $\eta$ fois celle qui y entre, avec $\eta$ le **rendement de la poulie**, souvent 0,95 à 0,98. Le brin tiré passe sur la première poulie, si bien que les n brins portent $F \eta$, $F \eta^2$, …, $F \eta^n$. Leur somme équilibre la charge :

$$P = F \left(\eta + \eta^2 + \cdots + \eta^n\right) \qquad F = \frac{P}{\eta + \eta^2 + \cdots + \eta^n} \qquad \eta_{\text{palan}} = \frac{\eta + \eta^2 + \cdots + \eta^n}{n}$$

**Ce que cela représente.**

- **Données.** Le palan à 4 brins lève 1 200 N avec des poulies de rendement 0,96.
- **Méthode.** On additionne les puissances de $\eta$, une [somme géométrique](../../mathematiques/fil-1-linearite/suites-limites.md), égale à $\eta (1 - \eta^n) / (1 - \eta)$.
- **Résultat.** $0{,}96 + 0{,}9216 + 0{,}8847 + 0{,}8493 \approx 3{,}6157$ ; $F = 1\,200 / 3{,}6157 \approx 332$ N au lieu de 300 N ; $\eta_{\text{palan}} = 3{,}6157 / 4 \approx 0{,}904$.
- **Interprétation.** Chaque brin ajouté divise encore l'effort, mais coûte une poulie de plus : le rendement baisse quand n augmente.

![Rendement d'un palan en fonction du nombre de brins n, pour trois rendements de poulie : avec des poulies à 0,98, il vaut ≈ 0,951 à 4 brins ; à 0,96, il vaut ≈ 0,904 à 4 brins ; à 0,90, il tombe à ≈ 0,774 à 4 brins et ≈ 0,641 à 8 brins ; chaque brin ajouté divise l'effort mais coûte une poulie de plus](img/pou-rendement.svg)

## Le rapport de transmission d'une courroie

La courroie a la même vitesse sur les deux poulies, $V = R_1 \omega_1 = R_2 \omega_2$. La puissance traverse la transmission avec le rendement $\eta_c$ de la courroie, $C_2 \, \omega_2 = \eta_c \, C_1 \, \omega_1$ :

$$\frac{N_2}{N_1} = \frac{d_1}{d_2} \qquad C_2 = \eta_c \, C_1 \, \frac{d_2}{d_1} \qquad V = \frac{\pi \, d_1 \, N_1}{60}$$

**Ce que cela représente.**

- **Données.** Poulie motrice de 90 mm à 1 450 tr/min, poulie menée de 180 mm, couple moteur 10 N·m, $\eta_c = 0{,}96$.
- **Méthode.** Le rapport des vitesses est l'inverse du rapport des diamètres ; le couple suit le rapport des diamètres, diminué du rendement.
- **Résultat.** $N_2 = 1\,450 \times 90 / 180 = 725$ tr/min ; $C_2 = 0{,}96 \times 10 \times 2 = 19{,}2$ N·m ; $V = \pi \times 0{,}09 \times 1\,450 / 60 \approx 6{,}83$ m/s.
- **Interprétation.** La transmission divise la vitesse par 2 et multiplie le couple par presque 2 : la puissance, $C \omega$, ne fait que perdre 4 %.

## Les tensions de la courroie

La poulie motrice tire sur un brin, le **brin tendu** $T_1$, et relâche l'autre, le **brin mou** $T_2$. Seule leur différence crée un couple. La courroie ne transmet ce couple que par **adhérence** : la formule d'Euler fixe le rapport limite des tensions, avec $f$ le coefficient d'adhérence et $\theta$ l'angle d'enroulement sur la petite poulie, en radians.

$$C_1 = \left(T_1 - T_2\right) R_1 \qquad \frac{T_1}{T_2} \le e^{f \theta} \qquad \theta = \pi - 2 \arcsin \frac{d_2 - d_1}{2 \, a}$$

**Ce que cela représente.**

- **Données.** La même transmission, entraxe $a = 400$ mm, couple moteur 10 N·m, courroie plate, $f = 0{,}3$.
- **Méthode.** On calcule l'angle d'enroulement, puis le rapport limite, puis les deux tensions à partir de leur différence.
- **Résultat.** $\theta = \pi - 2 \arcsin(90 / 800) \approx 2{,}916$ rad, soit ≈ 167° ; $e^{0{,}3 \times 2{,}916} \approx 2{,}40$ ; $T_1 - T_2 = 10 / 0{,}045 \approx 222$ N, d'où $T_2 \approx 159$ N et $T_1 \approx 381$ N.
- **Interprétation.** Le brin mou doit garder au moins ≈ 159 N : c'est la **tension de pose** qui l'assure. Si la courroie se détend, elle patine.

![Tensions dans une courroie plate : la poulie motrice de 90 mm reçoit un couple de 10 N·m ; elle tire sur le brin du bas, le brin tendu, T₁ ≈ 381 N ; le brin du haut, le brin mou, garde T₂ ≈ 159 N ; la courroie enveloppe la petite poulie sur θ ≈ 167° ; C₁ = (T₁ − T₂) × R₁ et, à la limite du glissement, T₁ / T₂ = exp(f θ) ≈ 2,40 avec f = 0,3](img/pou-tensions.svg)

![Rapport des tensions T₁ / T₂ = exp(f θ) en fonction de l'angle d'enroulement θ, pour f = 0,2, 0,3 et 0,5 : à θ ≈ 167° et f = 0,3, le brin tendu peut tirer ≈ 2,40 fois le brin mou avant de glisser ; à 180°, ≈ 2,57 ; à 360°, ≈ 6,59 ; le rapport croît comme une exponentielle](img/pou-euler.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $P$ | poids de la charge, en N | moule de 400 kg : 3 924 N |
| $n$ | nombre de brins qui portent la moufle mobile | palan à 4 brins |
| $\eta$ | rendement d'une poulie | 0,96 |
| $L$, $h$ | corde tirée, hauteur de levage, en m | 6 m pour 1,5 m |
| $d_1$, $d_2$ | diamètres des poulies motrice et menée, en m | 90 mm et 180 mm |
| $N_1$, $N_2$ | vitesses de rotation, en tr/min | 1 450 et 725 tr/min |
| $T_1$, $T_2$ | tensions des brins tendu et mou, en N | ≈ 381 N et ≈ 159 N |
| $f$, $\theta$ | coefficient d'adhérence, angle d'enroulement en rad | 0,3 ; ≈ 2,916 rad |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Travail<br/>d'une force (1ère)"] --> N["Poulies, palans<br/>et courroies (BUT)"]
    R["Puissance et<br/>rendement (Tle)"] --> N
    C["Cinématique<br/>V = R ω (BUT)"] --> N
    S["Somme<br/>géométrique (maths)"] --> N
    N --> E["Bilans de puissance<br/>choix d'un moteur (BUT)"]
    click T href "travail-energie.md"
    click R href "puissance-rendement.md"
    click C href "../fil-2-mouvement/cinematique-point-solide.md"
    click S href "../../mathematiques/fil-1-linearite/suites-limites.md"
    click E href "energetique-bilans-puissance.md"
```

Le [travail d'une force](travail-energie.md) donne la règle d'or : la charge reçoit $P \times h$, la main fournit $F \times L$, et un palan idéal rend les deux égaux. Le cours [puissance et rendement](puissance-rendement.md) ajoute les pertes : on remonte vers le moteur en divisant par chaque rendement. La [cinématique](../fil-2-mouvement/cinematique-point-solide.md) fournit $V = R \, \omega$, qui donne le rapport d'une courroie ; en mathématiques, la même loi devient celle des [engrenages](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md), où l'on compte des dents au lieu de mesurer des diamètres.

Le cours suivant, [bilans de puissance et choix d'un moteur](energetique-bilans-puissance.md), reprend cette chaîne pour une machine complète, sur un cycle de travail.

# Exemple travaillé

**Un palan à 4 brins lève un moule de 400 kg de 1,5 m.** Ses poulies ont un rendement de 0,96 ; on prend $g = 9{,}81$ N/kg. On cherche l'effort à exercer, la longueur de corde tirée et le rendement du palan.

**Étape 1, le palan idéal.** Le poids vaut $P = 400 \times 9{,}81 = 3\,924$ N. Avec 4 brins :

$$F_{\text{idéal}} = \frac{3\,924}{4} = 981 \text{ N} \qquad L = 4 \times 1{,}5 = 6 \text{ m}$$

**Étape 2, le palan réel.** Les quatre brins portent $F \eta$, $F \eta^2$, $F \eta^3$ et $F \eta^4$ :

$$F = \frac{3\,924}{0{,}96 + 0{,}9216 + 0{,}8847 + 0{,}8493} \approx \frac{3\,924}{3{,}6157} \approx 1\,085 \text{ N}$$

**Étape 3, le bilan d'énergie.** La main fournit $1\,085{,}3 \times 6 \approx 6\,512$ J ; le moule reçoit $3\,924 \times 1{,}5 = 5\,886$ J. Le rendement vaut $5\,886 / 6\,512 \approx 0{,}904$, et $6\,512 - 5\,886 = 626$ J chauffent les axes et la corde.

![Palan à 4 brins qui lève un moule de 400 kg, poids 3 924 N, avec des poulies de rendement 0,96 : on tire F ≈ 1 085 N au lieu de 981 N ; les quatre brins portent ≈ 1 042 N, ≈ 1 000 N, ≈ 960 N et ≈ 922 N, dont la somme vaut 3 924 N ; pour monter de 1,5 m on tire 6 m de corde ; travail fourni ≈ 6 512 J, travail utile 5 886 J, rendement ≈ 0,904](img/pou-graphe-ex.svg)

**Sur le schéma.**

- **Les barres.** La tension baisse de 4 % à chaque poulie : ≈ 1 085 N sur le brin tiré, puis ≈ 1 042 N, ≈ 1 000 N, ≈ 960 N et ≈ 922 N.
- **La ligne pointillée.** Le palan idéal donnerait 981 N sur chaque brin.
- **Interprétation.** La somme des quatre brins redonne exactement le poids, 3 924 N : c'est l'équilibre de la moufle mobile.

# Pièges classiques

> **Piège classique** : compter les poulies au lieu des brins. Un palan à 2 poulies fixes et 2 poulies mobiles a 4 brins sur la moufle mobile, mais un palan à 2 poulies fixes et 1 mobile n'en a que 3 ou 2, selon l'endroit où la corde est attachée. On compte toujours les brins qui touchent la moufle mobile.

> **Piège n°2** : inverser le rapport de la courroie. $N_2 / N_1 = d_1 / d_2$ : la **grande** poulie tourne **lentement**. Avec 90 mm et 180 mm, la poulie menée tourne à 725 tr/min, pas à 2 900 tr/min. Le couple, lui, suit l'autre sens : il est presque doublé.

> **Piège n°3** : écrire $C = T_1 \times R$. Le brin mou tire en sens inverse : seul $T_1 - T_2$ crée un couple. Une courroie sans tension de pose aurait $T_2 = 0$, donc $T_1 = 0$ d'après Euler : elle ne transmettrait rien et patinerait.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un palan idéal à quatre brins

**Difficulté : 1/5**

**Énoncé.** Un opérateur lève un moteur de 200 kg de 1,5 m avec un palan à 4 brins porteurs. On suppose le palan idéal : poulies sans frottement, corde sans masse ; $g = 9{,}81$ N/kg.

1. Calculer l'effort que l'opérateur exerce sur la corde.
2. Quelle longueur de corde doit-il tirer ?
3. Vérifier que le travail de l'opérateur est égal au travail nécessaire pour lever la charge.

**Solution**

1. **Effort.** $P = 200 \times 9{,}81 = 1962$ N, partagé entre 4 brins : $F = 1962 / 4 = 490{,}5$ N.
2. **Corde.** Chaque brin raccourcit de 1,5 m : $L = 4 \times 1{,}5 = 6$ m.
3. **Travail.** $490{,}5 \times 6 = 2943$ J et $1962 \times 1{,}5 = 2943$ J : le palan divise l'effort, pas le travail.

::: demonstration

**Données.** $m = 200$ kg ; $h = 1{,}5$ m ; $n = 4$ brins ; palan idéal ; $g = 9{,}81$ N/kg.

**On cherche.** L'effort $F$, la longueur tirée $L$, puis les deux travaux.

**Raisonnement.** Démonstration directe : à l'équilibre, la moufle est tenue par 4 brins de même tension ; la longueur tirée vient de la géométrie, et on compare les deux travaux.

**Étape 1, effort.** Sur la moufle, les 4 tensions $F$ équilibrent le poids :

$$4 \, F = m \, g \qquad F = \frac{200 \times 9{,}81}{4} = 490{,}5 \text{ N}$$

**Étape 2, longueur.** Quand la charge monte de $h$, chacun des 4 brins raccourcit de $h$ :

$$L = n \, h = 4 \times 1{,}5 = 6 \text{ m}$$

**Étape 3, travaux.**

$$F \times L = 490{,}5 \times 6 = 2943 \text{ J} \qquad m \, g \, h = 1962 \times 1{,}5 = 2943 \text{ J}$$

**Conclusion.** L'opérateur tire 490,5 N sur 6 m ; il fournit 2943 J, exactement le travail de levage.

:::

```python run
LOAD_KG = 200
GRAVITY = 9.81            # N/kg
LIFT_M = 1.5
ROPE_FALLS = 4            # brins porteurs


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = LOAD_KG * GRAVITY
pull = weight / ROPE_FALLS
rope_length = ROPE_FALLS * LIFT_M
print(f"effort : {fr(pull)} N ; corde tirée : {fr(rope_length)} m")
print(f"travail de l'opérateur : {fr(pull * rope_length, 0)} J ; travail de levage : {fr(weight * LIFT_M, 0)} J")
```

![Exercice 1 : palan idéal à 4 brins portant un moteur de 200 kg (1962 N) ; chaque brin tire 490,5 N ; pour lever de 1,5 m, l'opérateur tire 6 m de corde ; 490,5 × 6 = 1962 × 1,5 = 2943 J](img/pou-quatre-brins.svg)

**Sur le schéma.**

- **Les quatre brins.** Ils portent chacun le quart du poids, 490,5 N.
- **La corde tirée.** L'opérateur en tire 6 m pour une montée de 1,5 m.
- **Interprétation.** Ce que l'on gagne en effort, on le perd en longueur : le travail reste 2943 J.

## Exercice 2 — Compter les brins

**Difficulté : 2/5**

Un opérateur doit lever une caisse de 600 N de 0,5 m. Il dispose de quatre palans à 1, 2, 3 et 4 brins, dont les poulies ont un rendement de 0,96. La norme d'ergonomie de l'atelier limite l'effort de traction à 250 N.

1. Calculer, pour chaque palan, l'effort idéal et la longueur de corde à tirer.
2. Calculer l'effort réel pour chaque palan.
3. Quel est le plus petit palan qui respecte la limite de 250 N ?

**Solution**

1. Effort idéal $600 / n$ : 600 N, 300 N, 200 N et 150 N ; corde $n \times 0{,}5$ : 0,5 m, 1 m, 1,5 m et 2 m.

2. $F = 600 / (\eta + \cdots + \eta^n)$ : 625 N, ≈ 319 N, ≈ 217 N et ≈ 166 N.

3. À 2 brins, ≈ 319 N dépassent la limite ; à 3 brins, ≈ 217 N la respectent. Il faut le palan à 3 brins. Le rendement compte : le palan à 2 brins demandait déjà 300 N en idéal, et il en demande ≈ 319 N en réel.

::: demonstration

**Données.** $P = 600$ N ; $h = 0{,}5$ m ; $\eta = 0{,}96$ ; limite 250 N.

:::: calcul Efforts idéaux et longueurs de corde
- [3] Le palan idéal divise la charge et multiplie la course par le nombre de brins :

  $$F_{\text{idéal}} = \frac{P}{n} \qquad L = n \, h$$

- [4] $n = 1$ : 600 N, 0,5 m ; $n = 2$ : 300 N, 1 m ; $n = 3$ : 200 N, 1,5 m ; $n = 4$ : 150 N, 2 m.
- [1] Les efforts idéaux valent 600, 300, 200 et 150 N.

::::

:::: calcul Efforts réels
- [3] Les n brins portent $F \eta$, …, $F \eta^n$, dont la somme équilibre la charge :

  $$F = \frac{P}{\eta + \eta^2 + \cdots + \eta^n}$$

- [4] Sommes : 0,96 ; 1,8816 ; ≈ 2,7663 ; ≈ 3,6157. Efforts : $600 / 0{,}96 = 625$ N ; $600 / 1{,}8816 \approx 319$ N ; $600 / 2{,}7663 \approx 217$ N ; $600 / 3{,}6157 \approx 166$ N.
- [2] Avec $\eta = 1$, chaque somme vaut n, et on retrouve les efforts idéaux.
- [1] Les efforts réels valent 625, ≈ 319, ≈ 217 et ≈ 166 N.

::::

**Conclusion.** Le palan à 2 brins demande ≈ 319 N, au-dessus de 250 N ; le palan à 3 brins demande ≈ 217 N : c'est le plus petit qui convient.

:::

```python run
charge, hauteur, eta, limite = 600, 0.5, 0.96, 250     # N, m, sans unité, N

for brins in range(1, 5):
    somme = sum(eta**k for k in range(1, brins + 1))
    reel = charge / somme
    verdict = "convient" if reel <= limite else "trop dur"
    print(f"{brins} brin(s) : idéal {charge / brins:.0f} N, réel {reel:.0f} N, corde {brins * hauteur} m, {verdict}")
```

![Effort à exercer pour lever 600 N avec 1, 2, 3 ou 4 brins : idéal 600, 300, 200 et 150 N ; avec des poulies à 0,96, réel 625, ≈ 319, ≈ 217 et ≈ 166 N ; l'opérateur ne doit pas dépasser 250 N : il faut au moins 3 brins](img/pou-graphe-ex1.svg)

**Sur le graphe.**

- **Les barres bleues.** L'effort idéal est divisé par le nombre de brins.
- **Les barres orange.** Le frottement des poulies ajoute d'environ 4 % à environ 11 % à l'effort.
- **La ligne rouge.** Seuls les palans à 3 et 4 brins passent sous 250 N.

## Exercice 3 — La courroie de la perceuse à colonne

**Difficulté : 3/5**

Le moteur d'une perceuse à colonne fournit 1 500 W à 1 450 tr/min. Sa poulie de 80 mm entraîne, par une courroie plate, la poulie de broche de 200 mm ; l'entraxe vaut 400 mm. La courroie a un rendement de 0,96 et un coefficient d'adhérence $f = 0{,}3$.

1. Calculer la vitesse de la broche et la vitesse de la courroie.
2. Calculer le couple moteur, la puissance et le couple reçus par la broche.
3. Calculer l'angle d'enroulement sur la petite poulie, puis les tensions $T_1$ et $T_2$ à la limite du glissement.

**Solution**

1. $N_2 = 1\,450 \times 80 / 200 = 580$ tr/min ; $V = \pi \times 0{,}08 \times 1\,450 / 60 \approx 6{,}07$ m/s.

2. $\omega_1 = 1\,450 \times 2\pi / 60 \approx 151{,}8$ rad/s, $C_1 = 1\,500 / 151{,}8 \approx 9{,}88$ N·m ; $P_2 = 0{,}96 \times 1\,500 = 1\,440$ W ; $\omega_2 \approx 60{,}7$ rad/s, $C_2 = 1\,440 / 60{,}7 \approx 23{,}7$ N·m.

3. $\theta = \pi - 2 \arcsin(120 / 800) \approx 2{,}840$ rad, soit ≈ 162,7° ; $e^{0{,}3 \, \theta} \approx 2{,}345$ ; $T_1 - T_2 = 9{,}88 / 0{,}04 \approx 247$ N ; $T_2 \approx 184$ N et $T_1 \approx 431$ N.

::: demonstration

**Données.** $P_1 = 1\,500$ W ; $N_1 = 1\,450$ tr/min ; $d_1 = 0{,}08$ m ; $d_2 = 0{,}2$ m ; $a = 0{,}4$ m ; $\eta_c = 0{,}96$ ; $f = 0{,}3$.

:::: calcul Vitesses
- [3] La courroie a la même vitesse sur les deux poulies :

  $$\frac{N_2}{N_1} = \frac{d_1}{d_2} \qquad V = \frac{\pi \, d_1 \, N_1}{60}$$

- [4] $N_2 = 1\,450 \times 0{,}08 / 0{,}2 = 580$ tr/min ; $V = \pi \times 0{,}08 \times 1\,450 / 60 \approx 6{,}07$ m/s.
- [1] La broche tourne à 580 tr/min ; la courroie avance à ≈ 6,07 m/s.

::::

:::: calcul Couples et puissance
- [3] La puissance est le couple fois la vitesse angulaire, et la courroie en garde la fraction $\eta_c$ :

  $$C_1 = \frac{P_1}{\omega_1} \qquad P_2 = \eta_c \, P_1 \qquad C_2 = \frac{P_2}{\omega_2}$$

- [4] $C_1 = 1\,500 / 151{,}84 \approx 9{,}88$ N·m ; $P_2 = 0{,}96 \times 1\,500 = 1\,440$ W ; $C_2 = 1\,440 / 60{,}74 \approx 23{,}7$ N·m.
- [2] $C_2 = \eta_c \, C_1 \, d_2 / d_1 = 0{,}96 \times 9{,}88 \times 2{,}5 \approx 23{,}7$ N·m : les deux chemins donnent le même couple.
- [1] La broche reçoit 1 440 W et ≈ 23,7 N·m.

::::

:::: calcul Tensions à la limite du glissement
- [3] On calcule l'angle d'enroulement, puis on résout le système formé par le couple et la formule d'Euler :

  $$\theta = \pi - 2 \arcsin \frac{d_2 - d_1}{2 \, a} \qquad T_1 - T_2 = \frac{C_1}{R_1} \qquad T_2 = \frac{T_1 - T_2}{e^{f \theta} - 1}$$

- [4] $\theta = \pi - 2 \arcsin(0{,}15) \approx 2{,}840$ rad ; $e^{0{,}3 \, \theta} \approx 2{,}345$ ; $T_1 - T_2 = 9{,}88 / 0{,}04 \approx 247$ N ; $T_2 = 247 / 1{,}345 \approx 184$ N ; $T_1 = 184 + 247 = 431$ N.
- [1] À la limite du glissement, le brin tendu tire ≈ 431 N et le brin mou ≈ 184 N.

::::

**Conclusion.** La broche tourne à 580 tr/min avec ≈ 23,7 N·m ; la courroie doit être posée pour que le brin mou garde au moins ≈ 184 N, sinon elle patine.

:::

```python run
from math import pi, asin, exp

puissance, n1, d1, d2, entraxe = 1500, 1450, 0.08, 0.2, 0.4    # W, tr/min, m, m, m
eta_c, f = 0.96, 0.3

n2 = n1 * d1 / d2
w1, w2 = n1 * 2 * pi / 60, n2 * 2 * pi / 60
c1 = puissance / w1
c2 = eta_c * puissance / w2
theta = pi - 2 * asin((d2 - d1) / (2 * entraxe))
difference = c1 / (d1 / 2)
t2 = difference / (exp(f * theta) - 1)
print(f"N2 = {n2:.0f} tr/min, V = {pi * d1 * n1 / 60:.2f} m/s, C1 = {c1:.2f} N·m, C2 = {c2:.1f} N·m")
print(f"theta = {theta:.3f} rad, T1 = {t2 + difference:.0f} N, T2 = {t2:.0f} N")
```

![Transmission de la perceuse à colonne : poulie motrice de 80 mm à 1 450 tr/min, poulie menée de 200 mm à 580 tr/min, entraxe 400 mm ; la courroie enveloppe la petite poulie sur ≈ 162,7° ; le moteur fournit 1 500 W et C₁ ≈ 9,88 N·m ; le brin tendu tire T₁ ≈ 431 N, le brin mou T₂ ≈ 184 N, T₁ − T₂ ≈ 247 N ; la broche reçoit 1 440 W et C₂ ≈ 23,7 N·m](img/pou-graphe-ex2.svg)

**Sur le schéma.**

- **Le brin du bas.** Le moteur tourne dans le sens horaire : il tire sur le brin du bas, qui devient le brin tendu.
- **L'arc vert.** La courroie n'enveloppe que ≈ 162,7° de la petite poulie : c'est elle qui glisserait la première.
- **Interprétation.** Un entraxe plus grand ou un galet tendeur augmentent θ, donc le couple transmissible.

## Exercice 4 — Une transmission par courroie qui double le couple

**Difficulté : 3/5**

**Énoncé.** Un moteur de 3 kW tourne à 1450 tr/min. Sa poulie de 125 mm entraîne, par une courroie trapézoïdale de rendement 0,96, une poulie menée de 250 mm.

1. Calculer la fréquence de rotation de la poulie menée.
2. Calculer la vitesse linéaire de la courroie.
3. Calculer le couple sur l'arbre moteur, puis sur l'arbre mené.

**Solution**

1. **Fréquence.** $N_2 = 1450 \times 125 / 250 = 725$ tr/min.
2. **Courroie.** $v = \pi \, d_1 \, N_1 / 60 = \pi \times 0{,}125 \times 1450 / 60 \approx 9{,}49$ m/s.
3. **Couples.** $C_1 = 3000 / \omega_1 \approx 19{,}8$ N·m ; $C_2 = 0{,}96 \times 3000 / \omega_2 \approx 37{,}9$ N·m : le couple double presque, la vitesse est divisée par 2.

::: demonstration

**Données.** $P_1 = 3$ kW ; $N_1 = 1450$ tr/min ; $d_1 = 125$ mm ; $d_2 = 250$ mm ; $\eta = 0{,}96$.

**On cherche.** $N_2$, la vitesse de la courroie et les couples $C_1$ et $C_2$.

**Raisonnement.** Démonstration directe : la courroie, sans glissement, impose la même vitesse linéaire aux deux poulies ; la puissance de sortie vaut celle d'entrée multipliée par le rendement, et $P = C \, \omega$ donne les couples.

**Étape 1, rapport de transmission.** Même vitesse de courroie sur les deux poulies : $\pi \, d_1 \, N_1 = \pi \, d_2 \, N_2$, d'où :

$$N_2 = N_1 \, \frac{d_1}{d_2} = 1450 \times \frac{125}{250} = 725 \text{ tr/min}$$

**Étape 2, vitesse de la courroie.**

$$v = \frac{\pi \, d_1 \, N_1}{60} = \frac{\pi \times 0{,}125 \times 1450}{60} \approx 9{,}49 \text{ m/s}$$

**Étape 3, couple moteur.** $\omega_1 = 2 \pi \times 1450 / 60 \approx 151{,}8$ rad/s :

$$C_1 = \frac{P_1}{\omega_1} \approx \frac{3000}{151{,}8} \approx 19{,}8 \text{ N·m}$$

**Étape 4, couple mené.** $P_2 = 0{,}96 \times 3000 = 2880$ W et $\omega_2 = 2 \pi \times 725 / 60 \approx 75{,}9$ rad/s :

$$C_2 = \frac{P_2}{\omega_2} \approx \frac{2880}{75{,}9} \approx 37{,}9 \text{ N·m}$$

**Conclusion.** La poulie menée tourne à 725 tr/min avec 37,9 N·m, contre 19,8 N·m sur l'arbre moteur ; la courroie défile à 9,49 m/s.

:::

```python run
from math import pi

MOTOR_POWER_W = 3000
MOTOR_RPM = 1450
DRIVER_DIAMETER_M = 0.125
DRIVEN_DIAMETER_M = 0.250
BELT_EFFICIENCY = 0.96
SECONDS_PER_MINUTE = 60


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


def omega(rpm):
    return 2 * pi * rpm / SECONDS_PER_MINUTE


driven_rpm = MOTOR_RPM * DRIVER_DIAMETER_M / DRIVEN_DIAMETER_M
belt_speed = pi * DRIVER_DIAMETER_M * MOTOR_RPM / SECONDS_PER_MINUTE
motor_torque = MOTOR_POWER_W / omega(MOTOR_RPM)
driven_torque = BELT_EFFICIENCY * MOTOR_POWER_W / omega(driven_rpm)
print(f"poulie menée : {fr(driven_rpm, 0)} tr/min ; courroie : {fr(belt_speed, 2)} m/s")
print(f"couple moteur : {fr(motor_torque)} N·m ; couple mené : {fr(driven_torque)} N·m")
```

![Exercice 4 : courroie entre une poulie motrice de 125 mm à 1450 tr/min (couple ≈ 19,8 N·m) et une poulie menée de 250 mm à 725 tr/min (couple ≈ 37,9 N·m) ; courroie à ≈ 9,49 m/s ; rendement 0,96](img/pou-reduction.svg)

**Sur le schéma.**

- **Petite poulie.** Elle tourne vite, 1450 tr/min, avec un petit couple, 19,8 N·m.
- **Grande poulie.** Deux fois plus grande, elle tourne deux fois moins vite, avec presque deux fois plus de couple.
- **Interprétation.** Sans le rendement de 0,96, le couple doublerait exactement ; les pertes de la courroie en prennent 4 %.

## Exercice 5 — Le rendement d'un palan réel

**Difficulté : 4/5**

**Énoncé.** Un palan à 4 brins lève une charge de 300 kg à 0,05 m/s. Chaque poulie a un rendement de 0,95 : la tension d'un brin vaut 0,95 fois celle du brin qui la précède, du côté de l'opérateur ; $g = 9{,}81$ N/kg.

1. Le brin tiré a une tension $F$. Exprimer les tensions des 4 brins porteurs en fonction de $F$.
2. En déduire l'effort $F$ et le comparer à l'effort du palan idéal.
3. Calculer le rendement du palan, puis vérifier par un bilan de puissance.

**Solution**

1. **Tensions.** $0{,}95 \, F$, $0{,}95^2 \, F$, $0{,}95^3 \, F$ et $0{,}95^4 \, F$.
2. **Effort.** Leur somme équilibre le poids : $F \times 3{,}524 = 2943$, d'où $F \approx 835$ N, contre 735,75 N pour le palan idéal.
3. **Rendement.** $\eta = 3{,}524 / 4 \approx 0{,}881$. Puissance fournie : $835 \times 0{,}2 \approx 167$ W ; puissance utile : $2943 \times 0{,}05 \approx 147$ W ; $147 / 167 \approx 0{,}881$.

::: demonstration

**Données.** $m = 300$ kg ; $v = 0{,}05$ m/s ; $n = 4$ brins ; rendement par poulie $\eta_p = 0{,}95$ ; $g = 9{,}81$ N/kg.

**On cherche.** L'effort $F$ et le rendement du palan.

**Raisonnement.** Démonstration directe : on suit la tension de poulie en poulie, on écrit l'équilibre de la moufle, puis on compare puissance utile et puissance fournie.

**Étape 1, tensions.** Chaque poulie multiplie la tension par 0,95 : les brins porteurs ont pour tensions $\eta_p \, F$, $\eta_p^2 \, F$, $\eta_p^3 \, F$ et $\eta_p^4 \, F$.

**Étape 2, équilibre de la moufle.**

$$F \, (\eta_p + \eta_p^2 + \eta_p^3 + \eta_p^4) = m \, g$$

La somme vaut $0{,}95 + 0{,}9025 + 0{,}857 + 0{,}815 \approx 3{,}524$ :

$$F \approx \frac{2943}{3{,}524} \approx 835 \text{ N}$$

**Étape 3, rendement.** Le palan idéal demanderait $2943 / 4 = 735{,}75$ N. Le rendement est le rapport des deux efforts pour une même longueur tirée :

$$\eta = \frac{735{,}75}{835} = \frac{3{,}524}{4} \approx 0{,}881$$

**Étape 4, bilan de puissance.** La corde défile à $4 \times 0{,}05 = 0{,}2$ m/s :

$$P_{\text{fournie}} = 835 \times 0{,}2 \approx 167 \text{ W} \qquad P_u = 2943 \times 0{,}05 \approx 147{,}2 \text{ W} \qquad \frac{147{,}2}{167} \approx 0{,}881$$

**Conclusion.** Il faut tirer 835 N au lieu de 735,75 N ; le palan a un rendement de 0,881.

:::

```python run
LOAD_KG = 300
GRAVITY = 9.81            # N/kg
LIFT_SPEED = 0.05         # m/s
ROPE_FALLS = 4
PULLEY_EFFICIENCY = 0.95


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = LOAD_KG * GRAVITY
factors = [PULLEY_EFFICIENCY ** k for k in range(1, ROPE_FALLS + 1)]
pull = weight / sum(factors)
ideal_pull = weight / ROPE_FALLS
efficiency = sum(factors) / ROPE_FALLS
print("tensions des brins : " + " ; ".join(f"{fr(k * pull, 0)} N" for k in factors))
print(f"effort réel : {fr(pull)} N ; effort idéal : {fr(ideal_pull, 2)} N ; rendement : {fr(efficiency, 3)}")
supplied = pull * ROPE_FALLS * LIFT_SPEED
useful = weight * LIFT_SPEED
print(f"puissance fournie : {fr(supplied)} W ; utile : {fr(useful)} W ; rapport : {fr(useful / supplied, 3)}")
```

![Exercice 5 : tensions des 4 brins porteurs d'un palan réel, rendement 0,95 par poulie, effort F ≈ 835 N ; brins à ≈ 793, 754, 716 et 680 N, dont la somme équilibre 2943 N ; palan idéal à 735,75 N par brin ; rendement ≈ 0,881](img/pou-palan-reel.svg)

**Sur le graphe.**

- **Barres bleues.** Les tensions des brins porteurs diminuent de 5 % d'une poulie à la suivante.
- **Ligne grise.** Le palan idéal aurait 4 brins égaux à 735,75 N.
- **Interprétation.** Plus on ajoute de brins, plus le dernier porte peu : au-delà d'un certain nombre, un brin de plus ne réduit presque plus l'effort.

## Exercice 6 — Le palan électrique de l'atelier

**Difficulté : 4/5**

L'atelier installe un palan électrique pour lever des moules de 500 kg à 6 m/min. Un motoréducteur, de rendement 0,90, sort à 75 tr/min. Une courroie, de rendement 0,96, relie sa poulie de 100 mm à une poulie calée sur le tambour de Ø 160 mm. Le câble passe sur une poulie de renvoi, puis forme un palan à 2 brins ; chaque poulie a un rendement de 0,96. On prend $g = 9{,}81$ N/kg.

![Palan électrique de l'atelier : un motoréducteur tourne à 75 tr/min, rendement 0,90 ; une courroie relie sa poulie de 100 mm à la poulie menée, de diamètre d₂ à choisir, calée sur le tambour de Ø 160 mm ; le câble part du tambour, passe sur une poulie de renvoi fixée à la poutre, descend à la moufle mobile puis remonte à un point fixe : 2 brins portent le moule de 500 kg, qui doit monter à 6 m/min](img/pou-montage.svg)

1. Calculer l'effort dans le câble à l'enroulement sur le tambour et la vitesse du câble.
2. Calculer la vitesse de rotation et le couple du tambour. Choisir le diamètre de la poulie menée parmi les diamètres normalisés 280, 315 et 355 mm, puis recalculer la vitesse de levage.
3. Calculer la puissance absorbée par le moteur. Choisir le moteur entre 0,55 kW et 0,75 kW.

**Solution**

1. $P = 500 \times 9{,}81 = 4\,905$ N ; les deux brins passent sur 2 poulies (le renvoi et la moufle) : $F = 4\,905 / (0{,}96 + 0{,}9216) \approx 2\,607$ N. Le câble va 2 fois plus vite que la charge : $2 \times 0{,}1 = 0{,}2$ m/s.

2. $\omega = 0{,}2 / 0{,}08 = 2{,}5$ rad/s, soit ≈ 23,9 tr/min ; $C = 2\,606{,}8 \times 0{,}08 \approx 208{,}5$ N·m. Il faudrait $d_2 = 100 \times 75 / 23{,}87 \approx 314$ mm : on prend 315 mm. Le tambour tourne alors à ≈ 23,81 tr/min, et la charge monte à ≈ 5,98 m/min.

3. Au tambour : $2\,607 \times 0{,}1995 \approx 520$ W ; au moteur : $520 / (0{,}96 \times 0{,}90) \approx 602$ W. Le moteur de 0,55 kW est trop faible : on prend 0,75 kW. La charge reçoit $4\,905 \times 0{,}0997 \approx 489$ W ; le rendement global vaut $0{,}90 \times 0{,}96 \times 0{,}9408 \approx 0{,}813$, le dernier facteur étant celui du palan, $1{,}8816 / 2$.

::: demonstration

**Données.** $m = 500$ kg ; $v = 0{,}1$ m/s ; $n = 2$ brins ; $\eta = 0{,}96$ par poulie ; $D = 0{,}16$ m ; $N_1 = 75$ tr/min ; $d_1 = 0{,}1$ m ; $\eta_c = 0{,}96$ ; $\eta_r = 0{,}90$.

:::: calcul Effort et vitesse du câble
- [3] Le câble passe sur 2 poulies avant d'atteindre les deux brins, et il raccourcit de n fois la montée de la charge :

  $$F = \frac{m \, g}{\eta + \eta^2} \qquad v_{\text{câble}} = n \, v$$

- [4] $F = 4\,905 / 1{,}8816 \approx 2\,607$ N ; $v_{\text{câble}} = 2 \times 0{,}1 = 0{,}2$ m/s.
- [1] Le câble tire ≈ 2 607 N à 0,2 m/s.

::::

:::: calcul Tambour et poulie menée
- [3] La vitesse du câble est celle de la surface du tambour, et la courroie impose $N_2 / N_1 = d_1 / d_2$ :

  $$\omega = \frac{v_{\text{câble}}}{R} \qquad C = F \, R \qquad d_2 = d_1 \, \frac{N_1}{N_2}$$

- [4] $\omega = 0{,}2 / 0{,}08 = 2{,}5$ rad/s, soit $2{,}5 \times 60 / (2\pi) \approx 23{,}87$ tr/min ; $C = 2\,606{,}8 \times 0{,}08 \approx 208{,}5$ N·m ; $d_2 = 0{,}1 \times 75 / 23{,}87 \approx 0{,}314$ m.
- [2] Avec 315 mm : $N_2 = 75 \times 100 / 315 \approx 23{,}81$ tr/min, $v_{\text{câble}} = 23{,}81 \times 2\pi / 60 \times 0{,}08 \approx 0{,}1995$ m/s, et la charge monte à $\approx 0{,}0997$ m/s, soit ≈ 5,98 m/min.
- [1] On choisit la poulie de 315 mm ; la charge monte à ≈ 5,98 m/min.

::::

:::: calcul Puissance du moteur
- [3] On remonte la chaîne en divisant par chaque rendement :

  $$P_{\text{tambour}} = F \, v_{\text{câble}} \qquad P_{\text{moteur}} = \frac{P_{\text{tambour}}}{\eta_c \, \eta_r}$$

- [4] $P_{\text{tambour}} = 2\,607 \times 0{,}1995 \approx 520$ W ; $P_{\text{moteur}} = 520 / (0{,}96 \times 0{,}90) \approx 602$ W.
- [2] Utile : $4\,905 \times 0{,}0997 \approx 489$ W ; le rendement global vaut $0{,}90 \times 0{,}96 \times 0{,}9408 \approx 0{,}813$, et $0{,}813 \times 602 \approx 489$ W : le bilan est fermé.
- [1] Le moteur absorbe ≈ 602 W : on choisit 0,75 kW.

::::

**Conclusion.** Le câble tire ≈ 2 607 N ; une poulie menée de 315 mm donne ≈ 5,98 m/min ; le moteur doit fournir ≈ 602 W, donc on installe le moteur de 0,75 kW.

:::

```python run
from math import pi

masse, vitesse, g = 500, 0.1, 9.81            # kg, m/s, N/kg
eta_poulie, eta_courroie, eta_reducteur = 0.96, 0.96, 0.90
rayon_tambour, n1, d1, d2 = 0.08, 75, 0.1, 0.315   # m, tr/min, m, m

effort = masse * g / (eta_poulie + eta_poulie**2)
n_ideal = 2 * vitesse / rayon_tambour * 60 / (2 * pi)
n2 = n1 * d1 / d2
v_cable = n2 * 2 * pi / 60 * rayon_tambour
moteur = effort * v_cable / (eta_courroie * eta_reducteur)
print(f"F = {effort:.0f} N, C = {effort * rayon_tambour:.1f} N·m, d2 idéal = {1000 * d1 * n1 / n_ideal:.0f} mm")
print(f"levage {60 * v_cable / 2:.2f} m/min, moteur {moteur:.0f} W, rendement {masse * g * v_cable / 2 / moteur:.3f}")
```

![Flux de puissance du palan électrique : le moteur fournit ≈ 602 W ; le réducteur en perd ≈ 60 W, il reste ≈ 542 W ; la courroie en perd ≈ 22 W, il reste ≈ 520 W au tambour ; le palan en perd ≈ 31 W ; ≈ 489 W lèvent le moule de 500 kg à ≈ 5,98 m/min ; rendement global ≈ 0,813](img/pou-graphe-ex3.svg)

**Sur le schéma.**

- **La bande bleue.** De ≈ 602 W au moteur, ≈ 489 W arrivent au moule.
- **La plus grosse perte.** Le réducteur perd ≈ 60 W, plus que la courroie et le palan réunis.
- **Interprétation.** Le moteur de 0,55 kW serait surchargé d'environ 9 % ; celui de 0,75 kW fournit environ 25 % de plus que les ≈ 602 W nécessaires, une marge pour les démarrages.

## Exercice 7 — La tension de pose d'une courroie plate (exercice pivot : éviter le patinage)

**Difficulté : 5/5**

**Énoncé.** Une courroie plate relie une poulie motrice de diamètre 100 mm à une poulie menée de diamètre 300 mm. Elle doit transmettre un couple de 15 N·m sur la petite poulie. Le coefficient de frottement entre la courroie et les poulies vaut $f = 0{,}3$. Le bureau d'études hésite entre deux entraxes, 500 mm et 350 mm. À la limite du patinage, les tensions des brins tendu et mou vérifient $T_1 / T_2 = e^{f \theta}$, où $\theta$ est l'angle d'enroulement sur la petite poulie, en radians. On règle la courroie par sa tension de pose $T_0 = (T_1 + T_2) / 2$.

![Exercice 7 : courroie plate ouverte entre une poulie de 100 mm et une poulie de 300 mm, entraxe e ; l'angle d'enroulement θ sur la petite poulie vaut π − 2β, avec sin β = (R₂ − R₁) / e ; brin tendu T₁ et brin mou T₂](img/pou-enroulement.svg)

**Rappel.** [Dans un triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md), si l'on connaît le sinus d'un angle aigu, la touche $\sin^{-1}$ de la calculatrice donne cet angle.

**Rappel.** [La fonction exponentielle](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) est strictement croissante : un angle d'enroulement plus petit donne un rapport $e^{f \theta}$ plus petit.

1. Montrer que l'angle d'enroulement sur la petite poulie vaut $\theta = \pi - 2 \beta$, avec $\sin \beta = (R_2 - R_1) / e$. Le calculer pour les deux entraxes.
2. Calculer la différence des tensions $T_1 - T_2$ imposée par le couple.
3. Pour chaque entraxe, calculer $T_1$ et $T_2$ à la limite du patinage, puis la tension de pose minimale.
4. Choisir l'entraxe et la tension de pose.

**Solution**

1. **Angle.** Pour 500 mm : $\sin \beta = 0{,}1 / 0{,}5 = 0{,}2$, $\beta \approx 0{,}201$ rad, $\theta \approx 2{,}739$ rad (≈ 156,9°). Pour 350 mm : $\beta \approx 0{,}290$ rad, $\theta \approx 2{,}562$ rad (≈ 146,8°).
2. **Couple.** $C = (T_1 - T_2) \, R_1$, donc $T_1 - T_2 = 15 / 0{,}05 = 300$ N.
3. **Tensions.** À 500 mm, $e^{0{,}3 \times 2{,}739} \approx 2{,}274$ : $T_2 \approx 300 / 1{,}274 \approx 235$ N, $T_1 \approx 535$ N, $T_0 \approx 385$ N. À 350 mm, $e^{f \theta} \approx 2{,}157$ : $T_2 \approx 259$ N, $T_1 \approx 559$ N, $T_0 \approx 409$ N.
4. **Choix.** L'entraxe de 500 mm enroule mieux la courroie : il demande une tension de pose plus faible, donc moins d'effort sur les roulements.

**Décision : retenir l'entraxe de 500 mm et régler la tension de pose à 385 N au moins ; à 350 mm, il faudrait 409 N, et des paliers plus chargés.**

::: demonstration

**Données.** $R_1 = 0{,}05$ m ; $R_2 = 0{,}15$ m ; $C = 15$ N·m sur la petite poulie ; $f = 0{,}3$ ; entraxes $e = 0{,}5$ m ou $0{,}35$ m ; à la limite, $T_1 = T_2 \, e^{f \theta}$.

**On cherche.** L'angle d'enroulement, les tensions et la tension de pose minimale pour chaque entraxe.

**Raisonnement.** Démonstration directe : un triangle rectangle donne l'inclinaison $\beta$ des brins ; on en déduit $\theta$, puis on résout le système formé par la relation du couple et la limite d'adhérence.

**Étape 1, géométrie.** Le brin est tangent aux deux poulies. En le translatant de $R_1$ vers le centre de la grande poulie, on forme un triangle rectangle d'hypoténuse $e$ et de côté opposé $R_2 - R_1$ : $\sin \beta = (R_2 - R_1) / e$. Chaque brin est incliné de $\beta$ : la petite poulie perd $2 \beta$ d'enroulement par rapport à un demi-tour, d'où $\theta = \pi - 2 \beta$.

$$\beta = \sin^{-1}(0{,}2) \approx 0{,}2014 \text{ rad} \qquad \theta \approx \pi - 0{,}4027 \approx 2{,}739 \text{ rad}$$

Pour $e = 0{,}35$ m : $\beta = \sin^{-1}(0{,}1 / 0{,}35) \approx 0{,}2898$ rad et $\theta \approx 2{,}562$ rad.

**Étape 2, couple.** Le couple transmis vient de la différence des tensions :

$$T_1 - T_2 = \frac{C}{R_1} = \frac{15}{0{,}05} = 300 \text{ N}$$

**Étape 3, limite d'adhérence.** On remplace $T_1$ par $T_2 \, e^{f \theta}$ dans l'étape 2, puis on factorise $T_2$ :

$$T_2 \, (e^{f \theta} - 1) = 300 \qquad T_2 = \frac{300}{e^{f \theta} - 1}$$

À 500 mm, $e^{0{,}3 \times 2{,}739} \approx 2{,}274$ :

$$T_2 \approx \frac{300}{1{,}274} \approx 235{,}4 \text{ N} \qquad T_1 \approx 535{,}4 \text{ N} \qquad T_0 \approx \frac{535{,}4 + 235{,}4}{2} \approx 385{,}4 \text{ N}$$

**Étape 4, entraxe de 350 mm.** $e^{0{,}3 \times 2{,}562} \approx 2{,}157$, d'où $T_2 \approx 259{,}3$ N, $T_1 \approx 559{,}3$ N et $T_0 \approx 409{,}3$ N.

**Conclusion.** Un entraxe plus grand augmente l'enroulement et le rapport $e^{f \theta}$ : la tension de pose minimale passe de 409 N à 385 N.

:::

```python run
from math import asin, degrees, exp, pi

SMALL_RADIUS_M = 0.05
LARGE_RADIUS_M = 0.15
TORQUE_NM = 15
FRICTION = 0.3
CENTRE_DISTANCES_M = (0.50, 0.35)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


tension_difference = TORQUE_NM / SMALL_RADIUS_M
print(f"T1 − T2 = {fr(tension_difference, 0)} N")
for centre_distance in CENTRE_DISTANCES_M:
    beta = asin((LARGE_RADIUS_M - SMALL_RADIUS_M) / centre_distance)
    wrap = pi - 2 * beta
    ratio = exp(FRICTION * wrap)
    slack = tension_difference / (ratio - 1)
    tight = slack + tension_difference
    print(f"entraxe {fr(centre_distance * 1000, 0)} mm : θ = {fr(wrap, 3)} rad ({fr(degrees(wrap))}°), "
          f"e^(fθ) = {fr(ratio, 3)}, T1 = {fr(tight)} N, T2 = {fr(slack)} N, T0 = {fr((tight + slack) / 2)} N")
```

![Exercice 7 : tension de pose minimale en fonction de l'entraxe, de 250 à 800 mm, pour transmettre 15 N·m avec f = 0,3 ; ≈ 409 N à 350 mm et ≈ 385 N à 500 mm ; la tension baisse quand l'entraxe augmente, car l'angle d'enroulement grandit](img/pou-enroulement-graphe.svg)

**Sur le graphe.**

- **La courbe bleue.** La tension de pose minimale diminue quand l'entraxe augmente, de plus en plus lentement.
- **Les deux points.** 409 N à 350 mm, 385 N à 500 mm.
- **Interprétation.** Au-delà de 500 mm, le gain devient faible, alors que la machine s'allonge : 500 mm est un bon compromis.

# Ce qu'il faut retenir

- Un palan idéal divise l'effort par le nombre de brins et multiplie la corde tirée d'autant.
  - $\boldsymbol{F = \dfrac{P}{n}}$
  - $\boldsymbol{L = n \, h}$
- Le travail se conserve : un palan ne crée pas d'énergie.
  - $\boldsymbol{F \times L = P \times h}$
- Chaque poulie retire une part de la tension.
  - $\boldsymbol{F = \dfrac{P}{\eta + \eta^2 + \cdots + \eta^n}}$
- Une courroie impose la même vitesse aux deux poulies.
  - $\boldsymbol{\dfrac{N_2}{N_1} = \dfrac{d_1}{d_2}}$
- Le couple vient de la différence des tensions, limitée par l'adhérence.
  - $\boldsymbol{C = (T_1 - T_2) \, R}$
  - $\boldsymbol{\dfrac{T_1}{T_2} \le e^{f \theta}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Effort et corde d'un palan idéal | $F = P / n$, $L = n \, h$ | Exercice 1 |
| Choisir un nombre de brins | $F = P / (\eta + \cdots + \eta^n)$ sous la limite d'effort | Exercice 2 |
| Calculer la corde à tirer | $L = n \, h$ | Les formules |
| Trouver une vitesse de broche | $N_2 = N_1 \, d_1 / d_2$ | Exercice 3 |
| Vérifier qu'une courroie ne patine pas | $T_1 / T_2 \le e^{f \theta}$ | Exercice 3 |
| Couple après une courroie | $C_2 = \eta \, P_1 / \omega_2$ | Exercice 4 |
| Rendement d'un palan réel | $(\eta + \eta^2 + \cdots + \eta^n) / n$ | Exercice 5 |
| Choisir un diamètre de poulie | $d_2 = d_1 \, N_1 / N_2$, puis diamètre normalisé | Exercice 6 |
| Choisir le moteur d'un palan | $P_{\text{moteur}} = F \, v_{\text{câble}} / (\eta_c \, \eta_r)$ | Exercice 6 |
| Régler la tension de pose | $\theta = \pi - 2 \beta$, $T_2 = (T_1 - T_2) / (e^{f \theta} - 1)$ | Exercice 7 |

# Ressources et liens

- [Vidéos : palan et poulie mobile, effort et longueur de corde (YouTube)](https://www.youtube.com/results?search_query=palan+poulie+mobile+force+nombre+de+brins)
- [Vidéos : transmission poulie courroie, rapport de réduction (YouTube)](https://www.youtube.com/results?search_query=transmission+poulie+courroie+rapport+de+r%C3%A9duction)
- [Vidéos : tensions d'une courroie, formule d'Euler (YouTube)](https://www.youtube.com/results?search_query=tension+courroie+brin+tendu+brin+mou+formule+euler)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
