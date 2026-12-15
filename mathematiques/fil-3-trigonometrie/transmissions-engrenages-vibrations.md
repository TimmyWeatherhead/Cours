---
id: Timmy-MAT-TRI-TENG-001
titre: Transmissions, engrenages et vibrations : l'angle dans la machine
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, engrenages, rapport de réduction, train d'engrenages, vibrations, analyse vibratoire, Bézier]
ordre: 6
resume: Rapports de réduction, trains d'engrenages, fréquences de vibration et courbes de Bézier. Le radian et la trigonométrie deviennent des outils de conception et de maintenance des machines.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [radians et cercle trigonométrique](radians-cercle-trigo.md) (l'exercice des poulies) · [nombres complexes](nombres-complexes.md) · [polynômes et racines complexes](polynomes-racines-complexes.md) · [courbes paramétrées](../fil-2-geometrie-vecteurs/courbes-parametrees.md) (fil 2) · **Sert à** : [torseurs et statique](../fil-2-geometrie-vecteurs/torseurs-statique.md) (fil 2), [fiabilité](../fil-4-statistiques/fiabilite.md) (fil 4), conception des transmissions, maintenance vibratoire, CAO

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources « Mécanique » et « Mathématiques appliquées et outils scientifiques » ; repère : fiches F321 (transmissions de puissance, engrenages), F314 (énergétique, vibrations) et F411 (courbes) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

# Ce que la notion représente

## Un engrenage, c'est une poulie dentée

<!-- zone-niveau engrenage-poulie-dentee : Terminale → BAC+2 -->
::: niveau Terminale
Avec deux poulies et une courroie, un point de la courroie a la même vitesse sur les deux poulies. Un point du bord d'une roue de rayon $R$ qui tourne à la vitesse angulaire $\omega$ va à la vitesse $v = R\,\omega$ : la petite poulie tourne donc plus vite que la grande. Le défaut, c'est que la courroie peut **glisser**.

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

> **À retenir** : un engrenage est une poulie qui ne glisse pas, et la roue qui a **le plus de dents tourne le plus lentement**. Une vibration est l'ombre d'un point qui tourne : sa fréquence trahit la pièce qui la produit.

# Les formules

## Rapport de réduction d'un engrenage

Au point de contact, les deux cercles primitifs ont la même vitesse $v = r\,\omega$ :

$$r_e\,\omega_e = r_s\,\omega_s$$

Le diamètre primitif vaut $d = m\,Z$, où $m$ est le **module** (la taille des dents, en mm) et $Z$ le nombre de dents. Deux roues qui engrènent ont le même module, donc les rayons sont proportionnels aux nombres de dents. On en tire le **rapport de réduction** :

$$i = \frac{N_e}{N_s} = \frac{Z_s}{Z_e}$$

L'indice $e$ désigne la roue d'entrée (menante), $s$ la roue de sortie (menée). Si $i > 1$, la sortie tourne moins vite : c'est un **réducteur**. Le rapport de transmission $r = \frac{N_s}{N_e}$, vu avec les poulies, est l'inverse : $r = \frac{1}{i}$.

**Ce que cela représente.**

- **Données.** Sur le dessin, un pignon de $Z_e = 20$ dents mène une roue de $Z_s = 60$ dents, de diamètres primitifs $2 \times 20 = 40$ mm et $2 \times 60 = 120$ mm ; le pignon tourne à 960 tr/min.
- **Méthode.** Un tour de pignon fait défiler 20 dents au contact ; la roue, qui en a 60, ne fait que $20/60 = 1/3$ de tour.
- **Résultat.** On obtient :

  $$i = \frac{Z_s}{Z_e} = \frac{60}{20} = 3 \qquad N_s = \frac{N_e}{i} = \frac{960}{3} = 320 \text{ tr/min}$$

- **Interprétation.** La grande roue tourne trois fois moins vite : c'est un réducteur.

## Train d'engrenages, couple et puissance

Dans un train, la sortie d'un étage est l'entrée du suivant. Les rapports se multiplient :

$$i = i_1 \times i_2 \times \cdots$$

Ce qu'on perd en vitesse, on le gagne en **couple**. Sans pertes, la puissance $P = C\,\omega$ se conserve ; avec un rendement $\eta$ (0,95 à 0,98 par étage d'engrenages droits) :

$$P_s = \eta\,P_e$$

$$C_s = \eta \times i \times C_e$$

**Ce que cela représente.**

