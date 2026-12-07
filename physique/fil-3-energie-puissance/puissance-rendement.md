---
titre: Puissance, couple et rendement d'une chaîne
niveau: intermediaire
classe: Terminale
tags: [terminale, puissance, watt, couple, vitesse angulaire, rendement, kilowattheure]
ordre: 4
resume: La puissance P = W / Δt mesure le rythme du transfert d'énergie, en watts. En translation P = F × v, en rotation P = C × ω avec ω en rad/s. Le rendement η = P utile / P absorbée est inférieur à 1, et les rendements d'une chaîne se multiplient. L'énergie consommée E = P × Δt se facture en kWh.
---

> **Fil rouge 3 (énergie & puissance)** · **Vient de** : [énergie cinétique et énergie mécanique](energie-cinetique-potentielle.md) (1ère), [travail d'une force](travail-energie.md) (1ère) · outil maths : [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) · **Sert à** : [poulies, palans et courroies](poulies-palans-courroies.md) (BUT), [bilans de puissance et choix d'un moteur](energetique-bilans-puissance.md) (BUT)

# Ce que la notion représente

## La puissance, un débit d'énergie

Deux treuils montent la même charge de 250 kg à 2 m de haut. Ils lui transfèrent la même énergie, 4 905 J. Pourtant, le premier met 10 s et le second 5 s : le second est **plus puissant**. La **puissance** mesure le rythme auquel l'énergie est transférée. Elle s'exprime en **watts** (W) : 1 W correspond à 1 J transféré chaque seconde.

![Deux treuils transfèrent 4 905 J : A en 10 s (490,5 W), B en 5 s (981 W) ; la pente de chaque droite est la puissance](img/pui-rythme.svg)

L'énergie se compte en joules, la puissance en joules par seconde. La distinction est la même qu'entre une distance et une vitesse : la puissance est la **dérivée** de l'énergie par rapport au temps, comme la vitesse est la dérivée de la position.

::: facile
La **puissance** dit à quelle vitesse l'énergie passe.
Elle se mesure en **watts**, avec le symbole W.
1 watt, c'est 1 joule chaque seconde.
Un moteur plus puissant fait le même travail plus vite.
:::

## La puissance d'une rotation

À l'atelier, la plupart des machines transmettent leur puissance par des arbres qui tournent : broches, réducteurs, tambours. Une force $F$ appliquée à la distance $r$ de l'axe exerce un **couple** $C = F \times r$, en newtons-mètres (N·m). La vitesse de rotation se mesure par la **vitesse angulaire** $\omega$, en radians par seconde.

![Tambour de rayon r : la force F tangente exerce le couple C = F × r ; P = C × ω, avec ω = 2 π N / 60](img/pui-couple.svg)

Les catalogues donnent la fréquence de rotation $N$ en tours par minute. Un tour vaut $2\pi$ radians et une minute vaut 60 secondes : il faut convertir avant tout calcul.

::: facile
Un moteur fait tourner un arbre.
Le **couple** dit avec quelle force l'arbre tourne.
La vitesse de rotation se compte en tours par minute.
Pour calculer, on la change en radians par seconde.
:::

## Rendement et chaîne de puissance

Aucune machine ne restitue toute la puissance qu'elle reçoit. Le **rendement** $\eta$ (lettre grecque « êta ») est la part de la puissance absorbée qui ressort en puissance utile. Il est toujours inférieur à 1 : le reste part en pertes, surtout en chaleur.

Dans une chaîne de puissance, chaque bloc reçoit la puissance utile du bloc précédent. Les rendements se **multiplient**, comme les rapports d'un train d'engrenages.

![Chaîne réseau, moteur (η1), réducteur (η2), tapis : η total = η1 × η2](img/pui-chaine.svg)

> **À retenir** : la puissance est un débit d'énergie, en watts. En rotation, elle vaut couple fois vitesse angulaire, en rad/s. Les rendements d'une chaîne se multiplient, et le total est toujours inférieur à 1.

::: facile
Une machine perd toujours un peu de puissance.
Le **rendement** dit quelle part ressort utile.
Il est toujours plus petit que 1.
Dans une chaîne de machines, les pertes s'accumulent.
:::

```mermaid
flowchart TB
    W["Énergie transférée<br/>W, en J"] -->|"divisée par Δt"| P["Puissance<br/>P, en W"]
    P --> T["Translation :<br/>P = F × v"]
    P --> R["Rotation :<br/>P = C × ω"]
    P --> E["Rendement :<br/>η = P utile / P absorbée"]
```

