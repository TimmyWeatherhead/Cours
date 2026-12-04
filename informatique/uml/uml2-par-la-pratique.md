---
titre: UML 2 par la pratique
tags: [uml, modelisation, analyse, conception, architecture]
niveau: debutant-expert
ordre: 1
resume: Les 14 diagrammes UML 2.5 par la pratique, la démarche par études de cas de Pascal Roques, les bonnes pratiques Agile Modeling et les outils modernes.
---

# Introduction : qu'est-ce qu'UML ?

**UML** (*Unified Modeling Language*) est un **langage de modélisation graphique** destiné à comprendre, spécifier, concevoir et documenter les systèmes logiciels. Ce n'est **pas une méthode** : UML dit *comment dessiner*, pas *quoi dessiner ni dans quel ordre*. C'est le rôle de la démarche — celle que Pascal Roques enseigne depuis plus de 25 ans à travers son ouvrage de référence, *UML 2 par la pratique* (Eyrolles, 6e édition, 2021, couvrant UML 2.5).

**Repères historiques** :

- **1995-1997** : fusion des approches de **Grady Booch** (méthode Booch), **James Rumbaugh** (OMT) et **Ivar Jacobson** (OOSE — inventeur des cas d'utilisation), les « trois amis », réunis chez Rational → UML 1.0.
- **1997** : UML devient un standard de l'**OMG** (*Object Management Group*).
- **2005** : UML 2 — refonte majeure (fragments d'interactions, activités à jetons, composants…).
- **2017 → 2023+** : UML **2.5 / 2.5.1** — consolidation, 14 types de diagrammes, standard ISO.

**Pourquoi modéliser encore, à l'ère de l'agile ?**

1. **Communiquer** : un diagramme de classes vaut mille malentendus de réunion.
2. **Spécifier** : les diagrammes d'interaction et de cas d'utilisation sont le matériau des tests d'acceptation (cf. cours *analyse du besoin*, §10).
3. **Découvrir** : dessiner révèle les trous dans la compréhension du domaine.
4. **Décider** : un diagramme de déploiement ou de composants structure les choix techniques.

**La leçon de Roques, d'entrée** : on ne dessine pas *tous* les diagrammes pour *tous* les projets. Un projet typique utilise 4 à 6 types de diagrammes, choisis selon la question à laquelle on veut répondre. C'est la thèse centrale de *UML 2 par la pratique* : **la modélisation est pilotée par les questions, pas par la checklist**.

## La taxonomie des 14 diagrammes (UML 2.5)

```mermaid
flowchart LR
  UML["Diagrammes UML 2.5"]
  UML --> S["Structure : ce que le système est"]
  UML --> C["Comportement : ce que le système fait"]
  S --> classes["Classes ★"]
  S --> objets["Objets"]
  S --> paquetages["Paquetages"]
  S --> composants["Composants"]
  S --> deploiement["Déploiement"]
  S --> composite["Structure composite"]
  S --> profil["Profil"]
  C --> cu["Cas d'utilisation ★"]
  C --> activites["Activités"]
  C --> etats["États-transitions"]
  C --> I["Interactions"]
  I --> sequence["Séquence ★"]
  I --> communication["Communication"]
  I --> apercu["Aperçu d'interaction"]
  I --> timing["Timing"]
```

★ : les trois diagrammes les plus utilisés.

Deux grandes familles :

- **Diagrammes de structure** (*statiques*) : ce que le système **est** — classes, objets, paquetages, composants, déploiement, structure composite, profil.
- **Diagrammes de comportement** (*dynamiques*) : ce que le système **fait** — cas d'utilisation, activités, états-transitions, et les 4 diagrammes d'**interactions** (séquence, communication, aperçu d'interaction, timing).

## La démarche « par la pratique » (Roques)

Le fil conducteur du livre de Roques, que ce cours suit, est de faire vivre les diagrammes **dans l'ordre d'un vrai projet** :

| Phase | Questions posées | Diagrammes dominants |
|---|---|---|
| **Expression des besoins** | Que doit faire le système ? Pour qui ? | **Cas d'utilisation** + descriptions textuelles |
| **Analyse du domaine** | Quels concepts, quelles règles métier ? | **Classes** (vue domaine), objets, **états** pour les entités à cycle de vie |
| **Conception dynamique** | Comment les objets collaborent-ils ? | **Séquence**, communication, **activités** |
| **Architecture & implémentation** | Comment s'organise le code ? Comment se déploie ? | Paquetages, **composants**, déploiement |

> **Principe directeur** : commencez toujours par les **cas d'utilisation** (le besoin), puis les **classes** (le domaine). Un diagramme sans question posée est un diagramme jetable.

# Diagramme de cas d'utilisation

**Intention** : représenter ce que le système doit faire du point de vue de ses **utilisateurs** (acteurs) — la frontière fonctionnelle du système.

## Éléments de notation

| Élément | Notation | Rôle |
|---|---|---|
| **Acteur** | Bonhomme (ou rectangle avec `«actor»` pour un système externe) | Rôle joué à l'extérieur du système |
| **Cas d'utilisation** | Ellipse, nom en **infinitif** | Une fonctionnalité observable de l'extérieur |
| **Association** | Ligne pleine | L'acteur participe au cas |
| **Système** | Rectangle englobant | La frontière (nom du système en haut) |
| **`«include»`** | Pointillé fléché vers le cas inclus | Le cas de base exécute **toujours** le cas inclus |
| **`«extend»`** | Pointillé fléché **vers le cas de base** | Comportement **optionnel/conditionnel** |
| **Généralisation** | Ligne pleine, triangle **vide** vers le parent | Spécialisation d'acteur ou de cas |

**Sens de la flèche — le piège n°1 du débutant** : `«include»` part du cas **de base** vers le cas inclus (« Retirer » --include--> « S'authentifier ») ; `«extend»` part du cas **d'extension** vers le cas de base (« Retenir la carte » --extend--> « S'authentifier »). Moyen mnémotechnique : dans les deux cas, **la flèche pointe vers ce qui est réutilisé ou enrichi**.

```mermaid
usecase-beta
direction LR
actor Client
actor SB("Système bancaire")
systemBoundary DAB["Distributeur de billets"]
  RET("Retirer de l'argent")
  VIR("Effectuer un virement")
  AUTH("S'authentifier")
  RECU("Retenir la carte")
end
Client --> RET
Client --> VIR
RET --> SB
VIR --> SB
RET ..> : include AUTH
VIR ..> : include AUTH
RECU ..> : extend AUTH
```

## Règles d'or (Roques + bonnes pratiques modernes)

1. **Pas de décomposition fonctionnelle** : les cas d'utilisation ne sont pas un organigramme. « Saisir le code », « Vérifier le code » ne sont **pas** des cas — ce sont des étapes de la description textuelle d'un seul cas « S'authentifier ».
2. **Nom à l'infinitif**, une action observable : « Retirer de l'argent », pas « Retrait ».
3. **Chaque cas se décrit textuellement** (préconditions, scénario nominal, alternatives, exceptions, postconditions) — le diagramme seul ne suffit jamais. Voir le cours *Description textuelle d'un scénario*.
4. **L'acteur est un rôle, pas une personne** : Marie peut être à la fois « Client » et « Opérateur ».
5. **Acteur secondaire** : celui qui **reçoit** des informations sans déclencher (système bancaire, service d'impression).
6. **Limitez à 10-15 cas par diagramme** ; au-delà, regroupez par paquetages ou par acteurs.
7. **Pratique agile (Ambler, *Agile Modeling*)** : « modélisez juste assez » — un diagramme de cas d'utilisation global à main levée + les descriptions textuelles des cas *prioritaires* seulement. Les autres s'écriront quand on les développera.

# Diagramme de classes

**Intention** : la pierre angulaire d'UML — représenter les **concepts du domaine** (analyse) ou les **classes du code** (conception), leurs **données** (attributs), leur **comportement** (opérations) et leurs **relations**.

## La classe : trois compartiments

```text
┌──────────────────────────────┐
│        NomDeLaClasse         │   «stéréotype» / {abstract} au-dessus
├──────────────────────────────┤
│ - attribut : Type            │   - privé   + public   # protégé   ~ paquetage
│ / attributDerive : Type      │   / = calculé
├──────────────────────────────┤
│ + operation(p : Type): Retour│   souligné = statique
│ + operationAbstraite()       │   italique = abstraite
└──────────────────────────────┘
```

## Les relations — le cœur du diagramme

| Relation | Notation | Sémantique | Exemple |
|---|---|---|---|
| **Association** | ligne pleine | lien structurel « connaît » | Client — Compte |
| **Association navigable** | flèche | sens d'accès en mémoire | Commande --> Client |
| **Agrégation** | losange **blanc** (côté conteneur) | « a un… mais survivable » | Équipe ○— Joueurs |
| **Composition** | losange **noir** | « fait partie de…, cycle de vie lié » | Maison ◆— Pièces |
| **Héritage** | triangle **blanc** (côté mère) | « est un » | CompteEpargne —|> CompteBancaire |
| **Réalisation** | triangle + pointillés | « implémente » | Cercle ..|> Forme |
| **Dépendance** | pointillés fléchés | usage temporaire | Panier ..> Tarification |

**Multiplicités** (à chaque extrémité d'association) : `1`, `0..1`, `0..*` (étoile = n'importe quel nombre), `1..*`, `3..7`. Une association peut porter des **rôles** (`emprunteur`, `preteur`) et devenir une **classe d'association** (une `Réservation` entre un `Membre` et un `Créneau`).

## Agrégation ou composition ? Le test décisif

- **Composition** : si le contenant disparaît, le contenu disparaît. `Commande` et ses `LigneCommande` : supprimer la commande supprime ses lignes. **Losange noir**.
- **Agrégation** : le contenu peut exister seul ou être réaffecté. `Equipe` et `Joueur` : dissoudre l'équipe ne supprime pas les joueurs. **Losange blanc**.

> En pratique : la plupart des associations UML « weak » deviennent en code des attributs simples ; la composition se traduit souvent par `cascade delete` ou par des objets créés et détruits ensemble. Le choix UML est **une décision métier** avant d'être une décision technique.

## De l'analyse à la conception : les trois vues d'un diagramme de classes

Roques distingue trois niveaux d'un même diagramme — une pratique essentielle :

1. **Vue domaine (analyse)** : les concepts métier et leurs règles — `Compte`, `Client`, `Virement`, sans types précis ni méthodes techniques.
2. **Vue conception** : types précis, visibilités, navigabilité, design patterns choisis.
3. **Vue implémentation** : mappée sur le langage (cf. cours *design patterns*, §9.1 : Repository, DTO…).

**Bonne pratique moderne** : ne maintenez que la **vue domaine** comme référence durable ; les vues conception/implémentation sont des instantanés qui vieillissent vite — le code, lui, ne ment jamais (*UML Distilled*, Fowler : « le diagramme le plus utile est celui qui vient d'être jeté après avoir servi à décider »).

```mermaid
classDiagram
  direction TB
  class Client {
    -nom : String
    -adresse : String
  }
  class CompteBancaire {
    <<abstract>>
    -solde : Decimal
    +debiter(m : Decimal)
    +get_solde() Decimal
  }
  class CompteEpargne {
    -tauxInteret : Decimal
    +calculerInterets()
  }
  Client "1" o-- "0..*" CompteBancaire : possède
  CompteBancaire <|-- CompteEpargne
```

## Diagramme d'objets

**Intention** : un **instantané** du diagramme de classes à un instant donné — des instances avec leurs valeurs. Utile pour valider la compréhension des multiplicités et illustrer un scénario.

```text
client1 : Client          compte1 : CompteEpargne
  nom = "Dupont"            solde = 1250.00
                            taux = 0.02
```

Notation : `nomObjet : Classe` souligné, attributs = `nom = valeur`. Un objet sans nom (`: Compte`) est anonyme.

# Les diagrammes d'interactions

Les **4 diagrammes d'interaction** (séquence, communication, aperçu d'interaction, timing) montrent la **même information** sous des angles différents. Le **diagramme de séquence** est de loin le plus utilisé — les trois autres le complètent occasionnellement.

## Diagramme de séquence

**Intention** : montrer les **échanges de messages entre objets dans l'ordre chronologique** — la vision dynamique de la collaboration.

```mermaid
sequenceDiagram
  autonumber
  actor Client
  participant DAB as : DAB
  participant SB as : SystèmeBancaire
  Client->>+DAB: retirer(montant)
  DAB->>+SB: verifierSolde(compte, montant)
  SB-->>-DAB: soldeSuffisant
  DAB->>+SB: enregistrerDebit(compte, montant)
  SB-->>-DAB: ok
  DAB-->>-Client: billets, reçu et carte
```

**Éléments** :

- **Ligne de vie** (`: Classe` ou `objet : Classe`) : la colonne verticale, surmontée de l'icône de l'acteur ou de l'objet.
- **Bande d'activation** : rectangle fin qui matérialise la durée de vie de l'objet pendant l'échange.
- **Message synchrone** (flèche pleine) : l'émetteur **attend** la réponse — recrée une bande d'activation chez le récepteur.
- **Message asynchrone** (flèche pleine, tête ouverte) : l'émetteur ne bloque pas (événements, messages de files).
- **Réponse** (flèche pointillée) : retour de valeur.
- **Message de création** : flèche vers une ligne de vie naissante (`«create»`) ; **destruction** : croix `X` en fin de ligne de vie.
- **Messages trouvés/perdus** : flèche venant du bord du diagramme (signal externe) ou vers le bord.

### Les fragments combinatoires (UML 2) — l'outil clé de l'expert

Un **fragment** (`cadre` avec un opérateur en coin) permet d'exprimer la logique de contrôle :

| Opérateur | Nom | Sémantique |
|---|---|---|
| `alt` | alternatives | plusieurs branches séparées par des pointillés, une seule exécutée [garde] |
| `opt` | option | exécute si [garde] vraie |
| `loop` | boucle | répétition `loop [n fois]` ou `loop [tant que garde]` |
| `par` | parallèle | régions exécutées **en parallèle** (concurrence !) |
| `break` | rupture | si [garde] vraie, exécute le fragment puis **abandonne le reste** du fragment qui le contient |
| `ref` | référence | pointe vers un autre diagramme d'interaction (factorisation) |
| `sd` | frame englobante | cadre global du diagramme |

```mermaid
sequenceDiagram
  actor Client
  participant DAB as : DAB
  participant SB as : SystèmeBancaire
  Client->>DAB: insérerCarte()
  loop tant que le code est faux, 3 fois au plus
    DAB->>Client: demanderCode()
    Client->>DAB: saisirCode(code)
    DAB->>SB: verifierCode(code)
    SB-->>DAB: résultat
  end
  break code faux 3 fois
    DAB->>Client: retenirCarte()
  end
  Client->>DAB: demanderRetrait(montant)
  DAB->>SB: verifierSolde(montant)
  SB-->>DAB: résultat
  alt solde suffisant
    DAB->>SB: debiter(montant)
    SB-->>DAB: ok
    DAB->>Client: délivrerBillets()
  else solde insuffisant
    DAB->>Client: messageErreur()
  end
  DAB->>Client: restituerCarte()
```

**Règles d'or** :

1. **Temps vertical, messages horizontaux** — plus un message est bas, plus il est tard.
2. Un séquence couvre **un seul scénario** (un chemin du cas d'utilisation). Le fragment `alt` juxtapose des variantes mais ne décrira jamais *tous* les chemins — ne cherchez pas l'exhaustivité (cf. cours *analyse du besoin*, « ne pas prendre en compte trop de cas »).
3. Le séquence système (acteur ⇄ système entier) est la **traduction directe** de la description textuelle du cas d'utilisation — Roques recommande de systématiser ce passage : chaque cas prioritaire gagne son séquence système.
4. **Pratique experte** : distinguez les niveaux — séquence *système* (analyse, acteur vs système) vs séquence *d'objet* (conception, objets internes). Ne mélangez pas.
5. **Asynchrone et concurrence** : le fragment `par` et les messages asynchrones documentent les architectures événementielles — crucial pour l'expert (microservices, `asyncio`).

## Diagramme de communication

**Version « topologique » du séquence** : objets reliés par leurs liens (issus du diagramme de classes), messages numérotés sur les liens : `1.1 : verifier()`. Utile pour voir **qui connaît qui** (structure), pas **quand** (ordre). En agile, on l'utilise rarement — mais il force une bonne question : *cet objet a-t-il vraiment besoin de connaître celui-là ?* (couplage).

## Aperçu d'interaction et diagramme de timing

- **Aperçu d'interaction** : un « organigramme de diagrammes de séquence » — fragments `alt`/`opt` qui référencent des `sd` via `ref`. Utile pour les scénarios à nombreux embranchements.
- **Timing** : contraintes temporelles sur l'évolution d'une valeur (domaine temps-réel/embedded). Hors périmètre du développement applicatif classique.

# Diagramme d'états-transitions (machine à états)

**Intention** : décrire le **cycle de vie d'une entité** — les états qu'elle traverse et les transitions (événements) qui les relient. **Un seul diagramme = une seule entité.**

**Éléments** :

- **État initial** : point noir plein ; **état final** : point noir cerclé.
- **État** : rectangle aux coins arrondis ; nom + actions internes :
    - `entry / action` — à l'entrée dans l'état ;
    - `do / activité` — pendant (peut être interrompue) ;
    - `exit / action` — à la sortie.
- **Transition** : flèche étiquetée `événement [garde] / action`.
- **États composés** : un état peut contenir des sous-états (hiérarchie) et des régions **parallèles** (concurrence : un `DAB` peut être simultanément en état `Réseau{connecté|coupé}` et état `Tiroir{ouvert|fermé}`).
- **Pseudo-états** : choix (losange), jonction, historique `H` (retour au dernier sous-état visité), fork/join.

```mermaid
stateDiagram-v2
  state "En attente" as EnAttente
  state "Payée" as Payee
  state "Annulée" as Annulee
  state "Remboursée" as Remboursee
  EnAttente : entry / notifierClient()
  Payee : do / préparerExpédition()
  [*] --> EnAttente
  EnAttente --> Payee : payer
  EnAttente --> Annulee : annuler
  Payee --> Remboursee : annuler / rembourser()
  Payee --> [*] : expédier
  Annulee --> [*]
  Remboursee --> [*]
```

**Quand l'utiliser** : uniquement pour les entités **à cycle de vie riche** (commande, inscription, incident, connexion). Si une classe a un attribut `statut` et que le code trie dessus (`if statut == ...`), c'est le signal qu'un diagramme d'états est nécessaire — et qu'en conception, le **pattern State** (cf. cours *design patterns*, §6.8) traduira le diagramme en code.

**Règles d'or** : transitions interdites = absentes du diagramme (pas d'exception à gérer) ; chaque état doit être **justifiable en une phrase métier** ; vérifiez que chaque chemin mène à un état final ou reste volontairement cyclique.

# Diagramme d'activités

**Intention** : modéliser un **flux de travail** — une logique de processus avec actions, décisions, parallélisme, échanges entre acteurs. C'est le diagramme le plus proche de l'organigramme, généralisé (jetons, concurrent, interruptions).

```mermaid
flowchart TD
  subgraph client ["Client"]
    debut@{ shape: sm-circ, label: "Début" }
    fusion{" "}
    choisir("Choisir les articles")
    corriger("Corriger le panier")
  end
  subgraph systeme ["Système"]
    verifier("Vérifier le stock")
    decision{"Stock suffisant ?"}
    enregistrer("Enregistrer la commande")
    fin@{ shape: fr-circ, label: "Fin" }
  end
  style debut fill:#8b5cf6,stroke:#8b5cf6
  style fin fill:#8b5cf6,stroke:#8b5cf6
  debut --> fusion --> choisir --> verifier --> decision
  decision -- "[oui]" --> enregistrer --> fin
  decision -- "[non]" --> corriger --> fusion
```

**Éléments** :

- **Action** : rectangle aux coins arrondis (une étape, atomique).
- **Nœud initial** (point noir) / **nœuds finals** : point noir cerclé (final d'activité, arrête toute l'activité) ou cercle barré d'une croix (final de flux, arrête seulement ce chemin).
- **Décision** : losange avec **[gardes]** obligatoires entre elles — `[oui]`, `[non]`, `[montant > 0]`.
- **Fusion** : losange sans garde (reconvergence).
- **Fork / Join** (barres épaisses) : **parallélisme** — plusieurs jetons, exécution concurrente, synchronisation.
- **Partitions (swimlanes)** : colonnes/rangées par acteur ou service — montrent **qui** fait quoi (essentiel pour les processus métier).
- **Signaux** : `envoi` (convexe) / `réception` (concave) — communication inter-processus.
- **Épingles (pins)** et flux d'**objets** : les données qui circulent entre actions.
- **Interrompable** : une région peut être interrompue par un événement (utile pour les timeouts).

**Différence avec la machine à états — classique de l'examen** : la machine à états décrit **ce qu'une seule entité subit** (centrée sur un objet, déclenchée par des événements) ; le diagramme d'activités décrit **un flux de travail** (centré sur un processus, séquencé par des actions qui finissent pour laisser place aux suivantes).

**Usages modernes** : processus métier (BPMN est le concurrent spécialisé — plus riche côté métier, voir §10), algorithmes à branches, workflows d'approbation. En code : les moteurs de workflow (Camunda, Temporal) implémentent ces sémantiques ; le **pattern Strategy** et la **Chain of Responsibility** (cours *design patterns*) en sont les versions orientées objets.

# Diagrammes d'implémentation : paquetages, composants, déploiement

## Diagramme de paquetages

**Intention** : organiser les éléments du modèle en **paquetages** (dossiers logiques) et documenter leurs dépendances.

Notation : dossier à onglet ; dépendance pointillée fléchée `A ..> B` signifie « A a besoin de B » ; `«import»` fusionne les éléments publics. **Règle d'or** : les dépendances ne doivent **jamais** former de cycle (sinon paquetages à fusionner ou interface à extraire). C'est l'outil des règles d'architecture (« la couche domaine ne dépend de rien », cf. architecture hexagonale, cours *design patterns* §9).

## Diagramme de composants

**Intention** : représenter les **briques logicielles remplaçables** (composants) et leurs **interfaces** — la vue architecturale modulaire.

- **Composant** : rectangle avec l'icône composant (ou stéréotype `«component»`).
- **Interface fournie** (`lollipop` — cercle) : les services offerts.
- **Interface requise** (`socket` — demi-cercle) : les services consommés.
- **Assemblage** : une interface requise se branche sur une interface fournie de même nom.

```mermaid
classDiagram
  direction LR
  class ServiceCommande {
    <<component>>
  }
  class ServiceStock {
    <<component>>
  }
  class IPassageCommande {
    <<interface>>
  }
  class IConsultationStock {
    <<interface>>
  }
  ServiceCommande ..|> IPassageCommande : fournit
  ServiceStock ..|> IConsultationStock : fournit
  ServiceCommande ..> IConsultationStock : «use»
```

Mermaid ne dessine pas la boule et la douille : le schéma utilise la notation équivalente d'UML, où le composant **réalise** l'interface qu'il fournit (pointillé, triangle vide) et **utilise** celle qu'il requiert (dépendance `«use»`).

> **Lien avec le code** : interface fournie = module `__init__.py` public / API REST ; interface requise = port injecté (DIP). Un composant ne connaît que les **interfaces** des autres — c'est la condition du remplacement (et du mock en test, cf. cours *analyse du besoin* §12).

## Diagramme de déploiement

**Intention** : représenter le **matériel** (nœuds) et le **logiciel déployé** — la vue physique.

- **Nœud** (`«device»` serveur, `«executionEnvironment»` conteneur, OS…) : cube 3D.
- **Artefacts** (`«artifact»`) : fichiers exécutables/bibliothèques déployés dans les nœuds.
- **Canaux de communication** : lignes entre nœuds étiquetées (HTTPS, AMQP…).

```mermaid
flowchart TB
  subgraph vps ["«device» VPS"]
    subgraph docker ["«executionEnvironment» Docker"]
      gw["«artifact» api-gateway"]
      app["«artifact» app-web.war"]
    end
  end
  subgraph cloud ["«executionEnvironment» Cloud managé"]
    db[("PostgreSQL")]
    backup[("Sauvegardes S3")]
  end
  gw -- "HTTPS" --> app
  app -- "JDBC (TLS)" --> db
  db -. "sauvegarde" .-> backup
```

**Pratique moderne** : en environnement cloud/conteneurs, le diagramme de déploiement UML cède souvent la place aux schémas d'architecture (C4 *Container*, §9) — mais la sémantique (nœuds, artefacts, canaux) reste le vocabulaire à connaître.

## Structure composite et profils (niveau avancé)

- **Structure composite** : la structure interne d'un composant (parts, ports, connecteurs) — précieux pour concevoir un composant réellement décomposable, rarement utilisé en pratique.
- **Profils** (`«profile»` + stéréotypes, contraintes, tagged values) : l'extension légère d'UML pour un domaine (SysML pour les systèmes embarqués en est le plus grand descendant). À utiliser avec parcimonie : un stéréotype non outillé n'est qu'un label.

# Quel diagramme pour quelle question ? (synthèse Roques)

| Question | Diagramme |
|---|---|
| Que doit faire le système ? Pour qui ? | **Cas d'utilisation** + description textuelle |
| Quels sont les concepts et règles du domaine ? | **Classes** (vue domaine) |
| Quels sont les états possibles de cette entité ? | **États-transitions** |
| Comment se déroule ce scénario pas à pas ? | **Séquence** (système puis objets) |
| Qui connaît qui dans la collaboration ? | **Communication** |
| Comment se déroule ce processus, avec qui, en parallèle ? | **Activités** (partitions) |
| Comment le code est-il organisé ? | **Paquetages**, **Composants** |
| Où tourne le logiciel ? | **Déploiement** |
| Quel est l'état du domaine à un instant donné ? | **Objets** |

# Bonnes pratiques modernes : UML à l'ère de l'agile

## Agile Modeling (Scott Ambler)

Les cinq pratiques qui rendent UML vivant dans une équipe agile :

1. **Model with a purpose** — chaque diagramme répond à une question précise ; si vous ne savez pas laquelle, ne le dessinez pas.
2. **Travel light** — la documentation qui n'est pas maintenue devient mensongère ; gardez le minimum vivant, jetez le reste.
3. **Just barely good enough** — un diagramme à main levée qui provoque la bonne discussion vaut mieux qu'un diagramme CASE parfait que personne ne relit.
4. **Multiple models in parallel** — passez du statique au dynamique : c'est en les confrontant (le séquence révèle les attributs manquants du diagramme de classes) qu'on découvre les trous.
5. **Active stakeholder participation** — les diagrammes de cas d'utilisation et d'activités se valident **avec le métier**, pas entre développeurs.

## Diagrammes as code : PlantUML et Mermaid

La pratique devenue standard dans les équipes d'ingénierie : **versionner les diagrammes dans le dépôt git**, comme le code. Avantages : diff, revue de code, régénération, cohérence.

```text
+ PlantUML : couvre presque tout UML 2.5, syntaxe déclarative
+ Mermaid : intégré nativement dans GitHub/GitLab Markdown — cas d'utilisation, séquence, états, classes, flux (utilisé dans ce cours)
+ Structurizr / C4 : architectures logicielles (§9.3)
- Outils graphiques (draw.io, Enterprise Architect) : pour les schémas libres et les modèles outillés
```

**Règle de gestion documentaire** : les fichiers `.puml`/`.mmd` vivent dans le dépôt (`docs/architecture/`), rendus en CI ; les `.svg` générés ne sont jamais édités à la main.

**Ce cours applique lui-même cette pratique** : chaque diagramme est écrit en Mermaid directement dans le texte du cours, et le site le dessine à la publication. Le bouton « Code » d'un schéma montre sa source : modifiable, diffable en revue de code, toujours identique à ce que le lecteur voit.

## Le modèle C4 (Simon Brown) — complément moderne d'UML

Pour l'**architecture** d'un système, le modèle C4 (Context, Containers, Components, Code) a largement remplacé les diagrammes de déploiement/composants UML, car il propose des **niveaux de zoom** normalisés pour un public varié :

| Niveau | Question | Équivalent UML |
|---|---|---|
| **C1 — Context** | Système + utilisateurs + systèmes externes | Diagramme de cas d'utilisation / contexte |
| **C2 — Containers** | Applications, bases, files de messages | Déploiement (vue logique) |
| **C3 — Components** | Modules dans un conteneur | Composants |
| **C4 — Code** | Classes d'un module | Classes / séquence |

> **Positionnement expert** : UML reste la référence pour les **détails de conception** (classes, interactions, états) et l'**analyse du besoin** (cas d'utilisation) ; C4 excelle pour la **communication d'architecture**. Les deux se complètent : C1/C2 en C4, C3/C4 en UML.

## UML et les tests (boucle avec l'analyse du besoin)

- Cas d'utilisation + descriptions textuelles → scénarios **Gherkin** (cf. cours *analyse du besoin*, §10).
- Diagramme d'états → **couverture des transitions** : chaque transition = au moins un test ; chaque [garde] = une classe d'équivalence.
- Séquence `alt`/`loop` → matrice de chemins de test (chaque branche d'un `alt`, itérations 0/1/n).
- Diagramme d'activités → tests d'intégration de bout en bout (chemins nominaux et d'exception).

## Erreurs fréquentes (revue de modèles)

| Erreur | Symptôme | Remède |
|---|---|---|
| Décomposition fonctionnelle des cas | 20 cas en cascade « saisir → vérifier → enregistrer » | Un cas = une intention d'acteur ; les étapes vont dans la description textuelle |
| Diagramme de classes = diagramme de base de données | Tout en associations navigables, aucun comportement | Modéliser les responsabilités, pas les tables (anti-pattern Anemic Model, cf. cours *design patterns* §8) |
| Multiplicités oubliées | Associations sans `1`, `0..*` | Une multiplicité manquante = un invariant métier non spécifié |
| Séquence « God diagram » | Un séquence qui couvre 5 cas | Un scénario par diagramme ; factoriser avec `ref` |
| Machine à états de processus | Un état par étape du workflow | États = statuts de l'entité ; processus = diagramme d'activités |
| Diagramme-musée | Modèles maintenus « pour la documentation » | Travel light : garder le modèle qui guide les décisions, archiver le reste |

# Exercices corrigés

## Exercice 1 — Débutant : lire un diagramme de classes

**Énoncé.** Soit le diagramme : `Adherent "1" -- "0..*" Emprunt -- "1" Livre`. Répondez : un adhérent peut-il avoir 0 emprunt ? Un livre peut-il apparaître dans 2 emprunts simultanés ? Quelle relation ajouterait-on si la bibliothèque devait enregistrer, pour chaque emprunt, le **bibliothécaire** qui l'a enregistré ?

**Compétences visées.** Lire les multiplicités et identifier la classe d'association (§3.2).

**Solution.** Oui (`0..*` autorise zéro). Pour le livre, le diagramme ne permet pas de conclure : le `1` côté Livre dit seulement que **chaque emprunt porte sur un seul livre**. Le nombre d'emprunts d'un même livre se lit à l'autre bout, côté Emprunt, et cette multiplicité n'est pas écrite. Pour interdire deux emprunts en cours du même livre, il faudrait écrire `0..1` côté Emprunt. Pour le bibliothécaire : association ternaire → on modélise `Emprunt` comme **classe d'association** (ou classe à part entière) portant l'association Adhérent–Livre **plus** l'association vers `Bibliothecaire`.

## Exercice 2 — Intermédiaire : séquence avec fragments

**Énoncé.** À partir de la description textuelle du cas « Effectuer un virement » (cours *analyse du besoin*), dessinez le diagramme de séquence **système** couvrant : le scénario nominal, l'alternative « code erroné (3 tentatives) » et l'exception « vérification du solde impossible ». Utilisez au moins les fragments `loop`, `break` et `alt`.

**Compétences visées.** Passer de la description textuelle au séquence système ; choisir les fragments combinatoires (§4.1).

**Solution (Mermaid).**

```mermaid
sequenceDiagram
  actor Client
  participant DAB as : DAB
  participant SB as : SystèmeBancaire
  Client->>DAB: insérerCarte()
  loop tant que le code est faux, 3 fois au plus
    DAB->>Client: demanderCode()
    Client->>DAB: saisirCode(code)
    DAB->>SB: verifierCode(code)
    SB-->>DAB: résultat
  end
  break code faux 3 fois
    DAB->>Client: message + retenirCarte()
  end
  Client->>DAB: demanderVirement(origine, dest, montant)
  DAB->>SB: verifierComptesEtSolde(origine, dest, montant)
  alt comptes et solde vérifiés
    SB-->>DAB: ok
    DAB->>SB: enregistrerVirement()
    SB-->>DAB: confirmé
    DAB->>Client: messageRéussite()
  else vérification impossible
    SB-->>DAB: erreur
    DAB->>Client: messageProblème()
  end
  DAB->>Client: restituerCarte()
```

**Points de contrôle** : la boucle s'arrête dès que le code est bon (sa garde le dit) ; le `break` (3 erreurs) est placé **après** la boucle : il retient la carte et **met fin à tout le scénario**. Placé dans la boucle, il n'aurait abandonné que la boucle, et le virement aurait continué avec une carte retenue ; l'exception « vérification impossible » est la seconde branche de l'`alt` (pas un `break`, car le scénario continue jusqu'à la restitution de carte) ; la restitution est **hors** de l'`alt` car elle est une postcondition garantie des deux chemins.

## Exercice 3 — Expert : machine à états d'un compte en découvert autorisé

**Énoncé.** Un compte bancaire a un découvert autorisé de 500 €. Un débit est refusé s'il conduit le solde sous −500 €. Un compte en découvert depuis plus de 90 jours d'affilée est clôturé d'office. Modélisez la machine à états complète (états, gardes, actions internes, état composé si pertinent), puis indiquez le pattern de code correspondant et la stratégie de test.

**Compétences visées.** Modéliser un cycle de vie riche (§5) ; dériver tests et code du modèle (§9.4, cours *design patterns* §6.8).

**Solution.**

**États** : `Crediteur` (solde ≥ 0), `Decouvert` (−500 < solde < 0, avec compteur de durée), `Cloture` (final). **Transitions** :
- `Crediteur --debit [solde - m >= 0]--> Crediteur` (auto-transition : l'état ne change pas, le solde oui)
- `Crediteur --debit [solde - m < 0 && solde - m >= -500]--> Decouvert` (`entry / démarrerChrono90j`)
- `Decouvert --debit [solde - m >= -500]--> Decouvert` ; `Decouvert --credit [solde >= 0]--> Crediteur` (`exit / arrêterChrono`)
- `Decouvert --[90 jours en découvert]--> Cloture` (transition automatique par événement temporel)
- Tout débit `[solde - m < -500]` : **transition absente** → refus (postcondition : état inchangé, message).

**Pattern de code** : **State** (une classe par état, transitions explicites) — ou **machine à états déclarative** (`transitions` table-driven) si les gardes sont nombreuses. La durée du découvert se modélise par une action `entry` qui démarre un chrono (événement `timeout(90j)`).

**Tests dérivés** : couverture de transitions (une passe par transition), couverture de gardes (débit à −499,99 acceptable, à −500,01 refusé), test du timeout (avancer l'horloge de 91 jours → clôture), et test de la **non-transition** (débit interdit : état inchangé — souvent oublié).

## Exercice 4 — Expert : d'un brief métier au jeu complet de diagrammes

**Énoncé.** Brief : *« Une plateforme de tickets support : le client ouvre un ticket ; un agent le traite par priorité ; le client peut le rouvrir sous 7 jours après clôture ; les agents voient la file par équipe ; un ticket critiques déclenche une notification au manager. Le système doit rester réactif avec 10 000 tickets ouverts. »* Produisez : 1) le diagramme de cas d'utilisation (avec include/extend), 2) le diagramme de classes domaine, 3) la machine à états du ticket, 4) un séquence système pour « Rouvrir un ticket », 5) les exigences non fonctionnelles tracées.

**Compétences visées.** Démarche complète de Roques (§1.2, §8) ; cohérence entre diagrammes statiques et dynamiques ; tracé des NFR (§9).

**Solution (corrigé type).**

1) **Cas d'utilisation** — acteurs : Client, Agent, Manager (secondaire), Système de notification (secondaire). Cas : `Ouvrir un ticket` (Client), `Traiter un ticket` (Agent, include `Consulter la file`), `Clôturer un ticket` (Agent), `Rouvrir un ticket` (Client, extend de `Clôturer`… non : extend pointe **vers** le cas de base — ici `Rouvrir` est un cas autonome qui étend le cycle de vie, à représenter comme cas séparé avec contrainte temporelle en garde), `Notifier le manager` (système, extend de `Ouvrir` avec garde `[priorité = critique]`), `Consulter la file par équipe` (Agent).

2) **Classes domaine** — `Ticket` (agrégat racine : priorité, statut, délais), `Client`, `Agent` (héritant de `Utilisateur`), `Equipe` (agrégation d'agents), `Message` (composition Ticket ◆— Messages), association classe `Affectation` entre `Ticket` et `Agent` (rôle, date). Multiplicités : `Client 1 -- 0..* Ticket`, `Equipe 1 -- 1..* Agent`.

3) **Machine à états du ticket** — `Ouvert --affecter--> EnCours --résoudre--> Resolu --validerClient--> Cloturé --rouvrir [< 7 jours]--> EnCours` ; `Resolu --rouvrir [< 7 jours]--> EnCours` ; après 7 jours, transition absente → impossibilité (avec action `entry / archiver` sur `Cloturé`). Garde `[priorité = critique]` sur `entry / notifierManager` de `Ouvert`.

4) **Séquence « Rouvrir »** — Client → Système : `rouvrir(ticketId)` ; Système : `opt [now - dateCloture < 7j]` → changer état, `ref` vers le séquence « Traiter » ; branche `else` → message « délai dépassé ». Point de contrôle : la **garde du `opt` duplique la [garde] de la machine à états** — c'est volontaire et doit rester cohérent (un seul référentiel de règle en pratique : la règle de gestion RG-xx).

5) **NFR tracées** — réactivité : p95 < 500 ms sur consultation de file à 10 000 tickets ouverts (index, pagination obligatoire — traceable vers le diagramme de classes via l'association `Equipe--Tickets` paginée) ; notification critique : délai < 5 s (trace vers l'extend du cas d'utilisation) ; traçabilité : chaque transition d'état journalisée.

> **Critère de réussite expert** : chaque exigence du brief apparaît dans **au moins un diagramme**, chaque garde de la machine à états est réutilisée dans le séquence correspondant, et les multiplicités du domaine justifient les règles d'unicité. La cohérence **entre** diagrammes est le vrai produit de la modélisation.

# Antisèche

| Notation | Signification |
|---|---|
| Bonhomme | Acteur (rôle externe) |
| Ellipse | Cas d'utilisation (nom à l'infinitif) |
| `«include»` (vers l'inclus) | Toujours exécuté par le cas de base |
| `«extend»` (vers la base) | Comportement conditionnel/optionnel |
| Rectangle 3 compartiments | Classe (- privé, + public, # protégé) |
| Losange **noir** | Composition (cycle de vie lié) |
| Losange **blanc** | Agrégation (référence partagée) |
| Triangle **blanc** | Héritage / généralisation |
| Flèche pointillée | Dépendance / réalisation |
| `1`, `0..1`, `0..*`, `1..*` | Multiplicités |
| Flèche pleine (séquence) | Message synchrone / asynchrone |
| Flèche pointillée (séquence) | Réponse |
| `alt` `opt` `loop` `par` `break` `ref` | Fragments combinatoires |
| Point noir / point cerclé | État initial / final |
| Coins arrondis | État (machine) ou action (activités) |
| Losange + [gardes] | Décision (activités) |
| Barre épaisse | Fork/Join (parallélisme) |
| Cercle / demi-cercle | Interface fournie / requise (composants) |
| Cube (3D) | Nœud de déploiement |

# Ressources

## Livres de référence

- **Pascal Roques** — *UML 2 par la pratique : études de cas et exercices corrigés*, Eyrolles, 6e édition (2021) — l'ouvrage qui structure ce cours
- **Martin Fowler** — *UML Distilled*, Addison-Wesley (3e éd.) — l'essentiel d'UML en 200 pages, la sélection des diagrammes vraiment utiles
- **Scott Ambler** — *Agile Modeling* (2002) et <https://agilemodeling.com/> — modéliser juste assez, dans l'agile
- **Grady Booch, James Rumbaugh, Ivar Jacobson** — *The Unified Modeling Language User Guide* (2e éd.) — la référence des « trois amis »
- **Simon Brown** — *Software Architecture for Developers* et <https://c4model.com/> — le modèle C4

## Spécifications et outils

- [Spécification officielle UML 2.5.1 — OMG](https://www.omg.org/spec/UML/2.5.1) — la norme complète
- [PlantUML](https://plantuml.com/fr/) — diagrammes as code
- [Mermaid](https://mermaid.js.org/) — diagrammes dans le Markdown (GitHub/GitLab natif, utilisé dans ce cours)
- [StarUML](https://staruml.io/) — outil de modélisation UML 2.5
- [draw.io / diagrams.net](https://www.drawio.com/) — schémas libres

## Cours liés (même dossier de cours)

- *Description textuelle d'un scénario (cas d'utilisation)* — la description textuelle qui accompagne chaque cas (section 2)
- *La Programmation Orientée Objet en Python* — les concepts objets derrière le diagramme de classes
- *Les Design Patterns* — les patterns State, Observer, Strategy traduisent les diagrammes d'états et d'interactions en code (§9.4)
