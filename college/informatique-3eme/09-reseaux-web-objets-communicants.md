---
id: Timmy-NSI-3EM-RES-009
titre: Réseaux, Web et objets communicants
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, réseau, LAN, IP, adresse IPv4, masque, client-serveur, HTTP, URL, Web, IoT, Wi-Fi]
ordre: 9
resume: Les objets de la cellule de palettisation communiquent sur un réseau local (LAN) : chaque machine a une adresse IP (ex. 192.168.1.20) et un masque de sous-réseau. Le Web fonctionne en client-serveur : un navigateur demande une page à un serveur via HTTP, identifiée par son URL. Les objets connectés (IoT) envoient leurs mesures sur le réseau (Wi-Fi, Ethernet). Les débits se mesurent en bit/s.
---

> **Fil rouge 5 (logique) et 2 (grandeurs)** · **Aboutissement du fil numérique 3e** · **Vient de** : [binaire et octet](01-binaire-octet-conversions.md) (tailles, débits), [encodage](02-encodage-texte-images-sons.md), [objets programmables](08-objets-programmables-capteurs-actionneurs.md) · **Sert à** : SNT 2de (réseaux, adressage IP, TCP, débit) → NSI lycée (OSI, routage, protocoles, sécurisation) · [objets communicants et IoT](../technologie-3eme/08-objets-communicants-iot.md) (technologie)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · circulation de l'information dans un réseau informatique : réseau local, adresse IP, routeur, serveur, débit

# Ce que la notion représente

## Un réseau relie les machines

La cellule de palettisation est un **réseau local (LAN)** : l'automate M221, l'IHM (écran tactile), les capteurs connectés et l'ordinateur de supervision sont reliés par des câbles Ethernet (ou Wi-Fi). Pour communiquer, chaque machine a une **adresse IP**, comme une adresse postale : par exemple `192.168.1.20`. Une adresse IPv4 = **4 octets** (chapitre 1), écrits en décimal séparés par des points.

::: facile
Un **réseau local (LAN)** relie les machines d'un même site.
Chaque machine a une **adresse** sur ce réseau.
Elle s'écrit avec 4 nombres de 0 à 255.
:::

## Le masque de sous-réseau

Le **masque** dit quelle partie de l'adresse désigne le réseau et quelle partie désigne la machine. Le masque `255.255.255.0` signifie : les 3 premiers octets = le réseau (192.168.1), le dernier = la machine (.20). Deux machines du même réseau (même 3 premiers octets) communiquent directement.

## Client-serveur et le Web

Sur le Web, ton navigateur est le **client** : il **demande** une page à un **serveur** via le protocole **HTTP**. La page est identifiée par son **URL** : `https://www.exemple.fr/page` — `https` = protocole sécurisé, `www.exemple.fr` = nom du serveur (traduit en adresse IP par le DNS), `/page` = la ressource demandée. Le serveur **répond** en envoyant la page (texte, images…).

```mermaid
flowchart LR
    C["Client (navigateur)<br/>demande : GET /page (HTTP)"] -->|"requête"| S["Serveur Web<br/>répond : la page HTML + images"]
    S -->|"réponse"| C
```

## Les objets connectés (IoT)

Un objet connecté (IoT) embarque un capteur, un petit processeur et une liaison réseau (Wi-Fi, Bluetooth, LoRa) : il envoie ses mesures vers un serveur. Dans la cellule, l'IHM affiche la pression du compresseur (6 bar) envoyée par un capteur connecté. Le [chapitre 8 de la technologie](../technologie-3eme/08-objets-communicants-iot.md) détaille ces objets.

## Le débit

Le **débit** d'une liaison est la quantité de bits transmise par seconde : unité **bit/s** (souvent Mbit/s). Taille en bits ÷ débit en bit/s = temps de transfert (chapitre 1). Exemple : envoyer un relevé de 500 ko à 100 kbit/s prend environ 41 s.

::: facile
**Débit** = bits envoyés par seconde (bit/s, Mbit/s).
Temps de transfert = taille en bits ÷ débit en bit/s.
:::

> **À retenir** : LAN + adresses IP + masque ; Web = client HTTP → serveur (URL) ; IoT = objets qui envoient leurs mesures ; débit en bit/s.

