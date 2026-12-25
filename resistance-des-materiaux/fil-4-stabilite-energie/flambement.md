---
id: Timmy-RDM-STB-FLAM-001
titre: Flambement des poutres comprimées
niveau: avance
classe: BAC+3
tags: [but-gmp, R3.02, flambement, charge critique d'Euler, longueur de flambement, rayon de giration, élancement, Eurocode 3, poteau]
metiers: [Conception mécanique et calcul]
ordre: 1
resume: Une poutre longue et fine, trop comprimée, fléchit d'un coup sur le côté. C'est le flambement. Ce cours démontre la charge critique d'Euler, règle la longueur de flambement selon les appuis et dit jusqu'où la formule est valable. Il l'applique au poteau d'une potence, à une barre de treillis et à une tige de vérin, puis présente la vérification de l'Eurocode 3.
---

> **Fil rouge 4 (stabilité, hyperstatisme et énergie)** · **Vient de** : [traction et compression](../fil-1-bases/traction-compression.md), [flexion composée et flexion déviée](../fil-3-composees/flexion-traction-deviee.md) (le poteau de la potence), [déformée et flèche](../fil-2-flexion/deformee-fleche.md) (l'équation de la déformée) · outil mathématique : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) (second ordre) · **Sert à** : [treillis plans](treillis-plans.md) (barres comprimées), [énergie, Castigliano et Ménabréa](energie-castigliano-menabrea.md) (bras comprimé par un tirant)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.02 « Dimensionnement des structures », point « Dimensionner au flambement en approfondissement »

**À la fin de ce cours, vous saurez :**

- reconnaître une pièce qui risque de flamber, et trouver sa longueur de flambement (exercices 1 et 2) ;
- calculer la charge critique d'Euler et vérifier que la formule s'applique (exercices 1 à 3) ;
- choisir la section d'une barre ou d'une tige comprimée (exercices 3, 4 et 7) ;
- prévoir le flambement d'une barre bloquée qui chauffe (exercice 5) ;
- vérifier un poteau avec l'Eurocode 3 (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Résister ou rester stable

Posez une règle en plastique debout sur la table et appuyez sur le bout avec un doigt. Elle ne s'écrase pas : d'un coup, elle se courbe sur le côté. Une cale courte en acier, elle, ne bouge pas tant que la contrainte reste sous la limite élastique.

Jusqu'ici, au cours de [traction et compression](../fil-1-bases/traction-compression.md), on vérifiait la **résistance** : $|\sigma| = P/S \leq R_{pe}$. Pour une pièce comprimée **élancée** (longue et fine), un autre phénomène arrive bien avant : le **flambement**.

Le **flambement** est la perte de **stabilité** d'une poutre comprimée. Au-delà d'une charge appelée **charge critique** $P_{cr}$, la forme droite n'est plus une position d'équilibre stable. La poutre fléchit brusquement sur le côté.

![Résistance ou instabilité : 1. une cale courte comprimée par P reste droite et cède quand P/S atteint R_e (écrasement) ; 2. un poteau élancé articulé à ses deux bouts reste droit (tirets) puis, quand P atteint la charge critique P_cr, fléchit d'un coup sur le côté en demi-sinusoïde, alors que P/S est encore loin de R_e](img/flb-instabilite.svg)

::: facile
Une pièce courte comprimée s'écrase si on appuie trop.
Une pièce longue et fine réagit autrement.
Elle se courbe d'un coup sur le côté.
C'est le **flambement**.
La charge qui le déclenche s'appelle la **charge critique**.
:::

## Ce qui fait flamber : longueur, appuis et section

Trois choses fixent la charge critique, et la résistance du matériau $R_e$ n'en fait pas partie :

- la **raideur du matériau**, le module d'Young $E$ ;
- la **forme de la section**, par son plus petit moment quadratique $I$ : la poutre flambe du côté où elle plie le plus facilement ;
- la **longueur** et la façon dont les bouts sont tenus : c'est la **longueur de flambement** $L_f$.

Un acier à haute limite élastique ne flambe donc pas plus tard qu'un acier doux de même section : leur module $E$ est le même. Pour retarder le flambement, on éloigne la matière du centre (un tube plutôt qu'un rond plein) ou l'on raccourcit la longueur libre.

::: facile
3 choses comptent : le matériau, la section, la longueur.
Le matériau compte par sa raideur $E$, pas par sa résistance.
La poutre plie du côté le plus faible.
Plus elle est longue, plus elle flambe tôt.
:::

## Le poteau de la potence

Le poteau de la potence d'atelier, un tube 150 × 150 × 8 de 3 m retenu au cours de [flexion composée](../fil-3-composees/flexion-traction-deviee.md), est encastré dans le sol et libre en tête. Il porte le bras, donc il est comprimé : il faut vérifier qu'il ne flambe pas.

On va voir que sa charge critique, environ 858 kN, est 175 fois la charge du palan. Pour un poteau aussi trapu, c'est la flexion qui dimensionne. Pour une barre fine de treillis, au contraire, le flambement décide de tout.

```mermaid
flowchart TB
    A["Poutre comprimée<br/>par P"] --> B["Équation<br/>E I y″ = −P y"]
    B --> C["Charge critique<br/>Pcr = π² E I / Lf²"]
    D["Appuis :<br/>longueur Lf"] --> C
    C --> E["Élancement<br/>λ = Lf / i"]
    E --> F["λ ≥ λlim :<br/>Euler"]
    E --> G["λ < λlim :<br/>résistance, Eurocode"]
```

> **À retenir** : une poutre comprimée élancée **flambe** pour $P = P_{cr} = \pi^2 E I / L_f^2$. La charge critique dépend de $E$, de $I$ et de la longueur de flambement, pas de $R_e$.

::: facile
Le poteau de la potence est comprimé : on vérifie sa stabilité.
Il est gros et court : il est très loin de flamber.
Une barre fine de treillis, elle, peut flamber.
:::

# Les formules

## L'équation de la poutre comprimée

On étudie le cas de référence : une poutre droite de longueur $L$, **articulée** en $A$ ($x = 0$) et posée sur un **appui simple** en $B$ ($x = L$). Deux forces opposées d'intensité $P > 0$ la compriment. L'effort normal vaut $N = -P$. On cherche s'il existe une position d'équilibre **fléchie**, de déformée $y(x)$.

Contrairement aux cours précédents, on écrit l'équilibre sur la poutre **déformée** : c'est le petit déplacement $y$ qui crée le moment.

$$E\,I\,y''(x) + P\,y(x) = 0$$

**Ce que cela représente.**

- **Données.** La force $P$, le module $E$ et le plus petit moment quadratique $I$ de la section.
- **Méthode.** Le moment fléchissant vaut $M_{fz}(x) = -P\,y(x)$, et la [déformée](../fil-2-flexion/deformee-fleche.md) s'écrit $E\,I\,y'' = M_{fz}$.
- **Résultat.** $E\,I\,y'' = -P\,y$ : une équation différentielle linéaire du second ordre, à coefficients constants.
- **Interprétation.** Plus la poutre s'écarte, plus le moment grandit : la flexion entretient la flexion.

![Poutre bi-articulée comprimée, dessinée couchée (x le long de la poutre, y vers le haut) : 1. articulation en A, appui simple en B, force P en B qui pousse vers A et réaction P en A qui pousse vers B (sens réels), déformée y(x) en demi-sinusoïde très agrandie ; 2. partie I isolée de A à la coupure en G : en A la force P vers la droite, en G l'effort normal N = −P (sens réel, vers A) et le moment M_fz = −P y (arc horaire, sens réel, de valeur P y)](img/flb-biarticulee.svg)

Sur le dessin 2, les deux actions en $G$ sont tracées dans leur **sens réel**. Pour $y > 0$, $M_{fz} = -P\,y$ est négatif : l'arc tourne dans le sens horaire, opposé au sens positif autour de $\vec{z}$ (vers le lecteur).

::: demonstration L'équation de la poutre comprimée

**Données.** Poutre bi-articulée de longueur $L$, section de moment quadratique $I$, module $E$ ; force de compression $P > 0$ ; déformée $y(x)$.

**On cherche.** L'équation que vérifie la déformée.

**Raisonnement.** Démonstration directe : on écrit le torseur de cohésion sur la poutre déformée, puis la loi de la déformée.

:::: calcul Du torseur de cohésion à l'équation
- [3] On isole la partie I, de $A$ à la coupure en $G(x\,;\,y)$. Elle reçoit en $A$ la seule force $P\,\vec{x}$. Aucune charge n'est transversale, donc les appuis ne portent pas d'effort transversal.
- [4] Moment en $G$ de cette force, avec $\overrightarrow{GA} = -x\,\vec{x} - y\,\vec{y}$ :

  $$\overrightarrow{GA} \wedge P\,\vec{x} = -y\,P\,(\vec{y} \wedge \vec{x}) = P\,y\,\vec{z}$$

- [3] Le torseur de cohésion est l'opposé des actions extérieures sur I, d'où :

  $$N = -P \qquad M_{fz}(x) = -P\,y(x)$$

- [1] La loi de la déformée, $E\,I\,y'' = M_{fz}$, donne :

  $$E\,I\,y''(x) + P\,y(x) = 0$$

::::

**Conclusion.** L'équation est linéaire, sans second membre. Ses termes sont des moments, en N·mm avec les unités du cours.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Stabilité d'une poutre en compression », p. 66 et 67](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) ; le cours cité obtient la même équation, dérivée deux fois.

:::

## La charge critique d'Euler

La charge trouvée s'appelle la **charge critique d'Euler**, du nom du mathématicien suisse qui l'a établie en 1744. Pour la poutre bi-articulée :

$$P_{cr} = \frac{\pi^2\,E\,I}{L^2}$$

::: demonstration La charge critique d'Euler

**Données.** L'équation $E\,I\,y'' + P\,y = 0$ et les deux appuis : $y(0) = 0$ et $y(L) = 0$.

**On cherche.** Les valeurs de $P$ pour lesquelles une déformée non nulle est possible.

**Raisonnement.** Démonstration directe : on résout l'équation, puis on impose les conditions aux appuis.

:::: calcul Charge critique d'une poutre bi-articulée
- [4] On divise par $E\,I > 0$ et l'on pose $k^2 = P/(E\,I)$, avec $k > 0$ :

  $$y''(x) + k^2\,y(x) = 0$$

- [4] L'équation caractéristique $r^2 + k^2 = 0$ n'a pas de racine réelle. Le cours d'[équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) donne les solutions :

  $$y(x) = A\cos(k\,x) + B\sin(k\,x)$$

- [3] Appui en $A$ : $y(0) = 0$. Or $\cos 0 = 1$ et $\sin 0 = 0$, donc $A = 0$.
- [3] Appui en $B$ : $y(L) = 0$, donc :

  $$B\sin(k\,L) = 0$$

- [4] Si $B = 0$, la poutre reste droite. Une déformée non nulle demande $\sin(k\,L) = 0$, soit $k\,L = n\,\pi$ avec $n$ entier, $n \geq 1$ car $k > 0$.
- [4] On élève au carré et l'on remplace $k^2$ par $P/(E\,I)$ :

  $$\frac{P}{E\,I} = \frac{n^2\pi^2}{L^2}$$

- [4] Quand $P$ augmente, la première charge rencontrée est celle de $n = 1$.
- [1] Résultat :

  $$P_{cr} = \frac{\pi^2\,E\,I}{L^2} \qquad y(x) = B\sin\left(\frac{\pi\,x}{L}\right)$$

::::

**Conclusion.** $P_{cr}$ est en newtons, avec $E$ en MPa, $I$ en mm⁴ et $L$ en mm. La déformée est une demi-sinusoïde. Son amplitude $B$ reste inconnue dans cette théorie linéaire.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Colonne rotule-rotule », p. 67 et 68](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

**Ce que cela représente.**

- **Données.** Tube 150 × 150 × 8, $I = 1\,490 \times 10^4$ mm⁴, $E = 210\,000$ MPa, longueur $L = 6\,000$ mm entre articulations.
- **Méthode.** $P_{cr} = \pi^2 \times 210\,000 \times 1\,490 \times 10^4 / 6\,000^2$.
- **Résultat.** $P_{cr} \approx 857\,833$ N, soit 857,8 kN.
- **Interprétation.** $L$ est au carré : une poutre 2 fois plus longue flambe sous une charge 4 fois plus petite.

$I$ est le **plus petit** des deux moments quadratiques de la section, $I_{Gy}$ ou $I_{Gz}$ : la poutre flambe autour de l'axe où elle est la plus souple. Pour le tube carré, les deux sont égaux.

## La longueur de flambement selon les appuis

Les appuis changent la forme de la déformée. On se ramène au cas bi-articulé avec la **longueur de flambement** $L_f$, la longueur de la demi-sinusoïde. C'est la distance entre deux points d'inflexion de la déformée (là où le moment est nul).

$$P_{cr} = \frac{\pi^2\,E\,I}{L_f^2}$$

| Appuis du poteau de longueur $L$ | Forme de la déformée | Longueur de flambement |
|---|---|---|
| encastré en pied, libre en tête | quart de sinusoïde | $L_f = 2\,L$ |
| articulé aux deux bouts | demi-sinusoïde | $L_f = L$ |
| encastré en pied, articulé en tête | inflexion à 0,3 L du pied | $L_f \approx 0{,}7\,L$ |
| encastré aux deux bouts (tête guidée) | inflexions à 0,25 L et 0,75 L | $L_f = 0{,}5\,L$ |

**Ce que cela représente.**

- **Données.** Le poteau de la potence, $L = 3$ m, encastré en pied et libre en tête.
- **Méthode.** Son image symétrique sous le sol complète un quart d'onde en demi-onde (démonstration ci-dessous) : $L_f = 2\,L$.
- **Résultat.** $L_f = 2 \times 3 = 6$ m.
- **Interprétation.** Le poteau libre en tête flambe comme une poutre bi-articulée deux fois plus longue : sa charge critique est 4 fois plus petite.

![Longueur de flambement L_f selon les appuis d'un poteau de longueur L comprimé par P, déformées exactes du premier mode, amplitude agrandie : 1. encastré en pied, libre en tête, quart d'onde, L_f = 2 L ; 2. articulé aux deux bouts, L_f = L ; 3. encastré en pied, articulé en tête, point d'inflexion à 0,3 L du pied, L_f ≈ 0,7 L ; 4. encastré aux deux bouts, tête guidée, points d'inflexion à 0,25 L et 0,75 L, L_f = 0,5 L](img/flb-longueurs.svg)

Le cas du poteau de la potence, encastré en pied et libre en tête, se démontre comme le cas bi-articulé. On écrit la déformée et l'on cherche quand elle peut être non nulle. La démonstration confirme l'argument de l'image symétrique.

::: demonstration Le poteau encastré-libre

**Données.** Poteau de longueur $L$, de moment quadratique $I$, de module $E$, encastré en $O$ ($x = 0$) et libre en tête $B$ ($x = L$). On le couche pour le calcul : $\vec{x}$ va du pied vers la tête, $\vec{y}$ est transversal. En tête agit la force $-P\,\vec{x}$, avec $P > 0$ ; la tête s'écarte de $\delta = y(L)$.

**On cherche.** La plus petite charge $P$ pour laquelle une déformée non nulle existe, puis la longueur de flambement $L_f$.

**Raisonnement.** Démonstration directe : on écrit le torseur de cohésion sur la poutre déformée, puis la loi de la déformée, et l'on résout l'équation différentielle avec les conditions de l'encastrement.

:::: calcul Charge critique du poteau encastré-libre
- [3] On isole la partie II, de la coupure en $G(x\,;\,y)$ jusqu'à la tête $B(L\,;\,\delta)$. La seule action extérieure sur II est la force $-P\,\vec{x}$ en $B$.
- [4] Moment en $G$ de cette force, avec $\overrightarrow{GB} = (L - x)\,\vec{x} + (\delta - y)\,\vec{y}$, $\vec{x} \wedge \vec{x} = \vec{0}$ et $\vec{y} \wedge \vec{x} = -\vec{z}$ :

  $$\overrightarrow{GB} \wedge (-P\,\vec{x}) = -P\,(\delta - y)\,(\vec{y} \wedge \vec{x}) = P\,(\delta - y)\,\vec{z}$$

- [3] Le torseur de cohésion est égal aux actions extérieures sur II, d'où :

  $$M_{fz}(x) = P\,\big(\delta - y(x)\big)$$

- [3] La loi de la déformée, $E\,I\,y'' = M_{fz}$, divisée par $E\,I > 0$, avec $k^2 = P/(E\,I)$ et $k > 0$, donne :

  $$y''(x) + k^2\,y(x) = k^2\,\delta$$

- [4] Le second membre $k^2\,\delta$ est constant : la fonction constante $y_p(x) = \delta$ est une solution particulière, car $y_p'' = 0$ et $0 + k^2\,\delta = k^2\,\delta$.
- [4] On lui ajoute les solutions de l'équation sans second membre, $A\cos(k\,x) + B\sin(k\,x)$, trouvées pour la poutre bi-articulée :

  $$y(x) = A\cos(k\,x) + B\sin(k\,x) + \delta$$

- [3] L'encastrement empêche le déplacement en $O$ : $y(0) = 0$ ; or $\cos 0 = 1$ et $\sin 0 = 0$, donc $A + \delta = 0$, soit $A = -\delta$.
- [4] On dérive, par la règle $\big(\cos(k\,x)\big)' = -k\sin(k\,x)$ et $\big(\sin(k\,x)\big)' = k\cos(k\,x)$ :

  $$y'(x) = -A\,k\sin(k\,x) + B\,k\cos(k\,x)$$

- [3] L'encastrement empêche aussi la rotation en $O$ : $y'(0) = B\,k = 0$ ; comme $k > 0$, $B = 0$.
- [4] Il reste $y(x) = \delta\,\big(1 - \cos(k\,x)\big)$. En tête, $y(L) = \delta$ :

  $$\delta\,\big(1 - \cos(k\,L)\big) = \delta$$

- [4] On retranche $\delta$ aux deux membres : $-\delta\cos(k\,L) = 0$. Une déformée non nulle demande $\delta \neq 0$, donc $\cos(k\,L) = 0$, soit $k\,L = \pi/2 + n\,\pi$ avec $n$ entier ; comme $k\,L > 0$, la plus petite valeur positive est $k\,L = \pi/2$.
- [3] On élève au carré et l'on remplace $k^2 = P/(E\,I)$ :

  $$\frac{P}{E\,I} = \frac{\pi^2}{4\,L^2}$$

- [1] Résultat :

  $$P_{cr} = \frac{\pi^2\,E\,I}{(2\,L)^2} \qquad L_f = 2\,L \qquad y(x) = \delta\left(1 - \cos\frac{\pi\,x}{2\,L}\right)$$

::::

**Conclusion.** Le poteau encastré-libre flambe sous $P_{cr} = \pi^2 E I/(2L)^2$, en N : c'est la formule de la poutre bi-articulée avec $L_f = 2\,L$. Sa déformée est un quart d'onde, la moitié de la demi-sinusoïde de longueur $2\,L$.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Colonne encastrée-libre », p. 68 et 69](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

Les deux derniers cas du tableau se traitent de la même façon.

::: demonstration Les poteaux encastré-articulé et encastré-encastré

**Données.** Le même poteau, encastré en $O$. Sa tête ne peut plus s'écarter : $y(L) = 0$. L'appui de tête exerce une force transversale $H$, inconnue. On garde $k^2 = P/(E\,I)$.

**On cherche.** La longueur de flambement dans les deux cas.

**Raisonnement.** Démonstration directe : on ajoute $H$, ou le moment de tête, à l'équation de la déformée, puis on impose les appuis.

:::: calcul Tête articulée, puis tête encastrée et guidée
- [3] Tête articulée. Sur la partie II, la force $-P\,\vec{x}$ en $B$ donne le moment $-P\,y$ et la force $H$ donne $H\,(L - x)$ :

  $$E\,I\,y'' = -P\,y + H\,(L - x)$$

- [4] Une solution particulière est $H\,(L - x)/P$, affine en $x$. La solution générale est donc :

  $$y(x) = A\cos(k\,x) + B\sin(k\,x) + \frac{H}{P}\,(L - x)$$

- [3] En $O$, $y(0) = 0$ donne $A = -H\,L/P$, et $y'(0) = 0$ donne $B = H/(P\,k)$.
- [3] En tête, $y(L) = 0$. On divise par $H/P$, non nul, puis par $\cos(k\,L)$ :

  $$\tan(k\,L) = k\,L$$

- [4] La plus petite solution positive est $k\,L \approx 4{,}493$ (calcul ci-dessous). D'où $L_f = \pi/k \approx 0{,}699\,L$.
- [3] Tête encastrée et guidée. Par symétrie, $H = 0$ et la tête exerce un moment $M_0$. Avec $y(0) = 0$ et $y'(0) = 0$ :

  $$E\,I\,y'' = -P\,y + M_0 \qquad y(x) = \frac{M_0}{P}\,\big(1 - \cos(k\,x)\big)$$

- [4] $y(L) = 0$ donne $\cos(k\,L) = 1$, soit $k\,L = 2\pi$ pour la plus petite valeur positive. D'où $L_f = \pi/k = L/2$.
- [1] Résultat :

  $$L_f \approx 0{,}7\,L \text{ (tête articulée)} \qquad L_f = 0{,}5\,L \text{ (tête encastrée)}$$

::::

**Conclusion.** Mieux tenir la tête raccourcit $L_f$, en mm comme $L$. Le mode symétrique est bien le premier : le mode non symétrique du poteau encastré-encastré demande $k\,L \approx 8{,}99$.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Colonne encastrée-rotule » et « Généralisation : formule d'Euler », p. 69 à 71](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

La vérification en Python retrouve les deux coefficients : $\pi/(\pi/2) = 2$ pour l'encastré-libre, et la racine de $\tan(k\,L) = k\,L$ pour l'encastré-articulé, cherchée par dichotomie.

```python run
import math


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


# Fixed-free column: smallest positive root of cos(kL) = 0
kl_free = math.pi / 2
print(f"encastré-libre : kL = {fr(kl_free, 4)},"
      f" Lf/L = {fr(math.pi / kl_free, 3)}")


def gap(x):
    """Fixed-pinned column: the root of tan(x) = x gives kL."""
    return math.tan(x) - x


BRACKET = (4.0, 4.6)    # tan(x) - x changes sign, no asymptote between
HALVINGS = 60           # bracket width divided by 2**60

low, high = BRACKET
for _ in range(HALVINGS):
    mid = (low + high) / 2
    if gap(low) * gap(mid) <= 0:
        high = mid
    else:
        low = mid
kl_pinned = (low + high) / 2
print(f"encastré-articulé : kL = {fr(kl_pinned, 3)},"
      f" Lf/L = {fr(math.pi / kl_pinned, 3)}")
inflection = 1 - math.pi / kl_pinned
print(f"point d'inflexion à {fr(inflection, 2)} L du pied")
```

Le coefficient 0,7 est donc un arrondi. Un encastrement réel n'est jamais parfait ; le bureau d'études reste donc prudent avec les cas encastrés.

## Le rayon de giration et l'élancement

Pour comparer des poutres de sections différentes, on résume la section par une longueur, le **rayon de giration** $i$, puis la poutre par un nombre sans unité, l'**élancement** $\lambda$ :

$$i = \sqrt{\frac{I}{S}} \qquad \lambda = \frac{L_f}{i}$$

::: demonstration Le rayon de giration d'un disque et d'un tube carré

**Données.** Un disque de diamètre $d$ ; un tube carré de côté extérieur $a$ et de côté intérieur $b$, à angles vifs.

**On cherche.** Le sens de $i$ et sa valeur pour ces deux sections.

**Raisonnement.** Démonstration directe : on part de la définition de $I$, puis on divise par l'aire.

:::: calcul Rayon de giration de deux sections
- [3] $I$ est la somme des aires élémentaires multipliées par le carré de leur distance à l'axe. Toute l'aire $S$ placée à la distance $i$ donne le même $I$ si :

  $$I = S\,i^2$$

- [3] Disque, avec $I = \pi d^4/64$ et $S = \pi d^2/4$ :

  $$i^2 = \frac{\pi d^4/64}{\pi d^2/4} = \frac{d^2}{16}$$

- [3] Tube carré, avec $I = (a^4 - b^4)/12$ et $S = a^2 - b^2$. On factorise $a^4 - b^4 = (a^2 - b^2)(a^2 + b^2)$ :

  $$i^2 = \frac{(a^2 - b^2)(a^2 + b^2)}{12\,(a^2 - b^2)} = \frac{a^2 + b^2}{12}$$

- [4] On prend la racine carrée, car $i > 0$.
- [1] Résultat :

  $$i_{\text{disque}} = \frac{d}{4} \qquad i_{\text{tube}} = \sqrt{\frac{a^2 + b^2}{12}}$$

::::

**Conclusion.** $i$ est une longueur, en mm. À aire égale, un tube a un rayon de giration plus grand qu'un disque. L'élancement $L_f/i$ n'a pas d'unité.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Généralisation : formule d'Euler », p. 71 et 72](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour les définitions ; les deux sections sont calculées pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Tube 150 × 150 × 8 : $I = 1\,490 \times 10^4$ mm⁴, $S = 4\,480$ mm², $L_f = 6\,000$ mm.
- **Méthode.** $i = \sqrt{1\,490 \times 10^4 / 4\,480}$, puis $\lambda = 6\,000 / i$.
- **Résultat.** $i \approx 57{,}7$ mm (le catalogue donne 5,77 cm) et $\lambda \approx 104{,}0$.
- **Interprétation.** $i$ est la distance au centre où il faudrait concentrer toute l'aire pour garder le même $I$. La formule à angles vifs donne 58,1 mm : les coins arrondis du vrai tube expliquent l'écart.

## La contrainte critique et la limite de validité d'Euler

On divise la charge critique par l'aire de la section : avec $I = S\,i^2$, la **contrainte critique** ne dépend plus que de $E$ et de l'élancement.

$$\sigma_{cr} = \frac{P_{cr}}{S} = \frac{\pi^2\,E}{\lambda^2}$$

::: demonstration La contrainte critique et le domaine d'Euler

**Données.** $P_{cr} = \pi^2 E I/L_f^2$, $i = \sqrt{I/S}$ et $\lambda = L_f/i$ ; un acier de limite élastique $R_e$.

**On cherche.** La contrainte de la section à la charge critique, puis l'élancement à partir duquel la formule est valable.

**Raisonnement.** Démonstration directe : on divise la charge par l'aire, puis on impose un matériau encore élastique.

:::: calcul Contrainte critique et élancement limite
- [3] On remplace $I = S\,i^2$, tiré de la définition de $i$, dans $P_{cr}$ :

  $$\sigma_{cr} = \frac{\pi^2\,E\,S\,i^2}{S\,L_f^2}$$

- [4] On simplifie par $S$, non nul, et l'on reconnaît $L_f^2/i^2 = \lambda^2$.
- [3] Euler suppose le matériau élastique jusqu'au flambement. Il faut donc $\sigma_{cr} \leq R_e$ :

  $$\frac{\pi^2\,E}{\lambda^2} \leq R_e$$

- [4] On multiplie par $\lambda^2 > 0$, on divise par $R_e > 0$ : le sens ne change pas. On prend la racine carrée, croissante sur les nombres positifs.
- [1] Résultat :

  $$\sigma_{cr} = \frac{\pi^2\,E}{\lambda^2} \qquad \lambda \geq \lambda_{\lim} = \pi\sqrt{\frac{E}{R_e}}$$

::::

**Conclusion.** $\sigma_{cr}$ est en MPa comme $E$. L'élancement limite ne dépend que du matériau.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Généralisation : formule d'Euler », p. 71 et 72](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la contrainte critique ; la limite de validité est déduite pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Acier S235 : $E = 210\,000$ MPa, $R_e = 235$ MPa ; poteau de la potence, $\lambda \approx 104{,}0$.
- **Méthode.** $\sigma_{cr} = \pi^2 \times 210\,000 / 104{,}0^2$ et $\lambda_{\lim} = \pi\sqrt{210\,000/235}$.
- **Résultat.** $\sigma_{cr} \approx 191{,}5$ MPa $< R_e$, et $\lambda = 104{,}0 \geq \lambda_{\lim} \approx 93{,}9$ : Euler s'applique.
- **Interprétation.** Pour $\lambda < 93{,}9$, l'hyperbole d'Euler dépasse $R_e$ : la pièce est **courte**, c'est la résistance qui limite.

![Contrainte critique d'Euler σ_cr = π² E / λ² en fonction de l'élancement λ, acier S235, graphe exact : l'hyperbole coupe le palier R_e = 235 MPa en λ_lim ≈ 93,9 ; à droite, pièce élancée, Euler s'applique (trait plein) ; à gauche, pièce courte, l'hyperbole (tirets) dépasse R_e et c'est la résistance qui limite](img/flb-hyperbole.svg)

## La condition de sécurité au flambement

On garde une marge entre la charge réelle et la charge critique. Avec le coefficient de sécurité $s = 3$, choix pédagogique pour un appareil de levage, une pièce élancée ($\lambda \geq \lambda_{\lim}$) est vérifiée si :

$$P \leq \frac{P_{cr}}{s}$$

::: demonstration Le moment quadratique minimal

**Données.** Une compression $P > 0$, une longueur de flambement $L_f$, un module $E$ et un coefficient de sécurité $s$.

**On cherche.** Le plus petit $I$ admis.

**Raisonnement.** Démonstration directe : on remplace $P_{cr}$ par son expression, puis on isole $I$.

:::: calcul De la condition de sécurité à la section
- [3] La charge $s\,P$, majorée, doit rester sous la charge critique :

  $$s\,P \leq \frac{\pi^2\,E\,I}{L_f^2}$$

- [4] On multiplie par $L_f^2 > 0$ et on divise par $\pi^2 E > 0$ : le sens ne change pas.
- [1] Résultat :

  $$I \geq I_{\min} = \frac{s\,P\,L_f^2}{\pi^2\,E}$$

::::

**Conclusion.** $I_{\min}$ est en mm⁴, avec $P$ en N, $L_f$ en mm et $E$ en MPa. On choisit la section, puis on vérifie que $\lambda \geq \lambda_{\lim}$.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Généralisation : formule d'Euler », p. 70](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la charge critique ; le coefficient $s$ est le choix de ce cours.

:::

**Ce que cela représente.**

- **Données.** Poteau de la potence : $P = F = 4\,905$ N, $P_{cr} \approx 857\,833$ N, $s = 3$.
- **Méthode.** $P_{cr}/s = 857\,833/3$, que l'on compare à $P$.
- **Résultat.** $P_{cr}/s \approx 285\,944$ N $\geq 4\,905$ N : la condition est vérifiée.
- **Interprétation.** Une pièce courte ($\lambda < \lambda_{\lim}$) se vérifie en résistance, $|\sigma| \leq R_{pe}$, ou avec l'Eurocode 3, qui couvre tous les élancements.

## Approfondissement : les courbes de flambement de l'Eurocode 3

Un poteau réel n'est jamais parfaitement droit. Sa charge n'est jamais parfaitement centrée. Le laminage laisse des **contraintes résiduelles** dans l'acier. Il flambe donc avant $P_{cr}$, surtout près de $\lambda_{\lim}$. L'Eurocode 3, norme européenne EN 1993-1-1 (clause `6.3.1`), en tient compte avec un **coefficient de réduction** $\chi \leq 1$.

On calcule d'abord l'**élancement réduit** $\bar{\lambda}$, puis $\chi$ par la formule des **courbes de flambement**. L'Eurocode note $A$ l'aire (notre $S$), $f_y = R_e$ la limite élastique, $N_{cr} = P_{cr}$ la charge critique d'Euler, et $\varepsilon = \sqrt{235/f_y}$ :

$$\bar{\lambda} = \sqrt{\frac{A\,f_y}{N_{cr}}} = \frac{\lambda}{93{,}9\,\varepsilon}$$

Puis le coefficient de réduction, en deux temps :

$$\Phi = 0{,}5\left[1 + \alpha\left(\bar{\lambda} - 0{,}2\right) + \bar{\lambda}^2\right] \qquad \chi = \frac{1}{\Phi + \sqrt{\Phi^2 - \bar{\lambda}^2}} \leq 1$$

::: demonstration D'où vient la formule des courbes de flambement

**Données.** Un poteau bi-articulé qui a un défaut de forme $y_0(x) = e_0\sin(\pi x/L)$ ; aire $A$, module de flexion $W$, limite $f_y$, charge critique $N_{cr}$.

**On cherche.** L'effort $N$ pour lequel la fibre la plus comprimée atteint $f_y$, sous la forme $N = \chi\,A\,f_y$.

**Raisonnement.** Démonstration directe : on calcule comment la charge agrandit le défaut, puis on écrit la contrainte maximale.

:::: calcul Du défaut de forme au coefficient de réduction
- [3] La flexion ajoute $y$ au défaut, et le moment vaut $-N\,(y + y_0)$ :

  $$E\,I\,y'' = -N\,(y + y_0)$$

- [4] On cherche $y = B\sin(\pi x/L)$. Comme $E I \pi^2/L^2 = N_{cr}$, on obtient $N_{cr}\,B = N\,(B + e_0)$. La flèche totale au milieu vaut :

  $$B + e_0 = \frac{e_0}{1 - N/N_{cr}}$$

- [3] Contrainte au milieu, compression et flexion ajoutées, égale à la limite :

  $$\frac{N}{A} + \frac{N\,e_0}{W\,(1 - N/N_{cr})} = f_y$$

- [4] On divise par $f_y$. On pose $\eta = A\,e_0/W$. Avec $\bar{\lambda}^2 = A f_y/N_{cr}$, on a $N/N_{cr} = \chi\,\bar{\lambda}^2$ :

  $$\chi + \frac{\eta\,\chi}{1 - \chi\,\bar{\lambda}^2} = 1$$

- [4] On multiplie par $1 - \chi\,\bar{\lambda}^2 > 0$ et on ordonne, avec $2\Phi = 1 + \eta + \bar{\lambda}^2$ :

  $$\bar{\lambda}^2\,\chi^2 - 2\Phi\,\chi + 1 = 0$$

- [4] Quand $N$ augmente, on rencontre d'abord la plus petite racine. On multiplie haut et bas par la quantité conjuguée :

  $$\chi = \frac{\Phi - \sqrt{\Phi^2 - \bar{\lambda}^2}}{\bar{\lambda}^2} = \frac{1}{\Phi + \sqrt{\Phi^2 - \bar{\lambda}^2}}$$

- [1] L'Eurocode 3 choisit $\eta$ d'après des essais :

  $$\eta = \alpha\left(\bar{\lambda} - 0{,}2\right)$$

::::

**Conclusion.** $\chi$ n'a pas d'unité. La forme de la courbe se démontre. Seule la valeur de $\eta$, qui résume tous les défauts, vient de l'expérience.

**Source.** [Loris Saufnay et Jean-François Demonceau, université de Liège, 2024, p. 1 et 2](https://orbi.uliege.be/bitstream/2268/320174/1/_78-Flexural%20buckling%20of%20mild%20and%20high-strength%20steel%20hot-rolled%20sections.pdf) pour les formules, les facteurs $\alpha$ et les essais ; le calcul est mené pour ce cours.

:::

La **classe** d'une section dit si ses parois peuvent cloquer (voiler) avant la plastification ; en classe 1, 2 ou 3, elles tiennent jusqu'à $f_y$.

La **résistance au flambement** d'une telle section vaut alors $N_{b,Rd} = \chi\,A\,f_y/\gamma_{M1}$, et l'on vérifie $N_{Ed} \leq N_{b,Rd}$, où $N_{Ed}$ est l'effort de compression **pondéré** (majoré par un coefficient de sécurité sur la charge). La valeur recommandée de $\gamma_{M1}$ est 1,0.

| Courbe | $a_0$ | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|---|
| Facteur d'imperfection $\alpha$ | 0,13 | 0,21 | 0,34 | 0,49 | 0,76 |

**Ce que cela représente.**

- **Données.** Le facteur d'imperfection $\alpha$ dépend du type de profil. Les **tubes finis à chaud** en S235 à S420 suivent la courbe $a$, les tubes formés à froid la courbe $c$.
- **Méthode.** Pour $\bar{\lambda} \leq 0{,}2$, $\Phi = 0{,}5(1 + \bar{\lambda}^2)$ et $\chi = 1$ : pas de réduction.
- **Résultat.** Pour $\bar{\lambda}$ grand, $\chi$ rejoint la courbe d'Euler, $\chi \approx 1/\bar{\lambda}^2$.
- **Interprétation.** L'écart avec Euler est le plus grand vers $\bar{\lambda} = 1$, soit $\lambda \approx \lambda_{\lim}$ : là, imperfections et plasticité se cumulent.

![Courbes de flambement de l'Eurocode 3, graphe exact de χ en fonction de λ̄ de 0 à 3, pour α = 0,13 (a0), 0,21 (a), 0,34 (b), 0,49 (c) et 0,76 (d) ; tirets gris : Euler seul χ = 1/λ̄², plafonné à 1 ; χ = 1 jusqu'à λ̄ = 0,2 ; les tubes finis à chaud S235 à S420 suivent la courbe a](img/flb-courbes-ec3.svg)

Ces valeurs viennent de deux documents qui citent la norme :

- les formules et les cinq facteurs $\alpha$ : [L. Saufnay et J.-F. Demonceau, université de Liège, 2024](https://orbi.uliege.be/bitstream/2268/320174/1/_78-Flexural%20buckling%20of%20mild%20and%20high-strength%20steel%20hot-rolled%20sections.pdf) ;
- la courbe $a$ et $\alpha = 0{,}21$ pour un tube fini à chaud, en S355 : [*Worked Examples – Hollow Sections*, The Steel Construction Institute, P374](https://www.steelconstruction.info/images/6/6b/SCI_P374.pdf).

Pour un vrai projet, on lit le tableau `6.2` de la norme, dans son édition en vigueur, et son annexe nationale française.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $P$ | intensité de la compression, $P = -N > 0$ (N) | 4 905 N au pied du poteau |
| $P_{cr}$ | charge critique d'Euler (N) | 857,8 kN pour le poteau de la potence |
| $E$ | module d'Young (MPa) | 210 000 MPa pour l'acier |
| $I$ | plus petit moment quadratique de la section (mm⁴) | 1 490 cm⁴ pour le tube 150 × 150 × 8 |
| $L_f$ | longueur de flambement (mm) | $2 \times 3 = 6$ m pour le poteau encastré-libre |
| $i$ | rayon de giration, $\sqrt{I/S}$ (mm) | 57,7 mm pour le tube 150 × 150 × 8 |
| $\lambda$ | élancement, $L_f/i$ (sans unité) | 104,0 pour le poteau |
| $\sigma_{cr}$ | contrainte critique, $\pi^2 E/\lambda^2$ (MPa) | 191,5 MPa pour le poteau |
| $\lambda_{\lim}$ | élancement limite d'Euler, $\pi\sqrt{E/R_e}$ | 93,9 pour le S235 |
| $\bar{\lambda}$, $\chi$, $\alpha$ | élancement réduit, coefficient de réduction, facteur d'imperfection (Eurocode 3) | 1,108 ; 0,591 ; 0,21 pour le poteau |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Traction et<br/>compression"] --> F["Flambement"]
    B["Déformée :<br/>E I y″ = Mfz"] --> F
    C["Équations<br/>différentielles"] --> F
    D["Poteau de la potence"] --> F
    F --> T["Treillis plans :<br/>barres comprimées"]
    F --> H["Castigliano, Ménabréa :<br/>bras comprimé<br/>par un tirant"]
```

Le flambement réunit des outils déjà vus :

- la [compression](../fil-1-bases/traction-compression.md) donnait la condition de résistance d'une pièce courte ; ce cours dit quand elle ne suffit plus ;
- la [déformée](../fil-2-flexion/deformee-fleche.md) donne la loi $E\,I\,y'' = M_{fz}$, écrite ici sur la poutre déformée ;
- les [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) du second ordre donnent la solution en sinus ;
- la [flexion composée](../fil-3-composees/flexion-traction-deviee.md) a choisi le tube 150 × 150 × 8 du poteau, qu'on vérifie ici.

Les [treillis plans](treillis-plans.md) ont des barres tendues et des barres comprimées. Chaque barre comprimée se vérifie au flambement, avec $L_f$ égale à sa longueur entre deux nœuds articulés.

Au cours d'[énergie, Castigliano et Ménabréa](energie-castigliano-menabrea.md), un tirant soulage le bras de la potence mais le comprime d'environ 7,6 kN : ce bras se vérifie lui aussi au flambement.

# Exemple travaillé

**Le poteau de la potence est un tube carré 150 × 150 × 8 (NF EN 10210, S235) de $L = 3$ m, encastré dans le sol et libre en tête. Il porte au plus $P = F = 4\,905$ N ; on néglige son poids propre. Va-t-il flamber ?**

Les caractéristiques du tube viennent du catalogue Tata Steel (Blue Book, tubes carrés EN 10210) : $S = 44{,}8$ cm², $I = 1\,490$ cm⁴, $i = 5{,}77$ cm.

![Poteau de la potence, tube 150 × 150 × 8 en S235 : 1. la potence à l'échelle, poteau de L = 3 m encastré dans le sol, bras de 2 m, charge F = 4 905 N ; 2. le poteau encastré-libre flambe en quart d'onde ; avec son image sous le sol (tirets), il forme une demi-sinusoïde de longueur L_f = 2 L = 6 m ; 3. la section, S = 44,8 cm², I = 1 490 cm⁴, rayon de giration i ≈ 57,7 mm (cercle en tirets)](img/flb-exemple.svg)

**Étape 1, la longueur de flambement.** Pied encastré, tête libre : d'après le tableau des appuis,

$$L_f = 2\,L = 2 \times 3\,000 = 6\,000 \text{ mm}$$

**Étape 2, le rayon de giration.** On divise $I$ par $S$, en mm⁴ et mm², puis on prend la racine :

$$i = \sqrt{\frac{I}{S}} = \sqrt{\frac{1\,490 \times 10^4}{4\,480}} \approx 57{,}67 \text{ mm}$$

**Étape 3, l'élancement et la validité d'Euler.** On divise la longueur de flambement par le rayon de giration :

$$\lambda = \frac{L_f}{i} = \frac{6\,000}{57{,}67} \approx 104{,}0$$

Or $\lambda_{\lim} \approx 93{,}9$ pour le S235, et $104{,}0 \geq 93{,}9$ : le poteau est élancé, la formule d'Euler s'applique.

**Étape 4, la charge critique.** On applique la formule d'Euler avec $L_f$, en N, mm et MPa :

$$P_{cr} = \frac{\pi^2\,E\,I}{L_f^2} = \frac{\pi^2 \times 210\,000 \times 1\,490 \times 10^4}{6\,000^2} \approx 857\,833 \text{ N}$$

Soit $P_{cr} \approx 857{,}8$ kN, et la contrainte critique $\sigma_{cr} = P_{cr}/S = 857\,833/4\,480 \approx 191{,}5$ MPa, sous $R_e = 235$ MPa ✓.

**Étape 5, la sécurité.** On compare la charge critique à la charge réelle :

$$\frac{P_{cr}}{P} = \frac{857\,833}{4\,905} \approx 174{,}9$$

Ce rapport dépasse largement $s = 3$ : **le poteau ne flambe pas**. Il faudrait 175 fois la charge du palan pour atteindre $P_{cr}$.

![Poteau en tube 150 × 150 × 8, encastré en pied et libre en tête, graphe exact de P_cr = π² E I / (2 H)² en kN en fonction de la hauteur H de 1,5 à 6 m : trait plein là où Euler est valable (H ≥ 2,71 m, λ ≥ 93,9), tirets en dessous ; palier vert S R_e = 1 052,8 kN ; pour H = 3 m, P_cr ≈ 857,8 kN ; la charge F = 4,9 kN est presque sur l'axe](img/flb-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** $P_{cr}$ décroît comme $1/H^2$ : à 6 m de haut, il ne reste que le quart de la valeur à 3 m.
- **Tirets rouges.** En dessous de $H = \lambda_{\lim}\,i/2 \approx 2{,}71$ m, $\lambda < 93{,}9$ : Euler sort de son domaine (tirets bleus).
- **Palier vert.** $S\,R_e = 4\,480 \times 235 = 1\,052\,800$ N : la charge qui plastifierait toute la section.
- **Point orange.** À $H = 3$ m, $P_{cr} \approx 857{,}8$ kN, sous le palier : le poteau est juste du côté élancé.
- **Interprétation.** La charge réelle, 4,9 kN, est collée à l'axe : le flambement n'est pas le critère qui dimensionne ce poteau.

**Étape 6, interpréter.** Le tube 150 × 150 × 8 a été choisi pour la **flexion** du poteau, qui demande une grande inertie. Cette inertie le rend aussi très stable. Le cas est différent pour une barre fine de treillis : c'est l'exercice 3.

# Pièges classiques

> **Piège classique** : prendre la longueur réelle au lieu de la longueur de flambement. **Copie fautive :** « poteau encastré-libre de 3 m : $L_f = 3$ m, $P_{cr} \approx 3\,431$ kN ». **Diagnostic :** la tête est libre, le poteau dessine seulement un quart d'onde. **Correction :** $L_f = 2\,L = 6$ m et $P_{cr} \approx 858$ kN, 4 fois moins.

> **Piège n°2** : appliquer Euler à une pièce courte. **Copie fautive :** « exercice 2, cas articulé-articulé : $\sigma_{cr} \approx 766$ MPa, le poteau résiste ». **Diagnostic :** $\lambda \approx 52$, sous 93,9 : l'acier plastifie à 235 MPa, bien avant. **Correction :** on calcule toujours $\lambda$ d'abord. Sous la limite, on vérifie en résistance ou avec l'Eurocode 3.

> **Piège n°3** : prendre le grand moment quadratique. **Copie fautive :** « plat de 10 × 60 mm : $I = 10 \times 60^3/12 = 180\,000$ mm⁴ ». **Diagnostic :** le plat plie dans l'autre sens, le plus souple. **Correction :** $I = 60 \times 10^3/12 = 5\,000$ mm⁴, donc une charge critique 36 fois plus petite.

> **Piège n°4** : choisir un acier plus résistant pour retarder le flambement. **Copie fautive :** « exercice 3 : en S355, la jambe de force porte 50 % de plus ». **Diagnostic :** $R_e$ ne figure pas dans $P_{cr}$, et tous les aciers ont presque le même $E$. **Correction :** on augmente $I$ ou l'on raccourcit $L_f$.

> **Piège n°5** : comparer la charge à $P_{cr}$ sans marge. **Copie fautive :** « exercice 4 : 6 kN est inférieur à 17,7 kN, le rond plein est admis ». **Diagnostic :** le coefficient de sécurité est oublié. **Correction :** $s\,P = 18$ kN dépasse 17,7 kN : le rond plein est refusé.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La biellette d'un bridage pneumatique

**Difficulté : 1/5**

**Énoncé.** Un bridage pneumatique pousse sur la pièce par une biellette : un rond plein en acier S235 de $d = 20$ mm de diamètre et de $L = 1$ m, articulé à ses deux bouts. On prend $E = 210\,000$ MPa, $\lambda_{\lim} \approx 93{,}9$ et $s = 3$.

1. Calculer le moment quadratique $I$, l'aire $S$ et le rayon de giration $i$ de la section.
2. Calculer l'élancement $\lambda$. La formule d'Euler s'applique-t-elle ?
3. Calculer la charge critique $P_{cr}$, puis l'effort de compression admissible $P_{cr}/s$.

**Solution**

1. **Section.** $I = \pi d^4/64 \approx 7\,854$ mm⁴, $S = \pi d^2/4 \approx 314{,}2$ mm², $i = \sqrt{I/S} = d/4 = 5$ mm.
2. **Élancement.** Articulé aux deux bouts : $L_f = L = 1\,000$ mm, donc $\lambda = 1\,000/5 = 200 \geq 93{,}9$ : Euler s'applique.
3. **Charge critique.** $P_{cr} = \pi^2 E I/L_f^2 \approx 16\,278$ N, soit 16,3 kN ; la biellette peut pousser au plus $16\,278/3 \approx 5\,426$ N.

::: demonstration

**Données.** $d = 20$ mm ; $L = 1\,000$ mm ; biellette articulée aux deux bouts ; $E = 210\,000$ MPa ; $\lambda_{\lim} \approx 93{,}9$ ; $s = 3$.

**On cherche.** $I$, $S$, $i$, $\lambda$, $P_{cr}$ et l'effort admissible $P_{cr}/s$.

**Raisonnement.** Démonstration directe : on calcule la section, on lit $L_f$ dans le tableau des appuis, on contrôle le domaine d'Euler, puis on applique la formule de la charge critique.

:::: calcul Biellette en rond plein
- [3] Section et rayon de giration d'un disque :

  $$I = \frac{\pi\,d^4}{64} \qquad S = \frac{\pi\,d^2}{4} \qquad i = \frac{d}{4}$$

- [3] Articulée aux deux bouts, la biellette a $L_f = L$ :

  $$\lambda = \frac{L}{i} \qquad P_{cr} = \frac{\pi^2\,E\,I}{L^2}$$

- [2] $I = \pi \times 20^4/64 \approx 7\,854$ mm⁴, $S = \pi \times 20^2/4 \approx 314{,}2$ mm² et $i = 20/4 = 5$ mm.
- [2] $\lambda = 1\,000/5 = 200$.
- [4] $200$ dépasse $93{,}9$ : la formule d'Euler s'applique.
- [2] $P_{cr} = \pi^2 \times 210\,000 \times 7\,854/1\,000^2 \approx 16\,278$ N, puis $16\,278/3 \approx 5\,426$ N.
- [1] Résultat :

  $$\lambda = 200 \qquad P_{cr} \approx 16\,278 \text{ N} \qquad \frac{P_{cr}}{s} \approx 5\,426 \text{ N}$$

::::

**Conclusion.** La biellette est très élancée ($\lambda = 200$) : Euler s'applique. Elle flambe sous 16,3 kN ; avec $s = 3$, le vérin ne doit pas pousser plus de 5,43 kN sur elle.

:::

```python run
import math

YOUNG = 210000          # MPa
DIAMETER = 20           # mm
LENGTH = 1000           # mm, pinned at both ends
SLENDERNESS_LIMIT = 93.9
SAFETY = 3


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


inertia = math.pi * DIAMETER ** 4 / 64
area = math.pi * DIAMETER ** 2 / 4
gyration = math.sqrt(inertia / area)
slenderness = LENGTH / gyration
critical = math.pi ** 2 * YOUNG * inertia / LENGTH ** 2
print(f"I = {fr(inertia)} mm⁴, S = {fr(area, 1)} mm²,"
      f" i = {fr(gyration, 2)} mm")
is_slender = slenderness >= SLENDERNESS_LIMIT
domain = "Euler s'applique" if is_slender else "pièce courte"
print(f"λ = {fr(slenderness, 1)} : {domain}")
print(f"Pcr = {fr(critical)} N,"
      f" effort admissible = {fr(critical / SAFETY)} N")
```

![Exercice 1 : graphe exact de la charge critique P_cr = π² E I / L² de la biellette ronde de 20 mm articulée aux deux bouts, en kN, en fonction de sa longueur L de 0,45 à 2 m ; trait plein là où Euler est valable (L ≥ 0,47 m, λ ≥ 93,9), tirets en dessous ; palier vert S R_e = 73,8 kN ; pour L = 1 m, λ = 200 et P_cr ≈ 16,3 kN ; effort admissible 5,43 kN](img/flb-biellette.svg)

**Sur le graphe.**

- **Courbe bleue.** $P_{cr}$ décroît comme $1/L^2$ : en doublant la longueur, on divise la charge critique par 4.
- **Point orange.** À $L = 1$ m, $P_{cr} \approx 16{,}3$ kN, loin sous le palier vert : c'est le flambement qui limite la biellette.
- **Palier vert.** $S\,R_e = 314{,}2 \times 235 \approx 73{,}8$ kN : l'effort qui plastifierait la section si elle ne flambait pas.
- **Interprétation.** Sous 0,47 m, la biellette devient une pièce courte : on la vérifierait alors en compression simple.

## Exercice 2 — Le même poteau, quatre façons de le tenir

**Difficulté : 2/5**

Le tube 150 × 150 × 8 de $L = 3$ m ($i \approx 57{,}67$ mm, $I = 1\,490$ cm⁴) peut être tenu de quatre façons : encastré-libre, articulé-articulé, encastré-articulé, encastré-encastré. Acier S235, $\lambda_{\lim} \approx 93{,}9$.

1. Donner la longueur de flambement et l'élancement dans chaque cas.
2. Dans quels cas la formule d'Euler s'applique-t-elle ?
3. Calculer ce que donnerait Euler pour le cas articulé-articulé, et dire pourquoi on ne peut pas s'en servir.

**Solution**

1. **Élancements.** $L_f = 6$ ; 3 ; 2,1 ; 1,5 m, d'où $\lambda \approx 104{,}0$ ; 52,0 ; 36,4 ; 26,0.
2. **Domaine d'Euler.** Seul le cas encastré-libre a $\lambda \geq 93{,}9$.
3. **Cas articulé-articulé.** Euler donnerait $P_{cr} \approx 3\,431$ kN et $\sigma_{cr} \approx 766$ MPa, bien au-dessus de $R_e = 235$ MPa : la section plastifie avant, ce résultat n'a pas de sens.

::: demonstration

**Données.** $L = 3\,000$ mm ; $i \approx 57{,}67$ mm ; $I = 1\,490 \times 10^4$ mm⁴ ; $S = 4\,480$ mm² ; $E = 210\,000$ MPa ; coefficients $L_f/L$ : 2 ; 1 ; 0,7 ; 0,5.

**On cherche.** $L_f$ et $\lambda$ pour chaque appui, puis $P_{cr}$ et $\sigma_{cr}$ dans le cas articulé-articulé.

**Raisonnement.** Démonstration directe : le tableau des appuis donne $L_f$, la définition de $\lambda$ donne l'élancement, que l'on compare à $\lambda_{\lim}$.

:::: calcul Élancements des quatre cas
- [3] On note $c$ le coefficient lu dans le tableau des appuis :

  $$L_f = c\,L \qquad \lambda = \frac{c\,L}{i} \qquad P_{cr} = \frac{\pi^2\,E\,I}{L_f^2} \qquad \sigma_{cr} = \frac{P_{cr}}{S}$$

- [2] $L_f = 2 \times 3\,000 = 6\,000$ mm, puis $3\,000$ mm, $0{,}7 \times 3\,000 = 2\,100$ mm et $0{,}5 \times 3\,000 = 1\,500$ mm.
- [2] On divise par $57{,}67$ : $\lambda \approx 104{,}0$, puis $52{,}0$, $36{,}4$ et $26{,}0$.
- [4] Seul $104{,}0$ dépasse $93{,}9$ : Euler ne s'applique qu'au poteau encastré-libre.
- [2] Cas articulé-articulé : $P_{cr} = \pi^2 \times 210\,000 \times 1\,490 \times 10^4/3\,000^2 \approx 3\,431\,333$ N.
- [4] $\sigma_{cr} = 3\,431\,333/4\,480 \approx 765{,}9$ MPa, plus de 3 fois $R_e = 235$ MPa.
- [1] Résultat :

  $$\lambda \approx 104{,}0 \;;\; 52{,}0 \;;\; 36{,}4 \;;\; 26{,}0 \qquad \sigma_{cr} \approx 765{,}9 \text{ MPa} > 235 \text{ MPa}$$

::::

**Conclusion.** Les élancements valent 104,0 ; 52,0 ; 36,4 et 26,0 ; seul le poteau encastré-libre est dans le domaine d'Euler. Pour les trois autres, Euler donnerait une contrainte critique supérieure à 235 MPa (765,9 MPa pour le cas articulé-articulé) : on vérifie en résistance ou avec l'Eurocode 3.

:::

```python run
import math

YOUNG = 210000      # MPa
YIELD = 235         # MPa
INERTIA = 1490e4    # mm4
AREA = 4480         # mm2
LENGTH = 3000       # mm
CASES = [("encastré-libre", 2.0), ("articulé-articulé", 1.0),
         ("encastré-articulé", 0.7), ("encastré-encastré", 0.5)]


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


gyration = math.sqrt(INERTIA / AREA)
slenderness_limit = math.pi * math.sqrt(YOUNG / YIELD)
print(f"i = {fr(gyration, 2)} mm, λ limite = {fr(slenderness_limit, 1)}")
for name, ratio in CASES:
    buckling_length = ratio * LENGTH
    slenderness = buckling_length / gyration
    domain = "Euler" if slenderness >= slenderness_limit else "pièce courte"
    print(f"{name} : Lf = {fr(buckling_length)} mm,"
          f" λ = {fr(slenderness, 1)} ({domain})")
p_cr = math.pi ** 2 * YOUNG * INERTIA / LENGTH ** 2
print(f"articulé : Pcr = {fr(p_cr / 1000)} kN,"
      f" σ critique = {fr(p_cr / AREA, 1)} MPa")
```

![Exercice 2, tube 150 × 150 × 8 de L = 3 m (i ≈ 57,7 mm), élancement λ = L_f / i pour les quatre appuis, diagramme exact : encastré-libre 104,0 ; articulé-articulé 52,0 ; encastré-articulé 36,4 ; encastré-encastré 26,0 ; tirets rouges λ_lim = 93,9 ; seul le cas encastré-libre est au-dessus, dans le domaine d'Euler](img/flb-graphe-ex1.svg)

**Sur le graphe.**

- **Barre bleue.** Encastré-libre, $\lambda \approx 104{,}0$ : au-dessus des tirets, domaine d'Euler.
- **Barres grises.** Les trois autres appuis raccourcissent $L_f$ : $\lambda$ tombe à 52,0, 36,4 et 26,0.
- **Tirets rouges.** $\lambda_{\lim} \approx 93{,}9$, la frontière entre pièce élancée et pièce courte pour le S235.
- **Interprétation.** Tenir la tête du poteau (par un hauban, par exemple) le rend si trapu que le flambement disparaît derrière la résistance.

## Exercice 3 — La jambe de force d'un bras en treillis

**Difficulté : 3/5**

On remplace la poutre de la potence par un treillis léger : une barre horizontale $AB$ de 2 m en haut du poteau et une **jambe de force** $CB$. Le point $C$ est 1,5 m sous $A$. Les nœuds $A$, $B$ et $C$ sont articulés. La charge $F = 4\,905$ N est en $B$.

![Exercice 3, bras de potence en treillis à l'échelle : poteau de 3 m ; barre horizontale AB de 2 m en haut du poteau ; jambe de force CB, du point C 1,5 m sous A au bout B ; nœuds articulés ; F = 4 905 N en B vers le bas ; CB = 2,5 m](img/flb-treillis.svg)

La jambe de force est un tube rond fini à chaud (NF EN 10210), en S235. On prend $s = 3$. Le catalogue Tata Steel (Blue Book, tubes ronds) propose :

- le tube 42,4 × 3,2, avec $S = 3{,}94$ cm² et $I = 7{,}62$ cm⁴ ;
- le tube 48,3 × 3,2, avec $S = 4{,}53$ cm² et $I = 11{,}6$ cm⁴.

1. Calculer la longueur de $CB$ et l'intensité $P$ de l'effort de compression dans la jambe de force.
2. Calculer le moment quadratique minimal pour que $P \leq P_{cr}/s$.
3. Choisir le tube le plus léger, puis vérifier que la formule d'Euler s'applique et que la contrainte reste sous $R_{pe}$.

**Solution**

1. **Effort.** $CB = 2{,}5$ m ; l'équilibre du nœud $B$ donne $P = 8\,175$ N (compression) et 6 540 N de traction dans $AB$.
2. **Inertie minimale.** $I \geq s\,P\,L_f^2/(\pi^2 E) \approx 73\,955$ mm⁴, soit 7,40 cm⁴.
3. **Choix.** Le tube 42,4 × 3,2 ($I = 7{,}62$ cm⁴) convient : $P_{cr} \approx 25{,}3$ kN, $\lambda \approx 179{,}8 \geq 93{,}9$ et $\sigma \approx 20{,}7$ MPa $\leq 78{,}3$ MPa.

::: demonstration

**Données.** $AB = 2\,000$ mm ; $AC = 1\,500$ mm ; $F = 4\,905$ N ; nœuds articulés ; $E = 210\,000$ MPa ; $R_e = 235$ MPa ; $s = 3$, d'où $R_{pe} \approx 78{,}33$ MPa.

**On cherche.** L'intensité $P$ de la compression dans $CB$, l'inertie minimale $I_{\min}$, puis le tube et ses vérifications.

**Raisonnement.** Démonstration directe : l'équilibre du nœud $B$ donne l'effort dans la barre, la condition $P \leq P_{cr}/s$ donne l'inertie, puis on vérifie l'élancement et la contrainte.

:::: calcul Jambe de force du treillis
- [3] Le triangle $ABC$ est rectangle en $A$. On note $\beta$ l'angle de $CB$ avec l'horizontale :

  $$CB = \sqrt{AB^2 + AC^2} \qquad \sin\beta = \frac{AC}{CB} \qquad \cos\beta = \frac{AB}{CB}$$

- [3] Équilibre du nœud $B$, en projection verticale puis horizontale. Seule $CB$ équilibre $F$, et $AB$ retient $B$ :

  $$P\sin\beta = F \qquad N_{AB} = P\cos\beta$$

- [3] $CB$ est articulée aux deux bouts, donc $L_f = CB$. Moment quadratique minimal, puis vérifications :

  $$I_{\min} = \frac{s\,P\,L_f^2}{\pi^2\,E} \qquad \lambda = L_f\sqrt{\frac{S}{I}} \qquad |\sigma| = \frac{P}{S}$$

- [2] $CB = \sqrt{2\,000^2 + 1\,500^2} = 2\,500$ mm, $\sin\beta = 0{,}6$ et $\cos\beta = 0{,}8$.
- [2] $P = 4\,905/0{,}6 = 8\,175$ N et $N_{AB} = 0{,}8 \times 8\,175 = 6\,540$ N.
- [2] $I_{\min} = 3 \times 8\,175 \times 2\,500^2/(\pi^2 \times 210\,000) \approx 73\,955$ mm⁴, soit 7,40 cm⁴.
- [4] Le tube 42,4 × 3,2, avec 7,62 cm⁴, est le plus léger qui convient.
- [2] $P_{cr} = \pi^2 \times 210\,000 \times 76\,200/2\,500^2 \approx 25\,269$ N, plus que $3 \times 8\,175 = 24\,525$ N.
- [2] $\lambda = 2\,500\sqrt{394/76\,200} \approx 179{,}8$, au-dessus de $93{,}9$. $|\sigma| = 8\,175/394 \approx 20{,}7$ MPa, sous 78,3 MPa.
- [1] Résultat :

  $$P = 8\,175 \text{ N} \qquad P_{cr} \approx 25\,269 \text{ N} \qquad \lambda \approx 179{,}8$$

::::

**Conclusion.** La jambe de force, de 2,5 m, est comprimée par 8 175 N ; il faut $I \geq 7{,}40$ cm⁴. Le tube rond 42,4 × 3,2 convient : $P_{cr} \approx 25{,}3$ kN, soit 3,09 fois l'effort, avec $\lambda \approx 179{,}8$ et une contrainte de 20,7 MPa seulement.

:::

```python run
import math

YOUNG = 210000          # MPa
FORCE = 4905            # N
ARM = 2000              # mm
DROP = 1500             # mm
SAFETY = 3
# Round tubes: name -> (area in mm2, inertia in mm4)
TUBES = {"42,4 × 3,2": (394, 7.62e4), "48,3 × 3,2": (453, 11.6e4)}


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


length = math.hypot(ARM, DROP)
strut = FORCE * length / DROP
tie = strut * ARM / length
i_min = SAFETY * strut * length ** 2 / (math.pi ** 2 * YOUNG)
print(f"CB = {fr(length)} mm, P = {fr(strut)} N, N_AB = {fr(tie)} N")
print(f"I minimal = {fr(i_min)} mm⁴ = {fr(i_min / 1e4, 2)} cm⁴")
for name, (area, inertia) in TUBES.items():
    p_cr = math.pi ** 2 * YOUNG * inertia / length ** 2
    slenderness = length / math.sqrt(inertia / area)
    print(f"{name} : Pcr = {fr(p_cr / 1000, 1)} kN,"
          f" Pcr/P = {fr(p_cr / strut, 2)}, λ = {fr(slenderness, 1)},"
          f" σ = {fr(strut / area, 1)} MPa")
```

![Exercice 3, graphe exact de P_cr = π² E I / L² de la jambe de force bi-articulée, en kN, en fonction de sa longueur L de 1,5 à 3,5 m, pour les tubes 42,4 × 3,2 (I = 7,62 cm⁴, bleu) et 48,3 × 3,2 (I = 11,6 cm⁴, violet) ; tirets rouges s P = 24,5 kN ; orange P = 8,2 kN ; pour L = 2,5 m, P_cr ≈ 25,3 kN et 38,5 kN](img/flb-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** Le tube 42,4 × 3,2 donne $P_{cr} \approx 25{,}3$ kN à 2,5 m, juste au-dessus de $s\,P = 24{,}5$ kN.
- **Courbe violette.** Le tube 48,3 × 3,2 donne 38,5 kN : plus de marge, mais 15 % de masse en plus.
- **Tirets rouges.** $s\,P = 3 \times 8\,175 = 24\,525$ N, la charge critique à atteindre.
- **Interprétation.** Au-delà d'environ 2,54 m, le petit tube ne suffit plus : le flambement, et non la contrainte de 20,7 MPa, choisit la barre.

## Exercice 4 — Rond plein ou tube, à masse égale

**Difficulté : 3/5**

**Énoncé.** Une entretoise de bâti, articulée à ses deux bouts, mesure $L = 1{,}5$ m et reçoit une compression $P = 6$ kN. On prend $s = 3$, $E = 210\,000$ MPa, $R_e = 235$ MPa, donc $R_{pe} \approx 78{,}3$ MPa et $\lambda_{\lim} \approx 93{,}9$. Deux sections ont la même aire, donc la même masse :

- un rond plein de $d_0 = 25$ mm ;
- un tube de $D = 50$ mm de diamètre extérieur, dont le diamètre intérieur $d$ vérifie $D^2 - d^2 = d_0^2$.

1. Calculer $d$ et l'épaisseur du tube, puis l'aire commune $S$.
2. Calculer le moment quadratique de chaque section. Combien de fois le tube est-il plus raide ?
3. Le rond plein est-il admis au flambement avec $s = 3$ ?
4. Pour le tube, calculer $\lambda$. Peut-on utiliser Euler ? Vérifier le tube.

**Solution**

1. **Tube.** $d = \sqrt{50^2 - 25^2} \approx 43{,}30$ mm, épaisseur $\approx 3{,}35$ mm ; $S = \pi d_0^2/4 \approx 490{,}9$ mm².
2. **Inerties.** Rond plein $I \approx 19\,175$ mm⁴ ; tube $I = \pi (D^4 - d^4)/64 \approx 134\,223$ mm⁴, exactement 7 fois plus.
3. **Rond plein.** $P_{cr} \approx 17\,663$ N, soit $2{,}94\,P$ seulement : refusé, il faudrait $I \geq 19\,541$ mm⁴.
4. **Tube.** $i \approx 16{,}54$ mm et $\lambda \approx 90{,}7 < 93{,}9$ : Euler ne s'applique plus. Le tube est une pièce courte ; $\sigma \approx 12{,}2$ MPa $\leq 78{,}3$ MPa, il convient largement.

::: demonstration

**Données.** $L = L_f = 1\,500$ mm ; $P = 6\,000$ N ; $s = 3$ ; $E = 210\,000$ MPa ; $R_{pe} \approx 78{,}3$ MPa ; $d_0 = 25$ mm ; $D = 50$ mm ; $D^2 - d^2 = d_0^2$.

**On cherche.** $d$, $S$, les deux moments quadratiques, puis la vérification de chaque section.

**Raisonnement.** Démonstration directe : la relation entre les diamètres donne le rapport exact des moments quadratiques. On vérifie ensuite chaque section dans son domaine.

:::: calcul Rond plein et tube de même aire
- [3] Aire commune, d'après la relation entre les diamètres :

  $$S = \frac{\pi\,(D^2 - d^2)}{4} = \frac{\pi\,d_0^2}{4} \qquad d = \sqrt{D^2 - d_0^2}$$

- [3] Rapport des moments quadratiques. On factorise $D^4 - d^4 = (D^2 - d^2)(D^2 + d^2)$, puis on utilise $D^2 - d^2 = d_0^2$ :

  $$\frac{I_{\text{tube}}}{I_{\text{plein}}} = \frac{D^4 - d^4}{d_0^4} = \frac{D^2 + d^2}{d_0^2} = \frac{2D^2}{d_0^2} - 1$$

- [3] Charge critique du rond plein, élancement et contrainte du tube :

  $$P_{cr} = \frac{\pi^2\,E\,I_{\text{plein}}}{L^2} \qquad \lambda = L\sqrt{\frac{S}{I_{\text{tube}}}} \qquad \sigma = \frac{P}{S}$$

- [2] $d = \sqrt{2\,500 - 625} \approx 43{,}30$ mm, épaisseur $(50 - 43{,}30)/2 \approx 3{,}35$ mm, $S \approx 490{,}9$ mm².
- [2] Rapport : $2 \times 2\,500/625 - 1 = 7$. $I_{\text{plein}} = \pi \times 25^4/64 \approx 19\,175$ mm⁴ et $I_{\text{tube}} \approx 134\,223$ mm⁴.
- [2] $P_{cr} = \pi^2 \times 210\,000 \times 19\,175/1\,500^2 \approx 17\,663$ N, moins que $s\,P = 18\,000$ N.
- [4] Le rond plein est refusé, de peu.
- [2] Tube : $\lambda = 1\,500\sqrt{490{,}9/134\,223} \approx 90{,}7$, sous $93{,}9$. $\sigma = 6\,000/490{,}9 \approx 12{,}2$ MPa, sous 78,3 MPa.
- [1] Résultat :

  $$\frac{17\,663}{6\,000} \approx 2{,}94 < 3 \text{ (plein)} \qquad \sigma \approx 12{,}2 \text{ MPa (tube)}$$

::::

**Conclusion.** À masse égale, le tube a un moment quadratique 7 fois plus grand. Le rond plein flambe trop tôt (2,94 au lieu de 3). Le tube, avec $\lambda \approx 90{,}7$, n'est même plus élancé : il travaille à 12,2 MPa et convient largement.

:::

```python run
import math

YOUNG = 210000          # MPa
ALLOWED = 235 / 3       # MPa
LENGTH = 1500           # mm, pinned at both ends
LOAD = 6000             # N
SAFETY = 3
SOLID = 25              # mm
OUTER = 50              # mm
SLENDERNESS_LIMIT = 93.9


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


inner = math.sqrt(OUTER ** 2 - SOLID ** 2)
area = math.pi * SOLID ** 2 / 4
solid_inertia = math.pi * SOLID ** 4 / 64
tube_inertia = math.pi * (OUTER ** 4 - inner ** 4) / 64
wall = (OUTER - inner) / 2
print(f"d = {fr(inner, 2)} mm, épaisseur = {fr(wall, 2)} mm,"
      f" S = {fr(area, 1)} mm²")
print(f"I plein = {fr(solid_inertia)} mm⁴, I tube = {fr(tube_inertia)} mm⁴,"
      f" rapport = {fr(tube_inertia / solid_inertia, 2)}")
critical = math.pi ** 2 * YOUNG * solid_inertia / LENGTH ** 2
print(f"rond plein : Pcr = {fr(critical)} N,"
      f" Pcr/P = {fr(critical / LOAD, 2)} (il faut {SAFETY})")
slenderness = LENGTH / math.sqrt(tube_inertia / area)
stress = LOAD / area
print(f"tube : λ = {fr(slenderness, 1)}"
      f" (limite {fr(SLENDERNESS_LIMIT, 1)}),"
      f" σ = {fr(stress, 1)} MPa (limite {fr(ALLOWED, 1)} MPa)")
```

![Exercice 4 : les deux sections de même aire S = 490,9 mm², à l'échelle : rond plein, de 25 mm (I ≈ 19 175 mm⁴, i = 6,25 mm, λ = 240) et tube de 50 mm, intérieur 43,30 mm, épaisseur 3,35 mm (I ≈ 134 223 mm⁴, 7 fois plus, i ≈ 16,54 mm, λ ≈ 90,7) ; barres : P_cr du rond plein 17,7 kN sous s P = 18 kN (refusé) ; tube : pièce courte, σ = 12,2 MPa sous R_pe = 78,3 MPa](img/flb-sections.svg)

**Sur le schéma.**

- **Disque rouge.** Toute la matière est près du centre : $i = 6{,}25$ mm seulement, et $\lambda = 240$.
- **Anneau bleu.** La même aire, repoussée loin du centre : $I$ multiplié par 7, $i \approx 16{,}54$ mm.
- **Barres.** Le rond plein n'atteint pas les 18 kN demandés ; le tube n'est même plus dans le domaine d'Euler.
- **Interprétation.** Contre le flambement, on éloigne la matière de l'axe : c'est pourquoi les barres comprimées sont presque toujours des tubes.

## Exercice 5 — La barre de liaison chauffée entre deux bâtis

**Difficulté : 4/5**

**Énoncé.** Une barre de liaison en acier S235, ronde et pleine, de $d = 20$ mm et de $L = 1$ m, relie deux bâtis très rigides. Elle est montée sans effort à 20 °C, puis la machine chauffe de $\Delta\theta$. Les bâtis empêchent toute [dilatation](../../physique/fil-6-thermique/dilatation-thermique.md) : la barre se comprime. On prend $E = 210\,000$ MPa, $\alpha = 12 \times 10^{-6}$ par °C et $\lambda_{\lim} \approx 93{,}9$.

1. La barre ne peut pas s'allonger de $\alpha L \Delta\theta$. Montrer que l'effort de compression vaut $N = E\,S\,\alpha\,\Delta\theta$.
2. Montrer que la barre flambe pour $\Delta\theta_{cr} = \pi^2/(\alpha\,\lambda^2)$, quels que soient $E$ et la taille de la section.
3. Calculer $\Delta\theta_{cr}$ si la barre est encastrée à ses deux bouts, puis si elle y est articulée.
4. Avec $s = 3$ sur l'échauffement, de combien la machine peut-elle chauffer dans le cas encastré ?

**Solution**

1. **Effort.** La barre garde sa longueur : son raccourcissement élastique compense la dilatation empêchée, $N L/(E S) = \alpha L \Delta\theta$, d'où $N = E S \alpha \Delta\theta$.
2. **Seuil.** $N = P_{cr}$ donne $E S \alpha \Delta\theta = \pi^2 E I/L_f^2$, soit $\Delta\theta_{cr} = \pi^2 i^2/(\alpha L_f^2) = \pi^2/(\alpha \lambda^2)$.
3. **Valeurs.** $i = 5$ mm. Encastrée : $L_f = 500$ mm, $\lambda = 100 \geq 93{,}9$, $\Delta\theta_{cr} \approx 82{,}2$ °C. Articulée : $\lambda = 200$, $\Delta\theta_{cr} \approx 20{,}6$ °C, quatre fois moins.
4. **Marge.** $82{,}2/3 \approx 27{,}4$ °C : la machine peut monter jusqu'à environ 47 °C.

::: demonstration

**Données.** $d = 20$ mm ; $L = 1\,000$ mm ; $E = 210\,000$ MPa ; $\alpha = 12 \times 10^{-6}$ par °C ; appuis encastrés ou articulés ; $s = 3$.

**On cherche.** L'effort $N$ en fonction de $\Delta\theta$, l'échauffement critique $\Delta\theta_{cr}$ et l'échauffement admissible.

**Raisonnement.** Démonstration directe : on écrit que la longueur totale ne change pas, puis on égale l'effort thermique à la charge critique d'Euler.

:::: calcul Flambement d'origine thermique
- [3] Longueur bloquée : la dilatation libre est annulée par le raccourcissement élastique sous $N$.

  $$\alpha\,L\,\Delta\theta - \frac{N\,L}{E\,S} = 0 \qquad N = E\,S\,\alpha\,\Delta\theta$$

- [3] La barre flambe quand $N$ atteint la charge critique :

  $$E\,S\,\alpha\,\Delta\theta_{cr} = \frac{\pi^2\,E\,I}{L_f^2}$$

- [4] On divise par $E\,S\,\alpha$, non nul. On reconnaît $I/S = i^2$ et $\lambda = L_f/i$ :

  $$\Delta\theta_{cr} = \frac{\pi^2\,i^2}{\alpha\,L_f^2} = \frac{\pi^2}{\alpha\,\lambda^2}$$

- [2] Rond plein : $i = 20/4 = 5$ mm. Encastrée : $L_f = 0{,}5 \times 1\,000 = 500$ mm et $\lambda = 100$. Articulée : $\lambda = 200$.
- [4] Les deux élancements dépassent $93{,}9$ : Euler s'applique.
- [2] Encastrée : $\Delta\theta_{cr} = \pi^2/(12 \times 10^{-6} \times 100^2) \approx 82{,}2$ °C. Articulée, 4 fois moins : $20{,}6$ °C.
- [2] Contrôle au seuil encastré : $\sigma = 210\,000 \times 12 \times 10^{-6} \times 82{,}2 \approx 207{,}3$ MPa, sous 235 MPa. Avec $s = 3$ : $82{,}2/3 \approx 27{,}4$ °C.
- [1] Résultat :

  $$\Delta\theta_{cr} \approx 82{,}2 \text{ °C (encastrée)} \qquad \Delta\theta_{cr} \approx 20{,}6 \text{ °C (articulée)}$$

::::

**Conclusion.** Une barre bloquée entre deux bâtis flambe dès que $\Delta\theta$ atteint $\pi^2/(\alpha \lambda^2)$, sans dépendre de $E$ ni de la taille de la section. Encastrée, notre barre flambe à 82,2 °C d'échauffement ; articulée, à 20,6 °C seulement. Avec $s = 3$, on admet 27,4 °C.

:::

```python run
import math

EXPANSION = 12e-6       # per °C
YOUNG = 210000          # MPa
DIAMETER = 20           # mm
LENGTH = 1000           # mm
SAFETY = 3
SUPPORTS = [("encastrée", 0.5), ("articulée", 1.0)]


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


gyration = DIAMETER / 4
for name, ratio in SUPPORTS:
    slenderness = ratio * LENGTH / gyration
    critical_rise = math.pi ** 2 / (EXPANSION * slenderness ** 2)
    stress = YOUNG * EXPANSION * critical_rise
    print(f"{name} : λ = {fr(slenderness)}, échauffement critique ="
          f" {fr(critical_rise, 1)} °C, σ = {fr(stress, 1)} MPa")
clamped_ratio = SUPPORTS[0][1]
clamped = math.pi ** 2 / (EXPANSION * (clamped_ratio * LENGTH / gyration) ** 2)
print(f"échauffement admissible (s = {SAFETY}) : {fr(clamped / SAFETY, 1)} °C")
```

![Exercice 5 : graphe exact de l'échauffement critique Δθ_cr = π² / (α λ²) d'une barre d'acier bloquée entre deux bâtis, en °C, en fonction de l'élancement λ de 93,9 à 250 (α = 12 × 10⁻⁶ par °C) ; point violet λ = 100 (encastrée, L_f = 0,5 m) : 82,2 °C ; point rouge λ = 200 (articulée) : 20,6 °C ; tirets verts : échauffement admissible 27,4 °C avec s = 3](img/flb-thermique.svg)

**Sur le graphe.**

- **Courbe bleue.** $\Delta\theta_{cr}$ décroît comme $1/\lambda^2$ ; la courbe ne dépend que de l'acier, par $\alpha$.
- **Point violet.** Barre encastrée, $\lambda = 100$ : 82,2 °C.
- **Point rouge.** La même barre articulée, $\lambda = 200$ : 20,6 °C, un été chaud suffit.
- **Interprétation.** Une barre longue bloquée aux deux bouts flambe sous un faible échauffement : on la monte avec un bout coulissant, ou on la rend trapue.

## Exercice 6 — Le poteau de la potence à l'Eurocode 3

**Difficulté : 4/5**

Le bureau d'études vérifie le poteau de la potence avec l'Eurocode 3 (NF EN 1993-1-1), comme pour une charpente. Le poteau est un tube carré 150 × 150 × 8 fini à chaud, en S235, de 3 m, encastré en pied et libre en tête.

![Exercice 6, montage : la potence d'atelier, poteau en tube carré 150 × 150 × 8 (NF EN 10210, S235, fini à chaud) de 3 m encastré dans le sol et libre en tête, bras de 2 m, charge F = 4 905 N ; à droite, la section cotée avec ses axes y et z, même moment quadratique I = 1 490 cm⁴ autour des deux axes](img/flb-montage-ex3.svg)

On prend $f_y = R_e = 235$ MPa, $\gamma_{M1} = 1{,}0$ et, comme l'Eurocode 0 (NF EN 1990, bases de calcul) pour une charge variable, une charge pondérée $N_{Ed} = 1{,}5\,F$. Le tube, fini à chaud, suit la courbe $a$ ($\alpha = 0{,}21$) ; ses parois épaisses en font une section de classe 1 : elles ne voilent pas avant la plastification.

1. Calculer $N_{Ed}$.
2. Calculer l'élancement réduit $\bar{\lambda}$.
3. Calculer $\Phi$, puis le coefficient de réduction $\chi$.
4. Calculer $N_{b,Rd}$ et le taux de travail $N_{Ed}/N_{b,Rd}$ ; comparer avec Euler seul.
5. Le poteau est-il vérifié au flambement ? Qu'est-ce qui dimensionne ce poteau ?

**Solution**

1. **Charge.** $N_{Ed} = 1{,}5 \times 4\,905 \approx 7\,358$ N.
2. **Élancement réduit.** $\lambda \approx 104{,}0$, $\varepsilon = 1$, donc $\bar{\lambda} = 104{,}0/93{,}9 \approx 1{,}108$.
3. **Réduction.** $\Phi \approx 1{,}209$ et $\chi \approx 0{,}591$.
4. **Résistance.** $N_{b,Rd} \approx 621{,}8$ kN ; taux de travail $\approx 1{,}2$ %. Euler seul donnerait $1/\bar{\lambda}^2 \approx 0{,}815$ : les imperfections enlèvent environ 28 % de la charge critique.
5. **Décision.** Le poteau est très largement vérifié au flambement. C'est la [flexion composée](../fil-3-composees/flexion-traction-deviee.md) qui l'a dimensionné.

::: demonstration

**Données.** $F = 4\,905$ N ; $A = 4\,480$ mm² ; $I = 1\,490 \times 10^4$ mm⁴ ; $L_f = 6\,000$ mm ; $E = 210\,000$ MPa ; $f_y = 235$ MPa ; $\alpha = 0{,}21$ ; $\gamma_{M1} = 1{,}0$.

**On cherche.** $N_{Ed}$, $\bar{\lambda}$, $\Phi$, $\chi$, $N_{b,Rd}$ et le taux de travail.

**Raisonnement.** Démonstration directe : on applique pas à pas les formules de l'Eurocode 3 (clause `6.3.1`), de l'élancement réduit à la résistance au flambement.

:::: calcul Vérification du poteau à l'Eurocode 3
- [3] Charge pondérée et élancement réduit :

  $$N_{Ed} = 1{,}5\,F \qquad \bar{\lambda} = \sqrt{\frac{A\,f_y}{N_{cr}}} \qquad N_{cr} = \frac{\pi^2\,E\,I}{L_f^2}$$

- [3] Coefficient de réduction et résistance au flambement :

  $$\Phi = \frac{1 + \alpha\,(\bar{\lambda} - 0{,}2) + \bar{\lambda}^2}{2} \qquad \chi = \frac{1}{\Phi + \sqrt{\Phi^2 - \bar{\lambda}^2}} \qquad N_{b,Rd} = \frac{\chi\,A\,f_y}{\gamma_{M1}}$$

- [2] $N_{Ed} = 1{,}5 \times 4\,905 = 7\,357{,}5$ N. L'exemple travaillé donne $N_{cr} \approx 857\,833$ N.
- [2] $\bar{\lambda} = \sqrt{4\,480 \times 235/857\,833} \approx 1{,}108$.
- [4] Contrôle par l'autre formule : $\varepsilon = 1$ pour le S235 et $104{,}04/93{,}91 \approx 1{,}108$ ✓.
- [2] $0{,}21 \times 0{,}908 \approx 0{,}191$ et $1{,}108^2 \approx 1{,}227$, donc $\Phi \approx 2{,}418/2 \approx 1{,}209$.
- [2] $\sqrt{1{,}209^2 - 1{,}108^2} \approx 0{,}484$, donc $\chi \approx 1/1{,}693 \approx 0{,}591$.
- [2] Avec $\chi$ non arrondi : $N_{b,Rd} = 0{,}590\,662 \times 4\,480 \times 235 \approx 621\,849$ N.
- [4] Euler seul donnerait $1/1{,}227 \approx 0{,}815$. Or $0{,}591/0{,}815 \approx 0{,}725$ : les imperfections enlèvent environ 28 %.
- [1] Résultat :

  $$\chi \approx 0{,}591 \qquad N_{b,Rd} \approx 621{,}8 \text{ kN} \qquad \frac{7\,357{,}5}{621\,849} \approx 1{,}2\ \%$$

::::

**Conclusion.** Avec $\bar{\lambda} \approx 1{,}108$ et la courbe $a$, $\chi \approx 0{,}591$ et $N_{b,Rd} \approx 621{,}8$ kN, pour une charge pondérée de 7,36 kN : le poteau travaille à 1,2 % de sa résistance au flambement. Il est vérifié ; c'est la flexion qui le dimensionne.

:::

```python run
import math

YOUNG = 210000      # MPa
YIELD = 235         # MPa
AREA = 4480         # mm2
INERTIA = 1490e4    # mm4
BUCKLING_LENGTH = 6000  # mm
FORCE = 4905        # N
ALPHA_A = 0.21      # imperfection factor, buckling curve a
GAMMA_Q = 1.5       # load factor, variable action
GAMMA_M1 = 1.0      # partial factor, member buckling


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


n_ed = GAMMA_Q * FORCE
n_cr = math.pi ** 2 * YOUNG * INERTIA / BUCKLING_LENGTH ** 2
lam_bar = math.sqrt(AREA * YIELD / n_cr)
phi = 0.5 * (1 + ALPHA_A * (lam_bar - 0.2) + lam_bar ** 2)
chi = min(1.0, 1 / (phi + math.sqrt(phi ** 2 - lam_bar ** 2)))
n_b_rd = chi * AREA * YIELD / GAMMA_M1
print(f"N_Ed = {fr(n_ed)} N, N_cr = {fr(n_cr / 1000, 1)} kN")
print(f"élancement réduit = {fr(lam_bar, 3)},"
      f" Φ = {fr(phi, 3)}, χ = {fr(chi, 3)}")
print(f"N_b,Rd = {fr(n_b_rd / 1000, 1)} kN")
print(f"taux de travail = {fr(100 * n_ed / n_b_rd, 1)} %")
print(f"Euler seul : {fr(1 / lam_bar ** 2, 3)}")
```

![Exercice 6, graphe exact du coefficient de réduction χ en fonction de λ̄, courbe a de l'Eurocode 3 (α = 0,21, bleu) et Euler seul χ = 1/λ̄² plafonné à 1 (tirets gris) ; pour le poteau, λ̄ ≈ 1,108 : χ ≈ 0,591 sur la courbe a et 1/λ̄² ≈ 0,815 pour Euler](img/flb-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** La courbe $a$ part de $\chi = 1$ jusqu'à $\bar{\lambda} = 0{,}2$, puis descend.
- **Point orange.** À $\bar{\lambda} \approx 1{,}108$, on lit $\chi \approx 0{,}591$.
- **Point gris.** Euler seul donnerait $0{,}815$ : l'écart vertical, environ 28 % de la valeur d'Euler, est l'effet des imperfections.
- **Interprétation.** Le poteau est près de $\bar{\lambda} = 1$, là où l'écart avec Euler est le plus grand : l'Eurocode 3 est plus prudent que la formule d'Euler.

**Décision : le tube 150 × 150 × 8 est vérifié au flambement avec une très grande marge ($N_{Ed}/N_{b,Rd} \approx 1{,}2$ %). Le poteau reste dimensionné par la flexion composée. Une vérification complète combinerait les deux, ce que fait la clause `6.3.3` de l'Eurocode 3 (interaction flexion et compression).**

## Exercice 7 — La tige du vérin de la presse à emmancher (exercice pivot : choisir une tige de vérin au flambement)

**Difficulté : 5/5**

**Énoncé.** Une presse d'atelier emmanche des bagues avec un vérin hydraulique : piston de $D = 50$ mm, pression de service $p = 160$ bar. En fin de course, la tige sort de $L = 600$ mm du corps du vérin. Le fabricant la modélise comme une poutre encastrée dans le vérin et libre en tête : $L_f = 2L$.

La tige est un rond plein en acier ($E = 210\,000$ MPa, $R_e = 355$ MPa). Les diamètres de tige normalisés (ISO 3320) proches sont 32, 36 et 40 mm. On impose $s = 3$ au flambement.

1. Calculer l'effort $F$ du vérin.
2. Calculer le moment quadratique minimal de la tige, puis le diamètre minimal.
3. Choisir le diamètre normalisé ; vérifier le domaine d'Euler et la contrainte de compression.
4. Avec ce diamètre, quelle sortie de tige maximale peut-on admettre ?

![Exercice 7 : presse à emmancher, vérin dessiné couché : corps du vérin fixé au bâti (encastrement), piston D = 50 mm, huile à p = 160 bar ; tige ronde de diamètre d sortie de L = 600 mm, qui pousse la bague avec F ≈ 31,4 kN ; à droite, le modèle encastré-libre, déformée en quart d'onde et L_f = 2 L = 1 200 mm](img/flb-verin-montage.svg)

**Rappel.** [Puissance hydraulique et vérins](../../physique/fil-7-fluides/puissance-hydraulique-verins.md) : l'huile sous la pression $p$ pousse le piston de surface $S$ avec la force $F = p \times S$ ; 1 bar vaut $10^5$ Pa, soit 0,1 MPa.

**Rappel.** [Moments quadratiques](../fil-2-flexion/moments-quadratiques.md) : un disque de diamètre $d$ a pour moment quadratique $I = \pi d^4/64$ autour de tout diamètre.

**Solution**

1. **Effort.** $p = 16$ MPa et $S = \pi \times 50^2/4 \approx 1\,963{,}5$ mm² : $F \approx 31\,416$ N, soit 31,4 kN.
2. **Inertie minimale.** $I \geq s\,F\,L_f^2/(\pi^2 E) \approx 65\,481$ mm⁴, d'où $d \geq (64\,I/\pi)^{1/4} \approx 33{,}98$ mm.
3. **Choix.** La tige de 32 mm n'offre que $s \approx 2{,}36$ : refusée. Celle de 36 mm donne $P_{cr} \approx 118{,}7$ kN et $s \approx 3{,}78$. $\lambda \approx 133{,}3 \geq 76{,}4$ : Euler s'applique, et $\sigma \approx 30{,}9$ MPa.
4. **Sortie maximale.** $L_{f,\max} = \sqrt{\pi^2 E I/(s F)} \approx 1\,347$ mm, soit une sortie de 673 mm au plus.

**Décision : on retient la tige de 36 mm. Elle flambe sous 118,7 kN, 3,78 fois l'effort du vérin. La sortie ne doit pas dépasser 673 mm.**

::: demonstration

**Données.** $D = 50$ mm ; $p = 160$ bar $= 16$ MPa ; $L = 600$ mm ; $L_f = 2L = 1\,200$ mm ; $E = 210\,000$ MPa ; $R_e = 355$ MPa ; $s = 3$ ; diamètres 32, 36, 40 mm.

**On cherche.** $F$, $I_{\min}$, $d_{\min}$, le diamètre retenu et ses vérifications, puis la sortie maximale.

**Raisonnement.** Démonstration directe : la pression donne l'effort. La condition $F \leq P_{cr}/s$ donne le diamètre, puis, renversée, la longueur maximale. On vérifie aussi le domaine d'Euler.

:::: calcul Tige de vérin au flambement
- [3] Effort du vérin, avec $p$ en MPa, c'est-à-dire en N/mm² :

  $$F = p \times \frac{\pi\,D^2}{4}$$

- [3] Moment quadratique minimal, puis diamètre minimal, car $I = \pi d^4/64$ :

  $$I_{\min} = \frac{s\,F\,L_f^2}{\pi^2\,E} \qquad d_{\min} = \left(\frac{64\,I_{\min}}{\pi}\right)^{1/4}$$

- [4] Sortie maximale : on isole $L_f$ dans $s\,F = \pi^2 E I/L_f^2$, toutes les grandeurs étant positives :

  $$L_{\max} = \frac{L_{f,\max}}{2} = \frac{1}{2}\sqrt{\frac{\pi^2\,E\,I}{s\,F}}$$

- [2] $F = 16 \times \pi \times 50^2/4 \approx 31\,416$ N et $I_{\min} = 3 \times 31\,416 \times 1\,200^2/(\pi^2 \times 210\,000) \approx 65\,481$ mm⁴, d'où $d_{\min} \approx 33{,}98$ mm.
- [2] Tige de 32 mm : $I \approx 51\,472$ mm⁴, $P_{cr} \approx 74\,084$ N, $s \approx 2{,}36$. Refusée.
- [2] Tige de 36 mm : $I \approx 82\,448$ mm⁴, $P_{cr} \approx 118\,669$ N, $s = 118\,669/31\,416 \approx 3{,}78$. Admise.
- [2] $\lambda = 1\,200/(36/4) \approx 133{,}3$ et $\lambda_{\lim} = \pi\sqrt{210\,000/355} \approx 76{,}4$ : Euler s'applique. $\sigma = 31\,416/1\,017{,}9 \approx 30{,}9$ MPa.
- [2] $L_{f,\max} = \sqrt{\pi^2 \times 210\,000 \times 82\,448/(3 \times 31\,416)} \approx 1\,347$ mm.
- [1] Résultat :

  $$d = 36 \text{ mm} \qquad P_{cr} \approx 118{,}7 \text{ kN} \qquad L_{\max} \approx 673 \text{ mm}$$

::::

**Conclusion.** Le vérin pousse avec 31,4 kN. La tige de 36 mm est la plus petite qui convient : elle flambe sous 118,7 kN (3,78 fois l'effort), avec $\lambda \approx 133{,}3$ et 30,9 MPa seulement. Elle admet une sortie de 673 mm, au-delà des 600 mm de la presse.

:::

```python run
import math

YOUNG = 210000          # MPa
YIELD = 355             # MPa
PRESSURE = 16           # MPa (160 bar)
BORE = 50               # mm
STROKE_OUT = 600        # mm
LENGTH_FACTOR = 2       # fixed-free
SAFETY = 3
ROD_DIAMETERS = [32, 36, 40]    # mm, ISO 3320


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


force = PRESSURE * math.pi * BORE ** 2 / 4
buckling_length = LENGTH_FACTOR * STROKE_OUT
needed = SAFETY * force * buckling_length ** 2 / (math.pi ** 2 * YOUNG)
d_min = (64 * needed / math.pi) ** 0.25
print(f"F = {fr(force)} N, I minimal = {fr(needed)} mm⁴,"
      f" d minimal = {fr(d_min, 2)} mm")
limit = math.pi * math.sqrt(YOUNG / YIELD)
for diameter in ROD_DIAMETERS:
    inertia = math.pi * diameter ** 4 / 64
    critical = math.pi ** 2 * YOUNG * inertia / buckling_length ** 2
    slenderness = buckling_length / (diameter / 4)
    stress = force / (math.pi * diameter ** 2 / 4)
    print(f"d = {diameter} mm : Pcr = {fr(critical / 1000, 1)} kN,"
          f" s = {fr(critical / force, 2)}, λ = {fr(slenderness, 1)},"
          f" σ = {fr(stress, 1)} MPa")
chosen = ROD_DIAMETERS[1]
inertia = math.pi * chosen ** 4 / 64
max_length = math.sqrt(math.pi ** 2 * YOUNG * inertia / (SAFETY * force))
print(f"λ limite = {fr(limit, 1)}, tige de {chosen} mm :"
      f" sortie maximale = {fr(max_length / LENGTH_FACTOR)} mm")
```

![Exercice 7 : graphe exact du coefficient de sécurité s = P_cr / F de la tige encastrée-libre (L_f = 2 L, F ≈ 31,4 kN) en fonction de la sortie L de 300 à 1 000 mm, pour les tiges de 32 mm (rouge), 36 mm (bleu) et 40 mm (violet) ; tirets verts s = 3 ; à L = 600 mm, s ≈ 2,36 ; 3,78 et 5,76 ; la tige de 36 mm coupe s = 3 à L ≈ 673 mm](img/flb-verin-graphe.svg)

**Sur le graphe.**

- **Courbe rouge.** La tige de 32 mm passe sous $s = 3$ dès 532 mm de sortie : à 600 mm, $s \approx 2{,}36$.
- **Courbe bleue.** La tige de 36 mm donne $s \approx 3{,}78$ à 600 mm et coupe les tirets verts à 673 mm.
- **Courbe violette.** La tige de 40 mm laisse une grande marge ($s \approx 5{,}76$), pour une tige plus lourde.
- **Interprétation.** $s$ décroît comme $1/L^2$ : c'est la course du vérin, plus que sa pression, qui fixe le diamètre de la tige.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un poteau de 2 m est encastré en pied et libre en tête. Quelle est sa longueur de flambement ?
2. Une barre articulée aux deux bouts devient encastrée aux deux bouts. Par combien sa charge critique est-elle multipliée ?
3. Une barre en S235 a un élancement de 60. Peut-on utiliser la formule d'Euler ?
4. On double le diamètre d'un rond plein. Par combien sa charge critique est-elle multipliée ?
5. Cette question vient du cours sur la traction et la compression. Une cale de 200 mm² est comprimée par 20 kN. Que vaut la contrainte, et est-elle admise si la limite pratique est de 78,3 MPa ?

**Solution**

1. **4 m.** La déformée est un quart d'onde : il en faut deux pour une demi-onde. À revoir : [La longueur de flambement selon les appuis](#la-longueur-de-flambement-selon-les-appuis).
2. **Par 4.** La longueur de flambement est divisée par 2, et elle intervient au carré. À revoir : [La charge critique d'Euler](#la-charge-critique-d-euler).
3. **Non.** La limite est 93,9 pour cet acier. À revoir : [La contrainte critique et la limite de validité d'Euler](#la-contrainte-critique-et-la-limite-de-validite-d-euler).
4. **Par 16.** Le moment quadratique varie comme la puissance quatre du diamètre. À revoir : [Le rayon de giration et l'élancement](#le-rayon-de-giration-et-l-elancement).
5. **100 MPa, refusée.** 20 000 N divisés par 200 mm². À revoir : [Traction et compression](../fil-1-bases/traction-compression.md).

## L'essentiel

- Une poutre comprimée élancée perd sa stabilité : elle flambe pour une charge critique qui dépend de $E$, $I$ et $L_f$, pas de $R_e$.
- L'équation de la poutre bi-articulée, écrite sur la poutre déformée :
  - $\boldsymbol{E\,I\,y'' + P\,y = 0}$
- La charge critique d'Euler, avec le plus petit $I$ :
  - $\boldsymbol{P_{cr} = \pi^2 E I / L_f^2}$
- La longueur de flambement selon les appuis : encastré-libre, articulé-articulé, encastré-articulé, encastré-encastré :
  - $\boldsymbol{L_f = 2L \;;\; L \;;\; 0{,}7L \;;\; 0{,}5L}$
- Rayon de giration et élancement :
  - $\boldsymbol{i = \sqrt{I/S}}$
  - $\boldsymbol{\lambda = L_f / i}$
- Contrainte critique et domaine d'Euler (93,9 pour le S235) :
  - $\boldsymbol{\sigma_{cr} = \pi^2 E / \lambda^2}$
  - $\boldsymbol{\lambda \geq \lambda_{\lim} = \pi\sqrt{E/R_e}}$
- Condition de sécurité d'une pièce élancée :
  - $\boldsymbol{P \leq P_{cr}/s}$
- Eurocode 3 : réduction par les imperfections, courbe $a$ pour les tubes finis à chaud en S235 :
  - $\boldsymbol{N_{b,Rd} = \chi\,A\,f_y / \gamma_{M1}}$
- En GMP : poteaux, barres comprimées de treillis, tiges de vérins, colonnes de presses.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver la longueur de flambement | tableau des appuis : $2L$, $L$, $0{,}7L$, $0{,}5L$ | Les formules, exercice 2 |
| Calculer la charge critique | $P_{cr} = \pi^2 E I/L_f^2$, avec le plus petit $I$ | Exemple travaillé |
| Savoir si Euler s'applique | $\lambda = L_f/i \geq \lambda_{\lim} = \pi\sqrt{E/R_e}$ | Exercices 1 et 2 |
| Choisir une barre comprimée de treillis | $I \geq s\,P\,L_f^2/(\pi^2 E)$ | Exercices 3 et 7 |
| Vérifier un poteau à l'Eurocode 3 | $\bar{\lambda}$, $\Phi$, $\chi$, puis $N_{Ed} \leq \chi A f_y/\gamma_{M1}$ | Exercice 6 |
| Comparer deux sections de même masse | à aire égale, éloigner la matière de l'axe : $I$ et $i$ augmentent | Exercice 4 |
| Prévoir le flambement d'une barre bloquée qui chauffe | $N = E\,S\,\alpha\,\Delta\theta$, flambement pour $\Delta\theta_{cr} = \pi^2/(\alpha\,\lambda^2)$ | Exercice 5 |
| Trouver la sortie maximale d'une tige de vérin | $L_{f,\max} = \sqrt{\pi^2 E I/(s F)}$, avec $F = p\,S$ | Exercice 7 |
| Démontrer la formule d'Euler | $E\,I\,y'' = -P\,y$, solution en sinus, $\sin(kL) = 0$ | Les formules |

# Ressources et liens

## Sources du cours

- [Frédéric Golay, *Résistance des matériaux*, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : flambement (p. 66 à 73).
- [Loris Saufnay et Jean-François Demonceau, université de Liège, 2024 (PDF, en anglais)](https://orbi.uliege.be/bitstream/2268/320174/1/_78-Flexural%20buckling%20of%20mild%20and%20high-strength%20steel%20hot-rolled%20sections.pdf) : courbes de flambement de l'Eurocode 3 (p. 1 et 2).
- [The Steel Construction Institute, P374, *Worked Examples – Hollow Sections* (PDF, en anglais)](https://www.steelconstruction.info/images/6/6b/SCI_P374.pdf) : poteau en tube articulé aux deux bouts (p. 18 à 20), vérifié avec l'Eurocode 3.
- [Tata Steel — Blue Book, tubes carrés EN 10210 (S, I, i)](https://tatasteeleurope.com/construction/products/tube/structural-hollow-sections/blue-book/shs/celsius-s460nh)
- [Tata Steel — Blue Book, tubes ronds EN 10210 (S, I, i)](https://www.tatasteeluk.com/construction/products/tube/structural-hollow-sections/blue-book/chs/celsius-s460nh)

## Vidéos et liens

- [Vidéo — Frederic Bruyere : le flambage et la charge critique d'Euler](https://www.youtube.com/watch?v=-1nqYEEy90s)
- [Vidéo — Pierre Latteur : mécanique des structures, flambement](https://www.youtube.com/watch?v=l2mpDjKSh-4)
- [Vidéo — Oussama Rouchdi : Eurocode 3, compression et flambement](https://www.youtube.com/watch?v=oScfGcMizNU)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
