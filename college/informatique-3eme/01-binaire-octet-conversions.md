---
id: Timmy-NSI-3EM-BIN-001
titre: Le binaire et l'octet : compter en 0 et 1
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, binaire, bit, octet, conversion, base 2, base 10, kilo méga giga]
ordre: 1
resume: L'ordinateur ne connaît que deux chiffres : 0 et 1. Le binaire (base 2) compte avec des puissances de 2 ; un groupe de 8 bits est un octet. On convertit du décimal (base 10) au binaire et inversement. Les tailles de fichiers se mesurent en octets : 1 ko = 1024 o, 1 Mo = 1024 ko, 1 Go = 1024 Mo.
---

> **Fil rouge 2 (grandeurs & mesures) et 5 (logique & algorithmique)** · **Point de départ du fil numérique** · **Vient de** : [puissances et préfixes du SI](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md) (maths, fil 2) · **Sert à** : [encodage texte, images, sons](02-encodage-texte-images-sons.md) → [signaux et codage de l'information](../technologie-3eme/07-signaux-codage-information.md) → SNT/NSI (2de)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · structuration et traitement des données : le bit, représentation par 0 et 1, octet et ses multiples, nombres entiers naturels

# Ce que la notion représente

## L'ordinateur compte en 0 et 1

Un ordinateur ne manipule que des **signaux électriques** : présent / absent, haut / bas. Il compte donc en **binaire** (base 2) avec seulement deux chiffres : **0** et **1**. Un chiffre binaire s'appelle un **bit** (binary digit). Avec 2 chiffres, on compte : 0, 1, puis on « déborde » comme en décimal après 9.

| Décimal (base 10) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Binaire (base 2) | 0 | 1 | 10 | 11 | 100 | 101 | 110 | 111 | 1000 | 1001 | 1010 |

::: facile
L'ordinateur compte en **binaire** : seulement **0** et **1**.
Un chiffre binaire = un **bit**.
8 bits = un **octet** (o).
:::

## Pourquoi la base 2 ?

En base 10, le chiffre des unités vaut $10^0 = 1$, celui des dizaines $10^1 = 10$, des centaines $10^2 = 100$… En base 2, ce sont des puissances de 2 : le chiffre de droite vaut $2^0 = 1$, le suivant $2^1 = 2$, puis $2^2 = 4$, $2^3 = 8$…

$$1011_2 = 1\times 2^3 + 0\times 2^2 + 1\times 2^1 + 1\times 2^0 = 8 + 0 + 2 + 1 = 11_{10}$$

**Ce que cela représente.** Le binaire est une **somme de puissances de 2** : chaque 1 « allume » sa puissance de 2. C'est exactement comme le décimal, mais avec des puissances de 2 au lieu de 10.

## L'octet et les tailles de fichiers

Un groupe de **8 bits** forme un **octet** (symbole **o** en français). Un octet peut coder $2^8 = 256$ valeurs différentes (de 0 à 255) : assez pour une lettre (voir chapitre 2). Les tailles se comptent en octets avec les préfixes **binaires** :

$$1\,ko = 2^{10}\,o = 1024\,o \qquad 1\,Mo = 1024\,ko \qquad 1\,Go = 1024\,Mo$$

(Attention : le SI réserve le kilo à $10^3$ ; en informatique, « ko » vaut 1024 o. La CEI a créé le **kibioctet (Kio) = 1024 o** pour lever l'ambiguïté ; en 3e, on retient 1 ko = 1024 o.)

::: facile
8 bits = 1 octet (o). L'octet code 256 valeurs (0 à 255).
1 ko = 1024 o ; 1 Mo = 1024 ko ; 1 Go = 1024 Mo.
Une photo de vacances ≈ 3 Mo = environ 3 millions d'octets.
:::

```mermaid
flowchart TB
    B["Bit : 0 ou 1<br/>(2 valeurs)"] --> O["Octet : 8 bits<br/>(2⁸ = 256 valeurs)"]
    O --> K["ko = 2¹⁰ o = 1024 o"]
    K --> M["Mo = 1024 ko"]
    M --> G["Go = 1024 Mo"]
```

> **À retenir** : l'ordinateur compte en binaire (0 et 1) ; 8 bits = 1 octet = 256 valeurs ; les tailles vont de 1024 en 1024 (ko, Mo, Go).

# Les formules

## Conversions binaire ↔ décimal

**Binaire → décimal.** On somme les puissances de 2 des bits à 1 :

$$(b_n \dots b_1 b_0)_2 = \sum_{i=0}^{n} b_i \times 2^i$$

Exemple : $110101_2 = 32 + 16 + 4 + 1 = 53_{10}$.

**Décimal → binaire** (divisions successives par 2). Pour 53 : 53 ÷ 2 = 26 reste **1** ; 26 ÷ 2 = 13 reste **0** ; 13 ÷ 2 = 6 reste **1** ; 6 ÷ 2 = 3 reste **0** ; 3 ÷ 2 = 1 reste **1** ; 1 ÷ 2 = 0 reste **1**. On lit les restes de bas en haut : $53_{10} = 110101_2$ ✓.

**Taille en octets.** $N\,\text{ko} = N \times 1024\,\text{o}$ ; en bits : $N\,\text{o} = N \times 8\,\text{bit}$.

**Ce que cela représente.**

- **Données.** Un fichier de 3 Mo ; la cellule de palettisation envoie un relevé de 500 ko.
- **Méthode.** 3 Mo = 3 × 1024 ko = 3072 ko = 3072 × 1024 o = 3 145 728 o, soit 3 145 728 × 8 = 25 165 824 bits.
- **Résultat.** 3 Mo ≈ 3,15 × 10⁶ o ≈ 25,2 × 10⁶ bits ≈ 25,2 Mbit.
- **Interprétation.** À un débit de 10 Mbit/s (10⁷ bit/s), le transfert de 3 Mo prend $\frac{25{,}2\times 10^6}{10^7} \approx 2{,}5\,s$.

| Symbole | Signification | Valeur |
|---|---|---|
| bit | chiffre binaire (0 ou 1) | 2 valeurs |
| o (octet) | 8 bits | $2^8 = 256$ valeurs |
| ko | 1024 o | $2^{10}$ o |
| Mo | 1024 ko | $2^{20}$ o |
| Go | 1024 Mo | $2^{30}$ o |

## Le regard du Système international

- Le **bit** et l'**octet** sont les unités usuelles de l'information, hors SI stricto sensu (le SI n'a pas d'unité d'information). La CEI distingue : **1 o = 8 bit** ; préfixes binaires Kio, Mio, Gio (1 Kio = 1024 o) ; le SI réserve k, M, G aux puissances de 10 (1 km = 1000 m).
- Règle de conversion avant le calcul : pour un débit en bit/s et une taille en o, convertir la taille en bits (× 8) **avant** de diviser.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Puissances de 2<br/>(maths ch. 3)"] --> B["Binaire :<br/>somme de puissances de 2"]
    B --> O["Octet : 8 bits,<br/>256 valeurs"]
    O --> E["Encodage des lettres<br/>(ch. 2)"]
    O --> T["Codage des signaux<br/>(techno ch. 7)"]
    O --> R["Tailles et débits<br/>(ch. 9 : réseaux)"]
```

Le [chapitre 3 de maths](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md) a donné les puissances de 10 et les préfixes du SI ; ici, ce sont les **puissances de 2** qui servent : chaque bit « allume » une puissance de 2. Le chapitre suivant utilise l'octet pour coder les lettres.

# Exemple travaillé

**Convertir 205 en binaire, puis revenir.**

**Étape 1, divisions successives.** 205 ÷ 2 = 102 reste **1** ; 102 ÷ 2 = 51 reste **0** ; 51 ÷ 2 = 25 reste **1** ; 25 ÷ 2 = 12 reste **1** ; 12 ÷ 2 = 6 reste **0** ; 6 ÷ 2 = 3 reste **0** ; 3 ÷ 2 = 1 reste **1** ; 1 ÷ 2 = 0 reste **1**.

**Étape 2, lire les restes de bas en haut.** $205_{10} = 11001101_2$.

**Étape 3, vérifier en sens inverse.** $11001101_2 = 128 + 64 + 8 + 4 + 1 = 205$ ✓.

```python run
def dec_vers_bin(n):
    if n == 0:
        return "0"
    bits = ""
    while n > 0:
        bits = str(n % 2) + bits
        n //= 2
    return bits

def bin_vers_dec(s):
    return sum(int(b) * 2**i for i, b in enumerate(reversed(s)))

n = 205
b = dec_vers_bin(n)
print(f"{n} en binaire = {b}")
print(f"vérification : {b} en décimal = {bin_vers_dec(b)}")
```

![1. Les divisions successives de 205 par 2, restes lus de bas en haut : 11001101. 2. La vérification : 128 + 64 + 8 + 4 + 1 = 205](img/binaire-exemple-205.svg)

**Sur le graphe.** Le panneau 1 déroule l'algorithme des divisions (c'est un algorithme, fil 5 !) ; le panneau 2 vérifie en sommant les puissances de 2.

**Étape 4, interpréter.** 205 tient sur 8 bits (un octet), puisque $205 \leq 255$. Tout nombre de 0 à 255 s'écrit sur un octet.

# Pièges classiques

> **Piège 1** : confondre base 2 et base 10. $10_2 = 2_{10}$, pas 10 ! Le nombre binaire « 10 » vaut deux **Détection :** l'indice ₂ ou le contexte dit la base.

> **Piège 2** : oublier que les puissances de 2 commencent à 2⁰ = 1 à droite. $1000_2 = 8$, pas 1 **Détection :** le bit de droite vaut toujours 1 (2⁰), celui de gauche la plus grande puissance.

> **Piège 3** : confondre ko et ko du SI. 1 ko = 1024 o (informatique), pas 1000 o. Sur un disque, « 1 Go » affiché par le fabricant vaut souvent 10⁹ o, pas 2³⁰ **Détection :** en 3e, retenir 1 ko = 1024 o ; la différence vient des préfixes binaires (Kio) vs décimaux (ko SI).

> **Piège 4** : oublier le × 8 entre octet et bit. Un fichier de 1 Mo = 8 Mbit, pas 1 Mbit **Détection :** taille en o → bits : × 8 avant de calculer un temps de transfert.

> **Piège 5** : lire les restes des divisions dans le mauvais sens. On lit de **bas en haut** (dernier reste en haut = bit de poids fort) **Détection :** vérifier en reconvertissant en décimal (étape 3 de l'exemple).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Conversions binaire → décimal (×1)

Convertir en décimal : 1. $101_2$ ; 2. $1100_2$ ; 3. $11111111_2$.

**Solution**

1. $101_2 = 4 + 0 + 1 = 5$.
2. $1100_2 = 8 + 4 + 0 + 0 = 12$.
3. $11111111_2 = 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = 255$.

::: demonstration

**Données.** Un nombre binaire $(b_n \dots b_0)_2$.

**On cherche.** Sa valeur décimale.

**Raisonnement.** Chaque bit $b_i$ vaut $b_i \times 2^i$ :

$$(b_n \dots b_0)_2 = \sum_{i=0}^{n} b_i \,2^i$$

**Conclusion.** On somme les puissances de 2 correspondant aux bits à 1 ✓.

:::

```python run
def b2d(s):
    return sum(int(b) * 2**i for i, b in enumerate(reversed(s)))
for s in ("101", "1100", "11111111"):
    print(f"{s}₂ = {b2d(s)}")
```

## Exercice 2 — Conversions décimal → binaire (×2)

Convertir en binaire : 1. 13 ; 2. 64 ; 3. 200. Vérifier chaque résultat en revenant au décimal.

**Solution**

1. 13 = 8 + 4 + 1 → $1101_2$ (vérif : 8 + 4 + 1 = 13 ✓).
2. 64 = $2^6$ → $1000000_2$ (7 bits, vérif : 64 ✓).
3. 200 = 128 + 64 + 8 → $11001000_2$ (vérif : 128 + 64 + 8 = 200 ✓).

::: demonstration

**Données.** Un entier décimal $n$.

**On cherche.** Son écriture binaire.

**Raisonnement.** Divisions successives par 2 : les restes, lus de bas en haut, donnent les bits :

$$n = 2q + r \quad (r \in \{0,1\})$$

**Conclusion.** L'algorithme des divisions par 2 fournit tous les bits, du bit de poids faible (premier reste) au bit de poids fort (dernier reste) ✓.

:::

```python run
def d2b(n):
    if n == 0:
        return "0"
    s = ""
    while n > 0:
        s = str(n % 2) + s
        n //= 2
    return s
def b2d(s):
    return sum(int(b) * 2**i for i, b in enumerate(reversed(s)))
for n in (13, 64, 200):
    b = d2b(n)
    print(f"{n} = {b}₂ ; vérif : {b2d(b)}")
```

## Exercice 3 — Taille d'un fichier (×3)

Une photo prise avec le téléphone de l'atelier fait 3 Mo. 1. Combien d'octets ? 2. Combien de bits ? 3. À un débit de 8 Mbit/s, combien de temps pour l'envoyer ?

**Solution.**

1. $3\,Mo = 3 \times 1024 \times 1024 = 3\,145\,728\,o$.
2. $3\,145\,728 \times 8 = 25\,165\,824\,bit \approx 2{,}52\times 10^7\,bit$.
3. $t = \dfrac{2{,}52\times 10^7}{8\times 10^6} \approx 3{,}1\,s$.

::: demonstration

**Données.** Taille $T$ en Mo, débit $D$ en Mbit/s.

**On cherche.** Le temps $t$.

**Raisonnement.** Convertir d'abord la taille en bits : $T\,\text{bit} = T \times 2^{20} \times 8$. Puis $t = \dfrac{T\,\text{bit}}{D\,\text{bit/s}}$ :

$$t = \frac{T \times 8 \times 2^{20}}{D}$$

**Conclusion.** Toujours convertir o → bit (× 8) avant de diviser par un débit en bit/s ✓.

:::

```python run
T_Mo, D_Mbit = 3, 8
T_bit = T_Mo * 2**20 * 8
t = T_bit / (D_Mbit * 1e6)
print(f"{T_Mo} Mo = {T_Mo*2**20} o = {T_bit:.0f} bit")
print(f"t = {T_bit:.0f} / {D_Mbit*1e6:.0f} = {t:.2f} s")
```

![1. La photo de 3 Mo = 3 145 728 o = 25 165 824 bits. 2. Le transfert à 8 Mbit/s dure ≈ 3,1 s](img/binaire-ex3-photo.svg)

**Sur le graphe.** Le panneau 1 convertit Mo → o → bit (× 1024, × 8) ; le panneau 2 divise par le débit pour obtenir le temps.

## Exercice 4 — Capacité d'un octet, d'un capteur (×4, exercice pivot : chaîne d'information)

Le vacuostat de la cellule de palettisation ([chaîne d'information](../technologie-3eme/03-chaine-information.md)) renvoie son état (ventouse OK ou non) à l'automate.

1. Sur combien de bits peut-on coder cet état ? Combien d'états différents un octet peut-il coder ?
2. L'automate M221 lit 12 capteurs TOR (tout-ou-rien). Sur combien d'octets au minimum les 12 états tiennent-ils ?
3. La cellule envoie un fichier de relevés de 500 ko. Combien de temps à 100 kbit/s (ligne série industrielle) ?

**Solution.**

1. 1 bit suffit (0 = non OK, 1 = OK). Un octet code $2^8 = 256$ états.
2. 12 bits tiennent sur 2 octets (16 bits), car 1 octet = 8 bits < 12.
3. $500\,ko = 500 \times 1024 = 512\,000\,o = 4\,096\,000\,bit$. $t = \dfrac{4\,096\,000}{100\,000} = 40{,}96\,s \approx 41\,s$.

::: demonstration

**Données.** $n$ états à coder ; taille $T$ en ko ; débit $D$ en bit/s.

**On cherche.** Le nombre de bits/octets nécessaires et le temps de transfert.

**Raisonnement.** Avec $k$ bits, on code $2^k$ états ; il faut $2^k \geq n$, donc $k = \lceil \log_2 n \rceil$ bits, soit $\lceil k/8 \rceil$ octets. Le temps vaut $t = \dfrac{T \times 1024 \times 8}{D}$.

**Conclusion.** Nombre d'octets $= \left\lceil \dfrac{\lceil \log_2 n \rceil}{8} \right\rceil$ ; $t = \dfrac{8 \times 1024 \times T}{D}$ ✓.

:::

```python run
import math
n = 12
k = math.ceil(math.log2(n))
print(f"{n} états -> k = {k} bits -> {math.ceil(k/8)} octet(s) (2^8 = {2**8})")
T_ko, D = 500, 100_000
T_bit = T_ko * 1024 * 8
print(f"{T_ko} ko = {T_bit:.0f} bit ; t = {T_bit/D:.2f} s à {D} bit/s")
```

![1. Un bit code l'état du vacuostat (0/1) ; un octet code 256 états. 2. 12 capteurs TOR tiennent sur 2 octets. 3. 500 ko à 100 kbit/s = 40,96 s](img/binaire-ex4-capteurs.svg)

**Sur le graphe.** Les trois panneaux donnent les trois réponses, avec les puissances de 2 (2⁸ = 256) et la conversion ko → bit → temps.

## Exercice 5 — Nombre maximal codable, généralisation (×5, synthèse)

1. Quel est le plus grand nombre décimal codable sur $n$ bits ? Sur 1 octet ? Sur 2 octets ?
2. Inversement, combien de bits faut-il au minimum pour coder un nombre décimal $N$ ? (indice : $2^k \geq N$)
3. Application : l'automate de la cellule cadence la ligne à 100 cartons/minute. Le compteur de production est un nombre de cartons. Combien de bits faut-il pour compter jusqu'à 1 000 000 de cartons ?

**Solution.**

1. Sur $n$ bits, on code les nombres de 0 à $2^n - 1$ : le plus grand vaut $2^n - 1$. Sur 1 octet : $2^8 - 1 = 255$. Sur 2 octets : $2^{16} - 1 = 65\,535$.
2. Il faut $k$ bits avec $2^k \geq N$, donc $k = \lceil \log_2 N \rceil$ (arrondi supérieur).
3. $\log_2(10^6) = 6 \log_2 10 \approx 6 \times 3{,}32 = 19{,}9$, donc $k = 20$ bits (car $2^{19} = 524\,288 < 10^6 \leq 2^{20} = 1\,048\,576$).

::: demonstration

**Théorème.** Avec $n$ bits, on code exactement $2^n$ valeurs, de $0$ à $2^n - 1$. Pour coder un entier $N \geq 1$, il faut $k = \lceil \log_2(N+1) \rceil$ bits.

**Démonstration.** Chaque bit double le nombre de combinaisons : $n$ bits donnent $2^n$ combinaisons. Le plus grand entier codé est $2^n - 1$ (tous les bits à 1). Pour que $N$ soit codable, il faut $2^k - 1 \geq N$, soit $2^k \geq N + 1$, d'où $k = \lceil \log_2(N+1) \rceil$ ✓.

**Interprétation.** Le nombre de bits croît comme le **logarithme** du nombre : compter 1000 fois plus grand ne demande que ~10 bits de plus. **Analyse d'unités** : les bits sont sans dimension ✓.

:::

```python run
import math
for n in (8, 16):
    print(f"{n} bits : max = 2^{n} - 1 = {2**n - 1}")
N = 1_000_000
k = math.ceil(math.log2(N + 1))
print(f"pour N = {N} : k = ⌈log2({N+1})⌉ = {k} bits (2^19 = {2**19}, 2^20 = {2**20})")
```

# Ce qu'il faut retenir

- L'ordinateur compte en **binaire** : bits 0 et 1.
- Conversion :
  - binaire → décimal : $\boldsymbol{\sum b_i \times 2^i}$ (somme des puissances de 2 des bits à 1)
  - décimal → binaire : **divisions successives par 2**, restes lus de bas en haut
- **1 octet = 8 bits** code $2^8 = \boldsymbol{256}$ valeurs (0 à 255).
- Tailles : $\boldsymbol{1\,ko = 1024\,o}$, $\boldsymbol{1\,Mo = 1024\,ko}$, $\boldsymbol{1\,Go = 1024\,Mo}$ ; 1 o = 8 bit.
- Sur $n$ bits, le plus grand entier codable est $\boldsymbol{2^n - 1}$.
- Image mentale : chaque bit allume une lampe de puissance 2.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Binaire → décimal | somme des $2^i$ des bits à 1 | Exercice 1 |
| Décimal → binaire | divisions par 2, restes de bas en haut | Exercice 2 |
| Taille en bits | octets × 8 | Exercice 3 |
| Temps de transfert | taille en bits ÷ débit en bit/s | Exercice 3 |
| Bits nécessaires pour N états | $\lceil \log_2 N \rceil$ | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programmes de mathématiques et de technologie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [éduscol — SNT seconde (représentation de l'information)](https://eduscol.education.gouv.fr/5841/programmes-et-ressources-en-sciences-numeriques-et-technologie-voie-gt)
- [YouTube — le binaire expliqué simplement, conversion décimal/binaire](https://www.youtube.com/results?search_query=binaire+base+2+conversion+d%C3%A9cimal+coll%C3%A8ge)
- [Signaux et codage de l'information (technologie 3e, ch. 7)](../technologie-3eme/07-signaux-codage-information.md)
- [Puissances, préfixes et SI (maths 3e, ch. 3)](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
