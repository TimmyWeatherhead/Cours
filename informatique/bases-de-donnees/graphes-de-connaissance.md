---
id: Timmy-INF-BDD-GCON-001
titre: Graphes de connaissance : ontologie, triplets RDF et inférence
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, graphe de connaissance, ontologie, RDF, triplet, SPARQL, OWL, inférence, intelligence artificielle]
metiers: [Automatisme, Développement avec l'IA]
ordre: 3
resume: Une bille fait partie d'un roulement, le roulement fait partie du tour : l'ordinateur peut en conclure que la bille fait partie du tour, sans que personne ne l'ait écrit. Ce cours montre comment ranger des faits avec leur sens, réunir plusieurs sources, faire déduire des faits nouveaux et repérer les erreurs.
---

> **Fil rouge Bases de données** · **Vient de** : [bases orientées graphe](bases-orientees-graphe.md), [jointures en langage de requêtes](jointures-sql.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.10 « Nouveaux paradigmes de base de données » ; compétence « Gérer », niveau 2, « AC24.04 : Manipuler des données hétérogènes »

**À la fin de ce cours, vous saurez :**

- écrire des faits en triplets et les interroger (exercices 1 et 2) ;
- choisir une règle de déduction juste (exercices 3 et 5) ;
- réunir deux sources sans doublon (exercice 4) ;
- prévoir le nombre de faits déduits et repérer une erreur de saisie (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Interroger et déduire](#interroger-et-deduire), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des données qui ont un sens

Une [base orientée graphe](bases-orientees-graphe.md) range des nœuds et des relations pour les retrouver vite. Un **graphe de connaissance** va plus loin : il dit ce que **signifient** ces nœuds et ces relations, pour qu'une machine puisse raisonner dessus.

Quand on cherche « Union européenne » dans un moteur de recherche, l'encadré à droite des résultats vient d'un graphe de connaissance. Le moteur ne trouve pas seulement des pages : il sait que l'Union européenne est une organisation, qu'elle a des États membres, une monnaie, une date de création.

::: facile
Un **graphe de connaissance** range des données.
Il dit aussi ce que ces données veulent dire.
Les moteurs de recherche s'en servent.
Ils montrent un encadré avec les faits principaux.
:::

## Trois conditions

Les articles de Smals Research reprennent la définition d'Ehrlinger et Wöß (2016). Un graphe de connaissance remplit trois conditions :

- **Intégration.** Il réunit des sources variées, structurées ou non (bases, documents, textes), de façon cohérente.
- **Ontologie.** Il s'appuie sur une description formelle des concepts, de leurs relations, contraintes et règles.
- **Inférence.** Il déduit des informations implicites à partir des informations écrites.

::: facile
Un graphe de connaissance a 3 qualités.
Il réunit des sources différentes.
Il s'appuie sur une description des idées du domaine.
Il **déduit** de nouvelles informations.
:::

## L'ontologie : le dictionnaire du domaine

Une **ontologie** décrit un domaine sans contenir de données. Pour un atelier, elle dirait par exemple :

- **Classes.** `Équipement`, et sa sous-classe `Machine` ; `Composant`.
- **Relations.** `faitPartieDe` relie un composant à un ensemble plus grand.
- **Règles.** `faitPartieDe` est **transitive** : si A fait partie de B et B fait partie de C, alors A fait partie de C.

::: facile
Une **ontologie** est comme un dictionnaire.
Elle décrit les sortes d'objets.
Elle décrit les liens entre ces objets.
Elle donne aussi des règles.
:::

## Le modèle RDF (Resource Description Framework) : des triplets

Le standard du W3C pour les graphes de connaissance est **RDF**. Chaque fait est un **triplet** sujet, prédicat, objet :

| Sujet | Prédicat | Objet |
|---|---|---|
| roulement | faitPartieDe | broche |
| broche | faitPartieDe | Tour |
| Tour | type | Machine |
| Machine | sousClasseDe | Équipement |

Chaque sujet, prédicat ou objet (sauf les valeurs simples, comme un nombre) reçoit un identifiant mondial, un **IRI** (Internationalized Resource Identifier), qui ressemble à une adresse web. Deux sources qui parlent du même tour utilisent le même IRI : on peut les fusionner sans doublon.

Les vocabulaires **RDFS** (RDF Schema) et **OWL** (Web Ontology Language) ajoutent le sens : sous-classe, relation transitive, relation inverse. Un **raisonneur** (HermiT, FaCT++) s'en sert pour déduire des faits ou détecter des contradictions.

![Graphe de connaissance de l'atelier : triplets roulement fait partie de broche, broche fait partie de Tour, Tour est une Machine, Machine sous-classe de Équipement ; règle de transitivité : le roulement fait partie du Tour (arc déduit en pointillé vert) ; et le Tour est un Équipement (déduit)](img/cdc-triplets.svg)

**Sur le schéma.**

- **Flèches noires.** Les quatre triplets écrits dans le tableau.
- **Nœuds violets.** L'ontologie : les classes `Machine` et `Équipement`.
- **Pointillés verts.** Deux faits que personne n'a écrits, déduits par les règles.
- **Interprétation.** Le graphe en sait plus que ce qu'on lui a donné : c'est l'inférence.

::: facile
Chaque fait a 3 parties.
Un sujet, un lien et un objet.
Par exemple : la presse fait partie de la ligne 2.
Avec des règles, l'ordinateur déduit des faits nouveaux.
:::

## Le vocabulaire

| Terme | Définition | Exemple dans l'atelier |
|---|---|---|
| graphe de connaissance | graphe dont les nœuds et relations ont un sens décrit par une ontologie | la connaissance technique de l'usine |
| ontologie | description formelle des classes, relations et règles d'un domaine | « Machine est une sorte d'Équipement » |
| triplet | fait élémentaire sujet, prédicat, objet | (roulement, faitPartieDe, broche) |
| IRI | identifiant mondial d'une ressource | `https://exemple.fr/atelier#Tour` |
| inférence | déduction d'un fait à partir des faits écrits et des règles | le roulement fait partie du tour |
| SPARQL | langage de requête des graphes RDF | « quels composants font partie du tour ? » |

::: facile
Triplet : 1 fait en 3 mots.
Ontologie : le dictionnaire du domaine.
Inférence : trouver un fait nouveau.
:::

# Interroger et déduire

## Une requête SPARQL

SPARQL cherche des triplets qui suivent un motif, avec des variables précédées de `?` :

```sparql
PREFIX at: <https://exemple.fr/atelier#>
SELECT ?composant
WHERE {
  ?composant at:faitPartieDe+ at:Tour .
}
```

Le `+` demande de suivre `faitPartieDe` une ou plusieurs fois, comme le `*1..` de Cypher. La réponse contient la broche et le roulement.

Une différence avec Cypher : avec `+`, SPARQL rend chaque élément une seule fois, quel que soit le nombre de chemins qui y mènent.

::: facile
On écrit le fait avec un trou.
Le trou commence par un point d'interrogation.
L'ordinateur remplit le trou.
:::

## Une règle de déduction

La transitivité s'écrit comme une règle :

- **Si.** $(a, \text{faitPartieDe}, b)$ et $(b, \text{faitPartieDe}, c)$ sont dans le graphe.
- **Alors.** On ajoute $(a, \text{faitPartieDe}, c)$.

On applique la règle tant qu'elle ajoute des triplets. Quand plus rien ne change, le graphe est **fermé** pour cette règle.

Cette règle se lit sur le dessin : le graphe fermé contient $(a, \text{faitPartieDe}, c)$ si, et seulement si, un chemin mène de $a$ à $c$.

::: demonstration Déduire, c'est suivre un chemin

**Données.** Un graphe de triplets `faitPartieDe`, dessinés comme des flèches. On applique la règle de transitivité jusqu'à ce que plus rien ne change.

**On cherche.** Quels triplets le graphe fermé contient.

**Raisonnement.** Raisonnement par disjonction de cas : on examine un triplet du graphe fermé, puis un chemin du graphe de départ.

:::: calcul Les deux sens
- [3] Un triplet écrit $(a, c)$ est un chemin d'un pas.
- [4] Un triplet déduit $(a, c)$ vient de $(a, b)$ et $(b, c)$. Si chacun correspond à un chemin, on met les deux bout à bout : on obtient un chemin de $a$ à $c$.
- [4] Dans l'autre sens, un chemin $a, x_1, x_2, \dots, c$ se raccourcit pas à pas. La règle donne $(a, x_2)$, puis $(a, x_3)$, et ainsi de suite jusqu'à $(a, c)$.
- [1] Notons $F$ l'ensemble des triplets du graphe fermé et $C$ l'ensemble des paires reliées par un chemin :

  $$F = C$$

::::

**Conclusion.** La règle ne trouve que des faits portés par un chemin, et les trouve tous (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 439](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : la relation « un chemin mène de u à v » est transitive.

:::

::: facile
Si A est dans B et B est dans C, alors A est dans C.
L'ordinateur répète cette règle.
Il s'arrête quand la liste reste la même.
:::

## Compter les faits déduits

Dans une chaîne de $n$ éléments où chacun fait partie du suivant, le nombre de faits déduits vaut :

$$D = \frac{(n - 1)(n - 2)}{2}$$

::: demonstration Faits déduits dans une chaîne

**Données.** Une chaîne de $n$ éléments, avec $n \geq 2$. Un triplet est écrit entre deux éléments voisins.

**On cherche.** Le nombre $D$ de triplets déduits par transitivité.

**Raisonnement.** Démonstration directe : on compte tous les triplets du graphe fermé, puis on retire ceux qui étaient écrits.

:::: calcul Tous les faits moins les faits écrits
- [3] Entre deux éléments quelconques de la chaîne, un chemin existe, dans un seul sens. Le graphe fermé a donc un triplet par paire d'éléments : $T = n(n - 1) / 2$.
- [3] Les triplets écrits relient les voisins : $E = n - 1$.
- [4] On retire et l'on met $(n - 1)$ en facteur : $D = T - E = (n - 1)\left(n / 2 - 1\right)$.
- [1] Comme $n / 2 - 1 = (n - 2) / 2$, on obtient :

  $$D = \frac{(n - 1)(n - 2)}{2}$$

::::

**Conclusion.** Le nombre de faits déduits grandit comme le carré de la longueur de la chaîne (nombre sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 505](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : $n(n - 1) / 2$ paires parmi $n$ sommets.

:::

::: facile
Une chaîne de 4 objets a 3 liens écrits.
L'ordinateur en trouve 3 de plus.
:::

## Avec ou sans RDF

RDF n'est pas obligatoire. Smals Research note qu'une base comme Neo4j ou TigerGraph forme un graphe de connaissance si elle remplit les trois conditions. RDF apporte une forte standardisation et un sens riche, mais sa complexité freine son usage dans les applications métier, où un modèle plus simple suffit souvent.

::: facile
Les triplets suivent une norme.
On peut aussi s'en passer.
Le sens des données compte plus que l'outil.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Bases relationnelles<br/>et SQL (Tle)"] --> B["Jointures SQL<br/>(BAC+1)"]
    B --> C["Bases orientées graphe<br/>(BAC+2)"]
    C --> D["Graphes de connaissance<br/>(BAC+3)"]
    D --> E["Connaissances<br/>de l'entreprise"]
```

La table range des lignes, la [base graphe](bases-orientees-graphe.md) range des liens, le graphe de connaissance range aussi le **sens** de ces liens.

Ce cours sert dès qu'il faut réunir ce que plusieurs services savent d'une même machine : maintenance, achats, documentation.

# Exemple travaillé

**Quels composants touche une panne de la broche ?** L'usine décrit ses machines par des triplets `faitPartieDe` :

| Sujet | Objet |
|---|---|
| roulement | broche |
| joint | broche |
| broche | Tour |
| moteur | Tour |
| bobinage | moteur |

**Étape 1, appliquer la règle.** Le roulement fait partie de la broche, et la broche fait partie du tour : on ajoute (roulement, faitPartieDe, Tour). De même pour le joint. Le bobinage fait partie du moteur, qui fait partie du tour : on ajoute (bobinage, faitPartieDe, Tour).

**Étape 2, recommencer.** Une nouvelle passe n'ajoute rien : le graphe est fermé. Il compte 5 triplets écrits et 3 déduits.

**Étape 3, répondre.** Les composants du tour sont tous ceux qui ont (x, faitPartieDe, Tour) : roulement, joint, broche, moteur et bobinage. Une panne de la broche concerne le roulement et le joint, qui en font partie.

```python run
WRITTEN = {("roulement", "broche"), ("joint", "broche"), ("broche", "Tour"),
           ("moteur", "Tour"), ("bobinage", "moteur")}  # (part, whole)

graph = set(WRITTEN)
passes = 0
while True:
    passes += 1
    new = {(part, higher) for part, whole in graph
           for middle, higher in graph if whole == middle} - graph
    names = ", ".join(f"{part} dans {whole}" for part, whole in sorted(new))
    print(f"Passe {passes} :", names or "rien de nouveau")
    if not new:
        break
    graph |= new

print("Déduits :", len(graph - WRITTEN))
parts = sorted(part for part, whole in graph if whole == "Tour")
print("Composants du tour :", ", ".join(parts))
```

# Pièges classiques

> **Piège classique** : confondre base graphe et graphe de connaissance. **Copie fautive :** « Nos données sont dans Neo4j, donc c'est un graphe de connaissance. » **Diagnostic :** il manque la description du sens et les règles de déduction. **Correction :** vérifier les trois conditions : intégration, ontologie, inférence.

> **Piège n°2** : donner deux identifiants à la même chose. **Copie fautive :** « Tour 2 » dans une source, « T2 » dans l'autre. **Diagnostic :** le graphe voit deux machines sans lien (exercice 4). **Correction :** un seul identifiant mondial par objet, ou un triplet qui déclare les deux identiques.

> **Piège n°3** : rendre transitive une relation qui ne l'est pas. **Copie fautive :** « Léa est amie de Tom, Tom de Zoé, donc Léa est amie de Zoé. » **Diagnostic :** la règle invente des faits faux. **Correction :** tester la règle sur un exemple réel avant de l'écrire (exercice 3).

> **Piège n°4** : confondre « est un » et « fait partie de ». **Copie fautive :** « La broche est une sorte de tour. » **Diagnostic :** elle en est un morceau, pas une variété. **Correction :** dire la phrase à voix haute : « un tour est une machine », « la broche fait partie du tour ».

> **Piège n°5** : lire une absence comme un « non ». **Copie fautive :** « Aucun triplet ne parle du joint, donc le tour n'en a pas. » **Diagnostic :** en RDF, un fait absent est inconnu, pas faux. **Correction :** conclure « on ne sait pas », puis compléter la source.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Écrire des triplets

**Difficulté : 1/5**

**Énoncé.** Écrivez en triplets : « La presse P1 est une machine de l'atelier de formage. Alice est intervenue sur la presse P1. »

**Solution**

| Sujet | Prédicat | Objet |
|---|---|---|
| P1 | type | Machine |
| P1 | estDansAtelier | Formage |
| Alice | intervientSur | P1 |

La première phrase donne deux faits, donc deux triplets. Le nom « presse P1 » devient un identifiant mondial, par exemple `at:P1`.

## Exercice 2 — Une requête SPARQL

**Difficulté : 2/5**

**Énoncé.** On garde les prédicats de l'exercice 1.

1. Écrivez la requête qui donne les techniciens intervenus sur une machine de l'atelier de formage.
2. Quel élément relie les deux motifs ?
3. Quelle réponse donnent les trois triplets de l'exercice 1 ?

**Solution**

1. **La requête.** Elle contient deux motifs :

```sparql
PREFIX at: <https://exemple.fr/atelier#>
SELECT DISTINCT ?technicien
WHERE {
  ?technicien at:intervientSur ?machine .
  ?machine at:estDansAtelier at:Formage .
}
```

2. **La variable `?machine`.** Elle doit prendre la même valeur dans les deux motifs. C'est l'équivalent d'une [jointure](jointures-sql.md), sans clé à écrire.
3. **Alice.** `?machine` vaut P1, qui vérifie les deux motifs.

## Exercice 3 — Des règles dans la famille

**Difficulté : 2/5**

**Énoncé.** Voici quatre relations entre personnes : « est ancêtre de », « est ami de », « est frère ou sœur de », « est parent de ».

1. Lesquelles sont transitives ?
2. Lesquelles sont symétriques, c'est-à-dire vraies aussi dans l'autre sens ?
3. On écrit : Rose est ancêtre de Paul, Paul est ancêtre de Nora, Nora est ancêtre de Tom. Quels faits sont déduits ?

**Solution**

| Relation | Transitive ? | Symétrique ? |
|---|---|---|
| est ancêtre de | oui | non |
| est ami de | non | oui |
| est frère ou sœur de (mêmes deux parents) | oui, entre trois personnes différentes | oui |
| est parent de | non : le parent d'un parent est un grand-parent | non |

3. **Trois faits.** Rose est ancêtre de Nora, Paul est ancêtre de Tom, et Rose est ancêtre de Tom.

## Exercice 4 — Réunir deux sources

**Difficulté : 3/5**

**Énoncé.** La maintenance a 1 200 triplets, la documentation en a 800. Les deux parlent des mêmes 40 machines, et 150 triplets disent exactement la même chose.

1. Les deux sources utilisent les mêmes identifiants. Combien de triplets reste-t-il après la réunion ?
2. Elles utilisent des identifiants différents pour les machines. Que devient ce nombre, si chacun des 150 faits communs parle d'une machine ? Combien de nœuds « machine » obtient-on ?
3. Comment réparer sans récrire les sources ?

**Solution**

:::: calcul Réunion de deux graphes
- [3] Un graphe RDF est un ensemble : un triplet écrit deux fois ne compte qu'une fois. Notons $a$ et $b$ les tailles, et $c$ le nombre de triplets communs.
- [4] En additionnant, on compte deux fois les triplets communs. On les retire une fois : $N = a + b - c$.
- [2] Mêmes identifiants : $N = 1\,200 + 800 - 150 = 1\,850$ triplets, et 40 machines.
- [4] Identifiants différents : plus aucun triplet n'est commun, donc $c = 0$. Chaque machine apparaît deux fois.
- [1] On obtient alors :

  $$N = 1\,200 + 800 = 2\,000 \text{ triplets, pour } 2 \times 40 = 80 \text{ machines}$$

::::

![À gauche, deux nœuds séparés, Tour 2 et T2, chacun avec ses faits ; à droite, un seul nœud qui porte les faits des deux sources](img/gco-fusion.svg)

**Sur le schéma.**

- **À gauche.** La panne et le manuel sont attachés à deux nœuds différents : aucune requête ne les relie.
- **À droite.** Un seul nœud porte les deux faits.
- **Interprétation.** Le même objet doit avoir un seul identifiant, sinon réunir les sources n'apporte rien.

3. **Déclarer l'égalité.** On ajoute 40 triplets `owl:sameAs`, un par machine, comme `m:Tour2 owl:sameAs d:T2`. Le raisonneur reporte alors les faits de l'un sur l'autre.

## Exercice 5 — Une machine, plusieurs classes

**Difficulté : 3/5**

**Énoncé.** L'ontologie dit : TourNumérique est une sous-classe de Tour, Tour de Machine, Machine d'Équipement. L'atelier déclare 30 tours numériques, avec un triplet `type` chacun.

Deux règles s'appliquent :

- **Règle A.** Si $x$ est de type C et C sous-classe de D, alors $x$ est de type D.
- **Règle B.** La relation « sous-classe de » est transitive.

1. Combien de triplets `type` la règle A déduit-elle ?
2. Combien de triplets la règle B déduit-elle ?
3. Quel est l'intérêt, pour celui qui cherche « tous les équipements » ?

**Solution**

:::: calcul Faits déduits par les classes
- [3] Une chaîne de $h$ liens a $h$ classes au-dessus de la première. Chacun des $n$ objets les reçoit toutes : la règle A déduit $n\,h$ triplets.
- [2] Ici, $h = 3$ et $n = 30$ : la règle A en déduit $30 \times 3 = 90$.
- [4] La règle B relie chaque classe à toutes celles du dessus : $3 + 2 + 1 = 6$ liens, dont 3 déjà écrits.
- [1] Le total des faits déduits vaut :

  $$90 + (6 - 3) = 93$$

::::

**L'intérêt.** La question « tous les équipements » trouve les 30 tours, alors que personne n'a écrit qu'un tour numérique est un équipement. Si une nouvelle classe arrive demain, la question ne change pas.

## Exercice 6 — Une longue chaîne

**Difficulté : 4/5**

**Énoncé.** Une nomenclature forme une chaîne de $n$ éléments : chacun fait partie du suivant. On applique la règle de transitivité par passes. À chaque passe, on combine tous les triplets déjà connus.

1. Quelle longueur de chemin est couverte après une passe ? Après $k$ passes ?
2. Combien de passes ajoutent quelque chose, puis combien en tout ?
3. Pour $n = 1\,000$, combien de triplets sont écrits, déduits, et en combien de passes ?
4. Vaut-il mieux ranger ces triplets, ou les recalculer à chaque question ?

**Solution**

:::: calcul Nombre de passes
- [3] Une passe réunit deux chemins connus bout à bout. Si l'on connaît tous les chemins de 1 à $\ell$ pas, on obtient tous ceux de 1 à $2\ell$ pas.
- [4] On part de $\ell = 1$ : la longueur couverte double à chaque passe, donc elle vaut $2^k$ après $k$ passes.
- [4] Le plus long chemin a $n - 1$ pas. La passe $k$ est la dernière utile dès que $2^k \geq n - 1$.
- [2] Pour $n = 1\,000$ : $2^9 = 512$ ne suffit pas, $2^{10} = 1\,024$ suffit.
- [1] Il faut donc 10 passes utiles, plus une qui constate que rien ne change :

  $$10 + 1 = 11 \text{ passes}$$

::::

![Chaîne de cinq éléments : la première passe ajoute les liens de deux pas, la deuxième ceux de trois et quatre pas](img/gco-passes.svg)

**Sur le schéma.**

- **Flèches noires.** Les 4 triplets écrits.
- **Arcs bleus, au-dessus.** Première passe : les chemins de 2 pas.
- **Arcs verts, au-dessous.** Deuxième passe : les chemins de 3 et de 4 pas.
- **Interprétation.** Chaque passe double la longueur couverte : très peu de passes suffisent, même pour une longue chaîne.

On compte maintenant les triplets.

:::: calcul Nombre de triplets
- [3] D'après la [formule du cours](#compter-les-faits-deduits), $E = n - 1$ triplets sont écrits et $D = (n - 1)(n - 2) / 2$ sont déduits.
- [4] Le produit $(n - 1)(n - 2)$ grandit comme le carré de $n$ : doubler la chaîne multiplie $D$ par 4 environ.
- [2] Ici, $E = 999$.
- [1] Et le nombre de triplets déduits vaut :

  $$D = \frac{999 \times 998}{2} = 498\,501$$

::::

**Ranger ou recalculer ?** Ranger 500 fois plus de faits accélère les questions, mais il faut tout reprendre à chaque changement. Avec `faitPartieDe+`, on recalcule seulement ce qui est demandé. On range si les données changent peu et sont souvent lues.

```python run
def close(edges):
    """Apply the transitive rule until nothing changes."""
    known, passes = set(edges), 0
    while True:
        passes += 1
        above = {}
        for part, whole in known:
            above.setdefault(part, set()).add(whole)
        new = {(part, higher) for part, whole in known
               for higher in above.get(whole, ())} - known
        if not new:
            return known, passes
        known |= new


for size in (5, 10, 100):
    written = {(i, i + 1) for i in range(size - 1)}
    closed, passes = close(written)
    formula = (size - 1) * (size - 2) // 2
    print(f"{size} éléments : {len(written)} écrits, "
          f"{len(closed) - len(written)} déduits (formule : {formula}), "
          f"{passes} passes")
```

## Exercice 7 — La nomenclature et son erreur (exercice pivot : documentation de maintenance)

**Difficulté : 5/5**

**Énoncé.** Une nomenclature compte deux chaînes : bille → roulement → broche → tour, et vis → moteur → tour. La flèche se lit « fait partie de ».

**Rappel.** Un [cycle](../../mathematiques/fil-6-graphes-reseaux/graphes-parcours-largeur-profondeur.md) est un chemin qui revient à son point de départ.

1. Combien de triplets la règle de transitivité déduit-elle ?
2. En combien de passes ?
3. Quelqu'un saisit par erreur « le tour fait partie de la bille ». Que déduit la règle pour la bille ?
4. Écrivez une requête qui trouve ce genre d'erreur dans n'importe quelle nomenclature.

**Solution**

:::: calcul Déductions sur les deux chaînes
- [3] Une chaîne de $n$ éléments donne $D = (n - 1)(n - 2) / 2$ triplets déduits. Les deux chaînes se rejoignent au tour, et aucun chemin ne passe de l'une à l'autre.
- [2] Première chaîne, $n = 4$ : $3 \times 2 / 2 = 3$ triplets.
- [2] Deuxième chaîne, $n = 3$ : $2 \times 1 / 2 = 1$ triplet.
- [4] Le plus long chemin a 3 pas. Or $2^1 < 3 \leq 2^2$ : deux passes utiles, plus une de contrôle.
- [1] En tout :

  $$D = 3 + 1 = 4 \text{ triplets, en 3 passes}$$

::::

**L'erreur.** Le nouveau triplet referme la première chaîne. La bille fait partie du roulement, donc de la broche, donc du tour, donc… de la bille.

![Bille, roulement, broche et tour en cercle ; la flèche rouge du tour vers la bille ferme la boucle ; le moteur et la vis restent en dehors](img/gco-cycle.svg)

**Sur le schéma.**

- **Flèches noires.** Les triplets justes.
- **Flèche rouge.** La saisie fausse, qui ferme la boucle.
- **Interprétation.** Chaque élément de la boucle « fait partie de lui-même », ce qui n'a pas de sens pour des pièces.

**La requête de contrôle.** On cherche un élément qui fait partie de lui-même :

```sparql
PREFIX at: <https://exemple.fr/atelier#>
SELECT ?element
WHERE { ?element at:faitPartieDe+ ?element . }
```

Sur une nomenclature juste, elle ne rend rien. Ici, elle rend les quatre éléments de la boucle : il reste à chercher lequel de leurs liens est faux.

```python run
CORRECT = {("bille", "roulement"), ("roulement", "broche"),
           ("broche", "tour"), ("vis", "moteur"), ("moteur", "tour")}


def close(edges):
    """Apply the transitive rule until nothing changes."""
    known, passes = set(edges), 0
    while True:
        passes += 1
        new = {(part, higher) for part, whole in known
               for middle, higher in known if whole == middle} - known
        if not new:
            return known, passes
        known |= new


closed, passes = close(CORRECT)
print("Déduits :", len(closed - CORRECT), "- passes :", passes)
for name, edges in (("juste", CORRECT),
                    ("fausse", CORRECT | {("tour", "bille")})):
    loops = sorted(part for part, whole in close(edges)[0]
                   if part == whole)
    print(f"Nomenclature {name} :", ", ".join(loops) or "aucune boucle")
```

**Ce que cela représente.**

- **Données.** Deux chaînes de $n = 4$ et $n = 3$ éléments, 5 triplets écrits.
- **Méthode.** On prévoit $D = (n - 1)(n - 2) / 2$ pour chaque chaîne, on ferme le graphe, puis on cherche un élément relié à lui-même.
- **Résultat.** $D = 3 + 1 = 4$ faits déduits ; une boucle après la saisie fausse.
- **Interprétation.** La déduction sert aussi à contrôler : une seule erreur de saisie produit des faits absurdes, faciles à chercher.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les trois conditions d'un graphe de connaissance ?
2. Écrivez en triplet : « le moteur fait partie du tour ».
3. Une chaîne compte 6 éléments. Combien de triplets sont déduits par transitivité ?
4. Deux sources nomment la même machine « Tour 2 » et « T2 ». Que se passe-t-il si l'on ne fait rien ?
5. Le graphe ne dit rien de l'âge de la presse.
   - **Question a.** Peut-on conclure qu'elle est neuve ?
   - **Question b.** Que répondre ?

**Solution**

1. **Intégration, ontologie, inférence.** À revoir : [Trois conditions](#trois-conditions).
2. **(moteur, faitPartieDe, tour).** À revoir : [Le modèle RDF](#le-modele-rdf-resource-description-framework-des-triplets).
3. **Dix, car $5 \times 4 / 2 = 10$.** À revoir : [Compter les faits déduits](#compter-les-faits-deduits).
4. **Le graphe garde deux machines séparées, et leurs faits ne se rejoignent pas.** À revoir : l'exercice 4.
5. **Une absence n'est pas un « non ».** À revoir : [Pièges classiques](#pieges-classiques).
   - **Réponse a.** Non.
   - **Réponse b.** « On ne sait pas. »

## L'essentiel

- Un graphe de connaissance réunit des sources, décrit leur sens et en déduit des faits.
- L'ontologie est le dictionnaire du domaine : classes, relations et règles, sans données.
- Un fait est un triplet : sujet, prédicat, objet. Chaque objet du monde a un seul identifiant.
- SPARQL cherche des motifs de triplets ; `+` suit une relation sur plusieurs pas.
- On applique les règles jusqu'à ce que plus rien ne change. Pour une chaîne de $n$ éléments :
  - $\boldsymbol{D = \frac{(n - 1)(n - 2)}{2}}$
- Une règle fausse invente des faits faux ; une boucle signale une erreur de saisie.
- Image mentale : un détective. Il réunit les témoignages, connaît les règles, et en tire ce que personne n'a dit.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Décrire un domaine | ontologie (classes, relations, règles) | L'ontologie |
| Écrire un fait | triplet sujet, prédicat, objet | Exercice 1 |
| Éviter les doublons entre sources | un seul identifiant, ou `owl:sameAs` | Exercice 4 |
| Interroger | `SELECT … WHERE { motif }` | Exercice 2 |
| Suivre une relation sur plusieurs pas | `faitPartieDe+` | Une requête SPARQL |
| Compter les faits déduits d'une chaîne | $(n - 1)(n - 2) / 2$ | Exercices 6 et 7 |
| Trouver une boucle | `?x at:faitPartieDe+ ?x` | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 439, transitivité et chemins ; p. 505, nombre de paires.
- [K. Fokou, *Les graphes de connaissance*, Smals Research, 2020](https://www.smalsresearch.be/les-graphes-de-connaissance-incontournable-pour-lintelligence-artificielle-2/)
- [P. Leleux, *Les technologies graphes, leurs applications et leurs outils*, partie 2, Smals Research, 2025](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-2)
- [W3C, RDF `1.1` Primer](https://www.w3.org/TR/rdf11-primer/)
- [W3C, RDF `1.1` Semantics : les règles sur les classes](https://www.w3.org/TR/rdf11-mt/)
- [W3C, SPARQL `1.1` Query Language](https://www.w3.org/TR/sparql11-query/)

## Vidéos et liens

- [Vidéo — Michel Héon : ontologie, graphe de connaissance et web sémantique en 10 minutes](https://youtu.be/UlxLBmDk9oM)
- [Vidéo — Kalaa info : le modèle RDF, première partie](https://youtu.be/XXz4gFkmY8M)
- [Wikidata, un graphe de connaissance public](https://www.wikidata.org/)
