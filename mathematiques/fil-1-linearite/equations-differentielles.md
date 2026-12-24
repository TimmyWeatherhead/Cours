---
id: Timmy-MAT-LIN-EDIF-001
titre: Équations différentielles : prévoir comment un système évolue
niveau: avance
classe: BAC+2
filiere: [BUT, prépa, licence]
tags: [but-gmp, équations différentielles, constante de temps, amortissement, vibrations, mécanique]
metiers: [Maintenance, Conception mécanique et calcul, Méthodes]
ordre: 12
resume: Une équation qui relie une grandeur à sa vitesse de variation. Premier ordre (démarrage d'un moteur, refroidissement, constante de temps τ), puis second ordre (masse, ressort, amortisseur) et ses trois régimes.
---

> **Fil rouge 1 (linéarité & modélisation)** · **BUT GMP (S2-S3)**, au service de la mécanique, de l'électricité et des automatismes · **Vient de** : [exponentielle et logarithme](exponentielle-logarithme.md) · [dérivées et différentielles (F111)](derivees-differentielles.md) · [second degré](fonctions-reference-second-degre.md) · [nombres complexes](../fil-3-trigonometrie/nombres-complexes.md) (fil 3) · **Sert à** : [transmissions et vibrations](../fil-3-trigonometrie/transmissions-engrenages-vibrations.md), régulation, dimensionnement des suspensions

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources de mathématiques R2.04 et R3.04 au service de la mécanique et des automatismes ; repère : fiche F211 (équations différentielles linéaires du premier ordre et du second ordre à coefficients constants, conditions initiales, applications à la mécanique) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021 · l'équation y′ = ay + b est au programme de spécialité de terminale ; Programme de mathématiques des classes préparatoires MP et MPI (BO n° 31 du 26 août 2021) · chapitre « Équations différentielles linéaires » ; Licence Mathématiques, fiche nationale RNCP40113 (France compétences) · bloc BC06 « Manipuler les concepts fondamentaux des mathématiques »

**À la fin de ce cours, vous saurez :**

- résoudre une équation du premier ordre et lire sa constante de temps (exemple travaillé, exercices 1 et 2) ;
- calculer le temps nécessaire pour atteindre une valeur (exercices 1 et 2) ;
- résoudre une équation du second ordre et reconnaître son régime (exercices 3 et 4) ;
- trouver une solution particulière avec un second membre variable (exercices 5 et 7) ;
- régler un amortisseur et isoler une machine des vibrations (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Connaître la façon de changer pour prévoir l'état

Vous sortez une tarte du four. Elle refroidit vite au début, puis de plus en plus lentement. Dans combien de temps pourrez-vous la manger ? Vous ne connaissez pas la température à chaque instant, mais vous savez **comment elle change**.

Jusqu'ici, on connaissait une grandeur et on calculait sa vitesse de variation : la dérivée. En mécanique, on est souvent dans la situation **inverse**.

Les lois physiques donnent la façon de changer, et non la grandeur elle-même. La loi de Newton donne l'accélération. La loi du refroidissement donne la vitesse à laquelle la température baisse.

<!-- zone-niveau definition-equation : Terminale → BAC+2 -->
::: niveau Terminale
Une **équation différentielle** a pour inconnue une **fonction** $y$, et non un nombre : elle relie $y$ à sa dérivée $y'$. Par exemple, $y' = ay + b$, avec $a$ et $b$ réels.

La résoudre, c'est trouver toutes les fonctions $y$, dérivables, qui la vérifient. Retrouver $y$ à partir de $y'$ ressemble à la recherche d'une primitive : on **prévoit** l'évolution du système.
:::

::: niveau BAC+1
Une **équation différentielle** a pour inconnue une fonction $y$ du temps : elle relie $y$ à ses dérivées $y'$, $y''$.

La résoudre, c'est trouver toutes les fonctions qui la vérifient sur un intervalle. On retrouve ainsi la grandeur elle-même, au cours du temps : c'est **prévoir** comment le système va évoluer.
:::

::: niveau BAC+2
Une **équation différentielle** est une équation qui relie une grandeur inconnue à ses dérivées. La résoudre, c'est retrouver la grandeur elle-même, au cours du temps : c'est **prévoir** comment le système va évoluer.
:::

Exemple : « plus la pièce est chaude, plus elle refroidit vite ». L'écart à la température de l'atelier (20 °C) est $\theta - 20$ ; la vitesse de refroidissement lui est proportionnelle :

$$\theta' = -k\,(\theta - 20)$$

La solution n'est pas un nombre mais une **courbe** : la température à chaque instant.

```mermaid
flowchart TB
    L["Une loi physique<br/>la vitesse dépend<br/>de l'état"] --> E["Équation<br/>y′ = f(y, t)"]
    E --> S["Solutions<br/>une famille de courbes"]
    S --> C["Condition initiale<br/>y(0) connu"]
    C --> U["Une seule courbe<br/>la prévision"]
```

::: facile
Les lois de la physique disent comment une grandeur **change**.
Par exemple : une pièce chaude refroidit vite.
Une **équation différentielle** relie une grandeur et sa dérivée.
On résout l'équation pour trouver la grandeur à chaque instant.
On peut alors **prévoir** ce qui va se passer.
:::

## Une loi, une infinité de courbes

La loi du refroidissement est la même pour une pièce sortie à 200 °C et pour une pièce sortie à 80 °C, mais les deux courbes sont différentes.

<!-- zone-niveau condition-initiale : Terminale → BAC+2 -->
::: niveau Terminale
Une équation différentielle a donc **une infinité** de solutions, comme une fonction a une infinité de primitives. Pour l'équation $y' = ay + b$, chaque solution dépend d'une constante réelle.

La **condition initiale** fixe cette constante : on donne $y(0)$, la valeur au départ. Il reste alors **une seule** solution : la prévision.
:::

::: niveau BAC+1
Une équation différentielle a donc **une infinité** de solutions : une famille de courbes qui dépend d'une constante.

Pour obtenir **la** prévision, on ajoute la **condition initiale** $y(0) = y_0$, la valeur de la grandeur à l'instant 0. Elle fixe la constante : une seule courbe reste.
:::

::: niveau BAC+2
Une équation différentielle a donc **une infinité** de solutions, une par état de départ. Pour obtenir **la** prévision, il faut ajouter la **condition initiale** : la valeur de la grandeur à l'instant 0.
:::

::: facile
1 pièce sort à 200 °C, 1 autre sort à 80 °C.
La loi est la même pour les 2 pièces.
Les 2 courbes de température sont différentes.
Il faut connaître la valeur au départ.
Cette valeur s'appelle la **condition initiale**.
:::

## Le premier ordre : rejoindre un équilibre

Beaucoup de systèmes **tendent vers un équilibre** : un moteur vers sa vitesse de régime, une pièce vers la température de l'atelier, un condensateur vers la tension de charge.

Ils s'en approchent vite au début, puis de plus en plus lentement, parce que ce qui les pousse est l'**écart** à l'équilibre, et que cet écart diminue.

<!-- zone-niveau constante-temps : Terminale → BAC+2 -->
::: niveau Terminale
Ces systèmes obéissent à une équation $y' = ay + b$ avec $a < 0$. Pour la pièce, $\theta' = -k\theta + 20k$ : ici $a = -k$ et $b = 20k$. L'écart à l'équilibre est alors une fonction $t \mapsto C\,e^{at}$ qui tend vers 0.

On pose

$$\tau = -\frac{1}{a}$$

En une durée $\tau$, l'écart est multiplié par $e^{-1} \approx 0{,}37$ : le système a fait environ 63 % du chemin. En $3\tau$, il en a fait environ 95 % : en pratique, il est arrivé.
:::

::: niveau BAC+1
Ces systèmes obéissent à une équation du **premier ordre** à coefficients constants, $y' + a\,y = b$ avec $a > 0$ : seule la dérivée première apparaît. L'écart à l'équilibre décroît en **exponentielle**, $e^{-at}$.

La **constante de temps** résume tout :

$$\tau = \frac{1}{a}$$

En une durée $\tau$, l'écart est multiplié par $e^{-1} \approx 0{,}37$, donc environ 63 % du chemin est fait ; en $3\tau$, environ 95 %.
:::

::: niveau BAC+2
Ces systèmes obéissent à une équation du **premier ordre** (seule la dérivée première apparaît). La solution a toujours la même forme : l'écart à l'équilibre décroît en **exponentielle**.

Une seule durée résume tout le comportement : la **constante de temps** $\tau$. En une durée $\tau$, le système fait environ 63 % du chemin ; en $3\tau$, environ 95 %, et en pratique on considère qu'il est arrivé.
:::

![1. Un moteur entraîne une charge (un volant) : le couple l'accélère, les frottements la freinent. 2. La vitesse part de 0 et monte vers 150 rad/s ; elle atteint ≈ 63 % à τ = 0,5 s et ≈ 95 % à 3τ = 1,5 s, et la tangente au départ atteint 150 en τ](img/equadiff-moteur.svg)

::: facile
Une pièce chaude se rapproche de la température de l'atelier.
Au début, elle refroidit vite.
Ensuite, elle refroidit lentement.
La courbe est une **exponentielle**.
La **constante de temps** $\tau$ donne la vitesse du système.
Après $3\tau$, le système a fait 95 % du chemin.
:::

## Le second ordre : la masse, le ressort et l'amortisseur

Une machine posée sur des plots élastiques reçoit un choc. Trois forces décident de son mouvement :

- le **ressort** la rappelle vers sa position de repos, d'autant plus fort qu'elle s'en écarte : $-k\,x$ ;
- l'**amortisseur** freine son mouvement, d'autant plus fort qu'elle va vite : $-c\,x'$ ;
- son **inertie** (sa masse $m$) l'empêche de s'arrêter net : la loi de Newton relie la somme des forces à l'accélération, $m\,x''$.

On obtient $m\,x'' = -k\,x - c\,x'$, soit $m\,x'' + c\,x' + k\,x = 0$. La dérivée seconde apparaît : c'est une équation du **second ordre**.

::: facile
Une machine sur des plots reçoit un choc.
Le **ressort** la ramène vers sa place.
L'**amortisseur** la freine.
Sa **masse** garde son mouvement.
L'équation contient la dérivée seconde : c'est le **second ordre**.
:::

## Trois façons de revenir au repos

Selon le réglage de l'amortisseur, la machine revient au repos de trois façons :

- **peu amortie**, elle **oscille** autour du repos, de moins en moins (régime pseudo-périodique) ;
- **très amortie**, elle revient **lentement**, sans osciller, comme dans du miel (régime apériodique) ;
- entre les deux, un réglage précis, le **critique**, la ramène **le plus vite possible sans osciller**.

<!-- zone-niveau trois-regimes : Terminale → BAC+2 -->
::: niveau Terminale
Une équation avec la dérivée seconde n'est pas au programme de terminale : on la résout dans le supérieur. On y verra que le régime se lit sur une équation du second degré, comme celles de première, et sur le signe de son discriminant.
:::

::: niveau BAC+1
Ces équations du second ordre se résolvent dans la suite du BUT. Le régime se lit alors sur une équation du second degré et le signe de son discriminant $\Delta$ : $\Delta < 0$ donne les oscillations, $\Delta > 0$ le retour lent, $\Delta = 0$ le réglage critique.
:::

::: niveau BAC+2
Le calcul dira lequel des trois on obtient avec un simple second degré, et son discriminant.
:::

> **À retenir** : une équation différentielle a une **infinité** de solutions. C'est la **condition initiale** (l'état au départ) qui choisit la bonne.

::: facile
La machine revient au repos de 3 façons.
Peu freinée, elle **oscille** de moins en moins.
Très freinée, elle revient **lentement**.
Avec le bon réglage, elle revient **vite** et sans osciller.
:::

# Les formules

## Premier ordre : $y' + a\,y = b$

On suppose $a > 0$ : le système se stabilise. La solution qui part de $y_0$ est :

$$y(t) = y_\infty + (y_0 - y_\infty)\,e^{-t/\tau}$$

- $y_0$ : la valeur de départ, à $t = 0$ ;
- $y_\infty = \dfrac{b}{a}$ : l'**équilibre**, la valeur atteinte quand $y' = 0$ ;
- $\tau = \dfrac{1}{a}$ : la **constante de temps**, dans la même unité que $t$.

Par exemple, pour $y' + 0{,}5\,y = 4$ avec $y(0) = 2$, l'équilibre vaut 8 et $\tau = 2$. Donc $y(t) = 8 - 6\,e^{-t/2}$.

La grandeur part de $y_0$ et rejoint $y_\infty$. À $t = \tau$, l'écart est multiplié par $e^{-1} \approx 0{,}37$ : il en reste 37 %, donc 63 % du chemin est fait.

| Temps écoulé | $\tau$ | $3\tau$ | $5\tau$ |
|---|---|---|---|
| Chemin parcouru vers $y_\infty$ | 63 % | 95 % | 99 % |

::: demonstration La solution du premier ordre

**Données.** $y' + a\,y = b$, avec $a \neq 0$, et $y(0) = y_0$.

**On cherche.** Toutes les solutions, puis celle qui part de $y_0$.

**Raisonnement.** Démonstration directe : on étudie l'écart à l'équilibre, puis un produit dont la dérivée est nulle.

:::: calcul L'écart à l'équilibre
- [3] On pose $u = y - \dfrac{b}{a}$. Cette soustraction d'une constante ne change pas la dérivée, donc $u' = b - a\,y$ :

  $$u' = -a\,u$$

- [4] On dérive le produit $u\,e^{at}$ :

  $$\left(u\,e^{at}\right)' = u'\,e^{at} + a\,u\,e^{at} = 0$$

- [4] Une fonction de dérivée nulle est constante. Donc $u\,e^{at} = C$, et $u = C\,e^{-at}$.
- [1] À $t = 0$, $C = y_0 - \dfrac{b}{a}$. On revient à $y$ :

  $$y(t) = \frac{b}{a} + \left(y_0 - \frac{b}{a}\right)e^{-at}$$

::::

**Conclusion.** Il n'y a pas d'autre solution. $y$ et $\dfrac{b}{a}$ ont la même unité, et $\dfrac{1}{a}$ est une durée.

**Source.** [*Équations différentielles*, Exo7, d'après Gilles Costantini, Guoting Chen et Abdellah Hanani, repris par Arnaud Bodin, théorème 1](https://exo7.emath.fr/cours/ch_equadiff.pdf)

:::

**Ce que cela représente.**

- **Données.** $y(t) = 20 + 80\,e^{-t/2}$ : départ $y_0 = 100$, équilibre $y_\infty = 20$, constante de temps $\tau = 2$.
- **Méthode.** La tangente au départ (en orange) a pour pente $y'(0) = -80/2 = -40$ : à cette vitesse, la grandeur atteindrait l'équilibre exactement en $t = \tau$.
- **Résultat.** En $t = \tau$, $y(2) = 20 + 80\,e^{-1} \approx 49{,}4$ ; en $t = 3\tau$, $y(6) = 20 + 80\,e^{-3} \approx 24{,}0$.
- **Interprétation.** L'écart passe de 80 à $80\,e^{-1} \approx 29{,}4$ (il en reste environ 37 %), puis à $80\,e^{-3} \approx 4{,}0$ (environ 5 %). La vraie courbe ralentit, car sa vitesse est proportionnelle à l'écart qui diminue.

![Premier ordre : y(t) = 20 + 80 e^(−t/2) part de 100 et rejoint l'équilibre 20 ; la tangente au départ atteint 20 en t = τ = 2 ; y(2) ≈ 49,4 (≈ 63 % du chemin) et y(6) ≈ 24,0 (≈ 95 %)](img/equadiff-premier-ordre.svg)

## Second ordre : $a\,y'' + b\,y' + c\,y = 0$

On associe à l'équation un second degré, l'**équation caractéristique** :

$$a\,r^2 + b\,r + c = 0$$

- $r$ : l'inconnue, qui sert d'exposant dans $e^{rt}$ ;
- $\Delta = b^2 - 4ac$ : son discriminant, dont le signe donne le régime.

| $\Delta$ | Racines | Solutions | Régime |
|---|---|---|---|
| $\Delta > 0$ | $r_1, r_2$ réelles | $C_1 e^{r_1 t} + C_2 e^{r_2 t}$ | apériodique : retour lent, sans osciller |
| $\Delta = 0$ | $r$ double | $(C_1 + C_2\,t)\,e^{r t}$ | critique : retour le plus rapide sans osciller |
| $\Delta < 0$ | $\alpha \pm i\beta$ | $e^{\alpha t}(A\cos\beta t + B\sin\beta t)$ | pseudo-périodique : oscille en s'amortissant |

Par exemple, pour $y'' + 7y' + 10y = 0$, l'équation $r^2 + 7r + 10 = 0$ a pour racines $-2$ et $-5$. Donc $y = C_1 e^{-2t} + C_2 e^{-5t}$.

Pourquoi des oscillations quand $\Delta < 0$ ? Les racines sont complexes, et $e^{(\alpha + i\beta)t} = e^{\alpha t}\,e^{i\beta t}$. Le premier facteur fait **décroître**, car $\alpha < 0$. Le second fait **tourner** une flèche, dont la projection est un cosinus ([nombres complexes](../fil-3-trigonometrie/nombres-complexes.md), fil 3).

::: demonstration Les solutions du second ordre

**Données.** $a\,y'' + b\,y' + c\,y = 0$, avec $a \neq 0$. $r_1$ et $r_2$ sont les racines, réelles ou complexes, de $a\,r^2 + b\,r + c = 0$.

**On cherche.** Toutes les solutions.

**Raisonnement.** Démonstration directe : on écrit $y = z\,e^{r_1 t}$, ce qui ramène à une équation du premier ordre.

:::: calcul Se ramener au premier ordre
- [3] On remplace $y$ par $z\,e^{r_1 t}$, on divise par $e^{r_1 t}$, qui n'est jamais nul, et on regroupe :

  $$a\,z'' + (2a\,r_1 + b)\,z' + (a\,r_1^2 + b\,r_1 + c)\,z = 0$$

- [4] La dernière parenthèse est nulle, car $r_1$ est une racine. De plus, $r_1 + r_2 = -\dfrac{b}{a}$, donc :

  $$z'' = (r_2 - r_1)\,z'$$

- [4] C'est une équation du premier ordre en $z'$ : $z' = K\,e^{(r_2 - r_1)t}$.
- [4] Si $r_1 \neq r_2$, une primitive donne $z = C_1 + C_2\,e^{(r_2 - r_1)t}$.
- [1] Si $r_1 = r_2$, $z'$ est constante et $z = C_1 + C_2\,t$. On multiplie par $e^{r_1 t}$ :

  $$y = C_1 e^{r_1 t} + C_2 e^{r_2 t} \qquad \text{ou} \qquad y = (C_1 + C_2\,t)\,e^{r_1 t}$$

::::

**Le cas complexe.** Avec $r = \alpha \pm i\beta$, on garde les solutions réelles. $e^{i\beta t} = \cos\beta t + i\sin\beta t$ donne $y = e^{\alpha t}(A\cos\beta t + B\sin\beta t)$.

**Conclusion.** On retrouve les trois lignes du tableau. Si $t$ est en secondes, $r_1$, $r_2$, $\alpha$ et $\beta$ sont en s⁻¹.

**Source.** [*Équations différentielles*, Exo7, d'après Gilles Costantini, Guoting Chen et Abdellah Hanani, repris par Arnaud Bodin, partie sur le second ordre à coefficients constants](https://exo7.emath.fr/cours/ch_equadiff.pdf)

:::

**Ce que cela représente.**

- **Données.** Trois systèmes lancés de $y(0) = 1$ avec une vitesse nulle : $y'' + 5y' + 4y = 0$, $y'' + 4y' + 4y = 0$ et $y'' + 2y' + 10y = 0$.
- **Méthode.** On calcule chaque discriminant : $\Delta = 25 - 16 = 9$, puis $\Delta = 16 - 16 = 0$, puis $\Delta = 4 - 40 = -36$. Les racines sont $-1$ et $-4$, puis $-2$ (double), puis $-1 \pm 3i$.
- **Résultat.** Les solutions sont :

  $$y = \frac{4\,e^{-t} - e^{-4t}}{3} \qquad y = (1 + 2t)\,e^{-2t} \qquad y = e^{-t}\left(\cos 3t + \frac{1}{3}\sin 3t\right)$$

- **Interprétation.** La verte revient lentement sans passer sous l'axe ; la violette revient le plus vite sans dépasser. L'orange oscille, de pseudo-période $2\pi/3 \approx 2{,}09$, entre $\pm \frac{\sqrt{10}}{3}\,e^{-t} \approx \pm 1{,}054\,e^{-t}$.

![Second ordre, départ y(0) = 1 et vitesse nulle : Δ > 0, y = (4e^(−t) − e^(−4t))/3 (vert) ; Δ = 0, y = (1 + 2t) e^(−2t) (violet) ; Δ < 0, y = e^(−t)(cos 3t + ⅓ sin 3t) (orange) qui oscille dans l'enveloppe ± (√10/3) e^(−t) ≈ ± 1,054 e^(−t)](img/equadiff-regimes.svg)

Les deux constantes se fixent avec **deux** conditions initiales : la position de départ $y(0)$ et la vitesse de départ $y'(0)$.

Avec un second membre constant ($= d$), on ajoute la solution constante $y = d/c$ (l'équilibre), puis on applique les conditions initiales **à la somme**.

## Tableau des symboles

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $y_0$ | valeur au départ | pièce à 200 °C à la sortie du four |
| $y_\infty$ | valeur d'équilibre | vitesse de régime d'un moteur |
| $\tau$ | constante de temps | 0,5 s pour un démarrage |
| $\Delta$ | discriminant de l'équation caractéristique | signe négatif : la machine oscille |
| $\alpha$ | partie réelle : vitesse d'amortissement | $-8$ s⁻¹ pour une machine sur plots |
| $\beta$ | pulsation des oscillations | 18,33 rad/s |
| $m$, $c$, $k$ | masse, amortissement, raideur | 50 kg, 800 N·s/m, 20 000 N/m |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dérivée<br/>vitesse de variation"] --> E["Équations<br/>différentielles (BUT)"]
    X["Exponentielle<br/>(eᵏᵗ)′ = k·eᵏᵗ"] --> E
    S["Second degré<br/>signe de Δ"] --> E
    C["Complexes<br/>racines α ± iβ"] --> E
    E --> V["Vibrations<br/>suspensions"]
    E --> R["Régulation<br/>automatismes"]
```

Tout le fil 1 sert ici. L'exponentielle est la fonction dont la dérivée est proportionnelle à elle-même : c'est **la** solution du premier ordre. Le [second degré](fonctions-reference-second-degre.md) revient comme équation caractéristique, et son discriminant décide si la machine vibre. Quand $\Delta < 0$, les racines complexes (fil 3) donnent les oscillations.

Quand l'équation est trop compliquée pour une formule, on la résout pas à pas sur ordinateur (méthode d'Euler, fil 5) : c'est ce que font les logiciels de simulation.

# Exemple travaillé

**Démarrage d'un moteur.** Un moteur part de l'arrêt. Son couple accélère la charge, et les frottements la freinent d'autant plus qu'elle tourne vite. Sa vitesse $\omega$ (rad/s) vérifie

$$0{,}5\,\omega' + \omega = 150$$

**Étape 1, mettre sous la forme $y' + a\,y = b$.** On divise tout par 0,5 pour que $\omega'$ soit seul :

$$\omega' + 2\,\omega = 300$$

On lit $a = 2$ et $b = 300$.

**Étape 2, trouver l'équilibre et la constante de temps.** À l'équilibre, la vitesse ne change plus ($\omega' = 0$) :

$$\omega_\infty = \frac{300}{2} = 150 \text{ rad/s}$$

$$\tau = \frac{1}{2} = 0{,}5 \text{ s}$$

**Étape 3, écrire la solution** avec la condition initiale $\omega(0) = 0$ (le moteur part de l'arrêt) :

$$\omega(t) = 150 + (0 - 150)\,e^{-t/0{,}5}$$

$$\omega(t) = 150\,(1 - e^{-2t})$$

**Étape 4, lire la courbe** (dessin 2 ci-dessus). À $t = \tau = 0{,}5$ s :

$$\omega = 150\,(1 - e^{-1}) \approx 94{,}8 \text{ rad/s} \quad (63\ \%)$$

À $3\tau = 1{,}5$ s :

$$\omega = 150\,(1 - e^{-3}) \approx 142{,}5 \text{ rad/s} \quad (95\ \%)$$

On considère le démarrage terminé au bout de 1,5 s.

**Étape 5, vérifier** que la solution satisfait l'équation. On dérive, $\omega' = 300\,e^{-2t}$, puis on remplace :

$$0{,}5\,\omega' + \omega = 150\,e^{-2t} + 150 - 150\,e^{-2t} = 150 \;✓$$

Le même calcul pas à pas, par la méthode d'Euler (fil 5) : on avance de $h$ en suivant la pente que donne l'équation.

```python run
TIME_CONSTANT = 0.5  # τ, en s (coefficient de ω′)
FINAL_SPEED = 150.0  # ω∞, en rad/s
STEP = 0.05  # h, pas de temps en s
STEP_COUNT = 30  # 30 pas : jusqu'à 1,5 s
PRINT_EVERY = 10  # un affichage toutes les 0,5 s

speed = 0.0  # ω(0), en rad/s : le moteur part de l'arrêt
for step_number in range(1, STEP_COUNT + 1):
    slope = (FINAL_SPEED - speed) / TIME_CONSTANT  # ω′ tirée de l'équation
    speed = speed + STEP * slope
    if step_number % PRINT_EVERY == 0:
        time = step_number * STEP
        print(f"t = {time:.1f} s : ω ≈ {speed:.1f} rad/s".replace(".", ","))
```

Euler donne ≈ 97,7 rad/s à 0,5 s, au lieu de ≈ 94,8 : la méthode approche la courbe exacte, de mieux en mieux quand $h$ diminue.

![Courbe exacte ω(t) = 150 (1 − e^(−2t)) en bleu et les 33 points de la méthode d'Euler (pas 0,05 s, de 0 à 1,6 s) en orange : à 0,5 s, ≈ 94,8 rad/s pour la courbe exacte et ≈ 97,7 pour Euler ; les deux tendent vers 150](img/equadiff-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** La solution exacte $\omega(t) = 150\,(1 - e^{-2t})$.
- **Points orange.** Ceux du programme : au départ, la pente vaut $(150 - 0)/0{,}5 = 300$ rad/s², donc le premier point est à $0 + 0{,}05 \times 300 = 15$ rad/s.
- **Écart.** Chaque pas multiplie l'écart à l'équilibre par $1 - 0{,}05 \times 2 = 0{,}9$ ; à 0,5 s (10 pas) :

  $$\omega \approx 150\,(1 - 0{,}9^{10}) \approx 97{,}7 \text{ rad/s}$$

- **Comparaison.** La courbe exacte donne $150\,(1 - e^{-1}) \approx 94{,}8$, car $0{,}9^{10} \approx 0{,}349 < e^{-1} \approx 0{,}368$.
- **Interprétation.** Euler garde la pente du début de chaque pas alors que la vraie pente diminue : il va un peu trop haut, mais tend vers le même équilibre, 150 rad/s.

# Pièges classiques

> **Piège classique** : appliquer la condition initiale avant d'avoir la solution complète.
>
> - **Copie fautive.** « $\omega(0) = 0$ dans $C\,e^{-2t}$, donc $C = 0$ et $\omega(t) = 150$. »
> - **Diagnostic.** Le moteur tournerait à 150 rad/s dès le départ, alors qu'il est à l'arrêt.
> - **Correction.** On écrit d'abord $\omega(t) = 150 + C\,e^{-2t}$. Puis $\omega(0) = 0$ donne $C = -150$.

> **Piège n°2** : se tromper de signe.
>
> - **Copie fautive.** « $y' = -3y$, donc $y = C\,e^{3t}$. »
> - **Diagnostic.** Cette fonction grandit sans fin, alors que $y' = -3y$ fait diminuer une grandeur positive.
> - **Correction.** $y = C\,e^{-3t}$. On se demande d'abord si la grandeur doit se stabiliser.

> **Piège n°3** : confondre $\beta$ et la pulsation propre $\omega_0$.
>
> - **Copie fautive.** « Machine de 50 kg, $k = 20\,000$ N/m, $c = 800$ N·s/m : elle oscille à $\sqrt{k/m} = 20$ rad/s. »
> - **Diagnostic.** 20 rad/s est la pulsation **sans** amortisseur.
> - **Correction.** Avec l'amortisseur, on lit $\beta \approx 18{,}33$ rad/s dans les racines. $\beta$ est toujours plus petite que $\omega_0$.

> **Piège n°4** : lire la constante de temps sans mettre l'équation en forme.
>
> - **Copie fautive.** « $0{,}5\,\omega' + \omega = 150$, donc $a = 1$ et $\tau = 1$ s. »
> - **Diagnostic.** Le coefficient de $\omega'$ n'est pas 1.
> - **Correction.** On divise par 0,5 : $\omega' + 2\omega = 300$, donc $\tau = 1/2 = 0{,}5$ s.

> **Piège n°5** : croire que plus on amortit, plus vite on s'arrête.
>
> - **Copie fautive.** « Je serre l'amortisseur à fond : la machine reviendra au repos plus vite. »
> - **Diagnostic.** Au-delà du réglage critique, la plus petite racine se rapproche de 0 : le retour ralentit.
> - **Correction.** Le retour le plus rapide sans osciller est au réglage critique, $\Delta = 0$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Décharge d'un condensateur

**Difficulté : 1/5**

Un condensateur de filtrage se décharge dans une résistance. Sa tension vérifie $u' + 0{,}5\,u = 0$ ($t$ en s), avec $u(0) = 12$ V.

1. Donner $u(t)$ et la constante de temps $\tau$.
2. Calculer $u(2)$.
3. Au bout de combien de temps reste-t-il 5 % de la tension, soit 0,6 V ?

**Solution**

1. **Forme $y' + a\,y = 0$** avec $a = 0{,}5$ : $u(t) = 12\,e^{-t/2}$, et la constante de temps, inverse de $a$, vaut $\tau = 2$ s.

2. **Valeur.** $u(2) = 12\,e^{-1} \approx 4{,}41$ V.

3. **Seuil.** $12\,e^{-t/2} = 0{,}6$ donne $e^{-t/2} = 0{,}05$ :

   $$t = 2 \ln 20 \approx 5{,}99 \text{ s}$$

   Soit environ $3\tau$.

::: demonstration

**Données.** $u' + a\,u = 0$ avec $a = 0{,}5$ s⁻¹, et $u(0) = U_0 = 12$ V. On cherche aussi quand il reste la part $p = 0{,}05$.

**On cherche.** $u(t)$, $\tau$, $u(2)$ et l'instant $t_p$ où $u = p\,U_0$.

**Raisonnement.** Démonstration directe : solution du premier ordre, puis logarithme.

:::: calcul La décharge et le seuil
- [3] Les solutions sont $u(t) = C\,e^{-at}$, et $u(0) = C$ :

  $$u(t) = U_0\,e^{-t/\tau} \qquad \tau = \frac{1}{a}$$

- [4] On cherche $U_0\,e^{-t_p/\tau} = p\,U_0$. On divise par $U_0$, puis on applique $\ln$ :

  $$-\frac{t_p}{\tau} = \ln p$$

- [1] On multiplie par $-\tau$ :

  $$t_p = \tau\,\ln\frac{1}{p}$$

::::

**Application numérique.** $\tau = 1/0{,}5 = 2$ s, $u(2) = 12\,e^{-1} \approx 4{,}41$ V et $t_p = 2 \ln 20 \approx 5{,}99$ s.

**Conclusion.** $u(t) = 12\,e^{-t/2}$, en volts. Il reste 5 % de la tension au bout d'environ 6 s, soit trois constantes de temps.

:::

```python run
from math import exp, log

START_VOLTAGE = 12.0  # V
TIME_CONSTANT = 2.0  # s
RESIDUAL_SHARE = 0.05  # 5 %
EULER_STEP = 0.001  # s

voltage = START_VOLTAGE
for _ in range(round(2 / EULER_STEP)):
    voltage -= EULER_STEP * voltage / TIME_CONSTANT
formula = START_VOLTAGE * exp(-2 / TIME_CONSTANT)
text = f"u(2) : Euler {voltage:.3f} V ; formule {formula:.3f} V"
print(text.replace(".", ","))
text = f"5 % atteints à t = {TIME_CONSTANT * log(1 / RESIDUAL_SHARE):.2f} s"
print(text.replace(".", ","))
```

![La tension u(t) = 12 e^(−t/2), en V, pour t de 0 à 8 s, avec sa tangente en 0 ; 4,41 V à t = 2 s ; la ligne des 0,6 V (5 %) est atteinte à t = 2 ln 20 ≈ 5,99 s](img/equadiff-rc.svg)

**Sur le graphe.**

- **Tangente orange.** Elle part de 12 V avec la pente $-6$ V/s et coupe l'axe en $t = \tau = 2$ s.
- **Point violet.** À $t = \tau$, il reste $e^{-1} \approx 37$ % de la tension : 4,41 V.
- **Point vert.** À $t \approx 6$ s, soit $3\tau$, il reste 5 % : on considère alors le condensateur déchargé.
- **Interprétation.** La courbe ne touche jamais 0 : on fixe un seuil, et le logarithme donne le temps.

## Exercice 2 — Refroidissement d'une pièce

**Difficulté : 2/5**

Une pièce sort d'un four à 200 °C dans un atelier à 20 °C. Sa température vérifie $\theta' = -0{,}1\,(\theta - 20)$, $t$ en minutes.

1. Donner $\theta(t)$.
2. Au bout de combien de temps peut-on la manipuler (60 °C) ?

**Solution**

1. **Forme $y' + a\,y = b$.** On développe le second membre et on passe le terme en $\theta$ à gauche :

   $$\theta' + 0{,}1\,\theta = 2$$

   Équilibre et constante de temps :

   $$\theta_\infty = \frac{2}{0{,}1} = 20 \text{ °C} \qquad \tau = \frac{1}{0{,}1} = 10 \text{ min}$$

   L'équilibre est bien la température de l'atelier. Avec $\theta(0) = 200$, l'écart de départ vaut $200 - 20 = 180$ :

   $$\theta(t) = 20 + 180\,e^{-0{,}1\,t}$$

2. **Temps d'attente.** On isole l'exponentielle, puis on prend le logarithme :

   $$e^{-0{,}1\,t} = \frac{60 - 20}{180} = \frac{2}{9}$$

   On multiplie par $-10$ après avoir pris le logarithme :

   $$t = 10\,\ln\frac{9}{2} \approx 15{,}0 \text{ min}$$

   Vérification : $20 + 180\,e^{-1{,}504} \approx 20 + 180 \times 0{,}222 \approx 60$ °C ✓. Ordre de grandeur cohérent : un peu plus d'une constante de temps et demie, pour faire environ 78 % du chemin.

::: demonstration

**Données.** $\theta' = -k\,(\theta - \theta_a)$, avec $k = 0{,}1$ min⁻¹, $\theta_a = 20$ °C et $\theta(0) = \theta_0 = 200$ °C. Seuil : $\theta_s = 60$ °C.

**On cherche.** $\theta(t)$, puis l'instant $t_s$ où $\theta = \theta_s$.

**Raisonnement.** Démonstration directe : on étudie l'écart à la température de l'atelier, puis on prend le logarithme.

:::: calcul Le refroidissement et l'attente
- [3] On pose $u = \theta - \theta_a$, donc $u' = -k\,u$ et $u = u(0)\,e^{-kt}$ :

  $$\theta(t) = \theta_a + (\theta_0 - \theta_a)\,e^{-kt}$$

- [4] On veut $\theta(t_s) = \theta_s$, et on isole l'exponentielle :

  $$e^{-k\,t_s} = \frac{\theta_s - \theta_a}{\theta_0 - \theta_a}$$

- [1] On prend le logarithme, puis on divise par $-k$ :

  $$t_s = \frac{1}{k}\,\ln\frac{\theta_0 - \theta_a}{\theta_s - \theta_a}$$

::::

**Application numérique.** $t_s = 10\,\ln(180/40) = 10\,\ln 4{,}5 \approx 15{,}0$ min.

**Conclusion.** $\theta(t) = 20 + 180\,e^{-0{,}1t}$, en °C. La pièce passe à 60 °C au bout de 15 min environ, et continue de refroidir ensuite.

:::

```python run
from math import exp, log

ROOM_TEMPERATURE = 20.0  # °C
START_TEMPERATURE = 200.0  # °C
TARGET_TEMPERATURE = 60.0  # °C
RATE = 0.1  # k, par minute
STEP = 1e-4  # pas de temps de la méthode d'Euler, en min

time = 0.0
temperature = START_TEMPERATURE
while temperature > TARGET_TEMPERATURE:
    slope = -RATE * (temperature - ROOM_TEMPERATURE)  # θ′ tirée de l'équation
    temperature = temperature + STEP * slope
    time = time + STEP

start_gap = START_TEMPERATURE - ROOM_TEMPERATURE
target_gap = TARGET_TEMPERATURE - ROOM_TEMPERATURE
exact_time = log(start_gap / target_gap) / RATE  # t = 10 ln(9/2)
check = ROOM_TEMPERATURE + start_gap * exp(-RATE * exact_time)

print(f"Euler : 60 °C atteints à t ≈ {time:.1f} min".replace(".", ","))
print(f"formule : t = 10 ln(9/2) ≈ {exact_time:.1f} min".replace(".", ","))
print(f"vérification : θ({exact_time:.1f}) ≈ {check:.0f} °C".replace(".", ","))
```

![Courbe θ(t) = 20 + 180 e^(−0,1 t) de 0 à 50 min : part de 200 °C, passe à 60 °C en t ≈ 15 min et tend vers 20 °C ; la tangente au départ atteint 20 °C en t = 10 min](img/equadiff-graphe-ex1.svg)

**Sur le graphe.**

- **Départ.** La courbe part de $\theta(0) = 20 + 180 = 200$ °C et descend vers l'équilibre de 20 °C (pointillés gris), sans jamais l'atteindre.
- **Tangente orange.** Sa pente vaut $\theta'(0) = -0{,}1 \times (200 - 20) = -18$ °C/min : à cette vitesse, l'écart de 180 °C disparaîtrait en $180 / 18 = 10$ min $= \tau$.
- **Lecture.** La courbe croise la ligne violette de 60 °C en $t = 10\,\ln 4{,}5 \approx 15{,}0$ min, la réponse à la question 2.
- **Interprétation.** La vraie courbe ralentit, car l'écart à l'équilibre diminue.

## Exercice 3 — Second ordre, Δ < 0

**Difficulté : 3/5**

Résoudre $y'' + 4y' + 13y = 0$ avec $y(0) = 1$ et $y'(0) = 0$.

**Solution**

1. **Équation caractéristique.** On remplace $y''$ par $r^2$, $y'$ par $r$ et $y$ par 1 :

   $$r^2 + 4r + 13 = 0 \qquad \Delta = 16 - 52 = -36$$

   $\Delta < 0$ : racines complexes, régime oscillant.

   $$r = \frac{-4 \pm 6i}{2} = -2 \pm 3i$$

   On lit $\alpha = -2$ (l'amortissement) et $\beta = 3$ (la pulsation des oscillations).

2. **Forme des solutions.**

   $$y(t) = e^{-2t}\,(A\cos 3t + B\sin 3t)$$

3. **Conditions initiales.** En $t = 0$, $e^0 = 1$, $\cos 0 = 1$ et $\sin 0 = 0$, donc $y(0) = A = 1$.

   Pour la vitesse, on dérive le produit :

   $$y'(t) = e^{-2t}\big[(-2A + 3B)\cos 3t + (-2B - 3A)\sin 3t\big]$$

   En $t = 0$ : $y'(0) = -2A + 3B = 0$, donc $B = \frac{2}{3}$.

   $$y(t) = e^{-2t}\left(\cos 3t + \frac{2}{3}\sin 3t\right)$$

   Une oscillation de pulsation 3 (période $2\pi/3 \approx 2{,}1$) qui s'éteint comme $e^{-2t}$.

::: demonstration

**Données.** $y'' + 4y' + 13y = 0$, avec $y(0) = 1$ et $y'(0) = 0$.

**On cherche.** La solution qui vérifie ces deux conditions.

**Raisonnement.** Démonstration directe : l'équation caractéristique donne la forme, puis les conditions initiales fixent les constantes.

:::: calcul Les racines et les constantes
- [3] On résout $r^2 + 4r + 13 = 0$. Le discriminant vaut $16 - 52 = -36$, donc :

  $$r = \frac{-4 \pm 6i}{2} = -2 \pm 3i$$

- [4] Les solutions sont $y(t) = e^{-2t}(A\cos 3t + B\sin 3t)$. À $t = 0$, il reste $y(0) = A = 1$.
- [4] On dérive le produit et on prend $t = 0$ :

  $$y'(0) = -2A + 3B = 0$$

- [1] Avec $A = 1$, on trouve $B = \dfrac{2}{3}$ :

  $$y(t) = e^{-2t}\left(\cos 3t + \frac{2}{3}\sin 3t\right)$$

::::

**Conclusion.** La solution oscille à la pulsation 3 et s'éteint comme $e^{-2t}$. L'énoncé ne donne pas d'unité.

:::

```python run
from math import cos, exp, sin

STEP = 1e-4  # h, pour les dérivées approchées


def y(t):
    return exp(-2 * t) * (cos(3 * t) + 2 / 3 * sin(3 * t))


def first_derivative(t):
    return (y(t + STEP) - y(t - STEP)) / (2 * STEP)


def second_derivative(t):
    return (y(t + STEP) - 2 * y(t) + y(t - STEP)) / STEP**2


for t in (0.3, 1.0):
    residual = second_derivative(t) + 4 * first_derivative(t) + 13 * y(t)
    text = f"t = {t} : y'' + 4y' + 13y ≈ {abs(residual):.6f}"
    print(text.replace(".", ","))
print(f"y(0) = {y(0):.0f} ; y'(0) ≈ {abs(first_derivative(0)):.0f}")
```

![1. Courbe de y(t) = e^(−2t) (cos 3t + 2/3 sin 3t) de t = 0 à 3, entre les enveloppes ≈ ±1,2 e^(−2t), partant de 1 avec une tangente horizontale. 2. Zoom vertical × 9 : minimum ≈ −0,123 en t ≈ 1,05, maximum ≈ 0,015 en t ≈ 2,09](img/equadiff-graphe-ex2.svg)

**Sur le graphe.**

- **Départ.** À gauche, la courbe exacte part de $y(0) = 1$ avec une tangente horizontale, car $y'(0) = 0$.
- **Enveloppes.** Le terme entre parenthèses s'écrit $R\cos(3t - \varphi)$, d'où $|y(t)| \le R\,e^{-2t}$ avec :

  $$R = \sqrt{1^2 + \left(\frac{2}{3}\right)^2} = \sqrt{\frac{13}{9}} \approx 1{,}2$$

- **Zoom.** En une période, $2\pi/3 \approx 2{,}09$, le facteur $e^{-2t}$ tombe à 0,015 : l'oscillation est très vite écrasée : à droite, un zoom vertical (× 9) la montre.
- **Extremums.** $y'(t) = -\frac{13}{3}\,e^{-2t}\sin 3t$ s'annule pour $t = \pi/3 \approx 1{,}05$ (minimum, $y = -e^{-2\pi/3} \approx -0{,}123$) puis $t = 2\pi/3 \approx 2{,}09$ (maximum, $y = e^{-4\pi/3} \approx 0{,}015$).
- **Interprétation.** En une période, l'amplitude a été divisée par $e^{4\pi/3} \approx 66$.

## Exercice 4 — Second ordre, Δ > 0 : retour sans oscillation

**Difficulté : 3/5**

Le bras d'un robot, fortement amorti, revient à sa position de repos selon $y'' + 5y' + 6y = 0$, avec $y(0) = 1$ (écart initial) et $y'(0) = 0$ (lâché sans vitesse).

1. Résoudre l'équation caractéristique.
2. Donner la solution qui vérifie les conditions initiales.
3. Calculer $y(1)$. Le bras dépasse-t-il la position de repos ?

**Solution**

1. **Équation caractéristique.** $r^2 + 5r + 6 = 0$, $\Delta = 25 - 24 = 1 > 0$ : $r_1 = -2$ et $r_2 = -3$.

2. **Solution.** $y(t) = A\,e^{-2t} + B\,e^{-3t}$. Les conditions donnent $A + B = 1$ et $-2A - 3B = 0$, d'où $A = 3$ et $B = -2$ :

   $$y(t) = 3\,e^{-2t} - 2\,e^{-3t}$$

3. **Valeur.** $y(1) = 3\,e^{-2} - 2\,e^{-3} \approx 0{,}31$. On a $y(t) = e^{-3t}\,(3\,e^{t} - 2) > 0$, car $3\,e^{t} \ge 3 > 2$ : le bras ne dépasse jamais la position de repos.

::: demonstration

**Données.** $y'' + 5y' + 6y = 0$, avec $y(0) = 1$ et $y'(0) = 0$.

**On cherche.** La solution, la valeur $y(1)$ et le signe de $y$.

**Raisonnement.** Démonstration directe : deux racines réelles donnent deux exponentielles, puis un système donne les constantes.

:::: calcul Les racines et les constantes
- [3] On résout $r^2 + 5r + 6 = 0$. Le discriminant vaut $25 - 24 = 1$, et les racines sont $-2$ et $-3$ :

  $$y(t) = A\,e^{-2t} + B\,e^{-3t}$$

- [4] Les conditions initiales donnent $A + B = 1$ et $-2A - 3B = 0$.
- [4] On ajoute deux fois la première à la seconde : $-B = 2$, donc $B = -2$ et $A = 3$.
- [1] On remplace, puis on factorise pour lire le signe :

  $$y(t) = 3\,e^{-2t} - 2\,e^{-3t} = e^{-3t}\left(3\,e^{t} - 2\right)$$

::::

**Application numérique.** $y(1) = 3\,e^{-2} - 2\,e^{-3} \approx 0{,}406 - 0{,}100 \approx 0{,}31$.

**Conclusion.** Pour $t \ge 0$, $3\,e^{t} - 2 \ge 1$ : $y$ reste positive. Le bras revient sans dépasser le repos. Après 1 s, il reste 31 % de l'écart.

:::

```python run
from math import exp

STEP = 0.0001
DURATION = 1.0

position, speed = 1.0, 0.0
for _ in range(round(DURATION / STEP)):
    acceleration = -5 * speed - 6 * position
    speed += STEP * acceleration
    position += STEP * speed
formula = 3 * exp(-2) - 2 * exp(-3)
print(f"y(1) : Euler {position:.4f} ; formule {formula:.4f}".replace(".", ","))
times = [i / 100 for i in range(501)]
lowest = min(3 * exp(-2 * t) - 2 * exp(-3 * t) for t in times)
print(f"minimum sur [0 ; 5] : {lowest:.5f}, positif".replace(".", ","))
```

![La solution y(t) = 3 e^(−2t) − 2 e^(−3t) pour t de 0 à 3, avec en tirets 3 e^(−2t) : elle part de 1 avec une tangente horizontale et décroît vers 0 sans osciller ; y(1) ≈ 0,31](img/equadiff-aperiodique.svg)

**Sur le graphe.**

- **Départ.** La courbe part de 1 avec une tangente horizontale : c'est $y'(0) = 0$.
- **Tirets gris.** Le terme $3\,e^{-2t}$, le plus lent, finit par imposer sa forme ; $-2\,e^{-3t}$ s'éteint plus vite.
- **Point violet.** $(1 \,; 0{,}31)$ : au bout d'une seconde, il reste 31 % de l'écart.
- **Interprétation.** Aucune oscillation : avec $\Delta > 0$, l'amortissement est trop fort pour que le bras dépasse le repos.

## Exercice 5 — Erreur de traînage d'un axe asservi

**Difficulté : 4/5**

Un axe de machine suit une consigne qui avance à vitesse constante : $c(t) = 2t$ (mm, $t$ en s). L'asservissement corrige la position $x$ proportionnellement à l'écart : $x' = 2\,(c - x)$, avec $x(0) = 0$.

1. Écrire l'équation sous la forme $x' + 2x = 4t$, puis chercher une solution particulière de la forme $x_p(t) = \alpha t + \beta$.
2. En déduire $x(t)$.
3. Montrer que l'écart $c(t) - x(t)$ tend vers une limite, l'**erreur de traînage**. À partir de quand est-il à 1 % près de cette limite ?

**Solution**

1. **Solution particulière.** $x_p' + 2x_p = \alpha + 2\alpha t + 2\beta = 4t$ pour tout $t$ : $2\alpha = 4$ et $\alpha + 2\beta = 0$, donc $x_p(t) = 2t - 1$.

2. **Solution générale.** $x(t) = C\,e^{-2t} + 2t - 1$ ; $x(0) = 0$ donne $C = 1$ :

   $$x(t) = 2t - 1 + e^{-2t}$$

3. **Écart.** $c(t) - x(t) = 1 - e^{-2t}$, qui tend vers **1 mm**. Il est à 1 % près de 1 mm quand $e^{-2t} \le 0{,}01$, soit $t \ge \ln(100) / 2 \approx 2{,}30$ s.

::: demonstration

**Données.** $x' = g\,(c - x)$ avec $c(t) = v\,t$ et $x(0) = 0$. $g = 2$ s⁻¹ et $v = 2$ mm/s.

**On cherche.** Une solution particulière affine, $x(t)$, la limite de l'écart et l'instant où il est à 1 % près.

**Raisonnement.** Démonstration directe : on ajoute une solution particulière à la solution sans second membre, puis on fixe la constante.

:::: calcul La position de l'axe
- [3] On développe : $x' + g\,x = g\,v\,t$. On essaie $x_p = \alpha t + \beta$ :

  $$g\,\alpha\,t + (\alpha + g\,\beta) = g\,v\,t$$

- [4] Cette égalité vaut pour tout $t$, donc $\alpha = v$ et $\beta = -\dfrac{v}{g}$.
- [4] Sans second membre, les solutions sont $C\,e^{-gt}$. La condition $x(0) = 0$ donne $C = \dfrac{v}{g}$ :

  $$x(t) = v\,t - \frac{v}{g} + \frac{v}{g}\,e^{-gt}$$

- [1] L'écart entre la consigne et la position est :

  $$c(t) - x(t) = \frac{v}{g}\left(1 - e^{-gt}\right)$$

::::

**La limite.** $e^{-gt}$ tend vers 0, donc l'écart tend vers $\dfrac{v}{g}$. Il est à 1 % près quand $e^{-gt} \le 0{,}01$, soit $t \ge \dfrac{\ln 100}{g}$.

**Application numérique.** $v/g = 2/2 = 1$ mm et $(\ln 100)/2 \approx 2{,}30$ s. On a $x(t) = 2t - 1 + e^{-2t}$.

**Conclusion.** L'erreur de traînage vaut 1 mm. Elle est atteinte à 1 % près après 2,30 s.

:::

```python run
from math import exp, log

GAIN = 2  # par seconde
RAMP_SPEED = 2  # mm/s
STEP = 0.0001
CHECK_TIMES = (1, 2.303, 4)

position, time = 0.0, 0.0
results = {}
for target in CHECK_TIMES:
    while time < target - STEP / 2:
        position += STEP * GAIN * (RAMP_SPEED * time - position)
        time += STEP
    results[target] = RAMP_SPEED * target - position
for target, gap in results.items():
    exact_gap = RAMP_SPEED / GAIN * (1 - exp(-GAIN * target))
    text = f"t = {target} s : Euler {gap:.4f} mm ; formule {exact_gap:.4f} mm"
    print(text.replace(".", ","))
print(f"écart à 1 % près dès t = {log(100) / GAIN:.3f} s".replace(".", ","))
```

![La consigne c(t) = 2t et la position x(t) = 2t − 1 + e^(−2t), en mm, pour t de 0 à 4 s ; l'écart entre elles tend vers 1 mm ; il est à 1 % près de 1 mm dès t = ln 100 / 2 ≈ 2,30 s](img/equadiff-rampe.svg)

**Sur le graphe.**

- **Droite orange.** La consigne, qui avance de 2 mm par seconde.
- **Courbe bleue.** La position démarre lentement, puis devient parallèle à la consigne.
- **Trait violet.** L'écart vertical, presque égal à 1 mm dès la verticale verte de 2,30 s.
- **Interprétation.** Un asservissement proportionnel suit une rampe avec un retard constant : pour l'annuler, il faut un correcteur intégral.

## Exercice 6 — Régler l'amortisseur d'une machine

**Difficulté : 4/5**

Une machine à laver mal calée tremble longtemps après l'essorage. Pour une machine d'atelier, un amortisseur calme ce mouvement, à condition d'être bien réglé.

Une machine de 50 kg repose sur des plots élastiques de raideur $k = 20\,000$ N/m et sur un amortisseur réglable de coefficient $c$ (N·s/m). Après un choc, son déplacement vérifie

$$50\,x'' + c\,x' + 20\,000\,x = 0$$

![1. La machine de 50 kg repose sur un ressort de raideur k et un amortisseur c ; x est son déplacement vertical. 2. Après un choc : avec c = 800 elle oscille (pseudo-période ≈ 0,34 s), avec c = 2 000 elle revient au repos le plus vite sans osciller, avec c = 2 500 elle revient plus lentement](img/equadiff-amortisseur.svg)

1. Pour quelle valeur $c_c$ le régime est-il critique ?
2. Avec $c = 800$ : quel régime ? Donner la pseudo-période et dire de combien l'amplitude a diminué après une oscillation.
3. Avec $c = 2\,500$ : quel régime ? Pourquoi est-ce moins bien que le réglage critique ?

**Solution**

L'équation caractéristique est $50\,r^2 + c\,r + 20\,000 = 0$, et son discriminant dépend du réglage :

$$\Delta = c^2 - 4 \times 50 \times 20\,000 = c^2 - 4\,000\,000$$

1. **Réglage critique.** Le régime critique correspond à $\Delta = 0$ :

   $$c_c^2 = 4\,000\,000 \qquad c_c = 2\,000 \text{ N·s/m}$$

   La racine double vaut

   $$r = -\frac{2\,000}{2 \times 50} = -20$$

   La machine revient au repos comme $(1 + 20t)\,e^{-20t}$ : en 0,25 s, il ne reste qu'environ 4 % du choc (courbe verte).

2. **$c = 800$.**

   $$\Delta = 640\,000 - 4\,000\,000 = -3\,360\,000 < 0$$

   Régime **pseudo-périodique** : la machine oscille (courbe orange). Les racines :

   $$r = \frac{-800 \pm i\sqrt{3\,360\,000}}{100} \approx -8 \pm 18{,}33\,i$$

   La pulsation des oscillations est $\beta \approx 18{,}33$ rad/s, d'où la pseudo-période :

   $$T = \frac{2\pi}{18{,}33} \approx 0{,}343 \text{ s}$$

   Pendant une oscillation, l'enveloppe $e^{-8t}$ multiplie l'amplitude par

   $$e^{-8 \times 0{,}343} \approx 0{,}064$$

   Il reste environ **6 %** du choc après une oscillation.

3. **$c = 2\,500$.**

   $$\Delta = 6\,250\,000 - 4\,000\,000 = 2\,250\,000 \qquad \sqrt{\Delta} = 1\,500$$

   Régime **apériodique** : pas d'oscillation (courbe violette). Les racines :

   $$r_1 = \frac{-2\,500 + 1\,500}{100} = -10 \qquad r_2 = \frac{-2\,500 - 1\,500}{100} = -40$$

   Le terme en $e^{-40t}$ disparaît vite, mais il reste $e^{-10t}$, qui s'éteint **deux fois moins vite** que $e^{-20t}$ du réglage critique. Trop amortir **ralentit** le retour au repos : l'amortisseur freine si fort que la machine n'arrive plus à revenir.

   Le bon réglage est proche de $c_c$, souvent un peu en dessous ($c \approx 0{,}7\,c_c$) pour revenir vite avec un très léger dépassement.

**Sur le graphe.**

- **Données.** Dessin 2 : les solutions exactes, avec un déplacement de départ de 1 (en unités du choc) et une vitesse de départ nulle.
- **$c = 800$ (orange).** $x(t) \approx e^{-8t}\left(\cos 18{,}33\,t + \frac{8}{18{,}33}\sin 18{,}33\,t\right)$ passe sous l'axe : la machine dépasse sa position de repos, chaque oscillation dure ≈ 0,343 s.
- **$c = 2\,000$ (vert).** $x(t) = (1 + 20\,t)\,e^{-20t}$ descend sans passer sous l'axe : $x(0{,}25) = 6\,e^{-5} \approx 0{,}04$.
- **$c = 2\,500$ (violet).** $x(t) = (4\,e^{-10t} - e^{-40t})/3$ ne passe pas sous l'axe non plus, mais $x(0{,}25) \approx (4 \times 0{,}082 - 0)/3 \approx 0{,}11$, presque trois fois plus.
- **Interprétation.** Ce que disent les racines se voit : la verte est la plus rapide des courbes qui ne dépassent pas.

::: demonstration

**Données.** $m\,x'' + c\,x' + k\,x = 0$, avec $m = 50$ kg et $k = 20\,000$ N/m. $c$ vaut 800, puis 2 500 N·s/m.

**On cherche.** Le réglage critique $c_c$, puis le régime pour chaque valeur de $c$.

**Raisonnement.** Raisonnement par disjonction de cas : le signe du discriminant décide du régime.

:::: calcul Le discriminant et les racines
- [3] L'équation caractéristique est $m\,r^2 + c\,r + k = 0$ :

  $$\Delta = c^2 - 4\,m\,k$$

- [4] Le régime est critique pour $\Delta = 0$, avec $c$ positif :

  $$c_c = 2\sqrt{m\,k}$$

- [4] Si $c < c_c$, les racines sont complexes, $r = \alpha \pm i\beta$ :

  $$\alpha = -\frac{c}{2m} \qquad \beta = \frac{\sqrt{-\Delta}}{2m} \qquad T = \frac{2\pi}{\beta}$$

- [1] Si $c > c_c$, les racines sont réelles et négatives :

  $$r = \frac{-c \pm \sqrt{\Delta}}{2m}$$

::::

**Application numérique.** On remplace $m$, $k$ et $c$ :

- **Réglage critique.** $c_c = 2\sqrt{10^6} = 2\,000$ N·s/m, avec la racine double $-20$ s⁻¹.
- **$c = 800$.** $\alpha = -8$ s⁻¹, $\beta \approx 18{,}33$ rad/s, $T \approx 0{,}343$ s et $e^{-8T} \approx 0{,}064$.
- **$c = 2\,500$.** $\sqrt{\Delta} = 1\,500$, donc les racines sont $-10$ et $-40$ s⁻¹.

**Conclusion.** $c_c = 2\,000$ N·s/m. À 800, la machine oscille, et il reste 6 % du choc après 0,343 s. À 2 500, elle n'oscille pas, mais $e^{-10t}$ s'éteint moins vite que $e^{-20t}$.

:::

```python run
from math import exp, pi, sqrt

MASS = 50  # m, en kg
STIFFNESS = 20_000  # k, en N/m
DAMPINGS = (800, 2_000, 2_500)  # c, en N·s/m
TIME = 0.25  # s, instant de comparaison des réglages

for damping in DAMPINGS:
    delta = damping**2 - 4 * MASS * STIFFNESS
    real_part = -damping / (2 * MASS)
    if delta < 0:
        pulsation = sqrt(-delta) / (2 * MASS)  # β
        period = 2 * pi / pulsation  # pseudo-période T
        decay = exp(real_part * period)  # e^(−8T)
        text = f"c = {damping} : r ≈ {real_part:.0f} ± {pulsation:.2f} i"
        print(text.replace(".", ","))
        text = f"  T ≈ {period:.3f} s ; e^(-8T) ≈ {decay:.3f}"
        print(text.replace(".", ","))
    elif delta == 0:
        print(f"c = {damping} : Δ = 0, racine double r = {real_part:.0f}")
    else:
        half_gap = sqrt(delta) / (2 * MASS)
        roots = (real_part + half_gap, real_part - half_gap)
        print(f"c = {damping} : racines {roots[0]:.0f} et {roots[1]:.0f}")

critical = (1 + 20 * TIME) * exp(-20 * TIME)  # 6 e^(−5)
overdamped = (4 * exp(-10 * TIME) - exp(-40 * TIME)) / 3
text = f"x(0,25) : critique ≈ {critical:.2f}, apériodique ≈ {overdamped:.2f}"
print(text.replace(".", ","))
```

## Exercice 7 — Vibrations forcées par un balourd (exercice pivot : isoler une machine)

**Difficulté : 5/5**

Une roue de voiture mal équilibrée fait vibrer le volant. À l'atelier, un rotor mal équilibré, on dit qu'il a un **balourd**, secoue de même sa machine et le sol.

La machine a une masse de 50 kg. Ses plots ont une raideur $k = 20\,000$ N/m et son amortisseur est réglé à $c = 800$ N·s/m. Le balourd crée une force verticale $100 \cos(\omega t)$ (N), où $\omega$ est la vitesse de rotation en rad/s. Pour simplifier, on garde 100 N à toutes les vitesses ; en réalité, cette force grandit avec $\omega^2$.

Le déplacement vérifie

$$50\,x'' + 800\,x' + 20\,000\,x = 100\cos(\omega t)$$

![Machine de 50 kg avec un rotor à balourd qui tourne à ω rad/s et crée une force verticale de 100 N d'amplitude ; elle repose sur des plots de raideur k = 20 000 N/m et un amortisseur c = 800 N·s/m ; x est son déplacement vertical ; le sol reçoit la force transmise](img/equadiff-balourd.svg)

1. On cherche une solution particulière $x_p = \mathrm{Re}\left(X\,e^{i\omega t}\right)$, avec $X$ complexe. Montrer que $X = \dfrac{100}{20\,000 - 50\,\omega^2 + 800\,i\,\omega}$.
2. Calculer l'amplitude $\lvert X\rvert$ en mm pour $\omega = 20$ rad/s, puis pour la vitesse de service $\omega = 50$ rad/s.
3. Pourquoi peut-on ne garder que $x_p$ au bout de quelques secondes ?
4. La force transmise au sol vaut $k\,x + c\,x'$. Calculer son amplitude en service. Les plots isolent-ils le sol des vibrations ?

**Rappel.** Pour un complexe $z = a + i\,b$, le module vaut $\lvert z\rvert = \sqrt{a^2 + b^2}$, et le module d'un quotient est le quotient des modules. Avec $e^{i\theta} = \cos\theta + i\sin\theta$, on a $\mathrm{Re}\left(e^{i\omega t}\right) = \cos(\omega t)$, et la dérivée de $t \mapsto e^{i\omega t}$ est $t \mapsto i\omega\,e^{i\omega t}$ (voir le cours [Nombres complexes](../fil-3-trigonometrie/nombres-complexes.md)).

**Solution**

1. **Méthode complexe.** On résout $50\,z'' + 800\,z' + 20\,000\,z = 100\,e^{i\omega t}$ avec $z = X\,e^{i\omega t}$ : $z' = i\omega\,z$ et $z'' = -\omega^2 z$, donc $X\,(20\,000 - 50\,\omega^2 + 800\,i\,\omega) = 100$. Les coefficients étant réels, $x_p = \mathrm{Re}(z)$ vérifie l'équation réelle.

2. **Amplitudes.**

   $$\omega = 20 : \quad \lvert X\rvert = \frac{100}{\lvert 0 + 16\,000\,i\rvert} = 6{,}25 \text{ mm}$$

   $$\omega = 50 : \quad \lvert X\rvert = \frac{100}{\sqrt{105\,000^2 + 40\,000^2}} \approx 0{,}89 \text{ mm}$$

3. **Régime transitoire.** Les solutions de l'équation sans second membre sont pseudo-périodiques et décroissent comme $e^{-8t}$ (exercice 6) : après 1 s, elles sont divisées par près de 3 000.

4. **Force transmise.** $k\,x_p + c\,x_p' = \mathrm{Re}\left((k + i\,c\,\omega)\,X\,e^{i\omega t}\right)$, d'amplitude :

   $$\lvert 20\,000 + 40\,000\,i\rvert \times 0{,}000\,89 \approx 44\,721 \times 0{,}000\,89 \approx 40 \text{ N}$$

   **Le sol ne reçoit que 40 N pour 100 N de balourd : les plots isolent.**

::: demonstration

**Données.** $m\,x'' + c\,x' + k\,x = F\cos(\omega t)$, avec $m = 50$ kg, $c = 800$ N·s/m, $k = 20\,000$ N/m et $F = 100$ N. $\omega$ vaut 20, puis 50 rad/s.

**On cherche.** $X$ et son module, la durée du régime transitoire, puis l'amplitude de la force transmise au sol.

**Raisonnement.** Démonstration directe : on passe en complexe, où dériver revient à multiplier par $i\omega$.

:::: calcul L'amplitude du mouvement
- [3] On pose $z = X\,e^{i\omega t}$, donc $z' = i\omega\,z$ et $z'' = -\omega^2 z$ :

  $$\left(k - m\,\omega^2 + i\,c\,\omega\right) X\,e^{i\omega t} = F\,e^{i\omega t}$$

- [4] On divise par $e^{i\omega t}$, qui n'est jamais nul :

  $$X = \frac{F}{k - m\,\omega^2 + i\,c\,\omega}$$

- [4] $m$, $c$ et $k$ sont réels, donc la partie réelle de $z$ vérifie l'équation de départ. Son amplitude est $\lvert X\rvert$.
- [1] Le module d'un quotient est le quotient des modules :

  $$\lvert X\rvert = \frac{F}{\sqrt{(k - m\,\omega^2)^2 + (c\,\omega)^2}}$$

::::

**Le régime transitoire.** Les racines caractéristiques sont $-8 \pm 18{,}33\,i$ (exercice 6). Les solutions sans second membre s'éteignent donc comme $e^{-8t}$.

**La force transmise.** $k\,z + c\,z' = (k + i\,c\,\omega)\,z$. Son amplitude est $F_s = \lvert X\rvert\,\sqrt{k^2 + (c\,\omega)^2}$.

**Application numérique.** On remplace :

- **À 20 rad/s.** $k - m\,\omega^2 = 0$, donc $\lvert X\rvert = 100/16\,000 = 6{,}25$ mm.
- **À 50 rad/s.** $\lvert X\rvert = 100/\sqrt{105\,000^2 + 40\,000^2} \approx 0{,}89$ mm.
- **Transitoire.** Après 1 s, $e^{-8} \approx 0{,}0003$.
- **Force au sol.** $44\,721 \times 0{,}000\,890 \approx 39{,}8$ N à 50 rad/s.

**Conclusion.** L'amplitude vaut 6,25 mm à 20 rad/s et 0,89 mm à 50 rad/s. En service, le sol reçoit environ 40 N pour 100 N de balourd.

:::

```python run
from math import exp

MASS = 50  # kg
DAMPING = 800  # N·s/m
STIFFNESS = 20000  # N/m
FORCE = 100  # N
SPEEDS = (20, 50)  # rad/s
METERS_TO_MM = 1000


def amplitude(omega):
    denominator = complex(STIFFNESS - MASS * omega**2, DAMPING * omega)
    return FORCE / abs(denominator)


for omega in SPEEDS:
    text = (f"ω = {omega} rad/s : |X| = "
            f"{METERS_TO_MM * amplitude(omega):.3f} mm")
    print(text.replace(".", ","))
transmitted = abs(complex(STIFFNESS, DAMPING * 50)) * amplitude(50)
text = f"force transmise à 50 rad/s : {transmitted:.1f} N pour {FORCE} N"
print(text.replace(".", ","))
peak = max((amplitude(w / 100), w / 100) for w in range(1, 8001))
text = f"maximum : {METERS_TO_MM * peak[0]:.2f} mm à ω ≈ {peak[1]:.1f} rad/s"
print(text.replace(".", ","))
print(f"décroissance du transitoire après 1 s : facteur {exp(8):.0f}")
```

![L'amplitude |X(ω)| = 100 / |20 000 − 50 ω² + 800 i ω|, en mm, pour ω de 0 à 80 rad/s : 5 mm à ω = 0, maximum ≈ 6,82 mm vers ω ≈ 16,5 rad/s, 6,25 mm à ω₀ = 20 rad/s, puis 0,89 mm à la vitesse de service ω = 50 rad/s](img/equadiff-balourd-graphe.svg)

**Sur le graphe.**

- **À vitesse nulle.** $\lvert X\rvert$ vaut 100 N divisés par 20 000 N/m, soit 5 mm : c'est l'écrasement statique sous 100 N.
- **Bosse.** Le maximum, 6,82 mm, est un peu avant $\omega_0 = 20$ rad/s, à cause de l'amortissement ; en $\omega_0$, l'amplitude vaut encore 6,25 mm.
- **Point violet.** À 50 rad/s, l'amplitude retombe à 0,89 mm.
- **Interprétation.** Il faut traverser vite la zone de 10 à 30 rad/s au démarrage et tourner bien au-dessus : là, les plots filtrent.

**Décision : on garde les plots et l'amortisseur à 800 N·s/m, pour une vitesse de service de 50 rad/s. On programme une montée en vitesse rapide, pour franchir vite la zone de 10 à 30 rad/s.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Rachid affirme : « Après une constante de temps, le moteur a atteint sa vitesse finale. » Vrai ou faux ? Dites pourquoi.
2. Écrivez la solution de $\boldsymbol{y' + a\,y = b}$ qui part de $y_0$.
3. On étudie $\boldsymbol{y'' + 6y' + 5y = 0}$.
   - **Question a.** Quelles sont les racines de l'équation caractéristique ?
   - **Question b.** Le système oscille-t-il ?
4. Pour $\boldsymbol{y' + 4y = 20}$, donnez l'équilibre et la constante de temps ($t$ en secondes).
5. Cette question vient du cours sur les fonctions de plusieurs variables. Pour $\boldsymbol{f(x, y) = x^2 y}$, calculez $\partial f / \partial x$ au point $(1 \,; 3)$.

**Solution**

1. **Faux.** Après $\tau$, il a fait 63 % du chemin. Il faut $3\tau$ pour en faire 95 %. À revoir : [Le premier ordre](#le-premier-ordre-rejoindre-un-equilibre).
2. **$\boldsymbol{y(t) = \frac{b}{a} + \left(y_0 - \frac{b}{a}\right)e^{-at}}$.** À revoir : [Les formules](#les-formules).
3. **On calcule le discriminant : $\boldsymbol{36 - 20 = 16}$.** À revoir : [Trois façons de revenir au repos](#trois-facons-de-revenir-au-repos).
   - **Réponse a.** $\boldsymbol{-1}$ et $\boldsymbol{-5}$.
   - **Réponse b.** Non : le discriminant est positif, le régime est apériodique.
4. **Équilibre 5, constante de temps 0,25 s.** On calcule $\frac{20}{4}$ et $\frac{1}{4}$. À revoir : [Les formules](#les-formules).
5. **6.** On gèle $y$ : $\boldsymbol{2xy = 2 \times 1 \times 3}$. À revoir : [fonctions de plusieurs variables](fonctions-plusieurs-variables.md).

## L'essentiel

- Premier ordre, la grandeur rejoint sa valeur finale :
  - $\boldsymbol{y' + a\,y = b}$
  - $\boldsymbol{y(t) = y_\infty + (y_0 - y_\infty)\,e^{-t/\tau}}$
  - $\boldsymbol{y_\infty = b/a \qquad \tau = 1/a}$
- La constante de temps $\tau$ se lit sur la courbe : 63 % du chemin en $\tau$, 95 % en $3\tau$.
- Second ordre, on passe par l'équation caractéristique :
  - $\boldsymbol{a\,y'' + b\,y' + c\,y = 0}$
  - $\boldsymbol{a\,r^2 + b\,r + c = 0}$
- Trois régimes selon $\Delta$ :
  - $\boldsymbol{\Delta > 0}$ : apériodique, retour lent.
  - $\boldsymbol{\Delta = 0}$ : critique, retour le plus rapide sans osciller.
  - $\boldsymbol{\Delta < 0}$ : oscillations amorties $\boldsymbol{e^{\alpha t}(A\cos\beta t + B\sin\beta t)}$.
- La condition initiale choisit la bonne courbe, et s'applique à la solution complète.
- Image mentale : la machine qui revient au repos après un choc, en oscillant ou non.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Résoudre $y' + ay = 0$ | $y = C\,e^{-at}$, $\tau = \frac{1}{a}$ | Exercice 1 |
| Résoudre $y' + ay = b$ | $y_\infty = b/a$, $\tau = 1/a$, puis $y_0$ | Exemple travaillé |
| Temps pour atteindre une valeur | isoler $e^{-t/\tau}$, puis $\ln$ | Exercices 1 et 2 |
| Résoudre un second ordre | équation caractéristique, signe de $\Delta$ | Exercices 3 et 4 |
| Second membre affine | solution particulière $\alpha t + \beta$ | Exercice 5 |
| Régler un amortissement | $\Delta = 0$ donne $c_c$ | Exercice 6 |
| Second membre sinusoïdal | $x_p = \mathrm{Re}\left(X e^{i\omega t}\right)$, $X = \frac{F}{k - m\omega^2 + i c \omega}$ | Exercice 7 |
| Approcher une solution | méthode d'Euler, pas $h$ | Exemple travaillé |

# Ressources et liens

## Sources du cours

- [*Équations différentielles*, Exo7, d'après Gilles Costantini, Guoting Chen et Abdellah Hanani, repris par Arnaud Bodin](https://exo7.emath.fr/cours/ch_equadiff.pdf) : premier ordre, second ordre à coefficients constants, solutions particulières.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Équations différentielles : tout le cours en vidéo](https://youtu.be/qHF5kiDFkW8)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Résoudre une équation y′ = ay + b](https://youtu.be/F_LQLZ8rUhg)
- [Yvan Monka — Équations différentielles (Terminale)](https://www.youtube.com/results?search_query=yvan+monka+%C3%A9quations+diff%C3%A9rentielles)
- [YouTube — équations différentielles du second ordre, cours](https://www.youtube.com/results?search_query=%C3%A9quation+diff%C3%A9rentielle+second+ordre+coefficients+constants+cours)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
