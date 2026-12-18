---
id: Timmy-INF-BDD-GCON-001
titre: Graphes de connaissance : ontologie, triplets RDF et inférence
niveau: avance
classe: BAC+3
tags: [but-informatique, graphe de connaissance, ontologie, RDF, triplet, SPARQL, OWL, inférence, intelligence artificielle]
ordre: 3
resume: Un graphe de connaissance relie des concepts par des relations qui ont un sens, décrit par une ontologie. Il réunit des sources variées et en déduit des faits nouveaux. Moteurs de recherche, assistants et recommandations s'en servent.
---

> **Vient de** · [bases orientées graphe](bases-orientees-graphe.md) · [bases relationnelles et SQL (Structured Query Language)](bases-relationnelles-sql.md)
>
> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.10 « Nouveaux paradigmes de base de données » ; compétence « Gérer », niveau 2, « AC24.04 : Manipuler des données hétérogènes »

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

## Une règle de déduction

La transitivité s'écrit comme une règle :

- **Si.** $(a, \text{faitPartieDe}, b)$ et $(b, \text{faitPartieDe}, c)$ sont dans le graphe.
- **Alors.** On ajoute $(a, \text{faitPartieDe}, c)$.

On applique la règle tant qu'elle ajoute des triplets. Quand plus rien ne change, le graphe est **fermé** pour cette règle.

## Avec ou sans RDF

RDF n'est pas obligatoire. Smals Research note qu'une base comme Neo4j ou TigerGraph forme un graphe de connaissance si elle remplit les trois conditions. RDF apporte une forte standardisation et un sens riche, mais sa complexité freine son usage dans les applications métier, où un modèle plus simple suffit souvent.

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
ecrits = {("roulement", "broche"), ("joint", "broche"), ("broche", "Tour"),
          ("moteur", "Tour"), ("bobinage", "moteur")}       # (a, faitPartieDe, b)

graphe = set(ecrits)
passe = 0
while True:
    passe += 1
    nouveaux = {(a, c) for a, b in graphe for b2, c in graphe if b == b2} - graphe
    print("passe", passe, ":", sorted(nouveaux))
    if not nouveaux:
        break
    graphe |= nouveaux

print("déduits :", len(graphe - ecrits))
print("composants du tour :", sorted(a for a, b in graphe if b == "Tour"))
```

# Pièges classiques

> **Piège classique** : confondre base orientée graphe et graphe de connaissance. La première vise la vitesse des parcours ; le second vise le sens et la déduction. Un même logiciel peut porter les deux.

> **Piège n°2** : donner deux identifiants à la même chose. « Tour 2 » dans la base de maintenance et « T2 » dans la documentation deviennent deux nœuds sans lien. Les IRI et la détection des doublons servent à les réunir.

> **Piège n°3** : écrire des règles qui se contredisent. Si une règle dit « une machine n'est pas un composant » et une donnée met une machine dans une autre, le raisonneur signale une incohérence : il faut corriger la donnée ou la règle.

# Exercices corrigés

## Exercice 1 — Écrire des triplets

Écrire en triplets : « La presse P1 est une machine de l'atelier de formage. Alice est intervenue sur la presse P1. »

**Solution**

| Sujet | Prédicat | Objet |
|---|---|---|
| P1 | type | Machine |
| P1 | estDansAtelier | Formage |
| Alice | intervientSur | P1 |

Chaque phrase devient un ou plusieurs triplets. Le nom « presse P1 » devient un IRI, par exemple `at:P1`.

## Exercice 2 — Une requête SPARQL

Écrire la requête qui donne les techniciens intervenus sur une machine de l'atelier de formage.

**Solution**

```sparql
PREFIX at: <https://exemple.fr/atelier#>
SELECT DISTINCT ?technicien
WHERE {
  ?technicien at:intervientSur ?machine .
  ?machine at:estDansAtelier at:Formage .
}
```

Les deux motifs partagent la variable `?machine` : c'est l'équivalent d'une jointure, sans clé à écrire.

## Exercice 3 — Une déduction sur plusieurs niveaux (exercice pivot : documentation de maintenance)

Une nomenclature compte : bille → roulement → broche → tour, et vis → moteur → tour.

1. Combien de triplets `faitPartieDe` déduit la règle de transitivité ?
2. Combien de passes faut-il pour que le graphe soit fermé ?

**Solution**

1. La chaîne bille → roulement → broche → tour a 4 éléments. Chaque élément fait partie de tous ceux qui sont au-dessus de lui : $3 + 2 + 1 = 6$ triplets, dont 3 écrits, donc 3 déduits. La chaîne vis → moteur → tour donne $2 + 1 = 3$ triplets, dont 2 écrits, donc 1 déduit. En tout, 4 triplets déduits.

2. La première passe ajoute les liens à deux pas : (bille, broche), (roulement, tour), (vis, tour). La seconde ajoute le lien à trois pas : (bille, tour). La troisième passe n'ajoute rien : il faut 3 passes, dont la dernière constate que tout est fermé.

```python run
ecrits = {("bille", "roulement"), ("roulement", "broche"), ("broche", "tour"),
          ("vis", "moteur"), ("moteur", "tour")}

graphe, passe = set(ecrits), 0
while True:
    passe += 1
    nouveaux = {(a, c) for a, b in graphe for b2, c in graphe if b == b2} - graphe
    print("passe", passe, ":", sorted(nouveaux))
    if not nouveaux:
        break
    graphe |= nouveaux
print("triplets déduits :", len(graphe - ecrits), "; passes :", passe)
```

# Ce qu'il faut retenir

- Un graphe de connaissance intègre des sources variées, s'appuie sur une ontologie et déduit des faits nouveaux.
- L'ontologie décrit les classes, les relations et les règles du domaine, sans données.
- En RDF, chaque fait est un triplet sujet, prédicat, objet ; chaque ressource a un IRI.
- SPARQL cherche des motifs de triplets ; `+` suit une relation sur plusieurs pas.
- L'inférence applique les règles jusqu'à ce que plus rien ne change.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Décrire un domaine | ontologie (classes, relations, règles) | L'ontologie |
| Écrire un fait | triplet sujet, prédicat, objet | Exercice 1 |
| Éviter les doublons entre sources | un IRI par ressource | Le modèle RDF |
| Interroger | SPARQL, `SELECT … WHERE { motif }` | Exercice 2 |
| Déduire | règle appliquée jusqu'à la fermeture | Exemple travaillé |

# Ressources et liens

- [K. Fokou, Les graphes de connaissance, incontournable pour l'intelligence artificielle (Smals Research, 2020)](https://www.smalsresearch.be/les-graphes-de-connaissance-incontournable-pour-lintelligence-artificielle-2/)
- [P. Leleux, Les technologies graphes, leurs applications et leurs outils, partie 2 : graphes de connaissance, RDF (Smals Research, 2025)](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-2)
- [W3C, RDF `1.1` Primer](https://www.w3.org/TR/rdf11-primer/)
- [W3C, SPARQL `1.1` Query Language](https://www.w3.org/TR/sparql11-query/)
- [Wikidata, un graphe de connaissance public](https://www.wikidata.org/)
- [Vidéos : graphe de connaissance, ontologie et RDF (YouTube)](https://www.youtube.com/results?search_query=graphe+de+connaissance+ontologie+RDF)
