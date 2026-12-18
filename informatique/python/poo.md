---
id: Timmy-INF-PYT-POO-001
titre: Programmation orientée objet en Python
niveau: debutant
classe: Terminale
tags: [terminale, python, poo, classe, objet, attribut, methode, encapsulation, nsi, ddd]
ordre: 1
resume: Une classe décrit un type d'objet, ses attributs et ses méthodes ; chaque objet créé à partir d'elle en est une instance. Ce cours écrit le bon de travail de la GMAO de l'atelier, cache son total derrière une interface qui refuse un dépassement de budget, puis fige la durée en objet-valeur avec une classe de données.
---

> **Fil rouge (programmation objet, gestion de la maintenance de l'atelier)** · **Référentiel : documentation officielle de Python 3, tutoriel « Classes » ; Eric Evans, *Domain-Driven Design* (2003)** · **Vient de** : [Algorithmique et boucles](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md) · **Sert à** : [Héritage et polymorphisme en Python](poo-heritage-polymorphisme.md), [UML (Unified Modeling Language) 2 : les diagrammes de structure](../uml/uml2-par-la-pratique.md), [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md)
>
> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubrique « Structures de données » : contenu « Vocabulaire de la programmation objet : classes, attributs, méthodes, objets. » ; capacités attendues « Écrire la définition d'une classe. Accéder aux attributs et méthodes d'une classe. » ; contenu « Structures de données, interface et implémentation. », capacité « Distinguer interface et implémentation. »

# Ce que la notion représente

## Le problème : des variables éparpillées

Une petite et moyenne entreprise (PME) d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le chef d'atelier ouvre un **bon de travail** : la fiche qui regroupe les réparations faites sur une machine.

Le bon `WO-2026-014` porte sur la presse `PRESSE-03`. Son budget est de 480 min, une journée de 8 h. Les techniciens y notent trois interventions de 90, 150 et 120 min.

Sans objet, on range ces données dans des variables séparées : `order_id`, `machine`, `budget`, `total`. Pour un second bon, il en faut quatre autres. Rien n'empêche alors une fonction d'ajouter 180 min au mauvais total, ou de dépasser le budget.

La **programmation orientée objet** (POO) regroupe dans un même objet les données d'une chose du métier et les opérations permises sur elle. Le programme de terminale en donne le vocabulaire : classe, attribut, méthode, objet.

## Classe et objet

Une **classe** est la définition d'un nouveau type : elle décrit les données que porte chaque objet de ce type et les opérations qu'il sait faire. On l'écrit une seule fois.

Un **objet** est une valeur créée à partir d'une classe. On dit aussi qu'il est une **instance** de cette classe. Créer un objet s'appelle **instancier** la classe. La classe `WorkOrder` (« bon de travail ») décrit tous les bons. Les bons `WO-2026-014` et `WO-2026-015` sont deux objets distincts de cette même classe.

## Attribut et méthode

Un **attribut** est une donnée rattachée à un objet. Chaque bon a ses propres attributs : son identifiant, sa machine, son budget, son total.

Une **méthode** est une fonction définie dans la classe, qui agit sur un objet. On l'appelle sur un objet précis : `order.add_intervention(90)` ajoute 90 min au bon `order`, et à lui seul.

On accède à un attribut ou à une méthode par la **notation pointée** : le nom de l'objet, un point, puis le nom de l'attribut ou de la méthode.

## Interface et implémentation

L'**interface** d'une classe est la liste des méthodes que l'on peut appeler, avec ce qu'elles font. L'**implémentation** est la façon dont elles sont écrites : les attributs internes et le code des méthodes.

L'**encapsulation** consiste à ne passer que par l'interface. Le bon de travail garde son total pour lui ; on ne peut que lui demander d'ajouter une intervention. Avant d'ajouter, il vérifie son budget.

Une règle du métier qui doit être vraie à tout instant s'appelle un **invariant**. Ici, le total des interventions ne dépasse jamais le budget de 480 min.

```mermaid
classDiagram
    class WorkOrder {
        +order_id : str
        +machine : str
        +budget_minutes : int
        -_total_minutes : int
        +add_intervention(minutes)
        +remaining() int
        +close()
    }
```

**Sur le schéma.**

- **Nom de la classe.** En haut, `WorkOrder` : le type « bon de travail ».
- **Attributs.** Au milieu ; le signe `+` marque ce qui est public, le signe `-` ce qui est interne.
- **Méthodes.** En bas : l'interface que les autres parties du programme appellent.
- **Interprétation.** Le total est interne : seule `add_intervention` le modifie, après avoir vérifié le budget.

# Les règles et les outils

## Règle 1 — On définit une classe avec `class`, on l'instancie en l'appelant

La définition commence par le mot-clé `class`, suivi du nom de la classe. Le guide de style de Python, la PEP (Python Enhancement Proposal) 8, demande que ce nom s'écrive en `CamelCase` : `WorkOrder`.

- **Constructeur.** La méthode spéciale `__init__` est appelée à chaque création d'objet ; elle donne leur valeur de départ aux attributs.
- **Le paramètre `self`.** Premier paramètre de toute méthode, il désigne l'objet sur lequel la méthode agit.
- **Instanciation.** On appelle la classe comme une fonction : `WorkOrder("WO-2026-014", "PRESSE-03", 480)` crée un objet.

```python run
PRESS_BUDGET_MINUTES = 480
LATHE_BUDGET_MINUTES = 240


class WorkOrder:
    """A work order of the Maintenance context."""

    def __init__(self, order_id, machine, budget_minutes):
        self.order_id = order_id
        self.machine = machine
        self.budget_minutes = budget_minutes
        self.total_minutes = 0


order = WorkOrder("WO-2026-014", "PRESSE-03", PRESS_BUDGET_MINUTES)
other = WorkOrder("WO-2026-015", "TOUR-01", LATHE_BUDGET_MINUTES)
print("Bon", order.order_id, "sur", order.machine)
print("Budget :", order.budget_minutes, "min ; total :",
      order.total_minutes, "min")
print("Budget de l'autre bon :", other.budget_minutes, "min")
print("Classe de order :", type(order).__name__)
```

## Règle 2 — On appelle une méthode sur un objet par la notation pointée

Une méthode s'écrit dans le corps de la classe, comme une fonction, avec `self` en premier paramètre. Python remplit `self` tout seul.

- **Appel.** `order.add_intervention(90)` équivaut à `WorkOrder.add_intervention(order, 90)` : l'objet devient `self`.
- **Accès aux attributs.** Dans la méthode, `self.total_minutes` désigne le total de cet objet-là.
- **Attribut de classe.** Une variable écrite directement dans le corps de la classe est partagée par tous les objets ; on la réserve aux constantes.

```python run
PRESS_BUDGET_MINUTES = 480
FIRST_REQUESTS = (90, 150, 120)


class WorkOrder:
    unit = "min"  # class attribute, shared by every work order

    def __init__(self, order_id, budget_minutes):
        self.order_id = order_id
        self.budget_minutes = budget_minutes
        self.total_minutes = 0

    def add_intervention(self, minutes):
        self.total_minutes = self.total_minutes + minutes

    def remaining(self):
        return self.budget_minutes - self.total_minutes


order = WorkOrder("WO-2026-014", PRESS_BUDGET_MINUTES)
for minutes in FIRST_REQUESTS:
    order.add_intervention(minutes)
print("Total :", order.total_minutes, WorkOrder.unit)
print("Reste :", order.remaining(), order.unit)
same = WorkOrder.remaining(order) == order.remaining()
print("Deux écritures du même appel :", "identiques" if same else "non")
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; interventions $d_1 = 90$, $d_2 = 150$ et $d_3 = 120$ min.
- **Méthode.** Chaque appel ajoute une durée au total $T$, puis `remaining` calcule le reste :

  $$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \text{ min}$$

  $$B - T = 480 - 360 = 120 \text{ min}$$

- **Résultat.** $T = 360$ min et il reste 120 min.
- **Interprétation.** Cette classe accepte encore n'importe quel ajout : rien n'empêche $T$ de dépasser $B$. La règle 3 corrige ce défaut.

## Règle 3 — L'encapsulation : la méthode garde l'invariant

Pour protéger le budget, le bon doit être le seul à modifier son total. On distingue alors l'interface, publique, de l'implémentation, interne.

- **Attribut interne.** Un nom qui commence par un tiret bas, `_total_minutes`, signale « usage interne » : par convention, aucun code hors de la classe ne l'écrit.
- **Vérifier avant d'agir.** `add_intervention` calcule le nouveau total, le compare au budget, puis seulement modifie l'attribut.
- **Lecture seule.** Le décorateur `@property` permet de lire `order.total_minutes` comme un attribut, sans pouvoir l'affecter.
- **Erreur du métier.** Un refus lève une exception nommée dans les mots du métier : `BudgetExceededError`.

```python run
PRESS_BUDGET_MINUTES = 480
FIRST_REQUESTS = (90, 150, 120)
OVER_BUDGET_REQUEST = 180


class BudgetExceededError(Exception):
    """The intervention would exceed the work order budget."""


class WorkOrder:
    def __init__(self, order_id, budget_minutes):
        self.order_id = order_id
        self.budget_minutes = budget_minutes
        self._total_minutes = 0

    @property
    def total_minutes(self):
        return self._total_minutes

    def add_intervention(self, minutes):
        new_total = self._total_minutes + minutes
        if new_total > self.budget_minutes:
            raise BudgetExceededError(
                f"{new_total} min > {self.budget_minutes} min")
        self._total_minutes = new_total


order = WorkOrder("WO-2026-014", PRESS_BUDGET_MINUTES)
for minutes in FIRST_REQUESTS:
    order.add_intervention(minutes)
try:
    order.add_intervention(OVER_BUDGET_REQUEST)
except BudgetExceededError as error:
    print(f"Ajout de {OVER_BUDGET_REQUEST} min refusé :", error)
try:
    order.total_minutes = 0
except AttributeError:
    print("Affectation du total refusée : lecture seule")
print("Total :", order.total_minutes, "min")
```

**Ce que cela représente.**

- **Données.** Total $T = 360$ min, budget $B = 480$ min, demande $d = 180$ min.
- **Méthode.** La méthode calcule le nouveau total, puis le compare au budget :

  $$T + d = 360 + 180 = 540 \text{ min}$$

  $$540 > 480$$

- **Résultat.** La demande est refusée ; le total reste $T = 360$ min.
- **Interprétation.** Le code extérieur ne peut ni ajouter sans contrôle, ni écrire le total : l'invariant $T \leq B$ est gardé par la classe.

En Python, le tiret bas est une convention, pas une interdiction. Un nom à deux tirets bas, `__total`, est renommé par Python en `_WorkOrder__total` : l'accès direct devient plus difficile, sans être impossible.

## Règle 4 — Les méthodes spéciales `__repr__` et `__eq__`

Une **méthode spéciale** a un nom entouré de deux tirets bas. Python l'appelle tout seul dans une situation précise : `__init__` à la création, `__repr__` à l'affichage, `__eq__` pour l'opérateur `==`.

Une durée de 90 min se représente par un objet `Duration`. Sans méthode spéciale, deux durées de 90 min sont deux objets différents, et `==` répond « différents ».

- **`__repr__`.** Rend un texte qui décrit l'objet, utilisé par `print` et par l'interpréteur.
- **`__eq__`.** Dit quand deux objets sont égaux ; par défaut, `==` compare l'identité, comme `is`.

```python run
class RawDuration:
    """No special method: == compares identities."""

    def __init__(self, minutes):
        self.minutes = minutes


class Duration:
    """A duration in whole minutes, compared by value."""

    def __init__(self, minutes):
        self.minutes = minutes

    def __repr__(self):
        return f"Duration({self.minutes})"

    def __eq__(self, other):
        return isinstance(other, Duration) and self.minutes == other.minutes


def verdict(flag):
    return "égales" if flag else "différentes"


print("Sans __eq__ :", verdict(RawDuration(90) == RawDuration(90)))
print("Avec __eq__ :", verdict(Duration(90) == Duration(90)))
print("Même objet ?", "oui" if Duration(90) is Duration(90) else "non")
print("Affichage :", Duration(90))
```

## Approfondissement : la classe de données figée, `@dataclass(frozen=True)`

Cette partie dépasse le programme de terminale ; elle prépare le cours de [conception pilotée par le domaine](../conception-logicielle/entites-objets-valeurs-agregats.md).

Une durée n'a pas d'identité : deux durées de 90 min sont interchangeables. On ne la modifie pas, on en calcule une autre. Un tel objet, défini par sa seule valeur et jamais modifié, s'appelle un **objet-valeur**.

Le décorateur `@dataclass` du module `dataclasses` (PEP 557) écrit pour nous `__init__`, `__repr__` et `__eq__` à partir des attributs annotés. Avec `frozen=True`, toute affectation lève `FrozenInstanceError`.

- **`__post_init__`.** Appelée juste après `__init__`, elle refuse une durée négative : une durée invalide n'existe jamais.
- **`__add__`.** Méthode spéciale de l'opérateur `+` ; elle rend une nouvelle durée, l'ancienne ne bouge pas.
- **Domaine pur.** Le code n'importe que la bibliothèque standard, aucune base de données.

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
total = first + Duration(150) + Duration(120)
print("Somme :", total)
print("90 min et 90 min :", "égales" if first == Duration(90) else "non")
try:
    first.minutes = 60
except FrozenInstanceError:
    print("Modification refusée : la durée est figée")
try:
    Duration(-30)
except ValueError as error:
    print("Création refusée :", error)
```

## Tableau des termes

| Terme | Définition | Exemple dans la GMAO |
|---|---|---|
| Classe | définition d'un type d'objet | `WorkOrder` |
| Objet, instance | valeur créée à partir d'une classe | le bon `WO-2026-014` |
| Attribut | donnée rattachée à un objet | `order.budget_minutes`, 480 |
| Méthode | fonction de la classe, appelée sur un objet | `order.add_intervention(90)` |
| Constructeur | méthode `__init__`, appelée à la création | `WorkOrder("WO-2026-014", …)` |
| Interface | méthodes que l'on peut appeler | `add_intervention`, `remaining` |
| Implémentation | attributs internes et code des méthodes | `_total_minutes` |
| Invariant | règle vraie à tout instant | $T \leq B$, soit $360 \leq 480$ min |
| Objet-valeur | objet défini par sa valeur, figé | `Duration(90)` |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Algorithmique<br/>variables et boucles"] --> B["Classes et objets<br/>ce cours"]
    B --> C["Héritage<br/>et polymorphisme"]
    B --> D["UML<br/>diagramme de classes"]
    C --> E["Entités, valeurs<br/>et agrégats"]
    D --> E
```

Le cours d'[algorithmique](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md) a donné les variables, les conditions et les boucles. Ce cours les range dans des classes : le bon de travail devient un objet qui garde son budget.

Le cours suivant, [héritage et polymorphisme](poo-heritage-polymorphisme.md), relie plusieurs classes entre elles ; il présente aussi l'injection de dépendance et les protocoles du module `typing`. Le [diagramme de classes UML](../uml/uml2-par-la-pratique.md) les dessine avant le code. Enfin, le cours [entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md) reprend `WorkOrder` et `Duration` comme briques du modèle du domaine.

# Exemple travaillé

**Étape 1 — Créer le bon.** On instancie `WorkOrder("WO-2026-014", "PRESSE-03", Duration(480))`. Le constructeur met le total à 0 min et l'état à « ouvert ».

**Étape 2 — Noter les interventions.** On appelle trois fois `add_intervention`, avec 90, 150 puis 120 min. Chaque ajout respecte l'invariant :

$$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \leq 480$$

**Étape 3 — Refuser le dépassement.** Un technicien demande 180 min. La méthode calcule le nouveau total, le compare au budget, et refuse :

$$T + d_4 = 360 + 180 = 540 > 480$$

**Étape 4 — Clore le bon.** La méthode `close()` passe l'état à « clos ». Toute demande ultérieure est refusée, quelle que soit sa durée.

```python run
from dataclasses import dataclass

PRESS_BUDGET_MINUTES = 480
FIRST_REQUESTS = (90, 150, 120)
OVER_BUDGET_REQUEST = 180
LATE_REQUEST = 30


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)


