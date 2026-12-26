---
id: Timmy-INF-1RE-SAGR-001
titre: SQL : agrégats, GROUP BY, HAVING et requêtes imbriquées
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, nsi, SQL, agrégats, GROUP BY, HAVING, requêtes imbriquées, COUNT, SUM, AVG]
ordre: 3
resume: Les fonctions d'agrégation (COUNT, SUM, AVG, MIN, MAX) résument une table en un nombre ; GROUP BY découpe la table en groupes et HAVING filtre les groupes ; les requêtes imbriquées (IN, EXISTS, ANY) posent une question dans une question. De quoi dresser le rapport de production de la cellule de palettisation.
---

> **Fil rouge 5 (logique & algorithmique) et 4 (données & hasard)** · **Vient de** : [SQL : sélection, filtres, jointures](02-sql-selection-jointures.md) · [modèle relationnel et algèbre relationnelle](01-modele-relationnel-algebre.md) · **Sert à** : [piles, files, arbres et parcours](04-structures-donnees-piles-files-arbres.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · parties « Vocabulaire ensembliste et logique » et « Algorithmique et programmation » : quantificateurs, listes en Python

> **Au-delà du programme** · le langage SQL est au programme de numérique et sciences informatiques (NSI) de terminale. Ce cours le prépare dès la première avec un exemple d'atelier. Les regroupements `GROUP BY` et `HAVING` vont plus loin que ce programme.

**À la fin de ce cours, vous saurez :**

- compter des lignes et des valeurs (exercice 1) ;
- calculer une somme, une moyenne et des extrêmes (exercice 2) ;
- regrouper des lignes (exercice 3) ;
- filtrer des lignes puis des groupes (exercice 4) ;
- placer une requête dans une autre (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Résumer une table en un seul nombre : les agrégats

Jusqu'ici, une requête renvoyait des **lignes**. Souvent, on veut un **résumé** : « combien de colis ont été produits ? », « quelle est la masse moyenne d'un colis ? ». Les **fonctions d'agrégation** calculent une valeur à partir de toutes les lignes d'un groupe :

```sql
SELECT COUNT(*) AS nb_colis, SUM(masse_kg) AS masse_totale,
       AVG(masse_kg) AS masse_moyenne, MIN(masse_kg) AS masse_min,
       MAX(masse_kg) AS masse_max
FROM COLIS;
```

- `COUNT(*)` compte les lignes ; `COUNT(col)` compte les valeurs non nulles de `col` ;
- `SUM(col)`, `AVG(col)`, `MIN(col)`, `MAX(col)` sur une colonne numérique.

Sur les 5 colis de l'exemple (18, 22, 19, 24, 18 kg) : `COUNT(*)` = 5, `SUM` = 101 kg, `AVG` = 20,2 kg, `MIN` = 18 kg, `MAX` = 24 kg.

::: facile
Un agrégat résume un tableau en un nombre.

count compte les lignes.

sum additionne. avg fait la moyenne.

min et max donnent le plus petit et le plus grand.
:::

## Découper en groupes : GROUP BY et HAVING

`GROUP BY` découpe la table en **groupes** selon une colonne (ici la palette), et on agrège **dans chaque groupe** :

```sql
SELECT id_palette, COUNT(*) AS nb_colis, SUM(masse_kg) AS masse_totale
FROM COLIS
GROUP BY id_palette;
```

`HAVING` filtre les **groupes** (après agrégation), tandis que `WHERE` filtre les **lignes** (avant) :

```sql
SELECT id_palette, COUNT(*) AS nb_colis
FROM COLIS
WHERE masse_kg > 18          -- filtre les lignes d'abord
GROUP BY id_palette
HAVING COUNT(*) >= 2;        -- puis ne garde que les groupes de 2 colis ou plus
```

![Les cinq agrégats sur les masses 18, 22, 19, 24, 18 kg : COUNT = 5, SUM = 101 kg, AVG = 20,2 kg, MIN = 18 kg, MAX = 24 kg](img/03-agregats.svg)

::: facile
`GROUP BY` fait des paquets de lignes.
On calcule un nombre pour chaque paquet.
`WHERE` trie les lignes avant.
`HAVING` trie les paquets après.
:::

## Poser une question dans une question : les requêtes imbriquées

Une **requête imbriquée** (sous-requête) place une requête `SELECT` entre parenthèses à l'intérieur d'une autre. Trois usages principaux :

```sql
-- palettes qui ont au moins un défaut de gravité >= 3 (IN)
SELECT id_palette FROM PALETTE
WHERE id_palette IN (SELECT C.id_palette FROM COLIS C JOIN DEFAUT D
                     ON D.id_colis = C.id_colis WHERE D.gravite >= 3);

-- colis qui n'ont aucun défaut (NOT EXISTS)
SELECT id_colis FROM COLIS C
WHERE NOT EXISTS (SELECT * FROM DEFAUT D WHERE D.id_colis = C.id_colis);

-- colis plus lourds que tous les colis de la palette 1 ( > ALL )
SELECT id_colis FROM COLIS
WHERE masse_kg > ALL (SELECT masse_kg FROM COLIS WHERE id_palette = 1);
```

::: facile
Une requête peut contenir une autre requête.
La petite requête répond d'abord.
La grande requête utilise sa réponse.
`IN` veut dire : est dans la liste.
:::

> **À retenir** : `WHERE` filtre des lignes, `HAVING` filtre des groupes ; une sous-requête entre parenthèses répond d'abord à une question, et la requête extérieure s'en sert pour répondre à la question posée.

# Les formules

## Les fonctions d'agrégation

Pour un groupe de $n$ valeurs $x_1, \dots, x_n$ d'une colonne :

$$\texttt{COUNT}(*) = n \qquad \texttt{SUM}(x) = \sum_{i=1}^{n} x_i \qquad \texttt{AVG}(x) = \frac{1}{n}\sum_{i=1}^{n} x_i$$

$$\texttt{MIN}(x) = \min_i x_i \qquad \texttt{MAX}(x) = \max_i x_i$$

**Ce que cela représente.**

- **Données.** Les masses des 5 colis : $18\,\text{ kg}$, $22\,\text{ kg}$, $19\,\text{ kg}$, $24\,\text{ kg}$, $18\,\text{ kg}$.
- **Méthode.** `COUNT(*)` compte ; `SUM` additionne ; `AVG` divise la somme par l'effectif.
- **Résultat.** $n = 5$ ; $\sum x_i = 101\,\text{ kg}$ ; moyenne $= 101/5 = 20{,}2\,\text{ kg}$ ; min $= 18\,\text{ kg}$ ; max $= 24\,\text{ kg}$.
- **Interprétation.** La moyenne $20{,}2\,\text{ kg}$ est la masse « typique » d'un colis ; l'écart entre min et max (6 kg) dit que les colis sont assez homogènes.

::: demonstration Somme et moyenne
**Données.** $n$ valeurs $x_1, \dots, x_n$ (en unité $U$).

**On cherche.** $\texttt{SUM}(x)$ et $\texttt{AVG}(x)$.

**Raisonnement.** Démonstration directe.
**Étape 1, somme.** $\texttt{SUM}(x) = x_1 + x_2 + \dots + x_n$, commutative : l'ordre des lignes ne change pas le résultat.
**Étape 2, moyenne.** $\texttt{AVG}(x) = \frac{\texttt{SUM}(x)}{n}$.

**Conclusion.** $\texttt{AVG}(x) = \frac{1}{n}\sum x_i$. Analyse d'unités : somme et moyenne en $U$ (ici kg) ✓.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## GROUP BY : découper en groupes

`GROUP BY g` partitionne la relation en groupes de même valeur de $g$, puis agrège dans chaque groupe :

$$\texttt{SELECT } g, f(x) \texttt{ FROM } R \texttt{ GROUP BY } g \ \text{ équivaut à }\  \big\{ (g, f(x|_{R_g})) : R_g = \sigma_{g = c}(R) \big\}$$

**Ce que cela représente.**

- **Données.** COLIS avec id_palette valant 1, 1, 2, 2, 3.
- **Méthode.** `GROUP BY id_palette` forme 3 groupes : palette 1 (2 colis), palette 2 (2 colis), palette 3 (1 colis).
- **Résultat.** `COUNT(*)` par groupe : 2, 2, 1. La somme des effectifs redonne $|\text{COLIS}| = 5$ ✓.
- **Interprétation.** Un groupe = toutes les lignes qui partagent la valeur de regroupement ; l'agrégat se calcule **dans** chaque groupe, pas sur toute la table.

![GROUP BY id_palette découpe COLIS en 3 groupes (palette 1 : colis 101, 102 ; palette 2 : 103, 104 ; palette 3 : 105) et agrège dans chaque groupe : COUNT = 2, 2, 1 ; SUM des masses = 40, 43, 18 kg](img/03-groupby.svg)

::: demonstration Partition d'une relation
**Données.** Une relation $R$ et un attribut $g$.

**On cherche.** Montrer que les groupes de `GROUP BY g` forment une partition de $R$.

**Raisonnement.** Démonstration directe.
**Étape 1, définition.** Le groupe de la valeur $c$ est $R_c = \{t \in R : t.g = c\}$.
**Étape 2, partition.** Deux groupes distincts $R_c$ et $R_{c'}$ ($c \neq c'$) sont disjoints (un tuple a une seule valeur de $g$) ; leur réunion est $R$ tout entier.

**Conclusion.** Les groupes forment une partition de $R$ : $\bigsqcup_c R_c = R$, donc $\sum_c |R_c| = |R|$. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## HAVING contre WHERE, et les sous-requêtes

| Clause | Filtre quoi ? | Quand ? | Exemple |
|---|---|---|---|
| `WHERE` | des **lignes** | avant agrégation | `WHERE masse_kg > 18` |
| `HAVING` | des **groupes** | après agrégation | `HAVING COUNT(*) >= 2` |

Une sous-requête `IN` compare une valeur à un **ensemble** ; `EXISTS` teste si un ensemble est **non vide** ; `> ALL` compare à **toutes** les valeurs :

$$x \texttt{ IN } (S) \ \text{ équivaut à }\  x \in S \qquad \texttt{EXISTS } (S) \ \text{ équivaut à }\  S \neq \varnothing \qquad x > \texttt{ALL } (S) \ \text{ équivaut à }\  \forall s \in S,\ x > s$$

![Trois sous-requêtes : IN teste l'appartenance à un ensemble (palettes avec défaut grave) ; NOT EXISTS détecte le vide (colis sans défaut) ; &gt; ALL exige d'être au-dessus de toutes les masses de la palette 1 (max 22 kg, donc masse &gt; 22)](img/03-imbrquee.svg)

| Symbole | Signification | Exemple atelier |
|---|---|---|
| `COUNT(*)`, `COUNT(c)` | nombre de lignes / de valeurs non nulles | 5 colis |
| `SUM(x)`, `AVG(x)` | somme, moyenne | 101 kg, 20,2 kg |
| `MIN(x)`, `MAX(x)` | extrêmes | 18 kg, 24 kg |
| `GROUP BY g` | partition selon $g$ | par palette |
| `HAVING f(...) op n` | filtre de groupes | `COUNT(*) >= 2` |
| `IN (sous-requête)`, `EXISTS`, `> ALL` | appartenance, non-vacuité, domination | défauts graves, colis sans défaut |

## Le regard du Système international

Les grandeurs de ce chapitre se lisent en unités du SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : 7 unités de base. Le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol), la candela (cd).

Ici, les agrégats conservent l'unité de la colonne : `SUM(masse_kg)` et `AVG(masse_kg)` rendent des $\text{kg}$, tandis que `COUNT` reste sans unité.

**Un rapport qualité édité en grammes.** Les 5 masses de l'exemple (18, 22, 19, 24, 18) donnent `SUM` $= 101\,\text{kg}$. Le tableur de l'atelier affiche le total en grammes : $101\,000\,\text{g}$. On convertit **avant** de comparer à la limite d'une palette (par exemple 110 kg) :

$$101\,000\,\text{g} = 101\,000 \times 10^{-3}\,\text{kg} = 101\,\text{kg} < 110\,\text{kg} \;✓$$

et la moyenne : $\texttt{AVG} = \frac{101\,\text{kg}}{5} = 20{,}2\,\text{kg} = 20\,200\,\text{g}$. Vérification : $20{,}2\,\text{kg} \times 1000 = 20\,200\,\text{g}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| `COUNT(*)` $= n$ | sans unité | décompte de lignes = nombre entier ✓ |
| `SUM(x)` $= \sum_{i=1}^{n} x_i$ | unité $U$ de $x$ | $U + U = U$ : $18 + 22 + 19 + 24 + 18 = 101\,\text{kg}$ ✓ |
| `AVG(x)` $= \frac{1}{n}\sum_{i=1}^{n} x_i$ | $U$ | $U$ / sans unité $= U$ : $101\,\text{kg} / 5 = 20{,}2\,\text{kg}$ ✓ |
| `MIN(x)`, `MAX(x)` | $U$ | extrêmes dans la même unité que la colonne ✓ |
| `GROUP BY g` : $\bigsqcup_c R_c = R$ | sans unité | partition : $\sum_c \|R_c\| = \|R\|$, soit $2 + 2 + 1 = 5$ ✓ |
| `IN (S)`, `EXISTS (S)`, `> ALL (S)` | ensembles, sans unité | appartenance, non-vacuité, domination : pas de mélange d'unités ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : `SUM` de masses en g s'additionne en g, pas en kg sans conversion. Une donnée qui arrive dans une autre unité (g, mm, ms…) se convertit dans l'unité de la formule **avant** tout calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["SQL de base<br/>SELECT, WHERE (ch. 2)"] --> B["Agrégats<br/>COUNT, SUM, AVG (ch. 3)"]
    B --> C["GROUP BY + HAVING<br/>(groupes) (ch. 3)"]
    C --> D["Requêtes imbriquées<br/>IN, EXISTS (ch. 3)"]
    A --> E["Structures de données<br/>piles, files, arbres (ch. 4)"]
    D --> E
```

[Le chapitre 2](02-sql-selection-jointures.md) sélectionnait des lignes une par une. Celui-ci apprend à **résumer** (agrégats) et à **grouper** (GROUP BY). On obtient ainsi les rapports de la cellule de palettisation : masse totale par palette, nombre de défauts par jour. [Le chapitre 4](04-structures-donnees-piles-files-arbres.md) quittera les tables pour les structures de données en mémoire (piles, files, arbres), que Python manipule nativement.

# Exemple travaillé

**Rapport de production des palettes du 2 décembre 2026 : pour chaque palette, nombre de colis, masse totale et masse moyenne, et nombre de défauts.** Tables de l'exemple :

```text
PALETTE : (1, "2026-12-01", 12, 216, "OK") ; (2, "2026-12-02", 10, 190, "OK") ; (3, "2026-12-02", 14, 252, "KO")
COLIS   : (101, 1, …, 18) ; (102, 1, …, 22) ; (103, 2, …, 19) ; (104, 2, …, 24) ; (105, 3, …, 18)
DEFAUT  : (2, 104, "ventouse sale", "09:47", 3) ; (4, 105, "bourrage", "11:20", 4) ; (5, 101, "arrachement", "08:12", 2)
```

**Étape 1, écrire la requête.** Jointure, filtre sur la date, agrégats par palette, sous-requête pour compter les défauts :

```sql
SELECT P.id_palette, COUNT(C.id_colis) AS nb_colis,
       SUM(C.masse_kg) AS masse_totale, AVG(C.masse_kg) AS masse_moyenne,
       (SELECT COUNT(*) FROM DEFAUT D JOIN COLIS C2 ON D.id_colis = C2.id_colis
        WHERE C2.id_palette = P.id_palette) AS nb_defauts
FROM PALETTE AS P
JOIN COLIS AS C ON C.id_palette = P.id_palette
WHERE P.date_prod = '2026-12-02'
GROUP BY P.id_palette
ORDER BY masse_totale DESC;
```

**Étape 2, dérouler à la main.** Après jointure et filtre, il reste les colis 103, 104 (palette 2) et 105 (palette 3). Groupes : palette 2 → 2 colis, masses 19 + 24 = 43 kg, moyenne 21,5 kg, défauts : celui du colis 104 → 1. Palette 3 → 1 colis, 18 kg, moyenne 18 kg, défauts : celui du colis 105 → 1.

**Étape 3, vérifier en Python** :

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

palettes = [
    {"id_palette": 1, "date_prod": "2026-12-01"},
    {"id_palette": 2, "date_prod": "2026-12-02"},
    {"id_palette": 3, "date_prod": "2026-12-02"},
]
colis = [
    {"id_colis": 101, "id_palette": 1, "masse_kg": 18},
    {"id_colis": 102, "id_palette": 1, "masse_kg": 22},
    {"id_colis": 103, "id_palette": 2, "masse_kg": 19},
    {"id_colis": 104, "id_palette": 2, "masse_kg": 24},
    {"id_colis": 105, "id_palette": 3, "masse_kg": 18},
]
defauts = [{"id_colis": 104}, {"id_colis": 105}, {"id_colis": 101}]

pal_du_jour = [p["id_palette"] for p in palettes if p["date_prod"] == "2026-12-02"]
rapport = []
for pid in pal_du_jour:
    colis_p = [c for c in colis if c["id_palette"] == pid]
    masses = [c["masse_kg"] for c in colis_p]
    ids = [c["id_colis"] for c in colis if c["id_palette"] == pid]
    nb_def = sum(1 for d in defauts if d["id_colis"] in ids)
    rapport.append((pid, len(colis_p), sum(masses), sum(masses) / len(masses),
                   nb_def))
rapport.sort(key=lambda r: -r[2])
for r in rapport:
    print("palette", r[0], ":", r[1], "colis, masse totale", fr(r[2], 0),
          "kg, moyenne", fr(r[3], 1), "kg,", r[4], "defaut(s)")
```

**Étape 4, lire le résultat.** Palette 2 : 2 colis, 43 kg au total, moyenne 21,5 kg, 1 défaut. Palette 3 : 1 colis, 18 kg, moyenne 18,0 kg, 1 défaut. Tri par masse totale décroissante : 43 > 18, donc palette 2 d'abord ✓.

![Rapport de production : palette 2 (2 colis, 43 kg, moyenne 21,5 kg, 1 défaut), palette 3 (1 colis, 18 kg, moyenne 18,0 kg, 1 défaut) ; la palette 1 (2026-12-01) est exclue par le WHERE](img/03-exemple-rapport.svg)

**Sur le schéma.**

- **Lecture.** La ligne « palette 2 » affiche 43 kg = 19 + 24 kg, somme des deux masses du groupe ✓ ; la moyenne 21,5 kg = 43/2 ✓.
- **Vérification.** Le nombre total de colis des deux palettes (2 + 1 = 3) est bien le nombre de colis du 2 décembre après jointure ✓.
- **Interprétation.** La palette 2, bien que « OK », concentre le colis le plus lourd (24 kg) et un défaut de ventouse ; la palette 3 est marquée « KO » avec un bourrage.

**Étape 5, interpréter pour l'atelier.** Le rapport se lit comme un bilan de poste. La palette 2 a tourné avec une masse moyenne de 21,5 kg/colis, au-dessus de la moyenne globale (20,2 kg).

Le robot à ventouses y a subi un défaut. L'automate M221 peut déclencher une alarme quand `AVG(masse_kg) > 20 kg` sur une palette.

# Pièges classiques

> **Piège classique** : mettre une colonne non agrégée dans `SELECT` sans `GROUP BY`. `SELECT id_palette, masse_kg FROM COLIS` est refusé (ou faux) : hors agrégat, une colonne doit apparaître dans le `GROUP BY`. **Détection** : le SGBD signale « column must appear in GROUP BY ».

> **Piège n°2** : confondre `WHERE` et `HAVING`. `WHERE COUNT(*) >= 2` est interdit (COUNT n'existe pas encore au stade WHERE) ; c'est `HAVING COUNT(*) >= 2` qu'il faut écrire. **Détection** : filtrer une ligne → `WHERE` ; filtrer un groupe → `HAVING`.

> **Piège n°3** : oublier que `COUNT(col)` ignore les `NULL`. Après un `LEFT JOIN`, `COUNT(D.id_defaut)` compte les défauts réels (les `NULL` sont ignorés), donc vaut 0 pour un colis sans défaut — mais `COUNT(*)` compterait quand même la ligne. **Détection** : choisir `COUNT(col)` pour compter les valeurs présentes, `COUNT(*)` pour compter les lignes.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — COUNT sur COLIS

**Difficulté : 1/5**

Écrire la requête SQL qui compte tous les colis de COLIS, puis celle qui compte les valeurs non nulles de `type_defaut` dans DEFAUT. Simuler en Python.

**Solution**

```sql
SELECT COUNT(*) FROM COLIS;
SELECT COUNT(type_defaut) FROM DEFAUT;
```

Résultats : 5 et 3.

```python run
colis = [{"id_colis": 101}, {"id_colis": 102}, {"id_colis": 103},
         {"id_colis": 104}, {"id_colis": 105}]
defauts = [{"type_defaut": "ventouse sale"}, {"type_defaut": "bourrage"},
           {"type_defaut": "arrachement"}]
print("COUNT(*) COLIS =", len(colis))
print("COUNT(type_defaut) DEFAUT =",
      len([d for d in defauts if d.get("type_defaut") is not None]))
```

::: demonstration COUNT(*)
**Données.** Une relation $R$ de $n$ tuples.

**On cherche.** `COUNT(*)`.

**Raisonnement.** Démonstration directe : `COUNT(*)` compte les tuples, sans regarder les valeurs.

**Conclusion.** `COUNT(*) FROM R` renvoie $n = |R|$. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 2 — SUM, AVG, MIN, MAX des masses

**Difficulté : 2/5**

Sur COLIS (masses 18, 22, 19, 24, 18 kg), écrire les requêtes donnant la somme, la moyenne, le min et le max de `masse_kg`. Vérifier les valeurs à la main puis en Python.

**Solution**

```sql
SELECT SUM(masse_kg), AVG(masse_kg), MIN(masse_kg), MAX(masse_kg) FROM COLIS;
```

Somme = 101 kg ; moyenne = 20,2 kg ; min = 18 kg ; max = 24 kg.

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

masses = [18, 22, 19, 24, 18]
print("SUM =", sum(masses), "kg ; AVG =", fr(sum(masses) / len(masses), 1),
      "kg ; MIN =", min(masses), "kg ; MAX =", max(masses), "kg")
print("vérification : 18+22+19+24+18 =", 18 + 22 + 19 + 24 + 18,
      "kg ; 101/5 =", fr(101 / 5, 1), "kg")
```

::: demonstration Moyenne arithmétique
**Données.** $n$ masses $m_1, \dots, m_n$ en kg.

**On cherche.** `AVG(masse_kg)`.

**Raisonnement.** Démonstration directe.
**Étape 1.** `SUM` $= \sum m_i = 101\,\text{ kg}$.
**Étape 2.** `AVG` = somme divisée par l'effectif $n = 5$.

**Conclusion.** $\bar{m} = \frac{101}{5} = 20{,}2\,\text{ kg}$. Analyse d'unités : kg / sans unité = kg ✓.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 3 — GROUP BY : colis par palette

**Difficulté : 3/5**

Écrire la requête qui donne, pour chaque palette, le nombre de colis et la masse totale (GROUP BY id_palette). Résultat attendu sur les 5 colis. Simuler en Python avec un dictionnaire.

**Solution**

```sql
SELECT id_palette, COUNT(*) AS nb_colis, SUM(masse_kg) AS masse_totale
FROM COLIS
GROUP BY id_palette
ORDER BY id_palette;
```

Résultat : (1, 2, 40 kg), (2, 2, 43 kg), (3, 1, 18 kg).

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

colis = [
    {"id_colis": 101, "id_palette": 1, "masse_kg": 18},
    {"id_colis": 102, "id_palette": 1, "masse_kg": 22},
    {"id_colis": 103, "id_palette": 2, "masse_kg": 19},
    {"id_colis": 104, "id_palette": 2, "masse_kg": 24},
    {"id_colis": 105, "id_palette": 3, "masse_kg": 18},
]
groupes = {}
for c in colis:
    g = groupes.setdefault(c["id_palette"], {"nb": 0, "somme": 0})
    g["nb"] += 1
    g["somme"] += c["masse_kg"]
for pid in sorted(groupes):
    print("palette", pid, ":", groupes[pid]["nb"], "colis,",
          fr(groupes[pid]["somme"], 0), "kg")
print("somme des effectifs :", sum(g["nb"] for g in groupes.values()),
      "= |COLIS| =", len(colis))
```

::: demonstration GROUP BY et somme des effectifs
**Données.** $R$ partitionnée par $g$ en groupes $R_c$.

**On cherche.** La somme des `COUNT(*)` par groupe.

**Raisonnement.** Démonstration directe : les groupes forment une partition (exercice « partition » des formules), donc disjoints et de réunion $R$.

**Conclusion.** $\sum_c \texttt{COUNT}(*|_{R_c}) = |R| = 5$ ✓. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 4 — WHERE puis HAVING

**Difficulté : 3/5**

Sur COLIS, écrire la requête qui compte les colis **de masse strictement supérieure à 18 kg** par palette, et ne garde que les palettes en ayant **au moins 2**. Simuler en Python.

**Solution**

```sql
SELECT id_palette, COUNT(*) AS nb
FROM COLIS
WHERE masse_kg > 18
GROUP BY id_palette
HAVING COUNT(*) >= 2;
```

Après `WHERE masse_kg > 18` : palette 1 → [102 (22)] (1 colis), palette 2 → [103 (19), 104 (24)] (2 colis), palette 3 → [] (0). `HAVING COUNT(*) >= 2` ne garde que la palette 2 : résultat (2, 2).

```python run
colis = [
    {"id_colis": 101, "id_palette": 1, "masse_kg": 18},
    {"id_colis": 102, "id_palette": 1, "masse_kg": 22},
    {"id_colis": 103, "id_palette": 2, "masse_kg": 19},
    {"id_colis": 104, "id_palette": 2, "masse_kg": 24},
    {"id_colis": 105, "id_palette": 3, "masse_kg": 18},
]
filtres = [c for c in colis if c["masse_kg"] > 18]
groupes = {}
for c in filtres:
    groupes.setdefault(c["id_palette"], []).append(c["id_colis"])
print("après WHERE :", {k: v for k, v in sorted(groupes.items())})
res = {k: len(v) for k, v in groupes.items() if len(v) >= 2}
print("après HAVING COUNT(*) >= 2 :", res)
```

::: demonstration WHERE avant HAVING
**Données.** $R$, condition $C$ sur les lignes, condition $H$ sur les agrégats.

**On cherche.** L'ordre d'application de `WHERE` et `HAVING`.

**Raisonnement.** Démonstration directe.
**Étape 1.** `WHERE C` s'applique aux tuples de $R$ : donne $R' = \sigma_C(R)$.
**Étape 2.** `GROUP BY` partitionne $R'$, puis `HAVING H` filtre les groupes selon leurs agrégats.

**Conclusion.** Ordre : `WHERE` (lignes) → `GROUP BY` → `HAVING` (groupes). Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 5 — Sous-requête IN : palettes avec défaut grave

**Difficulté : 4/5**

Écrire la requête SQL donnant les palettes qui ont **au moins un colis avec un défaut de gravité ≥ 3** (sous-requête `IN` sur la jointure COLIS–DEFAUT). Résultat attendu, puis simulation Python.

**Solution**

```sql
SELECT id_palette, date_prod
FROM PALETTE
WHERE id_palette IN (
    SELECT C.id_palette
    FROM COLIS AS C
    JOIN DEFAUT AS D ON D.id_colis = C.id_colis
    WHERE D.gravite >= 3
);
```

Défauts de gravité ≥ 3 : le défaut 2 (colis 104, palette 2) et le défaut 4 (colis 105, palette 3). Résultat : palettes 2 et 3.

```python run
colis = {101: 1, 102: 1, 103: 2, 104: 2, 105: 3}
defauts = [
    {"id_defaut": 2, "id_colis": 104, "gravite": 3},
    {"id_defaut": 4, "id_colis": 105, "gravite": 4},
    {"id_defaut": 5, "id_colis": 101, "gravite": 2},
]
palettes = {1: "2026-12-01", 2: "2026-12-02", 3: "2026-12-02"}

sous_req = {colis[d["id_colis"]] for d in defauts if d["gravite"] >= 3}
print("sous-requête IN → palettes :", sorted(sous_req))
res = [pid for pid in palettes if pid in sous_req]
print("résultat :", [(pid, palettes[pid]) for pid in res])
```

::: demonstration IN et sous-requête
**Données.** $R$, et une sous-requête $S$ renvoyant un ensemble de valeurs $E$.

**On cherche.** `WHERE r IN (S)`.

**Raisonnement.** Démonstration directe.
**Étape 1.** La sous-requête est évaluée d'abord : elle renvoie $E$.
**Étape 2.** `WHERE r IN (S)` garde les tuples $r$ tels que $r \in E$.

**Conclusion.** `x IN (SELECT …)` $\ \text{ équivaut à }\  x \in \pi_{col}(\dots)$. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 6 — NOT EXISTS : colis sans défaut

**Difficulté : 4/5**

Écrire la requête SQL donnant les colis **qui n'ont aucun défaut** (`NOT EXISTS`), puis la simuler en Python. Combien y en a-t-il ?

**Solution**

```sql
SELECT C.id_colis, C.masse_kg
FROM COLIS AS C
WHERE NOT EXISTS (
    SELECT * FROM DEFAUT AS D WHERE D.id_colis = C.id_colis
);
```

Les défauts portent sur les colis 104, 105, 101. Donc les colis sans défaut sont 102 et 103 : 2 colis.

```python run
colis = [
    {"id_colis": 101, "masse_kg": 18},
    {"id_colis": 102, "masse_kg": 22},
    {"id_colis": 103, "masse_kg": 19},
    {"id_colis": 104, "masse_kg": 24},
    {"id_colis": 105, "masse_kg": 18},
]
colis_avec_defaut = {101, 104, 105}
sans_defaut = [c for c in colis if c["id_colis"] not in colis_avec_defaut]
print("NOT EXISTS → colis sans défaut :",
      [(c["id_colis"], c["masse_kg"]) for c in sans_defaut])
print("effectif :", len(sans_defaut))
```

::: demonstration NOT EXISTS et complémentaire
**Données.** $C$ (colis), $D$ (défauts), lien $D.id\_colis = C.id\_colis$.

**On cherche.** Les colis sans défaut.

**Raisonnement.** Démonstration directe.
**Étape 1.** Pour un colis $c$, la sous-requête renvoie les défauts de $c$ : un ensemble $E_c$.
**Étape 2.** `EXISTS` teste $E_c \neq \varnothing$ ; `NOT EXISTS` teste $E_c = \varnothing$.

**Conclusion.** `NOT EXISTS` sélectionne les éléments dont l'ensemble associé est vide. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 7 — Bilan qualité de la cellule de palettisation (exercice pivot : SQL agrégé)

**Difficulté : 5/5**

L'automate M221 de la cellule de palettisation veut un **bilan qualité par palette produite le 2 décembre 2026**. Pour chaque palette, il donne le nombre de colis, la masse moyenne (arrondie au dixième) et le nombre de défauts. Le verdict est « conforme » sans défaut de gravité 3 ou plus, « à surveiller » sinon.

![La cellule de palettisation et le bilan qualité : 1. convoyeur, robot à ventouses, automate M221. 2. le bilan : palette 2 = 2 colis, moyenne 21,5 kg, 1 défaut (gravité 3) donc « à surveiller » ; palette 3 = 1 colis, moyenne 18,0 kg, 1 défaut (gravité 4) donc « à surveiller »](img/03-pivot-bilan.svg)

1. Écrire la requête SQL complète (jointure + `WHERE` sur la date + `GROUP BY` + sous-requête `COUNT` pour les défauts graves + ORDER BY).
2. Donner le résultat attendu sur les données de l'exemple.
3. Simuler le verdict en Python.

**Rappel.** [Le chapitre 2](02-sql-selection-jointures.md) a posé `JOIN … ON` et `LEFT JOIN` ; `HAVING` filtre les groupes après `GROUP BY`, `WHERE` filtre les lignes avant (chapitre 3, piège n°2).

**Solution**

1. La requête (le verdict se calcule en SQL avec une expression conditionnelle `CASE WHEN`) :

```sql
SELECT P.id_palette,
       COUNT(C.id_colis) AS nb_colis,
       AVG(C.masse_kg) AS masse_moyenne,
       (SELECT COUNT(*) FROM DEFAUT D JOIN COLIS C2 ON D.id_colis = C2.id_colis
        WHERE C2.id_palette = P.id_palette AND D.gravite >= 3) AS nb_defauts_graves,
       CASE WHEN (SELECT COUNT(*) FROM DEFAUT D JOIN COLIS C2 ON D.id_colis = C2.id_colis
                  WHERE C2.id_palette = P.id_palette AND D.gravite >= 3) = 0
            THEN 'conforme' ELSE 'à surveiller' END AS verdict
FROM PALETTE AS P
JOIN COLIS AS C ON C.id_palette = P.id_palette
WHERE P.date_prod = '2026-12-02'
GROUP BY P.id_palette
ORDER BY P.id_palette;
```

2. Résultat : palette 2 → (2 colis, moyenne 21,5 kg, 1 défaut grave, « à surveiller ») ; palette 3 → (1 colis, moyenne 18,0 kg, 1 défaut grave, « à surveiller »). La palette 1 (1er décembre) est exclue par le `WHERE`.

3. Simulation du verdict :

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

palettes = [
    {"id_palette": 1, "date_prod": "2026-12-01"},
    {"id_palette": 2, "date_prod": "2026-12-02"},
    {"id_palette": 3, "date_prod": "2026-12-02"},
]
colis = [
    {"id_colis": 101, "id_palette": 1, "masse_kg": 18},
    {"id_colis": 102, "id_palette": 1, "masse_kg": 22},
    {"id_colis": 103, "id_palette": 2, "masse_kg": 19},
    {"id_colis": 104, "id_palette": 2, "masse_kg": 24},
    {"id_colis": 105, "id_palette": 3, "masse_kg": 18},
]
defauts = [
    {"id_colis": 104, "gravite": 3},
    {"id_colis": 105, "gravite": 4},
    {"id_colis": 101, "gravite": 2},
]
colis_par_palette = {}
for c in colis:
    colis_par_palette.setdefault(c["id_palette"], []).append(c)

for p in palettes:
    if p["date_prod"] != "2026-12-02":
        continue
    pid = p["id_palette"]
    cs = colis_par_palette[pid]
    masses = [c["masse_kg"] for c in cs]
    ids = [c["id_colis"] for c in cs]
    graves = sum(1 for d in defauts if d["gravite"] >= 3 and d["id_colis"] in ids)
    verdict = "conforme" if graves == 0 else "à surveiller"
    print("palette", pid, ":", len(cs), "colis, moyenne",
          fr(sum(masses) / len(masses), 1), "kg,", graves,
          "défaut(s) grave(s) →", verdict)
```

::: demonstration Bilan par groupe avec verdict
**Données.** Palettes du 2026-12-02, leurs colis, les défauts avec gravité.

**On cherche.** Le bilan qualité par palette.

**Raisonnement.** Démonstration directe.
**Étape 1.** `WHERE date = '2026-12-02'` puis `JOIN` et `GROUP BY id_palette` forment les groupes palette 2 et 3.
**Étape 2.** `COUNT` et `AVG` calculent les agrégats du groupe : (2, 21,5 kg) et (1, 18,0 kg).
**Étape 3.** La sous-requête compte les défauts graves du groupe : 1 pour chaque palette (gravités 3 et 4), donc verdict « à surveiller » pour les deux.

**Conclusion.** Bilan : palette 2 → (2, 21,5 kg, 1, « à surveiller ») ; palette 3 → (1, 18,0 kg, 1, « à surveiller »). Analyse d'unités : masses en kg, comptes sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

**Un bilan de production se lit groupe par groupe : GROUP BY découpe, les agrégats résument, et la sous-requête compte les défauts graves.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que renvoie `AVG` sur les valeurs 10, 20 et 30 ?
2. Quelle différence entre `WHERE` et `HAVING` ?
3. Quelle différence entre `COUNT(*)` et `COUNT(col)` ?
4. Que renvoie `GROUP BY` si 5 colis portent les palettes 1, 1, 2, 2, 3 ?
5. Comment trouver les colis sans défaut ?

**Solution**

1. 20, la moyenne. À revoir : [Les fonctions d'agrégation](#les-fonctions-d-agregation).
2. `WHERE` filtre des lignes. `HAVING` filtre des groupes. À revoir : [HAVING contre WHERE, et les sous-requêtes](#having-contre-where-et-les-sous-requetes).
3. `COUNT(*)` compte les lignes. `COUNT(col)` compte les valeurs présentes. À revoir : [Pièges classiques](#pieges-classiques).
4. 3 groupes, de 2, 2 et 1 colis. À revoir : [GROUP BY : découper en groupes](#group-by-decouper-en-groupes).
5. Avec `NOT EXISTS`. À revoir : [Exercice 6 — NOT EXISTS : colis sans défaut](#exercice-6-not-exists-colis-sans-defaut).

## L'essentiel

- Agrégats sur un groupe de $n$ valeurs $x_i$ :
  - $\boldsymbol{\texttt{COUNT}(*) = n}$ · $\boldsymbol{\texttt{SUM}(x) = \sum x_i}$ · $\boldsymbol{\texttt{AVG}(x) = \frac{1}{n}\sum x_i}$
  - $\boldsymbol{\texttt{MIN}(x) = \min x_i}$ · $\boldsymbol{\texttt{MAX}(x) = \max x_i}$
- `GROUP BY g` partitionne la relation en groupes ; la somme des effectifs redonne $|R|$ :
  - $\boldsymbol{\bigsqcup_c R_c = R \ \text{ donc }\  \sum_c |R_c| = |R|}$
- `WHERE` filtre les **lignes** avant, `HAVING` filtre les **groupes** après :
  - $\boldsymbol{\texttt{WHERE } C \;\text{ puis } \;\texttt{GROUP BY } g \;\text{ puis } \;\texttt{HAVING } H}$
- Sous-requêtes : $x \texttt{ IN } S \ \text{ équivaut à }\  x \in S$ ; `EXISTS S` $\ \text{ équivaut à }\  S \neq \varnothing$ ; `x > ALL S` $\ \text{ équivaut à }\  \forall s \in S,\ x > s$ :
  - $\boldsymbol{\texttt{NOT EXISTS}}$ détecte les absences (colis sans défaut)
- `COUNT(col)` ignore les `NULL` (après un `LEFT JOIN`) ; `COUNT(*)` compte les lignes.
- Image mentale : un tableau découpé en paquets, chaque paquet résumé par des nombres.
- En atelier GMP : bilan qualité par palette de la cellule de palettisation (automate M221).

# Récapitulatif / antisèche

| Ce que je veux faire | Syntaxe SQL | Section |
|---|---|---|
| Compter les lignes | `SELECT COUNT(*) FROM R` | Exercice 1 |
| Somme, moyenne, extrêmes | `SUM`, `AVG`, `MIN`, `MAX` | Exercice 2 |
| Agréger par groupe | `GROUP BY g` + agrégat | Exercice 3 |
| Filtrer lignes puis groupes | `WHERE C … GROUP BY g … HAVING H` | Exercice 4 |
| Valeur dans un ensemble | `IN (SELECT …)` | Exercice 5 |
| Détecter une absence | `NOT EXISTS (SELECT …)` | Exercice 6 |
| Bilan complet avec verdict | jointure + GROUP BY + sous-requête + CASE | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : requêtes d'interrogation en SQL.
- [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf) : agrégats, regroupements et requêtes imbriquées.
- [SQLite, documentation officielle de `SELECT`, en anglais](https://www.sqlite.org/lang_select.html) : `GROUP BY` et `HAVING`.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — GROUP BY HAVING en SQL expliqué, première NSI](https://www.youtube.com/results?search_query=SQL+GROUP+BY+HAVING+explique+cours+NSI)
- [YouTube — requêtes imbriquées SQL IN EXISTS, première NSI](https://www.youtube.com/results?search_query=SQL+requetes+imbriquees+IN+EXISTS+cours+NSI+premiere)
