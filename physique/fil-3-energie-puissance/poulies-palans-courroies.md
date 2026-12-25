---
id: Timmy-PHY-ENE-PPAL-001
titre: Poulies, palans et transmissions par courroie
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, poulie, palan, moufle, courroie, rapport de transmission, rendement, tension, adhérence]
metiers: [Conception mécanique et calcul, Maintenance]
ordre: 5
resume: Un palan divise l'effort par le nombre de brins qui portent la charge, mais il faut tirer d'autant plus de corde ; les frottements des poulies augmentent un peu l'effort. Une courroie relie deux poulies, la grande tourne moins vite et reçoit plus de couple. Ce couple vient de la différence de tension entre les deux brins, que l'adhérence limite.
---

> **Fil rouge 3 (énergie & puissance)** · **Vient de** : [puissance et rendement](puissance-rendement.md) (Tle), [travail d'une force](travail-energie.md) (1ère), [cinématique du point et du solide](../fil-2-mouvement/cinematique-point-solide.md) (BUT) · outils mathématiques : [suites](../../mathematiques/fil-1-linearite/suites-limites.md) (somme géométrique), [exponentielle](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) · **Sert à** : [bilans de puissance et choix d'un moteur](energetique-bilans-puissance.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.01 « Mécanique » (statique) ; la transmission de puissance, avec « poulies – courroies » et « rendement » parmi ses mots clés, est vue en 2e année, ressource R4.05 « Ingénierie de construction mécanique »

**À la fin de ce cours, vous saurez :**

- calculer l'effort et la longueur de corde d'un palan en comptant ses brins (exercices 1 et 2) ;
- tenir compte du frottement des poulies et calculer un rendement (exercices 2 et 5) ;
- trouver la vitesse et le couple après une courroie (exercices 3 et 4) ;
- calculer les tensions d'une courroie à la limite du glissement (exercices 3 et 7) ;
- choisir un moteur, un diamètre de poulie, un entraxe (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Un mécanicien lève un moule de plusieurs centaines de kilogrammes, un petit moteur entraîne une grosse broche : dans les deux cas, on échange de la force contre du déplacement. La corde et la courroie servent d'intermédiaire.

**Place dans les programmes.** Le lycée donne les outils : équilibre des forces, travail, puissance, rendement. Le BUT les applique aux palans et aux courroies.

**Le vocabulaire du cours.** Un **brin** est un morceau de corde ou de courroie tendu entre deux poulies. Un **couple** mesure un effort de rotation, en newtons mètres (N·m). La **broche** d'une machine est l'arbre qui porte et fait tourner l'outil.

## La poulie fixe change la direction

<!-- zone-niveau poulie-fixe-tension : Première → BAC+1 -->

::: niveau Première
En Seconde, on a appris à modéliser l'action d'un fil par une **force** : elle s'exerce le long du fil et tire vers lui. Pour une corde, la valeur de cette force s'appelle ici la **tension**, en newtons (N). Au lycée, ce mot désigne surtout la tension électrique.

Si la poulie tourne sans frottement et si la corde est légère, la tension est la même des deux côtés de la poulie.

Une **poulie fixe**, accrochée au plafond, ne fait que changer la direction de la corde. Exemple du cours : une charge de poids $P = 600$ N pend d'un côté. Elle est immobile : d'après le principe d'inertie, vu en Seconde, les forces qui s'exercent sur elle se compensent.

La corde la tire donc vers le haut avec 600 N. De l'autre côté, la main tire 600 N **vers le bas**. On ne gagne pas d'effort, mais une position de travail plus commode : on s'aide de son propre poids.

Le travail d'une force, vu en Première, confirme qu'on ne gagne rien. Pour monter la charge de 1 m, la main tire 1 m de corde. Elle fournit $600 \times 1 = 600$ J : c'est exactement ce qu'il faut pour monter un poids de 600 N de 1 m.
:::

::: niveau Terminale
La corde exerce sur chaque objet attaché une force dirigée le long de la corde. Sa valeur s'appelle la **tension**, en newtons (N). Ce mot de mécanique est celui du BUT : le programme de Terminale ne l'emploie que pour la tension électrique.

Si la poulie tourne sans frottement et si la corde est légère, la tension est la même des deux côtés.

Une **poulie fixe**, accrochée au plafond, ne fait que changer la direction de la corde. Exemple du cours : une charge de poids $P = 600$ N est à l'équilibre dans le référentiel terrestre, considéré comme galiléen. La somme des forces qui s'exercent sur elle est nulle : la corde la tire vers le haut avec 600 N.

De l'autre côté de la poulie, la main tire 600 N **vers le bas**, au lieu de pousser 600 N vers le haut. On ne gagne pas d'effort, mais une position de travail plus commode : on s'aide de son propre poids.

Pour monter la charge de $h = 1$ m, la main tire 1 m de corde. Le travail de sa force vaut $600 \times 1 = 600$ J. C'est le travail qu'il faut fournir pour monter un poids de 600 N de 1 m.
:::

::: niveau BAC+1
Une corde légère transmet la même **tension** tout le long, tant que les poulies tournent sans frottement. Une **poulie fixe**, accrochée au plafond, ne fait que la détourner. Pour tenir une charge de 600 N, on tire 600 N vers le bas au lieu de pousser 600 N vers le haut.

On ne gagne pas d'effort, mais une position de travail plus commode : on s'aide de son propre poids.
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

On étudie le système {poulie mobile et charge}, modélisé par un point ; on néglige le poids de la poulie. Il est immobile, donc les forces se compensent. Les deux forces des brins, vers le haut, équilibrent le poids de 600 N, vers le bas. Chaque brin tire $600 \div 2 = 300$ N : la main n'a plus que 300 N à fournir.

Le prix à payer se voit sur la corde. Pour que la charge monte de $h = 1$ m, chacun des deux brins doit raccourcir de 1 m : la main tire $2 \times 1 = 2$ m de corde.

Le travail d'une force constante, vu en Première, montre que l'énergie n'a pas changé. La main fournit $300 \times 2 = 600$ J, comme avec la poulie fixe. On tire deux fois moins fort, mais sur une longueur deux fois plus grande.
:::

::: niveau Terminale
Accrochons maintenant la charge de 600 N à une **poulie mobile**, qui monte avec elle. La corde part d'un point fixe du plafond, descend sous la poulie mobile, puis remonte vers la main. Deux **brins** de corde portent la poulie mobile ; ils ont la même tension.

Le système {poulie mobile et charge} est à l'équilibre dans le référentiel terrestre, considéré comme galiléen ; on néglige le poids de la poulie. La somme des forces extérieures est nulle : les deux brins, verticaux, équilibrent le poids de 600 N. Chacun tire $600 / 2 = 300$ N, et la main n'a plus que 300 N à fournir.

Le prix à payer se voit sur la corde. Pour que la charge monte de $h$, chacun des deux brins doit raccourcir de $h$ : la main tire $2h$ de corde.

Pour $h = 1$ m, la main fournit $300 \times 2 = 600$ J, autant que le travail nécessaire pour monter 600 N de 1 m. La poulie mobile divise l'effort par 2, pas l'énergie.
:::

::: niveau BAC+1
Accrochons maintenant la charge de 600 N à une **poulie mobile**, de poids négligeable. La corde part d'un point fixe, descend sous la poulie mobile, puis remonte. Deux brins portent la poulie : chacun tire 300 N, et la main n'a plus que 300 N à fournir.

Le prix à payer se voit sur la corde. Pour que la charge monte de $h$, chacun des deux brins doit raccourcir de $h$ : la main tire $2h$ de corde.
:::

![Poulie mobile : la corde part d'un point fixe du plafond, passe sous une poulie mobile qui porte la charge de 600 N, remonte sur une poulie fixe puis redescend vers la main ; les deux brins qui portent la poulie mobile tirent chacun 300 N ; on tire avec F = 300 N, mais il faut tirer deux fois h de corde pour monter la charge de h](img/pou-mobile.svg)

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

Le raisonnement est celui de la poulie mobile. Prenons une charge de 1 200 N. À l'équilibre, les forces se compensent, et les brins se partagent le poids :

- avec 2 brins, chacun tire $1\,200 \div 2 = 600$ N ;
- avec 3 brins, $1\,200 \div 3 = 400$ N ;
- avec 4 brins, $1\,200 \div 4 = 300$ N.

On note $n$ le nombre de brins, $P$ le poids de la charge et $F$ l'effort de la main : $F = P / n$.

En contrepartie, chaque brin doit raccourcir de la hauteur de levage $h$. La main tire donc $L = n \times h$ de corde : 4 m pour monter la charge de 1 m avec 4 brins. Elle fournit $300 \times 4 = 1\,200$ J, juste ce qu'il faut pour monter 1 200 N de 1 m.

Cet effort est celui d'un palan **idéal**, sans frottement. Les frottements des poulies, étudiés plus bas, l'augmentent un peu.
:::

::: niveau Terminale
Un **palan** réunit plusieurs poulies dans deux blocs : la **moufle fixe**, accrochée à la poutre, et la **moufle mobile**, qui porte la charge. Entre les deux, la corde fait plusieurs allers-retours : $n$ brins portent la moufle mobile, avec la même tension si les poulies tournent sans frottement.

La moufle mobile et la charge sont à l'équilibre : la somme des forces extérieures est nulle. Les $n$ brins, de tension $F$, équilibrent le poids $P$, donc $n F = P$. L'effort idéal vaut $F = P / n$. Pour 1 200 N, c'est 600 N avec 2 brins, 400 N avec 3 brins et 300 N avec 4 brins.

Quand la charge monte de $h$, chaque brin raccourcit de $h$. La longueur de corde tirée vaut $L = n \times h$, soit 4 m pour 1 m avec 4 brins.

Le travail de la main, $F \times L = 300 \times 4 = 1\,200$ J, est égal à $P \times h = 1\,200 \times 1 = 1\,200$ J. C'est la règle d'or du palan idéal, détaillée plus bas.
:::

::: niveau BAC+1
Un **palan** réunit plusieurs poulies dans deux blocs : la **moufle fixe**, accrochée à la poutre, et la **moufle mobile**, qui porte la charge. Entre les deux, la corde fait plusieurs allers-retours. Si $n$ brins parallèles portent la moufle mobile, l'effort idéal vaut $F = P / n$ et la longueur de corde tirée vaut $L = n \times h$.
:::

![Quatre palans qui lèvent la même charge de 1 200 N : avec 1 brin, F = 1 200 N et on tire h de corde ; avec 2 brins, F = 600 N et deux fois h ; avec 3 brins, F = 400 N et trois fois h ; avec 4 brins, F = 300 N et quatre fois h ; on compte les brins qui portent la moufle mobile ; ici, le brin sur lequel on tire part de la moufle fixe : il ne compte pas](img/pou-palans.svg)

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
Une **courroie** est une bande fermée qui relie deux poulies. La poulie **motrice** est entraînée par un moteur. La poulie **menée** entraîne la machine, par exemple une broche. Si la courroie ne glisse pas et ne s'allonge pas, elle avance à la même vitesse $V$ sur les deux poulies.

À chaque tour, une poulie fait avancer la courroie d'une longueur égale à son périmètre, $\pi \times d$, avec $d$ son diamètre. Exemple du cours : la poulie motrice, de diamètre 90 mm, tourne à 1 450 tours par minute. La courroie avance donc à $V = \pi \times 0{,}09 \times 1\,450 \div 60 \approx 6{,}83$ m/s.

La poulie menée, de diamètre 180 mm, a un périmètre deux fois plus grand. Pour suivre la même courroie, elle fait deux fois moins de tours : 725 tours par minute. Les vitesses de rotation sont dans le rapport inverse des diamètres.

On décrit aussi la rotation par la **vitesse angulaire** $\omega$ : c'est l'angle, en radians, dont la poulie tourne chaque seconde. Avec $R$ le rayon, $V = R \, \omega$. Cette grandeur n'est pas au programme de physique-chimie de Première ; elle est vue en spécialité sciences de l'ingénieur, puis en terminale STI2D et au BUT.
:::

::: niveau Terminale
Une **courroie** est une bande fermée qui relie deux poulies : la poulie **motrice**, entraînée par un moteur, et la poulie **menée**. Si elle ne glisse pas et ne s'allonge pas, elle avance à la même vitesse $V$ sur les deux poulies.

Un point du bord de la poulie a un mouvement circulaire uniforme, étudié en Terminale. Sur un cercle de rayon $R$ parcouru en une durée $T$, la période, sa vitesse vaut $V = 2\pi R / T$.

La poulie motrice, de rayon 45 mm, tourne à 1 450 tours par minute. Sa période vaut $T = 60 / 1\,450 \approx 0{,}0414$ s, et $V = 2\pi \times 0{,}045 / 0{,}0414 \approx 6{,}83$ m/s.

La poulie menée a un rayon de 90 mm, deux fois plus grand. Pour la même vitesse $V$, sa période est deux fois plus longue : elle tourne à 725 tours par minute. La petite poulie tourne donc plus vite que la grande.

On écrit aussi $V = R \, \omega$, avec $\omega$ la **vitesse angulaire** : l'angle, en radians, dont la poulie tourne chaque seconde. Pour la poulie motrice, $\omega = 2\pi / T \approx 152$ rad/s (cours de [cinématique](../fil-2-mouvement/cinematique-point-solide.md)). Cette grandeur n'est pas au programme de physique-chimie de Terminale générale, mais à celui de la terminale STI2D.
:::

::: niveau BAC+1
Une **courroie** relie deux poulies, la **motrice** et la **menée**. Si elle ne glisse pas et ne s'allonge pas, elle avance à la même vitesse $V$ sur les deux.

Un point du bord d'une poulie de rayon $R$, qui tourne à la vitesse angulaire $\omega$, va à $V = R \, \omega$ (cours de [cinématique](../fil-2-mouvement/cinematique-point-solide.md)). La petite poulie doit donc tourner plus vite que la grande.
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
La grande poulie tourne lentement.
Mais elle tourne avec plus de force.
:::

# Les formules

Dans ce cours, $P$ désigne un poids, en newtons ; une puissance, en watts, s'écrit $\mathcal{P}$.

## La règle d'or du palan idéal

$$F = \frac{P}{n} \qquad L = n \, h \qquad W = F \times L = P \times h$$

- $P$ est le poids de la charge et $F$ l'effort à exercer sur la corde, en N ;
- $n$ est le nombre de brins qui portent la moufle mobile ;
- $h$ est la hauteur de levage et $L$ la longueur de corde tirée, en m ;
- $W$ est le travail fourni, en J.

**Ce que cela représente.**

- **Données.** Un palan idéal à 4 brins lève 1 200 N de $h = 1$ m.
- **Méthode.** On divise la charge par le nombre de brins, $F = P / n$, et on multiplie la course par ce même nombre, $L = n \, h$.
- **Résultat.** $F = 1\,200 / 4 = 300$ N et $L = 4 \times 1 = 4$ m ; le travail fourni vaut $300 \times 4 = 1\,200$ J, celui reçu par la charge $1\,200 \times 1 = 1\,200$ J.
- **Interprétation.** Le palan divise l'effort mais ne crée aucune énergie : ce qu'on gagne en force, on le perd en longueur de corde.

![La règle d'or des palans, pour lever 1 200 N de h = 1 m : chaque palan est un rectangle de largeur L, la corde tirée, et de hauteur F, l'effort ; 1 brin, 1 200 N sur 1 m ; 2 brins, 600 N sur 2 m ; 3 brins, 400 N sur 3 m ; 4 brins, 300 N sur 4 m ; les quatre rectangles ont la même aire, W = F × L = P × h = 1 200 J](img/pou-regle.svg)

::: demonstration La règle d'or du palan idéal

**Données.** Une charge de poids $P$ pend à une moufle mobile, tenue par $n$ brins verticaux d'une même corde. Les poulies tournent sans frottement. On néglige le poids de la corde et de la moufle. La corde ne s'allonge pas, et la charge monte à vitesse constante.

**On cherche.** L'effort $F$, la longueur de corde tirée $L$ et le travail $W$ de l'effort.

**Raisonnement.** Démonstration directe : on écrit l'équilibre de la moufle, puis on suit la longueur de la corde.

:::: calcul Effort, longueur et travail
- [3] Sans frottement, la tension est la même tout le long de la corde : chaque brin tire $F$. Les $n$ brins équilibrent le poids :

  $$n \, F = P$$

- [4] On divise les deux membres par $n$ :

  $$F = \frac{P}{n}$$

- [3] Quand la charge monte de $h$, chacun des $n$ brins raccourcit de $h$. La corde ne s'allonge pas : toute cette longueur sort du palan :

  $$L = n \, h$$

- [4] L'effort suit la corde, son travail est $F \times L$. On remplace $F$ et $L$ :

  $$W = \frac{P}{n} \times n \, h$$

- [1] On simplifie par $n$ :

  $$W = P \times h$$

::::

**Conclusion.** L'effort, en newtons, est divisé par $n$, la longueur, en mètres, est multipliée par $n$, et le travail, en joules, ne change pas.

**Source.** [Université du Mans, *Poulies*, physique animée, « Poulie mobile » et « Palan », pour la conservation du travail et le cas de deux brins](https://ressources.univ-lemans.fr/AccesLibre/UM/Pedago/physique/02b/meca/poulies.html)

:::

## Le palan réel et son rendement

Une poulie qui tourne frotte sur son axe et plie la corde. Pendant la montée, la tension qui en sort vaut $\eta$ fois celle qui y entre, du côté où l'on tire. Le nombre $\eta$ (lettre grecque « êta »), plus petit que 1, est le **rendement de la poulie**.

Le brin tiré passe d'abord sur une poulie de la moufle fixe. Les $n$ brins portent donc $F \eta$, $F \eta^2$, …, $F \eta^n$, et leur somme équilibre la charge :

$$P = F \left(\eta + \eta^2 + \cdots + \eta^n\right) \qquad F = \frac{P}{\eta + \eta^2 + \cdots + \eta^n}$$

Le rendement du palan compare le travail reçu par la charge au travail fourni :

$$\eta_{\text{palan}} = \frac{\eta + \eta^2 + \cdots + \eta^n}{n}$$

Par exemple, avec 2 brins et $\eta = 0{,}9$, la somme vaut $0{,}9 + 0{,}81 = 1{,}71$ et le rendement $1{,}71 / 2 = 0{,}855$.

**Ce que cela représente.**

- **Données.** Le palan à 4 brins lève 1 200 N avec des poulies de rendement 0,96.
- **Méthode.** On additionne les puissances de $\eta$. C'est une [somme géométrique](../../mathematiques/fil-1-linearite/suites-limites.md) : $\eta + \cdots + \eta^n = \eta \, (1 - \eta^n) / (1 - \eta)$.
- **Résultat.** $0{,}96 + 0{,}9216 + 0{,}88474 + 0{,}84935 \approx 3{,}6157$ ; $F = 1\,200 / 3{,}6157 \approx 332$ N au lieu de 300 N ; $\eta_{\text{palan}} = 3{,}6157 / 4 \approx 0{,}904$.
- **Interprétation.** Chaque brin ajouté divise encore l'effort, mais coûte une poulie de plus : le rendement baisse quand $n$ augmente.

![Rendement d'un palan en fonction du nombre de brins n, pour trois rendements de poulie : avec des poulies à 0,98, il vaut ≈ 0,951 à 4 brins ; à 0,96, il vaut ≈ 0,904 à 4 brins ; à 0,90, il tombe à ≈ 0,774 à 4 brins et ≈ 0,641 à 8 brins ; chaque brin ajouté divise l'effort mais coûte une poulie de plus](img/pou-rendement.svg)

::: demonstration L'effort et le rendement du palan réel

**Données.** Un palan à $n$ brins lève une charge de poids $P$ à vitesse constante. La corde tirée passe sur $n$ poulies de même rendement $\eta$ : une avant chaque brin porteur. On néglige le poids de la corde et de la moufle.

**On cherche.** L'effort $F$ et le rendement $\eta_{\text{palan}}$.

**Raisonnement.** Démonstration directe : on suit la tension d'une poulie à la suivante, on écrit l'équilibre de la moufle, puis on compare les travaux.

:::: calcul Tensions et effort
- [3] La même longueur de corde entre dans la poulie et en sort. Le rapport des travaux est donc celui des tensions :

  $$\eta = \frac{T_{\text{sortie}}}{T_{\text{entrée}}}$$

- [4] On part du brin tiré, de tension $F$. Chaque poulie multiplie la tension par $\eta$ : le premier brin porte $F \eta$, le deuxième $F \eta^2$, le dernier $F \eta^n$.
- [3] La somme des tensions des brins équilibre le poids :

  $$P = F \left(\eta + \eta^2 + \cdots + \eta^n\right)$$

- [1] On divise par la parenthèse, qui est positive :

  $$F = \frac{P}{\eta + \eta^2 + \cdots + \eta^n}$$

::::

:::: calcul Rendement du palan
- [3] Le rendement est le travail reçu par la charge, divisé par le travail fourni :

  $$\eta_{\text{palan}} = \frac{P \, h}{F \, L}$$

- [4] Le frottement ne change pas les longueurs : $L = n \, h$. On remplace, puis on simplifie par $h$ :

  $$\eta_{\text{palan}} = \frac{P}{n \, F}$$

- [1] On remplace $P / F$ par la somme :

  $$\eta_{\text{palan}} = \frac{\eta + \eta^2 + \cdots + \eta^n}{n}$$

::::

**Conclusion.** L'effort s'obtient en newtons, et le rendement est un nombre sans unité, inférieur à 1. Avec $\eta = 1$, on retrouve $F = P / n$ et un rendement de 1.

**Source.** [Delphine Chareyron, Hélène Horsin Molinaro et Bernard Multon, *Comment définir le rendement d'un convertisseur d'énergie ?*, École normale supérieure Paris-Saclay, 2021, partie 1, pour la définition du rendement](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/12858/12858-les-chiffres-de-lenergie-comment-definir-le-rendement-dun-convertisseur-denergie-ensps.pdf)

:::

## Le rapport de transmission d'une courroie

La courroie a la même vitesse sur les deux poulies. La puissance la traverse avec le rendement $\eta_c$ :

$$\frac{N_2}{N_1} = \frac{d_1}{d_2} \qquad C_2 = \eta_c \, C_1 \, \frac{d_2}{d_1} \qquad V = \frac{\pi \, d_1 \, N_1}{60}$$

- l'indice 1 désigne la poulie motrice, l'indice 2 la poulie menée ;
- $N_1$ et $N_2$ sont les vitesses de rotation, en tr/min ;
- $d_1$ et $d_2$ sont les diamètres, en m ;
- $C_1$ et $C_2$ sont les couples, en N·m ;
- $V$ est la vitesse de la courroie, en m/s.

**Ce que cela représente.**

- **Données.** Poulie motrice de 90 mm à 1 450 tr/min, poulie menée de 180 mm, couple moteur 10 N·m, $\eta_c = 0{,}96$.
- **Méthode.** Le rapport des vitesses est l'inverse de celui des diamètres, $N_2 = N_1 \, d_1 / d_2$. Le couple suit le rapport des diamètres, diminué du rendement : $C_2 = \eta_c \, C_1 \, d_2 / d_1$.
- **Résultat.** $N_2 = 1\,450 \times 90 / 180 = 725$ tr/min ; $C_2 = 0{,}96 \times 10 \times 2 = 19{,}2$ N·m ; $V = \pi \times 0{,}09 \times 1\,450 / 60 \approx 6{,}83$ m/s.
- **Interprétation.** La transmission divise la vitesse par 2 et multiplie le couple par presque 2. La puissance, $\mathcal{P} = C \, \omega$, ne perd que 4 %.

**Une limite du modèle.** Une courroie réelle s'allonge un peu sous l'effort et glisse légèrement : la poulie menée tourne un peu moins vite que prévu. Pour un rapport exact, on prend une courroie crantée, dont les dents empêchent le glissement.

::: demonstration Vitesses et couples de part et d'autre d'une courroie

**Données.** Deux poulies de rayons $R_1$ et $R_2$, de diamètres $d_1$ et $d_2$, reliées par une courroie qui ne glisse pas et ne s'allonge pas. La transmission a le rendement $\eta_c$.

**On cherche.** Le rapport des vitesses $N_2 / N_1$, la vitesse $V$ et le couple $C_2$.

**Raisonnement.** Démonstration directe : on écrit la même vitesse de courroie sur les deux poulies, puis le bilan de puissance.

:::: calcul Vitesses
- [3] Au contact, la courroie a la vitesse du bord de chaque poulie :

  $$V = R_1 \, \omega_1 = R_2 \, \omega_2$$

- [4] Une poulie qui fait $N$ tours par minute tourne de $2\pi N$ radians en 60 secondes, et $R = d / 2$ :

  $$V = \frac{d_1}{2} \times \frac{2 \pi \, N_1}{60} = \frac{\pi \, d_1 \, N_1}{60}$$

- [3] La même formule vaut pour la poulie menée :

  $$\frac{\pi \, d_1 \, N_1}{60} = \frac{\pi \, d_2 \, N_2}{60}$$

- [1] On simplifie par $\pi / 60$, puis on divise par $d_2 \, N_1$ :

  $$\frac{N_2}{N_1} = \frac{d_1}{d_2}$$

::::

:::: calcul Couples
- [3] La puissance d'un couple est $\mathcal{P} = C \, \omega$. La poulie menée reçoit la fraction $\eta_c$ de la puissance motrice :

  $$C_2 \, \omega_2 = \eta_c \, C_1 \, \omega_1$$

- [4] On divise par $\omega_2$, et $\omega_1 / \omega_2 = N_1 / N_2 = d_2 / d_1$.
- [1] On remplace :

  $$C_2 = \eta_c \, C_1 \, \frac{d_2}{d_1}$$

::::

**Conclusion.** La vitesse de rotation, en tr/min, suit le rapport inverse des diamètres ; le couple, en N·m, suit le rapport des diamètres, au rendement près.

**Source.** [Ahmed Kovacevic, *Mechanical Analysis: Belt and chain drives*, City, University of London, diapositives 10 et 11 (en anglais)](https://www.staff.city.ac.uk/~ra600/ME2105/Analysis/ME2104-A-3.pdf), pour la vitesse sans glissement, le couple et la puissance

:::

## Les tensions de la courroie

La poulie motrice tire sur un brin, le **brin tendu**, de tension $T_1$, et relâche l'autre, le **brin mou**, de tension $T_2$. Seule leur différence crée un couple :

$$C_1 = \left(T_1 - T_2\right) R_1$$

La courroie transmet ce couple par **adhérence** : elle colle à la poulie tant que les deux tensions ne sont pas trop différentes. La **formule d'Euler** fixe la limite :

$$\frac{T_1}{T_2} \le e^{f \theta}$$

La courroie touche la petite poulie sur l'**angle d'enroulement** :

$$\theta = \pi - 2 \arcsin \frac{d_2 - d_1}{2 \, a}$$

- $T_1$ et $T_2$ sont les tensions des deux brins, en N ;
- $f$ est le coefficient d'adhérence entre la courroie et la poulie, sans unité ;
- $\theta$ (lettre grecque « thêta ») est l'angle d'enroulement, en **radians** ;
- $a$ est l'**entraxe**, la distance entre les axes des deux poulies, en m.

La formule de $\theta$ vaut pour une petite poulie motrice, $d_1 \le d_2$, et une courroie qui ne se croise pas. C'est la petite poulie qui limite : l'angle d'enroulement y est le plus petit.

**Ce que cela représente.**

- **Données.** La même transmission, entraxe $a = 400$ mm, couple moteur 10 N·m, courroie plate, $f = 0{,}3$.
- **Méthode.** On calcule $\theta$, puis le rapport limite $T_1 / T_2 = e^{f \theta}$. On en tire $T_2 = (T_1 - T_2) / (e^{f \theta} - 1)$.
- **Résultat.** $\theta = \pi - 2 \arcsin(90 / 800) \approx 2{,}916$ rad, soit ≈ 167° ; $e^{0{,}3 \times 2{,}916} \approx 2{,}40$ ; $T_1 - T_2 = 10 / 0{,}045 \approx 222$ N, d'où $T_2 \approx 159$ N et $T_1 \approx 381$ N.
- **Interprétation.** Le brin mou doit garder au moins ≈ 159 N : c'est la **tension de pose**, réglée au montage, qui l'assure. Si la courroie se détend, elle patine.

![Tensions dans une courroie plate : la poulie motrice de 90 mm reçoit un couple de 10 N·m ; elle tire sur le brin du bas, le brin tendu, T₁ ≈ 381 N ; le brin du haut, le brin mou, garde T₂ ≈ 159 N ; la courroie enveloppe la petite poulie sur θ ≈ 167° ; C₁ = (T₁ − T₂) × R₁ et, à la limite du glissement, T₁ / T₂ = exp(f θ) ≈ 2,40 avec f = 0,3](img/pou-tensions.svg)

![Rapport des tensions T₁ / T₂ = exp(f θ) en fonction de l'angle d'enroulement θ, pour f = 0,2, 0,3 et 0,5 : à θ ≈ 167° et f = 0,3, le brin tendu peut tirer ≈ 2,40 fois le brin mou avant de glisser ; à 180°, ≈ 2,57 ; à 360°, ≈ 6,59 ; le rapport croît comme une exponentielle](img/pou-euler.svg)

::: demonstration Le couple et l'angle d'enroulement

**Données.** Une poulie motrice de rayon $R_1$ entraîne une poulie de rayon $R_2$, avec $R_1 \le R_2$, par une courroie non croisée. L'entraxe est $a$. La vitesse est constante.

**On cherche.** Le couple $C_1$ en fonction des tensions, puis l'angle d'enroulement $\theta$ sur la petite poulie.

**Raisonnement.** Démonstration directe : on écrit les moments autour de l'axe, puis on utilise un triangle rectangle.

:::: calcul Couple
- [3] On isole la poulie motrice et le morceau de courroie qui l'enveloppe. Les deux brins tirent à la distance $R_1$ de l'axe, en sens de rotation contraires. Le couple moteur équilibre leurs moments :

  $$C_1 + T_2 \, R_1 = T_1 \, R_1$$

- [4] On retranche $T_2 \, R_1$ aux deux membres, puis on factorise $R_1$.
- [1] On obtient :

  $$C_1 = \left(T_1 - T_2\right) R_1$$

::::

:::: calcul Angle d'enroulement
- [3] Chaque brin est tangent aux deux poulies, donc perpendiculaire aux deux rayons. On le fait glisser jusqu'au centre de la petite poulie : on forme un triangle rectangle d'hypoténuse $a$ et de côté $R_2 - R_1$. Le brin est donc incliné d'un angle $\beta$ sur la ligne des centres, avec :

  $$\sin \beta = \frac{R_2 - R_1}{a} = \frac{d_2 - d_1}{2 \, a}$$

- [4] Avec deux brins parallèles, la courroie couvrirait un demi-tour, soit $\pi$ radians. Chaque brin incliné de $\beta$ retire $\beta$ à l'enroulement de la petite poulie : $\theta = \pi - 2 \beta$.
- [1] On remplace $\beta$ :

  $$\theta = \pi - 2 \arcsin \frac{d_2 - d_1}{2 \, a}$$

::::

**Conclusion.** Le couple s'obtient en newtons mètres. L'angle, en radians, augmente avec l'entraxe et reste au plus égal à $\pi$ sur la petite poulie.

**Source.** [Ahmed Kovacevic, *Mechanical Analysis: Belt and chain drives*, City, University of London, diapositives 10 et 11 (en anglais)](https://www.staff.city.ac.uk/~ra600/ME2105/Analysis/ME2104-A-3.pdf), pour les deux formules

:::

::: demonstration La formule d'Euler

**Données.** Une courroie mince et souple entoure une poulie sur l'angle $\theta$. Sa tension vaut $T_2$ d'un côté, $T_1$ de l'autre, avec $T_1 > T_2$. Le coefficient d'adhérence est $f$. On néglige la masse de la courroie, donc l'effet centrifuge, qui la décolle un peu de la poulie aux grandes vitesses.

**On cherche.** Le plus grand rapport $T_1 / T_2$ avant le glissement.

**Raisonnement.** Démonstration directe : on écrit l'équilibre d'un petit morceau de courroie, puis on additionne sur tout l'enroulement avec une intégrale.

**Étape 1, isoler un petit morceau.** Il couvre l'angle $\mathrm{d}\varphi$. Il est tiré par $T$ d'un côté et par $T + \mathrm{d}T$ de l'autre. La poulie exerce une force de contact $\mathrm{d}N$, dirigée vers l'extérieur, et une force d'adhérence $\mathrm{d}A$, le long de la courroie.

:::: calcul Du petit morceau à la courroie entière
- [3] Chaque tension est inclinée de $\mathrm{d}\varphi / 2$. L'équilibre dans la direction du rayon s'écrit :

  $$\mathrm{d}N = T \sin\frac{\mathrm{d}\varphi}{2} + (T + \mathrm{d}T) \sin\frac{\mathrm{d}\varphi}{2}$$

- [4] Pour un très petit angle, le sinus est égal à l'angle, et le produit $\mathrm{d}T \, \mathrm{d}\varphi$ est négligeable :

  $$\mathrm{d}N = T \, \mathrm{d}\varphi$$

- [3] Le long de la courroie, l'adhérence compense la différence des tensions, car le cosinus d'un très petit angle vaut 1 :

  $$\mathrm{d}A = \mathrm{d}T$$

- [3] À la limite du glissement, la loi de Coulomb donne $\mathrm{d}A = f \, \mathrm{d}N$ :

  $$\mathrm{d}T = f \, T \, \mathrm{d}\varphi$$

- [4] On divise par $T$, qui est positif, puis on intègre, de $T_2$ à $T_1$ et de $0$ à $\theta$ :

  $$\int_{T_2}^{T_1} \frac{\mathrm{d}T}{T} = \int_0^{\theta} f \, \mathrm{d}\varphi$$

- [4] Une primitive de $1 / T$ est $\ln T$ :

  $$\ln T_1 - \ln T_2 = \ln \frac{T_1}{T_2} = f \, \theta$$

- [1] On prend l'exponentielle des deux membres :

  $$\frac{T_1}{T_2} = e^{f \theta}$$

::::

**Conclusion.** C'est le rapport à la limite du glissement, sans unité. Avant cette limite, l'adhérence vaut au plus $f \, \mathrm{d}N$ : le rapport $T_1 / T_2$ est donc inférieur ou égal à $e^{f \theta}$.

**Source.** [Carol Livermore, *Mechanics and Materials I*, leçon 4 « Friction », Massachusetts Institute of Technology, 2006, pages 7 et 8, « capstan effect » (en anglais)](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/95f00a0577d6a6d1dd5c953188ae62e7_lec4.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $P$ | poids de la charge, en N | moule de 400 kg : 3 924 N |
| $n$ | nombre de brins qui portent la moufle mobile | palan à 4 brins |
| $\eta$ | rendement d'une poulie de palan | 0,96 |
| $\eta_c$ | rendement d'une courroie | 0,96 |
| $L$, $h$ | corde tirée, hauteur de levage, en m | 6 m pour 1,5 m |
| $d_1$, $d_2$ | diamètres des poulies motrice et menée, en m | 90 mm et 180 mm |
| $N_1$, $N_2$ | vitesses de rotation, en tr/min | 1 450 et 725 tr/min |
| $C_1$, $C_2$ | couples moteur et reçu, en N·m | 10 N·m et 19,2 N·m |
| $\mathcal{P}$ | puissance, en W | $\mathcal{P} = C \, \omega$ |
| $T_1$, $T_2$ | tensions des brins tendu et mou, en N | ≈ 381 N et ≈ 159 N |
| $f$, $\theta$ | coefficient d'adhérence, angle d'enroulement en rad | 0,3 ; ≈ 2,916 rad |
| $a$ | entraxe, en m | 400 mm |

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

Le [travail d'une force](travail-energie.md) donne la règle d'or : la charge reçoit $P \times h$, on fournit $F \times L$, et un palan idéal rend les deux égaux. Le cours [puissance et rendement](puissance-rendement.md) ajoute les pertes : on remonte vers le moteur en divisant par chaque rendement.

La [cinématique](../fil-2-mouvement/cinematique-point-solide.md) fournit $V = R \, \omega$, qui donne le rapport d'une courroie. La même loi devient celle des [engrenages](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md), où l'on compte des dents au lieu de mesurer des diamètres.

Le cours suivant, [bilans de puissance et choix d'un moteur](energetique-bilans-puissance.md), reprend cette chaîne pour une machine complète, sur un cycle de travail.

# Exemple travaillé

**Un palan à 4 brins lève un moule de 400 kg de 1,5 m.** Un treuil, un tambour qui enroule la corde, tire à vitesse constante. Les poulies ont un rendement de 0,96 ; on prend $g = 9{,}81$ N/kg. On cherche l'effort à exercer, la longueur de corde tirée et le rendement du palan.

**Étape 1, le palan idéal.** Le poids vaut $P = 400 \times 9{,}81 = 3\,924$ N. Avec 4 brins :

$$F_{\text{idéal}} = \frac{3\,924}{4} = 981 \text{ N} \qquad L = 4 \times 1{,}5 = 6 \text{ m}$$

**Étape 2, le palan réel.** Les quatre brins portent $F \eta$, $F \eta^2$, $F \eta^3$ et $F \eta^4$ :

$$F = \frac{3\,924}{0{,}96 + 0{,}9216 + 0{,}88474 + 0{,}84935} \approx \frac{3\,924}{3{,}6157} \approx 1\,085 \text{ N}$$

**Étape 3, le bilan d'énergie.** Le treuil fournit $1\,085{,}3 \times 6 \approx 6\,512$ J ; le moule reçoit $3\,924 \times 1{,}5 = 5\,886$ J. Le rendement vaut $5\,886 / 6\,512 \approx 0{,}904$, et $6\,512 - 5\,886 = 626$ J chauffent les axes et la corde.

![Palan à 4 brins qui lève un moule de 400 kg, poids 3 924 N, avec des poulies de rendement 0,96 : on tire F ≈ 1 085 N au lieu de 981 N ; les quatre brins portent ≈ 1 042 N, ≈ 1 000 N, ≈ 960 N et ≈ 922 N, dont la somme vaut 3 924 N ; pour monter de 1,5 m on tire 6 m de corde ; travail fourni ≈ 6 512 J, travail utile 5 886 J, rendement ≈ 0,904](img/pou-graphe-ex.svg)

**Sur le schéma.**

- **Les barres.** Le brin tiré porte ≈ 1 085 N. La tension baisse ensuite de 4 % à chaque poulie : ≈ 1 042 N, ≈ 1 000 N, ≈ 960 N et ≈ 922 N.
- **La ligne pointillée.** Le palan idéal donnerait 981 N sur chaque brin.
- **Interprétation.** La somme des quatre brins redonne le poids, 3 924 N : c'est l'équilibre de la moufle mobile.

# Pièges classiques

> **Piège classique** : compter les poulies au lieu des brins. **Copie fautive :** « une seule poulie, accrochée à la charge de 600 N, donc $F = 600 / 1 = 600$ N ». **Diagnostic :** deux brins portent cette poulie mobile. **Correction :** on compte les brins qui touchent la moufle mobile, $F = 600 / 2 = 300$ N.

> **Piège n°2** : inverser le rapport de la courroie. **Copie fautive :** « $N_2 = 1\,450 \times 180 / 90 = 2\,900$ tr/min ». **Diagnostic :** la grande poulie doit tourner lentement. **Correction :** $N_2 = N_1 \, d_1 / d_2 = 1\,450 \times 90 / 180 = 725$ tr/min. Le couple, lui, est presque doublé.

> **Piège n°3** : oublier le brin mou. **Copie fautive :** « $C_1 = T_1 \, R_1 = 381 \times 0{,}045 \approx 17{,}1$ N·m ». **Diagnostic :** le brin mou tire en sens inverse. **Correction :** $C_1 = (T_1 - T_2) \, R_1 = 222 \times 0{,}045 \approx 10$ N·m.

> **Piège n°4** : multiplier l'effort par le rendement. **Copie fautive :** « l'effort idéal vaut 981 N, donc l'effort réel vaut $981 \times 0{,}904 \approx 887$ N ». **Diagnostic :** le frottement ne peut pas aider à lever. **Correction :** on divise, $F = 981 / 0{,}904 \approx 1\,085$ N.

> **Piège n°5** : laisser l'angle en degrés dans la formule d'Euler. **Copie fautive :** « $f \, \theta = 0{,}3 \times 167 = 50{,}1$ ». **Diagnostic :** le rapport $e^{50{,}1}$ serait énorme ; la formule attend des radians. **Correction :** $\theta = 167 \times \pi / 180 \approx 2{,}915$ rad, et le rapport vaut ≈ 2,40.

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

**Étape 1, effort.** Sur la moufle, les $n$ tensions $F$ équilibrent le poids :

$$n \, F = m \, g \qquad F = \frac{m \, g}{n}$$

**Étape 2, longueur.** Quand la charge monte de $h$, chacun des $n$ brins raccourcit de $h$ :

$$L = n \, h$$

**Étape 3, travaux.** L'opérateur fournit $F \times L$, et la charge reçoit $m \, g \, h$. On remplace $F$ et $L$ :

$$F \times L = \frac{m \, g}{n} \times n \, h = m \, g \, h$$

**Étape 4, les nombres.** Le poids vaut $200 \times 9{,}81 = 1962$ N :

$$F = \frac{1962}{4} = 490{,}5 \text{ N} \qquad L = 4 \times 1{,}5 = 6 \text{ m}$$

Les deux travaux sont bien égaux :

$$490{,}5 \times 6 = 2943 \text{ J} \qquad 1962 \times 1{,}5 = 2943 \text{ J}$$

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
work = pull * ROPE_FALLS * LIFT_M
rope_length = ROPE_FALLS * LIFT_M
print(f"effort : {fr(pull)} N ; corde tirée : {fr(rope_length)} m")
print(f"travail de l'opérateur : {fr(work, 0)} J")
print(f"travail de levage : {fr(weight * LIFT_M, 0)} J")
```

![Exercice 1 : palan idéal à 4 brins portant un moteur de 200 kg (1962 N) ; chaque brin tire 490,5 N ; pour lever de 1,5 m, l'opérateur tire 6 m de corde ; 490,5 × 6 = 1962 × 1,5 = 2943 J](img/pou-quatre-brins.svg)

**Sur le schéma.**

- **Les quatre brins.** Ils portent chacun le quart du poids, 490,5 N.
- **La corde tirée.** L'opérateur en tire 6 m pour une montée de 1,5 m.
- **Interprétation.** Ce que l'on gagne en effort, on le perd en longueur : le travail reste 2943 J. À la main, 490,5 N reste un gros effort, le poids d'une masse de 50 kg : il faudrait plus de brins.

## Exercice 2 — Compter les brins

**Difficulté : 2/5**

Un opérateur doit lever une caisse de 600 N de 0,5 m. Il dispose de quatre palans à 1, 2, 3 et 4 brins, dont les poulies ont un rendement de 0,96. La consigne de l'atelier limite l'effort de traction à 250 N. Dans chaque palan, la corde passe sur autant de poulies qu'il y a de brins.

1. Calculer, pour chaque palan, l'effort idéal et la longueur de corde à tirer.
2. Calculer l'effort réel pour chaque palan.
3. Quel est le plus petit palan qui respecte la limite de 250 N ?

**Solution**

1. Effort idéal $600 / n$ : 600 N, 300 N, 200 N et 150 N ; corde $n \times 0{,}5$ : 0,5 m, 1 m, 1,5 m et 2 m.

2. $F = 600 / (\eta + \cdots + \eta^n)$ : 625 N, ≈ 319 N, ≈ 217 N et ≈ 166 N.

3. À 2 brins, ≈ 319 N dépassent la limite ; à 3 brins, ≈ 217 N la respectent. Il faut le palan à 3 brins. Ici, le frottement ne change pas le choix : le palan à 2 brins demandait déjà 300 N en idéal.

   Il pourrait le changer. Avec une limite de 210 N, le calcul idéal garderait 3 brins (200 N), et le calcul réel en demanderait 4.

::: demonstration

**Données.** $P = 600$ N ; $h = 0{,}5$ m ; $\eta = 0{,}96$ ; limite 250 N.

**On cherche.** L'effort idéal, la longueur de corde et l'effort réel pour $n$ de 1 à 4.

**Raisonnement.** Démonstration directe : on applique les formules du palan idéal, puis celles du palan réel, et on compare à la limite.

:::: calcul Efforts idéaux et longueurs de corde
- [3] Le palan idéal divise la charge et multiplie la course par le nombre de brins :

  $$F_{\text{idéal}} = \frac{P}{n} \qquad L = n \, h$$

- [4] $n = 1$ : 600 N, 0,5 m ; $n = 2$ : 300 N, 1 m ; $n = 3$ : 200 N, 1,5 m ; $n = 4$ : 150 N, 2 m.
- [1] Les efforts idéaux valent 600, 300, 200 et 150 N.

::::

:::: calcul Efforts réels
- [3] Les $n$ brins portent $F \eta$, …, $F \eta^n$, dont la somme équilibre la charge :

  $$F = \frac{P}{\eta + \eta^2 + \cdots + \eta^n}$$

- [4] Sommes : 0,96 ; 1,8816 ; ≈ 2,7663 ; ≈ 3,6157. Efforts : $600 / 0{,}96 = 625$ N ; $600 / 1{,}8816 \approx 319$ N ; $600 / 2{,}7663 \approx 217$ N ; $600 / 3{,}6157 \approx 166$ N.
- [2] Avec $\eta = 1$, chaque somme vaut $n$, et on retrouve les efforts idéaux.
- [1] Les efforts réels valent 625, ≈ 319, ≈ 217 et ≈ 166 N.

::::

**Conclusion.** Le palan à 2 brins demande ≈ 319 N, au-dessus de 250 N ; le palan à 3 brins demande ≈ 217 N : c'est le plus petit qui convient.

:::

```python run
LOAD_N = 600
LIFT_M = 0.5
PULLEY_EFFICIENCY = 0.96
PULL_LIMIT_N = 250


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


for falls in range(1, 5):
    factors = [PULLEY_EFFICIENCY**k for k in range(1, falls + 1)]
    pull = LOAD_N / sum(factors)
    verdict = "convient" if pull <= PULL_LIMIT_N else "trop dur"
    print(f"{falls} brin(s) : idéal {fr(LOAD_N / falls)} N, "
          f"réel {fr(pull)} N, corde {fr(falls * LIFT_M, 1)} m, {verdict}")
```

![Effort à exercer pour lever 600 N avec 1, 2, 3 ou 4 brins : idéal 600, 300, 200 et 150 N ; avec des poulies à 0,96, réel 625, ≈ 319, ≈ 217 et ≈ 166 N ; l'opérateur ne doit pas dépasser 250 N : il faut au moins 3 brins](img/pou-graphe-ex1.svg)

**Sur le graphe.**

- **Les barres bleues.** L'effort idéal est divisé par le nombre de brins.
- **Les barres orange.** Le frottement des poulies ajoute d'environ 4 % à environ 11 % à l'effort.
- **La ligne rouge.** C'est la limite de 250 N.
- **Interprétation.** Seuls les palans à 3 et 4 brins passent sous la limite : on choisit celui à 3 brins, qui demande moins de corde.

## Exercice 3 — La courroie de la perceuse à colonne

**Difficulté : 3/5**

Le moteur d'une perceuse à colonne fournit 1 500 W à 1 450 tr/min. Sa poulie de 80 mm entraîne, par une courroie plate, la poulie de broche de 200 mm. L'entraxe, distance entre les axes, vaut 400 mm. La courroie a un rendement de 0,96 et un coefficient d'adhérence $f = 0{,}3$.

1. Calculer la vitesse de la broche et la vitesse de la courroie.
2. Calculer le couple moteur, la puissance et le couple reçus par la broche.
3. Calculer l'angle d'enroulement sur la petite poulie, puis les tensions $T_1$ et $T_2$ à la limite du glissement.

**Solution**

1. $N_2 = 1\,450 \times 80 / 200 = 580$ tr/min ; $V = \pi \times 0{,}08 \times 1\,450 / 60 \approx 6{,}07$ m/s.

2. $\omega_1 = 1\,450 \times 2\pi / 60 \approx 151{,}8$ rad/s, $C_1 = 1\,500 / 151{,}8 \approx 9{,}88$ N·m ; $\mathcal{P}_2 = 0{,}96 \times 1\,500 = 1\,440$ W ; $\omega_2 \approx 60{,}7$ rad/s, $C_2 = 1\,440 / 60{,}7 \approx 23{,}7$ N·m.

3. $\theta = \pi - 2 \arcsin(120 / 800) \approx 2{,}840$ rad, soit ≈ 162,7° ; $e^{0{,}3 \, \theta} \approx 2{,}345$ ; $T_1 - T_2 = 9{,}88 / 0{,}04 \approx 247$ N ; $T_2 \approx 184$ N et $T_1 \approx 431$ N.

::: demonstration

**Données.** $\mathcal{P}_1 = 1\,500$ W ; $N_1 = 1\,450$ tr/min ; $d_1 = 0{,}08$ m ; $d_2 = 0{,}2$ m ; $a = 0{,}4$ m ; $\eta_c = 0{,}96$ ; $f = 0{,}3$.

**On cherche.** Les vitesses, les couples, puis les tensions à la limite du glissement.

**Raisonnement.** Démonstration directe : on part de la vitesse commune de la courroie, on fait le bilan de puissance, puis on résout le système des deux tensions.

:::: calcul Vitesses
- [3] La courroie a la même vitesse sur les deux poulies :

  $$\frac{N_2}{N_1} = \frac{d_1}{d_2} \qquad V = \frac{\pi \, d_1 \, N_1}{60}$$

- [4] $N_2 = 1\,450 \times 0{,}08 / 0{,}2 = 580$ tr/min ; $V = \pi \times 0{,}08 \times 1\,450 / 60 \approx 6{,}07$ m/s.
- [1] La broche tourne à 580 tr/min ; la courroie avance à ≈ 6,07 m/s.

::::

:::: calcul Couples et puissance
- [3] La puissance est le couple fois la vitesse angulaire, et la courroie en garde la fraction $\eta_c$ :

  $$C_1 = \frac{\mathcal{P}_1}{\omega_1} \qquad \mathcal{P}_2 = \eta_c \, \mathcal{P}_1 \qquad C_2 = \frac{\mathcal{P}_2}{\omega_2}$$

- [4] $C_1 = 1\,500 / 151{,}84 \approx 9{,}88$ N·m ; $\mathcal{P}_2 = 0{,}96 \times 1\,500 = 1\,440$ W ; $C_2 = 1\,440 / 60{,}74 \approx 23{,}7$ N·m.
- [2] $C_2 = \eta_c \, C_1 \, d_2 / d_1 = 0{,}96 \times 9{,}88 \times 2{,}5 \approx 23{,}7$ N·m : les deux chemins donnent le même couple.
- [1] La broche reçoit 1 440 W et ≈ 23,7 N·m.

::::

:::: calcul Tensions à la limite du glissement
- [3] On calcule l'angle d'enroulement, puis on résout le système formé par le couple et la formule d'Euler :

  $$\theta = \pi - 2 \arcsin \frac{d_2 - d_1}{2 \, a} \qquad T_1 - T_2 = \frac{C_1}{R_1} \qquad T_2 = \frac{T_1 - T_2}{e^{f \theta} - 1}$$

- [4] $\theta = \pi - 2 \arcsin(0{,}15) \approx 2{,}840$ rad ; $e^{0{,}3 \, \theta} \approx 2{,}345$ ; $T_1 - T_2 = 9{,}88 / 0{,}04 \approx 247$ N ; $T_2 = 247 / 1{,}345 \approx 184$ N ; $T_1 = 184 + 247 = 431$ N.
- [1] À la limite du glissement, le brin tendu tire ≈ 431 N et le brin mou ≈ 184 N.

::::

**Conclusion.** La broche tourne à 580 tr/min avec ≈ 23,7 N·m. Le brin mou doit garder au moins ≈ 184 N, sinon la courroie patine.

:::

```python run
from math import asin, exp, pi

MOTOR_POWER_W = 1500
MOTOR_RPM = 1450
DRIVER_DIAMETER_M = 0.08
DRIVEN_DIAMETER_M = 0.2
CENTRE_DISTANCE_M = 0.4
BELT_EFFICIENCY = 0.96
FRICTION = 0.3


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


def omega(rpm):
    return 2 * pi * rpm / 60


driven_rpm = MOTOR_RPM * DRIVER_DIAMETER_M / DRIVEN_DIAMETER_M
belt_speed = pi * DRIVER_DIAMETER_M * MOTOR_RPM / 60
motor_torque = MOTOR_POWER_W / omega(MOTOR_RPM)
driven_torque = BELT_EFFICIENCY * MOTOR_POWER_W / omega(driven_rpm)
gap = DRIVEN_DIAMETER_M - DRIVER_DIAMETER_M
wrap = pi - 2 * asin(gap / (2 * CENTRE_DISTANCE_M))
difference = motor_torque / (DRIVER_DIAMETER_M / 2)
slack = difference / (exp(FRICTION * wrap) - 1)
print(f"broche : {fr(driven_rpm)} tr/min ; courroie : {fr(belt_speed, 2)} m/s")
print(f"C1 = {fr(motor_torque, 2)} N·m ; C2 = {fr(driven_torque, 1)} N·m")
print(f"enroulement : {fr(wrap, 3)} rad")
print(f"T1 = {fr(slack + difference)} N ; T2 = {fr(slack)} N")
```

![Transmission de la perceuse à colonne : poulie motrice de 80 mm à 1 450 tr/min, poulie menée de 200 mm à 580 tr/min, entraxe 400 mm ; la courroie enveloppe la petite poulie sur ≈ 162,7° ; le moteur fournit 1 500 W et C₁ ≈ 9,88 N·m ; le brin tendu tire T₁ ≈ 431 N, le brin mou T₂ ≈ 184 N, T₁ − T₂ ≈ 247 N ; la broche reçoit 1 440 W et C₂ ≈ 23,7 N·m](img/pou-graphe-ex2.svg)

**Sur le schéma.**

- **Le brin du bas.** Le moteur tourne dans le sens horaire : il tire sur le brin du bas, qui devient le brin tendu.
- **L'arc vert.** La courroie n'enveloppe que ≈ 162,7° de la petite poulie : c'est elle qui glisserait la première.
- **Interprétation.** Un entraxe plus grand augmente θ, donc le couple transmissible. Un galet tendeur, petite roue libre qui appuie sur le brin mou depuis l'extérieur, a le même effet.

## Exercice 4 — Une transmission par courroie qui double le couple

**Difficulté : 3/5**

**Énoncé.** Un moteur de 3 kW tourne à 1450 tr/min. Sa poulie de 125 mm entraîne une poulie menée de 250 mm, par une courroie trapézoïdale de rendement 0,96. Une courroie **trapézoïdale** a une section en forme de V, qui se coince dans la gorge des poulies. On néglige le glissement.

1. Calculer la fréquence de rotation de la poulie menée.
2. Calculer la vitesse $V$ de la courroie.
3. Calculer le couple sur l'arbre moteur, puis sur l'arbre mené.

**Solution**

1. **Fréquence.** $N_2 = 1450 \times 125 / 250 = 725$ tr/min.
2. **Courroie.** $V = \pi \, d_1 \, N_1 / 60 = \pi \times 0{,}125 \times 1450 / 60 \approx 9{,}49$ m/s.
3. **Couples.** $C_1 = 3000 / \omega_1 \approx 19{,}8$ N·m ; $C_2 = 0{,}96 \times 3000 / \omega_2 \approx 37{,}9$ N·m : le couple double presque, la vitesse est divisée par 2.

::: demonstration

**Données.** $\mathcal{P}_1 = 3$ kW ; $N_1 = 1450$ tr/min ; $d_1 = 125$ mm ; $d_2 = 250$ mm ; $\eta_c = 0{,}96$.

**On cherche.** $N_2$, la vitesse de la courroie et les couples $C_1$ et $C_2$.

**Raisonnement.** Démonstration directe : la courroie, sans glissement, impose la même vitesse au bord des deux poulies. La puissance de sortie vaut celle d'entrée multipliée par le rendement, et $\mathcal{P} = C \, \omega$ donne les couples.

**Étape 1, rapport de transmission.** La courroie a la même vitesse sur les deux poulies, $\pi \, d_1 \, N_1 / 60 = \pi \, d_2 \, N_2 / 60$. On en tire :

$$N_2 = N_1 \, \frac{d_1}{d_2} \qquad V = \frac{\pi \, d_1 \, N_1}{60}$$

**Étape 2, couples.** Chaque couple est une puissance divisée par une vitesse angulaire :

$$C_1 = \frac{\mathcal{P}_1}{\omega_1} \qquad C_2 = \frac{\eta_c \, \mathcal{P}_1}{\omega_2}$$

**Étape 3, les vitesses en nombres.**

$$N_2 = 1450 \times \frac{125}{250} = 725 \text{ tr/min} \qquad V = \frac{\pi \times 0{,}125 \times 1450}{60} \approx 9{,}49 \text{ m/s}$$

**Étape 4, les couples en nombres.** On convertit les vitesses : $\omega_1 = 2 \pi \times 1450 / 60 \approx 151{,}8$ rad/s et $\omega_2 = 2 \pi \times 725 / 60 \approx 75{,}9$ rad/s. La poulie menée reçoit $0{,}96 \times 3000 = 2880$ W :

$$C_1 \approx \frac{3000}{151{,}8} \approx 19{,}8 \text{ N·m} \qquad C_2 \approx \frac{2880}{75{,}9} \approx 37{,}9 \text{ N·m}$$

**Conclusion.** La poulie menée tourne à 725 tr/min avec ≈ 37,9 N·m, contre ≈ 19,8 N·m sur l'arbre moteur. La courroie défile à ≈ 9,49 m/s.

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
print(f"poulie menée : {fr(driven_rpm, 0)} tr/min")
print(f"courroie : {fr(belt_speed, 2)} m/s")
print(f"couple moteur : {fr(motor_torque)} N·m")
print(f"couple mené : {fr(driven_torque)} N·m")
```

![Exercice 4 : courroie entre une poulie motrice de 125 mm à 1450 tr/min (couple ≈ 19,8 N·m) et une poulie menée de 250 mm à 725 tr/min (couple ≈ 37,9 N·m) ; courroie à ≈ 9,49 m/s ; rendement 0,96](img/pou-reduction.svg)

**Sur le schéma.**

- **Petite poulie.** Elle tourne vite, 1450 tr/min, avec un petit couple, ≈ 19,8 N·m.
- **Grande poulie.** Deux fois plus grande, elle tourne deux fois moins vite, avec presque deux fois plus de couple.
- **Interprétation.** Sans le rendement de 0,96, le couple doublerait exactement ; les pertes de la courroie en prennent 4 %.

## Exercice 5 — Le rendement d'un palan réel

**Difficulté : 4/5**

**Énoncé.** Un treuil lève une charge de 300 kg à 0,05 m/s avec un palan à 4 brins. Chaque poulie a un rendement de 0,95 : la tension d'un brin vaut 0,95 fois celle du brin précédent, du côté du treuil. On prend $g = 9{,}81$ N/kg.

1. Le brin tiré a une tension $F$. Exprimer les tensions des 4 brins porteurs en fonction de $F$.
2. En déduire l'effort $F$ et le comparer à l'effort du palan idéal.
3. Calculer le rendement du palan, puis vérifier par un bilan de puissance.

**Solution**

1. **Tensions.** $0{,}95 \, F$, $0{,}95^2 \, F$, $0{,}95^3 \, F$ et $0{,}95^4 \, F$.
2. **Effort.** Leur somme équilibre le poids : $F \times 3{,}524 = 2943$, d'où $F \approx 835$ N, contre 735,75 N pour le palan idéal.
3. **Rendement.** $\eta_{\text{palan}} = 3{,}524 / 4 \approx 0{,}881$. Puissance fournie : $835 \times 0{,}2 \approx 167$ W ; puissance utile : $2943 \times 0{,}05 \approx 147$ W ; $147 / 167 \approx 0{,}88$ : les deux calculs s'accordent.

::: demonstration

**Données.** $m = 300$ kg ; $v = 0{,}05$ m/s ; $n = 4$ brins ; rendement par poulie $\eta = 0{,}95$ ; $g = 9{,}81$ N/kg.

**On cherche.** L'effort $F$ et le rendement du palan.

**Raisonnement.** Démonstration directe : on suit la tension de poulie en poulie, on écrit l'équilibre de la moufle, puis on compare puissance utile et puissance fournie.

**Étape 1, tensions.** Chaque poulie multiplie la tension par $\eta$ : les brins porteurs ont pour tensions $F \eta$, $F \eta^2$, $F \eta^3$ et $F \eta^4$.

**Étape 2, équilibre de la moufle.** La somme des tensions équilibre le poids :

$$F \, (\eta + \eta^2 + \eta^3 + \eta^4) = m \, g$$

**Étape 3, rendement.** Pour une même longueur tirée, c'est l'effort idéal divisé par l'effort réel :

$$\eta_{\text{palan}} = \frac{m \, g / 4}{F} = \frac{\eta + \eta^2 + \eta^3 + \eta^4}{4}$$

**Étape 4, les nombres.** La somme vaut $0{,}95 + 0{,}9025 + 0{,}8574 + 0{,}8145 \approx 3{,}524$, et le poids $300 \times 9{,}81 = 2943$ N :

$$F \approx \frac{2943}{3{,}524} \approx 835 \text{ N} \qquad \eta_{\text{palan}} \approx \frac{3{,}524}{4} \approx 0{,}881$$

**Étape 5, bilan de puissance.** La corde défile à $4 \times 0{,}05 = 0{,}2$ m/s. On compare la puissance fournie $\mathcal{P}_f$ et la puissance utile $\mathcal{P}_u$ :

$$\mathcal{P}_f = 835 \times 0{,}2 \approx 167 \text{ W} \qquad \mathcal{P}_u = 2943 \times 0{,}05 \approx 147 \text{ W} \qquad \frac{147}{167} \approx 0{,}88$$

**Conclusion.** Il faut tirer ≈ 835 N au lieu de 735,75 N ; le palan a un rendement de ≈ 0,881.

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
tensions = " ; ".join(f"{fr(k * pull, 0)} N" for k in factors)
print(f"tensions des brins : {tensions}")
print(f"effort réel : {fr(pull)} N ; idéal : {fr(ideal_pull, 2)} N")
print(f"rendement : {fr(efficiency, 3)}")
supplied = pull * ROPE_FALLS * LIFT_SPEED
useful = weight * LIFT_SPEED
print(f"puissance fournie : {fr(supplied)} W ; utile : {fr(useful)} W")
print(f"rapport : {fr(useful / supplied, 3)}")
```

![Exercice 5 : tensions des 4 brins porteurs d'un palan réel, rendement 0,95 par poulie, effort F ≈ 835 N ; brins à ≈ 793, 754, 716 et 680 N, dont la somme équilibre 2943 N ; palan idéal à 735,75 N par brin ; rendement ≈ 0,881](img/pou-palan-reel.svg)

**Sur le graphe.**

- **Barres bleues.** Les tensions des brins porteurs diminuent de 5 % d'une poulie à la suivante.
- **Ligne grise.** Le palan idéal aurait 4 brins égaux à 735,75 N.
- **Interprétation.** Plus on ajoute de brins, plus le dernier porte peu. Au-delà d'un certain nombre, un brin de plus ne réduit presque plus l'effort.

## Exercice 6 — Le palan électrique de l'atelier

**Difficulté : 4/5**

L'atelier installe un palan électrique pour lever des moules de 500 kg à 6 m/min. On prend $g = 9{,}81$ N/kg.

- **Motoréducteur.** C'est un moteur suivi d'un réducteur, une boîte d'engrenages qui ralentit la rotation. Le réducteur a un rendement de 0,90, et son arbre de sortie tourne à 75 tr/min.
- **Courroie.** De rendement 0,96, elle relie la poulie de sortie, de 100 mm, à une poulie fixée sur le tambour.
- **Tambour.** De diamètre 160 mm, il enroule le câble.
- **Palan.** Le câble passe sur une poulie de renvoi, puis forme un palan à 2 brins. Chaque poulie a un rendement de 0,96.

![Palan électrique de l'atelier : un motoréducteur tourne à 75 tr/min, rendement 0,90 ; une courroie relie sa poulie de 100 mm à la poulie menée, de diamètre d₂ à choisir, calée sur le tambour de Ø 160 mm ; le câble part du tambour, passe sur une poulie de renvoi fixée à la poutre, descend à la moufle mobile puis remonte à un point fixe : 2 brins portent le moule de 500 kg, qui doit monter à 6 m/min](img/pou-montage.svg)

1. Calculer l'effort dans le câble à l'enroulement sur le tambour et la vitesse du câble.
2. Calculer la vitesse de rotation et le couple du tambour. Choisir le diamètre de la poulie menée parmi ceux du catalogue, 280, 315 et 355 mm, puis recalculer la vitesse de levage.
3. Calculer la puissance que le moteur doit fournir au réducteur. Choisir entre un moteur de 0,55 kW et un moteur de 0,75 kW.

**Solution**

1. $P = 500 \times 9{,}81 = 4\,905$ N ; les deux brins passent sur 2 poulies (le renvoi et la moufle) : $F = 4\,905 / (0{,}96 + 0{,}9216) \approx 2\,607$ N. Le câble va 2 fois plus vite que la charge : $2 \times 0{,}1 = 0{,}2$ m/s.

2. $\omega = 0{,}2 / 0{,}08 = 2{,}5$ rad/s, soit ≈ 23,9 tr/min ; $C = 2\,606{,}8 \times 0{,}08 \approx 208{,}5$ N·m. Il faudrait $d_2 = 100 \times 75 / 23{,}87 \approx 314$ mm : on prend 315 mm. Le tambour tourne alors à ≈ 23,81 tr/min, et la charge monte à ≈ 5,98 m/min.

3. Au tambour : $2\,607 \times 0{,}1995 \approx 520$ W ; à la sortie du moteur : $520 / (0{,}96 \times 0{,}90) \approx 602$ W. Le moteur de 0,55 kW est trop faible : on prend 0,75 kW.

   Vérification : la charge reçoit $4\,905 \times 0{,}0997 \approx 489$ W. Le palan a un rendement de $1{,}8816 / 2 = 0{,}9408$, donc le rendement global vaut $0{,}90 \times 0{,}96 \times 0{,}9408 \approx 0{,}813$.

::: demonstration

**Données.** $m = 500$ kg ; $v = 0{,}1$ m/s ; $n = 2$ brins ; $\eta = 0{,}96$ par poulie ; tambour de diamètre $D = 0{,}16$ m, donc de rayon $R = 0{,}08$ m ; $N_1 = 75$ tr/min ; $d_1 = 0{,}1$ m ; $\eta_c = 0{,}96$ ; réducteur $\eta_r = 0{,}90$.

**On cherche.** L'effort et la vitesse du câble, le diamètre $d_2$, puis la puissance du moteur.

**Raisonnement.** Démonstration directe : on remonte la chaîne, de la charge vers le moteur.

:::: calcul Effort et vitesse du câble
- [3] Le câble passe sur une poulie avant le premier brin et sur deux avant le second. Il raccourcit de $n$ fois la montée de la charge :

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

  $$\mathcal{P}_{\text{tambour}} = F \, v_{\text{câble}} \qquad \mathcal{P}_{\text{moteur}} = \frac{\mathcal{P}_{\text{tambour}}}{\eta_c \, \eta_r}$$

- [4] $\mathcal{P}_{\text{tambour}} = 2\,607 \times 0{,}1995 \approx 520$ W ; $\mathcal{P}_{\text{moteur}} = 520 / (0{,}96 \times 0{,}90) \approx 602$ W.
- [2] Utile : $4\,905 \times 0{,}0997 \approx 489$ W ; le rendement global vaut $0{,}90 \times 0{,}96 \times 0{,}9408 \approx 0{,}813$, et $0{,}813 \times 602 \approx 489$ W : le bilan est fermé.
- [1] Le moteur doit fournir ≈ 602 W : on choisit 0,75 kW.

::::

**Conclusion.** Le câble tire ≈ 2 607 N, et une poulie menée de 315 mm donne ≈ 5,98 m/min. Le moteur doit fournir ≈ 602 W : on installe celui de 0,75 kW.

:::

```python run
from math import pi

LOAD_KG = 500
GRAVITY = 9.81            # N/kg
LIFT_SPEED = 0.1          # m/s
ROPE_FALLS = 2
PULLEY_EFFICIENCY = 0.96
BELT_EFFICIENCY = 0.96
GEARBOX_EFFICIENCY = 0.90
DRUM_RADIUS_M = 0.08
DRIVER_RPM = 75
DRIVER_DIAMETER_MM = 100
CHOSEN_DIAMETER_MM = 315


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


weight = LOAD_KG * GRAVITY
pull = weight / (PULLEY_EFFICIENCY + PULLEY_EFFICIENCY**2)
wanted_rpm = ROPE_FALLS * LIFT_SPEED / DRUM_RADIUS_M * 60 / (2 * pi)
wanted_diameter = DRIVER_DIAMETER_MM * DRIVER_RPM / wanted_rpm
drum_rpm = DRIVER_RPM * DRIVER_DIAMETER_MM / CHOSEN_DIAMETER_MM
rope_speed = drum_rpm * 2 * pi / 60 * DRUM_RADIUS_M
lift_speed = rope_speed / ROPE_FALLS
motor = pull * rope_speed / (BELT_EFFICIENCY * GEARBOX_EFFICIENCY)
print(f"câble : {fr(pull)} N ; couple : {fr(pull * DRUM_RADIUS_M, 1)} N·m")
print(f"diamètre voulu : {fr(wanted_diameter)} mm")
print(f"levage : {fr(60 * lift_speed, 2)} m/min ; moteur : {fr(motor)} W")
print(f"rendement global : {fr(weight * lift_speed / motor, 3)}")
```

![Flux de puissance du palan électrique : le moteur fournit ≈ 602 W ; le réducteur en perd ≈ 60 W, il reste ≈ 542 W ; la courroie en perd ≈ 22 W, il reste ≈ 520 W au tambour ; le palan en perd ≈ 31 W ; ≈ 489 W lèvent le moule de 500 kg à ≈ 5,98 m/min ; rendement global ≈ 0,813](img/pou-graphe-ex3.svg)

**Sur le schéma.**

- **La bande bleue.** De ≈ 602 W au moteur, ≈ 489 W arrivent au moule.
- **La plus grosse perte.** Le réducteur perd ≈ 60 W, plus que la courroie et le palan réunis.
- **Interprétation.** Le moteur de 0,55 kW serait surchargé d'environ 9 %. Celui de 0,75 kW peut fournir environ 25 % de plus que les ≈ 602 W nécessaires : c'est une marge pour les démarrages.

## Exercice 7 — La tension de pose d'une courroie plate (exercice pivot : éviter le patinage)

**Difficulté : 5/5**

**Énoncé.** Une courroie plate relie une poulie motrice de diamètre 100 mm à une poulie menée de diamètre 300 mm. Elle doit transmettre un couple de 15 N·m sur la petite poulie. Le coefficient d'adhérence entre la courroie et les poulies vaut $f = 0{,}3$. Le bureau d'études hésite entre deux entraxes $a$, 500 mm et 350 mm.

- **Limite du patinage.** Les tensions des brins tendu et mou vérifient $T_1 / T_2 = e^{f \theta}$, où $\theta$ est l'angle d'enroulement sur la petite poulie, en radians.
- **Réglage.** On règle la courroie à l'arrêt par sa **tension de pose** $T_0$. On admet que $T_0 = (T_1 + T_2) / 2$ : en marche, un brin gagne en tension ce que l'autre perd.

![Exercice 7 : courroie plate ouverte entre une poulie de 100 mm et une poulie de 300 mm, entraxe a ; l'angle d'enroulement θ sur la petite poulie vaut π − 2β, avec sin β = (R₂ − R₁) / a ; brin tendu T₁ et brin mou T₂](img/pou-enroulement.svg)

**Rappel.** [Dans un triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md), si l'on connaît le sinus d'un angle aigu, la touche Arcsin de la calculatrice donne cet angle. Ici, réglez-la en radians.

**Rappel.** [La fonction exponentielle](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) est strictement croissante : un angle d'enroulement plus petit donne un rapport $e^{f \theta}$ plus petit.

1. Montrer que l'angle d'enroulement sur la petite poulie vaut $\theta = \pi - 2 \beta$, avec $\sin \beta = (R_2 - R_1) / a$. Le calculer pour les deux entraxes.
2. Calculer la différence des tensions $T_1 - T_2$ imposée par le couple.
3. Pour chaque entraxe, calculer $T_1$ et $T_2$ à la limite du patinage, puis la tension de pose minimale.
4. Choisir l'entraxe et la tension de pose.

**Solution**

1. **Angle.** Pour 500 mm : $\sin \beta = 0{,}1 / 0{,}5 = 0{,}2$, $\beta \approx 0{,}201$ rad, $\theta \approx 2{,}739$ rad (≈ 156,9°). Pour 350 mm : $\beta \approx 0{,}290$ rad, $\theta \approx 2{,}562$ rad (≈ 146,8°).
2. **Couple.** $C_1 = (T_1 - T_2) \, R_1$, donc $T_1 - T_2 = 15 / 0{,}05 = 300$ N.
3. **Tensions.** À 500 mm, $e^{0{,}3 \times 2{,}739} \approx 2{,}274$ : $T_2 \approx 300 / 1{,}274 \approx 235$ N, $T_1 \approx 535$ N, $T_0 \approx 385$ N. À 350 mm, $e^{f \theta} \approx 2{,}157$ : $T_2 \approx 259$ N, $T_1 \approx 559$ N, $T_0 \approx 409$ N.
4. **Choix.** L'entraxe de 500 mm enroule mieux la courroie : il demande une tension de pose plus faible, donc moins d'effort sur les roulements.

**Décision : retenir l'entraxe de 500 mm et régler la tension de pose à 390 N au moins.** Le calcul donne ≈ 385,4 N, sans aucune marge : on arrondit donc vers le haut. À 350 mm, il faudrait plus de 409 N, et les roulements seraient plus chargés.

::: demonstration

**Données.** $R_1 = 0{,}05$ m ; $R_2 = 0{,}15$ m ; $C_1 = 15$ N·m sur la petite poulie ; $f = 0{,}3$ ; entraxe $a = 0{,}5$ m ou $0{,}35$ m ; à la limite, $T_1 = T_2 \, e^{f \theta}$.

**On cherche.** L'angle d'enroulement, les tensions et la tension de pose minimale pour chaque entraxe.

**Raisonnement.** Démonstration directe : un triangle rectangle donne l'inclinaison $\beta$ des brins et l'angle $\theta$. On résout ensuite le système formé par le couple et la limite d'adhérence.

**Étape 1, géométrie.** Chaque brin est tangent aux deux poulies. En le faisant glisser de $R_1$ jusqu'au centre de la petite poulie, on forme un triangle rectangle d'hypoténuse $a$ et de côté opposé $R_2 - R_1$ :

$$\sin \beta = \frac{R_2 - R_1}{a}$$

Chaque brin est incliné de $\beta$. La petite poulie perd donc $2 \beta$ d'enroulement par rapport à un demi-tour :

$$\theta = \pi - 2 \beta$$

:::: calcul Les tensions en symboles
- [3] Le couple vient de la différence des tensions :

  $$T_1 - T_2 = \frac{C_1}{R_1}$$

- [3] À la limite, on remplace $T_1$ par $T_2 \, e^{f \theta}$ :

  $$T_2 \, e^{f \theta} - T_2 = \frac{C_1}{R_1}$$

- [4] On factorise $T_2$, puis on divise par $e^{f \theta} - 1$, qui est positif car $f \theta > 0$ :

  $$T_2 = \frac{C_1 / R_1}{e^{f \theta} - 1}$$

- [1] On en tire la tension de pose :

  $$T_0 = \frac{T_1 + T_2}{2} = T_2 + \frac{C_1}{2 \, R_1}$$

::::

:::: calcul Les nombres pour les deux entraxes
- [3] La différence des tensions est la même dans les deux cas : $15 / 0{,}05 = 300$ N.
- [4] À 500 mm : $\beta = \arcsin(0{,}2) \approx 0{,}20136$ rad ; $\theta \approx 2{,}7389$ rad ; $e^{0{,}3 \times 2{,}7389} \approx 2{,}2743$ ; $T_2 \approx 300 / 1{,}2743 \approx 235{,}4$ N ; $T_1 \approx 535{,}4$ N.
- [4] À 350 mm : $\beta = \arcsin(0{,}1 / 0{,}35) \approx 0{,}2898$ rad ; $\theta \approx 2{,}562$ rad ; $e^{0{,}3 \times 2{,}562} \approx 2{,}157$ ; $T_2 \approx 300 / 1{,}157 \approx 259{,}3$ N ; $T_1 \approx 559{,}3$ N.
- [1] On ajoute 150 N à $T_2$ : $T_0 \approx 385{,}4$ N à 500 mm et $T_0 \approx 409{,}3$ N à 350 mm.

::::

**Conclusion.** Un entraxe plus grand augmente l'enroulement et le rapport $e^{f \theta}$ : la tension de pose minimale passe de ≈ 409,3 N à 350 mm à ≈ 385,4 N à 500 mm.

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
    print(f"entraxe {fr(centre_distance * 1000, 0)} mm : "
          f"θ = {fr(wrap, 3)} rad ({fr(degrees(wrap))}°), "
          f"e^(fθ) = {fr(ratio, 3)}")
    print(f"  T1 = {fr(tight)} N, T2 = {fr(slack)} N, "
          f"T0 = {fr((tight + slack) / 2)} N")
```

![Exercice 7 : tension de pose minimale en fonction de l'entraxe, de 250 à 800 mm, pour transmettre 15 N·m avec f = 0,3 ; ≈ 409 N à 350 mm et ≈ 385 N à 500 mm ; la tension baisse quand l'entraxe augmente, car l'angle d'enroulement grandit](img/pou-enroulement-graphe.svg)

**Sur le graphe.**

- **La courbe bleue.** La tension de pose minimale diminue quand l'entraxe augmente, de plus en plus lentement.
- **Les deux points.** ≈ 409 N à 350 mm, ≈ 385 N à 500 mm.
- **Interprétation.** De 500 à 800 mm, on ne gagne plus que ≈ 18 N, alors que la machine s'allonge : 500 mm est un bon compromis.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un palan idéal à 3 brins lève une charge de 900 N de 2 m. Calculez l'effort et la longueur de corde à tirer.
2. Un palan à 2 brins lève 1 710 N. Chaque poulie a un rendement de 0,9. Calculez l'effort réel et le rendement du palan.
3. Une poulie motrice de 100 mm, à 1 500 tr/min, entraîne une poulie de 250 mm. Lina affirme : « La grande poulie tourne à 3 750 tr/min. » Vrai ou faux ? Justifiez.
4. Une courroie a des tensions de 500 N et 200 N. La poulie motrice a un rayon de 50 mm. Calculez le couple moteur.
5. Cette question vient du cours sur la puissance et le rendement. Un arbre tourne à 100 rad/s avec un couple de 20 N·m. Calculez sa puissance.

**Solution**

1. **300 N et 6 m.** On divise 900 par 3 et on multiplie 2 par 3. À revoir : [La règle d'or du palan idéal](#la-regle-d-or-du-palan-ideal).
2. **1 000 N et 0,855.** La somme 0,9 + 0,81 vaut 1,71. On divise 1 710 par 1,71, puis 1,71 par 2. À revoir : [Le palan réel et son rendement](#le-palan-reel-et-son-rendement).
3. **Faux.** La grande poulie tourne moins vite : 1 500 fois 100, divisé par 250, soit 600 tr/min. À revoir : [Le rapport de transmission d'une courroie](#le-rapport-de-transmission-d-une-courroie).
4. **15 N·m.** On multiplie la différence, 300 N, par 0,05 m. À revoir : [Les tensions de la courroie](#les-tensions-de-la-courroie).
5. **2 000 W.** On multiplie le couple par la vitesse angulaire. À revoir : [puissance, couple et rendement d'une chaîne](puissance-rendement.md).

## L'essentiel

- Un palan idéal divise l'effort par le nombre de brins et multiplie la corde tirée d'autant.
  - $\boldsymbol{F = \dfrac{P}{n}}$
  - $\boldsymbol{L = n \, h}$
- Le travail se conserve : un palan ne crée pas d'énergie.
  - $\boldsymbol{F \times L = P \times h}$
- Chaque poulie retire une part de la tension.
  - $\boldsymbol{F = \dfrac{P}{\eta + \eta^2 + \cdots + \eta^n}}$
- Une courroie sans glissement impose la même vitesse aux bords des deux poulies : la grande tourne moins vite.
  - $\boldsymbol{\dfrac{N_2}{N_1} = \dfrac{d_1}{d_2}}$
- Le couple vient de la différence des tensions, limitée par l'adhérence.
  - $\boldsymbol{C_1 = (T_1 - T_2) \, R_1}$
  - $\boldsymbol{\dfrac{T_1}{T_2} \le e^{f \theta}}$
- Image mentale : une balance à deux plateaux, la force d'un côté, le déplacement de l'autre. Ce qu'on retire à l'un, on l'ajoute à l'autre.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Effort et corde d'un palan idéal | $F = P / n$, $L = n \, h$ | Exercice 1 |
| Choisir un nombre de brins | $F = P / (\eta + \cdots + \eta^n)$ sous la limite d'effort | Exercice 2 |
| Couple moteur à partir des tensions | $C_1 = (T_1 - T_2) \, R_1$ | Les formules |
| Trouver une vitesse de broche | $N_2 = N_1 \, d_1 / d_2$ | Exercice 3 |
| Vérifier qu'une courroie ne patine pas | $T_1 / T_2 \le e^{f \theta}$ | Exercice 3 |
| Couple après une courroie | $C_2 = \eta_c \, C_1 \, d_2 / d_1$ | Exercice 4 |
| Rendement d'un palan réel | $(\eta + \eta^2 + \cdots + \eta^n) / n$ | Exercice 5 |
| Choisir un diamètre de poulie | $d_2 = d_1 \, N_1 / N_2$, puis le diamètre voisin du catalogue | Exercice 6 |
| Choisir le moteur d'un palan | $\mathcal{P}_{\text{moteur}} = F \, v_{\text{câble}} / (\eta_c \, \eta_r)$ | Exercice 6 |
| Régler la tension de pose | $\theta = \pi - 2 \beta$, $T_0 = T_2 + C_1 / (2 R_1)$, arrondi vers le haut | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Université du Mans, *Poulies*, physique animée](https://ressources.univ-lemans.fr/AccesLibre/UM/Pedago/physique/02b/meca/poulies.html) : conservation du travail et poulie mobile, pour « La règle d'or du palan idéal ».
- [Delphine Chareyron, Hélène Horsin Molinaro et Bernard Multon, *Comment définir le rendement d'un convertisseur d'énergie ?*, École normale supérieure Paris-Saclay, 2021](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/12858/12858-les-chiffres-de-lenergie-comment-definir-le-rendement-dun-convertisseur-denergie-ensps.pdf) : définition du rendement, pour « L'effort et le rendement du palan réel ».
- [Ahmed Kovacevic, *Mechanical Analysis: Belt and chain drives*, City, University of London (en anglais)](https://www.staff.city.ac.uk/~ra600/ME2105/Analysis/ME2104-A-3.pdf) : formules de la courroie, pour « Vitesses et couples de part et d'autre d'une courroie » et « Le couple et l'angle d'enroulement ».
- [Carol Livermore, *Mechanics and Materials I*, leçon 4 « Friction », Massachusetts Institute of Technology, 2006 (en anglais)](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/95f00a0577d6a6d1dd5c953188ae62e7_lec4.pdf) : méthode reprise dans « La formule d'Euler ».

## Vidéos et liens

- [Vidéo — CliPeDia : les poulies, principe du palan](https://www.youtube.com/watch?v=felJ_SJngSY)
- [Vidéo — Commissariat à l'énergie atomique et aux énergies alternatives (CEA) : soulever une tonne avec quelques poulies](https://www.youtube.com/watch?v=zA0AjcZM9sQ)
- [Vidéo — tec-science : démonstration de la formule d'Euler pour une courroie (en anglais)](https://www.youtube.com/watch?v=Q3WTua0-tWY)
- [Vidéos : palan et poulie mobile, effort et longueur de corde (YouTube)](https://www.youtube.com/results?search_query=palan+poulie+mobile+force+nombre+de+brins)
- [Vidéos : transmission poulie courroie, rapport de réduction (YouTube)](https://www.youtube.com/results?search_query=transmission+poulie+courroie+rapport+de+r%C3%A9duction)
- [Vidéos : tensions d'une courroie, formule d'Euler (YouTube)](https://www.youtube.com/results?search_query=tension+courroie+brin+tendu+brin+mou+formule+euler)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
