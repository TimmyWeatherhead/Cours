---
titre: Torsion des arbres circulaires
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, torsion, arbre, moment quadratique polaire, angle de torsion, contrainte tangentielle, puissance]
ordre: 6
resume: Un arbre qui transmet un couple se tord. Ses sections tournent les unes par rapport aux autres, la contrainte tangentielle grandit avec la distance au centre et vaut 16 Mt/(π d³) en surface. On dimensionne l'arbre en résistance (τ max ≤ Rpg) et en rigidité (angle de torsion limité), à partir de la puissance P = Mt ω.
---

> **Fil rouge 1 (bases de la RDM)** · **Vient de** : [cisaillement](cisaillement.md) (τ = G γ), [torseur de cohésion](torseur-cohesion.md) · outil maths : [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) (moment quadratique polaire) · **Sert à** : flexion et torsion des arbres (fil 3), critères de Tresca et von Mises (fil 3)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures » (torsion des arbres circulaires : contrainte tangentielle, angle de torsion, conditions de résistance et de rigidité) ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

# Ce que la notion représente

## Un arbre qui transmet un couple

Un moteur entraîne un réducteur, un réducteur entraîne le tambour d'un treuil : entre les deux, une pièce cylindrique tourne et transmet un couple. Cette pièce s'appelle un **arbre**.

On coupe l'arbre par une section droite et on écrit le [torseur de cohésion](torseur-cohesion.md) en son centre de gravité $G$. Un arbre est sollicité en **torsion simple** quand ce torseur se réduit au seul **moment de torsion** $M_t$, porté par l'axe $\vec{x}$ de l'arbre :

$$\{\mathcal{T}_{\text{coh}}\}_G = \left\{\begin{array}{cc} 0 & M_t \\ 0 & 0 \\ 0 & 0 \end{array}\right\}_{(G,\vec{x},\vec{y},\vec{z})}$$

Le moment de torsion s'exprime en N·m ou en N·mm ; on dit toujours laquelle.

::: facile
Un **arbre** est une pièce ronde qui tourne.
Il transmet un couple, par exemple du moteur au tambour.
On coupe l'arbre et on regarde l'intérieur.
Il ne reste qu'un moment autour de l'axe.
Ce moment s'appelle le **moment de torsion** $M_t$.
:::

## Ce que l'on observe quand on tord un arbre

