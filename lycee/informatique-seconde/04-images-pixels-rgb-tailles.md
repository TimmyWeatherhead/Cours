---
id: Timmy-INF-2DE-IPIX-001
titre: Représentation des données (2) — images numériques : pixels, RGB, tailles
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, SNT, image, pixel, RGB, définition, taille, compression, débit]
ordre: 4
resume: Une image numérique est une grille de pixels. Chaque pixel a une couleur codée en RGB (3 octets, 24 bits, 16 777 216 couleurs). La taille brute vaut L × l × 3 o ; la compression (JPEG) réduit le fichier.
---

> **Fil rouge 2 (grandeurs & mesures) et 5 (logique & algorithmique)** · **Vient de** : [binaire, hexa, tailles](03-binaire-hexadecimal-encodage-caracteres.md) · [signaux et codage en 3e](../../college/technologie-3eme/07-signaux-codage-information.md) · **Sert à** : [Internet : les images sont servies en HTTP](06-internet-client-serveur-dns-http-url.md) · [IHM web : la balise img](09-ihm-web-objets-connectes-donnees-personnelles.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · parties « Nombres et calculs » et « Algorithmique et programmation » : puissances, grandes quantités, calculs en Python

> **Au-delà du programme** · ce cours suit surtout l'enseignement de sciences numériques et technologie (SNT) de seconde, thème « La photographie numérique ». Son programme est au BO spécial n° 1 du 22 janvier 2019.

**À la fin de ce cours, vous saurez :**

- lire une couleur écrite en hexadécimal (exercice 1) ;
- calculer la taille d'une image (exercices 2 et 3) ;
- calculer un taux de compression (exercice 4) ;
- calculer une durée d'envoi et une énergie (exercice 5) ;
- estimer la taille d'une vidéo (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'image matricielle : une grille de pixels

Une **image numérique** est une grille de **pixels** (picture elements). La **définition** est le nombre de pixels : $4000 \times 3000 = 12000000$ px, soit 12 Mpx (méga-pixels). L'**écran Full HD** fait $1920 \times 1080 = 2073600$ px.

::: facile
Une image est une grille de petits carrés.
Chaque petit carré est un pixel.
Chaque pixel a une seule couleur.
Plus il y a de pixels, plus l'image est fine.
:::

## La couleur RGB : 3 octets par pixel

En **RGB** (Rouge, Vert, Bleu), chaque pixel vaut 3 nombres de 0 à 255, soit **3 octets = 24 bits** : la couleur `#FF8000` vaut $(255, 128, 0)$. Avec 24 bits, on code $2^{24} = 16777216$ couleurs. En **niveaux de gris**, un seul nombre suffit : 256 niveaux = 8 bits/px (1 o), 16 niveaux = 4 bits/px.

![Un pixel RGB : trois octets R = 255, V = 128, B = 0, soit la couleur #FF8000 ; 24 bits = 16 777 216 couleurs](img/04-pixel-rgb.svg)

::: facile
Une image = une grille de **pixels** ; la définition = L × l.
RGB (Rouge, Vert, Bleu) : 3 octets par pixel.
Cela fait 2^24 = 16 777 216 couleurs.
Taille brute = L × l × 3 o.
:::

## La taille en mémoire, et la compression

La **taille brute** d'une image RGB vaut $L \times l \times 3$ octets. Le **JPEG** compresse (avec pertes) : une photo de 36 Mo peut tenir en 2,5 Mo. Le **taux de compression** vaut taille brute / taille compressée.

::: facile
Une image brute garde tous les pixels.
Une image compressée prend moins de place.
Le format JPEG (groupe d'experts en photographie) retire des détails peu visibles.
:::

# Les formules

| Grandeur | Formule | Exemple | Unité |
|---|---|---|---|
| Définition | $n_{px} = L \times l$ | $4000 \times 3000 = 12000000$ px | px |
| Couleurs sur $p$ bits | $2^p$ | $p = 24$ → $16777216$ | sans unité |
| Taille brute | $T = L \times l \times p / 8$ | RGB : $12000000 \times 24/8 = 36000000$ o | o |
| Taille en Mo (SI) / Mio | $T / 10^6$ / $T / 1024^2$ | $36000000$ o = 36 Mo = 34,33 Mio | Mo, Mio |
| Taux de compression | $\tau = T_{brute} / T_{compressée}$ | $36\,000\,000 / 2\,500\,000 = 14{,}4$ | sans unité |
| Durée d'envoi | $t = 8T / D$ | 36 000 000 o à 20 Mbit/s → 14,4 s | s |
| Énergie d'un envoi | $E = P \times t$ | $5\,\text{W} \times 14{,}4\,\text{s} = 72\,\text{J}$ | J |

## Le regard du Système international

- Taille en **octets** ($1\,\text{o} = 8\,\text{bits}$) : préfixes SI $1\,\text{ko} = 10^3\,\text{o}$, $1\,\text{Mo} = 10^6\,\text{o}$, $1\,\text{Go} = 10^9\,\text{o}$ ; préfixes binaires $1\,Kio = 1024\,\text{o}$, $1\,\text{Mio} = 1024^2\,\text{o}$, $1\,\text{Gio} = 1024^3\,\text{o}$. Les débits suivent les préfixes SI : $1\,\text{Mbit/s} = 10^6\,\text{bit/s}$. Le débit se mesure en **bit/s**.
- **Énergie** : $1\,\text{J} = 1\,\text{W·s}$ (unité dérivée du SI) ; $1\,\text{kWh} = 3{,}6\,\text{MJ}$. La seconde s est l'unité de base (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $T = L\,l\,p/8$ | px × bit / 8 | o ✓ |
| $t = 8T/D$ | (o × 8) / (bit/s) = bit/(bit/s) | s ✓ |
| $E = P\,t$ | W × s | J ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Binaire, hexa, tailles (ch. 3)"] --> B["Images : pixels, RGB,<br/>tailles (ch. 4)"]
    B --> C["Pages web : les images sont<br/>servies en HTTP (ch. 6)"]
    B --> D["IHM web : la balise img (ch. 9)"]
```

Le chapitre 3 donnait les unités (octet, bit, Mo). Ce chapitre les applique aux images. Chaque pixel coûte 3 o en RGB, donc une image de 12 Mpx pèse 36 000 000 o bruts. Son envoi prend un temps $t = 8T/D$ que l'on convertit en secondes (unité SI).

# Exemple travaillé

**Taille et envoi d'une photo.** Un appareil photo produit des images de $4000 \times 3000$ px en RGB (24 bits/px). Calculer la taille brute en octets, en Mo et en Mio, la taille en noir et blanc (1 bit/px). Puis le temps d'envoi à $20\,\text{Mbit/s}$ et l'énergie consommée par un émetteur de $5\,\text{W}$.

**Étape 1, la définition.** $4000 \times 3000 = 12000000$ px, soit 12 Mpx.

**Étape 2, la taille RGB.** Chaque pixel vaut 3 o :

$$T = 12000000 \times 3 = 36000000\,\text{o} = 36\,\text{Mo} \, (SI) = 34{,}33\,\text{Mio} \, (1024^2)$$

**Étape 3, le noir et blanc.** 1 bit par pixel : $12000000$ bits $= 1500000\,\text{o} = 1{,}5\,\text{Mo}$ (24 fois moins qu'en RGB).

**Étape 4, le temps d'envoi.** $20\,\text{Mbit/s} = 2 \times 10^7\,\text{bit/s}$ ; $36000000 \times 8 = 288000000\,\text{bits}$ :

$$t = \frac{288000000}{2 \times 10^7} = 14{,}4\,\text{s}$$

**Étape 5, l'énergie et le graphe.** $E = P \times t = 5 \times 14{,}4 = 72\,\text{J}$. Le graphe trace la taille en fonction de la définition.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
L, l = 4000, 3000
px = L * l
t24 = px * 3
t1 = px // 8
print("4000 x 3000 =", px, "px ; RGB24 :", t24, "o =", fr(t24 / 1e6, 2),
      "Mo =", fr(t24 / 1024 ** 2, 2), "Mio")
print("N&B 1 bit/px :", t1, "o =", fr(t1 / 1e6, 2), "Mo")
t = t24 * 8 / (20 * 10 ** 6)
print("envoi à 20 Mbit/s : t =", fr(t, 1), "s ; E = P x t = 5 W x t =",
      fr(5 * t, 1), "J")
```

![Taille en Mo en fonction de la définition en Mpx : RGB24 = 3 Mo par Mpx (12 Mpx -> 36 Mo), noir et blanc 1 bit = 0,125 Mo par Mpx (12 Mpx -> 1,5 Mo)](img/04-graphe-tailles.svg)

**Sur le graphe.**

- **Deux droites.** RGB24 : pente 3 Mo par Mpx (24 bits = 3 o par pixel) ; N&B : pente 0,125 Mo par Mpx (1 bit = 1/8 o).
- **Lecture.** À 12 Mpx, on lit 36 Mo (RGB24) et 1,5 Mo (N&B) : le noir et blanc pèse 24 fois moins.
- **Interprétation.** La taille brute se calcule toujours : $T = L \times l \times p / 8$ ; seule la compression (JPEG) change le fichier final.

# Pièges classiques

> **Piège classique** : compter 3 bits au lieu de 3 octets. RGB = 24 **bits** = 3 **octets** par pixel, pas 3 bits. Avec 3 bits on n'aurait que $2^3 = 8$ couleurs. **Détection** : 24 bits → $2^{24} = 16777216$ couleurs.

> **Piège n°2** : confondre Mo (SI) et Mio (binaire). $36000000\,\text{o} = 36\,\text{Mo}$ (divisé par $10^6$) mais $= 34{,}33\,\text{Mio}$ (divisé par $1024^2$). **Détection** : préciser SI (puissances de 10) ou binaire (puissances de 1024).

> **Piège n°3** : noir et blanc en 1 octet. 256 niveaux de gris = 8 bits = **1 o** ; mais un vrai noir et blanc (2 niveaux) = 1 bit/px = 1/8 o. **Détection** : 2 niveaux → 1 bit, pas 8.

> **Piège n°4** : taille compressée pour le calcul de débit. Le JPEG compresse (36 Mo → 2,5 Mo) ; le débit se calcule sur la taille **effectivement envoyée**. **Détection** : quelle taille le fichier fait-il réellement ?

> **Piège n°5** : oublier le facteur 8 bit/octet. $t = 8T/D$ : la taille en octets doit être convertie en bits avant de diviser par le débit en bit/s. **Détection** : bit / (bit/s) = s ✓.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Lire une couleur hexa

Donner les composantes (R, V, B) de `#FF8000` et de `#00FF00`.

**Solution.** `#FF8000` : FF = 255, 80 = 128, 00 = 0 → $(255, 128, 0)$ (orange). `#00FF00` : $(0, 255, 0)$ (vert pur).

```python run
print("#FF8000 -> R =", int("FF", 16), "V =", int("80", 16), "B =",
      int("00", 16))
print("#00FF00 -> R =", int("00", 16), "V =", int("FF", 16), "B =",
      int("00", 16))
```

::: demonstration
**Données.** Une couleur hexa `#RRVVBB`, 2 chiffres par composante.

**On cherche.** $(R, V, B)$.

**Raisonnement.** Démonstration directe : chaque composante est un nombre de 2 chiffres hexa : $R = 16 c_1 + c_0$, idem pour V et B.

**Conclusion.** `#FF8000` = $(255, 128, 0)$. Analyse d'unités : sans unité (0-255).
:::

## Exercice 2 (×2) — Taille d'un écran Full HD en RGB

Calculer la définition de $1920 \times 1080$, puis la taille RGB24 en o, Mo (SI) et Mio.

**Solution.** $1920 \times 1080 = 2073600$ px. RGB24 : $2073600 \times 3 = 6220800\,\text{o} = 6{,}22\,\text{Mo}$ (SI) $= 5{,}93\,\text{Mio}$ (binaire).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
px = 1920 * 1080
t = px * 3
print("1920 x 1080 =", px, "px ; RGB24 :", t, "o =", fr(t / 1e6, 2), "Mo =",
      fr(t / 1024 ** 2, 2), "Mio")
```

::: demonstration
**Données.** Une image $L \times l$, $p$ bits par pixel.

**On cherche.** Sa taille.

**Raisonnement.** Démonstration directe : $n_{px} = L l$ ; $T = n_{px} \times p / 8$ octets (arrondi au supérieur si besoin).

**Conclusion.** $T = L\,l\,p/8$ (o). Analyse d'unités : px × bit / 8 = o ✓.
:::

## Exercice 3 (×3) — Niveaux de gris

Taille de $1920 \times 1080$ en 256 niveaux de gris (8 bits/px), puis en 16 niveaux (4 bits/px).

**Solution.** 256 niveaux : $2073600 \times 8 / 8 = 2073600\,\text{o} = 2{,}07\,\text{Mo}$. 16 niveaux (4 bits) : $2073600 \times 4 / 8 = 1036800\,\text{o}$ (moitié).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
px = 1920 * 1080
print("256 niveaux (8 bits/px) :", px * 8 // 8, "o =", fr(px / 1e6, 2),
      "Mo ; 16 niveaux (4 bits/px) :", px * 4 // 8, "o")
```

::: demonstration
**Données.** $n_{px}$ pixels, $q$ niveaux de gris.

**On cherche.** La taille.

**Raisonnement.** Démonstration directe : $q$ niveaux demandent $p = \lceil \log_2 q \rceil$ bits ; $T = n_{px}\,p/8$.

**Conclusion.** 256 niveaux → 8 bits/px ; 16 niveaux → 4 bits/px. Analyse d'unités : o ✓.
:::

## Exercice 4 (×3) — Compression JPEG

Une photo de 12 Mpx pèse 36 000 000 o bruts ; le JPEG la réduit à 2,5 Mo. Calculer le taux de compression et la taille finale en bits.

**Solution.** Taux $\tau = 36000000 / 2500000 = 14{,}4$. Taille finale : $2{,}5 \times 10^6 \times 8 = 20\,000\,000$ bits.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
brute = 36 * 1e6
jpeg = 2.5 * 1e6
print("taux de compression =", fr(brute / jpeg, 1), "; 2,5 Mo =",
      int(2.5 * 10 ** 6 * 8), "bits")
```

::: demonstration
**Données.** Taille brute $T_b$, taille compressée $T_c$.

**On cherche.** $\tau$ et $T_c$ en bits.

**Raisonnement.** Démonstration directe : $\tau = T_b / T_c$ (sans unité) ; $n_{bits} = 8 T_c$.

**Conclusion.** $\tau = 14{,}4$ ; $20\,000\,000$ bits. Analyse d'unités : o × 8 = bit ✓.
:::

## Exercice 5 (×4, pivot SI inter-matières : énergie et durée) — Envoi d'une photo

Envoyer la photo de l'exemple (36 000 000 o) à $20\,\text{Mbit/s}$ avec un émetteur de $5\,\text{W}$. Durée en s ? Énergie en J ? ($1\,\text{J} = 1\,\text{W·s}$.)

**Solution.** $t = 8 \times 36000000 / (2 \times 10^7) = 14{,}4\,\text{s}$ ; $E = P \times t = 5 \times 14{,}4 = 72\,\text{J}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t = 36000000 * 8 / (20 * 10 ** 6)
print("t = 288000000 bits / 20000000 bit/s =", fr(t, 1), "s ; E = 5 W x",
      fr(t, 1), "s =", fr(5 * t, 1), "J")
```

::: demonstration
**Données.** Taille $T$ (o), débit $D$ (bit/s), puissance $P$ (W).

**On cherche.** $t$ et $E$.

**Raisonnement.** Démonstration directe : $n_{bits} = 8T$ ; $t = n_{bits}/D$ ; $E = P\,t$ (W × s = J).

**Conclusion.** $t = 14{,}4\,\text{s}$ ; $E = 72\,\text{J}$. Analyse d'unités : bit/(bit/s) = s ; W × s = J ✓.
:::

## Exercice 6 (×3) — Taille d'une minute de vidéo

Une vidéo filme en 12 Mpx, 25 images/s, RGB24, pendant 60 s, **sans compression**. Taille en o, Go (SI) et Gio ?

**Solution.** $12000000 \times 25 \times 3 \times 60 = 54000000000\,\text{o} = 54\,\text{Go}$ (SI) $= 50{,}29\,\text{Gio}$ (binaire).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t = 12000000 * 25 * 3 * 60
print("1 min de vidéo 12 Mpx x 25 img/s x 3 o =", t, "o =", fr(t / 1e9, 0),
      "Go =", fr(t / 1024 ** 3, 2), "Gio")
```

::: demonstration
**Données.** $n_{px}$ par image, $f$ images/s, $p$ bits/px, durée $t$ (s).

**On cherche.** La taille.

**Raisonnement.** Démonstration directe : taille d'une image $= n_{px}\,p/8$ o ; vidéo $= f\,t$ images ; total $T = n_{px}\,p\,f\,t/8$.

**Conclusion.** $T = 54\,000\,000\,000$ o. Analyse d'unités : px × bit × (1/s) × s / 8 = o ✓.
:::

## Exercice 7 (×5, généralisation) — Formule générale d'une image

Donner littéralement : la taille en octets d'une image $L \times l$ à $p$ bits/px ; le nombre de couleurs sur $p$ bits ; le débit d'une vidéo ($f$ images/s). Application : retrouver 6 220 800 o pour Full HD RGB24 et 1 500 000 o pour 12 Mpx en 1 bit.

**Solution.** $T = L\,l\,p/8$ o ; couleurs $= 2^p$ ; débit vidéo $= L\,l\,p\,f$ bit/s. Applications : `taille_o(1920, 1080, 24)` = 6 220 800 o ; `taille_o(4000, 3000, 1)` = 1 500 000 o ; $2^{24} = 16777216$ couleurs.

```python run
def taille_o(L, l, p):
    return L * l * p // 8
print("taille(1920, 1080, 24) =", taille_o(1920, 1080, 24),
      "o ; couleurs sur 24 bits :", 2 ** 24)
print("taille(4000, 3000, 1) =", taille_o(4000, 3000, 1), "o")
```

::: demonstration
**Données.** $L$, $l$, $p$, $f$.

**On cherche.** $T$, le nombre de couleurs, le débit.

**Raisonnement.** Démonstration directe : $T = n_{px}\,p/8$ avec $n_{px} = L\,l$ ; $p$ bits codent $2^p$ couleurs ; chaque image passe en $1/f$ s, donc débit $= T_{image} \times 8 \times f$ bit/s.

**Conclusion.** $T = L\,l\,p/8$ ; $2^p$ ; $D = L\,l\,p\,f$ (bit/s). Analyse d'unités : o ✓, bit/s ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien d'octets occupe un pixel en RGB ?
2. Quelle est la taille brute d'une image de $1000 \times 1000$ pixels en RGB ?
3. Combien de fois une image en noir et blanc pur est-elle plus légère qu'en RGB ?
4. Une image de 12 Mo devient un fichier de 3 Mo. Quel est le taux de compression ?
5. Que code `#0000FF` ?

**Solution**

1. 3 octets : rouge, vert et bleu. À revoir : [La couleur RGB : 3 octets par pixel](#la-couleur-rgb-3-octets-par-pixel).
2. 3 000 000 octets, soit 3 Mo. À revoir : [Exercice 2 (×2) — Taille d'un écran Full HD en RGB](#exercice-2-2-taille-d-un-ecran-full-hd-en-rgb).
3. 24 fois : 1 bit par pixel au lieu de 24. À revoir : [Exemple travaillé](#exemple-travaille).
4. $12/3 = 4$. À revoir : [Exercice 4 (×3) — Compression JPEG](#exercice-4-3-compression-jpeg).
5. Du bleu pur : $(0, 0, 255)$. À revoir : [Exercice 1 (×1) — Lire une couleur hexa](#exercice-1-1-lire-une-couleur-hexa).

## L'essentiel

- Image matricielle = grille de **pixels** ; définition $L \times l$ (ex. $1920 \times 1080 = 2073600$ px).
- **RGB** : 3 o = 24 bits par pixel → $2^{24} = 16777216$ couleurs ; `#FF8000` = (255, 128, 0).
- Taille brute : $T = L \times l \times p / 8$ octets ; 12 Mpx RGB = 36 000 000 o = 36 Mo = 34,33 Mio.
- N&B 1 bit/px : 24 fois moins qu'en RGB (12 Mpx → 1 500 000 o = 1,5 Mo) ; 256 niveaux de gris = 1 o/px.
- Envoi : $t = 8T/D$ (s) ; énergie : $E = P \times t$ (J). JPEG compresse (taux 14,4).

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Exemple | Unité |
|---|---|---|---|
| Définition | $L \times l$ | $4000 \times 3000 = 12000000$ px | px |
| Taille brute | $L\,l\,p/8$ | RGB24 : 36 000 000 o | o |
| Conversion | $/10^6$ (Mo SI), $/1024^2$ (Mio) | 36 Mo = 34,33 Mio | Mo, Mio |
| Couleurs | $2^p$ | $p=24$ → 16 777 216 | — |
| Taux de compression | $T_b/T_c$ | 36 000 000 / 2 500 000 = 14,4 | — |
| Durée d'envoi | $t = 8T/D$ | 36 000 000 o à 20 Mbit/s → 14,4 s | s |
| Énergie | $E = P\,t$ | 5 W × 14,4 s = 72 J | J |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de sciences numériques et technologie de seconde*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/08/5/spe641_annexe_1063085.pdf) : pixel, définition, codage des couleurs.
- [Pierre Hanna, *Image et son, partie 2*, université de Bordeaux](https://dept-info.labri.fr/~hanna/ImageSon/cours1.pdf) : pixels, couleurs et taille d'une image.
- [Institut de mathématiques de Toulouse, *Images*, cours de licence 3](https://www.math.univ-toulouse.fr/~cbesse/mesassets/teaching/L3Mapi3/Signal/image2017.pdf) : image numérique et niveaux de gris.
- [National Institute of Standards and Technology, *Prefixes for binary multiples*, en anglais](https://physics.nist.gov/cuu/Units/binary.html) : préfixes kibi, mébi et gibi.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens
