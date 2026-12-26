---
id: Timmy-INF-1RE-RROU-001
titre: Réseaux : adressage IPv4, routage, couches OSI et TCP/IP
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, nsi, réseaux, IPv4, masque, routage, OSI, TCP, UDP, DNS, HTTP, DHCP]
ordre: 9
resume: Un réseau relie les machines de la cellule de palettisation : adressage IPv4 (32 bits, masque /24, 254 hôtes), routage par table et passerelle (Dijkstra appliqué aux routeurs), et protocoles empilés selon les couches OSI/TCP-IP (Ethernet, IP, TCP/UDP, HTTP, DNS).
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [réseaux : adressage IP, TCP, débit en 2de](../informatique-seconde/05-reseaux-adressage-ip-tcp-debit.md) · [internet : client-serveur, DNS, HTTP en 2de](../informatique-seconde/06-internet-client-serveur-dns-http-url.md) · [architecture matérielle et OS](08-architecture-materielle-os.md) · [graphes et Dijkstra](07-graphes-parcours-dijkstra.md) · **Sert à** : plan NSI 1re · plan général des cours

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · partie « Algorithmique et programmation », et puissances de 2 : boucles, fonctions, listes en Python

> **Au-delà du programme** · les protocoles TCP/IP sont au programme de numérique et sciences informatiques (NSI) de première. Les protocoles de routage sont au programme de NSI de terminale.

**À la fin de ce cours, vous saurez :**

- ranger un protocole dans sa couche (exercice 1) ;
- calculer un réseau, une adresse de diffusion et un nombre de machines (exercice 2) ;
- découper un réseau (exercice 3) ;
- choisir entre TCP et UDP (exercice 4) ;
- lire une table de routage et calculer un temps de transfert (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La cellule de palettisation est un réseau

L'automate M221, l'IHM de supervision, le convoyeur, le robot à ventouses et les capteurs de la cellule de palettisation sont reliés par un **réseau local** (LAN).

Des câbles Ethernet (ou du Wi-Fi) portent des **trames** entre les machines, chacune identifiée par une **adresse IP** (Internet Protocol) comme `192.168.10.1`. Le réseau de la cellule est relié au réseau de l'atelier par une **passerelle** (routeur).

Un réseau fonctionne en **couches** : chaque couche offre un service à celle du dessus et s'appuie sur celle du dessous. Le modèle **OSI** compte 7 couches ; le modèle **TCP/IP** (utilisé sur Internet) en compte 4 :

![Les 7 couches OSI (7 application, 6 présentation, 5 session, 4 transport, 3 réseau, 2 liaison, 1 physique) et les 4 couches TCP/IP (application, transport, internet, accès réseau) avec des exemples : HTTP, TCP, IP, Ethernet](img/09-osi-tcpip.svg)

::: facile
Les machines échangent des messages.
Chaque machine a une adresse.
Le travail est partagé en couches.
Chaque couche a un seul rôle.
Un routeur relie deux réseaux.
:::

## L'adressage IPv4

Une adresse IPv4 fait **32 bits**, écrits en 4 octets décimaux séparés par des points : `192.168.10.25`. Le **masque** `/24` signifie « les 24 premiers bits désignent le réseau ». Le réseau est `192.168.10.0`, et les 8 bits restants désignent l'hôte → $2^8 - 2 = 254$ hôtes possibles (on enlève l'adresse réseau `…0` et l'adresse de diffusion « broadcast » `…255`).

::: facile
Une adresse IP (Internet Protocol) a 4 nombres.

Exemple : 192.168.10.25.

Le masque /24 dit : les 3 premiers nombres forment le réseau.

Le dernier nombre désigne la machine.

254 machines possibles dans le réseau.
:::

## TCP contre UDP, et le routage

Au niveau transport, **TCP** (Transmission Control Protocol) est fiable et ordonné (accusés de réception, retransmission) : HTTP l'utilise. **UDP** (User Datagram Protocol) est rapide mais sans garantie : il est utilisé par DNS et la vidéo en direct.

Au niveau réseau, le **routage** choisit le chemin des paquets : chaque routeur a une **table de routage** et applique un plus court chemin (en nombre de sauts ou en coût). Le protocole OSPF, par exemple, utilise l'algorithme de Dijkstra vu au [chapitre 7](07-graphes-parcours-dijkstra.md), sur le graphe des routeurs.

::: facile
Le protocole TCP (règles de transport vérifié) contrôle que tout est arrivé.
Le protocole UDP (règles de transport simple) envoie sans contrôler.
Il est plus léger.
Un routeur lit l'adresse du paquet.
Il choisit la sortie dans sa table.
:::

> **À retenir** : IPv4 = 32 bits, 4 octets, masque /n → $2^{32-n}-2$ hôtes ; couches OSI/TCP-IP empilées ; TCP fiable, UDP rapide ; le routage = table + passerelle + plus court chemin (Dijkstra).

# Les formules

## Adresse IPv4, masque et nombre d'hôtes

Pour un masque de $n$ bits (noté `/n`), le nombre d'hôtes adressables est :

$$N_{\text{hôtes}} = 2^{32-n} - 2$$

(adresse réseau et adresse broadcast exclues). L'adresse réseau s'obtient par un **et logique** bit à bit entre l'adresse et le masque :

$$\text{réseau} = \text{IP} \mathbin{\&} \text{masque} \qquad \text{broadcast} = \text{réseau} + (2^{32-n} - 1)$$

**Ce que cela représente.**

- **Données.** IP `192.168.10.25`, masque `/24` (soit `255.255.255.0`).
- **Méthode.** Réseau = 192.168.10.0 ; broadcast = 192.168.10.255 ; hôtes de .1 à .254.
- **Résultat.** $N = 2^{8} - 2 = 254$ hôtes.
- **Interprétation.** Le /24 est le sous-réseau standard des PME et des cellules d'atelier ; un /16 (65 534 hôtes) serait gaspillé ici.

::: demonstration Nombre d'hôtes d'un sous-réseau
**Données.** Un masque de $n$ bits sur une adresse de 32 bits.

**On cherche.** $N_{\text{hôtes}}$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Les $32-n$ bits de poids faible désignent l'hôte : $2^{32-n}$ combinaisons.
**Étape 2.** La combinaison « tous les bits à 0 » est l'adresse réseau ; « tous à 1 » est le broadcast : 2 adresses réservées.

**Conclusion.** $N_{\text{hôtes}} = 2^{32-n} - 2$. Analyse d'unités : sans unité (un nombre d'hôtes). Pour /24 : $2^8 - 2 = 254$.

**Source.** [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf)
:::

## Le temps de transmission d'une trame

Une trame de $T$ octets transmise à un débit $D$ (en bit/s) met :

$$t = \frac{8 \times T}{D}$$

**Ce que cela représente.**

- **Données.** Contenu d'une trame Ethernet $T = 1500\,\text{o}$ (MTU, unité de transfert maximale) ; débit $D = 100\,\text{Mbit/s} = 10^8\,\text{bit/s}$ (préfixe SI).
- **Méthode.** $8 \times 1500 = 12\,000\,\text{bits}$ ; $t = 12\,000 / 10^8 = 1{,}2 \times 10^{-4}\,\text{s}$.
- **Résultat.** $t = 0{,}12\,\text{ms}$.
- **Interprétation.** À 1 Gbit/s, ce serait 0,012 ms : le débit divise le temps (proportionnalité inverse).

## Le routage : table et plus court chemin

Chaque routeur connaît ses réseaux directement connectés et une **route par défaut** (passerelle `0.0.0.0/0`) vers l'extérieur. Le choix du chemin entre routeurs se fait par plus court chemin (sauts ou coût) : c'est **Dijkstra** sur le graphe des routeurs (chapitre 7) :

$$\text{coût}(R_1 \to R_2) = \min \sum_{\text{sauts}} w_{ij}$$

![Routage entre trois réseaux : R1 192.168.10.0/24 (cellule) — routeur A — R2 10.0.0.0/8 (atelier) — routeur B — R3 172.16.0.0/16 (bureau) ; table de routage de A : R1 direct, R2 direct, 0.0.0.0/0 via B ; plus court chemin R1 → R3 : A → B, coût 5 (Dijkstra)](img/09-routage.svg)

| Couche OSI | Rôle | Exemples | Unité de données |
|---|---|---|---|
| 7 application | services à l'utilisateur | HTTP, DNS, DHCP | message |
| 4 transport | fiabilité, ports | TCP, UDP | segment / datagramme |
| 3 réseau | adressage, routage | IP (IPv4), ICMP | paquet |
| 2 liaison | trame, adresses MAC | Ethernet, Wi-Fi | trame |
| 1 physique | bits sur le câble | câble cuivre, fibre | bit |

| Symbole | Signification | Exemple atelier |
|---|---|---|
| `/n` | masque de $n$ bits | /24 → 254 hôtes |
| $2^{32-n}-2$ | nombre d'hôtes | /26 → 62 hôtes |
| passerelle | route par défaut `0.0.0.0/0` | 192.168.10.254 |
| port | numéro de service TCP/UDP | 443 (HTTPS), 53 (DNS) |
| $t = 8T/D$ | temps de transmission | 1500 o à 100 Mbit/s → 0,12 ms |
| DNS | nom → adresse IP | `m221.atelier.internal` → 192.168.10.1 |

