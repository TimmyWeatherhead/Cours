---
id: Timmy-PHY-ENE-PREN-001
titre: Puissance, couple et rendement d'une chaîne
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, puissance, watt, couple, vitesse angulaire, rendement, kilowattheure]
metiers: [Conception mécanique et calcul, Électricité, Maintenance]
ordre: 4
resume: Deux treuils montent la même charge, mais l'un va 2 fois plus vite : il est 2 fois plus puissant. La puissance, en watts, est l'énergie transférée chaque seconde. Sur un arbre qui tourne, c'est le couple multiplié par la vitesse angulaire. Le rendement dit quelle part ressort utile, et les rendements d'une chaîne se multiplient. On en déduit le couple d'un moteur, ses pertes et leur coût en kilowattheures.
---

> **Fil rouge 3 (énergie & puissance)** · **Vient de** : [énergie cinétique et énergie mécanique](energie-cinetique-potentielle.md) (1ère), [travail d'une force](travail-energie.md) (1ère) · outil mathématique : [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) · **Sert à** : [poulies, palans et courroies](poulies-palans-courroies.md) (BUT), [bilans de puissance et choix d'un moteur](energetique-bilans-puissance.md) (BUT)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · « L'énergie et ses enjeux » : puissance instantanée, puissance absorbée et puissance utile, rendement ; mouvement de rotation : moment d'un couple, relation entre vitesse linéaire et vitesse angulaire

**À la fin de ce cours, vous saurez :**

- calculer une puissance avec un travail ou avec une vitesse (exercices 1, 2 et 5) ;
- convertir des tours par minute et calculer un couple (exercices 3, 5 et 6) ;
- calculer le rendement d'une chaîne et ses pertes (exercices 4 à 6) ;
- calculer une énergie en kilowattheures et son coût (exercices 4, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

La plaque d'un moteur d'atelier indique, entre autres, une puissance et une fréquence de rotation, souvent aussi un rendement. Ce cours apprend à s'en servir.

**Place dans les programmes.** En voie générale, la puissance et le rendement d'un convertisseur sont étudiés en physique-chimie de Première, sur des circuits électriques. Le couple et la vitesse angulaire n'y figurent pas. On les trouve en sciences de l'ingénieur et en Terminale STI2D (sciences et technologies de l'industrie et du développement durable).

## La puissance, un débit d'énergie

<!-- zone-niveau puissance-debit : Seconde → Terminale -->
::: niveau Seconde
Une lampe ou un radiateur affiche sa puissance en watts. On calcule ici la puissance de machines.

Deux treuils montent la même charge de 250 kg à 2 m de haut. Ils lui transfèrent la même énergie : $250 \times 9{,}81 \times 2 = 4\,905$ J. Vous justifierez ce calcul en Première, avec l'énergie potentielle de pesanteur. Le treuil A met 10 s et le treuil B 5 s : B est **plus puissant**.

La **puissance** est l'énergie transférée chaque seconde. On divise l'énergie par la durée :

- treuil A : $4\,905 \div 10 = 490{,}5$ **watts** (W) ;
- treuil B : $4\,905 \div 5 = 981$ W.

Un watt, c'est un joule transféré chaque seconde. Énergie et puissance sont différentes, comme une distance et une vitesse : l'énergie se compte en joules, la puissance en joules par seconde.

Sur le graphique ci-dessous, chaque droite montre l'énergie transférée au cours du temps. Plus la droite est pentue, plus le treuil est puissant.
:::

::: niveau Première
Vous connaissez la puissance dans les circuits électriques. Elle s'applique aussi aux machines.

Deux treuils montent la même charge de 250 kg à 2 m de haut, à vitesse constante. La force du câble compense le poids, $250 \times 9{,}81 = 2\,452{,}5$ N. Son travail vaut $W = 2\,452{,}5 \times 2 = 4\,905$ J : c'est le gain d'énergie potentielle de pesanteur de la charge.

Le treuil A met 10 s et le treuil B 5 s : B est **plus puissant**. La **puissance moyenne** est l'énergie transférée divisée par la durée du transfert :

$$P = \frac{W}{\Delta t}$$

Elle s'exprime en **watts** (W) : 1 W vaut 1 J par seconde. On trouve $4\,905 \div 10 = 490{,}5$ W pour A et $4\,905 \div 5 = 981$ W pour B.

Sur le graphique de l'énergie en fonction du temps, la puissance est la pente de la courbe. Quand $\Delta t$ devient très petit, le quotient $\Delta W / \Delta t$ se rapproche d'un **nombre dérivé**, vu en mathématiques. La **puissance instantanée** est donc la dérivée de l'énergie, comme la vitesse est la dérivée de la position.
:::

::: niveau Terminale
Deux treuils montent la même charge de 250 kg à 2 m de haut. Ils lui transfèrent la même énergie, 4 905 J. Pourtant, le treuil A met 10 s et le treuil B 5 s : B est **plus puissant**.

La **puissance** mesure le rythme auquel l'énergie est transférée. Elle s'exprime en **watts** (W) : 1 W correspond à 1 J transféré chaque seconde. Énergie et puissance sont différentes, comme une distance et une vitesse.

Le quotient $W / \Delta t$ est la **puissance moyenne** sur la durée $\Delta t$. La **puissance instantanée** est la **dérivée** de l'énergie par rapport au temps, comme la vitesse est la dérivée de la position. Quand la puissance est constante, comme pour les deux treuils, les deux sont égales.
:::

![Deux treuils transfèrent 4 905 J : A en 10 s (490,5 W), B en 5 s (981 W) ; la pente de chaque droite est la puissance](img/pui-rythme.svg)

::: facile
La **puissance** dit à quelle vitesse l'énergie passe.
Elle se mesure en **watts**, avec le symbole W.
1 watt, c'est 1 joule chaque seconde.
Un moteur plus puissant fait le même travail plus vite.
:::

## La puissance d'une rotation

<!-- zone-niveau couple-vitesse-angulaire : Seconde → Terminale -->
::: niveau Seconde
À l'atelier, beaucoup de machines transmettent leur puissance par des arbres, des barres qui tournent. Pour faire tourner un tambour de rayon $r$, on exerce une force $F$ sur son bord, tangente au cercle.

L'effet dépend de la force et de la distance à l'axe : avec une clé plus longue, la même force desserre plus facilement un écrou. On le mesure par le produit $C = F \times r$, appelé **couple**, en newtons-mètres (N·m).

Par exemple, un moteur de convoyeur exerce un couple d'environ 23,7 N·m. C'est l'effet d'une force d'environ 237 N appliquée à 0,1 m de l'axe.

Pour dire à quelle vitesse l'arbre tourne, on utilise la **vitesse angulaire** $\omega$ (lettre grecque « oméga »). C'est l'angle dont l'arbre tourne chaque seconde. Cet angle se mesure en radians, une unité vue en Première ; $\omega$ est donc en radians par seconde (rad/s).
:::

::: niveau Première
À l'atelier, beaucoup de machines transmettent leur puissance par des arbres qui tournent : broches, réducteurs, tambours. Une force $F$, tangente à un tambour, le fait d'autant mieux tourner que sa distance $r$ à l'axe est grande.

On mesure cet effet par le **couple** $C = F \times r$, en newtons-mètres (N·m). Par exemple, un moteur de convoyeur exerce un couple d'environ 23,7 N·m, comme une force d'environ 237 N appliquée à 0,1 m de l'axe.

La vitesse de rotation se mesure par la **vitesse angulaire** $\omega$ : l'angle, en radians, dont l'arbre tourne chaque seconde. Elle s'exprime en radians par seconde (rad/s). Le radian est vu en mathématiques en Première, avec le cercle trigonométrique.
:::

::: niveau Terminale
À l'atelier, beaucoup de machines transmettent leur puissance par des arbres qui tournent : broches, réducteurs, tambours. Une force $F$, tangente à un tambour de rayon $r$, a pour effet de le faire tourner. On mesure cet effet par son moment par rapport à l'axe, $F \times r$, en newtons-mètres (N·m).

Pour un arbre, on parle de **couple**, noté $C$. La vitesse de rotation se mesure par la **vitesse angulaire** $\omega$ (lettre grecque « oméga »), en radians par seconde (rad/s). Un point situé à la distance $r$ de l'axe avance à la vitesse $v = r \times \omega$.
:::

![Tambour de rayon r : la force F tangente exerce le couple C = F × r ; P = C × ω, avec ω = 2 π N / 60](img/pui-couple.svg)

<!-- zone-niveau conversion-tours-radians : Seconde → Terminale -->
::: niveau Seconde
Les catalogues donnent la **fréquence de rotation** $N$, en tours par minute (tr/min). Le moteur du convoyeur tourne à 1 450 tr/min, soit $1\,450 \div 60 \approx 24{,}17$ tours chaque seconde.

Pendant un tour, un point situé à 0,1 m de l'axe parcourt le périmètre du cercle, $2 \pi \times 0{,}1 \approx 0{,}628$ m. Il avance donc à $24{,}17 \times 0{,}628 \approx 15{,}18$ m/s.

Un tour complet vaut $2\pi \approx 6{,}28$ radians. Les 1 450 tr/min deviennent $2\pi \times 1\,450 \div 60 \approx 151{,}8$ rad/s. On fait cette conversion avant tout calcul, comme on convertit des km/h en m/s.
:::

::: niveau Première
Les catalogues donnent la **fréquence de rotation** $N$, en tours par minute (tr/min). Un tour vaut $2\pi$ radians et une minute vaut 60 secondes. On multiplie donc $N$ par $2\pi$, puis on divise par 60. À 1 450 tr/min, on trouve $\omega \approx 151{,}8$ rad/s.

Quand l'arbre tourne d'un angle $\theta$ en radians, un point situé à la distance $r$ de l'axe parcourt l'arc $r \times \theta$. Sa vitesse vaut donc $v = r \times \omega$, soit environ 15,18 m/s à 0,1 m de l'axe.

La force tangente pousse dans le sens du mouvement de ce point. Sa puissance vaut $P = F \times v = F \times r \times \omega = C \times \omega$. Pour ce moteur, $23{,}7 \times 151{,}8 \approx 3\,600$ W.
:::

::: niveau Terminale
Les catalogues donnent la **fréquence de rotation** $N$, en tours par minute (tr/min). Un tour vaut $2\pi$ radians et une minute vaut 60 secondes : on convertit avant tout calcul. À 1 450 tr/min, l'arbre tourne à environ 151,8 rad/s.
:::

::: facile
Un moteur fait tourner un arbre.
Le **couple** mesure l'effort qui fait tourner l'arbre.
La vitesse de rotation se compte en tours par minute.
Pour calculer, on la change en radians par seconde.
:::

## Rendement et chaîne de puissance

<!-- zone-niveau rendement-chaine : Seconde → Terminale -->
::: niveau Seconde
Aucune machine ne restitue toute la puissance qu'elle reçoit. Le moteur du convoyeur reçoit 4 000 W du réseau électrique et fournit 3 600 W à son arbre. Les 400 W restants sont des pertes, surtout de la chaleur.

La part utile vaut $3\,600 \div 4\,000 = 0{,}90$, soit 90 %. C'est le **rendement** du moteur, noté $\eta$ (lettre grecque « êta »). Il est toujours inférieur à 1, c'est-à-dire à 100 %.

Dans une chaîne, chaque bloc reçoit ce que fournit le bloc précédent. Un réducteur, un boîtier d'engrenages qui ralentit la rotation, reçoit les 3 600 W et en restitue 95 % : $3\,600 \times 0{,}95 = 3\,420$ W arrivent au tapis.

Au total, $3\,420 \div 4\,000 = 0{,}855$, et $0{,}90 \times 0{,}95 = 0{,}855$ aussi. Prendre 95 % de 90 %, c'est **multiplier** les deux rendements, et non les additionner.
:::

::: niveau Première
Le **rendement** $\eta$ (lettre grecque « êta ») d'un convertisseur est la puissance utile qu'il fournit divisée par la puissance qu'il absorbe. Le moteur du convoyeur absorbe 4 000 W électriques et fournit 3 600 W mécaniques : $\eta_1 = 0{,}90$. Les 400 W restants sont dissipés en chaleur, par effet Joule et par frottement.

Dans une chaîne de puissance, chaque bloc reçoit la puissance utile du bloc précédent. Le réducteur, un boîtier d'engrenages de rendement $\eta_2 = 0{,}95$, reçoit 3 600 W et en fournit 3 420 W. Le rendement total s'écrit :

$$\eta_{\text{total}} = \frac{3\,420}{4\,000} = \frac{3\,420}{3\,600} \times \frac{3\,600}{4\,000} = \eta_2 \times \eta_1 = 0{,}855$$

Les rendements se **multiplient**.
:::

::: niveau Terminale
Aucune machine ne restitue toute la puissance qu'elle reçoit. Le **rendement** $\eta$ (lettre grecque « êta ») est la part de la puissance absorbée qui ressort en puissance utile. Il est toujours inférieur à 1 : le reste part en pertes, surtout en chaleur.

Dans une chaîne de puissance, chaque bloc reçoit la puissance utile du bloc précédent. Par exemple, un moteur entraîne un **réducteur**, un boîtier d'engrenages qui ralentit la rotation. Les rendements se **multiplient**, comme les rapports d'un train d'engrenages.
:::

![Chaîne réseau, moteur (η1), réducteur (η2), tapis : η total = η1 × η2](img/pui-chaine.svg)

Le schéma suivant rassemble les trois façons d'utiliser la puissance.

```mermaid
flowchart TB
    W["Énergie transférée<br/>W, en J"] -->|"divisée par Δt"| P["Puissance<br/>P, en W"]
    P --> T["Translation :<br/>P = F × v"]
    P --> R["Rotation :<br/>P = C × ω"]
    P --> E["Rendement :<br/>η = P utile / P absorbée"]
```

> **À retenir** : la puissance est un débit d'énergie, en watts. En rotation, elle vaut couple fois vitesse angulaire, en rad/s. Les rendements d'une chaîne se multiplient, et le total est toujours inférieur à 1.

::: facile
Une machine perd toujours un peu de puissance.
Le **rendement** dit quelle part ressort utile.
Il est toujours plus petit que 1.
Dans une chaîne de machines, les pertes s'accumulent.
:::

# Les formules

## Puissance moyenne

La puissance moyenne d'un transfert d'énergie $W$ réalisé pendant la durée $\Delta t$ vaut :

$$P = \frac{W}{\Delta t}$$

Pour une force constante dont le point d'application avance à vitesse constante, dans le sens de la force :

$$P = F \times v$$

- $W$ est l'énergie transférée, par exemple le travail d'une force, en joules (J) ;
- $\Delta t$ est la durée du transfert, en secondes (s) ;
- $F$ est la force, en newtons (N), et $v$ la vitesse, en m/s ;
- $P$ est alors en watts (W).

Par exemple, une force de 50 N qui avance à 2 m/s fournit $50 \times 2 = 100$ W. Si la force s'oppose au mouvement, comme un frottement, sa puissance est négative.

**Ce que cela représente.**

- **Données.** Un vérin pousse avec 1 200 N sur 0,25 m en 0,5 s.
- **Méthode.** On calcule le travail $W = F \times d$, puis on le divise par la durée.
- **Résultat.** $W = 1\,200 \times 0{,}25 = 300$ J, puis $P = 300 / 0{,}5 = 600$ W. Avec $v = 0{,}25 / 0{,}5 = 0{,}5$ m/s, on retrouve $1\,200 \times 0{,}5 = 600$ W.
- **Interprétation.** Sur le graphe de la puissance en fonction du temps, le travail est l'aire sous la courbe. Quand la puissance varie, cette aire se calcule avec une [intégrale](../../mathematiques/fil-1-linearite/integrales.md).

![Puissance du vérin : 600 W constants pendant 0,5 s ; l'aire du rectangle vaut 300 J](img/pui-graphe-ex1.svg)

::: demonstration De l'énergie par seconde à la force fois la vitesse

**Données.** Une force constante $F$ pousse un objet sur la distance $d$, dans le sens de la force. Le déplacement dure $\Delta t$, à la vitesse constante $v$.

**On cherche.** La puissance de la force, avec $F$ et $v$.

**Raisonnement.** Démonstration directe : on remplace le travail par son expression dans la définition de la puissance.

:::: calcul Puissance d'une force constante
- [3] La force et le déplacement ont le même sens, donc $W = F \times d$. On remplace dans la définition :

  $$P = \frac{W}{\Delta t} = \frac{F \times d}{\Delta t}$$

- [4] La force est constante, on la sort du quotient :

  $$P = F \times \frac{d}{\Delta t}$$

- [4] À vitesse constante, la distance divisée par la durée est la vitesse $v$.
- [1] La puissance s'écrit :

  $$P = F \times v$$

::::

**Conclusion.** Avec $F$ en newtons et $v$ en mètres par seconde, la puissance est en watts. Quand la vitesse varie, la même relation donne la puissance instantanée.

**Source.** [T. Pardoen, *LEPL1201, cours 6 : Travail, énergie, puissance*, université catholique de Louvain, 2023-2024, page 12](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours6-energie.pdf)

:::

## Puissance en rotation

La puissance transmise par un arbre est le produit du couple par la vitesse angulaire :

$$P = C \times \omega$$

On obtient la vitesse angulaire avec la fréquence de rotation du catalogue :

$$\omega = \frac{2 \pi N}{60}$$

- $C$ est le couple, en newtons-mètres (N·m) ;
- $\omega$ est la vitesse angulaire, en rad/s ;
- $N$ est la fréquence de rotation, en tr/min ;
- $P$ est la puissance, en watts (W).

Par exemple, un couple de 10 N·m à 100 rad/s transmet $10 \times 100 = 1\,000$ W.

**Ce que cela représente.**

- **Données.** Un moteur fournit 3 600 W à 1 450 tr/min.
- **Méthode.** On convertit $N$ en rad/s, puis on isole le couple : $C = P / \omega$.
- **Résultat.** $\omega \approx 151{,}8$ rad/s, donc $C = 3\,600 / 151{,}8 \approx 23{,}7$ N·m.
- **Interprétation.** À puissance égale, un arbre lent transmet un grand couple, un arbre rapide un petit couple.

::: demonstration D'une force tangente au couple

**Données.** Une force constante $F$, tangente à un tambour de rayon $r$, le fait tourner à la vitesse angulaire constante $\omega$. Elle pousse dans le sens de la rotation. Le tambour fait $N$ tours par minute.

**On cherche.** La puissance de la force, avec le couple $C = F \times r$, puis $\omega$ avec $N$.

**Raisonnement.** Démonstration directe : on calcule la vitesse du point où la force s'applique, puis on utilise la puissance d'une force.

**Étape 1, la vitesse du point.** Pendant la durée $\Delta t$, le tambour tourne de l'angle $\omega \times \Delta t$, en radians. Le point du bord parcourt un arc de longueur rayon fois angle. On divise par la durée :

$$v = \frac{r \times \omega \times \Delta t}{\Delta t} = r \times \omega$$

**Étape 2, la puissance.** À chaque instant, la force a la direction et le sens de la vitesse de ce point, donc $P = F \times v$. On remplace $v$ et on regroupe :

$$P = F \times r \times \omega = C \times \omega$$

**Étape 3, la conversion.** En une minute, soit 60 s, le tambour fait $N$ tours de $2 \pi$ radians. L'angle parcouru chaque seconde vaut :

$$\omega = \frac{2 \pi N}{60}$$

**Conclusion.** Avec $C$ en N·m et $\omega$ en rad/s, la puissance est en watts.

**Source.** [Pierre Stephan, *Cinématique du solide*, université Toulouse 2, partie « Mouvement de rotation autour d'un axe fixe »](https://moodle.luniversitenumerique.fr/pluginfile.php/57450/mod_page/content/7/cinematique-du-solide.pdf) pour la vitesse du point. [Thierry Nowak, *Fondamentaux de la transmission de puissance électromécanique*, « Choix du couple moteur », École nationale d'ingénieurs de Metz, université de Lorraine](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/choix_couple_moteur.html) pour le couple tiré de la puissance et de la fréquence de rotation.

:::

## Rendement

Le rendement compare la puissance utile à la puissance absorbée :

$$\eta = \frac{P_{\text{utile}}}{P_{\text{absorbée}}}$$

Dans une chaîne, les rendements se multiplient :

$$\eta_{\text{total}} = \eta_1 \times \eta_2$$

- $P_{\text{utile}}$, notée aussi $P_u$, est la puissance fournie au bloc suivant ;
- $P_{\text{absorbée}}$, notée aussi $P_a$, est la puissance reçue, dans la même unité ;
- $\eta$ n'a pas d'unité : il est compris entre 0 et 1.

Par exemple, une machine qui absorbe 500 W et en fournit 400 a un rendement de $400 / 500 = 0{,}80$. S'il y a un troisième bloc, on multiplie aussi par son rendement.

**Ce que cela représente.**

- **Données.** Un moteur de rendement 0,90 et un réducteur de rendement 0,95.
- **Méthode.** On multiplie les rendements : $\eta_{\text{total}} = \eta_1 \times \eta_2 = 0{,}90 \times 0{,}95$.
- **Résultat.** $\eta_{\text{total}} = 0{,}855$ : sur 4 000 W absorbés, $0{,}855 \times 4\,000 = 3\,420$ W arrivent au tapis.
- **Interprétation.** On n'additionne pas les rendements : chaque bloc garde une fraction de ce qu'il reçoit.

::: demonstration Le rendement d'une chaîne

**Données.** Un premier bloc absorbe $P_a$ et fournit $P_1$. Un second bloc absorbe tout $P_1$ et fournit $P_u$. Leurs rendements sont $\eta_1$ et $\eta_2$.

**On cherche.** Le rendement de la chaîne, puis sa place par rapport à 1.

**Raisonnement.** Démonstration directe : on suit la puissance de l'entrée vers la sortie, avec la définition du rendement de chaque bloc.

**Étape 1, le premier bloc.** On multiplie par $P_a$ les deux membres de $\eta_1 = P_1 / P_a$ :

$$P_1 = \eta_1 \times P_a$$

**Étape 2, le second bloc.** Il absorbe $P_1$, que l'on remplace :

$$P_u = \eta_2 \times P_1 = \eta_2 \times \eta_1 \times P_a$$

**Étape 3, la chaîne.** On divise par $P_a$, non nulle :

$$\eta_{\text{total}} = \frac{P_u}{P_a} = \eta_1 \times \eta_2$$

**Étape 4, comparer à 1.** L'énergie se conserve : la puissance absorbée est la somme de la puissance utile et des pertes. Une machine réelle a toujours des pertes, donc $P_u < P_a$ et chaque rendement est inférieur à 1.

**Conclusion.** Les rendements, sans unité, se multiplient. Multiplier par un nombre inférieur à 1 diminue le résultat : chaque bloc ajouté fait baisser le rendement total.

**Source.** [Delphine Chareyron, Hélène Horsin Molinaro et Bernard Multon, *Comment définir le rendement d'un convertisseur d'énergie ?*, École normale supérieure Paris-Saclay, 2021, partie 1](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/12858/12858-les-chiffres-de-lenergie-comment-definir-le-rendement-dun-convertisseur-denergie-ensps.pdf), pour la définition du rendement et des pertes.

:::

## Énergie consommée

Une machine de puissance constante consomme une énergie proportionnelle à sa durée de fonctionnement :

$$E = P \times \Delta t$$

- avec $P$ en watts et $\Delta t$ en secondes, $E$ est en joules (J) ;
- avec $P$ en kilowatts et $\Delta t$ en heures, $E$ est en **kilowattheures** (kWh), l'unité des factures d'électricité.

Par exemple, un radiateur de 2 kW allumé 3 h consomme $2 \times 3 = 6$ kWh.

Un kilowatt vaut 1 000 W et une heure vaut 3 600 s. Un kilowattheure vaut donc $1\,000 \times 3\,600 = 3{,}6 \times 10^6$ J.

**Ce que cela représente.**

- **Données.** Un moteur absorbe 4 kW pendant 2,5 h.
- **Méthode.** On multiplie la puissance absorbée par la durée : $E = P \times \Delta t$.
- **Résultat.** $E = 4 \times 2{,}5 = 10$ kWh.
- **Interprétation.** On paie la puissance **absorbée**, pertes comprises, et non la puissance utile.

::: demonstration L'énergie et la durée

**Données.** Une machine absorbe la puissance constante $P$ pendant la durée $\Delta t$.

**On cherche.** L'énergie absorbée $E$.

**Raisonnement.** Démonstration directe : on part de la définition de la puissance, puis on isole l'énergie.

**Étape 1, écrire la définition.** La puissance est constante, donc égale à la puissance moyenne :

$$P = \frac{E}{\Delta t}$$

**Étape 2, isoler l'énergie.** On multiplie les deux membres par $\Delta t$ :

$$E = P \times \Delta t$$

**Conclusion.** L'énergie est en joules avec des watts et des secondes, en kilowattheures avec des kilowatts et des heures.

**Source.** [T. Pardoen, *LEPL1201, cours 6 : Travail, énergie, puissance*, université catholique de Louvain, 2023-2024, pages 12 et 18](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours6-energie.pdf), pour la définition de la puissance et la valeur du kilowattheure.

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $P$ | puissance, en W | 4 000 W absorbés par un moteur de convoyeur |
| $W$ | travail ou énergie transférée, en J | 300 J pour une course de vérin |
| $C$ | couple, en N·m | ≈ 23,7 N·m sur l'arbre de ce moteur |
| $\omega$ | vitesse angulaire, en rad/s | ≈ 151,8 rad/s à 1 450 tr/min |
| $N$ | fréquence de rotation, en tr/min | 6 000 tr/min pour une broche |
| $\eta$ | rendement, sans unité, inférieur à 1 | 0,95 pour un réducteur |
| $E$ | énergie consommée, en J ou en kWh | 10 kWh pour une séance de 2,5 h |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    K["Énergie mécanique<br/>(1ère)"] --> N["Puissance et<br/>rendement (Tle)"]
    R["Radians<br/>(mathématiques)"] --> N
    G["Trains d'engrenages<br/>(mathématiques)"] --> N
    N --> B["Bilans de puissance<br/>(BUT)"]
    click K href "energie-cinetique-potentielle.md"
    click R href "../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md"
    click G href "../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md"
    click B href "energetique-bilans-puissance.md"
```

En Première, on comptait l'énergie mécanique en joules ; ce cours compte son **débit**, en watts. Les [radians par seconde](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) viennent de la trigonométrie. Les rendements se multiplient comme les rapports d'un [train d'engrenages](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md).

Au BUT, le [bilan de puissance](energetique-bilans-puissance.md) remonte la chaîne depuis l'outil pour choisir le moteur d'une machine, et traite les cycles où la puissance varie.

# Exemple travaillé

**Le moteur d'un convoyeur absorbe 4 kW. Son rendement vaut 0,90 et il tourne à 1 450 tr/min. Il entraîne un réducteur de rendement 0,95, qui entraîne le tapis.** On cherche la puissance utile, les pertes et le couple sur l'arbre du moteur.

**Étape 1, rendement total.** Les rendements se multiplient :

$$\eta_{\text{total}} = \eta_1 \times \eta_2 = 0{,}90 \times 0{,}95 = 0{,}855$$

**Étape 2, puissance utile.** On multiplie la puissance absorbée, 4 000 W, par le rendement total :

$$P_u = \eta_{\text{total}} \times P_a = 0{,}855 \times 4\,000 = 3\,420 \text{ W}$$

**Étape 3, pertes.** Il manque $4\,000 - 3\,420 = 580$ W, partis en chaleur. On peut les répartir :

- le moteur perd 10 % de ce qu'il reçoit : $0{,}10 \times 4\,000 = 400$ W ;
- le réducteur reçoit 3 600 W et en perd 5 % : $0{,}05 \times 3\,600 = 180$ W.

On retrouve bien $400 + 180 = 580$ W.

**Étape 4, vitesse angulaire.** On convertit la fréquence de rotation :

$$\omega = \frac{2 \pi N}{60} = \frac{2 \pi \times 1\,450}{60} \approx 151{,}8 \text{ rad/s}$$

**Étape 5, couple sur l'arbre du moteur.** On utilise la puissance **mécanique fournie** par le moteur, 3 600 W, et non la puissance électrique absorbée :

$$C = \frac{P}{\omega} = \frac{3\,600}{151{,}8} \approx 23{,}7 \text{ N·m}$$

![Flux de puissance du convoyeur : 4 000 W absorbés, 400 W perdus par le moteur, 180 W par le réducteur, 3 420 W utiles](img/pui-graphe-ex.svg)

**Sur le schéma.**

- **La bande bleue.** Elle s'amincit à chaque bloc : 4 000 W, puis 3 600 W, puis 3 420 W.
- **Les flèches rouges.** Le moteur perd 400 W, le réducteur 180 W : ici, le moteur chauffe le plus.
- **Interprétation.** Le rendement total, 0,855, est plus petit que le rendement de chaque bloc. Ajouter un bloc à la chaîne le ferait encore baisser.

# Pièges classiques

> **Piège classique** : laisser la fréquence de rotation en tr/min. **Copie fautive :** « $C = 3\,600 / 1\,450 \approx 2{,}48$ N·m ». **Diagnostic :** la formule $P = C \times \omega$ demande des rad/s. **Correction :** 1 450 tr/min font environ 151,8 rad/s, et $C \approx 23{,}7$ N·m. L'oubli divise le couple par environ 9,55.

> **Piège n°2** : additionner les rendements, ou faire leur moyenne. **Copie fautive :** « 0,90 et 0,95 : le rendement de la chaîne est 0,925 ». **Diagnostic :** le second bloc ne reçoit que ce que le premier fournit. **Correction :** $0{,}90 \times 0{,}95 = 0{,}855$, moins que chacun des deux.

> **Piège n°3** : trouver un rendement supérieur à 1. **Copie fautive :** « le moteur absorbe 4 000 W et fournit 3 600 W, donc $\eta = 4\,000 / 3\,600 \approx 1{,}11$ ». **Diagnostic :** le quotient est à l'envers, aucune machine ne crée de l'énergie. **Correction :** $\eta = 3\,600 / 4\,000 = 0{,}90$.

> **Piège n°4** : calculer le couple avec la puissance absorbée. **Copie fautive :** « $C = 4\,000 / 151{,}8 \approx 26{,}4$ N·m sur l'arbre du moteur ». **Diagnostic :** 400 W n'arrivent jamais à l'arbre. **Correction :** on prend la puissance fournie à l'arbre étudié : $C = 3\,600 / 151{,}8 \approx 23{,}7$ N·m.

> **Piège n°5** : diviser des kilowatts par des heures. **Copie fautive :** « 4 kW pendant 2,5 h, donc $4 / 2{,}5 = 1{,}6$ kWh ». **Diagnostic :** une machine qui tourne plus longtemps consomme plus, pas moins. **Correction :** on multiplie : $4 \times 2{,}5 = 10$ kWh.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La puissance d'un monte-charge

**Difficulté : 1/5**

Un monte-charge soulève une palette de 500 kg de 6 m, à vitesse constante, en 20 s. On prend $g = 9{,}81$ N/kg.

1. Calculer le travail que le monte-charge fournit pour soulever la palette.
2. Calculer la puissance moyenne utile du monte-charge.

**Solution**

1. **Travail.** À vitesse constante, la force du monte-charge compense le poids :

   $$W = m \times g \times h = 500 \times 9{,}81 \times 6 = 29\,430 \text{ J}$$

2. **Puissance.** On divise le travail par la durée :

   $$P = \frac{W}{\Delta t} = \frac{29\,430}{20} = 1\,471{,}5 \text{ W}$$

   Le monte-charge fournit environ 1,47 kW.

::: demonstration

**Données.** Une charge de masse $m$ monte de la hauteur $h$ en une durée $\Delta t$, à vitesse constante. L'intensité de la pesanteur est $g$.

**On cherche.** La puissance moyenne utile, en une seule formule.

**Raisonnement.** Démonstration directe : on calcule le travail de la force de levage, puis on le divise par la durée.

**Étape 1, travail.** À vitesse constante, la force de levage a la même valeur que le poids, $m \times g$. Elle est verticale vers le haut, comme le déplacement :

$$W = m \times g \times h$$

**Étape 2, puissance moyenne.** On divise par la durée :

$$P = \frac{m \times g \times h}{\Delta t}$$

**Conclusion.** Avec $m = 500$ kg, $h = 6$ m et $\Delta t = 20$ s, on retrouve 1 471,5 W.

:::

```python run
MASS_KG = 500
GRAVITY = 9.81            # N/kg
HEIGHT_M = 6
DURATION_S = 20


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


work = MASS_KG * GRAVITY * HEIGHT_M
power = work / DURATION_S
print(f"travail : {fr(work, 0)} J")
print(f"puissance moyenne utile : {fr(power)} W")
```

![Exercice 1 : monte-charge levant une palette de 500 kg de 6 m en 20 s ; travail 29 430 J ; puissance moyenne utile 1 471,5 W](img/pui-monte-charge.svg)

**Sur le graphe.**

- **La droite bleue.** L'énergie transférée à la palette croît régulièrement pendant les 20 s de la montée.
- **La pente.** Elle vaut 1 471,5 J par seconde : c'est la puissance.
- **Interprétation.** Monter la même palette en 10 s demanderait le même travail, mais une puissance double.

## Exercice 2 — La puissance d'un vérin

**Difficulté : 2/5**

Un vérin pneumatique pousse une pièce avec une force constante de 1 200 N, dans le sens du déplacement, sur une course de 0,25 m. La course dure 0,5 s, à vitesse constante.

1. Calculer le travail fourni par le vérin.
2. En déduire sa puissance moyenne.
3. Retrouver cette puissance à partir de la vitesse de la tige.

**Solution**

1. **Travail.** La force a le sens du déplacement :

   $$W = F \times d = 1\,200 \times 0{,}25 = 300 \text{ J}$$

2. **Puissance.** On divise le travail par la durée :

   $$P = \frac{W}{\Delta t} = \frac{300}{0{,}5} = 600 \text{ W}$$

3. **Avec la vitesse.** La tige avance à $v = 0{,}25 / 0{,}5 = 0{,}5$ m/s :

   $$P = F \times v = 1\,200 \times 0{,}5 = 600 \text{ W}$$

   Les deux méthodes donnent le même résultat. La partie [Puissance moyenne](#puissance-moyenne) démontre pourquoi.

```python run
F = 1200     # force du vérin, en N
d = 0.25     # course, en m
dt = 0.5     # durée de la course, en s
W = F * d
P = W / dt
v = d / dt
P_from_speed = F * v
print(f"W = {W:.0f} J ; P = W / dt = {P:.0f} W")
speed = f"{v:.2f}".replace(".", ",")
print(f"v = {speed} m/s ; P = F × v = {P_from_speed:.0f} W")
```

![Puissance du vérin : 600 W constants pendant 0,5 s ; l'aire du rectangle vaut 300 J](img/pui-graphe-ex1.svg)

**Sur le graphe.**

- **Le rectangle orange.** Sa hauteur est la puissance, 600 W, et sa largeur la durée, 0,5 s.
- **Son aire.** Elle vaut $600 \times 0{,}5 = 300$ J : c'est le travail fourni.
- **Interprétation.** Quand la puissance varie, le travail reste l'aire sous la courbe. On la calcule alors avec une intégrale, vue en mathématiques en Terminale.

## Exercice 3 — Le couple d'une broche

**Difficulté : 3/5**

La **broche** d'un centre d'usinage est l'arbre qui fait tourner l'outil. On suppose qu'elle peut fournir une puissance mécanique de 3 kW à 6 000 tr/min comme à 1 500 tr/min.

1. Calculer sa vitesse angulaire à 6 000 tr/min, puis le couple disponible sur l'outil.
2. Calculer le couple disponible à 1 500 tr/min.
3. L'**ébauche** enlève beaucoup de matière d'un coup et demande un fort couple. Laquelle des deux fréquences de rotation lui convient le mieux ?

**Solution**

1. **À 6 000 tr/min.** On convertit la fréquence de rotation :

   $$\omega = \frac{2 \pi N}{60} = \frac{2 \pi \times 6\,000}{60} = 200 \pi \approx 628{,}3 \text{ rad/s}$$

   On divise la puissance par la vitesse angulaire :

   $$C = \frac{P}{\omega} = \frac{3\,000}{628{,}3} \approx 4{,}77 \text{ N·m}$$

2. **À 1 500 tr/min.** La vitesse angulaire vaut $50 \pi \approx 157{,}1$ rad/s :

   $$C = \frac{P}{\omega} = \frac{3\,000}{157{,}1} \approx 19{,}1 \text{ N·m}$$

   C'est 4 fois plus.

3. **Ébauche.** La plus basse, 1 500 tr/min : à puissance égale, le couple est d'autant plus grand que la broche tourne lentement.

::: demonstration

**Données.** Une broche fournit la puissance $P$, la même à toutes les fréquences de rotation $N$ étudiées.

**On cherche.** Le couple $C$ en fonction de $N$.

**Raisonnement.** Démonstration directe : on isole le couple dans la puissance en rotation, puis on remplace la vitesse angulaire.

:::: calcul Couple d'une broche à puissance constante
- [3] On part de $P = C \times \omega$ et on divise par $\omega$, non nulle :

  $$C = \frac{P}{\omega}$$

- [4] On remplace $\omega$ par $2 \pi N / 60$. Diviser par une fraction revient à multiplier par son inverse :

  $$C = P \times \frac{60}{2 \pi N}$$

- [1] On regroupe :

  $$C = \frac{60 \times P}{2 \pi N}$$

::::

**Conclusion.** À puissance constante, le couple est inversement proportionnel à la fréquence de rotation. Si $N$ est divisée par 4, le couple est multiplié par 4 : on passe de 4,77 à 19,1 N·m environ.

:::

```python run
from math import pi

SECONDS_PER_MINUTE = 60
P = 3000          # puissance mécanique de la broche, en W
for N in (6000, 1500):   # fréquences de rotation, en tr/min
    omega = 2 * pi * N / SECONDS_PER_MINUTE
    C = P / omega
    line = f"N = {N} tr/min : omega = {omega:.1f} rad/s, C = {C:.3g} N·m"
    print(line.replace(".", ","))
```

![Hyperbole C = P / ω pour P = 3 kW : ≈ 19,1 N·m à 1 500 tr/min, ≈ 4,77 N·m à 6 000 tr/min](img/pui-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe violette.** C'est une hyperbole : le couple diminue quand la fréquence de rotation augmente.
- **Les deux points.** De 1 500 à 6 000 tr/min, la fréquence est multipliée par 4 et le couple divisé par 4.
- **Interprétation.** À très basse fréquence, une vraie broche ne suit plus cette courbe : son couple est limité, et sa puissance baisse.

## Exercice 4 — Les pertes d'un moteur sur une année

**Difficulté : 3/5**

Le moteur électrique d'une machine absorbe une puissance constante de 5,5 kW ; son rendement vaut 0,88. La machine tourne 7 h par jour, 220 jours par an.

1. Calculer la puissance utile du moteur et la puissance perdue.
2. Sous quelle forme cette puissance est-elle perdue ?
3. Calculer l'énergie absorbée en un an, en kWh, et l'énergie perdue.

**Solution**

1. **Puissances.** On multiplie la puissance absorbée par le rendement :

   $$P_u = \eta \times P_a = 0{,}88 \times 5{,}5 = 4{,}84 \text{ kW}$$

   Les pertes valent $5{,}5 - 4{,}84 = 0{,}66$ kW.

2. **Forme.** Presque tout part en chaleur. Le courant chauffe les fils du bobinage (effet Joule), le champ magnétique chauffe le fer du moteur, et les roulements frottent.

3. **Énergies.** La machine tourne $7 \times 220 = 1\,540$ h par an. Elle absorbe :

   $$E_a = P_a \times \Delta t = 5{,}5 \times 1\,540 = 8\,470 \text{ kWh}$$

   L'énergie perdue vaut $0{,}66 \times 1\,540 \approx 1\,016$ kWh.

::: demonstration

**Données.** Un moteur de rendement $\eta$ absorbe la puissance constante $P_a$ pendant la durée $\Delta t$.

**On cherche.** L'énergie perdue $E_p$, avec l'énergie absorbée $E_a$.

**Raisonnement.** Démonstration directe : on écrit la puissance perdue avec le rendement, puis on multiplie par la durée.

**Étape 1, puissance perdue.** C'est la puissance absorbée moins la puissance utile $\eta \times P_a$. On met $P_a$ en facteur :

$$P_p = P_a - \eta \times P_a = (1 - \eta) \times P_a$$

**Étape 2, énergie perdue.** On multiplie par la durée, et on reconnaît $E_a = P_a \times \Delta t$ :

$$E_p = (1 - \eta) \times P_a \times \Delta t = (1 - \eta) \times E_a$$

**Conclusion.** La part perdue est la même pour la puissance et pour l'énergie. Ici, $0{,}12 \times 8\,470 \approx 1\,016$ kWh.

:::

```python run
ABSORBED_KW = 5.5
EFFICIENCY = 0.88
HOURS_PER_DAY = 7
DAYS_PER_YEAR = 220


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


useful_kw = EFFICIENCY * ABSORBED_KW
losses_kw = ABSORBED_KW - useful_kw
hours = HOURS_PER_DAY * DAYS_PER_YEAR
print(f"puissance utile : {fr(useful_kw)} kW")
print(f"pertes : {fr(losses_kw)} kW")
print(f"durée annuelle : {fr(hours, 0)} h")
print(f"énergie absorbée : {fr(ABSORBED_KW * hours, 0)} kWh")
print(f"énergie perdue : {fr(losses_kw * hours, 0)} kWh")
```

![Exercice 4 : bilan de puissance du moteur ; 5,5 kW absorbés, 4,84 kW utiles (rendement 0,88), 0,66 kW de pertes en chaleur ; sur 1 540 h par an, 8 470 kWh absorbés dont ≈ 1 016 kWh perdus](img/pui-moteur-annee.svg)

**Sur le schéma.**

- **La bande bleue.** 5,5 kW entrent ; 4,84 kW sortent sur l'arbre.
- **La flèche rouge.** 0,66 kW partent en chaleur, à chaque instant de fonctionnement.
- **Interprétation.** Une petite puissance perdue, multipliée par 1 540 h, devient plus de 1 000 kWh par an.

## Exercice 5 — Le levage d'un pont roulant

**Difficulté : 4/5**

Le treuil d'un pont roulant lève une charge de 2 000 kg à la vitesse constante de 0,1 m/s. Le câble s'enroule sur un **tambour**, un cylindre de rayon $R = 0{,}15$ m.

L'ensemble réducteur et tambour a un rendement de 0,85, le moteur un rendement de 0,90. On néglige la masse du câble. On prend $g = 9{,}81$ N/kg.

1. Calculer la puissance utile fournie à la charge.
2. Calculer la vitesse angulaire du tambour, puis le couple qu'il exerce sur le câble.
3. Calculer le rendement de la chaîne, puis la puissance électrique absorbée par le moteur.

**Solution**

1. **Puissance utile.** À vitesse constante, la tension du câble compense le poids : $2\,000 \times 9{,}81 = 19\,620$ N. Sa puissance vaut :

   $$P_u = F \times v = 19\,620 \times 0{,}1 = 1\,962 \text{ W}$$

2. **Tambour.** Le câble s'enroule sans glisser, donc $v = R \times \omega$ :

   $$\omega = \frac{v}{R} = \frac{0{,}1}{0{,}15} \approx 0{,}667 \text{ rad/s}$$

   Le couple est le produit de la tension par le rayon :

   $$C = F \times R = 19\,620 \times 0{,}15 = 2\,943 \text{ N·m}$$

   **Contrôle.** $C \times \omega = 2\,943 \times 0{,}667 \approx 1\,963$ W : on retrouve $P_u$, à l'arrondi près.

3. **Chaîne.** Les rendements se multiplient : $\eta = 0{,}90 \times 0{,}85 = 0{,}765$. On divise la puissance utile par ce rendement :

   $$P_a = \frac{P_u}{\eta} = \frac{1\,962}{0{,}765} \approx 2\,565 \text{ W}$$

::: demonstration

**Données.** Une charge de masse $m$ monte à la vitesse constante $v$. Le câble s'enroule sans glisser sur un tambour de rayon $R$. Les rendements sont $\eta_m$ pour le moteur et $\eta_r$ pour l'ensemble réducteur et tambour.

**On cherche.** Le couple du tambour et la puissance absorbée, en deux formules.

**Raisonnement.** Démonstration directe : on écrit la même puissance en translation puis en rotation, et on remonte la chaîne avec les rendements.

**Étape 1, puissance utile.** La vitesse est constante, donc la tension du câble vaut $m \times g$ :

$$P_u = m \times g \times v$$

**Étape 2, couple.** On divise $P_u$ par $\omega = v / R$. La vitesse se simplifie :

$$C = \frac{m \times g \times v}{v / R} = m \times g \times R$$

**Étape 3, puissance absorbée.** Comme $P_u = \eta_m \times \eta_r \times P_a$, on divise par les deux rendements :

$$P_a = \frac{m \times g \times v}{\eta_m \times \eta_r}$$

**Conclusion.** Le couple, en N·m, ne dépend pas de la vitesse. La puissance absorbée, en watts, est proportionnelle à la vitesse. Avec les valeurs, on retrouve 2 943 N·m et environ 2 565 W.

:::

```python run
LOAD_KG = 2000
GRAVITY = 9.81            # N/kg
LIFT_SPEED = 0.1          # m/s
DRUM_RADIUS = 0.15        # m
GEARBOX_EFFICIENCY = 0.85
MOTOR_EFFICIENCY = 0.90


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


tension = LOAD_KG * GRAVITY
useful_power = tension * LIFT_SPEED
omega = LIFT_SPEED / DRUM_RADIUS
torque = useful_power / omega
chain_efficiency = MOTOR_EFFICIENCY * GEARBOX_EFFICIENCY
absorbed_power = useful_power / chain_efficiency
print(f"puissance utile : {fr(useful_power)} W")
print(f"tambour : ω = {fr(omega, 3)} rad/s ; C = {fr(torque)} N·m")
print(f"rendement de la chaîne : {fr(chain_efficiency, 3)}")
print(f"puissance absorbée : {fr(absorbed_power)} W")
```

![Exercice 5 : chaîne de puissance du levage ; moteur (rendement 0,90) puis réducteur et tambour (0,85) ; ≈ 2 565 W absorbés, 1 962 W utiles pour lever 2 000 kg à 0,1 m/s ; tambour de rayon 0,15 m, couple ≈ 2 943 N·m](img/pui-levage.svg)

**Sur le schéma.**

- **Les deux blocs.** Le moteur garde 90 % de ce qu'il reçoit, l'ensemble réducteur et tambour 85 % : la chaîne garde 76,5 %.
- **Le tambour.** Il tourne lentement, 0,667 rad/s, mais avec un très grand couple, 2 943 N·m.
- **Interprétation.** Le réducteur échange de la vitesse contre du couple ; la puissance, elle, ne fait que diminuer le long de la chaîne.

## Exercice 6 — Le convoyeur de l'atelier

**Difficulté : 4/5**

Le moteur du convoyeur de l'exemple absorbe 4 kW, avec un rendement de 0,90, et tourne à 1 450 tr/min. Il entraîne un réducteur de rendement 0,95 et de **rapport** 1/20 : la fréquence de rotation est divisée par 20. L'arbre de sortie fait tourner le tambour du tapis.

Le convoyeur fonctionne 2,5 h. Le kilowattheure coûte 0,25 €.

![Convoyeur : moteur (η1 = 0,90, 1 450 tr/min), réducteur (rapport 1/20, η2 = 0,95), tambour du tapis à 72,5 tr/min](img/pui-montage.svg)

1. Calculer la puissance utile sur l'arbre de sortie du réducteur.
2. Calculer la fréquence de rotation de l'arbre de sortie, puis le couple sur cet arbre.
3. Comparer ce couple à celui du moteur, calculé dans l'exemple travaillé.
4. Calculer l'énergie consommée pendant la séance, en kWh, et son coût.
5. Quelle part de ce coût paie les pertes ?

**Solution**

1. **Puissance utile.** Le rendement total vaut $0{,}90 \times 0{,}95 = 0{,}855$ :

   $$P_u = \eta_{\text{total}} \times P_a = 0{,}855 \times 4\,000 = 3\,420 \text{ W}$$

2. **Couple de sortie.** L'arbre de sortie tourne à $1\,450 / 20 = 72{,}5$ tr/min. On convertit :

   $$\omega_s = \frac{2 \pi N_s}{60} = \frac{2 \pi \times 72{,}5}{60} \approx 7{,}592 \text{ rad/s}$$

   On divise la puissance utile par cette vitesse angulaire :

   $$C_s = \frac{P_u}{\omega_s} = \frac{3\,420}{7{,}592} \approx 450 \text{ N·m}$$

3. **Comparaison.** Le moteur exerce environ 23,7 N·m. Le couple de sortie est $450 / 23{,}7 \approx 19$ fois plus grand. Sans pertes, il serait 20 fois plus grand ; avec elles, $20 \times 0{,}95 = 19$.

4. **Énergie et coût.** On compte la puissance absorbée, en kilowatts :

   $$E = P_a \times \Delta t = 4 \times 2{,}5 = 10 \text{ kWh}$$

   La séance coûte $10 \times 0{,}25 = 2{,}50$ €.

5. **Part des pertes.** Les pertes représentent $1 - 0{,}855 = 0{,}145$ de l'énergie, soit 14,5 %. Cela fait $0{,}145 \times 10 = 1{,}45$ kWh, qui coûtent $1{,}45 \times 0{,}25 \approx 0{,}36$ €.

::: demonstration

**Données.** Un moteur fournit la puissance $P_m$ à la vitesse angulaire $\omega_m$. Un réducteur de rendement $\eta_2$ divise la fréquence de rotation par $k$.

**On cherche.** Le couple de sortie $C_s$, avec le couple $C_m$ du moteur.

**Raisonnement.** Démonstration directe : on écrit la puissance et la vitesse angulaire de sortie, puis on forme le couple.

:::: calcul Couple sur l'arbre de sortie du réducteur
- [3] Le couple est la puissance de sortie divisée par la vitesse angulaire de sortie :

  $$C_s = \frac{P_u}{\omega_s}$$

- [4] Le réducteur fournit $P_u = \eta_2 \times P_m$. Si la fréquence de rotation est divisée par $k$, la vitesse angulaire aussi : $\omega_s = \omega_m / k$.
- [2] On remplace ; diviser par $\omega_m / k$ revient à multiplier par $k / \omega_m$ :

  $$C_s = \eta_2 \times P_m \times \frac{k}{\omega_m}$$

- [1] On reconnaît le couple du moteur, $C_m = P_m / \omega_m$ :

  $$C_s = \eta_2 \times k \times C_m$$

::::

**Conclusion.** Le réducteur multiplie le couple par $k$, moins ses pertes. Avec $k = 20$ et $\eta_2 = 0{,}95$, le couple est multiplié par 19 : environ 450 N·m.

:::

```python run
from math import pi

SECONDS_PER_MINUTE = 60
WATTS_PER_KILOWATT = 1000
P_abs = 4000                   # puissance absorbée par le moteur, en W
eta_motor = 0.90               # rendement du moteur
eta_reducer = 0.95             # rendement du réducteur
N_motor = 1450                 # fréquence de rotation du moteur, en tr/min
reduction_ratio = 20           # le réducteur divise la fréquence par 20
duration_h = 2.5               # durée de la séance, en h
price_per_kwh = 0.25           # prix du kilowattheure, en €


def show(line):
    print(line.replace(".", ","))


eta_total = eta_motor * eta_reducer
P_u = eta_total * P_abs
N_s = N_motor / reduction_ratio
omega_s = 2 * pi * N_s / SECONDS_PER_MINUTE
C_s = P_u / omega_s
E = P_abs / WATTS_PER_KILOWATT * duration_h
E_losses = (1 - eta_total) * E
show(f"P utile = {P_u:.0f} W ; N sortie = {N_s:.1f} tr/min")
show(f"omega sortie = {omega_s:.3f} rad/s ; C sortie = {C_s:.0f} N·m")
show(f"E = {E:.1f} kWh ; coût = {E * price_per_kwh:.2f} €")
show(f"pertes = {E_losses:.2f} kWh, soit {E_losses * price_per_kwh:.2f} €")
```

![Facture de la séance : 10 kWh, dont 8,55 kWh utiles (≈ 2,14 €) et 1,45 kWh de pertes (environ 0,36 €)](img/pui-graphe-ex3.svg)

**Sur le schéma.**

- **La partie bleue.** 8,55 kWh arrivent au tapis : c'est l'énergie réellement utile.
- **La partie rouge.** 1,45 kWh partent en chaleur, soit environ 0,36 € sur 2,50 €.
- **Interprétation.** Sur une séance, la perte paraît faible. Sur 4 000 h par an, elle atteint $0{,}58 \times 4\,000 = 2\,320$ kWh. Au BUT, le [bilan de puissance](energetique-bilans-puissance.md) cherche à la réduire.

## Exercice 7 — Rentabiliser un moteur à haut rendement (exercice pivot : temps de retour)

**Difficulté : 5/5**

Un ventilateur d'extraction demande 15 kW sur son arbre, 4 000 h par an. Son moteur standard a un rendement de 0,90. Un moteur à haut rendement, de rendement 0,94, coûte 1 500 € de plus à l'achat.

L'électricité coûte 0,20 € par kWh la première année. On suppose que ce prix augmente de 5 % chaque année.

![Exercice 7 : deux moteurs pour un ventilateur qui demande 15 kW sur l'arbre, 4 000 h par an ; moteur standard de rendement 0,90 et moteur à haut rendement de rendement 0,94, 1 500 € plus cher ; électricité à 0,20 €/kWh, en hausse de 5 % par an](img/pui-ventilateur.svg)

**Rappel.** [Somme des termes d'une suite géométrique](../../mathematiques/fil-1-linearite/suites-limites.md) : si $u_i = u_0 \times q^i$ avec $q \neq 1$, la somme des $n$ premiers termes est :

$$u_0 + u_1 + \dots + u_{n-1} = u_0 \times \frac{q^n - 1}{q - 1}$$

**Rappel.** [Le logarithme népérien](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) est strictement croissant. Pour $q > 1$ et $a > 0$, $q^n \geq a$ équivaut à $n \geq \ln a / \ln q$.

1. Calculer la puissance absorbée par chaque moteur, puis l'énergie économisée en un an avec le moteur à haut rendement.
2. Quelle est l'économie de la première année ? Sans hausse de prix, en combien d'années le surcoût serait-il remboursé ?
3. On note $u_0$ l'économie de la première année. Avec la hausse, l'économie faite $i$ années plus tard vaut $u_i = u_0 \times 1{,}05^i$. Exprimer l'économie cumulée $S_n$ sur $n$ années.
4. Trouver le plus petit nombre entier d'années $n$ pour lequel l'économie cumulée dépasse 1 500 €. Conclure.

**Solution**

1. **Énergie économisée.** Chaque moteur absorbe la puissance utile divisée par son rendement :

   - moteur standard : $15 / 0{,}90 \approx 16{,}667$ kW ;
   - moteur à haut rendement : $15 / 0{,}94 \approx 15{,}957$ kW.

   Avec plus de décimales, l'écart vaut 0,7092 kW. En un an, on économise $0{,}7092 \times 4\,000 \approx 2\,837$ kWh.

2. **Première année.** On économise $2\,837 \times 0{,}20 \approx 567{,}4$ €. Sans hausse, il faudrait $1\,500 / 567{,}4 \approx 2{,}64$ ans.

3. **Cumul.** On additionne $n$ termes d'une suite géométrique de raison 1,05 :

   $$S_n = u_0 \times \frac{1{,}05^n - 1}{1{,}05 - 1} \approx 567{,}4 \times \frac{1{,}05^n - 1}{0{,}05}$$

4. **Retour.** On veut $S_n \geq 1\,500$. On isole la puissance de 1,05 :

   $$1{,}05^n \geq 1 + \frac{1\,500 \times 0{,}05}{567{,}4} \approx 1{,}132$$

   Avec le logarithme, on trouve $n \geq \ln 1{,}132 / \ln 1{,}05 \approx 2{,}54$. Le plus petit entier est 3.

   **Contrôle.** Le cumul atteint environ 1 163 € après 2 ans, puis 1 789 € après 3 ans. Il dépasse bien 1 500 € pendant la troisième année.

**Décision : acheter le moteur à haut rendement ; ses 1 500 € de surcoût sont remboursés en moins de 3 ans, puis il fait économiser plus de 600 € par an.**

::: demonstration

**Données.** Deux moteurs, de rendements $\eta_s$ (standard) et $\eta_h$ (haut rendement), fournissent la même puissance $P_u$ pendant la même durée annuelle $\Delta t$. Le surcoût est $A$. Le prix du kilowattheure vaut $p$ la première année, puis il est multiplié par $q > 1$ chaque année.

**On cherche.** Le nombre d'années $n$ à partir duquel l'économie cumulée atteint $A$.

**Raisonnement.** Démonstration directe : on calcule l'économie de la première année, on additionne une suite géométrique, puis on isole $n$ avec le logarithme.

**Étape 1, première année.** L'énergie économisée est l'écart des puissances absorbées, multiplié par la durée. On la multiplie par le prix :

$$u_0 = \left(\frac{P_u}{\eta_s} - \frac{P_u}{\eta_h}\right) \times \Delta t \times p$$

**Étape 2, temps de retour.** Le cumul de $n$ années est la somme de $n$ termes.

:::: calcul Isoler le nombre d'années
- [3] On écrit que le cumul atteint le surcoût :

  $$u_0 \times \frac{q^n - 1}{q - 1} \geq A$$

- [4] On multiplie les deux membres par $(q - 1) / u_0$, qui est positif. L'inégalité garde son sens :

  $$q^n - 1 \geq \frac{A \times (q - 1)}{u_0}$$

- [4] On ajoute 1 aux deux membres. Les deux membres sont positifs, et la fonction $\ln$ est croissante :

  $$n \times \ln q \geq \ln\left(1 + \frac{A \times (q - 1)}{u_0}\right)$$

- [1] On divise par $\ln q$, positif car $q > 1$ :

  $$n \geq \frac{1}{\ln q} \times \ln\left(1 + \frac{A \times (q - 1)}{u_0}\right)$$

::::

**Conclusion.** Avec $A = 1\,500$ €, $q = 1{,}05$ et $u_0 \approx 567{,}4$ €, on trouve $n \geq 2{,}54$ environ : le surcoût est remboursé pendant la troisième année.

:::

```python run
from math import ceil, log

SHAFT_POWER_KW = 15
HOURS_PER_YEAR = 4000
STANDARD_EFFICIENCY = 0.90
HIGH_EFFICIENCY = 0.94
EXTRA_COST_EUR = 1500
PRICE_EUR_PER_KWH = 0.20
PRICE_GROWTH = 1.05       # hausse de 5 % par an


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


standard_kw = SHAFT_POWER_KW / STANDARD_EFFICIENCY
high_kw = SHAFT_POWER_KW / HIGH_EFFICIENCY
saved_kwh = (standard_kw - high_kw) * HOURS_PER_YEAR
first_saving = saved_kwh * PRICE_EUR_PER_KWH
print(f"écart de puissance : {fr(standard_kw - high_kw, 4)} kW")
print(f"énergie économisée : {fr(saved_kwh, 0)} kWh par an")
print(f"économie la 1re année : {fr(first_saving, 1)} €")
print(f"sans hausse : retour en {fr(EXTRA_COST_EUR / first_saving)} ans")

threshold = 1 + EXTRA_COST_EUR * (PRICE_GROWTH - 1) / first_saving
n_real = log(threshold) / log(PRICE_GROWTH)
print(f"avec hausse : n ≥ {fr(n_real)} donc {ceil(n_real)} ans")
cumulated = 0.0
for year in range(1, 4):
    cumulated += first_saving * PRICE_GROWTH ** (year - 1)
    print(f"cumul après {year} an(s) : {fr(cumulated, 0)} €")
```

![Exercice 7 : économie cumulée du moteur à haut rendement, année après année, avec une hausse du prix de 5 % par an ; ≈ 567 € après 1 an, ≈ 1 163 € après 2 ans, ≈ 1 789 € après 3 ans ; le surcoût de 1 500 € est dépassé pendant la troisième année, vers n ≈ 2,54](img/pui-ventilateur-graphe.svg)

**Sur le graphe.**

- **Les barres vertes.** L'économie cumulée à la fin de chaque année : 567 €, 1 163 €, 1 789 €…
- **La droite rouge.** Le surcoût de 1 500 €, franchi pendant la troisième année.
- **Interprétation.** La hausse du prix de l'électricité raccourcit le temps de retour : chaque année rapporte un peu plus que la précédente.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une machine transfère 6 000 J en 4 s. Calculez sa puissance moyenne.
2. Un arbre tourne à 600 tr/min et transmet un couple de 10 N·m. Calculez la puissance.
3. Inès affirme : « Un moteur de rendement 0,80 suivi d'un réducteur de rendement 0,90 a un rendement de 0,85. » Vrai ou faux ? Justifiez par une phrase.
4. Un moteur absorbe 3 kW pendant 4 h. Quelle énergie consomme-t-il, en kWh ?
5. Cette question vient du cours de Première sur le travail. On monte une caisse de 10 kg de 2 m, à vitesse constante. Calculez le travail de la force de levage, avec 9,81 N/kg.

**Solution**

1. **1 500 W.** On divise 6 000 J par 4 s. À revoir : [Puissance moyenne](#puissance-moyenne).
2. **Environ 628 W.** 600 tr/min font 10 tours par seconde, soit environ 62,8 rad/s ; on multiplie par 10 N·m. À revoir : [Puissance en rotation](#puissance-en-rotation).
3. **Faux : le rendement vaut 0,72.** On multiplie 0,80 par 0,90, on ne fait pas la moyenne. À revoir : [Rendement](#rendement).
4. **12 kWh.** On multiplie des kilowatts par des heures. À revoir : [Énergie consommée](#energie-consommee).
5. **196,2 J.** La force compense le poids, 98,1 N, sur 2 m. À revoir : [travail d'une force](travail-energie.md).

## L'essentiel

- La puissance mesure le rythme du transfert d'énergie, en watts.
  - $\boldsymbol{P = \dfrac{W}{\Delta t}}$
  - $\boldsymbol{P = F \times v}$
- En rotation, la puissance vaut couple fois vitesse angulaire, en rad/s.
  - $\boldsymbol{P = C \times \omega}$
  - $\boldsymbol{\omega = \dfrac{2 \pi N}{60}}$
- Le rendement est inférieur à 1, et les rendements d'une chaîne se multiplient.
  - $\boldsymbol{\eta = \dfrac{P_{\text{utile}}}{P_{\text{absorbée}}}}$
  - $\boldsymbol{\eta_{\text{total}} = \eta_1 \times \eta_2}$
- L'énergie consommée se facture en kilowattheures, avec la puissance absorbée.
  - $\boldsymbol{E = P \times \Delta t}$
- Image mentale : un tuyau d'arrosage percé. La puissance est le débit de l'eau ; à chaque trou, il en reste un peu moins pour la suite.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une puissance moyenne | $P = W / \Delta t$, en W avec des J et des s | Exercice 1 |
| Puissance d'une force dans le sens du mouvement | $P = F \times v$ | Exercice 2 |
| Lever une charge à vitesse constante | $P_u = m \times g \times v$ | Exercice 5 |
| Convertir des tr/min en rad/s | $\omega = 2 \pi N / 60$ | Exemple travaillé |
| Trouver un couple | $C = P / \omega$, avec la puissance fournie à cet arbre | Exercice 3 |
| Couple d'un tambour de rayon $R$ | $C = F \times R$ ; contrôle avec $v = R \times \omega$ | Exercice 5 |
| Descendre une chaîne, de l'entrée vers la sortie | $P_u = \eta_1 \times \eta_2 \times P_a$ | Exemple travaillé |
| Remonter une chaîne, de la sortie vers l'entrée | $P_a = P_u / (\eta_1 \times \eta_2)$ | Exercice 5 |
| Couple après un réducteur qui divise la fréquence par $k$ | $C_s = \eta \times k \times C_m$ ($C_m$ : couple du moteur) | Exercice 6 |
| Énergie consommée et coût | $E = P_a \times \Delta t$, en kWh avec des kW et des h, puis fois le prix du kWh | Exercice 6 |
| Énergie perdue | $(1 - \eta)$ fois l'énergie absorbée | Exercice 4 |
| Temps de retour d'un investissement | additionner les économies de chaque année jusqu'au surcoût | Exercice 7 |

# Ressources et liens

## Sources du cours

- [T. Pardoen, *LEPL1201, cours 6 : Travail, énergie, puissance*, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours6-energie.pdf) : preuves « De l'énergie par seconde à la force fois la vitesse » et « L'énergie et la durée ».
- [Pierre Stephan, *Cinématique du solide*, université Toulouse 2](https://moodle.luniversitenumerique.fr/pluginfile.php/57450/mod_page/content/7/cinematique-du-solide.pdf) : vitesse d'un point, pour la preuve « D'une force tangente au couple ».
- [Thierry Nowak, *Fondamentaux de la transmission de puissance électromécanique*, École nationale d'ingénieurs de Metz, université de Lorraine](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/choix_couple_moteur.html) : couple d'un moteur, pour la preuve « D'une force tangente au couple ».
- [Delphine Chareyron, Hélène Horsin Molinaro et Bernard Multon, *Comment définir le rendement d'un convertisseur d'énergie ?*, École normale supérieure Paris-Saclay, 2021](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/12858/12858-les-chiffres-de-lenergie-comment-definir-le-rendement-dun-convertisseur-denergie-ensps.pdf) : preuve « Le rendement d'une chaîne ».

## Vidéos et liens

- [Vidéo — Monsieur Schmitt : calculer une puissance instantanée avec la dérivée, exercice, Terminale STI2D](https://www.youtube.com/watch?v=gwCGe65ezS0)
- [Vidéo — Monsieur Schmitt : calculer une énergie avec une intégrale, exercice, Terminale STI2D](https://www.youtube.com/watch?v=KD3XQS7W0gc)
- [Vidéo — pasyoscience : la puissance, l'énergie et le rendement, exemples électriques](https://www.youtube.com/watch?v=4cLjzc55pLo)
- [Vidéos : puissance et énergie, terminale (YouTube)](https://www.youtube.com/results?search_query=puissance+%C3%A9nergie+terminale+physique)
- [Vidéos : couple et puissance d'un moteur (YouTube)](https://www.youtube.com/results?search_query=couple+et+puissance+moteur+P%3DC%CF%89)
- [Vidéos : rendement d'une chaîne de transmission (YouTube)](https://www.youtube.com/results?search_query=rendement+cha%C3%AEne+de+transmission+puissance)
- [Vidéos : convertir les tours par minute en radians par seconde (YouTube)](https://www.youtube.com/results?search_query=convertir+tr%2Fmin+en+rad%2Fs)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
