---
titre: Progression · de la 3ème à la 2nde
niveau: debutant
tags: [parcours, progression, 3eme, seconde]
ordre: 3
resume: Palier 1 : les notions qui fondent les cinq premiers fils rouges, avec prérequis, extensions et exercices pivots.
---

> Objectif du palier : **poser les fondations des cinq premiers fils rouges**. C'est l'étape à ne pas brûler : chaque notion de ce palier est un prérequis direct de plusieurs maillons du lycée et du BUT.
>
> Ordre conseillé : suivre les fiches dans l'ordre numéroté, en enchaînant les fils rouges plutôt que de finir un fil avant de commencer l'autre.

```mermaid
flowchart TB
    subgraph F1["Fil 1 · Linéarité"]
        N1["P1.1<br/>Proportionnalité"]
        N2["P1.2<br/>Calcul littéral"]
        N3["P1.3<br/>Fonctions"]
    end
    subgraph F2["Fil 2 · Géométrie"]
        N4["P1.4<br/>Pythagore"]
        N5["P1.5<br/>Thalès"]
        N6["P1.6<br/>Repères"]
        N7["P1.7<br/>Vecteurs"]
    end
    subgraph F3["Fil 3 · Trigo"]
        N8["P1.8<br/>Cosinus"]
    end
    subgraph F4["Fil 4 · Stats"]
        N9["P1.9<br/>Statistiques"]
        N10["P1.10<br/>Probabilités"]
    end
    subgraph F5["Fil 5 · Algo"]
        N11["P1.11<br/>Algorithmique"]
    end
    N1 --> N3
    N2 --> N3
    N4 --> N6 --> N7
    N4 --> N8
    N9 --> N10
    N11 -.-> N3
    click N1 href "../fil-1-linearite/proportionnalite-fonctions.md"
    click N2 href "../fil-5-algorithmique/equations-calcul-litteral.md"
    click N3 href "../fil-1-linearite/proportionnalite-fonctions.md"
    click N4 href "../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md"
    click N5 href "../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md"
    click N6 href "../fil-2-geometrie-vecteurs/reperes-vecteurs.md"
    click N7 href "../fil-2-geometrie-vecteurs/reperes-vecteurs.md"
    click N8 href "../fil-3-trigonometrie/trigonometrie-triangle.md"
    click N9 href "../fil-4-statistiques/statistiques-descriptives.md"
    click N10 href "../fil-4-statistiques/probabilites-simples.md"
    click N11 href "../fil-5-algorithmique/algorithmique-boucles.md"
```

---

# P1.1 · Proportionnalité, pourcentages, échelles *(fil 1)*

> **Cours** (avec P1.3, fonctions) : [De la proportionnalité aux fonctions : décrire une dépendance](../fil-1-linearite/proportionnalite-fonctions.md)

- **Prérequis** : multiplication, division.
- **Extension** : fonctions linéaires (P1.3) → dérivation (P2) → ajustement de courbes (BUT).
- **Application GMP** : échelles de plans CAO (1:2, 1:5), pourcentages de rebut, conversion d'unités (mm ↔ m), coûts proportionnels aux quantités.
- **Formule clé** :

$$y = k \cdot x \qquad \text{(tableau de proportionnalité, coefficient } k\text{)}$$

- **Schéma à produire** :

```mermaid
flowchart TB
    X["grandeur x<br/>(ex. : longueur réelle)"] -- "× k (ex. : échelle 1/50)" --> Y["grandeur y<br/>(ex. : longueur<br/>sur plan)"]
    Y -- "÷ k" --> X
```

- **Exercice pivot** : une pièce de 240 mm est représentée sur un plan à l'échelle 1:2,5. Quelle longueur sur le plan ? Et pour 1:5 ? *Rép. : 96 mm ; 48 mm.*
- **Ressources vidéo** : [Khan Academy FR — proportionnalité](https://fr.khanacademy.org/math/4eme) · [YouTube — Yvan Monka, proportionnalité 3ème](https://www.youtube.com/results?search_query=yvan+monka+proportionnalit%C3%A9+3%C3%A8me)

---

# P1.2 · Calcul littéral, équations *(fils 1 et 5)*

> **Cours** : [Équations et calcul littéral : remonter une formule](../fil-5-algorithmique/equations-calcul-litteral.md)

- **Prérequis** : calcul numérique, priorités.
- **Extension** : fonctions (P1.3), algorithmique (P1.11), résolution approchée (palier 2).
- **Application GMP** : toute formule de la mécanique s'inverse — trouver une cote connaissant une dimension finale, inverser une formule de couple ou de vitesse de coupe.
- **Formules clés** :

$$a(x + b) = ax + ab \qquad ax + b = c \iff x = \frac{c - b}{a}$$

- **Schéma à produire** (l'équation comme balance) :

```mermaid
flowchart TB
    E["ax + b = c"] --> O1["soustraire b des<br/>deux côtés"]
    O1 --> E2["ax = c − b"]
    E2 --> O2["diviser par a des<br/>deux côtés"]
    O2 --> E3["x = (c − b) / a"]
```

- **Exercice pivot** : la vitesse de coupe d'un tour est $V_c = \dfrac{\pi \cdot D \cdot N}{1000}$ ($V_c$ en m/min, $D$ diamètre en mm, $N$ tr/min). Calculer $D$ si $V_c = 25$ m/min et $N = 800$ tr/min. *Rép. : $D \approx 9{,}95$ mm.*
- **Ressources vidéo** : [YouTube — Yvan Monka, équations 3ème](https://www.youtube.com/results?search_query=yvan+monka+%C3%A9quations+3%C3%A8me) · [Khan Academy FR — calcul littéral](https://fr.khanacademy.org/math/3eme-4eme)

---

# P1.3 · Fonctions : image, antécédent, lecture graphique *(fil 1)*

> **Cours** (avec P1.1) : [De la proportionnalité aux fonctions : décrire une dépendance](../fil-1-linearite/proportionnalite-fonctions.md)

- **Prérequis** : proportionnalité (P1.1), calcul littéral (P1.2).
- **Extension** : variations et dérivation (P2.1, P2.2) — tout le reste du fil 1.
- **Application GMP** : lecture de courbes constructeur (couple en fonction du régime), courbes d'étalonnage de capteurs, courbe de coût en fonction de la série.
- **Formule clé** :

$$f : x \mapsto f(x) \qquad f(x) = ax + b \ \text{(affine)} \qquad f(x) = ax \ \text{(linéaire)}$$

- **Schéma à produire** (la fonction comme machine, puis la courbe comme graphique de la machine) :

```mermaid
flowchart TB
    X["x = 4"] --> M["machine f(x) = 2x + 1"] --> Y["f(4) = 9"]
```

```mermaid
flowchart TB
    A["Courbe de f"] --> B["Pour lire une image :<br/>part de x, monte<br/>jusqu'à la courbe,<br/>lis f(x)"]
    A --> C["Pour lire un<br/>antécédent : part de<br/>y, descends jusqu'à<br/>la courbe, lis x"]
```

- **Exercice pivot** : le coût de production de $n$ pièces est $C(n) = 8n + 1500$ (en €). Que représente 8 ? et 1500 ? Coût pour 100 pièces ? Pour quel $n$ le coût vaut 7900 € ? *Rép. : coût unitaire matière, coût fixe d'installation ; 2300 € ; $n = 800$.*
- **Ressources vidéo** : [YouTube — Yvan Monka, fonctions 3ème](https://www.youtube.com/results?search_query=yvan+monka+fonctions+3%C3%A8me)

---

# P1.4 · Théorème de Pythagore et sa réciproque *(fil 2)*

> **Cours** : [Le théorème de Pythagore : vérifier un angle droit](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) (premier maillon du fil 2)

- **Prérequis** : carrés et racines carrées.
- **Extension** : distance dans un repère (P1.6), produit scalaire (P2.6), norme de vecteur (fil 2 entier), contrôle d'équerrage (voir l'exemple complet [Le théorème de Pythagore : vérifier un angle droit](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md)).
- **Application GMP** : vérification de l'équerrage d'un montage (méthode 3-4-5), diagonale de galette, contrôle dimensionnel au pied à coulisse.
- **Formules clés** :

$$\text{(direct)} \quad BC^2 = AB^2 + AC^2 \qquad \text{(réciproque)} \quad BC^2 = AB^2 + AC^2 \Rightarrow \text{le triangle est rectangle en } A$$

- **Schéma à produire** : voir l'exemple complet [Le théorème de Pythagore : vérifier un angle droit](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) (triangle avec les trois carrés construits sur les côtés).
- **Exercice pivot** : un montage doit être d'équerre. On mesure AB = 30 cm, AC = 40 cm, BC = 51 cm. Est-il d'équerre ? *Rép. : $30^2 + 40^2 = 2500 \ne 51^2 = 2601$, non — l'angle en A n'est pas droit.*
- **Ressources vidéo** : [YouTube — Yvan Monka, Pythagore 3ème](https://www.youtube.com/results?search_query=yvan+monka+pythagore+3%C3%A8me)

---

# P1.5 · Théorème de Thalès, agrandissement et réduction *(fil 2)*

> **Cours** : [Le théorème de Thalès : proportions et mises à l'échelle](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)

- **Prérequis** : proportionnalité (P1.1).
- **Extension** : triangles semblables, projections, mise à l'échelle de mécanismes.
- **Application GMP** : réduction de maquette, rapport de transmission par galets de friction, ombre projetée pour mesurer une hauteur inaccessible.
- **Formule clé** :

$$\frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC} \qquad (\text{avec } (MN) \parallel (BC))$$

- **Schéma à produire** :

```mermaid
flowchart TB
    A["Sommet A"] --- B["B"] --- C["C (base)"]
    A --- M["M"] --- N["N"]
    D1["(MN) ∥ (BC)"] --> F["Thalès : AM/AB =<br/>AN/AC = MN/BC"]
```

- **Exercice pivot** : le mur pignon d'un atelier a une hauteur de 6 m. À midi, il projette une ombre de 4,5 m ; une règle de 1 m projette une ombre de 0,75 m. Vérifier la hauteur par Thalès. *Rép. : $h/1 = 4{,}5/0{,}75 = 6$ m.*
- **Ressources vidéo** : [YouTube — Yvan Monka, Thalès 3ème](https://www.youtube.com/results?search_query=yvan+monka+thales+3%C3%A8me)

---

# P1.6 · Repères et coordonnées *(fil 2)*

> **Cours** (avec P1.7, vecteurs) : [Repères, coordonnées et vecteurs : le plan cartésien](../fil-2-geometrie-vecteurs/reperes-vecteurs.md)

- **Prérequis** : Pythagore (P1.4), Thalès (P1.5).
- **Extension** : vecteurs (P1.7), géométrie de l'espace (P2.7), **axes X/Y/Z des machines-outils** (BUT).
- **Application GMP** : lecture et écriture de coordonnées sur une machine à commandes numériques, cotation cartésienne d'un plan d'usinage, origine programme (OPI).
- **Formules clés** :

$$M(x_M \,; y_M) \qquad AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$$

- **Schéma à produire** :

```mermaid
flowchart TB
    O["Origine O (0 ; 0)<br/>= point zéro machine"] --- X["axe X<br/>(longitudinal)"]
    O --- Y["axe Y<br/>(transversal)"]
    M["Point M (120 ; 45)<br/>= cote de la fraise"] -.-> O
```

- **Exercice pivot** : deux trous de perçage sont aux points A(20 ; 15) et B(90 ; 75) en mm. Quelle distance sépare les centres ? *Rép. : $\sqrt{70^2 + 60^2} \approx 92{,}2$ mm.*
- **Ressources vidéo** : [YouTube — Yvan Monka, repères et coordonnées](https://www.youtube.com/results?search_query=yvan+monka+rep%C3%A8re+coordonn%C3%A9es)

---

# P1.7 · Vecteurs : translation, somme, colinéarité *(fil 2, 2nde)*

> **Cours** (avec P1.6, repères) : [Repères, coordonnées et vecteurs : le plan cartésien](../fil-2-geometrie-vecteurs/reperes-vecteurs.md)

- **Prérequis** : repères (P1.6).
- **Extension** : produit scalaire (P2.6), espace (P2.7), matrices et rotations (P2.8), torseurs (BUT).
- **Application GMP** : déplacements de table de machine, somme des efforts sur un solide (première approche de la statique), trajectoires de chariots.
- **Formules clés** :

$$\vec{AB} = \begin{pmatrix} x_B - x_A \\ y_B - y_A \end{pmatrix} \qquad \vec{AB} + \vec{BC} = \vec{AC} \ \text{(Chasles)}$$

- **Schéma à produire** (relation de Chasles comme chaînage de flèches) :

```mermaid
flowchart TB
    A["A"] -- "AB→" --> B["B"] -- "BC→" --> C["C"]
    A -. "AC→ = AB→ + BC→" .-> C
```

- **Exercice pivot** : un chariot part de A(0 ; 0), subit le déplacement $\vec{u}(30 \,; 40)$ puis $\vec{v}(-10 \,; 25)$ (en mm). Où est-il ? Est-il revenu à l'origine ? *Rép. : (20 ; 65), non.*
- **Ressources vidéo** : [YouTube — Yvan Monka, vecteurs seconde](https://www.youtube.com/results?search_query=yvan+monka+vecteurs+seconde)

---

# P1.8 · Trigonométrie du triangle rectangle *(fil 3)*

> **Cours** : [Trigonométrie dans le triangle rectangle : cosinus, sinus, tangente](../fil-3-trigonometrie/trigonometrie-triangle.md)

- **Prérequis** : Pythagore (P1.4).
- **Extension** : radians et cercle trigonométrique (P2.9), complexes (P2.10), transmissions et vibrations (BUT).
- **Application GMP** : angle de dépouille et d'attaque d'outil, décomposition d'un effort incliné sur un banc d'essai, pentes et angles de chambrage.
- **Formules clés** :

$$\cos\hat{A} = \frac{\text{adjacent}}{\text{hypoténuse}} \qquad \sin\hat{A} = \frac{\text{opposé}}{\text{hypoténuse}} \qquad \tan\hat{A} = \frac{\text{opposé}}{\text{adjacent}}$$

- **Schéma à produire** :

```mermaid
flowchart TB
    T["Triangle rectangle en B"] --> L["hypoténuse = côté<br/>opposé à l'angle droit<br/>(le plus long)"]
    T --> M["adjacent à l'angle A =<br/>côté qui touche A sans<br/>être l'hypoténuse"]
    T --> N["opposé à l'angle A =<br/>le côté qui ne<br/>touche pas A"]
```

- **Exercice pivot** : un effort de 500 N est exercé sur une poignée inclinée de 30° par rapport à l'horizontale. Composante horizontale ? verticale ? *Rép. : $500\cos 30° \approx 433$ N ; $500\sin 30° = 250$ N.*
- **Ressources vidéo** : [YouTube — Yvan Monka, trigonométrie triangle rectangle](https://www.youtube.com/results?search_query=yvan+monka+cosinus+sinus+tangente)

---

# P1.9 · Statistiques descriptives et dispersion *(fil 4, 3ème puis 2nde)*

> **Cours** : [Statistiques descriptives : moyenne, médiane, quartiles](../fil-4-statistiques/statistiques-descriptives.md) (3ème), puis [Écart type : mesurer la dispersion d'une série](../fil-4-statistiques/ecart-type-dispersion.md) (2nde)

- **Prérequis** : calcul numérique.
- **Extension** : probabilités (P1.10), loi binomiale (P2.12), loi normale (BAC+1, ressource R1.03 du BUT), **MSP et capabilité** (BUT).
- **Application GMP** : contrôle par échantillonnage d'une série de pièces, moyenne et dispersion d'un diamètre usiné.
- **Formules clés** :

$$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i \qquad \sigma = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(x_i - \bar{x})^2} \qquad \text{médiane : valeur centrale des données ordonnées}$$

- **Schéma à produire** (même moyenne, dispersions différentes) :

```mermaid
flowchart TB
    subgraph LotA["Lot A : σ petit"]
        direction TB
        A1["24,98 · 25,00 · 25,02<br/>moyenne 25,00 —<br/>pièces régulières"]
    end
    subgraph LotB["Lot B : σ grand"]
        direction TB
        B1["24,80 · 25,00 · 25,20<br/>moyenne 25,00 —<br/>pièces irrégulières"]
    end
    C["Même moyenne ≠<br/>même qualité :<br/>l'écart type mesure<br/>la dispersion"] --- LotA
    C --- LotB
```

- **Exercice pivot** : contrôle d'un alésage nominal 25 mm sur 5 pièces : 25,02 / 24,97 / 25,01 / 24,99 / 25,01. Calculer moyenne et étendue. *Rép. : $\bar{x} = 25{,}00$ mm ; étendue 0,05 mm.*
- **Ressources vidéo** : [YouTube — Yvan Monka, statistiques seconde](https://www.youtube.com/results?search_query=yvan+monka+statistiques+seconde)

---

# P1.10 · Probabilités simples *(fil 4, 3ème)*

> **Cours** : [Probabilités simples : quantifier le hasard d'un lot](../fil-4-statistiques/probabilites-simples.md)

- **Prérequis** : statistiques (P1.9), fractions.
- **Extension** : arbres pondérés et probas conditionnelles (P2.11), fiabilité (BUT).
- **Application GMP** : taux de rebut d'un lot, probabilité qu'une pièce prélevée au hasard soit conforme, tirage au sort des pièces à contrôler.
- **Formule clé** :

$$P(A) = \frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$$

- **Schéma à produire** :

```mermaid
flowchart TB
    D["Lot de 200 pièces<br/>(196 conformes,<br/>4 défectueuses)"] --> P1["P(conforme) =<br/>196/200 = 0,98"]
    D --> P2["P(défectueuse) =<br/>4/200 = 0,02"]
```

- **Exercice pivot** : sur 500 pièces, 12 sont hors tolérance. Quelle est la probabilité qu'une pièce prise au hasard soit hors tolérance ? Sur un échantillon de 20, combien hors tolérance en espérance ? *Rép. : 0,024 ; 0,48 pièce.*
- **Ressources vidéo** : [YouTube — Yvan Monka, probabilités troisième](https://www.youtube.com/results?search_query=yvan+monka+probabilit%C3%A9s+troisi%C3%A8me)

---

# P1.11 · Algorithmique : variables, boucles, tests *(fil 5, 2nde)*

> **Cours** : [Algorithmique et boucles : faire répéter la machine](../fil-5-algorithmique/algorithmique-boucles.md)

- **Prérequis** : calcul littéral (P1.2), fonctions (P1.3).
- **Extension** : fonctions et listes (P2.13), dichotomie et moindres carrés (paliers 2 et 3), Python en BUT.
- **Application GMP** : programmes de perçage (séquence, répétition), automates, tableurs de calcul de cotes.
- **Formule clé** : la structure `si / pour / tant que` — un algorithme est une fonction $f$ découpée en étapes exécutables.

- **Schéma à produire** (organigramme) :

```mermaid
flowchart TB
    D["Début : n pièces à<br/>percer, i = 0"] --> T{"i < n ?"}
    T -- oui --> P["percer le trou<br/>n°i, i = i + 1"] --> T
    T -- non --> F["Fin : les n trous<br/>sont percés"]
```

- **Exercice pivot** : écrire l'algorithme qui calcule la moyenne d'une série de mesures entrées une à une, sans savoir à l'avance combien il y en a (sentinelle : entrer −1 pour arrêter).
- **Ressources vidéo** : [YouTube — Yvan Monka, algorithmique seconde](https://www.youtube.com/results?search_query=yvan+monka+algorithmique+seconde) · [France IOI](https://www.france-ioi.org/)

---

> Annuaire complet des sites de cours, exercices corrigés, DS/DM et annales : [Ressources maths : où chercher](ressources.md).
