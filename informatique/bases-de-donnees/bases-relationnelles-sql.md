---
id: Timmy-INF-BDD-BREL-001
titre: Bases relationnelles et SQL : tables, clés et jointures
niveau: debutant
classe: Terminale
tags: [terminale, NSI, base de données, SGBD, SQL, clé primaire, clé étrangère, jointure]
ordre: 1
resume: Une base relationnelle range les données dans des tables reliées par des clés. Le langage SQL les interroge, et la jointure recolle les tables au moment de la requête. C'est le point de départ avant les bases orientées graphe.
---

> **Fil rouge (bases de données)** · **Point de départ du fil** · **Sert à** : [jointures en SQL (Structured Query Language)](jointures-sql.md) (BAC+1), [concevoir une base de données](concevoir-une-base.md) (BAC+1), [bases orientées graphe](bases-orientees-graphe.md), [graphes de connaissance](graphes-de-connaissance.md)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · bases de données : modèle relationnel (relation, attribut, domaine, clé primaire, clé étrangère, schéma relationnel), système de gestion de bases de données, langage SQL (requêtes d'interrogation et de mise à jour)

**À la fin de ce cours, vous saurez :**

- lire un schéma relationnel, ses clés, et trouver les anomalies d'un mauvais découpage (exercices 3 et 4) ;
- écrire une requête qui choisit, trie ou additionne des lignes (exercices 1 et 2) ;
- recoller deux tables avec une jointure et prévoir son nombre de lignes (exercices 3, 6 et 7) ;
- relier les requêtes à l'union et à l'intersection de deux ensembles (exercice 7) ;
- ajouter, modifier et supprimer des lignes sans casser les liens entre les tables (exercice 5).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Le langage SQL](#le-langage-sql), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Ranger les données dans des tables

Vous notez vos morceaux préférés dans un tableur : titre, artiste, pays de l'artiste. Le même artiste revient quarante fois, et son pays aussi. Une faute de frappe, et il apparaît sous deux noms.

Un atelier a le même souci avec ses réparations. Il note chaque **intervention** de maintenance : quelle machine, quel technicien, combien d'heures. Recopier le nom de la machine à chaque ligne finit par créer des erreurs.

Une **base de données relationnelle** évite ces recopies. Chaque sorte d'objet a sa **table**, appelée aussi **relation** : une pour les machines, une pour les techniciens, une pour les interventions. Chaque ligne d'une table est un objet, chaque colonne un **attribut**.

Chaque attribut a un **domaine** : l'ensemble des valeurs permises. La durée d'une intervention est un nombre d'heures positif, le nom d'une machine est un texte.

::: facile
Un atelier note chaque réparation de machine.
Dans un tableur, on recopie souvent les mêmes noms.
Une **base de données** range chaque sorte d'objet dans une **table**.
Une table pour les machines, une table pour les techniciens.
Une ligne décrit un objet. Une colonne décrit une information.
:::

## Les clés relient les tables

Chaque ligne porte un identifiant unique, la **clé primaire**. Dans la table Machine, c'est la colonne `id` : la presse est la machine n° 3, et aucune autre machine n'a ce numéro.

Une intervention ne recopie pas le nom de la machine. Elle note seulement son numéro, dans la colonne `machine_id` : c'est une **clé étrangère**. Ce numéro doit exister dans la table Machine. Cette règle s'appelle l'**intégrité référentielle**.

![Schéma de la base de maintenance : table Machine (id, nom, atelier), table Technicien (id, nom), table Intervention (id, machine_id, technicien_id, duree_h) ; les clés étrangères machine_id et technicien_id renvoient aux clés primaires id des deux autres tables](img/sql-schema.svg)

**Sur le schéma.**

- **En orange.** Les clés primaires `id` de chaque table. Le repère PK est l'abréviation de *primary key*.
- **En violet.** Les clés étrangères de la table Intervention, et les flèches vers les tables qu'elles désignent. Le repère FK est l'abréviation de *foreign key*.
- **Interprétation.** Pour connaître le nom de la machine d'une intervention, il faut suivre la flèche : c'est le travail de la jointure.

::: facile
Chaque ligne a un numéro unique : la **clé primaire**.
Une réparation note seulement le numéro de la machine.
Ce numéro s'appelle une **clé étrangère**.
Il relie la réparation à la bonne machine.
On suit ce lien pour retrouver le nom de la machine.
:::

## La structure et le contenu

La **structure** de la base dit quelles tables existent, avec leurs attributs et leurs clés. Elle change rarement. Le **contenu**, ce sont les lignes : il change à chaque intervention.

La structure s'écrit en une ligne par table. C'est le **schéma relationnel**. On souligne souvent la clé primaire et on met un dièse devant une clé étrangère. Ici, on les nomme :

- **Machine**(`id`, `nom`, `atelier`), clé primaire `id` ;
- **Technicien**(`id`, `nom`), clé primaire `id` ;
- **Intervention**(`id`, `machine_id`, `technicien_id`, `duree_h`), clé primaire `id`. Les clés étrangères sont `machine_id`, vers Machine, et `technicien_id`, vers Technicien.

| Terme | Définition | Exemple dans l'atelier |
|---|---|---|
| table (relation) | ensemble de lignes de même structure | la table Machine |
| attribut | colonne d'une table | `duree_h` |
| domaine | valeurs permises pour un attribut | un nombre d'heures positif |
| clé primaire | attribut qui identifie chaque ligne de façon unique | `Machine.id` |
| clé étrangère | attribut qui contient la clé primaire d'une autre table | `Intervention.machine_id` |
| schéma relationnel | liste des tables, de leurs attributs et de leurs clés | les trois lignes ci-dessus |
| jointure | recollage de deux tables sur une égalité de clés | `Intervention JOIN Machine` |

::: facile
La **structure**, c'est le plan des tables.
Le **contenu**, ce sont les lignes rangées dedans.
Le plan change rarement.
Les lignes changent tous les jours.
Le plan s'appelle le **schéma relationnel**.
:::

## Ce qui casse quand on garde un seul tableau

Voici les mêmes interventions dans un seul tableau, sans découpage. Les cases rouges répètent une information déjà écrite.

![Tableau unique des interventions : les noms Presse et formage, déjà écrits ligne 101, sont répétés ligne 102 ; à droite, les anomalies de mise à jour, d'insertion et de suppression](img/sql-anomalies.svg)

Répéter une information s'appelle une **redondance**. Elle cause trois **anomalies** :

- **De mise à jour.** La presse change d'atelier. On corrige la ligne 101, on oublie la 102 : la base se contredit.
- **D'insertion.** Une fraiseuse neuve arrive. Sans intervention, il n'y a aucune ligne où l'écrire.
- **De suppression.** On efface l'intervention 103, la seule de la scie. La scie disparaît aussi de la base.

Le découpage en trois tables règle les trois problèmes. Chaque machine est décrite une seule fois, dans sa table, même sans intervention.

::: facile
Écrire 2 fois la même information est risqué.
Si elle change, on peut oublier une des 2 lignes.
La base dit alors 2 choses différentes.
On écrit donc chaque information une seule fois.
:::

## Le logiciel qui garde les tables

Le logiciel qui garde ces tables et répond aux questions est un **système de gestion de bases de données** (SGBD). PostgreSQL, MySQL, SQLite et Oracle en sont des exemples. Il rend quatre services :

- **Persistance.** Les données restent là quand on éteint l'ordinateur.
- **Accès concurrents.** Deux techniciens peuvent écrire en même temps sans abîmer les données.
- **Efficacité.** Une requête reste rapide, même sur des millions de lignes.
- **Sécurisation des accès.** Chacun ne lit et ne modifie que ce qui lui est permis.

Le SGBD contrôle aussi les règles de la structure. Il refuse deux machines de même `id`, ou une intervention sur une machine qui n'existe pas.

> **À retenir** : chaque sorte d'objet a sa table, chaque ligne a sa clé primaire, et une clé étrangère relie deux tables. Une information n'est écrite qu'une fois.

::: facile
Un logiciel garde les tables.
C'est un système de gestion de bases de données (**SGBD**).
Il garde les données quand on éteint l'ordinateur.
Il laisse plusieurs personnes travailler en même temps.
Il refuse les numéros inconnus.
:::

# Le langage SQL

## Interroger une table

SQL (*Structured Query Language*) est le langage des bases relationnelles. Une **requête** dit **ce qu'on veut**, pas comment le chercher : le SGBD choisit lui-même la méthode. Voici les interventions de plus d'une heure, de la plus longue à la plus courte :

```sql
SELECT id, duree_h
FROM Intervention
WHERE duree_h > 1
ORDER BY duree_h DESC;
```

- **`SELECT`.** Les colonnes à afficher. `SELECT *` les affiche toutes.
- **`FROM`.** La table où chercher.
- **`WHERE`.** La condition que chaque ligne doit remplir. On combine plusieurs conditions avec `AND` et `OR`.
- **`ORDER BY`.** Le tri, croissant par défaut, décroissant avec `DESC`.

La réponse est une nouvelle table, de trois lignes :

| id | duree_h |
|---|---|
| 100 | 3,5 |
| 101 | 2,0 |
| 102 | 1,5 |

Une réponse peut contenir des doublons. `DISTINCT` les retire. Cette requête donne les numéros des machines déjà réparées, 1, 2 et 3, sans répéter le 3 :

```sql
SELECT DISTINCT machine_id
FROM Intervention
ORDER BY machine_id;
```

## Préciser une condition

Quatre écritures évitent les longues suites de `AND` et de `OR` :

| Écriture | Garde les lignes où la valeur… | Exemple | Réponse |
|---|---|---|---|
| `BETWEEN a AND b` | est entre a et b, bornes comprises | `duree_h BETWEEN 1.5 AND 2` | 101, 102 |
| `IN (…)` | est dans la liste | `machine_id IN (1, 2)` | 100, 103 |
| `LIKE 'S%'` | commence par S | `nom LIKE 'S%'`, table Machine | la scie |
| `IS NULL` | est absente | `machine_id IS NULL` | aucune ligne |

Dans `LIKE`, le signe `%` remplace une suite quelconque de caractères, même vide. Le signe `_` en remplace un seul.

Une case vide vaut `NULL`, c'est-à-dire « inconnu ». Ce n'est ni zéro, ni un texte vide. Le test `machine_id = NULL` ne garde aucune ligne : comparer à une valeur inconnue donne une réponse inconnue. On écrit `IS NULL`, ou `IS NOT NULL`.

## Compter et additionner

Une **fonction d'agrégation** résume plusieurs lignes en une seule valeur. `COUNT(*)` compte les lignes, `SUM` additionne, `AVG` calcule la moyenne, `MIN` et `MAX` donnent les extrêmes. Le mot `AS` donne un nom à la colonne du résultat :

```sql
SELECT COUNT(*) AS nombre, SUM(duree_h) AS total
FROM Intervention;
```

La réponse tient en une ligne : 4 interventions, 7,5 h en tout. Avec un `WHERE`, le calcul ne porte que sur les lignes gardées.

## Recoller deux tables : la jointure

Pour afficher le nom de la machine de chaque intervention, on recolle les deux tables. Chaque intervention est associée à la ligne de Machine dont l'`id` égale son `machine_id` :

```sql
SELECT Intervention.id, Machine.nom, Intervention.duree_h
FROM Intervention
JOIN Machine ON Intervention.machine_id = Machine.id;
```

- **`JOIN`.** La seconde table.
- **`ON`.** La condition de recollage : la clé étrangère égale la clé primaire.
- **`Machine.nom`.** Le nom de la table, un point, puis la colonne. C'est obligatoire quand deux tables ont une colonne de même nom, comme `id`.

La réponse compte quatre lignes, une par intervention : 100 Tour, 101 Presse, 102 Presse, 103 Scie.

## Prévoir le nombre de lignes d'une jointure

Compter les lignes attendues est le meilleur moyen de repérer une jointure fausse. Notons $n$ le nombre d'interventions et $m$ le nombre de machines.

Si l'on écrit seulement `FROM Intervention, Machine`, sans condition de recollage, le SGBD forme toutes les paires possibles : c'est le **produit cartésien**.

$$N_{\text{paires}} = n \times m$$

Avec la condition clé étrangère égale clé primaire, il reste une seule paire par intervention :

$$N_{\text{jointure}} = n$$

**Ce que cela représente.**

- **Données.** L'atelier a $n = 4$ interventions et $m = 3$ machines.
- **Résultat.** On obtient $N_{\text{paires}} = 4 \times 3 = 12$ paires sans condition, et $N_{\text{jointure}} = 4$ lignes avec la condition.
- **Interprétation.** Si la réponse a plus de lignes que la table qui porte la clé étrangère, la condition `ON` est fausse ou absente.

::: demonstration Une ligne par intervention

**Données.** Une table Intervention de $n$ lignes et une table Machine de $m$ lignes. Chaque `machine_id` est rempli et respecte l'intégrité référentielle. `Machine.id` est une clé primaire.

**On cherche.** Le nombre de lignes de la jointure sur `machine_id = id`.

**Raisonnement.** Démonstration directe : on compte les machines associées à une intervention quelconque, puis on additionne sur toutes les interventions.

**Étape 1, au moins une machine.** D'après l'intégrité référentielle, le numéro `machine_id` existe dans la table Machine. L'intervention trouve donc au moins une machine.

**Étape 2, au plus une machine.** Une clé primaire est unique. Deux machines n'ont jamais le même `id`, donc l'intervention trouve au plus une machine.

**Étape 3, additionner.** Chaque intervention donne exactement une ligne. Il y a $n$ interventions :

$$N_{\text{jointure}} = n \times 1 = n$$

**Conclusion.** La jointure rend $n$ lignes, autant que la table qui porte la clé étrangère. Ce nombre ne dépend pas de $m$.

**Source.** [Équipe pédagogique bases de données, Bases de données avancées : contraintes d'intégrité dans le modèle relationnel, université Lyon 1, 2020](https://perso.liris.cnrs.fr/marc.plantevit/ENS/LIFBDW2/C2Intro_Contraintes.pdf)

:::

Une clé étrangère peut aussi rester vide : elle vaut alors `NULL`, et la ligne ne trouve aucune machine. Ce cas est traité dans [jointures SQL](jointures-sql.md).

## Le lien avec les ensembles

Une table sans doublon est un **ensemble** au sens des mathématiques : un ensemble de lignes. Les opérations sur les ensembles existent donc aussi en SQL.

Notons $A$ l'ensemble des machines réparées par Alice et $B$ celui des machines réparées par Bilal. La base donne $A = \{2\,;\,3\}$ et $B = \{1\,;\,3\}$.

![Six dessins d'ensembles : union, machines 1, 2 et 3 ; intersection, machine 3 ; différence A privé de B, machine 2 ; différence symétrique, machines 1 et 2 ; ensembles disjoints, interventions d'Alice 100 et 102 et de Bilal 101 et 103 ; inclusion, les machines réparées 1, 2 et 3 parmi les machines 1, 2, 3 et 4](img/sql-ensembles.svg)

**Sur le schéma.**

- **En bleu.** Les éléments que l'opération garde.
- **Union et intersection.** La machine 3 a été réparée par les deux techniciens. L'union ne la compte qu'une fois.
- **Ensembles disjoints.** Ils n'ont aucun élément commun. Ici, chaque intervention a un seul technicien.
- **Inclusion.** On suppose qu'une machine neuve, la 4, vient d'arriver : elle est dans l'atelier, mais personne ne l'a encore réparée.
- **Interprétation.** Le même dessin sert en probabilités, pour la [réunion de deux événements](../../mathematiques/fil-4-statistiques/probabilites-simples.md).

| Ensembles | Se lit | Mot SQL | Réponse |
|---|---|---|---|
| $A \cup B$ | dans $A$ ou dans $B$ | `UNION` | 1, 2, 3 |
| $A \cap B$ | dans $A$ et dans $B$ | `INTERSECT` | 3 |
| $A \setminus B$ | dans $A$, pas dans $B$ | `EXCEPT` | 2 |

On place le mot SQL entre deux requêtes qui ont les mêmes colonnes. Voici l'intersection, les machines réparées par Alice **et** par Bilal :

```sql
SELECT machine_id FROM Intervention WHERE technicien_id = 10
INTERSECT
SELECT machine_id FROM Intervention WHERE technicien_id = 11;
```

Ces trois mots dépassent le programme de terminale. L'idée, elle, est déjà partout dans le cours :

- **`OR` et `AND`.** Dans un `WHERE`, `OR` fait l'union des lignes qui remplissent chaque condition, `AND` leur intersection.
- **Clé étrangère.** L'intégrité référentielle est une **inclusion** : les valeurs de `machine_id` forment une partie des `id` de Machine, ce qui se note $\subset$.
- **Jointure.** Ce n'est pas une intersection. Elle part du produit cartésien et garde les paires dont les clés sont égales : chaque ligne réunit les colonnes des deux tables.

Le mot `NOT` donne le **complémentaire**, noté $\overline{A}$ : toutes les lignes qui ne remplissent pas la condition. Les **lois de De Morgan** disent comment il se combine avec l'union et l'intersection :

$$\overline{A \cup B} = \overline{A} \cap \overline{B}$$

N'être « ni dans $A$ ni dans $B$ », c'est être hors de $A$ **et** hors de $B$. De même, ne pas être dans les deux à la fois, c'est être hors de $A$ **ou** hors de $B$ :

$$\overline{A \cap B} = \overline{A} \cup \overline{B}$$

Ces deux conditions donnent donc la même réponse, l'intervention 100, la seule qui ne concerne ni la presse ni la scie :

```sql
SELECT id FROM Intervention
WHERE NOT (machine_id = 3 OR machine_id = 1);

SELECT id FROM Intervention
WHERE machine_id <> 3 AND machine_id <> 1;
```

Le signe `<>` veut dire « différent de ».

Pour compter une union, on retire une fois les éléments communs, sinon ils comptent double. Notons $N$ le nombre d'éléments d'un ensemble :

$$N(A \cup B) = N(A) + N(B) - N(A \cap B)$$

Ici, $2 + 2 - 1 = 3$ machines. La démonstration est faite dans [Probabilités simples](../../mathematiques/fil-4-statistiques/probabilites-simples.md).

## Modifier les données

Trois commandes changent le contenu de la base :

```sql
INSERT INTO Intervention (id, machine_id, technicien_id, duree_h)
VALUES (104, 2, 11, 1.0);

UPDATE Intervention SET duree_h = 2.5 WHERE id = 101;

DELETE FROM Intervention WHERE id = 104;
```

- **`INSERT INTO`.** Ajoute une ligne. Les valeurs suivent l'ordre des colonnes annoncées.
- **`UPDATE`.** Modifie les lignes qui remplissent la condition `WHERE`.
- **`DELETE`.** Supprime les lignes qui remplissent la condition `WHERE`.

Un nombre décimal s'écrit avec un **point** en SQL, et un texte entre apostrophes : `'Presse'`.

Le SGBD refuse ce qui casserait un lien. Il refuse un `INSERT` dont le `machine_id` n'existe pas. Par défaut, il refuse aussi de supprimer une machine encore citée par une intervention.

## Pour aller plus loin : un total par machine

Cette partie dépasse le programme de terminale, qui n'exige pas `GROUP BY`. Elle sert dès la première année après le bac.

`GROUP BY` forme un groupe par machine, puis la somme est calculée dans chaque groupe :

```sql
SELECT Machine.nom, SUM(Intervention.duree_h) AS heures
FROM Intervention
JOIN Machine ON Intervention.machine_id = Machine.id
GROUP BY Machine.nom
ORDER BY Machine.nom;
```

![Jointure de Intervention et Machine sur machine_id = id puis somme des durées par machine : Scie 0,5 h, Tour 3,5 h, Presse 3,5 h (2,0 + 1,5)](img/sql-jointure.svg)

**Sur le schéma.**

- **À gauche.** La table recollée : chaque intervention a le nom de sa machine.
- **À droite.** Une ligne par machine. La presse additionne ses deux interventions : 2,0 h et 1,5 h.
- **Interprétation.** La jointure ne stocke rien : elle recolle les tables à chaque requête.

Pour filtrer les groupes, on écrit `HAVING SUM(Intervention.duree_h) > 3` après `GROUP BY`. `WHERE` ne convient pas : il filtre les lignes avant le regroupement.

## Essayer ces requêtes

Le site [SQLite Fiddle](https://sqlite.org/fiddle/) exécute du SQL dans le navigateur, sans rien installer. Collez ce script pour créer la base de l'atelier, puis écrivez vos requêtes. La création des tables n'est pas au programme.

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE Machine (id INTEGER PRIMARY KEY, nom TEXT, atelier TEXT);
CREATE TABLE Technicien (id INTEGER PRIMARY KEY, nom TEXT);
CREATE TABLE Intervention (
  id INTEGER PRIMARY KEY,
  machine_id INTEGER REFERENCES Machine(id),
  technicien_id INTEGER REFERENCES Technicien(id),
  duree_h REAL
);

INSERT INTO Machine VALUES
  (1, 'Scie', 'débit'), (2, 'Tour', 'usinage'), (3, 'Presse', 'formage');
INSERT INTO Technicien VALUES (10, 'Alice'), (11, 'Bilal');
INSERT INTO Intervention VALUES
  (100, 2, 10, 3.5), (101, 3, 11, 2.0),
  (102, 3, 10, 1.5), (103, 1, 11, 0.5);
```

La première ligne est propre à SQLite : sans elle, il ne contrôle pas les clés étrangères. PostgreSQL les contrôle toujours.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Tables de données<br/>(1ère)"] --> B["Bases relationnelles<br/>et SQL (Tle)"]
    B --> C["Jointures SQL<br/>(BAC+1)"]
    B --> D["Bases orientées<br/>graphe"]
    D --> E["Graphes de<br/>connaissance"]
```

En Première, on manipule une seule table, chargée dans un programme. Ce cours passe à plusieurs tables reliées, partagées entre plusieurs utilisateurs.

Le cours suivant, [jointures SQL](jointures-sql.md), traite les lignes qui n'ont pas de correspondant. Les [bases orientées graphe](bases-orientees-graphe.md) répondent aux questions où l'on suit beaucoup de liens à la suite. Les [graphes de connaissance](graphes-de-connaissance.md) ajoutent le sens de ces liens.

# Exemple travaillé

**Combien d'heures de maintenance la presse a-t-elle demandées ?** La base contient trois machines (1 Scie, 2 Tour, 3 Presse), deux techniciens (10 Alice, 11 Bilal) et quatre interventions :

| id | machine_id | technicien_id | duree_h |
|---|---|---|---|
| 100 | 2 | 10 | 3,5 |
| 101 | 3 | 11 | 2,0 |
| 102 | 3 | 10 | 1,5 |
| 103 | 1 | 11 | 0,5 |

**Étape 1, choisir les tables.** Les durées sont dans Intervention, le nom « Presse » est dans Machine. Il faut les deux tables, donc une jointure.

**Étape 2, recoller.** On relie `Intervention.machine_id` à `Machine.id`. On prévoit 4 lignes, une par intervention : 100 Tour, 101 Presse, 102 Presse, 103 Scie.

**Étape 3, filtrer.** La condition `Machine.nom = 'Presse'` garde les lignes 101 et 102.

**Étape 4, additionner.** Notons $t_{101}$ et $t_{102}$ les durées gardées et $T$ leur somme :

$$T = t_{101} + t_{102} = 2{,}0 + 1{,}5 = 3{,}5 \text{ h}$$

**La requête complète.** Chaque étape devient une ligne :

```sql
SELECT SUM(Intervention.duree_h) AS heures
FROM Intervention
JOIN Machine ON Intervention.machine_id = Machine.id
WHERE Machine.nom = 'Presse';
```

![Les étapes de la requête : 4 interventions recollées à leur machine, 2 lignes gardées par WHERE pour la presse, somme 2,0 + 1,5 = 3,5 h](img/sql-etapes.svg)

**Sur le schéma.**

- **À gauche.** La jointure : 4 lignes, comme prévu.
- **Au milieu.** Le filtre `WHERE` : il reste les 2 lignes de la presse.
- **À droite.** La somme : une seule valeur, 3,5 h.
- **Interprétation.** On écrit `SELECT` en premier, mais on raisonne dans l'ordre `FROM`, `JOIN`, `WHERE`, puis `SELECT`.

**Vérification.** Les autres interventions durent 3,5 h (le tour) et 0,5 h (la scie). Le total doit redonner les 7,5 h de toute la table :

$$3{,}5 + 3{,}5 + 0{,}5 = 7{,}5 \text{ h}$$

Le programme suivant fait à la main ce que fait le SGBD. Remplacez `"Presse"` par `"Tour"` ou `"Scie"` pour une autre machine.

```python run
MACHINES = [(1, "Scie"), (2, "Tour"), (3, "Presse")]   # id, nom
INTERVENTIONS = [(100, 2, 3.5), (101, 3, 2.0),         # id, machine_id,
                 (102, 3, 1.5), (103, 1, 0.5)]         # duree_h
WANTED = "Presse"

# JOIN ... ON: keep the pairs whose keys are equal
joined = []
for intervention_id, machine_id, hours in INTERVENTIONS:
    for primary_key, name in MACHINES:
        if machine_id == primary_key:
            joined.append((intervention_id, name, hours))
print("lignes après la jointure :", len(joined))

# WHERE, then SUM
total = 0
for intervention_id, name, hours in joined:
    if name == WANTED:
        text = str(hours).replace(".", ",")
        print("gardée :", intervention_id, name, text, "h")
        total = total + hours
print("total :", str(total).replace(".", ","), "h")
```

# Pièges classiques

> **Piège classique** : oublier la condition `ON` d'une jointure.
>
> **Copie fautive.** `SELECT * FROM Intervention, Machine;` pour « voir les interventions avec leur machine ».
>
> **Diagnostic.** La réponse a $4 \times 3 = 12$ lignes pour 4 interventions : chaque intervention est collée à chaque machine, et 8 lignes sont fausses.
>
> **Correction.** On écrit `JOIN Machine ON Intervention.machine_id = Machine.id`, et on retrouve 4 lignes.

> **Piège n°2** : recopier le nom de la machine dans la table Intervention « pour aller plus vite ».
>
> **Copie fautive.** On ajoute une colonne `nom_machine` à Intervention.
>
> **Diagnostic.** Le même nom est écrit plusieurs fois. Le jour où la presse est renommée, un oubli suffit pour que la base se contredise.
>
> **Correction.** On garde seulement `machine_id`. La jointure retrouve le nom.

> **Piège n°3** : oublier `WHERE` dans un `UPDATE` ou un `DELETE`.
>
> **Copie fautive.** `UPDATE Intervention SET duree_h = 2.5;` pour corriger l'intervention 101.
>
> **Diagnostic.** Sans condition, la commande touche toutes les lignes : les 4 durées passent à 2,5 h.
>
> **Correction.** On ajoute `WHERE id = 101`. On teste d'abord la condition avec un `SELECT`.

> **Piège n°4** : oublier les apostrophes autour d'un texte.
>
> **Copie fautive.** `WHERE nom = Presse`
>
> **Diagnostic.** Le SGBD cherche une colonne nommée Presse et répond que cette colonne n'existe pas.
>
> **Correction.** `WHERE nom = 'Presse'`

> **Piège n°5** : écrire un nombre décimal avec une virgule.
>
> **Copie fautive.** `INSERT INTO Intervention (id, machine_id, technicien_id, duree_h) VALUES (104, 2, 11, 1,5);`
>
> **Diagnostic.** En SQL, la virgule sépare les valeurs. Le SGBD lit 5 valeurs pour 4 colonnes et refuse la ligne.
>
> **Correction.** On écrit `1.5`, avec un point.

> **Piège n°6** : écrire `AND` pour chercher ce que deux lignes différentes ont en commun.
>
> **Copie fautive.** `WHERE technicien_id = 10 AND technicien_id = 11` pour trouver les machines réparées par Alice et par Bilal.
>
> **Diagnostic.** `AND` teste une seule ligne à la fois. Aucune intervention n'a deux techniciens : la réponse est vide.
>
> **Correction.** On fait l'intersection de deux requêtes avec `INTERSECT`. La réponse est la machine 3.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Les exercices 1, 2, 3, 5 et 6 partent de la base de l'atelier, telle qu'elle est au début de l'exemple travaillé.

## Exercice 1 — Les interventions courtes

**Difficulté : 1/5**

Le chef d'atelier veut la liste des interventions de moins de 2 heures, de la plus longue à la plus courte.

1. Écrivez la requête qui affiche leur `id` et leur durée.
2. Donnez les lignes de la réponse.

**Solution**

1. **Requête.** Une seule table suffit. On filtre avec `WHERE`, puis on trie :

```sql
SELECT id, duree_h
FROM Intervention
WHERE duree_h < 2
ORDER BY duree_h DESC;
```

2. **Réponse.** Deux lignes : 102 (1,5 h), puis 103 (0,5 h). L'intervention 101 dure exactement 2 h : le signe `<` l'écarte.

## Exercice 2 — Les heures de Bilal

**Difficulté : 2/5**

Bilal est le technicien n° 11. On prépare son bilan.

1. Écrivez une requête qui donne le nombre de ses interventions et leur durée totale.
2. Donnez les deux valeurs de la réponse.
3. Calculez la durée moyenne d'une intervention de Bilal, puis donnez la fonction SQL qui la calcule.

**Solution**

1. **Requête.** Le numéro du technicien est dans Intervention, donc aucune jointure n'est nécessaire :

```sql
SELECT COUNT(*) AS nombre, SUM(duree_h) AS total
FROM Intervention
WHERE technicien_id = 11;
```

2. **Réponse.** Les lignes 101 et 103 sont gardées : 2 interventions, et $2{,}0 + 0{,}5 = 2{,}5$ h au total.
3. **Moyenne.** On divise le total par le nombre : $2{,}5 \div 2 = 1{,}25$ h, soit 1 h 15 min. La fonction est `AVG(duree_h)`.

## Exercice 3 — Les machines réparées par Alice

**Difficulté : 3/5**

On connaît le nom d'Alice, mais pas son numéro. On veut le nom des machines qu'elle a réparées, avec la durée de chaque intervention.

1. Citez les tables nécessaires, avec ce que l'on cherche dans chacune.
2. Combien de jointures faut-il ?
3. Écrivez la requête.
4. Donnez les lignes de la réponse.

**Solution**

1. **Tables.** Technicien pour le nom « Alice », Machine pour le nom des machines, Intervention pour les durées et pour les deux clés étrangères.
2. **Jointures.** Il en faut deux, une par clé étrangère à suivre.
3. **Requête.**

```sql
SELECT Machine.nom, Intervention.duree_h
FROM Intervention
JOIN Machine ON Intervention.machine_id = Machine.id
JOIN Technicien ON Intervention.technicien_id = Technicien.id
WHERE Technicien.nom = 'Alice';
```

4. **Réponse.** Les deux jointures rendent 4 lignes, une par intervention. Le filtre en garde deux : Tour 3,5 h et Presse 1,5 h.

## Exercice 4 — Le tableau de la médiathèque

**Difficulté : 3/5**

La médiathèque d'un lycée note ses prêts dans un seul tableau :

| id | eleve | classe | titre | auteur | date_pret |
|---|---|---|---|---|---|
| 1 | Inès Morel | T2 | Candide | Voltaire | 2026-11-03 |
| 2 | Hugo Petit | T1 | Candide | Voltaire | 2026-11-17 |
| 3 | Inès Morel | T2 | Zadig | Voltaire | 2026-11-24 |

1. Inès passe dans la classe T3. Combien de lignes faut-il modifier ?
2. La médiathèque achète *Micromégas*, que personne n'a encore emprunté. Quelle anomalie rencontre-t-on ?
3. On efface le prêt n° 3. Quelle information perd-on, en plus du prêt ?
4. Proposez un schéma relationnel de trois tables, avec leurs clés.

**Solution**

1. **Mise à jour.** Deux lignes, la 1 et la 3. Si l'on en oublie une, Inès est dans deux classes à la fois.
2. **Insertion.** Une anomalie d'insertion : sans prêt, aucune ligne ne peut recevoir ce livre.
3. **Suppression.** On perd le livre *Zadig* et son auteur, qui n'étaient écrits que sur cette ligne.
4. **Schéma.** Chaque sorte d'objet a sa table :
   - **Lecteur**(`id`, `nom`, `classe`), clé primaire `id` ;
   - **Livre**(`id`, `titre`, `auteur`), clé primaire `id` ;
   - **Pret**(`id`, `lecteur_id`, `livre_id`, `date_pret`), clé primaire `id`, clés étrangères `lecteur_id` vers Lecteur et `livre_id` vers Livre.

**Vérification.** La classe d'Inès n'est plus écrite qu'une fois. *Micromégas* a sa ligne dans Livre sans aucun prêt, et *Zadig* y reste quand on efface le prêt.

## Exercice 5 — Une machine arrive, une autre part

**Difficulté : 4/5**

L'atelier achète une fraiseuse, qui porte le n° 4 et va dans l'atelier usinage. Il se sépare de la scie, la machine n° 1.

1. Écrivez la commande qui ajoute la fraiseuse.
2. Un collègue ajoute une intervention sur la machine n° 5. Le SGBD refuse. Expliquez pourquoi en une phrase.
3. La commande `DELETE FROM Machine WHERE id = 1;` est refusée elle aussi. Expliquez pourquoi en une phrase.
4. Écrivez les deux commandes qui suppriment la scie, dans un ordre accepté.
5. Calculez le total des heures de la table Intervention après ces suppressions.
6. Le bilan annuel doit rester juste. Proposez une autre solution que la suppression.

**Solution**

1. **Ajout.** Les deux textes sont entre apostrophes :

```sql
INSERT INTO Machine (id, nom, atelier)
VALUES (4, 'Fraiseuse', 'usinage');
```

2. **Machine n° 5.** Aucune ligne de Machine n'a l'`id` 5 : l'intégrité référentielle serait rompue.
3. **Scie.** L'intervention 103 cite encore la machine n° 1 : sa clé étrangère ne désignerait plus rien.
4. **Suppression.** On efface d'abord les interventions qui citent la scie, puis la scie :

```sql
DELETE FROM Intervention WHERE machine_id = 1;
DELETE FROM Machine WHERE id = 1;
```

5. **Total.** L'intervention 103 durait 0,5 h : il reste $7{,}5 - 0{,}5 = 7{,}0$ h.
6. **Bilan.** La demi-heure de travail sur la scie a disparu du bilan. On garde plutôt la machine et on ajoute à la table Machine un attribut `en_service`, qui vaut « non » pour la scie.

## Exercice 6 — Une somme trop grande

**Difficulté : 4/5**

Un élève cherche les heures de la presse. Il écrit :

```sql
SELECT SUM(Intervention.duree_h) AS heures
FROM Intervention, Machine
WHERE Machine.nom = 'Presse';
```

La base répond 7,5. On sait que la bonne réponse est 3,5.

1. Combien de paires la ligne `FROM Intervention, Machine` forme-t-elle ?
2. Combien de ces paires le `WHERE` garde-t-il ?
3. Expliquez pourquoi la somme vaut 7,5.
4. Corrigez la requête.

**Solution**

1. **Paires.** Rien ne relie les deux tables : on obtient le produit cartésien, $n \times m = 4 \times 3 = 12$ paires.
2. **Filtre.** On garde les paires dont la machine est la presse. Il y en a une par intervention, donc 4.
3. **Somme.** Les 4 interventions sont comptées, même celles du tour et de la scie : $3{,}5 + 2{,}0 + 1{,}5 + 0{,}5 = 7{,}5$ h. C'est le total de l'atelier.
4. **Correction.** On ajoute la condition de jointure :

```sql
SELECT SUM(Intervention.duree_h) AS heures
FROM Intervention
JOIN Machine ON Intervention.machine_id = Machine.id
WHERE Machine.nom = 'Presse';
```

**Vérification.** Avant le filtre, la jointure rend 4 lignes et non 12. Après le filtre, il en reste 2, et la somme vaut 3,5 h.

## Exercice 7 — Les machines en aval (exercice pivot : flux de production)

**Difficulté : 5/5**

Une pièce passe d'une machine à l'autre. On ajoute la table **Flux**(`amont_id`, `aval_id`) : la machine amont envoie ses pièces à la machine aval. La scie (1) alimente le tour (2), le tour alimente la presse (3).

| amont_id | aval_id |
|---|---|
| 1 | 2 |
| 2 | 3 |

![Flux de production : la scie n° 1 alimente le tour n° 2, qui alimente la presse n° 3 ; en pointillés, le retour des pièces à reprendre de la presse vers la scie](img/sql-flux.svg)

**Rappel.** Dans un [graphe](../../mathematiques/fil-6-graphes-reseaux/graphes-parcours-largeur-profondeur.md), les machines sont des sommets et les flux des arcs. Suivre les arcs à partir d'un sommet s'appelle un parcours.

1. Une machine est à un pas de la scie si la scie l'alimente directement. Écrivez la requête qui donne ces machines.
2. Écrivez la requête qui donne les machines à deux pas de la scie. Il faut lire la table Flux deux fois.
3. Combien de jointures faut-il pour les machines à $k$ pas ?
4. Les pièces à reprendre repartent maintenant de la presse vers la scie. Pourquoi un programme qui suit les flux doit-il noter les machines déjà vues ?
5. On revient aux deux flux du tableau. La machine d'entrée envoie des pièces sans en recevoir. Trouvez-la avec une opération sur deux ensembles, puis écrivez la requête.

**Solution**

1. **Un pas.** On lit les lignes dont l'amont est la scie. La réponse est 2, le tour.

```sql
SELECT aval_id
FROM Flux
WHERE amont_id = 1;
```

2. **Deux pas.** On donne deux noms à la même table, `f1` pour le premier pas et `f2` pour le second. Le second pas part de l'arrivée du premier. La réponse est 3, la presse.

```sql
SELECT f2.aval_id
FROM Flux AS f1
JOIN Flux AS f2 ON f2.amont_id = f1.aval_id
WHERE f1.amont_id = 1;
```

3. **Plusieurs pas.** Un pas demande une copie de Flux et aucune jointure. Chaque pas de plus ajoute une copie, donc une jointure : il en faut $k - 1$.
4. **Retour.** Les flux forment une boucle : scie, tour, presse, scie. Sans mémoire des machines vues, le programme tournerait sans fin.
5. **Machine d'entrée.** Les machines amont forment l'ensemble $\{1\,;\,2\}$, les machines aval $\{2\,;\,3\}$. La machine d'entrée est dans le premier, pas dans le second : c'est la différence, et la réponse est 1, la scie.

```sql
SELECT amont_id FROM Flux
EXCEPT
SELECT aval_id FROM Flux;
```

Si l'on ne connaît pas le nombre de pas, on ne sait pas combien de jointures écrire. « Tout ce qui est relié, à n'importe quelle distance » est un parcours de graphe : c'est le point fort des [bases orientées graphe](bases-orientees-graphe.md).

Le programme suivant parcourt les flux depuis la scie. Ajoutez la paire `(3, 1)` à `FLOWS` pour tester le retour de la question 4 : il s'arrête quand même.

```python run
FLOWS = [(1, 2), (2, 3)]                 # (amont_id, aval_id)
NAMES = {1: "Scie", 2: "Tour", 3: "Presse"}
START = 1

seen = [START]                           # machines déjà vues
current = [START]
step = 0
while current:
    step = step + 1
    reached = []
    for upstream, downstream in FLOWS:
        if upstream in current and downstream not in seen:
            reached.append(downstream)
            seen.append(downstream)
            print("à", step, "pas :", NAMES[downstream])
    current = reached
print("machines en aval :", len(seen) - 1)
```

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. La base est celle de l'atelier : Machine(`id`, `nom`, `atelier`), Technicien(`id`, `nom`), Intervention(`id`, `machine_id`, `technicien_id`, `duree_h`).

1. Lina affirme : « Le même `machine_id` ne peut pas apparaître deux fois dans Intervention. » Vrai ou faux ? Justifiez par une phrase.
2. Un tableau unique répète l'atelier de chaque machine. La presse déménage et on ne corrige qu'une ligne sur deux. Donnez le nom de cette anomalie.
3. Écrivez la requête qui donne le nom des machines de l'atelier usinage.
4. Une autre usine a 200 interventions et 12 machines. Chaque intervention a une machine.
   - **Question a.** Combien de lignes rend la jointure sur `machine_id = id` ?
   - **Question b.** Combien de lignes obtient-on sans la condition `ON` ?
5. Une collègue tape `DELETE FROM Intervention;`. Que contient ensuite la table ?

**Solution**

1. **Faux : une clé étrangère peut se répéter.** Une machine peut avoir plusieurs interventions ; c'est la clé primaire qui est unique. À revoir : [Les clés relient les tables](#les-cles-relient-les-tables).
2. **Une anomalie de mise à jour.** La même information est écrite deux fois, et les deux copies se contredisent. À revoir : [Ce qui casse quand on garde un seul tableau](#ce-qui-casse-quand-on-garde-un-seul-tableau).
3. **`SELECT nom FROM Machine WHERE atelier = 'usinage';`** Le texte est entre apostrophes. À revoir : [Interroger une table](#interroger-une-table).
4. **200 lignes avec la condition, 2 400 sans.** À revoir : [Prévoir le nombre de lignes d'une jointure](#prevoir-le-nombre-de-lignes-d-une-jointure).
   - **Réponse a.** Chaque intervention trouve exactement une machine : 200 lignes.
   - **Réponse b.** Toutes les paires sont formées : 200 fois 12 font 2 400 lignes.
5. **Plus aucune ligne.** Sans `WHERE`, la commande touche toutes les lignes ; la table existe encore, mais elle est vide. À revoir : [Modifier les données](#modifier-les-donnees).

## L'essentiel

- Une base relationnelle range chaque sorte d'objet dans une table. Une information n'est écrite qu'une fois.
- La clé primaire identifie une ligne. La clé étrangère désigne une ligne d'une autre table.
- Le SGBD garde les données, gère les accès et refuse une clé étrangère qui ne désigne rien.
- SQL décrit ce qu'on veut : `SELECT` les colonnes, `FROM` la table, `JOIN … ON` pour recoller, `WHERE` pour filtrer.
- `INSERT`, `UPDATE` et `DELETE` changent le contenu. Les deux derniers demandent presque toujours un `WHERE`.
- Une jointure clé étrangère égale clé primaire rend autant de lignes que la table qui porte la clé étrangère :
  - $\boldsymbol{N_{\text{jointure}} = n}$
- Une table sans doublon est un ensemble : `UNION`, `INTERSECT` et `EXCEPT` sont l'union, l'intersection et la différence.
- Image mentale : la clé étrangère est une étiquette avec un numéro, la jointure va chercher la fiche qui porte ce numéro.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / SQL | Section |
|---|---|---|
| Découper un tableau | une table par sorte d'objet, une clé étrangère par lien | Un seul tableau, exercice 4 |
| Choisir et trier des lignes | `SELECT … FROM … WHERE … ORDER BY …` | Interroger une table |
| Retirer les doublons | `SELECT DISTINCT …` | Interroger une table |
| Tester une plage, une liste, un début de mot, une case vide | `BETWEEN`, `IN`, `LIKE`, `IS NULL` | Préciser une condition |
| Compter, additionner, faire une moyenne | `COUNT(*)`, `SUM(…)`, `AVG(…)` | Compter et additionner |
| Recoller deux tables | `JOIN B ON A.b_id = B.id` | La jointure |
| Contrôler une jointure | autant de lignes que la table qui porte la clé étrangère | Nombre de lignes |
| Réunir, croiser ou soustraire deux réponses | `UNION`, `INTERSECT`, `EXCEPT` entre deux requêtes de mêmes colonnes | Les ensembles |
| Simplifier une condition avec `NOT` | `NOT (a OR b)` devient `NOT a AND NOT b` | Les ensembles |
| Ajouter une ligne | `INSERT INTO … (colonnes) VALUES (…)` | Modifier les données |
| Modifier ou supprimer sans risque | tester le `WHERE` avec un `SELECT`, puis `UPDATE` ou `DELETE` | Piège n°3 |
| Supprimer une ligne citée ailleurs | d'abord les lignes qui la citent, ensuite la ligne | Exercice 5 |
| Suivre un lien de plus dans la même table | une copie de plus, avec `AS`, et une jointure de plus | Exercice 7 |
| Calculer un total par groupe (après le bac) | `GROUP BY`, puis `HAVING` pour filtrer les groupes | Pour aller plus loin |

# Ressources et liens

## Sources du cours

- [Équipe pédagogique bases de données, *Bases de données avancées : contraintes d'intégrité dans le modèle relationnel*, université Lyon 1, 2020](https://perso.liris.cnrs.fr/marc.plantevit/ENS/LIFBDW2/C2Intro_Contraintes.pdf) : preuve « Une ligne par intervention ».

## Vidéos et liens

- [Programme de numérique et sciences informatiques (NSI) de terminale : bases de données (Éduscol, PDF)](https://eduscol.education.gouv.fr/sites/default/files/document/spe247annexe1158933pdf-89502.pdf)
- [SQLite Fiddle : essayer du SQL dans le navigateur](https://sqlite.org/fiddle/)
- [Vidéos : modèle relationnel et SQL, NSI terminale (YouTube)](https://www.youtube.com/results?search_query=mod%C3%A8le+relationnel+SQL+NSI+terminale)
- [Documentation de PostgreSQL : contraintes, clés primaires et clés étrangères](https://docs.postgresql.fr/current/ddl-constraints.html)
- [Documentation de PostgreSQL : expressions de table, jointures et regroupements](https://docs.postgresql.fr/current/queries-table-expressions.html)
- [Documentation de PostgreSQL : combiner des requêtes avec UNION, INTERSECT et EXCEPT](https://docs.postgresql.fr/current/queries-union.html)
- [V. Berten, Graph DB (graph database) vs RDBMS (Smals Research, 2017)](https://www.smalsresearch.be/graph-db-vs-rdbms/)
- [Documentation de PostgreSQL : le langage SQL](https://www.postgresql.org/docs/current/sql.html)