- **Données.** Le schéma du réducteur à deux étages, $i_1 = i_2 = 3$, moteur à 960 tr/min.
- **Méthode.** La vitesse est divisée par 3 et le couple multiplié par 3 à chaque étage : $i = i_1 \times i_2 = 9$.
- **Résultat.** Vitesses : $960$, puis $960/3 = 320$, puis $320/3 \approx 106{,}7$ tr/min.
- **Interprétation.** Le produit vitesse × couple, la puissance $P = C\,\omega$, ne change pas (aux pertes près).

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
- **Interprétation.** Une vibration de 100 Hz « est » un défaut qui revient une fois par tour d'un arbre tournant à $100 \times 60 = 6000$ tr/min.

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

| Symbole | Signification | Exemple GMP |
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

> **Piège classique** : inverser le rapport. Pour un réducteur,
>
> $$i = \frac{Z_s}{Z_e} = \frac{60}{20} = 3$$
>
> Écrire $\frac{20}{60}$ ferait croire que la sortie tourne 3 fois plus vite et que le couple est divisé par 3 : l'inverse de la réalité. Réflexe : la roue qui a **le plus de dents tourne le plus lentement**.

> **Piège n°2** : additionner les rapports d'un train. Deux étages de rapport 3 donnent $3 \times 3 = 9$, pas $3 + 3 = 6$. Avec 6, on annoncerait une sortie à 160 tr/min au lieu de ≈ 106,7 tr/min.

> **Piège n°3** : confondre hertz et radians par seconde. Une broche à 6000 tr/min tourne à $f = 100$ Hz, mais à $\omega = 2\pi \times 100 \approx 628$ rad/s. Dans $\sin(\omega t)$, il faut $\omega$ en rad/s ; sinon la sinusoïde tracée a une période $2\pi \approx 6{,}28$ fois trop longue.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le réducteur d'un convoyeur

Un moteur tourne à 1450 tr/min avec un couple de 4 N·m. Il entraîne un réducteur à un étage, pignon de 17 dents et roue de 68 dents, de rendement 0,95. La roue de sortie entraîne le tapis par un tambour de diamètre 200 mm.

1. Calculer le rapport de réduction et la vitesse de sortie.
2. Calculer le couple de sortie, et vérifier par la puissance.
3. Calculer la vitesse du tapis.
4. Quelles fréquences un capteur de vibration posé sur le réducteur doit-il s'attendre à voir ?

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

**Étape 1, rapport et vitesse de sortie.** Les cercles primitifs roulent sans glisser, donc :

$$i = \frac{Z_s}{Z_e} = \frac{68}{17} = 4$$

La sortie tourne $i$ fois moins vite que l'entrée :

$$N_s = \frac{N_e}{i} = \frac{1450}{4} = 362{,}5 \text{ tr/min}$$

**Étape 2, couple de sortie.** La puissance de sortie vaut $\eta$ fois la puissance d'entrée : $C_s\,\omega_s = \eta\,C_e\,\omega_e$, et $\omega_e = i\,\omega_s$, donc :

$$C_s = \eta \, i \, C_e$$

Application numérique :

$$C_s = 0{,}95 \times 4 \times 4 = 15{,}2 \text{ N·m}$$

**Étape 3, vitesse du tapis.** C'est la vitesse périphérique du tambour, $v = r\,\omega_s$ :

$$v = \frac{\pi \, d \, N_s}{60}$$

Application numérique, avec $d$ en mètres :

$$v = \frac{\pi \times 0{,}200 \times 362{,}5}{60} \approx 3{,}80 \text{ m/s}$$

**Étape 4, fréquences.** Une fréquence de rotation en hertz est le nombre de tours par seconde, et la fréquence d'engrènement le nombre de dents en prise par seconde :

$$f_e = \frac{1450}{60} \approx 24{,}2 \text{ Hz} \qquad f_s = \frac{362{,}5}{60} \approx 6{,}04 \text{ Hz}$$

Il passe $Z_e = 17$ dents du pignon à chaque tour d'entrée :

$$f_{\text{eng}} = f_e \times Z_e = \frac{1450 \times 17}{60} \approx 410{,}8 \text{ Hz}$$

**Conclusion.** $i = 4$, $N_s = 362{,}5$ tr/min, $C_s = 15{,}2$ N·m, $v \approx 3{,}80$ m/s ; le spectre doit montrer des raies à ≈ 6,04 Hz, ≈ 24,2 Hz et ≈ 410,8 Hz.

:::