# Les formules

## Puissance moyenne

La puissance moyenne d'un transfert d'énergie $W$ réalisé pendant la durée $\Delta t$ vaut :

$$P = \frac{W}{\Delta t}$$

Pour une force constante $F$ dont le point d'application avance à la vitesse $v$, dans la direction de la force :

$$P = F \times v$$

**Ce que cela représente.**

- **Données.** Un vérin pousse avec 1 200 N sur 0,25 m en 0,5 s.
- **Méthode.** $W = 1\,200 \times 0{,}25 = 300$ J, puis $P = \dfrac{W}{\Delta t}$.
- **Résultat.** $P = 600$ W, comme $F \times v = 1\,200 \times 0{,}5 = 600$ W.
- **Interprétation.** Sur le graphe de la puissance en fonction du temps, le travail est l'aire sous la courbe : le BUT généralisera ce calcul avec une intégrale.

![Puissance du vérin : 600 W constants pendant 0,5 s ; l'aire du rectangle vaut 300 J](img/pui-graphe-ex1.svg)

## Puissance en rotation

$$P = C \times \omega \qquad \text{avec} \qquad \omega = \frac{2 \pi N}{60}$$

$\omega$ en rad/s, $N$ en tr/min, $C$ en N·m, $P$ en W.

## Rendement

$$\eta = \frac{P_{\text{utile}}}{P_{\text{absorbée}}} < 1 \qquad \eta_{\text{total}} = \eta_1 \times \eta_2 \times \cdots$$

**Ce que cela représente.**

- **Données.** Un moteur de rendement 0,90 et un réducteur de rendement 0,95.
- **Méthode.** On multiplie les rendements : $\eta_{\text{total}} = 0{,}90 \times 0{,}95$.
- **Résultat.** $\eta_{\text{total}} = 0{,}855$ : sur 4 000 W absorbés, 3 420 W arrivent au tapis.
- **Interprétation.** On ne multiplie pas les pertes et on n'additionne pas les rendements : chaque bloc garde une fraction de ce qu'il reçoit.

## Énergie consommée

$$E = P \times \Delta t$$

Avec $P$ en kilowatts et $\Delta t$ en heures, $E$ s'exprime en **kilowattheures** (kWh) : 1 kWh $= 1\,000 \text{ W} \times 3\,600 \text{ s} = 3{,}6 \times 10^6$ J. C'est l'unité des factures d'électricité.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $P$ | puissance, en W | 4 kW pour un moteur de convoyeur |
| $C$ | couple, en N·m | couple sur l'arbre d'une broche |
| $\omega$ | vitesse angulaire, en rad/s | 151,8 rad/s à 1 450 tr/min |
| $N$ | fréquence de rotation, en tr/min | 6 000 tr/min pour une broche |
| $\eta$ | rendement, sans unité, inférieur à 1 | 0,95 pour un réducteur |
| $E$ | énergie consommée, en J ou en kWh | 10 kWh pour une séance de 2,5 h |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    K["Énergie mécanique<br/>(1ère)"] --> N["Puissance et<br/>rendement (Tle)"]
    R["Radians<br/>(maths, trigonométrie)"] --> N
    G["Trains d'engrenages<br/>(maths, trigonométrie)"] --> N
    N --> B["Bilans de puissance<br/>(BUT)"]
    click K href "energie-cinetique-potentielle.md"
    click R href "../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md"
    click G href "../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md"
    click B href "energetique-bilans-puissance.md"
```

La Première comptait l'énergie en joules ; la Terminale compte son **débit**, en watts. La conversion des tours par minute en [radians par seconde](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) vient de la trigonométrie, et la multiplication des rendements suit la même logique que les rapports d'un [train d'engrenages](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md).

Au BUT, le [bilan de puissance](energetique-bilans-puissance.md) remonte la chaîne depuis l'outil pour choisir le moteur d'une machine, et traite les cycles où la puissance varie.

# Exemple travaillé

**Le moteur d'un convoyeur absorbe 4 kW. Son rendement vaut 0,90 et il tourne à 1 450 tr/min. Il entraîne un réducteur de rendement 0,95.** On cherche la puissance utile, les pertes et le couple sur l'arbre du moteur.

**Étape 1, rendement total.** Les rendements se multiplient :

$$\eta_{\text{total}} = 0{,}90 \times 0{,}95 = 0{,}855$$

**Étape 2, puissance utile.**

$$P_u = \eta_{\text{total}} \times P_{\text{absorbée}} = 0{,}855 \times 4\,000 = 3\,420 \text{ W}$$

**Étape 3, pertes.** $4\,000 - 3\,420 = 580$ W partent en chaleur. Le moteur en perd $4\,000 \times 0{,}10 = 400$ W ; le réducteur reçoit 3 600 W et en perd $3\,600 \times 0{,}05 = 180$ W. On retrouve $400 + 180 = 580$ W ✓.

**Étape 4, couple sur l'arbre du moteur.** On convertit la fréquence de rotation :

$$\omega = \frac{2 \pi \times 1\,450}{60} \approx 151{,}8 \text{ rad/s}$$

Le couple se calcule avec la puissance **mécanique fournie** par le moteur, 3 600 W, et non avec la puissance électrique absorbée :

$$C = \frac{P}{\omega} = \frac{3\,600}{151{,}8} \approx 23{,}7 \text{ N·m}$$

![Flux de puissance du convoyeur : 4 000 W absorbés, 400 W perdus par le moteur, 180 W par le réducteur, 3 420 W utiles](img/pui-graphe-ex.svg)

**Sur le schéma.**

- **La bande bleue.** Elle s'amincit à chaque bloc : 4 000 W, puis 3 600 W, puis 3 420 W.
- **Les flèches rouges.** Le moteur perd 400 W, le réducteur 180 W : le moteur est la première source de chaleur.
- **Interprétation.** Le rendement total, 0,855, est plus petit que le rendement de chaque bloc. Une chaîne plus longue a toujours un rendement plus faible.

# Pièges classiques

> **Piège classique** : laisser la fréquence de rotation en tr/min dans $P = C \times \omega$. La formule exige des rad/s. Oublier la conversion fausse le résultat d'un facteur 9,55, le quotient de 60 par $2\pi$ : un couple de 23,7 N·m deviendrait 2,48 N·m.

> **Piège n°2** : additionner les rendements, ou faire leur moyenne. Un moteur de rendement 0,90 suivi d'un réducteur de rendement 0,95 ne donnent ni 1,85 ni 0,925, mais $0{,}90 \times 0{,}95 = 0{,}855$.

> **Piège n°3** : obtenir un rendement égal ou supérieur à 1. Toute machine réelle dissipe de l'énergie : $\eta < 1$. Un rendement de 1,1 signale une erreur, par exemple une puissance utile et une puissance absorbée inversées.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La puissance d'un vérin

Un vérin pneumatique pousse une pièce avec une force constante de 1 200 N, dans le sens du déplacement, sur une course de 0,25 m. La course dure 0,5 s, à vitesse constante.

1. Calculer le travail fourni par le vérin.
2. En déduire sa puissance moyenne.
3. Retrouver cette puissance à partir de la vitesse de la tige.

**Solution**

1. La force a le sens du déplacement : $W = 1\,200 \times 0{,}25 = 300$ J.

2. On divise le travail par la durée :

   $$P = \frac{300}{0{,}5} = 600 \text{ W}$$

3. La vitesse de la tige vaut $v = 0{,}25 / 0{,}5 = 0{,}5$ m/s, et $P = F \times v = 1\,200 \times 0{,}5 = 600$ W. Les deux méthodes donnent le même résultat.

::: demonstration

**Données.** $F = 1\,200$ N ; $d = 0{,}25$ m ; $\Delta t = 0{,}5$ s ; force dans le sens du déplacement, vitesse constante.

**Travail.** La force et le déplacement ont même sens, $\cos 0° = 1$ :

$$W = F \times d = 1\,200 \times 0{,}25 = 300 \text{ J}$$

**Puissance moyenne.**

$$P = \frac{W}{\Delta t} = \frac{300}{0{,}5} = 600 \text{ W}$$

**Puissance à partir de la vitesse.**

:::: calcul Puissance d'une force constante
- [3] On remplace le travail par son expression dans la définition de la puissance :

  $$P = \frac{W}{\Delta t} = \frac{F \times d}{\Delta t}$$

- [4] La force est constante, on la sort du quotient : $P = F \times \dfrac{d}{\Delta t}$.
- [4] À vitesse constante, le quotient $\dfrac{d}{\Delta t}$ est la vitesse $v$ de la tige.
- [2] La puissance s'écrit :

  $$P = F \times v$$

- [1] Application numérique, avec $v = 0{,}25 / 0{,}5 = 0{,}5$ m/s :

  $$P = 1\,200 \times 0{,}5 = 600 \text{ W}$$

::::

**Conclusion.** Le vérin fournit 300 J en 0,5 s, soit une puissance de 600 W.

:::

```python run
F = 1200     # force du vérin, en N
d = 0.25     # course, en m
dt = 0.5     # durée de la course, en s
W = F * d
P = W / dt
v = d / dt
print(f"W = {W:.0f} J ; P = W / dt = {P:.0f} W")
print(f"v = {v:.2f} m/s ; P = F × v = {F * v:.0f} W")
```

![Puissance du vérin : 600 W constants pendant 0,5 s ; l'aire du rectangle vaut 300 J](img/pui-graphe-ex1.svg)

**Sur le graphe.**

- **Le rectangle orange.** Sa hauteur est la puissance, 600 W, et sa largeur la durée, 0,5 s.
- **Son aire.** Elle vaut $600 \times 0{,}5 = 300$ J : c'est le travail fourni.
- **Interprétation.** Quand la puissance varie au cours du temps, le travail reste l'aire sous la courbe ; au BUT, on la calcule avec une intégrale.

## Exercice 2 — Le couple d'une broche

La broche d'un centre d'usinage développe une puissance mécanique de 3 kW.

1. Calculer sa vitesse angulaire à 6 000 tr/min, puis le couple disponible sur l'outil.
2. Calculer le couple disponible à 1 500 tr/min, à la même puissance.
3. Pourquoi réalise-t-on l'ébauche à basse fréquence de rotation ?

**Solution**

1. On convertit la fréquence de rotation, puis on divise la puissance par la vitesse angulaire :

   $$\omega = \frac{2 \pi \times 6\,000}{60} = 200 \pi \approx 628{,}3 \text{ rad/s}$$

   $$C = \frac{3\,000}{628{,}3} \approx 4{,}77 \text{ N·m}$$

2. À 1 500 tr/min, $\omega = 50 \pi \approx 157{,}1$ rad/s et $C \approx 19{,}1$ N·m : quatre fois plus.

3. L'ébauche enlève beaucoup de matière et demande un fort couple. À puissance égale, le couple est d'autant plus grand que la fréquence de rotation est faible.

::: demonstration

**Données.** $P = 3\,000$ W ; $N_1 = 6\,000$ tr/min ; $N_2 = 1\,500$ tr/min.

**Couple en fonction de la fréquence de rotation.**

:::: calcul Couple d'une broche à puissance constante
- [3] On part de la puissance en rotation et on isole le couple, en divisant par $\omega$, non nulle :

  $$C = \frac{P}{\omega}$$

- [4] On remplace $\omega$ par son expression en fonction de $N$ : $\omega = \dfrac{2 \pi N}{60}$.
- [4] Diviser par une fraction revient à multiplier par son inverse :

  $$C = P \times \frac{60}{2 \pi N} = \frac{60 \, P}{2 \pi N}$$

- [2] À $P$ constante, $C$ est inversement proportionnel à $N$ : si $N$ est multipliée par 4, $C$ est divisé par 4.
- [4] Application numérique pour $N_1$ :

  $$\omega_1 = \frac{2 \pi \times 6\,000}{60} = 200 \pi \approx 628{,}3 \text{ rad/s}$$

- [1] Les couples disponibles valent :

  $$C_1 = \frac{3\,000}{628{,}3} \approx 4{,}77 \text{ N·m} \qquad C_2 = 4 \times C_1 \approx 19{,}1 \text{ N·m}$$

::::

**Conclusion.** À 3 kW, la broche offre 4,77 N·m à 6 000 tr/min et 19,1 N·m à 1 500 tr/min.

:::

```python run
from math import pi
P = 3000          # puissance mécanique de la broche, en W
for N in (6000, 1500):   # fréquences de rotation, en tr/min
    omega = 2 * pi * N / 60
    C = P / omega
    print(f"N = {N} tr/min : omega = {omega:.1f} rad/s, C = {C:.2f} N·m")
```

![Hyperbole C = P / ω pour P = 3 kW : 19,1 N·m à 1 500 tr/min, 4,77 N·m à 6 000 tr/min](img/pui-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe violette.** C'est une hyperbole : le couple diminue quand la fréquence de rotation augmente.
- **Les deux points.** De 1 500 à 6 000 tr/min, la fréquence est multipliée par 4 et le couple divisé par 4.
- **Interprétation.** La finition, qui enlève peu de matière, se fait à haute fréquence de rotation ; l'ébauche, à basse fréquence, là où le couple est grand.

## Exercice 3 — Le convoyeur de l'atelier (exercice pivot : chaîne de puissance et coût)

Le moteur du convoyeur de l'exemple absorbe 4 kW, avec un rendement de 0,90, et tourne à 1 450 tr/min. Il entraîne un réducteur de rapport $\dfrac{1}{20}$ et de rendement 0,95, dont l'arbre de sortie entraîne le tambour du tapis. Le convoyeur fonctionne 2,5 h ; le kilowattheure coûte 0,25 €.

![Convoyeur : moteur (η1 = 0,90, 1 450 tr/min), réducteur (rapport 1/20, η2 = 0,95), tambour du tapis à 72,5 tr/min](img/pui-montage.svg)

1. Calculer la puissance utile sur l'arbre de sortie du réducteur.
2. Calculer la fréquence de rotation de l'arbre de sortie, puis le couple sur cet arbre.
3. Calculer l'énergie consommée pendant la séance, en kWh, et son coût.
4. Quelle part de ce coût paie les pertes ?

**Solution**

1. $\eta_{\text{total}} = 0{,}90 \times 0{,}95 = 0{,}855$ et $P_u = 0{,}855 \times 4\,000 = 3\,420$ W.

2. Le réducteur divise la fréquence par 20 : $N_s = 72{,}5$ tr/min, soit $\omega_s \approx 7{,}59$ rad/s. Le couple de sortie vaut :

   $$C_s = \frac{3\,420}{7{,}59} \approx 450 \text{ N·m}$$

   C'est environ 19 fois le couple du moteur.

3. $E = 4 \text{ kW} \times 2{,}5 \text{ h} = 10$ kWh, soit $10 \times 0{,}25 = 2{,}50$ €.

4. Les pertes représentent $1 - 0{,}855 = 0{,}145$ de l'énergie, soit 1,45 kWh, qui coûtent environ 0,36 €.

::: demonstration

**Données.** $P_{\text{abs}} = 4\,000$ W ; $\eta_1 = 0{,}90$ ; $\eta_2 = 0{,}95$ ; $N_m = 1\,450$ tr/min ; rapport $\dfrac{1}{20}$ ; $\Delta t = 2{,}5$ h ; prix 0,25 €/kWh.

**Puissance utile.**

$$P_u = \eta_1 \times \eta_2 \times P_{\text{abs}} = 0{,}855 \times 4\,000 = 3\,420 \text{ W}$$

**Couple de sortie.**

:::: calcul Couple sur l'arbre de sortie du réducteur
- [3] Le réducteur divise la fréquence de rotation par 20 :

  $$N_s = \frac{N_m}{20} = \frac{1\,450}{20} = 72{,}5 \text{ tr/min}$$

- [4] On convertit en rad/s :

  $$\omega_s = \frac{2 \pi \times 72{,}5}{60} \approx 7{,}592 \text{ rad/s}$$

- [4] On isole le couple dans $P_u = C_s \times \omega_s$ en divisant par $\omega_s$, non nulle.
- [2] Le couple de sortie s'écrit :

  $$C_s = \frac{P_u}{\omega_s}$$

- [1] Application numérique :

  $$C_s = \frac{3\,420}{7{,}592} \approx 450 \text{ N·m}$$

::::

**Comparaison.** Le moteur fournit 3 600 W à 151,8 rad/s, soit $C_m \approx 23{,}7$ N·m. On compare les deux couples :

$$\frac{C_s}{C_m} = \frac{450}{23{,}7} \approx 19 = 20 \times 0{,}95$$

Le réducteur multiplie le couple par 20, moins ses pertes.

**Énergie et coût.**

$$E = P_{\text{abs}} \times \Delta t = 4 \times 2{,}5 = 10 \text{ kWh}$$

$$\text{coût} = 10 \times 0{,}25 = 2{,}50 \text{ €}$$

**Part des pertes.** Les pertes représentent la fraction $1 - \eta_{\text{total}} = 0{,}145$ de l'énergie absorbée :

$$E_{\text{pertes}} = 0{,}145 \times 10 = 1{,}45 \text{ kWh} \qquad 1{,}45 \times 0{,}25 \approx 0{,}36 \text{ €}$$

**Conclusion.** Le tambour reçoit 3 420 W sous environ 450 N·m ; la séance coûte 2,50 €, dont environ 0,36 € de pertes.

:::

```python run
from math import pi
P_abs = 4000                   # puissance absorbée par le moteur, en W
eta_moteur, eta_reducteur = 0.90, 0.95
N_moteur = 1450                # tr/min
rapport = 20                   # le réducteur divise la fréquence par 20
duree_h = 2.5                  # durée de la séance, en h
prix_kwh = 0.25                # €/kWh
P_u = eta_moteur * eta_reducteur * P_abs
omega_s = 2 * pi * (N_moteur / rapport) / 60
C_s = P_u / omega_s
E = P_abs / 1000 * duree_h
pertes = (1 - eta_moteur * eta_reducteur) * E
print(f"P utile = {P_u:.0f} W ; omega sortie = {omega_s:.3f} rad/s ; C sortie = {C_s:.0f} N·m")
print(f"E = {E:.1f} kWh ; coût = {E * prix_kwh:.2f} € ; pertes = {pertes:.2f} kWh, soit {pertes * prix_kwh:.2f} €")
```

![Facture de la séance : 10 kWh, dont 8,55 kWh utiles (2,14 €) et 1,45 kWh de pertes (environ 0,36 €)](img/pui-graphe-ex3.svg)

**Sur le schéma.**

- **La partie bleue.** 8,55 kWh arrivent au tapis : c'est l'énergie réellement utile.
- **La partie rouge.** 1,45 kWh partent en chaleur, soit environ 0,36 € sur 2,50 €.
- **Interprétation.** Sur une séance, la perte paraît faible. Sur 4 000 h de fonctionnement par an, elle atteint 2 320 kWh : c'est l'enjeu du [bilan énergétique](energetique-bilans-puissance.md) au BUT.

# Ce qu'il faut retenir

- La puissance mesure le rythme du transfert d'énergie, en watts.
  - $\boldsymbol{P = \dfrac{W}{\Delta t}}$
  - $\boldsymbol{P = F \times v}$
- En rotation, la puissance vaut couple fois vitesse angulaire, en rad/s.
  - $\boldsymbol{P = C \times \omega}$
  - $\boldsymbol{\omega = \dfrac{2 \pi N}{60}}$
- Le rendement est inférieur à 1, et les rendements d'une chaîne se multiplient.
  - $\boldsymbol{\eta = \dfrac{P_{\text{utile}}}{P_{\text{absorbée}}}}$
  - $\boldsymbol{\eta_{\text{total}} = \eta_1 \times \eta_2}$
- L'énergie consommée se facture en kilowattheures.
  - $\boldsymbol{E = P \times \Delta t}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une puissance moyenne | $P = W / \Delta t$ | Exercice 1 |
| Puissance d'une force constante | $P = F \times v$ | Exercice 1 |
| Convertir tr/min en rad/s | $\omega = 2 \pi N / 60$ | Exemple travaillé |
| Puissance en rotation, couple | $P = C \times \omega$, $C = P / \omega$ | Exercice 2 |
| Rendement d'une chaîne | $\eta_{\text{total}} = \eta_1 \times \eta_2$ | Exemple travaillé |
| Couple après un réducteur | $C_s = P_u / \omega_s$ | Exercice 3 |
| Énergie consommée et coût | $E = P \times \Delta t$, en kWh | Exercice 3 |

# Ressources et liens

- [Vidéos : puissance et énergie, terminale (YouTube)](https://www.youtube.com/results?search_query=puissance+%C3%A9nergie+terminale+physique)
- [Vidéos : couple et puissance d'un moteur (YouTube)](https://www.youtube.com/results?search_query=couple+et+puissance+moteur+P%3DC%CF%89)
- [Vidéos : rendement d'une chaîne de transmission (YouTube)](https://www.youtube.com/results?search_query=rendement+cha%C3%AEne+de+transmission+puissance)
- [Vidéos : convertir les tours par minute en radians par seconde (YouTube)](https://www.youtube.com/results?search_query=convertir+tr%2Fmin+en+rad%2Fs)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