## Le regard du Système international

Les grandeurs de ce chapitre se lisent en unités du SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : 7 unités de base. Le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol), la candela (cd).

Ici, le temps de transmission se mesure en secondes ($\text{s}$), le débit en bit/s avec les préfixes SI ($1\,\text{Mbit/s} = 10^6\,\text{bit/s}$) et l'octet vaut $1\,\text{o} = 8\,\text{bit}$ ; les nombres d'hôtes sont sans unité.

**Transmettre une trame Ethernet pleine.** Son contenu de $T = 1500\,\text{o}$ (MTU) part à $D = 100\,\text{Mbit/s}$ sur le réseau de la cellule de palettisation. On convertit le débit en bit/s (préfixe SI : méga $= 10^6$) **avant** le calcul :

$$D = 100\,\text{Mbit/s} = 100 \times 10^{6}\,\text{bit/s} = 10^{8}\,\text{bit/s} \qquad 8 \times T = 8 \times 1500\,\text{o} = 12\,000\,\text{bit}$$

$$t = \frac{8\,T}{D} = \frac{12\,000\,\text{bit}}{10^{8}\,\text{bit/s}} = 1{,}2 \times 10^{-4}\,\text{s} = 0{,}12\,\text{ms} \;✓$$

Vérification : bit / (bit/s) = s, l'homogénéité redonne bien des secondes ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $N_{\text{hôtes}} = 2^{32-n} - 2$ | sans unité | /24 → $2^8 - 2 = 254$ hôtes ✓ |
| réseau $= \text{IP} \mathbin{\&} \text{masque}$ ; broadcast $= \text{réseau} + (2^{32-n} - 1)$ | bits, sans unité | et logique bit à bit ; +1 sur les bits de poids faible ✓ |
| $t = \dfrac{8 \times T}{D}$ | $T$ en o, $D$ en bit/s, $t$ en s | $\frac{8 \times \text{o}}{\text{bit/s}} = \frac{\text{bit}}{\text{bit/s}} = \text{s}$ ✓ |
| coût$(R_1 \to R_2) = \min \sum_{\text{sauts}} w_{ij}$ | poids $w$ dans la même unité $U$ | somme de poids de même unité (ms convertis en s, ou sauts) ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $12\,000\,\text{bit} / 100\,\text{Mbit/s}$ n'a de sens qu'après conversion du débit en bit/s. Une donnée qui arrive dans une autre unité (Mbit/s, ms, mm…) se convertit dans l'unité de la formule **avant** tout calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : IP, TCP,<br/>débit, DNS, HTTP"] --> B["1re : masque /n,<br/>sous-réseaux (ch. 9)"]
    B --> C["1re : routage, table,<br/>passerelle (ch. 9)"]
    C --> D["1re : couches OSI /<br/>TCP-IP (ch. 9)"]
    A --> E["1re : Dijkstra sur<br/>les routeurs (ch. 7 et 9)"]
    D --> E
```

[En 2de](../informatique-seconde/05-reseaux-adressage-ip-tcp-debit.md), nous avons vu l'adresse IPv4 en 4 octets, les paquets TCP et le débit ; [le chapitre 6](../informatique-seconde/06-internet-client-serveur-dns-http-url.md) a montré le modèle client-serveur, DNS et HTTP. Ce chapitre approfondit : masques et sous-réseaux (combien d'hôtes ?), routage (par où passe le paquet ?), couches OSI/TCP-IP (qui fait quoi ?). C'est le réseau de la cellule de palettisation (M221, IHM, convoyeur, robot, capteurs) qui sert d'exemple partout.

# Exemple travaillé

**Le réseau de la cellule de palettisation est 192.168.10.0/24. L'automate M221 a l'adresse 192.168.10.1.** 1. Donner le masque en pointillé, l'adresse de broadcast, la plage d'hôtes. 2. Combien de temps met une trame de 1500 o à 100 Mbit/s ?

**Étape 1, le sous-réseau /24.** Masque : 24 bits à 1 → `255.255.255.0`. Réseau : 192.168.10.0. Broadcast : 192.168.10.255. Hôtes : 192.168.10.1 à 192.168.10.254 → 254 hôtes. M221 = .1 est bien dans la plage ✓.

**Étape 2, le temps de trame.**

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

T = 1500          # octets (MTU Ethernet)
D = 100 * 10**6   # 100 Mbit/s = 10^8 bit/s (prefixe SI)
t = 8 * T / D
print("trame de", T, "o =", 8 * T, "bits")
print("à D =", D, "bit/s : t = 8*T/D =", fr(t, 6), "s =", fr(t * 1000, 3),
      "ms")
D2 = 10**9
print("à 1 Gbit/s : t =", fr(8 * T / D2 * 1000, 3), "ms")
```

