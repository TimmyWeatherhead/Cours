---
id: Timmy-INF-PYT-PHER-001
titre: Héritage, polymorphisme et protocoles en Python
niveau: intermediaire
classe: BAC+1
tags: [but-informatique, python, poo, heritage, polymorphisme, composition, protocole, injection-de-dependance, ddd]
ordre: 2
resume: Une classe fille hérite de sa classe mère, la complète et redéfinit ses méthodes ; le polymorphisme laisse un même appel choisir la bonne méthode. Ce cours apprend aussi à préférer la composition, à décrire un rôle par un protocole et à injecter les dépendances, sur le bon de travail de la GMAO.
---

> **Fil rouge (programmation orientée objet en Python)** · **Référentiel : documentation officielle de Python 3 ; PEP (proposition d'amélioration de Python) 544, *Protocols* (2017) ; Gamma, Helm, Johnson et Vlissides, *Design Patterns* (1994)** · **Vient de** : [Programmation orientée objet en Python](poo.md) · **Sert à** : [Langage de modélisation unifié (UML) 2 : les diagrammes de structure](../uml/uml2-par-la-pratique.md), [Patrons de conception](../design-patterns/design-patterns.md), [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md), [Les tests d'abord](../conception-logicielle/tests-d-abord.md), [Architecture hexagonale](../conception-logicielle/architecture-hexagonale.md)
>
> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 1 « Développer des applications informatiques simples » ; apprentissages critiques « AC11.01 : Implémenter des conceptions simples » et « AC11.02 : Élaborer des conceptions simples » ; ressources R2.01 « Développement orienté objets » et R2.03 « Qualité de développement » (semestre 2)

# Ce que la notion représente

## Le problème : trois sortes d'interventions

Le [cours précédent](poo.md) a écrit la classe `Duration`, un objet-valeur en minutes entières. Dans la gestion de maintenance assistée par ordinateur (GMAO) de l'atelier, le bon de travail `WO-2026-014` de la presse `PRESSE-03` reçoit trois interventions de nature différente.

- **Préventive, 90 min.** Vidange et changement du filtre : il faut le kit `KIT-FILTRE-12`.
- **Corrective, 150 min.** Remplacement d'un joint qui fuit : il faut le joint `JOINT-40`.
- **Inspection, 120 min.** Contrôle visuel : aucune pièce détachée.

Les trois ont une durée et se notent de la même façon. Elles diffèrent par les pièces demandées au magasin. Trois classes sans lien répéteraient le code commun ; une seule classe remplie de `if` mélangerait les trois métiers.

## Héritage : une classe fille reprend sa classe mère

L'**héritage** est la relation entre deux classes où la **classe fille** (ou sous-classe) reçoit tous les attributs et toutes les méthodes de la **classe mère** (ou superclasse). On l'écrit `class PreventiveIntervention(Intervention):`.

La classe fille peut faire trois choses :

- **Ajouter.** Elle définit des attributs ou des méthodes que la mère n'a pas.
- **Redéfinir.** Elle écrit une méthode du même nom que celle de la mère : c'est la sienne qui s'exécute.
- **Étendre.** Elle redéfinit la méthode, mais appelle d'abord celle de la mère par `super()`.

L'héritage exprime la relation « **est un** » : une intervention préventive **est une** intervention. Le diagramme de classes la dessine par une flèche à pointe triangulaire, la **généralisation**.

## Polymorphisme : un même appel, plusieurs comportements

Le bon de travail demande à chaque intervention ses pièces, par le même appel `intervention.spare_parts()`. Il ne connaît pas la classe exacte de l'objet : Python cherche la méthode dans cette classe au moment de l'appel.

Le **polymorphisme** est la propriété d'un appel de méthode qui exécute un code différent selon la classe de l'objet qui le reçoit. Le mot vient du grec : « plusieurs formes ».

En Python, il suffit que l'objet possède la méthode appelée, même sans mère commune : c'est le **typage canard** (*duck typing*). Un **protocole** (`typing.Protocol`, PEP 544) écrit cette attente noir sur blanc.

## Composition : un objet en contient d'autres

Le bon de travail **a des** interventions ; il n'**est pas** une liste d'interventions. La **composition** est la relation où un objet garde d'autres objets dans ses attributs et leur délègue une partie du travail.

Le livre *Design Patterns* de Gamma, Helm, Johnson et Vlissides (1994) en fait une règle : « préférez la composition d'objets à l'héritage de classes ». Ce cours montre pourquoi, sur le budget de 480 min du bon.

# Les règles et les outils

## Règle 1 — La classe fille hérite, ajoute, et appelle sa mère par `super()`

Le domaine Maintenance refuse deux choses : dépasser le budget, et toucher un bon clos. On écrit une classe mère `DomainError` pour toutes les erreurs du domaine, puis une fille par refus.

- **`super().__init__(message)`.** La fille appelle le constructeur de sa mère, qui range le message, puis ajoute ses propres attributs.
- **`issubclass(Fille, Mere)`.** Vrai si la première classe hérite de la seconde ; `isinstance(obj, Mere)` fait de même pour un objet.
- **`except DomainError`.** Une seule clause attrape toutes les erreurs filles : c'est déjà du polymorphisme.

```python run
BUDGET_MINUTES = 480
REQUESTED_TOTAL = 540


class DomainError(Exception):
    """Base class of every error raised by the Maintenance domain."""


class BudgetExceededError(DomainError):
    def __init__(self, requested_total, budget):
        super().__init__(f"{requested_total} min > {budget} min")
        self.requested_total = requested_total


class WorkOrderClosedError(DomainError):
    def __init__(self, order_id):
        super().__init__(f"le bon {order_id} est clos")
        self.order_id = order_id


errors = (BudgetExceededError(REQUESTED_TOTAL, BUDGET_MINUTES),
          WorkOrderClosedError("WO-2026-014"))
for error in errors:
    try:
        raise error
    except DomainError as caught:
        print(f"{type(caught).__name__} attrapée : {caught}")
is_child = issubclass(BudgetExceededError, DomainError)
print("Est une DomainError :", "oui" if is_child else "non")
```

Les deux erreurs passent par la même clause `except DomainError` : le service d'application n'en écrit qu'une pour toutes les erreurs du métier, présentes et futures.

## Règle 2 — Redéfinir une méthode donne le polymorphisme

La classe mère `Intervention` porte la durée et deux méthodes : `spare_parts()`, qui ne rend aucune pièce, et `describe()`. Chaque fille redéfinit ce qui la distingue.

- **Redéfinir.** `PreventiveIntervention` rend le kit filtre, `CorrectiveIntervention` rend le joint.
- **Hériter tel quel.** `Inspection` ne redéfinit rien : elle garde la méthode de la mère, sans pièce.
- **Étendre.** `describe()` de la fille appelle `super().describe()`, puis ajoute le genre de l'intervention.

Les filles d'un objet-valeur figé portent aussi `@dataclass(frozen=True)` : elles restent figées.

```python run
from dataclasses import dataclass


@dataclass(frozen=True)
class Intervention:
    minutes: int

    def spare_parts(self):
        return ()

    def describe(self):
        return f"{self.minutes} min"


@dataclass(frozen=True)
class PreventiveIntervention(Intervention):
    def spare_parts(self):
        return ("KIT-FILTRE-12",)

    def describe(self):
        return super().describe() + ", préventive"


@dataclass(frozen=True)
class CorrectiveIntervention(Intervention):
    def spare_parts(self):
        return ("JOINT-40",)

    def describe(self):
        return super().describe() + ", corrective"


@dataclass(frozen=True)
class Inspection(Intervention):
    pass


day = (PreventiveIntervention(90), CorrectiveIntervention(150),
       Inspection(120))
for intervention in day:
    parts = ", ".join(intervention.spare_parts()) or "aucune"
    print(f"{intervention.describe()} ; pièces : {parts}")
```

**Ce que cela représente.**

- **Données.** Trois objets de trois classes filles, rangés dans un même tuple.
- **Méthode.** La boucle fait le même appel sur chacun ; Python prend la méthode de la classe de l'objet, sinon celle de la mère. On compte les pièces : $n = n_1 + n_2 + n_3$.
- **Résultat.** $n = 1 + 1 + 0 = 2$ pièces : le kit filtre et le joint ; l'inspection n'en demande aucune.
- **Interprétation.** Une quatrième sorte d'intervention ne change pas la boucle : on écrit une classe fille de plus.

## Règle 3 — « Est un » s'écrit par héritage, « a un » par composition

Hériter d'une classe, c'est recevoir **toutes** ses méthodes, y compris celles qui contournent nos règles. Un bon qui hérite de `list` reçoit `append` et `extend`, qui ignorent le budget.

La composition ne montre que ce que l'on choisit. Le bon garde sa liste dans un attribut privé `_interventions`. Une intervention n'entre que par `add_intervention`, qui vérifie l'invariant :

$$T + d \leq B$$

où $T$ est le total déjà noté, $d$ la durée demandée et $B$ le budget, en minutes.

```python run
BUDGET_MINUTES = 480
FIRST_REQUESTS = (90, 150, 120)
OVER_BUDGET_REQUEST = 180


class WorkOrderAsList(list):
    """Wrong design: a work order IS a list, so append is public."""


class WorkOrder:
    """Right design: a work order HAS interventions."""

    def __init__(self, budget_minutes):
        self.budget_minutes = budget_minutes
        self._interventions = []

    def total(self):
        return sum(self._interventions)

    def add_intervention(self, minutes):
        new_total = self.total() + minutes
        if new_total > self.budget_minutes:
            raise ValueError(f"{new_total} min > {self.budget_minutes} min")
        self._interventions.append(minutes)


wrong = WorkOrderAsList(FIRST_REQUESTS)
wrong.append(OVER_BUDGET_REQUEST)
print(f"Héritage de list : {sum(wrong)} min acceptées")
right = WorkOrder(BUDGET_MINUTES)
for minutes in FIRST_REQUESTS:
    right.add_intervention(minutes)
try:
    right.add_intervention(OVER_BUDGET_REQUEST)
except ValueError as error:
    print("Composition : ajout refusé,", error)
print(f"Composition : total {right.total()} min")
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; durées 90, 150 et 120 min, puis une demande de 180 min.
- **Méthode.** On additionne les durées, puis on ajoute la demande :

  $$T + d = (90 + 150 + 120) + 180 = 360 + 180 = 540$$

- **Résultat.** L'héritage accepte 540 min, alors que $540 > 480$ ; la composition refuse et reste à $T = 360$ min.
- **Interprétation.** Le bon n'**est pas** une liste : il **a des** interventions, donc composition.

Le test tient en une phrase. Si « un X **est un** Y » est vrai et que **toutes** les opérations de Y ont un sens pour X, l'héritage convient. Sinon, X **a un** Y : composition.

Ce test suit le **principe de substitution de Liskov** (Barbara Liskov, 1987). Un objet de la classe fille doit pouvoir remplacer un objet de la mère sans casser le programme. Un bon qui refuserait `append` ne remplacerait pas une liste.

## Règle 4 — Un protocole décrit un rôle, et le service le reçoit par injection

Le service `RecordIntervention` charge un bon, le modifie, puis l'enregistre. Peu lui importe où : un dictionnaire pendant les tests, une base SQL (langage de requêtes structuré) en production. Il attend un **rôle** : savoir faire `get` et `save`.

Un **protocole** est une classe qui hérite de `typing.Protocol` et liste les méthodes d'un rôle, sans les écrire. Tout objet qui possède ces méthodes le **satisfait**, sans en hériter : c'est le **typage structurel** de la PEP 544, disponible depuis Python `3.8`.

L'**injection de dépendance** consiste à **recevoir** l'objet dont on a besoin en paramètre du constructeur, au lieu de le créer. Martin Fowler a nommé ce motif en 2004 ; il ne demande aucune bibliothèque.

- **Le port.** Le protocole `WorkOrderRepository` ; en [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), on l'appelle un port.
- **L'adaptateur.** `InMemoryWorkOrderRepository` le satisfait avec un dictionnaire, sans écrire `(WorkOrderRepository)` dans sa déclaration.
- **L'injection.** Le service reçoit le dépôt ; en production, on lui passe l'adaptateur [SQL](../bases-de-donnees/bases-relationnelles-sql.md), sans changer une ligne du domaine.

Les **annotations de type** (`order_id: str`, `-> None`) viennent de la PEP 484 (Python `3.5`). Python ne les vérifie pas à l'exécution : un outil comme mypy les contrôle avant. `@runtime_checkable` autorise `isinstance`, qui teste alors la seule présence des méthodes.

```python run
from typing import Protocol, runtime_checkable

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
            raise ValueError(f"total demandé {new_total} min")
        self.total_minutes = new_total


@runtime_checkable
class WorkOrderRepository(Protocol):
    """Port: what the service needs, nothing about storage."""

    def get(self, order_id: str) -> WorkOrder: ...

    def save(self, order: WorkOrder) -> None: ...


class InMemoryWorkOrderRepository:
    """Adapter: satisfies the port without inheriting from it."""

    def __init__(self):
        self._orders = {}

    def get(self, order_id: str) -> WorkOrder:
        return self._orders[order_id]

    def save(self, order: WorkOrder) -> None:
        self._orders[order.order_id] = order


class RecordIntervention:
    """Application service: the repository is injected."""

    def __init__(self, repository: WorkOrderRepository):
        self._repository = repository

    def execute(self, order_id: str, minutes: int) -> int:
        order = self._repository.get(order_id)
        order.add_intervention(minutes)
        self._repository.save(order)
        return order.total_minutes


repository = InMemoryWorkOrderRepository()
is_port = isinstance(repository, WorkOrderRepository)
print("Le dépôt satisfait le port :", "oui" if is_port else "non")
repository.save(WorkOrder("WO-2026-014", BUDGET_MINUTES))
record = RecordIntervention(repository)
for minutes in REQUESTS:
    try:
        total = record.execute("WO-2026-014", minutes)
        print(f"{minutes} min noté, total {total} min")
    except ValueError as error:
        print(f"{minutes} min refusé : {error}")
```

## Règle 5 — Les méthodes spéciales branchent l'objet sur la syntaxe de Python

Une **méthode spéciale** a un nom entouré de deux tirets bas, comme `__add__`. Python l'appelle tout seul quand on utilise un opérateur ou une fonction native.

| Méthode | Déclenchée par | Usage dans la GMAO |
|---|---|---|
| `__repr__` | `repr(obj)`, console, listes | `Duration(minutes=90)`, écrit par `@dataclass` |
| `__str__` | `print(obj)`, `str(obj)` | `90 min`, pour l'affichage |
| `__eq__` | `a == b` | deux durées de 90 min sont égales |
| `__lt__`, `__le__`… | `<`, `<=`, `sorted`, `max` | `@dataclass(order=True)` compare les durées |
| `__add__` | `a + b` | additionner deux durées |
| `__len__` | `len(obj)` | nombre d'interventions du bon |
| `__iter__` | boucle `for`, `sum`, `max` | parcourir les interventions du bon |
| `__contains__` | `x in obj` | une durée figure-t-elle sur le bon ? |

`__str__` sert l'utilisateur ; `__repr__` sert le programmeur et lève toute ambiguïté. Ici, `__iter__` parcourt une copie : on lit les interventions sans pouvoir en ajouter. Sans `__contains__`, l'opérateur `in` se rabat sur `__iter__` et `__eq__`.

```python run
from dataclasses import dataclass

DURATIONS = (90, 150, 120)


@dataclass(frozen=True, order=True)
class Duration:
    minutes: int

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)

    def __str__(self):
        return f"{self.minutes} min"


class WorkOrder:
    def __init__(self, durations):
        self._interventions = list(durations)

    def __len__(self):
        return len(self._interventions)

    def __iter__(self):
        return iter(tuple(self._interventions))


order = WorkOrder(Duration(minutes) for minutes in DURATIONS)
print("repr :", repr(Duration(90)), "; str :", Duration(90))
print("Nombre d'interventions :", len(order))
print("Total :", sum(order, Duration(0)))
print("La plus longue :", max(order))
found = Duration(150) in order
print("150 min sur le bon :", "oui" if found else "non")
```

**Ce que cela représente.**

- **Données.** Trois durées de 90, 150 et 120 min sur le bon.
- **Méthode.** `sum` part de `Duration(0)` et appelle `__add__` trois fois ; `max` compare par `__lt__` :

  $$0 + 90 + 150 + 120 = 360$$

- **Résultat.** Total de 360 min, plus longue intervention $\max(90\,;\,150\,;\,120) = 150$ min, et `len(order)` vaut 3.
- **Interprétation.** Le bon se lit comme une collection Python, sans exposer sa liste interne.

## Approfondissement : héritage multiple et ordre de résolution

Une classe peut hériter de plusieurs mères : `class Lubrication(PreventiveIntervention, ElectricalWork):`. Python cherche alors une méthode dans l'ordre de résolution des méthodes (MRO), lisible dans `Classe.__mro__`.

Cet ordre est calculé par la **linéarisation C3**. Ce n'est **pas** un parcours en profondeur « de gauche à droite puis vers le haut » : une mère commune passe **après** toutes ses filles. `super()` suit le même ordre, et chaque classe appelle ainsi la suivante une seule fois.

```python run
class Intervention:
    def describe(self):
        return ["intervention"]


class PreventiveIntervention(Intervention):
    def describe(self):
        return ["préventive"] + super().describe()


class ElectricalWork(Intervention):
    def describe(self):
        return ["électrique"] + super().describe()


class Lubrication(PreventiveIntervention, ElectricalWork):
    pass


print("MRO :", [cls.__name__ for cls in Lubrication.__mro__])
print("describe :", Lubrication().describe())
```

Un parcours en profondeur aurait visité `Intervention` avant `ElectricalWork`. La linéarisation C3 la place après ses deux filles. Gardez l'héritage multiple pour de petites classes sans état ; le plus souvent, la composition se lit mieux.

# Le lien dans le fil rouge

```mermaid
classDiagram
    direction TB
    class WorkOrder {
        -_interventions
        +add_intervention(i)
    }
    class Intervention {
        +minutes
        +spare_parts()
    }
    class WorkOrderRepository {
        <<protocol>>
        +get(order_id)
        +save(order)
    }
    WorkOrder *-- Intervention
    Intervention <|-- PreventiveIntervention
    Intervention <|-- CorrectiveIntervention
    Intervention <|-- Inspection
    WorkOrderRepository <|.. InMemoryWorkOrderRepository
    RecordIntervention --> WorkOrderRepository
```

**Sur le schéma.**

- **Losange plein.** Composition : le bon de travail possède ses interventions.
- **Triangles pleins.** Héritage : les trois classes filles sont des interventions.
- **Triangle en pointillés.** Réalisation : le dépôt en mémoire satisfait le protocole `WorkOrderRepository`.
- **Flèche simple.** Le service `RecordIntervention` dépend du protocole, jamais de l'adaptateur.
- **Interprétation.** Chaque relation du cours a sa notation, que le cours [UML 2](../uml/uml2-par-la-pratique.md) détaille.

Le [cours de programmation orientée objet](poo.md) a donné les classes, l'encapsulation et l'objet-valeur `Duration`. Ce cours relie ces classes entre elles.

La composition devient la **racine d'un agrégat** dans [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md). Le protocole et l'injection reviennent dans les [tests d'abord](../conception-logicielle/tests-d-abord.md), avec un faux dépôt.

Les [patrons de conception](../design-patterns/design-patterns.md) s'appuient sur ces trois outils. Le patron Stratégie des [patrons comportementaux](../design-patterns/design-patterns-comportementaux.md) remplace l'héritage par la composition.

# Exemple travaillé

En fin de journée, le chef d'atelier veut la liste des pièces à sortir du magasin pour le bon `WO-2026-014`. Une quatrième intervention, corrective, de 180 min, est arrivée en dernier.

**Étape 1 — Brancher le service.** On range le bon vide de 480 min dans le dépôt en mémoire, puis on **injecte** ce dépôt dans `RecordIntervention`.

**Étape 2 — Noter les interventions.** Le bon accepte la préventive, la corrective et l'inspection :

$$T = 90 + 150 + 120 = 360 \leq 480$$

**Étape 3 — Refuser la quatrième.** Le nouveau total serait $T + d = 360 + 180 = 540$ min, et $540 > 480$. Le bon lève `BudgetExceededError`, que le service attrape comme une `DomainError`.

**Étape 4 — Demander les pièces.** Le bon appelle `spare_parts()` sur chaque intervention, sans tester sa classe. Le polymorphisme rend le kit filtre, le joint, puis rien.

Le programme de la règle 2 rend ces pièces, celui de la règle 4 rejoue les quatre demandes. Mis bout à bout, ils donnent la journée entière.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; interventions de 90, 150, 120 puis 180 min.
- **Méthode.** On cumule les ajouts acceptés, puis on teste la quatrième demande :

  $$T + d = 360 + 180 = 540 > 480$$

- **Résultat.** Total $T = 360$ min, reste $B - T = 480 - 360 = 120$ min, deux pièces : `KIT-FILTRE-12` et `JOINT-40`.
- **Interprétation.** Le service ne connaît ni la classe des interventions ni le stockage : héritage, composition et injection travaillent ensemble.

# Pièges classiques

> **Piège classique** : hériter d'une collection pour « gagner du temps ». `class WorkOrder(list)` reçoit `append`, et `order.append(180)` porte le total à 540 min sans contrôle.
>
> Moyen de détection : dites la phrase « un bon de travail **est une** liste ». Si elle sonne faux, passez à la composition, avec une liste privée.

> **Piège n°2** : redéfinir `__init__` dans la classe fille sans appeler `super().__init__(...)`. Les attributs posés par la mère n'existent pas.
>
> Un chef d'équipe `LeadTechnician(Technician)` qui ne range que son équipe n'a pas de badge : `lead.badge` lève `AttributeError`, loin de la cause.
>
> Moyen de détection : le `__init__` d'une classe fille commence par `super().__init__(...)`, sauf raison écrite en commentaire.

> **Piège n°3** : tester la classe au lieu d'appeler la méthode. Une fonction enchaîne `if isinstance(i, PreventiveIntervention): … elif isinstance(i, CorrectiveIntervention): …`.
>
> La nouvelle classe `Inspection` n'entre dans aucune branche : la fonction l'oublie sans le dire.
>
> Moyen de détection : une suite de `isinstance` sur des classes sœurs se remplace par une méthode redéfinie dans chaque fille.

> **Piège n°4** : créer la dépendance dans le constructeur, par `self._repository = SqlWorkOrderRepository()`. Le service ne se teste plus sans base de données.
>
> Moyen de détection : le constructeur d'un service n'appelle aucune classe d'infrastructure ; il reçoit ses dépendances en paramètres.

# Exercices corrigés

Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Est un, a un, ou sait faire ?

La GMAO contient quatre couples de classes :

- `BudgetExceededError` et `DomainError` ;
- `WorkOrder` et `Intervention` ;
- `CorrectiveIntervention` et `Intervention` ;
- `InMemoryWorkOrderRepository` et `WorkOrderRepository`.

1. Pour chaque couple, choisissez la relation : héritage, composition, ou protocole satisfait.
2. Vérifiez en Python les deux relations d'héritage avec `issubclass`.

**Solution.**

`BudgetExceededError` **est une** `DomainError`, et `CorrectiveIntervention` **est une** `Intervention` : héritage. `WorkOrder` **a des** interventions : composition.

`InMemoryWorkOrderRepository` **sait faire** `get` et `save`, sans être de la famille du port : il satisfait le protocole `WorkOrderRepository`.

::: demonstration

**Données.** Quatre couples de classes $(X, Y)$ et le critère de la règle 3.

**On cherche.** La relation de chaque couple.

**Raisonnement.** Raisonnement par disjonction de cas. Soit X est un Y, soit X contient un Y, soit X possède seulement les méthodes de Y : ces trois cas couvrent les relations du cours.

**Étape 1, le critère.** On dit la phrase « un X est un Y » ; si elle est vraie et que toutes les opérations de Y ont un sens pour X, c'est l'héritage.

**Étape 2, les trois cas.** On applique le critère à chaque couple.

:::: calcul Classement des quatre couples
- [3] Cas « est un » : un refus de budget est une erreur du domaine, une intervention corrective est une intervention.
- [4] Vérification par Liskov : partout où le code attend une `DomainError`, une `BudgetExceededError` convient ; de même pour l'intervention.
- [3] Cas « a un » : un bon de travail contient des interventions, il n'en est pas une.
- [4] Le bon a un budget et un identifiant, qu'une intervention n'a pas : « un bon est une intervention » est faux, donc composition.
- [3] Cas « sait faire » : le dépôt en mémoire possède `get` et `save` sans hériter du port.
- [4] Le typage structurel de la PEP 544 suffit : la déclaration du dépôt ne nomme pas `WorkOrderRepository`.
- [1] Résultat : $2$ héritages, $1$ composition, $1$ protocole satisfait, soit $2 + 1 + 1 = 4$ couples.

::::

**Conclusion.** Il y a 2 relations d'héritage, 1 composition et 1 protocole satisfait ; `issubclass` le confirme pour les 2 héritages.

:::

```python run
class DomainError(Exception):
    pass


class BudgetExceededError(DomainError):
    pass


class Intervention:
    pass


class CorrectiveIntervention(Intervention):
    pass


class WorkOrder:
    def __init__(self):
        self._interventions = [CorrectiveIntervention()]


class InMemoryWorkOrderRepository:
    def get(self, order_id): ...

    def save(self, order): ...


checks = (issubclass(BudgetExceededError, DomainError),
          issubclass(CorrectiveIntervention, Intervention))
print("Héritages vérifiés :", sum(checks), "sur 2")
is_child = issubclass(WorkOrder, Intervention)
print("WorkOrder hérite d'Intervention :", "oui" if is_child else "non")
has_all = all(hasattr(InMemoryWorkOrderRepository, name)
              for name in ("get", "save"))
print("Le dépôt sait faire get et save :", "oui" if has_all else "non")
```

## Exercice 2 — Pourquoi le bon ne doit pas hériter de `list`

Un collègue propose `class WorkOrder(list)`, avec une méthode `add_intervention` qui vérifie le budget de 480 min. Le bon contient déjà 90, 150 et 120 min.

1. Montrez qu'un autre appel permet quand même d'ajouter 180 min.
2. Démontrez que cette conception ne peut pas garantir l'invariant $T \leq B$.
3. Réécrivez le bon par composition et vérifiez que les 180 min sont refusées.

**Solution.**

La classe hérite de `list`, donc de `append`, qui ne vérifie rien. `order.append(180)` porte le total à 540 min, au-delà des 480 min. L'invariant est donc violable, quelle que soit la qualité d'`add_intervention`.

Par composition, la liste est privée : le seul chemin public est `add_intervention`, qui refuse les 180 min, et le total reste 360 min.

::: demonstration

**Données.** $B = 480$ min ; durées notées $d_1 = 90$, $d_2 = 150$, $d_3 = 120$ min ; demande $d_4 = 180$ min.

**On cherche.** Une preuve que `class WorkOrder(list)` ne garantit pas $T \leq B$.

**Raisonnement.** Démonstration par l'absurde : on suppose que la classe qui hérite de `list` garantit l'invariant, puis on construit un appel qui le contredit.

**Étape 1, la supposition.** Supposons qu'après tout appel public sur un objet `WorkOrder(list)`, le total vérifie $T \leq B$.

**Étape 2, l'appel hérité.** `append` est une méthode publique de `list` ; la classe fille l'hérite sans la redéfinir. Elle n'appelle donc pas le contrôle du budget.

:::: calcul Total après l'appel hérité
- [3] Total avant l'appel : on additionne les trois durées notées.

  $$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360$$

- [4] `append(180)` ajoute $d_4$ sans test, donc le nouveau total est $T' = T + d_4$.
- [3] Application numérique : $T' = 360 + 180 = 540$ min.
- [4] On compare au budget : $540 > 480$, donc $T' > B$.
- [1] Résultat : $T' = 540$ min, et $540 > 480$.

::::

**Étape 3, la contradiction.** L'appel public `append` laisse $T' > B$ : cela contredit la supposition de l'étape 1. La classe ne garantit donc pas l'invariant.

**Conclusion.** Un bon qui hérite de `list` accepte 540 min pour 480 min de budget ; la composition refuse les 180 min et garde un total de 360 min.

:::

```python run
BUDGET_MINUTES = 480
FIRST_REQUESTS = (90, 150, 120)
LATE_REQUEST = 180


class WorkOrderAsList(list):
    pass


class WorkOrder:
    def __init__(self, budget_minutes):
        self.budget_minutes = budget_minutes
        self._interventions = []

    def total(self):
        return sum(self._interventions)

    def add_intervention(self, minutes):
        if self.total() + minutes > self.budget_minutes:
            raise ValueError("budget dépassé")
        self._interventions.append(minutes)


as_list = WorkOrderAsList(FIRST_REQUESTS)
as_list.append(LATE_REQUEST)
print(f"Héritage : {sum(as_list)} min pour {BUDGET_MINUTES} min de budget")
composed = WorkOrder(BUDGET_MINUTES)
for minutes in FIRST_REQUESTS:
    composed.add_intervention(minutes)
try:
    composed.add_intervention(LATE_REQUEST)
except ValueError as error:
    print(f"Composition : {LATE_REQUEST} min refusées ({error})")
print(f"Composition : total {composed.total()} min")
```

## Exercice 3 — Tester le service avec un faux dépôt (exercice pivot : protocole et injection)

Le service `RecordIntervention` reçoit un `WorkOrderRepository` par son constructeur. On veut le tester sans base de données.

1. Écrivez un faux dépôt `FakeWorkOrderRepository` qui satisfait le protocole et compte les enregistrements.
2. Écrivez trois tests : total de 360 min après trois ajouts ; refus de 180 min sans enregistrement ; trois enregistrements en tout.
3. Démontrez que le service fonctionne avec **n'importe quel** objet qui satisfait le protocole.

**Solution.**

Le faux dépôt garde les bons dans un dictionnaire et augmente un compteur à chaque `save`. Après 90, 150 et 120 min, le total vaut 360 min et le compteur 3.

La demande de 180 min est refusée par le bon avant `save` : le compteur reste à 3. Les trois tests passent, sans base de données.

::: demonstration

**Données.** Le service n'appelle que `get` et `save` sur son dépôt ; $B = 480$ min ; demandes de 90, 150, 120 puis 180 min.

**On cherche.** Le total, le nombre $s$ d'enregistrements, et une preuve que le service accepte tout dépôt qui satisfait le protocole.

**Raisonnement.** Démonstration directe : on part du code du service et de la définition du protocole, puis on en déduit le comportement.

**Étape 1, ce que le service utilise.** Le corps d'`execute` appelle `get`, puis la méthode du bon, puis `save`. Il n'appelle aucune autre méthode du dépôt.

**Étape 2, la conséquence.** Tout objet qui possède `get` et `save` satisfait le protocole. Donc le service s'exécute avec lui : le faux dépôt convient, l'adaptateur SQL aussi.

**Étape 3, le calcul.** On suit les quatre demandes et le compteur $s$.

:::: calcul Totaux et enregistrements
- [3] Première demande : $T = 0 + 90 = 90$ et $90 \leq 480$, acceptée, puis `save` : $s = 1$.
- [3] Deuxième demande : $T = 90 + 150 = 240$ et $240 \leq 480$, acceptée : $s = 2$.
- [3] Troisième demande : $T = 240 + 120 = 360$ et $360 \leq 480$, acceptée : $s = 3$.
- [4] Quatrième demande : $360 + 180 = 540$ et $540 > 480$ ; le bon lève l'erreur avant `save`, donc $T = 360$ et $s = 3$.
- [4] Reste du budget : $B - T = 480 - 360 = 120$ min.
- [1] Résultat :

  $$T = 360 \text{ min}, \quad s = 3$$

::::

**Conclusion.** Le service fonctionne avec tout objet qui satisfait le protocole ; avec le faux dépôt, le total vaut 360 min après 3 enregistrements, et les 3 tests réussissent.

:::

```python run
from typing import Protocol

BUDGET_MINUTES = 480
FIRST_REQUESTS = (90, 150, 120)
OVER_BUDGET_REQUEST = 180
EXPECTED_TOTAL = 360
ORDER_ID = "WO-2026-014"


class WorkOrder:
    def __init__(self, order_id, budget_minutes):
        self.order_id = order_id
        self.budget_minutes = budget_minutes
        self.total_minutes = 0

    def add_intervention(self, minutes):
        if self.total_minutes + minutes > self.budget_minutes:
            raise ValueError("budget dépassé")
        self.total_minutes += minutes


class WorkOrderRepository(Protocol):
    def get(self, order_id: str) -> WorkOrder: ...

    def save(self, order: WorkOrder) -> None: ...


class FakeWorkOrderRepository:
    """Test double: stores in memory and counts the saves."""

    def __init__(self, order):
        self._orders = {order.order_id: order}
        self.save_count = 0

    def get(self, order_id):
        return self._orders[order_id]

    def save(self, order):
        self._orders[order.order_id] = order
        self.save_count += 1


class RecordIntervention:
    def __init__(self, repository: WorkOrderRepository):
        self._repository = repository

    def execute(self, order_id, minutes):
        order = self._repository.get(order_id)
        order.add_intervention(minutes)
        self._repository.save(order)


def make_service():
    """Arrange: a fake repository holding a work order at 360 min."""
    repository = FakeWorkOrderRepository(WorkOrder(ORDER_ID, BUDGET_MINUTES))
    service = RecordIntervention(repository)
    for minutes in FIRST_REQUESTS:
        service.execute(ORDER_ID, minutes)
    return service, repository


def test_total_after_three_interventions():
    _, repository = make_service()
    assert repository.get(ORDER_ID).total_minutes == EXPECTED_TOTAL


def test_over_budget_is_not_saved():
    service, repository = make_service()
    try:
        service.execute(ORDER_ID, OVER_BUDGET_REQUEST)
    except ValueError:
        assert repository.save_count == len(FIRST_REQUESTS)
    else:
        raise AssertionError("540 min auraient dû être refusées")


def test_three_saves():
    _, repository = make_service()
    assert repository.save_count == len(FIRST_REQUESTS)


TESTS = (test_total_after_three_interventions,
         test_over_budget_is_not_saved, test_three_saves)
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis")
_, repository = make_service()
total = repository.get(ORDER_ID).total_minutes
print(f"Total {total} min, {repository.save_count} enregistrements, "
      f"reste {BUDGET_MINUTES - total} min")
```

# Ce qu'il faut retenir

- Une classe fille hérite de toutes les méthodes de sa mère ; elle ajoute, redéfinit, ou étend par `super()`.

- Le polymorphisme laisse le même appel exécuter la méthode de la classe de l'objet ; il remplace les suites de `isinstance`.

- « Est un » s'écrit par héritage, « a un » par composition ; dans le doute, la composition garde mieux les invariants.

  - $\boldsymbol{T + d \leq B}$ : $\boldsymbol{360 + 180 = 540 > 480}$ min, refusé par la composition, accepté par `list.append`

- Un protocole (`typing.Protocol`) décrit un rôle par ses méthodes ; un objet le satisfait sans en hériter.

- L'injection de dépendance passe le dépôt au constructeur : le service se teste avec un faux dépôt.

- Les méthodes spéciales (`__add__`, `__lt__`, `__len__`, `__iter__`…) font lire un objet du domaine comme un objet natif.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil Python | Section |
|---|---|---|
| Réutiliser une classe en la spécialisant | `class Fille(Mere):` | Règle 1 |
| Appeler la version de la mère | `super().methode(...)` | Règles 1 et 2 |
| Regrouper les erreurs du métier | hiérarchie d'exceptions `DomainError` | Règle 1 |
| Un appel, un comportement par classe | méthode redéfinie (polymorphisme) | Règle 2 |
| Contenir des objets sans tout exposer | composition, attribut privé | Règle 3 |
| Décrire un rôle sans famille | `typing.Protocol` | Règle 4 |
| Rendre un service testable | injection par le constructeur | Règle 4, exercice 3 |
| Additionner, comparer, compter, parcourir | `__add__`, `order=True`, `__len__`, `__iter__` | Règle 5 |
| Savoir quelle méthode s'exécute | `Classe.__mro__`, linéarisation C3 | Approfondissement |
| Prouver qu'un héritage casse l'invariant | démonstration par l'absurde | Exercice 2 |

# Ressources et liens

- [Documentation Python, tutoriel : les classes et l'héritage](https://docs.python.org/fr/3/tutorial/classes.html)
- [Documentation Python : la fonction `super()`](https://docs.python.org/fr/3/library/functions.html#super)
- [Documentation Python : noms des méthodes spéciales](https://docs.python.org/fr/3/reference/datamodel.html#special-method-names)
- [Documentation Python : `typing.Protocol`](https://docs.python.org/fr/3/library/typing.html#typing.Protocol)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
- [Documentation Python : l'ordre de résolution des méthodes (linéarisation C3)](https://docs.python.org/fr/3/howto/mro.html)
- [PEP 544, *Protocols: Structural subtyping (static duck typing)*](https://peps.python.org/pep-0544/)
- [PEP 484, *Type Hints*](https://peps.python.org/pep-0484/)
- [Martin Fowler, *Inversion of Control Containers and the Dependency Injection pattern* (2004)](https://martinfowler.com/articles/injection.html)
- [Refactoring.Guru : les patrons de conception](https://refactoring.guru/fr/design-patterns)