```python run
from math import pi

N_e, C_e, Z_e, Z_s, eta, d = 1450, 4, 17, 68, 0.95, 0.200
i = Z_s / Z_e
N_s = N_e / i
C_s = eta * i * C_e
P_e = C_e * 2 * pi * N_e / 60
P_s = C_s * 2 * pi * N_s / 60
v = pi * d * N_s / 60
print(f"i = {i:.0f} ; Ns = {N_s} tr/min ; Cs = {C_s:.1f} N·m")
print(f"Pe = {P_e:.0f} W ; Ps = {P_s:.0f} W ; tapis : {v:.2f} m/s")
print(f"fréquences : {N_s / 60:.2f} Hz, {N_e / 60:.1f} Hz, engrènement {N_e / 60 * Z_e:.1f} Hz")
```

![Le spectre attendu du réducteur : trois raies, à ≈ 6,04 Hz (arbre de sortie), ≈ 24,2 Hz (arbre moteur) et ≈ 410,8 Hz (engrènement)](img/transmissions-graphe-ex1.svg)

**Sur le graphe.**

- **Spectre.** Il range les vibrations par fréquence.
- **Raies.** Arbre de sortie $f_s \approx 6{,}04$ Hz, arbre moteur $f_e \approx 24{,}2$ Hz, engrènement $f_{\text{eng}} \approx 410{,}8$ Hz, loin à droite.
- **Hauteurs.** Elles dépendent de l'état de la machine et ne se calculent pas ici ; seules les **positions** sont prévues.
- **Interprétation.** Le technicien compare ce spectre prévu au spectre mesuré : une raie qui grandit au fil des mois signale la pièce qui s'use.

## Exercice 2 — Le profil d'une poignée (Bézier)

Le profil d'une poignée est une courbe de Bézier cubique de points de contrôle $P_0(0;0)$, $P_1(20;0)$, $P_2(20;30)$ et $P_3(50;30)$, en mm.

1. Calculer le point de la courbe pour $t = 0{,}5$.
2. Calculer le point pour $t = 0{,}25$.
3. Dans quelle direction la courbe part-elle de $P_0$, et dans quelle direction arrive-t-elle en $P_3$ ?

**Solution**

1. **En $t = 0{,}5$.** Les poids valent $(1-t)^3 = \frac{1}{8}$, $3(1-t)^2 t = \frac{3}{8}$, $3(1-t)t^2 = \frac{3}{8}$ et $t^3 = \frac{1}{8}$ :

   $$x = \tfrac{1}{8} \times 0 + \tfrac{3}{8} \times 20 + \tfrac{3}{8} \times 20 + \tfrac{1}{8} \times 50 = 7{,}5 + 7{,}5 + 6{,}25 = 21{,}25$$

   $$y = \tfrac{3}{8} \times 30 + \tfrac{1}{8} \times 30 = 11{,}25 + 3{,}75 = 15$$

   Le point est $(21{,}25 ; 15)$.

2. **En $t = 0{,}25$.** Les poids valent $0{,}75^3 = \frac{27}{64}$, $3 \times 0{,}75^2 \times 0{,}25 = \frac{27}{64}$, $3 \times 0{,}75 \times 0{,}25^2 = \frac{9}{64}$ et $0{,}25^3 = \frac{1}{64}$ :

   $$x = \frac{27 \times 20 + 9 \times 20 + 1 \times 50}{64} = \frac{770}{64} \approx 12{,}03$$

   $$y = \frac{9 \times 30 + 1 \times 30}{64} = \frac{300}{64} \approx 4{,}69$$

   Vérification : la somme des poids fait

   $$\frac{27 + 27 + 9 + 1}{64} = 1 \;✓$$

3. **Directions de départ et d'arrivée.** La courbe part de $P_0$ en direction de $P_1$, donc **horizontalement** (vers la droite), et arrive en $P_3$ en venant de $P_2$, donc horizontalement aussi. Les points $P_1$ et $P_2$ fixent les tangentes aux extrémités : c'est ainsi qu'on raccorde deux morceaux de profil sans cassure en CAO.

::: demonstration

**Données.** $P_0(0\,;\,0)$, $P_1(20\,;\,0)$, $P_2(20\,;\,30)$, $P_3(50\,;\,30)$ en mm.

**On cherche.** Les points $B(0{,}5)$ et $B(0{,}25)$, puis les tangentes aux extrémités.

**Raisonnement.** Démonstration directe : on applique la définition de la courbe de Bézier pour chaque valeur de $t$, puis sa dérivée aux extrémités.

**Étape 1, la définition.** La courbe de Bézier cubique est définie, pour $t \in [0\,;\,1]$, par :

$$B(t) = (1-t)^3 P_0 + 3(1-t)^2 t \, P_1 + 3(1-t) t^2 \, P_2 + t^3 P_3$$

**Étape 2, $t = 0{,}5$.** Les poids valent $\frac{1}{8}$, $\frac{3}{8}$, $\frac{3}{8}$ et $\frac{1}{8}$ :

$$x = \frac{0 + 3 \times 20 + 3 \times 20 + 50}{8} = \frac{170}{8} = 21{,}25$$

Même calcul avec les ordonnées :

$$y = \frac{0 + 0 + 3 \times 30 + 30}{8} = \frac{120}{8} = 15$$

**Étape 3, $t = 0{,}25$.** Les poids valent $\frac{27}{64}$, $\frac{27}{64}$, $\frac{9}{64}$ et $\frac{1}{64}$ :

$$x = \frac{27 \times 20 + 9 \times 20 + 50}{64} = \frac{770}{64} \approx 12{,}03$$

Même calcul avec les ordonnées :

$$y = \frac{9 \times 30 + 30}{64} = \frac{300}{64} \approx 4{,}69$$

**Étape 4, les tangentes.** En dérivant, $B'(0) = 3\,\overrightarrow{P_0P_1}$ et $B'(1) = 3\,\overrightarrow{P_2P_3}$. Or $\overrightarrow{P_0P_1}(20\,;\,0)$ et $\overrightarrow{P_2P_3}(30\,;\,0)$ sont horizontaux.

**Conclusion.** $B(0{,}5) = (21{,}25\,;\,15)$, $B(0{,}25) \approx (12{,}03\,;\,4{,}69)$, et la courbe part et arrive horizontalement.

:::

```python run
P = [(0, 0), (20, 0), (20, 30), (50, 30)]

def bezier(t):
    w = [(1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t**2, t**3]
    return tuple(sum(wk * pk[c] for wk, pk in zip(w, P)) for c in (0, 1))

for t in (0.5, 0.25):
    x, y = bezier(t)
    print(f"B({t}) = ({x:.2f} ; {y:.2f})")
```

