---
id: Timmy-INF-2DE-RADR-001
titre: Réseaux — adressage IPv4, TCP/IP, débit
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, SNT, réseau, adresse IP, masque, TCP/IP, paquet, débit, ping]
ordre: 5
resume: Chaque machine d'un réseau a une adresse IPv4 (4 octets, ex. 192.168.1.10) et un masque (/24 → 254 hôtes). TCP découpe un fichier en paquets de 1500 o acquittés ; le débit se mesure en bit/s et la latence (ping) en ms.
---

> **Fil rouge 2 (grandeurs & mesures) et 5 (logique & algorithmique)** · **Vient de** : [objets communicants et IoT en 3e](../../college/technologie-3eme/08-objets-communicants-iot.md) (adressage IP 192.168.1.0/24, débits) · [signaux et codage en 3e](../../college/technologie-3eme/07-signaux-codage-information.md) (trame, débit) · [binaire, octet](03-binaire-hexadecimal-encodage-caracteres.md) · **Sert à** : [Internet : DNS et HTTP sur IP](06-internet-client-serveur-dns-http-url.md) · [objets connectés](09-ihm-web-objets-connectes-donnees-personnelles.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · parties « Nombres et calculs » et « Algorithmique et programmation » : puissances de 2, arrondis, fonctions en Python

> **Au-delà du programme** · ce cours suit surtout l'enseignement de sciences numériques et technologie (SNT) de seconde, thème « Internet ». Son programme est au BO spécial n° 1 du 22 janvier 2019. Le calcul du nombre de machines avec un masque relève de la NSI de première.

**À la fin de ce cours, vous saurez :**

- écrire une adresse IP en binaire (exercice 1) ;
- compter les machines d'un réseau (exercice 2) ;
- calculer un nombre de paquets (exercice 3) ;
- calculer un débit et lire une latence (exercices 4 et 5) ;
- regrouper ces calculs dans des fonctions (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'adresse IPv4 : 4 octets par machine

Dans un réseau local, chaque machine a une **adresse IPv4** : 4 octets écrits en décimal séparés par des points, ex. `192.168.1.10`. Chaque octet vaut 0 à 255 ($2^8 - 1$) et s'écrit sur 8 bits : 192 = $11000000_2$. Une adresse fait donc **32 bits = 4 o**.

![Adresse IPv4 192.168.1.10 en 4 octets (binaire) ; masque /24 = 255.255.255.0, soit 254 hôtes](img/05-adresse-ip.svg)

::: facile
Une adresse IPv4 = 4 octets = 32 bits, ex. 192.168.1.10.
Chaque octet : 0 à 255, écrit sur 8 bits.
Le masque /24 = 255.255.255.0 laisse 8 bits pour les machines.
:::

## Le masque de sous-réseau : combien de machines ?

Le **masque** /24 signifie : les 24 premiers bits désignent le réseau, les 8 derniers la machine. Nombre d'hôtes : $2^{32-24} - 2 = 254$ (on retire l'adresse du réseau et celle de diffusion). Avec /26 : $2^6 - 2 = 62$ hôtes.

::: facile
Une adresse a deux parties.
La première partie désigne le réseau.
La deuxième partie désigne la machine.
Le masque dit où couper.
:::

## TCP/IP : découper, numéroter, acquitter

Pour envoyer un fichier, **TCP** le découpe en **paquets** (MTU = 1500 o, dont 20 o d'en-tête, soit 1480 o utiles) et les numérote. Il attend des **acquittements (ACK)** de la machine d'arrivée. Un paquet perdu est retransmis.

L'en-tête compté ici est celui d'IP. TCP ajoute le sien, 20 o au moins : nos calculs le négligent. **IP** achemine chaque paquet grâce à l'adresse de destination. Le **ping** mesure le temps aller-retour en ms.

![TCP découpe le fichier en 709 paquets de 1500 o pour 1 Mio, acquittés un par un (ACK)](img/05-paquets-tcp.svg)

::: facile
Un fichier part en petits morceaux.
Chaque morceau s'appelle un paquet.
Chaque paquet porte un numéro.
La machine d'arrivée remet les paquets dans l'ordre.
Elle redemande un paquet perdu.
:::

## Le débit : des bit/s

Le **débit** $D = n_{bits} / t$ se mesure en **bit/s** : $1\,\text{Mbit/s} = 10^6\,\text{bit/s}$ (préfixe SI). La **latence** (ping) se mesure en ms : $1\,\text{ms} = 10^{-3}\,\text{s}$.

::: facile
Le débit dit combien de bits passent en 1 seconde.
La latence est un temps d'attente.
Ce sont deux mesures différentes.
:::

# Les formules

| Grandeur | Formule | Exemple | Unité |
|---|---|---|---|
| Adresse IPv4 | 4 octets, 0-255 chacun | 192.168.1.10 | — |
| Hôtes d'un masque /n | $2^{32-n} - 2$ | /24 → 254 ; /26 → 62 | machines |
| Paquets pour $T$ octets | $n = \lceil T / 1480 \rceil$ | 1 Mio → 709 | paquets |
| Taille envoyée | $T_{env} = 1500 \times n$ | 709 × 1500 = 1 063 500 o | o |
| Débit | $D = n_{bits} / t$ | 8 508 000 bits en 0,08508 s | bit/s |
| Durée d'envoi | $t = n_{bits} / D$ | à 100 Mbit/s : 0,08508 s = 85,08 ms | s, ms |
| Débit utile | $D_u = 8 \times T_{fichier} / t$ | 98,6 Mbit/s sur 100 | bit/s |
| Latence | ping en ms | 20 ms = 0,020 s | ms, s |

## Le regard du Système international

- **bit** et **octet** ($1\,\text{o} = 8\,\text{bits}$) ; débits en **bit/s** avec les préfixes SI (k = $10^3$, M = $10^6$) : $1\,\text{Mbit/s} = 10^6\,\text{bit/s}$. Tailles en o avec les préfixes binaires : $1\,\text{Kio} = 1024\,\text{o}$.
- **Temps** : la seconde s est l'unité de base du SI ; $1\,\text{ms} = 10^{-3}\,\text{s}$, $1\,\text{h} = 3600\,\text{s}$. **Énergie** : $1\,\text{J} = 1\,\text{W·s}$, $1\,\text{kWh} = 3{,}6\,\text{MJ}$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $D = n_{bits}/t$ | bit / s | bit/s ✓ |
| $t = n_{bits}/D$ | bit / (bit/s) | s ✓ |
| $E = P \times t$ | W × s | J ✓ |
| $1\,\text{ms} = 10^{-3}\,\text{s}$ | s | s ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e techno ch. 8 : IP 192.168.1.0/24,<br/>débits IoT"] --> B["2de SNT : IPv4, masque,<br/>TCP/IP, débit (ch. 5)"]
    E["Binaire, octet (ch. 3)"] --> B
    B --> C["Internet : DNS, HTTP<br/>sur IP (ch. 6)"]
    B --> D["Objets connectés (ch. 9)"]
```

En 3e, l'automate [M221 était adressé en 192.168.1.x sur le réseau de l'atelier](../../college/technologie-3eme/08-objets-communicants-iot.md). Ce chapitre formalise : 4 octets par adresse, masque /24, paquets TCP de 1500 o, débit en bit/s. Le chapitre 6 fera résoudre les noms (DNS) et échanger des pages (HTTP) **par-dessus** IP.

# Exemple travaillé

**Envoyer un fichier de 1 Mio à 100 Mbit/s.** Un fichier de $1\,\text{Mio} = 1048576\,\text{o}$ est envoyé en paquets de 1500 o (en-tête 20 o, donc 1480 o utiles) sur une liaison à $100\,\text{Mbit/s} = 10^8\,\text{bit/s}$. Calculer le nombre de paquets, la taille envoyée, la durée et le débit utile.

**Étape 1, la taille du fichier.** $1\,\text{Mio} = 1024^2 = 1048576\,\text{o} = 8388608\,\text{bits}$.

**Étape 2, le nombre de paquets.** Chaque paquet transporte 1480 o utiles :

$$n = \left\lceil \frac{1048576}{1480} \right\rceil = \lceil 708{,}23 \rceil = 709\,\text{paquets}$$

**Étape 3, la taille envoyée.** Chaque paquet fait 1500 o (avec son en-tête) : $T_{env} = 709 \times 1500 = 1063500\,\text{o} = 8508000\,\text{bits}$.

**Étape 4, la durée.** $t = n_{bits} / D$ :

$$t = \frac{8508000}{10^8} = 0{,}08508\,\text{s} = 85{,}08\,\text{ms}$$

**Étape 5, le débit utile et le graphe.** Seuls les 1 048 576 o du fichier sont « utiles » : $D_u = 8 \times 1048576 / 0{,}08508 \approx 98{,}6\,\text{Mbit/s}$ (sur 100). Le graphe trace la durée selon la taille.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T = 1024 * 1024
payload = 1500 - 20
n = math.ceil(T / payload)
T_env = n * 1500
t = T_env * 8 / 1e8
print("1 Mio =", T, "o ; paquets de", payload, "o utiles -> n =", n)
print("taille envoyée =", T_env, "o =", T_env * 8, "bits ; t =", fr(t, 5),
      "s =", fr(t * 1000, 2), "ms")
print("débit utile =", fr(T * 8 / t / 1e6, 1), "Mbit/s sur 100 Mbit/s")
```

![Durée d'envoi en ms selon la taille en Mio à 100 Mbit/s (paquets de 1500 o) : 1 Mio -> 85,08 ms ; 2 Mio -> 170,04 ms](img/05-graphe-envoi.svg)

**Sur le graphe.**

- **Courbe.** Presque une droite : la durée croît avec la taille, par paliers (l'arrondi au paquet supérieur).
- **Lecture.** À 1 Mio, on lit 85,08 ms ; à 2 Mio, 170,04 ms.
- **Interprétation.** Les 20 o d'en-tête par paquet « coûtent » du débit : 98,6 Mbit/s utiles sur 100 Mbit/s annoncés.

# Pièges classiques

> **Piège classique** : compter 256 hôtes en /24. Il y en a $2^8 - 2 = 254$ : on retire l'adresse du réseau (…0) et celle de diffusion (…255). **Détection** : toujours « − 2 ».

> **Piège n°2** : oublier l'en-tête dans la taille envoyée. 709 paquets × 1480 o oublierait les 20 o d'en-tête : la taille envoyée est $709 \times 1500 = 1063500\,\text{o}$. **Détection** : compter le paquet entier.

> **Piège n°3** : confondre débit utile et débit nominal. La liaison annonce 100 Mbit/s, mais les en-têtes ne servent pas le fichier : débit utile ≈ 98,6 Mbit/s. **Détection** : $D_u = 8 \times T_{fichier} / t$.

> **Piège n°4** : laisser le ping en ms dans un calcul en s. 20 ms = 0,020 s ($1\,\text{ms} = 10^{-3}\,\text{s}$). **Détection** : convertir ms → s avant de diviser.

> **Piège n°5** : dire « 4 bits » pour une adresse IPv4. C'est 4 **octets** = 32 bits ; chaque octet vaut 0 à 255 (256 serait sur 9 bits, invalide). **Détection** : 4 chiffres décimaux de 0 à 255.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Les octets en binaire

Écrire en binaire les 4 octets de `192.168.1.10` et vérifier.

**Solution.** 192 = $11000000_2$ ; 168 = $10101000_2$ ; 1 = $00000001_2$ ; 10 = $00001010_2$. Vérification : `int("11000000", 2)` = 192 ✓.

```python run
for o in (192, 168, 1, 10):
    print(o, "->", format(o, "08b"), "; vérif :", int(format(o, "08b"), 2))
print("192.168.1.10 = 4 octets = 32 bits")
```

::: demonstration
**Données.** Un octet $b$ ($0 \leq b \leq 255$).

**On cherche.** Son écriture sur 8 bits.

**Raisonnement.** Démonstration directe : $b = \sum c_i 2^i$ avec $c_i \in \{0,1\}$, sur 8 bits (complété de 0 à gauche).

**Conclusion.** 192 → 11000000. Analyse d'unités : sans unité.
:::

## Exercice 2 (×2) — Hôtes d'un masque

Combien de machines dans un réseau en /24 ? En /26 ?

**Solution.** /24 : $2^{32-24} - 2 = 2^8 - 2 = 254$. /26 : $2^{6} - 2 = 62$.

```python run
print("masque /24 : 2^(32-24) - 2 =", 2 ** (32 - 24) - 2, "hôtes ; /26 :",
      2 ** (32 - 26) - 2)
```

::: demonstration
**Données.** Un masque /n (n bits de réseau).

**On cherche.** Le nombre d'hôtes.

**Raisonnement.** Démonstration directe : les $32 - n$ bits restants codent les machines : $2^{32-n}$ combinaisons, moins l'adresse réseau et la diffusion.

**Conclusion.** Hôtes $= 2^{32-n} - 2$. Analyse d'unités : sans unité.
:::

## Exercice 3 (×2) — Paquets pour 10 Mio

Un fichier de 10 Mio est envoyé en paquets de 1500 o (1480 o utiles). Combien de paquets ? Taille envoyée totale ?

**Solution.** $10\,\text{Mio} = 10485760\,\text{o}$ ; $n = \lceil 10485760 / 1480 \rceil = \lceil 7084{,}97 \rceil = 7085$ paquets ; taille envoyée $= 7085 \times 1500 = 10627500\,\text{o}$.

```python run
import math
T = 10 * 1024 * 1024
n = math.ceil(T / 1480)
print("10 Mio =", T, "o -> n =", n, "paquets ; taille envoyée =", n * 1500,
      "o")
```

::: demonstration
**Données.** Taille $T$ (o), taille utile par paquet $m$ (o).

**On cherche.** $n$ et $T_{env}$.

**Raisonnement.** Démonstration directe : $n = \lceil T/m \rceil$ (arrondi au supérieur) ; $T_{env} = n \times MTU$.

**Conclusion.** $n = \lceil T/m \rceil$. Analyse d'unités : o / o = 1 ✓.
:::

## Exercice 4 (×3) — Débit d'une transmission

8 Mio sont transférés en 2 s. Donner le débit en bit/s, Mbit/s, o/s et Kio/s.

**Solution.** $8\,\text{Mio} = 8388608\,\text{o} = 67108864\,\text{bits}$ ; $D = 67108864 / 2 = 33554432\,\text{bit/s} = 33{,}55\,\text{Mbit/s} = 4194304\,\text{o/s} = 4096\,Kio/s$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
D = 8 * 1024 * 1024 * 8 / 2
print("8 Mio en 2 s : D =", int(D), "bit/s =", fr(D / 1e6, 2), "Mbit/s =",
      int(D / 8), "o/s =", int(D / 8 / 1024), "ko/s")
```

::: demonstration
**Données.** Taille $T$ (o), durée $t$ (s).

**On cherche.** $D$ en bit/s.

**Raisonnement.** Démonstration directe : $n_{bits} = 8T$ ; $D = n_{bits}/t$ ; conversions : $1\,\text{Mbit/s} = 10^6\,\text{bit/s}$, $1\,\text{Kio} = 1024\,\text{o}$.

**Conclusion.** $D = 8T/t$ (bit/s). Analyse d'unités : (o × 8)/s = bit/s ✓.
:::

## Exercice 5 (×3) — Latence d'un ping

Un ping répond en 20 ms. Donner la latence en secondes.

**Solution.** $20\,\text{ms} = 20 \times 10^{-3} = 0{,}020\,\text{s}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("ping 20 ms =", fr(20 / 1000, 3), "s (1 ms = 0,001 s)")
```

::: demonstration
**Données.** Une latence en ms.

**On cherche.** En s.

**Raisonnement.** Démonstration directe : $1\,\text{ms} = 10^{-3}\,\text{s}$ (préfixe SI milli).

**Conclusion.** $t_s = t_{ms} \times 10^{-3}$. Analyse d'unités : ms → s ✓.
:::

## Exercice 6 (×4, pivot SI inter-matières : énergie) — Énergie d'un routeur

Un routeur consomme $P = 12\,\text{W}$ en continu pendant 24 h. Calculer l'énergie en J puis en kWh. ($1\,\text{h} = 3600\,\text{s}$ ; $1\,\text{kWh} = 3{,}6\,\text{MJ}$.)

**Solution.** $t = 24 \times 3600 = 86400\,\text{s}$ ; $E = P \times t = 12 \times 86400 = 1036800\,\text{J} = 0{,}288\,\text{kWh}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
E = 12 * 24 * 3600
print("E = P x t = 12 W x 86400 s =", E, "J =", fr(E / 3.6e6, 3), "kWh")
```

::: demonstration
**Données.** Puissance $P$ (W), durée $t$ (s).

**On cherche.** $E$.

**Raisonnement.** Démonstration directe : $E = P\,t$ ; $1\,\text{J} = 1\,\text{W·s}$ ; $1\,\text{kWh} = 3{,}6 \times 10^6\,\text{J}$.

**Conclusion.** $E = 1036800\,\text{J} = 0{,}288\,\text{kWh}$. Analyse d'unités : W × s = J ✓ ; J / (3,6×10⁶) = kWh ✓.
:::

## Exercice 7 (×5, généralisation) — Formules générales des réseaux

Donner littéralement : les hôtes d'un masque /n ; le nombre de paquets pour $T$ o ; la durée d'envoi à débit $D$ ; le débit utile. Application : /24, 1 Mio à 100 Mbit/s.

**Solution.** Hôtes $= 2^{32-n} - 2$ ; $n_{paquets} = \lceil T/1480 \rceil$ ; $t = 1500 \times n_{paquets} \times 8 / D$ ; $D_u = 8T/t$. Application : 254 hôtes ; 709 paquets ; $t = 0{,}08508\,\text{s}$ ; $D_u \approx 98{,}6\,\text{Mbit/s}$.

```python run
import math
def hotes(n):
    return 2 ** (32 - n) - 2
def paquets(T_o):
    return math.ceil(T_o / 1480)
print("hotes(/24) =", hotes(24), "; hotes(/26) =", hotes(26),
      "; paquets(1 Mio) =", paquets(1048576),
      "; D = n_bits / t ; débit utile = 8T/t")
```

::: demonstration
**Données.** $n$, $T$, $D$, MTU.

**On cherche.** Les quatre formules.

**Raisonnement.** Démonstration directe : $32-n$ bits machines → $2^{32-n}$ combinaisons − 2 ; arrondi au supérieur pour les paquets ; $t = n_{bits}/D$ avec $n_{bits} = 8 \times MTU \times n_{paquets}$ ; $D_u = 8T/t$.

**Conclusion.** Formules ci-dessus. Analyse d'unités : bit/(bit/s) = s ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de bits contient une adresse IPv4 ?
2. Combien de machines un réseau en /28 peut-il accueillir ?
3. Quel est le rôle d'IP, et quel est celui de TCP ?
4. Combien de temps faut-il pour envoyer 1 000 000 de bits à 10 Mbit/s ?
5. Pourquoi le débit utile est-il plus faible que le débit annoncé ?

**Solution**

1. 32 bits, soit 4 octets. À revoir : [L'adresse IPv4 : 4 octets par machine](#l-adresse-ipv4-4-octets-par-machine).
2. $2^4 - 2 = 14$. À revoir : [Exercice 2 (×2) — Hôtes d'un masque](#exercice-2-2-hotes-d-un-masque).
3. IP achemine les paquets. TCP vérifie qu'ils sont tous arrivés et les remet en ordre. À revoir : [TCP/IP : découper, numéroter, acquitter](#tcp-ip-decouper-numeroter-acquitter).
4. $10^6 / 10^7 = 0{,}1$ s. À revoir : [Le débit : des bit/s](#le-debit-des-bit-s).
5. Chaque paquet transporte aussi un en-tête. À revoir : [Exemple travaillé](#exemple-travaille).

## L'essentiel

- **IPv4** : 4 octets = 32 bits (192.168.1.10 ; chaque octet 0-255 sur 8 bits).
- **Masque /n** : $2^{32-n} - 2$ hôtes (/24 → 254 ; /26 → 62).
- **TCP** : paquets de 1500 o (1480 o utiles + 20 o d'en-tête), numérotés, acquittés (ACK).
- **Débit** $D = n_{bits}/t$ en bit/s ($1\,\text{Mbit/s} = 10^6\,\text{bit/s}$) ; **latence** en ms ($20\,\text{ms} = 0{,}020\,\text{s}$) ; 1 Mio à 100 Mbit/s → 709 paquets, 85,08 ms, débit utile ≈ 98,6 Mbit/s.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Exemple | Unité |
|---|---|---|---|
| Hôtes d'un réseau /n | $2^{32-n} - 2$ | /24 → 254 | machines |
| Paquets pour $T$ o | $\lceil T/1480 \rceil$ | 1 Mio → 709 | paquets |
| Durée d'envoi | $t = 8 \times 1500 \times n / D$ | 85,08 ms à 100 Mbit/s | s, ms |
| Débit | $D = n_{bits}/t$ | 8 Mio en 2 s → 33 554 432 bit/s | bit/s |
| Latence | ms → s : × 10⁻³ | 20 ms = 0,020 s | s |
| Énergie | $E = P\,t$ | 12 W × 86 400 s = 1 036 800 J | J, kWh |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de sciences numériques et technologie de seconde*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/08/5/spe641_annexe_1063085.pdf) : protocoles TCP/IP, adresses, débits.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 791, *le protocole IP*, en anglais](https://www.rfc-editor.org/rfc/rfc791) : format d'une adresse et d'un paquet.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 9293, *le protocole TCP*, en anglais](https://www.rfc-editor.org/rfc/rfc9293) : numérotation et acquittements.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 4632, *les masques de sous-réseau*, en anglais](https://www.rfc-editor.org/rfc/rfc4632) : masques de sous-réseau.
- [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf) : écriture d'un nombre en base 2.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens
