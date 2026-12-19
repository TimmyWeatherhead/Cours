---
id: Timmy-TEC-3EM-SCOD-001
titre: Signaux et codage de l'information — binaire, octet, débit
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, signal, codage binaire, bit, octet, débit, CAN, quantification]
ordre: 7
resume: Un signal se code en binaire : k bits codent 2^k états (12 cartons → 4 bits, 1100). Une trame regroupe des octets (1 o = 8 bits) ; le débit se mesure en bit/s. Un capteur analogique 0–10 V est numérisé par un CAN : quantum = 10 V / 2^10. Fil rouge : la trame d'état envoyée par le M221.
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs SI)** · **Vient de** : [la chaîne d'information](03-chaine-information.md) · **Sert à** : [objets communicants et IoT](08-objets-communicants-iot.md) · [programmation et robotique](09-programmation-robotique.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · associer des grandeurs analogiques à des données exploitables ; bit, octet, débit

> **Au-delà du programme** · Le calcul du quantum d'un convertisseur prépare le lycée. En 3ème, on associe une grandeur analogique à une donnée.

# Ce que la notion représente

## Du signal au nombre : le codage binaire

Un ordinateur ne connaît que deux chiffres : **0 et 1**. Un **bit** (binary digit) vaut 0 ou 1. Avec $k$ bits, on code $2^k$ valeurs différentes (puissances de 2 : [chapitre maths 3](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md)). Pour compter les $12$ cartons d'une couche, il faut $k$ tel que $2^k \geq 12$ : $2^4 = 16$, donc **4 bits**, et $12 = 1100_2$ (car $12 = 8 + 4$).

![Codage de 12 en binaire sur 4 bits : 1, 1, 0, 0 de poids 8, 4, 2, 1 → 12 = 1100 ; 4 bits codent 16 états](img/07-codage-binaire.svg)

::: facile
Un **bit** vaut 0 ou 1.
$k$ bits codent $2^k$ valeurs.
Un **octet (o)** = 8 bits = 256 valeurs.
12 s'écrit 1100₂ sur 4 bits.
:::

## La trame : un paquet d'octets

Pour envoyer l'état de la cellule, le M221 construit une **trame** : adresse (1 o) + données + contrôle (1 o). Les données = 7 capteurs TOR (7 bits) + compteur de couche (4 bits) = 11 bits, arrondis à 2 octets. Le débit $D = n_{bits}/t$ est une proportionnalité : [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md). Total : $1 + 2 + 1 = 4\,o = 32\,bits$. Envoyée en $10\,ms$, le **débit** vaut :

$$D = \frac{n_{bits}}{t}$$

::: facile
Une trame = adresse + données + contrôle.
Les données se comptent en bits, arrondies en octets.
Le débit D = n_bits / t, en bit/s.
:::

## Le signal analogique et le CAN

Un capteur analogique (ex. dépression 0–10 V) délivre une tension continue. Le **CAN** (convertisseur analogique-numérique) la découpe en niveaux : avec $n$ bits sur $U_{max}$, le **quantum** vaut $q = U_{max}/2^n$.

![CAN 10 bits sur 0–10 V : droite code = 1024 x U/10 ; quantum 9,77 mV ; la mesure 5,5 V donne le code 563](img/07-quantum-can.svg)

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Nombre d'états sur $k$ bits | — | $2^k$ | sans unité |
| Taille d'un codage | — | $k = \lceil \log_2 N \rceil$ bits ; octets $= \lceil k/8 \rceil$ | bit, o |
| Taille d'une trame | $n_{bits}$ | $n_{bits} = 8 \times n_o$ | bit |
| Débit | $D$ | $D = \dfrac{n_{bits}}{t}$ | bit/s (1 kbit/s = 1000 bit/s) |
| Quantum du CAN | $q$ | $q = \dfrac{U_{max}}{2^n}$ | V |
| Code d'une tension | — | $code = \dfrac{U}{U_{max}} \times 2^n$ (arrondi à l'entier) | sans unité |

::: facile
Un capteur analogique délivre une tension continue (0–10 V).
Le CAN (convertisseur analogique-numérique) la découpe en 2^n niveaux (quantum q = U_max/2^n).
n bits donnent 2^n codes.
:::

## Le regard du Système international