**Étape 3, lire le résultat.** $t = 12\,000 / 10^8 = 1{,}2 \times 10^{-4}\,\text{s} = 0{,}12\,\text{ms}$. À 1 Gbit/s : 0,012 ms.

![Le sous-réseau 192.168.10.0/24 : masque 255.255.255.0, réseau .0, broadcast .255, hôtes .1 à .254 (254 hôtes) ; M221 = 192.168.10.1 ; trame de 1500 o à 100 Mbit/s = 0,12 ms](img/09-exemple-ipv4.svg)

**Sur le schéma.**

- **Lecture.** Le dernier octet de M221 vaut 1, dans [1 ; 254] ✓ ; le broadcast 255 est hors plage des hôtes ✓.
- **Vérification.** $2^{32-24} - 2 = 2^8 - 2 = 254$ ✓ ; $8 \times 1500 / 10^8 = 1{,}2 \times 10^{-4}$ s ✓.
- **Interprétation.** La cellule peut accueillir 254 machines : largement assez pour M221, l'IHM, le convoyeur, le robot et les capteurs.

**Étape 4, interpréter pour l'atelier.** Une trame maximale (1500 o) traverse le réseau local en 0,12 ms à 100 Mbit/s. Le temps de réponse du réseau est négligeable devant les 25 ms de la boucle M221 → capteur de pression (chapitre 7).

# Pièges classiques

> **Piège classique** : confondre préfixes binaires et SI. Un débit de 100 Mbit/s vaut $10^8$ bit/s (SI, puissances de 10). Une taille de 1 Mo vaut $10^6$ o, mais 1 Mio vaut $2^{20}$ o = 1 048 576 o. Windows écrit « Mo » pour 1 Mio. Mélanger les deux fausse les calculs de temps de transfert. **Détection** : vérifier si la taille est donnée en Mo ou en Mio.

> **Piège n°2** : oublier d'exclure l'adresse réseau et le broadcast dans le nombre d'hôtes. Un /24 ne fait pas 256 hôtes mais $2^8 - 2 = 254$. **Détection** : la formule $2^{32-n} - 2$ a toujours le « − 2 ».

> **Piège n°3** : croire que TCP et UDP sont interchangeables. UDP ne garantit ni l'arrivée ni l'ordre (un paquet DNS perdu est retransmis par la couche application, pas par UDP). TCP garantit les deux, au prix d'un délai (établissement de la connexion en 3 échanges). **Détection** : temps réel (capteur, vidéo) → UDP ; page web, transfert de fichier → TCP.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les couches OSI et TCP/IP

**Difficulté : 1/5**

Citer les 4 couches du modèle TCP/IP et donner un protocole de chaque. Où se situent Ethernet, IP, TCP, HTTP dans le modèle OSI (7 couches) ?

**Solution**

TCP/IP : application (HTTP, DNS, DHCP), transport (TCP, UDP), internet (IP), accès réseau (Ethernet, Wi-Fi). Dans OSI : HTTP = couche 7 (application), TCP = 4 (transport), IP = 3 (réseau), Ethernet = 2 (liaison) et 1 (physique).

```python run
couches_tcpip = ["application : HTTP, DNS, DHCP", "transport : TCP, UDP",
                 "internet : IP (IPv4)", "accès réseau : Ethernet, Wi-Fi"]
for i, c in enumerate(couches_tcpip, start=1):
    print("couche", i, ":", c)
print("OSI : 7 application, 6 présentation, 5 session, 4 transport,")
print("      3 réseau, 2 liaison, 1 physique")
```

::: demonstration
**Données.** Les modèles OSI et TCP/IP.

**On cherche.** La correspondance des couches.

**Raisonnement.** Démonstration directe : TCP/IP regroupe les couches hautes d'OSI (5-6-7 → application) et les basses (1-2 → accès réseau).

**Conclusion.** 4 couches TCP/IP contre 7 OSI ; mêmes rôles, grain plus gros. Analyse d'unités : sans unité.

**Source.** [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf)
:::

## Exercice 2 — Sous-réseau 192.168.10.0/24

**Difficulté : 2/5**

Pour le réseau de la cellule 192.168.10.0/24 : donner le masque en pointillé, l'adresse réseau, le broadcast, la plage d'hôtes et leur nombre. Vérifier en Python (et logique bit à bit sur les octets).

**Solution**

Masque 255.255.255.0 ; réseau 192.168.10.0 ; broadcast 192.168.10.255 ; hôtes .1 à .254 ; nombre = 254.

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

