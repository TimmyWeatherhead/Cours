---
id: Timmy-PHY-MFL-QMOU-001
titre: Quantité de mouvement d'un fluide, efforts sur les coudes et les jets, pompe sur son réseau
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, mécanique des fluides, quantité de mouvement, théorème d'Euler, jet, coude, pompe centrifuge, point de fonctionnement, similitude]
metiers: [Conception mécanique et calcul, Maintenance]
ordre: 4
resume: En écoulement permanent, la somme des forces extérieures sur un volume de contrôle vaut le débit de quantité de mouvement qui sort moins celui qui entre, ΣF = ρ Q (v₂ − v₁). Un jet qui frappe une plaque la pousse de ρ Q v, deux fois plus s'il est renvoyé ; un coude subit p S + ρ Q v sur chaque axe. Une pompe centrifuge travaille à l'intersection de sa courbe H(Q) et de la courbe du réseau ; les lois de similitude, Q ∝ N, H ∝ N², P ∝ N³, permettent de la régler par la vitesse.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [fluides réels et pertes de charge](pertes-de-charge-fluides-reels.md) (BUT), [Bernoulli](bernoulli-fluide-parfait.md) (BUT), [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md) (BUT) · outil mathématique : [vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md) · **Sert à** : le dimensionnement des supports de tuyauterie, le choix et le réglage d'une pompe, [les équations de Navier-Stokes](navier-stokes-poiseuille-couche-limite.md) (BAC+4)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R5.05 « Ingénierie de construction mécanique » (« Notions élémentaires d'hydraulique industrielle ») ; le théorème d'Euler et les pompes centrifuges n'y sont pas nommés, ce cours les présente en plus

**À la fin de ce cours, vous saurez :**

- calculer la force d'un jet sur un mur, une pièce ou un pistolet (exercices 1, 2 et 3) ;
- calculer l'effort de l'eau sur une réduction (exercice 4) ;
- trouver la vitesse qui donne le plus de puissance à une roue à augets (exercice 5) ;
- choisir une pompe centrifuge et régler sa vitesse (exercice 6) ;
- choisir l'ancrage d'un coude réducteur (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un fluide qui change de vitesse pousse sur ce qui le dévie

Vous ouvrez la gâchette du nettoyeur haute pression : le pistolet recule dans la main. Dans la conduite voisine, l'eau pousse sur chaque coude, sans bruit. Il faut calculer ces forces pour choisir les colliers.

**Le fluide de ce cours est incompressible, en écoulement permanent.** On néglige ses frottements dans les coudes et les jets. On les compte dans la courbe du réseau.

<!-- zone-niveau bilan-efforts : BAC+1 → BAC+3 -->
::: niveau BAC+1
Le cours de [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) relie les forces à l'accélération d'une pièce : $\sum \vec F = m \, \vec a_G$. La pièce garde toujours la même masse. Dans un coude, au contraire, l'eau se renouvelle sans cesse.

On écrit donc la même loi avec la **quantité de mouvement**, le produit de la masse par la vitesse, $\vec p = m \, \vec v$, en kg·m/s : $\sum \vec F = \mathrm{d}\vec p / \mathrm{d}t$.

Un jet d'eau de Ø 4 mm sort à 12 m/s. Il apporte 0,151 kg d'eau chaque seconde, donc $0{,}151 \times 12 \approx 1{,}81$ kg·m/s. Une plaque qui arrête ce jet reçoit une force de 1,81 N.
:::

::: niveau BAC+2
Le cours de [Bernoulli](bernoulli-fluide-parfait.md) fait un bilan d'énergie : il donne la pression et la vitesse, mais pas les **efforts** sur un coude ou une lance.

On les obtient avec le [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md), écrit avec la **quantité de mouvement** $\vec p = m \, \vec v$, en kg·m/s : $\sum \vec F = \mathrm{d}\vec p / \mathrm{d}t$. Cette forme convient à un fluide, dont la masse se renouvelle sans cesse.

Un jet de Ø 4 mm à 12 m/s apporte 1,81 kg·m/s chaque seconde. La plaque qui l'arrête reçoit 1,81 N.
:::

::: niveau BAC+3
Le cours de [Bernoulli](bernoulli-fluide-parfait.md) faisait un bilan d'énergie. Il ne dit rien des **efforts** : quelle force faut-il pour tenir un coude ou une lance d'incendie ? Pour cela, on applique au fluide le [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md), $\sum \vec F = \mathrm{d}\vec p / \mathrm{d}t$, où $\vec p = m \, \vec v$ est la **quantité de mouvement**.
:::

<!-- zone-niveau volume-controle : BAC+1 → BAC+3 -->
::: niveau BAC+1
En statique, on isole une pièce avant de faire le bilan des actions. Ici, on isole une portion de conduite remplie de fluide : c'est le **volume de contrôle**. Le fluide entre par la section 1 et sort par la section 2.

Le **débit massique** $\rho Q$ est la masse qui passe chaque seconde, en kg/s. Une conduite qui débite 149 L/min laisse passer 2,48 kg d'eau par seconde.

Chaque seconde, le volume reçoit $\rho Q \, \vec v_1$ et rend $\rho Q \, \vec v_2$. La différence de ces deux **vecteurs** est égale à la somme des forces extérieures : pressions sur les sections, action des parois, poids.

Dans un coude à 90°, la vitesse garde sa valeur, 1,265 m/s, mais tourne. Le vecteur $\vec v_2 - \vec v_1$ vaut $\sqrt 2 \times 1{,}265 \approx 1{,}79$ m/s : il n'est pas nul.
:::

::: niveau BAC+2
On isole une portion de conduite, le **volume de contrôle**, comme on isole un solide en statique. Chaque seconde, la même masse $\rho Q$, le **débit massique**, y entre à $\vec v_1$ et en sort à $\vec v_2$.

La quantité de mouvement qui sort moins celle qui entre, $\rho Q \, (\vec v_2 - \vec v_1)$, est égale à la somme des forces extérieures : pressions sur les sections, action des parois, poids. C'est une différence de vecteurs : dans un coude, la vitesse garde sa valeur mais change de direction.
:::

::: niveau BAC+3
On isole une portion de conduite, le **volume de contrôle**. Chaque seconde, une masse $\rho Q$ y entre à la vitesse $\vec v_1$ et la même masse en sort à $\vec v_2$. La quantité de mouvement qui sort moins celle qui entre est égale à la somme des forces extérieures : pressions sur les sections, action des parois, poids.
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
Un jet qui frappe une plaque perpendiculaire s'étale et repart sur les côtés. Dans l'axe du jet, sa vitesse tombe à zéro. La plaque reçoit en retour une force égale, d'après le principe des actions réciproques.

Un **auget** est une petite coupe creuse qui renvoie le jet vers l'arrière. La vitesse passe de 12 m/s à −12 m/s : la variation est deux fois plus grande, et la force double. La turbine **Pelton** des centrales de montagne utilise ce principe.

Dans un coude, la paroi dévie le fluide. Le fluide pousse donc le coude vers l'extérieur du virage. Il faut y ajouter les [forces de pression](forces-pression-parois.md) sur les deux sections. Dans une conduite de Ø 50 mm sous 2 bar, elles valent 393 N, contre 3 N pour le changement de direction.
:::

::: niveau BAC+2
Un jet qui frappe une plaque y perd sa vitesse dans l'axe : la plaque reçoit la quantité de mouvement perdue chaque seconde. Un auget creux renvoie le jet vers l'arrière, de $v$ à $-v$ : la force double. C'est le principe de la turbine **Pelton**.

Dans un coude, la paroi dévie le fluide, qui pousse le coude vers l'extérieur du virage. Les forces de pression s'y ajoutent. On compte la pression relative, car l'atmosphère agit aussi sur l'extérieur du coude.

Dans une conduite de Ø 50 mm sous 2 bar, la pression donne 393 N sur chaque axe, et le changement de direction 3 N. Des colliers doivent tenir la conduite.
:::

::: niveau BAC+3
Un jet qui frappe une plaque y perd sa vitesse dans l'axe : la plaque reçoit une force. Un auget creux renvoie le jet vers l'arrière, de $v$ à $-v$ : la force double. C'est le principe de la turbine **Pelton**.

Dans un coude, la paroi dévie le fluide, qui pousse le coude vers l'extérieur du virage. À la pression des réseaux d'atelier, les forces de pression dominent. Des colliers ou un massif doivent tenir la conduite.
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
Une **pompe centrifuge** est une roue à aubes qui tourne vite et lance le liquide vers l'extérieur. On compte l'énergie qu'elle donne comme une **hauteur** $H$, en mètres de liquide. Une hauteur de 14,36 m d'eau vaut $\rho g H \approx 1{,}41$ bar.

Plus la pompe débite, moins elle donne de hauteur : sa courbe $H(Q)$, fournie par le constructeur, descend.

Le **réseau** (tuyaux, coudes, buses) demande au contraire plus de hauteur quand le débit grandit. Il faut monter l'eau de la **hauteur géométrique**, lui donner sa vitesse et vaincre les frottements. Ces deux derniers termes croissent comme $Q^2$.

La pompe se place d'elle-même au croisement des deux courbes : c'est le **point de fonctionnement**.
:::

::: niveau BAC+2
Une **pompe centrifuge** donne au fluide la hauteur manométrique $H$ du cours de [Bernoulli](bernoulli-fluide-parfait.md), mais cette hauteur n'est pas fixe : elle baisse quand le débit augmente. Le constructeur fournit la courbe $H(Q)$.

Le **réseau** demande une hauteur qui grandit avec le débit. Le cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md) l'a calculée pour un seul débit : 13,52 m à 72,4 L/min, dont 2,5 m de hauteur géométrique. Si les coefficients de pertes varient peu, le reste croît comme $Q^2$.