- Le **bit** est l'unité de quantité d'information ; l'**octet** (o) vaut 8 bits, et $1\,ko = 1024\,o$ (10³ décimal contre 2¹⁰ binaire : [chapitre maths 3](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md)). Le **débit** s'exprime en bit/s ; $1\,kbit/s = 10^3\,bit/s$. Le hertz ($1\,Hz = 1\,s^{-1}$) mesure la fréquence d'un signal périodique (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Conversions : $10\,ms = 0{,}010\,s$ ; $9{,}765625\,mV = 0{,}009765625\,V = 9{,}77\,mV$ (valeur approchée).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $D = n_{bits}/t$ | bit / s | bit/s ✓ |
| $q = U_{max}/2^n$ | V / (sans unité) | V ✓ |
| $code = U/U_{max} \times 2^n$ | (V/V) × 1 | sans unité ✓ |
| $n_{bits} = 8 n_o$ | 8 × o | bit ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Chaîne d'information<br/>capteurs, M221 (ch. 3)"] --> B["Codage binaire<br/>bit, octet, trame (ch. 7)"]
    B --> C["Réseau : les trames circulent<br/>sur Ethernet (ch. 8)"]
    B --> D["Programme : traiter les<br/>valeurs numériques (ch. 9)"]
```

Le chapitre 3 posait les capteurs et leurs signaux TOR ; ce chapitre explique comment ces signaux deviennent des nombres (bits, octets) et à quelle vitesse ils circulent (débit). Le chapitre 8 enverra ces trames sur le réseau.

# Exemple travaillé

**Quelle trame le M221 envoie-t-il pour signaler l'état de la cellule, et à quel débit ?** L'état = 7 capteurs TOR (1 bit chacun) + compteur de couche ($12$ cartons → 4 bits) = 11 bits. La trame = adresse (1 o) + données (11 bits arrondis à 2 o) + contrôle (1 o). Elle est envoyée en $10\,ms$. Calculer la taille en bits et le débit.

**Étape 1, taille des données.** 7 + 4 = 11 bits ; un octet fait 8 bits, il faut $\lceil 11/8 \rceil = 2$ octets.

**Étape 2, taille de la trame.** $1 + 2 + 1 = 4\,o$, soit $4 \times 8 = 32\,bits$.

**Étape 3, débit.** On convertit d'abord : $10\,ms = 0{,}010\,s$.

$$D = \frac{32}{0{,}010} = 3200\,bit/s = 3{,}2\,kbit/s$$

**Étape 4, contrôle par l'autre chemin.** 4 o = 32 bits ; $32 / 10\,ms = 3{,}2\,bits/ms = 3200\,bit/s$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
bits = 7 + 4
o = (bits + 7) // 8
bits_trame = (1 + o + 1) * 8
D = bits_trame / 0.010
print("11 bits ->", o, "octets ; trame =", 1 + o + 1, "o =", bits_trame, "bits")
print("debit D = 32 bits / 10 ms =", fr(D, 0), "bit/s =", fr(D / 1000, 1), "kbit/s")
```