ip = [192, 168, 10, 25]
masque = [255, 255, 255, 0]
reseau = [a & m for a, m in zip(ip, masque)]
broadcast = [r | (255 - m) for r, m in zip(reseau, masque)]
print("IP 192.168.10.25 & masque 255.255.255.0 → réseau :",
      ".".join(map(str, reseau)))
print("broadcast :", ".".join(map(str, broadcast)))
n = 2 ** (32 - 24) - 2
print("hôtes : de .1 à .254, soit", n, "hotes")
```

::: demonstration
**Données.** IP 192.168.10.25/24.

**On cherche.** Réseau, broadcast, nombre d'hôtes.

**Raisonnement.** Démonstration directe : le masque /24 met les 24 bits de poids fort à 1. Le et logique conserve les 3 premiers octets de l'IP et annule le dernier → réseau .0 ; le broadcast met à 1 les bits d'hôte → .255.

**Conclusion.** Réseau 192.168.10.0, broadcast 192.168.10.255, 254 hôtes. Analyse d'unités : sans unité.

**Source.** [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf)
:::

## Exercice 3 — Sous-réseau /26

**Difficulté : 3/5**

On découpe 192.168.10.0/24 en sous-réseaux /26. 1. Combien de sous-réseaux ? 2. Combien d'hôtes par sous-réseau ? 3. Donner le réseau et le broadcast du 2ᵉ sous-réseau.

**Solution**

1. $2^{26-24} = 4$ sous-réseaux /26. 2. $2^{32-26} - 2 = 2^6 - 2 = 62$ hôtes chacun. 3. Le 2ᵉ sous-réseau est 192.168.10.64/26 (réseau .64, broadcast .127, hôtes .65 à .126).

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

nb_ss = 2 ** (26 - 24)
hotes = 2 ** (32 - 26) - 2
print("/24 découpé en", nb_ss, "sous-réseaux /26, de", hotes, "hôtes chacun")
for i in range(nb_ss):
    debut = i * 64
    print("sous-reseau", i + 1, ": 192.168.10.", debut, "/26 → hôtes .",
          debut + 1, "a .", debut + 62, "; broadcast .", debut + 63, sep="")
```

::: demonstration
**Données.** Un /24 découpé en /26.

**On cherche.** Nombre de sous-réseaux et d'hôtes.

**Raisonnement.** Démonstration directe : on emprunte $26-24 = 2$ bits au champ hôte → $2^2 = 4$ sous-réseaux ; il reste $32-26 = 6$ bits d'hôte → $2^6 - 2 = 62$ hôtes.

**Conclusion.** 4 sous-réseaux de 62 hôtes. Analyse d'unités : sans unité.

**Source.** [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf)
:::

## Exercice 4 — TCP contre UDP

**Difficulté : 3/5**

1. Quelles garanties offre TCP que UDP n'offre pas ? 2. Citer un protocole de chaque, avec son port. 3. Pour la cellule de palettisation, quel transport pour (a) la page de supervision HTTP, (b) la mesure de pression temps réel ?

**Solution**

1. TCP : livraison garantie, ordre des segments, retransmission des pertes, contrôle de flux (fenêtre). UDP : aucun de ces services (datagrammes indépendants). 2. TCP port 443 (HTTPS), UDP port 53 (DNS). 3. (a) TCP (page web fiable) ; (b) UDP (mesure temps réel, une perte se compense par la mesure suivante).

```python run
protos = [
    ("HTTPS", "TCP", 443, "page de supervision : fiable, ordonnée"),
    ("DNS", "UDP", 53, "requête nom → IP : rapide, petite"),
    ("mesure pression cellule", "UDP", 5000,
     "temps réel : la perte d'un datagramme se compense"),
    ("transfert fichier atelier", "TCP", 21, "fiable : aucun octet perdu"),
]
for nom, proto, port, pourquoi in protos:
    print(nom, "->", proto, "port", port, "(", pourquoi, ")")
```

::: demonstration
**Données.** TCP et UDP, deux protocoles de transport.

**On cherche.** Leurs garanties.

**Raisonnement.** Démonstration directe : TCP établit une connexion (3-way handshake SYN/SYN-ACK/ACK), numérote les octets et retransmet les pertes ; UDP envoie des datagrammes sans connexion ni accusé.

**Conclusion.** TCP = fiable et ordonné (coûteux en délai) ; UDP = rapide, sans garantie. Analyse d'unités : sans unité.

**Source.** [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf)
:::

## Exercice 5 — Table de routage et Dijkstra entre routeurs

**Difficulté : 4/5**

Trois réseaux : R1 = 192.168.10.0/24 (cellule), R2 = 10.0.0.0/8 (atelier), R3 = 172.16.0.0/16 (bureau).

