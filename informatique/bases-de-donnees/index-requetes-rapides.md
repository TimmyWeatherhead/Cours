---
id: Timmy-INF-BDD-INDX-001
titre: Index et requêtes rapides, pour trouver sans tout lire
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, base de données, index, arbre B, plan d'exécution, optimisation, jointure, SQL]
metiers: [Bases de données]
ordre: 3
resume: Une requête répondait en un clin d'œil au début du projet. Deux ans plus tard, elle prend dix secondes, sans qu'une seule lettre ait changé. La table a grossi, et la base la lit en entier à chaque fois. Ce cours montre comment un index évite cette lecture, dans quel ordre choisir ses colonnes, et quand il vaut mieux s'en passer.
---

> **Fil rouge Bases de données** · **Vient de** : [transactions et accès simultanés](transactions-acces-simultanes.md), [regrouper et comparer en langage de requêtes](sql-groupes-fenetres-vues.md) · **Sert à** : [choisir une base NoSQL](choisir-base-nosql.md), [recherche par le sens](recherche-par-le-sens.md), [bases orientées graphe](bases-orientees-graphe.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 2 « Optimiser une base de données, interagir avec une application et mettre en œuvre la sécurité » ; « AC24.01 : Optimiser les modèles de données de l'entreprise »

**À la fin de ce cours, vous saurez :**

- calculer le nombre de pages lues, avec et sans index (exercice 1) ;
- choisir l'ordre des colonnes d'un index (exercice 2) ;
- réécrire une condition qui empêche l'index de servir (exercice 3) ;
- lire un plan d'exécution et y repérer l'erreur (exercices 4 et 5) ;
- décider si un index est rentable (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Tout lire, ou chercher au bon endroit

Pour trouver le mot « piston » dans un livre de 500 pages, deux méthodes existent. On peut lire le livre en entier. On peut aussi ouvrir l'index, à la fin : les mots y sont rangés par ordre alphabétique, avec leurs numéros de page.

Une base de données fait pareil. Elle range les lignes dans des **pages** de taille fixe : 8 Ko dans PostgreSQL. Sans aide, elle lit toutes les pages d'une table pour en extraire une ligne. C'est un **parcours complet**.

Un **index** est une seconde structure, plus petite et triée. Il donne l'adresse des lignes cherchées. La table, elle, ne change pas.

::: facile
Sans index, la base lit toute la table.
Avec un index, elle va tout droit à la bonne page.
C'est comme l'index à la fin d'un livre.
:::

## Un arbre large et peu profond

L'index le plus courant est l'**arbre B**. Chaque page contient des valeurs triées, qui servent de panneaux indicateurs.

![Recherche de 42 : la page du haut porte 30 et 60, celle du milieu 40 et 50, la feuille contient 40, 42 et 45](img/idx-arbre.svg)

**Sur le schéma.**

- **Question.** On cherche la valeur 42.
- **Niveau 1.** 42 est entre 30 et 60 : on prend la flèche du milieu.
- **Niveau 2.** 42 est entre 40 et 50 : on prend encore celle du milieu.
- **Feuille.** On trouve 42, avec l'adresse de sa ligne.
- **Interprétation.** Trois pages lues suffisent, quel que soit le nombre de feuilles voisines.

Le dessin montre trois flèches par page. Une vraie page en contient souvent plusieurs centaines. L'arbre devient très large et reste bas.

::: facile
L'index est un arbre.
À chaque étage, on choisit 1 chemin.
Il y a peu d'étages, donc on arrive vite.
:::

## Un index se paie

À chaque ajout de ligne, la base écrit dans la table **et** dans chaque index. Un index prend aussi de la place sur le disque. On n'en crée donc pas pour toutes les colonnes. On les réserve aux recherches fréquentes sur de grandes tables.

::: facile
Un index accélère la lecture.
Il ralentit l'écriture.
On garde seulement les index utiles.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| page | bloc de taille fixe, lu en une fois | 8 Ko dans PostgreSQL |
| index | structure triée qui donne l'adresse des lignes | sur `machine_id` |
| arbre B | index en étages, toutes les feuilles au même niveau | trois ou quatre étages |
| sélectivité | part des lignes gardées par la condition | 1 440 sur 10 millions |
| index couvrant | index qui contient toutes les colonnes demandées | la table n'est plus lue |
| plan d'exécution | liste des opérations choisies par la base | `EXPLAIN` |

::: facile
Page : un petit bloc de lignes.
Plan : la méthode choisie par la base.
On peut demander à la base d'afficher son plan.
:::

# Les règles et les outils

## Créer un index

```sql
CREATE INDEX mesure_machine_instant
ON mesure (machine_id, instant);
```

La requête, elle, s'écrit comme avant. La base décide seule d'utiliser l'index ou non. La clé primaire et les colonnes `UNIQUE` ont déjà le leur. PostgreSQL n'en crée **pas** pour les clés étrangères : pensez-y pour les jointures.

## Choisir l'ordre des colonnes

Un index sur deux colonnes est trié selon la première, puis selon la seconde. Un annuaire est trié par nom, puis par prénom. On y trouve vite les « Martin », et « Martin Léa ». Y chercher toutes les « Léa » oblige à le parcourir.

![Index trié par machine puis instant : les lignes cherchées se touchent ; trié par instant puis machine : elles sont dispersées](img/idx-ordre.svg)

**Sur le schéma.**

- **Question.** On cherche la machine 12, le 2 mars.
- **À gauche.** Les lignes vertes se suivent. La base lit un seul morceau d'index.
- **À droite.** Elles sont séparées par les autres machines. Il faut parcourir toute la journée.
- **Interprétation.** On met d'abord les colonnes comparées avec `=`, puis celle de l'intervalle.

PostgreSQL sait parfois sauter d'une valeur de la première colonne à la suivante (*skip scan*). C'est utile quand cette colonne a peu de valeurs différentes. L'ordre reste le premier réglage à soigner.

## Laisser la colonne seule

L'index est trié sur `instant`. Il n'est pas trié sur `date(instant)`. Une fonction posée sur la colonne empêche donc la recherche directe :

| Condition écrite | L'index sur la colonne sert-il ? | À écrire plutôt |
|---|---|---|
| `date(instant) = '2026-03-02'` | non | `instant >= '2026-03-02' AND instant < '2026-03-03'` |
| `valeur * 2 > 160` | non | `valeur > 80` |
| `lower(email) = 'a@b.fr'` | non | un index sur l'expression `lower(email)` |
| `nom LIKE '%ton'` | non | une recherche de texte adaptée |

## Combien d'étages ?

On note $N$ le nombre de lignes et $f$ le nombre de flèches par page. Le nombre d'étages $h$ est le plus petit entier qui vérifie $f^h \geq N$ :

$$h = \left\lceil \frac{\ln N}{\ln f} \right\rceil$$

Les crochets indiquent l'arrondi à l'entier supérieur. Avec $f = 200$, trois étages couvrent 8 millions de lignes, et quatre étages 1,6 milliard. Multiplier la table par 200 n'ajoute qu'une page à lire.

::: demonstration Le nombre d'étages d'un arbre B

**Données.** Chaque page de l'index mène à $f$ pages, ou à $f$ lignes pour une feuille, avec $f \geq 2$. La table compte $N$ lignes, avec $N \geq 2$.

**On cherche.** Le plus petit nombre d'étages $h$ qui donne accès à toutes les lignes.

**Raisonnement.** Démonstration directe : on compte les lignes accessibles étage par étage.

:::: calcul Compter les lignes accessibles
- [3] Un étage donne accès à $f$ lignes. Chaque étage ajouté multiplie ce nombre par $f$. Avec $h$ étages, on atteint donc $f^h$ lignes.
- [4] Il faut atteindre toutes les lignes : $f^h \geq N$.
- [4] Le logarithme est croissant, donc l'ordre est conservé : $h \ln f \geq \ln N$.
- [4] Comme $f \geq 2$, $\ln f$ est positif. On divise : $h \geq \dfrac{\ln N}{\ln f}$.
- [1] Le plus petit entier convenable est l'arrondi supérieur :

  $$h = \left\lceil \frac{\ln N}{\ln f} \right\rceil$$

::::

**Conclusion.** Une recherche lit $h = \lceil \ln N / \ln f \rceil$ pages d'index (nombre de pages, sans unité), puis la page de la ligne.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 10 sur les index en arbre](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch10_Tree_Index.pdf).

:::

## Demander son plan à la base

`EXPLAIN` affiche le plan prévu. `EXPLAIN ANALYZE` exécute vraiment la requête et ajoute les mesures :

```sql
EXPLAIN ANALYZE
SELECT avg(valeur) FROM mesure
WHERE machine_id = 12
  AND instant >= '2026-03-02' AND instant < '2026-03-03';
```

| Mot dans PostgreSQL | Ce que fait la base |
|---|---|
| `Seq Scan` | lit toute la table |
| `Index Scan` | passe par l'index, puis lit les lignes |
| `Index Only Scan` | trouve tout dans l'index |
| `Nested Loop` | pour chaque ligne d'un côté, cherche de l'autre |
| `Hash Join` | range un côté dans un dictionnaire, puis lit l'autre |

On compare d'abord deux nombres : les lignes **prévues** et les lignes **obtenues**. Un grand écart signale des statistiques périmées. La commande `ANALYZE mesure;` les remet à jour.

Attention : `EXPLAIN ANALYZE` devant un `DELETE` efface réellement. On l'entoure alors de `BEGIN` et `ROLLBACK`.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Regrouper et comparer<br/>(BAC+1)"] --> B["Transactions<br/>(BAC+2)"]
    B --> C["Index et requêtes rapides<br/>(BAC+2)"]
    C --> D["Bases orientées graphe<br/>(BAC+2)"]
```

Une requête [juste](sql-groupes-fenetres-vues.md) peut rester trop lente. Un index raccourcit aussi les [transactions](transactions-acces-simultanes.md) : une ligne trouvée vite est réservée moins longtemps. Les [bases orientées graphe](bases-orientees-graphe.md) répondent au cas où l'on enchaîne beaucoup de jointures.

# Exemple travaillé

**Combien de pages faut-il lire pour la moyenne d'une machine sur une journée ?** Un atelier compte 500 machines. Chacune envoie une mesure par minute. La table `mesure` contient 10 millions de lignes, soit environ deux semaines. Une page contient 100 lignes de la table, ou 200 entrées d'index.

**Étape 1, sans index.** La table occupe $10\,000\,000 / 100 = 100\,000$ pages. La base les lit toutes.

**Étape 2, les étages de l'index.** L'index porte sur `(machine_id, instant)`. Avec $N = 10^7$ et $f = 200$ :

$$h = \left\lceil \frac{\ln N}{\ln f} \right\rceil = \left\lceil \frac{16{,}12}{5{,}30} \right\rceil = \lceil 3{,}04 \rceil = 4$$

**Étape 3, les feuilles.** Une journée compte $24 \times 60 = 1\,440$ mesures. Elles occupent $1\,440 / 200 = 7{,}2$, soit 8 feuilles. On lit donc 3 pages pour descendre, puis 8 feuilles : 11 pages d'index.

**Étape 4, les lignes de la table.** Les mesures arrivent par minute, toutes machines mélangées. Une minute remplit 5 pages. Les 1 440 lignes de la machine 12 sont donc sur 1 440 pages différentes. Le total vaut $11 + 1\,440 = 1\,451$ pages.

**Étape 5, l'index couvrant.** On ajoute `valeur` dans l'index. La moyenne se calcule sans ouvrir la table :

```sql
CREATE INDEX mesure_couvrant
ON mesure (machine_id, instant) INCLUDE (valeur);
```

Si une page garde environ 200 entrées, il reste 11 pages à lire.

![Pages lues : 100 000 sans index, 1 451 avec l'index, 11 avec l'index couvrant](img/idx-lectures.svg)

**Sur le graphe.**

- **Échelle.** Chaque trait vertical vaut dix fois le précédent.
- **Barre rouge.** Toute la table.
- **Barre orange.** L'index trouve vite, mais les lignes sont éparpillées.
- **Barre verte.** Tout est dans l'index.
- **Interprétation.** Le premier index divise les lectures par 69 environ. Le second les divise encore par 132.

L'index couvrant suppose que PostgreSQL sache ces pages visibles par tous. Sa maintenance automatique (`VACUUM`) s'en charge. Sur une table très modifiée, quelques lectures s'ajoutent.

```python run
ROWS, ROWS_PER_PAGE, ENTRIES_PER_PAGE = 10_000_000, 100, 200
FOUND = 24 * 60


def levels(rows, fanout):
    """Smallest number of levels giving access to every row."""
    height, reachable = 1, fanout
    while reachable < rows:
        height, reachable = height + 1, reachable * fanout
    return height


def pages(rows, per_page):
    return -(-rows // per_page)                 # rounded up


def shown(number):
    return f"{number:,}".replace(",", " ")


full_scan = pages(ROWS, ROWS_PER_PAGE)
height = levels(ROWS, ENTRIES_PER_PAGE)
index_pages = height - 1 + pages(FOUND, ENTRIES_PER_PAGE)

print("sans index :", shown(full_scan), "pages")
print("étages de l'index :", height)
print("avec index :", shown(index_pages + FOUND), "pages")
print("index couvrant :", index_pages, "pages")
for rows in (1_000, 1_000_000, 1_000_000_000):
    print(shown(rows), "lignes :", levels(rows, ENTRIES_PER_PAGE), "étages")
```

# Pièges classiques

> **Piège classique** : indexer toutes les colonnes. **Copie fautive :** « Un index par colonne, comme ça tout est rapide. » **Diagnostic :** chaque ajout écrit partout, et la plupart de ces index ne servent jamais. **Correction :** partir des requêtes lentes et fréquentes, puis supprimer les index inutilisés.

> **Piège n°2** : inverser les colonnes. **Copie fautive :** « `(instant, machine_id)` ou `(machine_id, instant)`, c'est pareil. » **Diagnostic :** le tri suit d'abord la première colonne. **Correction :** l'égalité d'abord, l'intervalle ensuite.

> **Piège n°3** : tester sur une petite table. **Copie fautive :** « Avec mes 50 lignes, la base ignore l'index : il est cassé. » **Diagnostic :** la table tient dans une page, donc la lire en entier coûte moins cher. **Correction :** essayer avec un volume réaliste.

> **Piège n°4** : poser une fonction sur la colonne. **Copie fautive :** « `WHERE date(instant) = …` avec un index sur `instant`. » **Diagnostic :** la base doit calculer la date de chaque ligne. **Correction :** écrire un intervalle.

> **Piège n°5** : croire le plan prévu. **Copie fautive :** « `EXPLAIN` annonce 12 lignes, donc c'est rapide. » **Diagnostic :** c'est une estimation. **Correction :** `EXPLAIN ANALYZE`, puis comparer prévu et obtenu.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Petite table, grande table

**Difficulté : 1/5**

**Énoncé.** Une page contient 100 lignes de table ou 200 entrées d'index. On cherche une seule ligne par son numéro.

1. Table `atelier` de 80 lignes : combien de pages lues sans index, puis avec ?
2. Table `client` de 30 000 lignes : mêmes questions.
3. Que conclure ?

**Solution**

1. **Une page sans index.** Avec l'index, un étage, puis la page de la ligne : **2 pages**.
2. **Trois cents pages sans index**, car $30\,000 / 100 = 300$. Avec l'index, $200^2 = 40\,000$ dépasse 30 000 : deux étages, puis la ligne, soit **3 pages**.
3. **L'index ne sert à rien sur une table minuscule.** Il lit même une page de plus. Sur la table `client`, il divise les lectures par 100.

## Exercice 2 — Quelles requêtes profitent de l'index ?

**Difficulté : 2/5**

**Énoncé.** Le seul index utile est `(machine_id, instant)`. Pour chaque condition, dites si la base peut chercher directement dedans.

1. `machine_id = 12`
2. `machine_id = 12 AND instant >= '2026-03-02'`
3. `instant >= '2026-03-02'`
4. `valeur > 80`
5. `machine_id = 12 ORDER BY instant DESC LIMIT 10`

**Solution**

1. **Oui.** La première colonne suffit.
2. **Oui.** Égalité, puis intervalle : c'est le cas idéal.
3. **Non, en général.** La première colonne manque. Les lignes sont dispersées dans tout l'index.
4. **Non.** La colonne n'y figure pas.
5. **Oui, et sans tri.** Les entrées de la machine 12 sont déjà rangées par instant. La base lit les dix dernières et s'arrête.

**Un contrôle.** SQLite confirme ces réponses avec `EXPLAIN QUERY PLAN` : il affiche `SEARCH` pour les cas 1, 2 et 5, et `SCAN` pour les cas 3 et 4.

## Exercice 3 — Libérer la colonne

**Difficulté : 3/5**

**Énoncé.** Un index existe sur chaque colonne citée. Réécrivez ces conditions pour qu'il serve.

1. `extract(year FROM date_commande) = 2026`
2. `prix_ht * 1.2 <= 60`
3. `quantite + 5 > 20`
4. `date_commande + INTERVAL '30 days' < now()`

**Solution**

1. **Un intervalle d'un an :** `date_commande >= '2026-01-01' AND date_commande < '2027-01-01'`.
2. **On divise des deux côtés :** `prix_ht <= 50`, car $60 / 1{,}2 = 50$.
3. **On soustrait 5 :** `quantite > 15`.
4. **On déplace l'intervalle :** `date_commande < now() - INTERVAL '30 days'`.

**La méthode.** C'est la résolution d'une inéquation : on isole la colonne d'un côté. La base calcule alors l'autre côté une seule fois.

## Exercice 4 — Lire un plan

**Difficulté : 3/5**

**Énoncé.** Une page met 40 s à s'afficher. Voici son plan, simplifié. Il se lit du bas vers le haut.

![Lecture des commandes : 12 lignes prévues, 48 000 obtenues ; recherche du client par index répétée 48 000 fois ; puis tri de 48 000 lignes](img/idx-ex-plan.svg)

1. Où la base s'est-elle trompée ? De quel facteur ?
2. Quelle conséquence sur la jointure ?
3. Que faire en premier ?
4. La page n'affiche que 20 commandes. Quelle autre amélioration proposez-vous ?

**Solution**

1. **Sur la lecture des commandes.** Elle attendait 12 lignes et en a obtenu 48 000, soit 4 000 fois plus.
2. **La boucle imbriquée est un mauvais choix ici.** Chercher un client par index convient pour 12 commandes. La recherche se répète 48 000 fois.
3. **Mettre les statistiques à jour** avec `ANALYZE commande;`, puis relire le plan. Avec la bonne estimation, la base choisira sans doute une jointure par dictionnaire.
4. **Limiter tôt.** Un index sur la colonne de tri permet à `ORDER BY … LIMIT 20` de lire vingt commandes et de s'arrêter. Il reste alors vingt recherches de clients.

## Exercice 5 — Trois façons de joindre

**Difficulté : 4/5**

**Énoncé.** On joint $n = 100\,000$ commandes et $m = 5\,000$ clients. Chaque commande a un seul client.

1. **Boucle simple :** chaque commande est comparée à tous les clients. Combien de comparaisons ?
2. **Dictionnaire :** on range les clients par numéro, puis on lit les commandes. Combien de lignes manipulées ?
3. **Boucle avec index :** chaque recherche lit 3 pages. Combien de pages lues ?
4. On ne veut plus que les 20 commandes du jour, trouvées par un index. Quelle méthode devient la meilleure ?

**Solution**

1. **Cinq cents millions**, car $n \times m = 100\,000 \times 5\,000 = 5 \times 10^8$.
2. **Cent cinq mille**, car $n + m = 105\,000$. C'est environ 4 800 fois moins.
3. **Trois cent mille pages**, souvent les mêmes et déjà en mémoire.
4. **La boucle avec index.** Vingt recherches lisent 60 pages. Le dictionnaire obligerait à lire les 5 000 clients.

**La règle.** Le dictionnaire convient aux grands volumes, et la boucle avec index aux petites sélections. La base choisit seule, si ses estimations sont bonnes.

```python run
def nested_loop(orders, customers):
    """Compare every order with every customer."""
    steps, joined = 0, []
    for order, customer in orders:
        for number, name in customers:
            steps += 1
            if number == customer:
                joined.append((order, name))
    return steps, joined


def hash_join(orders, customers):
    """Store the customers by number, then read the orders once."""
    steps, by_number, joined = 0, {}, []
    for number, name in customers:
        steps += 1
        by_number[number] = name
    for order, customer in orders:
        steps += 1
        joined.append((order, by_number[customer]))
    return steps, joined


customers = [(number, f"client {number}") for number in range(50)]
orders = [(order, order * 7 % 50) for order in range(1000)]
slow_steps, slow = nested_loop(orders, customers)
fast_steps, fast = hash_join(orders, customers)
print("boucle simple :", slow_steps, "comparaisons")
print("dictionnaire :", fast_steps, "lignes manipulées")
print("mêmes résultats :", slow == fast)
```

## Exercice 6 — Le ménage dans les index

**Difficulté : 4/5**

**Énoncé.** La table `mesure` a 10 millions de lignes et reçoit 2 000 lignes par seconde. Elle porte 6 index. Chaque entrée d'index occupe environ 40 octets. Le suivi montre que 4 index n'ont pas servi depuis trois mois.

1. Combien d'écritures par seconde, dans la table et les index ?
2. Quelle place occupent les index ?
3. Que gagne-t-on en supprimant les 4 index ?
4. Quelles vérifications faire avant ?

**Solution**

1. **Quatorze mille**, car chaque ligne s'écrit dans la table et dans 6 index : $2\,000 \times (1 + 6) = 14\,000$.
2. **Deux gigaoctets et demi environ.** Un index occupe $10^7 \times 40 = 4 \times 10^8$ octets, soit 0,4 Go. Les six font 2,4 Go.
3. **Plus de la moitié des écritures.** Il en reste $2\,000 \times (1 + 2) = 6\,000$, soit 57 % de moins. On libère 1,6 Go.
4. **Trois vérifications.** L'index garantit-il une unicité ? Sert-il à un bilan annuel, invisible sur trois mois ? Est-il utilisé sur une copie de la base réservée à la lecture ?

**À savoir.** `DROP INDEX CONCURRENTLY` supprime un index sans bloquer les écritures. On garde l'ordre de création sous la main, pour pouvoir le refaire.

## Exercice 7 — À partir de quand tout lire ? (exercice pivot : fonctions affines)

**Difficulté : 5/5**

**Énoncé.** PostgreSQL compare les plans avec des coûts, sans unité. Par défaut, lire une page à la suite coûte 1, et une page prise au hasard coûte 4. Traiter une ligne coûte 0,01, une entrée d'index 0,005, et une comparaison 0,0025.

La table compte $P = 100\,000$ pages et $N = 10^7$ lignes. La requête en trouve $k$. On néglige la descente dans l'index, et l'on suppose chaque ligne trouvée sur une page différente.

**Rappel.** Le cours [proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) compare une droite et une fonction constante par leur point commun.

1. Exprimez le coût $C_T$ du parcours complet, puis le coût $C_I(k)$ par l'index.
2. Démontrez l'expression du seuil $k_0$ où les deux se valent. Calculez-le.
3. Les lignes trouvées se suivent maintenant sur le disque, à 100 par page. Que devient le seuil ?
4. Que penser de la règle « un index, c'est toujours mieux » ?

**Solution**

:::: calcul Les deux coûts
- [3] Le parcours complet lit $P$ pages à la suite, puis traite et compare $N$ lignes.
- [2] $C_T = 100\,000 \times 1 + 10^7 \times (0{,}01 + 0{,}0025) = 225\,000$.
- [3] Par l'index, chaque ligne trouvée demande une page au hasard, une entrée, une comparaison et un traitement.
- [4] On additionne : $c = 4 + 0{,}005 + 0{,}0025 + 0{,}01 = 4{,}0175$ par ligne.
- [1] Le coût est proportionnel au nombre de lignes trouvées :

  $$C_I(k) = 4{,}0175\,k$$

::::

::: demonstration

**Données.** Un parcours complet de coût constant $C_T$. Un accès par index de coût $C_I(k) = c\,k$, avec $c > 0$.

**On cherche.** Le seuil $k_0$ sous lequel l'index est le moins cher.

**Raisonnement.** Démonstration directe : on compare une fonction linéaire et une constante.

:::: calcul Trouver le point commun
- [3] L'index est préférable quand $C_I(k) < C_T$.
- [4] On remplace : $c\,k < C_T$.
- [4] Comme $c$ est positif, la division garde le sens : $k < C_T / c$.
- [1] Les deux coûts sont égaux au seuil :

  $$k_0 = \frac{C_T}{c}$$

::::

**Conclusion.** L'index est le moins cher pour moins de $C_T / c$ lignes trouvées (nombre de lignes, sans unité).

:::

Ici, $k_0 = 225\,000 / 4{,}0175 \approx 56\,000$ lignes, soit 0,56 % de la table.

:::: calcul Quand les lignes se suivent
- [3] Cent lignes partagent une page, lue à la suite. La page coûte donc $1 / 100 = 0{,}01$ par ligne.
- [2] Le coût par ligne devient $c' = 0{,}01 + 0{,}0175 = 0{,}0275$.
- [4] On applique la même formule : $k_0' = 225\,000 / 0{,}0275$.
- [1] Le seuil devient :

  $$k_0' \approx 8{,}2 \times 10^6$$

::::

Cela représente 82 % de la table.

![Coût selon le nombre de lignes trouvées : 225 000 pour la table entière, dépassé vers 56 000 lignes si elles sont dispersées, loin d'être atteint si elles sont voisines](img/idx-ex-seuil.svg)

**Sur le graphe.**

- **Trait rouge.** Lire toute la table coûte toujours autant.
- **Trait orange.** Des lignes dispersées : l'index devient trop cher vers 56 000 lignes.
- **Trait vert.** Des lignes voisines : l'index reste presque gratuit.
- **Interprétation.** Le rangement des lignes compte autant que leur nombre.

4. **La règle est fausse.** L'index gagne pour une petite part de la table, ou pour des lignes rangées ensemble. Quand la base l'ignore, elle a souvent raison.

Ce modèle est volontairement simple. PostgreSQL tient aussi compte des pages déjà lues et du rangement réel des lignes. Le vrai seuil est donc un peu plus haut.

```python run
PAGES, ROWS, ROWS_PER_PAGE = 100_000, 10_000_000, 100
NEXT_PAGE, RANDOM_PAGE = 1.0, 4.0
PER_ROW, PER_ENTRY, PER_TEST = 0.01, 0.005, 0.0025

full_scan = PAGES * NEXT_PAGE + ROWS * (PER_ROW + PER_TEST)
cpu = PER_ROW + PER_ENTRY + PER_TEST
scattered = RANDOM_PAGE + cpu
grouped = NEXT_PAGE / ROWS_PER_PAGE + cpu

print("table entière :", f"{full_scan:,.0f}".replace(",", " "))
for name, cost in (("lignes dispersées", scattered),
                   ("lignes voisines", grouped)):
    threshold = full_scan / cost
    share = f"{100 * threshold / ROWS:.2f}".replace(".", ",")
    print(f"{name} : seuil {threshold:,.0f}".replace(",", " "),
          f"lignes, soit {share} %")
```

**Ce que cela représente.**

- **Données.** Le coût de la table entière $C_T$ et le coût par ligne $c$.
- **Méthode.** On calcule $k_0 = C_T / c$.
- **Résultat.** Pour des lignes dispersées, $k_0 \approx 56\,000$ lignes. Pour des lignes voisines, $k_0' \approx 8{,}2 \times 10^6$ lignes.
- **Interprétation.** Un index sert à trouver peu de lignes. Pour un bilan sur toute la table, on la lit.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi un arbre B a-t-il si peu d'étages ?
2. Quel index pour `WHERE client_id = 7 AND date_commande >= '2026-01-01'` ?
3. Pourquoi `date(instant) = '2026-03-02'` empêche-t-il la recherche directe ?
4. Quels deux nombres compare-t-on d'abord dans `EXPLAIN ANALYZE` ?
5. Une transaction cherche une ligne sans index avant de la modifier. Pourquoi gêne-t-elle davantage les autres ?

**Solution**

1. **Chaque page mène à des centaines d'autres.** À revoir : [Combien d'étages ?](#combien-d-etages).
2. **`(client_id, date_commande)`**, l'égalité avant l'intervalle. À revoir : [Choisir l'ordre des colonnes](#choisir-l-ordre-des-colonnes).
3. **L'index est trié sur l'instant, et non sur le résultat de la fonction.** À revoir : [Laisser la colonne seule](#laisser-la-colonne-seule).
4. **Les lignes prévues et les lignes obtenues.** À revoir : [Demander son plan à la base](#demander-son-plan-a-la-base).
5. **Elle dure plus longtemps, donc elle garde ses verrous plus longtemps.** À revoir : [transactions et accès simultanés](transactions-acces-simultanes.md).

## L'essentiel

- Sans index, la base lit toute la table. Avec un index, elle descend quelques étages.
- Un index se paie à chaque écriture.
- L'égalité d'abord, l'intervalle ensuite.
- La colonne reste seule d'un côté de la comparaison.
- On mesure avec `EXPLAIN ANALYZE` avant et après chaque changement.
- Deux formules pour décider :
  - $\boldsymbol{h = \left\lceil \dfrac{\ln N}{\ln f} \right\rceil}$ étages
  - $\boldsymbol{k_0 = \dfrac{C_T}{c}}$ lignes au plus
- Image mentale : l'index à la fin d'un livre. Il fait gagner du temps pour un mot, et ne sert à rien pour lire tout le livre.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Accélérer une recherche | `CREATE INDEX … ON table (colonne)` | Créer un index |
| Filtrer sur deux colonnes | égalité, puis intervalle | Choisir l'ordre des colonnes |
| Filtrer sur une journée | `>= début AND < lendemain` | Laisser la colonne seule |
| Éviter de lire la table | `INCLUDE (colonne demandée)` | Exemple travaillé |
| Voir la méthode choisie | `EXPLAIN ANALYZE` | Demander son plan |
| Corriger une estimation | `ANALYZE table;` | Exercice 4 |
| Accélérer une jointure | index sur la clé étrangère | Créer un index |
| Alléger les écritures | supprimer les index inutilisés | Exercice 6 |
| Savoir si l'index est rentable | $k_0 = C_T / c$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Documentation de PostgreSQL : les index en arbre B](https://www.postgresql.org/docs/current/btree.html)
- [Documentation de PostgreSQL : les index sur plusieurs colonnes](https://www.postgresql.org/docs/current/indexes-multicolumn.html) : ordre des colonnes, saut de valeurs.
- [Documentation de PostgreSQL : lire un plan d'exécution](https://www.postgresql.org/docs/current/using-explain.html)
- [Documentation de PostgreSQL : les coûts utilisés par le planificateur](https://www.postgresql.org/docs/current/runtime-config-query.html) : valeurs de l'exercice 7.
- [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 10](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch10_Tree_Index.pdf) : hauteur d'un arbre B.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Documentation de SQLite : le planificateur de requêtes](https://www.sqlite.org/queryplanner.html) : une explication pas à pas, avec des dessins.
- [Vidéos : index et plan d'exécution en SQL (YouTube)](https://www.youtube.com/results?search_query=index+sql+explain+plan+execution)