# Les formules

## Adressage et débit

- Adresse IPv4 : 4 octets, chacun de 0 à 255 ($2^8 = 256$ valeurs, chapitre 1). Nombre d'adresses possibles : $2^{32} \approx 4{,}3 \times 10^9$.
- Partie réseau / partie machine : donnée par le **masque** (ex. 255.255.255.0 → 24 bits réseau, 8 bits machines, soit $2^8 - 2 = 254$ machines utiles).
- Temps de transfert : $t = \dfrac{T_{bit}}{D}$ avec $T_{bit}$ = taille en bits (octets × 8) et $D$ le débit en bit/s.

**Ce que cela représente.**

- **Données.** L'IHM de la cellule (192.168.1.30) envoie un écran de 800 × 600 px en RGB compressé (facteur 10) à la supervision sur le LAN à 100 Mbit/s.
- **Méthode.** Taille non compressée : $800 \times 600 \times 3 = 1\,440\,000\,o$ ; compressée : 144 000 o = 1 152 000 bits. Débit : $100\,Mbit/s = 10^8\,bit/s$.
- **Résultat.** $t = \dfrac{1\,152\,000}{10^8} = 0{,}0115\,s \approx 12\,ms$.
- **Interprétation.** Sur un LAN rapide, l'écran est transmis en quelques millisecondes — d'où la fluidité de l'IHM.

| Élément | Signification | Exemple |
|---|---|---|
| Adresse IP | « adresse postale » de la machine | 192.168.1.20 |
| Masque | sépare réseau / machine | 255.255.255.0 |
| URL | adresse d'une ressource Web | https://eduscol.education.gouv.fr/4362 |
| HTTP(S) | protocole du Web (sécurisé) | requête GET |
| Débit | bits par seconde | 100 Mbit/s (LAN), 8 Mbit/s (Wi-Fi ancien) |

## Le regard du Système international

