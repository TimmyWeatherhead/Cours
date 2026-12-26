---
titre: Progression · de la 2nde à la Terminale
niveau: intermediaire
tags: [parcours, progression, premiere, terminale]
ordre: 4
resume: Palier 2 : dérivation, complexes, vecteurs de l'espace, lois de probabilité et algorithmique.
---

> Objectif du palier : **transformer les outils descriptifs du collège en outils de modélisation**. C'est ici que naissent les deux concepts pivots du BUT GMP : la **dérivation** (→ dynamique) et les **complexes sous forme exponentielle** (→ changements de base, torseurs).
>
> Chapitres d'exemple complet de ce palier : [La dérivation : de la vitesse moyenne à la vitesse instantanée](../fil-1-linearite/derivation-vitesse.md) (fil 1) et [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) (fil 2 + 3, la charnière vers le palier 3).

```mermaid
flowchart TB
    subgraph F1["Fil 1 · Linéarité"]
        M1["P2.1<br/>Variations"]
        M2["P2.2<br/>Dérivation"]
        M3["P2.3<br/>Suites"]
        M4["P2.4<br/>Exp · ln"]
        M5["P2.5<br/>Intégrales"]
    end
    subgraph F2["Fil 2 · Géométrie"]
        M6["P2.6<br/>Produit scalaire"]
        M7["P2.7<br/>Espace"]
        M8["P2.8<br/>Matrices"]
    end
    subgraph F3["Fil 3 · Trigo"]
        M9["P2.9<br/>Radians · cercle"]
        M10["P2.10<br/>Complexes"]
    end
    subgraph F4["Fil 4 · Stats"]
        M11["P2.11<br/>Probas cond."]
        M12["P2.12<br/>Binomiale"]
    end
    subgraph F5["Fil 5 · Algo"]
        M13["P2.13<br/>Algo avancé"]
    end
    subgraph F6["Fil 6 · Graphes"]
        M14["P2.14<br/>Graphes · matrices"]
    end
    subgraph F7["Fil 7 · Cotes"]
        M15["P2.15<br/>Tolérances · chaînes"]
    end
    M1 --> M2 --> M5
    M1 --> M3
    M4 --> M10
    M6 --> M7 --> M8
    M9 --> M10
    M11 --> M12
    M13 --> M5
    M8 --> M14
    M1 --> M15
    M12 --> M15
    click M1 href "../fil-1-linearite/fonctions-reference-second-degre.md"
    click M2 href "../fil-1-linearite/derivation-vitesse.md"
    click M3 href "../fil-1-linearite/suites-limites.md"
    click M4 href "../fil-1-linearite/exponentielle-logarithme.md"
    click M5 href "../fil-1-linearite/integrales.md"
    click M6 href "../fil-2-geometrie-vecteurs/produit-scalaire.md"
    click M7 href "../fil-2-geometrie-vecteurs/geometrie-espace.md"
    click M8 href "../fil-2-geometrie-vecteurs/matrices-rotations.md"
    click M9 href "../fil-3-trigonometrie/radians-cercle-trigo.md"
    click M10 href "../fil-3-trigonometrie/nombres-complexes.md"
    click M11 href "../fil-4-statistiques/probabilites-conditionnelles-binomiale.md"
    click M12 href "../fil-4-statistiques/probabilites-conditionnelles-binomiale.md"
    click M13 href "../fil-5-algorithmique/dichotomie.md"
    click M14 href "../fil-6-graphes-reseaux/graphes-modeles-relations.md"
    click M15 href "../fil-7-dimensionnel/chaine-de-cotes-extremes-rss.md"
```

---

# P2.1 · Variations, extremums, fonctions de référence *(fil 1, 2nde)*

