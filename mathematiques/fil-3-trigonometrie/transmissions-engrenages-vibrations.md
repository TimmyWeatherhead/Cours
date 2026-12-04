---
titre: Transmissions, engrenages et vibrations : l'angle partout
niveau: avance
tags: [but-gmp, engrenages, rapport de transmission, vibrations, Bézier, fiche F311]
ordre: 3
resume: Rappots de réduction, trains d'engrenages, fréquences de vibration et courbes de Bézier : le radian et la trigo deviennent les outils de la conception mécanique.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [radians et cercle trigonométrique](radians-cercle-trigo.md) (l'exercice pivot poulies préparait celui-ci) · **Sert à** : dimensionner les transmissions, diagnostiquer les vibrations, tracer les movements de cames (fiche PPN F311)

# Ce que la notion représente

Un engrenage, c'est la poulie de l'exercice pivot rendue **dentée** : le rapport de transmission devient un rapport de **dents**. Et parce que tout tourne, l'angle revient sous une deuxième forme : les **vibrations**, qui sont des sinus, et les **trajectoires** (cames, poignées), qui se tracent avec cos et sin.

```mermaid
flowchart LR
    P["Poulies : i = Dm/Db<br/>(1ère)"] --> G["Engrenages : i = Z2/Z1 = Zs/Ze<br/>trains : i = produit des i"]
    G --> V["Vibrations : x(t) = A sin(ωt + φ)<br/>fréquence des dents = N × Z"]
    G --> B["Courbes de Bézier :<br/>points de contrôle paramétrés"]
    T["Trigo du point tournant<br/>(1ère)"] --> V
    T --> B
```

# Les formules

**Engrenages** (Z = nombre de dents, roue menante Ze, menée Zs) :

