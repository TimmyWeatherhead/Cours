---
id: Timmy-INF-WEB-HSEM-001
titre: "Le HTML sémantique : structurer une page web"
niveau: debutant
classe: BAC+1
filiere: [BUT]
tags: [but-informatique, web, html, semantique, formulaire, xss]
metiers: [Automatisme, Développement avec l'IA]
ordre: 1
resume: Une page web peut être jolie et illisible pour une personne aveugle, un moteur de recherche ou un collègue. Ce cours apprend à dire ce qu'est chaque morceau d'une page, un titre, une liste, un bouton, un champ à remplir, puis à protéger la page contre les textes piégés.
---

> **Fil rouge Développement web** · **Vient de** : [diagramme de cas d'utilisation et scénario](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md) · **Sert à** : [mise en page](css-mise-en-page.md), [accessibilité](accessibilite-rgaa.md), [échanges avec le serveur](http-api-rest.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 1 « Développer des applications informatiques simples » ; apprentissage critique « AC11.04 : Développer des interfaces utilisateurs » ; ressource R1.02 « Développement d'interfaces web » (semestre 1)

**À la fin de ce cours, vous saurez :**

- choisir la balise qui dit ce qu'est chaque contenu (exercices 1 et 2) ;
- construire et contrôler le plan d'une page (exercice 3) ;
- protéger la page contre un texte piégé (exercices 4 et 6) ;
- régler les champs d'un formulaire (exercice 5) ;
- écrire une page testée, sans règle de l'atelier dedans (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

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

::: facile
Une balise ouvre, une autre ferme.
Entre les 2, on met le texte.
C'est comme une boîte avec son nom écrit dessus.
:::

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

![Maquette de la page du bon sur la tablette : en haut l'en-tête et la navigation, au centre la fiche du bon avec ses deux sections, en bas le pied de page](img/hse-regions.svg)

**Sur la maquette.**

- **Cadres de couleur.** Chaque région porte le nom de son élément.
- **Au centre.** `<main>` contient la fiche, `<article>`, et ses deux `<section>`.
- **Interprétation.** Un lecteur d'écran peut sauter d'un cadre à l'autre, comme l'œil le fait.

La même page, vue comme un arbre :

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

::: facile
La page a un haut, un milieu et un bas.
Chaque partie porte un nom.
On trouve vite ce que l'on cherche.
:::

# Les règles et les outils

## Règle 1 : Un document valide : type, langue, encodage, titre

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

Une page est **valide** quand elle respecte la norme : éléments bien imbriqués, attributs permis, identifiants uniques. Le **validateur du W3C** ([validator.w3.org](https://validator.w3.org/)) lit la page et liste chaque erreur avec sa ligne. On le lance avant chaque livraison.

::: facile
Toutes les pages commencent de la même façon.
On dit la langue, les accents et le titre.
Un site gratuit vérifie la page.
:::

## Règle 2 : Des titres hiérarchisés, sans saut de niveau

Les titres vont de `<h1>` à `<h6>`. Ils forment le **plan** de la page, comme la table des matières d'un rapport. Deux règles suffisent.

- **Un seul titre de niveau 1.** Le `<h1>` dit le sujet de la page : « Bon de travail WO-2026-014 ». La norme tolère plusieurs `<h1>`, mais un seul est la bonne pratique.
- **Pas de saut de niveau.** La norme l'impose : après un titre de niveau $n$, le titre suivant a un niveau $n' \leq n + 1$. Un `<h4>` juste après un `<h2>` est une faute.

Cette règle a une conséquence : le titre numéro $k$ de la page a un niveau au plus égal à $k$.

$$n_k \leq k$$

Un `<h4>` ne peut donc pas apparaître avant le quatrième titre.

::: demonstration Un niveau de titre se mérite

**Données.** Les titres d'une page, numérotés 1, 2, 3… dans l'ordre. Le premier est un `<h1>`. Le niveau augmente de 1 au plus d'un titre au suivant.

**On cherche.** Une limite au niveau $n_k$ du titre numéro $k$.

**Raisonnement.** Démonstration par récurrence : on vérifie le premier titre, puis on passe d'un titre au suivant.

:::: calcul D'un titre au suivant
- [3] Premier titre : $n_1 = 1$, donc $n_1 \leq 1$ est vrai.
- [4] Supposons $n_k \leq k$. La règle des titres donne $n_{k+1} \leq n_k + 1$.
- [4] On remplace $n_k$ par sa limite : $n_k + 1 \leq k + 1$.
- [1] La propriété passe donc au titre suivant :

  $$n_{k+1} \leq k + 1$$

::::

**Conclusion.** Le niveau du titre numéro $k$ ne dépasse jamais $k$ (nombre sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 178](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : principe de l'invariant.

:::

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

::: facile
Les titres sont comme un escalier.
On descend 1 marche à la fois.
On peut remonter de plusieurs marches.
:::

## Règle 3 : Liens, listes et tableaux de données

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

::: facile
Un lien mène à une autre page.
Une liste range des choses pareilles.
Un tableau range des nombres en lignes et en colonnes.
:::

## Règle 4 : Un formulaire : chaque champ a son étiquette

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

Ces contrôles du navigateur aident le technicien, sans rien garantir. N'importe qui peut envoyer une requête au serveur sans passer par la page. Un autre cours décrit ces échanges : [protocole de transfert hypertexte (HTTP) et les interfaces de programmation (API) au style transfert d'état représentationnel (REST)](http-api-rest.md). La règle des 480 min reste donc dans le domaine.

::: facile
Un **formulaire** sert à écrire des informations.
Chaque champ a une **étiquette**.
L'étiquette dit ce qu'on écrit dans le champ.
Par exemple : « Durée (minutes) ».
Le serveur vérifie aussi les règles de l'atelier.
:::

## Règle 5 : Échapper tout texte saisi avant de l'écrire dans la page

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

Le texte échappé est plus long. Avec $c$ chevrons, $e$ esperluettes `&` et $g$ guillemets ou apostrophes, sa longueur passe de $L$ à :

$$L' = L + 3c + 4e + 5g$$

::: demonstration Longueur d'un texte échappé

**Données.** Un texte de $L$ caractères, dont $c$ chevrons, $e$ esperluettes et $g$ guillemets ou apostrophes. Les cinq remplacements du tableau.

**On cherche.** La longueur $L'$ du texte échappé.

**Raisonnement.** Démonstration directe : on range les caractères en groupes séparés, puis on additionne ce que chaque groupe ajoute.

:::: calcul Ce qu'ajoute chaque remplacement
- [3] Un chevron devient `&lt;` ou `&gt;`, soit 4 caractères au lieu de 1 : il ajoute 3.
- [3] Une esperluette devient `&amp;`, soit 5 caractères : elle ajoute 4. Un guillemet ou une apostrophe devient `&quot;` ou `&#x27;`, soit 6 caractères : il ajoute 5.
- [4] Aucun caractère n'est dans deux groupes, et les autres caractères ne changent pas. On additionne donc les trois ajouts.
- [1] On obtient :

  $$L' = L + 3c + 4e + 5g$$

::::

**Conclusion.** Chaque caractère spécial allonge le texte d'une quantité fixe (en caractères).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 658](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : « Sum Rule », la somme sur des groupes séparés.

:::

![Le commentaire piégé part du formulaire, reste brut dans le domaine et la base, puis passe par html.escape dans l'adaptateur avant d'arriver à la page](img/hse-echapper.svg)

**Sur le schéma.**

- **En orange.** Le texte brut, tel qu'il a été tapé.
- **En vert.** Le texte échappé, seulement à la sortie.
- **Interprétation.** Il y a un seul endroit où l'on échappe, donc un seul endroit à tester.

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

## Règle 6 : La page est un adaptateur primaire

Le **domaine** est la partie du programme qui porte les règles de l'atelier, comme le budget de 480 min d'un bon. Elles sont rassemblées dans l'objet `WorkOrder`, appelé **agrégat**. Vous approfondirez ces notions en deuxième et troisième année.

Dans l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), la page web est un **adaptateur primaire** : elle traduit une action du technicien en appel d'un **cas d'utilisation**, une action du métier comme « enregistrer une intervention ». Elle ne touche jamais l'agrégat `WorkOrder` elle-même.

- **Pour afficher.** Un **service d'application**, la porte d'entrée du domaine, rend une **vue** `WorkOrderView`. C'est un **objet-valeur** : un objet défini par ses valeurs, qu'on ne modifie plus, et qui ne contient que ce que la page montre. L'adaptateur écrit le HTML à partir de cette vue.
- **Pour enregistrer.** Le formulaire envoie `minutes` et `comment`. L'adaptateur lit ces champs, appelle `RecordIntervention`, puis réaffiche la page ou un message de refus.

::: facile
La page montre et transmet.
Les règles de l'atelier restent dans le programme central.
:::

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

::: facile
Élément : 1 morceau de la page.
Étiquette : le nom écrit devant un champ.
Échapper : rendre un texte sans danger.
:::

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

**Étape 1, Le squelette.** On part du document de la règle 1, avec le titre d'onglet « Bon de travail WO-2026-014 · GMAO de l'atelier ».

**Étape 2, Les régions.** Un `<header>` avec la `<nav>`, un `<main>` qui contient l'`<article>` du bon, un `<footer>`.

**Étape 3, Le plan.** Un `<h1>` pour le bon, puis deux `<h2>` : « Interventions » et « Enregistrer une intervention ».

**Étape 4, Les données et la saisie.** Le tableau de la règle 3, la phrase « Total : 360 min. Reste : 120 min. », puis le formulaire de la règle 4 et ses deux étiquettes.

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

> **Piège classique** : choisir un titre pour sa taille. **Copie fautive :** un `<h4>` sous le `<h1>`, « parce qu'il est moins gros ». **Diagnostic :** le lecteur d'écran annonce un niveau 4 sans niveau 2 ni 3 ; on croit avoir manqué une partie. **Correction :** un `<h2>`, dont le CSS réduit la taille.

> **Piège n°2** : remplacer l'étiquette par un texte d'exemple. **Copie fautive :** `<input placeholder="Durée">`. **Diagnostic :** ce texte disparaît dès la première frappe, et il est pâle au soleil. **Correction :** un `<label for>` qui reprend l'`id` du champ (exercice 7).

> **Piège n°3** : écrire un commentaire saisi sans l'échapper. **Copie fautive :** `f"<td>{comment}</td>"`. **Diagnostic :** un `<script>` tapé par quelqu'un s'exécute chez tous les autres. **Correction :** `f"<td>{escape(comment)}</td>"` (exercice 4).

> **Piège n°4** : croire que la page protège les règles. **Copie fautive :** « il y a `max="480"`, le budget est respecté. » **Diagnostic :** une requête envoyée sans la page contourne le contrôle. **Correction :** la règle reste dans `WorkOrder` ; le formulaire n'en est qu'un rappel.

> **Piège n°5** : faire un bouton avec une boîte. **Copie fautive :** `<div onclick="save()">Enregistrer</div>`. **Diagnostic :** la touche Tab l'ignore, et le lecteur d'écran lit un simple texte. **Correction :** `<button type="submit">Enregistrer</button>`.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La bonne balise

**Difficulté : 1/5**

**Énoncé.** Pour chaque contenu, choisissez l'élément HTML qui dit ce qu'il est.

1. Le menu « Bons de travail, Machines, Pièces ».
2. Les étapes pour changer un joint, dans l'ordre.
3. Les durées des trois dernières interventions, avec leur date.
4. Le texte « Enregistrer », qui envoie le formulaire.
5. Le texte « Fiche de la machine PRESSE-03 », qui ouvre une autre page.

**Solution**

| Contenu | Élément | Raison |
|---|---|---|
| menu | `<nav>` avec une liste `<ul>` | des liens de navigation, sans ordre imposé |
| étapes | `<ol>` | l'ordre compte |
| durées et dates | `<table>` | des lignes et des colonnes |
| « Enregistrer » | `<button>` | il déclenche une action |
| « Fiche de la machine » | `<a href>` | il mène à une autre page |

La question à se poser entre bouton et lien : est-ce que je **fais** quelque chose, ou est-ce que je **vais** quelque part ?

## Exercice 2 — La page d'une recette

**Difficulté : 2/5**

**Énoncé.** Un ami écrit la page de sa recette de crêpes.

```html
<h1>Crêpes de Mamie</h1>
<h3>Ingrédients</h3>
<p>250 g de farine</p>
<p>3 œufs</p>
<h3>Préparation</h3>
<p>1. Mélanger <b>la farine et les œufs</p></b>
<p>2. Laisser reposer 1 h</p>
```

1. Trouvez les quatre erreurs de structure.
2. Récrivez la page.

**Solution**

1. **Les quatre erreurs.**
   - **Les titres.** On passe du niveau 1 au niveau 3.
   - **Les ingrédients.** C'est une liste sans ordre, écrite en paragraphes.
   - **Les étapes.** C'est une liste ordonnée, numérotée à la main.
   - **L'imbrication.** `<b>` s'ouvre dans `<p>` et se ferme après lui.
2. **La page corrigée.** Le navigateur numérote seul les étapes :

```html
<h1>Crêpes de Mamie</h1>
<h2>Ingrédients</h2>
<ul>
  <li>250 g de farine</li>
  <li>3 œufs</li>
</ul>
<h2>Préparation</h2>
<ol>
  <li>Mélanger <b>la farine et les œufs</b></li>
  <li>Laisser reposer 1 h</li>
</ol>
```

## Exercice 3 — Contrôler le plan d'une page

**Difficulté : 2/5**

**Énoncé.** Un stagiaire a écrit cinq titres, dans cet ordre : `<h1>` « Bon de travail WO-2026-014 », `<h3>` « Interventions », `<h2>` « Enregistrer une intervention », `<h4>` « Aide à la saisie », `<h2>` « Historique ».

1. Pour chaque passage d'un titre au suivant, dites s'il est permis.
2. Comptez les fautes et proposez une correction.

**Solution**

:::: calcul Écarts entre titres successifs
- [3] On note $n_k$ le niveau du titre $k$, et $e_k = n_{k+1} - n_k$ l'écart au suivant. Le passage est permis si $e_k \leq 1$.
- [2] Les niveaux sont 1, 3, 2, 4, 2. Les écarts valent donc $+2$, $-1$, $+2$ et $-2$.
- [4] Un écart négatif remonte dans le plan : il est toujours permis. Seuls les deux écarts $+2$ sont des sauts.
- [1] Sur quatre passages, on trouve :

  $$e_1 = e_3 = 2 > 1 \text{, soit 2 fautes}$$

::::

**La correction.** « Interventions » passe en `<h2>` et « Aide à la saisie » en `<h3>`. Le plan devient h1, h2, h2, h3, h2, et le plus grand écart vaut 1.

![Deux plans en escalier : à gauche, les niveaux 1, 3, 2, 4, 2 avec deux sauts en rouge ; à droite, 1, 2, 2, 3, 2 sans saut](img/hse-plan.svg)

**Sur le schéma.**

- **À gauche.** Deux flèches rouges descendent de deux marches d'un coup.
- **À droite.** On descend une marche à la fois ; on peut remonter de plusieurs.
- **Interprétation.** Un titre plus profond doit toujours avoir son titre parent juste au-dessus de lui dans le plan.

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
## Exercice 4 — Neutraliser un commentaire piégé

**Difficulté : 3/5**

**Énoncé.** Quelqu'un saisit ce commentaire dans le formulaire du bon : `<script>alert("WO")</script>`.

1. Écrivez le texte échappé.
2. Calculez sa longueur à partir de celle du texte saisi.
3. Pourquoi le navigateur n'exécute-t-il plus rien ?
4. Le champ de la base de données accepte 40 caractères. Faut-il y ranger le texte échappé ?

**Solution**

1. **Le texte échappé.** `&lt;script&gt;alert(&quot;WO&quot;)&lt;/script&gt;`

:::: calcul Longueur du texte échappé
- [3] D'après la [formule du cours](#regle-5-echapper-tout-texte-saisi-avant-de-l-ecrire-dans-la-page), $L' = L + 3c + 4e + 5g$, avec $c$ chevrons, $e$ esperluettes et $g$ guillemets.
- [2] Le texte saisi a $L = 8 + 11 + 9 = 28$ caractères : la balise ouvrante, l'appel, la balise fermante.
- [4] On compte les caractères spéciaux : $c = 4$, $e = 0$ et $g = 2$.
- [1] On remplace :

  $$L' = 28 + 3 \times 4 + 5 \times 2 = 50 \text{ caractères}$$

::::

3. **Il ne reste aucun `<`.** Le navigateur ne peut commencer une balise que sur ce signe. Il affiche donc le texte tel qu'il a été tapé.
4. **Non.** On range le texte brut, de 28 caractères, et l'on échappe au moment d'écrire la page. Le texte échappé n'entrerait pas dans le champ, et il serait illisible dans un message ou un fichier.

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
## Exercice 5 — Les valeurs que le champ accepte

**Difficulté : 3/5**

**Énoncé.** L'atelier compte ses durées par quarts d'heure. Un collègue écrit :

```html
<input id="minutes" type="number" min="1" max="480" step="15">
```

Un technicien tape 90, et le navigateur refuse. Selon la norme, les valeurs permises partent de `min` et avancent de `step` en `step`.

1. Écrivez les valeurs permises en fonction de $a$ (`min`), $b$ (`max`) et $s$ (`step`). Combien y en a-t-il ?
2. Pourquoi 90 est-il refusé ? Quelles valeurs voisines passent ?
3. Corrigez le champ. Combien de valeurs accepte-t-il alors ?

**Solution**

:::: calcul Valeurs permises
- [3] Les valeurs sont $a$, $a + s$, $a + 2s$… : on écrit $v_k = a + k\,s$, avec $k = 0, 1, 2, \dots$
- [4] La dernière vérifie $a + k\,s \leq b$, donc $k \leq (b - a) / s$. On prend la partie entière $K$ de ce nombre.
- [3] En comptant $k = 0$, il y a $N = K + 1$ valeurs.
- [2] Avec le champ du collègue : $(480 - 1) / 15 \approx 31{,}9$, donc $K = 31$ et $N = 32$. Les valeurs sont 1, 16, 31, 46, 61, 76, 91…
- [1] Le nombre 90 n'en fait pas partie, car :

  $$\frac{90 - 1}{15} \approx 5{,}93 \text{ n'est pas entier}$$

::::

**La correction.** Les durées doivent être des multiples de 15 : on écrit `min="15"`. Les valeurs vont de 15 à 480, et il y en a $(480 - 15) / 15 + 1 = 32$.

![Deux échelles de valeurs : avec min égal à 1, les points tombent sur 1, 16, 31, jusqu'à 91 et évitent 90 ; avec min égal à 15, ils tombent sur 15, 30, jusqu'à 90](img/hse-pas.svg)

**Sur le schéma.**

- **En haut.** Partir de 1 décale toutes les valeurs d'une minute.
- **En bas.** Partir de 15 donne des quarts d'heure ronds.
- **Interprétation.** Le nombre de valeurs reste le même, 32 ; seul le point de départ change tout.

```python run
MAX_MIN = 480
STEP_MIN = 15


def allowed(first):
    """Values accepted by the browser: first, first + step, ..."""
    return list(range(first, MAX_MIN + 1, STEP_MIN))


for first in (1, 15):
    values = allowed(first)
    verdict = "accepté" if 90 in values else "refusé"
    shown = ", ".join(map(str, values[:7]))
    print(f"min={first} : {len(values)} valeurs ({shown}…), 90 {verdict}")
```

## Exercice 6 — Échapper deux fois

**Difficulté : 4/5**

**Énoncé.** Le technicien écrit `jeu < 2 mm`. Le programme échappe une première fois avant de ranger le texte, puis une deuxième fois en écrivant la page.

1. Que contient la page ? Que voit le technicien ?
2. Un signe `<` est échappé $k$ fois de suite. Démontrez que sa longueur vaut $4k$.
3. À chaque modification du bon, le texte est relu puis échappé de nouveau. Quelle longueur prend le signe après 50 modifications ?
4. Quelle règle évite ce défaut ?

**Solution**

1. **Un code visible.** Le premier passage donne `&lt;`. Le deuxième échappe le `&`, ce qui donne `&amp;lt;`. Le navigateur décode une seule fois : le technicien lit `jeu &lt; 2 mm`.

::: demonstration

**Données.** Le signe `<`, échappé $k$ fois, avec $k \geq 1$. On note $L_k$ la longueur obtenue.

**On cherche.** $L_k$ en fonction de $k$.

**Raisonnement.** Démonstration par récurrence : on suit ce qu'ajoute un passage de plus.

:::: calcul Un passage de plus
- [3] Premier passage : `<` devient `&lt;`, donc $L_1 = 4 = 4 \times 1$.
- [4] Supposons $L_k = 4k$, avec un seul `&` dans le texte, tout au début. Le passage suivant ne trouve que ce `&` à remplacer.
- [4] Le remplacement de `&` par `&amp;` ajoute 4 caractères, et le nouveau texte a encore un seul `&`, au début.
- [1] La formule passe donc au rang suivant :

  $$L_{k+1} = 4k + 4 = 4(k + 1)$$

::::

**Conclusion.** Après $k$ passages, le signe occupe $4k$ caractères.

:::

3. **Deux cents caractères.** $L_{50} = 4 \times 50 = 200$, pour un seul signe tapé.
4. **Échapper une seule fois, au dernier moment.** La base et le domaine gardent toujours le texte brut.

```python run
from html import escape, unescape

text = "<"
for passes in range(1, 51):
    text = escape(text)
    if passes in (1, 2, 3, 50):
        shown = text if passes < 50 else text[:12] + "..."
        print(f"{passes} passage(s) : {len(text)} caractères, {shown}")

print("Vu à l'écran après 2 passages :",
      unescape(escape(escape("jeu < 2 mm"))))
```

## Exercice 7 — La page du bon, adaptateur testé (exercice pivot : la page, adaptateur primaire)

**Difficulté : 5/5**

**Énoncé.** On écrit l'adaptateur qui rend la page du bon `WO-2026-014` : budget 480 min, interventions de 90, 150 et 120 min. Il reçoit une vue `WorkOrderView`, jamais l'agrégat. Chaque champ du formulaire est écrit par une seule fonction, `labelled_field`.

**Rappel.** Dans l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), un adaptateur primaire traduit une action de l'extérieur en appel du domaine.

1. Quel total et quel reste la page doit-elle afficher ?
2. Écrivez trois tests sans navigateur : la synthèse et les lignes du tableau, les étiquettes, l'échappement.
3. Démontrez que la page n'a aucun champ sans étiquette, quel que soit le bon affiché.

**Solution**

:::: calcul Total et reste du bon
- [3] Le total est la somme des durées : $T = d_1 + d_2 + d_3$. Le reste est l'écart au budget : $R = B - T$.
- [2] Ici, $T = 90 + 150 + 120 = 360$ min.
- [4] La vue fait ce calcul ; la page ne fait que l'afficher.
- [1] Il reste donc :

  $$R = 480 - 360 = 120 \text{ min}$$

::::

::: demonstration

**Données.** L'outil `labelled_field` écrit toujours une étiquette puis un champ, avec le même identifiant. Tout texte saisi passe par `html.escape`.

**On cherche.** Une preuve que chaque champ de la page a son étiquette.

**Raisonnement.** Démonstration par l'absurde : on suppose qu'un champ n'a pas d'étiquette, et l'on cherche d'où il vient.

**Étape 1, la supposition.** Un champ d'identifiant $i$ n'est repris par aucun `<label for>`.

**Étape 2, il ne vient pas d'un texte saisi.** Un texte échappé ne contient aucun `<`. Il ne peut donc ajouter aucune balise.

**Étape 3, il vient de l'adaptateur.** Or l'adaptateur n'écrit un champ que par `labelled_field`, qui écrit aussi `<label for="i">`. Le champ a donc une étiquette : cela contredit la supposition.

**Conclusion.** Chaque champ a son étiquette, pour tout bon et tout commentaire.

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
**Ce que cela représente.**

- **Données.** Un budget de 480 min, trois interventions, un commentaire piégé.
- **Méthode.** On calcule $R = B - T$ dans la vue, on écrit la page, puis on la relit avec `html.parser`.
- **Résultat.** $T = 360$ min et $R = 120$ min ; 2 champs, 2 étiquettes, 0 balise `<script>`.
- **Interprétation.** La garantie vient de la construction : une seule fonction écrit les champs, il n'y a donc qu'un endroit à vérifier.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi écrire `<button>` plutôt qu'une `<div>` colorée ?
2. Après un `<h2>`, quels niveaux de titre sont permis ?
3. Comment relie-t-on une étiquette à son champ ?
4. Un texte de 20 caractères contient un `<` et un `&`. Quelle est sa longueur une fois échappé ?
5. Le champ a `max="480"`.
   - **Question a.** Le serveur doit-il vérifier aussi ?
   - **Question b.** Pourquoi ?

**Solution**

1. **Le bouton a un sens : il répond au clavier et le lecteur d'écran l'annonce.** À revoir : [La sémantique](#la-semantique-dire-ce-que-c-est-pas-a-quoi-cela-ressemble).
2. **`<h1>`, `<h2>` ou `<h3>`.** À revoir : [Règle 2](#regle-2-des-titres-hierarchises-sans-saut-de-niveau).
3. **Le `for` de l'étiquette reprend l'`id` du champ.** À revoir : [Règle 4](#regle-4-un-formulaire-chaque-champ-a-son-etiquette).
4. **Vingt-sept, car $20 + 3 + 4 = 27$.** À revoir : [Règle 5](#regle-5-echapper-tout-texte-saisi-avant-de-l-ecrire-dans-la-page).
5. **La page aide, elle ne protège pas.** À revoir : [Règle 4](#regle-4-un-formulaire-chaque-champ-a-son-etiquette).
   - **Réponse a.** Oui, toujours.
   - **Réponse b.** On peut envoyer une requête sans passer par la page.

## L'essentiel

- Le HTML dit ce qu'est chaque morceau ; le CSS dit à quoi il ressemble.
- Une page valide déclare son type, sa langue, son encodage, sa largeur et son titre.
- Les régions `<header>`, `<nav>`, `<main>` et `<footer>` découpent la page.
- Un seul `<h1>`, puis on descend d'un niveau à la fois :
  - $\boldsymbol{n_{k+1} \leq n_k + 1}$
- Un tableau sert aux données, avec `<caption>` et `<th scope>`.
- Chaque champ a son `<label for>`.
- On échappe tout texte saisi, une seule fois, en écrivant la page :
  - $\boldsymbol{L' = L + 3c + 4e + 5g}$
- Image mentale : des cartons de déménagement. Une étiquette « Cuisine » aide tout le monde ; un beau carton sans étiquette n'aide personne.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil ou règle | Section |
|---|---|---|
| Choisir une balise | je fais : `<button>` ; je vais : `<a>` | Exercice 1 |
| Démarrer une page | `<!DOCTYPE html>`, `lang`, `charset`, `viewport`, `<title>` | Règle 1 |
| Vérifier la validité | validateur du W3C | Règle 1 |
| Écrire le plan | un `<h1>`, puis $n_{k+1} \leq n_k + 1$ | Règle 2, exercice 3 |
| Présenter des données | `<table>`, `<caption>`, `<th scope="col">` | Règle 3 |
| Recueillir une saisie | `<form>`, `<label for>`, `<input type="number">` | Règle 4 |
| Régler les valeurs permises | elles partent de `min`, de `step` en `step` | Exercice 5 |
| Bloquer un script saisi | `html.escape`, une seule fois | Règle 5, exercices 4 et 6 |
| Brancher la page sur le domaine | vue `WorkOrderView`, service `RecordIntervention` | Règle 6, exercice 7 |

# Ressources et liens

## Sources du cours

- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 178, principe de l'invariant ; p. 658, additionner des groupes séparés.
- [WHATWG, *HTML Living Standard* : titres et plan de la page](https://html.spec.whatwg.org/multipage/sections.html)
- [WHATWG, *HTML Living Standard* : les champs, `min`, `max` et `step`](https://html.spec.whatwg.org/multipage/input.html)
- [Open Worldwide Application Security Project (OWASP), *Cross Site Scripting Prevention Cheat Sheet*](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [Documentation Python : `html.escape`](https://docs.python.org/fr/3/library/html.html)
- [Documentation Python : `html.parser`](https://docs.python.org/fr/3/library/html.parser.html)
- [Alistair Cockburn, *Hexagonal Architecture*](https://alistair.cockburn.us/hexagonal-architecture/)

## Vidéos et liens

- [Vidéo — Compagnon de Code : les bases du HTML, la sémantique](https://youtu.be/u0ugE2ZcMCw)
- [Vidéo — Grafikart.fr : les failles XSS](https://youtu.be/fbw_nkSlNco)
- [W3C, service de validation du HTML](https://validator.w3.org/)
- [Mozilla Developer Network (MDN) : référence des éléments HTML, en français](https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements)
- [MDN : l'élément `label`](https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements/label)
- [Martin Fowler, *Presentation Domain Data Layering*](https://martinfowler.com/bliki/PresentationDomainDataLayering.html)
