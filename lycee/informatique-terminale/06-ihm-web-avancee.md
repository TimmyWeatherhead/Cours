---
id: Timmy-INF-TLE-IWEB-001
titre: IHM web avancée et accessibilité (RGAA) : tableau de bord de la cellule de palettisation
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, nsi, IHM, web, HTML, CSS, JavaScript, événements, accessibilité, RGAA, contraste WCAG]
ordre: 6
resume: Une interface homme-machine (IHM) web se construit en HTML (structure), CSS (présentation) et JavaScript (réactivité aux événements : clic, saisie). Le référentiel général d'amélioration de l'accessibilité (RGAA) impose des règles mesurables : contraste ≥ 4,5:1, textes alternatifs, labels, navigation clavier ; le tableau de bord de la cellule de palettisation les applique.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [IHM web, objets connectés en 2de](../informatique-seconde/09-ihm-web-objets-connectes-donnees-personnelles.md) · [réseaux et HTTP en 2de](../informatique-seconde/06-internet-client-serveur-dns-http-url.md) · **Sert à** : [objets connectés et protocoles IoT](07-objets-connectes-protocoles.md)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubrique « Langages et programmation » : modularité, bibliothèques, paradigmes de programmation et mise au point des programmes

> **Au-delà du programme** · les pages web et leurs événements sont au programme de numérique et sciences informatiques (NSI) de première. L'accessibilité mesurée va plus loin que ces deux programmes.

**À la fin de ce cours, vous saurez :**

- repérer trois attributs d'accessibilité dans une page (exercice 1) ;
- écrire le filtre lancé par un clic (exercice 2) ;
- calculer un rapport de contraste (exercice 3) ;
- estimer un temps de chargement et une énergie (exercices 4 et 5) ;
- contrôler une page avec un petit programme (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le tableau de bord de la cellule de palettisation

L'opérateur suit la cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) depuis un **tableau de bord web** : palettes du jour, défauts graves, relevés de capteurs.

La page se construit en trois langages : **HTML** (structure : titres, tableaux, formulaires), **CSS** (présentation : couleurs, tailles), **JavaScript** (comportement : réagir aux clics et aux saisies). C'est l'**IHM** (interface homme-machine) : le pont entre l'utilisateur et la machine.

![Maquette du tableau de bord : en-tête « Supervision de la cellule », carte des palettes du jour (3 palettes, 6 colis, 2 défauts graves), liste des défauts graves cliquables, formulaire avec label, image de la cellule avec texte alternatif, page en français et contrastes conformes](img/06-ihm-tableau-bord.svg)

::: facile
Une page web a 3 langages.
HTML (langage des pages web) donne la structure.
CSS (feuilles de style) donne les couleurs et les tailles.
JavaScript fait réagir la page.
:::

## Les événements rendent la page vivante

Une page statique ne suffit pas. L'opérateur **clique** sur un défaut « ventouse sale ». Un **gestionnaire d'événement** JavaScript, posé avec `addEventListener`, s'exécute alors. Il garde les défauts de gravité 3 ou plus et met à jour le **DOM**, l'arbre des éléments de la page. Un panneau de détail s'affiche, sans recharger la page.

Voici les trois langages réunis dans un extrait très court :

```html
<button id="defaut-2">Palette 2 : ventouse sale</button>
<p id="detail" aria-live="polite"></p>
<script>
  const bouton = document.querySelector("#defaut-2");
  const detail = document.querySelector("#detail");
  bouton.addEventListener("click", () => {
    detail.textContent = "Gravité 3 : nettoyer la ventouse.";
  });
</script>
```

Dans la suite, on programme en Python la partie calcul du clic, pour pouvoir l'exécuter dans la page.

::: facile
La page a 3 couches : structure, style, comportement.

Un clic lance une fonction.

La fonction met à jour l'affichage.

Chaque image porte un texte alternatif.
:::

## L'accessibilité (RGAA) : mesurer pour inclure

Le **RGAA** (référentiel général d'amélioration de l'accessibilité) rend l'IHM utilisable par tous, y compris avec un lecteur d'écran ou au clavier seul.

Plusieurs règles se vérifient facilement. La page annonce sa langue (`lang="fr"`). Chaque image porteuse d'information a un **texte alternatif** (`alt`). Chaque champ de formulaire a un **label**. Tout marche au clavier. Enfin, le **contraste** entre texte et fond atteint 4,5:1, ou 3:1 pour un grand texte.

![Contraste mesuré selon la règle WCAG : texte #374151 sur fond blanc = 10,31:1 (conforme, seuil 4,5:1) ; #9ca3af sur blanc = 2,54:1 (insuffisant) ; #ea580c sur blanc = 3,56:1 (insuffisant en texte normal) ; seuils RGAA : 4,5:1 en texte normal, 3:1 en grand texte](img/06-contraste.svg)

```mermaid
flowchart TB
    A["page web"] --> B["HTML : structure<br/>(titres, tableaux, formulaires)"]
    A --> C["CSS : présentation<br/>(couleurs, tailles, contraste)"]
    A --> D["JavaScript : événements<br/>(clic, saisie → DOM)"]
    B --> E["RGAA : lang, alt, label,<br/>clavier, contraste ≥ 4,5:1"]
    C --> E
    D --> E
```

::: facile
Une page accessible marche pour tout le monde.
Le texte se voit bien sur le fond.
Une image utile a une description.
Tout marche aussi au clavier.
:::

> **À retenir** : une IHM web = HTML + CSS + JavaScript piloté par des événements. Le RGAA rend la page accessible (lang, alt, label, clavier, contraste mesuré ≥ 4,5:1) — le tableau de bord de la cellule de palettisation s'y conforme.

# Les formules

## Le ratio de contraste (WCAG)

La luminance relative d'une couleur $(R, G, B)$ (canaux 0-255, linéarisés) vaut $L = 0{,}2126\,R' + 0{,}7152\,G' + 0{,}0722\,B'$. Le **ratio de contraste** entre deux couleurs est :

$$L = 0{,}2126\,R' + 0{,}7152\,G' + 0{,}0722\,B' \qquad R_{\text{contraste}} = \frac{L_{\text{clair}} + 0{,}05}{L_{\text{foncé}} + 0{,}05} \geq 4{,}5$$

**Ce que cela représente.**

- **Données.** Texte #374151 sur fond blanc ; texte #9ca3af sur blanc ; texte orange #ea580c sur blanc.
- **Résultat.** Ratios 10,31:1 (conforme ✓), 2,54:1 (insuffisant ✗), 3,56:1 (insuffisant en texte normal ✗, mais conforme en grand texte ≥ 3:1).
- **Interprétation.** Un gris trop clair ou une couleur vive sur blanc gêne la lecture, surtout pour une personne malvoyante : on mesure, on ne devine pas.

::: demonstration Le ratio de contraste mesure la lisibilité
**Données.** Deux couleurs $c_1$ (texte) et $c_2$ (fond), de luminances $L_1$ et $L_2$.

**On cherche.** Le ratio $(L_{\max} + 0{,}05) / (L_{\min} + 0{,}05)$.

**Raisonnement.** Démonstration directe (définition WCAG).
**Étape 1.** On linéarise chaque canal : $c' = c/255$, puis $c'/12{,}92$ si $c' \leq 0{,}03928$, sinon $((c'+0{,}055)/1{,}055)^{2{,}4}$.
**Étape 2.** $L = 0{,}2126 R' + 0{,}7152 G' + 0{,}0722 B'$ (poids physiologiques de l'œil).