La pompe se place d'elle-même au croisement des deux courbes : c'est le **point de fonctionnement**.
:::

::: niveau BAC+3
Une **pompe centrifuge** donne d'autant moins de hauteur qu'on lui demande de débit : sa courbe $H(Q)$ descend. La courbe du **réseau** part de la hauteur géométrique et monte comme $Q^2$, à cause des [pertes de charge](pertes-de-charge-fluides-reels.md). La pompe se place d'elle-même au croisement des deux courbes : c'est le **point de fonctionnement**.
:::

```mermaid
flowchart TB
    P["Courbe de la pompe<br/>H descend avec Q"] --> F["Point de<br/>fonctionnement"]
    R["Courbe du réseau<br/>H = H_g + k Q²"] --> F
    F --> V["Vitesse N changée<br/>lois de similitude"]
    V --> F
```

> **À retenir** : on ne choisit pas le débit d'une pompe centrifuge. On choisit la pompe et le réseau ; le débit est leur intersection.

::: facile
La pompe donne moins de hauteur quand elle débite plus.
Le tuyau demande plus de hauteur quand le débit grandit.
La pompe travaille au point où les 2 courbes se croisent.
:::

# Les formules

## Le théorème de la quantité de mouvement

$$\sum \vec F_{\text{ext}} = \rho \, Q \left(\vec v_2 - \vec v_1\right)$$

- $\sum \vec F_{\text{ext}}$ est la somme des forces extérieures sur le fluide, en N ;
- $\rho \, Q$ est le débit massique, en kg/s ;
- $\vec v_1$ et $\vec v_2$ sont les vitesses à l'entrée et à la sortie, en m/s.

Les forces extérieures sont les forces de pression $p_1 S_1$ et $p_2 S_2$, dirigées vers l'intérieur du volume, l'action $\vec R$ des parois et le poids. L'effort du fluide sur la paroi est $\vec F = -\vec R$.

Par exemple, 2 kg/s d'eau qui passent de 1 à 4 m/s en ligne droite reçoivent une force totale de $2 \times (4 - 1) = 6$ N.

**Ce que cela représente.**

- **Données.** Une conduite droite de Ø 50 mm, sans changement de section, où l'eau circule à 1,26 m/s.
- **Méthode.** La vitesse est la même à l'entrée et à la sortie : $\vec v_2 = \vec v_1$.
- **Résultat.** $\rho Q (\vec v_2 - \vec v_1) = \vec 0$ : la paroi n'équilibre que les différences de pression et le poids.
- **Interprétation.** Le débit ne crée un effort que si la vitesse change, en valeur ou en direction : dans un coude, un rétrécissement, un jet.

::: demonstration Le théorème de la quantité de mouvement

**Données.** Un écoulement permanent traverse un volume de contrôle fixe, de l'entrée 1 à la sortie 2. Le débit $Q$ et la masse volumique $\rho$ sont constants. La vitesse est uniforme sur chaque section.

**On cherche.** La somme des forces extérieures sur le fluide du volume.

**Raisonnement.** Démonstration directe : on suit le fluide pendant une petite durée $\Delta t$, puis on applique le principe fondamental de la dynamique.

**Étape 1, ce qui change.** Pendant $\Delta t$, une masse $\rho \, Q \, \Delta t$ entre à $\vec v_1$ et la même masse sort à $\vec v_2$. Le reste du volume ne change pas, car l'écoulement est permanent.

**Étape 2, la variation.** Le système suivi gagne ce qui sort et perd ce qui entre :

$$\Delta \vec p = \rho \, Q \, \Delta t \, \vec v_2 - \rho \, Q \, \Delta t \, \vec v_1$$

**Étape 3, le principe fondamental.** La somme des forces est la variation de quantité de mouvement par seconde :

$$\sum \vec F_{\text{ext}} = \frac{\Delta \vec p}{\Delta t} = \rho \, Q \left(\vec v_2 - \vec v_1\right)$$

**Conclusion.** La somme des forces, en newtons, est le débit de quantité de mouvement qui sort moins celui qui entre.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne, « Conservation de la quantité de mouvement : exemple »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf)

:::

## La force d'un jet sur un obstacle fixe

$$F = \rho \, Q \, v \text{ (plaque plane)} \qquad F = 2 \, \rho \, Q \, v \text{ (jet renvoyé)} \qquad \rho \, Q \, v = \rho \, S \, v^2$$

- $F$ est la force du jet sur l'obstacle, en N ;
- $v$ est la vitesse du jet, en m/s ;
- $S$ est la section du jet, en m².

Par exemple, un jet de 1 kg/s à 10 m/s pousse une plaque plane avec $1 \times 10 = 10$ N.

**Ce que cela représente.**

- **Données.** Un jet d'eau de Ø 4 mm, de section $S \approx 1{,}257 \times 10^{-5}$ m², sort à 12 m/s.
- **Méthode.** Le débit vaut $Q = S \, v$, donc $F = \rho \, S \, v^2$.
- **Résultat.** $F = 1\,000 \times 1{,}257 \times 10^{-5} \times 12^2 \approx 1{,}81$ N.
- **Interprétation.** La force croît comme le carré de la vitesse : un jet 2 fois plus rapide pousse 4 fois plus fort.

::: demonstration La force d'un jet

**Données.** Un jet horizontal de section $S$ arrive à la vitesse $v$ sur un obstacle fixe. Il est à la pression atmosphérique. On néglige son poids et les frottements.

**On cherche.** La force $F$ du jet sur l'obstacle, dans l'axe du jet.

**Raisonnement.** Démonstration directe : on projette le théorème de la quantité de mouvement sur l'axe du jet.

**Étape 1, la plaque plane.** La vitesse dans l'axe passe de $v$ à 0. L'obstacle exerce sur le fluide :

$$R = \rho \, Q \, (0 - v) = -\rho \, Q \, v$$

**Étape 2, le jet renvoyé.** La vitesse passe de $v$ à $-v$ :

$$R = \rho \, Q \, (-v - v) = -2 \, \rho \, Q \, v$$

**Étape 3, l'action du jet.** Le principe des actions réciproques donne $F = -R$. On remplace ensuite $Q$ par $S \, v$.

**Conclusion.** La force, en newtons, vaut $\rho \, Q \, v = \rho \, S \, v^2$ sur une plaque, et le double si le jet repart en arrière.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne, « Conservation de la quantité de mouvement : exemple », pour le bilan utilisé](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf)

:::

## L'effort sur un coude à 90°

Pour un coude à 90° de section constante, de l'axe $x$ vers l'axe $y$, sans perte, le fluide exerce sur le coude :

$$F_x = p \, S + \rho \, Q \, v \qquad F_y = p \, S + \rho \, Q \, v \qquad F = \sqrt{2} \left(p \, S + \rho \, Q \, v\right)$$

- $p$ est la pression relative de l'eau, en Pa ;
- $S$ est la section intérieure, en m² ;
- $F_x$ et $F_y$ sont les valeurs des deux composantes, en N.

$F_x$ est dirigée dans le sens de l'entrée ; $F_y$ est opposée au sens de la sortie. La résultante, à 45°, pousse le coude vers l'extérieur du virage.

Par exemple, avec $p S = 100$ N et $\rho Q v = 20$ N, chaque composante vaut 120 N.

**Ce que cela représente.**

- **Données.** Une conduite de refroidissement : Ø 50 mm, 2 bar relatifs, 149 L/min.
- **Méthode.** On calcule chaque terme de $F_x = p \, S + \rho \, Q \, v$, puis $F = \sqrt 2 \, F_x$.
- **Résultat.** $F_x = F_y = 392{,}7 + 3{,}1 \approx 395{,}8$ N et $F \approx 559{,}8$ N.
- **Interprétation.** À cette vitesse, la pression fait 99 % de l'effort. C'est elle qui dimensionne le collier.

![Efforts du fluide sur un coude à 90° de Ø 50 mm, à 2 bar, débit 149 L/min : sur l'axe de l'entrée, F_x = p S + ρ Q v ≈ 392,7 + 3,14 ≈ 395,8 N ; sur l'axe de la sortie, F_y ≈ 395,8 N aussi, vers l'extérieur du coude ; la résultante vaut ≈ 559,8 N, à 45°, dirigée vers l'extérieur de la courbure : un collier ou un massif doit la reprendre](img/qdm-coude.svg)

::: demonstration L'effort sur un coude à 90°

**Données.** L'eau entre selon $x$ et sort selon $y$, à la même vitesse $v$ et à la même pression relative $p$. On néglige le poids et la perte de charge.

**On cherche.** Les composantes de l'effort $\vec F$ du fluide sur le coude, puis sa norme.

**Raisonnement.** Démonstration directe : on projette le théorème de la quantité de mouvement sur les deux axes.

:::: calcul Les deux projections
- [3] Sur $x$, la pression d'entrée pousse et la vitesse passe de $v$ à 0. Sur $y$, la pression de sortie retient et la vitesse passe de 0 à $v$ :

  $$p \, S + R_x = \rho \, Q \, (0 - v) \qquad -p \, S + R_y = \rho \, Q \, (v - 0)$$

- [4] On isole l'action de la paroi : $R_x = -(p \, S + \rho \, Q \, v)$ et $R_y = p \, S + \rho \, Q \, v$.
- [1] L'effort du fluide est l'opposé : $p \, S + \rho \, Q \, v$ selon $x$, et la même valeur selon $-y$.

::::

:::: calcul La norme
- [3] Les deux composantes sont perpendiculaires et égales :

  $$F = \sqrt{F_x^2 + F_y^2} = \sqrt{2 \, F_x^2}$$

- [4] Comme $F_x$ est positif, $\sqrt{2 \, F_x^2} = \sqrt 2 \, F_x$.
- [1] $F = \sqrt 2 \left(p \, S + \rho \, Q \, v\right)$.

::::

**Conclusion.** L'effort, en newtons, est porté par la bissectrice du coude et dirigé vers l'extérieur du virage.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne, « Conservation de la quantité de mouvement : exemple », pour le bilan utilisé](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf)

:::

## Le point de fonctionnement d'une pompe

On modélise la courbe de la pompe et celle du réseau par des paraboles, et on cherche leur intersection :

$$H_{\text{pompe}} = H_0 - a \, Q^2 \qquad H_{\text{réseau}} = H_g + k \, Q^2 \qquad Q_F = \sqrt{\frac{H_0 - H_g}{a + k}}$$

- $H_0$ est la hauteur de la pompe à débit nul, en m ;
- $H_g$ est la hauteur géométrique, en m ;
- $a$ et $k$ sont les coefficients de la pompe et du réseau, en m/(L/min)² si $Q$ est en L/min.

Par exemple, pour $H = 10 - 0{,}01 \, Q^2$ et $H = 2 + 0{,}01 \, Q^2$, on trouve $Q_F = \sqrt{8 / 0{,}02} = 20$ L/min.

**Ce que cela représente.**

- **Données.** Une pompe $H = 20 - 0{,}0010 \, Q^2$ sur le réseau d'arrosage $H = 2{,}5 + k \, Q^2$, avec $k \approx 0{,}002102$, arrondi à 0,0021 sur les dessins ; $Q$ en L/min, $H$ en m.
- **Méthode.** On applique $Q_F = \sqrt{(H_0 - H_g) / (a + k)}$, puis $H_F = H_0 - a \, Q_F^2$.
- **Résultat.** $Q_F = \sqrt{17{,}5 / 0{,}003102} \approx 75{,}1$ L/min et $H_F \approx 14{,}36$ m.
- **Interprétation.** La pompe ne donne ni son débit maximal ni sa hauteur maximale : le réseau fixe le point.

![Point de fonctionnement d'une pompe centrifuge : la courbe de la pompe, H = 20 − 0,0010 Q², descend quand le débit augmente ; la courbe du réseau, H = 2,5 + 0,0021 Q², part de la hauteur géométrique 2,5 m et monte comme le carré du débit, à cause des pertes et de la vitesse des jets ; la pompe travaille à leur intersection : ≈ 75,1 L/min sous ≈ 14,36 m](img/qdm-courbes.svg)

::: demonstration Le débit au point de fonctionnement

**Données.** La pompe suit $H = H_0 - a \, Q^2$ et le réseau $H = H_g + k \, Q^2$, avec $H_0 > H_g$, $a > 0$ et $k > 0$.

**On cherche.** Le débit $Q_F$ commun à la pompe et au réseau.

**Raisonnement.** Démonstration directe : en régime permanent, la hauteur fournie est égale à la hauteur demandée.

:::: calcul Résoudre l'égalité des hauteurs
- [3] On égale les deux hauteurs, puis on regroupe les termes en $Q^2$ :

  $$H_0 - a \, Q_F^2 = H_g + k \, Q_F^2 \qquad (a + k) \, Q_F^2 = H_0 - H_g$$

- [4] On divise par $a + k$, qui est positif : $Q_F^2 = (H_0 - H_g) / (a + k)$. Un débit est positif, on garde la racine positive.
- [1] $Q_F = \sqrt{(H_0 - H_g) / (a + k)}$.

::::

**Conclusion.** Le débit $Q_F$, en L/min, est unique. Il augmente si la pompe donne plus de hauteur à débit nul ou si le réseau résiste moins.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne, « Pompe » et « Exemple traité : remplissage du réservoir »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf)

:::

## Les lois de similitude

Pour une même pompe tournant à la vitesse $N_2$ au lieu de $N_1$, avec $r = N_2 / N_1$, les points semblables vérifient :

$$Q_2 = r \, Q_1 \qquad H_2 = r^2 \, H_1 \qquad P_2 = r^3 \, P_1$$

- $N_1$ et $N_2$ sont les vitesses de rotation, en tr/min ;
- $r$ est leur rapport, sans unité ;
- $P_1$ et $P_2$ sont les puissances absorbées, en W.

Une courbe $H = H_0 - a \, Q^2$ devient $H = r^2 \, H_0 - a \, Q^2$.

Par exemple, à mi-vitesse, $r = 0{,}5$ : le débit est divisé par 2, la hauteur par 4, la puissance par 8.

**Ce que cela représente.**

- **Données.** La pompe précédente passe de 2 900 à 2 320 tr/min.
- **Méthode.** On calcule $r = N_2 / N_1$, puis $Q_2 = r \, Q_1$ et $H_2 = r^2 \, H_1$.
- **Résultat.** $r = 0{,}8$ : le point 75,1 L/min sous 14,36 m devient 60,1 L/min sous 9,19 m, et $r^3 = 0{,}512$.
- **Interprétation.** Ralentir de 20 % divise presque la puissance par 2. Un variateur de vitesse économise plus d'énergie qu'une vanne qui étrangle le débit.

![Lois de similitude d'une pompe centrifuge : quand la vitesse de rotation passe de 2 900 à 2 320 tr/min, soit 0,8 fois, la courbe de la pompe descend : la hauteur à débit nul passe de 20 m à 12,8 m ; le point de ≈ 75,1 L/min sous ≈ 14,36 m devient ≈ 60,1 L/min sous ≈ 9,19 m ; les points semblables sont sur une parabole qui passe par l'origine ; Q varie comme N, H comme N² et la puissance comme N³](img/qdm-similitude.svg)

::: demonstration Les lois de similitude d'une pompe

**Données.** Une pompe a une roue de diamètre $D$ qui tourne à la vitesse $N$. Le fluide a la masse volumique $\rho$. On néglige l'effet de la viscosité.

**On cherche.** Comment $Q$, $H$ et $P$ varient avec $N$ entre deux points semblables.

**Raisonnement.** Démonstration directe : on forme des nombres sans unité ; deux points de fonctionnement semblables ont les mêmes.

**Étape 1, les nombres sans unité.** $Q$ est en m³/s, $g \, H$ en m²/s² et $P$ en kg·m²/s³. Avec $N$ en s⁻¹, $D$ en m et $\rho$ en kg/m³, on forme :

$$\frac{Q}{N \, D^3} \qquad \frac{g \, H}{N^2 \, D^2} \qquad \frac{P}{\rho \, N^3 \, D^5}$$

**Étape 2, deux vitesses.** La pompe garde son diamètre et son fluide. Quand $N$ devient $r \, N$, les trois nombres restent les mêmes si $Q$ est multiplié par $r$, $H$ par $r^2$ et $P$ par $r^3$.

**Étape 3, la courbe.** On remplace $Q_1$ par $Q_2 / r$ dans la courbe de départ :

$$H_2 = r^2 \left(H_0 - a \, \frac{Q_2^2}{r^2}\right) = r^2 \, H_0 - a \, Q_2^2$$

