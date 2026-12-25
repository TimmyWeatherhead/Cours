---
id: Timmy-INF-BDD-ALGE-001
titre: Algèbre relationnelle, transformer une requête sans changer sa réponse
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, base de données, algèbre relationnelle, sélection, projection, jointure, optimisation, SQL]
metiers: [Bases de données]
ordre: 6
resume: Deux requêtes donnent exactement la même réponse, l'une en une seconde, l'autre en une minute. La base sait passer de la seconde à la première, parce qu'elle calcule avec des tables comme on calcule avec des nombres. Ce cours montre ces règles de calcul, comment les démontrer, et le cas où elles deviennent fausses.
---

> **Fil rouge Bases de données** · **Vient de** : [jointures en langage de requêtes](jointures-sql.md), [regrouper et comparer en langage de requêtes](sql-groupes-fenetres-vues.md) · **Sert à** : [index et requêtes rapides](index-requetes-rapides.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 2 « Optimiser une base de données, interagir avec une application et mettre en œuvre la sécurité » ; « AC24.01 : Optimiser les modèles de données de l'entreprise »

**À la fin de ce cours, vous saurez :**

- nommer et calculer les opérations sur les tables (exercices 1 et 2) ;
- trouver ce qui n'a pas de correspondant (exercice 3) ;
- répondre à une question qui contient « toutes » (exercice 4) ;
- reconnaître une transformation fausse (exercices 5 et 6) ;
- compter les façons d'exécuter une requête (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Calculer avec des tables

En calcul, $3 \times (4 + 5)$ et $3 \times 4 + 3 \times 5$ donnent 27. On choisit la forme la plus commode. L'**algèbre relationnelle** fait la même chose avec des tables. Une opération prend une ou deux tables, et rend une table. On peut donc enchaîner les opérations, et remplacer une suite par une autre qui donne la même réponse.

::: facile
On calcule avec des tables, comme avec des nombres.
Une opération reçoit des tables et rend une table.
Plusieurs calculs peuvent donner la même réponse.
:::

## Dire quoi, laisser choisir comment

En SQL, vous écrivez **ce que** vous voulez. La base décide **comment** l'obtenir. Elle traduit la requête en opérations, essaie plusieurs ordres et garde le moins coûteux. Cette partie du logiciel s'appelle l'**optimiseur**. Elle n'a le droit d'utiliser que des transformations démontrées.

::: facile
Vous dites ce que vous cherchez.
La base choisit le chemin le plus court.
La réponse reste la même.
:::

## Le vocabulaire

| Opération | Symbole | Ce qu'elle fait | En SQL |
|---|---|---|---|
| sélection | $\sigma$ (sigma) | garde des lignes | `WHERE` |
| projection | $\pi$ (pi) | garde des colonnes, sans doublon | `SELECT DISTINCT` |
| produit | $\times$ | toutes les paires de lignes | `CROSS JOIN` |
| jointure | $\bowtie$ | les paires qui se correspondent | `JOIN … ON` |
| union | $\cup$ | les lignes de l'une ou de l'autre | `UNION` |
| différence | $-$ | les lignes de la première, absentes de la seconde | `EXCEPT` |
| renommage | $\rho$ (rho) | change le nom d'une colonne | `AS` |

Attention au faux ami : la **sélection** de l'algèbre est le `WHERE`, et non le `SELECT`.

::: facile
Sélection : choisir des lignes.
Projection : choisir des colonnes.
Jointure : réunir les lignes qui vont ensemble.
:::

# Les règles et les outils

## Les tables de l'atelier

**Machine**

| id | nom | atelier |
|---|---|---|
| 1 | Tour | Usinage |
| 2 | Presse | Formage |
| 3 | Fraiseuse | Usinage |
| 4 | Scie | Usinage |
| 5 | Étuve | Traitement |

**Intervention**

| machine_id | technicien | duree_h |
|---|---|---|
| 1 | Alice | 3 |
| 2 | Bilal | 1 |
| 3 | Alice | 2 |
| 1 | Bilal | 4 |
| 4 | Alice | 1 |

## Garder des lignes, garder des colonnes

![À gauche, la sélection garde les lignes 1, 3 et 4 de l'usinage ; à droite, la projection garde la colonne atelier](img/alg-operateurs.svg)

**Sur le schéma.**

- **À gauche.** $\sigma_{\text{atelier = Usinage}}(\text{Machine})$ garde trois lignes entières.
- **À droite.** $\pi_{\text{atelier}}(\text{Machine})$ garde une colonne. « Usinage » n'apparaît qu'une fois.
- **Interprétation.** Une table de l'algèbre est un ensemble : elle n'a pas de doublon. SQL, lui, les garde si l'on n'écrit pas `DISTINCT`.

## Enchaîner

« Le nom des machines réparées par Alice » se lit de l'intérieur vers l'extérieur :

$$\pi_{\text{nom}}\big(\sigma_{\text{technicien = Alice}}(\text{Machine} \bowtie \text{Intervention})\big)$$

On joint, on garde les lignes d'Alice, puis on garde le nom. La réponse : Tour, Fraiseuse, Scie.

## Les règles de calcul

| Règle | Condition |
|---|---|
| $R \bowtie S = S \bowtie R$ | l'ordre des colonnes ne compte pas |
| $(R \bowtie S) \bowtie T = R \bowtie (S \bowtie T)$ | jointures internes |
| $\sigma_a(\sigma_b(R)) = \sigma_{a \text{ et } b}(R)$ | aucune |
| $\sigma_a(R \bowtie S) = \sigma_a(R) \bowtie S$ | $a$ ne parle que de $R$ |

La dernière règle fait gagner le plus de temps. On filtre **avant** de joindre.

::: demonstration Filtrer avant ou après la jointure

**Données.** Deux tables $R$ et $S$, une condition de jointure, et un filtre $a$ qui n'utilise que des colonnes de $R$.

**On cherche.** L'égalité $\sigma_a(R \bowtie S) = \sigma_a(R) \bowtie S$.

**Raisonnement.** Démonstration directe : on suit une ligne quelconque, et on vérifie qu'elle est dans les deux tables ou dans aucune.

1. Une ligne $t$ de $R \bowtie S$ réunit une ligne $r$ de $R$ et une ligne $s$ de $S$ qui se correspondent.
2. $t$ est dans $\sigma_a(R \bowtie S)$ quand $r$ et $s$ se correspondent **et** que $a$ est vraie pour $t$.
3. Le filtre $a$ ne lit que des colonnes de $R$. Il est donc vrai pour $t$ exactement quand il est vrai pour $r$.
4. La condition devient : $a$ est vraie pour $r$, **et** $r$ et $s$ se correspondent. C'est la définition d'une ligne de $\sigma_a(R) \bowtie S$.

**Conclusion.** Les deux tables contiennent les mêmes lignes. On peut filtrer $R$ d'abord, quel que soit son contenu.

**Source.** [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 6, p. 108 à 111](http://webdam.inria.fr/Alice/pdfs/Chapter-6.pdf).

:::

L'étape 3 utilise la condition « $a$ ne parle que de $R$ ». Sans elle, la règle est fausse.

## Voir le choix de la base

`EXPLAIN` affiche l'arbre choisi, avec une estimation du nombre de lignes. On y cherche une étape où le nombre de lignes explose. Le cours [index et requêtes rapides](index-requetes-rapides.md) apprend à le lire.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Jointures en SQL<br/>(BAC+1)"] --> C["Algèbre relationnelle<br/>(BAC+2)"]
    B["Regrouper et comparer<br/>(BAC+1)"] --> C
    C --> D["Index et requêtes rapides<br/>(BAC+2)"]
```

Les [jointures](jointures-sql.md) répondent à une question. L'algèbre donne plusieurs chemins vers la réponse. Les [index](index-requetes-rapides.md) rendent certains chemins bien plus courts.

# Exemple travaillé

**Les interventions de l'usinage, deux chemins.** L'entreprise a 1 000 machines, dont 50 en usinage, et 100 000 interventions. Chaque machine en a 100.

```sql
SELECT i.*
FROM machine m
JOIN intervention i ON i.machine_id = m.id
WHERE m.atelier = 'Usinage';
```

**Étape 1, joindre puis filtrer.** Chaque intervention trouve sa machine : la jointure produit 100 000 lignes. Le filtre en garde $50 \times 100 = 5\,000$. En tout, les opérations ont produit $100\,000 + 5\,000 = 105\,000$ lignes.

**Étape 2, filtrer puis joindre.** Le filtre garde 50 machines. La jointure produit directement 5 000 lignes. En tout, 5 050 lignes.

**Étape 3, comparer.**

$$\frac{105\,000}{5\,050} \approx 21$$

![Deux arbres : joindre puis filtrer fait circuler 100 000 lignes, filtrer puis joindre n'en fait circuler que 50 de ce côté](img/alg-arbres.svg)

**Sur le schéma.**

- **Lecture.** On lit de bas en haut. Chaque flèche porte un nombre de lignes.
- **À gauche.** Les 100 000 lignes jointes montent jusqu'au filtre.
- **À droite.** Seules 50 machines arrivent à la jointure.
- **Interprétation.** Même réponse, et 21 fois moins de lignes fabriquées. Les interventions sont encore toutes lues : un index sur `machine_id` éviterait aussi cela.

```python run
MACHINES = [(i, "Usinage" if i <= 50 else "Autre")
            for i in range(1, 1001)]
INTERVENTIONS = [(k, k % 1000 + 1) for k in range(100_000)]


def select(rows, condition):
    return [row for row in rows if condition(row)]


def join(machines, interventions):
    by_id = {m[0]: m for m in machines}
    return [by_id[i[1]] + i for i in interventions if i[1] in by_id]


def machining(row):
    return row[1] == "Usinage"


joined = join(MACHINES, INTERVENTIONS)
late = select(joined, machining)
kept = select(MACHINES, machining)
early = join(kept, INTERVENTIONS)

print("même réponse :", "oui" if late == early else "non")
for name, steps in (("joindre puis filtrer", (joined, late)),
                    ("filtrer puis joindre", (kept, early))):
    print(name, ":", sum(len(rows) for rows in steps), "lignes produites")
```

# Pièges classiques

> **Piège classique** : lire `SELECT` comme une sélection. **Copie fautive :** « $\sigma$ correspond à `SELECT nom`. » **Diagnostic :** `SELECT nom` choisit des colonnes, c'est $\pi$. **Correction :** $\sigma$ est le `WHERE`.

> **Piège n°2** : oublier les doublons. **Copie fautive :** « $\pi_{\text{atelier}}$ donne 5 lignes, une par machine. » **Diagnostic :** une projection rend un ensemble. **Correction :** 3 lignes en algèbre, 5 avec un `SELECT` sans `DISTINCT`.

> **Piège n°3** : perdre une colonne trop tôt. **Copie fautive :** « Je projette sur `nom`, puis je joins sur `id`. » **Diagnostic :** `id` a disparu. **Correction :** garder les colonnes de jointure jusqu'à la dernière jointure.

> **Piège n°4** : appliquer les règles aux jointures externes. **Copie fautive :** « `LEFT JOIN` est une jointure, donc je déplace le filtre. » **Diagnostic :** les lignes complétées par des cases vides changent. **Correction :** refaire la démonstration, ou l'exercice 5.

> **Piège n°5** : croire que l'ordre du texte est l'ordre du calcul. **Copie fautive :** « J'ai mis la petite table en premier, c'est plus rapide. » **Diagnostic :** l'optimiseur change l'ordre. **Correction :** regarder `EXPLAIN` avant de réécrire.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Calculer quatre tables

**Difficulté : 1/5**

**Énoncé.** Avec les tables de l'atelier, donnez le nombre de lignes.

1. $\sigma_{\text{duree\_h} \geq 2}(\text{Intervention})$
2. $\pi_{\text{technicien}}(\text{Intervention})$
3. $\text{Machine} \times \text{Intervention}$
4. $\text{Machine} \bowtie \text{Intervention}$

**Solution**

1. **Trois** : les durées 3, 2 et 4.
2. **Deux** : Alice et Bilal, sans doublon.
3. **Vingt-cinq**, car $5 \times 5 = 25$.
4. **Cinq** : chaque intervention a une seule machine.

## Exercice 2 — Traduire dans les deux sens

**Difficulté : 2/5**

**Énoncé.**

1. Écrivez en algèbre : « les ateliers où Bilal est intervenu ».
2. Donnez la réponse.
3. Traduisez en SQL : $\pi_{\text{nom}}(\sigma_{\text{duree\_h} > 2}(\text{Machine} \bowtie \text{Intervention}))$.

**Solution**

1. **On joint, on filtre, on projette :**

$$\pi_{\text{atelier}}\big(\text{Machine} \bowtie \sigma_{\text{technicien = Bilal}}(\text{Intervention})\big)$$

2. **Formage et Usinage**, pour la presse et le tour.
3. **Une seule ligne en réponse, le tour :**

```sql
SELECT DISTINCT m.nom
FROM machine m
JOIN intervention i ON i.machine_id = m.id
WHERE i.duree_h > 2;
```

## Exercice 3 — Ce qui manque

**Difficulté : 3/5**

**Énoncé.** On cherche les machines jamais réparées.

1. Écrivez la question en algèbre.
2. Calculez la réponse.
3. Un élève écrit $\sigma_{\text{id} \neq \text{machine\_id}}(\text{Machine} \times \text{Intervention})$. Pourquoi est-ce faux ?

**Solution**

1. **Une différence entre deux listes de numéros :**

$$\pi_{\text{id}}(\text{Machine}) - \rho_{\text{machine\_id devient id}}\big(\pi_{\text{machine\_id}}(\text{Intervention})\big)$$

2. **La machine 5**, car $\{1, 2, 3, 4, 5\} - \{1, 2, 3, 4\} = \{5\}$. C'est l'étuve.
3. **Il garde presque tout.** La machine 1 est différente de la machine de la deuxième intervention, donc elle reste. « Différent d'une ligne » ne veut pas dire « différent de toutes ».

## Exercice 4 — « Toutes les machines »

**Difficulté : 4/5**

**Énoncé.** Quels techniciens ont réparé **toutes** les machines d'usinage ?

1. Reformulez avec deux négations.
2. Écrivez les étapes en algèbre.
3. Proposez une requête SQL qui compte.

**Solution**

1. **Ceux à qui il ne manque aucune machine d'usinage.**
2. **On construit les manques, puis on les retire.** On note $U$ les numéros des machines d'usinage, $F$ les paires (technicien, machine) déjà faites, et $T$ les techniciens :
   - toutes les paires possibles : $T \times U$ ;
   - les paires manquantes : $(T \times U) - F$ ;
   - la réponse : $T - \pi_{\text{technicien}}\big((T \times U) - F\big)$.

![Alice a réparé les trois machines d'usinage ; il manque la fraiseuse et la scie à Bilal](img/alg-ex-division.svg)

**Sur le schéma.**

- **Alice.** Aucune paire ne manque : elle reste.
- **Bilal.** Il manque deux paires : il est retiré.
- **Interprétation.** Cette suite d'opérations s'appelle la **division**.

3. **On compare deux comptes :**

```sql
SELECT i.technicien
FROM intervention i
JOIN machine m ON m.id = i.machine_id
WHERE m.atelier = 'Usinage'
GROUP BY i.technicien
HAVING count(DISTINCT m.id) =
       (SELECT count(*) FROM machine WHERE atelier = 'Usinage');
```

Sans `DISTINCT`, un technicien venu trois fois sur le tour serait accepté à tort.

```python run
MACHINING = {1, 3, 4}
DONE = {("Alice", 1), ("Bilal", 2), ("Alice", 3),
        ("Bilal", 1), ("Alice", 4)}

people = {person for person, _ in DONE}
wanted = {(person, m) for person in people for m in MACHINING}
missing = wanted - DONE
print("paires manquantes :", sorted(missing))
print("réponse :", sorted(people - {person for person, _ in missing}))
```

## Exercice 5 — La règle qui casse

**Difficulté : 4/5**

**Énoncé.** Trois machines : le tour (réparé 3 h), la presse (réparée 0,5 h) et la scie (jamais réparée). On écrit une jointure externe, puis on veut les durées de plus d'une heure.

1. Que donne le filtre placé **après** la jointure, dans `WHERE` ?
2. Que donne le filtre placé **avant**, sur les interventions ?
3. À quelle étape la démonstration du cours ne s'applique-t-elle plus ?

**Solution**

1. **Une ligne :** le tour. Pour la scie, la durée est vide, et « vide > 1 » n'est pas vrai.
2. **Trois lignes :** le tour avec 3, la presse et la scie avec une case vide.

![Filtre après : seul le tour reste ; filtre avant : les trois machines restent, deux avec une case vide](img/alg-ex-externe.svg)

**Sur le schéma.**

- **À gauche.** Le filtre retire les machines sans longue intervention.
- **À droite.** La jointure externe les remet, avec une case vide.
- **Interprétation.** Les deux requêtes répondent à deux questions différentes.

3. **À l'étape 1.** Une ligne d'une jointure externe ne vient pas toujours d'une paire de lignes. Elle peut venir d'une machine seule. Un filtre sur la table de **gauche**, lui, peut toujours être déplacé.

## Exercice 6 — Pourquoi la différence est indispensable

**Difficulté : 4/5**

**Énoncé.** Peut-on trouver les machines jamais réparées avec seulement $\sigma$, $\pi$, $\bowtie$ et $\cup$ ?

1. On ajoute une ligne dans Intervention. Une réponse obtenue avec ces quatre opérations peut-elle perdre une ligne ?
2. Que devient la liste des machines jamais réparées si l'on répare l'étuve ?
3. Concluez.

**Solution**

1. **Non.** Une ligne de plus en entrée laisse toutes les anciennes lignes : un filtre les garde encore, une paire trouvée reste une paire, une union garde tout. On dit que ces opérations sont **croissantes**. En les enchaînant, le résultat reste croissant.
2. **Elle perd une ligne.** L'étuve sort de la liste.
3. **C'est impossible.** Une suite d'opérations croissantes ne peut pas perdre une ligne, et la réponse voulue en perd une. Il faut une différence, écrite `EXCEPT`, `NOT EXISTS`, ou `LEFT JOIN … IS NULL`.

Une alerte « machine jamais vérifiée » doit donc toujours être **recalculée** quand une ligne arrive. On ne peut pas seulement ajouter des alertes.

## Exercice 7 — Combien de chemins ? (exercice pivot : démonstration par récurrence)

**Difficulté : 5/5**

**Énoncé.** Une requête joint $n$ tables. Un chemin est un arbre : chaque jointure a un côté gauche et un côté droit, et les tables sont au bout des branches. On note $A_n$ le nombre d'arbres.

**Rappel.** Le cours [suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md) présente la démonstration par récurrence : un premier cas, puis le passage de $n$ à $n + 1$.

1. Donnez $A_1$, $A_2$, puis comptez $A_3$.
2. Démontrez que $A_n = \dfrac{(2n - 2)!}{(n - 1)!}$.
3. Calculez $A_{10}$. À un million d'arbres par seconde, combien de temps faut-il pour tout essayer ?
4. L'optimiseur garde seulement le meilleur chemin pour chaque **groupe** de tables. Combien de groupes pour dix tables ?

**Solution**

1. **Un, deux et douze.** Pour trois tables, on choisit celle qui est jointe en dernier (3 façons), l'ordre des deux autres (2 façons) et son côté (2 façons) : $3 \times 2 \times 2 = 12$.

::: demonstration

**Données.** $A_1 = 1$. Un arbre à $n$ tables contient $n$ tables et $n - 1$ jointures.

**On cherche.** Une formule pour $A_n$.

**Raisonnement.** Démonstration par récurrence : on ajoute la table $n + 1$ à un arbre de $n$ tables.

:::: calcul Du rang n au rang n + 1
- [3] Un arbre à $n$ tables a $n + (n - 1) = 2n - 1$ nœuds, tables et jointures réunies.
- [4] Pour ajouter une table, on choisit un nœud. On place au-dessus une jointure entre ce nœud et la nouvelle table, à gauche ou à droite : $2\,(2n - 1)$ façons.
- [4] En retirant la table $n + 1$ d'un grand arbre, on retrouve un seul petit arbre. Chaque grand arbre est donc compté une fois : $A_{n+1} = 2\,(2n - 1)\,A_n$.
- [4] On suppose la formule vraie au rang $n$, et on écrit $2\,(2n - 1) = \dfrac{2n\,(2n - 1)}{n}$.
- [1] On remplace :

  $$A_{n+1} = \frac{2n\,(2n - 1)}{n} \times \frac{(2n - 2)!}{(n - 1)!} = \frac{(2n)!}{n!}$$

::::

**Conclusion.** C'est la formule au rang $n + 1$. Elle est vraie pour $n = 1$, car $0!/0! = 1$. Elle est donc vraie pour tout $n \geq 1$, et $A_n$ est un nombre d'arbres.

:::

3. **Près de cinq heures.** $A_{10} = 18!/9! = 17\,643\,225\,600$. À un million par seconde, il faut 17 643 s, soit 4 h 54. La requête elle-même durait peut-être une seconde.

4. **Mille vingt-trois.** Chaque table est dans le groupe ou non : $2^{10} = 1\,024$, moins le groupe vide. Le meilleur chemin d'un groupe se construit avec les meilleurs chemins de deux groupes plus petits.

![Échelle par puissances de dix : pour 12 tables, 28 mille milliards d'arbres, 479 millions d'arbres en ligne, 4 096 sous-ensembles](img/alg-ex-ordres.svg)

**Sur le graphe.**

- **Courbe rouge.** Tous les arbres. Chaque graduation multiplie par mille.
- **Courbe orange.** Les arbres « en ligne », où l'on ajoute une table à la fois : $n!$.
- **Courbe verte.** Les groupes de tables : $2^n$.
- **Interprétation.** Ranger les résultats partiels rend le calcul possible. Au-delà d'une douzaine de tables, PostgreSQL change de méthode et accepte un bon chemin, sans garantir le meilleur.

```python run
from functools import cache
from itertools import combinations
from math import factorial


@cache
def trees(tables):
    """Count the join trees of a set of tables, side by side."""
    if len(tables) == 1:
        return 1
    return sum(trees(frozenset(left)) * trees(tables - set(left))
               for size in range(1, len(tables))
               for left in combinations(sorted(tables), size))


for n in (2, 3, 4, 10):
    counted = trees(frozenset(range(n)))
    formula = factorial(2 * n - 2) // factorial(n - 1)
    assert counted == formula
    print(n, "tables :", f"{counted:,}".replace(",", " "), "arbres")
print("groupes de tables rangés :", trees.cache_info().currsize)
```

**Ce que cela représente.**

- **Données.** Dix tables à joindre, dans un ordre libre.
- **Méthode.** On compte les arbres avec $A_n = (2n - 2)!/(n - 1)!$, puis les groupes avec $2^n - 1$.
- **Résultat.** On trouve $A_{10} \approx 1{,}8 \times 10^{10}$ arbres, pour 1 023 groupes.
- **Interprétation.** Une requête de dix tables est un travail pour l'optimiseur. Une requête de trente tables mérite d'être découpée.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quel mot SQL correspond à $\sigma$ ? Et à $\pi$ ?
2. Une table de 200 lignes et une table de 30 lignes : combien de lignes dans leur produit ?
3. À quelle condition peut-on filtrer avant de joindre ?
4. Quelle opération faut-il pour trouver ce qui manque ?
5. Comment voir le chemin choisi par la base, et quel cours l'explique ?

**Solution**

1. **`WHERE`, et `SELECT DISTINCT`.** À revoir : [Le vocabulaire](#le-vocabulaire).
2. **Six mille**, car $200 \times 30 = 6\,000$. À revoir : l'exercice 1.
3. **Le filtre ne parle que d'une des deux tables, et la jointure est interne.** À revoir : [Les règles de calcul](#les-regles-de-calcul).
4. **La différence.** À revoir : les exercices 3 et 6.
5. **Avec `EXPLAIN`.** À revoir : [index et requêtes rapides](index-requetes-rapides.md).

## L'essentiel

- Une opération reçoit des tables et rend une table : on peut enchaîner.
- Sélection : des lignes. Projection : des colonnes, sans doublon.
- Filtrer tôt fait circuler moins de lignes.
- Une règle démontrée pour la jointure interne peut être fausse pour l'externe.
- « Jamais » et « toutes » demandent une différence.
- La base choisit l'ordre. `EXPLAIN` montre son choix.
- Deux formules pour la suite :
  - $\boldsymbol{\sigma_a(R \bowtie S) = \sigma_a(R) \bowtie S}$ si $a$ ne parle que de $R$
  - $\boldsymbol{A_n = \dfrac{(2n - 2)!}{(n - 1)!}}$ pour le nombre d'arbres
- Image mentale : le tri du courrier. On jette les publicités avant de classer, et non après.

# Récapitulatif / antisèche

| Ce que je veux faire | En algèbre | En SQL |
|---|---|---|
| Garder des lignes | $\sigma_a(R)$ | `WHERE a` |
| Garder des colonnes | $\pi_{x, y}(R)$ | `SELECT DISTINCT x, y` |
| Réunir deux tables | $R \bowtie S$ | `JOIN … ON` |
| Trouver ce qui manque | $R - S$ | `EXCEPT`, `NOT EXISTS` |
| Répondre à « toutes » | $T - \pi\big((T \times U) - F\big)$ | `HAVING count(DISTINCT …) = …` |
| Aller plus vite | $\sigma_a(R) \bowtie S$ | lire `EXPLAIN` |

# Ressources et liens

## Sources du cours

- [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 6](http://webdam.inria.fr/Alice/pdfs/Chapter-6.pdf) : arbres de requête et règles de réécriture.
- [Des mêmes auteurs, chapitre 4](http://webdam.inria.fr/Alice/pdfs/Chapter-4.pdf) : opérations croissantes et leurs limites.
- [Edgar Codd, *A Relational Model of Data for Large Shared Data Banks*, 1970, copie de l'université de Pennsylvanie](https://www.seas.upenn.edu/~zives/03f/cis550/codd.pdf)
- [Documentation de PostgreSQL : le choix de l'ordre des jointures](https://www.postgresql.org/docs/current/geqo-intro2.html)
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Vidéos : algèbre relationnelle (YouTube)](https://www.youtube.com/results?search_query=algebre+relationnelle+selection+projection+jointure)
