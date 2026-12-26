---
titre: Progression en informatique, de la première boucle à l'application
niveau: avance
tags: [parcours, progression, informatique]
ordre: 1
resume: Les cours d'informatique dans l'ordre de lecture, chapitre par chapitre, avec ce que chacun apprend à faire et un chemin court selon votre projet.
---

> Un même exemple revient dans la plupart des cours : la **GMAO** (gestion de la maintenance assistée par ordinateur) d'un atelier d'usinage. On la programme, on la modélise, puis on lui donne une base de données et des pages web.

# Le chemin d'ensemble

```mermaid
flowchart TB
    PY["Python<br/>programmer"] --> UML["UML<br/>dessiner le système"]
    UML --> BES["Analyse du besoin<br/>décrire l'usage"]
    BES --> DDD["Conception logicielle<br/>modéliser le métier"]
    DDD --> PAT["Design patterns<br/>solutions éprouvées"]
    DDD --> WEB["Développement web<br/>pages et API"]
    PY --> BDD["Bases de données<br/>ranger et interroger"]
    WEB --> ARC["Architecture<br/>assembler et livrer"]
    BDD --> ARC
    BDD --> IA["Intelligence artificielle<br/>apprendre par l'exemple"]
    ARC --> SEC["Sécurité<br/>réagir à une attaque"]
```

# Python

Écrire un programme, puis l'organiser en objets.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Les boucles en Python](../python/boucles-python.md) | BAC+1 | Répéter une action et cumuler une somme |
| 2 | [Programmation orientée objet en Python](../python/poo.md) | Terminale | Créer une classe et protéger ses données |
| 3 | [Héritage, polymorphisme et protocoles en Python](../python/poo-heritage-polymorphisme.md) | BAC+1 | Réutiliser une classe sans copier son code |

# UML

Dessiner un logiciel avant de l'écrire.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [UML 2 : les diagrammes de structure](../uml/uml2-par-la-pratique.md) | BAC+1 | Dessiner les classes et leurs liens |
| 2 | [UML 2 : les diagrammes de comportement](../uml/uml-diagrammes-comportement.md) | BAC+1 | Dessiner ce que fait le système, étape par étape |

# Analyse du besoin

Écrire ce que l'utilisateur attend, puis le tester.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Décrire un cas d'utilisation : scénarios, règles de gestion et tests d'acceptation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md) | BAC+1 | Écrire un scénario et ses tests d'acceptation |

# Conception logicielle

Construire le logiciel autour du métier, avec la conception pilotée par le domaine (DDD, *Domain-Driven Design*).

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Le langage omniprésent et les contextes délimités](../conception-logicielle/ddd-langage-et-contextes.md) | BAC+2 | Partager les mots du métier et découper le logiciel |
| 2 | [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md) | BAC+2 | Modéliser les objets du métier et leurs règles |
| 3 | [Écrire les tests d'abord : le développement piloté par les tests](../conception-logicielle/tests-d-abord.md) | BAC+2 | Écrire le test avant le code |
| 4 | [L'architecture hexagonale : ports et adaptateurs](../conception-logicielle/architecture-hexagonale.md) | BAC+3 | Séparer le métier de la base de données et du web |

# Design patterns

Reconnaître un problème courant et lui appliquer une solution connue.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Patrons de conception : principes SOLID et patrons de création](../design-patterns/design-patterns.md) | BAC+2 | Appliquer SOLID et choisir comment créer un objet |
| 2 | [Patrons de conception structurels](../design-patterns/design-patterns-structurels.md) | BAC+2 | Assembler des objets sans figer le code |
| 3 | [Patrons de conception : les patrons comportementaux](../design-patterns/design-patterns-comportementaux.md) | BAC+2 | Répartir le travail entre les objets |

# Bases de données

Ranger les données, puis les retrouver.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Bases relationnelles et SQL : tables, clés et jointures](../bases-de-donnees/bases-relationnelles-sql.md) | Terminale | Créer des tables et les interroger en SQL |
| 2 | [Concevoir une base de données, du besoin aux tables](../bases-de-donnees/concevoir-une-base.md) | BAC+1 | Dessiner le besoin, puis en déduire les tables |
| 3 | [Jointures SQL : interne, externes, auto-jointure et anti-jointure](../bases-de-donnees/jointures-sql.md) | BAC+1 | Choisir la bonne jointure |
| 4 | [SQL, regrouper, comparer et réutiliser une requête](../bases-de-donnees/sql-groupes-fenetres-vues.md) | BAC+1 | Calculer un total, une part, un cumul et un rang |
| 5 | [Normaliser une base, ranger chaque information une seule fois](../bases-de-donnees/normaliser-une-base.md) | BAC+2 | Découper une table sans perdre ni inventer de ligne |
| 6 | [Transactions et accès simultanés, pour que rien ne se perde](../bases-de-donnees/transactions-acces-simultanes.md) | BAC+2 | Écrire à plusieurs sans perdre une mise à jour |
| 7 | [Index et requêtes rapides, pour trouver sans tout lire](../bases-de-donnees/index-requetes-rapides.md) | BAC+2 | Trouver une ligne sans lire toute la table |
| 8 | [Protéger une base de données, droits, injections et journal](../bases-de-donnees/proteger-une-base.md) | BAC+2 | Donner les droits utiles et fermer la porte aux injections |
| 9 | [Données justes et vie privée, contrôler, garder, effacer](../bases-de-donnees/qualite-donnees-vie-privee.md) | BAC+2 | Mesurer la qualité et respecter les personnes |
| 10 | [Algèbre relationnelle, transformer une requête sans changer sa réponse](../bases-de-donnees/algebre-relationnelle.md) | BAC+2 | Comprendre comment la base réécrit une requête |
| 11 | [Choisir une base NoSQL, documents, clés et colonnes larges](../bases-de-donnees/choisir-base-nosql.md) | BAC+3 | Ranger les données selon les lectures |
| 12 | [Répartir une base sur plusieurs serveurs](../bases-de-donnees/repartir-une-base.md) | BAC+3 | Copier, découper et survivre à une panne |
| 13 | [Entrepôt de données, faire des bilans sans ralentir le travail](../bases-de-donnees/entrepot-de-donnees.md) | BAC+3 | Construire des bilans justes et rapides |
| 14 | [Mesures en continu, ranger, résumer et alerter](../bases-de-donnees/mesures-en-continu.md) | BAC+3 | Suivre des capteurs et régler une alerte |
| 15 | [Recherche par le sens, comparer des vecteurs](../bases-de-donnees/recherche-par-le-sens.md) | BAC+3 | Retrouver un document sans connaître ses mots |
| 16 | [Sauvegarder et dimensionner une base de données](../bases-de-donnees/sauvegarder-dimensionner.md) | BAC+3 | Repartir après une panne et prévoir la charge |
| 17 | [Bases orientées graphe : nœuds, relations et requêtes Cypher](../bases-de-donnees/bases-orientees-graphe.md) | BAC+2 | Interroger des relations avec Cypher |
| 18 | [Graphes de connaissance : ontologie, triplets RDF et inférence](../bases-de-donnees/graphes-de-connaissance.md) | BAC+3 | Relier des concepts et en déduire des faits |
| 19 | [Calculer sur un très grand graphe, une étape à la fois](../bases-de-donnees/calculer-sur-un-grand-graphe.md) | BAC+3 | Répartir un calcul de graphe et compter ses messages |
| 20 | [Protéger une base en profondeur, clés, traces et anonymat](../bases-de-donnees/proteger-une-base-en-profondeur.md) | BAC+3 | Chiffrer, garder des traces et mesurer un anonymat |
| 21 | [Une base SQL sur plusieurs villes, un seul ordre pour tous](../bases-de-donnees/base-sql-sur-plusieurs-villes.md) | BAC+3 | Survivre à la perte d'une ville et prévoir l'attente |

# Développement web

