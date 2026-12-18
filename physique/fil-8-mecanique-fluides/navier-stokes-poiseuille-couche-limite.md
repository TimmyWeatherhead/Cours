---
id: Timmy-PHY-MFL-NSTO-001
titre: Équations de Navier-Stokes, écoulements de Couette et de Poiseuille, couche limite
niveau: expert
classe: BAC+4
tags: [master, mécanique des fluides, Navier-Stokes, viscosité dynamique, Couette, Poiseuille, fuite par un jeu, couche limite, lubrification]
ordre: 5
resume: Les équations de Navier-Stokes écrivent le principe fondamental de la dynamique pour une particule de fluide newtonien incompressible, ρ Dv/Dt = − grad p + ρ g + μ Δv, avec div v = 0. Elles se résolvent à la main dans quelques cas : l'écoulement de Couette entre deux plaques, τ = μ U / h ; l'écoulement de Poiseuille dans un tube, Q = π R⁴ Δp / (8 μ L), qui démontre λ = 64 / Re ; la fuite par un jeu, en h³. Près d'une paroi, la viscosité n'agit que dans une couche limite d'épaisseur δ = 5 x / √Re_x.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [quantité de mouvement, pompe et réseau](quantite-mouvement-pompes-reseau.md) (BUT), [fluides réels et pertes de charge](pertes-de-charge-fluides-reels.md) (BUT) · outil maths : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), [intégrales](../../mathematiques/fil-1-linearite/integrales.md) · **Sert à** : la lubrification des guidages et des paliers, les fuites des composants hydrauliques, la simulation numérique des écoulements

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétence « Mobiliser les connaissances théoriques approfondies dans les domaines de la mécanique (fluides, solides) »)

# Ce que la notion représente

## La viscosité, un frottement entre couches

<!-- zone-niveau viscosite-cisaillement : BAC+2 → BAC+4 -->
::: niveau BAC+2
Dans le cours de BAC+2 de ce site sur les [pertes de charge](pertes-de-charge-fluides-reels.md), la viscosité était donnée par la viscosité cinématique $\nu$, en m²/s, et son effet sur toute une conduite par un seul coefficient, $\lambda$. Ce cours regarde ce qui se passe entre deux couches de fluide. Quand une couche glisse sur sa voisine, elle la tire par frottement. Cette force de frottement, divisée par la surface de contact, est une **contrainte de cisaillement** $\tau$, en pascals : comme une pression, c'est une force par mètre carré, mais parallèle à la surface au lieu de lui être perpendiculaire.

Newton a constaté que cette contrainte est proportionnelle à la rapidité avec laquelle la vitesse $u$ change quand on s'éloigne de la paroi, c'est-à-dire à la dérivée $\mathrm{d}u / \mathrm{d}y$, où $y$ est la distance à la paroi : $\tau = \mu \, \mathrm{d}u / \mathrm{d}y$. Le coefficient $\mu$ est la **viscosité dynamique**, en Pa·s ; on retrouve la viscosité cinématique du cours sur les pertes de charge par $\nu = \mu / \rho$.

Exemple du cours : un film d'huile de 0,1 mm sépare une paroi fixe d'une paroi qui glisse à 1 m/s. La vitesse passe de 0 à 1 m/s sur $10^{-4}$ m, donc $\mathrm{d}u / \mathrm{d}y = 1 / 10^{-4} = 10\,000$ s⁻¹. Avec $\mu \approx 0{,}040$ Pa·s, $\tau = 0{,}040 \times 10\,000 = 400$ Pa : chaque mètre carré de paroi est freiné par 400 N.
:::

::: niveau BAC+3
Dans le cours de BAC+3 de ce site sur la [quantité de mouvement](quantite-mouvement-pompes-reseau.md), l'action des parois sur le fluide était une seule force, tirée du bilan sur le volume de contrôle ; dans le cours de BAC+2 sur les [pertes de charge](pertes-de-charge-fluides-reels.md), l'effet du frottement sur toute une conduite était résumé par le coefficient $\lambda$. Ce cours descend à l'échelle du fluide. Entre deux couches qui glissent l'une sur l'autre, la viscosité crée une **contrainte de cisaillement** $\tau$ : une force tangentielle par unité de surface, en Pa.

La loi de Newton des fluides la relie au gradient de vitesse, c'est-à-dire à la dérivée de la vitesse $u$ par rapport à la distance $y$ à la paroi : $\tau = \mu \, \mathrm{d}u / \mathrm{d}y$. Le coefficient $\mu$ est la **viscosité dynamique**, en Pa·s ; la viscosité cinématique en découle, $\nu = \mu / \rho$.

Exemple du cours : dans un film d'huile de 0,1 mm entre une paroi fixe et une paroi qui glisse à 1 m/s, le gradient vaut $1 / 10^{-4} = 10\,000$ s⁻¹ et, avec $\mu \approx 0{,}040$ Pa·s, $\tau = 400$ Pa. Multipliée par la surface mouillée, cette contrainte donne la force de frottement de la paroi, que le bilan de quantité de mouvement traitait en bloc.
:::

::: niveau BAC+4
Le cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md) mesurait l'effet de la viscosité par un coefficient global, $\lambda$. Ce cours descend à l'échelle du fluide. Entre deux couches qui glissent l'une sur l'autre, la viscosité crée une **contrainte de cisaillement** $\tau$, proportionnelle au gradient de vitesse $\mathrm{d}u / \mathrm{d}y$ : c'est la loi de Newton des fluides, $\tau = \mu \, \mathrm{d}u / \mathrm{d}y$. Le coefficient $\mu$ est la **viscosité dynamique**, en Pa·s ; la viscosité cinématique en découle, $\nu = \mu / \rho$.
:::

Un fluide qui suit cette loi est dit **newtonien** : l'eau, l'air, les huiles minérales. Pour une huile ISO VG 46 à 40 °C, $\mu = 46 \times 10^{-6} \times 870 \approx 0{,}040$ Pa·s.

![Écoulement de Couette entre deux plaques : la plaque du bas est fixe, celle du haut glisse à la vitesse U ; le fluide colle aux deux parois, sa vitesse varie en ligne droite de 0 à U sur l'épaisseur h ; la contrainte de cisaillement τ = μ du/dy = μ U / h est la même partout ; pour une huile de viscosité 0,040 Pa·s, un film de 0,1 mm et 1 m/s, τ = 400 Pa](img/nvs-couette.svg)

::: facile
Dans un liquide, les couches glissent les unes sur les autres.
Ce glissement crée un frottement.
Plus le liquide est épais, plus ce frottement est fort.
:::

## Le principe fondamental de la dynamique pour un fluide

<!-- zone-niveau pfd-particule-fluide : BAC+2 → BAC+4 -->
::: niveau BAC+2
Dans le cours de BAC+1 de ce site sur la [dynamique du solide](../fil-2-mouvement/dynamique-solide.md), le principe fondamental de la dynamique s'écrit pour un solide : sa masse fois son accélération égale la somme des forces. Ici, on l'applique à une **particule de fluide**, un très petit volume de fluide que l'on suit dans son mouvement, et l'on compte les forces par mètre cube. Trois forces agissent sur elle :

- la **pression** : ce n'est pas sa valeur qui pousse la particule, mais sa différence entre deux faces opposées ; elle pousse des fortes vers les faibles pressions ;
- le **poids** ;
- la **viscosité**, qui freine une particule plus rapide que ses voisines et entraîne une particule plus lente.

Écrit ainsi, c'est l'**équation de Navier-Stokes**. Comme la vitesse dépend du point $(x, y, z)$ et de l'instant $t$, elle s'écrit avec les dérivées partielles du cours de BAC+2 de ce site sur les [fonctions de plusieurs variables](../../mathematiques/fil-1-linearite/fonctions-plusieurs-variables.md). On l'accompagne de la conservation de la masse : pour un fluide incompressible, ce qui entre dans chaque petit volume en ressort, comme la conservation du débit $Q = S_1 v_1 = S_2 v_2$ du cours de [débit et continuité](../fil-7-fluides/debit-continuite.md), écrite pour chaque petit cube de fluide. On la note $\mathrm{div} \, \vec v = 0$ ; l'opérateur divergence $\mathrm{div}$ n'est pas présenté dans les cours de BAC+2 de ce site : il est employé ici, en BAC+4.

Exemple du cours : dans le tube d'huile de Ø 16 mm et de 5 m, sous 1 bar, l'écoulement est établi. Chaque particule avance à vitesse constante : sa masse fois son accélération est nulle, et la différence de pression qui pousse un cylindre de fluide équilibre exactement le frottement sur sa surface latérale. Pour tout le tube, $10^5 \times \pi \times 0{,}008^2 \approx 20{,}1$ N de poussée équilibrent $80 \times 2\pi \times 0{,}008 \times 5 \approx 20{,}1$ N de frottement : la contrainte de cisaillement à la paroi vaut 80 Pa, soit 80 N de frottement par mètre carré de paroi, sur une surface latérale de $2\pi \times 0{,}008 \times 5 \approx 0{,}251$ m².
:::

::: niveau BAC+3
Le théorème de la [quantité de mouvement](quantite-mouvement-pompes-reseau.md), dans le cours de BAC+3 de ce site, fait le bilan d'un volume de contrôle entier : la somme des forces extérieures égale le débit de quantité de mouvement qui sort moins celui qui entre. L'équation de **Navier-Stokes** fait le même bilan pour chaque **particule de fluide**, c'est le [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md) : masse fois accélération égale la somme des forces, comptées par unité de volume.

- La **pression** agit par sa variation d'un point à l'autre, $-\overrightarrow{\mathrm{grad}} \, p$ : elle pousse des fortes vers les faibles pressions (le gradient est vu dans le cours de BAC+2 de ce site sur les [fonctions de plusieurs variables](../../mathematiques/fil-1-linearite/fonctions-plusieurs-variables.md)).
- Le **poids** vaut $\rho \, \vec g$ par unité de volume.
- La **viscosité** vaut $\mu \, \Delta \vec v$ : le laplacien $\Delta \vec v$ mesure de combien la vitesse d'une particule s'écarte de celle de ses voisines ; ce terme freine une particule plus rapide qu'elles. Le laplacien n'est pas présenté dans les cours de BAC+2 et de BAC+3 de ce site : il est employé ici, en BAC+4.

Avec la conservation de la masse, $\mathrm{div} \, \vec v = 0$, c'est-à-dire la conservation du débit écrite pour chaque petit volume, elle décrit tout écoulement d'un fluide newtonien incompressible.

Exemple du cours : dans le tube d'huile de Ø 16 mm et de 5 m, sous 1 bar, l'écoulement est établi ; l'accélération des particules est nulle et la pression équilibre la viscosité. Sur tout le tube, la poussée $10^5 \times \pi \times 0{,}008^2 \approx 20{,}1$ N égale le frottement à la paroi, où la contrainte de cisaillement vaut 80 Pa, $80 \times 2\pi \times 0{,}008 \times 5 \approx 20{,}1$ N : c'est un bilan de quantité de mouvement sans variation de vitesse.
:::

::: niveau BAC+4
Une particule de fluide obéit, comme un solide, au [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md) : sa masse fois son accélération égale la somme des forces. Par unité de volume, ces forces sont la pression, qui pousse des fortes vers les faibles pressions, le poids et la viscosité, qui freine une particule plus rapide que ses voisines. Écrit ainsi, c'est l'**équation de Navier-Stokes**. Avec la conservation de la masse, $\mathrm{div} \, \vec v = 0$, elle décrit tout écoulement d'un fluide newtonien incompressible.
:::

<!-- zone-niveau euler-reynolds : BAC+2 → BAC+4 -->
::: niveau BAC+2
Si l'on supprime la viscosité, $\mu = 0$, il reste le fluide parfait du cours de BAC+2 de ce site sur [Bernoulli](bernoulli-fluide-parfait.md) : l'équation de Navier-Stokes devient l'équation d'Euler. En la suivant le long d'une ligne de courant, en écoulement permanent, on retrouve la conservation de $p + \rho v^2 / 2 + \rho g z$ : le théorème de Bernoulli est un cas particulier de Navier-Stokes.

Le cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md) disait que le nombre de Reynolds compare l'inertie du fluide à sa viscosité. Navier-Stokes donne le sens précis de cette phrase : l'ordre de grandeur du terme d'inertie est $\rho v^2 / D$, celui du terme visqueux $\mu v / D^2$, et leur rapport vaut $\rho v D / \mu = v D / \nu = Re$. Pour l'huile du tube de Ø 16 mm à 4 m/s, avec $\nu = 46 \times 10^{-6}$ m²/s, $Re = 4 \times 0{,}016 / (46 \times 10^{-6}) \approx 1\,391$ : moins de 2 000, l'écoulement reste laminaire. Dans le jeu de 20 µm du piston de la presse (exercice 6), $Re \approx 0{,}29$ : la viscosité l'emporte de très loin.
:::

