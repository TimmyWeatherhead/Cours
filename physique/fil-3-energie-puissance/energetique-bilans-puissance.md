---
id: Timmy-PHY-ENE-EBIL-001
titre: Énergétique (F314) : bilans de puissance et choix d'un moteur
niveau: avance
classe: BAC+2
tags: [but-gmp, F314, énergétique, bilan de puissance, puissance de coupe, rendement, intégrale, choix d'un moteur]
ordre: 6
resume: Le bilan de puissance part du besoin de l'outil et remonte la chaîne en divisant par chaque rendement, pour choisir le moteur ; dans l'autre sens, il chiffre les pertes. La puissance de coupe Pc = ap × ae × vf × kc / 60 000 donne le besoin en fraisage. Sur un cycle variable, le travail est l'intégrale de la puissance, W = ∫ P(t) dt, et l'énergie annuelle se facture en kWh.
---

> **Fil rouge 3 (énergie & puissance)** · **Vient de** : [puissance et rendement](puissance-rendement.md) (Tle), [poulies, palans et courroies](poulies-palans-courroies.md) (BUT), [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) (BUT) · outil maths : [intégrales](../../mathematiques/fil-1-linearite/integrales.md) · **Sert à** : choix des motorisations, audit énergétique d'un atelier, coût de revient d'une pièce

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R4.05 « Ingénierie de construction mécanique » : transmission de puissance, calculs de puissance et rendements

# Ce que la notion représente

## Un bilan qui se lit dans les deux sens

<!-- zone-niveau bilan-dimensionner : Terminale → BAC+2 -->
::: niveau Terminale
En Première, on a défini le **rendement** d'un convertisseur : c'est le quotient de la puissance utile qu'il fournit par la puissance qu'il reçoit, $\eta = \dfrac{P_{\text{utile}}}{P_{\text{reçue}}}$. Il est toujours inférieur à 1, car une partie de la puissance reçue est dissipée, surtout en chaleur. Le cours de Terminale [puissance et rendement](puissance-rendement.md) a ajouté que, dans une chaîne de convertisseurs, la puissance utile d'un bloc est la puissance reçue par le suivant.

Sur une fraiseuse, la chaîne compte trois blocs : le **variateur**, boîtier électronique qui alimente le moteur depuis le réseau et règle sa vitesse ; le **moteur** électrique ; la **transmission** (courroie, engrenages), qui entraîne la **broche**, l'arbre qui porte l'outil. Au bout de la chaîne, on connaît la puissance que l'outil dépense pour couper la matière : la **puissance de coupe** $P_c$, 0,8 kW dans l'exemple du cours. On cherche ce que chaque bloc doit recevoir. Puisque $P_{\text{utile}} = \eta \times P_{\text{reçue}}$, on a $P_{\text{reçue}} = P_{\text{utile}} \div \eta$ : on **divise** par le rendement, en remontant de la broche vers le réseau.

Exemple du cours : la transmission, de rendement 0,95, doit recevoir $0{,}8 \div 0{,}95 \approx 0{,}842$ kW, la puissance que le moteur fournit sur son arbre ; le moteur, de rendement 0,90, reçoit $0{,}842 \div 0{,}90 \approx 0{,}936$ kW ; le variateur, de rendement 0,97, appelle au réseau $0{,}936 \div 0{,}97 \approx 0{,}965$ kW. Partir de ce calcul pour choisir le moteur s'appelle **dimensionner** la chaîne. Cette démarche de conception n'est pas au programme de physique-chimie de Terminale générale ; en Terminale STI2D, l'enseignement spécifique « énergies et environnement » de 2I2D fait définir les choix de constituants d'une chaîne d'énergie. Appliquée au choix du moteur d'une machine-outil, elle s'apprend après le bac, en BUT GMP : c'est l'objet de ce cours de 2e année.
:::

::: niveau BAC+1
Depuis le cours de Terminale [puissance et rendement](puissance-rendement.md), on sait suivre la puissance dans une chaîne, de l'entrée vers la sortie : chaque bloc rend une fraction $\eta$ de ce qu'il reçoit, et le rendement global est le produit des rendements. En 1re année, le cours [poulies, palans et courroies](poulies-palans-courroies.md) l'a appliqué à un palan, où chaque poulie rend une fraction $\eta$ de la tension qu'elle reçoit. Ici, la chaîne de la broche compte un variateur (0,97), un moteur (0,90) et une transmission (0,95) ; son rendement global vaut $0{,}97 \times 0{,}90 \times 0{,}95 \approx 0{,}829$.

En 2e année, la même chaîne devient un **outil de conception** : on la parcourt à contre-courant. Le technicien qui doit motoriser une broche connaît d'abord le besoin de l'outil, la puissance de coupe $P_c = 0{,}8$ kW. Il **divise** par le rendement de chaque bloc, de la broche vers le réseau : la transmission demande au moteur $0{,}8 \div 0{,}95 \approx 0{,}842$ kW sur son arbre, le moteur reçoit $\approx 0{,}936$ kW et le réseau délivre $\approx 0{,}965$ kW. La puissance mécanique du moteur, $\approx 0{,}842$ kW, sert à le choisir dans la gamme normalisée.
:::

::: niveau BAC+2
Au BUT, la chaîne de puissance devient un **outil de conception**. Le technicien qui doit motoriser une broche connaît d'abord le besoin de l'outil : la puissance de coupe $P_c$. Il remonte la chaîne à contre-courant, de la broche vers le réseau, en **divisant** par le rendement de chaque bloc : transmission, moteur, variateur. Il obtient la puissance que le moteur doit fournir, puis celle que le réseau doit délivrer.
:::

![Chaîne réseau, variateur (0,97), moteur (0,90), transmission (0,95), broche : pour dimensionner, on part de Pc et on divise ; pour auditer, on part du réseau et on multiplie](img/bil-bilan.svg)

<!-- zone-niveau bilan-auditer : Terminale → BAC+2 -->
::: niveau Terminale
Le même schéma se lit aussi dans l'autre sens, du réseau vers l'outil, comme dans le cours de Terminale [puissance et rendement](puissance-rendement.md) : chaque bloc fournit la puissance qu'il reçoit multipliée par son rendement, et la différence entre les deux est la **puissance dissipée**, perdue surtout en chaleur. Exemple du cours : la machine appelle ≈ 964,6 W au réseau ; le variateur en fournit ≈ 935,7 W au moteur et en dissipe ≈ 28,9 W ; le moteur fournit ≈ 842,1 W sur son arbre et en dissipe ≈ 93,6 W ; la transmission livre 800 W à l'outil et en dissipe ≈ 42,1 W. C'est un bilan de puissance, comme celui d'un circuit électrique vu en Première : la puissance reçue est égale à la somme de la puissance utile et des puissances dissipées. Mener ce bilan sur une machine existante pour savoir où part l'énergie s'appelle un **audit** ; cette démarche est enseignée en BUT GMP, dans ce cours de 2e année.
:::

::: niveau BAC+1
Le même schéma se lit aussi dans le sens du courant, comme dans le cours de Terminale [puissance et rendement](puissance-rendement.md) : on part de la puissance appelée au réseau, ≈ 964,6 W, on multiplie par chaque rendement, et on chiffre ce que chaque bloc transforme en chaleur : ≈ 28,9 W dans le variateur, ≈ 93,6 W dans le moteur, ≈ 42,1 W dans la transmission, pour 800 W à l'outil. Appliqué à une machine existante, ce calcul s'appelle un **audit** : il dit quel bloc améliorer en premier, ici le moteur.
:::

::: niveau BAC+2
Le même schéma se lit aussi dans le sens du courant, pour **auditer** une machine existante : on part de la puissance appelée au réseau, on multiplie par chaque rendement, et on chiffre ce que chaque bloc transforme en chaleur. Le code F314 vient de l'ancien programme du DUT GMP (2010), dont la fiche « Énergétique » visait à évaluer le travail et la puissance.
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
Le **fraisage** est un usinage : une fraise, outil qui tourne sur lui-même, avance dans la pièce et enlève la matière en copeaux. À chaque minute, elle découpe un pavé de matière dont les trois dimensions sont la **profondeur de passe** $a_p$ (l'épaisseur enlevée), l'**engagement radial** $a_e$ (la largeur attaquée par la fraise) et la **vitesse d'avance** $v_f$ (la longueur parcourue en une minute). Le volume enlevé par minute est celui d'un pavé : $Q = a_p \times a_e \times v_f$. Exemple du cours (exercice 2) : avec $a_p = 3$ mm, $a_e = 20$ mm et $v_f = 400$ mm/min, $Q = 3 \times 20 \times 400 = 24\,000$ mm³ par minute, soit $24\,000 \div 60 = 400$ mm³ par seconde.

Couper la matière demande de l'énergie : environ 2 J pour chaque millimètre cube d'un acier courant, 0,7 J pour un alliage d'aluminium, plus tendre. Ce nombre, en joules par millimètre cube, s'appelle l'**énergie spécifique de coupe** $k_c$. La puissance étant l'énergie transférée par seconde, l'outil dépense $400 \times 2 = 800$ J par seconde, soit 800 W. Le vocabulaire de l'usinage et l'énergie spécifique de coupe ne sont pas au programme de Terminale : ils sont enseignés en BUT GMP, et ce cours de 2e année les emploie.
:::

::: niveau BAC+1
En fraisage, la fraise enlève à chaque minute un pavé de matière de volume $Q = a_p \times a_e \times v_f$ : la profondeur de passe $a_p$, multipliée par l'engagement radial $a_e$ et par la vitesse d'avance $v_f$. Exemple du cours (exercice 2) : $Q = 3 \times 20 \times 400 = 24\,000$ mm³/min, soit 400 mm³/s. Chaque millimètre cube enlevé demande une énergie $k_c$, l'**énergie spécifique de coupe**, qui dépend de la matière : environ 2 J/mm³ pour un acier courant, 0,7 J/mm³ pour un alliage d'aluminium. Pour l'acier, la coupe dépense donc $400 \times 2 = 800$ J chaque seconde : $P_c = 800$ W. Ce calcul, qui part d'un réglage d'usinage pour aboutir à une puissance, est celui du dimensionnement étudié en 2e année.
:::

::: niveau BAC+2
En fraisage, la fraise enlève à chaque minute un volume de matière $Q = a_p \times a_e \times v_f$ : la profondeur de passe $a_p$, multipliée par l'engagement radial $a_e$ et par la vitesse d'avance $v_f$. Chaque millimètre cube enlevé demande une énergie $k_c$, l'**énergie spécifique de coupe**, qui dépend de la matière : environ 2 J/mm³ pour un acier courant, 0,7 J/mm³ pour un alliage d'aluminium.
:::

![Fraisage d'une embase : profondeur de passe ap, engagement radial ae, vitesse d'avance vf ; volume enlevé par minute Q = ap × ae × vf](img/bil-coupe.svg)

La puissance de coupe est l'énergie dépensée par seconde : le volume enlevé par seconde multiplié par $k_c$.

::: facile
La fraise enlève de la matière à chaque minute.
Plus elle enlève de matière, plus il faut de puissance.
L'acier demande plus d'énergie que l'aluminium.
:::

## Quand la puissance varie : l'intégrale

<!-- zone-niveau integrale-puissance : Terminale → BAC+2 -->
::: niveau Terminale
Sur un cycle d'usinage, la puissance ne reste pas constante : l'axe accélère, avance à vitesse constante, puis freine. Pendant une phase à puissance constante, l'énergie transférée vaut $E = P \times \Delta t$, comme en Première. Sur le graphique de $P$ en fonction du temps, ce produit est l'aire d'un rectangle de hauteur $P$ et de largeur $\Delta t$ : dans l'exercice 3, le palier à 200 W pendant 2 s transfère $200 \times 2 = 400$ J.

Quand la puissance varie, on découpe la durée en petits intervalles sur lesquels elle change peu, et l'on additionne les petits rectangles : l'énergie est l'**aire sous la courbe** $P(t)$. En mathématiques, le programme de Terminale appelle cette aire l'[intégrale](../../mathematiques/fil-1-linearite/integrales.md) de la fonction $P$, continue et positive, sur l'intervalle de temps, et la calcule avec une primitive. Exemple du cours (exercice 3) : pendant l'accélération, la puissance monte régulièrement de 0 à 200 W en 2 s ; l'aire sous la courbe est celle d'un triangle de base 2 s et de hauteur 200 W, soit $2 \times 200 \div 2 = 200$ J. Calculer en physique un travail comme l'intégrale de la puissance n'est pas au programme de physique-chimie de Terminale : c'est une méthode du BUT GMP, employée dans ce cours de 2e année.
:::

::: niveau BAC+1
Sur un cycle d'usinage, la puissance ne reste pas constante : l'axe accélère, avance à vitesse constante, puis freine. Pour une phase à puissance constante, l'énergie vaut $P \times \Delta t$ ; dans l'exercice 3, le palier transfère $200 \times 2 = 400$ J. Quand la puissance varie, on additionne une infinité de petits produits $P(t) \, \mathrm{d}t$ : c'est l'[intégrale](../../mathematiques/fil-1-linearite/integrales.md) de la puissance, vue en Terminale comme l'**aire sous la courbe**. Pendant l'accélération de l'exercice 3, $P(t) = 100 \, t$ en watts, et l'intégrale de 0 à 2 s, calculée avec la primitive $50 \, t^2$, vaut 200 J.
:::

::: niveau BAC+2
Sur un cycle d'usinage, la puissance ne reste pas constante : l'axe accélère, avance à vitesse constante, puis freine. Pour une phase à puissance constante, l'énergie vaut $P \times \Delta t$. Quand la puissance varie, on additionne une infinité de petits produits $P(t) \, \mathrm{d}t$ : c'est l'[intégrale](../../mathematiques/fil-1-linearite/integrales.md) de la puissance, l'**aire sous la courbe** $P(t)$.
:::

![Puissance d'un axe sur un cycle : montée, palier, freinage ; le travail est l'aire sous la courbe P(t)](img/bil-integrale.svg)

> **À retenir** : on dimensionne en partant de la coupe et en divisant par les rendements ; on audite en partant du réseau et en multipliant. Sur un cycle variable, l'énergie est l'intégrale de la puissance.

::: facile
Pendant un cycle, la puissance change.
L'énergie est la surface sous la courbe de puissance.
On calcule cette surface avec une intégrale.
:::

```mermaid
flowchart TB
    C["Besoin de l'outil<br/>Pc"] -->|"÷ η transmission"| M["Puissance du moteur"]
    M -->|"÷ η moteur"| E["Puissance électrique<br/>du moteur"]
    E -->|"÷ η variateur"| R["Puissance appelée<br/>au réseau"]
    M --> N["Choix du moteur<br/>normalisé"]
    R --> F["Énergie et coût<br/>sur un an"]
```

# Les formules

## Puissance de coupe en fraisage

$$P_c = \frac{a_p \times a_e \times v_f \times k_c}{60\,000}$$

avec $a_p$ et $a_e$ en mm, $v_f$ en mm/min, $k_c$ en J/mm³ et $P_c$ en kW. Le nombre 60 000 regroupe deux conversions : 60 pour passer des minutes aux secondes, 1 000 pour passer des watts aux kilowatts.

## Remonter la chaîne

La puissance à fournir en amont d'un bloc est la puissance qu'il doit délivrer divisée par son rendement :

$$P_{\text{amont}} = \frac{P_{\text{aval}}}{\eta} \qquad P_{\text{réseau}} = \frac{P_c}{\eta_1 \times \eta_2 \times \cdots}$$

**Ce que cela représente.**

- **Données.** $P_c = 0{,}8$ kW ; transmission 0,95 ; moteur 0,90 ; variateur 0,97.
- **Méthode.** On divise successivement : $P_{\text{réseau}} = \dfrac{0{,}8}{0{,}95 \times 0{,}90 \times 0{,}97}$.
- **Résultat.** $P_{\text{réseau}} \approx 0{,}965$ kW : le réseau fournit ≈ 164,6 W de plus que la coupe.
- **Interprétation.** Le moteur se choisit sur la puissance **mécanique** qu'il doit fournir, ici ≈ 0,842 kW, en prenant la puissance normalisée immédiatement supérieure.

![Flux de puissance de la broche : ≈ 964,6 W appelés, ≈ 28,9 W perdus par le variateur, ≈ 93,6 W par le moteur, ≈ 42,1 W par la transmission, 800 W à la coupe](img/bil-graphe-ex.svg)

## Travail et énergie sur un cycle variable

$$W = \int_{t_1}^{t_2} P(t) \, \mathrm{d}t \qquad P(t) = \vec{F} \cdot \vec{v}(t)$$

Sur une suite de phases à puissance constante, l'intégrale devient une somme :

$$E = \sum_k P_k \times \Delta t_k$$

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $P_c$ | puissance de coupe, en kW | 0,8 kW pour une embase en acier |
| $a_p$ | profondeur de passe, en mm | 3 mm |
| $a_e$ | engagement radial, en mm | 20 mm |
| $v_f$ | vitesse d'avance, en mm/min | 400 mm/min |
| $k_c$ | énergie spécifique de coupe, en J/mm³ | 2 J/mm³ pour un acier courant |
| $\eta_k$ | rendement du bloc $k$ | 0,90 pour le moteur |
| $W$, $E$ | travail ou énergie, en J ou en kWh | énergie par pièce, par an |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Puissance et<br/>rendement (Tle)"] --> N["Bilans de puissance<br/>F314 (BUT)"]
    I["Intégrales<br/>(maths)"] --> N
    D["Dynamique du solide<br/>F313 (BUT)"] --> N
    N --> M["Choix d'une<br/>motorisation"]
    click T href "puissance-rendement.md"
    click I href "../../mathematiques/fil-1-linearite/integrales.md"
    click D href "../fil-2-mouvement/dynamique-solide.md"
```

Le fil 3 se referme ici. La 3ème nommait les conversions, la Première chiffrait le travail, l'énergie mécanique et le rendement d'un convertisseur, la Terminale suivait la [puissance et le rendement](puissance-rendement.md) le long d'une chaîne. Le BUT en fait une **méthode de dimensionnement** : partir du besoin, remonter la chaîne, choisir le moteur, chiffrer l'énergie.

Les [intégrales](../../mathematiques/fil-1-linearite/integrales.md) traitent les cycles où la puissance varie, et la [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) donne le couple nécessaire pendant les accélérations, qui fixe souvent la taille du moteur plus que la coupe elle-même.

# Exemple travaillé

**La coupe d'une embase exige $P_c = 0{,}8$ kW. La chaîne comprend un variateur de rendement 0,97, un moteur de rendement 0,90 et une transmission de rendement 0,95.** On cherche la puissance mécanique du moteur, la puissance appelée au réseau, les pertes et le moteur normalisé à choisir parmi 0,55 kW, 0,75 kW, 1,1 kW et 1,5 kW.

**Étape 1, puissance mécanique du moteur.** La transmission doit délivrer 0,8 kW :

$$P_m = \frac{0{,}8}{0{,}95} \approx 0{,}842 \text{ kW}$$

**Étape 2, puissance électrique reçue par le moteur.**

$$P_e = \frac{0{,}842}{0{,}90} \approx 0{,}936 \text{ kW}$$

**Étape 3, puissance appelée au réseau.**

$$P_{\text{réseau}} = \frac{0{,}936}{0{,}97} \approx 0{,}965 \text{ kW}$$

**Étape 4, pertes.** $0{,}965 - 0{,}8 = 0{,}165$ kW, soit environ 17 % de la puissance appelée : $0{,}165 / 0{,}965 \approx 0{,}171$.

**Étape 5, choix du moteur.** Le moteur doit fournir ≈ 0,842 kW sur son arbre. Un moteur de 0,75 kW serait trop faible ; on retient la taille immédiatement supérieure, **1,1 kW**. On ne prend pas deux tailles au-dessus : un moteur très peu chargé fonctionne loin de son meilleur rendement.

![Flux de puissance de la broche : ≈ 964,6 W appelés au réseau, 800 W à la coupe, pertes ≈ 164,6 W](img/bil-graphe-ex.svg)

**Sur le schéma.**

- **Les trois flèches rouges.** Le variateur perd ≈ 28,9 W, le moteur ≈ 93,6 W, la transmission ≈ 42,1 W : le moteur reste la première source de chaleur.
- **La bande d'arrivée.** Elle représente 800 W sur ≈ 964,6 W, soit un rendement global de ≈ 0,829.
- **Interprétation.** Pour réduire la facture, on choisit d'abord un moteur de meilleur rendement ; c'est l'objet de l'exercice 6.

# Pièges classiques

> **Piège classique** : dimensionner le moteur sur la puissance de coupe. $P_c$ est la puissance **utile** à l'outil ; le moteur doit fournir $P_c$ divisée par le rendement de la transmission. Un moteur choisi sur $P_c$ seule cale ou surchauffe à la première passe à pleine charge.

> **Piège n°2** : oublier les conversions d'unités de la formule de coupe. Avec $a_p$ et $a_e$ en mm et $v_f$ en mm/min, le dénominateur 60 000 donne des kW.
>
> Sans lui, on trouve 48 000 au lieu de 0,8 : un ordre de grandeur absurde qui doit alerter.

> **Piège n°3** : traiter un cycle variable avec une seule puissance. Sur un cycle, la coupe, l'approche et les déplacements rapides n'ont pas le même besoin. On calcule l'énergie phase par phase, ou par une intégrale quand la puissance varie continûment ; une puissance moyenne mal estimée sous-dimensionne le moteur sur les pics.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Remonter la chaîne d'une broche

**Difficulté : 1/5**

**Énoncé.** L'outil d'une perceuse à colonne demande une puissance de coupe de 2,4 kW. La transmission par courroie a un rendement de 0,90 et le moteur électrique un rendement de 0,85.

1. Calculer la puissance mécanique que le moteur doit fournir sur son arbre.
2. Calculer la puissance électrique absorbée par le moteur.
3. Calculer les pertes et le rendement global de la chaîne.
4. Choisir le moteur parmi 2,2 kW, 3 kW et 4 kW.

**Solution**

1. **Arbre moteur.** $P_m = 2{,}4 / 0{,}90 \approx 2{,}667$ kW.
2. **Puissance absorbée.** $P_a = 2{,}667 / 0{,}85 \approx 3{,}137$ kW.
3. **Pertes.** $3{,}137 - 2{,}4 \approx 0{,}737$ kW ; rendement global $0{,}90 \times 0{,}85 = 0{,}765$.
4. **Choix.** Le moteur de 2,2 kW est trop faible pour fournir 2,667 kW ; on retient **3 kW**.

::: demonstration

**Données.** $P_c = 2{,}4$ kW ; $\eta_t = 0{,}90$ ; $\eta_m = 0{,}85$ ; tailles normalisées 2,2 kW, 3 kW et 4 kW.

**On cherche.** La puissance sur l'arbre du moteur, la puissance absorbée, les pertes et la taille du moteur.

**Raisonnement.** Démonstration directe : on part du besoin de l'outil et l'on remonte la chaîne en divisant par le rendement de chaque bloc.

**Étape 1, transmission.** Elle reçoit $P_m$ et rend $\eta_t \, P_m = P_c$ :

$$P_m = \frac{P_c}{\eta_t} = \frac{2{,}4}{0{,}90} \approx 2{,}667 \text{ kW}$$

**Étape 2, moteur.** De même, $\eta_m \, P_a = P_m$ :

$$P_a = \frac{P_m}{\eta_m} = \frac{2{,}667}{0{,}85} \approx 3{,}137 \text{ kW}$$

**Étape 3, pertes.** Elles valent $P_a - P_c \approx 0{,}737$ kW. Le rendement global est le produit des rendements :

$$\eta = \eta_t \times \eta_m = 0{,}90 \times 0{,}85 = 0{,}765$$

**Étape 4, choix.** La puissance nominale d'un moteur est celle qu'il fournit sur son arbre. Elle doit dépasser 2,667 kW : 2,2 kW ne suffit pas, 3 kW convient.

**Conclusion.** Le moteur de 3 kW absorbe environ 3,137 kW au réseau pour 2,4 kW de coupe.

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
- **Les flèches rouges.** Le moteur perd ≈ 0,471 kW, la transmission ≈ 0,267 kW.
- **Interprétation.** Le moteur se choisit d'après la puissance sur son arbre, 2,667 kW, et non d'après la puissance de coupe.

## Exercice 2 — Puissance de coupe et couple du moteur

**Difficulté : 2/5**

Fraisage d'une embase en acier : profondeur de passe $a_p = 3$ mm, engagement radial $a_e = 20$ mm, vitesse d'avance $v_f = 400$ mm/min, énergie spécifique de coupe $k_c = 2$ J/mm³. Entre le moteur et la broche, la transmission a un rendement de 0,85. Le moteur tourne à 1 450 tr/min.

1. Calculer la puissance de coupe.
2. Calculer la puissance mécanique que le moteur doit fournir, et choisir un moteur parmi 0,75 kW, 1,1 kW et 1,5 kW.
3. Calculer le couple sur l'arbre du moteur.
4. Avec le moteur choisi, quelle vitesse d'avance maximale peut-on programmer, les autres réglages restant les mêmes ?

**Solution**

1. On applique la formule de la puissance de coupe :

   $$P_c = \frac{3 \times 20 \times 400 \times 2}{60\,000} = \frac{48\,000}{60\,000} = 0{,}8 \text{ kW}$$

2. On divise par le rendement de la transmission :

   $$P_m = \frac{0{,}8}{0{,}85} \approx 0{,}941 \text{ kW}$$

   Le moteur de 0,75 kW est trop faible, on retient **1,1 kW**.

3. À 1 450 tr/min, $\omega \approx 151{,}8$ rad/s, donc :

   $$C = \frac{941}{151{,}8} \approx 6{,}20 \text{ N·m}$$

4. $P_c$ est proportionnelle à $v_f$. Le moteur de 1,1 kW autorise $P_c = 1{,}1 \times 0{,}85 = 0{,}935$ kW, d'où $v_f = 467{,}5$ mm/min.

::: demonstration

**Données.** $a_p = 3$ mm ; $a_e = 20$ mm ; $v_f = 400$ mm/min ; $k_c = 2$ J/mm³ ; $\eta = 0{,}85$ ; $N = 1\,450$ tr/min.

**Puissance de coupe.**

$$P_c = \frac{a_p \times a_e \times v_f \times k_c}{60\,000} = \frac{3 \times 20 \times 400 \times 2}{60\,000} = 0{,}8 \text{ kW}$$

**Puissance du moteur.** On remonte la transmission en divisant par son rendement :

$$P_m = \frac{P_c}{\eta} = \frac{0{,}8}{0{,}85} \approx 0{,}941 \text{ kW}$$

**Couple.**

:::: calcul Couple sur l'arbre du moteur
- [3] On isole le couple dans $P_m = C \times \omega$, en divisant par $\omega$, non nulle :

  $$C = \frac{P_m}{\omega}$$

- [4] On convertit la fréquence de rotation en rad/s :

  $$\omega = \frac{2 \pi \times 1\,450}{60} \approx 151{,}8 \text{ rad/s}$$

- [4] On exprime la puissance en watts : $P_m \approx 941$ W.
- [1] Application numérique :

  $$C = \frac{941}{151{,}8} \approx 6{,}20 \text{ N·m}$$

::::

**Vitesse d'avance maximale.**

:::: calcul Avance maximale avec le moteur choisi
- [3] La puissance de coupe permise est la puissance du moteur multipliée par le rendement de la transmission :

  $$P_{c,\max} = 1{,}1 \times 0{,}85 = 0{,}935 \text{ kW}$$

- [4] On isole $v_f$ dans la formule de coupe : on multiplie par 60 000, puis on divise par $a_p \times a_e \times k_c$.
- [2] La vitesse d'avance maximale s'écrit :

  $$v_{f,\max} = \frac{60\,000 \times P_{c,\max}}{a_p \times a_e \times k_c}$$

- [1] Application numérique :

  $$v_{f,\max} = \frac{60\,000 \times 0{,}935}{3 \times 20 \times 2} = \frac{56\,100}{120} = 467{,}5 \text{ mm/min}$$

::::

**Conclusion.** $P_c = 0{,}8$ kW ; le moteur fournit ≈ 0,941 kW, on choisit 1,1 kW ; $C \approx 6{,}20$ N·m ; l'avance peut monter à 467,5 mm/min.

:::

```python run
from math import pi
ap, ae = 3, 20      # profondeur de passe et engagement radial, en mm
vf = 400            # vitesse d'avance, en mm/min
kc = 2              # énergie spécifique de coupe, en J/mm³
eta = 0.85          # rendement de la transmission
N = 1450            # tr/min
P_moteur_choisi = 1.1   # kW
Pc = ap * ae * vf * kc / 60000
Pm = Pc / eta
C = Pm * 1000 / (2 * pi * N / 60)
vf_max = 60000 * P_moteur_choisi * eta / (ap * ae * kc)
print(f"Pc = {Pc:.3f} kW ; Pm = {Pm:.3f} kW ; C = {C:.2f} N·m")
print(f"avance maximale avec 1,1 kW : {vf_max:.1f} mm/min")
```

![Pc et Pc / 0,85 en fonction de la vitesse d'avance : 0,8 kW et ≈ 0,94 kW à 400 mm/min ; la limite de 1,1 kW est atteinte à 467,5 mm/min](img/bil-graphe-ex1.svg)

**Sur le graphe.**

- **Droite orange.** La puissance de coupe est proportionnelle à la vitesse d'avance.
- **Droite bleue.** La puissance du moteur est plus grande, du rapport $1 / 0{,}85$.
- **Interprétation.** La droite bleue croise la limite du moteur, 1,1 kW, à 467,5 mm/min : au-delà, il faudrait le moteur de 1,5 kW.

## Exercice 3 — Le cycle d'un axe de commande numérique

**Difficulté : 3/5**

Un axe de commande numérique pousse une table contre une force résistante constante de 400 N, parallèle au déplacement. Sa vitesse suit le cycle suivant :

- de 0 à 2 s, elle augmente régulièrement : $v(t) = 0{,}25 \, t$ ;
- de 2 s à 4 s, elle reste égale à 0,5 m/s ;
- de 4 s à 5 s, elle diminue régulièrement jusqu'à l'arrêt : $v(t) = 0{,}5 - 0{,}5 \, (t - 4)$.

1. Exprimer la puissance $P(t)$ que l'axe doit fournir contre la force résistante.
2. Calculer le travail fourni pendant chaque phase, puis sur le cycle.
3. Calculer la puissance maximale et la puissance moyenne. Laquelle sert à choisir le moteur ?

**Solution**

1. Contre la force résistante, l'axe exerce une force de même intensité, 400 N, dans le sens du déplacement : $P(t) = 400 \times v(t)$.

2. Le travail est l'intégrale de la puissance : 200 J pendant l'accélération, 400 J pendant le palier, 100 J pendant le freinage, soit **700 J** sur le cycle.

3. La puissance maximale vaut $400 \times 0{,}5 = 200$ W. La puissance moyenne vaut 700 J divisés par 5 s, soit 140 W. Le moteur se choisit sur la puissance maximale : avec 140 W, il ne tiendrait pas le palier.

::: demonstration

**Données.** $F = 400$ N, parallèle au déplacement ; $v(t)$ définie par morceaux sur $[0 \, ; 5]$.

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

**Puissances.** $P_{\max} = 400 \times 0{,}5 = 200$ W. La puissance moyenne est le travail divisé par la durée du cycle :

$$P_{\text{moy}} = \frac{700}{5} = 140 \text{ W}$$

**Conclusion.** L'axe fournit 700 J par cycle ; il faut un moteur capable de 200 W, la puissance moyenne de 140 W ne servant qu'au bilan d'énergie.

:::

```python run
F = 400   # force résistante, en N

def v(t):
    """Vitesse de l'axe, en m/s, sur le cycle de 5 s."""
    if t < 2:
        return 0.25 * t
    if t < 4:
        return 0.5
    return max(0.0, 0.5 - 0.5 * (t - 4))

n = 50000                 # nombre de rectangles pour l'intégrale
dt = 5 / n
W = sum(F * v((k + 0.5) * dt) * dt for k in range(n))
P_max = max(F * v(k * dt) for k in range(n))
print(f"W = {W:.1f} J ; P max = {P_max:.0f} W ; P moyenne = {W / 5:.0f} W")
```

![Cycle de l'axe : P(t) = 400 v(t) ; aires 200 J, 400 J et 100 J, total 700 J ; puissance maximale 200 W, puissance moyenne 140 W](img/bil-graphe-ex2.svg)

**Sur le graphe.**

- **Les trois aires colorées.** 200 J pendant l'accélération, 400 J pendant le palier, 100 J pendant le freinage.
- **La droite rouge en pointillés.** La puissance moyenne, 140 W, donne la même aire de 700 J sur 5 s.
- **Interprétation.** Le moteur doit tenir le palier à 200 W : la puissance moyenne sert à chiffrer l'énergie, pas à choisir le moteur.

## Exercice 4 — La puissance de coupe en tournage

**Difficulté : 3/5**

**Énoncé.** On chariote un arbre en acier de diamètre 60 mm. Profondeur de passe $a_p = 2$ mm, avance $f = 0{,}2$ mm par tour, vitesse de coupe $v_c = 180$ m/min. L'effort de coupe vaut $F_c = k_c \, a_p \, f$, avec $k_c = 2000$ N/mm² pour cet acier. La chaîne entre le moteur et la broche a un rendement de 0,80.

1. Calculer l'effort de coupe $F_c$.
2. Calculer la puissance de coupe $P_c = F_c \, v_c$, puis la retrouver avec le débit de copeaux.
3. Calculer la puissance que le moteur doit fournir.
4. Calculer la fréquence de rotation de la broche et le couple sur la pièce.

**Solution**

1. **Effort.** $F_c = 2000 \times 2 \times 0{,}2 = 800$ N.
2. **Puissance.** $v_c = 180 / 60 = 3$ m/s, donc $P_c = 800 \times 3 = 2400$ W. Débit : $2 \times 0{,}2 \times 3000 = 1200$ mm³/s, et $1200 \times 2 = 2400$ W.
3. **Moteur.** $P_m = 2400 / 0{,}80 = 3000$ W.
4. **Broche.** $N = 180 / (\pi \times 0{,}06) \approx 955$ tr/min ; $C = 800 \times 0{,}03 = 24$ N·m.

::: demonstration

**Données.** $D = 60$ mm ; $a_p = 2$ mm ; $f = 0{,}2$ mm/tr ; $v_c = 180$ m/min ; $k_c = 2000$ N/mm², soit 2 J/mm³ ; $\eta = 0{,}80$.

**On cherche.** L'effort et la puissance de coupe, la puissance du moteur, la fréquence de rotation et le couple de la broche.

**Raisonnement.** Démonstration directe : la puissance d'une force dont le point d'application avance dans sa direction est le produit de la force par la vitesse ; on la contrôle par le débit de copeaux, comme en fraisage.

**Étape 1, effort de coupe.** La section du copeau vaut $a_p \times f = 0{,}4$ mm² :

$$F_c = k_c \, a_p \, f = 2000 \times 0{,}4 = 800 \text{ N}$$

**Étape 2, puissance de coupe.** La matière défile devant l'outil à $v_c = 3$ m/s :

$$P_c = F_c \, v_c = 800 \times 3 = 2400 \text{ W}$$

Contrôle : la section de 0,4 mm² défile à 3000 mm/s, soit un débit $Q = 1200$ mm³/s ; à 2 J/mm³, la coupe dépense $1200 \times 2 = 2400$ J chaque seconde.

**Étape 3, moteur.**

$$P_m = \frac{P_c}{\eta} = \frac{2400}{0{,}80} = 3000 \text{ W}$$

**Étape 4, broche.** Un point de la surface parcourt $\pi D$ à chaque tour :

$$N = \frac{v_c}{\pi D} = \frac{180}{\pi \times 0{,}06} \approx 954{,}9 \text{ tr/min}$$

Le couple vaut $C = F_c \times D / 2 = 800 \times 0{,}03 = 24$ N·m. Contrôle : $\omega = 2 \pi N / 60 = v_c / R = 100$ rad/s, et $C \, \omega = 24 \times 100 = 2400$ W.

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
print(f"effort de coupe : {fr(force, 0)} N ; puissance de coupe : {fr(cutting_power, 0)} W")
print(f"débit : {fr(flow, 0)} mm³/s ; contrôle : {fr(flow * energy_per_mm3, 0)} W")
print(f"puissance du moteur : {fr(cutting_power / EFFICIENCY, 0)} W")
radius = DIAMETER_MM / 2000
rotation = CUTTING_SPEED_M_PER_MIN / (pi * DIAMETER_MM / 1000)
torque = force * radius
print(f"fréquence de rotation : {fr(rotation)} tr/min ; couple : {fr(torque, 0)} N·m")
print(f"contrôle : C × ω = {fr(torque * speed / radius, 0)} W")
```

![Exercice 4 : section d'un arbre de diamètre 60 mm qui tourne à ≈ 955 tr/min ; l'outil exerce sur la pièce l'effort de coupe Fc = 800 N, tangent, opposé au défilement de la surface à vc = 3 m/s ; couple sur la pièce 24 N·m ; puissance de coupe 2400 W](img/bil-tournage.svg)

**Sur le schéma.**

- **La flèche orange.** L'effort de l'outil sur la pièce est tangent, à 30 mm de l'axe : il crée un couple résistant de 24 N·m, que la broche doit vaincre.
- **La flèche bleue.** La surface défile à 3 m/s devant l'outil.
- **Interprétation.** La puissance se calcule indifféremment côté translation, $800 \times 3$, ou côté rotation, $24 \times 100$ : c'est la même énergie par seconde.

## Exercice 5 — La presse et son volant d'inertie

**Difficulté : 4/5**

**Énoncé.** Pendant la descente d'une presse, de $t = 0$ à $t = 3$ s, la puissance absorbée par l'emboutissage vaut $P(t) = 4 \, t \, (3 - t)$, en kilowatts. La presse frappe une pièce toutes les 10 s et ne travaille pas entre deux frappes.

1. Calculer le travail fourni à la pièce pendant une frappe.
2. Calculer la puissance maximale et l'instant où elle est atteinte.
3. Calculer la puissance moyenne sur la frappe, puis sur le cycle de 10 s.
4. Un volant d'inertie permet au moteur de fournir la puissance moyenne du cycle en continu. Quelle énergie le volant doit-il rendre pendant la frappe ?

**Solution**

1. **Travail.** $W = \int_0^3 (12 \, t - 4 \, t^2) \, \mathrm{d}t = 54 - 36 = 18$ kJ.
2. **Maximum.** $P'(t) = 12 - 8 \, t$ s'annule en $t = 1{,}5$ s ; $P(1{,}5) = 9$ kW.
3. **Moyennes.** Sur la frappe, $18 / 3 = 6$ kW ; sur le cycle, $18 / 10 = 1{,}8$ kW.
4. **Volant.** Pendant les 3 s, le moteur fournit $1{,}8 \times 3 = 5{,}4$ kJ ; le volant rend $18 - 5{,}4 = 12{,}6$ kJ, qu'il récupère pendant les 7 s de repos.

::: demonstration

**Données.** $P(t) = 4 \, t \, (3 - t)$ kW pour $0 \leq t \leq 3$ s ; $P = 0$ de 3 s à 10 s ; période $T = 10$ s.

**On cherche.** Le travail d'une frappe, la puissance maximale, les puissances moyennes et l'énergie rendue par le volant.

**Raisonnement.** Démonstration directe : le travail est l'intégrale de la puissance ; le maximum s'obtient par la dérivée ; la puissance moyenne est le travail divisé par la durée.

**Étape 1, travail.** On développe $P(t) = 12 \, t - 4 \, t^2$, dont une primitive est $6 \, t^2 - 4 \, t^3 / 3$ :

$$W = \int_0^3 (12 \, t - 4 \, t^2) \, \mathrm{d}t = \left[ 6 \, t^2 - \frac{4}{3} \, t^3 \right]_0^3 = 54 - 36 = 18 \text{ kJ}$$

Les kilowatts multipliés par des secondes donnent des kilojoules.

**Étape 2, maximum.** $P'(t) = 12 - 8 \, t$ est positive avant 1,5 s et négative après : $P$ est maximale en $t = 1{,}5$ s, où $P(1{,}5) = 4 \times 1{,}5 \times 1{,}5 = 9$ kW.

**Étape 3, moyennes.**

$$\bar{P}_{\text{frappe}} = \frac{18}{3} = 6 \text{ kW} \qquad \bar{P}_{\text{cycle}} = \frac{18}{10} = 1{,}8 \text{ kW}$$

**Étape 4, volant.** Le moteur fournit 1,8 kW en continu, soit 5,4 kJ pendant la frappe. Le volant fournit le reste, puis le moteur le recharge pendant le repos :

$$W_{\text{volant}} = 18 - 1{,}8 \times 3 = 12{,}6 \text{ kJ} \qquad 1{,}8 \times 7 = 12{,}6 \text{ kJ}$$

**Conclusion.** Grâce au volant, un moteur d'environ 1,8 kW suffit, au lieu d'un moteur de 9 kW qui suivrait la pointe.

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
print(f"moyenne sur la frappe : {fr(work / STROKE_S)} kW ; sur le cycle : {fr(cycle_mean)} kW")
flywheel = work - cycle_mean * STROKE_S
recharge = cycle_mean * (CYCLE_S - STROKE_S)
print(f"énergie rendue par le volant : {fr(flywheel, 1)} kJ ; rechargée au repos : {fr(recharge, 1)} kJ")
```

![Exercice 5 : puissance d'une presse P(t) = 4t(3 − t) kW, de 0 à 3 s, nulle ensuite jusqu'à 10 s ; aire sous la courbe 18 kJ ; maximum 9 kW à 1,5 s ; moyenne 6 kW sur la frappe et 1,8 kW sur le cycle de 10 s](img/bil-presse.svg)

**Sur le graphe.**

- **L'aire bleue.** Elle vaut 18 kJ, le travail d'une frappe.
- **Les deux droites.** 6 kW est la moyenne sur la frappe ; 1,8 kW est la moyenne sur le cycle, puissance que le moteur fournit en continu.
- **Interprétation.** Pendant la frappe, la pièce reçoit 18 kJ et le moteur n'en fournit que 5,4 : le volant rend les 12,6 kJ manquants, puis le moteur le recharge pendant les 7 s de repos.

## Exercice 6 — Le bilan annuel d'une fraiseuse

**Difficulté : 4/5**

La fraiseuse de l'exemple travaillé usine des embases. Par pièce, la coupe dure 2,0 min et appelle 964,6 W au réseau ; la manutention dure ensuite 0,5 min et appelle 150 W. La machine produit 8 h par jour, 220 jours par an. Le kilowattheure coûte 0,25 €.

![Cycle d'une pièce : ≈ 964,6 W pendant 2,0 min de coupe, 150 W pendant 0,5 min de manutention ; 42 240 pièces par an](img/bil-montage.svg)

1. Combien de pièces la machine produit-elle par an ?
2. Calculer l'énergie appelée par pièce, puis par an, et son coût annuel.
3. Quelle énergie annuelle les pertes de la chaîne coûtent-elles pendant la coupe ?
4. On remplace le moteur par un modèle de rendement 0,93 au lieu de 0,90. Calculer l'économie annuelle, puis pour un parc de 30 machines.

**Solution**

1. Un cycle dure 2,5 min, soit 24 pièces par heure : $24 \times 8 \times 220 = 42\,240$ pièces par an.

2. Par pièce, on additionne les deux phases, durées en heures :

   $$0{,}9646 \times \frac{2{,}0}{60} + 0{,}15 \times \frac{0{,}5}{60} \approx 0{,}03340 \text{ kWh}$$

   Par an : environ **1 411 kWh**, soit environ **352,74 €**.

3. Pendant la coupe, les pertes valent $0{,}9646 - 0{,}8 = 0{,}1646$ kW. Sur un an : environ 231,8 kWh, soit ≈ 57,94 €.

4. Avec le nouveau moteur, la machine appelle ≈ 933,5 W pendant la coupe : on économise ≈ 43,8 kWh, soit environ 10,95 € par machine et par an, et environ 328,59 € pour 30 machines.

::: demonstration

**Données.** Coupe : $P_1 = 0{,}9646$ kW pendant 2,0 min ; manutention : $P_2 = 0{,}15$ kW pendant 0,5 min ; 8 h par jour, 220 jours par an ; 0,25 €/kWh.

**Production annuelle.** Un cycle dure $2{,}0 + 0{,}5 = 2{,}5$ min, donc la machine produit 24 pièces par heure :

$$n = 24 \times 8 \times 220 = 42\,240 \text{ pièces}$$

**Énergie par pièce.** On somme les deux phases à puissance constante, les durées converties en heures :

$$E_{\text{pièce}} = P_1 \times \frac{2{,}0}{60} + P_2 \times \frac{0{,}5}{60} \approx 0{,}03215 + 0{,}00125 = 0{,}03340 \text{ kWh}$$

**Énergie et coût annuels.**

$$E_{\text{an}} = 0{,}03340 \times 42\,240 \approx 1\,411 \text{ kWh}$$

Le coût se calcule avec l'énergie non arrondie, $E_{\text{an}} = E_{\text{pièce}} \times n \approx 1\,410{,}96$ kWh :

$$1\,410{,}96 \times 0{,}25 \approx 352{,}74 \text{ €}$$

**Pertes de la chaîne pendant la coupe.**

$$E_{\text{pertes}} = (0{,}9646 - 0{,}8) \times \frac{2{,}0}{60} \times 42\,240 \approx 231{,}8 \text{ kWh}$$

**Économie avec un meilleur moteur.**

:::: calcul Économie annuelle du moteur de rendement 0,93
- [3] On recalcule le rendement de la chaîne avec le nouveau moteur :

  $$\eta' = 0{,}97 \times 0{,}93 \times 0{,}95 \approx 0{,}8570$$

- [4] La coupe demande toujours 0,8 kW ; on remonte la chaîne :

  $$P_1' = \frac{0{,}8}{0{,}8570} \approx 0{,}9335 \text{ kW}$$

- [4] Le gain de puissance pendant la coupe vaut $0{,}9646 - 0{,}9335 \approx 0{,}0311$ kW.
- [2] L'énergie économisée sur un an est ce gain multiplié par la durée de coupe annuelle :

  $$\Delta E = 0{,}0311 \times \frac{2{,}0}{60} \times 42\,240 \approx 43{,}8 \text{ kWh}$$

- [1] L'économie annuelle vaut :

  $$43{,}8 \times 0{,}25 \approx 10{,}95 \text{ € par machine}$$

::::

**Parc de 30 machines.** On multiplie l'énergie économisée par 30 avant d'appliquer le prix, en gardant toutes les décimales des puissances, comme le bloc Python : $\Delta E \approx 43{,}812$ kWh, et $30 \times 43{,}812 \times 0{,}25 \approx 328{,}59$ € par an.

**Conclusion.** La fraiseuse appelle environ 1 411 kWh par an, soit ≈ 352,74 € ; un moteur de rendement 0,93 économise environ 10,95 € par an et par machine.

:::

```python run
P_coupe_utile = 0.8                  # kW à l'outil
eta_var, eta_trans = 0.97, 0.95      # variateur et transmission
eta_moteur, eta_moteur_neuf = 0.90, 0.93
t_coupe, t_manut = 2.0, 0.5          # minutes par pièce
P_manut = 0.15                       # kW pendant la manutention
pieces = 60 / (t_coupe + t_manut) * 8 * 220
prix = 0.25                          # €/kWh

def energie_annuelle(eta_m):
    P_reseau = P_coupe_utile / (eta_var * eta_m * eta_trans)
    E_piece = P_reseau * t_coupe / 60 + P_manut * t_manut / 60
    return P_reseau, E_piece * pieces

P1, E = energie_annuelle(eta_moteur)
P1_neuf, E_neuf = energie_annuelle(eta_moteur_neuf)
pertes = (P1 - P_coupe_utile) * t_coupe / 60 * pieces
print(f"{pieces:.0f} pièces ; P réseau = {P1:.4f} kW ; E = {E:.1f} kWh ; coût = {E * prix:.2f} €")
print(f"pertes de la chaîne en coupe : {pertes:.1f} kWh, soit {pertes * prix:.2f} €")
print(f"moteur 0,93 : économie {E - E_neuf:.1f} kWh, {(E - E_neuf) * prix:.2f} € ; 30 machines : {30 * (E - E_neuf) * prix:.2f} €")
```

![Énergie annuelle : ≈ 1 411 kWh, dont 1 126,4 kWh de coupe, ≈ 231,8 kWh de pertes et 52,8 kWh de manutention ; un moteur de rendement 0,93 économise ≈ 43,8 kWh](img/bil-graphe-ex3.svg)

**Sur le schéma.**

- **La partie bleue.** 1 126,4 kWh vont réellement à la coupe : c'est l'énergie utile.
- **La partie rouge.** ≈ 231,8 kWh partent en chaleur dans la chaîne pendant la coupe.
- **Interprétation.** Un gain de 3 points de rendement paraît modeste sur une machine ; sur un parc, il se compte en centaines d'euros par an, et il s'ajoute à chaque année de service du moteur.

## Exercice 7 — Le moteur d'un convoyeur à cycle variable (exercice pivot : choisir sans surdimensionner)

**Difficulté : 5/5**

**Énoncé.** Le moteur d'un convoyeur d'atelier répète un cycle de 20 s : démarrage chargé à 6 kW pendant 2 s, transport à 2,5 kW pendant 10 s, freinage à 0,5 kW pendant 2 s, puis arrêt pendant 6 s. Le catalogue propose des moteurs de 2,2 kW et de 3 kW. Le constructeur donne deux règles : le moteur ne chauffe pas trop si la **puissance équivalente** $P_{\text{éq}} = \sqrt{\sum P_k^2 \, \Delta t_k / T}$ ne dépasse pas sa puissance nominale ; il supporte en pointe 2 fois sa puissance nominale.

![Exercice 7 : cycle de 20 s du moteur d'un convoyeur ; 6 kW pendant 2 s, 2,5 kW pendant 10 s, 0,5 kW pendant 2 s, 0 pendant 6 s](img/bil-convoyeur.svg)

**Rappel.** [La valeur moyenne d'une fonction](../../mathematiques/fil-1-linearite/calcul-integral.md) sur un intervalle de longueur $T$ est son intégrale divisée par $T$ ; pour une fonction en escalier, l'intégrale est une somme de rectangles.

**Rappel.** [Une moyenne pondérée](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) se calcule en multipliant chaque valeur par son effectif, ici sa durée, puis en divisant par l'effectif total.

1. Calculer l'énergie d'un cycle et la puissance moyenne.
2. Calculer la puissance équivalente.
3. Le moteur de 2,2 kW convient-il ? Et celui de 3 kW ?
4. Expliquer pourquoi la puissance moyenne seule aurait conduit à un mauvais choix.

**Solution**

1. **Énergie.** $6 \times 2 + 2{,}5 \times 10 + 0{,}5 \times 2 + 0 \times 6 = 38$ kJ ; $\bar{P} = 38 / 20 = 1{,}9$ kW.
2. **Puissance équivalente.** $\sum P_k^2 \, \Delta t_k = 72 + 62{,}5 + 0{,}5 = 135$ ; $P_{\text{éq}} = \sqrt{135 / 20} \approx 2{,}598$ kW.
3. **Choix.** Le moteur de 2,2 kW chaufferait, car 2,598 > 2,2, et sa pointe de 4,4 kW est sous les 6 kW du démarrage. Le moteur de 3 kW convient : 2,598 ≤ 3 et une pointe de 6 kW.
4. **Piège.** La moyenne, 1,9 kW, passe sous 2,2 kW : elle oublie que l'échauffement croît comme le carré de la puissance et que le démarrage demande 6 kW.

**Décision : retenir le moteur de 3 kW ; celui de 2,2 kW, choisi sur la puissance moyenne, chaufferait et calerait au démarrage.**

::: demonstration

**Données.** Phases $(P_k ; \Delta t_k)$ : (6 kW ; 2 s), (2,5 kW ; 10 s), (0,5 kW ; 2 s), (0 ; 6 s) ; $T = 20$ s ; moteurs de 2,2 kW et 3 kW, pointe admise 2 fois la puissance nominale.

**On cherche.** L'énergie du cycle, les puissances moyenne et équivalente, puis le moteur qui respecte les deux règles.

**Raisonnement.** Démonstration directe : l'énergie est l'aire sous la courbe en escalier ; la puissance moyenne est une moyenne pondérée par les durées ; la puissance équivalente applique la même moyenne aux carrés, puis prend la racine.

**Étape 1, énergie et moyenne.** Chaque phase est un rectangle d'aire $P_k \, \Delta t_k$ :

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
print(f"cycle : {period} s ; énergie : {fr(energy, 1)} kJ ; moyenne : {fr(mean_power, 2)} kW")
print(f"somme des carrés : {fr(squares, 1)} ; puissance équivalente : {fr(equivalent)} kW")
for rated in CANDIDATES_KW:
    thermal_ok = equivalent <= rated
    peak_ok = peak <= PEAK_FACTOR * rated
    verdict = "convient" if thermal_ok and peak_ok else "ne convient pas"
    print(f"moteur {fr(rated, 1)} kW : échauffement {'oui' if thermal_ok else 'non'}, "
          f"pointe {fr(PEAK_FACTOR * rated, 1)} kW {'oui' if peak_ok else 'non'} → {verdict}")
```

![Exercice 7 : cycle du convoyeur comparé aux deux moteurs ; puissance moyenne 1,9 kW, puissance équivalente ≈ 2,598 kW ; moteur de 2,2 kW (pointe 4,4 kW) insuffisant ; moteur de 3 kW (pointe 6 kW) suffisant](img/bil-convoyeur-graphe.svg)

**Sur le graphe.**

- **Les deux droites vertes.** La moyenne, 1,9 kW, passe sous 2,2 kW ; la puissance équivalente, ≈ 2,598 kW, passe au-dessus.
- **Les deux pointillés rouges.** La pointe admise par le moteur de 2,2 kW, 4,4 kW, reste sous le démarrage à 6 kW ; celle du moteur de 3 kW l'atteint.
- **Interprétation.** Un moteur se choisit sur sa pointe et sur sa puissance équivalente, jamais sur sa seule puissance moyenne.

# Ce qu'il faut retenir

- On dimensionne en partant du besoin de l'outil et en divisant par chaque rendement ; on audite en multipliant depuis le réseau.
  - $\boldsymbol{P_{\text{amont}} = \dfrac{P_{\text{aval}}}{\eta}}$
- La puissance de coupe en fraisage est le point de départ du dimensionnement.
  - $\boldsymbol{P_c = \dfrac{a_p \times a_e \times v_f \times k_c}{60\,000}}$
- Sur un cycle variable, le travail est l'aire sous la courbe de puissance.
  - $\boldsymbol{W = \displaystyle\int_{t_1}^{t_2} P(t) \, \mathrm{d}t}$
  - $\boldsymbol{E = \sum_k P_k \times \Delta t_k}$
- Le moteur se choisit sur la puissance mécanique maximale, en prenant la taille normalisée immédiatement supérieure.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une puissance de coupe | $P_c = a_p \, a_e \, v_f \, k_c / 60\,000$ | Exercice 2 |
| Puissance de coupe en tournage | $P_c = F_c \, v_c$, avec $F_c = k_c \, a_p \, f$ | Exercice 4 |
| Remonter la chaîne | diviser par chaque $\eta$ | Exemple travaillé, exercice 1 |
| Choisir un moteur | taille normalisée juste au-dessus de $P_m$ | Exemple travaillé, exercice 1 |
| Couple sur l'arbre moteur | $C = P_m / \omega$ | Exercices 2 et 4 |
| Travail sur un cycle variable | $W = \int P(t) \, \mathrm{d}t$ | Exercices 3 et 5 |
| Puissance maximale ou moyenne | max pour le moteur, moyenne pour l'énergie | Exercices 3 et 5 |
| Moteur d'un cycle variable | $P_{\text{éq}} = \sqrt{\sum P_k^2 \, \Delta t_k / T}$ et pointe admise | Exercice 7 |
| Énergie et coût annuels | $E = \sum P_k \, \Delta t_k$, en kWh | Exercice 6 |

# Ressources et liens

- [Vidéos : puissance de coupe en fraisage (YouTube)](https://www.youtube.com/results?search_query=puissance+de+coupe+fraisage+calcul)
- [Vidéos : bilan de puissance d'une chaîne de transmission (YouTube)](https://www.youtube.com/results?search_query=bilan+de+puissance+cha%C3%AEne+de+transmission+rendement)
- [Vidéos : choisir un moteur électrique pour une machine (YouTube)](https://www.youtube.com/results?search_query=dimensionnement+moteur+%C3%A9lectrique+machine)
- [Vidéos : travail d'une force variable et intégrale (YouTube)](https://www.youtube.com/results?search_query=travail+force+variable+int%C3%A9grale+puissance)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
