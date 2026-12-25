---
id: Timmy-INF-PYT-PHER-001
titre: Héritage, polymorphisme et protocoles en Python
niveau: intermediaire
classe: BAC+1
filiere: [BUT]
tags: [but-informatique, python, poo, heritage, polymorphisme, composition, protocole, injection-de-dependance, ddd]
metiers: [Automatisme, Développement avec l'IA]
ordre: 2
resume: Trois réparations de nature différente se notent de la même façon, mais demandent des pièces différentes. L'héritage écrit une seule fois ce qu'elles ont en commun, le polymorphisme laisse chacune répondre à sa manière. Ce cours montre aussi quand il vaut mieux ne pas hériter, et comment tester un programme sans sa base de données.
---

> **Fil rouge Python** · **Vient de** : [programmation orientée objet en Python](poo.md) · **Sert à** : [les diagrammes de structure](../uml/uml2-par-la-pratique.md), [patrons de conception](../design-patterns/design-patterns.md), [entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md), [les tests d'abord](../conception-logicielle/tests-d-abord.md), [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 1 « Développer des applications informatiques simples » ; apprentissages critiques « AC11.01 : Implémenter des conceptions simples » et « AC11.02 : Élaborer des conceptions simples » ; ressources R2.01 « Développement orienté objets » et R2.03 « Qualité de développement » (semestre 2)

**À la fin de ce cours, vous saurez :**

- dire quelle méthode s'exécute quand une classe fille redéfinit celle de sa mère (exercices 1 et 5) ;
- choisir entre héritage, composition et protocole (exercices 2 et 4) ;
- remplacer une suite de tests par un appel polymorphe (exercice 3) ;
- vérifier qu'une fille peut remplacer sa mère (exercice 6) ;
- tester un service sans base de données, grâce à l'injection (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : trois sortes d'interventions

Le [cours précédent](poo.md) a écrit la classe `Duration`, un objet-valeur en minutes entières. Dans la gestion de maintenance assistée par ordinateur (GMAO) de l'atelier, le bon de travail `WO-2026-014` de la presse `PRESSE-03` reçoit trois interventions de nature différente.

- **Préventive, 90 min.** Vidange et changement du filtre : il faut le kit `KIT-FILTRE-12`.
- **Corrective, 150 min.** Remplacement d'un joint qui fuit : il faut le joint `JOINT-40`.
- **Inspection, 120 min.** Contrôle visuel : aucune pièce détachée.

Les trois ont une durée et se notent de la même façon. Elles diffèrent par les pièces demandées au magasin. Trois classes sans lien répéteraient le code commun ; une seule classe remplie de `if` mélangerait les trois métiers.

::: facile
3 réparations se ressemblent, mais demandent des pièces différentes.
On écrit 1 seule fois ce qui est commun.
Chaque réparation ajoute ce qui lui est propre.
:::

## Héritage : une classe fille reprend sa classe mère

L'**héritage** est la relation entre deux classes où la **classe fille** (ou sous-classe) reçoit tous les attributs et toutes les méthodes de la **classe mère** (ou superclasse). On l'écrit `class PreventiveIntervention(Intervention):`.

La classe fille peut faire trois choses :

- **Ajouter.** Elle définit des attributs ou des méthodes que la mère n'a pas.
- **Redéfinir.** Elle écrit une méthode du même nom que celle de la mère : c'est la sienne qui s'exécute.
- **Étendre.** Elle redéfinit la méthode, mais appelle d'abord celle de la mère par `super()`.

L'héritage exprime la relation « **est un** » : une intervention préventive **est une** intervention. Le diagramme de classes la dessine par une flèche à pointe triangulaire, la **généralisation**.

![La classe mère Intervention porte minutes, spare_parts et describe ; trois classes filles en héritent : la préventive et la corrective redéfinissent spare_parts et describe, l'inspection ne redéfinit rien](img/phe-heritage.svg)

**Sur le schéma.**

- **En haut.** La classe mère : ce que les trois interventions partagent.
- **En bas.** Les classes filles. En vert, ce qu'elles redéfinissent ; en gris, ce qu'elles reçoivent tel quel.
- **Interprétation.** L'attribut `minutes` est écrit une fois et sert quatre classes.

::: facile
Une **classe mère** contient ce qui est commun.
Une **classe fille** reçoit tout de sa mère.
Elle peut ajouter ou remplacer une action.
C'est comme une recette de base, puis ses variantes.
:::

## Polymorphisme : un même appel, plusieurs comportements

Le bon de travail demande à chaque intervention ses pièces, par le même appel `intervention.spare_parts()`. Il ne connaît pas la classe exacte de l'objet : Python cherche la méthode dans cette classe au moment de l'appel.

Le **polymorphisme** est la propriété d'un appel de méthode qui exécute un code différent selon la classe de l'objet qui le reçoit. Le mot vient du grec : « plusieurs formes ». Sur un téléphone, le même bouton « lecture » lance une chanson, une vidéo ou un message vocal : l'appareil choisit selon le fichier.

![Le même appel spare_parts part vers trois objets : la préventive rend le kit filtre, la corrective rend le joint, l'inspection ne rend aucune pièce](img/phe-appel.svg)

**Sur le schéma.**

- **À gauche.** Un seul appel, écrit une seule fois dans la boucle.
- **À droite.** Trois réponses, choisies par la classe de chaque objet.
- **Interprétation.** Celui qui appelle ne teste rien : c'est l'objet qui sait répondre.

En Python, il suffit que l'objet possède la méthode appelée, même sans mère commune : c'est le **typage canard** (*duck typing*). Un **protocole** (`typing.Protocol`) écrit cette attente noir sur blanc. Il vient d'une proposition d'amélioration de Python (PEP), la PEP 544.

::: facile
On pose la même question à 3 objets.
Chaque objet répond à sa façon.
Le programme pose la question sans connaître la classe.
:::

## Composition : un objet en contient d'autres

Le bon de travail **a des** interventions ; il n'**est pas** une liste d'interventions. La **composition** est la relation où un objet garde d'autres objets dans ses attributs et leur délègue une partie du travail.

Le livre *Design Patterns* de Gamma, Helm, Johnson et Vlissides (1994) en fait une règle : « préférez la composition d'objets à l'héritage de classes ». Ce cours montre pourquoi, sur le budget de 480 min du bon.

> **À retenir** : « est un » s'écrit par héritage, « a un » par composition. Le polymorphisme laisse chaque objet répondre à sa façon au même appel.

::: facile
Une voiture a un moteur : le moteur est dans la voiture.
C'est une **composition**.
Une voiture est un véhicule.
C'est un **héritage**.
:::

# Les règles et les outils

## Règle 1 : hériter et appeler sa mère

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

::: facile
`super()` veut dire : la version de ma mère.
La fille appelle d'abord le constructeur de sa mère.
Elle ajoute ensuite ses propres informations.
:::

## Règle 2 : redéfinir une méthode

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

::: facile
La fille réécrit l'action : sa version gagne.
Sinon, l'action de sa mère reste.
:::

## Règle 3 : choisir entre hériter et contenir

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

Ce test suit le **principe de substitution de Liskov** (Barbara Liskov, 1987). Un objet de la classe fille doit pouvoir remplacer un objet de la mère sans fausser le programme. Un bon qui refuserait `append` ne remplacerait pas une liste.

![À gauche, le bon hérite de list : cinq entrées sont ouvertes et une seule contrôle le budget ; à droite, le bon contient une liste privée : la seule entrée est add_intervention, qui contrôle le budget](img/phe-composition.svg)

**Sur le schéma.**

- **À gauche.** Les entrées héritées, en rouge, modifient la liste sans regarder le budget.
- **À droite.** Une seule entrée : elle vérifie, puis elle range.
- **Interprétation.** Fermer les entrées une à une demande de toutes les connaître. La composition n'en ouvre qu'une.

La preuve vaut pour n'importe quel budget. Notons $T'$ le total après un appel hérité :

$$T' = T + d$$

::: demonstration Une méthode héritée contourne l'invariant

**Données.** Une classe qui hérite de `list` et dont `add_intervention` contrôle le budget $B$. Un total $T \leq B$.

**On cherche.** Une preuve que cette classe ne garantit pas $T \leq B$ après tout appel public.

**Raisonnement.** Démonstration par l'absurde : on suppose la garantie vraie, puis on construit un appel public qui la contredit.

:::: calcul Un appel qui dépasse le budget
- [3] Supposons que tout appel public laisse un total $T' \leq B$.
- [4] La méthode `append` est publique dans `list`. La classe fille la reçoit sans la redéfinir : elle ajoute $d$ sans aucun test, donc $T' = T + d$.
- [3] Choisissons une durée plus grande que le reste du budget :

  $$d > B - T$$

- [4] On ajoute $T$ aux deux membres :

  $$T + d > B$$

- [1] Le total dépasse le budget, ce qui contredit la supposition :

  $$T' > B$$

::::

**Conclusion.** La classe qui hérite de `list` ne garantit pas l'invariant : une seule durée, en min, plus grande que le reste du budget suffit à le violer.

**Source.** [*Inheritance & Composition*, cours *Software Construction*, MIT (Massachusetts Institute of Technology), 2014](https://web.mit.edu/6.005/www/fa14/classes/14-inheritance/), partie « Inherited superclass methods can break the subclass's rep invariant ». La preuve est appliquée ici au budget.

:::

::: facile
Hériter d'une liste ouvre toutes les portes de la liste.
Certaines portes oublient le budget.
Contenir une liste ouvre 1 seule porte.
Cette porte contrôle le budget.
:::

## Règle 4 : décrire un rôle et injecter la dépendance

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

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min et quatre demandes.
- **Méthode.** Le service charge, modifie, enregistre ; le bon teste $T + d = 360 + 180 = 540 > 480$ à la quatrième demande.
- **Résultat.** Le total enregistré reste $T = 360$ min.
- **Interprétation.** Le service ne contient aucun mot de stockage : on peut changer de dépôt sans le relire.

::: facile
Une prise électrique accepte tous les appareils au bon format.
Un **protocole** décrit la forme de la prise.
Le service reçoit son dépôt de l'extérieur.
Pour les tests, on lui donne un dépôt simple.
:::

## Règle 5 : brancher l'objet sur la syntaxe de Python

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

::: facile
Python traduit `a + b` en un appel de méthode.
On écrit cette méthode pour ses propres objets.
On additionne alors 2 durées comme 2 nombres.
:::

## Règle 6 : prévoir l'ordre de recherche d'une méthode

Une classe peut hériter de plusieurs mères : `class Lubrication(PreventiveIntervention, ElectricalWork):`. Python cherche alors une méthode dans un ordre fixe : l'ordre de résolution des méthodes, ou MRO (method resolution order). On le lit dans `Classe.__mro__`.

Cet ordre est calculé par la **linéarisation C3**. Ce n'est **pas** un parcours en profondeur « de gauche à droite puis vers le haut » : une mère commune passe **après** toutes ses filles. `super()` suit le même ordre, et chaque classe appelle ainsi la suivante une seule fois.

![Losange d'héritage : Lubrication en bas, PreventiveIntervention et ElectricalWork au milieu, Intervention en haut ; les numéros 1 à 4 donnent l'ordre de recherche](img/phe-mro.svg)

**Sur le schéma.**

- **Flèches.** Chaque fille pointe vers ses mères.
- **Numéros.** L'ordre dans lequel Python cherche la méthode.
- **Interprétation.** La mère commune porte le numéro 4 : elle passe après ses deux filles.

**La règle de fusion.** On note $L(X)$ la liste ordonnée d'une classe $X$. Pour une classe $D$ de mères $B$ et $C$ :

$$L(D) = D + \operatorname{fusion}\big(L(B),\ L(C),\ (B, C)\big)$$

La fusion prend le premier élément d'une liste s'il n'apparaît pas **plus loin** dans une autre. Sinon, elle essaie la liste suivante. L'élément pris est retiré partout, et on recommence.

Pour un losange, où $B$ et $C$ ont la même mère $A$, on obtient :

$$L(D) = (D, B, C, A)$$

::: demonstration L'ordre de recherche dans un losange

**Données.** Quatre classes : $B$ et $C$ héritent de $A$ ; $D$ hérite de $B$, puis de $C$. On laisse de côté la classe `object`, toujours dernière.

**On cherche.** La liste $L(D)$.

**Raisonnement.** Démonstration directe : on applique la règle de fusion, un élément à la fois.

:::: calcul Fusion pas à pas
- [3] Les listes des mères sont $L(B) = (B, A)$ et $L(C) = (C, A)$. On fusionne donc $(B, A)$, $(C, A)$ et $(B, C)$.
- [4] $B$ est premier de la première liste et n'apparaît plus loin dans aucune autre : on le prend. Il reste $(A)$, $(C, A)$ et $(C)$.
- [4] $A$ est premier de la première liste, mais il apparaît plus loin dans $(C, A)$ : on le refuse.
- [4] $C$ est premier de la deuxième liste et n'apparaît plus loin nulle part : on le prend. Il reste $(A)$ et $(A)$.
- [4] $A$ est maintenant seul : on le prend, et la fusion est finie.
- [1] On écrit $D$ devant la fusion :

  $$L(D) = (D, B, C, A)$$

::::

**Conclusion.** Python cherche dans $D$, puis $B$, puis $C$, et enfin dans la mère commune $A$ (ordre sans unité).

**Source.** [François Schwarzentruber, *Multiple inheritance*, cours de programmation de L3, ENS (école normale supérieure) de Lyon](https://perso.ens-lyon.fr/francois.schwarzentruber/teaching/l3-prog/book/Python/python_oop_multipleinheritance.html), algorithme `mro` et fusion.

:::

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

::: facile
Une classe peut avoir 2 mères.
Python cherche l'action dans un ordre fixe.
La grand-mère commune passe en dernier.
:::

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
- **Interprétation.** Chaque relation du cours a sa notation, issue du langage de modélisation unifié (UML). Le cours [UML 2](../uml/uml2-par-la-pratique.md) les détaille.

Le [cours de programmation orientée objet](poo.md) a donné les classes, l'encapsulation et l'objet-valeur `Duration`. Ce cours relie ces classes entre elles.

La composition devient la **racine d'un agrégat** dans [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md). Le protocole et l'injection reviennent dans les [tests d'abord](../conception-logicielle/tests-d-abord.md), avec un faux dépôt.

Les [patrons de conception](../design-patterns/design-patterns.md) s'appuient sur ces trois outils. Le patron Stratégie des [patrons comportementaux](../design-patterns/design-patterns-comportementaux.md) remplace l'héritage par la composition.

# Exemple travaillé

En fin de journée, le chef d'atelier veut la liste des pièces à sortir du magasin pour le bon `WO-2026-014`. Une quatrième intervention, corrective, de 180 min, est arrivée en dernier.

**Étape 1, brancher le service.** On range le bon vide de 480 min dans le dépôt en mémoire, puis on **injecte** ce dépôt dans `RecordIntervention`.

**Étape 2, noter les interventions.** Le bon accepte la préventive, la corrective et l'inspection :

$$T = 90 + 150 + 120 = 360 \leq 480$$

**Étape 3, refuser la quatrième.** Le nouveau total serait $T + d = 360 + 180 = 540$ min, et $540 > 480$. Le bon lève `BudgetExceededError`. Le service la laisse passer, et le programme qui l'appelle l'attrape comme une `DomainError`.

**Étape 4, demander les pièces.** Le bon appelle `spare_parts()` sur chaque intervention, sans tester sa classe. Le polymorphisme rend le kit filtre, le joint, puis rien.

Le programme de la règle 2 rend ces pièces, celui de la règle 4 rejoue les quatre demandes. Mis bout à bout, ils donnent la journée entière.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; interventions de 90, 150, 120 puis 180 min.
- **Méthode.** On cumule les ajouts acceptés, puis on teste la quatrième demande :

  $$T + d = 360 + 180 = 540 > 480$$

- **Résultat.** Total $T = 360$ min, reste $B - T = 480 - 360 = 120$ min, deux pièces : `KIT-FILTRE-12` et `JOINT-40`.
- **Interprétation.** Le service ne connaît ni la classe des interventions ni le stockage : héritage, composition et injection travaillent ensemble.

# Pièges classiques

> **Piège classique** : hériter d'une collection pour gagner du temps. **Copie fautive :** « `class WorkOrder(list):` puis `order.append(180)` » **Diagnostic :** la méthode héritée ne connaît pas le budget ; le total passe à 540 min. **Correction :** la phrase « un bon est une liste » est fausse ; le bon contient une liste privée.

> **Piège n°2** : oublier le constructeur de la mère. **Copie fautive :** « `class LeadTechnician(Technician)`, avec un `__init__` qui ne range que l'équipe. » **Diagnostic :** l'attribut `badge` posé par la mère n'existe pas ; `lead.badge` lève `AttributeError`, loin de la cause. **Correction :** le constructeur de la fille commence par `super().__init__(…)`.

> **Piège n°3** : tester la classe au lieu d'appeler la méthode. **Copie fautive :** « `if isinstance(i, PreventiveIntervention): … elif isinstance(i, CorrectiveIntervention): …` » **Diagnostic :** la classe `Inspection` n'entre dans aucune branche, et la fonction l'oublie sans rien dire. **Correction :** on redéfinit une méthode dans chaque fille (exercice 3).

> **Piège n°4** : créer la dépendance dans le constructeur. **Copie fautive :** « `self._repository = SqlWorkOrderRepository()` » **Diagnostic :** le service ne se teste plus sans base de données. **Correction :** le constructeur reçoit le dépôt en paramètre (exercice 7).

> **Piège n°5** : redéfinir une méthode avec d'autres paramètres. **Copie fautive :** « `def spare_parts(self, store):` dans une seule classe fille. » **Diagnostic :** la boucle appelle `spare_parts()` sans argument ; Python lève `TypeError` sur cette fille seulement. **Correction :** une méthode redéfinie garde les paramètres de sa mère.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quelle méthode s'exécute ?

**Difficulté : 1/5**

**Énoncé.** Deux classes décrivent des alarmes :

```python
class Alarm:
    def label(self):
        return "alarme"

    def message(self):
        return "Attention : " + self.label()


class PressureAlarm(Alarm):
    def label(self):
        return super().label() + " de pression"


class DoorAlarm(Alarm):
    pass
```

1. Quelle est la classe mère ? Quelles sont les classes filles ?
2. Que rend `DoorAlarm().message()` ?
3. Que rend `PressureAlarm().message()` ? Citez les méthodes exécutées, dans l'ordre.

**Solution**

1. **Vocabulaire.** `Alarm` est la mère. `PressureAlarm` et `DoorAlarm` sont les filles.
2. **`DoorAlarm`.** Cette classe ne redéfinit rien : elle utilise les deux méthodes de sa mère. On obtient « Attention : alarme ».
3. **`PressureAlarm`.** On suit l'appel pas à pas :
   - **`message`** n'existe pas dans la fille : Python exécute celle de la mère.
   - **`self.label()`** repart de l'objet : la fille redéfinit `label`, donc sa version s'exécute.
   - **`super().label()`** appelle la version de la mère, qui rend « alarme ».
   - **Résultat obtenu :** « Attention : alarme de pression ».

```python run
class Alarm:
    def label(self):
        return "alarme"

    def message(self):
        return "Attention : " + self.label()


class PressureAlarm(Alarm):
    def label(self):
        return super().label() + " de pression"


class DoorAlarm(Alarm):
    pass


for alarm in (DoorAlarm(), PressureAlarm()):
    print(type(alarm).__name__, "->", alarm.message())
```

## Exercice 2 — Est un, a un, ou sait faire ?

**Difficulté : 2/5**

**Énoncé.** Le logiciel contient quatre couples de classes :

- `BudgetExceededError` et `DomainError` ;
- `WorkOrder` et `Intervention` ;
- `CorrectiveIntervention` et `Intervention` ;
- `InMemoryWorkOrderRepository` et `WorkOrderRepository`.

1. Pour chaque couple, choisissez la relation : héritage, composition, ou protocole satisfait.
2. Vérifiez en Python les deux relations d'héritage avec `issubclass`.

**Solution**

1. **Les quatre relations.** On dit la phrase « un X est un Y », puis on vérifie qu'elle a un sens.

| Couple | Phrase juste | Relation |
|---|---|---|
| `BudgetExceededError`, `DomainError` | un dépassement est une erreur du domaine | héritage |
| `WorkOrder`, `Intervention` | un bon a des interventions | composition |
| `CorrectiveIntervention`, `Intervention` | une corrective est une intervention | héritage |
| `InMemoryWorkOrderRepository`, `WorkOrderRepository` | le dépôt sait faire `get` et `save` | protocole satisfait |

2. **Vérification.** `issubclass` rend `True` pour les deux héritages, et `False` pour le bon de travail.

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


PAIRS = ((BudgetExceededError, DomainError),
         (CorrectiveIntervention, Intervention),
         (WorkOrder, Intervention))
for child, parent in PAIRS:
    answer = "oui" if issubclass(child, parent) else "non"
    print(child.__name__, "hérite de", parent.__name__, ":", answer)
```

## Exercice 3 — Le devis sans `if`

**Difficulté : 3/5**

**Énoncé.** Un devis additionne le coût de trois opérations. Chaque opération a sa règle :

- **Tournage.** Un temps $t$ en minutes, à un taux de $\tau = 60$ € par heure.
- **Perçage.** Un nombre $n$ de trous, à $p = 0{,}50$ € le trou.
- **Contrôle.** Un prix fixe de 12 €.

Le programme actuel enchaîne trois `isinstance`. On veut le remplacer.

1. Écrivez trois classes filles d'`Operation`, avec chacune sa méthode `cost()`.
2. Calculez le devis d'une pièce : 25 min de tournage, 8 trous et un contrôle.
3. On ajoute une opération de peinture, à 3 € par face. Que faut-il modifier dans la boucle qui additionne ?

**Solution**

1. **Les classes.** Chacune range ses propres données et sait calculer son coût. La mère `Operation` annonce la méthode et lève une erreur si une fille l'oublie.
2. **Le devis.** On écrit d'abord chaque coût en symboles.

:::: calcul Coût de la pièce
- [3] Le taux est donné par heure, et le temps en minutes. On divise par 60 :

  $$C_1 = \frac{\tau\,t}{60}$$

- [4] Les deux autres coûts s'écrivent $C_2 = n\,p$ et $C_3 = 12$ €.
- [2] Application numérique :

  $$C_1 = \frac{60 \times 25}{60} = 25 \text{ €}$$

- [2] Pour le perçage :

  $$C_2 = 8 \times 0{,}50 = 4 \text{ €}$$

- [1] Résultat :

  $$C = C_1 + C_2 + C_3 = 25 + 4 + 12 = 41 \text{ €}$$

::::

3. **La peinture.** Rien à modifier dans la boucle : on écrit une classe fille de plus. Avec une suite de `isinstance`, il faudrait retrouver et corriger chaque fonction qui les énumère.

```python run
class Operation:
    def cost(self):
        raise NotImplementedError("each operation defines its cost")


class Turning(Operation):
    HOURLY_RATE = 60

    def __init__(self, minutes):
        self.minutes = minutes

    def cost(self):
        return self.HOURLY_RATE * self.minutes / 60


class Drilling(Operation):
    PRICE_PER_HOLE = 0.5

    def __init__(self, holes):
        self.holes = holes

    def cost(self):
        return self.PRICE_PER_HOLE * self.holes


class Inspection(Operation):
    def cost(self):
        return 12


class Painting(Operation):
    def __init__(self, faces):
        self.faces = faces

    def cost(self):
        return 3 * self.faces


def quote(operations):
    return sum(operation.cost() for operation in operations)


part = [Turning(25), Drilling(8), Inspection()]
print(f"Devis : {quote(part):.0f} €")
print(f"Avec 2 faces peintes : {quote(part + [Painting(2)]):.0f} €")
```

## Exercice 4 — Fermer toutes les portes d'une liste

**Difficulté : 3/5**

**Énoncé.** Un collègue garde `class WorkOrder(list)`. Pour corriger le défaut, il redéfinit `append`, qui vérifie maintenant le budget de 480 min. Le bon contient 90, 150 et 120 min.

1. Quel est le total de départ ?
2. On essaie quatre autres actions, chacune sur un bon neuf : `extend([180])`, `insert(0, 180)`, `order[0] = 300` et `order *= 2`. Calculez le total après chacune.
3. Lesquelles dépassent le budget ? Que conseillez-vous ?

**Solution**

1. **Départ.** Le total vaut $90 + 150 + 120 = 360$ min.
2. **Les quatre actions.** Aucune ne passe par `append` : aucune ne regarde le budget.

| Action | Calcul | Total |
|---|---|---|
| `extend([180])` | $360 + 180$ | 540 min |
| `insert(0, 180)` | $180 + 360$ | 540 min |
| `order[0] = 300` | $300 + 150 + 120$ | 570 min |
| `order *= 2` | $2 \times 360$ | 720 min |

3. **Conseil.** Les quatre dépassent 480 min. Redéfinir chaque méthode demande de les connaître toutes, y compris celles d'une future version de Python. La composition n'ouvre qu'une entrée : c'est elle qu'il faut choisir.

```python run
BUDGET_MINUTES = 480
START = (90, 150, 120)


class WorkOrder(list):
    """Still wrong: only append is guarded."""

    def append(self, minutes):
        if sum(self) + minutes > BUDGET_MINUTES:
            raise ValueError("budget dépassé")
        super().append(minutes)


def use_extend(order):
    order.extend([180])


def use_insert(order):
    order.insert(0, 180)


def use_index(order):
    order[0] = 300


def use_repeat(order):
    order *= 2


try:
    WorkOrder(START).append(180)
except ValueError as error:
    print("append(180) :", error)
for action in (use_extend, use_insert, use_index, use_repeat):
    order = WorkOrder(START)
    action(order)
    print(action.__name__, ":", sum(order), "min")
```

## Exercice 5 — Prévoir l'ordre de recherche

**Difficulté : 4/5**

**Énoncé.** Un atelier décrit ses machines par quatre classes. `Connected` et `Heated` héritent de `Machine`. `Oven` hérite de `Heated`, puis de `Connected`. `Machine`, `Connected` et `Heated` ont une méthode `check()`, et `Oven` n'en a pas.

1. Calculez à la main l'ordre de recherche de `Oven`, avec la règle de fusion.
2. Quelle méthode `check()` s'exécute pour un four ?
3. Un collègue écrit `class Wrong(Machine, Heated)`. Montrez que Python doit refuser cette classe.

**Solution**

1. **Ordre de `Oven`.** On note $M$, $C$, $H$ et $O$ les quatre classes, par leur initiale.

:::: calcul Fusion pour la classe Oven
- [3] Les listes des mères sont $L(H) = (H, M)$ et $L(C) = (C, M)$. L'ordre écrit dans la déclaration est $(H, C)$.
- [4] $H$ est premier et n'apparaît plus loin dans aucune liste : on le prend. Il reste $(M)$, $(C, M)$ et $(C)$.
- [4] $M$ apparaît plus loin dans $(C, M)$ : on le refuse. $C$ convient : on le prend.
- [4] Il ne reste que $M$ : on le prend.
- [1] Résultat :

  $$L(O) = (O, H, C, M)$$

::::

2. **Méthode exécutée.** `Oven` n'a pas de `check`. La classe suivante est `Heated` : c'est la sienne qui s'exécute.
3. **Classe refusée.** On fusionne $L(M) = (M)$, $L(H) = (H, M)$ et $(M, H)$.
   - **Prendre $M$ ?** Non : il apparaît plus loin dans $(H, M)$.
   - **Prendre $H$ ?** Non : il apparaît plus loin dans $(M, H)$.
   - **Bilan.** Aucun premier élément ne convient : la fusion est impossible. Python lève `TypeError` à la définition de la classe.

```python run
class Machine:
    def check(self):
        return "contrôle général"


class Connected(Machine):
    def check(self):
        return "contrôle du réseau"


class Heated(Machine):
    def check(self):
        return "contrôle de température"


class Oven(Heated, Connected):
    pass


print("Ordre :", [cls.__name__ for cls in Oven.__mro__])
print("Four :", Oven().check())
try:
    Wrong = type("Wrong", (Machine, Heated), {})
except TypeError:
    print("Wrong(Machine, Heated) : refusée par Python")
```

## Exercice 6 — Un carré peut-il remplacer un rectangle ?

**Difficulté : 4/5**

**Énoncé.** La classe `Sheet` décrit une tôle rectangulaire de largeur $w$ et de hauteur $h$, en décimètres. Son contrat dit : « `set_width(x)` change la largeur, et elle seule ». Un collègue écrit `class SquareSheet(Sheet)`. Pour rester carrée, elle change aussi la hauteur.

1. Une tôle mesure 3 dm sur 3 dm. On appelle `set_width(5)`. Quelle aire le contrat annonce-t-il ?
2. Quelle aire obtient-on avec `SquareSheet` ?
3. Le principe de substitution est-il respecté ? Proposez une autre conception.

**Solution**

1. **Aire annoncée.** La hauteur ne change pas.

:::: calcul Aire prévue et aire obtenue
- [3] Après `set_width(x)`, le contrat annonce une largeur $x$ et une hauteur $h$ :

  $$A = x\,h$$

- [4] La tôle carrée met les deux côtés à $x$. Elle donne donc une autre aire :

  $$A' = x^2$$

- [4] Les deux aires sont égales seulement si $x = h$, c'est-à-dire quand on ne change rien.
- [2] Pour $x = 5$ et $h = 3$ :

  $$A = 5 \times 3 = 15 \text{ dm}^2$$

- [1] Avec la tôle carrée :

  $$A' = 5^2 = 25 \text{ dm}^2$$

::::

2. **Aire obtenue.** 25 dm² au lieu de 15 dm² : 10 dm² de trop dans la commande de matière.
3. **Substitution.** Elle n'est pas respectée. Un programme écrit pour `Sheet` donne un résultat faux avec `SquareSheet`. En géométrie, un carré est un rectangle. Une tôle carrée **modifiable** ne se comporte pourtant pas comme une tôle rectangulaire modifiable. Avec des objets figés, sans `set_width`, le problème disparaît.

![À gauche, la tôle Sheet passe de 3 sur 3 à 5 sur 3 dm, aire 15 dm² ; à droite, SquareSheet passe à 5 sur 5 dm, aire 25 dm² au lieu de 15](img/phe-substitution.svg)

**Sur le schéma.**

- **En gris.** La tôle avant l'appel, 3 dm sur 3 dm dans les deux cas.
- **En vert et en rouge.** La tôle après `set_width(5)`.
- **Interprétation.** La fille fait plus que le contrat de sa mère : elle ne peut pas la remplacer.

```python run
from dataclasses import dataclass


class Sheet:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, value):
        self.width = value

    def area(self):
        return self.width * self.height


class SquareSheet(Sheet):
    def set_width(self, value):
        self.width = value
        self.height = value


@dataclass(frozen=True)
class FrozenSheet:
    width: int
    height: int

    def with_width(self, value):
        return FrozenSheet(value, self.height)

    def area(self):
        return self.width * self.height


for sheet in (Sheet(3, 3), SquareSheet(3, 3)):
    expected = 5 * sheet.height
    sheet.set_width(5)
    print(type(sheet).__name__, ": prévu", expected,
          "dm², obtenu", sheet.area(), "dm²")
print("Objet figé :", FrozenSheet(3, 3).with_width(5).area(), "dm²")
```

## Exercice 7 — Tester sans base de données (exercice pivot : protocole et injection)

**Difficulté : 5/5**

**Énoncé.** Le service `RecordIntervention` reçoit un dépôt `WorkOrderRepository` par son constructeur. On veut le tester sans base de données.

**Rappel.** Un bon garde son [invariant](poo.md) : il refuse toute demande qui porterait son total $T$ au-dessus du budget $B$, et le refus ne change pas $T$.

1. Écrivez un faux dépôt qui satisfait le protocole et compte les enregistrements.
2. Le service traite $k$ demandes, dont $r$ sont refusées. Démontrez que le nombre d'enregistrements vaut $s = k - r$.
3. Le budget est de 480 min. On demande 90, 150, 120, 180, puis 120 min. Calculez $T$ et $s$.
4. Écrivez trois tests, puis dites pourquoi ils resteront valables avec une base SQL.

**Solution**

1. **Le faux dépôt.** Il garde les bons dans un dictionnaire et augmente un compteur à chaque `save`.
2. **La preuve.** On suit les instructions de la méthode `execute`.

::: demonstration

**Données.** La méthode `execute` appelle `get`, puis `add_intervention`, puis `save`, une fois chacune et dans cet ordre. Le bon lève une erreur quand il refuse.

**On cherche.** Le nombre $s$ d'enregistrements après $k$ demandes, dont $r$ refusées.

**Raisonnement.** Démonstration directe, par disjonction de cas : une demande est soit acceptée, soit refusée.

:::: calcul Compter les enregistrements
- [4] **Demande acceptée.** Aucune erreur n'est levée : `save` s'exécute, et le compteur augmente de 1.
- [4] **Demande refusée.** L'erreur sort de la méthode avant `save` : le compteur ne change pas.
- [3] Il y a $k - r$ demandes acceptées et $r$ refusées. On additionne :

  $$s = (k - r) \times 1 + r \times 0$$

- [1] Résultat :

  $$s = k - r$$

::::

**Conclusion.** Le nombre d'enregistrements est le nombre de demandes acceptées (sans unité), quel que soit le dépôt.

:::

3. **Application.** Quatre demandes passent, une est refusée.

| Demande | Calcul | Réponse | $T$ | $s$ |
|---|---|---|---|---|
| 90 min | $0 + 90 = 90$ | acceptée | 90 min | 1 |
| 150 min | $90 + 150 = 240$ | acceptée | 240 min | 2 |
| 120 min | $240 + 120 = 360$ | acceptée | 360 min | 3 |
| 180 min | $360 + 180 = 540 > 480$ | refusée | 360 min | 3 |
| 120 min | $360 + 120 = 480$ | acceptée | 480 min | 4 |

On retrouve $s = k - r = 5 - 1 = 4$. Le total atteint exactement le budget, ce que l'invariant autorise.

4. **Les tests.** Le service n'appelle que `get` et `save`. Un dépôt SQL qui respecte ces deux méthodes donne donc les mêmes totaux. Il faudra seulement un test de plus, pour vérifier le dépôt SQL lui-même.

```python run
from typing import Protocol

BUDGET_MINUTES = 480
REQUESTS = (90, 150, 120, 180, 120)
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


def run(requests):
    """Process the requests; return total, saves and refusals."""
    order = WorkOrder(ORDER_ID, BUDGET_MINUTES)
    repository = FakeWorkOrderRepository(order)
    service = RecordIntervention(repository)
    refused = 0
    for minutes in requests:
        try:
            service.execute(ORDER_ID, minutes)
        except ValueError:
            refused += 1
    total = repository.get(ORDER_ID).total_minutes
    return total, repository.save_count, refused


def test_total_after_three_interventions():
    assert run(REQUESTS[:3]) == (360, 3, 0)


def test_refused_request_is_not_saved():
    assert run(REQUESTS[:4]) == (360, 3, 1)


def test_saves_are_accepted_requests():
    total, saves, refused = run(REQUESTS)
    assert saves == len(REQUESTS) - refused


TESTS = (test_total_after_three_interventions,
         test_refused_request_is_not_saved,
         test_saves_are_accepted_requests)
for test in TESTS:
    test()
print(len(TESTS), "tests réussis")
total, saves, refused = run(REQUESTS)
print("Total", total, "min ;", saves, "enregistrements ;",
      refused, "refus")
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min et $k = 5$ demandes.
- **Méthode.** Le service charge, modifie, enregistre ; un refus s'arrête avant l'enregistrement, donc $s = k - r$.
- **Résultat.** Le total vaut $T = 480$ min après $s = 4$ enregistrements.
- **Interprétation.** L'injection permet de compter ce que le service fait, sans base et en une fraction de seconde.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une classe fille ne définit pas la méthode `describe`. Laquelle s'exécute quand on l'appelle sur un objet de cette fille ?
2. Complétez par « est un » ou « a un » : un atelier … parc de machines ; un tour … machine. Quelle relation choisissez-vous dans chaque cas ?
3. Pourquoi la boucle `for i in day: i.spare_parts()` n'a-t-elle besoin d'aucun `if` ?
4. Emma écrit un service qui crée lui-même sa connexion à la base. Que lui conseillez-vous ?
5. `class D(B, C)`, où `B` et `C` héritent de `A`.
   - **Question a.** Dans quel ordre Python cherche-t-il une méthode ?
   - **Question b.** `A` et `C` définissent `check`, mais pas `B` ni `D`. Laquelle s'exécute ?

**Solution**

1. **Celle de la classe mère.** À revoir : [L'héritage](#heritage-une-classe-fille-reprend-sa-classe-mere).
2. **Un atelier a un parc de machines : composition. Un tour est une machine : héritage.** À revoir : [Choisir entre hériter et contenir](#regle-3-choisir-entre-heriter-et-contenir).
3. **Chaque objet connaît sa propre méthode.** Python la trouve dans sa classe au moment de l'appel. À revoir : [Le polymorphisme](#polymorphisme-un-meme-appel-plusieurs-comportements).
4. **Recevoir la connexion en paramètre du constructeur.** Elle pourra tester avec un faux dépôt. À revoir : [Injecter la dépendance](#regle-4-decrire-un-role-et-injecter-la-dependance).
5. **On applique la règle de fusion.** À revoir : [L'ordre de recherche](#regle-6-prevoir-l-ordre-de-recherche-d-une-methode).
   - **Réponse a.** `D`, `B`, `C`, puis `A`.
   - **Réponse b.** Celle de `C`, qui passe avant `A`.

## L'essentiel

- Une classe fille reçoit tout de sa mère ; elle ajoute, redéfinit, ou étend par `super()`.
- Le polymorphisme : un même appel exécute la méthode de la classe de l'objet. Il remplace les suites de `isinstance`.
- « Est un » s'écrit par héritage, « a un » par composition. Dans le doute, la composition garde mieux les règles du métier.
- Une fille doit pouvoir remplacer sa mère partout, sans surprise : c'est le principe de substitution.
- Hériter de `list` laisse entrer une durée trop longue :
  - $\boldsymbol{T' = T + d > B}$
- Un protocole décrit un rôle par ses méthodes ; un objet le satisfait sans en hériter.
- L'injection passe le dépôt au constructeur : le service se teste avec un faux dépôt.
- Image mentale : la prise murale. Elle fixe la forme de la fiche, et accepte tout appareil qui la respecte.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil Python | Section |
|---|---|---|
| Réutiliser une classe en la spécialisant | `class Fille(Mere):` | Règle 1 |
| Appeler la version de la mère | `super().methode(…)` | Règles 1 et 2, exercice 1 |
| Regrouper les erreurs du métier | `class BudgetExceededError(DomainError):` | Règle 1 |
| Un appel, un comportement par classe | méthode redéfinie | Règle 2, exercice 3 |
| Contenir des objets sans tout exposer | attribut privé `_interventions` | Règle 3, exercice 4 |
| Vérifier qu'une fille remplace sa mère | comparer au contrat de la mère | Règle 3, exercice 6 |
| Décrire un rôle sans famille | `typing.Protocol` | Règle 4 |
| Rendre un service testable | dépôt reçu par le constructeur | Règle 4, exercice 7 |
| Additionner, comparer, compter, parcourir | `__add__`, `order=True`, `__len__`, `__iter__` | Règle 5 |
| Savoir quelle méthode s'exécute | `Classe.__mro__`, règle de fusion | Règle 6, exercice 5 |

# Ressources et liens

## Sources du cours

- [*Inheritance & Composition*, cours *Software Construction*, MIT, 2014](https://web.mit.edu/6.005/www/fa14/classes/14-inheritance/) : preuve « Une méthode héritée contourne l'invariant », principe de substitution.
- [François Schwarzentruber, *Multiple inheritance*, ENS de Lyon](https://perso.ens-lyon.fr/francois.schwarzentruber/teaching/l3-prog/book/Python/python_oop_multipleinheritance.html) : preuve « L'ordre de recherche dans un losange ».
- [Michele Simionato, notice sur l'ordre de résolution des méthodes, documentation Python](https://docs.python.org/fr/3/howto/mro.html) : règle de fusion et cas impossibles.

## Vidéos et liens

- [Vidéo — Graven : l'héritage en Python](https://youtu.be/fW4818AS88I)
- [Vidéo — Cours Python : héritage multiple et ordre de résolution](https://youtu.be/-RX6XLky5l8)
- [Documentation Python, tutoriel : les classes et l'héritage](https://docs.python.org/fr/3/tutorial/classes.html)
- [Documentation Python : la fonction `super()`](https://docs.python.org/fr/3/library/functions.html#super)
- [Documentation Python : noms des méthodes spéciales](https://docs.python.org/fr/3/reference/datamodel.html#special-method-names)
- [Documentation Python : `typing.Protocol`](https://docs.python.org/fr/3/library/typing.html#typing.Protocol)
- [PEP 544, *Protocols: Structural subtyping (static duck typing)*](https://peps.python.org/pep-0544/)
- [PEP 484, *Type Hints*](https://peps.python.org/pep-0484/)
- [Martin Fowler, *Inversion of Control Containers and the Dependency Injection pattern* (2004)](https://martinfowler.com/articles/injection.html)
- [Refactoring.Guru : les patrons de conception](https://refactoring.guru/fr/design-patterns)
