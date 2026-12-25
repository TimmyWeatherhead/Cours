---
id: Timmy-INF-CLO-AHEX-001
titre: "L'architecture hexagonale : ports et adaptateurs"
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, ddd, architecture-hexagonale, ports-et-adaptateurs, depot, inversion-des-dependances]
metiers: [Automatisme, Développement avec l'IA]
ordre: 4
resume: Une lampe se branche sur n'importe quelle prise de la maison ; elle ignore d'où vient le courant. Un bon logiciel est construit pareil. Ce cours apprend à placer les règles du métier au centre, à les entourer de prises, puis à changer de base de données ou d'écran sans toucher au cœur du programme.
---

> **Fil rouge Conception logicielle** · **Vient de** : [entités, objets-valeurs et agrégats](entites-objets-valeurs-agregats.md), [les tests d'abord](tests-d-abord.md) · **Sert à** : [bases relationnelles et langage de requêtes](../bases-de-donnees/bases-relationnelles-sql.md), [patrons de conception](../design-patterns/design-patterns.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 3 « Adapter des applications sur un ensemble de supports (embarqué, web, mobile, IoT…) » ; apprentissage critique « AC31.01 : Choisir et implémenter les architectures adaptées » ; ressource R5.Real.08 « Qualité de développement » ; référentiel du métier : Alistair Cockburn, *Hexagonal Architecture* (2005)

**À la fin de ce cours, vous saurez :**

- ranger une classe dans la bonne couche, et contrôler le sens des dépendances (exercices 1 et 2) ;
- reconnaître et nommer un port (exercice 3) ;
- compter ce que les ports font gagner (exercice 4) ;
- rendre l'horloge remplaçable, et vérifier un adaptateur par un contrat (exercices 5 et 6) ;
- assembler une application complète et prouver que sa règle est toujours vraie (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : un métier collé à la base et à l'écran

La petite et moyenne entreprise (PME) d'usinage a maintenant un domaine solide. Le bon de travail `WorkOrder` refuse une intervention qui dépasse son budget, et les tests du [cours précédent](tests-d-abord.md) le prouvent sans base de données.

Il reste à livrer l'application : une page web pour les techniciens, une base SQL (Structured Query Language, langage de requêtes) pour garder les bons de travail. Le danger est connu. Si la classe `WorkOrder` écrit elle-même ses requêtes SQL, la règle des 480 min ne se teste plus sans base.

Pire, changer de base ou ajouter une application mobile oblige alors à modifier le cœur du métier. Le code qui vaut le plus cher, celui qui porte les règles de l'atelier, devient le plus fragile.

L'**architecture hexagonale** répond à ce problème. Alistair Cockburn l'a publiée en 2005 sous le nom de **ports et adaptateurs** (*ports and adapters*). Son idée : le domaine ne dépend de rien, et la technique dépend du domaine.

::: facile
Le cœur : les règles de l'atelier.
Autour : l'écran, la base de données.
On change le tour, le cœur reste.
:::

## Le domaine au centre, les techniques autour

On range le code en trois **couches**. Une couche est un ensemble de modules qui ont la même raison de changer.

- **Domaine.** Les objets du métier et leurs règles : `Duration`, `WorkOrder`, l'invariant du budget, l'événement `WorkOrderClosed`. Il change quand l'atelier change ses règles.
- **Application.** Les **cas d'utilisation** : enregistrer une intervention, clore un bon. Chacun charge un agrégat (ici le bon de travail et ses interventions), lui demande d'agir, puis l'enregistre.
- **Infrastructure.** Tout ce qui touche le monde extérieur : la base SQL, l'interface web, l'horloge, l'envoi de courriels. Elle change quand la technique change.

Le dessin en hexagone n'a rien de géométrique. Les six côtés laissent la place de dessiner plusieurs entrées et sorties, sans faire croire à un « haut » et à un « bas ». Seuls comptent l'intérieur et l'extérieur.

![Un hexagone : au centre le domaine, autour l'application, et sur les côtés les adaptateurs ; à gauche la page web et les tests appellent, à droite les dépôts sont appelés](img/ahx-hexagone.svg)

**Sur le schéma.**

- **Au centre.** Le domaine : les règles, sans aucune technique.
- **À gauche.** Ceux qui appellent l'application : la page web, les tests.
- **À droite.** Ceux que l'application appelle, à travers un port.
- **Interprétation.** Pour changer un élément du bord, on débranche une fiche et on en branche une autre.

::: facile
**Domaine** : les règles du jeu.
**Application** : le déroulement de la partie.
**Infrastructure** : le plateau et les pions.
:::

## Port et adaptateur : la prise et la fiche

Un **port** est une interface que le domaine ou l'application déclare, avec ses propres mots. `WorkOrderRepository` en est un : « donne-moi le bon `WO-2026-014` », « garde ce bon ». Le port ne dit pas comment.

Un **adaptateur** est une classe de l'infrastructure qui réalise un port avec une technique précise. `InMemoryWorkOrderRepository` garde les bons dans un dictionnaire ; un adaptateur SQL les garde dans des tables.

On distingue deux sortes d'adaptateurs, selon le sens de l'appel.

- **Adaptateur primaire (ou pilote).** Il appelle l'application : la route web, la ligne de commande, les tests. Il traduit une requête extérieure en appel d'un cas d'utilisation.
- **Adaptateur secondaire (ou piloté).** L'application l'appelle à travers un port : le dépôt SQL, le dépôt en mémoire, l'envoi de courriels.

```mermaid
flowchart TB
    W["Interface web<br/>adaptateur primaire"] --> S["RecordIntervention<br/>service d'application"]
    T["Tests<br/>adaptateur primaire"] --> S
    S --> D["WorkOrder et Duration<br/>domaine"]
    S --> P["WorkOrderRepository<br/>port"]
    M["Dépôt en mémoire<br/>adaptateur secondaire"] -.->|réalise| P
    Q["Dépôt SQL<br/>adaptateur secondaire"] -.->|réalise| P
```

**Sur le schéma.**

- **Adaptateurs primaires.** La page web et les tests appellent le même service d'application : leurs flèches pleines vont vers lui.
- **Service d'application.** `RecordIntervention` utilise le domaine et le port `WorkOrderRepository`.
- **Adaptateurs secondaires.** Les dépôts en mémoire et SQL réalisent le port : leurs flèches en pointillés pointent vers lui.
- **Interprétation.** Toutes les flèches vont de l'extérieur vers l'intérieur : aucune ne part du domaine ni du port, donc le centre ne connaît aucun adaptateur.

::: facile
Le **port** est la prise.
L'**adaptateur** est la fiche.
Même prise, plusieurs fiches possibles.
:::

## Approfondissement : oignon et architecture propre

Deux variantes reprennent la même règle. L'**architecture en oignon** de Jeffrey Palermo (2008) dessine des cercles concentriques, avec le domaine au centre. L'**architecture propre** (*Clean Architecture*) de Robert C. Martin (2012) ajoute un cercle des cas d'utilisation entre le domaine et les adaptateurs.

Les trois partagent la **règle de dépendance** : une dépendance de code pointe toujours vers le centre. Les noms des cercles changent d'un auteur à l'autre, pas la direction des flèches.

> **À retenir** : le centre déclare ce dont il a besoin, le bord le fournit. Les dépendances vont toujours vers le centre.

::: facile
3 dessins, 1 seule idée.
Les flèches vont vers le centre.
:::

# Les règles et les outils

## Règle 1 : diriger les dépendances vers le centre

On dit qu'un module **dépend** d'un autre quand il l'importe. La règle est stricte : le domaine n'importe que le domaine ; l'application importe l'application et le domaine ; l'infrastructure peut importer les trois couches.

Numérotons les couches de l'intérieur vers l'extérieur : domaine $r = 0$, application $r = 1$, infrastructure $r = 2$. Une dépendance d'un module source de rang $r_s$ vers un module cible de rang $r_c$ est permise si et seulement si $r_c \leq r_s$. La cible est alors dans la même couche, ou plus près du centre.

![Trois couches et leurs rangs : les flèches vertes vont vers le centre ou restent dans la couche ; la flèche rouge du domaine vers l'infrastructure est barrée](img/ahx-couches.svg)

**Sur le schéma.**

- **Flèches vertes.** De 2 vers 1, de 1 vers 0 : le rang baisse.
- **Flèche rouge.** De 0 vers 2 : le domaine connaîtrait la technique.
- **Interprétation.** On contrôle la règle en comparant deux nombres : un programme peut le faire (exercice 2).

::: demonstration Aucune boucle entre les couches

**Données.** Chaque module a un rang. Toute dépendance d'une source vers une cible vérifie $r_c \leq r_s$. Une **boucle** est une suite de dépendances qui revient au module de départ.

**On cherche.** Une preuve que tous les modules d'une boucle sont dans la même couche.

**Raisonnement.** Démonstration directe : on suit les rangs le long de la boucle.

:::: calcul Rangs le long d'une boucle
- [3] Notons $r_0, r_1, \dots, r_k$ les rangs rencontrés. La boucle revient au départ, donc $r_k = r_0$.
- [4] Chaque pas respecte la règle : le rang ne monte jamais.

  $$r_0 \geq r_1 \geq \dots \geq r_k$$

- [4] Pour un module quelconque de rang $r_i$, on a donc $r_0 \geq r_i \geq r_k = r_0$.
- [1] Le rang $r_i$ est pris entre deux nombres égaux :

  $$r_i = r_0$$

::::

**Conclusion.** Une boucle ne peut pas traverser deux couches : on peut tester et livrer le centre sans le bord (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 425](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : définition d'une boucle, « cycle ». La preuve est appliquée ici aux couches.

:::

Le projet de la GMAO (gestion de maintenance assistée par ordinateur) range ses modules dans un dossier par couche :

```text
maintenance/
    domain/          duration.py, work_order.py, repository.py
    application/     record_intervention.py
    infrastructure/  memory_repository.py, sql_repository.py,
                     web.py, bootstrap.py
```

Le domaine, écrit au [cours sur les agrégats](entites-objets-valeurs-agregats.md), respecte la règle : `work_order.py` n'importe que la bibliothèque standard et son propre dossier.

```python
from dataclasses import dataclass, field

from maintenance.domain.duration import Duration


class DomainError(Exception):
    """A business rule of the workshop refuses the request."""


@dataclass
class WorkOrder:
    order_id: str
    machine: str
    budget: Duration
    interventions: list = field(default_factory=list)
    closed: bool = False
    events: list = field(default_factory=list)
    # total(), remaining(), add_intervention(), close(): see exercise 7
```

Aucun `import sqlite3`, aucun `import flask` : ce code se teste en une fraction de seconde et ne changera pas si l'atelier change de base de données.

::: facile
0 au centre, 1 autour, 2 au bord.
Une flèche va vers un nombre plus petit, ou égal.
:::

## Règle 2 : déclarer les ports avec les mots du domaine

Le domaine doit retrouver un bon de travail sans savoir où il est rangé. Il déclare donc un **port** : une interface qui décrit le service attendu.

En Python, on écrit un port avec `typing.Protocol`. Un protocole décrit des méthodes ; toute classe qui les possède le réalise, sans hériter de lui. C'est le **sous-typage structurel** de la [documentation de `typing`](https://docs.python.org/fr/3/library/typing.html).

```python
from typing import Protocol


class WorkOrderRepository(Protocol):
    """Port of the Maintenance context: where work orders are kept."""

    def get(self, order_id: str) -> WorkOrder: ...

    def save(self, order: WorkOrder) -> None: ...
```

Ce port est un **dépôt** (*Repository*) au sens d'Evans : il donne l'illusion d'une collection d'agrégats en mémoire. Il manipule des agrégats entiers, jamais des lignes de table. Le motif est présenté dans le cours de [design patterns](../design-patterns/design-patterns.md).

C'est l'**inversion des dépendances**, le « D » de SOLID (cinq principes de la conception orientée objet). Sans port, le service dépendrait du code SQL. Avec le port, le service et l'adaptateur SQL dépendent tous deux d'une abstraction qui appartient au domaine. La flèche de dépendance de l'adaptateur s'est retournée vers le centre.

**Ce que l'on gagne.** Avec $n$ entrées (web, mobile, tests) et $m$ rangements (mémoire, SQL), toutes les combinaisons sont possibles. Faut-il écrire chacune ? Non : une pièce par entrée et une par rangement suffisent.

::: demonstration Des pièces qui s'additionnent, des combinaisons qui se multiplient

**Données.** $n$ adaptateurs primaires et $m$ adaptateurs secondaires, tous branchés sur le même port.

**On cherche.** Le nombre $C$ d'applications que l'on peut assembler, et le nombre $P$ de pièces à écrire.

**Raisonnement.** Démonstration directe : on compte les choix, puis les pièces.

:::: calcul Choix et pièces
- [3] Assembler une application, c'est choisir une entrée, puis un rangement.
- [4] Pour chacune des $n$ entrées, il y a $m$ rangements possibles : on ajoute $n$ fois le nombre $m$.

  $$C = n\,m$$

- [4] Chaque adaptateur s'écrit une seule fois. Les deux listes n'ont aucune pièce commune.
- [1] Le nombre de pièces est donc une somme :

  $$P = n + m$$

::::

**Conclusion.** Grâce au port, $n + m$ pièces donnent $n\,m$ applications (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 657](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : « Product Rule ».

:::

::: facile
Le centre dit : « j'ai besoin de ranger un bon ».
Il laisse le choix du placard.
:::

## Règle 3 : réaliser le port par un adaptateur

Un adaptateur secondaire réalise le port avec une technique. Le plus simple garde les bons dans un dictionnaire ; il sert aux tests et aux démonstrations.

```python
class InMemoryWorkOrderRepository:
    """Secondary adapter: work orders kept in a dict."""

    def __init__(self) -> None:
        self._orders: dict[str, WorkOrder] = {}

    def get(self, order_id: str) -> WorkOrder:
        if order_id not in self._orders:
            raise KeyError(order_id)
        return self._orders[order_id]

    def save(self, order: WorkOrder) -> None:
        self._orders[order.order_id] = order
```

L'adaptateur SQL fait le même travail avec deux tables, reliées par une clé étrangère comme au cours [Bases relationnelles et SQL](../bases-de-donnees/bases-relationnelles-sql.md). Il traduit un agrégat en lignes, et des lignes en agrégat : c'est sa seule responsabilité.

```sql
CREATE TABLE work_order (
    id         TEXT PRIMARY KEY,
    machine    TEXT NOT NULL,
    budget_min INTEGER NOT NULL,
    closed     BOOLEAN NOT NULL
);
CREATE TABLE intervention (
    order_id TEXT REFERENCES work_order (id),
    rank     INTEGER,
    minutes  INTEGER NOT NULL,
    PRIMARY KEY (order_id, rank)
);
```

Le schéma SQL vit dans l'infrastructure. La règle des 480 min, elle, reste dans `WorkOrder` : la base garde les données et le domaine garde les règles.

::: facile
Un premier placard : un simple dictionnaire.
Un autre placard : une vraie base de données.
Les 2 ont la même porte.
:::

## Règle 4 : orchestrer dans le service, décider dans le domaine

Un **service d'application** réalise un cas d'utilisation, au sens du [diagramme de cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md). Il suit toujours la même recette, en trois temps.

1. **Charger** l'agrégat par le port.
2. **Demander** à l'agrégat d'agir : c'est lui qui applique l'invariant.
3. **Enregistrer** l'agrégat par le port, puis rendre le résultat.

```python
class RecordIntervention:
    """Use case: a technician records an intervention on a work order."""

    def __init__(self, repository: WorkOrderRepository) -> None:
        self._repository = repository

    def __call__(self, order_id: str, minutes: int) -> Duration:
        order = self._repository.get(order_id)
        order.add_intervention(Duration(minutes))
        self._repository.save(order)
        return order.remaining()
```

Le service reçoit son dépôt par son constructeur : c'est l'**injection de dépendance**, vue au cours sur l'[héritage et le polymorphisme](../python/poo-heritage-polymorphisme.md). Il ne contient aucun `if` sur le budget : s'il en contenait un, la règle existerait à deux endroits.

::: facile
Le service est un chef d'orchestre.
Il dit qui joue, et quand.
Le musicien, c'est le bon de travail.
:::

## Règle 5 : traduire à l'entrée, brancher à l'assemblage

L'interface web est un adaptateur primaire. Elle lit la requête HTTP (protocole de transfert hypertexte), appelle le cas d'utilisation, puis traduit le résultat ou le refus en **code de statut HTTP**. On en emploie trois : 201 pour « créé », 404 pour « introuvable », 422 pour « requête comprise mais refusée ».

```python
HTTP_CREATED = 201
HTTP_NOT_FOUND = 404
HTTP_UNPROCESSABLE = 422


def post_intervention(service: RecordIntervention,
                      order_id: str, form: dict) -> tuple:
    """Primary adapter: POST /work-orders/<id>/interventions."""
    minutes = int(form["minutes"])  # read outside the try below
    try:
        remaining = service(order_id, minutes)
    except KeyError:
        return HTTP_NOT_FOUND, f"bon {order_id} inconnu"
    except DomainError as refusal:
        return HTTP_UNPROCESSABLE, f"refusé : {refusal}"
    return HTTP_CREATED, f"reste {remaining.minutes} min"
```

Le champ `minutes` est lu avant le `try`. Sinon, un formulaire sans ce champ lèverait aussi `KeyError`, et la route répondrait à tort que le bon est inconnu.

Reste à brancher les fiches dans les prises. Un seul endroit, le **point d'assemblage** (*composition root*), choisit les adaptateurs et les injecte. C'est la seule fonction qui connaît toutes les couches.

```python
def build_application() -> RecordIntervention:
    repository = InMemoryWorkOrderRepository()  # tomorrow: SQL
    return RecordIntervention(repository)
```

Pour passer en production, on change une ligne de `build_application`. Le domaine, le service et la route web ne bougent pas.

::: facile
La page web traduit la demande.
1 seul endroit choisit les pièces et les branche.
:::

## Tableau des termes

| Terme | Définition | Exemple (GMAO de l'atelier) |
|---|---|---|
| Couche | ensemble de modules qui ont la même raison de changer | domaine, application, infrastructure |
| Règle de dépendance | une dépendance pointe vers le centre : $r_c \leq r_s$ | l'adaptateur SQL importe `WorkOrder` |
| Port | interface déclarée par l'intérieur, avec ses mots | `WorkOrderRepository` |
| Adaptateur primaire | appelle l'application depuis l'extérieur | route web, tests |
| Adaptateur secondaire | réalise un port avec une technique | `InMemoryWorkOrderRepository`, dépôt SQL |
| Dépôt (*Repository*) | port qui donne accès aux agrégats comme à une collection | `get(order_id)`, `save(order)` |
| Service d'application | réalise un cas d'utilisation : charger, agir, enregistrer | `RecordIntervention` |
| Point d'assemblage | seul endroit qui choisit et injecte les adaptateurs | `build_application()` |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Langage et contextes<br/>contexte Maintenance"] --> B["Agrégat WorkOrder<br/>invariant 480 min"]
    B --> C["Tests d'abord<br/>faux dépôt"]
    C --> D["Architecture hexagonale<br/>ports et adaptateurs"]
    D --> E["Adaptateur SQL<br/>tables et clés"]
    D --> F["Adaptateur web<br/>codes HTTP"]
```

Le [premier cours](ddd-langage-et-contextes.md) a délimité le contexte Maintenance et fixé ses mots. Le [deuxième](entites-objets-valeurs-agregats.md) a écrit l'agrégat `WorkOrder` et son invariant. Le [troisième](tests-d-abord.md) a testé cet invariant avec un faux dépôt en mémoire.

Ce faux dépôt était déjà un adaptateur, sans en porter le nom. L'architecture hexagonale donne un nom et une place à chaque pièce. Elle prépare aussi la suite : un adaptateur SQL fondé sur le cours [Bases relationnelles et SQL](../bases-de-donnees/bases-relationnelles-sql.md), et une interface web branchée sur le même service.

# Exemple travaillé

Le technicien de maintenance travaille sur le bon `WO-2026-014`, ouvert pour la machine `PRESSE-03` avec un budget de 480 min, soit une journée de 8 h. On suit chaque appel à travers les couches.

**Étape 1, assembler.** Le point d'assemblage crée le dépôt en mémoire et l'injecte dans `RecordIntervention`. On enregistre le bon vide par `save`.

**Étape 2, enregistrer trois interventions.** La route web reçoit 90, 150 puis 120 min. À chaque appel, le service charge le bon, le domaine vérifie le budget, le service enregistre :

$$90 + 150 + 120 = 360\ \text{min}$$

**Étape 3, tenter 180 min de plus.** Le domaine calcule le nouveau total, $360 + 180 = 540$ min, et le compare au budget. Or $540 > 480$ : il lève `DomainError`. La route web répond 422, et le bon garde 360 min.

**Étape 4, clore le bon.** `close()` passe le bon à l'état clos et ajoute l'événement `WorkOrderClosed`, qui porte le total de 360 min. Une intervention de 30 min, ajoutée après coup, est refusée.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; interventions de 90, 150 et 120 min ; tentative de 180 min.
- **Méthode.** Total puis reste : $T = 90 + 150 + 120 = 360$ min et $B - T = 480 - 360 = 120$ min.
- **Résultat.** La tentative donne $T + 180 = 540 > 480$ min : elle est refusée et $T = 360$ min.
- **Interprétation.** Trois couches ont travaillé, et seul le domaine a décidé. La route web a traduit, rien de plus.

Quelques lignes de Python refont les calculs de minutes du domaine ; la chaîne complète, avec ses couches, est rejouée à l'exercice 7 :

```python run
from dataclasses import dataclass

BUDGET_MIN = 480
REQUESTS_MIN = (90, 150, 120, 180)


@dataclass(frozen=True, order=True)
class Duration:
    minutes: int

    def __post_init__(self) -> None:
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")

    def __add__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes + other.minutes)

    def __sub__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes - other.minutes)


budget = Duration(BUDGET_MIN)
total = Duration(0)
for requested in map(Duration, REQUESTS_MIN):
    new_total = total + requested
    if new_total > budget:
        print(f"{requested.minutes} min refusée : "
              f"{new_total.minutes} min > {budget.minutes} min")
        continue
    total = new_total
    print(f"{requested.minutes} min acceptée : total {total.minutes} min")
remaining = budget - total
print(f"Total gardé : {total.minutes} min ; reste : {remaining.minutes} min")
```

# Pièges classiques

> **Piège classique** : écrire la règle du métier dans le service. **Copie fautive :** « `if total > 480` dans `RecordIntervention`. » **Diagnostic :** un second cas d'utilisation oubliera ce test, et un bon dépassera son budget. **Correction :** le service charge, demande, enregistre. Toute condition sur des minutes appartient à `WorkOrder`.

> **Piège n°2** : faire importer la technique par le domaine. **Copie fautive :** « une méthode `WorkOrder.save_to_sql()`. » **Diagnostic :** chaque test du domaine doit ouvrir une base. **Correction :** l'adaptateur SQL lit le bon et écrit les lignes ; le bon ignore son existence.

> **Piège n°3** : nommer un port avec les mots de la technique. **Copie fautive :** « un port `execute_query(sql)`. » **Diagnostic :** un dépôt en mémoire ne pourrait pas le réaliser. **Correction :** `get(order_id)` et `save(order)`, des mots du [langage de l'atelier](ddd-langage-et-contextes.md).

> **Piège n°4** : lire l'heure dans le domaine. **Copie fautive :** « `if date.today() > self.deadline`. » **Diagnostic :** le test est vert aujourd'hui et rouge dans un mois. **Correction :** la date arrive en paramètre, ou par un port `Clock` (exercice 5).

> **Piège n°5** : croire qu'un adaptateur est bon parce qu'il a les bonnes méthodes. **Copie fautive :** « il a `get` et `save`, donc il réalise le port. » **Diagnostic :** il peut oublier un champ en route. **Correction :** on lance les mêmes tests de contrat sur tous les adaptateurs (exercice 6).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — À chacun sa couche

**Difficulté : 1/5**

**Énoncé.** Une bibliothèque écrit son logiciel de prêt. Rangez chaque élément : domaine, application ou infrastructure.

1. La règle « un lecteur emprunte cinq livres au plus ».
2. La page web de réservation.
3. Le cas d'utilisation « emprunter un livre » : charger, demander, enregistrer.
4. L'envoi d'un courriel de rappel.
5. L'interface `LoanRepository`, avec `get` et `save`.
6. La table `loan` de la base de données.

**Solution**

| Élément | Couche | Question qui aide |
|---|---|---|
| 1 | domaine | la règle existait-elle avant le logiciel ? oui |
| 2 | infrastructure | est-ce une technique d'affichage ? oui |
| 3 | application | est-ce un déroulement, sans règle ? oui |
| 4 | infrastructure | est-ce une technique d'envoi ? oui |
| 5 | domaine | est-ce un besoin, dit avec les mots du métier ? oui |
| 6 | infrastructure | est-ce une technique de rangement ? oui |

Le port `LoanRepository` est au centre, et sa réalisation au bord. C'est ce qui surprend le plus au début.

## Exercice 2 — Contrôler le sens des dépendances

**Difficulté : 2/5**

**Énoncé.** Un stagiaire a écrit la GMAO en sept modules :

| Module | Couche | Rang |
|---|---|---|
| `duration`, `work_order`, `repository` | domaine | 0 |
| `record_intervention` | application | 1 |
| `memory_repository`, `sql_repository`, `web` | infrastructure | 2 |

Voici ses neuf dépendances, numérotées :

| N° | Source | Cible |
|---|---|---|
| 1 | `work_order` | `duration` |
| 2 | `repository` | `work_order` |
| 3 | `record_intervention` | `repository` |
| 4 | `record_intervention` | `work_order` |
| 5 | `memory_repository` | `repository` |
| 6 | `sql_repository` | `work_order` |
| 7 | `web` | `record_intervention` |
| 8 | `work_order` | `sql_repository` |
| 9 | `record_intervention` | `memory_repository` |

1. Quelles dépendances sont interdites ?
2. Proposez une correction pour chacune.

**Solution**

:::: calcul Dépendances permises et interdites
- [3] Une dépendance est permise si $r_c \leq r_s$. On compare les deux rangs de chaque ligne.
- [4] Même couche : les lignes 1 et 2, de 0 vers 0. Vers le centre : les lignes 3 et 4, de 1 vers 0 ; les lignes 5 et 6, de 2 vers 0 ; la ligne 7, de 2 vers 1.
- [4] Vers l'extérieur : la ligne 8, de 0 vers 2, et la ligne 9, de 1 vers 2.
- [2] Permises : $2 + 2 + 2 + 1 = 7$.
- [1] Interdites :

  $$9 - 7 = 2$$

::::

**La ligne 8.** On retire l'import : c'est l'adaptateur SQL qui traduit le bon en lignes.

**La ligne 9.** Le service reçoit le port par son constructeur. Le point d'assemblage choisit l'adaptateur.

```python run
RANK = {"duration": 0, "work_order": 0, "repository": 0,
        "record_intervention": 1, "memory_repository": 2,
        "sql_repository": 2, "web": 2}
DEPENDENCIES = (
    ("work_order", "duration"), ("repository", "work_order"),
    ("record_intervention", "repository"),
    ("record_intervention", "work_order"),
    ("memory_repository", "repository"),
    ("sql_repository", "work_order"), ("web", "record_intervention"),
    ("work_order", "sql_repository"),
    ("record_intervention", "memory_repository"),
)

forbidden = [(source, target) for source, target in DEPENDENCIES
             if RANK[target] > RANK[source]]
print(f"Permises : {len(DEPENDENCIES) - len(forbidden)}")
print(f"Interdites : {len(forbidden)}")
for source, target in forbidden:
    print(f"  {source} vers {target}")
```

## Exercice 3 — Vrai port ou faux port ?

**Difficulté : 2/5**

**Énoncé.** Voici quatre méthodes de ports proposées par une équipe :

- **Méthode A.** `execute_query(sql)`
- **Méthode B.** `get(order_id)`
- **Méthode C.** `post_json(url, body)`, pour prévenir le magasin
- **Méthode D.** `read_csv_line(number)`, pour lire la liste des machines

1. Lesquelles parlent la langue de l'atelier ?
2. Renommez les autres. Le test : « un dépôt en mémoire peut-il le faire ? »

**Solution**

1. **Une seule : `get(order_id)`.** Elle dit « donne-moi ce bon », sans dire où il est.
2. **Les trois autres.**

| Méthode | Mot de la technique | Nouveau nom |
|---|---|---|
| A | requête SQL | `closed_orders(month)`, ou une autre question précise du métier |
| C | adresse web, format JSON (JavaScript Object Notation, un format de texte pour échanger des données) | `notify_closing(order_id)` |
| D | ligne d'un fichier | `find_machine(machine_id)` |

Les nouveaux noms disent **quoi**, jamais **comment**. Chacun se réalise en mémoire en quelques lignes, donc se teste facilement.

## Exercice 4 — Combien de pièces écrire ?

**Difficulté : 3/5**

**Énoncé.** L'atelier veut trois entrées, une page web, une application mobile et les tests, et quatre rangements, en mémoire, en fichier, SQL et chez un hébergeur. Écrire une pièce prend 2 jours.

1. Combien d'applications différentes peut-on assembler ?
2. Sans port, chaque combinaison est écrite à part. Combien de jours faut-il ? Et avec un port ?
3. On ajoute une quatrième entrée. Combien de jours de plus, dans chaque cas ?
4. Avec une entrée et un seul rangement, le port est-il rentable en nombre de pièces ?

**Solution**

:::: calcul Pièces et jours
- [3] Avec $n$ entrées, $m$ rangements et $j$ jours par pièce :

  $$D_1 = n\,m\,j \qquad D_2 = (n + m)\,j$$

- [2] Il y a $3 \times 4 = 12$ applications possibles.
- [2] Sans port : $D_1 = 12 \times 2 = 24$ jours. Avec port : $D_2 = 7 \times 2 = 14$ jours.
- [4] Une entrée de plus ajoute $m$ combinaisons sans port, soit $4 \times 2 = 8$ jours. Avec port, elle ajoute une seule pièce, soit 2 jours.
- [1] L'écart de départ vaut :

  $$D_1 - D_2 = 24 - 14 = 10 \text{ jours}$$

::::

![À gauche, trois entrées et quatre rangements reliés par douze traits ; à droite, les mêmes reliés à un port par sept traits](img/ahx-combinaisons.svg)

**Sur le schéma.**

- **À gauche.** Douze traits rouges, douze morceaux de code.
- **À droite.** Sept traits verts, qui se rejoignent au port.
- **Interprétation.** Le port transforme une multiplication en addition.

**Une entrée, un rangement.** Sans port, une pièce ; avec port, deux. En nombre de pièces, le port coûte plus. Mais les tests forment déjà une deuxième entrée, et le dépôt en mémoire un deuxième rangement.

```python run
from itertools import product

DAYS = 2
ENTRIES = ["web", "mobile", "tests"]
STORES = ["mémoire", "fichier", "SQL", "hébergeur"]


def days(entries, stores):
    without_port = len(list(product(entries, stores))) * DAYS
    with_port = (len(entries) + len(stores)) * DAYS
    return without_port, with_port


for entries in (ENTRIES, ENTRIES + ["borne"]):
    without_port, with_port = days(entries, STORES)
    print(f"{len(entries)} entrées, {len(STORES)} rangements : "
          f"sans port {without_port} jours, avec port {with_port} jours")
```

## Exercice 5 — Tester sans attendre un mois

**Difficulté : 3/5**

**Énoncé.** Règle de l'atelier : un bon ouvert depuis **plus de** 30 jours est en retard. Le bon `WO-2026-014` a été ouvert le 7 décembre 2026.

1. Quel est le dernier jour où il est à l'heure ?
2. Un développeur a écrit `date.today()` dans le domaine. Pourquoi le test est-il impossible à répéter ?
3. Écrivez un port `Clock` et une fausse horloge. Quelles dates tester ?

**Solution**

:::: calcul Dernier jour à l'heure
- [3] Notons $j$ le nombre de jours écoulés depuis l'ouverture. Le bon est à l'heure si :

  $$j \leq 30$$

- [2] Du 7 au 31 décembre, il s'écoule $31 - 7 = 24$ jours.
- [2] Il en reste $30 - 24 = 6$ en janvier.
- [4] On teste des deux côtés de la limite : 30 jours, puis 31 jours.
- [1] Le dernier jour à l'heure est le :

  $$6 \text{ janvier } 2027$$

::::

**Le défaut de `date.today()`.** Le résultat change avec le jour où l'on lance le test. Il serait vert jusqu'au 6 janvier, puis rouge.

**Le port.** Le service demande la date à une horloge reçue par son constructeur. Le domaine, lui, reçoit seulement une date.

![Ligne du temps : ouverture le 7 décembre, dernier jour à l'heure le 6 janvier, en retard à partir du 7 janvier ; la fausse horloge saute directement à ces deux dates](img/ahx-horloge.svg)

**Sur le schéma.**

- **Zone verte.** De 0 à 30 jours : à l'heure.
- **Zone rouge.** À partir de 31 jours : en retard.
- **Interprétation.** La fausse horloge visite les deux côtés de la limite en un instant.

```python run
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Protocol

LIMIT = timedelta(days=30)


class Clock(Protocol):
    def today(self) -> date: ...


@dataclass(frozen=True)
class FixedClock:
    """Test double: an adapter that always answers the same day."""

    day: date

    def today(self) -> date:
        return self.day


@dataclass(frozen=True)
class WorkOrder:
    opened_on: date

    def is_late(self, today: date) -> bool:
        return today - self.opened_on > LIMIT


class LateReport:
    def __init__(self, clock: Clock) -> None:
        self._clock = clock

    def __call__(self, order: WorkOrder) -> bool:
        return order.is_late(self._clock.today())


order = WorkOrder(date(2026, 12, 7))
for day in (date(2027, 1, 6), date(2027, 1, 7)):
    late = LateReport(FixedClock(day))(order)
    verdict = "en retard" if late else "à l'heure"
    print(f"{day:%d/%m/%Y} : {verdict}")
```

## Exercice 6 — L'adaptateur qui oublie

**Difficulté : 4/5**

**Énoncé.** Un développeur écrit un dépôt qui range chaque bon en lignes, comme le fera la base SQL. Il range le budget et les durées. Il oublie la colonne « clos ».

1. Le bon `WO-2026-014` a un budget de 480 min et un total de 360 min. On le clôt, on le sauvegarde, on le relit. Que se passe-t-il si l'on demande 30 min ?
2. Notons $s$ la traduction du bon en lignes (`save`) et $g$ la relecture (`get`). Quelle égalité un bon adaptateur doit-il respecter pour tout bon $x$ ?
3. Écrivez un **test de contrat** : un test unique, lancé sur tous les adaptateurs du port.
4. Combien de bons d'exemple faut-il, au moins, pour attraper cet oubli ?

**Solution**

1. **Le bon se rouvre tout seul.** Après relecture, il est ouvert. Les 30 min sont acceptées, car $360 + 30 = 390 \leq 480$. Pourtant, la règle « un bon clos n'accepte plus rien » est écrite dans le domaine, et elle est juste.
2. **L'égalité du contrat.** Ce que l'on range doit être ce que l'on retrouve.

:::: calcul L'aller-retour
- [3] Un bon $x$ est rangé en $s(x)$, puis relu en $g(s(x))$.
- [4] Le domaine calcule avec le bon relu. Pour qu'il prenne les mêmes décisions, le bon relu doit être égal au bon rangé.
- [1] Pour tout bon $x$ :

  $$g(s(x)) = x$$

::::

![Aller-retour d'un bon clos : l'adaptateur fautif perd le champ clos et rend un bon ouvert, l'adaptateur correct rend le même bon](img/ahx-contrat.svg)

**Sur le schéma.**

- **En haut.** Le champ « clos » se perd à l'aller : le bon relu est ouvert.
- **En bas.** Chaque champ a sa colonne : le bon relu est identique.
- **Interprétation.** L'erreur est dans l'adaptateur, mais c'est la règle du métier qui en souffre.

3. **Le test de contrat.** Il range puis relit plusieurs bons, et compare.
4. **Un seul suffit, s'il est bien choisi : un bon clos.** Avec des bons ouverts seulement, l'oubli reste invisible. On prend donc un exemple par valeur possible de chaque champ : ouvert et clos, vide et rempli.

```python run
from dataclasses import dataclass


@dataclass
class WorkOrder:
    order_id: str
    budget: int
    minutes: tuple = ()
    closed: bool = False


class RowRepository:
    """Adapter that stores rows, as the SQL tables will."""

    def __init__(self, keep_closed):
        self.keep_closed = keep_closed
        self.rows = {}

    def save(self, order):
        closed = order.closed if self.keep_closed else False
        self.rows[order.order_id] = (order.budget, closed, order.minutes)

    def get(self, order_id):
        budget, closed, minutes = self.rows[order_id]
        return WorkOrder(order_id, budget, minutes, closed)


SAMPLES = (
    WorkOrder("WO-1", 480),
    WorkOrder("WO-2", 480, (90, 150, 120)),
    WorkOrder("WO-3", 480, (90, 150, 120), closed=True),
)


def broken_samples(repository):
    """Contract test: what is saved must come back unchanged."""
    wrong = []
    for order in SAMPLES:
        repository.save(order)
        if repository.get(order.order_id) != order:
            wrong.append(order.order_id)
    return wrong


for label, keep_closed in (("fautif", False), ("correct", True)):
    wrong = broken_samples(RowRepository(keep_closed))
    print(f"Adaptateur {label} : bons abîmés {wrong or 'aucun'}")
```

## Exercice 7 — De la page web au domaine (exercice pivot : architecture hexagonale)

**Difficulté : 5/5**

**Énoncé.** On assemble toute la chaîne : route web, service `RecordIntervention`, agrégat `WorkOrder`, dépôt en mémoire. Le bon `WO-2026-014` a un budget de 480 min et un total de 360 min.

**Rappel.** Un [invariant](entites-objets-valeurs-agregats.md) vrai à la création et conservé par chaque méthode est toujours vrai.

1. Donnez le code HTTP et le message pour chaque demande, faite à partir du même bon : 120 min ; 180 min ; 30 min après clôture.
2. Démontrez que, quelle que soit l'entrée, page web, mobile ou test, aucun bon enregistré ne dépasse son budget.
3. Écrivez trois tests de la chaîne, sans base de données.
4. Que suppose la preuve sur le dépôt ? Reliez ce point à l'exercice 6.

**Solution**

1. **Les réponses.**

| Demande | Vérification du domaine | Code | Message |
|---|---|---|---|
| 120 min | $360 + 120 = 480 \leq 480$ | 201 | reste 0 min |
| 180 min | $360 + 180 = 540 > 480$ | 422 | refusé : 540 min > 480 min |
| 30 min, bon clos | bon clos | 422 | refusé : bon de travail clos |

2. **La preuve.** Toutes les entrées passent par le même service, et le service par la même méthode.

::: demonstration

**Données.** Un bon enregistré vérifie $T \leq B$. Le service charge le bon, appelle `add_intervention(d)`, puis enregistre. La méthode refuse la demande si le bon est clos ou si $T + d > B$. Le dépôt rend le bon tel qu'il l'a reçu.

**On cherche.** Une preuve que le total enregistré $T'$ vérifie encore $T' \leq B$ après une demande $d$.

**Raisonnement.** Raisonnement par disjonction de cas : la demande est refusée ou elle est acceptée.

:::: calcul Total enregistré après une demande
- [4] **Demande refusée.** L'erreur arrive avant l'ajout et avant `save`. Le bon enregistré n'a pas changé : $T' = T \leq B$.
- [4] **Demande acceptée.** La méthode a vérifié $T + d \leq B$ avant d'ajouter. Le service enregistre ce bon : $T' = T + d \leq B$.
- [3] Un bon neuf vérifie la règle, car son total est nul. Chaque demande la conserve : elle est donc vraie après toute suite de demandes.
- [1] Dans tous les cas :

  $$T' \leq B$$

::::

**Conclusion.** La garantie vient du domaine : aucune entrée ne peut faire dépasser le budget, en min.

:::

3. **Les tests.** Ils jouent le rôle de la page web, avec le dépôt en mémoire.
4. **L'hypothèse sur le dépôt.** Il doit rendre le bon tel qu'il l'a reçu : c'est l'égalité $g(s(x)) = x$ du test de contrat. Un dépôt qui oublie un champ rend la preuve fausse.

```python run
from dataclasses import dataclass, field
from typing import Protocol

BUDGET_MIN = 480
DONE_MIN = (90, 150, 120)
FITTING_MIN, OVERRUN_MIN, LATE_MIN = 120, 180, 30
HTTP_CREATED, HTTP_NOT_FOUND, HTTP_UNPROCESSABLE = 201, 404, 422
ORDER_ID = "WO-2026-014"


class DomainError(Exception):
    pass


@dataclass(frozen=True, order=True)
class Duration:
    minutes: int

    def __post_init__(self) -> None:
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")

    def __add__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes + other.minutes)

    def __sub__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes - other.minutes)


@dataclass(frozen=True)
class WorkOrderClosed:
    order_id: str
    total: Duration


@dataclass
class WorkOrder:
    order_id: str
    budget: Duration
    interventions: list[Duration] = field(default_factory=list)
    closed: bool = False
    events: list[WorkOrderClosed] = field(default_factory=list)

    def total(self) -> Duration:
        return sum(self.interventions, Duration(0))

    def remaining(self) -> Duration:
        return self.budget - self.total()

    def add_intervention(self, duration: Duration) -> None:
        if self.closed:
            raise DomainError("bon de travail clos")
        new_total = self.total() + duration
        if new_total > self.budget:
            raise DomainError(f"{new_total.minutes} min > "
                              f"{self.budget.minutes} min")
        self.interventions.append(duration)

    def close(self) -> None:
        self.closed = True
        self.events.append(WorkOrderClosed(self.order_id, self.total()))


class WorkOrderRepository(Protocol):
    def get(self, order_id: str) -> WorkOrder: ...

    def save(self, order: WorkOrder) -> None: ...


class InMemoryWorkOrderRepository:
    def __init__(self) -> None:
        self._orders: dict[str, WorkOrder] = {}

    def get(self, order_id: str) -> WorkOrder:
        return self._orders[order_id]

    def save(self, order: WorkOrder) -> None:
        self._orders[order.order_id] = order


class RecordIntervention:
    def __init__(self, repository: WorkOrderRepository) -> None:
        self._repository = repository

    def __call__(self, order_id: str, minutes: int) -> Duration:
        order = self._repository.get(order_id)
        order.add_intervention(Duration(minutes))
        self._repository.save(order)
        return order.remaining()


def post_intervention(service: RecordIntervention,
                      order_id: str, form: dict) -> tuple[int, str]:
    minutes = int(form["minutes"])
    try:
        remaining = service(order_id, minutes)
    except KeyError:
        return HTTP_NOT_FOUND, f"bon {order_id} inconnu"
    except DomainError as refusal:
        return HTTP_UNPROCESSABLE, f"refusé : {refusal}"
    return HTTP_CREATED, f"reste {remaining.minutes} min"


def arrange() -> tuple[InMemoryWorkOrderRepository, RecordIntervention]:
    repository = InMemoryWorkOrderRepository()
    done = [Duration(minutes) for minutes in DONE_MIN]
    repository.save(WorkOrder(ORDER_ID, Duration(BUDGET_MIN), done))
    return repository, RecordIntervention(repository)


def test_accepts_intervention_within_budget() -> None:
    _, service = arrange()
    status, message = post_intervention(service, ORDER_ID,
                                        {"minutes": FITTING_MIN})
    assert (status, message) == (HTTP_CREATED, "reste 0 min")
    print(f"Acceptation : {status}, {message}")


def test_refuses_budget_overrun() -> None:
    repository, service = arrange()
    status, message = post_intervention(service, ORDER_ID,
                                        {"minutes": OVERRUN_MIN})
    assert status == HTTP_UNPROCESSABLE
    assert repository.get(ORDER_ID).total() == Duration(sum(DONE_MIN))
    print(f"Refus : {status}, {message}")


def test_refuses_after_close() -> None:
    repository, service = arrange()
    order = repository.get(ORDER_ID)
    order.close()
    repository.save(order)
    status, message = post_intervention(service, ORDER_ID,
                                        {"minutes": LATE_MIN})
    assert status == HTTP_UNPROCESSABLE
    assert order.events == [WorkOrderClosed(ORDER_ID, order.total())]
    print(f"Après clôture : {status}, {message} ; "
          f"événement : total {order.events[0].total.minutes} min")


TESTS = [test_accepts_intervention_within_budget,
         test_refuses_budget_overrun, test_refuses_after_close]
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis")
```
**Ce que cela représente.**

- **Données.** Budget $B = 480$ min, total $T = 360$ min, trois demandes.
- **Méthode.** Le domaine accepte la demande $d$ si $T + d \leq B$ ; la route traduit sa réponse en code HTTP.
- **Résultat.** Un accord, 201, et deux refus, 422 ; le total ne dépasse jamais $B = 480$ min.
- **Interprétation.** Quatre pièces ont travaillé. Une seule a décidé.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Le module `invoice`, du domaine, importe `pdf_printer`, de l'infrastructure. Est-ce permis ?
2. Où déclare-t-on l'interface `InvoiceRepository` : au centre ou au bord ?
3. Un service contient `if amount > 1000: refuser`. Que proposez-vous ?
4. Une entreprise a 5 entrées et 3 rangements. Combien d'adaptateurs écrire, avec un port ?
5. Un dépôt range un prix de 19,90 € et rend 19 €.
   - **Question a.** Quelle égalité est fausse ?
   - **Question b.** Quel test l'aurait montré ?

**Solution**

1. **Non.** Le rang monte de 0 à 2. À revoir : [Diriger les dépendances](#regle-1-diriger-les-dependances-vers-le-centre).
2. **Au centre.** Le domaine dit ce dont il a besoin. À revoir : [Déclarer les ports](#regle-2-declarer-les-ports-avec-les-mots-du-domaine).
3. **Déplacer la règle dans l'agrégat.** À revoir : [Orchestrer et décider](#regle-4-orchestrer-dans-le-service-decider-dans-le-domaine).
4. **Huit, car $5 + 3 = 8$.** Ils donnent 15 combinaisons. À revoir : l'exercice 4.
5. **Il manque un aller-retour fidèle.** À revoir : l'exercice 6.
   - **Réponse a.** $g(s(x)) = x$.
   - **Réponse b.** Un test de contrat, avec un prix qui a des centimes.

## L'essentiel

- Le domaine est au centre, l'application autour, la technique au bord.
- Une dépendance va toujours vers le centre, ou reste dans sa couche :
  - $\boldsymbol{r_c \leq r_s}$
- Un port est une interface déclarée par le centre, avec les mots du métier ; en Python, un `typing.Protocol`.
- Un adaptateur réalise un port avec une technique. Avec un port, les pièces s'additionnent :
  - $\boldsymbol{P = n + m}$
- Un adaptateur fidèle rend ce qu'on lui confie :
  - $\boldsymbol{g(s(x)) = x}$
- Le service charge, demande, enregistre ; l'agrégat décide.
- Un seul endroit choisit les adaptateurs : le point d'assemblage.
- Image mentale : une prise murale. La lampe ignore la centrale, la centrale ignore la lampe.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Savoir où ranger une classe | règle, déroulement ou technique ? | Règle 1, exercice 1 |
| Vérifier une dépendance | $r_c \leq r_s$ | Règle 1, exercice 2 |
| Accéder aux bons sans connaître la base | port `WorkOrderRepository` | Règle 2, exercice 3 |
| Compter les adaptateurs | $P = n + m$ | Règle 2, exercice 4 |
| Ranger les données | adaptateur en mémoire, en lignes, SQL | Règle 3 |
| Vérifier un adaptateur | test de contrat, $g(s(x)) = x$ | Exercice 6 |
| Réaliser un cas d'utilisation | charger, demander, enregistrer | Règle 4 |
| Dépendre du temps sans l'attendre | port `Clock`, fausse horloge | Exercice 5 |
| Exposer le service sur le web | adaptateur primaire, codes HTTP | Règle 5, exercice 7 |
| Passer des tests à la production | changer le point d'assemblage | Règle 5 |

# Ressources et liens

## Sources du cours

- [Alistair Cockburn, *Hexagonal Architecture* (article d'origine, 2005)](https://alistair.cockburn.us/hexagonal-architecture/)
- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 425 pour les boucles, p. 657 pour le nombre de combinaisons.
- [Martin Fowler, *Repository* (catalogue des motifs d'architecture)](https://martinfowler.com/eaaCatalog/repository.html)

## Vidéos et liens

- [Vidéo — SchoolDev : l'architecture hexagonale, ports et adaptateurs, avec du code](https://youtu.be/bRwnUH5Xzfo)
- [Vidéo — Devoxx France : l'architecture hexagonale change la donne](https://youtu.be/SYQN1KnJXQo)
- [Martin Fowler, *Inversion of Control Containers and the Dependency Injection pattern*](https://martinfowler.com/articles/injection.html)
- [Martin Fowler, *Presentation Domain Data Layering*](https://martinfowler.com/bliki/PresentationDomainDataLayering.html)
- [Eric Evans, *DDD Reference* (résumé des motifs, Domain Language)](https://www.domainlanguage.com/ddd/reference/)
- [Vaughn Vernon, *Implementing Domain-Driven Design* (Addison-Wesley, 2013)](https://www.informit.com/store/implementing-domain-driven-design-9780321834577)
- [Documentation Python : `typing`, protocoles](https://docs.python.org/fr/3/library/typing.html)
- [Documentation Python : `dataclasses`, instances figées](https://docs.python.org/fr/3/library/dataclasses.html)
