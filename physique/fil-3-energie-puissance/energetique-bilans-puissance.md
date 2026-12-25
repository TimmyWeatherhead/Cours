---
id: Timmy-PHY-ENE-EBIL-001
titre: Énergétique (F314) : bilans de puissance et choix d'un moteur
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, F314, énergétique, bilan de puissance, puissance de coupe, rendement, intégrale, choix d'un moteur]
metiers: [Conception mécanique et calcul, Programmation machine-outil, Énergie]
ordre: 6
resume: Pour choisir le moteur d'une machine, on part de la puissance dont l'outil a besoin, puis on remonte jusqu'au réseau en divisant par chaque rendement. Dans l'autre sens, le même calcul montre où part l'énergie. Quand la puissance varie pendant le cycle, une intégrale donne l'énergie, et deux vérifications, l'échauffement et la pointe, décident du moteur.
---

> **Fil rouge 3 (énergie & puissance)** · **Vient de** : [puissance et rendement](puissance-rendement.md) (Tle), [poulies, palans et courroies](poulies-palans-courroies.md) (BUT), [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) (BUT) · outil mathématique : [intégrales](../../mathematiques/fil-1-linearite/integrales.md) · **Sert à** : choix des motorisations, audit énergétique d'un atelier, coût de revient d'une pièce

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R4.05 « Ingénierie de construction mécanique » : transmission de puissance, calculs de puissance et rendements

**À la fin de ce cours, vous saurez :**

