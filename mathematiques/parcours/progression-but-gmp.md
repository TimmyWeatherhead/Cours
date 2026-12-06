---
titre: Progression · BUT GMP
niveau: avance
tags: [parcours, progression, but-gmp]
ordre: 5
resume: Palier 3 : les fiches du programme national (F111 à F411) et les modules qui les utilisent.
---

> Objectif du palier : **faire converger les 5 fils rouges vers les mathématiques du métier**, en suivant le **programme officiel** (PPN du DUT GMP de 2010, module « Mathématiques et Statistiques »). Depuis 2021, le BUT GMP range les maths dans des « ressources » par semestre, avec des contenus proches : vérifie le programme de ton IUT.
>
> Chapitre d'exemple complet de ce palier (la charnière palier 2 → 3) : [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md).

# Le programme officiel en un coup d'œil

| Fiche | Semestre | Titre | Disciplines utilisatrices |
|---|---|---|---|
| **F111** | S1 | Dérivées et différentielles | Mécanique, DDS, Électricité, Automatismes |
| **F115** | S1 | Probabilités et statistiques | Mécanique, DDS, Électricité, **Métrologie, Qualité** |
| **F211** | S2 | Calcul intégral | Mécanique, DDS, Électricité |
| **F212** | S2 | Algèbre linéaire | Mécanique, DDS, Électricité, Automatismes |
| **F311** | S3 | Fonctions de plusieurs variables, incertitudes | Mécanique, DDS, Électricité, Automatismes, **Métrologie** |
| **F411** | S4 | Courbes | Mécanique, **CAO, FAO, Métrologie** |

Le PPN prévoit aussi en début de S1 un **module d'adaptation (F135)** pour les bacheliers technologiques : proportionnalités, fonctions trigonométriques (projections), calcul numérique, équations aux dimensions — c'est exactement le palier 1 de cette progression.

> Esprit officiel du module : *"donner la maîtrise des outils mathématiques utiles aux modules utilisateurs"* — les exemples d'application sont puisés dans les autres disciplines, l'abstraction pure est écartée. C'est le principe d'exercice pivot de cette progression.

```mermaid
flowchart TB
    subgraph S1["Semestre 1"]
        F111["F111 · Dérivées<br/>et différentielles"]
        F115["F115 · Probas<br/>et statistiques"]
    end
    subgraph S2["Semestre 2"]
        F211["F211 · Calcul<br/>intégral"]
        F212["F212 · Algèbre<br/>linéaire"]
    end
    subgraph S3["Semestre 3"]
        F311["F311 · Plusieurs<br/>variables,<br/>incertitudes"]
    end
    subgraph S4["Semestre 4"]
        F411["F411 · Courbes<br/>(CAO, FAO)"]
    end
    F111 --> F211
    F111 --> F311
    F211 --> F311
    F212 --> F311
    F111 --> F411
    F211 --> F411
    F212 --> F411
    click F111 href "../fil-1-linearite/derivees-differentielles.md"
    click F115 href "../fil-4-statistiques/estimation-tests-hypothese.md"
    click F211 href "../fil-1-linearite/calcul-integral.md"
    click F212 href "../fil-2-geometrie-vecteurs/algebre-lineaire.md"
    click F311 href "../fil-1-linearite/fonctions-plusieurs-variables.md"
    click F411 href "../fil-2-geometrie-vecteurs/courbes-parametrees.md"
```

---

# F111 · Dérivées et différentielles *(S1 — fil 1)*

> **Cours** : [Dérivées et différentielles (F111)](../fil-1-linearite/derivees-differentielles.md)

- **Prérequis** : dérivation du lycée (P2.2), trigonométrie (P2.9).
- **Extension** : calcul intégral (F211), fonctions de plusieurs variables (F311).
- **Application GMP** : vitesse et accélération, linéarisation autour d'un point de fonctionnement, propagation d'erreurs via la différentielle.
- **Programme officiel** : dérivée et **différentielle** ; **développement d'une fonction au voisinage d'un point** (approximation locale) ; fonctions trigonométriques directes et **inverses**, fonctions **hyperboliques**.
- **Formules clés** :