::: niveau BAC+3
Sans viscosité, $\mu = 0$, l'équation de Navier-Stokes devient l'équation d'Euler, celle du fluide parfait ; on en tire, le long d'une ligne de courant et en écoulement permanent, le théorème de [Bernoulli](bernoulli-fluide-parfait.md) du cours de BAC+2 de ce site. Le bilan de quantité de mouvement du cours de BAC+3 et le bilan d'énergie de Bernoulli sortent donc de la même équation.

Le nombre de Reynolds mesure le rapport entre le terme d'inertie, d'ordre de grandeur $\rho v^2 / D$, et le terme visqueux, d'ordre de grandeur $\mu v / D^2$ : $Re = \rho v D / \mu = v D / \nu$. Pour l'huile du tube de Ø 16 mm à 4 m/s, $Re \approx 1\,391$, encore laminaire ; dans le jeu de 20 µm du piston de la presse (exercice 6), $Re \approx 0{,}29$.
:::

::: niveau BAC+4
Sans viscosité, elle devient l'équation d'Euler, dont on tire le théorème de [Bernoulli](bernoulli-fluide-parfait.md). Le nombre de Reynolds mesure le rapport entre le terme d'inertie et le terme visqueux.
:::

![Les équations de Navier-Stokes sont le principe fondamental de la dynamique écrit pour une particule de fluide : masse fois accélération, ρ Dv/Dt, égale la somme des forces par unité de volume : la pression, − grad p, qui pousse des fortes vers les faibles pressions ; le poids, ρ g ; la viscosité, μ Δv, qui freine les particules plus rapides que leurs voisines ; avec la continuité, div v = 0, pour un fluide incompressible](img/nvs-bilan.svg)

```mermaid
flowchart TB
    NS["Navier-Stokes<br/>inertie = pression + poids + viscosité"] --> E["μ = 0<br/>Euler, puis Bernoulli"]
    NS --> C["Couette<br/>profil linéaire"]
    NS --> P["Poiseuille<br/>profil parabolique"]
    NS --> CL["Re grand<br/>couche limite"]
```

::: facile
Une goutte de liquide suit les lois de Newton.
La pression, le poids et le frottement la font accélérer.
Une seule équation réunit ces 3 forces.
:::

## La couche limite

<!-- zone-niveau couche-limite : BAC+2 → BAC+4 -->
::: niveau BAC+2
Dans une conduite, le cours de BAC+2 de ce site sur les [pertes de charge](pertes-de-charge-fluides-reels.md) montre une vitesse nulle à la paroi et maximale au centre. Le long d'une paroi baignée par un grand écoulement, par exemple une plaque plane dans un courant d'eau, le frottement ne se fait sentir que tout près de la paroi : au-delà, l'eau garde sa vitesse et se comporte presque comme le fluide parfait du cours de [Bernoulli](bernoulli-fluide-parfait.md). La couche mince où la vitesse passe de 0 à celle de l'écoulement s'appelle la **couche limite** ; cette notion n'est pas présentée dans les cours de BAC+2 de ce site, elle est étudiée ici, en BAC+4.

On repère le régime par un nombre de Reynolds construit non pas sur un diamètre, mais sur la distance $x$ au bord d'attaque de la plaque : $Re_x = U x / \nu$. Exemple du cours : de l'eau, $\nu = 10^{-6}$ m²/s, à 1 m/s ; à 0,2 m du bord, $Re_x = 1 \times 0{,}2 / 10^{-6} = 2 \times 10^5$, et la couche limite ne mesure que ≈ 2,24 mm. Elle s'épaissit à mesure qu'on s'éloigne du bord. Elle reste laminaire tant que $Re_x$ est inférieur à environ $5 \times 10^5$, soit ici jusque vers 0,5 m, puis devient turbulente. Les seuils de 2 000 et 4 000 du cours sur les conduites ne s'appliquent pas ici : la longueur de référence n'est pas la même.
:::

::: niveau BAC+3
À grand nombre de Reynolds, le terme visqueux de Navier-Stokes devient petit devant le terme d'inertie presque partout : loin des parois, le fluide se comporte comme le fluide parfait du cours de [Bernoulli](bernoulli-fluide-parfait.md) (BAC+2 sur ce site). Mais le fluide colle à la paroi : toute la variation de vitesse se concentre dans une couche mince, la **couche limite**, que les cours de BAC+2 et de BAC+3 de ce site ne présentent pas.

Son épaisseur croît avec la distance $x$ au bord d'attaque, et son régime se repère par $Re_x = U x / \nu$. Exemple du cours : pour de l'eau à 1 m/s, $\nu = 10^{-6}$ m²/s, à 0,2 m du bord, $Re_x = 2 \times 10^5$ et l'épaisseur vaut ≈ 2,24 mm. La couche reste laminaire jusque vers $Re_x \approx 5 \times 10^5$, soit vers 0,5 m ici, puis devient turbulente.
:::

::: niveau BAC+4
À grand nombre de Reynolds, la viscosité n'agit plus partout : loin des parois, le fluide se comporte presque comme un fluide parfait. Toute la variation de vitesse se concentre dans une couche mince collée à la paroi, la **couche limite**. Son épaisseur croît avec la distance au bord d'attaque ; elle reste laminaire puis devient turbulente.
:::

![Couche limite sur une plaque plane : loin de la plaque, le fluide garde sa vitesse U ; près de la paroi, il est freiné dans une couche mince dont l'épaisseur croît avec la distance x au bord d'attaque, δ = 5 x / √Re_x en régime laminaire ; vers Re_x = 5 × 10⁵, la couche limite devient turbulente et s'épaissit plus vite ; pour de l'eau à 1 m/s, à 0,2 m du bord, Re_x = 2 × 10⁵ et δ ≈ 2,24 mm](img/nvs-couche.svg)

> **À retenir** : Navier-Stokes n'a de solution exacte que dans des cas simples. Ces cas, Couette, Poiseuille, couche limite, sont justement ceux des guidages lubrifiés, des tubes et des jeux de l'atelier.

::: facile
Loin de la paroi, le liquide coule librement.
Tout près de la paroi, une couche mince est freinée.
Cette couche s'épaissit le long de la paroi.
:::

# Les formules

## La loi de Newton et l'écoulement de Couette

$$\tau = \mu \, \frac{\mathrm{d}u}{\mathrm{d}y} \qquad u(y) = U \, \frac{y}{h} \qquad \tau = \mu \, \frac{U}{h}$$

Entre une paroi fixe et une paroi qui glisse à la vitesse $U$, à la distance $h$, sans différence de pression, la vitesse varie en ligne droite : c'est l'**écoulement de Couette**. La contrainte est la même dans tout le film.

**Ce que cela représente.**