![La courbe de Bézier exacte de points de contrôle P0(0;0), P1(20;0), P2(20;30), P3(50;30), avec son polygone de contrôle ; les points t = 0,25 (≈ 12,03 ; ≈ 4,69) et t = 0,5 (21,25 ; 15)](img/transmissions-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe.** Tracée à partir de $B(t)$, pour $0 \leq t \leq 1$ : elle reste dans l'enveloppe convexe des quatre points de contrôle, ne passe ni par $P_1$ ni par $P_2$, mais est tirée vers eux.
- **Points calculés.** $B(0{,}25) \approx (12{,}03 \,; 4{,}69)$ et $B(0{,}5) = (21{,}25 \,; 15)$ sont sur la courbe.
- **Interprétation.** Les tangentes en $P_0$ et en $P_3$ sont horizontales, comme le prévoient $B'(0) = 3\,\overrightarrow{P_0P_1}$ et $B'(1) = 3\,\overrightarrow{P_2P_3}$.

## Exercice 3 — Un pic de vibration sur une broche (exercice pivot : maintenance)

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

   - **Amplitude du pic.** S'il grandit à conditions de coupe égales, une dent s'use ou s'ébrèche, ou la fraise a du faux-rond.
   - **Broche à vide.** Si le pic reste sans usinage, il ne vient pas de la coupe : chercher un défaut répété 5 fois sur l'arbre.
   - **Comparaison.** Un balourd donne surtout une raie à $1 \times f_{\text{rot}} = 100$ Hz, un désalignement à $2 \times f_{\text{rot}} = 200$ Hz.

   Pour voir l'effet sur le signal, on prend un modèle simple, en unités arbitraires : une vibration de rotation d'amplitude 1 et une vibration de passage des dents d'amplitude 0,4,

   $$x(t) = \sin(2\pi \times 100\,t) + 0{,}4\sin(2\pi \times 500\,t)$$

::: demonstration

**Données.** Broche à $N = 6000$ tr/min ; pignon de broche $Z_p = 30$ dents, mené par une roue de $Z_r = 90$ dents ; fraise à $z = 5$ dents ; pic mesuré à 500 Hz.

**On cherche.** Les fréquences de rotation, d'engrènement et de passage des dents, puis l'origine du pic.

**Raisonnement.** Démonstration directe : on calcule les trois fréquences possibles, puis on compare le pic mesuré à chacune.

**Étape 1, rotation de la broche.**

$$f_{\text{rot}} = \frac{N}{60} = \frac{6000}{60} = 100 \text{ Hz}$$

**Étape 2, engrènement.** Le pignon fait passer $Z_p$ dents par tour :

$$f_{\text{eng}} = Z_p \, f_{\text{rot}} = 30 \times 100 = 3000 \text{ Hz}$$

Contrôle côté roue, qui tourne à $\frac{Z_p}{Z_r} f_{\text{rot}} = \frac{100}{3}$ Hz :

$$f_{\text{eng}} = 90 \times \frac{100}{3} = 3000 \text{ Hz}$$

**Étape 3, passage des dents de la fraise.** Chaque dent attaque la matière une fois par tour :

$$f_{\text{dents}} = z \, f_{\text{rot}} = 5 \times 100 = 500 \text{ Hz}$$

**Étape 4, comparaison.** Le pic mesuré vaut $500 \text{ Hz} = 5 \times f_{\text{rot}} = f_{\text{dents}}$, et $500 \neq 3000$.

**Conclusion.** Le pic à 500 Hz est la fréquence de passage des dents de la fraise : il est normal pendant la coupe, et c'est son amplitude qu'il faut suivre dans le temps.

:::

```python run
N, Z_p, Z_r, z = 6000, 30, 90, 5
f_pic = 500  # measured peak, in Hz
f_rot = N / 60
f_eng = Z_p * f_rot
f_roue = f_rot * Z_p / Z_r
f_dents = z * f_rot
print(f"rotation {f_rot:.0f} Hz ; engrènement {f_eng:.0f} Hz (côté roue : {Z_r * f_roue:.0f} Hz)")
print(f"passage des dents : {f_dents:.0f} Hz ; le pic de {f_pic} Hz vaut {f_pic / f_rot:.0f} × la rotation")
```

![1. Le signal x(t) = sin(2π·100 t) + 0,4 sin(2π·500 t) sur 20 ms, soit deux tours de broche : une grande ondulation par tour, avec 5 petites bosses par tour. 2. Le spectre : une raie à 100 Hz (hauteur 1), une raie à 500 Hz (hauteur 0,4), et la position de l'engrènement à 3000 Hz, sans raie](img/transmissions-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** Le signal tracé à partir de sa formule : la grande ondulation dure $T = 1/100 = 10$ ms, un tour de broche ; par-dessus, **5 petites bosses par tour**, la composante à $5 \times 100 = 500$ Hz, une bosse par dent.
- **Panneau 2.** Le spectre décompose le signal en deux sinusoïdes : une raie de hauteur 1 à 100 Hz et une de hauteur 0,4 à 500 Hz.
- **Interprétation.** Sur un signal réel, l'œil ne sépare pas les bosses ; le spectre les range proprement, d'où son usage en maintenance.

**En maintenance, on ne lit pas un pic de vibration seul : on le divise par la fréquence de rotation, et le multiple obtenu désigne la pièce qui vibre.**

# Ce qu'il faut retenir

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
- Image mentale : la roue qui a le plus de dents tourne le plus lentement ; un pic de vibration divisé par la fréquence de rotation désigne la pièce qui vibre.
- En GMP : réducteurs, motoréducteurs de convoyeurs, maintenance vibratoire, profils en CAO.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un rapport de réduction | $i = Z_s / Z_e$ | Exemple travaillé |
| Calculer un train d'engrenages | $i = i_1 \times i_2$ | Exemple travaillé |
| Calculer un couple de sortie | $C_s = \eta \, i \, C_e$, vérifier par $P = C\omega$ | Exemple travaillé, exercice 1 |
| Vitesse d'un tapis sur tambour | $v = \pi d N / 60$ | Exercice 1 |
| Prévoir les raies d'un spectre | $f_{\text{rot}} = N/60$, $f_{\text{eng}} = NZ/60$ | Exercices 1 et 3 |
| Identifier l'origine d'un pic | pic / $f_{\text{rot}}$ = nombre d'événements par tour | Exercice 3 |
| Calculer un point d'une courbe de Bézier | poids $(1-t)^3$, $3(1-t)^2t$, $3(1-t)t^2$, $t^3$ | Exercice 2 |

# Ressources et liens

- [YouTube — engrenages et rapport de réduction, cours et exemples](https://www.youtube.com/results?search_query=engrenage+rapport+de+r%C3%A9duction+train+d%27engrenages)
- [YouTube — analyse vibratoire, spectre et défauts des machines tournantes](https://www.youtube.com/results?search_query=analyse+vibratoire+spectre+machines+tournantes)
- [YouTube — courbes de Bézier, construction de de Casteljau](https://www.youtube.com/results?search_query=courbe+de+b%C3%A9zier+de+casteljau)
- [Revisetonbut.fr — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
