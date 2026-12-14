---
titre: Flambement des poutres comprimées
niveau: avance
classe: BAC+3
tags: [but-gmp, R5.02, flambement, charge critique d'Euler, longueur de flambement, rayon de giration, élancement, Eurocode 3, poteau]
ordre: 1
resume: Une poutre longue et fine comprimée ne casse pas, elle fléchit d'un coup sur le côté. On démontre la charge critique d'Euler Pcr = π² E I / Lf² par l'équation E I y″ = −P y, puis on règle la longueur de flambement selon les appuis, on calcule le rayon de giration, l'élancement λ et la contrainte critique, avec la limite de validité λlim ≈ 93,9 pour le S235. Approfondissement sur les courbes de flambement de l'Eurocode 3. Application au poteau de la potence et à une barre de treillis.
---

> **Fil rouge 4 (stabilité, hyperstatisme et énergie)** · **Vient de** : [traction et compression](../fil-1-bases/traction-compression.md), [flexion composée et flexion déviée](../fil-3-composees/flexion-traction-deviee.md) (le poteau de la potence), [déformée et flèche](../fil-2-flexion/deformee-fleche.md) (E I y″ = M_fz) · outil maths : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) (second ordre) · **Sert à** : [treillis plans](treillis-plans.md) (barres comprimées), [énergie, Castigliano et Ménabréa](energie-castigliano-menabrea.md) (bras comprimé par un tirant)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R5.02 « Dimensionnement des Structures » (stabilité des poutres comprimées : flambement, charge critique d'Euler, longueur de flambement, élancement, vérification d'un poteau)

# Ce que la notion représente

## Résister ou rester stable

Posez une règle en plastique debout sur la table et appuyez sur le bout avec un doigt. Elle ne s'écrase pas : d'un coup, elle se courbe sur le côté. Une cale courte en acier, elle, ne bouge pas tant que la contrainte reste sous la limite élastique.

Jusqu'ici, au cours de [traction et compression](../fil-1-bases/traction-compression.md), on vérifiait la **résistance** : $|\sigma| = P/S \leq R_{pe}$. Pour une pièce comprimée **élancée** (longue et fine), un autre phénomène arrive bien avant : le **flambement**.

Le **flambement** est la perte de **stabilité** d'une poutre comprimée : au-delà d'une charge appelée **charge critique** $P_{cr}$, la forme droite n'est plus une position d'équilibre stable, et la poutre fléchit brusquement sur le côté.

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

> **À retenir** : une poutre comprimée élancée ne casse pas, elle **flambe** pour $P = P_{cr} = \pi^2 E I / L_f^2$ ; la charge critique dépend de $E$, de $I$ et de la longueur de flambement, pas de $R_e$.

::: facile
Le poteau de la potence est comprimé : on vérifie sa stabilité.
Il est gros et court : il est très loin de flamber.
Une barre fine de treillis, elle, peut flamber.
:::

# Les formules

## L'équation de la poutre comprimée

On étudie le cas de référence : une poutre droite de longueur $L$, **articulée** en $A$ ($x = 0$) et posée sur un **appui simple** en $B$ ($x = L$), comprimée par deux forces opposées d'intensité $P > 0$. L'effort normal vaut $N = -P$. On cherche s'il existe une position d'équilibre **fléchie**, de déformée $y(x)$.

Contrairement aux cours précédents, on écrit l'équilibre sur la poutre **déformée** : c'est le petit déplacement $y$ qui crée le moment.

$$E\,I\,y''(x) + P\,y(x) = 0$$

**Ce que cela représente.**

- **Données.** La force $P$, le module $E$ et le plus petit moment quadratique $I$ de la section.
- **Méthode.** Le moment fléchissant vaut $M_{fz}(x) = -P\,y(x)$, et la [déformée](../fil-2-flexion/deformee-fleche.md) s'écrit $E\,I\,y'' = M_{fz}$.
- **Résultat.** $E\,I\,y'' = -P\,y$ : une équation différentielle linéaire du second ordre, à coefficients constants.
- **Interprétation.** Plus la poutre s'écarte, plus le moment grandit : la flexion entretient la flexion.