$$i = \frac{Z_s}{Z_e} = \frac{N_e}{N_s} \qquad \text{train d'engrenages : } i = \prod_k i_k \qquad m = \frac{d}{Z} \ (\text{module, mm})$$

$$\text{Cylindrée de couple : } C_s = i \times C_e \quad (\text{en négligeant les pertes})$$

**Vibrations** (fréquence f en Hz, ω = 2πf en rad/s) :

$$x(t) = A \sin(\omega t + \varphi) \qquad f_{\text{dents}} = \frac{N \times Z}{60} \ (\text{Hz, à N en tr/min})$$

**Courbes de Bézier cubique** (B points de contrôle, t ∈ [0, 1]) :

$$B(t) = (1-t)^3 P_0 + 3(1-t)^2 t\, P_1 + 3(1-t)\, t^2 P_2 + t^3 P_3$$

| Notion | Signification | Exemple GMP |
|---|---|---|
| rapport i > 1 | réducteur : ↓vitesse, ↑couple | réducteur de convoyeur |
| i < 1 | multiplicateur : ↑vitesse, ↓couple | broche de fraisage |
| module m | taille des dents (contact) | pignon / roue d'un réducteur |
| f dents | signature vibratoire d'un engrenage | analyse vibratoire de maintenance |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Poulies i = Dm/Db<br/>(1ère)"] --> N["Engrenages i = Zs/Ze<br/>vibrations, Bézier (BUT)"]
    T["Point tournant<br/>sin, cos, radians (1ère)"] --> N
    N --> Q["TORSEURS et statique<br/>(fil 2, BUT)"]
    N --> F["MSP et fiabilité<br/>(fils 1 & 4, BUT)"]
```

La poulie donnait $i = D_m/D_b$ avec des rayons ; l'engrenage donne $i = Z_s/Z_e$ avec des dents — **même loi**, car ce qui compte, c'est le rapport des rayons primitifs, et $d = mZ$. Les vibrations sont le point tournant mis en mouvement au cours du temps : $x(t) = A\sin(\omega t + \varphi)$ est exactement la projection verticale du cercle. Et quand le fil 3 croise le fil 2 : le couple transmis $C_s = iC_e$ et les efforts tangentielles sur les dents se traitent avec les torseurs.

# Exemple travaillé

**Réducteur d'entraînement de table de fraiseuse.** Moteur 960 tr/min ; train à deux étages : 1er étage 20 dents → 60 dents ; 2e étage 25 dents → 75 dents.

1. **Rapport de chaque étage** : $i_1 = 60/20 = 3$ ; $i_2 = 75/25 = 3$.
2. **Rapport total** : $i = 3 \times 3 = 9$ — les rapports **se multiplient**.
3. **Vitesse de sortie** : $N_s = 960/9 \approx 106{,}7$ tr/min.
4. **Couple** : pour un moteur fournissant 5 N·m, sortie ≈ 45 N·m (parfait rendement).
5. **Vérification** : $N_e/N_s = 960/106{,}7 = 9 = i$ ✓.

# Pièges classiques

> **Piège classique** : inverser le rapport. Pour un réducteur, $i = Z_s/Z_e > 1$ avec Zs = dents de la **sortie**. Écrire $i = 20/60 = 1/3$ pour un réducteur conduit à multiplier le couple par 1/3 : l'inverse de la réalité. Réflexe : la roue qui a **plus de dents tourne plus lentement**.

> **Piège n°2** : additionner les rapports d'un train au lieu de les multiplier. Deux étages de 3 ne donnent pas 6 mais **9**. Le train d'engrenages est une chaîne de multiplications.

> **Piège n°3** : oublier 2π dans les fréquences. $f = N/60$ donne des Hz, mais $\omega = 2\pi f$ — les formules sin(ωt) exigent ω en **rad/s**, pas en tours/s.

# Exercices corrigés

## Exercice 1 — Motovariateur d'un convoyeur

**Énoncé.** Moteur 1450 tr/min, 4 N·m, entraînant un réducteur 1 étage 17 dents → 68 dents, rendement 0,95. La roue de sortie entraîne le tapis par un tambour de diamètre 200 mm.

1. Rapport et vitesse de sortie (réel).
2. Couple en sortie (réel).
3. Vitesse du tapis.
4. Fréquence d'engrènement (signature vibratoire).

**Solution**

1. $i = 68/17 = 4$ ; $N_s = 1450/4 = 362{,}5$ tr/min théorique, $362{,}5 \times 0{,}95 \approx 344$ tr/min en tenant compte du glissement.
2. $C_s = 4 \times 4 \times 0{,}95 = 15{,}2$ N·m. **Vérification énergie** : $C_e\omega_e = C_s\omega_s$ → $4 \times 151{,}8 \approx 15{,}2 \times 36{,}0$ ✓ (607 vs 547 W, l'écart = pertes 5 %).
3. $v = \pi d N/60 = \pi \times 0{,}2 \times 344/60 \approx 3{,}6$ m/s.
4. $f = \frac{N \times Z_{\text{menée}}}{60} = \frac{344 \times 68}{60} \approx 390$ Hz (ou côté pignon : 344 × 17/60 ≈ 97,5 Hz — les deux fréquences existent, la plus basse est la plus détectable).

## Exercice 2 — Vibration sur une broche (pivot maintenance)

**Énoncé.** Un capteur accélérométrique sur palier d'une broche à 6000 tr/min montre un pic à 500 Hz. L'entraînement est un accouplement direct vers un pignon de 30 dents menant une roue de 90 dents.

1. Fréquence de rotation en Hz.
2. Fréquence d'engrènement.
3. Le pic à 500 Hz est-il explicable ? Que suspecter ?

**Solution**

1. $f_{rot} = 6000/60 = 100$ Hz.
2. $f_{eng} = 100 \times 30 = 3000$ Hz (côté pignon) ou 100 × 90 = 9000 Hz — aucun ne tombe à 500 Hz.
3. Non. 500 Hz = 5 × f_rot : c'est un multiple exact de la fréquence de rotation → signature d'un **défaut localisé tournant avec l'arbre** (déséquilibre harmonique, défaut d'une pastille, jeu d'accouplement). L'analyse en multiples de la fréquence de rotation est le premier réflexe du diagnostiqueur.

## Exercice 3 — Tracer une came (Bézier)

**Énoncé.** Une poignée d'ergonomie suit une Bézier cubique de points de contrôle $P_0(0;0)$, $P_1(20;0)$, $P_2(20;30)$, $P_3(50;30)$ (mm).

1. Point à t = 0,5.
2. Justifier la forme de la courbe sans calcul.

**Solution**

1. À t = 0,5 : coefficients $(1/8, 3/8, 3/8, 1/8)$ → $x = \frac{1}{8}(0 + 3 \times 20 + 3 \times 20 + 0)$… attention, correctement : $x = \frac{1}{8}(0) + \frac{3}{8}(20) + \frac{3}{8}(20) + \frac{1}{8}(50) = 0 + 7{,}5 + 7{,}5 + 6{,}25 = 21{,}25$ mm ; $y = 0 + 0 + \frac{3}{8}(30) + \frac{1}{8}(30) = 11{,}25 + 3{,}75 = 15$ mm. Point (21,25 ; 15).
2. La courbe part de P0 "tirée" vers P1 (tangente horizontale), finit à P3 en arrivant depuis P2 (tangente horizontale) : un S couché adouci. Les points de contrôle **tirent** la courbe sans la toucher — c'est la définition même de "courbe de contrôle" en CAO (tous les logiciels de surface les utilisent).

# Ce qu'il faut retenir

- Engrenage = poulie dentée : $i = Z_s/Z_e = N_e/N_s$ ; les trains **multiplient** les rapports.
- Réducteur : $i > 1$, ↓N, ↑C ; multiplicateur : $i < 1$.
- Vibration = point tournant mis en temps : $x(t) = A\sin(2\pi f t + \varphi)$ ; $f_{eng} = N Z/60$.
- Bézier : la courbe est "tirée" par ses points de contrôle — le langage des surfaces en CAO.
- Image mentale : le train d'engrenages est une chaîne de rapports, chaque maillon multiplie.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Dimensionner un réducteur | $i = Z_s/Z_e$, $N_s = N_e/i$, $C_s = iC_e\eta$ | Exemple travaillé |
| Vitesse linéaire d'un tapis/tambour | $v = \pi d N / 60$ | Exercice 1 |
| Prévoir la signature vibratoire | $f_{eng} = N Z / 60$ | Exercice 2 |
| Diagnostiquer un pic de vibration | multiples de f_rot = défaut tournant | Exercice 2 |
| Tracer une courbe de contrôle CAO | Bézier cubique $B(t)$ | Exercice 3 |

# Ressources et liens

- [Yvan Monka — Trigonométrie et cercle](https://www.youtube.com/results?search_query=yvan+monka+cercle+trigonom%C3%A9trique)
- [Revisetonbut.fr — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
