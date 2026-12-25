---
id: Timmy-RDM-FLX-CFLE-001
titre: "Cisaillement en flexion : la formule de Jourawski"
niveau: avance
classe: BAC+2
tags: [but-gmp, R3.02, flexion, effort tranchant, contrainte tangentielle, Jourawski, moment statique, profilé]
metiers: [Conception mécanique et calcul]
ordre: 5
resume: Quand une poutre plie, ses couches veulent glisser les unes sur les autres. Ce cours calcule la contrainte tangentielle qui les retient. Elle est nulle en haut et en bas, et la plus forte près du milieu. Il montre aussi quand on peut la négliger, et comment choisir les soudures ou les boulons d'une poutre assemblée.
---

> **Fil rouge 2 (flexion)** · **Vient de** : [cisaillement](../fil-1-bases/cisaillement.md) (τ moyenne), [contraintes normales en flexion](contraintes-flexion.md), [moments quadratiques](moments-quadratiques.md) · **Sert à** : cercle de Mohr et critères (fil 3), assemblages soudés

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.02 « Dimensionnement des Structures », point « Dimensionner au cisaillement de flexion en approfondissement »

**À la fin de ce cours, vous saurez :**

- calculer la contrainte tangentielle en un point d'une section (exercices 1, 2 et 5) ;
- dire où elle est la plus forte et où elle est nulle (exercices 1, 4 et 5) ;
- décider si l'on peut la négliger devant la contrainte normale (exercice 3) ;
- choisir des soudures ou des boulons pour une poutre assemblée (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'effort tranchant fait glisser les fibres

Dans le cours sur les [contraintes normales en flexion](contraintes-flexion.md), le bras de la potence porte un moment fléchissant : les fibres du haut s'allongent, celles du bas se raccourcissent. Mais la coupure porte aussi un **effort tranchant** $T_y$ : c'est la **flexion simple**.

Prenez un paquet de planches posées les unes sur les autres et chargez-le au milieu : les planches **glissent** les unes sur les autres. Collez-les : le paquet devient une poutre, et c'est la colle qui empêche le glissement. Dans une poutre pleine, la matière joue le rôle de la colle : elle travaille en **contrainte tangentielle** $\tau$.

::: facile
Une poutre fléchie porte souvent un effort tranchant.
Des planches empilées glissent l'une sur l'autre.
Collées, elles restent en place.
La colle travaille en cisaillement : c'est $\tau$.
:::

## Une contrainte qui n'est pas uniforme

Au fil 1, dans le cours sur le [cisaillement](../fil-1-bases/cisaillement.md), on a supposé $\tau$ uniforme : $\tau_{\text{moy}} = T / S$. C'était une hypothèse simplificatrice. En flexion, $\tau$ est **nulle en haut et en bas** de la section, et **maximale près du centre de gravité** $G$.

La formule qui donne cette répartition porte le nom de l'ingénieur russe **Jourawski**, qui l'a établie au milieu du 19ᵉ siècle. Elle fait intervenir le **moment statique** $\mu(y)$ de la partie de section située au-dessus de la cote $y$.

```mermaid
flowchart TB
    A["Effort tranchant T<br/>dans la coupure"] --> B["σ change<br/>d'une section à l'autre"]
    B --> C["Glissement des couches<br/>horizontales : τyx"]
    C --> D["Réciprocité :<br/>τxy = τyx"]
    D --> E["Jourawski :<br/>τ = T μ / (b I)"]
    E --> F["Âme d'un profil,<br/>cordons de soudure"]
```

> **À retenir** : en flexion simple, la contrainte tangentielle vaut $\tau(y) = T\,\mu(y) / (b(y)\,I_{Gz})$ ; elle est nulle aux fibres extrêmes, maximale vers $G$, et souvent petite devant $\sigma$ dans une poutre longue.

::: facile
$\tau$ change d'un point à l'autre.
En haut et en bas : $\tau = 0$.
Au milieu : $\tau$ est la plus forte.
Dans un rectangle : 1,5 fois la moyenne.
:::

## La réciprocité des contraintes tangentielles

Isolez un tout petit pavé de matière, de côtés $dx$, $dy$ et $dz$. Sur ses faces verticales agit $\tau_{xy}$ (face de normale $\vec{x}$, composante sur $\vec{y}$). Sur ses faces horizontales agit $\tau_{yx}$ (face de normale $\vec{y}$, composante sur $\vec{x}$).

Les deux forces verticales forment un couple, les deux forces horizontales un autre couple. Le pavé est en équilibre : les deux couples s'annulent. On en déduit la **réciprocité des contraintes tangentielles** : $\tau_{xy} = \tau_{yx}$.

![Réciprocité des contraintes tangentielles : à gauche, un petit élément dx × dy porte τxy sur ses faces verticales et τyx sur ses faces horizontales ; l'équilibre des moments donne τxy = τyx ; à droite, un élément collé à la surface libre du haut de la poutre : aucune force sur la face du haut, donc τyx = 0 et τxy = 0 ; flèches dans le sens positif](img/jou-reciprocite.svg)

Conséquence immédiate : sur le dessus de la poutre, rien ne frotte, donc $\tau_{yx} = 0$. Par réciprocité, $\tau_{xy} = 0$ aussi dans la section, à la fibre du haut. Même chose en bas. Voilà pourquoi $\tau$ est **nulle en haut et en bas** de la section.

::: facile
Un petit carré de matière reste en équilibre.
Donc $\tau$ verticale = $\tau$ horizontale.
Sur le dessus de la poutre, rien ne frotte.
Donc $\tau = 0$ en haut de la section.
Pareil en bas.
:::

# Les formules

## La réciprocité

Pour un petit élément de matière en équilibre :

$$\tau_{xy} = \tau_{yx}$$

::: demonstration La réciprocité

**Données.** Un pavé $dx \times dy \times dz$ en équilibre. $\tau_{xy}$ agit sur les faces verticales, d'aire $dy\,dz$ ; $\tau_{yx}$ agit sur les faces horizontales, d'aire $dx\,dz$.

**On cherche.** Le lien entre $\tau_{xy}$ et $\tau_{yx}$.

**Raisonnement.** Démonstration directe : on écrit que la somme des moments autour du centre du pavé est nulle.

:::: calcul Équilibre des moments du pavé
- [3] Chaque couple vaut une force multipliée par la distance entre les deux faces. L'un tourne dans un sens, l'autre dans l'autre :

  $$(\tau_{xy}\,dy\,dz)\,dx - (\tau_{yx}\,dx\,dz)\,dy = 0$$

- [4] On divise par $dx\,dy\,dz$, non nul.
- [1] Résultat :

  $$\tau_{xy} = \tau_{yx}$$

::::

**Conclusion.** Les deux contraintes tangentielles, en MPa, sont égales en tout point.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Le tenseur des contraintes est un tenseur symétrique », p. 18](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour le résultat ; il est retrouvé ici sur un petit pavé.

:::

**Ce que cela représente.**

- **Données.** Un pavé $dx \times dy \times dz$ ; $\tau_{xy}$ sur les faces verticales, d'aire $dy\,dz$ ; $\tau_{yx}$ sur les faces horizontales, d'aire $dx\,dz$.
- **Méthode.** Moments autour de l'axe $\vec{z}$ passant par le centre du pavé :

  $$(\tau_{xy}\,dy\,dz)\,dx - (\tau_{yx}\,dx\,dz)\,dy = 0$$

- **Résultat.** On divise par $dx\,dy\,dz$, non nul : $\tau_{xy} = \tau_{yx}$.
- **Interprétation.** Le glissement des couches horizontales et la contrainte tangentielle dans la section sont la même grandeur.

## La formule de Jourawski

Dans une poutre en flexion simple, à la cote $y$ de la section :

$$\tau(y) = \frac{T_y\,\mu(y)}{b(y)\,I_{Gz}}$$

**Ce que cela représente.**

- **Données.** $T_y$ : effort tranchant (N). $I_{Gz}$ : moment quadratique (mm⁴). $b(y)$ : largeur de la section à la cote $y$ (mm). $\mu(y)$ : moment statique de la partie au-dessus de $y$ (mm³).
- **Méthode.** Rectangle $40 \times 120$ mm sous $T = 20$ kN, en $G$ : $\mu(0) = 72\,000$ mm³ et $I_{Gz} = 5\,760\,000$ mm⁴ :

  $$\tau(0) = \frac{T\,\mu(0)}{b\,I_{Gz}} = \frac{20\,000 \times 72\,000}{40 \times 5\,760\,000}$$

- **Résultat.** $\tau(0) = 6{,}25$ MPa, contre $T / S = 20\,000 / 4\,800 \approx 4{,}17$ MPa en moyenne.
- **Interprétation.** $\tau$ a le signe de $T_y$ ; on travaille en général avec $T = |T_y|$ et on lit $\tau$ en valeur absolue.

![Démonstration de la formule de Jourawski : tranche de poutre entre x et x + dx, vue de côté ; on isole la partie A* située au-dessus de la cote y ; les contraintes normales σ(x) et σ(x + dx) agissent sur ses faces verticales, la contrainte tangentielle τyx sur sa face du bas, de largeur b(y) ; flèches dans le sens positif](img/jou-decoupe.svg)

::: demonstration La formule de Jourawski

**Données.** Une poutre de section constante en flexion simple. On connaît la contrainte normale $\sigma = -M_{fz}(x)\,y / I_{Gz}$ et la relation $dM_{fz}/dx = -T_y$. On prend une tranche entre $x$ et $x + dx$, dont on isole la partie $A^*$ au-dessus de la cote $y$.

**On cherche.** La contrainte tangentielle $\tau(y)$ sur la coupe horizontale à la cote $y$.

**Raisonnement.** Démonstration directe : on écrit l'équilibre de $A^*$ en projection sur $\vec{x}$, on dérive $\sigma$ par rapport à $x$, puis on applique la réciprocité.

:::: calcul Équilibre du morceau de poutre A*
- [3] Sur la face d'abscisse $x + dx$ (normale $+\vec{x}$), la matière de droite exerce $\sigma(x + dx)\,dS$ sur chaque petite surface ; sur la face $x$ (normale $-\vec{x}$), elle exerce $-\sigma(x)\,dS$.
- [3] Sur la face du bas (normale $-\vec{y}$, largeur $b(y)$, longueur $dx$), la matière du dessous exerce la force $-\tau_{yx}\,b(y)\,dx$ selon $\vec{x}$.
- [4] Aucune charge n'agit selon $\vec{x}$ sur le dessus de la poutre : le principe fondamental de la statique, en projection sur $\vec{x}$, donne :

  $$\int_{A^*} \sigma(x + dx)\,dS - \int_{A^*} \sigma(x)\,dS - \tau_{yx}\,b(y)\,dx = 0$$

- [4] Par linéarité de l'intégrale, on regroupe les deux intégrales. Pour $dx$ petit, l'approximation affine (celle du nombre dérivé) donne $\sigma(x + dx) - \sigma(x) \approx \dfrac{\partial \sigma}{\partial x}\,dx$ :

  $$\tau_{yx}\,b(y)\,dx = dx \int_{A^*} \frac{\partial \sigma}{\partial x}\,dS$$

- [3] On dérive $\sigma = -M_{fz}(x)\,y' / I_{Gz}$ par rapport à $x$ en gardant fixe la cote $y'$ du point courant : c'est la **dérivée partielle** $\partial \sigma / \partial x$. Ni $y'$ ni $I_{Gz}$ ne dépendent de $x$ :

  $$\frac{\partial \sigma}{\partial x} = -\frac{y'}{I_{Gz}} \times \frac{dM_{fz}}{dx}$$

- [4] On remplace $\dfrac{dM_{fz}}{dx}$ par $-T_y$ ; les deux signes moins se compensent :

  $$\frac{\partial \sigma}{\partial x} = \frac{T_y\,y'}{I_{Gz}}$$

- [4] On simplifie par $dx$, non nul, et on sort $T_y / I_{Gz}$, constant sur la section, de l'intégrale :

  $$\tau_{yx}\,b(y) = \frac{T_y}{I_{Gz}} \int_{A^*} y'\,dS$$

- [3] On nomme **moment statique** de $A^*$ par rapport à l'axe $(G, \vec{z})$ l'intégrale $\mu(y) = \int_{A^*} y'\,dS$.
- [4] On divise par $b(y)$, non nul, puis on applique la réciprocité $\tau_{xy} = \tau_{yx}$.
- [1] Résultat :

  $$\tau(y) = \frac{T_y\,\mu(y)}{b(y)\,I_{Gz}}$$

::::

**Conclusion.** $\tau(y) = T_y\,\mu(y) / (b(y)\,I_{Gz})$, en MPa avec $T_y$ en N, $\mu$ en mm³, $b$ en mm et $I_{Gz}$ en mm⁴. On a supposé $\tau$ uniforme sur la largeur $b(y)$ et parallèle à $\vec{y}$ : c'est l'hypothèse de Jourawski.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-efforts tranchant », p. 34](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) et [Frédéric Golay, *Résistance des matériaux*, p. 42](https://freddy.univ-tln.fr/en/Doc/RDM.pdf).

:::

## Le moment statique

Le moment statique de la partie $A^*$ au-dessus de la cote $y$ se calcule avec son aire et la cote de son centre de gravité $y_{G^*}$ :

$$\mu(y) = \int_{A^*} y'\,dS = A^* \times y_{G^*}$$

::: demonstration Aire fois cote du centre

**Données.** Une partie de section, notée $A^*$ comme son aire ; $y'$ est la cote d'un de ses points, mesurée depuis $G$ ; $y_{G^*}$ est la cote de son centre de gravité.

**On cherche.** L'intégrale $\mu$ sans calcul d'intégrale.

**Raisonnement.** Démonstration directe : on utilise la définition du centre de gravité.

:::: calcul Définition du centre de gravité
- [3] La cote du centre de gravité est la moyenne des cotes, pondérée par les aires :

  $$y_{G^*} = \frac{1}{A^*}\int_{A^*} y'\,dS$$

- [4] On multiplie les deux membres par l'aire $A^*$.
- [1] Résultat :

  $$\int_{A^*} y'\,dS = A^* \times y_{G^*}$$

::::

**Conclusion.** Des mm² multipliés par des mm donnent un moment statique en mm³.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-efforts tranchant », p. 34](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour le moment statique ; la seconde écriture est démontrée pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Rectangle $b \times h$ ; au-dessus de $y$, un rectangle de hauteur $h/2 - y$, centré à mi-chemin entre $y$ et $h/2$.
- **Méthode.** Aire fois cote du centre :

  $$\mu(y) = b\left(\frac{h}{2} - y\right) \times \frac{1}{2}\left(\frac{h}{2} + y\right) = \frac{b}{2}\left(\frac{h^2}{4} - y^2\right)$$

- **Résultat.** Pour $40 \times 120$ mm, en $G$ : $\mu(0) = b\,h^2 / 8 = 40 \times 120^2 / 8 = 72\,000$ mm³.
- **Interprétation.** $\mu$ est nul en haut ($A^*$ vide) et maximal en $G$ : $\tau$ suit la même allure. Pour une section composée, on additionne les $A_i \times y_{G_i}$ des rectangles.

## La section rectangulaire

Pour une section rectangulaire $b \times h$, d'aire $S = b\,h$ :

$$\tau(y) = \frac{3\,T}{2\,S}\left(1 - \frac{4\,y^2}{h^2}\right) \qquad \tau_{\max} = \frac{3\,T}{2\,S}$$

**Ce que cela représente.**

- **Données.** $T = 20$ kN, $b = 40$ mm, $h = 120$ mm, donc $S = 4\,800$ mm².
- **Méthode.** Au centre, $y = 0$ :

  $$\tau_{\max} = \frac{3 \times 20\,000}{2 \times 4\,800} = 6{,}25 \text{ MPa}$$

- **Résultat.** $\tau_{\max} = 6{,}25$ MPa $= 1{,}5 \times 4{,}17$ MPa.
- **Interprétation.** La répartition est une **parabole** : la contrainte maximale vaut **1,5 fois la moyenne** $T / S$ du fil 1.

::: demonstration La parabole du rectangle

**Données.** Rectangle $b \times h$ ; $I_{Gz} = b\,h^3 / 12$ ; $\mu(y) = b\,(h^2/4 - y^2)/2$ ; $b(y) = b$ constant.

**On cherche.** La fonction $\tau(y)$ et son maximum.

**Raisonnement.** Démonstration directe : on remplace $\mu(y)$, $b$ et $I_{Gz}$ dans la formule de Jourawski, puis on étudie la fonction obtenue.

:::: calcul Répartition parabolique dans un rectangle
- [3] On remplace dans la formule de Jourawski, avec $T = |T_y|$ :

  $$\tau(y) = \frac{T}{b \times \dfrac{b\,h^3}{12}} \times \frac{b}{2}\left(\frac{h^2}{4} - y^2\right)$$

- [4] On simplifie par $b$, puis on divise 12 par 2, ce qui donne 6 :

  $$\tau(y) = \frac{6\,T}{b\,h^3}\left(\frac{h^2}{4} - y^2\right)$$

- [4] On met $\dfrac{h^2}{4}$ en facteur dans la parenthèse :

  $$\tau(y) = \frac{6\,T}{b\,h^3} \times \frac{h^2}{4}\left(1 - \frac{4\,y^2}{h^2}\right)$$

- [4] $\dfrac{6\,h^2}{4\,h^3} = \dfrac{3}{2\,h}$ et $b\,h = S$ :

  $$\tau(y) = \frac{3\,T}{2\,S}\left(1 - \frac{4\,y^2}{h^2}\right)$$

- [3] Or $y^2 \geq 0$, donc $1 - 4\,y^2 / h^2 \leq 1$, avec égalité seulement pour $y = 0$ ; comme $3\,T / (2\,S) > 0$, $\tau(y)$ est maximale quand $y = 0$. Pour $y = \pm h/2$, $4\,y^2 / h^2 = 1$, donc $\tau = 0$.
- [1] Résultat :

  $$\tau_{\max} = \tau(0) = \frac{3\,T}{2\,S}$$

::::

**Conclusion.** Dans un rectangle, $\tau(y)$ est une parabole, nulle en $y = \pm h/2$, de maximum $\tau_{\max} = 3\,T / (2\,S)$ en MPa.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Contraintes et déplacements dus à l'effort tranchant », p. 34-35](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

![Répartition exacte de la contrainte tangentielle dans une section rectangulaire b × h : parabole nulle en haut et en bas (y = ± h/2), maximale au centre où τmax = 1,5 T/S, soit 1,5 fois la contrainte moyenne T/S du fil 1](img/jou-rectangle.svg)

## Le profil en I : l'âme porte l'effort tranchant

Dans une poutrelle en I (IPE) ou en H (HEA), la largeur $b(y)$ chute de $b$ (semelle) à $t_w$ (âme). Dans l'âme, $b(y) = t_w$ est petit : $\tau$ y est grande. Dans les semelles, $b(y) = b$ est grand : $\tau$ verticale y est presque nulle. L'âme reprend presque tout l'effort tranchant, d'où l'approximation :

$$\tau_{\text{âme}} \approx \frac{T}{h_w\,t_w}$$

::: demonstration La contrainte moyenne dans l'âme

**Données.** Une âme de hauteur $h_w$ et d'épaisseur $t_w$ ; les semelles sont larges et minces.

**On cherche.** Une valeur approchée de $\tau$ dans l'âme.

**Raisonnement.** Démonstration directe : la somme des $\tau\,dS$ sur la section vaut $T$ ; on néglige la part des semelles, puis la variation de $\tau$ dans l'âme.

:::: calcul Moyenne sur l'âme
- [3] Sur toute la section, les contraintes tangentielles ont pour somme l'effort tranchant :

  $$\int_{S} \tau\,dS = T$$

- [4] Dans les semelles, $b(y)$ est grand, donc $\tau$ est petite. On garde l'âme seule.
- [3] Si $\tau$ varie peu dans l'âme, l'intégrale vaut $\tau_{\text{âme}}$ fois l'aire de l'âme :

  $$\tau_{\text{âme}} \times h_w\,t_w \approx T$$

- [1] Résultat, en divisant par $h_w\,t_w$ :

  $$\tau_{\text{âme}} \approx \frac{T}{h_w\,t_w}$$

::::

**Conclusion.** C'est une approximation, en MPa. Dans l'IPE 180, l'âme porte plus de 90 % de $T$.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-efforts tranchant », p. 33](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la somme des contraintes ; l'approximation est détaillée pour ce cours.

:::

**Ce que cela représente.**

- **Données.** IPE 180 : hauteur d'âme entre semelles $h_w = h - 2\,t_f = 180 - 2 \times 8 = 164$ mm, épaisseur $t_w = 5{,}3$ mm ; $T = 4\,905$ N.
- **Méthode.** On divise par l'aire de l'âme seule :

  $$\tau_{\text{âme}} \approx \frac{T}{h_w\,t_w} = \frac{4\,905}{164 \times 5{,}3} \approx 5{,}64 \text{ MPa}$$

- **Résultat.** Jourawski donne $\tau_{\max} \approx 5{,}65$ MPa en $G$ (exemple travaillé) : l'écart est inférieur à 0,2 %.
- **Interprétation.** Pour un profil en I, on retient « l'âme porte $T$ » ; les semelles portent la plus grande part du moment fléchissant.

## Le flux de cisaillement

Dans une poutre **reconstituée soudée** (semelles et âme découpées dans des tôles), la semelle tend à glisser sur l'âme. Par millimètre de longueur, l'effort de glissement à la jonction est le **flux de cisaillement** $q$ (en N/mm) :

$$q = \tau \times b = \frac{T\,\mu}{I_{Gz}}$$

::: demonstration Le flux à une jonction

**Données.** Une coupe horizontale de largeur $b$, à la jonction ; $\mu$ est le moment statique de la partie au-dessus ; $T = |T_y|$.

**On cherche.** L'effort de glissement par unité de longueur de poutre.

**Raisonnement.** Démonstration directe : on multiplie la contrainte par la surface de coupe, puis on divise par sa longueur.

:::: calcul Effort par millimètre
- [3] Sur une longueur $dx$, la surface de coupe est $b\,dx$. L'effort de glissement vaut $\tau\,b\,dx$, donc par unité de longueur :

  $$q = \tau\,b$$

- [3] On remplace $\tau$ par la formule de Jourawski :

  $$q = \frac{T\,\mu}{b\,I_{Gz}} \times b$$

- [4] La largeur $b$ se simplifie.
- [1] Résultat :

  $$q = \frac{T\,\mu}{I_{Gz}}$$

::::

**Conclusion.** Des N multipliés par des mm³, divisés par des mm⁴, donnent des N/mm.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-efforts tranchant », p. 34](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour l'équilibre de la tranche ; le flux en est déduit pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Semelles $100 \times 10$ mm, âme $200 \times 6$ mm ; $I_{Gz} = 26\,066\,667$ mm⁴ ; semelle du haut, d'aire $A = 100 \times 10 = 1\,000$ mm² et de centre à $y_G = 100 + 5 = 105$ mm : $\mu = A\,y_G = 105\,000$ mm³ ; $T = 20$ kN.
- **Méthode.** On applique la formule à la jonction :

  $$q = \frac{T\,\mu}{I_{Gz}} = \frac{20\,000 \times 105\,000}{26\,066\,667} \approx 80{,}6 \text{ N/mm}$$

- **Résultat.** $q \approx 80{,}6$ N/mm, soit 80,6 kN par mètre de poutre ; chacun des 2 cordons de la jonction en reprend la moitié.
- **Interprétation.** $q$ ne dépend pas de la largeur coupée : c'est l'outil pour dimensionner les cordons de soudure, les clous ou les boulons d'une poutre composée.

![Flux de cisaillement dans une poutre soudée : à gauche, la section en I avec la semelle du haut (partie au-dessus de la jonction) et les 4 cordons de soudure ; à droite, vue de côté : la semelle tend à glisser sur l'âme, les deux cordons d'une jonction reprennent le flux q = T μ / I en N/mm](img/jou-flux.svg)

## Quand peut-on négliger τ devant σ ?

Pour une console rectangulaire de longueur $L$ chargée à son bout, $\sigma_{\max} = 6\,F\,L / (b\,h^2)$ et $\tau_{\max} = 3\,F / (2\,b\,h)$. Leur rapport ne dépend que de l'**élancement** $L / h$ :

$$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{h}{4\,L}$$

::: demonstration Le rapport des deux contraintes

**Données.** Une console de section $b \times h$ et de longueur $L$, avec une force $F$ au bout. À l'encastrement, $|M_{fz}| = F\,L$ et $T = F$ ; $W_{el} = b\,h^2/6$.

**On cherche.** $\tau_{\max}/\sigma_{\max}$.

**Raisonnement.** Démonstration directe : on écrit chaque contrainte maximale, puis leur quotient.

:::: calcul Quotient des contraintes maximales
- [3] Contraintes maximales, dans la section d'encastrement :

  $$\sigma_{\max} = \frac{6\,F\,L}{b\,h^2} \qquad \tau_{\max} = \frac{3\,F}{2\,b\,h}$$

- [3] Diviser par $\sigma_{\max}$, c'est multiplier par son inverse :

  $$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{3\,F}{2\,b\,h} \times \frac{b\,h^2}{6\,F\,L}$$

- [4] On simplifie par $F$, par $b$, puis par $3\,h$.
- [1] Résultat :

  $$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{h}{4\,L}$$

::::

**Conclusion.** Le rapport n'a pas d'unité. Ces deux maxima ne sont pas au même point : on compare leur taille, on ne les additionne pas.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Ordre de grandeur des contraintes », p. 35](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

**Ce que cela représente.**

- **Données.** Une poutre longue, $L / h = 10$, et une console courte, $L / h = 3$.
- **Méthode.** On applique le rapport aux deux élancements :

  $$\frac{h}{4\,L} = \frac{1}{4 \times 10} = 0{,}025 \qquad \frac{h}{4\,L} = \frac{1}{4 \times 3} \approx 0{,}083$$

- **Résultat.** $\tau_{\max} = 0{,}025\,\sigma_{\max}$ pour la poutre longue (2,5 %), $\tau_{\max} \approx 0{,}083\,\sigma_{\max}$ pour la console courte (8,3 %).
- **Interprétation.** Poutre longue : on néglige $\tau$. Poutre courte, âme mince, soudure ou assemblage : on la calcule.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $T_y$, $T$ | effort tranchant, sa valeur absolue (N) | 4 905 N dans le bras de la potence |
| $\tau(y)$ | contrainte tangentielle à la cote $y$ (MPa) | 5,65 MPa en $G$ dans l'IPE 180 |
| $\mu(y)$ | moment statique de la partie au-dessus de $y$ (mm³) | 80 427 mm³ en $G$ pour l'IPE 180 |
| $b(y)$ | largeur de la section à la cote $y$ (mm) | $t_w = 5{,}3$ mm dans l'âme d'un IPE 180 |
| $I_{Gz}$ | moment quadratique de la section (mm⁴) | 1 317 cm⁴ pour l'IPE 180 |
| $h_w$, $t_w$ | hauteur et épaisseur de l'âme (mm) | 164 mm et 5,3 mm |
| $q$ | flux de cisaillement (N/mm) | 80,6 N/mm à une jonction âme-semelle |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Fil 1 : τ moyenne<br/>T / S"] --> D["Jourawski :<br/>τ = T μ / (b I)"]
    B["σ en flexion :<br/>σ = −M y / I"] --> D
    C["Moments quadratiques :<br/>I, profilés"] --> D
    D --> E["Fil 3 : cercle de Mohr,<br/>critères (σ et τ)"]
    D --> F["Assemblages soudés :<br/>flux q"]
```

Ce cours corrige l'hypothèse du [cisaillement](../fil-1-bases/cisaillement.md) du fil 1 : $\tau$ n'est pas uniforme. La démonstration s'appuie sur la contrainte normale des [contraintes en flexion](contraintes-flexion.md) et sur la relation $dM_{fz}/dx = -T_y$ du [torseur de cohésion](../fil-1-bases/torseur-cohesion.md).

Les [moments quadratiques](moments-quadratiques.md) donnent $I_{Gz}$, et la même découpe en rectangles donne $\mu$. Au fil 3, le cercle de Mohr et les critères de résistance combineront $\sigma$ et $\tau$ au même point, par exemple à la jonction âme-semelle. Le flux $q$ sert à dimensionner les cordons des assemblages soudés.

# Exemple travaillé

**Le bras de la potence est un IPE 180 de longueur $L = 2$ m, encastré au poteau, avec $F = 4\,905$ N au bout. Calculer la contrainte tangentielle maximale dans l'âme, par Jourawski puis par l'approximation $T / (h_w\,t_w)$, et la comparer à la contrainte normale maximale.**

**Étape 1, l'effort tranchant.** Le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) du bras donne $T_y = -F = -4\,905$ N sur toute la longueur. On travaille avec sa valeur absolue :

$$T = |T_y| = 4\,905 \text{ N}$$

**Étape 2, les données du profilé.** Catalogue de profilés (ArcelorMittal, British Steel, voir les ressources) : $h = 180$ mm, $b = 91$ mm, $t_w = 5{,}3$ mm, $t_f = 8$ mm, $I_{Gz} = 1\,317$ cm⁴ $= 13\,170\,000$ mm⁴. On en déduit la hauteur d'âme :

$$h_w = h - 2\,t_f = 180 - 2 \times 8 = 164 \text{ mm}$$

**Étape 3, le moment statique en $G$.** Au-dessus de $G$ : la semelle, puis la demi-âme. On néglige les congés de raccordement (rayon 9 mm) dans $\mu$.

:::: calcul Moment statique de la demi-section de l'IPE 180
- [3] Semelle : aire $b\,t_f$, centre à la cote $h/2 - t_f/2$ :

  $$\mu_{\text{sem}} = b\,t_f\left(\frac{h}{2} - \frac{t_f}{2}\right)$$

- [4] Application numérique, $h/2 - t_f/2 = 90 - 4 = 86$ mm :

  $$\mu_{\text{sem}} = 91 \times 8 \times 86 = 62\,608 \text{ mm}^3$$

- [3] Demi-âme : aire $t_w\,h_w/2$, centre à la cote $h_w/4$ :

  $$\mu_{\text{âme}} = t_w \times \frac{h_w}{2} \times \frac{h_w}{4} = \frac{t_w}{2}\left(\frac{h_w}{2}\right)^2$$

- [4] Application numérique :

  $$\mu_{\text{âme}} = \frac{5{,}3}{2} \times 82^2 \approx 17\,819 \text{ mm}^3$$

- [1] Résultat :

  $$\mu(0) = 62\,608 + 17\,819 \approx 80\,427 \text{ mm}^3$$

::::

**Étape 4, Jourawski en $G$.** Dans l'âme, $b(0) = t_w$ :

$$\tau_{\max} = \frac{T\,\mu(0)}{t_w\,I_{Gz}} = \frac{4\,905 \times 80\,427}{5{,}3 \times 13\,170\,000} \approx 5{,}65 \text{ MPa}$$

À la jonction âme-semelle, côté âme, $\mu = \mu_{\text{sem}}$ : $\tau = T\,\mu_{\text{sem}} / (t_w\,I_{Gz}) = 4\,905 \times 62\,608 / (5{,}3 \times 13\,170\,000) \approx 4{,}40$ MPa.

**Étape 5, l'approximation de l'âme.** On divise $T$ par l'aire de l'âme :

$$\tau_{\text{âme}} \approx \frac{T}{h_w\,t_w} = \frac{4\,905}{164 \times 5{,}3} \approx 5{,}64 \text{ MPa}$$

**Étape 6, la comparaison avec σ.** À l'encastrement, $|M_{fz}| = F\,L = 4\,905 \times 2\,000 = 9\,810\,000$ N·mm. Le cours sur les [contraintes en flexion](contraintes-flexion.md) a pris $W_{el} = 146{,}3$ cm³ $= 146\,300$ mm³ :

$$\sigma_{\max} = \frac{|M_{fz}|}{W_{el}} = \frac{9\,810\,000}{146\,300} \approx 67{,}1 \text{ MPa}$$

On compare les deux contraintes maximales :

$$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{5{,}65}{67{,}1} \approx 0{,}084$$

$\tau_{\max}$ est **environ 12 fois plus petite** que $\sigma_{\max}$, et loin de la résistance pratique au glissement $R_{pg} \approx 39{,}2$ MPa du [cisaillement](../fil-1-bases/cisaillement.md) (S235, $s = 3$).

![Exemple travaillé, contrainte tangentielle dans le bras de la potence en IPE 180 sous T = 4 905 N : section à l'échelle (h = 180 mm, âme hw = 164 mm, tw = 5,3 mm) et graphe exact τ(y) ; parabole dans l'âme, maximum 5,65 MPa en G, 4,4 MPa à la jonction âme-semelle, 0,26 MPa dans la semelle ; l'approximation T / (hw tw) = 5,64 MPa est en pointillé orange](img/jou-ipe180.svg)

**Sur le graphe.**

- **Courbe bleue.** Dans l'âme, une parabole aplatie : de 4,40 MPa à la jonction à 5,65 MPa en $G$.
- **Courbe violette.** Dans la semelle, $b = 91$ mm : $\tau$ tombe à 0,26 MPa, puis à 0 au bord du haut.
- **Pointillé orange.** L'approximation $T / (h_w\,t_w) = 5{,}64$ MPa colle au maximum.
- **Interprétation.** L'âme porte l'effort tranchant ; dans un bras aussi long ($L / h \approx 11$), $\tau$ ne dimensionne pas le profilé.

# Pièges classiques

> **Piège classique** : prendre la moyenne pour le maximum. **Copie fautive :** « exercice 2 : $\tau_{\max} = T / S \approx 4{,}17$ MPa ». **Diagnostic :** la répartition est une parabole, pas un rectangle. **Correction :** $\tau_{\max} = 1{,}5\,T / S = 6{,}25$ MPa, soit 50 % de plus.

> **Piège n°2** : se tromper de largeur. **Copie fautive :** « âme de l'IPE 180 : $\tau = T\,\mu / (91\,I_{Gz})$ ». **Diagnostic :** 91 mm est la largeur de la semelle. **Correction :** dans l'âme, on divise par $t_w = 5{,}3$ mm : 4,40 MPa à la jonction, et non 0,26 MPa.

> **Piège n°3** : additionner les deux maxima. **Copie fautive :** « contrainte totale : $67{,}1 + 5{,}65 = 72{,}8$ MPa ». **Diagnostic :** $\sigma$ est maximale en haut et en bas, où $\tau = 0$ ; $\tau$ est maximale en $G$, où $\sigma = 0$. **Correction :** on combine $\sigma$ et $\tau$ au même point, avec les [critères de résistance](../fil-3-composees/criteres-tresca-von-mises.md).

> **Piège n°4** : confondre moment statique et moment quadratique. **Copie fautive :** « $\mu(0) = b\,h^3/12$ ». **Diagnostic :** des mm⁴, alors que $\mu$ est en mm³. **Correction :** aire au-dessus de la coupe fois cote de son centre ; pour le rectangle, $\mu(0) = b\,h^2/8$.

> **Piège n°5** : prendre toute la section pour le moment statique. **Copie fautive :** « exercice 6 : pour les deux semelles et l'âme, $\mu = 0$, donc rien dans les soudures ». **Diagnostic :** pour la section entière, $\mu$ est toujours nul par rapport à $G$. **Correction :** on prend la seule partie retenue, une semelle : 280 800 mm³.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La patte d'attache du palonnier

**Difficulté : 1/5**

**Énoncé.** La patte d'attache d'un palonnier de levage est un plat d'acier de section rectangulaire 30 × 60 mm. Sa largeur est $b = 30$ mm, sa hauteur $h = 60$ mm dans le plan de flexion. Dans la section la plus chargée, l'effort tranchant vaut $T = 18$ kN.

1. Calculer la contrainte tangentielle moyenne $T/S$.
2. Calculer $\tau_{\max}$ avec la formule du rectangle.
3. Calculer $\tau$ à la cote $y = 15$ mm, à mi-chemin entre $G$ et le bord.

**Solution**

1. **Moyenne.** $S = 30 \times 60 = 1\,800$ mm² et $T/S = 18\,000/1\,800 = 10$ MPa.
2. **Maximum.** $\tau_{\max} = 3\,T/(2\,S) = 1{,}5 \times 10 = 15$ MPa, sur l'axe $(G, \vec{z})$.
3. **À $y = 15$ mm.** $\tau = 15 \times (1 - 4 \times 15^2/60^2) = 15 \times 0{,}75 = 11{,}25$ MPa.

::: demonstration

**Données.** $b = 30$ mm ; $h = 60$ mm ; $T = 18\,000$ N ; section rectangulaire.

**On cherche.** $T/S$, $\tau_{\max}$ et $\tau(15)$.

**Raisonnement.** Démonstration directe : on applique la répartition parabolique du rectangle, établie dans « Les formules ».

:::: calcul Contraintes tangentielles dans la patte
- [3] Répartition dans un rectangle, avec $S = b\,h$ :

  $$\tau(y) = \frac{3\,T}{2\,S}\left(1 - \frac{4\,y^2}{h^2}\right)$$

- [2] Application numérique : $S = 1\,800$ mm², d'où $T/S = 10$ MPa et $3\,T/(2\,S) = 15$ MPa.
- [4] La fonction $\tau(y)$ vaut 15 MPa en $y = 0$ et 0 en $y = \pm 30$ mm, sur les faces.
- [4] En $y = 15$ mm : $4\,y^2/h^2 = 4 \times 225/3\,600 = 0{,}25$.
- [1] Résultat :

  $$\tau_{\max} = 15 \text{ MPa} \qquad \tau(15) = 15 \times 0{,}75 = 11{,}25 \text{ MPa}$$

::::

**Conclusion.** Moyenne 10 MPa ; maximum 15 MPa sur l'axe neutre, 1,5 fois la moyenne ; 11,25 MPa à $y = 15$ mm.

:::

```python run
SHEAR = 18_000.0  # N
WIDTH = 30.0  # mm
HEIGHT = 60.0  # mm
Y_CHECK = 15.0  # mm


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")


area = WIDTH * HEIGHT


def tau(y):
    return 1.5 * SHEAR / area * (1 - 4 * y ** 2 / HEIGHT ** 2)


print(f"S = {fr(area)} mm², moyenne = {fr(SHEAR / area, 2)} MPa")
print(f"tau max = {fr(tau(0.0), 2)} MPa")
print(f"tau(15 mm) = {fr(tau(Y_CHECK), 2)} MPa")
print(f"tau(30 mm) = {fr(tau(HEIGHT / 2) + 0.0, 2)} MPa")
```

![Exercice 1 : graphe exact de τ(y) = 15 (1 − 4 y² / 3 600) MPa dans la patte 30 × 60 mm sous T = 18 kN, y de −30 à 30 mm ; maximum 15 MPa en y = 0, 11,25 MPa en y = ± 15 mm, 0 sur les faces ; moyenne T / S = 10 MPa en tirets](img/jou-patte.svg)

**Sur le graphe.**

- **Parabole bleue.** $\tau$ est nulle sur les faces, où rien ne frotte, et culmine à 15 MPa sur l'axe neutre.
- **Tirets orange.** La moyenne, 10 MPa, sous-estime le maximum d'un tiers.
- **Interprétation.** Pour vérifier une patte en cisaillement de flexion, on prend $\tau_{\max} = 1{,}5\,T/S$, pas la moyenne.

## Exercice 2 — Section rectangulaire 40 × 120

**Difficulté : 2/5**

Une barre de section rectangulaire $b = 40$ mm (largeur) et $h = 120$ mm (hauteur), fléchie autour de $(G, \vec{z})$, porte un effort tranchant $T = 20$ kN.

1. Exprimer $\mu(y)$, puis $\tau(y)$ en MPa en fonction de $y$ (en mm).
2. Calculer $\tau$ en $y = 0$ et en $y = \pm 30$ mm, et la contrainte moyenne $T / S$.
3. Tracer $\tau(y)$ sur la hauteur de la section.

**Solution**

1. **Fonction.** $\mu(y) = 20\,(3\,600 - y^2)$ mm³ et $\tau(y) \approx 1{,}736 \times 10^{-3} \times (3\,600 - y^2)$ MPa.
2. **Valeurs.** $\tau(0) = 6{,}25$ MPa ; $\tau(\pm 30) \approx 4{,}69$ MPa ; $T / S \approx 4{,}17$ MPa.
3. **Graphe.** Une parabole nulle en $y = \pm 60$ mm (voir le dessin).

::: demonstration

**Données.** $b = 40$ mm ; $h = 120$ mm ; $T = 20\,000$ N.

**On cherche.** La fonction $\tau(y)$, ses valeurs en $y = 0$ et $y = \pm 30$ mm, et $T / S$.

**Raisonnement.** Démonstration directe : on calcule $I_{Gz}$ et $\mu(y)$, puis on applique la formule de Jourawski.

**Étape 1, le moment quadratique.** Pour un rectangle :

$$I_{Gz} = \frac{b\,h^3}{12}$$

**Étape 2, la fonction τ(y).**

:::: calcul Contrainte tangentielle dans le rectangle 40 × 120
- [3] Moment statique de la partie au-dessus de $y$ :

  $$\mu(y) = \frac{b}{2}\left(\frac{h^2}{4} - y^2\right)$$

- [3] La largeur $b$ est constante ; la formule de Jourawski donne, après simplification par $b$ :

  $$\tau(y) = \frac{T}{2\,I_{Gz}}\left(\frac{h^2}{4} - y^2\right)$$

- [2] Application numérique : $I_{Gz} = 40 \times 120^3/12 = 5\,760\,000$ mm⁴ et $h^2/4 = 3\,600$ mm².
- [2] Coefficient : $20\,000/(2 \times 5\,760\,000) = 1/576 \approx 1{,}736 \times 10^{-3}$ MPa/mm².
- [2] En $y = 0$ : $3\,600/576 = 6{,}25$ MPa. En $y = \pm 30$ mm : $2\,700/576 \approx 4{,}69$ MPa.
- [4] Contrôle avec la formule du rectangle, $S = 4\,800$ mm² : $3 \times 20\,000/(2 \times 4\,800) = 6{,}25$ MPa.
- [1] Résultat, $y$ en mm :

  $$\tau(y) = \frac{3\,600 - y^2}{576} \text{ MPa}$$

::::

**Étape 3, la moyenne.** $T / S = 20\,000 / 4\,800 \approx 4{,}17$ MPa. Le rapport se calcule avec la valeur exacte de $T / S$ :

$$\frac{\tau(0)}{T / S} = \frac{6{,}25 \times 4\,800}{20\,000} = 1{,}5$$

**Conclusion.** $\mu(y) = 20\,(3\,600 - y^2)$ mm³ et $\tau(y) = (3\,600 - y^2) / 576$ MPa ; $\tau(0) = 6{,}25$ MPa, $\tau(\pm 30) \approx 4{,}69$ MPa et $T / S \approx 4{,}17$ MPa.

:::

```python run
SHEAR = 20_000.0  # N
WIDTH = 40.0  # mm
HEIGHT = 120.0  # mm

inertia = WIDTH * HEIGHT ** 3 / 12


def tau(y):
    """Jourawski in a rectangle, MPa (y in mm)."""
    mu = WIDTH / 2 * (HEIGHT ** 2 / 4 - y ** 2)
    return SHEAR * mu / (WIDTH * inertia)


def fr(value):
    return f"{value:.2f}".replace(".", ",")


print(f"I = {inertia:.0f} mm⁴")
coefficient = SHEAR / (2 * inertia)
print(f"coefficient = 1/{1 / coefficient:.0f} MPa/mm²")
for y in (0, 30, -30, 60):
    print(f"tau({y}) = {fr(tau(y))} MPa".replace("-", "−"))
print(f"T/S = {fr(SHEAR / (WIDTH * HEIGHT))} MPa")
```

![Exercice 2, section rectangulaire 40 × 120 mm sous T = 20 kN : graphe exact de τ(y) = 6 T (h²/4 − y²) / (b h³), parabole nulle en y = ± 60 mm, 4,69 MPa en y = ± 30 mm, maximum 6,25 MPa en G ; la moyenne T/S = 4,17 MPa est en pointillé](img/jou-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** La parabole part de 0 en haut, monte à 6,25 MPa en $G$, redescend à 0 en bas.
- **Points violets.** À mi-hauteur de la demi-section, $y = \pm 30$ mm, il reste 4,69 MPa.
- **Pointillé orange.** La moyenne du fil 1, 4,17 MPa, sous-estime le maximum.
- **Interprétation.** Le maximum vaut exactement 1,5 fois la moyenne : c'est la règle du rectangle.

## Exercice 3 — Console courte très chargée

**Difficulté : 3/5**

Une patte de fixation en acier S235, de section rectangulaire $b = 30$ mm et $h = 100$ mm, sort d'un bâti en console sur $L = 0{,}3$ m. Elle porte $F = 12$ kN à son bout ; on néglige son poids. On prend $s = 3$ : $R_{pe} = 235 / 3 \approx 78{,}3$ MPa et $R_{pg} = 0{,}5 \times 235 / 3 \approx 39{,}2$ MPa.

1. Calculer $\sigma_{\max}$ à l'encastrement et $\tau_{\max}$.
2. Montrer que $\tau_{\max} / \sigma_{\max} = h / (4\,L)$ et tracer ce rapport en fonction de $L / h$.
3. Comparer chaque contrainte à sa résistance pratique.

**Solution**

1. **Contraintes.** $\sigma_{\max} = 72$ MPa et $\tau_{\max} = 6$ MPa.
2. **Rapport.** $\tau_{\max} / \sigma_{\max} = 100 / 1\,200 \approx 0{,}083$, soit 8,3 % pour $L / h = 3$.
3. **Résistance.** $\sigma$ utilise 92 % de $R_{pe}$ ; $\tau$ utilise 15 % de $R_{pg}$. Les deux sont vérifiées.

::: demonstration

**Données.** $b = 30$ mm ; $h = 100$ mm ; $L = 300$ mm ; $F = 12\,000$ N ; $R_{pe} \approx 78{,}3$ MPa ; $R_{pg} \approx 39{,}2$ MPa.

**On cherche.** $\sigma_{\max}$, $\tau_{\max}$, puis le rapport $\tau_{\max} / \sigma_{\max}$ comme fonction de $L / h$.

**Raisonnement.** Démonstration directe : le torseur de cohésion donne $M_{fz}(x)$ et $T_y$ ; on calcule les deux contraintes maximales, puis on fait leur quotient.

:::: calcul Rapport des contraintes dans une console rectangulaire
- [3] Console encastrée en $x = 0$, charge en $x = L$ : $T_y = -F$ et $M_{fz}(x) = -F\,(L - x)$, maximal en valeur absolue à l'encastrement : $|M_{fz}| = F\,L$.
- [3] Contrainte normale maximale, avec $v = h/2$ et $I_{Gz} = b\,h^3/12$ :

  $$\sigma_{\max} = \frac{F\,L\,v}{I_{Gz}} = \frac{6\,F\,L}{b\,h^2}$$

- [3] Contrainte tangentielle maximale, section rectangulaire :

  $$\tau_{\max} = \frac{3\,F}{2\,b\,h}$$

- [4] Quotient : diviser par $\sigma_{\max}$, c'est multiplier par son inverse :

  $$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{3\,F}{2\,b\,h} \times \frac{b\,h^2}{6\,F\,L}$$

- [4] On simplifie par $F$ et par $b$, non nuls :

  $$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{3\,h^2}{12\,h\,L}$$

- [4] On simplifie par $3\,h$ :

  $$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{h}{4\,L}$$

- [2] Application numérique : $6 \times 12\,000 \times 300/(30 \times 100^2) = 72$ MPa pour $\sigma_{\max}$, et $3 \times 12\,000/(2 \times 30 \times 100) = 6$ MPa pour $\tau_{\max}$.
- [2] Taux de travail : $\sigma_{\max} / R_{pe} = 72 / 78{,}3 \approx 0{,}92$ et $\tau_{\max} / R_{pg} = 6 / 39{,}2 \approx 0{,}15$.
- [1] Résultat, pour $L / h = 3$ :

  $$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{100}{4 \times 300} \approx 0{,}083$$

::::

**Conclusion.** $\sigma_{\max} = 72$ MPa $\leq 78{,}3$ MPa et $\tau_{\max} = 6$ MPa $\leq 39{,}2$ MPa ; le rapport vaut $h / (4\,L) \approx 8{,}3$ %.

:::

```python run
LOAD = 12_000.0  # N
WIDTH = 30.0  # mm
HEIGHT = 100.0  # mm
LENGTH = 300.0  # mm
YIELD = 235  # MPa
SAFETY = 3
R_PE = YIELD / SAFETY  # MPa
R_PG = 0.5 * YIELD / SAFETY  # MPa

sigma_max = 6 * LOAD * LENGTH / (WIDTH * HEIGHT ** 2)
tau_max = 3 * LOAD / (2 * WIDTH * HEIGHT)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


print(f"sigma max = {fr(sigma_max)} MPa ; tau max = {fr(tau_max)} MPa")
print(f"rapport = {fr(tau_max / sigma_max, 3)}")
print(f"taux : sigma {fr(sigma_max / R_PE, 2)} ; tau {fr(tau_max / R_PG, 2)}")
for slenderness in (1, 3, 5, 10):
    print(f"L/h = {slenderness} : {fr(100 / (4 * slenderness), 2)} %")
```

![Exercice 3, rapport τmax / σmax = h / (4 L) pour une console rectangulaire chargée à son bout, en fonction de l'élancement L / h : 25 % pour L/h = 1, 8,33 % pour la console courte L/h = 3, 2,5 % pour L/h = 10 ; repère usuel : poutre longue au-delà de L/h = 5](img/jou-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** Le rapport décroît comme $1 / (L/h)$ : 25 % pour $L / h = 1$, 2,5 % pour $L / h = 10$.
- **Point rouge.** La patte de l'exercice, $L / h = 3$ : 8,33 %.
- **Zone orange.** En dessous de $L / h = 5$ (repère usuel), $\tau$ n'est plus négligeable.
- **Interprétation.** Plus la poutre est courte et haute, plus l'effort tranchant compte.

## Exercice 4 — L'axe de la poulie : rond plein ou tube face à l'effort tranchant

**Difficulté : 3/5**

**Énoncé.** On reprend l'axe de la poulie du cours sur les [moments quadratiques](moments-quadratiques.md) : cylindre massif de diamètre 40 mm, dit « rond plein », ou tube 50 × 30, de même aire $S = 400\,\pi \approx 1\,256{,}6$ mm². Dans la section la plus chargée, $T = 12$ kN.

1. Rond plein : montrer que $\tau(y) = T\,(r^2 - y^2)/(3\,I_{Gz})$, puis que $\tau_{\max} = (4/3)\,T/S$.
2. Tube : en $G$, la coupe traverse deux parois ; calculer $\tau_{\max}$ par Jourawski.
3. Comparer les deux maxima à la moyenne $T/S$.

**Solution**

1. **Rond plein.** Avec $\mu(y) = (2/3)\,(r^2 - y^2)^{3/2}$ et $b(y) = 2\sqrt{r^2 - y^2}$, Jourawski donne $\tau(y) = T\,(r^2 - y^2)/(3\,I_{Gz})$. En $G$, $\tau_{\max} \approx 12{,}73$ MPa, soit 4/3 de 9,55 MPa.
2. **Tube.** $\mu(0) = (D^3 - d^3)/12 \approx 8\,166{,}7$ mm³, $b(0) = D - d = 20$ mm, $I_{Gz} \approx 267\,035$ mm⁴ : $\tau_{\max} \approx 18{,}35$ MPa.
3. **Comparaison.** Moyenne 9,55 MPa ; rond plein × 1,33 ; tube × 1,92. Le tube, meilleur en flexion, est moins bon en cisaillement.

::: demonstration

**Données.** $T = 12\,000$ N ; rond plein $d = 40$ mm, $r = 20$ mm, $I_{Gz} = 40\,000\,\pi \approx 125\,664$ mm⁴ ; tube $D = 50$ mm, $d = 30$ mm (rayons $R = 25$ mm et $r_i = 15$ mm), $I_{Gz} = 85\,000\,\pi \approx 267\,035$ mm⁴.

**On cherche.** La fonction $\tau(y)$ du rond plein, $\tau_{\max}$ des deux sections et leurs rapports à $T/S$.

**Raisonnement.** Démonstration directe : on calcule le moment statique de la partie au-dessus de $y$ par une intégrale, puis on applique la formule de Jourawski.

:::: calcul Rond plein et tube sous effort tranchant
- [3] Au-dessus de la cote $y$, le disque a la largeur $2\sqrt{r^2 - t^2}$ à la cote $t$ ; son moment statique vaut :

  $$\mu(y) = \int_y^r t \times 2\sqrt{r^2 - t^2}\,dt = \frac{2}{3}\left(r^2 - y^2\right)^{3/2}$$

- [4] Contrôle : la dérivée de $-(2/3)\,(r^2 - t^2)^{3/2}$ vaut $2\,t\sqrt{r^2 - t^2}$, et la primitive s'annule en $t = r$.
- [4] On divise par $b(y) = 2\sqrt{r^2 - y^2}$ : la fonction $\tau(y) = T\,(r^2 - y^2)/(3\,I_{Gz})$ est une parabole, nulle en $y = \pm r$.
- [4] En $G$ : $\tau_{\max} = T\,r^2/(3\,I_{Gz})$ ; avec $I_{Gz} = \pi\,r^4/4$ et $S = \pi\,r^2$, cela fait $(4/3)\,T/S$.
- [4] Tube : le demi-anneau a pour moment statique la différence de ceux des deux demi-disques, $(2/3)\,(R^3 - r_i^3) = (D^3 - d^3)/12$.
- [4] La coupe en $G$ traverse les deux parois : $b(0) = D - d$.
- [2] Rond plein : $12\,000 \times 400/(3 \times 125\,664) \approx 12{,}73$ MPa.
- [2] Tube : $\mu(0) = (125\,000 - 27\,000)/12 \approx 8\,166{,}7$ mm³ et $b(0) = 20$ mm.
- [1] Résultat :

  $$\tau_{\max,\text{tube}} = \frac{12\,000 \times 8\,166{,}7}{20 \times 267\,035} \approx 18{,}35 \text{ MPa}$$

::::

**Conclusion.** Rond plein : $\tau(y) = T\,(r^2 - y^2)/(3\,I_{Gz})$ et $\tau_{\max} \approx 12{,}73$ MPa, 4/3 de la moyenne 9,55 MPa ; tube : $\tau_{\max} \approx 18{,}35$ MPa, 1,92 fois la moyenne.

:::

```python run
import math

SHEAR = 12_000.0  # N
SOLID_D = 40.0  # mm
TUBE_D = 50.0  # mm
TUBE_d = 30.0  # mm


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")


area = math.pi * SOLID_D ** 2 / 4
r = SOLID_D / 2
i_solid = math.pi * SOLID_D ** 4 / 64
i_tube = math.pi * (TUBE_D ** 4 - TUBE_d ** 4) / 64
tau_solid = SHEAR * r ** 2 / (3 * i_solid)
mu_tube = (TUBE_D ** 3 - TUBE_d ** 3) / 12
tau_tube = SHEAR * mu_tube / ((TUBE_D - TUBE_d) * i_tube)
mean = SHEAR / area
print(f"moyenne T/S = {fr(mean, 2)} MPa")
print(f"rond plein : tau max = {fr(tau_solid, 2)} MPa "
      f"(× {fr(tau_solid / mean, 2)})")
print(f"tube : mu = {fr(mu_tube, 1)} mm³, tau max = {fr(tau_tube, 2)} MPa "
      f"(× {fr(tau_tube / mean, 2)})")
```

![Exercice 4 : graphes exacts de τ(y) par Jourawski sous T = 12 kN ; rond plein Ø 40 (bleu) : parabole τ = T (r² − y²) / (3 I), maximum 12,73 MPa en G ; tube 50 × 30 (orange) : maximum 18,35 MPa en G, moindre dans les parois au-delà de y = ± 15 mm ; moyenne T / S = 9,55 MPa en tirets](img/jou-axe-poulie.svg)

**Sur le graphe.**

- **Courbe bleue.** Le rond plein suit une parabole : 12,73 MPa en $G$, 0 sur les bords.
- **Courbe orange.** Dans le tube, la coupe ne traverse que les parois : la largeur $b(y)$ est petite, d'où un maximum de 18,35 MPa.
- **Interprétation.** À masse égale, le tube gagne en flexion (× 2,125 sur $I_{Gz}$) mais perd en cisaillement. Pour un axe court très chargé, il faut vérifier les deux.

**Limite de ce calcul.** Près du bord d'un rond, $\tau$ suit la surface : elle n'est plus parallèle à $\vec{y}$. La formule reste une bonne approximation en $G$.

## Exercice 5 — Le support en fonte en T : où le cisaillement est-il maximal ?

**Difficulté : 4/5**

**Énoncé.** On reprend la section en T en fonte du cours sur les [contraintes normales](contraintes-flexion.md) . La table, en haut, mesure 80 × 10 mm ; l'âme, 10 × 60 mm ; $I_{Gz} \approx 606\,667$ mm⁴. $G$ est à 50 mm de la base, donc à 20 mm sous la face de la table. Près d'un appui, l'effort tranchant vaut $T = 8$ kN.

1. Pourquoi $\tau$ est-elle maximale en $G$, et non à mi-hauteur de la section ?
2. Calculer $\tau(G)$ par Jourawski, puis $\tau$ à la jonction table-âme, côté âme et côté table.
3. Comparer $\tau_{\max}$ à la moyenne $T/S$, et au « 1,5 fois la moyenne » du rectangle.

**Solution**

1. **Position du maximum.** Quand on descend la coupe de $dy$, $\mu$ varie de $-b(y)\,y\,dy$ : $\mu$ croît tant que $y > 0$ et décroît ensuite. Il est maximal sur l'axe neutre, qui passe par $G$, à 50 mm de la base et non à 35 mm.
2. **Valeurs.** $\mu(G) = 12\,500$ mm³ et $\tau(G) \approx 16{,}48$ MPa. À la jonction, $\mu = 12\,000$ mm³ : $\tau \approx 15{,}82$ MPa côté âme ($b = 10$ mm) et $\approx 1{,}98$ MPa côté table ($b = 80$ mm).
3. **Comparaison.** $T/S = 8\,000/1\,400 \approx 5{,}71$ MPa ; $\tau_{\max}$ en vaut 2,88 fois, presque le double du 1,5 du rectangle.

::: demonstration

**Données.** Table $80 \times 10$ en haut, âme $10 \times 60$ ; $S = 1\,400$ mm² ; $I_{Gz} \approx 606\,667$ mm⁴ ; $G$ à 50 mm de la base ; jonction à $y = +10$ mm de $G$ ; $T = 8\,000$ N.

**On cherche.** $\tau(G)$, $\tau$ de part et d'autre de la jonction, et $\tau_{\max}/(T/S)$.

**Raisonnement.** Démonstration directe : on calcule $\mu$ avec la partie la plus simple, au-dessus ou au-dessous de la coupe, puis on applique Jourawski avec la largeur $b(y)$ de la coupe.

:::: calcul Jourawski dans une section en T
- [3] Formule de Jourawski, avec une partie d'aire $A^*$ et de centre à la distance $d^*$ de $G$ :

  $$\tau = \frac{T\,A^*\,d^*}{b\,I_{Gz}}$$

- [2] En $G$, la partie sous la coupe est l'âme sur 50 mm : aire $10 \times 50 = 500$ mm², centre à 25 mm de $G$, donc $\mu(G) = 12\,500$ mm³.
- [4] Contrôle par la partie du dessus : table $800 \times 15$ plus âme $10 \times 10$ à 5 mm, soit $12\,000 + 500 = 12\,500$ mm³.
- [2] Contrainte en $G$, avec $b = 10$ mm :

  $$\frac{8\,000 \times 12\,500}{10 \times 606\,667} \approx 16{,}48 \text{ MPa}$$

- [4] À la jonction, la partie au-dessus est la table seule : $\mu = 800 \times 15 = 12\,000$ mm³.
- [4] Côté âme, $b = 10$ mm : $\tau \approx 15{,}82$ MPa ; côté table, $b = 80$ mm : $\tau \approx 1{,}98$ MPa. La fonction $\tau(y)$ saute à la jonction, car $b(y)$ saute.
- [2] Moyenne : $8\,000/1\,400 \approx 5{,}71$ MPa.
- [1] Résultat :

  $$\tau_{\max} \approx 16{,}48 \text{ MPa}$$

::::

**Conclusion.** $\tau$ est maximale en $G$ : 16,48 MPa. À la jonction, elle vaut 15,82 MPa côté âme et 1,98 MPa côté table. Le maximum vaut 2,88 fois la moyenne de 5,71 MPa.

:::

```python run
SHEAR = 8000.0  # N
INERTIA = 606_667.0  # mm⁴
FLANGE_B, FLANGE_T = 80.0, 10.0  # mm
WEB_T, WEB_H = 10.0, 60.0  # mm
Y_G = 50.0  # mm from the base
HEIGHT = WEB_H + FLANGE_T


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")


area = FLANGE_B * FLANGE_T + WEB_T * WEB_H
y_joint = WEB_H - Y_G  # 10 mm above G
mu_g = WEB_T * Y_G * Y_G / 2  # web below G
mu_joint = FLANGE_B * FLANGE_T * (HEIGHT - FLANGE_T / 2 - Y_G)
tau_g = SHEAR * mu_g / (WEB_T * INERTIA)
tau_web = SHEAR * mu_joint / (WEB_T * INERTIA)
tau_flange = SHEAR * mu_joint / (FLANGE_B * INERTIA)
mean = SHEAR / area
print(f"mu(G) = {fr(mu_g)} mm³, tau(G) = {fr(tau_g, 2)} MPa")
print(f"jonction (y = {fr(y_joint)} mm) : mu = {fr(mu_joint)} mm³")
print(f"côté âme {fr(tau_web, 2)} MPa, côté table {fr(tau_flange, 2)} MPa")
print(f"moyenne = {fr(mean, 2)} MPa, rapport = {fr(tau_g / mean, 2)}")
```

![Exercice 5 : graphe exact de τ(y) dans la section en T en fonte sous T = 8 kN, y mesuré depuis G de −50 mm (base) à +20 mm (face de la table) ; dans l'âme, parabole τ = T · 5 (2 500 − y²) / (10 I), maximum 16,48 MPa en G ; saut à la jonction (y = 10 mm) de 15,82 à 1,98 MPa ; dans la table, τ = T (400 − y²) / (2 I) jusqu'à 0 ; moyenne T / S = 5,71 MPa en tirets](img/jou-fonte-t.svg)

**Sur le graphe.**

- **Courbe bleue.** Dans l'âme, $\tau$ croît depuis la base jusqu'à 16,48 MPa en $G$, puis redescend un peu jusqu'à 15,82 MPa à la jonction.
- **Saut.** À la jonction, la largeur passe de 10 à 80 mm : $\tau$ tombe à 1,98 MPa dans la table.
- **Interprétation.** Dans un T, la mince âme porte presque tout l'effort tranchant : le « 1,5 fois la moyenne » du rectangle ne s'applique pas.

## Exercice 6 — Poutre en I soudée

**Difficulté : 4/5**

Pour une mezzanine d'atelier, on fabrique une poutre en I en soudant trois tôles de S235. Les deux semelles mesurent $150 \times 12$ mm. L'âme mesure $300 \times 8$ mm : 300 mm de haut entre les semelles. Quatre cordons de soudure d'angle continus relient l'âme aux semelles. Dans la section la plus chargée, l'effort tranchant vaut $T = 60$ kN.

![Exercice 6, section de la poutre reconstituée soudée, à l'échelle : deux semelles 150 × 12 mm, une âme 300 × 8 mm, hauteur totale 324 mm ; quatre cordons de soudure d'angle relient l'âme aux semelles ; effort tranchant T = 60 kN vers le bas](img/jou-ex3-section.svg)

1. Calculer $I_{Gz}$ de la section.
2. Calculer $\tau_{\max}$ dans l'âme par Jourawski, puis par $T / (h_w\,t_w)$ ; vérifier avec $R_{pg} \approx 39{,}2$ MPa ($s = 3$).
3. Calculer le flux de cisaillement $q$ à la jonction âme-semelle et l'effort par mètre que doivent reprendre les deux cordons d'une jonction.
4. Chaque cordon est cisaillé sur sa **gorge** $a$ : la hauteur du triangle inscrit dans la section du cordon, mesurée perpendiculairement à sa face extérieure. En prenant $\tau = q / (2\,a) \leq R_{pg}$ (modèle simplifié), quelle gorge minimale faut-il ?

**Solution**

1. **Moment quadratique.** $I_{Gz} = 105\,652\,800$ mm⁴, soit environ 10 565 cm⁴.
2. **Âme.** $\tau_{\max} \approx 26{,}3$ MPa par Jourawski, 25 MPa par l'approximation ; c'est sous 39,2 MPa.
3. **Flux.** $q \approx 159{,}5$ N/mm : les deux cordons reprennent 159,5 kN par mètre, 79,7 kN chacun.
4. **Gorge.** $a \geq 2{,}04$ mm ; on retient $a = 3$ mm, minimum recommandé par l'Eurocode 3.

::: demonstration

**Données.** Semelles $b = 150$ mm, $t_f = 12$ mm ; âme $h_w = 300$ mm, $t_w = 8$ mm ; $h = 324$ mm ; $T = 60\,000$ N ; $R_{pg} \approx 39{,}17$ MPa.

**On cherche.** $I_{Gz}$, $\tau_{\max}$ dans l'âme, le flux $q$ à la jonction et la gorge minimale $a$.

**Raisonnement.** Démonstration directe : on calcule $I_{Gz}$ par soustraction de rectangles, puis $\mu(y)$ en $G$ et à la jonction, et on applique la formule de Jourawski et celle du flux.

**Étape 1, le moment quadratique.** Rectangle plein $150 \times 324$ moins les deux vides de part et d'autre de l'âme, $(150 - 8) \times 300$ :

$$I_{Gz} = \frac{b\,h^3 - (b - t_w)\,h_w^3}{12}$$

Application numérique : $(150 \times 324^3 - 142 \times 300^3)/12 = 105\,652\,800$ mm⁴.

**Étape 2, la contrainte dans l'âme et le flux.**

:::: calcul Jourawski et flux de cisaillement dans la poutre soudée
- [3] Moment statique d'une semelle, puis de la demi-section, en ajoutant la demi-âme :

  $$\mu_{\text{sem}} = b\,t_f\left(\frac{h}{2} - \frac{t_f}{2}\right) \qquad \mu(0) = \mu_{\text{sem}} + \frac{t_w\,h_w^2}{8}$$

- [3] Jourawski en $G$, où la largeur est $t_w$, puis flux à la jonction :

  $$\tau_{\max} = \frac{T\,\mu(0)}{t_w\,I_{Gz}} \qquad q = \frac{T\,\mu_{\text{sem}}}{I_{Gz}}$$

- [3] Gorge : $q / (2\,a) \leq R_{pg}$ ; on multiplie par $a / R_{pg}$, positif :

  $$a \geq \frac{q}{2\,R_{pg}}$$

- [2] Moments statiques : $\mu_{\text{sem}} = 1\,800 \times 156 = 280\,800$ mm³ et $\mu(0) = 280\,800 + 8 \times 300^2/8 = 370\,800$ mm³.
- [2] Contrainte en $G$ : $60\,000 \times 370\,800/(8 \times 105\,652\,800) \approx 26{,}3$ MPa.
- [4] Contrôle : l'approximation de l'âme donne $60\,000/(300 \times 8) = 25$ MPa.
- [2] À la jonction, côté âme : $60\,000 \times 280\,800/(8 \times 105\,652\,800) \approx 19{,}9$ MPa.
- [2] Flux : $60\,000 \times 280\,800/105\,652\,800 \approx 159{,}5$ N/mm, soit 159,5 kN par mètre.
- [4] La jonction a deux cordons : chaque cordon en reprend la moitié, 79,7 kN par mètre.
- [2] Gorge : $159{,}5/(2 \times 39{,}17) \approx 2{,}04$ mm.
- [1] Résultat : $\tau_{\max} \approx 26{,}3$ MPa ; $q \approx 159{,}5$ N/mm ; $a \geq 2{,}04$ mm.

::::

**Étape 3, le choix de la gorge.** L'Eurocode 3, dans sa partie 1-8 sur les assemblages, demande au moins 3 mm de gorge pour un cordon d'angle. Comme $2{,}04 < 3$, on retient $a = 3$ mm. Le calcul réglementaire des soudures est plus complet que ce modèle simplifié.

**Conclusion.** $I_{Gz} = 105\,652\,800$ mm⁴ ; $\tau_{\max} \approx 26{,}3$ MPa $\leq 39{,}2$ MPa ; les deux cordons d'une jonction reprennent $q \approx 159{,}5$ N/mm, soit 159,5 kN par mètre ; gorge $a = 3$ mm.

:::

```python run
SHEAR = 60_000.0  # N
FLANGE_B = 150.0  # mm
FLANGE_T = 12.0  # mm
WEB_H = 300.0  # mm
WEB_T = 8.0  # mm
YIELD = 235  # MPa
SAFETY = 3
R_PG = 0.5 * YIELD / SAFETY  # MPa

height = WEB_H + 2 * FLANGE_T
inertia = (FLANGE_B * height ** 3 - (FLANGE_B - WEB_T) * WEB_H ** 3) / 12
mu_flange = FLANGE_B * FLANGE_T * (height / 2 - FLANGE_T / 2)
half_web_area = WEB_T * WEB_H / 2
mu_centre = mu_flange + half_web_area * WEB_H / 4

tau_max = SHEAR * mu_centre / (WEB_T * inertia)
tau_joint = SHEAR * mu_flange / (WEB_T * inertia)
flow = SHEAR * mu_flange / inertia


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


print(f"I = {inertia:.0f} mm⁴")
print(f"tau max = {fr(tau_max)} MPa")
print(f"approximation de l'âme = {fr(SHEAR / (WEB_H * WEB_T))} MPa")
print(f"tau à la jonction = {fr(tau_joint)} MPa")
print(f"q = {fr(flow)} N/mm ; par cordon {fr(flow / 2)} N/mm")
print(f"gorge minimale = {fr(flow / (2 * R_PG), 2)} mm")
```

![Exercice 6, contrainte tangentielle exacte τ(y) dans la poutre soudée sous T = 60 kN : parabole dans l'âme, maximum 26,32 MPa en G, 19,93 MPa à la jonction âme-semelle, 1,06 MPa dans la semelle ; l'approximation T / (hw tw) = 25 MPa est en pointillé ; flux à la jonction q = 159,5 N/mm](img/jou-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** Dans l'âme, de 19,93 MPa à la jonction à 26,32 MPa en $G$.
- **Courbe violette.** Dans la semelle, $\tau$ verticale ne dépasse pas 1,06 MPa.
- **Pointillé orange.** L'approximation à 25 MPa sous-estime le maximum de 5 % seulement.
- **Interprétation.** Le flux $q = 159{,}5$ N/mm se lit à la jonction : c'est lui, et non $\tau_{\max}$, qui dimensionne les cordons.

**Décision : l'âme de 8 mm résiste à l'effort tranchant ($26{,}3 \leq 39{,}2$ MPa) ; quatre cordons continus de gorge $a = 3$ mm reprennent le glissement des semelles. Un projet réel demande en plus le calcul réglementaire.**

## Exercice 7 — Deux madriers boulonnés (exercice pivot : combien de boulons pour qu'ils travaillent ensemble ?)

**Difficulté : 5/5**

**Énoncé.** Pour l'auvent de l'atelier, on n'a que des madriers de 75 × 150 mm. On en superpose deux pour obtenir une poutre de 75 × 300 mm, sur deux appuis simples de portée $L = 4$ m, sous $q = 5$ kN/m. On garde $R_{pe} = 10$ MPa pour le bois.

Les deux madriers sont reliés par des boulons verticaux Ø 12, en acier de limite élastique $R_e = 240$ MPa ; chaque boulon est cisaillé dans le plan de contact. On néglige le poids des madriers.

![Exercice 7 : 1. poutre de 4 m sur deux appuis, faite de deux madriers 75 × 150 superposés et boulonnés, charge q = 5 kN/m ; boulons plus serrés près des appuis ; 2. sans boulons, chaque madrier fléchit seul et les faces de contact glissent ; 3. section 75 × 300, plan de contact sur l'axe neutre](img/jou-madriers.svg)

**Rappel.** [Cisaillement](../fil-1-bases/cisaillement.md) : une section cisaillée d'aire $S$ par un effort $F$ travaille à $\tau = F/S$ ; elle résiste si $\tau \leq R_{pg} = 0{,}5\,R_e/s$.

**Rappel.** [Calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) : l'intégrale d'une fonction positive sur $[a\,;\,b]$ est l'aire sous sa courbe ; l'aire d'un triangle vaut la moitié de la base fois la hauteur.

1. Calculer $\sigma_{\max}$ si les madriers fléchissent chacun de leur côté, puis s'ils travaillent ensemble.
2. Calculer le flux de cisaillement $q_c(x)$ dans le plan de contact, sur la demi-portée.
3. Calculer l'effort qu'un boulon peut reprendre ($s = 3$), puis l'espacement minimal près des appuis.
4. Combien de boulons faut-il sur une demi-portée ? Comparer à un espacement constant.

**Solution**

1. **Flexion.** $M_{\max} = q\,L^2/8 = 10$ kN·m. Séparés : $W = 2 \times 75 \times 150^2/6 = 562\,500$ mm³ et $\sigma \approx 17{,}78$ MPa : refusé. Ensemble : $W = 75 \times 300^2/6 = 1\,125\,000$ mm³ et $\sigma \approx 8{,}89$ MPa : accepté.
2. **Flux.** $\mu = 75 \times 150 \times 75 = 843\,750$ mm³ et $I_{Gz} = 168{,}75 \times 10^6$ mm⁴ ; $T(x) = q\,(L/2 - x)$, d'où $q_c(x) = T(x)\,\mu/I_{Gz}$, de 50 N/mm sur l'appui à 0 au milieu.
3. **Boulon.** $F_b = 40 \times \pi \times 12^2/4 \approx 4\,524$ N ; espacement près des appuis $e = F_b/q_c \approx 90{,}5$ mm.
4. **Nombre.** Le glissement total sur une demi-portée vaut l'aire sous $q_c$ : $50 \times 2\,000/2 = 50\,000$ N, soit $50\,000/4\,524 \approx 11{,}05$, donc 12 boulons. À espacement constant de 90 mm, il en faudrait 23.

**Décision : on retient 12 boulons Ø 12 par demi-portée, soit 24 en tout. Ils sont espacés de 90 mm près des appuis, et de plus en plus loin vers le milieu. Dans ce modèle, la poutre travaille à 8,89 MPa.**

**Ce que ce modèle oublie.** Un boulon a du jeu dans son trou, et le bois s'écrase sous lui. Les madriers glissent donc un peu, et la contrainte réelle dépasse 8,89 MPa. Pour construire, on applique l'Eurocode 5, sur les structures en bois.

::: demonstration

**Données.** $b = 75$ mm ; deux madriers de $h = 150$ mm ; $L = 4\,000$ mm ; $q = 5$ N/mm ; $R_{pe} = 10$ MPa ; boulon $d = 12$ mm, $R_e = 240$ MPa, $s = 3$.

**On cherche.** $\sigma_{\max}$ dans les deux cas, la fonction $q_c(x)$, $F_b$, l'espacement minimal et le nombre de boulons.

**Raisonnement.** Démonstration directe : on compare les modules de flexion, puis Jourawski donne le flux dans le plan de contact. L'intégrale du flux, divisée par la capacité d'un boulon, donne leur nombre.

:::: calcul Boulonnage de deux madriers
- [3] Moment maximal au milieu, puis contraintes des deux montages :

  $$M_{\max} = \frac{q\,L^2}{8} \qquad \sigma_{\text{séparés}} = \frac{3\,M_{\max}}{b\,h^2} \qquad \sigma_{\text{ensemble}} = \frac{6\,M_{\max}}{b\,(2h)^2}$$

- [4] Le plan de contact est l'axe neutre. La partie au-dessus est un madrier, de centre à $h/2$ :

  $$\mu = \frac{b\,h^2}{2} \qquad I_{Gz} = \frac{b\,(2h)^3}{12}$$

- [3] Flux de cisaillement dans le plan de contact, avec $T(x) = q\,(L/2 - x)$ :

  $$q_c(x) = \frac{q\,(L/2 - x)\,\mu}{I_{Gz}}$$

- [3] Un boulon reprend $F_b = R_{pg}\,\pi\,d^2/4$. Il reprend le glissement d'une longueur $e = F_b/q_c$.
- [3] Sur la demi-portée, l'effort total est l'aire d'un triangle de base $L/2$ et de hauteur $q_c(0)$ :

  $$\int_0^{L/2} q_c(x)\,dx = \frac{L}{4}\,q_c(0)$$

- [2] Flexion : $M_{\max} = 10^7$ N·mm ; séparés, 17,78 MPa ; ensemble, 8,89 MPa.
- [2] Flux : $\mu = 843\,750$ mm³ et $I_{Gz} = 168{,}75 \times 10^6$ mm⁴, donc $0{,}025\,(2\,000 - x)$ en N/mm, soit 50 N/mm sur l'appui.
- [2] Boulon : $R_{pg} = 0{,}5 \times 240/3 = 40$ MPa et $F_b = 40 \times \pi \times 144/4 \approx 4\,524$ N ; espacement $4\,524/50 \approx 90{,}5$ mm sur l'appui.
- [2] Effort total : $1\,000 \times 50 = 50\,000$ N.
- [4] Contrôle : l'intégrale de $T$ sur la demi-portée est $M_{\max}$, donc l'effort total vaut aussi $843\,750 \times 10^7/(168{,}75 \times 10^6) = 50\,000$ N.
- [4] On arrondit au nombre entier supérieur : 11 boulons laisseraient passer une partie du glissement.
- [1] Résultat :

  $$\frac{50\,000}{4\,524} \approx 11{,}05 \text{, soit 12 boulons par demi-portée}$$

::::

**Conclusion.** Séparés, les madriers travaillent à 17,78 MPa ; boulonnés, à 8,89 MPa. Le flux décroît de 50 N/mm sur l'appui à 0 au milieu. Un boulon reprend 4 524 N. Il faut 12 boulons par demi-portée, espacés de 90,5 mm au plus près des appuis.

:::

```python run
import math

WIDTH = 75.0  # mm
PLANK_H = 150.0  # mm
SPAN = 4000.0  # mm
LINE_LOAD = 5.0  # N/mm
RPE = 10.0  # MPa, timber
BOLT_D = 12.0  # mm
BOLT_RE = 240.0  # MPa, class 4.6
SAFETY = 3
UNIFORM_PITCH = 90.0  # mm


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")


moment = LINE_LOAD * SPAN ** 2 / 8
w_apart = 2 * WIDTH * PLANK_H ** 2 / 6
w_joined = WIDTH * (2 * PLANK_H) ** 2 / 6
print(f"séparés : {fr(moment / w_apart, 2)} MPa ; "
      f"ensemble : {fr(moment / w_joined, 2)} MPa")
mu = WIDTH * PLANK_H * PLANK_H / 2
inertia = WIDTH * (2 * PLANK_H) ** 3 / 12
flow_support = LINE_LOAD * SPAN / 2 * mu / inertia
bolt = 0.5 * BOLT_RE / SAFETY * math.pi * BOLT_D ** 2 / 4
print(f"flux sur appui = {fr(flow_support, 1)} N/mm, F_b = {fr(bolt)} N")
print(f"espacement mini = {fr(bolt / flow_support, 1)} mm")
total = flow_support * (SPAN / 2) / 2
needed = total / bolt
print(f"glissement total = {fr(total)} N, soit {fr(needed, 2)} boulons, "
      f"arrondi à {math.ceil(needed)}")
print(f"à pas constant de {fr(UNIFORM_PITCH)} mm : "
      f"{math.ceil(SPAN / 2 / UNIFORM_PITCH)} boulons")
```

![Exercice 7 : graphe exact du flux de cisaillement q_c(x) = 0,025 (2 000 − x) N/mm dans le plan de contact des deux madriers, sur la demi-portée x de 0 à 2 000 mm ; 50 N/mm sur l'appui, 0 au milieu ; aire sous la droite 50 000 N, soit 11,05 boulons de 4 524 N ; espacement 90,5 mm près de l'appui](img/jou-madriers-flux.svg)

**Sur le graphe.**

- **Droite bleue.** Le flux suit l'effort tranchant : 50 N/mm sur l'appui, nul au milieu, où $T = 0$.
- **Aire colorée.** Elle vaut 50 000 N, le glissement total que les boulons d'une demi-portée doivent empêcher.
- **Bandes.** Chaque bande d'aire 4 524 N correspond à un boulon : étroites près de l'appui, larges vers le milieu.
- **Interprétation.** On place les boulons là où le flux est fort ; un pas constant de 90 mm en mettrait 23 au lieu de 12.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Où la contrainte tangentielle est-elle nulle dans une section fléchie ? Pourquoi ?
2. Une section rectangulaire de 2 000 mm² porte un effort tranchant de 16 kN. Que vaut la contrainte tangentielle maximale ?
3. Une poutrelle en I porte un effort tranchant. Quelle partie le porte presque en entier ?
4. À une jonction, le flux vaut 120 N/mm. Deux cordons de soudure la tiennent. Quel effort chacun reprend-il par mètre de poutre ?
5. Cette question vient du cours sur les contraintes normales. En quel point d'une section symétrique la contrainte normale de flexion est-elle nulle ?

**Solution**

1. **En haut et en bas.** Rien ne frotte sur ces faces ; par réciprocité, la contrainte est nulle aussi dans la section. À revoir : [La réciprocité des contraintes tangentielles](#la-reciprocite-des-contraintes-tangentielles).
2. **12 MPa.** La moyenne vaut 8 MPa ; le maximum vaut 1,5 fois la moyenne. À revoir : [La section rectangulaire](#la-section-rectangulaire).
3. **L'âme.** Elle est étroite et proche du centre. À revoir : [Le profil en I](#le-profil-en-i-l-ame-porte-l-effort-tranchant).
4. **60 kN par mètre.** 120 N/mm font 120 kN par mètre, partagés entre deux cordons. À revoir : [Le flux de cisaillement](#le-flux-de-cisaillement).
5. **Au centre de gravité**, sur la fibre neutre : là où la contrainte tangentielle est la plus forte. À revoir : [contraintes normales en flexion](contraintes-flexion.md#la-relation-fondamentale-de-la-flexion).

## L'essentiel

- La réciprocité relie le glissement des couches horizontales à la contrainte dans la section :
  - $\boldsymbol{\tau_{xy} = \tau_{yx}}$
- En flexion simple, la contrainte tangentielle suit la formule de Jourawski :
  - $\boldsymbol{\tau(y) = T\,\mu(y) / (b(y)\,I_{Gz})}$
- Le moment statique de la partie au-dessus de $y$ :
  - $\boldsymbol{\mu(y) = A^* \times y_{G^*}}$
- Dans un rectangle, une parabole de maximum 1,5 fois la moyenne :
  - $\boldsymbol{\tau_{\max} = 3\,T / (2\,S)}$
- Dans un profil en I, l'âme porte l'effort tranchant :
  - $\boldsymbol{\tau_{\text{âme}} \approx T / (h_w\,t_w)}$
- À une jonction soudée, le flux de cisaillement :
  - $\boldsymbol{q = T\,\mu / I_{Gz}}$
- $\tau$ est nulle en haut et en bas, maximale vers $G$ ; on la néglige dans une poutre longue, pas dans une poutre courte.
- Image mentale : un paquet de planches collées, dont la colle empêche le glissement.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir pourquoi $\tau = 0$ en haut et en bas | réciprocité $\tau_{xy} = \tau_{yx}$, surface libre | Ce que la notion représente |
| Calculer $\tau$ à une cote $y$ | $\tau = T\,\mu(y) / (b(y)\,I_{Gz})$ | Les formules |
| Calculer un moment statique | $\mu = \sum A_i\,y_{G_i}$ | Les formules |
| Section rectangulaire | $\tau_{\max} = 3\,T / (2\,S)$ | Exercices 1 et 2 |
| Profilé IPE ou HEA | $\tau \approx T / (h_w\,t_w)$ | Exemple travaillé |
| Savoir si $\tau$ compte | $\tau_{\max} / \sigma_{\max} = h / (4\,L)$ | Exercice 3 |
| Dimensionner des cordons de soudure | $q = T\,\mu / I_{Gz}$, $a \geq q / (2\,R_{pg})$ | Exercice 6 |
| Section circulaire pleine | $\tau_{\max} = 4\,T / (3\,S)$ | Exercice 4 |
| Section en T ou dissymétrique | $\tau_{\max}$ en $G$, saut de $\tau$ quand $b(y)$ saute | Exercice 5 |
| Espacer des boulons ou des connecteurs | $\int q_c\,dx = \mu\,M_{\max}/I_{Gz}$, puis $N = \int q_c\,dx / F_b$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : contraintes dues à l'effort tranchant, rectangle, ordre de grandeur (p. 33 à 35). Ce document appelle « formule de Bredt » celle que ce cours nomme formule de Jourawski.
- [Frédéric Golay, *Résistance des matériaux*, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : symétrie des contraintes (p. 18), contrainte tangentielle en flexion simple (p. 42).
- [ArcelorMittal — Orange Book, poutrelles IPE](https://orangebook.arcelormittal.com/fr/node/6) et [British Steel — fiche technique des profilés IPE](https://www.britishsteel.co.uk/wp-content/uploads/2026/07/IPE-datasheet-21.07.26.pdf) : dimensions des profilés.

## Vidéos et liens

- [Vidéo — Bâtisseurs du Futur : la formule de Jouravski](https://www.youtube.com/watch?v=a2hdQ9Ty_as)
- [Vidéo — Mohamed Cheikh Teguedy : la contrainte tangentielle dans une section en T](https://www.youtube.com/watch?v=Ab0ugNFRIZQ)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
