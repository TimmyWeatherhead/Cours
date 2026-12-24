---
id: Timmy-PHY-ELE-EMOT-001
titre: Moteurs électriques et chaîne d'énergie
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, moteur asynchrone, triphasé, puissance, couple, glissement, variateur, rendement, chaîne d'énergie]
metiers: [Énergie, Maintenance, Automatisme, Électricité]
ordre: 5
resume: Un moteur électrique absorbe une puissance électrique, P = √3 U I cos φ en triphasé, et fournit un couple sur son arbre, C = P u / ω. Le champ du moteur asynchrone tourne à n s = 60 f / p, et le rotor un peu moins vite. Un variateur change la fréquence pour régler la vitesse. Le long d'une chaîne d'énergie, les rendements se multiplient.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [signaux sinusoïdaux](signaux-sinusoidaux.md) (Tle) et [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (fil 3) · outil mathématique : [transmissions et engrenages](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md) · **Sert à** : [asservissements](asservissements.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.08 « Ingénierie des systèmes cyberphysiques » : bases de l'électricité, énergie électrique, actionneurs électriques

**À la fin de ce cours, vous saurez :**

- lire la plaque d'un moteur asynchrone et calculer son glissement (exercice 1) ;
- suivre la puissance le long d'une chaîne d'énergie, dans les deux sens (exercices 2 et 6) ;
- régler la vitesse d'un moteur asynchrone par la fréquence (exercice 4) ;
- relier le courant, le couple et la vitesse d'un moteur à courant continu (exercices 3 et 5) ;
- choisir un moteur et un réducteur (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Un convoyeur avance, une broche tourne, un palan lève une charge : derrière chaque mouvement de l'atelier, il y a presque toujours un moteur électrique. Ce cours suit la puissance, du réseau jusqu'à la charge.

**Place dans les programmes.** Le lycée général étudie les circuits en courant continu et le rendement. La série STI2D ajoute le courant alternatif et le moment d'un couple. Le champ tournant est nouveau : ce cours le présente par ses effets, puis le calcule dans une démonstration repliée.

## La chaîne d'énergie

<!-- zone-niveau chaine-energie : Première → BAC+1 -->
::: niveau Première
Une machine de production se lit comme une **chaîne d'énergie** : une suite d'appareils, dont chacun reçoit l'énergie du précédent et la transmet au suivant.

- Le **réseau** fournit l'énergie électrique.
- Le **variateur** règle la fréquence du courant, c'est-à-dire son nombre de cycles par seconde.
- Le **moteur** convertit l'énergie électrique en rotation d'un arbre.
- Le **réducteur**, un train d'engrenages, ralentit cette rotation et augmente l'effort de rotation.

Chaque bloc perd une part de la puissance reçue, presque toujours en chaleur : par effet Joule dans les fils du moteur, par frottement dans les engrenages. Son **rendement** $\eta$ (lettre grecque « êta ») est le quotient de la puissance utile par la puissance absorbée.

Prenons le convoyeur de l'exercice 6. Le moteur absorbe environ 5 889 W et en fournit 5 300 : $\eta_1 = 0{,}9$. Le réducteur reçoit ces 5 300 W et en fournit environ 5 035 au tambour : $\eta_2 = 0{,}95$.

Le réducteur reçoit ce que le moteur fournit. Le rendement de l'ensemble est donc le **produit** $0{,}9 \times 0{,}95 = 0{,}855$. On vérifie : $5\,035 \div 5\,889 \approx 0{,}855$.
:::

::: niveau Terminale
Une machine de production se lit comme une **chaîne d'énergie** : chaque bloc convertit ou transmet la puissance qu'il reçoit du précédent. Le réseau fournit la puissance électrique. Le variateur règle la fréquence de la tension du moteur. Le moteur fait tourner un arbre.

Le réducteur ralentit cette rotation et augmente le **couple**, l'effet de rotation exercé sur l'arbre. Au bout, le tambour d'un convoyeur ou la broche d'une machine fait le travail utile.

Chaque bloc a un rendement $\eta = P_{\text{utile}} / P_{\text{absorbée}}$ inférieur à 1. La différence part presque toute en chaleur : effet Joule dans les bobinages, frottement dans les engrenages.

Chaque bloc reçoit la puissance utile du précédent : les rendements se multiplient. Dans l'exercice 6, le moteur a un rendement de 0,9 et le réducteur de 0,95. Ensemble, $\eta = 0{,}9 \times 0{,}95 = 0{,}855$ : sur 5 889 W absorbés, environ 5 035 W arrivent au tambour.
:::

::: niveau BAC+1
Une machine de production se lit comme une **chaîne d'énergie**. Le réseau fournit la puissance électrique. Le variateur règle la fréquence. Le moteur transforme l'électricité en rotation. Le réducteur ralentit cette rotation et augmente le couple. Au bout, le tambour d'un convoyeur ou la broche d'une machine fait le travail utile.

Chaque bloc perd une part de la puissance qu'il reçoit, presque toujours en chaleur : effet Joule dans les bobinages, frottements dans les engrenages. Le rendement de la chaîne est le produit des rendements de ses blocs.
:::

![Chaîne d'énergie d'un convoyeur : réseau triphasé 400 V, 50 Hz ; variateur, η = 0,97 ; moteur asynchrone, η = 0,9 ; réducteur, η = 0,95 ; tambour du convoyeur ; chaque bloc perd une part de la puissance en chaleur](img/mot-chaine.svg)

Le même parcours s'écrit en schéma-bloc, ici avec le réducteur de l'exercice 6.

```mermaid
flowchart TB
    R["Réseau triphasé<br/>400 V, 50 Hz"] --> V["Variateur<br/>règle f"]
    V --> M["Moteur<br/>électrique → rotation"]
    M --> G["Réducteur<br/>vitesse ÷ 20, couple × 19"]
    G --> U["Tambour<br/>travail utile"]
    V -.-> C["Chaleur"]
    M -.-> C
    G -.-> C
```

::: facile
Le réseau donne l'électricité.
Le moteur la change en rotation.
Le réducteur ralentit la rotation et rend l'effort plus fort.
Chaque appareil perd un peu d'énergie en chaleur.
:::

## Le moteur asynchrone : un champ qui tourne

<!-- zone-niveau champ-tournant : Première → BAC+1 -->
::: niveau Première
Le moteur le plus répandu dans l'industrie est le **moteur asynchrone triphasé**. Il est alimenté par trois tensions alternatives, les trois **phases** du réseau. Chacune fait 50 cycles par seconde (50 Hz), et elles sont décalées d'un tiers de cycle.

Le **stator** est la partie fixe du moteur, le **rotor** la partie qui tourne. Dans le cas le plus simple, le stator porte trois bobines de fil de cuivre, à 120° l'une de l'autre autour du rotor.

Une bobine parcourue par un courant se comporte comme un aimant : elle crée un **champ magnétique**, qui dévie par exemple l'aiguille d'une boussole. Alimentées par les trois phases, les trois bobines créent ensemble un **champ tournant**. Tout se passe comme si un aimant tournait autour du rotor.

Ce champ fait un tour par cycle : 50 tours par seconde, soit 3 000 tours par minute (tr/min). C'est la **vitesse de synchronisme** $n_s$. L'aimant équivalent a un pôle nord et un pôle sud, donc une **paire de pôles** : $p = 1$.

Avec six bobines, on crée un champ à deux paires de pôles, $p = 2$. Il tourne deux fois moins vite, à 1 500 tr/min.
:::

::: niveau Terminale
Le moteur le plus répandu dans l'industrie est le **moteur asynchrone triphasé**. Le réseau triphasé fournit trois tensions sinusoïdales de même fréquence, 50 Hz, et de même valeur efficace, décalées d'un tiers de période.

Le **stator** est la partie fixe du moteur, le **rotor** la partie qui tourne. Dans le cas le plus simple, le stator porte trois bobines à 120° l'une de l'autre.

Chacune, parcourue par le courant d'une phase, crée un champ magnétique. La somme des trois est un **champ tournant** : tout se passe comme si un aimant tournait autour du rotor.

Cet aimant équivalent a $p$ **paires de pôles** : $p = 1$ avec trois bobines, $p = 2$ avec six. À chaque période, le champ avance d'une paire de pôles, soit $1 / p$ tour.

Il fait donc $f / p$ tours par seconde. En tours par minute, sa vitesse est la **vitesse de synchronisme** $n_s = 60 f / p$ : à 50 Hz, 3 000 tr/min pour $p = 1$ et 1 500 tr/min pour $p = 2$.
:::

::: niveau BAC+1
Le moteur le plus répandu dans l'industrie est le **moteur asynchrone triphasé**. Dans le cas le plus simple, son **stator**, la partie fixe, porte trois bobines décalées de 120°. Alimentées par les trois phases du réseau, elles créent un **champ magnétique tournant**, comme le ferait un aimant qui tourne.

Avec trois bobines, ce champ a une paire de pôles et fait un tour par période. Avec six bobines, il a deux paires de pôles et ne fait qu'un demi-tour. Sa vitesse, la **vitesse de synchronisme** $n_s$, dépend donc de la fréquence $f$ et du nombre $p$ de paires de pôles.
:::

<!-- zone-niveau glissement : Première → BAC+1 -->
::: niveau Première
Le rotor suit ce champ, mais toujours un peu moins vite que lui. C'est le sens du mot **asynchrone** : « qui ne tourne pas en même temps ».

Ce retard est indispensable. Quand le champ défile devant le rotor, il fait naître des courants dans ses barres conductrices : c'est l'**induction**. Ces courants, placés dans le champ, subissent des forces qui entraînent le rotor. Si le rotor allait aussi vite que le champ, il n'y aurait plus de courant, donc plus d'effort.

On mesure ce retard par le **glissement** $g$ : l'écart entre les deux vitesses, divisé par la vitesse du champ. Pour un champ à 3 000 tr/min et un rotor à 2 900 tr/min, $g = 100 \div 3\,000 \approx 0{,}033$, soit environ 3,3 %. Le glissement n'a pas d'unité.
:::

::: niveau Terminale
Le rotor suit ce champ, mais toujours un peu moins vite que lui, d'où le nom de moteur **asynchrone**. Ce retard est indispensable : le champ défile devant le rotor et y fait naître des courants, c'est l'**induction**. Placés dans le champ, ces courants subissent des forces qui entraînent le rotor.

L'écart relatif entre les deux vitesses est le **glissement** : $g = (n_s - n) / n_s$, sans unité. Pour $n_s = 3\,000$ tr/min et $n = 2\,900$ tr/min, $g = 100 / 3\,000 \approx 0{,}033$, soit environ 3,3 %. Un moteur en charge normale glisse de quelques pour cent.
:::

::: niveau BAC+1
Le **rotor**, la partie qui tourne, suit ce champ un peu moins vite que lui. Ce retard est indispensable : c'est parce que le champ défile devant le rotor qu'il y induit des courants, donc un couple. L'écart relatif des deux vitesses s'appelle le **glissement** $g$. Il vaut quelques pour cent en charge normale.
:::

![Moteur asynchrone à une paire de pôles : trois bobines du stator, décalées de 120°, alimentées par les trois phases, créent un champ magnétique qui tourne à la vitesse de synchronisme, 3 000 tr/min à 50 Hz ; le rotor suit ce champ un peu moins vite, à 2 900 tr/min : le glissement vaut ≈ 3,3 %](img/mot-champ.svg)

::: facile
3 bobines entourent le rotor.
Elles créent un aimant invisible qui tourne.
Le rotor suit cet aimant.
Le rotor tourne un peu moins vite que l'aimant.
Cette petite différence s'appelle le **glissement**.
:::

## Du courant au couple

<!-- zone-niveau couple-courant : Première → BAC+1 -->
::: niveau Première
Pour faire tourner un arbre, la force ne suffit pas : sa distance à l'axe compte aussi, comme avec une clé plus ou moins longue. Une force $F$, tangente à un tambour de rayon $r$, exerce le **couple** $C = F \times r$, en newtons-mètres (N·m).

La vitesse de rotation se mesure par la **vitesse angulaire** $\omega$ (lettre grecque « oméga ») : l'angle, en radians, dont l'arbre tourne chaque seconde. Un tour vaut $2\pi$ radians. À 1 450 tr/min, $\omega = 2\pi \times 1\,450 \div 60 \approx 151{,}8$ rad/s.

La puissance sur l'arbre vaut $P = C \times \omega$. À puissance égale, un arbre lent exerce un grand couple. Le cours [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) l'explique en détail.

Dans l'exercice 6, le moteur fournit 5 300 W à 151,8 rad/s : son couple vaut $5\,300 \div 151{,}8 \approx 34{,}9$ N·m. Le réducteur divise la vitesse par 20 et multiplie le couple par $20 \times 0{,}95 = 19$ seulement, à cause de ses pertes. Le tambour reçoit donc environ 663 N·m.

Dans un moteur à courant continu, le couple est proportionnel au courant : $C = k \times I$. Avec $k = 0{,}6$ N·m/A, un courant de 9 A donne 5,4 N·m. Mesurer le courant, c'est mesurer l'effort demandé au moteur.
:::

::: niveau Terminale
La puissance mécanique sur l'arbre s'écrit $P = C \omega$, comme dans le [fil 3](../fil-3-energie-puissance/puissance-rendement.md). $C$ est le **couple** sur l'arbre, en N·m, et $\omega$ la **vitesse angulaire**, en rad/s. Une force $F$ tangente à un tambour de rayon $r$ exerce le couple $C = F \times r$.

À puissance égale, un moteur lent donne un grand couple. Dans l'exercice 6, le moteur fournit 5 300 W à 151,8 rad/s, soit environ 34,9 N·m. Le tambour tourne 20 fois moins vite et reçoit environ 663 N·m : le réducteur échange de la vitesse contre du couple, aux pertes près.

Dans un moteur à courant continu, le couple est proportionnel au courant : $C = k I$. Avec $k = 0{,}6$ N·m/A, 9 A donnent 5,4 N·m. Mesurer le courant, c'est mesurer l'effort que la machine demande au moteur.
:::

::: niveau BAC+1
La puissance mécanique sur l'arbre s'écrit $P = C \omega$, comme dans le [fil 3](../fil-3-energie-puissance/puissance-rendement.md). À puissance égale, un moteur lent donne un grand couple et un moteur rapide un petit couple. C'est pourquoi on place un réducteur après le moteur : il divise la vitesse et multiplie le couple, aux pertes près.

Dans un moteur à courant continu dont l'aimantation est constante, le couple est proportionnel au courant. Mesurer le courant, c'est donc mesurer l'effort que la machine demande au moteur.
:::

> **À retenir** : la puissance électrique se calcule côté réseau, la puissance mécanique sur l'arbre. Entre les deux, chaque bloc prélève sa part, et les rendements se multiplient.

::: facile
La puissance du moteur dépend de 2 choses.
La première est l'effort de rotation : le **couple**.
La seconde est la vitesse de rotation.
À puissance égale, un moteur lent a un couple plus grand.
:::

# Les formules

## La puissance électrique absorbée

En courant alternatif, le courant est décalé par rapport à la tension : ce décalage, mesuré en angle, est le **déphasage** $\varphi$. En monophasé, la puissance absorbée vaut :

$$P = U \, I \cos \varphi$$

En triphasé, pour un moteur dont les trois phases sont identiques, elle vaut :

$$P = \sqrt{3} \, U \, I \cos \varphi$$

- $U$ est la tension efficace, en V ; en triphasé, c'est la tension **entre deux phases**, 400 V en France ;
- $I$ est le courant efficace dans un fil de ligne, en A ;
- $\varphi$ est le déphasage aux bornes d'**une** phase du moteur ; $\cos \varphi$ s'appelle le **facteur de puissance**.

**Ce que cela représente.**

- **Données.** Un moteur triphasé sur 400 V absorbe 10 A avec $\cos \varphi = 0{,}85$.
- **Méthode.** On applique $P = \sqrt{3} \, U \, I \cos \varphi$.
- **Résultat.** $P = \sqrt{3} \times 400 \times 10 \times 0{,}85 \approx 5\,889$ W.
- **Interprétation.** Le câble, lui, se choisit avec le courant, 10 A. Si l'on ne connaît que la puissance absorbée, on retourne la formule : $I = P / (\sqrt{3} \, U \cos \varphi)$.

::: demonstration Puissance en monophasé, puis en triphasé

**Données.** Aux bornes d'une phase du moteur, la tension vaut $v(t) = V \sqrt{2} \cos(\omega_e t)$ et le courant $i(t) = I \sqrt{2} \cos(\omega_e t - \varphi)$. $V$ et $I$ sont des valeurs efficaces, et $\omega_e = 2\pi f$ est la pulsation électrique. En triphasé, les trois phases sont identiques et décalées de 120°.

**On cherche.** La puissance moyenne d'une phase, puis celle du moteur triphasé.

**Outil (Terminale).** La formule $2 \cos a \cos b = \cos(a - b) + \cos(a + b)$, vue en mathématiques expertes et en STI2D.

**Raisonnement.** Démonstration directe : on calcule la puissance à chaque instant, puis sa moyenne sur une période.

:::: calcul Une seule phase
- [3] La puissance à chaque instant est le produit de la tension par le courant :

  $$v(t) \, i(t) = 2 \, V I \cos(\omega_e t) \cos(\omega_e t - \varphi)$$

- [4] On applique l'outil avec $a = \omega_e t$ et $b = \omega_e t - \varphi$ :

  $$v(t) \, i(t) = V I \cos \varphi + V I \cos(2 \omega_e t - \varphi)$$

- [1] Le second terme est une sinusoïde : sa moyenne sur une période est nulle. Il reste :

  $$P_1 = V I \cos \varphi$$

::::

En monophasé, il n'y a qu'une phase et sa tension se note $U$ : on trouve $P = U I \cos \varphi$.

:::: calcul Trois phases
- [3] Les trois phases absorbent la même puissance :

  $$P = 3 \, V I \cos \varphi$$

- [4] La tension $U$ entre deux phases est la différence de deux tensions de valeur $V$, décalées de 120°. Dans le triangle isocèle qu'elles forment, on trouve :

  $$U = 2 \, V \cos 30° = \sqrt{3} \, V$$

- [1] On remplace $V$ par $U / \sqrt{3}$. Comme $3 / \sqrt{3} = \sqrt{3}$ :

  $$P = \sqrt{3} \, U I \cos \varphi$$

::::

**Conclusion.** La puissance absorbée, en watts, vaut $U I \cos \varphi$ en monophasé et $\sqrt{3} \, U I \cos \varphi$ en triphasé équilibré. Le calcul est fait pour des phases branchées en étoile ; la source montre que le branchement en triangle donne la même formule.

**Source.** [Georges Stentz, *Circuits électriques alimentés en régime sinusoïdal monophasé et triphasé équilibré*, École nationale d'ingénieurs de Metz, université de Lorraine, 2021, pages 38 et 47 à 50](https://opale.enim.univ-lorraine.fr/stentz1/3KEL1M01/PDF/3KEL1M01-SN2021.pdf)

:::

## Vitesse de synchronisme et glissement

Le champ tourne à la vitesse de synchronisme $n_s$. Le glissement $g$ compare la vitesse $n$ du rotor à celle du champ :

$$n_s = \frac{60 \, f}{p} \qquad g = \frac{n_s - n}{n_s}$$

- $f$ est la fréquence de l'alimentation, en Hz ;
- $p$ est le nombre de **paires** de pôles : un moteur à 4 pôles a $p = 2$ ;
- $n_s$ et $n$ sont en tr/min, et $g$ n'a pas d'unité.

**Ce que cela représente.**

- **Données.** Un moteur à 2 paires de pôles sur 50 Hz tourne à 1 450 tr/min.
- **Méthode.** On calcule $n_s = 60 f / p$, puis $g = (n_s - n) / n_s$.
- **Résultat.** $n_s = 60 \times 50 / 2 = 1\,500$ tr/min et $g = 50 / 1\,500 \approx 0{,}033$, soit 3,3 %.
- **Interprétation.** Le variateur change $f$, donc $n_s$ : c'est ainsi qu'on règle la vitesse d'un moteur asynchrone.

![Vitesse de synchronisme d'un moteur à 2 paires de pôles en fonction de la fréquence du variateur : n s = 30 × f ; 1 500 tr/min à 50 Hz, 750 tr/min à 25 Hz, 3 000 tr/min à 100 Hz](img/mot-variateur.svg)

**Jusqu'où monter ?** Le variateur garde le rapport $U / f$ constant : 200 V à 25 Hz pour un moteur prévu pour 400 V à 50 Hz. Au-delà de 50 Hz, la tension ne peut plus suivre, et le couple maximal du moteur baisse. Il faut aussi vérifier que le moteur supporte mécaniquement cette vitesse.

::: demonstration Vitesse du champ tournant

**Données.** Un point du stator est repéré par son angle $\theta$. Chaque phase crée un champ réparti en $\cos(p\theta)$, avec $p$ paires de pôles. Les trois champs sont décalés d'un tiers de période dans le temps et d'un tiers de motif dans l'espace.

**On cherche.** La vitesse du champ total, en tr/min.

**Outil (Terminale).** La formule $2 \cos a \cos b = \cos(a - b) + \cos(a + b)$, vue en mathématiques expertes et en STI2D.

**Raisonnement.** Démonstration directe : on additionne les trois champs, puis on suit l'endroit où le total est maximal.

:::: calcul Somme des trois champs
- [3] Chaque champ est le produit d'une variation dans le temps par une répartition dans l'espace. Avec $\omega_e = 2\pi f$, pour la phase numéro $j$ ($j$ vaut 0, 1 ou 2) :

  $$b_j = B \cos\left(\omega_e t - \frac{2\pi j}{3}\right) \cos\left(p\theta - \frac{2\pi j}{3}\right)$$

- [4] On applique l'outil. Les décalages s'annulent dans la différence et s'ajoutent dans la somme :

  $$b_j = \frac{B}{2} \cos(\omega_e t - p\theta) + \frac{B}{2} \cos\left(\omega_e t + p\theta - \frac{4\pi j}{3}\right)$$

- [1] On additionne les trois phases. Les trois premiers termes sont égaux. Les trois derniers, décalés entre eux de 120°, ont une somme nulle :

  $$b_0 + b_1 + b_2 = \frac{3B}{2} \cos(\omega_e t - p\theta)$$

::::

:::: calcul Vitesse du maximum
- [3] Le champ total est maximal là où l'angle du cosinus est nul :

  $$\omega_e t - p\theta = 0$$

- [4] On isole $\theta$ : le maximum tourne à la vitesse angulaire $\omega_e / p$ :

  $$\theta = \frac{\omega_e}{p} \, t$$

- [1] On divise par $2\pi$ pour avoir des tours par seconde, puis on multiplie par 60 :

  $$n_s = \frac{60}{2\pi} \times \frac{2\pi f}{p} = \frac{60 \, f}{p}$$

::::

**Conclusion.** Le champ garde une intensité constante et tourne à $n_s = 60 f / p$, en tr/min. La relation $g = (n_s - n) / n_s$ n'est pas à démontrer : c'est la définition du glissement.

**Source.** [Thierry Nowak, *Fondamentaux de la transmission de puissance électromécanique*, « Moteur asynchrone, étude des grandeurs caractéristiques », École nationale d'ingénieurs de Metz, université de Lorraine, 2021, pour la vitesse et le glissement](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/mas_modele_1.html)

:::

## Puissance utile et couple

La puissance utile $P_u$ est celle que le moteur fournit sur son arbre. Le couple $C$ s'en déduit, avec la vitesse angulaire $\omega$ en rad/s :

$$P_u = \eta \, P_{\text{abs}} \qquad C = \frac{P_u}{\omega} \qquad \omega = \frac{2\pi n}{60}$$

**Ce que cela représente.**

- **Données.** Le moteur précédent absorbe 5 889 W, a un rendement de 0,9 et tourne à 1 450 tr/min.
- **Méthode.** On calcule $P_u = \eta \, P_{\text{abs}}$, puis $\omega = 2\pi n / 60$ et $C = P_u / \omega$.
- **Résultat.** $P_u = 0{,}9 \times 5\,889 \approx 5\,300$ W, $\omega \approx 151{,}8$ rad/s et $C = 5\,300 / 151{,}8 \approx 34{,}9$ N·m.
- **Interprétation.** La vitesse doit être en radians par seconde : avec 1 450, le couple serait près de 10 fois trop petit.

::: demonstration Puissance d'un arbre qui tourne

**Données.** Une force $F$, tangente à un cercle de rayon $r$, fait tourner un arbre. Son couple vaut $C = F \, r$.

**On cherche.** La puissance transmise par l'arbre, puis le couple.

**Raisonnement.** Démonstration directe : on calcule le travail de la force pendant une petite rotation, puis on divise par la durée.

:::: calcul Puissance et couple
- [3] Pendant que l'arbre tourne d'un petit angle $\mathrm{d}\theta$, en radians, la force avance de $r \, \mathrm{d}\theta$. Son travail vaut :

  $$\mathrm{d}W = F \, r \, \mathrm{d}\theta = C \, \mathrm{d}\theta$$

- [4] La puissance est le travail divisé par la durée $\mathrm{d}t$, et $\omega = \mathrm{d}\theta / \mathrm{d}t$ :

  $$P_u = \frac{\mathrm{d}W}{\mathrm{d}t} = C \, \omega$$

- [1] On divise par $\omega$, qui n'est pas nul quand l'arbre tourne :

  $$C = \frac{P_u}{\omega}$$

::::

Un tour vaut $2\pi$ radians et une minute 60 secondes : $n$ tours par minute font $2\pi n / 60$ radians par seconde.

**Conclusion.** Le couple, en N·m, est la puissance utile, en W, divisée par la vitesse angulaire, en rad/s.

**Source.** [Thierry Nowak, « Choix du couple moteur », École nationale d'ingénieurs de Metz, université de Lorraine, 2021 : couple tiré de la puissance et de la vitesse de la plaque](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/choix_couple_moteur.html)

:::

## Le rendement d'une chaîne

Pour des blocs placés l'un après l'autre, par exemple trois :

$$\eta_{\text{total}} = \eta_1 \times \eta_2 \times \eta_3$$

**Ce que cela représente.**

- **Données.** Un variateur, un moteur et un réducteur ont pour rendements 0,97, 0,9 et 0,95.
- **Méthode.** On applique $\eta_{\text{total}} = \eta_1 \times \eta_2 \times \eta_3$.
- **Résultat.** $\eta_{\text{total}} = 0{,}97 \times 0{,}9 \times 0{,}95 \approx 0{,}83$.
- **Interprétation.** Sur 100 W pris au réseau, environ 83 W arrivent au tambour. Le rendement total est plus petit que celui du plus mauvais bloc.

::: demonstration Les rendements se multiplient

**Données.** Trois blocs se suivent. Le premier absorbe $P_0$. Chaque bloc fournit au suivant toute sa puissance utile : $P_1$, puis $P_2$, puis $P_3$.

**On cherche.** Le rendement total $\eta_{\text{total}} = P_3 / P_0$.

**Raisonnement.** Démonstration directe : on écrit le rendement de chaque bloc, puis on remplace de proche en proche.

:::: calcul Produit des rendements
- [3] Le rendement est le quotient de la puissance utile par la puissance absorbée. Pour chaque bloc :

  $$P_1 = \eta_1 \, P_0 \qquad P_2 = \eta_2 \, P_1 \qquad P_3 = \eta_3 \, P_2$$

- [4] On remplace $P_2$, puis $P_1$ :

  $$P_3 = \eta_3 \, \eta_2 \, \eta_1 \, P_0$$

- [1] On divise par $P_0$, non nulle :

  $$\eta_{\text{total}} = \frac{P_3}{P_0} = \eta_1 \times \eta_2 \times \eta_3$$

::::

**Conclusion.** Le rendement total, sans unité, est le produit des rendements. La preuve est la même pour un autre nombre de blocs.

**Source.** [Delphine Chareyron, Hélène Horsin Molinaro et Bernard Multon, *Comment définir le rendement d'un convertisseur d'énergie ?*, École normale supérieure Paris-Saclay, 2021, partie 1, pour la définition du rendement](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/12858/12858-les-chiffres-de-lenergie-comment-definir-le-rendement-dun-convertisseur-denergie-ensps.pdf)

:::

## Le moteur à courant continu

Le rotor de ce moteur, appelé **induit**, est un bobinage de résistance $R$. Quand il tourne, il produit une tension qui s'oppose à l'alimentation : la **force électromotrice** $E$. À vitesse et courant constants :

$$U = R \, I + E \qquad E = k \, \omega \qquad C = k \, I$$

- $I$ est le courant dans l'induit, en A, et $U$ la tension continue à ses bornes, en V ;
- $k$ est la constante du moteur, en N·m/A ou, ce qui revient au même, en V·s/rad ;
- $C$ est le couple **électromagnétique**, celui que le courant produit dans le moteur. Le couple sur l'arbre est un peu plus petit, à cause des frottements.

Ces relations supposent une aimantation constante, par exemple celle d'aimants permanents.

**Ce que cela représente.**

- **Données.** Un moteur de constante $k = 0{,}6$ N·m/A est traversé par 9 A.
- **Méthode.** On applique $C = k \, I$.
- **Résultat.** $C = 0{,}6 \times 9 = 5{,}4$ N·m.
- **Interprétation.** Le courant donne le couple, et la tension donne surtout la vitesse, puisque $\omega = (U - R I) / k$.

::: demonstration Le couple est proportionnel au courant

**Données.** On admet la loi de l'induction pour ce moteur : la force électromotrice est proportionnelle à la vitesse, $E = k \, \omega$. L'induit vérifie $U = R \, I + E$.

**On cherche.** Le couple électromagnétique $C$.

**Raisonnement.** Démonstration directe : on écrit le bilan de puissance de l'induit, puis on reconnaît la part qui devient mécanique.

:::: calcul Du bilan au couple
- [3] On multiplie la loi de l'induit par $I$. À gauche, on lit la puissance absorbée :

  $$U I = R I^2 + E I$$

- [4] $R I^2$ est la puissance perdue par effet Joule. Le reste, $E I$, est la puissance convertie en rotation, $C \, \omega$ :

  $$C \, \omega = E I = k \, \omega \, I$$

- [1] On divise par $\omega$, non nulle :

  $$C = k \, I$$

::::

**Conclusion.** Le couple, en N·m, est proportionnel au courant, en A. C'est la même constante $k$ qui relie $E$ à $\omega$.

**Source.** [Bruno François, *La machine à courant continu, modèle mathématique et alimentation*, université de Lille, pages 7 et 8, pour le modèle et le bilan de puissance](https://l2ep.univ-lille.fr/pagesperso/francois/files/ITEEM1_04_modele%20de%20la%20mcc.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $U$ | tension efficace (entre deux phases en triphasé), ou tension continue, en V | 400 V en triphasé |
| $I$ | courant efficace de ligne, ou courant continu de l'induit, en A | 10 A |
| $\cos \varphi$ | facteur de puissance | 0,85 pour le moteur du convoyeur |
| $f$ | fréquence d'alimentation, en Hz | 50 Hz ; 25 Hz par le variateur |
| $p$ | nombre de paires de pôles | 2, soit 1 500 tr/min à 50 Hz |
| $n_s$, $n$ | vitesses du champ et du rotor, en tr/min | 1 500 et 1 450 tr/min |
| $g$ | glissement, sans unité | ≈ 0,033, soit 3,3 % |
| $\eta$ | rendement, sans unité | 0,9 pour le moteur |
| $\omega$ | vitesse angulaire de l'arbre, en rad/s | ≈ 151,8 rad/s |
| $C$ | couple, en N·m | ≈ 34,9 N·m sur l'arbre |
| $E$, $R$ | force électromotrice, en V, et résistance de l'induit, en Ω | 40,5 V et 1,5 Ω (exercice 5) |
| $k$ | constante d'un moteur à courant continu, en N·m/A | 0,6 N·m/A |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    O["Loi d'Ohm<br/>P = U I (2nde)"] --> N["Moteurs<br/>électriques (BUT)"]
    S["Signaux<br/>sinusoïdaux (Tle)"] --> N
    E["Puissance et<br/>rendement (fil 3)"] --> N
    T["Transmissions<br/>(mathématiques)"] --> N
    N --> A["Asservissements<br/>(BUT)"]
    click O href "tension-courant-ohm.md"
    click S href "signaux-sinusoidaux.md"
    click E href "../fil-3-energie-puissance/puissance-rendement.md"
    click T href "../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md"
    click A href "asservissements.md"
```

En Seconde, le cours [loi d'Ohm, puissance et énergie électriques](tension-courant-ohm.md) donnait $P = U I$. En Terminale, les [signaux sinusoïdaux](signaux-sinusoidaux.md) ont apporté la valeur efficace et le déphasage : la puissance devient $U I \cos \varphi$, puis $\sqrt{3} \, U I \cos \varphi$ en triphasé.

La relation $P = C \omega$ et les rendements qui se multiplient viennent du [fil 3](../fil-3-energie-puissance/puissance-rendement.md). Le rapport du réducteur vient des [transmissions](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md), étudiées en mathématiques.

La suite du fil : les [asservissements](asservissements.md). Un capteur mesure la vitesse ou la position de ce moteur, et une boucle corrige sa commande.

# Exemple travaillé

**Un touret à meuler est branché sur le secteur monophasé, 50 Hz.** Son moteur est asynchrone, à 1 paire de pôles. On connaît la tension, 230 V, le courant, 4 A, et le facteur de puissance, 0,8. Le rendement vaut 0,75 et la vitesse 2 850 tr/min. On cherche les puissances, le couple et le glissement.

Avec une seule phase, un enroulement auxiliaire aide à créer le champ tournant ; la formule de la vitesse de synchronisme reste la même.

**Étape 1, la puissance absorbée.** Il n'y a qu'une phase, donc pas de $\sqrt{3}$ :

$$P_{\text{abs}} = U \, I \cos \varphi = 230 \times 4 \times 0{,}8 = 736 \text{ W}$$

**Étape 2, la puissance utile.**

$$P_u = \eta \, P_{\text{abs}} = 0{,}75 \times 736 = 552 \text{ W}$$

Les 184 W restants chauffent le moteur.

**Étape 3, le couple.** $\omega = 2\pi n / 60 = 2\pi \times 2\,850 / 60 \approx 298{,}5$ rad/s, donc :

$$C = \frac{P_u}{\omega} \approx \frac{552}{298{,}5} \approx 1{,}85 \text{ N·m}$$

**Étape 4, le glissement.** Avec $p = 1$, $n_s = 60 \, f / p = 60 \times 50 / 1 = 3\,000$ tr/min, et :

$$g = \frac{n_s - n}{n_s} = \frac{3\,000 - 2\,850}{3\,000} = 0{,}05$$

Le glissement vaut 5 % : quelques pour cent, comme attendu pour un moteur asynchrone en charge.

![Touret à meuler monophasé : 736 W absorbés au réseau ; le moteur perd 184 W en chaleur ; 552 W arrivent sur l'arbre ; à 2 850 tr/min, soit ≈ 298,5 rad/s, le couple vaut ≈ 1,85 N·m](img/mot-graphe-ex.svg)

**Sur le schéma.**

- **La bande bleue.** Sa largeur est proportionnelle à la puissance : 736 W entrent, 552 W sortent sur l'arbre.
- **La flèche rouge.** Les 184 W perdus en chaleur dans le moteur.
- **Interprétation.** Le couple se calcule avec la puissance utile, celle qui sort sur l'arbre, jamais avec la puissance absorbée.

# Pièges classiques

> **Piège classique** : oublier $\sqrt{3}$ en triphasé, ou l'ajouter en monophasé. **Copie fautive :** « 400 V, 10 A, $\cos \varphi = 0{,}85$ en triphasé : $P = 400 \times 10 \times 0{,}85 = 3\,400$ W ». **Diagnostic :** 400 V est la tension entre deux phases, et il y a trois phases. **Correction :** $P = \sqrt{3} \times 3\,400 \approx 5\,889$ W.

> **Piège n°2** : confondre puissance utile et puissance absorbée. **Copie fautive :** « la plaque de ce moteur indique 5,3 kW, donc $I = 5\,300 / (\sqrt{3} \times 400 \times 0{,}85) \approx 9$ A ». **Diagnostic :** la plaque d'un moteur industriel donne la puissance mécanique. **Correction :** $P_{\text{abs}} = 5\,300 / 0{,}9 \approx 5\,889$ W, donc $I \approx 10$ A : le câble doit supporter ce courant.

> **Piège n°3** : calculer $C = P_u / \omega$ avec la vitesse en tr/min. **Copie fautive :** « $C = 5\,300 / 1\,450 \approx 3{,}7$ N·m ». **Diagnostic :** $\omega$ est en radians par seconde. **Correction :** $\omega = 2\pi n / 60 \approx 151{,}8$ rad/s et $C \approx 34{,}9$ N·m, presque 10 fois plus.

> **Piège n°4** : oublier le rendement du réducteur dans le couple. **Copie fautive :** « rapport $1/20$, donc le couple est multiplié par 20 : $34{,}9 \times 20 = 698$ N·m ». **Diagnostic :** la vitesse est bien divisée par 20, mais une part de la puissance est perdue. **Correction :** $34{,}9 \times 20 \times 0{,}95 \approx 663$ N·m.

> **Piège n°5** : prendre le nombre de pôles pour le nombre de paires. **Copie fautive :** « moteur à 4 pôles : $n_s = 60 \times 50 / 4 = 750$ tr/min ». **Diagnostic :** $p$ compte les paires, donc $p = 2$. **Correction :** $n_s = 1\,500$ tr/min. La plaque le confirme : le rotor, à 1 440 tr/min, ne peut pas aller deux fois plus vite que le champ.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire la plaque d'un moteur asynchrone

**Difficulté : 1/5**

La plaque signalétique du moteur asynchrone d'une perceuse à colonne indique : 4 pôles, 50 Hz, 1 440 tr/min.

1. Combien le moteur a-t-il de paires de pôles ? Calculer sa vitesse de synchronisme.
2. Calculer son glissement.
3. La perceuse part au Canada, où le réseau est à 60 Hz. On suppose que la tension convient au moteur. Calculer la nouvelle vitesse de synchronisme.

**Solution**

1. **Synchronisme.** 4 pôles font 2 paires, donc $p = 2$ :

   $$n_s = \frac{60 \, f}{p} = \frac{60 \times 50}{2} = 1\,500 \text{ tr/min}$$

2. **Glissement.** Le rotor tourne 60 tr/min moins vite que le champ :

   $$g = \frac{n_s - n}{n_s} = \frac{1\,500 - 1\,440}{1\,500} = 0{,}04$$

   Le glissement vaut 4 %.

3. **À 60 Hz.** Le nombre de pôles ne change pas : $n_s = 60 \times 60 / 2 = 1\,800$ tr/min. La broche tournera environ 20 % plus vite, ce qui change la vitesse de coupe.

![Exercice 1 : vitesse de synchronisme d'un moteur à 2 paires de pôles, n s = 30 × f ; 1 500 tr/min à 50 Hz et 1 800 tr/min à 60 Hz ; le rotor tourne à 1 440 tr/min, glissement 4 %](img/mot-plaque.svg)

**Sur le graphe.**

- **La droite bleue.** La vitesse du champ est proportionnelle à la fréquence : 30 tr/min par hertz.
- **Le point rouge.** Le rotor tourne à 1 440 tr/min, juste sous les 1 500 tr/min du champ.
- **Interprétation.** Cet écart de 4 % permet au champ d'induire des courants dans le rotor, donc de créer le couple.

## Exercice 2 — La chaîne d'un axe de fraiseuse

**Difficulté : 2/5**

L'axe d'une fraiseuse à commande numérique est entraîné par un variateur ($\eta_1 = 0{,}97$), un moteur ($\eta_2 = 0{,}88$), un réducteur ($\eta_3 = 0{,}95$) et une vis à billes ($\eta_4 = 0{,}9$). L'outil a besoin de 2 500 W.

1. Calculer le rendement total de la chaîne.
2. Quelle puissance l'axe absorbe-t-il au réseau ?
3. Quelle puissance perd chaque bloc ?

**Solution**

1. **Rendement total.** Les rendements se multiplient :

   $$\eta = \eta_1 \times \eta_2 \times \eta_3 \times \eta_4 = 0{,}97 \times 0{,}88 \times 0{,}95 \times 0{,}9 \approx 0{,}729\,83$$

   Il vaut environ 0,73.

2. **Puissance au réseau.** On remonte la chaîne : on divise par le rendement.

   $$P = \frac{P_u}{\eta} = \frac{2\,500}{0{,}729\,83} \approx 3\,425 \text{ W}$$

3. **Pertes.** On redescend la chaîne : chaque bloc reçoit $P_{\text{entrée}}$, fournit $\eta \, P_{\text{entrée}}$ et perd la différence.

   | Bloc | Puissance reçue | Puissance fournie | Perte |
   |---|---|---|---|
   | Variateur | 3 425,5 W | 3 322,7 W | ≈ 103 W |
   | Moteur | 3 322,7 W | 2 924,0 W | ≈ 399 W |
   | Réducteur | 2 924,0 W | 2 777,8 W | ≈ 146 W |
   | Vis à billes | 2 777,8 W | 2 500,0 W | ≈ 278 W |

   Le moteur perd le plus. La somme des pertes, environ 925 W, est bien l'écart entre 3 425 W et 2 500 W.

Le programme refait le calcul. Changez un rendement pour voir quel bloc il vaut mieux améliorer.

```python run
efficiencies = {"variateur": 0.97, "moteur": 0.88,
                "réducteur": 0.95, "vis à billes": 0.9}
tool_power = 2500    # puissance à l'outil, en W

total = 1
for efficiency in efficiencies.values():
    total *= efficiency
power = tool_power / total
print(f"rendement total : {total:.4f}".replace(".", ","))
print(f"puissance au réseau : {power:.0f} W")
for block, efficiency in efficiencies.items():
    print(f"{block} : perte {power * (1 - efficiency):.0f} W")
    power *= efficiency
```

![Axe de fraiseuse : ≈ 3 425 W absorbés au réseau ; le variateur perd ≈ 103 W, le moteur ≈ 399 W, le réducteur ≈ 146 W, la vis à billes ≈ 278 W ; 2 500 W arrivent à l'outil ; rendement total ≈ 0,73](img/mot-graphe-ex1.svg)

**Sur le schéma.**

- **La bande bleue.** Elle maigrit à chaque bloc : ≈ 3 425 W au réseau, 2 500 W à l'outil.
- **Les flèches rouges.** Ce sont les pertes de chaque bloc ; la plus grosse est celle du moteur.
- **Interprétation.** Pour descendre la chaîne, on multiplie par les rendements ; pour la remonter, on divise.

## Exercice 3 — Surveiller la charge par le courant

**Difficulté : 3/5**

Un axe est entraîné par un moteur à courant continu de constante $k = 0{,}6$ N·m/A. À vide, il absorbe 2 A ; en coupe, 9 A. L'automate déclenche une alarme de surcharge à 12 A.

1. Calculer le couple du moteur à vide et en coupe. À quoi sert le couple à vide ? En déduire la part du couple qui sert à la coupe.
2. À quel couple correspond le seuil d'alarme ?
3. Un bourrage de copeaux freine l'axe : le courant monte à 14 A. Que se passe-t-il ?

**Solution**

1. **À vide et en coupe.** Le couple est proportionnel au courant, $C = k \, I$. À vide, $C = 0{,}6 \times 2 = 1{,}2$ N·m : à vitesse constante, ce couple équilibre les frottements. En coupe, $C = 0{,}6 \times 9 = 5{,}4$ N·m.

   Si les frottements ne changent pas, la coupe demande $5{,}4 - 1{,}2 = 4{,}2$ N·m.

2. **Seuil.** $C = 0{,}6 \times 12 = 7{,}2$ N·m.

3. **Bourrage.** $C = 0{,}6 \times 14 = 8{,}4$ N·m, plus que les 7,2 N·m du seuil. L'alarme se déclenche et l'automate arrête l'axe avant que le moteur ne chauffe trop.

![Moteur à courant continu d'axe : le couple vaut C = 0,6 × I ; à vide, 2 A et 1,2 N·m ; en coupe, 9 A et 5,4 N·m ; au bourrage, 14 A et 8,4 N·m, au-delà du seuil d'alarme de 12 A, soit 7,2 N·m](img/mot-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** C'est $C = 0{,}6 \times I$ : le couple suit le courant.
- **La zone rouge.** Au-delà de 12 A, l'automate arrête l'axe.
- **Interprétation.** Le courant du moteur sert de capteur de couple : on surveille la charge d'une machine sans ajouter de capteur sur l'arbre.

## Exercice 4 — Ralentir un élévateur à godets

**Difficulté : 3/5**

Un élévateur à godets monte du sable. Ses godets sont toujours remplis de la même façon : le couple à fournir ne dépend donc pas de la vitesse. Son moteur asynchrone a 2 paires de pôles. À 50 Hz, il tourne à 1 450 tr/min et fournit 35 N·m.

On l'alimente par un variateur qui garde le rapport $U / f$ constant. On admet qu'à couple égal, l'écart de vitesse entre le champ et le rotor reste alors le même, ici 50 tr/min.

1. Le variateur règle la fréquence à 30 Hz. Calculer la vitesse de synchronisme, la vitesse du rotor et le glissement.
2. Calculer la puissance utile à 50 Hz et à 30 Hz.
3. Quelle fréquence faut-il régler pour que le rotor tourne à 1 200 tr/min ?

**Solution**

1. **À 30 Hz.** $n_s = 60 \times 30 / 2 = 900$ tr/min, donc $n = 900 - 50 = 850$ tr/min. Le glissement vaut :

   $$g = \frac{n_s - n}{n_s} = \frac{50}{900} \approx 0{,}056$$

   L'écart n'a pas changé, mais le glissement passe de 3,3 % à 5,6 %, car le champ est plus lent.

2. **Puissances.** On applique $P_u = C \, \omega$, avec $\omega = 2\pi n / 60$. À 50 Hz :

   $$P_u = 35 \times \frac{2\pi \times 1\,450}{60} \approx 5\,315 \text{ W}$$

   À 30 Hz, le même calcul avec 850 tr/min donne :

   $$P_u = 35 \times \frac{2\pi \times 850}{60} \approx 3\,115 \text{ W}$$

3. **Réglage.** Il faut $n_s = 1\,200 + 50 = 1\,250$ tr/min. On isole $f$ dans $n_s = 60 f / p$ :

   $$f = \frac{p \, n_s}{60} = \frac{2 \times 1\,250}{60} \approx 41{,}7 \text{ Hz}$$

Le programme donne la vitesse et la puissance pour d'autres fréquences.

```python run
from math import pi

POLE_PAIRS = 2
SPEED_GAP = 50       # écart champ - rotor, en tr/min
TORQUE = 35          # couple, en N·m
TARGET_SPEED = 1200  # vitesse voulue, en tr/min

for frequency in (50, 40, 30):
    field_speed = 60 * frequency / POLE_PAIRS
    speed = field_speed - SPEED_GAP
    slip = 100 * SPEED_GAP / field_speed
    power = TORQUE * 2 * pi * speed / 60
    line = f"{frequency} Hz : champ {field_speed:.0f} tr/min, "
    line += f"rotor {speed:.0f} tr/min, "
    line += f"glissement {slip:.1f} %, {power:.0f} W"
    print(line.replace(".", ","))
needed = POLE_PAIRS * (TARGET_SPEED + SPEED_GAP) / 60
print(f"pour {TARGET_SPEED} tr/min : {needed:.1f} Hz".replace(".", ","))
```

![Exercice 4 : caractéristiques couple-vitesse du moteur à 50 Hz et à 30 Hz, deux droites parallèles qui coupent l'axe des vitesses à 1 500 et à 900 tr/min ; au couple de 35 N·m, le rotor tourne à 1 450 et à 850 tr/min](img/mot-ventilateur.svg)

**Sur le graphe.**

- **Les deux droites.** Près du point de fonctionnement, le couple croît comme l'écart entre le champ et le rotor. Le variateur décale la droite sans changer sa pente.
- **La ligne pointillée.** Le couple de 35 N·m coupe les droites à 1 450 tr/min et à 850 tr/min.
- **Interprétation.** Le rotor suit le champ, toujours 50 tr/min en dessous. Cela tient à la charge : le couple d'un ventilateur, lui, diminue quand on le ralentit, et l'écart diminuerait aussi.

## Exercice 5 — Le moteur à courant continu d'un tapis d'évacuation

**Difficulté : 4/5**

Un tapis d'évacuation des copeaux est entraîné par un moteur à courant continu alimenté sous $U = 48$ V. Son induit a une résistance $R = 1{,}5$ Ω et sa constante vaut $k = 0{,}8$ N·m/A. On néglige les frottements dans le moteur : le couple sur l'arbre est donc égal au couple électromagnétique.

1. Le tapis demande un couple de 4 N·m. Calculer le courant, la force électromotrice et la vitesse du moteur en tr/min.
2. Calculer la puissance absorbée, la puissance utile, les pertes par effet Joule et le rendement.
3. Des copeaux s'accumulent : le couple double. Calculer la nouvelle vitesse et dire de combien elle baisse.

**Solution**

1. **Point de marche.** Le couple donne le courant :

   $$I = \frac{C}{k} = \frac{4}{0{,}8} = 5 \text{ A}$$

   Le courant donne la force électromotrice :

   $$E = U - R I = 48 - 1{,}5 \times 5 = 40{,}5 \text{ V}$$

   Et la force électromotrice donne la vitesse :

   $$\omega = \frac{E}{k} = \frac{40{,}5}{0{,}8} = 50{,}625 \text{ rad/s}$$

   En tours par minute, $n = 60 \, \omega / (2\pi) \approx 483$ tr/min.

2. **Bilan.** Le moteur absorbe $U I = 48 \times 5 = 240$ W. Il fournit $C \omega = 4 \times 50{,}625 = 202{,}5$ W et perd $R I^2 = 1{,}5 \times 5^2 = 37{,}5$ W par effet Joule. Le compte est juste : $202{,}5 + 37{,}5 = 240$ W. Le rendement vaut $202{,}5 / 240 \approx 0{,}84$.

3. **Couple doublé.** $I = 8 / 0{,}8 = 10$ A, $E = 48 - 15 = 33$ V et $\omega = 33 / 0{,}8 = 41{,}25$ rad/s, soit environ 394 tr/min. La baisse relative vaut :

   $$\frac{50{,}625 - 41{,}25}{50{,}625} \approx 0{,}185$$

   La vitesse baisse d'environ 18,5 %. Les pertes Joule, $1{,}5 \times 10^2 = 150$ W, sont 4 fois plus grandes : le moteur chauffe.

::: demonstration

**Données.** L'induit vérifie $U = R I + E$, avec $E = k \, \omega$ et $C = k \, I$. La tension $U$ est constante.

**On cherche.** La vitesse $\omega$ en fonction du couple $C$.

**Raisonnement.** Démonstration directe : on élimine le courant et la force électromotrice.

:::: calcul Vitesse en fonction du couple
- [3] On isole $E$ dans la loi de l'induit, puis on remplace $E$ par $k \, \omega$ :

  $$k \, \omega = U - R I$$

- [4] On remplace $I$ par $C / k$ :

  $$k \, \omega = U - \frac{R \, C}{k}$$

- [1] On divise par $k$, non nulle :

  $$\omega = \frac{U}{k} - \frac{R}{k^2} \, C$$

::::

**Conclusion.** La vitesse, en rad/s, est une fonction affine décroissante du couple. À vide, elle vaut $U / k = 60$ rad/s ; chaque newton-mètre fait perdre $R / k^2 \approx 2{,}34$ rad/s.

:::

![Exercice 5 : vitesse du moteur à courant continu en fonction du couple, droite qui part de 573 tr/min à vide ; à 4 N·m, 483 tr/min ; à 8 N·m, 394 tr/min](img/mot-courant-continu.svg)

**Sur le graphe.**

- **La droite bleue.** La vitesse baisse quand le couple monte, car la chute de tension $R I$ dans l'induit grandit.
- **Le point de départ.** À vide, $E = 48$ V et la vitesse vaut $48 / 0{,}8 = 60$ rad/s, soit environ 573 tr/min.
- **Interprétation.** Doubler le couple fait perdre près de 90 tr/min. Un asservissement de vitesse corrige ce ralentissement.

## Exercice 6 — Le moteur d'un convoyeur

**Difficulté : 4/5**

Un convoyeur est entraîné par un moteur asynchrone triphasé branché sur 400 V, 50 Hz. Il absorbe 10 A avec $\cos \varphi = 0{,}85$. Son rendement est $\eta_m = 0{,}9$. Il a 2 paires de pôles et tourne à 1 450 tr/min.

Un réducteur de rapport $1/20$ et de rendement $\eta_r = 0{,}95$ fait tourner un tambour de rayon $r = 0{,}2$ m. La bande ne glisse pas sur le tambour.

![Convoyeur : un moteur asynchrone de 1 450 tr/min entraîne un réducteur de rapport 1/20, qui fait tourner le tambour de rayon 0,2 m ; la bande tire la charge](img/mot-montage.svg)

1. Calculer la puissance absorbée et la puissance utile du moteur.
2. Calculer le couple du moteur et son glissement.
3. Calculer la vitesse, la puissance et le couple du tambour.
4. Calculer la force avec laquelle le tambour entraîne la bande, et la vitesse de la bande.

**Solution**

1. **Puissances.** $P_{\text{abs}} = \sqrt{3} \times 400 \times 10 \times 0{,}85 \approx 5\,889$ W et $P_u = 0{,}9 \times 5\,889 \approx 5\,300$ W.

2. **Couple et glissement.** $\omega = 2\pi \times 1\,450 / 60 \approx 151{,}84$ rad/s, donc $C = 5\,300 / 151{,}84 \approx 34{,}9$ N·m. Le champ tourne à $n_s = 1\,500$ tr/min, donc $g = 50 / 1\,500 \approx 0{,}033$, soit 3,3 %.

3. **Tambour.** Il tourne à $1\,450 / 20 = 72{,}5$ tr/min, soit $\omega_t \approx 7{,}592$ rad/s. Il reçoit $P_t = 0{,}95 \times 5\,300 = 5\,035$ W, donc $C_t = 5\,035 / 7{,}592 \approx 663{,}2$ N·m.

4. **Bande.** $F = C_t / r = 663{,}2 / 0{,}2 = 3\,316$ N et $v = \omega_t \, r = 7{,}592 \times 0{,}2 \approx 1{,}518$ m/s.

**Contrôle.** La puissance reçue par la bande vaut $F \, v = 3\,316 \times 1{,}518 \approx 5\,034$ W : on retrouve les 5 035 W du tambour, à l'arrondi près.

::: demonstration

**Données.** Le moteur fournit $P_u$ à la vitesse $\omega$. Le réducteur divise la vitesse par 20 et a le rendement $\eta_r$.

**On cherche.** Le couple $C_t$ du tambour en fonction du couple $C$ du moteur.

**Raisonnement.** Démonstration directe : on écrit la puissance de chaque côté du réducteur.

:::: calcul Effet du réducteur sur le couple
- [3] À la sortie, la puissance et la vitesse valent :

  $$P_t = \eta_r \, P_u \qquad \omega_t = \frac{\omega}{20}$$

- [4] Le couple du tambour est leur quotient. Diviser par $\omega / 20$, c'est multiplier par $20 / \omega$ :

  $$C_t = \frac{P_t}{\omega_t} = 20 \, \eta_r \, \frac{P_u}{\omega}$$

- [1] On reconnaît $C = P_u / \omega$ :

  $$C_t = 20 \, \eta_r \, C$$

::::

**Conclusion.** Le couple est multiplié par $20 \times 0{,}95 = 19$, et non par 20 : $19 \times 34{,}9 \approx 663$ N·m.

:::

Le programme suit la puissance de la prise à la bande. Changez le rapport du réducteur pour voir la vitesse et la force de la bande.

```python run
from math import pi, sqrt

VOLTAGE, CURRENT, POWER_FACTOR = 400, 10, 0.85
MOTOR_EFFICIENCY, MOTOR_SPEED = 0.9, 1450
RATIO, GEAR_EFFICIENCY, DRUM_RADIUS = 20, 0.95, 0.2


def show(text):
    print(text.replace(".", ","))


absorbed = sqrt(3) * VOLTAGE * CURRENT * POWER_FACTOR
useful = MOTOR_EFFICIENCY * absorbed
omega = 2 * pi * MOTOR_SPEED / 60
show(f"moteur : {absorbed:.0f} W absorbés, {useful:.0f} W utiles")
show(f"couple du moteur : {useful / omega:.1f} N·m")

drum_power = GEAR_EFFICIENCY * useful
drum_omega = omega / RATIO
drum_torque = drum_power / drum_omega
show(f"tambour : {MOTOR_SPEED / RATIO:.1f} tr/min, "
     f"{drum_power:.0f} W, {drum_torque:.1f} N·m")
show(f"bande : {drum_torque / DRUM_RADIUS:.0f} N "
     f"à {drum_omega * DRUM_RADIUS:.3f} m/s")
```

![Convoyeur : ≈ 5 889 W absorbés au réseau ; le moteur perd ≈ 589 W, il reste ≈ 5 300 W sur l'arbre, soit ≈ 35 N·m à 1 450 tr/min ; le réducteur perd ≈ 265 W, il reste ≈ 5 035 W au tambour, soit ≈ 663 N·m à 72,5 tr/min ; la bande tire ≈ 3 316 N à ≈ 1,52 m/s](img/mot-graphe-ex3.svg)

**Sur le schéma.**

- **La bande bleue.** ≈ 5 889 W entrent au réseau, ≈ 5 300 W sortent sur l'arbre, ≈ 5 035 W arrivent au tambour.
- **Les flèches rouges.** Le moteur perd ≈ 589 W, le réducteur ≈ 265 W.
- **Les nombres violets.** Le réducteur divise la vitesse par 20 et multiplie le couple par 19.
- **Interprétation.** La puissance se conserve aux pertes près ; seul le partage entre couple et vitesse change d'un bloc à l'autre.

## Exercice 7 — Motoriser un palan d'atelier (exercice pivot : choisir le moteur et le réducteur)

**Difficulté : 5/5**

On motorise un palan qui doit lever une charge de 500 kg à 0,25 m/s, à 1 % près. Le câble s'enroule sur un tambour de diamètre 200 mm. L'intensité de la pesanteur vaut 9,81 N/kg. Le réducteur, entre le moteur et le tambour, a un rendement de 0,9.

Le catalogue propose :

- des moteurs asynchrones à 4 pôles, de vitesse nominale 1 430 tr/min et de puissance utile 1,1 kW, 1,5 kW ou 2,2 kW ;
- des réducteurs de rapport 1/40, 1/50 ou 1/60.

On étudie la montée à vitesse constante. On néglige la masse du crochet et du câble, et l'on suppose que le moteur tourne à sa vitesse nominale.

![Exercice 7 : palan d'atelier ; le moteur à 1 430 tr/min entraîne un réducteur de rendement 0,9, qui fait tourner le tambour de diamètre 200 mm ; le câble lève une charge de 500 kg à 0,25 m/s](img/mot-palan.svg)

**Rappel.** [Proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : un réducteur de rapport $1/60$ divise la vitesse par 60 ; la vitesse de sortie est proportionnelle à la vitesse d'entrée.

**Rappel.** [Radians et vitesse périphérique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) : $\omega = 2\pi n / 60$, en rad/s, et un point à la distance $r$ de l'axe avance à $v = r \, \omega$.

1. Calculer la puissance mécanique nécessaire pour lever la charge, puis la puissance que le moteur doit fournir. Choisir le moteur.
2. Calculer la vitesse de rotation du tambour en tr/min. Choisir le réducteur et vérifier la vitesse de levage obtenue.
3. Calculer le couple sur le tambour, puis le couple demandé au moteur. Le comparer au couple nominal du moteur choisi.
4. Un collègue propose le réducteur 1/50, « pour lever plus vite ». Le moteur choisi suffit-il ?

**Solution**

1. **Puissance.** À vitesse constante, le câble tire avec une force égale au poids, $F = 500 \times 9{,}81 = 4\,905$ N :

   $$P_{\text{charge}} = F \, v = 4\,905 \times 0{,}25 \approx 1\,226 \text{ W}$$

   Le réducteur ne transmet que 90 % de ce qu'il reçoit. Le moteur doit donc fournir :

   $$P_m = \frac{P_{\text{charge}}}{\eta} = \frac{1\,226}{0{,}9} \approx 1\,362 \text{ W}$$

   Le moteur de 1,1 kW est trop faible : on prend celui de **1,5 kW**.

2. **Réducteur.** Le rayon du tambour est $r = 0{,}1$ m, donc $\omega_t = v / r = 0{,}25 / 0{,}1 = 2{,}5$ rad/s. En tours par minute, $n_t = 60 \, \omega_t / (2\pi) \approx 23{,}87$ tr/min.

   Le rapport idéal vaut $1\,430 / 23{,}87 \approx 59{,}9$ : on prend le réducteur **1/60**. Le tambour tourne alors à $1\,430 / 60 \approx 23{,}833$ tr/min, et la charge monte à :

   $$v = 0{,}1 \times \frac{2\pi \times 23{,}833}{60} \approx 0{,}2496 \text{ m/s}$$

   L'écart avec 0,25 m/s est de 0,2 % : la vitesse convient.

3. **Couples.** Sur le tambour, $C_t = F \, r = 4\,905 \times 0{,}1 = 490{,}5$ N·m. Le réducteur multiplie le couple du moteur par $60 \times 0{,}9 = 54$, donc :

   $$C_m = \frac{C_t}{60 \, \eta} = \frac{490{,}5}{54} \approx 9{,}08 \text{ N·m}$$

   Le couple nominal du moteur vaut sa puissance divisée par sa vitesse, $\omega = 2\pi \times 1\,430 / 60 \approx 149{,}7$ rad/s :

   $$C_n = \frac{1\,500}{149{,}7} \approx 10{,}02 \text{ N·m}$$

   Le moteur travaille à $9{,}08 / 10{,}02 \approx 0{,}91$, soit 91 % de son couple nominal. Il peut le tenir sans s'échauffer trop.

4. **Avec 1/50.** La charge monterait à $0{,}2496 \times 60 / 50 \approx 0{,}30$ m/s, soit 20 % trop vite. Le moteur devrait fournir $490{,}5 / (50 \times 0{,}9) = 10{,}9$ N·m, plus que ses 10,02 N·m : il chaufferait trop. La réponse est non.

**Décision : moteur de 1,5 kW et réducteur 1/60.** La charge monte à la vitesse demandée et le moteur garde environ 9 % de marge. Pour un vrai palan, on vérifie aussi le démarrage, le frein et les règles de sécurité du levage.

```python run
from math import pi

WEIGHT = 500 * 9.81      # poids de la charge, en N
LIFT_SPEED = 0.25        # vitesse demandée, en m/s
DRUM_RADIUS = 0.1        # rayon du tambour, en m
EFFICIENCY = 0.9         # rendement du réducteur
MOTOR_OMEGA = 2 * pi * 1430 / 60   # en rad/s
RATED_POWER = 1500       # moteur choisi, en W


def show(text):
    print(text.replace(".", ","))


needed = WEIGHT * LIFT_SPEED / EFFICIENCY
show(f"puissance à fournir : {needed:.1f} W")
rated_torque = RATED_POWER / MOTOR_OMEGA
show(f"couple nominal : {rated_torque:.2f} N·m")
for ratio in (40, 50, 60):
    speed = DRUM_RADIUS * MOTOR_OMEGA / ratio
    torque = WEIGHT * DRUM_RADIUS / (ratio * EFFICIENCY)
    share = 100 * torque / rated_torque
    show(f"réducteur 1/{ratio} : {speed:.4f} m/s, "
         f"{torque:.2f} N·m, {share:.0f} % du nominal")
show(f"marge avec 1/60 : {100 - share:.0f} %")
```

![Exercice 7 : puissance que le moteur doit fournir en fonction de la masse levée à 0,25 m/s, droite qui passe par 1 362,5 W à 500 kg ; paliers du catalogue à 1 100, 1 500 et 2 200 W ; le moteur de 1,1 kW suffit jusqu'à environ 403 kg, celui de 1,5 kW jusqu'à environ 550 kg](img/mot-palan-graphe.svg)

**Sur le graphe.**

- **La droite bleue.** La puissance à fournir est proportionnelle à la masse : $P_m = m \times 9{,}81 \times 0{,}25 / 0{,}9$.
- **Les lignes pointillées.** Chaque moteur du catalogue couvre les masses jusqu'au croisement de sa ligne avec la droite.
- **Interprétation.** À 500 kg, il faut environ 1 362 W. Le moteur de 1,5 kW, qui va jusqu'à environ 550 kg, est le plus petit qui convienne.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Prenez une calculatrice.

1. Un moteur triphasé sur 400 V absorbe 5 A avec un facteur de puissance de 0,8. Calculez la puissance absorbée.
2. Un moteur asynchrone à 6 pôles tourne à 970 tr/min sur un réseau à 50 Hz. Calculez son glissement.
3. Karim affirme : « En charge, le rotor d'un moteur asynchrone tourne exactement à la vitesse du champ. » Vrai ou faux ? Justifiez par une phrase.
4. Un moteur fournit 1 500 W à 150 rad/s. Il entraîne un réducteur de rapport 1/10 et de rendement 0,9. Calculez le couple du moteur, puis celui de l'arbre de sortie.
5. Cette question vient du cours sur les signaux sinusoïdaux. Calculez la valeur maximale d'une tension sinusoïdale de valeur efficace 230 V.

**Solution**

1. **Environ 2 771 W.** On multiplie $\sqrt{3}$ par 400, par 5 et par 0,8. À revoir : [La puissance électrique absorbée](#la-puissance-electrique-absorbee).
2. **3 %.** 6 pôles font 3 paires : le champ tourne à 1 000 tr/min, et l'écart est de 30 tr/min. À revoir : [Vitesse de synchronisme et glissement](#vitesse-de-synchronisme-et-glissement).
3. **Faux.** À la même vitesse, le champ ne défilerait plus devant le rotor : il n'y aurait ni courant induit, ni couple. À revoir : [Le moteur asynchrone : un champ qui tourne](#le-moteur-asynchrone-un-champ-qui-tourne).
4. **10 N·m, puis 90 N·m.** On divise 1 500 par 150, puis on multiplie par 10 et par 0,9. À revoir : [Puissance utile et couple](#puissance-utile-et-couple).
5. **Environ 325 V.** On multiplie 230 par $\sqrt{2}$. À revoir : [signaux sinusoïdaux](signaux-sinusoidaux.md).

## L'essentiel

- La puissance électrique absorbée se calcule côté réseau, en monophasé puis en triphasé.
  - $\boldsymbol{P = U \, I \cos \varphi}$
  - $\boldsymbol{P = \sqrt{3} \, U \, I \cos \varphi}$
- Le champ du moteur asynchrone tourne à la vitesse de synchronisme ; le rotor glisse un peu en dessous.
  - $\boldsymbol{n_s = \dfrac{60 \, f}{p}}$
  - $\boldsymbol{g = \dfrac{n_s - n}{n_s}}$
- La puissance mécanique se partage entre couple et vitesse, avec $\omega$ en rad/s.
  - $\boldsymbol{C = \dfrac{P_u}{\omega}}$
- Les rendements d'une chaîne se multiplient.
  - $\boldsymbol{\eta_{\text{total}} = \eta_1 \times \eta_2 \times \eta_3}$
- Dans un moteur à courant continu, le courant donne le couple, et la force électromotrice donne la vitesse.
  - $\boldsymbol{C = k \, I}$
  - $\boldsymbol{E = k \, \omega}$
- Image mentale : un tuyau qui fuit un peu à chaque raccord. La puissance entre au réseau, chaque bloc en perd une part, et le réducteur échange de la vitesse contre du couple.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire la plaque d'un moteur asynchrone | $p$ = nombre de pôles / 2, $n_s = 60 f / p$, $g = (n_s - n) / n_s$ | Exercice 1 |
| Calculer une puissance en triphasé | $P = \sqrt{3} \, U I \cos \varphi$, avec $U$ entre deux phases | Exercice 6 |
| Trouver le courant à partir de la puissance absorbée | $I = P / (\sqrt{3} \, U \cos \varphi)$ | Les formules |
| Passer de la puissance au couple | $C = P_u / \omega$, $\omega = 2\pi n / 60$ | Exemple travaillé |
| Remonter une chaîne d'énergie | $P = P_u / \eta_{\text{total}}$ | Exercice 2 |
| Surveiller la charge d'un axe | $C = k I$ et seuil de courant | Exercice 3 |
| Régler la vitesse par un variateur | $f = p \, n_s / 60$, écart $n_s - n$ constant à couple constant | Exercice 4 |
| Prévoir la vitesse d'un moteur à courant continu | $U = R I + E$, $E = k \omega$, $C = k I$ | Exercice 5 |
| Passer par un réducteur de rapport $1/N$ | vitesse divisée par $N$, couple multiplié par $N \, \eta$ | Exercice 6 |
| Passer du tambour à la bande ou au câble | $F = C / r$, $v = \omega r$ | Exercice 6 |
| Choisir un moteur et un réducteur | puissance de la charge $F v$, divisée par $\eta$ ; puis vitesse du moteur / vitesse du tambour | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Georges Stentz, *Circuits électriques alimentés en régime sinusoïdal monophasé et triphasé équilibré*, École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/stentz1/3KEL1M01/PDF/3KEL1M01-SN2021.pdf) : « Puissance en monophasé, puis en triphasé ».
- [Thierry Nowak, *Fondamentaux de la transmission de puissance électromécanique*, « Moteur asynchrone, étude des grandeurs caractéristiques », École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/mas_modele_1.html) : « Vitesse du champ tournant ».
- [Thierry Nowak, même cours, « Choix du couple moteur »](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/choix_couple_moteur.html) : « Puissance d'un arbre qui tourne », puis la lecture de la plaque et le choix du moteur de l'exercice 7.
- [Thierry Nowak, même cours, « La variation de vitesse du moteur asynchrone »](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/mas_variation_vitesse.html) : rapport $U / f$ constant, couple maximal au-delà de 50 Hz et droites décalées de l'exercice 4.
- [Delphine Chareyron, Hélène Horsin Molinaro et Bernard Multon, *Comment définir le rendement d'un convertisseur d'énergie ?*, École normale supérieure Paris-Saclay, 2021](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/12858/12858-les-chiffres-de-lenergie-comment-definir-le-rendement-dun-convertisseur-denergie-ensps.pdf) : « Les rendements se multiplient ».
- [Bruno François, *La machine à courant continu, modèle mathématique et alimentation*, université de Lille](https://l2ep.univ-lille.fr/pagesperso/francois/files/ITEEM1_04_modele%20de%20la%20mcc.pdf) : « Le couple est proportionnel au courant ».

## Vidéos et liens

- [Vidéo — Emmanuel Boutin, institut universitaire de technologie (IUT) de Saint-Nazaire : moteur asynchrone triphasé, constitution, fonctionnement, vitesse, rendement](https://www.youtube.com/watch?v=IYftOq6IZZQ)
- [Vidéo — Emmanuel Boutin, IUT de Saint-Nazaire : exercice, plaque signalétique d'un moteur asynchrone](https://www.youtube.com/watch?v=SgdtNv34XdU)
- [Vidéo — Emmanuel Boutin, IUT de Saint-Nazaire : exercice, couplage et puissances d'un moteur triphasé](https://www.youtube.com/watch?v=7m0NuF0kotE)
- [Vidéos : le moteur asynchrone triphasé (YouTube)](https://www.youtube.com/results?search_query=moteur+asynchrone+triphas%C3%A9+champ+tournant)
- [Vidéos : puissance en triphasé, P = √3 U I cos φ (YouTube)](https://www.youtube.com/results?search_query=puissance+triphas%C3%A9+racine+de+3+U+I+cos+phi)
- [Vidéos : glissement d'un moteur asynchrone (YouTube)](https://www.youtube.com/results?search_query=glissement+moteur+asynchrone+vitesse+de+synchronisme)
- [Vidéos : chaîne d'énergie et rendement global (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+d%27%C3%A9nergie+rendement+global)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
