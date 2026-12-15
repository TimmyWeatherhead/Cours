---
id: Timmy-INF-CLO-EOBJ-001
titre: Entités, objets-valeurs et agrégats
niveau: intermediaire
classe: BAC+2
tags: [but-informatique, ddd, entite, objet-valeur, agregat, invariant, evenement-de-domaine, fabrique]
ordre: 2
resume: Le modèle du domaine se construit avec trois briques. L'entité a une identité qui dure, l'objet-valeur se compare par sa valeur et ne change jamais, l'agrégat regroupe des objets derrière une racine qui garde ses invariants. Appliqué au bon de travail de la GMAO, il refuse une intervention qui dépasse le budget de 480 min et annonce sa clôture par un événement de domaine.
---

> **Fil rouge (conception logicielle pilotée par le domaine)** · **Référentiel : Eric Evans, *Domain-Driven Design* (2003) ; Vaughn Vernon, *Implementing Domain-Driven Design* (2013)** · **Vient de** : [Langage omniprésent et contextes délimités](ddd-langage-et-contextes.md), [Programmation orientée objet en Python](../python/poo.md) · **Sert à** : [Les tests d'abord](tests-d-abord.md), [Architecture hexagonale](architecture-hexagonale.md), [Design patterns](../design-patterns/design-patterns.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète », apprentissage critique « AC21.03 : Adopter de bonnes pratiques de conception et de programmation » ; ressources R4.01 « Architecture logicielle » et R3.04 « Qualité de développement » ; référentiel du métier : Eric Evans (2003) et Vaughn Vernon (2013)

# Ce que la méthode représente

## Le problème : un bon de travail qui déborde

Une petite et moyenne entreprise (PME) d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le [cours précédent](ddd-langage-et-contextes.md) a fixé son vocabulaire avec le chef d'atelier. Dans le contexte Maintenance, un **bon de travail** regroupe les interventions faites sur une machine.

Le bon `WO-2026-014` porte sur la presse `PRESSE-03`. Son budget est de 480 min, une journée de 8 h. Trois interventions de 90, 150 et 120 min y sont déjà notées.

Un technicien veut ajouter 180 min. Dans un programme mal construit, n'importe quelle partie du code peut ajouter la ligne. Le bon dépasse alors son budget sans que personne ne le voie.

La conception pilotée par le domaine, Domain-Driven Design (DDD), donne trois briques pour l'empêcher : l'**entité**, l'**objet-valeur** et l'**agrégat**. Elles viennent du livre d'Eric Evans (2003).

## Entité : un objet suivi par son identité

La technicienne Alice Martin porte le badge `T-07`. Si elle change de nom, elle reste la même personne pour l'atelier. Ce qui la désigne, c'est son badge, pas ses attributs.

Une **entité** est un objet du domaine défini par son **identité** : un identifiant qui ne change pas pendant toute sa vie. Deux entités sont égales si, et seulement si, elles ont le même identifiant.

Ses autres attributs peuvent changer. Le bon de travail est une entité : son identifiant `WO-2026-014` reste le même quand on y ajoute une intervention.

## Objet-valeur : un objet défini par ce qu'il vaut

Une durée de 90 min n'a pas d'identité. Deux durées de 90 min sont interchangeables, comme deux billets de 10 €. On ne « modifie » pas une durée : on en calcule une autre.

Un **objet-valeur** est un objet du domaine défini par ses seuls attributs. Il a deux propriétés :

- **Égalité par valeur.** Deux objets-valeurs sont égaux quand tous leurs attributs sont égaux.
- **Immuabilité.** Une fois créé, il ne change plus ; toute opération renvoie un nouvel objet.

Dans la GMAO, la durée s'écrit `Duration`, en minutes entières. Elle refuse une valeur négative et sait s'additionner.

## Agrégat, racine et invariant

Le bon de travail contient ses interventions. Ensemble, ils doivent respecter une règle du métier : la somme des durées ne dépasse pas le budget. Une règle qui doit être vraie à tout instant s'appelle un **invariant**.

Un **agrégat** est un groupe d'objets du domaine que l'on modifie comme un tout, pour garder ses invariants. Un seul objet du groupe est visible de l'extérieur : la **racine** de l'agrégat.

Ici, la racine est le bon de travail `WorkOrder`. On n'ajoute jamais une intervention directement : on demande au bon de l'ajouter, et il vérifie d'abord son budget.

Cette demande vient d'un **service d'application** : l'objet qui exécute un [cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md) de bout en bout. Dans la GMAO, `RecordIntervention` (« noter une intervention ») charge le bon, appelle sa racine, puis l'enregistre.

```mermaid
flowchart TB
    S["Service d'application<br/>RecordIntervention"] --> R
    subgraph A["Agrégat bon de travail"]
        R["Racine WorkOrder<br/>WO-2026-014"] --> I1["Intervention 1<br/>Duration 90 min"]
        R --> I2["Intervention 2<br/>Duration 150 min"]
        R --> I3["Intervention 3<br/>Duration 120 min"]
    end
    R -.-> E["Événement<br/>WorkOrderClosed"]
```

**Sur le schéma.**

- **Cadre « Agrégat ».** La frontière : tout ce qui est dedans se modifie ensemble.
- **Racine `WorkOrder`.** Le seul objet que le service d'application touche ; il garde le budget de 480 min.
- **Trois interventions.** Elles ne sont atteintes qu'en passant par la racine.
- **Flèche en pointillés.** À la clôture, la racine publie l'événement `WorkOrderClosed`.
- **Interprétation.** Aucun chemin ne contourne la racine : l'invariant du budget ne peut pas être violé.

## Événement de domaine et fabrique

Quand le bon est clos, le magasin doit le savoir pour sortir les pièces facturées. Le bon ne connaît pas le magasin : il annonce seulement ce qui s'est passé.

Un **événement de domaine** est un objet-valeur qui enregistre un fait du métier, déjà accompli. Son nom est au participe passé : `WorkOrderClosed`, « bon de travail clos ».

Créer un bon suit aussi des règles : un identifiant bien formé, un budget positif, aucune intervention au départ. Une **fabrique** est l'objet ou la fonction qui crée un agrégat complet et valide en une seule opération.

# Les règles et les outils

## Règle 1 — Une entité se compare par son identifiant

On écrit l'égalité d'une entité à la main : elle ne compare que l'identifiant. Les classes Python sont présentées dans le cours de [programmation orientée objet](../python/poo.md), avec les classes de données (`dataclass`).

- **`eq=False`.** On dit à `@dataclass` de ne pas écrire l'égalité champ par champ : l'égalité de l'entité est la nôtre.
- **`__eq__` et `__hash__`.** Ils utilisent le seul badge ; l'entité peut ainsi servir de clé de dictionnaire.
- **Attributs modifiables.** Le nom peut changer sans changer l'identité.

```python run
from dataclasses import dataclass


@dataclass(eq=False)
class Technician:
    """Entity: identified by its badge, not by its name."""

    badge: str
    name: str

    def __eq__(self, other):
        return isinstance(other, Technician) and self.badge == other.badge

    def __hash__(self):
        return hash(self.badge)


def yes_no(flag):
    return "oui" if flag else "non"


alice = Technician("T-07", "Alice Martin")
namesake = Technician("T-12", "Alice Martin")
print("Même nom, autre badge, même personne :", yes_no(alice == namesake))
alice.name = "Alice Durand"
same = alice == Technician("T-07", "Alice Martin")
print("Nom changé, même badge, même personne :", yes_no(same))
```

## Règle 2 — Un objet-valeur est figé et se valide à sa création

On écrit un objet-valeur avec `@dataclass(frozen=True)`. Python lui donne alors une égalité champ par champ et interdit toute affectation.

- **`__post_init__`.** Il vérifie la valeur dès la création ; une durée négative n'existe jamais.
- **Opérations.** `__add__` renvoie une nouvelle durée ; l'ancienne ne bouge pas.
- **Aucun import d'infrastructure.** Le domaine n'utilise que la bibliothèque standard.

```python run
from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True)
class Duration:
    """Value object: a whole number of minutes."""

    minutes: int

    def __post_init__(self):
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)


first = Duration(90)
print("90 min + 150 min =", (first + Duration(150)).minutes, "min")
print("Deux durées de 90 min égales :",
      "oui" if first == Duration(90) else "non")
try:
    first.minutes = 60
except FrozenInstanceError:
    print("Modification refusée : la durée est immuable")
try:
    Duration(-30)
except ValueError as error:
    print("Création refusée :", error)
```

## Règle 3 — On ne touche l'agrégat que par sa racine, qui garde l'invariant

La racine `WorkOrder` est la seule porte d'entrée. Elle applique trois règles d'écriture.

- **Liste privée.** Les interventions sont rangées dans `_interventions` ; la propriété `interventions` (décorateur `@property`, lue comme un attribut) n'en montre qu'une copie figée, un `tuple`.
- **Vérifier avant d'agir.** `add_intervention` calcule le nouveau total, le compare au budget, puis seulement ajoute.
- **Erreur du domaine.** Un refus lève une exception au nom du métier, `BudgetExceededError`.

L'invariant s'écrit avec le total $T$, la somme des durées, et le budget $B$ :

$$T = \sum_{i=1}^{n} d_i \leq B$$

**Ce que cela représente.**

- **Données.** $B = 480$ min ; $d_1 = 90$, $d_2 = 150$ et $d_3 = 120$ min.
- **Méthode.** On additionne les durées, puis on retranche le total du budget :

  $$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \text{ min}$$

  $$B - T = 480 - 360 = 120 \text{ min}$$

- **Résultat.** Une demande $d = 180$ min donnerait $T + d = 360 + 180 = 540$ min, et $540 > 480$ : $T + d > B$.
- **Interprétation.** La racine refuse ces 180 min ; une intervention de 120 min au plus passe encore.

```python run
from dataclasses import dataclass

BUDGET_MINUTES = 480
FIRST_REQUESTS = (90, 150, 120)
OVER_BUDGET_REQUEST = 180


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)


class BudgetExceededError(Exception):
    """The intervention would exceed the work order budget."""


class WorkOrder:
    """Aggregate root: the only way in to its interventions."""

    def __init__(self, order_id, budget):
        self.order_id = order_id
        self.budget = budget
        self._interventions = []

    @property
    def interventions(self):
        return tuple(self._interventions)

    def total(self):
        return sum(self._interventions, Duration(0))

    def add_intervention(self, duration):
        new_total = self.total() + duration
        if new_total.minutes > self.budget.minutes:
            raise BudgetExceededError(
                f"{new_total.minutes} min > {self.budget.minutes} min")
        self._interventions.append(duration)


order = WorkOrder("WO-2026-014", Duration(BUDGET_MINUTES))
for minutes in FIRST_REQUESTS:
    order.add_intervention(Duration(minutes))
try:
    order.add_intervention(Duration(OVER_BUDGET_REQUEST))
except BudgetExceededError as error:
    print(f"Ajout de {OVER_BUDGET_REQUEST} min refusé :", error)
total_minutes = order.total().minutes
remaining_minutes = BUDGET_MINUTES - total_minutes
print(f"Total : {total_minutes} min ; reste : {remaining_minutes} min")
```

## Règle 4 — La racine enregistre ses événements de domaine

La clôture change l'état du bon et produit un fait du métier. La racine le note dans une liste d'événements. Le service d'application vient ensuite la relever.

- **Événement figé.** `WorkOrderClosed` est un objet-valeur : identifiant du bon, total, date de clôture.
- **Date reçue, pas lue.** La racine reçoit la date en paramètre ; le domaine ne lit pas l'horloge, et le test reste reproductible.
- **Relever les événements.** `pull_events()` rend les événements notés, puis vide la liste : chaque événement n'est relevé qu'une fois.
- **Bon clos, bon fermé.** Après `close()`, tout ajout est refusé, et une seconde clôture aussi.

```python run
from dataclasses import dataclass
from datetime import date

CURRENT_TOTAL = 360
LATE_REQUEST = 30
CLOSING_DAY = date(2026, 12, 7)
NEXT_DAY = date(2026, 12, 8)


@dataclass(frozen=True)
class WorkOrderClosed:
    """Domain event: the work order has been closed."""

    order_id: str
    total_minutes: int
    closed_on: date


class WorkOrder:
    def __init__(self, order_id, total_minutes):
        self.order_id = order_id
        self.total_minutes = total_minutes
        self.closed = False
        self._events = []

    def add_intervention(self, minutes):
        if self.closed:
            raise ValueError("bon clos, ajout impossible")
        self.total_minutes += minutes

    def close(self, closed_on):
        if self.closed:
            raise ValueError("bon déjà clos")
        self.closed = True
        event = WorkOrderClosed(self.order_id, self.total_minutes, closed_on)
        self._events.append(event)

    def pull_events(self):
        events = tuple(self._events)
        self._events = []
        return events


order = WorkOrder("WO-2026-014", CURRENT_TOTAL)
order.close(CLOSING_DAY)
for event in order.pull_events():
    print(f"Événement : bon {event.order_id} clos le "
          f"{event.closed_on:%d/%m/%Y}, total {event.total_minutes} min")
try:
    order.add_intervention(LATE_REQUEST)
except ValueError as error:
    print(f"Ajout de {LATE_REQUEST} min refusé :", error)
try:
    order.close(NEXT_DAY)
except ValueError as error:
    print("Seconde clôture refusée :", error)
```

## Règle 5 — Une fabrique crée un agrégat valide d'un seul coup

La fabrique rassemble les règles de création. Le motif *Factory* est présenté dans le cours de [design patterns](../design-patterns/design-patterns.md).

- **Identifiant formé.** Préfixe `WO`, année, numéro d'ordre sur trois chiffres : `WO-2026-014`.
- **Budget contrôlé.** Un budget nul ou négatif est refusé avant que le bon n'existe.
- **État de départ.** Le bon sort vide et ouvert. Aucun objet à moitié construit ne circule.

```python run
ORDER_PREFIX = "WO"
PRESS_BUDGET_MINUTES = 480


class WorkOrder:
    """Aggregate root: an entity identified by its order id."""

    def __init__(self, order_id, machine, budget_minutes):
        self.order_id = order_id
        self.machine = machine
        self.budget_minutes = budget_minutes
        self.closed = False
        self._interventions = []

    def __eq__(self, other):
        return isinstance(other, WorkOrder) and self.order_id == other.order_id

    def __hash__(self):
        return hash(self.order_id)


def open_work_order(year, sequence, machine, budget_minutes):
    """Factory: returns a valid, empty and open work order."""
    if budget_minutes <= 0:
        raise ValueError("le budget doit être positif")
    order_id = f"{ORDER_PREFIX}-{year}-{sequence:03d}"
    return WorkOrder(order_id, machine, budget_minutes)


order = open_work_order(2026, 14, "PRESSE-03", PRESS_BUDGET_MINUTES)
print(f"Bon créé : {order.order_id}, budget {order.budget_minutes} min")
try:
    open_work_order(2026, 15, "TOUR-01", 0)
except ValueError as error:
    print("Création refusée :", error)
```

## Tableau des termes

| Terme | Définition | Exemple dans la GMAO |
|---|---|---|
| Entité | objet défini par une identité qui dure | technicien `T-07`, bon `WO-2026-014` |
| Objet-valeur | objet défini par ses attributs, immuable | `Duration(90)` |
| Agrégat | groupe d'objets modifiés comme un tout | le bon et ses interventions |
| Racine | seul objet de l'agrégat visible de l'extérieur | `WorkOrder` |
| Invariant | règle vraie à tout instant | $T \leq B$, soit $360 \leq 480$ min |
| Événement de domaine | fait du métier accompli, au participe passé | `WorkOrderClosed` |
| Fabrique | création d'un agrégat complet et valide | `open_work_order` |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Langage et contextes<br/>bon de travail, Maintenance"] --> B["Entités, valeurs<br/>et agrégats"]
    B --> C["Tests d'abord<br/>tester l'invariant"]
    C --> D["Architecture hexagonale<br/>dépôt et service"]
    D --> E["Base SQL<br/>tables et clés"]
```

Le [cours précédent](ddd-langage-et-contextes.md) a donné les mots : bon de travail, intervention, contexte Maintenance. Ce cours les traduit en classes Python, avec leurs règles. Le diagramme de classes du langage de modélisation unifié, UML (Unified Modeling Language), en donne une vue graphique : voir [UML 2 par la pratique](../uml/uml2-par-la-pratique.md).

Le cours suivant, [les tests d'abord](tests-d-abord.md), écrit les tests de l'invariant avant le code. Ensuite, l'[architecture hexagonale](architecture-hexagonale.md) range l'agrégat derrière le dépôt `WorkOrderRepository`.

Ce dépôt charge et enregistre toujours l'agrégat entier. L'adaptateur SQL (Structured Query Language) en fera des lignes de tables reliées par des [clés](../bases-de-donnees/bases-relationnelles-sql.md).

# Exemple travaillé

Le chef d'atelier ouvre le bon de la presse le matin. Il suit la journée dans la GMAO, jusqu'à la clôture.

**Étape 1 — Ouvrir le bon.** La fabrique crée `WO-2026-014` pour `PRESSE-03`, avec un budget $B = 480$ min et aucune intervention.

**Étape 2 — Noter les interventions.** Le service d'application `RecordIntervention` demande à la racine d'ajouter 90, puis 150, puis 120 min. Chaque ajout respecte l'invariant :

$$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \leq 480$$

**Étape 3 — Refuser le dépassement.** Un technicien demande 180 min. La racine calcule le nouveau total :

$$T + d_4 = 360 + 180 = 540 > 480$$

Elle refuse l'ajout, et le bon reste à 360 min.

**Étape 4 — Clore le bon.** Le chef d'atelier clôt le bon le 7 décembre 2026. La racine enregistre l'événement `WorkOrderClosed`, avec un total de 360 min.

**Étape 5 — Refuser l'ajout tardif.** Un ajout de 30 min arrive après la clôture. Le bon est clos, donc l'ajout est refusé, même si $T + d_5 = 360 + 30 = 390 \leq 480$.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$, $d_4 = 180$ min, puis $d_5 = 30$ min après clôture.
- **Méthode.** On cumule les ajouts acceptés, puis on teste la quatrième demande :

  $$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \text{ min}$$

  $$T + d_4 = 360 + 180 = 540 > 480$$

- **Résultat.** Total final $T = 360$ min, reste $B - T = 480 - 360 = 120$ min, un seul événement publié.
- **Interprétation.** Deux règles différentes ont joué : le budget refuse 180 min, la clôture refuse 30 min.

Le programme de la règle 4 rejoue la clôture de cette journée. L'exercice 3 en donne une variante : la demande de 180 min y est ramenée à 120 min avant la clôture.

# Pièges classiques

> **Piège classique** : écrire un objet-valeur modifiable. Deux bons partagent le même objet `Duration(120)` ; un développeur écrit `duration.minutes = 200` pour le premier.
>
> Le second bon change aussi, sans que sa racine ait rien vérifié : son invariant peut être faux.
>
> Moyen de détection : tout objet-valeur porte `@dataclass(frozen=True)` ; une affectation lève alors `FrozenInstanceError`.

> **Piège n°2** : rendre la liste interne de l'agrégat. Si la racine expose `self._interventions`, un appel `order.interventions.append(...)` ajoute 180 min sans passer par le contrôle du budget.
>
> Le total passe à 540 min pour 480 min de budget, et aucune erreur n'apparaît.
>
> Moyen de détection : la racine ne rend qu'un `tuple` ; toute modification passe par une méthode de la racine, qui vérifie l'invariant.

> **Piège n°3** : faire un agrégat trop gros. On range dans la machine `PRESSE-03` tous ses bons de travail et toutes ses pièces du magasin.
>
> Chaque ajout charge alors des années d'historique. Deux techniciens qui notent des bons différents modifient le même agrégat : l'enregistrement de l'un bloque ou annule celui de l'autre.
>
> Moyen de détection : un agrégat ne contient que ce qu'un invariant oblige à modifier ensemble ; il désigne les autres agrégats par leur identifiant, `"PRESSE-03"`, jamais par l'objet.

# Exercices corrigés

Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Entité ou objet-valeur ?

La GMAO manipule quatre notions :

- la durée d'une intervention, 90 min ;
- le technicien Alice Martin, badge `T-07` ;
- la machine `PRESSE-03`, suivie en Maintenance depuis son achat ;
- la quantité de joints sortie du magasin, 12 pièces.

1. Classez chaque notion : entité ou objet-valeur ?
2. Vérifiez en Python deux cas : deux durées de 90 min, puis deux techniciens nommés Alice Martin, de badges `T-07` et `T-12`.

**Solution.**

La durée et la quantité sont des objets-valeurs : on ne suit pas « cette durée-là », seule sa valeur compte. Le technicien et la machine sont des entités : on les suit dans le temps par leur badge ou leur numéro.

Les deux durées de 90 min sont égales. Les deux techniciens ne le sont pas, malgré le même nom, car leurs badges diffèrent.

La quantité de joints se traite comme la durée : 12 joints valent 12 joints, quel que soit le carton d'où ils sortent.

::: demonstration

**Données.** Quatre notions ; les durées $d = 90$ min et $d' = 90$ min ; les badges `T-07` et `T-12`.

**On cherche.** La nature de chaque notion, et le résultat des deux comparaisons.

**Raisonnement.** Raisonnement par disjonction de cas : la notion a une vie suivie dans le temps, ou elle n'en a pas ; ces deux cas couvrent toutes les possibilités.

**Étape 1, le critère.** On pose une question à chaque notion : deux exemplaires aux mêmes attributs désignent-ils la même chose pour le métier ? Si oui, c'est un objet-valeur ; sinon, une entité.

**Étape 2, les deux cas.** On applique le critère, puis on compare.

:::: calcul Classement et comparaisons
- [3] Cas sans vie suivie : la durée et la quantité. Deux durées de 90 min sont interchangeables, donc objets-valeurs.
- [4] L'égalité d'un objet-valeur compare chaque attribut ; ici le seul attribut est `minutes`, et $90 = 90$.
- [3] Cas avec vie suivie : le technicien et la machine. On compare leurs identifiants, pas leurs noms.
- [4] Les badges diffèrent, `T-07` contre `T-12` : les deux techniciens sont distincts, même si leurs noms sont identiques.
- [1] Résultat : $d = d'$ pour les durées ; deux techniciens différents.

::::

**Conclusion.** La durée et la quantité sont des objets-valeurs ; le technicien et la machine sont des entités. Les deux durées de 90 min sont égales, les deux Alice Martin ne le sont pas.

:::

```python run
from dataclasses import dataclass


@dataclass(frozen=True)
class Duration:
    minutes: int


@dataclass(eq=False)
class Technician:
    badge: str
    name: str

    def __eq__(self, other):
        return isinstance(other, Technician) and self.badge == other.badge

    def __hash__(self):
        return hash(self.badge)


def verdict(flag):
    return "égaux" if flag else "différents"


print("Durées de 90 min et 90 min :",
      verdict(Duration(90) == Duration(90)))
print("Techniciens T-07 et T-12 :",
      verdict(Technician("T-07", "Alice Martin")
              == Technician("T-12", "Alice Martin")))
```

## Exercice 2 — L'invariant tient après chaque ajout

Le bon `WO-2026-014` a un budget $B = 480$ min et part vide. On lui demande, dans l'ordre, 90, 150, 120 puis 180 min. La racine n'accepte un ajout $d$ que si $T + d \leq B$.

1. Démontrez que le total reste au plus égal au budget, quel que soit le nombre de demandes.
2. Donnez le total après chaque demande, puis le reste.
3. Écrivez trois tests de l'invariant, sans base de données.

**Solution.**

Le total vaut 90, puis 240, puis 360 min. La demande de 180 min mènerait à 540 min, donc elle est refusée : le total reste 360 min et le reste vaut 120 min.

Le contrôle fait avant chaque ajout garantit l'invariant. La preuve se fait par récurrence sur le nombre de demandes.

Les trois tests partent d'un bon à 360 min, fabriqué en mémoire sans base de données. Ils vérifient le total de 360 min, le refus de 180 min et l'acceptation d'un ajout qui atteint juste le budget, 120 min.

::: demonstration

**Données.** $B = 480$ min ; total de départ $T_0 = 0$ ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$, $d_4 = 180$ min.

**On cherche.** Une preuve que $T_k \leq B$ pour tout $k$, puis les totaux $T_1$ à $T_4$.

**Raisonnement.** Démonstration par récurrence sur le nombre $k$ de demandes traitées, avec la propriété $P(k)$ : $T_k \leq B$. On sait que tout ajout passe par la racine (règle 3) : aucun autre chemin ne change le total.

**Étape 1, initialisation.** Le bon sort vide de la fabrique, donc $T_0 = 0$. Or $0 \leq 480$, donc $P(0)$ est vraie.

**Étape 2, hérédité.** Supposons que $P(k)$ est vraie : $T_k \leq B$. La racine traite la demande $d_{k+1}$ ainsi :

$$T_{k+1} = T_k + d_{k+1} \text{ si } T_k + d_{k+1} \leq B, \text{ sinon } T_{k+1} = T_k$$

Dans le premier cas, $T_{k+1} = T_k + d_{k+1}$ et $T_k + d_{k+1} \leq B$ par la condition d'acceptation, donc $T_{k+1} \leq B$. Dans le second, la racine lève `BudgetExceededError` sans rien ajouter, donc $T_{k+1} = T_k$ ; or $T_k \leq B$ par hypothèse de récurrence, donc $T_{k+1} \leq B$. Ainsi $P(k+1)$ est vraie.

**Étape 3, conclusion de la récurrence.** $P(0)$ est vraie et $P(k)$ entraîne $P(k+1)$ : alors $P(k)$ est vraie pour tout entier $k \geq 0$.

**Étape 4, application numérique.** On suit les quatre demandes.

:::: calcul Totaux successifs
- [3] Première demande : $T_0 + d_1 = 0 + 90 = 90$ et $90 \leq 480$, donc elle est acceptée : $T_1 = 90$ min.
- [3] Deuxième demande : $T_1 + d_2 = 90 + 150 = 240$ et $240 \leq 480$, donc elle est acceptée : $T_2 = 240$ min.
- [3] Troisième demande : $T_2 + d_3 = 240 + 120 = 360$ et $360 \leq 480$, donc elle est acceptée : $T_3 = 360$ min.
- [4] Quatrième demande : $T_3 + d_4 = 360 + 180 = 540$ et $540 > 480$, donc elle est refusée ; le total ne change pas, $T_4 = T_3 = 360$ min.
- [4] Le reste est la différence entre le budget et le total : $B - T_4 = 480 - 360 = 120$ min.
- [1] Résultat :

  $$T_4 = 360 \text{ min} \leq 480 \text{ min, reste } 120 \text{ min}$$

::::

**Conclusion.** Par récurrence, $T_k \leq 480$ min après toute suite de demandes. Ici le total final vaut 360 min, et il reste 120 min.

:::

```python run
BUDGET_MINUTES = 480
FIRST_REQUESTS = (90, 150, 120)
EXPECTED_TOTAL = 360
OVER_BUDGET_REQUEST = 180
LAST_FITTING_REQUEST = 120


class BudgetExceededError(Exception):
    """The intervention would exceed the work order budget."""


class WorkOrder:
    def __init__(self, budget_minutes):
        self.budget_minutes = budget_minutes
        self.total_minutes = 0

    def add_intervention(self, minutes):
        new_total = self.total_minutes + minutes
        if new_total > self.budget_minutes:
            raise BudgetExceededError(f"{new_total} min")
        self.total_minutes = new_total


def make_order():
    """Builds the work order in memory, without any database."""
    order = WorkOrder(BUDGET_MINUTES)
    for minutes in FIRST_REQUESTS:
        order.add_intervention(minutes)
    return order


def test_total_after_three_interventions():
    assert make_order().total_minutes == EXPECTED_TOTAL


def test_over_budget_is_refused():
    order = make_order()
    try:
        order.add_intervention(OVER_BUDGET_REQUEST)
    except BudgetExceededError:
        assert order.total_minutes == EXPECTED_TOTAL
    else:
        raise AssertionError("540 min auraient dû être refusées")


def test_exact_budget_is_accepted():
    order = make_order()
    order.add_intervention(LAST_FITTING_REQUEST)
    assert order.total_minutes == BUDGET_MINUTES


TESTS = (test_total_after_three_interventions,
         test_over_budget_is_refused, test_exact_budget_is_accepted)
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis")
total = make_order().total_minutes
print(f"Total {total} min, reste {BUDGET_MINUTES - total} min")
```

## Exercice 3 — Clore le bon de la presse (exercice pivot : invariant et clôture)

Le bon `WO-2026-014` de `PRESSE-03` en est à 360 min sur 480 min. En fin de journée, trois choses arrivent.

- **Demande refusée ?** Un technicien demande 180 min ; le chef d'atelier ramène la demande à 120 min.
- **Clôture.** Le chef d'atelier clôt le bon le 7 décembre 2026.
- **Ajout tardif.** Une intervention de 30 min arrive après la clôture.

1. Dites si chaque demande est acceptée, et donnez le total.
2. Donnez le contenu de l'événement `WorkOrderClosed`.
3. Démontrez qu'aucune intervention ne peut être ajoutée après la clôture.

**Solution.**

La demande de 180 min est refusée, car $360 + 180 = 540 > 480$. Celle de 120 min est acceptée : $360 + 120 = 480$, et $480 \leq 480$. Le budget est atteint, sans être dépassé.

La clôture publie l'événement `WorkOrderClosed` : bon `WO-2026-014`, total de 480 min, clos le 7 décembre 2026. L'ajout de 30 min est refusé, car le bon est clos.

Contre-calcul : même ouvert, le bon refuserait ces 30 min, car $T + d = 480 + 30 = 510 > 480$. La racine teste pourtant l'état clos en premier : c'est la clôture qui donne le motif du refus.

::: demonstration

**Données.** $B = 480$ min ; $T = 360$ min ; demandes de 180 min puis de 120 min ; clôture le 7 décembre 2026 ; ajout tardif de 30 min.

**On cherche.** Le total final, l'événement publié, puis une preuve qu'aucun ajout ne suit la clôture.

**Raisonnement.** Démonstration par l'absurde pour la question 3, après un calcul direct des totaux.

**Étape 1, les deux demandes.** La racine compare chaque nouveau total au budget.

:::: calcul Total en fin de journée
- [3] Demande $d = 180$ min : nouveau total $T + d = 360 + 180 = 540$ min.
- [4] On compare au budget : $540 > 480$, donc la racine refuse ; le total reste 360 min.
- [3] Demande ramenée à $d' = 120$ min : nouveau total $T + d' = 360 + 120 = 480$ min.
- [4] On compare au budget : $480 \leq 480$, l'égalité est permise par l'invariant, donc la racine accepte.
- [4] Reste après l'ajout : $B - (T + d') = 480 - 480 = 0$ min.
- [1] Résultat :

  $$T = 480 \text{ min}, \text{ reste } 0 \text{ min}$$

::::

**Étape 2, l'événement.** `close()` passe le bon à l'état clos et enregistre `WorkOrderClosed`, avec l'identifiant `WO-2026-014`, le total de 480 min et la date du 7 décembre 2026.

**Étape 3, l'absurde.** Supposons qu'une intervention d'une durée $d$ quelconque, par exemple $d = 30$ min, soit ajoutée après la clôture. Tout ajout passe par la racine, seule porte de l'agrégat (règle 3) : il passe donc par `add_intervention`.

Or `close()` a mis l'état à clos, et aucune méthode de la racine ne le rouvre. Alors `add_intervention`, qui commence par tester l'état clos, lève une erreur avant de toucher au total. L'ajout n'a donc pas eu lieu : cela contredit la supposition, qui est fausse.

**Conclusion.** Le bon se clôt à 480 min, reste 0 min, avec l'événement `WorkOrderClosed` du 7 décembre 2026 ; aucune intervention ne peut plus lui être ajoutée.

:::

```python run
from dataclasses import dataclass
from datetime import date

BUDGET_MINUTES = 480
CURRENT_TOTAL = 360
END_OF_DAY_REQUESTS = (180, 120)
LATE_REQUEST = 30
CLOSING_DAY = date(2026, 12, 7)


@dataclass(frozen=True)
class WorkOrderClosed:
    """Domain event: the work order has been closed."""

    order_id: str
    total_minutes: int
    closed_on: date


class WorkOrder:
    """Aggregate root: keeps its budget and records its events."""

    def __init__(self, order_id, budget_minutes, total_minutes):
        self.order_id = order_id
        self.budget_minutes = budget_minutes
        self.total_minutes = total_minutes
        self.closed = False
        self._events = []

    def add_intervention(self, minutes):
        if self.closed:
            raise ValueError("bon clos")
        new_total = self.total_minutes + minutes
        if new_total > self.budget_minutes:
            raise ValueError(f"{new_total} min > {self.budget_minutes} min")
        self.total_minutes = new_total

    def close(self, closed_on):
        if self.closed:
            raise ValueError("bon déjà clos")
        self.closed = True
        event = WorkOrderClosed(self.order_id, self.total_minutes, closed_on)
        self._events.append(event)

    def pull_events(self):
        events = tuple(self._events)
        self._events = []
        return events


def record(order, minutes):
    try:
        order.add_intervention(minutes)
        print(f"{minutes} min accepté, total {order.total_minutes} min")
    except ValueError as error:
        print(f"{minutes} min refusé : {error}")


order = WorkOrder("WO-2026-014", BUDGET_MINUTES, CURRENT_TOTAL)
for minutes in END_OF_DAY_REQUESTS:
    record(order, minutes)
order.close(CLOSING_DAY)
for event in order.pull_events():
    print(f"Événement : {event.order_id}, {event.total_minutes} min, "
          f"{event.closed_on:%d/%m/%Y}")
record(order, LATE_REQUEST)
print(f"Reste : {BUDGET_MINUTES - order.total_minutes} min")
```

# Ce qu'il faut retenir

- Une entité se reconnaît à son identité, qui ne change pas ; son égalité compare l'identifiant seul.

- Un objet-valeur se compare par ses attributs, ne change jamais et se valide à sa création : `@dataclass(frozen=True)`.

- Un agrégat se modifie comme un tout, par sa racine seulement ; la racine vérifie l'invariant avant d'agir.

  - $\boldsymbol{T = \sum d_i \leq B}$, ici $\boldsymbol{360 \leq 480}$ min

- Un événement de domaine nomme un fait accompli, au participe passé : `WorkOrderClosed`.

- Une fabrique crée un agrégat complet et valide en une seule opération.

- Un agrégat désigne les autres agrégats par leur identifiant ; il reste petit.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Suivre un objet dans le temps | entité, `__eq__` sur l'identifiant | Règle 1 |
| Représenter une mesure, une quantité | objet-valeur, `@dataclass(frozen=True)` | Règle 2 |
| Refuser une valeur absurde | contrôle dans `__post_init__` | Règle 2 |
| Garder une règle du métier vraie | invariant vérifié par la racine | Règle 3 |
| Empêcher une modification de côté | liste privée, copie en `tuple` | Règle 3, piège 2 |
| Prévenir un autre contexte | événement de domaine relevé par le service | Règle 4 |
| Créer un objet complet | fabrique | Règle 5 |
| Prouver que l'invariant tient toujours | récurrence sur les ajouts | Exercice 2 |
| Prouver qu'un bon clos ne bouge plus | démonstration par l'absurde | Exercice 3 |

# Ressources et liens

- [Eric Evans, *DDD Reference*, résumé gratuit des motifs du livre (Domain Language)](https://www.domainlanguage.com/ddd/reference/)
- [Vaughn Vernon, *Implementing Domain-Driven Design* (InformIT)](https://www.informit.com/store/implementing-domain-driven-design-9780321834577)
- [Vaughn Vernon, *Effective Aggregate Design*, trois articles sur la taille des agrégats](https://www.dddcommunity.org/library/vernon_2011/)
- [Martin Fowler, *DDD Aggregate*](https://martinfowler.com/bliki/DDD_Aggregate.html)
- [Martin Fowler, *Value Object*](https://martinfowler.com/bliki/ValueObject.html)
- [Martin Fowler, *Evans Classification* : entités, objets-valeurs, services](https://martinfowler.com/bliki/EvansClassification.html)
- [Martin Fowler, *Domain Event*](https://martinfowler.com/eaaDev/DomainEvent.html)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
- [Documentation Python : `typing`, annotations de type](https://docs.python.org/fr/3/library/typing.html)
