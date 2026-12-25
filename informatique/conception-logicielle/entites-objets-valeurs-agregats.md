---
id: Timmy-INF-CLO-EOBJ-001
titre: Entités, objets-valeurs et agrégats
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, ddd, entite, objet-valeur, agregat, invariant, evenement-de-domaine, fabrique]
metiers: [Automatisme, Développement avec l'IA]
ordre: 2
resume: Votre meilleur ami change de coiffure ; il reste votre ami. Un billet de 10 €, lui, vaut n'importe quel autre billet de 10 €. Un logiciel doit faire la même différence. Ce cours apprend à reconnaître ces deux sortes d'objets, puis à les regrouper derrière une seule porte qui fait respecter les règles.
---

> **Fil rouge Conception logicielle** · **Vient de** : [langage omniprésent et contextes délimités](ddd-langage-et-contextes.md), [les objets en Python](../python/poo.md) · **Sert à** : [les tests d'abord](tests-d-abord.md), [architecture hexagonale](architecture-hexagonale.md), [patrons de conception](../design-patterns/design-patterns.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète », apprentissage critique « AC21.03 : Adopter de bonnes pratiques de conception et de programmation » ; ressources R4.01 « Architecture logicielle » et R3.04 « Qualité de développement » ; référentiel du métier : Eric Evans (2003) et Vaughn Vernon (2013)

**À la fin de ce cours, vous saurez :**

- reconnaître une entité et un objet-valeur (exercice 1) ;
- écrire un objet-valeur sûr (exercices 2 et 3) ;
- faire respecter une règle par la racine d'un agrégat (exercice 4) ;
- choisir la taille d'un agrégat (exercice 5) ;
- annoncer un fait par un événement, et fermer un agrégat (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : un bon de travail qui déborde

Une petite et moyenne entreprise (PME) d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le [cours précédent](ddd-langage-et-contextes.md) a fixé son vocabulaire avec le chef d'atelier. Dans le contexte Maintenance, un **bon de travail** regroupe les interventions faites sur une machine.

Le bon `WO-2026-014` porte sur la presse `PRESSE-03`. Son budget est de 480 min, une journée de 8 h. Trois interventions de 90, 150 et 120 min y sont déjà notées.

Un technicien veut ajouter 180 min. Dans un programme mal construit, n'importe quelle partie du code peut ajouter la ligne. Le bon dépasse alors son budget sans que personne ne le voie.

La conception pilotée par le domaine, Domain-Driven Design (DDD), donne trois briques pour l'empêcher : l'**entité**, l'**objet-valeur** et l'**agrégat**. Elles viennent du livre d'Eric Evans (2003).

::: facile
Une boîte a 1 seule ouverture, avec 1 gardien.
Le gardien vérifie tout ce qui entre.
Ce cours apprend à construire cette boîte.
:::

## Entité : un objet suivi par son identité

La technicienne Alice Martin porte le badge `T-07`. Si elle change de nom, elle reste la même personne pour l'atelier. Ce qui la désigne, c'est son badge, pas ses attributs.

Une **entité** est un objet du domaine défini par son **identité** : un identifiant qui ne change pas pendant toute sa vie. Deux entités sont égales si, et seulement si, elles ont le même identifiant.

Ses autres attributs peuvent changer. Le bon de travail est une entité : son identifiant `WO-2026-014` reste le même quand on y ajoute une intervention.

::: facile
Votre chat grandit : c'est toujours votre chat.
On le reconnaît à sa puce, pas à son poids.
:::

## Objet-valeur : un objet défini par ce qu'il vaut

Une durée de 90 min n'a pas d'identité. Deux durées de 90 min sont interchangeables, comme deux billets de 10 €. On ne « modifie » pas une durée : on en calcule une autre.

Un **objet-valeur** est un objet du domaine défini par ses seuls attributs. Il a deux propriétés :

- **Égalité par valeur.** Deux objets-valeurs sont égaux quand tous leurs attributs sont égaux.
- **Immuabilité.** Une fois créé, il ne change plus ; toute opération renvoie un nouvel objet.

Dans la GMAO, la durée s'écrit `Duration`, en minutes entières. Elle refuse une valeur négative et sait s'additionner.

![À gauche, deux badges T-07 et T-12 portent le même nom : deux personnes ; à droite, deux billets de 10 euros : la même valeur](img/eva-egalite.svg)

**Sur le schéma.**

- **À gauche, l'entité.** Le nom est le même, le badge diffère : ce sont deux personnes.
- **À droite, l'objet-valeur.** Les billets sont interchangeables : seule la valeur compte.
- **Interprétation.** La question à poser : « si j'échange les deux, le métier voit-il une différence ? »

::: facile
2 billets de 10 € valent pareil.
On prend l'un ou l'autre.
Pour changer de valeur, on prend un autre billet.
:::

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

::: facile
L'**agrégat** est la boîte.
La **racine** est le gardien à l'entrée.
L'**invariant** est la règle qu'il fait respecter.
:::

## Événement de domaine et fabrique

Quand le bon est clos, le magasin doit le savoir pour sortir les pièces facturées. Le bon ne connaît pas le magasin : il annonce seulement ce qui s'est passé.

Un **événement de domaine** est un objet-valeur qui enregistre un fait du métier, déjà accompli. Son nom est au participe passé : `WorkOrderClosed`, « bon de travail clos ».

Créer un bon suit aussi des règles : un identifiant bien formé, un budget positif, aucune intervention au départ. Une **fabrique** est l'objet ou la fonction qui crée un agrégat complet et valide en une seule opération.

> **À retenir** : l'entité a une identité, l'objet-valeur a une valeur, l'agrégat a une porte. L'événement raconte ce qui s'est passé ; la fabrique garantit un bon départ.

::: facile
La cloche sonne : le cours est fini. C'est un **événement**.
Chacun réagit comme il veut.
La **fabrique** donne un objet complet dès le début.
:::

# Les règles et les outils

## Règle 1 : comparer une entité par son identifiant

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

**Pourquoi un seul identifiant ?** Une égalité doit rester logique : si le bon A est le bon B, et si B est C, alors A est C. Comparer un identifiant le garantit toujours.

::: demonstration Comparer les identifiants donne une vraie égalité

**Données.** Une fonction $f$ donne à chaque entité son identifiant. On dit que $a$ et $b$ sont la même entité, noté $a \sim b$, quand $f(a) = f(b)$.

**On cherche.** Une preuve que cette comparaison a les trois propriétés d'une égalité : réflexive, symétrique, transitive.

**Raisonnement.** Démonstration directe : chaque propriété se ramène à l'égalité ordinaire des identifiants.

:::: calcul Les trois propriétés
- [3] On remplace chaque $\sim$ par sa définition, une égalité entre deux identifiants. Cette égalité ordinaire a déjà les trois propriétés.
- [4] **Réflexive.** Pour toute entité $a$, on a $f(a) = f(a)$, donc $a \sim a$.
- [4] **Symétrique.** Si $f(a) = f(b)$, alors $f(b) = f(a)$, donc $b \sim a$.
- [4] **Transitive.** Si $f(a) = f(b)$ et $f(b) = f(c)$, alors $f(a) = f(c)$, donc $a \sim c$.
- [1] La comparaison des identifiants est donc une relation d'équivalence :

  $$a \sim b \text{ équivaut à } f(a) = f(b)$$

::::

**Conclusion.** L'égalité par identifiant range les objets en groupes sans mélange, un groupe par identifiant (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 446](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : relation définie par une fonction.

:::

::: facile
Même badge : même personne.
Autre badge : autre personne, même avec le même nom.
:::

## Règle 2 : figer un objet-valeur et le valider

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

::: facile
On vérifie la valeur au moment de la créer.
Ensuite, elle est gravée.
Pour une autre valeur, on crée un autre objet.
:::

## Règle 3 : passer par la racine de l'agrégat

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

![L'agrégat vu comme une pièce : la demande passe par la porte add_intervention, qui contrôle T + d ≤ B ; l'accès direct à la liste est barré](img/eva-porte.svg)

**Sur le schéma.**

- **Flèche verte.** La demande passe par la racine, qui contrôle le budget.
- **Flèche rouge.** L'accès direct à la liste est fermé : la racine ne prête qu'une copie.
- **Interprétation.** Une seule porte à surveiller suffit pour garantir la règle.

::: demonstration Un invariant gardé à chaque porte est toujours vrai

**Données.** Un agrégat dont une règle $R$ est vraie à la création. Chaque méthode qui part d'un état où $R$ est vraie laisse un état où $R$ est vraie. Aucun code extérieur ne modifie l'intérieur.

**On cherche.** Une preuve que $R$ est vraie après toute suite d'appels.

**Raisonnement.** Démonstration par récurrence sur le nombre $k$ d'appels de méthodes.

:::: calcul De la création à l'appel suivant
- [4] Après $0$ appel, l'agrégat $A_0$ sort de sa création : $R$ est vraie.
- [3] Supposons $R$ vraie pour l'agrégat $A_k$, après $k$ appels.
- [4] L'intérieur ne change que par une méthode. L'agrégat $A_{k+1}$ vient donc d'un appel depuis $A_k$, et cet appel conserve $R$.
- [1] De proche en proche, pour tout entier $k \geq 0$ :

  $$R \text{ est vraie pour } A_k$$

::::

**Conclusion.** Trois contrôles suffisent : la création, chaque méthode, et l'absence de fuite (sans unité).

**Source.** [*Abstraction Functions & Rep Invariants*, cours *Software Construction*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/11-abstraction-functions-rep-invariants/) : l'invariant est contrôlé à la création et à chaque modification, et l'intérieur reste caché.

:::

Appliquée au bon, la règle $R$ s'écrit $T \leq B$. Elle est vraie au départ, car $T = 0$, et `add_intervention` la vérifie avant d'ajouter.

::: facile
On demande au gardien.
Il calcule d'abord, il accepte ensuite.
S'il refuse, rien ne change.
:::

## Règle 4 : enregistrer les événements de domaine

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

::: facile
Le bon annonce : « je suis clos ».
Le magasin écoute et réagit.
Le bon ignore qui l'écoute.
:::

## Règle 5 : créer un agrégat par une fabrique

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

::: facile
On sort de l'usine avec 4 roues et 1 moteur.
Un objet incomplet reste à l'usine.
:::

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

**Étape 1, ouvrir le bon.** La fabrique crée `WO-2026-014` pour `PRESSE-03`, avec un budget $B = 480$ min et aucune intervention.

**Étape 2, noter les interventions.** Le service d'application `RecordIntervention` demande à la racine d'ajouter 90, puis 150, puis 120 min. Chaque ajout respecte l'invariant :

$$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \leq 480$$

**Étape 3, refuser le dépassement.** Un technicien demande 180 min. La racine calcule le nouveau total :

$$T + d_4 = 360 + 180 = 540 > 480$$

Elle refuse l'ajout, et le bon reste à 360 min.

**Étape 4, clore le bon.** Le chef d'atelier clôt le bon le 7 décembre 2026. La racine enregistre l'événement `WorkOrderClosed`, avec un total de 360 min.

**Étape 5, refuser l'ajout tardif.** Un ajout de 30 min arrive après la clôture. Le bon est clos, donc l'ajout est refusé, même si $T + d_5 = 360 + 30 = 390 \leq 480$.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$, $d_4 = 180$ min, puis $d_5 = 30$ min après clôture.
- **Méthode.** On cumule les ajouts acceptés, puis on teste la quatrième demande :

  $$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \text{ min}$$

  $$T + d_4 = 360 + 180 = 540 > 480$$

- **Résultat.** Total final $T = 360$ min, reste $B - T = 480 - 360 = 120$ min, un seul événement publié.
- **Interprétation.** Deux règles différentes ont joué : le budget refuse 180 min, la clôture refuse 30 min.

Le programme de la règle 4 rejoue la clôture de cette journée. L'exercice 7 en donne une variante : la demande de 180 min y est ramenée à 120 min avant la clôture.

# Pièges classiques

> **Piège classique** : écrire un objet-valeur modifiable. **Copie fautive :** « `duration.minutes = 200` », alors que deux bons partagent cette durée. **Diagnostic :** le second bon change aussi, sans que sa racine ait rien vérifié. **Correction :** `@dataclass(frozen=True)`, puis on remplace l'objet par un autre (exercice 2).

> **Piège n°2** : prêter la liste interne. **Copie fautive :** « `return self._interventions` ». **Diagnostic :** un appel à `append` ajoute 180 min sans contrôle ; le total passe à 540 min pour un budget de 480. **Correction :** la racine rend un `tuple`, et toute modification passe par une de ses méthodes.

> **Piège n°3** : faire un agrégat trop gros. **Copie fautive :** « la machine contient tous ses bons et toutes ses pièces. » **Diagnostic :** deux techniciens qui notent des bons différents se gênent. **Correction :** un agrégat contient ce qu'une règle oblige à modifier ensemble. Il cite les autres par leur identifiant, `"PRESSE-03"` (exercice 5).

> **Piège n°4** : comparer deux entités champ par champ. **Copie fautive :** « `@dataclass class Technician` », sans `eq=False`. **Diagnostic :** Alice change de nom ; comparée à son ancienne fiche, elle devient une inconnue. **Correction :** `__eq__` compare le badge, et lui seul.

> **Piège n°5** : traiter deux fois le même événement. **Copie fautive :** « à chaque message reçu, on retire les pièces du stock. » **Diagnostic :** un message peut arriver en double ; le stock baisse deux fois. **Correction :** on retient les numéros déjà traités (exercice 6).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Entité ou objet-valeur ?

**Difficulté : 1/5**

**Énoncé.** Classez ces six notions : entité ou objet-valeur ?

1. Une durée de 90 min.
2. La technicienne Alice Martin, badge `T-07`.
3. La machine `PRESSE-03`, suivie depuis son achat.
4. Une quantité de 12 joints.
5. La couleur d'une peinture, « rouge 3020 ».
6. Un compte bancaire.

**Solution**

On pose la question : si je l'échange contre un exemplaire identique, le métier voit-il une différence ?

| Notion | Réponse | Classe |
|---|---|---|
| durée de 90 min | non | objet-valeur |
| Alice Martin, `T-07` | oui, on suit cette personne | entité |
| `PRESSE-03` | oui, elle a son histoire | entité |
| 12 joints | non | objet-valeur |
| rouge 3020 | non | objet-valeur |
| compte bancaire | oui, même avec le même solde | entité |

## Exercice 2 — La durée partagée

**Difficulté : 2/5**

**Énoncé.** Deux bons ont chacun un budget de 480 min. Le bon A contient 200 et 120 min ; le bon B contient 300 et 120 min. Un développeur range dans les deux bons **le même objet** `Duration(120)`, qui est modifiable. Il corrige ensuite le bon A : `shared.minutes = 200`.

1. Calculez les totaux des deux bons avant la correction.
2. Calculez-les après. Quel bon dépasse son budget ? Quelle racine a vérifié ?
3. Proposez une correction.

**Solution**

:::: calcul Totaux avant et après
- [3] Notons $a$ et $b$ les durées propres à chaque bon, $s$ la durée partagée :

  $$T_A = a + s \qquad T_B = b + s$$

- [2] Avant, $s = 120$ min : $T_A = 200 + 120 = 320$ min et $T_B = 300 + 120 = 420$ min.
- [4] La correction change $s$ pour les **deux** bons, puisque c'est le même objet.
- [2] Après, $s = 200$ min : $T_A = 200 + 200 = 400$ min.
- [1] Et pour le bon B, que personne ne voulait changer :

  $$T_B = 300 + 200 = 500 \text{ min} > 480 \text{ min}$$

::::

![Avant et après la correction : la durée partagée passe de 120 à 200 min, le bon A passe à 400 min, le bon B à 500 min et dépasse 480](img/eva-partage.svg)

**Sur le graphe.**

- **Partie violette.** La durée partagée : elle grandit dans les deux barres à la fois.
- **Ligne orange.** Le budget de 480 min, franchi par le bon B.
- **Interprétation.** Aucune racine n'a été appelée : aucune n'a pu refuser.

**La correction.** On fige `Duration` avec `frozen=True`. L'affectation lève une erreur. Le bon A doit alors remplacer sa durée par une nouvelle, en passant par sa racine.

```python run
from dataclasses import FrozenInstanceError, dataclass


@dataclass
class MutableDuration:
    minutes: int


@dataclass(frozen=True)
class Duration:
    minutes: int


def totals(kind):
    shared = kind(120)
    order_a = [kind(200), shared]
    order_b = [kind(300), shared]
    try:
        shared.minutes = 200
    except FrozenInstanceError:
        order_a[1] = kind(200)           # replace, do not modify
    return [sum(d.minutes for d in order) for order in (order_a, order_b)]


for kind in (MutableDuration, Duration):
    total_a, total_b = totals(kind)
    print(f"{kind.__name__} : A = {total_a} min, B = {total_b} min")
```

## Exercice 3 — Un prix juste au centime

**Difficulté : 2/5**

**Énoncé.** Le magasin veut un objet-valeur `Money`, avec un montant et une devise.

1. En Python, `0.10 + 0.20 == 0.30` est faux. Pourquoi est-ce gênant pour une facture ? Que stocker à la place ?
2. Que doit faire l'addition de 5 € et de 5 $ ?
3. Calculez le prix de 3 joints à 19,90 € l'un, en centimes, puis en euros.

**Solution**

1. **Des nombres entiers.** Un nombre à virgule est arrondi en mémoire. Les petits écarts s'ajoutent d'une ligne à l'autre. On stocke donc un nombre entier de centimes.
2. **Un refus.** Ajouter deux devises n'a pas de sens sans taux de change. `Money` lève une erreur.
3. **Le prix.** On multiplie des centimes entiers.

:::: calcul Prix de plusieurs pièces
- [3] Avec un prix unitaire $p$ en centimes et une quantité $q$ :

  $$P = p\,q$$

- [2] Ici, $p = 1\,990$ centimes et $q = 3$ :

  $$P = 1\,990 \times 3 = 5\,970 \text{ centimes}$$

- [4] Un euro vaut 100 centimes : on divise par 100, seulement pour l'affichage.
- [1] Résultat :

  $$P = 59{,}70 \text{ €}$$

::::

```python run
from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    """Value object: a whole number of cents in one currency."""

    cents: int
    currency: str = "€"

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError("devises différentes")
        return Money(self.cents + other.cents, self.currency)

    def __mul__(self, quantity):
        return Money(self.cents * quantity, self.currency)

    def __str__(self):
        return f"{self.cents // 100},{self.cents % 100:02d} {self.currency}"


print("0,10 + 0,20 = 0,30 avec float :",
      "vrai" if 0.10 + 0.20 == 0.30 else "faux")
print("Avec Money :",
      "vrai" if Money(10) + Money(20) == Money(30) else "faux")
print("3 joints :", Money(1990) * 3)
try:
    Money(500) + Money(500, "$")
except ValueError as error:
    print("5 € + 5 $ refusé :", error)
```

## Exercice 4 — L'ordre des demandes compte-t-il ?

**Difficulté : 3/5**

**Énoncé.** Un bon vide a un budget de 480 min. Quatre demandes arrivent : 90, 150, 120 et 180 min. La racine accepte une demande $d$ si $T + d \leq B$ ; sinon, elle la refuse et le total ne change pas.

1. Calculez le total final si les demandes arrivent dans l'ordre 90, 150, 120, 180.
2. Même question dans l'ordre 180, 150, 120, 90.
3. La racine doit-elle choisir le meilleur ordre ?

**Solution**

:::: calcul Deux ordres, deux totaux
- [3] Après chaque demande, le total devient :

  $$T' = T + d \text{ si } T + d \leq B, \text{ sinon } T' = T$$

- [2] Premier ordre : 90, puis 240, puis 360 min. La demande de 180 min donnerait $540 > 480$ : refus.
- [2] Second ordre : 180, puis 330, puis 450 min. La demande de 90 min donnerait $540 > 480$ : refus.
- [4] L'invariant est vrai dans les deux cas ; seul le total change.
- [1] Résultat :

  $$T_1 = 360 \text{ min} \qquad T_2 = 450 \text{ min}$$

::::

![Deux courbes en escalier du total sous le budget de 480 min : l'ordre croissant s'arrête à 360 min, l'ordre décroissant à 450 min](img/eva-ordre.svg)

**Sur le graphe.**

- **En bleu.** L'ordre 90, 150, 120, 180 : la dernière demande est refusée à 360 min.
- **En vert.** L'ordre 180, 150, 120, 90 : la dernière est refusée à 450 min.
- **Interprétation.** Les deux escaliers restent sous le budget : l'invariant ne dépend pas de l'ordre.

**Le rôle de la racine.** Elle garantit une règle, elle ne cherche pas le meilleur total. Choisir l'ordre est le travail du planificateur, dans un autre contexte.

```python run
from itertools import permutations

BUDGET = 480
REQUESTS = (90, 150, 120, 180)


def final_total(requests):
    total = 0
    for request in requests:
        if total + request <= BUDGET:
            total += request
    return total


print("Ordre de l'énoncé :", final_total(REQUESTS), "min")
print("Ordre inverse des tailles :",
      final_total(sorted(REQUESTS, reverse=True)), "min")
every = {final_total(order) for order in permutations(REQUESTS)}
print("Totaux possibles :", sorted(every))
print("Invariant toujours vrai :",
      "oui" if max(every) <= BUDGET else "non")
```

## Exercice 5 — Un grand agrégat ou plusieurs petits ?

**Difficulté : 3/5**

**Énoncé.** Six techniciens travaillent en même temps sur une machine. Elle a trois bons ouverts, et deux techniciens notent leur temps sur chaque bon. Deux enregistrements simultanés du même agrégat se gênent : l'un des deux est à refaire.

- **Choix 1.** Un seul agrégat, la machine, contient les trois bons.
- **Choix 2.** Chaque bon est un agrégat, qui cite la machine par son identifiant.

1. Pour chaque choix, combien de paires de techniciens peuvent se gêner ?
2. Une règle dit : « le total d'un bon ne dépasse pas son budget ». Le choix 2 permet-il de la garantir ?
3. Quelle nouvelle règle obligerait à revoir ce choix ?

**Solution**

:::: calcul Paires qui se gênent
- [3] Parmi $k$ personnes, le nombre de paires est :

  $$N = \frac{k\,(k-1)}{2}$$

- [4] Chacune des $k$ personnes forme une paire avec les $k-1$ autres ; on divise par 2, car chaque paire est comptée deux fois.
- [2] Choix 1 : les six partagent le même agrégat, donc $N_1 = 6 \times 5 / 2 = 15$ paires.
- [2] Choix 2 : deux personnes par bon, donc $2 \times 1 / 2 = 1$ paire par bon.
- [1] Résultat, pour trois bons :

  $$N_2 = 3 \times 1 = 3 \text{ paires au lieu de } 15$$

::::

**La règle du budget.** Oui : elle ne regarde qu'un seul bon. La racine de ce bon suffit.

**Une règle qui changerait tout.** « Le total de **tous** les bons d'une machine ne dépasse pas 960 min par jour. » Cette règle porte sur plusieurs bons. Il faut alors un objet qui les voit ensemble, ou accepter de la vérifier un peu plus tard, par un événement.

```python run
from itertools import combinations

TEAM = {"T-01": "WO-1", "T-02": "WO-1", "T-03": "WO-2",
        "T-04": "WO-2", "T-05": "WO-3", "T-06": "WO-3"}


def conflicts(aggregate_of):
    """Pairs of technicians who would save the same aggregate."""
    return sum(aggregate_of(a) == aggregate_of(b)
               for a, b in combinations(TEAM, 2))


print("Agrégat machine :", conflicts(lambda badge: "PRESSE-03"), "paires")
print("Agrégat bon :", conflicts(lambda badge: TEAM[badge]), "paires")
```

## Exercice 6 — L'événement reçu deux fois

**Difficulté : 4/5**

**Énoncé.** À la clôture d'un bon, le magasin reçoit un événement et retire du stock les joints utilisés. Le stock est de 40 joints ; le bon en a utilisé 12. À cause d'une panne de réseau, le même événement arrive deux fois.

1. Quel stock le magasin affiche-t-il s'il traite chaque message reçu ?
2. Quel est le bon stock ?
3. Un traitement est **idempotent** si le faire deux fois donne le même résultat que le faire une fois : $f(f(x)) = f(x)$. Le retrait $f(S) = S - q$ l'est-il ?
4. Proposez un traitement idempotent.

**Solution**

:::: calcul Stock après deux messages
- [3] Traiter deux fois le retrait donne :

  $$f(f(S)) = (S - q) - q = S - 2\,q$$

- [2] Avec $S = 40$ et $q = 12$ : $40 - 24 = 16$ joints affichés.
- [2] Le bon stock est $f(S) = 40 - 12 = 28$ joints.
- [4] On a $f(f(S)) = f(S)$ seulement si $S - 2q = S - q$, c'est-à-dire $q = 0$.
- [1] Pour toute quantité non nulle :

  $$f(f(S)) \neq f(S)$$

::::

**Un traitement idempotent.** Chaque événement porte un numéro unique. Le magasin garde la liste des numéros déjà traités. Il ignore un numéro connu.

![Stock après chaque message : sans numéro, il passe de 40 à 28 puis 16 ; avec le numéro retenu, il reste à 28](img/eva-evenement.svg)

**Sur le graphe.**

- **En rouge.** Le second message retire encore 12 joints, à tort.
- **En vert.** Le second message est reconnu ; le stock ne bouge plus.
- **Interprétation.** L'événement est un fait passé : l'entendre deux fois ne le fait pas arriver deux fois.

```python run
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkOrderClosed:
    event_id: str
    seals_used: int


class Store:
    def __init__(self, stock, remember):
        self.stock = stock
        self.remember = remember
        self._seen = set()

    def handle(self, event):
        if self.remember and event.event_id in self._seen:
            return
        self._seen.add(event.event_id)
        self.stock -= event.seals_used


event = WorkOrderClosed("EVT-001", 12)
for remember in (False, True):
    store = Store(40, remember)
    levels = []
    for message in (event, event):
        store.handle(message)
        levels.append(store.stock)
    label = "avec numéro retenu" if remember else "sans contrôle"
    print(f"{label} : stock {levels[0]}, puis {levels[1]}")
```

## Exercice 7 — Clore le bon de la presse (exercice pivot : invariant et clôture)

**Difficulté : 5/5**

**Énoncé.** Le bon `WO-2026-014` de `PRESSE-03` en est à 360 min sur 480 min. En fin de journée, trois choses arrivent :

- un technicien demande 180 min, puis ramène sa demande à 120 min ;
- le chef d'atelier clôt le bon le 7 décembre 2026 ;
- une intervention de 30 min arrive après la clôture.

**Rappel.** La [machine à états du bon](../uml/uml-diagrammes-comportement.md) ne contient aucune flèche qui parte de « Clos ».

1. Dites si chaque demande est acceptée, et donnez le total.
2. Donnez le contenu de l'événement `WorkOrderClosed`.
3. Démontrez qu'aucune intervention ne peut être ajoutée après la clôture.
4. Le chef veut pouvoir « rouvrir » un bon. Quelle hypothèse de la preuve devient fausse ? Que décider avec lui ?

**Solution**

1. **Les demandes.** La racine teste d'abord l'état, puis le budget.

| Demande | Vérification | Réponse | Total |
|---|---|---|---|
| 180 min | $360 + 180 = 540 > 480$ | refusée, budget | 360 min |
| 120 min | $360 + 120 = 480 \leq 480$ | acceptée | 480 min |
| 30 min | bon clos | refusée, clôture | 480 min |

2. **L'événement.** Bon `WO-2026-014`, total 480 min, clos le 7 décembre 2026.
3. **La preuve.** On suppose qu'un ajout a eu lieu, et on cherche une contradiction.

::: demonstration

**Données.** Un bon clos, de total $T_c$. La racine est la seule porte. `add_intervention` teste l'état avant tout ; aucune méthode ne rouvre un bon.

**On cherche.** Une preuve que le total reste $T_c$.

**Raisonnement.** Démonstration par l'absurde : supposons qu'une durée $d > 0$ soit ajoutée après la clôture.

:::: calcul Contradiction sur l'état du bon
- [3] Le total est devenu $T_c + d$. Seule `add_intervention` peut le changer : elle a donc été exécutée jusqu'au bout.
- [4] Or elle s'arrête par une erreur si le bon est clos. Le bon était donc ouvert à cet instant.
- [4] Le bon a été clos avant, et aucune méthode ne le rouvre : il était clos à cet instant.
- [1] Le bon serait à la fois ouvert et clos : c'est impossible. La supposition est fausse, donc le total reste :

  $$T = T_c$$

::::

**Conclusion.** Après la clôture, le total, en min, ne change plus.

:::

4. **Rouvrir un bon.** L'hypothèse « aucune méthode ne rouvre un bon » devient fausse, et la preuve avec elle. Il faut décider qui peut rouvrir, jusqu'à quand, et que faire de l'événement déjà envoyé. On ne l'efface pas : on en publie un autre, `WorkOrderReopened`.

```python run
from dataclasses import dataclass
from datetime import date

BUDGET_MINUTES = 480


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
        self._events.append(
            WorkOrderClosed(self.order_id, self.total_minutes, closed_on))

    def pull_events(self):
        events, self._events = tuple(self._events), []
        return events


def record(order, minutes):
    try:
        order.add_intervention(minutes)
        print(f"{minutes} min accepté, total {order.total_minutes} min")
    except ValueError as error:
        print(f"{minutes} min refusé : {error}")


order = WorkOrder("WO-2026-014", BUDGET_MINUTES, 360)
record(order, 180)
record(order, 120)
order.close(date(2026, 12, 7))
for event in order.pull_events():
    print(f"Événement : {event.order_id}, {event.total_minutes} min, "
          f"{event.closed_on:%d/%m/%Y}")
record(order, 30)
print("Événements restants :", len(order.pull_events()))
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min, total $T = 360$ min, trois demandes et une clôture.
- **Méthode.** On teste l'état, puis le budget : $T + d = 360 + 120 = 480 \leq 480$.
- **Résultat.** Le bon se clôt à $T = 480$ min, avec un seul événement.
- **Interprétation.** Même ouvert, le bon refuserait les 30 min, faute de budget. La racine donne pourtant le motif le plus utile : « bon clos ».

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une adresse postale imprimée sur un colis : entité ou objet-valeur ? Et le colis ?
2. Pourquoi un objet-valeur ne doit-il jamais changer ?
3. Une commande interdit plus de 10 articles. Où écrire ce contrôle ?
4. `CloseOrder` ou `OrderClosed` : lequel est un événement de domaine ?
5. Un panier vide a un budget de 100 €. On demande, dans l'ordre, 60, 50 et 40 €.
   - **Question a.** Quel est le total final ?
   - **Question b.** Quelle demande est refusée ?

**Solution**

1. **L'adresse est un objet-valeur, le colis est une entité.** On suit le colis par son numéro. À revoir : [Objet-valeur](#objet-valeur-un-objet-defini-par-ce-qu-il-vaut).
2. **Il peut être partagé.** Le changer pour l'un le changerait pour tous. À revoir : [Figer et valider](#regle-2-figer-un-objet-valeur-et-le-valider).
3. **Dans la racine `Order`, avant l'ajout.** À revoir : [Passer par la racine](#regle-3-passer-par-la-racine-de-l-agregat).
4. **`OrderClosed`.** Le participe passé dit un fait accompli ; `CloseOrder` est un ordre. À revoir : [Enregistrer les événements](#regle-4-enregistrer-les-evenements-de-domaine).
5. **On teste avant d'ajouter.** À revoir : l'exercice 4.
   - **Réponse a.** 60, puis 60, puis 100 €.
   - **Réponse b.** Celle de 50 €, car $60 + 50 = 110 > 100$.

## L'essentiel

- Une entité a une identité qui dure ; son égalité compare l'identifiant seul.
- Un objet-valeur se compare par ses attributs, se valide à sa création et ne change jamais : `@dataclass(frozen=True)`.
- Un agrégat se modifie comme un tout, par sa racine ; elle vérifie l'invariant avant d'agir :
  - $\boldsymbol{T + d \leq B}$
- Un invariant vrai à la création et gardé par chaque méthode reste toujours vrai, si rien ne fuit.
- Un événement de domaine nomme un fait accompli : `WorkOrderClosed`. On sait le reconnaître s'il arrive deux fois.
- Une fabrique crée un agrégat complet et valide en une opération.
- Un agrégat reste petit et cite les autres par leur identifiant.
- Image mentale : une pièce avec une seule porte, et un gardien qui calcule avant d'ouvrir.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Suivre un objet dans le temps | entité, `__eq__` sur l'identifiant | Règle 1, exercice 1 |
| Représenter une mesure, un prix | objet-valeur, `@dataclass(frozen=True)` | Règle 2, exercice 3 |
| Refuser une valeur absurde | contrôle dans `__post_init__` | Règle 2 |
| Garder une règle du métier vraie | $T + d \leq B$, vérifié par la racine | Règle 3, exercice 4 |
| Empêcher une modification de côté | liste privée, copie en `tuple` | Règle 3, piège n°2 |
| Choisir la taille d'un agrégat | ce qu'une règle oblige à changer ensemble | Exercice 5 |
| Prévenir un autre contexte | événement de domaine, avec un numéro | Règle 4, exercice 6 |
| Créer un objet complet | fabrique | Règle 5 |
| Prouver qu'un bon clos ne bouge plus | démonstration par l'absurde | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 446 pour l'égalité par identifiant.
- [*Abstraction Functions & Rep Invariants*, cours *Software Construction*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/11-abstraction-functions-rep-invariants/) : l'invariant et ses portes.
- [*Equality*, cours *Software Construction*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/15-equality/) : égalité des objets figés et des objets modifiables.
- [Eric Evans, *DDD Reference*, résumé gratuit des motifs du livre (Domain Language)](https://www.domainlanguage.com/ddd/reference/)

## Vidéos et liens

- [Vidéo — Zerofiltre tech : qu'est-ce que le Domain-Driven Design ?](https://youtu.be/zvyED3wfxfs)
- [Vidéo — Drawing Boxes : les briques du modèle, en anglais](https://youtu.be/xFl-QQZJFTA)
- [Vaughn Vernon, *Implementing Domain-Driven Design* (InformIT)](https://www.informit.com/store/implementing-domain-driven-design-9780321834577)
- [Vaughn Vernon, *Effective Aggregate Design*, trois articles sur la taille des agrégats](https://www.dddcommunity.org/library/vernon_2011/)
- [Martin Fowler, *DDD Aggregate*](https://martinfowler.com/bliki/DDD_Aggregate.html)
- [Martin Fowler, *Value Object*](https://martinfowler.com/bliki/ValueObject.html)
- [Martin Fowler, *Domain Event*](https://martinfowler.com/eaaDev/DomainEvent.html)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
