---
id: Timmy-RDM-FLX-CFLE-001
titre: "Cisaillement en flexion : la formule de Jourawski"
niveau: avance
classe: BAC+2
tags: [but-gmp, R3.02, flexion, effort tranchant, contrainte tangentielle, Jourawski, moment statique, profilé]
ordre: 5
resume: En flexion simple, l'effort tranchant fait naître des contraintes tangentielles qui ne sont pas uniformes. La formule de Jourawski τ(y) = T μ(y) / (b I) les calcule ; elles sont nulles en haut et en bas, maximales près de G (1,5 fois la moyenne dans un rectangle) et portées par l'âme dans un profil en I. On compare τ à σ et on calcule le flux de cisaillement que reprennent les cordons de soudure d'une poutre reconstituée.
---

> **Fil rouge 2 (flexion)** · **Vient de** : [cisaillement](../fil-1-bases/cisaillement.md) (τ moyenne), [contraintes normales en flexion](contraintes-flexion.md), [moments quadratiques](moments-quadratiques.md) · **Sert à** : cercle de Mohr et critères (fil 3), assemblages soudés

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.02 « Dimensionnement des Structures » (flexion simple : contraintes tangentielles dues à l'effort tranchant, profilés, assemblages) ; repère : fiche F213 « RDM » du PPN du DUT GMP 2010

# Ce que la notion représente

## L'effort tranchant fait glisser les fibres

Dans le cours sur les [contraintes normales en flexion](contraintes-flexion.md), le bras de la potence porte un moment fléchissant : les fibres du haut s'allongent, celles du bas se raccourcissent. Mais la coupure porte aussi un **effort tranchant** $T_y$ : c'est la **flexion simple**.

Prenez un paquet de planches posées les unes sur les autres et chargez-le au milieu : les planches **glissent** les unes sur les autres. Collez-les : le paquet devient une poutre, et c'est la colle qui empêche le glissement. Dans une poutre pleine, la matière joue le rôle de la colle : elle travaille en **contrainte tangentielle** $\tau$.

::: facile
Une poutre fléchie porte un moment.
Elle porte aussi un effort tranchant $T$.
Des planches empilées glissent l'une sur l'autre.
Collées, elles restent en place.
La colle travaille en cisaillement : c'est $\tau$.
:::

## Une contrainte qui n'est pas uniforme

Au fil 1, dans le cours sur le [cisaillement](../fil-1-bases/cisaillement.md), on a supposé $\tau$ uniforme : $\tau_{\text{moy}} = T / S$. C'était une hypothèse simplificatrice. En flexion, $\tau$ est **nulle en haut et en bas** de la section, et **maximale près du centre de gravité** $G$.

La formule qui donne cette répartition porte le nom de l'ingénieur russe **Jourawski** (1855), qui l'a établie pour des ponts en bois. Elle fait intervenir le **moment statique** $\mu(y)$ de la partie de section située au-dessus de la cote $y$.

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

- **Données.** $T_y$ l'effort tranchant (N), $I_{Gz}$ le moment quadratique de la section (mm⁴), $b(y)$ la largeur de la section à la cote $y$ (mm), $\mu(y)$ le moment statique de la partie au-dessus de $y$ (mm³).
- **Méthode.** Rectangle $40 \times 120$ mm sous $T = 20$ kN, en $G$ : $\mu(0) = 72\,000$ mm³ et $I_{Gz} = 5\,760\,000$ mm⁴ :

  $$\tau(0) = \frac{T\,\mu(0)}{b\,I_{Gz}} = \frac{20\,000 \times 72\,000}{40 \times 5\,760\,000}$$

- **Résultat.** $\tau(0) = 6{,}25$ MPa, contre $T / S = 20\,000 / 4\,800 \approx 4{,}17$ MPa en moyenne.
- **Interprétation.** $\tau$ a le signe de $T_y$ ; on travaille en général avec $T = |T_y|$ et on lit $\tau$ en valeur absolue.

![Démonstration de la formule de Jourawski : tranche de poutre entre x et x + dx, vue de côté ; on isole la partie A* située au-dessus de la cote y ; les contraintes normales σ(x) et σ(x + dx) agissent sur ses faces verticales, la contrainte tangentielle τyx sur sa face du bas, de largeur b(y) ; flèches dans le sens positif](img/jou-decoupe.svg)

::: demonstration

**Données.** Une poutre en flexion simple ; la contrainte normale $\sigma = -M_{fz}(x)\,y / I_{Gz}$ ; la relation $\dfrac{dM_{fz}}{dx} = -T_y$ ; une tranche entre $x$ et $x + dx$, dont on isole la partie $A^*$ au-dessus de la cote $y$.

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

:::

## Le moment statique

Le moment statique de la partie $A^*$ au-dessus de la cote $y$ se calcule avec son aire et la cote de son centre de gravité $y_{G^*}$ :

$$\mu(y) = \int_{A^*} y'\,dS = A^* \times y_{G^*}$$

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

::: demonstration

**Données.** Rectangle $b \times h$ ; $I_{Gz} = b\,h^3 / 12$ ; $\mu(y) = \dfrac{b}{2}\left(\dfrac{h^2}{4} - y^2\right)$ ; $b(y) = b$ constant.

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

:::

![Répartition exacte de la contrainte tangentielle dans une section rectangulaire b × h : parabole nulle en haut et en bas (y = ± h/2), maximale au centre où τmax = 1,5 T/S, soit 1,5 fois la contrainte moyenne T/S du fil 1](img/jou-rectangle.svg)

## Le profil en I : l'âme porte l'effort tranchant

Dans un IPE ou un HEA, la largeur $b(y)$ chute de $b$ (semelle) à $t_w$ (âme). Dans l'âme, $b(y) = t_w$ est petit : $\tau$ y est grande. Dans les semelles, $b(y) = b$ est grand : $\tau$ verticale y est presque nulle. L'âme reprend presque tout l'effort tranchant, d'où l'approximation :

$$\tau_{\text{âme}} \approx \frac{T}{h_w\,t_w}$$

**Ce que cela représente.**

- **Données.** IPE 180 : hauteur d'âme entre semelles $h_w = h - 2\,t_f = 180 - 2 \times 8 = 164$ mm, épaisseur $t_w = 5{,}3$ mm ; $T = 4\,905$ N.
- **Méthode.** On divise par l'aire de l'âme seule :

  $$\tau_{\text{âme}} \approx \frac{T}{h_w\,t_w} = \frac{4\,905}{164 \times 5{,}3} \approx 5{,}64 \text{ MPa}$$

- **Résultat.** Jourawski donne $\tau_{\max} \approx 5{,}65$ MPa en $G$ (exemple travaillé) : l'écart est inférieur à 0,2 %.
- **Interprétation.** Pour un profil en I, on retient « l'âme porte $T$ » ; les semelles portent le moment fléchissant.

## Le flux de cisaillement

Dans une poutre **reconstituée soudée** (semelles et âme découpées dans des tôles), la semelle tend à glisser sur l'âme. Par millimètre de longueur, l'effort de glissement à la jonction est le **flux de cisaillement** $q$ (en N/mm) :

$$q = \tau \times b = \frac{T\,\mu}{I_{Gz}}$$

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

**Étape 6, la comparaison avec σ.** À l'encastrement, $|M_{fz}| = F\,L = 4\,905 \times 2\,000 = 9\,810\,000$ N·mm ; le cours sur les [contraintes en flexion](contraintes-flexion.md) a pris $W_{el} = 146{,}3$ cm³ $= 146\,300$ mm³ :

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

> **Piège classique** : prendre la contrainte moyenne $T / S$ comme contrainte maximale. Dans un rectangle, le maximum vaut $1{,}5\,T / S$ : on se trompe de 50 % du côté dangereux. Dans un IPE, $T / S$ divise par toute l'aire alors que seule l'âme travaille.

> **Piège n°2** : se tromper de largeur $b(y)$. À la jonction âme-semelle, $\mu$ est la même des deux côtés, mais $b$ passe de $t_w$ à $b$ : $\tau$ saute de 4,40 à 0,26 MPa dans l'IPE 180. Dans l'âme, on divise toujours par $t_w$.

> **Piège n°3** : additionner $\tau_{\max}$ et $\sigma_{\max}$, ou les comparer au même point. $\sigma$ est maximale aux fibres extrêmes, où $\tau = 0$ ; $\tau$ est maximale en $G$, où $\sigma = 0$. Pour combiner les deux en un point, on attend le cercle de Mohr et les critères du fil 3.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Section rectangulaire 40 × 120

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

$$I_{Gz} = \frac{b\,h^3}{12} = \frac{40 \times 120^3}{12} = 5\,760\,000 \text{ mm}^4$$

**Étape 2, la fonction τ(y).**

:::: calcul Contrainte tangentielle dans le rectangle 40 × 120
- [3] Moment statique de la partie au-dessus de $y$, avec $h/2 = 60$ mm :

  $$\mu(y) = \frac{b}{2}\left(\frac{h^2}{4} - y^2\right) = 20\,(3\,600 - y^2)$$

- [3] La largeur est constante, $b(y) = 40$ mm ; la formule de Jourawski donne :

  $$\tau(y) = \frac{T\,\mu(y)}{b\,I_{Gz}} = \frac{20\,000 \times 20\,(3\,600 - y^2)}{40 \times 5\,760\,000}$$

- [4] On calcule le coefficient, en simplifiant par $400\,000$ :

  $$\frac{20\,000 \times 20}{40 \times 5\,760\,000} = \frac{400\,000}{230\,400\,000} = \frac{1}{576} \approx 1{,}736 \times 10^{-3} \text{ MPa/mm}^2$$

- [4] En $y = 0$ : $\tau(0) = 3\,600 / 576 = 6{,}25$ MPa.
- [4] En $y = \pm 30$ mm, $y^2 = 900$ et $3\,600 - 900 = 2\,700$ :

  $$\tau(\pm 30) = \frac{2\,700}{576} \approx 4{,}69 \text{ MPa}$$

- [3] Contrôle avec la formule du rectangle, $S = 4\,800$ mm² :

  $$\tau_{\max} = \frac{3\,T}{2\,S} = \frac{3 \times 20\,000}{2 \times 4\,800} = 6{,}25 \text{ MPa}$$

- [1] Résultat :

  $$\tau(y) \approx 1{,}736 \times 10^{-3}\,(3\,600 - y^2) \text{ MPa}$$

::::

**Étape 3, la moyenne.** $T / S = 20\,000 / 4\,800 \approx 4{,}17$ MPa. Le rapport se calcule avec la valeur exacte de $T / S$ :

$$\frac{\tau(0)}{T / S} = \frac{6{,}25 \times 4\,800}{20\,000} = 1{,}5$$

**Conclusion.** $\mu(y) = 20\,(3\,600 - y^2)$ mm³ et $\tau(y) = (3\,600 - y^2) / 576$ MPa ; $\tau(0) = 6{,}25$ MPa, $\tau(\pm 30) \approx 4{,}69$ MPa et $T / S \approx 4{,}17$ MPa.

:::

```python run
SHEAR = 20_000.0   # N
WIDTH = 40.0       # mm
HEIGHT = 120.0     # mm

inertia = WIDTH * HEIGHT ** 3 / 12


def tau(y):
    """Jourawski in a rectangle, MPa (y in mm)."""
    mu = WIDTH / 2 * (HEIGHT ** 2 / 4 - y ** 2)
    return SHEAR * mu / (WIDTH * inertia)


print(f"I = {inertia:.0f} mm⁴")
coefficient = SHEAR / (2 * inertia)
print(f"coefficient = 1/{1 / coefficient:.0f} MPa/mm²")
for y in (0, 30, -30, 60):
    print(f"tau({y}) = {tau(y):.2f} MPa")
print(f"T/S = {SHEAR / (WIDTH * HEIGHT):.2f} MPa")
```

![Exercice 1, section rectangulaire 40 × 120 mm sous T = 20 kN : graphe exact de τ(y) = 6 T (h²/4 − y²) / (b h³), parabole nulle en y = ± 60 mm, 4,69 MPa en y = ± 30 mm, maximum 6,25 MPa en G ; la moyenne T/S = 4,17 MPa est en pointillé](img/jou-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** La parabole part de 0 en haut, monte à 6,25 MPa en $G$, redescend à 0 en bas.
- **Points violets.** À mi-hauteur de la demi-section, $y = \pm 30$ mm, il reste 4,69 MPa.
- **Pointillé orange.** La moyenne du fil 1, 4,17 MPa, sous-estime le maximum.
- **Interprétation.** Le maximum vaut exactement 1,5 fois la moyenne : c'est la règle du rectangle.

## Exercice 2 — Console courte très chargée

Une patte de fixation en acier S235, de section rectangulaire $b = 30$ mm et $h = 100$ mm, sort d'un bâti en console sur $L = 0{,}3$ m. Elle porte $F = 12$ kN à son bout. On prend $s = 3$ : $R_{pe} = 235 / 3 \approx 78{,}3$ MPa et $R_{pg} = 0{,}5 \times 235 / 3 \approx 39{,}2$ MPa.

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

  $$\sigma_{\max} = \frac{F\,L\,v}{I_{Gz}} = \frac{F\,L \times h/2}{b\,h^3/12} = \frac{6\,F\,L}{b\,h^2}$$

- [4] Application numérique :

  $$\sigma_{\max} = \frac{6 \times 12\,000 \times 300}{30 \times 100^2} = 72 \text{ MPa}$$

- [3] Contrainte tangentielle maximale, section rectangulaire :

  $$\tau_{\max} = \frac{3\,F}{2\,b\,h} = \frac{3 \times 12\,000}{2 \times 30 \times 100} = 6 \text{ MPa}$$

- [4] Quotient : diviser par $\sigma_{\max}$, c'est multiplier par son inverse :

  $$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{3\,F}{2\,b\,h} \times \frac{b\,h^2}{6\,F\,L}$$

- [4] On simplifie par $F$ et par $b$, non nuls :

  $$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{3\,h^2}{12\,h\,L}$$

- [4] On simplifie par $3\,h$ :

  $$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{h}{4\,L}$$

- [4] Taux de travail : $\sigma_{\max} / R_{pe} = 72 / 78{,}3 \approx 0{,}92$ et $\tau_{\max} / R_{pg} = 6 / 39{,}2 \approx 0{,}15$.
- [1] Résultat, pour $L / h = 3$ :

  $$\frac{\tau_{\max}}{\sigma_{\max}} = \frac{100}{4 \times 300} \approx 0{,}083$$

::::

**Conclusion.** $\sigma_{\max} = 72$ MPa $\leq 78{,}3$ MPa et $\tau_{\max} = 6$ MPa $\leq 39{,}2$ MPa ; le rapport vaut $h / (4\,L) \approx 8{,}3$ %.

:::

```python run
LOAD = 12_000.0    # N
WIDTH = 30.0       # mm
HEIGHT = 100.0     # mm
LENGTH = 300.0     # mm
YIELD = 235        # MPa
SAFETY = 3
R_PE = YIELD / SAFETY        # MPa
R_PG = 0.5 * YIELD / SAFETY  # MPa

sigma_max = 6 * LOAD * LENGTH / (WIDTH * HEIGHT ** 2)
tau_max = 3 * LOAD / (2 * WIDTH * HEIGHT)
print(f"sigma max = {sigma_max:.1f} MPa ; tau max = {tau_max:.1f} MPa")
print(f"rapport = {tau_max / sigma_max:.3f}")
print(f"taux : sigma {sigma_max / R_PE:.2f} ; tau {tau_max / R_PG:.2f}")
for slenderness in (1, 3, 5, 10):
    print(f"L/h = {slenderness} : {100 / (4 * slenderness):.2f} %")
```

![Exercice 2, rapport τmax / σmax = h / (4 L) pour une console rectangulaire chargée à son bout, en fonction de l'élancement L / h : 25 % pour L/h = 1, 8,33 % pour la console courte L/h = 3, 2,5 % pour L/h = 10 ; repère usuel : poutre longue au-delà de L/h = 5](img/jou-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** Le rapport décroît comme $1 / (L/h)$ : 25 % pour $L / h = 1$, 2,5 % pour $L / h = 10$.
- **Point rouge.** La patte de l'exercice, $L / h = 3$ : 8,33 %.
- **Zone orange.** En dessous de $L / h = 5$ (repère usuel), $\tau$ n'est plus négligeable.
- **Interprétation.** Plus la poutre est courte et haute, plus l'effort tranchant compte.

## Exercice 3 — Poutre en I soudée (exercice pivot : poutre reconstituée soudée)

Pour une mezzanine d'atelier, on fabrique une poutre en I en soudant trois tôles de S235 : deux semelles $150 \times 12$ mm et une âme $300 \times 8$ mm (hauteur de l'âme entre les semelles : 300 mm). Quatre cordons de soudure d'angle continus relient l'âme aux semelles. Dans la section la plus chargée, l'effort tranchant vaut $T = 60$ kN.

![Exercice 3, section de la poutre reconstituée soudée, à l'échelle : deux semelles 150 × 12 mm, une âme 300 × 8 mm, hauteur totale 324 mm ; quatre cordons de soudure d'angle relient l'âme aux semelles ; effort tranchant T = 60 kN vers le bas](img/jou-ex3-section.svg)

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

$$I_{Gz} = \frac{150 \times 324^3 - 142 \times 300^3}{12} = 105\,652\,800 \text{ mm}^4$$

**Étape 2, la contrainte dans l'âme et le flux.**

:::: calcul Jourawski et flux de cisaillement dans la poutre soudée
- [3] Moment statique d'une semelle : aire $b\,t_f = 150 \times 12 = 1\,800$ mm², centre à $h/2 - t_f/2 = 162 - 6 = 156$ mm de $G$ :

  $$\mu_{\text{sem}} = 1\,800 \times 156 = 280\,800 \text{ mm}^3$$

- [3] En $G$, on ajoute la demi-âme, d'aire $8 \times 150$ et de centre à 75 mm :

  $$\mu(0) = 280\,800 + 8 \times 150 \times 75 = 370\,800 \text{ mm}^3$$

- [4] Jourawski en $G$, avec $b(0) = t_w = 8$ mm :

  $$\tau_{\max} = \frac{T\,\mu(0)}{t_w\,I_{Gz}} = \frac{60\,000 \times 370\,800}{8 \times 105\,652\,800} \approx 26{,}3 \text{ MPa}$$

- [4] Approximation de l'âme :

  $$\frac{T}{h_w\,t_w} = \frac{60\,000}{300 \times 8} = 25 \text{ MPa}$$

- [3] À la jonction, côté âme : $\tau = T\,\mu_{\text{sem}} / (t_w\,I_{Gz}) = 60\,000 \times 280\,800 / (8 \times 105\,652\,800) \approx 19{,}9$ MPa.
- [3] Flux de cisaillement à la jonction, avec le moment statique de la semelle :

  $$q = \frac{T\,\mu_{\text{sem}}}{I_{Gz}} = \frac{60\,000 \times 280\,800}{105\,652\,800} \approx 159{,}5 \text{ N/mm}$$

- [4] 1 N/mm $= 1\,000$ N/m $= 1$ kN/m : les deux cordons reprennent 159,5 kN par mètre, chacun $q / 2 = 159{,}5 / 2 \approx 79{,}7$ kN/m.
- [4] Gorge : $q / (2\,a) \leq R_{pg}$ ; on multiplie par $a / R_{pg}$, positif :

  $$a \geq \frac{q}{2\,R_{pg}} = \frac{159{,}5}{2 \times 39{,}17} \approx 2{,}04 \text{ mm}$$

- [1] Résultat : $\tau_{\max} \approx 26{,}3$ MPa ; $q \approx 159{,}5$ N/mm ; $a \geq 2{,}04$ mm.

::::

**Étape 3, le choix de la gorge.** L'Eurocode 3 (NF EN 1993-1-8:2005, § 4.5.2 (2) ; § 6.5.2 dans la révision de 2024) indique qu'il convient de ne pas descendre sous 3 mm de gorge pour un cordon d'angle. Comme $2{,}04 < 3$, on retient $a = 3$ mm. Le calcul réglementaire des soudures est plus complet que ce modèle simplifié.

**Conclusion.** $I_{Gz} = 105\,652\,800$ mm⁴ ; $\tau_{\max} \approx 26{,}3$ MPa $\leq 39{,}2$ MPa ; les deux cordons d'une jonction reprennent $q \approx 159{,}5$ N/mm, soit 159,5 kN par mètre ; gorge $a = 3$ mm.

:::

```python run
SHEAR = 60_000.0     # N
FLANGE_B = 150.0     # mm
FLANGE_T = 12.0      # mm
WEB_H = 300.0        # mm
WEB_T = 8.0          # mm
YIELD = 235          # MPa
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
print(f"I = {inertia:.0f} mm⁴")
print(f"tau max = {tau_max:.1f} MPa ; approx = {SHEAR / (WEB_H * WEB_T):.1f}")
print(f"tau jonction = {tau_joint:.1f} MPa")
print(f"q = {flow:.1f} N/mm ; par cordon {flow / 2:.1f} N/mm")
print(f"gorge mini = {flow / (2 * R_PG):.2f} mm")
```

![Exercice 3, contrainte tangentielle exacte τ(y) dans la poutre soudée sous T = 60 kN : parabole dans l'âme, maximum 26,32 MPa en G, 19,93 MPa à la jonction âme-semelle, 1,06 MPa dans la semelle ; l'approximation T / (hw tw) = 25 MPa est en pointillé ; flux à la jonction q = 159,5 N/mm](img/jou-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** Dans l'âme, de 19,93 MPa à la jonction à 26,32 MPa en $G$.
- **Courbe violette.** Dans la semelle, $\tau$ verticale ne dépasse pas 1,06 MPa.
- **Pointillé orange.** L'approximation à 25 MPa sous-estime le maximum de 5 % seulement.
- **Interprétation.** Le flux $q = 159{,}5$ N/mm se lit à la jonction : c'est lui, et non $\tau_{\max}$, qui dimensionne les cordons.

**Décision : l'âme de 8 mm résiste à l'effort tranchant ($26{,}3 \leq 39{,}2$ MPa) ; quatre cordons continus de gorge $a = 3$ mm reprennent le glissement des semelles.**

# Ce qu'il faut retenir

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
| Section rectangulaire | $\tau_{\max} = 3\,T / (2\,S)$ | Exercice 1 |
| Profilé IPE ou HEA | $\tau \approx T / (h_w\,t_w)$ | Exemple travaillé |
| Savoir si $\tau$ compte | $\tau_{\max} / \sigma_{\max} = h / (4\,L)$ | Exercice 2 |
| Dimensionner des cordons de soudure | $q = T\,\mu / I_{Gz}$, $a \geq q / (2\,R_{pg})$ | Exercice 3 |

# Ressources et liens

- [ArcelorMittal, Orange Book : caractéristiques des poutrelles IPE (h, b, tw, tf, Iy)](https://orangebook.arcelormittal.com/fr/node/6)
- [British Steel, fiche technique des profilés IPE](https://www.britishsteel.co.uk/wp-content/uploads/2026/07/IPE-datasheet-21.07.26.pdf)
- [YouTube — formule de Jourawski, contrainte de cisaillement en flexion](https://www.youtube.com/results?search_query=formule+de+Jourawski+cisaillement+flexion)
- [YouTube — moment statique et contrainte tangentielle dans un profilé en I](https://www.youtube.com/results?search_query=moment+statique+contrainte+tangentielle+profil%C3%A9+I+RDM)
- [YouTube — flux de cisaillement et cordons de soudure d'une poutre reconstituée](https://www.youtube.com/results?search_query=flux+de+cisaillement+poutre+reconstitu%C3%A9e+soud%C3%A9e)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
