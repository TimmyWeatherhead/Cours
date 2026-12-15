---
id: Timmy-INF-BDD-BREL-001
titre: Bases relationnelles et SQL : tables, clés et jointures
niveau: debutant
classe: Terminale
tags: [terminale, NSI, base de données, SGBD, SQL, clé primaire, clé étrangère, jointure]
ordre: 1
resume: Une base relationnelle range les données dans des tables reliées par des clés. Le langage SQL les interroge, et la jointure recolle les tables au moment de la requête. C'est le point de départ avant les bases orientées graphe.
---

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · bases de données : modèle relationnel (relation, attribut, domaine, clé primaire, clé étrangère, schéma relationnel), système de gestion de bases de données, langage SQL (requêtes d'interrogation et de mise à jour)

> **Suite du chapitre** · [bases orientées graphe](bases-orientees-graphe.md) · [graphes de connaissance](graphes-de-connaissance.md)

# Ce que la notion représente

## Ranger les données dans des tables

Un atelier note chaque intervention de maintenance : quelle machine, quel technicien, combien d'heures. Dans un tableur, on recopierait le nom de la machine à chaque ligne. Une faute de frappe, et la même presse apparaîtrait sous deux noms.

Une **base de données relationnelle** évite ces doublons. Chaque sorte d'objet a sa **table** : une pour les machines, une pour les techniciens, une pour les interventions. Chaque ligne d'une table est un objet, chaque colonne un **attribut**.

Le logiciel qui garde ces tables, contrôle leur cohérence et répond aux questions est un **système de gestion de bases de données** (SGBD). PostgreSQL, MySQL, SQLite ou Oracle en sont des exemples.

::: facile
Un atelier note chaque réparation de machine.
Dans un tableur, on recopie souvent les mêmes noms.
Une **base de données** range chaque sorte d'objet dans une **table**.
Une table pour les machines, une table pour les techniciens.
Un logiciel garde ces tables et répond aux questions.
:::

## Les clés relient les tables

Chaque ligne porte un identifiant unique, la **clé primaire**. Dans la table Machine, c'est la colonne `id` : la presse est la machine n° 3, et aucune autre machine n'a ce numéro.

Une intervention ne recopie pas le nom de la machine. Elle note seulement son numéro, dans la colonne `machine_id` : c'est une **clé étrangère**. Le SGBD vérifie que ce numéro existe bien dans la table Machine. Cette règle s'appelle l'**intégrité référentielle**.

![Schéma de la base de maintenance : table Machine (id, nom, atelier), table Technicien (id, nom), table Intervention (id, machine_id, technicien_id, duree_h) ; les clés étrangères machine_id et technicien_id renvoient aux clés primaires id des deux autres tables](img/sql-schema.svg)

**Sur le schéma.**

- **En orange.** Les clés primaires `id` de chaque table.
- **En violet.** Les clés étrangères de la table Intervention, et les flèches vers les lignes qu'elles désignent.
- **Interprétation.** Pour connaître le nom de la machine d'une intervention, il faut suivre la flèche : c'est le travail de la jointure.

::: facile
Chaque ligne a un numéro unique : la **clé primaire**.
Une réparation note seulement le numéro de la machine.
Ce numéro s'appelle une **clé étrangère**.
Il relie la réparation à la bonne machine.
On suit ce lien pour retrouver le nom de la machine.
:::

## Le vocabulaire

| Terme | Définition | Exemple dans l'atelier |
|---|---|---|
| table (relation) | ensemble de lignes de même structure | la table Machine |
| attribut | colonne d'une table, avec son domaine de valeurs | `duree_h`, un nombre d'heures |
| clé primaire | attribut qui identifie chaque ligne de façon unique | `Machine.id` |
| clé étrangère | attribut qui contient la clé primaire d'une autre table | `Intervention.machine_id` |
| schéma relationnel | liste des tables, de leurs attributs et de leurs clés | le dessin ci-dessus |
| jointure | recollage de deux tables sur une égalité de clés | `Intervention JOIN Machine` |

# Le langage SQL

## Interroger une table

Une requête SQL dit **ce qu'on veut**, pas comment le chercher. Le SGBD choisit lui-même la méthode. Pour les interventions de plus d'une heure :

```sql
SELECT id, duree_h
FROM Intervention
WHERE duree_h > 1;
```

- **`SELECT`.** Les colonnes à afficher.
- **`FROM`.** La table où chercher.
- **`WHERE`.** La condition que chaque ligne doit remplir.

## Recoller deux tables : la jointure

Pour afficher le nom de la machine de chaque intervention, on recolle les deux tables. Chaque intervention est associée à la ligne de Machine dont l'`id` égale son `machine_id` :

```sql
SELECT Intervention.id, Machine.nom, Intervention.duree_h
FROM Intervention
JOIN Machine ON Intervention.machine_id = Machine.id;
```

Pour additionner les heures de chaque machine, on regroupe les lignes qui ont le même nom :

```sql
SELECT Machine.nom, SUM(Intervention.duree_h) AS heures
FROM Intervention
JOIN Machine ON Intervention.machine_id = Machine.id
GROUP BY Machine.nom;
```

## Modifier les données

SQL sert aussi à ajouter, modifier ou supprimer des lignes :

```sql
INSERT INTO Intervention (id, machine_id, technicien_id, duree_h)
VALUES (104, 2, 11, 1.0);

UPDATE Intervention SET duree_h = 2.5 WHERE id = 101;

DELETE FROM Intervention WHERE id = 103;
```

Le SGBD refuse un `INSERT` dont le `machine_id` n'existe pas dans la table Machine : c'est l'intégrité référentielle au travail.

# Exemple travaillé

**Combien d'heures de maintenance par machine ?** La base contient trois machines (1 Scie, 2 Tour, 3 Presse), deux techniciens (10 Alice, 11 Bilal) et quatre interventions :

| id | machine_id | technicien_id | duree_h |
|---|---|---|---|
| 100 | 2 | 10 | 3,5 |
| 101 | 3 | 11 | 2,0 |
| 102 | 3 | 10 | 1,5 |
| 103 | 1 | 11 | 0,5 |

**Étape 1, la jointure.** Chaque intervention reçoit le nom de sa machine : 100 → Tour, 101 → Presse, 102 → Presse, 103 → Scie.

**Étape 2, le regroupement.** On additionne par nom. La presse a deux interventions :

$$2{,}0 + 1{,}5 = 3{,}5 \text{ h}$$

Le tour en a une de 3,5 h, la scie une de 0,5 h.

**Étape 3, le résultat.** Presse 3,5 h, Scie 0,5 h, Tour 3,5 h. Le total vérifie la table de départ :

$$3{,}5 + 0{,}5 + 3{,}5 = 7{,}5 \text{ h}$$

Le programme suivant fait à la main ce que fait le SGBD : il parcourt les interventions, cherche la machine de chacune et additionne.

```python run
machines = {1: "Scie", 2: "Tour", 3: "Presse"}          # Machine.id -> nom
interventions = [(100, 2, 10, 3.5), (101, 3, 11, 2.0),
                 (102, 3, 10, 1.5), (103, 1, 11, 0.5)]  # id, machine_id, technicien_id, duree_h

heures = {}
for _id, machine_id, _technicien, duree in interventions:
    nom = machines[machine_id]                          # la jointure
    heures[nom] = heures.get(nom, 0) + duree           # GROUP BY + SUM
for nom in sorted(heures):
    print(nom, heures[nom], "h")
print("total :", sum(heures.values()), "h")
```

![Jointure de Intervention et Machine sur machine_id = id puis somme des durées par machine : Scie 0,5 h, Tour 3,5 h, Presse 3,5 h (2,0 + 1,5)](img/sql-jointure.svg)

**Sur le schéma.**

- **À gauche.** La table recollée de l'étape 1 : chaque intervention a le nom de sa machine.
- **À droite.** Le regroupement de l'étape 2 : une ligne par machine.
- **Interprétation.** La jointure ne stocke rien : elle recolle les tables au moment de la requête, à chaque requête.

# Pièges classiques

> **Piège classique** : oublier la condition `ON` d'une jointure. Sans elle, le SGBD associe chaque intervention à chaque machine : 4 × 3 = 12 lignes, dont 8 fausses.

> **Piège n°2** : recopier le nom de la machine dans la table Intervention « pour aller plus vite ». Le jour où la presse est renommée, il faut corriger toutes les lignes, et les oublis rendent la base incohérente.

> **Piège n°3** : mettre une condition sur une somme dans `WHERE`. `WHERE` filtre les lignes avant le regroupement ; pour filtrer les groupes (« machines de plus de 3 h »), on écrit `HAVING SUM(duree_h) > 3`.

# Exercices corrigés

## Exercice 1 — Les interventions d'Alice

Écrire la requête qui donne le nom des machines sur lesquelles Alice (technicien n° 10) est intervenue, avec la durée.

**Solution**

```sql
SELECT Machine.nom, Intervention.duree_h
FROM Intervention
JOIN Machine ON Intervention.machine_id = Machine.id
WHERE Intervention.technicien_id = 10;
```

Le résultat compte deux lignes : Tour 3,5 h et Presse 1,5 h.

## Exercice 2 — Deux jointures

Écrire la requête qui donne, pour chaque intervention, le nom du technicien et le nom de la machine. Combien de jointures faut-il ?

**Solution**

Il faut deux jointures, une par clé étrangère :

```sql
SELECT Technicien.nom, Machine.nom, Intervention.duree_h
FROM Intervention
JOIN Machine ON Intervention.machine_id = Machine.id
JOIN Technicien ON Intervention.technicien_id = Technicien.id;
```

Chaque question qui traverse une relation de plus ajoute une jointure.

## Exercice 3 — Les machines en aval (exercice pivot : flux de production)

On ajoute une table Flux(amont_id, aval_id) : la scie alimente le tour, le tour alimente la presse. On cherche toutes les machines en aval de la scie, à un, deux ou trois pas.

1. Écrire la requête pour les machines à deux pas.
2. Que faut-il ajouter pour trois pas ? Que se passe-t-il si on ne connaît pas le nombre de pas ?

**Solution**

1. On joint la table Flux à elle-même : le premier pas part de la scie, le second part de l'aval du premier.

```sql
SELECT f2.aval_id
FROM Flux AS f1
JOIN Flux AS f2 ON f2.amont_id = f1.aval_id
WHERE f1.amont_id = 1;
```

La requête rend la machine n° 3, la presse.

2. Pour trois pas, il faut une troisième copie `f3` et une jointure de plus. Si le nombre de pas est inconnu, SQL demande une requête récursive (`WITH RECURSIVE`), plus difficile à écrire et à faire tourner vite.

Une question de la forme « tout ce qui est relié, à n'importe quelle distance » est un parcours de graphe. C'est le point fort des [bases orientées graphe](bases-orientees-graphe.md).

```python run
flux = [(1, 2), (2, 3)]                  # (amont_id, aval_id) : scie -> tour -> presse
noms = {1: "Scie", 2: "Tour", 3: "Presse"}

aval, front, pas = set(), {1}, 0
while front:                             # une jointure de plus à chaque tour
    pas += 1
    front = {b for a, b in flux if a in front} - aval
    for m in sorted(front):
        print("pas", pas, ":", noms[m])
    aval |= front
```

# Ce qu'il faut retenir

- Une base relationnelle range chaque sorte d'objet dans une table ; chaque ligne a une clé primaire unique.
- Une clé étrangère désigne une ligne d'une autre table ; le SGBD vérifie qu'elle existe.
- SQL décrit ce qu'on veut : `SELECT` les colonnes, `FROM` les tables, `WHERE` la condition, `JOIN … ON` pour recoller.
- `GROUP BY` regroupe les lignes, `SUM`, `COUNT`, `AVG` calculent par groupe, `HAVING` filtre les groupes.
- Chaque relation traversée coûte une jointure : les questions « à n'importe quelle distance » sont difficiles en SQL.

# Récapitulatif / antisèche

| Ce que je veux faire | SQL | Section |
|---|---|---|
| Choisir des lignes | `SELECT … FROM … WHERE …` | Interroger une table |
| Recoller deux tables | `JOIN … ON a.cle = b.id` | La jointure |
| Totaliser par groupe | `GROUP BY` et `SUM` | Exemple travaillé |
| Filtrer des groupes | `HAVING` | Pièges classiques |
| Ajouter, modifier, supprimer | `INSERT`, `UPDATE`, `DELETE` | Modifier les données |
| Suivre des liens sur plusieurs pas | auto-jointure ou `WITH RECURSIVE` | Exercice 3 |

# Ressources et liens

- [Programme de numérique et sciences informatiques (NSI) de terminale : bases de données (Éduscol, PDF)](https://eduscol.education.gouv.fr/sites/default/files/document/spe247annexe1158933pdf-89502.pdf)
- [Vidéos : modèle relationnel et SQL, NSI terminale (YouTube)](https://www.youtube.com/results?search_query=mod%C3%A8le+relationnel+SQL+NSI+terminale)
- [Documentation de PostgreSQL : le langage SQL](https://www.postgresql.org/docs/current/sql.html)
- [V. Berten, Graph DB (graph database) vs RDBMS (Smals Research, 2017)](https://www.smalsresearch.be/graph-db-vs-rdbms/)
