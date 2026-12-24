---
id: Timmy-PHY-MFL-NSTO-001
titre: Équations de Navier-Stokes, écoulements de Couette et de Poiseuille, couche limite
niveau: expert
classe: BAC+4
filiere: [master]
tags: [master, mécanique des fluides, Navier-Stokes, viscosité dynamique, Couette, Poiseuille, fuite par un jeu, couche limite, lubrification]
metiers: [Conception mécanique et calcul, Maintenance]
ordre: 5
resume: Les équations de Navier-Stokes écrivent le principe fondamental de la dynamique pour une particule de fluide newtonien incompressible, ρ Dv/Dt = − grad p + ρ g + μ Δv, avec div v = 0. Elles se résolvent à la main dans quelques cas : l'écoulement de Couette entre deux plaques, τ = μ U / h ; l'écoulement de Poiseuille dans un tube, Q = π R⁴ Δp / (8 μ L), qui démontre λ = 64 / Re ; la fuite par un jeu, en h³. Près d'une paroi, la viscosité n'agit que dans une couche limite d'épaisseur δ = 5 x / √Re_x.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [quantité de mouvement, pompe et réseau](quantite-mouvement-pompes-reseau.md) (BUT), [fluides réels et pertes de charge](pertes-de-charge-fluides-reels.md) (BUT) · outil mathématique : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), [intégrales](../../mathematiques/fil-1-linearite/integrales.md) · **Sert à** : la lubrification des guidages et des paliers, les fuites des composants hydrauliques, la simulation numérique des écoulements

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétence « Mobiliser les connaissances théoriques approfondies dans les domaines de la mécanique (fluides, solides) »)

**À la fin de ce cours, vous saurez :**

- calculer un débit laminaire dans un tube fin (exercice 1) ;
- calculer le frottement et la chaleur d'un film d'huile (exercices 2, 4 et 7) ;
- calculer l'épaisseur d'une couche limite et sa traînée (exercice 3) ;
- établir un profil de vitesse à partir de Navier-Stokes (exercice 5) ;
- prescrire le jeu maximal d'un piston (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La viscosité, un frottement entre couches

Une presse est à l'arrêt, vanne fermée. Le lendemain matin, son plateau est descendu de plusieurs centimètres. L'huile est passée par un jeu de quelques centièmes de millimètre autour du piston.

**Le fluide de ce cours est réel et visqueux.** Il est incompressible, et on suit sa vitesse point par point.

<!-- zone-niveau viscosite-cisaillement : BAC+2 → BAC+4 -->
::: niveau BAC+2
Le cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md) résume le frottement d'une conduite par un coefficient, $\lambda$. Ce cours regarde entre deux couches de fluide.

Quand une couche glisse sur sa voisine, elle la tire par frottement. Cette force, divisée par la surface de contact, est la **contrainte de cisaillement** $\tau$, en pascals. Elle est parallèle à la surface, alors qu'une pression lui est perpendiculaire.

Newton a constaté que $\tau$ est proportionnelle à la dérivée de la vitesse $u$ par rapport à la distance $y$ à la paroi : $\tau = \mu \, \mathrm{d}u / \mathrm{d}y$. Le coefficient $\mu$ est la **viscosité dynamique**, en Pa·s. On retrouve la viscosité cinématique par $\nu = \mu / \rho$.
:::

::: niveau BAC+3
Le cours sur la [quantité de mouvement](quantite-mouvement-pompes-reseau.md) traitait l'action des parois comme une seule force. Ce cours descend à l'échelle du fluide.

Entre deux couches qui glissent, la viscosité crée une **contrainte de cisaillement** $\tau$, une force tangentielle par unité de surface, en Pa. La loi de Newton des fluides la relie au gradient de vitesse : $\tau = \mu \, \mathrm{d}u / \mathrm{d}y$, où $y$ est la distance à la paroi.

Le coefficient $\mu$ est la **viscosité dynamique**, en Pa·s. La viscosité cinématique en découle, $\nu = \mu / \rho$.
:::

::: niveau BAC+4
Le cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md) mesurait l'effet de la viscosité par un coefficient global, $\lambda$. Ce cours descend à l'échelle du fluide.

Entre deux couches qui glissent, la viscosité crée une **contrainte de cisaillement** $\tau$, proportionnelle au gradient de vitesse : c'est la loi de Newton des fluides, $\tau = \mu \, \mathrm{d}u / \mathrm{d}y$. Le coefficient $\mu$ est la **viscosité dynamique**, en Pa·s. La viscosité cinématique en découle, $\nu = \mu / \rho$.
:::

Un fluide qui suit cette loi est dit **newtonien** : l'eau, l'air, les huiles minérales. Une huile hydraulique ISO VG (classe de viscosité) 46 a, à 40 °C, $\mu = 46 \times 10^{-6} \times 870 \approx 0{,}040$ Pa·s.