![Poutre bi-articulée comprimée, dessinée couchée (x le long de la poutre, y vers le haut) : 1. articulation en A, appui simple en B, force P en B qui pousse vers A et réaction P en A qui pousse vers B (sens réels), déformée y(x) en demi-sinusoïde très agrandie ; 2. partie I isolée de A à la coupure en G : en A la force P vers la droite, en G l'effort normal N = −P (sens réel, vers A) et le moment M_fz = −P y (arc horaire, sens réel, de valeur P y)](img/flb-biarticulee.svg)

Sur le dessin 2, les deux actions en $G$ sont tracées dans leur **sens réel**. Pour $y > 0$, $M_{fz} = -P\,y$ est négatif : l'arc tourne dans le sens horaire, opposé au sens positif autour de $\vec{z}$ (vers le lecteur).

::: demonstration

**Données.** Poutre bi-articulée de longueur $L$, section de moment quadratique $I$, module $E$ ; force de compression $P > 0$ ; déformée $y(x)$, avec $y(0) = 0$ et $y(L) = 0$.

**On cherche.** Les valeurs de $P$ pour lesquelles une déformée $y(x)$ non nulle est possible.

**Raisonnement.** Démonstration directe : on écrit le torseur de cohésion sur la poutre déformée, puis la loi de la déformée, et l'on résout l'équation différentielle avec ses conditions aux appuis.

:::: calcul Charge critique d'une poutre bi-articulée
- [3] On isole la partie I, de $A$ à la coupure en $G(x\,;\,y)$. La seule action extérieure sur I est la réaction en $A$, $P\,\vec{x}$ : l'appui simple en $B$ et l'articulation en $A$ ne portent pas d'effort transversal, car aucune charge n'est transversale.
- [4] Moment en $G$ de cette force, avec $\overrightarrow{GA} = -x\,\vec{x} - y\,\vec{y}$ :

  $$\overrightarrow{GA} \wedge P\,\vec{x} = -y\,P\,(\vec{y} \wedge \vec{x}) = P\,y\,\vec{z}$$

- [3] Le torseur de cohésion est l'opposé des actions extérieures sur I, d'où :

  $$N = -P \qquad M_{fz}(x) = -P\,y(x)$$

- [3] La loi de la déformée, $E\,I\,y'' = M_{fz}$, donne :

  $$E\,I\,y''(x) = -P\,y(x)$$

- [4] On divise par $E\,I > 0$ et l'on pose $k^2 = P/(E\,I)$, avec $k > 0$ :

  $$y''(x) + k^2\,y(x) = 0$$

- [4] Équation caractéristique : $r^2 + k^2 = 0$, de racines $r = \pm\,i\,k$ ; le cours d'[équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) donne les solutions réelles :

  $$y(x) = A\cos(k\,x) + B\sin(k\,x)$$

- [3] Appui en $A$ : $y(0) = 0$ ; or $\cos 0 = 1$ et $\sin 0 = 0$, donc $A = 0$.
- [3] Appui en $B$ : $y(L) = 0$, donc :

  $$B\sin(k\,L) = 0$$

- [4] Si $B = 0$, la poutre reste droite. Une déformée non nulle demande $B \neq 0$, donc $\sin(k\,L) = 0$, soit $k\,L = n\,\pi$ avec $n$ entier, $n \geq 1$ car $k > 0$.
- [4] On élève au carré et l'on remplace $k^2 = P/(E\,I)$ :

  $$\frac{P}{E\,I} = \frac{n^2\pi^2}{L^2}$$

- [2] La plus petite charge est obtenue pour $n = 1$ : c'est la première que la poutre rencontre quand $P$ augmente.
- [1] Résultat :

  $$P_{cr} = \frac{\pi^2\,E\,I}{L^2} \qquad y(x) = B\sin\left(\frac{\pi\,x}{L}\right)$$

::::

**Conclusion.** Une déformée fléchie existe seulement pour $P = P_{cr} = \pi^2 E I / L^2$, en N avec $E$ en MPa, $I$ en mm⁴ et $L$ en mm ; elle a la forme d'une demi-sinusoïde, d'amplitude $B$ que cette théorie linéaire ne fixe pas.

:::

## La charge critique d'Euler

La charge trouvée s'appelle la **charge critique d'Euler**, du nom du mathématicien suisse qui l'a établie en 1744. Pour la poutre bi-articulée :

$$P_{cr} = \frac{\pi^2\,E\,I}{L^2}$$

**Ce que cela représente.**

- **Données.** Tube 150 × 150 × 8, $I = 1\,490 \times 10^4$ mm⁴, $E = 210\,000$ MPa, longueur $L = 6\,000$ mm entre articulations.
- **Méthode.** $P_{cr} = \pi^2 \times 210\,000 \times 1\,490 \times 10^4 / 6\,000^2$.
- **Résultat.** $P_{cr} \approx 857\,833$ N, soit 857,8 kN.
- **Interprétation.** $L$ est au carré : une poutre 2 fois plus longue flambe sous une charge 4 fois plus petite.

$I$ est le **plus petit** des deux moments quadratiques de la section, $I_{Gy}$ ou $I_{Gz}$ : la poutre flambe autour de l'axe où elle est la plus souple. Pour le tube carré, les deux sont égaux.

## La longueur de flambement selon les appuis

Les appuis changent la forme de la déformée. On se ramène au cas bi-articulé avec la **longueur de flambement** $L_f$ : la longueur de la demi-sinusoïde, c'est-à-dire la distance entre deux points d'inflexion de la déformée (là où le moment est nul).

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

Le cas du poteau de la potence, encastré en pied et libre en tête, se démontre comme le cas bi-articulé : on écrit la déformée et l'on cherche quand elle peut être non nulle. La démonstration confirme l'argument de l'image symétrique.

::: demonstration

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

:::

La vérification en Python retrouve les deux coefficients : $\pi/(\pi/2) = 2$ pour l'encastré-libre, et la racine de $\tan(k\,L) = k\,L$ pour l'encastré-articulé, cherchée par dichotomie.

```python run
import math

# Fixed-free column: smallest positive root of cos(kL) = 0
kl_free = math.pi / 2
print(f"encastré-libre : kL = {kl_free:.4f}, Lf/L = {math.pi / kl_free:.3f}")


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
print(f"encastré-articulé : kL = {kl_pinned:.3f}, "
      f"Lf/L = {math.pi / kl_pinned:.3f}")
print(f"point d'inflexion à {1 - math.pi / kl_pinned:.2f} L du pied")
```

Le coefficient 0,7 est arrondi : le calcul exact donne $k\,L \approx 4{,}493$, solution de $\tan(k\,L) = k\,L$, d'où $L_f = \pi/k \approx 0{,}699\,L$. Un encastrement réel n'est jamais parfait ; le bureau d'études reste donc prudent avec les cas encastrés.

## Le rayon de giration et l'élancement

Pour comparer des poutres de sections différentes, on résume la section par une longueur, le **rayon de giration** $i$, puis la poutre par un nombre sans unité, l'**élancement** $\lambda$ :

$$i = \sqrt{\frac{I}{S}} \qquad \lambda = \frac{L_f}{i}$$

**Ce que cela représente.**

- **Données.** Tube 150 × 150 × 8 : $I = 1\,490 \times 10^4$ mm⁴, $S = 4\,480$ mm², $L_f = 6\,000$ mm.
- **Méthode.** $i = \sqrt{1\,490 \times 10^4 / 4\,480}$, puis $\lambda = 6\,000 / i$.
- **Résultat.** $i \approx 57{,}7$ mm (le catalogue donne 5,77 cm) et $\lambda \approx 104{,}0$.
- **Interprétation.** $i$ est la distance au centre où il faudrait concentrer toute l'aire pour garder le même $I$ ; plus $\lambda$ est grand, plus la poutre est élancée.

## La contrainte critique et la limite de validité d'Euler

On divise la charge critique par l'aire de la section : avec $I = S\,i^2$, la **contrainte critique** ne dépend plus que de $E$ et de l'élancement.

$$\sigma_{cr} = \frac{P_{cr}}{S} = \frac{\pi^2\,E}{\lambda^2}$$

:::: calcul Contrainte critique et élancement limite
- [3] On remplace $I = S\,i^2$, tiré de la définition de $i$, dans $P_{cr}$ :

  $$\sigma_{cr} = \frac{\pi^2\,E\,S\,i^2}{S\,L_f^2}$$

- [4] On simplifie par $S$, non nul, et l'on reconnaît $L_f^2/i^2 = \lambda^2$ : $\sigma_{cr} = \pi^2 E/\lambda^2$.
- [3] Euler suppose le matériau élastique jusqu'au flambement. Il faut donc $\sigma_{cr} \leq R_e$ :

  $$\frac{\pi^2\,E}{\lambda^2} \leq R_e$$

- [4] On multiplie par $\lambda^2 > 0$, on divise par $R_e > 0$ : le sens ne change pas ; on prend la racine carrée, croissante sur les nombres positifs.
- [4] Application numérique pour le S235 : $\sqrt{210\,000/235} \approx 29{,}89$, puis $\pi \times 29{,}89 \approx 93{,}9$.
- [1] Résultat :

  $$\lambda \geq \lambda_{\lim} = \pi\sqrt{\frac{E}{R_e}} \approx 93{,}9 \text{ pour le S235}$$

::::

**Ce que cela représente.**

- **Données.** Acier S235 : $E = 210\,000$ MPa, $R_e = 235$ MPa ; poteau de la potence, $\lambda \approx 104{,}0$.
- **Méthode.** $\sigma_{cr} = \pi^2 \times 210\,000 / 104{,}0^2$ et $\lambda_{\lim} = \pi\sqrt{210\,000/235}$.
- **Résultat.** $\sigma_{cr} \approx 191{,}5$ MPa $< R_e$, et $\lambda = 104{,}0 \geq \lambda_{\lim} \approx 93{,}9$ : Euler s'applique.
- **Interprétation.** Pour $\lambda < 93{,}9$, l'hyperbole d'Euler dépasse $R_e$ : la pièce est **courte**, c'est la résistance qui limite.

![Contrainte critique d'Euler σ_cr = π² E / λ² en fonction de l'élancement λ, acier S235, graphe exact : l'hyperbole coupe le palier R_e = 235 MPa en λ_lim ≈ 93,9 ; à droite, pièce élancée, Euler s'applique (trait plein) ; à gauche, pièce courte, l'hyperbole (tirets) dépasse R_e et c'est la résistance qui limite](img/flb-hyperbole.svg)

## La condition de sécurité au flambement

On garde une marge entre la charge réelle et la charge critique. Avec le coefficient de sécurité $s = 3$ du fil rouge, choix pédagogique pour un appareil de levage, une pièce élancée ($\lambda \geq \lambda_{\lim}$) est vérifiée si :

$$P \leq \frac{P_{cr}}{s}$$

**Ce que cela représente.**

- **Données.** Poteau de la potence : $P = F = 4\,905$ N, $P_{cr} \approx 857\,833$ N, $s = 3$.
- **Méthode.** $P_{cr}/s = 857\,833/3$, que l'on compare à $P$.
- **Résultat.** $P_{cr}/s \approx 285\,944$ N $\geq 4\,905$ N : la condition est vérifiée.
- **Interprétation.** Une pièce courte ($\lambda < \lambda_{\lim}$) se vérifie en résistance, $|\sigma| \leq R_{pe}$, ou avec l'Eurocode 3, qui couvre tous les élancements.

## Approfondissement : les courbes de flambement de l'Eurocode 3

Un poteau réel n'est jamais parfaitement droit, sa charge n'est jamais parfaitement centrée, et le laminage laisse des **contraintes résiduelles** dans l'acier. Il flambe donc avant $P_{cr}$, surtout près de $\lambda_{\lim}$. L'Eurocode 3 (NF EN 1993-1-1, clause `6.3.1`) en tient compte avec un **coefficient de réduction** $\chi \leq 1$.

On calcule d'abord l'**élancement réduit** $\bar{\lambda}$, puis $\chi$ par la formule des **courbes de flambement**. L'Eurocode note $A$ l'aire (notre $S$), $f_y = R_e$ la limite élastique, $N_{cr} = P_{cr}$ la charge critique d'Euler, et $\varepsilon = \sqrt{235/f_y}$ :

$$\bar{\lambda} = \sqrt{\frac{A\,f_y}{N_{cr}}} = \frac{\lambda}{93{,}9\,\varepsilon}$$

Puis le coefficient de réduction, en deux temps :

$$\Phi = 0{,}5\left[1 + \alpha\left(\bar{\lambda} - 0{,}2\right) + \bar{\lambda}^2\right] \qquad \chi = \frac{1}{\Phi + \sqrt{\Phi^2 - \bar{\lambda}^2}} \leq 1$$

La **classe** d'une section dit si ses parois peuvent cloquer (voiler) avant la plastification ; en classe 1, 2 ou 3, elles tiennent jusqu'à $f_y$.

La **résistance au flambement** d'une telle section vaut alors $N_{b,Rd} = \chi\,A\,f_y/\gamma_{M1}$, et l'on vérifie $N_{Ed} \leq N_{b,Rd}$, où $N_{Ed}$ est l'effort de compression **pondéré** (majoré par un coefficient de sécurité sur la charge). La valeur recommandée de $\gamma_{M1}$ est 1,0.

| Courbe | $a_0$ | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|---|
| Facteur d'imperfection $\alpha$ | 0,13 | 0,21 | 0,34 | 0,49 | 0,76 |

**Ce que cela représente.**

- **Données.** Le facteur d'imperfection $\alpha$ dépend du type de profil : les **tubes finis à chaud** (NF EN 10210) en S235 à S420 suivent la courbe $a$, les tubes formés à froid la courbe $c$.
- **Méthode.** Pour $\bar{\lambda} \leq 0{,}2$, $\Phi = 0{,}5(1 + \bar{\lambda}^2)$ et $\chi = 1$ : pas de réduction.
- **Résultat.** Pour $\bar{\lambda}$ grand, $\chi$ rejoint la courbe d'Euler, $\chi \approx 1/\bar{\lambda}^2$.
- **Interprétation.** L'écart avec Euler est le plus grand vers $\bar{\lambda} = 1$, soit $\lambda \approx \lambda_{\lim}$ : là, imperfections et plasticité se cumulent.

![Courbes de flambement de l'Eurocode 3, graphe exact de χ en fonction de λ̄ de 0 à 3, pour α = 0,13 (a0), 0,21 (a), 0,34 (b), 0,49 (c) et 0,76 (d) ; tirets gris : Euler seul χ = 1/λ̄², plafonné à 1 ; χ = 1 jusqu'à λ̄ = 0,2 ; les tubes finis à chaud S235 à S420 suivent la courbe a](img/flb-courbes-ec3.svg)

Prudence : ces valeurs sont relevées dans des documents techniques qui citent la norme ([steelcalculator](https://steelcalculator-dev.pages.dev/reference/uk-column-buckling/), [université de Liège](https://orbi.uliege.be/bitstream/2268/320174/1/_78-Flexural%20buckling%20of%20mild%20and%20high-strength%20steel%20hot-rolled%20sections.pdf)). Pour un vrai projet, on lit le tableau `6.2` de la norme et son annexe nationale française.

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
    D["Poteau de la potence<br/>(fil 3)"] --> F
    F --> T["Treillis plans :<br/>barres comprimées"]
    F --> H["Castigliano, Ménabréa :<br/>bras comprimé<br/>par un tirant"]
```

Le flambement réunit des outils déjà vus :

- la [compression](../fil-1-bases/traction-compression.md) donnait la condition de résistance d'une pièce courte ; ce cours dit quand elle ne suffit plus ;
- la [déformée](../fil-2-flexion/deformee-fleche.md) donne la loi $E\,I\,y'' = M_{fz}$, écrite ici sur la poutre déformée ;
- les [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) du second ordre donnent la solution en sinus ;
- la [flexion composée](../fil-3-composees/flexion-traction-deviee.md) a choisi le tube 150 × 150 × 8 du poteau, qu'on vérifie ici.

Dans la suite du fil 4, les [treillis plans](treillis-plans.md) ont des barres tendues et des barres comprimées : chaque barre comprimée se vérifie au flambement, avec $L_f$ égale à la longueur de la barre entre deux nœuds articulés.

Au cours d'[énergie, Castigliano et Ménabréa](energie-castigliano-menabrea.md), un tirant soulage le bras de la potence mais le comprime d'environ 7,6 kN : ce bras se vérifie lui aussi au flambement.

# Exemple travaillé

**Le poteau de la potence est un tube carré 150 × 150 × 8 (NF EN 10210, S235) de $L = 3$ m, encastré dans le sol et libre en tête. Il porte au plus $P = F = 4\,905$ N ; on néglige son poids propre. Va-t-il flamber ?**

Les caractéristiques du tube viennent du catalogue Tata Steel (Blue Book, tubes carrés EN 10210), comme au fil 3 : $S = 44{,}8$ cm², $I = 1\,490$ cm⁴, $i = 5{,}77$ cm.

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

**Étape 6, interpréter.** Le tube 150 × 150 × 8 a été choisi pour la **flexion** du poteau (fil 3), qui demande une grande inertie. Cette inertie le rend aussi très stable. Le cas est différent pour une barre fine de treillis : c'est l'exercice 2.

# Pièges classiques

> **Piège classique** : prendre la longueur réelle au lieu de la longueur de flambement. Pour le poteau encastré-libre de 3 m, prendre $L_f = 3$ m donne $P_{cr} \approx 3\,431$ kN, 4 fois trop. On lit toujours les appuis et l'on écrit $L_f$ avant tout calcul.

> **Piège n°2** : appliquer Euler à une pièce courte. Le même tube articulé aux deux bouts sur 3 m a $\lambda \approx 52{,}0 < 93{,}9$ ; Euler donnerait $\sigma_{cr} \approx 766$ MPa, plus de 3 fois $R_e$. On calcule toujours $\lambda$ et on le compare à $\lambda_{\lim}$ ; sous la limite, on vérifie en résistance ou avec l'Eurocode 3.

> **Piège n°3** : prendre le grand moment quadratique. Un plat de 10 × 60 mm a $I = 180\,000$ mm⁴ sur champ, mais seulement $5\,000$ mm⁴ à plat : il flambe à plat, avec une charge critique 36 fois plus petite. On prend toujours le plus petit $I$ de la section.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le même poteau, quatre façons de le tenir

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
- [3] On multiplie $L$ par le coefficient de chaque appui :

  $$L_f = 2 \times 3\,000 = 6\,000 \text{ mm} \qquad L_f = 3\,000 \text{ mm}$$

- [4] Les deux cas encastrés donnent $0{,}7 \times 3\,000 = 2\,100$ mm et $0{,}5 \times 3\,000 = 1\,500$ mm.
- [3] On divise chaque $L_f$ par $i$, par la définition $\lambda = L_f/i$ :

  $$\lambda = \frac{6\,000}{57{,}67} \approx 104{,}0 \qquad \lambda = \frac{3\,000}{57{,}67} \approx 52{,}0$$

- [4] De même, $2\,100/57{,}67 \approx 36{,}4$ et $1\,500/57{,}67 \approx 26{,}0$ ; seul $104{,}0$ dépasse $93{,}9$.
- [3] Cas articulé-articulé, formule d'Euler avec $L_f = 3\,000$ mm :

  $$P_{cr} = \frac{\pi^2 \times 210\,000 \times 1\,490 \times 10^4}{3\,000^2} \approx 3\,431\,333 \text{ N}$$

- [4] On divise par $S = 4\,480$ mm² : $\sigma_{cr} \approx 765{,}9$ MPa, plus de 3 fois $R_e = 235$ MPa.
- [1] Résultat :

  $$\lambda \approx 104{,}0 \;;\; 52{,}0 \;;\; 36{,}4 \;;\; 26{,}0 \qquad \sigma_{cr} \approx 765{,}9 \text{ MPa} > R_e$$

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

gyration = math.sqrt(INERTIA / AREA)
slenderness_limit = math.pi * math.sqrt(YOUNG / YIELD)
print(f"i = {gyration:.2f} mm, lambda lim = {slenderness_limit:.1f}")
for name, ratio in CASES:
    buckling_length = ratio * LENGTH
    slenderness = buckling_length / gyration
    domain = "Euler" if slenderness >= slenderness_limit else "pièce courte"
    print(f"{name} : Lf = {buckling_length:.0f} mm, "
          f"lambda = {slenderness:.1f} ({domain})")
p_cr = math.pi ** 2 * YOUNG * INERTIA / LENGTH ** 2
print(f"articulé : Pcr = {p_cr / 1000:.0f} kN, "
      f"sigma cr = {p_cr / AREA:.1f} MPa")
```

![Exercice 1, tube 150 × 150 × 8 de L = 3 m (i ≈ 57,7 mm), élancement λ = L_f / i pour les quatre appuis, diagramme exact : encastré-libre 104,0 ; articulé-articulé 52,0 ; encastré-articulé 36,4 ; encastré-encastré 26,0 ; tirets rouges λ_lim = 93,9 ; seul le cas encastré-libre est au-dessus, dans le domaine d'Euler](img/flb-graphe-ex1.svg)

**Sur le graphe.**

- **Barre bleue.** Encastré-libre, $\lambda \approx 104{,}0$ : au-dessus des tirets, domaine d'Euler.
- **Barres grises.** Les trois autres appuis raccourcissent $L_f$ : $\lambda$ tombe à 52,0, 36,4 et 26,0.
- **Tirets rouges.** $\lambda_{\lim} \approx 93{,}9$, la frontière entre pièce élancée et pièce courte pour le S235.
- **Interprétation.** Tenir la tête du poteau (par un hauban, par exemple) le rend si trapu que le flambement disparaît derrière la résistance.

## Exercice 2 — La jambe de force d'un bras en treillis

On remplace le bras plein de la potence par un treillis léger : une barre horizontale $AB$ de 2 m en haut du poteau et une **jambe de force** $CB$, du point $C$ situé 1,5 m sous $A$ jusqu'au bout $B$. Les nœuds $A$, $B$ et $C$ sont articulés. La charge $F = 4\,905$ N est en $B$.

![Exercice 2, bras de potence en treillis à l'échelle : poteau de 3 m ; barre horizontale AB de 2 m en haut du poteau ; jambe de force CB, du point C 1,5 m sous A au bout B ; nœuds articulés ; F = 4 905 N en B vers le bas ; CB = 2,5 m](img/flb-treillis.svg)

La jambe de force est un tube rond fini à chaud (NF EN 10210), en S235. Catalogue Tata Steel (Blue Book, tubes ronds) : 42,4 × 3,2, $S = 3{,}94$ cm², $I = 7{,}62$ cm⁴ ; 48,3 × 3,2, $S = 4{,}53$ cm², $I = 11{,}6$ cm⁴. On prend $s = 3$.

1. Calculer la longueur de $CB$ et l'intensité $P$ de l'effort de compression dans la jambe de force.
2. Calculer le moment quadratique minimal pour que $P \leq P_{cr}/s$.
3. Choisir le tube le plus léger, puis vérifier que la formule d'Euler s'applique et que la contrainte reste sous $R_{pe}$.

**Solution**

1. **Effort.** $CB = 2{,}5$ m ; l'équilibre du nœud $B$ donne $P = 8\,175$ N (compression) et 6 540 N de traction dans $AB$.
2. **Inertie minimale.** $I \geq s\,P\,L_f^2/(\pi^2 E) \approx 73\,955$ mm⁴, soit 7,40 cm⁴.
3. **Choix.** Le tube 42,4 × 3,2 ($I = 7{,}62$ cm⁴) convient : $P_{cr} \approx 25{,}3$ kN, $\lambda \approx 179{,}8 \geq 93{,}9$ et $\sigma \approx 20{,}7$ MPa $\leq 78{,}3$ MPa.

::: demonstration

**Données.** $AB = 2\,000$ mm ; $AC = 1\,500$ mm ; $F = 4\,905$ N ; on note $P$ l'intensité de la compression, comme dans le cours, pour ne pas la confondre avec le point $C$ ; nœuds articulés ; $E = 210\,000$ MPa ; $R_e = 235$ MPa ; $s = 3$, d'où $R_{pe} \approx 78{,}33$ MPa.

**On cherche.** L'intensité $P$ de la compression dans $CB$, l'inertie minimale $I_{\min}$, puis le tube et ses vérifications.

**Raisonnement.** Démonstration directe : le PFS appliqué au nœud $B$ donne l'effort dans la barre, la condition $P \leq P_{cr}/s$ donne l'inertie, puis on vérifie l'élancement et la contrainte.

:::: calcul Jambe de force du treillis
- [3] Le triangle $ABC$ est rectangle en $A$ : d'après le théorème de Pythagore,

  $$CB = \sqrt{2\,000^2 + 1\,500^2} = 2\,500 \text{ mm}$$

- [4] Nœuds articulés : chaque barre ne porte qu'un effort normal, dirigé suivant la barre ; la barre $CB$ est articulée aux deux bouts, donc $L_f = 2\,500$ mm.
- [3] PFS au nœud $B$, en projection verticale : seule $CB$ peut équilibrer $F$, avec $\sin\beta = AC/CB = 1\,500/2\,500 = 0{,}6$ :

  $$P \times 0{,}6 = F$$

- [4] On divise par 0,6 : $P = 4\,905/0{,}6 = 8\,175$ N. La barre pousse $B$ vers le haut : elle est comprimée.
- [4] Projection horizontale : $AB$ porte $P \times 0{,}8 = 6\,540$ N, avec $\cos\beta = 2\,000/2\,500 = 0{,}8$ ; elle tire $B$ vers $A$ : elle est tendue.
- [3] Condition de flambement $P \leq \pi^2 E I/(s\,L_f^2)$ ; on multiplie par $s\,L_f^2$ et on divise par $\pi^2 E$, positifs :

  $$I \geq \frac{s\,P\,L_f^2}{\pi^2\,E} = \frac{3 \times 8\,175 \times 2\,500^2}{\pi^2 \times 210\,000}$$

- [4] Application numérique : $I \geq 73\,955$ mm⁴ $= 7{,}40$ cm⁴ ; le tube 42,4 × 3,2, avec 7,62 cm⁴, est le plus léger qui convient.
- [3] Charge critique du tube 42,4 × 3,2 :

  $$P_{cr} = \frac{\pi^2 \times 210\,000 \times 76\,200}{2\,500^2} \approx 25\,269 \text{ N}$$

- [4] Rayon de giration $i = \sqrt{76\,200/394} \approx 13{,}91$ mm, puis $\lambda = 2\,500/13{,}91 \approx 179{,}8 \geq 93{,}9$ : Euler s'applique.
- [4] Contrainte de compression : $8\,175/394 \approx 20{,}7$ MPa $\leq 78{,}3$ MPa.
- [1] Résultat :

  $$P = 8\,175 \text{ N} \qquad P_{cr} \approx 25\,269 \text{ N} \geq 3 \times 8\,175 = 24\,525 \text{ N}$$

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
TUBES = {"42,4 x 3,2": (394, 7.62e4), "48,3 x 3,2": (453, 11.6e4)}

length = math.hypot(ARM, DROP)
strut = FORCE * length / DROP
tie = strut * ARM / length
i_min = SAFETY * strut * length ** 2 / (math.pi ** 2 * YOUNG)
print(f"CB = {length:.0f} mm, P = {strut:.0f} N, AB = {tie:.0f} N")
print(f"I mini = {i_min:.0f} mm4 = {i_min / 1e4:.2f} cm4")
for name, (area, inertia) in TUBES.items():
    p_cr = math.pi ** 2 * YOUNG * inertia / length ** 2
    slenderness = length / math.sqrt(inertia / area)
    print(f"{name} : Pcr = {p_cr / 1000:.1f} kN, "
          f"Pcr/P = {p_cr / strut:.2f}, lambda = {slenderness:.1f}, "
          f"sigma = {strut / area:.1f} MPa")
```

![Exercice 2, graphe exact de P_cr = π² E I / L² de la jambe de force bi-articulée, en kN, en fonction de sa longueur L de 1,5 à 3,5 m, pour les tubes 42,4 × 3,2 (I = 7,62 cm⁴, bleu) et 48,3 × 3,2 (I = 11,6 cm⁴, violet) ; tirets rouges s P = 24,5 kN ; orange P = 8,2 kN ; pour L = 2,5 m, P_cr ≈ 25,3 kN et 38,5 kN](img/flb-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** Le tube 42,4 × 3,2 donne $P_{cr} \approx 25{,}3$ kN à 2,5 m, juste au-dessus de $s\,P = 24{,}5$ kN.
- **Courbe violette.** Le tube 48,3 × 3,2 donne 38,5 kN : plus de marge, mais 15 % de masse en plus.
- **Tirets rouges.** $s\,P = 3 \times 8\,175 = 24\,525$ N, la charge critique à atteindre.
- **Interprétation.** Au-delà d'environ 2,54 m, le petit tube ne suffit plus : le flambement, et non la contrainte de 20,7 MPa, choisit la barre.

## Exercice 3 — Le poteau de la potence à l'Eurocode 3 (exercice pivot : vérifier un poteau au flambement)

Le bureau d'études vérifie le poteau de la potence avec l'Eurocode 3 (NF EN 1993-1-1), comme pour une charpente. Le poteau est un tube carré 150 × 150 × 8 fini à chaud, en S235, de 3 m, encastré en pied et libre en tête.

![Exercice pivot, montage : la potence d'atelier, poteau en tube carré 150 × 150 × 8 (NF EN 10210, S235, fini à chaud) de 3 m encastré dans le sol et libre en tête, bras de 2 m, charge F = 4 905 N ; à droite, la section cotée avec ses axes y et z, même moment quadratique I = 1 490 cm⁴ autour des deux axes](img/flb-montage-ex3.svg)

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
5. **Décision.** Le poteau est très largement vérifié au flambement. C'est la flexion composée (fil 3) qui l'a dimensionné.

::: demonstration

**Données.** $F = 4\,905$ N ; $A = 4\,480$ mm² ; $I = 1\,490 \times 10^4$ mm⁴ ; $L_f = 6\,000$ mm ; $E = 210\,000$ MPa ; $f_y = 235$ MPa ; $\alpha = 0{,}21$ ; $\gamma_{M1} = 1{,}0$.

**On cherche.** $N_{Ed}$, $\bar{\lambda}$, $\Phi$, $\chi$, $N_{b,Rd}$ et le taux de travail.

**Raisonnement.** Démonstration directe : on applique pas à pas les formules de l'Eurocode 3 (clause `6.3.1`), de l'élancement réduit à la résistance au flambement.

:::: calcul Vérification du poteau à l'Eurocode 3
- [3] Charge pondérée, avec le coefficient 1,5 d'une charge variable :

  $$N_{Ed} = 1{,}5 \times 4\,905 = 7\,357{,}5 \text{ N}$$

- [4] Pour le S235, $\varepsilon = \sqrt{235/235} = 1$, donc $\lambda_1 = 93{,}9\,\varepsilon = 93{,}9$.
- [3] L'élancement vaut $\lambda = 6\,000/57{,}67 \approx 104{,}0$ (exemple travaillé), d'où :

  $$\bar{\lambda} = \frac{\lambda}{\lambda_1} = \frac{104{,}04}{93{,}91} \approx 1{,}108$$

- [4] On vérifie par l'autre formule : $\sqrt{A\,f_y/N_{cr}} = \sqrt{4\,480 \times 235/857\,833} \approx 1{,}108$ ✓.
- [3] Courbe $a$, $\alpha = 0{,}21$ :

  $$\Phi = 0{,}5\left[1 + 0{,}21 \times (1{,}108 - 0{,}2) + 1{,}108^2\right]$$

- [4] Détail : $0{,}21 \times 0{,}908 \approx 0{,}191$ et $1{,}108^2 \approx 1{,}227$, donc $\Phi \approx 0{,}5 \times 2{,}418 \approx 1{,}209$.
- [3] Coefficient de réduction :

  $$\chi = \frac{1}{1{,}209 + \sqrt{1{,}209^2 - 1{,}108^2}}$$

- [4] Sous la racine : $1{,}4616 - 1{,}2273 \approx 0{,}2343$, de racine $\approx 0{,}484$ ; donc $\chi \approx 1/1{,}693 \approx 0{,}591$, qui est bien $\leq 1$.
- [3] Résistance au flambement, avec $\chi \approx 0{,}590\,662$ gardé non arrondi :

  $$N_{b,Rd} = \frac{\chi\,A\,f_y}{\gamma_{M1}} = \frac{0{,}590\,662 \times 4\,480 \times 235}{1{,}0} \approx 621\,849 \text{ N}$$

- [4] Taux de travail : $7\,357{,}5/621\,849 \approx 0{,}0118$ ; Euler seul : $1/\bar{\lambda}^2 \approx 0{,}815$, et $0{,}591/0{,}815 \approx 0{,}725$.
- [1] Résultat :

  $$\chi \approx 0{,}591 \qquad N_{b,Rd} \approx 621{,}8 \text{ kN} \qquad \frac{N_{Ed}}{N_{b,Rd}} \approx 1{,}2\ \%$$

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

n_ed = GAMMA_Q * FORCE
n_cr = math.pi ** 2 * YOUNG * INERTIA / BUCKLING_LENGTH ** 2
lam_bar = math.sqrt(AREA * YIELD / n_cr)
phi = 0.5 * (1 + ALPHA_A * (lam_bar - 0.2) + lam_bar ** 2)
chi = min(1.0, 1 / (phi + math.sqrt(phi ** 2 - lam_bar ** 2)))
n_b_rd = chi * AREA * YIELD / GAMMA_M1
print(f"N_Ed = {n_ed:.0f} N, N_cr = {n_cr / 1000:.1f} kN")
print(f"lambda barre = {lam_bar:.3f}, Phi = {phi:.3f}, chi = {chi:.3f}")
print(f"N_b,Rd = {n_b_rd / 1000:.1f} kN")
print(f"taux de travail = {100 * n_ed / n_b_rd:.1f} %")
print(f"Euler seul : 1/lambda² = {1 / lam_bar ** 2:.3f}")
```

![Exercice pivot, graphe exact du coefficient de réduction χ en fonction de λ̄, courbe a de l'Eurocode 3 (α = 0,21, bleu) et Euler seul χ = 1/λ̄² plafonné à 1 (tirets gris) ; pour le poteau, λ̄ ≈ 1,108 : χ ≈ 0,591 sur la courbe a et 1/λ̄² ≈ 0,815 pour Euler](img/flb-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** La courbe $a$ part de $\chi = 1$ jusqu'à $\bar{\lambda} = 0{,}2$, puis descend.
- **Point orange.** À $\bar{\lambda} \approx 1{,}108$, on lit $\chi \approx 0{,}591$.
- **Point gris.** Euler seul donnerait $0{,}815$ : l'écart vertical, environ 28 % de la valeur d'Euler, est l'effet des imperfections.
- **Interprétation.** Le poteau est près de $\bar{\lambda} = 1$, là où l'écart avec Euler est le plus grand : l'Eurocode est plus prudent que la formule d'Euler.

**Décision : le tube 150 × 150 × 8 est vérifié au flambement avec une marge énorme ($N_{Ed}/N_{b,Rd} \approx 1{,}2$ %). Le poteau reste dimensionné par la flexion composée du fil 3 ; une vérification complète combinerait les deux, ce que fait la clause `6.3.3` de l'Eurocode 3 (interaction flexion et compression).**

# Ce qu'il faut retenir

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
| Trouver la longueur de flambement | tableau des appuis : $2L$, $L$, $0{,}7L$, $0{,}5L$ | Les formules, exercice 1 |
| Calculer la charge critique | $P_{cr} = \pi^2 E I/L_f^2$, avec le plus petit $I$ | Exemple travaillé |
| Savoir si Euler s'applique | $\lambda = L_f/i \geq \lambda_{\lim} = \pi\sqrt{E/R_e}$ | Exercice 1 |
| Choisir une barre comprimée de treillis | $I \geq s\,P\,L_f^2/(\pi^2 E)$ | Exercice 2 |
| Vérifier un poteau à l'Eurocode 3 | $\bar{\lambda}$, $\Phi$, $\chi$, puis $N_{Ed} \leq \chi A f_y/\gamma_{M1}$ | Exercice 3 |
| Démontrer la formule d'Euler | $E\,I\,y'' = -P\,y$, solution en sinus, $\sin(kL) = 0$ | Les formules |

# Ressources et liens

- [YouTube — flambement, charge critique d'Euler, cours de RDM](https://www.youtube.com/results?search_query=flambement+charge+critique+euler+rdm+cours)
- [YouTube — longueur de flambement et élancement d'un poteau](https://www.youtube.com/results?search_query=longueur+de+flambement+%C3%A9lancement+poteau)
- [YouTube — flambement Eurocode 3, coefficient de réduction χ](https://www.youtube.com/results?search_query=flambement+eurocode+3+coefficient+chi)
- [Tata Steel — Blue Book, tubes carrés EN 10210 (S, I, i)](https://web.archive.org/web/20240514162527/https://www.tatasteeleurope.com/construction/products/tube/structural-hollow-sections/blue-book/shs/celsius-s460nh)
- [Tata Steel — Blue Book, tubes ronds EN 10210 (S, I, i)](https://web.archive.org/web/20260712234350/https://www.tatasteeluk.com/construction/products/tube/structural-hollow-sections/blue-book/chs/celsius-s460nh)
- [Université de Liège — flambement des profils laminés, courbes de l'Eurocode 3](https://orbi.uliege.be/bitstream/2268/320174/1/_78-Flexural%20buckling%20of%20mild%20and%20high-strength%20steel%20hot-rolled%20sections.pdf)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