- **Données.** Un film d'huile de 0,1 mm, $\mu = 0{,}040$ Pa·s, entre une paroi fixe et une paroi qui glisse à 1 m/s.
- **Méthode.** Le profil est linéaire : $\mathrm{d}u / \mathrm{d}y = U / h$.
- **Résultat.** $\tau = 0{,}040 \times 1 / 10^{-4} = 400$ Pa, soit 400 N par mètre carré de surface glissante.
- **Interprétation.** La force de frottement visqueux est inversement proportionnelle à l'épaisseur du film : un film 2 fois plus mince freine 2 fois plus.

## Les équations de Navier-Stokes

Pour un fluide newtonien incompressible, de masse volumique $\rho$ et de viscosité $\mu$ constantes :

$$\mathrm{div} \, \vec v = 0 \qquad \rho \left(\frac{\partial \vec v}{\partial t} + \left(\vec v \cdot \overrightarrow{\mathrm{grad}}\right) \vec v\right) = -\overrightarrow{\mathrm{grad}} \, p + \rho \, \vec g + \mu \, \Delta \vec v$$

Le membre de gauche est l'accélération de la particule, $\rho \, \mathrm{D}\vec v / \mathrm{D}t$ ; à droite, les forces de pression, de pesanteur et de viscosité, par unité de volume.

**Ce que cela représente.**

- **Données.** L'huile du tube de Ø 16 mm du cours sur les pertes de charge, à 4 m/s, $\nu = 46 \times 10^{-6}$ m²/s.
- **Méthode.** On compare l'ordre de grandeur du terme d'inertie, $\rho v^2 / D$, à celui du terme visqueux, $\mu v / D^2$.
- **Résultat.** Leur rapport vaut $v D / \nu = Re \approx 1\,391$.
- **Interprétation.** Le nombre de Reynolds n'est pas une recette : c'est le rapport des deux termes de Navier-Stokes. Quand il est petit, la viscosité gagne et l'écoulement reste ordonné.

## L'écoulement de Poiseuille dans un tube

Dans un tube de rayon $R$ et de longueur $L$, en régime laminaire établi, sous la différence de pression $\Delta p$ :

$$u(r) = \frac{\Delta p}{4 \, \mu \, L} \left(R^2 - r^2\right) \qquad Q = \frac{\pi \, R^4 \, \Delta p}{8 \, \mu \, L} \qquad \tau_p = \frac{\Delta p \, R}{2 \, L}$$

**Ce que cela représente.**

- **Données.** Le tube d'huile de Ø 16 mm et 5 m, $\mu = 0{,}040$ Pa·s, sous $\Delta p = 1$ bar.
- **Méthode.** On applique la formule du débit, avec $R = 0{,}008$ m.
- **Résultat.** $Q = \pi \times 0{,}008^4 \times 10^5 / (8 \times 0{,}040 \times 5) \approx 8{,}04 \times 10^{-4}$ m³/s, soit ≈ 48,3 L/min et une vitesse moyenne de 4,0 m/s.
- **Interprétation.** Le débit varie comme $R^4$ : un tube de diamètre 2 fois plus petit débite 16 fois moins sous la même pression.

![Écoulement de Poiseuille dans une conduite circulaire de rayon R : la vitesse suit une parabole, u(r) = Δp (R² − r²) / (4 μ L), nulle à la paroi et maximale au centre, où elle vaut deux fois la vitesse moyenne ; la contrainte de cisaillement croît en ligne droite du centre, où elle est nulle, à la paroi, où elle vaut τ_p = Δp R / (2 L) ; le débit vaut Q = π R⁴ Δp / (8 μ L)](img/nvs-poiseuille.svg)

## La fuite par un jeu étroit

Entre deux parois fixes séparées d'un jeu $h$, petit devant la largeur $b$, sous la différence de pression $\Delta p$ sur la longueur $L$, le profil est aussi une parabole et le débit vaut :

$$Q = \frac{b \, h^3 \, \Delta p}{12 \, \mu \, L} \qquad b = \pi \, D \text{ pour un jeu annulaire}$$

**Ce que cela représente.**

- **Données.** Un jeu de 0,1 mm, large de 0,1 m et long de 10 mm, sous 10 bar, huile à $\mu = 0{,}040$ Pa·s.
- **Méthode.** On applique la formule en unités SI.
- **Résultat.** $Q = 0{,}1 \times (10^{-4})^3 \times 10^6 / (12 \times 0{,}040 \times 0{,}01) \approx 2{,}08 \times 10^{-5}$ m³/s, soit 1,25 L/min.
- **Interprétation.** La fuite varie comme le cube du jeu : c'est pourquoi les tolérances des tiroirs de distributeurs et des pistons se comptent en micromètres.

![Fuite par un jeu étroit : entre deux parois fixes séparées de h, sous une différence de pression Δp sur une longueur L, l'huile s'écoule en régime laminaire avec un profil parabolique ; le débit par mètre de largeur vaut h³ Δp / (12 μ L) ; pour un jeu annulaire de diamètre D, la largeur est π D ; le débit varie comme le cube du jeu : doubler le jeu multiplie la fuite par 8](img/nvs-jeu.svg)

## La couche limite laminaire sur une plaque

Pour une plaque plane dans un écoulement de vitesse $U$, à la distance $x$ du bord d'attaque, solution de Blasius :

$$Re_x = \frac{U \, x}{\nu} \qquad \delta = \frac{5 \, x}{\sqrt{Re_x}} \qquad C_f = \frac{1{,}328}{\sqrt{Re_L}} \qquad F = C_f \, \frac{\rho \, U^2}{2} \, S$$

La couche limite reste laminaire tant que $Re_x$ est inférieur à environ $5 \times 10^5$. $C_f$ est le coefficient de frottement moyen d'une plaque de longueur $L$ et $F$ la traînée de frottement sur une face de surface $S$.

**Ce que cela représente.**

- **Données.** De l'eau, $\nu = 10^{-6}$ m²/s, à 1 m/s, à 0,2 m du bord d'attaque.
- **Méthode.** On calcule $Re_x$, puis $\delta$.
- **Résultat.** $Re_x = 1 \times 0{,}2 / 10^{-6} = 2 \times 10^5$ ; $\delta = 5 \times 0{,}2 / \sqrt{2 \times 10^5} \approx 2{,}24$ mm.
- **Interprétation.** Sur 20 cm, toute la viscosité agit dans ≈ 2 mm : au-delà, l'eau s'écoule comme un fluide parfait.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\mu$ | viscosité dynamique, en Pa·s | ≈ 0,040 pour l'huile VG 46 à 40 °C |
| $\tau$ | contrainte de cisaillement, en Pa | 400 Pa dans un film de 0,1 mm à 1 m/s |
| $\tau_p$ | contrainte à la paroi d'un tube, en Pa | 80 Pa dans le tube d'huile |
| $h$ | jeu ou épaisseur de film, en m | 20 µm entre piston et cylindre |
| $\delta$ | épaisseur de la couche limite, en m | ≈ 2,24 mm à 0,2 m du bord |
| $C_f$ | coefficient de frottement moyen | ≈ 0,00297 à $Re_L = 2 \times 10^5$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    Q["Quantité de mouvement<br/>(BUT)"] --> N["Navier-Stokes<br/>Poiseuille, couche limite"]
    P["Pertes de charge<br/>λ = 64 / Re (BUT)"] --> N
    E["Équations<br/>différentielles"] --> N
    I["Intégrales"] --> N
    click Q href "quantite-mouvement-pompes-reseau.md"
    click P href "pertes-de-charge-fluides-reels.md"
    click E href "../../mathematiques/fil-1-linearite/equations-differentielles.md"
    click I href "../../mathematiques/fil-1-linearite/integrales.md"
```

Le théorème de la [quantité de mouvement](quantite-mouvement-pompes-reseau.md) faisait le bilan d'un volume entier ; Navier-Stokes fait le même bilan pour chaque particule. Le profil de Poiseuille s'obtient en intégrant une [équation différentielle](../../mathematiques/fil-1-linearite/equations-differentielles.md), et le débit en [intégrant](../../mathematiques/fil-1-linearite/integrales.md) la vitesse sur la section. Il démontre la formule $\lambda = 64 / Re$ admise dans le cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md).

Ce cours ferme le fil 8. Au-delà, les équations de Navier-Stokes se résolvent par simulation numérique, avec la même discrétisation que les éléments finis de la mécanique des structures.

# Exemple travaillé

**Démontrer λ = 64 / Re avec le tube d'huile.** Le tube hydraulique de Ø 16 mm et de 5 m transporte de l'huile VG 46 à 40 °C, $\mu = 0{,}040$ Pa·s, $\rho = 870$ kg/m³, à 4 m/s de vitesse moyenne. On retrouve la perte de pression du cours sur les pertes de charge à partir du profil de vitesse.

**Étape 1, l'équilibre d'un cylindre de fluide.** Un cylindre de rayon $r$ et de longueur $L$ avance à vitesse constante : la pression qui le pousse équilibre le frottement sur sa surface latérale, $\Delta p \, \pi r^2 = \tau \, 2 \pi r L$, d'où $\tau = \Delta p \, r / (2 L)$.

**Étape 2, le profil.** La loi de Newton s'écrit $\tau = -\mu \, \mathrm{d}u / \mathrm{d}r$ (la vitesse décroît du centre vers la paroi) ; avec l'étape 1, $\mathrm{d}u / \mathrm{d}r = -\Delta p \, r / (2 \mu L)$. On intègre, avec la condition d'adhérence $u(R) = 0$, puis on intègre la vitesse sur la section, $Q = \int_0^R u(r) \, 2 \pi r \, \mathrm{d}r = \pi R^4 \Delta p / (8 \mu L)$ :

$$u(r) = \frac{\Delta p}{4 \, \mu \, L} \left(R^2 - r^2\right) \qquad v = \frac{Q}{\pi R^2} = \frac{\Delta p \, R^2}{8 \, \mu \, L} = \frac{u_{\max}}{2}$$

**Étape 3, la perte de pression.** $\Delta p = 8 \mu L v / R^2 = 32 \mu L v / D^2 = 32 \times 0{,}040 \times 5 \times 4 / 0{,}016^2 = 100\,000$ Pa, soit 1,00 bar : la valeur du cours sur les pertes de charge.

**Étape 4, le coefficient λ.** En égalant avec Darcy-Weisbach, $\Delta p = \lambda (L / D) \rho v^2 / 2$ :

$$\lambda = \frac{64 \, \mu}{\rho \, v \, D} = \frac{64}{Re}$$

![Profil de vitesse de l'huile ISO VG 46 à 40 °C dans le tube de Ø 16 mm, à 4 m/s de vitesse moyenne : la parabole de Poiseuille donne 8 m/s au centre et 0 à la paroi ; pour 5 m de tube, Δp = 32 μ L v / D² = 1,00 bar, la valeur trouvée avec λ = 64 / Re ; contrainte à la paroi 80 Pa](img/nvs-graphe-ex.svg)

**Sur le graphe.**

- **La parabole.** La vitesse vaut 8 m/s au centre, deux fois la vitesse moyenne, et 0 à la paroi.
- **Le cadre.** La perte de 1,00 bar et la contrainte de 80 Pa à la paroi sortent du même calcul.
- **Interprétation.** La formule $\lambda = 64 / Re$ n'est plus admise : elle découle de Navier-Stokes, pour un écoulement laminaire.

# Pièges classiques

> **Piège classique** : appliquer Poiseuille à un écoulement turbulent. La formule $Q = \pi R^4 \Delta p / (8 \mu L)$ suppose $Re < 2\,000$ et un profil établi ; au-delà, il faut le diagramme de Moody.

> **Piège n°2** : oublier le cube du jeu. Une fuite par un jeu varie comme $h^3$ : un jeu passé de 20 à 30 µm par usure multiplie la fuite par $1{,}5^3 \approx 3{,}4$, pas par 1,5.

> **Piège n°3** : confondre viscosité dynamique et cinématique dans Navier-Stokes. Le terme visqueux s'écrit $\mu \Delta \vec v$, avec $\mu$ en Pa·s ; on n'utilise $\nu = \mu / \rho$ qu'après avoir divisé toute l'équation par $\rho$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le tube capillaire du banc de graissage

**Difficulté : 1/5**

**Énoncé.** Un banc de graissage alimente un palier par un tube capillaire de Ø 2 mm intérieur et de 0,5 m de long. L'huile ($\mu = 0{,}040$ Pa·s, $\nu = 46 \times 10^{-6}$ m²/s) y passe sous une différence de pression de 2 bar. L'écoulement est laminaire et établi : c'est un écoulement de Poiseuille.

1. Calculer le débit, en m³/s puis en L/min.
2. Calculer la vitesse moyenne et la vitesse sur l'axe du tube.
3. Vérifier que l'écoulement est bien laminaire.

**Solution**

1. **Débit.** $Q = \pi R^4 \Delta p / (8 \mu L) = \pi \times (10^{-3})^4 \times 2 \times 10^5 / (8 \times 0{,}040 \times 0{,}5) \approx 3{,}93 \times 10^{-6}$ m³/s, soit ≈ 0,236 L/min.
2. **Vitesses.** $\bar v = Q / (\pi R^2) \approx 1{,}25$ m/s ; sur l'axe, le profil parabolique donne le double, 2,5 m/s.
3. **Régime.** $Re = \bar v \, D / \nu = 1{,}25 \times 0{,}002 / (46 \times 10^{-6}) \approx 54$ : très en dessous de 2 000, l'écoulement est laminaire.

::: demonstration

**Données.** $R = 10^{-3}$ m ; $L = 0{,}5$ m ; $\Delta p = 2 \times 10^5$ Pa ; $\mu = 0{,}040$ Pa·s ; $\nu = 46 \times 10^{-6}$ m²/s.

**On cherche.** Le débit $Q$, la vitesse moyenne $\bar v$, la vitesse maximale $v_{\max}$ et le nombre de Reynolds.

**Raisonnement.** Démonstration directe : on applique la loi de Poiseuille, puis la définition de la vitesse moyenne et le profil parabolique, enfin la définition de $Re$.

**Étape 1, débit.** La loi de Poiseuille donne :

$$Q = \frac{\pi \, R^4 \, \Delta p}{8 \, \mu \, L}$$

Ici, $Q \approx 6{,}283 \times 10^{-7} / 0{,}16 \approx 3{,}93 \times 10^{-6}$ m³/s.

**Étape 2, vitesses.** $\bar v = Q / (\pi R^2) = R^2 \Delta p / (8 \mu L) = 1{,}25$ m/s ; le profil $v(r) = v_{\max} (1 - r^2 / R^2)$ a une moyenne égale à $v_{\max} / 2$, donc $v_{\max} = 2{,}5$ m/s.

**Étape 3, régime.** $Re = 1{,}25 \times 0{,}002 / (46 \times 10^{-6}) \approx 54$.

**Conclusion.** Le capillaire débite ≈ 0,236 L/min, à 1,25 m/s en moyenne et 2,5 m/s sur l'axe ; avec $Re \approx 54$, l'hypothèse laminaire est vérifiée.

:::

```python run
from math import pi

OIL_VISCOSITY = 0.040  # Pa·s
OIL_KINEMATIC_VISCOSITY = 46e-6  # m²/s
TUBE_RADIUS = 1e-3  # m
TUBE_LENGTH = 0.5  # m
PRESSURE_DROP = 2e5  # Pa
LITRES_PER_MINUTE = 60_000  # 1 m³/s = 60 000 L/min


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


flow = pi * TUBE_RADIUS**4 * PRESSURE_DROP / (8 * OIL_VISCOSITY * TUBE_LENGTH)
mean_speed = flow / (pi * TUBE_RADIUS**2)
max_speed = 2 * mean_speed
reynolds = mean_speed * 2 * TUBE_RADIUS / OIL_KINEMATIC_VISCOSITY
print(f"Q = {fr(flow * 1e6)} × 10⁻⁶ m³/s, soit {fr(LITRES_PER_MINUTE * flow, 3)} L/min")
print(f"vitesse moyenne {fr(mean_speed)} m/s ; sur l'axe {fr(max_speed)} m/s ; Re = {fr(reynolds, 0)}")
```

![Exercice 1 : profil de vitesse de Poiseuille dans le capillaire de Ø 2 mm, v(r) = v_max (1 − r² / R²) ; 2,5 m/s sur l'axe, nulle à la paroi, 1,25 m/s en moyenne ; débit ≈ 0,236 L/min sous 2 bar ; Re ≈ 54](img/nvs-capillaire.svg)

**Sur le graphe.**

- **La parabole bleue.** La vitesse est maximale sur l'axe, 2,5 m/s, et nulle contre la paroi.
- **La droite verte.** C'est la vitesse moyenne, 1,25 m/s, la moitié du maximum.
- **Interprétation.** Le débit varie comme $R^4$ : un capillaire deux fois plus fin débite seize fois moins, ce qui permet de doser finement le graissage.

## Exercice 2 — Le frottement de la glissière lubrifiée

**Difficulté : 2/5**

La table d'une machine, de surface de contact 0,5 m², glisse à 0,2 m/s sur sa glissière. Un film d'huile de 0,05 mm, $\mu = 0{,}040$ Pa·s, sépare les surfaces. On suppose un écoulement de Couette.

1. Calculer la contrainte de cisaillement dans le film.
2. Calculer la force de frottement visqueux et la puissance dissipée.
3. Que devient la force si le film s'amincit à 0,025 mm ?

**Solution**

1. $\tau = \mu U / h = 0{,}040 \times 0{,}2 / (5 \times 10^{-5}) = 160$ Pa.

2. $F = \tau S = 160 \times 0{,}5 = 80$ N ; $P = F U = 80 \times 0{,}2 = 16$ W.

3. La force est inversement proportionnelle à $h$ : $F = 160$ N.

::: demonstration

**Données.** $S = 0{,}5$ m² ; $U = 0{,}2$ m/s ; $h = 5 \times 10^{-5}$ m ; $\mu = 0{,}040$ Pa·s.

:::: calcul Contrainte et force
- [3] En écoulement de Couette, le profil est linéaire et la contrainte uniforme ; la force est la contrainte fois la surface :

  $$\tau = \mu \, \frac{U}{h} \qquad F = \tau \, S = \frac{\mu \, U \, S}{h} \qquad P = F \, U$$

- [4] $\tau = 0{,}040 \times 0{,}2 / (5 \times 10^{-5}) = 160$ Pa ; $F = 160 \times 0{,}5 = 80$ N ; $P = 80 \times 0{,}2 = 16$ W ; à $h = 2{,}5 \times 10^{-5}$ m, $F = 160$ N.
- [1] La glissière freine la table de 80 N et dissipe 16 W.

::::

**Conclusion.** Le film de 0,05 mm crée 160 Pa de cisaillement, soit 80 N de frottement et 16 W de chaleur ; si le film s'amincit de moitié, le frottement double, à 160 N.

:::

```python run
M_PER_MM = 1e-3

viscosity = 0.040                                 # Pa·s
contact_area = 0.5                                # m²
sliding_speed = 0.2                               # m/s

for film_mm in (0.05, 0.025, 0.1):
    film = film_mm * M_PER_MM                     # m
    shear_stress = viscosity * sliding_speed / film
    friction_force = shear_stress * contact_area
    power = friction_force * sliding_speed
    print(f"h = {film_mm} mm : tau = {shear_stress:.0f} Pa, "
          f"F = {friction_force:.0f} N, P = {power:.0f} W")
