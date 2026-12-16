---
id: Timmy-RDM-STB-TPLA-001
titre: Treillis plans : calculer les efforts dans les barres
niveau: avance
classe: BAC+2
tags: [but-gmp, R4.02, treillis, méthode des nœuds, méthode de Ritter, isostatisme, barre tendue, barre comprimée, potence]
ordre: 2
resume: Un treillis est un assemblage de barres articulées à leurs nœuds et chargées aux nœuds ; chaque barre est seulement tendue ou comprimée. On vérifie l'isostatisme par b + r = 2n, on trouve les efforts par la méthode des nœuds ou par la coupure de Ritter, puis on vérifie les barres tendues à la résistance et les barres comprimées au flambement. Exemple fil rouge : un bras de potence en treillis de 2 m.
---

> **Fil rouge 4 (stabilité, hyperstatisme et énergie)** · **Vient de** : [statique du solide et hyperstatisme](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) (physique, fil 1), [traction et compression](../fil-1-bases/traction-compression.md), [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) · outil maths : [trigonométrie dans le triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) (barres inclinées) · **Sert à** : [flambement](flambement.md) (barres comprimées), [poutres hyperstatiques](poutres-hyperstatiques.md), [énergie, Castigliano et Ménabréa](energie-castigliano-menabrea.md) (déplacement d'un nœud), éléments finis de barre (fil 6)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R4.02 « Dimensionnement des Structures » (treillis plans : hypothèses, isostatisme, méthode des nœuds, méthode de Ritter, vérification des barres tendues et comprimées) ; repère : fiche F412b « Méthodes énergétiques et modélisation par éléments finis » du PPN du DUT GMP 2010 (« barres, poutres (treillis) »)

# Ce que la notion représente

## Des barres et des nœuds plutôt qu'une poutre pleine

Au fil 2, le bras de la potence était un IPE 180 de 2 m : 37,6 kg d'acier. Une grande partie de cette matière, près de la fibre neutre, travaille peu.

On peut le remplacer par un **treillis** : un assemblage de barres droites, reliées à leurs extrémités en des points appelés **nœuds**. Les barres forment des triangles, qui ne se déforment pas sans allonger une barre.

Les pylônes, les flèches de grues, les fermes de toiture et les ponts métalliques sont des treillis. Dans ce cours, ils sont **plans** : toutes les barres et toutes les charges sont dans un même plan.

::: facile
Un treillis est fait de barres droites.
Les barres se rejoignent en des points : les **nœuds**.
Les barres forment des triangles.
Un triangle ne se déforme pas.
Le treillis est léger et raide.
:::

## Trois hypothèses : chaque barre est tendue ou comprimée

Pour calculer un treillis, on fait trois hypothèses de modèle :

- les nœuds sont des **articulations** (pivots sans frottement) ;
- les charges sont appliquées **aux nœuds** seulement ;
- le **poids propre** des barres est négligé devant les charges.

Alors chaque barre ne reçoit que deux forces, une à chaque bout. D'après le PFS, deux forces qui s'équilibrent sont opposées et portées par la droite qui joint leurs points d'application : ici, l'axe de la barre.

Le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) de la barre se réduit donc à l'**effort normal** $N$, le même tout le long : la barre est tendue ($N > 0$) ou comprimée ($N < 0$), comme au cours de [traction et compression](../fil-1-bases/traction-compression.md).

![1. Un petit treillis triangulé à nœuds articulés, avec la charge F appliquée à un nœud. 2. Une barre tendue, N > 0 : elle est tirée à ses deux bouts et elle tire les nœuds. 3. Une barre comprimée, N < 0 : elle est poussée et elle pousse les nœuds](img/tre-hypotheses.svg)

::: facile
Les nœuds sont des articulations.
Les charges sont posées sur les nœuds.
On oublie le poids des barres.
Chaque barre est alors tirée ou poussée, dans son axe.
Tirée : elle est **tendue**, N > 0.
Poussée : elle est **comprimée**, N < 0.
:::

## Une barre tendue tire ses nœuds, une barre comprimée les pousse

La convention de signe est celle de tout le cours de RDM : $N > 0$ en traction.

Vue depuis un nœud, une barre **tendue tire** le nœud vers elle ; une barre **comprimée pousse** le nœud loin d'elle. Pour calculer, on dessine toujours l'effort inconnu d'une barre **comme si elle était tendue**, en partant du nœud vers la barre. Un résultat négatif dit alors que la barre est comprimée.

Dans les dessins de ce cours, une barre tendue est **bleue**, une barre comprimée **rouge**, une barre à effort nul **grise en pointillé**.

::: facile
On suppose toujours la barre tendue.
On dessine sa force qui tire le nœud.
On calcule N.
N positif : la barre est bien tendue (bleu).
N négatif : elle est comprimée (rouge).
:::

## Autant d'équations que d'inconnues

Chaque nœud est un point en équilibre. Dans le plan, le PFS lui donne **deux équations** : somme des forces nulle selon $\vec{x}$ et selon $\vec{y}$. Les moments ne donnent rien : toutes les forces passent par le nœud.

Avec $n$ nœuds, on a $2n$ équations. Les inconnues sont les $b$ efforts dans les barres et les $r$ composantes d'actions des appuis. Le calcul par la statique seule est possible quand $b + r = 2n$ et que le treillis est bien triangulé : il est **isostatique**.

Ensuite, on choisit les sections : une barre tendue se vérifie à la résistance, une barre comprimée aussi à la résistance et au [flambement](flambement.md).

```mermaid
flowchart TB
    A["Treillis chargé<br/>aux nœuds"] --> B["Compter :<br/>b + r = 2n ?"]
    B --> C["Méthode<br/>des nœuds"]
    B --> D["Coupure<br/>de Ritter"]
    C --> E["Effort N<br/>dans chaque barre"]
    D --> E
    E --> F["Barre tendue :<br/>σ ≤ Rpe"]
    E --> G["Barre comprimée :<br/>σ ≤ Rpe et flambement"]
```

> **À retenir** : dans un treillis à nœuds articulés chargé aux nœuds, chaque barre porte un seul effort, l'effort normal $N$, positif si elle est tendue. On compte d'abord $b + r = 2n$, puis on écrit l'équilibre des nœuds, ou celui d'une partie coupée, et on vérifie chaque barre.

::: facile
Chaque nœud donne 2 équations.
Chaque barre donne 1 inconnue.
Chaque appui donne 1 ou 2 inconnues.
Autant d'équations que d'inconnues : on peut tout calculer.
:::

# Les formules

## Isostatisme d'un treillis plan

On compte les nœuds $n$, les barres $b$ et les composantes d'actions des appuis $r$ (2 pour un pivot, 1 pour un appui simple). Le treillis est isostatique quand :

$$b + r = 2n$$

S'il y a plus d'inconnues que d'équations, le treillis est hyperstatique, de degré $h = b + r - 2n$ ; s'il y en a moins, c'est un mécanisme. C'est le même comptage qu'en [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md), appliqué nœud par nœud.

**Ce que cela représente.**

- **Données.** Le bras en treillis : nœuds $H_0$ à $H_4$ et $B_0$ à $B_4$, soit $n = 10$ ; 4 + 4 membrures, 4 montants, 4 diagonales, soit $b = 16$ ; deux pivots sur le poteau, $r = 4$.
- **Méthode.** On compare les inconnues aux équations :

  $$b + r = 16 + 4 = 20 = 2 \times 10 = 2n$$

- **Résultat.** $b + r = 2n$ et chaque panneau est triangulé : le bras est isostatique.
- **Interprétation.** Les 20 équations des 10 nœuds donnent les 16 efforts et les 4 réactions.

![Compter les barres : 1. un triangle sur un pivot et un appui simple, n = 3, b = 3, r = 3, b + r = 6 = 2n, isostatique ; 2. un carré sans diagonale, b + r = 7 < 8, mécanisme qui se déforme ; 3. un carré avec ses deux diagonales, b + r = 9 > 8, hyperstatique de degré 1](img/tre-isostatisme.svg)

## La méthode des nœuds

On isole un nœud $k$. Chaque barre $kj$ exerce sur lui la force $N_{kj}\,\vec{u}_{kj}$, où $\vec{u}_{kj}$ est le vecteur unitaire qui va du nœud $k$ vers le nœud $j$. Avec la charge $\vec{F}_k$ appliquée au nœud, le PFS donne :

$$\sum_{j} N_{kj}\,\vec{u}_{kj} + \vec{F}_k = \vec{0}$$

On projette sur $\vec{x}$ et $\vec{y}$ : deux équations. On commence donc par un nœud où il n'y a que **deux barres inconnues**, puis on avance de proche en proche.

Graphiquement, les forces mises bout à bout forment un **polygone fermé** : c'est le **polygone des forces** du nœud.

**Ce que cela représente.**

