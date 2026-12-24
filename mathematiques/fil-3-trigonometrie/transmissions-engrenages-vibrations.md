---
id: Timmy-MAT-TRI-TENG-001
titre: Transmissions, engrenages et vibrations : l'angle dans la machine
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, engrenages, rapport de réduction, train d'engrenages, vibrations, analyse vibratoire, Bézier]
metiers: [Maintenance, Conception mécanique et calcul, Électricité]
ordre: 6
resume: Un engrenage change la vitesse et la force de rotation d'un moteur. Ce cours apprend à calculer ce changement, à trouver quelle pièce fait vibrer une machine et à dessiner une courbe lisse avec quelques points.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [radians et cercle trigonométrique](radians-cercle-trigo.md) (l'exercice des poulies) · [nombres complexes](nombres-complexes.md) · [polynômes et racines complexes](polynomes-racines-complexes.md) · [courbes paramétrées](../fil-2-geometrie-vecteurs/courbes-parametrees.md) (fil 2) · **Sert à** : [torseurs et statique](../fil-2-geometrie-vecteurs/torseurs-statique.md) (fil 2), [fiabilité](../fil-4-statistiques/fiabilite.md) (fil 4), conception des transmissions, maintenance vibratoire, conception assistée par ordinateur (CAO)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources « Mécanique » et « Mathématiques appliquées et outils scientifiques » ; repère : fiches F321 (transmissions de puissance, engrenages), F314 (énergétique, vibrations) et F411 (courbes) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

**À la fin de ce cours, vous saurez :**

- calculer la vitesse et le couple à la sortie d'un réducteur (exercices 1, 2 et 4) ;
- placer un point sur une courbe de Bézier (exercice 3) ;
- expliquer un bruit qui gonfle puis s'éteint (exercice 5) ;
- trouver quelle pièce produit une vibration (exercices 2 et 6) ;
- choisir des plots qui empêchent une machine de faire trembler le sol (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un engrenage, c'est une poulie dentée

Sur un vélo, le plateau et le pignon n'ont pas le même nombre de dents. Avec 48 dents devant et 16 derrière, un tour de pédales fait faire 3 tours à la roue. Les dents décident de la vitesse. Une machine utilise la même idée, mais les roues dentées s'y touchent directement, sans chaîne.

<!-- zone-niveau engrenage-poulie-dentee : Terminale → BAC+2 -->
::: niveau Terminale
Avec deux poulies et une courroie, un point de la courroie a la même vitesse sur les deux poulies. Quand une roue de rayon $R$ tourne à la vitesse angulaire $\omega$, un point de son bord va à la vitesse $v = R\,\omega$. La petite poulie tourne donc plus vite que la grande. Le défaut, c'est que la courroie peut **glisser**.

Un engrenage remplace la courroie par des **dents** qui s'emboîtent : plus de glissement possible. Chaque roue dentée se comporte comme une poulie de diamètre $d$, son **diamètre primitif**. Au point de contact, les deux roues ont la même vitesse $v$.

Le diamètre est proportionnel au nombre de dents : sur le dessin, 20 dents pour 40 mm, 60 dents pour 120 mm. La roue de 60 dents a un rayon 3 fois plus grand, donc elle tourne 3 fois moins vite : $960/3 = 320$ tr/min.
:::

::: niveau BAC+1
Avec deux poulies et une courroie, la vitesse de la courroie est la même sur les deux poulies : $R_1\,\omega_1 = R_2\,\omega_2$. La petite tourne vite, la grande lentement. Le défaut, c'est que la courroie peut **glisser** : le rapport de vitesses n'est plus garanti.

Un engrenage remplace la courroie par des **dents** qui s'emboîtent : la puissance est transmise sans glissement. Chaque roue dentée se comporte comme une poulie de diamètre $d$, son **diamètre primitif** ; les deux cercles primitifs roulent l'un sur l'autre sans glisser.

On retrouve la loi des poulies en comptant les **dents**, car le diamètre est proportionnel au nombre de dents. Sur le dessin, le pignon de 20 dents, à 960 tr/min, entraîne la roue de 60 dents à 320 tr/min.
:::

::: niveau BAC+2
Avec deux poulies et une courroie, la vitesse de la courroie est la même sur les deux poulies : la petite tourne vite, la grande lentement. Le défaut, c'est que la courroie peut **glisser**. Un engrenage remplace la courroie par des **dents** qui s'emboîtent : plus de glissement possible.

Chaque roue dentée se comporte comme une poulie de diamètre $d$, son **diamètre primitif**. Les deux cercles primitifs roulent l'un sur l'autre sans glisser : au point de contact, ils ont la même vitesse.

On retrouve exactement la loi des poulies, mais on compte les **dents** au lieu de mesurer les diamètres, car le diamètre est proportionnel au nombre de dents.
:::

![Un pignon de 20 dents (diamètre primitif 40 mm) entraîne une roue de 60 dents (120 mm), module 2 mm. Au point de contact, les deux cercles primitifs ont la même vitesse ; le pignon à 960 tr/min fait tourner la roue à 320 tr/min](img/transmissions-engrenage.svg)

::: facile
Un **engrenage** est fait de roues avec des **dents**.
Les dents s'emboîtent : rien ne glisse.
La petite roue tourne vite.
La grande roue tourne lentement.
On compte les dents de chaque roue.
La roue avec le plus de dents tourne le plus lentement.
:::

## Les étages d'un réducteur se multiplient

<!-- zone-niveau etages-se-multiplient : Terminale → BAC+2 -->
::: niveau Terminale
Un seul engrenage réduit rarement la vitesse de plus de 5 ou 6 fois : au-delà, la roue devient énorme. On enchaîne donc plusieurs étages : la roue de sortie d'un étage entraîne l'entrée du suivant. Sur le schéma, chaque étage **divise** par 3 la vitesse qu'il reçoit : 960 tr/min, puis 320 tr/min, puis $320/3 \approx 106{,}7$ tr/min.

Diviser par 3, puis encore par 3, c'est diviser par $3 \times 3 = 9$, et non par $3 + 3 = 6$ : on retrouve bien $960/9 \approx 106{,}7$ tr/min.
:::

::: niveau BAC+1
Un seul engrenage réduit rarement la vitesse de plus de 5 ou 6 fois : au-delà, la roue devient énorme. On enchaîne donc plusieurs étages. Chaque étage **divise** la vitesse qu'il reçoit : les rapports se **multiplient**. Deux étages qui divisent chacun par 3 divisent au total par $3 \times 3 = 9$, pas par 6.

Sur le schéma, 960 tr/min en entrée donnent $960/9 \approx 106{,}7$ tr/min en sortie. En échange, le couple est multiplié, car la puissance $P = C\,\omega$ se conserve aux pertes près.
:::

::: niveau BAC+2
Un seul engrenage réduit rarement la vitesse de plus de 5 ou 6 fois : au-delà, la roue devient énorme. On enchaîne donc plusieurs étages. Chaque étage **divise** la vitesse qu'il reçoit : deux étages qui divisent chacun par 3 divisent au total par $3 \times 3 = 9$, pas par 6.
:::

![Schéma cinématique d'un réducteur à deux étages : arbre d'entrée à 960 tr/min, pignon 20 dents et roue 60 dents, arbre intermédiaire à 320 tr/min, pignon 25 dents et roue 75 dents, arbre de sortie à ≈ 106,7 tr/min](img/transmissions-train.svg)

::: facile
Un **réducteur** baisse la vitesse de rotation.
Il a souvent plusieurs **étages**.
Chaque étage divise la vitesse.
2 étages divisent par 3 chacun.
Au total, le réducteur divise la vitesse par $3 \times 3 = 9$.
Attention : on **multiplie** les 2 nombres.
:::

## Ce qui tourne vibre

<!-- zone-niveau ce-qui-tourne-vibre : Terminale → BAC+2 -->
::: niveau Terminale
Un arbre jamais parfaitement équilibré, des dents qui entrent en contact les unes après les autres : tout ce qui tourne secoue la machine **à son rythme**. Un capteur posé sur un palier enregistre ces secousses : c'est un signal périodique.

Le signal le plus simple est l'**ombre d'un point qui tourne** : la hauteur d'un point sur un cercle de rayon $A$, en fonction du temps $t$. C'est la fonction $t \mapsto A\sin(\omega t)$, une sinusoïde.

Sur le dessin, le point fait 100 tours par seconde : la fréquence vaut $f = 100$ Hz et la période, inverse de la fréquence, vaut $T = 0{,}01$ s, soit 10 ms.
:::

::: niveau BAC+1
Un arbre jamais parfaitement équilibré, des dents qui entrent en contact les unes après les autres : tout ce qui tourne secoue la machine **à son rythme**. Un capteur posé sur un palier enregistre ces secousses.

Le signal le plus simple est l'**ombre d'un point qui tourne** : sa hauteur $x(t) = A\sin(\omega t)$, avec $\omega = 2\pi f$. Sur le dessin, $f = 100$ Hz, donc $\omega = 200\pi \approx 628$ rad/s et $T = 10$ ms. Elle vérifie l'équation différentielle du second ordre $x'' + \omega^2 x = 0$.
:::

::: niveau BAC+2
Un arbre jamais parfaitement équilibré, des dents qui entrent en contact les unes après les autres : tout ce qui tourne secoue la machine **à son rythme**. Un capteur posé sur un palier enregistre ces secousses.

Le signal le plus simple est l'**ombre d'un point qui tourne** : la hauteur d'un point sur un cercle, en fonction du temps. C'est une sinusoïde, et sa fréquence est celle de la rotation.
:::

![1. Un point tourne sur un cercle de rayon A = 1 à 100 tours par seconde. 2. Sa hauteur en fonction du temps : la sinusoïde x(t) = A sin(2π × 100 t), de période T = 10 ms et d'amplitude A](img/transmissions-vibration.svg)

::: facile
Une pièce qui tourne fait **vibrer** la machine.
Un capteur mesure ces vibrations.
On regarde la hauteur d'un point qui tourne.
Cette hauteur dessine une **vague** dans le temps.
La vague va au même rythme que la pièce.
:::

## Dessiner une forme avec des points de contrôle

<!-- zone-niveau bezier-points-controle : Terminale → BAC+2 -->
::: niveau Terminale
En CAO (conception assistée par ordinateur), les profils de forme libre, comme une poignée ou un profil de came, sont des **courbes de Bézier**. On ne donne pas l'équation de la courbe : on place quelques **points de contrôle** qui la tirent vers eux, comme des aimants.

La courbe part du premier point et arrive au dernier, sans passer par ceux du milieu.

Pour l'arche du cours, $P_0(0 \,; 0)$, $P_1(10 \,; 30)$, $P_2(40 \,; 30)$ et $P_3(50 \,; 0)$ : la courbe va de $(0 \,; 0)$ à $(50 \,; 0)$ et son point le plus haut, $(25 \,; 22{,}5)$, reste sous les points du milieu.
:::

::: niveau BAC+1
En CAO, les profils et les surfaces de forme libre (poignée, carénage, profil de came) sont des **courbes de Bézier**. On ne donne pas l'équation de la courbe : on place quelques **points de contrôle** qui la tirent vers eux, comme des aimants.

C'est une courbe décrite par un paramètre $t$ qui va de 0 à 1 : chaque point $B(t)$ est une moyenne pondérée des points de contrôle. La courbe part du premier point et arrive au dernier, sans passer par ceux du milieu ; pour l'arche du cours, $B(0{,}5) = (25 \,; 22{,}5)$.
:::

::: niveau BAC+2
En CAO, les profils et les surfaces de forme libre (poignée, carénage, profil de came) sont des **courbes de Bézier**. On ne donne pas l'équation de la courbe : on place quelques **points de contrôle** qui la tirent vers eux, comme des aimants. La courbe part du premier point et arrive au dernier, sans passer par ceux du milieu.
:::

::: facile
Un logiciel de dessin de pièces trace des **courbes de Bézier**.
On place quelques **points de contrôle**.
Ces points attirent la courbe, comme des aimants.
La courbe part du 1er point.
Elle arrive au dernier point.
Elle passe à côté des points du milieu.
:::

```mermaid
flowchart TB
    P["Poulies<br/>r = Dm / Db"] --> G["Engrenages<br/>i = Zs / Ze"]
    G --> T["Trains<br/>i = i₁ × i₂"]
    G --> V["Vibrations<br/>f = N Z / 60"]
    C["Point tournant<br/>sin, cos"] --> V
    C --> B["Bézier<br/>points de contrôle"]
```

> **À retenir** :
>
> - **Un engrenage.** C'est une poulie qui ne glisse pas. La roue qui a **le plus de dents tourne le plus lentement**.
> - **Un train d'engrenages.** Les rapports des étages se multiplient.
> - **Une vibration.** C'est l'ombre d'un point qui tourne. Sa fréquence aide à trouver la pièce qui la produit.
> - **Une courbe de Bézier.** Quelques points de contrôle l'attirent.

# Les formules

## Rapport de réduction d'un engrenage

Au point de contact, les deux cercles primitifs ont la même vitesse $v = r\,\omega$ :

$$r_e\,\omega_e = r_s\,\omega_s$$

Le diamètre primitif vaut $d = m\,Z$, où $m$ est le **module** (la taille des dents, en mm) et $Z$ le nombre de dents. Deux roues qui engrènent ont le même module, donc les rayons sont proportionnels aux nombres de dents. On en tire le **rapport de réduction** :

$$i = \frac{N_e}{N_s} = \frac{Z_s}{Z_e}$$

L'indice $e$ désigne la roue d'entrée (menante), $s$ la roue de sortie (menée). Si $i > 1$, la sortie tourne moins vite : c'est un **réducteur**. Le rapport de transmission $r = \frac{N_s}{N_e}$, vu avec les poulies, est l'inverse : $r = \frac{1}{i}$.

- $N_e$ et $N_s$ : les fréquences de rotation, en tours par minute (tr/min) ;
- $\omega_e$ et $\omega_s$ : les vitesses angulaires, en radians par seconde (rad/s) ;
- $r_e$ et $r_s$ : les rayons des cercles primitifs.

Deux roues à denture extérieure tournent en sens contraires. Ici, $i$ compare seulement les vitesses, sans donner le sens.

**Ce que cela représente.**

- **Données.** Sur le dessin, un pignon de $Z_e = 20$ dents mène une roue de $Z_s = 60$ dents, de diamètres primitifs $2 \times 20 = 40$ mm et $2 \times 60 = 120$ mm ; le pignon tourne à 960 tr/min.
- **Méthode.** Un tour de pignon fait défiler 20 dents au contact ; la roue, qui en a 60, ne fait que $20/60 = 1/3$ de tour.
- **Résultat.** On obtient :

  $$i = \frac{Z_s}{Z_e} = \frac{60}{20} = 3 \qquad N_s = \frac{N_e}{i} = \frac{960}{3} = 320 \text{ tr/min}$$

- **Interprétation.** La grande roue tourne trois fois moins vite : c'est un réducteur.

::: demonstration Le rapport des vitesses et le nombre de dents

**Données.** Une roue menante ($r_e$, $Z_e$, $\omega_e$) et une roue menée ($r_s$, $Z_s$, $\omega_s$), de même module $m$ ; leurs cercles primitifs roulent sans glisser.

**On cherche.** Le rapport de réduction $i = \dfrac{N_e}{N_s}$ avec les nombres de dents.

**Raisonnement.** Démonstration directe : au point de contact, les deux roues ont la même vitesse.

**Étape unique, de la vitesse commune aux dents.**

:::: calcul L'égalité des vitesses au contact
- [3] Sans glissement, les deux cercles ont la même vitesse au point de contact :

  $$r_e\,\omega_e = r_s\,\omega_s$$

- [3] On divise par $r_e\,\omega_s$, qui n'est pas nul :

  $$\frac{\omega_e}{\omega_s} = \frac{r_s}{r_e}$$

- [4] Le rayon primitif est la moitié du diamètre $m\,Z$, donc $r_e = m\,Z_e / 2$ et $r_s = m\,Z_s / 2$. Le module et le 2 se simplifient.
- [4] Les fréquences $N$ sont proportionnelles aux vitesses angulaires, avec le même coefficient, donc leur quotient est le même.
- [1] On obtient :

  $$i = \frac{N_e}{N_s} = \frac{Z_s}{Z_e}$$

::::

**Conclusion.** Le rapport de réduction est le quotient des nombres de dents, roue menée sur roue menante. C'est un nombre sans unité.

**Source.** [D. Rowell, *Linear Graph Modeling: Two-Port Energy Transducing Elements*, département de génie mécanique, MIT (en anglais), « The Gear Train », équations 14 à 16](https://web.mit.edu/2.151/www/Handouts/TwoPorts.pdf)

:::

## Train d'engrenages, couple et puissance

Dans un train, la sortie d'un étage est l'entrée du suivant. Les rapports se multiplient :

$$i = i_1 \times i_2 \times \cdots$$

Ce qu'on perd en vitesse, on le gagne en **couple**. Sans pertes, la puissance $P = C\,\omega$ se conserve ; avec un rendement $\eta$ (0,95 à 0,98 par étage d'engrenages droits) :

$$P_s = \eta\,P_e$$

$$C_s = \eta \times i \times C_e$$

- $C$ : le couple, l'effort de rotation, en newtons-mètres (N·m) ;
- $P$ : la puissance, en watts (W), avec $\omega$ en rad/s ;
- $\eta$ (lettre grecque « êta ») : le **rendement**, la part de la puissance qui sort.

**Ce que cela représente.**

- **Données.** Le schéma du réducteur à deux étages, $i_1 = i_2 = 3$, moteur à 960 tr/min.
- **Méthode.** La vitesse est divisée par 3 et le couple multiplié par 3 à chaque étage : $i = i_1 \times i_2 = 9$.
- **Résultat.** Vitesses : $960$, puis $960/3 = 320$, puis $320/3 \approx 106{,}7$ tr/min.
- **Interprétation.** Le produit vitesse × couple, la puissance $P = C\,\omega$, ne change pas (aux pertes près).

::: demonstration Rapports multipliés, couple augmenté

**Données.** Un train de deux étages, de rapports $i_1$ et $i_2$, avec un arbre intermédiaire à $N_1$ ; un étage de rapport $i$, de rendement $\eta$, de couples $C_e$ et $C_s$.

**On cherche.** Le rapport global du train, puis le couple de sortie d'un étage.

**Raisonnement.** Démonstration directe : on écrit le rapport global comme un produit de deux quotients, puis on compare les puissances d'entrée et de sortie.

**Étape 1, le rapport global.**

:::: calcul Passer par l'arbre intermédiaire
- [3] Le rapport global compare l'entrée et la sortie :

  $$i = \frac{N_e}{N_s}$$

- [4] On multiplie en haut et en bas par $N_1$ :

  $$i = \frac{N_e}{N_1} \times \frac{N_1}{N_s}$$

- [1] On reconnaît les rapports des deux étages :

  $$i = i_1 \times i_2$$

::::

Un étage de plus ajoute un quotient de plus au produit.

**Étape 2, le couple de sortie.**

:::: calcul Le bilan des puissances
- [3] La puissance de sortie est la part $\eta$ de la puissance d'entrée, et $P = C\,\omega$ :

  $$C_s\,\omega_s = \eta\,C_e\,\omega_e$$

- [4] On divise par $\omega_s$, qui n'est pas nul :

  $$C_s = \eta\,C_e\,\frac{\omega_e}{\omega_s}$$

- [1] Le quotient des vitesses est le rapport $i$ :

  $$C_s = \eta\,i\,C_e$$

::::

**Conclusion.** Les rapports d'un train se multiplient. Le couple de sortie, en newtons-mètres, est le couple d'entrée multiplié par le rapport et par le rendement.

**Source.** [D. Rowell, *Linear Graph Modeling: Two-Port Energy Transducing Elements*, département de génie mécanique, MIT (en anglais), « The Gear Train », équations 17 et 18, sans pertes](https://web.mit.edu/2.151/www/Handouts/TwoPorts.pdf)

:::

## Vibration d'un élément tournant

Un point qui tourne à la vitesse angulaire $\omega$ sur un cercle de rayon $A$ a pour hauteur, au temps $t$ :

$$x(t) = A\sin(\omega t + \varphi)$$

$A$ est l'**amplitude**, $\varphi$ la **phase** (la position du point à $t = 0$), et $\omega = 2\pi f$, où $f$ est la fréquence en hertz (tours par seconde). Pour un arbre qui tourne à $N$ tr/min :

$$f_{\text{rot}} = \frac{N}{60}$$

Un engrenage produit une secousse à chaque dent qui entre en prise. La **fréquence d'engrènement** est le nombre de dents qui passent par seconde :

$$f_{\text{eng}} = \frac{N \times Z}{60}$$

**Ce que cela représente.**

- **Données.** Sur le dessin, un point qui tourne à $f = 100$ Hz sur un cercle de rayon $A$.
- **Méthode.** Il fait un tour en une période $T = 1/f$.
- **Résultat.** On obtient :

  $$T = \frac{1}{100} = 0{,}01 \text{ s} = 10 \text{ ms}$$

  La sinusoïde se répète toutes les 10 ms ; son point le plus haut est à la hauteur $A$.
- **Interprétation.** Un défaut qui revient une fois par tour, sur un arbre à $100 \times 60 = 6000$ tr/min, donne une vibration de 100 Hz.

::: demonstration De la rotation à la sinusoïde et aux fréquences

**Données.** Un point qui tourne à la vitesse angulaire constante $\omega$ sur un cercle de centre $O$ et de rayon $A$ ; à l'instant 0, son angle est $\varphi$. L'arbre tourne à $N$ tours par minute et porte une roue de $Z$ dents.

**On cherche.** La hauteur $x(t)$ du point, la fréquence de rotation et la fréquence d'engrènement.

**Raisonnement.** Démonstration directe : on lit la hauteur sur le cercle, puis on compte les tours et les dents par seconde.

**Étape 1, la hauteur du point.**

:::: calcul L'ordonnée d'un point qui tourne
- [3] À vitesse constante, l'angle à l'instant $t$ est l'angle de départ plus l'angle parcouru :

  $$\theta(t) = \omega t + \varphi$$

- [4] Sur le cercle de rayon 1, l'ordonnée du point à l'angle $\theta$ est $\sin\theta$. Sur le cercle de rayon $A$, elle est $A$ fois plus grande.
- [1] La hauteur du point :

  $$x(t) = A\sin(\omega t + \varphi)$$

::::

**Étape 2, les fréquences.**

:::: calcul Compter par seconde
- [3] L'arbre fait $N$ tours en 60 s, donc le nombre de tours par seconde est :

  $$f_{\text{rot}} = \frac{N}{60}$$

- [4] À chaque tour, les $Z$ dents passent une fois au point de contact : le nombre de dents par seconde est $Z$ fois plus grand.
- [1] La fréquence d'engrènement :

  $$f_{\text{eng}} = Z\,f_{\text{rot}} = \frac{N \times Z}{60}$$

::::

**Conclusion.** La hauteur d'un point qui tourne à vitesse constante est une sinusoïde d'amplitude $A$. Les fréquences de rotation et d'engrènement sont en hertz.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, troisième partie, argument : point du cercle à l'angle θ](https://exo7.emath.fr/cours/ch_complexes.pdf)

:::

## Courbe de Bézier cubique

Avec quatre points de contrôle $P_0$, $P_1$, $P_2$, $P_3$, le point de la courbe au paramètre $t$ (entre 0 et 1) est une **moyenne pondérée** des quatre points :

$$B(t) = (1-t)^3 P_0 + 3(1-t)^2 t\,P_1 + 3(1-t)\,t^2 P_2 + t^3 P_3$$

Les quatre poids sont positifs et leur somme vaut toujours 1, car c'est le développement de $\big((1-t) + t\big)^3 = 1$. En $t = 0$, tout le poids est sur $P_0$ ; en $t = 1$, tout est sur $P_3$.

**Ce que cela représente.**

- **Données.** L'arche $P_0(0 \,; 0)$, $P_1(10 \,; 30)$, $P_2(40 \,; 30)$, $P_3(50 \,; 0)$ et $t = 0{,}5$.
- **Méthode.** Panneau 1 : on coupe chaque côté du polygone en son milieu, puis on recommence jusqu'à n'avoir qu'un point, $B(0{,}5)$. Panneau 2 : en $t = 0{,}5$, les poids valent $\frac{1}{8}$, $\frac{3}{8}$, $\frac{3}{8}$, $\frac{1}{8}$.
- **Résultat.** Le calcul direct donne le même point :

  $$x = \tfrac{3}{8} \times 10 + \tfrac{3}{8} \times 40 + \tfrac{1}{8} \times 50 = 3{,}75 + 15 + 6{,}25 = 25$$

  Pour l'ordonnée, $P_0$ et $P_3$ ont $y = 0$ :

  $$y = \tfrac{3}{8} \times 30 + \tfrac{3}{8} \times 30 = 22{,}5$$

- **Interprétation.** La construction par milieux et la formule donnent le même point $(25 \,; 22{,}5)$.

![1. La construction de B(0,5) pour l'arche P0(0;0), P1(10;30), P2(40;30), P3(50;0) : milieux des côtés, puis milieux des milieux, jusqu'au point (25 ; 22,5) de la courbe. 2. Les quatre poids (1−t)³, 3(1−t)²t, 3(1−t)t², t³ en fonction de t : en t = 0,5, ils valent 1/8, 3/8, 3/8, 1/8](img/transmissions-bezier.svg)

::: demonstration Les extrémités et les tangentes de la courbe

**Données.** $B(t) = (1-t)^3 P_0 + 3(1-t)^2 t\,P_1 + 3(1-t)\,t^2 P_2 + t^3 P_3$, pour $t$ entre 0 et 1.

**On cherche.** Les points de départ et d'arrivée, puis la direction de la courbe en ces deux points.

**Raisonnement.** Démonstration directe : on calcule $B$ et sa dérivée en 0 et en 1.

**Étape 1, les extrémités.** En $t = 0$, les trois derniers poids sont nuls et le premier vaut 1, donc $B(0) = P_0$. En $t = 1$, seul le dernier poids n'est pas nul, donc $B(1) = P_3$.

**Étape 2, les tangentes.**

:::: calcul La dérivée en 0 et en 1
- [3] On dérive les quatre poids :

  $$-3(1-t)^2 \qquad 3(1-t)^2 - 6(1-t)t \qquad 6(1-t)t - 3t^2 \qquad 3t^2$$

- [4] En $t = 0$, ils valent $-3$, 3, 0 et 0. En $t = 1$, ils valent 0, 0, $-3$ et 3.
- [3] Le vecteur dérivé au départ est donc $-3P_0 + 3P_1$ :

  $$B'(0) = 3\,\overrightarrow{P_0P_1}$$

- [1] À l'arrivée, on obtient de même :

  $$B'(1) = 3\,\overrightarrow{P_2P_3}$$

::::

**Conclusion.** La courbe part de $P_0$ vers $P_1$ et arrive en $P_3$ en venant de $P_2$. Les points de la courbe ont l'unité des points de contrôle, par exemple le millimètre.

**Source.** [Daniel Perrin, *Les courbes de Bézier*, université Paris-Saclay, deuxième partie, théorème sur les extrémités et les tangentes](https://www.imo.universite-paris-saclay.fr/~perrin/CAPES/geometrie/BezierDP.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $Z$ | nombre de dents | pignon de 20 dents |
| $m$ | module : $d = mZ$ | module 2 mm |
| $i = Z_s / Z_e$ | rapport de réduction | réducteur de convoyeur, $i = 4$ |
| $\eta$ | rendement | 0,95 par étage |
| $f_{\text{rot}} = N/60$ | fréquence de rotation (Hz) | broche à 6000 tr/min : 100 Hz |
| $f_{\text{eng}} = NZ/60$ | fréquence d'engrènement (Hz) | signature d'un engrenage |
| $P_0 \dots P_3$ | points de contrôle | profil d'une poignée en CAO |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    R["Radians<br/>v = r ω"] --> N["Engrenages,<br/>vibrations"]
    C["Complexes<br/>eⁱᶿ"] --> N
    K["Courbes<br/>paramétrées"] --> N
    N --> T["Torseurs<br/>couples transmis"]
    N --> F["Fiabilité<br/>maintenance"]
```

Ce cours rassemble le fil :

- **[Radians](radians-cercle-trigo.md).** L'exercice des poulies contenait déjà la loi des engrenages : même vitesse au contact, donc des vitesses de rotation inversement proportionnelles aux rayons.
- **[Nombres complexes](nombres-complexes.md) et [formules d'addition](formules-addition.md).** Ils ont appris à écrire et à additionner des vibrations.
- **[Courbes paramétrées](../fil-2-geometrie-vecteurs/courbes-parametrees.md) (fil 2).** Elles ont donné le langage $x(t)$, $y(t)$ des courbes de Bézier.

Ce cours est un point d'arrivée du fil 3. Le couple transmis par un réducteur et les efforts sur les dents se calculent ensuite avec les [torseurs](../fil-2-geometrie-vecteurs/torseurs-statique.md) (fil 2). Les fréquences de vibration servent à la maintenance conditionnelle, qui alimente les études de [fiabilité](../fil-4-statistiques/fiabilite.md) (fil 4).

# Exemple travaillé

**Le réducteur de la table d'une fraiseuse.** Un moteur tourne à 960 tr/min et fournit un couple de 5 N·m. Le réducteur a deux étages : un pignon de 20 dents mène une roue de 60 dents, puis un pignon de 25 dents mène une roue de 75 dents.

On néglige les pertes. Quelle est la vitesse de sortie, et quel couple est disponible ?

**Étape 1, rapport de chaque étage.** Dents de sortie sur dents d'entrée :

$$i_1 = \frac{60}{20} = 3 \qquad i_2 = \frac{75}{25} = 3$$

**Étape 2, rapport total.** Les rapports se multiplient :

$$i = 3 \times 3 = 9$$

**Étape 3, vitesse de sortie.**

$$N_s = \frac{960}{9} \approx 106{,}7 \text{ tr/min}$$

**Étape 4, couple de sortie.** Sans pertes ($\eta = 1$) :

$$C_s = 9 \times 5 = 45 \text{ N·m}$$

**Étape 5, vérifier par la puissance.** En entrée,

$$\omega_e = \frac{2\pi \times 960}{60} \approx 100{,}5\text{ rad/s}$$

en sortie,

$$\omega_s = \frac{100{,}5}{9} \approx 11{,}17\text{ rad/s}$$

$$P_e = 5 \times 100{,}5 \approx 503 \text{ W} \qquad P_s = 45 \times 11{,}17 \approx 503 \text{ W} \;✓$$

![1. La vitesse de sortie Ns = 960 / i en fonction du rapport i, de 1 à 12 : ≈ 106,7 tr/min pour i = 9. 2. Le couple de sortie Cs = 5 i : 45 N·m pour i = 9](img/transmissions-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** La vitesse de sortie $N_s = 960/i$ est une **hyperbole** : elle chute vite pour les premiers rapports, puis de moins en moins ; $960/9 \approx 106{,}7$ tr/min.
- **Panneau 2.** Le couple $C_s = 5i$ est une **droite** : $5 \times 9 = 45$ N·m.
- **Interprétation.** Le produit des deux reste constant : c'est la puissance qui se conserve.

**Étape 6, interpréter.** Le réducteur transforme un moteur rapide et peu coupleux en un entraînement lent et puissant, adapté à une vis à billes de table. Avec un rendement réel de 0,97 par étage, le couple serait $45 \times 0{,}97^2 \approx 42{,}3$ N·m.

# Pièges classiques

> **Piège classique** : inverser le rapport de réduction.
>
> - **Copie fautive.** « Un pignon de 20 dents mène une roue de 60 dents, donc $i = 20/60$. »
> - **Diagnostic.** La sortie tournerait 3 fois plus vite que l'entrée. C'est l'inverse de la réalité.
> - **Correction.** $i = Z_s / Z_e = 60 / 20 = 3$. La roue qui a **le plus de dents tourne le plus lentement**.

> **Piège n°2** : additionner les rapports d'un train.
>
> - **Copie fautive.** « Deux étages de rapport 3 donnent $3 + 3 = 6$. »
> - **Diagnostic.** À 960 tr/min en entrée, on annoncerait 160 tr/min au lieu d'environ 106,7 tr/min.
> - **Correction.** Chaque étage divise la vitesse qu'il reçoit : $i = 3 \times 3 = 9$.

> **Piège n°3** : confondre hertz et radians par seconde.
>
> - **Copie fautive.** « À 6000 tr/min, $f = 100$ Hz, donc $x(t) = A\sin(100\,t)$. »
> - **Diagnostic.** La période serait $2\pi \approx 6{,}28$ fois trop longue.
> - **Correction.** Dans le sinus, on met $\omega = 2\pi f \approx 628$ rad/s.

> **Piège n°4** : oublier le rendement d'un étage.
>
> - **Copie fautive.** « Deux étages à 0,97 ont un rendement total de 0,97. »
> - **Diagnostic.** Le couple de sortie annoncé serait trop grand d'environ 3 %.
> - **Correction.** Les rendements se multiplient, comme les rapports : $0{,}97^2 \approx 0{,}94$.

> **Piège n°5** : croire que la courbe de Bézier passe par tous ses points de contrôle.
>
> - **Copie fautive.** « La courbe passe par $P_0$, $P_1$, $P_2$ et $P_3$. »
> - **Diagnostic.** En général, elle ne passe ni par $P_1$ ni par $P_2$ : ils l'attirent et donnent la direction des tangentes.
> - **Correction.** Elle passe par $P_0$ et $P_3$. Pour imposer un autre point de passage, on raccorde deux courbes en ce point.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un pignon et sa roue

**Difficulté : 1/5**

**Énoncé.** Un pignon de 18 dents engrène avec une roue de 54 dents. Les deux roues ont un module de 2 mm. Le moteur fait tourner le pignon à 1 500 tr/min.

1. Calculer les diamètres primitifs du pignon et de la roue.
2. En déduire l'entraxe, la distance entre les deux axes.
3. Calculer le rapport de réduction et la vitesse de la roue.

**Solution**

1. **Diamètres.** Avec $d = m\,Z$ : le pignon a un diamètre primitif de $2 \times 18 = 36$ mm, la roue de $2 \times 54 = 108$ mm.
2. **Entraxe.** Les cercles primitifs se touchent, donc l'entraxe est la somme des rayons : $18 + 54 = 72$ mm.
3. **Rapport et vitesse.** $i = 54 / 18 = 3$ : la roue tourne trois fois moins vite que le pignon, à $1\,500 / 3 = 500$ tr/min.

::: demonstration

**Données.** Pignon de $Z_e = 18$ dents, roue de $Z_s = 54$ dents, module $m = 2$ mm, vitesse du pignon $N_e = 1\,500$ tr/min.

**On cherche.** Les diamètres primitifs $d_e$ et $d_s$, l'entraxe $a$, le rapport $i$ et la vitesse $N_s$.

**Raisonnement.** Démonstration directe : on applique $d = m\,Z$, puis la loi des engrenages.

**Étape 1, les formules.** Le diamètre primitif vaut le module fois le nombre de dents :

$$d_e = m\,Z_e \qquad d_s = m\,Z_s$$

Les deux cercles primitifs sont tangents au point de contact. La distance des centres est donc la somme des rayons :

$$a = \frac{d_e + d_s}{2}$$

Le rapport de réduction est le quotient des nombres de dents, et il divise la vitesse :

$$i = \frac{Z_s}{Z_e} \qquad N_s = \frac{N_e}{i}$$

**Étape 2, la géométrie en nombres.** Les diamètres valent $2 \times 18 = 36$ mm et $2 \times 54 = 108$ mm. L'entraxe :

$$\frac{36 + 108}{2} = 72 \text{ mm}$$

**Étape 3, le rapport et la vitesse en nombres.** Le rapport :

$$\frac{54}{18} = 3$$

La vitesse de la roue :

$$\frac{1\,500}{3} = 500 \text{ tr/min}$$

**Conclusion.** Les diamètres primitifs valent 36 mm et 108 mm, l'entraxe 72 mm ; la roue tourne à 500 tr/min, avec $i = 3$.

:::

```python run
MODULE = 2           # mm
TEETH_PINION = 18
TEETH_WHEEL = 54
SPEED_PINION = 1500  # rpm


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")

d_pinion = MODULE * TEETH_PINION
d_wheel = MODULE * TEETH_WHEEL
center_distance = (d_pinion + d_wheel) / 2
ratio = TEETH_WHEEL / TEETH_PINION
speed_wheel = SPEED_PINION / ratio
print(f"diamètres primitifs : {fr(d_pinion)} mm et {fr(d_wheel)} mm")
print(f"entraxe : {fr(center_distance)} mm")
print(f"i = {fr(ratio)} ; vitesse de la roue : {fr(speed_wheel)} tr/min")
```

![Exercice 1 : pignon de 18 dents et roue de 54 dents, module 2 mm, à l'échelle ; diamètres primitifs Ø 36 mm et Ø 108 mm (cercles en tirets), tangents au point de contact ; entraxe 72 mm ; le pignon tourne à 1 500 tr/min, la roue à 500 tr/min ; i = 54 / 18 = 3](img/transmissions-pignon-roue.svg)

**Sur le graphe.**

- **Cercles en tirets.** Ce sont les cercles primitifs, de 36 mm et 108 mm : ils se touchent en un seul point.
- **Entraxe.** La cote de 72 mm relie les deux centres : c'est $18 + 54$, la somme des rayons.
- **Interprétation.** La roue a trois fois plus de dents que le pignon : elle fait un tour quand le pignon en fait trois.

## Exercice 2 — Le réducteur d'un convoyeur

**Difficulté : 2/5**

Un moteur tourne à 1450 tr/min avec un couple de 4 N·m. Il entraîne un réducteur à un étage, pignon de 17 dents et roue de 68 dents, de rendement 0,95. La roue de sortie entraîne le tapis par un tambour de diamètre 200 mm.

1. Calculer le rapport de réduction et la vitesse de sortie.
2. Calculer le couple de sortie, et vérifier par la puissance.
3. Calculer la vitesse du tapis.
4. Quelles fréquences doit-on retrouver dans les mesures d'un capteur de vibration posé sur le réducteur ?

**Solution**

1. **Rapport et vitesse.**

   $$i = \frac{68}{17} = 4 \qquad N_s = \frac{1450}{4} = 362{,}5 \text{ tr/min}$$

   Un engrenage ne glisse pas : le rendement réduit le couple, pas la vitesse.

2. **Couple.**

   $$C_s = 0{,}95 \times 4 \times 4 = 15{,}2 \text{ N·m}$$

   Vérification :

   $$\omega_e = \frac{2\pi \times 1450}{60} \approx 151{,}8\text{ rad/s}$$

   et

   $$\omega_s = \frac{151{,}8}{4} \approx 37{,}96\text{ rad/s}$$

   $$P_e = 4 \times 151{,}8 \approx 607 \text{ W} \qquad P_s = 15{,}2 \times 37{,}96 \approx 577 \text{ W}$$

   et $0{,}95 \times 607 \approx 577$ ✓ : l'écart de 30 W est la perte de 5 %, qui chauffe le réducteur.

3. **Vitesse du tapis.** C'est la vitesse périphérique du tambour, de rayon 0,1 m :

   $$v = \frac{\pi \, d \, N}{60} = \frac{\pi \times 0{,}2 \times 362{,}5}{60} \approx 3{,}80 \text{ m/s}$$

4. **Fréquences attendues.** Les deux arbres et l'engrènement :

   $$f_{\text{moteur}} = \frac{1450}{60} \approx 24{,}2 \text{ Hz} \qquad f_{\text{sortie}} = \frac{362{,}5}{60} \approx 6{,}04 \text{ Hz}$$

   $$f_{\text{eng}} = \frac{1450 \times 17}{60} \approx 410{,}8 \text{ Hz}$$

   Côté roue,

   $$\frac{362{,}5 \times 68}{60} \approx 410{,}8\text{ Hz}$$

   **la même valeur**, car les deux roues échangent le même nombre de dents par seconde. C'est un bon moyen de vérifier son calcul.

::: demonstration

**Données.** $N_e = 1450$ tr/min ; $C_e = 4$ N·m ; $Z_e = 17$ dents ; $Z_s = 68$ dents ; rendement $\eta = 0{,}95$ ; tambour de diamètre $d = 0{,}200$ m.

**On cherche.** Le rapport de réduction $i$, la vitesse $N_s$, le couple $C_s$, la vitesse $v$ du tapis et les fréquences du spectre.

**Raisonnement.** Démonstration directe : le rapport des nombres de dents donne la vitesse de sortie, d'où le couple, la vitesse du tapis et les fréquences.

**Étape 1, les formules du réducteur.** Les cercles primitifs roulent sans glisser, et la sortie tourne $i$ fois moins vite que l'entrée :

$$i = \frac{Z_s}{Z_e} \qquad N_s = \frac{N_e}{i}$$

La puissance de sortie vaut $\eta$ fois la puissance d'entrée, $C_s\,\omega_s = \eta\,C_e\,\omega_e$, et $\omega_e = i\,\omega_s$, donc :

$$C_s = \eta \, i \, C_e$$

**Étape 2, les formules du tapis et des fréquences.** La vitesse du tapis est la vitesse périphérique du tambour :

$$v = \frac{\pi \, d \, N_s}{60}$$

Une fréquence de rotation en hertz est le nombre de tours par seconde, et la fréquence d'engrènement le nombre de dents en prise par seconde :

$$f_e = \frac{N_e}{60} \qquad f_s = \frac{N_s}{60} \qquad f_{\text{eng}} = f_e \times Z_e$$

**Étape 3, le réducteur en nombres.** Le rapport vaut $68 / 17 = 4$. La vitesse de sortie :

$$\frac{1450}{4} = 362{,}5 \text{ tr/min}$$

Le couple de sortie :

$$0{,}95 \times 4 \times 4 = 15{,}2 \text{ N·m}$$

**Étape 4, le tapis et les fréquences en nombres.** La vitesse du tapis, avec le diamètre en mètres :

$$\frac{\pi \times 0{,}200 \times 362{,}5}{60} \approx 3{,}80 \text{ m/s}$$

Les fréquences de rotation, en entrée puis en sortie :

$$\frac{1450}{60} \approx 24{,}2 \text{ Hz} \qquad \frac{362{,}5}{60} \approx 6{,}04 \text{ Hz}$$

La fréquence d'engrènement :

$$\frac{1450 \times 17}{60} \approx 410{,}8 \text{ Hz}$$

**Conclusion.** $i = 4$, $N_s = 362{,}5$ tr/min, $C_s = 15{,}2$ N·m et $v \approx 3{,}80$ m/s. Le spectre doit montrer des raies à ≈ 6,04 Hz, ≈ 24,2 Hz et ≈ 410,8 Hz.

:::

```python run
from math import pi

SPEED_IN = 1450         # rpm
TORQUE_IN = 4           # N·m
TEETH_PINION, TEETH_WHEEL = 17, 68
EFFICIENCY = 0.95
DRUM_DIAMETER = 0.200   # m


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


ratio = TEETH_WHEEL / TEETH_PINION
speed_out = SPEED_IN / ratio
torque_out = EFFICIENCY * ratio * TORQUE_IN
power_in = TORQUE_IN * 2 * pi * SPEED_IN / 60
power_out = torque_out * 2 * pi * speed_out / 60
belt_speed = pi * DRUM_DIAMETER * speed_out / 60
f_in, f_out = SPEED_IN / 60, speed_out / 60
print(f"i = {fr(ratio, 0)} ; Ns = {fr(speed_out)} tr/min")
print(f"Cs = {fr(torque_out)} N·m ; tapis : {fr(belt_speed, 2)} m/s")
print(f"Pe = {fr(power_in, 0)} W ; Ps = {fr(power_out, 0)} W")
print(f"rotation : {fr(f_out, 2)} Hz et {fr(f_in)} Hz")
print(f"engrènement : {fr(f_in * TEETH_PINION)} Hz")
```

![Le spectre attendu du réducteur : trois raies, à ≈ 6,04 Hz (arbre de sortie), ≈ 24,2 Hz (arbre moteur) et ≈ 410,8 Hz (engrènement)](img/transmissions-graphe-ex1.svg)

**Sur le graphe.**

- **Spectre.** Il range les vibrations par fréquence.
- **Raies.** Arbre de sortie $f_s \approx 6{,}04$ Hz, arbre moteur $f_e \approx 24{,}2$ Hz, engrènement $f_{\text{eng}} \approx 410{,}8$ Hz, loin à droite.
- **Hauteurs.** Elles dépendent de l'état de la machine et ne se calculent pas ici ; seules les **positions** sont prévues.
- **Interprétation.** Le technicien compare ce spectre prévu au spectre mesuré : une raie qui grandit au fil des mois signale la pièce qui s'use.

## Exercice 3 — Le profil d'une poignée (Bézier)

**Difficulté : 3/5**

Le profil d'une poignée est une courbe de Bézier cubique de points de contrôle $P_0(0 \,; 0)$, $P_1(20 \,; 0)$, $P_2(20 \,; 30)$ et $P_3(50 \,; 30)$, en mm.

1. Calculer le point de la courbe pour $t = 0{,}5$.
2. Calculer le point pour $t = 0{,}25$.
3. Dans quelle direction la courbe part-elle de $P_0$, et dans quelle direction arrive-t-elle en $P_3$ ?

**Solution**

1. **En $t = 0{,}5$.** Les poids valent $(1-t)^3 = \frac{1}{8}$, $3(1-t)^2 t = \frac{3}{8}$, $3(1-t)t^2 = \frac{3}{8}$ et $t^3 = \frac{1}{8}$ :

   $$x = \tfrac{1}{8} \times 0 + \tfrac{3}{8} \times 20 + \tfrac{3}{8} \times 20 + \tfrac{1}{8} \times 50 = 7{,}5 + 7{,}5 + 6{,}25 = 21{,}25$$

   $$y = \tfrac{3}{8} \times 30 + \tfrac{1}{8} \times 30 = 11{,}25 + 3{,}75 = 15$$

   Le point est $(21{,}25 \,; 15)$.

2. **En $t = 0{,}25$.** Les poids valent $0{,}75^3 = \frac{27}{64}$, $3 \times 0{,}75^2 \times 0{,}25 = \frac{27}{64}$, $3 \times 0{,}75 \times 0{,}25^2 = \frac{9}{64}$ et $0{,}25^3 = \frac{1}{64}$ :

   $$x = \frac{27 \times 20 + 9 \times 20 + 1 \times 50}{64} = \frac{770}{64} \approx 12{,}03$$

   $$y = \frac{9 \times 30 + 1 \times 30}{64} = \frac{300}{64} \approx 4{,}69$$

   Vérification : la somme des poids fait

   $$\frac{27 + 27 + 9 + 1}{64} = 1 \;✓$$

3. **Directions de départ et d'arrivée.** La courbe part de $P_0$ vers $P_1$, donc **horizontalement**, vers la droite. Elle arrive en $P_3$ en venant de $P_2$, donc horizontalement aussi. Les points $P_1$ et $P_2$ fixent les tangentes aux extrémités : c'est ainsi qu'on raccorde deux morceaux de profil sans cassure en CAO.

::: demonstration

**Données.** $P_0(0\,;\,0)$, $P_1(20\,;\,0)$, $P_2(20\,;\,30)$, $P_3(50\,;\,30)$ en mm.

**On cherche.** Les points $B(0{,}5)$ et $B(0{,}25)$, puis les tangentes aux extrémités.

**Raisonnement.** Démonstration directe : on applique la définition de la courbe de Bézier pour chaque valeur de $t$, puis sa dérivée aux extrémités.

**Étape 1, les formules.**

:::: calcul La courbe et ses tangentes
- [3] La courbe de Bézier cubique est définie, pour $t \in [0\,;\,1]$, par :

  $$B(t) = (1-t)^3 P_0 + 3(1-t)^2 t \, P_1 + 3(1-t) t^2 \, P_2 + t^3 P_3$$

- [4] La même formule s'applique aux abscisses, puis aux ordonnées.
- [3] La dérivée donne la direction au départ :

  $$B'(0) = 3\,\overrightarrow{P_0P_1}$$

- [1] Et la direction à l'arrivée :

  $$B'(1) = 3\,\overrightarrow{P_2P_3}$$

::::

**Étape 2, $t = 0{,}5$.** Les poids valent $\frac{1}{8}$, $\frac{3}{8}$, $\frac{3}{8}$ et $\frac{1}{8}$. L'abscisse :

$$\frac{0 + 3 \times 20 + 3 \times 20 + 50}{8} = \frac{170}{8} = 21{,}25$$

Même calcul avec les ordonnées :

$$\frac{0 + 0 + 3 \times 30 + 30}{8} = \frac{120}{8} = 15$$

**Étape 3, $t = 0{,}25$.** Les poids valent $\frac{27}{64}$, $\frac{27}{64}$, $\frac{9}{64}$ et $\frac{1}{64}$. L'abscisse :

$$\frac{27 \times 20 + 9 \times 20 + 50}{64} = \frac{770}{64} \approx 12{,}03$$

Même calcul avec les ordonnées :

$$\frac{9 \times 30 + 30}{64} = \frac{300}{64} \approx 4{,}69$$

**Étape 4, les tangentes.** De $P_0$ à $P_1$, l'ordonnée ne change pas ; de $P_2$ à $P_3$ non plus. Les deux vecteurs sont horizontaux, de longueurs 20 mm et 30 mm.

**Conclusion.** $B(0{,}5) = (21{,}25\,;\,15)$, $B(0{,}25) \approx (12{,}03\,;\,4{,}69)$, en mm, et la courbe part et arrive horizontalement.

:::

```python run
P = [(0, 0), (20, 0), (20, 30), (50, 30)]

def bezier(t):
    w = [(1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t**2, t**3]
    return tuple(sum(wk * pk[c] for wk, pk in zip(w, P)) for c in (0, 1))

for t in (0.5, 0.25):
    x, y = bezier(t)
    print(f"B({t}) = ({x:.2f} ; {y:.2f})".replace(".", ","))
```

![La courbe de Bézier exacte de points de contrôle P0(0;0), P1(20;0), P2(20;30), P3(50;30), avec son polygone de contrôle ; les points t = 0,25 (≈ 12,03 ; ≈ 4,69) et t = 0,5 (21,25 ; 15)](img/transmissions-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe.** Elle est tracée à partir de $B(t)$, pour $0 \leq t \leq 1$. Elle est tirée vers $P_1$ et $P_2$, sans passer par eux.
- **Points calculés.** $B(0{,}25) \approx (12{,}03 \,; 4{,}69)$ et $B(0{,}5) = (21{,}25 \,; 15)$ sont sur la courbe.
- **Interprétation.** Les tangentes en $P_0$ et en $P_3$ sont horizontales, comme le prévoient $B'(0) = 3\,\overrightarrow{P_0P_1}$ et $B'(1) = 3\,\overrightarrow{P_2P_3}$.

## Exercice 4 — Un réducteur à deux étages

**Difficulté : 3/5**

**Énoncé.** Un moteur tourne à 1 440 tr/min avec un couple de 10 N·m. Il entraîne un réducteur à deux étages. Le premier étage mène une roue de 68 dents par un pignon de 17 dents. Le second mène une roue de 60 dents par un pignon de 20 dents. Chaque étage a un rendement de 0,97.

1. Calculer le rapport de chaque étage, puis le rapport total.
2. Calculer la vitesse et le couple de l'arbre intermédiaire, puis de l'arbre de sortie.
3. Calculer les puissances d'entrée et de sortie. Combien de watts le réducteur perd-il ?

**Solution**

1. **Rapports.** $i_1 = 68 / 17 = 4$ et $i_2 = 60 / 20 = 3$ : le rapport total vaut $i = 4 \times 3 = 12$.
2. **Arbre intermédiaire.** Il tourne à $1\,440 / 4 = 360$ tr/min, avec un couple de $0{,}97 \times 4 \times 10 = 38{,}8$ N·m. **Sortie.** Elle tourne à $360 / 3 = 120$ tr/min, avec $0{,}97 \times 3 \times 38{,}8 \approx 112{,}9$ N·m.
3. **Puissances.** $P_e \approx 1\,508$ W et $P_s \approx 1\,419$ W : le réducteur perd environ 89 W, qui le chauffent.

::: demonstration

**Données.** $N_e = 1\,440$ tr/min ; $C_e = 10$ N·m ; étage 1 : 17 dents → 68 dents ; étage 2 : 20 dents → 60 dents ; rendement $\eta = 0{,}97$ par étage.

**On cherche.** Les rapports $i_1$, $i_2$ et $i$, les vitesses et couples des arbres, les puissances $P_e$ et $P_s$.

**Raisonnement.** Démonstration directe : on applique la loi d'un étage deux fois de suite, la sortie du premier étage étant l'entrée du second.

**Étape 1, les rapports.** Chaque rapport est un quotient de nombres de dents, et les rapports d'un train se multiplient :

$$i_1 = \frac{68}{17} = 4 \qquad i_2 = \frac{60}{20} = 3 \qquad i = i_1 \times i_2 = 12$$

**Étape 2, l'arbre intermédiaire.** On applique $N_s = N_e / i$ et $C_s = \eta \, i \, C_e$ au premier étage :

$$N_1 = \frac{1\,440}{4} = 360 \text{ tr/min} \qquad C_1 = 0{,}97 \times 4 \times 10 = 38{,}8 \text{ N·m}$$

**Étape 3, l'arbre de sortie.** Le second étage reçoit $N_1$ et $C_1$ :

$$N_s = \frac{360}{3} = 120 \text{ tr/min} \qquad C_s = 0{,}97 \times 3 \times 38{,}8 \approx 112{,}9 \text{ N·m}$$

**Étape 4, les puissances.** On calcule $P = C\,\omega$, avec $\omega = 2\pi N / 60$ en rad/s :

$$P_e = 10 \times \frac{2\pi \times 1\,440}{60} \approx 1\,508 \text{ W} \qquad P_s = 112{,}9 \times \frac{2\pi \times 120}{60} \approx 1\,419 \text{ W}$$

Contrôle : $0{,}97^2 = 0{,}9409$ et $0{,}9409 \times 1\,508 \approx 1\,419$ W. La perte vaut $1\,508 - 1\,419 = 89$ W.

**Conclusion.** $i = 12$. L'arbre intermédiaire tourne à 360 tr/min avec 38,8 N·m, la sortie à 120 tr/min avec environ 112,9 N·m. Le réducteur perd environ 89 W.

:::

```python run
from math import pi

SPEED_IN = 1440      # rpm
TORQUE_IN = 10       # N·m
STAGES = [(17, 68), (20, 60)]  # (pinion teeth, wheel teeth)
EFFICIENCY = 0.97    # per stage


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def power(torque, speed):
    return torque * 2 * pi * speed / 60

speed, torque, total_ratio = SPEED_IN, TORQUE_IN, 1
for pinion, wheel in STAGES:
    ratio = wheel / pinion
    total_ratio *= ratio
    speed = speed / ratio
    torque = EFFICIENCY * ratio * torque
    print(f"étage {pinion} → {wheel} : i = {fr(ratio, 0)}")
    print(f"  arbre : {fr(speed, 0)} tr/min, {fr(torque)} N·m")
p_in = power(TORQUE_IN, SPEED_IN)
p_out = power(torque, speed)
print(f"i = {fr(total_ratio, 0)} ; perte ≈ {fr(p_in - p_out, 0)} W")
print(f"Pe ≈ {fr(p_in, 0)} W ; Ps ≈ {fr(p_out, 0)} W")
```

![Exercice 4 : réducteur à deux étages (schéma) ; moteur 1 440 tr/min et 10 N·m ; étage 1 : 17 dents → 68 dents (i₁ = 68 / 17 = 4), arbre intermédiaire à 360 tr/min et ≈ 38,8 N·m ; étage 2 : 20 dents → 60 dents (i₂ = 60 / 20 = 3) ; sortie à 120 tr/min et ≈ 112,9 N·m ; η = 0,97² = 0,9409 ; Pe ≈ 1 508 W, Ps ≈ 1 419 W](img/transmissions-train-12.svg)

**Sur le graphe.**

- **Arbres.** Chaque arbre porte sa vitesse au-dessus et son couple en dessous : la vitesse baisse d'un arbre à l'autre, le couple monte.
- **Rendement.** Les deux étages se suivent, donc les rendements se multiplient : $0{,}97^2 = 0{,}9409$.
- **Interprétation.** La puissance baisse à peine, de 1 508 W à 1 419 W : un réducteur échange de la vitesse contre du couple, il ne crée pas d'énergie.

## Exercice 5 — Deux moteurs qui battent

**Difficulté : 4/5**

**Énoncé.** Deux moteurs voisins sont fixés sur le même bâti. L'un tourne à 1 480 tr/min, l'autre à 1 500 tr/min. Chacun fait vibrer le bâti avec une amplitude de 1 µm, à sa fréquence de rotation.

Le technicien entend un bruit qui gonfle puis s'éteint, régulièrement. On modélise la vibration du bâti, en µm, par $x(t) = \sin(2\pi f_1 t) + \sin(2\pi f_2 t)$. On rappelle la formule qui change une somme de deux sinus en produit :

$$\sin p + \sin q = 2 \sin\left(\frac{p + q}{2}\right) \cos\left(\frac{p - q}{2}\right)$$

1. Calculer les fréquences $f_1$ et $f_2$ des deux moteurs, en hertz.
2. Avec cette formule, écrire $x(t)$ sous forme d'un produit.
3. En déduire l'amplitude maximale de la vibration et la durée entre deux silences, les instants où la vibration s'éteint.
4. Ce bruit signale-t-il un défaut ?

**Solution**

1. **Fréquences.** $f_1 = 1\,480 / 60 \approx 24{,}67$ Hz et $f_2 = 1\,500 / 60 = 25$ Hz.
2. **Produit.** $x(t) = 2 \sin\big(\pi (f_1 + f_2) t\big) \cos\big(\pi (f_2 - f_1) t\big)$ : une vibration rapide, vers 24,83 Hz, multipliée par une enveloppe lente.
3. **Battement.** L'enveloppe monte jusqu'à 2 µm. Elle s'annule toutes les $1 / (f_2 - f_1) = 3$ s : c'est un **battement** de fréquence $f_2 - f_1 \approx 0{,}333$ Hz.
4. **Diagnostic.** Non : chaque moteur vibre normalement. Les deux vibrations s'ajoutent quand elles sont en phase et s'annulent quand elles sont en opposition.

::: demonstration

**Données.** $N_1 = 1\,480$ tr/min ; $N_2 = 1\,500$ tr/min ; amplitude 1 µm par moteur ; $x(t) = \sin(2\pi f_1 t) + \sin(2\pi f_2 t)$.

**On cherche.** $f_1$ et $f_2$, une écriture de $x(t)$ en produit, l'amplitude maximale et la durée entre deux silences.

**Raisonnement.** Démonstration directe : on transforme la somme en produit, puis on lit l'enveloppe.

**Étape 1, la somme écrite en produit.**

:::: calcul De la somme au produit
- [3] On pose $p = 2\pi f_1 t$ et $q = 2\pi f_2 t$. La formule de la somme de deux sinus donne :

  $$\sin p + \sin q = 2\cos\left(\frac{p - q}{2}\right)\sin\left(\frac{p + q}{2}\right)$$

- [4] La demi-somme vaut $\pi(f_1 + f_2)t$ et la demi-différence $-\pi(f_2 - f_1)t$. Le cosinus est pair : le signe moins disparaît.
- [1] La vibration totale :

  $$x(t) = 2 \cos\big(\pi (f_2 - f_1) t\big) \times \sin\big(\pi (f_1 + f_2) t\big)$$

::::

**Étape 2, les silences.** Le sinus oscille vite entre $-1$ et 1. Le cosinus varie lentement : il fixe l'amplitude, au plus 2 fois celle d'un moteur.

:::: calcul La durée entre deux annulations
- [3] Le cosinus s'annule, pour $k$ entier, quand :

  $$\pi (f_2 - f_1) t = \frac{\pi}{2} + k\pi$$

- [4] On divise par $\pi(f_2 - f_1)$, qui n'est pas nul :

  $$t = \frac{1}{2(f_2 - f_1)} + \frac{k}{f_2 - f_1}$$

- [1] Deux annulations qui se suivent sont séparées de :

  $$\Delta t = \frac{1}{f_2 - f_1}$$

::::

**Étape 3, les fréquences en nombres.** Une fréquence en hertz est un nombre de tours par seconde :

$$\frac{1\,480}{60} \approx 24{,}67 \text{ Hz} \qquad \frac{1\,500}{60} = 25 \text{ Hz}$$

Le sinus rapide oscille à la moyenne des deux, environ 24,83 Hz.

**Étape 4, les silences en nombres.** L'écart des fréquences vaut $20 / 60$ Hz, soit environ 0,333 Hz. La durée entre deux silences :

$$\frac{60}{20} = 3 \text{ s}$$

Le premier silence arrive à la moitié de cette durée, 1,5 s.

**Conclusion.** $x(t) = 2 \cos\big(\pi (f_2 - f_1) t\big) \sin\big(\pi (f_1 + f_2) t\big)$ : la vibration atteint 2 µm et s'éteint toutes les 3 s. C'est un battement, pas un défaut.

:::

```python run
from math import sin, cos, pi

SPEED_1, SPEED_2 = 1480, 1500   # rpm
AMPLITUDE = 1                    # µm per motor


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")

f_1, f_2 = SPEED_1 / 60, SPEED_2 / 60
beat = f_2 - f_1
print(f"f1 ≈ {fr(f_1)} Hz ; f2 = {fr(f_2)} Hz ; battement ≈ {fr(beat, 3)} Hz")
print(f"silence toutes les {fr(1 / beat, 1)} s")
print(f"amplitude maximale : {fr(2 * AMPLITUDE, 0)} µm")
t = 0.37  # s, any instant
total = AMPLITUDE * (sin(2 * pi * f_1 * t) + sin(2 * pi * f_2 * t))
product = 2 * AMPLITUDE * cos(pi * beat * t) * sin(pi * (f_1 + f_2) * t)
verdict = "oui" if abs(total - product) < 1e-12 else "non"
print(f"somme et produit égaux à t = {fr(t)} s : {verdict}")
```

![Exercice 5 : vibration x(t) du bâti, en µm, sur 6 s ; l'enveloppe orange monte à 2 µm puis s'annule à t = 1,5 s et 4,5 s ; 3 s entre deux silences : c'est un battement](img/transmissions-battement.svg)

**Sur le graphe.**

- **Courbe bleue.** La somme des deux vibrations, tracée à partir de sa formule : ses oscillations rapides, vers 25 Hz, forment un ruban serré.
- **Enveloppe orange.** Les courbes $\pm 2 \cos\big(\pi (f_2 - f_1) t\big)$ encadrent le ruban : il est le plus large à 0, 3 et 6 s, nul à 1,5 et 4,5 s.
- **Interprétation.** Le « wouah-wouah » toutes les 3 s vient de deux moteurs presque synchrones. Il disparaît si l'on arrête l'un des deux.

## Exercice 6 — Un pic de vibration sur une broche

**Difficulté : 4/5**

**Énoncé.** Sur un centre d'usinage, la broche tourne à 6000 tr/min. Elle est entraînée par un engrenage multiplicateur : une roue de 90 dents, sur l'arbre moteur, mène un pignon de 30 dents calé sur la broche. Un accéléromètre posé sur le palier de broche montre un pic net à 500 Hz pendant l'usinage. La fraise montée a 5 dents.

![1. La broche, son pignon de 30 dents mené par une roue de 90 dents, la fraise à 5 dents et l'accéléromètre sur le palier. 2. Les fréquences à comparer au pic de 500 Hz : rotation 100 Hz, passage des dents de la fraise 500 Hz, engrènement 3000 Hz](img/transmissions-broche.svg)

1. Calculer la fréquence de rotation de la broche.
2. Calculer la fréquence d'engrènement.
3. D'où vient le pic à 500 Hz ? Est-il normal, et que faut-il surveiller ?

**Solution**

1. **Fréquence de rotation.**

   $$f_{\text{rot}} = \frac{6000}{60} = 100 \text{ Hz}$$

2. **Fréquence d'engrènement.** Le pignon a 30 dents :

   $$f_{\text{eng}} = 100 \times 30 = 3000 \text{ Hz}$$

   Côté roue, sur l'arbre moteur : elle tourne trois fois moins vite que le pignon, à

   $$\frac{100}{3} \approx 33{,}3\text{ Hz}$$

   et

   $$\frac{100}{3} \times 90 = 3000 \text{ Hz}$$

   L'engrenage n'explique pas un pic à 500 Hz.

3. **Origine du pic.** On cherche un multiple de la fréquence de rotation :

   $$\frac{500}{100} = 5$$

   Le phénomène se répète **5 fois par tour** de broche. La fraise a justement 5 dents : chaque dent qui attaque la matière donne un choc. La fréquence de passage des dents vaut $5 \times 100 = 500$ Hz. **Le pic est normal pendant la coupe.**

   Ce qu'il faut surveiller :

   - **Amplitude du pic.** S'il grandit à conditions de coupe égales, une dent s'use ou s'ébrèche, ou la fraise a du faux-rond (elle tourne un peu décentrée).
   - **Broche à vide.** Si le pic reste sans usinage, il ne vient pas de la coupe : chercher un défaut répété 5 fois sur l'arbre.
   - **Comparaison.** Un balourd, une masse mal répartie autour de l'axe, donne surtout une raie à $1 \times f_{\text{rot}} = 100$ Hz, un désalignement à $2 \times f_{\text{rot}} = 200$ Hz.

   Pour voir l'effet sur le signal, on prend un modèle simple, en unités arbitraires : une vibration de rotation d'amplitude 1 et une vibration de passage des dents d'amplitude 0,4,

   $$x(t) = \sin(2\pi \times 100\,t) + 0{,}4\sin(2\pi \times 500\,t)$$

::: demonstration

**Données.** Broche à $N = 6000$ tr/min ; pignon de broche $Z_p = 30$ dents, mené par une roue de $Z_r = 90$ dents ; fraise à $z = 5$ dents ; pic mesuré à 500 Hz.

**On cherche.** Les fréquences de rotation, d'engrènement et de passage des dents, puis l'origine du pic.

**Raisonnement.** Démonstration directe : on calcule les trois fréquences possibles, puis on compare le pic mesuré à chacune.

**Étape 1, les formules.** La fréquence de rotation de la broche est le nombre de tours par seconde :

$$f_{\text{rot}} = \frac{N}{60}$$

Le pignon fait passer $Z_p$ dents par tour :

$$f_{\text{eng}} = Z_p \, f_{\text{rot}}$$

Chaque dent de la fraise attaque la matière une fois par tour :

$$f_{\text{dents}} = z \, f_{\text{rot}}$$

La roue tourne $Z_r / Z_p$ fois moins vite que le pignon :

$$f_{\text{roue}} = \frac{Z_p}{Z_r} \, f_{\text{rot}}$$

**Étape 2, la rotation en nombres.**

$$\frac{6000}{60} = 100 \text{ Hz}$$

**Étape 3, l'engrènement en nombres.** Du côté du pignon :

$$30 \times 100 = 3000 \text{ Hz}$$

Contrôle du côté de la roue, qui tourne à $100 / 3$ Hz :

$$90 \times \frac{100}{3} = 3000 \text{ Hz}$$

**Étape 4, le passage des dents de la fraise en nombres.**

$$5 \times 100 = 500 \text{ Hz}$$

**Étape 5, la comparaison.** Le pic mesuré, 500 Hz, est la fréquence de passage des dents de la fraise. Il est loin de 3000 Hz, la fréquence d'engrènement.

**Conclusion.** Le pic à 500 Hz est la fréquence de passage des dents de la fraise. Il est normal pendant la coupe. C'est son amplitude qu'il faut suivre dans le temps.

:::

```python run
SPEED = 6000        # rpm
TEETH_PINION, TEETH_WHEEL = 30, 90
CUTTER_TEETH = 5
PEAK = 500          # measured, in Hz

f_rotation = SPEED / 60
f_wheel = f_rotation * TEETH_PINION / TEETH_WHEEL
f_mesh = TEETH_PINION * f_rotation
f_cutter = CUTTER_TEETH * f_rotation
print(f"rotation : {f_rotation:.0f} Hz")
print(f"engrènement, côté pignon : {f_mesh:.0f} Hz")
print(f"engrènement, côté roue : {TEETH_WHEEL * f_wheel:.0f} Hz")
print(f"passage des dents de la fraise : {f_cutter:.0f} Hz")
print(f"pic / rotation = {PEAK / f_rotation:.0f}")
```

![1. Le signal x(t) = sin(2π·100 t) + 0,4 sin(2π·500 t) sur 20 ms, soit deux tours de broche : une grande ondulation par tour, avec 5 petites bosses par tour. 2. Le spectre : une raie à 100 Hz (hauteur 1), une raie à 500 Hz (hauteur 0,4), et la position de l'engrènement à 3000 Hz, sans raie](img/transmissions-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** La grande ondulation dure un tour de broche, $T = 1/100$ s, soit 10 ms. Par-dessus, on compte **5 petites bosses par tour**, une par dent : c'est la vibration à 500 Hz.
- **Panneau 2.** Le spectre décompose le signal en deux sinusoïdes : une raie de hauteur 1 à 100 Hz et une de hauteur 0,4 à 500 Hz.
- **Interprétation.** Sur un signal réel, l'œil ne sépare pas les bosses ; le spectre les range proprement, d'où son usage en maintenance.

**Décision : on continue l'usinage et on suit la hauteur du pic. En maintenance, on divise un pic par la fréquence de rotation ; le nombre obtenu aide à trouver la pièce qui vibre.**

## Exercice 7 — Isoler un ventilateur qui fait trembler l'atelier (exercice pivot : maintenance)

**Difficulté : 5/5**

**Énoncé.** Un groupe moto-ventilateur aspire les fumées d'un poste de soudage. Le moteur tourne à 1 450 tr/min et entraîne le ventilateur par une courroie, d'une poulie de Ø 100 mm vers une poulie de Ø 160 mm. Les deux machines sont fixées sur un châssis.

L'ensemble pèse 120 kg et repose sur quatre plots élastiques, de raideur totale $k = 1{,}2 \times 10^6$ N/m.

Depuis le changement de ventilateur, le sol de l'atelier tremble. Le balourd du ventilateur secoue le châssis à la fréquence de rotation du ventilateur. On modélise le châssis par une masse $m$ sur un ressort $k$, sans amortissement. La force transmise au sol est celle de la secousse multipliée par le **facteur d'amplification**, qu'on admet :

$$T = \frac{1}{|1 - r^2|} \qquad \text{avec } r = \frac{f}{f_0}$$

Ici $f$ est la fréquence de la secousse et $f_0$ la fréquence propre du châssis sur ses plots.

![Exercice 7, le groupe moto-ventilateur (schéma) : moteur à 1 450 tr/min, poulie motrice Ø 100, courroie, poulie du ventilateur Ø 160, soit 906,25 tr/min et ≈ 15,10 Hz ; châssis : 120 kg, posé sur quatre plots élastiques (plots : raideur totale k)](img/transmissions-ventilateur.svg)

**Rappel.** Les [équations différentielles](../fil-1-linearite/equations-differentielles.md) du second ordre : pour $a\,y'' + c\,y = 0$, on cherche $y = e^{st}$, et $s$ doit vérifier l'équation caractéristique $a\,s^2 + c = 0$.

**Rappel.** Les [polynômes à racines complexes](polynomes-racines-complexes.md) : $s^2 = -\omega^2$, avec $\omega > 0$, a deux racines complexes conjuguées, $s = \pm i\omega$ ; les solutions réelles s'écrivent alors $A\cos(\omega t) + B\sin(\omega t)$.

1. Calculer la vitesse du ventilateur, puis les fréquences de rotation du moteur et du ventilateur, en hertz.
2. Le mouvement libre du châssis vérifie $m\,x'' + k\,x = 0$. Résoudre l'équation caractéristique et en déduire la pulsation propre $\omega_0$ et la fréquence propre $f_0$.
3. Calculer $r$ et $T$ pour le ventilateur, puis pour le moteur. Expliquer le tremblement.
4. Les plots isolent quand $T < 1$, c'est-à-dire quand $r > \sqrt{2}$. Quelle raideur totale maximale faut-il pour isoler les deux machines ?
5. Le fournisseur propose des plots de 125 000 N/m chacun. Vérifier qu'ils conviennent.

**Solution**

1. **Fréquences.** Le ventilateur tourne à $1\,450 \times 100 / 160 = 906{,}25$ tr/min. Le moteur tourne à $1\,450 / 60 \approx 24{,}17$ Hz, le ventilateur à $906{,}25 / 60 \approx 15{,}10$ Hz.
2. **Fréquence propre.** $m\,s^2 + k = 0$ donne $s = \pm i\,\omega_0$, avec $\omega_0 = \sqrt{k / m} = 100$ rad/s, d'où $f_0 \approx 15{,}92$ Hz.
3. **Amplification.** Pour le ventilateur, $r \approx 0{,}949$ et $T \approx 10{,}06$ : la secousse arrive au sol multipliée par 10, car le ventilateur tourne presque à la fréquence propre. Pour le moteur, $r \approx 1{,}518$ et $T \approx 0{,}77$.
4. **Raideur maximale.** La fréquence la plus basse, celle du ventilateur, impose $f_0 \leq 15{,}10 / \sqrt{2} \approx 10{,}68$ Hz, soit $k \leq 540\,387$ N/m, environ 540 kN/m.
5. **Plots proposés.** Quatre plots de 125 000 N/m donnent $k = 500\,000$ N/m, sous la limite. Alors $f_0 \approx 10{,}27$ Hz ; pour le ventilateur, $r \approx 1{,}470$ et $T \approx 0{,}86$ ; pour le moteur, $r \approx 2{,}352$ et $T \approx 0{,}22$.

::: demonstration

**Données.** Moteur à $N_m = 1\,450$ tr/min ; poulies $D_m = 100$ mm et $D_v = 160$ mm ; masse $m = 120$ kg ; raideur actuelle $k = 1{,}2 \times 10^6$ N/m ; facteur $T = 1 / |1 - r^2|$, avec $r = f / f_0$.

**On cherche.** Les fréquences d'excitation, la fréquence propre $f_0$, les facteurs $T$, la raideur maximale qui isole, puis le contrôle des plots proposés.

**Raisonnement.** Démonstration directe : équation caractéristique d'un oscillateur, puis comparaison des fréquences d'excitation à la fréquence propre.

**Étape 1, les fréquences d'excitation.** La courroie ne glisse pas : les vitesses de rotation sont inversement proportionnelles aux diamètres.

$$N_v = N_m \times \frac{D_m}{D_v}$$

On divise par 60 pour passer en hertz :

$$f_m = \frac{N_m}{60} \qquad f_v = \frac{N_v}{60}$$

**Étape 2, la fréquence propre.**

:::: calcul L'équation caractéristique du châssis
- [3] On cherche $x(t) = e^{st}$ dans $m\,x'' + k\,x = 0$ :

  $$(m\,s^2 + k)\,e^{st} = 0$$

- [4] L'exponentielle ne s'annule pas et $m$ n'est pas nul, donc :

  $$s^2 = -\frac{k}{m}$$

- [3] Un nombre négatif a deux racines carrées complexes conjuguées :

  $$s = \pm i\,\omega_0 \qquad \omega_0 = \sqrt{\frac{k}{m}}$$

- [4] Les solutions réelles sont $x(t) = A\cos(\omega_0 t) + B\sin(\omega_0 t)$ : le châssis oscille à la pulsation $\omega_0$.
- [1] La fréquence propre :

  $$f_0 = \frac{1}{2\pi}\sqrt{\frac{k}{m}}$$

::::

**Étape 3, la raideur maximale.**

:::: calcul La condition d'isolation
- [3] On isole une machine quand $T < 1$, donc quand $|1 - r^2| > 1$. Comme $1 - r^2$ ne dépasse jamais 1, il faut $r^2 - 1 > 1$ :

  $$r > \sqrt{2}$$

- [4] Comme $r = f / f_0$, il faut $f_0 < f / \sqrt{2}$. La condition la plus sévère vient de la plus petite fréquence, $f_v$.
- [3] On isole la raideur dans la formule de $f_0$ :

  $$k = m\,(2\pi f_0)^2$$

- [1] Elle croît avec $f_0$, donc la limite est :

  $$k_{\max} = m\left(\frac{2\pi f_v}{\sqrt{2}}\right)^2$$

::::

**Étape 4, les fréquences en nombres.** Le ventilateur tourne à :

$$1\,450 \times \frac{100}{160} = 906{,}25 \text{ tr/min}$$

En hertz, le moteur puis le ventilateur :

$$\frac{1\,450}{60} \approx 24{,}17 \text{ Hz} \qquad \frac{906{,}25}{60} \approx 15{,}10 \text{ Hz}$$

La pulsation propre du châssis :

$$\sqrt{\frac{1{,}2 \times 10^6}{120}} = \sqrt{10\,000} = 100 \text{ rad/s}$$

On divise par $2\pi$ : la fréquence propre vaut environ 15,92 Hz.

**Étape 5, les facteurs d'amplification en nombres.** Pour le ventilateur, le quotient des fréquences vaut $15{,}10 / 15{,}92 \approx 0{,}949$ :

$$\frac{1}{|1 - 0{,}949^2|} \approx 10{,}06$$

Pour le moteur, le quotient vaut environ 1,518 et le facteur 0,77. Le ventilateur excite le châssis presque à sa fréquence propre : c'est une quasi-résonance.

**Étape 6, la raideur en nombres.** La fréquence propre doit rester sous $15{,}10 / \sqrt{2} \approx 10{,}68$ Hz. Pour éviter les erreurs d'arrondi, on garde $f_v = 906{,}25 / 60$ :

$$120 \times \left(\frac{2\pi \times 906{,}25}{60\sqrt{2}}\right)^2 \approx 540\,387 \text{ N/m}$$

Quatre plots en parallèle additionnent leurs raideurs : $4 \times 125\,000 = 500\,000$ N/m, sous la limite. La nouvelle pulsation propre :

$$\sqrt{\frac{500\,000}{120}} \approx 64{,}55 \text{ rad/s}$$

La fréquence propre vaut environ 10,27 Hz. Les quotients valent 1,470 pour le ventilateur et 2,352 pour le moteur, et les facteurs 0,86 et 0,22. Les deux facteurs sont inférieurs à 1.

**Conclusion.** Les plots actuels placent la fréquence propre à 15,92 Hz, tout près des 15,10 Hz du ventilateur : la secousse est amplifiée environ 10 fois. Une raideur totale d'au plus 540 kN/m isole les deux machines ; les plots de 500 kN/m au total conviennent.

:::

```python run
from math import sqrt, pi

MASS = 120                     # kg
SPEED_MOTOR = 1450             # rpm
PULLEY_MOTOR, PULLEY_FAN = 100, 160  # mm
STIFFNESS_NOW = 1.2e6          # N/m, total
STIFFNESS_NEW = 4 * 125_000    # N/m, four mounts


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def natural_frequency(stiffness):
    return sqrt(stiffness / MASS) / (2 * pi)


def amplification(f, f_0):
    return 1 / abs(1 - (f / f_0) ** 2)

speed_fan = SPEED_MOTOR * PULLEY_MOTOR / PULLEY_FAN
f_motor, f_fan = SPEED_MOTOR / 60, speed_fan / 60
print(f"ventilateur : {fr(speed_fan)} tr/min, {fr(f_fan)} Hz")
print(f"moteur : {fr(f_motor)} Hz")
mounts = {"plots actuels": STIFFNESS_NOW, "plots proposés": STIFFNESS_NEW}
for name, k in mounts.items():
    f_0 = natural_frequency(k)
    t_fan = amplification(f_fan, f_0)
    t_motor = amplification(f_motor, f_0)
    verdict = "oui" if t_fan < 1 and t_motor < 1 else "non"
    print(f"{name} : f0 ≈ {fr(f_0)} Hz ; isolation : {verdict}")
    print(f"  T ventilateur ≈ {fr(t_fan)} ; T moteur ≈ {fr(t_motor)}")
k_max = MASS * (2 * pi * f_fan / sqrt(2)) ** 2
print(f"raideur maximale ≈ {fr(k_max, 0)} N/m")
```

![Exercice 7 : facteur d'amplification T = 1 / |1 − r²| en fonction de r = f / f₀ ; la courbe tend vers l'infini à la résonance r = 1 ; T vaut 1 pour r = 0 ; zone rouge : amplification ; zone verte, isolation : r > √2 ; plots actuels : T ≈ 10,06 ; plots proposés : ventilateur : T ≈ 0,86 et moteur : T ≈ 0,22](img/transmissions-ventilateur-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Le facteur $T$, tracé à partir de sa formule : il vaut 1 au repos, explose à la résonance $r = 1$, puis passe sous 1 après $r = \sqrt{2}$.
- **Point rouge.** Les plots actuels : le ventilateur est à $r \approx 0{,}949$, sur le flanc de la résonance, avec $T \approx 10{,}06$.
- **Points verts.** Les plots proposés : le ventilateur ($T \approx 0{,}86$) et le moteur ($T \approx 0{,}22$) sont dans la zone verte.
- **Limite.** Au démarrage, le ventilateur passe un court instant par la nouvelle résonance, à 10,27 Hz. Le modèle, sans amortissement, ne calcule pas cette secousse.
- **Interprétation.** Des plots plus souples font baisser la fréquence propre loin sous les fréquences des machines : le châssis ne suit plus la secousse.

**Décision : on pose quatre plots de 125 000 N/m, soit 500 kN/m au total, sous la limite de 540 kN/m. Le sol reçoit alors 0,86 fois la secousse du ventilateur, au lieu d'environ 10 fois.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un pignon de 20 dents mène une roue de 50 dents. Quel est le rapport de réduction ?
2. Deux étages divisent la vitesse par 2, puis par 5. Le moteur tourne à 1500 tr/min. À quelle vitesse tourne la sortie ?
3. Un arbre tourne à 3000 tr/min et porte un pignon de 20 dents. Quelle est la fréquence d'engrènement ?
4. Une courbe de Bézier a quatre points de contrôle, $P_0$, $P_1$, $P_2$ et $P_3$. Par lesquels passe-t-elle à coup sûr ?
5. Cette question vient du cours sur les radians. Un point situé à 10 cm de l'axe tourne à 20 rad/s. Quelle est sa vitesse, en m/s ?

**Solution**

1. **2,5.** On divise 50 par 20 : la roue menée sur la roue menante. À revoir : [Rapport de réduction d'un engrenage](#rapport-de-reduction-d-un-engrenage).
2. **150 tr/min.** Les rapports se multiplient : 2 fois 5 donne 10. À revoir : [Train d'engrenages, couple et puissance](#train-d-engrenages-couple-et-puissance).
3. **1000 Hz.** L'arbre fait 50 tours par seconde, avec 20 dents par tour. À revoir : [Vibration d'un élément tournant](#vibration-d-un-element-tournant).
4. **Le premier et le dernier.** Les deux autres attirent la courbe. À revoir : [Courbe de Bézier cubique](#courbe-de-bezier-cubique).
5. **2 m/s.** On multiplie le rayon, 0,1 m, par 20 rad/s. À revoir : [Radians et cercle trigonométrique](radians-cercle-trigo.md).

## L'essentiel

- Un engrenage est une poulie qui ne glisse pas ; on compte les dents :
  - $\boldsymbol{i = \dfrac{N_e}{N_s} = \dfrac{Z_s}{Z_e}}$
  - $\boldsymbol{d = m\,Z}$
- Les étages d'un train se multiplient, et le couple monte quand la vitesse baisse :
  - $\boldsymbol{i = i_1 \times i_2}$
  - $\boldsymbol{C_s = \eta \times i \times C_e}$
- Une vibration est l'ombre d'un point qui tourne :
  - $\boldsymbol{x(t) = A\sin(2\pi f t + \varphi)}$
  - $\boldsymbol{f_{\text{eng}} = \dfrac{N \times Z}{60}}$
- Une courbe de Bézier est une moyenne pondérée de ses points de contrôle :
  - $\boldsymbol{B(t) = (1-t)^3 P_0 + 3(1-t)^2 t\,P_1 + 3(1-t)\,t^2 P_2 + t^3 P_3}$
- À quoi cela sert : choisir un réducteur, surveiller une machine, dessiner une forme lisse.
- Image mentale : la grande roue d'un engrenage tourne lentement ; chaque dent qui passe donne une petite secousse.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un rapport de réduction | dents de la roue menée / dents de la roue menante | Exemple travaillé, exercice 1 |
| Calculer un entraxe | demi-somme des diamètres primitifs, avec diamètre = module × nombre de dents | Exercice 1 |
| Calculer un train d'engrenages | multiplier les rapports, multiplier aussi les rendements | Exemple travaillé, exercice 4 |
| Calculer un couple de sortie | couple d'entrée × rapport × rendement ; vérifier avec la puissance $P = C\,\omega$ | Exemple travaillé, exercices 2 et 4 |
| Vitesse d'un tapis sur tambour | $v = \pi d N / 60$, diamètre $d$ en m, $N$ en tr/min | Exercice 2 |
| Prévoir les raies d'un spectre | tours par seconde : $N/60$ ; dents par seconde : $NZ/60$ | Exercices 2 et 6 |
| Identifier l'origine d'un pic | fréquence du pic / fréquence de rotation = nombre d'événements par tour | Exercice 6 |
| Reconnaître un battement | deux fréquences proches ; un silence toutes les $1/(f_2 - f_1)$ secondes | Exercice 5 |
| Isoler une machine sur plots | fréquence propre $f_0 = \sqrt{k/m}/(2\pi)$ ; isolation si la secousse a une fréquence supérieure à $\sqrt{2}\,f_0$ | Exercice 7 |
| Calculer un point d'une courbe de Bézier | poids $(1-t)^3$, $3(1-t)^2t$, $3(1-t)t^2$, $t^3$ | Exercice 3 |

# Ressources et liens

## Sources du cours

- [D. Rowell, *Linear Graph Modeling: Two-Port Energy Transducing Elements*, département de génie mécanique, MIT (en anglais)](https://web.mit.edu/2.151/www/Handouts/TwoPorts.pdf) : preuves « Le rapport des vitesses et le nombre de dents », « Rapports multipliés, couple augmenté ».
- [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7](https://exo7.emath.fr/cours/ch_complexes.pdf) : preuve « De la rotation à la sinusoïde et aux fréquences ».
- [Daniel Perrin, *Les courbes de Bézier*, université Paris-Saclay](https://www.imo.universite-paris-saclay.fr/~perrin/CAPES/geometrie/BezierDP.pdf) : preuve « Les extrémités et les tangentes de la courbe ».

## Vidéos et liens

- [Vidéo — Exo7 (MathGame) : Courbes de Bézier](https://www.youtube.com/watch?v=d9JvCZ_PFfM) ; le [cours écrit](https://exo7math.github.io/mathgame-exo7/approx/approx.pdf) refait la preuve des tangentes.
- [Vidéo — Yvan Monka : Déterminer l'expression de fonctions t ↦ A cos(ωt + φ) et t ↦ A sin(ωt + φ)](https://www.youtube.com/watch?v=I0Gp7zTPj14)
- [Vidéo — MIT OpenCourseWare (en anglais) : Vibration Isolation](https://www.youtube.com/watch?v=f1pxiNDTyHc), pour prolonger l'exercice 7.
- [YouTube — engrenages et rapport de réduction, cours et exemples](https://www.youtube.com/results?search_query=engrenage+rapport+de+r%C3%A9duction+train+d%27engrenages)
- [YouTube — analyse vibratoire, spectre et défauts des machines tournantes](https://www.youtube.com/results?search_query=analyse+vibratoire+spectre+machines+tournantes)
- [YouTube — courbes de Bézier, construction de de Casteljau](https://www.youtube.com/results?search_query=courbe+de+b%C3%A9zier+de+casteljau)
- [Revisetonbut.fr — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
