---
id: Timmy-INF-2DE-IWEB-001
titre: IHM web (HTML/CSS/JavaScript), objets connectés et données personnelles
niveau: intermediaire
classe: Seconde
filiere: [lycée]
tags: [seconde, SNT, web, HTML, CSS, JavaScript, IHM, objets connectés, données personnelles, RGPD, cookies, sécurité]
ordre: 9
resume: Une page web = HTML (structure) + CSS (style) + JavaScript (comportement), chargée ressource par ressource en HTTP. Les objets connectés envoient des données au fabricant ; le RGPD protège vos données personnelles (accès, rectification, effacement) — HTTPS chiffre, les cookies tracent.
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs & mesures)** · **Vient de** : [Internet : HTTP, DNS, URL](06-internet-client-serveur-dns-http-url.md) · [réseaux : IP, TCP](05-reseaux-adressage-ip-tcp-debit.md) · [objets communicants et IoT en 3e](../../college/technologie-3eme/08-objets-communicants-iot.md) · **Sert à** : NSI de 1re (API, projets web, sécurisation des communications)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · parties « Nombres et calculs » et « Algorithmique et programmation » : proportionnalité, conversions, fonctions en Python

> **Au-delà du programme** · ce cours suit surtout l'enseignement de sciences numériques et technologie (SNT) de seconde, thèmes « Le Web » et « Informatique embarquée et objets connectés ». Son programme est au BO spécial n° 1 du 22 janvier 2019.

**À la fin de ce cours, vous saurez :**

- reconnaître les balises d'une page (exercice 1) ;
- lire une règle de style (exercice 2) ;
- suivre un compteur de clics (exercice 3) ;
- calculer le poids et la durée de chargement d'une page (exercices 4 et 6) ;
- citer ses droits sur ses données (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## HTML : la structure de la page

**HTML** (HyperText Markup Language) décrit la structure avec des **balises** : `<h1>Titre</h1>` est un titre, `<p>Texte</p>` un paragraphe, `<button>OK</button>` un bouton, `<img src="photo.jpg">` une image, `<a href="...">` un lien. La plupart des balises vont par deux : `<h1>` ouvre, `</h1>` ferme. L'image `<img>` n'a pas de balise fermante.

::: facile
Le HTML (langage de balises des pages web) décrit ce que contient la page.
Une balise entoure un morceau de page.
`<h1>` annonce un titre.
`<p>` annonce un paragraphe.
:::

## CSS : le style

**CSS** (Cascading Style Sheets) décrit la présentation : `h1 { color: #1f4fd8; font-size: 24px; }` colorie le titre en bleu et fixe sa taille.

::: facile
Le CSS (feuilles de style en cascade) décrit l'apparence.
Il choisit les couleurs et les tailles.
Le texte reste dans la page.
:::

## JavaScript : le comportement

**JavaScript** rend la page interactive : `let clics = 0;` puis `function clic() { clics = clics + 1; ... }` compte les clics sur un bouton (`onclick="clic()"`).

![Une page web = HTML (structure : h1, p, button), CSS (style), JavaScript (comportement), images servies en HTTP ; 7 requêtes pour la page de l'exemple](img/09-page-web.svg)

::: facile
HTML (HyperText Markup Language) = **structure** (balises).
CSS (Cascading Style Sheets) = **style** (règles).
JS (JavaScript) = **comportement** (fonctions).
Chaque ressource (HTML, CSS, JS, image) = **1 requête HTTP (HyperText Transfer Protocol)**.
Le navigateur affiche le source : clic droit → « Afficher le code source ».
:::

## Objets connectés et données personnelles

Un **objet connecté** (thermostat, enceinte, caméra — comme le [M221 de 3e](../../college/technologie-3eme/08-objets-communicants-iot.md)) envoie régulièrement des données au fabricant : température, adresse IP, heure d'utilisation. Une **donnée personnelle** est toute information qui vous identifie (nom, email, IP, localisation).

Le **RGPD** vous donne des droits : **accès**, **rectification**, **effacement** (« droit à l'oubli »), **portabilité**. Les **cookies** sont des traceurs déposés par les sites. **HTTPS** (cadenas) chiffre les échanges.

![Un objet connecté envoie ses données au cloud du fabricant en HTTPS ; le RGPD donne les droits d'accès, de rectification, d'effacement et de portabilité ; les cookies tracent](img/09-objets-donnees.svg)

::: facile
Un objet connecté envoie des mesures.
Ces mesures parlent parfois de vous.
La loi vous donne des droits.
Vous pouvez demander à voir vos données.
Vous pouvez demander leur effacement.
:::

# Les formules

| Grandeur | Formule | Exemple | Unité |
|---|---|---|---|
| Requêtes d'une page | $1 + n_{css} + n_{js} + n_{images}$ | 1 + 1 + 1 + 4 = 7 | requêtes |
| Poids d'une page | $T_{Kio} = \sum T_i$ | 12 + 8 + 25 + 600 = 645 Kio | Kio |
| Taille en bits | $n_{bits} = 8 \times 1024 \times T_{Kio}$ | 645 Kio = 5 283 840 bits | bit |
| Temps de chargement | $t = n_{bits} / D$ | à 5 Mbit/s : 1,056768 s ≈ 1,06 s | s |
| Données d'un objet / heure | $n_{bits} = 60 \times 8 \times T_{paquet}$ | 60 paquets de 100 o → 48 000 bits/h | bit/h |
| Énergie d'une session | $E = P \times t$ | 5 W × 1800 s = 9 000 J | J |

## Le regard du Système international

- Tailles en **octets** ($1\,\text{Kio} = 1024\,\text{o}$, préfixes binaires) ; débits en **bit/s** ($1\,\text{Mbit/s} = 10^6\,\text{bit/s}$, préfixes SI). Ne pas mélanger les deux bases.
- **Temps** : $1\,\text{min} = 60\,\text{s}$. **Énergie** : $1\,\text{J} = 1\,\text{W·s}$, $1\,\text{Wh} = 3600\,\text{J}$, $1\,\text{kWh} = 3{,}6\,\text{MJ}$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $t = n_{bits}/D$ | bit / (bit/s) | s ✓ |
| $E = P\,t$ | W × s | J ✓ |
| $n_{bits} = 8 \times 1024 \times T_{Kio}$ | o × 8 | bit ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Internet : HTTP, DNS, URL (ch. 6)"] --> B["IHM web : HTML/CSS/JS,<br/>objets connectés, données perso (ch. 9)"]
    C["Réseaux : IP, TCP, débit (ch. 5)"] --> B
    D["3e techno ch. 8 : IoT (M221)"] --> B
    B --> E["NSI 1re : API, projets web,<br/>sécurisation"]
```

Le chapitre 6 expliquait que le navigateur charge une page **ressource par ressource** en HTTP. Ce chapitre montre ce que contiennent ces ressources (HTML, CSS, JS, images) et ce que les objets connectés envoient comme données — avec les droits du RGPD pour se protéger.

# Exemple travaillé

**Poids et temps d'une page avec formulaire.** Une page contient 1 fichier HTML de 12 Kio, 1 fichier CSS de 8 Kio, 1 script JS de 25 Kio et 4 images de 150 Kio chacune. La liaison offre $5\,\text{Mbit/s}$. Calculer le nombre de requêtes, le poids total, et le temps de chargement.

**Étape 1, les requêtes.** Chaque ressource = 1 requête HTTP : $1 + 1 + 1 + 4 = 7$ requêtes.

**Étape 2, le poids total.** $12 + 8 + 25 + 4 \times 150 = 645\,\text{Kio}$.

**Étape 3, en octets puis en bits.** $645 \times 1024 = 660480\,\text{o}$ ; $n_{bits} = 660480 \times 8 = 5283840\,\text{bits}$. Chemin 2 : $645 \times 8192 = 5283840$ ✓.

**Étape 4, le temps.** $D = 5\,\text{Mbit/s} = 5 \times 10^6\,\text{bit/s}$ :

$$t = \frac{5283840}{5 \times 10^6} = 1{,}056768\,\text{s} \approx 1{,}06\,\text{s}$$

**Étape 5, interpréter.** Le graphe trace le temps selon le nombre d'images.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
html_ko, css_ko, js_ko = 12, 8, 25
n_images, ko_image = 4, 150
total_ko = html_ko + css_ko + js_ko + n_images * ko_image
print("requêtes : 1 HTML + 1 CSS + 1 JS +", n_images, "images =",
      1 + 1 + 1 + n_images)
bits = total_ko * 1024 * 8
t = bits / (5 * 10 ** 6)
print("total =", total_ko, "ko =", total_ko * 1024, "o =", bits, "bits")
print("à 5 Mbit/s : t =", fr(t, 6), "s ≈", fr(t, 2), "s")
```

![Temps de chargement à 5 Mbit/s selon le nombre d'images k : 4 images -> 1,06 s](img/09-graphe-page.svg)

**Sur le graphe.**

- **Droite.** À débit fixe, le temps croît avec le poids total (150 Kio de plus par image).
- **Lecture.** À $k = 4$ images, on lit $t \approx 1{,}06\,\text{s}$.
- **Interprétation.** Alléger une page (moins d'images, images compressées), c'est réduire le temps de chargement et l'empreinte énergétique.

# Pièges classiques

> **Piège classique** : oublier la balise fermante. `<h1>Titre` sans `</h1>` : tout le texte qui suit s'affiche en gros titre. **Détection** : une balise qui entoure un texte doit être refermée.

> **Piège n°2** : mélanger HTML, CSS et JS. HTML = structure, CSS = style, JS = comportement. **Détection** : dans quel fichier écrit-on la couleur d'un titre ? (CSS.)

> **Piège n°3** : un formulaire sans HTTPS. Sans le cadenas, nom et mot de passe partent **en clair** sur le réseau. **Détection** : l'URL commence par `https://`.

> **Piège n°4** : accepter tous les cookies sans lire. Les cookies tracent votre navigation. **Détection** : le bandeau de consentement ; le RGPD donne un droit d'accès et d'effacement.

> **Piège n°5** : objet connecté sans mise à jour ni mot de passe perso. Faille de sécurité ouverte. **Détection** : mises à jour automatiques, mot de passe changé, double authentification (2FA).

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Compter les balises

Dans `<h1>Titre</h1><p>Texte</p><button>OK</button>`, combien de balises (ouvrantes + fermantes) ?

**Solution.** `<h1>`, `</h1>`, `<p>`, `</p>`, `<button>`, `</button>` : **6 balises**.

```python run
mini = "<h1>Titre</h1><p>Texte</p><button>OK</button>"
print("balises ouvrantes+fermantes :", mini.count("<"), "pour h1, p, button")
```

::: demonstration
**Données.** Un extrait HTML.

**On cherche.** Le nombre de balises.

**Raisonnement.** Démonstration directe : chaque balise commence par `<` ; ouvrantes et fermantes comptent.

**Conclusion.** `texte.count("<")` = nombre de balises. Analyse d'unités : sans unité.
:::

## Exercice 2 (×2) — Lire une règle CSS

Dans `h1 { color: #1f4fd8; font-size: 24px; }`, quelle est la couleur et la taille de `h1` ?

**Solution.** Couleur `#1f4fd8` (bleu) ; taille `24px` (24 pixels).

```python run
regle = "h1 { color: #1f4fd8; font-size: 24px; }"
print("règle CSS :", regle)
print("couleur de h1 :", regle.split("#")[1].split(";")[0], "; taille :",
      regle.split("font-size: ")[1].split(";")[0])
```

::: demonstration
**Données.** Une règle CSS `selecteur { propriete: valeur; ... }`.

**On cherche.** La valeur d'une propriété.

**Raisonnement.** Démonstration directe : la règle associe à chaque propriété une valeur typée (couleur hexa, taille en px).

**Conclusion.** `color` = #1f4fd8 ; `font-size` = 24 px. Analyse d'unités : px = pixel ✓.
:::

## Exercice 3 (×2) — Un clic, un compteur

`let clics = 0; function clic() { clics = clics + 1; }` : que vaut `clics` après 3 clics ?

**Solution.** Après 3 clics : `clics` = 3 (compteur incrémenté à chaque appel).

```python run
clics = 0
def clic():
    global clics
    clics = clics + 1
    return clics
for _ in range(3):
    clic()
print("après 3 clics sur le bouton :", clics)
```

::: demonstration
**Données.** Une variable compteur $c$ initialisée à 0, appelée $n$ fois.

**On cherche.** Sa valeur finale.

**Raisonnement.** Démonstration directe : chaque appel exécute $c \leftarrow c + 1$ ; après $n$ appels, $c = n$.

**Conclusion.** $c = 3$. Analyse d'unités : sans unité.
:::

## Exercice 4 (×3) — Refaire le calcul de l'exemple

La page de l'exemple (645 Kio, 7 requêtes) à $5\,\text{Mbit/s}$ : retrouver $t$.

**Solution.** $t = 645 \times 1024 \times 8 / (5 \times 10^6) = 1{,}056768\,\text{s} \approx 1{,}06\,\text{s}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
total_ko = 12 + 8 + 25 + 4 * 150
t = total_ko * 1024 * 8 / (5 * 10 ** 6)
print("645 Kio, 7 requêtes ; t =", fr(t, 6), "s ≈", fr(t, 2), "s à 5 Mbit/s")
```

::: demonstration
**Données.** Poids $T_{Kio}$ (Kio), débit $D$ (bit/s).

**On cherche.** $t$.

**Raisonnement.** Démonstration directe : $n_{bits} = 8 \times 1024 \times T_{Kio}$ ; $t = n_{bits}/D$.

**Conclusion.** $t = 8192\,T_{Kio}/D$ (s). Analyse d'unités : bit/(bit/s) = s ✓.
:::

## Exercice 5 (×3) — Données envoyées par un objet connecté

Un thermostat envoie un paquet de 100 o toutes les minutes. Combien d'octets et de bits par heure ?

**Solution.** 60 envois/h : $60 \times 100 = 6000\,\text{o/h} = 48000\,\text{bits/h}$. (En un an : $6000 \times 8760 = 52560000\,\text{o}$ ≈ 50 Mio.)

```python run
paquets_h = 60
taille_paquet = 100
print("60 envois/h x 100 o =", paquets_h * taille_paquet, "o/h =",
      paquets_h * taille_paquet * 8, "bits/h")
```

::: demonstration
**Données.** Un paquet de $T$ o toutes les minutes.

**On cherche.** Le volume horaire en bits.

**Raisonnement.** Démonstration directe : 60 paquets/h ; $n_{bits} = 60 \times 8 \times T$ ; $1\,\text{h} = 3600\,\text{s}$ donc 60 envois/h.

**Conclusion.** $48000\,\text{bits/h}$. Analyse d'unités : o × 8 = bit ✓.
:::

## Exercice 6 (×4, pivot SI inter-matières : énergie et durée) — Bilan énergétique d'une session

Vous naviguez 30 min sur smartphone ($P = 5\,\text{W}$). Durée en s ? Énergie en J, en Wh, en kWh ? ($1\,\text{min} = 60\,\text{s}$ ; $1\,\text{Wh} = 3600\,\text{J}$ ; $1\,\text{kWh} = 3{,}6\,\text{MJ}$.)

**Solution.** $t = 1800\,\text{s}$ ; $E = 5 \times 1800 = 9000\,\text{J} = 2{,}5\,\text{Wh} = 0{,}0025\,\text{kWh}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t = 30 * 60
E = 5 * t
print("30 min =", t, "s ; E = 5 W x", t, "s =", E, "J =", fr(E / 3600, 1),
      "Wh =", fr(E / 3.6e6, 4), "kWh")
```

::: demonstration
**Données.** Puissance $P$ (W), durée $t$ (s).

**On cherche.** $E$.

**Raisonnement.** Démonstration directe : $E = P\,t$ (W × s = J) ; $1\,\text{Wh} = 3600\,\text{J}$ ; $1\,\text{kWh} = 3{,}6 \times 10^6\,\text{J}$.

**Conclusion.** $E = 9000\,\text{J} = 2{,}5\,\text{Wh}$. Analyse d'unités : W × s = J ✓.
:::

## Exercice 7 (×5, généralisation) — Formules d'une page web et protection des données

Donner littéralement : le poids d'une page (HTML + CSS + JS + images) ; son temps de chargement à débit $D$ ; son nombre de requêtes. Citer trois droits du RGPD et trois bonnes pratiques de sécurité.

**Solution.** Poids $T_{Kio} = T_{html} + T_{css} + T_{js} + n_{images} \times T_{image}$ ; $t = 8192\,T_{Kio}/D$ (s) ; requêtes $= 1 + n_{css} + n_{js} + n_{images}$. RGPD : accès, rectification, effacement (+ portabilité, opposition). Sécurité : mot de passe unique + gestionnaire, 2FA, mises à jour, HTTPS, minimiser les données.

```python run
def poids_page_ko(html, css, js, images, ko_image=150):
    return html + css + js + images * ko_image
def temps(Kio, D):
    return Kio * 1024 * 8 / D
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("poids = somme des ressources (Kio)")
print("t = 8 x 1024 x poids / D (s)")
print("requêtes = 1 + css + js + images")
print("exemple :", poids_page_ko(12, 8, 25, 4), "ko ; t =",
      fr(temps(poids_page_ko(12, 8, 25, 4), 5 * 10 ** 6), 6), "s")
```

::: demonstration
**Données.** Ressources $T_i$ (Kio), débit $D$ (bit/s), $n$ ressources.

**On cherche.** Poids, temps, requêtes.

**Raisonnement.** Démonstration directe : poids = somme des tailles ; $n_{bits} = 8 \times 1024 \times T_{Kio}$ ; $t = n_{bits}/D$ ; chaque ressource = 1 requête HTTP.

**Conclusion.** Formules ci-dessus. Analyse d'unités : s = bit/(bit/s) ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quel langage fixe la couleur d'un titre ?
2. Quel langage réagit à un clic ?
3. Une adresse IP est-elle une donnée personnelle ?
4. Citez trois droits donnés par le RGPD.
5. Un objet envoie 200 octets par minute. Combien par heure ?

**Solution**

1. Le CSS. À revoir : [CSS : le style](#css-le-style).
2. JavaScript. À revoir : [JavaScript : le comportement](#javascript-le-comportement).
3. Oui, elle peut permettre de vous retrouver. À revoir : [Objets connectés et données personnelles](#objets-connectes-et-donnees-personnelles).
4. Accès, rectification, effacement. À revoir : [Exercice 7 (×5, généralisation) — Formules d'une page web et protection des données](#exercice-7-5-generalisation-formules-d-une-page-web-et-protection-des-donnees).
5. $200 \times 60 = 12\,000$ octets. À revoir : [Exercice 5 (×3) — Données envoyées par un objet connecté](#exercice-5-3-donnees-envoyees-par-un-objet-connecte).

## L'essentiel

- **HTML** = structure (balises `<h1>`, `<p>`, `<button>`, `<img>`) ; **CSS** = style (règles) ; **JS** = comportement (fonctions, `onclick`).
- Une page se charge ressource par ressource : 7 requêtes pour 645 Kio → $t = 1{,}056768\,\text{s} \approx 1{,}06\,\text{s}$ à 5 Mbit/s.
- **Objets connectés** : envoient des données (température, IP, heure) au fabricant, en **HTTPS** chiffré.
- **Données personnelles** (nom, email, IP, localisation) protégées par le **RGPD** : accès, rectification, effacement, portabilité. **Cookies** = traceurs.
- **Sécurité** : mot de passe unique + gestionnaire, double authentification (2FA), mises à jour, minimiser les données collectées.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule / balise | Exemple | Unité |
|---|---|---|---|
| Structure HTML | `<h1>`, `<p>`, `<button>`, `<img src=...>` | 6 balises dans l'ex. 1 | — |
| Style CSS | `h1 { color: #1f4fd8; }` | titre bleu 24 px | px |
| Comportement JS | `let clics = 0; clics = clics + 1` | 3 clics → 3 | — |
| Poids d'une page | $T_{Kio} = \sum T_i$ | 645 Kio | Kio |
| Temps de chargement | $t = 8192\,T_{Kio}/D$ | 1,056768 s ≈ 1,06 s à 5 Mbit/s | s |
| Données objet connecté | $60 \times 8 \times T_{paquet}$ | 48 000 bits/h | bit/h |
| Énergie session | $E = P\,t$ | 5 W × 1800 s = 9 000 J = 2,5 Wh | J, Wh |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de sciences numériques et technologie de seconde*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/08/5/spe641_annexe_1063085.pdf) : pages web, objets connectés, données personnelles.
- [WHATWG, *HTML*, la norme du langage, en anglais](https://html.spec.whatwg.org/multipage/) : définition des balises.
- [Mozilla, *HTML*, documentation en français](https://developer.mozilla.org/fr/docs/Web/HTML) : apprendre le HTML pas à pas.
- [CNIL, *Règlement européen sur la protection des données*, chapitre 3 : droits de la personne](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3) : droits d'accès, de rectification, d'effacement et de portabilité.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens
