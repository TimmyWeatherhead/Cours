---
id: Timmy-INF-PYT-POO-001
titre: Programmation orientée objet en Python
niveau: debutant
classe: Terminale
filiere: [lycée]
tags: [terminale, python, poo, classe, objet, attribut, methode, encapsulation, nsi, ddd]
metiers: [Automatisme, Développement avec l'IA]
ordre: 1
resume: Une classe est un moule, un objet est une pièce sortie du moule. Dans un atelier, chaque bon de travail devient un objet qui connaît sa machine, son budget et ses réparations. Il sait même refuser une demande de trop. Ce cours montre comment écrire une classe en Python, comment protéger ses données et comment prouver que la règle tient toujours.
---

> **Fil rouge Python** · **Vient de** : [algorithmique et boucles](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md) (Seconde), [boucles en Python](boucles-python.md) · **Sert à** : [héritage et polymorphisme en Python](poo-heritage-polymorphisme.md), [les diagrammes de structure](../uml/uml2-par-la-pratique.md), [entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubrique « Structures de données » : contenu « Vocabulaire de la programmation objet : classes, attributs, méthodes, objets. » ; capacités attendues « Écrire la définition d'une classe. Accéder aux attributs et méthodes d'une classe. » ; contenu « Structures de données, interface et implémentation. », capacité « Distinguer interface et implémentation. »

**À la fin de ce cours, vous saurez :**

- lire une classe et suivre un objet appel après appel (exercice 1) ;
- écrire une classe avec son constructeur et ses méthodes (exercices 2 et 5) ;
- distinguer « le même objet » et « deux objets égaux » (exercices 3 et 4) ;
- séparer l'interface et l'implémentation (exercices 6 et 7) ;
- prouver qu'une règle du métier reste vraie après chaque appel (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : des variables éparpillées

Dans un jeu vidéo, chaque personnage a son nom, ses points de vie et ses actions. Un atelier d'usinage a le même besoin pour ses réparations. Le chef d'atelier ouvre un **bon de travail** : la fiche qui regroupe les réparations faites sur une machine.

Le logiciel qui range ces bons fait de la gestion de la maintenance assistée par ordinateur (GMAO).

Le bon `WO-2026-014` porte sur la presse `PRESSE-03`. Son budget est de 480 min, une journée de 8 h. Les techniciens y notent trois interventions de 90, 150 et 120 min.

Sans objet, on range ces données dans des variables séparées : `order_id`, `machine`, `budget`, `total`. Pour un second bon, il en faut quatre autres. Une fonction peut alors ajouter 180 min au mauvais total, ou dépasser le budget, sans que rien ne l'arrête.

La **programmation orientée objet** (POO) regroupe dans un même objet les données d'une chose du métier et les opérations permises sur elle. Le programme de terminale en donne le vocabulaire : classe, attribut, méthode, objet.

::: facile
Un atelier note ses réparations sur des fiches.
Chaque fiche a 4 informations : un numéro, une machine, un budget, un total.
Avec des variables séparées, on se trompe de fiche.
Un **objet** garde ensemble les informations d'une fiche.
:::

## Classe et objet

Une **classe** est la définition d'un nouveau type : elle décrit les données que porte chaque objet de ce type et les opérations qu'il sait faire. On l'écrit une seule fois.

Un **objet** est une valeur créée à partir d'une classe. On dit aussi qu'il est une **instance** de cette classe. Créer un objet s'appelle **instancier** la classe. La classe `WorkOrder` (« bon de travail ») décrit tous les bons. Les bons `WO-2026-014` et `WO-2026-015` sont deux objets distincts de cette même classe.

![La classe WorkOrder, à gauche, donne la liste des attributs et des méthodes ; à droite, deux objets : le bon 014 pour la presse, budget 480 min, total 360 min ; le bon 015 pour le tour, budget 240 min, total 0 min](img/poo-classe-objets.svg)

**Sur le schéma.**

- **À gauche.** La classe : elle nomme les données et les opérations, sans aucune valeur.
- **À droite.** Deux objets : ils ont les mêmes attributs, avec des valeurs différentes.
- **Interprétation.** Ajouter une réparation au premier bon ne change rien au second.

::: facile
Une **classe** est comme un moule.
Un **objet** est comme une pièce sortie du moule.
Avec 1 moule, on fabrique beaucoup de pièces.
Chaque pièce a ses propres valeurs.
:::

## Attribut et méthode

Un **attribut** est une donnée rattachée à un objet. Chaque bon a ses propres attributs : son identifiant, sa machine, son budget, son total.

Une **méthode** est une fonction définie dans la classe, qui agit sur un objet. On l'appelle sur un objet précis : `order.add_intervention(90)` ajoute 90 min au bon `order`, et à lui seul.

On accède à un attribut ou à une méthode par la **notation pointée** : le nom de l'objet, un point, puis le nom de l'attribut ou de la méthode.

::: facile
Un **attribut** est une information de l'objet.
Une **méthode** est une action de l'objet.
On écrit le nom de l'objet, un point, puis l'action.
:::

## Interface et implémentation

L'**interface** d'une classe est la liste des méthodes que l'on peut appeler, avec ce qu'elles font. L'**implémentation** est la façon dont elles sont écrites : les attributs internes et le code des méthodes.

Une voiture se conduit de la même façon avec un moteur à essence ou électrique : le volant et les pédales sont l'interface, le moteur est l'implémentation.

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

> **À retenir** : une classe décrit un type, un objet en est un exemplaire. Les attributs sont ses données, les méthodes ses actions. On passe par l'interface, et l'objet garde ses règles.

::: facile
L'**interface** est la liste des actions permises.
L'**implémentation** est cachée à l'intérieur.
Le bon regarde son budget, puis il répond oui ou non.
Le total reste sous 480 minutes, ou juste à 480.
:::

# Les règles et les outils

## Règle 1 : définir une classe et créer un objet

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

## Règle 2 : appeler une méthode sur un objet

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

  Le reste est la différence avec le budget :

  $$B - T = 480 - 360 = 120 \text{ min}$$

- **Résultat.** $T = 360$ min et il reste 120 min.
- **Interprétation.** Cette classe accepte encore n'importe quel ajout : rien n'empêche $T$ de dépasser $B$. La règle 3 corrige ce défaut.

## Règle 3 : laisser la méthode garder l'invariant

Pour protéger le budget, le bon doit être le seul à modifier son total. On distingue alors l'interface, publique, de l'implémentation, interne. Le programme demande cette distinction. Les attributs internes et `@property` sont un complément ([Éduscol, p. 9](https://eduscol.education.fr/document/7319/download)).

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

  $$T + d = 360 + 180 = 540 > 480$$

- **Résultat.** La demande est refusée ; le total reste $T = 360$ min.
- **Interprétation.** Le code extérieur ne peut ni ajouter sans contrôle, ni écrire le total : l'invariant $T \leq B$ est gardé par la classe.

![Jauge du budget de 480 min : le total passe à 90, 240 puis 360 min ; la demande de 180 min mènerait à 540 min, au-delà du budget, et elle est refusée](img/poo-budget.svg)

**Sur le graphe.**

- **En bleu.** Le total après chaque demande acceptée : 90, 240, puis 360 min.
- **En rouge.** La demande refusée : elle franchirait la ligne du budget.
- **Interprétation.** Le total peut s'approcher de la ligne ou la toucher, jamais la franchir.

La règle est vraie pour n'importe quelle suite de demandes. Notons $T_k$ le total après $k$ demandes :

$$T_k \leq B$$

::: demonstration L'invariant du budget

**Données.** Un budget $B \geq 0$ ; un total de départ $T_0 = 0$ ; des demandes $d_1, d_2, \dots$ La méthode accepte $d_k$ seulement si $T_{k-1} + d_k \leq B$. Aucun autre code ne modifie le total.

**On cherche.** Une preuve que $T_k \leq B$ pour tout entier $k$.

**Raisonnement.** Démonstration par récurrence sur le nombre $k$ de demandes traitées : on vérifie la règle à la création, puis on montre que chaque appel la conserve.

:::: calcul Conservation de la règle par un appel
- [4] À la création, le total vaut 0. Comme $B \geq 0$, on a $T_0 \leq B$.
- [3] Supposons la règle vraie après $k - 1$ demandes :

  $$T_{k-1} \leq B$$

- [4] Premier cas, la demande est acceptée. La méthode a vérifié le nouveau total avant de l'écrire, donc $T_k = T_{k-1} + d_k \leq B$.
- [4] Second cas, la demande est refusée. La méthode lève l'erreur avant d'écrire, donc $T_k = T_{k-1} \leq B$.
- [1] Dans les deux cas, la règle est encore vraie :

  $$T_k \leq B$$

::::

**Conclusion.** Le total, en min, ne dépasse jamais le budget, quel que soit le nombre de demandes.

**Source.** [James Riely, notes de cours sur les invariants de classe, université DePaul, d'après Cay Horstmann](https://fpl.cs.depaul.edu/jriely/450/notes/notes-horstmann-03-052.html), pour la méthode. Une condition vraie après le constructeur et conservée par chaque méthode reste toujours vraie. La preuve est appliquée ici au budget.

:::

En Python, le tiret bas est une convention : rien n'interdit de passer outre. Un nom à deux tirets bas, `__total`, est renommé par Python en `_WorkOrder__total` : l'accès direct devient plus difficile, mais reste possible.

::: facile
Le bon garde son total pour lui.
On lui demande d'ajouter une réparation.
Il calcule le nouveau total.
Si le total dépasse le budget, il refuse.
La règle reste donc toujours vraie.
:::

## Règle 4 : comparer et afficher des objets

Une **méthode spéciale** a un nom entouré de deux tirets bas. Python l'appelle tout seul dans une situation précise : `__init__` à la création, `__repr__` à l'affichage, `__eq__` pour l'opérateur `==`.

Une durée de 90 min se représente par un objet `Duration`. Sans méthode spéciale, deux durées de 90 min sont deux objets différents, et `==` répond « différents ».

- **`__repr__`.** Rend un texte qui décrit l'objet, utilisé par `print` et par l'interpréteur.
- **`__eq__`.** Dit quand deux objets sont égaux ; par défaut, `==` compare l'identité, comme `is`.

L'**identité** d'un objet est ce qui le distingue de tous les autres, même s'ils ont les mêmes valeurs ([Emmanuel Franck, université de Strasbourg, p. 22](https://irma.math.unistra.fr/~franck/cours/Pythonl2/cours2_2021_slides.pdf)). Deux vis de même référence sont égales, mais ce sont deux vis.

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

::: facile
`is` demande : est-ce le même objet ?
`==` demande : ont-ils la même valeur ?
2 billets de 10 euros ont la même valeur.
Ce sont pourtant 2 billets.
:::

## Pour aller plus loin : la classe de données figée

Cette partie dépasse le programme de terminale : vous pouvez la sauter. Elle prépare le cours de [conception pilotée par le domaine](../conception-logicielle/entites-objets-valeurs-agregats.md).

Pour le métier, une durée n'a pas d'identité : deux durées de 90 min sont interchangeables. On ne la modifie pas, on en calcule une autre. Un tel objet, défini par sa seule valeur et jamais modifié, s'appelle un **objet-valeur**.

Le décorateur `@dataclass(frozen=True)` du module `dataclasses` (PEP 557) écrit pour nous `__init__`, `__repr__` et `__eq__` à partir des attributs annotés. Avec cette option `frozen`, toute affectation lève `FrozenInstanceError`.

- **`__post_init__`.** Appelée juste après `__init__`, elle refuse une durée négative : une durée invalide n'existe jamais.
- **`__add__`.** Méthode spéciale de l'opérateur `+` ; elle rend une nouvelle durée, l'ancienne ne bouge pas.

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

::: facile
Une durée figée garde toujours sa valeur.
Pour ajouter 2 durées, on en crée une nouvelle.
:::

## Tous les mots du cours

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

::: facile
Ce tableau donne les mots importants.
La première colonne donne le mot.
La dernière colonne donne un exemple de l'atelier.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Algorithmique<br/>variables et boucles"] --> B["Classes et objets<br/>ce cours"]
    B --> C["Héritage<br/>et polymorphisme"]
    B --> D["Diagramme<br/>de classes"]
    C --> E["Entités, valeurs<br/>et agrégats"]
    D --> E
```

Le cours d'[algorithmique](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md) a donné les variables, les conditions et les boucles. Ce cours les range dans des classes : le bon de travail devient un objet qui garde son budget.

Le cours suivant, [héritage et polymorphisme](poo-heritage-polymorphisme.md), relie plusieurs classes entre elles ; il présente aussi l'injection de dépendance et les protocoles du module `typing`. Le [diagramme de classes UML (Unified Modeling Language)](../uml/uml2-par-la-pratique.md) les dessine avant le code. Enfin, le cours [entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md) reprend `WorkOrder` et `Duration` comme briques du modèle du domaine.

# Exemple travaillé

**La journée du bon `WO-2026-014`.** La presse a un budget de 480 min. On note trois interventions, on en demande une de trop, puis on ferme le bon. Que répond l'objet à chaque demande ?

**Étape 1, créer le bon.** On instancie `WorkOrder("WO-2026-014", "PRESSE-03", Duration(480))`. Le constructeur met le total à 0 min et l'état à « ouvert ».

**Étape 2, noter les interventions.** On appelle trois fois `add_intervention`, avec 90, 150 puis 120 min. Chaque ajout respecte l'invariant :

$$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \leq 480$$

**Étape 3, refuser le dépassement.** Un technicien demande 180 min. La méthode calcule le nouveau total, le compare au budget, et refuse :

$$T + d_4 = 360 + 180 = 540 > 480$$

**Étape 4, clore le bon.** La méthode `close()` passe l'état à « clos ». Toute demande ultérieure est refusée, quelle que soit sa durée.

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

::: facile
Le bon accepte 90, 150 et 120 minutes.
Il refuse 180 minutes : c'est trop pour le budget.
On ferme le bon.
Il refuse alors toute nouvelle demande.
:::

# Pièges classiques

> **Piège classique** : oublier `self`. **Copie fautive :** « `def remaining():` dans la classe `WorkOrder`. » **Diagnostic :** l'appel `order.remaining()` passe l'objet en premier argument ; Python répond « takes 0 positional arguments but 1 was given ». **Correction :** on écrit `def remaining(self):`.

> **Piège n°2** : une liste partagée par tous les objets. **Copie fautive :** « `interventions = []` juste sous `class WorkOrder:`. » **Diagnostic :** c'est un attribut de classe ; une intervention ajoutée au bon 014 apparaît dans le bon 015. **Correction :** on crée la liste dans `__init__`, avec `self.interventions = []` (exercice 4).

> **Piège n°3** : contourner l'interface. **Copie fautive :** « `order._total_minutes = 540` » **Diagnostic :** Python l'accepte ; le bon affiche 540 min pour un budget de 480 min, sans aucune erreur. **Correction :** on appelle `add_intervention`. Un nom qui commence par `_` ne s'écrit jamais hors de sa classe.

> **Piège n°4** : croire qu'une affectation copie l'objet. **Copie fautive :** « `backup = order` pour garder une copie du bon. » **Diagnostic :** les deux noms désignent le même objet ; ce qu'on ajoute à `order` se voit dans `backup`. **Correction :** on crée un second objet, ou on utilise `copy.deepcopy`.

> **Piège n°5** : oublier les parenthèses d'un appel. **Copie fautive :** « `print(order.remaining)` » **Diagnostic :** on affiche la méthode elle-même, avec un texte comme `<bound method …>`. **Correction :** on écrit `order.remaining()`.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire une classe

**Difficulté : 1/5**

**Énoncé.** Un tour doit usiner une série de pièces. Le programme suivant compte les pièces faites :

```python
class PartCounter:
    def __init__(self, machine, target):
        self.machine = machine
        self.target = target
        self.made = 0

    def add(self, quantity):
        self.made = self.made + quantity

    def missing(self):
        return self.target - self.made


counter = PartCounter("TOUR-01", 200)
other = PartCounter("TOUR-02", 120)
counter.add(75)
counter.add(60)
```

1. Donnez le nom de la classe, ses attributs, ses méthodes, et le nombre d'objets créés.
2. Que valent `counter.made` et `counter.missing()` à la fin ?
3. Que vaut `other.missing()` ?

**Solution**

1. **Vocabulaire.** La classe est `PartCounter`. Ses attributs sont `machine`, `target` et `made`. Ses méthodes sont le constructeur `__init__`, `add` et `missing`. Deux objets sont créés.
2. **Premier objet.** On suit les deux appels de `add`.

:::: calcul Pièces faites et pièces manquantes
- [3] Notons $q_1$ et $q_2$ les quantités ajoutées et $C$ l'objectif. Le compteur part de 0 :

  $$n = q_1 + q_2$$

- [4] La méthode `missing` rend la différence avec l'objectif : $m = C - n$.
- [2] Application numérique :

  $$n = 75 + 60 = 135$$

- [1] Résultat :

  $$m = 200 - 135 = 65 \text{ pièces}$$

::::

3. **Second objet.** Personne n'a appelé `other.add` : son compteur vaut toujours 0. Il manque donc 120 pièces.

```python run
class PartCounter:
    def __init__(self, machine, target):
        self.machine = machine
        self.target = target
        self.made = 0

    def add(self, quantity):
        self.made = self.made + quantity

    def missing(self):
        return self.target - self.made


counter = PartCounter("TOUR-01", 200)
other = PartCounter("TOUR-02", 120)
counter.add(75)
counter.add(60)
for each in (counter, other):
    print(each.machine, ":", each.made, "faites,",
          each.missing(), "manquantes")
```

## Exercice 2 — Écrire la classe `Duration`

**Difficulté : 2/5**

**Énoncé.** On veut une classe `Duration` qui représente une durée en minutes entières.

1. Écrivez son constructeur : il reçoit `minutes` et lève `ValueError` si la valeur est négative.
2. Écrivez une méthode `plus(other)` qui rend une nouvelle durée, somme des deux.
3. Montrez que `plus` ne peut jamais créer une durée négative.
4. Calculez la durée totale des interventions de 90, 150 et 120 min, puis essayez de créer une durée de $-30$ min.

**Solution**

1. **Constructeur.** Il teste la valeur **avant** de créer l'attribut. Une durée négative n'existe donc jamais.
2. **Méthode `plus`.** Elle additionne les attributs `minutes` des deux objets et rend un nouvel objet. Les deux durées de départ ne changent pas.
3. **Signe de la somme.** On part de deux durées qui existent.

:::: calcul La somme de deux durées
- [3] Notons $d$ et $d'$ les attributs `minutes` des deux objets. Le constructeur les a acceptés :

  $$d \geq 0 \qquad d' \geq 0$$

- [4] On ajoute ces deux inégalités de même sens :

  $$d + d' \geq 0$$

- [4] Le constructeur accepte donc toujours la somme.
- [2] Pour les trois interventions, on appelle `plus` deux fois : $90 + 150 = 240$, puis $240 + 120 = 360$.
- [1] Résultat :

  $$d_1 + d_2 + d_3 = 360 \text{ min}$$

::::

4. **Les deux essais.** La durée totale vaut 360 min. La création d'une durée de $-30$ min lève `ValueError`.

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
    print("Durée de −30 min refusée :", error)
```

## Exercice 3 — Identité ou égalité ?

**Difficulté : 2/5**

**Énoncé.** On exécute ces lignes, avec la classe `Duration` de la règle 4, qui définit `__eq__` :

```python
first = Duration(90)
second = Duration(90)
alias = first
```

1. Combien d'objets sont créés ?
2. Que valent `first is second`, `first == second` et `first is alias` ?
3. Que vaudrait `first == second` si la classe ne définissait pas `__eq__` ?

**Solution**

1. **Compter les objets.** Chaque appel à la classe crée un objet : il y en a deux. L'affectation `alias = first` n'en crée aucun. Elle donne un second nom au premier objet.
2. **Les trois tests.**
   - **`first is second`** vaut `False` : ce sont deux objets.
   - **`first == second`** vaut `True` : `__eq__` compare les attributs `minutes`, 90 et 90.
   - **`first is alias`** vaut `True` : les deux noms désignent le même objet.
3. **Sans `__eq__`.** Python compare les identités. Les deux objets sont distincts : `first == second` vaut `False`.

![Trois noms et deux objets : first et alias désignent le même objet Duration de 90 min ; second désigne un autre objet Duration de 90 min](img/poo-identite.svg)

**Sur le schéma.**

- **À gauche.** Les noms écrits dans le programme.
- **À droite.** Les objets en mémoire. Ils ont la même valeur, 90 min.
- **Interprétation.** Le test `is` suit les flèches et compare les objets atteints. Le test `==` compare leurs valeurs.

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
print("sans __eq__ :", RawDuration(90) == RawDuration(90))
```

## Exercice 4 — L'alarme qui change de machine

**Difficulté : 3/5**

**Énoncé.** Une classe garde les alarmes de chaque machine :

```python
class Machine:
    alarms = []

    def __init__(self, name):
        self.name = name

    def record(self, alarm):
        self.alarms.append(alarm)
```

La presse enregistre deux alarmes, « pression » puis « température ». Le tour en enregistre une, « vibration ».

1. Combien d'alarmes le programme affiche-t-il pour la presse ? Et pour le tour ?
2. Expliquez l'erreur.
3. Corrigez la classe.

**Solution**

1. **Résultat affiché.** Trois alarmes pour la presse, et trois aussi pour le tour.
2. **L'erreur.** La liste `alarms` est écrite dans le corps de la classe. C'est un attribut de classe : il n'existe qu'une liste, partagée par toutes les machines. Chaque `append` la modifie pour tout le monde.
3. **La correction.** Chaque objet doit créer sa propre liste. On le fait dans le constructeur, avec `self.alarms = []`.

![À gauche, la liste écrite dans la classe : les deux machines désignent la même liste de trois alarmes ; à droite, la liste créée dans le constructeur : la presse a deux alarmes, le tour en a une](img/poo-liste-partagee.svg)

**Sur le schéma.**

- **À gauche.** Les deux flèches arrivent à la même liste : les alarmes se mélangent.
- **À droite.** Chaque machine a sa liste.
- **Interprétation.** Une donnée propre à un objet se crée toujours dans `__init__`.

```python run
class SharedMachine:
    alarms = []                        # one list for every machine

    def __init__(self, name):
        self.name = name

    def record(self, alarm):
        self.alarms.append(alarm)


class Machine:
    def __init__(self, name):
        self.name = name
        self.alarms = []               # one list per machine

    def record(self, alarm):
        self.alarms.append(alarm)


for model, label in ((SharedMachine, "liste dans la classe"),
                     (Machine, "liste dans __init__")):
    press, lathe = model("PRESSE-03"), model("TOUR-01")
    press.record("pression")
    press.record("température")
    lathe.record("vibration")
    print(label, ": presse", len(press.alarms),
          ", tour", len(lathe.alarms))
```

## Exercice 5 — La plaquette de coupe

**Difficulté : 3/5**

**Énoncé.** Une plaquette de tour s'use. Le fabricant garantit $L = 900$ s de coupe. Chaque pièce demande $c = 72$ s de coupe.

1. Écrivez une classe `Insert` avec une méthode `cut()`. Elle compte une pièce de plus, ou refuse si la durée garantie serait dépassée.
2. Quel invariant cette classe garde-t-elle ?
3. Combien de pièces peut-on usiner avant de changer la plaquette ? Combien de secondes de coupe reste-t-il ?

**Solution**

1. **La classe.** `cut` calcule la nouvelle durée, la compare à la limite, puis seulement modifie l'attribut.
2. **L'invariant.** La durée utilisée $u$ ne dépasse jamais la durée garantie : $u \leq L$.
3. **Le nombre de pièces.** C'est le dernier appel accepté.

:::: calcul Nombre de pièces par plaquette
- [3] Après $k$ pièces, la durée utilisée vaut $u_k = k\,c$. L'invariant impose :

  $$k\,c \leq L$$

- [4] On divise par $c > 0$. Le nombre de pièces est le plus grand entier qui convient, noté avec la partie entière :

  $$N = \left\lfloor \frac{L}{c} \right\rfloor$$

- [2] Application numérique :

  $$\frac{L}{c} = \frac{900}{72} = 12{,}5$$

- [4] La 13e pièce demanderait $13 \times 72 = 936$ s, plus que 900 s : elle est refusée.
- [1] Résultat :

  $$N = 12 \text{ pièces} \qquad L - N\,c = 900 - 864 = 36 \text{ s}$$

::::

```python run
class Insert:
    """A cutting insert with a guaranteed cutting time."""

    def __init__(self, limit_seconds, seconds_per_part):
        self.limit_seconds = limit_seconds
        self.seconds_per_part = seconds_per_part
        self._used_seconds = 0
        self.parts = 0

    def cut(self):
        new_used = self._used_seconds + self.seconds_per_part
        if new_used > self.limit_seconds:
            raise ValueError(f"{new_used} s > {self.limit_seconds} s")
        self._used_seconds = new_used
        self.parts = self.parts + 1

    def remaining(self):
        return self.limit_seconds - self._used_seconds


insert = Insert(900, 72)
worn = False
while not worn:
    try:
        insert.cut()
    except ValueError as error:
        worn = True
        print("Pièce refusée :", error)
print("Pièces usinées :", insert.parts)
print("Coupe restante :", insert.remaining(), "s")
```

## Exercice 6 — Deux façons d'écrire une file d'attente

**Difficulté : 4/5**

**Énoncé.** Les bons de travail attendent dans une **file** : le premier arrivé est le premier traité. L'interface a deux méthodes : `add(order)` met un bon en attente, `take()` rend le plus ancien.

- **Version A.** Une seule liste. `add` ajoute à la fin, `take` retire le premier élément avec `pop(0)`.
- **Version B.** Deux listes, `inbox` et `outbox`. `add` ajoute à la fin de `inbox`. `take` retire la fin de `outbox`. Si `outbox` est vide, on y verse d'abord `inbox`, élément par élément, en partant de la fin.

1. On ajoute 014 et 015, on prend un bon, on ajoute 016, puis on prend deux bons. Que rend chaque version ?
2. Avec `pop(0)`, Python décale d'une place tous les éléments restants. Combien de décalages faut-il pour vider une file de $n$ bons ?
3. Combien d'éléments la version B déplace-t-elle pour vider la même file ?
4. Un programme utilise la version A. Que faut-il changer pour passer à la version B ?

**Solution**

1. **Même réponse.** Les deux versions rendent 014, puis 015, puis 016.

| Appel | Version A | `inbox` de B | `outbox` de B | Bon rendu |
|---|---|---|---|---|
| `add(014)`, `add(015)` | 014, 015 | 014, 015 | vide | |
| `take()` | 015 | vide | 015 | 014 |
| `add(016)` | 015, 016 | 016 | 015 | |
| `take()` | 016 | 016 | vide | 015 |
| `take()` | vide | vide | vide | 016 |

2. **Version A.** On additionne les décalages.

:::: calcul Décalages pour vider une file de n bons
- [3] Le premier `pop(0)` laisse $n - 1$ éléments, tous décalés. Le suivant en décale $n - 2$, et ainsi de suite jusqu'à 0 :

  $$D = (n - 1) + (n - 2) + \dots + 1 + 0$$

- [4] C'est la [somme des entiers](boucles-python.md) de 1 à $n - 1$ :

  $$D = \frac{n\,(n - 1)}{2}$$

- [2] Pour $n = 1\,000$ :

  $$D = \frac{1\,000 \times 999}{2}$$

- [1] Résultat :

  $$D = 499\,500 \text{ décalages}$$

::::

3. **Version B.** Chaque bon passe une seule fois de `inbox` à `outbox`. Il faut $n$ déplacements, soit 1 000 pour 1 000 bons.
4. **Le changement.** Une seule ligne : celle qui crée la file. L'interface est la même, donc tous les appels à `add` et `take` restent valables. C'est tout l'intérêt de séparer l'interface et l'implémentation.

```python run
class ListQueue:
    """Version A: a single list."""

    def __init__(self):
        self._items = []
        self.moves = 0

    def add(self, order):
        self._items.append(order)

    def take(self):
        order = self._items.pop(0)
        self.moves = self.moves + len(self._items)   # shifted items
        return order


class TwoListQueue:
    """Version B: an inbox and an outbox."""

    def __init__(self):
        self._inbox = []
        self._outbox = []
        self.moves = 0

    def add(self, order):
        self._inbox.append(order)

    def take(self):
        if not self._outbox:
            while self._inbox:
                self._outbox.append(self._inbox.pop())
                self.moves = self.moves + 1
        return self._outbox.pop()


for model in (ListQueue, TwoListQueue):
    queue = model()
    queue.add("014")
    queue.add("015")
    served = [queue.take()]
    queue.add("016")
    served = served + [queue.take(), queue.take()]
    big_queue = model()
    for number in range(1000):
        big_queue.add(number)
    for number in range(1000):
        assert big_queue.take() == number
    print(model.__name__, ":", " ".join(served),
          "; déplacements pour 1000 bons :", big_queue.moves)
```

## Exercice 7 — Annuler une intervention (exercice pivot : interface et invariant)

**Difficulté : 5/5**

**Énoncé.** Le bon `WO-2026-014` a un budget $B = 480$ min et part vide. Le chef d'atelier veut pouvoir annuler la dernière intervention. L'objet garde maintenant la **liste** des durées acceptées, et son total en est la somme.

**Rappel.** Une démonstration par [récurrence](../../mathematiques/fil-1-linearite/suites-limites.md) a deux temps : la règle est vraie au départ, et chaque étape la conserve.

1. Écrivez la méthode `cancel_last()`. Elle retire la dernière durée, ou lève une erreur si la liste est vide.
2. Démontrez que le total reste toujours entre 0 et $B$, quelle que soit la suite d'appels.
3. On demande 90, 150, 120, puis 180 min. On annule la dernière intervention, puis on redemande 180 min. Donnez le total après chaque appel.
4. Citez ce qui appartient à l'interface, et ce qui appartient à l'implémentation.

**Solution**

1. **La méthode.** Elle vérifie que la liste contient une durée, puis la retire avec `pop()`. Le total n'est pas rangé : on le calcule à la demande, avec `sum`.
2. **La preuve.** On étend l'invariant du budget aux deux méthodes.

::: demonstration

**Données.** Un budget $B \geq 0$. Une liste de durées acceptées, vide au départ, de somme $T$. Toute durée demandée est positive ou nulle, car `Duration` refuse les autres.

**On cherche.** Une preuve que $0 \leq T \leq B$ après chaque appel.

**Raisonnement.** Démonstration par récurrence sur le nombre d'appels, avec une disjonction de cas : un appel ajoute, annule, ou est refusé.

:::: calcul Les trois effets possibles d'un appel
- [4] À la création, la liste est vide et $T = 0$. La règle $0 \leq T \leq B$ est vraie.
- [3] Supposons la règle vraie avant un appel. Notons $T'$ le total après l'appel.
- [4] **Ajout accepté.** On a $T' = T + d$, avec $d \geq 0$ : donc $T' \geq 0$. La méthode a vérifié que $T + d \leq B$ : donc $T' \leq B$.
- [4] **Annulation.** On retire une durée $d \geq 0$ de la liste : $T' = T - d \leq T \leq B$. Il reste une somme de durées positives ou nulles : donc $T' \geq 0$.
- [4] **Appel refusé.** La liste ne change pas : $T' = T$.
- [1] Dans les trois cas, la règle est encore vraie :

  $$0 \leq T' \leq B$$

::::

**Conclusion.** Le total, en min, reste entre 0 et le budget après toute suite d'appels.

:::

3. **Les totaux.** On suit les six appels.

| Appel | Calcul | Réponse | Total |
|---|---|---|---|
| ajouter 90 | $0 + 90 = 90$ | accepté | 90 min |
| ajouter 150 | $90 + 150 = 240$ | accepté | 240 min |
| ajouter 120 | $240 + 120 = 360$ | accepté | 360 min |
| ajouter 180 | $360 + 180 = 540 > 480$ | refusé | 360 min |
| annuler | $360 - 120 = 240$ | accepté | 240 min |
| ajouter 180 | $240 + 180 = 420$ | accepté | 420 min |

4. **Interface et implémentation.** L'interface comprend le constructeur, `add_intervention`, `cancel_last` et la lecture de `total_minutes`. L'implémentation comprend la liste `_accepted` et le test du budget. On est passé d'un nombre à une liste sans rien changer pour les appels déjà écrits.

```python run
PRESS_BUDGET_MINUTES = 480


class BudgetExceededError(Exception):
    """The intervention would exceed the work order budget."""


class WorkOrder:
    def __init__(self, order_id, budget_minutes):
        self.order_id = order_id
        self.budget_minutes = budget_minutes
        self._accepted = []

    @property
    def total_minutes(self):
        return sum(self._accepted)

    def add_intervention(self, minutes):
        new_total = self.total_minutes + minutes
        if new_total > self.budget_minutes:
            raise BudgetExceededError(f"{new_total} min")
        self._accepted.append(minutes)

    def cancel_last(self):
        if not self._accepted:
            raise ValueError("aucune intervention à annuler")
        return self._accepted.pop()


order = WorkOrder("WO-2026-014", PRESS_BUDGET_MINUTES)
for request in (90, 150, 120, 180, "cancel", 180):
    try:
        if request == "cancel":
            removed = order.cancel_last()
            print(f"annulation de {removed} min, ", end="")
        else:
            order.add_intervention(request)
            print(f"{request} min accepté, ", end="")
    except BudgetExceededError as error:
        print(f"{request} min refusé ({error}), ", end="")
    print("total", order.total_minutes, "min")
    assert 0 <= order.total_minutes <= order.budget_minutes
print("reste :", order.budget_minutes - order.total_minutes, "min")
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min et six appels.
- **Méthode.** Chaque appel vérifie avant de modifier : $T' = T + d \leq B$ pour un ajout.
- **Résultat.** Le total final vaut $T = 420$ min, et il reste $480 - 420 = 60$ min.
- **Interprétation.** La même demande de 180 min est refusée, puis acceptée : la réponse dépend de l'état de l'objet.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Dans `press = Machine("PRESSE-03")`, quel mot désigne la classe, et quel mot désigne l'objet ?
2. À quoi sert le paramètre `self` ? Qui lui donne sa valeur ?
3. Hugo écrit `b = a`, où `a` est un bon de travail, puis `b.add_intervention(30)`. Le total de `a` change-t-il ?
4. Une classe garde la règle « le total ne dépasse pas 100 ». Le total vaut 85. Que doit faire la méthode d'ajout si on lui demande 20 ?
5. On remplace une liste par un dictionnaire à l'intérieur d'une classe, sans toucher aux noms des méthodes.
   - **Question a.** A-t-on changé l'interface ou l'implémentation ?
   - **Question b.** Faut-il corriger les programmes qui utilisent la classe ?

**Solution**

1. **`Machine` est la classe, `press` désigne l'objet.** Appeler la classe crée l'objet. À revoir : [Classe et objet](#classe-et-objet).
2. **`self` désigne l'objet sur lequel la méthode agit.** Python lui donne sa valeur au moment de l'appel. À revoir : [Appeler une méthode](#regle-2-appeler-une-methode-sur-un-objet).
3. **Oui.** Les deux noms désignent le même objet. À revoir : [Comparer et afficher des objets](#regle-4-comparer-et-afficher-des-objets).
4. **Refuser, sans modifier le total.** Le nouveau total serait 105. À revoir : [Laisser la méthode garder l'invariant](#regle-3-laisser-la-methode-garder-l-invariant).
5. **On n'a touché qu'à l'intérieur.** À revoir : [Interface et implémentation](#interface-et-implementation).
   - **Réponse a.** L'implémentation.
   - **Réponse b.** Non, si ces programmes passent par les méthodes.

## L'essentiel

- Une classe définit un type. Un objet est une instance de cette classe, créée en appelant la classe.
- Le constructeur `__init__` donne leur valeur de départ aux attributs. `self` désigne l'objet sur lequel agit la méthode.
- On accède aux attributs et aux méthodes par la notation pointée : `order.add_intervention(90)`.
- L'interface est ce que l'on appelle. L'implémentation reste à l'intérieur et peut changer.
- Une méthode qui vérifie avant d'agir garde l'invariant :
  - $\boldsymbol{T \leq B}$
- `==` compare les valeurs si la classe définit `__eq__`. `is` compare les identités.
- Une donnée propre à un objet se crée dans `__init__`, jamais dans le corps de la classe.
- Image mentale : la classe est le moule, l'objet est la pièce, l'interface est le tableau de commande.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Définir un type d'objet | `class WorkOrder:` | Règle 1 |
| Donner les valeurs de départ | `def __init__(self, …):` | Règle 1 |
| Agir sur un objet | méthode, `order.add_intervention(90)` | Règle 2 |
| Protéger une donnée | attribut `_total_minutes`, `@property` | Règle 3 |
| Refuser une opération | vérifier, puis lever une exception | Règle 3, exercice 5 |
| Afficher un objet, comparer par valeur | `__repr__`, `__eq__` | Règle 4 |
| Donner une liste à chaque objet | `self.alarms = []` dans `__init__` | Exercice 4 |
| Changer l'intérieur sans changer les appels | garder la même interface | Exercice 6 |
| Prouver qu'un invariant reste vrai | récurrence sur les appels | Règle 3, exercice 7 |
| Écrire une valeur figée (après le bac) | `@dataclass(frozen=True)` | Pour aller plus loin |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Vocabulaire de la programmation objet*, Éduscol, terminale, 2021](https://eduscol.education.fr/document/7319/download) : mots à connaître et place de l'encapsulation au lycée.
- [James Riely, notes de cours sur les invariants de classe, université DePaul, d'après Cay Horstmann](https://fpl.cs.depaul.edu/jriely/450/notes/notes-horstmann-03-052.html) : preuve « L'invariant du budget ».
- [Emmanuel Franck, *Cours de Python*, université de Strasbourg, 2021](https://irma.math.unistra.fr/~franck/cours/Pythonl2/cours2_2021_slides.pdf) : état, comportement et identité d'un objet.

## Vidéos et liens

- [Vidéo — SimpleTech par Sergio : les classes, introduction](https://youtu.be/KwglfT76iv8)
- [Vidéo — PhysAlgo : classes et objets en Python](https://youtu.be/44QD7mUFLJQ)
- [Programme de numérique et sciences informatiques de terminale générale (ministère de l'Éducation nationale)](https://eduscol.education.gouv.fr/sites/default/files/document/spe247annexe1158933pdf-89502.pdf)
- [Patrick Fuchs et Pierre Poulain, *Cours de Python*, Université Paris Cité, chapitre 23 : avoir la classe avec les objets](https://python.sdv.u-paris.fr/23_avoir_la_classe_avec_les_objets/)
- [Documentation Python : tutoriel, chapitre 9 « Classes »](https://docs.python.org/fr/3/tutorial/classes.html)
- [Documentation Python : les listes et leur coût comme file d'attente](https://docs.python.org/fr/3/tutorial/datastructures.html)
- [Documentation Python : modèle de données et méthodes spéciales](https://docs.python.org/fr/3/reference/datamodel.html)
- [PEP 557, *Data Classes* (Eric V. Smith, 2017)](https://peps.python.org/pep-0557/)
- [Martin Fowler, *Value Object* (2016)](https://martinfowler.com/bliki/ValueObject.html)
