---
id: Timmy-INF-WEB-HSEM-001
titre: "Le HTML sémantique : structurer une page web"
niveau: debutant
classe: BAC+1
tags: [but-informatique, web, html, semantique, formulaire, xss]
ordre: 1
resume: Le HTML décrit ce qu'est chaque morceau d'une page, un titre, une liste, un tableau, un champ de formulaire, et non son apparence. Appliqué à la page du bon de travail WO-2026-014, il donne une page valide, lisible par tous et sûre. La page reste un adaptateur primaire du domaine de la GMAO.
---

> **Fil rouge (développement web)** · **Référentiel : WHATWG HTML Living Standard** · **Vient de** : [L'architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), [Diagramme de cas d'utilisation et scénario](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md) · **Sert à** : [CSS et mise en page](css-mise-en-page.md), [Accessibilité et référentiel général d'amélioration de l'accessibilité (RGAA)](accessibilite-rgaa.md), [Protocole de transfert hypertexte (HTTP) et interface de programmation (API) au style transfert d'état représentationnel (REST)](http-api-rest.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 1 « Développer des applications informatiques simples » ; apprentissage critique « AC11.04 : Développer des interfaces utilisateurs » ; ressource R1.02 « Développement d'interfaces web » (semestre 1)

# Ce que la méthode représente

## Une page pour l'atelier

La PME (petite et moyenne entreprise) d'usinage a écrit le domaine de sa GMAO (gestion de maintenance assistée par ordinateur) dans le chapitre [Conception logicielle](../conception-logicielle/ddd-langage-et-contextes.md). Les techniciens doivent maintenant consulter leurs bons de travail, en anglais *work order* (WO), depuis une tablette, au pied des machines.

La tablette a un écran de 800 px de large. Le technicien porte des gants, l'atelier est bruyant et la lumière est forte. La page doit donc être simple et bien découpée. Elle se lit sans effort.

Une **page web** s'écrit avec trois langages, chacun avec son rôle.

- **HTML.** Le *HyperText Markup Language* décrit le contenu et sa structure : ceci est un titre, ceci est un tableau. C'est l'objet de ce cours.
- **CSS.** Les feuilles de style en cascade (*Cascading Style Sheets*) décrivent l'apparence : couleurs, tailles, mise en page. Elles font l'objet du [cours suivant](css-mise-en-page.md).
- **JavaScript.** Ce langage décrit le comportement dans le navigateur. Une page bien écrite reste utilisable sans lui.

Le **navigateur** (Firefox, Chrome, Safari) lit le fichier HTML et construit un arbre d'objets, le **modèle objet du document** (DOM). En anglais, on dit *Document Object Model*. Il affiche cet arbre à l'écran. Il le transmet aussi aux lecteurs d'écran des personnes aveugles.

::: facile
Le technicien lit son bon de travail sur une tablette.
Une page web utilise 3 langages.
Le **HTML** (HyperText Markup Language) décrit le contenu de la page.
Le **CSS** (Cascading Style Sheets) choisit les couleurs et les tailles.
Le **navigateur** lit la page et l'affiche à l'écran.
:::

## Balises, éléments et attributs

Le HTML est un **langage de balisage**. On entoure chaque morceau de texte par une **balise ouvrante** et une **balise fermante**, qui disent ce qu'il est.

```html
<h1>Bon de travail WO-2026-014</h1>
<a href="/machines/PRESSE-03">Fiche de la machine PRESSE-03</a>
<input id="minutes" name="minutes" type="number">
```

- **Élément.** L'ensemble formé de la balise ouvrante, du contenu et de la balise fermante : `<h1>…</h1>` est un élément titre de niveau 1.
- **Attribut.** Une précision écrite dans la balise ouvrante, sous la forme `nom="valeur"` : `href` donne l'adresse d'un lien.
- **Élément vide.** Un élément sans contenu ni balise fermante, comme `<input>` (un champ) ou `<meta>` (une information sur la page).
- **Imbrication.** Un élément peut en contenir d'autres ; il se ferme après eux. On écrit `<p><a>…</a></p>`, jamais `<p><a>…</p></a>`.

## La sémantique : dire ce que c'est, pas à quoi cela ressemble

La **sémantique** d'un élément est son sens. `<h2>` veut dire « titre de niveau 2 », pas « texte gros et gras ». `<button>` veut dire « bouton qui déclenche une action », pas « rectangle bleu ».

Un **HTML sémantique** choisit pour chaque contenu l'élément qui dit ce qu'il est. Son contraire est une page faite uniquement de `<div>` : des boîtes sans sens, que le CSS habille pour ressembler à des titres.

Le sens sert à trois lecteurs qui ne voient pas l'écran comme vous.

- **Le lecteur d'écran.** Il annonce « titre de niveau 2, Interventions » et fait sauter de titre en titre. Une `<div>` grossie ne lui dit rien.
- **Le moteur de recherche.** Il lit les titres et les régions pour comprendre de quoi parle la page.
- **Le développeur suivant.** Il retrouve le formulaire dans `<form>` et la navigation dans `<nav>` sans lire le CSS.

Le **WHATWG HTML Living Standard** est la norme qui définit chaque élément et son sens. Le WHATWG (Web Hypertext Application Technology Working Group) réunit les éditeurs de navigateurs. Le W3C (World Wide Web Consortium) et le WHATWG ont reconnu cette norme comme la seule du HTML en 2019.

::: facile
Le **HTML** (HyperText Markup Language) est le langage des pages web.
Chaque élément du HTML a un sens.
L'élément `<h2>` veut dire : titre de niveau 2.
On choisit l'élément pour son **sens**, pas pour sa forme.
Le lecteur d'écran lit ce sens à voix haute.
Il aide les personnes aveugles.
:::

## Le document et ses régions

Un document HTML forme un arbre. La racine `<html>` contient deux branches : `<head>` (informations sur la page, invisibles) et `<body>` (le contenu affiché). Le `<body>` se découpe en **régions** (*landmarks*), chacune avec son élément.

| Élément | Sens | Sur la page du bon de travail |
|---|---|---|
| `<header>` | en-tête de la page | nom de l'application |
| `<nav>` | liens de navigation principaux | Bons de travail, Machines |
| `<main>` | contenu principal, unique dans la page | le bon WO-2026-014 |
| `<article>` | contenu complet en lui-même | la fiche du bon |
| `<section>` | partie d'un contenu, avec son titre | Interventions, formulaire |
| `<footer>` | pied de page ou de contenu | nom de l'atelier |

```mermaid
flowchart TB
    H["html lang=fr"] --> HE["head<br/>meta, title"]
    H --> B["body"]
    B --> HD["header<br/>nav"]
    B --> M["main<br/>article h1"]
    B --> F["footer"]
    M --> S1["section<br/>h2 Interventions"]
    M --> S2["section<br/>h2 Enregistrer"]
```

**Sur le schéma.**

- **Racine.** `<html>` porte la langue de la page, `lang="fr"` : le lecteur d'écran choisit alors la prononciation française.
- **Branche head.** Elle contient l'encodage et le titre de l'onglet ; rien n'en est affiché dans la page.
- **Branche body.** Trois régions se suivent : en-tête, contenu principal, pied de page.
- **Contenu principal.** L'article du bon porte le seul `<h1>` et se découpe en deux sections, chacune avec son `<h2>`.
- **Interprétation.** La forme de l'arbre suit le sens du contenu, pas sa place à l'écran : le CSS pourra déplacer les blocs sans changer l'arbre.

# Les règles et les outils

## Règle 1 — Un document valide : type, langue, encodage, titre

Toute page commence par le même squelette, et chaque ligne y sert à quelque chose.

```html
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Bon de travail WO-2026-014 · GMAO de l'atelier</title>
</head>
<body>
  …
</body>
</html>
```

1. **`<!DOCTYPE html>`.** Il demande au navigateur d'appliquer la norme actuelle, et non un mode de compatibilité avec les pages des années 1990.
2. **`lang="fr"`.** Il donne la langue du contenu, pour la prononciation et la traduction automatique.
3. **`charset="utf-8"`.** Il fixe l'encodage des caractères : sans lui, « intervention clôturée » peut s'afficher avec des signes illisibles.
4. **`viewport`.** Il dit à la tablette d'afficher la page à sa largeur réelle, 800 px, au lieu de simuler un écran d'ordinateur.
5. **`<title>`.** Il nomme l'onglet ; c'est aussi la première phrase lue par un lecteur d'écran.

Une page est **valide** quand elle respecte la norme : éléments bien imbriqués, attributs permis, identifiants uniques. Le **validateur du W3C** ([validator.w3.org](https://web.archive.org/web/20261217130939/https://validator.w3.org/)) lit la page et liste chaque erreur avec sa ligne. On le lance avant chaque livraison.

## Règle 2 — Des titres hiérarchisés, sans saut de niveau

Les titres vont de `<h1>` à `<h6>`. Ils forment le **plan** de la page, comme la table des matières d'un rapport. Deux règles suffisent.

- **Un seul titre de niveau 1.** Le `<h1>` dit le sujet de la page : « Bon de travail WO-2026-014 ». La norme tolère plusieurs `<h1>`, mais un seul est la bonne pratique.
- **Pas de saut de niveau.** La norme l'impose : après un titre de niveau $n$, le titre suivant a un niveau $n' \leq n + 1$. Un `<h4>` juste après un `<h2>` est une faute.

On choisit le niveau d'après le plan, jamais d'après la taille du texte : la taille est l'affaire du CSS. Le module `html.parser` de Python lit une page et relève ses titres, ce qui donne un contrôle automatique.

```python run
from html.parser import HTMLParser

HEADING_TAGS = {"h1": 1, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}
MAX_STEP = 1
PAGE = """<main><article>
<h1>Bon de travail WO-2026-014</h1>
<section><h2>Interventions</h2></section>
<section><h2>Enregistrer une intervention</h2></section>
</article></main>"""


class HeadingCollector(HTMLParser):
    """Reads an HTML page and keeps the level of each heading."""

    def __init__(self) -> None:
        super().__init__()
        self.levels: list[int] = []

    def handle_starttag(self, tag, attrs) -> None:
        if tag in HEADING_TAGS:
            self.levels.append(HEADING_TAGS[tag])


collector = HeadingCollector()
collector.feed(PAGE)
levels = collector.levels
print("Plan : " + ", ".join(f"h{level}" for level in levels))
jumps = sum(1 for previous, current in zip(levels, levels[1:])
            if current - previous > MAX_STEP)
print(f"Titres de niveau 1 : {levels.count(1)} ; sauts de niveau : {jumps}")
```

## Règle 3 — Liens, listes et tableaux de données

Un **lien** `<a href="…">` mène vers une autre page. Son texte dit où il mène, même lu seul : « Fiche de la machine PRESSE-03 », jamais « cliquez ici ».

Une **liste** regroupe des éléments de même nature. `<ul>` est une liste non ordonnée, `<ol>` une liste ordonnée (des étapes), et chaque élément est un `<li>`. Le menu de navigation est une liste de liens.

Un **tableau de données** croise des lignes et des colonnes. On ne l'emploie que pour des données, jamais pour placer des blocs à l'écran.

```html
<table>
  <caption>Interventions enregistrées (total 360 min)</caption>
  <thead>
    <tr><th scope="col">N°</th><th scope="col">Durée (min)</th>
        <th scope="col">Commentaire</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>90</td><td>Changement du joint</td></tr>
    <tr><td>2</td><td>150</td><td>Réglage de la course</td></tr>
    <tr><td>3</td><td>120</td><td>Contrôle hydraulique</td></tr>
  </tbody>
</table>
```

- **`<caption>`.** Le titre du tableau, annoncé avant les données.
- **`<th scope="col">`.** Une cellule d'en-tête de colonne : le lecteur d'écran peut annoncer « Durée (min) » avant chaque durée.
- **`<thead>` et `<tbody>`.** L'en-tête et le corps, séparés : le corps a ici 3 lignes, une par intervention.

## Règle 4 — Un formulaire : chaque champ a son étiquette

Un **formulaire** `<form>` recueille une saisie et l'envoie au serveur. L'attribut `action` donne l'adresse de destination. `method="post"` dit que l'envoi modifie des données.

```html
<form method="post" action="/work-orders/WO-2026-014/interventions">
  <label for="minutes">Durée (minutes)</label>
  <input id="minutes" name="minutes" type="number"
         min="1" step="1" required>
  <label for="comment">Commentaire</label>
  <textarea id="comment" name="comment"></textarea>
  <button type="submit">Enregistrer</button>
</form>
```

- **`<label for="minutes">`.** L'**étiquette** du champ. Son attribut `for` reprend l'`id` du champ : le lecteur d'écran annonce « Durée (minutes) », et un toucher sur l'étiquette place le curseur dans le champ.
- **`type="number"`.** Le champ n'accepte qu'un nombre ; la tablette affiche un pavé numérique, plus simple avec des gants.
- **`min`, `step`, `required`.** Des contrôles faits par le navigateur avant l'envoi : au moins 1, un entier, champ obligatoire.
- **`name`.** Le nom sous lequel la valeur part vers le serveur : `minutes=120`.
- **`<button type="submit">`.** Le bouton d'envoi, utilisable au clavier sans code JavaScript.

Ces contrôles du navigateur aident le technicien, sans rien garantir. N'importe qui peut envoyer une requête au serveur sans passer par la page (voir le cours [HTTP et API REST](http-api-rest.md)). La règle des 480 min reste donc dans le domaine.

::: facile
Un **formulaire** sert à écrire des informations.
Chaque champ a une **étiquette**.
L'étiquette dit ce qu'on écrit dans le champ.
Par exemple : « Durée (minutes) ».
Le serveur vérifie aussi les règles de l'atelier.
:::

## Règle 5 — Échapper tout texte saisi avant de l'écrire dans la page

Le commentaire du technicien sera réaffiché dans le tableau. Supposons qu'il tape `<script>…</script>`. Recopié tel quel dans la page, ce texte devient un vrai programme. Il s'exécute chez chaque collègue qui ouvre le bon.

Cette attaque s'appelle l'injection de script intersite (XSS), en anglais *cross-site scripting*. La parade est d'**échapper** le texte : remplacer chaque caractère spécial du HTML par une **entité**, qui s'affiche comme le caractère sans être interprétée.

| Caractère | Entité | Pourquoi |
|---|---|---|
| `&` | `&amp;` | début d'une entité |
| `<` | `&lt;` | début d'une balise |
| `>` | `&gt;` | fin d'une balise |
| `"` | `&quot;` | fin d'une valeur d'attribut |
| `'` | `&#x27;` | fin d'une valeur d'attribut |

La fonction [`html.escape`](https://docs.python.org/fr/3/library/html.html) de Python fait ces cinq remplacements. On l'appelle au dernier moment, dans l'adaptateur qui écrit le HTML. Le domaine garde le texte brut. L'échappement est un détail du HTML, qu'aucune règle de l'atelier ne connaît.

```python run
from html import escape

COMMENT = 'Joint changé & serré <b>"à fond"</b>'

escaped = escape(COMMENT)
print(f"Saisi   : {COMMENT}")
print(f"Échappé : {escaped}")
print(f"Chevrons restants : {escaped.count('<') + escaped.count('>')}")
```

::: facile
Une personne peut cacher un programme dans un commentaire.
C'est une **attaque**.
Pour la bloquer, on **échappe** le texte.
On remplace le signe `<` par un code : `&lt;`.
Le navigateur affiche alors le texte comme un simple texte.
:::

## Règle 6 — La page est un adaptateur primaire

Le **domaine** est la partie du programme qui porte les règles de l'atelier, comme le budget de 480 min d'un bon. Elles sont rassemblées dans l'objet `WorkOrder`, appelé **agrégat**. Vous approfondirez ces notions en deuxième et troisième année.

Dans l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), la page web est un **adaptateur primaire** : elle traduit une action du technicien en appel d'un **cas d'utilisation**, une action du métier comme « enregistrer une intervention ». Elle ne touche jamais l'agrégat `WorkOrder` elle-même.

- **Pour afficher.** Un **service d'application**, la porte d'entrée du domaine, rend une **vue** `WorkOrderView`. C'est un **objet-valeur** : un objet défini par ses valeurs, qu'on ne modifie plus, et qui ne contient que ce que la page montre. L'adaptateur écrit le HTML à partir de cette vue.
- **Pour enregistrer.** Le formulaire envoie `minutes` et `comment`. L'adaptateur lit ces champs, appelle `RecordIntervention`, puis réaffiche la page ou un message de refus.

## Tableau des termes

| Terme | Définition | Exemple (GMAO de l'atelier) |
|---|---|---|
| Élément | balise ouvrante, contenu, balise fermante | `<h1>Bon de travail WO-2026-014</h1>` |
| Attribut | précision dans la balise ouvrante | `lang="fr"`, `href`, `for` |
| Sémantique | sens d'un élément, indépendant de son apparence | `<nav>` : navigation principale |
| Région | grande zone de la page, avec son élément | `<header>`, `<main>`, `<footer>` |
| Plan | suite des titres `<h1>` à `<h6>`, sans saut | h1, h2, h2 |
| Étiquette | texte d'un champ, relié par `for` = `id` | « Durée (minutes) » |
| Échapper | remplacer `< > & " '` par des entités | `<` devient `&lt;` |
| Adaptateur primaire | traduit une action extérieure en cas d'utilisation | la page du bon de travail |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Architecture hexagonale<br/>RecordIntervention"] --> B["HTML sémantique<br/>page du bon"]
    B --> C["CSS<br/>mise en page 800 px"]
    B --> D["Accessibilité<br/>RGAA 4.1.2"]
    B --> E["HTTP et API REST<br/>formulaire envoyé"]
```

Le cours sur l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md) a laissé une place vide : l'adaptateur web. Ce cours la remplit côté page, avec un HTML qui dit le sens de chaque bloc.

Les trois cours suivants partent de cette page. Le [CSS](css-mise-en-page.md) l'habille pour la tablette de 800 px, sans toucher à l'arbre du document. L'[accessibilité](accessibilite-rgaa.md) contrôle tout. Le cours [HTTP et API REST](http-api-rest.md) suit le formulaire jusqu'au serveur, puis revient avec la réponse du domaine.

# Exemple travaillé

On écrit la page du bon `WO-2026-014` : machine `PRESSE-03`, budget 480 min, trois interventions de 90, 150 et 120 min. D'un coup d'œil, le technicien doit voir ce qui reste.

**Étape 1 — Le squelette.** On part du document de la règle 1, avec le titre d'onglet « Bon de travail WO-2026-014 · GMAO de l'atelier ».

**Étape 2 — Les régions.** Un `<header>` avec la `<nav>`, un `<main>` qui contient l'`<article>` du bon, un `<footer>`.

**Étape 3 — Le plan.** Un `<h1>` pour le bon, puis deux `<h2>` : « Interventions » et « Enregistrer une intervention ».

**Étape 4 — Les données et la saisie.** Le tableau de la règle 3, la phrase « Total : 360 min. Reste : 120 min. », puis le formulaire de la règle 4 et ses deux étiquettes.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; interventions $d_1 = 90$, $d_2 = 150$, $d_3 = 120$ min.
- **Méthode.** La vue calcule le total puis le reste : $T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360$ min et $R = B - T = 480 - 360 = 120$ min.
- **Résultat.** La page affiche $R = 120$ min ; elle compte 1 titre `h1`, 2 titres `h2`, 3 lignes de tableau, et autant d'étiquettes que de champs : $2 = 2$.
- **Interprétation.** Le technicien lit « Reste : 120 min » sans calculer ; le lecteur d'écran suit le même plan que les yeux.

Le programme suivant part de la vue que rend le service d'application : un objet-valeur figé (voir [la programmation orientée objet](../python/poo.md) pour les classes). L'adaptateur écrit le HTML, puis on compte les éléments de la page.

```python run
from dataclasses import dataclass
from html import escape

ORDER_ID = "WO-2026-014"
BUDGET_MIN = 480
DONE = ((90, "Changement du joint"), (150, "Réglage de la course"),
        (120, "Contrôle hydraulique"))


@dataclass(frozen=True)
class InterventionLine:
    minutes: int
    comment: str


@dataclass(frozen=True)
class WorkOrderView:
    order_id: str
    budget: int
    lines: tuple[InterventionLine, ...]

    @property
    def total(self) -> int:
        return sum(line.minutes for line in self.lines)

    @property
    def rest(self) -> int:
        return self.budget - self.total


def render(view: WorkOrderView) -> str:
    rows = "".join(f"<tr><td>{line.minutes}</td>"
                   f"<td>{escape(line.comment)}</td></tr>"
                   for line in view.lines)
    return (f"<main><article><h1>Bon de travail {escape(view.order_id)}"
            f"</h1><p>Total : {view.total} min. Reste : {view.rest} min.</p>"
            f"<section><h2>Interventions</h2><table><tbody>{rows}"
            "</tbody></table></section><section><h2>Enregistrer une "
            'intervention</h2><form><label for="minutes">Durée (minutes)'
            '</label><input id="minutes" type="number"><label for="comment">'
            'Commentaire</label><textarea id="comment"></textarea>'
            "</form></section></article></main>")


lines = tuple(InterventionLine(minutes, comment) for minutes, comment in DONE)
view = WorkOrderView(ORDER_ID, BUDGET_MIN, lines)
page = render(view)
print(f"Total : {view.total} min ; reste : {view.rest} min")
print(f"h1 : {page.count('<h1>')} ; h2 : {page.count('<h2>')} ; "
      f"lignes : {page.count('<tr>')}")
fields = page.count("<input") + page.count("<textarea")
print(f"Champs : {fields} ; étiquettes : {page.count('<label')}")
```

# Pièges classiques

> **Piège classique** : choisir un titre pour sa taille. On met un `<h4>` sous le `<h1>` parce qu'il est « moins gros ».
>
> Le plan saute deux niveaux : le lecteur d'écran annonce un niveau 4 sans niveau 2 ni 3, et le technicien aveugle croit avoir manqué une partie.
>
> Moyen de détection : relever les titres avec `html.parser` (règle 2) ; chaque niveau vérifie $n' \leq n + 1$.

> **Piège n°2** : remplacer l'étiquette par un texte d'exemple. Un `placeholder="Durée"` dans le champ, sans `<label>`, paraît plus compact.
>
> Ce texte disparaît dès la première frappe, et il est pâle au soleil de l'atelier. Beaucoup de lecteurs d'écran ne l'annoncent pas comme un nom.
>
> Moyen de détection : chaque `<input>` et chaque `<textarea>` a un `id` repris par le `for` d'un `<label>` (exercice 3).

> **Piège n°3** : écrire le commentaire saisi dans la page sans l'échapper. Une simple chaîne formatée `f"<td>{comment}</td>"` suffit à ouvrir une faille XSS.
>
> Le script d'un utilisateur malveillant s'exécute alors chez tous ceux qui ouvrent le bon.
>
> Moyen de détection : tout texte venu de l'extérieur passe par `html.escape` dans l'adaptateur ; un test envoie `<script>` et vérifie qu'aucun chevron ne reste.

> **Piège n°4** : croire que `min`, `max` ou `required` protègent le domaine. Ces contrôles ne s'exécutent que dans le navigateur.
>
> Une requête envoyée directement au serveur les contourne, et un bon dépasserait 480 min si la règle n'était que dans la page.
>
> Moyen de détection : la règle du budget est testée sur `WorkOrder`, sans page ; le formulaire n'en est qu'un rappel.

# Exercices corrigés

Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Contrôler le plan d'une page

Un stagiaire a écrit la page du bon avec cinq titres, dans cet ordre : `<h1>` « Bon de travail WO-2026-014 », `<h3>` « Interventions », `<h2>` « Enregistrer une intervention », `<h4>` « Aide à la saisie », `<h2>` « Historique ».

1. Pour chaque passage d'un titre au suivant, dites s'il est permis.
2. Comptez les fautes et proposez une correction.

**Solution**

Sur les quatre passages, deux sont des sauts interdits : de `<h1>` à `<h3>`, et de `<h2>` à `<h4>`. On corrige en changeant « Interventions » en `<h2>` et « Aide à la saisie » en `<h3>`. Le plan devient h1, h2, h2, h3, h2.

::: demonstration

**Données.** Niveaux des cinq titres, dans l'ordre : $n_1 = 1$, $n_2 = 3$, $n_3 = 2$, $n_4 = 4$, $n_5 = 2$.

**On cherche.** Le nombre de passages interdits.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque passage, l'écart $e = n_{k+1} - n_k$ vérifie $e \leq 0$, $e = 1$ ou $e \geq 2$ ; ces trois cas couvrent tous les entiers.

**Étape 1, la règle.** D'après la règle 2, le passage du titre $k$ au titre $k + 1$ est permis si et seulement si :

$$n_{k+1} \leq n_k + 1$$

On soustrait $n_k$ aux deux membres, ce qui donne une condition sur l'écart :

$$e = n_{k+1} - n_k \leq 1$$

**Étape 2, les trois cas.** On calcule les quatre écarts et on les classe.

:::: calcul Écarts entre titres successifs
- [4] Cinq titres donnent $5 - 1 = 4$ passages, pour $k = 1, 2, 3, 4$.
- [3] Écarts : $e_1 = 3 - 1 = 2$, $e_2 = 2 - 3 = -1$, $e_3 = 4 - 2 = 2$, $e_4 = 2 - 4 = -2$.
- [3] Cas $e \leq 0$, on remonte dans le plan : $e_2$ et $e_4$, donc 2 passages permis.
- [3] Cas $e = 1$, on descend d'un niveau : aucun passage.
- [3] Cas $e \geq 2$, saut de niveau : $e_1$ et $e_3$, donc 2 passages interdits.
- [4] On vérifie que rien n'est oublié : $2 + 0 + 2 = 4$ passages.
- [1] Résultat : 2 passages interdits sur 4.

::::

**Étape 3, la correction.** On pose $n_2 = 2$ et $n_4 = 3$. Les écarts deviennent $1$, $0$, $1$ et $-1$. Or chacun vérifie $e \leq 1$, donc le plan corrigé n'a plus aucun saut.

**Conclusion.** Le plan du stagiaire a 2 sauts de niveau sur 4 passages ; avec « Interventions » en `<h2>` et « Aide à la saisie » en `<h3>`, il n'en a plus aucun.

:::

```python run
from html.parser import HTMLParser

HEADING_TAGS = {"h1": 1, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}
MAX_STEP = 1
PAGE = """<h1>Bon de travail WO-2026-014</h1><h3>Interventions</h3>
<h2>Enregistrer une intervention</h2><h4>Aide à la saisie</h4>
<h2>Historique</h2>"""


class HeadingLevels(HTMLParser):
    """Reads an HTML page and keeps the level of each heading."""

    def __init__(self) -> None:
        super().__init__()
        self.levels: list[int] = []

    def handle_starttag(self, tag, attrs) -> None:
        if tag in HEADING_TAGS:
            self.levels.append(HEADING_TAGS[tag])


FIXED_LEVELS = [1, 2, 2, 3, 2]


def gaps_between(levels: list[int]) -> list[int]:
    return [current - previous
            for previous, current in zip(levels, levels[1:])]


def count_jumps(levels: list[int]) -> int:
    return sum(1 for gap in gaps_between(levels) if gap > MAX_STEP)


parser = HeadingLevels()
parser.feed(PAGE)
levels = parser.levels
gaps = gaps_between(levels)
print(f"Niveaux : {levels} ; écarts : {gaps}")
print(f"Sauts interdits : {count_jumps(levels)} sur {len(gaps)}")
print(f"Plan corrigé {FIXED_LEVELS} : {count_jumps(FIXED_LEVELS)} saut")
```

## Exercice 2 — Neutraliser un commentaire piégé

Un utilisateur malveillant saisit ce commentaire dans le formulaire du bon : `<script>alert("WO")</script>`.

1. Écrivez le texte échappé par `html.escape`.
2. Calculez sa longueur, en caractères, à partir de celle du texte saisi.
3. Expliquez pourquoi le navigateur n'exécute plus rien.

**Solution**

Le texte échappé est `&lt;script&gt;alert(&quot;WO&quot;)&lt;/script&gt;`. Il compte 50 caractères, contre 28 pour la saisie. Il ne contient plus aucun chevron : le navigateur n'y voit aucune balise et affiche le texte tel que l'utilisateur l'a tapé.

::: demonstration

**Données.** Le texte saisi, `<script>alert("WO")</script>` ; les remplacements de la règle 5.

**On cherche.** La longueur $L'$ du texte échappé.

**Raisonnement.** Démonstration directe : on compte les caractères du texte saisi, puis ce que chaque remplacement ajoute.

**Étape 1, la longueur saisie.** On découpe le texte en trois morceaux : `<script>` (8 caractères), `alert("WO")` (11 caractères) et `</script>` (9 caractères).

$$L = 8 + 11 + 9 = 28$$

**Étape 2, les remplacements.** Chaque caractère spécial est remplacé par une entité plus longue. Un chevron devient une entité de 4 caractères, un guillemet une entité de 6 caractères. Avec $c$ chevrons et $g$ guillemets, la longueur échappée vaut donc :

$$L' = L + (4 - 1)\,c + (6 - 1)\,g = L + 3c + 5g$$

:::: calcul Longueur du texte échappé
- [4] Le texte ne contient ni `&` ni `'` : seuls `<`, `>` et `"` sont remplacés.
- [3] On compte 2 caractères `<`, 2 caractères `>` et 2 caractères `"`.
- [4] Les chevrons sont donc $2 + 2 = 4$, et les guillemets 2.
- [3] `&lt;` et `&gt;` ont 4 caractères au lieu de 1 : chacun ajoute $4 - 1 = 3$ caractères.
- [3] `&quot;` a 6 caractères au lieu de 1 : il ajoute $6 - 1 = 5$ caractères.
- [2] Allongement total : $4 \times 3 + 2 \times 5 = 12 + 10 = 22$ caractères.
- [4] Application numérique : $L' = L + 22 = 28 + 22$.
- [1] Résultat : $L' = 50$ caractères.

::::

**Étape 3, pourquoi plus rien ne s'exécute.** Le navigateur ne reconnaît une balise que si elle commence par `<`. Or le texte échappé ne contient plus aucun `<` : il est donc lu comme du texte, et `&lt;` s'affiche « < » à l'écran.

**Conclusion.** Le commentaire échappé compte 50 caractères, sans aucun chevron ; il s'affiche tel quel et aucun script ne s'exécute.

:::

```python run
from html import escape

COMMENT = '<script>alert("WO")</script>'
ENTITIES = {"<": "&lt;", ">": "&gt;", '"': "&quot;"}

escaped = escape(COMMENT)
growth = sum(COMMENT.count(char) * (len(entity) - 1)
             for char, entity in ENTITIES.items())
print(f"Échappé : {escaped}")
print(f"Longueur saisie : {len(COMMENT)} ; allongement : {growth}")
print(f"Longueur échappée : {len(escaped)} = {len(COMMENT) + growth}")
print(f"Chevrons restants : {escaped.count('<') + escaped.count('>')}")
```

## Exercice 3 — La page du bon, adaptateur testé (exercice pivot : la page, adaptateur primaire)

On écrit l'adaptateur qui rend la page du bon `WO-2026-014` (budget 480 min, interventions de 90, 150 et 120 min). Il reçoit une vue `WorkOrderView` du service d'application, jamais l'agrégat : le domaine ignore tout du HTML. Chaque champ du formulaire est produit par une seule fonction, `labelled_field`.

1. Écrivez trois tests sans navigateur. Le premier vérifie le total 360 min, le reste 120 min et les 3 lignes du tableau. Le deuxième vérifie que chaque champ a une étiquette reliée. Le troisième vérifie qu'un commentaire `<script>` est échappé.
2. Démontrez que la page rendue n'a aucun champ sans étiquette, quel que soit le bon affiché.

**Solution**

Les trois tests passent : la page affiche « Total : 360 min. Reste : 120 min. », compte 2 champs et 2 étiquettes reliées, et ne contient aucune balise `<script>`.

La garantie vient de la construction : `labelled_field` écrit toujours l'étiquette et le champ ensemble, avec le même identifiant.

::: demonstration

**Données.** Budget $B = 480$ min ; interventions $d_1 = 90$, $d_2 = 150$, $d_3 = 120$ min ; la fonction `labelled_field(field_id, text, control)` écrit `<label for="field_id">` puis le champ avec `id="field_id"`.

**On cherche.** Le total, le reste, et la preuve que tout champ de la page a son étiquette.

**Raisonnement.** Démonstration par l'absurde : supposons que la page contienne un champ sans étiquette reliée, et montrons que cela contredit la construction de la page.

**Étape 1, le calcul de la vue.** Le service d'application rend une vue, qui calcule le total et le reste à partir des durées.

:::: calcul Total et reste du bon
- [4] Le total est la somme des durées des interventions, calculée par la vue.
- [3] $T = d_1 + d_2 + d_3 = 90 + 150 + 120$, soit $90 + 150 = 240$ puis $240 + 120 = 360$ min.
- [3] Le reste est l'écart entre budget et total : $R = B - T$.
- [4] Application numérique : $R = 480 - 360$.
- [1] Résultat : $T = 360$ min et $R = 120$ min.

::::

**Étape 2, la supposition.** Supposons que la page contienne un champ `<input>` ou `<textarea>` dont l'`id`, noté $i$, n'est repris par le `for` d'aucun `<label>`.

**Étape 3, la contradiction.** Le seul texte qui varie d'un bon à l'autre, les commentaires et le numéro du bon, passe par `html.escape` (règle 5) : il ne peut donc ajouter aucune balise, ni `<input>` ni `<textarea>`.

Ainsi l'adaptateur n'écrit un champ que par `labelled_field`. Cette fonction écrit dans la même chaîne `<label for="i">` puis le champ `id="i"`. Le champ d'identifiant $i$ a donc une étiquette avec `for="i"` : cela contredit la supposition.

**Étape 4, le comptage.** La supposition est fausse, donc chaque champ a son étiquette. Le formulaire appelle `labelled_field` deux fois (durée, commentaire) : il a 2 champs et 2 étiquettes, quel que soit le bon affiché.

**Conclusion.** La page affiche un total de 360 min et un reste de 120 min ; ses 2 champs ont chacun leur étiquette reliée, et cela vaut pour tout bon.

:::

```python run
from dataclasses import dataclass
from html import escape
from html.parser import HTMLParser

ORDER_ID = "WO-2026-014"
BUDGET_MIN = 480
DONE_MIN = (90, 150, 120)
COMMENTS = ("joint", "course", "hydraulique")
ATTACK = "<script>alert(1)</script>"
FORM_ACTION = f"/work-orders/{ORDER_ID}/interventions"


@dataclass(frozen=True)
class InterventionLine:
    minutes: int
    comment: str


@dataclass(frozen=True)
class WorkOrderView:
    """Read model given by the application service to the page."""
    order_id: str
    budget: int
    lines: tuple[InterventionLine, ...]

    @property
    def total(self) -> int:
        return sum(line.minutes for line in self.lines)

    @property
    def rest(self) -> int:
        return self.budget - self.total


def labelled_field(field_id: str, text: str, control: str) -> str:
    label = f'<label for="{field_id}">{escape(text)}</label>'
    return label + control.format(field_id=field_id)


def render(view: WorkOrderView) -> str:
    rows = "".join(f"<tr><td>{line.minutes}</td>"
                   f"<td>{escape(line.comment)}</td></tr>"
                   for line in view.lines)
    fields = (labelled_field("minutes", "Durée (minutes)",
                             '<input id="{field_id}" name="{field_id}"'
                             ' type="number" min="1" required>')
              + labelled_field("comment", "Commentaire",
                               '<textarea id="{field_id}"'
                               ' name="{field_id}"></textarea>'))
    return (f"<h1>Bon de travail {escape(view.order_id)}</h1>"
            f"<p>Total : {view.total} min. Reste : {view.rest} min.</p>"
            f"<table><tbody>{rows}</tbody></table>"
            f'<form method="post" action="{FORM_ACTION}">{fields}'
            '<button type="submit">Enregistrer</button></form>')


class PageReader(HTMLParser):
    """Reads the rendered page as a browser would, without a browser."""

    def __init__(self) -> None:
        super().__init__()
        self.rows = 0
        self.scripts = 0
        self.field_ids: list[str | None] = []
        self.label_fors: list[str | None] = []

    def handle_starttag(self, tag, attrs) -> None:
        attributes = dict(attrs)
        if tag == "tr":
            self.rows += 1
        if tag == "script":
            self.scripts += 1
        if tag in ("input", "textarea"):
            self.field_ids.append(attributes.get("id"))
        if tag == "label":
            self.label_fors.append(attributes.get("for"))


def render_and_read(comments: tuple[str, ...]) -> tuple[str, PageReader]:
    lines = tuple(InterventionLine(minutes, comment)
                  for minutes, comment in zip(DONE_MIN, comments))
    page = render(WorkOrderView(ORDER_ID, BUDGET_MIN, lines))
    reader = PageReader()
    reader.feed(page)
    return page, reader


def test_shows_total_and_rest() -> None:
    page, reader = render_and_read(COMMENTS)
    assert "Total : 360 min. Reste : 120 min." in page
    assert reader.rows == len(DONE_MIN)
    print(f"Synthèse : total 360 min, reste 120 min, {reader.rows} lignes")


def test_every_field_has_label() -> None:
    _, reader = render_and_read(COMMENTS)
    assert len(reader.field_ids) == len(reader.label_fors)
    assert set(reader.field_ids) <= set(reader.label_fors)
    print(f"Champs : {len(reader.field_ids)} ; "
          f"étiquettes reliées : {len(reader.label_fors)}")


def test_escapes_comment() -> None:
    _, reader = render_and_read((ATTACK,) + COMMENTS[1:])
    assert reader.scripts == 0
    print(f"Balises script dans la page : {reader.scripts}")


TESTS = [test_shows_total_and_rest, test_every_field_has_label,
         test_escapes_comment]
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis")
```

# Ce qu'il faut retenir

- Le HTML décrit le sens du contenu ; le CSS décrit son apparence. On choisit chaque élément pour ce qu'il est.

- Une page valide a son `<!DOCTYPE html>`, sa langue `lang="fr"`, son encodage `utf-8`, sa fenêtre `viewport` et son `<title>`.

- Les régions `<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, `<footer>` découpent la page pour tous les lecteurs.

- Les titres forment un plan : un seul `<h1>`, puis aucun saut de niveau.

  - $\boldsymbol{n' \leq n + 1}$ pour deux titres successifs

- Un tableau de données a son `<caption>` et ses `<th scope="col">` ; il ne sert jamais à la mise en page.

- Chaque champ de formulaire a son `<label for>` qui reprend son `id`. Les contrôles du navigateur ne remplacent pas ceux du domaine.

- Tout texte saisi est échappé par `html.escape` dans l'adaptateur, au moment d'écrire la page : c'est la parade contre le XSS.

- La page est un adaptateur primaire : elle lit une vue et appelle `RecordIntervention`, jamais l'agrégat.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Démarrer une page | `<!DOCTYPE html>`, `lang`, `charset`, `viewport`, `<title>` | Règle 1 |
| Vérifier la validité | validateur du W3C, validator.w3.org | Règle 1 |
| Découper la page | `<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, `<footer>` | Ce que la méthode représente |
| Écrire le plan | `<h1>` unique, puis $n' \leq n + 1$ | Règle 2, exercice 1 |
| Contrôler le plan en Python | `html.parser.HTMLParser`, `handle_starttag` | Règle 2 |
| Présenter des données | `<table>`, `<caption>`, `<th scope="col">` | Règle 3 |
| Recueillir une saisie | `<form>`, `<label for>`, `<input type="number">`, `<button>` | Règle 4 |
| Bloquer le XSS | `html.escape` dans l'adaptateur | Règle 5, exercice 2 |
| Brancher la page sur le domaine | vue `WorkOrderView`, service `RecordIntervention` | Règle 6, exercice 3 |

# Ressources et liens

- [WHATWG, *HTML Living Standard* (la norme)](https://html.spec.whatwg.org/multipage/)
- [WHATWG, *HTML Living Standard* : les éléments de section](https://html.spec.whatwg.org/multipage/sections.html)
- [Mozilla Developer Network (MDN) : HTML, référence des éléments (en français)](https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements)
- [MDN : l'élément `label`](https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements/label)
- [W3C, service de validation du HTML (Markup Validation Service)](https://web.archive.org/web/20261217130939/https://validator.w3.org/)
- [Open Worldwide Application Security Project (OWASP), *Cross Site Scripting Prevention Cheat Sheet*](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [Documentation Python : `html`, dont `html.escape`](https://docs.python.org/fr/3/library/html.html)
- [Documentation Python : `html.parser`, analyseur HTML](https://docs.python.org/fr/3/library/html.parser.html)
- [Martin Fowler, *Presentation Domain Data Layering*](https://martinfowler.com/bliki/PresentationDomainDataLayering.html)
- [Alistair Cockburn, *Hexagonal Architecture*](https://alistair.cockburn.us/hexagonal-architecture/)
- [Eric Evans, *DDD Reference*](https://www.domainlanguage.com/ddd/reference/)
