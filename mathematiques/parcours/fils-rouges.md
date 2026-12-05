---
titre: Les 5 fils rouges, maillon par maillon
niveau: debutant-avance
tags: [parcours, fils rouges]
ordre: 2
resume: Chaque fil rouge comme une chaîne : la formule clé et le schéma de chaque maillon, de la 3ème au BUT.
---

Chaque fil rouge est une **chaîne** : chaque maillon est l'extension du précédent et le prérequis du suivant.
Pour chaque maillon : la formule clé et le **schéma signature**, celui qu'on retrouve dans le cours.

---

# Fil rouge 1 · Linéarité & modélisation

> *Idée directrice : décrire comment une grandeur dépend d'une autre.*

```mermaid
flowchart LR
    F1["Proportionnalité<br/>3ème"] --> F2["Fonctions : lecture<br/>graphique · 2nde"] --> F3["Variations ·<br/>dérivation · 1ère"] --> F4["Suites · limites<br/>1ère-Tle"] --> F5["Exponentielle · log<br/>1ère-Tle"] --> F6["Intégrales<br/>Tle"] --> F7["EDO · ajustement<br/>de courbes · BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| Proportionnalité | $y = k \cdot x$ | Machine à multiplicateur : flèche $x$ → flèche $y$ avec $k$ en étiquette |
| Fonctions | $f : x \mapsto f(x)$ | Flèche d'un ensemble $x$ vers un ensemble $f(x)$, puis courbe lue comme "hauteur au-dessus de $x$" |
| Dérivation | $f'(a) = \lim\limits_{h \to 0} \dfrac{f(a+h) - f(a)}{h}$ | Tangente qui se redresse : sécante → tangente quand $h \to 0$ |
| Suites | $u_{n+1} = u_n + r$ ou $u_{n+1} = q \cdot u_n$ | Escalier de points appuyé sur la droite $y = x$ : il monte sans fin si $r > 0$ ou $q > 1$, il descend vers 0 si $0 < q < 1$ |
| Exponentielle | $e^x$, $\ln x$ | Courbe et sa fonction réciproque symétriques par la première bissectrice |
| Intégrales | $\displaystyle\int_a^b f(x)\,\mathrm{d}x$ | Découpage d'une aire en rectangles de plus en plus fins |
| EDO (BUT) | $m\ddot{x} + c\dot{x} + kx = 0$ | Système masse–ressort–amortisseur, réponse oscillante amortie |

**Ancrage GMP** : vitesse d'avance d'un chariot (dérivée), coût de production d'une série (linéarité + affines), temps de cycle et consommation (intégrales), suspension et vibration d'un système (EDO).

---

# Fil rouge 2 · Géométrie & vecteurs

> *Idée directrice : situer, orienter et transformer des objets.*

```mermaid
flowchart LR
    G1["Pythagore · Thalès<br/>3ème"] --> G2["Repères ·<br/>coordonnées · 3ème-2nde"] --> G3["Vecteurs : somme,<br/>colinéarité · 2nde"] --> G4["Produit scalaire<br/>1ère"] --> G5["Espace : vecteurs,<br/>plans · Tle"] --> G6["Matrices · rotations<br/>Tle maths expertes"] --> G7["Changement de base<br/>(complexes) · Tle maths expertes"] --> G8["Torseurs · statique ·<br/>changements de repères · BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| Pythagore | $BC^2 = AB^2 + AC^2$ | Triangle rectangle avec les 3 carrés construits sur les côtés |
| Thalès | $\dfrac{AM}{AB} = \dfrac{AN}{AC} = \dfrac{MN}{BC}$ | Deux triangles emboîtés, droites parallèles |
| Repères | $M(x_M \,; y_M)$ | Point placé dans un quadrillage, flèches unité sur les axes |
| Vecteurs | $\vec{u} + \vec{v}$ : relation de Chasles $\vec{AB} + \vec{BC} = \vec{AC}$ | Flèches mises bout à bout (parallélogramme) |
| Produit scalaire | $\vec{u} \cdot \vec{v} = \lVert\vec{u}\rVert \lVert\vec{v}\rVert \cos\theta$ | Projection orthogonale d'une flèche sur l'autre |
| Espace | $\vec{n} \cdot \vec{AM} = 0$ (équation de plan) | Plan avec sa flèche normale $\vec{n}$ |
| Matrices / rotations | $R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ | Base tournée : deux flèches $e_1, e_2$ et leur image $e_1', e_2'$ |
| Changement de base | $z' = z \cdot e^{i\theta}$ | Voir l'exemple complet [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) |
| Torseurs (BUT) | $\mathcal{T} = \begin{Bmatrix} \vec{R} \\ \vec{M}(O) \end{Bmatrix}_B$ | Solide avec résultante en un point + moment : flèche glissante et flèche tournante |

**Ancrage GMP** : contrôle d'équerrage (Pythagore), cotation et mise en position pièce (repères), cinématique de chaînes de solides (vecteurs), pression de contact (produit scalaire), passage repère pièce ↔ repère machine en FAO (matrices, complexes, torseurs).

---

# Fil rouge 3 · Trigonométrie & angles

> *Idée directrice : tourner, projeter, décomposer un mouvement.*

```mermaid
flowchart LR
    T1["Cosinus angle aigu<br/>3ème"] --> T2["sin · tan ·<br/>relations · 2nde-1ère"] --> T3["Radians · cercle<br/>trigonométrique · 1ère"] --> T4["Formules : somme,<br/>duplication · 1ère-Tle"] --> T5["Complexes : forme<br/>exponentielle · Tle"] --> T6["Transmissions ·<br/>vibrations · Bézier · BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| Cosinus angle aigu | $\cos\hat{A} = \dfrac{\text{adjacent}}{\text{hypoténuse}}$ | Triangle rectangle avec côtés nommés adjacent / opposé / hypoténuse |
| Radians | $\theta = \dfrac{\ell}{r}$ | Cercle de rayon 1 avec un arc longueur $\theta$ |
| Cercle trigo | $\cos^2\theta + \sin^2\theta = 1$ | Point tournant sur le cercle : rayon, sin/cos = projections |
| Forme exponentielle | $e^{i\theta} = \cos\theta + i\sin\theta$ | Le complexe comme flèche de longueur $r$ et d'angle $\theta$ |
| Transmissions (BUT) | $i = \dfrac{Z_s}{Z_e}$ (rapport de réduction) | Chaîne d'engrenages : roues avec nombre de dents, flèches de rotation |

**Ancrage GMP** : angles d'attaque d'outil, orientation de broche, engrenages et rapports de réduction, analyse vibratoire, courbes de Bézier en CAO (des polynômes en $t$, le paramètre qui va de 0 à 1).

---

# Fil rouge 4 · Incertitude & statistiques

> *Idée directrice : mesurer et décider avec des données imparfaites.*

```mermaid
flowchart LR
    S1["Moyenne · médiane<br/>· étendue · 3ème"] --> S2["Quartiles ·<br/>écart-type · 2nde"] --> S3["Probabilités simples<br/>· arbres · 2nde"] --> S4["Probas conditionnelles<br/>· 1ère"] --> S5["Loi binomiale<br/>1ère"] --> S6["Loi normale ·<br/>échantillonnage · Tle"] --> S7["Métrologie · tolérancement<br/>statistique · MSP · BUT"] --> S8["Fiabilité · lois de<br/>durée de vie · BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| Moyenne | $\bar{x} = \dfrac{1}{n}\sum x_i$ | Nuage de points + ligne d'équilibre à $\bar{x}$ |
| Écart-type | $\sigma = \sqrt{\dfrac{1}{n}\sum (x_i - \bar{x})^2}$ | Deux nuages même moyenne, dispersions différentes |
| Probabilité | $P(A) = \dfrac{\text{cas favorables}}{\text{cas possibles}}$ | Arbre pondéré, branches étiquetées |
| Loi binomiale | $P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$ | Diagramme en bâtons, $n$ tirages empilés |
| Loi normale | $X \sim \mathcal{N}(\mu \,; \sigma^2)$ | Cloche centrée en $\mu$, zones $\pm 1\sigma, \pm 2\sigma, \pm 3\sigma$ |
| MSP (BUT) | Limites de tolérance $\text{IT}_{\min}$ et $\text{IT}_{\max}$, intervalle $\text{IT} = \text{IT}_{\max} - \text{IT}_{\min}$, capabilité $C_p = \dfrac{\text{IT}}{6\sigma}$ | Carte de contrôle : courbe avec limites UCL/LCL et points de mesure |
| Fiabilité (BUT) | $R(t) = e^{-\lambda t}$ | Courbe en baignoire : taux de défaillance vs temps |

**Ancrage GMP** : c'est **le** fil rouge du métier productique — contrôle qualité de pièces usinées, tolérancement (intervalle de tolérance vs capabilité machine), cartes de contrôle, taux de rebut, maintenance préventive.

---

# Fil rouge 5 · Logique & algorithmique

> *Idée directrice : rendre un calcul exécutable par une machine.*

```mermaid
flowchart LR
    L1["Calcul littéral ·<br/>équations · 3ème"] --> L2["Variables · boucles ·<br/>tests · 2nde"] --> L3["Fonctions · listes<br/>1ère-Tle"] --> L4["Résolution approchée :<br/>balayage, dichotomie · Tle"] --> L5["Moindres carrés ·<br/>simulation · BUT"]
```

| Maillon | Formule clé | Schéma signature |
|---|---|---|
| Équations | $f(x) = 0 \Rightarrow x = \ldots$ | Balance à deux plateaux : opérations identiques des deux côtés |
| Boucles / tests | `pour`, `si … alors` | Organigramme Mermaid : losange de test, flèches vrai/faux |
| Dichotomie | $x \in ]a \,; b[$, on coupe en $\frac{a+b}{2}$ | Intervalle coupé successivement en deux, bornes qui se resserrent |
| Moindres carrés (BUT) | $\min \sum (y_i - (ax_i + b))^2$ | Nuage de points + droite d'ajustement qui minimise les écarts carrés |

**Ancrage GMP** : programmation (Python) des machines, calcul de cotes et d'usinage automatisé, ajustement de courbes d'étalonnage de capteurs, simulation de production.