class WorkOrder:
    def __init__(self, order_id, machine, budget):
        self.order_id = order_id
        self.machine = machine
        self.budget = budget
        self._total = Duration(0)
        self._closed = False

    def add_intervention(self, duration):
        if self._closed:
            raise ValueError("bon clos, ajout impossible")
        new_total = self._total + duration
        if new_total.minutes > self.budget.minutes:
            raise ValueError(f"{new_total.minutes} min > budget")
        self._total = new_total

    def close(self):
        self._closed = True

    def remaining(self):
        return self.budget.minutes - self._total.minutes


def record(order, minutes):
    try:
        order.add_intervention(Duration(minutes))
        print(f"{minutes} min accepté, reste {order.remaining()} min")
    except ValueError as error:
        print(f"{minutes} min refusé : {error}")


order = WorkOrder("WO-2026-014", "PRESSE-03",
                  Duration(PRESS_BUDGET_MINUTES))
for minutes in FIRST_REQUESTS + (OVER_BUDGET_REQUEST,):
    record(order, minutes)
order.close()
record(order, LATE_REQUEST)
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$, $d_4 = 180$ min, puis $d_5 = 30$ min après la clôture.
- **Méthode.** On cumule les ajouts acceptés, puis on teste la quatrième demande : $T + d_4 = 360 + 180 = 540 > 480$.
- **Résultat.** Total final $T = 360$ min, reste $B - T = 480 - 360 = 120$ min.
- **Interprétation.** Deux règles ont joué : le budget refuse 180 min, la clôture refuse 30 min, alors que $360 + 30 = 390 \leq 480$.

