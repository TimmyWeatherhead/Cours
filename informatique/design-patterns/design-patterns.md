---
id: Timmy-INF-DPA-DPAT-003
titre: "Patrons de conception : principes SOLID et patrons de création"
niveau: intermediaire
classe: BAC+2
tags: [but-informatique, ddd, design-patterns, solid, patrons-de-creation, fabrique, monteur, prototype, singleton]
ordre: 1
resume: Un patron de conception est une solution nommée à un problème de conception qui revient souvent. Ce cours pose les cinq principes SOLID, puis les cinq patrons de création du catalogue de 1994 (fabrique, fabrique abstraite, monteur, prototype, singleton), appliqués à la création des bons de travail de la GMAO. Il explique aussi pourquoi le singleton est à éviter.
---

> **Fil rouge (patrons de conception)** · **Référentiel : Gamma, Helm, Johnson et Vlissides, *Design Patterns* (1994) ; Robert C. Martin, *Agile Software Development* (2002)** · **Vient de** : [Héritage et polymorphisme](../python/poo-heritage-polymorphisme.md), [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md), [Langage de modélisation unifié (UML) : les diagrammes de structure](../uml/uml2-par-la-pratique.md) · **Sert à** : [Patrons structurels](design-patterns-structurels.md), [Patrons comportementaux](design-patterns-comportementaux.md), [Architecture hexagonale](../conception-logicielle/architecture-hexagonale.md)
>
> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète » ; apprentissage critique « AC21.03 : Adopter de bonnes pratiques de conception et de programmation » ; ressources R3.04 « Qualité de développement » (semestre 3) et R4.01 « Architecture logicielle » (semestre 4)

# Ce que la notion représente

## Le problème : trois façons de créer un bon de travail

Une petite et moyenne entreprise (PME) d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le cours sur les [agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md) a construit le bon de travail `WorkOrder` : le bon `WO-2026-014` de la presse `PRESSE-03`, avec un budget de 480 min.

L'atelier crée maintenant des bons de trois façons :

- **Bon correctif.** Une panne arrive ; le bon reçoit un budget d'une journée, 480 min.
- **Bon préventif.** Chaque mois, le même contrôle est recopié à partir d'un modèle.
- **Bon de test.** Les tests en créent des dizaines, sans base de données.

Si chaque partie du programme appelle `WorkOrder(...)` avec ses propres règles, un changement du format du numéro oblige à corriger dix fichiers. Les patrons de création rangent ces règles à un seul endroit.

## Un patron de conception

Un **patron de conception** (en anglais *design pattern*) est une solution nommée, déjà éprouvée, à un problème de conception qui revient souvent dans un contexte donné. On l'adapte à chaque programme ; ce n'est pas un morceau de code à copier.

L'idée vient de l'architecte Christopher Alexander, dans *A Pattern Language* (1977). Erich Gamma, Richard Helm, Ralph Johnson et John Vlissides l'ont ensuite transposée au logiciel. On surnomme ces quatre informaticiens la « bande des quatre », en anglais Gang of Four (GoF).

Leur livre *Design Patterns: Elements of Reusable Object-Oriented Software* (Addison-Wesley, octobre 1994) décrit 23 patrons. Chaque patron a quatre éléments :

- **Nom.** Un mot du vocabulaire commun de l'équipe : « ici, une fabrique ».
- **Problème.** La situation où le patron s'applique.
- **Solution.** Les classes, leurs rôles et leurs relations.
- **Conséquences.** Ce que le patron apporte et ce qu'il coûte.

```mermaid
flowchart TB
    G["23 patrons du GoF"] --> C["Création : 5 patrons"]
    G --> S["Structure : 7 patrons"]
    G --> B["Comportement : 11 patrons"]
    C --> C1["Ce cours"]
    S --> S1["Cours suivant"]
    B --> B1["Troisième cours"]
```

**Sur le schéma.**

- **Création.** Comment créer les objets : 5 patrons, présentés ici.
- **Structure.** Comment assembler les objets : 7 patrons, dans le cours sur les [patrons structurels](design-patterns-structurels.md).
- **Comportement.** Comment les objets se partagent le travail : 11 patrons, dans le cours sur les [patrons comportementaux](design-patterns-comportementaux.md).
- **Interprétation.** Les trois familles comptent $5 + 7 + 11 = 23$ patrons ; on commence par la création, qui précède tout le reste.

## Cinq principes de conception

Un patron répond presque toujours à un principe de conception. Les cinq principes **SOLID** (initiales de leurs noms anglais) ont été rassemblés par Robert C. Martin (article de 2000, puis livre de 2002). Michael Feathers a ensuite formé l'acronyme.

| Lettre | Principe | Énoncé | Dans la GMAO |
|---|---|---|---|
| S | responsabilité unique (*Single Responsibility*) | une classe n'a qu'une raison de changer | le bon calcule son total, un autre objet l'imprime |
| O | ouvert-fermé (*Open/Closed*), Bertrand Meyer, 1988 | on étend le programme en ajoutant du code, sans modifier l'existant | un nouveau type de bon s'ajoute sans toucher aux anciens |
| L | substitution de Liskov, Barbara Liskov, 1987 | un sous-type (une sous-classe, par exemple) peut remplacer son type partout sans changer le résultat attendu | tout bon ouvert accepte un ajout qui tient dans son budget |
| I | ségrégation des interfaces (*Interface Segregation*) | un client ne dépend que des méthodes qu'il utilise | l'impression ne voit que `total()` |
| D | inversion des dépendances (*Dependency Inversion*) | le haut niveau et le bas niveau dépendent tous deux d'une abstraction | le service dépend d'un `Protocol`, `WorkOrderRepository`, pas de la base de données |

Une **interface** est ici la liste des méthodes qu'un objet promet. En Python, on l'écrit avec `typing.Protocol`, décrit par la proposition d'amélioration de Python (PEP) 544 et présenté dans le cours sur l'[héritage et le polymorphisme](../python/poo-heritage-polymorphisme.md).

## Les cinq patrons de création

Un **patron de création** cache au code client la façon dont un objet est fabriqué. Le client demande un objet ; il ne connaît ni sa classe exacte ni ses règles de construction.

| Patron (nom du GoF) | Intention | Exemple dans la GMAO |
|---|---|---|
| Fabrique (*Factory Method*) | laisser une sous-classe choisir l'objet créé | fabrique de bons correctifs ou préventifs |
| Fabrique abstraite (*Abstract Factory*) | créer une famille d'objets qui vont ensemble | liste de contrôle et pièces d'une presse |
| Monteur (*Builder*) | construire un objet complexe étape par étape | demande saisie champ par champ sur la tablette |
| Prototype (*Prototype*) | créer un objet en copiant un modèle | bon préventif mensuel recopié |
| Singleton (*Singleton*) | garantir une seule instance, accessible partout | numérotation des bons, à remplacer par une injection |

# Les règles et les outils

## Règle 1 — Une responsabilité par classe, une petite interface par client (S et I)

Le bon de travail change quand une règle du métier change. L'impression change quand le chef d'atelier veut une autre mise en page. Ce sont deux raisons de changer, donc deux objets.

- **Objet du domaine.** `WorkOrder` calcule son total et ne sait rien de l'affichage.
- **Petite interface.** La fonction d'impression attend un `HasTotal`, qui ne promet que `total()`.
- **Conséquence.** Un faux bon de test suffit pour tester l'impression.

```python run
from typing import Protocol

FIRST_REQUESTS = (90, 150, 120)
BUDGET_MINUTES = 480


class HasTotal(Protocol):
    def total(self) -> int: ...


class WorkOrder:
    """Domain: computes its total, knows nothing about printing."""

    def __init__(self, minutes):
        self._minutes = list(minutes)

    def total(self):
        return sum(self._minutes)


class FakeOrder:
    def total(self):
        return BUDGET_MINUTES


def print_summary(label, source: HasTotal):
    """Presentation: depends only on total()."""
    print(f"{label} : {source.total()} min sur {BUDGET_MINUTES} min")


print_summary("WO-2026-014", WorkOrder(FIRST_REQUESTS))
print_summary("Bon de test", FakeOrder())
```

## Règle 2 — Étendre sans modifier, sans trahir le contrat (O et L)

Le budget dépend du type de bon. Une chaîne de `if` à modifier pour chaque nouveau type viole le principe ouvert-fermé. On range plutôt une **politique** par type dans un dictionnaire : une fonction qui rend le budget de ce type, en minutes.

- **Ouvert-fermé.** Ajouter le type « réglementaire » ajoute une fonction et une ligne, sans toucher aux deux autres.
- **Liskov.** Chaque politique respecte le même contrat : rendre une durée strictement positive.
- **Contrôle.** Une boucle vérifie le contrat sur toutes les politiques.

```python run
CORRECTIVE_MINUTES = 480
PREVENTIVE_MINUTES = 120
REGULATORY_MINUTES = 60


def corrective_budget():
    return CORRECTIVE_MINUTES


def preventive_budget():
    return PREVENTIVE_MINUTES


def regulatory_budget():
    """Added later: no existing function was modified."""
    return REGULATORY_MINUTES


POLICIES = {"correctif": corrective_budget, "préventif": preventive_budget}
POLICIES["réglementaire"] = regulatory_budget
for kind, policy in POLICIES.items():
    contract = "respecté" if policy() > 0 else "violé"
    print(f"Bon {kind} : {policy()} min, contrat {contract}")
```

## Règle 3 — Dépendre d'une abstraction injectée (D)

Le service d'application `RecordIntervention` note une intervention sur un bon. S'il ouvrait lui-même la base de données, il dépendrait de l'infrastructure, et chaque test aurait besoin d'une base. Ici, il est écrit comme une fonction, `record_intervention`.

- **Port.** Un **dépôt** range et retrouve les bons. Son interface, `WorkOrderRepository`, est un `Protocol` à deux méthodes, `get(order_id)` et `save(order)` : on l'appelle un **port**.
- **Adaptateur.** Un **adaptateur** réalise le port. `InMemoryWorkOrderRepository` range les bons dans un dictionnaire ; un adaptateur pour une base SQL (langage de requêtes structuré) suivra le même port.
- **Injection de dépendance.** Le dépôt est passé en paramètre au service, qui ne le crée jamais : on dit qu'il est **injecté**.

```python run
from typing import Protocol

BUDGET_MINUTES = 480
REQUESTS = (90, 150, 120, 180)


class WorkOrder:
    def __init__(self, order_id, budget_minutes):
        self.order_id = order_id
        self.budget_minutes = budget_minutes
        self.total_minutes = 0

    def add_intervention(self, minutes):
        new_total = self.total_minutes + minutes
        if new_total > self.budget_minutes:
            raise ValueError(f"{new_total} min > {self.budget_minutes} min")
        self.total_minutes = new_total


class WorkOrderRepository(Protocol):
    def get(self, order_id: str) -> WorkOrder: ...
    def save(self, order: WorkOrder) -> None: ...


class InMemoryWorkOrderRepository:
    def __init__(self):
        self._orders = {}

    def get(self, order_id):
        return self._orders[order_id]

    def save(self, order):
        self._orders[order.order_id] = order


def record_intervention(repository: WorkOrderRepository, order_id, minutes):
    """Application service: receives its repository, never builds it."""
    order = repository.get(order_id)
    order.add_intervention(minutes)
    repository.save(order)
    return order.total_minutes


repository = InMemoryWorkOrderRepository()
repository.save(WorkOrder("WO-2026-014", BUDGET_MINUTES))
for minutes in REQUESTS:
    try:
        total = record_intervention(repository, "WO-2026-014", minutes)
        print(f"{minutes} min notées, total {total} min")
    except ValueError as error:
        print(f"{minutes} min refusées : {error}")
```

## Règle 4 — La fabrique : une méthode de création que les sous-classes redéfinissent

Intention du GoF : définir une méthode qui crée un objet, et laisser les sous-classes décider de la classe ou des réglages de l'objet créé. Cette méthode s'appelle la **méthode de fabrique**.

- **Créateur.** Le guichet des bons, `WorkOrderDesk`, écrit une fois les étapes communes dans `open_order()` : numéroter, créer, annoncer. Il appelle `create()` sans savoir ce qu'elle fabrique.
- **Sous-classes.** `CorrectiveDesk` et `PreventiveDesk` redéfinissent seulement `create()`. La classe de base n'est jamais instanciée.
- **Fabrique simple.** La fonction `open_work_order` du cours sur les agrégats est une fabrique au sens du DDD (Domain-Driven Design) : une fonction qui rend un objet valide.

```python run
from dataclasses import dataclass

YEAR = 2026
CORRECTIVE_MINUTES = 480
PREVENTIVE_MINUTES = 120


@dataclass(frozen=True)
class WorkOrder:
    order_id: str
    kind: str
    budget_minutes: int


class WorkOrderDesk:
    """Creator: open_order() relies on the factory method create()."""

    def open_order(self, sequence):
        order = self.create(f"WO-{YEAR}-{sequence:03d}")
        print(f"{order.order_id} {order.kind}, "
              f"budget {order.budget_minutes} min")
        return order

    def create(self, order_id):
        raise NotImplementedError("chaque sous-classe crée son bon")


class CorrectiveDesk(WorkOrderDesk):
    def create(self, order_id):
        return WorkOrder(order_id, "correctif", CORRECTIVE_MINUTES)


class PreventiveDesk(WorkOrderDesk):
    def create(self, order_id):
        return WorkOrder(order_id, "préventif", PREVENTIVE_MINUTES)


CorrectiveDesk().open_order(14)
PreventiveDesk().open_order(15)
```

## Règle 5 — La fabrique abstraite : une famille d'objets cohérents

Chaque famille de machines a sa liste de contrôle et son kit de pièces détachées. Il ne faut jamais mélanger la liste d'une presse avec les pièces d'un tour.

- **Une fabrique par famille.** `PressKitFactory` et `LatheKitFactory` suivent le même `Protocol` à deux méthodes.
- **Cohérence.** Le client reçoit une seule fabrique, donc tous ses objets viennent de la même famille.
- **Coût.** Ajouter un troisième produit oblige à modifier toutes les fabriques.

```python run
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class SparePart:
    reference: str
    quantity: int


class MaintenanceKitFactory(Protocol):
    def checklist(self) -> tuple[str, ...]: ...
    def spare_parts(self) -> tuple[SparePart, ...]: ...


class PressKitFactory:
    def checklist(self):
        return ("pression hydraulique", "joints du vérin")

    def spare_parts(self):
        return (SparePart("JOINT-H12", 2),)


class LatheKitFactory:
    def checklist(self):
        return ("jeu de la broche", "lubrification")

    def spare_parts(self):
        return (SparePart("COURROIE-B40", 1),)


def prepare(machine, factory: MaintenanceKitFactory):
    checks = ", ".join(factory.checklist())
    parts = ", ".join(f"{p.quantity} × {p.reference}"
                      for p in factory.spare_parts())
    print(f"{machine} : contrôler {checks} ; sortir {parts}")


prepare("PRESSE-03", PressKitFactory())
prepare("TOUR-01", LatheKitFactory())
```

## Règle 6 — Le monteur : construire étape par étape, valider à la fin

Sur la tablette, le technicien remplit la demande champ par champ : machine, budget, priorité, pièces. Le **monteur** reçoit les champs un à un, puis `build()` vérifie l'ensemble et rend un objet-valeur figé.

- **Méthodes chaînées.** Chaque méthode rend le monteur, d'où `builder.for_machine(...).with_budget(...)`. C'est une forme simplifiée, sans le « directeur » du GoF.
- **Validation par une exception.** `build()` lève `ValueError` ; on n'utilise pas `assert`, que Python retire avec l'option `-O`.
- **Quand s'en passer.** Une `dataclass` avec des paramètres nommés suffit si tous les champs arrivent ensemble.

```python run
from dataclasses import dataclass

BUDGET_MINUTES = 480


@dataclass(frozen=True)
class WorkOrderRequest:
    machine: str
    budget_minutes: int
    priority: str


class WorkOrderRequestBuilder:
    def __init__(self):
        self._machine = None
        self._budget = 0
        self._priority = "normale"

    def for_machine(self, machine):
        self._machine = machine
        return self

    def with_budget(self, minutes):
        self._budget = minutes
        return self

    def urgent(self):
        self._priority = "haute"
        return self

    def build(self):
        if self._machine is None:
            raise ValueError("machine manquante")
        if self._budget <= 0:
            raise ValueError("le budget doit être positif")
        return WorkOrderRequest(self._machine, self._budget, self._priority)


request = (WorkOrderRequestBuilder().for_machine("PRESSE-03")
           .with_budget(BUDGET_MINUTES).urgent().build())
print(request)
try:
    WorkOrderRequestBuilder().with_budget(BUDGET_MINUTES).build()
except ValueError as error:
    print("Demande refusée :", error)
```

## Règle 7 — Le prototype : copier un modèle, puis changer ce qui diffère

Le contrôle mensuel de la presse est toujours le même. On garde un bon **modèle**, puis on le copie en changeant le numéro et la date.

- **Copie d'un objet figé.** `dataclasses.replace` rend une copie modifiée ; le modèle ne change pas.
- **Champs immuables.** Les étapes sont dans un `tuple`, donc la copie ne partage rien de modifiable.
- **Objet modifiable.** Sinon, on copie avec `copy.deepcopy` du module `copy` (voir le piège 2).

```python run
from dataclasses import dataclass, replace
from datetime import date

PREVENTIVE_MINUTES = 120


@dataclass(frozen=True)
class PreventiveOrder:
    order_id: str
    machine: str
    planned_on: date
    budget_minutes: int
    steps: tuple


TEMPLATE = PreventiveOrder("WO-MODELE", "PRESSE-03", date(2026, 1, 5),
                           PREVENTIVE_MINUTES,
                           ("graisser les glissières", "serrer les vis"))

december = replace(TEMPLATE, order_id="WO-2026-015",
                   planned_on=date(2026, 12, 7))
print(f"Copie : {december.order_id} le {december.planned_on:%d/%m/%Y}, "
      f"{len(december.steps)} étapes, {december.budget_minutes} min")
print("Modèle inchangé :", TEMPLATE.order_id)
```

## Règle 8 — Le singleton, et pourquoi l'éviter

Intention du GoF : une classe n'a qu'une instance, accessible de partout. On l'écrit en Python en redéfinissant `__new__`, qui crée l'objet avant `__init__`.

Le singleton est un **état global** : tous les appels partagent le même objet. Deux tests qui demandent un numéro se gênent alors, car le second voit le compteur du premier.

- **Symptôme.** Un test réussit seul et échoue après un autre.
- **Remède.** Créer une numérotation par usage et l'injecter (règle 3). Un module Python, chargé une seule fois, suffit pour une configuration en lecture seule.

```python run
from itertools import count

FIRST_SEQUENCE = 14


class SingletonNumbering:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.sequences = count(FIRST_SEQUENCE)
        return cls._instance

    def next_id(self):
        return f"WO-2026-{next(self.sequences):03d}"


class Numbering:
    """Injected: each user creates its own counter."""

    def __init__(self, first_sequence):
        self.sequences = count(first_sequence)

    def next_id(self):
        return f"WO-2026-{next(self.sequences):03d}"


print("Test A, singleton :", SingletonNumbering().next_id())
print("Test B, singleton :", SingletonNumbering().next_id())
print("Test A, injectée :", Numbering(FIRST_SEQUENCE).next_id())
print("Test B, injectée :", Numbering(FIRST_SEQUENCE).next_id())
```

**Ce que cela représente.**

- **Données.** Deux tests attendent chacun le premier numéro, de séquence $s_0 = 14$.
- **Méthode.** Le singleton garde le compteur entre les tests : le test B reçoit $s_1 = s_0 + 1 = 15$.
- **Résultat.** Avec le singleton, B obtient `WO-2026-015` au lieu de `WO-2026-014` ; avec l'injection, $s = 14$ pour chacun.
- **Interprétation.** L'ordre des tests change le résultat : c'est le défaut d'un état global.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Héritage et polymorphisme"] --> B["SOLID et création"]
    C["Entités et agrégats"] --> B
    B --> D["Patrons structurels"]
    D --> E["Patrons comportementaux"]
    E --> F["Architecture hexagonale"]
```

Le cours sur l'[héritage et le polymorphisme](../python/poo-heritage-polymorphisme.md) a donné `Protocol` et l'injection de dépendance. Le cours sur les [agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md) a donné le bon `WorkOrder` et sa fabrique : ce cours en fait des règles générales.

Le principe D annonce l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md) : le port `WorkOrderRepository` et ses adaptateurs. Le patron Adaptateur, dans le cours sur les [patrons structurels](design-patterns-structurels.md), en est la forme générale.

Le cours sur les [patrons comportementaux](design-patterns-comportementaux.md) reprend le principe ouvert-fermé avec la Stratégie. Les classes de ce cours se dessinent avec le [diagramme de classes UML](../uml/uml2-par-la-pratique.md).

# Exemple travaillé

Lundi 7 décembre 2026, la presse `PRESSE-03` tombe en panne. Le chef d'atelier ouvre un bon dans la GMAO. Suivons les objets créés.

**Étape 1 — Numéroter.** La numérotation injectée, partie de la séquence 14, rend `WO-2026-014`. Aucun singleton : un test peut en créer une autre, partie de 14 aussi.

**Étape 2 — Fabriquer.** Le guichet `CorrectiveDesk` (règle 4) crée le bon correctif. Sa méthode de fabrique fixe le budget à $B = 480$ min ; le reste du programme ne connaît pas ce nombre.

**Étape 3 — Préparer.** La `PressKitFactory` (règle 5) fournit la liste de contrôle et 2 joints `JOINT-H12`. Les pièces d'un tour ne peuvent pas s'y glisser.

**Étape 4 — Noter les interventions.** `RecordIntervention`, avec le dépôt injecté (règle 3), note 90, 150 puis 120 min. Une demande de 180 min arrive ensuite.

**Étape 5 — Clore.** Le chef d'atelier clôt le bon ; la racine publie l'événement `WorkOrderClosed`, comme dans le cours sur les agrégats.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$ et $d_4 = 180$ min.
- **Méthode.** On cumule les trois premières demandes, puis on teste la quatrième :

  $$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \text{ min}$$

  $$T + d_4 = 360 + 180 = 540 > 480$$

- **Résultat.** La demande de 180 min est refusée ; le total reste $T = 360$ min et le reste vaut $B - T = 480 - 360 = 120$ min.
- **Interprétation.** Les patrons de création n'ont rien changé aux règles du bon : ils ont seulement rangé à un seul endroit la façon de le créer.

Le programme de la règle 3 rejoue l'étape 4. L'exercice 3 rejoue les étapes 1, 2 et 4, avec un monteur à la place du guichet.

# Pièges classiques

> **Piège classique** : mettre des singletons partout. La numérotation, le dépôt et l'horloge deviennent des états globaux.
>
> Les tests se gênent : l'un reçoit `WO-2026-015` parce qu'un autre a déjà pris `WO-2026-014`.
>
> Moyen de détection : un test qui échoue selon l'ordre de lancement. Remède : créer l'objet une fois, au démarrage, et l'injecter.

> **Piège n°2** : copier un prototype modifiable avec une copie superficielle. `copy.copy` crée un nouvel objet, mais sa liste d'étapes est la même liste que celle du modèle.
>
> Ajouter une étape au bon de décembre l'ajoute aussi au modèle, puis à tous les bons suivants.
>
> Moyen de détection : le modèle change après une copie. Remède : champs immuables (`tuple`, `frozen=True`) et `dataclasses.replace`, ou `copy.deepcopy`.

> **Piège n°3** : ajouter un patron « au cas où ». Une fabrique abstraite pour un seul produit, ou un monteur pour deux champs, ajoute des classes sans rien régler.
>
> Le code grossit et le lecteur cherche une variation qui n'existe pas.
>
> Moyen de détection : nommer le principe SOLID que le patron protège ou le changement qu'il prépare. Si l'on ne sait pas le nommer, on garde la fonction simple.

# Exercices corrigés

Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Choisir le patron de création

L'équipe de la GMAO a quatre besoins de création :

- **Besoin a.** Créer un bon correctif ou préventif selon le type de panne, sans que le service connaisse les classes.
- **Besoin b.** Fournir pour chaque famille de machines une liste de contrôle et un kit de pièces qui vont ensemble.
- **Besoin c.** Recevoir une demande champ par champ depuis la tablette, puis la valider d'un bloc.
- **Besoin d.** Créer chaque mois le même bon préventif à partir d'un modèle.

1. Associez un patron de création à chaque besoin.
2. Écrivez une fonction de choix qui retrouve ces quatre réponses.

**Solution.**

Le besoin a relève de la fabrique, le besoin b de la fabrique abstraite, le besoin c du monteur et le besoin d du prototype. Aucun besoin ne demande une instance unique : le singleton n'est pas retenu.

::: demonstration

**Données.** Quatre besoins a, b, c et d, décrits par trois questions : plusieurs produits liés ? construction par étapes ? copie d'un modèle ?

**On cherche.** Le patron de création de chaque besoin.

**Raisonnement.** Raisonnement par disjonction de cas : on pose les trois questions dans l'ordre ; le premier « oui » donne le patron, et trois « non » mènent à la fabrique. Ces cas couvrent toutes les possibilités.

**Étape 1, les questions.** On applique les trois questions à chaque besoin.

:::: calcul Classement des quatre besoins
- [3] Besoin b : il crée deux produits liés, une liste et un kit ; la première question répond « oui », donc fabrique abstraite.
- [3] Besoin c : un seul produit, construit en plusieurs étapes ; la deuxième question répond « oui », donc monteur.
- [3] Besoin d : un seul produit, d'un coup, recopié d'un modèle ; la troisième question répond « oui », donc prototype.
- [4] Besoin a : un seul produit, d'un coup, sans modèle ; les trois questions répondent « non ». Le choix de la classe dépend du type de panne, donc fabrique.
- [1] Résultat : a, fabrique ; b, fabrique abstraite ; c, monteur ; d, prototype.

::::

**Étape 2, le singleton.** Aucun besoin ne demande une instance unique partagée ; or le singleton n'a pas d'autre intention, donc il n'est pas retenu.

**Conclusion.** Les 4 besoins se classent ainsi : fabrique (a), fabrique abstraite (b), monteur (c), prototype (d).

:::

```python run
NEEDS = {
    "a": (False, False, False),
    "b": (True, False, False),
    "c": (False, True, False),
    "d": (False, False, True),
}


def choose_pattern(related_products, step_by_step, from_model):
    if related_products:
        return "fabrique abstraite"
    if step_by_step:
        return "monteur"
    if from_model:
        return "prototype"
    return "fabrique"


for need, answers in NEEDS.items():
    print(f"Besoin {need} : {choose_pattern(*answers)}")
print(f"{len(NEEDS)} besoins classés")
```

## Exercice 2 — Un bon archivé est-il un bon de travail ?

Un développeur écrit `ArchivedWorkOrder`, sous-classe de `WorkOrder`, dont `add_intervention` lève toujours une exception. La fonction `top_up` ajoute 120 min à un bon qui en est à 360 min sur 480 min.

Le `WorkOrder` de l'exercice n'a pas de clôture. Son contrat dit : il accepte toute intervention $d$ telle que $T + d \leq B$.

1. Démontrez que `ArchivedWorkOrder` viole le principe de Liskov.
2. Proposez une correction.

**Solution.**

`top_up` réussit sur un `WorkOrder` : $360 + 120 = 480 \leq 480$. Elle échoue sur un `ArchivedWorkOrder` dans le même état. Le sous-type ne peut donc pas remplacer son type.

Correction : un bon archivé n'est pas un bon que l'on complète. On en fait une classe à part, sans méthode `add_intervention`, qui n'hérite pas de `WorkOrder`. Le client qui ajoute des interventions ne la reçoit jamais.

::: demonstration

**Données.** $B = 480$ min ; $T = 360$ min ; $d = 120$ min ; contrat : si $T + d \leq B$, l'ajout réussit.

**On cherche.** Une preuve que `ArchivedWorkOrder` n'est pas substituable à `WorkOrder`.

**Raisonnement.** Démonstration par l'absurde : supposons que `ArchivedWorkOrder` respecte le principe de Liskov, puis cherchons une contradiction.

**Étape 1, la supposition.** Supposons que `ArchivedWorkOrder` peut remplacer `WorkOrder` partout. Alors il respecte le contrat de `WorkOrder`, donc tout ajout avec $T + d \leq B$ doit réussir.

**Étape 2, le cas de `top_up`.** On vérifie la condition du contrat.

:::: calcul Condition du contrat
- [3] Total après ajout : on additionne le total courant et la demande.
- [4] Application numérique, en minutes :

  $$T + d = 360 + 120 = 480$$

- [4] On compare au budget : $480 \leq 480$ est vrai, l'égalité étant permise par $\leq$.
- [1] Résultat : $T + d \leq B$, donc le contrat exige que l'ajout réussisse.

::::

**Étape 3, la contradiction.** Or `ArchivedWorkOrder.add_intervention` lève toujours une exception, donc l'ajout échoue. Cela contredit l'étape 2.

**Étape 4, conclusion de l'absurde.** La supposition est fausse : `ArchivedWorkOrder` ne peut pas remplacer `WorkOrder`.

**Conclusion.** `ArchivedWorkOrder` viole le principe de Liskov : `top_up` amène un `WorkOrder` à 480 min, mais échoue sur le sous-type.

:::

```python run
BUDGET_MINUTES = 480
CURRENT_TOTAL = 360
TOP_UP_MINUTES = 120


class WorkOrder:
    def __init__(self, budget_minutes, total_minutes):
        self.budget_minutes = budget_minutes
        self.total_minutes = total_minutes

    def add_intervention(self, minutes):
        if self.total_minutes + minutes > self.budget_minutes:
            raise ValueError("budget dépassé")
        self.total_minutes += minutes


class ArchivedWorkOrder(WorkOrder):
    def add_intervention(self, minutes):
        raise ValueError("bon archivé")


def top_up(order):
    """Client written for any WorkOrder."""
    order.add_intervention(TOP_UP_MINUTES)
    return order.total_minutes


for kind in (WorkOrder, ArchivedWorkOrder):
    order = kind(BUDGET_MINUTES, CURRENT_TOTAL)
    try:
        print(f"{kind.__name__} : total {top_up(order)} min")
    except ValueError as error:
        print(f"{kind.__name__} : échec, {error}")
```

## Exercice 3 — Ouvrir et remplir le bon de la presse (exercice pivot : monteur, fabrique et injection)

On rejoue la journée du 7 décembre 2026. La numérotation injectée part de la séquence 14. Un monteur construit le bon de `PRESSE-03` avec un budget de 480 min.

1. Construisez le bon, puis notez 90, 150, 120 et 180 min. Donnez le total et le reste.
2. Démontrez que le monteur ne rend jamais un bon sans machine ou de budget nul.
3. Écrivez trois tests, sans base de données ni singleton.

**Solution.**

Le bon reçoit le numéro `WO-2026-014`. Les trois premières interventions donnent 360 min ; celle de 180 min est refusée, car $360 + 180 = 540 > 480$. Il reste 120 min.

`build()` contrôle la machine et le budget avant de créer l'objet : un bon invalide n'existe jamais. Chaque test crée sa propre numérotation, donc l'ordre des tests ne change rien.

::: demonstration

**Données.** Séquence de départ $s_0 = 14$ ; $B = 480$ min ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$, $d_4 = 180$ min.

**On cherche.** Le numéro, le total $T$ et le reste $B - T$ ; puis une preuve que `build()` ne rend qu'un bon valide.

**Raisonnement.** Démonstration directe : on suit le code de `build()` et de `add_intervention`, instruction par instruction.

**Étape 1, le numéro.** La numérotation formate la séquence sur trois chiffres : 14 s'écrit `014`, donc le numéro est `WO-2026-014`.

**Étape 2, la validité.** `build()` teste d'abord la machine, puis le budget. Si la machine manque ou si $B \leq 0$, elle lève `ValueError` et ne crée aucun bon. Donc tout bon rendu a une machine et un budget $B > 0$.

**Étape 3, les totaux.** On applique la règle d'ajout : accepté si $T + d \leq B$.

:::: calcul Totaux successifs
- [3] Première demande : $0 + 90 = 90$ et $90 \leq 480$, acceptée.
- [3] Deuxième demande : $90 + 150 = 240$ et $240 \leq 480$, acceptée.
- [3] Troisième demande : $240 + 120 = 360$ et $360 \leq 480$, acceptée.
- [4] Quatrième demande : $360 + 180 = 540$ et $540 > 480$, refusée ; le total ne change pas.
- [4] Reste : différence entre le budget et le total.

  $$B - T = 480 - 360 = 120 \text{ min}$$

- [1] Résultat : $T = 360$ min, reste 120 min.

::::

**Conclusion.** Le bon `WO-2026-014` totalise 360 min, il reste 120 min, et le monteur refuse tout bon sans machine ou de budget nul.

:::

```python run
from itertools import count

BUDGET_MINUTES = 480
FIRST_SEQUENCE = 14
REQUESTS = (90, 150, 120, 180)
EXPECTED_TOTAL = 360


class WorkOrder:
    def __init__(self, order_id, machine, budget_minutes):
        self.order_id = order_id
        self.machine = machine
        self.budget_minutes = budget_minutes
        self.total_minutes = 0

    def add_intervention(self, minutes):
        new_total = self.total_minutes + minutes
        if new_total > self.budget_minutes:
            raise ValueError(f"{new_total} min > {self.budget_minutes} min")
        self.total_minutes = new_total


class WorkOrderBuilder:
    def __init__(self, sequences):
        self._sequences = sequences
        self._machine = None
        self._budget = 0

    def for_machine(self, machine):
        self._machine = machine
        return self

    def with_budget(self, minutes):
        self._budget = minutes
        return self

    def build(self):
        if self._machine is None or self._budget <= 0:
            raise ValueError("machine et budget positif obligatoires")
        order_id = f"WO-2026-{next(self._sequences):03d}"
        return WorkOrder(order_id, self._machine, self._budget)


def press_order(budget=BUDGET_MINUTES):
    builder = WorkOrderBuilder(count(FIRST_SEQUENCE))
    return builder.for_machine("PRESSE-03").with_budget(budget).build()


def fill(order):
    for minutes in REQUESTS:
        try:
            order.add_intervention(minutes)
        except ValueError:
            pass
    return order


def test_first_number():
    assert press_order().order_id == "WO-2026-014"


def test_total_and_refusal():
    assert fill(press_order()).total_minutes == EXPECTED_TOTAL


def test_zero_budget_refused():
    try:
        press_order(budget=0)
    except ValueError:
        return
    raise AssertionError("un budget nul aurait dû être refusé")


TESTS = (test_first_number, test_total_and_refusal, test_zero_budget_refused)
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis")
order = fill(press_order())
print(f"{order.order_id} : total {order.total_minutes} min, "
      f"reste {order.budget_minutes - order.total_minutes} min")
```

# Ce qu'il faut retenir

- Un patron de conception est une solution nommée à un problème qui revient ; le GoF en décrit 23 (1994), en trois familles.

- SOLID : responsabilité unique, ouvert-fermé, substitution de Liskov, ségrégation des interfaces, inversion des dépendances.

- Un patron se justifie par le principe qu'il protège ou par le changement qu'il prépare ; sinon, une fonction simple suffit.

- Fabrique : une méthode de création que l'on remplace. Fabrique abstraite : une famille d'objets cohérents.

- Monteur : construction étape par étape, validation dans `build()`. Prototype : copie d'un modèle, `dataclasses.replace`.

- Le singleton est un état global : on lui préfère un objet créé au démarrage et injecté.

  - $\boldsymbol{T = 90 + 150 + 120 = 360 \leq 480}$ min, quel que soit le patron qui a créé le bon

# Récapitulatif / antisèche

| Ce que je veux faire | Principe ou patron | Section |
|---|---|---|
| Séparer le calcul et l'affichage | responsabilité unique (S) | Règle 1 |
| Ne montrer au client que ce qu'il utilise | ségrégation des interfaces (I), `Protocol` | Règle 1 |
| Ajouter un type de bon sans modifier l'existant | ouvert-fermé (O) | Règle 2 |
| Garantir qu'un sous-type remplace son type | substitution de Liskov (L) | Règle 2, exercice 2 |
| Tester sans base de données | inversion des dépendances (D), injection | Règle 3 |
| Choisir l'objet créé sans changer le client | fabrique | Règle 4 |
| Créer des objets qui vont ensemble | fabrique abstraite | Règle 5 |
| Construire champ par champ, valider à la fin | monteur | Règle 6, exercice 3 |
| Recopier un modèle | prototype, `dataclasses.replace` | Règle 7 |
| Partager une seule instance | singleton, à remplacer par une injection | Règle 8, piège 1 |

# Ressources et liens

- [Gamma, Helm, Johnson et Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (InformIT)](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610)
- [Refactoring.Guru, les patrons de création, en français](https://refactoring.guru/fr/design-patterns/creational-patterns)
- [Refactoring.Guru, Fabrique](https://refactoring.guru/fr/design-patterns/factory-method) ; [Fabrique abstraite](https://refactoring.guru/fr/design-patterns/abstract-factory) ; [Monteur](https://refactoring.guru/fr/design-patterns/builder) ; [Prototype](https://refactoring.guru/fr/design-patterns/prototype) ; [Singleton](https://refactoring.guru/fr/design-patterns/singleton)
- [Martin Fowler, *Inversion of Control Containers and the Dependency Injection pattern* (2004)](https://martinfowler.com/articles/injection.html)
- [PEP 544, *Protocols: Structural subtyping (static duck typing)*](https://peps.python.org/pep-0544/)
- [Documentation Python : `typing`, annotations de type](https://docs.python.org/fr/3/library/typing.html)
- [Documentation Python : `dataclasses`, dont `replace`](https://docs.python.org/fr/3/library/dataclasses.html)
- [Documentation Python : `copy`, copies superficielles et profondes](https://docs.python.org/fr/3/library/copy.html)
