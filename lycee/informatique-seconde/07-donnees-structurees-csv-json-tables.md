---
id: Timmy-INF-2DE-DSTR-001
titre: Données structurées — CSV, JSON et traitement de tables en Python
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, SNT, données structurées, CSV, JSON, table, csv, json, open data]
ordre: 7
resume: Un fichier CSV (séparateur ;, première ligne d'en-tête) et un fichier JSON (objets {"clé": valeur}) se lisent en Python (csv.reader, json.loads) et deviennent des listes de dictionnaires sur lesquelles on calcule moyenne, médiane, effectifs. Jeux de données réels : data.education.gouv.fr.
---

> **Fil rouge 5 (logique & algorithmique) et 4 (données & hasard)** · **Vient de** : [listes, dictionnaires, tuples](02-python-listes-dictionnaires-tuples.md) · [UTF-8 et tailles](03-binaire-hexadecimal-encodage-caracteres.md) · **Sert à** : [algorithmes de recherche et de tri sur les tables](08-algorithmes-recherche-tri-complexite.md) · [données personnelles des formulaires web](09-ihm-web-objets-connectes-donnees-personnelles.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · parties « Statistiques et probabilités » et « Algorithmique et programmation » : moyenne, médiane, proportion, listes en Python

> **Au-delà du programme** · ce cours suit surtout l'enseignement de sciences numériques et technologie (SNT) de seconde, thème « Les données structurées et leur traitement ». Son programme est au BO spécial n° 1 du 22 janvier 2019.

**À la fin de ce cours, vous saurez :**

- reconnaître l'en-tête et le séparateur d'un fichier CSV (exercice 1) ;
- calculer moyenne, effectif et médiane (exercices 2 et 3) ;
- lire un document JSON (exercice 4) ;
- filtrer et trier une table (exercice 5) ;
- traiter une série de mesures (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le CSV : une table en texte

Un fichier **CSV** (Comma-Separated Values ; en France le séparateur est souvent le **point-virgule** `;`) est une table en texte brut. La première ligne est l'**en-tête** (les noms de colonnes), chaque ligne suivante est un **enregistrement** :

```text
nom;note
Alice;14
Bruno;9
Chloé;16
```

Tout est du **texte** : il faut convertir (`int("14")`) avant de calculer.

::: facile
CSV (Comma-Separated Values) = un texte.
En-tête en première ligne, un enregistrement par ligne.
Séparateur usuel en France : `;`.
Tout est texte : convertir avec `int()` / `float()`.
:::

## Le JSON : des objets imbriqués

Le **JSON** (JavaScript Object Notation) décrit des objets avec des accolades et des paires `"clé": valeur`, et des tableaux avec des crochets : `{"classe": "2de", "eleves": [{"nom": "Alice", "note": 14}]}`. En Python, `json.loads` transforme ce texte en dictionnaires et listes.

::: facile
Le JSON (notation des objets de JavaScript) range des données dans un texte.
Les accolades entourent un objet.
Les crochets entourent une liste.
Chaque donnée a un nom et une valeur.
:::

## Traiter une table en Python

`csv.reader` lit le CSV ligne par ligne ; une **compréhension** en fait une liste de dictionnaires, prête pour les calculs (moyenne, médiane, filtrage, tri). Les vrais jeux de données (effectifs scolaires, résultats d'examens…) se téléchargent sur [data.education.gouv.fr](https://data.education.gouv.fr/).

![Un CSV lu avec csv.reader devient une liste de dictionnaires ; statistiques : moyenne 11,83, médiane 12,0, effectif >= 10 : 4, CSV de 61 o](img/07-csv-python.svg)

::: facile
On lit le fichier ligne par ligne.
On change le texte en nombres.
On peut alors trier, filtrer et calculer.
:::

# Les formules

| Grandeur | Formule | Exemple | Unité |
|---|---|---|---|
| Effectif | $N$, le nombre de lignes | 6 élèves | — |
| Moyenne | $\bar{x} = \dfrac{1}{N} \sum x_i$ | $71/6 \approx 11{,}83$ | unité de $x$ |
| Médiane | valeur centrale de la liste triée | $(11+13)/2 = 12{,}0$ | unité de $x$ |
| Fréquence | $f = \dfrac{effectif}{N}$ | $4/6 \approx 0{,}67$ | sans unité |
| Taille d'un fichier texte | $n_o = \sum n_o(c)$ (UTF-8) | le CSV exemple = 61 o | o |

## Le regard du Système international

- Un fichier texte a une **taille en octets** : encodé en UTF-8, `é` compte 2 o (chapitre 3) ; $1\,\text{ko} = 1\,000\,\text{o}$. Les débits de téléchargement se mesurent en **bit/s** ($1\,\text{Mbit/s} = 10^6\,\text{bit/s}$, préfixes SI).
- Les données peuvent porter des **unités physiques** : températures en °C (unité dérivée du SI), durées en s (unité de base), masses en kg (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $\bar{x} = \sum x_i / N$ | °C × 1 / 1 | °C ✓ |
| $n_o = \sum n_o(c)$ | o | o ✓ |
| $t = 8\,T/D$ (téléchargement) | (o × 8)/(bit/s) | s ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Python : listes, dicts (ch. 2)"] --> B["CSV, JSON, tables (ch. 7)"]
    C["UTF-8, tailles (ch. 3)"] --> B
    B --> D["Recherche, tris<br/>sur les tables (ch. 8)"]
    B --> E["Données personnelles (ch. 9)"]
```

Le chapitre 2 donnait les structures (liste de dictionnaires = une table) ; ce chapitre apprend à **remplir** ces structures depuis des fichiers (CSV, JSON) et à **calculer** dessus. Le chapitre 8 ajoutera la recherche et le tri efficaces dans ces tables.

# Exemple travaillé

**Analyser un CSV de notes.** Le fichier `notes.csv` contient `nom;note` puis 6 lignes (Alice 14, Bruno 9, Chloé 16, David 11, Emma 8, Farid 13). Lire le fichier, calculer la moyenne, la médiane, l'effectif des notes $\geq 10$, et la taille du fichier en octets (UTF-8).

**Étape 1, lire le CSV.** `csv.reader` avec `delimiter=";"` : l'en-tête est `['nom', 'note']`, puis 6 lignes de données.

**Étape 2, extraire les notes.** `[int(l[1]) for l in lignes[1:]]` → $[14, 9, 16, 11, 8, 13]$ (conversion texte → entier).

**Étape 3, les statistiques.** Somme $= 71$, effectif $N = 6$ :

$$\bar{x} = \frac{71}{6} = 11{,}8333\dots \approx 11{,}83 \qquad \text{médiane} = \frac{11 + 13}{2} = 12{,}0 \qquad \text{effectif} \geq 10 = 4$$

**Étape 4, la taille du fichier.** Le CSV fait 60 caractères mais **61 o** en UTF-8 (le `é` de Chloé compte 2 o). Vérification : `len(csv_text.encode("utf-8"))`.

```python run
import statistics
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
csv_text = "nom;note\nAlice;14\nBruno;9\nChloé;16\nDavid;11\nEmma;8\nFarid;13\n"
lignes = [l.split(";") for l in csv_text.strip().splitlines()]
print("en-tête :", lignes[0], ";", len(lignes) - 1, "lignes de données")
notes = [int(l[1]) for l in lignes[1:]]
print("notes =", notes)
print("moyenne =", fr(sum(notes) / len(notes), 2), "; médiane =",
      fr(statistics.median(notes), 1), "; effectif >= 10 :",
      sum(1 for n in notes if n >= 10))
print("taille du CSV en UTF-8 :", len(csv_text.encode("utf-8")), "o")
```

**Étape 5, interpréter.** Le graphe montre les notes triées en barres.

![Barres des notes du CSV (8, 9, 11, 13, 14, 16), seuil 10 et moyenne 11,83](img/07-barres-csv.svg)

**Sur le graphe.**

- **Barres.** Les 6 notes, de 8 à 16 ; la ligne rouge (seuil 10) en laisse 4 au-dessus.
- **Moyenne.** La ligne verte à $11{,}83$ coupe le paquet de notes (la médiane vaut $12{,}0$) : la répartition est légèrement étalée vers le bas.
- **Interprétation.** Lire un CSV, c'est transformer du texte en nombres, puis calculer : c'est toute la puissance des tables.

# Pièges classiques

> **Piège classique** : mauvais séparateur. Un CSV français utilise `;` ; lire avec `,` recolle toutes les colonnes en une. **Détection** : regarder la première ligne du fichier.

> **Piège n°2** : oublier l'en-tête. La première ligne n'est pas une donnée : `lignes[0]` est l'en-tête, les données commencent à `lignes[1]`. **Détection** : `lignes[1:]`.

> **Piège n°3** : calculer sur du texte. `"14" + "9"` = `"149"` (concaténation), pas 23 ! **Détection** : convertir avec `int()` / `float()` avant tout calcul.

> **Piège n°4** : JSON strict. Clés entre guillemets **doubles**, pas de virgule finale : `{"a": 1,}` est invalide. **Détection** : `json.loads` lève une erreur, la corriger.

> **Piège n°5** : encodage inconnu. Un CSV écrit en UTF-8 mais lu en Latin-1 affiche `Ã©` à la place de `é`. Dans l'autre sens, la lecture s'arrête souvent sur une erreur. **Détection** : préciser l'encodage à l'ouverture (`encoding="utf-8"`).

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Lire un CSV à la main

Dans le CSV de l'exemple : quel séparateur ? Quelle est l'en-tête ? Combien de lignes de données ? Quelle taille en octets (UTF-8) ?

**Solution.** Séparateur `;` ; en-tête `nom;note` ; 6 lignes de données ; 60 caractères mais **61 o** en UTF-8 (é = 2 o).

```python run
csv_text = "nom;note\nAlice;14\nBruno;9\nChloé;16\nDavid;11\nEmma;8\nFarid;13\n"
print("séparateur : ; ; lignes :", csv_text.count("\n"), "; taille UTF-8 :",
      len(csv_text.encode("utf-8")), "o (", len(csv_text), "caractères )")
```

::: demonstration
**Données.** Un fichier CSV de $n$ caractères.

**On cherche.** Sa taille en octets.

**Raisonnement.** Démonstration directe : en UTF-8, chaque caractère de code $< 128$ vaut 1 o, ceux de 128 à 2047 valent 2 o.

**Conclusion.** $n_o = \sum n_o(c)$ ; ici 61 o pour 60 caractères. Analyse d'unités : o ✓.
:::

## Exercice 2 (×2) — Moyenne et effectif

Calculer la somme, la moyenne et l'effectif des notes $\geq 10$.

**Solution.** Somme $= 71$ ; moyenne $= 71/6 \approx 11{,}83$ ; effectif $\geq 10$ = 4 (14, 16, 11, 13).

```python run
notes = [14, 9, 16, 11, 8, 13]
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("somme =", sum(notes), "; moyenne =", fr(sum(notes) / len(notes), 2),
      "; effectif >= 10 :", sum(1 for n in notes if n >= 10))
```

::: demonstration
**Données.** Une liste de $N$ notes $x_i$.

**On cherche.** $\bar{x}$ et l'effectif $e$.

**Raisonnement.** Démonstration directe : $\bar{x} = \dfrac{1}{N}\sum x_i$ ; $e = \text{card}\{i : x_i \geq 10\}$.

**Conclusion.** $\bar{x} \approx 11{,}83$ ; $e = 4$. Analyse d'unités : unité de $x$ ✓.
:::

## Exercice 3 (×2) — Médiane et tri

Trier les notes et donner la médiane.

**Solution.** Triées : $[8, 9, 11, 13, 14, 16]$ ; $N = 6$ pair, médiane = moyenne des 3ᵉ et 4ᵉ valeurs : $(11 + 13)/2 = 12{,}0$.

```python run
import statistics
notes = [14, 9, 16, 11, 8, 13]
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("triée =", sorted(notes), "; médiane =", fr(statistics.median(notes), 1))
```

::: demonstration
**Données.** Liste triée $x_{(1)} \leq \dots \leq x_{(N)}$.

**On cherche.** La médiane.

**Raisonnement.** Démonstration directe : si $N$ impair : $x_{((N+1)/2)}$ ; si $N$ pair : $\dfrac{x_{(N/2)} + x_{(N/2+1)}}{2}$.

**Conclusion.** Médiane $= 12{,}0$. Analyse d'unités : unité de $x$ ✓.
:::

## Exercice 4 (×3) — Lire du JSON

Depuis `{"classe": "2de", "eleves": [{"nom": "Alice", "note": 14}, {"nom": "Bruno", "note": 9}]}`, afficher la classe, le nombre d'élèves, le premier élève et la somme des notes.

**Solution.** `json.loads` → dictionnaire ; `doc["classe"]` = `"2de"` ; 2 élèves ; Alice 14 ; somme = $14 + 9 = 23$.

```python run
import json
text = '{"classe": "2de", "eleves": ['
text += '{"nom": "Alice", "note": 14}, '
text += '{"nom": "Bruno", "note": 9}]}'
doc = json.loads(text)
print("classe :", doc["classe"], ";", len(doc["eleves"]), "élèves ; premier :",
      doc["eleves"][0]["nom"], doc["eleves"][0]["note"])
print("somme des notes =", sum(e["note"] for e in doc["eleves"]))
```

::: demonstration
**Données.** Un document JSON : objets $\{k: v\}$, tableaux $[a, b]$.

**On cherche.** Accès aux valeurs.

**Raisonnement.** Démonstration directe : après `json.loads`, un objet JSON = dictionnaire Python ($d[k]$), un tableau = liste Python ($l[i]$).

**Conclusion.** Accès par clé et par index. Analyse d'unités : sans unité.
:::

## Exercice 5 (×3) — Filtrer et trier une table

Extraire les notes $\geq 10$, triées par ordre croissant, et leur effectif.

**Solution.** `sorted(n for n in notes if n >= 10)` = $[11, 13, 14, 16]$ ; effectif 4.

```python run
notes = [14, 9, 16, 11, 8, 13]
admis = sorted(n for n in notes if n >= 10)
print("notes >= 10, triées :", admis, "; effectif :", len(admis))
```

::: demonstration
**Données.** Liste $l$, prédicat $P$.

**On cherche.** Les éléments vérifiant $P$, triés.

**Raisonnement.** Démonstration directe : `sorted(x for x in l if P(x))` filtre puis trie par ordre croissant.

**Conclusion.** $[11, 13, 14, 16]$. Analyse d'unités : unité de $x$ ✓.
:::

## Exercice 6 (×4, pivot SI inter-matières : température) — Moyenne annuelle

 Relevés mensuels d'une station météo (en °C) : $[8, 10, 14, 18, 22, 26, 28, 27, 23, 18, 12, 9]$. Moyenne annuelle ? Médiane ?

**Solution.** Somme $= 215$ ; moyenne $= 215/12 \approx 17{,}92\,°C$ ; médiane $= 18{,}0\,°C$. (Le °C est l'unité usuelle de température ; le kelvin K est l'unité SI de base.)

```python run
import statistics
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T = [8, 10, 14, 18, 22, 26, 28, 27, 23, 18, 12, 9]
print("somme =", sum(T), "; moyenne annuelle =", fr(sum(T) / len(T), 2),
      "degC ; médiane =", fr(statistics.median(T), 1), "degC")
```

::: demonstration
**Données.** $N = 12$ températures mensuelles $T_i$ (en °C).

**On cherche.** La moyenne annuelle.

**Raisonnement.** Démonstration directe : $\bar{T} = \dfrac{1}{12}\sum T_i$ ; la médiane partage la série triée en deux.

**Conclusion.** $\bar{T} \approx 17{,}92\,°C$. Analyse d'unités : °C/1 = °C ✓.
:::

## Exercice 7 (×5, généralisation) — Formules des statistiques

Donner littéralement : la moyenne, la médiane, la fréquence d'un caractère, la taille en octets d'un texte UTF-8. Application : retrouver moyenne 11,83, médiane 12,0, fréquence 0,67. Ouvrir vers le chapitre 8 (tri rapide d'une grande table).

**Solution.** $\bar{x} = \frac{1}{N}\sum x_i$ ; médiane = valeur centrale ; $f = e/N$ ; $n_o = \sum n_o(c)$. Application : $11{,}83$ ; $12{,}0$ ; $4/6 \approx 0{,}67$.

```python run
def moyenne(liste):
    return sum(liste) / len(liste)
def mediane(liste):
    t = sorted(liste)
    n = len(t)
    return t[n // 2] if n % 2 else (t[n // 2 - 1] + t[n // 2]) / 2
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
notes = [14, 9, 16, 11, 8, 13]
print("moyenne =", fr(moyenne(notes), 2), "; médiane =", fr(mediane(notes), 1),
      "; fréquence >= 10 =",
      fr(sum(1 for n in notes if n >= 10) / len(notes), 2))
```

::: demonstration
**Données.** Liste de $N$ valeurs $x_i$, effectif $e$, texte de $n$ caractères.

**On cherche.** Les quatre formules.

**Raisonnement.** Démonstration directe : définitions : moyenne = somme/N ; médiane = rang central ; fréquence = e/N ; UTF-8 : 1 à 4 o par caractère.

**Conclusion.** Formules ci-dessus. Analyse d'unités : unité de $x$ ✓, sans unité, o ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que contient la première ligne d'un fichier CSV ?
2. Que donne `"5" + "3"` en Python ?
3. Quelle est la médiane de 4, 7, 9, 12 ?
4. Quels guillemets le JSON exige-t-il autour des clés ?
5. Que voit-on quand un fichier UTF-8 est lu en Latin-1 ?

**Solution**

1. L'en-tête, c'est-à-dire les noms des colonnes. À revoir : [Le CSV : une table en texte](#le-csv-une-table-en-texte).
2. `"53"` : ce sont des textes, ils se collent. À revoir : [Pièges classiques](#pieges-classiques).
3. $(7 + 9)/2 = 8$. À revoir : [Exercice 3 (×2) — Médiane et tri](#exercice-3-2-mediane-et-tri).
4. Les guillemets doubles. À revoir : [Pièges classiques](#pieges-classiques).
5. `Ã©` à la place de `é`. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- **CSV** : texte, en-tête en 1ʳᵉ ligne, séparateur `;` (France) ; lu avec `csv.reader` ; tout est texte → convertir.
- **JSON** : objets `{"clé": valeur}` et tableaux ; lu avec `json.loads` → dictionnaires/listes Python.
- Une table = une **liste de dictionnaires** : moyenne $\bar{x} = \sum x_i / N$, médiane, fréquence $f = e/N$, filtrage, tri.
- Taille d'un fichier texte = somme des octets UTF-8 (exemple : 60 caractères = 61 o).
- Jeux de données réels : [data.education.gouv.fr](https://data.education.gouv.fr/).

# Récapitulatif / antisèche

| Ce que je veux faire | Syntaxe / formule | Exemple |
|---|---|---|
| Lire un CSV | `csv.reader(f, delimiter=";")` | en-tête + 6 lignes |
| Lire du JSON | `json.loads(texte)` | `doc["eleves"][0]["nom"]` |
| Convertir | `int(l[1])` | `"14"` → 14 |
| Moyenne / médiane | `sum(l)/len(l)`, `statistics.median(l)` | 11,83 ; 12,0 |
| Filtrer / trier | `sorted(x for x in l if P(x))` | [11, 13, 14, 16] |
| Taille UTF-8 | `len(s.encode("utf-8"))` | 60 caractères = 61 o |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de sciences numériques et technologie de seconde*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/08/5/spe641_annexe_1063085.pdf) : données structurées, formats CSV et JSON.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 4180, *le format CSV*, en anglais](https://www.rfc-editor.org/rfc/rfc4180) : règles du format CSV.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 8259, *le format JSON*, en anglais](https://www.rfc-editor.org/rfc/rfc8259) : règles du format JSON.
- [Fondation Python, module *csv*, en français](https://docs.python.org/fr/3/library/csv.html) : lecture d'un fichier CSV en Python.
- [Patrick Fuchs et Pierre Poulain, *Cours de Python*, « Listes », université Paris Cité](https://python.sdv.u-paris.fr/04_listes/) : listes et calculs.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens
