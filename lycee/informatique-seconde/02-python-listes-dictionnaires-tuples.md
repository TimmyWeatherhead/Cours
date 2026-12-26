---
id: Timmy-INF-2DE-PLIS-001
titre: Programmation Python (2) — listes, dictionnaires, tuples
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, SNT, python, liste, dictionnaire, tuple, structures de données]
ordre: 2
resume: Pour traiter des données, Python propose trois structures : la liste [14, 9, 16] (ordonnée, indexée), le dictionnaire {"nom": "Alice"} (clé → valeur) et le tuple (3, 5) (ordre fixe, non modifiable). On parcourt, on filtre, on trie.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [Python (1) : types, conditions, boucles, fonctions](01-python-bases-types-conditions-boucles-fonctions.md) · [programmation et robotique en 3e](../../college/technologie-3eme/09-programmation-robotique.md) · **Sert à** : [données structurées CSV/JSON](07-donnees-structurees-csv-json-tables.md) (un CSV devient une liste de dictionnaires) · [algorithmes de recherche et de tri](08-algorithmes-recherche-tri-complexite.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · partie « Algorithmique et programmation » : les listes en Python, les parcourir et les construire

> **Au-delà du programme** · les dictionnaires et les tuples appartiennent au programme de numérique et sciences informatiques (NSI) de première. Ils servent ici à ranger une petite table de données.

**À la fin de ce cours, vous saurez :**

- créer une liste, la lire et l'allonger (exercice 1) ;
- lire et modifier un dictionnaire (exercice 2) ;
- reconnaître un tuple et le déballer (exercice 3) ;
- calculer une moyenne et trier une liste (exercices 4 et 6) ;
- filtrer une table et parcourir une liste de listes (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La liste : une suite ordonnée et modifiable

Une **liste** se note avec des crochets : `notes = [14, 9, 16]`. Le premier élément a l'**index 0** : `notes[0]` vaut 14. On lit `notes[2]` = 16, on ajoute avec `notes.append(11)`, la longueur se lit avec `len(notes)`.

::: facile
Une **liste** est ordonnée : chaque élément a un index, le premier vaut 0.
`[14, 9, 16]` : index 0 → 14, 1 → 9, 2 → 16.
`append` ajoute à la fin ; `len` donne la longueur.
:::

## Le dictionnaire : des clés et des valeurs

Un **dictionnaire** associe à chaque **clé** une **valeur** : `eleve = {"nom": "Alice", "note": 14}`. On lit une valeur par sa clé : `eleve["note"]` vaut 14. On ajoute ou on modifie en affectant : `eleve["age"] = 15`. `list(eleve.keys())` donne les clés.

::: facile
Un dictionnaire range des valeurs sous des noms.
Le nom s'appelle la clé.
On lit une valeur avec sa clé.
`eleve["note"]` donne la note de l'élève.
:::

## Le tuple : un groupe ordonné et figé

Un **tuple** se note avec des parenthèses : `point = (3, 5)`. Comme une liste, il est ordonné (`point[0]` = 3), mais **non modifiable** : `point[0] = 9` provoque une erreur. On peut « déballer » : `x, y = point` donne `x = 3` et `y = 5`.

![Trois structures de données : liste 14, 9, 16 indexée, dictionnaire nom-note, tuple (3, 5) figé](img/02-structures.svg)

::: facile
`[ ]` liste modifiable · `{ }` dictionnaire clé → valeur · `( )` tuple figé.
Liste et tuple : on indexe avec des crochets.
Dictionnaire : on indexe avec une clé.
:::

# Les formules

| Structure | Création | Accès | Modification | Longueur |
|---|---|---|---|---|
| Liste | `[14, 9, 16]` | `l[i]` (index à partir de 0) | `l.append(x)`, `l[i] = x` | `len(l)` |
| Dictionnaire | `{"nom": "Alice"}` | `d["nom"]` ou `d.get("nom")` | `d["cle"] = valeur` | `len(d)` = nb de clés |
| Tuple | `(3, 5)` | `t[0]`, `t[1]` | interdit | `len(t)` |

**Parcours.** `for e in eleves:` parcourt les éléments ; `for i in range(len(l)):` parcourt les index. **Filtrage en compréhension** : `[e["note"] for e in eleves if e["note"] >= 10]`.

## Le regard du Système international

- Une liste de $n$ éléments réserve environ $8n$ octets pour ses références (1 référence = 8 o = 64 bits), auxquels s'ajoutent les objets pointés. La **taille en mémoire** se compte en octets ($1\,\text{ko} = 1\,000\,\text{o}$). Le **débit** se mesure en bit/s, $1\,\text{kbit/s} = 1000\,\text{bit/s}$ (préfixes SI, puissances de 10 ; BIPM : https://www.bipm.org/fr/measurement-units/si-base-units, la seconde s est l'unité de base).
- Un traitement prend du **temps** : durée en secondes (s). Convertir avant : $1\,\text{min} = 60\,\text{s}$.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| taille liste $\approx 8n$ | 8 o × 1 | o ✓ |
| moyenne $= \sum x_i / n$ | 1 × note / 1 | note ✓ |
| durée en min $= t_s / 60$ | s / (s/min) | min ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Python (1) :<br/>variables, boucles (ch. 1)"] --> B["Listes, dictionnaires,<br/>tuples (ch. 2)"]
    B --> C["CSV / JSON :<br/>liste de dictionnaires (ch. 7)"]
    B --> D["Recherche et tris<br/>sur les listes (ch. 8)"]
```

Le chapitre 1 donnait les briques (variables, boucles, fonctions). Ce chapitre donne les **conteneurs** : une liste de dictionnaires représente une table entière, prête à être remplie depuis un fichier CSV (chapitre 7) ou triée par un algorithme (chapitre 8).

# Exemple travaillé

**Moyenne, meilleure note et effectif admis.** On dispose de la liste de dictionnaires `eleves` (6 élèves : Alice 14, Bruno 9, Chloé 16, David 11, Emma 8, Farid 13). Calculer la moyenne des notes, la note maximale et l'effectif des notes $\geq 10$.

**Étape 1, extraire les notes.** `notes = [e["note"] for e in eleves]` donne $[14, 9, 16, 11, 8, 13]$.

**Étape 2, la moyenne.** Somme $= 14 + 9 + 16 + 11 + 8 + 13 = 71$ ; effectif $= 6$ ;

$$\text{moyenne} = \frac{71}{6} = 11{,}8333\dots \approx 11{,}83$$

**Étape 3, le max et le tri.** `max(notes)` = $16$ (Chloé) ; `min(notes)` = $8$ (Emma) ; `sorted(notes)` = $[8, 9, 11, 13, 14, 16]$.

**Étape 4, l'effectif des admis.** On compte : `sum(1 for n in notes if n >= 10)` = $4$ (Alice, Chloé, David, Farid).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
eleves = [{"nom": "Alice", "note": 14}, {"nom": "Bruno", "note": 9},
          {"nom": "Chloé", "note": 16}, {"nom": "David", "note": 11},
          {"nom": "Emma", "note": 8}, {"nom": "Farid", "note": 13}]
notes = [e["note"] for e in eleves]
print("notes =", notes)
print("somme =", sum(notes), "; effectif =", len(notes), "; moyenne =",
      fr(sum(notes) / len(notes), 2))
print("max =", max(notes), "; min =", min(notes), "; triee =", sorted(notes))
print("effectif >= 10 :", sum(1 for n in notes if n >= 10))
```

![Barres des notes des 6 élèves (8, 9, 11, 13, 14, 16), avec le seuil 10 et la moyenne 11,83](img/02-barres-notes.svg)

**Sur le graphe.**

- **Barres.** Chaque barre a pour hauteur la note de l'élève ; on lit 8, 9, 11, 13, 14, 16.
- **Seuil.** La ligne rouge à 10 sépare les 4 admis (au-dessus) des 2 non admis.
- **Moyenne.** La ligne verte à $11{,}83$ partage le groupe : 3 notes au-dessus (13, 14, 16) et 3 en dessous (8, 9, 11).

**Étape 5, interpréter.** Une liste de dictionnaires se traite comme une table : on extrait une colonne (les notes), on calcule, on filtre. C'est exactement ce que fera le chapitre 7 avec un vrai fichier CSV.

# Pièges classiques

> **Piège classique** : index hors plage. Sur une liste de 6 éléments, les index vont de 0 à 5 : `notes[6]` lève `IndexError`. Le dernier élément est `notes[len(notes) - 1]`. **Détection** : vérifier `len` avant d'indexer.

> **Piège n°2** : clé inexistante. `eleve["age"]` sur un dictionnaire sans la clé `age` lève `KeyError`. Utiliser `eleve.get("age", 0)` pour une valeur par défaut. **Détection** : toujours `.get` quand la clé peut manquer.

> **Piège n°3** : confondre liste et dictionnaire. `notes["nom"]` sur une liste lève `TypeError` : les crochets servent à l'index (liste, tuple) ou à la clé (dictionnaire). **Détection** : quel est le type de la variable ?

> **Piège n°4** : modifier un tuple. `point[0] = 9` lève `TypeError` : un tuple est figé. Pour changer, on recrée un tuple. **Détection** : `( )` = immuable, `[ ]` = modifiable.

> **Piège n°5** : effet de bord. Passer une liste à une fonction qui la modifie (`append` sans `return`) change la liste **hors** de la fonction. **Détection** : une fonction qui transforme une liste renvoie une **nouvelle** liste (`return sorted(l)` plutôt que `l.sort()` interne).

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Première liste

Créer `notes = [14, 9, 16]`. Afficher `notes[0]`, `len(notes)`, puis ajouter 11 avec `append` et réafficher.

**Solution.** `notes[0]` = $14$ (index 0) ; `len(notes)` = $3$ ; après `append(11)` : longueur $4$, liste $[14, 9, 16, 11]$.

```python run
notes = [14, 9, 16]
print("notes[0] =", notes[0], "; len =", len(notes))
notes.append(11)
print("après append(11) : len =", len(notes), "; notes =", notes)
```

::: demonstration
**Données.** Une liste $l$ de $n$ éléments $l_0, \dots, l_{n-1}$.

**On cherche.** L'accès par index et l'ajout.

**Raisonnement.** Démonstration directe : les index vont de $0$ à $n-1$ ; `append(x)` insère $x$ à la fin, la longueur passe de $n$ à $n+1$.

**Conclusion.** $l[i] = l_i$ pour $0 \leq i < n$ ; après `append(x)`, $l_n = x$. Analyse d'unités : sans unité.
:::

## Exercice 2 (×2) — Premier dictionnaire

Créer `eleve = {"nom": "Alice", "note": 14}`. Lire `eleve["note"]`, lister les clés, puis ajouter `"age": 15`.

**Solution.** `eleve["note"]` = $14$ ; clés = `['nom', 'note']` ; après `eleve["age"] = 15`, le dictionnaire vaut `{'nom': 'Alice', 'note': 14, 'age': 15}`.

```python run
eleve = {"nom": "Alice", "note": 14}
print("eleve['note'] =", eleve["note"], "; cles =", list(eleve.keys()))
eleve["age"] = 15
print("après ajout de la clé age :", eleve)
```

::: demonstration
**Données.** Un dictionnaire $d$ (ensemble de couples clé-valeur).

**On cherche.** L'accès par clé et l'ajout.

**Raisonnement.** Démonstration directe : $d[c]$ renvoie la valeur associée à la clé $c$ ; $d[c] = v$ crée ou remplace le couple $(c, v)$.

**Conclusion.** Les clés sont uniques ; `len(d)` compte les couples. Analyse d'unités : sans unité.
:::

## Exercice 3 (×2) — Premier tuple

Créer `point = (3, 5)`, déballer avec `x, y = point`, afficher `x`, `y` et `len(point)`.

**Solution.** `x = 3`, `y = 5`, `len(point)` = $2$. Le tuple `(3, 5)` est figé : `point[0] = 9` est interdit.

```python run
point = (3, 5)
x, y = point
print("x =", x, "; y =", y, "; len(tuple) =", len(point))
```

::: demonstration
**Données.** Un tuple $t = (t_0, t_1, \dots, t_{n-1})$.

**On cherche.** L'accès et le déballage.

**Raisonnement.** Démonstration directe : comme une liste, $t[i] = t_i$ ; le déballage `a, b = (t_0, t_1)` affecte $a = t_0$, $b = t_1$ (il faut autant de variables que d'éléments).

**Conclusion.** $len(t) = n$ ; aucune modification possible. Analyse d'unités : sans unité.
:::

## Exercice 4 (×3) — Moyenne, max, min, tri

Avec `notes = [14, 9, 16, 11, 8, 13]`, calculer la moyenne, le max, le min et la liste triée.

**Solution.** Moyenne $= 71/6 \approx 11{,}83$ ; max $= 16$ ; min $= 8$ ; triée $= [8, 9, 11, 13, 14, 16]$. `sorted(notes)` renvoie une **nouvelle** liste triée, sans modifier `notes`.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
notes = [14, 9, 16, 11, 8, 13]
print("moyenne =", fr(sum(notes) / len(notes), 2), "; max =", max(notes),
      "; min =", min(notes))
print("triee =", sorted(notes))
```

::: demonstration
**Données.** Une liste $l$ de $n$ nombres.

**On cherche.** $\bar{x}$, $\max$, $\min$ et le tri.

**Raisonnement.** Démonstration directe : $\bar{x} = \dfrac{1}{n}\sum x_i$ ; le max est l'élément $m$ tel que $\forall i, x_i \leq m$ ; `sorted` réordonne par ordre croissant.

**Conclusion.** $\bar{x} \in [\min, \max]$. Analyse d'unités : même unité que les $x_i$.
:::

## Exercice 5 (×3) — Filtrer une liste de dictionnaires

Depuis la liste `eleves` de l'exemple, extraire les noms des élèves ayant au moins 10.

**Solution.** Compréhension `[e["nom"] for e in eleves if e["note"] >= 10]` : effectif $4$ → Alice, Chloé, David, Farid.

```python run
eleves = [{"nom": "Alice", "note": 14}, {"nom": "Bruno", "note": 9},
          {"nom": "Chloé", "note": 16}, {"nom": "David", "note": 11},
          {"nom": "Emma", "note": 8}, {"nom": "Farid", "note": 13}]
admis = [e["nom"] for e in eleves if e["note"] >= 10]
print("effectif >= 10 :", len(admis), "->", admis)
```

::: demonstration
**Données.** Une liste de dictionnaires, un prédicat $P$ (vrai/faux).

**On cherche.** Les éléments qui satisfont $P$.

**Raisonnement.** Démonstration directe : la compréhension $[f(e) \,for e in l \,if P(e)]$ parcourt $l$, teste $P(e)$, garde $f(e)$ quand $P(e)$ est vrai.

**Conclusion.** Liste filtrée de longueur $\leq n$. Analyse d'unités : sans unité.
:::

## Exercice 6 (×4, pivot SI inter-matières : durée) — Des secondes aux minutes

Une liste de durées en secondes : `[12, 45, 30, 60]`. Convertir chaque durée en minutes, puis donner le total en s et en min. ($1\,\text{min} = 60\,\text{s}$, unité SI : la seconde.)

**Solution.** $12/60 = 0{,}2\,\text{min}$ ; $45/60 = 0{,}75\,\text{min}$ ; $30/60 = 0{,}5\,\text{min}$ ; $60/60 = 1{,}0\,\text{min}$. Total : $12 + 45 + 30 + 60 = 147\,\text{s} = 2{,}45\,\text{min}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
durees_s = [12, 45, 30, 60]
durees_min = [d / 60 for d in durees_s]
print("en s :", durees_s, "; en min :", [fr(d, 2) for d in durees_min])
print("total =", sum(durees_s), "s =", fr(sum(durees_s) / 60, 2), "min")
```

::: demonstration
**Données.** Des durées $t_i$ en secondes.

**On cherche.** Les durées en minutes et le total.

**Raisonnement.** Démonstration directe : $1\,\text{min} = 60\,\text{s}$ donc $t_{min} = t_s / 60$ ; la somme se convertit pareil : $\sum t_{min} = (\sum t_s)/60$.

**Conclusion.** $147\,\text{s} = 2{,}45\,\text{min}$. Analyse d'unités : s ÷ (s/min) = min ✓.
:::

## Exercice 7 (×5, généralisation) — Listes de listes et fonction réutilisable

Définir `moyenne(liste)`, l'appliquer à chaque ligne de la matrice `[[12, 15, 9], [8, 11, 16]]`, puis à la classe entière. Ouvrir vers le chapitre 8 : trier et chercher dans une liste.

**Solution.** `moyenne([12, 15, 9])` = $36/3 = 12{,}0$ ; `moyenne([8, 11, 16])` = $35/3 \approx 11{,}67$ ; classe entière : $71/6 \approx 11{,}83$. Une liste de listes se parcourt par deux `for` imbriqués ; on cherchera/ triera ces listes au chapitre 8.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def moyenne(liste):
    return sum(liste) / len(liste)
mat = [[12, 15, 9], [8, 11, 16]]
print("moyennes par ligne :", [fr(moyenne(l), 2) for l in mat])
print("moyenne de la classe :",
      fr(moyenne([n for ligne in mat for n in ligne]), 2))
```

::: demonstration
**Données.** Une matrice $M$ de $p$ lignes et $q$ colonnes.

**On cherche.** La moyenne par ligne et la moyenne totale.

**Raisonnement.** Démonstration directe : moyenne de la ligne $i$ : $\bar{x}_i = \dfrac{1}{q}\sum_j M_{ij}$ ; moyenne totale : $\dfrac{1}{pq}\sum_{i,j} M_{ij} = \dfrac{1}{p}\sum_i \bar{x}_i$ si toutes les lignes ont $q$ éléments.

**Conclusion.** La moyenne se calcule « en compréhension » sur deux niveaux. Analyse d'unités : même unité que les $M_{ij}$.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quel est l'index du premier élément d'une liste ?
2. Quelle structure choisir pour associer un nom à une note ?
3. Peut-on modifier un tuple ?
4. Que fait `eleve.get("age", 0)` si la clé `age` manque ?
5. Comment extraire toutes les notes supérieures ou égales à 10 ?

**Solution**

1. 0. Le dernier est à l'index `len(liste) - 1`. À revoir : [La liste : une suite ordonnée et modifiable](#la-liste-une-suite-ordonnee-et-modifiable).
2. Un dictionnaire : le nom est la clé, la note est la valeur. À revoir : [Le dictionnaire : des clés et des valeurs](#le-dictionnaire-des-cles-et-des-valeurs).
3. Non, il est figé. On en crée un autre. À revoir : [Le tuple : un groupe ordonné et figé](#le-tuple-un-groupe-ordonne-et-fige).
4. Il renvoie 0, sans erreur. À revoir : [Pièges classiques](#pieges-classiques).
5. `[n for n in notes if n >= 10]`. À revoir : [Exercice 5 (×3) — Filtrer une liste de dictionnaires](#exercice-5-3-filtrer-une-liste-de-dictionnaires).

## L'essentiel

- **Liste** `[14, 9, 16]` : ordonnée, modifiable, indexée à partir de 0 (`append`, `len`).
- **Dictionnaire** `{"nom": "Alice"}` : clé → valeur, modifiable (`d["cle"]`, `d.get`).
- **Tuple** `(3, 5)` : ordonné mais **figé** ; on le déballe (`x, y = point`).
- Compréhension : `[f(e) for e in l if P(e)]` filtre et transforme en une ligne.
- Une liste de dictionnaires = une **table** ; c'est le pont vers les fichiers CSV/JSON (chapitre 7).

# Récapitulatif / antisèche

| Ce que je veux faire | Syntaxe | Exemple |
|---|---|---|
| Créer / lire une liste | `[14, 9, 16]`, `l[i]` | `notes[0] = 14` |
| Ajouter / longueur | `l.append(x)`, `len(l)` | `len = 3` puis 4 |
| Lire / écrire un dictionnaire | `d["cle"]`, `d["cle"] = v` | `eleve["note"] = 14` |
| Tuple | `(3, 5)`, `x, y = t` | `len = 2`, figé |
| Trier | `sorted(l)` | `[8, 9, 11, 13, 14, 16]` |
| Filtrer | `[e for e in l if P(e)]` | notes ≥ 10 → 4 élèves |
| Moyenne | `sum(l) / len(l)` | `71/6 ≈ 11,83` |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de mathématiques de seconde générale et technologique*, BO n° 14 du 2 avril 2026](https://www.education.gouv.fr/bo/2026/Hebdo14/MENE2602914A) : listes en Python.
- [Patrick Fuchs et Pierre Poulain, *Cours de Python*, « Listes », université Paris Cité](https://python.sdv.u-paris.fr/04_listes/) : création, index et parcours des listes.
- [Patrick Fuchs et Pierre Poulain, *Cours de Python*, « Dictionnaires et tuples », université Paris Cité](https://python.sdv.u-paris.fr/08_dictionnaires_tuples/) : dictionnaires et tuples.
- [Fondation Python, *Le tutoriel Python*, « Structures de données », en français](https://docs.python.org/fr/3/tutorial/datastructures.html) : documentation officielle de Python.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens
