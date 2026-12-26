---
id: Timmy-INF-2DE-ICLI-001
titre: Internet — modèle client-serveur, DNS, URL, HTTP/HTTPS
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, SNT, internet, client-serveur, DNS, URL, HTTP, HTTPS]
ordre: 6
resume: Sur Internet, un client (navigateur) demande une page à un serveur. L'URL donne le protocole, le domaine et le chemin ; le DNS traduit le domaine en adresse IP ; HTTP échange requête et réponse (200 OK, 404…). HTTPS chiffre l'échange.
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs & mesures)** · **Vient de** : [réseaux : IP, TCP, débit](05-reseaux-adressage-ip-tcp-debit.md) · [objets communicants et IoT en 3e](../../college/technologie-3eme/08-objets-communicants-iot.md) · **Sert à** : [IHM web et objets connectés](09-ihm-web-objets-connectes-donnees-personnelles.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · parties « Nombres et calculs » et « Algorithmique et programmation » : proportionnalité, conversions, fonctions en Python

> **Au-delà du programme** · ce cours suit surtout l'enseignement de sciences numériques et technologie (SNT) de seconde, thèmes « Internet » et « Le Web ». Son programme est au BO spécial n° 1 du 22 janvier 2019.

**À la fin de ce cours, vous saurez :**

- découper une adresse web (exercice 1) ;
- interpréter un code de réponse HTTP (exercice 2) ;
- lire un nom de domaine de droite à gauche (exercice 3) ;
- calculer la durée de chargement d'une page (exercices 4 et 5) ;
- faire le bilan d'une session (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le modèle client-serveur

Sur Internet, tout échange oppose un **client** (votre navigateur) et un **serveur** (la machine qui héberge le site). Le client envoie une **requête**, le serveur renvoie une **réponse**. Plusieurs clients peuvent interroger le même serveur en même temps.

::: facile
Le client demande.
Le serveur répond.
Votre navigateur est un client.
Le site est rangé sur un serveur.
:::

## L'URL : protocole, domaine, chemin

Une **URL** comme `https://www.education.gouv.fr/accueil` se lit en trois parties : le **protocole** (`https`), le **domaine** (`www.education.gouv.fr`), le **chemin** de la ressource (`/accueil`). Le protocole `http` est en clair ; `https` chiffre les échanges (cadenas).

![Une URL découpée en trois parties : protocole https, domaine www.education.gouv.fr, chemin /accueil](img/06-url.svg)

::: facile
Une URL (adresse web, Uniform Resource Locator) = protocole + domaine + chemin.
`https` = HTTP (HyperText Transfer Protocol) **chiffré** (cadenas).
Le domaine se lit de droite à gauche : .fr, gouv.fr, education.gouv.fr, www.
:::

## Le DNS : l'annuaire d'Internet

Les machines s'appellent par des **adresses IP** (chapitre 5) ; les humains retiennent des **noms**. Le **DNS** (Domain Name System) traduit le nom en IP : `www.education.gouv.fr` → `203.0.113.10` (exemple de documentation). Le domaine a 4 niveaux (3 points).

::: facile
Chaque machine a une adresse en chiffres.
Les personnes retiennent mieux un nom.
Le DNS (système des noms de domaine) donne l'adresse à partir du nom.
:::

## HTTP : la requête et la réponse

**HTTP** échange des messages texte : le client envoie `GET /index.html HTTP/1.1`, le serveur répond `HTTP/1.1 200 OK` suivi de la page. Les **codes** : 200 (OK), 301 (redirection), 404 (page introuvable), 500 (erreur serveur).

![Échange HTTP : le client demande la page, le DNS traduit le domaine en IP (203·0·113·10), le serveur répond 200 OK ; codes 200, 301, 404, 500](img/06-echange-http.svg)

::: facile
Le navigateur envoie une demande.
Le serveur renvoie un code et la page.
200 veut dire : tout va bien.
404 veut dire : page introuvable.
:::

# Les formules

| Grandeur | Formule | Exemple | Unité |
|---|---|---|---|
| Nombre de requêtes d'une page | $1 + n_{scripts} + n_{images} + n_{css}$ | 1 + 3 + 12 = 16 | requêtes |
| Taille totale d'une page | $T = \sum T_i$ (Kio) | 48 + 360 + 2160 = 2568 Kio | Kio, o |
| Taille en bits | $n_{bits} = 8 \times 1024 \times T_{Kio}$ | 2568 Kio = 21 037 056 bits | bit |
| Durée de chargement | $t = n_{bits} / D$ | à 20 Mbit/s : 1,0518528 s ≈ 1,05 s | s |
| Débit moyen d'une session | $D = 8 \times T / t$ | 500 Mio en 2 h → 0,58 Mbit/s | bit/s |
| Énergie d'une session | $E = P \times t$ | 40 W × 7200 s = 288 000 J | J |

## Le regard du Système international

- Tailles en **octets** avec préfixes binaires : $1\,\text{Kio} = 1024\,\text{o}$. Débits en **bit/s** avec préfixes SI : $1\,\text{Mbit/s} = 10^6\,\text{bit/s}$ — **ne pas mélanger les deux bases** (piège 4).
- **Temps** : $1\,\text{h} = 3600\,\text{s}$, $1\,\text{min} = 60\,\text{s}$. **Énergie** : $1\,\text{J} = 1\,\text{W·s}$, $1\,\text{kWh} = 3{,}6\,\text{MJ}$, $1\,\text{Wh} = 3600\,\text{J}$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $t = n_{bits}/D$ | bit / (bit/s) | s ✓ |
| $D = 8T/t$ | (o × 8) / s | bit/s ✓ |
| $E = P\,t$ | W × s | J ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Réseaux : IP, TCP, débit (ch. 5)"] --> B["Internet : client-serveur,<br/>DNS, URL, HTTP (ch. 6)"]
    B --> C["IHM web : les pages HTML<br/>servies (ch. 9)"]
    B --> D["Objets connectés :<br/>requêtes HTTP (ch. 9)"]
```

Le chapitre 5 donnait l'adressage IP et les paquets TCP. Ce chapitre monte d'un cran : le DNS résout les noms en IP, et HTTP échange des requêtes/réponses **par-dessus** TCP/IP. Les objets connectés du chapitre 9 utiliseront ces mêmes requêtes.

# Exemple travaillé

**Charger une page web.** Une page comprend 1 fichier HTML de 48 Kio, 3 scripts JS de 120 Kio chacun et 12 images de 180 Kio chacune. La liaison offre $20\,\text{Mbit/s}$. Calculer le nombre de requêtes, la taille totale et le temps de chargement.

**Étape 1, les requêtes.** Chaque ressource = 1 requête HTTP : $1 + 3 + 12 = 16$ requêtes.

**Étape 2, la taille totale.** $48 + 3 \times 120 + 12 \times 180 = 48 + 360 + 2160 = 2568\,\text{Kio}$.

**Étape 3, en octets puis en bits.** $2568 \times 1024 = 2629632\,\text{o}$ (Kio binaire, 1024) ; $n_{bits} = 2629632 \times 8 = 21037056\,\text{bits}$. Chemin 2 : $2568 \times 8192 = 21037056$ ✓ (8192 = 1024 × 8).

**Étape 4, la durée.** $D = 20\,\text{Mbit/s} = 2 \times 10^7\,\text{bit/s}$ (préfixe SI) :

$$t = \frac{21037056}{2 \times 10^7} = 1{,}0518528\,\text{s} \approx 1{,}05\,\text{s}$$

**Étape 5, interpréter.** Le graphe trace la durée selon le nombre d'images.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
html_ko = 48
scripts_ko = 3 * 120
images_ko = 12 * 180
total_ko = html_ko + scripts_ko + images_ko
bits = total_ko * 1024 * 8
t = bits / (20 * 10 ** 6)
print("page : 1 HTML + 3 scripts + 12 images =", 1 + 3 + 12, "requêtes HTTP")
print("total =", total_ko, "ko =", total_ko * 1024, "o =", bits, "bits")
print("à 20 Mbit/s : t =", fr(t, 7), "s ≈", fr(t, 2), "s")
```

![Temps de chargement à 20 Mbit/s selon le nombre d'images k : 12 images -> 1,05 s](img/06-graphe-page.svg)

**Sur le graphe.**

- **Droite.** À débit fixe, le temps est proportionnel à la taille totale (qui croît de 180 Kio par image).
- **Lecture.** À $k = 12$ images, on lit $t \approx 1{,}05\,\text{s}$.
- **Interprétation.** Une page lourde en images prend plus de temps : chaque image est une requête et des octets de plus.

# Pièges classiques

> **Piège classique** : confondre protocole et domaine. Dans `https://...`, `https` est le **protocole**, pas le site. **Détection** : la partie avant `://`.

> **Piège n°2** : croire que le DNS « est » Internet. Le DNS est un **annuaire** (nom → IP) ; sans lui, il faudrait retenir les IP. **Détection** : DNS = traduction, pas transport.

> **Piège n°3** : lire 404 comme un succès. 200 = OK ; 404 = page **introuvable** ; 301 = redirection ; 500 = erreur serveur. **Détection** : lire le code à 3 chiffres.

> **Piège n°4** : mélanger Kio (1024) et Mbit/s (10⁶). La taille se convertit avec 1024 (binaire), le débit avec $10^6$ (SI). **Détection** : Kio = 1024 o ; Mbit/s = $10^6$ bit/s.

> **Piège n°5** : croire que HTTPS accélère. HTTPS **chiffre** (sécurité), au prix d'un léger surcoût de calcul. **Détection** : le cadenas = chiffré, pas plus rapide. Il ne dit pas non plus si le site est honnête.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Décomposer une URL

Donnez le protocole, le domaine et le chemin de `https://www.education.gouv.fr/accueil`.

**Solution.** Protocole `https` ; domaine `www.education.gouv.fr` ; chemin `/accueil`.

```python run
u = "https://www.education.gouv.fr/accueil"
protocole, reste = u.split("://", 1)
domaine, _, chemin = reste.partition("/")
print("protocole :", protocole, "; domaine :", domaine, "; chemin :",
      "/" + chemin)
```

::: demonstration
**Données.** Une URL $p :// d / c$.

**On cherche.** Ses trois parties.

**Raisonnement.** Démonstration directe : L'URL se découpe sur `://` (protocole) puis sur le premier `/` après le domaine (chemin).

**Conclusion.** $p$, $d$, $c$. Analyse d'unités : sans unité.
:::

## Exercice 2 (×2) — Les codes HTTP

Que signifient les codes 200, 301, 404, 500 ?

**Solution.** 200 = OK (page envoyée) ; 301 = déplacé définitivement (redirection) ; 404 = introuvable ; 500 = erreur interne du serveur.

```python run
codes = {200: "OK", 301: "déplacé (redirection)", 404: "introuvable",
         500: "erreur serveur"}
for c, m in codes.items():
    print(c, "->", m)
```

::: demonstration
**Données.** Un code HTTP à 3 chiffres $c$.

**On cherche.** Sa signification.

**Raisonnement.** Démonstration directe : la première centaine classe la réponse : 2 = succès, 3 = redirection, 4 = erreur client, 5 = erreur serveur.

**Conclusion.** 2xx OK, 3xx redirection, 4xx/5xx erreur. Analyse d'unités : sans unité.
:::

## Exercice 3 (×2) — La hiérarchie du DNS

Combien de niveaux (de points) dans `www.education.gouv.fr` ? Citez-les de droite à gauche.

**Solution.** 3 points → 4 niveaux : `fr`, `gouv.fr`, `education.gouv.fr`, `www`. Le DNS les résout de droite à gauche (TLD d'abord).

```python run
domaine = "www.education.gouv.fr"
print(domaine, "a", domaine.count("."),
      "points -> 4 niveaux : fr, gouv.fr, education.gouv.fr, www")
```

::: demonstration
**Données.** Un nom de domaine $d = l_1 . l_2 . \dots . l_n$.

**On cherche.** Son nombre de niveaux.

**Raisonnement.** Démonstration directe : chaque point sépare un niveau ; le TLD (dernier) est la racine.

**Conclusion.** $n$ niveaux = $n-1$ points. Analyse d'unités : sans unité.
:::

## Exercice 4 (×3) — Refaire le calcul de l'exemple

La page de l'exemple (16 requêtes, 2568 Kio) est chargée à $20\,\text{Mbit/s}$. Retrouver $t$.

**Solution.** $t = 2568 \times 1024 \times 8 / (2 \times 10^7) = 1{,}0518528\,\text{s} \approx 1{,}05\,\text{s}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
total_ko = 48 + 3 * 120 + 12 * 180
t = total_ko * 1024 * 8 / (20 * 10 ** 6)
print("16 requêtes ;", total_ko, "ko ; t =", fr(t, 7), "s ≈", fr(t, 2),
      "s à 20 Mbit/s")
```

::: demonstration
**Données.** Taille totale $T_{Kio}$ (Kio), débit $D$ (bit/s).

**On cherche.** $t$.

**Raisonnement.** Démonstration directe : $n_{bits} = 8 \times 1024 \times T_{Kio}$ ; $t = n_{bits}/D$.

**Conclusion.** $t = 8192\,T_{Kio}/D$ (s). Analyse d'unités : bit/(bit/s) = s ✓.
:::

## Exercice 5 (×3) — Temps d'une vidéo en streaming

Une vidéo de 50 Mio est lue en streaming à $8\,\text{Mbit/s}$. Temps de téléchargement ? En secondes, puis en minutes.

**Solution.** $50\,\text{Mio} = 419430400\,\text{bits}$ ; $t = 419430400 / (8 \times 10^6) = 52{,}4288\,\text{s} \approx 52{,}43\,\text{s} = 0{,}87\,\text{min}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t = 50 * 1024 * 1024 * 8 / (8 * 10 ** 6)
print("50 Mio à 8 Mbit/s : t =", fr(t, 4), "s ≈", fr(t, 2), "s =",
      fr(t / 60, 2), "min")
```

::: demonstration
**Données.** Taille $T$ (Mio), débit $D$ (Mbit/s).

**On cherche.** $t$ en s puis en min.

**Raisonnement.** Démonstration directe : $n_{bits} = 8 \times 1024^2 \times T$ ; $t = n_{bits}/(10^6 D)$ ; $t_{min} = t/60$.

**Conclusion.** $t = 52{,}4288\,\text{s}$. Analyse d'unités : s ✓, min ✓.
:::

## Exercice 6 (×4, pivot SI inter-matières : énergie et durée) — Bilan d'une session de navigation

Vous naviguez 2 h et téléchargez 500 Mio. La box consomme $40\,\text{W}$. Débit moyen ? Énergie consommée en J et en kWh ? ($1\,\text{h} = 3600\,\text{s}$ ; $1\,\text{kWh} = 3{,}6\,\text{MJ}$.)

**Solution.** $t = 7200\,\text{s}$ ; $D = 4194304000 / 7200 = 582542{,}22\,\text{bit/s} \approx 0{,}58\,\text{Mbit/s}$ ; $E = 40 \times 7200 = 288000\,\text{J} = 0{,}08\,\text{kWh}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t = 2 * 3600
D = 500 * 1024 * 1024 * 8 / t
E = 40 * t
print("2 h =", t, "s ; 500 Mio -> débit moyen =", fr(D / 1e6, 2),
      "Mbit/s ; E = 40 W x", t, "s =", E, "J =", fr(E / 3.6e6, 2), "kWh")
```

::: demonstration
**Données.** Taille $T$ (Mio), durée $t$ (s), puissance $P$ (W).

**On cherche.** $D$ et $E$.

**Raisonnement.** Démonstration directe : $D = 8 \times 1024^2 \times T / t$ ; $E = P\,t$ ; $1\,\text{kWh} = 3{,}6 \times 10^6\,\text{J}$.

**Conclusion.** $D \approx 0{,}58\,\text{Mbit/s}$ ; $E = 288000\,\text{J} = 0{,}08\,\text{kWh}$. Analyse d'unités : bit/s ✓, W × s = J ✓.
:::

## Exercice 7 (×5, généralisation) — Formules générales d'une page web

Donner littéralement : le temps de chargement d'une page de $T_{Kio}$ Kio à débit $D$ ; le nombre de requêtes d'une page (HTML + scripts + images + CSS) ; la structure d'une URL. Application : 2568 Kio à 20 Mbit/s.

**Solution.** $t = 8192\,T_{Kio}/D$ (s) ; requêtes $= 1 + n_{scripts} + n_{images} + n_{css}$ ; URL $= p :// d / c$. Application : $t = 8192 \times 2568 / (2 \times 10^7) = 1{,}0518528\,\text{s}$.

```python run
def temps_page(total_ko, D_bit_s):
    return total_ko * 1024 * 8 / D_bit_s
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("T = somme des tailles / D ; ex. 2568 Kio à 20 Mbit/s :",
      fr(temps_page(2568, 20 * 10 ** 6), 7), "s")
print("requêtes = 1 + images + scripts + css ; HTTPS = HTTP chiffré")
```

::: demonstration
**Données.** $T_{Kio}$, $D$, $n_{scripts}$, $n_{images}$, $n_{css}$, $p$, $d$, $c$.

**On cherche.** Les trois formules.

**Raisonnement.** Démonstration directe : $n_{bits} = 8 \times 1024 \times T_{Kio} = 8192\,T_{Kio}$ ; $t = n_{bits}/D$ ; chaque ressource = 1 requête ; l'URL se lit $p :// d / c$.

**Conclusion.** Formules ci-dessus. Analyse d'unités : bit/(bit/s) = s ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Dans une adresse web, où se trouve le protocole ?
2. À quoi sert le DNS ?
3. Que signifie le code 404 ?
4. Une page contient 1 HTML, 2 CSS et 5 images. Combien de requêtes ?
5. Le cadenas garantit-il que le site est honnête ?

**Solution**

1. Avant `://`. À revoir : [L'URL : protocole, domaine, chemin](#l-url-protocole-domaine-chemin).
2. À trouver l'adresse IP qui correspond à un nom. À revoir : [Le DNS : l'annuaire d'Internet](#le-dns-l-annuaire-d-internet).
3. La page demandée est introuvable. À revoir : [Exercice 2 (×2) — Les codes HTTP](#exercice-2-2-les-codes-http).
4. 8 : une par fichier. À revoir : [Exemple travaillé](#exemple-travaille).
5. Non. Il indique que les échanges sont chiffrés avec ce site. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- **Client-serveur** : le navigateur envoie une requête, le serveur répond (plusieurs clients possibles).
- **URL** = protocole (`https` = chiffré) + domaine + chemin ; ex. `https://www.education.gouv.fr/accueil`.
- **DNS** : annuaire nom → IP (`www.education.gouv.fr` → IP) ; 3 points = 4 niveaux.
- **HTTP** : `GET /index.html` → `200 OK` ; codes 200, 301, 404, 500. **HTTPS** = chiffré.
- Taille d'une page : $T = \sum T_i$ ; temps : $t = 8192\,T_{Kio}/D$ (s) ; 16 requêtes, 2568 Kio → 1,0518528 s ≈ 1,05 s à 20 Mbit/s.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Exemple | Unité |
|---|---|---|---|
| Découper une URL | `urlparse(url)` | scheme, netloc, path | — |
| Requêtes d'une page | $1 + n_{scripts} + n_{images} + n_{css}$ | 1 + 3 + 12 = 16 | requêtes |
| Taille en bits | $8 \times 1024 \times T_{Kio}$ | 2568 Kio = 21 037 056 bits | bit |
| Temps de chargement | $t = n_{bits}/D$ | 1,0518528 s ≈ 1,05 s à 20 Mbit/s | s |
| Débit moyen | $D = 8T/t$ | 500 Mio en 7200 s → 0,58 Mbit/s | bit/s |
| Énergie | $E = P\,t$ | 40 W × 7200 s = 288 000 J = 0,08 kWh | J, kWh |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de sciences numériques et technologie de seconde*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/08/5/spe641_annexe_1063085.pdf) : DNS, protocole HTTP, adresse d'une page.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 1035, *les noms de domaine*, en anglais](https://www.rfc-editor.org/rfc/rfc1035) : noms de domaine.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 3986, *la syntaxe des adresses web*, en anglais](https://www.rfc-editor.org/rfc/rfc3986) : parties d'une adresse web.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 9110, *HTTP*, en anglais](https://www.rfc-editor.org/rfc/rfc9110) : requêtes, réponses et codes.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens
