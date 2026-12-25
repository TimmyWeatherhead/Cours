---
id: Timmy-RDM-STB-TPLA-001
titre: Treillis plans : calculer les efforts dans les barres
niveau: avance
classe: BAC+2
tags: [but-gmp, R3.02, treillis, méthode des nœuds, méthode de Ritter, isostatisme, barre tendue, barre comprimée, potence]
metiers: [Conception mécanique et calcul]
ordre: 2
resume: Un treillis est un assemblage de barres articulées et chargées à leurs nœuds. Chaque barre est alors seulement tendue ou comprimée. Ce cours apprend à vérifier que la statique suffit, à trouver les efforts nœud par nœud ou par une coupure, puis à choisir les barres. L'exemple est un bras de potence de 2 m, 30 % plus léger qu'une poutre pleine.
---

> **Fil rouge 4 (stabilité, hyperstatisme et énergie)** · **Vient de** : [statique du solide et hyperstatisme](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) (physique), [traction et compression](../fil-1-bases/traction-compression.md), [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) · outil mathématique : [trigonométrie dans le triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) (barres inclinées) · **Sert à** : [flambement](flambement.md) (barres comprimées), [poutres hyperstatiques](poutres-hyperstatiques.md), [énergie, Castigliano et Ménabréa](energie-castigliano-menabrea.md) (déplacement d'un nœud), [éléments finis de barre](../fil-6-elements-finis/elements-finis-barres.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures », point « Dimensionner à l'effort normal (traction/compression) » ; ressource R3.02, point « Dimensionner au flambement en approfondissement ». Le texte ne nomme pas les treillis ; ce cours en fait l'application de ces deux points

**À la fin de ce cours, vous saurez :**

- dire si la statique suffit pour calculer un treillis (exercices 1 à 4) ;
- trouver l'effort dans chaque barre par la méthode des nœuds (exercices 1 et 2) ;
- trouver l'effort dans une barre du milieu par une coupure (exercices 3 et 4) ;
- choisir une barre tendue, puis une barre comprimée, flambement compris (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des barres et des nœuds plutôt qu'une poutre pleine

Dans le cours sur les [contraintes de flexion](../fil-2-flexion/contraintes-flexion.md), le bras de la potence est une poutre en I (profilé européen IPE 180) de 2 m : 37,6 kg d'acier. Une grande partie de cette matière, près de la fibre neutre, travaille peu.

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

Alors chaque barre ne reçoit que deux forces, une à chaque bout. D'après le principe fondamental de la statique (PFS), deux forces qui s'équilibrent sont opposées et portées par la droite qui joint leurs points d'application : ici, l'axe de la barre.

Le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) de la barre se réduit donc à l'**effort normal** $N$, le même tout le long. La barre est tendue ($N > 0$) ou comprimée ($N < 0$), comme au cours de [traction et compression](../fil-1-bases/traction-compression.md).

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

La convention de signe est celle de tous ces cours de résistance des matériaux : $N > 0$ en traction.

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

S'il y a plus d'inconnues que d'équations, le treillis est hyperstatique, de degré $h = b + r - 2n$. S'il y en a moins, c'est un mécanisme. C'est le même comptage qu'en [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md), appliqué nœud par nœud.

::: demonstration Le comptage d'un treillis isostatique

**Données.** Un treillis plan de $n$ nœuds, $b$ barres et $r$ composantes d'actions des appuis.

**On cherche.** La condition pour que l'équilibre donne tous les efforts.

**Raisonnement.** Démonstration directe : on compte les équations, puis on construit le treillis triangle par triangle.

:::: calcul Comptage des inconnues et des équations
- [3] Chaque nœud donne deux équations, une par axe. Il y en a $2n$. Les inconnues sont les $b$ efforts et les $r$ composantes d'appui.
- [4] Un système qui a une solution unique, quelles que soient les charges, a autant d'équations que d'inconnues : $b + r = 2n$. Cette condition est nécessaire.
- [3] Réciproque pour un treillis triangulé. Le premier triangle a 3 nœuds et 3 barres. Chaque nouveau nœud s'attache par deux barres non alignées :

  $$b = 3 + 2\,(n - 3) = 2n - 3$$

- [4] Le nœud ajouté en dernier n'a que deux barres inconnues, non alignées : ses deux équations les donnent. On remonte ainsi nœud par nœud. Il faut $r = 3$, un pivot et un appui simple bien placés.
- [1] Résultat :

  $$b + r = (2n - 3) + 3 = 2n$$

::::

**Conclusion.** L'égalité est nécessaire. Elle suffit si le treillis est construit par triangles. Le bras de ce cours, tenu par deux pivots, se construit de la même façon à partir de ces deux points fixes : deux barres par nœud ajouté.

**Source.** [Djibrilla Noma, *Dimensionnement des structures*, institut universitaire de technologie (IUT) Lyon 1, « Treillis : degré d'hyperstatisme », p. 99 et 100](https://moodle.univ-lyon1.fr/pluginfile.php/2643754/mod_folder/content/0/CM_S2_DDS_25-26.pdf) pour les hypothèses et la formule ; le raisonnement par construction est mené pour ce cours.

:::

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

::: demonstration L'équilibre d'un nœud

**Données.** Des barres sans poids, articulées sans frottement à leurs nœuds, et des charges posées aux nœuds.

**On cherche.** Les forces qui agissent sur un nœud $k$.

**Raisonnement.** Démonstration directe : on isole une barre, puis le nœud.

:::: calcul De la barre au nœud
- [3] Une barre $kj$ ne reçoit que deux forces, une à chaque bout. Son équilibre impose, pour les forces puis pour les moments en $k$ :

  $$\vec{F}_{k \to \text{barre}} + \vec{F}_{j \to \text{barre}} = \vec{0} \qquad \overrightarrow{kj} \wedge \vec{F}_{j \to \text{barre}} = \vec{0}$$

- [4] Le produit vectoriel est nul : la force est portée par la barre. On la note $N_{kj}\,\vec{u}_{kj}$ au bout $j$, avec $N_{kj} > 0$ si elle tire sur la barre.
- [4] Au bout $k$, la barre reçoit donc $-N_{kj}\,\vec{u}_{kj}$. Par actions réciproques, elle exerce $+N_{kj}\,\vec{u}_{kj}$ sur le nœud $k$ : tendue, elle tire le nœud vers elle.
- [1] Le nœud reçoit ces forces et sa charge ; il est en équilibre :

  $$\sum_{j} N_{kj}\,\vec{u}_{kj} + \vec{F}_k = \vec{0}$$

::::

**Conclusion.** Chaque barre ne porte qu'un effort normal, en newtons, le même aux deux bouts. Un nœud donne deux équations.

**Source.** [Djibrilla Noma, *Dimensionnement des structures*, institut universitaire de technologie (IUT) Lyon 1, « Treillis : définition et méthodes », p. 99 et 101](https://moodle.univ-lyon1.fr/pluginfile.php/2643754/mod_folder/content/0/CM_S2_DDS_25-26.pdf) pour les hypothèses ; l'équilibre est écrit pour ce cours.

:::

On projette sur $\vec{x}$ et $\vec{y}$ : deux équations. On commence donc par un nœud où il n'y a que **deux barres inconnues**, puis on avance de proche en proche.

Graphiquement, les forces mises bout à bout forment un **polygone fermé** : c'est le **polygone des forces** du nœud.

**Ce que cela représente.**

- **Données.** Nœud $B_4$ du bras : $\vec{F} = -4\,905\,\vec{y}$ N . La membrure $B_3B_4$ part vers la gauche, $\vec{u} = -\vec{x}$. La diagonale $H_3B_4$ part vers le haut à gauche, à 45°. L'effort du montant $H_4B_4$ est nul, comme le montre l'exemple travaillé.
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

::: demonstration Les trois efforts d'une coupure de Ritter

**Données.** Bras de longueur $L$, de hauteur $h$, panneaux de longueur $a$, diagonales de $H_i$ vers $B_{i+1}$ inclinées de $\theta$ ; charge $F$ vers le bas au nœud $B_4$ ($x = L$, en bas).

**On cherche.** Les efforts $N_{\text{haut}}$, $N_{\text{diag}}$, $N_{\text{bas}}$ dans les trois barres coupées du panneau $[x_i\,;\,x_i + a]$.

**Raisonnement.** Démonstration directe : PFS sur la partie droite, moment en $B_{i+1}$, moment en $H_i$, puis somme des forces verticales.

**Étape 1, la partie isolée.** On garde la partie droite. Elle reçoit $F$ et les trois efforts des barres coupées, dirigés vers la coupure (traction supposée) : $N_{\text{haut}}$ en haut vers $-\vec{x}$, $N_{\text{bas}}$ en bas vers $-\vec{x}$, $N_{\text{diag}}$ vers $H_i$. Moments positifs dans le sens trigonométrique.

:::: calcul Efforts dans les trois barres coupées
- [3] Moment en $B_{i+1}$ : la diagonale et la membrure basse passent par ce point, leurs moments sont nuls.
- [4] $N_{\text{haut}}$, vers $-\vec{x}$ à la hauteur $h$ au-dessus de $B_{i+1}$, tourne dans le sens trigonométrique : moment $+h\,N_{\text{haut}}$. $F$, vers le bas, à la distance $L - x_i - a$ à droite : moment $-F\,(L - x_i - a)$.
- [3] Somme des moments en $B_{i+1}$ :

  $$h\,N_{\text{haut}} - F\,(L - x_i - a) = 0$$

- [4] On ajoute $F\,(L - x_i - a)$ aux deux membres, puis on divise par $h > 0$ :

  $$N_{\text{haut}} = \frac{F\,(L - x_i - a)}{h}$$

- [3] Moment en $H_i$ : la membrure haute et la diagonale passent par ce point.
- [4] $N_{\text{bas}}$, vers $-\vec{x}$ à la distance $h$ sous $H_i$, tourne dans le sens horaire : moment $-h\,N_{\text{bas}}$. $F$ est à la distance $L - x_i$ : moment $-F\,(L - x_i)$.
- [3] Somme des moments en $H_i$ :

  $$-h\,N_{\text{bas}} - F\,(L - x_i) = 0$$

- [4] On ajoute $F\,(L - x_i)$ aux deux membres, puis on divise par $-h$, qui est non nul :

  $$N_{\text{bas}} = -\frac{F\,(L - x_i)}{h}$$

- [3] Somme des forces selon $\vec{y}$ : seule la diagonale a une composante verticale, $N_{\text{diag}}\sin\theta$ vers le haut (vers $H_i$).
- [4] On écrit l'équilibre, puis on divise par $\sin\theta > 0$ :

  $$N_{\text{diag}}\sin\theta - F = 0$$

- [1] Résultat :

  $$N_{\text{diag}} = \frac{F}{\sin\theta}$$

::::

**Conclusion.** La membrure haute et la diagonale sont tendues, la membrure basse est comprimée. Les trois efforts sont en newtons.

**Source.** [Djibrilla Noma, *Dimensionnement des structures*, institut universitaire de technologie (IUT) Lyon 1, « Méthode de Ritter (méthode des sections) », p. 102 à 104](https://moodle.univ-lyon1.fr/pluginfile.php/2643754/mod_folder/content/0/CM_S2_DDS_25-26.pdf) pour la méthode ; le bras est traité pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Premier panneau : $x_0 = 0$, $a = 0{,}5$ m, $L = 2$ m, $h = 0{,}5$ m, $\theta = 45°$, $F = 4\,905$ N.
- **Méthode.** On applique les trois formules :

  $$N_{\text{haut}} = \frac{4\,905 \times 1{,}5}{0{,}5} = 14\,715 \text{ N} \qquad N_{\text{bas}} = -\frac{4\,905 \times 2}{0{,}5} = -19\,620 \text{ N}$$

- **Résultat.** $N_{\text{haut}} = +14\,715$ N, $N_{\text{bas}} = -19\,620$ N et $N_{\text{diag}} = 4\,905\sqrt{2} \approx +6\,937$ N.
- **Interprétation.** $F\,(L - x)$ est le moment fléchissant de la console : les membrures portent la flexion, avec le bras de levier $h$. Les diagonales portent l'effort tranchant.

![Méthode de Ritter sur le bras en treillis : coupure dans le premier panneau, à travers H0H1, H0B1 et B0B1 ; on garde la partie droite ; les trois efforts N1, N2, N3 sont dessinés dans le sens de la traction ; moments en H0 (bras de levier 2 m pour F) et en B1 (1,5 m pour F) ; résultats N1 = +14 715 N, N2 = +6 937 N, N3 = −19 620 N](img/tre-ritter.svg)

## Vérifier une barre tendue

Une barre tendue est une pièce en [traction](../fil-1-bases/traction-compression.md) : sa contrainte doit rester sous la résistance pratique.

$$\sigma = \frac{N}{S} \leq R_{pe} = \frac{R_e}{s}$$

::: demonstration La section minimale d'une barre tendue

**Données.** Un effort normal $N > 0$, une section $S$, une limite $R_e$ et un coefficient de sécurité $s$.

**On cherche.** La plus petite section admise.

**Raisonnement.** Démonstration directe : l'effort se répartit uniformément sur la section, puis on isole $S$.

:::: calcul Section minimale en traction
- [3] La contrainte est la même en tout point d'une section droite, loin des bouts : $N = \sigma\,S$.
- [3] Condition de résistance :

  $$\frac{N}{S} \leq \frac{R_e}{s}$$

- [4] On multiplie par $S > 0$, puis on divise par $R_e/s > 0$ : le sens de l'inégalité ne change pas.
- [1] Résultat :

  $$S \geq \frac{N}{R_{pe}} \qquad R_{pe} = \frac{R_e}{s}$$

::::

**Conclusion.** La section minimale, en mm², est proportionnelle à l'effort, en newtons.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Traction ou compression », p. 36 et 37](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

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

où $i = \sqrt{I/S}$ est le rayon de giration.

::: demonstration L'élancement limite de la formule d'Euler

**Données.** La charge critique $P_{cr} = \pi^2 E I/L_f^2$, démontrée dans le cours de [flambement](flambement.md#la-charge-critique-d-euler).

**On cherche.** L'élancement à partir duquel la barre flambe avant d'atteindre $R_e$.

**Raisonnement.** Démonstration directe : on calcule la contrainte de la barre à la charge critique, puis on la compare à $R_e$.

:::: calcul De la charge critique à l'élancement limite
- [3] Contrainte à la charge critique, avec $I = S\,i^2$ :

  $$\sigma_{cr} = \frac{P_{cr}}{S} = \frac{\pi^2 E\,i^2}{L_f^2} = \frac{\pi^2 E}{\lambda^2}$$

- [4] La formule suppose une matière élastique : il faut $\sigma_{cr} \leq R_e$. On multiplie par $\lambda^2 > 0$ et on divise par $R_e > 0$ : $\lambda^2 \geq \pi^2 E/R_e$.
- [1] Les deux membres sont positifs, on prend la racine carrée :

  $$\lambda \geq \pi\sqrt{\frac{E}{R_e}}$$

::::

**Conclusion.** Au-dessus de cet élancement, sans unité, Euler s'applique. En dessous, la matière plastifie d'abord.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Flambement », p. 66 à 73](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la charge critique et l'élancement.

:::

Pour l'acier S235 ($E = 210\,000$ MPa, $R_e = 235$ MPa), $\lambda_{\lim} \approx 93{,}9$, la même valeur que dans le cours de flambement. Une barre plus courte ($\lambda < \lambda_{\lim}$) est d'abord limitée par la résistance.

**Ce que cela représente.**

- **Données.** Membrure basse $B_0B_1$ : $N = -19\,620$ N, $L_f = \ell = 500$ mm ; on essaie un tube carré 40 × 40 × 2,6 (norme européenne EN 10210-2) : $S = 382$ mm², $I = 8{,}80$ cm⁴ $= 88\,000$ mm⁴.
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
| $h = b + r - 2n$ | degré d'hyperstatisme, dans la section sur le comptage seulement | 0 pour le bras |
| $\theta$ | inclinaison des diagonales | 45° |
| $R_{pe} = R_e/s$ | résistance pratique (MPa) | 235 / 3 ≈ 78,3 MPa |
| $L_f$ | longueur de flambement (mm), $L_f = \ell$ pour une barre bi-articulée | 500 mm pour $B_0B_1$ |
| $P_{cr} = \pi^2 E I / L_f^2$ | charge critique d'Euler (N) | 729,6 kN pour $B_0B_1$ |
| $\lambda = L_f / i$ | élancement (sans unité) | 32,9 pour une barre de 0,5 m |
| $\lambda_{\lim} = \pi\sqrt{E/R_e}$ | élancement limite d'Euler | 93,9 pour le S235 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Statique du solide<br/>(physique)"] --> T["Treillis plans"]
    B["Traction et<br/>compression"] --> T
    C["Torseur de<br/>cohésion"] --> T
    T --> D["Flambement des<br/>barres comprimées"]
    T --> E["Treillis hyperstatiques<br/>et Castigliano"]
    T --> F["Éléments finis<br/>de barre"]
```

Ce cours applique deux outils déjà connus :

- la [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) : isoler, compter les inconnues, écrire le PFS ;
- la [traction et compression](../fil-1-bases/traction-compression.md) : $\sigma = N/S$, condition de résistance, allongement $NL/(ES)$.

Le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) explique pourquoi une barre de treillis ne porte que $N$.

Les barres comprimées se vérifient au [flambement](flambement.md). Un treillis avec une barre de trop se calcule comme les [poutres hyperstatiques](poutres-hyperstatiques.md), et le déplacement d'un nœud s'obtient par l'[énergie de déformation et Castigliano](energie-castigliano-menabrea.md). Dans le cours sur les [éléments finis de barre](../fil-6-elements-finis/elements-finis-barres.md), chaque barre devient un ressort de raideur $ES/\ell$ : c'est l'équilibre des nœuds écrit en matrice.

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

- [3] Projection sur $\vec{y}$ : seules la diagonale et la charge ont une composante verticale.

  $$\frac{N_{H_3B_4}}{\sqrt{2}} - F = 0$$

- [4] On ajoute $F$, puis on multiplie par $\sqrt{2}$ : $N_{H_3B_4} = F\sqrt{2}$.
- [3] Projection sur $\vec{x}$ :

  $$-N_{B_3B_4} - \frac{N_{H_3B_4}}{\sqrt{2}} = 0$$

- [4] On remplace $N_{H_3B_4}/\sqrt{2}$ par $F$ et on isole $N_{B_3B_4} = -F$.
- [1] Résultat, avec $F = 4\,905$ N :

  $$N_{H_3B_4} = F\sqrt{2} \approx +6\,937 \text{ N} \qquad N_{B_3B_4} = -F = -4\,905 \text{ N}$$

::::

La diagonale est tendue ; la membrure basse est comprimée.

**Étape 4, le nœud $H_3$.** Il reste deux inconnues, $N_{H_2H_3}$ et $N_{H_3B_3}$ ; $N_{H_3B_4}$ est connu depuis l'étape 3 et $N_{H_3H_4} = 0$. Vu de $H_3$, $\vec{u}_{H_3H_2} = -\vec{x}$, $\vec{u}_{H_3B_3} = -\vec{y}$ et $\vec{u}_{H_3B_4} = (\vec{x} - \vec{y})/\sqrt{2}$.

:::: calcul Équilibre du nœud H3
- [3] Le nœud ne porte pas de charge. Somme des forces, chaque barre dessinée en traction :

  $$N_{H_2H_3}\,(-\vec{x}) + N_{H_3B_3}\,(-\vec{y}) + N_{H_3B_4}\,\frac{\vec{x} - \vec{y}}{\sqrt{2}} = \vec{0}$$

- [3] Projection sur $\vec{x}$ : le montant est vertical, il n'y figure pas.

  $$-N_{H_2H_3} + \frac{N_{H_3B_4}}{\sqrt{2}} = 0$$

- [4] D'après l'étape 3, $N_{H_3B_4}/\sqrt{2} = F\sqrt{2}/\sqrt{2} = F$ ; on ajoute $N_{H_2H_3}$ aux deux membres :

  $$N_{H_2H_3} = F$$

- [3] Projection sur $\vec{y}$ : la membrure haute est horizontale, elle n'y figure pas.

  $$-N_{H_3B_3} - \frac{N_{H_3B_4}}{\sqrt{2}} = 0$$

- [4] On remplace $N_{H_3B_4}/\sqrt{2}$ par $F$, on ajoute $N_{H_3B_3}$ aux deux membres : $N_{H_3B_3} = -F$.
- [1] Résultat :

  $$N_{H_2H_3} = F = +4\,905 \text{ N} \qquad N_{H_3B_3} = -F = -4\,905 \text{ N}$$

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

  $$F\sqrt{2} \times \frac{\sqrt{2}}{2} = F$$

- [3] Projection sur $\vec{x}$ de l'équilibre du nœud $H_0$ :

  $$X_{H_0} + N_{H_0H_1} + F = 0$$

- [4] Projection sur $\vec{y}$ : $Y_{H_0} - F = 0$. On isole chaque inconnue, avec $N_{H_0H_1} = 14\,715$ N.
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



def fr(value, digits=0):
    text = f"{value:+,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


panels = range(1, PANEL_COUNT + 1)
for name, forces in (("membrure haute, H0H1 à H3H4", top),
                     ("membrure basse, B0B1 à B3B4", bottom),
                     ("montants, H1B1 à H4B4", post),
                     ("diagonales", diag)):
    print(f"{name} (N) :")
    print("  ", " ; ".join(fr(forces[k]) for k in panels))
x_h0 = -(top[1] + diag[1] * C45)
y_h0 = diag[1] * C45
print(f"H0 : X = {fr(x_h0)} N, Y = {fr(y_h0)} N")
print(f"B0 : X = {fr(-bottom[1])} N")
moment = PANEL * -x_h0 - ARM_LENGTH * F
print(f"somme des moments en B0 : {abs(moment):.0f} N·m")
```

![Efforts normaux dans les 16 barres du bras en treillis, en newtons : membrure haute tendue +14 715, +9 810, +4 905, 0 ; membrure basse comprimée −19 620, −14 715, −9 810, −4 905 ; montants −4 905 sauf H4B4 nul ; diagonales tendues +6 937 ; réactions du poteau en vrai sens : en H0, 19 620 N vers la gauche et 4 905 N vers le haut ; en B0, 19 620 N vers la droite](img/tre-efforts.svg)

**Sur le schéma.**

- **Barres bleues.** La membrure haute et les diagonales sont tendues ; l'effort de la membrure haute grandit vers le poteau.
- **Barres rouges.** La membrure basse et les montants sont comprimés ; $B_0B_1$ porte le plus grand effort, 19 620 N.
- **Pointillés gris.** $H_3H_4$ et $H_4B_4$ ne portent rien sous cette charge.
- **Flèches vertes.** Les actions du poteau, en vrai sens et en valeur absolue. Elles forment un couple de deux forces de 19 620 N, à 0,5 m l'une de l'autre, plus 4 905 N vers le haut.
- **Interprétation.** Le couple $19\,620 \times 0{,}5 = 9\,810$ N·m est le moment d'encastrement $F L$ de la poutre pleine. Il est porté ici par les deux membrures.

# Pièges classiques

> **Piège classique** : dessiner l'effort d'une barre dans un sens différent d'un nœud à l'autre. **Copie fautive :** « $N_{B_3B_4} = -4\,905$ N en $B_4$, puis $+4\,905$ N en $B_3$ ». **Diagnostic :** une barre n'a qu'un effort, le même aux deux bouts. **Correction :** on dessine toujours l'inconnue en traction, du nœud vers la barre.

> **Piège n°2** : supprimer une barre à effort nul. **Copie fautive :** « $N_{H_4B_4} = 0$, donc cette barre est inutile ». **Diagnostic :** ce zéro ne vaut que pour une charge en $B_4$. **Correction :** palan accroché en $H_4$, la même barre porte $-4\,905$ N. Elle sert aussi à tenir les barres comprimées.

> **Piège n°3** : croire que le comptage suffit. **Copie fautive :** « deux panneaux carrés, l'un avec deux diagonales, l'autre sans : $9 + 3 = 12 = 2 \times 6$, isostatique ». **Diagnostic :** le premier panneau a une barre de trop, le second se déforme. **Correction :** on vérifie aussi que chaque panneau est triangulé.

> **Piège n°4** : prendre les moments en un point quelconque. **Copie fautive :** « exercice 3 : moment en $B_0$ ». **Diagnostic :** l'équation contient alors deux inconnues, la membrure haute et la diagonale. **Correction :** on prend les moments au point où deux barres coupées se croisent : il reste une seule inconnue.

> **Piège n°5** : vérifier une bielle comprimée en résistance seulement. **Copie fautive :** « exercice 7 : tube 40 × 3 à 51,7 MPa sous 78,3 MPa, admis ». **Diagnostic :** la barre est longue, elle flambe bien avant. **Correction :** $P_{cr}/s \approx 12{,}8$ kN, moins que les 18,03 kN portés : ce tube est refusé.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La ferme triangulaire d'un appentis

**Difficulté : 1/5**

**Énoncé.** La ferme d'un appentis est un triangle $ABC$. L'entrait $AB$ est horizontal et mesure 4 m. Deux arbalétriers, $AC$ et $BC$, se rejoignent au faîte $C$, 1 m au-dessus du milieu de $AB$. $A$ est un pivot, $B$ un appui simple. La couverture apporte $F = 10$ kN vers le bas au nœud $C$.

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
- [3] On note $L$ la portée et $\alpha$ la pente. La symétrie, puis l'équilibre vertical de la ferme entière donnent :

  $$X_A = 0 \qquad Y_A = Y_B = \frac{F}{2}$$

- [3] Nœud $A$, projection sur $\vec{y}$. La barre $AC$ tire $A$ vers $C$ quand elle est tendue :

  $$Y_A + N_{AC}\sin\alpha = 0 \qquad N_{AC} = -\frac{F}{2\sin\alpha}$$

- [3] Projection sur $\vec{x}$ :

  $$N_{AB} + N_{AC}\cos\alpha = 0 \qquad N_{AB} = \frac{F}{2\tan\alpha}$$

- [2] $\tan\alpha = 1/2$, donc $\alpha \approx 26{,}57°$ et $\sin\alpha \approx 0{,}447\,2$.
- [2] $N_{AC} = -10/(2 \times 0{,}447\,2) \approx -11{,}18$ kN et $N_{AB} = 10/(2 \times 0{,}5) = 10$ kN.
- [4] Comptage : $b + r = 3 + 3 = 6 = 2 \times 3$, la ferme est isostatique. Contrôle par Pythagore : $\sqrt{10^2 + 5^2} \approx 11{,}18$ kN.
- [1] Résultat :

  $$N_{AC} = N_{BC} \approx -11{,}18 \text{ kN} \qquad N_{AB} = +10 \text{ kN}$$

::::

**Conclusion.** La ferme est isostatique ; $Y_A = Y_B = 5$ kN. Les arbalétriers sont comprimés à 11,18 kN, l'entrait est tendu à 10 kN : il empêche les arbalétriers de s'écarter.

:::

```python run
import math

SPAN = 4.0      # m
RISE = 1.0      # m
LOAD = 10.0     # kN, at the top node


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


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

$$BC = \sqrt{AB^2 + AC^2} \qquad \sin\alpha = \frac{AC}{BC} \qquad \cos\alpha = \frac{AB}{BC}$$

Ici $BC = 1{,}5$ m, $\sin\alpha = 0{,}6$ et $\cos\alpha = 0{,}8$, avec $\alpha$ l'angle de la bielle avec l'horizontale.

**Étape 2, l'équilibre du nœud $B$.** Vu de $B$, $\vec{u}_{BA} = -\vec{x}$ et $\vec{u}_{BC} = -\cos\alpha\,\vec{x} - \sin\alpha\,\vec{y}$ ; les deux efforts sont supposés de traction.

:::: calcul Efforts dans la console
- [3] Somme des forces sur le nœud $B$ :

  $$N_{AB}\,(-\vec{x}) + N_{CB}\,(-\cos\alpha\,\vec{x} - \sin\alpha\,\vec{y}) - P\,\vec{y} = \vec{0}$$

- [3] Projection sur $\vec{y}$ : le tirant est horizontal, il n'y figure pas.

  $$-N_{CB}\sin\alpha - P = 0$$

- [4] On ajoute $P$ aux deux membres, puis on divise par $-\sin\alpha$, qui est non nul : $N_{CB} = -P/\sin\alpha$.
- [3] Projection sur $\vec{x}$ :

  $$-N_{AB} - N_{CB}\cos\alpha = 0$$

- [4] On isole $N_{AB} = -N_{CB}\cos\alpha = P\cos\alpha/\sin\alpha$.
- [2] $N_{CB} = -2\,943/0{,}6 = -4\,905$ N et $N_{AB} = 4\,905 \times 0{,}8 = 3\,924$ N.
- [1] Résultat :

  $$N_{AB} = +3\,924 \text{ N} \qquad N_{CB} = -4\,905 \text{ N}$$

::::

**Étape 3, la nature des barres.** $N_{AB} > 0$ : le tirant est tendu. $N_{CB} < 0$ : la bielle est comprimée.

**Étape 4, la section du tirant.** On applique la section minimale du cours, avec $R_{pe} = 235/3 \approx 78{,}33$ MPa :

$$\frac{3\,924}{78{,}33} \approx 50{,}1 \text{ mm}^2$$

**Conclusion.** $N_{AB} = +3\,924$ N (tendu), $N_{CB} = -4\,905$ N (comprimée) ; le tirant demande au moins 50,1 mm² de section.

:::

```python run
import math

G = 9.81              # m/s²
P = 300 * G           # N, load at node B
AB, AC = 1.2, 0.9     # m
YIELD, SAFETY = 235, 3
RPE = YIELD / SAFETY  # MPa


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


bc_length = math.hypot(AB, AC)
sin_a = AC / bc_length
cos_a = AB / bc_length
n_cb = -P / sin_a
n_ab = -n_cb * cos_a
print(f"BC = {fr(bc_length, 2)} m")
print(f"N_CB = {fr(n_cb)} N (bielle comprimée)")
print(f"N_AB = {fr(n_ab)} N (tirant tendu)")
print(f"S min du tirant = {fr(n_ab / RPE, 1)} mm²")
```

![Exercice 2, console murale : 1. le tirant AB horizontal de 1,2 m (tendu, +3 924 N) et la bielle CB (comprimée, −4 905 N), articulés au mur en A et en C, 0,9 m sous A ; P = 2 943 N en B ; 2. le polygone des forces au nœud B, un triangle 3-4-5 : 2 943 N, 3 924 N, 4 905 N](img/tre-ex1-console.svg)

**Sur le graphe.**

- **Panneau 1.** Le tirant bleu tire le nœud $B$ vers le mur, la bielle rouge le pousse vers le haut et vers l'extérieur.
- **Panneau 2.** $P$ (2 943 N), puis la poussée de la bielle (4 905 N), puis la traction du tirant (3 924 N) : le triangle se ferme.
- **Côtés.** $2\,943 : 3\,924 : 4\,905 = 3 : 4 : 5$, les proportions du triangle $ACB$.
- **Interprétation.** Le polygone des forces est semblable à la console : la bielle, la plus longue, porte le plus grand effort.

## Exercice 3 — La poutre treillis de la toiture (méthode de Ritter)

**Difficulté : 3/5**

La toiture de l'atelier repose sur des poutres treillis de 12 m, à membrures parallèles, hautes de 1,5 m. Elles ont 6 panneaux de 2 m, un montant à chaque nœud et des diagonales tendues qui descendent vers le milieu. Chaque nœud haut $T_1$ à $T_5$ reçoit 6 kN des pannes. Pivot en $B_0$, appui simple en $B_6$.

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
- [3] On note $R$ la réaction, $F$ la charge d'un nœud et $\beta$ la pente des diagonales. Moment en $T_2$, où se croisent $T_2T_3$ et $T_2B_3$. $R$ est à $2a$ à gauche, la charge de $T_1$ à $a$ :

  $$-2a\,R + a\,F + h\,N_{B_2B_3} = 0$$

- [4] On isole $N_{B_2B_3} = a\,(2R - F)/h$.
- [3] Moment en $B_3$, où se croisent $B_2B_3$ et $T_2B_3$. $R$ est à $3a$, les charges à $2a$ et $a$ :

  $$-3a\,R + 2a\,F + a\,F - h\,N_{T_2T_3} = 0$$

- [4] On isole $N_{T_2T_3} = -3a\,(R - F)/h$.
- [3] Somme des forces selon $\vec{y}$ ; la diagonale tendue tire la partie gauche vers le bas :

  $$R - 2F - N_{T_2B_3}\sin\beta = 0$$

- [4] On isole $N_{T_2B_3} = (R - 2F)/\sin\beta$.
- [2] $N_{B_2B_3} = 2 \times (30 - 6)/1{,}5 = 32$ kN et $N_{T_2T_3} = -6 \times (15 - 6)/1{,}5 = -36$ kN.
- [2] $\sin\beta = 1{,}5/2{,}5 = 0{,}6$, donc $N_{T_2B_3} = (15 - 12)/0{,}6 = 5$ kN.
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
for name, value in (("R", R), ("N_B2B3", n_bottom), ("N_T2T3", n_top),
                    ("N_T2B3", n_diag)):
    print(f"{name} = {value:.0f} kN".replace("-", "−"))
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

Chaque poutre a 4 panneaux de 2 m (8 m en tout) et 1,5 m de haut. Les nœuds bas $B_0$ à $B_4$ sont en $x = 0, 2, 4, 6, 8$ m. Les nœuds hauts $T_0$ à $T_3$ sont en $x = 1, 3, 5, 7$ m. Les diagonales vont en zigzag $B_0T_0B_1T_1B_2\ldots B_4$.

Pivot en $B_0$, appui simple en $B_4$. Le plancher apporte 8 kN à chacun des nœuds $B_1$, $B_2$ et $B_3$.

1. Vérifier l'isostatisme et calculer les réactions.
2. Par une coupure de Ritter verticale en $x = 3{,}5$ m, calculer $N_{B_1B_2}$, $N_{T_1T_2}$ et $N_{T_1B_2}$.
3. Calculer l'effort dans la première diagonale $B_0T_0$. Quelles barres sont les plus chargées ?

**Solution**

1. **Isostatisme.** $n = 9$, $b = 4 + 3 + 8 = 15$, $r = 3$ : $b + r = 18 = 2n$. Réactions : 12 kN en $B_0$ et en $B_4$.
2. **Ritter.** Moment en $T_1$ : $N_{B_1B_2} = 28/1{,}5 \approx 18{,}67$ kN (tendue). Moment en $B_2$ : $N_{T_1T_2} = -32/1{,}5 \approx -21{,}33$ kN (comprimée). Forces verticales : $N_{T_1B_2} \approx 4{,}81$ kN (tendue).
3. **Diagonale d'about.** Au nœud $B_0$ : $N_{B_0T_0} = -12/\sin\beta \approx -14{,}42$ kN, avec $\sin\beta \approx 0{,}832$. Les membrures du milieu sont les plus chargées : $-21{,}33$ kN en haut, $18{,}67$ kN en bas. Viennent ensuite les deux autres membrures hautes ($-16$ kN), puis les diagonales d'about.

::: demonstration

**Données.** Panneaux de 2 m ; hauteur $h = 1{,}5$ m ; 8 kN en $B_1$, $B_2$, $B_3$ ; diagonale de pente $\tan\beta = 1{,}5/1$, donc $\sin\beta = 1{,}5/\sqrt{3{,}25} \approx 0{,}832$.

**On cherche.** Les réactions, $N_{B_1B_2}$, $N_{T_1T_2}$, $N_{T_1B_2}$ et $N_{B_0T_0}$.

**Raisonnement.** Démonstration directe : on écrit l'équilibre de la poutre, puis celui de la partie gauche d'une coupure à travers trois barres. Chaque moment est pris au point où concourent les deux autres barres.

:::: calcul Passerelle Warren par la méthode de Ritter
- [3] On note $a$ la longueur d'un panneau, $F$ la charge d'un nœud. Réactions par symétrie : $R = 3F/2$ à chaque appui.
- [3] La coupure traverse $T_1T_2$, $T_1B_2$ et $B_1B_2$. Partie gauche, moments en $T_1$, d'abscisse $3a/2$ :

  $$-\frac{3a}{2}\,R + \frac{a}{2}\,F + h\,N_{B_1B_2} = 0 \qquad N_{B_1B_2} = \frac{a\,(3R - F)}{2h}$$

- [3] Moments en $B_2$, d'abscisse $2a$ :

  $$-2a\,R + a\,F - h\,N_{T_1T_2} = 0 \qquad N_{T_1T_2} = -\frac{a\,(2R - F)}{h}$$

- [3] Forces verticales sur la partie gauche, puis au nœud $B_0$ :

  $$R - F - N_{T_1B_2}\sin\beta = 0 \qquad R + N_{B_0T_0}\sin\beta = 0$$

- [2] $R = 12$ kN. $N_{B_1B_2} = 2 \times 28/3 \approx 18{,}67$ kN et $N_{T_1T_2} = -2 \times 16/1{,}5 \approx -21{,}33$ kN.
- [2] $N_{T_1B_2} = 4/0{,}832 \approx 4{,}81$ kN et $N_{B_0T_0} = -12/0{,}832 \approx -14{,}42$ kN.
- [4] Contrôle, somme des forces selon $\vec{x}$ : $18{,}67 - 21{,}33 + 4{,}81 \times 0{,}555 \approx 0$. Comptage : $15 + 3 = 18 = 2 \times 9$.
- [1] Résultat :

  $$N_{B_1B_2} \approx 18{,}67 \text{ kN} \qquad N_{T_1T_2} \approx -21{,}33 \text{ kN} \qquad N_{T_1B_2} \approx 4{,}81 \text{ kN}$$

::::

**Conclusion.** Réactions de 12 kN ; au milieu, la membrure haute est comprimée à 21,33 kN et la membrure basse tendue à 18,67 kN, comme dans une poutre fléchie. Les diagonales portent l'effort tranchant : 14,42 kN aux abouts, 4,81 kN au milieu.

:::

```python run
import math

PANEL = 2.0       # m
HEIGHT = 1.5      # m
NODE_LOAD = 8.0   # kN at B1, B2, B3
LOADED_NODES = 3
T1_X = 1.5 * PANEL   # m, position of node T1
B1_X = PANEL         # m
B2_X = 2 * PANEL     # m


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


support = LOADED_NODES * NODE_LOAD / 2
sine = HEIGHT / math.hypot(PANEL / 2, HEIGHT)
bottom = (support * T1_X - NODE_LOAD * (T1_X - B1_X)) / HEIGHT
top = -(support * B2_X - NODE_LOAD * (B2_X - B1_X)) / HEIGHT
diagonal = (support - NODE_LOAD) / sine
end_diagonal = -support / sine
print(f"réactions : {fr(support)} kN ; sin β = {fr(sine, 3)}")
print(f"N_B1B2 = {fr(bottom, 2)} kN, N_T1T2 = {fr(top, 2)} kN")
print(f"N_T1B2 = {fr(diagonal, 2)} kN")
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

On choisit librement $\theta$, donc la hauteur $AC = L\tan\theta$. Chaque barre est en acier S235 ($R_{pe} \approx 78{,}3$ MPa) et reçoit juste la section nécessaire, $S = |N|/R_{pe}$ ; on néglige le flambement de la bielle, traité à l'exercice 7.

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
- [2] $V = 5\,000 \times 1\,000/78{,}33 \times 2{,}828 \approx 180\,538$ mm³, soit $1{,}42$ kg ; à 45°, $g = 3$ et 1,50 kg ; à 30°, $g \approx 4{,}04$ et 2,03 kg.
- [1] Résultat :

  $$\tan\theta = \sqrt{2} \qquad \theta \approx 54{,}7° \qquad m_{\min} \approx 1{,}42 \text{ kg}$$

::::

**Conclusion.** $N_{AB} = P/\tan\theta$ et $N_{CB} = -P/\sin\theta$ ; la console la plus légère a sa bielle à 54,7°, avec 1,42 kg d'acier. À 45°, on ne perd que 6 % ; à 30°, 43 %.

:::

```python run
import math

LOAD = 5000.0          # N
REACH = 1000.0         # mm, from the wall to node B
ALLOWED = 235 / 3      # MPa
DENSITY = 7.85e-6      # kg/mm³
ANGLES_DEG = (30.0, 45.0)


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def shape(t):
    return 2 / t + t


def mass(t):
    return LOAD * REACH / ALLOWED * shape(t) * DENSITY


best = math.sqrt(2)
volume = LOAD * REACH / ALLOWED * shape(best)
best_angle = math.degrees(math.atan(best))
print(f"optimum : θ = {fr(best_angle, 2)}°, g = {fr(shape(best), 3)}")
print(f"V = {fr(volume)} mm³, m = {fr(mass(best), 2)} kg")
for angle in ANGLES_DEG:
    t = math.tan(math.radians(angle))
    extra = 100 * (shape(t) / shape(best) - 1)
    print(f"θ = {fr(angle)}° : g = {fr(shape(t), 3)},"
          f" m = {fr(mass(t), 2)} kg (+{fr(extra)} %)")
```

![Exercice 5 : graphe exact de g(θ) = 2 / tan θ + tan θ, proportionnel à la masse d'acier de la console, pour θ de 20 à 80° ; minimum 2,83 en θ = 54,7° (tan θ = √2), soit 1,42 kg ; g = 3 à 45° (1,50 kg) et g = 4,04 à 30° (2,03 kg)](img/tre-console-optimum.svg)

**Sur le graphe.**

- **Courbe bleue.** Une bielle trop plate est très chargée ; une bielle trop raide est très longue : entre les deux, un minimum.
- **Point violet.** $\theta \approx 54{,}7°$, $g = 2\sqrt{2}$ : 1,42 kg.
- **Interprétation.** Le fond de la courbe est plat : entre 45° et 62°, la masse change de 6 % au plus, on choisit l'angle qui arrange le montage.

## Exercice 6 — Dimensionner le bras en treillis

**Difficulté : 4/5**

On reprend le bras de l'exemple travaillé : 2 m de long, 0,5 m de haut, 4 panneaux, palan de 500 kg au nœud $B_4$ ($F = 4\,905$ N). Toutes les barres sont dans le même tube carré, pour simplifier la fabrication, en acier S235 ; appareil de levage, $s = 3$.

On essaie le tube carré **40 × 40 × 2,6** de la norme européenne EN 10210-2 : $S = 3{,}82$ cm², $I = 8{,}80$ cm⁴, masse 3,00 kg/m. Ces valeurs viennent des tables d'AmesWeb et de BeamDimensions.

![Exercice 6, la potence d'atelier avec un bras en treillis : 1. poteau de 3 m, bras de 2 m de long et 0,5 m de haut en 4 panneaux, articulé sur le poteau en H0 et B0, palan de 500 kg au nœud B4, F = 4 905 N ; 2. section du tube carré EN 10210 40 × 40 × 2,6 : S = 382 mm², I = 8,80 cm⁴, i = 15,2 mm, 3,00 kg/m](img/tre-ex3-montage.svg)

1. Donner la barre la plus tendue et la barre la plus comprimée, avec leur effort.
2. Calculer la section minimale demandée par chacune.
3. Vérifier le tube 40 × 40 × 2,6 en traction, puis en compression.
4. Vérifier la membrure $B_0B_1$ au flambement : élancement, domaine d'Euler, charge critique.
5. Comparer la masse du bras en treillis à celle de l'IPE 180 (18,8 kg/m).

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

**Étape 1, les formules.** La barre $B_0B_1$ est articulée à ses deux bouts, donc $L_f = \ell$. Le tube est carré : $I$ est le même dans toutes les directions.

:::: calcul Résistance et flambement des barres du bras
- [3] Section minimale de chaque barre, puis contrainte dans le tube choisi :

  $$S_{\min} = \frac{|N|}{R_{pe}} \qquad |\sigma| = \frac{|N|}{S}$$

- [3] Rayon de giration, élancement et élancement limite :

  $$i = \sqrt{\frac{I}{S}} \qquad \lambda = \frac{L_f}{i} \qquad \lambda_{\lim} = \pi\sqrt{\frac{E}{R_e}}$$

- [3] Charge critique d'Euler :

  $$P_{cr} = \frac{\pi^2 E I}{L_f^2}$$

- [2] $R_{pe} = 235/3 \approx 78{,}33$ MPa. Barre tendue : $S_{\min} = 14\,715/78{,}33 \approx 187{,}9$ mm². Barre comprimée : $19\,620/78{,}33 \approx 250{,}5$ mm².
- [2] Avec $S = 382$ mm², les contraintes valent $14\,715/382 \approx 38{,}5$ MPa et $19\,620/382 \approx 51{,}4$ MPa.
- [2] $i = \sqrt{88\,000/382} \approx 15{,}18$ mm, $\lambda = 500/15{,}18 \approx 32{,}9$ et $\lambda_{\lim} = \pi\sqrt{210\,000/235} \approx 93{,}9$.
- [4] $\lambda < \lambda_{\lim}$ : la barre est courte. Euler surestime sa capacité ; on calcule quand même $P_{cr}$ pour situer la marge.
- [2] $P_{cr} = \pi^2 \times 210\,000 \times 88\,000/500^2 \approx 729\,600$ N.
- [1] Résultat :

  $$|\sigma|_{\max} \approx 51{,}4 \text{ MPa} \leq 78{,}3 \text{ MPa} \qquad \lambda \approx 32{,}9$$

::::

La charge critique vaut $729\,600/19\,620 \approx 37$ fois l'effort. Le domaine d'Euler commencerait à $\ell = \lambda_{\lim}\,i \approx 93{,}9 \times 15{,}18 \approx 1\,425$ mm : avec des panneaux de 0,5 m, on en est loin.

À l'inverse, la jambe de force de 2,5 m du cours de [flambement](flambement.md) a $\lambda \approx 179{,}8$ : là, c'est le flambement qui choisit le tube. Ce même cours présente, en approfondissement, l'Eurocode 3, qui traite aussi les barres courtes.

**Étape 2, la masse.** Longueur totale : 8 membrures et 4 montants de 0,5 m, 4 diagonales de $0{,}5\sqrt{2} \approx 0{,}707$ m.

$$\ell_{\text{tot}} = 12 \times 0{,}5 + 4 \times 0{,}707 \approx 8{,}83 \text{ m}$$

On multiplie par la masse linéique :

$$m = 8{,}83 \times 3{,}00 \approx 26{,}5 \text{ kg}$$

L'IPE 180 de 2 m pèse $2 \times 18{,}8 = 37{,}6$ kg.

**Conclusion.** Le tube 40 × 40 × 2,6 convient pour toutes les barres : 38,5 MPa en traction, 51,4 MPa en compression, sous 78,3 MPa. $B_0B_1$ a un élancement de 32,9, loin du flambement d'Euler ($P_{cr}/|N| \approx 37$). Le bras pèse 26,5 kg, environ 30 % de moins que l'IPE 180, goussets non comptés.

:::

```python run
import math

F = 500 * 9.81            # N
E, RE, S_SAFETY = 210000, 235, 3
RPE = RE / S_SAFETY       # MPa
AREA, INERTIA = 382, 88000    # mm², mm⁴ (tube 40 × 40 × 2.6)
MASS = 3.00               # kg/m
PANEL = 500               # mm
PANEL_COUNT = 4
IPE_MASS = 18.8           # kg/m, IPE 180
ARM_LENGTH = 2.0          # m


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


# from the worked example: chord forces next to the column
n_top = (PANEL_COUNT - 1) * F
n_bottom = -PANEL_COUNT * F
print(f"S min en traction = {fr(n_top / RPE, 1)} mm²")
print(f"S min en compression = {fr(abs(n_bottom) / RPE, 1)} mm²")
print(f"σ H0H1 = {fr(n_top / AREA, 1)} MPa")
print(f"σ B0B1 = {fr(n_bottom / AREA, 1)} MPa")
radius = math.sqrt(INERTIA / AREA)
slenderness = PANEL / radius
slenderness_limit = math.pi * math.sqrt(E / RE)
p_cr = math.pi**2 * E * INERTIA / PANEL**2
print(f"i = {fr(radius, 2)} mm, λ = {fr(slenderness, 1)}")
print(f"λ limite = {fr(slenderness_limit, 1)}")
print(f"Pcr = {fr(p_cr / 1000, 1)} kN,"
      f" marge = {fr(p_cr / abs(n_bottom), 1)}")
panel_m = PANEL / 1000
straight_bars = 3 * PANEL_COUNT    # 8 chords and 4 posts
length = straight_bars * panel_m + PANEL_COUNT * panel_m * math.sqrt(2)
print(f"longueur = {fr(length, 2)} m, masse = {fr(length * MASS, 1)} kg")
print(f"IPE 180 : {fr(ARM_LENGTH * IPE_MASS, 1)} kg")
```

![Exercice 6, flambement des barres comprimées : contrainte critique d'Euler σcr = π² E / λ² en fonction de l'élancement λ ; limite d'Euler λlim = 93,9 où σcr = Re = 235 MPa ; résistance pratique 78,3 MPa ; les barres comprimées du bras ont λ = 32,9 : membrure B0B1 à 51,4 MPa, montant à 12,8 MPa, loin sous la courbe (σcr ≈ 1 910 MPa)](img/tre-ex3-flambement.svg)

**Sur le graphe.**

- **Courbe bleue.** La contrainte critique d'Euler $\sigma_{cr} = \pi^2 E/\lambda^2$ ; elle croise $R_e = 235$ MPa en $\lambda_{\lim} = 93{,}9$.
- **Droite rouge.** $R_{pe} = 78{,}3$ MPa, la limite de la condition de résistance.
- **Point rouge.** La membrure $B_0B_1$ : $\lambda = 32{,}9$, $|\sigma| = 51{,}4$ MPa ; à cet élancement, $\sigma_{cr} = \pi^2 \times 210\,000/32{,}94^2 \approx 1\,910$ MPa, hors du graphe.
- **Point orange.** Un montant : même tube, même longueur, $|\sigma| = 4\,905/382 \approx 12{,}8$ MPa.
- **Interprétation.** Les barres comprimées sont à gauche de $\lambda_{\lim}$ : la résistance décide, pas le flambement.

**Décision : un bras en treillis de tubes carrés 40 × 40 × 2,6 en S235. La membrure basse, la plus chargée, travaille à 51,4 MPa avec un élancement faible. Le bras pèse 26,5 kg au lieu de 37,6 kg.**

## Exercice 7 — La potence murale du quai de chargement (exercice pivot : dimensionner une console puis calculer le déplacement de son nœud)

**Difficulté : 5/5**

**Énoncé.** Sur le quai de chargement, une potence murale porte un palan : $P = 10$ kN au nœud $B$. Le tirant $AB$ est horizontal, de 1,5 m ; la bielle $CB$ part du point $C$ du mur, 1 m sous $A$. Les deux barres sont en acier S235 ($E = 210\,000$ MPa, $R_{pe} \approx 78{,}3$ MPa avec $s = 3$).

Le tirant est un rond plein ; on hésite entre 14 et 16 mm de diamètre. Pour la bielle, on hésite entre un tube rond 40 × 3 et un tube rond 48,3 × 3,2 (diamètre extérieur et épaisseur, en mm). Le palan exige que le nœud $B$ ne descende pas de plus de $L/300 = 5$ mm.

1. Calculer $N_{AB}$ et $N_{CB}$.
2. Choisir le diamètre du tirant, puis le tube de la bielle, en résistance et au flambement ($s = 3$).
3. Calculer l'allongement de chaque barre, puis le déplacement $(u\,;\,v)$ du nœud $B$. La condition de flèche est-elle respectée ?

![Exercice 7 : potence murale du quai, à l'échelle : tirant AB horizontal de 1,5 m, rond plein, articulé au mur en A ; bielle CB, tube 48,3 × 3,2, articulée en C, 1 m sous A ; palan P = 10 kN en B ; vecteurs unitaires e_AB = (1 ; 0) et e_CB = (0,832 ; 0,555) ; déplacement de B très agrandi : u vers la droite, v vers le bas](img/tre-potence-quai.svg)

**Rappel.** [Traction et compression](../fil-1-bases/traction-compression.md) : une barre de longueur $L$, de section $S$ et de module $E$, soumise à l'effort normal $N$, s'allonge de $\Delta L = N\,L/(E\,S)$ ; elle raccourcit si $N < 0$.

**Rappel.** [Produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) : la projection d'un vecteur $\vec{\delta}$ sur une direction de vecteur unitaire $\vec{e}$ vaut $\vec{\delta} \cdot \vec{e}$. Pour une petite déformation, l'allongement d'une barre est la projection, sur sa direction, du déplacement de son bout libre.

**Solution**

1. **Efforts.** $CB \approx 1{,}803$ m, $\sin\alpha \approx 0{,}555$, $\cos\alpha \approx 0{,}832$ : $N_{CB} = -P/\sin\alpha \approx -18{,}03$ kN, $N_{AB} = 15$ kN.
2. **Barres.** Tirant de 14 mm : 97,4 MPa, refusé ; de 16 mm : 74,6 MPa, admis. Bielle 40 × 3 : 51,7 MPa, mais $P_{cr}/s \approx 12{,}8$ kN, refusée. Bielle 48,3 × 3,2 : 39,8 MPa et $P_{cr}/s \approx 24{,}6$ kN, admise.
3. **Déplacement.** $\Delta L_{AB} \approx 0{,}533$ mm, $\Delta L_{CB} \approx -0{,}341$ mm. Donc $u = 0{,}533$ mm et $v \approx -1{,}41$ mm : le nœud descend de 1,41 mm, sous les 5 mm admis.

**Décision : on retient le tirant rond de 16 mm et la bielle en tube 48,3 × 3,2. Le tirant travaille à 74,6 MPa et le nœud B ne descend que de 1,41 mm. Le tube 40 × 3, admis en résistance, est refusé au flambement.**

::: demonstration

**Données.** $P = 10\,000$ N ; $L_{AB} = 1\,500$ mm ; $AC = 1\,000$ mm ; $E = 210\,000$ MPa ; $R_{pe} \approx 78{,}33$ MPa ; tirant $\varnothing$ 14 ou 16 mm ; bielle en tube 40 × 3 ou 48,3 × 3,2.

**On cherche.** $N_{AB}$, $N_{CB}$, le diamètre du tirant, le tube de la bielle, puis $u$ et $v$ en $B$.

**Raisonnement.** Démonstration directe : l'équilibre du nœud $B$ donne les efforts, qui servent à choisir les barres. La loi de Hooke donne ensuite les allongements. Deux projections du déplacement $\vec{\delta} = (u\,;\,v)$ sur les barres donnent $u$ et $v$.

:::: calcul Efforts et choix des barres
- [3] Équilibre du nœud $B$, avec $\alpha$ l'angle de la bielle :

  $$N_{CB} = -\frac{P}{\sin\alpha} \qquad N_{AB} = \frac{P}{\tan\alpha}$$

- [3] Conditions pour le tirant de diamètre $d$, puis pour la bielle, tube de diamètres $D_e$ et $D_i$, articulée aux deux bouts :

  $$\frac{4\,N_{AB}}{\pi d^2} \leq R_{pe} \qquad \frac{|N_{CB}|}{S} \leq R_{pe} \qquad |N_{CB}| \leq \frac{\pi^2 E I}{s\,CB^2}$$

- [2] $CB = \sqrt{1\,500^2 + 1\,000^2} \approx 1\,802{,}8$ mm et $\sin\alpha \approx 0{,}554\,7$. Donc $N_{CB} \approx -18\,028$ N et $N_{AB} = 15\,000$ N.
- [2] Tirant de 14 mm : $15\,000/153{,}9 \approx 97{,}4$ MPa. De 16 mm : $15\,000/201{,}1 \approx 74{,}6$ MPa.
- [2] Tube 40 × 3 : $S \approx 348{,}7$ mm², $I = \pi\,(40^4 - 34^4)/64 \approx 60\,066$ mm⁴, $P_{cr} \approx 38\,306$ N, soit $P_{cr}/3 \approx 12\,769$ N.
- [2] Tube 48,3 × 3,2 : $S \approx 453{,}4$ mm², $I \approx 115\,856$ mm⁴, $P_{cr} \approx 73\,885$ N, soit $P_{cr}/3 \approx 24\,628$ N.
- [4] Euler s'applique : les élancements, 137 et 113, dépassent 93,9. Seul le second tube porte 18 028 N avec la marge demandée.
- [1] Résultat :

  $$\varnothing_{\text{tirant}} = 16 \text{ mm} \qquad \text{bielle } 48{,}3 \times 3{,}2$$

::::

On passe au déplacement, avec les barres choisies.

:::: calcul Déplacement du nœud de la potence
- [3] Allongements par la loi de Hooke :

  $$\Delta L_{AB} = \frac{N_{AB}\,AB}{E\,S_{AB}} \qquad \Delta L_{CB} = \frac{N_{CB}\,CB}{E\,S_{CB}}$$

- [3] Projections du déplacement de $B$ sur $\vec{e}_{AB} = (1\,;\,0)$ et $\vec{e}_{CB} = (\cos\alpha\,;\,\sin\alpha)$ :

  $$u = \Delta L_{AB} \qquad u\cos\alpha + v\sin\alpha = \Delta L_{CB}$$

- [4] On isole $v$, en divisant par $\sin\alpha$, qui est non nul :

  $$v = \frac{\Delta L_{CB} - \Delta L_{AB}\cos\alpha}{\sin\alpha}$$

- [2] $\Delta L_{AB} = 15\,000 \times 1\,500/(210\,000 \times 201{,}1) \approx 0{,}533$ mm.
- [2] $\Delta L_{CB} = -18\,028 \times 1\,802{,}8/(210\,000 \times 453{,}4) \approx -0{,}341$ mm.
- [2] $v = (-0{,}341 - 0{,}533 \times 0{,}832)/0{,}555 \approx -1{,}41$ mm.
- [1] Résultat :

  $$u \approx 0{,}533 \text{ mm} \qquad v \approx -1{,}41 \text{ mm}$$

::::

**Conclusion.** $N_{AB} = 15$ kN (tendu) et $N_{CB} \approx -18{,}03$ kN (comprimée). Le tirant de 16 mm travaille à 74,6 MPa ; celui de 14 mm dépasserait $R_{pe}$. La bielle 48,3 × 3,2 garde une marge de 4,1 au flambement, contre 2,1 pour le tube 40 × 3.

Le nœud $B$ s'éloigne du mur de 0,533 mm et descend de 1,41 mm, bien sous les 5 mm admis.

:::

```python run
import math

LOAD = 10_000.0          # N
TIE_LENGTH = 1500.0      # mm
DROP = 1000.0            # mm, from A down to C
YOUNG = 210_000.0        # MPa
SAFETY = 3
ALLOWED = 235 / SAFETY   # MPa
TIE_DIAMETERS = (14.0, 16.0)             # mm
TUBES = ((40.0, 3.0), (48.3, 3.2))       # mm, diameter and wall
DEFLECTION_LIMIT = TIE_LENGTH / 300      # mm


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


length = math.hypot(TIE_LENGTH, DROP)
cos_a, sin_a = TIE_LENGTH / length, DROP / length
strut = -LOAD / sin_a
tie = -strut * cos_a
print(f"N_AB = {fr(tie)} N, N_CB = {fr(strut)} N")
for diameter in TIE_DIAMETERS:
    tie_area = math.pi * diameter ** 2 / 4
    stress = tie / tie_area
    verdict = "admis" if stress <= ALLOWED else "refusé"
    print(f"tirant de {fr(diameter)} mm : {fr(stress, 1)} MPa, {verdict}")
for outer, wall in TUBES:
    inner = outer - 2 * wall
    strut_area = math.pi * (outer ** 2 - inner ** 2) / 4
    inertia = math.pi * (outer ** 4 - inner ** 4) / 64
    critical = math.pi ** 2 * YOUNG * inertia / length ** 2
    allowed_load = critical / SAFETY
    verdict = "admis" if -strut <= allowed_load else "refusé"
    print(f"tube {fr(outer, 1)} × {fr(wall, 1)} :"
          f" {fr(-strut / strut_area, 1)} MPa,"
          f" Pcr/s = {fr(allowed_load)} N, {verdict}")
u = tie * TIE_LENGTH / (YOUNG * tie_area)
shortening = strut * length / (YOUNG * strut_area)
v = (shortening - cos_a * u) / sin_a
print(f"ΔL_AB = {fr(u, 3)} mm, ΔL_CB = {fr(shortening, 3)} mm")
print(f"u = {fr(u, 3)} mm, v = {fr(v, 2)} mm"
      f" (limite {fr(DEFLECTION_LIMIT)} mm)")
```

![Exercice 7 : graphe exact du déplacement vertical v du nœud B en fonction du diamètre du tirant, de 12 à 24 mm, bielle 48,3 × 3,2 fixée : v passe de −2,04 mm (12 mm) à −1,41 mm (16 mm) puis −0,97 mm (24 mm) ; limite −5 mm en tirets ; zone où le tirant dépasse R_pe (diamètre sous 15,6 mm) grisée](img/tre-potence-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Un tirant plus gros s'allonge moins, et le nœud descend moins.
- **Zone grise.** Sous 15,6 mm, le tirant dépasse $R_{pe}$ : c'est la résistance, et non la flèche, qui impose 16 mm.
- **Interprétation.** Le nœud descend toujours bien moins que la limite. Ici, ce sont la résistance du tirant et le flambement de la bielle qui choisissent les barres.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un treillis plan a 5 nœuds et 7 barres. Il est posé sur un pivot et un appui simple. La statique suffit-elle ?
2. Un nœud sans charge ne reçoit que deux barres, non alignées. Que valent leurs efforts ?
3. Pour trouver l'effort dans la membrure basse d'un panneau, on coupe trois barres. En quel point prend-on les moments ?
4. Une barre comprimée est refusée au flambement. On divise sa longueur par 2, avec un nœud de plus au milieu. Par combien sa charge critique est-elle multipliée ?
5. Cette question vient du cours sur la traction. Une barre d'acier de 1 m et de 100 mm² porte 21 kN. De combien s'allonge-t-elle, avec un module de 210 000 MPa ?

**Solution**

1. **Oui, si les panneaux sont des triangles.** 7 barres et 3 composantes d'appui font 10 inconnues, pour 10 équations. À revoir : [Isostatisme d'un treillis plan](#isostatisme-d-un-treillis-plan).
2. **Zéro pour les deux.** Aucune autre force ne peut les équilibrer. À revoir : [La méthode des nœuds](#la-methode-des-n-uds).
3. **Au croisement des deux autres barres coupées.** Leur moment y est nul. À revoir : [La méthode de Ritter](#la-methode-de-ritter-methode-des-coupures).
4. **Par 4.** La charge critique varie comme l'inverse du carré de la longueur. À revoir : [Vérifier une barre comprimée](#verifier-une-barre-comprimee-resistance-et-flambement).
5. **1 mm.** La contrainte vaut 210 MPa, la déformation un millième. À revoir : [Traction et compression](../fil-1-bases/traction-compression.md).

## L'essentiel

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
| Choisir une bielle comprimée | $\lvert N \rvert/S \leq R_{pe}$ et $\lvert N \rvert \leq P_{cr}/s$ | Exercice 7 |
| Calculer le déplacement d'un nœud | $\Delta L = NL/(ES)$, projeté sur la direction de chaque barre | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Djibrilla Noma, *Dimensionnement des structures*, IUT Lyon 1 (PDF)](https://moodle.univ-lyon1.fr/pluginfile.php/2643754/mod_folder/content/0/CM_S2_DDS_25-26.pdf) : treillis (p. 99 à 101), méthode de Ritter (p. 102 à 104).
- [Frédéric Golay, *Résistance des matériaux*, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : traction et compression (p. 36 et 37), treillis de barres (p. 61 et 62), flambement (p. 66 à 73).
- [Tables de profils creux EN 10210-2 (AmesWeb)](https://amesweb.info/Profiles/Square-Hollow-Section-Dimensions-Table.aspx)
- [Fiche du tube carré 40 × 40 × 2,6 EN 10210-2 (BeamDimensions)](https://beamdimensions.com/database/European/Steel/EN_10210-2_SHS/SHS40x40x2.6)

## Vidéos et liens

- [Vidéo — Geoffrey Promis : treillis, méthode des nœuds](https://www.youtube.com/watch?v=uKGejQOSAIw)
- [Vidéo — Geoffrey Promis : treillis, méthode de Ritter](https://www.youtube.com/watch?v=aTAcEdq5Mj0)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
