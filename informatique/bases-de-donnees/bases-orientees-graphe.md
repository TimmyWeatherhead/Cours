---
id: Timmy-INF-BDD-BORI-001
titre: Bases orientées graphe : nœuds, relations et requêtes Cypher
niveau: intermediaire
classe: BAC+2
tags: [but-informatique, base de données, base orientée graphe, Neo4j, Cypher, GQL, graphe de propriétés, SGBD]
ordre: 2
resume: Une base orientée graphe range les relations elles-mêmes, et non des clés à recoller. Elle répond vite aux questions de parcours (amis d'amis, chaînes d'approvisionnement, fraude), mais ne remplace pas une base relationnelle pour les calculs sur toute une table.
---

> **Vient de** · [bases relationnelles et SQL (Structured Query Language)](bases-relationnelles-sql.md) · [modéliser des relations avec des graphes](../../mathematiques/fil-6-graphes-reseaux/graphes-modeles-relations.md) (mathématiques, fil 6) · **Sert à** · [graphes de connaissance](graphes-de-connaissance.md)
>
> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 2 « Optimiser une base de données, interagir avec une application et mettre en œuvre la sécurité » ; « AC24.04 : Manipuler des données hétérogènes »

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

# Le langage Cypher

## Dessiner le motif cherché

Cypher, le langage de Neo4j, s'écrit presque comme un dessin. Un nœud est entre parenthèses, une relation entre crochets dans une flèche. Pour les machines où Alice est intervenue :

```cypher
MATCH (t:Technicien {nom: "Alice"})-[i:INTERVIENT_SUR]->(m:Machine)
RETURN m.nom, i.duree_h;
```

La même question en SQL demandait deux jointures (voir l'[exercice 2 du cours SQL](bases-relationnelles-sql.md)). Ici, on décrit seulement le motif, sans clé.

## Suivre des chemins de longueur variable

Pour toutes les machines en aval de la scie, à un, deux ou trois pas :

```cypher
MATCH (s:Machine {nom: "Scie"})-[:ALIMENTE*1..3]->(aval:Machine)
RETURN DISTINCT aval.nom;
```

Le `*1..3` remplace les auto-jointures du cours SQL. Sans borne (`*`), la base suit les liens aussi loin qu'ils vont : c'est un [parcours de graphe](../../mathematiques/fil-6-graphes-reseaux/graphes-parcours-largeur-profondeur.md).

## Les autres langages

Les articles de Smals Research recensent plusieurs outils, tous conformes aux propriétés ACID (atomicité, cohérence, isolation, durabilité) des transactions :

- **Cypher.** Neo4j et Memgraph (Memgraph garde tout en mémoire vive).
- **AQL** (ArangoDB Query Language). ArangoDB, une base multi-modèle (graphe, documents, clé-valeur).
- **GSQL** (Graph SQL). TigerGraph, pour les très grands graphes.
- **Gremlin.** Le langage d'Apache TinkerPop, utilisé par JanusGraph, Amazon Neptune ou Azure Cosmos DB (DataBase, base de données).
- **SPARQL.** Pour les graphes RDF (Resource Description Framework), vus dans le cours sur les [graphes de connaissance](graphes-de-connaissance.md).

L'ISO (Organisation internationale de normalisation) et l'IEC (Commission électrotechnique internationale) publient ensemble des normes. Depuis 2024, leur norme ISO/IEC 39075 définit **GQL** (Graph Query Language), un langage commun pour les graphes de propriétés, très proche de Cypher.

# Exemple travaillé

**Combien de travail pour trouver les amis d'amis ?** Un réseau compte un million de personnes, et chacune a en moyenne 50 contacts. On cherche les contacts jusqu'à la profondeur $p$.

**Étape 1, compter les personnes atteintes.** À chaque pas, le nombre de personnes à examiner est multiplié par 50 environ :

$$N_p \approx 50^p$$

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
for p in range(2, 6):
    print(f"profondeur {p} : environ {CONTACTS ** p:,} personnes à examiner".replace(",", " "))

sgbd = {2: 0.016, 3: 30.267, 4: 1543.505}
graphe = {2: 0.010, 3: 0.168, 4: 1.359}
for p in sgbd:
    print(f"profondeur {p} : SGBD {sgbd[p] / graphe[p]:.1f} fois plus lent")
```

![Temps de réponse pour trouver les amis d'amis jusqu'à la profondeur 2 à 5 dans un réseau d'un million de personnes, échelle logarithmique : SGBD relationnel 0,016 s, 30,3 s, 1 543,5 s, non terminé ; Neo4j 0,010 s, 0,168 s, 1,359 s, 2,132 s (étude citée par Smals Research, 2017)](img/bdg-profondeur.svg)

**Sur le graphique.**

- **Échelle.** Chaque graduation multiplie le temps par 10 : sans cela, les barres de Neo4j seraient invisibles.
- **Barres bleues.** Le SGBD gagne environ trois graduations entre les profondeurs 2 et 3.
- **Barres orange.** Neo4j reste sous 3 secondes jusqu'à la profondeur 5.
- **Interprétation.** Plus la question traverse de relations, plus l'écart se creuse.

# Pièges classiques

> **Piège classique** : croire qu'une base graphe est toujours plus rapide. Pour « le salaire moyen par région » ou « toutes les machines d'un type », il faut lire toute une catégorie : c'est le point fort du SGBD relationnel.

> **Piège n°2** : demander tous les chemins entre deux nœuds sans borne. Leur nombre explose, comme les $50^p$ de l'exemple : on borne la longueur (`*1..4`) ou on cherche le plus court chemin.

> **Piège n°3** : profiter du schéma souple pour écrire les propriétés au hasard. Une faute de frappe (`duree` au lieu de `duree_h`) ne déclenche aucune erreur, et la donnée devient introuvable. On fixe des conventions de noms et des contraintes d'unicité.

# Exercices corrigés

## Exercice 1 — Écrire une requête Cypher

Écrire la requête qui donne les techniciens intervenus sur la presse, avec la durée.

**Solution**

On part de la machine et on remonte la flèche :

```cypher
MATCH (t:Technicien)-[i:INTERVIENT_SUR]->(m:Machine {nom: "Presse"})
RETURN t.nom, i.duree_h;
```

Le résultat compte deux lignes : Bilal 2,0 h et Alice 1,5 h.

## Exercice 2 — Les collègues d'Alice

Écrire la requête qui donne les techniciens intervenus sur au moins une machine où Alice est aussi intervenue.

**Solution**

Le motif passe par la machine commune, et revient vers un autre technicien :

```cypher
MATCH (a:Technicien {nom: "Alice"})-[:INTERVIENT_SUR]->(m:Machine)
      <-[:INTERVIENT_SUR]-(collegue:Technicien)
WHERE collegue <> a
RETURN DISTINCT collegue.nom;
```

Bilal est le seul : il est intervenu, comme Alice, sur la presse. En SQL, il faudrait joindre deux fois la table Intervention.

```python run
interventions = [("Alice", "Tour"), ("Bilal", "Presse"),
                 ("Alice", "Presse"), ("Bilal", "Scie")]

machines_alice = {m for t, m in interventions if t == "Alice"}
collegues = {t for t, m in interventions if m in machines_alice and t != "Alice"}
print("machines d'Alice :", sorted(machines_alice))
print("collègues :", sorted(collegues))
```

## Exercice 3 — Quelle base pour quel besoin ? (exercice pivot : système d'information de l'usine)

L'usine a trois besoins :

1. la paie et les stocks, avec des totaux mensuels ;
2. la traçabilité : retrouver toutes les pièces touchées par un lot de matière défectueux, à travers les sous-ensembles et les machines ;
3. un tableau de bord de détection de fraude sur les achats.

Quelle base choisir pour chacun ?

**Solution**

1. La paie et les stocks : un **SGBD relationnel**. Les calculs portent sur des tables entières, avec des totaux.
2. La traçabilité : une **base graphe**. La question suit des chaînes « lot → pièce → sous-ensemble → machine » de longueur inconnue.
3. La fraude : une **copie en graphe**, en lecture seule, des données du SGBD. On y cherche des cycles suspects entre fournisseurs et acheteurs.

Les articles de Smals Research concluent de la même façon : la vraie question est rarement « relationnel ou graphe », mais « relationnel **et** graphe », en partageant bien les rôles.

# Ce qu'il faut retenir

- Une base orientée graphe range des nœuds, des relations orientées et nommées, et des propriétés sur les deux.
- Chaque nœud garde ses voisins : un pas coûte selon le nombre de voisins, pas selon la taille de la base.
- Cypher décrit un motif : `(a)-[:TYPE]->(b)` ; `*1..3` suit des chemins de longueur variable.
- Les questions de parcours (amis d'amis, traçabilité, fraude) vont plus vite en graphe ; les totaux sur des tables entières restent le domaine du relationnel.
- Le nombre de chemins explose avec la profondeur : on borne toujours la longueur.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Décrire un lien entre deux objets | relation `-[:TYPE]->` | Le langage Cypher |
| Chercher un motif | `MATCH … RETURN` | Exercice 1 |
| Suivre plusieurs pas | `-[:TYPE*1..n]->` | Chemins de longueur variable |
| Estimer le travail d'un parcours | environ $d^p$ nœuds pour $d$ voisins et $p$ pas | Exemple travaillé |
| Choisir entre relationnel et graphe | totaux → tables ; parcours → graphe | Exercice 3 |

# Ressources et liens

- [V. Berten, Graph DB vs RDBMS (Smals Research, 2017)](https://www.smalsresearch.be/graph-db-vs-rdbms/)
- [P. Leleux, Les technologies graphes, leurs applications et leurs outils, partie 2 : bases orientées graphe (Smals Research, 2025)](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-2)
- [Manuel du langage Cypher (Neo4j)](https://neo4j.com/docs/cypher-manual/current/)
- [Norme ISO/IEC 39075:2024, langage GQL (ISO)](https://www.iso.org/fr/standard/76120.html)
- [Vidéos : bases de données orientées graphe et Neo4j (YouTube)](https://www.youtube.com/results?search_query=base+de+donn%C3%A9es+orient%C3%A9e+graphe+neo4j+cypher)
- [Classement des bases orientées graphe (DB-Engines)](https://web.archive.org/web/20261112065652/https://db-engines.com/en/ranking/graph+dbms)
