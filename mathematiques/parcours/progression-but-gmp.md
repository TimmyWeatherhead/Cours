---
titre: Progression · BUT GMP
niveau: avance
tags: [parcours, progression, but-gmp]
ordre: 5
resume: Palier 3 : les ressources du programme national du BUT GMP (mathématiques, métrologie, organisation industrielle) et les cours qui les traitent.
---

> Objectif du palier : **faire converger les 7 fils rouges vers les mathématiques du métier**, en suivant le **programme officiel** : le programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022, annexe 10 : les trois années). Le BUT range les maths dans des **ressources** par semestre (R1.03, R2.04, R3.04 « Mathématiques appliquées et outils scientifiques »), à côté des ressources qui les utilisent (R1.07 et R2.08 « Métrologie », R2.09 « Organisation et pilotage industriel », mécanique).
>
> Les **fiches F111 à F411** de l'ancien PPN du DUT GMP (2010) restent citées comme **repères** : elles détaillent les contenus, et beaucoup de manuels sont encore rangés ainsi. Vérifie la répartition exacte dans ton IUT : chaque établissement adapte une part du programme.
>
> Chapitre d'exemple complet de ce palier (la charnière palier 2 → 3) : [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md).

# Le programme officiel en un coup d'œil

| Ressource | Semestre | Contenus des cours | Repère (PPN 2010) |
|---|---|---|---|
| **R1.03** | S1 | Dérivées, différentielles, Taylor ; loi normale, estimation, tests ; moindres carrés | F111, F115 |
| **R1.03 puis R2.04** | S1-S2 | Calcul intégral | F211 |
| **R2.04** | S2 | Algèbre linéaire : matrices, systèmes ; équations différentielles (avec R3.04) | F212, F211 |
| **R3.04** | S3 | Fonctions de plusieurs variables, incertitudes | F311 |
| maths de 2e année | S3-S4 | Courbes paramétrées (trajectoires d'outil en FAO) | F411 |
| **R1.07 et R2.08** « Métrologie » | S1-S2 | Incertitude de mesure, MMT, état de surface, conformité | F115, F334 |
| **R2.09** « Organisation et pilotage industriel » | S2 | Ordonnancement, stocks, programmation linéaire, files d'attente | F233 |
| Mécanique ; compétence « Exploiter » | selon les ressources | Torseurs, transmissions ; MSP, fiabilité | F321, F334 |

Les cours de remise à niveau du palier 1 (proportionnalité, trigonométrie du triangle, calcul littéral) servent aux bacheliers technologiques en début de S1 : c'était le **module d'adaptation F135** du PPN de 2010.

> Esprit du programme : les mathématiques sont des **outils au service des compétences** du métier (concevoir, industrialiser, exploiter). Les exemples d'application sont puisés dans les autres disciplines, l'abstraction pure est écartée. C'est le principe d'exercice pivot de cette progression.

```mermaid
flowchart TB
    subgraph S1["Semestre 1 · R1.03"]
        F111["Dérivées<br/>et différentielles"]
        F115["Loi normale,<br/>estimation, tests"]
    end
    subgraph S2["Semestre 2 · R2.04"]
        F211["Calcul<br/>intégral"]
        F212["Algèbre<br/>linéaire"]
    end
    subgraph S3["Semestre 3 · R3.04"]
        F311["Plusieurs<br/>variables,<br/>incertitudes"]
    end
    subgraph S4["2e année"]
        F411["Courbes<br/>(CAO, FAO)"]
    end
    subgraph MET["R1.07 · R2.08 Métrologie"]
        M7["Incertitude,<br/>MMT, conformité"]
    end
    subgraph ORG["R2.09 Organisation"]
        G6["PERT, stocks,<br/>programmation<br/>linéaire"]
    end
    F111 --> F211
    F111 --> F311
    F211 --> F311
    F212 --> F311
    F111 --> F411
    F211 --> F411
    F212 --> F411
    F115 --> M7
    F311 --> M7
    F212 --> G6
    click F111 href "../fil-1-linearite/derivees-differentielles.md"
    click F115 href "../fil-4-statistiques/loi-normale-echantillonnage.md"
    click F211 href "../fil-1-linearite/calcul-integral.md"
    click F212 href "../fil-2-geometrie-vecteurs/algebre-lineaire.md"
    click F311 href "../fil-1-linearite/fonctions-plusieurs-variables.md"
    click F411 href "../fil-2-geometrie-vecteurs/courbes-parametrees.md"
    click M7 href "../fil-7-dimensionnel/incertitude-gum-budget.md"
    click G6 href "../fil-6-graphes-reseaux/graphes-ordonnancement-pert.md"
```

---

# R1.03 · Dérivées et différentielles *(S1 — fil 1 · repère F111)*

> **Cours** : [Dérivées et différentielles (F111)](../fil-1-linearite/derivees-differentielles.md), puis [Formule de Taylor : remplacer une fonction par un polynôme](../fil-1-linearite/formule-taylor.md)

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

# R1.03 · Loi normale et échantillonnage *(S1 — fil 4 · repère F115)*

> **Cours** : [Loi normale et échantillonnage](../fil-4-statistiques/loi-normale-echantillonnage.md)

- **Prérequis** : loi binomiale (P2.12), écart type (P1.9), intégrales (P2.5).
- **Pourquoi ici** : la loi normale ne figure pas au programme de spécialité de terminale (2019) ; elle s'étudie en BAC+1. C'est la porte d'entrée de toute la statistique du métier.
- **Extension** : estimation et tests (ci-dessous), MSP et capabilité, chaînes de cotes statistiques, incertitude de mesure.
- **Application GMP** : dispersion naturelle d'une cote usinée, « les machines produisent selon la cloche de Gauss ».
- **Formules clés** :

$$Z = \frac{X - \mu}{\sigma} \sim \mathcal{N}(0 \,; 1) \qquad P(\mu - 3\sigma \le X \le \mu + 3\sigma) \approx 0{,}997 \qquad \sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$$

- **Schéma à produire** (la cloche et ses zones) :

```mermaid
flowchart TB
    B["Courbe en cloche<br/>centrée en μ"] --> Z1["±1σ : 68 % des pièces"]
    B --> Z2["±2σ : 95 %"]
    B --> Z3["±3σ : 99,7 %<br/>= base de la carte<br/>de contrôle"]
```

- **Exercice pivot** : une cote usinée suit $\mathcal{N}(25{,}00 \,; 0{,}01^2)$. Le tolérancement est $[24{,}97 \,; 25{,}03]$. Quelle proportion de pièces est théoriquement conforme ? *Rép. : $25{,}03 = \mu + 3\sigma$ et $24{,}97 = \mu - 3\sigma$, donc environ 99,7 %.*
- **Ressources vidéo** : [YouTube — loi normale](https://www.youtube.com/results?search_query=loi+normale+cours)

# R1.03 · Estimation et tests *(S1 — fil 4 · repère F115)* ⭐ cœur du métier

> **Cours** : [Estimation et tests d'hypothèse (F115)](../fil-4-statistiques/estimation-tests-hypothese.md)

- **Prérequis** : loi binomiale (P2.12), loi normale (R1.03, ci-dessus).
- **Extension** : métrologie et contrôle qualité (modules métrologie/qualité), fonctions de plusieurs variables et incertitudes (F311), fiabilité.
- **Application GMP** : **contrôle qualité** (la fiche F115 du PPN de 2010 visait déjà « les applications, en particulier en contrôle-qualité », avec tableur).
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

- **Exercice pivot** : sur 36 pièces, diamètre moyen 25,03 mm, écart type 0,012 mm. Donner l'intervalle de confiance à 95 % de la moyenne et conclure sur la cible 25,00 mm. *Rép. : $25{,}03 \pm 1{,}96 \times 0{,}012/6 = 25{,}03 \pm 0{,}004$ → [25,026 ; 25,034], la cible 25,00 est hors intervalle : la machine est décentrée.*

# R1.03 puis R2.04 · Calcul intégral *(S1-S2 — fil 1 · repère F211)*

> **Cours** : [Calcul intégral (F211)](../fil-1-linearite/calcul-integral.md)

- **Prérequis** : F111, intégrales du lycée (P2.5).
- **Extension** : intégrales doubles et triples (F311), courbes (F411).
- **Application GMP** : travail et énergie, volumes et moments d'inertie, déformées de poutres (la RDM exige "intégrales simples et doubles").
- **Programme officiel** : **intégrale comme limite d'une somme** ; méthodes d'intégration (**par parties, changement de variable**) ; **convergence d'intégrales** (intégrales impropres — base de la fiabilité).
- **Formules clés** :

$$\int_a^b u\,\mathrm{d}v = [uv]_a^b - \int_a^b v\,\mathrm{d}u \qquad \int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda} \quad \text{(convergence — et } \text{MTBF} = 1/\lambda\text{ en fiabilité)}$$

- **Schéma à produire** : reprendre le découpage en rectangles du cours sur les [intégrales](../fil-1-linearite/integrales.md) et ajouter le cas $\int_0^{+\infty}$ : des rectangles jusqu'à l'infini dont la somme **reste finie**.
- **Exercice pivot** : la puissance d'un moteur suit $P(t) = 400\,e^{-t/30}$ (W) lors d'un démarrage. Énergie consommée sur les 2 premières minutes ? *Rép. : $\int_0^{120} P = 12000\,(1 - e^{-4}) \approx 11{,}78$ kJ.*

# R2.04 · Algèbre linéaire *(S2 — fil 2 · repère F212)*

> **Cours** : [Algèbre linéaire (F212) : résoudre, inverser, trouver les bonnes directions](../fil-2-geometrie-vecteurs/algebre-lineaire.md)

- **Prérequis** : matrices (P2.8), changement de base (voir [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md)).
- **Extension** : fonctions de plusieurs variables (F311), courbes (F411), mécanique (torseurs, RDM).
- **Application GMP** : changements de repères en 3D, systèmes linéaires d'équilibre (PFS), résistance des matériaux.
- **Programme officiel** : **espaces vectoriels** (opérations, sous-espaces, **bases**) ; opérations sur les **matrices** (addition, multiplication, produit, **inversion**) ; **réduction d'une matrice** (diagonalisation).
- **Formules clés** :

$$\vec{v}' = R\,\vec{v} \qquad A\vec{x} = \vec{b} \iff \vec{x} = A^{-1}\vec{b} \ (\text{si } \det A \ne 0) \qquad A = P\,D\,P^{-1}$$

- **Schéma à produire** : le chapitre pivot [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) (bases = flèches) prolongé en 3D : trois flèches $(\vec{i}, \vec{j}, \vec{k})$ tournées par une matrice $3 \times 3$, et la diagonalisation comme "trouver la base dans laquelle la matrice ne fait qu'allonger".
- **Exercice pivot** : trois appuis exercent les réactions $R_1, R_2, R_3$ sur une plaque ; le PFS donne $R_1 + R_2 + R_3 = 900$ N, $2R_1 + R_2 = 1200$ N, $R_2 + 3R_3 = 675$ N. Résoudre par la matrice inverse. *Rép. : $R_1 = 375$, $R_2 = 450$, $R_3 = 75$ N.*

# R3.04 · Fonctions de plusieurs variables et incertitudes *(S3 — fils 1 et 4 · repère F311)*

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

# Maths de 2e année · Courbes *(S3-S4 — fils 2 et 3 · repère F411)*

> **Cours** : [Courbes paramétrées (F411) : trajectoires, longueur, courbure](../fil-2-geometrie-vecteurs/courbes-parametrees.md)

- **Prérequis** : F111, F211, F212.
- **Extension** : CAO/FAO (la fiche F411 citait CAO, FAO et métrologie comme disciplines utilisatrices), cinématique des mécanismes.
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

# Au-delà des ressources de maths : les outils du métier dans les autres ressources

Le programme place certains outils mathématiques dans les **ressources utilisatrices** (mécanique, métrologie, organisation industrielle) plutôt que dans les ressources de maths. Ils restent des maillons des fils rouges :

## Torseurs et statique *(via mécanique — fil 2)*

> **Cours** : [Torseurs et statique : les vecteurs qui poussent et qui tournent](../fil-2-geometrie-vecteurs/torseurs-statique.md)

- **Prérequis** : F212 (systèmes linéaires), produit scalaire (P2.6), espace (P2.7).
- **Formule clé** : $\mathcal{T} = \begin{Bmatrix} \vec{R} \\ \vec{M}(O) \end{Bmatrix}_B$, PFS : $\sum \vec{R} = \vec{0}$, $\sum \vec{M}(O) = \vec{0}$.
- **Schéma à produire** : solide avec résultante (flèche glissante) + moment (flèche tournante) ; changement de point $\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$.

## MSP et capabilité *(via métrologie-qualité — fil 4)*

> **Cours** : [MSP et capabilité : piloter la production par les statistiques](../fil-4-statistiques/msp-capabilite.md), [Plans d'échantillonnage : accepter ou refuser un lot](../fil-4-statistiques/plans-echantillonnage-controle-reception.md)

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

> **Cours** : [Moindres carrés (F115) : ajuster une droite à des mesures](../fil-5-algorithmique/moindres-carres.md), puis [Polynômes d'interpolation et d'ajustement : faire passer une courbe par des mesures](../fil-5-algorithmique/polynomes-interpolation-ajustement.md)

- **Prérequis** : dichotomie (P2.13), statistiques (P1.9), estimation (F115).
- **Formule clé** : $a = \frac{\text{cov}(x,y)}{\text{var}(x)}$, $b = \bar{y} - a\bar{x}$, $r^2$.
- **Schéma à produire** : nuage de points bruités, droite optimale, résidus en flèches verticales.

## Métrologie : incertitude, MMT, conformité *(R1.07 et R2.08 — fil 7)*

> **Cours** : [L'incertitude de mesure : le GUM et le budget d'incertitude](../fil-7-dimensionnel/incertitude-gum-budget.md), [Mesurer sur une MMT](../fil-7-dimensionnel/mmt-incertitude-mesure.md), [Contrôler une tolérance géométrique sur MMT](../fil-7-dimensionnel/controle-geometrique-mmt.md), [État de surface et rugosité](../fil-7-dimensionnel/etat-surface-rugosite.md), [Décider de la conformité et qualifier le moyen de mesure](../fil-7-dimensionnel/decision-conformite-capabilite-mesure.md)

- **Prérequis** : loi normale (R1.03), fonctions de plusieurs variables (F311), chaînes de cotes (P2.15), moindres carrés.
- **Formules clés** : $u_c = \sqrt{u_1^2 + u_2^2 + \dots}$, incertitude élargie $U = k\,u_c$ avec $k = 2$ ; une pièce est déclarée conforme quand sa mesure est dans la tolérance **réduite de $U$ de chaque côté** (règle de l'ISO 14253-1).
- **Schéma à produire** : la tolérance, puis la zone de conformité plus étroite et les deux zones d'incertitude où l'on ne peut pas décider.
- **Exercice pivot** : un budget compte l'étalonnage ($0{,}58$ µm), la résolution ($0{,}29$ µm) et la répétabilité ($0{,}60$ µm). Incertitude élargie ? *Rép. : $u_c = \sqrt{0{,}58^2 + 0{,}29^2 + 0{,}60^2} \approx 0{,}88$ µm, $U = 2u_c \approx 1{,}8$ µm.*

## Organisation et pilotage industriel *(R2.09 — fil 6)*

> **Cours** : [PERT et chemin critique](../fil-6-graphes-reseaux/graphes-ordonnancement-pert.md), [Gestion des stocks : le lot économique de Wilson](../fil-6-graphes-reseaux/gestion-stocks-wilson.md), [Calcul des besoins (MRP)](../fil-6-graphes-reseaux/calcul-besoins-mrp.md), [Programmation linéaire](../fil-6-graphes-reseaux/programmation-lineaire.md), [Files d'attente](../fil-6-graphes-reseaux/files-attente-dimensionnement.md), [Arbres couvrants, coloration, couplages](../fil-6-graphes-reseaux/graphes-applications-industrielles.md)

- **Prérequis** : graphes (P2.14), dérivée et minimum d'une fonction (F111), systèmes linéaires (F212).
- **Formule clé** : lot économique de Wilson $Q^* = \sqrt{\dfrac{2\,D\,C_L}{p_u\,t}}$ ($D$ demande annuelle, $C_L$ coût d'un lancement, $p_u$ prix unitaire, $t$ taux de possession annuel).
- **Schéma à produire** : le coût total en fonction de la taille du lot, somme d'une courbe qui descend (lancements) et d'une droite qui monte (stock), minimum en $Q^*$.
- **Exercice pivot** : $D = 12\,000$ pièces par an, $C_L = 90$ €, $p_u = 15$ €, $t = 0{,}2$ par an. Taille du lot ? *Rép. : $Q^* = \sqrt{2 \times 12\,000 \times 90 / (15 \times 0{,}2)} = \sqrt{720\,000} \approx 849$ pièces.*

---

> Annuaire complet des sites de cours, exercices corrigés, DS/DM et annales : [Ressources maths : où chercher](ressources.md). Les ressources spécifiques au BUT GMP y sont dans la section "Pour le niveau BUT GMP".
