---
id: Timmy-INF-WEB-CMIS-001
titre: "CSS : sélecteurs, cascade et mise en page"
niveau: debutant
classe: BAC+1
filiere: [BUT]
tags: [but-informatique, web, css, cascade, specificite, flexbox, grid, conception-adaptative]
metiers: [Automatisme, Développement avec l'IA]
ordre: 2
resume: Le même bon de travail doit se lire sur un téléphone et sur une tablette, avec des gants et en pleine lumière. Ce cours apprend à habiller une page web : choisir quelle consigne gagne quand deux se contredisent, prévoir la largeur de chaque bloc au pixel près, et faire que la page se range seule sur tous les écrans.
---

> **Fil rouge Développement web** · **Vient de** : [structurer une page web](html-semantique.md) · **Sert à** : [accessibilité](accessibilite-rgaa.md), [échanges avec le serveur](http-api-rest.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 1 « Développer des applications informatiques simples » ; apprentissage critique « AC11.04 : Développer des interfaces utilisateurs » ; ressource R1.02 « Développement d'interfaces web » (semestre 1) ; référentiel du métier : W3C, Selectors Level 4 et CSS Grid Layout Module Level 1

**À la fin de ce cours, vous saurez :**

- convertir des longueurs et calculer la place d'une boîte (exercices 1, 2 et 4) ;
- prévoir quelle règle gagne (exercice 3) ;
- partager une largeur entre des colonnes (exercices 4 et 5) ;
- choisir un seuil par le calcul (exercice 6) ;
- écrire une page qui s'adapte à deux écrans, et la tester (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : une page juste, mais illisible sur la tablette

Le [cours précédent](html-semantique.md) a écrit la page « Bon de travail WO-2026-014 » en HTML. Son contenu est juste : la machine `PRESSE-03`, le budget de 480 min, les trois interventions et le formulaire. Mais le navigateur l'affiche avec ses réglages par défaut.

Sur la tablette de l'atelier, large de 800 px, tout s'empile en une longue colonne de petits caractères. Le technicien porte des gants. L'éclairage est fort. Il doit trouver le bouton du premier coup et lire le reste du budget d'un coup d'œil.

Le HTML dit **ce que sont** les éléments : un titre, une liste, un formulaire. Le **CSS** (Cascading Style Sheets, « feuilles de style en cascade ») dit **comment les afficher** : couleurs, tailles, marges, place sur l'écran.

Les deux langages vivent dans deux fichiers. La page relie sa feuille de style par la balise `<link rel="stylesheet" href="work-order.css">`, placée dans son `<head>`.

::: facile
Le **HTML** (HyperText Markup Language) est le squelette de la page.
Le **CSS** (Cascading Style Sheets) est son habit.
On change l'habit sans toucher au squelette.
:::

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

::: facile
Une règle dit qui et comment.
Qui : tous les boutons.
Comment : en rouge et en gras.
:::

## Chaque élément est une boîte

Le navigateur dessine chaque élément comme un rectangle, la **boîte**. Elle a quatre zones emboîtées ; le schéma les montre de l'extérieur vers l'intérieur.

![Quatre rectangles emboîtés, de l'extérieur vers l'intérieur : marge externe, bordure, marge interne, contenu ; le contenu fait 144 pixels et la boîte avec bordure 180](img/csm-boite.svg)

**Sur le schéma.**

- **Contenu.** Le texte du bouton ou la valeur du champ ; c'est lui que règle `width` par défaut.
- **Marge interne.** L'espace entre le contenu et la bordure, coloré comme le fond de l'élément.
- **Bordure.** Le trait qui entoure l'élément.
- **Marge externe.** L'espace transparent qui écarte l'élément de ses voisins.
- **Interprétation.** La place occupée par un élément est la somme de ces zones, et non seulement sa largeur déclarée.

::: facile
Pense à une photo dans un cadre.
La photo est le contenu.
Autour, il y a du carton, puis le bois du cadre.
:::

## Placer les boîtes : Flexbox et Grid

Par défaut, les boîtes de bloc s'empilent de haut en bas. Deux modes de mise en page du W3C les placent autrement.

- **Flexbox.** Il range des éléments sur **une ligne** (ou une colonne) et partage la place qui reste : la rangée du formulaire.
- **Grid.** Il découpe une zone en **lignes et colonnes** : la page avec sa colonne principale et son encadré du budget.

Enfin, la **conception adaptative** (*responsive design*) change la mise en page selon la largeur de l'écran. La même page sert sur un téléphone de 360 px et sur la tablette de 800 px.

::: facile
**Flexbox** range des boîtes sur 1 ligne.
**Grid** range des boîtes en lignes et en colonnes.
La page change de forme selon l'écran.
:::

# Les règles et les outils

## Règle 1 : La spécificité se calcule comme un triplet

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

::: facile
2 règles se contredisent.
La règle la plus précise gagne.
À égalité, la dernière gagne.
:::

## Règle 2 : Le modèle de boîte : `box-sizing`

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

::: facile
Sans réglage, le cadre s'ajoute à la largeur.
Avec `border-box`, le cadre est compris dedans.
On préfère `border-box`.
:::

## Règle 3 : Les unités : `px`, `rem` et `%`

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

::: facile
`px` : une taille fixe.
`rem` : une taille qui suit celle du texte.
`%` : une part de la boîte autour.
:::

## Règle 4 : Flexbox : une ligne qui partage la place restante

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

::: facile
On met les boîtes de taille fixe.
La dernière boîte prend la place qui reste.
:::

## Règle 5 : Grid : des colonnes en fractions `fr`

On déclare `display: grid` sur le conteneur, puis ses colonnes avec `grid-template-columns`. L'unité **`fr`** (fraction) partage l'**espace libre** : la largeur du conteneur, moins les écarts et les colonnes de taille fixe.

$$1\,\text{fr} = \frac{W - (k - 1)\,g - \sum L_{\text{fixes}}}{\sum f_i}$$

Ici $k$ est le nombre de colonnes et $f_i$ le nombre de fractions de la colonne $i$. Cette formule vaut quand le contenu de chaque colonne tient dans sa part.

::: demonstration Largeur d'une fraction

**Données.** Un conteneur de largeur $W$, $k$ colonnes et $k - 1$ écarts $g$. Les colonnes fixes occupent en tout $F = \sum L_{\text{fixes}}$. Une colonne de $f_i$ fractions mesure $f_i\,x$, où $x$ est la largeur de 1 fr.

**On cherche.** La largeur $x$ d'une fraction.

**Raisonnement.** Démonstration directe : on additionne tout ce qui remplit le conteneur, puis on isole $x$.

:::: calcul Remplir le conteneur
- [3] Colonnes fixes, colonnes en fractions et écarts remplissent toute la largeur :

  $$F + \sum f_i\,x + (k - 1)\,g = W$$

- [4] On met $x$ en facteur dans la somme : $x \sum f_i = W - (k - 1)\,g - F$.
- [4] Il y a au moins une fraction, donc $\sum f_i > 0$ : on peut diviser.
- [1] On obtient :

  $$x = \frac{W - (k - 1)\,g - F}{\sum f_i}$$

::::

**Conclusion.** On retire d'abord les écarts et les colonnes fixes, puis on partage le reste (en pixels).

**Source.** [Exo7, *Systèmes linéaires*, d'après Eva Bayer-Fluckiger et Sophie Chemla, révisé par Arnaud Bodin, partie 1](https://exo7.emath.fr/cours/ch_syslin.pdf) : résolution d'une équation linéaire. La mise en équation suit la norme du W3C.

:::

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
- **Méthode.** $1\,\text{fr} = (768 - 24) / (2 + 1) = 744 / 3 = 248$ px.
- **Résultat.** Colonne principale : $2 \times 248 = 496$ px ; encadré du budget : $248$ px.
- **Interprétation.** La ligne du formulaire de la règle 4 dispose donc de 496 px : les deux calculs s'enchaînent.

![La page de 800 pixels vue de dessus : marges de 16, colonne principale de 496, écart de 24, encadré de 248 ; dans la colonne principale, durée 128, commentaire 192, bouton 144](img/csm-grille.svg)

**Sur le schéma.**

- **Première ligne.** Le partage de Grid : 2 fractions, 1 écart, 1 fraction.
- **Deuxième ligne.** Le partage de Flexbox, à l'intérieur de la colonne principale.
- **Interprétation.** Chaque ligne se contrôle par une addition : on doit retrouver la largeur de départ.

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

::: facile
On enlève d'abord les espaces.
On partage le reste en parts égales.
Une colonne `2fr` reçoit 2 parts.
:::

## Règle 6 : Mobile d'abord, `@media` et variables CSS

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
- **Interprétation.** Une seule feuille de style sert aux deux écrans ; changer une couleur de la charte se fait sur une ligne. L'exercice 6 montre comment mieux choisir le seuil.

**Sans requête média.** Pour une liste de cartes, Grid peut choisir seul le nombre de colonnes, avec `repeat(auto-fill, minmax(m, 1fr))` : chaque colonne mesure au moins $m$. Quand $W \geq m$, le nombre de colonnes est :

$$k = E\left(\frac{W + g}{m + g}\right)$$

Ici, $E$ désigne la **partie entière** : le plus grand entier qui ne dépasse pas le nombre.

::: demonstration Nombre de colonnes qui tiennent

**Données.** Une largeur $W$, des colonnes d'au moins $m$, un écart $g$, avec $W \geq m > 0$ et $g \geq 0$.

**On cherche.** Le plus grand nombre $k$ de colonnes qui tiennent sur une ligne.

**Raisonnement.** Démonstration directe : on écrit la place demandée par $k$ colonnes, puis on isole $k$.

:::: calcul Place demandée par k colonnes
- [3] $k$ colonnes et $k - 1$ écarts tiennent si $k\,m + (k - 1)\,g \leq W$.
- [4] On développe et l'on regroupe : $k\,(m + g) - g \leq W$, donc $k\,(m + g) \leq W + g$.
- [4] Comme $m + g > 0$, on divise sans changer le sens : $k \leq (W + g) / (m + g)$.
- [1] Le plus grand entier qui convient est la partie entière :

  $$k = E\left(\frac{W + g}{m + g}\right)$$

::::

**Conclusion.** Ajouter un écart fictif à la largeur suffit pour compter les colonnes (nombre entier, sans unité).

**Source.** [Exo7, *Les nombres réels*, partie sur la partie entière](https://exo7.emath.fr/cours/ch_reels.pdf) : existence et définition de $E(x)$.

:::

::: facile
On commence par le petit écran : 1 colonne.
Sur un grand écran, on ajoute des colonnes.
Les couleurs sont écrites 1 seule fois.
:::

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

::: facile
Sélecteur : qui est visé.
Écart : l'espace entre 2 boîtes.
Requête média : une règle pour certains écrans.
:::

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

En sens inverse, le CSS ne contient aucune règle métier. La jauge du budget affiche `width: 75%`, mais ce pourcentage vient du bon de travail, $360 / 480 = 0{,}75$, calculé par le code Python de l'adaptateur.

Le cours suivant, [accessibilité et référentiel général d'amélioration de l'accessibilité (RGAA)](accessibilite-rgaa.md), vérifiera les couleurs de la charte. Le gris `#9CA3AF`, absent des variables ci-dessus, y échouera au contraste.

# Exemple travaillé

Le service informatique de la PME (petite et moyenne entreprise) met en page le bon `WO-2026-014` pour la tablette de 800 px. On suit la feuille de style dans l'ordre où elle s'écrit.

**Étape 1, Les fondations.** On déclare les variables de la charte et `box-sizing: border-box` pour toutes les boîtes (règles 2 et 6). La police racine reste à 16 px.

**Étape 2, La grille de la page.** La requête média s'applique, car $800 \geq 600$ px. La grille `2fr 1fr` donne une colonne principale de 496 px et un encadré de 248 px (règle 5).

**Étape 3, La rangée du formulaire.** Dans les 496 px, Flexbox range le champ durée (128 px), le commentaire et le bouton (144 px). Le commentaire reçoit $496 - 128 - 144 - 32 = 192$ px (règle 4).

**Étape 4, La jauge du budget.** L'encadré a une marge interne de 16 px ; en `border-box`, son contenu mesure $248 - 32 = 216$ px. La jauge pleine fait 100 % de ce contenu, sa partie colorée 75 %.

**Ce que cela représente.**

- **Données.** Encadré de 248 px, marge interne de 16 px ; budget de 480 min, interventions de 90, 150 et 120 min.
- **Méthode.** Total $90 + 150 + 120 = 360$ min, puis $360 / 480 = 0{,}75$ et $0{,}75 \times 216 = 162$ px.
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

> **Piège classique** : gagner la cascade avec un identifiant. **Copie fautive :** `#record-form button { … }`. **Diagnostic :** ce sélecteur bat toutes les classes ; pour changer le bouton ensuite, il faudra un autre identifiant ou un `!important`. **Correction :** des classes seulement, donc $a = 0$ partout (exercice 3).

> **Piège n°2** : oublier `box-sizing: border-box`. **Copie fautive :** « `width: 9rem`, donc 144 px à l'écran. » **Diagnostic :** le bouton en occupe 180, et la rangée déborde sur la tablette. **Correction :** `border-box` sur toutes les boîtes (exercice 4).

> **Piège n°3** : commencer par le grand écran. **Copie fautive :** la grille d'abord, puis `@media (max-width: …)` pour la défaire. **Diagnostic :** chaque nouvel écran demande une exception. **Correction :** une colonne par défaut, puis `min-width` pour enrichir.

> **Piège n°4** : choisir un seuil au hasard. **Copie fautive :** « 600 px, comme tout le monde. » **Diagnostic :** à 600 px, l'encadré du budget n'a plus que 181 px et la jauge devient illisible. **Correction :** calculer le seuil à partir du contenu (exercice 6).

> **Piège n°5** : oublier les écarts en partageant la largeur. **Copie fautive :** « $768 / 3 = 256$ px par fraction. » **Diagnostic :** on a partagé aussi les 24 px d'écart. **Correction :** on retire d'abord les écarts : $(768 - 24) / 3 = 248$ px.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire une règle

**Difficulté : 1/5**

**Énoncé.** Voici une règle de la page du bon.

```css
.btn-primary {
  min-height: 2.75rem;
  padding: 0 1.25rem;
  border: 2px solid #1F2937;
}
```

1. Quels éléments vise-t-elle ? Quelles propriétés règle-t-elle ?
2. Convertissez les longueurs en pixels, avec une police racine de 16 px.
3. Une personne malvoyante règle sa police racine à 24 px. Que deviennent ces longueurs ?

**Solution**

1. **Les éléments de classe `btn-primary`.** La règle fixe la hauteur minimale, la marge interne et la bordure.

:::: calcul Conversions
- [3] Une longueur en `rem` se multiplie par la police racine : $x_{\text{px}} = x_{\text{rem}} \times f_r$. Une longueur en `px` ne change pas.
- [2] Avec $f_r = 16$ px : hauteur $2{,}75 \times 16 = 44$ px, marge interne $1{,}25 \times 16 = 20$ px.
- [4] Avec $f_r = 24$ px, tout ce qui est en `rem` grandit de moitié : $1{,}25 \times 24 = 30$ px pour la marge interne. La bordure reste à 2 px.
- [1] La hauteur minimale devient :

  $$2{,}75 \times 24 = 66 \text{ px}$$

::::

**L'intérêt du `rem`.** Le texte grandit, et le bouton grandit avec lui. En `px`, le texte déborderait.

## Exercice 2 — Trois cadres au mur

**Difficulté : 2/5**

**Énoncé.** On accroche côte à côte trois photos de 40 cm de large. Chacune a un carton blanc de 5 cm autour d'elle, puis un cadre en bois de 2 cm. On laisse 10 cm entre deux cadres.

1. À quelles zones du modèle de boîte correspondent la photo, le carton, le bois et l'espace entre les cadres ?
2. Quelle largeur de mur faut-il ?
3. Le mur mesure 170 cm. Quelle largeur de photo choisir, sans rien changer d'autre ?

**Solution**

1. **Les zones.** La photo est le contenu, le carton la marge interne, le bois la bordure. L'espace entre les cadres est l'écart, `gap`.

:::: calcul Largeur de mur
- [3] Un cadre occupe $L = w + 2p + 2e$. Trois cadres et deux écarts demandent $M = 3L + 2g$.
- [2] Ici, $L = 40 + 2 \times 5 + 2 \times 2 = 54$ cm, puis $M = 3 \times 54 + 2 \times 10 = 182$ cm.
- [4] Dans l'autre sens, on isole $L$ : $L = (M - 2g) / 3 = (170 - 20) / 3 = 50$ cm.
- [1] On retire le carton et le bois :

  $$w = 50 - 10 - 4 = 36 \text{ cm}$$

::::

**Le lien avec la page.** La deuxième question est `content-box` : on part du contenu. La troisième est `border-box` : on part de la place disponible.

## Exercice 3 — Quelle règle colore le bouton ?

**Difficulté : 2/5**

**Énoncé.** La feuille contient ces quatre règles, dans cet ordre. Toutes visent le bouton `<button type="submit" class="btn-primary">` du formulaire `<form id="record-form" class="record-form">`.

```css
#record-form button       { background: var(--color-text); }
button                    { background: #9CA3AF; }
.record-form .btn-primary { background: var(--color-accent); }
form button[type="submit"] { background: var(--color-alert); }
```

1. Calculez la spécificité de chaque sélecteur.
2. Quelle couleur prend le bouton ?
3. Comment obtenir l'accent `#2563EB` sans `!important` ?

**Solution**

| Sélecteur | Identifiants $a$ | Classes et attributs $b$ | Types $c$ | Rang |
|---|---|---|---|---|
| `#record-form button` | 1 | 0 | 1 | 1er |
| `.record-form .btn-primary` | 0 | 2 | 0 | 2e |
| `form button[type="submit"]` | 0 | 1 | 2 | 3e |
| `button` | 0 | 0 | 1 | 4e |

2. **La couleur du texte, `#1F2937`.** Seul le premier sélecteur a $a = 1$. On n'a même pas besoin de regarder les autres colonnes.
3. **Retirer l'identifiant.** On écrit `.record-form button`, de spécificité $(0\,;\,1\,;\,1)$. La règle `.record-form .btn-primary`, avec $b = 2$, passe devant, où qu'elle soit dans la feuille.

![Les quatre sélecteurs classés comme au podium : la colonne des identifiants décide d'abord, puis celle des classes, puis celle des types](img/csm-cascade.svg)

**Sur le schéma.**

- **Colonne rouge.** Un seul identifiant suffit à gagner.
- **Colonnes suivantes.** Elles ne servent qu'à départager les égalités.
- **Interprétation.** Dix classes ne battent pas un identifiant : on compare colonne par colonne, sans additionner.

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
## Exercice 4 — Le champ commentaire qui rétrécit

**Difficulté : 3/5**

**Énoncé.** La rangée du formulaire mesure 496 px. Elle contient le champ durée (128 px), le commentaire (`flex: 1`) et le bouton, avec `gap: 1rem`. Le bouton a `width: 9rem`, `padding: 0 1rem` et une bordure de 2 px. La police racine vaut 16 px.

1. Calculez la largeur du bouton, sans puis avec `box-sizing: border-box`.
2. Déduisez-en la largeur du commentaire dans les deux cas.

**Solution**

:::: calcul Bouton et commentaire
- [3] Le bouton occupe $L_b = w + 2p + 2e$ en `content-box`, et $L_b = w$ en `border-box`. Le commentaire reçoit $L_c = W - L_d - L_b - 2g$, où $L_d$ est le champ durée.
- [2] En pixels : $w = 9 \times 16 = 144$, $p = 16$, $e = 2$, $g = 16$.
- [2] En `content-box` : $L_b = 144 + 32 + 4 = 180$ px, puis $L_c = 496 - 128 - 180 - 32 = 156$ px.
- [4] En `border-box`, le bouton rend $2p + 2e = 36$ px, que le commentaire récupère en entier.
- [1] On obtient donc :

  $$L_c = 156 + 36 = 192 \text{ px}$$

::::

**Ce que cela change.** Sans `border-box`, le champ de saisie perd 36 px, presque un cinquième de sa largeur.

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
## Exercice 5 — Des cartes qui se rangent seules

**Difficulté : 3/5**

**Énoncé.** La liste des bons affiche une carte par bon. Une carte doit mesurer au moins `15rem` pour rester lisible. On écrit :

```css
.work-order-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(15rem, 1fr));
  gap: 1.5rem;
}
```

La liste a 16 px de marge interne de chaque côté.

1. Combien de colonnes voit-on sur un téléphone de 360 px, sur la tablette de 800 px et sur un écran de 1 280 px ?
2. Quelle largeur a chaque carte ?
3. Quel est l'avantage par rapport à une requête média ?

**Solution**

:::: calcul Nombre et largeur des cartes
- [3] D'après la [formule du cours](#regle-6-mobile-d-abord-media-et-variables-css), $k$ est la partie entière de $(W + g) / (m + g)$. Chaque carte mesure ensuite $(W - (k - 1)\,g) / k$.
- [4] En pixels, $m = 15 \times 16 = 240$ et $g = 24$, donc $m + g = 264$.
- [2] Largeurs utiles, en retirant 32 px : 328, 768 et 1 248 px.
- [2] Quotients : $352 / 264 \approx 1{,}3$, puis $792 / 264 = 3$, puis $1\,272 / 264 \approx 4{,}8$. On garde 1, 3 et 4 colonnes.
- [1] Les cartes mesurent 328 px sur le téléphone, $(768 - 48) / 3 = 240$ px sur la tablette et, sur le grand écran :

  $$\frac{1\,248 - 72}{4} = 294 \text{ px}$$

::::

![Trois écrans : le téléphone montre une carte par ligne, la tablette trois, le grand écran quatre](img/csm-cartes.svg)

**Sur le schéma.**

- **Même règle partout.** Aucune requête média n'est écrite.
- **Sur la tablette.** Les trois cartes ont tout juste la largeur minimale, 240 px.
- **Interprétation.** Le nombre de colonnes découle de la place disponible, pas du nom de l'appareil.

3. **Une seule règle.** Elle s'adapte à tous les écrans, même à ceux qui n'existent pas encore.

```python run
CARD_MIN_PX = 240
GAP_PX = 24
PAGE_PADDING_PX = 16


def cards(screen_px):
    """Number of columns, then width of each card."""
    width = screen_px - 2 * PAGE_PADDING_PX
    columns = max(1, (width + GAP_PX) // (CARD_MIN_PX + GAP_PX))
    return columns, (width - (columns - 1) * GAP_PX) / columns


for screen in (360, 800, 1280):
    columns, card = cards(screen)
    print(f"Écran de {screen} px : {columns} colonne(s) de {card:.0f} px")
```

## Exercice 6 — Le bon seuil

**Difficulté : 4/5**

**Énoncé.** La page du bon passe à deux colonnes `2fr 1fr` à partir de 600 px. L'encadré du budget doit mesurer au moins 240 px. La page a 16 px de marge interne de chaque côté et 24 px d'écart.

1. Quelle largeur a l'encadré sur un écran de 600 px ? Est-ce suffisant ?
2. Exprimez la largeur d'écran minimale $E_{\min}$ avec $m$ (minimum de l'encadré), $g$ et $M$ (marge interne).
3. Donnez le seuil à écrire, en `rem`. La tablette garde-t-elle ses deux colonnes ?

**Solution**

:::: calcul Seuil juste
- [3] L'encadré reçoit une fraction sur trois : $L = (E - 2M - g) / 3$.
- [2] À 600 px : $L = (600 - 32 - 24) / 3 = 544 / 3 \approx 181$ px. C'est moins que 240 : la jauge est trop étroite.
- [4] On veut $L \geq m$. On multiplie par 3, puis on ajoute $g$ et $2M$ des deux côtés : $E \geq 3m + g + 2M$.
- [2] Ici, $E_{\min} = 3 \times 240 + 24 + 32 = 776$ px.
- [1] En `rem` :

  $$\frac{776}{16} = 48{,}5 \text{ rem}$$

::::

**Le seuil.** On écrit `@media (min-width: 48.5rem)`. La tablette fait 800 px, plus que 776 : elle garde ses deux colonnes, de 496 et 248 px.

![Largeur de l'encadré selon celle de l'écran : la droite passe sous 240 pixels entre 600 et 776 pixels d'écran, zone en rouge](img/csm-seuil.svg)

**Sur le graphique.**

- **Droite bleue.** La largeur de l'encadré avec deux colonnes.
- **Ligne verte.** Le minimum de 240 px.
- **Zone rouge.** Les écrans de 600 à 776 px, où l'ancien seuil donne un encadré trop étroit.
- **Interprétation.** Aucun appareil de l'atelier n'est dans cette zone, mais une fenêtre réduite y passe. Tester deux écrans ne suffit pas.

## Exercice 7 — La page du bon sur le téléphone et la tablette (exercice pivot : mise en page adaptative)

**Difficulté : 5/5**

**Énoncé.** La page a une marge interne de `1rem` de chaque côté. Elle a une colonne par défaut, puis `2fr 1fr` avec `gap: 1.5rem` à partir de `48.5rem`. Dans l'encadré, la jauge du budget a une marge interne de 16 px de chaque côté.

**Rappel.** Convertir des `rem` en pixels est une situation de [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md).

1. Donnez les largeurs des colonnes sur un téléphone de 360 px et sur la tablette de 800 px.
2. Le bon a 480 min de budget, dont 360 utilisées. Quelle est la largeur de la partie colorée de la jauge sur chaque écran ?
3. Écrivez les tests de ces résultats.
4. Où doit être calculé le pourcentage de 75 % ?

**Solution**

:::: calcul Colonnes
- [3] La largeur utile vaut $W = E - 2M$. Sous le seuil, il y a une colonne de largeur $W$. Au-dessus, $1\,\text{fr} = (W - g) / 3$.
- [2] Téléphone : $360 < 776$, donc une colonne de $360 - 32 = 328$ px.
- [2] Tablette : $800 \geq 776$, donc $W = 768$ px et $1\,\text{fr} = (768 - 24) / 3 = 248$ px.
- [4] On contrôle en additionnant : $496 + 24 + 248 = 768$ px.
- [1] La colonne principale de la tablette mesure donc :

  $$2 \times 248 = 496 \text{ px}$$

::::

:::: calcul Jauge
- [3] La jauge occupe l'encadré moins ses marges internes, et la partie colorée la fraction utilisée $T / B$ : $J = (L - 2p)\,T / B$.
- [2] La fraction vaut $360 / 480 = 0{,}75$.
- [4] Sur le téléphone, l'encadré prend toute la colonne : $J = (328 - 32) \times 0{,}75 = 222$ px.
- [1] Sur la tablette :

  $$J = (248 - 32) \times 0{,}75 = 162 \text{ px}$$

::::

4. **Dans l'adaptateur, à partir du bon.** La feuille de style ne connaît que `width: 75%`. Le CSS place ; il ne calcule aucune règle de l'atelier.

```python run
from dataclasses import dataclass
from fractions import Fraction

ROOT_FONT_PX = 16
PAGE_PADDING_PX = 16
BREAKPOINT_REM = Fraction(97, 2)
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
**Ce que cela représente.**

- **Données.** Deux écrans, une grille `2fr 1fr`, un seuil de 776 px.
- **Méthode.** On retire les marges, on compare au seuil, puis on partage : $1\,\text{fr} = (W - g) / 3$.
- **Résultat.** Une colonne de $360 - 32 = 328$ px, ou deux de 496 et 248 px.
- **Interprétation.** Les largeurs se prévoient sur le papier. L'inspecteur du navigateur sert ensuite à vérifier, pas à deviner.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quel sélecteur gagne : `.alert` ou `main article p` ?
2. Une boîte a `width: 200px`, 10 px de marge interne et 1 px de bordure. Quelle place occupe-t-elle en `content-box` ?
3. Combien de pixels font `1.5rem`, avec la police par défaut ?
4. Une grille `3fr 1fr` a 20 px d'écart dans 820 px. Combien mesure chaque colonne ?
5. On veut ranger des éléments.
   - **Question a.** Trois champs sur une ligne : Flexbox ou Grid ?
   - **Question b.** Une page avec une colonne principale et un encadré ?

**Solution**

1. **`.alert`, car $b = 1$ contre $b = 0$.** Trois types ne battent pas une classe. À revoir : [Règle 1](#regle-1-la-specificite-se-calcule-comme-un-triplet).
2. **222 px, car $200 + 2 \times 10 + 2 \times 1 = 222$.** À revoir : [Règle 2](#regle-2-le-modele-de-boite-box-sizing).
3. **24 px, car $1{,}5 \times 16 = 24$.** À revoir : [Règle 3](#regle-3-les-unites-px-rem-et).
4. **600 et 200 px, car $(820 - 20) / 4 = 200$.** À revoir : [Règle 5](#regle-5-grid-des-colonnes-en-fractions-fr).
5. **Une ligne ou une grille.** À revoir : [Placer les boîtes](#placer-les-boites-flexbox-et-grid).
   - **Réponse a.** Flexbox.
   - **Réponse b.** Grid.

## L'essentiel

- Le HTML dit ce que sont les éléments ; le CSS dit comment les afficher.
- La règle la plus précise gagne : identifiants, puis classes, puis types. À égalité, la dernière écrite gagne.
- Sans `border-box`, on ajoute les marges internes et les bordures :
  - $\boldsymbol{L = w + 2p + 2e}$
- `1rem` vaut la taille de police racine, 16 px par défaut.
- Flexbox range sur une ligne ; Grid découpe en colonnes. Une fraction vaut :
  - $\boldsymbol{1\,\text{fr} = \frac{W - (k - 1)\,g}{\sum f_i}}$
- On commence par le petit écran, et l'on calcule le seuil à partir du contenu.
- Les couleurs de la charte sont des variables, écrites une seule fois.
- Image mentale : une étagère. On retire d'abord les montants, puis on partage la place qui reste entre les cases.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil, règle ou formule | Section |
|---|---|---|
| Savoir quelle règle s'applique | spécificité $(a\,;\,b\,;\,c)$, puis ordre d'écriture | Règle 1, exercice 3 |
| Obtenir la largeur déclarée | `box-sizing: border-box` | Règle 2, exercice 4 |
| Convertir une longueur | $x_{\text{px}} = x_{\text{rem}} \times f_r$ | Règle 3, exercice 1 |
| Ranger un formulaire sur une ligne | `display: flex`, `gap`, `flex: 1` | Règle 4 |
| Découper la page en colonnes | `grid-template-columns: 2fr 1fr` | Règle 5 |
| Ranger des cartes sans requête média | `repeat(auto-fill, minmax(15rem, 1fr))` | Règle 6, exercice 5 |
| Choisir un seuil | $E_{\min} = 3m + g + 2M$ pour `2fr 1fr` | Exercice 6 |
| Garder la charte en un seul endroit | variables `--color-…` et `var()` | Règle 6 |

# Ressources et liens

## Sources du cours

- [Exo7, *Systèmes linéaires*, d'après Eva Bayer-Fluckiger et Sophie Chemla, révisé par Arnaud Bodin](https://exo7.emath.fr/cours/ch_syslin.pdf) : résolution d'une équation linéaire.
- [Exo7, *Les nombres réels*](https://exo7.emath.fr/cours/ch_reels.pdf) : partie entière.
- [W3C, *Selectors Level 4*, calcul de la spécificité](https://www.w3.org/TR/selectors-4/#specificity-rules)
- [W3C, *CSS Grid Layout Module Level 1*, partie 11.7.1 « Find the Size of an fr »](https://www.w3.org/TR/css-grid-1/#algo-find-fr-size)
- [W3C, *CSS Flexible Box Layout Module Level 1*](https://www.w3.org/TR/css-flexbox-1/)
- [W3C, *Media Queries Level 4*](https://www.w3.org/TR/mediaqueries-4/)
- [W3C, `WCAG 2.1`, critère 2.5.5 « Target Size »](https://www.w3.org/TR/WCAG21/#target-size)

## Vidéos et liens

- [Vidéo — Grafikart.fr : la spécificité des sélecteurs](https://youtu.be/4T4vRdhkCxw)
- [Vidéo — Grafikart.fr : les flexbox en CSS](https://youtu.be/6I29C_6FPPA)
- [Vidéo — Grafikart.fr : les grilles en CSS](https://youtu.be/RuhP2caU8iQ)
- [Service de validation CSS du W3C](https://jigsaw.w3.org/css-validator/)
- [MDN (Mozilla Developer Network) : la spécificité, en français](https://developer.mozilla.org/fr/docs/Web/CSS/Guides/Cascade/Specificity)
- [MDN : le modèle de boîte, en français](https://developer.mozilla.org/fr/docs/Learn_web_development/Core/Styling_basics/Box_model)