Montrer l'application à l'utilisateur.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Le HTML sémantique : structurer une page web](../developpement-web/html-semantique.md) | BAC+1 | Structurer une page |
| 2 | [CSS : sélecteurs, cascade et mise en page](../developpement-web/css-mise-en-page.md) | BAC+1 | Mettre la page en forme |
| 3 | [L'accessibilité numérique et le RGAA](../developpement-web/accessibilite-rgaa.md) | BAC+2 | Rendre la page utilisable par tous |
| 4 | [HTTP et API REST : exposer le domaine sur le web](../developpement-web/http-api-rest.md) | BAC+2 | Faire dialoguer la page et le serveur |

# Architecture des applications

Assembler les programmes, les livrer et les garder en marche.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Virtualisation et cloud, partager des machines et payer à l'usage](../architecture/virtualisation-et-cloud.md) | BAC+2 | Partager une machine et prévoir la facture |
| 2 | [Architecture en trois couches et MVC, séparer l'écran, les règles et les données](../architecture/architecture-trois-couches.md) | BAC+2 | Séparer l'affichage, le métier et les données |
| 3 | [Contrats d'API, JSON et OpenAPI pour échanger sans surprise](../architecture/contrats-api-openapi.md) | BAC+2 | Écrire un contrat que les deux côtés respectent |
| 4 | [Couplage, cohésion et tests, écrire du code qui se modifie sans crainte](../architecture/couplage-cohesion-tests.md) | BAC+2 | Découper pour modifier et tester sans crainte |
| 5 | [Monolithe ou microservices, découper une application au bon moment](../architecture/monolithe-ou-microservices.md) | BAC+3 | Décider s'il faut séparer l'application |
| 6 | [Conteneurs et Kubernetes, livrer la même chose partout](../architecture/conteneurs-kubernetes.md) | BAC+3 | Livrer le même programme partout, sans coupure |
| 7 | [Intégration et déploiement continus, livrer souvent sans trembler](../architecture/integration-deploiement-continus.md) | BAC+3 | Tester et livrer chaque modification |
| 8 | [Architecture événementielle, annoncer un fait au lieu d'appeler chacun](../architecture/architecture-evenementielle.md) | BAC+3 | Publier un fait et supporter les doublons |
| 9 | [Monter en charge, servir dix fois plus de visiteurs](../architecture/monter-en-charge.md) | BAC+3 | Servir plus de monde sans gaspiller |
| 10 | [Authentification, sessions, jetons et OAuth](../architecture/authentification-oauth-jwt.md) | BAC+3 | Vérifier qui parle et ce qu'il peut faire |
| 11 | [Observabilité et fiabilité, savoir avant le client que le site va mal](../architecture/observabilite-fiabilite.md) | BAC+3 | Suivre un service et régler ses alertes |
| 12 | [Choisir son architecture, décider et savoir pourquoi](../architecture/choisir-son-architecture.md) | BAC+3 | Comparer, décider et garder les raisons |
| 13 | [Un modèle de langage sur sa propre machine](../architecture/modele-de-langage-local.md) | BAC+3 | Prévoir la mémoire et la vitesse d'un modèle |

# Intelligence artificielle

Apprendre à partir d'exemples, puis surveiller le résultat.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Apprendre par l'exemple, entraîner et juger un modèle](../intelligence-artificielle/apprendre-par-l-exemple.md) | BAC+3 | Juger un modèle et choisir un seuil selon le coût des erreurs |
| 2 | [Réseaux de neurones, apprendre en corrigeant ses erreurs](../intelligence-artificielle/reseaux-de-neurones.md) | BAC+3 | Construire un réseau, régler son apprentissage et compter ses paramètres |
| 3 | [Suivre un modèle en service, quand le monde change sans prévenir](../intelligence-artificielle/suivre-un-modele-en-service.md) | BAC+3 | Mesurer une dérive et remplacer un modèle sans risque |
| 4 | [Réduire les dimensions, résumer cinquante mesures en deux](../intelligence-artificielle/reduire-les-dimensions.md) | BAC+3 | Résumer un tableau large et repérer une pièce anormale |

# Sécurité

Protéger ce que l'on livre, et réagir quand une attaque passe quand même.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Réagir à un incident de sécurité, de l'alerte au retour à la normale](../securite/reagir-a-un-incident.md) | BAC+3 | Isoler, prévenir, restaurer, et chiffrer le temps gagné |
| 2 | [Clés, signatures et certificats, se parler en secret sans s'être rencontrés](../securite/cles-signatures-certificats.md) | BAC+2 | Convenir d'un secret et vérifier une signature |
| 3 | [Livrer un logiciel sans ouvrir la porte, du code au serveur](../securite/livrer-sans-ouvrir-la-porte.md) | BAC+3 | Protéger la chaîne de livraison et trier les failles |

# Un chemin court selon votre projet

| Votre projet | Cours à lire, dans l'ordre |
|---|---|
| Débuter en programmation | [Boucles](../python/boucles-python.md), puis [objets](../python/poo.md) |
| Interroger une base | [Bases relationnelles](../bases-de-donnees/bases-relationnelles-sql.md), puis [jointures](../bases-de-donnees/jointures-sql.md) |
| Faire une page web | [HTML](../developpement-web/html-semantique.md), [CSS](../developpement-web/css-mise-en-page.md), puis [accessibilité](../developpement-web/accessibilite-rgaa.md) |
| Concevoir une application | [Cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md), [langage du métier](../conception-logicielle/ddd-langage-et-contextes.md), puis [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md) |
| Prévoir une panne ou un défaut | [Qualité des données](../bases-de-donnees/qualite-donnees-vie-privee.md), [apprendre par l'exemple](../intelligence-artificielle/apprendre-par-l-exemple.md), puis [suivi en service](../intelligence-artificielle/suivre-un-modele-en-service.md) |
| Préparer une réponse aux attaques | [Sauvegarder](../bases-de-donnees/sauvegarder-dimensionner.md), [observabilité](../architecture/observabilite-fiabilite.md), puis [réagir à un incident](../securite/reagir-a-un-incident.md) |

# Les liens avec les mathématiques

- [Algorithmique et boucles](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md) prépare le premier cours de Python.
- [Modéliser des relations avec des graphes](../../mathematiques/fil-6-graphes-reseaux/graphes-modeles-relations.md) prépare les bases orientées graphe.
- [Probabilités conditionnelles](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) et [dérivées](../../mathematiques/fil-1-linearite/derivees-differentielles.md) préparent l'intelligence artificielle.