```

![Glissière lubrifiée d'une machine : la table de 0,5 m² glisse à 0,2 m/s sur un film d'huile de viscosité 0,040 Pa·s ; la force de frottement visqueux vaut F = μ U S / h, inversement proportionnelle à l'épaisseur du film : 80 N pour 0,05 mm, 40 N pour 0,1 mm, 160 N pour 0,025 mm ; à 0,05 mm, la puissance dissipée vaut 16 W](img/nvs-graphe-ex1.svg)

**Sur le graphe.**

- **L'hyperbole.** La force est inversement proportionnelle à l'épaisseur du film.
- **Le point rouge.** À 0,05 mm, 80 N.
- **Interprétation.** Un film trop mince fait vite monter le frottement ; trop mince encore, il se rompt et les surfaces se touchent : c'est le grippage.

## Exercice 3 — La couche limite sur la tôle de capotage

**Difficulté : 3/5**

L'air de refroidissement d'une armoire électrique, $\nu = 15 \times 10^{-6}$ m²/s, $\rho = 1{,}2$ kg/m³, longe une tôle plane de 0,6 m de long et 0,4 m de large à 5 m/s.

1. Calculer le nombre de Reynolds en bout de tôle. La couche limite est-elle laminaire ?
2. Calculer l'épaisseur de la couche limite en bout de tôle et la distance où commencerait la transition.
3. Calculer la traînée de frottement sur une face.

**Solution**

1. $Re_L = 5 \times 0{,}6 / (15 \times 10^{-6}) = 2 \times 10^5 < 5 \times 10^5$ : laminaire.

2. $\delta = 5 \times 0{,}6 / \sqrt{2 \times 10^5} \approx 6{,}71$ mm ; transition à $x = 5 \times 10^5 \times 15 \times 10^{-6} / 5 = 1{,}5$ m.

3. $C_f = 1{,}328 / \sqrt{2 \times 10^5} \approx 0{,}00297$ ; $F = C_f \, \rho U^2 S / 2 \approx 0{,}00297 \times (1{,}2 \times 5^2 / 2) \times 0{,}24 \approx 0{,}0107$ N.

::: demonstration

**Données.** $U = 5$ m/s ; $L = 0{,}6$ m ; largeur 0,4 m ; $\nu = 15 \times 10^{-6}$ m²/s ; $\rho = 1{,}2$ kg/m³.

:::: calcul Régime et épaisseur
- [3] Le nombre de Reynolds local fixe le régime et l'épaisseur de la couche limite laminaire :

  $$Re_x = \frac{U \, x}{\nu} \qquad \delta = \frac{5 \, x}{\sqrt{Re_x}} \qquad x_c = \frac{5 \times 10^5 \, \nu}{U}$$

- [4] $Re_L = 2 \times 10^5$ ; $\sqrt{Re_L} \approx 447{,}2$ ; $\delta = 3 / 447{,}2 \approx 6{,}71 \times 10^{-3}$ m ; $x_c = 7{,}5 / 5 = 1{,}5$ m.
- [1] La couche limite reste laminaire sur toute la tôle et atteint ≈ 6,71 mm.

::::

:::: calcul Traînée de frottement
- [3] Le coefficient de frottement moyen de Blasius multiplie la pression dynamique et la surface :

  $$C_f = \frac{1{,}328}{\sqrt{Re_L}} \qquad F = C_f \, \frac{\rho \, U^2}{2} \, S$$

- [4] $C_f = 1{,}328 / 447{,}2 \approx 2{,}97 \times 10^{-3}$ ; $\rho U^2 / 2 = 15$ Pa ; $S = 0{,}24$ m² ; $F = 2{,}97 \times 10^{-3} \times 15 \times 0{,}24 \approx 0{,}0107$ N.
- [1] La traînée de frottement vaut ≈ 0,0107 N par face.

::::

**Conclusion.** La couche limite reste laminaire, épaisse de ≈ 6,71 mm en bout de tôle ; la transition n'arriverait qu'à 1,5 m ; la traînée de frottement, ≈ 0,0107 N, est négligeable, mais l'épaisseur de la couche limite règle l'échange de chaleur avec la tôle.

:::

```python run
from math import sqrt

BLASIUS_THICKNESS = 5                             # delta = 5 x / √Re_x
BLASIUS_FRICTION = 1.328                          # Cf = 1,328 / √Re_L
RE_TRANSITION = 5e5
MM_PER_M = 1000

nu, rho, speed = 15e-6, 1.2, 5.0                  # m²/s, kg/m³, m/s
length, width = 0.6, 0.4                          # m

reynolds = speed * length / nu
sqrt_reynolds = sqrt(reynolds)
thickness = BLASIUS_THICKNESS * length / sqrt_reynolds
transition = RE_TRANSITION * nu / speed
friction_coefficient = BLASIUS_FRICTION / sqrt_reynolds
dynamic_pressure = rho * speed**2 / 2             # Pa
area = length * width                             # m²
drag = friction_coefficient * dynamic_pressure * area
print(f"Re_L = {reynolds:.0f}, delta = {MM_PER_M * thickness:.2f} mm")
print(f"transition à {transition:.1f} m, Cf = {friction_coefficient:.5f}, "
      f"F = {drag:.4f} N")
```

![Épaisseur de la couche limite d'air sur la tôle de capotage, à 5 m/s, ν = 15 × 10⁻⁶ m²/s : δ = 5 x / √Re_x croît comme la racine de x ; au bout de la tôle, à 0,6 m, Re_L = 2 × 10⁵ et δ ≈ 6,71 mm ; la transition vers la turbulence n'arriverait qu'à x = 1,5 m ; coefficient de frottement moyen ≈ 0,00297, traînée de frottement ≈ 0,0107 N par face](img/nvs-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe.** L'épaisseur croît comme $\sqrt{x}$ : vite près du bord d'attaque, puis plus lentement.
- **Le point.** En bout de tôle, ≈ 6,71 mm.
- **Interprétation.** Pour mieux refroidir, on coupe la tôle en ailettes courtes : chaque bord d'attaque recommence une couche limite mince, qui échange mieux la chaleur.

## Exercice 4 — Le couple de frottement d'un palier lisse

**Difficulté : 3/5**

**Énoncé.** L'arbre d'une pompe, de Ø 50 mm, tourne à 1 500 tr/min dans un palier lisse de 60 mm de long. Le jeu radial, rempli d'huile de viscosité $\mu = 0{,}030$ Pa·s, vaut 50 µm. L'arbre est centré dans le palier ; comme le jeu est très petit devant le rayon, on assimile le film à un écoulement de Couette plan.

1. Calculer la vitesse de la surface de l'arbre.
2. Calculer la contrainte de cisaillement dans le film et la force de frottement sur l'arbre.
3. En déduire le couple de frottement et la puissance dissipée dans le palier.

**Solution**

1. **Vitesse.** $\omega = 2\pi \times 1\,500 / 60 \approx 157{,}1$ rad/s ; $U = \omega R \approx 157{,}1 \times 0{,}025 \approx 3{,}93$ m/s.
2. **Frottement.** $\tau = \mu U / h = 0{,}030 \times 3{,}927 / (5 \times 10^{-5}) \approx 2\,356$ Pa ; $S = \pi D L \approx 9{,}425 \times 10^{-3}$ m² ; $F = \tau S \approx 22{,}2$ N.
3. **Couple et puissance.** $C = F R \approx 22{,}2 \times 0{,}025 \approx 0{,}555$ N·m ; $P = C \omega \approx 87{,}2$ W.

::: demonstration

**Données.** $D = 0{,}05$ m, $R = 0{,}025$ m ; $L = 0{,}06$ m ; $h = 5 \times 10^{-5}$ m ; $N = 1\,500$ tr/min ; $\mu = 0{,}030$ Pa·s.

**On cherche.** La contrainte $\tau$, la force $F$, le couple $C$ et la puissance $P$ dissipée.

**Raisonnement.** Démonstration directe : le film, mince devant le rayon, est un écoulement de Couette entre une paroi fixe et une paroi qui glisse à $U = \omega R$ ; on intègre la contrainte sur la surface de l'arbre.

**Étape 1, vitesse.** $U = \omega R = (2 \pi N / 60) \, R \approx 3{,}927$ m/s.

**Étape 2, frottement.** Le profil de Couette est linéaire, donc la contrainte est la même partout :

$$\tau = \mu \, \frac{U}{h} \qquad F = \tau \, \pi D L$$

Ici, $\tau \approx 2\,356$ Pa et $F \approx 22{,}21$ N.

**Étape 3, couple et puissance.** Toute la force agit au rayon $R$ :

$$C = F \, R = \frac{\mu \, \omega \, R^2 \, \pi D L}{h} \qquad P = C \, \omega$$

Ici, $C \approx 0{,}555$ N·m et $P \approx 87{,}2$ W.

**Conclusion.** Le film d'huile freine l'arbre avec ≈ 0,555 N·m et transforme ≈ 87,2 W en chaleur : c'est cette chaleur qu'il faut évacuer pour garder l'huile assez visqueuse.

:::

```python run
from math import pi

OIL_VISCOSITY = 0.030  # Pa·s
SHAFT_DIAMETER = 0.05  # m
BEARING_LENGTH = 0.06  # m
RADIAL_CLEARANCE = 50e-6  # m
SPEED_RPM = 1500
SECONDS_PER_MINUTE = 60


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