**Conclusion.** Le ratio vaut 1:1 (couleurs identiques) à 21:1 (noir sur blanc) ; le RGAA exige ≥ 4,5:1. Analyse d'unités : ratio sans unité.

**Source.** [Direction interministérielle du numérique, *Référentiel général d'amélioration de l'accessibilité*, critères et tests](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
:::

## La taille d'une page et son temps de chargement

Une page pèse la somme de ses ressources ; son temps de chargement à un débit $D$ (bit/s) vaut :

$$T_{\text{page}} = T_{\text{HTML}} + T_{\text{CSS}} + T_{\text{JS}} \;(\text{o}) \qquad t = \frac{8\,T_{\text{page}}}{D}\;(\text{s})$$

**Ce que cela représente.**

- **Données.** Tableau de bord : HTML 45 000 o, CSS 30 000 o, JS 45 000 o ; réseau de l'atelier $D = 100\,\text{Mbit}/\text{s} = 10^8\,\text{bit}/\text{s}$.
- **Résultat.** $T_{\text{page}} = 120\,000\,\text{o} = 120\,\text{ko}$ ; $t = 8 \times 120\,000 / 10^8 = 0{,}0096\,\text{s}$.
- **Interprétation.** Une page légère charge vite, même sur le réseau de l'atelier ; l'énergie de l'écran (15 W) pendant ce temps vaut $E = P \times t = 0{,}144\,\text{J}$.

## Le gestionnaire d'événement : filtre des défauts graves

Au clic sur un défaut, le code parcourt les palettes et garde les défauts de gravité ≥ 3 :

$$\text{graves}(p) = \{\, d \in \text{défauts}(p) : \text{gravité}(d) \geq 3 \,\,\}$$

**Ce que cela représente.**

- **Données.** 3 palettes : la 1 sans défaut, la 2 avec un défaut de gravité 3, la 3 avec des défauts de gravité 4 et 2.
- **Résultat.** Palette 2 → 1 défaut grave affiché ; palette 3 → 1 défaut grave (le gravité 2 reste masqué).
- **Interprétation.** L'événement déclenche un recalcul ciblé et une mise à jour du DOM, sans recharger toute la page.

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $L$ | luminance relative d'une couleur | blanc : $L = 1$ |
| $R_{\text{contraste}}$ | ratio de contraste (sans unité) | 10,31:1 conforme |
| $T_{\text{page}}$ | taille de la page (o) | 120 000 o = 120 ko |
| $D$ | débit (bit/s) | $10^8$ bit/s |
| $t$ | temps de chargement (s) | 0,0096 s |
| `alt`, `label`, `lang` | attributs d'accessibilité | image, champ, langue |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ce chapitre manipule des tailles en octets (1 o = 8 bit), des débits en bit/s et des durées en secondes — plus des ratios sans unité (contraste).

**Le chargement du tableau de bord de la cellule.** La page pèse $T_{\text{page}} = 120\,000\,\text{o}$ (HTML 45 000 + CSS 30 000 + JS 45 000). Le réseau de l'atelier débite $100\,\text{Mbit}/\text{s}$. On convertit **avant** le calcul : $100\,\text{Mbit}/\text{s} = 100 \times 10^6\,\text{bit}/\text{s} = 10^8\,\text{bit}/\text{s}$ (préfixe décimal), et $120\,000\,\text{o} = 960\,000\,\text{bit}$. Le temps de chargement vaut :

$$t = \frac{960\,000\,\text{bit}}{10^8\,\text{bit}/\text{s}} = 0{,}0096\,\text{s}$$

L'écran de l'opérateur consomme $15\,\text{W}$ pendant ce chargement : $E = 15\,\text{W} \times 0{,}0096\,\text{s} = 0{,}144\,\text{J}$. En kilooctets, la taille vaut $120\,000 / 1\,000 = 120\,\text{ko}$.

Vérifications : $0{,}0096\,\text{s} \times 10^8\,\text{bit}/\text{s} \div 8 = 120\,000\,\text{o}$ ✓ ; $0{,}144\,\text{J} \div 0{,}0096\,\text{s} = 15\,\text{W}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $L = 0{,}2126R' + 0{,}7152G' + 0{,}0722B'$ | sans unité (luminance 0-1) | somme de poids = 1 ✓ |
| $R_{\text{contraste}} = (L_{\max}+0{,}05)/(L_{\min}+0{,}05)$ | sans unité (ratio) | ratio ≥ 4,5:1 exigé ✓ |
| $T_{\text{page}} = \sum T_{\text{ressource}}$ | octets | o + o + o = o ✓ |
| $t = 8\,T_{\text{page}} / D$ | o et bit/s | $\text{bit} \div \text{bit}/\text{s} = \text{s}$ ✓ |
| $E = P \times t$ | W × s | $\text{W} \times \text{s} = \text{J}$ ✓ |

**Règle.** On n'additionne et on n'égale que des grandeurs de **même unité**. On convertit **avant** le calcul : 1 ko = 1 000 o et 1 Mbit/s = $10^6$ bit/s.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : IHM web,<br/>HTTP, formulaires"] --> B["terminale : événements<br/>JavaScript, DOM"]
    B --> C["terminale : RGAA<br/>(contraste, alt, label)"]
    C --> D["ch. 7 : objets connectés<br/>(tableau de bord IoT)"]
    C --> E["ch. 9 : tests d'IHM<br/>en CI"]
```

En [2de](../informatique-seconde/09-ihm-web-objets-connectes-donnees-personnelles.md), vous avez vu les bases du web (HTML, formulaires, HTTP) ; ce chapitre ajoute la **réactivité** (événements JavaScript) et l'**accessibilité mesurée** (RGAA). Le tableau de bord sert ensuite le [chapitre 7](07-objets-connectes-protocoles.md) (objets connectés affichés en direct) et le [chapitre 9](09-projets-logiciels-qualite.md) (tests automatisés de l'IHM).

# Exemple travaillé

**Construire le tableau de bord accessible de la cellule de palettisation.** On vérifie les attributs d'un extrait HTML et on filtre les défauts graves au clic. On mesure ensuite le contraste et le temps de chargement.

**Étape 1, un extrait HTML accessible.** Chaque image a un `alt`, chaque champ un `label`, la page déclare sa langue :

```python run
html = ('<html lang="fr"><body><h1>Cellule de palettisation</h1>'
        '<img src="cellule.png" alt="Convoyeur et robot a ventouses de la cellule">'
        '<form><label for="nb">Nombre de palettes</label>'
        '<input id="nb" type="number" min="0"></form></body></html>')
print("lang fr présent :", 'lang="fr"' in html)
print("alt sur l'image :", 'alt="Convoyeur' in html)
print("label du champ :", '<label for="nb">' in html)
print("taille de la page :", len(html), "octets")
```

**Étape 2, le filtre des défauts graves (logique du clic).**

```python run
palettes = [
    {"id": 1, "etat": "OK", "defauts": []},
    {"id": 2, "etat": "OK", "defauts": [{"gravite": 3}]},
    {"id": 3, "etat": "KO", "defauts": [{"gravite": 4}, {"gravite": 2}]},
]
def graves(p):
    return [d for d in p["defauts"] if d["gravite"] >= 3]
for p in palettes:
    g = graves(p)
    if g:
        print("palette", p["id"], "->", len(g), "défaut(s) grave(s)")
```

**Étape 3, mesurer les contrastes (règle WCAG).**

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

def luminance_relative(rgb):
    def canal(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)

def ratio_contraste(rgb1, rgb2):
    l1 = luminance_relative(rgb1)
    l2 = luminance_relative(rgb2)
    clair, fonce = max(l1, l2), min(l1, l2)
    return (clair + 0.05) / (fonce + 0.05)

r1 = ratio_contraste((0x37, 0x41, 0x51), (255, 255, 255))
print("contraste #374151 sur blanc :", fr(r1), ":1 (seuil 4,5:1) →", r1 >= 4.5)
r2 = ratio_contraste((0x9c, 0xa3, 0xaf), (255, 255, 255))
print("contraste #9ca3af sur blanc :", fr(r2), ":1 (seuil 4,5:1) →", r2 >= 4.5)
r3 = ratio_contraste((0xea, 0x58, 0x0c), (255, 255, 255))
print("contraste #ea580c sur blanc :", fr(r3), ":1 →", r3 >= 4.5)
```

**Étape 4, taille de la page et temps de chargement en SI.**

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

t_html, t_css, t_js = 45000, 30000, 45000
t_page = t_html + t_css + t_js
print("page : HTML", t_html, "+ CSS", t_css, "+ JS", t_js, "=", t_page, "o =",
      fr(t_page / 1000, 0), "ko")

debit = 100 * 1000 * 1000
t_s = t_page * 8 / debit
print("chargement à 100 Mbit/s : t =", fr(t_s, 4), "s")
print("énergie écran 15 W pendant t :", fr(15.0 * t_s, 4), "J")
print("vérification :", round(t_s * debit / 8), "o =", t_page, "?",
      round(t_s * debit / 8) == t_page)
```

![Schéma du clic : l'utilisateur clique sur le défaut « ventouse sale », le gestionnaire JavaScript filtre les défauts de gravité au moins 3 (palettes 2 et 3 affichées, gravité 2 masquée) et met à jour le panneau de détail dans le DOM](img/06-evenements.svg)

**Sur le schéma.**

- **Données lues.** Palettes 2 et 3 avec 1 défaut grave chacune ; gravité 2 masquée. Contrastes 10,31 / 2,54 / 3,56 ; page 120 000 o, t = 0,0096 s, E = 0,144 J.
- **Vérification du calcul.** $45\,000 + 30\,000 + 45\,000 = 120\,000\,\text{o}$ ✓ ; $8 \times 120\,000 / 10^8 = 0{,}0096\,\text{s}$ ✓ ; ratio #374151 = 10,31 ≥ 4,5 ✓, #9ca3af = 2,54 < 4,5 ✗.
- **Interprétation.** Le tableau de bord charge en une fraction de seconde sur le réseau de l'atelier et reste lisible : texte foncé #374151, jamais de gris clair sur blanc.

**Étape 5, interpréter pour l'atelier.** L'opérateur voit immédiatement les 2 défauts graves du jour, au clavier comme à la souris, avec un lecteur d'écran grâce aux `alt` et `label`.

# Pièges classiques

> **Piège classique** : mettre du texte gris clair sur fond blanc « pour faire joli ». #9ca3af sur blanc donne un contraste de 2,54:1, sous le seuil RGAA de 4,5:1 : illisible pour un malvoyant. **Détection** : mesurer le ratio avec la formule WCAG (comme ci-dessus), viser #374151 ou plus foncé sur fond clair.

> **Piège n°2** : oublier le texte alternatif (`alt`) sur les images. Sans `alt`, un lecteur d'écran ne décrit pas l'image de la cellule ; la règle RGAA l'exige. **Détection** : parcourir la page et vérifier que chaque `<img>` a un `alt`. Il décrit l'image si elle apporte une information (ex. « Convoyeur et robot à ventouses de la cellule »). Il reste vide, `alt=""`, si elle est décorative.

> **Piège n°3** : rendre la page interactive à la souris seule. Un bouton qui ne réagit qu'au clic n'est pas accessible au clavier (touche Tab + Entrée). **Détection** : naviguer toute la page au clavier ; utiliser des éléments natifs (`<button>`, `<a href>`) qui répondent déjà au clavier, et `label` + `input` associés par `for`/`id`.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Attributs RGAA d'une page

**Difficulté : 1/5**

Vérifier en Python qu'un extrait HTML contient `lang="fr"`, un `alt` sur l'image et un `label` sur le champ. Combien d'octets fait l'extrait ? Quelles règles RGAA ces trois attributs couvrent-ils ?

**Solution**

```python run
html = ('<html lang="fr"><body><h1>Cellule</h1>'
        '<img src="c.png" alt="Convoyeur de la cellule">'
        '<form><label for="n">Palettes</label><input id="n" type="number"></form>'
        '</body></html>')
print("lang :", 'lang="fr"' in html, "; alt :", 'alt="Convoyeur' in html,
      "; label :", '<label for="n">' in html)
print("taille :", len(html), "octets")
```

Les trois attributs sont présents. `lang` annonce la langue (lecteurs d'écran), `alt` décrit l'image (aveugles), `label` nomme le champ (tous). Taille : 171 octets.

::: demonstration Trois attributs, trois handicaps couverts
**Données.** Un extrait HTML.

**On cherche.** Les attributs RGAA présents.

**Raisonnement.** Démonstration directe.
**Étape 1.** `lang="fr"` → le lecteur d'écran choisit la voix française.
**Étape 2.** `alt` → l'image a une description textuelle ; `label` → le champ a un nom lisible.

**Conclusion.** Accessibilité de base assurée. Analyse d'unités : octets pour la taille.

**Source.** [Direction interministérielle du numérique, *Référentiel général d'amélioration de l'accessibilité*, critères et tests](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
:::

## Exercice 2 — Filtre des défauts graves au clic

**Difficulté : 2/5**

Écrire la fonction `graves(p)` qui renvoie les défauts de gravité ≥ 3 d'une palette, et l'appliquer aux 3 palettes de la cellule. Combien de défauts graves au total ?

**Solution**

```python run
palettes = [
    {"id": 1, "defauts": []},
    {"id": 2, "defauts": [{"gravite": 3}]},
    {"id": 3, "defauts": [{"gravite": 4}, {"gravite": 2}]},
]
def graves(p):
    return [d for d in p["defauts"] if d["gravite"] >= 3]

total = 0
for p in palettes:
    g = graves(p)
    total += len(g)
    print("palette", p["id"], "->", len(g), "défaut(s) grave(s)")
print("total graves :", total)
```

2 défauts graves au total (palette 2 : gravité 3 ; palette 3 : gravité 4 ; le gravité 2 est masqué).

::: demonstration Le filtre sélectionne
**Données.** Une liste de défauts avec une gravité.

**On cherche.** Ceux de gravité ≥ 3.

**Raisonnement.** Démonstration directe.
**Étape 1.** On parcourt la liste et on garde les éléments vérifiant la condition.

**Conclusion.** `graves(p)` renvoie exactement les défauts graves ; complexité $O(\text{nombre de défauts})$. Analyse d'unités : sans unité.

**Source.** [Direction interministérielle du numérique, *Référentiel général d'amélioration de l'accessibilité*, critères et tests](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
:::

## Exercice 3 — Ratio de contraste de deux couleurs

**Difficulté : 3/5**

Implémenter en Python la luminance relative et le ratio de contraste WCAG. Calculer le ratio pour #374151 sur blanc et pour #9ca3af sur blanc. Lequel est conforme au seuil 4,5:1 ?

**Solution**

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

def luminance_relative(rgb):
    def canal(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)

def ratio(rgb1, rgb2):
    l1, l2 = luminance_relative(rgb1), luminance_relative(rgb2)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)

print("#374151 sur blanc :", fr(ratio((0x37,0x41,0x51), (255,255,255))), ":1")
print("#9ca3af sur blanc :", fr(ratio((0x9c,0xa3,0xaf), (255,255,255))), ":1")
```

#374151 sur blanc : 10,31:1 conforme ✓ ; #9ca3af sur blanc : 2,54:1 insuffisant ✗.

::: demonstration Pourquoi 4,5:1
**Données.** La formule WCAG du ratio de contraste.

**On cherche.** Justifier le seuil 4,5:1.

**Raisonnement.** Démonstration directe.
**Étape 1.** Le ratio vaut 1 pour deux couleurs identiques (illisible) et 21 pour noir sur blanc (maximal).
**Étape 2.** Les tests utilisateurs (WCAG) ont conduit à un ratio de 4,5. Il compense la perte de contraste d'une personne dont l'acuité visuelle est d'environ 5/10 (texte normal).

**Conclusion.** Seuil RGAA : 4,5:1 (texte normal), 3:1 (grand texte). Analyse d'unités : ratio sans unité.

**Source.** [Direction interministérielle du numérique, *Référentiel général d'amélioration de l'accessibilité*, critères et tests](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
:::

## Exercice 4 — Taille de page et temps de chargement

**Difficulté : 3/5**

La page du tableau de bord pèse HTML 45 000 o + CSS 30 000 o + JS 45 000 o. Calculer sa taille en o puis en ko (1 ko = 1000 o). À 100 Mbit/s (soit $10^8$ bit/s), combien de temps dure son chargement ? Vérifier en Python.

**Solution**

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

t_page = 45000 + 30000 + 45000
print("page :", t_page, "o =", fr(t_page / 1000, 0), "ko")
debit = 100 * 1000 * 1000
t_s = t_page * 8 / debit
print("chargement a", debit, "bit/s : t =", fr(t_s, 4), "s")
```

120 000 o = 120 ko ; $t = 960\,000 / 10^8 = 0{,}0096\,\text{s}$.

::: demonstration Temps de chargement
**Données.** $T_{\text{page}}$ octets, débit $D$ bit/s.

**On cherche.** $t$.

**Raisonnement.** Démonstration directe.
**Étape 1.** La page fait $8\,T_{\text{page}}$ bits.
**Étape 2.** $t = \text{bits} / D$.

**Conclusion.** $t = 8 \times 120\,000 / 10^8 = 0{,}0096\,\text{s}$. Analyse d'unités : bit ÷ bit/s = s ✓.

**Source.** [Direction interministérielle du numérique, *Référentiel général d'amélioration de l'accessibilité*, critères et tests](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
:::

## Exercice 5 — Énergie de l'écran pendant le chargement

**Difficulté : 4/5**

L'écran de l'opérateur consomme 15 W. Pendant le chargement de la page (0,0096 s), quelle énergie consomme-t-il ? Convertir d'abord en SI et vérifier l'homogénéité. Si la page était 100 fois plus lourde (12 000 000 o), quel serait le temps de chargement ?

**Solution**

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

debit = 100_000_000
t1 = 120000 * 8 / debit
e1 = 15.0 * t1
print("page 120000 o : t =", fr(t1, 4), "s ; E = 15 W x t =", fr(e1, 4), "J")
t2 = 12000000 * 8 / debit
print("page 100x plus lourde : t =", fr(t2, 2), "s ; E =", fr(15.0 * t2, 2),
      "J")
print("vérification :", fr(e1 / t1, 0), "W = 15 W ?", round(e1 / t1) == 15)
```

$E = 15 \times 0{,}0096 = 0{,}144\,\text{J}$ ; page 100× plus lourde : $t = 0{,}96\,\text{s}$, $E = 14{,}4\,\text{J}$. Homogénéité : W × s = J ✓.

::: demonstration Énergie = puissance × temps
**Données.** $P = 15\,\text{W}$, $t = 0{,}0096\,\text{s}$.

**On cherche.** $E$.

**Raisonnement.** Démonstration directe.
**Étape 1.** $1\,\text{J} = 1\,\text{W} \times 1\,\text{s}$.
**Étape 2.** $E = 15 \times 0{,}0096 = 0{,}144\,\text{J}$.

**Conclusion.** Vérification : $0{,}144 / 0{,}0096 = 15\,\text{W}$ ✓. Analyse d'unités : J = W·s.

**Source.** [Direction interministérielle du numérique, *Référentiel général d'amélioration de l'accessibilité*, critères et tests](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
:::

## Exercice 6 — Audit RGAA automatisé d'une page

**Difficulté : 4/5**

Écrire en Python un mini-audit : sur un extrait HTML, compter les images, celles avec `alt`, les champs `input` et ceux avec un `label` associé. Quels ratios d'accessibilité obtient-on ? La page est-elle conforme ?

**Solution**

```python run
html = ('<html lang="fr"><body>'
        '<img src="a.png" alt="Convoyeur"><img src="b.png" alt="Robot a ventouses">'
        '<img src="c.png">'
        '<form><label for="x">Palettes</label><input id="x" type="number">'
        '<input id="y" type="text"></form>'
        '</body></html>')

import re
imgs = re.findall(r"<img ", html)
alts = re.findall(r'<img [^>]*alt="[^"]+"', html)
inputs = re.findall(r"<input ", html)
labels = re.findall(r'<label for="[^"]+"', html)
print("images :", len(imgs), "; avec alt :", len(alts), "; ratio :",
      round(100 * len(alts) / len(imgs)), "%")
print("champs :", len(inputs), "; avec label :", len(labels), "; ratio :",
      round(100 * len(labels) / len(inputs)), "%")
print("ces deux critères sont-ils respectés ?",
      len(alts) == len(imgs) and len(labels) == len(inputs))
```

2 images sur 3 ont un `alt` (67 %) et 1 champ sur 2 a un `label` (50 %). La page n'est **pas** conforme — il manque l'`alt` de la 3e image et le `label` du champ `y`.

::: demonstration Audit par expressions régulières
**Données.** Un extrait HTML.

**On cherche.** Les ratios d'attributs d'accessibilité.

**Raisonnement.** Démonstration directe.
**Étape 1.** `re.findall` compte les `<img`, les `<img … alt="…"`, les `<input`, les `<label for=…`.
**Étape 2.** Les ratios valent (avec alt / images) et (avec label / champs).

**Conclusion.** Ces deux points sont respectés si les deux ratios valent 100 %. Le référentiel compte beaucoup d'autres critères, et un humain doit encore juger si chaque texte est utile. Analyse d'unités : sans unité (pourcentages).

**Source.** [Direction interministérielle du numérique, *Référentiel général d'amélioration de l'accessibilité*, critères et tests](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
:::

## Exercice 7 — Tableau de bord complet et accessible de la cellule (exercice pivot : IHM)

**Difficulté : 5/5**

On veut le tableau de bord web de la cellule de palettisation (convoyeur, robot à ventouses, automate M221). La page doit être accessible, filtrer les défauts graves au clic et se charger vite. On mesure ses contrastes, sa taille et son temps de chargement.

![Tableau de bord de la cellule : page de 120 000 octets (HTML 45 000 + CSS 30 000 + JS 45 000 = 120 ko) chargée en 0,0096 s à 100 Mbit/s, énergie écran 15 W × 0,0096 s = 0,144 J ; contrastes #374151 = 10,31:1 conforme, alt et labels présents, navigation clavier ; le poste de supervision sert la page en HTTPS](img/06-pivot-cellule.svg)

1. Vérifier les attributs RGAA d'un extrait HTML (lang, alt, label) et calculer le ratio de contraste #374151 sur blanc.
2. Filtrer les défauts graves (gravité ≥ 3) des 3 palettes au « clic ».
3. Calculer la taille de la page (45 000 + 30 000 + 45 000 o), son temps de chargement à 100 Mbit/s et l'énergie de l'écran de 15 W. Convertir en SI avant de calculer et vérifier.

**Rappel.** En [2de](../informatique-seconde/09-ihm-web-objets-connectes-donnees-personnelles.md), vous avez construit des pages HTML avec formulaires ; ici, JavaScript rend la page réactive (événements) et le RGAA la rend accessible. Le calcul SI (bit/s, s, J) suit la règle du [chapitre 5](05-securisation-communications.md) : convertir avant de calculer (1 Mbit/s = $10^6$ bit/s, 1 ko = 1000 o).

**Solution**

```python run
import re

def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

# 1. RGAA : attributs + contraste
html = ('<html lang="fr"><body><img src="cellule.png" alt="Convoyeur et robot a ventouses">'
        '<form><label for="nb">Nombre de palettes</label>'
        '<input id="nb" type="number"></form></body></html>')
print("lang, alt, label présents :", 'lang="fr"' in html,
      'alt="Convoyeur' in html, '<label for="nb">' in html)

def luminance_relative(rgb):
    def canal(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)

def ratio(rgb1, rgb2):
    l1, l2 = luminance_relative(rgb1), luminance_relative(rgb2)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)

print("contraste #374151/blanc :",
      fr(ratio((0x37, 0x41, 0x51), (255, 255, 255)), 2), ":1 (>= 4,5 ?",
      ratio((0x37, 0x41, 0x51), (255, 255, 255)) >= 4.5, ")")

# 2. filtre des defauts graves
palettes = [
    {"id": 1, "defauts": []},
    {"id": 2, "defauts": [{"gravite": 3}]},
    {"id": 3, "defauts": [{"gravite": 4}, {"gravite": 2}]},
]
total = sum(1 for p in palettes for d in p["defauts"] if d["gravite"] >= 3)
print("défauts graves :", total)

# 3. taille, chargement, energie (SI)
t_page = 45000 + 30000 + 45000
debit = 100 * 1000 * 1000
t_s = t_page * 8 / debit
print("page :", t_page, "o =", fr(t_page / 1000, 0), "ko ; t =", fr(t_s, 4),
      "s ; E =", fr(15.0 * t_s, 4), "J")
print("vérification :", round(t_s * debit / 8), "o =", t_page, "?",
      round(t_s * debit / 8) == t_page)
```

1. `lang`, `alt`, `label` présents ✓ ; contraste 10,31:1 ≥ 4,5:1 ✓.
2. 2 défauts graves (palettes 2 et 3) ✓.
3. Page de 120 000 o = 120 ko ; $t = 0{,}0096\,\text{s}$ ; $E = 0{,}144\,\text{J}$ ✓ (homogène : bit ÷ bit/s = s, W × s = J).

::: demonstration Tableau de bord accessible complet
**Données.** Page de 120 000 o, réseau 100 Mbit/s, écran 15 W, 3 palettes avec défauts.

**On cherche.** Le bilan IHM + RGAA + SI.

**Raisonnement.** Démonstration directe.
**Étape 1.** Attributs RGAA vérifiés (lang, alt, label) ; contraste mesuré 10,31:1 ≥ 4,5.
**Étape 2.** Le clic filtre les défauts de gravité ≥ 3 : 2 défauts graves.
**Étape 3.** $t = 8 T_{\text{page}} / D = 0{,}0096\,\text{s}$ ; $E = 15 \times 0{,}0096 = 0{,}144\,\text{J}$, homogène en SI.

**Conclusion.** Page accessible, réactive et rapide : 120 000 o, 0,0096 s, 0,144 J. Analyse d'unités : o, bit/s, s, J, ratio sans unité.

**Source.** [Direction interministérielle du numérique, *Référentiel général d'amélioration de l'accessibilité*, critères et tests](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
:::

**Une IHM web réussie est réactive (événements), accessible (RGAA mesuré) et légère (taille et chargement calculés en SI) : voilà le tableau de bord de la cellule de palettisation.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. À quoi servent HTML, CSS et JavaScript ?
2. Que fait un gestionnaire d'événement ?
3. Quel contraste minimal faut-il pour un texte normal ?
4. À quoi sert l'élément `label` ?
5. Combien de temps faut-il pour charger 120 000 o à 100 Mbit/s ?

**Solution**

1. HTML décrit la structure, CSS la présentation et JavaScript les réactions. À revoir : [Le tableau de bord de la cellule de palettisation](#le-tableau-de-bord-de-la-cellule-de-palettisation).
2. Il lance une fonction quand un événement arrive, par exemple un clic. À revoir : [Les événements rendent la page vivante](#les-evenements-rendent-la-page-vivante).
3. 4,5 pour 1. À revoir : [Le ratio de contraste (WCAG)](#le-ratio-de-contraste-wcag).
4. À donner un nom à un champ de formulaire. À revoir : [Exercice 1 — Attributs RGAA d'une page](#exercice-1-attributs-rgaa-d-une-page).
5. $960\,000 / 10^8 = 0{,}0096\,\text{s}$. À revoir : [Exercice 4 — Taille de page et temps de chargement](#exercice-4-taille-de-page-et-temps-de-chargement).

## L'essentiel

- Une IHM web = **HTML** (structure) + **CSS** (présentation) + **JavaScript** (événements → mise à jour du DOM).
- Le **ratio de contraste** WCAG : $\boldsymbol{R = (L_{\max}+0{,}05)/(L_{\min}+0{,}05) \geq 4{,}5}$ (texte normal), $\geq 3$ en grand texte.
- RGAA : `lang`, `alt` sur chaque image, `label` sur chaque champ, navigation clavier.
- Taille et chargement : $\boldsymbol{T_{\text{page}} = T_{\text{HTML}} + T_{\text{CSS}} + T_{\text{JS}}}$ (o) et $\boldsymbol{t = 8\,T_{\text{page}}/D}$ (s), $\boldsymbol{E = P \times t}$ (J).
- Image mentale : la page est une scène de théâtre — HTML pose le décor, CSS habille les acteurs, JavaScript fait jouer la pièce au clic.
- En atelier : la page du tableau de bord pèse 120 ko et se charge en 0,0096 s à 100 Mbit/s. Son contraste est de 10,31:1.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Structurer une page | HTML (titres, tableaux, formulaires) | Ce que la notion représente |
| Mettre en page | CSS (couleurs, tailles) | idem |
| Rendre réactive | JavaScript : `addEventListener("click", …)` → DOM | Exemple travaillé |
| Mesurer la lisibilité | ratio WCAG ≥ 4,5:1 | Les formules, exercice 3 |
| Auditer l'accessibilité | lang, alt, label, clavier | Exercice 6 |
| Calculer chargement et énergie | $t = 8T_{\text{page}}/D$ s, $E = P \times t$ J | Exercices 4-5, SI |

# Ressources et liens

## Sources du cours

- [Direction interministérielle du numérique, *Référentiel général d'amélioration de l'accessibilité*, critères et tests](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/) : critères sur les images, les couleurs et les formulaires.
- [W3C, *Web Content Accessibility Guidelines 2.1*, en anglais](https://www.w3.org/TR/WCAG21/) : définition du rapport de contraste et des seuils.
- [Mozilla, *HTML*, documentation en français](https://developer.mozilla.org/fr/docs/Web/HTML) : éléments et attributs HTML.
- [Mozilla, *addEventListener*, documentation en français](https://developer.mozilla.org/fr/docs/Web/API/EventTarget/addEventListener) : gestion des événements.
- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : mise au point des programmes.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — HTML CSS JavaScript, événements et DOM, terminale NSI](https://www.youtube.com/results?search_query=HTML+CSS+JavaScript+evenements+DOM+NSI+terminale+cours)
- [YouTube — accessibilité RGAA, contraste WCAG, alt et label](https://www.youtube.com/results?search_query=accessibilite+RGAA+contraste+WCAG+alt+label+web+cours)
- [YouTube — calcul du ratio de contraste WCAG expliqué](https://www.youtube.com/results?search_query=calcul+ratio+contraste+WCAG+exemple+cours)
