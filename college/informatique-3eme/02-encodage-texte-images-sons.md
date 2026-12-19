---
id: Timmy-NSI-3EM-ENC-002
titre: Encoder le texte, les images et les sons
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, encodage, ASCII, UTF-8, pixel, RGB, image, son, échantillonnage, taille fichier]
ordre: 2
resume: Pour stocker une lettre, l'ordinateur lui donne un numéro : c'est l'encodage (ASCII, puis UTF-8 pour les accents). Une image est une grille de pixels, chaque pixel codé en RGB (3 octets). Un son est échantillonné : sa qualité dépend de la fréquence d'échantillonnage (Hz) et de la profondeur (bits). La taille d'un fichier se calcule en octets.
---

> **Fil rouge 2 (grandeurs & mesures) et 5 (logique)** · **Vient de** : [binaire et octet](01-binaire-octet-conversions.md) · **Sert à** : [données structurées et CSV](06-donnees-structurees-csv-tableaux.md), [réseaux et objets connectés](09-reseaux-web-objets-communicants.md) → SNT 2de (images, pixels, tailles) · [signaux et codage](../technologie-3eme/07-signaux-codage-information.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · représentation des données : mots (code ASCII étendu), taille d'un fichier image et d'un fichier son

# Ce que la notion représente

## Chaque lettre a son numéro

Pour stocker « A », l'ordinateur ne stocke pas la forme de la lettre : il stocke son **numéro dans une table de codage**. Dans la table **ASCII**, « A » vaut 65, « a » vaut 97, « 0 » vaut 48. Sur un octet (256 valeurs), l'ASCII suffit pour l'anglais. Pour les accents du français (é, è, à, ç…), on utilise **UTF-8**, où une lettre accentuée peut prendre 2 octets.

| Caractère | A | a | é | 0 | (espace) |
|---|---|---|---|---|---|
| Code décimal | 65 | 97 | 233 | 48 | 32 |
| Binaire (1 octet) | 01000001 | 01100001 | — | 00110000 | 00100000 |

Le mot « Salut » fait 5 lettres, donc **5 octets** en ASCII (plus avec des accents en UTF-8).

::: facile
Chaque lettre a un **numéro** dans une table de codage.
« A » porte le numéro 65.
Un caractère simple prend 1 octet.
:::

## Une image est une grille de points

Une **image numérique** est une grille de **pixels** (picture elements). Chaque pixel a une **couleur**, codée en **RGB** : un triplet (Rouge, Vert, Bleu), chaque composante sur **1 octet** (de 0 à 255). Le pixel (255, 0, 0) est rouge vif ; (0, 0, 0) est noir ; (255, 255, 255) est blanc.

- Taille d'une image = nombre de pixels × 3 octets (en RGB non compressé).
- Exemple : une image de 100 × 100 px = 10 000 px × 3 o = 30 000 o = 30 ko environ (30 000/1024 ≈ 29,3 ko).

## Un son est une suite de nombres

Un micro transforme le son en signal électrique ; la carte son **échantillonne** ce signal à intervalles réguliers : la **fréquence d'échantillonnage** (en Hz). À chaque échantillon, elle stocke un nombre sur un certain nombre de bits (**profondeur**). CD audio : 44 100 échantillons par seconde, sur 16 bits, en stéréo (2 canaux) :

- Taille d'1 minute de CD = 44 100 × 16 × 2 × 60 bits = 84 672 000 bits = 10 584 000 o ≈ 10,3 Mo.

::: facile
Image = grille de pixels, chaque pixel = 3 octets (R, V, B).
Taille image = largeur × hauteur × 3 octets.
Son = échantillons × profondeur × canaux × durée.
:::

```mermaid
flowchart TB
    T["Texte : lettre → numéro<br/>(ASCII / UTF-8)"] --> O["1 octet par caractère"]
    I["Image : pixel → (R, V, B)"] --> P["3 octets par pixel"]
    S["Son : échantillon → nombre"] --> E["profondeur (bits) × canaux × durée"]
    O --> F["Taille du fichier (o)"]
    P --> F
    E --> F
```

> **À retenir** : tout fichier est une suite d'octets ; la taille se calcule : texte = nombre de caractères, image = pixels × 3 o, son = fréquence × profondeur × canaux × durée ÷ 8.

# Les formules

## Tailles de fichiers

$$T_{texte} = N_{caract\grave{e}res} \times 1\,o$$

$$T_{image} = L \times H \times 3\,o \quad (RGB)$$

$$T_{son} = f_{ech} \times profondeur_{bit} \times n_{canaux} \times t_s \div 8 \quad (o)$$

**Ce que cela représente.**

- **Données.** L'IHM de la cellule de palettisation affiche un écran de 800 × 600 px en RGB.
- **Méthode.** $T = 800 \times 600 \times 3\,o$.
- **Résultat.** $T = 1\,440\,000\,o = 1\,440\,000 / 1024 \approx 1406\,ko \approx 1{,}37\,Mo$ (non compressé).
- **Interprétation.** Une seule image d'écran pèse plus qu'un millier de pages de texte : c'est pourquoi on **compresse** (JPEG, PNG, MP3).

| Élément | Formule | Unité |
|---|---|---|
| Texte (ASCII) | $N \times 1\,o$ | o |
| Image RGB | $L \times H \times 3\,o$ | o |
| Son | $f \times p \times c \times t \div 8$ | o |

## Le regard du Système international

- Unités du numérique : **bit** (0/1) et **octet o = 8 bit** (chapitre 1). Préfixes binaires : 1 Kio = 1024 o (souvent écrit ko), 1 Mio = 1024 Kio, 1 Gio = 1024 Mio. Le SI réserve k/M/G aux puissances de 10.
- Fréquence d'échantillonnage en **Hz** (unité SI dérivée, s⁻¹) : 44,1 kHz pour un CD.
- Conversions avant le calcul : les bits → octets (÷ 8) ; les durées en secondes ; 44,1 kHz = 44 100 Hz.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    O["Octet : 256 valeurs<br/>(ch. 1)"] --> T["Texte : 1 lettre = 1 octet (ASCII)"]
    O --> I["Image : 1 pixel = 3 octets (RGB)"]
    O --> S["Son : 1 échantillon = plusieurs octets"]
    I --> D["Données structurées,<br/> tableaux (ch. 6)"]
    S --> R["Réseaux, débits (ch. 9)"]
```

L'octet du [chapitre 1](01-binaire-octet-conversions.md) est la « brique » : 1 lettre = 1 octet, 1 pixel = 3 octets, 1 échantillon de son = 2 octets (16 bits). Savoir calculer une taille dit si un fichier « tient » sur une clé USB ou s'il faut le compresser.

# Exemple travaillé

**Quelle taille pour 10 secondes de son de la cellule (alarme), échantillonné à 8 kHz sur 8 bits, en mono ?**

**Étape 1, convertir les unités.** $f = 8\,kHz = 8000\,Hz$ ; profondeur = 8 bit ; canaux = 1 ; $t = 10\,s$.

**Étape 2, calculer le nombre de bits.** $8000 \times 8 \times 1 \times 10 = 640\,000\,bit$.

**Étape 3, convertir en octets.** $640\,000 / 8 = 80\,000\,o = 80\,000/1024 \approx 78{,}1\,ko$.

```python run
f, p, c, t = 8000, 8, 1, 10
T_o = f * p * c * t / 8
print(f"{t} s à {f} Hz, {p} bits, {c} canal : {f*p*c*t} bits = {T_o:.0f} o = {T_o/1024:.1f} ko")
```

![1. Le signal de l'alarme échantillonné 8000 fois par seconde. 2. Le fichier : 640 000 bits = 80 000 o ≈ 78,1 ko](img/encodage-exemple-son.svg)

**Sur le graphe.** Le panneau 1 montre les échantillons sur la courbe du signal ; le panneau 2 donne la taille du fichier.

**Étape 4, interpréter.** 10 s d'alarme = 78 ko : la carte mémoire de l'automate peut stocker des centaines d'alarmes de ce type.

# Pièges classiques

> **Piège 1** : oublier que RGB = 3 octets par pixel. Une image 100 × 100 « pèse 10 000 o » est faux : c'est 30 000 o **Détection :** compter 3 octets (R, V, B) par pixel.

> **Piège 2** : confondre bit et octet dans la taille d'un son. $f \times p \times t$ donne des **bits** ; diviser par 8 pour avoir des octets **Détection :** bits ÷ 8 = o.

> **Piège 3** : oublier les canaux (mono/stéréo). Un CD stéréo a 2 canaux : la taille double **Détection :** stéréo = × 2.

> **Piège 4** : confondre fréquence d'échantillonnage et fréquence du son. Un son de 440 Hz (la) échantillonné à 44 100 Hz : ce n'est pas la même chose — l'échantillonnage doit être au moins le double de la fréquence maximale du son (théorème de Shannon, approfondi au lycée) **Détection :** kHz = milliers d'échantillons par seconde, pas la hauteur du son.

> **Piège 5** : croire qu'un fichier compressé (JPEG, MP3) se calcule comme le non compressé. JPEG/MP3 éliminent des informations : la taille réelle est bien plus petite et imprévisible **Détection :** les formules du cours donnent la taille **non compressée**.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Taille d'un texte (×1)

Un message de 140 caractères (SMS) est codé en ASCII. Quelle taille en octets, puis en ko ?

**Solution.** $140 \times 1\,o = 140\,o = 140/1024 \approx 0{,}137\,ko$.

::: demonstration

**Données.** $N$ caractères, 1 octet par caractère (ASCII).

**On cherche.** La taille $T$.

**Raisonnement.** $T = N \times 1\,o$.

**Conclusion.** $T = N\,o$ ✓.

:::

```python run
N = 140
print(f"{N} caractères = {N} o = {N/1024:.3f} ko")
```

## Exercice 2 — Taille d'une image (×2)

Une photo de 640 × 480 px en RGB (non compressée). Taille en o, ko, puis en bits.

**Solution.** Pixels = $640 \times 480 = 307\,200$. Taille = $307\,200 \times 3 = 921\,600\,o \approx 900\,ko$ (921 600/1024 ≈ 899,4 ko). En bits : $921\,600 \times 8 = 7\,372\,800\,bit$.

::: demonstration

**Données.** $L$, $H$, 3 o par pixel.

**On cherche.** $T$.

**Raisonnement.** $T = L \times H \times 3\,o$.

**Conclusion.** $T = 3\,L\,H$ octets ✓.

:::

```python run
L, H = 640, 480
T = L * H * 3
print(f"{L}×{H} px = {L*H} px ; T = {T} o = {T/1024:.1f} ko = {T*8} bits")
```

![Une image de 640 × 480 px : 307 200 pixels, chacun 3 octets (R, V, B), soit 921 600 o ≈ 900 ko](img/encodage-ex2-image.svg)

**Sur le graphe.** Un zoom sur 3 pixels montre les triplets RGB (255,0,0), (0,255,0), (0,0,255).

## Exercice 3 — Taille d'un son (×3)

Un extrait sonore de 30 s, échantillonné à 22 050 Hz, sur 16 bits, en stéréo. Taille en o puis en ko.

**Solution.** Bits = $22\,050 \times 16 \times 2 \times 30 = 21\,168\,000\,bit$. Octets = $21\,168\,000 / 8 = 2\,646\,000\,o \approx 2578\,ko \approx 2{,}5\,Mo$.

::: demonstration

**Données.** $f$ (Hz), $p$ (bits), $c$ canaux, $t$ (s).

**On cherche.** $T$ en octets.

**Raisonnement.** $T_{bit} = f \times p \times c \times t$ ; $T_o = T_{bit} / 8$.

**Conclusion.** $T_o = \dfrac{f\,p\,c\,t}{8}$ ✓.

:::

```python run
f, p, c, t = 22050, 16, 2, 30
T = f * p * c * t / 8
print(f"{t} s à {f} Hz, {p} bits, {c} canaux : {f*p*c*t} bits = {T:.0f} o = {T/1024:.0f} ko = {T/1024**2:.2f} Mo")
```

## Exercice 4 — Mémoire de l'automate de la cellule (×4, exercice pivot : cellule de palettisation)

L'automate M221 de la cellule ([programmation et robotique](../technologie-3eme/09-programmation-robotique.md)) stocke : le programme (20 ko), un écran IHM de 800 × 600 px en RGB, et 1000 relevés de capteurs (1 relevé = 10 caractères ASCII).

1. Taille de l'écran IHM (o et ko).
2. Taille des 1000 relevés (o).
3. Taille totale (ko). Reste-t-il de la place sur une carte de 64 ko pour le programme ?

**Solution.**

1. Écran : $800 \times 600 \times 3 = 1\,440\,000\,o \approx 1406\,ko$ — **l'écran non compressé ne tient pas sur 64 ko** : en pratique l'IHM est compressée (format graphique allégé).
2. Relevés : $1000 \times 10 = 10\,000\,o \approx 9{,}8\,ko$.
3. Programme + relevés : $20 + 9{,}8 = 29{,}8\,ko < 64\,ko$ ✓ (écran à part, compressé).

::: demonstration

**Données.** Tailles partielles $T_i$ en ko.

**On cherche.** La taille totale et la place restante.

**Raisonnement.** Les tailles s'ajoutent : $T_{tot} = \sum T_i$ ; place restante $= T_{dispo} - T_{tot}$.

**Conclusion.** $T_{tot} = \sum T_i$ ✓ (homogène en ko).

:::

```python run
ecran_o = 800 * 600 * 3
releves_o = 1000 * 10
prog_ko = 20
tot_ko = prog_ko + releves_o / 1024
print(f"écran = {ecran_o} o = {ecran_o/1024:.0f} ko (non compressé)")
print(f"relevés = {releves_o} o = {releves_o/1024:.1f} ko")
print(f"total prog + relevés = {tot_ko:.1f} ko ; place restante sur 64 ko = {64 - tot_ko:.1f} ko")
```

![1. L'écran 800 × 600 RGB = 1 440 000 o ≈ 1406 ko (trop grand non compressé). 2. 1000 relevés de 10 o = 10 000 o ≈ 9,8 ko. 3. Bilan : 29,8 ko utilisés sur 64 ko](img/encodage-ex4-automate.svg)

**Sur le graphe.** Le panneau 3 montre la jauge de mémoire : 29,8 ko utilisés, 34,2 ko libres.

## Exercice 5 — Taille en lettres, image avec compression (×5, synthèse)

Une image de $L \times H$ pixels en RGB non compressée a pour taille $T = 3\,L\,H$ octets. Un format compressé (PNG) divise la taille par un facteur $c$ (taux de compression).

1. Exprimer la taille compressée $T_c$ en fonction de $L$, $H$, $c$. Quelle unité ?
2. Application : $L = 1920$, $H = 1080$ (Full HD), $c = 10$. Calculer $T$ puis $T_c$ en Mo.
3. Combien d'images Full HD compressées tient-on sur une clé de 8 Go ?

**Solution.**

1. $T_c = \dfrac{3\,L\,H}{c}$ octets.
2. $T = 3 \times 1920 \times 1080 = 6\,220\,800\,o \approx 6076\,ko \approx 5{,}93\,Mo$. $T_c = T/10 \approx 0{,}59\,Mo$.
3. $8\,Go = 8 \times 1024\,Mo = 8192\,Mo$. Nombre d'images : $\dfrac{8192}{0{,}593} \approx 13\,800$ images.

::: demonstration

**Théorème.** Taille compressée : $T_c = \dfrac{3\,L\,H}{c}$ ; nombre de fichiers sur une mémoire de $M$ octets : $n = \left\lfloor \dfrac{M}{T_c} \right\rfloor$.

**Démonstration.** La compression divise la taille par $c$ : $T_c = T/c = 3LH/c$. Le nombre de fichiers est le quotient entier de la mémoire par la taille d'un fichier. **Analyse d'unités** : $T_c$ en octets, $n$ sans unité ✓.

:::

```python run
L, H, c = 1920, 1080, 10
T = 3 * L * H
Tc = T / c
M = 8 * 1024**3
print(f"Full HD : T = {T} o = {T/1024**2:.2f} Mo ; compressée (÷{c}) = {Tc/1024**2:.3f} Mo")
print(f"sur 8 Go = {M} o : {M // Tc:.0f} images")
```

# Ce qu'il faut retenir

- **Texte** : 1 caractère = 1 octet (ASCII) ; UTF-8 pour les accents (parfois 2 o). « A » = 65.
- **Image** : grille de pixels ; chaque pixel = 3 octets (R, V, B, chacun 0–255). Taille = $L \times H \times 3\,o$.
- **Son** : échantillons à la fréquence $f$ (Hz), sur $p$ bits, $c$ canaux : taille = $\dfrac{f \times p \times c \times t}{8}$ octets.
- Conversions avant le calcul : bits ÷ 8 = octets ; ko = 1024 o ; durées en secondes.
- Les formules donnent la taille **non compressée** (JPEG/MP3 sont plus petits).
- Image mentale : un fichier est une suite d'octets ; chaque type de contenu « coûte » un certain nombre d'octets.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Taille d'un texte | $N$ caractères × 1 o | Exercice 1 |
| Taille d'une image RGB | $L \times H \times 3\,o$ | Exercice 2 |
| Taille d'un son | $f \times p \times c \times t \div 8$ | Exercice 3 |
| Bilan mémoire | somme des tailles, comparer à la dispo | Exercice 4 |
| Taille compressée | $T \div c$ | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programmes de mathématiques et de technologie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [éduscol — SNT seconde (images, pixels, tailles)](https://eduscol.education.gouv.fr/5841/programmes-et-ressources-en-sciences-numeriques-et-technologie-voie-gt)
- [YouTube — encodage des caractères ASCII UTF-8](https://www.youtube.com/results?search_query=encodage+caract%C3%A8res+ASCII+UTF-8+cours)
- [YouTube — image numérique, pixel, RGB](https://www.youtube.com/results?search_query=image+num%C3%A9rique+pixel+RGB+cours+coll%C3%A8ge)
- [Signaux et codage de l'information (technologie 3e, ch. 7)](../technologie-3eme/07-signaux-codage-information.md)
- [Binaire et octet (NSI 3e, ch. 1)](01-binaire-octet-conversions.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