> **Cours** : [Fonctions de référence et second degré : carré, inverse, racine, parabole](../fil-1-linearite/fonctions-reference-second-degre.md)
>
> **Suite en première** : [Polynômes du second degré : trois écritures d'une même parabole](../fil-1-linearite/polynomes-second-degre.md) (forme canonique, discriminant, somme et produit des racines, signe)
>
> **À lire aussi** : [Intervalles et valeur absolue](../../lycee/mathematiques-seconde/01-intervalles-valeur-absolue.md), [Inéquations et tableaux de signes](../../lycee/mathematiques-seconde/02-inequations-tableaux-de-signes.md)

- **Prérequis** : fonctions (P1.3).
- **Extension** : dérivation (P2.2) — qui *automatise* la lecture des variations.
- **Application GMP** : régime de couple maximal d'un moteur, température optimale de coupe, lecture d'un cahier des charges.
- **Formule clé** : $f$ croissante sur $I$ signifie $a \le b \Rightarrow f(a) \le f(b)$.
- **Schéma à produire** :

```mermaid
flowchart TB
    I["Courbe montante<br/>f croissante"] --> E["Sommet : f(a) max<br/>extremum en a"]
    I2["Courbe descendante<br/>f décroissante"] --> E
```

- **Exercice pivot** : un moteur a un couple $C(r) = -2r^2 + 120r - 1400$ (N·m, $r$ en tr/s). Sur quel intervalle est-il croissant ? Couple maximal ? *Rép. : croissant sur $]0 \,; 30[$, max 400 N·m à 30 tr/s.*
- **Ressources vidéo** : [YouTube — Yvan Monka, variations de fonctions](https://www.youtube.com/results?search_query=yvan+monka+variations+fonctions+seconde)

---

# P2.2 · Dérivation *(fil 1, 1ère)* ⭐ pivot du palier

> **Cours** : [La dérivation : de la vitesse moyenne à la vitesse instantanée](../fil-1-linearite/derivation-vitesse.md)
>
> **À lire aussi** : [Convexité et point d'inflexion](../../lycee/mathematiques-terminale/03-convexite-point-inflexion.md)

- **Prérequis** : variations (P2.1), proportionnalité locale.
- **Extension** : intégrales (P2.5), équations différentielles (BUT : via mécanique/électricité).
- **Application GMP** : **vitesse = dérivée de la position, accélération = dérivée de la vitesse** ; pente d'une rampe ; débit instantané.
- **Formules clés** :

$$f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h} \qquad (x^n)' = n\,x^{n-1} \qquad (uv)' = u'v + uv'$$

- **Schéma à produire** (la sécante qui devient tangente) : celui du cours.
- **Exercice pivot** : la position d'un chariot est $x(t) = 3t^2 - t$ (m, s). Vitesse à $t = 2$ s ? *Rép. : $x'(t) = 6t - 1$, soit 11 m/s.*
- **Ressources vidéo et fiches** : [YouTube — Yvan Monka, nombre dérivé](https://www.youtube.com/results?search_query=yvan+monka+nombre+d%C3%A9riv%C3%A9+premi%C3%A8re) · [Mathématiques faciles — polynômes](https://www.mathematiquesfaciles.com/polynomes_2_43261.htm) · [XM1Math — 1ère spé](https://www.xm1math.net/premiere_spe_gen/index.html#SECTION1)

---

# P2.3 · Suites arithmétiques, géométriques, limites *(fil 1, 1ère-Tle)*

> **Cours** : [Suites arithmétiques, géométriques et limites](../fil-1-linearite/suites-limites.md)
>
> **À lire aussi** : [Raisonnement par récurrence](../../lycee/mathematiques-terminale/01-raisonnement-par-recurrence.md)

- **Prérequis** : fonctions (P1.3), proportionnalité (P1.1).
- **Extension** : limites de fonctions, séries (BUT), calcul d'intérêts et de production cumulée.
- **Application GMP** : production cumulée d'une ligne (arithmétique), croissance d'une production à rendement constant par palier (géométrique), amortissement.
- **Formules clés** :

$$u_{n+1} = u_n + r \;\Rightarrow\; u_n = u_0 + nr \qquad u_{n+1} = q \cdot u_n \;\Rightarrow\; u_n = u_0 \cdot q^n \qquad 1 + q + \dots + q^{n-1} = \frac{1 - q^n}{1 - q}$$

- **Schéma à produire** (l'escalier de la suite) :

```mermaid
flowchart TB
    P["Points (n ; un)"] --> Q["Arithmétique :<br/>escalier régulier<br/>Géométrique (q>1) :<br/>escalier qui s'élargit<br/>Géométrique (0<q<1) :<br/>escalier qui s'écrase<br/>vers une limite"]
```

- **Exercice pivot** : une machine produit 120 pièces/h la 1ère heure, puis sa cadence augmente de 8 % par heure (formation des opérateurs). Production totale sur 5 h ? *Rép. : $120 \cdot \frac{1 - 1{,}08^5}{1 - 1{,}08} \approx 704$ pièces.*
- **Ressources vidéo** : [YouTube — Yvan Monka, suites premières](https://www.youtube.com/results?search_query=yvan+monka+suites+premi%C3%A8re)

---

# P2.4 · Exponentielle et logarithme *(fil 1, 1ère-Tle)*

> **Cours** : [Exponentielle et logarithme](../fil-1-linearite/exponentielle-logarithme.md)

- **Prérequis** : dérivation (P2.2), suites géométriques (P2.3).
- **Extension** : forme exponentielle des complexes (P2.10), EDO linéaires (BUT), fiabilité $R(t) = e^{-\lambda t}$ (BUT).
- **Application GMP** : décharge d'un condensateur, refroidissement d'une pièce après traitement thermique, usure et fiabilité.
- **Formules clés** :

$$e^0 = 1 \qquad e^{a+b} = e^a \cdot e^b \qquad \ln(ab) = \ln a + \ln b \qquad \ln(e^x) = x, \quad e^{\ln x} = x$$

- **Schéma à produire** :

```mermaid
flowchart TB
    E["Courbe exp :<br/>croissance rapide"] <--"symétriques par y = x"--> L["Courbe ln :<br/>croissance lente"]
    P["Point (1 ; e) sur exp"] --- E
    P2["Point (e ; 1) sur ln"] --- L
```

- **Exercice pivot** : une pièce sort du four à 800 °C, l'atelier est à 20 °C ; la température suit $T(t) = 20 + 780\,e^{-0{,}02t}$ (°C, min). Quand $T = 100$ °C ? *Rép. : $e^{-0{,}02t} = 80/780 \Rightarrow t = \dfrac{\ln(9{,}75)}{0{,}02} \approx 114$ min.*
- **Ressources vidéo** : [YouTube — Yvan Monka, exponentielle](https://www.youtube.com/results?search_query=yvan+monka+fonction+exponentielle)

---

# P2.5 · Primitives et intégrales *(fil 1, Tle)*

> **Cours** : [Intégrales : de la vitesse à la distance, de la puissance à l'énergie](../fil-1-linearite/integrales.md)

- **Prérequis** : dérivation (P2.2).
- **Extension** : calcul de travail, d'énergie et de volume (BUT), moindres carrés et méthodes numériques (BUT).
- **Application GMP** : distance parcourue à partir d'un enregistrement de vitesse, volume d'une pièce de révolution, énergie d'un cycle.
- **Formules clés** :

$$\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a) \quad \text{où } F' = f \qquad \int_a^b x^n\,\mathrm{d}x = \left[\frac{x^{n+1}}{n+1}\right]_a^b$$

- **Schéma à produire** (l'aire découpée en rectangles) :

```mermaid
flowchart TB
    A["Aire sous la courbe<br/>de a à b"] --> B["1 rectangle"] --> C["10 rectangles"] --> D["1000 rectangles"] --> E["= l'intégrale<br/>(erreur → 0)"]
```

- **Exercice pivot** : la vitesse d'un plateau est $v(t) = 6t - 3t^2/10$ (m/min) pendant 10 min. Distance parcourue ? *Rép. : $\int_0^{10} v = \left[3t^2 - \dfrac{t^3}{10}\right]_0^{10} = 300 - 100 = 200$ m.*
- **Ressources vidéo** : [YouTube — Yvan Monka, intégrales terminale](https://www.youtube.com/results?search_query=yvan+monka+int%C3%A9grales+terminale)

---

# P2.6 · Produit scalaire *(fil 2, 1ère)*

> **Cours** : [Produit scalaire : projeter, mesurer un angle, tester l'orthogonalité](../fil-2-geometrie-vecteurs/produit-scalaire.md)
>
> **À lire aussi** : [Équations de droites](../../lycee/mathematiques-seconde/03-equations-de-droites.md)

- **Prérequis** : vecteurs (P1.7), cosinus (P1.8).
- **Extension** : orthogonalité dans l'espace (P2.7), projections et torseurs (BUT).
- **Application GMP** : travail d'une force $W = \vec{F} \cdot \vec{d}$, composante utile d'un effort, perpendicularité de surfaces.
- **Formules clés** :

$$\vec{u} \cdot \vec{v} = \lVert\vec{u}\rVert\,\lVert\vec{v}\rVert\cos\theta = x_u x_v + y_u y_v \qquad \vec{u} \perp \vec{v} \iff \vec{u} \cdot \vec{v} = 0$$

- **Schéma à produire** (la projection) :

```mermaid
flowchart TB
    U["vecteur u"] --- V["vecteur v, angle θ"]
    P["u · v = la longueur de u<br/>projetée sur v, fois ‖v‖"] --> Z["u · v = 0 ⇔ θ = 90°<br/>flèches perpendiculaires"]
```

- **Exercice pivot** : un vérin pousse avec $\vec{F}(400 \,; 300)$ N sur un déplacement $\vec{d}(1{,}5 \,; 0)$ m. Travail fourni ? *Rép. : $W = 400 \times 1{,}5 = 600$ J.*
- **Ressources vidéo** : [YouTube — Yvan Monka, produit scalaire](https://www.youtube.com/results?search_query=yvan+monka+produit+scalaire)

---

# P2.7 · Géométrie de l'espace *(fil 2, Tle)*

> **Cours** : [Géométrie dans l'espace : vecteurs normaux et équations de plans](../fil-2-geometrie-vecteurs/geometrie-espace.md)

- **Prérequis** : produit scalaire (P2.6), repères (P1.6).
- **Extension** : torseurs et statique 3D (BUT), changements de repères (BUT).
- **Application GMP** : plans d'usinage, direction d'outils en 5 axes, équations de plans de mise en position.
- **Formules clés** :

$$\text{Plan de point } A \text{ et de vecteur normal } \vec{n} : \quad \vec{n} \cdot \vec{AM} = 0 \iff n_x x + n_y y + n_z z + d = 0$$

- **Schéma à produire** :

```mermaid
flowchart TB
    P["Plan (P)"] --- N["↑ n (vecteur normal,<br/>perpendiculaire au plan)"]
    M["M ∈ (P)"] -.-> P
    R["Caractéristique :<br/>n · AM = 0 pour<br/>tout M du plan"]
```

- **Exercice pivot** : la surface d'appui d'une pièce a pour équation $2x - y + z - 5 = 0$. Donner son vecteur normal et vérifier que A(1 ; 0 ; 3) est sur le plan. *Rép. : $\vec{n}(2 \,; -1 \,; 1)$ ; $2 - 0 + 3 - 5 = 0$ ✓.*
- **Ressources vidéo** : [YouTube — Yvan Monka, géométrie espace](https://www.youtube.com/results?search_query=yvan+monka+g%C3%A9om%C3%A9trie+espace+terminale)

---

# P2.8 · Matrices : opérations, première approche des transformations *(fil 2, Tle maths expertes)*

> **Cours** : [Matrices et rotations : tourner les vecteurs](../fil-2-geometrie-vecteurs/matrices-rotations.md)

- **Prérequis** : vecteurs (P1.7), espace (P2.7).
- **Extension** : algèbre linéaire, changement de base (F212, BUT), **et le chapitre pivot** [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md).
- **Application GMP** : rotations de solides, enchaînement de transformations repère pièce → repère machine, chaînes cinématiques de robots.
- **Formules clés** :

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix} \qquad R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$$

- **Schéma à produire** (la matrice comme machine à transformer des flèches) :

```mermaid
flowchart TB
    V["vecteur (x ; y)<br/>flèche de départ"] --> MM["matrice R(θ)<br/>machine à tourner"] --> W["vecteur image (x′ ; y′)<br/>flèche tournée de θ"]
    E["Ex. : R(90°) envoie<br/>(1 ; 0) sur (0 ; 1)<br/>et (0 ; 1) sur (−1 ; 0)"]
```

- **Exercice pivot** : appliquer $R(90°)$ au vecteur $(3 \,; 1)$. *Rép. : $(0 \cdot 3 - 1 \cdot 1 \,; 1 \cdot 3 + 0 \cdot 1) = (-1 \,; 3)$.*
- **Ressources vidéo** : [YouTube — Yvan Monka, matrices et graphes](https://www.youtube.com/results?search_query=yvan+monka+matrices+terminale+sp%C3%A9)

---

# P2.9 · Radians, cercle trigonométrique, formules *(fil 3, 1ère)*

> **Cours** : [Radians et cercle trigonométrique : faire tourner l'angle](../fil-3-trigonometrie/radians-cercle-trigo.md) et, pour les formules, [Formules d'addition : enchaîner deux rotations, additionner deux vibrations](../fil-3-trigonometrie/formules-addition.md)
>
> **À lire aussi** : [Fonctions sinus et cosinus](../../lycee/mathematiques-terminale/05-sinus-cosinus-equations.md)

- **Prérequis** : cos/sin/tan du triangle rectangle (P1.8).
- **Extension** : forme exponentielle des complexes (P2.10), engrenages et vibrations (BUT).
- **Application GMP** : vitesse angulaire $\omega$ (rad/s) des broches, pas et angle de filetage, oscillations.
- **Formules clés** :

$$\theta = \frac{\ell}{r} \ (\text{rad}) \qquad \cos^2\theta + \sin^2\theta = 1 \qquad v = r\,\omega \qquad \pi \text{ rad} = 180°$$

- **Schéma à produire** (le point tournant) :

```mermaid
flowchart TB
    C["Cercle de rayon 1"] --> P["Point M tournant,<br/>angle θ depuis<br/>l'axe horizontal"]
    P --> Q["cos θ = projection<br/>horizontale<br/>sin θ = projection<br/>verticale<br/>toujours :<br/>cos² + sin² = 1"]
```

- **Exercice pivot** : une broche tourne à 3000 tr/min. Vitesse angulaire en rad/s ? Vitesse de coupe sur un outil de diamètre 20 mm ? *Rép. : $\omega = 3000 \cdot 2\pi/60 = 100\pi \approx 314$ rad/s ; $v = r\omega = 0{,}01 \times 314 \approx 3{,}14$ m/s.*
- **Ressources vidéo** : [YouTube — Yvan Monka, radians et cercle trigo](https://www.youtube.com/results?search_query=yvan+monka+radians+cercle+trigonom%C3%A9trique)

---

# P2.10 · Nombres complexes : de la forme algébrique à la forme exponentielle *(fils 2 et 3, Tle maths expertes)* ⭐ pivot vers le BUT

> **Cours** : [Nombres complexes : un point du plan qu'on peut multiplier](../fil-3-trigonometrie/nombres-complexes.md) (fil 3), puis le maillon partagé avec le fil 2 : [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md)
>
> **Pour aller plus loin** : [Polynômes et racines complexes : factoriser par z − a](../fil-3-trigonometrie/polynomes-racines-complexes.md)

- **Prérequis** : cercle trigonométrique (P2.9), repères (P1.6), exponentielle (P2.4).
- **Extension** : **changement de base par rotation** — voir le chapitre complet [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) — puis alternatif sinusoïdal, torseurs (BUT).
- **Application GMP** : représentation des rotations, signaux sinusoïdaux (courants, vibrations), transformations de repères simplifiées.
- **Formules clés** :

$$z = a + ib = r\,e^{i\theta} = r(\cos\theta + i\sin\theta) \qquad r = \sqrt{a^2 + b^2} \qquad e^{i\theta} \cdot e^{i\theta'} = e^{i(\theta + \theta')}$$

- **Schéma à produire** : voir [Changement de base : multiplier par eⁱᶿ, c'est tourner](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) — le complexe comme flèche (module $r$, argument $\theta$), multiplier = tourner et allonger.
- **Exercice pivot** : mettre $z = 1 + i\sqrt{3}$ sous forme exponentielle, puis calculer $z^4$. *Rép. : $r = 2$, $\theta = \pi/3$ ; $z = 2e^{i\pi/3}$ ; $z^4 = 16e^{i\,4\pi/3} = 16e^{-i\,2\pi/3}$.*
- **Ressources vidéo** : [YouTube — Yvan Monka, complexes terminale](https://www.youtube.com/results?search_query=yvan+monka+complexes+terminale)

---

# P2.11 · Probabilités conditionnelles, arbres pondérés *(fil 4, 1ère)*

> **Cours** : [Probabilités conditionnelles et loi binomiale](../fil-4-statistiques/probabilites-conditionnelles-binomiale.md)

- **Prérequis** : probabilités simples (P1.10), statistiques (P1.9).
- **Extension** : loi binomiale (P2.12), fiabilité et chaînes d'événements (BUT).
- **Application GMP** : "la pièce est conforme *sachant* qu'elle vient de la machine A", contrôle en deux étapes, diagnostic de panne.
- **Formules clés** :

$$P_B(A) = \frac{P(A \cap B)}{P(B)} \qquad P(A \cap B) = P(B) \cdot P_B(A) \qquad P(A) = P(B)P_B(A) + P(\bar{B})P_{\bar{B}}(A) \ \text{(formule des probabilités totales)}$$

- **Schéma à produire** (l'arbre) :

```mermaid
flowchart TB
    R["Pièce au hasard"] --> A{"Machine ?"}
    A -- "0,6 : machine A" --> C{"Conforme ?"}
    A -- "0,4 : machine B" --> D{"Conforme ?"}
    C -- "0,98" --> O1["A et conforme : 0,588"]
    C -- "0,02" --> O2["A et défectueuse : 0,012"]
    D -- "0,95" --> O3["B et conforme : 0,38"]
    D -- "0,05" --> O4["B et défectueuse : 0,02"]
```

- **Exercice pivot** : avec l'arbre ci-dessus, quelle est la probabilité qu'une pièce soit défectueuse ? *Rép. : $0{,}012 + 0{,}02 = 0{,}032$.*
- **Ressources vidéo** : [YouTube — Yvan Monka, probabilités conditionnelles](https://www.youtube.com/results?search_query=yvan+monka+probabilit%C3%A9s+conditionnelles)

---

# P2.12 · Loi binomiale *(fil 4, Tle)*

> **Cours** : [Probabilités conditionnelles et loi binomiale](../fil-4-statistiques/probabilites-conditionnelles-binomiale.md)
>
> **À lire aussi** : [Dénombrement et combinaisons](../../lycee/mathematiques-terminale/04-denombrement-combinaisons.md)

- **Prérequis** : probas conditionnelles (P2.11), écart type (P1.9).
- **Programme officiel** : la loi binomiale (schéma de Bernoulli, épreuves indépendantes) est au programme de spécialité de terminale (BO spécial n° 8 du 25 juillet 2019). La **loi normale n'y figure pas** : elle s'étudie en BAC+1, dans la ressource R1.03 du BUT GMP (voir la [progression BUT GMP](progression-but-gmp.md)).
- **Extension** : loi normale et échantillonnage, puis **MSP, capabilité, tolérancement statistique** (BUT) : le maillon vers le cœur du métier.
- **Application GMP** : nombre de pièces défectueuses dans un lot contrôlé, règle d'acceptation d'un lot.
- **Formules clés** :

$$P(X = k) = \binom{n}{k}p^k(1-p)^{n-k}$$

$$E(X) = np \qquad V(X) = np(1-p)$$

- **Schéma à produire** (le schéma de Bernoulli) :

```mermaid
flowchart TB
    L["Lot : n pièces<br/>tirées au hasard"] --> E["Chaque pièce :<br/>défectueuse (p)<br/>ou conforme (1 − p)"]
    E --> X["X = nombre<br/>de défectueuses"]
    X --> B["X suit la loi<br/>binomiale B(n ; p)"]
```

- **Exercice pivot** : on prélève 10 pièces dans une production à 5 % de défectueuses ; le lot est accepté si l'on trouve au plus une pièce défectueuse. Probabilité d'accepter le lot ? *Rép. : $P(X \le 1) = 0{,}95^{10} + 10 \times 0{,}05 \times 0{,}95^{9} \approx 0{,}599 + 0{,}315 \approx 0{,}914$.*
- **Ressources vidéo** : [YouTube — Yvan Monka, loi binomiale](https://www.youtube.com/results?search_query=yvan+monka+loi+binomiale)

---

# P2.13 · Algorithmique : fonctions, listes, résolution approchée *(fil 5, 1ère-Tle)*

> **Cours** (dichotomie) : [Dichotomie : la boucle qui coupe en deux](../fil-5-algorithmique/dichotomie.md)
>
> **À lire aussi** : [Continuité et valeurs intermédiaires](../../lycee/mathematiques-terminale/02-continuite-valeurs-intermediaires.md)

- **Prérequis** : boucles et tests (P1.11), fonctions (P2.1).
- **Extension** : moindres carrés, simulation, méthodes numériques (BUT).
- **Application GMP** : scripts de calcul de cotes, recherche numérique de la solution d'une équation de mécanique sans formule explicite.
- **Formule clé** : la dichotomie — si $f(a) \cdot f(b) < 0$, une solution est dans $]a \,; b[$ ; on coupe en $\frac{a+b}{2}$ et on recommence.

- **Schéma à produire** (l'intervalle qui se resserre) :

```mermaid
flowchart TB
    A["a = 0, b = 10<br/>f(a) et f(b) de<br/>signes opposés"] --> B["couper en m = 5"] --> C{"f(m) du signe de f(a) ?"}
    C -- oui --> D["solution dans ]m ; b[<br/>nouveau a = m"]
    C -- non --> E["solution dans ]a ; m[<br/>nouveau b = m"]
    D --> B
    E --> B
```

- **Exercice pivot** : résoudre par dichotomie $x^3 - 20 = 0$ à 0,01 près. *Rép. : $x \approx 2{,}71$ en 7 itérations (sur [2 ; 3], car $1/2^7 < 0{,}01$).*
- **Ressources vidéo et méthodes** : [YouTube — Yvan Monka, algorithmes](https://www.youtube.com/results?search_query=yvan+monka+algorithme+dichotomie) · [Maths-Cours — algorithme de Dijkstra étape par étape](https://www.maths-cours.fr/methode/algorithme-de-dijkstra-etape-par-etape/)

---

# P2.14 · Graphes et matrices *(fil 6, Tle maths expertes et NSI)*

> **Cours** : [Modéliser des relations avec des graphes](../fil-6-graphes-reseaux/graphes-modeles-relations.md), [Parcourir un graphe en largeur et en profondeur](../fil-6-graphes-reseaux/graphes-parcours-largeur-profondeur.md) (NSI), [Chaînes, cycles et ponts de Königsberg](../fil-6-graphes-reseaux/graphes-chaines-cycles-euler.md), [Graphes pondérés et algorithme de Dijkstra](../fil-6-graphes-reseaux/graphes-pondere-dijkstra.md), [Centralités et PageRank](../fil-6-graphes-reseaux/graphes-centralite-pagerank.md)

- **Prérequis** : matrices (P2.8), boucles et listes (P1.11, P2.13).
- **Programme officiel** : graphes, matrice d'adjacence et chaînes de Markov en **mathématiques expertes** ; parcours de graphes en **NSI** de terminale (BO spécial n° 8 du 25 juillet 2019). Le théorème d'Euler et l'algorithme de Dijkstra sont des approfondissements hors programme.
- **Extension** : ordonnancement PERT, programmation linéaire, flux d'atelier (BUT, ressource R2.09).
- **Application GMP** : réseau de convoyeurs, gamme de fabrication, plus court trajet d'un chariot dans l'atelier.
- **Formule clé** : le coefficient $(i, j)$ de $A^n$ compte les chemins de longueur $n$ qui vont du sommet $i$ au sommet $j$.

$$(A^2)_{ij} = \sum_k a_{ik}\,a_{kj}$$

- **Schéma à produire** (du graphe à la matrice) :

```mermaid
flowchart TB
    G["Graphe : postes<br/>reliés par<br/>des convoyeurs"] --> A["Matrice d'adjacence A :<br/>1 si une liaison,<br/>0 sinon"]
    A --> P["Puissances de A :<br/>nombre de chemins<br/>de longueur n"]
```

- **Exercice pivot** : trois postes sont reliés deux à deux, de matrice $A = \begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$. Combien de chemins de longueur 2 partent du poste 1 et y reviennent ? *Rép. : $(A^2)_{11} = 0 \times 0 + 1 \times 1 + 1 \times 1 = 2$ (par le poste 2 ou par le poste 3).*
- **Ressources vidéo** : [YouTube — Yvan Monka, graphes et matrices](https://www.youtube.com/results?search_query=yvan+monka+graphes+matrices)

---

# P2.15 · Tolérances et chaînes de cotes *(fil 7, 2nde puis Tle)*

> **Cours** : [Cotes limites et tolérances](../fil-7-dimensionnel/tolerances-cotes-limites.md) (2nde), [Chaînes de cotes : pire cas et méthode RSS](../fil-7-dimensionnel/chaine-de-cotes-extremes-rss.md) (Tle), [Tolérancement géométrique ISO 1101](../fil-7-dimensionnel/tolerancement-geometrique-iso-1101.md) (Tle)

- **Prérequis** : fonctions de référence (P2.1), écart type (P1.9), loi binomiale (P2.12).
- **Programme officiel** : intervalles, $|x - a| \le r$ et inégalités en seconde (BO n° 14 du 2 avril 2026) ; variance d'une somme de variables aléatoires indépendantes et géométrie dans l'espace en spécialité de terminale (BO spécial n° 8 du 25 juillet 2019). La loi normale et la règle $T = 6\sigma$ sont des approfondissements de BAC+1.
- **Extension** : incertitude de mesure, contrôle sur machine à mesurer, décision de conformité (BUT, ressources R1.07 et R2.08).
- **Application GMP** : cotation fonctionnelle d'un montage, jeu entre deux pièces, choix entre pire cas et méthode statistique.
- **Formules clés** :

$$|x - 60| \le 0{,}1 \iff x \in [59{,}9\,;\,60{,}1]$$

$$T_L = T_A + T_B \ \text{(pire cas)} \qquad V(A - B) = V(A) + V(B) \ \text{(indépendance)}$$

- **Schéma à produire** (deux réponses à la même question) :

```mermaid
flowchart TB
    C["Jeu L = A − B"] --> W["Pire cas :<br/>les tolérances<br/>s'additionnent"]
    C --> R["Statistique :<br/>les variances<br/>s'additionnent"]
    W --> D["Plus sûr,<br/>plus cher"]
    R --> E["Plus large,<br/>un risque chiffré"]
```

- **Exercice pivot** : deux cotes ont les tolérances $T_A = 0{,}2$ mm et $T_B = 0{,}3$ mm. Tolérance du jeu au pire cas, puis par la méthode statistique ? *Rép. : pire cas $0{,}2 + 0{,}3 = 0{,}5$ mm ; statistique $\sqrt{0{,}2^2 + 0{,}3^2} = \sqrt{0{,}13} \approx 0{,}36$ mm.*
- **Ressources vidéo** : [YouTube — tolérances et chaînes de cotes](https://www.youtube.com/results?search_query=cha%C3%AEne+de+cotes+tol%C3%A9rances)

---

> Annuaire complet des sites de cours, exercices corrigés, DS/DM et annales : [Ressources maths : où chercher](ressources.md).