# Pièges classiques

> **Piège classique** : oublier `self` dans la définition d'une méthode. On écrit `def remaining():` dans la classe `WorkOrder`.
>
> L'appel `order.remaining()` passe pourtant l'objet en premier argument : Python lève `TypeError`, car la méthode n'attend aucun argument.
>
> Moyen de détection : toute méthode d'instance commence par `self` ; le message « takes 0 positional arguments but 1 was given » signale l'oubli.

> **Piège n°2** : écrire une liste dans le corps de la classe. Avec `interventions = []` sous `class WorkOrder:`, la liste est un attribut de classe, partagé.
>
> Une intervention ajoutée au bon `WO-2026-014` apparaît aussi dans le bon `WO-2026-015`.
>
> Moyen de détection : toute donnée propre à un objet se crée dans `__init__`, avec `self.interventions = []`.

> **Piège n°3** : contourner l'interface. Un développeur pressé écrit `order._total_minutes = 540` au lieu d'appeler `add_intervention`.
>
> Python l'accepte, car le tiret bas n'est qu'une convention. Le bon affiche 540 min pour 480 min de budget, sans aucune erreur.
>
> Moyen de détection : aucun nom commençant par `_` n'apparaît hors de sa classe ; une relecture de code ou un outil d'analyse le signale.