On trace sur un arbre circulaire des génératrices (des droites parallèles à l'axe), puis on le tord. On observe trois faits, vérifiés par l'expérience pour un arbre de section circulaire, pleine ou creuse :

- chaque génératrice devient une **hélice**, inclinée d'un petit angle $\gamma$ ;
- chaque section droite reste un disque plan et **tourne** d'un bloc, sans se déformer ;
- l'angle dont tourne une section, $\varphi$, augmente proportionnellement à sa distance $x$ à l'encastrement.

![Arbre circulaire encastré à gauche et tordu par un moment M_t à droite : la génératrice droite devient une hélice inclinée de l'angle γ ; en vue de bout, le rayon OB de la section d'extrémité tourne de l'angle φ et devient OB', la section reste un disque plan](img/trs-observation.svg)

::: facile
On dessine des traits droits sur l'arbre.
On tord l'arbre.
Les traits droits deviennent des **hélices**.
Chaque section tourne comme un disque rigide.
Plus on s'éloigne de l'encastrement, plus elle tourne.
:::

## Une contrainte qui grandit avec le rayon

Deux sections voisines tournent l'une par rapport à l'autre : la matière entre elles glisse, comme dans le [cisaillement](cisaillement.md). Le glissement est nul sur l'axe, qui ne bouge pas, et maximal sur la surface, qui se déplace le plus.

La **contrainte tangentielle** $\tau$ suit le glissement : elle est nulle au centre et maximale à la surface. Le cœur d'un arbre plein travaille donc peu, ce qui explique l'intérêt des arbres creux.

```mermaid
flowchart TB
    A["Couple transmis"] --> B["Moment de torsion Mt"]
    B --> C["Sections qui tournent :<br/>angle unitaire θ"]
    C --> D["Glissement γ = ρ θ"]
    D --> E["Contrainte τ = G ρ θ"]
    E --> F["τ max en surface :<br/>résistance"]
    C --> G["θ limité :<br/>rigidité"]
```

> **À retenir** : en torsion, la contrainte tangentielle est **nulle au centre et maximale à la surface** ; on dimensionne un arbre avec deux conditions, la **résistance** (τ max ≤ Rpg) et la **rigidité** (θ ≤ θ lim).

::: facile
La matière glisse entre 2 sections voisines.
Au centre, rien ne glisse : τ = 0.
À la surface, tout glisse le plus : τ est maximal.
Le centre d'un arbre plein travaille peu.
:::

## Résister et rester rigide

Un arbre de transmission doit d'abord **résister** : la contrainte maximale ne doit pas dépasser la résistance pratique au glissement $R_{pg}$. Il doit aussi rester **rigide** : un arbre trop souple se tord trop, ce qui donne des à-coups et des vibrations dans la transmission.

Le bureau d'études vérifie toujours les deux conditions et garde le plus grand des deux diamètres trouvés.

::: facile
1re condition : l'arbre résiste sans casser.
2e condition : l'arbre reste presque droit, il se tord peu.
On calcule un diamètre pour chaque condition.
On garde le plus gros des 2.
:::

# Les formules

## L'angle de torsion unitaire

La section située à la distance $x$ de l'encastrement tourne de l'angle $\varphi$, proportionnel à $x$. L'**angle de torsion unitaire** $\theta$ est le coefficient de cette proportionnalité : l'angle de rotation par unité de longueur. Si la section d'extrémité d'un arbre de longueur $L$ tourne de $\varphi$ par rapport à l'autre extrémité :

$$\theta = \frac{\varphi}{L}$$

**Ce que cela représente.**

- **Données.** Un arbre de longueur $L = 1{,}2$ m dont l'extrémité tourne de $\varphi = 0{,}24°$ par rapport à l'autre.
- **Méthode.** On divise l'angle, en degrés, par la longueur, en mètres : $\theta = \varphi / L = 0{,}24 / 1{,}2$.
- **Résultat.** $\theta = 0{,}2$ °/m, soit $\theta \approx 3{,}5 \times 10^{-6}$ rad/mm.
- **Interprétation.** Pour un arbre et un moment donnés, $\theta$ ne dépend pas de la longueur : c'est lui que l'on compare à une valeur limite.

L'angle $\theta$ s'exprime en rad/m ou en rad/mm dans les calculs, et en °/m dans les cahiers des charges. Pour passer de rad/mm à °/m, on multiplie par $180/\pi$ puis par 1 000.

## Le glissement et la contrainte tangentielle

Dans la section située à la distance $x$, un point à la distance $\rho$ du centre se déplace de l'arc $\rho\,\varphi$. Sur la longueur $x$, la génératrice s'incline donc d'un petit angle (en radians, $\tan\gamma \approx \gamma$) : $\gamma = \rho\,\varphi / x$, et $\varphi / x = \theta$. On obtient le glissement, puis la contrainte par la [loi de Hooke en glissement](cisaillement.md) $\tau = G\,\gamma$ :

$$\gamma = \rho\,\theta \qquad \tau = G\,\rho\,\theta$$

**Ce que cela représente.**

- **Données.** Arbre plein en acier S235, $G = 80\,800$ MPa, de diamètre 40 mm, tordu de $\theta = 2{,}415 \times 10^{-5}$ rad/mm.
- **Méthode.** À la surface, $\rho = R = 20$ mm : $\tau = G\,R\,\theta = 80\,800 \times 20 \times 2{,}415 \times 10^{-5}$.
- **Résultat.** $\tau = 39{,}0$ MPa en surface, $19{,}5$ MPa à mi-rayon, $\tau = 0$ au centre.
- **Interprétation.** La contrainte est une fonction linéaire de $\rho$ : le dessin de sa répartition est un triangle.

![Répartition de la contrainte tangentielle dans la section d'un arbre plein (d = 40 mm) soumis à M_t = 490,5 N·m : les flèches τ tournent dans le sens de M_t, perpendiculaires au rayon et proportionnelles à ρ, nulles au centre G ; le graphe exact τ = G ρ θ est une droite de 0 au centre à 39,0 MPa en surface (ρ = 20 mm)](img/trs-repartition.svg)

## La relation entre le moment et l'angle

On additionne les petits moments des contraintes sur toute la section. On obtient la relation fondamentale de la torsion :

$$M_t = G\,\theta\,I_0 \qquad \text{avec} \qquad I_0 = \int_S \rho^2 \, dS$$

**Ce que cela représente.**

- **Données.** Le moment $M_t$, le module de Coulomb $G$ et la section, résumée par son moment quadratique polaire $I_0$ (en mm⁴).
- **Méthode.** On isole l'angle : $\theta = M_t / (G\,I_0)$.
- **Résultat.** Pour $M_t = 490\,500$ N·mm, $G = 80\,800$ MPa et $I_0 = 251\,327$ mm⁴, on trouve $\theta \approx 2{,}415 \times 10^{-5}$ rad/mm.
- **Interprétation.** Le produit $G\,I_0$ est la **rigidité de torsion** : plus il est grand, moins l'arbre se tord.

::: demonstration

**Données.** Section droite d'un arbre circulaire ; en chaque point, à la distance $\rho$ du centre, la contrainte $\tau = G\,\rho\,\theta$ est perpendiculaire au rayon.

**On cherche.** Le lien entre $M_t$ et $\theta$.

**Raisonnement.** Démonstration directe : le moment de torsion est la somme des moments, autour de l'axe, des petites forces $\tau\,dS$ ; on la calcule par une intégrale.

:::: calcul Moment de torsion à partir de la contrainte
- [3] Sur une petite surface $dS$, la contrainte exerce une petite force tangentielle :

  $$dF = \tau \, dS$$

- [4] Cette force est perpendiculaire au rayon : son bras de levier autour de l'axe est exactement $\rho$.
- [3] Son moment autour de l'axe vaut donc :

  $$dM_t = \rho \, \tau \, dS$$

- [3] On somme sur toute la section $S$, ce qui s'écrit avec une intégrale :

  $$M_t = \int_S \rho \, \tau \, dS$$

- [4] On remplace $\tau$ par son expression $\tau = G\,\rho\,\theta$ :

  $$M_t = \int_S \rho \, G \, \rho \, \theta \, dS$$

- [4] $G$ (même matériau partout) et $\theta$ (même rotation de la section) ne dépendent pas du point : par linéarité de l'intégrale, on les sort.
- [2] Il reste :

  $$M_t = G\,\theta \int_S \rho^2 \, dS$$

- [3] On nomme $I_0 = \int_S \rho^2 \, dS$ le moment quadratique polaire de la section, en mm⁴.
- [1] Résultat :

  $$M_t = G\,\theta\,I_0$$

::::

**Conclusion.** $M_t = G\,\theta\,I_0$, avec $M_t$ en N·mm, $G$ en MPa, $I_0$ en mm⁴ et $\theta$ en rad/mm.

:::

## Le moment quadratique polaire d'une section circulaire

Le moment quadratique polaire $I_0$ ne dépend que de la forme de la section. Pour un arbre plein (diamètre $d$), puis pour un arbre creux de diamètres $D$ (extérieur) et $d$ (intérieur) :

$$I_0 = \frac{\pi d^4}{32} \qquad I_0 = \frac{\pi \left(D^4 - d^4\right)}{32}$$

**Ce que cela représente.**

- **Données.** Arbre plein, $d = 40$ mm ; arbre creux, $D = 42$ mm et $d = 25$ mm.
- **Méthode.** On applique les formules : $I_0 = \pi \times 40^4 / 32$ et $I_0 = \pi \times (42^4 - 25^4) / 32$.
- **Résultat.** $I_0 \approx 251\,327$ mm⁴ pour l'arbre plein, $I_0 \approx 267\,141$ mm⁴ pour l'arbre creux.
- **Interprétation.** $d$ est à la puissance 4 : doubler le diamètre multiplie $I_0$ par 16. L'arbre creux, à peine plus gros, a un $I_0$ un peu plus grand avec 29 % de matière en moins.

![Calcul du moment quadratique polaire : section pleine de rayon R découpée en couronnes ; la couronne de rayon ρ et d'épaisseur dρ a pour aire dS = 2π ρ dρ ; section creuse de diamètres D et d : on n'intègre que de d/2 à D/2](img/trs-couronne.svg)

::: demonstration

**Données.** Section pleine de rayon $R = d/2$ ; section creuse entre les rayons $d/2$ et $D/2$.

**On cherche.** $I_0 = \int_S \rho^2 \, dS$.

**Raisonnement.** Démonstration directe : on découpe la section en couronnes fines, sur lesquelles $\rho$ est constant, puis on intègre de $0$ à $R$.

:::: calcul Moment quadratique polaire par intégration en couronnes
- [3] La couronne de rayon $\rho$ et d'épaisseur $d\rho$ a pour aire son périmètre fois son épaisseur :

  $$dS = 2\pi\rho \, d\rho$$

- [4] Tous les points de cette couronne sont à la même distance $\rho$ du centre : ils apportent tous $\rho^2$.
- [3] On remplace $dS$ dans l'intégrale, $\rho$ allant de $0$ à $R$ :

  $$I_0 = \int_0^R \rho^2 \times 2\pi\rho \, d\rho$$

- [4] On regroupe les puissances de $\rho$ et on sort la constante $2\pi$ :

  $$I_0 = 2\pi \int_0^R \rho^3 \, d\rho$$

- [4] Une primitive de $\rho \mapsto \rho^3$ est $\rho \mapsto \rho^4/4$.
- [2] On évalue entre $0$ et $R$ :

  $$I_0 = 2\pi \times \frac{R^4}{4} = \frac{\pi R^4}{2}$$

- [4] On remplace $R = d/2$, donc $R^4 = d^4/16$ :

  $$I_0 = \frac{\pi}{2} \times \frac{d^4}{16}$$

- [3] Pour une section creuse, seules les bornes changent : $\rho$ va de $d/2$ à $D/2$, avec la même primitive.

  $$I_0 = 2\pi \left[\frac{\rho^4}{4}\right]_{d/2}^{D/2}$$

- [4] On évalue aux deux bornes, puis on remplace $(D/2)^4 = D^4/16$ et $(d/2)^4 = d^4/16$ : c'est la différence des deux sections pleines.

  $$I_0 = \frac{\pi}{2} \times \frac{D^4 - d^4}{16}$$

- [1] Résultat :

  $$I_0 = \frac{\pi d^4}{32} \qquad I_0 = \frac{\pi \left(D^4 - d^4\right)}{32}$$

::::

**Conclusion.** $I_0 = \pi d^4/32$ pour un arbre plein et $I_0 = \pi (D^4 - d^4)/32$ pour un arbre creux, en mm⁴.

:::

## La contrainte maximale

On élimine $\theta$ entre $\tau = G\,\rho\,\theta$ et $M_t = G\,\theta\,I_0$. La contrainte est maximale à la surface, en $\rho = R$ :

$$\tau_{\max} = \frac{M_t \, R}{I_0}$$

Pour un arbre plein, $R = d/2$ et $I_0 = \pi d^4/32$ donnent :

$$\tau_{\max} = \frac{16 \, M_t}{\pi d^3}$$

:::: calcul Contrainte maximale d'un arbre plein
- [3] On isole l'angle unitaire dans $M_t = G\,\theta\,I_0$ en divisant par $G\,I_0$, non nul :

  $$\theta = \frac{M_t}{G\,I_0}$$

- [3] On remplace $\theta$ dans $\tau = G\,\rho\,\theta$ :

  $$\tau = G\,\rho \times \frac{M_t}{G\,I_0}$$

- [4] $G$ est en haut et en bas : on simplifie par $G$.
- [2] Il reste $\tau = M_t\,\rho / I_0$, fonction croissante de $\rho$ car $M_t / I_0 > 0$ : elle est maximale pour le plus grand rayon $\rho = R$ :

  $$\tau_{\max} = \frac{M_t\,R}{I_0}$$

- [4] Arbre plein : on remplace $R = d/2$ et $I_0 = \pi d^4/32$ ; diviser par une fraction, c'est multiplier par son inverse :

  $$\tau_{\max} = M_t \times \frac{d}{2} \times \frac{32}{\pi d^4}$$

- [4] On simplifie $32/2 = 16$ et $d/d^4 = 1/d^3$.
- [1] Résultat :

  $$\tau_{\max} = \frac{16 \, M_t}{\pi d^3}$$

::::

**Ce que cela représente.**

- **Données.** $M_t = 490\,500$ N·mm, arbre plein, $d = 40$ mm.
- **Méthode.** $\tau_{\max} = 16\,M_t / (\pi d^3) = 16 \times 490\,500 / (\pi \times 40^3)$.
- **Résultat.** $\tau_{\max} \approx 39{,}0$ MPa.
- **Interprétation.** $d$ est au cube : un diamètre 2 fois plus grand divise la contrainte par 8.

## Les conditions de résistance et de rigidité

La **condition de résistance** compare la contrainte maximale à la résistance pratique au glissement. Pour l'acier S235, $R_{eg} \approx 0{,}5\,R_e = 117{,}5$ MPa ; avec le coefficient de sécurité $s = 3$, choix pédagogique pour un appareil de levage, $R_{pg} = 117{,}5 / 3 \approx 39{,}2$ MPa :

$$\tau_{\max} \leq R_{pg}$$

La **condition de rigidité** limite l'angle de torsion unitaire. Une valeur usuelle de bureau d'études pour les arbres de transmission est de l'ordre de 0,25 °/m ; le cahier des charges peut en fixer une autre :

$$\theta \leq \theta_{\lim}$$

**Ce que cela représente.**

- **Données.** Arbre plein, $M_t$ connu, $R_{pg} \approx 39{,}2$ MPa, $\theta_{\lim} = 0{,}25$ °/m, soit $4{,}363 \times 10^{-6}$ rad/mm.
- **Méthode.** On isole $d$ dans chaque condition : $d \geq \sqrt[3]{16\,M_t / (\pi R_{pg})}$ et $d \geq \sqrt[4]{32\,M_t / (\pi G \theta_{\lim})}$.
- **Résultat.** Pour $M_t = 490\,500$ N·mm : $d \geq 40{,}0$ mm en résistance, $d \geq 61{,}4$ mm en rigidité.
- **Interprétation.** La plus grande des deux valeurs l'emporte ; pour un arbre long, c'est souvent la rigidité.

Voici comment on isole $d$ dans chacune des deux conditions.

:::: calcul Isoler le diamètre dans les deux conditions
- [3] Résistance : on remplace $\tau_{\max}$ par son expression pour un arbre plein :

  $$\frac{16\,M_t}{\pi d^3} \leq R_{pg}$$

- [4] On multiplie par $d^3$, puis on divise par $R_{pg}$, tous deux positifs : le sens de l'inégalité ne change pas.

  $$d^3 \geq \frac{16\,M_t}{\pi R_{pg}}$$

- [4] La racine cubique est croissante : on l'applique aux deux membres.
- [3] Rigidité : on remplace $\theta = M_t / (G\,I_0)$ avec $I_0 = \pi d^4/32$ :

  $$\frac{32\,M_t}{G\,\pi d^4} \leq \theta_{\lim}$$

- [4] On multiplie par $d^4$, puis on divise par $G\,\theta_{\lim}$, positifs, et l'on prend la racine quatrième, croissante sur les nombres positifs.
- [1] Résultat :

  $$d \geq \sqrt[3]{\frac{16\,M_t}{\pi R_{pg}}} \qquad d \geq \sqrt[4]{\frac{32\,M_t}{\pi G \theta_{\lim}}}$$

::::

## La puissance transmise

Un arbre qui tourne à la fréquence de rotation $N$ (en tr/min) en transmettant le moment $M_t$ transmet la puissance :

$$P = M_t \, \omega \qquad \omega = \frac{2\pi N}{60}$$

**Ce que cela représente.**

- **Données.** Moteur de $P = 1\,500$ W à $N = 1\,450$ tr/min.
- **Méthode.** $\omega = 2\pi \times 1\,450 / 60 \approx 151{,}8$ rad/s, puis $M_t = P / \omega = 1\,500 / 151{,}8$.
- **Résultat.** $M_t \approx 9{,}88$ N·m.
- **Interprétation.** À puissance égale, un arbre lent transmet un grand couple : l'arbre de sortie d'un réducteur est plus gros que l'arbre du moteur.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $M_t$ | moment de torsion (N·m ou N·mm) | 490,5 N·m sur l'arbre du tambour |
| $\varphi$ | angle de rotation d'une section (rad ou °) | 0,234° sur l'arbre de 1,2 m de l'exercice 3 |
| $\theta$ | angle de torsion unitaire (rad/mm ou °/m) | 0,195 °/m pour l'arbre de 60 mm de l'exercice 3 |
| $\gamma$ | glissement, $\gamma = \rho\,\theta$ (rad) | inclinaison d'une génératrice |
| $\tau$ | contrainte tangentielle (MPa) | 39,0 MPa en surface d'un arbre de 40 mm |
| $G$ | module de Coulomb (MPa) | 80 800 MPa pour l'acier |
| $I_0$ | moment quadratique polaire (mm⁴) | $\pi d^4/32 \approx 251\,327$ mm⁴ pour 40 mm |
| $R_{pg}$ | résistance pratique au glissement (MPa) | 39,2 MPa, S235 avec $s = 3$ |
| $P$, $\omega$, $N$ | puissance (W), vitesse angulaire (rad/s), fréquence de rotation (tr/min) | moteur de 1,5 kW à 1 450 tr/min |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Cisaillement :<br/>τ = G γ"] --> T["Torsion des arbres"]
    B["Torseur de cohésion :<br/>Mt seul"] --> T
    C["Calcul intégral :<br/>I0 = ∫ ρ² dS"] --> T
    T --> D["Flexion et torsion<br/>des arbres (fil 3)"]
    T --> E["Tresca, von Mises<br/>(fil 3)"]
```

La torsion réunit trois outils déjà vus :

- le [torseur de cohésion](torseur-cohesion.md) dit quand une section est en torsion simple, avec le seul moment $M_t$ ;
- le [cisaillement](cisaillement.md) donne la loi $\tau = G\,\gamma$ et la résistance pratique $R_{pg}$ ;
- le [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) donne $I_0$ par intégration en couronnes.

Dans le fil 3, un arbre réel est à la fois fléchi et tordu : on combine alors la contrainte de torsion avec celle de flexion, grâce aux critères de Tresca et de von Mises.

# Exemple travaillé

**Le palan de la potence d'atelier soulève la charge maximale, $F = 4\,905$ N, enroulée sur un tambour de rayon 100 mm. L'arbre du tambour est plein, en acier S235, avec $s = 3$. Choisir son diamètre en résistance, puis vérifier sa rigidité avec $\theta_{\lim} = 0{,}25$ °/m.**

![Le treuil du palan : le câble s'enroule sur un tambour de rayon 100 mm et porte F = 4 905 N, d'où un moment de torsion M_t = 490,5 N·m sur l'arbre ; en vue de côté, l'arbre du tambour entre deux paliers, entraîné par le réducteur](img/trs-treuil.svg)

**Étape 1, le moment de torsion.** La charge agit au rayon du tambour, $r = 100$ mm $= 0{,}1$ m : son moment autour de l'axe est la force fois le bras de levier.

$$M_t = F \times r = 4\,905 \times 0{,}1 = 490{,}5 \text{ N·m}$$

Soit $M_t = 490\,500$ N·mm pour les calculs en N, mm et MPa.

**Étape 2, la résistance pratique.** $R_{eg} \approx 0{,}5\,R_e = 0{,}5 \times 235 = 117{,}5$ MPa, d'où :

$$R_{pg} = \frac{R_{eg}}{s} = \frac{117{,}5}{3} \approx 39{,}17 \text{ MPa}$$

On garde 39,17 MPa dans les calculs et l'on écrit 39,2 MPa dans les résultats.

**Étape 3, le diamètre en résistance.** On écrit $16\,M_t/(\pi d^3) \leq R_{pg}$ et on isole $d$, comme dans « Les conditions de résistance et de rigidité » :

$$d \geq \sqrt[3]{\frac{16 \times 490\,500}{\pi \times 39{,}17}} \approx 39{,}95 \text{ mm}$$

On choisit le diamètre usuel juste au-dessus, $d = 40$ mm. Alors $\tau_{\max} = 16 \times 490\,500/(\pi \times 40^3) \approx 39{,}0$ MPa, juste sous $R_{pg}$.

**Étape 4, l'angle de torsion.** Avec $I_0 = \pi \times 40^4/32 \approx 251\,327$ mm⁴ :

$$\theta = \frac{M_t}{G\,I_0} = \frac{490\,500}{80\,800 \times 251\,327} \approx 2{,}415 \times 10^{-5} \text{ rad/mm}$$

On convertit en °/m : $\theta = 2{,}415 \times 10^{-5} \times 180/\pi \times 1\,000 \approx 1{,}38$ °/m.

**Étape 5, la rigidité.** $1{,}38$ °/m dépasse nettement $0{,}25$ °/m : **la condition de rigidité n'est pas vérifiée** avec 40 mm. On isole $d$ dans $\theta \leq \theta_{\lim}$, avec $\theta_{\lim} = 4{,}363 \times 10^{-6}$ rad/mm :

$$d \geq \sqrt[4]{\frac{32 \times 490\,500}{\pi \times 80\,800 \times 4{,}363 \times 10^{-6}}} \approx 61{,}4 \text{ mm}$$

**Étape 6, le choix.** On retient le diamètre usuel $d = 65$ mm et l'on recalcule la contrainte :

$$\tau_{\max} = \frac{16 \times 490\,500}{\pi \times 65^3} \approx 9{,}1 \text{ MPa}$$

Puis l'angle unitaire, avec $I_0 = \pi \times 65^4/32 \approx 1\,752\,481$ mm⁴, converti en °/m :

$$\theta = \frac{490\,500}{80\,800 \times 1\,752\,481} \approx 3{,}464 \times 10^{-6} \text{ rad/mm} \approx 0{,}198 \text{ °/m}$$

Les deux conditions sont vérifiées ; la rigidité impose le diamètre.

![Arbre du tambour, M_t = 490,5 N·m, graphes exacts en fonction du diamètre d de 35 à 80 mm : à gauche τ max = 16 M_t/(π d³), qui coupe Rpg = 39,2 MPa vers d = 40 mm ; 39,0 MPa pour d = 40 mm, 9,1 MPa pour d = 65 mm ; à droite θ en °/m, qui coupe θ lim = 0,25 °/m en d = 61,4 mm ; 1,38 °/m pour d = 40 mm, 0,198 °/m pour d = 65 mm](img/trs-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** $\tau_{\max}$ décroît comme $1/d^3$ ; elle passe sous $R_{pg}$ à partir de 40 mm.
- **Courbe violette.** $\theta$ décroît comme $1/d^4$ ; elle ne passe sous 0,25 °/m qu'à partir de 61,4 mm.
- **Points orange.** À 40 mm, la résistance tient mais $\theta = 1{,}38$ °/m ; à 65 mm, tout est vérifié.
- **Interprétation.** La rigidité est la condition la plus sévère : elle impose 65 mm au lieu de 40 mm.

Remarque de bureau d'études : l'arbre d'un tambour de treuil est court et la limite de 0,25 °/m vise surtout les longs arbres de transmission. Le cahier des charges peut accepter une limite plus large pour ce cas ; le calcul reste le même.

# Pièges classiques

> **Piège classique** : mélanger les unités. $M_t$ est souvent donné en N·m, mais la formule $\tau_{\max} = 16\,M_t/(\pi d^3)$ avec $d$ en mm demande $M_t$ en N·mm : on multiplie par 1 000. Oublier ce facteur donne une contrainte 1 000 fois trop petite.

> **Piège n°2** : utiliser $\theta$ en degrés dans $M_t = G\,\theta\,I_0$. Cette relation demande $\theta$ en radians par unité de longueur (rad/mm avec des mm). On convertit en °/m seulement à la fin, pour comparer à $\theta_{\lim}$.

> **Piège n°3** : ne vérifier que la résistance. Un arbre qui ne casse pas peut se tordre beaucoup trop. On calcule toujours les deux diamètres, résistance et rigidité, et l'on retient le plus grand.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le moteur du palan

Le moteur du palan fournit $P = 1{,}5$ kW à $N = 1\,450$ tr/min. Son arbre est plein, en acier S235, avec $R_{pg} \approx 39{,}2$ MPa.

1. Calculer la vitesse angulaire et le moment de torsion $M_t$ (le couple) sur l'arbre moteur.
2. En déduire le diamètre minimal en résistance, puis choisir un diamètre usuel parmi 10, 12, 15, 17 et 20 mm.
3. Comment varie $M_t$ si la même puissance est transmise à une autre vitesse ?

**Solution**

1. **Moment de torsion.** $\omega = 2\pi \times 1\,450/60 \approx 151{,}8$ rad/s, puis $M_t = P/\omega = 1\,500/151{,}8 \approx 9{,}88$ N·m.
2. **Diamètre.** $d \geq \sqrt[3]{16 \times 9\,879/(\pi \times 39{,}17)} \approx 10{,}9$ mm ; on choisit $d = 12$ mm, avec $\tau_{\max} \approx 29{,}1$ MPa.
3. **Autre vitesse.** À puissance constante, $M_t = 60\,P/(2\pi N)$ : le moment est inversement proportionnel à $N$. À 2 900 tr/min, il est divisé par 2 : 4,94 N·m.

::: demonstration

**Données.** $P = 1\,500$ W ; $N = 1\,450$ tr/min ; $R_{pg} = 117{,}5/3 \approx 39{,}17$ MPa ; arbre plein.

**On cherche.** Le moment de torsion $M_t$, le diamètre minimal $d$ et la loi $M_t(N)$.

**Raisonnement.** Démonstration directe : la relation $P = M_t\,\omega$ donne le moment, puis la condition de résistance donne le diamètre.

:::: calcul Couple et diamètre de l'arbre moteur
- [3] On convertit la fréquence de rotation en vitesse angulaire, 1 tour valant $2\pi$ rad et 1 minute 60 s :

  $$\omega = \frac{2\pi N}{60} = \frac{2\pi \times 1\,450}{60}$$

- [4] Application numérique : $\omega \approx 151{,}8$ rad/s.
- [3] On isole le moment dans $P = M_t\,\omega$ en divisant par $\omega$, non nul :

  $$M_t = \frac{P}{\omega} = \frac{1\,500}{151{,}8}$$

- [2] On trouve $M_t \approx 9{,}88$ N·m, soit 9 879 N·mm.
- [3] La condition de résistance s'écrit :

  $$\frac{16\,M_t}{\pi d^3} \leq R_{pg}$$

- [4] On multiplie par $d^3$ et on divise par $R_{pg}$, tous deux positifs : le sens de l'inégalité ne change pas.

  $$d^3 \geq \frac{16\,M_t}{\pi R_{pg}} = \frac{16 \times 9\,879}{\pi \times 39{,}17}$$

- [4] Le quotient vaut environ 1 285 mm³ ; la racine cubique est croissante, donc on peut l'appliquer aux deux membres.
- [2] Application numérique :

  $$d \geq \sqrt[3]{1\,285} \approx 10{,}9 \text{ mm}$$

- [3] On remplace $\omega = 2\pi N/60$ dans $M_t = P/\omega$ : à puissance constante, la fonction $M_t(N) = 60\,P / (2\pi N)$ est inversement proportionnelle à $N$.
- [1] Résultat :

  $$M_t \approx 9{,}88 \text{ N·m} \qquad d \geq 10{,}9 \text{ mm}$$

::::

On choisit $d = 12$ mm et l'on vérifie :

$$\tau_{\max} = \frac{16 \times 9\,879}{\pi \times 12^3} \approx 29{,}1 \text{ MPa}$$

**Conclusion.** Le moment de torsion vaut 9,88 N·m ; l'arbre moteur doit faire au moins 10,9 mm, on prend 12 mm, où $\tau_{\max} \approx 29{,}1$ MPa reste sous 39,2 MPa ; à puissance constante, $M_t$ est inversement proportionnel à $N$ (4,94 N·m à 2 900 tr/min).

:::

```python run
import math

power = 1500
speed = 1450
rpg = 0.5 * 235 / 3
omega = 2 * math.pi * speed / 60
torque = power / omega
d_min = (16 * torque * 1000 / (math.pi * rpg)) ** (1 / 3)
tau_12 = 16 * torque * 1000 / (math.pi * 12 ** 3)
print(f"omega = {omega:.1f} rad/s")
print(f"Mt = {torque:.2f} N·m")
print(f"d mini = {d_min:.1f} mm")
print(f"tau max pour 12 mm = {tau_12:.1f} MPa")
print(f"Mt à 2900 tr/min = {power / (2 * math.pi * 2900 / 60):.2f} N·m")
```

![Moment de torsion sur l'arbre moteur à puissance constante P = 1,5 kW, graphe exact M_t = 60 P/(2π N) pour N de 500 à 3 000 tr/min : hyperbole décroissante ; 9,88 N·m à 1 450 tr/min, 4,94 N·m à 2 900 tr/min](img/trs-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est une hyperbole : le moment de torsion diminue quand la vitesse augmente.
- **Points orange.** 9,88 N·m à 1 450 tr/min, 4,94 N·m à 2 900 tr/min : vitesse doublée, moment divisé par 2.
- **Interprétation.** Le réducteur, qui baisse la vitesse, augmente le couple : ses arbres lents sont plus gros.

## Exercice 2 — Arbre creux contre arbre plein

On remplace un arbre plein, dont le diamètre est $d_0$, par un arbre creux de même matériau, de diamètre extérieur $D$ et de diamètre intérieur $d = 0{,}6\,D$, qui supporte la même contrainte maximale sous le même moment $M_t$.

1. Exprimer $D$ en fonction de $d_0$.
2. Calculer le rapport des masses, à longueur égale, et le gain de masse.
3. Application : $d_0 = 40$ mm.

**Solution**

1. **Même résistance.** Il faut la même valeur de $I_0/R$. On trouve $D = d_0 / \sqrt[3]{1 - 0{,}6^4} \approx 1{,}047\,d_0$.
2. **Masses.** À longueur et matériau égaux, les masses sont dans le rapport des aires : $0{,}702$. L'arbre creux est environ **30 % plus léger**.
3. **Application.** $D \approx 41{,}9$ mm et $d \approx 25{,}1$ mm.

::: demonstration

**Données.** Arbre plein $d_0$ ; arbre creux $D$ et $d = k\,D$ avec $k = 0{,}6$ ; même $M_t$, même $\tau_{\max}$.

**On cherche.** $D$ en fonction de $d_0$ et le rapport des masses $m$.

**Raisonnement.** Démonstration directe : on égale les contraintes maximales des deux arbres, puis on compare leurs aires.

:::: calcul Arbre creux de même résistance
- [3] Pour l'arbre creux, $R = D/2$ et $I_0 = \pi (D^4 - k^4 D^4)/32$, donc :

  $$\tau_{\max} = \frac{M_t \times D/2}{\pi D^4 (1 - k^4)/32} = \frac{16\,M_t}{\pi D^3 (1 - k^4)}$$

- [4] On a simplifié par $D$ en haut et en bas, puis regroupé $32/2 = 16$.
- [3] On égale à la contrainte de l'arbre plein, $16\,M_t/(\pi d_0^3)$, et on simplifie par $16\,M_t/\pi$, non nul :

  $$\frac{1}{D^3 (1 - k^4)} = \frac{1}{d_0^3}$$

- [4] Deux nombres non nuls égaux ont des inverses égaux : on passe aux inverses.

  $$D^3 (1 - k^4) = d_0^3$$

- [4] Avec $k = 0{,}6$ : $k^4 = 0{,}1296$, donc $1 - k^4 = 0{,}8704$.
- [2] On isole $D$ par la racine cubique, croissante :

  $$D = \frac{d_0}{\sqrt[3]{0{,}8704}} \approx 1{,}047\,d_0$$

- [3] Les masses, à longueur et masse volumique égales, sont dans le rapport des aires :

  $$m = \frac{\pi (D^2 - d^2)/4}{\pi d_0^2/4} = \frac{D^2 (1 - k^2)}{d_0^2}$$

- [4] On remplace $D^2 = d_0^2 / (1 - k^4)^{2/3}$ : la fonction $m(k) = (1 - k^2)/(1 - k^4)^{2/3}$ ne dépend que de $k$.
- [4] Application numérique : $1 - k^2 = 0{,}64$ et $0{,}8704^{2/3} \approx 0{,}9116$.
- [1] Résultat :

  $$D \approx 1{,}047\,d_0 \qquad m = \frac{0{,}64}{0{,}9116} \approx 0{,}702$$

::::

Pour $d_0 = 40$ mm, on multiplie :

$$D \approx 1{,}047 \times 40 \approx 41{,}9 \text{ mm} \qquad d = 0{,}6 \times 41{,}9 \approx 25{,}1 \text{ mm}$$

**Conclusion.** $D \approx 1{,}047\,d_0$ ; l'arbre creux pèse 0,702 fois l'arbre plein, soit un gain de masse d'environ 30 % ; pour $d_0 = 40$ mm, $D \approx 41{,}9$ mm et $d \approx 25{,}1$ mm.

:::

```python run
k = 0.6
d0 = 40
ratio_d = (1 / (1 - k ** 4)) ** (1 / 3)
mass_ratio = ratio_d ** 2 * (1 - k ** 2)
print(f"D / d0 = {ratio_d:.3f}")
print(f"masse creux / masse plein = {mass_ratio:.3f}")
print(f"gain = {100 * (1 - mass_ratio):.0f} %")
print(f"D = {d0 * ratio_d:.1f} mm, d = {k * d0 * ratio_d:.1f} mm")
```

![Masse d'un arbre creux rapportée à celle de l'arbre plein qui a la même résistance, graphe exact m = (1 − k²)/(1 − k⁴)^(2/3) pour k = d/D de 0 à 0,9 : 1 pour k = 0, 0,702 pour k = 0,6 (gain de 30 %), 0,387 pour k = 0,9](img/trs-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe verte.** Elle part de 1 (arbre plein) et descend quand le trou grandit.
- **Points orange.** 0,702 pour $k = 0{,}6$ ; 0,387 pour $k = 0{,}9$, un tube mince.
- **Interprétation.** On enlève la matière du centre, qui travaille peu ; mais une paroi trop mince peut flamber ou se cabosser, d'où des valeurs de $k$ raisonnables.

## Exercice 3 — Arbre de transmission (exercice pivot : dimensionner un arbre en résistance et en rigidité)

Un moteur transmet $P = 11$ kW à $N = 300$ tr/min à un réducteur, par un arbre plein en acier S235 de longueur $L = 1{,}2$ m porté par deux paliers. On prend $s = 3$ ($R_{pg} \approx 39{,}2$ MPa), $G = 80\,800$ MPa et $\theta_{\lim} = 0{,}25$ °/m.

![Montage de l'exercice pivot : un moteur électrique de 11 kW à 300 tr/min, un accouplement, un arbre de transmission de 1,2 m porté par deux paliers, puis le réducteur ; l'arbre est tordu sur toute sa longueur](img/trs-montage.svg)

1. Calculer le moment de torsion.
2. Calculer le diamètre minimal en résistance, puis en rigidité.
3. Choisir un diamètre usuel (de 5 en 5 mm) et calculer l'angle de torsion total de l'arbre.

**Solution**

1. **Moment.** $\omega = 2\pi \times 300/60 = 10\pi \approx 31{,}42$ rad/s, puis $M_t = 11\,000/31{,}42 \approx 350{,}1$ N·m.
2. **Diamètres.** Résistance : $d \geq 35{,}7$ mm. Rigidité : $d \geq 56{,}4$ mm. La rigidité l'emporte.
3. **Choix.** $d = 60$ mm : $\tau_{\max} \approx 8{,}3$ MPa, $\theta \approx 0{,}195$ °/m, et l'angle total vaut $0{,}195 \times 1{,}2 \approx 0{,}234°$.

::: demonstration

**Données.** $P = 11\,000$ W ; $N = 300$ tr/min ; $L = 1\,200$ mm ; $R_{pg} \approx 39{,}17$ MPa ; $G = 80\,800$ MPa ; $\theta_{\lim} = 0{,}25$ °/m.

**On cherche.** $M_t$, les deux diamètres minimaux, le diamètre choisi et l'angle total $\varphi$.

**Raisonnement.** Démonstration directe : la puissance donne le moment, chaque condition donne un diamètre, et l'on garde le plus grand.

:::: calcul Dimensionnement de l'arbre de transmission
- [3] Vitesse angulaire, puis moment de torsion par $M_t = P/\omega$ :

  $$\omega = \frac{2\pi \times 300}{60} = 10\pi \approx 31{,}42 \text{ rad/s}$$

- [2] $M_t = 11\,000 / 31{,}42 \approx 350{,}1$ N·m, soit 350 141 N·mm.
- [3] Condition de résistance, isolée comme à l'exemple travaillé :

  $$d \geq \sqrt[3]{\frac{16 \times 350\,141}{\pi \times 39{,}17}} \approx 35{,}7 \text{ mm}$$

- [4] On convertit la limite de rigidité en rad/mm : $0{,}25 \times \pi/180 / 1\,000 \approx 4{,}363 \times 10^{-6}$ rad/mm.
- [3] Condition de rigidité, $M_t/(G\,\pi d^4/32) \leq \theta_{\lim}$, isolée en multipliant par $d^4$ et en divisant par $G\,\theta_{\lim}$, positifs :

  $$d \geq \sqrt[4]{\frac{32 \times 350\,141}{\pi \times 80\,800 \times 4{,}363 \times 10^{-6}}} \approx 56{,}4 \text{ mm}$$

- [4] Le diamètre usuel juste au-dessus de 56,4 mm est 60 mm ; on calcule $I_0 = \pi \times 60^4/32 \approx 1\,272\,345$ mm⁴.
- [3] Angle unitaire pour 60 mm :

  $$\theta = \frac{350\,141}{80\,800 \times 1\,272\,345} \approx 3{,}406 \times 10^{-6} \text{ rad/mm}$$

- [4] En °/m : $3{,}406 \times 10^{-6} \times 180/\pi \times 1\,000 \approx 0{,}195$ °/m ; la fonction $\varphi(x) = \theta\,x$ est linéaire, donc l'angle total est $\theta\,L$.
- [1] Résultat :

  $$d = 60 \text{ mm} \qquad \theta \approx 0{,}195 \text{ °/m} \qquad \varphi = 0{,}195 \times 1{,}2 \approx 0{,}234°$$

::::

On vérifie aussi la contrainte avec le diamètre choisi :

$$\tau_{\max} = \frac{16 \times 350\,141}{\pi \times 60^3} \approx 8{,}3 \text{ MPa}$$

**Conclusion.** $M_t \approx 350{,}1$ N·m ; il faut 35,7 mm en résistance et 56,4 mm en rigidité ; on choisit 60 mm, avec $\tau_{\max} \approx 8{,}3$ MPa, $\theta \approx 0{,}195$ °/m et un angle total de 0,234°.

:::

```python run
import math

power = 11000
speed = 300
length_m = 1.2
g_mod = 80800
rpg = 0.5 * 235 / 3
theta_lim = math.radians(0.25) / 1000
torque = power / (2 * math.pi * speed / 60) * 1000
d_res = (16 * torque / (math.pi * rpg)) ** (1 / 3)
d_rig = (32 * torque / (math.pi * g_mod * theta_lim)) ** 0.25
d = 60
theta = torque / (g_mod * math.pi * d ** 4 / 32)
theta_deg_m = math.degrees(theta) * 1000
print(f"Mt = {torque / 1000:.1f} N·m")
print(f"d résistance = {d_res:.1f} mm, d rigidité = {d_rig:.1f} mm")
print(f"tau max (60 mm) = {16 * torque / (math.pi * d ** 3):.1f} MPa")
print(f"theta = {theta_deg_m:.3f} °/m, angle total = {theta_deg_m * length_m:.3f}°")
```

![Arbre de transmission, M_t = 350,1 N·m, graphes exacts en fonction du diamètre d : à gauche τ max de 30 à 80 mm, qui coupe Rpg = 39,2 MPa en d = 35,7 mm ; 8,3 MPa pour d = 60 mm ; à droite θ en °/m de 40 à 80 mm, qui coupe θ lim = 0,25 °/m en d = 56,4 mm ; 0,195 °/m pour d = 60 mm](img/trs-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau de gauche.** La contrainte passe sous $R_{pg}$ dès 35,7 mm.
- **Panneau de droite.** L'angle unitaire ne passe sous 0,25 °/m qu'à partir de 56,4 mm.
- **Points orange.** À 60 mm, 8,3 MPa et 0,195 °/m : les deux conditions sont vérifiées.
- **Interprétation.** Sur un arbre long, la rigidité dimensionne ; l'arbre de 60 mm travaille à environ 21 % de $R_{pg}$.

**Décision : on retient un arbre plein, $d = 60$ mm ; son angle unitaire, 0,195 °/m, reste sous la limite de 0,25 °/m, et l'arbre se tord de 0,234° sur 1,2 m.**

# Ce qu'il faut retenir

- En torsion simple, le torseur de cohésion se réduit au moment de torsion $M_t$ ; les sections tournent sans se déformer.
- La contrainte est nulle au centre et maximale à la surface :
  - $\boldsymbol{\tau = G\,\rho\,\theta}$
- Relation fondamentale de la torsion :
  - $\boldsymbol{M_t = G\,\theta\,I_0}$
- Moment quadratique polaire, plein puis creux :
  - $\boldsymbol{I_0 = \pi d^4 / 32}$
  - $\boldsymbol{I_0 = \pi (D^4 - d^4) / 32}$
- Contrainte maximale d'un arbre plein :
  - $\boldsymbol{\tau_{\max} = 16\,M_t / (\pi d^3)}$
- Deux conditions, on garde le plus grand diamètre :
  - $\boldsymbol{\tau_{\max} \leq R_{pg}}$
  - $\boldsymbol{\theta \leq \theta_{\lim}}$
- Puissance transmise :
  - $\boldsymbol{P = M_t\,\omega}$
  - $\boldsymbol{\omega = 2\pi N / 60}$
- Un arbre creux de même résistance est plus léger : environ 30 % de moins quand le trou vaut 0,6 fois le diamètre extérieur.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le moment de torsion d'un moteur | $M_t = P/\omega$, $\omega = 2\pi N/60$ | Exercice 1 |
| Calculer la contrainte maximale | $\tau_{\max} = 16\,M_t/(\pi d^3)$ | Les formules |
| Calculer l'angle de torsion | $\theta = M_t/(G\,I_0)$, puis $\varphi = \theta\,L$ | Exercice 3 |
| Dimensionner en résistance | $d \geq \sqrt[3]{16\,M_t/(\pi R_{pg})}$ | Exemple travaillé |
| Dimensionner en rigidité | $d \geq \sqrt[4]{32\,M_t/(\pi G \theta_{\lim})}$ | Exemple travaillé |
| Alléger un arbre | arbre creux, $D^3(1 - k^4) = d_0^3$ | Exercice 2 |
| Convertir rad/mm en °/m | multiplier par $180/\pi$ puis par 1 000 | Les formules |

# Ressources et liens

- [YouTube — torsion des arbres circulaires, cours de RDM](https://www.youtube.com/results?search_query=torsion+arbre+circulaire+rdm+cours)
- [YouTube — dimensionnement d'un arbre en torsion, résistance et rigidité](https://www.youtube.com/results?search_query=dimensionnement+arbre+torsion+condition+rigidit%C3%A9)
- [YouTube — moment quadratique polaire d'un cercle](https://www.youtube.com/results?search_query=moment+quadratique+polaire+cercle+d%C3%A9monstration)
- [Bibm@th — calcul intégral](https://web.archive.org/web/20260809003037/https://www.bibmath.net/index.php)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