$$f(a + h) \approx f(a) + f'(a)\,h \qquad \mathrm{d}y = f'(x)\,\mathrm{d}x \qquad (\arcsin x)' = \frac{1}{\sqrt{1 - x^2}} \qquad \cosh^2 x - \sinh^2 x = 1$$

- **Schéma à produire** (l'approximation locale : la tangente remplace la courbe près du point de contact) :

```mermaid
flowchart TB
    C["Courbe f près de a"] --> T["Tangente en a :<br/>f(a + h) ≈<br/>f(a) + f′(a)·h"]
    T --> U["Usage : quand h<br/>est petit, calculer<br/>sur la tangente<br/>au lieu de la courbe"]
```

- **Exercice pivot** : un rayon usiné vaut $R = 25{,}0$ mm à $\pm 0{,}1$ mm près. Estimer l'incertitude sur l'aire $A = \pi R^2$ par la différentielle. *Rép. : $\mathrm{d}A = 2\pi R\,\mathrm{d}R \approx 15{,}7$ mm², soit $\pm 0{,}1 \times 2\pi \times 25 \approx \pm 15{,}7$ mm² (±0,8 % de l'aire, car l'erreur relative double : $\mathrm{d}A/A = 2\,\mathrm{d}R/R$).*

# F115 · Probabilités et statistiques *(S1 — fil 4)* ⭐ cœur du métier

> **Cours** : [Estimation et tests d'hypothèse (F115)](../fil-4-statistiques/estimation-tests-hypothese.md)

- **Prérequis** : loi binomiale et normale (P2.12).
- **Extension** : métrologie et contrôle qualité (modules métrologie/qualité), fonctions de plusieurs variables et incertitudes (F311), fiabilité.
- **Application GMP** : **contrôle qualité** (le PPN vise explicitement "les applications, en particulier en contrôle-qualité", avec tableur).
- **Programme officiel** : statistique descriptive et probabilités ; **loi binomiale, loi normale** ; **échantillonnage, estimation, tests d'hypothèse**.
- **Formules clés** :

$$\bar{x} = \frac{1}{n}\sum x_i \qquad s^2 = \frac{1}{n-1}\sum (x_i - \bar{x})^2 \qquad \text{estimation de } \mu : \quad \bar{x} \pm z\,\frac{s}{\sqrt{n}} \ (z = 1{,}96 \text{ à } 95\,\%)$$

- **Schéma à produire** (de l'échantillon à la décision) :

```mermaid
flowchart TB
    E["Échantillon de n pièces<br/>mesurées"] --> P["Paramètres : x̄, s"]
    P --> I["Intervalle de<br/>confiance sur μ"]
    I --> T{"Test : μ = cible ?<br/>comparer 2 machines ?"}
    T -- "oui" --> OK["Décision :<br/>process conforme"]
    T -- "non" --> KO["Décision :<br/>régler, recentrer"]
```

- **Exercice pivot** : sur 36 pièces, diamètre moyen 25,03 mm, écart-type 0,012 mm. Donner l'intervalle de confiance à 95 % de la moyenne et conclure sur la cible 25,00 mm. *Rép. : $25{,}03 \pm 1{,}96 \times 0{,}012/6 = 25{,}03 \pm 0{,}004$ → [25,026 ; 25,034], la cible 25,00 est hors intervalle : la machine est décentrée.*

# F211 · Calcul intégral *(S2 — fil 1)*

> **Cours** : [Calcul intégral (F211)](../fil-1-linearite/calcul-integral.md)

- **Prérequis** : F111, intégrales du lycée (P2.5).
- **Extension** : intégrales doubles et triples (F311), courbes (F411).
- **Application GMP** : travail et énergie, volumes et moments d'inertie, déformées de poutres (la RDM exige "intégrales simples et doubles").
- **Programme officiel** : **intégrale comme limite d'une somme** ; méthodes d'intégration (**par parties, changement de variable**) ; **convergence d'intégrales** (intégrales impropres — base de la fiabilité).
- **Formules clés** :

$$\int_a^b u\,\mathrm{d}v = [uv]_a^b - \int_a^b v\,\mathrm{d}u \qquad \int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda} \quad \text{(convergence — et } \text{MTBF} = 1/\lambda\text{ en fiabilité)}$$

- **Schéma à produire** : reprendre le découpage en rectangles du cours sur les [intégrales](../fil-1-linearite/integrales.md) et ajouter le cas $\int_0^{+\infty}$ : des rectangles jusqu'à l'infini dont la somme **reste finie**.
- **Exercice pivot** : la puissance d'un moteur suit $P(t) = 400\,e^{-t/30}$ (W) lors d'un démarrage. Énergie consommée sur les 2 premières minutes ? *Rép. : $\int_0^{120} P = 12000\,(1 - e^{-4}) \approx 11{,}78$ kJ.*

# F212 · Algèbre linéaire *(S2 — fil 2)*

> **Cours** : [Algèbre linéaire (F212) : résoudre, inverser, trouver les bonnes directions](../fil-2-geometrie-vecteurs/algebre-lineaire.md)

- **Prérequis** : matrices (P2.8), changement de base (voir [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md)).
- **Extension** : fonctions de plusieurs variables (F311), courbes (F411), mécanique (torseurs, RDM).
- **Application GMP** : changements de repères en 3D, systèmes linéaires d'équilibre (PFS), résistance des matériaux.
- **Programme officiel** : **espaces vectoriels** (opérations, sous-espaces, **bases**) ; opérations sur les **matrices** (addition, multiplication, produit, **inversion**) ; **réduction d'une matrice** (diagonalisation).
- **Formules clés** :

$$\vec{v}' = R\,\vec{v} \qquad A\vec{x} = \vec{b} \iff \vec{x} = A^{-1}\vec{b} \ (\text{si } \det A \ne 0) \qquad A = P\,D\,P^{-1}$$

- **Schéma à produire** : le chapitre pivot [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) (bases = flèches) prolongé en 3D : trois flèches $(\vec{i}, \vec{j}, \vec{k})$ tournées par une matrice $3 \times 3$, et la diagonalisation comme "trouver la base dans laquelle la matrice ne fait qu'allonger".
- **Exercice pivot** : trois appuis exercent les réactions $R_1, R_2, R_3$ sur une plaque ; le PFS donne $R_1 + R_2 + R_3 = 900$ N, $2R_1 + R_2 = 1200$ N, $R_2 + 3R_3 = 675$ N. Résoudre par la matrice inverse. *Rép. : $R_1 = 375$, $R_2 = 450$, $R_3 = 75$ N.*

# F311 · Fonctions de plusieurs variables et incertitudes *(S3 — fils 1 et 4)*

> **Cours** : [Fonctions de plusieurs variables (F311)](../fil-1-linearite/fonctions-plusieurs-variables.md)

- **Prérequis** : F111, F211, F212.
- **Extension** : optimisation, métrologie, calcul de volumes et centres de gravité.
- **Application GMP** : **incertitudes de mesure** (la variable dépend de plusieurs cotes), volume et centre de gravité d'une pièce, optimisation de paramètres d'usinage.
- **Programme officiel** : **dérivées partielles**, différentielle, forme différentielle, **maxima** d'une fonction ; **intégrales doubles et triples** (aires, volumes, centres de gravité, passage en **coordonnées polaires, cylindriques ou sphériques**) ; **incertitudes**.
- **Formules clés** :

$$\mathrm{d}f = \frac{\partial f}{\partial x}\,\mathrm{d}x + \frac{\partial f}{\partial y}\,\mathrm{d}y \qquad V = \iiint \mathrm{d}V \qquad \bar{x}_G = \frac{1}{V}\iiint x\,\mathrm{d}V$$

- **Schéma à produire** (l'incertitude qui se propage par les dérivées partielles) :

```mermaid
flowchart TB
    A["Cote x, incertitude dx"] --> F["f(x ; y) : volume,<br/>masse, résistance…"]
    B["Cote y, incertitude dy"] --> F
    F --> G["df = ∂f/∂x·dx + ∂f/∂y·dy<br/>chaque cote<br/>contribue à sa part"]
```

- **Exercice pivot** : un réservoir cylindrique a $r = 50 \pm 0{,}2$ mm et $h = 100 \pm 0{,}5$ mm. Incertitude sur le volume $V = \pi r^2 h$ ? *Rép. : $\partial V/\partial r = 2\pi r h$, $\partial V/\partial h = \pi r^2$ ; $\Delta V \approx 2\pi \cdot 50 \cdot 100 \cdot 0{,}2 + \pi \cdot 2500 \cdot 0{,}5 \approx 6283 + 3927 \approx 10\,200$ mm³, pour $V = \pi \cdot 2500 \cdot 100 \approx 785\,000$ mm³ (±1,3 %).*

# F411 · Courbes *(S4 — fils 2 et 3)*

> **Cours** : [Courbes paramétrées (F411) : trajectoires, longueur, courbure](../fil-2-geometrie-vecteurs/courbes-parametrees.md)

- **Prérequis** : F111, F211, F212.
- **Extension** : CAO/FAO (le PPN cite CAO, FAO, Métrologie comme disciplines utilisateurs), cinématique des mécanismes.
- **Application GMP** : trajectoires d'outils, courbes de Bézier en CAO, profils de came, mesure de profils.
- **Programme officiel** : étude et tracé d'une **courbe paramétrée** ou donnée par son **équation polaire** ; **longueur d'un arc** ; **courbure et torsion**.
- **Formules clés** :

$$\vec{r}(t) = \begin{pmatrix} x(t) \\ y(t) \\ z(t) \end{pmatrix} \qquad \ell = \int_{t_1}^{t_2} \lVert \vec{r}'(t) \rVert\,\mathrm{d}t \qquad \kappa = \frac{\lVert \vec{r}' \wedge \vec{r}'' \rVert}{\lVert \vec{r}' \rVert^3}$$

- **Schéma à produire** (du point tournant à la courbe) :

```mermaid
flowchart TB
    P["Cercle trigo : le point<br/>tournant (P2.9)"] --> Q["Courbe polaire :<br/>rayon qui varie<br/>en tournant"]
    Q --> R["Courbe paramétrée :<br/>x(t), y(t), z(t)<br/>dessinent l'outil<br/>en mouvement"]
    R --> S["Courbure : à quel point<br/>la trajectoire<br/>tourne — plus κ est<br/>grand, plus c'est serré"]
```

- **Exercice pivot** : un centre d'usinage suit la trajectoire $\vec{r}(t) = (10\cos t \,; 10\sin t \,; 2t)$ (mm). Nature de la trajectoire ? Longueur parcourue pour $t \in [0 \,; 2\pi]$ ? *Rép. : hélice circulaire ; $\lVert \vec{r}' \rVert = \sqrt{104}$, $\ell = 2\pi\sqrt{104} \approx 64{,}1$ mm.*

---

# Au-delà des fiches maths : les outils du métier dans les autres modules

Le PPN place certains outils mathématiques dans les **modules utilisateurs** plutôt que dans le module maths. Ils restent des maillons des fils rouges :

## Torseurs et statique *(via mécanique — fil 2)*

> **Cours** : [Torseurs et statique : les vecteurs qui poussent et qui tournent](../fil-2-geometrie-vecteurs/torseurs-statique.md)

- **Prérequis** : F212 (systèmes linéaires), produit scalaire (P2.6), espace (P2.7).
- **Formule clé** : $\mathcal{T} = \begin{Bmatrix} \vec{R} \\ \vec{M}(O) \end{Bmatrix}_B$, PFS : $\sum \vec{R} = \vec{0}$, $\sum \vec{M}(O) = \vec{0}$.
- **Schéma à produire** : solide avec résultante (flèche glissante) + moment (flèche tournante) ; changement de point $\vec{M}(P) = \vec{M}(O) + \vec{OP} \wedge \vec{R}$.

## MSP et capabilité *(via métrologie-qualité — fil 4)*

> **Cours** : [MSP et capabilité : piloter la production par les statistiques](../fil-4-statistiques/msp-capabilite.md)

- **Prérequis** : F115 (estimation, tests).
- **Formule clé** : $C_p = \dfrac{\text{IT}}{6\sigma}$, $C_{pk} = \min\left(\dfrac{\text{IT}_{\max} - \mu}{3\sigma} \,; \dfrac{\mu - \text{IT}_{\min}}{3\sigma}\right)$, seuil $1{,}33$.
- **Schéma à produire** : cloche de Gauss dans les limites de tolérance (capable) vs débordant (non capable) ; carte de contrôle UCL/LCL.

## Fiabilité *(via maintenance — fils 1 et 4)*

> **Cours** : [Fiabilité : R(t), MTBF et la courbe en baignoire](../fil-4-statistiques/fiabilite.md)

- **Prérequis** : F211 (intégrales impropres), F115 (lois).
- **Formule clé** : $R(t) = e^{-\lambda t}$, MTBF $= 1/\lambda$ ; courbe en baignoire du taux de défaillance.
- **Schéma à produire** : la courbe en baignoire (jeunesse → vie utile à taux constant λ → usure).

## Équations différentielles *(via électricité et mécanique — fil 1)*

> **Cours** : [Équations différentielles : prévoir comment un système évolue](../fil-1-linearite/equations-differentielles.md)

- **Prérequis** : F111, F211.
- **Formule clé** : $m\ddot{x} + c\dot{x} + kx = 0$, solution $x(t) = e^{-\lambda t}(A\cos\omega t + B\sin\omega t)$.
- **Schéma à produire** : système masse-ressort-amortisseur et réponse oscillante amortie.

## Transmissions, engrenages et vibrations *(via mécanique — fil 3)*

> **Cours** : [Transmissions, engrenages et vibrations : l'angle dans la machine](../fil-3-trigonometrie/transmissions-engrenages-vibrations.md)

- **Prérequis** : radians et cercle trigonométrique (P2.9), repères (P1.6), torseurs (fil 2).
- **Formule clé** : $i = Z_s/Z_e$, $C_s = iC_e\eta$, $x(t) = A\sin(\omega t + \varphi)$, $f_{\text{eng}} = NZ/60$, Bézier cubique $B(t)$.
- **Schéma à produire** : train d'engrenages comme chaîne de rapports multipliés ; vibration = projection du point tournant mis en temps.

## Moindres carrés et ajustement *(via métrologie — fil 5)*

> **Cours** : [Moindres carrés (F115) : ajuster une droite à des mesures](../fil-5-algorithmique/moindres-carres.md)

- **Prérequis** : dichotomie (P2.13), statistiques (P1.9), estimation (F115).
- **Formule clé** : $a = \frac{\text{cov}(x,y)}{\text{var}(x)}$, $b = \bar{y} - a\bar{x}$, $r^2$.
- **Schéma à produire** : nuage de points bruités, droite optimale, résidus en flèches verticales.

---

> Annuaire complet des sites de cours, exercices corrigés, DS/DM et annales : [Ressources maths : où chercher](ressources.md). Les ressources spécifiques au BUT GMP y sont dans la section "Pour le niveau BUT GMP".
