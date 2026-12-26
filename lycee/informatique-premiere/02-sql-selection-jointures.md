---
id: Timmy-INF-1RE-SSEL-001
titre: SQL : sélection, filtres et jointures pour interroger la base de l'atelier
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, nsi, SQL, SELECT, WHERE, JOIN, filtres, base de données]
ordre: 2
resume: SQL traduit l'algèbre relationnelle en phrases : SELECT choisit les colonnes, WHERE filtre les lignes (AND, OR, LIKE, IN, BETWEEN, IS NULL), ORDER BY trie, et JOIN relie les tables (INNER JOIN, LEFT JOIN). On interroge ainsi la base de production de la cellule de palettisation.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [modèle relationnel et algèbre relationnelle](01-modele-relationnel-algebre.md) · [données structurées CSV/JSON en 2de](../informatique-seconde/07-donnees-structurees-csv-json-tables.md) · **Sert à** : [SQL : agrégats, GROUP BY, requêtes imbriquées](03-sql-agregats-groupes.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · parties « Vocabulaire ensembliste et logique » et « Algorithmique et programmation » : « et », « ou », « non », listes en Python

> **Au-delà du programme** · le langage SQL et les jointures sont au programme de numérique et sciences informatiques (NSI) de terminale. Ce cours les prépare dès la première avec un exemple d'atelier.

**À la fin de ce cours, vous saurez :**

- écrire une première requête (exercice 1) ;
- combiner des conditions (exercices 2 et 6) ;
- trier un résultat et le limiter (exercice 3) ;
- relier deux tables (exercice 4) ;
- trouver ce qui manque et écrire un rapport (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## SQL, la traduction en phrases de l'algèbre relationnelle

Au chapitre précédent, nous avons écrit des requêtes avec les opérateurs $\sigma$, $\pi$, $\bowtie$. Le langage **SQL** (« Structured Query Language », prononcé « S.Q.L. » ou « sequel ») traduit ces opérateurs en phrases proches de l'anglais :

```sql
SELECT id_colis, masse_kg        -- π : les colonnes voulues
FROM COLIS                       -- la table
WHERE masse_kg > 20              -- σ : la condition
ORDER BY masse_kg DESC           -- tri décroissant
LIMIT 3;                         -- au plus 3 lignes
```

Chaque mot-clé correspond à un opérateur : `SELECT` = $\pi$, `WHERE` = $\sigma$, `JOIN` = $\bowtie$, `ORDER BY` = tri, `LIMIT` = restriction du nombre de lignes. Une requête SQL se lit presque comme une phrase : « sélectionner id_colis et masse_kg dans la table COLIS où la masse dépasse 20 kg, triées par masse décroissante, les 3 premières ».

::: facile
Le langage SQL (Structured Query Language) se lit comme une phrase.

select choisit les colonnes.

from dit dans quelle table.

where filtre les lignes.

order by trie. limit garde le début.
:::

## Les filtres de WHERE

La clause `WHERE` accepte des conditions combinées :

- comparaisons : `=`, `!=`, `<`, `<=`, `>`, `>=` ;
- logique : `AND`, `OR`, `NOT` (parenthèses prioritaires) ;
- texte : `LIKE 'vent%'` (le `%` remplace n'importe quels caractères, `_` un seul) ;
- liste : `IN (2, 3, 4)` ;
- intervalle : `BETWEEN 20 AND 30` ;
- valeur absente : `IS NULL` / `IS NOT NULL`.

Exemple sur la base de production : les défauts graves (`gravite >= 3`) de type « ventouse » :

```sql
SELECT id_defaut, heure, gravite
FROM DEFAUT
WHERE gravite >= 3 AND type_defaut LIKE 'vent%';
```

::: facile
`WHERE` garde certaines lignes.
`AND` demande les deux conditions.
`OR` demande une condition au moins.
`LIKE` cherche un texte qui commence d'une certaine façon.
:::

## Les jointures : JOIN ... ON

Pour relier deux tables, on écrit `JOIN ... ON` avec l'égalité des clés (c'est $\bowtie$) :

```sql
SELECT P.id_palette, C.id_colis, C.masse_kg
FROM PALETTE AS P
JOIN COLIS AS C ON C.id_palette = P.id_palette
WHERE P.date_prod = '2026-12-02';
```

`INNER JOIN` ne garde que les lignes qui ont une correspondance dans les deux tables. `LEFT JOIN` garde **toutes** les lignes de la table de gauche, avec `NULL` quand il n'y a pas de correspondance : c'est le moyen de trouver « les palettes qui n'ont aucun défaut ».

![Anatomie d'une requête SQL : SELECT (colonnes, bleu), FROM (table, gris), WHERE (filtre, orange), JOIN ... ON (jointure, violet), ORDER BY (tri, vert), LIMIT (limite, rouge)](img/02-syntaxe-select.svg)

::: facile
`JOIN` relie deux tables.
`ON` dit quelle clé les relie.
`INNER JOIN` garde les lignes qui ont un partenaire.
`LEFT JOIN` garde aussi les lignes seules, à gauche.
:::

> **À retenir** : une requête SQL enchaîne des clauses dans un ordre fixe — `SELECT … FROM … JOIN … ON … WHERE … ORDER BY … LIMIT` — et chaque clause répond à une question : quelles colonnes, quelle table, quelles lignes, dans quel ordre, combien.

# Les formules

## La structure d'une requête SELECT

L'ordre d'écriture des clauses est imposé :

$$\texttt{SELECT } A_1, \dots, A_k \texttt{ FROM } R \texttt{ JOIN } S \texttt{ ON } C \texttt{ WHERE } F \texttt{ ORDER BY } T \texttt{ LIMIT } n$$

**Ce que cela représente.**

- **Données.** La table COLIS (5 tuples de l'exemple du chapitre 1) et la table PALETTE (3 tuples).
- **Méthode.** `FROM` choisit la table, `JOIN ... ON` la relie à une autre sur l'égalité des clés, `WHERE` filtre, `ORDER BY` trie, `LIMIT` tronque.
- **Résultat.** La requête de la section précédente renvoie 1 tuple : (2, 104, 24).
- **Interprétation.** Chaque clause est un opérateur d'algèbre relationnelle : `SELECT` = $\pi$, `WHERE` = $\sigma$, `JOIN` = $\bowtie$, `ORDER BY` + `LIMIT` = tri puis restriction.

::: demonstration L'ordre logique des clauses
**Données.** Une requête `SELECT … FROM R JOIN S ON C WHERE F ORDER BY T LIMIT n`.

**On cherche.** Pourquoi `WHERE` s'applique avant `SELECT` dans le calcul.

**Raisonnement.** Démonstration directe.
**Étape 1, traduction.** La requête vaut $\pi_A(\sigma_F(R \bowtie_C S))$ triée selon $T$, tronquée à $n$ tuples.
**Étape 2, portée du filtre.** $\sigma_F$ porte sur le résultat de la jointure : une condition sur une colonne de $S$ filtre après la jointure, pas avant.

**Conclusion.** Le calcul interne suit l'ordre `FROM → JOIN → WHERE → SELECT → ORDER BY → LIMIT`, même si l'écriture place `SELECT` en premier. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Les opérateurs de filtre

| Opérateur SQL | Signification | Algèbre | Exemple |
|---|---|---|---|
| `WHERE c` | garde les tuples où $c$ est vrai | $\sigma_c$ | `WHERE masse_kg > 20` |
| `AND`, `OR`, `NOT` | combine les conditions | logique | `gravite >= 3 AND type LIKE 'vent%'` |
| `LIKE 'mot%'` | texte commençant par « mot » (`%` = 0 à n caractères, `_` = 1) | — | `LIKE 'vent%'` |
| `IN (a, b, c)` | valeur dans une liste | $\in$ | `gravite IN (2, 3)` |
| `BETWEEN a AND b` | valeur dans l'intervalle $[a\,;\,b]$ | $\in [a,b]$ | `masse_kg BETWEEN 18 AND 24` |
| `IS NULL` | valeur absente | — | `id_defaut IS NULL` (LEFT JOIN) |
| `ORDER BY col DESC` | tri décroissant | — | `ORDER BY masse_kg DESC` |
| `LIMIT n` | au plus $n$ lignes | restriction | `LIMIT 3` |
| `DISTINCT` | valeurs distinctes (avec SELECT) | $\pi$ sans doublon | `SELECT DISTINCT etat FROM PALETTE` |

## Les jointures

$$R \texttt{ INNER JOIN } S \texttt{ ON } R.A = S.B \ \text{ équivaut à }\  R \bowtie S$$

$$R \texttt{ LEFT JOIN } S \texttt{ ON } R.A = S.B \ \text{ équivaut à }\  R \bowtie S \text{ complété par les tuples de } R \text{ sans correspondant, avec } NULL$$

**Ce que cela représente.**

- **Données.** PALETTE (3 tuples) et COLIS (5 tuples) ; chaque colis a une palette existante.
- **Méthode.** `INNER JOIN` sur `C.id_palette = P.id_palette` produit 5 tuples. `LEFT JOIN` depuis PALETTE produirait aussi 5 tuples ici (toutes les palettes ont des colis). Depuis une table avec une ligne « orpheline », il garderait cette ligne avec des `NULL`.
- **Résultat.** La jointure externe sert à détecter les absences : `WHERE C.id_colis IS NULL` trouve les palettes sans aucun colis.
- **Interprétation.** `INNER` = « seulement les correspondances », `LEFT` = « tout le monde à gauche, même sans correspondant à droite ».

![INNER JOIN garde seulement les 5 lignes qui ont une correspondance dans les deux tables ; LEFT JOIN garde en plus la palette 4, sans colis, avec des NULL à droite](img/02-jointure.svg)

| Symbole | Signification | Exemple atelier |
|---|---|---|
| `SELECT A FROM R` | projection $\pi_A(R)$ | `SELECT id_colis FROM COLIS` |
| `WHERE F` | sélection $\sigma_F$ | `WHERE masse_kg > 20` |
| `JOIN … ON R.A = S.B` | jointure $\bowtie$ | `COLIS JOIN PALETTE ON …` |
| `LEFT JOIN` | jointure externe, `NULL` à droite | palettes sans défaut |
| `ORDER BY … DESC` | tri décroissant | 3 colis les plus lourds |
| `LIMIT n` | tronque à $n$ lignes | `LIMIT 3` |

## Le regard du Système international

Les grandeurs de ce chapitre se lisent en unités du SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : 7 unités de base. Le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol), la candela (cd).

Ici, les unités utiles sont celles des attributs filtrés : la masse en $\text{kg}$ (unité de base), le temps en $\text{s}$ ; le nombre de lignes rendu par `LIMIT` est sans unité.

**Un CSV de la balance, des filtres en kilogrammes.** Un fichier exporté de la balance du convoyeur contient une colonne `masse_g = 22500` (en grammes). La requête filtre `WHERE masse_kg BETWEEN 18 AND 24` sur la table COLIS, qui stocke des kilogrammes. On convertit **avant** le filtre :

$$22\,500\,\text{g} = 22\,500 \times 10^{-3}\,\text{kg} = 22{,}5\,\text{kg} \qquad 18\,\text{kg} \leq 22{,}5\,\text{kg} \leq 24\,\text{kg} \;✓$$

Vérification : $22{,}5\,\text{kg} \times 1000 = 22\,500\,\text{g}$ ✓ — le colis passe bien le filtre `BETWEEN`.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| `SELECT A FROM R` $= \pi_A(R)$ | unités des attributs projetés | la projection conserve les colonnes et leurs unités ✓ |
| `WHERE F` $= \sigma_F(R)$ | $F$ compare des grandeurs de même unité | `masse_kg > 20` : kg > kg ✓ |
| `R INNER JOIN S ON R.A = S.B` $= R \bowtie S$ | $A$ et $B$ dans la même unité | l'égalité de clés exige la même unité des deux côtés ✓ |
| `LEFT JOIN` puis `IS NULL` | sans unité | détecte l'absence de correspondant (NULL), pas de calcul d'unité ✓ |
| `ORDER BY col DESC`, `LIMIT n` | $n$ sans unité | tronque le résultat à $n$ lignes ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $3\,\text{m} + 2\,\text{s}$ n'a pas de sens, et `masse_g > 20` ne se compare pas à `masse_kg > 20`. Une donnée qui arrive dans une autre unité (g, mm, ms…) se convertit dans l'unité de la formule **avant** tout calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Algèbre relationnelle<br/>(ch. 1) : σ, π, ⋈"] --> B["SQL de base<br/>SELECT, WHERE (ch. 2)"]
    B --> C["Jointures<br/>INNER, LEFT (ch. 2)"]
    C --> D["SQL avancé :<br/>GROUP BY, HAVING (ch. 3)"]
    D --> E["Requêtes imbriquées<br/>IN, EXISTS (ch. 3)"]
```

[Le chapitre 1](01-modele-relationnel-algebre.md) donnait le vocabulaire (relations, clés, opérateurs). Celui-ci donne la syntaxe concrète du langage SQL utilisé par tous les systèmes de gestion de bases de données (SGBD) : `SELECT`, `WHERE`, `JOIN`. [Le chapitre 3](03-sql-agregats-groupes.md) ajoutera les fonctions d'agrégation (`COUNT`, `SUM`, `AVG`), le regroupement `GROUP BY … HAVING`, et les requêtes imbriquées (`IN`, `EXISTS`).

# Exemple travaillé

**Quels sont les 3 colis les plus lourds de la palette du 2 décembre 2026, et ont-ils un défaut ?** Tables de l'exemple du chapitre 1 :

```text
PALETTE : (1, "2026-12-01", 12, 216, "OK") ; (2, "2026-12-02", 10, 190, "OK") ; (3, "2026-12-02", 14, 252, "KO")
COLIS   : (101, 1, 400, 300, 200, 18) ; (102, 1, 400, 300, 200, 22) ; (103, 2, 500, 400, 300, 19) ;
          (104, 2, 400, 300, 200, 24) ; (105, 3, 600, 400, 300, 18)
DEFAUT  : (2, 104, "ventouse sale", "09:47", 3) ; (4, 105, "bourrage", "11:20", 4) ; (5, 101, "arrachement", "08:12", 2)
```

**Étape 1, écrire la requête SQL.** On joint les trois tables, on filtre sur la date, on trie par masse décroissante et on tronque à 3. La table des défauts est jointe avec `LEFT JOIN`, pour garder aussi les colis sans défaut :

```sql
SELECT P.id_palette, C.id_colis, C.masse_kg, D.type_defaut
FROM PALETTE AS P
JOIN COLIS AS C ON C.id_palette = P.id_palette
LEFT JOIN DEFAUT AS D ON D.id_colis = C.id_colis
WHERE P.date_prod = '2026-12-02'
ORDER BY C.masse_kg DESC
LIMIT 3;
```

**Étape 2, dérouler à la main.** La jointure PALETTE–COLIS filtrée sur la date ne garde que les colis 103, 104 (palette 2) et 105 (palette 3) : 3 tuples.

Triés par masse décroissante : 104 (24 kg), 103 (19 kg), 105 (18 kg). `LIMIT 3` les garde tous. Le LEFT JOIN ajoute le défaut : 104 → « ventouse sale », 105 → « bourrage », 103 → `NULL`.

**Étape 3, vérifier en Python** (simulation des clauses sur des listes de dictionnaires) :

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

palettes = [
    {"id_palette": 1, "date_prod": "2026-12-01", "etat": "OK"},
    {"id_palette": 2, "date_prod": "2026-12-02", "etat": "OK"},
    {"id_palette": 3, "date_prod": "2026-12-02", "etat": "KO"},
]
colis = [
    {"id_colis": 101, "id_palette": 1, "masse_kg": 18},
    {"id_colis": 102, "id_palette": 1, "masse_kg": 22},
    {"id_colis": 103, "id_palette": 2, "masse_kg": 19},
    {"id_colis": 104, "id_palette": 2, "masse_kg": 24},
    {"id_colis": 105, "id_palette": 3, "masse_kg": 18},
]
defauts = [
    {"id_defaut": 2, "id_colis": 104, "type_defaut": "ventouse sale"},
    {"id_defaut": 4, "id_colis": 105, "type_defaut": "bourrage"},
    {"id_defaut": 5, "id_colis": 101, "type_defaut": "arrachement"},
]

# FROM PALETTE JOIN COLIS ON … WHERE date = '2026-12-02'
jointure = [
    {"id_palette": p["id_palette"], "id_colis": c["id_colis"],
     "masse_kg": c["masse_kg"]}
    for p in palettes
    for c in colis
    if c["id_palette"] == p["id_palette"] and p["date_prod"] == "2026-12-02"
]
print("après JOIN + WHERE :", len(jointure), "tuples")

# LEFT JOIN DEFAUT ON …
defaut_par_colis = {}
for d in defauts:
    defaut_par_colis.setdefault(d["id_colis"], d["type_defaut"])
lignes = [
    {**j, "type_defaut": defaut_par_colis.get(j["id_colis"])}
    for j in jointure
]

# ORDER BY masse_kg DESC LIMIT 3
lignes = sorted(lignes, key=lambda l: l["masse_kg"], reverse=True)[:3]
for l in lignes:
    print("colis", l["id_colis"], "palette", l["id_palette"], ":",
          fr(l["masse_kg"], 0), "kg ; défaut :", l["type_defaut"])
```

**Étape 4, lire le résultat.** Trois lignes : (2, 104, 24 kg, « ventouse sale »), (2, 103, 19 kg, NULL), (3, 105, 18 kg, « bourrage »). Le colis 103 n'a pas de défaut : le `LEFT JOIN` le garde quand même, avec `NULL` — c'est tout l'intérêt du `LEFT`.

![Résultat de la requête : 3 lignes triées par masse décroissante — (2, 104, 24, « ventouse sale »), (2, 103, 19, NULL), (3, 105, 18, « bourrage ») ; le LEFT JOIN garde le colis 103 sans défaut](img/02-exemple-resultat.svg)

**Sur le schéma.**

- **Lecture.** La première ligne a masse_kg = 24 kg, la plus grande des colis du 2 décembre (colis 103 = 19 kg, 105 = 18 kg) ✓.
- **Vérification.** 24 > 19 > 18 : l'ordre décroissant est respecté ; le type_defaut NULL du colis 103 vient du LEFT JOIN ✓.
- **Interprétation.** Le colis le plus lourd du jour (104, 24 kg, cotes 400 × 300 × 200 mm) est aussi celui qui a subi un défaut de ventouse. La masse élevée sollicite la préhension du robot à ventouses.

**Étape 5, interpréter pour l'atelier.** Sur les palettes du 2 décembre, le robot à ventouses a posé un colis de 24 kg qui a ensuite laissé un défaut « ventouse sale ». La première action est de nettoyer la ventouse, puis de contrôler la dépression (en Pa) mesurée par l'automate M221, voir [chaîne d'information en 3e](../../college/technologie-3eme/03-chaine-information.md).

# Pièges classiques

> **Piège classique** : écrire `WHERE` après `ORDER BY` ou oublier `ON` dans le `JOIN`. SQL impose l'ordre `FROM → JOIN … ON → WHERE → ORDER BY → LIMIT` ; un `WHERE` placé après `ORDER BY` est une erreur de syntaxe. **Détection** : le SGBD refuse la requête et indique la ligne.

> **Piège n°2** : confondre `INNER JOIN` et `LEFT JOIN`. Avec `INNER JOIN DEFAUT`, le colis 103 (sans défaut) disparaît du résultat ; avec `LEFT JOIN`, il reste avec `NULL`. **Détection** : se demander « veux-je aussi les lignes sans correspondance ? » — si oui, c'est `LEFT JOIN`.

> **Piège n°3** : oublier les alias et écrire des noms de colonnes ambigus. Dès que deux tables ont un attribut de même nom (id_palette existe dans PALETTE et COLIS), il faut écrire `C.id_palette`, pas `id_palette` seul : sinon le SGBD signale une colonne ambiguë. **Détection** : préfixer systématiquement chaque colonne du nom de sa table (ou de son alias).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Première requête SELECT

**Difficulté : 1/5**

Écrire la requête SQL qui affiche `id_colis` et `masse_kg` de tous les colis de la table COLIS, puis simuler le résultat en Python sur la table de l'exemple.

**Solution**

```sql
SELECT id_colis, masse_kg
FROM COLIS;
```

Résultat : 5 tuples (101, 18), (102, 22), (103, 19), (104, 24), (105, 18).

```python run
colis = [
    {"id_colis": 101, "masse_kg": 18},
    {"id_colis": 102, "masse_kg": 22},
    {"id_colis": 103, "masse_kg": 19},
    {"id_colis": 104, "masse_kg": 24},
    {"id_colis": 105, "masse_kg": 18},
]
for c in colis:
    print(c["id_colis"], c["masse_kg"], "kg")
print("SELECT id_colis, masse_kg FROM COLIS →", len(colis), "lignes")
```

::: demonstration SELECT = projection
**Données.** Une relation $R$ et une liste d'attributs $A$.

**On cherche.** La signification de `SELECT A FROM R`.

**Raisonnement.** Démonstration directe.
**Étape 1.** `FROM R` désigne la relation de départ.
**Étape 2.** `SELECT A` ne garde que les attributs de $A$ : c'est la projection $\pi_A(R)$ ; les doublons de tuples résultants sont éliminés.

**Conclusion.** `SELECT A FROM R` $\ \text{ équivaut à }\  \pi_A(R)$. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 2 — Filtres WHERE combinés

**Difficulté : 2/5**

Sur COLIS (avec cotes en mm), écrire les requêtes SQL :

1. les colis de masse $> 20\,\text{ kg}$ **et** de longueur $\geq 400\,\text{ mm}$ ;
2. les colis de masse $< 20\,\text{ kg}$ **ou** de longueur $\geq 600\,\text{ mm}$ ;
3. simuler les deux filtres en Python.

**Solution**

```sql
-- 1.
SELECT id_colis, masse_kg, longueur_mm FROM COLIS
WHERE masse_kg > 20 AND longueur_mm >= 400;
-- 2.
SELECT id_colis, masse_kg, longueur_mm FROM COLIS
WHERE masse_kg < 20 OR longueur_mm >= 600;
```

1. Seul le colis 104 (24 kg, 400 mm) convient ; le 102 (22 kg, 400 mm) aussi ! Donc 102 et 104 : 2 tuples. (Le 102 a masse 22 > 20 et longueur 400 ≥ 400 ✓.)
2. Colis de masse < 20 : 101 (18), 103 (19), 105 (18) ; de longueur ≥ 600 : 105. Union : 101, 103, 105 → 3 tuples.

```python run
colis = [
    {"id_colis": 101, "masse_kg": 18, "longueur_mm": 400},
    {"id_colis": 102, "masse_kg": 22, "longueur_mm": 400},
    {"id_colis": 103, "masse_kg": 19, "longueur_mm": 500},
    {"id_colis": 104, "masse_kg": 24, "longueur_mm": 400},
    {"id_colis": 105, "masse_kg": 18, "longueur_mm": 600},
]
q1 = [c["id_colis"] for c in colis if c["masse_kg"] > 20 and c["longueur_mm"] >= 400]
q2 = [c["id_colis"] for c in colis if c["masse_kg"] < 20 or c["longueur_mm"] >= 600]
print("masse > 20 ET longueur >= 400 :", q1)
print("masse < 20 OU longueur >= 600 :", q2)
```

::: demonstration Lois de De Morgan sur les filtres
**Données.** Une relation $R$, deux conditions $C_1$ et $C_2$.

**On cherche.** Le lien entre `AND` et `OR`.

**Raisonnement.** Démonstration directe.
**Étape 1.** $\sigma_{C_1 \wedge C_2}(R) = \{t : C_1(t) \text{ et } C_2(t)\}$.
**Étape 2.** Le complémentaire dans $R$ vérifie $\neg(C_1 \wedge C_2) = \neg C_1 \vee \neg C_2$ (De Morgan).

**Conclusion.** Filtrer avec `AND` garde l'intersection des deux sélections ; le filtre complémentaire s'obtient avec `OR` des négations. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 3 — ORDER BY et LIMIT

**Difficulté : 3/5**

Écrire la requête SQL qui donne les **3 colis les plus lourds** de COLIS (colonnes id_colis, masse_kg), triés par masse décroissante. En cas d'égalité de masse, trier par id_colis croissant. Simuler en Python.

**Solution**

```sql
SELECT id_colis, masse_kg
FROM COLIS
ORDER BY masse_kg DESC, id_colis ASC
LIMIT 3;
```

Résultat : (104, 24), (102, 22), (103, 19) — le 103 devance le 105 (18 kg, id plus grand en cas d'égalité, mais ici 19 > 18 donc 103 suffit).

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

colis = [
    {"id_colis": 101, "masse_kg": 18},
    {"id_colis": 102, "masse_kg": 22},
    {"id_colis": 103, "masse_kg": 19},
    {"id_colis": 104, "masse_kg": 24},
    {"id_colis": 105, "masse_kg": 18},
]
top3 = sorted(colis, key=lambda c: (-c["masse_kg"], c["id_colis"]))[:3]
for c in top3:
    print(c["id_colis"], fr(c["masse_kg"], 0), "kg")
print("ORDER BY masse_kg DESC, id_colis ASC LIMIT 3 →",
      [(c["id_colis"], c["masse_kg"]) for c in top3])
```

::: demonstration Tri et troncature
**Données.** Une relation $R$ de $n$ tuples, un ordre total $\preceq$ sur les tuples, un entier $k \leq n$.

**On cherche.** Le résultat de `ORDER BY … LIMIT k`.

**Raisonnement.** Démonstration directe.
**Étape 1.** `ORDER BY` trie les tuples selon $\preceq$ : $t_1 \preceq t_2 \preceq \dots \preceq t_n$.
**Étape 2.** `LIMIT k` garde les $k$ premiers.

**Conclusion.** Le résultat est $\{t_1, \dots, t_k\}$, de cardinalité $k$. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 4 — INNER JOIN palettes et colis

**Difficulté : 3/5**

Écrire la requête SQL qui affiche, pour chaque colis, sa masse et la date de production de sa palette (jointure `INNER JOIN` entre COLIS et PALETTE). Combien de lignes ? Simuler en Python.

**Solution**

```sql
SELECT C.id_colis, C.masse_kg, P.date_prod
FROM COLIS AS C
INNER JOIN PALETTE AS P ON C.id_palette = P.id_palette;
```

5 lignes (chaque colis a une palette existante) : 101→2026-12-01, 102→2026-12-01, 103→2026-12-02, 104→2026-12-02, 105→2026-12-02.

```python run
palettes = {1: "2026-12-01", 2: "2026-12-02", 3: "2026-12-02"}
colis = [
    {"id_colis": 101, "id_palette": 1, "masse_kg": 18},
    {"id_colis": 102, "id_palette": 1, "masse_kg": 22},
    {"id_colis": 103, "id_palette": 2, "masse_kg": 19},
    {"id_colis": 104, "id_palette": 2, "masse_kg": 24},
    {"id_colis": 105, "id_palette": 3, "masse_kg": 18},
]
jointure = [(c["id_colis"], c["masse_kg"],
            palettes[c["id_palette"]]) for c in colis]
for j in jointure:
    print(j)
print("INNER JOIN →", len(jointure), "lignes")
```

::: demonstration INNER JOIN = jointure naturelle
**Données.** $R$, $S$, clés $R.A$ et $S.B$.

**On cherche.** Le lien entre `INNER JOIN … ON R.A = S.B` et $\bowtie$.

**Raisonnement.** Démonstration directe.
**Étape 1.** `FROM R INNER JOIN S ON R.A = S.B` produit les couples $(r, s)$ tels que $r.A = s.B$.
**Étape 2.** C'est la définition de la jointure naturelle $R \bowtie S$ quand les attributs communs sont $A$ et $B$.

**Conclusion.** `INNER JOIN … ON R.A = S.B` $\ \text{ équivaut à }\  R \bowtie S$. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 5 — LEFT JOIN pour trouver les absences

**Difficulté : 4/5**

On veut la liste des **palettes qui n'ont aucun défaut enregistré** (c'est-à-dire telles qu'aucun colis de la palette n'a de défaut). Écrire la requête avec `LEFT JOIN` et `IS NULL`, et la simuler en Python.

**Solution**

```sql
SELECT P.id_palette, P.date_prod
FROM PALETTE AS P
LEFT JOIN COLIS AS C ON C.id_palette = P.id_palette
LEFT JOIN DEFAUT AS D ON D.id_colis = C.id_colis
GROUP BY P.id_palette, P.date_prod
HAVING COUNT(D.id_defaut) = 0;
```

(Avec `GROUP BY`/`HAVING`, chapitre 3 — version simple sans agrégat : une palette est sans défaut si aucun de ses colis n'apparaît dans DEFAUT.) Simulation directe. La palette 1 a le colis 101 avec défaut « arrachement » ; les palettes 2 (colis 104 avec défaut) et 3 (colis 105 avec défaut) ont aussi des défauts. Ici aucune palette n'est sans défaut ; ajoutons la palette 4 sans colis pour l'exemple : elle serait trouvée par un `LEFT JOIN` depuis PALETTE.

```python run
palettes = [
    {"id_palette": 1, "date_prod": "2026-12-01"},
    {"id_palette": 2, "date_prod": "2026-12-02"},
    {"id_palette": 3, "date_prod": "2026-12-02"},
    {"id_palette": 4, "date_prod": "2026-12-03"},
]
colis = [
    {"id_colis": 101, "id_palette": 1},
    {"id_colis": 102, "id_palette": 1},
    {"id_colis": 103, "id_palette": 2},
    {"id_colis": 104, "id_palette": 2},
    {"id_colis": 105, "id_palette": 3},
]
colis_avec_defaut = {101, 104, 105}
# LEFT JOIN PALETTE -> COLIS -> DEFAUT, puis on garde les palettes dont aucun colis n'a de défaut
palettes_sans_defaut = []
for p in palettes:
    colis_p = [c["id_colis"] for c in colis if c["id_palette"] == p["id_palette"]]
    if not any(c in colis_avec_defaut for c in colis_p):
        palettes_sans_defaut.append(p["id_palette"])
print("palettes sans aucun défaut :", palettes_sans_defaut,
      "(la 4 n'a même pas de colis : LEFT JOIN la garde)")
```

::: demonstration LEFT JOIN et détection des absences
**Données.** $R$ et $S$ reliées par clé, $A$ attribut de $S$.

**On cherche.** Les tuples de $R$ sans correspondant dans $S$.

**Raisonnement.** Démonstration directe.
**Étape 1.** `R LEFT JOIN S ON …` produit $R \bowtie S$ plus, pour chaque $r$ sans correspondant, un tuple $(r, NULL, \dots, NULL)$.
**Étape 2.** La condition `A IS NULL` sélectionne exactement ces tuples « orphelins ».

**Conclusion.** `WHERE A IS NULL` après un `LEFT JOIN` détecte les absences. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 6 — LIKE, IN, BETWEEN et DISTINCT

**Difficulté : 4/5**

Sur DEFAUT (5 tuples de l'exemple) et COLIS, écrire puis simuler :

1. les défauts dont le type commence par « vent » (`LIKE 'vent%'`) ;
2. les défauts de gravité 2 ou 4 (`IN (2, 4)`) ;
3. les masses de colis entre 18 et 22 kg inclus (`BETWEEN 18 AND 22`) ;
4. les états **distincts** des palettes (`SELECT DISTINCT`).

**Solution**

```sql
SELECT id_defaut, type_defaut FROM DEFAUT WHERE type_defaut LIKE 'vent%';
SELECT id_defaut, gravite FROM DEFAUT WHERE gravite IN (2, 4);
SELECT id_colis, masse_kg FROM COLIS WHERE masse_kg BETWEEN 18 AND 22;
SELECT DISTINCT etat FROM PALETTE;
```

Résultats : 1. défaut 2 (« ventouse sale ») ; 2. défauts 4 (gravite 4) et 5 (gravite 2) ; 3. colis 101 (18), 102 (22), 103 (19), 105 (18) → 4 tuples ; 4. « OK », « KO » → 2 valeurs distinctes (et non 3 lignes).

```python run
defauts = [
    {"id_defaut": 2, "type_defaut": "ventouse sale", "gravite": 3},
    {"id_defaut": 4, "type_defaut": "bourrage", "gravite": 4},
    {"id_defaut": 5, "type_defaut": "arrachement", "gravite": 2},
]
colis = [
    {"id_colis": 101, "masse_kg": 18},
    {"id_colis": 102, "masse_kg": 22},
    {"id_colis": 103, "masse_kg": 19},
    {"id_colis": 104, "masse_kg": 24},
    {"id_colis": 105, "masse_kg": 18},
]
palettes = [{"etat": "OK"}, {"etat": "OK"}, {"etat": "KO"}]

q1 = [d["id_defaut"] for d in defauts if d["type_defaut"].startswith("vent")]
q2 = [d["id_defaut"] for d in defauts if d["gravite"] in (2, 4)]
q3 = [c["id_colis"] for c in colis if 18 <= c["masse_kg"] <= 22]
q4 = sorted({p["etat"] for p in palettes})
print("LIKE 'vent%' :", q1)
print("IN (2, 4) :", q2)
print("BETWEEN 18 AND 22 :", q3)
print("DISTINCT etat :", q4)
```

::: demonstration BETWEEN et IN
**Données.** Une relation $R$, un attribut $x$, des valeurs $a \leq b$ et une liste $L$.

**On cherche.** Les équivalences de `BETWEEN a AND b` et `IN L`.

**Raisonnement.** Démonstration directe.
**Étape 1.** `x BETWEEN a AND b` vaut `x >= a AND x <= b` : un intervalle fermé.
**Étape 2.** `x IN (v1, …, vk)` vaut `x = v1 OR … OR x = vk`.

**Conclusion.** `BETWEEN` est un intervalle fermé ; `IN` une liste finie d'égalités. Analyse d'unités : unité de $x$.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

## Exercice 7 — Requête complète sur la cellule de palettisation (exercice pivot : SQL)

**Difficulté : 5/5**

Dans la cellule de palettisation (convoyeur, robot à ventouses, automate M221), on veut un rapport. Il porte sur **les colis de plus de 18 kg posés sur une palette du 2 décembre 2026**. Il affiche la palette, le colis, sa masse et le nombre de défauts constatés sur ce colis (0 s'il n'y en a pas).

![La cellule de palettisation et la requête pivot : 1. convoyeur + robot à ventouses + automate M221. 2. la requête SQL en 4 clauses : JOIN, WHERE, LEFT JOIN + GROUP BY, ORDER BY. 3. le résultat : colis 104 (24 kg, 1 défaut), 103 (19 kg, 0 défaut), 105 (18 kg exclus, masse non strictement supérieure à 18)](img/02-pivot-requete.svg)

1. Écrire la requête SQL complète (avec `LEFT JOIN` et `COUNT` en agrégat, anticipant le chapitre 3).
2. Donner le résultat attendu sur les données de l'exemple.
3. Simuler le résultat en Python, sans `GROUP BY` (avec un dictionnaire de comptage).

**Rappel.** [Le chapitre 1](01-modele-relationnel-algebre.md) a posé les clés : COLIS.id_palette → PALETTE.id_palette et DEFAUT.id_colis → COLIS.id_colis ; c'est `ON` qui les exprime en SQL. En seconde, [le chapitre 7](../informatique-seconde/07-donnees-structurees-csv-json-tables.md) filtrait une liste de dictionnaires avec une compréhension ; ici les mêmes filtres s'écrivent en SQL.

**Solution**

1. La requête :

```sql
SELECT P.id_palette, C.id_colis, C.masse_kg, COUNT(D.id_defaut) AS nb_defauts
FROM PALETTE AS P
JOIN COLIS AS C ON C.id_palette = P.id_palette
LEFT JOIN DEFAUT AS D ON D.id_colis = C.id_colis
WHERE P.date_prod = '2026-12-02' AND C.masse_kg > 18
GROUP BY P.id_palette, C.id_colis, C.masse_kg
ORDER BY C.masse_kg DESC;
```

2. Résultat attendu : (2, 104, 24 kg, 1), (2, 103, 19 kg, 0). Le colis 105 (18 kg) est exclu car la condition est stricte (`> 18`) ; le 102 (22 kg) appartient à la palette 1 du 1er décembre, exclue par la date.

3. Simulation :

```python run
def fr(x, nd=0):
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

nb_defauts = {}
for d in defauts:
    nb_defauts[d["id_colis"]] = nb_defauts.get(d["id_colis"], 0) + 1

pal_du_jour = {p["id_palette"] for p in palettes if p["date_prod"] == "2026-12-02"}
lignes = [
    (c["id_palette"], c["id_colis"], c["masse_kg"],
     nb_defauts.get(c["id_colis"], 0))
    for c in colis
    if c["id_palette"] in pal_du_jour and c["masse_kg"] > 18
]
lignes.sort(key=lambda l: -l[2])
for l in lignes:
    print("palette", l[0], "colis", l[1], ":", fr(l[2], 0), "kg,", l[3],
          "defaut(s)")
print("total :", len(lignes), "lignes (colis 105 exclu : 18 kg, non > 18)")
```

::: demonstration Requête à trois tables avec agrégat
**Données.** PALETTE, COLIS, DEFAUT reliées par clés ; filtres date et masse ; agrégat `COUNT` par colis.

**On cherche.** Le résultat de la requête pivot.

**Raisonnement.** Démonstration directe.
**Étape 1.** `JOIN COLIS ON … WHERE date = '2026-12-02'` garde les colis des palettes 2 et 3 : 103, 104, 105.
**Étape 2.** `AND masse_kg > 18` exclut 105 (18 kg) : il reste 103 (19 kg) et 104 (24 kg).
**Étape 3.** `LEFT JOIN DEFAUT` + `COUNT(D.id_defaut)` compte les défauts par colis : 1 pour 104, 0 pour 103 (`COUNT` ignore les `NULL`).

**Conclusion.** Le résultat est $\{(2, 104, 24, 1), (2, 103, 19, 0)\}$, trié par masse décroissante. Analyse d'unités : masse en kg, compte sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf)
:::

**Une requête SQL bien écrite raconte ce qu'on cherche : ici, « les gros colis du jour et leurs défauts » se lit clause par clause, du FROM jusqu'au ORDER BY.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quel mot de SQL choisit les colonnes ?
2. Quel mot filtre les lignes ?
3. Quelle différence entre `INNER JOIN` et `LEFT JOIN` ?
4. Dans quel ordre écrit-on `WHERE`, `LIMIT` et `ORDER BY` ?
5. Pourquoi écrire `C.id_palette` au lieu de `id_palette` ?

**Solution**

1. `SELECT`. À revoir : [SQL, la traduction en phrases de l'algèbre relationnelle](#sql-la-traduction-en-phrases-de-l-algebre-relationnelle).
2. `WHERE`. À revoir : [Les filtres de WHERE](#les-filtres-de-where).
3. `LEFT JOIN` garde aussi les lignes de gauche sans correspondance, avec `NULL`. À revoir : [Les jointures : JOIN ... ON](#les-jointures-join-on).
4. `WHERE`, puis `ORDER BY`, puis `LIMIT`. À revoir : [La structure d'une requête SELECT](#la-structure-d-une-requete-select).
5. Deux tables ont une colonne de ce nom. Il faut dire laquelle on veut. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Ordre fixe des clauses :
  - $\boldsymbol{\texttt{SELECT … FROM … JOIN … ON … WHERE … ORDER BY … LIMIT …}}$
- `SELECT` = $\pi$ (colonnes, `DISTINCT` sans doublon) ; `WHERE` = $\sigma$ (lignes) ; `JOIN … ON` = $\bowtie$ ;
- Filtres : `AND`/`OR`/`NOT`, `LIKE 'mot%'`, `IN (…)`, `BETWEEN a AND b`, `IS NULL` ;
- `INNER JOIN` garde seulement les correspondances ; `LEFT JOIN` garde toute la table de gauche (`NULL` si pas de correspondant) :
  - $\boldsymbol{\texttt{LEFT JOIN … WHERE S.A IS NULL}}$ détecte les absences
- Toujours préfixer les colonnes ambiguës : `C.id_palette`, pas `id_palette`.
- Image mentale : une phrase SQL se lit clause par clause, comme une recette.
- En atelier GMP : interroger la base de production de la cellule de palettisation (palettes, colis, défauts, capteurs de l'automate M221).

# Récapitulatif / antisèche

| Ce que je veux faire | Syntaxe SQL | Section |
|---|---|---|
| Choisir des colonnes | `SELECT a, b FROM R` | Exercice 1 |
| Filtrer des lignes | `WHERE c AND/OR d` | Exercice 2 |
| Trier et tronquer | `ORDER BY m DESC LIMIT 3` | Exercice 3 |
| Relier deux tables | `JOIN … ON R.A = S.B` | Exercice 4 |
| Trouver les absences | `LEFT JOIN … WHERE S.A IS NULL` | Exercice 5 |
| Texte, liste, intervalle | `LIKE`, `IN`, `BETWEEN` | Exercice 6 |
| Rapport complet | 3 tables + `LEFT JOIN` + `COUNT` + `GROUP BY` | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : clauses SELECT, FROM, WHERE et JOIN.
- [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf) : requêtes et jointures.
- [SQLite, documentation officielle de `SELECT`, en anglais](https://www.sqlite.org/lang_select.html) : ordre des clauses.
- [PostgreSQL, documentation officielle, partie sur les tables et les jointures, en anglais](https://www.postgresql.org/docs/current/queries-table-expressions.html) : jointures internes et externes.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — requêtes SQL SELECT WHERE ORDER BY, première NSI](https://www.youtube.com/results?search_query=SQL+SELECT+WHERE+ORDER+BY+cours+NSI+premiere)
- [YouTube — jointures SQL INNER JOIN LEFT JOIN expliquées](https://www.youtube.com/results?search_query=jointure+SQL+INNER+JOIN+LEFT+JOIN+explique)