![Écoulement de Couette entre deux plaques : la plaque du bas est fixe, celle du haut glisse à la vitesse U ; le fluide colle aux deux parois, sa vitesse varie en ligne droite de 0 à U sur l'épaisseur h ; la contrainte de cisaillement τ = μ du/dy = μ U / h est la même partout ; pour une huile de viscosité 0,040 Pa·s, un film de 0,1 mm et 1 m/s, τ = 400 Pa](img/nvs-couette.svg)

::: facile
Dans un liquide, les couches glissent les unes sur les autres.
Ce glissement crée un frottement.
Plus le liquide est épais, plus ce frottement est fort.
:::

## Le principe fondamental de la dynamique pour un fluide

<!-- zone-niveau pfd-particule-fluide : BAC+2 → BAC+4 -->
::: niveau BAC+2
Le cours de [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) dit : la masse fois l'accélération égale la somme des forces. On l'applique ici à une **particule de fluide**, un très petit volume que l'on suit. On compte les forces par mètre cube :

- la **pression** pousse des fortes vers les faibles pressions : seule compte sa différence entre deux faces ;
- le **poids** agit vers le bas ;
- la **viscosité** freine une particule plus rapide que ses voisines et entraîne une particule plus lente.

C'est l'**équation de Navier-Stokes**. La vitesse dépend du point et de l'instant : on utilise les dérivées partielles des [fonctions de plusieurs variables](../../mathematiques/fil-1-linearite/fonctions-plusieurs-variables.md).

On y ajoute la conservation de la masse : ce qui entre dans chaque petit volume en ressort. On la note $\mathrm{div} \, \vec v = 0$.
:::

::: niveau BAC+3
Le théorème de la [quantité de mouvement](quantite-mouvement-pompes-reseau.md) fait le bilan d'un volume de contrôle entier. L'équation de **Navier-Stokes** fait le même bilan pour chaque **particule de fluide**, par unité de volume :

- la **pression** agit par sa variation d'un point à l'autre, $-\overrightarrow{\mathrm{grad}} \, p$ ;
- le **poids** vaut $\rho \, \vec g$ ;
- la **viscosité** vaut $\mu \, \Delta \vec v$, où le laplacien $\Delta \vec v$ mesure l'écart entre la vitesse d'une particule et celle de ses voisines.

Le gradient vient du cours sur les [fonctions de plusieurs variables](../../mathematiques/fil-1-linearite/fonctions-plusieurs-variables.md). La conservation de la masse s'écrit $\mathrm{div} \, \vec v = 0$ : c'est la conservation du débit, écrite pour chaque petit volume.
:::

::: niveau BAC+4
Une particule de fluide obéit, comme un solide, au [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md). Par unité de volume, trois forces agissent : la pression, le poids et la viscosité. La pression pousse des fortes vers les faibles pressions. La viscosité freine une particule plus rapide que ses voisines.

Écrit ainsi, c'est l'**équation de Navier-Stokes**. Avec la conservation de la masse, $\mathrm{div} \, \vec v = 0$, elle décrit tout écoulement d'un fluide newtonien incompressible.
:::

<!-- zone-niveau euler-reynolds : BAC+2 → BAC+4 -->
::: niveau BAC+2
Sans viscosité, $\mu = 0$, il reste le fluide parfait : c'est l'équation d'Euler. Le long d'une ligne de courant, en écoulement permanent, elle redonne le théorème de [Bernoulli](bernoulli-fluide-parfait.md).

Le nombre de Reynolds compare l'inertie du fluide à sa viscosité. Navier-Stokes précise cette phrase : le terme d'inertie est de l'ordre de $\rho v^2 / D$, le terme visqueux de l'ordre de $\mu v / D^2$. Leur rapport vaut $v D / \nu = Re$.

Dans un tube d'huile de Ø 16 mm à 4 m/s, $Re \approx 1\,391$ : l'écoulement est laminaire. Dans le jeu d'un piston, $Re$ est inférieur à 1 : la viscosité l'emporte de loin.
:::

::: niveau BAC+3
Sans viscosité, l'équation devient celle d'Euler, dont on tire le théorème de [Bernoulli](bernoulli-fluide-parfait.md). Le bilan d'énergie et le bilan de quantité de mouvement sortent donc de la même équation.

Le nombre de Reynolds est le rapport entre le terme d'inertie, de l'ordre de $\rho v^2 / D$, et le terme visqueux, de l'ordre de $\mu v / D^2$ : $Re = v D / \nu$. Il vaut 1 391 dans un tube d'huile de Ø 16 mm à 4 m/s, et moins de 1 dans le jeu d'un piston.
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
Une plaque plane est plongée dans un courant d'eau. Le frottement ne se fait sentir que tout près d'elle. Plus loin, l'eau garde sa vitesse, presque comme le fluide parfait du cours de [Bernoulli](bernoulli-fluide-parfait.md). La couche mince où la vitesse passe de 0 à celle du courant s'appelle la **couche limite**.

On repère son régime par un nombre de Reynolds construit sur la distance $x$ au bord d'attaque : $Re_x = U x / \nu$. La couche s'épaissit le long de la plaque. Elle reste laminaire jusque vers $Re_x = 5 \times 10^5$, puis devient turbulente.

Les seuils de 2 000 et 4 000 des conduites ne s'appliquent pas ici : la longueur de référence n'est pas la même.
:::

::: niveau BAC+3
À grand nombre de Reynolds, le terme visqueux devient petit devant l'inertie presque partout : loin des parois, le fluide se comporte comme un fluide parfait. Mais il colle à la paroi. Toute la variation de vitesse se concentre dans une couche mince, la **couche limite**.

Son épaisseur croît avec la distance $x$ au bord d'attaque. Son régime se repère par $Re_x = U x / \nu$ : elle reste laminaire jusque vers $5 \times 10^5$, puis devient turbulente.
:::

::: niveau BAC+4
À grand nombre de Reynolds, la viscosité n'agit plus partout : loin des parois, le fluide se comporte presque comme un fluide parfait. Toute la variation de vitesse se concentre dans une couche mince collée à la paroi, la **couche limite**. Son épaisseur croît avec la distance au bord d'attaque ; elle reste laminaire, puis devient turbulente.
:::

![Couche limite sur une plaque plane : loin de la plaque, le fluide garde sa vitesse U ; près de la paroi, il est freiné dans une couche mince dont l'épaisseur croît avec la distance x au bord d'attaque, δ = 5 x / √Re_x en régime laminaire ; vers Re_x = 5 × 10⁵, la couche limite devient turbulente et s'épaissit plus vite ; pour de l'eau à 1 m/s, à 0,2 m du bord, Re_x = 2 × 10⁵ et δ ≈ 2,24 mm](img/nvs-couche.svg)

> **À retenir** : Navier-Stokes ne se résout à la main que dans des cas simples. Couette, Poiseuille et la couche limite sont ceux des guidages lubrifiés, des tubes et des jeux de l'atelier.

::: facile
Loin de la paroi, le liquide coule librement.
Tout près de la paroi, une couche mince est freinée.
Cette couche s'épaissit le long de la paroi.
:::

# Les formules

## La loi de Newton et l'écoulement de Couette

Entre une paroi fixe et une paroi qui glisse, sans différence de pression, la vitesse varie en ligne droite : c'est l'**écoulement de Couette**.

$$\tau = \mu \, \frac{\mathrm{d}u}{\mathrm{d}y} \qquad u(y) = U \, \frac{y}{h} \qquad \tau = \mu \, \frac{U}{h}$$

- $\tau$ est la contrainte de cisaillement, en Pa ;
- $\mu$ est la viscosité dynamique, en Pa·s ;
- $U$ est la vitesse de la paroi mobile, en m/s ;
- $h$ est l'épaisseur du film et $y$ la distance à la paroi fixe, en m.

Par exemple, avec $\mu = 0{,}1$ Pa·s, $U = 1$ m/s et $h = 1$ mm, $\tau = 0{,}1 \times 1 / 0{,}001 = 100$ Pa.

**Ce que cela représente.**

- **Données.** Un film d'huile de 0,1 mm, $\mu = 0{,}040$ Pa·s, entre une paroi fixe et une paroi qui glisse à 1 m/s.
- **Méthode.** Le profil est linéaire : $\tau = \mu \, U / h$.
- **Résultat.** $\tau = 0{,}040 \times 1 / 10^{-4} = 400$ Pa, soit 400 N par mètre carré de surface glissante.
- **Interprétation.** Le frottement est inversement proportionnel à l'épaisseur : un film 2 fois plus mince freine 2 fois plus.

::: demonstration Le profil de vitesse de Couette

**Données.** Le film d'épaisseur $h$ est entre une paroi fixe, en $y = 0$, et une paroi qui glisse à $U$, en $y = h$. L'écoulement est permanent, parallèle aux parois, sans différence de pression.

**On cherche.** La vitesse $u(y)$ et la contrainte $\tau$.

**Raisonnement.** Démonstration directe : on écrit l'équilibre d'une tranche de fluide, puis on intègre la loi de Newton.

**Étape 1, l'équilibre.** Une tranche entre deux hauteurs avance à vitesse constante. Le frottement qui la tire par le haut équilibre celui qui la retient par le bas : $\tau$ est la même à toutes les hauteurs.

:::: calcul Le profil
- [3] La loi de Newton donne une dérivée constante, que l'on intègre :

  $$\frac{\mathrm{d}u}{\mathrm{d}y} = \frac{\tau}{\mu} \qquad u(y) = \frac{\tau}{\mu} \, y + c$$

- [4] Le fluide colle aux parois. $u(0) = 0$ donne $c = 0$, et $u(h) = U$ donne $\tau \, h / \mu = U$.
- [1] $\tau = \mu \, U / h$ et $u(y) = U \, y / h$.

::::

**Conclusion.** La vitesse, en m/s, croît en ligne droite de 0 à $U$. La contrainte, en pascals, est la même dans tout le film.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 6 « Écoulements laminaires et turbulents », École polytechnique fédérale de Lausanne, « Exemple : expérience de Newton (résolution) »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre6.pdf)

:::

## Les équations de Navier-Stokes

Pour un fluide newtonien incompressible, de masse volumique $\rho$ et de viscosité $\mu$ constantes :

$$\mathrm{div} \, \vec v = 0 \qquad \rho \left(\frac{\partial \vec v}{\partial t} + \left(\vec v \cdot \overrightarrow{\mathrm{grad}}\right) \vec v\right) = -\overrightarrow{\mathrm{grad}} \, p + \rho \, \vec g + \mu \, \Delta \vec v$$

- le membre de gauche est la masse volumique fois l'accélération de la particule, notée aussi $\rho \, \mathrm{D}\vec v / \mathrm{D}t$ ;
- $-\overrightarrow{\mathrm{grad}} \, p$, $\rho \, \vec g$ et $\mu \, \Delta \vec v$ sont les forces de pression, de pesanteur et de viscosité ;
- chaque terme est en N/m³.

Par exemple, dans de l'eau au repos, il reste $\overrightarrow{\mathrm{grad}} \, p = \rho \, \vec g$ : la pression augmente de 9 810 Pa par mètre de profondeur.

