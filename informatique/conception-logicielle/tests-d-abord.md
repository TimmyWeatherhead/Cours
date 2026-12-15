---
id: Timmy-INF-CLO-TABO-001
titre: Écrire les tests d'abord : le développement piloté par les tests
niveau: intermediaire
classe: BAC+2
tags: [but-informatique, ddd, tdd, tests, qualite-de-developpement, python]
ordre: 3
resume: Le développement piloté par les tests écrit d'abord un test qui échoue, puis le code le plus simple qui le fait passer, puis remanie. Chaque test suit le schéma Préparer, Agir, Vérifier. Appliqué au bon de travail de la GMAO, il vérifie l'invariant du budget de 480 min sans base de données, grâce à un faux dépôt en mémoire.
---

> **Fil rouge (conception logicielle pilotée par le domaine)** · **Référentiel : Eric Evans, *Domain-Driven Design* (2003) ; Vaughn Vernon, *Implementing Domain-Driven Design* (2013)** · **Vient de** : [Entités, objets-valeurs et agrégats](entites-objets-valeurs-agregats.md), [La programmation orientée objet en Python](../python/poo.md) · **Sert à** : [Architecture hexagonale](architecture-hexagonale.md), [Design patterns](../design-patterns/design-patterns.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète » ; apprentissage critique « AC21.04 : Vérifier et valider la qualité de l'application par les tests » ; ressource R3.04 « Qualité de développement »

# Ce que la méthode représente

## Le problème : une règle métier que personne ne vérifie

Une PME d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le chef d'atelier a posé une règle simple : un bon de travail ne dépasse jamais son budget. Ici, c'est 480 min, une journée de 8 h.

Le [cours précédent](entites-objets-valeurs-agregats.md) a traduit cette règle en **invariant** de l'agrégat `WorkOrder`. Un invariant est une condition qui doit rester vraie après chaque opération sur l'agrégat. Le code refuse donc un ajout de 180 min quand 360 min sont déjà consommées.

Six mois plus tard, un développeur remanie la méthode d'ajout. Il remplace `>` par `>=` par erreur. Le bon refuse désormais un ajout qui tombe juste à 480 min. Personne ne s'en aperçoit avant qu'un technicien ne se plaigne. Il manquait un programme qui vérifie la règle à chaque modification.

## Un test automatique : une question posée au code

Un **test automatique** est une petite fonction qui appelle le code, compare le résultat obtenu au résultat attendu et signale tout écart. On le relance à chaque modification, en quelques millisecondes.

- **Assertion.** L'instruction Python `assert condition` vérifie une condition. Si elle est fausse, Python lève l'exception `AssertionError`.
- **Test réussi.** La fonction de test se termine sans exception : le comportement attendu est là.
- **Test en échec.** Une assertion est fausse, ou le code lève une exception imprévue.
- **Test unitaire.** Un test qui vérifie un seul comportement d'une petite partie du code, sans réseau ni base de données.

Dans ce cours, les tests sont des fonctions dont le nom commence par `test_`. Une petite boucle les lance l'une après l'autre et affiche le nombre de tests réussis. Les outils du métier, comme pytest, font la même chose avec plus de confort.

## Écrire le test avant le code : le cycle rouge, vert, remaniement

Le **développement piloté par les tests** (TDD) inverse l'ordre habituel ; le sigle vient de l'anglais *Test-Driven Development*. Kent Beck l'a décrit dans *Test-Driven Development: By Example* (2002). On écrit d'abord le test, puis le code qui le fait passer.

Le travail avance par cycles très courts, de quelques minutes chacun. Chaque cycle a trois temps, nommés d'après la couleur qu'affichent les outils de test.

```mermaid
flowchart TB
    R["Rouge<br/>écrire un test qui échoue"] --> V["Vert<br/>code le plus simple qui passe"]
    V --> M["Remaniement<br/>nettoyer, tests toujours verts"]
    M --> R
```

**Sur le schéma.**

- **Case Rouge.** On écrit un seul test, pour le comportement suivant de la liste, et on le voit échouer.
- **Case Vert.** On écrit le code le plus simple qui fait passer ce test, sans rien ajouter.
- **Case Remaniement.** On améliore le code (noms, doublons, constantes) sans changer son comportement ; tous les tests restent verts.
- **Flèche de retour.** On reprend le cycle avec le test suivant de la liste.
- **Interprétation.** Le code ne grandit jamais sans un test qui l'exige : chaque ligne du domaine est couverte dès son écriture.

## Pourquoi les tests d'abord servent le DDD

La conception pilotée par le domaine (DDD) place les règles métier dans le **domaine**. Ce code ne dépend ni de la base de données ni de l'interface web. On peut donc le tester seul, en mémoire, très vite.

Les tests deviennent alors une **spécification exécutable**. Leur nom reprend le langage omniprésent du [premier cours](ddd-langage-et-contextes.md) : `test_ajout_au_dela_du_budget_refuse` se lit comme une phrase du chef d'atelier. Le code, lui, reste en anglais : on écrira `test_adding_beyond_budget_is_refused`.

# Les règles et les outils

## Règle 1 — Écrire un seul test, et le voir échouer (rouge)

Avant d'écrire le code, on dresse la **liste des tests** : les comportements attendus, en phrases courtes. Pour l'objet-valeur `Duration`, elle tient en trois lignes.

- **Addition.** 90 min plus 150 min donnent 240 min.
- **Égalité par valeur.** Deux durées de 120 min sont égales.
- **Refus.** Une durée négative est refusée.

On choisit un test, on l'écrit, puis on le lance. Il doit échouer, et pour la bonne raison. Un test qu'on n'a jamais vu rouge ne prouve rien : il pourrait passer quoi que fasse le code.

Ici, la première version de `Duration` accepte encore $-15$ min. Le test du refus est donc rouge. La fonction `raises(error, action)` lance l'action et dit si l'erreur attendue est apparue ; `lambda: …` crée une petite fonction sans nom, que `raises` n'exécute qu'à l'intérieur de son `try`.

```python run
from collections.abc import Callable
from dataclasses import dataclass

NEGATIVE_MIN = -15
FIRST_MIN = 90
SECOND_MIN = 150
EXPECTED_SUM_MIN = 240


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __add__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes + other.minutes)


def raises(error: type[Exception], action: Callable[[], object]) -> bool:
    try:
        action()
    except error:
        return True
    return False


def test_durations_add_up():
    total = Duration(FIRST_MIN) + Duration(SECOND_MIN)
    assert total == Duration(EXPECTED_SUM_MIN)


def test_negative_duration_is_refused():
    assert raises(ValueError, lambda: Duration(NEGATIVE_MIN))


for test in [test_durations_add_up, test_negative_duration_is_refused]:
    try:
        test()
        print(f"vert  : {test.__name__}")
    except AssertionError:
        print(f"rouge : {test.__name__}")
```

## Règle 2 — Écrire le code le plus simple qui fait passer le test (vert)

Le test rouge dit exactement ce qui manque : un refus des valeurs négatives. On ajoute ce refus, et rien d'autre. La méthode `__post_init__` d'une classe de données (dataclass) s'exécute juste après la création de l'objet ; c'est là que l'objet-valeur vérifie sa propre règle.

```python
@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self) -> None:
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")
```

On relance alors **tous** les tests, pas seulement le dernier. Ils sont tous verts : le cycle peut passer au remaniement. Si un ancien test devient rouge, la modification a cassé un comportement, et on le sait tout de suite.

Écrire le plus simple, c'est refuser le code « au cas où ». Une fonction que nul test n'exige est une fonction que nul test ne protège.

## Règle 3 — Remanier sans changer le comportement

Le **remaniement** (refactoring) améliore la structure du code sans changer ce qu'il fait. On renomme, on supprime un doublon, on nomme une constante. Les tests verts garantissent que le comportement n'a pas bougé.

- **Ce qu'on remanie.** Le code du domaine et le code des tests : un test illisible coûte aussi cher qu'un code illisible.
- **Quand on remanie.** Seulement quand tout est vert ; jamais en même temps qu'on ajoute un comportement.
- **Exemple.** Le calcul du total des interventions apparaît deux fois, dans `add_intervention()` et dans `remaining()` : on l'extrait dans une méthode `total()`.

Le remaniement n'ajoute aucun test. Si l'on a envie d'en ajouter un, c'est qu'un nouveau comportement arrive : on repart au rouge. Martin Fowler en a dressé le catalogue dans *Refactoring* (1999).

## Règle 4 — Un test = Préparer, Agir, Vérifier

Chaque test suit le même plan en trois blocs, séparés par une ligne vide. On l'appelle aussi « Arrange, Act, Assert », ou « Given, When, Then » quand on l'écrit avec l'expert métier.

- **Préparer.** On construit l'état de départ : un bon `WO-2026-014` sur la `PRESSE-03`, budget 480 min, avec trois interventions.
- **Agir.** On appelle **une seule** opération du domaine, celle que le test étudie.
- **Vérifier.** On compare le résultat à l'attendu, avec une ou deux assertions sur le même comportement.

Un test qui agit deux fois vérifie deux comportements. Quand il échoue, on ne sait pas lequel est en cause : on le coupe en deux tests.

```python
def test_remaining_budget_after_three_interventions():
    order = WorkOrder(ORDER_ID, MACHINE, Duration(BUDGET_MIN))
    for minutes in INTERVENTIONS_MIN:
        order.add_intervention(Intervention("réglage", Duration(minutes)))

    remaining = order.remaining()

    assert remaining == Duration(EXPECTED_REMAINING_MIN)
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; interventions $d_1 = 90$, $d_2 = 150$ et $d_3 = 120$ min.
- **Méthode.** Le bloc Préparer cumule $T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360$ min ; le bloc Agir calcule le reste $R = B - T$.
- **Résultat.** Le bloc Vérifier attend $R = 480 - 360 = 120$ min.
- **Interprétation.** Le nom du test, son unique action et sa valeur attendue disent la même chose : le reste du budget.

## Règle 5 — Tester les invariants du domaine sans base de données

L'invariant du budget appartient à l'agrégat, pas à la base de données. On le teste donc en créant l'agrégat en mémoire, dans trois situations.

- **Ajout accepté.** Le total atteint $T = 360$ min, sous le budget $B = 480$ min.
- **Ajout refusé.** Ajouter $d = 180$ min ferait $T + d = 360 + 180 = 540 > B$ : l'agrégat lève `BudgetExceeded` et garde 360 min.
- **Bon clôturé.** Après `close()`, tout ajout est refusé, et l'événement de domaine `WorkOrderClosed` a été émis.

Tester un refus, c'est vérifier qu'une exception est levée : la fonction `raises` de la règle 1 suffit. Le test du dépassement s'écrit ainsi.

```python
def test_adding_beyond_budget_is_refused():
    order = new_order()
    extra = Intervention("changement de vérin", Duration(EXTRA_MIN))

    refused = raises(BudgetExceeded, lambda: order.add_intervention(extra))

    assert refused
    assert order.total() == Duration(EXPECTED_TOTAL_MIN)
```

La fonction `new_order()` prépare le bon `WO-2026-014` avec ses trois interventions. La clôture se teste en deux tests, un par comportement (règle 4) : le refus après `close()`, puis l'émission de `WorkOrderClosed`. L'exemple travaillé assemble ces tests avec le code complet de l'agrégat. Aucun n'ouvre de connexion : l'agrégat ne sait même pas qu'une base existe.

## Règle 6 — Remplacer l'infrastructure par une doublure de test

Le [cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md) `RecordIntervention` (enregistrer une intervention) lit un bon, lui ajoute une intervention et le sauvegarde. Il passe par un **port**, le `WorkOrderRepository` (dépôt des bons de travail). Ce port est une interface : `get(id)` et `save(order)`, décrite avec `typing.Protocol`. Un **adaptateur** est le code qui met en œuvre ce port avec une technique précise.

En production, un adaptateur range les bons dans les tables d'une [base relationnelle](../bases-de-donnees/bases-relationnelles-sql.md), interrogée en SQL (Structured Query Language). Dans les tests, on le remplace par une **doublure de test** : un objet qui prend la place d'une dépendance réelle. Le service le reçoit dans son constructeur, par [injection de dépendance](../python/poo-heritage-polymorphisme.md).

| Doublure | Ce qu'elle fait | Exemple dans la GMAO |
|---|---|---|
| Factice (dummy) | remplit un paramètre jamais utilisé | un nom de technicien quelconque |
| Bouchon (stub) | renvoie une réponse fixée d'avance | un dépôt qui rend toujours le même bon |
| Faux (fake) | vraie mise en œuvre, simplifiée | `InMemoryWorkOrderRepository`, un dictionnaire |
| Espion (spy) | enregistre les appels reçus | un compteur des appels à `save` |
| Simulacre (mock) | vérifie lui-même les appels attendus | une bibliothèque de simulacres |

Ces cinq noms viennent de Gerard Meszaros, *xUnit Test Patterns* (2007). Pour un dépôt, le **faux** est le meilleur choix. Il se comporte comme le vrai, et le test vérifie l'état final plutôt que la liste des appels.

```mermaid
flowchart TB
    T["Test<br/>test_record_..."] --> U["RecordIntervention<br/>cas d'utilisation"]
    U --> P["Port WorkOrderRepository<br/>get, save"]
    P --> F["Faux dépôt en mémoire<br/>pendant les tests"]
    P -.-> S["Adaptateur SQL<br/>en production"]
```

**Sur le schéma.**

- **Case Test.** Elle crée le faux dépôt, y range le bon `WO-2026-014`, puis appelle le cas d'utilisation.
- **Case RecordIntervention.** Le service ne connaît que le port ; il ignore quel adaptateur se trouve derrière.
- **Flèche pleine.** Pendant les tests, le faux dépôt, un simple dictionnaire, met en œuvre le port.
- **Flèche en pointillés.** En production, l'adaptateur SQL met en œuvre le même port ; le [cours suivant](architecture-hexagonale.md) le place dans l'infrastructure.
- **Interprétation.** Changer d'adaptateur ne change ni le domaine ni le service. Les tests restent rapides, et ils vérifient le vrai code du domaine.

## Tableau des termes

| Terme | Signification | Exemple (GMAO de l'atelier) |
|---|---|---|
| Test automatique | fonction qui compare le résultat obtenu à l'attendu | `test_total_of_three_interventions` |
| Assertion | condition vérifiée par `assert` | `assert total == Duration(360)` |
| TDD | développement piloté par les tests : rouge, vert, remaniement | écrire le test du refus avant le refus |
| Liste des tests | comportements à couvrir, écrits avant de coder | addition, égalité, refus d'une durée négative |
| Remaniement | changer la structure sans changer le comportement | extraire `total()` |
| Préparer, Agir, Vérifier | plan en trois blocs d'un test | bon, ajout de 180 min, refus |
| Invariant | condition toujours vraie dans l'agrégat | total des interventions inférieur ou égal à 480 min |
| Doublure de test | objet qui remplace une dépendance réelle | faux dépôt en mémoire |
| Port | interface dont le domaine a besoin | `WorkOrderRepository` |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Langage omniprésent<br/>et contextes délimités"] --> B["Entités, objets-valeurs<br/>et agrégats"]
    B --> C["Tests d'abord<br/>les invariants vérifiés"]
    C --> D["Architecture hexagonale<br/>ports et adaptateurs"]
```

Le [premier cours](ddd-langage-et-contextes.md) a fixé les mots du contexte Maintenance : bon de travail, intervention, technicien. Le [deuxième](entites-objets-valeurs-agregats.md) en a fait des objets : l'objet-valeur `Duration`, l'agrégat `WorkOrder` et son invariant de 480 min.

Ce cours vérifie ces objets par des tests écrits avant eux. Le faux dépôt prépare le [cours suivant](architecture-hexagonale.md) : l'architecture hexagonale généralise l'idée, avec un port par dépendance et un adaptateur par technique. Les tests suivent aussi le rythme des itérations de [Scrum](../../management-de-projet/fil-2-agilite/scrum.md) : une fonctionnalité n'est « terminée » que si ses tests passent.

# Exemple travaillé

L'équipe construit l'agrégat `WorkOrder` par les tests, en partant de l'objet-valeur `Duration` déjà testé (règles 1 et 2).

On note $B = 480$ min le budget, $d_1 = 90$, $d_2 = 150$ et $d_3 = 120$ min les trois interventions, $T$ leur total, $R = B - T$ le reste et $d$ la durée d'un nouvel ajout. L'invariant s'écrit $T + d \leq B$.

**Étape 1 — Écrire la liste des tests.** On traduit les phrases du chef d'atelier en comportements. Il y en a cinq : total des interventions, reste du budget, refus au-delà du budget, refus après clôture, événement de clôture. On les prend dans cet ordre, du plus simple au plus riche.

**Étape 2 — Premier cycle, le total.** Le test `test_total_of_three_interventions` attend 360 min. Il est rouge : `WorkOrder` n'existe pas, et Python lève `NameError`. On écrit la classe, une liste d'interventions et `total()`. Le test passe.

$$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360$$

**Étape 3 — Deuxième cycle, le reste.** Le test `test_remaining_budget` attend 120 min. Il est rouge : la méthode `remaining()` n'existe pas, et Python lève `AttributeError`. On écrit `remaining()`, qui retranche le total du budget. Au remaniement, on remplace le nombre 480 du test par la constante `BUDGET_MIN`.

$$R = B - T = 480 - 360 = 120$$

**Étape 4 — Troisième cycle, l'invariant.** Le test `test_adding_beyond_budget_is_refused` ajoute 180 min. Il est rouge : sans contrôle, l'agrégat accepte et monte à 540 min. On ajoute la comparaison au budget dans `add_intervention()`, et le test passe.

$$T + d = 360 + 180 = 540 > 480$$

**Étape 5 — Le test de frontière.** On ajoute un test que la liste avait oublié : 120 min tout juste doivent être acceptées. Il passe aussitôt avec `>` : on écrit `>=` une fois, exprès, pour le voir rouge, puis on remet `>`. C'est lui qui aurait attrapé l'erreur du début de ce cours.

$$T + d = 360 + 120 = 480 \leq 480$$

**Étape 6 — Derniers cycles, la clôture.** Deux tests, un par comportement : après `close()`, tout ajout est refusé ; `close()` émet `WorkOrderClosed`. On écrit l'indicateur `_closed`, puis l'émission de l'événement. Les six tests sont verts.

**Ce que cela représente.**

- **Données.** Budget 480 min ; interventions de 90, 150 et 120 min ; ajouts essayés de 180 et 120 min.
- **Méthode.** Chaque ajout $d$ est comparé au budget par $T + d \leq B$ : $360 + 180 = 540 > 480$ et $360 + 120 = 480 \leq 480$.
- **Résultat.** L'ajout de 180 min est refusé, celui de 120 min accepté ; le reste vaut $R = B - T = 480 - 360 = 120$ min.
- **Interprétation.** Six tests décrivent l'agrégat ; aucune ligne de `WorkOrder` n'a été écrite sans un test rouge qui la demandait.

Le code final et ses six tests :

```python run
from collections.abc import Callable
from dataclasses import dataclass

ORDER_ID = "WO-2026-014"
MACHINE = "PRESSE-03"
BUDGET_MIN = 480
INTERVENTIONS_MIN = (90, 150, 120)
EXTRA_MIN = 180
EXPECTED_TOTAL_MIN = 360
EXPECTED_REMAINING_MIN = 120


class BudgetExceeded(Exception):
    """The intervention would exceed the work order budget."""


class WorkOrderClosedError(Exception):
    """A closed work order accepts no intervention."""


@dataclass(frozen=True)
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
class Intervention:
    label: str
    duration: Duration


@dataclass(frozen=True)
class WorkOrderClosed:
    work_order_id: str
    total: Duration


class WorkOrder:
    def __init__(self, work_order_id: str, machine: str,
                 budget: Duration) -> None:
        self.work_order_id = work_order_id
        self.machine = machine
        self.budget = budget
        self.events: list[WorkOrderClosed] = []
        self._interventions: list[Intervention] = []
        self._closed = False

    def total(self) -> Duration:
        durations = (item.duration for item in self._interventions)
        return sum(durations, Duration(0))

    def remaining(self) -> Duration:
        return self.budget - self.total()

    def add_intervention(self, intervention: Intervention) -> None:
        if self._closed:
            raise WorkOrderClosedError(self.work_order_id)
        new_total = self.total() + intervention.duration
        if new_total.minutes > self.budget.minutes:
            raise BudgetExceeded(self.work_order_id)
        self._interventions.append(intervention)

    def close(self) -> None:
        self._closed = True
        self.events.append(WorkOrderClosed(self.work_order_id,
                                           self.total()))


def raises(error: type[Exception], action: Callable[[], object]) -> bool:
    try:
        action()
    except error:
        return True
    return False


def new_order() -> WorkOrder:
    order = WorkOrder(ORDER_ID, MACHINE, Duration(BUDGET_MIN))
    for minutes in INTERVENTIONS_MIN:
        order.add_intervention(Intervention("réglage", Duration(minutes)))
    return order


def test_total_of_three_interventions():
    order = new_order()

    total = order.total()

    assert total == Duration(EXPECTED_TOTAL_MIN)


def test_remaining_budget():
    order = new_order()

    remaining = order.remaining()

    assert remaining == Duration(EXPECTED_REMAINING_MIN)


def test_adding_beyond_budget_is_refused():
    order = new_order()
    extra = Intervention("changement de vérin", Duration(EXTRA_MIN))

    refused = raises(BudgetExceeded, lambda: order.add_intervention(extra))

    assert refused
    assert order.total() == Duration(EXPECTED_TOTAL_MIN)


def test_adding_up_to_budget_is_accepted():
    order = new_order()
    last = Intervention("graissage", Duration(EXPECTED_REMAINING_MIN))

    order.add_intervention(last)

    assert order.total() == Duration(BUDGET_MIN)


def test_closed_order_refuses_intervention():
    order = new_order()
    order.close()
    late = Intervention("contrôle", Duration(INTERVENTIONS_MIN[0]))

    refused = raises(WorkOrderClosedError,
                     lambda: order.add_intervention(late))

    assert refused


def test_closing_emits_event():
    order = new_order()

    order.close()

    expected = WorkOrderClosed(ORDER_ID, Duration(EXPECTED_TOTAL_MIN))
    assert order.events == [expected]


TESTS = [test_total_of_three_interventions, test_remaining_budget,
         test_adding_beyond_budget_is_refused,
         test_adding_up_to_budget_is_accepted,
         test_closed_order_refuses_intervention, test_closing_emits_event]
for test in TESTS:
    test()
    print(f"vert : {test.__name__}")
order = new_order()
print(f"{len(TESTS)} tests réussis")
print(f"Total {order.total().minutes} min, "
      f"reste {order.remaining().minutes} min")
```

# Pièges classiques

> **Piège classique** : écrire le test après le code, et ne jamais le voir rouge. Un test sans `assert`, ou qui compare le code à lui-même, passe toujours.
>
> Il donne une fausse assurance : le jour où l'invariant casse, il reste vert.
>
> Moyen de détection : avant de corriger le code, lancer le nouveau test et lire son échec ; sinon, casser exprès le code une fois et vérifier que le test devient rouge.

> **Piège n°2** : tester l'invariant à travers la base de données. Le test crée des tables, insère des lignes, puis lit le résultat ; il prend des secondes au lieu de millisecondes.
>
> Il échoue aussi pour des raisons étrangères à la règle : serveur arrêté, table mal vidée. On finit par ne plus le lancer.
>
> Moyen de détection : un test du domaine n'importe que le domaine ; la base de données n'apparaît que dans les tests de l'adaptateur SQL.

> **Piège n°3** : tester les détails internes. Un test qui lit `order._interventions` ou compte les appels à une méthode privée casse au premier remaniement.
>
> Le comportement n'a pas changé, mais le test est rouge : on perd confiance dans tous les tests.
>
> Moyen de détection : un test n'appelle que les méthodes publiques de la racine de l'agrégat, `add_intervention()`, `total()`, `remaining()`, `close()`, comme le ferait un cas d'utilisation.

> **Piège n°4** : oublier la frontière. Les tests à 360 et 540 min passent avec `>` comme avec `>=`.
>
> Seul un test à 480 min tout juste distingue les deux écritures, et c'est la valeur que le chef d'atelier utilise le plus.
>
> Moyen de détection : pour chaque comparaison de l'invariant, écrire un test à la valeur limite et un test juste au-dessus (exercice 2).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les tests de l'objet-valeur Duration

On reprend la liste des tests de la règle 1 pour l'objet-valeur `Duration`.

1. Écrivez les trois tests, au plan Préparer, Agir, Vérifier : l'addition, l'égalité par valeur et le refus d'une durée négative.
2. Ajoutez un test qui vérifie que la somme des trois interventions du bon `WO-2026-014` vaut 360 min.

**Solution.**

Le test d'addition attend $90 + 150 = 240$ min. Le test d'égalité crée deux `Duration(120)` distinctes et vérifie qu'elles sont égales : un objet-valeur se compare par sa valeur, pas par son identité. Le test de refus attend `ValueError` pour $-15$ min.

Le quatrième test additionne les trois durées à partir de `Duration(0)` et attend 360 min. Les quatre tests passent avec la `Duration` de la règle 2.

::: demonstration

**Données.** Durées $d_1 = 90$, $d_2 = 150$ et $d_3 = 120$ min ; une valeur négative $d = -15$ min ; `Duration` refuse le négatif, sait s'additionner et, comme classe de données, compare ses objets par la valeur de leur champ `minutes`.

**On cherche.** La valeur attendue de chaque test, et la preuve que les quatre tests passent.

**Raisonnement.** Démonstration directe : on calcule chaque valeur attendue à partir des règles de `Duration`, puis on la compare au résultat du code.

**Étape 1, l'addition.** Par définition de `__add__`, la somme de deux durées a pour minutes la somme de leurs minutes :

$$d_1 + d_2 = 90 + 150 = 240$$

**Étape 2, l'égalité par valeur.** La méthode `__eq__` d'une classe de données compare les champs. Or les deux objets ont le même champ, $120 = 120$ : ils sont donc égaux, alors que ce sont deux objets distincts (`is not` est vrai).

**Étape 3, la somme des trois interventions.** On note $S$ la somme calculée par `sum()`.

:::: calcul Somme des trois interventions
- [3] `sum()` part de l'élément neutre de l'addition, `Duration(0)`, qui lui sert de valeur de départ.
- [4] Ajouter 0 min ne change pas une durée : $0 + d_1 = 0 + 90 = 90$.
- [3] On ajoute la deuxième intervention : $90 + d_2 = 90 + 150 = 240$.
- [3] On ajoute la troisième intervention : $240 + d_3 = 240 + 120 = 360$.
- [4] Chaque somme partielle est positive, donc `__post_init__` ne refuse aucune durée intermédiaire.
- [2] On additionne les trois durées :

  $$S = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360$$

- [1] Résultat : $S = 360$ min.

::::

**Étape 4, le refus.** Or $d = -15 < 0$ : la condition de `__post_init__` est vraie, donc `ValueError` est levée, ce que le test attend.

**Conclusion.** Les 4 tests passent : l'addition donne 240 min, deux `Duration(120)` sont égales, la somme des trois interventions vaut 360 min, et $-15$ min est refusée.

:::

```python run
from collections.abc import Callable
from dataclasses import dataclass

FIRST_MIN = 90
SECOND_MIN = 150
THIRD_MIN = 120
NEGATIVE_MIN = -15
EXPECTED_PAIR_MIN = 240
EXPECTED_TOTAL_MIN = 360


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self) -> None:
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")

    def __add__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes + other.minutes)


def raises(error: type[Exception], action: Callable[[], object]) -> bool:
    try:
        action()
    except error:
        return True
    return False


def test_durations_add_up():
    first = Duration(FIRST_MIN)
    second = Duration(SECOND_MIN)

    total = first + second

    assert total == Duration(EXPECTED_PAIR_MIN)


def test_equal_by_value():
    left = Duration(THIRD_MIN)
    right = Duration(THIRD_MIN)

    same = left == right

    assert same and left is not right


def test_negative_duration_is_refused():
    assert raises(ValueError, lambda: Duration(NEGATIVE_MIN))


def test_sum_of_three_interventions():
    all_min = (FIRST_MIN, SECOND_MIN, THIRD_MIN)
    durations = [Duration(minutes) for minutes in all_min]

    total = sum(durations, Duration(0))

    assert total == Duration(EXPECTED_TOTAL_MIN)


TESTS = [test_durations_add_up, test_equal_by_value,
         test_negative_duration_is_refused,
         test_sum_of_three_interventions]
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis")
pair = Duration(FIRST_MIN) + Duration(SECOND_MIN)
total = pair + Duration(THIRD_MIN)
print(f"Somme : {pair.minutes} min puis {total.minutes} min")
```

## Exercice 2 — Les tests à la frontière du budget

Le bon `WO-2026-014` porte déjà 360 min d'interventions, pour un budget de 480 min. Un développeur hésite entre deux écritures de l'invariant : refuser si `new_total > budget`, ou si `new_total >= budget`.

1. Quelle est la plus grande intervention que l'on peut encore ajouter ?
2. Quel test distingue les deux écritures ? Montrez qu'un test à 180 min ne suffit pas.

**Solution.**

Le reste vaut $480 - 360 = 120$ min. Une intervention de 120 min amène le total à 480 min, et l'invariant « total inférieur ou égal au budget » l'accepte. C'est la plus grande intervention possible.

Un ajout de 180 min est refusé par les deux écritures, donc ce test ne les distingue pas. Seul un test à 120 min, accepté avec `>` et refusé avec `>=`, les sépare. On l'accompagne d'un test à 121 min, refusé par les deux : il fixe la frontière par le haut.

::: demonstration

**Données.** Total actuel $T = 360$ min ; budget $B = 480$ min ; invariant : $T + d \leq B$ pour une intervention de durée $d$, nombre entier de minutes positif ou nul. L'écriture `>` refuse si $T + d > B$, l'écriture `>=` refuse si $T + d \geq B$.

**On cherche.** La plus grande durée $d$ acceptée, et les valeurs de test qui séparent `>` de `>=`.

**Raisonnement.** Raisonnement par disjonction de cas : on traite séparément $d \leq 120$ et $d > 120$, qui couvrent toutes les durées entières.

**Étape 1, la valeur limite.** On isole $d$ dans l'invariant.

:::: calcul Plus grande intervention acceptée
- [2] L'invariant s'écrit :

  $$T + d \leq B$$

- [4] On retranche $T$ des deux membres ; le sens de l'inégalité ne change pas :

  $$T + d - T \leq B - T$$

- [3] On simplifie le membre de gauche, $T - T = 0$ :

  $$d \leq B - T$$

- [3] Application numérique : $B - T = 480 - 360 = 120$.
- [1] Résultat :

  $$d \leq 120$$

::::

**Étape 2, premier cas : $d \leq 120$.** Le nouveau total vérifie $360 + d \leq 480$ : l'invariant accepte l'ajout. Si $d < 120$, alors $360 + d < 480$ et les deux écritures acceptent. Si $d = 120$, le total vaut exactement $360 + 120 = 480$ min : l'écriture `>=` le refuse à tort, l'écriture `>` l'accepte.

**Étape 3, second cas : $d > 120$.** Les durées sont des minutes entières, donc $d \geq 121$, puis $360 + d \geq 481 > 480$. Les deux écritures refusent. Or $d = 180$, qui donne $360 + 180 = 540$ min, tombe dans ce cas : il ne les distingue donc pas.

**Conclusion.** Les deux cas couvrent toutes les durées. La plus grande intervention acceptée dure 120 min. Seul le test à 120 min (accepté) distingue `>` de `>=` ; le test à 121 min (refusé) fixe la frontière par le haut, et le test à 180 min ne distingue rien.

:::

```python run
BUDGET_MIN = 480
CURRENT_MIN = 360
LIMIT_MIN = 120
JUST_ABOVE_MIN = 121
EXTRA_MIN = 180


def refused_with_greater(added: int) -> bool:
    return CURRENT_MIN + added > BUDGET_MIN


def refused_with_greater_or_equal(added: int) -> bool:
    return CURRENT_MIN + added >= BUDGET_MIN


def test_limit_is_accepted():
    assert not refused_with_greater(LIMIT_MIN)


def test_just_above_is_refused():
    assert refused_with_greater(JUST_ABOVE_MIN)


def test_extra_is_refused():
    assert refused_with_greater(EXTRA_MIN)


TESTS = [test_limit_is_accepted, test_just_above_is_refused,
         test_extra_is_refused]
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis avec l'écriture >")
largest_min = BUDGET_MIN - CURRENT_MIN
print(f"Plus grande intervention : {largest_min} min")
for added in (LIMIT_MIN, JUST_ABOVE_MIN, EXTRA_MIN):
    strict_verdict = refused_with_greater(added)
    wide_verdict = refused_with_greater_or_equal(added)
    differs = strict_verdict != wide_verdict
    verdict = "distingue" if differs else "ne distingue pas"
    print(f"Test à {added} min : {verdict} > et >=")
```

## Exercice 3 — Tester le cas d'utilisation avec un faux dépôt (exercice pivot : doublure de test)

Le service d'application `RecordIntervention`, le code qui exécute le cas d'utilisation, reçoit un `WorkOrderRepository` dans son constructeur. Sa méthode `execute(work_order_id, label, minutes)` lit le bon, lui ajoute l'intervention, puis le sauvegarde. Le dépôt SQL n'est pas encore écrit.

Le faux dépôt `InMemoryWorkOrderRepository` range les bons dans un dictionnaire et compte les appels à `save`. On y range le bon `WO-2026-014` avec deux interventions de 90 et 150 min.

1. Écrivez un test qui enregistre 120 min et vérifie le total sauvegardé.
2. Écrivez un test qui enregistre ensuite 180 min et vérifie que rien n'est sauvegardé.
3. Écrivez un test qui vérifie le refus sur un bon clôturé.

**Solution.**

Après l'ajout de 120 min, le total vaut $90 + 150 + 120 = 360$ min et le dépôt a reçu un appel à `save`. L'ajout de 180 min ferait 540 min : `BudgetExceeded` est levée avant `save`, donc le compteur ne bouge pas et le bon garde 360 min.

Sur un bon clôturé, `WorkOrderClosedError` est levée. Aucun de ces tests n'ouvre de base de données.

::: demonstration

**Données.** Bon `WO-2026-014`, budget $B = 480$ min, interventions de 90 et 150 min ; ajouts de 120 puis 180 min ; `execute` appelle `get`, puis `add_intervention`, puis `save`.

**On cherche.** L'état du faux dépôt après chaque appel : total sauvegardé et nombre d'appels à `save`.

**Raisonnement.** Démonstration directe pour l'ajout de 120 min et le bon clôturé. Démonstration par l'absurde pour le refus : supposons l'ajout de 180 min sauvegardé, et montrons que cela contredit l'invariant $T + d \leq B$.

**Étape 1, l'ajout de 120 min.** On calcule le nouveau total et on le compare au budget.

:::: calcul Total après l'ajout de 120 min
- [3] Total de départ : $T_0 = d_1 + d_2 = 90 + 150 = 240$ min.
- [3] Nouveau total, avec $d = 120$ : $T = T_0 + d = 240 + 120 = 360$ min.
- [4] Or $360 \leq 480$ : l'invariant est respecté, `add_intervention()` ne lève rien et `execute` atteint `save`, appelé une fois.
- [1] Résultat :

  $$T = 360 \text{ min}$$

::::

**Étape 2, l'ajout de 180 min.** Supposons que le dépôt ait sauvegardé ce bon avec l'ajout $d = 180$ min. Or `execute` n'appelle `save` qu'après le retour sans erreur de `add_intervention()`, qui n'ajoute que si $T + d \leq B$. On aurait donc :

$$T + d = 360 + 180 = 540 \leq 480$$

Cela contredit $540 > 480$. La supposition est donc fausse : `BudgetExceeded` est levée avant `save`, le compteur reste à 1 et le bon garde 360 min.

**Étape 3, le bon clôturé.** Après `close()`, `add_intervention()` lève `WorkOrderClosedError` avant toute comparaison au budget, donc `save` n'est pas appelé non plus.

**Conclusion.** Le faux dépôt garde un total de 360 min, avec un seul appel à `save` (aucun sur le bon clôturé) ; les 3 tests passent sans base de données.

:::

```python run
from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

ORDER_ID = "WO-2026-014"
BUDGET_MIN = 480
STARTING_MIN = (90, 150)
ADDED_MIN = 120
EXTRA_MIN = 180
EXPECTED_TOTAL_MIN = 360


class BudgetExceeded(Exception):
    """The intervention would exceed the work order budget."""


class WorkOrderClosedError(Exception):
    """A closed work order accepts no intervention."""


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self) -> None:
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")

    def __add__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes + other.minutes)


@dataclass(frozen=True)
class Intervention:
    label: str
    duration: Duration


class WorkOrder:
    def __init__(self, work_order_id: str, budget: Duration) -> None:
        self.work_order_id = work_order_id
        self.budget = budget
        self._interventions: list[Intervention] = []
        self._closed = False

    def total(self) -> Duration:
        durations = (item.duration for item in self._interventions)
        return sum(durations, Duration(0))

    def add_intervention(self, intervention: Intervention) -> None:
        if self._closed:
            raise WorkOrderClosedError(self.work_order_id)
        new_total = self.total() + intervention.duration
        if new_total.minutes > self.budget.minutes:
            raise BudgetExceeded(self.work_order_id)
        self._interventions.append(intervention)

    def close(self) -> None:
        self._closed = True


class WorkOrderRepository(Protocol):
    def get(self, work_order_id: str) -> WorkOrder: ...

    def save(self, order: WorkOrder) -> None: ...


class InMemoryWorkOrderRepository:
    """Fake repository for the tests: a dict, plus a count of saves."""

    def __init__(self, *orders: WorkOrder) -> None:
        self._orders = {order.work_order_id: order for order in orders}
        self.save_calls = 0

    def get(self, work_order_id: str) -> WorkOrder:
        return self._orders[work_order_id]

    def save(self, order: WorkOrder) -> None:
        self._orders[order.work_order_id] = order
        self.save_calls += 1


class RecordIntervention:
    """Use case: record an intervention on a work order."""

    def __init__(self, repository: WorkOrderRepository) -> None:
        self._repository = repository

    def execute(self, work_order_id: str, label: str,
                minutes: int) -> None:
        order = self._repository.get(work_order_id)
        order.add_intervention(Intervention(label, Duration(minutes)))
        self._repository.save(order)


def raises(error: type[Exception], action: Callable[[], object]) -> bool:
    try:
        action()
    except error:
        return True
    return False


def prepared_repository() -> InMemoryWorkOrderRepository:
    order = WorkOrder(ORDER_ID, Duration(BUDGET_MIN))
    for minutes in STARTING_MIN:
        order.add_intervention(Intervention("réglage", Duration(minutes)))
    return InMemoryWorkOrderRepository(order)


def test_record_saves_new_total():
    repository = prepared_repository()
    use_case = RecordIntervention(repository)

    use_case.execute(ORDER_ID, "graissage", ADDED_MIN)

    assert repository.get(ORDER_ID).total() == Duration(EXPECTED_TOTAL_MIN)
    assert repository.save_calls == 1


def test_refused_intervention_is_not_saved():
    repository = prepared_repository()
    use_case = RecordIntervention(repository)
    use_case.execute(ORDER_ID, "graissage", ADDED_MIN)

    refused = raises(BudgetExceeded, lambda: use_case.execute(
        ORDER_ID, "changement de vérin", EXTRA_MIN))

    assert refused and repository.save_calls == 1
    assert repository.get(ORDER_ID).total() == Duration(EXPECTED_TOTAL_MIN)


def test_closed_order_is_not_saved():
    repository = prepared_repository()
    repository.get(ORDER_ID).close()
    use_case = RecordIntervention(repository)

    refused = raises(WorkOrderClosedError, lambda: use_case.execute(
        ORDER_ID, "contrôle", ADDED_MIN))

    assert refused and repository.save_calls == 0


TESTS = [test_record_saves_new_total,
         test_refused_intervention_is_not_saved,
         test_closed_order_is_not_saved]
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis, sans base de données")
repository = prepared_repository()
use_case = RecordIntervention(repository)
use_case.execute(ORDER_ID, "graissage", ADDED_MIN)
total = repository.get(ORDER_ID).total().minutes
print(f"Total sauvegardé : {total} min ; appels à save : "
      f"{repository.save_calls}")
refused = raises(BudgetExceeded, lambda: use_case.execute(
    ORDER_ID, "changement de vérin", EXTRA_MIN))
verdict = "refusé" if refused else "accepté"
print(f"Ajout de {EXTRA_MIN} min {verdict} : "
      f"{total} + {EXTRA_MIN} = {total + EXTRA_MIN} min > {BUDGET_MIN} min")
print(f"Appels à save après le refus : {repository.save_calls}")
```

# Ce qu'il faut retenir

- Le développement piloté par les tests écrit le test avant le code, par cycles courts : rouge, vert, remaniement.

- Un test qu'on n'a jamais vu échouer ne prouve rien ; on le lance rouge avant d'écrire le code.

- Au vert, on écrit le code le plus simple qui passe ; au remaniement, on change la structure sans changer le comportement.

- Chaque test suit le plan Préparer, Agir, Vérifier, avec une seule action, et porte un nom tiré du langage du domaine.

- Les invariants de l'agrégat se testent en mémoire, sans base de données, avec un test à la valeur limite et un juste au-dessus.

  - $\boldsymbol{T + d \leq B}$, soit $\boldsymbol{360 + 120 = 480 \leq 480}$ accepté et $\boldsymbol{360 + 180 = 540 > 480}$ refusé

- Le cas d'utilisation se teste avec une doublure du port : un faux dépôt en mémoire remplace l'adaptateur SQL.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Choisir quoi coder ensuite | la liste des tests, du plus simple au plus riche | Règle 1 |
| Commencer un comportement | un test qui échoue, pour la bonne raison | Règle 1 |
| Faire passer le test | le code le plus simple, puis relancer tous les tests | Règle 2 |
| Améliorer le code | remanier quand tout est vert, sans ajouter de comportement | Règle 3 |
| Écrire un test lisible | Préparer, Agir (une seule action), Vérifier | Règle 4 |
| Vérifier un refus | `raises(BudgetExceeded, action)` | Règle 5 |
| Tester un invariant | agrégat en mémoire ; valeur limite et juste au-dessus | Règle 5, exercice 2 |
| Tester un cas d'utilisation | faux dépôt en mémoire derrière le port | Règle 6, exercice 3 |
| Choisir une doublure | factice, bouchon, faux, espion, simulacre | Règle 6 |

# Ressources et liens

- [Martin Fowler, « Test Driven Development » : le cycle rouge, vert, remaniement](https://martinfowler.com/bliki/TestDrivenDevelopment.html)
- [Martin Fowler, « Test Double » : les cinq sortes de doublures](https://martinfowler.com/bliki/TestDouble.html)
- [Martin Fowler, « Given When Then » : le plan en trois temps d'un test](https://martinfowler.com/bliki/GivenWhenThen.html)
- [Kent Beck, *Test-Driven Development: By Example* (2002)](https://www.oreilly.com/library/view/test-driven-development/0321146530/)
- [Vaughn Vernon, *Implementing Domain-Driven Design* (2013)](https://www.oreilly.com/library/view/implementing-domain-driven-design/9780133039900/)
- [Eric Evans, *DDD Reference*, résumé gratuit des motifs du DDD (Domain Language)](https://www.domainlanguage.com/ddd/reference/)
- [Alistair Cockburn, l'architecture hexagonale (ports et adaptateurs)](https://alistair.cockburn.us/hexagonal-architecture/)
- [Documentation Python : l'instruction assert](https://docs.python.org/fr/3/reference/simple_stmts.html#the-assert-statement)
- [Documentation Python : erreurs et exceptions](https://docs.python.org/fr/3/tutorial/errors.html)
- [Documentation Python : les classes de données (dataclasses)](https://docs.python.org/fr/3/library/dataclasses.html)
- [Documentation Python : typing et les protocoles](https://docs.python.org/fr/3/library/typing.html#protocols)
