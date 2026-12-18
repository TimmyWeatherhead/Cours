---
id: Timmy-PHY-ELE-EMOT-001
titre: Moteurs électriques et chaîne d'énergie
niveau: avance
classe: BAC+1
tags: [but-gmp, moteur asynchrone, triphasé, puissance, couple, glissement, variateur, rendement, chaîne d'énergie]
ordre: 5
resume: Le moteur électrique convertit la puissance électrique, P = √3 U I cos φ en triphasé, en couple sur l'arbre, C = P / ω. Le champ tournant du moteur asynchrone tourne à n s = 60 f / p et le rotor glisse un peu en dessous ; le variateur change f pour changer la vitesse. Dans une chaîne d'énergie, les rendements se multiplient.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [signaux sinusoïdaux](signaux-sinusoidaux.md) (Tle) et [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (fil 3) · outil maths : [transmissions et engrenages](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md) · **Sert à** : [asservissements](asservissements.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.08 « Ingénierie des systèmes cyberphysiques » : bases de l'électricité, énergie électrique, actionneurs électriques

# Ce que la notion représente

## La chaîne d'énergie

<!-- zone-niveau chaine-energie : Première → BAC+1 -->
::: niveau Première
Une machine de production se lit comme une **chaîne d'énergie** : une suite d'appareils, des convertisseurs, dont chacun reçoit de l'énergie du précédent et la transmet au suivant, sous la même forme ou sous une autre. Le réseau fournit l'énergie électrique. Le variateur règle la fréquence du courant qui alimente le moteur, c'est-à-dire le nombre de cycles qu'il effectue chaque seconde, comme pour les signaux périodiques vus en Seconde. Le moteur convertit l'énergie électrique en énergie mécanique : il fait tourner un arbre. Le réducteur, un train d'engrenages, ralentit cette rotation et rend l'effort de rotation plus grand. Au bout, le tambour d'un convoyeur ou la broche d'une machine fait le travail utile.

En Première, on a fait le bilan de puissance d'un circuit et défini le **rendement** d'un convertisseur, $\eta = \dfrac{P_{\text{utile}}}{P_{\text{absorbée}}}$ (lettre grecque « êta »). Chaque bloc perd une part de la puissance qu'il reçoit, presque toujours en chaleur : par effet Joule dans les fils de cuivre des bobinages du moteur, par frottement dans les engrenages. Exemple du cours (exercice 6) : le moteur du convoyeur absorbe ≈ 5 889 W et en fournit ≈ 5 300 W à son arbre, $\eta_1 = 0{,}9$ ; il perd ≈ 589 W. Le réducteur reçoit ces ≈ 5 300 W et en fournit ≈ 5 035 W au tambour, $\eta_2 = 0{,}95$. Comme chaque bloc reçoit la puissance utile du précédent, le rendement des deux blocs ensemble s'écrit :

$$\eta = \frac{P_{\text{tambour}}}{P_{\text{absorbée}}} = \frac{P_{\text{tambour}}}{P_{\text{arbre}}} \times \frac{P_{\text{arbre}}}{P_{\text{absorbée}}} = \eta_2 \times \eta_1 = 0{,}95 \times 0{,}9 = 0{,}855$$

On vérifie : $5\,035 \div 5\,889 \approx 0{,}855$. Le rendement de la chaîne est le **produit** des rendements de ses blocs ; on n'additionne pas les pertes en pourcentage. Le réseau de l'atelier fournit un courant alternatif, alors que le programme de physique-chimie de Première générale n'étudie que les circuits en courant continu : les grandeurs sinusoïdales sont au programme de Première STI2D, et ce cours en donne plus bas ce qui est utile au moteur.
:::

::: niveau Terminale
Une machine de production se lit comme une **chaîne d'énergie**, ou chaîne de puissance : chaque bloc convertit ou transmet la puissance qu'il reçoit du précédent. Le réseau fournit la puissance électrique. Le variateur règle la fréquence de la tension qui alimente le moteur. Le moteur convertit la puissance électrique en puissance mécanique de rotation. Le réducteur ralentit cette rotation et augmente le **couple**, l'effet de rotation exercé sur l'arbre, défini plus bas. Au bout, le tambour d'un convoyeur ou la broche d'une machine fait le travail utile.

Chaque bloc a un rendement $\eta = P_{\text{utile}} / P_{\text{absorbée}}$ inférieur à 1 : la différence est dissipée, presque toujours en chaleur, par effet Joule dans les bobinages et par frottement dans les engrenages. Comme chaque bloc reçoit la puissance utile du précédent, les rendements se multiplient. Exemple du cours (exercice 6) : le moteur du convoyeur, $\eta_1 = 0{,}9$, est suivi de son réducteur, $\eta_2 = 0{,}95$ ; ensemble, $\eta = 0{,}9 \times 0{,}95 = 0{,}855$ : des ≈ 5 889 W absorbés au réseau, ≈ 5 035 W arrivent au tambour. Le couple n'est pas au programme de physique-chimie de Terminale générale : il l'est en Terminale STI2D (moment d'un couple) et en sciences de l'ingénieur.
:::

::: niveau BAC+1
Une machine de production se lit comme une **chaîne d'énergie**. Le réseau fournit la puissance électrique. Le variateur règle la fréquence. Le moteur transforme l'électricité en rotation. Le réducteur ralentit cette rotation et augmente le couple. Au bout, le tambour d'un convoyeur ou la broche d'une machine fait le travail utile.

Chaque bloc perd une part de la puissance qu'il reçoit, presque toujours en chaleur : effet Joule dans les bobinages, frottements dans les engrenages. Le rendement de la chaîne est le produit des rendements de ses blocs.
:::

![Chaîne d'énergie d'un convoyeur : réseau triphasé 400 V, 50 Hz ; variateur, η = 0,97 ; moteur asynchrone, η = 0,9 ; réducteur, η = 0,95 ; tambour du convoyeur ; chaque bloc perd une part de la puissance en chaleur](img/mot-chaine.svg)

Le même parcours s'écrit en schéma-bloc.

```mermaid
flowchart TB
    R["Réseau triphasé<br/>400 V, 50 Hz"] --> V["Variateur<br/>règle f"]
    V --> M["Moteur<br/>électrique → rotation"]
    M --> G["Réducteur<br/>vitesse ÷ 20, couple × 19"]
    G --> U["Tambour<br/>travail utile"]
    M -.-> C["Chaleur"]
    G -.-> C
```

> **À retenir** : la puissance électrique se calcule côté réseau, la puissance mécanique se mesure sur l'arbre ; entre les deux, chaque bloc prélève sa part et les rendements se multiplient.

::: facile
Le réseau donne l'électricité.
Le moteur la change en rotation.
Le réducteur ralentit la rotation et rend l'effort plus fort.
Chaque appareil perd un peu d'énergie en chaleur.
:::

## Le moteur asynchrone : un champ qui tourne

<!-- zone-niveau champ-tournant : Première → BAC+1 -->
::: niveau Première
Le moteur le plus répandu dans l'industrie est le **moteur asynchrone triphasé**. « Triphasé » veut dire qu'il est alimenté par trois tensions alternatives, les trois **phases** du réseau : chacune change de signe régulièrement, en effectuant 50 cycles par seconde (fréquence 50 Hz), et elles sont décalées d'un tiers de cycle l'une par rapport à l'autre. Le courant alternatif n'est pas au programme de physique-chimie de Première générale, qui étudie les circuits en courant continu ; les grandeurs sinusoïdales le sont en Première STI2D.

Le stator, partie fixe du moteur, porte trois bobines, des enroulements de fil de cuivre, placées à 120° l'une de l'autre autour du rotor, la partie qui tourne. Une bobine parcourue par un courant se comporte comme un aimant : elle crée un **champ magnétique**, qui fait par exemple dévier l'aiguille d'une boussole. Parcourues chacune par l'une des trois phases, les trois bobines créent ensemble un **champ magnétique tournant** : tout se passe comme si un aimant tournait autour du rotor, sans qu'aucune pièce du stator ne bouge. Le champ magnétique n'est au programme de physique-chimie ni de Première ni de Terminale générales : ce cours en donne seulement l'image utile au moteur.

Ce champ tourne à la **vitesse de synchronisme** $n_s$, comptée en tours par minute (tr/min). Elle dépend de la fréquence $f$ du réseau et du nombre de paires de pôles $p$, c'est-à-dire du nombre de paires « pôle nord, pôle sud » que forment les bobines. Exemple du cours : à 50 Hz, avec $p = 2$, le champ fait $50 \div 2 = 25$ tours chaque seconde, soit $25 \times 60 = 1\,500$ tr/min ; avec $p = 1$, comme pour le touret de l'exemple travaillé, il fait 50 tours par seconde, soit 3 000 tr/min.
:::

::: niveau Terminale
Le moteur le plus répandu dans l'industrie est le **moteur asynchrone triphasé**. Le réseau triphasé fournit trois tensions sinusoïdales de même fréquence, 50 Hz, et de même valeur efficace, décalées d'un tiers de période l'une par rapport à l'autre. Le stator, partie fixe du moteur, porte trois bobines décalées de 120° ; chacune, parcourue par le courant de l'une des phases, crée un **champ magnétique**, et ces trois champs s'ajoutent en un **champ magnétique tournant** : tout se passe comme si un aimant tournait autour du rotor. Ni les tensions sinusoïdales du réseau ni le champ magnétique ne sont au programme de physique-chimie de Terminale générale ; le régime sinusoïdal est au programme de STI2D, en Première et en Terminale, et le programme de sciences de l'ingénieur cite les systèmes monophasé et triphasé. Ce cours présente le champ tournant par ses effets.

Ce champ tourne à la **vitesse de synchronisme** $n_s$, fixée par la fréquence $f$ et par le nombre de paires de pôles $p$ : il fait $f / p$ tours par seconde, soit $n_s = 60 f / p$ tours par minute. Exemple du cours : à 50 Hz, avec $p = 2$, $n_s = 60 \times 50 / 2 = 1\,500$ tr/min.
:::

::: niveau BAC+1
Le moteur le plus répandu dans l'industrie est le **moteur asynchrone triphasé**. Son stator porte trois bobines décalées de 120°. Alimentées par les trois phases du réseau, elles créent un **champ magnétique tournant**. Ce champ tourne à la **vitesse de synchronisme** $n_s$, fixée par la fréquence et par le nombre de paires de pôles $p$.
:::

<!-- zone-niveau glissement : Première → BAC+1 -->
::: niveau Première
Le rotor est entraîné par ce champ, mais il tourne toujours un peu moins vite que lui : c'est pour cela que le moteur est dit **asynchrone**, c'est-à-dire « qui ne tourne pas en même temps ». Ce retard est indispensable. Comme le champ défile par rapport au rotor, il crée des courants électriques dans les barres conductrices du rotor ; ces courants, placés dans le champ, subissent des forces qui font tourner le rotor. Si le rotor tournait aussi vite que le champ, le champ ne défilerait plus par rapport à lui : plus de courant dans le rotor, donc plus d'effort de rotation. Ce phénomène, l'induction, n'est au programme de physique-chimie ni de Première ni de Terminale, en voie générale comme en STI2D.

On mesure ce retard par le **glissement** $g$ : l'écart entre la vitesse du champ et celle du rotor, divisé par la vitesse du champ. Exemple du cours : le champ tourne à 1 500 tr/min et le rotor à 1 450 tr/min ; l'écart vaut 50 tr/min, et $g = 50 \div 1\,500 \approx 0{,}033$, soit ≈ 3,3 %. Le glissement est un nombre sans unité, souvent donné en pourcentage : il vaut quelques pour cent pour un moteur en charge, 5 % pour le touret de l'exemple travaillé.
:::

::: niveau Terminale
Le rotor est entraîné par ce champ, mais il tourne toujours un peu moins vite que lui, d'où le nom de moteur **asynchrone**. C'est ce retard qui crée le couple : le champ défile par rapport au rotor, y fait naître des courants (c'est l'induction), et ces courants placés dans le champ subissent des forces qui entraînent le rotor. L'induction n'est pas au programme de physique-chimie de Terminale, ni en voie générale ni en STI2D.

L'écart relatif entre les deux vitesses s'appelle le **glissement** : $g = \dfrac{n_s - n}{n_s}$, sans unité. Exemple du cours : $n_s = 1\,500$ tr/min et $n = 1\,450$ tr/min donnent $g = 50 / 1\,500 \approx 0{,}033$, soit ≈ 3,3 % : quelques pour cent pour un moteur en charge.
:::

::: niveau BAC+1
Le rotor est entraîné par ce champ, mais il tourne toujours un peu moins vite : c'est ce retard qui crée des courants dans le rotor, donc le couple. L'écart relatif s'appelle le **glissement** $g$, de quelques pour cent.
:::

![Moteur asynchrone : trois bobines du stator, décalées de 120°, alimentées par les trois phases, créent un champ magnétique qui tourne à la vitesse de synchronisme, 1 500 tr/min pour 2 paires de pôles à 50 Hz ; le rotor l'entraîne un peu moins vite, 1 450 tr/min : c'est le glissement](img/mot-champ.svg)

::: facile
3 bobines entourent le moteur.
Elles créent un aimant invisible qui tourne.
Le rotor suit cet aimant.
Le rotor tourne un peu moins vite que l'aimant.
Cette petite différence s'appelle le **glissement**.
:::

## Du courant au couple

<!-- zone-niveau couple-courant : Première → BAC+1 -->
::: niveau Première
Pour faire tourner un arbre, la valeur de la force ne suffit pas : la distance entre la force et l'axe compte aussi, comme avec une clé plus ou moins longue. Une force $F$, tangente au tambour du convoyeur, appliquée à la distance $r$ de son axe, exerce un effet de rotation mesuré par le **couple** $C = F \times r$, en newtons-mètres (N·m). Exemple du cours (exercice 6) : la bande tire ≈ 3 316 N sur le tambour de rayon 0,2 m, ce qui correspond à un couple ≈ 663 N·m. La vitesse de rotation se mesure par la **vitesse angulaire** $\omega$ (lettre grecque « oméga ») : l'angle, en radians, dont l'arbre tourne chaque seconde. Un tour vaut $2\pi$ radians, donc à 1 450 tr/min, $\omega = 2\pi \times 1\,450 \div 60 \approx 151{,}8$ rad/s. Le couple et la vitesse angulaire ne sont pas au programme de physique-chimie de Première générale : ils sont étudiés en sciences de l'ingénieur dès la Première et en physique-chimie de Terminale STI2D ; le radian est vu en mathématiques en Première. La partie [la puissance d'une rotation](../fil-3-energie-puissance/puissance-rendement.md) du fil 3 en donne le détail.

La puissance mécanique sur l'arbre vaut $P = C \times \omega$. On la retrouve avec les outils de Première : la puissance est l'énergie transférée chaque seconde, et une force qui pousse dans le sens du mouvement, à la vitesse $v$, transfère chaque seconde le travail $F \times v$ ; la bande, qui tire ≈ 3 316 N à ≈ 1,52 m/s, reçoit ainsi ≈ 5 035 W. Pour une même puissance, un arbre lent exerce un grand couple et un arbre rapide un petit couple. Le moteur fournit ≈ 5 300 W à ≈ 151,8 rad/s, soit $5\,300 \div 151{,}8 \approx 35$ N·m ; le tambour reçoit presque autant, ≈ 5 035 W, mais tourne 20 fois moins vite : son couple vaut ≈ 663 N·m. C'est pourquoi on place un réducteur après le moteur : il divise la vitesse par 20 et multiplie le couple par $20 \times 0{,}95 = 19$ seulement, à cause de ses pertes.

Dans un moteur à courant continu, le couple est proportionnel à l'intensité du courant : $C = k \times I$. Exemple du cours (exercice 3) : avec $k = 0{,}6$ N·m/A, un courant de 9 A donne $0{,}6 \times 9 = 5{,}4$ N·m. Mesurer l'intensité, c'est donc mesurer l'effort que la machine demande au moteur. Le moteur n'est pas au programme de physique-chimie de la voie générale ; en Première STI2D, le modèle du moteur à courant continu est proposé comme exemple de mini-projet.
:::

::: niveau Terminale
La puissance mécanique sur l'arbre s'écrit $P = C \omega$, comme dans le [fil 3](../fil-3-energie-puissance/puissance-rendement.md) : $C$ est le **couple** sur l'arbre, en N·m, et $\omega$ la **vitesse angulaire**, en rad/s. Une force $F$ tangente au tambour, à la distance $r$ de l'axe, exerce le couple $C = F \times r$. Ni le couple ni la vitesse angulaire ne sont au programme de physique-chimie de Terminale générale ; la Terminale STI2D les étudie (moment d'un couple, relation entre vitesse linéaire et vitesse angulaire), ainsi que la caractéristique mécanique d'un moteur.

À puissance égale, un moteur lent donne un grand couple et un moteur rapide un petit couple. Exemple du cours (exercice 6) : le moteur fournit ≈ 5 300 W à ≈ 151,8 rad/s, soit ≈ 35 N·m ; le tambour reçoit ≈ 5 035 W mais tourne 20 fois moins vite, à ≈ 7,59 rad/s, soit ≈ 663 N·m. C'est pourquoi on place un réducteur après le moteur : il divise la vitesse et multiplie le couple, aux pertes près.

Dans un moteur à courant continu, le couple est proportionnel à l'intensité du courant, $C = k I$ : avec $k = 0{,}6$ N·m/A, 9 A donnent 5,4 N·m (exercice 3). Mesurer le courant, c'est mesurer l'effort que la machine demande au moteur. Ce modèle de moteur n'est pas au programme de physique-chimie de Terminale générale.
:::

::: niveau BAC+1
La puissance mécanique sur l'arbre s'écrit $P = C \omega$, comme dans le [fil 3](../fil-3-energie-puissance/puissance-rendement.md). À puissance égale, un moteur lent donne un grand couple et un moteur rapide un petit couple. C'est pourquoi on place un réducteur après le moteur : il divise la vitesse et multiplie le couple, aux pertes près.

Dans un moteur à courant continu, le couple est proportionnel au courant : mesurer le courant, c'est mesurer l'effort que la machine demande au moteur.
:::

::: facile
La puissance du moteur dépend de 2 choses.
La première est la force de rotation : le **couple**.
La seconde est la vitesse de rotation.
Un moteur lent peut tourner avec beaucoup de force.
:::

# Les formules

## La puissance électrique absorbée

En alternatif, la puissance absorbée tient compte du déphasage $\varphi$ entre courant et tension :

$$P = U \, I \cos \varphi \ \text{(monophasé)}$$

$$P = \sqrt{3} \, U \, I \cos \varphi \ \text{(triphasé, U entre phases)}$$

**Ce que cela représente.**

- **Données.** Un moteur triphasé sur 400 V absorbe 10 A avec $\cos \varphi = 0{,}85$.
- **Méthode.** On multiplie $\sqrt{3}$, la tension, le courant et le facteur de puissance.
- **Résultat.** $P = \sqrt{3} \, U \, I \cos \varphi = \sqrt{3} \times 400 \times 10 \times 0{,}85 \approx 5\,889$ W.
- **Interprétation.** Le câble et le disjoncteur se choisissent avec cette puissance électrique, pas avec celle de la plaque.

## Vitesse de synchronisme et glissement

$$n_s = \frac{60 \, f}{p} \qquad g = \frac{n_s - n}{n_s}$$

**Ce que cela représente.**

- **Données.** Un moteur à 2 paires de pôles sur 50 Hz tourne à 1 450 tr/min.
- **Méthode.** On calcule la vitesse du champ, puis l'écart relatif du rotor.
- **Résultat.** $n_s = 60 \times 50 / 2 = 1\,500$ tr/min et $g = 50 / 1\,500 \approx 3{,}3$ %.
- **Interprétation.** Le variateur change $f$, donc $n_s$ : c'est ainsi qu'on règle la vitesse d'un moteur asynchrone.

![Vitesse de synchronisme d'un moteur à 2 paires de pôles en fonction de la fréquence du variateur : n s = 30 × f ; 1 500 tr/min à 50 Hz, 750 tr/min à 25 Hz, 3 000 tr/min à 100 Hz](img/mot-variateur.svg)

## Puissance utile, couple et rendements

$$P_u = \eta \, P_{\text{abs}} \qquad C = \frac{P_u}{\omega} \qquad \omega = \frac{2\pi N}{60}$$

Pour une chaîne de blocs en série :

$$\eta_{\text{total}} = \eta_1 \times \eta_2 \times \dots \times \eta_k$$

Pour un moteur à courant continu :

$$C = k \, I$$

**Ce que cela représente.**

- **Données.** Le moteur précédent a un rendement de 0,9 et tourne à 1 450 tr/min.
- **Méthode.** On calcule la puissance utile, la pulsation en rad/s, puis le couple.
- **Résultat.** $P_u = 0{,}9 \times 5\,889 \approx 5\,300$ W, $\omega \approx 151{,}8$ rad/s, $C \approx 35$ N·m.
- **Interprétation.** La vitesse doit être en radians par seconde : avec 1 450, le couple serait près de 10 fois trop petit.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $U$ | tension efficace entre phases, en V | 400 V |
| $I$ | courant efficace de ligne, en A | 10 A |
| $\cos \varphi$ | facteur de puissance | 0,85 pour un moteur chargé |
| $f$ | fréquence d'alimentation, en Hz | 50 Hz ; 25 Hz par le variateur |
| $p$ | nombre de paires de pôles | 2, soit 1 500 tr/min à 50 Hz |
| $n_s$, $n$ | vitesses du champ et du rotor, en tr/min | 1 500 et 1 450 tr/min |
| $g$ | glissement | ≈ 3,3 % |
| $\eta$ | rendement | 0,9 pour le moteur |
| $C$ | couple sur l'arbre, en N·m | ≈ 35 N·m |
| $k$ | constante de couple d'un moteur à courant continu, en N·m/A | 0,6 N·m/A |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    O["Loi d'Ohm<br/>P = U I (2nde)"] --> N["Moteurs<br/>électriques (BUT)"]
    S["Signaux<br/>sinusoïdaux (Tle)"] --> N
    E["Puissance et<br/>rendement (fil 3)"] --> N
    T["Transmissions<br/>(maths)"] --> N
    N --> A["Asservissements<br/>(BUT)"]
    click O href "tension-courant-ohm.md"
    click S href "signaux-sinusoidaux.md"
    click E href "../fil-3-energie-puissance/puissance-rendement.md"
    click T href "../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md"
    click A href "asservissements.md"
```

Le cours de Seconde de ce site, [loi d'Ohm, puissance et énergie électriques](tension-courant-ohm.md), rappelait $P = U I$, vue au collège. Le cours de Terminale de ce site sur les [signaux sinusoïdaux](signaux-sinusoidaux.md) a apporté la valeur efficace et le déphasage : la puissance devient $U I \cos \varphi$, puis $\sqrt{3} \, U I \cos \varphi$ en triphasé. La relation $P = C \omega$ et les rendements en cascade viennent du [fil 3](../fil-3-energie-puissance/puissance-rendement.md) ; le rapport du réducteur, des [transmissions](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md) étudiées en maths.

La suite du fil : les [asservissements](asservissements.md). Un capteur mesure la vitesse ou la position de ce moteur, et une boucle corrige sa commande.

# Exemple travaillé

**Un touret à meuler est branché sur le secteur monophasé.** Sa plaque indique 230 V, 4 A, $\cos \varphi = 0{,}8$, rendement 0,75, 2 850 tr/min, 1 paire de pôles. On cherche la puissance absorbée, la puissance utile, le couple et le glissement.

**Étape 1, la puissance absorbée.**

$$P_{\text{abs}} = U \, I \cos \varphi = 230 \times 4 \times 0{,}8 = 736 \text{ W}$$

**Étape 2, la puissance utile.**

$$P_u = \eta \, P_{\text{abs}} = 0{,}75 \times 736 = 552 \text{ W}$$

Les 184 W restants chauffent le moteur.

**Étape 3, le couple.** $\omega = 2\pi N / 60 = 2\pi \times 2\,850 / 60 \approx 298{,}5$ rad/s, donc :

$$C = \frac{P_u}{\omega} \approx \frac{552}{298{,}5} \approx 1{,}85 \text{ N·m}$$

**Étape 4, le glissement.** Avec $p = 1$ : $n_s = 60 \, f / p = 60 \times 50 / 1 = 3\,000$ tr/min, et :

$$g = \frac{n_s - n}{n_s} = \frac{3\,000 - 2\,850}{3\,000} = 0{,}05$$

Le glissement vaut 5 % : une valeur courante pour un petit moteur.

![Touret à meuler monophasé : 736 W absorbés au réseau ; le moteur perd 184 W en chaleur ; 552 W arrivent sur l'arbre ; à 2 850 tr/min, soit ≈ 298,5 rad/s, le couple vaut ≈ 1,85 N·m](img/mot-graphe-ex.svg)

**Sur le schéma.**

- **La bande bleue.** Sa largeur est proportionnelle à la puissance : 736 W entrent, 552 W sortent sur l'arbre.
- **La flèche rouge.** Les 184 W perdus en chaleur dans le moteur.
- **Interprétation.** Le couple se calcule avec la puissance utile, celle qui sort sur l'arbre, jamais avec la puissance absorbée.

# Pièges classiques

> **Piège classique** : oublier $\sqrt{3}$ en triphasé, ou l'ajouter en monophasé. Sur 400 V triphasé, oublier $\sqrt{3}$ divise la puissance par ≈ 1,73 : le moteur choisi sera trop petit.

> **Piège n°2** : confondre puissance absorbée et puissance utile. La plaque d'un moteur donne la puissance mécanique utile ; le câble et la protection se dimensionnent avec la puissance électrique absorbée, plus grande.

> **Piège n°3** : calculer $C = P / \omega$ avec la vitesse en tr/min. Il faut des radians par seconde : $\omega = 2\pi N / 60$. Avec 1 450 au lieu de ≈ 151,8, le couple est presque 10 fois trop petit.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire la plaque d'un moteur asynchrone

**Difficulté : 1/5**

**Énoncé.** La plaque signalétique d'un moteur asynchrone de perceuse à colonne indique : 4 pôles, 50 Hz, 1 440 tr/min.

1. Combien le moteur a-t-il de paires de pôles ? Calculer sa vitesse de synchronisme.
2. Calculer son glissement.
3. Le même moteur est exporté au Canada, où le réseau est à 60 Hz. Calculer sa nouvelle vitesse de synchronisme.

**Solution**

1. **Synchronisme.** 4 pôles font 2 paires : $p = 2$, donc $n_s = 60 \times 50 / 2 = 1\,500$ tr/min.
2. **Glissement.** $g = (1\,500 - 1\,440) / 1\,500 = 0{,}04$, soit 4 %.
3. **À 60 Hz.** $n_s = 60 \times 60 / 2 = 1\,800$ tr/min.

::: demonstration

**Données.** 4 pôles, soit $p = 2$ ; $f = 50$ Hz, puis 60 Hz ; $n = 1\,440$ tr/min.

**On cherche.** La vitesse de synchronisme $n_s$ à 50 Hz et à 60 Hz, et le glissement $g$ à 50 Hz.

**Raisonnement.** Démonstration directe : on applique les deux formules du cours, $n_s = 60 f / p$ puis $g = (n_s - n) / n_s$.

**Étape 1, vitesse du champ.**

$$n_s = \frac{60 \, f}{p} = \frac{60 \times 50}{2} = 1\,500 \text{ tr/min}$$

**Étape 2, glissement.** Le rotor tourne 60 tr/min moins vite que le champ :

$$g = \frac{n_s - n}{n_s} = \frac{1\,500 - 1\,440}{1\,500} = 0{,}04$$

**Étape 3, réseau à 60 Hz.**

$$n_s = \frac{60 \times 60}{2} = 1\,800 \text{ tr/min}$$

**Conclusion.** Le champ tourne à 1 500 tr/min à 50 Hz, le rotor glisse de 4 % ; sur un réseau à 60 Hz, le champ tourne à 1 800 tr/min.

:::

```python run
POLES = 4
SPEED_RPM = 1440
FREQUENCIES_HZ = (50, 60)


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


pole_pairs = POLES // 2
for frequency in FREQUENCIES_HZ:
    print(f"{frequency} Hz : vitesse de synchronisme {fr(60 * frequency / pole_pairs)} tr/min")
sync_speed = 60 * FREQUENCIES_HZ[0] / pole_pairs
slip = (sync_speed - SPEED_RPM) / sync_speed
print(f"glissement à 50 Hz : {fr(slip * 100, 1)} %")
```

![Exercice 1 : vitesse de synchronisme d'un moteur à 2 paires de pôles, n s = 30 × f ; 1 500 tr/min à 50 Hz et 1 800 tr/min à 60 Hz ; le rotor tourne à 1 440 tr/min, glissement 4 %](img/mot-plaque.svg)

**Sur le graphe.**

- **La droite bleue.** La vitesse du champ est proportionnelle à la fréquence : 30 tr/min par hertz.
- **Le point rouge.** Le rotor tourne à 1 440 tr/min, juste sous les 1 500 tr/min du champ.
- **Interprétation.** Le glissement de 4 % est l'écart qui permet au champ d'induire des courants dans le rotor, donc de créer le couple.

## Exercice 2 — La chaîne d'un axe de fraiseuse

**Difficulté : 2/5**

L'axe d'une fraiseuse à commande numérique est entraîné par un variateur ($\eta = 0{,}97$), un moteur ($\eta = 0{,}88$), un réducteur ($\eta = 0{,}95$) et une vis à billes ($\eta = 0{,}9$). L'outil a besoin de 2 500 W.

1. Calculer le rendement total de la chaîne.
2. Quelle puissance l'axe absorbe-t-il au réseau ?
3. Quelle puissance perd chaque bloc ?

**Solution**

1. $\eta = 0{,}97 \times 0{,}88 \times 0{,}95 \times 0{,}9 \approx 0{,}73$.

2. On remonte la chaîne en divisant : $P = 2\,500 / 0{,}729\,828 \approx 3\,425$ W.

3. Le variateur perd ≈ 103 W, le moteur ≈ 399 W, le réducteur ≈ 146 W, la vis à billes ≈ 278 W.

::: demonstration

**Données.** Rendements : 0,97 ; 0,88 ; 0,95 ; 0,9. Puissance à l'outil : 2 500 W.

**On cherche.** Le rendement total $\eta$, la puissance $P$ absorbée au réseau et la perte de chaque bloc.

**Raisonnement.** Démonstration directe : chaque bloc reçoit la puissance utile du précédent, donc les rendements se multiplient ; on remonte la chaîne en divisant, puis on la descend en multipliant.

**Rendement total.**

:::: calcul Rendement de la chaîne
- [3] Les rendements des blocs en série se multiplient :

  $$\eta = \eta_1 \times \eta_2 \times \eta_3 \times \eta_4$$

- [4] On multiplie de proche en proche : $\eta_1 \, \eta_2 = 0{,}97 \times 0{,}88 = 0{,}8536$ ; $\eta_1 \, \eta_2 \, \eta_3 = 0{,}8536 \times 0{,}95 = 0{,}810\,92$ ; $\eta = 0{,}810\,92 \times 0{,}9 = 0{,}729\,828 \approx 0{,}7298$.
- [1] Le rendement total vaut environ 0,73.

::::

**Puissance absorbée.**

:::: calcul Puissance au réseau
- [3] La puissance utile vaut $P_u = \eta \, P$ ; on divise les deux membres par $\eta$, non nul :

  $$P = \frac{P_u}{\eta}$$

- [4] Avec $P_u = 2\,500$ W et $\eta = 0{,}729\,828$ : $P = 2\,500 / 0{,}729\,828 \approx 3\,425{,}5$ W.
- [1] L'axe absorbe environ 3 425 W.

::::

**Pertes par bloc.** Chaque bloc fournit $P_{\text{sortie}} = \eta \, P_{\text{entrée}}$ et perd $P_{\text{entrée}} - P_{\text{sortie}}$. On descend la chaîne : $3\,425{,}5 \times 0{,}97 \approx 3\,322{,}7$ W, perte ≈ 102,8 W ; $\times 0{,}88 \approx 2\,924{,}0$ W, perte ≈ 398,7 W ; $\times 0{,}95 \approx 2\,777{,}8$ W, perte ≈ 146,2 W ; $\times 0{,}9 \approx 2\,500$ W, perte ≈ 277,8 W.

**Conclusion.** Le rendement total vaut ≈ 0,73 ; l'axe absorbe ≈ 3 425 W pour 2 500 W à l'outil ; le moteur est le bloc qui perd le plus, ≈ 399 W.

:::

```python run
rendements = {"variateur": 0.97, "moteur": 0.88, "réducteur": 0.95, "vis à billes": 0.9}
puissance_outil = 2500    # en W

eta_total = 1
for eta in rendements.values():
    eta_total *= eta
puissance = puissance_outil / eta_total
print(f"η total = {eta_total:.2f} ; puissance au réseau : {puissance:.0f} W")
for nom, eta in rendements.items():
    print(f"{nom} : perte {puissance * (1 - eta):.0f} W")
    puissance *= eta
```

![Axe de fraiseuse : ≈ 3 425 W absorbés au réseau ; le variateur perd ≈ 103 W, le moteur ≈ 399 W, le réducteur ≈ 146 W, la vis à billes ≈ 278 W ; 2 500 W arrivent à l'outil ; rendement total ≈ 0,73](img/mot-graphe-ex1.svg)

**Sur le schéma.**

- **La bande bleue.** Elle maigrit à chaque bloc : ≈ 3 425 W au réseau, 2 500 W à l'outil.
- **Les flèches rouges.** Ce sont les pertes de chaque bloc ; la plus grosse est celle du moteur.
- **Interprétation.** Pour descendre la chaîne, on multiplie par les rendements ; pour la remonter, on divise.

## Exercice 3 — Surveiller la charge par le courant

**Difficulté : 3/5**

Un axe est entraîné par un moteur à courant continu de constante de couple $k = 0{,}6$ N·m/A. À vide, il absorbe 2 A ; en coupe, 9 A. L'automate déclenche une alarme de surcharge à 12 A.

1. Calculer le couple à vide et en coupe.
2. À quel couple correspond le seuil d'alarme ?
3. Un bourrage de copeaux freine l'axe : le courant monte à 14 A. Que se passe-t-il ?

**Solution**

1. À vide : $0{,}6 \times 2 = 1{,}2$ N·m, ce sont les frottements. En coupe : $0{,}6 \times 9 = 5{,}4$ N·m.

2. $0{,}6 \times 12 = 7{,}2$ N·m.

3. $0{,}6 \times 14 = 8{,}4$ N·m, au-delà de 7,2 N·m : l'alarme se déclenche et l'automate arrête l'axe avant que le moteur ne chauffe trop.

::: demonstration

**Données.** $k = 0{,}6$ N·m/A ; courants : 2 A, 9 A, 14 A ; seuil : 12 A.

**On cherche.** Le couple dans chaque cas, et si le bourrage dépasse le seuil d'alarme.

**Raisonnement.** Démonstration directe : on applique $C = k \, I$ à chaque courant, puis on compare le couple du bourrage à celui du seuil.

:::: calcul Couples de l'axe
- [3] Le couple d'un moteur à courant continu est proportionnel au courant :

  $$C = k \, I$$

- [4] À vide : $0{,}6 \times 2 = 1{,}2$ N·m ; en coupe : $0{,}6 \times 9 = 5{,}4$ N·m.
- [4] Au seuil : $0{,}6 \times 12 = 7{,}2$ N·m ; au bourrage : $0{,}6 \times 14 = 8{,}4$ N·m.
- [1] Le bourrage demande 8,4 N·m, plus que les 7,2 N·m du seuil.

::::

**Conclusion.** Le couple vaut 1,2 N·m à vide et 5,4 N·m en coupe ; le seuil correspond à 7,2 N·m ; le bourrage, 8,4 N·m, déclenche l'alarme.

:::

```python run
k = 0.6         # constante de couple, en N·m/A
seuil = 12      # courant d'alarme, en A

for nom, courant in (("à vide", 2), ("coupe", 9), ("bourrage", 14)):
    alarme = "alarme" if courant > seuil else "normal"
    print(f"{nom} : {courant} A -> {k * courant:.1f} N·m ({alarme})")
print(f"seuil : {k * seuil:.1f} N·m")
```

![Moteur à courant continu d'axe : le couple vaut C = 0,6 × I ; à vide, 2 A et 1,2 N·m ; en coupe, 9 A et 5,4 N·m ; au bourrage, 14 A et 8,4 N·m, au-delà du seuil d'alarme de 12 A, soit 7,2 N·m](img/mot-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** C'est $C = 0{,}6 \times I$ : le couple suit le courant.
- **La zone rouge.** Au-delà de 12 A, l'automate arrête l'axe.
- **Interprétation.** Le courant du moteur sert de capteur de couple : c'est le principe de la surveillance de charge des machines à commande numérique.

## Exercice 4 — Ralentir un ventilateur d'aspiration

**Difficulté : 3/5**

**Énoncé.** Le moteur asynchrone de l'aspiration d'un îlot de soudage a 2 paires de pôles. Sur le réseau à 50 Hz, il tourne à 1 450 tr/min et fournit un couple de 35 N·m. On l'alimente par un variateur. On admet que, à couple égal, le variateur garde le même écart de vitesse entre le champ et le rotor, ici 50 tr/min.

1. Le variateur règle la fréquence à 30 Hz. Calculer la vitesse de synchronisme, la vitesse du rotor et le glissement.
2. Calculer la puissance utile à 50 Hz et à 30 Hz, avec un couple de 35 N·m.
3. Quelle fréquence faut-il régler pour que le rotor tourne à 1 200 tr/min ?

**Solution**

1. **À 30 Hz.** $n_s = 60 \times 30 / 2 = 900$ tr/min, $n = 900 - 50 = 850$ tr/min et $g = 50 / 900 \approx 5{,}6$ %.
2. **Puissances.** À 50 Hz, $\omega \approx 151{,}8$ rad/s et $P_u = 35 \, \omega \approx 5\,315$ W. À 30 Hz, $\omega \approx 89{,}0$ rad/s et $P_u \approx 3\,115$ W.
3. **Réglage.** Il faut $n_s = 1\,200 + 50 = 1\,250$ tr/min, donc $f = 1\,250 \times 2 / 60 \approx 41{,}7$ Hz.

::: demonstration

**Données.** $p = 2$ ; écart $n_s - n = 50$ tr/min ; $C = 35$ N·m ; fréquences 50 Hz et 30 Hz ; vitesse visée 1 200 tr/min.

**On cherche.** La vitesse et le glissement à 30 Hz, la puissance utile aux deux fréquences, puis la fréquence qui donne 1 200 tr/min.

**Raisonnement.** Démonstration directe : on calcule la vitesse du champ, on retranche l'écart constant, puis on applique $P_u = C \, \omega$ ; pour la dernière question, on remonte la formule $n_s = 60 f / p$.

**Étape 1, vitesse à 30 Hz.** La vitesse du champ vaut $n_s = 60 \times 30 / 2 = 900$ tr/min. Le rotor tourne à $n = 850$ tr/min, et le glissement vaut :

$$g = \frac{n_s - n}{n_s} = \frac{50}{900} \approx 0{,}056$$

**Étape 2, puissance utile.** On convertit la vitesse en radians par seconde, $\omega = 2\pi n / 60$, puis on multiplie par le couple :

$$P_{u,50} = 35 \times \frac{2\pi \times 1\,450}{60} \approx 5\,315 \text{ W}$$

À 30 Hz, le même calcul avec 850 tr/min donne :

$$P_{u,30} = 35 \times \frac{2\pi \times 850}{60} \approx 3\,115 \text{ W}$$

**Étape 3, fréquence à régler.** On isole $f$ dans $n_s = 60 f / p$ :

$$f = \frac{p \, n_s}{60} = \frac{2 \times 1\,250}{60} \approx 41{,}7 \text{ Hz}$$

**Conclusion.** À 30 Hz, le rotor tourne à 850 tr/min avec un glissement d'environ 5,6 % et la puissance utile tombe à environ 3 115 W ; pour 1 200 tr/min, il faut régler environ 41,7 Hz.

:::

```python run
from math import pi

POLE_PAIRS = 2
SPEED_GAP_RPM = 50
TORQUE_NM = 35
TARGET_RPM = 1200


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


for frequency in (50, 30):
    sync_speed = 60 * frequency / POLE_PAIRS
    speed = sync_speed - SPEED_GAP_RPM
    useful_power = TORQUE_NM * 2 * pi * speed / 60
    print(f"{frequency} Hz : n s = {fr(sync_speed)} tr/min ; n = {fr(speed)} tr/min ; "
          f"g = {fr(SPEED_GAP_RPM / sync_speed * 100, 1)} % ; P u = {fr(useful_power)} W")
needed_frequency = POLE_PAIRS * (TARGET_RPM + SPEED_GAP_RPM) / 60
print(f"pour {TARGET_RPM} tr/min : f = {fr(needed_frequency, 1)} Hz")
```

![Exercice 4 : caractéristiques couple-vitesse du moteur à 50 Hz et à 30 Hz, deux droites parallèles qui coupent l'axe des vitesses à 1 500 et à 900 tr/min ; au couple de 35 N·m, le rotor tourne à 1 450 et à 850 tr/min](img/mot-ventilateur.svg)

**Sur le graphe.**

- **Les deux droites.** Près du point de fonctionnement, le couple croît comme l'écart entre le champ et le rotor ; le variateur décale la droite sans changer sa pente.
- **La ligne pointillée.** Le couple de 35 N·m coupe les droites à 1 450 tr/min et à 850 tr/min.
- **Interprétation.** Le variateur déplace la vitesse du champ ; le rotor suit, toujours 50 tr/min en dessous.

## Exercice 5 — Le moteur à courant continu d'un tapis d'évacuation

**Difficulté : 4/5**

**Énoncé.** Un tapis d'évacuation des copeaux est entraîné par un moteur à courant continu alimenté sous $U = 48$ V. Son induit a une résistance $R = 1{,}5$ Ω et sa constante vaut $k = 0{,}8$ N·m/A, ou V·s/rad. On utilise le modèle suivant : $U = R I + E$, avec la force électromotrice $E = k \, \omega$ et le couple $C = k \, I$. On néglige les pertes mécaniques.

1. Le tapis demande un couple de 4 N·m. Calculer le courant, la force électromotrice et la vitesse du moteur en tr/min.
2. Calculer la puissance absorbée, la puissance utile $C \, \omega$, les pertes par effet Joule et le rendement.
3. Des copeaux s'accumulent : le couple double. Calculer la nouvelle vitesse et dire de combien elle baisse.

**Solution**

1. **Point de marche.** $I = 4 / 0{,}8 = 5$ A, $E = 48 - 1{,}5 \times 5 = 40{,}5$ V, $\omega = 40{,}5 / 0{,}8 \approx 50{,}6$ rad/s, soit ≈ 483 tr/min.
2. **Bilan.** $P_{\text{abs}} = 48 \times 5 = 240$ W ; $P_u = 4 \times 50{,}625 = 202{,}5$ W ; Joule : $1{,}5 \times 5^2 = 37{,}5$ W ; $\eta \approx 0{,}84$.
3. **Couple doublé.** $I = 10$ A, $E = 33$ V, $\omega = 41{,}25$ rad/s, soit ≈ 394 tr/min : la vitesse baisse d'environ 18,5 %.

::: demonstration

**Données.** $U = 48$ V ; $R = 1{,}5$ Ω ; $k = 0{,}8$ N·m/A ; $C = 4$ N·m, puis 8 N·m.

**On cherche.** Le courant, la vitesse, le bilan de puissance et le rendement, puis la baisse de vitesse quand le couple double.

**Raisonnement.** Démonstration directe : le couple donne le courant, la loi des mailles donne la force électromotrice, la force électromotrice donne la vitesse ; on vérifie ensuite que la puissance se conserve.

**Étape 1, courant et vitesse.** De $C = k I$, on tire $I = C / k = 5$ A. La loi des mailles de l'induit donne :

$$E = U - R I = 48 - 1{,}5 \times 5 = 40{,}5 \text{ V}$$

Puis $\omega = E / k \approx 50{,}6$ rad/s, et $n = 60 \, \omega / (2\pi) \approx 483$ tr/min.

**Étape 2, bilan de puissance.** On multiplie la loi des mailles par $I$ :

$$U I = R I^2 + E I$$

Comme $E I = k \omega I = C \omega$, la puissance absorbée $U I = 240$ W se partage entre les pertes Joule $R I^2 = 37{,}5$ W et la puissance utile $C \omega = 202{,}5$ W. Le rendement vaut $202{,}5 / 240 \approx 0{,}844$.

**Étape 3, couple doublé.** $I = 8 / 0{,}8 = 10$ A, donc $E = 48 - 15 = 33$ V et $\omega = 33 / 0{,}8 = 41{,}25$ rad/s, soit ≈ 394 tr/min. La baisse relative vaut $(50{,}625 - 41{,}25) / 50{,}625 \approx 0{,}185$.

**Conclusion.** Le moteur tourne à environ 483 tr/min avec un rendement d'environ 84 % ; si le couple double, il ralentit d'environ 18,5 % et chauffe 4 fois plus, car les pertes Joule passent à 150 W.

:::

```python run
from math import pi

SUPPLY_V = 48
RESISTANCE_OHM = 1.5
MOTOR_CONSTANT = 0.8        # N·m/A, ou V·s/rad
TORQUES_NM = (4, 8)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


speeds = []
for torque in TORQUES_NM:
    current = torque / MOTOR_CONSTANT
    emf = SUPPLY_V - RESISTANCE_OHM * current
    omega = emf / MOTOR_CONSTANT
    speeds.append(omega)
    absorbed = SUPPLY_V * current
    joule = RESISTANCE_OHM * current ** 2
    useful = torque * omega
    print(f"C = {torque} N·m : I = {fr(current)} A ; E = {fr(emf)} V ; "
          f"n = {fr(omega * 60 / (2 * pi), 0)} tr/min")
    print(f"   absorbée {fr(absorbed)} W = Joule {fr(joule)} W + utile {fr(useful)} W ; "
          f"rendement {fr(useful / absorbed, 3)}")
print(f"baisse de vitesse : {fr((speeds[0] - speeds[1]) / speeds[0] * 100)} %")
```

![Exercice 5 : vitesse du moteur à courant continu en fonction du couple, droite qui part de 573 tr/min à vide ; à 4 N·m, 483 tr/min ; à 8 N·m, 394 tr/min](img/mot-courant-continu.svg)

**Sur le graphe.**

- **La droite bleue.** La vitesse baisse quand le couple monte, car la chute de tension $R I$ dans l'induit grandit.
- **Le point de départ.** À vide, $E = 48$ V et la vitesse vaut $48 / 0{,}8 = 60$ rad/s, soit ≈ 573 tr/min.
- **Interprétation.** Doubler le couple fait perdre environ 89 tr/min : le moteur à courant continu ralentit sous la charge, ce que corrige un asservissement de vitesse.

## Exercice 6 — Le moteur d'un convoyeur

**Difficulté : 4/5**

Un convoyeur est entraîné par un moteur asynchrone triphasé : 400 V, 10 A, $\cos \varphi = 0{,}85$, rendement 0,9, 1 450 tr/min, 2 paires de pôles, sur 50 Hz. Un réducteur de rapport $1/20$ et de rendement 0,95 fait tourner un tambour de rayon 0,2 m.

![Convoyeur : un moteur asynchrone de 1 450 tr/min entraîne un réducteur de rapport 1/20, qui fait tourner le tambour de rayon 0,2 m ; la bande tire la charge](img/mot-montage.svg)

1. Calculer la puissance absorbée et la puissance utile du moteur.
2. Calculer le couple du moteur et son glissement.
3. Calculer la vitesse, la puissance et le couple du tambour.
4. Calculer l'effort de traction et la vitesse de la bande.

**Solution**

1. $P_{\text{abs}} = \sqrt{3} \times 400 \times 10 \times 0{,}85 \approx 5\,889$ W ; $P_u = 0{,}9 \times 5\,889 \approx 5\,300$ W.

2. $\omega = 2\pi \times 1\,450 / 60 \approx 151{,}8$ rad/s, donc $C = 5\,300 / 151{,}8 \approx 35$ N·m. $n_s = 1\,500$ tr/min, donc $g = 50 / 1\,500 \approx 3{,}3$ %.

3. Le tambour tourne à $1\,450 / 20 = 72{,}5$ tr/min, soit ≈ 7,59 rad/s. Il reçoit $0{,}95 \times 5\,300 = 5\,035$ W, donc un couple de $5\,035 / 7{,}59 \approx 663$ N·m.

4. Effort : $F = C_t / r \approx 663{,}2 / 0{,}2 \approx 3\,316$ N. Vitesse : $v = \omega_t \, r \approx 7{,}59 \times 0{,}2 \approx 1{,}52$ m/s.

::: demonstration

**Données.** $U = 400$ V ; $I = 10$ A ; $\cos \varphi = 0{,}85$ ; $\eta_m = 0{,}9$ ; $N = 1\,450$ tr/min ; $p = 2$ ; $f = 50$ Hz ; réducteur $1/20$, $\eta_r = 0{,}95$ ; $r = 0{,}2$ m.

**On cherche.** Les puissances, le couple et le glissement du moteur ; la vitesse, la puissance et le couple du tambour ; l'effort et la vitesse de la bande.

**Raisonnement.** Démonstration directe : on suit la chaîne de la prise au tambour, avec $P = \sqrt{3} \, U \, I \cos \varphi$, les rendements, puis $P = C \, \omega$ à chaque arbre.

**Puissances du moteur.**

:::: calcul Puissance absorbée et utile
- [3] En triphasé :

  $$P_{\text{abs}} = \sqrt{3} \, U \, I \cos \varphi \qquad P_u = \eta_m \, P_{\text{abs}}$$

- [4] $P_{\text{abs}} = \sqrt{3} \times 400 \times 10 \times 0{,}85 \approx 5\,889$ W, puis $P_u \approx 0{,}9 \times 5\,889 \approx 5\,300$ W.
- [1] Le moteur absorbe ≈ 5 889 W et fournit ≈ 5 300 W sur l'arbre.

::::

**Couple et glissement.**

:::: calcul Couple du moteur
- [3] Sur l'arbre, $P_u = C \, \omega$ ; on divise par $\omega$, non nul. Un tour vaut $2\pi$ rad et une minute 60 s :

  $$C = \frac{P_u}{\omega} \qquad \omega = \frac{2\pi N}{60}$$

- [4] $\omega = 2\pi \times 1\,450 / 60 \approx 151{,}84$ rad/s, et $C \approx 5\,300 / 151{,}84 \approx 34{,}9$ N·m.
- [1] Le couple du moteur vaut environ 35 N·m.

::::

:::: calcul Glissement
- [3] La vitesse du champ et le glissement valent :

  $$n_s = \frac{60 \, f}{p} \qquad g = \frac{n_s - n}{n_s}$$

- [4] $n_s = 60 \times 50 / 2 = 1\,500$ tr/min, et $g = (1\,500 - 1\,450) / 1\,500 \approx 0{,}0333$.
- [1] Le glissement vaut environ 3,3 %.

::::

**Tambour.**

:::: calcul Couple du tambour
- [3] Le réducteur divise la vitesse et prélève ses pertes :

  $$\omega_t = \frac{\omega}{20} \qquad P_t = \eta_r \, P_u \qquad C_t = \frac{P_t}{\omega_t}$$

- [4] $\omega_t = 151{,}84 / 20 \approx 7{,}592$ rad/s, soit 72,5 tr/min ; $P_t = 0{,}95 \times 5\,300 = 5\,035$ W.
- [2] $C_t = 5\,035 / 7{,}592 \approx 663{,}2$ N·m.
- [1] Le tambour tourne à 72,5 tr/min avec un couple d'environ 663 N·m.

::::

**Bande.**

:::: calcul Effort et vitesse de la bande
- [3] La force de la bande est tangente au tambour, donc $C_t = F \, r$ ; on divise par $r$. La bande ne glisse pas sur le tambour, donc sa vitesse est celle de sa surface :

  $$F = \frac{C_t}{r} \qquad v = \omega_t \, r$$

- [4] $F = 663{,}2 / 0{,}2 \approx 3\,316$ N et $v = 7{,}592 \times 0{,}2 \approx 1{,}52$ m/s.
- [1] La bande tire ≈ 3 316 N à ≈ 1,52 m/s ; on retrouve $F \, v \approx 5\,035$ W.

::::

**Conclusion.** Le moteur absorbe ≈ 5 889 W et fournit ≈ 5 300 W, soit ≈ 35 N·m avec un glissement ≈ 3,3 % ; le tambour reçoit ≈ 5 035 W, soit ≈ 663 N·m à 72,5 tr/min ; la bande tire ≈ 3 316 N à ≈ 1,52 m/s.

:::

```python run
import math

tension, courant, cos_phi = 400, 10, 0.85
eta_moteur, vitesse, paires, frequence = 0.9, 1450, 2, 50
rapport, eta_reducteur, rayon = 20, 0.95, 0.2

p_abs = math.sqrt(3) * tension * courant * cos_phi
p_u = eta_moteur * p_abs
omega = 2 * math.pi * vitesse / 60
n_s = 60 * frequence / paires
print(f"P abs = {p_abs:.0f} W ; P u = {p_u:.0f} W ; C = {p_u / omega:.1f} N·m")
print(f"glissement : {100 * (n_s - vitesse) / n_s:.1f} %")

omega_t = omega / rapport
p_t = eta_reducteur * p_u
c_t = p_t / omega_t
print(f"tambour : {vitesse / rapport:.1f} tr/min, {p_t:.0f} W, {c_t:.0f} N·m")
print(f"bande : {c_t / rayon:.0f} N à {omega_t * rayon:.2f} m/s")
```

![Convoyeur : ≈ 5 889 W absorbés au réseau ; le moteur perd ≈ 589 W, il reste ≈ 5 300 W sur l'arbre, soit ≈ 35 N·m à 1 450 tr/min ; le réducteur perd ≈ 265 W, il reste ≈ 5 035 W au tambour, soit ≈ 663 N·m à 72,5 tr/min ; la bande tire ≈ 3 316 N à ≈ 1,52 m/s](img/mot-graphe-ex3.svg)

**Sur le schéma.**

- **La bande bleue.** ≈ 5 889 W entrent au réseau, ≈ 5 300 W sortent sur l'arbre, ≈ 5 035 W arrivent au tambour.
- **Les flèches rouges.** Le moteur perd ≈ 589 W, le réducteur ≈ 265 W.
- **Les nombres violets.** Le réducteur divise la vitesse par 20 et multiplie le couple par $20 \times 0{,}95 = 19$ : ≈ 35 N·m deviennent ≈ 663 N·m.
- **Interprétation.** La puissance se conserve aux pertes près ; seul le partage entre couple et vitesse change d'un bloc à l'autre.

## Exercice 7 — Motoriser un palan d'atelier (exercice pivot : choisir le moteur et le réducteur)

**Difficulté : 5/5**

**Énoncé.** On motorise un palan qui lève une charge de 500 kg à la vitesse de 0,25 m/s. Le câble s'enroule sur un tambour de diamètre 200 mm. On prend une accélération de la pesanteur de 9,81 m/s². Entre le moteur et le tambour, un réducteur a un rendement de 0,9. Le catalogue propose des moteurs asynchrones à 4 pôles, 1 430 tr/min, de puissances 1,1 kW, 1,5 kW et 2,2 kW, et des réducteurs de rapports 1/40, 1/50 et 1/60.

![Exercice 7 : palan d'atelier ; le moteur à 1 430 tr/min entraîne un réducteur de rendement 0,9, qui fait tourner le tambour de diamètre 200 mm ; le câble lève une charge de 500 kg à 0,25 m/s](img/mot-palan.svg)

**Rappel.** [Proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : un réducteur de rapport $1/60$ divise la vitesse par 60 ; la vitesse de sortie est proportionnelle à la vitesse d'entrée.

**Rappel.** [Radians et vitesse périphérique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) : $\omega = 2\pi N / 60$, en rad/s, et un point à la distance $r$ de l'axe avance à $v = r \, \omega$.

1. Calculer la puissance mécanique nécessaire pour lever la charge, puis la puissance que le moteur doit fournir. Choisir le moteur.
2. Calculer la vitesse de rotation du tambour en tr/min. Choisir le réducteur et calculer la vitesse de levage obtenue.
3. Calculer le couple sur le tambour, puis le couple demandé au moteur. Le comparer au couple nominal du moteur choisi.

**Solution**

1. **Puissance.** Poids $F = 500 \times 9{,}81 = 4\,905$ N ; $P_{\text{charge}} = 4\,905 \times 0{,}25 = 1\,226{,}25$ W ; le moteur doit fournir $1\,226{,}25 / 0{,}9 \approx 1\,362{,}5$ W : le moteur de 1,1 kW est trop faible, on prend **1,5 kW**.
2. **Réducteur.** $\omega_t = 0{,}25 / 0{,}1 = 2{,}5$ rad/s, soit ≈ 23,9 tr/min ; $1\,430 / 23{,}9 \approx 59{,}9$ : on prend le rapport **1/60**, qui donne ≈ 0,250 m/s.
3. **Couples.** $C_t = 4\,905 \times 0{,}1 = 490{,}5$ N·m ; $C_m = 490{,}5 / (60 \times 0{,}9) \approx 9{,}08$ N·m, sous le couple nominal $1\,500 / 149{,}7 \approx 10{,}0$ N·m.

**Décision : moteur de 1,5 kW à 1 430 tr/min et réducteur 1/60 ; la charge monte à 0,250 m/s et le moteur travaille à environ 91 % de son couple nominal.**

::: demonstration

**Données.** $m = 500$ kg ; $v = 0{,}25$ m/s ; tambour de rayon $r = 0{,}1$ m ; $\eta = 0{,}9$ ; moteur à 1 430 tr/min ; catalogue 1,1 kW, 1,5 kW, 2,2 kW ; rapports 1/40, 1/50, 1/60.

**On cherche.** La puissance et le rapport de réduction à choisir, puis la marge de couple du moteur.

**Raisonnement.** Démonstration directe : on part de la charge et on remonte la chaîne d'énergie jusqu'au moteur, en passant de la vitesse linéaire du câble à la vitesse angulaire du tambour.

**Étape 1, puissance.** Le câble tire le poids de la charge à vitesse constante :

$$P_{\text{charge}} = F \, v = 500 \times 9{,}81 \times 0{,}25 = 1\,226{,}25 \text{ W}$$

Le réducteur ne transmet que 90 % de ce qu'il reçoit, donc le moteur doit fournir $P_m = P_{\text{charge}} / \eta \approx 1\,362{,}5$ W. Le premier moteur du catalogue qui dépasse cette valeur est celui de 1,5 kW.

**Étape 2, vitesse du tambour.** De $v = r \, \omega$, on tire :

$$\omega_t = \frac{v}{r} = \frac{0{,}25}{0{,}1} = 2{,}5 \text{ rad/s}$$

Soit $N_t = 60 \, \omega_t / (2\pi) \approx 23{,}9$ tr/min. Le rapport idéal vaut $1\,430 / 23{,}9 \approx 59{,}9$ : le réducteur 1/60 est le plus proche. Le tambour tourne alors à $1\,430 / 60 \approx 23{,}8$ tr/min, et la charge monte à $0{,}1 \times 2\pi \times 23{,}8 / 60 \approx 0{,}250$ m/s.

**Étape 3, couples.** Sur le tambour, $C_t = F \, r = 490{,}5$ N·m. Le réducteur divise ce couple par 60 et le moteur doit fournir en plus les pertes :

$$C_m = \frac{C_t}{60 \times \eta} = \frac{490{,}5}{60 \times 0{,}9} \approx 9{,}08 \text{ N·m}$$

Le couple nominal du moteur vaut $P_n / \omega_n = 1\,500 / 149{,}7 \approx 10{,}0$ N·m.

**Conclusion.** Le moteur de 1,5 kW associé au réducteur 1/60 lève la charge à 0,250 m/s en fournissant environ 9,08 N·m, soit environ 91 % de son couple nominal : le choix est juste et garde une petite marge.

:::

```python run
from math import pi

MASS_KG = 500
GRAVITY = 9.81
LIFT_SPEED = 0.25          # m/s
DRUM_RADIUS = 0.1          # m
GEAR_EFFICIENCY = 0.9
MOTOR_RPM = 1430
CATALOGUE_KW = (1.1, 1.5, 2.2)
RATIOS = (40, 50, 60)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
load_power = weight * LIFT_SPEED
motor_power = load_power / GEAR_EFFICIENCY
chosen_kw = min(p for p in CATALOGUE_KW if p * 1000 >= motor_power)
print(f"puissance de levage : {fr(load_power, 2)} W ; à fournir par le moteur : {fr(motor_power)} W")
print(f"moteur choisi : {fr(chosen_kw)} kW")

drum_rpm = LIFT_SPEED / DRUM_RADIUS * 60 / (2 * pi)
ideal_ratio = MOTOR_RPM / drum_rpm
ratio = min(RATIOS, key=lambda r: abs(r - ideal_ratio))
real_speed = DRUM_RADIUS * 2 * pi * MOTOR_RPM / ratio / 60
print(f"tambour : {fr(drum_rpm)} tr/min ; rapport idéal {fr(ideal_ratio)} -> réducteur 1/{ratio}")
print(f"vitesse de levage obtenue : {fr(real_speed, 3)} m/s")

drum_torque = weight * DRUM_RADIUS
motor_torque = drum_torque / (ratio * GEAR_EFFICIENCY)
nominal_torque = chosen_kw * 1000 / (2 * pi * MOTOR_RPM / 60)
print(f"couple tambour {fr(drum_torque)} N·m ; couple moteur {fr(motor_torque, 2)} N·m ; "
      f"nominal {fr(nominal_torque, 2)} N·m ({fr(motor_torque / nominal_torque * 100, 0)} %)")
```

![Exercice 7 : puissance que le moteur doit fournir en fonction de la masse levée à 0,25 m/s, droite qui passe par 1 362,5 W à 500 kg ; paliers du catalogue à 1 100, 1 500 et 2 200 W ; le moteur de 1,1 kW suffit jusqu'à environ 404 kg, celui de 1,5 kW jusqu'à environ 550 kg](img/mot-palan-graphe.svg)

**Sur le graphe.**

- **La droite bleue.** La puissance à fournir est proportionnelle à la masse : $P_m = m \times 9{,}81 \times 0{,}25 / 0{,}9$.
- **Les lignes pointillées.** Chaque moteur du catalogue couvre les masses jusqu'au croisement de sa ligne avec la droite.
- **Interprétation.** À 500 kg, il faut environ 1 362,5 W : le moteur de 1,5 kW, qui va jusqu'à environ 550 kg, est le plus petit qui convienne.

# Ce qu'il faut retenir

- La puissance électrique absorbée se calcule côté réseau, en monophasé puis en triphasé.
  - $\boldsymbol{P = U \, I \cos \varphi}$
  - $\boldsymbol{P = \sqrt{3} \, U \, I \cos \varphi}$
- Le champ du moteur asynchrone tourne à la vitesse de synchronisme ; le rotor glisse un peu en dessous.
  - $\boldsymbol{n_s = \dfrac{60 \, f}{p}}$
  - $\boldsymbol{g = \dfrac{n_s - n}{n_s}}$
- La puissance mécanique se partage entre couple et vitesse, avec $\omega$ en rad/s.
  - $\boldsymbol{C = \dfrac{P_u}{\omega}}$
- Les rendements d'une chaîne se multiplient.
  - $\boldsymbol{\eta_{\text{total}} = \eta_1 \times \eta_2 \times \dots \times \eta_k}$
- Dans un moteur à courant continu, le courant révèle le couple.
  - $\boldsymbol{C = k \, I}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire la plaque d'un moteur asynchrone | $n_s = 60 f / p$, $g = (n_s - n) / n_s$ | Exercice 1 |
| Calculer une puissance en triphasé | $P = \sqrt{3} \, U I \cos \varphi$ | Exercice 6 |
| Passer de la puissance au couple | $C = P_u / \omega$, $\omega = 2\pi N / 60$ | Exemple travaillé |
| Trouver la vitesse d'un moteur asynchrone | $n_s = 60 f / p$, puis $g$ | Les formules |
| Remonter une chaîne d'énergie | $P = P_u / \eta_{\text{total}}$ | Exercice 2 |
| Surveiller la charge d'un axe | $C = k I$ et seuil de courant | Exercice 3 |
| Régler la vitesse par un variateur | $f = p \, n_s / 60$, écart $n_s - n$ constant | Exercice 4 |
| Prévoir la vitesse d'un moteur à courant continu | $U = R I + E$, $E = k \omega$, $C = k I$ | Exercice 5 |
| Passer du tambour à la bande | $F = C / r$, $v = \omega r$ | Exercice 6 |
| Choisir un moteur et un réducteur | $P_m = F v / \eta$, rapport $\approx N_m / N_t$ | Exercice 7 |

# Ressources et liens

- [Vidéos : le moteur asynchrone triphasé (YouTube)](https://www.youtube.com/results?search_query=moteur+asynchrone+triphas%C3%A9+champ+tournant)
- [Vidéos : puissance en triphasé, P = √3 U I cos φ (YouTube)](https://www.youtube.com/results?search_query=puissance+triphas%C3%A9+racine+de+3+U+I+cos+phi)
- [Vidéos : glissement d'un moteur asynchrone (YouTube)](https://www.youtube.com/results?search_query=glissement+moteur+asynchrone+vitesse+de+synchronisme)
- [Vidéos : chaîne d'énergie et rendement global (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+d%27%C3%A9nergie+rendement+global)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