- **Données.** Nœud $B_4$ du bras : $\vec{F} = -4\,905\,\vec{y}$ N ; la membrure $B_3B_4$ vers la gauche, $\vec{u} = -\vec{x}$ ; la diagonale $H_3B_4$ vers le haut à gauche, à 45° ; le montant $H_4B_4$ est nul (on le montre à l'exemple travaillé).
- **Méthode.** Projection sur $\vec{y}$, puis sur $\vec{x}$, avec $\sin 45° = \cos 45° = \sqrt{2}/2$ :

  $$N_{H_3B_4}\,\frac{\sqrt{2}}{2} - F = 0$$

  La projection sur $\vec{x}$ donne ensuite la membrure :

  $$-N_{B_3B_4} - N_{H_3B_4}\,\frac{\sqrt{2}}{2} = 0$$

- **Résultat.** $N_{H_3B_4} = F\sqrt{2} \approx 6\,937$ N (tendue) et $N_{B_3B_4} = -F = -4\,905$ N (comprimée).
- **Interprétation.** Le polygone des forces est un triangle rectangle isocèle : il se ferme, le nœud est en équilibre.

![Méthode des nœuds au nœud B4 : 1. le nœud isolé et ses trois forces, en vrai sens et en valeur absolue : F = 4 905 N vers le bas, la membrure B3B4 comprimée pousse le nœud vers la droite avec 4 905 N, la diagonale H3B4 tendue le tire vers H3 avec 6 937 N ; 2. le polygone des forces, un triangle rectangle isocèle qui se ferme](img/tre-noeud.svg)

## La méthode de Ritter (méthode des coupures)

Pour trouver l'effort dans une barre au milieu du treillis sans calculer tous les nœuds, on **coupe** le treillis par une ligne qui traverse **trois barres au plus**, non concourantes. On isole une des deux parties ; les barres coupées y exercent leurs efforts, dessinés en traction.

Le PFS de cette partie donne trois équations. Le bon choix est le **moment au point où se coupent deux des barres coupées** : il ne contient qu'une inconnue.

$$\sum M_{P}\left(\text{forces sur la partie isolée}\right) = 0$$

Pour le bras de longueur $L$ et de hauteur $h$, coupé dans le panneau qui va de $x_i$ à $x_i + a$, le moment en $B_{i+1}$ donne l'effort dans la membrure haute :

$$N_{\text{haut}} = \frac{F\,(L - x_i - a)}{h}$$

Le moment en $H_i$ donne la membrure basse, et la somme des forces verticales donne la diagonale :

$$N_{\text{bas}} = -\frac{F\,(L - x_i)}{h}$$

$$N_{\text{diag}} = \frac{F}{\sin\theta}$$

::: demonstration

**Données.** Bras de longueur $L$, de hauteur $h$, panneaux de longueur $a$, diagonales de $H_i$ vers $B_{i+1}$ inclinées de $\theta$ ; charge $F$ vers le bas au nœud $B_4$ ($x = L$, en bas).

**On cherche.** Les efforts $N_{\text{haut}}$, $N_{\text{diag}}$, $N_{\text{bas}}$ dans les trois barres coupées du panneau $[x_i\,;\,x_i + a]$.

**Raisonnement.** Démonstration directe : PFS sur la partie droite, moment en $B_{i+1}$, moment en $H_i$, puis somme des forces verticales.

**Étape 1, la partie isolée.** On garde la partie droite. Elle reçoit $F$ et les trois efforts des barres coupées, dirigés vers la coupure (traction supposée) : $N_{\text{haut}}$ en haut vers $-\vec{x}$, $N_{\text{bas}}$ en bas vers $-\vec{x}$, $N_{\text{diag}}$ vers $H_i$. Moments positifs dans le sens trigonométrique.

:::: calcul Efforts dans les trois barres coupées
- [3] Moment en $B_{i+1}$ : la diagonale et la membrure basse passent par ce point, leurs moments sont nuls.
- [4] $N_{\text{haut}}$, vers $-\vec{x}$ à la hauteur $h$ au-dessus de $B_{i+1}$, tourne dans le sens trigonométrique : moment $+h\,N_{\text{haut}}$. $F$, vers le bas, à la distance $L - x_i - a$ à droite : moment $-F\,(L - x_i - a)$.
- [2] Somme des moments en $B_{i+1}$ :

  $$h\,N_{\text{haut}} - F\,(L - x_i - a) = 0$$

- [4] On ajoute $F\,(L - x_i - a)$ aux deux membres, puis on divise par $h > 0$ :

  $$N_{\text{haut}} = \frac{F\,(L - x_i - a)}{h}$$

- [3] Moment en $H_i$ : la membrure haute et la diagonale passent par ce point.
- [4] $N_{\text{bas}}$, vers $-\vec{x}$ à la distance $h$ sous $H_i$, tourne dans le sens horaire : moment $-h\,N_{\text{bas}}$. $F$ est à la distance $L - x_i$ : moment $-F\,(L - x_i)$.
- [2] Somme des moments en $H_i$ :

  $$-h\,N_{\text{bas}} - F\,(L - x_i) = 0$$

- [4] On ajoute $F\,(L - x_i)$ aux deux membres, puis on divise par $-h$, qui est non nul :

  $$N_{\text{bas}} = -\frac{F\,(L - x_i)}{h}$$

- [3] Somme des forces selon $\vec{y}$ : seule la diagonale a une composante verticale, $N_{\text{diag}}\sin\theta$ vers le haut (vers $H_i$).
- [4] On écrit l'équilibre, puis on divise par $\sin\theta > 0$ :

  $$N_{\text{diag}}\sin\theta - F = 0$$

- [1] Résultat :

  $$N_{\text{diag}} = \frac{F}{\sin\theta}$$

::::

**Conclusion.** La membrure haute est tendue, $N_{\text{haut}} = F\,(L - x_i - a)/h$ ; la membrure basse est comprimée, $N_{\text{bas}} = -F\,(L - x_i)/h$ ; la diagonale est tendue, $N_{\text{diag}} = F/\sin\theta$ ; en newtons.

:::

**Ce que cela représente.**

- **Données.** Premier panneau : $x_0 = 0$, $a = 0{,}5$ m, $L = 2$ m, $h = 0{,}5$ m, $\theta = 45°$, $F = 4\,905$ N.
- **Méthode.** On applique les trois formules :

  $$N_{\text{haut}} = \frac{4\,905 \times 1{,}5}{0{,}5} = 14\,715 \text{ N} \qquad N_{\text{bas}} = -\frac{4\,905 \times 2}{0{,}5} = -19\,620 \text{ N}$$

- **Résultat.** $N_{\text{haut}} = +14\,715$ N, $N_{\text{bas}} = -19\,620$ N et $N_{\text{diag}} = 4\,905\sqrt{2} \approx +6\,937$ N.
- **Interprétation.** $F\,(L - x)$ est le moment fléchissant de la console : les membrures portent la flexion, avec le bras de levier $h$ ; les diagonales portent l'effort tranchant.

![Méthode de Ritter sur le bras en treillis : coupure dans le premier panneau, à travers H0H1, H0B1 et B0B1 ; on garde la partie droite ; les trois efforts N1, N2, N3 sont dessinés dans le sens de la traction ; moments en H0 (bras de levier 2 m pour F) et en B1 (1,5 m pour F) ; résultats N1 = +14 715 N, N2 = +6 937 N, N3 = −19 620 N](img/tre-ritter.svg)

## Vérifier une barre tendue

Une barre tendue est une pièce en [traction](../fil-1-bases/traction-compression.md) : sa contrainte doit rester sous la résistance pratique.

$$\sigma = \frac{N}{S} \leq R_{pe} = \frac{R_e}{s}$$

**Ce que cela représente.**

- **Données.** Membrure $H_0H_1$ : $N = 14\,715$ N ; acier S235, $R_e = 235$ MPa ; appareil de levage, $s = 3$ (choix pédagogique), donc $R_{pe} \approx 78{,}3$ MPa.
- **Méthode.** On isole $S$ dans la condition :

  $$S_{\min} = \frac{N}{R_{pe}} = \frac{14\,715}{78{,}33} \approx 188 \text{ mm}^2$$

- **Résultat.** La membrure haute demande $S \geq S_{\min} \approx 188$ mm².
- **Interprétation.** Près des goussets et des boulons, la section nette est plus petite : on la vérifie aussi.

## Vérifier une barre comprimée : résistance et flambement

Une barre comprimée se vérifie d'abord comme une barre tendue, avec $|\sigma| = |N|/S \leq R_{pe}$. Mais une barre longue et fine fléchit brusquement de côté bien avant : c'est le **flambement**, étudié dans le cours de [flambement](flambement.md).

Pour une barre articulée à ses deux bouts, la longueur de flambement est la longueur de la barre, $L_f = \ell$ (tableau des longueurs de flambement du cours de [flambement](flambement.md)). La **charge critique d'Euler**, démontrée dans ce cours, vaut :

$$P_{cr} = \frac{\pi^2\,E\,I}{L_f^2}$$

$I$ est le plus petit moment quadratique de la section. Avec l'effort de compression $P = |N|$, la condition de sécurité au flambement est celle du cours de flambement :

$$|N| \leq \frac{P_{cr}}{s}$$

La formule d'Euler ne vaut que pour une barre **élancée** :

$$\lambda = \frac{L_f}{i} \geq \lambda_{\lim} = \pi\sqrt{\frac{E}{R_e}}$$

où $i = \sqrt{I/S}$ est le rayon de giration. Pour l'acier S235 ($E = 210\,000$ MPa, $R_e = 235$ MPa), $\lambda_{\lim} \approx 93{,}9$, la même valeur que dans le cours de flambement. Une barre plus courte ($\lambda < \lambda_{\lim}$) est d'abord limitée par la résistance.

**Ce que cela représente.**

- **Données.** Membrure basse $B_0B_1$ : $N = -19\,620$ N, $L_f = \ell = 500$ mm ; on essaie un tube carré 40 × 40 × 2,6 (EN 10210-2) : $S = 382$ mm², $I = 8{,}80$ cm⁴ $= 88\,000$ mm⁴.
- **Méthode.** Rayon de giration, puis élancement :

  $$i = \sqrt{\frac{I}{S}} = \sqrt{\frac{88\,000}{382}} \approx 15{,}2 \text{ mm} \qquad \lambda = \frac{500}{15{,}18} \approx 32{,}9$$

- **Résultat.** $\lambda \approx 32{,}9 < \lambda_{\lim} \approx 93{,}9$ : la barre est courte, et $|\sigma| = 19\,620/382 \approx 51{,}4$ MPa $\leq 78{,}3$ MPa.
- **Interprétation.** Pour ce bras, les panneaux de 0,5 m tiennent les barres comprimées courtes : c'est la résistance qui décide.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $n$ | nombre de nœuds | 10 pour le bras en treillis |
| $b$ | nombre de barres | 16 pour le bras |
| $r$ | composantes d'actions des appuis | 4 : deux pivots sur le poteau |
| $N_{kj}$ | effort normal dans la barre $kj$ (N), positif en traction | $N_{B_0B_1} = -19\,620$ N |
| $\vec{u}_{kj}$ | vecteur unitaire du nœud $k$ vers le nœud $j$ | $-\vec{x}$ pour $B_3B_4$ vu de $B_4$ |
| $h$ | hauteur du treillis (bras de levier des membrures) | 0,5 m |
| $\theta$ | inclinaison des diagonales | 45° |
| $R_{pe} = R_e/s$ | résistance pratique (MPa) | 235 / 3 ≈ 78,3 MPa |
| $L_f$ | longueur de flambement (mm), $L_f = \ell$ pour une barre bi-articulée | 500 mm pour $B_0B_1$ |
| $P_{cr} = \pi^2 E I / L_f^2$ | charge critique d'Euler (N) | 729,6 kN pour $B_0B_1$ |
| $\lambda = L_f / i$ | élancement (sans unité) | 32,9 pour une barre de 0,5 m |
| $\lambda_{\lim} = \pi\sqrt{E/R_e}$ | élancement limite d'Euler | 93,9 pour le S235 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Statique du solide<br/>(physique, fil 1)"] --> T["Treillis plans"]
    B["Traction et<br/>compression"] --> T
    C["Torseur de<br/>cohésion"] --> T
    T --> D["Flambement des<br/>barres comprimées"]
    T --> E["Treillis hyperstatiques<br/>et Castigliano"]
    T --> F["Éléments finis<br/>de barre (fil 6)"]
```

Ce cours applique deux outils déjà connus :

- la [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) : isoler, compter les inconnues, écrire le PFS ;
- la [traction et compression](../fil-1-bases/traction-compression.md) : $\sigma = N/S$, condition de résistance, allongement $NL/(ES)$.

Le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) explique pourquoi une barre de treillis ne porte que $N$.

Les barres comprimées se vérifient au [flambement](flambement.md). Un treillis avec une barre de trop se calcule comme les [poutres hyperstatiques](poutres-hyperstatiques.md), et le déplacement d'un nœud s'obtient par l'[énergie de déformation et Castigliano](energie-castigliano-menabrea.md). Au fil 6, chaque barre devient un **élément fini de barre**, de raideur $ES/\ell$ : c'est la méthode des nœuds écrite en matrice.

# Exemple travaillé

**Le bras de la potence est remplacé par un treillis de 2 m de long et 0,5 m de haut, en 4 panneaux carrés. Il est articulé sur le poteau en $H_0$ et $B_0$ ; le palan est accroché au nœud $B_4$, avec $F = 4\,905$ N. Trouver l'effort dans chaque barre et les actions du poteau.**

![Le bras de potence en treillis, à l'échelle : 4 panneaux de 0,5 m, longueur L = 2 m, hauteur h = 0,5 m ; nœuds H0 à H4 en haut, B0 à B4 en bas ; H0 et B0 articulés sur le poteau ; diagonales de H0 vers B1, H1 vers B2, H2 vers B3, H3 vers B4, inclinées de θ = 45° ; F = 4 905 N vers le bas en B4](img/tre-geometrie.svg)

**Étape 1, vérifier l'isostatisme.** On compte $n = 10$ nœuds, $b = 16$ barres et $r = 4$ composantes (deux pivots). Or $b + r = 20 = 2n$ et chaque panneau est triangulé : la statique suffit.

**Étape 2, le nœud $H_4$.** Il ne reçoit aucune charge et seulement deux barres, $H_3H_4$ (horizontale) et $H_4B_4$ (verticale). La projection sur $\vec{x}$ ne contient que $N_{H_3H_4}$, celle sur $\vec{y}$ que $N_{H_4B_4}$ :

$$N_{H_3H_4} = 0 \qquad N_{H_4B_4} = 0$$

**Étape 3, le nœud $B_4$.** Il reste deux inconnues, $N_{B_3B_4}$ et $N_{H_3B_4}$. Vu de $B_4$, $\vec{u}_{B_4B_3} = -\vec{x}$ et $\vec{u}_{B_4H_3} = (-\vec{x} + \vec{y})/\sqrt{2}$.

:::: calcul Équilibre du nœud B4
- [3] On écrit la somme des forces sur le nœud, avec $\vec{F} = -F\,\vec{y}$ et $N_{H_4B_4} = 0$ :

  $$N_{B_3B_4}\,(-\vec{x}) + N_{H_3B_4}\,\frac{-\vec{x} + \vec{y}}{\sqrt{2}} - F\,\vec{y} = \vec{0}$$

- [4] Projection sur $\vec{y}$ : seule la diagonale et la charge ont une composante verticale.

  $$\frac{N_{H_3B_4}}{\sqrt{2}} - F = 0$$

- [4] On ajoute $F$, puis on multiplie par $\sqrt{2}$ :

  $$N_{H_3B_4} = F\sqrt{2} = 4\,905 \times 1{,}414 \approx 6\,937 \text{ N}$$

- [3] Projection sur $\vec{x}$ :

  $$-N_{B_3B_4} - \frac{N_{H_3B_4}}{\sqrt{2}} = 0$$

- [4] On remplace $N_{H_3B_4}/\sqrt{2}$ par $F$ et on isole $N_{B_3B_4}$.
- [1] Résultat :

  $$N_{H_3B_4} \approx +6\,937 \text{ N} \qquad N_{B_3B_4} = -F = -4\,905 \text{ N}$$

::::

La diagonale est tendue ; la membrure basse est comprimée.

**Étape 4, le nœud $H_3$.** Il reste deux inconnues, $N_{H_2H_3}$ et $N_{H_3B_3}$ ; $N_{H_3B_4}$ est connu depuis l'étape 3 et $N_{H_3H_4} = 0$. Vu de $H_3$, $\vec{u}_{H_3H_2} = -\vec{x}$, $\vec{u}_{H_3B_3} = -\vec{y}$ et $\vec{u}_{H_3B_4} = (\vec{x} - \vec{y})/\sqrt{2}$.

:::: calcul Équilibre du nœud H3
- [3] Le nœud ne porte pas de charge. Somme des forces, chaque barre dessinée en traction :

  $$N_{H_2H_3}\,(-\vec{x}) + N_{H_3B_3}\,(-\vec{y}) + N_{H_3B_4}\,\frac{\vec{x} - \vec{y}}{\sqrt{2}} = \vec{0}$$

- [3] Projection sur $\vec{x}$ : le montant est vertical, il n'y figure pas.

  $$-N_{H_2H_3} + \frac{N_{H_3B_4}}{\sqrt{2}} = 0$$

- [4] D'après l'étape 3, $N_{H_3B_4}/\sqrt{2} = F\sqrt{2}/\sqrt{2} = F$ ; on ajoute $N_{H_2H_3}$ aux deux membres :

  $$N_{H_2H_3} = F = 4\,905 \text{ N}$$

- [3] Projection sur $\vec{y}$ : la membrure haute est horizontale, elle n'y figure pas.

  $$-N_{H_3B_3} - \frac{N_{H_3B_4}}{\sqrt{2}} = 0$$

- [4] On remplace $N_{H_3B_4}/\sqrt{2}$ par $F$, on ajoute $N_{H_3B_3}$ aux deux membres : $N_{H_3B_3} = -F$.
- [1] Résultat :

  $$N_{H_2H_3} = +4\,905 \text{ N} \qquad N_{H_3B_3} = -4\,905 \text{ N}$$

::::

La membrure haute $H_2H_3$ est tendue ; le montant $H_3B_3$ est comprimé.

**Étape 5, de proche en proche.** Les nœuds $B_3$, $H_2$, $B_2$, $H_1$, $B_1$ se traitent de la même façon. À chaque panneau vers le poteau, la membrure haute gagne $+F$ et la membrure basse $-F$ ; chaque diagonale porte $F\sqrt{2}$ et chaque montant $-F$.

| Barre | $H_0H_1$ | $H_1H_2$ | $H_2H_3$ | $H_3H_4$ | $B_0B_1$ | $B_1B_2$ | $B_2B_3$ | $B_3B_4$ |
|---|---|---|---|---|---|---|---|---|
| $N$ (N) | +14 715 | +9 810 | +4 905 | 0 | −19 620 | −14 715 | −9 810 | −4 905 |

Les quatre diagonales portent $+6\,937$ N ; les montants $H_1B_1$, $H_2B_2$, $H_3B_3$ portent $-4\,905$ N et $H_4B_4$ est nul.

**Étape 6, les actions du poteau.** Au nœud $B_0$, une seule barre, $B_0B_1$, horizontale et comprimée : elle pousse $B_0$ vers le poteau avec 19 620 N. Le pivot $B_0$ répond par 19 620 N vers $+\vec{x}$, sans composante verticale.

Au nœud $H_0$, $H_0H_1$ tire vers $+\vec{x}$ avec 14 715 N, et $H_0B_1$ tire vers $B_1$, en bas à droite. On note $X_{H_0}$, $Y_{H_0}$ les composantes de l'action du pivot.

:::: calcul Action du pivot H0
- [3] La diagonale $H_0B_1$ est à 45° : ses composantes valent $N_{H_0B_1}\cos 45°$ sur $\vec{x}$ et $-N_{H_0B_1}\sin 45°$ sur $\vec{y}$.
- [4] Avec $N_{H_0B_1} = F\sqrt{2}$ et $\cos 45° = \sin 45° = \sqrt{2}/2$ :

  $$F\sqrt{2} \times \frac{\sqrt{2}}{2} = F = 4\,905 \text{ N}$$

- [3] Projection sur $\vec{x}$ de l'équilibre du nœud $H_0$ :

  $$X_{H_0} + 14\,715 + 4\,905 = 0$$

- [4] Projection sur $\vec{y}$ : $Y_{H_0} - 4\,905 = 0$ ; on isole chaque inconnue en retranchant les termes connus.
- [1] Résultat :

  $$X_{H_0} = -19\,620 \text{ N} \qquad Y_{H_0} = +4\,905 \text{ N}$$

::::

**Étape 7, vérifier.** Sur le bras entier, les réactions verticales valent $4\,905$ N $= F$. Moments en $B_0$, en N·m : $0{,}5 \times 19\,620 - 2 \times 4\,905 = 9\,810 - 9\,810 = 0$ ✓. La méthode de Ritter redonne $N_{H_0H_1} = +14\,715$ N et $N_{B_0B_1} = -19\,620$ N ✓.

La vérification en Python reprend les nœuds dans le même ordre, de $B_4$ vers le poteau, panneau par panneau :

```python run
import math

F = 500 * 9.81                # N, load at node B4
PANEL = 0.5                   # m, panel length = arm height
PANEL_COUNT = 4
ARM_LENGTH = PANEL_COUNT * PANEL    # m
C45 = math.sqrt(2) / 2        # cos 45° = sin 45°

# panel k (k = 1..4): top chord H(k-1)H(k), bottom chord B(k-1)B(k),
# diagonal H(k-1)B(k), post H(k)B(k); tension positive
top, bottom, diag, post = {}, {}, {}, {}
top[PANEL_COUNT] = 0.0       # node H4: no load, two bars at right angle
post[PANEL_COUNT] = 0.0
bottom[PANEL_COUNT + 1] = 0.0     # no bar to the right of B4
for k in range(PANEL_COUNT, 0, -1):
    load = F if k == PANEL_COUNT else 0.0
    # node B(k): projection on y, then on x
    diag[k] = (load - post[k]) / C45
    bottom[k] = bottom[k + 1] - diag[k] * C45
    # node H(k-1): projection on x, then on y
    if k > 1:
        top[k - 1] = top[k] + diag[k] * C45
        post[k - 1] = -diag[k] * C45

panels = range(1, PANEL_COUNT + 1)
print("top chord H0H1..H3H4   :", [round(top[k]) for k in panels])
print("bottom chord B0B1..B3B4:", [round(bottom[k]) for k in panels])
print("posts H1B1..H4B4       :", [round(post[k]) for k in panels])
print("diagonals              :", [round(diag[k]) for k in panels])
x_h0 = -(top[1] + diag[1] * C45)
y_h0 = diag[1] * C45
print(f"H0: X = {x_h0:.0f} N, Y = {y_h0:.0f} N ; B0: X = {-bottom[1]:.0f} N")
print(f"moment about B0: {PANEL * -x_h0 - ARM_LENGTH * F:.0f} N.m")
```

![Efforts normaux dans les 16 barres du bras en treillis, en newtons : membrure haute tendue +14 715, +9 810, +4 905, 0 ; membrure basse comprimée −19 620, −14 715, −9 810, −4 905 ; montants −4 905 sauf H4B4 nul ; diagonales tendues +6 937 ; réactions du poteau en vrai sens : en H0, 19 620 N vers la gauche et 4 905 N vers le haut ; en B0, 19 620 N vers la droite](img/tre-efforts.svg)

**Sur le schéma.**

- **Barres bleues.** La membrure haute et les diagonales sont tendues ; l'effort de la membrure haute grandit vers le poteau.
- **Barres rouges.** La membrure basse et les montants sont comprimés ; $B_0B_1$ porte le plus grand effort, 19 620 N.
- **Pointillés gris.** $H_3H_4$ et $H_4B_4$ ne portent rien sous cette charge.
- **Flèches vertes.** Les actions du poteau, en vrai sens et en valeur absolue : un couple de deux forces de 19 620 N, à 0,5 m l'une de l'autre, plus 4 905 N vers le haut.
- **Interprétation.** Le couple $19\,620 \times 0{,}5 = 9\,810$ N·m est le moment d'encastrement $F L$ du bras plein du fil 2, porté ici par les deux membrures.

# Pièges classiques

> **Piège classique** : dessiner l'effort d'une barre dans un sens différent d'un nœud à l'autre. Avec $N_{B_3B_4}$ en traction en $B_4$, puis en compression en $B_3$, on trouve $-4\,905$ N puis $+4\,905$ N pour la même barre. Dessinez toujours l'effort inconnu en traction, en partant du nœud vers la barre.

> **Piège n°2** : supprimer une barre à effort nul. $H_3H_4$ et $H_4B_4$ sont nulles quand le palan est accroché en $B_4$. Si on l'accroche en $H_4$, l'équilibre de $H_4$ donne $N_{H_4B_4} = -4\,905$ N. Une barre nulle pour un cas de charge travaille dans un autre, et elle tient les barres comprimées contre le flambement.

> **Piège n°3** : croire que $b + r = 2n$ suffit. Un treillis de deux panneaux carrés, l'un avec ses deux diagonales, l'autre sans diagonale, vérifie le comptage : le premier panneau est hyperstatique, le second est un mécanisme. Vérifiez aussi que chaque panneau est triangulé.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La ferme triangulaire d'un appentis

**Difficulté : 1/5**

**Énoncé.** La ferme d'un appentis est un triangle $ABC$ : l'entrait $AB$ horizontal de 4 m, et deux arbalétriers $AC$ et $BC$ qui se rejoignent au faîte $C$, 1 m au-dessus du milieu de $AB$. $A$ est un pivot, $B$ un appui simple. La couverture apporte $F = 10$ kN vers le bas au nœud $C$.

1. Vérifier que la ferme est isostatique.
2. Calculer les réactions en $A$ et en $B$.
3. Par la méthode des nœuds en $A$, calculer $N_{AC}$ et $N_{AB}$. Quelle barre est tendue ?

**Solution**

1. **Comptage.** $n = 3$, $b = 3$, $r = 2 + 1 = 3$ : $b + r = 6 = 2n$, la ferme est isostatique.
2. **Réactions.** Par symétrie, $Y_A = Y_B = F/2 = 5$ kN vers le haut, et $X_A = 0$.
3. **Nœud A.** L'arbalétrier fait $\alpha$ avec $\tan\alpha = 1/2$, soit $\alpha \approx 26{,}57°$ ; $N_{AC} = -Y_A/\sin\alpha \approx -11{,}18$ kN (comprimé) et $N_{AB} = -N_{AC}\cos\alpha = 10$ kN (tendu).

::: demonstration

**Données.** $AB = 4$ m ; hauteur 1 m ; $F = 10$ kN en $C$ ; pivot en $A$, appui simple en $B$.

**On cherche.** Le degré d'isostatisme, les réactions, $N_{AC}$ et $N_{AB}$.

**Raisonnement.** Démonstration directe : on compte les inconnues, on écrit l'équilibre de la ferme entière, puis celui du nœud $A$ en projection sur $\vec{x}$ et $\vec{y}$, efforts comptés positifs en traction.

:::: calcul Ferme triangulaire par la méthode des nœuds
- [3] Isostatisme :

  $$b + r = 3 + 3 = 6 = 2 \times 3 = 2n$$

- [4] Équilibre de la ferme : la somme des moments en $A$ donne $Y_B \times 4 = 10 \times 2$, donc $Y_B = 5$ kN, puis $Y_A = 10 - 5 = 5$ kN ; aucune force horizontale, $X_A = 0$.
- [4] Angle de l'arbalétrier : $\tan\alpha = 1/2$, d'où $\sin\alpha \approx 0{,}447\,2$ et $\cos\alpha \approx 0{,}894\,4$.
- [3] Nœud $A$, la barre $AC$ tire $A$ vers $C$ quand elle est tendue ; projection sur $\vec{y}$ :

  $$Y_A + N_{AC}\sin\alpha = 0 \qquad N_{AC} = -\frac{5}{0{,}447\,2} \approx -11{,}18 \text{ kN}$$

- [4] Projection sur $\vec{x}$ : $N_{AB} + N_{AC}\cos\alpha = 0$, donc $N_{AB} = 11{,}18 \times 0{,}894\,4 \approx 10{,}0$ kN.
- [1] Résultat :

  $$N_{AC} = N_{BC} \approx -11{,}18 \text{ kN (comprimés)} \qquad N_{AB} = 10 \text{ kN (tendu)}$$

::::

**Conclusion.** La ferme est isostatique ; $Y_A = Y_B = 5$ kN. Les arbalétriers sont comprimés à 11,18 kN, l'entrait est tendu à 10 kN : il empêche les arbalétriers de s'écarter.

:::

```python run
import math

SPAN = 4.0      # m
RISE = 1.0      # m
LOAD = 10.0     # kN, au faîte


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


nodes, bars, reactions = 3, 3, 3
print(f"b + r = {bars + reactions}, 2n = {2 * nodes}")
support = LOAD / 2
angle = math.atan2(RISE, SPAN / 2)
rafter = -support / math.sin(angle)
tie = -rafter * math.cos(angle)
print(f"YA = YB = {fr(support)} kN, α = {fr(math.degrees(angle), 2)}°")
print(f"N_AC = N_BC = {fr(rafter, 2)} kN, N_AB = {fr(tie, 2)} kN")
```

![Exercice 1 : ferme triangulaire à l'échelle, entrait AB de 4 m, faîte C à 1 m au-dessus du milieu ; F = 10 kN vers le bas en C ; réactions 5 kN vers le haut en A (pivot) et en B (appui simple) ; arbalétriers AC et BC comprimés à −11,18 kN (rouge), entrait AB tendu à +10 kN (bleu)](img/tre-ferme.svg)

**Sur le schéma.**

- **Arbalétriers rouges.** Comprimés à 11,18 kN : plus que la charge, parce qu'ils sont peu inclinés.
- **Entrait bleu.** Tendu à 10 kN : il retient le pied des arbalétriers.
- **Interprétation.** Plus la ferme est plate, plus ses barres sont chargées : avec $\alpha$ petit, $1/\sin\alpha$ devient grand.

## Exercice 2 — La console murale du poste de soudage

**Difficulté : 2/5**

Une console murale porte un petit palan de 300 kg. Elle est faite d'un tirant horizontal $AB$ de 1,2 m et d'une bielle $CB$ ; $A$ et $C$ sont articulés au mur, $C$ étant 0,9 m sous $A$. La charge $P = 300 \times 9{,}81 = 2\,943$ N est appliquée au nœud $B$.

1. Vérifier que la console est isostatique.
2. Par la méthode des nœuds en $B$, calculer les efforts $N_{AB}$ et $N_{CB}$. Dire quelle barre est tendue.
3. Tracer le polygone des forces au nœud $B$.
4. Calculer la section minimale du tirant en acier S235 avec $s = 3$.

**Solution**

1. **Isostatisme.** $n = 3$, $b = 2$, $r = 4$ (deux pivots) : $b + r = 6 = 2n$.
2. **Efforts.** $BC = 1{,}5$ m, donc $\sin\alpha = 0{,}6$ et $\cos\alpha = 0{,}8$. On trouve $N_{CB} = -4\,905$ N (bielle comprimée) et $N_{AB} = +3\,924$ N (tirant tendu).
3. **Polygone.** Un triangle de côtés 2 943, 3 924 et 4 905 N : des proportions 3, 4, 5.
4. **Section.** $S_{\min} = 3\,924 / 78{,}33 \approx 50{,}1$ mm².

::: demonstration

**Données.** $AB = 1{,}2$ m horizontal ; $AC = 0{,}9$ m vertical ; $P = 2\,943$ N vers le bas en $B$ ; S235, $R_e = 235$ MPa, $s = 3$.

**On cherche.** $N_{AB}$, $N_{CB}$, puis la section minimale du tirant.

**Raisonnement.** Démonstration directe : équilibre du nœud $B$ en projection sur $\vec{x}$ et $\vec{y}$, puis condition de résistance.

**Étape 1, la géométrie.** Le triangle $ABC$ est rectangle en $A$. D'après le théorème de Pythagore :

$$BC = \sqrt{AB^2 + AC^2} = \sqrt{1{,}2^2 + 0{,}9^2} = 1{,}5 \text{ m}$$

L'angle $\alpha$ de la bielle avec l'horizontale a pour sinus $0{,}9/1{,}5 = 0{,}6$ et pour cosinus $1{,}2/1{,}5 = 0{,}8$.

**Étape 2, l'équilibre du nœud $B$.** Vu de $B$, $\vec{u}_{BA} = -\vec{x}$ et $\vec{u}_{BC} = -\cos\alpha\,\vec{x} - \sin\alpha\,\vec{y}$ ; les deux efforts sont supposés de traction.

:::: calcul Efforts dans la console
- [3] Somme des forces sur le nœud $B$ :

  $$N_{AB}\,(-\vec{x}) + N_{CB}\,(-\cos\alpha\,\vec{x} - \sin\alpha\,\vec{y}) - P\,\vec{y} = \vec{0}$$

- [4] Projection sur $\vec{y}$ : le tirant est horizontal, il n'y figure pas.

  $$-N_{CB}\sin\alpha - P = 0$$

- [4] On ajoute $P$ aux deux membres, puis on divise par $-\sin\alpha$, qui est non nul :

  $$N_{CB} = -\frac{P}{\sin\alpha} = -\frac{2\,943}{0{,}6} = -4\,905 \text{ N}$$

- [3] Projection sur $\vec{x}$ :

  $$-N_{AB} - N_{CB}\cos\alpha = 0$$

- [4] On ajoute $N_{AB}$ aux deux membres, puis on remplace $N_{CB}$ et $\cos\alpha$.
- [1] Résultat :

  $$N_{AB} = -N_{CB}\cos\alpha = 4\,905 \times 0{,}8 = 3\,924 \text{ N}$$

::::

**Étape 3, la nature des barres.** $N_{AB} > 0$ : le tirant est tendu. $N_{CB} < 0$ : la bielle est comprimée.

**Étape 4, la section du tirant.** La résistance pratique vaut $R_{pe} = 235/3 \approx 78{,}33$ MPa. On isole $S$ dans $N/S \leq R_{pe}$ :

$$S_{\min} = \frac{N_{AB}}{R_{pe}} = \frac{3\,924}{78{,}33} \approx 50{,}1 \text{ mm}^2$$

**Conclusion.** $N_{AB} = +3\,924$ N (tendu), $N_{CB} = -4\,905$ N (comprimée) ; le tirant demande au moins 50,1 mm² de section.

:::

```python run
import math

G = 9.81              # m/s²
P = 300 * G           # N, load at node B
AB, AC = 1.2, 0.9     # m
YIELD, SAFETY = 235, 3
RPE = YIELD / SAFETY  # MPa

bc_length = math.hypot(AB, AC)
sin_a = AC / bc_length
cos_a = AB / bc_length
n_cb = -P / sin_a
n_ab = -n_cb * cos_a
print(f"BC = {bc_length:.2f} m")
print(f"N_CB = {n_cb:.0f} N (bielle comprimée)")
print(f"N_AB = {n_ab:.0f} N (tirant tendu)")
print(f"S min du tirant = {n_ab / RPE:.1f} mm²")
```

![Exercice 2, console murale : 1. le tirant AB horizontal de 1,2 m (tendu, +3 924 N) et la bielle CB (comprimée, −4 905 N), articulés au mur en A et en C, 0,9 m sous A ; P = 2 943 N en B ; 2. le polygone des forces au nœud B, un triangle 3-4-5 : 2 943 N, 3 924 N, 4 905 N](img/tre-ex1-console.svg)

**Sur le graphe.**

- **Panneau 1.** Le tirant bleu tire le nœud $B$ vers le mur, la bielle rouge le pousse vers le haut et vers l'extérieur.
- **Panneau 2.** $P$ (2 943 N), puis la poussée de la bielle (4 905 N), puis la traction du tirant (3 924 N) : le triangle se ferme.
- **Côtés.** $2\,943 : 3\,924 : 4\,905 = 3 : 4 : 5$, les proportions du triangle $ACB$.
- **Interprétation.** Le polygone des forces est semblable à la console : la bielle, la plus longue, porte le plus grand effort.

## Exercice 3 — La poutre treillis de la toiture (méthode de Ritter)

**Difficulté : 3/5**

La toiture de l'atelier repose sur des poutres treillis de 12 m, à membrures parallèles : 6 panneaux de 2 m, hauteur 1,5 m, montants à chaque nœud, diagonales tendues vers le milieu. Chaque nœud haut $T_1$ à $T_5$ reçoit 6 kN des pannes. Pivot en $B_0$, appui simple en $B_6$.

1. Vérifier l'isostatisme.
2. Calculer les réactions.
3. Par la méthode de Ritter, calculer les efforts dans les barres $T_2T_3$, $T_2B_3$ et $B_2B_3$ du 3e panneau.

**Solution**

1. **Isostatisme.** $n = 14$, $b = 6 + 6 + 7 + 6 = 25$, $r = 3$ : $b + r = 28 = 2n$.
2. **Réactions.** Par symétrie, chaque appui porte la moitié des $5 \times 6 = 30$ kN : 15 kN.
3. **Ritter.** $N_{B_2B_3} = +32$ kN (tendue), $N_{T_2T_3} = -36$ kN (comprimée), $N_{T_2B_3} = +5$ kN (tendue).

::: demonstration

**Données.** Panneaux $a = 2$ m, hauteur $h = 1{,}5$ m ; diagonale $T_2B_3$ de longueur 2,5 m ; charges de 6 kN en $T_1$ ($x = 2$ m) et $T_2$ ($x = 4$ m) ; réaction $R = 15$ kN en $B_0$.

**On cherche.** $N_{T_2T_3}$, $N_{T_2B_3}$ et $N_{B_2B_3}$.

**Raisonnement.** Démonstration directe : on coupe le 3e panneau, on isole la partie gauche, puis moment en $T_2$, moment en $B_3$ et somme des forces verticales.

**Étape 1, la partie gauche.** Elle reçoit $R$ vers le haut en $x = 0$, 6 kN en $x = 2$ m et en $x = 4$ m, et les trois efforts des barres coupées, dirigés vers la coupure (traction supposée). La diagonale va de $T_2$ vers $B_3$ : $\vec{u} = 0{,}8\,\vec{x} - 0{,}6\,\vec{y}$.

:::: calcul Coupure de Ritter dans le 3e panneau
- [3] Moment en $T_2$ ($x = 4$ m, en haut) : $T_2T_3$ et $T_2B_3$ passent par ce point.
- [4] $R$ est à 4 m à gauche, vers le haut : moment $-4R$ (sens horaire). La charge en $T_1$ est à 2 m à gauche, vers le bas : moment $+2 \times 6$. $N_{B_2B_3}$, vers $+\vec{x}$ à 1,5 m sous $T_2$ : moment $+1{,}5\,N_{B_2B_3}$.
- [2] Somme des moments en $T_2$, en kN·m :

  $$-4 \times 15 + 2 \times 6 + 1{,}5\,N_{B_2B_3} = 0$$

- [4] $-60 + 12 = -48$ ; on ajoute 48 aux deux membres, puis on divise par 1,5 :

  $$N_{B_2B_3} = \frac{48}{1{,}5} = 32 \text{ kN}$$

- [3] Moment en $B_3$ ($x = 6$ m, en bas) : $B_2B_3$ et $T_2B_3$ passent par ce point.
- [4] $R$ à 6 m : $-6 \times 15$ ; charges à 4 m et 2 m : $+4 \times 6$ et $+2 \times 6$ ; $N_{T_2T_3}$, vers $+\vec{x}$ à 1,5 m au-dessus : $-1{,}5\,N_{T_2T_3}$.

  $$-90 + 24 + 12 - 1{,}5\,N_{T_2T_3} = 0$$

- [4] $-90 + 36 = -54$ ; on ajoute 54 aux deux membres, puis on divise par $-1{,}5$ :

  $$N_{T_2T_3} = \frac{54}{-1{,}5} = -36 \text{ kN}$$

- [3] Somme des forces selon $\vec{y}$ : la composante verticale de la diagonale vaut $-0{,}6\,N_{T_2B_3}$.

  $$15 - 6 - 6 - 0{,}6\,N_{T_2B_3} = 0$$

- [4] On ajoute $0{,}6\,N_{T_2B_3}$, puis on divise par 0,6 : $N_{T_2B_3} = 3/0{,}6$.
- [1] Résultat :

  $$N_{B_2B_3} = +32 \text{ kN} \qquad N_{T_2T_3} = -36 \text{ kN} \qquad N_{T_2B_3} = +5 \text{ kN}$$

::::

**Étape 2, contrôle.** Somme des forces selon $\vec{x}$ : $N_{T_2T_3} + N_{B_2B_3} + 0{,}8\,N_{T_2B_3} = -36 + 32 + 4 = 0$ ✓.

**Conclusion.** La membrure basse $B_2B_3$ est tendue à 32 kN, la membrure haute $T_2T_3$ comprimée à 36 kN, la diagonale $T_2B_3$ tendue à 5 kN.

:::

```python run
import math

PANEL = 2.0          # m
HEIGHT = 1.5         # m
LOAD = 6.0           # kN at T1 ... T5
LOADED_NODES = 5
R = LOADED_NODES * LOAD / 2     # kN, symmetry
x_t1, x_t2, x_b3 = PANEL, 2 * PANEL, 3 * PANEL    # m, from B0

# moment about T2 (x = 4 m): bottom chord B2B3
n_bottom = (x_t2 * R - (x_t2 - x_t1) * LOAD) / HEIGHT
# moment about B3 (x = 6 m): top chord T2T3
n_top = (-x_b3 * R + (x_b3 - x_t1) * LOAD + (x_b3 - x_t2) * LOAD) / HEIGHT
# vertical forces: diagonal T2B3, sine = 1.5 / 2.5
sin_d = HEIGHT / math.hypot(PANEL, HEIGHT)
n_diag = (R - 2 * LOAD) / sin_d       # two loads, at T1 and T2
print(f"R = {R:.0f} kN")
print(f"N B2B3 = {n_bottom:+.0f} kN")
print(f"N T2T3 = {n_top:+.0f} kN")
print(f"N T2B3 = {n_diag:+.0f} kN")
```

![Exercice 3, poutre treillis de la toiture : 6 panneaux de 2 m (12 m), hauteur 1,5 m, 6 kN à chacun des nœuds hauts T1 à T5, pivot en B0 et appui simple en B6, réactions de 15 kN ; efforts en kN, bleu tendu, rouge comprimé ; la coupure de Ritter dans le 3e panneau coupe T2T3 (−36), T2B3 (+5) et B2B3 (+32)](img/tre-ex2-ferme.svg)

**Sur le graphe.**

- **Membrure haute rouge.** Comprimée, de −20 kN près des appuis à −36 kN au milieu.
- **Membrure basse bleue.** Tendue, jusqu'à +32 kN au milieu ; $B_0B_1$ et $B_5B_6$ sont nulles.
- **Diagonales bleues.** Tendues : +25, +15, +5 kN en allant vers le milieu, comme l'effort tranchant qui baisse.
- **Coupure violette.** Elle traverse $T_2T_3$, $T_2B_3$ et $B_2B_3$ : les trois valeurs calculées.
- **Interprétation.** Les membrures portent le moment fléchissant, maximal au milieu ; les diagonales portent l'effort tranchant, maximal près des appuis.

## Exercice 4 — La passerelle en treillis Warren

**Difficulté : 3/5**

**Énoncé.** Une passerelle d'atelier est portée par deux poutres treillis de type Warren, sans montants.

Chaque poutre a 4 panneaux de 2 m (8 m en tout) et 1,5 m de haut : nœuds bas $B_0$ à $B_4$ en $x = 0, 2, 4, 6, 8$ m ; nœuds hauts $T_0$ à $T_3$ en $x = 1, 3, 5, 7$ m ; les diagonales vont en zigzag $B_0T_0B_1T_1B_2\ldots B_4$.

Pivot en $B_0$, appui simple en $B_4$. Le plancher apporte 8 kN à chacun des nœuds $B_1$, $B_2$ et $B_3$.

1. Vérifier l'isostatisme et calculer les réactions.
2. Par une coupure de Ritter verticale en $x = 3{,}5$ m, calculer $N_{B_1B_2}$, $N_{T_1T_2}$ et $N_{T_1B_2}$.
3. Calculer l'effort dans la première diagonale $B_0T_0$. Quelles barres sont les plus chargées ?

**Solution**

1. **Isostatisme.** $n = 9$, $b = 4 + 3 + 8 = 15$, $r = 3$ : $b + r = 18 = 2n$. Réactions : 12 kN en $B_0$ et en $B_4$.
2. **Ritter.** Moment en $T_1$ : $N_{B_1B_2} = 28/1{,}5 \approx 18{,}67$ kN (tendue). Moment en $B_2$ : $N_{T_1T_2} = -32/1{,}5 \approx -21{,}33$ kN (comprimée). Forces verticales : $N_{T_1B_2} \approx 4{,}81$ kN (tendue).
3. **Diagonale d'about.** Au nœud $B_0$ : $N_{B_0T_0} = -12/\sin\beta \approx -14{,}42$ kN, avec $\sin\beta \approx 0{,}832$. Les membrures du milieu sont les plus chargées : $-21{,}33$ kN en haut, $18{,}67$ kN en bas ; les diagonales d'about viennent ensuite.

::: demonstration

**Données.** Panneaux de 2 m ; hauteur $h = 1{,}5$ m ; 8 kN en $B_1$, $B_2$, $B_3$ ; diagonale de pente $\tan\beta = 1{,}5/1$, donc $\sin\beta = 1{,}5/\sqrt{3{,}25} \approx 0{,}832$.

**On cherche.** Les réactions, $N_{B_1B_2}$, $N_{T_1T_2}$, $N_{T_1B_2}$ et $N_{B_0T_0}$.

**Raisonnement.** Démonstration directe : on écrit l'équilibre de la poutre, puis celui de la partie gauche d'une coupure qui coupe trois barres ; chaque moment est pris au point où concourent les deux autres barres.

:::: calcul Passerelle Warren par la méthode de Ritter
- [3] Isostatisme, puis réactions par symétrie :

  $$b + r = 15 + 3 = 18 = 2 \times 9 \qquad Y_{B_0} = Y_{B_4} = \frac{3 \times 8}{2} = 12 \text{ kN}$$

- [4] La coupure en $x = 3{,}5$ m coupe $T_1T_2$, $T_1B_2$ et $B_1B_2$ ; on garde la partie gauche, qui porte 12 kN en $B_0$ et 8 kN en $B_1$.
- [3] Moments en $T_1$ ($x = 3$ m, $y = 1{,}5$ m), où concourent $T_1T_2$ et $T_1B_2$ ; la membrure basse tendue tire vers la droite, à 1,5 m sous $T_1$ :

  $$N_{B_1B_2} \times 1{,}5 = 12 \times 3 - 8 \times 1 = 28 \qquad N_{B_1B_2} \approx 18{,}67 \text{ kN}$$

- [4] Moments en $B_2$ ($x = 4$ m) : $12 \times 4 - 8 \times 2 = 32 = -N_{T_1T_2} \times 1{,}5$, donc $N_{T_1T_2} \approx -21{,}33$ kN.
- [4] Forces verticales : la diagonale $T_1B_2$ tendue tire la partie gauche vers le bas de $0{,}832\,N$ : $12 - 8 - 0{,}832\,N_{T_1B_2} = 0$, d'où $N_{T_1B_2} \approx 4{,}81$ kN.
- [4] Nœud $B_0$, projection verticale : $12 + N_{B_0T_0} \times 0{,}832 = 0$, d'où $N_{B_0T_0} \approx -14{,}42$ kN.
- [1] Résultat :

  $$N_{B_1B_2} \approx 18{,}67 \text{ kN} \qquad N_{T_1T_2} \approx -21{,}33 \text{ kN} \qquad N_{T_1B_2} \approx 4{,}81 \text{ kN} \qquad N_{B_0T_0} \approx -14{,}42 \text{ kN}$$

::::

**Conclusion.** Réactions de 12 kN ; au milieu, la membrure haute est comprimée à 21,33 kN et la membrure basse tendue à 18,67 kN, comme dans une poutre fléchie. Les diagonales portent l'effort tranchant : 14,42 kN aux abouts, 4,81 kN au milieu.

:::

```python run
import math

PANEL = 2.0       # m
HEIGHT = 1.5      # m
NODE_LOAD = 8.0   # kN en B1, B2, B3
LOADED_NODES = 3
T1_X = 1.5 * PANEL   # m, abscisse du nœud T1
B1_X = PANEL         # m
B2_X = 2 * PANEL     # m


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


support = LOADED_NODES * NODE_LOAD / 2
sine = HEIGHT / math.hypot(PANEL / 2, HEIGHT)
bottom = (support * T1_X - NODE_LOAD * (T1_X - B1_X)) / HEIGHT
top = -(support * B2_X - NODE_LOAD * (B2_X - B1_X)) / HEIGHT
diagonal = (support - NODE_LOAD) / sine
end_diagonal = -support / sine
print(f"réactions : {fr(support)} kN ; sin β = {fr(sine, 3)}")
print(f"N_B1B2 = {fr(bottom, 2)} kN, N_T1T2 = {fr(top, 2)} kN, N_T1B2 = {fr(diagonal, 2)} kN")
print(f"N_B0T0 = {fr(end_diagonal, 2)} kN")
```

![Exercice 4 : passerelle Warren à l'échelle, 4 panneaux de 2 m, hauteur 1,5 m, 8 kN vers le bas en B1, B2 et B3, réactions 12 kN ; efforts en kN, barres tendues en bleu, comprimées en rouge : membrure basse +8 ; +18,67 ; +18,67 ; +8 ; membrure haute −16 ; −21,33 ; −16 ; diagonales −14,42 ; +14,42 ; −4,81 ; +4,81 ; +4,81 ; −4,81 ; +14,42 ; −14,42 ; coupure de Ritter en x = 3,5 m en tirets](img/tre-warren.svg)

**Sur le schéma.**

- **Membrures.** La haute est comprimée, la basse tendue ; elles sont le plus chargées au milieu, là où le moment fléchissant est maximal.
- **Diagonales.** Elles alternent traction et compression ; elles sont le plus chargées aux abouts, là où l'effort tranchant est maximal.
- **Tirets.** La coupure de Ritter traverse trois barres seulement.
- **Interprétation.** Un treillis fonctionne comme une poutre : les membrures reprennent le moment, les diagonales l'effort tranchant.

## Exercice 5 — L'angle le plus léger pour une console

**Difficulté : 4/5**

**Énoncé.** Une console porte $P = 5$ kN au nœud $B$, à $L = 1$ m du mur. Le tirant $AB$ est horizontal ; la bielle $CB$ part du point $C$ du mur, sous $A$, et fait l'angle $\theta$ avec l'horizontale.

On choisit librement $\theta$, donc la hauteur $AC = L\tan\theta$. Chaque barre est en acier S235 ($R_{pe} \approx 78{,}3$ MPa) et reçoit juste la section nécessaire, $S = |N|/R_{pe}$ ; on suppose la bielle assez trapue pour ne pas flamber.

1. Exprimer $N_{AB}$ et $N_{CB}$ en fonction de $P$ et de $\theta$.
2. Montrer que le volume d'acier vaut $V = (P\,L/R_{pe})\,g(\theta)$ avec $g = 2/\tan\theta + \tan\theta$.
3. Pour quel angle la console est-elle la plus légère ? Quelle masse d'acier ($\rho = 7\,850$ kg/m³) ? Comparer avec $\theta = 30°$ et $45°$.

**Solution**

1. **Efforts.** Au nœud $B$ : $N_{CB} = -P/\sin\theta$ (bielle comprimée) et $N_{AB} = P/\tan\theta$ (tirant tendu).
2. **Volume.** $V = (|N_{AB}|\,L + |N_{CB}|\,L/\cos\theta)/R_{pe} = (P\,L/R_{pe})\,(1/\tan\theta + 1/(\sin\theta\cos\theta))$, et $1/(\sin\theta\cos\theta) = (1 + \tan^2\theta)/\tan\theta$ donne $g = 2/\tan\theta + \tan\theta$.
3. **Optimum.** $g$ est minimal pour $\tan\theta = \sqrt{2}$, soit $\theta \approx 54{,}7°$ et $g = 2\sqrt{2} \approx 2{,}83$ : $V \approx 180\,538$ mm³, soit 1,42 kg. À 45°, 1,50 kg (+6 %) ; à 30°, 2,03 kg (+43 %).

::: demonstration

**Données.** $P = 5\,000$ N ; $L = 1\,000$ mm ; $R_{pe} = 235/3 \approx 78{,}33$ MPa ; $\rho = 7{,}85 \times 10^{-6}$ kg/mm³.

**On cherche.** $N_{AB}(\theta)$, $N_{CB}(\theta)$, $V(\theta)$ et son minimum.

**Raisonnement.** Démonstration directe : l'équilibre du nœud $B$ donne les efforts ; on écrit le volume en fonction de $t = \tan\theta$, puis on étudie le signe de la dérivée.

:::: calcul Console de masse minimale
- [3] Nœud $B$, projections verticale puis horizontale ; la bielle fait l'angle $\theta$ :

  $$N_{CB}\sin\theta + P = 0 \qquad N_{AB} + N_{CB}\cos\theta = 0$$

- [4] Donc $N_{CB} = -P/\sin\theta$ et $N_{AB} = P\cos\theta/\sin\theta = P/\tan\theta$.
- [4] Longueurs : $L$ pour le tirant, $L/\cos\theta$ pour la bielle ; volume $V = (P\,L/R_{pe})\,(1/\tan\theta + 1/(\sin\theta\cos\theta))$.
- [4] Avec $t = \tan\theta$ : $\sin\theta\cos\theta = t/(1 + t^2)$, d'où $1/(\sin\theta\cos\theta) = 1/t + t$ et $g(t) = 2/t + t$.
- [3] Dérivée sur $t > 0$ :

  $$g'(t) = -\frac{2}{t^2} + 1 = \frac{t^2 - 2}{t^2}$$

- [4] $g'$ est négative pour $t < \sqrt{2}$ et positive après : $g$ est minimale en $t = \sqrt{2}$, $\theta \approx 54{,}74°$, avec $g = 2/\sqrt{2} + \sqrt{2} = 2\sqrt{2}$.
- [4] $V = 5\,000 \times 1\,000/78{,}33 \times 2{,}828 \approx 180\,538$ mm³, soit $1{,}42$ kg ; à 45°, $g = 3$ et 1,50 kg ; à 30°, $g \approx 4{,}04$ et 2,03 kg.
- [1] Résultat :

  $$\tan\theta = \sqrt{2} \qquad \theta \approx 54{,}7° \qquad m_{\min} \approx 1{,}42 \text{ kg}$$

::::

**Conclusion.** $N_{AB} = P/\tan\theta$ et $N_{CB} = -P/\sin\theta$ ; la console la plus légère a sa bielle à 54,7°, avec 1,42 kg d'acier. À 45°, on ne perd que 6 % ; à 30°, 43 %.

:::

```python run
import math

LOAD = 5000.0          # N
REACH = 1000.0         # mm, du mur au nœud B
ALLOWED = 235 / 3      # MPa
DENSITY = 7.85e-6      # kg/mm³
ANGLES_DEG = (30.0, 45.0)


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


def shape(t):
    return 2 / t + t


def mass(t):
    return LOAD * REACH / ALLOWED * shape(t) * DENSITY


best = math.sqrt(2)
volume = LOAD * REACH / ALLOWED * shape(best)
print(f"optimum : θ = {fr(math.degrees(math.atan(best)), 2)}°, g = {fr(shape(best), 3)}")
print(f"V = {fr(volume)} mm³, m = {fr(mass(best), 2)} kg")
for angle in ANGLES_DEG:
    t = math.tan(math.radians(angle))
    extra = 100 * (shape(t) / shape(best) - 1)
    print(f"θ = {fr(angle)}° : g = {fr(shape(t), 3)}, m = {fr(mass(t), 2)} kg (+{fr(extra)} %)")
```

![Exercice 5 : graphe exact de g(θ) = 2 / tan θ + tan θ, proportionnel à la masse d'acier de la console, pour θ de 20 à 80° ; minimum 2,83 en θ = 54,7° (tan θ = √2), soit 1,42 kg ; g = 3 à 45° (1,50 kg) et g = 4,04 à 30° (2,03 kg)](img/tre-console-optimum.svg)

**Sur le graphe.**

- **Courbe bleue.** Une bielle trop plate est très chargée ; une bielle trop raide est très longue : entre les deux, un minimum.
- **Point violet.** $\theta \approx 54{,}7°$, $g = 2\sqrt{2}$ : 1,42 kg.
- **Interprétation.** Le fond de la courbe est plat : entre 45° et 62°, la masse change de 6 % au plus, on choisit l'angle qui arrange le montage.

## Exercice 6 — Dimensionner le bras en treillis

**Difficulté : 4/5**

On reprend le bras de l'exemple travaillé : 2 m de long, 0,5 m de haut, 4 panneaux, palan de 500 kg au nœud $B_4$ ($F = 4\,905$ N). Toutes les barres sont dans le même tube carré, pour simplifier la fabrication, en acier S235 ; appareil de levage, $s = 3$.

Le catalogue des tubes finis à chaud EN 10210-2 donne pour le plus petit tube carré de 40 mm, le **40 × 40 × 2,6** : $S = 3{,}82$ cm², $I = 8{,}80$ cm⁴, masse 3,00 kg/m (valeurs relevées dans les tables de profils creux EN 10210-2 d'AmesWeb et de BeamDimensions).

![Exercice 6, la potence d'atelier avec un bras en treillis : 1. poteau de 3 m, bras de 2 m de long et 0,5 m de haut en 4 panneaux, articulé sur le poteau en H0 et B0, palan de 500 kg au nœud B4, F = 4 905 N ; 2. section du tube carré EN 10210 40 × 40 × 2,6 : S = 382 mm², I = 8,80 cm⁴, i = 15,2 mm, 3,00 kg/m](img/tre-ex3-montage.svg)

1. Donner la barre la plus tendue et la barre la plus comprimée, avec leur effort.
2. Calculer la section minimale demandée par chacune.
3. Vérifier le tube 40 × 40 × 2,6 en traction, puis en compression.
4. Vérifier la membrure $B_0B_1$ au flambement : élancement, domaine d'Euler, charge critique.
5. Comparer la masse du bras en treillis à celle de l'IPE 180 du fil 2 (18,8 kg/m).

**Solution**

1. **Barres extrêmes.** $H_0H_1$ est la plus tendue, $+14\,715$ N ; $B_0B_1$ la plus comprimée, $-19\,620$ N.
2. **Sections.** 188 mm² en traction, 250,5 mm² en compression.
3. **Contraintes.** 38,5 MPa et 51,4 MPa, sous $R_{pe} \approx 78{,}3$ MPa.
4. **Flambement.** $\lambda \approx 32{,}9 < 93{,}9$ : barre courte ; $P_{cr} \approx 729{,}6$ kN, 37 fois l'effort.
5. **Masse.** 8,83 m de tube, 26,5 kg, contre 37,6 kg pour l'IPE 180 : environ 30 % de moins.

::: demonstration

**Données.** $N_{H_0H_1} = 14\,715$ N ; $N_{B_0B_1} = -19\,620$ N ; longueur des barres $\ell = 500$ mm (membrures, montants), $500\sqrt{2}$ mm (diagonales) ; tube : $S = 382$ mm², $I = 88\,000$ mm⁴, 3,00 kg/m ; $E = 210\,000$ MPa, $R_e = 235$ MPa, $s = 3$.

**On cherche.** Les sections minimales, les contraintes, l'élancement et la charge critique de $B_0B_1$, la masse du bras.

**Raisonnement.** Démonstration directe : condition de résistance pour chaque barre, puis élancement et formule d'Euler pour la barre comprimée.

**Étape 1, les sections minimales.** La résistance pratique vaut $R_{pe} = 235/3 \approx 78{,}33$ MPa.

:::: calcul Sections minimales et contraintes
- [3] On isole $S$ dans $|N|/S \leq R_{pe}$, en multipliant par $S > 0$ et en divisant par $R_{pe} > 0$ : $S \geq |N|/R_{pe}$.
- [4] Barre tendue $H_0H_1$ :

  $$S_{\min} = \frac{14\,715}{78{,}33} \approx 187{,}9 \text{ mm}^2$$

- [4] Barre comprimée $B_0B_1$ :

  $$S_{\min} = \frac{19\,620}{78{,}33} \approx 250{,}5 \text{ mm}^2$$

- [3] Le tube a $S = 382$ mm², plus que les deux : on calcule les contraintes réelles.

  $$\sigma_{H_0H_1} = \frac{14\,715}{382} \approx 38{,}5 \text{ MPa}$$

- [1] Résultat, pour la barre comprimée :

  $$|\sigma_{B_0B_1}| = \frac{19\,620}{382} \approx 51{,}4 \text{ MPa} \leq 78{,}3 \text{ MPa}$$

::::

**Étape 2, l'élancement de $B_0B_1$.** La barre est articulée à ses deux bouts, donc $L_f = \ell = 500$ mm. Le tube est carré : $I$ est le même dans toutes les directions.

:::: calcul Élancement et charge critique
- [3] Rayon de giration :

  $$i = \sqrt{\frac{I}{S}} = \sqrt{\frac{88\,000}{382}} \approx 15{,}18 \text{ mm}$$

- [3] Élancement :

  $$\lambda = \frac{L_f}{i} = \frac{500}{15{,}18} \approx 32{,}9$$

- [4] Élancement limite de l'acier S235 :

  $$\lambda_{\lim} = \pi\sqrt{\frac{E}{R_e}} = \pi\sqrt{\frac{210\,000}{235}} \approx 93{,}9$$

- [4] $\lambda < \lambda_{\lim}$ : la barre est courte, Euler surestime sa tenue ; on calcule quand même $P_{cr}$ pour mesurer la marge.

  $$P_{cr} = \frac{\pi^2 E I}{L_f^2} = \frac{\pi^2 \times 210\,000 \times 88\,000}{500^2} \approx 729\,600 \text{ N}$$

- [1] Résultat :

  $$\frac{P_{cr}}{|N|} = \frac{729\,600}{19\,620} \approx 37{,}2 \geq s = 3$$

::::

Le domaine d'Euler commencerait à $\ell = \lambda_{\lim}\,i \approx 93{,}9 \times 15{,}18 \approx 1\,425$ mm : avec des panneaux de 0,5 m, on en est loin. À l'inverse, la jambe de force de 2,5 m de l'exercice 3 du cours de [flambement](flambement.md) a $\lambda \approx 179{,}8$ : là, c'est le flambement qui choisit le tube. Ce même cours présente, en approfondissement, l'Eurocode 3, qui traite aussi les barres courtes.

**Étape 3, la masse.** Longueur totale : 8 membrures et 4 montants de 0,5 m, 4 diagonales de $0{,}5\sqrt{2} \approx 0{,}707$ m.

$$\ell_{\text{tot}} = 12 \times 0{,}5 + 4 \times 0{,}707 \approx 8{,}83 \text{ m}$$

On multiplie par la masse linéique :

$$m = 8{,}83 \times 3{,}00 \approx 26{,}5 \text{ kg}$$

L'IPE 180 de 2 m pèse $2 \times 18{,}8 = 37{,}6$ kg.

**Conclusion.** Le tube 40 × 40 × 2,6 convient pour toutes les barres : 38,5 MPa en traction, 51,4 MPa en compression, sous 78,3 MPa ; $B_0B_1$ a un élancement de 32,9, loin du flambement d'Euler ($P_{cr}/|N| \approx 37$). Le bras pèse 26,5 kg, environ 30 % de moins que l'IPE 180, goussets non comptés.

:::

```python run
import math

F = 500 * 9.81            # N
E, RE, S_SAFETY = 210000, 235, 3
RPE = RE / S_SAFETY       # MPa
AREA, INERTIA = 382, 88000    # mm², mm⁴ (tube 40 x 40 x 2,6)
MASS = 3.00               # kg/m
PANEL = 500               # mm
PANEL_COUNT = 4
IPE_MASS = 18.8           # kg/m, IPE 180
ARM_LENGTH = 2.0          # m

# from the worked example: chord forces next to the column
n_top = (PANEL_COUNT - 1) * F
n_bottom = -PANEL_COUNT * F
print(f"S min traction = {n_top / RPE:.1f} mm²")
print(f"S min compression = {abs(n_bottom) / RPE:.1f} mm²")
print(f"sigma H0H1 = {n_top / AREA:.1f} MPa")
print(f"sigma B0B1 = {n_bottom / AREA:.1f} MPa")
radius = math.sqrt(INERTIA / AREA)
slenderness = PANEL / radius
slenderness_limit = math.pi * math.sqrt(E / RE)
p_cr = math.pi**2 * E * INERTIA / PANEL**2
print(f"i = {radius:.2f} mm, lambda = {slenderness:.1f}")
print(f"lambda lim = {slenderness_limit:.1f}")
print(f"P cr = {p_cr / 1000:.1f} kN, marge = {p_cr / abs(n_bottom):.1f}")
panel_m = PANEL / 1000
straight_bars = 3 * PANEL_COUNT    # 8 chords and 4 posts
length = straight_bars * panel_m + PANEL_COUNT * panel_m * math.sqrt(2)
print(f"longueur = {length:.2f} m, masse = {length * MASS:.1f} kg")
print(f"IPE 180 : {ARM_LENGTH * IPE_MASS:.1f} kg")
```

![Exercice 6, flambement des barres comprimées : contrainte critique d'Euler σcr = π² E / λ² en fonction de l'élancement λ ; limite d'Euler λlim = 93,9 où σcr = Re = 235 MPa ; résistance pratique 78,3 MPa ; les barres comprimées du bras ont λ = 32,9 : membrure B0B1 à 51,4 MPa, montant à 12,8 MPa, loin sous la courbe (σcr ≈ 1 910 MPa)](img/tre-ex3-flambement.svg)

**Sur le graphe.**

- **Courbe bleue.** La contrainte critique d'Euler $\sigma_{cr} = \pi^2 E/\lambda^2$ ; elle croise $R_e = 235$ MPa en $\lambda_{\lim} = 93{,}9$.
- **Droite rouge.** $R_{pe} = 78{,}3$ MPa, la limite de la condition de résistance.
- **Point rouge.** La membrure $B_0B_1$ : $\lambda = 32{,}9$, $|\sigma| = 51{,}4$ MPa ; à cet élancement, $\sigma_{cr} = \pi^2 \times 210\,000/32{,}94^2 \approx 1\,910$ MPa, hors du graphe.
- **Point orange.** Un montant : même tube, même longueur, $|\sigma| = 4\,905/382 \approx 12{,}8$ MPa.
- **Interprétation.** Les barres comprimées sont à gauche de $\lambda_{\lim}$ : la résistance décide, pas le flambement.

**Décision : un bras en treillis de tubes carrés 40 × 40 × 2,6 en S235 ; la membrure basse, la plus chargée, travaille à 51,4 MPa sans risque de flambement, et le bras pèse 26,5 kg au lieu de 37,6 kg.**

## Exercice 7 — La potence murale du quai de chargement (exercice pivot : dimensionner une console puis calculer le déplacement de son nœud)

**Difficulté : 5/5**

**Énoncé.** Sur le quai de chargement, une potence murale porte un palan : $P = 10$ kN au nœud $B$. Le tirant $AB$ est horizontal, de 1,5 m ; la bielle $CB$ part du point $C$ du mur, 1 m sous $A$. Les deux barres sont en acier S235 ($E = 210\,000$ MPa, $R_{pe} \approx 78{,}3$ MPa avec $s = 3$).

Le tirant est un rond plein ; on hésite entre 14 et 16 mm de diamètre. La bielle est un tube de 40 × 3 mm. Le palan exige que le nœud $B$ ne descende pas de plus de $L/300 = 5$ mm.

1. Calculer $N_{AB}$ et $N_{CB}$.
2. Choisir le diamètre du tirant ; vérifier la bielle en résistance.
3. Calculer l'allongement de chaque barre, puis le déplacement $(u\,;\,v)$ du nœud $B$. La condition de flèche est-elle respectée ?

![Exercice 7 : potence murale du quai, à l'échelle : tirant AB horizontal de 1,5 m, rond plein, articulé au mur en A ; bielle CB, tube 40 × 3, articulée en C, 1 m sous A ; palan P = 10 kN en B ; vecteurs unitaires e_AB = (1 ; 0) et e_CB = (0,832 ; 0,555) ; déplacement de B très agrandi : u vers la droite, v vers le bas](img/tre-potence-quai.svg)

**Rappel.** [Traction et compression](../fil-1-bases/traction-compression.md) : une barre de longueur $L$, de section $S$ et de module $E$, soumise à l'effort normal $N$, s'allonge de $\Delta L = N\,L/(E\,S)$ ; elle raccourcit si $N < 0$.

**Rappel.** [Produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) : la projection d'un vecteur $\vec{\delta}$ sur une direction de vecteur unitaire $\vec{e}$ vaut $\vec{\delta} \cdot \vec{e}$. Pour une petite déformation, l'allongement d'une barre est la projection, sur sa direction, du déplacement de son bout libre.

**Solution**

1. **Efforts.** $CB \approx 1{,}803$ m, $\sin\alpha \approx 0{,}555$, $\cos\alpha \approx 0{,}832$ : $N_{CB} = -P/\sin\alpha \approx -18{,}03$ kN, $N_{AB} = 15$ kN.
2. **Sections.** Tirant de 14 mm : 97,4 MPa, refusé ; de 16 mm : 74,6 MPa $\leq 78{,}3$ MPa. Bielle : $S \approx 348{,}7$ mm², $|\sigma| \approx 51{,}7$ MPa.
3. **Déplacement.** $\Delta L_{AB} \approx 0{,}533$ mm, $\Delta L_{CB} \approx -0{,}444$ mm ; $u = 0{,}533$ mm, $v \approx -1{,}60$ mm : le nœud descend de 1,60 mm, sous les 5 mm admis.

**Décision : on retient le tirant rond de 16 mm et la bielle en tube 40 × 3 ; le tirant travaille à 74,6 MPa et le nœud B ne descend que de 1,60 mm ; la bielle comprimée devra encore être vérifiée au flambement.**

::: demonstration

**Données.** $P = 10\,000$ N ; $L_{AB} = 1\,500$ mm ; $AC = 1\,000$ mm ; $E = 210\,000$ MPa ; $R_{pe} \approx 78{,}33$ MPa ; tirant $\varnothing$ 14 ou 16 mm ; bielle tube 40 × 3.

**On cherche.** $N_{AB}$, $N_{CB}$, le diamètre du tirant, puis $u$ et $v$ en $B$.

**Raisonnement.** Démonstration directe : l'équilibre du nœud $B$ donne les efforts ; la condition $N/S \leq R_{pe}$ choisit le tirant ; la loi de Hooke donne les allongements ; deux projections du déplacement $\vec{\delta} = (u\,;\,v)$ sur les directions des barres donnent un système de deux équations.

:::: calcul Efforts et déplacement du nœud de la potence
- [3] Géométrie et équilibre du nœud $B$, avec $\alpha$ l'angle de la bielle :

  $$CB = \sqrt{1\,500^2 + 1\,000^2} \approx 1\,802{,}8 \text{ mm} \qquad N_{CB} = -\frac{P}{\sin\alpha} = -\frac{10\,000}{0{,}554\,7} \approx -18\,028 \text{ N}$$

- [4] Projection horizontale : $N_{AB} = -N_{CB}\cos\alpha \approx 18\,028 \times 0{,}832\,1 \approx 15\,000$ N.
- [4] Tirant : $\pi \times 14^2/4 \approx 153{,}9$ mm² donne 97,4 MPa ; $\pi \times 16^2/4 \approx 201{,}1$ mm² donne 74,6 MPa. Bielle : $\pi\,(40^2 - 34^2)/4 \approx 348{,}7$ mm², 51,7 MPa.
- [3] Allongements par la loi de Hooke :

  $$\Delta L_{AB} = \frac{15\,000 \times 1\,500}{210\,000 \times 201{,}1} \approx 0{,}533 \text{ mm} \qquad \Delta L_{CB} = \frac{-18\,028 \times 1\,802{,}8}{210\,000 \times 348{,}7} \approx -0{,}444 \text{ mm}$$

- [3] Projections du déplacement de $B$ sur $\vec{e}_{AB} = (1\,;\,0)$ et $\vec{e}_{CB} = (0{,}832\,;\,0{,}555)$ :

  $$u = \Delta L_{AB} \qquad 0{,}832\,u + 0{,}555\,v = \Delta L_{CB}$$

- [4] Donc $u \approx 0{,}533$ mm et $v = (-0{,}444 - 0{,}832 \times 0{,}533)/0{,}555 \approx -1{,}60$ mm.
- [1] Résultat :

  $$\varnothing_{\text{tirant}} = 16 \text{ mm} \qquad u \approx 0{,}533 \text{ mm} \qquad v \approx -1{,}60 \text{ mm}$$

::::

**Conclusion.** $N_{AB} = 15$ kN (tendu) et $N_{CB} \approx -18{,}03$ kN (comprimée). Le tirant de 16 mm travaille à 74,6 MPa ; celui de 14 mm dépasserait $R_{pe}$.

Le nœud $B$ s'éloigne du mur de 0,533 mm et descend de 1,60 mm, bien sous les 5 mm admis.

:::

```python run
import math

LOAD = 10_000.0          # N
TIE_LENGTH = 1500.0      # mm
DROP = 1000.0            # mm, de A à C
YOUNG = 210_000.0        # MPa
ALLOWED = 235 / 3        # MPa
TIE_DIAMETERS = (14.0, 16.0)       # mm
TUBE_OUT, TUBE_IN = 40.0, 34.0     # mm
DEFLECTION_RATIO = 300          # flèche admise : L/300
DEFLECTION_LIMIT = TIE_LENGTH / DEFLECTION_RATIO


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


strut_length = math.hypot(TIE_LENGTH, DROP)
cos_a, sin_a = TIE_LENGTH / strut_length, DROP / strut_length
strut = -LOAD / sin_a
tie = -strut * cos_a
print(f"N_AB = {fr(tie)} N, N_CB = {fr(strut)} N")
chosen = None
for d in TIE_DIAMETERS:
    stress = tie / (math.pi * d ** 2 / 4)
    print(f"tirant de {fr(d)} mm : {fr(stress, 1)} MPa")
    if chosen is None and stress <= ALLOWED:
        chosen = d
tie_area = math.pi * chosen ** 2 / 4
strut_area = math.pi * (TUBE_OUT ** 2 - TUBE_IN ** 2) / 4
print(f"bielle : {fr(abs(strut) / strut_area, 1)} MPa")
stretch_tie = tie * TIE_LENGTH / (YOUNG * tie_area)
stretch_strut = strut * strut_length / (YOUNG * strut_area)
u = stretch_tie
v = (stretch_strut - cos_a * u) / sin_a
print(f"ΔL_AB = {fr(stretch_tie, 3)} mm, ΔL_CB = {fr(stretch_strut, 3)} mm")
print(f"u = {fr(u, 3)} mm, v = {fr(v, 2)} mm (limite {fr(DEFLECTION_LIMIT)} mm)")
```

![Exercice 7 : graphe exact du déplacement vertical v du nœud B en fonction du diamètre du tirant, de 12 à 24 mm, bielle 40 × 3 fixée : v passe de −2,22 mm (12 mm) à −1,60 mm (16 mm) puis −1,16 mm (24 mm) ; limite −5 mm en tirets ; zone où le tirant dépasse R_pe (diamètre sous 15,6 mm) grisée](img/tre-potence-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Un tirant plus gros s'allonge moins, et le nœud descend moins.
- **Zone grise.** Sous 15,6 mm, le tirant dépasse $R_{pe}$ : c'est la résistance, et non la flèche, qui impose 16 mm.
- **Interprétation.** Avec deux barres, la flèche se lit sans formule nouvelle : la loi de Hooke donne les allongements, deux projections donnent le déplacement.

# Ce qu'il faut retenir

- Hypothèses : nœuds articulés, charges aux nœuds, poids propre négligé ; chaque barre ne porte que l'effort normal.
  - $\boldsymbol{N > 0 \text{ barre tendue}, \ N < 0 \text{ barre comprimée}}$
- Le treillis est isostatique quand le comptage tombe juste et que chaque panneau est triangulé :
  - $\boldsymbol{b + r = 2n}$
- Méthode des nœuds : deux équations par nœud, on commence par un nœud à deux inconnues.
  - $\boldsymbol{\sum_j N_{kj}\,\vec{u}_{kj} + \vec{F}_k = \vec{0}}$
- Méthode de Ritter : on coupe trois barres, on prend les moments au point où deux d'entre elles se coupent.
  - $\boldsymbol{\sum M_P = 0}$
- Pour une console en treillis, les membrures portent le moment, les diagonales l'effort tranchant :
  - $\boldsymbol{N_{\text{haut}} = F\,(L - x_i - a)/h}$
  - $\boldsymbol{N_{\text{diag}} = F / \sin\theta}$
- Barre tendue ou comprimée courte : condition de résistance.
  - $\boldsymbol{|N|/S \leq R_{pe}}$
- Barre comprimée élancée : flambement d'Euler ; pour une barre bi-articulée, la longueur de flambement est la longueur de la barre.
  - $\boldsymbol{L_f = \ell}$
  - $\boldsymbol{P_{cr} = \pi^2 E I / L_f^2}$
  - $\boldsymbol{\lambda = L_f / i \geq \lambda_{\lim} = \pi\sqrt{E/R_e}}$
- Image mentale : le bras en treillis, membrure haute bleue tirée, membrure basse rouge poussée, diagonales tendues.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si la statique suffit | $b + r = 2n$ et panneaux triangulés | Les formules, exemple travaillé |
| Trouver tous les efforts | méthode des nœuds, en partant d'un nœud à deux inconnues | Exemple travaillé |
| Trouver l'effort dans une barre du milieu | coupure de Ritter, moment au point de concours de deux barres coupées | Exercice 3 |
| Contrôler un nœud graphiquement | polygone des forces fermé | Exercice 2 |
| Repérer une barre à effort nul | nœud non chargé à deux barres non alignées | Exemple travaillé, étape 2 |
| Vérifier une barre tendue | $N/S \leq R_{pe}$ | Exercices 6 et 7 |
| Vérifier une barre comprimée | $\lvert N \rvert/S \leq R_{pe}$, $\lambda = L_f/i$, $P_{cr} = \pi^2 EI/L_f^2$ | Exercice 6 |
| Résoudre une ferme à trois barres | équilibre des nœuds, $\sum \vec{F} = \vec{0}$ | Exercice 1 |
| Traiter une poutre Warren | méthode des nœuds puis coupure de Ritter | Exercice 4 |
| Choisir l'angle le plus léger d'une console | masse $\propto 2/\tan\theta + \tan\theta$, minimale pour $\tan\theta = \sqrt{2}$ | Exercice 5 |
| Calculer le déplacement d'un nœud | $\Delta L = NL/(ES)$, projeté sur la direction de chaque barre | Exercice 7 |

# Ressources et liens

- [YouTube — treillis méthode des nœuds RDM](https://www.youtube.com/results?search_query=treillis+m%C3%A9thode+des+n%C5%93uds+RDM)
- [YouTube — méthode de Ritter treillis coupure](https://www.youtube.com/results?search_query=m%C3%A9thode+de+Ritter+treillis+coupure)
- [YouTube — treillis isostatique barres tendues comprimées](https://www.youtube.com/results?search_query=treillis+isostatique+barres+tendues+comprim%C3%A9es)
- [Tables de profils creux EN 10210-2 (AmesWeb)](https://amesweb.info/Profiles/Square-Hollow-Section-Dimensions-Table.aspx)
- [Fiche du tube carré 40 × 40 × 2,6 EN 10210-2 (BeamDimensions)](https://beamdimensions.com/database/European/Steel/EN_10210-2_SHS/SHS40x40x2.6)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