- Unités : bit et octet (chapitre 1 : 1 o = 8 bit ; préfixes binaires 1 ko = 1024 o) ; débit en **bit/s** (le SI n'a pas d'unité de débit d'information ; la seconde, s, est l'unité SI de base, BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Conversions avant le calcul : $100\,Mbit/s = 10^8\,bit/s$ (ici M = 10⁶, préfixe SI des débits) ; taille en bits = taille en o × 8.
- Le Wi-Fi de la cellule : fréquence 2,4 GHz = $2{,}4\times 10^9\,Hz$ (onde électromagnétique, [physique ch. 6](../physique-chimie-3eme/06-ondes-signaux-lumiere.md)).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Octet, bits (ch. 1)"] --> D["Débits en bit/s,<br/>temps de transfert"]
    E["Encodage (ch. 2)"] --> W["Pages Web : HTML, images"]
    O["Objets programmables (ch. 8)"] --> I["IoT : capteurs connectés,<br/>IHM de la cellule"]
    D --> R["LAN de la cellule :<br/>IP, masque, switch"]
    I --> R
    R --> L["2de SNT : OSI, TCP/IP<br/>NSI lycée : routage, protocoles"]
```

Ce chapitre ferme le fil numérique de la 3e : après coder (ch. 1-2), programmer (ch. 3-5), traiter des données (ch. 6-7) et commander des objets (ch. 8), voici comment ces objets **communiquent** — base du SNT en 2de et de NSI au lycée. Côté industriel, voir [objets communicants et IoT](../technologie-3eme/08-objets-communicants-iot.md).

# Exemple travaillé

**La supervision peut-elle suivre la cellule en temps réel ?** La cellule envoie toutes les secondes un relevé de 2 ko (états capteurs + pression). Le LAN de l'atelier offre 10 Mbit/s.

**Étape 1, taille en bits.** $2\,ko = 2048\,o = 16\,384\,bit$.

**Étape 2, temps d'envoi.** $t = \dfrac{16\,384}{10 \times 10^6} = 1{,}6384\times 10^{-3}\,s \approx 1{,}64\,ms$.

**Étape 3, taux d'occupation.** $\dfrac{1{,}6\,ms}{1000\,ms} \approx 0{,}16\,\%$ du débit : le réseau est largement suffisant.

```python run
T_o, D = 2 * 1024, 10e6
T_bit = T_o * 8
t = T_bit / D
print(f"2 ko = {T_bit} bits ; t = {t*1000:.2f} ms à 10 Mbit/s")
print(f"taux d'occupation : {t*100:.3f} % par seconde")
```

![1. Le relevé de 2 ko = 16 384 bits envoyé chaque seconde. 2. Le temps d'envoi 1,64 ms sur un débit de 10 Mbit/s : 0,164 % utilisé](img/reseaux-exemple-releve.svg)

**Sur le graphe.** Le panneau 2 montre que le relevé occupe 1,6 ms sur les 1000 ms de la seconde : le suivi temps réel est possible.

**Étape 4, interpréter.** Même 100 objets enverraient 160 ms/s : 16 % du débit. Au-delà, il faudrait augmenter le débit ou réduire la fréquence d'envoi.

# Pièges classiques

> **Piège 1** : confondre adresse IP et nom de machine. `192.168.1.20` est l'adresse ; « automate-m221 » est le nom (traduit par le DNS ou le fichier hosts) **Détection :** l'adresse IP = 4 nombres de 0 à 255.

> **Piège 2** : oublier le × 8. Un débit de 10 Mbit/s et un fichier de 2 ko : $t = 2048/10^7$ oublie les bits → faux de 8× **Détection :** taille en o → × 8 → bits, puis diviser par le débit en bit/s.

> **Piège 3** : confondre Mbit/s (débit, méga = 10⁶) et Mo/s (taille). Un débit de 10 Mbit/s = 1,25 Mo/s, pas 10 Mo/s **Détection :** Mbit/s → Mo/s : ÷ 8.

> **Piège 4** : croire que le masque ne sert à rien. Sans masque, la machine ne sait pas si l'autre est sur le même réseau (communication directe) ou ailleurs (passer par la passerelle) **Détection :** même 3 premiers octets + masque 255.255.255.0 = même réseau.

> **Piège 5** : confondre Web (HTTP, pages) et réseau local (automates). L'IHM de la cellule parle souvent un protocole industriel (Modbus) sur Ethernet, pas HTTP **Détection :** le Web = navigateur + URL + HTTP ; l'industrie = automates + protocoles dédiés.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Adresses IP (×1)

1. Combien de valeurs peut prendre un octet d'une adresse IP ? 2. Combien d'adresses IPv4 au total ? 3. 192.168.1.20 et 192.168.1.35 sont-elles sur le même réseau (masque 255.255.255.0) ?

**Solution**

1. $2^8 = 256$ valeurs (0 à 255).
2. $2^{32} = 4\,294\,967\,296 \approx 4{,}3 \times 10^9$.
3. Oui : mêmes 3 premiers octets (192.168.1), masque 255.255.255.0 → même réseau.

::: demonstration

**Données.** Adresse IPv4 = 4 octets ; masque 255.255.255.0.

**On cherche.** Le nombre d'adresses et la condition de même réseau.

**Raisonnement.** Chaque octet = 8 bits → 256 valeurs ; 4 octets → $256^4 = 2^{32}$ adresses. Le masque 255.255.255.0 garde 24 bits pour le réseau : même réseau ⇔ mêmes 24 premiers bits (les 3 premiers octets) ✓.

**Conclusion.** $2^{32}$ adresses ; même réseau si 3 premiers octets identiques ✓.

:::

```python run
print("valeurs par octet :", 2**8)
print("adresses IPv4 :", 2**32, f"= {2**32:.2e}")
print("même réseau ?", "192.168.1.20".rsplit(".", 1)[0] == "192.168.1.35".rsplit(".", 1)[0])
```

## Exercice 2 — Temps de transfert (×2)

Un relevé de 500 ko est envoyé à 100 kbit/s. Calculer le temps (chapitre 1 : 1 ko = 1024 o ; conversion o → bit avant).

**Solution.** $500\,ko = 512\,000\,o = 4\,096\,000\,bit$. $100\,kbit/s = 10^5\,bit/s$. $t = \frac{4\,096\,000}{10^5} = 40{,}96\,s$.

::: demonstration

**Données.** T en ko, D en kbit/s.

**On cherche.** t.

**Raisonnement.** $T_{bit} = T \times 1024 \times 8$ ; $t = \dfrac{T_{bit}}{D}$.

**Conclusion.** $t = \dfrac{8192\,T}{D}$ (T en ko, D en bit/s) ✓.

:::

```python run
T_ko, D = 500, 100_000
T_bit = T_ko * 1024 * 8
print(f"{T_ko} ko = {T_bit} bit ; t = {T_bit/D:.2f} s à {D} bit/s")
```

## Exercice 3 — Débit utile (×3)

Une page Web avec ses images pèse 3 Mo. La liaison Wi-Fi de l'atelier offre 54 Mbit/s. Temps de chargement ? Et en Mo/s ?

**Solution.** $3\,Mo = 3 \times 1024 \times 1024 = 3\,145\,728\,o = 25\,165\,824\,bit$. Débit = $54 \times 10^6\,bit/s = 6{,}75\,Mo/s$. $t = \frac{25\,165\,824}{54\times 10^6} \approx 0{,}47\,s$.

::: demonstration

**Données.** T en Mo, D en Mbit/s.

**On cherche.** t et le débit en Mo/s.

**Raisonnement.** $D_{Mio/s} = \dfrac{D_{bit/s}}{8 \times 1024 \times 1024}$ (54 Mbit/s = 6,44 Mio/s) ; $t = \dfrac{T_{Mo}}{D_{Mio/s}}$.

**Conclusion.** 54 Mbit/s = 6,44 Mio/s (binaire) ; t ≈ 0,47 s ✓.

:::

```python run
T_Mo, D = 3, 54e6
D_Mo_s = D / (8 * 1024 * 1024)
t = T_Mo / D_Mo_s
print(f"54 Mbit/s = {D_Mo_s:.2f} Mo/s ; t = {T_Mo}/{D_Mo_s:.2f} = {t:.2f} s")
```

![1. La page de 3 Mo = 25 165 824 bits. 2. À 54 Mbit/s (6,44 Mio/s), chargement en ≈ 0,47 s](img/reseaux-ex3-page.svg)

**Sur le graphe.** Le panneau 1 convertit Mo → bit ; le panneau 2 divise par le débit.

## Exercice 4 — Réseau de la cellule de palettisation (×4, exercice pivot : objets connectés)

La cellule comporte : l'automate M221 (192.168.1.10), l'IHM (192.168.1.20), un capteur de pression connecté (192.168.1.30), la supervision (192.168.1.1). Masque : 255.255.255.0. Le capteur envoie sa mesure (50 o) toutes les 100 ms.

1. Toutes ces machines sont-elles sur le même réseau ?
2. Quel débit minimal faut-il pour transmettre les mesures du capteur ?
3. Combien de machines au maximum sur ce réseau (masque 255.255.255.0) ?

**Solution.**

1. Oui : toutes en 192.168.1.x, masque /24.
2. Taille par seconde : 50 o × 10 = 500 o/s = 4000 bit/s = 4 kbit/s. Il faut au moins **4 kbit/s** (en pratique le LAN fait 10–100 Mbit/s).
3. 8 bits pour les machines : $2^8 = 256$ adresses, moins 2 réservées (adresse réseau .0 et diffusion .255) = **254 machines**.

::: demonstration

**Données.** 4 machines en 192.168.1.x, masque /24, mesure de 50 o toutes les 100 ms.

**On cherche.** Le débit minimal et la capacité du réseau.

**Raisonnement.** Débit = taille × fréquence = $50 \times 8 \times \frac{1}{0{,}1} = 4000\,bit/s$. Machines : $2^8 - 2 = 254$ ✓.

**Conclusion.** Même réseau ✓ ; débit minimal 4 kbit/s ; 254 machines max ✓.

:::

```python run
mesure_o, periode_s = 50, 0.1
debit = mesure_o * 8 / periode_s
print(f"débit minimal = {mesure_o} o × 8 / {periode_s} s = {debit:.0f} bit/s = {debit/1000} kbit/s")
print("machines max sur /24 :", 2**8 - 2)
```

![Le LAN de la cellule : 192.168.1.1 (supervision), .10 (M221), .20 (IHM), .30 (capteur), reliés à un switch, masque 255.255.255.0](img/reseaux-ex4-cellule.svg)

**Sur le graphe.** Les 4 adresses en 192.168.1.x sont reliées au switch : même réseau local.

## Exercice 5 — Bilan de bande passante en lettres (×5, synthèse)

$n$ objets connectés envoient chacun une mesure de $m$ octets toutes les $T$ secondes. Le LAN offre un débit $D$ bit/s.

1. Exprimer le débit total utilisé $d$ en bit/s en fonction de $n$, $m$, $T$. Quelle unité ?
2. Condition pour que le réseau ne soit pas saturé.
3. Application : n = 50 capteurs, m = 20 o, T = 1 s, D = 10 Mbit/s. Le réseau tient-il ? Quelle fréquence max d'envoi pour rester sous 50 % du débit ?

**Solution.**

1. $d = n \times m \times 8 \div T$ (bit/s).
2. Il faut $d \leq D$ (ou $d < D$ pour garder de la marge).
3. $d = 50 \times 20 \times 8 / 1 = 8000\,bit/s = 8\,kbit/s \ll 10\,Mbit/s$ : oui, largement (0,08 %). Pour utiliser au plus 50 % : $d \leq 5\times 10^6$, donc $T \geq \frac{50 \times 20 \times 8}{5\times 10^6} = 1{,}6\times 10^{-3}\,s$ : fréquence max $\frac{1}{T} \leq 625$ envois/s.

::: demonstration

**Théorème.** Débit total : $d = \dfrac{8\,n\,m}{T}$ ; non-saturation : $d \leq D$.

**Démonstration.** Chaque objet envoie m octets = 8m bits toutes les T secondes, donc un débit de $\frac{8m}{T}$ bit/s. Avec n objets : $d = n \times \frac{8m}{T} = \frac{8nm}{T}$. La condition de non-saturation est $d \leq D$. **Analyse d'unités** : $\dfrac{o}{s} \times 8 = bit/s$ ✓.

:::

```python run
n, m, T, D = 50, 20, 1.0, 10e6
d = 8 * n * m / T
print(f"d = 8×{n}×{m}/{T} = {d:.0f} bit/s = {d/1000} kbit/s ({d/D*100:.3f} % de {D/1e6:.0f} Mbit/s)")
T_min = 8 * n * m / (0.5 * D)
print(f"pour ≤ 50 % du débit : T ≥ {T_min:.4f} s, soit fréquence ≤ {1/T_min:.0f} envois/s")
```

## Exercice 6 — Masque et nombre de machines (×3)

Le réseau de la cellule passe en masque 255.255.0.0 (préfixe /16).

1. Combien de bits restent pour les machines ? Combien de machines au maximum ?
2. 172.16.5.3 et 172.16.200.7 sont-elles sur le même réseau ?
3. Rappeler pourquoi on retire 2 adresses.

**Solution.**

1. Masque /16 : 16 bits pour le réseau, donc $32 - 16 = 16$ bits pour les machines : $2^{16} = 65\,536$ adresses, soit $65\,534$ machines (on retire l'adresse réseau et la diffusion).
2. Oui : mêmes 2 premiers octets (172.16).
3. L'adresse « tout à 0 » désigne le réseau, « tout à 1 » la diffusion (broadcast) : elles ne sont pas attribuables à une machine.

::: demonstration

**Données.** Masque /p (p bits réseau sur 32).

**On cherche.** Le nombre de machines.

**Raisonnement.** Bits machines = $32 - p$ ; adresses = $2^{32-p}$ ; machines utiles = $2^{32-p} - 2$.

**Conclusion.** /24 → $2^8 - 2 = 254$ ; /16 → $2^{16} - 2 = 65\,534$ ✓.

:::

```python run
for p in (24, 16):
    print(f"/{p} : bits machines = {32-p}, adresses = {2**(32-p)}, machines = {2**(32-p) - 2}")
```

## Exercice 7 — Bilan de bande passante, généralisation (×5, synthèse)

$n$ capteurs envoient chacun $m$ octets toutes les $T$ secondes sur un LAN à $D$ bit/s. On veut que le trafic des capteurs occupe au plus 10 % du débit.

1. Exprimer la condition sur $T$ en fonction de $n$, $m$, $D$. Quelle unité pour $T$ ?
2. Application : n = 100, m = 50 o, D = 100 Mbit/s. Calculer $T_{min}$ puis la fréquence maximale d'envoi.
3. Si chaque capteur envoie aussi une photo de 500 ko une fois par heure, quel débit moyen cela ajoute-t-il ?

**Solution.**

1. Débit des capteurs : $d = \dfrac{8\,n\,m}{T} \leq 0{,}10\,D$, donc $T \geq \dfrac{80\,n\,m}{D}$ (en secondes).
2. $T_{min} = \dfrac{80 \times 100 \times 50}{10^8} = \dfrac{400\,000}{10^8} = 4\times 10^{-3}\,s = 4\,ms$ ; fréquence max = 250 envois/s.
3. 100 capteurs × 500 ko/h = 50 000 ko/h = $50\,000 \times 1024 \times 8$ bits en 3600 s : $\dfrac{409\,600\,000}{3600} \approx 113\,778\,bit/s \approx 114\,kbit/s$, négligeable devant 100 Mbit/s.

::: demonstration

**Théorème.** Condition de non-saturation à 10 % : $T \geq \dfrac{80\,n\,m}{D}$ ; débit moyen des photos : $d_{photos} = \dfrac{8\,n\,m_{photo}}{3600}$.

**Démonstration.** $d = \dfrac{8nm}{T} \leq 0{,}1D$ donne $T \geq \dfrac{8nm}{0{,}1D} = \dfrac{80nm}{D}$. Les photos : chaque heure, n capteurs envoient $m_{photo}$ octets : débit moyen $= \dfrac{8\,n\,m_{photo}}{3600\,s}$. **Analyse d'unités** : $T$ en s, $d$ en bit/s ✓.

:::

```python run
n, m, D = 100, 50, 100e6
T_min = 80 * n * m / D
print(f"T_min = 80×{n}×{m}/{D:.0e} = {T_min*1000:.1f} ms ; fréquence max = {1/T_min:.0f} envois/s")
m_photo = 500 * 1024
d_photo = 8 * n * m_photo / 3600
print(f"photos : {d_photo:.0f} bit/s ≈ {d_photo/1000:.0f} kbit/s (négligeable)")
```

# Ce qu'il faut retenir

- **LAN** : réseau local ; chaque machine a une **adresse IPv4** (4 octets, ex. 192.168.1.20) et un **masque** (255.255.255.0 = réseau sur 3 octets, machines sur le 4ᵉ : 254 machines).
- **Web** : client (navigateur) → requête **HTTP** → serveur ; la ressource est une **URL** (`https://...`).
- **IoT** : objets connectés qui envoient leurs mesures (capteurs) vers un serveur.
- **Débit** : bit/s ; temps de transfert :
  - $\boldsymbol{t = \dfrac{T_{bit}}{D}}$ avec $T_{bit} = T_o \times 8$ (convertir avant !)
- $2^{32} \approx 4{,}3\times 10^9$ adresses IPv4.
- Image mentale : l'adresse IP = l'adresse postale, le masque = le code postal, le débit = la largeur de la route.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si deux machines communiquent | mêmes 3 premiers octets + masque /24 | Exercice 1 |
| Temps de transfert d'un fichier | $t = T_o \times 8 \div D$ | Exercice 2 |
| Débit en Mo/s | Mbit/s ÷ 8 | Exercice 3 |
| Capacité d'un réseau /24 | $2^8 - 2 = 254$ machines | Exercice 4 |
| Bilan de bande passante | $d = 8nm/T \leq D$ | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programmes de mathématiques et de technologie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [éduscol — SNT seconde (réseaux, adressage IP, TCP, débit)](https://eduscol.education.gouv.fr/5841/programmes-et-ressources-en-sciences-numeriques-et-technologie-voie-gt)
- [YouTube — adresse IP, masque de sous-réseau, collège](https://www.youtube.com/results?search_query=adresse+IP+masque+sous-r%C3%A9seau+expliqu%C3%A9+simplement)
- [YouTube — client-serveur, HTTP, URL, DNS](https://www.youtube.com/results?search_query=client+serveur+HTTP+URL+DNS+expliqu%C3%A9+cours)
- [Objets communicants et IoT (technologie 3e, ch. 8)](../technologie-3eme/08-objets-communicants-iot.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