# Exercices corrigés

Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Écrire la classe `Duration`

On veut une classe `Duration` qui représente une durée en minutes entières.

1. Écrivez son constructeur : il reçoit `minutes` et lève `ValueError` si la valeur est négative.
2. Écrivez une méthode `plus(other)` qui rend une nouvelle durée, somme des deux.
3. Calculez la durée totale des interventions de 90, 150 et 120 min, puis essayez de créer une durée de $-30$ min.

**Solution**

Le constructeur teste la valeur avant de créer l'attribut : une durée de $-30$ min est refusée. La méthode `plus` additionne les attributs `minutes` des deux objets et rend un nouvel objet. La somme des trois interventions vaut 360 min.

::: demonstration

**Données.** Trois durées $d_1 = 90$, $d_2 = 150$, $d_3 = 120$ min ; une valeur $m = -30$.

**On cherche.** La durée totale, et le sort de la valeur $m$.

**Raisonnement.** Raisonnement par disjonction de cas : la valeur reçue par le constructeur est soit positive ou nulle, soit négative ; ces deux cas couvrent tous les entiers.

**Étape 1, les deux cas du constructeur.** On examine le test `if minutes < 0`.

:::: calcul Création d'une durée
- [3] Cas $m \geq 0$ : le test `minutes < 0` est faux, donc le constructeur affecte `self.minutes = m` et l'objet existe.
- [3] Cas $m < 0$ : le test est vrai, donc le constructeur lève `ValueError` avant toute affectation.
- [4] Ici $m = -30$ et $-30 < 0$ : on est dans le second cas, l'objet n'est pas créé.
- [4] Les durées 90, 150 et 120 sont positives : on est dans le premier cas, les trois objets sont créés.
- [1] Résultat : tout objet `Duration` existant a un attribut `minutes` positif ou nul.

