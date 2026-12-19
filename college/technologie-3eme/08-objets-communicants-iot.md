---
id: Timmy-TEC-3EM-OCOM-001
titre: Objets communicants, réseaux et internet des objets (IoT)
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, objets communicants, réseau, adresse IP, masque, IoT, Modbus, MQTT, débit]
ordre: 8
resume: L'automate M221 de la cellule est un objet communicant : relié en Ethernet au réseau 192.168.1.0/24 (masque 255.255.255.0, 254 hôtes), il échange des trames (Modbus TCP) et peut remonter des données vers le cloud (MQTT). On calcule les adresses IP, les débits en bit/s et les temps de transmission.
---

> **Fil rouge 5 (logique & algorithmique)**. **Vient de** : [signaux et codage de l'information](07-signaux-codage-information.md). **Sert à** : [programmation et robotique](09-programmation-robotique.md). [projet technique](10-projet-technique-cdcf-maquettage.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · objets communicants et circulation de l'information dans un réseau informatique

# Ce que la notion représente

## Un objet communicant échange des trames sur un réseau

La cellule de palettisation est **communicante** : son automate M221 est relié en Ethernet à un switch, donc au réseau local de l'atelier, puis à Internet via une passerelle. Chaque objet a une **adresse IP** (ex. 192.168.1.10) et échange des **trames** (chapitre 7) selon un **protocole** : Modbus TCP entre automates, MQTT pour l'IoT, HTTP pour le web.

![Le réseau de l'atelier : switch central (192.168.1.0/24), M221 en 192.168.1.10, PC de supervision en .20, capteur IoT en .30, passerelle vers Internet](img/08-reseau-atelier.svg)

::: facile
Chaque objet du réseau a une **adresse IP (Internet Protocol)** unique.
Le **masque** dit combien d'objets on peut adresser.
Les objets **échangent des trames** selon un protocole.
L'**IoT** remonte les mesures vers le cloud.
:::

## Adresse IP et masque de sous-réseau

Une adresse IPv4 fait 4 octets (32 bits) : `192.168.1.10`. Le **masque** $255.255.255.0$ (noté **/24**, car 24 bits à 1) distingue la partie **réseau** (192.168.1) de la partie **hôte**. Nombre d'hôtes possibles :

$$N_{hôtes} = 2^{32-m} - 2$$

(−2 pour l'adresse du réseau et celle de broadcast). $2^{32-m}$ : puissances de 2, [chapitre maths 3](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md). L'adresse réseau s'obtient en mettant les bits hôtes à 0 ; le broadcast en les mettant à 1.

![Adresse IP 192.168.1.10 en binaire (11000000·10101000·00000001·00001010) et masque /24 (24 bits à 1) : 256 adresses, 254 hôtes, réseau 192.168.1.0, broadcast 192.168.1.255](img/08-adressage-ip.svg)

::: facile
Une adresse IPv4 = 4 octets (32 bits).
Le masque /m laisse 32 − m bits aux hôtes.
N_hôtes = 2^(32−m) − 2 (réseau et broadcast exclus).
:::

## IoT et débits

Un **capteur IoT** (température, dépression du vacuostat) mesure, numérise (chapitre 7) et envoie une petite trame régulièrement, par WiFi ou Ethernet, vers une plateforme cloud. Le **débit** nécessaire est faible ; la liaison WiFi de l'atelier (54 Mbit/s) est largement dimensionnée.

![Trois débits : trame M221 3,2 kbit/s, capteur IoT 3,2 bit/s, WiFi 54 Mbit/s = 6 750 000 o/s](img/08-debits-iot.svg)

::: facile
Un capteur IoT envoie de petites trames régulièrement.
Le débit D = n_bits / t, en bit/s.
3,2 kbit/s pour la trame d'état, 54 Mbit/s en WiFi.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Nombre d'hôtes (masque /m) | $N$ | $N = 2^{32-m} - 2$ | sans unité |
| Débit | $D$ | $D = \dfrac{n_{bits}}{t} = \dfrac{8 \, n_o}{t}$ — proportionnalité [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md) | bit/s |
| Temps de transmission | $t$ | $t = \dfrac{n_{bits}}{D}$ | s |
| Distance d'une onde (aller-retour) | $d$ | $d = \dfrac{c \times t}{2}$ avec $c = 3{,}0 \times 10^8\,m/s$ | m |

## Le regard du Système international

- L'octet (o) et le bit sont les unités d'information ; le débit se mesure en **bit/s** (parfois octet/s). Le préfixe kilo vaut $10^3$ aussi en informatique : $1\,kbit/s = 1000\,bit/s$, $1\,Mbit/s = 10^6\,bit/s$ (attention : $1\,ko = 1024\,o$, mais $1\,kbit/s = 1000\,bit/s$).
- La seconde (s) est l'unité de base ; $1\,ms = 10^{-3}\,s$. La vitesse des ondes électromagnétiques dans l'air : $c = 3{,}0 \times 10^8\,m/s$ (mètre et seconde, unités de base — BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $N = 2^{32-m} - 2$ | sans unité | sans unité ✓ |
| $D = 8 n_o / t$ | bit / s | bit/s ✓ |
| $t = n_{bits}/D$ | bit / (bit/s) | s ✓ |
| $d = c t / 2$ | (m/s) × s | m ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Codage : bit, octet,<br/>trame (ch. 7)"] --> B["Réseau : IP, masque,<br/>débit (ch. 8)"]
    B --> C["Programmation : le M221<br/>reçoit les ordres (ch. 9)"]
    B --> D["Projet : objets connectés<br/>du CdCF (ch. 10)"]
```

Le chapitre 7 fabriquait les trames ; ce chapitre les fait circuler : adressage IP, débits, protocoles. Le chapitre 9 utilisera ce réseau pour commander la cellule à distance.

# Exemple travaillé

**Adressage du réseau de l'atelier.** Le réseau est 192.168.1.0 avec le masque 255.255.255.0 (soit /24). Le M221 a l'adresse 192.168.1.10.

1. Combien d'hôtes peut-on adresser ?
2. Quelles sont l'adresse réseau et l'adresse de broadcast ?
3. La trame d'état du chapitre 7 (4 o) est envoyée en 10 ms : quel débit cela représente-t-il ?

**Étape 1, nombre d'hôtes.** Le masque /24 laisse $32 - 24 = 8$ bits pour les hôtes :

$$N = 2^8 - 2 = 256 - 2 = 254\,hôtes$$

**Étape 2, adresses.** Réseau : bits hôtes à 0 → **192.168.1.0**. Broadcast : bits hôtes à 1 → **192.168.1.255**. L'adresse 192.168.1.10 est bien dans la plage (entre .1 et .254).

**Étape 3, débit.** $4\,o = 32\,bits$ ; $10\,ms = 0{,}010\,s$ :

$$D = \frac{32}{0{,}010} = 3200\,bit/s = 3{,}2\,kbit/s$$

**Étape 4, contrôle par l'autre chemin.** $3{,}2\,bits/ms = 3200\,bit/s$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
prefix = 24
n = 2 ** (32 - prefix)
print("masque /24 :", n, "adresses ; hotes =", n - 2, "(on retire réseau et broadcast)")
print("trame 4 o =", 4 * 8, "bits en 10 ms -> D =", fr(32 / 0.010, 0), "bit/s =", fr(3.2, 1), "kbit/s")
```

**Sur le schéma du réseau.**

- **Hôtes.** 254 adresses disponibles : largement suffisant pour les quelques objets de l'atelier (M221, PC, capteurs IoT, passerelle).
- **Débit.** $3{,}2\,kbit/s$ pour la trame d'état : négligeable devant les 54 Mbit/s du WiFi.

**Étape 5, interpréter.** Le réseau est dimensionné avec de grandes marges : on peut ajouter des capteurs IoT sans saturer la liaison.

# Pièges classiques

> **Piège 1 — Oublier les −2.** $2^8 = 256$ adresses, mais seulement **254 hôtes** (réseau et broadcast sont réservées). **Détection** : toujours retrancher 2.

> **Piège 2 — Confondre préfixe réseau et nombre de bits du masque.** /24 signifie 24 bits à 1, donc 8 bits hôtes, pas 24 hôtes. **Détection** : $N = 2^{32-m} - 2$, pas $2^m$.

> **Piège 3 — kbit/s = 1024 bit/s.** Non : $1\,kbit/s = 1000\,bit/s$ (le 1024 ne vaut que pour les octets : $1\,ko = 1024\,o$). **Détection** : bit → 1000, octet → 1024.

> **Piège 4 — Oublier l'aller-retour dans le ping.** Le temps de ping est un aller-retour : $d = c t / 2$, pas $c t$. **Détection** : diviser par 2.

> **Piège 5 — Confondre adresse IP et adresse MAC.** L'IP (32 bits, logique) s'affiche en décimal (192.168.1.10) ; la MAC (48 bits, physique) en hexadécimal. **Détection** : l'IP sert au routage, la MAC à la liaison locale.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Convertir un débit WiFi

La liaison WiFi de l'atelier débite $54\,Mbit/s$. Convertir en bit/s puis en o/s.

**Solution.** $54\,Mbit/s = 54 \times 10^6 = 54\,000\,000\,bit/s = 54\,000\,000 / 8 = 6\,750\,000\,o/s$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("54 Mbit/s =", format(int(54e6), ",d").replace(",", " "), "bit/s =", format(int(54e6 / 8), ",d").replace(",", " "), "o/s")
```

::: demonstration
**Données.** $D$ en Mbit/s.
**On cherche.** En bit/s puis o/s.
**Raisonnement.** $1\,Mbit/s = 10^6\,bit/s$ ; $1\,o = 8\,bits$.
**Conclusion.** $D_{bit/s} = 10^6 D_{Mbit/s}$ ; $D_{o/s} = D_{bit/s}/8$. Analyse d'unités : bit/s ÷ 8 = o/s ✓.
:::

## Exercice 2 (×2) — Hôtes d'un réseau /24

Un réseau a le masque 255.255.255.0. Combien d'hôtes ? Donner l'adresse réseau et le broadcast de 192.168.1.0/24.

**Solution.** $N = 2^{32-24} - 2 = 2^8 - 2 = 254$ hôtes ; réseau 192.168.1.0 ; broadcast 192.168.1.255.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("masque /24 -> 2^8 =", 2 ** 8, "adresses ; hotes =", 2 ** 8 - 2, "; reseau 192.168.1.0 ; broadcast 192.168.1.255")
```

::: demonstration
**Données.** Masque /m.
**On cherche.** $N$.
**Raisonnement.** $32 - m$ bits hôtes ; $2^{32-m}$ adresses ; on retire réseau et broadcast.
**Conclusion.** $N = 2^{32-m} - 2$. Analyse d'unités : sans unité ✓.
:::

## Exercice 3 (×2) — Débit d'un capteur IoT

Un capteur IoT envoie une trame de $2\,o$ toutes les $5\,s$. Calculer son débit en bit/s.

**Solution.** $2\,o = 16\,bits$ ; $D = 16/5 = 3{,}2\,bit/s$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("capteur IoT : 2 o = 16 bits toutes les 5 s -> D =", fr(16 / 5, 1), "bit/s")
```

::: demonstration
**Données.** $n_o$ octets toutes les $T$ secondes.
**On cherche.** $D$.
**Raisonnement.** $D = 8 n_o / T$.
**Conclusion.** $D = 8 n_o / T$ (bit/s). Analyse d'unités : o/s × 8 = bit/s ✓.
:::

## Exercice 4 (×3) — Temps de transmission d'une trame Ethernet

Une trame Ethernet = les 4 o de données du chapitre 7 + un en-tête de 14 o. Elle circule à $D = 3200\,bit/s$. Calculer le temps de transmission en ms.

**Solution.** $n_{bits} = (4 + 14) \times 8 = 144\,bits$ ; $t = 144 / 3200 = 0{,}045\,s = 45\,ms$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
bits = (4 + 14) * 8
t = bits / 3200
print("trame 4 o + en-tête 14 o =", bits, "bits ; à 3200 bit/s -> t =", fr(t * 1000, 0), "ms")
```

::: demonstration
**Données.** $n_o$ octets, $D$ (bit/s).
**On cherche.** $t$.
**Raisonnement.** $n_{bits} = 8 n_o$ ; $t = n_{bits}/D$.
**Conclusion.** $t = 8 n_o / D$ (s). Analyse d'unités : bit / (bit/s) = s ✓.
:::

## Exercice 5 (×3) — Ping et distance (ondes)

Un ping vers un serveur répond en $20\,ms$ (aller-retour ; $d = c \times t / 2$, mouvement uniforme : [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md)). Sachant que les ondes électromagnétiques vont à $c = 3{,}0 \times 10^8\,m/s$, estimer la distance au serveur.

**Solution.** Le ping mesure un aller-retour : $d = c t / 2 = 3{,}0 \times 10^8 \times 0{,}020 / 2 = 3{,}0 \times 10^6\,m = 3000\,km$. (Ordre de grandeur : un serveur à quelques milliers de km, cohérent avec Internet.)

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
c, t = 3.0e8, 0.020
d = c * t / 2
print("ping 20 ms aller-retour : d = c x t / 2 =", format(int(d / 1000), ",d").replace(",", " "), "km")
```

::: demonstration
**Données.** $t$ aller-retour (s), $c$ (m/s).
**On cherche.** $d$.
**Raisonnement.** Aller simple : $t/2$ ; distance = vitesse × temps : $d = c \, t/2$.
**Conclusion.** $d = c t / 2$. Analyse d'unités : (m/s) × s = m ✓.
:::

## Exercice 6 (×4) — Pivot SI : conversions réseau en unités SI ([conversion décimal → binaire : maths ch. 14](../mathematiques-3eme/14-algorithmique-programmation.md))

Convertir : $3{,}2\,kbit/s$ en bit/s et en o/s ; $10\,ms$ en s ; écrire 192 et 168 en binaire sur 8 bits. Rappeler que $1\,Hz = 1\,s^{-1}$.

**Solution.** $3{,}2\,kbit/s = 3200\,bit/s = 400\,o/s$ ; $10\,ms = 0{,}010\,s$ ; $192 = 11000000_2$ ; $168 = 10101000_2$.

::: demonstration
**Données.** Débits et durées usuelles.
**On cherche.** Les équivalents SI.
**Raisonnement.** $1\,kbit/s = 10^3\,bit/s$ ; $1\,o = 8\,bits$ ; $1\,ms = 10^{-3}\,s$ ; conversion décimal → binaire par puissances de 2.
**Conclusion.** Conversions par puissances de 10 (SI) et de 2 (binaire). Analyse d'unités : bit/s, o/s, s ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("3,2 kbit/s =", fr(3.2 * 1000, 0), "bit/s =", fr(3200 / 8, 0), "o/s ; 10 ms =", fr(10 / 1000, 3), "s ; 192 =", format(192, "08b"), "; 168 =", format(168, "08b"))
```

## Exercice 7 (×5) — Généralisation littérale

Donner littéralement : le nombre d'hôtes d'un masque /m ; le débit $D$ d'une trame de $o$ octets toutes les $T$ secondes ; le temps de transmission $t$ de $b$ bits à $D$ bit/s. Application : /24 → 254 hôtes ; $o = 2$, $T = 5\,s$ → $D = 3{,}2\,bit/s$. Ouvrir vers le chapitre 9 : le M221 reçoit ses ordres par ce réseau.

**Solution.** $N = 2^{32-m} - 2$ ; $D = 8o/T$ ; $t = b/D$. Applications conformes. **Ouverture** : au chapitre 9, le programme du M221 lit les capteurs et écrit les actionneurs, en local ou à distance via ce réseau.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def hotes(m):
    return 2 ** (32 - m) - 2
print("hotes(24) = 2^(32-24) - 2 =", hotes(24), "hotes")
```

::: demonstration
**Données.** $m$, $o$, $T$, $b$, $D$.
**On cherche.** $N$, $D$, $t$.
**Raisonnement.** Définitions : bits hôtes = 32 − m ; $D = n_{bits}/T$ ; $t = n_{bits}/D$.
**Conclusion.** $N = 2^{32-m} - 2$ ; $D = 8o/T$ ; $t = b/D$. Analyse d'unités : sans unité, bit/s, s ✓.
:::

# Ce qu'il faut retenir

- Adresse **IPv4** = 4 octets ; **masque** /m → $N_{hôtes} = 2^{32-m} - 2$ (réseau et broadcast exclues).
- Réseau 192.168.1.0/24 : 254 hôtes, broadcast 192.168.1.255.
- **Débit** $D = 8 n_o / t$ (bit/s) ; temps de transmission $t = n_{bits}/D$ (s).
- $1\,kbit/s = 1000\,bit/s$ (mais $1\,ko = 1024\,o$) ; $1\,ms = 10^{-3}\,s$ ; $c = 3{,}0 \times 10^8\,m/s$, ping aller-retour $d = c t/2$.
- IoT : capteurs → trames → cloud (MQTT) ; protocoles : Modbus TCP, MQTT, HTTP.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Compter les hôtes | $2^{32-m} - 2$ | — | Exemple, ex. 2 |
| Convertir un débit | ×1000 (kbit), ÷8 (o) | bit/s, o/s | Ex. 1, 6 |
| Débit d'un capteur IoT | $8o/T$ | bit/s | Ex. 3 |
| Temps de transmission | $n_{bits}/D$ | s | Ex. 4 |
| Distance d'un ping | $c t / 2$ | m | Ex. 5 (ondes) |
| Écrire une IP en binaire | puissances de 2 | — | Ex. 6 (pivot) |
| Généraliser | $N$, $D$, $t$ littéraux | — | Ex. 7 |

# Ressources et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Unités SI : seconde, mètre (BIPM)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Cours SNT/technologie — adresse IP, masque, débit (recherche YouTube)](https://www.youtube.com/results?search_query=adresse+IP+masque+sous+r%C3%A9seau+d%C3%A9bit+bit+s+3eme)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
