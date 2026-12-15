---
id: Timmy-INF-BDD-JSQL-001
titre: Jointures SQL : interne, externes, auto-jointure et anti-jointure
niveau: intermediaire
classe: BAC+1
filiere: [BUT]
tags: [but-informatique, base de données, SQL, jointure, jointure externe, auto-jointure, anti-jointure, agrégat, NULL]
ordre: 1
resume: Une jointure recolle deux tables selon une condition. La jointure interne ne garde que les lignes qui se correspondent ; les jointures externes LEFT, RIGHT et FULL gardent aussi les lignes seules, complétées par NULL. Avec les tables machines_cnc et ordres_fabrication d'un atelier d'usinage, le cours traite aussi l'auto-jointure, l'anti-jointure, les agrégats et les pièges du NULL.
---

> **Vient de** · [bases relationnelles et SQL (Structured Query Language)](bases-relationnelles-sql.md) · [boucles en Python](../python/boucles-python.md) · **Sert à** · [bases orientées graphe](bases-orientees-graphe.md)
>
> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 1 « Concevoir et mettre en place une base de données à partir d'un cahier des charges client » ; « AC14.01 : Mettre à jour et interroger une base de données relationnelle (en requêtes directes ou à travers une application) » ; ressources R1.05 « Introduction aux bases de données et SQL » (semestre 1) et R2.06 « Exploitation d'une base de données » (semestre 2)

# Ce que la notion représente

## Deux tables qui ne se correspondent pas toujours

Le cours [bases relationnelles et SQL](bases-relationnelles-sql.md) a posé les tables, les clés primaires et étrangères, et la jointure simple `JOIN … ON`. Il supposait que chaque ligne trouvait son correspondant. Dans un vrai atelier, une machine neuve attend ses premiers ordres, et un ordre attend parfois sa machine.

Un atelier d'usinage suit ses machines à commande numérique par ordinateur (CNC) dans la table `machines_cnc`. Les ordres de fabrication sont dans la table `ordres_fabrication` : chaque ordre note la pièce, la quantité, la durée prévue et la machine choisie.

| id | nom | atelier |
|---|---|---|
| 1 | Tour T1 | A |
| 2 | Fraiseuse F1 | A |
| 3 | Centre C1 | B |
| 4 | Rectifieuse R1 | B |

| id | piece | machine_id | quantite | duree_h |
|---|---|---|---|---|
| 101 | Arbre | 1 | 40 | 6,0 |
| 102 | Bride | 2 | 25 | 4,5 |
| 103 | Carter | 3 | 10 | 8,0 |
| 104 | Axe | 1 | 60 | 9,0 |
| 105 | Support | NULL | 30 | 3,0 |

Deux lignes restent seules. La rectifieuse R1 n'a reçu aucun ordre. L'ordre 105 n'a pas encore de machine : sa colonne `machine_id` vaut `NULL` (valeur absente). C'est ainsi que SQL marque une valeur inconnue.

Le responsable d'atelier pose pourtant des questions qui les concernent. Quelle est la charge de chaque machine, y compris celles qui ne font rien ? Quels ordres attendent encore une machine ? Les **jointures externes** répondent à ces questions, là où la jointure simple perd les lignes seules.

::: facile
Un atelier a une liste de machines et une liste de travaux.
Chaque travail indique sa machine.
Une machine peut rester sans travail.
Un travail peut attendre encore sa machine.
Pour recoller les 2 listes, il faut choisir quoi faire de ces lignes seules.
:::

## Ce que fait une jointure, ligne par ligne

Une **jointure** associe chaque ligne d'une table à chaque ligne d'une autre table, puis garde les paires qui vérifient la **condition de jointure**. Ici, la condition est `o.machine_id = m.id` : un ordre va avec la machine dont il porte le numéro.

Les lettres `m` et `o` sont des **alias** : des noms courts donnés aux tables dans la requête, avec `AS`. Ils deviennent indispensables quand une table apparaît deux fois.

![Jointure de machines_cnc et ordres_fabrication sur o.machine_id = m.id : 4 paires, la machine 4 sans ordre, l'ordre 105 sans machine ; INNER JOIN 4 lignes, LEFT JOIN 5, RIGHT JOIN 5, FULL JOIN 6](img/jointures-correspondances.svg)

**Sur le schéma.**

- **Traits bleus.** Les 4 paires qui vérifient la condition : 101 et 104 avec le tour T1, 102 avec la fraiseuse F1, 103 avec le centre C1.
- **En orange.** La machine 4 : aucun ordre ne porte son numéro.
- **En violet.** L'ordre 105 : `NULL = 1` n'est jamais vrai, il ne se recolle à aucune machine.
- **Panneau 2.** Le nombre de lignes de chaque jointure : les paires, plus les lignes seules que la jointure garde.
- **Interprétation.** Le choix de la jointure décide des lignes seules qui restent dans le résultat.

::: facile
Une jointure forme des paires : un travail avec sa machine.
Ici, on trouve 4 paires.
1 machine reste seule, 1 travail aussi.
Chaque sorte de jointure garde ou jette ces lignes seules.
:::

## Le vocabulaire

| Terme | Définition | Exemple dans l'atelier |
|---|---|---|
| condition de jointure | test qui dit si deux lignes vont ensemble | `o.machine_id = m.id` |
| jointure interne | garde seulement les paires qui vérifient la condition | `INNER JOIN` : 4 lignes |
| jointure externe | garde aussi les lignes seules d'un côté, complétées par `NULL` | `LEFT JOIN` : 5 lignes |
| alias | nom court d'une table dans une requête | `machines_cnc AS m` |
| auto-jointure | jointure d'une table avec elle-même | deux machines du même atelier |
| anti-jointure | lignes d'une table sans correspondant dans l'autre | la rectifieuse R1, sans ordre |
| `NULL` | marque d'une valeur absente ou inconnue | `machine_id` de l'ordre 105 |

# Le langage SQL

## La jointure interne : INNER JOIN

La **jointure interne** ne garde que les paires qui vérifient la condition. Le mot `INNER` est facultatif : `JOIN` seul veut dire `INNER JOIN`.

```sql
SELECT o.id, o.piece, m.nom
FROM ordres_fabrication AS o
INNER JOIN machines_cnc AS m ON o.machine_id = m.id;
```

Le résultat compte 4 lignes : 101, 102, 103 et 104. La rectifieuse R1 et l'ordre 105 disparaissent, sans message d'erreur. Ce choix convient quand seules les paires complètes comptent : pour imprimer les fiches de travail des machines, un ordre sans machine n'a rien à faire sur une fiche.

## Les jointures externes : LEFT, RIGHT et FULL JOIN

Une **jointure externe** garde les paires, puis ajoute les lignes seules d'un côté. Les colonnes de l'autre table y valent `NULL`.

- **`LEFT JOIN`.** Garde toutes les lignes de la table de gauche, celle écrite avant `JOIN`.
- **`RIGHT JOIN`.** Garde toutes les lignes de la table de droite, celle écrite après `JOIN`.
- **`FULL JOIN`.** Garde toutes les lignes des deux tables.

Pour voir toutes les machines, même sans ordre, la table `machines_cnc` se place à gauche :

```sql
SELECT m.nom, o.id, o.piece
FROM machines_cnc AS m
LEFT JOIN ordres_fabrication AS o ON o.machine_id = m.id;
```

Le résultat compte 5 lignes : les 4 paires, plus la ligne `Rectifieuse R1 | NULL | NULL`. Un `RIGHT JOIN` avec les tables dans le même ordre garderait l'ordre 105 à la place. Un `FULL JOIN` garde les deux lignes seules : 6 lignes.

Un `RIGHT JOIN` se récrit toujours en `LEFT JOIN` en échangeant les deux tables. On peut donc n'écrire que des `LEFT JOIN` et lire toutes les requêtes dans le même sens. PostgreSQL accepte les trois. SQLite accepte `RIGHT JOIN` et `FULL JOIN` depuis sa version 3.39.0, publiée le 25 juin 2022.

Le nombre de lignes se prévoit. Notons $p$ le nombre de paires, $g$ le nombre de lignes seules à gauche et $d$ le nombre de lignes seules à droite :

$$N_{\text{FULL}} = p + g + d$$

Ici $p = 4$, $g = 1$ et $d = 1$, donc $N_{\text{FULL}} = 4 + 1 + 1 = 6$ lignes. Une jointure interne donne $p$ lignes, un `LEFT JOIN` en donne $p + g$.

On contrôle ce résultat par un autre chemin. Les paires sont comptées à la fois dans le `LEFT JOIN` et dans le `RIGHT JOIN` : on les retire une fois.

$$N_{\text{FULL}} = (p + g) + (p + d) - p = 5 + 5 - 4 = 6$$

::: facile
La jointure interne garde seulement les paires.
La jointure gauche garde aussi les machines seules.
La jointure droite garde aussi les travaux seuls.
La jointure complète garde tout.
Une case sans valeur reste vide.
:::

## Les conditions de jointure : ON, USING et les comparaisons

La condition se place après `ON`. Elle peut contenir plusieurs tests reliés par `AND`, et pas seulement une égalité de clés. Une jointure dont la condition compare avec `<`, `>` ou `BETWEEN` s'appelle une **non-équijointure**.

- **`ON`.** La forme générale : `ON o.machine_id = m.id AND o.quantite >= 30`.
- **`USING (col)`.** Un raccourci quand la colonne porte le même nom dans les deux tables. Ici, elle s'appelle `id` d'un côté et `machine_id` de l'autre : `USING` ne convient pas.
- **`NATURAL JOIN`.** Joint sur toutes les colonnes de même nom. À éviter : nos deux tables ont chacune une colonne `id`, et `NATURAL JOIN` comparerait le numéro de la machine à celui de l'ordre. Les numéros 1 à 4 ne croisent jamais 101 à 105 : le résultat serait vide.

Dans une jointure interne, un test placé dans `ON` ou dans `WHERE` donne le même résultat. Dans une jointure externe, non : le piège classique de ce cours le montre.

## La jointure d'une table sur elle-même

Une **auto-jointure** joint une table avec une deuxième copie d'elle-même. Les deux copies reçoivent deux alias différents, `m1` et `m2`. Le chef d'atelier veut former des binômes de secours : deux machines du même atelier se remplacent en cas de panne.

```sql
SELECT m1.nom, m2.nom, m1.atelier
FROM machines_cnc AS m1
JOIN machines_cnc AS m2
  ON m1.atelier = m2.atelier AND m1.id < m2.id;
```

La condition `m1.id < m2.id` écarte la paire d'une machine avec elle-même. Elle ne garde aussi qu'un seul sens de chaque binôme. On obtient 2 binômes : (Tour T1, Fraiseuse F1) dans l'atelier A et (Centre C1, Rectifieuse R1) dans l'atelier B. L'exercice 4 compte les binômes d'un atelier plus grand.

## L'anti-jointure : ce qui n'a pas de correspondant

Une **anti-jointure** cherche les lignes d'une table qui n'ont aucun correspondant dans l'autre. Elle répond à « quelles machines n'ont aucun ordre ? ». Deux écritures sont sûres.

```sql
SELECT m.nom
FROM machines_cnc AS m
LEFT JOIN ordres_fabrication AS o ON o.machine_id = m.id
WHERE o.id IS NULL;

SELECT m.nom
FROM machines_cnc AS m
WHERE NOT EXISTS (
  SELECT 1 FROM ordres_fabrication AS o WHERE o.machine_id = m.id
);
```

La première garde les lignes seules du `LEFT JOIN` : ce sont celles où `o.id`, clé primaire, vaut `NULL`. La seconde contient une **sous-requête**, une requête écrite entre parenthèses à l'intérieur d'une autre. Elle demande qu'il n'existe aucun ordre pour la machine.

Les deux rendent `Rectifieuse R1`. On teste `IS NULL`, jamais `= NULL` : une comparaison avec `NULL` ne vaut jamais vrai.

La troisième écriture qui vient à l'esprit, `NOT IN`, est un piège dès qu'une colonne contient `NULL` : le piège n°2 l'explique.

## Jointures et agrégats

Une jointure suivie de `GROUP BY` calcule un total par groupe, comme dans le cours [bases relationnelles et SQL](bases-relationnelles-sql.md). Avec un `LEFT JOIN`, deux détails changent le résultat pour les lignes seules.

- **`COUNT(o.id)` et non `COUNT(*)`.** `COUNT(*)` compte les lignes, même la ligne complétée par `NULL` : il donnerait 1 ordre à la rectifieuse. `COUNT(o.id)` ne compte que les valeurs non `NULL` : il donne 0.
- **`COALESCE(SUM(o.duree_h), 0)`.** `SUM` d'un groupe sans aucune valeur rend `NULL`, pas 0. `COALESCE(x, 0)` remplace un `NULL` par 0.

Un dernier piège vient de la multiplication des lignes. Si l'on joint à une machine ses ordres **et** ses interventions de maintenance, chaque ordre est répété autant de fois qu'il y a d'interventions. Une somme des durées devient alors fausse : on calcule chaque total dans une sous-requête, puis on joint les totaux.

> **À retenir** : une jointure interne perd les lignes sans correspondant ; une jointure externe les garde, complétées par `NULL`. Le nombre de lignes se prévoit avec $p + g + d$, et chaque `NULL` se teste avec `IS NULL`.

# Exemple travaillé

**Quelle est la charge prévue de chaque machine, y compris celles qui ne font rien ?** On reprend les deux tables du début du cours.

**Étape 1, le choix de la jointure.** Toutes les machines doivent apparaître : `machines_cnc` va à gauche d'un `LEFT JOIN`. Une jointure interne ferait disparaître la rectifieuse R1.

```sql
SELECT m.nom,
       COUNT(o.id) AS nb_ordres,
       COALESCE(SUM(o.duree_h), 0) AS charge_h
FROM machines_cnc AS m
LEFT JOIN ordres_fabrication AS o ON o.machine_id = m.id
GROUP BY m.id, m.nom
ORDER BY m.nom;
```

**Étape 2, les lignes de la jointure.** Le `LEFT JOIN` donne $p + g = 4 + 1 = 5$ lignes : les 4 paires, plus `Rectifieuse R1` complétée par `NULL`.

**Étape 3, le regroupement.** Notons $C_{T1}$ la charge du tour T1 et $t_{101}$, $t_{104}$ les durées de ses deux ordres, de 6,0 h et 9,0 h :

$$C_{T1} = t_{101} + t_{104} = 6{,}0 + 9{,}0 = 15{,}0 \text{ h}$$

La fraiseuse F1 a un ordre de 4,5 h et le centre C1 un ordre de 8,0 h. La rectifieuse R1 n'a que sa ligne `NULL` : `COUNT(o.id)` vaut 0 et `COALESCE` change le `NULL` de la somme en 0.

**Étape 4, le résultat et sa vérification.** La requête rend une ligne par machine, et les lignes sont rangées par nom :

| nom | nb_ordres | charge_h |
|---|---|---|
| Centre C1 | 1 | 8,0 |
| Fraiseuse F1 | 1 | 4,5 |
| Rectifieuse R1 | 0 | 0 |
| Tour T1 | 2 | 15,0 |

La somme $C$ des charges des quatre machines vaut :

$$C = C_{T1} + C_{F1} + C_{C1} + C_{R1} = 15{,}0 + 4{,}5 + 8{,}0 + 0 = 27{,}5 \text{ h}$$

L'ordre 105, sans machine, n'entre dans aucune charge. Avec sa durée $t_{105} = 3{,}0$ h, on retrouve bien le total $T$ de la table des ordres :

$$T = C + t_{105} = 27{,}5 + 3{,}0 = 30{,}5 \text{ h}$$

Le programme suivant fait à la main ce que fait le SGBD (système de gestion de bases de données). `None` y joue le rôle de `NULL`.

```python run
from collections import namedtuple

Order = namedtuple("Order", "id piece machine_id quantity duration_h")
MACHINES = [(1, "Tour T1", "A"), (2, "Fraiseuse F1", "A"),
            (3, "Centre C1", "B"), (4, "Rectifieuse R1", "B")]
ORDERS = [Order(101, "Arbre", 1, 40, 6.0), Order(102, "Bride", 2, 25, 4.5),
          Order(103, "Carter", 3, 10, 8.0), Order(104, "Axe", 1, 60, 9.0),
          Order(105, "Support", None, 30, 3.0)]  # None plays the role of NULL


def french(hours):
    """Hours with one decimal and a decimal comma, as in the text."""
    return f"{hours:.1f}".replace(".", ",")


# LEFT JOIN: every machine, with its orders or with one row of None.
joined = []
for machine_id, name, _workshop in MACHINES:
    matches = [order for order in ORDERS if order.machine_id == machine_id]
    if matches:
        joined.extend((name, order) for order in matches)
    else:
        joined.append((name, None))
print("lignes du LEFT JOIN :", len(joined))

# GROUP BY m.nom: COUNT(o.id) and COALESCE(SUM(o.duree_h), 0)
order_count = {}
load_h = {}
for name, order in joined:
    counted = 0 if order is None else 1          # COUNT(o.id) skips NULL
    duration_h = 0.0 if order is None else order.duration_h  # COALESCE
    order_count[name] = order_count.get(name, 0) + counted
    load_h[name] = load_h.get(name, 0.0) + duration_h
for name in sorted(load_h):
    print(f"{name} : {order_count[name]} ordre(s), {french(load_h[name])} h")

total_h = sum(load_h.values())                   # C
unassigned_h = sum(order.duration_h for order in ORDERS
                   if order.machine_id is None)  # t_105
print(f"total des machines : C = {french(total_h)} h")
print(f"avec l'ordre sans machine : T = {french(total_h + unassigned_h)} h")
```

# Pièges classiques

> **Piège classique** : filtrer la table de droite dans `WHERE` après un `LEFT JOIN`. Avec `WHERE o.quantite >= 30`, les lignes complétées par `NULL` disparaissent, car `NULL >= 30` n'est pas vrai : le `LEFT JOIN` redevient une jointure interne. Il ne reste que 2 lignes au lieu de 5. Le test va dans `ON` (exercice 3).

> **Piège n°2** : écrire l'anti-jointure avec `NOT IN`. La requête `WHERE m.id NOT IN (SELECT machine_id FROM ordres_fabrication)` ne rend aucune ligne, pas même la rectifieuse R1. La liste contient le `NULL` de l'ordre 105, et `4 <> NULL` n'est pas vrai : `NOT IN` ne vaut jamais vrai. On écrit `NOT EXISTS` ou `LEFT JOIN … IS NULL`.

> **Piège n°3** : compter avec `COUNT(*)` après un `LEFT JOIN`. La ligne complétée par `NULL` compte pour une ligne : la rectifieuse R1 aurait 1 ordre au lieu de 0. On compte une colonne de la table de droite, de préférence sa clé : `COUNT(o.id)`.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les ordres et leur machine

On veut la liste des ordres de fabrication avec le nom de leur machine.

1. Combien de lignes rend `ordres_fabrication AS o INNER JOIN machines_cnc AS m ON o.machine_id = m.id` ? Quel ordre manque ?
2. Écrivez une requête qui garde tous les ordres, et donnez son nombre de lignes.

**Solution.**

1. La jointure interne rend 4 lignes ; l'ordre 105 manque, car il n'a pas de machine.
2. On garde la table des ordres à gauche d'un `LEFT JOIN` :

```sql
SELECT o.id, o.piece, m.nom
FROM ordres_fabrication AS o
LEFT JOIN machines_cnc AS m ON o.machine_id = m.id;
```

Elle rend 5 lignes ; l'ordre 105 y figure avec `m.nom` à `NULL`.

::: demonstration

**Données.** 5 ordres, de 101 à 105 ; 4 machines ; condition `o.machine_id = m.id`. L'ordre 105 a `machine_id` à `NULL`.

**On cherche.** Le nombre de lignes $N_I$ de la jointure interne, puis le nombre $N_L$ du `LEFT JOIN` dont la table de gauche est `ordres_fabrication`.

**Raisonnement.** Raisonnement par disjonction de cas : chaque ordre a soit une machine existante, soit `machine_id` à `NULL` ; ces deux cas couvrent les 5 ordres.

**Étape 1, les paires.** Chaque machine a une clé primaire unique : un ordre forme donc au plus une paire.

:::: calcul Nombre de lignes
- [3] Cas 1, `machine_id` connu : les ordres 101, 102, 103 et 104 portent les numéros 1, 2, 3 et 1, qui existent tous dans `machines_cnc`.
- [4] La clé primaire `m.id` est unique : chacun de ces ordres trouve exactement une machine, donc une seule paire.
- [3] Cas 2, `machine_id` à `NULL` : l'ordre 105. La comparaison `NULL = m.id` n'est vraie pour aucune machine.
- [2] Paires : $p = 4$ ; ordres seuls, à gauche : $g = 1$.
- [3] La jointure interne ne garde que les paires : $N_I = p = 4$.
- [4] Le `LEFT JOIN` ajoute chaque ligne seule de gauche, une fois : $N_L = p + g$.
- [1] Résultat : $N_I = 4$ lignes et $N_L = 4 + 1 = 5$ lignes.

::::

**Étape 2, le sens de la jointure.** La table de gauche est `ordres_fabrication` : c'est elle que le `LEFT JOIN` garde en entier. La rectifieuse R1, seule à droite, n'apparaît pas.

**Conclusion.** La jointure interne rend 4 lignes, sans l'ordre 105 ; le `LEFT JOIN` depuis les ordres en rend 5, dont l'ordre 105 sans nom de machine.

:::

```python run
MACHINES = {1: "Tour T1", 2: "Fraiseuse F1",
            3: "Centre C1", 4: "Rectifieuse R1"}
ORDERS = [(101, "Arbre", 1), (102, "Bride", 2), (103, "Carter", 3),
          (104, "Axe", 1), (105, "Support", None)]

inner = [(order_id, piece, MACHINES[machine_id])
         for order_id, piece, machine_id in ORDERS if machine_id in MACHINES]
left = [(order_id, piece, MACHINES.get(machine_id))
        for order_id, piece, machine_id in ORDERS]
print("INNER JOIN :", len(inner), "lignes")
print("LEFT JOIN :", len(left), "lignes")
missing = [row[0] for row in left if row[2] is None]
print("ordre sans machine :", missing)
```

## Exercice 2 — Les machines sans ordre

Le planificateur cherche les machines qui n'ont reçu aucun ordre.

1. Écrivez cette anti-jointure avec `LEFT JOIN … IS NULL`.
2. Un collègue écrit `SELECT nom FROM machines_cnc WHERE id NOT IN (SELECT machine_id FROM ordres_fabrication);`. Combien de lignes obtient-il ? Pourquoi ?

**Solution.**

1. On garde les lignes seules du `LEFT JOIN` :

```sql
SELECT m.nom
FROM machines_cnc AS m
LEFT JOIN ordres_fabrication AS o ON o.machine_id = m.id
WHERE o.id IS NULL;
```

La requête rend une ligne : `Rectifieuse R1`.

2. La requête du collègue ne rend aucune ligne. La sous-requête contient le `NULL` de l'ordre 105. Dès lors, SQL ne peut affirmer d'aucune machine qu'elle est absente de la liste.

::: demonstration

**Données.** Liste des `machine_id` : $(1, 2, 3, 1, \text{NULL})$. Machines : $1, 2, 3, 4$. En SQL, une comparaison avec `NULL` vaut « inconnu » ; `WHERE` ne garde que les lignes où la condition vaut vrai.

**On cherche.** Le nombre de lignes rendues par `NOT IN`.

**Raisonnement.** Raisonnement par disjonction de cas : soit l'identifiant de la machine figure dans la liste, soit il n'y figure pas.

**Étape 1, la règle de `NOT IN`.** D'après la documentation de PostgreSQL, `x NOT IN (v1, …, vn)` se calcule comme `x <> v1 AND … AND x <> vn`, avec les règles habituelles de SQL pour `NULL`. Elle ne vaut donc vrai que si chacune de ces comparaisons vaut vrai.

:::: calcul Valeur de NOT IN pour chaque machine
- [3] Cas 1, machines 1, 2 et 3 : leur identifiant est dans la liste ; par exemple $1 = 1$ est vrai, donc `1 NOT IN (…)` est faux.
- [3] Cas 2, machine 4 : $4 \neq 1$, $4 \neq 2$, $4 \neq 3$ sont vrais, mais `4 <> NULL` vaut « inconnu ».
- [4] Un `AND` qui contient « inconnu » et aucun « faux » vaut « inconnu » : `4 NOT IN (…)` vaut « inconnu », pas vrai.
- [2] Aucune machine n'obtient la valeur vrai.
- [1] Résultat : la requête `NOT IN` rend $0$ ligne.

::::

**Étape 2, l'anti-jointure sûre.** Le `LEFT JOIN` donne $p + g = 4 + 1 = 5$ lignes. Une seule a `o.id` à `NULL`, celle de la rectifieuse R1 ; or `o.id` est la clé primaire des ordres, jamais `NULL` dans une vraie paire.

**Conclusion.** La requête `NOT IN` rend 0 ligne à cause du `NULL` de l'ordre 105 ; l'anti-jointure `LEFT JOIN … IS NULL` rend 1 ligne, `Rectifieuse R1`.

:::

```python run
MACHINE_IDS = [1, 2, 3, 4]
# order id -> machine_id ; None plays the role of NULL
ORDERS = {101: 1, 102: 2, 103: 3, 104: 1, 105: None}
ORDER_MACHINE_IDS = list(ORDERS.values())


def sql_not_equal(left, right):
    """Comparison <> of SQL: None means unknown."""
    if left is None or right is None:
        return None
    return left != right


def sql_not_in(value, values):
    """x NOT IN (...) = AND of the x <> v, with three-valued logic."""
    results = [sql_not_equal(value, v) for v in values]
    if False in results:
        return False
    if None in results:
        return None
    return True


not_in_rows = [m for m in MACHINE_IDS
               if sql_not_in(m, ORDER_MACHINE_IDS) is True]
anti_join_rows = [m for m in MACHINE_IDS if m not in ORDER_MACHINE_IDS]
null_orders = [order_id for order_id, machine_id in ORDERS.items()
               if machine_id is None]
print("ordre dont machine_id est NULL :", null_orders)
print("NOT IN :", len(not_in_rows), "ligne(s)")
print("anti-jointure :", len(anti_join_rows), "ligne(s), machine",
      anti_join_rows)
```

## Exercice 3 — Garder toutes les machines, avec leurs gros ordres

On veut chaque machine avec ses ordres d'au moins 30 pièces, sans perdre les machines qui n'en ont pas.

1. Combien de lignes rend la requête avec le test dans `WHERE` ?
2. Récrivez-la avec le test dans `ON` et donnez son nombre de lignes.

```sql
SELECT m.nom, o.id, o.quantite
FROM machines_cnc AS m
LEFT JOIN ordres_fabrication AS o ON o.machine_id = m.id
WHERE o.quantite >= 30;
```

**Solution.**

1. Avec le test dans `WHERE`, la requête rend 2 lignes : le tour T1 avec les ordres 101 (40 pièces) et 104 (60 pièces).
2. Avec le test dans `ON`, elle rend 5 lignes : les 2 paires du tour T1, puis la fraiseuse F1, le centre C1 et la rectifieuse R1, chacun avec `NULL`.

```sql
SELECT m.nom, o.id, o.quantite
FROM machines_cnc AS m
LEFT JOIN ordres_fabrication AS o
  ON o.machine_id = m.id AND o.quantite >= 30;
```

::: demonstration

**Données.** Quantités des ordres affectés : 101 : 40 ; 102 : 25 ; 103 : 10 ; 104 : 60. Seuil : 30 pièces. 4 machines.

**On cherche.** Le nombre de lignes $N_W$ avec le test dans `WHERE`, puis $N_O$ avec le test dans `ON`.

**Raisonnement.** Démonstration directe : on applique l'ordre d'évaluation de SQL, décrit dans la documentation de PostgreSQL : la clause `FROM`, jointures comprises, d'abord, puis le filtre `WHERE`.

**Étape 1, test dans `WHERE`.** Le `LEFT JOIN` est calculé d'abord, puis `WHERE` filtre ses lignes.

:::: calcul Lignes avec le test dans WHERE
- [3] Le `LEFT JOIN` sans test donne $p + g = 4 + 1 = 5$ lignes.
- [3] On garde les lignes où `o.quantite >= 30` est vrai : $40 \geq 30$ et $60 \geq 30$.
- [4] Les ordres 102 et 103 échouent : $25 < 30$ et $10 < 30$.
- [4] La ligne de la rectifieuse R1 a `o.quantite` à `NULL` : `NULL >= 30` vaut « inconnu », et `WHERE` l'écarte.
- [1] Résultat : $N_W = 2$ lignes.

::::

**Étape 2, test dans `ON`.** Le test fait alors partie de la condition de jointure : il choisit les paires, puis le `LEFT JOIN` rajoute chaque machine restée seule.

:::: calcul Lignes avec le test dans ON
- [3] Paires qui vérifient les deux tests : (T1, 101) et (T1, 104), donc $p' = 2$.
- [3] Machines sans paire : F1, C1 et R1, donc $g' = 3$.
- [4] Le `LEFT JOIN` ajoute ces 3 machines une fois chacune, complétées par `NULL`.
- [1] Résultat : $N_O = p' + g' = 2 + 3 = 5$ lignes.

::::

**Conclusion.** Le test dans `WHERE` rend 2 lignes et perd trois machines ; le test dans `ON` rend 5 lignes et garde les 4 machines.

:::

```python run
THRESHOLD = 30
MACHINES = [(1, "Tour T1"), (2, "Fraiseuse F1"),
            (3, "Centre C1"), (4, "Rectifieuse R1")]
# id, machine_id, quantite ; None plays the role of NULL
ORDERS = [(101, 1, 40), (102, 2, 25), (103, 3, 10),
          (104, 1, 60), (105, None, 30)]


def left_join(extra_test):
    """LEFT JOIN ... ON o.machine_id = m.id AND extra_test(quantity)."""
    rows = []
    for machine_id, name in MACHINES:
        matches = [(order_id, quantity)
                   for order_id, order_machine, quantity in ORDERS
                   if order_machine == machine_id and extra_test(quantity)]
        rows.extend((name, order_id, quantity)
                    for order_id, quantity in matches)
        if not matches:
            rows.append((name, None, None))
    return rows


def no_test(_quantity):
    return True


def big_order(quantity):
    return quantity >= THRESHOLD


# Test in WHERE: applied after the join; NULL >= 30 is not true.
in_where = [row for row in left_join(no_test)
            if row[2] is not None and big_order(row[2])]
in_on = left_join(big_order)                     # test in ON
print("test dans WHERE :", len(in_where), "lignes")
print("test dans ON :", len(in_on), "lignes")
for row in in_on:
    print(row)
```

## Exercice 4 — Les binômes de secours (exercice pivot : organisation de l'atelier)

L'atelier A reçoit deux machines de plus : il compte maintenant $k = 4$ machines, l'atelier B en garde 2. Le chef d'atelier veut tous les binômes de secours : deux machines différentes du même atelier, chaque binôme écrit une seule fois.

1. Combien de binômes rend l'auto-jointure du cours, avec `m1.id < m2.id` ?
2. Combien de lignes rendrait-elle avec `m1.id <> m2.id`, puis sans aucun test sur les `id` ?

**Solution.**

1. L'auto-jointure rend 7 binômes : 6 dans l'atelier A et 1 dans l'atelier B.
2. Avec `<>`, chaque binôme apparaît dans les deux sens : 14 lignes. Sans test sur les `id`, s'ajoutent les 6 paires d'une machine avec elle-même : 20 lignes.

::: demonstration

**Données.** Atelier A : $k_A = 4$ machines ; atelier B : $k_B = 2$ machines. Condition commune : `m1.atelier = m2.atelier`.

**On cherche.** Le nombre de lignes $N_<$, $N_{\neq}$ et $N$ pour les trois conditions sur les `id`.

**Raisonnement.** Démonstration directe : on dénombre les paires ordonnées d'un atelier, puis on retire celles que chaque condition écarte.

**Étape 1, un atelier de $k$ machines.** Les paires ordonnées $(m_1, m_2)$ prises dans un atelier de $k$ machines sont au nombre de $k \times k = k^2$.

:::: calcul Nombre de lignes pour un atelier de k machines
- [3] Sans test sur les `id` : toutes les paires ordonnées, soit $k^2$.
- [4] Parmi elles, $k$ paires associent une machine à elle-même : $(m, m)$.
- [3] Avec `m1.id <> m2.id` : on retire ces $k$ paires, il reste $k^2 - k = k(k - 1)$.
- [4] Chaque binôme $\{a, b\}$ apparaît alors deux fois : $(a, b)$ et $(b, a)$, et un seul des deux vérifie $a < b$.
- [3] Avec `m1.id < m2.id` : on garde la moitié, soit $\dfrac{k(k - 1)}{2}$.
- [2] Atelier A, $k = 4$ : $16$, $12$ et $\dfrac{4 \times 3}{2} = 6$ ; atelier B, $k = 2$ : $4$, $2$ et $\dfrac{2 \times 1}{2} = 1$.
- [1] Résultat : $N_< = 6 + 1 = 7$, $N_{\neq} = 12 + 2 = 14$ et $N = 16 + 4 = 20$ lignes.

::::

**Étape 2, lien avec les graphes.** Le nombre $\dfrac{k(k - 1)}{2}$ est celui des arêtes d'un [graphe complet](../../mathematiques/fil-6-graphes-reseaux/graphes-modeles-relations.md) à $k$ sommets : chaque binôme relie deux machines.

**Étape 3, contrôle sur l'atelier de départ.** Avec 2 machines par atelier, la formule donne $\dfrac{2 \times 1}{2} = 1$ binôme par atelier, donc 2 binômes : c'est le résultat de la section sur l'auto-jointure.

**Conclusion.** L'auto-jointure avec `m1.id < m2.id` rend 7 binômes ; avec `<>`, 14 lignes ; sans test sur les `id`, 20 lignes.

:::

```python run
from itertools import combinations

WORKSHOP_SIZES = {"A": 4, "B": 2}
machines = []
next_id = 1
for workshop, size in WORKSHOP_SIZES.items():
    for _ in range(size):
        machines.append((next_id, workshop))
        next_id += 1

same_workshop = [(m1, m2) for m1 in machines for m2 in machines
                 if m1[1] == m2[1]]
strict = [(m1, m2) for m1, m2 in same_workshop if m1[0] < m2[0]]
different = [(m1, m2) for m1, m2 in same_workshop if m1[0] != m2[0]]
print("m1.id < m2.id :", len(strict), "binômes")
print("m1.id <> m2.id :", len(different), "lignes")
print("sans test sur les id :", len(same_workshop), "lignes")
check = sum(len(list(combinations(range(size), 2)))
            for size in WORKSHOP_SIZES.values())
print("contrôle par les combinaisons :", check)
```

# Ce qu'il faut retenir

- Une jointure forme les paires de lignes qui vérifient la condition placée après `ON`.
- `INNER JOIN` garde seulement les paires ; `LEFT`, `RIGHT` et `FULL JOIN` gardent aussi les lignes seules d'un côté ou des deux, complétées par `NULL`.
- Le nombre de lignes se prévoit : $p$ pour une jointure interne, $p + g$ pour `LEFT JOIN`, $p + g + d$ pour `FULL JOIN`.
- Une auto-jointure donne deux alias à la même table ; `m1.id < m2.id` garde chaque binôme une seule fois.
- Une anti-jointure s'écrit `LEFT JOIN … WHERE o.id IS NULL` ou `NOT EXISTS`, jamais `NOT IN` sur une colonne qui peut valoir `NULL`.
- Après un `LEFT JOIN`, un filtre sur la table de droite va dans `ON`, on compte avec `COUNT(o.id)` et on écrit `COALESCE(SUM(…), 0)`.

# Récapitulatif / antisèche

| Ce que je veux faire | SQL | Section |
|---|---|---|
| Garder seulement les paires | `INNER JOIN … ON …` | La jointure interne |
| Garder toutes les lignes de gauche | `LEFT JOIN … ON …` | Les jointures externes |
| Garder toutes les lignes des deux tables | `FULL JOIN … ON …` | Les jointures externes |
| Comparer deux lignes d'une même table | `JOIN t AS t2 ON … AND t1.id < t2.id` | La jointure d'une table sur elle-même |
| Trouver les lignes sans correspondant | `LEFT JOIN … WHERE o.id IS NULL` ou `NOT EXISTS` | L'anti-jointure |
| Filtrer la droite sans perdre la gauche | test dans `ON`, pas dans `WHERE` | Exercice 3 |
| Compter et sommer après un `LEFT JOIN` | `COUNT(o.id)`, `COALESCE(SUM(…), 0)` | Jointures et agrégats |
| Tester une valeur absente | `IS NULL`, jamais `= NULL` | L'anti-jointure |

# Ressources et liens

- [Arrêté du 8 août 2023, programme national du BUT Informatique (Légifrance)](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000047989144)
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)
- [Documentation de PostgreSQL : tables jointes (Joined Tables)](https://www.postgresql.org/docs/current/queries-table-expressions.html)
- [Documentation de PostgreSQL : expressions de sous-requêtes, EXISTS et NOT IN](https://www.postgresql.org/docs/current/functions-subquery.html)
- [Documentation de SQLite : la commande SELECT et ses jointures](https://www.sqlite.org/lang_select.html)
- [Notes de version de SQLite 3.39.0 (2022) : RIGHT et FULL OUTER JOIN](https://www.sqlite.org/releaselog/3_39_0.html)
- [Vidéos : jointures SQL, LEFT JOIN et jointures externes (YouTube)](https://www.youtube.com/results?search_query=jointures+SQL+LEFT+JOIN+jointure+externe)