**Conclusion.** Le débit varie comme $N$, la hauteur en mètres comme $N^2$ et la puissance en watts comme $N^3$.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 2 « Similitude », École polytechnique fédérale de Lausanne, « Théorème de Vaschy-Buckingham », pour la méthode des nombres sans unité](https://lhe.epfl.ch/cours/bachelor/slides/chapitre2.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\rho Q$ | débit massique, en kg/s | 2,48 kg/s dans la conduite de refroidissement |
| $\vec R$ | action des parois sur le fluide, en N | 559,8 N pour le coude de cette conduite |
| $H_0$ | hauteur de la pompe à débit nul, en m | 20 m |
| $H_g$ | hauteur géométrique du réseau, en m | 2,5 m |
| $k$ | coefficient du réseau, en m/(L/min)² | 0,0021 |
| $r$ | rapport des vitesses de rotation, sans unité | 0,8 |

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

Le [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md) s'écrivait pour un solide de masse fixe ; ici, il s'écrit pour un débit de masse qui traverse un volume. Bernoulli donnait les vitesses et les pressions, ce cours en tire les forces.

La courbe du réseau reprend les [pertes de charge](pertes-de-charge-fluides-reels.md) : elle n'est autre que la hauteur manométrique du cours précédent, calculée pour chaque débit.

Le dernier cours du fil 8 descend à l'échelle du fluide lui-même : les équations de Navier-Stokes, l'écoulement de Poiseuille qui justifie $\lambda = 64 / Re$, et la couche limite.

# Exemple travaillé

**L'effort sur un coude de la conduite de refroidissement.** La conduite d'eau de Ø 50 mm débite 149 L/min sous 2 bar relatifs. Un coude à 90° la fait passer de l'horizontale à la verticale.

On cherche l'effort du fluide sur le coude. On néglige le poids et la perte de charge du coude.

**Étape 1, préparer les grandeurs.** On met tout en unités du Système international (SI) :

$$Q = \frac{149}{60\,000} \approx 2{,}483 \times 10^{-3} \text{ m}^3\text{/s} \qquad S = \frac{\pi \times 0{,}05^2}{4} \approx 1{,}963 \times 10^{-3} \text{ m}^2$$

La vitesse vaut $v = Q / S \approx 1{,}265$ m/s.

**Étape 2, les deux termes.** La pression donne $p \, S = 2 \times 10^5 \times 1{,}963 \times 10^{-3} \approx 392{,}7$ N. Le débit donne $\rho \, Q \, v = 2{,}483 \times 1{,}265 \approx 3{,}14$ N.

**Étape 3, l'effort.** $F_x = F_y = 392{,}7 + 3{,}14 \approx 395{,}8$ N, donc $F = \sqrt{2} \, F_x \approx 559{,}8$ N, à 45°, vers l'extérieur du coude.

**Étape 4, la lecture.** Le collier doit reprendre 560 N environ, le poids d'une masse de 57 kg. Le changement de direction n'en représente que 0,8 %.

![Les deux termes de l'effort sur le coude de Ø 50 mm, à 2 bar et 149 L/min : la pression donne p S ≈ 392,7 N, le débit de quantité de mouvement ρ Q v ≈ 3,14 N, soit ≈ 0,8 % seulement ; sur chaque axe, F ≈ 395,8 N ; la résultante vaut ≈ 559,8 N ; à cette vitesse, c'est la pression qui fait presque tout l'effort](img/qdm-graphe-ex.svg)

**Sur le graphe.**

- **La barre orange.** La pression sur la section donne 392,7 N.
- **La barre bleue.** Le changement de direction du débit ne donne que 3,14 N.
- **Interprétation.** La résultante vaut $\sqrt 2$ fois l'effort sur chaque axe : elle est portée par la bissectrice du coude.

# Pièges classiques

> **Piège classique** : oublier les forces de pression sur les sections. **Copie fautive :** « l'eau pousse le coude avec $\rho Q v \approx 3{,}14$ N sur chaque axe ». **Diagnostic :** le bilan ne compte que le débit. **Correction :** on ajoute $p \, S \approx 392{,}7$ N, donc 395,8 N sur chaque axe.

> **Piège n°2** : confondre la force sur le fluide et la force du fluide. **Copie fautive :** « le support reprend $\vec R$, dirigée vers l'intérieur du coude ». **Diagnostic :** $\vec R$ est l'action de la paroi sur le fluide. **Correction :** l'effort sur le coude est $\vec F = -\vec R$, vers l'extérieur du virage.

> **Piège n°3** : lire le débit sur la plaque de la pompe. **Copie fautive :** « la plaque indique 75 L/min, donc j'aurai 75 L/min ». **Diagnostic :** une pompe centrifuge n'a pas de débit propre. **Correction :** le débit se lit à l'intersection de sa courbe et de celle du réseau.

> **Piège n°4** : soustraire les vitesses comme des nombres. **Copie fautive :** « la vitesse vaut 1,265 m/s avant et après le coude, donc le débit ne crée aucun effort ». **Diagnostic :** la direction a changé. **Correction :** on soustrait des vecteurs, axe par axe.

> **Piège n°5** : oublier le signe d'un jet renvoyé. **Copie fautive :** « le jet arrive et repart à 12 m/s, donc la variation est nulle ». **Diagnostic :** le sens de la vitesse s'est inversé. **Correction :** $-12 - 12 = -24$ m/s, et la force vaut $2 \, \rho \, Q \, v$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le jet du tuyau sur le mur

**Difficulté : 1/5**

On rince le sol de l'atelier avec un tuyau dont l'embout, de Ø 20 mm, envoie un jet d'eau horizontal à 5 m/s. Le jet frappe un mur vertical, perpendiculairement, et s'étale le long du mur.

1. Calculer le débit volumique du jet.
2. Calculer son débit massique.
3. Calculer la quantité de mouvement que le jet apporte chaque seconde.
4. En déduire la force du jet sur le mur.

**Solution**

1. **Débit volumique.** $S = \pi \times 0{,}01^2 \approx 3{,}142 \times 10^{-4}$ m², donc $Q = S \, v \approx 1{,}571 \times 10^{-3}$ m³/s.

2. **Débit massique.** $q_m = \rho \, Q = 1\,000 \times 1{,}571 \times 10^{-3} \approx 1{,}571$ kg/s.

3. **Quantité de mouvement.** Chaque seconde, le jet apporte $q_m \, v = 1{,}571 \times 5 \approx 7{,}85$ kg·m/s.

4. **Force.** Dans l'axe du jet, la vitesse passe de $v$ à 0. Le mur reçoit donc $F = q_m \, v \approx 7{,}85$ N.

![Exercice 1 : jet d'eau horizontal de Ø 20 mm à 5 m/s ; débit massique ≈ 1,571 kg/s ; le mur arrête le jet dans son axe et reçoit F = q_m v ≈ 7,85 N ; l'eau repart le long du mur](img/qdm-jet-mur.svg)

**Sur le schéma.**

- **La flèche bleue.** Le jet arrive à 5 m/s et apporte ≈ 7,85 kg·m/s chaque seconde.
- **Les flèches le long du mur.** L'eau repart sur les côtés : dans l'axe du jet, sa vitesse est nulle.
- **Interprétation.** La force sur le mur, ≈ 7,85 N, est la quantité de mouvement que le jet perd chaque seconde.

## Exercice 2 — Le jet d'arrosage sur la pièce

**Difficulté : 2/5**

Une buse de Ø 4 mm envoie un jet d'huile soluble, assimilée à de l'eau, à 12 m/s sur une face plane de la pièce, perpendiculaire au jet.

1. Calculer le débit de la buse, en L/min.
2. Calculer la force du jet sur la pièce.
3. Quelle serait la force sur une poche creuse qui renvoie le jet vers l'arrière ?
4. Les 8 buses de la rampe visent la même face plane. Quelle force le bridage doit-il reprendre ?

**Solution**

1. **Débit.** $S \approx 1{,}257 \times 10^{-5}$ m², donc $Q = S \, v \approx 1{,}508 \times 10^{-4}$ m³/s, soit 9,05 L/min.

2. **Face plane.** $F = \rho \, Q \, v = 1\,000 \times 1{,}508 \times 10^{-4} \times 12 \approx 1{,}81$ N.

3. **Poche creuse.** La vitesse passe de $v$ à $-v$ : $F = 2 \, \rho \, Q \, v \approx 3{,}62$ N.

4. **Bridage.** $8 \times 1{,}81 \approx 14{,}5$ N, très peu devant les efforts de coupe.

![Force d'un jet de buse de Ø 4 mm sur une pièce plane, en fonction de la vitesse du jet : F = ρ S v², une parabole ; à 12 m/s, une buse débite ≈ 9,05 L/min et pousse la pièce de ≈ 1,81 N ; sur une poche creuse qui renvoie le jet, ≈ 3,62 N ; les 8 jets ensemble donnent ≈ 14,5 N sur une pièce plane](img/qdm-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe bleue.** La force suit $\rho S v^2$ : elle quadruple quand la vitesse double.
- **La courbe pointillée.** Un jet renvoyé pousse 2 fois plus à la même vitesse.
- **Interprétation.** À 12 m/s, l'effort reste de l'ordre du newton : l'arrosage ne déplace pas la pièce, mais il chasse bien les copeaux.

## Exercice 3 — Le recul du pistolet de nettoyage

**Difficulté : 3/5**

Un nettoyeur haute pression envoie 8 L/min d'eau sous 150 bar relatifs dans la buse de son pistolet. On néglige la vitesse en amont de la buse et les pertes.

1. Calculer la vitesse du jet avec Bernoulli.
2. Calculer le diamètre de la buse.
3. Calculer la force de recul que l'opérateur doit retenir.
4. Montrer que cette force vaut aussi $2 \, p \, S$, puis contrôler le résultat.

**Solution**

1. **Vitesse.** Bernoulli donne $p = \rho \, v^2 / 2$, donc $v = \sqrt{2 \, p / \rho} = \sqrt{30\,000} \approx 173{,}2$ m/s.

2. **Buse.** $Q = 8 / 60\,000 \approx 1{,}333 \times 10^{-4}$ m³/s et $S = Q / v \approx 7{,}70 \times 10^{-7}$ m². Donc $d = \sqrt{4 \, S / \pi} \approx 0{,}99$ mm.

3. **Recul.** L'eau entre lentement et sort à $v$ : $F = \rho \, Q \, v \approx 23{,}1$ N, le poids d'une masse de 2,4 kg.

4. **Contrôle.** On remplace $Q$ par $S \, v$, puis $\rho \, v^2$ par $2 \, p$ :

   $$F = \rho \, S \, v^2 = 2 \, p \, S = 2 \times 150 \times 10^5 \times 7{,}70 \times 10^{-7} \approx 23{,}1 \text{ N}$$

![Recul d'un pistolet de nettoyage haute pression, buse de Ø ≈ 0,99 mm : la vitesse du jet vaut v = √(2 p / ρ), et la force de recul F = ρ S v² = 2 p S croît comme la pression ; à 150 bar, le jet sort à ≈ 173 m/s avec 8 L/min, et l'opérateur retient ≈ 23,1 N, le poids d'une masse de ≈ 2,4 kg](img/qdm-graphe-ex2.svg)

**Sur le graphe.**

- **La droite rouge.** Pour une buse donnée, le recul vaut $2 p S$ : il est proportionnel à la pression.
- **Le point.** À 150 bar, ≈ 23,1 N.
- **Interprétation.** C'est pourquoi les pistolets haute pression ont une poignée et une gâchette de sécurité : le recul est réel et brutal à l'ouverture.

## Exercice 4 — L'effort sur la réduction au refoulement de la pompe

**Difficulté : 3/5**

Au refoulement d'une pompe, une réduction droite et horizontale fait passer la conduite d'eau de Ø 80 mm à Ø 50 mm. Le débit vaut 15 L/s et la pression relative à l'entrée 2,5 bar. On néglige le poids et la perte de charge de la réduction.

1. Calculer les vitesses à l'entrée et à la sortie.
2. Avec Bernoulli, calculer la pression relative à la sortie.
3. Écrire le théorème de la quantité de mouvement sur l'axe, puis exprimer l'effort $F$ de l'eau sur la réduction.
4. Calculer $F$. Dans quel sens agit-il ?

**Solution**

1. **Vitesses.** $S_1 \approx 5{,}027 \times 10^{-3}$ m² et $S_2 \approx 1{,}963 \times 10^{-3}$ m², donc $v_1 = Q / S_1 \approx 2{,}98$ m/s et $v_2 = Q / S_2 \approx 7{,}64$ m/s.

2. **Pression de sortie.** À la même altitude :

   $$p_2 = p_1 + \frac{\rho}{2} \left(v_1^2 - v_2^2\right) \approx 250\,000 - 24\,730 = 225\,270 \text{ Pa}$$

   C'est 2,25 bar.

3. **Bilan sur l'axe.** La paroi exerce $R$ sur l'eau, et $F = -R$ :

   $$p_1 S_1 - p_2 S_2 + R = \rho \, Q \, (v_2 - v_1)$$

   $$F = \left(p_1 S_1 + \rho \, Q \, v_1\right) - \left(p_2 S_2 + \rho \, Q \, v_2\right)$$

4. **Effort.** $F \approx 1\,301{,}4 - 556{,}9 = 744{,}5$ N. Il est positif : l'eau pousse la réduction vers l'aval, et les brides reprennent cet effort.

![Exercice 4 : réduction horizontale de Ø 80 mm à Ø 50 mm, 15 L/s ; à l'entrée, 2,5 bar et ≈ 2,98 m/s, terme p₁ S₁ + ρ Q v₁ ≈ 1 301,4 N ; à la sortie, ≈ 2,25 bar et ≈ 7,64 m/s, terme ≈ 556,9 N ; l'eau pousse la réduction vers l'aval avec ≈ 744,5 N](img/qdm-reduction.svg)

**Sur le schéma.**

- **La flèche d'entrée.** La pression et le débit entrant poussent dans le sens de l'écoulement : ≈ 1 301,4 N.
- **La flèche de sortie.** À la sortie, ils retiennent : ≈ 556,9 N.
- **Interprétation.** La différence, ≈ 744,5 N, tire la réduction vers l'aval : sans brides solides, elle se déboîterait.

## Exercice 5 — La roue à augets du banc d'essai

**Difficulté : 4/5**

Le banc d'essai du laboratoire a une petite turbine à augets. Un jet d'eau de Ø 10 mm, à $v = 30$ m/s, frappe les augets, qui défilent à la vitesse $u$ et renvoient l'eau vers l'arrière, à 180°. La roue reçoit tout le débit du jet. On néglige les frottements.

1. Dans le repère d'un auget, à quelle vitesse l'eau arrive-t-elle, et à quelle vitesse repart-elle ?
2. Montrer que la force sur la roue vaut $F = 2 \, \rho \, Q \, (v - u)$.
3. En déduire la puissance $P(u) = F \, u$, puis la calculer pour $u = 10$ m/s.
4. Trouver la vitesse $u$ qui rend $P$ maximale.
5. Comparer cette puissance maximale à la puissance cinétique du jet.

**Solution**

1. **Repère de l'auget.** L'eau arrive à $v - u$. Sans frottement, elle repart à la même vitesse vers l'arrière, donc à $-(v - u)$.

2. **Force.** La roue reçoit la variation de quantité de mouvement :

   $$F = \rho \, Q \left[(v - u) + (v - u)\right] = 2 \, \rho \, Q \, (v - u)$$

3. **Puissance.** $P(u) = 2 \, \rho \, Q \, (v - u) \, u$. Avec $Q \approx 2{,}356 \times 10^{-3}$ m³/s, $P(10) = 2 \times 2{,}356 \times 20 \times 10 \approx 942{,}5$ W.

4. **Maximum.** $P$ est un polynôme du second degré, nul en $u = 0$ et en $u = v$. Le coefficient de $u^2$ est négatif : le maximum est au milieu, en $u = v / 2 = 15$ m/s.

5. **Comparaison.** On remplace $u$ par $v / 2$ :

   $$P_{\max} = 2 \, \rho \, Q \, \frac{v}{2} \times \frac{v}{2} = \frac{\rho \, Q \, v^2}{2} \approx 1\,060{,}3 \text{ W}$$

   C'est toute la puissance cinétique du jet : l'eau repart à vitesse nulle.

![Exercice 5 : puissance reçue par la roue à augets en fonction de la vitesse des augets, P = 2 ρ Q (v − u) u, une parabole nulle à 0 et à 30 m/s ; ≈ 942,5 W à 10 m/s ; maximum de ≈ 1 060,3 W à 15 m/s, égal à la puissance cinétique du jet de Ø 10 mm à 30 m/s](img/qdm-augets.svg)

**Sur le graphe.**

- **La parabole bleue.** La puissance est nulle si la roue est bloquée, et nulle aussi si les augets vont aussi vite que le jet.
- **Le point rouge.** À 15 m/s, elle atteint ≈ 1 060,3 W, son maximum.
- **Interprétation.** Une turbine à augets bien réglée tourne pour que ses augets aillent à la moitié de la vitesse du jet : l'eau tombe alors au pied de la roue sans vitesse.

## Exercice 6 — Choisir et régler la pompe d'arrosage

**Difficulté : 4/5**

On équipe l'arrosage centralisé du cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md) d'une pompe centrifuge entraînée à 2 900 tr/min. Il faut 72,4 L/min pour que les jets sortent à 12 m/s ; à ce débit, le réseau demande 13,52 m.

Les pertes et la vitesse des jets varient comme $Q^2$ : la courbe du réseau est $H = 2{,}5 + k \, Q^2$. Le fournisseur propose deux pompes, avec $Q$ en L/min :

- **Pompe A.** $H = 16 - 0{,}0008 \, Q^2$.
- **Pompe B.** $H = 20 - 0{,}0010 \, Q^2$.

On prend un rendement de 0,55 et des moteurs de 0,25 ou 0,37 kW.

![Le circuit d'arrosage à équiper d'une pompe centrifuge : bac, pompe entraînée par un moteur à 2 900 tr/min, piloté ou non par un variateur de fréquence, conduite de Ø 25 mm, rampe de 8 buses à 2,5 m au-dessus de la surface ; il faut 72,4 L/min pour que les jets sortent à 12 m/s ; réseau H = 2,5 + 0,0021 Q² ; pompe A : H = 16 − 0,0008 Q² ; pompe B : H = 20 − 0,0010 Q², Q en L/min](img/qdm-montage.svg)

1. Calculer le coefficient $k$ du réseau.
2. Trouver le débit avec chaque pompe et la vitesse des jets. Laquelle convient ?
3. Calculer la puissance absorbée avec la pompe B et choisir le moteur.
4. Avec un variateur, à quelle vitesse faut-il faire tourner la pompe B pour obtenir juste 72,4 L/min ?
5. Quelle puissance absorbe-t-elle alors ?

**Solution**

1. **Réseau.** La courbe passe par le point demandé : $k = (13{,}52 - 2{,}5) / 72{,}4^2 \approx 0{,}002102$ m/(L/min)², arrondi à 0,0021 sur les dessins.

2. **Débits.** On applique $Q_F = \sqrt{(H_0 - H_g) / (a + k)}$. La vitesse des jets est proportionnelle au débit.

   - **Pompe A.** $Q_F \approx 68{,}2$ L/min et des jets à 11,3 m/s : insuffisant.
   - **Pompe B.** $Q_F \approx 75{,}1$ L/min sous 14,36 m et des jets à 12,45 m/s : elle convient.

3. **Moteur.** $Q_F \approx 1{,}252 \times 10^{-3}$ m³/s, donc :

   $$P = \frac{\rho \, g \, Q \, H}{\eta} = \frac{9\,810 \times 1{,}252 \times 10^{-3} \times 14{,}36}{0{,}55} \approx 321 \text{ W}$$

   On prend le moteur de 0,37 kW.

4. **Variateur.** La courbe de B devient $H = 20 \, r^2 - 0{,}0010 \, Q^2$. Elle doit passer par le point demandé :

   $$r^2 = \frac{13{,}52 + 0{,}0010 \times 72{,}4^2}{20} \approx 0{,}938$$

   Donc $r \approx 0{,}9685$ et $N = r \times 2\,900 \approx 2\,809$ tr/min.

5. **Économie.** À 72,4 L/min sous 13,52 m, $P \approx 291$ W : 30 W de moins, soit 9 %.

```python run
from math import sqrt

FLOW = 72.4   # débit demandé, en L/min
HEAD = 13.52  # hauteur demandée à ce débit, en m
LIFT = 2.5    # hauteur géométrique, en m
PUMPS = {"A": (16, 0.0008), "B": (20, 0.0010)}

def power(flow, head):
    """Puissance absorbée en W, avec un rendement de 0,55."""
    return 9810 * flow / 60000 * head / 0.55

network = (HEAD - LIFT) / FLOW ** 2
for name, (top, slope) in PUMPS.items():
    flow = sqrt((top - LIFT) / (slope + network))
    head = top - slope * flow ** 2
    line = f"pompe {name} : {flow:.1f} L/min sous {head:.2f} m, "
    line += f"jets à {12 * flow / FLOW:.2f} m/s, "
    line += f"{power(flow, head):.0f} W"
    print(line.replace(".", ","))

top, slope = PUMPS["B"]
ratio = sqrt((HEAD + slope * FLOW ** 2) / top)
print(f"variateur : {ratio * 2900:.0f} tr/min, {power(FLOW, HEAD):.0f} W")
```

![Choix de la pompe d'arrosage : la courbe du réseau, H = 2,5 + 0,0021 Q², coupe la pompe A en ≈ 68,2 L/min sous ≈ 12,28 m, trop peu, les jets ne sortent qu'à ≈ 11,3 m/s ; elle coupe la pompe B en ≈ 75,1 L/min sous ≈ 14,36 m, jets à ≈ 12,45 m/s, ≈ 321 W absorbés ; avec un variateur réglé à ≈ 2 809 tr/min, la pompe B donne juste 72,4 L/min sous 13,52 m, et ≈ 291 W](img/qdm-graphe-ex3.svg)

**Sur le graphe.**

- **Le point A.** La pompe A croise le réseau à gauche de la droite des 72,4 L/min : débit insuffisant.
- **Le point B.** La pompe B la dépasse un peu : les jets sortent à ≈ 12,45 m/s.
- **Interprétation.** La courbe pointillée de B à 2 809 tr/min passe juste par le point demandé : le variateur ajuste la pompe au besoin, sans vanne qui gaspille de la charge.

## Exercice 7 — Le coude réducteur de la station de pompage (exercice pivot : choisir le collier d'ancrage)

**Difficulté : 5/5**

Dans la station de pompage, une conduite d'eau horizontale de Ø 80 mm passe par un coude réducteur. Il la dévie de 60°, dans le plan horizontal, et la réduit à Ø 50 mm. Le débit vaut 15 L/s et la pression relative à l'entrée 2,5 bar. On néglige le poids de l'eau et la perte de charge du coude.

Un collier d'ancrage tient le coude. On dispose de colliers de 1 kN et de 1,6 kN, avec un coefficient de sécurité de 1,25.

![Exercice 7 : coude réducteur horizontal de la station de pompage, qui dévie l'eau de 60° et passe de Ø 80 mm à Ø 50 mm ; 15 L/s ; 2,5 bar relatifs à l'entrée ; collier d'ancrage de 1 kN ou 1,6 kN, coefficient de sécurité 1,25](img/qdm-coude-reducteur.svg)

**Rappel.** [Repères et vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md) : dans un repère orthonormé, on additionne deux vecteurs en additionnant leurs coordonnées. La norme de $\vec F (F_x \,; F_y)$ vaut $\sqrt{F_x^2 + F_y^2}$.

**Rappel.** [Trigonométrie dans le triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) : un vecteur de norme $B$ qui fait l'angle $\theta$ avec l'axe $x$ a pour coordonnées $(B \cos\theta \,; B \sin\theta)$.

1. Calculer les vitesses et la pression relative à la sortie.
2. Calculer $A = p_1 S_1 + \rho \, Q \, v_1$ et $B = p_2 S_2 + \rho \, Q \, v_2$.
3. L'entrée suit $\vec u_1 (1 \,; 0)$ et la sortie $\vec u_2 (\cos 60° \,; \sin 60°)$. Montrer que l'effort de l'eau sur le coude vaut $\vec F = A \, \vec u_1 - B \, \vec u_2$.
4. Calculer les coordonnées, la norme et la direction de $\vec F$.
5. Choisir le collier.

**Solution**

1. **Vitesses et pression.** Les sections, le débit et la pression sont ceux de l'exercice 4 : $v_1 \approx 2{,}98$ m/s, $v_2 \approx 7{,}64$ m/s et $p_2 \approx 225\,270$ Pa.

2. **Termes.** $A \approx 1\,301{,}4$ N et $B \approx 556{,}9$ N.

3. **Bilan vectoriel.** La pression d'entrée pousse selon $\vec u_1$, celle de sortie selon $-\vec u_2$ :

   $$p_1 S_1 \, \vec u_1 - p_2 S_2 \, \vec u_2 + \vec R = \rho \, Q \left(v_2 \, \vec u_2 - v_1 \, \vec u_1\right)$$

   On isole $\vec R$, puis $\vec F = -\vec R$ donne $\vec F = A \, \vec u_1 - B \, \vec u_2$.

4. **Effort.** On projette, puis on calcule la norme :

   $$F_x = A - B \cos 60° \approx 1\,022{,}9 \text{ N} \qquad F_y = -B \sin 60° \approx -482{,}3 \text{ N}$$

   $F = \sqrt{F_x^2 + F_y^2} \approx 1\,130{,}9$ N, à $\arctan(482{,}3 / 1\,022{,}9) \approx 25{,}2°$ sous l'axe d'entrée sur le dessin, vu de dessus.

5. **Collier.** Avec la sécurité, il faut $1{,}25 \times 1\,130{,}9 \approx 1\,413{,}7$ N. Le collier de 1 kN ne suffit pas.

**Décision : collier de 1,6 kN.** On l'oriente à 25,2° de l'axe d'entrée, du côté opposé à la sortie, vers l'extérieur du coude.

![Exercice 7 : effort de l'eau sur le coude réducteur, construit comme A u₁ − B u₂ ; A ≈ 1 301,4 N sur l'axe d'entrée, B ≈ 556,9 N sur la direction de sortie à 60° ; résultante F ≈ 1 130,9 N, de coordonnées ≈ 1 022,9 N et ≈ −482,3 N, à ≈ 25,2° sous l'axe d'entrée ; ≈ 1 413,7 N avec la sécurité de 1,25](img/qdm-coude-graphe.svg)

**Sur le schéma.**

- **La flèche bleue.** C'est $A \, \vec u_1$ : ≈ 1 301,4 N le long de l'axe d'entrée.
- **La flèche orange.** C'est $-B \, \vec u_2$ : ≈ 556,9 N, à l'opposé de la direction de sortie.
- **La flèche rouge.** Leur somme, ≈ 1 130,9 N, à ≈ 25,2° sous l'axe : c'est l'effort que le collier doit reprendre.
- **Interprétation.** Le coude est poussé vers l'extérieur du virage ; on oriente le collier dans cette direction, et non dans l'axe de la conduite.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un jet d'eau de 2 kg/s arrive à 15 m/s sur une plaque plane perpendiculaire. Calculez la force sur la plaque.
2. Dans un coude à 90°, la pression donne 200 N et le débit 10 N sur chaque axe. Calculez l'effort total.
3. Karim affirme : « Une pompe centrifuge donne toujours le débit écrit sur sa plaque. » Vrai ou faux ? Justifiez par une phrase.
4. Une pompe absorbe 800 W à 3 000 tr/min. Quelle puissance absorbe-t-elle, au point semblable, à 1 500 tr/min ?
5. Cette question vient du cours sur les pertes de charge. De l'eau circule à 2 m/s dans un tube de Ø 30 mm. Calculez le nombre de Reynolds et donnez le régime.

**Solution**

1. **30 N.** On multiplie le débit massique par la vitesse. À revoir : [La force d'un jet sur un obstacle fixe](#la-force-d-un-jet-sur-un-obstacle-fixe).
2. **297 N.** Chaque axe reçoit 210 N, et on multiplie par la racine carrée de 2. À revoir : [L'effort sur un coude à 90°](#l-effort-sur-un-coude-a-90).
3. **Faux.** Le débit est fixé par le croisement des courbes de la pompe et du réseau. À revoir : [Le point de fonctionnement d'une pompe](#le-point-de-fonctionnement-d-une-pompe).
4. **100 W.** La vitesse est divisée par 2, donc la puissance par 8. À revoir : [Les lois de similitude](#les-lois-de-similitude).
5. **60 000, régime turbulent.** On multiplie 2 par 0,03, puis on divise par un millionième. À revoir : [fluides réels et pertes de charge](pertes-de-charge-fluides-reels.md).

## L'essentiel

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
- Image mentale : une lance d'incendie. L'eau part vers l'avant, la lance pousse le pompier vers l'arrière.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Force d'un jet arrêté par une paroi | $F = q_m v = \rho Q v$ | Exercice 1 |
| Effort d'un jet sur une pièce | $F = \rho Q v$, ou $2 \rho Q v$ s'il est renvoyé | Exercice 2 |
| Recul d'une lance ou d'un pistolet | $F = \rho Q v = 2 p S$ | Exercice 3 |
| Effort sur un coude | $p S + \rho Q v$ sur chaque axe | Exemple travaillé |
| Effort sur une réduction | $(p_1 S_1 + \rho Q v_1) - (p_2 S_2 + \rho Q v_2)$ | Exercice 4 |
| Puissance d'une roue à augets | $P = 2 \rho Q (v - u) u$, maximale à $u = v / 2$ | Exercice 5 |
| Débit réel d'une pompe | intersection pompe et réseau | Exercice 6 |
| Régler une pompe | similitude, $r^2 = (H_c + a Q_c^2) / H_0$ | Exercice 6 |
| Effort sur un coude réducteur | $\vec F = A \, \vec u_1 - B \, \vec u_2$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf) : preuves « Le théorème de la quantité de mouvement », « La force d'un jet » et « L'effort sur un coude à 90° ».
- [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf) : preuve « Le débit au point de fonctionnement ».
- [Christophe Ancey, *Mécanique des fluides*, chapitre 2 « Similitude », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre2.pdf) : méthode de la preuve « Les lois de similitude d'une pompe ».

## Vidéos et liens

- [Vidéos : théorème de la quantité de mouvement en mécanique des fluides (YouTube)](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+quantit%C3%A9+de+mouvement+m%C3%A9canique+des+fluides+jet+coude)
- [Vidéos : point de fonctionnement d'une pompe centrifuge (YouTube)](https://www.youtube.com/results?search_query=point+de+fonctionnement+pompe+centrifuge+courbe+r%C3%A9seau)
- [Vidéos : lois de similitude des pompes et variateur de vitesse (YouTube)](https://www.youtube.com/results?search_query=lois+de+similitude+pompe+centrifuge+variateur)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