- remonter une chaîne de puissance et choisir un moteur (exercice 1) ;
- calculer une puissance de coupe en fraisage et en tournage (exercices 2 et 4) ;
- calculer l'énergie d'un cycle où la puissance varie (exercices 3 et 5) ;
- chiffrer l'énergie et le coût d'une machine sur un an (exercice 6) ;
- choisir un moteur sur sa pointe et son échauffement (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

L'outil d'une fraiseuse dépense 800 W pour couper. Le compteur électrique, lui, affiche presque 965 W. Où sont passés les 165 W manquants, et quel moteur faut-il acheter ?

**Place dans les programmes.** Le rendement et la puissance se voient au lycée. Choisir le moteur d'une machine à partir du besoin de l'outil s'apprend au BUT GMP. Le code F314 est un simple repère : il vient de l'ancien programme du DUT (2010), fiche « Énergétique ».

## Un bilan qui se lit dans les deux sens

<!-- zone-niveau bilan-dimensionner : Terminale → BAC+2 -->
::: niveau Terminale
En Première, on a défini le **rendement** d'un convertisseur : la puissance utile qu'il fournit, divisée par la puissance qu'il reçoit, $\eta = P_{\text{utile}} / P_{\text{reçue}}$. Il est toujours inférieur à 1, car une partie de la puissance devient de la chaleur.

Sur une fraiseuse, la chaîne compte trois blocs :

- le **variateur**, boîtier électronique qui alimente le moteur et règle sa vitesse ;
- le **moteur** électrique ;
- la **transmission** (courroie, engrenages), qui entraîne la **broche**, l'arbre qui porte l'outil.

Au bout de la chaîne, on connaît la puissance que l'outil dépense pour couper : la **puissance de coupe** $P_c$, 0,8 kW ici. On cherche ce que chaque bloc doit recevoir. Puisque $P_{\text{utile}} = \eta \times P_{\text{reçue}}$, on **divise** par le rendement, en remontant vers le réseau :

- la transmission (0,95) reçoit $0{,}8 / 0{,}95 \approx 0{,}842$ kW, fournis par l'arbre du moteur ;
- le moteur (0,90) reçoit $0{,}842 / 0{,}90 \approx 0{,}936$ kW ;
- le variateur (0,97) appelle au réseau $0{,}936 / 0{,}97 \approx 0{,}965$ kW.

Partir de ce calcul pour choisir le moteur s'appelle **dimensionner** la chaîne. En Terminale, le cours [puissance et rendement](puissance-rendement.md) suit la chaîne dans l'autre sens. Le choix du moteur s'apprend après le bac.
:::

::: niveau BAC+1
Dans une chaîne, chaque bloc rend une fraction $\eta$ de ce qu'il reçoit, et les rendements se multiplient (cours [puissance et rendement](puissance-rendement.md)). Le [palan réel](poulies-palans-courroies.md) suit la même idée : chaque poulie rend une fraction de la tension qu'elle reçoit.

La chaîne d'une broche compte un variateur (0,97), un moteur (0,90) et une transmission (0,95). Son rendement global vaut $0{,}97 \times 0{,}90 \times 0{,}95 \approx 0{,}829$.

En 2e année, on la parcourt à contre-courant. On connaît le besoin de l'outil, la puissance de coupe $P_c = 0{,}8$ kW, et l'on **divise** par chaque rendement :

- la transmission demande $0{,}8 / 0{,}95 \approx 0{,}842$ kW à l'arbre du moteur ;
- le moteur reçoit ≈ 0,936 kW, et le réseau délivre ≈ 0,965 kW.

La puissance mécanique du moteur, ≈ 0,842 kW, sert à le choisir dans la gamme normalisée.
:::

::: niveau BAC+2
La chaîne de puissance devient ici un **outil de conception**. Pour motoriser une broche, on connaît d'abord le besoin de l'outil : la **puissance de coupe** $P_c$.

On remonte la chaîne à contre-courant, de la broche vers le réseau, en **divisant** par le rendement de chaque bloc : transmission, moteur, variateur. On obtient la puissance que le moteur doit fournir, puis celle que le réseau doit délivrer. C'est **dimensionner** la chaîne.
:::

![Chaîne réseau, variateur (0,97), moteur (0,90), transmission (0,95), broche : pour dimensionner, on part de Pc et on divise ; pour auditer, on part du réseau et on multiplie](img/bil-bilan.svg)

<!-- zone-niveau bilan-auditer : Terminale → BAC+2 -->
::: niveau Terminale
Le même schéma se lit aussi du réseau vers l'outil. Chaque bloc fournit la puissance qu'il reçoit multipliée par son rendement. La différence est la **puissance dissipée**, perdue surtout en chaleur :

- le variateur reçoit ≈ 964,6 W et en dissipe ≈ 28,9 W ;
- le moteur reçoit ≈ 935,7 W et en dissipe ≈ 93,6 W ;
- la transmission reçoit ≈ 842,1 W, en dissipe ≈ 42,1 W et livre 800 W à l'outil.

C'est un bilan de puissance, comme pour un circuit électrique de Première : la puissance reçue est la somme de la puissance utile et des puissances dissipées. Le mener sur une machine existante pour savoir où part l'énergie s'appelle un **audit**.
:::

::: niveau BAC+1
Le même schéma se lit aussi dans le sens du courant. On part de la puissance appelée au réseau, ≈ 964,6 W, et l'on multiplie par chaque rendement. On chiffre ainsi la chaleur de chaque bloc :

- ≈ 28,9 W dans le variateur ;
- ≈ 93,6 W dans le moteur ;
- ≈ 42,1 W dans la transmission.

Il reste 800 W à l'outil. Appliqué à une machine existante, ce calcul s'appelle un **audit** : il montre quel bloc perd le plus, ici le moteur.
:::

::: niveau BAC+2
Le même schéma se lit aussi dans le sens du courant, pour **auditer** une machine existante. On part de la puissance appelée au réseau, on multiplie par chaque rendement, et l'on chiffre la chaleur dégagée par chaque bloc.

Un rendement n'est pas une constante : il change avec la charge. On prend celui du point de fonctionnement étudié, lu dans la documentation. Ce cours le suppose connu.
:::

::: facile
On part de ce dont l'outil a besoin.
On remonte la chaîne jusqu'au réseau.
À chaque bloc, on ajoute ce qu'il perd.
On obtient la puissance du moteur à choisir.
:::

## La puissance de coupe, point de départ

<!-- zone-niveau puissance-coupe : Terminale → BAC+2 -->
::: niveau Terminale
Le **fraisage** est un usinage : une fraise, outil qui tourne sur lui-même, avance dans la pièce et enlève la matière en copeaux. À chaque minute, elle enlève un pavé de matière. Ses trois dimensions sont :

- la **profondeur de passe** $a_p$, l'épaisseur enlevée ;
- l'**engagement radial** $a_e$, la largeur attaquée par la fraise ;
- la longueur parcourue en une minute, donnée par la **vitesse d'avance** $v_f$.

Le volume enlevé par minute est celui du pavé : $Q = a_p \times a_e \times v_f$. Avec 3 mm, 20 mm et 400 mm/min (exercice 2), $Q = 24\,000$ mm³ par minute, soit 400 mm³ par seconde.

Couper demande de l'énergie. Ce cours prend 2 J par millimètre cube pour un acier courant et 0,7 J pour un alliage d'aluminium, plus tendre. Ce nombre s'appelle l'**énergie spécifique de coupe** $k_c$. L'outil dépense donc $400 \times 2 = 800$ J par seconde, soit 800 W.
:::

::: niveau BAC+1
En fraisage, la fraise enlève à chaque minute un pavé de volume $Q = a_p \times a_e \times v_f$ : profondeur de passe, engagement radial, longueur parcourue en une minute. Dans l'exercice 2, $Q = 3 \times 20 \times 400 = 24\,000$ mm³/min, soit 400 mm³/s.

Chaque millimètre cube enlevé demande une énergie $k_c$, l'**énergie spécifique de coupe**, qui dépend surtout de la matière. Ce cours prend 2 J/mm³ pour un acier courant et 0,7 J/mm³ pour un alliage d'aluminium. Pour l'acier, la coupe dépense $400 \times 2 = 800$ J chaque seconde : $P_c = 800$ W.
:::

::: niveau BAC+2
En fraisage, la fraise enlève à chaque minute un volume $Q = a_p \times a_e \times v_f$ : profondeur de passe $a_p$, engagement radial $a_e$, vitesse d'avance $v_f$. Chaque millimètre cube enlevé demande une énergie $k_c$, l'**énergie spécifique de coupe**.

Ce cours prend 2 J/mm³ pour un acier courant et 0,7 J/mm³ pour un alliage d'aluminium. Ce sont des ordres de grandeur : $k_c$ augmente quand le copeau est mince, et avec un outil usé. À l'atelier, on prend la valeur du fabricant de l'outil.
:::

![Fraisage d'une embase, en vue de face et de dessus : la fraise avance à la vitesse vf ; derrière elle, la passe est déjà usinée ; devant elle, la matière à enlever a l'épaisseur ap et la largeur ae ; volume enlevé par minute Q = ap × ae × vf](img/bil-coupe.svg)

La puissance de coupe est l'énergie dépensée par seconde : le volume enlevé par seconde, multiplié par $k_c$.

::: facile
La fraise enlève de la matière à chaque minute.
Plus elle enlève de matière, plus il faut de puissance.
L'acier demande plus d'énergie que l'aluminium.
:::

## Quand la puissance varie : l'intégrale

<!-- zone-niveau integrale-puissance : Terminale → BAC+2 -->
::: niveau Terminale
Sur un cycle d'usinage, la puissance change : l'axe accélère, avance à vitesse constante, puis freine. Pendant une phase à puissance constante, l'énergie vaut $E = P \times \Delta t$, comme en Première. C'est l'aire d'un rectangle de hauteur $P$ et de largeur $\Delta t$. Dans l'exercice 3, le palier à 200 W pendant 2 s transfère 400 J.

Quand la puissance varie, on découpe la durée en petits intervalles et l'on additionne les petits rectangles. L'énergie est l'**aire sous la courbe** $P(t)$. En mathématiques de Terminale, cette aire s'appelle l'[intégrale](../../mathematiques/fil-1-linearite/integrales.md) de $P$, et se calcule avec une primitive.

Pendant l'accélération de l'exercice 3, la puissance monte régulièrement de 0 à 200 W en 2 s. L'aire est celle d'un triangle : $2 \times 200 / 2 = 200$ J.
:::

::: niveau BAC+1
Sur un cycle d'usinage, la puissance change : l'axe accélère, avance à vitesse constante, puis freine. Pour une phase à puissance constante, l'énergie vaut $P \times \Delta t$ : le palier de l'exercice 3 transfère $200 \times 2 = 400$ J.

Quand la puissance varie, on additionne une infinité de petits produits $P(t) \, \mathrm{d}t$. C'est l'[intégrale](../../mathematiques/fil-1-linearite/integrales.md) de la puissance, l'**aire sous la courbe**. Pendant l'accélération de l'exercice 3, $P(t) = 100 \, t$ en watts. Une primitive est $50 \, t^2$ : de 0 à 2 s, l'intégrale vaut 200 J.
:::

::: niveau BAC+2
Sur un cycle d'usinage, la puissance change : l'axe accélère, avance à vitesse constante, puis freine. Pour une phase à puissance constante, l'énergie vaut $P \times \Delta t$.

Quand la puissance varie, on additionne une infinité de petits produits $P(t) \, \mathrm{d}t$. C'est l'[intégrale](../../mathematiques/fil-1-linearite/integrales.md) de la puissance, l'**aire sous la courbe** $P(t)$.
:::

![Puissance d'un axe sur un cycle : montée, palier, freinage ; le travail est l'aire sous la courbe P(t)](img/bil-integrale.svg)

```mermaid
flowchart TB
    C["Besoin de l'outil<br/>Pc"] -->|"÷ η transmission"| M["Puissance du moteur"]
    M -->|"÷ η moteur"| E["Puissance électrique<br/>du moteur"]
    E -->|"÷ η variateur"| R["Puissance appelée<br/>au réseau"]
    M --> N["Choix du moteur<br/>normalisé"]
    R --> F["Énergie et coût<br/>sur un an"]
```

> **À retenir** :
>
> - **Dimensionner.** On part de la coupe et l'on divise par chaque rendement.
> - **Auditer.** On part du réseau et l'on multiplie par chaque rendement.
> - **Cycle variable.** L'énergie est l'intégrale de la puissance.

::: facile
Pendant un cycle, la puissance change.
L'énergie est la surface sous la courbe de puissance.
On calcule cette surface avec une intégrale.
:::

# Les formules

## Puissance de coupe

En fraisage, la puissance de coupe vaut :

$$P_c = \frac{a_p \times a_e \times v_f \times k_c}{60\,000}$$

- $a_p$ et $a_e$ sont la profondeur de passe et l'engagement radial, en mm ;
- $v_f$ est la vitesse d'avance, en mm/min ;
- $k_c$ est l'énergie spécifique de coupe, en J/mm³, et $P_c$ est en kW.

Le nombre 60 000 regroupe deux conversions : 60 pour passer des minutes aux secondes, 1 000 pour passer des watts aux kilowatts.

Les catalogues donnent souvent $k_c$ en N/mm², sous le nom d'effort spécifique de coupe. C'est la même grandeur : un joule vaut 1 000 N·mm, donc 1 J/mm³ = 1 000 N/mm².

En tournage, l'outil exerce sur la pièce un effort de coupe $F_c$, en newtons, et la matière défile à la vitesse de coupe $v_c$, en m/s. Avec $k_c$ en N/mm² :

$$F_c = k_c \, a_p \, f \qquad P_c = F_c \, v_c$$

Ici, $f$ est l'avance par tour, en mm, et $P_c$ est en watts.

**Ce que cela représente.**

- **Données.** On fraise un alliage d'aluminium, $k_c = 0{,}7$ J/mm³, avec $a_p = 2$ mm, $a_e = 40$ mm et $v_f = 1\,500$ mm/min.
- **Méthode.** On applique $P_c = a_p \times a_e \times v_f \times k_c / 60\,000$.
- **Résultat.** $P_c = 2 \times 40 \times 1\,500 \times 0{,}7 / 60\,000 = 1{,}4$ kW.
- **Interprétation.** Doubler l'avance, la largeur ou la profondeur double la puissance. Ce modèle compte seulement l'effort principal : la puissance du mouvement d'avance, bien plus faible, est négligée.

::: demonstration La puissance de coupe, du copeau au kilowatt

**Données.** Une fraise attaque une section $a_p \times a_e$ et avance à la vitesse $v_f$, en mm/min. Chaque millimètre cube enlevé demande l'énergie $k_c$, en joules, supposée constante.

**On cherche.** La puissance de coupe en kilowatts, puis l'accord avec la formule du tournage.

**Raisonnement.** Démonstration directe : on calcule le volume enlevé pendant une durée, puis l'énergie dépensée.

**Étape 1, le volume.** Pendant $t$ minutes, la fraise avance de $v_f \, t$ et enlève le volume $V = a_p \, a_e \, v_f \, t$, en mm³.

**Étape 2, l'énergie.** La coupe dépense $E = k_c \, V$, en joules.

**Étape 3, la puissance.** On divise par la durée en secondes, $60 \, t$ :

$$P_c = \frac{E}{60 \, t} = \frac{a_p \, a_e \, v_f \, k_c}{60}$$

Ce résultat est en watts. On divise par 1 000 pour l'avoir en kilowatts, d'où le nombre 60 000.

**Étape 4, le tournage.** Le copeau a la section $a_p \, f$ et défile à la vitesse $v_c$. En unités du Système international, le volume enlevé par seconde vaut $a_p \, f \, v_c$, donc :

$$P_c = k_c \, a_p \, f \, v_c = F_c \, v_c \qquad \text{avec} \qquad F_c = k_c \, a_p \, f$$

**Conclusion.** Dans les deux procédés, la puissance de coupe, en watts, est l'énergie spécifique multipliée par le volume enlevé chaque seconde.

**Source.** [Massachusetts Institute of Technology, *Design and Manufacturing II*, cours 5 « Cutting Analysis », 2025, pages 41 à 45 (en anglais)](https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2025/mit2_008_s25_lec05.pdf)

:::

## Remonter la chaîne

La puissance à fournir en amont d'un bloc est la puissance qu'il doit délivrer, divisée par son rendement :

$$P_{\text{amont}} = \frac{P_{\text{aval}}}{\eta} \qquad P_{\text{réseau}} = \frac{P_c}{\eta_1 \times \eta_2 \times \cdots}$$

- $P_{\text{amont}}$ est la puissance reçue par le bloc, $P_{\text{aval}}$ celle qu'il fournit, dans la même unité ;
- $\eta$, $\eta_1$, $\eta_2$ sont les rendements des blocs, sans unité, entre 0 et 1.

**Ce que cela représente.**

- **Données.** $P_c = 0{,}8$ kW ; transmission $\eta_t = 0{,}95$ ; moteur $\eta_m = 0{,}90$ ; variateur $\eta_v = 0{,}97$.
- **Méthode.** On divise par le produit des rendements : $P_{\text{réseau}} = P_c / (\eta_t \times \eta_m \times \eta_v)$.
- **Résultat.** $P_{\text{réseau}} = 0{,}8 / (0{,}95 \times 0{,}90 \times 0{,}97) \approx 0{,}965$ kW : le réseau fournit ≈ 164,6 W de plus que la coupe.
- **Interprétation.** Le moteur se choisit sur la puissance **mécanique** qu'il doit fournir sur son arbre, ici ≈ 0,842 kW, et non sur la puissance prise au réseau.

![Flux de puissance de la broche : ≈ 964,6 W appelés, ≈ 28,9 W perdus par le variateur, ≈ 93,6 W par le moteur, ≈ 42,1 W par la transmission, 800 W à la coupe](img/bil-graphe-ex.svg)

::: demonstration Diviser par chaque rendement

**Données.** Des blocs en chaîne ont pour rendements $\eta_1$, $\eta_2$, etc., en partant de l'outil. Chaque bloc reçoit exactement ce que le bloc placé en amont fournit. Le régime est établi : aucun bloc ne stocke d'énergie.

**On cherche.** La puissance à appeler au réseau pour livrer $P_c$ à l'outil.

**Raisonnement.** Démonstration directe : on applique la définition du rendement à chaque bloc, de l'outil vers le réseau.

**Étape 1, un bloc.** Par définition, $\eta = P_{\text{aval}} / P_{\text{amont}}$. On isole la puissance reçue :

$$P_{\text{amont}} = \frac{P_{\text{aval}}}{\eta}$$

**Étape 2, le bloc suivant.** La puissance reçue par le premier bloc, $P_c / \eta_1$, est celle que le deuxième doit fournir. On divise donc encore :

$$P_2 = \frac{P_c / \eta_1}{\eta_2} = \frac{P_c}{\eta_1 \times \eta_2}$$

**Étape 3, toute la chaîne.** Chaque nouveau bloc ajoute un facteur au dénominateur, jusqu'au réseau.

**Conclusion.** La puissance appelée au réseau, en watts ou en kilowatts, est la puissance utile divisée par le produit des rendements.

**Source.** [D. Chareyron, H. Horsin Molinaro et B. Multon, *Comment définir le rendement d'un convertisseur d'énergie ?*, École normale supérieure Paris-Saclay, Éduscol, 2021, partie 1](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/12858/12858-les-chiffres-de-lenergie-comment-definir-le-rendement-dun-convertisseur-denergie-ensps.pdf) pour la définition du rendement et des pertes.

:::

## Travail et énergie sur un cycle variable

Une force $\vec{F}$ dont le point d'application va à la vitesse $\vec{v}(t)$ fournit une puissance ; le travail est l'intégrale de cette puissance :

$$P(t) = \vec{F} \cdot \vec{v}(t) \qquad W = \int_{t_1}^{t_2} P(t) \, \mathrm{d}t$$

- $W$ est le travail fourni entre les instants $t_1$ et $t_2$, en joules ;
- $P(t)$ est la puissance à l'instant $t$, en watts, et $t$ est en secondes.

Sur une suite de phases à puissance constante, l'intégrale devient une somme :

$$E = \sum_k P_k \times \Delta t_k$$

**Ce que cela représente.**

- **Données.** Une puissance monte régulièrement de 0 à 300 W en 4 s : $P(t) = 75 \, t$.
- **Méthode.** On intègre $W = \int_0^4 P(t) \, \mathrm{d}t$, avec la primitive $37{,}5 \, t^2$.
- **Résultat.** $W = 37{,}5 \times 4^2 = 600$ J : c'est l'aire du triangle, $4 \times 300 / 2$.
- **Interprétation.** Des watts multipliés par des secondes donnent des joules. Des kilowatts multipliés par des heures donnent des kilowattheures (kWh), l'unité de la facture : 1 kWh = 3 600 kJ.

::: demonstration Le travail, intégrale de la puissance

**Données.** Une force $\vec{F}$ agit entre les instants $t_1$ et $t_2$. Son point d'application se déplace de $\mathrm{d}\vec{\ell}$ pendant la durée $\mathrm{d}t$, avec $\mathrm{d}\vec{\ell} = \vec{v} \, \mathrm{d}t$.

**On cherche.** Le travail $W$ de la force, puis le cas d'une puissance constante par phases.

**Raisonnement.** Démonstration directe : on écrit le petit travail fourni pendant $\mathrm{d}t$, puis on additionne.

:::: calcul Du petit travail à l'intégrale
- [3] Le petit travail est le produit scalaire de la force et du petit déplacement :

  $$\delta W = \vec{F} \cdot \mathrm{d}\vec{\ell} = \vec{F} \cdot \vec{v} \, \mathrm{d}t$$

- [4] La puissance est le travail fourni par unité de temps. On divise par $\mathrm{d}t$ :

  $$P(t) = \frac{\delta W}{\mathrm{d}t} = \vec{F} \cdot \vec{v}(t)$$

- [3] Le petit travail s'écrit donc $P(t) \, \mathrm{d}t$. On additionne de $t_1$ à $t_2$ :

  $$W = \int_{t_1}^{t_2} P(t) \, \mathrm{d}t$$

- [4] Si la puissance vaut $P_k$ pendant la phase $k$, elle sort de l'intégrale. La relation de Chasles additionne les phases.
- [1] Chaque phase donne un rectangle d'aire $P_k \times \Delta t_k$ :

  $$W = \sum_k P_k \times \Delta t_k$$

::::

**Conclusion.** Le travail, en joules, est l'aire sous la courbe de puissance. Une partie de courbe sous l'axe compte en négatif.

**Source.** [Manon Leconte, *Conservation de l'énergie*, École normale supérieure de Lyon, 2020, « Travail et puissance », relations (1) à (3)](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/conserv_energie/conserv_energie_meca.pdf)

:::

## Puissance équivalente d'un cycle

Un moteur chauffe davantage pendant les phases fortes. Sa **puissance équivalente** est la puissance constante qui le chaufferait autant que le cycle :

$$P_{\text{éq}} = \sqrt{\frac{1}{T} \sum_k P_k^2 \, \Delta t_k}$$

- $T$ est la durée du cycle, arrêts compris, dans la même unité que les $\Delta t_k$ ;
- $P_k$ est la puissance mécanique du moteur pendant la phase $k$.

On vérifie alors deux conditions : $P_{\text{éq}}$ ne dépasse pas la puissance nominale du moteur, et la plus forte puissance du cycle ne dépasse pas sa pointe admise.

**Ce que cela représente.**

- **Données.** Un moteur fournit 4 kW pendant 1 s, puis rien pendant 3 s : $T = 4$ s.
- **Méthode.** On applique $P_{\text{éq}} = \sqrt{\sum P_k^2 \, \Delta t_k / T}$.
- **Résultat.** $P_{\text{éq}} = \sqrt{4^2 \times 1 / 4} = 2$ kW, alors que la puissance moyenne vaut 1 kW.
- **Interprétation.** La puissance équivalente n'est jamais plus petite que la puissance moyenne. Elles sont égales quand la puissance est constante.

::: demonstration La puissance constante qui chauffe autant

**Données.** Le moteur tourne à vitesse constante. Son couple est proportionnel à son courant. Les pertes qui le chauffent sont surtout celles de ses bobinages, proportionnelles au carré du courant. Le cycle est bien plus court que le temps d'échauffement du moteur.

**On cherche.** La puissance constante $P_{\text{éq}}$ qui donne la même énergie perdue sur un cycle.

**Raisonnement.** Démonstration directe : on écrit l'énergie perdue sur le cycle réel, puis sur un cycle à puissance constante, et on les égale.

**Étape 1, les pertes.** À vitesse constante, la puissance est proportionnelle au couple, donc au courant. Les pertes valent $a \, P^2$, où $a$ est une constante du moteur.

**Étape 2, l'égalité.** Les deux cycles perdent la même énergie :

$$a \, P_{\text{éq}}^2 \, T = \sum_k a \, P_k^2 \, \Delta t_k$$

**Étape 3, la puissance équivalente.** On simplifie par $a$, on divise par $T$, puis on prend la racine carrée, car une puissance équivalente est positive :

$$P_{\text{éq}} = \sqrt{\frac{1}{T} \sum_k P_k^2 \, \Delta t_k}$$

**Conclusion.** Cette puissance, en kilowatts, se compare à la puissance nominale. Si la vitesse change, on fait le même calcul avec le couple.

**Source.** [Thierry Nowak, *Fondamentaux de la transmission de puissance électromécanique*, « Choix du couple moteur », École nationale d'ingénieurs de Metz, université de Lorraine, 2021, pour le couple thermique équivalent](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/choix_couple_moteur.html)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $P_c$ | puissance de coupe, en kW | 0,8 kW pour une embase en acier |
| $a_p$ | profondeur de passe, en mm | 3 mm |
| $a_e$ | engagement radial, en mm | 20 mm |
| $v_f$ | vitesse d'avance, en mm/min | 400 mm/min |
| $k_c$ | énergie spécifique de coupe, en J/mm³ | 2 J/mm³ pour un acier courant |
| $F_c$, $v_c$ | effort et vitesse de coupe en tournage | 800 N et 3 m/s |
| $\eta_k$ | rendement du bloc $k$, sans unité | 0,90 pour le moteur |
| $W$, $E$ | travail ou énergie, en J ou en kWh | énergie par pièce, par an |
| $P_{\text{éq}}$ | puissance équivalente d'un cycle, en kW | ≈ 2,598 kW pour un convoyeur |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Puissance et<br/>rendement (Tle)"] --> N["Bilans de puissance<br/>F314 (BUT)"]
    I["Intégrales<br/>(mathématiques)"] --> N
    D["Dynamique du solide<br/>F313 (BUT)"] --> N
    N --> M["Choix d'une<br/>motorisation"]
    click T href "puissance-rendement.md"
    click I href "../../mathematiques/fil-1-linearite/integrales.md"
    click D href "../fil-2-mouvement/dynamique-solide.md"
```

Le fil 3 se referme ici. Il a nommé les conversions en 3ème, chiffré le travail et l'énergie mécanique en Première, puis suivi la [puissance et le rendement](puissance-rendement.md) le long d'une chaîne en Terminale. Le BUT en fait une **méthode** : partir du besoin, remonter la chaîne, choisir le moteur, chiffrer l'énergie.

Les [intégrales](../../mathematiques/fil-1-linearite/integrales.md) traitent les cycles où la puissance varie. La [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) donne le couple nécessaire pendant les accélérations. Sur un axe rapide ou une charge lourde, ce couple peut dépasser celui de la coupe.

# Exemple travaillé

**La broche d'une fraiseuse.** La coupe d'une embase, le socle d'une pièce, exige $P_c = 0{,}8$ kW. La chaîne comprend un variateur de rendement $\eta_v = 0{,}97$, un moteur de rendement $\eta_m = 0{,}90$ et une transmission de rendement $\eta_t = 0{,}95$.

On cherche la puissance mécanique du moteur, la puissance appelée au réseau et les pertes. On choisit ensuite le moteur parmi 0,55 kW, 0,75 kW, 1,1 kW et 1,5 kW. Le moteur travaille en continu et sans surcharge.

**Étape 1, puissance mécanique du moteur.** La transmission doit délivrer 0,8 kW :

$$P_m = \frac{P_c}{\eta_t} = \frac{0{,}8}{0{,}95} \approx 0{,}842 \text{ kW}$$

**Étape 2, puissance électrique reçue par le moteur.** Le moteur doit fournir $P_m$ :

$$P_e = \frac{P_m}{\eta_m} = \frac{0{,}842}{0{,}90} \approx 0{,}936 \text{ kW}$$

**Étape 3, puissance appelée au réseau.** Le variateur doit fournir $P_e$ :

$$P_{\text{réseau}} = \frac{P_e}{\eta_v} = \frac{0{,}936}{0{,}97} \approx 0{,}965 \text{ kW}$$

**Étape 4, pertes.** $0{,}965 - 0{,}8 = 0{,}165$ kW, soit environ 17 % de la puissance appelée : $0{,}165 / 0{,}965 \approx 0{,}171$.

**Étape 5, choix du moteur.** Le moteur doit fournir ≈ 0,842 kW sur son arbre. Un moteur de 0,75 kW serait trop faible : on retient la taille immédiatement supérieure, **1,1 kW**. On ne prend pas beaucoup plus gros sans raison : un moteur très peu chargé fonctionne loin de son meilleur rendement.

**Étape 6, contrôler.** On redescend la chaîne : $0{,}965 \times 0{,}97 \times 0{,}90 \times 0{,}95 \approx 0{,}800$ kW. On retrouve la puissance de coupe.

![Flux de puissance de la broche : ≈ 964,6 W appelés au réseau, 800 W à la coupe, pertes ≈ 164,6 W](img/bil-graphe-ex.svg)

**Sur le schéma.**

- **Les trois flèches rouges.** Le variateur perd ≈ 28,9 W, le moteur ≈ 93,6 W, la transmission ≈ 42,1 W : le moteur est la première source de chaleur.
- **La bande d'arrivée.** Elle représente 800 W sur ≈ 964,6 W, soit un rendement global de ≈ 0,829.
- **Interprétation.** Pour réduire la facture, on regarde d'abord le bloc qui perd le plus. L'exercice 6 chiffre le gain d'un meilleur moteur.

# Pièges classiques

> **Piège classique** : choisir le moteur sur la puissance de coupe.
>
> - **Copie fautive.** « La coupe demande 1 kW, donc un moteur de 1,1 kW suffit. »
> - **Diagnostic.** Le moteur fournit aussi les pertes de la transmission, de rendement 0,80 ici.
> - **Correction.** $P_m = 1 / 0{,}80 = 1{,}25$ kW : il faut un moteur de 1,5 kW.

> **Piège n°2** : oublier les conversions de la formule de coupe.
>
> - **Copie fautive.** « $P_c = 3 \times 20 \times 400 \times 2 = 48\,000$ kW. »
> - **Diagnostic.** C'est la puissance d'une petite centrale électrique. L'avance est en mm/min, il manque le nombre 60 000.
> - **Correction.** $P_c = 48\,000 / 60\,000 = 0{,}8$ kW.

> **Piège n°3** : choisir un moteur sur la puissance moyenne d'un cycle.
>
> - **Copie fautive.** « La moyenne vaut 1,9 kW, donc un moteur de 2,2 kW convient. »
> - **Diagnostic.** La moyenne sert à chiffrer l'énergie. L'échauffement et la pointe décident du moteur.
> - **Correction.** Dans l'exercice 7, la puissance équivalente vaut ≈ 2,598 kW et la pointe 6 kW : il faut 3 kW.

> **Piège n°4** : multiplier par le rendement au lieu de diviser.
>
> - **Copie fautive.** « $P_m = 0{,}8 \times 0{,}95 = 0{,}76$ kW. »
> - **Diagnostic.** Le moteur fournirait moins que ce que l'outil reçoit : c'est impossible.
> - **Correction.** Vers le réseau, on divise : $P_m = 0{,}8 / 0{,}95 \approx 0{,}842$ kW.

> **Piège n°5** : garder les tours par minute dans le calcul du couple.
>
> - **Copie fautive.** « $C = 941 / 1\,450 \approx 0{,}65$ N·m. »
> - **Diagnostic.** La relation $P = C \, \omega$ demande une vitesse angulaire en rad/s.
> - **Correction.** $\omega = 2 \pi \times 1\,450 / 60 \approx 151{,}8$ rad/s, donc $C = 941 / 151{,}8 \approx 6{,}20$ N·m.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Remonter la chaîne d'une broche

**Difficulté : 1/5**

**Énoncé.** L'outil d'une perceuse à colonne demande une puissance de coupe de 2,4 kW. La transmission par courroie a un rendement de 0,90 et le moteur électrique un rendement de 0,85.

1. Calculer la puissance mécanique que le moteur doit fournir sur son arbre.
2. Calculer la puissance électrique absorbée par le moteur.
3. Calculer les pertes et le rendement global de la chaîne.
4. Choisir le moteur parmi 2,2 kW, 3 kW et 4 kW. Il travaille en continu, sans surcharge.

**Solution**

1. **Arbre moteur.** $P_m = 2{,}4 / 0{,}90 \approx 2{,}667$ kW.
2. **Puissance absorbée.** $P_a = 2{,}4 / (0{,}90 \times 0{,}85) = 2{,}4 / 0{,}765 \approx 3{,}137$ kW.
3. **Pertes.** $3{,}137 - 2{,}4 \approx 0{,}737$ kW ; rendement global $0{,}90 \times 0{,}85 = 0{,}765$.
4. **Choix.** Le moteur de 2,2 kW est trop faible pour fournir 2,667 kW ; on retient **3 kW**.

::: demonstration

**Données.** $P_c = 2{,}4$ kW ; $\eta_t = 0{,}90$ ; $\eta_m = 0{,}85$ ; tailles normalisées 2,2 kW, 3 kW et 4 kW.

**On cherche.** La puissance sur l'arbre du moteur, la puissance absorbée, les pertes et la taille du moteur.

**Raisonnement.** Démonstration directe : on part du besoin de l'outil et l'on remonte la chaîne en divisant par le rendement de chaque bloc.

**Étape 1, transmission.** Elle reçoit $P_m$ et rend $\eta_t \, P_m = P_c$, donc :

$$P_m = \frac{P_c}{\eta_t}$$

**Étape 2, moteur.** De même, $\eta_m \, P_a = P_m$. On remplace $P_m$ :

$$P_a = \frac{P_m}{\eta_m} = \frac{P_c}{\eta_t \, \eta_m}$$

**Étape 3, pertes et rendement global.** Les pertes valent $P_a - P_c$. Le rendement global est le quotient de la puissance utile par la puissance absorbée :

$$\eta = \frac{P_c}{P_a} = \eta_t \, \eta_m$$

**Étape 4, application numérique.** On calcule $P_a$ à partir de $P_c$, sans passer par une valeur arrondie :

$$P_m = \frac{2{,}4}{0{,}90} \approx 2{,}667 \text{ kW} \qquad P_a = \frac{2{,}4}{0{,}90 \times 0{,}85} = \frac{2{,}4}{0{,}765} \approx 3{,}137 \text{ kW}$$

Les pertes valent $3{,}137 - 2{,}4 = 0{,}737$ kW, et le rendement global 0,765.

**Étape 5, choix.** La puissance nominale d'un moteur est celle qu'il fournit sur son arbre. Elle doit dépasser 2,667 kW : 2,2 kW ne suffit pas, 3 kW convient.

**Conclusion.** Le moteur de 3 kW absorbe environ 3,137 kW au réseau quand l'outil dépense 2,4 kW.

:::

```python run
CUTTING_POWER_KW = 2.4
TRANSMISSION_EFFICIENCY = 0.90
MOTOR_EFFICIENCY = 0.85
STANDARD_MOTORS_KW = (2.2, 3.0, 4.0)


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


shaft_power = CUTTING_POWER_KW / TRANSMISSION_EFFICIENCY
absorbed_power = shaft_power / MOTOR_EFFICIENCY
losses = absorbed_power - CUTTING_POWER_KW
overall = TRANSMISSION_EFFICIENCY * MOTOR_EFFICIENCY
chosen = min(size for size in STANDARD_MOTORS_KW if size >= shaft_power)
print(f"puissance sur l'arbre : {fr(shaft_power)} kW")
print(f"puissance absorbée : {fr(absorbed_power)} kW ; pertes : {fr(losses)} kW")
print(f"rendement global : {fr(overall)} ; moteur choisi : {fr(chosen, 1)} kW")
```

![Exercice 1 : chaîne d'une perceuse ; ≈ 3,137 kW absorbés au réseau, moteur de rendement 0,85, ≈ 2,667 kW sur l'arbre, transmission de rendement 0,90, 2,4 kW à l'outil ; pertes ≈ 0,471 kW dans le moteur et ≈ 0,267 kW dans la transmission](img/bil-chaine-perceuse.svg)

**Sur le schéma.**

- **De droite à gauche.** On part des 2,4 kW de l'outil et l'on divise par 0,90, puis par 0,85.
- **Les flèches rouges.** Le moteur perd ≈ 0,471 kW, la transmission ≈ 0,267 kW. En watts, sans arrondir trop tôt : $470{,}6 + 266{,}7 = 737{,}3$ W.
- **Interprétation.** Le moteur se choisit d'après la puissance sur son arbre, 2,667 kW, et non d'après la puissance de coupe.

## Exercice 2 — Puissance de coupe et couple du moteur

**Difficulté : 2/5**

Fraisage d'une embase en acier : profondeur de passe $a_p = 3$ mm, engagement radial $a_e = 20$ mm, vitesse d'avance $v_f = 400$ mm/min, énergie spécifique de coupe $k_c = 2$ J/mm³.

Entre le moteur et la broche, la transmission a un rendement de 0,85. Le moteur tourne à 1 450 tr/min.

1. Calculer la puissance de coupe.
2. Calculer la puissance mécanique que le moteur doit fournir, et choisir un moteur parmi 0,75 kW, 1,1 kW et 1,5 kW.
3. Calculer le couple sur l'arbre du moteur.
4. Quelle vitesse d'avance maximale la puissance du moteur choisi permet-elle, sans changer les autres réglages ?

**Solution**

1. On applique la formule de la puissance de coupe :

   $$P_c = \frac{3 \times 20 \times 400 \times 2}{60\,000} = \frac{48\,000}{60\,000} = 0{,}8 \text{ kW}$$

2. On divise par le rendement de la transmission :

   $$P_m = \frac{0{,}8}{0{,}85} \approx 0{,}941 \text{ kW}$$

   Le moteur de 0,75 kW est trop faible, on retient **1,1 kW**.

3. À 1 450 tr/min, $\omega \approx 151{,}8$ rad/s, donc :

   $$C = \frac{941}{151{,}8} \approx 6{,}20 \text{ N·m}$$

4. $P_c$ est proportionnelle à $v_f$. Le moteur de 1,1 kW autorise $P_c = 1{,}1 \times 0{,}85 = 0{,}935$ kW, d'où $v_f = 400 \times 0{,}935 / 0{,}8 = 467{,}5$ mm/min. L'outil peut imposer une limite plus basse.

::: demonstration

**Données.** $a_p = 3$ mm ; $a_e = 20$ mm ; $v_f = 400$ mm/min ; $k_c = 2$ J/mm³ ; $\eta = 0{,}85$ ; $N = 1\,450$ tr/min.

**On cherche.** La puissance de coupe, la puissance et le couple du moteur, puis l'avance maximale.

**Raisonnement.** Démonstration directe : on part du volume enlevé, on remonte la transmission, puis on lit les mêmes formules à l'envers.

**Puissance du moteur.** On remonte la transmission en divisant par son rendement :

$$P_m = \frac{P_c}{\eta} \qquad \text{avec} \qquad P_c = \frac{a_p \times a_e \times v_f \times k_c}{60\,000}$$

:::: calcul Couple et avance maximale
- [3] On isole le couple dans $P_m = C \times \omega$, en divisant par $\omega$, non nulle :

  $$C = \frac{P_m}{\omega} \qquad \text{avec} \qquad \omega = \frac{2 \pi N}{60}$$

- [3] La puissance de coupe permise est la puissance nominale $P_n$ du moteur, multipliée par le rendement de la transmission :

  $$P_{c,\max} = \eta \, P_n$$

- [4] On isole $v_f$ dans la formule de coupe : on multiplie par 60 000, puis on divise par $a_p \times a_e \times k_c$, non nul.
- [1] La vitesse d'avance maximale s'écrit :

  $$v_{f,\max} = \frac{60\,000 \times P_{c,\max}}{a_p \times a_e \times k_c}$$

::::

**Application numérique, les puissances.** On remplace :

$$P_c = \frac{3 \times 20 \times 400 \times 2}{60\,000} = 0{,}8 \text{ kW} \qquad P_m = \frac{0{,}8}{0{,}85} \approx 0{,}941 \text{ kW}$$

**Application numérique, le couple.** La puissance s'écrit en watts, $P_m \approx 941$ W :

$$\omega = \frac{2 \pi \times 1\,450}{60} \approx 151{,}8 \text{ rad/s} \qquad C = \frac{941}{151{,}8} \approx 6{,}20 \text{ N·m}$$

**Application numérique, l'avance.** Avec $P_n = 1{,}1$ kW, on obtient $P_{c,\max} = 1{,}1 \times 0{,}85 = 0{,}935$ kW :

$$v_{f,\max} = \frac{60\,000 \times 0{,}935}{3 \times 20 \times 2} = \frac{56\,100}{120} = 467{,}5 \text{ mm/min}$$

**Conclusion.** $P_c = 0{,}8$ kW ; le moteur fournit ≈ 0,941 kW, on choisit 1,1 kW ; $C \approx 6{,}20$ N·m ; la puissance permet une avance de 467,5 mm/min.

:::

```python run
from math import pi

DEPTH_MM = 3                # profondeur de passe
WIDTH_MM = 20               # engagement radial
FEED_MM_PER_MIN = 400       # vitesse d'avance
SPECIFIC_ENERGY = 2         # énergie spécifique de coupe, en J/mm³
EFFICIENCY = 0.85           # rendement de la transmission
MOTOR_SPEED_RPM = 1450
CHOSEN_MOTOR_KW = 1.1


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


section_energy = DEPTH_MM * WIDTH_MM * SPECIFIC_ENERGY
cutting_power = section_energy * FEED_MM_PER_MIN / 60000
motor_power = cutting_power / EFFICIENCY
torque = motor_power * 1000 / (2 * pi * MOTOR_SPEED_RPM / 60)
max_feed = 60000 * CHOSEN_MOTOR_KW * EFFICIENCY / section_energy
print(f"Pc = {fr(cutting_power, 3)} kW ; Pm = {fr(motor_power, 3)} kW")
print(f"couple sur l'arbre : {fr(torque, 2)} N·m")
print(f"avance maximale avec 1,1 kW : {fr(max_feed, 1)} mm/min")
```

![Pc et Pc / 0,85 en fonction de la vitesse d'avance : 0,8 kW et ≈ 0,94 kW à 400 mm/min ; la limite de 1,1 kW est atteinte à 467,5 mm/min](img/bil-graphe-ex1.svg)

**Sur le graphe.**

- **Droite orange.** La puissance de coupe est proportionnelle à la vitesse d'avance.
- **Droite bleue.** La puissance du moteur est plus grande, du rapport $1 / 0{,}85$.
- **Interprétation.** La droite bleue croise la limite du moteur, 1,1 kW, à 467,5 mm/min. Au-delà, il faudrait le moteur de 1,5 kW.

## Exercice 3 — Le cycle d'un axe de commande numérique

**Difficulté : 3/5**

Un axe de commande numérique pousse une table contre une force résistante constante de 400 N, parallèle au déplacement. La table est légère : on néglige son inertie. La vitesse suit le cycle suivant :

- de 0 à 2 s, elle augmente régulièrement : $v(t) = 0{,}25 \, t$ ;
- de 2 s à 4 s, elle reste égale à 0,5 m/s ;
- de 4 s à 5 s, elle diminue régulièrement jusqu'à l'arrêt : $v(t) = 0{,}5 - 0{,}5 \, (t - 4)$.

1. Exprimer la puissance $P(t)$ que l'axe doit fournir contre la force résistante.
2. Calculer le travail fourni pendant chaque phase, puis sur le cycle.
3. Calculer la puissance maximale et la puissance moyenne. Laquelle sert à choisir le moteur, si on ne lui permet aucune surcharge ?

**Solution**

1. Contre la force résistante, l'axe exerce une force de même intensité, 400 N, dans le sens du déplacement : $P(t) = 400 \times v(t)$.

2. Le travail est l'intégrale de la puissance : 200 J pendant l'accélération, 400 J pendant le palier, 100 J pendant le freinage, soit **700 J** sur le cycle.

3. La puissance maximale vaut $400 \times 0{,}5 = 200$ W. La puissance moyenne vaut 700 J divisés par 5 s, soit 140 W. Sans surcharge permise, le moteur se choisit sur la puissance maximale : un moteur de 140 W serait en surcharge pendant tout le palier. La règle affinée, avec pointe et échauffement, est dans l'exercice 7.

::: demonstration

**Données.** $F = 400$ N, parallèle au déplacement ; $v(t)$ définie par morceaux sur $[0 \, ; 5]$.

**On cherche.** La puissance, le travail sur le cycle, puis les puissances maximale et moyenne.

**Raisonnement.** Démonstration directe : on multiplie la force par la vitesse, puis on intègre la puissance phase par phase.

**Puissance.** La force a le sens de la vitesse, donc $P(t) = \vec{F} \cdot \vec{v}(t) = F \times v(t) = 400 \, v(t)$.

**Travail sur le cycle.**

:::: calcul Travail de l'axe par intégration
- [3] Le travail est l'intégrale de la puissance sur le cycle ; la fonction est définie par morceaux, on découpe l'intervalle avec la relation de Chasles :

  $$W = \int_0^2 P(t) \, \mathrm{d}t + \int_2^4 P(t) \, \mathrm{d}t + \int_4^5 P(t) \, \mathrm{d}t$$

- [4] Accélération : $P(t) = 400 \times 0{,}25 \, t = 100 \, t$, dont une primitive est $50 \, t^2$.
- [4] On évalue cette primitive entre 0 et 2 : $50 \times 2^2 - 50 \times 0^2 = 200$ J.
- [4] Palier : $P = 400 \times 0{,}5 = 200$ W, constante ; son intégrale vaut $200 \times (4 - 2) = 400$ J.
- [4] Freinage : $P(t) = 400 \times (0{,}5 - 0{,}5 \, (t - 4)) = 1\,000 - 200 \, t$, dont une primitive est $1\,000 \, t - 100 \, t^2$.
- [4] On évalue entre 4 et 5 : $(5\,000 - 2\,500) - (4\,000 - 1\,600) = 2\,500 - 2\,400 = 100$ J.
- [2] On additionne les trois phases :

  $$W = 200 + 400 + 100$$

- [1] Le travail fourni sur le cycle vaut :

  $$W = 700 \text{ J}$$

::::

**Vérification par la distance.** La force est constante, donc $W = F \times d$. La distance parcourue est l'aire sous $v(t)$ : $0{,}5 + 1 + 0{,}25 = 1{,}75$ m, et $400 \times 1{,}75 = 700$ J ✓.

**Et l'inertie ?** Une table de masse $m$ demande en plus la force $m \, a$ pendant l'accélération. Pour 100 kg et 0,25 m/s², c'est 25 N : la pointe passe à $425 \times 0{,}5 = 212{,}5$ W. Cette énergie revient au freinage : le travail du cycle reste 700 J.

**Puissances.** $P_{\max} = 400 \times 0{,}5 = 200$ W. La puissance moyenne est le travail divisé par la durée du cycle :

$$P_{\text{moy}} = \frac{700}{5} = 140 \text{ W}$$

**Conclusion.** L'axe fournit 700 J par cycle. Sans surcharge, il faut un moteur capable de 200 W ; la puissance moyenne, 140 W, sert au bilan d'énergie.

:::

```python run
FORCE_N = 400
CYCLE_S = 5
STEPS = 50000               # nombre de rectangles


def speed(time_s):
    """Vitesse de l'axe, en m/s."""
    if time_s < 2:
        return 0.25 * time_s
    if time_s < 4:
        return 0.5
    return max(0.0, 0.5 - 0.5 * (time_s - 4))


step = CYCLE_S / STEPS
work = sum(FORCE_N * speed((k + 0.5) * step) * step for k in range(STEPS))
peak = max(FORCE_N * speed(k * step) for k in range(STEPS))
print(f"travail : {work:.0f} J ; puissance maximale : {peak:.0f} W")
print(f"puissance moyenne : {work / CYCLE_S:.0f} W")
```

![Cycle de l'axe : P(t) = 400 v(t) ; aires 200 J, 400 J et 100 J, total 700 J ; puissance maximale 200 W, puissance moyenne 140 W](img/bil-graphe-ex2.svg)

**Sur le graphe.**

- **Les trois aires colorées.** 200 J pendant l'accélération, 400 J pendant le palier, 100 J pendant le freinage.
- **La droite rouge en pointillés.** La puissance moyenne, 140 W, donne la même aire de 700 J sur 5 s.
- **Interprétation.** Le moteur doit tenir le palier à 200 W. La puissance moyenne sert à chiffrer l'énergie, pas à choisir le moteur.

## Exercice 4 — La puissance de coupe en tournage

**Difficulté : 3/5**

**Énoncé.** On chariote un arbre en acier de diamètre 60 mm : l'outil avance le long de l'axe pour réduire le diamètre. Profondeur de passe $a_p = 2$ mm, avance $f = 0{,}2$ mm par tour, vitesse de coupe $v_c = 180$ m/min.

L'effort de coupe vaut $F_c = k_c \, a_p \, f$, avec $k_c = 2000$ N/mm², soit 2 J/mm³, pour cet acier. La chaîne entre le moteur et la broche a un rendement de 0,80.

1. Calculer l'effort de coupe $F_c$.
2. Calculer la puissance de coupe $P_c = F_c \, v_c$, puis la retrouver avec le débit de copeaux, le volume enlevé par seconde.
3. Calculer la puissance que le moteur doit fournir.
4. Calculer la fréquence de rotation de la broche et le couple sur la pièce. On prend le diamètre extérieur.

**Solution**

1. **Effort.** $F_c = 2000 \times 2 \times 0{,}2 = 800$ N.
2. **Puissance.** $v_c = 180 / 60 = 3$ m/s, donc $P_c = 800 \times 3 = 2400$ W. Débit : $2 \times 0{,}2 \times 3000 = 1200$ mm³/s, et $1200 \times 2 = 2400$ W.
3. **Moteur.** $P_m = 2400 / 0{,}80 = 3000$ W.
4. **Broche.** $N = 180 / (\pi \times 0{,}06) \approx 955$ tr/min ; $C = 800 \times 0{,}03 = 24$ N·m.

::: demonstration

**Données.** $D = 60$ mm ; $a_p = 2$ mm ; $f = 0{,}2$ mm/tr ; $v_c = 180$ m/min ; $k_c = 2000$ N/mm², soit 2 J/mm³ ; $\eta = 0{,}80$.

**On cherche.** L'effort et la puissance de coupe, la puissance du moteur, la fréquence de rotation et le couple de la broche.

**Raisonnement.** Démonstration directe : l'effort et la vitesse ont la même direction, donc la puissance est leur produit. On la contrôle par le débit de copeaux, comme en fraisage.

**Étape 1, la coupe.** La section du copeau vaut $a_p \, f$, et la matière défile devant l'outil à la vitesse $v_c$ :

$$F_c = k_c \, a_p \, f \qquad P_c = F_c \, v_c$$

**Étape 2, le moteur et la broche.** On divise par le rendement. À chaque tour, un point de la surface parcourt $\pi D$ :

$$P_m = \frac{P_c}{\eta} \qquad N = \frac{v_c}{\pi D} \qquad C = F_c \times \frac{D}{2}$$

**Étape 3, application numérique.** La section vaut $2 \times 0{,}2 = 0{,}4$ mm², et $v_c = 180 / 60 = 3$ m/s :

$$F_c = 2000 \times 0{,}4 = 800 \text{ N} \qquad P_c = 800 \times 3 = 2400 \text{ W}$$

On en tire la puissance du moteur et la fréquence de rotation, avec $v_c$ en m/min :

$$P_m = \frac{2400}{0{,}80} = 3000 \text{ W} \qquad N = \frac{180}{\pi \times 0{,}06} \approx 954{,}9 \text{ tr/min}$$

Le couple vaut $C = 800 \times 0{,}03 = 24$ N·m.

**Étape 4, contrôles.** Le débit de copeaux est $0{,}4 \times 3000 = 1200$ mm³/s : à 2 J/mm³, la coupe dépense 2400 J chaque seconde. Côté rotation, $\omega = v_c / R = 3 / 0{,}03 = 100$ rad/s, et $C \, \omega = 24 \times 100 = 2400$ W.

**Conclusion.** La coupe demande 2,4 kW, soit 3 kW au moteur ; la broche tourne à environ 955 tr/min avec un couple de 24 N·m.

:::

```python run
from math import pi

DIAMETER_MM = 60
DEPTH_MM = 2
FEED_MM_PER_REV = 0.2
CUTTING_SPEED_M_PER_MIN = 180
SPECIFIC_FORCE_N_PER_MM2 = 2000
EFFICIENCY = 0.80


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


force = SPECIFIC_FORCE_N_PER_MM2 * DEPTH_MM * FEED_MM_PER_REV
speed = CUTTING_SPEED_M_PER_MIN / 60
cutting_power = force * speed
flow = DEPTH_MM * FEED_MM_PER_REV * speed * 1000
energy_per_mm3 = SPECIFIC_FORCE_N_PER_MM2 / 1000
print(f"effort de coupe : {fr(force, 0)} N")
print(f"puissance de coupe : {fr(cutting_power, 0)} W")
print(f"débit : {fr(flow, 0)} mm³/s")
print(f"contrôle : {fr(flow * energy_per_mm3, 0)} W")
print(f"puissance du moteur : {fr(cutting_power / EFFICIENCY, 0)} W")
radius = DIAMETER_MM / 2000
rotation = CUTTING_SPEED_M_PER_MIN / (pi * DIAMETER_MM / 1000)
torque = force * radius
print(f"fréquence de rotation : {fr(rotation)} tr/min")
print(f"couple : {fr(torque, 0)} N·m")
print(f"contrôle : C × ω = {fr(torque * speed / radius, 0)} W")
```

![Exercice 4 : section d'un arbre de diamètre 60 mm qui tourne à ≈ 955 tr/min ; l'outil exerce sur la pièce l'effort de coupe Fc = 800 N, tangent, opposé au défilement de la surface à vc = 3 m/s ; couple sur la pièce 24 N·m ; puissance de coupe 2400 W](img/bil-tournage.svg)

**Sur le schéma.**

- **La flèche orange.** L'effort de l'outil sur la pièce est tangent, à 30 mm de l'axe : il crée un couple résistant de 24 N·m, que la broche doit vaincre.
- **La flèche bleue.** La surface défile à 3 m/s devant l'outil.
- **Interprétation.** La puissance se calcule indifféremment côté translation, $800 \times 3$, ou côté rotation, $24 \times 100$ : c'est la même énergie par seconde.

## Exercice 5 — La presse et son volant d'inertie

**Difficulté : 4/5**

**Énoncé.** Pendant la descente d'une presse, de $t = 0$ à $t = 3$ s, la puissance absorbée par l'emboutissage vaut $P(t) = 4 \, t \, (3 - t)$, en kilowatts. La presse frappe une pièce toutes les 10 s et ne travaille pas entre deux frappes. On néglige les frottements.

1. Calculer le travail fourni à la pièce pendant une frappe.
2. Calculer la puissance maximale et l'instant où elle est atteinte.
3. Calculer la puissance moyenne sur la frappe, puis sur le cycle de 10 s.
4. Un volant d'inertie, une roue lourde qui stocke de l'énergie en tournant, permet au moteur de fournir la puissance moyenne du cycle en continu. Quelle énergie, au total, le volant rend-il pendant la frappe ?

**Solution**

1. **Travail.** $W = \int_0^3 (12 \, t - 4 \, t^2) \, \mathrm{d}t = 54 - 36 = 18$ kJ.
2. **Maximum.** $P'(t) = 12 - 8 \, t$ s'annule en $t = 1{,}5$ s ; $P(1{,}5) = 9$ kW.
3. **Moyennes.** Sur la frappe, $18 / 3 = 6$ kW ; sur le cycle, $18 / 10 = 1{,}8$ kW.
4. **Volant.** Pendant les 3 s, le moteur fournit $1{,}8 \times 3 = 5{,}4$ kJ ; le volant rend $18 - 5{,}4 = 12{,}6$ kJ, qu'il récupère pendant les 7 s de repos.

::: demonstration

**Données.** $P(t) = 4 \, t \, (3 - t)$ kW pour $0 \leq t \leq 3$ s ; $P = 0$ de 3 s à 10 s ; la presse frappe toutes les 10 s.

**On cherche.** Le travail d'une frappe, la puissance maximale, les puissances moyennes et l'énergie rendue par le volant.

**Raisonnement.** Démonstration directe : le travail est l'intégrale de la puissance ; le maximum s'obtient par la dérivée ; la puissance moyenne est le travail divisé par la durée.

:::: calcul Travail et maximum de la frappe
- [3] On développe la puissance :

  $$P(t) = 4 \, t \, (3 - t) = 12 \, t - 4 \, t^2$$

- [4] Une primitive de $12 \, t$ est $6 \, t^2$ ; une primitive de $4 \, t^2$ est $4 \, t^3 / 3$.
- [2] Le travail est l'intégrale de la puissance, entre 0 et 3 s :

  $$W = \int_0^3 P(t) \, \mathrm{d}t = \left[ 6 \, t^2 - \frac{4}{3} \, t^3 \right]_0^3 = 54 - 36 = 18 \text{ kJ}$$

- [4] Des kilowatts multipliés par des secondes donnent des kilojoules.
- [3] La dérivée $P'(t) = 12 - 8 \, t$ est positive avant 1,5 s et négative après : $P$ est maximale en $t = 1{,}5$ s.
- [1] Le travail vaut 18 kJ, et la puissance maximale $4 \times 1{,}5 \times 1{,}5 = 9$ kW.

::::

**Moyennes.** On divise le travail par la durée, celle de la frappe puis celle du cycle :

$$\bar{P}_{\text{frappe}} = \frac{18}{3} = 6 \text{ kW} \qquad \bar{P}_{\text{cycle}} = \frac{18}{10} = 1{,}8 \text{ kW}$$

**Volant.** Le moteur fournit 1,8 kW en continu, soit 5,4 kJ pendant la frappe. Le volant fournit le reste, puis le moteur le recharge pendant le repos :

$$W_{\text{volant}} = 18 - 1{,}8 \times 3 = 12{,}6 \text{ kJ} \qquad 1{,}8 \times 7 = 12{,}6 \text{ kJ}$$

**Pour aller plus loin.** Au début et à la fin de la frappe, la pièce demande moins de 1,8 kW : le moteur recharge encore un peu le volant. Entre ≈ 0,16 s et ≈ 2,84 s, le volant rend donc un peu plus que ce total, ≈ 12,9 kJ. C'est cette valeur qui fixe sa taille.

**Conclusion.** Grâce au volant, un moteur d'environ 1,8 kW suffit en théorie, au lieu d'un moteur de 9 kW qui suivrait la pointe. En pratique, on ajoute les pertes.

:::

```python run
STROKE_S = 3.0
CYCLE_S = 10.0
STEPS = 30000


def power_kw(time_s):
    return 4 * time_s * (3 - time_s)


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


step = STROKE_S / STEPS
work = sum(power_kw((k + 0.5) * step) * step for k in range(STEPS))
peak_time = max((k * step for k in range(STEPS + 1)), key=power_kw)
print(f"travail d'une frappe : {fr(work)} kJ")
print(f"puissance maximale : {fr(power_kw(peak_time))} kW à t = {fr(peak_time)} s")
cycle_mean = work / CYCLE_S
print(f"moyenne sur la frappe : {fr(work / STROKE_S)} kW")
print(f"moyenne sur le cycle : {fr(cycle_mean)} kW")
flywheel = work - cycle_mean * STROKE_S
recharge = cycle_mean * (CYCLE_S - STROKE_S)
print(f"énergie rendue par le volant : {fr(flywheel, 1)} kJ")
print(f"énergie rechargée au repos : {fr(recharge, 1)} kJ")
excess = (power_kw((k + 0.5) * step) - cycle_mean for k in range(STEPS))
largest = sum(value * step for value in excess if value > 0)
print(f"énergie rendue au plus fort de la frappe : {fr(largest, 1)} kJ")
```

![Exercice 5 : puissance d'une presse P(t) = 4t(3 − t) kW, de 0 à 3 s, nulle ensuite jusqu'à 10 s ; aire sous la courbe 18 kJ ; maximum 9 kW à 1,5 s ; moyenne 6 kW sur la frappe et 1,8 kW sur le cycle de 10 s](img/bil-presse.svg)

**Sur le graphe.**

- **L'aire bleue.** Elle vaut 18 kJ, le travail d'une frappe.
- **Les deux droites.** 6 kW est la moyenne sur la frappe ; 1,8 kW est la moyenne sur le cycle, puissance que le moteur fournit en continu.
- **Interprétation.** Pendant la frappe, la pièce reçoit 18 kJ et le moteur n'en fournit que 5,4. Le volant rend les 12,6 kJ manquants. Le moteur le recharge pendant les 7 s de repos.

## Exercice 6 — Le bilan annuel d'une fraiseuse

**Difficulté : 4/5**

La fraiseuse de l'exemple travaillé usine des embases. Par pièce, la coupe dure 2,0 min et appelle 964,6 W au réseau ; la manutention dure ensuite 0,5 min et appelle 150 W.

La machine produit sans arrêt 8 h par jour, 220 jours par an. On prend un prix de 0,25 € par kilowattheure.

![Cycle d'une pièce : ≈ 964,6 W pendant 2,0 min de coupe, 150 W pendant 0,5 min de manutention ; 42 240 pièces par an](img/bil-montage.svg)

1. Combien de pièces la machine produit-elle par an ?
2. Calculer l'énergie appelée par pièce, puis par an, et son coût annuel.
3. Quelle énergie la chaîne perd-elle en un an pendant la coupe ? Combien coûte-t-elle ?
4. On remplace le moteur par un modèle de rendement 0,93 au lieu de 0,90. Calculer l'économie annuelle, puis pour un parc de 30 machines.

**Solution**

1. Un cycle dure 2,5 min, soit 24 pièces par heure : $24 \times 8 \times 220 = 42\,240$ pièces par an.

2. Par pièce, on additionne les deux phases, durées en heures :

   $$0{,}9646 \times \frac{2{,}0}{60} + 0{,}15 \times \frac{0{,}5}{60} \approx 0{,}03340 \text{ kWh}$$

   Par an : environ **1 411 kWh**, soit environ **352,74 €**.

3. Pendant la coupe, les pertes valent $0{,}9646 - 0{,}8 = 0{,}1646$ kW. Sur un an : environ 231,8 kWh, soit ≈ 57,94 €.

4. Avec le nouveau moteur, la machine appelle ≈ 933,5 W pendant la coupe. On économise ≈ 43,8 kWh, soit environ 10,95 € par machine et par an. Pour 30 machines, c'est environ 328,59 €.

::: demonstration

**Données.** Coupe : $P_1 = 0{,}9646$ kW pendant $\Delta t_1 = 2{,}0$ min ; manutention : $P_2 = 0{,}15$ kW pendant $\Delta t_2 = 0{,}5$ min ; 8 h par jour, 220 jours par an ; 0,25 €/kWh. Rendements : variateur 0,97, moteur 0,90, transmission 0,95.

**On cherche.** L'énergie annuelle et son coût, la part des pertes, puis l'économie d'un meilleur moteur.

**Raisonnement.** Démonstration directe : on additionne les énergies des deux phases, puis on multiplie par le nombre $n$ de pièces.

**Formules.** Avec les durées en heures :

$$E_{\text{pièce}} = P_1 \, \Delta t_1 + P_2 \, \Delta t_2 \qquad E_{\text{an}} = n \, E_{\text{pièce}} \qquad E_{\text{pertes}} = n \, (P_1 - P_c) \, \Delta t_1$$

Un moteur de rendement $\eta_m'$ change la puissance appelée pendant la coupe. L'énergie économisée en découle :

$$P_1' = \frac{P_c}{\eta_v \, \eta_m' \, \eta_t} \qquad \Delta E = n \, (P_1 - P_1') \, \Delta t_1$$

**Production annuelle.** Un cycle dure $2{,}0 + 0{,}5 = 2{,}5$ min, donc la machine produit 24 pièces par heure :

$$n = 24 \times 8 \times 220 = 42\,240 \text{ pièces}$$

**Énergie par pièce.** On convertit les minutes en heures :

$$E_{\text{pièce}} = 0{,}9646 \times \frac{2{,}0}{60} + 0{,}15 \times \frac{0{,}5}{60} \approx 0{,}03215 + 0{,}00125 = 0{,}03340 \text{ kWh}$$

**Énergie et coût annuels.**

$$E_{\text{an}} = 0{,}03340 \times 42\,240 \approx 1\,411 \text{ kWh}$$

Le coût se calcule avec l'énergie moins arrondie, $E_{\text{an}} \approx 1\,410{,}96$ kWh :

$$1\,410{,}96 \times 0{,}25 \approx 352{,}74 \text{ €}$$

**Pertes de la chaîne pendant la coupe.**

$$E_{\text{pertes}} = (0{,}9646 - 0{,}8) \times \frac{2{,}0}{60} \times 42\,240 \approx 231{,}8 \text{ kWh}$$

Pour le coût, on reprend ce produit avant de l'arrondir : $0{,}1646 \times 2{,}0 / 60 \times 42\,240 \times 0{,}25 \approx 57{,}94$ €.

**Économie avec un meilleur moteur.**

:::: calcul Économie annuelle du moteur de rendement 0,93
- [3] On recalcule le rendement de la chaîne avec le nouveau moteur :

  $$0{,}97 \times 0{,}93 \times 0{,}95 \approx 0{,}8570$$

- [4] La coupe demande toujours 0,8 kW ; on remonte la chaîne :

  $$P_1' = \frac{0{,}8}{0{,}8570} \approx 0{,}9335 \text{ kW}$$

- [4] Le gain de puissance pendant la coupe vaut $0{,}9646 - 0{,}9335 \approx 0{,}0311$ kW.
- [2] L'énergie économisée sur un an est ce gain multiplié par la durée de coupe annuelle :

  $$\Delta E = 0{,}0311 \times \frac{2{,}0}{60} \times 42\,240 \approx 43{,}8 \text{ kWh}$$

- [1] L'économie annuelle vaut :

  $$43{,}8 \times 0{,}25 \approx 10{,}95 \text{ € par machine}$$

::::

**Parc de 30 machines.** On garde toutes les décimales des puissances, comme le bloc Python : $\Delta E \approx 43{,}812$ kWh. On multiplie par 30, puis par le prix : $30 \times 43{,}812 \times 0{,}25 \approx 328{,}59$ € par an.

**Conclusion.** La fraiseuse appelle environ 1 411 kWh par an, soit ≈ 352,74 € ; un moteur de rendement 0,93 économise environ 10,95 € par an et par machine.

:::

```python run
CUTTING_POWER_KW = 0.8
DRIVE_EFFICIENCY = 0.97
TRANSMISSION_EFFICIENCY = 0.95
CUTTING_MIN = 2.0
HANDLING_MIN = 0.5
HANDLING_POWER_KW = 0.15
PRICE_PER_KWH = 0.25
MACHINES = 30


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


def grid_power(motor_efficiency):
    chain = DRIVE_EFFICIENCY * motor_efficiency * TRANSMISSION_EFFICIENCY
    return CUTTING_POWER_KW / chain


parts = 60 / (CUTTING_MIN + HANDLING_MIN) * 8 * 220
cutting_hours = parts * CUTTING_MIN / 60
handling_hours = parts * HANDLING_MIN / 60
power = grid_power(0.90)
energy = power * cutting_hours + HANDLING_POWER_KW * handling_hours
losses = (power - CUTTING_POWER_KW) * cutting_hours
saving = (power - grid_power(0.93)) * cutting_hours
print(f"{parts:.0f} pièces ; puissance au réseau : {fr(power, 4)} kW")
print(f"énergie : {fr(energy, 0)} kWh")
print(f"coût : {fr(energy * PRICE_PER_KWH, 2)} €")
print(f"pertes : {fr(losses, 1)} kWh, {fr(losses * PRICE_PER_KWH, 2)} €")
print(f"économie : {fr(saving, 1)} kWh, {fr(saving * PRICE_PER_KWH, 2)} €")
print(f"30 machines : {fr(MACHINES * saving * PRICE_PER_KWH, 2)} €")
```

![Énergie annuelle : ≈ 1 411 kWh, dont 1 126,4 kWh de coupe, ≈ 231,8 kWh de pertes et 52,8 kWh de manutention ; un moteur de rendement 0,93 économise ≈ 43,8 kWh](img/bil-graphe-ex3.svg)

**Sur le schéma.**

- **La partie bleue.** 1 126,4 kWh vont réellement à la coupe : c'est l'énergie utile.
- **La partie rouge.** ≈ 231,8 kWh partent en chaleur dans la chaîne pendant la coupe.
- **Interprétation.** Un gain de 3 points de rendement paraît modeste sur une machine. Sur un parc, il se compte en centaines d'euros par an. On le compare au surcoût du moteur avant de décider.

## Exercice 7 — Le moteur d'un convoyeur à cycle variable (exercice pivot : choisir sans surdimensionner)

**Difficulté : 5/5**

**Énoncé.** Le moteur d'un convoyeur d'atelier répète un cycle de 20 s :

- démarrage chargé, 6 kW pendant 2 s ;
- transport, 2,5 kW pendant 10 s ;
- ralentissement, 0,5 kW pendant 2 s ;
- arrêt pendant 6 s.

Le catalogue propose des moteurs de 2,2 kW et de 3 kW. Le constructeur donne deux règles :

- **Échauffement.** La [puissance équivalente](#puissance-equivalente-d-un-cycle) ne dépasse pas la puissance nominale.
- **Pointe.** Le moteur supporte pendant quelques secondes 2 fois sa puissance nominale.

![Exercice 7 : cycle de 20 s du moteur d'un convoyeur ; 6 kW pendant 2 s, 2,5 kW pendant 10 s, 0,5 kW pendant 2 s, 0 pendant 6 s](img/bil-convoyeur.svg)

**Rappel.** [La valeur moyenne d'une fonction](../../mathematiques/fil-1-linearite/integrales.md#la-valeur-moyenne) sur un intervalle de longueur $T$ est son intégrale divisée par $T$ ; pour une fonction en escalier, l'intégrale est une somme de rectangles.

**Rappel.** [Une moyenne pondérée](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) se calcule en multipliant chaque valeur par son effectif, ici sa durée, puis en divisant par l'effectif total.

1. Calculer l'énergie d'un cycle et la puissance moyenne.
2. Calculer la puissance équivalente.
3. Le moteur de 2,2 kW convient-il ? Et celui de 3 kW ?
4. Expliquer pourquoi la puissance moyenne seule aurait conduit à un mauvais choix.

**Solution**

1. **Énergie.** $6 \times 2 + 2{,}5 \times 10 + 0{,}5 \times 2 + 0 \times 6 = 38$ kJ ; $\bar{P} = 38 / 20 = 1{,}9$ kW.
2. **Puissance équivalente.** $\sum P_k^2 \, \Delta t_k = 72 + 62{,}5 + 0{,}5 = 135$ ; $P_{\text{éq}} = \sqrt{135 / 20} \approx 2{,}598$ kW.
3. **Choix.** Le moteur de 2,2 kW chaufferait trop, car 2,598 > 2,2, et sa pointe de 4,4 kW est sous les 6 kW du démarrage. Le moteur de 3 kW convient : 2,598 ≤ 3, et sa pointe atteint tout juste 6 kW.
4. **Piège.** La moyenne, 1,9 kW, passe sous 2,2 kW : elle oublie que l'échauffement croît comme le carré de la puissance et que le démarrage demande 6 kW.

**Décision : retenir le moteur de 3 kW.** Celui de 2,2 kW, choisi sur la puissance moyenne, chaufferait trop et risquerait de caler au démarrage. Le moteur de 3 kW n'a aucune marge en pointe : on fait confirmer sa surcharge admise par le constructeur.

::: demonstration

**Données.** Les quatre phases $(P_k \,; \Delta t_k)$ sont (6 kW ; 2 s), (2,5 kW ; 10 s), (0,5 kW ; 2 s) et (0 ; 6 s). Le cycle dure $T = 20$ s. Les moteurs font 2,2 kW et 3 kW, avec une pointe admise de 2 fois la puissance nominale.

**On cherche.** L'énergie du cycle, les puissances moyenne et équivalente, puis le moteur qui respecte les deux règles.

**Raisonnement.** Démonstration directe : l'énergie est l'aire sous la courbe en escalier. La puissance moyenne pondère chaque puissance par sa durée. La puissance équivalente fait de même avec les carrés, puis on prend la racine.

**Formules.** Chaque phase est un rectangle d'aire $P_k \, \Delta t_k$ :

$$W = \sum_k P_k \, \Delta t_k \qquad \bar{P} = \frac{W}{T} \qquad P_{\text{éq}} = \sqrt{\frac{1}{T} \sum_k P_k^2 \, \Delta t_k}$$

**Étape 1, énergie et moyenne.** On remplace :

$$W = 12 + 25 + 1 + 0 = 38 \text{ kJ} \qquad \bar{P} = \frac{W}{T} = \frac{38}{20} = 1{,}9 \text{ kW}$$

**Étape 2, puissance équivalente.** On pondère les carrés par les durées :

$$\sum P_k^2 \, \Delta t_k = 36 \times 2 + 6{,}25 \times 10 + 0{,}25 \times 2 + 0 = 135$$

On divise par la durée du cycle, puis on prend la racine :

$$P_{\text{éq}} = \sqrt{\frac{135}{20}} = \sqrt{6{,}75} \approx 2{,}598 \text{ kW}$$

**Étape 3, règle thermique.** Pour 2,2 kW : $2{,}598 > 2{,}2$, la règle n'est pas respectée. Pour 3 kW : $2{,}598 \leq 3$, elle l'est.

**Étape 4, règle de pointe.** Le démarrage demande 6 kW. Le moteur de 2,2 kW n'admet que $2 \times 2{,}2 = 4{,}4$ kW ; celui de 3 kW admet $2 \times 3 = 6$ kW, juste ce qu'il faut.

**Conclusion.** Seul le moteur de 3 kW respecte les deux règles. La puissance moyenne, 1,9 kW, sous-estime l'échauffement, car les phases fortes comptent au carré.

:::

```python run
from math import sqrt

PHASES = ((6.0, 2), (2.5, 10), (0.5, 2), (0.0, 6))   # (kW, s)
CANDIDATES_KW = (2.2, 3.0)
PEAK_FACTOR = 2


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


period = sum(duration for _, duration in PHASES)
energy = sum(power * duration for power, duration in PHASES)
squares = sum(power ** 2 * duration for power, duration in PHASES)
mean_power = energy / period
equivalent = sqrt(squares / period)
peak = max(power for power, _ in PHASES)
print(f"cycle : {period} s ; énergie : {fr(energy, 0)} kJ")
print(f"puissance moyenne : {fr(mean_power, 1)} kW")
print(f"somme des carrés : {fr(squares, 0)}")
print(f"puissance équivalente : {fr(equivalent)} kW")
for rated in CANDIDATES_KW:
    allowed_peak = PEAK_FACTOR * rated
    suitable = equivalent <= rated and peak <= allowed_peak
    verdict = "convient" if suitable else "ne convient pas"
    print(f"moteur {fr(rated, 1)} kW, pointe {fr(allowed_peak, 1)} kW : {verdict}")
```

![Exercice 7 : cycle du convoyeur comparé aux deux moteurs ; puissance moyenne 1,9 kW, puissance équivalente ≈ 2,598 kW ; moteur de 2,2 kW (pointe 4,4 kW) insuffisant ; moteur de 3 kW (pointe 6 kW) suffisant](img/bil-convoyeur-graphe.svg)

**Sur le graphe.**

- **Les deux droites vertes.** La moyenne, 1,9 kW, passe sous 2,2 kW ; la puissance équivalente, ≈ 2,598 kW, passe au-dessus.
- **Les deux pointillés rouges.** La pointe admise par le moteur de 2,2 kW, 4,4 kW, reste sous le démarrage à 6 kW ; celle du moteur de 3 kW l'atteint.
- **Interprétation.** Sur un cycle variable, un moteur se choisit sur la pointe et sur la puissance équivalente, jamais sur la seule puissance moyenne.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. On fraise de l'aluminium, d'énergie spécifique 0,7 J/mm³, avec 2 mm de profondeur, 30 mm de largeur et une avance de 1 000 mm/min. Calculez la puissance de coupe.
2. La transmission de cette fraiseuse a un rendement de 0,80. Choisissez le moteur parmi 0,75 kW, 1,1 kW et 1,5 kW, sans surcharge.
3. Karim affirme : « Un moteur à 0,90 et une transmission à 0,80 donnent un rendement global de 0,85, la moyenne. » Vrai ou faux ? Justifiez par une phrase.
4. Un moteur fournit 3 kW pendant 4 s, puis 1 kW pendant 6 s, et recommence. Calculez l'énergie d'un cycle et la puissance moyenne, puis la puissance équivalente.
5. Cette question vient du cours sur la puissance et le rendement. Calculez le couple d'un moteur qui fournit 1,5 kW à 1 450 tr/min.

**Solution**

1. **0,7 kW.** On multiplie 2 par 30, par 1 000 et par 0,7, puis on divise par 60 000. À revoir : [Puissance de coupe](#puissance-de-coupe).
2. **1,1 kW.** On divise 0,7 par 0,80 : le moteur doit fournir 0,875 kW. À revoir : [Remonter la chaîne](#remonter-la-chaine).
3. **Faux.** Les rendements se multiplient : 0,90 fois 0,80 donne 0,72. À revoir : [Remonter la chaîne](#remonter-la-chaine).
4. **18 kJ, 1,8 kW, puis environ 2,05 kW.** La moyenne des carrés vaut 42 divisé par 10, dont on prend la racine. À revoir : [Travail et énergie sur un cycle variable](#travail-et-energie-sur-un-cycle-variable) et [Puissance équivalente d'un cycle](#puissance-equivalente-d-un-cycle).
5. **Environ 9,88 N·m.** On convertit la vitesse, 151,8 rad/s, puis on divise 1 500 par ce nombre. À revoir : [puissance et rendement](puissance-rendement.md).

## L'essentiel

- Pour dimensionner, on part de l'outil et l'on divise par chaque rendement.
  - $\boldsymbol{P_{\text{amont}} = \dfrac{P_{\text{aval}}}{\eta}}$
- En fraisage, le point de départ est la puissance de coupe, en kW.
  - $\boldsymbol{P_c = \dfrac{a_p \times a_e \times v_f \times k_c}{60\,000}}$
- Sur un cycle variable, le travail est l'aire sous la courbe de puissance.
  - $\boldsymbol{W = \displaystyle\int_{t_1}^{t_2} P(t) \, \mathrm{d}t}$
- Si la puissance est constante par phases, on additionne des rectangles.
  - $\boldsymbol{E = \sum_k P_k \times \Delta t_k}$
- À puissance constante, on prend la taille normalisée juste au-dessus de la puissance sur l'arbre. Sur un cycle, on vérifie la pointe et la puissance équivalente.
  - $\boldsymbol{P_{\text{éq}} = \sqrt{\dfrac{1}{T} \sum_k P_k^2 \, \Delta t_k}}$
- Image mentale : un seau percé passé de main en main. Pour en livrer 8 litres au bout, il faut en verser davantage au départ.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une puissance de coupe en fraisage | $P_c = a_p \, a_e \, v_f \, k_c / 60\,000$, en kW, avec mm, mm/min et J/mm³ | Exercice 2 |
| Calculer une puissance de coupe en tournage | $P_c = F_c \, v_c$, avec $F_c = k_c \, a_p \, f$, $k_c$ en N/mm² et $v_c$ en m/s | Exercice 4 |
| Remonter la chaîne vers le réseau | diviser par chaque $\eta$ | Exemple travaillé, exercice 1 |
| Choisir un moteur, puissance constante | taille normalisée juste au-dessus de la puissance sur l'arbre | Exemple travaillé, exercice 1 |
| Choisir un moteur, cycle variable | $P_{\text{éq}} = \sqrt{\sum P_k^2 \, \Delta t_k / T}$ sous la puissance nominale, et pointe du cycle sous la pointe admise | Exercice 7 |
| Trouver le couple sur un arbre | $C = P / \omega$, avec $\omega = 2 \pi N / 60$ | Exercices 2 et 4 |
| Calculer un travail quand la puissance varie | $W = \int P(t) \, \mathrm{d}t$, ou l'aire sous la courbe | Exercices 3 et 5 |
| Réduire la pointe du moteur | un volant d'inertie rend l'énergie manquante | Exercice 5 |
| Chiffrer l'énergie et le coût d'une année | $E = \sum P_k \, \Delta t_k$ en kWh, multipliée par le prix | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Massachusetts Institute of Technology, *Design and Manufacturing II*, cours 5 « Cutting Analysis », 2025 (en anglais)](https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2025/mit2_008_s25_lec05.pdf) : preuve « La puissance de coupe, du copeau au kilowatt ».
- [Delphine Chareyron, Hélène Horsin Molinaro et Bernard Multon, *Comment définir le rendement d'un convertisseur d'énergie ?*, École normale supérieure Paris-Saclay, Éduscol, 2021](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/12858/12858-les-chiffres-de-lenergie-comment-definir-le-rendement-dun-convertisseur-denergie-ensps.pdf) : preuve « Diviser par chaque rendement », et rendement qui change avec la charge.
- [Manon Leconte, *Conservation de l'énergie*, École normale supérieure de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/conserv_energie/conserv_energie_meca.pdf) : preuve « Le travail, intégrale de la puissance ».
- [Thierry Nowak, *Fondamentaux de la transmission de puissance électromécanique*, « Choix du couple moteur », École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/choix_couple_moteur.html) : preuve « La puissance constante qui chauffe autant », et ordre de grandeur de la pointe admise.
- [Université Frères Mentouri Constantine 1, *Efforts et puissance de coupe*, cours 6](https://fac.umc.edu.dz/ista/pdf/cours/Cours%206%20Efforts%20et%20puissance%20de%20coupe.pdf) : choix de la machine avec le rendement, et valeur de 2 J/mm³ pour un acier.
- [Massachusetts Institute of Technology, *Cutting Processes*, cours de M. Culpepper (en anglais)](https://web.mit.edu/2.008/www/lectures/Culpepper-Cutting.pdf) : énergies spécifiques de 0,4 à 1,1 J/mm³ pour les alliages d'aluminium.

## Vidéos et liens

- [Vidéo — Guillaume Fraysse : usinage, paramètres de coupe, classe préparatoire](https://www.youtube.com/watch?v=O-8judvR4m8)
- [Vidéo — TSI Alès (technologie et sciences industrielles) : le rendement d'un réducteur dans un calcul de puissance](https://www.youtube.com/watch?v=c2lSl0snLys)
- [Vidéos : puissance de coupe en fraisage (YouTube)](https://www.youtube.com/results?search_query=puissance+de+coupe+fraisage+calcul)
- [Vidéos : bilan de puissance d'une chaîne de transmission (YouTube)](https://www.youtube.com/results?search_query=bilan+de+puissance+cha%C3%AEne+de+transmission+rendement)
- [Vidéos : choisir un moteur électrique pour une machine (YouTube)](https://www.youtube.com/results?search_query=dimensionnement+moteur+%C3%A9lectrique+machine)
- [Vidéos : travail d'une force variable et intégrale (YouTube)](https://www.youtube.com/results?search_query=travail+force+variable+int%C3%A9grale+puissance)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
