---
titre: Les 7 fils rouges, maillon par maillon
niveau: debutant-avance
tags: [parcours, fils rouges]
ordre: 2
resume: Chaque fil rouge comme une chaîne : un cours par maillon, avec sa formule clé et son schéma signature, de la 3ème au BUT, et jusqu'au BAC+4 pour le fil 1.
---

Chaque fil rouge est une **chaîne** : chaque maillon est l'extension du précédent et le prérequis du suivant. Chaque maillon est un cours du site, dans l'ordre du chapitre.
Pour chaque maillon : la formule clé et le **schéma signature**, celui qu'on retrouve dans le cours.

---

# Fil rouge 1 · Linéarité & modélisation

> *Idée directrice : décrire comment une grandeur dépend d'une autre.*

```mermaid
flowchart TB
    F1["Proportionnalité<br/>3ème"] --> F2["Fonctions de<br/>référence · 2nde"]
    F2 --> F2B["Second degré<br/>1ère"]
    F2B --> F3["Dérivation<br/>1ère"] --> F4["Suites, limites<br/>Tle"]
    F4 --> F5["Exponentielle, log<br/>Tle"] --> F6["Intégrales<br/>Tle"]
    F6 --> F7["F111 · Dérivées,<br/>différentielles · BUT"] --> F7B["Formule de<br/>Taylor · BUT"]
    F7B --> F8["F211 · Calcul<br/>intégral · BUT"]
    F8 --> F9["F311 · Plusieurs<br/>variables · BUT"] --> F10["Équations<br/>différentielles · BUT"]
    F10 --> F11["Formes quadratiques,<br/>éléments finis · BAC+4"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| [Proportionnalité, fonctions](../fil-1-linearite/proportionnalite-fonctions.md) | $y = k \cdot x$ | Machine à multiplicateur : flèche $x$ → flèche $y$ avec $k$ en étiquette |
| [Fonctions de référence, second degré](../fil-1-linearite/fonctions-reference-second-degre.md) | $f(x) = a(x - \alpha)^2 + \beta$ | Parabole avec son sommet $(\alpha \,; \beta)$ et son axe de symétrie |
| [Polynômes du second degré](../fil-1-linearite/polynomes-second-degre.md) | $\Delta = b^2 - 4ac$ | Trois écritures d'une même parabole : développée, canonique, factorisée |
| [Dérivation](../fil-1-linearite/derivation-vitesse.md) | $f'(a) = \lim\limits_{h \to 0} \dfrac{f(a+h) - f(a)}{h}$ | Tangente qui se redresse : sécante → tangente quand $h \to 0$ |
| [Suites, limites](../fil-1-linearite/suites-limites.md) | $u_{n+1} = u_n + r$ ou $u_{n+1} = q \cdot u_n$ | Escalier de points : il monte sans fin si $r > 0$ ou $q > 1$, il descend vers 0 si $0 < q < 1$ |
| [Exponentielle, logarithme](../fil-1-linearite/exponentielle-logarithme.md) | $e^x$, $\ln x$ | Courbe et sa fonction réciproque symétriques par la première bissectrice |
| [Intégrales](../fil-1-linearite/integrales.md) | $\displaystyle\int_a^b f(x)\,\mathrm{d}x$ | Découpage d'une aire en rectangles de plus en plus fins |
| [F111 · Dérivées et différentielles](../fil-1-linearite/derivees-differentielles.md) | $\mathrm{d}f = f'(x)\,\mathrm{d}x$ | La tangente qui remplace la courbe quand l'écart est petit |
| [Formule de Taylor](../fil-1-linearite/formule-taylor.md) | $f(a + h) \approx f(a) + f'(a)\,h + \dfrac{f''(a)}{2}\,h^2$ | Courbe serrée de plus en plus près par un polynôme autour du point $a$ |
| [F211 · Calcul intégral](../fil-1-linearite/calcul-integral.md) | $\displaystyle\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda}$ | Aire jusqu'à l'infini qui reste finie |
| [F311 · Plusieurs variables](../fil-1-linearite/fonctions-plusieurs-variables.md) | $\mathrm{d}f = \dfrac{\partial f}{\partial x}\mathrm{d}x + \dfrac{\partial f}{\partial y}\mathrm{d}y$ | Surface $z = f(x, y)$, pente de chaque coupe, volume sous la surface |
| [Équations différentielles](../fil-1-linearite/equations-differentielles.md) | $m\ddot{x} + c\dot{x} + kx = 0$ | Système masse–ressort–amortisseur, réponse oscillante amortie |
| [Formes quadratiques, éléments finis](../fil-1-linearite/polynomes-formes-quadratiques-elements-finis.md) | $q(\vec{x}) = \vec{x}^{\,T} A\,\vec{x}$ | Les fonctions de forme d'un élément : des polynômes de plusieurs variables |

**Ancrage GMP** : vitesse d'avance d'un chariot (dérivée), coût de production d'une série (linéarité), temps de cycle et consommation (intégrales), incertitude d'une mesure indirecte (plusieurs variables), suspension et vibration d'un système (équations différentielles).

---

# Fil rouge 2 · Géométrie & vecteurs

> *Idée directrice : situer, orienter et transformer des objets.*

```mermaid
flowchart TB
    G1["Pythagore<br/>3ème"] --> G2["Thalès<br/>3ème"] --> G3["Repères, vecteurs<br/>2nde"]
    G3 --> G4["Produit scalaire<br/>1ère"] --> G5["Espace : plans<br/>Tle"]
    G5 --> G6["Matrices, rotations<br/>Tle expertes"] --> G7["Changement de base<br/>Tle expertes"]
    G7 --> G8["Torseurs, statique<br/>BUT"] --> G9["F212 · Algèbre<br/>linéaire · BUT"]
    G9 --> G10["F411 · Courbes<br/>paramétrées · BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) | $BC^2 = AB^2 + AC^2$ | Triangle rectangle avec les 3 carrés construits sur les côtés |
| [Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md) | $\dfrac{AM}{AB} = \dfrac{AN}{AC} = \dfrac{MN}{BC}$ | Deux triangles emboîtés, droites parallèles |
| [Repères, vecteurs](../fil-2-geometrie-vecteurs/reperes-vecteurs.md) | $\vec{AB} + \vec{BC} = \vec{AC}$ | Flèches mises bout à bout dans un quadrillage |
| [Produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) | $\vec{u} \cdot \vec{v} = \lVert\vec{u}\rVert \lVert\vec{v}\rVert \cos\theta$ | Projection orthogonale d'une flèche sur l'autre |
| [Géométrie dans l'espace](../fil-2-geometrie-vecteurs/geometrie-espace.md) | $\vec{n} \cdot \vec{AM} = 0$ | Plan avec sa flèche normale $\vec{n}$ |
| [Matrices, rotations](../fil-2-geometrie-vecteurs/matrices-rotations.md) | $R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ | Base tournée : deux flèches $e_1, e_2$ et leurs images |
| [Changement de base](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) | $z' = z \cdot e^{i\theta}$ | Le même point lu dans deux repères tournés |
| [Torseurs, statique](../fil-2-geometrie-vecteurs/torseurs-statique.md) | $\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$ | Solide avec résultante et moment : flèche glissante et flèche tournante |
| [F212 · Algèbre linéaire](../fil-2-geometrie-vecteurs/algebre-lineaire.md) | $A\vec{x} = \vec{b} \iff \vec{x} = A^{-1}\vec{b}$ | Directions propres : la matrice ne fait que les allonger |
| [F411 · Courbes paramétrées](../fil-2-geometrie-vecteurs/courbes-parametrees.md) | $\ell = \displaystyle\int_{t_1}^{t_2} \lVert \vec{r}\,'(t) \rVert\,\mathrm{d}t$ | Trajectoire d'outil avec vecteur vitesse et cercle de courbure |

**Ancrage GMP** : contrôle d'équerrage (Pythagore), cotation et mise en position pièce (repères), effort de contact (produit scalaire), passage repère pièce ↔ repère machine en FAO (matrices, complexes), équilibre d'un montage (torseurs, systèmes linéaires), trajectoires d'outil (courbes).

---

# Fil rouge 3 · Trigonométrie & angles

> *Idée directrice : tourner, projeter, décomposer un mouvement.*

```mermaid
flowchart TB
    T1["Triangle rectangle<br/>cos, sin, tan · 3ème"] --> T2["Radians, cercle<br/>trigo · 1ère"]
    T2 --> T3["Formules<br/>d'addition · Tle"] --> T4["Nombres complexes<br/>Tle"]
    T4 --> T4B["Polynômes, racines<br/>complexes · Tle"]
    T4B --> T5["Transmissions,<br/>vibrations · BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| [Triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md) | $\cos\hat{A} = \dfrac{\text{adjacent}}{\text{hypoténuse}}$ | Triangle rectangle avec côtés nommés adjacent / opposé / hypoténuse |
| [Radians, cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md) | $\theta = \dfrac{\ell}{r}$, $\cos^2\theta + \sin^2\theta = 1$ | Point tournant sur le cercle : cos et sin sont ses projections |
| [Formules d'addition](../fil-3-trigonometrie/formules-addition.md) | $\cos(a + b) = \cos a \cos b - \sin a \sin b$ | Deux rotations enchaînées ; deux vibrations qui s'additionnent |
| [Nombres complexes](../fil-3-trigonometrie/nombres-complexes.md) | $e^{i\theta} = \cos\theta + i\sin\theta$ | Le complexe comme flèche de longueur $r$ et d'angle $\theta$ |
| [Polynômes, racines complexes](../fil-3-trigonometrie/polynomes-racines-complexes.md) | $P(a) = 0 \iff P(z) = (z - a)\,Q(z)$ | Les racines placées dans le plan complexe |
| [Transmissions, vibrations](../fil-3-trigonometrie/transmissions-engrenages-vibrations.md) | $i = \dfrac{Z_s}{Z_e}$ (rapport de réduction) | Chaîne d'engrenages : roues avec nombre de dents, flèches de rotation |

**Ancrage GMP** : angles d'attaque d'outil, orientation de broche, engrenages et rapports de réduction, analyse vibratoire, courbes de Bézier en CAO.

---

# Fil rouge 4 · Incertitude & statistiques

> *Idée directrice : mesurer et décider avec des données imparfaites.*

```mermaid
flowchart TB
    S1["Statistiques<br/>descriptives · 3ème"] --> S2["Probabilités<br/>simples · 3ème"]
    S2 --> S2B["Écart type<br/>2nde"]
    S2B --> S3["Conditionnelles · 1ère<br/>binomiale · Tle"] --> S4["Loi normale<br/>BAC+1 · BUT"]
    S4 --> S5["F115 · Estimation,<br/>tests · BUT"] --> S6["MSP, capabilité<br/>BUT"]
    S6 --> S7["Fiabilité<br/>BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| [Statistiques descriptives](../fil-4-statistiques/statistiques-descriptives.md) | $\bar{x} = \dfrac{1}{n}\sum x_i$ | Données rangées : médiane au milieu, quartiles de chaque côté |
| [Probabilités simples](../fil-4-statistiques/probabilites-simples.md) | $P(A) = \dfrac{\text{cas favorables}}{\text{cas possibles}}$ | Fréquence qui se stabilise quand le nombre d'essais grandit |
| [Écart type](../fil-4-statistiques/ecart-type-dispersion.md) | $\sigma = \sqrt{\dfrac{1}{n}\sum (x_i - \bar{x})^2}$ | Deux nuages de même moyenne, dispersions différentes |
| [Conditionnelles, binomiale](../fil-4-statistiques/probabilites-conditionnelles-binomiale.md) | $P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$ | Arbre pondéré, puis diagramme en bâtons |
| [Loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) | $\sigma_{\bar{X}} = \dfrac{\sigma}{\sqrt{n}}$ | Cloche centrée en $\mu$, zones $\pm 1\sigma, \pm 2\sigma, \pm 3\sigma$ |
| [F115 · Estimation, tests](../fil-4-statistiques/estimation-tests-hypothese.md) | $\bar{x} \pm 1{,}96\,\dfrac{\sigma}{\sqrt{n}}$ | Vingt intervalles de confiance autour du vrai réglage |
| [MSP, capabilité](../fil-4-statistiques/msp-capabilite.md) | $C_p = \dfrac{\text{IT}}{6\sigma}$, $C_{pk}$ | Cloche dans la tolérance ; carte de contrôle UCL/LCL |
| [Fiabilité](../fil-4-statistiques/fiabilite.md) | $R(t) = e^{-\lambda t}$, $\text{MTBF} = \dfrac{1}{\lambda}$ | Courbe en baignoire : taux de défaillance en fonction du temps |

**Ancrage GMP** : c'est **le** fil rouge du métier productique : contrôle qualité de pièces usinées, tolérancement, réception de machine, cartes de contrôle, taux de rebut, maintenance préventive.

---

# Fil rouge 5 · Logique & algorithmique

> *Idée directrice : rendre un calcul exécutable par une machine.*

```mermaid
flowchart TB
    L1["Équations, calcul<br/>littéral · 3ème"] --> L2["Algorithmique,<br/>boucles · 2nde"]
    L2 --> L3["Dichotomie<br/>Tle"] --> L4["Moindres carrés<br/>BUT"]
    L4 --> L5["Interpolation,<br/>ajustement · BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| [Équations, calcul littéral](../fil-5-algorithmique/equations-calcul-litteral.md) | $ax + b = c \iff x = \dfrac{c - b}{a}$ | Balance à deux plateaux : opérations identiques des deux côtés |
| [Algorithmique, boucles](../fil-5-algorithmique/algorithmique-boucles.md) | `pour`, `tant que`, `si … alors` | Organigramme : losange de test, flèches vrai/faux |
| [Dichotomie](../fil-5-algorithmique/dichotomie.md) | on coupe $[a \,; b]$ en $\frac{a+b}{2}$ | Intervalle coupé successivement en deux, bornes qui se resserrent |
| [Moindres carrés](../fil-5-algorithmique/moindres-carres.md) | $a = \dfrac{\text{cov}(x, y)}{\text{var}(x)}$, $b = \bar{y} - a\bar{x}$ | Nuage de points et droite d'ajustement qui minimise les écarts au carré |
| [Interpolation, ajustement](../fil-5-algorithmique/polynomes-interpolation-ajustement.md) | un seul polynôme de degré $\leq n$ par $n + 1$ points | Courbe qui passe par tous les points, ou au plus près d'eux |

**Ancrage GMP** : programmation (Python) des machines, calcul de cotes et d'usinage automatisé, ajustement de courbes d'étalonnage de capteurs, simulation de production.

---

# Fil rouge 6 · Graphes & réseaux

> *Idée directrice : dessiner les relations d'un système pour raisonner dessus, puis l'optimiser.*

```mermaid
flowchart TB
    G1["Modéliser par<br/>un graphe · Tle"] --> G2["Chaînes, cycles,<br/>Euler · Tle"]
    G2 --> GP["Parcours largeur,<br/>profondeur · Tle"] --> G3["Dijkstra<br/>Tle"]
    G3 --> GC["Centralités,<br/>PageRank · Tle"] --> G4["PERT, chemin<br/>critique · BUT"]
    G4 --> G5["Arbres couvrants,<br/>coloration · BUT"] --> G6["Programmation<br/>linéaire · BUT"]
    G6 --> G7["Lot de Wilson<br/>BUT"] --> G8["Files d'attente<br/>BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| [Modéliser par un graphe](../fil-6-graphes-reseaux/graphes-modeles-relations.md) | $\sum \deg(v) = 2 \times \text{nombre d'arêtes}$ | Sommets et arêtes : seule la liste des liaisons compte |
| [Chaînes, cycles, Euler](../fil-6-graphes-reseaux/graphes-chaines-cycles-euler.md) | 0 ou 2 sommets de degré impair | Les ponts de Königsberg, parcours qui passe une fois par chaque arête |
| [Parcours en largeur et en profondeur](../fil-6-graphes-reseaux/graphes-parcours-largeur-profondeur.md) | $d(v) = d(u) + 1$ | Distances couche par couche, file et pile, cycles et connexité |
| [Dijkstra](../fil-6-graphes-reseaux/graphes-pondere-dijkstra.md) | $\text{coût}(V) \leftarrow \min\big(\text{coût}(V) \,;\, \text{coût}(S) + w(S, V)\big)$ | Graphe pondéré, sommets rendus définitifs un à un |
| [Centralités et PageRank](../fil-6-graphes-reseaux/graphes-centralite-pagerank.md) | $\pi = \pi \, P$ | Sommet clé d'un réseau, passage obligé, lecteur au hasard |
| [PERT, chemin critique](../fil-6-graphes-reseaux/graphes-ordonnancement-pert.md) | $m(X) = t_{\text{tard}}(X) - t_{\text{tôt}}(X)$ | Réseau de tâches, chemin critique en rouge |
| [Arbres couvrants, coloration, couplages](../fil-6-graphes-reseaux/graphes-applications-industrielles.md) | un arbre couvrant a $n - 1$ arêtes | Câblage au moindre coût (Kruskal), graphe coloré |
| [Programmation linéaire](../fil-6-graphes-reseaux/programmation-lineaire.md) | $\max Z = ax + by$ sous $a_i x + b_i y \leq c_i$ | Polygone des possibles, droite d'objectif qui glisse jusqu'au sommet optimal |
| [Lot de Wilson](../fil-6-graphes-reseaux/gestion-stocks-wilson.md) | $Q^* = \sqrt{\dfrac{2 D C_L}{p_u t}}$ | Stock en dents de scie ; coût total en cuvette |
| [Files d'attente](../fil-6-graphes-reseaux/files-attente-dimensionnement.md) | $\rho = \dfrac{\lambda}{\mu}$, $W_q = \dfrac{\rho}{\mu - \lambda}$ | Attente qui explose quand l'occupation approche 100 % |

**Ancrage GMP** : ordonnancement d'atelier et de projet, tournées de manutention, câblage et réseaux de fluides, plan de production sous contraintes, approvisionnement, dimensionnement des postes et recherche du goulot.

---

# Fil rouge 7 · Du plan à la pièce

> *Idée directrice : le plan promet un intervalle, la fabrication le tient à peu près, la mesure le vérifie avec son propre flou, et la décision de conformité tient compte des deux.*

```mermaid
flowchart TB
    D1["Cotes limites,<br/>tolérances · 2nde"] --> D2["Chaînes de cotes,<br/>pire cas et RSS · Tle"]
    D2 --> D3["Budget d'incertitude<br/>GUM · BUT"] --> D4["Incertitude<br/>sur MMT · BUT"]
    D4 --> D5["Décision de conformité,<br/>Cg, Cgk · BUT"] --> D6["Tolérancement<br/>ISO 1101 · Tle"]
    D6 --> D7["État de surface,<br/>Ra, Rz · BUT"] --> D8["Contrôle géométrique<br/>sur MMT · BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| [Tolérances et cotes limites](../fil-7-dimensionnel/tolerances-cotes-limites.md) | $T = es - ei$ | Zones de l'alésage H7 et de l'arbre g6 autour de la ligne zéro |
| [Chaînes de cotes](../fil-7-dimensionnel/chaine-de-cotes-extremes-rss.md) | $T_L = \sum T_i$ (pire cas) ou $\sqrt{\sum T_i^2}$ (RSS) | Chemin de cotes de surface en surface jusqu'au jeu |
| [Budget d'incertitude GUM](../fil-7-dimensionnel/incertitude-gum-budget.md) | $u_c = \sqrt{\sum u_i^2}$, $U = 2 u_c$ | Barres du budget : chaque source, sa part de $u_c^2$ |
| [Incertitude sur MMT](../fil-7-dimensionnel/mmt-incertitude-mesure.md) | $U = k\sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2 + u_w^2}$ | Points palpés et cercle des moindres carrés ; lobes invisibles à 3 points |
| [Décision de conformité](../fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) | $L_{\min} + U \leq x \leq L_{\max} - U$ | Cinq zones : conformité prouvée au centre, bandes d'incertitude autour des limites |
| [Tolérancement géométrique ISO 1101](../fil-7-dimensionnel/tolerancement-geometrique-iso-1101.md) | $\tan \theta = t / L$ | Cylindre de zone debout sur la référence, l'axe réel dedans |
| [État de surface](../fil-7-dimensionnel/etat-surface-rugosite.md) | $R_a = \dfrac{1}{L} \displaystyle\int_0^L \lvert y(x) \rvert \, \mathrm{d}x$ | Profil au rugosimètre, écarts coloriés autour de la ligne moyenne |
| [Contrôle géométrique sur MMT](../fil-7-dimensionnel/controle-geometrique-mmt.md) | $2 e_{\max} \leq t$, puis $x + U \leq t$ | Centres des sections face à l'axe de référence, puis décision avec $U$ |

**Ancrage GMP** : lecture d'un dessin de définition, ajustement H7/g6, réception de pièces en série, litige avec un fournisseur, choix et qualification des moyens de mesure (palmer, pied à coulisse, MMT), spécifications géométriques (coaxialité, perpendicularité, position), états de surface des portées de roulement et de joint.

**Fil conducteur** : un arbre Ø 50 g6 dans un alésage Ø 50 H7, du dessin à la décision de réception, puis le carter de réducteur et ses deux alésages coaxiaux pour le géométrique.
