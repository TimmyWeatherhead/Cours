---
id: Timmy-INF-2DE-BHEX-001
titre: Représentation des données (1) — binaire, hexadécimal, encodage des caractères, tailles
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, SNT, binaire, hexadécimal, octet, ASCII, UTF-8, tailles, débit]
ordre: 3
resume: Toute donnée est une suite de bits (0/1). On convertit décimal ↔ binaire ↔ hexadécimal (base 16), on code les caractères (ASCII 7 bits, UTF-8 1 à 4 octets), et on mesure les tailles en octets (1 o = 8 bits ; 1 Kio = 1024 o) et les débits en bit/s.
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs & mesures)** · **Vient de** : [signaux et codage de l'information en 3e](../../college/technologie-3eme/07-signaux-codage-information.md) (bit, octet, trame, débit) · **Sert à** : [images : pixels, RGB, tailles](04-images-pixels-rgb-tailles.md) · [adressage IP : 4 octets](05-reseaux-adressage-ip-tcp-debit.md) · [fichiers CSV/JSON encodés en UTF-8](07-donnees-structurees-csv-json-tables.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · parties « Nombres et calculs » et « Algorithmique et programmation » : puissances, écriture d'un nombre, boucles en Python

> **Au-delà du programme** · l'écriture en base 2 et en base 16, puis le codage des caractères, appartiennent au programme de NSI de première. Ils aident ici à comprendre les tailles de fichiers vues en sciences numériques et technologie (SNT).

**À la fin de ce cours, vous saurez :**

- écrire un nombre en binaire et en hexadécimal (exercices 1 et 3) ;
- trouver combien de bits il faut pour coder des états (exercice 2) ;
- calculer la taille d'un texte en UTF-8 (exercice 4) ;
- compter les caractères d'une table de codage (exercice 5) ;
- calculer une durée de téléchargement (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le binaire : deux chiffres, 0 et 1

Un ordinateur ne connaît que deux états : **0 et 1**. Un **bit** (binary digit) vaut 0 ou 1. Avec $k$ bits, on code $2^k$ valeurs : 4 bits codent $2^4 = 16$ valeurs (de 0 à 15). Pour écrire un nombre en binaire, on le décompose en **puissances de 2** : $2025 = 1024 + 512 + 256 + 128 + 64 + 32 + 8 + 1$, donc $2025 = 11111101001_2$ (11 bits).

::: facile
Le binaire s'écrit avec deux chiffres : 0 et 1.
Chaque place vaut 2 fois la place à sa droite.
Les places valent 1, 2, 4, 8, 16 et ainsi de suite.
$101_2$ vaut 4 + 1, donc 5.
:::

## L'hexadécimal : la base 16, compacte

L'hexadécimal (base 16) utilise 16 chiffres : $0$ à $9$ puis $A = 10$, $B = 11$, …, $F = 15$. Un paquet de **4 bits** vaut exactement un chiffre hexa : on regroupe le binaire par 4 en partant de la droite. $2025 = 11111101001_2$ se remplit à 12 bits : $0111\,1110\,1001_2 = 7E9_{16}$ (car $7 \times 256 + 14 \times 16 + 9 = 2025$). L'hexa sert à écrire les octets et les couleurs de façon compacte.

![Table de conversion : 2025 donne 11111101001 en binaire et 7E9 en hexadécimal ; 255 donne FF ; le caractère A (65) donne 41](img/03-table-conversion.svg)

::: facile
Un **bit** vaut 0 ou 1.
$k$ bits codent $2^k$ valeurs.
Base 16 : chiffres 0-9 puis A-F ; 4 bits = 1 chiffre hexa.
**1 octet (o) = 8 bits** = 2 chiffres hexa.
:::

## L'encodage des caractères : ASCII et UTF-8

Chaque caractère a un **code** : en ASCII (7 bits), `A` = 65 = $01000001_2$, `a` = 97, `0` = 48. L'ASCII ne couvre que 128 caractères (pas les accents). Le **Latin-1** (8 bits) ajoute les accents : `é` = 233.

L'**UTF-8** code chaque caractère sur **1 à 4 octets** : `é` (U+00E9) vaut 2 octets, $C3\,A9_{16} = 11000011\,10101001_2$. **Piège** : en mémoire, « élève » occupe 7 octets, pas 5 (é et è comptent 2 o chacun).

![Encodage UTF-8 du caractère é : deux octets C3 A9 = 11000011 10101001 en binaire ; en ASCII, A vaut 65 = 01000001](img/03-utf8-e-accent.svg)

::: facile
Chaque caractère a un numéro.
La lettre A porte le numéro 65.
L'ordinateur garde ce numéro en binaire.
Le codage UTF (format de transformation Unicode) numéro 8 utilise de 1 à 4 octets.
:::

# Les formules

| Grandeur | Formule | Exemple | Unité |
|---|---|---|---|
| États sur $k$ bits | $2^k$ | $2^{10} = 1024$ | sans unité |
| Bits nécessaires pour $N$ états | $k = \lceil \log_2 N \rceil$ | 1000 états → 10 bits | bit |
| Valeur d'un binaire | $N = \sum b_i 2^i$ | $11111101001_2 = 2025$ | sans unité |
| Paquet de 4 bits → hexa | 1 chiffre hexa | $1110_2 = E_{16}$ | — |
| Taille en bits | $n_{bits} = 8 \times n_o$ | 3 o = 24 bits | bit |
| Taille d'un texte UTF-8 | $n_o = \sum n_o(c)$ | « élève » = 7 o = 56 bits | o, bit |
| Débit | $D = n_{bits} / t$ | 32 bits en 0,010 s → 3200 bit/s | bit/s |
| Durée de téléchargement | $t = n_{bits} / D$ | 12 884 901 888 bits à $10^7$ bit/s | s |

## Le regard du Système international

- L'unité de **quantité d'information** est le **bit** ; l'**octet** vaut $1\,\text{o} = 8\,\text{bits}$. Les **préfixes SI** k, M, G sont des puissances de 10 : $1\,\text{kbit/s} = 1000\,\text{bit/s}$, $1\,\text{Mbit/s} = 10^6\,\text{bit/s}$. En mémoire, on utilise les préfixes **binaires** : $1\,\text{Kio} = 1024\,\text{o}$, $1\,\text{Mio} = 1024\,\text{Kio} = 1048576\,\text{o}$, $1\,\text{Gio} = 1024\,\text{Mio}$. (BIPM : la seconde s est l'unité de base du SI, $1\,\text{Hz} = 1\,\text{s}^{-1}$, https://www.bipm.org/fr/measurement-units/si-base-units.)
- Le **débit** se mesure en **bit/s** ; le **temps** en secondes (s). Le ko vaut 1 000 octets. Windows écrit pourtant « Ko » pour 1 024 octets. On convertit avant de calculer : $1\,\text{min} = 60\,\text{s}$, $1\,\text{Gio} = 8 \times 1024^3\,\text{bits}$.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $n_{bits} = 8\,n_o$ | 8 × o | bit ✓ |
| $D = n_{bits}/t$ | bit / s | bit/s ✓ |
| $t = n_{bits}/D$ | bit / (bit/s) | s ✓ |
| $1\,\text{Gio} = 8 \times 1024^3$ | 8 × o | bit ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e technologie : codage binaire,<br/>octet, trame, débit (ch. 7)"] --> B["2de SNT : binaire, hexa,<br/>UTF-8, tailles (ch. 3)"]
    B --> C["Images : pixels, RGB,<br/>tailles (ch. 4)"]
    B --> D["Adresses IP : 4 octets (ch. 5)"]
    B --> E["Fichiers CSV/JSON<br/>en UTF-8 (ch. 7)"]
```

En 3e, le M221 codait l'état de la cellule en [trame de 4 octets](../../college/technologie-3eme/07-signaux-codage-information.md). Ce chapitre approfondit les conversions (binaire, hexa) et l'encodage des caractères (UTF-8). Il donne aussi les ordres de grandeur des tailles, des débits et des durées. Ils servent pour les images (chapitre 4), les adresses IP (chapitre 5) et les fichiers de données (chapitre 7).

# Exemple travaillé

**Convertir 2025, puis télécharger un fichier.** Convertir $2025$ en binaire puis en hexadécimal. Puis calculer le temps de téléchargement d'un fichier de $1{,}5\,\text{Gio}$ sur une ligne à $10\,\text{Mbit/s}$.

**Étape 1, décimal → binaire.** On décompose en puissances de 2 : $2025 = 1024 + 512 + 256 + 128 + 64 + 32 + 8 + 1$, donc

$$2025 = 11111101001_2 \quad (11\,\text{bits})$$

**Étape 2, binaire → hexadécimal.** On groupe par 4 bits en partant de la droite (on complète à gauche par des 0) : $0111\,1110\,1001_2$, soit $7$, $E$ (14), $9$ :

$$2025 = 7E9_{16}$$

**Étape 3, taille du fichier en bits.** $1\,\text{Gio} = 1024^3\,\text{o}$ ; $1{,}5\,\text{Gio} = 1{,}5 \times 1024^3 = 1610612736\,\text{o}$, soit

$$n_{bits} = 1{,}5 \times 1024^3 \times 8 = 12884901888\,\text{bits}$$

**Étape 4, durée de téléchargement.** Le débit $10\,\text{Mbit/s} = 10^7\,\text{bit/s}$ (préfixe SI : M = $10^6$) :

$$t = \frac{12884901888}{10^7} = 1288{,}4901888\,\text{s} \approx 1288{,}49\,\text{s}$$

**Étape 5, convertir en minutes et interpréter.** $1288{,}4901888 = 21 \times 60 + 28{,}4901888$, donc $t \approx 21\,\text{min}\,28{,}49\,\text{s}$. Le graphe ci-dessous trace cette durée en fonction de la taille.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n = 2025
b = format(n, "b")
h = format(n, "X")
print("2025 en binaire :", b, "(", len(b), "bits ) ; en hexa :", h)
bits = 1.5 * 1024 ** 3 * 8
t = bits / 10 ** 7
print("1,5 Gio =", int(bits), "bits ; à 10 Mbit/s : t =", fr(t, 7), "s =",
      int(t // 60), "min", fr(t % 60, 2), "s")
```

![Temps de téléchargement à 10 Mbit/s en fonction de la taille en Gio : le point 1,5 Gio donne 1288,49 s, soit 21 min 28,49 s](img/03-graphe-telechargement.svg)

**Sur le graphe.**

- **Droite.** À débit fixe, la durée est **proportionnelle** à la taille : une droite passant par l'origine.
- **Lecture.** À $1{,}5\,\text{Gio}$ sur l'axe horizontal, on lit $1288{,}49\,\text{s}$ sur l'axe vertical (point tracé en tirets).
- **Interprétation.** Le temps se convertit en minutes avec $1\,\text{min} = 60\,\text{s}$ : $1288{,}49\,\text{s} \approx 21\,\text{min}\,28{,}49\,\text{s}$.

# Pièges classiques

> **Piège classique** : confondre bit et octet. $1\,\text{o} = 8\,\text{bits}$, pas 10 ni 1000. **Détection** : convertir en bits avant tout calcul de débit ($3\,\text{o} = 24\,\text{bits}$).

> **Piège n°2** : croire que $k$ bits codent $k$ valeurs. C'est $2^k$ : 8 bits codent $2^8 = 256$ valeurs, pas 8. **Détection** : c'est une puissance de 2.

> **Piège n°3** : en hexa, « 10 » vaut 16. Les chiffres A-F valent 10 à 15 ; $10_{16} = 16$, $FF_{16} = 255$. **Détection** : toujours préciser la base avec l'indice.

> **Piège n°4** : kio = 1024 o, mais kbit = 1000 bit. Les préfixes SI (k, M, G) sont des puissances de 10 (débits) ; les préfixes binaires (Kio, Mio, Gio en mémoire) des puissances de 1024. **Détection** : débit en bit/s avec $10^6$ ; taille en o avec 1024.

> **Piège n°5** : compter les caractères au lieu des octets en UTF-8. `len("élève")` = 5 caractères, mais 7 octets en UTF-8 (é et è = 2 o chacun). **Détection** : `len(s.encode("utf-8"))` compte les octets (ici 7, pas 5).

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — 173 en binaire et en hexa

Écrire $173$ en binaire sur 8 bits et en hexadécimal ; vérifier par les poids.

**Solution.** $173 = 128 + 32 + 8 + 4 + 1$, donc $173 = 10101101_2$. Par paquets de 4 bits en partant de la droite : $1010_2 = 10 = A$ et $1101_2 = 13 = D$, donc $173 = AD_{16}$. Vérification : $AD_{16} = 160 + 13 = 173$ ✓.

```python run
n = 173
print("173 en binaire sur 8 bits :", format(n, "08b"), "; en hexa :",
      format(n, "X"))
print("vérif : 10101101 =", int("10101101", 2))
```

::: demonstration
**Données.** Un entier $N < 2^k$.

**On cherche.** Son écriture sur $k$ bits.

**Raisonnement.** Démonstration directe : décomposition en puissances de 2 : $N = \sum b_i 2^i$, $b_i \in \{0,1\}$, unique.

**Conclusion.** $N = (b_{k-1} \dots b_0)_2$. Analyse d'unités : sans unité.
:::

## Exercice 2 (×2) — Combien de bits pour 1000 états ?

Un capteur a 1000 positions possibles. Sur combien de bits les code-t-on au minimum ?

**Solution.** Il faut $2^k \geq 1000$ : $2^9 = 512 < 1000 \leq 1024 = 2^{10}$, donc $k = 10$ bits.

```python run
k = 0
while 2 ** k < 1000:
    k += 1
print("1000 états -> k =", k, "bits car 2^9 =", 2 ** 9, "< 1000 <= 2^10 =",
      2 ** 10)
```

::: demonstration
**Données.** $N$ états distincts.

**On cherche.** Le plus petit $k$ tel que $2^k \geq N$.

**Raisonnement.** Démonstration directe : $k$ bits donnent $2^k$ combinaisons ; il faut et il suffit que $2^k \geq N$, d'où $k = \lceil \log_2 N \rceil$.

**Conclusion.** $2^{k-1} < N \leq 2^k$. Analyse d'unités : sans unité.
:::

## Exercice 3 (×2) — Lire de l'hexadécimal

Convertir en décimal : $3F2_{16}$ et $FF_{16}$. Que vaut $10_{16}$ ?

**Solution.** $3F2_{16} = 3 \times 256 + 15 \times 16 + 2 = 1010$ ; $FF_{16} = 15 \times 16 + 15 = 255$ ; et $10_{16} = 1 \times 16 + 0 = 16$ (piège 3 !).

```python run
print("3F2 base 16 =", int("3F2", 16), "; FF base 16 =", int("FF", 16))
print("10 base 16 =", int("10", 16), "(pas 10 !)")
```

::: demonstration
**Données.** Un nombre écrit en base 16 : chiffres $c_i \in \{0..9, A..F\}$.

**On cherche.** Sa valeur décimale.

**Raisonnement.** Démonstration directe : en base $b$, $N = \sum c_i b^i$ ; ici $b = 16$ et $A..F$ valent $10..15$.

**Conclusion.** $N = \sum c_i 16^i$. Analyse d'unités : sans unité.
:::

## Exercice 4 (×3) — Taille d'un texte en UTF-8

Quelle taille en octets et en bits pour le texte `"SNT"` ? Et pour `"élève"` en Latin-1 puis en UTF-8 ?

**Solution.** `"SNT"` : 3 caractères ASCII → 3 o = 24 bits en UTF-8. `"élève"` : 5 caractères ; en Latin-1, 5 o ; en UTF-8, é et è comptent 2 o chacun → 7 o = 56 bits.

```python run
snt = "SNT"
eleve = "élève"
print("SNT en UTF-8 :", len(snt.encode("utf-8")), "o =",
      len(snt.encode("utf-8")) * 8, "bits")
print("élève en Latin-1 :", len(eleve.encode("latin-1")), "o ; en UTF-8 :",
      len(eleve.encode("utf-8")), "o =", len(eleve.encode("utf-8")) * 8,
      "bits")
```

::: demonstration
**Données.** Un texte de $n$ caractères.

**On cherche.** Sa taille en octets.

**Raisonnement.** Démonstration directe : UTF-8 : 1 o par caractère de code $< 128$, 2 o de 128 à 2047, 3 o de 2048 à 65535, 4 o au-delà. Latin-1 : 1 o par caractère (codes 0 à 255).

**Conclusion.** $n_o = \sum_c n_o(c)$. Analyse d'unités : o = 8 bits ✓.
:::

## Exercice 5 (×3) — Tables de caractères

Combien de caractères distincts code l'ASCII (7 bits) ? Le Latin-1 (8 bits) ? Combien d'octets occupe un caractère ?

**Solution.** ASCII : $2^7 = 128$ caractères. Latin-1 : $2^8 = 256$ caractères, le double. En mémoire, chaque caractère occupe un octet dans les deux cas : l'ASCII n'utilise que 7 des 8 bits.

```python run
print("ASCII, 7 bits :", 2 ** 7, "caractères")
print("Latin-1, 8 bits :", 2 ** 8, "caractères")
print("taille de A :", len("A".encode("ascii")), "octet")
```

::: demonstration
**Données.** Un code sur $k$ bits.

**On cherche.** Le nombre de caractères possibles.

**Raisonnement.** Démonstration directe : chaque bit vaut 0 ou 1, donc 2 choix par bit ; avec $k$ bits, on obtient $2 \times 2 \times \dots \times 2 = 2^k$ codes différents.

**Conclusion.** ASCII : $2^7 = 128$ caractères ; Latin-1 : $2^8 = 256$ caractères. Un nombre de codes est sans unité ✓.
:::

## Exercice 6 (×4, pivot SI inter-matières : durée) — Temps de téléchargement

Un fichier de $700\,\text{Mio}$ est téléchargé à $8\,\text{Mbit/s}$. Calculer le temps en secondes, puis en minutes. ($1\,\text{Mio} = 1024^2\,\text{o}$ ; $1\,\text{Mbit/s} = 10^6\,\text{bit/s}$ ; $1\,\text{min} = 60\,\text{s}$.)

**Solution.** $700\,\text{Mio} = 700 \times 1024^2 = 734003200\,\text{o} = 5872025600\,\text{bits}$. À $8 \times 10^6\,\text{bit/s}$ : $t = 5872025600 / 8000000 = 734{,}0032\,\text{s} = 12\,\text{min}\,14{,}0032\,\text{s} \approx 12\,\text{min}\,14\,\text{s}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
bits = 700 * 1024 * 1024 * 8
t = bits / (8 * 10 ** 6)
print("700 Mio =", bits, "bits ; à 8 Mbit/s : t =", fr(t, 4), "s =",
      int(t // 60), "min", fr(t % 60, 4), "s")
```

::: demonstration
**Données.** Une taille $T$ en octets, un débit $D$ en bit/s.

**On cherche.** La durée $t$.

**Raisonnement.** Démonstration directe : $n_{bits} = 8T$ ; $t = n_{bits}/D$. Conversion : $t_{min} = t_s / 60$.

**Conclusion.** $t = 8T/D$ (s) $= 8T/(60D)$ (min). Analyse d'unités : (o × 8) / (bit/s) = bit / (bit/s) = s ✓.
:::

## Exercice 7 (×5, généralisation) — Formules générales des bases

Donner littéralement : la valeur d'un nombre écrit en base $b$ ; le nombre d'états sur $n$ bits ; le nombre d'octets pour $n$ bits. La taille en octets d'un texte UTF-8 ; le temps de téléchargement d'une taille $T$ (o) à débit $D$ (bit/s). Application : retrouver $2025$.

**Solution.** $N = \sum c_i b^i$ ; états $= 2^n$ ; octets $= \lceil n/8 \rceil$ ; texte : $\sum n_o(c)$ ; $t = 8T/D$. Application : `int("7E9", 16)` = $2025$ et `int("11111101001", 2)` = $2025$ ; 11 bits → $\lceil 11/8 \rceil = 2$ o.

```python run
import math
print("7E9 base 16 =", int("7E9", 16), "; 11111101001 base 2 =",
      int("11111101001", 2))
print("11 bits -> ceil(11/8) =", math.ceil(11 / 8), "o ; 2^n états sur n bits")
```

::: demonstration
**Données.** Base $b$, chiffres $c_i$, nombre de bits $n$, taille $T$, débit $D$.

**On cherche.** Les cinq formules.

**Raisonnement.** Démonstration directe : par définition de l'écriture en base $b$ ; $2^n$ combinaisons ; 1 o = 8 bits donc arrondi au supérieur ; UTF-8 : 1 à 4 o par caractère ; $t = n_{bits}/D$ avec $n_{bits} = 8T$.

**Conclusion.** Formules ci-dessus. Analyse d'unités : s = bit / (bit/s) ✓, o = bit/8 ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de valeurs peut-on coder avec 6 bits ?
2. Que vaut $1A_{16}$ en décimal ?
3. Combien d'octets prend « été » en UTF-8 ?
4. Un fichier de 10 Mo part à 8 Mbit/s. Combien de temps faut-il ?
5. Combien d'octets y a-t-il dans 1 ko, et dans 1 Kio ?

**Solution**

1. $2^6 = 64$. À revoir : [Le binaire : deux chiffres, 0 et 1](#le-binaire-deux-chiffres-0-et-1).
2. $1 \times 16 + 10 = 26$. À revoir : [Exercice 3 (×2) — Lire de l'hexadécimal](#exercice-3-2-lire-de-l-hexadecimal).
3. 5 octets : 2 pour chaque é et 1 pour t. À revoir : [Exercice 4 (×3) — Taille d'un texte en UTF-8](#exercice-4-3-taille-d-un-texte-en-utf-8).
4. $10 \times 8 / 8 = 10$ s, avec $1\,\text{Mo} = 10^6$ octets. À revoir : [Exercice 6 (×4, pivot SI inter-matières : durée) — Temps de téléchargement](#exercice-6-4-pivot-si-inter-matieres-duree-temps-de-telechargement).
5. 1 000 dans 1 ko, 1 024 dans 1 Kio. À revoir : [Le regard du Système international](#le-regard-du-systeme-international).

## L'essentiel

- $k$ bits codent $2^k$ valeurs ; $2025 = 11111101001_2 = 7E9_{16}$ ; **1 o = 8 bits** = 2 chiffres hexa.
- Base 16 : 0-9 puis A-F ; un paquet de 4 bits = 1 chiffre hexa ; $10_{16} = 16$.
- ASCII : 7 bits, 128 caractères (`A` = 65) ; UTF-8 : 1 à 4 o par caractère (`é` = 2 o, C3 A9).
- Tailles : $1\,\text{Kio} = 1024\,\text{o}$, $1\,\text{Mio} = 1024^2\,\text{o}$, $1\,\text{Gio} = 1024^3\,\text{o}$ (préfixes binaires) ; débits : $1\,\text{Mbit/s} = 10^6\,\text{bit/s}$ (préfixes SI).
- Durée de téléchargement : $t = 8T/D$ (s), avec $T$ en o et $D$ en bit/s.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Exemple | Unité |
|---|---|---|---|
| Bits pour $N$ états | $k = \lceil \log_2 N \rceil$ | 1000 → 10 bits | bit |
| Décimal → binaire | puissances de 2 | $2025 = 11111101001_2$ | — |
| Binaire → hexa | paquets de 4 bits | $0111\,1110\,1001 = 7E9_{16}$ | — |
| Taille en bits | $8 \times n_o$ | 3 o = 24 bits | bit |
| Taille d'un texte UTF-8 | `len(s.encode("utf-8"))` | « élève » = 7 o = 56 bits | o, bit |
| Temps de téléchargement | $t = 8T/D$ | 700 Mio à 8 Mbit/s → 734,0032 s | s |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/26/8/spe633_annexe_1063268.pdf) : écriture dans une base, codage des caractères.
- [Ministère de l'Éducation nationale, *Programme de sciences numériques et technologie de seconde*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/08/5/spe641_annexe_1063085.pdf) : taille des fichiers et débits.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 3629, *UTF-8*, en anglais](https://www.rfc-editor.org/rfc/rfc3629) : définition du codage UTF-8.
- [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf) : écriture d'un nombre en base 2.
- [National Institute of Standards and Technology, *Prefixes for binary multiples*, en anglais](https://physics.nist.gov/cuu/Units/binary.html) : préfixes kibi, mébi et gibi.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens
