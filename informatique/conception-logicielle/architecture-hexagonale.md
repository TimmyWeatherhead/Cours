---
id: Timmy-INF-CLO-AHEX-001
titre: "L'architecture hexagonale : ports et adaptateurs"
niveau: avance
classe: BAC+3
tags: [but-informatique, ddd, architecture-hexagonale, ports-et-adaptateurs, depot, inversion-des-dependances]
ordre: 4
resume: L'architecture hexagonale place le domaine au centre de l'application et repousse la base de données, l'interface web et les tests à sa périphérie. Le domaine déclare des ports, que des adaptateurs interchangeables branchent sur le monde extérieur. Appliquée à la GMAO de l'atelier, elle permet de passer d'un dépôt en mémoire à une base SQL sans toucher au bon de travail.
---

> **Fil rouge (conception logicielle pilotée par le domaine)** · **Référentiel : Eric Evans, *Domain-Driven Design* (2003) ; Vaughn Vernon, *Implementing Domain-Driven Design* (2013)** · **Vient de** : [Entités, objets-valeurs et agrégats](entites-objets-valeurs-agregats.md), [Les tests d'abord](tests-d-abord.md) · **Sert à** : [Bases relationnelles et SQL (langage de requêtes structuré)](../bases-de-donnees/bases-relationnelles-sql.md), [Design patterns](../design-patterns/design-patterns.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 3 « Adapter des applications sur un ensemble de supports (embarqué, web, mobile, IoT…) » ; apprentissage critique « AC31.01 : Choisir et implémenter les architectures adaptées » ; ressource R5.Real.08 « Qualité de développement » ; référentiel du métier : Alistair Cockburn, *Hexagonal Architecture* (2005)

# Ce que la méthode représente

## Le problème : un métier collé à la base et à l'écran

La PME d'usinage a maintenant un domaine qui tient debout. Le bon de travail `WorkOrder` refuse une intervention qui dépasse son budget, et les tests du [cours précédent](tests-d-abord.md) le prouvent sans base de données.

Il reste à livrer l'application : une page web pour les techniciens, une base SQL pour garder les bons de travail. Le danger est connu. Si la classe `WorkOrder` écrit elle-même ses requêtes SQL, la règle des 480 min ne se teste plus sans base.

Pire, changer de base ou ajouter une application mobile oblige alors à modifier le cœur du métier. Le code qui vaut le plus cher, celui qui porte les règles de l'atelier, devient le plus fragile.

L'**architecture hexagonale** répond à ce problème. Alistair Cockburn l'a publiée en 2005 sous le nom de **ports et adaptateurs** (*ports and adapters*). Son idée : le domaine ne dépend de rien, et la technique dépend du domaine.

## Le domaine au centre, les techniques autour

On range le code en trois **couches**. Une couche est un ensemble de modules qui ont la même raison de changer.

- **Domaine.** Les objets du métier et leurs règles : `Duration`, `WorkOrder`, l'invariant du budget, l'événement `WorkOrderClosed`. Il change quand l'atelier change ses règles.
- **Application.** Les **cas d'utilisation** : enregistrer une intervention, clore un bon. Chacun charge un agrégat (ici le bon de travail et ses interventions), lui demande d'agir, puis l'enregistre.
- **Infrastructure.** Tout ce qui touche le monde extérieur : la base SQL, l'interface web, l'horloge, l'envoi de courriels. Elle change quand la technique change.

Le dessin en hexagone n'a rien de géométrique. Les six côtés laissent la place de dessiner plusieurs entrées et sorties, sans faire croire à un « haut » et à un « bas ». Seuls comptent l'intérieur et l'extérieur.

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

## Approfondissement : oignon et architecture propre

Deux variantes reprennent la même règle. L'**architecture en oignon** de Jeffrey Palermo (2008) dessine des cercles concentriques, avec le domaine au centre. L'**architecture propre** (*Clean Architecture*) de Robert C. Martin (2012) ajoute un cercle des cas d'utilisation entre le domaine et les adaptateurs.

Les trois partagent la **règle de dépendance** : une dépendance de code pointe toujours vers le centre. Les noms des cercles changent d'un auteur à l'autre, pas la direction des flèches.

# Les règles et les outils

## Règle 1 — Trois couches, une seule direction de dépendance

On dit qu'un module **dépend** d'un autre quand il l'importe. La règle est stricte : le domaine n'importe que le domaine ; l'application importe l'application et le domaine ; l'infrastructure peut importer les trois couches.

Numérotons les couches de l'intérieur vers l'extérieur : domaine $r = 0$, application $r = 1$, infrastructure $r = 2$. Une dépendance d'un module source de rang $r_s$ vers un module cible de rang $r_c$ est permise si et seulement si $r_c \leq r_s$. La cible est alors dans la même couche, ou plus près du centre.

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
    # total(), remaining(), add_intervention(), close() : exercice 3
```

Aucun `import sqlite3`, aucun `import flask` : ce code se teste en une fraction de seconde et ne changera pas si l'atelier change de base de données.

## Règle 2 — Le domaine déclare ses ports, avec ses mots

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

## Règle 3 — L'adaptateur réalise le port, dans l'infrastructure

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

## Règle 4 — Le service d'application orchestre, le domaine décide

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

## Règle 5 — Les adaptateurs primaires traduisent, l'assemblage branche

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
    repository = InMemoryWorkOrderRepository()  # demain : SQL
    return RecordIntervention(repository)
```

Pour passer en production, on change une ligne de `build_application`. Le domaine, le service et la route web ne bougent pas.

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

**Étape 1 — Assembler.** Le point d'assemblage crée le dépôt en mémoire et l'injecte dans `RecordIntervention`. On enregistre le bon vide par `save`.

**Étape 2 — Enregistrer trois interventions.** La route web reçoit 90, 150 puis 120 min. À chaque appel, le service charge le bon, le domaine vérifie le budget, le service enregistre :

$$90 + 150 + 120 = 360\ \text{min}$$

**Étape 3 — Tenter 180 min de plus.** Le domaine calcule le nouveau total, $360 + 180 = 540$ min, et le compare au budget. Or $540 > 480$ : il lève `DomainError`. La route web répond 422, et le bon garde 360 min.

**Étape 4 — Clore le bon.** `close()` passe le bon à l'état clos et ajoute l'événement `WorkOrderClosed`, qui porte le total de 360 min. Une intervention de 30 min, ajoutée après coup, est refusée.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; interventions de 90, 150 et 120 min ; tentative de 180 min.
- **Méthode.** Total puis reste : $T = 90 + 150 + 120 = 360$ min et $B - T = 480 - 360 = 120$ min.
- **Résultat.** La tentative donne $T + 180 = 540 > 480$ min : elle est refusée et $T = 360$ min.
- **Interprétation.** Trois couches ont travaillé, et seul le domaine a décidé. La route web a traduit, rien de plus.

Quelques lignes de Python refont les calculs de minutes du domaine ; la chaîne complète, avec ses couches, est rejouée à l'exercice 3 :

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

> **Piège classique** : mettre la règle métier dans le service d'application. Un `if total > 480` dans `RecordIntervention` paraît pratique.
>
> Le jour où un second cas d'utilisation ajoute aussi des interventions, il oublie ce test, et un bon dépasse son budget.
>
> Moyen de détection : le service ne contient que charger, agir, enregistrer ; toute condition sur des minutes appartient à `WorkOrder`.

> **Piège n°2** : faire importer l'infrastructure par le domaine. Une méthode `WorkOrder.save_to_sql()` semble naturelle.
>
> Elle oblige chaque test du domaine à ouvrir une base, et elle lie le métier à un fournisseur de base de données.
>
> Moyen de détection : lister les `import` de chaque module du domaine (exercice 1) ; aucun ne doit viser l'infrastructure.

> **Piège n°3** : écrire un port avec les mots de la technique. Un port `execute_query(sql)` n'est pas un port : il fait fuir le SQL dans l'application.
>
> Un adaptateur en mémoire ne pourrait pas le réaliser, et les tests deviendraient impossibles sans base.
>
> Moyen de détection : chaque méthode d'un port se lit avec le [langage omniprésent](ddd-langage-et-contextes.md) du contexte, comme `get(order_id)` et `save(order)`.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Contrôler le sens des dépendances

Un stagiaire a écrit la GMAO en six modules. Le tableau donne la couche de chaque module.

| Module | Couche |
|---|---|
| `duration`, `work_order`, `repository` | domaine |
| `record_intervention` | application |
| `memory_repository`, `sql_repository`, `web` | infrastructure |

Ses `import` donnent neuf dépendances : `work_order` → `duration` ; `repository` → `work_order` ; `record_intervention` → `repository` et `work_order` ; `memory_repository` → `repository` ; `sql_repository` → `work_order` ; `web` → `record_intervention` ; `work_order` → `sql_repository` ; `record_intervention` → `memory_repository`.

1. Classez chaque dépendance : vers le centre, dans la même couche, ou vers l'extérieur.
2. Comptez les dépendances interdites et proposez une correction.

**Solution.**

Cinq dépendances vont vers le centre et deux restent dans la même couche : ces sept dépendances sont permises. Deux vont vers l'extérieur et sont interdites : `work_order` → `sql_repository` et `record_intervention` → `memory_repository`.

Pour la première, on retire l'import : c'est l'adaptateur SQL qui traduit le bon en lignes. Pour la seconde, le service reçoit le port par son constructeur, et le point d'assemblage choisit l'adaptateur.

::: demonstration

**Données.** Neuf dépendances ; rangs des couches : domaine $r = 0$, application $r = 1$, infrastructure $r = 2$.

**On cherche.** Le nombre de dépendances interdites.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque dépendance, le rang de la cible est inférieur, égal ou supérieur au rang de la source ; ces trois cas couvrent toutes les possibilités.

**Étape 1, la règle.** D'après la règle 1, une dépendance d'une source de rang $r_s$ vers une cible de rang $r_c$ est permise si et seulement si :

$$r_c \leq r_s$$

**Étape 2, les trois cas.** On classe les neuf dépendances.

:::: calcul Classement des neuf dépendances
- [4] On écrit chaque dépendance sous la forme $r_s \to r_c$, en lisant les rangs dans le tableau.
- [3] Cas $r_c < r_s$, vers le centre : `record_intervention` vers `repository` et vers `work_order` ($1 \to 0$, deux fois), `memory_repository` et `sql_repository` vers le domaine ($2 \to 0$, deux fois), `web` vers `record_intervention` ($2 \to 1$). Cela fait 5 dépendances.
- [3] Cas $r_c = r_s$, même couche : `work_order` vers `duration` et `repository` vers `work_order` ($0 \to 0$). Cela fait 2 dépendances.
- [3] Cas $r_c > r_s$, vers l'extérieur : `work_order` vers `sql_repository` ($0 \to 2$) et `record_intervention` vers `memory_repository` ($1 \to 2$). Cela fait 2 dépendances.
- [4] On vérifie que rien n'est oublié : $5 + 2 + 2 = 9$, le nombre de dépendances de l'énoncé.
- [2] Les deux premiers cas sont permis : $5 + 2 = 7$ dépendances.
- [1] Résultat : $9 - 7 = 2$ dépendances interdites.

::::

**Étape 3, la correction.** On supprime l'import `work_order` → `sql_repository` : la traduction en lignes revient à l'adaptateur. Le service, lui, dépend du port `WorkOrderRepository`, de rang $r_c = 0$. Or $0 \leq r_s$ pour toute source, donc cette dépendance est permise depuis toutes les couches.

**Conclusion.** Sur 9 dépendances, 7 sont permises et 2 sont interdites ; le retrait d'un import, puis le port et l'injection de dépendance, les suppriment.

:::

```python run
LAYER_RANK = {"domaine": 0, "application": 1, "infrastructure": 2}
MODULE_LAYER = {
    "duration": "domaine", "work_order": "domaine",
    "repository": "domaine", "record_intervention": "application",
    "memory_repository": "infrastructure",
    "sql_repository": "infrastructure", "web": "infrastructure",
}
DEPENDENCIES = [
    ("work_order", "duration"), ("repository", "work_order"),
    ("record_intervention", "repository"),
    ("record_intervention", "work_order"),
    ("memory_repository", "repository"),
    ("sql_repository", "work_order"), ("web", "record_intervention"),
    ("work_order", "sql_repository"),
    ("record_intervention", "memory_repository"),
]


def rank(module: str) -> int:
    return LAYER_RANK[MODULE_LAYER[module]]


def direction(source: str, target: str) -> str:
    if rank(target) < rank(source):
        return "inward"
    if rank(target) == rank(source):
        return "same"
    return "outward"


by_direction = {"inward": [], "same": [], "outward": []}
for source, target in DEPENDENCIES:
    by_direction[direction(source, target)].append((source, target))
allowed = len(by_direction["inward"]) + len(by_direction["same"])
print(f"Vers le centre : {len(by_direction['inward'])} ; "
      f"même couche : {len(by_direction['same'])}")
print(f"Permises : {allowed} sur {len(DEPENDENCIES)}")
print(f"Interdites : {len(by_direction['outward'])}")
for source, target in by_direction["outward"]:
    print(f"  {source} -> {target}")
```

## Exercice 2 — Changer d'adaptateur sans toucher au domaine

On veut préparer l'adaptateur SQL. Avant de brancher une vraie base, on écrit `RowWorkOrderRepository`. Il range le bon dans deux « tables » en mémoire, `work_order` et `intervention`, avec les colonnes du schéma de la règle 3.

1. Écrivez cet adaptateur : `save` traduit le bon en lignes, `get` reconstruit le bon à partir des lignes.
2. Rejouez les interventions de 90, 150 et 120 min sur `WO-2026-014` avec chacun des deux adaptateurs, et comparez le reste.
3. Comptez les lignes gardées par l'adaptateur en lignes.

**Solution.**

Les deux adaptateurs donnent un total de 360 min et un reste de 120 min. L'adaptateur en lignes garde une ligne de `work_order` et trois lignes d'`intervention`, soit 4 lignes. Ni `WorkOrder` ni `RecordIntervention` n'ont changé d'un caractère.

::: demonstration

**Données.** Budget $B = 480$ min ; interventions de 90, 150 et 120 min ; deux adaptateurs qui réalisent le même port.

**On cherche.** Le reste rendu par chaque adaptateur, et le nombre de lignes.

**Raisonnement.** Démonstration directe : le service n'appelle que `get` et `save` ; on montre que les deux adaptateurs rendent le même bon, donc le même résultat.

**Étape 1, ce que le port promet.** Si `get` rend, après `save`, un bon qui a le même budget et les mêmes interventions, alors le domaine fait le même calcul. L'adaptateur en lignes garde `budget_min` et chaque `minutes` : il reconstruit donc le même bon.

**Étape 2, le calcul du domaine.** On refait le calcul que fait `WorkOrder` avec l'un ou l'autre adaptateur.

:::: calcul Total, reste et lignes
- [3] Le domaine additionne les objets-valeurs `Duration` : $T = 90 + 150 + 120$.
- [4] On additionne de gauche à droite : $90 + 150 = 240$, puis $240 + 120 = 360$.
- [4] Chaque ajout respecte l'invariant : $240 \leq 480$ et $360 \leq 480$.
- [2] Le reste vaut $R = B - T = 480 - 360 = 120$ min.
- [3] L'adaptateur en lignes écrit 1 ligne de `work_order` et une ligne d'`intervention` par intervention, soit $1 + 3 = 4$ lignes.
- [1] Résultat : $T = 360$ min, $R = 120$ min et 4 lignes.

::::

**Conclusion.** Les deux adaptateurs donnent 360 min réalisées et 120 min restantes ; l'adaptateur en lignes garde 4 lignes, sans aucune modification du domaine.

:::

```python run
from dataclasses import dataclass, field
from typing import Protocol

BUDGET_MIN = 480
INTERVENTIONS_MIN = (90, 150, 120)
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


@dataclass
class WorkOrder:
    order_id: str
    budget: Duration
    interventions: list[Duration] = field(default_factory=list)

    def total(self) -> Duration:
        return sum(self.interventions, Duration(0))

    def remaining(self) -> Duration:
        return self.budget - self.total()

    def add_intervention(self, duration: Duration) -> None:
        if self.total() + duration > self.budget:
            raise DomainError("budget dépassé")
        self.interventions.append(duration)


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


class RowWorkOrderRepository:
    """Adapter that stores rows, as the SQL tables will."""

    def __init__(self) -> None:
        self.work_order: dict[str, int] = {}
        self.intervention: dict[tuple[str, int], int] = {}

    def save(self, order: WorkOrder) -> None:
        self.work_order[order.order_id] = order.budget.minutes
        for rank, duration in enumerate(order.interventions):
            self.intervention[(order.order_id, rank)] = duration.minutes

    def get(self, order_id: str) -> WorkOrder:
        rows = sorted((rank, minutes)
                      for (row_order_id, rank), minutes
                      in self.intervention.items()
                      if row_order_id == order_id)
        budget = Duration(self.work_order[order_id])
        durations = [Duration(minutes) for _, minutes in rows]
        return WorkOrder(order_id, budget, durations)


class RecordIntervention:
    def __init__(self, repository: WorkOrderRepository) -> None:
        self._repository = repository

    def __call__(self, order_id: str, minutes: int) -> Duration:
        order = self._repository.get(order_id)
        order.add_intervention(Duration(minutes))
        self._repository.save(order)
        return order.remaining()


row_adapter = RowWorkOrderRepository()
for adapter in (InMemoryWorkOrderRepository(), row_adapter):
    adapter.save(WorkOrder(ORDER_ID, Duration(BUDGET_MIN)))
    service = RecordIntervention(adapter)
    for minutes in INTERVENTIONS_MIN:
        remaining = service(ORDER_ID, minutes)
    total = adapter.get(ORDER_ID).total()
    print(f"{type(adapter).__name__} : total {total.minutes} min, "
          f"reste {remaining.minutes} min")
rows = len(row_adapter.work_order) + len(row_adapter.intervention)
print(f"Lignes gardées par l'adaptateur en lignes : {rows}")
```

## Exercice 3 — Enregistrer une intervention de bout en bout (exercice pivot : architecture hexagonale)

On assemble toute la chaîne : route web, service `RecordIntervention`, agrégat `WorkOrder`, dépôt en mémoire. Le bon `WO-2026-014` a un budget de 480 min et déjà 90, 150 et 120 min d'interventions.

1. Écrivez trois tests sans base de données. Le premier vérifie qu'une intervention de 120 min est acceptée, avec le code 201 et un reste de 0 min. Le deuxième attend un refus de 180 min (code 422). Le troisième clôt le bon, puis attend le refus de 30 min.
2. Démontrez que, quel que soit l'adaptateur primaire, aucun bon enregistré ne dépasse son budget.

**Solution.**

Les trois tests passent avec le dépôt en mémoire. Le refus de 180 min vient du domaine : $360 + 180 = 540 > 480$ min. La clôture émet `WorkOrderClosed` avec un total de 360 min, puis tout ajout est refusé.

La garantie ne dépend pas de la route web : le seul chemin qui modifie les interventions passe par `add_intervention`, qui contrôle le budget avant d'ajouter.

::: demonstration

**Données.** Budget $B = 480$ min ; total déjà enregistré $T = 360$ min ; demandes de 120, 180 et 30 min.

**On cherche.** Les réponses de la chaîne, et la preuve que l'invariant $T \leq B$ tient pour tout adaptateur primaire.

**Raisonnement.** Démonstration par l'absurde : supposons qu'un appel fasse enregistrer un bon dont le total dépasse son budget, et montrons que cela contredit le code du domaine. Une récurrence sur le nombre d'appels étend ensuite le résultat à tout bon.

**Étape 1, la supposition.** Avant l'appel, le bon enregistré respecte son budget : $T \leq B$, ici $360 \leq 480$. Supposons qu'après un appel de `RecordIntervention`, le dépôt garde ce bon avec un total $T' > B$.

**Étape 2, le seul chemin.** Or, d'après la règle de l'agrégat, on ne modifie un bon que par ses méthodes ; l'adaptateur primaire n'appelle que le service, et le service n'appelle que `add_intervention(d)`. Cette méthode n'ajoute $d$ que si la condition suivante est vraie :

$$T + d \leq B$$

**Étape 3, les trois demandes.** On applique cette condition aux demandes de l'énoncé.

:::: calcul Contrôle du budget
- [4] La méthode calcule le nouveau total $T + d$ avant tout ajout, puis le compare à $B$.
- [3] Demande de 120 min : $360 + 120 = 480 \leq 480$, l'ajout est accepté, le reste vaut $480 - 480 = 0$ min.
- [3] Demande de 180 min, sur le bon à 360 min : $360 + 180 = 540 > 480$, la méthode lève `DomainError` et la route rend 422.
- [4] Le refus a lieu avant `append` et avant `save` : le bon enregistré garde $T = 360$ min.
- [3] Après `close()`, la méthode refuse toute demande, même $360 + 30 = 390 \leq 480$.
- [1] Résultat : après chaque demande, le bon enregistré vérifie $T' \leq 480$ min (480, 360 puis 360 min).

::::

**Étape 4, la contradiction.** Deux cas seulement sont possibles. Si la demande est refusée, rien n'est ajouté, donc $T' = T \leq B$. Si elle est acceptée, alors $T' = T + d \leq B$. Dans les deux cas $T' \leq B$ : cela contredit la supposition $T' > B$, donc elle est fausse.

**Étape 5, tous les appels.** Initialisation : un bon neuf n'a aucune intervention, donc $T = 0 \leq B$. Hérédité : l'étape 4 montre que chaque appel conserve $T \leq B$. Ainsi, par récurrence, l'invariant tient après n'importe quel nombre d'appels.

**Conclusion.** Aucun adaptateur primaire ne peut faire dépasser le budget de 480 min : la demande de 180 min est refusée, car 540 > 480 min, et le bon garde 360 min.

:::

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

# Ce qu'il faut retenir

- L'architecture hexagonale, ou ports et adaptateurs (Alistair Cockburn, 2005), met le domaine au centre et la technique à la périphérie.

- Trois couches : domaine, application, infrastructure ; une dépendance pointe toujours vers le centre.

  - $\boldsymbol{r_c \leq r_s}$, avec domaine $0$, application $1$, infrastructure $2$

- Un port est une interface déclarée par l'intérieur, avec le langage du domaine ; en Python, un `typing.Protocol`.

- Un adaptateur réalise un port avec une technique : dictionnaire, base SQL, page web. On le change sans toucher au domaine.

- Le service d'application charge l'agrégat, lui demande d'agir, l'enregistre. Les règles restent dans l'agrégat.

- Le point d'assemblage est le seul endroit qui choisit les adaptateurs et les injecte.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Savoir où ranger une classe | règles métier : domaine ; cas d'utilisation : application ; technique : infrastructure | Règle 1 |
| Vérifier une dépendance | permise si $r_c \leq r_s$ | Règle 1, exercice 1 |
| Accéder aux agrégats sans connaître la base | port `WorkOrderRepository` en `typing.Protocol` | Règle 2 |
| Ranger les données | adaptateur secondaire : en mémoire, en lignes, SQL | Règle 3, exercice 2 |
| Réaliser un cas d'utilisation | service d'application : charger, agir, enregistrer | Règle 4 |
| Exposer le service sur le web | adaptateur primaire qui traduit en codes HTTP | Règle 5 |
| Passer des tests à la production | changer l'adaptateur dans le point d'assemblage | Règle 5 |
| Tester toute la chaîne sans base | dépôt en mémoire et fonctions `test_…` | Exercice 3 |

# Ressources et liens

- [Alistair Cockburn, *Hexagonal Architecture* (article d'origine, 2005)](https://alistair.cockburn.us/hexagonal-architecture/)
- [Martin Fowler, *Repository* (catalogue des motifs d'architecture)](https://martinfowler.com/eaaCatalog/repository.html)
- [Martin Fowler, *Inversion of Control Containers and the Dependency Injection pattern*](https://martinfowler.com/articles/injection.html)
- [Martin Fowler, *Presentation Domain Data Layering*](https://martinfowler.com/bliki/PresentationDomainDataLayering.html)
- [Eric Evans, *DDD Reference* (résumé des motifs, Domain Language)](https://www.domainlanguage.com/ddd/reference/)
- [Vaughn Vernon, *Implementing Domain-Driven Design* (Addison-Wesley, 2013)](https://www.informit.com/store/implementing-domain-driven-design-9780321834577)
- [Documentation Python : `typing`, protocoles](https://docs.python.org/fr/3/library/typing.html)
- [Documentation Python : `dataclasses`, instances figées](https://docs.python.org/fr/3/library/dataclasses.html)