radius = SHAFT_DIAMETER / 2
omega = 2 * pi * SPEED_RPM / SECONDS_PER_MINUTE
surface_speed = omega * radius
shear_stress = OIL_VISCOSITY * surface_speed / RADIAL_CLEARANCE
area = pi * SHAFT_DIAMETER * BEARING_LENGTH
force = shear_stress * area
torque = force * radius
power = torque * omega
print(f"U = {fr(surface_speed, 2)} m/s ; τ = {fr(shear_stress, 0)} Pa ; F = {fr(force, 2)} N")
print(f"couple {fr(torque, 3)} N·m ; puissance dissipée {fr(power)} W")
```

![Exercice 4 : puissance dissipée dans le palier lisse de Ø 50 mm, 60 mm de long, jeu de 50 µm, huile à 0,030 Pa·s, en fonction de la vitesse de rotation ; P = μ ω² R² π D L / h croît comme le carré de la vitesse ; à 1 500 tr/min, couple ≈ 0,555 N·m et P ≈ 87,2 W](img/nvs-palier.svg)

**Sur le graphe.**

- **La parabole bleue.** La puissance dissipée croît comme le carré de la vitesse de rotation.
- **Le point rouge.** À 1 500 tr/min, ≈ 87,2 W.
- **Interprétation.** Doubler la vitesse multiplie par 4 la chaleur produite : les paliers rapides ont besoin d'une circulation d'huile qui les refroidit.

## Exercice 5 — Le piston qui entraîne l'huile dans son jeu

**Difficulté : 4/5**

**Énoncé.** On reprend le jeu radial du vérin de l'exercice 6 : $D = 100$ mm, $h = 20$ µm, longueur de guidage $L = 30$ mm, $\Delta p = 120$ bar, $\mu = 0{,}040$ Pa·s. Immobile, le piston laisse fuir $Q_0 \approx 2{,}09 \times 10^{-6}$ m³/s. Une charge extérieure enfonce maintenant le piston, à la vitesse $U$, vers la chambre sous pression, qui reste à 120 bar. Le jeu est mince : on le déroule en une fente plane de largeur $\pi D$.

1. On note $x$ l'axe de la fuite, de la chambre haute vers la chambre basse, et $y$ la distance au cylindre fixe. Montrer que la vitesse de l'huile dans le jeu vaut $u(y) = -U \, \dfrac{y}{h} + \dfrac{\Delta p}{2 \mu L} \, y \, (h - y)$.
2. En déduire le débit de fuite $Q = \pi D \left(\dfrac{h^3 \Delta p}{12 \mu L} - \dfrac{U h}{2}\right)$.
3. Calculer la fuite pour $U = 0{,}1$ m/s, puis la vitesse $U$ qui annulerait la fuite.

**Solution**

1. **Profil.** L'écoulement est établi, parallèle à $x$ : Navier-Stokes se réduit à $\mu \, u'' = \mathrm{d}p / \mathrm{d}x = -\Delta p / L$. On intègre deux fois, avec $u(0) = 0$ sur le cylindre et $u(h) = -U$ sur le piston, qui remonte vers la chambre haute : c'est la somme d'un écoulement de Couette et d'un écoulement de Poiseuille.
2. **Débit.** $\int_0^h u \, \mathrm{d}y = -U h / 2 + \Delta p \, h^3 / (12 \mu L)$, multiplié par la largeur $\pi D$.
3. **Valeurs.** $\pi D U h / 2 = \pi \times 0{,}1 \times 0{,}1 \times 2 \times 10^{-5} / 2 \approx 3{,}14 \times 10^{-7}$ m³/s, donc $Q \approx 2{,}094 \times 10^{-6} - 0{,}314 \times 10^{-6} \approx 1{,}780 \times 10^{-6}$ m³/s, 15 % de moins qu'à l'arrêt. La fuite s'annule pour $U = h^2 \Delta p / (6 \mu L) = 4 \times 10^{-10} \times 1{,}2 \times 10^7 / 0{,}0072 \approx 0{,}667$ m/s.

::: demonstration

**Données.** $D = 0{,}1$ m ; $h = 2 \times 10^{-5}$ m ; $L = 0{,}03$ m ; $\Delta p = 1{,}2 \times 10^7$ Pa ; $\mu = 0{,}040$ Pa·s ; $U = 0{,}1$ m/s.

**On cherche.** Le profil $u(y)$, le débit $Q$ et la vitesse qui annule la fuite.

**Raisonnement.** Démonstration directe : on réduit l'équation de Navier-Stokes à une équation différentielle en $y$, on l'intègre avec les deux conditions d'adhérence, puis on intègre le profil sur l'épaisseur.

**Étape 1, équation.** Écoulement permanent, établi, parallèle à $x$ : les termes d'inertie sont nuls et il reste $\mu \, \mathrm{d}^2 u / \mathrm{d}y^2 = \mathrm{d}p / \mathrm{d}x = -\Delta p / L$.

**Étape 2, profil.** Deux intégrations donnent $u = -\Delta p \, y^2 / (2 \mu L) + a \, y + b$. Avec $u(0) = 0$, $b = 0$ ; avec $u(h) = -U$, $a = -U / h + \Delta p \, h / (2 \mu L)$ :

$$u(y) = -U \, \frac{y}{h} + \frac{\Delta p}{2 \, \mu \, L} \, y \, (h - y)$$

**Étape 3, débit.** On intègre sur l'épaisseur, puis on multiplie par $\pi D$ :

$$Q = \pi D \int_0^h u \, \mathrm{d}y = \pi D \left(-\frac{U h}{2} + \frac{\Delta p \, h^3}{12 \, \mu \, L}\right)$$

Ici, $Q \approx 2{,}094 \times 10^{-6} - 3{,}14 \times 10^{-7} \approx 1{,}780 \times 10^{-6}$ m³/s.

**Étape 4, fuite nulle.** $Q = 0$ pour $U = \Delta p \, h^2 / (6 \, \mu \, L) \approx 0{,}667$ m/s.

**Conclusion.** À 0,1 m/s, le piston ramène assez d'huile pour réduire la fuite de 15 %, à $Q \approx 1{,}780 \times 10^{-6}$ m³/s ; il faudrait ≈ 0,667 m/s pour l'annuler.

:::

```python run
from math import pi

PISTON_DIAMETER = 0.1  # m
CLEARANCE = 20e-6  # m
GUIDE_LENGTH = 0.03  # m
PRESSURE_DROP = 120e5  # Pa
OIL_VISCOSITY = 0.040  # Pa·s
PISTON_SPEED = 0.1  # m/s, towards the pressure chamber
POINTS = 1000  # for the numerical integration of the profile


