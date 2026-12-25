---
id: Timmy-INF-BDD-JSQL-001
titre: Jointures SQL : interne, externes, auto-jointure et anti-jointure
niveau: intermediaire
classe: BAC+1
filiere: [BUT]
tags: [but-informatique, base de données, SQL, jointure, jointure externe, auto-jointure, anti-jointure, agrégat, NULL]
metiers: [Automatisme, Développement avec l'IA]
ordre: 1
resume: Une école a la liste de ses élèves et celle de ses casiers. Qui a quel casier ? Quels élèves n'en ont pas, quels casiers sont libres ? Ce cours apprend à recoller deux listes sans perdre les lignes restées seules, à prévoir le nombre de lignes de la réponse et à éviter les totaux faux.
---

> **Fil rouge Bases de données** · **Vient de** : [bases relationnelles et langage de requêtes](bases-relationnelles-sql.md), [boucles en Python](../python/boucles-python.md) · **Sert à** : [regrouper et comparer en langage de requêtes](sql-groupes-fenetres-vues.md), [algèbre relationnelle](algebre-relationnelle.md), [bases orientées graphe](bases-orientees-graphe.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 1 « Concevoir et mettre en place une base de données à partir d'un cahier des charges client » ; « AC14.01 : Mettre à jour et interroger une base de données relationnelle (en requêtes directes ou à travers une application) » ; ressources R1.05 « Introduction aux bases de données et SQL » (semestre 1) et R2.06 « Exploitation d'une base de données » (semestre 2)

**À la fin de ce cours, vous saurez :**

- choisir la jointure selon les lignes seules à garder, et prévoir le nombre de lignes (exercices 1 et 2) ;
- trouver ce qui manque, sans tomber dans le piège du `NULL` (exercice 3) ;
- placer un test au bon endroit (exercice 4) ;
- additionner après une jointure sans gonfler le total (exercice 5) ;
- comparer les lignes d'une même table (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Le langage SQL](#le-langage-sql), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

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

Deux lignes restent seules. La rectifieuse R1 n'a reçu aucun ordre. L'ordre 105 n'a pas encore de machine : sa colonne `machine_id` vaut `NULL` (valeur absente). C'est ainsi que SQL (Structured Query Language, langage de requêtes) marque une valeur inconnue.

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

::: facile
Paire : 2 lignes qui vont ensemble.
Ligne seule : une ligne sans partenaire.
`NULL` : une case vide.
:::

# Le langage SQL

## La jointure interne : INNER JOIN

La **jointure interne** ne garde que les paires qui vérifient la condition. Le mot `INNER` est facultatif : `JOIN` seul veut dire `INNER JOIN`.

```sql
SELECT o.id, o.piece, m.nom
FROM ordres_fabrication AS o
INNER JOIN machines_cnc AS m ON o.machine_id = m.id;
```

Le résultat compte 4 lignes : 101, 102, 103 et 104. La rectifieuse R1 et l'ordre 105 disparaissent, sans message d'erreur. Ce choix convient quand seules les paires complètes comptent : pour imprimer les fiches de travail des machines, un ordre sans machine n'a rien à faire sur une fiche.

::: facile
On garde les couples.
Les lignes seules sortent de la liste.
:::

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

::: demonstration Nombre de lignes d'une jointure complète

**Données.** $p$ paires vérifient la condition. $g$ lignes de gauche et $d$ lignes de droite n'ont aucun partenaire.

**On cherche.** Le nombre de lignes de `INNER`, `LEFT`, `RIGHT` et `FULL JOIN`.

**Raisonnement.** Démonstration directe : on range les lignes du résultat en trois groupes sans élément commun.

:::: calcul Trois groupes séparés
- [3] Le `FULL JOIN` contient les paires, les lignes seules de gauche, complétées par `NULL`, et celles de droite.
- [4] Une ligne seule n'est dans aucune paire, et une ligne de gauche n'est pas une ligne de droite. Rien n'est compté deux fois.
- [2] Trois jointures laissent un ou deux groupes de côté :

  $$N_{\text{INNER}} = p \qquad N_{\text{LEFT}} = p + g \qquad N_{\text{RIGHT}} = p + d$$

- [1] La jointure complète garde tout, donc les trois nombres s'additionnent :

  $$N_{\text{FULL}} = p + g + d$$

::::

**Conclusion.** Trois nombres suffisent pour prévoir la taille de toute jointure (en lignes).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 658](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : « Sum Rule ».

:::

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

::: facile
`ON` dit comment former les couples.
`WHERE` trie la liste 1 fois finie.
:::

## La jointure d'une table sur elle-même

Une **auto-jointure** joint une table avec une deuxième copie d'elle-même. Les deux copies reçoivent deux alias différents, `m1` et `m2`. Le chef d'atelier veut former des binômes de secours : deux machines du même atelier se remplacent en cas de panne.

```sql
SELECT m1.nom, m2.nom, m1.atelier
FROM machines_cnc AS m1
JOIN machines_cnc AS m2
  ON m1.atelier = m2.atelier AND m1.id < m2.id;
```

La condition `m1.id < m2.id` écarte la paire d'une machine avec elle-même. Elle ne garde aussi qu'un seul sens de chaque binôme. On obtient 2 binômes : (Tour T1, Fraiseuse F1) dans l'atelier A et (Centre C1, Rectifieuse R1) dans l'atelier B. L'exercice 7 compte les binômes d'un atelier plus grand.

::: facile
On prend la même liste en 2 exemplaires.
On compare chaque ligne avec les autres.
:::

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

::: facile
On cherche ceux qui sont restés seuls.
Leur case partenaire est vide.
:::

## Jointures et agrégats

Une jointure suivie de `GROUP BY` calcule un total par groupe, comme dans le cours [bases relationnelles et SQL](bases-relationnelles-sql.md). Avec un `LEFT JOIN`, deux détails changent le résultat pour les lignes seules.

- **`COUNT(o.id)` et non `COUNT(*)`.** `COUNT(*)` compte les lignes, même la ligne complétée par `NULL` : il donnerait 1 ordre à la rectifieuse. `COUNT(o.id)` ne compte que les valeurs non `NULL` : il donne 0.
- **`COALESCE(SUM(o.duree_h), 0)`.** `SUM` d'un groupe sans aucune valeur rend `NULL`, pas 0. `COALESCE(x, 0)` remplace un `NULL` par 0.

Un dernier piège vient de la multiplication des lignes. Si l'on joint à une machine ses ordres **et** ses interventions de maintenance, chaque ordre est répété autant de fois qu'il y a d'interventions. Une somme des durées devient alors fausse : on calcule chaque total dans une sous-requête, puis on joint les totaux.

![Deux ordres et trois entretiens du tour T1 donnent six lignes : chaque ordre est écrit trois fois, chaque entretien deux fois ; la somme des ordres passe de 15 à 45 heures](img/jnt-gonflee.svg)

**Sur le schéma.**

- **En ligne.** Chaque ordre rencontre les trois entretiens : sa durée est écrite trois fois.
- **En colonne.** Chaque entretien rencontre les deux ordres.
- **Interprétation.** La somme des ordres est multipliée par 3, le nombre d'entretiens.

::: demonstration De combien la somme est-elle gonflée ?

**Données.** Une machine a $a$ ordres, de durées $t_1, \dots, t_a$, et $b$ entretiens. On joint les ordres et les entretiens à la même machine.

**On cherche.** La somme $S'$ des durées d'ordres dans le résultat, comparée à la vraie somme $S$.

**Raisonnement.** Démonstration directe : on compte combien de fois chaque ordre est écrit.

:::: calcul Répétition de chaque ordre
- [3] La seule condition est d'être sur la même machine : chaque ordre forme une paire avec chaque entretien.
- [4] L'ordre $i$ est donc écrit $b$ fois, et ajoute $b\,t_i$ à la somme.
- [4] On additionne sur les ordres, puis on met $b$ en facteur : $S' = b\,t_1 + \dots + b\,t_a = b\,(t_1 + \dots + t_a)$.
- [1] D'où :

  $$S' = b\,S$$

::::

**Conclusion.** La somme est multipliée par le nombre de lignes de l'autre table (même unité que les durées, ici l'heure).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 657](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : « Product Rule ».

:::

> **À retenir** : une jointure interne perd les lignes sans correspondant ; une jointure externe les garde, complétées par `NULL`. Le nombre de lignes se prévoit avec $p + g + d$, et chaque `NULL` se teste avec `IS NULL`.

::: facile
On additionne d'abord.
On recolle ensuite.
Sinon, on compte plusieurs fois la même chose.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Bases relationnelles<br/>et SQL (Tle)"] --> B["Jointures SQL<br/>(BAC+1)"]
    B --> C["Bases orientées graphe<br/>(BAC+2)"]
    C --> D["Graphes de connaissance<br/>(BAC+3)"]
```

Le cours [bases relationnelles et SQL](bases-relationnelles-sql.md) supposait que chaque ligne avait un partenaire. Celui-ci traite les lignes seules et les tables jointes à elles-mêmes.

Une auto-jointure suit un lien d'un pas. Pour en suivre dix à la file, il faudrait écrire dix jointures. Les [bases orientées graphe](bases-orientees-graphe.md) rangent directement ces liens.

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

> **Piège classique** : filtrer la table de droite dans `WHERE`. **Copie fautive :** « `LEFT JOIN … WHERE o.quantite >= 30` garde toutes les machines. » **Diagnostic :** `NULL >= 30` n'est pas vrai, donc les machines seules disparaissent. **Correction :** le test va dans `ON` (exercice 4).

> **Piège n°2** : chercher les absents avec `NOT IN`. **Copie fautive :** « `WHERE m.id NOT IN (SELECT machine_id …)`. » **Diagnostic :** un seul `NULL` dans la liste, et la requête ne rend plus rien (exercice 3). **Correction :** `NOT EXISTS`, ou `LEFT JOIN … IS NULL`.

> **Piège n°3** : compter avec `COUNT(*)` après un `LEFT JOIN`. **Copie fautive :** « la rectifieuse a 1 ordre. » **Diagnostic :** on a compté sa ligne complétée par `NULL`. **Correction :** `COUNT(o.id)` ne compte que les vrais ordres, donc 0.

> **Piège n°4** : joindre deux listes à la même ligne, puis additionner. **Copie fautive :** « le tour a 45 h de production. » **Diagnostic :** chaque ordre est répété une fois par entretien (exercice 5). **Correction :** additionner dans une sous-requête, puis joindre les totaux.

> **Piège n°5** : oublier le test sur les `id` d'une auto-jointure. **Copie fautive :** « T1 est le secours de T1. » **Diagnostic :** la table se joint aussi à elle-même, ligne par ligne. **Correction :** `m1.id < m2.id`, qui retire aussi les doublons.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les ordres et leur machine

**Difficulté : 1/5**

**Énoncé.** On veut la liste des ordres de fabrication, avec le nom de leur machine.

1. Combien de lignes rend une jointure interne ? Quel ordre manque ?
2. Écrivez une requête qui garde tous les ordres. Combien de lignes rend-elle ?
3. La rectifieuse R1 apparaît-elle dans cette deuxième réponse ?

**Solution**

1. **Quatre lignes.** L'ordre 105 manque : il n'a pas de machine.
2. **Cinq lignes.** La table des ordres va à gauche d'un `LEFT JOIN` :

```sql
SELECT o.id, o.piece, m.nom
FROM ordres_fabrication AS o
LEFT JOIN machines_cnc AS m ON o.machine_id = m.id;
```

L'ordre 105 y figure, avec un nom de machine à `NULL`.

3. **Non.** Le `LEFT JOIN` garde les lignes seules de la table de gauche, ici les ordres. La rectifieuse est seule à droite.

## Exercice 2 — Les casiers de la piscine

**Difficulté : 2/5**

**Énoncé.** Un club de natation a 120 adhérents et 100 casiers. Chaque casier sert à un adhérent au plus, et chaque adhérent a un casier au plus. On compte 85 adhérents avec un casier.

1. Donnez le nombre de paires, d'adhérents seuls et de casiers seuls.
2. Combien de lignes rendent `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN` et `FULL JOIN`, avec les adhérents à gauche ?
3. Un stagiaire obtient 12 000 lignes. Qu'a-t-il oublié ?

**Solution**

:::: calcul Nombre de lignes
- [3] Notons $A$ le nombre d'adhérents, $K$ celui des casiers et $p$ celui des paires. Chacun est dans une paire au plus, donc $g = A - p$ et $d = K - p$.
- [2] Ici, $g = 120 - 85 = 35$ adhérents seuls et $d = 100 - 85 = 15$ casiers seuls.
- [4] On en tire les quatre réponses : 85 lignes pour `INNER JOIN`, $85 + 35 = 120$ pour `LEFT JOIN`, $85 + 15 = 100$ pour `RIGHT JOIN`.
- [1] Et pour `FULL JOIN` :

  $$N_{\text{FULL}} = p + g + d = 85 + 35 + 15 = 135$$

::::

**Un contrôle.** Le `LEFT JOIN` rend une ligne par adhérent, le `RIGHT JOIN` une ligne par casier. C'est normal ici, car personne n'a deux casiers.

**Le stagiaire.** Il a oublié la condition de jointure. Il obtient toutes les paires possibles : $120 \times 100 = 12\,000$.

## Exercice 3 — Les machines sans ordre

**Difficulté : 2/5**

**Énoncé.** Le planificateur cherche les machines qui n'ont reçu aucun ordre.

1. Écrivez cette anti-jointure avec `LEFT JOIN … IS NULL`.
2. Un collègue écrit la requête ci-dessous. Combien de lignes obtient-il ? Pourquoi ?
3. Corrigez-la en ajoutant une seule condition.

```sql
SELECT nom FROM machines_cnc
WHERE id NOT IN (SELECT machine_id FROM ordres_fabrication);
```

**Solution**

1. **L'anti-jointure.** On garde les lignes seules :

```sql
SELECT m.nom
FROM machines_cnc AS m
LEFT JOIN ordres_fabrication AS o ON o.machine_id = m.id
WHERE o.id IS NULL;
```

Elle rend une ligne, `Rectifieuse R1`.

2. **Aucune ligne.** La liste vaut 1, 2, 3, 1, `NULL`. `NOT IN` exige que la machine soit différente de **chaque** valeur.

| Machine | Comparaisons | `NOT IN` |
|---|---|---|
| 1, 2 ou 3 | son numéro est dans la liste | faux |
| 4 | différente de 1, 2 et 3, mais `4 <> NULL` est inconnu | inconnu |

`WHERE` garde seulement les lignes où la condition est vraie. Aucune ne l'est.

3. **Écarter les `NULL` de la liste.** On ajoute `WHERE machine_id IS NOT NULL` dans la sous-requête. La rectifieuse réapparaît.

Le programme imite la logique à trois valeurs de SQL :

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
## Exercice 4 — Garder toutes les machines, avec leurs gros ordres

**Difficulté : 3/5**

**Énoncé.** On veut chaque machine avec ses ordres d'au moins 30 pièces, sans perdre les machines qui n'en ont pas.

```sql
SELECT m.nom, o.id, o.quantite
FROM machines_cnc AS m
LEFT JOIN ordres_fabrication AS o ON o.machine_id = m.id
WHERE o.quantite >= 30;
```

1. Combien de lignes rend cette requête ? Répond-elle à la question ?
2. Déplacez le test dans `ON`. Combien de lignes obtient-on ?
3. Dans quel cas les deux requêtes rendraient-elles le même nombre de lignes ?

**Solution**

:::: calcul Lignes gardées par les deux requêtes
- [3] Le `LEFT JOIN` sans test rend $p + g$ lignes. Le test réduit les paires de $p$ à $p'$ ; les machines sans paire passent de $g$ à $g'$.
- [2] Quantités des quatre paires : 40, 25, 10 et 60. Deux atteignent 30, toutes deux sur le tour T1 : $p' = 2$.
- [4] Test dans `WHERE` : la jointure est faite d'abord, puis filtrée. `NULL >= 30` est inconnu, donc les lignes seules partent. Il reste $p' = 2$ lignes.
- [4] Test dans `ON` : les machines F1, C1 et R1 n'ont plus de paire, donc $g' = 3$. Le `LEFT JOIN` les garde.
- [1] Avec le test dans `ON`, on obtient :

  $$N = p' + g' = 2 + 3 = 5$$

::::

1. **Deux lignes.** Elle perd trois machines : elle ne répond pas à la question.
2. **Cinq lignes.** Les quatre machines sont là, dont trois avec `NULL` :

```sql
SELECT m.nom, o.id, o.quantite
FROM machines_cnc AS m
LEFT JOIN ordres_fabrication AS o
  ON o.machine_id = m.id AND o.quantite >= 30;
```

3. **Si $g' = 0$.** Chaque machine a alors au moins un gros ordre, et aucune ligne seule ne peut se perdre.

![À gauche, le test dans WHERE : cinq lignes sortent de la jointure, le filtre en garde deux ; à droite, le test dans ON : deux paires et trois machines seules, cinq lignes](img/jnt-on-where.svg)

**Sur le schéma.**

- **À gauche.** Le filtre passe après la jointure et retire les lignes complétées par `NULL`.
- **À droite.** Le test sert à former les paires ; la jointure ajoute ensuite les machines seules.
- **Interprétation.** Un test dans `ON` choisit les paires. Un test dans `WHERE` choisit les lignes de la réponse.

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
## Exercice 5 — La charge multipliée par trois

**Difficulté : 3/5**

**Énoncé.** Le tour T1 a deux ordres, de 6 h et 9 h. Il a aussi trois entretiens dans une table `entretiens`, de 1 h, 2 h et 1,5 h. On écrit :

```sql
SELECT SUM(o.duree_h), SUM(e.duree_h)
FROM machines_cnc AS m
JOIN ordres_fabrication AS o ON o.machine_id = m.id
JOIN entretiens AS e ON e.machine_id = m.id
WHERE m.id = 1;
```

1. Combien de lignes sortent des deux jointures ?
2. Quelles sommes obtient-on ? Quelles sont les vraies ?
3. Écrivez une requête juste.

**Solution**

:::: calcul Sommes gonflées
- [3] Avec $a$ ordres et $b$ entretiens, la jointure rend $a\,b$ lignes. Chaque ordre est répété $b$ fois, chaque entretien $a$ fois.
- [2] Ici, $2 \times 3 = 6$ lignes.
- [4] Les vraies sommes sont $S_o = 6 + 9 = 15$ h et $S_e = 1 + 2 + 1{,}5 = 4{,}5$ h.
- [2] La requête rend $b\,S_o = 3 \times 15 = 45$ h de production, et $a\,S_e = 2 \times 4{,}5 = 9$ h d'entretien.
- [1] La production est donc fausse d'un facteur :

  $$\frac{45}{15} = 3$$

::::

**La requête juste.** On calcule chaque total dans sa propre sous-requête, qui rend une seule ligne par machine. Ensuite seulement, on joint :

```sql
SELECT m.nom, o.total_h, e.total_h
FROM machines_cnc AS m
LEFT JOIN (SELECT machine_id, SUM(duree_h) AS total_h
           FROM ordres_fabrication GROUP BY machine_id) AS o
  ON o.machine_id = m.id
LEFT JOIN (SELECT machine_id, SUM(duree_h) AS total_h
           FROM entretiens GROUP BY machine_id) AS e
  ON e.machine_id = m.id;
```

```python run
ORDERS_H = (6.0, 9.0)
SERVICES_H = (1.0, 2.0, 1.5)

# Both joins on the same machine: every order meets every service.
rows = [(order, service) for order in ORDERS_H for service in SERVICES_H]
wrong_orders = sum(order for order, _ in rows)
wrong_services = sum(service for _, service in rows)


def french(hours):
    return f"{hours:.1f}".replace(".", ",")


print(f"Lignes : {len(rows)}")
print(f"Sommes gonflées : {french(wrong_orders)} h et "
      f"{french(wrong_services)} h")
print(f"Vraies sommes : {french(sum(ORDERS_H))} h et "
      f"{french(sum(SERVICES_H))} h")
```

## Exercice 6 — Deux ordres en même temps

**Difficulté : 4/5**

**Énoncé.** Une table `planning` donne le début et la fin de quatre ordres, tous prévus sur le tour T1.

| id | debut | fin |
|---|---|---|
| 201 | 8 | 11 |
| 202 | 10 | 12 |
| 203 | 12 | 14 |
| 204 | 13 | 17 |

1. À quelle condition deux ordres $a$ et $b$ ne se gênent-ils pas ?
2. Déduisez-en la condition pour qu'ils se chevauchent.
3. Écrivez l'auto-jointure qui trouve tous les chevauchements, chacun une seule fois.
4. Quel est son résultat ? Les ordres 202 et 203 sont-ils en conflit ?

**Solution**

1. **L'un finit avant que l'autre commence.** Notons $d$ le début et $f$ la fin. La condition est $f_a \leq d_b$ ou $f_b \leq d_a$.

:::: calcul Condition de chevauchement
- [3] Deux ordres se chevauchent si la condition précédente est fausse. On prend son contraire.
- [4] Le contraire de « P ou Q » est « non P et non Q » : c'est une loi de De Morgan.
- [4] Le contraire de $f_a \leq d_b$ est $d_b < f_a$, et celui de $f_b \leq d_a$ est $d_a < f_b$.
- [1] Les ordres se chevauchent si et seulement si :

  $$d_a < f_b \quad \text{et} \quad d_b < f_a$$

::::

3. **L'auto-jointure.** C'est une non-équijointure, car elle compare avec `<` :

```sql
SELECT a.id, b.id
FROM planning AS a
JOIN planning AS b
  ON a.id < b.id AND a.debut < b.fin AND b.debut < a.fin;
```

4. **Deux conflits.** 201 avec 202, de 10 h à 11 h ; 203 avec 204, de 13 h à 14 h. Les ordres 202 et 203 se suivent : l'un finit à 12 h, l'autre commence à 12 h.

![Planning du tour T1 : l'ordre 201 de 8 à 11 heures chevauche 202 de 10 à 12 ; 203 de 12 à 14 chevauche 204 de 13 à 17 ; 202 et 203 se touchent à midi sans conflit](img/jnt-chevauchement.svg)

**Sur le schéma.**

- **Zones rouges.** Deux ordres demandent le tour en même temps.
- **À midi.** Les deux barres se touchent, sans zone commune.
- **Interprétation.** Le signe `<` strict accepte deux ordres qui s'enchaînent.

```python run
from itertools import combinations

PLANNING = {201: (8, 11), 202: (10, 12), 203: (12, 14), 204: (13, 17)}

for a, b in combinations(PLANNING, 2):          # a.id < b.id
    (start_a, end_a), (start_b, end_b) = PLANNING[a], PLANNING[b]
    if start_a < end_b and start_b < end_a:
        print(f"{a} et {b} : conflit de {max(start_a, start_b)} h "
              f"à {min(end_a, end_b)} h")
```

## Exercice 7 — Les binômes de secours (exercice pivot : organisation de l'atelier)

**Difficulté : 5/5**

**Énoncé.** L'atelier A compte maintenant 4 machines, l'atelier B en garde 2. Le chef veut tous les binômes de secours : deux machines différentes du même atelier, chaque binôme écrit une seule fois.

**Rappel.** Dans un [graphe complet](../../mathematiques/fil-6-graphes-reseaux/graphes-modeles-relations.md), chaque paire de sommets est reliée par une arête.

1. Pour un atelier de $k$ machines, démontrez le nombre de lignes rendues sans test sur les `id`, puis avec `<>`, puis avec `<`.
2. Appliquez à l'atelier A et à l'atelier B.
3. Un autre site annonce 45 binômes dans un seul atelier. Combien de machines a-t-il ?
4. Le chef veut aussi voir les machines sans binôme possible. Quelle jointure choisir ?

**Solution**

::: demonstration

**Données.** Un atelier de $k$ machines, dont les `id` sont tous différents. La condition commune est `m1.atelier = m2.atelier`.

**On cherche.** Les nombres de lignes $N$ sans test, $N_{\neq}$ avec `<>` et $N_<$ avec `<`.

**Raisonnement.** Démonstration directe : on compte toutes les paires, puis on retire celles que chaque test écarte.

:::: calcul Paires d'un atelier
- [3] Sans test, chaque machine rencontre les $k$ machines, elle comprise : $N = k^2$.
- [4] Parmi ces lignes, $k$ associent une machine à elle-même. Le test `<>` les retire :

  $$N_{\neq} = k^2 - k = k\,(k - 1)$$

- [4] Il reste chaque binôme deux fois, dans les deux sens. Un seul des deux vérifie `m1.id < m2.id`.
- [1] On garde donc la moitié :

  $$N_< = \frac{k\,(k - 1)}{2}$$

::::

**Conclusion.** Le test `<` rend chaque binôme une seule fois : c'est le nombre d'arêtes d'un graphe complet à $k$ sommets (sans unité).

:::

![Tableau des seize paires de l'atelier A : quatre cases grises sur la diagonale, six cases vertes au-dessus, six cases orange en dessous](img/jnt-binomes.svg)

**Sur le schéma.**

- **Cases grises.** Une machine avec elle-même.
- **Cases orange.** Les binômes déjà vus, dans l'autre sens.
- **Interprétation.** Le test `<` garde seulement les six cases vertes.

On passe aux nombres.

:::: calcul Applications
- [2] Atelier A : 16, 12 et $4 \times 3 / 2 = 6$ lignes. Atelier B : 4, 2 et $2 \times 1 / 2 = 1$ ligne.
- [2] En tout : 20 lignes sans test, 14 avec `<>`, 7 avec `<`.
- [3] Pour 45 binômes, on cherche $k$ tel que $k\,(k - 1) = 2 \times 45 = 90$.
- [4] C'est le produit de deux entiers qui se suivent : $90 = 10 \times 9$.
- [1] Le site a :

  $$k = 10 \text{ machines}$$

::::

4. **Un `LEFT JOIN` avec le test `<>`.** Une machine seule dans son atelier y apparaît avec `NULL`. Avec le test `<`, la dernière machine de chaque atelier semblerait seule, ce qui est faux.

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
**Ce que cela représente.**

- **Données.** Deux ateliers, de $k_A = 4$ et $k_B = 2$ machines.
- **Méthode.** On applique $N_< = k\,(k - 1) / 2$ à chaque atelier, puis on additionne.
- **Résultat.** $6 + 1 = 7$ binômes de secours.
- **Interprétation.** Prévoir 7 avant de lancer la requête permet de repérer un test oublié, qui en rendrait 14 ou 20.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. On veut tous les clients, même sans commande. Quelle jointure, et quelle table à gauche ?
2. Il y a 30 paires, 5 lignes seules à gauche et 2 à droite. Combien de lignes rend `FULL JOIN` ?
3. Pourquoi `WHERE o.id = NULL` ne rend-il jamais rien ?
4. Combien de binômes dans un atelier de 5 machines ?
5. Une machine a 4 ordres et 2 entretiens, joints dans la même requête.
   - **Question a.** Combien de lignes ?
   - **Question b.** Par combien la somme des heures d'ordres est-elle multipliée ?

**Solution**

1. **`LEFT JOIN`, avec les clients à gauche.** À revoir : [Les jointures externes](#les-jointures-externes-left-right-et-full-join).
2. **Trente-sept, car $30 + 5 + 2 = 37$.** À revoir : [Les jointures externes](#les-jointures-externes-left-right-et-full-join).
3. **Une comparaison avec `NULL` est inconnue, jamais vraie.** On écrit `IS NULL`. À revoir : [L'anti-jointure](#l-anti-jointure-ce-qui-n-a-pas-de-correspondant).
4. **Dix, car $5 \times 4 / 2 = 10$.** À revoir : l'exercice 7.
5. **Les lignes se multiplient.** À revoir : [Jointures et agrégats](#jointures-et-agregats).
   - **Réponse a.** Huit lignes, car $4 \times 2 = 8$.
   - **Réponse b.** Par 2, le nombre d'entretiens.

## L'essentiel

- Une jointure forme les paires de lignes qui vérifient la condition écrite après `ON`.
- `INNER JOIN` garde les paires. `LEFT`, `RIGHT` et `FULL JOIN` gardent aussi des lignes seules, complétées par `NULL`.
- Le nombre de lignes se prévoit :
  - $\boldsymbol{N_{\text{FULL}} = p + g + d}$
- Auto-jointure : deux alias pour la même table ; `m1.id < m2.id` garde chaque binôme une fois.
- Anti-jointure : `LEFT JOIN … WHERE o.id IS NULL`, ou `NOT EXISTS`.
- Après un `LEFT JOIN`, le test sur la table de droite va dans `ON`, et l'on compte avec `COUNT(o.id)`.
- Deux jointures « plusieurs » sur la même ligne gonflent les sommes : on additionne avant de joindre.
- Image mentale : un bal. La jointure interne montre les couples ; la jointure externe montre aussi ceux restés assis.

# Récapitulatif / antisèche

| Ce que je veux faire | SQL | Section |
|---|---|---|
| Garder seulement les paires | `INNER JOIN … ON …` | La jointure interne |
| Garder toutes les lignes de gauche | `LEFT JOIN … ON …` | Les jointures externes, exercice 1 |
| Garder toutes les lignes des deux tables | `FULL JOIN … ON …` | Les jointures externes, exercice 2 |
| Comparer deux lignes d'une même table | `JOIN t AS t2 ON … AND t1.id < t2.id` | Exercices 6 et 7 |
| Trouver les lignes sans correspondant | `LEFT JOIN … WHERE o.id IS NULL` ou `NOT EXISTS` | L'anti-jointure, exercice 3 |
| Filtrer la droite sans perdre la gauche | test dans `ON`, pas dans `WHERE` | Exercice 4 |
| Compter et sommer après un `LEFT JOIN` | `COUNT(o.id)`, `COALESCE(SUM(…), 0)` | Jointures et agrégats |
| Additionner deux tables liées à la même ligne | une sous-requête par total | Exercice 5 |
| Tester une valeur absente | `IS NULL`, jamais `= NULL` | L'anti-jointure |

# Ressources et liens

## Sources du cours

- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 657 et 658, compter des produits et des réunions.
- [Documentation de PostgreSQL : tables jointes (Joined Tables)](https://www.postgresql.org/docs/current/queries-table-expressions.html)
- [Documentation de PostgreSQL : expressions de sous-requêtes, EXISTS et NOT IN](https://www.postgresql.org/docs/current/functions-subquery.html)
- [Arrêté du 8 août 2023, programme national du BUT Informatique (Légifrance)](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000047989144)
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [SQLite Fiddle : essayer ces requêtes dans le navigateur](https://sqlite.org/fiddle/)
- [Vidéo — ItSkillsMaker : les jointures SQL, avec des exercices corrigés](https://youtu.be/kNJ5RXz8JR8)
- [Vidéo — Antoine Moulin : utiliser INNER JOIN et LEFT OUTER JOIN](https://youtu.be/s5hXALXyv1I)
- [Documentation de SQLite : la commande SELECT et ses jointures](https://www.sqlite.org/lang_select.html)
- [Notes de version de SQLite 3.39.0 (2022) : RIGHT et FULL OUTER JOIN](https://www.sqlite.org/releaselog/3_39_0.html)