::::

**Étape 2, la somme.** On applique `plus` deux fois ; chaque appel additionne les attributs.

:::: calcul Durée totale
- [3] Premier appel : $d_1 + d_2 = 90 + 150 = 240$ min, rendu dans un nouvel objet.
- [4] La somme de deux entiers positifs est positive : $240 \geq 0$, donc le constructeur accepte ce nouvel objet.
- [3] Second appel : $240 + d_3 = 240 + 120 = 360$ min.
- [4] De même, $360 \geq 0$ : le nouvel objet est accepté ; les objets de départ n'ont pas changé.
- [1] Résultat :

  $$d_1 + d_2 + d_3 = 360 \text{ min}$$

::::

**Conclusion.** La durée totale vaut 360 min ; la création d'une durée de $-30$ min lève `ValueError`.

:::

```python run
FIRST_REQUESTS = (90, 150, 120)
NEGATIVE_VALUE = -30


class Duration:
    def __init__(self, minutes):
        if minutes < 0:
            raise ValueError("une durée ne peut pas être négative")
        self.minutes = minutes

    def plus(self, other):
        return Duration(self.minutes + other.minutes)


total = Duration(0)
for minutes in FIRST_REQUESTS:
    total = total.plus(Duration(minutes))
print("Durée totale :", total.minutes, "min")
try:
    Duration(NEGATIVE_VALUE)
except ValueError as error:
    print(f"Durée de {NEGATIVE_VALUE} min refusée :", error)
```

