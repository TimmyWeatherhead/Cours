---
id: Timmy-INF-WEB-CMIS-001
titre: "CSS : sélecteurs, cascade et mise en page"
niveau: debutant
classe: BAC+1
tags: [but-informatique, web, css, cascade, specificite, flexbox, grid, conception-adaptative]
ordre: 2
resume: Une feuille de style CSS dit comment afficher les éléments d'une page HTML. La cascade et la spécificité décident quelle règle gagne, le modèle de boîte fixe la taille de chaque élément, Flexbox et Grid les placent. Appliqué à la page du bon de travail WO-2026-014, ce cours calcule la largeur de chaque colonne sur la tablette de 800 px de l'atelier.
---

> **Fil rouge (développement web)** · **Référentiel : W3C CSS, Selectors Level 4, CSS Grid Layout Module Level 1, CSS Flexible Box Layout Module Level 1, Media Queries Level 4** · **Vient de** : [HTML sémantique](html-semantique.md), [Architecture hexagonale](../conception-logicielle/architecture-hexagonale.md) · **Sert à** : [Accessibilité et RGAA (référentiel général d'amélioration de l'accessibilité)](accessibilite-rgaa.md), [HTTP (protocole de transfert hypertexte) et API (interface de programmation) REST (transfert d'état de représentation)](http-api-rest.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 1 « Développer des applications informatiques simples » ; apprentissage critique « AC11.04 : Développer des interfaces utilisateurs » ; ressource R1.02 « Développement d'interfaces web » (semestre 1) ; référentiel du métier : W3C, Selectors Level 4 et CSS Grid Layout Module Level 1

# Ce que la méthode représente

## Le problème : une page juste, mais illisible sur la tablette

Le [cours précédent](html-semantique.md) a écrit la page « Bon de travail WO-2026-014 » en HTML. Son contenu est juste : la machine `PRESSE-03`, le budget de 480 min, les trois interventions et le formulaire. Mais le navigateur l'affiche avec ses réglages par défaut.

Sur la tablette de l'atelier, large de 800 px, tout s'empile en une longue colonne de petits caractères. Le technicien porte des gants. L'éclairage est fort. Il doit trouver le bouton du premier coup et lire le reste du budget d'un coup d'œil.

Le HTML dit **ce que sont** les éléments : un titre, une liste, un formulaire. Le **CSS** (Cascading Style Sheets, « feuilles de style en cascade ») dit **comment les afficher** : couleurs, tailles, marges, place sur l'écran.

Les deux langages vivent dans deux fichiers. La page relie sa feuille de style par la balise `<link rel="stylesheet" href="work-order.css">`, placée dans son `<head>`.

## Une règle CSS : sélecteur, propriété, valeur

Une feuille de style est une suite de **règles**. Chaque règle a deux parties.

- **Sélecteur.** Il désigne les éléments visés : `button` vise tous les boutons, `.alert` les éléments de classe `alert`.
- **Bloc de déclarations.** Entre accolades, des paires `propriété: valeur;`, par exemple `color: #DC2626;`.

```css
.alert {
  color: #DC2626;          /* alert red of the style guide */
  font-weight: bold;
}
```

Plusieurs règles peuvent viser le même élément et se contredire. La **cascade** est l'algorithme du W3C (World Wide Web Consortium, organisme qui normalise le Web) qui choisit alors la déclaration appliquée. Son critère principal, entre règles d'une même feuille, est la **spécificité** du sélecteur.

## Chaque élément est une boîte

Le navigateur dessine chaque élément comme un rectangle, la **boîte**. Elle a quatre zones emboîtées ; le schéma les montre de l'extérieur vers l'intérieur.

```mermaid
flowchart TB
    A["margin<br/>marge externe"] --> B["border<br/>bordure"]
    B --> C["padding<br/>marge interne"]
    C --> D["content<br/>contenu"]
```

**Sur le schéma.**

- **Contenu.** Le texte du bouton ou la valeur du champ ; c'est lui que règle `width` par défaut.
- **Marge interne.** L'espace entre le contenu et la bordure, coloré comme le fond de l'élément.
- **Bordure.** Le trait qui entoure l'élément.
- **Marge externe.** L'espace transparent qui écarte l'élément de ses voisins.
- **Interprétation.** La place occupée par un élément est la somme de ces zones, et non seulement sa largeur déclarée.

## Placer les boîtes : Flexbox et Grid

Par défaut, les boîtes de bloc s'empilent de haut en bas. Deux modes de mise en page du W3C les placent autrement.

- **Flexbox.** Il range des éléments sur **une ligne** (ou une colonne) et partage la place qui reste : la rangée du formulaire.
- **Grid.** Il découpe une zone en **lignes et colonnes** : la page avec sa colonne principale et son encadré du budget.

Enfin, la **conception adaptative** (*responsive design*) change la mise en page selon la largeur de l'écran. La même page sert sur un téléphone de 360 px et sur la tablette de 800 px.

# Les règles et les outils

## Règle 1 — La spécificité se calcule comme un triplet

Selectors Level 4 définit la **spécificité** d'un sélecteur par trois nombres $(a\,;\,b\,;\,c)$.

- **$a$.** Le nombre de sélecteurs d'identifiant : `#record-form`.
- **$b$.** Le nombre de sélecteurs de classe (`.alert`), d'attribut (`[type="number"]`) et de pseudo-classe (`:hover`).
- **$c$.** Le nombre de sélecteurs de type (`button`, `li`) et de pseudo-éléments (`::before`).

Une **pseudo-classe** désigne un état de l'élément (`:hover`, survolé par le pointeur). Un **pseudo-élément** désigne une partie de l'élément (`::before`, avant son contenu). Un **combinateur** relie deux sélecteurs : l'espace veut dire « à l'intérieur de », `>` « enfant direct de ».

Le sélecteur universel `*` et les combinateurs (espace, `>`, `+`, `~`) ne comptent pas. Deux triplets se comparent comme des mots dans le dictionnaire : d'abord $a$, puis $b$ en cas d'égalité, puis $c$.

**Ce que cela représente.**

- **Données.** Le sélecteur `.record-form button:hover`.
- **Méthode.** Une classe et une pseudo-classe donnent $b = 2$, un type donne $c = 1$, aucun identifiant : $a = 0$.
- **Résultat.** La spécificité vaut $(a\,;\,b\,;\,c) = (0\,;\,2\,;\,1)$.
- **Interprétation.** Ce sélecteur l'emporte sur `form button`, de spécificité $(0\,;\,0\,;\,2)$, car $b = 2 > 0$.

À spécificité égale, la règle écrite **la dernière** gagne. Une déclaration suivie de `!important`, ou un attribut `style` dans le HTML, passent avant tout le reste : on les évite.

Le calcul se programme. Le triplet est un **objet-valeur** au sens du [cours sur les agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md) : immuable, comparé par sa valeur.

```python
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Specificity:
    """Value object (a ; b ; c) of Selectors Level 4."""
    ids: int
    classes: int
    types: int
```

L'option `order=True` compare les champs dans l'ordre $a$, $b$, $c$, celui du dictionnaire. L'exercice 1 programme le comptage. Il ne traite pas `:is()`, `:not()` ni `:where()`, qui ont leurs propres règles.

## Règle 2 — Le modèle de boîte : `box-sizing`

Par défaut (`box-sizing: content-box`), la propriété `width` ne règle que le contenu. La largeur occupée $L$ d'une boîte, sans ses marges externes, vaut alors :

$$L = w + 2p + 2e$$

Ici $w$ est la largeur déclarée, $p$ la marge interne et $e$ l'épaisseur de bordure, de chaque côté. Avec `box-sizing: border-box`, `width` règle la boîte jusqu'à la bordure comprise : $L = w$, tant que $w \geq 2p + 2e$ (le contenu ne peut pas avoir une largeur négative).

**Ce que cela représente.**

- **Données.** Le bouton « Enregistrer » : $w = 144$ px, $p = 16$ px, $e = 2$ px.
- **Méthode.** En `content-box`, on ajoute les deux côtés : $L = 144 + 2 \times 16 + 2 \times 2 = 180$ px.
- **Résultat.** En `border-box`, $L = w = 144$ px, soit 36 px de moins.
- **Interprétation.** Avec `border-box`, la largeur écrite est celle que l'on voit : les calculs de colonnes deviennent simples.

On écrit donc, en tête de toute feuille de style :

```css
*, *::before, *::after {
  box-sizing: border-box;
}
```

## Règle 3 — Les unités : `px`, `rem` et `%`

Une longueur CSS a toujours une unité. Trois suffisent pour ce cours.

- **`px`.** Le pixel CSS, unité de référence fixée par le navigateur (pas nécessairement un point de l'écran) ; la tablette fait 800 px de large.
- **`rem`.** La taille de police de l'élément racine `html`, 16 px par défaut dans les navigateurs : `1rem` vaut 16 px.
- **`%`.** Une fraction de la taille du parent : `width: 75%` occupe les trois quarts de la boîte qui contient l'élément.

La conversion est une situation de [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md), de coefficient la taille de police racine $f_r$ :

$$x_{\text{px}} = x_{\text{rem}} \times f_r$$

**Ce que cela représente.**

- **Données.** La hauteur minimale du bouton, `min-height: 2.75rem`, et $f_r = 16$ px.
- **Méthode.** On multiplie par le coefficient : $2{,}75 \times 16 = 44$ px.
- **Résultat.** Le bouton mesure au moins $44$ px de haut ; si le technicien règle $f_r = 20$ px, il en mesure $2{,}75 \times 20 = 55$.
- **Interprétation.** 44 px est la taille de cible du critère 2.5.5 (niveau le plus exigeant) des règles d'accessibilité du W3C (`WCAG 2.1`). En `rem`, le bouton grandit avec la police choisie.

On écrit les tailles de texte et les espacements en `rem`, les largeurs relatives en `%` ou en `fr` (règle 5). Le `px` reste pour les bordures fines.

## Règle 4 — Flexbox : une ligne qui partage la place restante

On déclare `display: flex` sur le **conteneur**. Ses enfants deviennent des **éléments flexibles**, rangés sur une ligne. La propriété `gap` fixe l'écart entre deux éléments. Un élément avec `flex: 1` prend la place qui reste.

La propriété `flex-wrap: wrap` autorise le passage à la ligne quand la place manque. La propriété `align-items: end` aligne le bas des éléments : champs et bouton restent alignés sous leurs étiquettes.

```css
.record-form {
  display: flex;
  flex-wrap: wrap;        /* go to the next line if too narrow */
  gap: 1rem;
  align-items: end;
}
.record-form .comment { flex: 1; }
```

Pour $n$ éléments sur une ligne de largeur $W$, il y a $n - 1$ écarts $g$. Si un seul élément a `flex: 1` et que tous tiennent sur la ligne, il reçoit la largeur :

$$L_{\text{flex}} = W - \sum L_{\text{fixes}} - (n - 1)\,g$$

**Ce que cela représente.**

- **Données.** Ligne de $W = 496$ px ; champ durée de 128 px (`8rem`), bouton de 144 px (`9rem`), $g = 16$ px, $n = 3$ éléments.
- **Méthode.** $L_{\text{flex}} = 496 - 128 - 144 - 2 \times 16$.
- **Résultat.** Le champ commentaire mesure $L_{\text{flex}} = 192$ px.
- **Interprétation.** Si la ligne rétrécit, seul le commentaire perd de la place ; sous sa largeur minimale, `flex-wrap` l'envoie à la ligne.

## Règle 5 — Grid : des colonnes en fractions `fr`

On déclare `display: grid` sur le conteneur, puis ses colonnes avec `grid-template-columns`. L'unité **`fr`** (fraction) partage l'**espace libre** : la largeur du conteneur, moins les écarts et les colonnes de taille fixe.

$$1\,\text{fr} = \frac{W - (k - 1)\,g - \sum L_{\text{fixes}}}{\sum f_i}$$

Ici $k$ est le nombre de colonnes et $f_i$ le nombre de fractions de la colonne $i$. Cette formule vaut quand le contenu de chaque colonne tient dans sa part.

```css
.work-order-page {
  display: grid;
  grid-template-columns: 2fr 1fr;   /* interventions | budget */
  gap: 1.5rem;
  padding: 0 1rem;
}
```

**Ce que cela représente.**

- **Données.** Tablette de 800 px, marge interne de 16 px de chaque côté : $W = 800 - 2 \times 16 = 768$ px ; $g = 24$ px (`1.5rem`) ; colonnes `2fr 1fr`.
- **Méthode.** $1\,\text{fr} = \dfrac{768 - 24}{2 + 1} = \dfrac{744}{3} = 248$ px.
- **Résultat.** Colonne principale : $2 \times 248 = 496$ px ; encadré du budget : $248$ px.
- **Interprétation.** La ligne du formulaire de la règle 4 dispose donc de 496 px : les deux calculs s'enchaînent.

```python run
from dataclasses import dataclass
from fractions import Fraction

TABLET_WIDTH_PX = 800
PAGE_PADDING_PX = 16
GRID_GAP_PX = 24
MAIN_ASIDE_SHARES = (2, 1)


@dataclass(frozen=True)
class GridTemplate:
    """Value object: the fr shares of the columns and the gap between them."""
    fractions: tuple[int, ...]
    gap_px: int

    def __post_init__(self) -> None:
        if not self.fractions or min(self.fractions) <= 0:
            raise ValueError("chaque colonne doit avoir au moins 1 fr")

    def track_widths(self, container_px: int) -> list[Fraction]:
        gaps_px = (len(self.fractions) - 1) * self.gap_px
        free_px = container_px - gaps_px
        one_fr = Fraction(free_px, sum(self.fractions))
        return [share * one_fr for share in self.fractions]


content_width = TABLET_WIDTH_PX - 2 * PAGE_PADDING_PX
page_grid = GridTemplate(fractions=MAIN_ASIDE_SHARES, gap_px=GRID_GAP_PX)
main_width, aside_width = page_grid.track_widths(content_width)
print(f"Largeur utile : {content_width} px")
print(f"Colonne principale : {main_width} px ; encadré : {aside_width} px")
```

## Règle 6 — Mobile d'abord, `@media` et variables CSS

Une **requête média** `@media (min-width: …)` applique ses règles seulement si l'écran est assez large. En **mobile d'abord** (*mobile first*), on commence par le petit écran : une colonne. Puis on enrichit la mise en page pour les écrans plus larges.

```css
:root {
  --color-text: #1F2937;
  --color-background: #FFFFFF;
  --color-accent: #2563EB;
  --color-alert: #DC2626;
}
.work-order-page { display: grid; gap: 1.5rem; }   /* one column */
@media (min-width: 37.5rem) {                       /* 600 px */
  .work-order-page { grid-template-columns: 2fr 1fr; }
}
```

Une **variable CSS** (propriété personnalisée) commence par deux tirets et se lit avec `var()` : `color: var(--color-alert);`. Les quatre couleurs de la charte sont écrites une seule fois.

**Ce que cela représente.**

- **Données.** Seuil de `37.5rem`, avec $f_r = 16$ px dans une requête média ; téléphone de 360 px, tablette de 800 px.
- **Méthode.** Le seuil vaut $37{,}5 \times 16 = 600$ px ; or $360 < 600 \leq 800$.
- **Résultat.** Une colonne de $360 - 2 \times 16 = 328$ px sur le téléphone ; deux colonnes, $496$ et $248$ px, sur la tablette.
- **Interprétation.** Une seule feuille de style sert aux deux écrans ; changer une couleur de la charte se fait sur une ligne.

## Tableau des termes

| Terme | Définition | Exemple (page `WO-2026-014`) |
|---|---|---|
| Règle CSS | sélecteur suivi d'un bloc de déclarations | `.alert { color: #DC2626; }` |
| Spécificité | triplet $(a\,;\,b\,;\,c)$ : identifiants, classes, types | `.record-form button` : $(0\,;\,1\,;\,1)$ |
| Cascade | choix de la déclaration appliquée : importance, spécificité, ordre | la dernière règle gagne à égalité |
| Modèle de boîte | contenu, marge interne, bordure, marge externe | bouton de 144 px en `border-box` |
| `rem` | taille de police de la racine | `2.75rem` = 44 px |
| Flexbox | mise en page sur une ligne | rangée du formulaire |
| Grid, `fr` | mise en page en grille, fraction de l'espace libre | `2fr 1fr` : 496 et 248 px |
| Requête média | règles réservées à une largeur d'écran | `@media (min-width: 37.5rem)` |
| Variable CSS | valeur nommée, lue par `var()` | `--color-accent` |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Agrégat WorkOrder<br/>budget 480 min"] --> B["Service RecordIntervention<br/>cas d'utilisation"]
    B --> C["Page HTML<br/>adaptateur primaire"]
    C --> D["Feuille CSS<br/>mise en page"]
    D --> E["Accessibilité RGAA<br/>contraste et clavier"]
    C --> F["API HTTP<br/>codes 201, 422"]
```

La page HTML est un **adaptateur primaire** de l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md) : elle appelle le service `RecordIntervention`, jamais l'agrégat directement. La feuille de style appartient à cet adaptateur. Le domaine ne connaît ni les couleurs ni les colonnes.

En sens inverse, le CSS ne contient aucune règle métier. La jauge du budget affiche `width: 75%`, mais ce pourcentage vient du bon de travail, $\frac{360}{480} = 0{,}75$, calculé par le code Python de l'adaptateur.

Le cours suivant, [Accessibilité et RGAA](accessibilite-rgaa.md), vérifiera les couleurs de la charte. Le gris `#9CA3AF`, absent des variables ci-dessus, y échouera au contraste.

# Exemple travaillé

Le service informatique de la PME (petite et moyenne entreprise) met en page le bon `WO-2026-014` pour la tablette de 800 px. On suit la feuille de style dans l'ordre où elle s'écrit.

**Étape 1 — Les fondations.** On déclare les variables de la charte et `box-sizing: border-box` pour toutes les boîtes (règles 2 et 6). La police racine reste à 16 px.

**Étape 2 — La grille de la page.** La requête média s'applique, car $800 \geq 600$ px. La grille `2fr 1fr` donne une colonne principale de 496 px et un encadré de 248 px (règle 5).

**Étape 3 — La rangée du formulaire.** Dans les 496 px, Flexbox range le champ durée (128 px), le commentaire et le bouton (144 px). Le commentaire reçoit $496 - 128 - 144 - 32 = 192$ px (règle 4).

**Étape 4 — La jauge du budget.** L'encadré a une marge interne de 16 px ; en `border-box`, son contenu mesure $248 - 32 = 216$ px. La jauge pleine fait 100 % de ce contenu, sa partie colorée 75 %.

**Ce que cela représente.**

- **Données.** Encadré de 248 px, marge interne de 16 px ; budget de 480 min, interventions de 90, 150 et 120 min.
- **Méthode.** Total $90 + 150 + 120 = 360$ min, puis $\frac{360}{480} = 0{,}75$ et $0{,}75 \times 216 = 162$ px.
- **Résultat.** La partie colorée de la jauge mesure $162$ px ; il reste $480 - 360 = 120$ min.
- **Interprétation.** Le technicien voit d'un coup d'œil qu'un quart du budget reste disponible.

Le code de l'adaptateur tire le pourcentage du domaine, puis la mise en page le place. Le domaine ne voit jamais un pixel.

```python run
from dataclasses import dataclass
from fractions import Fraction

TABLET_WIDTH_PX = 800
PAGE_PADDING_PX = 16
GRID_GAP_PX = 24
MAIN_ASIDE_SHARES = (2, 1)
FLEX_GAP_PX = 16
FLEX_ITEM_COUNT = 3
DURATION_FIELD_PX = 128
BUTTON_PX = 144
ASIDE_PADDING_PX = 16
PERCENT = 100
BUDGET_MINUTES = 480
INTERVENTION_MINUTES = (90, 150, 120)


@dataclass(frozen=True)
class WorkOrderView:
    """View model built by the web adapter from the domain."""
    order_id: str
    budget_minutes: int
    total_minutes: int

    def __post_init__(self) -> None:
        if self.budget_minutes <= 0:
            raise ValueError("le budget doit être positif")

    def used_percent(self) -> int:
        return self.total_minutes * PERCENT // self.budget_minutes

    def remaining_minutes(self) -> int:
        return self.budget_minutes - self.total_minutes


def fr_widths(container_px: int, shares: tuple[int, ...],
              gap_px: int) -> list[Fraction]:
    free_px = container_px - (len(shares) - 1) * gap_px
    one_fr = Fraction(free_px, sum(shares))
    return [share * one_fr for share in shares]


view = WorkOrderView("WO-2026-014", budget_minutes=BUDGET_MINUTES,
                     total_minutes=sum(INTERVENTION_MINUTES))
content_width = TABLET_WIDTH_PX - 2 * PAGE_PADDING_PX
main_width, aside_width = fr_widths(content_width, MAIN_ASIDE_SHARES,
                                    GRID_GAP_PX)
flex_gaps = (FLEX_ITEM_COUNT - 1) * FLEX_GAP_PX
comment_width = main_width - DURATION_FIELD_PX - BUTTON_PX - flex_gaps
gauge_width = aside_width - 2 * ASIDE_PADDING_PX
filled_width = gauge_width * view.used_percent() // PERCENT
print(f"Colonnes : {main_width} px et {aside_width} px")
print(f"Champ commentaire : {comment_width} px")
print(f"Jauge : {view.used_percent()} % de {gauge_width} px "
      f"= {filled_width} px")
print(f"Reste : {view.remaining_minutes()} min")
```

# Pièges classiques

> **Piège classique** : gagner la cascade avec un identifiant ou `!important`. Le sélecteur `#record-form button`, de spécificité $(1\,;\,0\,;\,1)$, bat toutes les classes de la feuille.
>
> Pour changer le bouton ensuite, il faudra un autre identifiant ou un `!important`, et la feuille devient une course à la surenchère.
>
> Moyen de détection : calculer la spécificité de chaque sélecteur (règle 1) ; dans une feuille saine, $a = 0$ partout.

> **Piège n°2** : oublier `box-sizing: border-box`. Le bouton déclaré à 144 px en occupe 180, et la rangée du formulaire déborde ou passe à la ligne.
>
> Sur un grand écran, rien ne se voit. Le défaut apparaît sur la tablette de 800 px.
>
> Moyen de détection : l'inspecteur du navigateur affiche la boîte de chaque élément ; comparer sa largeur à la valeur déclarée.

> **Piège n°3** : écrire la mise en page du grand écran d'abord, puis la défaire avec `@media (max-width: …)`. Les règles s'annulent les unes les autres.
>
> Chaque nouvel écran demande de nouvelles exceptions. Et le téléphone hérite de la grille `2fr 1fr` : un encadré de $\frac{328 - 24}{3} \approx 101$ px, trop étroit pour la jauge.
>
> Moyen de détection : sans aucune requête média, la page doit déjà se lire en une colonne sur 360 px.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quelle règle colore le bouton ?

La feuille de style de la page contient ces quatre règles, dans cet ordre. Toutes visent le bouton `<button type="submit" class="btn-primary">` du formulaire `<form id="record-form" class="record-form">`.

```css
#record-form button       { background: var(--color-text); }
button                    { background: #9CA3AF; }
.record-form .btn-primary { background: var(--color-accent); }
form button[type="submit"] { background: var(--color-alert); }
```

1. Calculez la spécificité de chaque sélecteur.
2. Dites quelle couleur prend le bouton, puis comment obtenir l'accent `#2563EB` sans `!important`.

**Solution.**

Les spécificités valent $(1\,;\,0\,;\,1)$, $(0\,;\,0\,;\,1)$, $(0\,;\,2\,;\,0)$ et $(0\,;\,1\,;\,2)$. Le premier sélecteur a seul un identifiant : il gagne, et le bouton prend la couleur du texte `#1F2937`.

On remplace `#record-form button` par `.record-form button`, de spécificité $(0\,;\,1\,;\,1)$. La règle `.record-form .btn-primary`, en $(0\,;\,2\,;\,0)$, l'emporte alors, et le bouton prend l'accent.

::: demonstration

**Données.** Quatre sélecteurs ; ordre de comparaison de la règle 1 : $a$, puis $b$, puis $c$.

**On cherche.** Le sélecteur de plus grande spécificité.

**Raisonnement.** Démonstration directe : on calcule chaque triplet, puis on les compare dans l'ordre du dictionnaire.

**Étape 1, les triplets.** On compte identifiants, classes et types dans chaque sélecteur.

:::: calcul Spécificité des quatre sélecteurs
- [4] On rappelle que l'attribut `[type="submit"]` compte comme une classe, et qu'un combinateur ne compte pas.
- [3] `#record-form button` : un identifiant, un type, soit $(1\,;\,0\,;\,1)$.
- [3] `button` : un type, soit $(0\,;\,0\,;\,1)$.
- [3] `.record-form .btn-primary` : deux classes, soit $(0\,;\,2\,;\,0)$.
- [3] `form button[type="submit"]` : deux types et un attribut, soit $(0\,;\,1\,;\,2)$.
- [2] On compare d'abord $a$ : seul le premier sélecteur a $a = 1 > 0$.
- [1] Résultat : le maximum est $(1\,;\,0\,;\,1)$.

::::

**Étape 2, la correction.** Sans identifiant, $a = 0$ pour les quatre sélecteurs. On compare alors $b$, qui vaut $2$ pour `.record-form .btn-primary`, $1$ pour `.record-form button` et `form button[type="submit"]`, $0$ pour `button` :

$$2 > 1 > 0$$

La règle `.record-form .btn-primary`, avec $b = 2$, gagne donc, quel que soit son rang dans la feuille.

**Conclusion.** Le bouton prend `#1F2937` à cause de $(1\,;\,0\,;\,1)$ ; en remplaçant l'identifiant par la classe, il prend l'accent `#2563EB`.

:::

```python run
import re
from dataclasses import dataclass

COMBINATORS = r"\s*[\s>+~]\s*"
ID_SELECTOR = r"#[\w-]+"
CLASS_LIKE = r"\.[\w-]+|\[[^\]]+\]|(?<!:):[\w-]+"
TYPE_SELECTOR = r"[a-zA-Z][\w-]*"


@dataclass(frozen=True, order=True)
class Specificity:
    """Value object (a ; b ; c) of Selectors Level 4."""
    ids: int
    classes: int
    types: int


def specificity(selector: str) -> Specificity:
    ids = classes = types = 0
    for compound in re.split(COMBINATORS, selector.strip()):
        ids += len(re.findall(ID_SELECTOR, compound))
        classes += len(re.findall(CLASS_LIKE, compound))
        types += 1 if re.match(TYPE_SELECTOR, compound) else 0
    return Specificity(ids, classes, types)


def winner(rules: list[tuple[str, str]]) -> str:
    """Highest specificity wins; the later rule wins a tie."""
    ranked = [(specificity(selector), rank, color)
              for rank, (selector, color) in enumerate(rules)]
    return max(ranked)[-1]


before = [("#record-form button", "#1F2937"), ("button", "#9CA3AF"),
          (".record-form .btn-primary", "#2563EB"),
          ('form button[type="submit"]', "#DC2626")]
after = [(".record-form button", "#1F2937")] + before[1:]
column_width = max(len(selector) for selector, _ in before)
for selector, _ in before:
    spec = specificity(selector)
    print(f"{selector:{column_width}}  "
          f"({spec.ids} ; {spec.classes} ; {spec.types})")
print(f"Couleur appliquée : {winner(before)}")
print(f"Après correction : {winner(after)}")
```

## Exercice 2 — Le champ commentaire qui rétrécit

La rangée du formulaire mesure 496 px. Elle contient le champ durée (128 px dans tous les cas), le champ commentaire (`flex: 1`) et le bouton, avec `gap: 1rem`. Le bouton a `width: 9rem`, `padding: 0 1rem` et une bordure de 2 px. La police racine vaut 16 px.

1. Calculez la largeur occupée par le bouton, avec et sans `box-sizing: border-box`.
2. Déduisez-en la largeur du champ commentaire dans les deux cas.

**Solution.**

En `content-box`, le bouton occupe $144 + 32 + 4 = 180$ px, et le commentaire $496 - 128 - 180 - 32 = 156$ px. En `border-box`, le bouton occupe 144 px et le commentaire 192 px. L'oubli de `border-box` coûte 36 px au champ de saisie.

::: demonstration

**Données.** $W = 496$ px ; champ durée 128 px ; $w = 9$ rem, $p = 1$ rem, $e = 2$ px ; $g = 1$ rem ; $f_r = 16$ px ; $n = 3$ éléments.

**On cherche.** La largeur $L_b$ du bouton et la largeur $L_c$ du commentaire.

**Raisonnement.** Raisonnement par disjonction de cas : la valeur de `box-sizing` est soit `content-box`, soit `border-box` ; ces deux cas couvrent toutes les possibilités.

**Étape 1, les conversions.** D'après la règle 3, on multiplie chaque longueur en `rem` par $f_r$ :

$$w = 9 \times 16 = 144\ \text{px}$$

De même, $p = 1 \times 16 = 16$ px et $g = 16$ px.

**Étape 2, les deux cas.** On applique la règle 2 au bouton, puis la règle 4 au commentaire.

:::: calcul Bouton et commentaire selon box-sizing
- [3] Cas `content-box` : la règle 2 donne $L_b = w + 2p + 2e$.
- [4] Application numérique : $L_b = 144 + 2 \times 16 + 2 \times 2 = 144 + 32 + 4 = 180$ px.
- [3] La règle 4, avec $n - 1 = 2$ écarts, donne $L_c = W - 128 - L_b - 2g$.
- [4] Application numérique : $L_c = 496 - 128 - 180 - 32 = 156$ px.
- [3] Cas `border-box` : la bordure et la marge interne sont comprises dans $w$, donc $L_b = w = 144$ px.
- [4] Application numérique : $L_c = 496 - 128 - 144 - 32 = 192$ px.
- [2] Écart entre les deux cas : $192 - 156 = 36$ px, soit $2p + 2e$.
- [1] Résultat :

  $$L_c = 156\ \text{px en content-box} \qquad L_c = 192\ \text{px en border-box}$$

::::

**Conclusion.** Le bouton occupe 180 px ou 144 px ; le champ commentaire mesure 156 px sans `border-box` et 192 px avec.

:::

```python run
from dataclasses import dataclass

ROOT_FONT_PX = 16
ROW_PX = 496
DURATION_FIELD_PX = 128
FLEX_GAP_REM = 1
FLEX_ITEM_COUNT = 3


@dataclass(frozen=True)
class Box:
    """Value object: a box declared in rem, with its border in px."""
    width_rem: float
    padding_rem: float
    border_px: int

    def outer_px(self, border_box: bool) -> int:
        width = round(self.width_rem * ROOT_FONT_PX)
        if border_box:
            return width
        padding = round(self.padding_rem * ROOT_FONT_PX)
        return width + 2 * padding + 2 * self.border_px


button = Box(width_rem=9, padding_rem=1, border_px=2)
flex_gaps = (FLEX_ITEM_COUNT - 1) * FLEX_GAP_REM * ROOT_FONT_PX
for border_box in (False, True):
    label = "border-box" if border_box else "content-box"
    button_px = button.outer_px(border_box)
    comment_px = ROW_PX - DURATION_FIELD_PX - button_px - flex_gaps
    print(f"{label:<11} : bouton {button_px} px, "
          f"commentaire {comment_px} px")
```

## Exercice 3 — La page du bon sur le téléphone et la tablette (exercice pivot : mise en page adaptative)

La page `.work-order-page` a une marge interne de `1rem` de chaque côté. Elle suit la feuille mobile d'abord de la règle 6 : une colonne, puis `2fr 1fr` avec `gap: 1.5rem` à partir de `37.5rem`. L'encadré du budget doit mesurer au moins `15rem` pour que la jauge reste lisible avec des gants.

1. Donnez les largeurs des colonnes sur un téléphone de 360 px et sur la tablette de 800 px.
2. Vérifiez la contrainte de l'encadré sur la tablette.
3. Écrivez trois tests Python de ces résultats.

**Solution.**

Sur le téléphone, $360 < 600$ : une seule colonne de $360 - 32 = 328$ px. Sur la tablette, $800 \geq 600$ : deux colonnes de 496 px et 248 px. L'encadré exige $15 \times 16 = 240$ px, et $248 \geq 240$ : la contrainte est tenue, avec 8 px de marge.

::: demonstration

**Données.** Marge interne $m = 16$ px de chaque côté ; seuil $37{,}5$ rem ; $g = 1{,}5$ rem ; colonnes `2fr 1fr` ; minimum de l'encadré $15$ rem ; $f_r = 16$ px ; écrans de 360 et 800 px.

**On cherche.** Les largeurs de colonnes sur chaque écran, puis la comparaison de l'encadré à son minimum.

**Raisonnement.** Raisonnement par disjonction de cas : la largeur $E$ de l'écran est soit inférieure au seuil, soit supérieure ou égale ; ces deux cas couvrent tous les écrans.

**Étape 1, le seuil.** D'après la règle 3, on convertit le seuil en pixels :

$$37{,}5 \times 16 = 600\ \text{px}$$

**Étape 2, les deux cas.** On calcule la largeur utile $W = E - 2m$, puis les colonnes.

:::: calcul Colonnes sur le téléphone et la tablette
- [3] Cas $E = 360 < 600$ : la requête média ne s'applique pas, la grille a une colonne.
- [4] Largeur utile : $W = 360 - 2 \times 16 = 328$ px, et une colonne unique occupe toute la largeur utile.
- [3] Cas $E = 800 \geq 600$ : la grille passe à `2fr 1fr`, avec $g = 1{,}5 \times 16 = 24$ px.
- [4] Largeur utile : $W = 800 - 2 \times 16 = 768$ px ; espace libre : $768 - 24 = 744$ px.
- [3] La règle 5 donne $1\,\text{fr} = \dfrac{744}{2 + 1} = 248$ px.
- [2] Colonnes : $2 \times 248 = 496$ px et $1 \times 248 = 248$ px.
- [4] Contrôle : $496 + 24 + 248 = 768$ px, la largeur utile.
- [1] Résultat : $328$ px sur le téléphone ; $496$ et $248$ px sur la tablette.

::::

**Étape 3, la contrainte.** Le minimum de l'encadré vaut $15 \times 16 = 240$ px. Or :

$$248 - 240 = 8 > 0$$

L'encadré est donc assez large sur la tablette. Sur le téléphone, il occupe toute la colonne de 328 px, plus large que 240 px.

**Conclusion.** Le téléphone affiche une colonne de 328 px ; la tablette, deux colonnes de 496 px et 248 px ; l'encadré dépasse son minimum de 240 px de 8 px.

:::

```python run
from dataclasses import dataclass
from fractions import Fraction

ROOT_FONT_PX = 16
PAGE_PADDING_PX = 16
BREAKPOINT_REM = Fraction(75, 2)
GAP_REM = Fraction(3, 2)
ASIDE_MIN_REM = 15
PHONE_PX = 360
TABLET_PX = 800


@dataclass(frozen=True)
class ResponsiveGrid:
    """Mobile first: one column, then 2fr 1fr past the breakpoint."""
    shares: tuple[int, ...] = (2, 1)

    def columns(self, screen_px: int) -> list[Fraction]:
        width = screen_px - 2 * PAGE_PADDING_PX
        breakpoint_px = BREAKPOINT_REM * ROOT_FONT_PX
        if screen_px < breakpoint_px:
            return [Fraction(width)]
        gap = GAP_REM * ROOT_FONT_PX
        free = width - (len(self.shares) - 1) * gap
        one_fr = free / sum(self.shares)
        return [share * one_fr for share in self.shares]


grid = ResponsiveGrid()


def test_phone_has_one_column():
    assert grid.columns(PHONE_PX) == [328]


def test_tablet_has_two_columns():
    assert grid.columns(TABLET_PX) == [496, 248]


def test_aside_is_wide_enough():
    aside = grid.columns(TABLET_PX)[-1]
    assert aside >= ASIDE_MIN_REM * ROOT_FONT_PX


tests = [test_phone_has_one_column, test_tablet_has_two_columns,
         test_aside_is_wide_enough]
for test in tests:
    test()
print(f"Téléphone : {grid.columns(PHONE_PX)[0]} px")
print("Tablette : " + " et ".join(
    f"{width} px" for width in grid.columns(TABLET_PX)))
print(f"{len(tests)} tests réussis")
```

# Ce qu'il faut retenir

- Le HTML dit ce que sont les éléments, le CSS comment les afficher ; une règle CSS est un sélecteur suivi de déclarations.

- La spécificité est un triplet (identifiants ; classes, attributs, pseudo-classes ; types), comparé dans l'ordre du dictionnaire ; à égalité, la dernière règle gagne.

  - $\boldsymbol{(a\,;\,b\,;\,c)}$, avec $a = 0$ dans une feuille saine

- Avec `box-sizing: border-box`, la largeur déclarée est la largeur occupée ; sinon on ajoute marges internes et bordures.

  - $\boldsymbol{L = w + 2p + 2e}$ en `content-box`

- `1rem` vaut la taille de police racine, 16 px par défaut ; `%` se rapporte au parent.

- Flexbox range sur une ligne, Grid en grille ; `fr` partage l'espace libre (ici, sans colonne de taille fixe).

  - $\boldsymbol{1\,\text{fr} = \dfrac{W - (k - 1)\,g}{\sum f_i}}$

- Mobile d'abord : une colonne sans requête média, puis `@media (min-width: …)` ; les couleurs de la charte dans des variables CSS.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir quelle règle s'applique | spécificité $(a\,;\,b\,;\,c)$, puis ordre d'écriture | Règle 1, exercice 1 |
| Éviter une surenchère de sélecteurs | classes seulement, pas d'identifiant ni de `!important` | Pièges |
| Obtenir la largeur déclarée | `box-sizing: border-box` sur toutes les boîtes | Règle 2, exercice 2 |
| Convertir une longueur | $x_{\text{px}} = x_{\text{rem}} \times f_r$ | Règle 3 |
| Ranger un formulaire sur une ligne | `display: flex`, `gap`, `flex: 1` | Règle 4 |
| Découper la page en colonnes | `display: grid`, `grid-template-columns: 2fr 1fr` | Règle 5 |
| Adapter la page à l'écran | mobile d'abord, `@media (min-width: 37.5rem)` | Règle 6, exercice 3 |
| Garder la charte en un seul endroit | variables `--color-…` et `var()` | Règle 6 |

# Ressources et liens

- [W3C, *Selectors Level 4*, calcul de la spécificité](https://www.w3.org/TR/selectors-4/#specificity-rules)
- [W3C, *CSS Cascading and Inheritance Level 4*](https://www.w3.org/TR/css-cascade-4/)
- [W3C, *CSS Grid Layout Module Level 1*](https://www.w3.org/TR/css-grid-1/)
- [W3C, *CSS Flexible Box Layout Module Level 1*](https://www.w3.org/TR/css-flexbox-1/)
- [W3C, *Media Queries Level 4*](https://www.w3.org/TR/mediaqueries-4/)
- [W3C, *CSS Custom Properties for Cascading Variables Module Level 1*](https://www.w3.org/TR/css-variables-1/)
- [W3C, `WCAG 2.1`, critère 2.5.5 « Target Size »](https://www.w3.org/TR/WCAG21/#target-size)
- [Service de validation CSS du W3C](https://jigsaw.w3.org/css-validator/)
- [MDN (Mozilla Developer Network), la spécificité CSS (en français)](https://developer.mozilla.org/fr/docs/Web/CSS/Guides/Cascade/Specificity)
- [MDN, le modèle de boîte (en français)](https://developer.mozilla.org/fr/docs/Learn_web_development/Core/Styling_basics/Box_model)
- [Martin Fowler, *Presentation Domain Data Layering*](https://martinfowler.com/bliki/PresentationDomainDataLayering.html)
- [Alistair Cockburn, *Hexagonal Architecture*](https://alistair.cockburn.us/hexagonal-architecture/)
- [Documentation Python : `dataclasses`, instances figées et comparaison](https://docs.python.org/fr/3/library/dataclasses.html)
- [Documentation Python : `fractions`, nombres rationnels](https://docs.python.org/fr/3/library/fractions.html)
