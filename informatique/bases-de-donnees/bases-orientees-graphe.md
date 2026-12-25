---
id: Timmy-INF-BDD-BORI-001
titre: Bases orientées graphe : nœuds, relations et requêtes Cypher
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, base de données, base orientée graphe, Neo4j, Cypher, GQL, graphe de propriétés, SGBD]
metiers: [Automatisme, Développement avec l'IA]
ordre: 2
resume: Qui connaît quelqu'un qui connaît Zoé ? Dans quelles machines a fini ce lot de métal défectueux ? Ces questions suivent des liens, de proche en proche. Ce cours présente des bases qui rangent directement les liens, apprend à dessiner la question pour la poser, et montre quand une base classique reste le bon choix.
---

> **Fil rouge Bases de données** · **Vient de** : [jointures en langage de requêtes](jointures-sql.md), [modéliser des relations avec des graphes](../../mathematiques/fil-6-graphes-reseaux/graphes-modeles-relations.md) · **Sert à** : [graphes de connaissance](graphes-de-connaissance.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 2 « Optimiser une base de données, interagir avec une application et mettre en œuvre la sécurité » ; « AC24.04 : Manipuler des données hétérogènes »

**À la fin de ce cours, vous saurez :**

- lire et écrire un motif, puis suivre des liens sur plusieurs pas (exercices 1 et 2) ;
- prévoir le nombre de chemins et le temps d'une requête (exercices 3, 5 et 6) ;
- transformer des tables en graphe (exercice 4) ;
- choisir entre base relationnelle et base graphe (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Le langage Cypher](#le-langage-cypher), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Ranger les liens, pas seulement les objets

Dans une base relationnelle, une relation entre deux objets n'existe qu'au moment de la requête : la jointure recolle deux tables en comparant des clés. Une **base orientée graphe** range au contraire chaque relation comme un objet à part entière.

Elle reprend le vocabulaire des [graphes du fil 6](../../mathematiques/fil-6-graphes-reseaux/graphes-modeles-relations.md) :

- **Nœuds.** Les objets : un technicien, une machine. Chaque nœud porte une ou plusieurs **étiquettes**, comme `Technicien` ou `Machine`.
- **Relations.** Les liens, toujours orientés et nommés : `INTERVIENT_SUR`, `ALIMENTE`.
- **Propriétés.** Des valeurs posées sur les nœuds ou sur les relations : le nom d'une machine, la durée d'une intervention.

Ce modèle s'appelle un **graphe de propriétés**. C'est celui de Neo4j, de Memgraph ou de TigerGraph.

![Les mêmes données en graphe : nœuds Technicien Alice et Bilal, nœuds Machine Scie, Tour, Presse ; relations INTERVIENT_SUR portant la durée (Alice-Tour 3,5 h, Alice-Presse 1,5 h, Bilal-Presse 2,0 h, Bilal-Scie 0,5 h) ; relations ALIMENTE Scie vers Tour vers Presse](img/bdg-modele.svg)

**Sur le schéma.**

- **Nœuds verts.** Les techniciens ; **nœuds bleus**, les machines.
- **Flèches orange.** Les interventions, devenues des relations qui portent leur durée.
- **Flèches violettes.** Le flux de production, que la base relationnelle rangeait dans une table Flux à part.
- **Interprétation.** La table Intervention de la [base relationnelle](bases-relationnelles-sql.md) a disparu : chaque ligne est devenue une flèche.

::: facile
Une **base orientée graphe** range les objets et leurs liens.
Les objets sont des **nœuds**.
Les liens sont des **relations**, avec une flèche et un nom.
Les nœuds et les relations portent des **propriétés**, comme un nom ou une durée.
:::

## Pourquoi c'est rapide pour les parcours

Chaque nœud garde la liste de ses voisins directs, comme la liste d'adjacence d'un graphe. Pour aller d'un nœud à son voisin, la base suit un lien déjà rangé. Elle n'a pas à chercher une clé dans un index.

Le coût d'un pas dépend donc du **nombre de voisins** du nœud, et non de la taille de toute la base. Une jointure, elle, consulte un index dont la taille grandit avec la table.

C'est la différence entre demander son chemin à un voisin et ouvrir l'annuaire du pays à chaque pas.

::: facile
Chaque nœud garde la liste de ses voisins.
Pour aller au voisin, la base suit le lien.
Le temps dépend du nombre de voisins.
La taille de toute la base compte peu.
:::

## Le vocabulaire

| Terme | Définition | Exemple dans l'atelier |
|---|---|---|
| nœud | objet du graphe | la machine Presse |
| étiquette | catégorie d'un nœud | `:Machine` |
| relation | lien orienté et nommé entre deux nœuds | `(Alice)-[:INTERVIENT_SUR]->(Tour)` |
| propriété | valeur portée par un nœud ou une relation | `duree_h: 3.5` |
| motif | dessin de nœuds et de relations que la requête cherche | technicien → machine |
| chemin de longueur variable | suite de relations d'un même type, sur plusieurs pas | `-[:ALIMENTE*1..3]->` |

::: facile
Nœud : un objet.
Relation : une flèche entre 2 objets.
Motif : le petit dessin que l'on cherche.
:::

# Le langage Cypher

## Dessiner le motif cherché

Cypher, le langage de Neo4j, s'écrit presque comme un dessin. Un nœud est entre parenthèses, une relation entre crochets dans une flèche. Pour les machines où Alice est intervenue :

```cypher
MATCH (t:Technicien {nom: "Alice"})-[i:INTERVIENT_SUR]->(m:Machine)
RETURN m.nom, i.duree_h;
```

La même question en SQL (Structured Query Language) demandait deux jointures (voir [bases relationnelles et SQL](bases-relationnelles-sql.md)). Ici, on décrit seulement le motif, sans clé.

::: facile
On dessine ce que l'on cherche.
Un objet est entre parenthèses.
Un lien est une flèche.
:::

## Suivre des chemins de longueur variable

Pour toutes les machines en aval de la scie, à un, deux ou trois pas :

```cypher
MATCH (s:Machine {nom: "Scie"})-[:ALIMENTE*1..3]->(aval:Machine)
RETURN DISTINCT aval.nom;
```

Le `*1..3` remplace les [auto-jointures](jointures-sql.md) du cours SQL. Sans borne (`*`), la base suit les liens aussi loin qu'ils vont. Les versions récentes de Neo4j acceptent aussi l'écriture `-[:ALIMENTE]->{1,3}`, proche de la norme.

Dans un même motif, Cypher ne reprend jamais deux fois la même relation. Une boucle ne le fait donc pas tourner sans fin, mais le nombre de chemins peut rester énorme.

Pour connaître seulement les nœuds atteints, un [parcours de graphe](../../mathematiques/fil-6-graphes-reseaux/graphes-parcours-largeur-profondeur.md) suffit. Il marque chaque nœud déjà vu, et son travail reste petit :

$$R \leq m$$

Ici, $R$ est le nombre de relations lues et $m$ le nombre total de relations du graphe.

::: demonstration Un parcours lit chaque relation une fois au plus

**Données.** Un graphe orienté de $m$ relations. Un parcours marque chaque nœud à sa première visite et lit une seule fois les relations qui en partent. On note $\text{sortants}(v)$ le nombre de relations qui partent du nœud $v$.

**On cherche.** Une limite au nombre $R$ de relations lues.

**Raisonnement.** Démonstration directe : on additionne les lectures nœud par nœud.

:::: calcul Total des lectures
- [3] Un nœud visité $v$ coûte $\text{sortants}(v)$ lectures. En additionnant sur les nœuds visités :

  $$R = \sum_{v \text{ visité}} \text{sortants}(v)$$

- [4] Ajouter les nœuds non visités ne peut pas diminuer la somme.
- [4] Chaque relation part d'un seul nœud. La somme sur tous les nœuds compte donc chaque relation une fois : elle vaut $m$.
- [1] On obtient :

  $$R \leq m$$

::::

**Conclusion.** Le travail d'un parcours ne dépasse jamais le nombre de relations, même quand les chemins se comptent en millions (nombre sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 423](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : la somme des degrés sortants vaut le nombre d'arcs.

:::

::: facile
L'étoile permet de suivre plusieurs flèches.
`1..3` veut dire : de 1 à 3 flèches.
On fixe toujours une limite.
:::

## Compter les chemins

Si chaque nœud a $d$ voisins, le nombre de chemins de $p$ pas qui partent d'un nœud vaut :

$$N_p = d^{\,p}$$

::: demonstration Nombre de chemins de p pas

**Données.** Un graphe où chaque nœud a exactement $d$ relations sortantes. Un chemin peut ici repasser par un nœud déjà vu.

**On cherche.** Le nombre $N_p$ de chemins de $p$ pas à partir d'un nœud donné.

**Raisonnement.** Démonstration par récurrence : on passe de $p$ pas à $p + 1$ pas.

:::: calcul Un pas de plus
- [3] Départ : zéro pas, un seul chemin, rester sur place. Donc $N_0 = 1 = d^{\,0}$.
- [4] Supposons $N_p = d^{\,p}$. Un chemin de $p + 1$ pas est un chemin de $p$ pas, suivi d'une relation parmi $d$.
- [4] Chaque chemin de $p$ pas en donne donc $d$ nouveaux, tous différents : $N_{p+1} = d \times N_p = d \times d^{\,p}$.
- [1] La formule reste vraie au pas suivant :

  $$N_{p+1} = d^{\,p+1}$$

::::

**Conclusion.** Le nombre de chemins est multiplié par $d$ à chaque pas (nombre sans unité). C'est un maximum pour Cypher, qui refuse de reprendre une relation.

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 429](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : même décomposition, un chemin puis un pas de plus.

:::

![Pour cinquante contacts, le nombre de chemins passe de cinquante à trois cents millions en cinq pas ; le nombre de relations du réseau reste à cinquante millions](img/bdo-chemins.svg)

**Sur le graphique.**

- **Échelle.** Chaque trait horizontal multiplie le nombre par 10.
- **Ligne orange.** Le nombre de chemins, multiplié par 50 à chaque pas.
- **Ligne verte.** Les 50 millions de relations d'un réseau d'un million de personnes : un parcours n'en lit jamais plus.
- **Interprétation.** Au cinquième pas, la ligne orange passe au-dessus : copier tous les chemins coûte plus cher que lire tout le réseau.

::: facile
Chaque personne a 50 contacts.
Au 2e pas, on compte déjà 2 500 chemins.
À chaque pas, on multiplie encore par 50.
:::

## Les autres langages

Les articles de Smals Research recensent plusieurs outils, tous conformes aux propriétés ACID (atomicité, cohérence, isolation, durabilité) des transactions :

- **Cypher.** Neo4j et Memgraph (Memgraph garde tout en mémoire vive).
- **AQL** (ArangoDB Query Language). ArangoDB, une base multi-modèle (graphe, documents, clé-valeur).
- **GSQL** (Graph SQL). TigerGraph, pour les très grands graphes.
- **Gremlin.** Le langage d'Apache TinkerPop, utilisé par JanusGraph, Amazon Neptune ou Azure Cosmos DB (DataBase, base de données).
- **SPARQL.** Pour les graphes RDF (Resource Description Framework), vus dans le cours sur les [graphes de connaissance](graphes-de-connaissance.md).

L'ISO (Organisation internationale de normalisation) et l'IEC (Commission électrotechnique internationale) publient ensemble des normes. Depuis 2024, leur norme ISO/IEC 39075 définit **GQL** (Graph Query Language), un langage commun pour les graphes de propriétés, très proche de Cypher.

::: facile
Chaque marque de base a son langage.
Une norme mondiale existe depuis 2024.
Elle ressemble beaucoup à Cypher.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Bases relationnelles<br/>et SQL (Tle)"] --> B["Jointures SQL<br/>(BAC+1)"]
    B --> C["Bases orientées graphe<br/>(BAC+2)"]
    G["Graphes et parcours<br/>(mathématiques)"] --> C
    C --> D["Graphes de connaissance<br/>(BAC+3)"]
```

Une [auto-jointure](jointures-sql.md) suit un lien d'un pas. Ce cours traite les questions qui en suivent plusieurs, sans savoir combien.

Il prend ses outils aux mathématiques : les [graphes](../../mathematiques/fil-6-graphes-reseaux/graphes-modeles-relations.md) et leurs [parcours](../../mathematiques/fil-6-graphes-reseaux/graphes-parcours-largeur-profondeur.md). Les [graphes de connaissance](graphes-de-connaissance.md) ajoutent ensuite un sens précis à chaque lien.

# Exemple travaillé

**Combien de travail pour trouver les amis d'amis ?** Un réseau compte un million de personnes, et chacune a en moyenne 50 contacts. On cherche les contacts jusqu'à la profondeur $p$. Un ami d'ami est à la profondeur 2.

**Étape 1, compter les personnes atteintes.** Avec $d = 50$, la formule des chemins donne :

$$N_p \approx d^{\,p} = 50^p$$

**Étape 2, les valeurs.** On calcule pour $p = 2$ à $5$ :

$$50^2 = 2\,500 \qquad 50^3 = 125\,000 \qquad 50^4 = 6\,250\,000 \qquad 50^5 = 312\,500\,000$$

Dès $p = 4$, on dépasse le million de personnes : on retombe sur les mêmes, des milliers de fois.

**Étape 3, les temps mesurés.** Une étude citée par Smals Research a comparé un SGBD (système de gestion de bases de données) relationnel et Neo4j sur ce réseau :

| Profondeur | SGBD relationnel | Neo4j |
|---|---|---|
| 2 | 0,016 s | 0,010 s |
| 3 | 30,3 s | 0,168 s |
| 4 | 1 543,5 s | 1,359 s |
| 5 | non terminé | 2,132 s |

**Étape 4, conclure.** À la profondeur 2, les deux se valent. À partir de 3, chaque jointure de plus multiplie le temps du SGBD, alors que la base graphe ne fait que suivre des listes de voisins. Ces chiffres viennent d'une seule étude ancienne : ils donnent un ordre de grandeur, pas une règle.

```python run
CONTACTS = 50
SQL_TIMES = {2: 0.016, 3: 30.267, 4: 1543.505}
GRAPH_TIMES = {2: 0.010, 3: 0.168, 4: 1.359}

for depth in range(2, 6):
    paths = f"{CONTACTS ** depth:,}".replace(",", " ")
    print(f"Profondeur {depth} : environ {paths} chemins")
for depth, seconds in SQL_TIMES.items():
    ratio = f"{seconds / GRAPH_TIMES[depth]:.1f}".replace(".", ",")
    print(f"Profondeur {depth} : relationnel {ratio} fois plus lent")
```

![Temps de réponse pour trouver les amis d'amis jusqu'à la profondeur 2 à 5 dans un réseau d'un million de personnes, échelle logarithmique : SGBD relationnel 0,016 s, 30,3 s, 1 543,5 s, non terminé ; Neo4j 0,010 s, 0,168 s, 1,359 s, 2,132 s (étude citée par Smals Research, 2017)](img/bdg-profondeur.svg)

**Sur le graphique.**

- **Échelle.** Chaque graduation multiplie le temps par 10 : sans cela, les barres de Neo4j seraient invisibles.
- **Barres bleues.** Le SGBD gagne environ trois graduations entre les profondeurs 2 et 3.
- **Barres orange.** Neo4j reste sous 3 secondes jusqu'à la profondeur 5.
- **Interprétation.** Plus la question traverse de relations, plus l'écart se creuse.

# Pièges classiques

> **Piège classique** : croire qu'une base graphe est toujours plus rapide. **Copie fautive :** « On passe la paie en graphe, ce sera plus rapide. » **Diagnostic :** un total lit toute une table, sans suivre de liens. **Correction :** totaux et moyennes restent dans la base relationnelle.

> **Piège n°2** : demander tous les chemins sans borne. **Copie fautive :** « `-[:ALIMENTE*]->` ». **Diagnostic :** le nombre de chemins peut doubler à chaque étape (exercice 5). **Correction :** on borne la longueur, par exemple `*1..4`, ou l'on cherche le plus court chemin.

> **Piège n°3** : oublier `DISTINCT`. **Copie fautive :** « 13 lignes, donc 13 éléments touchés. » **Diagnostic :** la réponse a une ligne par chemin, pas par nœud (exercice 7). **Correction :** `RETURN DISTINCT` garde chaque nœud une seule fois.

> **Piège n°4** : écrire les propriétés au hasard. **Copie fautive :** « `duree` ici, `duree_h` là. » **Diagnostic :** la base ne signale rien, et la moitié des durées manque dans les réponses. **Correction :** une liste de noms fixée d'avance, et des contraintes d'unicité.

> **Piège n°5** : se tromper de sens. **Copie fautive :** « `(m:Machine)-[:INTERVIENT_SUR]->(t:Technicien)` ». **Diagnostic :** la flèche va du technicien vers la machine ; la réponse est vide, sans erreur. **Correction :** relire le motif comme une phrase : « Alice intervient sur le tour ».

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire et écrire un motif

**Difficulté : 1/5**

**Énoncé.** On reprend le graphe de l'atelier.

1. Dites en français ce que cherche `(t:Technicien)-[:INTERVIENT_SUR]->(m:Machine {nom: "Scie"})`.
2. Écrivez la requête qui donne les techniciens intervenus sur la presse, avec la durée.
3. Quelle est sa réponse ?

**Solution**

1. **Les techniciens intervenus sur la scie.** Ici, il n'y a que Bilal.
2. **La requête.** On fixe le nom de la machine et l'on donne un nom à la relation, `i`, pour lire sa durée :

```cypher
MATCH (t:Technicien)-[i:INTERVIENT_SUR]->(m:Machine {nom: "Presse"})
RETURN t.nom, i.duree_h;
```

3. **Deux lignes.** Bilal avec 2,0 h, et Alice avec 1,5 h.

## Exercice 2 — Les collègues d'Alice

**Difficulté : 2/5**

**Énoncé.** On cherche les techniciens intervenus sur au moins une machine où Alice est aussi intervenue.

1. Dessinez le motif, puis écrivez la requête.
2. Pourquoi faut-il `DISTINCT` ?
3. Combien de jointures la même question demande-t-elle en SQL ?

**Solution**

1. **Le motif.** Il part d'Alice, passe par la machine commune, puis revient vers un autre technicien :

```cypher
MATCH (a:Technicien {nom: "Alice"})-[:INTERVIENT_SUR]->(m:Machine)
      <-[:INTERVIENT_SUR]-(collegue:Technicien)
WHERE collegue <> a
RETURN DISTINCT collegue.nom;
```

La réponse est Bilal : ils sont tous deux intervenus sur la presse.

2. **Pour éviter les répétitions.** Un collègue présent sur trois machines communes apparaîtrait trois fois.
3. **Trois.** On joint le technicien Alice à ses interventions, puis aux interventions sur la même machine, puis aux noms des collègues.

```python run
VISITS = [("Alice", "Tour"), ("Bilal", "Presse"),
          ("Alice", "Presse"), ("Bilal", "Scie")]

alice_machines = {machine for name, machine in VISITS if name == "Alice"}
colleagues = {name for name, machine in VISITS
              if machine in alice_machines and name != "Alice"}
print("Machines d'Alice :", ", ".join(sorted(alice_machines)))
print("Collègues :", ", ".join(sorted(colleagues)))
```

## Exercice 3 — Une nouvelle dans le lycée

**Difficulté : 2/5**

**Énoncé.** Dans un lycée de 1 200 élèves, chacun a 6 contacts. Un élève apprend une nouvelle et la dit à ses contacts, qui la disent aux leurs, et ainsi de suite.

1. Combien de personnes au plus sont prévenues en exactement 3 étapes ?
2. Combien au plus en 1, 2 ou 3 étapes ?
3. Tout le lycée peut-il être prévenu en 3 étapes ? En 4 ?
4. Pourquoi dit-on « au plus » ?

**Solution**

:::: calcul Personnes prévenues au plus
- [3] Avec $d$ contacts chacun, l'étape $p$ prévient au plus $d^p$ personnes. On note $T_p$ le total des étapes 1 à $p$.
- [2] Étape 3 : $6^3 = 216$ personnes au plus.
- [4] On additionne les étapes : $T_3 = 6 + 36 + 216 = 258$.
- [4] Il y a 1 199 élèves à prévenir. Or $258 < 1\,199$ : trois étapes ne suffisent pas.
- [1] Avec une étape de plus, le total permet de l'atteindre :

  $$T_4 = 258 + 6^4 = 258 + 1\,296 = 1\,554$$

::::

**Le sens de « au plus ».** Deux amis ont souvent des contacts communs. La même personne reçoit alors la nouvelle deux fois, et l'on prévient moins de monde. Quatre étapes sont donc un minimum, pas une promesse.

## Exercice 4 — Passer des tables au graphe

**Difficulté : 3/5**

**Énoncé.** Un magasin en ligne range ses données dans quatre tables :

| Table | Lignes | Clés étrangères | Autre colonne |
|---|---|---|---|
| Client | 50 | aucune | nom |
| Produit | 200 | aucune | nom |
| Commande | 300 | `client_id` | date |
| LigneCommande | 900 | `commande_id`, `produit_id` | quantité |

1. Quelles tables deviennent des nœuds ? Laquelle devient une relation ?
2. Combien y a-t-il de nœuds et de relations ?
3. Où ranger la quantité ?
4. Écrivez la requête « quels clients ont acheté le même produit que Zoé ? ».

**Solution**

1. **Trois sortes de nœuds.** Client, Produit et Commande sont des objets. LigneCommande ne fait que relier une commande à un produit : elle devient la relation `CONTIENT`.

:::: calcul Nœuds et relations
- [3] Chaque ligne d'une table d'objets donne un nœud. Chaque clé étrangère remplie d'un objet donne une relation. Chaque ligne d'une table de lien donne une relation.
- [2] Nœuds : $50 + 200 + 300 = 550$.
- [4] La clé `client_id` donne 300 relations `PASSE`, une par commande. La table de lien donne 900 relations `CONTIENT`.
- [1] Le nombre de relations vaut :

  $$m = 300 + 900 = 1\,200$$

::::

3. **Sur la relation `CONTIENT`.** La quantité dépend à la fois de la commande et du produit.
4. **La requête.** Le motif passe par le produit commun :

```cypher
MATCH (z:Client {nom: "Zoé"})-[:PASSE]->()-[:CONTIENT]->(p:Produit)
MATCH (p)<-[:CONTIENT]-()<-[:PASSE]-(autre:Client)
WHERE autre <> z
RETURN DISTINCT autre.nom;
```

Les parenthèses vides `()` désignent un nœud dont on n'a pas besoin de parler, ici la commande.

## Exercice 5 — Les chemins qui doublent

**Difficulté : 3/5**

**Énoncé.** Une ligne de production enchaîne $k$ étapes. À chaque étape, deux machines identiques sont montées côte à côte : la pièce passe par l'une ou par l'autre, puis rejoint un convoyeur commun.

![Trois losanges à la suite : de chaque convoyeur partent deux flèches vers deux machines, qui rejoignent le convoyeur suivant ; dix nœuds, douze relations, huit chemins](img/bdo-losanges.svg)

**Sur le schéma.**

- **Ronds bleus.** Les convoyeurs, un de plus que le nombre d'étapes.
- **Ronds orange.** Les machines, deux par étape.
- **Interprétation.** Le dessin grandit doucement, mais le nombre de trajets possibles double à chaque étape.

1. Combien y a-t-il de nœuds, de relations et de chemins du début à la fin ?
2. Calculez ces nombres pour $k = 3$, puis pour $k = 20$.
3. Que se passe-t-il si une requête demande tous les chemins ? Que demander à la place ?

**Solution**

:::: calcul Nœuds, relations et chemins
- [3] Chaque étape ajoute deux machines et un convoyeur, après le premier convoyeur : $n = 3k + 1$ nœuds. Elle ajoute quatre relations : $m = 4k$.
- [4] À chaque étape, il y a deux choix, quels que soient les choix précédents : $C_k = 2^k$ chemins.
- [2] Pour $k = 3$ : 10 nœuds, 12 relations et 8 chemins.
- [1] Pour $k = 20$ : 61 nœuds, 80 relations, mais

  $$C_{20} = 2^{20} = 1\,048\,576 \text{ chemins}$$

::::

**Tous les chemins.** La base doit écrire plus d'un million de lignes pour un graphe de 61 nœuds. On demande plutôt les nœuds atteints, une fois chacun, ou le plus court chemin.

```python run
def count_paths(steps):
    """Count the paths by adding, machine after machine."""
    paths = 1                      # one way to stand on the first conveyor
    for _ in range(steps):
        left = right = paths       # each machine receives every path
        paths = left + right       # both join on the next conveyor
    return paths


for steps in (3, 10, 20):
    nodes, relations = 3 * steps + 1, 4 * steps
    text = f"{count_paths(steps):,}".replace(",", " ")
    print(f"{steps} étapes : {nodes} nœuds, {relations} relations, "
          f"{text} chemins")
```

## Exercice 6 — Le temps de la cinquième jointure

**Difficulté : 4/5**

**Énoncé.** On reprend les mesures de l'[exemple travaillé](#exemple-travaille). Le réseau a un million de personnes, avec 50 contacts chacune.

1. Par combien le temps du SGBD relationnel est-il multiplié entre les profondeurs 3 et 4 ? Comparez au nombre de contacts.
2. Estimez son temps à la profondeur 5. Pourquoi l'étude écrit-elle « non terminé » ?
3. Combien de relations le réseau compte-t-il ? Comparez à $50^5$.
4. Expliquez pourquoi le temps de Neo4j grandit si peu de 4 à 5.

**Solution**

:::: calcul Une jointure de plus
- [3] Si chaque jointure multiplie les lignes par $d$, le temps suit la même règle : $t_{p+1} \approx d\,t_p$.
- [2] Mesuré : $1\,543{,}5 / 30{,}3 \approx 51$. C'est très proche des 50 contacts.
- [4] On garde donc $d = 50$ pour l'étape suivante : $t_5 \approx 50 \times 1\,543{,}5 = 77\,175$ s.
- [1] Une heure compte 3 600 s, donc :

  $$t_5 \approx \frac{77\,175}{3\,600} \approx 21 \text{ h}$$

::::

**« Non terminé ».** Près d'une journée d'attente : les auteurs ont sans doute arrêté le calcul avant la fin. C'est une supposition, car l'article ne le dit pas.

**Les relations du réseau.** Il en compte $10^6 \times 50 = 5 \times 10^7$, soit 50 millions. Or $50^5 \approx 3{,}1 \times 10^8$, six fois plus : à cette profondeur, un calcul qui recopie tous les chemins relit les mêmes liens.

**Le temps de Neo4j.** Dès la profondeur 4, presque tout le réseau est déjà atteint. Un parcours qui marque les personnes déjà vues n'a presque plus rien à découvrir.

```python run
NEIGHBOURS = 50
PEOPLE = 1_000_000
SQL_TIMES = {2: 0.016, 3: 30.267, 4: 1543.505}
GRAPH_TIMES = {2: 0.010, 3: 0.168, 4: 1.359, 5: 2.132}


def french(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


print("Relationnel, de 3 à 4 : fois", french(SQL_TIMES[4] / SQL_TIMES[3]))
print("Graphe, de 4 à 5 : fois", french(GRAPH_TIMES[5] / GRAPH_TIMES[4]))
print("Profondeur 5 :", french(NEIGHBOURS * SQL_TIMES[4] / 3600), "h")
print("Chemins par relation :",
      french(NEIGHBOURS ** 5 / (PEOPLE * NEIGHBOURS), 2))
```

## Exercice 7 — Le lot de matière défectueux (exercice pivot : système d'information de l'usine)

**Difficulté : 5/5**

**Énoncé.** Le lot de matière L est défectueux. Il a servi à faire trois pièces. Les pièces sont montées dans des sous-ensembles, eux-mêmes montés dans des machines. Toutes les relations s'appellent `ENTRE_DANS`.

![Le lot L entre dans les pièces P1, P2 et P3 ; P1 et P2 entrent dans E1, P2 et P3 dans E2 ; E1 entre dans la machine M1, E2 dans M1 et M2](img/bdo-lot.svg)

**Sur le schéma.**

- **De gauche à droite.** Le lot, les pièces, les sous-ensembles, puis les machines livrées.
- **Dix flèches.** Chacune est une relation `ENTRE_DANS`.
- **Interprétation.** Plusieurs trajets mènent à la même machine : M1 est atteinte de quatre façons.

**Rappel.** Un [parcours en largeur](../../mathematiques/fil-6-graphes-reseaux/graphes-parcours-largeur-profondeur.md) visite le graphe couche par couche et marque les nœuds déjà vus.

1. Écrivez la requête qui donne tous les éléments touchés, chacun une seule fois.
2. Combien de lignes rendrait-elle sans `DISTINCT` ? Et avec ?
3. Combien de relations un parcours lit-il ?
4. L'usine tient aussi la paie et les stocks. Quelle base choisir pour chaque besoin ?

**Solution**

1. **La requête.** On ne connaît pas d'avance le nombre de niveaux ; on borne à 6 par prudence :

```cypher
MATCH (l:Lot {nom: "L"})-[:ENTRE_DANS*1..6]->(touche)
RETURN DISTINCT touche.nom;
```

:::: calcul Lignes et éléments
- [3] Sans `DISTINCT`, la réponse a une ligne par chemin. Le nombre de chemins vers un nœud est la somme des nombres de chemins vers ceux qui y mènent.
- [2] Un pas : un chemin vers chaque pièce, donc 3 chemins.
- [2] Deux pas : E1 reçoit P1 et P2, E2 reçoit P2 et P3. Chacun a 2 chemins, soit 4.
- [4] Trois pas : M1 reçoit les chemins de E1 et de E2, donc $2 + 2 = 4$. M2 reçoit ceux de E2, donc 2.
- [1] En tout, le nombre de lignes vaut :

  $$3 + 4 + (4 + 2) = 13$$

::::

2. **Treize lignes, ou sept.** Avec `DISTINCT`, il reste 3 pièces, 2 sous-ensembles et 2 machines.
3. **Dix.** Le parcours lit les relations qui partent de chaque nœud, une seule fois : c'est la [propriété démontrée dans le cours](#suivre-des-chemins-de-longueur-variable).
4. **Deux bases, chacune à sa place.**

| Besoin | Question type | Base |
|---|---|---|
| paie, stocks | un total sur toute une table | relationnelle |
| traçabilité | suivre des liens, sans connaître la longueur | graphe |
| fraude sur les achats | chercher des cycles entre fournisseurs et acheteurs | copie en graphe, en lecture seule |

```python run
from collections import deque

ENTERS = {"L": ["P1", "P2", "P3"], "P1": ["E1"], "P2": ["E1", "E2"],
          "P3": ["E2"], "E1": ["M1"], "E2": ["M1", "M2"]}


def count_rows(node):
    """One row per path of one step or more, as without DISTINCT."""
    return sum(1 + count_rows(target) for target in ENTERS.get(node, []))


def reach(start):
    """Breadth-first search: nodes reached and relations read."""
    seen, queue, read = {start}, deque([start]), 0
    while queue:
        for target in ENTERS.get(queue.popleft(), []):
            read += 1
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return sorted(seen - {start}), read


touched, relations_read = reach("L")
print("Sans DISTINCT :", count_rows("L"), "lignes")
print("Avec DISTINCT :", len(touched), "éléments :", ", ".join(touched))
print("Relations lues :", relations_read)
```

**Ce que cela représente.**

- **Données.** Un lot, 7 éléments en aval et $m = 10$ relations.
- **Méthode.** On compte les chemins, $3 + 4 + 6 = 13$, puis on retire les répétitions.
- **Résultat.** $3 + 2 + 2 = 7$ éléments à contrôler, dont 2 machines à rappeler.
- **Interprétation.** Annoncer 13 éléments ferait contrôler plusieurs fois les mêmes. Oublier un niveau laisserait partir une machine défectueuse.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Dans une base graphe, où range-t-on la durée d'une intervention ?
2. De quoi dépend le temps d'un pas vers un voisin ?
3. Chacun a 10 contacts. Combien de chemins de 4 pas, au plus ?
4. Une requête rend 40 lignes, dont beaucoup sont identiques. Que manque-t-il ?
5. Voici deux besoins.
   - **Question a.** Le chiffre d'affaires du mois : quelle base ?
   - **Question b.** Tous les produits qui contiennent un composant rappelé : quelle base ?

**Solution**

1. **Sur la relation, comme une propriété.** À revoir : [Ranger les liens](#ranger-les-liens-pas-seulement-les-objets).
2. **Du nombre de voisins du nœud, pas de la taille de la base.** À revoir : [Pourquoi c'est rapide](#pourquoi-c-est-rapide-pour-les-parcours).
3. **Dix mille, car $10^4 = 10\,000$.** À revoir : [Compter les chemins](#compter-les-chemins).
4. **Le mot `DISTINCT`.** À revoir : l'exercice 7.
5. **À chaque besoin sa base.** À revoir : l'exercice 7.
   - **Réponse a.** Relationnelle : c'est un total.
   - **Réponse b.** Graphe : on suit des liens, sur un nombre de niveaux inconnu.

## L'essentiel

- Une base orientée graphe range des nœuds et des relations. Les deux portent des propriétés.
- Chaque nœud garde la liste de ses voisins : la base suit un lien, sans chercher une clé.
- Cypher dessine le motif cherché : `(a)-[:TYPE]->(b)`.
- `*1..3` suit de une à trois relations. On met toujours une borne.
- Le nombre de chemins explose avec la profondeur :
  - $\boldsymbol{N_p = d^{\,p}}$
- Un parcours qui marque les nœuds vus lit chaque relation une fois au plus.
- Totaux : base relationnelle. Parcours : base graphe.
- Image mentale : un plan de métro. Pour changer de station, on suit la ligne ; on ne relit pas l'annuaire de toutes les gares.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Décrire un lien entre deux objets | relation `-[:TYPE]->` | Dessiner le motif cherché |
| Chercher un motif | `MATCH … RETURN` | Exercices 1 et 2 |
| Suivre plusieurs pas | `-[:TYPE*1..n]->` | Suivre des chemins de longueur variable |
| Retirer les répétitions | `RETURN DISTINCT` | Exercices 2 et 7 |
| Estimer le nombre de chemins | $d^{\,p}$ pour $d$ voisins et $p$ pas | Compter les chemins, exercice 3 |
| Passer des tables au graphe | objet → nœud ; table de lien → relation | Exercice 4 |
| Choisir la base | totaux → tables ; parcours → graphe | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 423, somme des degrés ; p. 428 et 429, nombre de chemins.
- [V. Berten, *Graph DB vs RDBMS*, Smals Research, 2017](https://www.smalsresearch.be/graph-db-vs-rdbms/) : mesures de l'exemple travaillé.
- [P. Leleux, *Les technologies graphes, leurs applications et leurs outils*, partie 2, Smals Research, 2025](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-2)
- [Manuel du langage Cypher : motifs de longueur variable (Neo4j)](https://neo4j.com/docs/cypher-manual/current/patterns/variable-length-patterns/)
- [Norme ISO/IEC 39075:2024, langage GQL (ISO)](https://www.iso.org/fr/standard/76120.html)

## Vidéos et liens

- [Vidéo — Neo4j : introduction à la base de données de graphes](https://youtu.be/EcnFM7Ca4GI)
- [Vidéo — Neo4j : la norme GQL en 10 minutes](https://youtu.be/rIPWHRvTa8M)
- [Manuel complet du langage Cypher (Neo4j)](https://neo4j.com/docs/cypher-manual/current/)
- [Classement des bases orientées graphe (DB-Engines)](https://db-engines.com/en/ranking/graph+dbms)
