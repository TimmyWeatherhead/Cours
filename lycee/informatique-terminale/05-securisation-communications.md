---
id: Timmy-INF-TLE-SCOM-001
titre: Sécurisation des communications : chiffrement, signatures, certificats, TLS/HTTPS
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, nsi, sécurisation, chiffrement symétrique, RSA, hachage, signature, certificat, TLS, HTTPS]
ordre: 5
resume: Pour échanger sans qu'un tiers puisse lire ni modifier, on chiffre : en symétrique (clé partagée, rapide) ou en asymétrique (RSA, clé publique/privée), on estampille par une empreinte (hachage), on signe, et le serveur prouve son identité par un certificat signé par une autorité de certification — c'est le protocole TLS/HTTPS qui sécurise les échanges entre le poste de supervision et la passerelle de l'automate M221 de la cellule de palettisation.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [réseaux : adressage, TCP/IP en 1re](../informatique-premiere/09-reseaux-routage-protocoles.md) · [réseaux et HTTP en 2de](../informatique-seconde/06-internet-client-serveur-dns-http-url.md) · **Sert à** : [objets connectés et protocoles IoT](07-objets-connectes-protocoles.md)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubrique « Architectures matérielles, systèmes d'exploitation et réseaux » : chiffrement symétrique et asymétrique, échange d'une clé symétrique par un protocole asymétrique pour sécuriser une communication HTTPS

> **Au-delà du programme** · la preuve de RSA, les empreintes, les signatures et le contenu des certificats vont plus loin que ce programme.

**À la fin de ce cours, vous saurez :**

- chiffrer et déchiffrer avec une clé partagée (exercice 1) ;
- vérifier qu'un message est resté intact (exercice 2) ;
- fabriquer et utiliser des clés RSA (exercices 3 et 4) ;
- lire la validité d'un certificat (exercice 5) ;
- décrire une session HTTPS complète (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Trois menaces sur le réseau de l'atelier

Le poste de supervision de la cellule de palettisation échange avec l'automate M221 sur le réseau de l'atelier (192.168.10.0/24). Un petit automate de ce type ne gère pas lui-même HTTPS. Une passerelle placée juste devant lui s'en charge. Dans ce cours, « le serveur de la cellule » désigne cette passerelle.

Trois menaces : la **confidentialité** (quelqu'un écoute et lit les relevés de production), l'**intégrité** (quelqu'un modifie un ordre « robot OK » en « robot KO »), l'**authenticité** (quelqu'un usurpe l'identité du serveur de la cellule). La sécurisation des communications répond aux trois : chiffrer, empreinter, signer et certifier.

::: facile
Quelqu'un peut lire un message.
Quelqu'un peut le modifier.
Quelqu'un peut se faire passer pour un autre.
Le protocole TLS (couche de sécurité) protège des 3.
:::

## Chiffrement symétrique : une seule clé partagée

Le **chiffrement symétrique** utilise une même clé secrète partagée par l'émetteur et le récepteur : on chiffre et l'on déchiffre avec la même clé. Exemple simplifié : le XOR bit à bit avec la clé (`c = m XOR k`), réversible à l'identique.

Une clé courte et répétée se devine facilement : cet exemple montre le principe, il ne protège rien. En production, on utilise l'AES (clés de 128 ou 256 bits), rapide, adapté aux gros volumes.

![Chiffrement symétrique : « palette 2 OK » (12 octets) XOR la clé partagée « M221 » donne 3d535e54394657117f127d7a en hexadécimal, déchiffré à l'identique ; empreintes simplifiées c6a255e1… (OK) et 40a3ec8a… (KO), très différentes](img/05-symetrique.svg)

::: facile
La même clé chiffre et déchiffre.

Le message devient illisible sans la clé.

Un bit changé change toute l'empreinte.

Le serveur prouve son identité par certificat.
:::

## Chiffrement asymétrique : clé publique, clé privée

Le **chiffrement asymétrique** (RSA) utilise deux clés liées : la **clé publique** (publiée, sert à chiffrer) et la **clé privée** (secrète, sert à déchiffrer).

N'importe qui peut écrire au serveur de la cellule avec sa clé publique ; seul le serveur lit avec sa clé privée. Inversement, le serveur peut **signer** avec sa clé privée : tout le monde vérifie la signature avec la clé publique.

![RSA en petits nombres : p = 61, q = 53 donnent n = 3233 et φ(n) = 3120 ; clé publique (e, n) = (17, 3233), clé privée d = 2753 car 17 × 2753 = 46801 = 1 mod 3120 ; m = 65 chiffré en c = 2790, déchiffré en 65 ; en production une clé fait 2048 bits = 256 octets = 0,256 ko](img/05-rsa.svg)

```mermaid
flowchart TB
    A["paire de clés RSA<br/>(publique, privée)"] --> B["chiffrer avec la publique"]
    A --> C["signer avec la privée"]
    B --> D["seul le détenteur<br/>de la privée déchiffre"]
    C --> E["tout le monde vérifie<br/>avec la publique"]
```

::: facile
Il existe 2 clés liées.
La clé publique ferme le cadenas.
La clé privée ouvre le cadenas.
La clé privée reste secrète.
:::

## Empreinte, signature et certificat

Une **fonction de hachage** (ex. SHA-256) calcule une empreinte de taille fixe : un seul bit changé change toute l'empreinte (effet avalanche), ce qui détecte toute modification. La **signature électronique** applique la clé privée de l'émetteur à cette empreinte : elle prouve l'authenticité et l'intégrité. Une empreinte seule ne suffit pas, car un pirate peut la recalculer.

Le **certificat** (X.509) lie la clé publique d'un serveur à son identité (nom de domaine), signé par une **autorité de certification (AC)** ; sa validité se compte en jours. Le protocole **TLS** (derrière HTTPS) enchaîne tout cela : handshake, vérification du certificat, échange d'une clé de session, puis chiffrement symétrique rapide de la session. Ce cours montre l'échange de clé avec RSA, le plus simple à suivre. La version actuelle, TLS 1.3, utilise une autre méthode asymétrique (Diffie-Hellman) et garde les signatures.

::: facile
Une empreinte résume un message.
Un message modifié a une autre empreinte.
Une signature prouve qui a écrit.
Un certificat dit à qui appartient une clé.
:::

> **À retenir** : symétrique = rapide, une clé partagée (AES) ; asymétrique = lent mais pratique, paire publique/privée (RSA) ; hachage = empreinte détectant toute modification. Certificat = identité signée par une AC ; TLS/HTTPS = tout cela enchaîné pour sécuriser une session.

# Les formules

## Le chiffrement symétrique (XOR)

Avec une clé $k$ répétée sur le message $m$ (octets) :

$$c = m \oplus k \qquad m = c \oplus k$$

**Ce que cela représente.**

- **Données.** Message « palette 2 OK » (12 octets), clé partagée « M221 ».
- **Résultat.** Chiffré `3d535e54394657117f127d7a` en hexadécimal ; déchiffré à l'identique ✓.
- **Interprétation.** Sans la clé, le chiffré est illisible ; avec la clé, le XOR s'inverse (opération réversible).

## RSA : génération des clés et chiffrement

On choisit deux grands premiers $p$ et $q$, on pose $n = pq$ et $\varphi(n) = (p-1)(q-1)$ ; la clé publique $e$ et la clé privée $d$ vérifient $ed \equiv 1 \pmod{\varphi(n)}$. Chiffrement et déchiffrement :

$$c = m^e \bmod n \qquad m = c^d \bmod n$$

**Ce que cela représente.**

- **Données (exemple pédagogique).** $p = 61$, $q = 53$, donc $n = 3233$, $\varphi(n) = 3120$, $e = 17$, $d = 2753$ (car $17 \times 2753 = 46\,801 = 1 \bmod 3120$).
- **Résultat.** $m = 65$ se chiffre en $c = 65^{17} \bmod 3233 = 2790$, et $2790^{2753} \bmod 3233 = 65$ ✓.
- **Interprétation.** En production, $p$ et $q$ font 1024 bits chacun : la clé fait 2048 bits = 256 o. La meilleure attaque connue consiste à factoriser $n$, ce qui est infaisable en pratique à cette taille.

::: demonstration RSA déchiffre ce qu'il a chiffré
**Données.** $n = pq$, $ed \equiv 1 \pmod{\varphi(n)}$.

**On cherche.** Montrer que $(m^e)^d \equiv m \pmod n$.

**Raisonnement.** Démonstration directe (arithmétique modulaire).
**Étape 1.** $ed = 1 + k\,\varphi(n)$ pour un entier $k$.
**Étape 2.** D'après le petit théorème de Fermat (version Euler), $m^{\varphi(n)} \equiv 1 \pmod n$ quand $m$ est premier avec $n$.
**Étape 3.** $(m^e)^d = m^{ed} = m^{1 + k\varphi(n)} = m \times (m^{\varphi(n)})^k \equiv m \pmod n$. Si $m$ est multiple de $p$ ou de $q$, le résultat reste vrai : on le vérifie séparément modulo $p$, puis modulo $q$.

**Conclusion.** Le déchiffrement retrouve le message clair. Analyse d'unités : sans unité (entiers).

**Source.** [Exo7, *Cryptographie*](https://exo7.emath.fr/cours/ch_crypto.pdf)
:::

## L'empreinte (fonction de hachage)

Une fonction de hachage $H$ envoie un message quelconque sur une empreinte de taille fixe (256 bits pour SHA-256) :

$$h = H(m) \quad \text{(256 bits, soit 64 chiffres hexadécimaux)}$$

**Ce que cela représente.**

- **Données.** « palette 2 OK » et « palette 2 KO ».
- **Résultat.** Les empreintes SHA-256 commencent par `d8b0c72c760c942e` et `114793fa41f45e59`. Deux lettres échangées ont tout changé.
- **Interprétation.** On ne peut pas retrouver $m$ depuis $h$ (sens unique), et deux messages différents ont des empreintes différentes (avec une probabilité écrasante) : l'empreinte détecte toute modification.

## Signature, certificat et validité

La **signature** d'un message $m$ par la clé privée $d$ de l'émetteur est $s = H(m)^d \bmod n$ ; on vérifie avec la clé publique : $H(m) \equiv s^e \pmod n$. Un **certificat** contient la clé publique, l'identité du serveur et sa validité en jours ; converti en secondes :

$$T_{\text{validité}} = J \times 86\,400\,\text{s}$$

## Force d'un mot de passe

TLS protège le trajet. Il ne protège pas un compte dont le mot de passe se devine. Un mot de passe de $L$ caractères, tirés au hasard parmi $N$, offre $N^L$ possibilités. On exprime sa force en **bits** :

$$E = L\,\log_2 N$$

::: demonstration La force en bits

**Données.** $L$ caractères, chacun tiré au hasard parmi $N$, indépendamment des autres.

**On cherche.** Le nombre $E$ tel que $2^E$ soit égal au nombre de possibilités.

**Raisonnement.** Démonstration directe : on compte les possibilités, puis on prend le logarithme en base 2.

:::: calcul Passer du nombre aux bits
- [3] Il y a $N$ choix pour chaque caractère, donc $N \times N \times \dots \times N = N^L$ mots.
- [3] On veut $2^E = N^L$.
- [4] On prend le logarithme en base 2, avec $\log_2(N^L) = L\,\log_2 N$.
- [1] On obtient :

  $$E = L\,\log_2 N$$

::::

**Conclusion.** La force est $E = L\,\log_2 N$, en bits. Un bit de plus double le nombre d'essais.

:::

| Mot de passe tiré au hasard | Possibilités | Force |
|---|---|---|
| 8 caractères parmi 62 (lettres et chiffres) | $2{,}2 \times 10^{14}$ | 47,6 bits |
| 12 caractères parmi 62 | $3{,}2 \times 10^{21}$ | 71,5 bits |
| clé AES de 128 bits | $3{,}4 \times 10^{38}$ | 128 bits |

À 10 milliards d'essais par seconde, les 8 caractères tombent en 6 h au plus. Les 12 caractères tiennent environ 10 000 ans. La clé AES tient $10^{21}$ ans. **La longueur compte plus que les symboles compliqués.**

Un mot du dictionnaire suit une autre règle : il se choisit parmi 40 000 mots environ, soit 15 bits seulement.

**Du côté du serveur**, on garde seulement une empreinte du mot de passe. SHA-256 est trop rapide pour cet usage. On prend une fonction lente, comme Argon2 ou bcrypt, avec un **sel** : une valeur au hasard, différente pour chaque compte. Le cours [authentification, sessions et jetons](../../informatique/architecture/authentification-oauth-jwt.md) va plus loin.

```python run
import math

RATE = 1e10                            # guesses per second
for length, alphabet in ((8, 62), (12, 62), (1, 40_000)):
    count = alphabet ** length
    bits = length * math.log2(alphabet)
    seconds = count / RATE
    hours, years = seconds / 3600, seconds / 3.156e7
    text = f"{years:.0f} ans" if years > 1 else f"{hours:.1f} h"
    if seconds < 1:
        text = "moins d'une seconde"
    print(length, "parmi", alphabet, ":",
          f"{bits:.1f} bits,".replace(".", ","),
          "au plus", text.replace(".", ","))
```

## Taille d'une clé et temps de transfert

Une clé de $b$ bits occupe $T = b/8$ octets. Transférer un fichier de $T_f$ octets à un débit $D$ (en bit/s) prend :

$$T_{\text{clé}} = \frac{b}{8}\,\text{o} \qquad t = \frac{8\,T_f}{D}\,\text{s}$$

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $m$, $c$ | message clair, message chiffré | « palette 2 OK » → hex |
| $k$ | clé symétrique partagée | « M221 » |
| $e, d, n$ | clés RSA publique, privée, module | (17, 2753, 3233) en démo |
| $H(m)$ | empreinte de $m$ | 256 bits (SHA-256) |
| $D$ | débit du réseau (bit/s) | 100 Mbit/s = $10^8$ bit/s |
| $T_f$ | taille du fichier (o) | export M221 : 400 000 o |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd).

Ce chapitre utilise des tailles en bits et en octets (1 o = 8 bit, sans dimension). Les durées sont en secondes, les débits en bit/s et les puissances en watts.

**Le transfert de l'export de l'automate M221.** Le poste de supervision récupère l'export de production de la cellule (convoyeur 48 W, robot à ventouses, automate M221) : un fichier de $T_f = 400\,000\,\text{o}$ sur le réseau de l'atelier à $D = 100\,\text{Mbit}/\text{s}$. On convertit **avant** le calcul : $100\,\text{Mbit}/\text{s} = 100 \times 10^6\,\text{bit}/\text{s} = 10^8\,\text{bit}/\text{s}$. Le temps de transfert vaut :

$$t = \frac{8\,T_f}{D} = \frac{8 \times 400\,000\,\text{bit}}{10^8\,\text{bit}/\text{s}} = \frac{3\,200\,000}{10^8}\,\text{s} = 0{,}032\,\text{s}$$

L'automate M221 consomme $P = 5\,\text{W}$ pendant ce transfert ; l'énergie vaut $E = P \times t = 5\,\text{W} \times 0{,}032\,\text{s} = 0{,}16\,\text{J}$. La clé publique RSA du serveur fait 2048 bits : $2048 / 8 = 256\,\text{o} = 0{,}256\,\text{ko}$. Le certificat émis le 2026-12-02 expire 365 jours plus tard : $365 \times 86\,400\,\text{s} = 31\,536\,000\,\text{s}$.

Vérifications : $0{,}032\,\text{s} \times 10^8\,\text{bit}/\text{s} \div 8 = 400\,000\,\text{o}$ ✓ ; $0{,}16\,\text{J} \div 0{,}032\,\text{s} = 5\,\text{W}$ ✓ ; $256\,\text{o} \times 8 = 2048\,\text{bit}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $c = m \oplus k$ | octets | o XOR o = o ✓ |
| $c = m^e \bmod n$ | sans unité (entiers) | puissance modulaire ✓ |
| $h = H(m)$ | 256 bits (sans dimension) | empreinte de taille fixe ✓ |
| $E = L\,\log_2 N$ | sans dimension, en bits | nombre × nombre ✓ |
| $T_{\text{clé}} = b/8$ | bits → octets | 8 bit = 1 o ✓ |
| $T_{\text{validité}} = J \times 86\,400$ | jours → secondes | 1 j = 86 400 s ✓ |
| $t = 8\,T_f / D$ | o et bit/s | $\text{bit} \div \text{bit}/\text{s} = \text{s}$ ✓ |
| $E = P \times t$ | W × s | $\text{W} \times \text{s} = \text{J}$ ✓ |

**Règle.** On n'additionne et on n'égale que des grandeurs de **même unité**. On convertit **avant** le calcul. Par exemple, on passe des Mbit/s aux bit/s en multipliant par $10^6$.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["1re : réseaux,<br/>TCP/IP, HTTP"] --> B["terminale :<br/>chiffrement, signature"]
    B --> C["certificats et<br/>TLS/HTTPS"]
    C --> D["ch. 7 : objets connectés<br/>(MQTT sécurisé)"]
    C --> E["ch. 9 : déploiement<br/>sécurisé (CI)"]
```

En [2de](../informatique-seconde/06-internet-client-serveur-dns-http-url.md) puis en [1re](../informatique-premiere/09-reseaux-routage-protocoles.md), vous avez vu HTTP et TCP/IP **en clair** : n'importe qui sur le réseau de l'atelier peut lire ou modifier les échanges.

Ce chapitre ajoute la couche sécurité : TLS chiffre la session, le certificat authentifie le serveur de la cellule, la signature garantit l'intégrité des exports. Le [chapitre 7](07-objets-connectes-protocoles.md) appliquera cela aux objets connectés (MQTT sur TLS).

# Exemple travaillé

**Sécuriser un échange entre le poste de supervision et la passerelle de l'automate M221 : chiffrement symétrique de la session, échange de la clé de session en RSA, empreinte du message.**

**Étape 1, chiffrer en symétrique (XOR) et empreinter.** L'empreinte du programme est simplifiée, sur 64 bits, pour rester lisible. Elle montre l'effet, mais ne protège rien.

```python run
def xor_chiffrer(octets, cle):
    return bytes(b ^ cle[i % len(cle)] for i, b in enumerate(octets))

message = "palette 2 OK".encode("utf-8")
cle = b"M221"
chiffre = xor_chiffrer(message, cle)
print("clair :", message.decode("utf-8"), "=", len(message), "octets")
print("chiffré (hex) :", chiffre.hex())
print("déchiffré :", xor_chiffrer(chiffre, cle).decode("utf-8"))

def empreinte(texte):
    h = 0
    for c in texte:
        h = (h ^ ord(c)) * 0x9E3779B97F4A7C15 % 2**64
        h ^= h >> 32
    return format(h, "016x")

print("empreinte de 'palette 2 OK' :", empreinte("palette 2 OK"))
print("empreinte de 'palette 2 KO' :", empreinte("palette 2 KO"))
```

**Étape 2, échanger la clé de session en RSA (petits nombres) et ouvrir la session.**

```python run
import random
random.seed(1)

def xor_chiffrer(octets, cle):
    return bytes(b ^ cle[i % len(cle)] for i, b in enumerate(octets))

p, q = 61, 53
n = p * q
e, d = 17, 2753

nonce = random.randrange(1, 2**32)
cle_session = random.randrange(2, n)
print("nonce client :", nonce)
print("clé de session :", cle_session, "(< n =", n, ")")

cle_chiffree = pow(cle_session, e, n)
print("clé chiffrée avec la clé publique :", cle_chiffree)
print("serveur déchiffré :", pow(cle_chiffree, d, n), "= clé session ?",
      pow(cle_chiffree, d, n) == cle_session)

message = "défaut d2 grave".encode("utf-8")
cle_octets = cle_session.to_bytes(2, "big")
chiffre = xor_chiffrer(message, cle_octets)
print("session chiffrée (hex) :", chiffre.hex())
print("session déchiffrée :",
      xor_chiffrer(chiffre, cle_octets).decode("utf-8"))
```

**Étape 3, vérifier le certificat et le transfert en SI.**

```python run
from datetime import date, timedelta

def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

delai_jours = 365
d0 = date(2026, 12, 2)
print("certificat émis le", d0, "; expire le",
      d0 + timedelta(days=delai_jours))
print("validité :", delai_jours, "jours =", delai_jours * 86400, "s")

taille_o = 400000
debit_bit_s = 100_000_000
t_s = taille_o * 8 / debit_bit_s
print("export de", taille_o, "o à 100 Mbit/s : t =", fr(t_s, 3), "s")
print("énergie automate 5 W pendant t :", fr(5.0 * t_s, 3), "J")
print("vérification :", round(t_s * debit_bit_s / 8), "o retrouvés =",
      taille_o, "o ?", round(t_s * debit_bit_s / 8) == taille_o)
```

![Handshake TLS : le poste de supervision envoie un nonce, reçoit le certificat du serveur de la cellule (émis le 2026-12-02, expire le 2027-12-02, 365 jours = 31 536 000 s, signé par l'AC de l'atelier), envoie la clé de session chiffrée en RSA ; la session est ensuite chiffrée en symétrique (cadenas)](img/05-tls.svg)

**Sur le schéma.**

- **Données lues.** Certificat valable 365 jours = 31 536 000 s ; clé RSA 2048 bits = 256 o. Export 400 000 o transféré en 0,032 s à 100 Mbit/s ; énergie 0,16 J.
- **Vérification du calcul.** $65^{17} \bmod 3233 = 2790$ et $2790^{2753} \bmod 3233 = 65$ ✓ ; $8 \times 400\,000 / 10^8 = 0{,}032\,\text{s}$ ✓ ; $5 \times 0{,}032 = 0{,}16\,\text{J}$ ✓ ; empreintes différentes pour OK et KO ✓.
- **Interprétation.** Le serveur de la cellule est authentifié par son certificat, la clé de session n'est lisible que par lui (RSA), et la session est chiffrée rapidement en symétrique.

**Étape 4, interpréter pour l'atelier.** Sans TLS, une machine du réseau 192.168.10.0/24 pouvait lire les ordres envoyés au robot à ventouses. Avec HTTPS, les échanges de la cellule de palettisation sont confidentiels, intègres et authentifiés.

# Pièges classiques

> **Piège classique** : confondre chiffrement et hachage. Le chiffrement est **réversible** (avec la clé) ; le hachage est à **sens unique** (on ne retrouve pas le message). Chiffrer ne prouve pas l'intégrité. Il faut une empreinte signée, ou calculée avec une clé secrète. **Détection** : une empreinte de 256 bits ne se déchiffre pas.

> **Piège n°2** : croire que HTTPS chiffre « de bout en bout » avec la clé publique seule. La clé publique RSA sert à échanger une **clé de session** ; le gros des données passe en symétrique (beaucoup plus rapide). Chiffrer tout en RSA serait des milliers de fois plus lent. **Détection** : dans TLS, le handshake est asymétrique, la session est symétrique.

> **Piège n°3** : accepter un certificat expiré ou non signé par une AC reconnue. Le navigateur vérifie la date (ici 2026-12-02 → 2027-12-02) et la chaîne de confiance jusqu'à une AC racine. **Détection** : un cadenas barré signale un certificat invalide ; ne jamais « continuer malgré l'avertissement » sur le réseau de l'atelier.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Chiffrement symétrique XOR

**Difficulté : 1/5**

Écrire en Python une fonction `xor_chiffrer(octets, cle)` qui XOR chaque octet du message avec la clé répétée, l'appliquer à « palette 2 OK » avec la clé `b"M221"`, afficher le chiffré en hexadécimal, puis déchiffrer. Pourquoi le XOR est-il réversible ?

**Solution**

```python run
def xor_chiffrer(octets, cle):
    return bytes(b ^ cle[i % len(cle)] for i, b in enumerate(octets))

message = "palette 2 OK".encode("utf-8")
cle = b"M221"
chiffre = xor_chiffrer(message, cle)
print("clair :", message.decode("utf-8"), "=", len(message), "octets")
print("chiffré (hex) :", chiffre.hex())
print("déchiffré :", xor_chiffrer(chiffre, cle).decode("utf-8"))
```

Le XOR est réversible car $(m \oplus k) \oplus k = m$ : appliquer deux fois la même clé rend le clair.

::: demonstration Le XOR est sa propre inverse
**Données.** Un octet $m$ et une clé $k$.

**On cherche.** $(m \oplus k) \oplus k$.

**Raisonnement.** Démonstration directe (table de vérité du XOR).
**Étape 1.** $0 \oplus 0 = 0$, $0 \oplus 1 = 1$, $1 \oplus 0 = 1$, $1 \oplus 1 = 0$ : le XOR est commutatif et un bit XORé deux fois par la même valeur revient à lui-même.

**Conclusion.** $(m \oplus k) \oplus k = m$ : le déchiffrement est le même calcul que le chiffrement. Analyse d'unités : octets.

**Source.** [Exo7, *Cryptographie*](https://exo7.emath.fr/cours/ch_crypto.pdf)
:::

## Exercice 2 — Empreinte et détection de modification

**Difficulté : 2/5**

Écrire une fonction `empreinte(texte)` qui calcule une empreinte simplifiée sur 64 bits, affichée en 16 chiffres hexadécimaux. Calculer l'empreinte de « palette 2 OK » et de « palette 2 KO ». Que constate-t-on ? Pourquoi dit-on que le hachage détecte toute modification ?

**Solution**

```python run
def empreinte(texte):
    h = 0
    for c in texte:
        h = (h ^ ord(c)) * 0x9E3779B97F4A7C15 % 2**64
        h ^= h >> 32
    return format(h, "016x")

print("empreinte de 'palette 2 OK' :", empreinte("palette 2 OK"))
print("empreinte de 'palette 2 KO' :", empreinte("palette 2 KO"))
```

Les deux empreintes, `c6a255e1adc60262` et `40a3ec8ae3b08b13`, n'ont rien de commun : c'est l'effet avalanche. Comparer deux empreintes détecte donc une altération du message.

Cette fonction reste un exemple pour apprendre : un spécialiste saurait fabriquer deux messages de même empreinte. En vrai, on emploie SHA-256, déjà fourni avec Python :

```python
import hashlib

code = hashlib.sha256('palette 2 OK'.encode('utf-8'))
print(code.hexdigest()[:16])  # d8b0c72c760c942e
```

::: demonstration Deux empreintes égales par hasard
**Données.** Une empreinte SHA-256, de 256 bits, que l'on suppose répartie au hasard.

**On cherche.** La probabilité qu'un message modifié garde la même empreinte.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque bit vaut 0 ou 1. Il existe donc $2^{256} \approx 1{,}2 \times 10^{77}$ empreintes possibles.
**Étape 2.** Une seule convient. La probabilité vaut $1 / 2^{256} \approx 9 \times 10^{-78}$.

**Conclusion.** Une même empreinte signifie en pratique un même message. Analyse d'unités : une probabilité est sans unité.

**Source.** [Exo7, *Cryptographie*](https://exo7.emath.fr/cours/ch_crypto.pdf)
:::

## Exercice 3 — RSA en petits nombres : génération des clés

**Difficulté : 3/5**

Avec $p = 61$, $q = 53$, calculer $n$, $\varphi(n)$, vérifier que $e = 17$ et $d = 2753$ vérifient $ed \equiv 1 \pmod{\varphi(n)}$, et donner la taille en octets d'une vraie clé de 2048 bits. Vérifier en Python.

**Solution**

```python run
p, q = 61, 53
n = p * q
phi = (p - 1) * (q - 1)
e = 17
d = 2753
print("n = p x q =", n, "; phi(n) =", phi)
print("clé publique (e, n) =", (e, n), "; clé privée d =", d)
print("17 x 2753 =", e * d, "; (17 x 2753) mod 3120 =", (e * d) % phi)

bits = 2048
print("clé RSA 2048 bits =", bits // 8, "octets =",
      format(bits / 8 / 1000, ".3f").replace(".", ","), "ko")
```

$n = 3233$, $\varphi(n) = 3120$, et $17 \times 2753 = 46\,801 = 1 \bmod 3120$ ✓. Une clé de 2048 bits = 256 o = 0,256 ko.

::: demonstration Choix de e et d
**Données.** $n = pq$ et $\varphi(n)$.

**On cherche.** $e$ et $d$ tels que $ed \equiv 1 \pmod{\varphi(n)}$.

**Raisonnement.** Démonstration directe (algorithme d'Euclide étendu).
**Étape 1.** On choisit $e$ premier avec $\varphi(n)$ (ici 17 et 3120).
**Étape 2.** L'inverse modulaire de $e$ donne $d$ : $d = 2753$.

**Conclusion.** $ed \equiv 1 \pmod{\varphi(n)}$, ce qui garantit le déchiffrement. Analyse d'unités : bits et octets pour les tailles.

**Source.** [Exo7, *Cryptographie*](https://exo7.emath.fr/cours/ch_crypto.pdf)
:::

## Exercice 4 — RSA : chiffrer et déchiffrer un message

**Difficulté : 3/5**

Avec les clés de l'exercice 3, chiffrer le message $m = 65$ avec la clé publique ($c = m^e \bmod n$), puis déchiffrer avec la clé privée ($c^d \bmod n$). Le résultat est-il égal à $m$ ? Pourquoi dit-on que seul le détenteur de $d$ peut lire ?

**Solution**

```python run
p, q = 61, 53
n = p * q
e, d = 17, 2753

m = 65
c = pow(m, e, n)
print("message clair m =", m, "→ chiffré c = m^e mod n =", c)
print("déchiffré c^d mod n =", pow(c, d, n), "; identique à m ?",
      pow(c, d, n) == m)
```

$c = 2790$ et le déchiffrement rend 65 = $m$ ✓. Sans $d$ (la clé privée), retrouver $m$ depuis $c = m^e \bmod n$ demande en pratique de factoriser $n = pq$, ce qui est infaisable pour de grands nombres premiers.

::: demonstration Seul d déchiffre
**Données.** $c = m^e \bmod n$ avec $n = pq$ public, $p, q$ secrets.

**On cherche.** Pourquoi retrouver $m$ sans $d$ est infaisable.

**Raisonnement.** Démonstration directe.
**Étape 1.** Connaissant $e$ et $n$, trouver $d$ est aussi difficile que factoriser $n$.
**Étape 2.** Factoriser un produit de deux grands premiers (1024 bits chacun en production) dépasse les capacités de calcul actuelles.

**Conclusion.** La confidentialité repose sur la difficulté de la factorisation. Analyse d'unités : sans unité.

**Source.** [Exo7, *Cryptographie*](https://exo7.emath.fr/cours/ch_crypto.pdf)
:::

## Exercice 5 — Certificat : validité en secondes

**Difficulté : 4/5**

Le certificat du serveur de la cellule est émis le 2026-12-02 pour 365 jours. Calculer sa date d'expiration et sa validité en secondes ($1\,\text{j} = 86\,400\,\text{s}$), avec le module `datetime`. Un certificat expiré est-il encore fiable ? Que fait le navigateur ?

**Solution**

```python run
from datetime import date, timedelta

delai_jours = 365
d0 = date(2026, 12, 2)
print("certificat émis le", d0, "; expire le",
      d0 + timedelta(days=delai_jours))
print("validité :", delai_jours, "jours =", delai_jours * 86400, "s")
```

Expiration le 2027-12-02 ; validité $365 \times 86\,400 = 31\,536\,000\,\text{s}$. Un certificat expiré n'est plus fiable : le navigateur affiche un avertissement (cadenas barré) et bloque la connexion par défaut.

::: demonstration Validité d'un certificat
**Données.** Une date d'émission et une durée en jours $J$.

**On cherche.** La durée en secondes.

**Raisonnement.** Démonstration directe.
**Étape 1.** $1\,\text{j} = 24\,\text{h} = 24 \times 3600\,\text{s} = 86\,400\,\text{s}$.
**Étape 2.** La validité vaut $J \times 86\,400\,\text{s}$.

**Conclusion.** 365 jours = 31 536 000 s ; au-delà, le certificat est périmé. Analyse d'unités : secondes.

**Source.** [Exo7, *Cryptographie*](https://exo7.emath.fr/cours/ch_crypto.pdf)
:::

## Exercice 6 — Taille de clé et temps de transfert en SI

**Difficulté : 4/5**

Convertir une clé RSA de 2048 bits en octets puis en ko (1 ko = 1000 o). L'export de l'automate M221 fait 400 000 o ; le réseau de l'atelier débite 100 Mbit/s. Convertir le débit en bit/s, calculer le temps de transfert en secondes, puis l'énergie consommée par l'automate (5 W) pendant ce temps. Vérifier l'homogénéité.

**Solution**

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

bits = 2048
taille_cle_o = bits // 8
print("clé :", bits, "bits =", taille_cle_o, "o =", fr(taille_cle_o / 1000, 3),
      "ko")

taille_o = 400000
debit_bit_s = 100 * 1000 * 1000
t_s = taille_o * 8 / debit_bit_s
print("export de", taille_o, "o a", debit_bit_s, "bit/s : t =", fr(t_s, 3),
      "s")
print("énergie automate 5 W :", fr(5.0 * t_s, 3), "J")
print("vérification :", round(t_s * debit_bit_s / 8), "o =", taille_o, "?",
      round(t_s * debit_bit_s / 8) == taille_o)
```

Clé : 2048 bits = 256 o = 0,256 ko. Transfert : $t = 8 \times 400\,000 / 10^8 = 0{,}032\,\text{s}$ ; énergie : $5 \times 0{,}032 = 0{,}16\,\text{J}$. Homogénéité : bit ÷ bit/s = s ✓, W × s = J ✓.

::: demonstration Conversion débit et temps
**Données.** $T_f = 400\,000\,\text{o}$, $D = 100\,\text{Mbit}/\text{s}$.

**On cherche.** $t$ en s et $E$ en J.

**Raisonnement.** Démonstration directe.
**Étape 1.** $100\,\text{Mbit}/\text{s} = 10^8\,\text{bit}/\text{s}$ (préfixe décimal du réseau, pas 1024).
**Étape 2.** $t = 8 T_f / D = 0{,}032\,\text{s}$ ; $E = P \times t = 0{,}16\,\text{J}$.

**Conclusion.** Conversion faite avant le calcul, en unités SI (s, J) et informatiques cohérentes (bit, o). Analyse d'unités : o, bit/s, s, J, W.

**Source.** [Exo7, *Cryptographie*](https://exo7.emath.fr/cours/ch_crypto.pdf)
:::

## Exercice 7 — Session TLS complète de la cellule de palettisation (exercice pivot : sécurisation)

**Difficulté : 5/5**

Le poste de supervision de la cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) ouvre une session HTTPS avec la passerelle de l'automate. On veut simuler le handshake TLS complet : certificat, nonce, clé de session échangée en RSA, session chiffrée en symétrique, empreinte du message, puis le transfert de l'export en SI.

![Cellule sécurisée : le poste de supervision échange en HTTPS (cadenas) avec la passerelle, reliée à l'automate M221 ; l'AC de l'atelier signe le certificat (365 jours = 31 536 000 s) ; clé RSA 2048 bits = 256 o = 0,256 ko ; export de 400 000 o à 100 Mbit/s donc t = 0,032 s et E = 5 W × 0,032 s = 0,16 J ; vérifications SI en bas](img/05-pivot-cellule.svg)

1. Générer les clés RSA (petits nombres), chiffrer une clé de session avec la clé publique, la déchiffrer avec la clé privée, et vérifier.
2. Chiffrer un message de défaut en symétrique (XOR) avec la clé de session, le déchiffrer, et calculer l'empreinte du message clair et d'une version modifiée.
3. Convertir en SI : validité du certificat en secondes, temps de transfert de l'export de 400 000 o à 100 Mbit/s, énergie de l'automate (5 W).

**Rappel.** En [1re](../informatique-premiere/09-reseaux-routage-protocoles.md), TCP et HTTP transportent les données **en clair** sur le réseau 192.168.10.0/24 de l'atelier ; TLS ajoute le chiffrement et l'authentification. La conversion SI (bit/s, s, J) suit la règle du [chapitre 3](03-diviser-regner-plus-courts-chemins.md) : convertir avant de calculer.

**Solution**

```python run
import random
from datetime import date, timedelta
random.seed(1)

def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

def xor_chiffrer(octets, cle):
    return bytes(b ^ cle[i % len(cle)] for i, b in enumerate(octets))

def empreinte(texte):
    h = 0
    for c in texte:
        h = (h ^ ord(c)) * 0x9E3779B97F4A7C15 % 2**64
        h ^= h >> 32
    return format(h, "016x")

# 1. handshake : cle de session echangee en RSA
p, q = 61, 53
n = p * q
e, d = 17, 2753
cle_session = random.randrange(2, n)
cle_chiffree = pow(cle_session, e, n)
print("clé session :", cle_session, "; chiffrée :", cle_chiffree,
      "; déchiffrée :", pow(cle_chiffree, d, n), "= ok ?",
      pow(cle_chiffree, d, n) == cle_session)

# 2. session chiffree en symetrique + empreintes
message = "défaut d2 grave".encode("utf-8")
cle_octets = cle_session.to_bytes(2, "big")
chiffre = xor_chiffrer(message, cle_octets)
print("déchiffré :", xor_chiffrer(chiffre, cle_octets).decode("utf-8"))
print("empreintes :", empreinte("défaut d2 grave"), "et modifié :",
      empreinte("défaut d2 grave!"))

# 3. SI : certificat, transfert, energie
d0 = date(2026, 12, 2)
print("certificat expire le", d0 + timedelta(days=365), "; validité",
      365 * 86400, "s")
taille_o = 400000
t_s = taille_o * 8 / 100_000_000
print("transfert : t =", fr(t_s, 3), "s ; E = 5 W x t =", fr(5.0 * t_s, 3),
      "J")
```

1. Clé de session 2333 chiffrée en 1750, déchiffrée en 2333 ✓ (RSA).
2. Session déchiffrée à l'identique ✓ ; empreintes différentes pour le message modifié ✓.
3. Certificat : expire le 2027-12-02, validité 31 536 000 s ; transfert : $t = 0{,}032\,\text{s}$, $E = 0{,}16\,\text{J}$ ✓ (homogène : bit ÷ bit/s = s, W × s = J).

::: demonstration Session TLS complète
**Données.** Paire RSA (petits nombres), clé de session, message de défaut, export de 400 000 o à 100 Mbit/s, automate 5 W.

**On cherche.** Le déroulement sécurisé complet.

**Raisonnement.** Démonstration directe.
**Étape 1.** Le serveur présente son certificat (signé par l'AC, valable 365 j = 31 536 000 s) : authenticité.
**Étape 2.** Le client envoie une clé de session chiffrée avec la clé publique RSA : seul le serveur la déchiffre — confidentialité de la clé.
**Étape 3.** La session est chiffrée en symétrique (rapide) ; l'empreinte détecte toute modification — intégrité.
**Étape 4.** L'export de 400 000 o passe en $t = 8 T_f / D = 0{,}032\,\text{s}$, soit $E = 0{,}16\,\text{J}$.

**Conclusion.** Échange authentifié, confidentiel et intègre, avec grandeurs SI homogènes. Analyse d'unités : o, bit/s, s, J, sans unité pour RSA.

**Source.** [Exo7, *Cryptographie*](https://exo7.emath.fr/cours/ch_crypto.pdf)
:::

**Certificat pour authentifier, RSA pour échanger la clé, symétrique pour la session, empreinte pour l'intégrité, SI pour mesurer : la cellule de palettisation échange en toute sécurité.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de clés utilise un chiffrement symétrique ?
2. Avec quelle clé chiffre-t-on un message pour un serveur ?
3. Peut-on retrouver un message à partir de son empreinte ?
4. À quoi sert un certificat ?
5. Pourquoi HTTPS utilise-t-il deux sortes de chiffrement ?

**Solution**

1. Une seule, partagée. À revoir : [Chiffrement symétrique : une seule clé partagée](#chiffrement-symetrique-une-seule-cle-partagee).
2. Avec la clé publique du serveur. À revoir : [Chiffrement asymétrique : clé publique, clé privée](#chiffrement-asymetrique-cle-publique-cle-privee).
3. Non, le calcul est à sens unique. À revoir : [L'empreinte (fonction de hachage)](#l-empreinte-fonction-de-hachage).
4. À prouver qu'une clé publique appartient bien au serveur. À revoir : [Empreinte, signature et certificat](#empreinte-signature-et-certificat).
5. L'asymétrique installe la clé, le symétrique chiffre vite la suite. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- **Symétrique** (AES, clé partagée, rapide) : $\boldsymbol{c = m \oplus k}$ et $\boldsymbol{m = c \oplus k}$
- **Asymétrique** (RSA) : $\boldsymbol{c = m^e \bmod n}$, $\boldsymbol{m = c^d \bmod n}$, avec $\boldsymbol{ed \equiv 1 \pmod{\varphi(n)}}$, $\boldsymbol{n = pq}$
- **Hachage** : empreinte à sens unique, $\boldsymbol{h = H(m)}$ (256 bits), détecte toute modification.
- **Certificat** X.509 signé par une autorité de certification : $\boldsymbol{T_{\text{validité}} = J \times 86\,400\,\text{s}}$
- **TLS/HTTPS** : handshake (certificat + clé de session en RSA) puis session chiffrée en symétrique.
- **Mot de passe** : $\boldsymbol{E = L\,\log_2 N}$ bits s'il est tiré au hasard ; le serveur en garde une empreinte lente et salée.
- Image mentale : la clé publique est un cadenas ouvert que l'on distribue à tous ; seule la clé privée peut rouvrir le cadenas fermé.
- En atelier GMP : échanges HTTPS entre le poste de supervision et la passerelle de l'automate M221 ; clé 2048 bits = 256 o. Export de 400 000 o en 0,032 s à 100 Mbit/s, soit 0,16 J pour l'automate de 5 W.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Chiffrer vite avec une clé partagée | symétrique, $c = m \oplus k$ | Exercice 1 |
| Détecter une modification | empreinte $h = H(m)$ | Exercice 2 |
| Échanger une clé en public | RSA, $c = m^e \bmod n$ | Exercices 3-4 |
| Authentifier un serveur | certificat X.509 + AC, validité en s | Exercice 5 |
| Estimer un mot de passe | $E = L\,\log_2 N$ bits, tiré au hasard | Force d'un mot de passe |
| Convertir tailles et débits | $b/8$ o, $t = 8T_f/D$ s, $E = P \times t$ J | Exercice 6, SI |
| Sécuriser toute une session | TLS/HTTPS complet | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : chiffrement symétrique, asymétrique et HTTPS.
- [Exo7, *Cryptographie*](https://exo7.emath.fr/cours/ch_crypto.pdf) : chiffrement RSA et sa preuve.
- [CNIL, recommandation sur les mots de passe](https://www.cnil.fr/fr/mots-de-passe-une-nouvelle-recommandation-pour-maitriser-sa-securite) : longueur et conservation.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 8446, *le protocole TLS 1.3*, en anglais](https://www.rfc-editor.org/rfc/rfc8446) : déroulement d'une connexion TLS 1.3.
- [National Institute of Standards and Technology, *Secure Hash Standard*, FIPS 180-4, en anglais](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.180-4.pdf) : fonctions de hachage.
- [Fondation Python, module *hashlib*, en français](https://docs.python.org/fr/3/library/hashlib.html) : calcul d'empreintes en Python.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — chiffrement symétrique et asymétrique, terminale NSI](https://www.youtube.com/results?search_query=chiffrement+symetrique+asymetrique+RSA+NSI+terminale+cours)
- [YouTube — protocole TLS/HTTPS, certificats, handshake expliqués](https://www.youtube.com/results?search_query=protocole+TLS+HTTPS+certificat+handshake+explication+cours)
- [YouTube — fonction de hachage SHA-256, signature électronique](https://www.youtube.com/results?search_query=fonction+hachage+SHA+signature+electronique+explication+cours)