## Exercice 2 — Identité ou égalité ?

On exécute les lignes suivantes, avec la classe `Duration` de la règle 4, qui définit `__eq__`.

```python
first = Duration(90)
second = Duration(90)
alias = first
```

1. Que valent `first is second`, `first == second` et `first is alias` ?
2. Que vaudrait `first == second` si la classe ne définissait pas `__eq__` ?

**Solution**

`first` et `second` sont deux objets distincts, de même valeur : `first is second` vaut `False`, et `first == second` vaut `True` grâce à `__eq__`.

L'affectation `alias = first` ne crée pas d'objet : le nom `alias` désigne le même objet que `first`, donc `first is alias` vaut `True`. Sans `__eq__`, `==` compare les identités et `first == second` vaut `False`.

::: demonstration

**Données.** Deux appels `Duration(90)` ; une affectation `alias = first`.

**On cherche.** La valeur des trois tests, puis celle de `first == second` sans `__eq__`.

**Raisonnement.** Raisonnement par disjonction de cas : deux noms désignent soit le même objet, soit deux objets différents.

**Étape 1, compter les objets.** Chaque appel à la classe crée un nouvel objet ; une affectation n'en crée aucun.

:::: calcul Objets et comparaisons
- [3] Deux appels `Duration(90)`, donc deux objets ; `alias` reçoit l'objet de `first`.
- [3] Cas « deux objets » pour `first` et `second` : `is` compare les identités, qui diffèrent, donc `False`.
- [4] Avec `__eq__`, `==` compare l'attribut `minutes` : $90 = 90$, donc `True`.
- [3] Cas « même objet » pour `first` et `alias` : les identités sont les mêmes, donc `is` donne `True`.
- [4] Sans `__eq__`, Python utilise la comparaison héritée de `object`, qui teste l'identité ; deux objets distincts donnent `False`.
- [1] Résultat : `False`, `True`, `True`, puis `False` sans `__eq__`.

