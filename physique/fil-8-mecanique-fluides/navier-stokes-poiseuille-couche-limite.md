---
titre: Équations de Navier-Stokes, écoulements de Couette et de Poiseuille, couche limite
niveau: expert
classe: BAC+4
tags: [master, mécanique des fluides, Navier-Stokes, viscosité dynamique, Couette, Poiseuille, fuite par un jeu, couche limite, lubrification]
ordre: 5
resume: Les équations de Navier-Stokes écrivent le principe fondamental de la dynamique pour une particule de fluide newtonien incompressible, ρ Dv/Dt = − grad p + ρ g + μ Δv, avec div v = 0. Elles se résolvent à la main dans quelques cas : l'écoulement de Couette entre deux plaques, τ = μ U / h ; l'écoulement de Poiseuille dans un tube, Q = π R⁴ Δp / (8 μ L), qui démontre λ = 64 / Re ; la fuite par un jeu, en h³. Près d'une paroi, la viscosité n'agit que dans une couche limite d'épaisseur δ = 5 x / √Re_x.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [quantité de mouvement, pompe et réseau](quantite-mouvement-pompes-reseau.md) (BUT), [fluides réels et pertes de charge](pertes-de-charge-fluides-reels.md) (BUT) · outil maths : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), [intégrales](../../mathematiques/fil-1-linearite/integrales.md) · **Sert à** : la lubrification des guidages et des paliers, les fuites des composants hydrauliques, la simulation numérique des écoulements

# Ce que la notion représente

## La viscosité, un frottement entre couches

Le cours sur les [pertes de charge](pertes-de-charge-fluides-reels.md) mesurait l'effet de la viscosité par un coefficient global, $\lambda$. Ce cours descend à l'échelle du fluide. Entre deux couches qui glissent l'une sur l'autre, la viscosité crée une **contrainte de cisaillement** $\tau$, proportionnelle à la vitesse de glissement : c'est la loi de Newton des fluides, $\tau = \mu \, \mathrm{d}u / \mathrm{d}y$. Le coefficient $\mu$ est la **viscosité dynamique**, en Pa·s ; la viscosité cinématique en découle, $\nu = \mu / \rho$.

Un fluide qui suit cette loi est dit **newtonien** : l'eau, l'air, les huiles minérales. Pour une huile ISO VG 46 à 40 °C, $\mu = 46 \times 10^{-6} \times 870 \approx 0{,}040$ Pa·s.