Routeur A relie R1 et R2 ; routeur B relie R2 et R3 ; liaison A–B de coût 5. 1. Donner la route par défaut de A vers R3. 2. Appliquer Dijkstra (sauts/coûts) depuis R1 vers R3 : quel chemin, quel coût ?

**Solution**

1. Route par défaut de A : `0.0.0.0/0` via B (10.0.0.1), coût 5. 2. Graphe des routeurs : A–B coût 5. Depuis R1 (chez A) vers R3 (chez B) : chemin A → B, coût 5 (un seul saut pondéré). Dijkstra valide A (0) puis B (5).

```python run
import heapq

def dijkstra(g, source):
    dist = {s: float("inf") for s in g}
    dist[source] = 0
    tas = [(0, source)]
    vus = set()
    while tas:
        d, u = heapq.heappop(tas)
        if u in vus:
            continue
        vus.add(u)
        for v, w in g[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(tas, (dist[v], v))
    return dist

routeurs = {
    "A": [("B", 5)],
    "B": [("A", 5)],
}
dist = dijkstra(routeurs, "A")
print("distances depuis A :", dist)
print("route par défaut de A vers R3 (172.16.0.0/16) : 0.0.0.0/0 via B, coût",
      dist["B"])
```

::: demonstration
**Données.** Graphe des routeurs, poids positifs.

**On cherche.** Le plus court chemin R1 → R3.

**Raisonnement.** Démonstration directe (Dijkstra, chapitre 7) : on valide A (0), on relâche B (5).

**Conclusion.** Chemin A → B, coût 5 ; la route par défaut de A envoie tout le reste vers B. Analyse d'unités : coût sans unité.

**Source.** [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf)
:::

## Exercice 6 — Encapsulation et temps de transfert

**Difficulté : 4/5**

Une page de supervision de la cellule fait 120 ko (SI, $10^3$). Elle est découpée en trames Ethernet de 1500 o max. 1. Combien de trames ? 2. Temps total à 100 Mbit/s ? 3. Schématiser l'encapsulation : données HTTPS → segment TCP (port 443) → paquet IP (192.168.10.25 → 192.168.10.10) → trame Ethernet.

**Solution**

1. $120\,000\,\text{o} / 1500\,\text{o} = 80$ trames, si l'on néglige les en-têtes. 2. $t = 8 \times 120\,000 / 10^8 = 9{,}6 \times 10^{-3}\,\text{s} = 9{,}6\,\text{ms}$. 3. Encapsulation : chaque couche ajoute son en-tête (TCP ~20 o, IP ~20 o, Ethernet ~14 o + contrôle 4 o). En tenant compte des en-têtes IP et TCP, il reste 1460 o utiles par trame : il faudrait 83 trames.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

page_o = 120 * 10**3
mtu = 1500
nb = page_o // mtu
print("page de", page_o, "o →", nb, "trames de", mtu, "o (reste", page_o % mtu,
      "o)")