::::

**Conclusion.** `first is second` vaut `False`, `first == second` vaut `True`, `first is alias` vaut `True` ; sans `__eq__`, `first == second` vaudrait `False`.

:::

```python run
class RawDuration:
    def __init__(self, minutes):
        self.minutes = minutes


class Duration:
    def __init__(self, minutes):
        self.minutes = minutes

    def __eq__(self, other):
        return isinstance(other, Duration) and self.minutes == other.minutes


first = Duration(90)
second = Duration(90)
alias = first
print("first is second :", first is second)
print("first == second :", first == second)
print("first is alias :", first is alias)
print("Sans __eq__ :", RawDuration(90) == RawDuration(90))
```

## Exercice 3 — Le bon de travail de la presse (exercice pivot : interface et invariant)

On reprend la classe `WorkOrder` de la règle 3. Le bon `WO-2026-014` de `PRESSE-03` a un budget $B = 480$ min et part vide. On lui demande, dans l'ordre, 90, 150, 120 puis 180 min.

1. Démontrez que, quel que soit le nombre de demandes, le total reste au plus égal au budget.
2. Donnez le total après chaque demande, puis le reste.
3. Distinguez l'interface et l'implémentation de cette classe.

**Solution**

Le total vaut 90, puis 240, puis 360 min. La demande de 180 min mènerait à 540 min : elle est refusée, le total reste 360 min et le reste vaut 120 min.

L'interface comprend le constructeur, `add_intervention` et la lecture `total_minutes`. L'implémentation comprend l'attribut interne `_total_minutes` et le test du budget.

::: demonstration

**Données.** $B = 480$ min ; total de départ $T_0 = 0$ ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$, $d_4 = 180$ min.

**On cherche.** Une preuve que $T_k \leq B$ pour tout entier $k$, puis les totaux $T_1$ à $T_4$.

**Raisonnement.** Démonstration par récurrence sur le nombre $k$ de demandes traitées, avec la propriété $P(k)$ : $T_k \leq B$. On sait que seule `add_intervention` modifie le total (règle 3).

**Étape 1, initialisation.** Le constructeur met le total à 0, donc $T_0 = 0$. Or $0 \leq 480$, donc $P(0)$ est vraie.

**Étape 2, hérédité.** Supposons que $P(k)$ est vraie : $T_k \leq B$. La méthode traite la demande $d_{k+1}$ ainsi :

$$T_{k+1} = T_k + d_{k+1} \text{ si } T_k + d_{k+1} \leq B, \text{ sinon } T_{k+1} = T_k$$

:::: calcul Les deux cas de l'hérédité
- [3] Premier cas, la demande est acceptée : $T_{k+1} = T_k + d_{k+1}$.
- [4] La méthode n'accepte que si $T_k + d_{k+1} \leq B$, donc $T_{k+1} \leq B$.
- [3] Second cas, la demande est refusée : la méthode lève `BudgetExceededError` avant d'affecter, donc $T_{k+1} = T_k$.
- [4] Par hypothèse de récurrence, $T_k \leq B$ ; donc $T_{k+1} \leq B$.
- [1] Résultat : dans les deux cas, $P(k+1)$ est vraie.

::::

**Étape 3, conclusion de la récurrence.** $P(0)$ est vraie et $P(k)$ entraîne $P(k+1)$ : alors $P(k)$ est vraie pour tout entier $k \geq 0$.

**Étape 4, application numérique.** On suit les quatre demandes.