![Écoulement de Couette entre deux plaques : la plaque du bas est fixe, celle du haut glisse à la vitesse U ; le fluide colle aux deux parois, sa vitesse varie en ligne droite de 0 à U sur l'épaisseur h ; la contrainte de cisaillement τ = μ du/dy = μ U / h est la même partout ; pour une huile de viscosité 0,040 Pa·s, un film de 0,1 mm et 1 m/s, τ = 400 Pa](img/nvs-couette.svg)

::: facile
Dans un liquide, les couches glissent les unes sur les autres.
Ce glissement crée un frottement.
Plus le liquide est épais, plus ce frottement est fort.
:::

## Le principe fondamental de la dynamique pour un fluide

Une particule de fluide obéit, comme un solide, au [principe fondamental de la dynamique](../fil-2-mouvement/dynamique-solide.md) : sa masse fois son accélération égale la somme des forces. Par unité de volume, ces forces sont la pression, qui pousse des fortes vers les faibles pressions, le poids et la viscosité, qui freine une particule plus rapide que ses voisines. Écrit ainsi, c'est l'**équation de Navier-Stokes**. Avec la conservation de la masse, $\mathrm{div} \, \vec v = 0$, elle décrit tout écoulement d'un fluide newtonien incompressible.

Sans viscosité, elle devient l'équation d'Euler, dont on tire le théorème de [Bernoulli](bernoulli-fluide-parfait.md). Le nombre de Reynolds mesure le rapport entre le terme d'inertie et le terme visqueux.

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

À grand nombre de Reynolds, la viscosité n'agit plus partout : loin des parois, le fluide se comporte presque comme un fluide parfait. Toute la variation de vitesse se concentre dans une couche mince collée à la paroi, la **couche limite**. Son épaisseur croît avec la distance au bord d'attaque ; elle reste laminaire puis devient turbulente.

![Couche limite sur une plaque plane : loin de la plaque, le fluide garde sa vitesse U ; près de la paroi, il est freiné dans une couche mince dont l'épaisseur croît avec la distance x au bord d'attaque, δ = 5 x / √Re_x en régime laminaire ; vers Re_x = 5 × 10⁵, la couche limite devient turbulente et s'épaissit plus vite ; pour de l'eau à 1 m/s, à 0,2 m du bord, Re_x = 2 × 10⁵ et δ = 2,24 mm](img/nvs-couche.svg)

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
- **Résultat.** $Q = \pi \times 0{,}008^4 \times 10^5 / (8 \times 0{,}040 \times 5) \approx 8{,}04 \times 10^{-4}$ m³/s, soit 48,3 L/min et une vitesse moyenne de 4,0 m/s.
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
- **Résultat.** $Re_x = 2 \times 10^5$ ; $\delta = 5 \times 0{,}2 / 447{,}2 \approx 2{,}24$ mm.
- **Interprétation.** Sur 20 cm, toute la viscosité agit dans 2 mm : au-delà, l'eau s'écoule comme un fluide parfait.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\mu$ | viscosité dynamique, en Pa·s | 0,040 pour l'huile VG 46 à 40 °C |
| $\tau$ | contrainte de cisaillement, en Pa | 400 Pa dans un film de 0,1 mm à 1 m/s |
| $\tau_p$ | contrainte à la paroi d'un tube, en Pa | 80 Pa dans le tube d'huile |
| $h$ | jeu ou épaisseur de film, en m | 20 µm entre piston et cylindre |
| $\delta$ | épaisseur de la couche limite, en m | 2,24 mm à 0,2 m du bord |
| $C_f$ | coefficient de frottement moyen | 0,00297 à $Re_L = 2 \times 10^5$ |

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

**Étape 2, le profil.** Avec $\tau = -\mu \, \mathrm{d}u / \mathrm{d}r$ et $u(R) = 0$ :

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

> **Piège n°2** : oublier le cube du jeu. Une fuite par un jeu varie comme $h^3$ : un jeu passé de 20 à 30 µm par usure multiplie la fuite par 3,4, pas par 1,5.

> **Piège n°3** : confondre viscosité dynamique et cinématique dans Navier-Stokes. Le terme visqueux s'écrit $\mu \Delta \vec v$, avec $\mu$ en Pa·s ; on n'utilise $\nu = \mu / \rho$ qu'après avoir divisé toute l'équation par $\rho$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le frottement de la glissière lubrifiée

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
mu, surface, vitesse = 0.040, 0.5, 0.2            # Pa·s, m², m/s

for film_mm in (0.05, 0.025, 0.1):
    contrainte = mu * vitesse / (film_mm * 1e-3)
    force = contrainte * surface
    print(f"h = {film_mm} mm : tau = {contrainte:.0f} Pa, F = {force:.0f} N, P = {force * vitesse:.0f} W")
```

![Glissière lubrifiée d'une machine : la table de 0,5 m² glisse à 0,2 m/s sur un film d'huile de viscosité 0,040 Pa·s ; la force de frottement visqueux vaut F = μ U S / h, inversement proportionnelle à l'épaisseur du film : 80 N pour 0,05 mm, 40 N pour 0,1 mm, 160 N pour 0,025 mm ; à 0,05 mm, la puissance dissipée vaut 16 W](img/nvs-graphe-ex1.svg)

**Sur le graphe.**

- **L'hyperbole.** La force est inversement proportionnelle à l'épaisseur du film.
- **Le point rouge.** À 0,05 mm, 80 N.
- **Interprétation.** Un film trop mince fait vite monter le frottement ; trop mince encore, il se rompt et les surfaces se touchent : c'est le grippage.

## Exercice 2 — La couche limite sur la tôle de capotage

L'air de refroidissement d'une armoire électrique, $\nu = 15 \times 10^{-6}$ m²/s, $\rho = 1{,}2$ kg/m³, longe une tôle plane de 0,6 m de long et 0,4 m de large à 5 m/s.

1. Calculer le nombre de Reynolds en bout de tôle. La couche limite est-elle laminaire ?
2. Calculer l'épaisseur de la couche limite en bout de tôle et la distance où commencerait la transition.
3. Calculer la traînée de frottement sur une face.

**Solution**

1. $Re_L = 5 \times 0{,}6 / (15 \times 10^{-6}) = 2 \times 10^5 < 5 \times 10^5$ : laminaire.

2. $\delta = 5 \times 0{,}6 / \sqrt{2 \times 10^5} \approx 6{,}71$ mm ; transition à $x = 5 \times 10^5 \times 15 \times 10^{-6} / 5 = 1{,}5$ m.

3. $C_f = 1{,}328 / \sqrt{2 \times 10^5} \approx 0{,}00297$ ; $F = 0{,}00297 \times 0{,}6 \times 25 \times 0{,}24 \approx 0{,}0107$ N.

::: demonstration

**Données.** $U = 5$ m/s ; $L = 0{,}6$ m ; largeur 0,4 m ; $\nu = 15 \times 10^{-6}$ m²/s ; $\rho = 1{,}2$ kg/m³.

:::: calcul Régime et épaisseur
- [3] Le nombre de Reynolds local fixe le régime et l'épaisseur de la couche limite laminaire :

  $$Re_x = \frac{U \, x}{\nu} \qquad \delta = \frac{5 \, x}{\sqrt{Re_x}} \qquad x_c = \frac{5 \times 10^5 \, \nu}{U}$$

- [4] $Re_L = 2 \times 10^5$ ; $\sqrt{Re_L} \approx 447{,}2$ ; $\delta = 3 / 447{,}2 \approx 6{,}71 \times 10^{-3}$ m ; $x_c = 7{,}5 / 5 = 1{,}5$ m.
- [1] La couche limite reste laminaire sur toute la tôle et atteint 6,71 mm.

::::

:::: calcul Traînée de frottement
- [3] Le coefficient de frottement moyen de Blasius multiplie la pression dynamique et la surface :

  $$C_f = \frac{1{,}328}{\sqrt{Re_L}} \qquad F = C_f \, \frac{\rho \, U^2}{2} \, S$$

- [4] $C_f = 1{,}328 / 447{,}2 \approx 2{,}97 \times 10^{-3}$ ; $\rho U^2 / 2 = 15$ Pa ; $S = 0{,}24$ m² ; $F = 2{,}97 \times 10^{-3} \times 15 \times 0{,}24 \approx 0{,}0107$ N.
- [1] La traînée de frottement vaut 0,0107 N par face.

::::

**Conclusion.** La couche limite reste laminaire, épaisse de 6,71 mm en bout de tôle ; la transition n'arriverait qu'à 1,5 m ; la traînée de frottement, 0,0107 N, est négligeable, mais l'épaisseur de la couche limite règle l'échange de chaleur avec la tôle.

:::

```python run
from math import sqrt

nu, rho, vitesse = 15e-6, 1.2, 5.0                # m²/s, kg/m³, m/s
longueur, largeur = 0.6, 0.4                      # m
RE_TRANSITION = 5e5

reynolds = vitesse * longueur / nu
epaisseur = 5 * longueur / sqrt(reynolds)
cf = 1.328 / sqrt(reynolds)
trainee = cf * rho * vitesse**2 / 2 * longueur * largeur
print(f"Re_L = {reynolds:.0f}, delta = {1000 * epaisseur:.2f} mm")
print(f"transition à {RE_TRANSITION * nu / vitesse:.1f} m, Cf = {cf:.5f}, F = {trainee:.4f} N")
```

![Épaisseur de la couche limite d'air sur la tôle de capotage, à 5 m/s, ν = 15 × 10⁻⁶ m²/s : δ = 5 x / √Re_x croît comme la racine de x ; au bout de la tôle, à 0,6 m, Re_L = 2 × 10⁵ et δ = 6,71 mm ; la transition vers la turbulence n'arriverait qu'à x = 1,5 m ; coefficient de frottement moyen 0,00297, traînée de frottement 0,0107 N par face](img/nvs-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe.** L'épaisseur croît comme $\sqrt{x}$ : vite près du bord d'attaque, puis plus lentement.
- **Le point.** En bout de tôle, 6,71 mm.
- **Interprétation.** Pour mieux refroidir, on coupe la tôle en ailettes courtes : chaque bord d'attaque recommence une couche limite mince, qui échange mieux la chaleur.

## Exercice 3 — La dérive de la presse (exercice pivot : tolérancer le jeu du piston)

La presse hydraulique du fil 7 a un vérin de Ø 100 mm qui tient 94,2 kN sous 120 bar. Vanne fermée, l'huile de la chambre haute fuit vers la chambre basse, à pression presque nulle, par le jeu radial entre piston et cylindre : $h = 20$ µm sur une longueur de guidage de 30 mm. L'huile VG 46 est à 40 °C, $\mu = 0{,}040$ Pa·s, $\nu = 46 \times 10^{-6}$ m²/s.

![La presse hydraulique : vérin de Ø 100 mm sous 120 bar, qui tient 94,2 kN ; vanne fermée, l'huile fuit de la chambre haute vers la chambre basse par le jeu radial entre piston et cylindre, de 20 µm, sur une longueur de guidage de 30 mm ; huile de viscosité 0,040 Pa·s à 40 °C ; la presse descend lentement : c'est la dérive](img/nvs-montage.svg)

1. Calculer le débit de fuite et vérifier que l'écoulement dans le jeu est laminaire.
2. Calculer la vitesse de descente de la presse, en mm/min, et la puissance perdue.
3. Le cahier des charges impose une dérive inférieure à 5 mm/min. Quel jeu maximal faut-il prescrire ?
4. Que devient la dérive au démarrage, avec l'huile à 10 °C, 8,7 fois plus visqueuse ?

**Solution**

1. $Q = \pi \times 0{,}1 \times (2 \times 10^{-5})^3 \times 120 \times 10^5 / (12 \times 0{,}040 \times 0{,}03) \approx 2{,}09 \times 10^{-6}$ m³/s, soit 0,126 L/min ; vitesse dans le jeu 0,333 m/s, $Re = 0{,}333 \times 4 \times 10^{-5} / 46 \times 10^{-6} \approx 0{,}29$ : laminaire.

2. $v = Q / S = 2{,}094 \times 10^{-6} / 7{,}854 \times 10^{-3} \approx 2{,}67 \times 10^{-4}$ m/s, soit 16,0 mm/min ; $P = \Delta p \, Q \approx 25$ W.

3. La dérive varie comme $h^3$ : $h_{\max} = 20 \times (5 / 16)^{1/3} \approx 13{,}6$ µm.

4. La fuite est divisée par 8,7 : 1,84 mm/min.

::: demonstration

**Données.** $D = 0{,}1$ m ; $h = 2 \times 10^{-5}$ m ; $L = 0{,}03$ m ; $\Delta p = 120 \times 10^5$ Pa ; $\mu = 0{,}040$ Pa·s ; $\nu = 46 \times 10^{-6}$ m²/s.

:::: calcul Fuite et régime
- [3] Le jeu annulaire se déroule en un jeu plan de largeur $\pi D$ ; la vitesse moyenne et le nombre de Reynolds se calculent sur l'épaisseur $2 h$ :

  $$Q = \frac{\pi \, D \, h^3 \, \Delta p}{12 \, \mu \, L} \qquad v_j = \frac{Q}{\pi \, D \, h} \qquad Re = \frac{v_j \, 2 h}{\nu}$$

- [4] $Q = 0{,}3142 \times 8 \times 10^{-15} \times 1{,}2 \times 10^7 / 0{,}0144 \approx 2{,}094 \times 10^{-6}$ m³/s ; $v_j = 2{,}094 \times 10^{-6} / 6{,}283 \times 10^{-6} \approx 0{,}333$ m/s ; $Re \approx 0{,}29$.
- [1] La fuite vaut 0,126 L/min, en régime laminaire.

::::

:::: calcul Dérive et puissance
- [3] Le volume qui fuit chaque seconde quitte la chambre haute, de section $S$ ; la puissance perdue est la chute de pression fois le débit :

  $$v_{\text{dérive}} = \frac{Q}{S} \qquad P = \Delta p \, Q$$

- [4] $S = 7{,}854 \times 10^{-3}$ m² ; $v_{\text{dérive}} \approx 2{,}667 \times 10^{-4}$ m/s, soit 16,0 mm/min ; $P = 1{,}2 \times 10^7 \times 2{,}094 \times 10^{-6} \approx 25$ W.
- [1] La presse descend de 16,0 mm par minute.

::::

:::: calcul Jeu maximal et huile froide
- [3] La dérive est proportionnelle à $h^3 / \mu$ :

  $$h_{\max} = h \left(\frac{v_{\text{max}}}{v_{\text{dérive}}}\right)^{1/3} \qquad v_{10} = \frac{v_{\text{dérive}}}{8{,}7}$$

- [4] $h_{\max} = 20 \times (5 / 16)^{1/3} = 20 \times 0{,}6786 \approx 13{,}6$ µm ; $v_{10} = 16 / 8{,}7 \approx 1{,}84$ mm/min.
- [2] Vérification : à 13,6 µm, $16 \times (13{,}57 / 20)^3 \approx 5{,}0$ mm/min.
- [1] On prescrit un jeu radial de 13,6 µm au plus.

::::

**Conclusion.** Avec 20 µm de jeu, la presse dérive de 16,0 mm/min et chauffe l'huile de 25 W ; pour tenir 5 mm/min, le jeu radial doit rester sous 13,6 µm, ou il faut un joint. À froid, l'huile visqueuse masque le défaut : 1,84 mm/min seulement.

:::

```python run
from math import pi

mu, nu = 0.040, 46e-6                             # Pa·s, m²/s
diametre, jeu, longueur, delta_p = 0.1, 20e-6, 0.03, 120e5   # m, m, m, Pa
DERIVE_MAX = 5.0                                  # mm/min
RAPPORT_FROID = 8.7                               # viscosité à 10 °C / à 40 °C

fuite = pi * diametre * jeu**3 * delta_p / (12 * mu * longueur)
reynolds = fuite / (pi * diametre * jeu) * 2 * jeu / nu
derive = fuite / (pi * diametre**2 / 4) * 60000   # mm/min
jeu_max = jeu * (DERIVE_MAX / derive) ** (1 / 3)
print(f"Q = {60000 * fuite:.3f} L/min, Re = {reynolds:.2f}, P = {delta_p * fuite:.0f} W")
print(f"dérive = {derive:.1f} mm/min, jeu max = {1e6 * jeu_max:.1f} µm, à froid = {derive / RAPPORT_FROID:.2f} mm/min")
```

![Dérive de la presse en fonction du jeu radial, à 120 bar et 40 °C : la fuite, Q = π D h³ Δp / (12 μ L), varie comme le cube du jeu ; à 20 µm, elle vaut 0,126 L/min et la presse descend de 16,0 mm/min, en dissipant 25 W ; pour rester sous 5 mm/min, il faut un jeu de 13,6 µm au plus ; à 10 °C, l'huile 8,7 fois plus visqueuse ramène la dérive à 1,84 mm/min](img/nvs-graphe-ex3.svg)

**Sur le graphe.**

- **La courbe rouge.** La dérive suit le cube du jeu : 16,0 mm/min à 20 µm, 54 mm/min à 30 µm.
- **La droite verte.** La limite de 5 mm/min coupe la courbe à 13,6 µm.
- **Interprétation.** Un essai à froid passerait la réception, à 1,84 mm/min ; c'est à chaud qu'il faut contrôler la dérive.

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
| Frottement d'un film lubrifiant | Couette, $F = \mu U S / h$ | Exercice 1 |
| Débit laminaire dans un tube | Poiseuille, $Q = \pi R^4 \Delta p / (8 \mu L)$ | Exemple travaillé |
| Démontrer $\lambda = 64 / Re$ | profil parabolique et Darcy-Weisbach | Exemple travaillé |
| Épaisseur et frottement d'une couche limite | Blasius, $\delta = 5 x / \sqrt{Re_x}$ | Exercice 2 |
| Fuite et tolérance d'un jeu | $Q = \pi D h^3 \Delta p / (12 \mu L)$ | Exercice 3 |

# Ressources et liens

- [Vidéos : équations de Navier-Stokes expliquées (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quations+de+Navier-Stokes+explication+cours)
- [Vidéos : écoulement de Poiseuille et de Couette (YouTube)](https://www.youtube.com/results?search_query=%C3%A9coulement+de+Poiseuille+Couette+m%C3%A9canique+des+fluides)
- [Vidéos : couche limite de Blasius sur une plaque plane (YouTube)](https://www.youtube.com/results?search_query=couche+limite+Blasius+plaque+plane)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