D = 100 * 10**6
t = 8 * page_o / D
print("temps total à 100 Mbit/s : t = 8*T/D =", fr(t * 1000, 2), "ms")
print("en-têtes : Ethernet ~18 o, IP ~20 o, TCP ~20 o par paquet")
```

::: demonstration
**Données.** Page de $T = 120\,000$ o, MTU 1500 o, débit $D = 10^8$ bit/s.

**On cherche.** Nombre de trames et temps total.

**Raisonnement.** Démonstration directe.
**Étape 1.** Nombre de trames = $\lceil T / MTU \rceil = \lceil 120000/1500 \rceil = 80$.
**Étape 2.** Temps total = $8T/D$ (les en-têtes ajoutent ~58 o par trame, négligeables ici).

**Conclusion.** 80 trames, 9,6 ms. Analyse d'unités : o × 8 = bit ; bit / (bit/s) = s ✓.

**Source.** [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf)
:::

## Exercice 7 — Le réseau complet de la cellule de palettisation (exercice pivot : réseaux)

**Difficulté : 5/5**

Le réseau de la cellule de palettisation est le sous-réseau **192.168.10.0/24**. L'automate M221 a l'adresse 192.168.10.1 et sert de passerelle vers l'atelier. Les autres machines sont : IHM = .10, convoyeur = .20, capteur de vitesse = .21, robot = .30, capteur de pression = .31.

La cellule est reliée au réseau d'atelier 10.0.0.0/8 par la passerelle 192.168.10.1. Pour simplifier, l'automate joue ici le rôle de passerelle ; dans un atelier réel, c'est un routeur.

![Le réseau de la cellule : 1. sous-réseau 192.168.10.0/24 (M221 .1 = passerelle, IHM .10, convoyeur .20 + capteur .21, robot .30 + capteur .31), masque 255.255.255.0, 254 hôtes. 2. Liaison vers le réseau d'atelier 10.0.0.0/8. 3. Exemple de trame : IHM .10 → M221 .1, HTTPS/TCP port 443, paquet IP, trame Ethernet de 1500 o = 0,12 ms à 100 Mbit/s](img/09-pivot-cellule-reseau.svg)

1. Donner le masque, le broadcast, le nombre d'hôtes, et vérifier que toutes les adresses de la cellule sont dans le sous-réseau.
2. Écrire la table de routage de l'IHM (.10) : réseau local, route par défaut via la passerelle.
3. Une trame de 1500 o circule à 100 Mbit/s : quel temps de transmission ? Et une page de 120 ko en combien de trames ?
4. Le DNS de l'atelier résout `m221.atelier.internal` en 192.168.10.1 : sur quelle couche et quel transport (justifier) ?

**Rappel.** [Le chapitre 7](07-graphes-parcours-dijkstra.md) a appliqué Dijkstra au réseau de la cellule (25 ms jusqu'au capteur de pression) ; [le chapitre 6 de 2de](../informatique-seconde/06-internet-client-serveur-dns-http-url.md) a posé DNS, HTTP et les URL. Ici, on assemble adressage, routage et protocoles pour la cellule.

**Solution**

1. Masque 255.255.255.0 ; broadcast 192.168.10.255 ; hôtes = $2^8 - 2 = 254$ ; toutes les adresses (.1, .10, .20, .21, .30, .31) sont dans [1 ; 254] ✓. 2. Table de l'IHM : `192.168.10.0/24` directement connectée (interface eth0) ; `0.0.0.0/0` via 192.168.10.1 (passerelle M221). 3. $t = 8 \times 1500 / 10^8 = 0{,}12\,\text{ms}$ ; 120 ko = 80 trames, 9,6 ms au total. 4. DNS = couche application (7), transport UDP port 53 (requête courte, rapide ; TCP quand la réponse est trop longue).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

# 1. sous-reseau /24
masque = [255, 255, 255, 0]
adresses = {"M221 (passerelle)": 1, "IHM": 10, "convoyeur": 20,
            "capteur vitesse": 21, "robot": 30, "capteur pression": 31}
hotes = 2 ** 8 - 2
print("masque : 255.255.255.0 ; broadcast : 192.168.10.255 ; hôtes :", hotes)
ok = all(1 <= a <= 254 for a in adresses.values())
print("toutes les adresses dans [1 ; 254] :", ok, "->",
      sorted(adresses.values()))

# 2. table de routage de l'IHM
print("table IHM : 192.168.10.0/24 → direct ; 0.0.0.0/0 → via 192.168.10.1 (M221)")

# 3. temps de transmission
T = 1500
D = 100 * 10**6
print("trame de", T, "o à 100 Mbit/s : t =", fr(8 * T / D * 1000, 3), "ms")
page = 120 * 10**3
print("page de", page, "o :", page // T, "trames ; temps total",
      fr(8 * page / D * 1000, 2), "ms")

# 4. DNS
print("DNS : couche application (OSI 7), transport UDP port 53")
```

::: demonstration
**Données.** Sous-réseau 192.168.10.0/24, 6 machines, débit 100 Mbit/s.

**On cherche.** La cohérence du plan d'adressage et les temps de transmission.

**Raisonnement.** Démonstration directe.
**Étape 1.** Toutes les adresses .1 à .31 sont dans [1 ; 254] : le plan /24 convient (254 hôtes, 6 utilisés).
**Étape 2.** Le et logique IP & masque donne 192.168.10.0 pour chaque machine : même réseau, pas besoin de routeur en local.
**Étape 3.** Temps de trame : $8 \times 1500 / 10^8 = 1{,}2 \times 10^{-4}$ s = 0,12 ms ; page de 120 ko = 80 trames = 9,6 ms.

**Conclusion.** Plan d'adressage cohérent ; la passerelle par défaut est 192.168.10.1 ; DNS sur UDP/53. Analyse d'unités : o, bit/s, s (ms = 10⁻³ s) ✓.

**Source.** [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf)
:::

**Le réseau de la cellule se résume en trois gestes : adresser (IP/masque), router (table + passerelle), parler (protocoles empilés OSI/TCP-IP).**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de machines un réseau /27 accueille-t-il ?
2. Quelle est l'adresse de diffusion de 192.168.5.0/24 ?
3. Quel protocole choisir pour envoyer un fichier : TCP ou UDP ?
4. À quoi sert la route par défaut ?
5. Combien de temps faut-il pour 1 000 octets à 1 Mbit/s ?

**Solution**

1. $2^5 - 2 = 30$. À revoir : [Adresse IPv4, masque et nombre d'hôtes](#adresse-ipv4-masque-et-nombre-d-hotes).
2. 192.168.5.255. À revoir : [Exercice 2 — Sous-réseau 192.168.10.0/24](#exercice-2-sous-reseau-192-168-10-0-24).
3. TCP, car aucun octet ne doit manquer. À revoir : [Exercice 4 — TCP contre UDP](#exercice-4-tcp-contre-udp).
4. À envoyer vers la passerelle tout ce qui sort des réseaux connus. À revoir : [Le routage : table et plus court chemin](#le-routage-table-et-plus-court-chemin).
5. $8\,000 / 10^6 = 0{,}008$ s, soit 8 ms. À revoir : [Le temps de transmission d'une trame](#le-temps-de-transmission-d-une-trame).

## L'essentiel

- Adresse **IPv4** : 32 bits, 4 octets (ex. 192.168.10.25) ; masque `/n` → réseau par et logique, **broadcast**, et :
  - $\boldsymbol{N_{\text{hôtes}} = 2^{32-n} - 2}$ (réseau et broadcast exclus ; /24 → 254 hôtes)
- Temps de transmission d'une trame de $T$ octets à $D$ bit/s :
  - $\boldsymbol{t = \dfrac{8\,T}{D}}$ (1500 o à 100 Mbit/s → 0,12 ms ; préfixes SI pour les débits)
- Couches : OSI 7 couches, TCP/IP 4 couches (application HTTP/DNS, transport TCP/UDP, internet IP, accès réseau Ethernet) ; encapsulation : chaque couche ajoute son en-tête.
- **TCP** fiable et ordonné (ports 443, 21) ; **UDP** rapide sans garantie (port 53 DNS, mesures temps réel).
- Routage : table de routage, **route par défaut** `0.0.0.0/0` via la passerelle ; plus court chemin entre routeurs = **Dijkstra** (chapitre 7) :
  - $\boldsymbol{\text{coût}(A \to B) = \min \sum w_{ij}}$
- Image mentale : la lettre (les données) est glissée dans une enveloppe TCP, elle-même glissée dans une enveloppe IP qui porte l'adresse. La trame Ethernet est le camion, qui change à chaque routeur.
- En atelier GMP : sous-réseau 192.168.10.0/24 de la cellule de palettisation, passerelle = M221 (192.168.10.1).

# Récapitulatif / antisèche

| Ce que je veux faire | Formule / notion | Section |
|---|---|---|
| Nommer les couches | OSI 7, TCP/IP 4 | Exercice 1 |
| Masque, réseau, broadcast, hôtes | /24 → 255.255.255.0, 254 hôtes | Exercice 2 |
| Découper en sous-réseaux | /24 → 4 × /26 de 62 hôtes | Exercice 3 |
| Choisir TCP ou UDP | fiable vs rapide, ports | Exercice 4 |
| Router entre réseaux | table + 0.0.0.0/0 + Dijkstra | Exercice 5 |
| Temps de transfert | $t = 8T/D$ ; trames = ⌈T/MTU⌉ | Exercice 6 |
| Plan d'adressage de la cellule | 192.168.10.0/24, 6 machines, passerelle .1 | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/26/8/spe633_annexe_1063268.pdf) : protocoles TCP/IP.
- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : protocoles de routage.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 4632, *les masques de sous-réseau*, en anglais](https://www.rfc-editor.org/rfc/rfc4632) : masques et sous-réseaux.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 1122, *les couches de communication d'Internet*, en anglais](https://www.rfc-editor.org/rfc/rfc1122) : couches de communication.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 9293, *le protocole TCP*, en anglais](https://www.rfc-editor.org/rfc/rfc9293) : fiabilité de TCP.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 768, *le protocole UDP*, en anglais](https://www.rfc-editor.org/rfc/rfc768) : simplicité d'UDP.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 2328, *le protocole de routage OSPF*, en anglais](https://www.rfc-editor.org/rfc/rfc2328) : routage par plus court chemin.
- [Exo7, *Algorithmes et mathématiques*](https://exo7.emath.fr/cours/ch_algo.pdf) : écriture en base 2.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — modèle OSI et TCP/IP expliqué, première NSI](https://www.youtube.com/results?search_query=modele+OSI+TCP+IP+couches+explique+NSI+premiere)
- [YouTube — adressage IPv4, masque, sous-réseau /24 /26, première NSI](https://www.youtube.com/results?search_query=adresse+IPv4+masque+sous+reseau+calcul+NSI+premiere)
- [YouTube — routage, table de routage, passerelle, DNS, TCP UDP](https://www.youtube.com/results?search_query=routage+table+de+routage+passerelle+DNS+TCP+UDP+cours)