:::: calcul Totaux successifs
- [3] Première demande : $T_0 + d_1 = 0 + 90 = 90$ et $90 \leq 480$, donc $T_1 = 90$ min.
- [3] Deuxième demande : $T_1 + d_2 = 90 + 150 = 240$ et $240 \leq 480$, donc $T_2 = 240$ min.
- [3] Troisième demande : $T_2 + d_3 = 240 + 120 = 360$ et $360 \leq 480$, donc $T_3 = 360$ min.
- [4] Quatrième demande : $T_3 + d_4 = 360 + 180 = 540$ et $540 > 480$, donc elle est refusée ; $T_4 = T_3 = 360$ min.
- [4] Le reste est la différence entre le budget et le total : $B - T_4 = 480 - 360 = 120$ min.
- [1] Résultat :

  $$T_4 = 360 \text{ min} \leq 480 \text{ min, reste } 120 \text{ min}$$

::::

**Conclusion.** Par récurrence, le total reste au plus égal à 480 min après toute suite de demandes. Ici il vaut 360 min, et il reste 120 min.

:::

```python run
PRESS_BUDGET_MINUTES = 480
REQUESTS = (90, 150, 120, 180)


class BudgetExceededError(Exception):
    """The intervention would exceed the work order budget."""


class WorkOrder:
    def __init__(self, order_id, budget_minutes):
        self.order_id = order_id
        self.budget_minutes = budget_minutes
        self._total_minutes = 0

    @property
    def total_minutes(self):
        return self._total_minutes

    def add_intervention(self, minutes):
        new_total = self._total_minutes + minutes
        if new_total > self.budget_minutes:
            raise BudgetExceededError(f"{new_total} min")
        self._total_minutes = new_total


order = WorkOrder("WO-2026-014", PRESS_BUDGET_MINUTES)
for minutes in REQUESTS:
    try:
        order.add_intervention(minutes)
        print(f"{minutes} min accepté, total {order.total_minutes} min")
    except BudgetExceededError as error:
        print(f"{minutes} min refusé : total demandé {error}")
    assert order.total_minutes <= PRESS_BUDGET_MINUTES
remaining = PRESS_BUDGET_MINUTES - order.total_minutes
print(f"Invariant vérifié ; reste {remaining} min")
```

# Ce qu'il faut retenir

- Une classe définit un type ; un objet est une instance de cette classe, créée en appelant la classe.

- Le constructeur `__init__` donne leur valeur de départ aux attributs ; `self` désigne l'objet sur lequel agit la méthode.

- On accède aux attributs et aux méthodes par la notation pointée : `order.add_intervention(90)`.

- L'interface est ce que l'on appelle ; l'implémentation reste interne. Une méthode qui vérifie avant d'agir garde l'invariant.

  - $\boldsymbol{T \leq B}$, ici $\boldsymbol{360 \leq 480}$ min

- `__eq__` compare par valeur, `is` compare l'identité ; `__repr__` décrit l'objet à l'affichage.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Définir un type d'objet | `class WorkOrder:` | Règle 1 |
| Donner les valeurs de départ | `def __init__(self, …)` | Règle 1 |
| Agir sur un objet | méthode, `order.add_intervention(90)` | Règle 2 |
| Protéger une donnée | attribut `_total_minutes`, `@property` | Règle 3 |
| Refuser une opération | lever une exception du métier | Règle 3 |
| Afficher, comparer par valeur | `__repr__`, `__eq__` | Règle 4 |
| Écrire un objet-valeur figé | `@dataclass(frozen=True)` | Approfondissement |
| Prouver qu'un invariant tient | récurrence sur les appels | Exercice 3 |

# Ressources et liens

- [Programme de numérique et sciences informatiques de terminale générale (ministère de l'Éducation nationale)](https://education.gouv.fr/media/11549/download)
- [Éduscol, ressource « Vocabulaire de la programmation objet » (terminale, numérique et sciences informatiques)](https://eduscol.education.fr/document/7319/download)
- [Documentation Python : tutoriel, chapitre 9 « Classes »](https://docs.python.org/fr/3/tutorial/classes.html)
- [Documentation Python : modèle de données et méthodes spéciales](https://docs.python.org/fr/3/reference/datamodel.html)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
- [PEP 557, *Data Classes* (Eric V. Smith, 2017)](https://peps.python.org/pep-0557/)
- [Martin Fowler, *Value Object* (2016)](https://martinfowler.com/bliki/ValueObject.html)
