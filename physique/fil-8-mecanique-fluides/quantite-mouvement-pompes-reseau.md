---
id: Timmy-PHY-MFL-QMOU-001
titre: Quantité de mouvement d'un fluide, efforts sur les coudes et les jets, pompe sur son réseau
niveau: avance
classe: BAC+3
tags: [but-gmp, mécanique des fluides, quantité de mouvement, théorème d'Euler, jet, coude, pompe centrifuge, point de fonctionnement, similitude]
ordre: 4
resume: En écoulement permanent, la somme des forces extérieures sur un volume de contrôle vaut le débit de quantité de mouvement qui sort moins celui qui entre, ΣF = ρ Q (v₂ − v₁). Un jet qui frappe une plaque la pousse de ρ Q v, deux fois plus s'il est renvoyé ; un coude subit p S + ρ Q v sur chaque axe. Une pompe centrifuge travaille à l'intersection de sa courbe H(Q) et de la courbe du réseau ; les lois de similitude, Q ∝ N, H ∝ N², P ∝ N³, permettent de la régler par la vitesse.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [fluides réels et pertes de charge](pertes-de-charge-fluides-reels.md) (BUT), [Bernoulli](bernoulli-fluide-parfait.md) (BUT), [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md) (BUT) · outil maths : [vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md) · **Sert à** : le dimensionnement des supports de tuyauterie, le choix et le réglage d'une pompe, [les équations de Navier-Stokes](navier-stokes-poiseuille-couche-limite.md) (BAC+4)

# Ce que la notion représente

## Un fluide qui change de vitesse pousse sur ce qui le dévie

<!-- zone-niveau bilan-efforts : BAC+1 → BAC+3 -->
::: niveau BAC+1
En 1re année, le cours de [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) de ce site a donné le théorème de la résultante dynamique : la somme des forces extérieures appliquées à une pièce est égale à sa masse multipliée par l'accélération de son centre d'inertie, $\sum \vec F = m \, \vec a_G$. La pièce garde toujours la même masse. Un fluide qui coule ne se laisse pas suivre ainsi : la masse d'eau présente dans un coude se renouvelle sans cesse.

On écrit donc la même loi avec la **quantité de mouvement**, le produit de la masse par la vitesse, $\vec p = m \, \vec v$, en kg·m/s : $\sum \vec F = \mathrm{d}\vec p / \mathrm{d}t$. Pour une masse fixe, $\mathrm{d}(m \, \vec v) / \mathrm{d}t = m \, \vec a$ : c'est la loi déjà connue. Exemple du cours (exercice 1) : un jet d'eau de Ø 4 mm sort à 12 m/s ; il apporte chaque seconde ≈ 0,151 kg d'eau, qui transporte une quantité de mouvement de 0,151 × 12 ≈ 1,81 kg·m/s. Si une plaque arrête cette vitesse, elle enlève au jet ≈ 1,81 kg·m/s chaque seconde : elle le freine, et il la pousse, avec ≈ 1,81 N. On calcule ainsi des **efforts** : la force qu'il faut pour tenir un coude, une lance d'incendie, une pièce frappée par un jet. Les cours de 1re année de ce site ne traitent pas la quantité de mouvement d'un fluide : c'est l'objet de ce cours de 3e année. Le cours de [Bernoulli](bernoulli-fluide-parfait.md), en 2e année, fera un bilan d'énergie du fluide, qui donne les vitesses et les pressions, mais pas ces forces.
:::

::: niveau BAC+2
Le cours de [Bernoulli](bernoulli-fluide-parfait.md) a fait un bilan d'énergie : il relie la pression, la vitesse et l'altitude le long d'une ligne de courant, mais il ne dit rien des **efforts**. Quelle force faut-il pour tenir un coude, une lance d'incendie, une pièce frappée par un jet ? Pour le savoir, on applique au fluide le [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md) de 1re année, écrit avec la **quantité de mouvement** $\vec p = m \, \vec v$, produit de la masse par la vitesse, en kg·m/s : $\sum \vec F = \mathrm{d}\vec p / \mathrm{d}t$. Pour une pièce de masse fixe, on retrouve $\sum \vec F = m \, \vec a_G$ ; pour un fluide, dont la masse se renouvelle sans cesse, cette forme permet de faire le bilan de ce qui entre et de ce qui sort. Exemple du cours (exercice 1) : le jet d'eau de Ø 4 mm, à 12 m/s, apporte ≈ 1,81 kg·m/s chaque seconde ; la plaque qui l'arrête reçoit ≈ 1,81 N.
:::

::: niveau BAC+3
Le cours de [Bernoulli](bernoulli-fluide-parfait.md) faisait un bilan d'énergie. Il ne dit rien des **efforts** : quelle force faut-il pour tenir un coude, une lance d'incendie, une pièce frappée par un jet ? Pour cela, on applique au fluide le [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md), $\sum \vec F = \mathrm{d}\vec p / \mathrm{d}t$.
:::

<!-- zone-niveau volume-controle : BAC+1 → BAC+3 -->
::: niveau BAC+1
Comme en statique, où l'on isole une pièce avant de faire le bilan des actions qu'elle subit, on isole ici une portion de conduite remplie de fluide : c'est le **volume de contrôle**. Le fluide y entre par une section 1 et en sort par une section 2. Le produit de la masse volumique $\rho$ par le débit volumique $Q$ donne le **débit massique** $\rho Q$, la masse qui passe chaque seconde, en kg/s. Exemple du cours : la conduite de refroidissement débite 149 L/min, soit ≈ 2,483 × 10⁻³ m³/s ; avec $\rho = 1\,000$ kg/m³, il y passe ≈ 2,48 kg d'eau chaque seconde.

Chaque seconde, cette masse $\rho Q$ entre à la vitesse $\vec v_1$ et la même masse sort à la vitesse $\vec v_2$. La quantité de mouvement qui sort moins celle qui entre, chaque seconde, vaut $\rho Q \, (\vec v_2 - \vec v_1)$ : elle est égale à la somme des forces extérieures sur le fluide. Ces forces sont les forces de pression sur les deux sections, comme celles du cours [forces de pression sur les parois](forces-pression-parois.md), l'action des parois et le poids. La différence est celle de deux **vecteurs** : dans le coude à 90° de l'exemple travaillé, l'eau entre et sort à ≈ 1,265 m/s, même valeur, mais dans deux directions perpendiculaires ; le vecteur $\vec v_2 - \vec v_1$ a pour valeur $\sqrt 2 \times 1{,}265 \approx 1{,}79$ m/s, et le fluide doit recevoir $\rho Q \times 1{,}79 \approx 2{,}48 \times 1{,}79 \approx 4{,}44$ N pour tourner, en plus de l'effet des pressions.
:::

::: niveau BAC+2
On isole une portion de conduite, le **volume de contrôle**, comme on isole un solide en statique. Chaque seconde, le **débit massique** $\rho Q$ y entre à la vitesse $\vec v_1$ et en sort à la vitesse $\vec v_2$ : la masse se conserve, comme le débit volumique dans un tube de courant du cours de [Bernoulli](bernoulli-fluide-parfait.md). Exemple du cours : la conduite de refroidissement, à 149 L/min, fait passer ≈ 2,48 kg d'eau chaque seconde. La quantité de mouvement qui sort moins celle qui entre, chaque seconde, $\rho Q \, (\vec v_2 - \vec v_1)$, est égale à la somme des forces extérieures sur le fluide : pressions sur les sections, action des parois, poids. C'est une différence de vecteurs : dans un coude, la vitesse garde sa valeur mais change de direction, et le terme n'est pas nul.
:::

::: niveau BAC+3
On isole une portion de conduite, le **volume de contrôle**. Chaque seconde, une masse $\rho Q$ y entre à la vitesse $\vec v_1$ et la même masse en sort à $\vec v_2$. La quantité de mouvement qui sort moins celle qui entre, chaque seconde, est égale à la somme des forces extérieures sur le fluide : pressions sur les sections, action des parois, poids.
:::

![Théorème de la quantité de mouvement sur un volume de contrôle : le fluide entre par la section 1 à la vitesse v₁ et sort par la section 2 à la vitesse v₂, avec le débit massique ρ Q ; la somme des forces extérieures sur le fluide, pression en 1, pression en 2, action de la paroi R et poids, est égale au débit de quantité de mouvement qui sort moins celui qui entre : ΣF = ρ Q (v₂ − v₁)](img/qdm-volume.svg)

::: facile
Pour changer la direction d'un liquide, il faut le pousser.
Le liquide pousse en retour sur ce qui le dévie.
C'est pour cela qu'un tuyau d'arrosage recule dans la main.
:::

## Les jets et les coudes

<!-- zone-niveau jets-coudes : BAC+1 → BAC+3 -->
::: niveau BAC+1
Un jet qui frappe une plaque plane, perpendiculaire, s'étale sur la plaque et repart sur les côtés : dans l'axe du jet, sa vitesse tombe à zéro. La plaque lui enlève donc, chaque seconde, toute la quantité de mouvement qu'il apporte dans cet axe, et elle reçoit en retour une force égale, d'après le principe des actions réciproques. Exemple du cours (exercice 1) : le jet de Ø 4 mm, à 12 m/s, débite ≈ 0,151 kg/s ; sa vitesse passe de 12 m/s à 0, et la plaque reçoit ≈ 0,151 × 12 ≈ 1,81 N. Si un **auget**, petite coupe creuse, renvoie le jet vers l'arrière, la vitesse passe de 12 m/s à − 12 m/s : la variation est de 24 m/s, deux fois plus, et la force double, ≈ 3,62 N. C'est le principe de la turbine **Pelton**, une roue garnie d'augets que des jets d'eau font tourner dans les centrales de montagne.

Dans un coude, le fluide change de direction : la paroi doit le dévier, donc le fluide pousse le coude vers l'extérieur de la courbure. Il faut y ajouter les forces de pression sur les deux sections, calculées comme dans le cours [forces de pression sur les parois](forces-pression-parois.md) de 1re année : la pression multipliée par la surface. Exemple du cours : dans la conduite de refroidissement de Ø 50 mm, à 2 bar relatifs, la pression donne ≈ 392,7 N sur chaque axe, le changement de direction du débit ≈ 3,14 N seulement. À la pression des réseaux d'atelier, ce sont donc surtout les forces de pression qui comptent ; la conduite doit être tenue par des colliers ou un massif de béton.
:::

::: niveau BAC+2
Un jet qui frappe une plaque y perd sa vitesse dans l'axe : la plaque reçoit une force, égale à la quantité de mouvement que le jet perd chaque seconde. Exemple du cours (exercice 1) : un jet de Ø 4 mm à 12 m/s pousse une plaque plane de ≈ 1,81 N. Un jet renvoyé vers l'arrière, par un auget creux, change sa vitesse de $v$ à $-v$ : la force double, ≈ 3,62 N. C'est le principe de la turbine **Pelton**. La vitesse du jet se calcule avec Bernoulli, comme dans le cours de 2e année : la quantité de mouvement en tire la force.

Dans un coude, le fluide change de direction : la paroi doit le dévier, donc le fluide pousse le coude vers l'extérieur de la courbure. Les forces de pression sur les sections s'y ajoutent : on compte la pression relative, car la pression atmosphérique agit aussi sur l'extérieur du coude et s'annule dans le bilan. À 2 bar relatifs, dans la conduite de Ø 50 mm, elles donnent ≈ 392,7 N sur chaque axe, contre ≈ 3,14 N pour le changement de direction : à la pression des réseaux d'atelier, ce sont surtout les forces de pression qui comptent ; la conduite doit être tenue par des colliers ou un massif.
:::

::: niveau BAC+3
Un jet qui frappe une plaque y perd sa vitesse dans l'axe : la plaque reçoit une force. Un jet renvoyé vers l'arrière, par un auget creux, change sa vitesse de $v$ à $-v$ : la force double. C'est le principe de la turbine **Pelton**.

Dans un coude, le fluide change de direction : la paroi doit le dévier, donc le fluide pousse le coude vers l'extérieur de la courbure. À la pression des réseaux d'atelier, ce sont surtout les forces de pression qui comptent ; la conduite doit être tenue par des colliers ou un massif.
:::

![Force d'un jet sur un obstacle fixe : sur une plaque plane perpendiculaire, le jet est dévié à 90° et perd toute sa quantité de mouvement dans l'axe : F = ρ Q v ; sur un auget en demi-sphère, le jet est renvoyé vers l'arrière, sa vitesse change de v à − v : F = 2 ρ Q v, deux fois plus ; c'est le principe de la turbine Pelton](img/qdm-jets.svg)

::: facile
Un jet qui tape une plaque la pousse.
S'il repart en arrière, il pousse 2 fois plus fort.
Un coude de tuyau est poussé vers l'extérieur du virage.
:::

## La pompe et son réseau

<!-- zone-niveau pompe-reseau : BAC+1 → BAC+3 -->
::: niveau BAC+1
Une **pompe centrifuge** est une roue à aubes qui tourne vite et lance le liquide vers l'extérieur. Elle lui donne de l'énergie, que l'on compte comme une **hauteur** $H$, en mètres de liquide : la hauteur à laquelle elle pourrait le monter sans aucune perte. D'après la loi de la statique des fluides, $p = \rho g h$, si le liquide a la même vitesse à l'entrée et à la sortie de la pompe, une hauteur de ≈ 14,36 m d'eau correspond à une hausse de pression d'environ $1\,000 \times 9{,}81 \times 14{,}36 \approx 1{,}41 \times 10^5$ Pa, soit ≈ 1,41 bar. Plus on demande de débit $Q$ à une pompe centrifuge, moins elle donne de hauteur : sa courbe $H(Q)$, fournie par le constructeur, descend. Pour la pompe B de l'exercice 3, $H = 20 - 0{,}0010 \, Q^2$, avec $Q$ en L/min.

Le **réseau** (tuyaux, coudes, buses) demande d'autant plus de hauteur que le débit est grand. Il faut d'abord monter l'eau de la **hauteur géométrique**, 2,5 m pour la rampe d'arrosage du cours ; il faut ensuite donner aux jets leur vitesse et compenser les frottements dans les tuyaux, les **pertes de charge** ; ces deux termes croissent comme $Q^2$ : $H = 2{,}5 + 0{,}0021 \, Q^2$. En 1re année, le cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) a présenté la perte de charge comme une baisse de pression $\Delta p$ le long d'un circuit ; ici, on la compte en hauteur, $\Delta p / (\rho g)$. Son calcul à partir des tuyaux, des coudes et des buses fait l'objet du cours [fluides réels et pertes de charge](pertes-de-charge-fluides-reels.md) de 2e année. À 72,4 L/min, le réseau demande 13,52 m, alors que la pompe B donne $20 - 0{,}0010 \times 72{,}4^2 \approx 14{,}76$ m : elle donne plus que le nécessaire, et le débit augmente jusqu'à ce que les deux hauteurs soient égales, vers ≈ 75,1 L/min sous ≈ 14,36 m. La pompe se place d'elle-même au croisement des deux courbes : c'est le **point de fonctionnement**.
:::

::: niveau BAC+2
Une **pompe centrifuge** donne au fluide la hauteur manométrique $H$ du cours de [Bernoulli](bernoulli-fluide-parfait.md), mais pas une valeur fixe : plus on lui demande de débit, moins elle donne de hauteur ; sa courbe $H(Q)$, fournie par le constructeur, descend. Le **réseau** demande d'autant plus de hauteur que le débit est grand. Dans le cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md), on a calculé sa hauteur manométrique pour un seul débit : 13,52 m à 72,4 L/min, dont 2,5 m de hauteur géométrique. Si on la calcule pour chaque débit, en admettant que les coefficients de pertes varient peu, la vitesse des jets et les pertes de charge croissent comme $Q^2$ : la courbe du réseau part de la hauteur géométrique et monte comme $Q^2$, $H = 2{,}5 + 0{,}0021 \, Q^2$, $Q$ en L/min. La pompe se place d'elle-même au croisement des deux courbes : c'est le **point de fonctionnement**. Pour la pompe B de l'exercice 3, $H = 20 - 0{,}0010 \, Q^2$, il se trouve vers ≈ 75,1 L/min sous ≈ 14,36 m.
:::

::: niveau BAC+3
Une **pompe centrifuge** donne d'autant moins de hauteur qu'on lui demande de débit : sa courbe $H(Q)$ descend. Le **réseau** demande d'autant plus de hauteur que le débit est grand : sa courbe part de la hauteur géométrique et monte comme $Q^2$, à cause des pertes de charge du [cours précédent](pertes-de-charge-fluides-reels.md). La pompe se place d'elle-même au croisement des deux courbes : c'est le **point de fonctionnement**.
:::

```mermaid
flowchart TB
    P["Courbe de la pompe<br/>H descend avec Q"] --> F["Point de<br/>fonctionnement"]
    R["Courbe du réseau<br/>H = H_g + k Q²"] --> F
    F --> V["Vitesse N changée<br/>lois de similitude"]
    V --> F
```

> **À retenir** : on ne choisit pas le débit d'une pompe centrifuge, on choisit la pompe et le réseau ; le débit est leur intersection. Pour le régler sans vanne, on change la vitesse de rotation.

::: facile
La pompe donne moins de hauteur quand elle débite plus.
Le tuyau demande plus de hauteur quand le débit grandit.
La pompe travaille au point où les 2 courbes se croisent.
:::

# Les formules

## Le théorème de la quantité de mouvement

$$\sum \vec F_{\text{ext}} = \rho \, Q \left(\vec v_2 - \vec v_1\right)$$

Les forces extérieures sont les forces de pression $p_1 S_1$ et $p_2 S_2$, dirigées vers l'intérieur du volume, l'action $\vec R$ des parois sur le fluide et le poids. L'effort du fluide sur la paroi est $\vec F = -\vec R$ : même valeur, sens opposé. On projette sur des axes, comme en statique.

**Ce que cela représente.**

- **Données.** Une conduite droite de Ø 50 mm, sans changement de section, où l'eau circule à ≈ 1,26 m/s.
- **Méthode.** En entrée et en sortie, la vitesse est la même : $\vec v_2 = \vec v_1$.
- **Résultat.** $\rho Q (\vec v_2 - \vec v_1) = \vec 0$ : la paroi n'équilibre que les différences de pression et le poids.
- **Interprétation.** Un effort dynamique n'apparaît que si la vitesse change, en valeur ou en direction : dans un coude, un rétrécissement, un jet.

## La force d'un jet sur un obstacle fixe

$$F = \rho \, Q \, v \text{ (plaque plane)} \qquad F = 2 \, \rho \, Q \, v \text{ (jet renvoyé)} \qquad \rho \, Q \, v = \rho \, S \, v^2$$

**Ce que cela représente.**

- **Données.** Un jet d'eau de section $S \approx 1{,}257 \times 10^{-5}$ m², Ø 4 mm, sort à 12 m/s.
- **Méthode.** Le débit vaut $Q = S v$ ; la plaque arrête la vitesse dans l'axe.
- **Résultat.** $F = \rho \, S \, v^2 \approx 1\,000 \times 1{,}257 \times 10^{-5} \times 12^2 \approx 1{,}81$ N.
- **Interprétation.** La force croît comme le carré de la vitesse : un jet 2 fois plus rapide pousse 4 fois plus fort.

## L'effort sur un coude à 90°

Pour un coude à 90° de section constante, de l'axe $x$ vers l'axe $y$, sans perte, le fluide exerce sur le coude :

$$F_x = p \, S + \rho \, Q \, v \qquad F_y = p \, S + \rho \, Q \, v \qquad F = \sqrt{2} \left(p \, S + \rho \, Q \, v\right)$$

$F_x$ est dirigée dans le sens de l'entrée ; $F_y$ est opposée au sens de la sortie. La résultante, à 45°, pousse le coude vers l'extérieur de la courbure.

**Ce que cela représente.**

- **Données.** Le coude de la conduite de refroidissement : Ø 50 mm, 2 bar relatifs, 149 L/min.
- **Méthode.** On calcule $p S$, puis $\rho Q v$, et on les additionne sur chaque axe.
- **Résultat.** $p S \approx 392{,}7$ N, $\rho Q v \approx 3{,}14$ N, $F_x = F_y \approx 395{,}8$ N, $F \approx 559{,}8$ N.
- **Interprétation.** À ≈ 1,26 m/s, le terme de pression fait ≈ 99 % de l'effort : c'est lui qu'on dimensionne.

![Efforts du fluide sur un coude à 90° de Ø 50 mm, à 2 bar, débit 149 L/min : sur l'axe de l'entrée, F_x = p S + ρ Q v ≈ 392,7 + 3,14 ≈ 395,8 N ; sur l'axe de la sortie, F_y ≈ 395,8 N aussi, vers l'extérieur du coude ; la résultante vaut ≈ 559,8 N, à 45°, dirigée vers l'extérieur de la courbure : un collier ou un massif doit la reprendre](img/qdm-coude.svg)

## Le point de fonctionnement d'une pompe

On modélise la courbe de la pompe et celle du réseau par des paraboles, et on cherche leur intersection :

$$H_{\text{pompe}} = H_0 - a \, Q^2 \qquad H_{\text{réseau}} = H_g + k \, Q^2 \qquad Q_F = \sqrt{\frac{H_0 - H_g}{a + k}}$$

**Ce que cela représente.**

- **Données.** Une pompe $H = 20 - 0{,}0010 \, Q^2$ sur le réseau d'arrosage $H = 2{,}5 + 0{,}0021 \, Q^2$, $Q$ en L/min, $H$ en m.
- **Méthode.** On égale les deux hauteurs, puis on résout en $Q^2$.
- **Résultat.** $Q_F = \sqrt{17{,}5 / 0{,}0031} \approx 75{,}1$ L/min, sous $H_F = 20 - 0{,}0010 \times 75{,}1^2 \approx 14{,}36$ m.
- **Interprétation.** La pompe ne donne ni son débit maximal ni sa hauteur maximale : c'est le réseau qui fixe le point.

![Point de fonctionnement d'une pompe centrifuge : la courbe de la pompe, H = 20 − 0,0010 Q², descend quand le débit augmente ; la courbe du réseau, H = 2,5 + 0,0021 Q², part de la hauteur géométrique 2,5 m et monte comme le carré du débit, à cause des pertes et de la vitesse des jets ; la pompe travaille à leur intersection : ≈ 75,1 L/min sous ≈ 14,36 m](img/qdm-courbes.svg)

## Les lois de similitude

Pour une même pompe tournant à la vitesse $N_2$ au lieu de $N_1$, avec $r = N_2 / N_1$, les points semblables vérifient :

$$Q_2 = r \, Q_1 \qquad H_2 = r^2 \, H_1 \qquad P_2 = r^3 \, P_1$$

Une courbe $H = H_0 - a Q^2$ devient $H = r^2 H_0 - a Q^2$.

**Ce que cela représente.**

- **Données.** La pompe précédente passe de 2 900 à 2 320 tr/min, $r = 0{,}8$.
- **Méthode.** On multiplie le débit par $r$, la hauteur par $r^2$, la puissance par $r^3$.
- **Résultat.** Le point ≈ 75,1 L/min sous ≈ 14,36 m devient ≈ 60,1 L/min sous ≈ 9,19 m ; la puissance est multipliée par 0,512.
- **Interprétation.** Ralentir de 20 % divise la puissance par ≈ 2 : c'est pourquoi un variateur de vitesse économise plus d'énergie qu'une vanne qui étrangle le débit.

![Lois de similitude d'une pompe centrifuge : quand la vitesse de rotation passe de 2 900 à 2 320 tr/min, soit 0,8 fois, la courbe de la pompe descend : la hauteur à débit nul passe de 20 m à 12,8 m ; le point de ≈ 75,1 L/min sous ≈ 14,36 m devient ≈ 60,1 L/min sous ≈ 9,19 m ; les points semblables sont sur une parabole qui passe par l'origine ; Q varie comme N, H comme N² et la puissance comme N³](img/qdm-similitude.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\rho Q$ | débit massique, en kg/s | ≈ 2,48 kg/s dans la conduite de refroidissement |
| $\vec R$ | action des parois sur le fluide, en N ; le fluide exerce sur le coude l'effort $\vec F = -\vec R$ | $R = F \approx 559{,}8$ N pour le coude de la conduite de refroidissement |
| $H_0$ | hauteur de la pompe à débit nul, en m | 20 m |
| $H_g$ | hauteur géométrique du réseau, en m | 2,5 m |
| $k$ | coefficient du réseau, en m / (L/min)² | ≈ 0,0021 |
| $r$ | rapport des vitesses de rotation | 0,8 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Principe fondamental<br/>de la dynamique (BUT)"] --> Q["Quantité de mouvement<br/>pompe et réseau (BUT)"]
    B["Bernoulli<br/>fluide parfait (BUT)"] --> Q
    P["Pertes de charge<br/>(BUT)"] --> Q
    Q --> N["Navier-Stokes<br/>couche limite"]
    click D href "../fil-2-mouvement/dynamique-solide.md"
    click B href "bernoulli-fluide-parfait.md"
    click P href "pertes-de-charge-fluides-reels.md"
    click N href "navier-stokes-poiseuille-couche-limite.md"
```

Le [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md) s'écrivait pour un solide de masse fixe ; ici, il s'écrit pour un débit de masse qui traverse un volume. Bernoulli donnait les vitesses et les pressions, ce cours en tire les forces. La courbe du réseau reprend les [pertes de charge](pertes-de-charge-fluides-reels.md) : elle n'est autre que la hauteur manométrique du cours précédent, calculée pour chaque débit.

Le dernier cours du fil 8 descend à l'échelle du fluide lui-même : les équations de Navier-Stokes, l'écoulement de Poiseuille qui justifie $\lambda = 64 / Re$, et la couche limite.

# Exemple travaillé

**L'effort sur un coude de la conduite de refroidissement.** La conduite d'eau de Ø 50 mm débite 149 L/min sous 2 bar relatifs. Un coude à 90° la fait passer de l'horizontale à la verticale. On cherche l'effort que le fluide exerce sur le coude, en négligeant le poids et la perte de charge du coude.

**Étape 1, les termes.**

$$Q = \frac{149}{60\,000} \approx 2{,}483 \times 10^{-3} \text{ m}^3\text{/s} \qquad S = \frac{\pi \times 0{,}05^2}{4} \approx 1{,}963 \times 10^{-3} \text{ m}^2 \qquad v = \frac{Q}{S} \approx \frac{2{,}483 \times 10^{-3}}{1{,}963 \times 10^{-3}} \approx 1{,}265 \text{ m/s}$$

**Étape 2, les deux contributions.** $p S \approx 2 \times 10^5 \times 1{,}963 \times 10^{-3} \approx 392{,}7$ N ; $\rho Q v \approx 1\,000 \times 2{,}483 \times 10^{-3} \times 1{,}265 \approx 3{,}14$ N.

**Étape 3, l'effort.** $F_x = F_y = p S + \rho Q v \approx 392{,}7 + 3{,}14 \approx 395{,}8$ N ; $F = \sqrt{2} \, F_x \approx \sqrt{2} \times 395{,}8 \approx 559{,}8$ N, à 45°, vers l'extérieur du coude.

**Étape 4, la lecture.** Le collier doit reprendre ≈ 560 N, le poids d'une masse de ≈ 57 kg. La quantité de mouvement n'en représente que ≈ 0,8 % : à faible vitesse, c'est la pression qui charge les supports.

![Les deux termes de l'effort sur le coude de Ø 50 mm, à 2 bar et 149 L/min : la pression donne p S ≈ 392,7 N, le débit de quantité de mouvement ρ Q v ≈ 3,14 N, soit ≈ 0,8 % seulement ; sur chaque axe, F ≈ 395,8 N ; la résultante vaut ≈ 559,8 N ; à cette vitesse, c'est la pression qui fait presque tout l'effort](img/qdm-graphe-ex.svg)

**Sur le graphe.**

- **La barre orange.** La pression sur la section donne ≈ 392,7 N.
- **La barre bleue.** Le changement de direction du débit ne donne que ≈ 3,14 N.
- **Interprétation.** La résultante, ≈ 559,8 N, vaut $\sqrt 2$ fois l'effort sur chaque axe : elle est portée par la bissectrice du coude.

# Pièges classiques

> **Piège classique** : oublier les forces de pression sur les sections. Elles s'ajoutent à $\rho Q v$ et, sur un réseau sous pression, elles dominent : sur le coude de l'exemple, ≈ 392,7 N contre ≈ 3,14 N.

> **Piège n°2** : confondre la force sur le fluide et la force du fluide. Le théorème donne $\vec R$, l'action de la paroi sur le fluide ; l'effort à reprendre par le support est $\vec F = -\vec R$, de sens opposé.

> **Piège n°3** : lire le débit sur la plaque signalétique de la pompe. Une pompe centrifuge n'a pas de débit propre : il dépend du réseau. Une pompe trop forte débite plus que prévu et consomme plus ; une pompe trop faible n'atteint pas le débit demandé.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le jet d'arrosage sur la pièce

Une buse de la rampe d'arrosage, de Ø 4 mm, envoie un jet d'huile soluble, assimilée à de l'eau, à 12 m/s sur une face plane de la pièce, perpendiculaire au jet.

1. Calculer le débit de la buse et la force du jet sur la pièce.
2. Quelle serait la force sur une poche creuse de la pièce qui renvoie le jet vers l'arrière ?
3. Les 8 buses visent la même face plane : quelle force le montage de bridage doit-il reprendre ?

**Solution**

1. $S \approx 1{,}257 \times 10^{-5}$ m² ; $Q = S v \approx 1{,}508 \times 10^{-4}$ m³/s, soit ≈ 9,05 L/min ; $F = \rho Q v \approx 1{,}81$ N.

2. Le jet renvoyé change sa vitesse de $v$ à $-v$ : $F = 2 \rho Q v \approx 3{,}62$ N.

3. $8 \times 1{,}81 \approx 14{,}5$ N.

::: demonstration

**Données.** $d = 0{,}004$ m ; $v = 12$ m/s ; $\rho = 1\,000$ kg/m³ ; 8 buses ; écoulement permanent, poids du jet négligé, jet à la pression atmosphérique.

**On cherche.** Le débit $Q$ d'une buse, la force $F$ sur une face plane, la force $F_{\text{renvoyé}}$ sur une poche creuse et la force des 8 jets.

**Raisonnement.** Démonstration directe : on applique le théorème de la quantité de mouvement au jet, projeté sur son axe, puis le principe des actions réciproques.

:::: calcul Force d'un jet
- [3] Sur l'axe du jet, la vitesse passe de $v$ à 0 pour une plaque, de $v$ à $-v$ pour un jet renvoyé :

  $$F = \rho \, Q \, v = \rho \, \frac{\pi \, d^2}{4} \, v^2 \qquad F_{\text{renvoyé}} = 2 \, \rho \, Q \, v$$

- [4] $Q = S \, v \approx 1{,}257 \times 10^{-5} \times 12 \approx 1{,}508 \times 10^{-4}$ m³/s ; $F \approx 1\,000 \times 1{,}508 \times 10^{-4} \times 12 \approx 1{,}81$ N ; $F_{\text{renvoyé}} \approx 3{,}62$ N ; $8 \times 1{,}81 \approx 14{,}5$ N.
- [1] Un jet pousse la pièce de ≈ 1,81 N ; les 8 jets, de ≈ 14,5 N.

::::

**Conclusion.** Chaque buse débite ≈ 9,05 L/min et pousse la pièce de ≈ 1,81 N, ≈ 3,62 N sur une poche creuse ; le bridage reprend ≈ 14,5 N, très peu devant les efforts de coupe.

:::

```python run
from math import pi

WATER_DENSITY = 1000  # kg/m³
NOZZLE_DIAMETER = 0.004  # m
JET_SPEED = 12  # m/s
NOZZLE_COUNT = 8
LITRES_PER_MINUTE = 60_000  # 1 m³/s = 60 000 L/min

nozzle_area = pi * NOZZLE_DIAMETER**2 / 4
flow = nozzle_area * JET_SPEED
plate_force = WATER_DENSITY * flow * JET_SPEED
returned_force = 2 * plate_force
total_force = NOZZLE_COUNT * plate_force
flow_litres = LITRES_PER_MINUTE * flow
print(f"Q = {flow_litres:.2f} L/min, F plaque = {plate_force:.2f} N, "
      f"F renvoyé = {returned_force:.2f} N")
print(f"{NOZZLE_COUNT} jets : {total_force:.1f} N")
```

![Force d'un jet de buse de Ø 4 mm sur une pièce plane, en fonction de la vitesse du jet : F = ρ S v², une parabole ; à 12 m/s, une buse débite ≈ 9,05 L/min et pousse la pièce de ≈ 1,81 N ; sur une poche creuse qui renvoie le jet, ≈ 3,62 N ; les 8 jets ensemble donnent ≈ 14,5 N sur une pièce plane](img/qdm-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe bleue.** La force suit $\rho S v^2$ : elle quadruple quand la vitesse double.
- **La courbe pointillée.** Un jet renvoyé pousse 2 fois plus à la même vitesse.
- **Interprétation.** À 12 m/s, l'effort reste de l'ordre du newton : l'arrosage ne déplace pas la pièce, mais il chasse bien les copeaux.

## Exercice 2 — Le recul du pistolet de nettoyage

Un nettoyeur haute pression envoie 8 L/min d'eau sous 150 bar dans la buse de son pistolet. On néglige la vitesse en amont de la buse et les pertes.

1. Calculer la vitesse du jet avec Bernoulli.
2. Calculer le diamètre de la buse.
3. Calculer la force de recul que l'opérateur doit retenir.

**Solution**

1. $v = \sqrt{2 p / \rho} = \sqrt{2 \times 150 \times 10^5 / 1\,000} \approx 173{,}2$ m/s.

2. $S = Q / v \approx 1{,}333 \times 10^{-4} / 173{,}2 \approx 7{,}70 \times 10^{-7}$ m², soit $d \approx 0{,}99$ mm.

3. $F = \rho Q v \approx 1\,000 \times 1{,}333 \times 10^{-4} \times 173{,}2 \approx 23{,}1$ N, le poids d'une masse de ≈ 2,4 kg.

::: demonstration

**Données.** $Q = 8$ L/min $\approx 1{,}333 \times 10^{-4}$ m³/s ; $p = 150 \times 10^5$ Pa, pression relative en amont de la buse ; $\rho = 1\,000$ kg/m³ ; vitesse en amont et pertes négligées.

**On cherche.** La vitesse $v$ du jet, le diamètre $d$ de la buse et la force de recul $F$.

**Raisonnement.** Démonstration directe : on applique le théorème de Bernoulli, puis la définition du débit, puis le théorème de la quantité de mouvement au pistolet.

:::: calcul Vitesse et buse
- [3] Bernoulli entre l'amont de la buse, où la vitesse est négligeable, et le jet à l'air libre ; puis la continuité :

  $$v = \sqrt{\frac{2 \, p}{\rho}} \qquad d = \sqrt{\frac{4 \, Q}{\pi \, v}}$$

- [4] $v = \sqrt{30\,000} \approx 173{,}2$ m/s ; $d \approx \sqrt{4 \times 1{,}333 \times 10^{-4} / (\pi \times 173{,}2)} \approx 9{,}90 \times 10^{-4}$ m.
- [1] Le jet sort à ≈ 173 m/s d'une buse de ≈ 0,99 mm.

::::

:::: calcul Force de recul
- [3] Le volume de contrôle est le pistolet : l'eau y entre lentement et en sort à $v$ ; le pistolet subit la réaction :

  $$F = \rho \, Q \, v = 2 \, p \, S$$

- [4] $F \approx 1\,000 \times 1{,}333 \times 10^{-4} \times 173{,}2 \approx 23{,}1$ N.
- [2] Par la pression : $2 \times 150 \times 10^5 \times 7{,}70 \times 10^{-7} \approx 23{,}1$ N, le même résultat.
- [1] L'opérateur retient ≈ 23,1 N.

::::

**Conclusion.** Le jet sort à ≈ 173 m/s d'une buse de ≈ 0,99 mm ; le pistolet recule avec ≈ 23,1 N, l'équivalent de ≈ 2,4 kg à tenir à bout de bras.

:::

```python run
from math import pi, sqrt

WATER_DENSITY = 1000  # kg/m³
GRAVITY = 9.81  # N/kg
FLOW_LITRES = 8  # L/min
PRESSURE = 150e5  # Pa
LITRES_PER_MINUTE = 60_000  # 1 m³/s = 60 000 L/min
MILLIMETRES_PER_METRE = 1000

flow = FLOW_LITRES / LITRES_PER_MINUTE
jet_speed = sqrt(2 * PRESSURE / WATER_DENSITY)
nozzle_diameter = sqrt(4 * flow / (pi * jet_speed))
recoil = WATER_DENSITY * flow * jet_speed
equivalent_mass = recoil / GRAVITY
nozzle_millimetres = MILLIMETRES_PER_METRE * nozzle_diameter
print(f"v = {jet_speed:.1f} m/s, buse = {nozzle_millimetres:.2f} mm")
print(f"recul = {recoil:.1f} N, soit {equivalent_mass:.1f} kg")
```

![Recul d'un pistolet de nettoyage haute pression, buse de Ø ≈ 0,99 mm : la vitesse du jet vaut v = √(2 p / ρ), et la force de recul F = ρ S v² = 2 p S croît comme la pression ; à 150 bar, le jet sort à ≈ 173 m/s avec 8 L/min, et l'opérateur retient ≈ 23,1 N, le poids d'une masse de ≈ 2,4 kg](img/qdm-graphe-ex2.svg)

**Sur le graphe.**

- **La droite rouge.** Pour une buse donnée, le recul vaut $2 p S$ : il est proportionnel à la pression.
- **Le point.** À 150 bar, ≈ 23,1 N.
- **Interprétation.** C'est pourquoi les pistolets haute pression ont une poignée et une gâchette de sécurité : le recul est réel et brutal à l'ouverture.

## Exercice 3 — Choisir et régler la pompe d'arrosage (exercice pivot : point de fonctionnement)

On équipe l'arrosage centralisé du cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md) d'une pompe centrifuge entraînée à 2 900 tr/min. Il faut 72,4 L/min pour que les jets sortent à 12 m/s ; à ce débit, le réseau demande 13,52 m. Toutes ses pertes et la vitesse des jets variant comme $Q^2$, sa courbe est $H = 2{,}5 + k Q^2$. Le fournisseur propose deux pompes : A, $H = 16 - 0{,}0008 \, Q^2$, et B, $H = 20 - 0{,}0010 \, Q^2$, avec $Q$ en L/min. On prend un rendement de 0,55.

![Le circuit d'arrosage à équiper d'une pompe centrifuge : bac, pompe entraînée par un moteur à 2 900 tr/min, piloté ou non par un variateur de fréquence, conduite de Ø 25 mm, rampe de 8 buses à 2,5 m au-dessus de la surface ; il faut 72,4 L/min pour que les jets sortent à 12 m/s ; réseau H = 2,5 + 0,0021 Q² ; pompe A : H = 16 − 0,0008 Q² ; pompe B : H = 20 − 0,0010 Q², Q en L/min](img/qdm-montage.svg)

1. Calculer le coefficient $k$ du réseau.
2. Trouver le point de fonctionnement avec chaque pompe et la vitesse des jets. Laquelle convient ?
3. Calculer la puissance absorbée avec la pompe B.
4. Avec un variateur, à quelle vitesse faut-il faire tourner la pompe B pour obtenir juste 72,4 L/min ? Quelle puissance absorbe-t-elle alors ?

**Solution**

1. $k = (13{,}52 - 2{,}5) / 72{,}4^2 \approx 0{,}0021$ m / (L/min)².

2. A : $Q \approx \sqrt{13{,}5 / 0{,}0029} \approx 68{,}2$ L/min, $H \approx 12{,}28$ m, jets à $12 \times 68{,}2 / 72{,}4 \approx 11{,}3$ m/s : insuffisant. B : $Q \approx 75{,}1$ L/min, $H \approx 14{,}36$ m, jets à ≈ 12,45 m/s : la pompe B convient.

3. $P \approx 9\,810 \times 1{,}252 \times 10^{-3} \times 14{,}36 / 0{,}55 \approx 321$ W : moteur de 0,37 kW.

4. Il faut $20 \, r^2 - 0{,}0010 \times 72{,}4^2 = 13{,}52$, donc $r^2 \approx 0{,}938$, $r \approx 0{,}9685$ et $N \approx 2\,809$ tr/min ; la pompe absorbe alors ≈ 291 W, ≈ 9 % de moins.

::: demonstration

**Données.** $Q_c = 72{,}4$ L/min ; $H_c = 13{,}52$ m ; $H_g = 2{,}5$ m ; A : $H_0 = 16$, $a = 0{,}0008$ ; B : $H_0 = 20$, $a = 0{,}0010$ ; $N_1 = 2\,900$ tr/min ; $\eta = 0{,}55$ ; courbes en $H$ (m) et $Q$ (L/min).

**On cherche.** Le coefficient $k$ du réseau, le point de fonctionnement $(Q_F\,;\,H_F)$ avec chaque pompe, la puissance absorbée avec B, puis la vitesse $N$ qui donne juste $Q_c$ et la puissance correspondante.

**Raisonnement.** Démonstration directe : le point de fonctionnement est l'intersection des deux courbes ; on résout l'équation en $Q^2$, puis on applique la définition de la puissance hydraulique et les lois de similitude.

:::: calcul Coefficient du réseau
- [3] La courbe du réseau passe par le point demandé :

  $$k = \frac{H_c - H_g}{Q_c^2}$$

- [4] $k = 11{,}02 / 72{,}4^2 = 11{,}02 / 5\,241{,}76 \approx 2{,}10 \times 10^{-3}$ m / (L/min)².
- [1] Le réseau suit $H = 2{,}5 + 0{,}0021 \, Q^2$.

::::

:::: calcul Points de fonctionnement
- [3] On égale la hauteur de la pompe et celle du réseau ; la vitesse des jets est proportionnelle au débit :

  $$Q_F = \sqrt{\frac{H_0 - H_g}{a + k}} \qquad v_{\text{jet}} = 12 \times \frac{Q_F}{72{,}4}$$

- [4] A : $a + k \approx 0{,}002902$, $Q_F \approx \sqrt{13{,}5 / 0{,}002902} \approx 68{,}2$ L/min, $H \approx 16 - 0{,}0008 \times 4\,651 \approx 12{,}28$ m, $v_{\text{jet}} \approx 11{,}3$ m/s. B : $a + k \approx 0{,}003102$, $Q_F \approx \sqrt{17{,}5 / 0{,}003102} \approx 75{,}1$ L/min, $H \approx 20 - 5{,}64 \approx 14{,}36$ m, $v_{\text{jet}} \approx 12{,}45$ m/s.
- [1] Seule la pompe B atteint 12 m/s.

::::

:::: calcul Puissance et réglage par la vitesse
- [3] La puissance absorbée vaut $\rho g Q H / \eta$ ; à la vitesse $r N_1$, la courbe de B devient $H = 20 \, r^2 - a Q^2$, et on impose qu'elle passe par le point demandé :

  $$P = \frac{\rho \, g \, Q \, H}{\eta} \qquad r^2 = \frac{H_c + a \, Q_c^2}{H_0}$$

- [4] $P_B \approx 9\,810 \times 1{,}252 \times 10^{-3} \times 14{,}36 / 0{,}55 \approx 321$ W ; $r^2 = (13{,}52 + 0{,}0010 \times 72{,}4^2) / 20 = 18{,}761\,76 / 20 \approx 0{,}938$, $r \approx 0{,}9685$, $N \approx 0{,}9685 \times 2\,900 \approx 2\,809$ tr/min ; $P \approx 9\,810 \times 1{,}207 \times 10^{-3} \times 13{,}52 / 0{,}55 \approx 291$ W.
- [2] Le rendement est supposé le même aux deux vitesses, ce que les lois de similitude justifient pour des points semblables voisins.
- [1] Le variateur règle la pompe à ≈ 2 809 tr/min et économise ≈ 30 W.

::::

**Conclusion.** La pompe A ne donne que ≈ 68,2 L/min ; la pompe B donne ≈ 75,1 L/min sous ≈ 14,36 m et absorbe ≈ 321 W, avec un moteur de 0,37 kW. Avec un variateur à ≈ 2 809 tr/min, elle donne juste 72,4 L/min et n'absorbe que ≈ 291 W.

:::

```python run
from math import sqrt

WATER_DENSITY = 1000  # kg/m³
GRAVITY = 9.81  # N/kg
EFFICIENCY = 0.55
REQUIRED_FLOW = 72.4  # L/min
REQUIRED_HEAD = 13.52  # m
STATIC_HEAD = 2.5  # m
REQUIRED_JET_SPEED = 12  # m/s, jet speed at the required flow
NOMINAL_SPEED = 2900  # tr/min
LITRES_PER_MINUTE = 60_000  # 1 m³/s = 60 000 L/min
PUMPS = {"A": (16, 0.0008), "B": (20, 0.0010)}  # H0 (m), a (m per (L/min)²)


def absorbed_power(flow_litres, head):
    """Power absorbed by the pump, in W, for a flow in L/min."""
    flow = flow_litres / LITRES_PER_MINUTE
    return WATER_DENSITY * GRAVITY * flow * head / EFFICIENCY


network_coefficient = (REQUIRED_HEAD - STATIC_HEAD) / REQUIRED_FLOW**2
for name, (shutoff_head, pump_coefficient) in PUMPS.items():
    total_coefficient = pump_coefficient + network_coefficient
    flow = sqrt((shutoff_head - STATIC_HEAD) / total_coefficient)
    head = shutoff_head - pump_coefficient * flow**2
    jet_speed = REQUIRED_JET_SPEED * flow / REQUIRED_FLOW
    power = absorbed_power(flow, head)
    print(f"{name} : Q = {flow:.1f} L/min, H = {head:.2f} m, "
          f"jets {jet_speed:.2f} m/s, P = {power:.0f} W")

shutoff_head, pump_coefficient = PUMPS["B"]
speed_ratio_squared = (
    REQUIRED_HEAD + pump_coefficient * REQUIRED_FLOW**2
) / shutoff_head
speed_ratio = sqrt(speed_ratio_squared)
drive_speed = speed_ratio * NOMINAL_SPEED
drive_power = absorbed_power(REQUIRED_FLOW, REQUIRED_HEAD)
print(f"variateur : N = {drive_speed:.0f} tr/min, P = {drive_power:.0f} W")
```

![Choix de la pompe d'arrosage : la courbe du réseau, H = 2,5 + 0,0021 Q², coupe la pompe A en ≈ 68,2 L/min sous ≈ 12,28 m, trop peu, les jets ne sortent qu'à ≈ 11,3 m/s ; elle coupe la pompe B en ≈ 75,1 L/min sous ≈ 14,36 m, jets à ≈ 12,45 m/s, ≈ 321 W absorbés ; avec un variateur réglé à ≈ 2 809 tr/min, la pompe B donne juste 72,4 L/min sous 13,52 m, et ≈ 291 W](img/qdm-graphe-ex3.svg)

**Sur le graphe.**

- **Le point A.** La pompe A croise le réseau à gauche de la droite des 72,4 L/min : débit insuffisant.
- **Le point B.** La pompe B la dépasse un peu : les jets sortent à ≈ 12,45 m/s.
- **Interprétation.** La courbe pointillée de B à 2 809 tr/min passe juste par le point demandé : le variateur ajuste la pompe au besoin, sans vanne qui gaspille de la charge.

# Ce qu'il faut retenir

- Les forces sur un volume de contrôle font varier la quantité de mouvement du débit.
  - $\boldsymbol{\sum \vec F_{\text{ext}} = \rho \, Q \left(\vec v_2 - \vec v_1\right)}$
- Un jet pousse une plaque, et deux fois plus s'il est renvoyé.
  - $\boldsymbol{F = \rho \, Q \, v}$
- Un coude à 90° est poussé vers l'extérieur sur chaque axe.
  - $\boldsymbol{F_x = F_y = p \, S + \rho \, Q \, v}$
- La pompe travaille à l'intersection de sa courbe et de celle du réseau.
  - $\boldsymbol{H_0 - a \, Q^2 = H_g + k \, Q^2}$
- La vitesse de rotation règle la pompe.
  - $\boldsymbol{Q \propto N, \; H \propto N^2, \; P \propto N^3}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Effort d'un jet sur une pièce | $F = \rho Q v$, ou $2 \rho Q v$ s'il est renvoyé | Exercice 1 |
| Recul d'une lance ou d'un pistolet | $F = \rho Q v = 2 p S$ | Exercice 2 |
| Effort sur un coude | $p S + \rho Q v$ sur chaque axe | Exemple travaillé |
| Débit réel d'une pompe | intersection pompe et réseau | Exercice 3 |
| Régler une pompe | similitude, $r^2 = (H_c + a Q_c^2) / H_0$ | Exercice 3 |

# Ressources et liens

- [Vidéos : théorème de la quantité de mouvement en mécanique des fluides (YouTube)](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+quantit%C3%A9+de+mouvement+m%C3%A9canique+des+fluides+jet+coude)
- [Vidéos : point de fonctionnement d'une pompe centrifuge (YouTube)](https://www.youtube.com/results?search_query=point+de+fonctionnement+pompe+centrifuge+courbe+r%C3%A9seau)
- [Vidéos : lois de similitude des pompes et variateur de vitesse (YouTube)](https://www.youtube.com/results?search_query=lois+de+similitude+pompe+centrifuge+variateur)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