**Ce que cela représente.**

- **Données.** L'huile d'un tube de Ø 16 mm, à 4 m/s, $\nu = 46 \times 10^{-6}$ m²/s.
- **Méthode.** On compare le terme d'inertie au terme visqueux : $(\rho v^2 / D) / (\mu v / D^2) = v D / \nu$.
- **Résultat.** $v D / \nu = 4 \times 0{,}016 / (46 \times 10^{-6}) \approx 1\,391$, le nombre de Reynolds.
- **Interprétation.** Quand ce rapport est petit, la viscosité gagne et l'écoulement reste ordonné.

::: demonstration L'équation de Navier-Stokes dans un écoulement parallèle

**Données.** Un fluide newtonien incompressible s'écoule selon $x$, à la vitesse $u(y, t)$. On isole un petit pavé de côtés $\mathrm{d}x$, $\mathrm{d}y$, $\mathrm{d}z$. Le poids est perpendiculaire à $x$.

**On cherche.** L'équation du mouvement selon $x$. Le cas général ajoute les autres directions de la même façon.

**Raisonnement.** Démonstration directe : on applique le principe fondamental de la dynamique au pavé, puis on divise par son volume.

:::: calcul Les forces sur le pavé
- [3] La pression agit sur les deux faces perpendiculaires à $x$, le frottement sur les deux faces perpendiculaires à $y$ :

  $$\left[p(x) - p(x + \mathrm{d}x)\right] \mathrm{d}y \, \mathrm{d}z = -\frac{\partial p}{\partial x} \, \mathrm{d}x \, \mathrm{d}y \, \mathrm{d}z$$

  Le frottement donne de même :

  $$\left[\tau(y + \mathrm{d}y) - \tau(y)\right] \mathrm{d}x \, \mathrm{d}z = \frac{\partial \tau}{\partial y} \, \mathrm{d}x \, \mathrm{d}y \, \mathrm{d}z$$

- [4] La loi de Newton, $\tau = \mu \, \partial u / \partial y$, donne $\partial \tau / \partial y = \mu \, \partial^2 u / \partial y^2$.
- [1] Par unité de volume, les forces selon $x$ sont $-\partial p / \partial x + \mu \, \partial^2 u / \partial y^2$.

::::

:::: calcul L'équation du mouvement
- [3] La masse du pavé est $\rho \, \mathrm{d}x \, \mathrm{d}y \, \mathrm{d}z$. On divise le principe fondamental par le volume :

  $$\rho \, \frac{\partial u}{\partial t} = -\frac{\partial p}{\partial x} + \mu \, \frac{\partial^2 u}{\partial y^2}$$

- [4] Dans un écoulement parallèle, $u$ ne dépend pas de $x$ : le terme $(\vec v \cdot \overrightarrow{\mathrm{grad}}) \, \vec v$ est nul.
- [1] C'est la composante selon $x$ de l'équation de Navier-Stokes.

::::

**Conclusion.** Chaque terme est une force par unité de volume, en N/m³.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 6 « Écoulements laminaires et turbulents », École polytechnique fédérale de Lausanne, « Équations de Navier-Stokes »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre6.pdf)

:::

## L'écoulement de Poiseuille dans un tube

Dans un tube, en régime laminaire établi, sous la différence de pression $\Delta p$ :

$$u(r) = \frac{\Delta p}{4 \, \mu \, L} \left(R^2 - r^2\right) \qquad Q = \frac{\pi \, R^4 \, \Delta p}{8 \, \mu \, L} \qquad \tau_p = \frac{\Delta p \, R}{2 \, L}$$

- $R$ et $L$ sont le rayon et la longueur du tube, en m ;
- $r$ est la distance à l'axe, en m ;
- $\tau_p$ est la contrainte à la paroi, en Pa.

Par exemple, sous 1 000 Pa, un tube de 1 m et de rayon 10 mm subit $\tau_p = 1\,000 \times 0{,}01 / 2 = 5$ Pa à la paroi.

**Ce que cela représente.**

- **Données.** Un tube d'huile de Ø 16 mm et de 5 m, $\mu = 0{,}040$ Pa·s, sous $\Delta p = 1$ bar.
- **Méthode.** On applique $Q = \pi \, R^4 \, \Delta p / (8 \, \mu \, L)$, avec $R = 0{,}008$ m.
- **Résultat.** $Q \approx 8{,}04 \times 10^{-4}$ m³/s, soit 48,3 L/min, et une vitesse moyenne de 4,0 m/s.
- **Interprétation.** Le débit varie comme $R^4$ : un tube 2 fois plus petit débite 16 fois moins sous la même pression.

![Écoulement de Poiseuille dans une conduite circulaire de rayon R : la vitesse suit une parabole, u(r) = Δp (R² − r²) / (4 μ L), nulle à la paroi et maximale au centre, où elle vaut deux fois la vitesse moyenne ; la contrainte de cisaillement croît en ligne droite du centre, où elle est nulle, à la paroi, où elle vaut τ_p = Δp R / (2 L) ; le débit vaut Q = π R⁴ Δp / (8 μ L)](img/nvs-poiseuille.svg)

::: demonstration Le profil et le débit de Poiseuille

**Données.** Un tube horizontal a le rayon $R$ et la longueur $L$. L'écoulement est laminaire, permanent et établi : chaque particule avance à vitesse constante. Le fluide colle à la paroi, $u(R) = 0$.

**On cherche.** La contrainte, le profil $u(r)$ et le débit $Q$.

**Raisonnement.** Démonstration directe : on écrit l'équilibre d'un cylindre de fluide, puis on intègre deux fois.

:::: calcul La contrainte
- [3] Sur un cylindre de rayon $r$, la pression équilibre le frottement de la surface latérale :

  $$\Delta p \, \pi \, r^2 = \tau \, 2 \, \pi \, r \, L$$

- [4] On divise par $2 \, \pi \, r \, L$.
- [1] $\tau(r) = \Delta p \, r / (2 \, L)$, et à la paroi $\tau_p = \Delta p \, R / (2 \, L)$.

::::

:::: calcul Le profil
- [3] La vitesse décroît du centre vers la paroi, donc $\tau = -\mu \, \mathrm{d}u / \mathrm{d}r$ :

  $$\frac{\mathrm{d}u}{\mathrm{d}r} = -\frac{\Delta p \, r}{2 \, \mu \, L} \qquad u(r) = -\frac{\Delta p \, r^2}{4 \, \mu \, L} + c$$

- [4] La condition $u(R) = 0$ donne $c = \Delta p \, R^2 / (4 \, \mu \, L)$.
- [1] $u(r) = \Delta p \, (R^2 - r^2) / (4 \, \mu \, L)$.

::::

:::: calcul Le débit
- [3] Une couronne de rayon $r$ et d'épaisseur $\mathrm{d}r$ a la surface $2 \, \pi \, r \, \mathrm{d}r$ :

  $$Q = \int_0^R u(r) \, 2 \, \pi \, r \, \mathrm{d}r = \frac{\pi \, \Delta p}{2 \, \mu \, L} \int_0^R \left(R^2 r - r^3\right) \mathrm{d}r$$

- [4] L'intégrale vaut $R^4 / 2 - R^4 / 4 = R^4 / 4$.
- [1] $Q = \pi \, R^4 \, \Delta p / (8 \, \mu \, L)$.

::::

**Conclusion.** Le débit, en m³/s, varie comme la puissance 4 du rayon. La vitesse moyenne, $Q / (\pi R^2)$, vaut la moitié de la vitesse sur l'axe.

**Source.** [Alexandre Klein, « Notion de viscosité d'un fluide. Écoulements visqueux », École normale supérieure de Lyon, « Écoulement de Poiseuille cylindrique »](https://perso.ens-lyon.fr/alexandre.klein/LP/LP08-Notion%20de%20viscosite%20d%27un%20fluide,%20ecoulement%20visqueux/LP08_2018.pdf)

:::

## La fuite par un jeu étroit

Entre deux parois fixes séparées d'un jeu $h$, petit devant la largeur $b$, le profil est aussi une parabole :

$$Q = \frac{b \, h^3 \, \Delta p}{12 \, \mu \, L} \qquad b = \pi \, D \text{ pour un jeu annulaire}$$

- $h$ est le jeu entre les parois, en m ;
- $b$ est la largeur du passage, en m ;
- $L$ est sa longueur dans le sens de la fuite, en m ;
- $D$ est le diamètre du piston, en m.

Par exemple, un jeu qui passe de 10 à 20 µm multiplie la fuite par $2^3 = 8$.

**Ce que cela représente.**

- **Données.** Un jeu de 0,1 mm, large de 0,1 m et long de 10 mm, sous 10 bar, huile à $\mu = 0{,}040$ Pa·s.
- **Méthode.** On applique $Q = b \, h^3 \, \Delta p / (12 \, \mu \, L)$ en unités du Système international (SI).
- **Résultat.** $Q = 0{,}1 \times 10^{-12} \times 10^6 / 0{,}0048 \approx 2{,}08 \times 10^{-5}$ m³/s, soit 1,25 L/min.
- **Interprétation.** La fuite varie comme le cube du jeu. Les tolérances des distributeurs et des pistons se comptent donc en micromètres.

![Fuite par un jeu étroit : entre deux parois fixes séparées de h, sous une différence de pression Δp sur une longueur L, l'huile s'écoule en régime laminaire avec un profil parabolique ; le débit par mètre de largeur vaut h³ Δp / (12 μ L) ; pour un jeu annulaire de diamètre D, la largeur est π D ; le débit varie comme le cube du jeu : doubler le jeu multiplie la fuite par 8](img/nvs-jeu.svg)

::: demonstration Le débit de fuite

**Données.** Le fluide s'écoule selon $x$ entre deux parois fixes, en $y = 0$ et $y = h$. L'écoulement est permanent et laminaire. La pression baisse de $\Delta p$ sur la longueur $L$.

**On cherche.** Le profil $u(y)$, puis le débit $Q$ sur la largeur $b$.

**Raisonnement.** Démonstration directe : on simplifie l'équation de Navier-Stokes, on l'intègre deux fois, puis on somme la vitesse sur le jeu.

:::: calcul Le profil
- [3] L'inertie est nulle, et la pression baisse régulièrement : $\mu \, u'' = -\Delta p / L$. On intègre deux fois :

  $$u(y) = -\frac{\Delta p}{2 \, \mu \, L} \, y^2 + a \, y + c$$

- [4] $u(0) = 0$ donne $c = 0$, et $u(h) = 0$ donne $a = \Delta p \, h / (2 \, \mu \, L)$.
- [1] $u(y) = \Delta p \, y \, (h - y) / (2 \, \mu \, L)$.

::::

:::: calcul Le débit
- [3] On intègre la vitesse sur l'épaisseur, puis on multiplie par la largeur :

  $$Q = b \int_0^h u(y) \, \mathrm{d}y = \frac{b \, \Delta p}{2 \, \mu \, L} \left[\frac{h \, y^2}{2} - \frac{y^3}{3}\right]_0^h$$

- [4] Le crochet vaut $h^3 / 2 - h^3 / 3 = h^3 / 6$.
- [1] $Q = b \, h^3 \, \Delta p / (12 \, \mu \, L)$.

::::

**Conclusion.** Le débit, en m³/s, varie comme le cube du jeu. Un jeu annulaire mince se déroule en un jeu plan de largeur $\pi \, D$.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne, « Écoulement dans une conduite de Poiseuille plan » et « Sous-couche visqueuse », pour le profil](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf)

:::

## La couche limite laminaire sur une plaque

Pour une plaque plane dans un écoulement uniforme, la solution de **Blasius** donne :

$$Re_x = \frac{U \, x}{\nu} \qquad \delta = \frac{5 \, x}{\sqrt{Re_x}} \qquad C_f = \frac{1{,}328}{\sqrt{Re_L}} \qquad F = C_f \, \frac{\rho \, U^2}{2} \, S$$

- $U$ est la vitesse loin de la plaque, en m/s ;
- $x$ est la distance au bord d'attaque et $\delta$ l'épaisseur de la couche, en m ;
- $C_f$ est le coefficient de frottement moyen, sans unité, d'une plaque de longueur $L$ ;
- $F$ est la traînée de frottement sur une face de surface $S$, en N.

Ces formules valent tant que $Re_x$ reste sous $5 \times 10^5$ environ.

Par exemple, à $Re_x = 10\,000$, $\delta = 5 \, x / 100$ : la couche mesure un vingtième de la distance au bord.

**Ce que cela représente.**

- **Données.** De l'eau, $\nu = 10^{-6}$ m²/s, à 1 m/s, à 0,2 m du bord d'attaque.
- **Méthode.** On calcule $Re_x = U \, x / \nu$, puis $\delta = 5 \, x / \sqrt{Re_x}$.
- **Résultat.** $Re_x = 2 \times 10^5$ et $\delta \approx 2{,}24$ mm.
- **Interprétation.** À 20 cm du bord, toute la viscosité agit dans 2 mm environ. Plus loin de la plaque, l'eau s'écoule comme un fluide parfait.

::: demonstration L'épaisseur et le frottement de la couche limite

**Données.** Un fluide arrive à la vitesse uniforme $U$ sur une plaque plane mince. L'écoulement est permanent et laminaire. L'épaisseur $\delta$ est petite devant $x$.

**On cherche.** Comment $\delta$ dépend de $x$, puis le coefficient $C_f$ d'une plaque de longueur $L$ et de largeur $b$.

**Raisonnement.** Démonstration directe : on égale les ordres de grandeur de l'inertie et de la viscosité, puis on utilise deux constantes tirées du calcul numérique de Blasius.

:::: calcul L'épaisseur
- [3] Dans la couche, l'inertie est de l'ordre de $\rho \, U^2 / x$ et la viscosité de l'ordre de $\mu \, U / \delta^2$. Elles se compensent :

  $$\frac{\rho \, U^2}{x} \sim \frac{\mu \, U}{\delta^2} \qquad \delta \sim \sqrt{\frac{\nu \, x}{U}} = \frac{x}{\sqrt{Re_x}}$$

- [4] Blasius ramène le problème à l'équation $2 f''' + f \, f'' = 0$, résolue par ordinateur. La vitesse atteint 99 % de $U$ à 4,9 fois $\sqrt{\nu \, x / U}$, arrondi à 5.
- [1] $\delta = 5 \, x / \sqrt{Re_x}$.

::::

:::: calcul Le coefficient de frottement
- [3] Le même calcul donne la contrainte à la paroi, que l'on intègre sur la plaque :

  $$\tau_p(x) = 0{,}332 \, \rho \, U^2 \sqrt{\frac{\nu}{U \, x}} \qquad F = b \int_0^L \tau_p(x) \, \mathrm{d}x$$

- [4] L'intégrale de $1 / \sqrt{x}$ entre 0 et $L$ vaut $2 \sqrt{L}$, donc $F = 0{,}664 \, \rho \, U^2 \, b \, L / \sqrt{Re_L}$.
- [1] On divise par $\rho \, U^2 \, b \, L / 2$ : $C_f = 1{,}328 / \sqrt{Re_L}$.

::::