![Trame de l'état : adresse 1 o + données 2 o (7 capteurs + compteur 4 bits = 11 bits) + contrôle 1 o = 4 o = 32 bits en 10 ms, débit 3,2 kbit/s](img/07-trame-etat.svg)

**Sur le graphe.**

- **Blocs.** La trame fait 4 octets, dont 2 pour les seules données de l'état (11 bits utilisés sur 16).
- **Débit.** $32\,bits$ en $10\,ms$ donnent $3{,}2\,kbit/s$ : la liaison est largement suffisante pour une trame toutes les $20\,ms$ (fréquence de scrutation du chapitre 3).
- **Interprétation.** Le débit mesure la vitesse de transmission de l'information, en bit/s.

**Étape 5, interpréter.** À $3{,}2\,kbit/s$, envoyer la trame toutes les $20\,ms$ ne consomme que $\frac{32 \times 50}{3200} = 50\,\%$ du débit (1600 bit/s sur 3200 bit/s) : la liaison est dimensionnée avec de la marge.

# Pièges classiques

> **Piège 1 — Confondre bit et octet.** 1 o = 8 bits, pas 10 (décimal) ni 1000. **Détection** : convertir avant tout calcul ($4\,o = 32\,bits$).

> **Piège 2 — Oublier que 2^k croît vite.** « 8 bits = 8 valeurs » est faux : $2^8 = 256$. **Détection** : c'est une puissance de 2, pas un produit.

> **Piège 3 — Débit en bits/ms lu comme bit/s.** $32\,bits / 10\,ms = 3{,}2\,bit/ms = 3200\,bit/s$. **Détection** : convertir ms → s avant de diviser.

> **Piège 4 — Arrondir le nombre d'octets en dessous.** 11 bits tiennent dans 2 octets (16 bits), pas dans 1 (8 bits). **Détection** : on arrondit **au-dessus** ($\lceil 11/8 \rceil = 2$).

> **Piège 5 — Confondre quantum et valeur mesurée.** Le quantum $q = 9{,}77\,mV$ est le « pas » du CAN ; la valeur mesurée (ex. $5{,}5\,V$) se code en $code = 563$, pas en 9,77. **Détection** : code = valeur / quantum.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Écrire 12 en binaire

Écrire $12$ en binaire sur 4 bits et vérifier par les poids ($8 + 4 + 2 + 1$).

**Solution.** $12 = 8 + 4 + 0 + 0$, donc $12 = 1100_2$ sur 4 bits. Vérification : $1 \times 8 + 1 \times 4 + 0 \times 2 + 0 \times 1 = 12$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("12 en binaire sur 4 bits :", format(12, "04b"), "= 8 + 4")
```

::: demonstration
**Données.** Un entier $N < 2^k$.
**On cherche.** Son écriture sur $k$ bits.
**Raisonnement.** Décomposition en puissances de 2 : $N = \sum b_i 2^i$ avec $b_i \in \{0,1\}$.
**Conclusion.** $N = (b_{k-1} \dots b_0)_2$. Analyse d'unités : sans unité (codage).
:::

## Exercice 2 (×2) — Combien de bits pour 100 états ?

Un capteur de position a $100$ positions possibles. Sur combien de bits faut-il le coder au minimum ?

**Solution.** Il faut $2^k \geq 100$ : $2^6 = 64 < 100 \leq 128 = 2^7$, donc $k = 7$ bits.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
k = 0
while 2 ** k < 100:
    k += 1
print("100 états -> k =", k, "bits (2^7 = 128 >= 100)")
```

::: demonstration
**Données.** $N$ états.
**On cherche.** $k$.
**Raisonnement.** $k$ bits codent $2^k$ états ; il faut $2^k \geq N$, donc $k = \lceil \log_2 N \rceil$.
**Conclusion.** $2^{k-1} < N \leq 2^k$. Analyse d'unités : sans unité.
:::

## Exercice 3 (×2) — Débit d'un message

Un message de $24$ octets est transmis en $10\,ms$. Calculer le débit en bit/s puis en kbit/s.

**Solution.** $24\,o = 192\,bits$ ; $10\,ms = 0{,}010\,s$ ; $D = 192 / 0{,}010 = 19\,200\,bit/s = 19{,}2\,kbit/s$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
D = 24 * 8 / 0.010
print("24 o = 192 bits en 10 ms -> D =", fr(D, 0), "bit/s =", fr(D / 1000, 1), "kbit/s")
```

::: demonstration
**Données.** $n_o$ octets, durée $t$ (s).
**On cherche.** $D$.
**Raisonnement.** $n_{bits} = 8 n_o$ ; $D = n_{bits}/t$.
**Conclusion.** $D = 8 n_o / t$ (bit/s). Analyse d'unités : o × 8 = bit ; bit/s ✓.
:::

## Exercice 4 (×3) — Quantum et code d'un CAN 10 bits

Un CAN 10 bits mesure des tensions de $0$ à $10\,V$. Calculer le quantum en mV, puis le code de la tension mesurée $5{,}5\,V$.

**Solution.** $q = 10 / 2^{10} = 10/1024 = 0{,}009765625\,V = 9{,}77\,mV$ (valeur approchée). $code = 5{,}5/10 \times 1024 = 563{,}2$, arrondi à l'entier : **563**.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
q = 10.0 / 2 ** 10
code = 5.5 / 10.0 * 2 ** 10
print("quantum = 10 V / 1024 =", fr(q * 1000, 2), "mV ; 5,5 V -> code =", fr(code, 1), "-> entier", int(round(code)))
```

::: demonstration
**Données.** $U_{max}$, $n$ bits, $U$ mesurée.
**On cherche.** $q$ et $code$.
**Raisonnement.** $q = U_{max}/2^n$ ; $code = \lfloor U/q \rfloor = \lfloor U \times 2^n / U_{max} \rfloor$.
**Conclusion.** $q = U_{max}/2^n$ (V), $code = \lfloor U 2^n / U_{max} \rfloor$. Analyse d'unités : V / 1 = V ; (V/V) × 1 = sans unité ✓.
:::

## Exercice 5 (×3) — Taille d'une trame simplifiée

Une trame contient : 7 capteurs TOR (7 bits) + un compteur de couche sur 4 bits. Combien d'octets faut-il pour les données ? Si la trame complète (adresse + données + contrôle) fait 4 o, combien de bits au total ?

**Solution.** 7 + 4 = 11 bits → $\lceil 11/8 \rceil = 2\,o$. Trame : $4 \times 8 = 32\,bits$. (Les 5 bits restants du 2ᵉ octet sont inutilisés.)

::: demonstration
**Données.** $b$ bits de données.
**On cherche.** Le nombre d'octets.
**Raisonnement.** $n_o = \lceil b/8 \rceil$ ; trame totale $n_{bits} = 8 n_{trame}$.
**Conclusion.** Arrondi au supérieur pour les octets. Analyse d'unités : bit/8 = o.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
b = 7 + 4
print("donnees :", b, "bits ->", (b + 7) // 8, "o ; trame 4 o =", 4 * 8, "bits")
```

## Exercice 6 (×4) — Pivot SI : débits et fréquences en unités SI

Convertir $3{,}2\,kbit/s$ en bit/s puis en o/s. Rappeler la fréquence de scrutation du chapitre 3 ($f = 50\,Hz$) : donner sa période en s et sa fréquence en $s^{-1}$ (Hz). Pourquoi 1 Hz = 1 s⁻¹ ?

**Solution.** $3{,}2\,kbit/s = 3200\,bit/s = 3200/8 = 400\,o/s$. $T = 1/f = 1/50 = 0{,}020\,s$ ; $f = 50\,s^{-1} = 50\,Hz$ car Hz est l'unité dérivée $s^{-1}$ (BIPM).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("3,2 kbit/s =", fr(3.2 * 1000, 0), "bit/s =", fr(3.2 * 1000 / 8, 0), "o/s ; f = 50 Hz = 50 1/s ; T = 1/50 =", fr(1 / 50, 3), "s")
```

::: demonstration
**Données.** $D$ en kbit/s, $f$ en Hz.
**On cherche.** En unités SI.
**Raisonnement.** $1\,kbit/s = 10^3\,bit/s$ ; $1\,o = 8\,bits$ ; $1\,Hz = 1\,s^{-1}$ ; $T = 1/f$.
**Conclusion.** Conversions par puissances de 10 (kilo) et par définition du Hz. Analyse d'unités : bit/s = s⁻¹ × bit ; o/s = bit/s ÷ 8 ✓.
:::

## Exercice 7 (×5) — Généralisation littérale

Donner littéralement : le nombre d'états codés sur $n$ bits ; le débit $D$ d'une trame de $o$ octets en $t$ secondes ; le quantum $q$ d'un CAN $n$ bits sur $U_{max}$ ; la taille en octets d'un codage de $b$ bits. Application : retrouver l'exemple travaillé. Ouvrir vers le chapitre 8 : ces trames vont circuler sur un réseau.

**Solution.** $2^n$ états ; $D = 8o/t$ (bit/s) ; $q = U_{max}/2^n$ (V) ; octets $= \lceil b/8 \rceil$. Application : $o = 4$, $t = 0{,}010$ → $D = 32/0{,}010 = 3200\,bit/s = 3{,}2\,kbit/s$ ✓. **Ouverture** : au chapitre 8, on verra l'adresse IP de destination de ces trames.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def taille_o(n_bits):
    return (n_bits + 7) // 8
print("2^n etats sur n bits ; 11 bits ->", taille_o(11), "o ; debit D = n/t ; quantum q = U/2^n")
```

::: demonstration
**Données.** $n$, $o$, $t$, $U_{max}$, $b$.
**On cherche.** Les quatre formules.
**Raisonnement.** Définitions : $2^n$ états sur $n$ bits ; $D = n_{bits}/t$ avec $n_{bits} = 8o$ ; $q = U_{max}/2^n$ ; $n_o = \lceil b/8 \rceil$.
**Conclusion.** Formules ci-dessus. Analyse d'unités : bit/s, V, o ✓.
:::

# Ce qu'il faut retenir

- $k$ bits codent $2^k$ états ; $12 = 1100_2$ sur 4 bits ; **1 octet = 8 bits** ; $1\,ko = 1024\,o$.
- Trame = adresse + données + contrôle ; taille en bits $= 8 \times$ octets.
- Débit $D = n_{bits}/t$ en **bit/s** (convertir ms → s).
- CAN : quantum $q = U_{max}/2^n$ ; $code = \lfloor U \times 2^n / U_{max} \rfloor$.
- $1\,Hz = 1\,s^{-1}$ ; $1\,kbit/s = 1000\,bit/s$.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Coder $N$ valeurs | $k = \lceil \log_2 N \rceil$ bits | bit | Ex. 2 |
| Écrire en binaire | poids $2^{k-1} \dots 1$ | — | Ex. 1 |
| Taille d'une trame | $8 \times$ octets | bit | Exemple travaillé |
| Débit | $D = n_{bits}/t$ | bit/s | Exemple, ex. 3 |
| Quantum CAN | $q = U_{max}/2^n$ | V | Ex. 4 |
| Code d'une tension | $code = \lfloor U 2^n/U_{max} \rfloor$ | — | Ex. 4 |
| Fréquence/période | $T = 1/f$, $f$ en Hz = s⁻¹ | s, Hz | Ex. 6 (pivot) |

# Ressources et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Unités SI : hertz = s⁻¹ (BIPM)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Cours — codage binaire, octet, débit (recherche YouTube)](https://www.youtube.com/results?search_query=codage+binaire+octet+d%C3%A9bit+bit+s+3eme+SNT)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