def fr(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def speed(y):
    pressure_part = PRESSURE_DROP / (2 * OIL_VISCOSITY * GUIDE_LENGTH) * y * (CLEARANCE - y)
    return -PISTON_SPEED * y / CLEARANCE + pressure_part


step = CLEARANCE / POINTS
flow_per_width = sum(speed((index + 0.5) * step) for index in range(POINTS)) * step
leak = pi * PISTON_DIAMETER * flow_per_width
still_leak = pi * PISTON_DIAMETER * CLEARANCE**3 * PRESSURE_DROP / (12 * OIL_VISCOSITY * GUIDE_LENGTH)
zero_leak_speed = CLEARANCE**2 * PRESSURE_DROP / (6 * OIL_VISCOSITY * GUIDE_LENGTH)
print(f"fuite à l'arrêt : {fr(still_leak * 1e6)} × 10⁻⁶ m³/s ; à 0,1 m/s : {fr(leak * 1e6)} × 10⁻⁶ m³/s")
print(f"baisse : {fr(100 * (1 - leak / still_leak), 1)} % ; fuite nulle à U = {fr(zero_leak_speed)} m/s")
```

![Exercice 5 : profils de vitesse dans le jeu de 20 µm ; piston immobile, parabole de Poiseuille, fuite ≈ 2,094 × 10⁻⁶ m³/s ; piston enfoncé à 0,1 m/s, on ajoute un profil de Couette linéaire de 0 à −0,1 m/s, fuite ≈ 1,780 × 10⁻⁶ m³/s, 15 % de moins ; fuite nulle à U ≈ 0,667 m/s](img/nvs-couette-poiseuille.svg)

**Sur le graphe.**

- **La parabole grise.** C'est la fuite de Poiseuille, piston immobile.
- **La courbe bleue.** Le piston, qui remonte à 0,1 m/s, entraîne l'huile proche de lui vers la chambre haute : la vitesse devient négative près du piston.
- **Interprétation.** Les deux écoulements s'additionnent, car l'équation est linéaire : le mouvement du piston peut freiner la fuite, jusqu'à l'annuler vers 0,667 m/s.

## Exercice 6 — La dérive de la presse

**Difficulté : 4/5**

La presse hydraulique du fil 7 a un vérin de Ø 100 mm qui tient ≈ 94,2 kN sous 120 bar. Vanne fermée, l'huile de la chambre haute fuit vers la chambre basse, à pression presque nulle, par le jeu radial entre piston et cylindre : $h = 20$ µm sur une longueur de guidage de 30 mm. L'huile VG 46 est à 40 °C, $\mu = 0{,}040$ Pa·s, $\nu = 46 \times 10^{-6}$ m²/s.

![La presse hydraulique : vérin de Ø 100 mm sous 120 bar, qui tient ≈ 94,2 kN ; vanne fermée, l'huile fuit de la chambre haute vers la chambre basse par le jeu radial entre piston et cylindre, de 20 µm, sur une longueur de guidage de 30 mm ; huile de viscosité 0,040 Pa·s à 40 °C ; la presse descend lentement : c'est la dérive](img/nvs-montage.svg)

1. Calculer le débit de fuite et vérifier que l'écoulement dans le jeu est laminaire.
2. Calculer la vitesse de descente de la presse, en mm/min, et la puissance perdue.
3. Le cahier des charges impose une dérive inférieure à 5 mm/min. Quel jeu maximal faut-il prescrire ?
4. Que devient la dérive au démarrage, avec l'huile à 10 °C, 8,7 fois plus visqueuse ?

**Solution**

1. $Q = \pi \times 0{,}1 \times (2 \times 10^{-5})^3 \times 120 \times 10^5 / (12 \times 0{,}040 \times 0{,}03) \approx 2{,}09 \times 10^{-6}$ m³/s, soit ≈ 0,126 L/min ; vitesse dans le jeu ≈ 0,333 m/s, $Re = 0{,}333 \times 4 \times 10^{-5} / (46 \times 10^{-6}) \approx 0{,}29$ : laminaire.

2. $v = Q / S = 2{,}094 \times 10^{-6} / (7{,}854 \times 10^{-3}) \approx 2{,}67 \times 10^{-4}$ m/s, soit 16,0 mm/min ; $P = \Delta p \, Q \approx 25$ W.

3. La dérive varie comme $h^3$ : $h_{\max} = 20 \times (5 / 16)^{1/3} \approx 13{,}57$ µm. Une tolérance maximale s'arrondit vers le bas : on prescrit 13,5 µm au plus (13,6 µm donnerait ≈ 5,03 mm/min, au-dessus de la limite).

4. La fuite est divisée par 8,7 : ≈ 1,84 mm/min.

::: demonstration

**Données.** $D = 0{,}1$ m ; $h = 2 \times 10^{-5}$ m ; $L = 0{,}03$ m ; $\Delta p = 120 \times 10^5$ Pa ; $\mu = 0{,}040$ Pa·s ; $\nu = 46 \times 10^{-6}$ m²/s.

:::: calcul Fuite et régime
- [3] Le jeu annulaire se déroule en un jeu plan de largeur $\pi D$ ; la vitesse moyenne et le nombre de Reynolds se calculent sur l'épaisseur $2 h$ :

  $$Q = \frac{\pi \, D \, h^3 \, \Delta p}{12 \, \mu \, L} \qquad v_j = \frac{Q}{\pi \, D \, h} \qquad Re = \frac{v_j \, 2 h}{\nu}$$

- [4] $Q = 0{,}3142 \times 8 \times 10^{-15} \times 1{,}2 \times 10^7 / 0{,}0144 \approx 2{,}094 \times 10^{-6}$ m³/s ; $v_j = 2{,}094 \times 10^{-6} / (6{,}283 \times 10^{-6}) \approx 0{,}333$ m/s ; $Re \approx 0{,}29$.
- [1] La fuite vaut ≈ 0,126 L/min, en régime laminaire.

::::

:::: calcul Dérive et puissance
- [3] Le volume qui fuit chaque seconde quitte la chambre haute, de section $S$ ; la puissance perdue est la chute de pression fois le débit :

  $$v_{\text{dérive}} = \frac{Q}{S} \qquad P = \Delta p \, Q$$

- [4] $S \approx 7{,}854 \times 10^{-3}$ m² ; $v_{\text{dérive}} \approx 2{,}667 \times 10^{-4}$ m/s, soit 16,0 mm/min ; $P = 1{,}2 \times 10^7 \times 2{,}094 \times 10^{-6} \approx 25$ W.
- [1] La presse descend de 16,0 mm par minute.

::::

:::: calcul Jeu maximal et huile froide
- [3] La dérive est proportionnelle à $h^3 / \mu$ :

  $$h_{\max} = h \left(\frac{v_{\text{max}}}{v_{\text{dérive}}}\right)^{1/3} \qquad v_{10} = \frac{v_{\text{dérive}}}{8{,}7}$$

- [4] $h_{\max} = 20 \times (5 / 16)^{1/3} \approx 20 \times 0{,}6786 \approx 13{,}57$ µm, arrondi vers le bas à 13,5 µm ; $v_{10} = 16 / 8{,}7 \approx 1{,}84$ mm/min.
- [2] Vérification : à 13,5 µm, $16 \times (13{,}5 / 20)^3 \approx 4{,}92$ mm/min, sous la limite ; à 13,6 µm, $16 \times (13{,}6 / 20)^3 \approx 5{,}03$ mm/min, au-dessus.
- [1] On prescrit un jeu radial de 13,5 µm au plus.

::::

**Conclusion.** Avec 20 µm de jeu, la presse dérive de 16,0 mm/min et chauffe l'huile de ≈ 25 W ; pour tenir 5 mm/min, le jeu radial ne doit pas dépasser 13,5 µm, ou il faut un joint. À froid, l'huile visqueuse masque le défaut : ≈ 1,84 mm/min seulement.

:::

```python run
from math import floor, pi

M3_S_TO_L_MIN = 60000
M_S_TO_MM_MIN = 60000
UM_PER_M = 1e6
MAX_DRIFT = 5.0                                   # mm/min
COLD_RATIO = 8.7                                  # viscosité à 10 °C / à 40 °C

mu, nu = 0.040, 46e-6                             # Pa·s, m²/s
diameter, gap, length = 0.1, 20e-6, 0.03          # m
delta_p = 120e5                                   # Pa

width = pi * diameter                             # jeu déroulé, m
leak = width * gap**3 * delta_p / (12 * mu * length)
gap_speed = leak / (width * gap)
reynolds = gap_speed * 2 * gap / nu
power = delta_p * leak
piston_area = pi * diameter**2 / 4
drift = leak / piston_area * M_S_TO_MM_MIN        # mm/min
max_gap = gap * (MAX_DRIFT / drift) ** (1 / 3)
prescribed_gap = floor(10 * UM_PER_M * max_gap) / 10   # µm, arrondi vers le bas
cold_drift = drift / COLD_RATIO
print(f"Q = {M3_S_TO_L_MIN * leak:.3f} L/min, Re = {reynolds:.2f}, "
      f"P = {power:.0f} W")
print(f"dérive = {drift:.1f} mm/min, jeu max = {UM_PER_M * max_gap:.2f} µm, "
      f"prescrit = {prescribed_gap:.1f} µm, à froid = {cold_drift:.2f} mm/min")
```

![Dérive de la presse en fonction du jeu radial, à 120 bar et 40 °C : la fuite, Q = π D h³ Δp / (12 μ L), varie comme le cube du jeu ; à 20 µm, elle vaut ≈ 0,126 L/min et la presse descend de 16,0 mm/min, en dissipant ≈ 25 W ; pour rester sous 5 mm/min, il faut un jeu de 13,5 µm au plus (la limite coupe la courbe à ≈ 13,57 µm) ; à 10 °C, l'huile 8,7 fois plus visqueuse ramène la dérive à ≈ 1,84 mm/min](img/nvs-graphe-ex3.svg)

**Sur le graphe.**

- **La courbe rouge.** La dérive suit le cube du jeu : 16,0 mm/min à 20 µm, 54 mm/min à 30 µm.
- **La droite verte.** La limite de 5 mm/min coupe la courbe à ≈ 13,57 µm ; on prescrit 13,5 µm au plus.
- **Interprétation.** Un essai à froid passerait la réception, à ≈ 1,84 mm/min ; c'est à chaud qu'il faut contrôler la dérive.

## Exercice 7 — Quelle huile pour le palier de la pompe rapide (exercice pivot : l'équilibre thermique du film)

**Difficulté : 5/5**

**Énoncé.** Le palier lisse de l'exercice 4 ($D = 50$ mm, $L = 60$ mm, jeu radial $h = 50$ µm) équipe maintenant une pompe qui tourne à 3 000 tr/min. La viscosité de l'huile baisse quand elle chauffe ; sur la plage utile, on la modélise par $\mu(T) = \mu_{40} \, \mathrm{e}^{-\beta (T - 40)}$, avec $\beta = 0{,}035$ °C⁻¹. Le palier évacue la chaleur vers l'air ambiant, à 25 °C, avec un coefficient global $K = 2{,}5$ W/°C. On hésite entre une huile ISO VG 32, $\mu_{40} = 0{,}028$ Pa·s, et une VG 68, $\mu_{40} = 0{,}060$ Pa·s. Le constructeur impose un palier à 75 °C au plus et une viscosité de service d'au moins 0,008 Pa·s pour garder le film.

![Exercice 7 : palier lisse de Ø 50 mm et 60 mm de long, jeu radial 50 µm, à 3 000 tr/min ; le film d'huile chauffe par frottement visqueux et le palier évacue K (T − 25) avec K = 2,5 W/°C ; huile VG 32 ou VG 68 ; limites : 75 °C au plus, 0,008 Pa·s au moins](img/nvs-palier-thermique.svg)

**Rappel.** [Exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) : la fonction $T \mapsto \mathrm{e}^{-\beta (T - 40)}$, avec $\beta > 0$, est strictement décroissante ; elle vaut 1 en $T = 40$ et est divisée par $\mathrm{e} \approx 2{,}72$ chaque fois que $T$ augmente de $1 / \beta$.

**Rappel.** [Dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md) : pour résoudre $f(T) = 0$ quand $f$ change de signe sur $[a \,; b]$, on coupe l'intervalle en deux et on garde la moitié où le signe change.

1. Montrer que la puissance dissipée dans le film vaut $P(T) = k \, \mu(T)$ avec $k = \omega^2 R^2 \pi D L / h$, et calculer $k$.
2. À l'équilibre, le palier évacue ce qu'il produit : écrire l'équation $f(T) = 0$. Montrer qu'elle a une seule solution au-dessus de 25 °C.
3. Résoudre l'équation par dichotomie pour chaque huile ; on trouve ≈ 70,2 °C pour la VG 32 et ≈ 84,3 °C pour la VG 68. Vérifier la première valeur et calculer la viscosité de service.
4. Choisir l'huile.

**Solution**

1. **Puissance.** D'après l'exercice 4, $P = C \omega = \mu \, \omega^2 R^2 \pi D L / h$. Ici, $\omega \approx 314{,}2$ rad/s : $k = 314{,}16^2 \times 0{,}025^2 \times \pi \times 0{,}05 \times 0{,}06 / (5 \times 10^{-5}) \approx 11\,627$ W/(Pa·s).
2. **Équilibre.** $f(T) = k \, \mu_{40} \, \mathrm{e}^{-\beta (T - 40)} - K (T - 25)$. Le premier terme décroît, le second croît : $f$ est strictement décroissante. Elle est positive en 25 °C et négative quand $T$ est grand : elle s'annule une seule fois.
3. **VG 32.** En 70,2 °C, $\mu \approx 0{,}028 \, \mathrm{e}^{-1{,}058} \approx 0{,}00972$ Pa·s, $P \approx 11\,627 \times 0{,}00972 \approx 113{,}1$ W, et $K (T - 25) \approx 2{,}5 \times 45{,}2 \approx 113{,}1$ W : l'équilibre est vérifié. **VG 68.** ≈ 84,3 °C et $\mu \approx 0{,}0127$ Pa·s, ≈ 148,2 W.
4. **Choix.** La VG 68 garde plus de viscosité, mais chauffe le palier à ≈ 84,3 °C, au-dessus de 75 °C. La VG 32 respecte les deux limites.

**Décision : huile ISO VG 32 ; le palier se stabilise à ≈ 70,2 °C, sous 75 °C, avec une viscosité de service de ≈ 0,0097 Pa·s, au-dessus de 0,008 Pa·s.**

::: demonstration

**Données.** $R = 0{,}025$ m ; $D = 0{,}05$ m ; $L = 0{,}06$ m ; $h = 5 \times 10^{-5}$ m ; $N = 3\,000$ tr/min ; $\beta = 0{,}035$ °C⁻¹ ; $K = 2{,}5$ W/°C ; $T_a = 25$ °C ; $\mu_{40} = 0{,}028$ ou $0{,}060$ Pa·s.

**On cherche.** La température d'équilibre du palier et la viscosité de service pour chaque huile.

**Raisonnement.** Démonstration directe : on écrit la puissance du frottement de Couette, puis le bilan thermique en régime permanent ; on montre que l'équation a une seule solution, que l'on encadre par dichotomie.

**Étape 1, puissance du film.** Le film de Couette donne $C = \mu \omega R^2 \pi D L / h$ (exercice 4), donc :

$$P(T) = C \, \omega = \frac{\omega^2 R^2 \, \pi D L}{h} \, \mu(T) = k \, \mu(T)$$

Ici, $k \approx 98\,696 \times 6{,}25 \times 10^{-4} \times 9{,}425 \times 10^{-3} / (5 \times 10^{-5}) \approx 11\,627$ W/(Pa·s).

**Étape 2, bilan thermique.** En régime permanent, la chaleur produite est évacuée :

$$f(T) = k \, \mu_{40} \, \mathrm{e}^{-\beta (T - 40)} - K \, (T - T_a) = 0$$

Le premier terme est strictement décroissant, le second strictement croissant : $f$ est strictement décroissante et continue. Pour la VG 32, $f(25) \approx 550 > 0$ et $f(150) \approx 7 - 312{,}5 < 0$ : $f$ s'annule une seule fois sur $[25 \,; 150]$.

**Étape 3, dichotomie.** 60 coupes de l'intervalle $[25 \,; 150]$ donnent $T \approx 70{,}2$ °C pour la VG 32 et $T \approx 84{,}3$ °C pour la VG 68. Pour la VG 32, $\mu = 0{,}028 \, \mathrm{e}^{-0{,}035 \times 30{,}22} \approx 0{,}00972$ Pa·s.

**Étape 4, choix.** VG 32 : 70,2 °C ≤ 75 °C et 0,00972 Pa·s ≥ 0,008 Pa·s. VG 68 : 84,3 °C > 75 °C.

**Conclusion.** L'huile la plus visqueuse frotte plus et chauffe davantage le palier : la VG 68 le porte à ≈ 84,3 °C. La VG 32 le stabilise à ≈ 70,2 °C en gardant ≈ 0,0097 Pa·s : on la retient.

:::

```python run
from math import exp, pi

SHAFT_DIAMETER = 0.05  # m
BEARING_LENGTH = 0.06  # m
RADIAL_CLEARANCE = 50e-6  # m
SPEED_RPM = 3000
SECONDS_PER_MINUTE = 60
REFERENCE_TEMPERATURE = 40  # °C
VISCOSITY_SLOPE = 0.035  # 1/°C
HEAT_TRANSFER = 2.5  # W/°C
AMBIENT = 25  # °C
MAX_TEMPERATURE = 75  # °C
MIN_VISCOSITY = 0.008  # Pa·s
OILS = {"VG 32": 0.028, "VG 68": 0.060}  # Pa·s at 40 °C
LOW, HIGH = 25.0, 150.0  # °C, bracket for the bisection
BISECTION_STEPS = 60


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


radius = SHAFT_DIAMETER / 2
omega = 2 * pi * SPEED_RPM / SECONDS_PER_MINUTE
film_factor = omega**2 * radius**2 * pi * SHAFT_DIAMETER * BEARING_LENGTH / RADIAL_CLEARANCE


def viscosity(temperature, viscosity_40):
    return viscosity_40 * exp(-VISCOSITY_SLOPE * (temperature - REFERENCE_TEMPERATURE))


def heat_balance(temperature, viscosity_40):
    produced = film_factor * viscosity(temperature, viscosity_40)
    removed = HEAT_TRANSFER * (temperature - AMBIENT)
    return produced - removed


def equilibrium(viscosity_40):
    low, high = LOW, HIGH
    for _ in range(BISECTION_STEPS):
        middle = (low + high) / 2
        if heat_balance(middle, viscosity_40) > 0:
            low = middle
        else:
            high = middle
    return (low + high) / 2


print(f"k = {fr(film_factor, 0)} W/(Pa·s)")
for name, viscosity_40 in OILS.items():
    temperature = equilibrium(viscosity_40)
    service = viscosity(temperature, viscosity_40)
    fits = temperature <= MAX_TEMPERATURE and service >= MIN_VISCOSITY
    print(f"{name} : {fr(temperature)} °C, μ = {fr(service, 4)} Pa·s, "
          f"P = {fr(film_factor * service)} W -> {'convient' if fits else 'ne convient pas'}")
```

![Exercice 7 : équilibre thermique du palier à 3 000 tr/min ; puissance produite par le film, k μ(T), décroissante, pour les huiles VG 32 et VG 68, et puissance évacuée, 2,5 (T − 25), croissante ; croisements à ≈ 70,2 °C, ≈ 113,1 W, pour la VG 32 et à ≈ 84,3 °C, ≈ 148,2 W, pour la VG 68 ; limite de 75 °C](img/nvs-palier-graphe.svg)

**Sur le graphe.**

- **Les deux courbes décroissantes.** C'est la chaleur produite par le film : elle baisse quand l'huile chauffe et devient plus fluide.
- **La droite verte.** C'est la chaleur évacuée, proportionnelle à l'écart avec l'air ambiant.
- **Les croisements.** Le palier se stabilise à ≈ 70,2 °C avec la VG 32 et à ≈ 84,3 °C avec la VG 68 ; la limite de 75 °C, en rouge, tranche.
- **Interprétation.** Une huile plus épaisse n'est pas toujours plus sûre : à grande vitesse, elle produit plus de chaleur qu'elle ne protège.

# Ce qu'il faut retenir

- La viscosité crée un cisaillement proportionnel au gradient de vitesse.
  - $\boldsymbol{\tau = \mu \, \dfrac{\mathrm{d}u}{\mathrm{d}y}}$
- Navier-Stokes est le principe fondamental de la dynamique d'une particule de fluide.
  - $\boldsymbol{\rho \, \dfrac{\mathrm{D}\vec v}{\mathrm{D}t} = -\overrightarrow{\mathrm{grad}} \, p + \rho \, \vec g + \mu \, \Delta \vec v}$
- Dans un tube en laminaire, le débit varie comme la puissance 4 du rayon.
  - $\boldsymbol{Q = \dfrac{\pi \, R^4 \, \Delta p}{8 \, \mu \, L}}$
- Par un jeu, la fuite varie comme le cube du jeu.
  - $\boldsymbol{Q = \dfrac{\pi \, D \, h^3 \, \Delta p}{12 \, \mu \, L}}$
- La couche limite laminaire s'épaissit comme la racine de la distance.
  - $\boldsymbol{\delta = \dfrac{5 \, x}{\sqrt{Re_x}}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Débit et vitesses dans un capillaire | Poiseuille, $\bar v = v_{\max} / 2$ | Exercice 1 |
| Frottement d'un film lubrifiant | Couette, $F = \mu U S / h$ | Exercice 2 |
| Débit laminaire dans un tube | Poiseuille, $Q = \pi R^4 \Delta p / (8 \mu L)$ | Exemple travaillé |
| Démontrer $\lambda = 64 / Re$ | profil parabolique et Darcy-Weisbach | Exemple travaillé |
| Épaisseur et frottement d'une couche limite | Blasius, $\delta = 5 x / \sqrt{Re_x}$ | Exercice 3 |
| Couple et chaleur d'un palier lisse | $C = \mu \omega R^2 \pi D L / h$, $P = C \omega$ | Exercice 4 |
| Fuite d'un jeu avec paroi mobile | Couette + Poiseuille, $Q = \pi D (h^3 \Delta p / (12 \mu L) - U h / 2)$ | Exercice 5 |
| Fuite et tolérance d'un jeu | $Q = \pi D h^3 \Delta p / (12 \mu L)$ | Exercice 6 |
| Température d'équilibre d'un palier | $k \mu(T) = K (T - T_a)$, par dichotomie | Exercice 7 |

# Ressources et liens

- [Vidéos : équations de Navier-Stokes expliquées (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quations+de+Navier-Stokes+explication+cours)
- [Vidéos : écoulement de Poiseuille et de Couette (YouTube)](https://www.youtube.com/results?search_query=%C3%A9coulement+de+Poiseuille+Couette+m%C3%A9canique+des+fluides)
- [Vidéos : couche limite de Blasius sur une plaque plane (YouTube)](https://www.youtube.com/results?search_query=couche+limite+Blasius+plaque+plane)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