**Conclusion.** L'épaisseur, en mètres, croît comme la racine de $x$. Les constantes 5 et 1,328 viennent d'un calcul numérique, pas d'une formule exacte.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 6 « Écoulements laminaires et turbulents », École polytechnique fédérale de Lausanne, « Couche limite : estimation de l'épaisseur » et « Couche limite : équation de Blasius »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre6.pdf). [Kévin Doria, « Viscosité : Introduction aux couches limites laminaires », École normale supérieure Paris-Saclay et Éduscol, pour les constantes 5 et 0,332](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/14389/14389-viscosite-introduction-aux-couches-limites-laminaires-ensps.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\mu$ | viscosité dynamique, en Pa·s | 0,040 pour l'huile VG 46 à 40 °C |
| $\tau$ | contrainte de cisaillement, en Pa | 400 Pa dans un film de 0,1 mm à 1 m/s |
| $\tau_p$ | contrainte à la paroi d'un tube, en Pa | 80 Pa dans un tube de Ø 16 mm sous 1 bar |
| $h$ | jeu ou épaisseur de film, en m | 20 µm entre piston et cylindre |
| $\delta$ | épaisseur de la couche limite, en m | 2,24 mm à 0,2 m du bord |
| $C_f$ | coefficient de frottement moyen, sans unité | 0,00297 à $Re_L = 2 \times 10^5$ |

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

Le théorème de la [quantité de mouvement](quantite-mouvement-pompes-reseau.md) faisait le bilan d'un volume entier ; Navier-Stokes fait le même bilan pour chaque particule.

Le profil de Poiseuille s'obtient en intégrant une [équation différentielle](../../mathematiques/fil-1-linearite/equations-differentielles.md), et le débit en [intégrant](../../mathematiques/fil-1-linearite/integrales.md) la vitesse sur la section. Il démontre la formule $\lambda = 64 / Re$ admise dans le cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md).

Ce cours ferme le fil 8. Au-delà, les équations de Navier-Stokes se résolvent par simulation numérique, avec la même discrétisation que les éléments finis de la mécanique des structures.

# Exemple travaillé

**Démontrer λ = 64 / Re avec un tube d'huile.** Un tube hydraulique de Ø 16 mm et de 5 m transporte de l'huile VG 46 à 40 °C, à 4 m/s de vitesse moyenne. On prend $\mu = 0{,}040$ Pa·s et $\rho = 870$ kg/m³.

On calcule la perte de pression à partir du profil de vitesse, puis on retrouve la formule admise dans le cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md).

**Étape 1, la vitesse moyenne.** On divise le débit de Poiseuille par la section :

$$v = \frac{Q}{\pi \, R^2} = \frac{\Delta p \, R^2}{8 \, \mu \, L}$$

**Étape 2, la perte de pression.** On isole $\Delta p$, avec $R = D / 2$ :

$$\Delta p = \frac{32 \, \mu \, L \, v}{D^2} = \frac{32 \times 0{,}040 \times 5 \times 4}{0{,}016^2} = 100\,000 \text{ Pa}$$

C'est 1,00 bar, la valeur du cours sur les pertes de charge.

**Étape 3, le coefficient λ.** On égale avec la formule de Darcy-Weisbach, $\Delta p = \lambda \, (L / D) \, \rho v^2 / 2$, puis on isole $\lambda$ :

$$\lambda = \frac{32 \, \mu \, L \, v}{D^2} \times \frac{2 \, D}{L \, \rho \, v^2} = \frac{64 \, \mu}{\rho \, v \, D} = \frac{64}{Re}$$

**Étape 4, le contrôle.** $Re = 870 \times 4 \times 0{,}016 / 0{,}040 = 1\,392$ : sous 2 000, l'écoulement est bien laminaire. Le graphe indique 1 391, calculé avec la viscosité non arrondie.

![Profil de vitesse de l'huile ISO VG 46 à 40 °C dans le tube de Ø 16 mm, à 4 m/s de vitesse moyenne : la parabole de Poiseuille donne 8 m/s au centre et 0 à la paroi ; pour 5 m de tube, Δp = 32 μ L v / D² = 1,00 bar, la valeur trouvée avec λ = 64 / Re ; contrainte à la paroi 80 Pa](img/nvs-graphe-ex.svg)

**Sur le graphe.**

- **La parabole.** La vitesse vaut 8 m/s au centre, deux fois la vitesse moyenne, et 0 à la paroi.
- **Le cadre.** La perte de 1,00 bar et la contrainte de 80 Pa à la paroi sortent du même calcul.
- **Interprétation.** La formule $\lambda = 64 / Re$ n'est plus admise : elle découle de Navier-Stokes, pour un écoulement laminaire.

# Pièges classiques

> **Piège classique** : appliquer Poiseuille à un écoulement turbulent. **Copie fautive :** « de l'eau à $Re = 60\,000$, donc $Q = \pi R^4 \Delta p / (8 \mu L)$ ». **Diagnostic :** cette formule suppose un régime laminaire établi. **Correction :** au-dessus de 4 000, on utilise le diagramme de Moody.

> **Piège n°2** : oublier le cube du jeu. **Copie fautive :** « le jeu passe de 20 à 30 µm, donc la fuite est multipliée par 1,5 ». **Diagnostic :** la fuite varie comme $h^3$. **Correction :** elle est multipliée par $1{,}5^3 \approx 3{,}4$.

> **Piège n°3** : confondre les deux viscosités. **Copie fautive :** « $\tau = 46 \times 10^{-6} \times 10\,000 = 0{,}46$ Pa ». **Diagnostic :** la contrainte demande $\mu$, en Pa·s, et non $\nu$. **Correction :** $\mu = \rho \, \nu \approx 0{,}040$ Pa·s, donc $\tau = 400$ Pa.

> **Piège n°4** : prendre la vitesse sur l'axe pour la vitesse moyenne. **Copie fautive :** « $u_{\max} = 8$ m/s, donc $Q = 8 \, \pi R^2$ ». **Diagnostic :** la vitesse baisse jusqu'à 0 à la paroi. **Correction :** dans un tube, la moyenne vaut la moitié du maximum : $Q = 4 \, \pi R^2$.

> **Piège n°5** : utiliser le seuil des conduites pour une plaque. **Copie fautive :** « $Re_x = 200\,000$, donc la couche limite est turbulente ». **Diagnostic :** la longueur de référence est $x$, pas un diamètre. **Correction :** sur une plaque, le seuil est voisin de 500 000 : elle est laminaire.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le tube capillaire du banc de graissage

**Difficulté : 1/5**

Un banc de graissage alimente un palier par un tube capillaire de Ø 2 mm intérieur et de 0,5 m de long. L'huile y passe sous 2 bar de différence de pression. On prend $\mu = 0{,}040$ Pa·s et $\nu = 46 \times 10^{-6}$ m²/s, et on suppose un écoulement de Poiseuille.

1. Calculer le débit, en m³/s puis en L/min.
2. Calculer la vitesse moyenne.
3. En déduire la vitesse sur l'axe du tube.
4. Vérifier que l'écoulement est laminaire.

**Solution**

1. **Débit.** Avec $R = 10^{-3}$ m :

   $$Q = \frac{\pi \, R^4 \, \Delta p}{8 \, \mu \, L} = \frac{\pi \times 10^{-12} \times 2 \times 10^5}{8 \times 0{,}040 \times 0{,}5} \approx 3{,}93 \times 10^{-6} \text{ m}^3\text{/s}$$

   C'est 0,236 L/min.

2. **Vitesse moyenne.** $\bar v = Q / (\pi R^2) = 1{,}25$ m/s.

3. **Vitesse sur l'axe.** Le profil est une parabole : $v_{\max} = 2 \, \bar v = 2{,}5$ m/s.

4. **Régime.** $Re = \bar v \, D / \nu = 1{,}25 \times 0{,}002 / (46 \times 10^{-6}) \approx 54$ : très en dessous de 2 000, l'écoulement est laminaire.

![Exercice 1 : profil de vitesse de Poiseuille dans le capillaire de Ø 2 mm, v(r) = v_max (1 − r² / R²) ; 2,5 m/s sur l'axe, nulle à la paroi, 1,25 m/s en moyenne ; débit ≈ 0,236 L/min sous 2 bar ; Re ≈ 54](img/nvs-capillaire.svg)

**Sur le graphe.**

- **La parabole bleue.** La vitesse est maximale sur l'axe, 2,5 m/s, et nulle contre la paroi.
- **La droite verte.** C'est la vitesse moyenne, 1,25 m/s, la moitié du maximum.
- **Interprétation.** Le débit varie comme $R^4$ : un capillaire deux fois plus fin débite seize fois moins, ce qui permet de doser finement le graissage.

## Exercice 2 — Le frottement de la glissière lubrifiée

**Difficulté : 2/5**

La table d'une machine, de surface de contact 0,5 m², glisse à 0,2 m/s sur sa glissière. Un film d'huile de 0,05 mm, $\mu = 0{,}040$ Pa·s, sépare les surfaces. On suppose un écoulement de Couette.

1. Calculer la contrainte de cisaillement dans le film.
2. Calculer la force de frottement visqueux.
3. Calculer la puissance dissipée.
4. Que devient la force si le film s'amincit à 0,025 mm ?

**Solution**

1. **Contrainte.** $\tau = \mu \, U / h = 0{,}040 \times 0{,}2 / (5 \times 10^{-5}) = 160$ Pa.

2. **Force.** $F = \tau \, S = 160 \times 0{,}5 = 80$ N.

3. **Puissance.** $P = F \, U = 80 \times 0{,}2 = 16$ W.

4. **Film aminci.** $F = \mu \, U \, S / h$ est inversement proportionnelle à $h$ : elle double, $F = 160$ N.

![Glissière lubrifiée d'une machine : la table de 0,5 m² glisse à 0,2 m/s sur un film d'huile de viscosité 0,040 Pa·s ; la force de frottement visqueux vaut F = μ U S / h, inversement proportionnelle à l'épaisseur du film : 80 N pour 0,05 mm, 40 N pour 0,1 mm, 160 N pour 0,025 mm ; à 0,05 mm, la puissance dissipée vaut 16 W](img/nvs-graphe-ex1.svg)

**Sur le graphe.**

- **L'hyperbole.** La force est inversement proportionnelle à l'épaisseur du film.
- **Le point rouge.** À 0,05 mm, 80 N.
- **Interprétation.** Un film trop mince fait vite monter le frottement ; trop mince encore, il se rompt et les surfaces se touchent : c'est le grippage.

## Exercice 3 — La couche limite sur la tôle de capotage

**Difficulté : 3/5**

L'air de refroidissement d'une armoire électrique longe une tôle plane de 0,6 m de long et 0,4 m de large, à 5 m/s. On prend $\nu = 15 \times 10^{-6}$ m²/s et $\rho = 1{,}2$ kg/m³.

1. Calculer le nombre de Reynolds en bout de tôle. La couche limite est-elle laminaire ?
2. Calculer son épaisseur en bout de tôle.
3. À quelle distance du bord commencerait la transition ?
4. Calculer la traînée de frottement sur une face.

**Solution**

1. **Régime.** $Re_L = U \, L / \nu = 5 \times 0{,}6 / (15 \times 10^{-6}) = 2 \times 10^5$ : sous $5 \times 10^5$, la couche limite est laminaire.

2. **Épaisseur.** $\delta = 5 \, L / \sqrt{Re_L} = 3 / 447{,}2 \approx 6{,}71 \times 10^{-3}$ m, soit 6,71 mm.

3. **Transition.** On isole $x$ avec $Re_x = 5 \times 10^5$ : $x = 5 \times 10^5 \, \nu / U = 1{,}5$ m, plus loin que le bout de la tôle.

4. **Traînée.** $C_f = 1{,}328 / \sqrt{Re_L} \approx 0{,}00297$ et $S = 0{,}24$ m² :

   $$F = C_f \, \frac{\rho \, U^2}{2} \, S = 0{,}00297 \times 15 \times 0{,}24 \approx 0{,}0107 \text{ N}$$

![Épaisseur de la couche limite d'air sur la tôle de capotage, à 5 m/s, ν = 15 × 10⁻⁶ m²/s : δ = 5 x / √Re_x croît comme la racine de x ; au bout de la tôle, à 0,6 m, Re_L = 2 × 10⁵ et δ ≈ 6,71 mm ; la transition vers la turbulence n'arriverait qu'à x = 1,5 m ; coefficient de frottement moyen ≈ 0,00297, traînée de frottement ≈ 0,0107 N par face](img/nvs-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe.** L'épaisseur croît comme $\sqrt{x}$ : vite près du bord d'attaque, puis plus lentement.
- **Le point.** En bout de tôle, ≈ 6,71 mm.
- **Interprétation.** Pour mieux refroidir, on coupe la tôle en ailettes courtes : chaque bord d'attaque recommence une couche limite mince, qui échange mieux la chaleur.

## Exercice 4 — Le couple de frottement d'un palier lisse

**Difficulté : 3/5**

L'arbre d'une pompe, de Ø 50 mm, tourne à 1 500 tr/min dans un palier lisse de 60 mm de long. Le jeu radial, rempli d'huile à $\mu = 0{,}030$ Pa·s, vaut 50 µm. L'arbre est centré. Le jeu est très petit devant le rayon : on assimile le film à un écoulement de Couette plan.

1. Calculer la vitesse de la surface de l'arbre.
2. Calculer la contrainte de cisaillement dans le film.
3. Calculer la force de frottement sur l'arbre.
4. En déduire le couple de frottement et la puissance dissipée.

**Solution**

1. **Vitesse.** $\omega = 2 \pi \times 1\,500 / 60 \approx 157{,}1$ rad/s, donc $U = \omega \, R \approx 3{,}93$ m/s.

2. **Contrainte.** $\tau = \mu \, U / h = 0{,}030 \times 3{,}927 / (5 \times 10^{-5}) \approx 2\,356$ Pa.

3. **Force.** Elle s'exerce sur la surface $\pi \, D \, L \approx 9{,}425 \times 10^{-3}$ m² : $F = \tau \, \pi \, D \, L \approx 22{,}2$ N.

4. **Couple et puissance.** Toute la force agit au rayon $R$ :

   $$C = F \, R = \frac{\mu \, \omega \, R^2 \, \pi \, D \, L}{h} \approx 0{,}555 \text{ N·m} \qquad P = C \, \omega \approx 87{,}2 \text{ W}$$

![Exercice 4 : puissance dissipée dans le palier lisse de Ø 50 mm, 60 mm de long, jeu de 50 µm, huile à 0,030 Pa·s, en fonction de la vitesse de rotation ; P = μ ω² R² π D L / h croît comme le carré de la vitesse ; à 1 500 tr/min, couple ≈ 0,555 N·m et P ≈ 87,2 W](img/nvs-palier.svg)

**Sur le graphe.**

- **La parabole bleue.** La puissance dissipée croît comme le carré de la vitesse de rotation.
- **Le point rouge.** À 1 500 tr/min, ≈ 87,2 W.
- **Interprétation.** Doubler la vitesse multiplie par 4 la chaleur produite : les paliers rapides ont besoin d'une circulation d'huile qui les refroidit.

## Exercice 5 — Le piston qui entraîne l'huile dans son jeu

**Difficulté : 4/5**

Un vérin a un piston de $D = 100$ mm, un jeu radial $h = 20$ µm et une longueur de guidage $L = 30$ mm. L'huile, à $\mu = 0{,}040$ Pa·s, est sous $\Delta p = 120$ bar. Immobile, le piston laisse fuir $Q_0 \approx 2{,}094 \times 10^{-6}$ m³/s.

Une charge enfonce maintenant le piston, à la vitesse $U$, vers la chambre sous pression, qui reste à 120 bar. On déroule le jeu en une fente plane de largeur $\pi D$. L'axe $x$ suit la fuite ; $y$ est la distance au cylindre fixe.

1. Simplifier l'équation de Navier-Stokes dans le jeu.
2. Montrer que $u(y) = -U \, \dfrac{y}{h} + \dfrac{\Delta p}{2 \, \mu \, L} \, y \, (h - y)$.
3. En déduire le débit de fuite $Q = \pi D \left(\dfrac{h^3 \, \Delta p}{12 \, \mu \, L} - \dfrac{U \, h}{2}\right)$.
4. Calculer la fuite pour $U = 0{,}1$ m/s.
5. Calculer la vitesse $U$ qui annulerait la fuite.

**Solution**

1. **Équation.** L'écoulement est permanent et parallèle à $x$ : l'inertie est nulle. Il reste $\mu \, u'' = \mathrm{d}p / \mathrm{d}x = -\Delta p / L$.

2. **Profil.** On intègre deux fois :

   $$u(y) = -\frac{\Delta p}{2 \, \mu \, L} \, y^2 + a \, y + c$$

   Sur le cylindre, $u(0) = 0$ donne $c = 0$. Sur le piston, $u(h) = -U$ donne $a = -U / h + \Delta p \, h / (2 \, \mu \, L)$. On regroupe les termes en $\Delta p$ et on trouve le profil demandé.

3. **Débit.** On intègre sur l'épaisseur, puis on multiplie par $\pi D$ :

   $$\int_0^h u \, \mathrm{d}y = -\frac{U \, h}{2} + \frac{\Delta p \, h^3}{12 \, \mu \, L}$$

4. **Fuite à 0,1 m/s.** Le piston ramène $\pi D \, U h / 2 \approx 0{,}314 \times 10^{-6}$ m³/s. Il reste $Q \approx 1{,}780 \times 10^{-6}$ m³/s, 15 % de moins qu'à l'arrêt.

5. **Fuite nulle.** On pose $Q = 0$ :

   $$U = \frac{h^2 \, \Delta p}{6 \, \mu \, L} = \frac{4 \times 10^{-10} \times 1{,}2 \times 10^7}{0{,}0072} \approx 0{,}667 \text{ m/s}$$

![Exercice 5 : profils de vitesse dans le jeu de 20 µm ; piston immobile, parabole de Poiseuille, fuite ≈ 2,094 × 10⁻⁶ m³/s ; piston enfoncé à 0,1 m/s, on ajoute un profil de Couette linéaire de 0 à −0,1 m/s, fuite ≈ 1,780 × 10⁻⁶ m³/s, 15 % de moins ; fuite nulle à U ≈ 0,667 m/s](img/nvs-couette-poiseuille.svg)

**Sur le graphe.**

- **La parabole grise.** C'est la fuite de Poiseuille, piston immobile.
- **La courbe bleue.** Le piston, qui s'enfonce à 0,1 m/s, entraîne l'huile proche de lui vers la chambre sous pression. La vitesse devient négative près du piston.
- **Interprétation.** Les deux écoulements s'additionnent, car l'équation est linéaire : le mouvement du piston peut freiner la fuite, jusqu'à l'annuler vers 0,667 m/s.

## Exercice 6 — La dérive de la presse

**Difficulté : 4/5**

Le plateau d'une presse repose sur un vérin de Ø 100 mm. La charge met la chambre basse sous 120 bar. Vanne fermée, l'huile de cette chambre fuit vers la chambre haute, à pression presque nulle. Elle passe par le jeu radial du piston : $h = 20$ µm sur 30 mm de guidage.

L'huile VG 46 est à 40 °C, $\mu = 0{,}040$ Pa·s et $\nu = 46 \times 10^{-6}$ m²/s.

![La presse hydraulique : vérin de Ø 100 mm sous 120 bar, qui porte une charge de ≈ 94,2 kN ; vanne fermée, l'huile fuit de la chambre basse, sous pression, vers la chambre haute par le jeu radial entre piston et cylindre, de 20 µm, sur une longueur de guidage de 30 mm ; huile de viscosité 0,040 Pa·s à 40 °C ; la presse descend lentement : c'est la dérive](img/nvs-montage.svg)

1. Calculer le débit de fuite.
2. Vérifier que l'écoulement dans le jeu est laminaire, avec $Re = v_j \times 2 h / \nu$.
3. Calculer la vitesse de descente de la presse, en mm/min, et la puissance perdue.
4. Le cahier des charges impose une dérive inférieure à 5 mm/min. Quel jeu maximal faut-il prescrire ?
5. Que devient la dérive au démarrage, avec l'huile à 5 °C, 8,7 fois plus visqueuse ?

**Solution**

1. **Fuite.** Le jeu annulaire se déroule en un jeu plan de largeur $\pi D$ :

   $$Q = \frac{\pi \, D \, h^3 \, \Delta p}{12 \, \mu \, L} = \frac{0{,}3142 \times 8 \times 10^{-15} \times 1{,}2 \times 10^7}{0{,}0144} \approx 2{,}094 \times 10^{-6} \text{ m}^3\text{/s}$$

   C'est 0,126 L/min.

2. **Régime.** $v_j = Q / (\pi D h) \approx 0{,}333$ m/s, donc $Re \approx 0{,}29$ : laminaire.

3. **Dérive.** $v = Q / S = 2{,}094 \times 10^{-6} / (7{,}854 \times 10^{-3}) \approx 2{,}67 \times 10^{-4}$ m/s, soit 16,0 mm/min. La puissance perdue vaut $P = \Delta p \, Q \approx 25$ W.

4. **Jeu maximal.** La dérive varie comme $h^3$ :

   $$h_{\max} = 20 \times \left(\frac{5}{16}\right)^{1/3} \approx 13{,}57 \text{ µm}$$

   On arrondit vers le bas : 13,5 µm au plus. Contrôle : $16 \times (13{,}5 / 20)^3 \approx 4{,}92$ mm/min, sous la limite.

5. **À froid.** La fuite est divisée par 8,7 : $16 / 8{,}7 \approx 1{,}84$ mm/min. L'huile froide masque le défaut.

![Dérive de la presse en fonction du jeu radial, à 120 bar et 40 °C : la fuite, Q = π D h³ Δp / (12 μ L), varie comme le cube du jeu ; à 20 µm, elle vaut ≈ 0,126 L/min et la presse descend de 16,0 mm/min, en dissipant ≈ 25 W ; pour rester sous 5 mm/min, il faut un jeu de 13,5 µm au plus (la limite coupe la courbe à ≈ 13,57 µm) ; à 5 °C, l'huile 8,7 fois plus visqueuse ramène la dérive à ≈ 1,84 mm/min](img/nvs-graphe-ex3.svg)

**Sur le graphe.**

- **La courbe rouge.** La dérive suit le cube du jeu : 16,0 mm/min à 20 µm, 54 mm/min à 30 µm.
- **La droite verte.** La limite de 5 mm/min coupe la courbe à ≈ 13,57 µm ; on prescrit 13,5 µm au plus.
- **Interprétation.** Un essai à froid passerait la réception, à ≈ 1,84 mm/min ; c'est à chaud qu'il faut contrôler la dérive.

## Exercice 7 — Quelle huile pour le palier de la pompe rapide (exercice pivot : l'équilibre thermique du film)

**Difficulté : 5/5**

Un palier lisse a un arbre de $D = 50$ mm, une longueur $L = 60$ mm et un jeu radial $h = 50$ µm. Il équipe une pompe qui tourne à 3 000 tr/min. La viscosité de l'huile baisse quand elle chauffe. On la modélise par $\mu(T) = \mu_{40} \, \mathrm{e}^{-\beta (T - 40)}$, avec $\beta = 0{,}035$ °C⁻¹.

Le palier évacue la chaleur vers l'air, à 25 °C, avec un coefficient $K = 2{,}5$ W/°C. On hésite entre deux huiles :

- **ISO VG 32.** $\mu_{40} = 0{,}028$ Pa·s.
- **ISO VG 68.** $\mu_{40} = 0{,}060$ Pa·s.

Le constructeur impose 75 °C au plus et une viscosité de service d'au moins 0,008 Pa·s.

![Exercice 7 : palier lisse de Ø 50 mm et 60 mm de long, jeu radial 50 µm, à 3 000 tr/min ; le film d'huile chauffe par frottement visqueux et le palier évacue K (T − 25) avec K = 2,5 W/°C ; huile VG 32 ou VG 68 ; limites : 75 °C au plus, 0,008 Pa·s au moins](img/nvs-palier-thermique.svg)

**Rappel.** [Exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) : la fonction $T \mapsto \mathrm{e}^{-\beta (T - 40)}$, avec $\beta > 0$, est strictement décroissante.

**Rappel.** [Dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md) : pour résoudre $f(T) = 0$ quand $f$ change de signe sur $[a \,; b]$, on coupe l'intervalle en deux. On garde la moitié où le signe change.

1. Montrer que la puissance dissipée vaut $P(T) = k \, \mu(T)$, avec $k = \omega^2 R^2 \, \pi D L / h$, puis calculer $k$.
2. Écrire l'équation $f(T) = 0$ de l'équilibre thermique.
3. Montrer qu'elle a une seule solution au-dessus de 25 °C.
4. Le programme ci-dessous trouve 70,2 °C pour la VG 32 et 84,3 °C pour la VG 68. Vérifier la première valeur.
5. Choisir l'huile.

**Solution**

1. **Puissance.** Dans le film de Couette, $\tau = \mu \, \omega R / h$. La force agit au rayon $R$ sur la surface $\pi D L$ :

   $$P = \tau \, \pi D L \, R \, \omega = \mu \, \frac{\omega^2 R^2 \, \pi D L}{h}$$

   Avec $\omega \approx 314{,}2$ rad/s, $k \approx 11\,627$ W/(Pa·s).

2. **Équilibre.** Le palier évacue ce qu'il produit :

   $$f(T) = k \, \mu_{40} \, \mathrm{e}^{-\beta (T - 40)} - K \, (T - 25) = 0$$

3. **Une seule solution.** Le premier terme décroît et le second croît : $f$ est continue et strictement décroissante. Elle est positive en 25 °C et négative en 150 °C : elle s'annule une seule fois.

4. **Contrôle pour la VG 32.** À 70,2 °C, $\mu \approx 0{,}00972$ Pa·s, donc $P \approx 113$ W. Le palier évacue $2{,}5 \times 45{,}2 = 113$ W : l'équilibre est vérifié.

5. **Choix.** La VG 68 porte le palier à 84,3 °C, au-dessus de 75 °C. La VG 32 respecte les deux limites : 70,2 °C et 0,0097 Pa·s.

**Décision : huile ISO VG 32.** L'huile la plus visqueuse frotte plus et chauffe davantage le palier.

```python run
from math import exp, pi

RADIUS, LENGTH, GAP = 0.025, 0.060, 50e-6  # palier, en m
OILS = {"VG 32": 0.028, "VG 68": 0.060}    # Pa·s à 40 °C

omega = 2 * pi * 3000 / 60
area = 2 * pi * RADIUS * LENGTH
k = omega ** 2 * RADIUS ** 2 * area / GAP

def viscosity(temperature, at_40):
    return at_40 * exp(-0.035 * (temperature - 40))

print(f"k = {k:.0f} W/(Pa·s)")
for name, at_40 in OILS.items():
    low, high = 25, 150
    for _ in range(60):
        middle = (low + high) / 2
        heat = k * viscosity(middle, at_40)
        if heat > 2.5 * (middle - 25):
            low = middle
        else:
            high = middle
    service = viscosity(low, at_40)
    good = low <= 75 and service >= 0.008
    line = f"{name} : {low:.1f} °C, {service:.4f} Pa·s, "
    line += f"{k * service:.1f} W, "
    line += "convient" if good else "à écarter"
    print(line.replace(".", ","))
```

![Exercice 7 : équilibre thermique du palier à 3 000 tr/min ; puissance produite par le film, k μ(T), décroissante, pour les huiles VG 32 et VG 68, et puissance évacuée, 2,5 (T − 25), croissante ; croisements à ≈ 70,2 °C, ≈ 113,1 W, pour la VG 32 et à ≈ 84,3 °C, ≈ 148,2 W, pour la VG 68 ; limite de 75 °C](img/nvs-palier-graphe.svg)

**Sur le graphe.**

- **Les deux courbes décroissantes.** C'est la chaleur produite par le film : elle baisse quand l'huile chauffe et devient plus fluide.
- **La droite verte.** C'est la chaleur évacuée, proportionnelle à l'écart avec l'air ambiant.
- **Les croisements.** Le palier se stabilise à ≈ 70,2 °C avec la VG 32 et à ≈ 84,3 °C avec la VG 68 ; la limite de 75 °C, en rouge, tranche.
- **Interprétation.** Une huile plus épaisse n'est pas toujours plus sûre : à grande vitesse, elle produit plus de chaleur qu'elle ne protège.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un film d'huile de 0,2 mm, de viscosité 0,05 Pa·s, sépare deux surfaces qui glissent à 2 m/s l'une sur l'autre. Calculez la contrainte de cisaillement.
2. L'usure fait passer le jeu d'un piston de 10 à 30 µm. Par combien la fuite est-elle multipliée ?
3. Inès affirme : « Dans un tube, en régime laminaire, la vitesse sur l'axe vaut deux fois la vitesse moyenne. » Vrai ou faux ? Justifiez par une phrase.
4. De l'eau longe une plaque à 0,5 m/s. Calculez l'épaisseur de la couche limite à 0,08 m du bord.
5. Cette question vient du cours sur la quantité de mouvement. Un jet de 3 kg/s à 20 m/s est renvoyé vers l'arrière par un auget fixe. Calculez la force sur l'auget.

**Solution**

1. **500 Pa.** On multiplie 0,05 par 2, puis on divise par 0,0002. À revoir : [La loi de Newton et l'écoulement de Couette](#la-loi-de-newton-et-l-ecoulement-de-couette).
2. **27.** Le jeu est multiplié par 3, et la fuite par le cube de 3. À revoir : [La fuite par un jeu étroit](#la-fuite-par-un-jeu-etroit).
3. **Vrai.** Le profil est une parabole de révolution, dont la moyenne est la moitié du maximum. À revoir : [L'écoulement de Poiseuille dans un tube](#l-ecoulement-de-poiseuille-dans-un-tube).
4. **2 mm.** Le nombre de Reynolds vaut 40 000, sa racine 200, et 5 fois 0,08 divisé par 200 donne 0,002 m. À revoir : [La couche limite laminaire sur une plaque](#la-couche-limite-laminaire-sur-une-plaque).
5. **120 N.** On multiplie 3 par 20, puis on double, car le jet repart en arrière. À revoir : [quantité de mouvement, pompe et réseau](quantite-mouvement-pompes-reseau.md).

## L'essentiel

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
- Image mentale : un paquet de cartes. La carte du bas reste collée à la table, celle du haut suit la main, et chaque carte freine sa voisine.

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

## Sources du cours

- [Christophe Ancey, *Mécanique des fluides*, chapitre 6 « Écoulements laminaires et turbulents », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre6.pdf) : preuves « Le profil de vitesse de Couette », « L'équation de Navier-Stokes dans un écoulement parallèle » et « L'épaisseur et le frottement de la couche limite ».
- [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf) : preuve « Le débit de fuite », et la formule $\lambda = 64 / Re$ en régime laminaire.
- [Alexandre Klein, « Notion de viscosité d'un fluide. Écoulements visqueux », École normale supérieure de Lyon, « Écoulement de Poiseuille cylindrique »](https://perso.ens-lyon.fr/alexandre.klein/LP/LP08-Notion%20de%20viscosite%20d%27un%20fluide,%20ecoulement%20visqueux/LP08_2018.pdf) : preuve « Le profil et le débit de Poiseuille ».
- [Kévin Doria, « Viscosité : Introduction aux couches limites laminaires », École normale supérieure Paris-Saclay et Éduscol](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/14389/14389-viscosite-introduction-aux-couches-limites-laminaires-ensps.pdf) : constantes de la preuve « L'épaisseur et le frottement de la couche limite ».

## Vidéos et liens

- [Vidéos : équations de Navier-Stokes expliquées (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quations+de+Navier-Stokes+explication+cours)
- [Vidéos : écoulement de Poiseuille et de Couette (YouTube)](https://www.youtube.com/results?search_query=%C3%A9coulement+de+Poiseuille+Couette+m%C3%A9canique+des+fluides)
- [Vidéos : couche limite de Blasius sur une plaque plane (YouTube)](https://www.youtube.com/results?search_query=couche+limite+Blasius+plaque+plane)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
