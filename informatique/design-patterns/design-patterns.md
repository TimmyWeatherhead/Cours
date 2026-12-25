---
id: Timmy-INF-DPA-DPAT-003
titre: "Patrons de conception : principes SOLID et patrons de création"
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, ddd, design-patterns, solid, patrons-de-creation, fabrique, monteur, prototype, singleton]
metiers: [Automatisme, Développement avec l'IA]
ordre: 1
resume: Un cuisinier ne réinvente pas la pâte à tarte à chaque repas ; il suit une recette connue de tous. Les programmeurs ont aussi leurs recettes, qui portent un nom. Ce cours présente cinq bons principes, puis cinq recettes pour créer des objets, avec un avertissement sur celle qu'il vaut mieux éviter.
---

> **Fil rouge Patrons de conception** · **Vient de** : [héritage et polymorphisme](../python/poo-heritage-polymorphisme.md), [entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md), [diagrammes de structure](../uml/uml2-par-la-pratique.md) · **Sert à** : [patrons structurels](design-patterns-structurels.md), [patrons comportementaux](design-patterns-comportementaux.md), [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète » ; apprentissage critique « AC21.03 : Adopter de bonnes pratiques de conception et de programmation » ; ressources R3.04 « Qualité de développement » (semestre 3) et R4.01 « Architecture logicielle » (semestre 4)

**À la fin de ce cours, vous saurez :**

- reconnaître un patron de création, et repérer une classe qui a trop de responsabilités (exercices 1 et 2) ;
- copier un modèle sans l'abîmer (exercice 3) ;
- créer des objets assortis, et vérifier qu'un sous-type peut remplacer son type (exercices 4 et 5) ;
- expliquer le défaut d'un singleton et le remplacer (exercice 6) ;
- construire un objet toujours valide, et le prouver (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : trois façons de créer un bon de travail

Une petite et moyenne entreprise (PME) d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le cours sur les [agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md) a construit le bon de travail `WorkOrder` : le bon `WO-2026-014` de la presse `PRESSE-03`, avec un budget de 480 min.

L'atelier crée maintenant des bons de trois façons :

- **Bon correctif.** Une panne arrive ; le bon reçoit un budget d'une journée, 480 min.
- **Bon préventif.** Chaque mois, le même contrôle est recopié à partir d'un modèle.
- **Bon de test.** Les tests en créent des dizaines, sans base de données.

Si chaque partie du programme appelle `WorkOrder(...)` avec ses propres règles, un changement du format du numéro oblige à corriger dix fichiers. Les patrons de création rangent ces règles à un seul endroit.

::: facile
Créer un objet, c'est suivre des règles.
On écrit ces règles 1 seule fois, à 1 seul endroit.
:::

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

::: facile
Un patron, c'est une recette qui porte un nom.
On dit « une fabrique », et toute l'équipe comprend.
:::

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

::: facile
**S** : 1 objet, 1 métier.
**O** : on ajoute, on laisse l'ancien en place.
**L** : le remplaçant fait aussi bien.
**I** : une petite télécommande, avec les bons boutons.
**D** : on dépend de la prise, pas de la centrale.
:::

## Les cinq patrons de création

Un **patron de création** cache au code client la façon dont un objet est fabriqué. Le client demande un objet ; il ne connaît ni sa classe exacte ni ses règles de construction.

| Patron (nom du GoF) | Intention | Exemple dans la GMAO |
|---|---|---|
| Fabrique (*Factory Method*) | laisser une sous-classe choisir l'objet créé | fabrique de bons correctifs ou préventifs |
| Fabrique abstraite (*Abstract Factory*) | créer une famille d'objets qui vont ensemble | liste de contrôle et pièces d'une presse |
| Monteur (*Builder*) | construire un objet complexe étape par étape | demande saisie champ par champ sur la tablette |
| Prototype (*Prototype*) | créer un objet en copiant un modèle | bon préventif mensuel recopié |
| Singleton (*Singleton*) | garantir une seule instance, accessible partout | numérotation des bons, à remplacer par une injection |

Trois questions, posées dans l'ordre, suffisent pour choisir.

![Arbre de choix : plusieurs objets assortis mènent à la fabrique abstraite, une construction par étapes au monteur, la copie d'un modèle au prototype, sinon à la fabrique](img/dpc-choix.svg)

**Sur le schéma.**

- **Question 1.** Plusieurs objets doivent-ils aller ensemble ? Oui : fabrique abstraite.
- **Question 2.** L'objet se construit-il par étapes ? Oui : monteur.
- **Question 3.** Part-on d'un modèle tout prêt ? Oui : prototype.
- **Interprétation.** Le premier « oui » donne le patron. Trois « non » mènent à la fabrique simple.

> **À retenir** : un patron se justifie par le changement qu'il prépare. Sans changement prévu, une fonction simple suffit.

::: facile
Assortis : fabrique abstraite.
Par étapes : monteur.
Photocopie : prototype.
Un autre choisit : fabrique.
:::

# Les règles et les outils

## Règle 1 : donner une responsabilité par classe

Le bon de travail change quand une règle du métier change. L'impression change quand le chef d'atelier veut une autre mise en page. Ce sont deux raisons de changer, donc deux objets : ce sont les principes S et I.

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

::: facile
Le bon calcule.
L'imprimante imprime.
Chacun son travail.
:::

## Règle 2 : étendre sans modifier ni trahir le contrat

Le budget dépend du type de bon. Une chaîne de `if` à modifier pour chaque nouveau type ne respecte pas le principe ouvert-fermé (O). On range plutôt une **politique** par type dans un dictionnaire : une fonction qui rend le budget de ce type, en minutes.

- **Ouvert-fermé.** Ajouter le type « réglementaire » ajoute une fonction et une ligne, sans toucher aux deux autres.
- **Liskov (L).** Chaque politique respecte le même contrat : rendre une durée strictement positive.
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

**Quand peut-on remplacer une méthode par une autre ?** Notons $D$ l'ensemble des demandes acceptées, et $P(d)$ l'ensemble des réponses permises pour la demande $d$. L'indice 1 désigne la version prévue, l'indice 2 la remplaçante.

::: demonstration Remplacer sans surprise

**Données.** La remplaçante accepte au moins autant de demandes : $D_1 \subset D_2$. Pour chaque demande $d$ de $D_1$, elle promet au moins autant : $P_2(d) \subset P_1(d)$.

**On cherche.** Une preuve que tout client écrit pour la version 1 fonctionne avec la version 2.

**Raisonnement.** Démonstration directe : on suit un appel quelconque du client.

:::: calcul Un appel du client
- [3] Le client respecte la version 1 : sa demande vérifie $d \in D_1$.
- [4] Comme $D_1 \subset D_2$, on a $d \in D_2$. La version 2 accepte la demande.
- [4] Elle rend une réponse $r$ telle que $r \in P_2(d)$.
- [1] Comme $P_2(d) \subset P_1(d)$, la réponse est une de celles que le client attendait :

  $$r \in P_1(d)$$

::::

**Conclusion.** Accepter plus et promettre plus ne surprend jamais le client : c'est le principe de Liskov (sans unité).

**Source.** [MIT (Massachusetts Institute of Technology), *Software Construction*, 2022, « Designing Specifications »](https://web.mit.edu/6.031/www/sp22/classes/07-designing-specs/) : précondition plus faible, postcondition plus forte.

:::

::: facile
Le remplaçant dit « oui » aussi souvent.
Il tient les mêmes promesses.
:::

## Règle 3 : dépendre d'une abstraction injectée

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

::: facile
Le service demande : « donne-moi le bon ».
On lui prête un rangement.
Pour les tests, on prête un rangement tout simple.
:::

## Règle 4 : confier la création à une fabrique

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

::: facile
Le guichet suit toujours les mêmes étapes.
Seule la création change d'un guichet à l'autre.
:::

## Règle 5 : créer une famille d'objets cohérents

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

**Combien de mélanges évite-t-on ?** Avec $f$ familles et $p$ produits, on peut le compter.

::: demonstration Nombre de mélanges incohérents

**Données.** $f$ familles et $p$ produits, chaque produit choisi séparément. Un assemblage est cohérent si tous ses produits viennent de la même famille.

**On cherche.** Le nombre $I$ d'assemblages incohérents.

**Raisonnement.** Démonstration directe : on compte tous les assemblages, puis on retire les cohérents.

:::: calcul Compter puis retirer
- [3] Le premier produit a $f$ choix, le deuxième aussi, et ainsi de suite jusqu'au dernier.
- [4] Les choix se multiplient : il y a $f \times f \times \dots \times f = f^{\,p}$ assemblages.
- [4] Un assemblage cohérent est fixé par sa famille : il y en a $f$.
- [1] On retire les cohérents :

  $$I = f^{\,p} - f$$

::::

**Conclusion.** Avec une seule fabrique, le client ne peut plus former aucun de ces $I$ mélanges (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 657](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : « Product Rule ».

:::

::: facile
On choisit la gamme 1 fois.
Tout ce qui suit est assorti.
:::

## Règle 6 : construire étape par étape, valider à la fin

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

![Quatre étapes en ligne : la machine, le budget, la priorité, puis la vérification ; une sortie verte vers le bon figé et une sortie rouge vers le refus](img/dpc-monteur.svg)

**Sur le schéma.**

- **Cases bleues.** Les champs arrivent un par un, dans l'ordre que l'on veut.
- **Case orange.** `build()` vérifie l'ensemble, une seule fois.
- **Interprétation.** Il n'y a que deux sorties : un objet complet, ou un refus clair.

::: facile
On remplit le panier.
On passe à la caisse 1 seule fois.
La caisse contrôle tout.
:::

## Règle 7 : copier un modèle, puis changer ce qui diffère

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

::: facile
On photocopie le modèle.
On change la date sur la copie.
Le modèle reste propre.
:::

## Règle 8 : remplacer le singleton par une injection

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

::: facile
1 seul carnet de tickets pour tous.
Le 2e client reçoit le ticket suivant.
Chaque test veut son propre carnet.
:::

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

Le cours sur les [patrons comportementaux](design-patterns-comportementaux.md) reprend le principe ouvert-fermé avec la Stratégie. Les classes de ce cours se dessinent avec le [diagramme de classes du langage de modélisation unifié (UML)](../uml/uml2-par-la-pratique.md).

# Exemple travaillé

Lundi 7 décembre 2026, la presse `PRESSE-03` tombe en panne. Le chef d'atelier ouvre un bon dans la GMAO. Suivons les objets créés.

**Étape 1, numéroter.** La numérotation injectée, partie de la séquence 14, rend `WO-2026-014`. Aucun singleton : un test peut en créer une autre, partie de 14 aussi.

**Étape 2, fabriquer.** Le guichet `CorrectiveDesk` (règle 4) crée le bon correctif. Sa méthode de fabrique fixe le budget à $B = 480$ min ; le reste du programme ne connaît pas ce nombre.

**Étape 3, préparer.** La `PressKitFactory` (règle 5) fournit la liste de contrôle et 2 joints `JOINT-H12`. Les pièces d'un tour ne peuvent pas s'y glisser.

**Étape 4, noter les interventions.** `RecordIntervention`, avec le dépôt injecté (règle 3), note 90, 150 puis 120 min. Une demande de 180 min arrive ensuite.

**Étape 5, clore.** Le chef d'atelier clôt le bon ; la racine publie l'événement `WorkOrderClosed`, comme dans le cours sur les agrégats.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$ et $d_4 = 180$ min.
- **Méthode.** On cumule les trois premières demandes, puis on teste la quatrième :

  $$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \text{ min}$$

  $$T + d_4 = 360 + 180 = 540 > 480$$

- **Résultat.** La demande de 180 min est refusée ; le total reste $T = 360$ min et le reste vaut $B - T = 480 - 360 = 120$ min.
- **Interprétation.** Les patrons de création n'ont rien changé aux règles du bon : ils ont seulement rangé à un seul endroit la façon de le créer.

Le programme de la règle 3 rejoue l'étape 4. L'exercice 7 rejoue les étapes 1, 2 et 4, avec un monteur à la place du guichet.

# Pièges classiques

> **Piège classique** : mettre des singletons partout. **Copie fautive :** « la numérotation est unique, donc j'en fais un singleton. » **Diagnostic :** les tests partagent le compteur, et l'ordre change le résultat (exercice 6). **Correction :** créer l'objet une fois, au démarrage, puis l'injecter.

> **Piège n°2** : copier un modèle à moitié. **Copie fautive :** « `copy.copy(template)`, puis `steps.append(...)`. » **Diagnostic :** la liste est partagée, le modèle change aussi (exercice 3). **Correction :** des champs non modifiables, comme un `tuple`, avec `dataclasses.replace` ; sinon `copy.deepcopy`.

> **Piège n°3** : ajouter un patron « au cas où ». **Copie fautive :** « une fabrique abstraite, même pour un seul produit. » **Diagnostic :** le lecteur cherche une variation qui n'existe pas. **Correction :** nommer le changement que le patron prépare. Si l'on n'en trouve pas, garder une fonction.

> **Piège n°4** : hériter pour restreindre. **Copie fautive :** « un bon archivé est un bon qui refuse tout. » **Diagnostic :** les fonctions écrites pour un bon échouent (exercice 5). **Correction :** une classe à part, sans la méthode interdite.

> **Piège n°5** : laisser sortir un objet incomplet. **Copie fautive :** « je crée le bon, je remplirai la machine plus tard. » **Diagnostic :** entre les deux, tout le programme peut utiliser un bon sans machine. **Correction :** les champs attendent dans le monteur ; `build()` vérifie, puis crée.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les patrons de la vie courante

**Difficulté : 1/5**

**Énoncé.** Associez chaque situation à un patron de création : fabrique, fabrique abstraite, monteur, prototype.

1. Au comptoir, on compose son sandwich : le pain, puis la garniture, puis la sauce. À la fin, on paie.
2. Un secrétariat garde une lettre type. Il la photocopie, puis change le nom.
3. Dans un magasin, on choisit la gamme « bord de mer ». La table, la chaise et la lampe sont assorties.
4. On demande « un taxi ». La compagnie décide quelle voiture arrive.

**Solution**

| Situation | Patron | Indice |
|---|---|---|
| 1. Le sandwich | monteur | des étapes, puis une validation à la caisse |
| 2. La lettre type | prototype | une copie, puis un changement |
| 3. La gamme assortie | fabrique abstraite | plusieurs objets qui vont ensemble |
| 4. Le taxi | fabrique | on demande, un autre choisit |

## Exercice 2 — Une classe qui change trop souvent

**Difficulté : 2/5**

**Énoncé.** La classe `StockReport` de l'atelier a trois méthodes : `total_value()` calcule la valeur du stock, `to_html()` fabrique la page web, `send_by_mail()` envoie la page. L'an dernier, elle a été modifiée 12 fois : 2 fois pour le calcul, 7 fois pour la mise en page, 3 fois pour l'envoi.

1. Combien de raisons de changer cette classe a-t-elle ?
2. Quel principe SOLID n'est pas respecté ? Proposez un découpage.
3. Quelle part des modifications touchait un fichier où se trouve le calcul, sans rapport avec lui ?

**Solution**

1. **Trois raisons.** Le métier, la mise en page, l'envoi.
2. **La responsabilité unique.** On écrit trois classes : `StockReport` calcule, `HtmlPage` met en page, `MailSender` envoie. Chacune change pour une seule raison.
3. **Les trois quarts.**

:::: calcul Part des modifications sans rapport
- [3] Notons $N$ le nombre total de modifications et $c$ celles du calcul. Les autres sont au nombre de $N - c$, d'où la part :

  $$p = \frac{N - c}{N}$$

- [4] On calcule d'abord le numérateur : $12 - 2 = 10$.
- [2] La part vaut $10 / 12 \approx 0{,}83$.
- [1] Soit, en pourcentage :

  $$p \approx 83\ \%$$

::::

La question demandait une part : la réponse est 83 %, un peu plus des trois quarts. Dix fois, on a ouvert le fichier du calcul en risquant de l'abîmer pour rien.

## Exercice 3 — La copie qui change le modèle

**Difficulté : 2/5**

**Énoncé.** Le modèle du contrôle mensuel contient une **liste** de 2 étapes. Décembre et janvier sont copiés avec `copy.copy`. On ajoute ensuite « changer le filtre » au bon de décembre, puis « purger le circuit » au bon de janvier.

1. Combien d'étapes ont le modèle, décembre et janvier ?
2. Même question avec `copy.deepcopy`.
3. Quelle solution évite d'y penser à chaque copie ?

**Solution**

1. **Quatre étapes partout.** `copy.copy` crée un nouveau bon, mais recopie seulement l'adresse de la liste. Il n'existe qu'une liste : $2 + 1 + 1 = 4$ étapes.
2. **Deux, trois et trois.** Chaque bon a sa propre liste. Le modèle garde ses 2 étapes.
3. **Un `tuple`.** Une suite que l'on ne peut pas modifier se partage sans danger.

![À gauche, le modèle et les deux copies pointent vers la même liste de quatre étapes ; à droite, chacun a sa propre liste de deux, trois et trois étapes](img/dpc-copie.svg)

**Sur le schéma.**

- **À gauche.** Trois flèches, une seule liste : chaque ajout se voit partout.
- **À droite.** Trois flèches, trois listes : chaque ajout reste chez lui.
- **Interprétation.** Une copie superficielle copie la boîte, pas ce qu'elle contient.

Le programme écrit les deux copies à la main, pour montrer la seule différence : `order.steps` ou `list(order.steps)`.

```python run
class PreventiveOrder:
    def __init__(self, steps):
        self.steps = steps


def shallow(order):
    """Like copy.copy: the new order shares the same list."""
    return PreventiveOrder(order.steps)


def deep(order):
    """Like copy.deepcopy: the new order gets its own list."""
    return PreventiveOrder(list(order.steps))


def step_counts(copier):
    template = PreventiveOrder(["graisser", "serrer les vis"])
    december, january = copier(template), copier(template)
    december.steps.append("changer le filtre")
    january.steps.append("purger le circuit")
    return [len(order.steps) for order in (template, december, january)]


for name, copier in (("Superficielle", shallow), ("Profonde", deep)):
    template, december, january = step_counts(copier)
    print(f"{name} : modèle {template}, décembre {december}, "
          f"janvier {january}")
```

## Exercice 4 — Les mélanges interdits

**Difficulté : 3/5**

**Énoncé.** L'atelier a 3 familles de machines : presse, tour, fraiseuse. Pour chacune, il faut 2 produits assortis : une liste de contrôle et un kit de pièces.

1. Sans fabrique abstraite, le programme choisit la liste, puis le kit, séparément. Combien d'assemblages sont possibles ? Combien sont incohérents ?
2. On ajoute un troisième produit, la fiche de sécurité. Mêmes questions.
3. Combien de méthodes faut-il écrire dans chaque cas, avec la fabrique abstraite ?

**Solution**

:::: calcul Assemblages cohérents et incohérents
- [3] Avec $f$ familles et $p$ produits, la règle 5 donne le nombre d'assemblages incohérents :

  $$I = f^{\,p} - f$$

- [2] Deux produits : $3^2 = 9$ assemblages, dont $9 - 3 = 6$ incohérents.
- [2] Trois produits : $3^3 = 27$ assemblages, dont $27 - 3 = 24$ incohérents.
- [4] Chaque fabrique a une méthode par produit, soit $f\,p$ méthodes : $3 \times 2 = 6$, puis $3 \times 3 = 9$.
- [1] Avec la fabrique abstraite, le programme reçoit une seule fabrique, et le nombre de mélanges possibles devient :

  $$I = 0$$

::::

![Tableau de neuf assemblages : les listes de contrôle en lignes, les kits en colonnes ; les trois cases de la diagonale sont cohérentes, les six autres sont des mélanges](img/dpc-familles.svg)

**Sur le schéma.**

- **Diagonale verte.** La liste et le kit viennent de la même famille.
- **Cases rouges.** Six mélanges, comme une liste de presse avec les pièces d'un tour.
- **Interprétation.** La fabrique abstraite ne laisse que la diagonale.

```python run
from itertools import product

FAMILIES = ("presse", "tour", "fraiseuse")

for products in (2, 3):
    choices = list(product(FAMILIES, repeat=products))
    mixed = [choice for choice in choices if len(set(choice)) > 1]
    print(f"{products} produits : {len(choices)} assemblages, "
          f"{len(mixed)} incohérents, "
          f"{len(FAMILIES) * products} méthodes")
```

## Exercice 5 — Un bon archivé est-il un bon de travail ?

**Difficulté : 3/5**

**Énoncé.** Le contrat de `WorkOrder` dit : « j'accepte toute intervention $d$ telle que $T + d \leq B$ ». Un développeur écrit `ArchivedWorkOrder`, une sous-classe qui refuse toujours. La fonction `top_up` ajoute 120 min à un bon de budget 480 min, déjà rempli à 360 min.

1. Que fait `top_up` avec chacune des deux classes ?
2. La sous-classe peut-elle remplacer la classe ? Utilisez les ensembles $D$ de la règle 2.
3. Proposez une correction.

**Solution**

:::: calcul Demandes promises et demandes acceptées
- [3] La classe promet d'accepter les demandes $d \leq B - T$.
- [2] Ici, $B - T = 480 - 360 = 120$ min. La demande de 120 min est promise.
- [4] La sous-classe n'accepte rien : $D_2$ est vide, alors que $D_1$ contient 120.
- [1] La condition de la règle 2 n'est donc pas remplie :

  $$D_1 \not\subset D_2$$

::::

**Avec `WorkOrder`.** Le total passe à 480 min.

**Avec `ArchivedWorkOrder`.** Une erreur arrive, dans une fonction pourtant juste.

**La correction.** Un bon archivé se lit, il ne se complète pas. On en fait une classe à part, sans méthode `add_intervention`, qui n'hérite pas de `WorkOrder`. L'erreur se voit alors dès l'écriture du programme.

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
## Exercice 6 — L'ordre des tests

**Difficulté : 4/5**

**Énoncé.** Trois tests demandent chacun un numéro à la numérotation, qui part de 14. Chacun est écrit pour réussir seul : il attend `WO-2026-014`. L'outil lance les tests dans un ordre tiré au hasard.

1. Avec un singleton, combien de tests réussissent ? Cela dépend-il de l'ordre ?
2. Un développeur « corrige » : A attend 14, B attend 15, C attend 16. Dans quelle proportion des ordres tout est-il vert ?
3. Même question pour $n$ tests corrigés ainsi. Calculez pour 5 tests.
4. Que se passe-t-il avec une numérotation injectée ?

**Solution**

1. **Un seul : le premier lancé.** Le $k$-ième test reçoit le numéro $14 + k - 1$. Il vaut 14 pour $k = 1$ seulement. L'ordre décide **quel** test réussit, pas combien.

:::: calcul Proportion des ordres où tout est vert
- [3] Il y a $n$ choix pour le premier test, $n - 1$ pour le suivant, et ainsi de suite, soit $n!$ ordres.
- [4] Un seul ordre convient : A, puis B, puis C, et ainsi de suite.
- [2] Pour 3 tests, $3! = 3 \times 2 \times 1 = 6$ : tout est vert 1 fois sur 6.
- [2] Pour 5 tests, $5! = 120$ : tout est vert 1 fois sur 120.
- [1] La proportion est :

  $$q = \frac{1}{n!}$$

::::

2. **Une fois sur six.** La correction ne répare rien : elle cache le défaut les jours de chance.
3. **Une fois sur 120.** Plus il y a de tests, moins la chance suffit.
4. **Tous réussissent, dans tous les ordres.** Chaque test crée sa numérotation, qui part de 14.

![En haut, trois tests partagent un compteur et reçoivent 14, 15 et 16 ; en bas, chaque test a son compteur et reçoit 14](img/dpc-singleton.svg)

**Sur le schéma.**

- **En haut.** Un compteur pour trois : les deux derniers tests sont rouges.
- **En bas.** Un compteur chacun : les trois tests sont verts.
- **Interprétation.** Un test indépendant prépare lui-même tout ce qu'il utilise.

```python run
from itertools import count, permutations

FIRST = 14


def all_green(order, expected, shared):
    """Run the tests in this order; tell whether they all pass."""
    counter = count(FIRST)
    for test in order:
        numbering = counter if shared else count(FIRST)
        if next(numbering) != expected[test]:
            return False
    return True


same = {"A": 14, "B": 14, "C": 14}
patched = {"A": 14, "B": 15, "C": 16}
cases = (("singleton, attendus 14", same, True),
         ("singleton, attendus décalés", patched, True),
         ("injection, attendus 14", same, False))
for label, expected, shared in cases:
    orders = list(permutations("ABC"))
    green = sum(all_green(order, expected, shared) for order in orders)
    print(f"{label} : tout vert dans {green} ordres sur {len(orders)}")
```

## Exercice 7 — Ouvrir et remplir le bon de la presse (exercice pivot : monteur, fabrique et injection)

**Difficulté : 5/5**

**Énoncé.** On rejoue la journée du 7 décembre 2026. La numérotation injectée part de la séquence 14. Un monteur construit le bon de `PRESSE-03`, avec un budget de 480 min. Les demandes sont de 90, 150, 120 et 180 min.

**Rappel.** La racine de l'[agrégat](../conception-logicielle/entites-objets-valeurs-agregats.md) refuse une demande qui ferait dépasser le budget.

1. Donnez le numéro du bon, son total et son reste à la fin de la journée.
2. Démontrez que tout bon rendu par le monteur a une machine et un budget strictement positif.
3. Une demande sans machine est refusée. Prend-elle un numéro ? Justifiez avec l'ordre des instructions de `build()`.
4. Écrivez trois tests, sans base de données ni singleton.

**Solution**

:::: calcul Total et reste
- [3] Une demande $d$ est acceptée si $T + d \leq B$. Le reste vaut $R = B - T$.
- [2] Les trois premières sont acceptées : $90 + 150 + 120 = 360 \leq 480$.
- [2] La quatrième est refusée : $360 + 180 = 540 > 480$.
- [4] Un refus ne change pas le total, qui reste à 360 min.
- [1] Le bon `WO-2026-014` finit avec :

  $$T = 360 \text{ min} \qquad R = 120 \text{ min}$$

::::

2. **La preuve.** Elle suit le code de `build()`, de haut en bas.

::: demonstration

**Données.** `build()` vérifie d'abord la machine et le budget $B$. Si la machine manque ou si $B \leq 0$, elle lève une erreur. Sinon, elle crée le bon et le rend.

**On cherche.** Une preuve que tout bon rendu a une machine et un budget $B > 0$.

**Raisonnement.** Démonstration par l'absurde : on suppose qu'un bon invalide a été rendu.

:::: calcul Un bon invalide ne sort pas
- [4] Supposons un bon rendu sans machine, ou avec $B \leq 0$.
- [3] La vérification est écrite avant la création : elle a donc été faite, avec ces mêmes valeurs.
- [4] Sa condition était vraie : une erreur a été levée, et rien n'a été rendu. C'est une contradiction.
- [1] Tout bon rendu a donc une machine, et :

  $$B > 0$$

::::

**Conclusion.** Il est inutile de vérifier à nouveau ces champs ailleurs dans le programme (budget en min).

:::

3. **Non, elle ne prend pas de numéro.** `next(self._sequences)` est écrit après la vérification. Avec l'ordre inverse, chaque refus laisserait un trou : 14, 16, 17…
4. **Les tests.** Chacun crée sa propre numérotation.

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
**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; demandes de 90, 150, 120 et 180 min.
- **Méthode.** On ajoute tant que $T + d \leq B$.
- **Résultat.** $T = 360$ min et $R = 480 - 360 = 120$ min.
- **Interprétation.** Le monteur garantit le bon au départ, l'agrégat le garantit ensuite, et l'injection rend le tout facile à tester.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un formulaire se remplit en quatre écrans, puis se valide. Quel patron ?
2. Une classe calcule une facture et l'imprime. Quel principe n'est pas respecté ?
3. Une boutique a 4 gammes et 2 objets assortis par gamme. Combien de mélanges incohérents sont possibles sans fabrique abstraite ?
4. Une méthode accepte les durées de 1 à 480 min. Sa version redéfinie accepte de 1 à 240 min. Peut-elle la remplacer ?
5. Un test réussit seul et échoue après un autre.
   - **Question a.** Que soupçonner ?
   - **Question b.** Quel remède ?

**Solution**

1. **Le monteur.** À revoir : [Construire étape par étape](#regle-6-construire-etape-par-etape-valider-a-la-fin).
2. **La responsabilité unique.** À revoir : [Une responsabilité par classe](#regle-1-donner-une-responsabilite-par-classe).
3. **Douze, car $4^2 - 4 = 12$.** À revoir : [Une famille d'objets cohérents](#regle-5-creer-une-famille-d-objets-coherents).
4. **Non.** Une demande de 300 min était promise, elle est maintenant refusée. À revoir : [Étendre sans modifier](#regle-2-etendre-sans-modifier-ni-trahir-le-contrat).
5. **Un objet partagé.** À revoir : [Éviter le singleton](#regle-8-remplacer-le-singleton-par-une-injection).
   - **Réponse a.** Un état global, souvent un singleton.
   - **Réponse b.** Créer l'objet dans chaque test et l'injecter.

## L'essentiel

- Un patron est une solution nommée à un problème qui revient. Le catalogue de 1994 en décrit 23, en trois familles.
- SOLID : une seule responsabilité, étendre sans modifier, remplacer sans surprise, petites interfaces, dépendre d'une abstraction.
- Une version de remplacement accepte au moins autant, et promet au moins autant :
  - $\boldsymbol{D_1 \subset D_2}$ et $\boldsymbol{P_2 \subset P_1}$
- Fabrique : un autre choisit la classe. Fabrique abstraite : des objets assortis.
- Une fabrique abstraite supprime tous les mélanges, dont le nombre est :
  - $\boldsymbol{I = f^{\,p} - f}$
- Monteur : des étapes, puis une validation. Prototype : une copie, puis un changement.
- Le singleton est un état global : on préfère un objet créé au démarrage et injecté.
- Image mentale : la cuisine d'un restaurant. On commande un plat, sans savoir comment il est préparé.

# Récapitulatif / antisèche

| Ce que je veux faire | Principe ou patron | Section |
|---|---|---|
| Séparer le calcul et l'affichage | responsabilité unique (S) | Règle 1, exercice 2 |
| Ne montrer au client que ce qu'il utilise | petites interfaces (I), `Protocol` | Règle 1 |
| Ajouter un type de bon sans modifier l'existant | ouvert-fermé (O) | Règle 2 |
| Vérifier qu'un sous-type remplace son type | $D_1 \subset D_2$ et $P_2 \subset P_1$ | Règle 2, exercice 5 |
| Tester sans base de données | dépendre d'une abstraction (D), injection | Règle 3 |
| Choisir l'objet créé sans changer le client | fabrique | Règle 4 |
| Créer des objets qui vont ensemble | fabrique abstraite | Règle 5, exercice 4 |
| Construire champ par champ, valider à la fin | monteur | Règle 6, exercice 7 |
| Recopier un modèle | prototype, `dataclasses.replace` | Règle 7, exercice 3 |
| Partager une seule instance | singleton, à remplacer par une injection | Règle 8, exercice 6 |

# Ressources et liens

## Sources du cours

- [MIT, *Software Construction*, 2022, « Designing Specifications »](https://web.mit.edu/6.031/www/sp22/classes/07-designing-specs/) : quand une spécification peut en remplacer une autre.
- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 657, nombre de combinaisons.
- [Gamma, Helm, Johnson et Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (InformIT)](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610)

## Vidéos et liens

- [Vidéo — LaMaliceCode : les cinq principes SOLID, expliqués concrètement](https://youtu.be/2uAKvgnJleo)
- [Vidéo — CodingFrance : la méthode de fabrique](https://youtu.be/mWpTvso_x_g)
- [Vidéo — cours-en-ligne : le monteur, pour créer des objets complexes](https://youtu.be/7Oerphqa6jE)
- [Refactoring.Guru, les patrons de création, en français](https://refactoring.guru/fr/design-patterns/creational-patterns)
- [Refactoring.Guru, Fabrique](https://refactoring.guru/fr/design-patterns/factory-method) ; [Fabrique abstraite](https://refactoring.guru/fr/design-patterns/abstract-factory) ; [Monteur](https://refactoring.guru/fr/design-patterns/builder) ; [Prototype](https://refactoring.guru/fr/design-patterns/prototype) ; [Singleton](https://refactoring.guru/fr/design-patterns/singleton)
- [Martin Fowler, *Inversion of Control Containers and the Dependency Injection pattern* (2004)](https://martinfowler.com/articles/injection.html)
- [PEP 544, *Protocols: Structural subtyping (static duck typing)*](https://peps.python.org/pep-0544/)
- [Documentation Python : `typing`, annotations de type](https://docs.python.org/fr/3/library/typing.html)
- [Documentation Python : `dataclasses`, dont `replace`](https://docs.python.org/fr/3/library/dataclasses.html)
- [Documentation Python : `copy`, copies superficielles et profondes](https://docs.python.org/fr/3/library/copy.html)
