---
id: Timmy-INF-DPA-DPAT-001
titre: "Patrons de conception : les patrons comportementaux"
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, ddd, design-patterns, gof, strategie, observateur, commande, etat, chaine-de-responsabilite]
metiers: [Automatisme, Développement avec l'IA]
ordre: 3
resume: Dans une bonne équipe, chacun sait quoi faire, à qui passer la main et qui prévenir. Les objets d'un programme s'organisent de la même façon. Ce cours présente dix manières connues de répartir le travail entre eux, du bouton « annuler » à la liste d'abonnés, et montre les erreurs que l'on fait en les employant trop.
---

> **Fil rouge Patrons de conception** · **Vient de** : [patrons de création](design-patterns.md), [patrons structurels](design-patterns-structurels.md), [héritage et polymorphisme](../python/poo-heritage-polymorphisme.md) · **Sert à** : [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), [les tests d'abord](../conception-logicielle/tests-d-abord.md), [diagrammes de comportement](../uml/uml-diagrammes-comportement.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète », apprentissage critique « AC21.03 : Adopter de bonnes pratiques de conception et de programmation » ; ressources R3.04 « Qualité de développement » et R4.01 « Architecture logicielle » ; référentiel du métier : Gamma, Helm, Johnson et Vlissides (1994)

**À la fin de ce cours, vous saurez :**

- reconnaître un patron comportemental, et changer d'algorithme sans changer le reste (exercices 1 et 2) ;
- rendre une demande annulable (exercice 3) ;
- faire circuler une demande ou des messages sans que rien ne se perde (exercices 4 et 5) ;
- mesurer l'effet d'un abonné oublié (exercice 6) ;
- traduire un diagramme d'états en code, et prouver ce qu'il garantit (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : un bon de travail qui réagit

Dans la GMAO (gestion de maintenance assistée par ordinateur) de l'atelier, le bon de travail `WO-2026-014` de la presse `PRESSE-03` ne fait pas que stocker des durées. Il réagit à ce qui lui arrive.

- **Il change de règle.** La maintenance préventive se déclenche au calendrier ou à l'usage, selon la machine.
- **Il prévient.** Quand il est clos, le magasin doit sortir les pièces détachées `SparePart`.
- **Il se souvient.** Le chef d'atelier veut pouvoir annuler sa dernière saisie.
- **Il change de comportement.** Ouvert, il accepte une intervention ; clos, il la refuse.

Écrire tout cela avec des `if` dans la classe `WorkOrder` la rend vite illisible. Chaque nouvelle règle oblige à rouvrir la même méthode.

::: facile
1 seul objet fait tout : il devient trop gros.
On répartit le travail, comme dans une équipe.
:::

## Un patron comportemental

Un **patron de conception** (*design pattern*) est une solution éprouvée à un problème de conception qui revient souvent, décrite par un nom, un problème, une solution et ses conséquences. Le [premier cours](design-patterns.md) en a donné l'origine : le livre du « Gang of Four » (GoF), en 1994.

Un **patron comportemental** règle deux choses : quel objet fait quel travail, et comment les objets communiquent. Le GoF en décrit onze. Ce cours en présente dix sur la GMAO ; le onzième, l'Interpréteur, est seulement cité.

| Patron (GoF) | Ce qui varie ou circule | Dans la GMAO |
|---|---|---|
| Stratégie (*Strategy*) | un algorithme, choisi à l'exécution | déclencheur de maintenance préventive |
| Observateur (*Observer*) | une notification, vers des abonnés | `WorkOrderClosed` vers le magasin |
| Commande (*Command*) | une demande, devenue un objet | « ajouter 90 min », annulable |
| Mémento (*Memento*) | un état sauvegardé, sans l'exposer | instantané du bon avant une saisie |
| État (*State*) | le comportement, selon l'état | bon ouvert ou clos |
| Chaîne de responsabilité | une demande, de maillon en maillon | technicien, puis chef d'atelier |
| Médiateur (*Mediator*) | les échanges, par un objet central | le planning entre techniciens et machines |
| Patron de méthode (*Template Method*) | les étapes d'un squelette fixe | rapport d'intervention |
| Itérateur (*Iterator*) | le parcours d'une collection | parcourir les interventions d'un bon |
| Visiteur (*Visitor*) | une opération sur des types stables | coût de chaque ligne d'un bon |
| Interpréteur (*Interpreter*) | une petite grammaire évaluée | règle de déclenchement écrite en texte |

> **À retenir** : cherchez ce qui varie. L'algorithme, les destinataires, l'état, celui qui répond : à chaque variation son patron.

::: facile
Qui fait quoi ?
Qui parle à qui ?
Ces patrons répondent à ces 2 questions.
:::

## Une interface, plusieurs réponses

Presque tous ces patrons reposent sur la même idée : le **polymorphisme**. Un objet appelle une méthode d'une interface sans savoir quelle classe y répond (voir [héritage et polymorphisme](../python/poo-heritage-polymorphisme.md)).

En Python, l'interface s'écrit avec `typing.Protocol` : toute classe qui a les bonnes méthodes la respecte, sans hériter de rien. Le diagramme montre la Stratégie du déclencheur de maintenance.

```mermaid
classDiagram
    direction TB
    class MaintenancePlanner {
        +trigger
        +preventive_due(reading)
    }
    class MaintenanceTrigger {
        <<interface>>
        +is_due(reading) bool
    }
    class CalendarTrigger {
        +period_days
    }
    class UsageTrigger {
        +period_hours
    }
    MaintenancePlanner --> MaintenanceTrigger : délègue à
    MaintenanceTrigger <|.. CalendarTrigger
    MaintenanceTrigger <|.. UsageTrigger
```

**Sur le schéma.**

- **`MaintenancePlanner`.** Le planificateur garde une référence vers un déclencheur et lui délègue la décision.
- **`MaintenanceTrigger`.** L'interface : une seule méthode, `is_due`.
- **Deux réalisations.** Au calendrier ou à l'usage ; la flèche pointillée à triangle vide se lit « réalise ».
- **Interprétation.** Ajouter un déclencheur, c'est ajouter une classe : le planificateur ne change pas. C'est le principe ouvert-fermé du [premier cours](design-patterns.md) : ouvert à l'extension, fermé à la modification.

::: facile
Le planificateur pose 1 question : « c'est l'heure ? ».
Chaque déclencheur répond à sa façon.
:::

# Les règles et les outils

## Règle 1 : rendre un algorithme interchangeable

C'est le patron Stratégie. On isole l'algorithme qui varie derrière une interface, et l'objet qui s'en sert le reçoit de l'extérieur. C'est l'**injection de dépendance**.

- **Stratégie figée.** Chaque déclencheur est un objet-valeur, `@dataclass(frozen=True)`, avec sa période.
- **Mesure du jour.** `MachineReading` regroupe le nombre de jours et d'heures depuis la dernière maintenance.
- **Python.** Une simple fonction passée en paramètre suffit souvent ; la classe devient utile quand la stratégie a des réglages.

La presse a été entretenue il y a 40 jours et a tourné 420 h depuis.

**Ce que cela représente.**

- **Données.** $j = 40$ jours, $h = 420$ h ; périodes $P_j = 30$ jours et $P_h = 500$ h.
- **Méthode.** Chaque déclencheur compare sa mesure à sa période : $40 \geq 30$ et $420 < 500$.
- **Résultat.** Au calendrier, maintenance due ; à l'usage, pas encore : il reste $500 - 420 = 80$ h.
- **Interprétation.** La même presse reçoit deux réponses : c'est bien l'algorithme qui varie, pas la machine.

```python run
from dataclasses import dataclass
from typing import Protocol

CALENDAR_PERIOD_DAYS = 30
USAGE_PERIOD_HOURS = 500
DAYS_SINCE_SERVICE = 40
HOURS_SINCE_SERVICE = 420


@dataclass(frozen=True)
class MachineReading:
    """Value object: what is known about a machine today."""

    machine: str
    days_since_service: int
    hours_since_service: int


class MaintenanceTrigger(Protocol):
    label: str

    def is_due(self, reading: MachineReading) -> bool: ...


@dataclass(frozen=True)
class CalendarTrigger:
    period_days: int
    label: str = "au calendrier"

    def is_due(self, reading):
        return reading.days_since_service >= self.period_days


@dataclass(frozen=True)
class UsageTrigger:
    period_hours: int
    label: str = "à l'usage"

    def is_due(self, reading):
        return reading.hours_since_service >= self.period_hours


class MaintenancePlanner:
    def __init__(self, trigger: MaintenanceTrigger):
        self.trigger = trigger

    def preventive_due(self, reading):
        return self.trigger.is_due(reading)


press = MachineReading("PRESSE-03", DAYS_SINCE_SERVICE,
                       HOURS_SINCE_SERVICE)
for trigger in (CalendarTrigger(CALENDAR_PERIOD_DAYS),
                UsageTrigger(USAGE_PERIOD_HOURS)):
    due = MaintenancePlanner(trigger).preventive_due(press)
    print(f"{press.machine} {trigger.label} :",
          "maintenance due" if due else "pas encore")
```

::: facile
Même question, 2 façons de calculer.
On change la façon, comme on change de lame.
:::

## Règle 2 : annoncer un fait à des abonnés

Un **observateur** est un objet (ou une fonction) abonné à un sujet ; le sujet le prévient à chaque fait nouveau, sans connaître sa classe. On parle aussi de publication-abonnement.

Dans le fil rouge, le fait annoncé est l'[événement de domaine](../conception-logicielle/entites-objets-valeurs-agregats.md) `WorkOrderClosed`, que le bon enregistre. Le sujet est un **bus d'événements**, rangé dans la couche application : il transmet l'événement à chaque abonné.

- **Le domaine ignore ses abonnés.** `WorkOrder` n'importe ni le magasin ni le tableau de bord.
- **Abonnés indépendants.** On en ajoute un sans modifier ni le bon ni les autres abonnés.
- **Copie de la liste.** On parcourt une copie : un abonné peut se désabonner pendant l'envoi sans troubler la boucle.

L'exercice 7 en donne le code : un `EventBus` qui range ses abonnés par type d'événement, dans un dictionnaire de listes.

::: facile
Le bon crie : « je suis clos ! ».
Ceux qui se sont inscrits l'entendent.
:::

## Règle 3 : rendre une demande annulable

Une **commande** est un objet qui représente une demande : « ajouter 90 min au bon `WO-2026-014` ». Devenue objet, la demande se met en file, se journalise et s'annule.

Pour annuler, il faut savoir revenir en arrière. Un **mémento** est un instantané figé de l'état d'un objet. Seul l'objet qui l'a créé sait le relire : son encapsulation est respectée.

- **Commande figée.** `AddIntervention` est un objet-valeur : identifiant du bon et durée.
- **Historique.** Avant d'exécuter, il demande un mémento au bon et le garde dans une pile.
- **Annuler.** Il dépile le dernier mémento et le rend au bon, qui se restaure.

**Ce que cela représente.**

- **Données.** Trois commandes de 90, 150 et 120 min sur un bon vide.
- **Méthode.** Le total suit les commandes : $T = 90 + 150 + 120 = 360$ min, puis on annule la dernière.
- **Résultat.** Après annulation, $T = 360 - 120 = 240$ min.
- **Interprétation.** L'historique n'a jamais lu le total : il a rendu au bon son propre instantané.

```python run
from dataclasses import dataclass

REQUESTS = (90, 150, 120)


@dataclass(frozen=True)
class WorkOrderSnapshot:
    """Memento: a frozen copy of the work order state."""

    interventions: tuple


@dataclass(frozen=True)
class AddIntervention:
    """Command: a request turned into an object."""

    order_id: str
    minutes: int

    def execute(self, order):
        order.add_intervention(self.minutes)


class WorkOrder:
    def __init__(self, order_id):
        self.order_id = order_id
        self._interventions = []

    def add_intervention(self, minutes):
        self._interventions.append(minutes)

    def total(self):
        return sum(self._interventions)

    def snapshot(self):
        return WorkOrderSnapshot(tuple(self._interventions))

    def restore(self, snapshot):
        self._interventions = list(snapshot.interventions)


class CommandHistory:
    """Caretaker: stores snapshots without reading them."""

    def __init__(self):
        self._snapshots = []

    def run(self, command, order):
        self._snapshots.append(order.snapshot())
        command.execute(order)

    def undo(self, order):
        order.restore(self._snapshots.pop())


order = WorkOrder("WO-2026-014")
history = CommandHistory()
for minutes in REQUESTS:
    history.run(AddIntervention(order.order_id, minutes), order)
print(f"Après trois commandes : {order.total()} min")
history.undo(order)
print(f"Après annulation : {order.total()} min")
```

::: facile
Avant chaque action, on prend une photo.
Pour annuler, on reprend la dernière photo.
:::

## Règle 4 : donner une classe à chaque état

Un bon a un **cycle de vie** : il est ouvert, puis clos. Le patron **État** donne à chaque état sa propre classe ; le bon délègue chaque demande à son état courant.

```mermaid
stateDiagram-v2
    direction TB
    [*] --> Ouvert
    Ouvert --> Ouvert : ajouter, si T + d ≤ B
    Ouvert --> Clos : clore
    Clos --> [*]
```

**Sur le schéma.**

- **État Ouvert.** L'ajout boucle sur lui-même, tant que le total $T + d$ reste sous le budget $B$.
- **Transition « clore ».** Elle mène à l'état Clos et publie `WorkOrderClosed`.
- **État Clos.** Aucune flèche n'en repart vers Ouvert.
- **Interprétation.** Le diagramme d'états-transitions du langage UML (Unified Modeling Language) est la spécification ; chaque classe d'état en est la traduction.

Le code applique trois règles d'écriture.

- **Un objet par état.** `OpenState` et `ClosedState` ont les mêmes méthodes, `add` et `close`.
- **La transition change l'objet.** `close` remplace l'état du bon par `ClosedState()`.
- **Plus de `if self.closed`.** Chaque refus est écrit une fois, dans la classe de son état.

L'exercice 7 en donne le code complet, avec la clôture et ses abonnés.

État et Stratégie ont le même diagramme de classes. La différence tient à qui choisit : une stratégie est choisie de l'extérieur, un état se remplace lui-même par une transition.

::: demonstration Un bon clos reste clos

**Données.** Notons $s_0, s_1, s_2, \dots$ les états successifs du bon, un par demande. Toute demande reçue dans l'état Clos laisse le bon dans l'état Clos.

**On cherche.** Une preuve que, si $s_k = \text{Clos}$, alors $s_n = \text{Clos}$ pour tout $n \geq k$.

**Raisonnement.** Démonstration par récurrence sur $n$, à partir du rang $k$.

:::: calcul De proche en proche
- [4] **Initialisation.** Au rang $k$, l'état est Clos par hypothèse.
- [3] **Hérédité.** Supposons $s_n = \text{Clos}$. La demande suivante est reçue dans l'état Clos.
- [4] D'après les données, elle ne change pas l'état.
- [1] La propriété passe donc de $n$ à $n + 1$ :

  $$s_{n+1} = \text{Clos}$$

::::

**Conclusion.** Il suffit de vérifier chaque demande une fois pour garantir toute la vie du bon (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 178](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : « The Invariant Principle ».

:::

::: facile
Ouvert : je dis oui.
Clos : je dis non.
L'objet change de réponse en changeant d'état.
:::

## Règle 5 : passer la demande de maillon en maillon

Une **chaîne de responsabilité** fait passer une demande le long d'une suite d'objets, les **maillons**. Chaque maillon la traite ou la passe au suivant.

Dans l'atelier, un technicien accorde seul une intervention de 60 min au plus. Au-delà, le chef d'atelier décide, s'il reste du budget. Sinon, la demande est refusée.

- **Ordre des maillons.** Du plus simple au plus large : technicien, chef d'atelier, refus.
- **Dernier maillon.** Il répond toujours : aucune demande ne se perd en bout de chaîne.
- **Maillons figés.** Chacun est un objet-valeur qui connaît son successeur ; l'exercice 4 en donne le code.

Le **Médiateur** répond au problème voisin des échanges croisés. Au lieu que techniciens, machines et magasin se parlent tous deux à deux, ils passent par un objet central : le planning. Il faut le garder petit, sinon il devient un « objet dieu ».

![À gauche, six objets reliés deux à deux par quinze liaisons ; à droite, les mêmes reliés au planning central par six liaisons](img/dpb-mediateur.svg)

**Sur le schéma.**

- **À gauche.** Quinze liaisons, et cinq par objet.
- **À droite.** Six liaisons, une par objet.
- **Interprétation.** Chacun ne connaît plus que le planning. Les règles d'échange sont écrites à un seul endroit.

::: demonstration Nombre de liaisons entre objets

**Données.** $n$ objets, avec $n \geq 2$. Sans médiateur, chaque paire d'objets a une liaison.

**On cherche.** Le nombre $L_1$ de liaisons.

**Raisonnement.** Démonstration directe : on compte les extrémités des liaisons, de deux façons.

:::: calcul Compter les extrémités
- [3] Chaque objet est relié aux $n - 1$ autres : il porte $n - 1$ extrémités.
- [4] Pour $n$ objets, cela fait $n\,(n - 1)$ extrémités.
- [4] Chaque liaison a deux extrémités, donc il y en a aussi $2\,L_1$.
- [1] On égale les deux comptes, puis on divise par 2 :

  $$L_1 = \frac{n\,(n - 1)}{2}$$

::::

**Conclusion.** Avec un médiateur, chaque objet a une seule liaison : $L_2 = n$ (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 505](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : « complete graph ».

:::

::: facile
La chaîne : « je peux ? Sinon, je passe ».
Le médiateur : un standard téléphonique.
:::

## Règle 6 : employer ce que Python offre déjà

Ces trois patrons existent en Python sous une forme native, plus courte que dans le livre de 1994.

- **Patron de méthode.** Une méthode fixe l'ordre des étapes (en-tête, lignes, total) ; les sous-classes redéfinissent une étape. C'est de l'héritage : on lui préfère souvent la Stratégie, qui compose.
- **Itérateur.** Le protocole `__iter__` et un **générateur** (`yield`) parcourent les interventions sans montrer la liste interne.
- **Visiteur.** Ajouter une opération à des types stables sans les modifier ; `functools.singledispatch` choisit la fonction selon le type.

L'**Interpréteur** représente une petite grammaire par un arbre d'objets évalués récursivement. On se sert plutôt d'une bibliothèque existante, comme le module `re` des expressions régulières.

```python run
from dataclasses import dataclass
from functools import singledispatch

LABOUR_RATE_PER_HOUR = 60
MINUTES_PER_HOUR = 60
INTERVENTION_MINUTES = (90, 150, 120)
SEAL_UNIT_PRICE = 12
SEAL_QUANTITY = 2


@dataclass(frozen=True)
class Intervention:
    minutes: int
    label = "intervention"


@dataclass(frozen=True)
class SparePart:
    reference: str
    unit_price: int
    quantity: int
    label = "pièce"


class WorkOrder:
    def __init__(self, order_id, lines):
        self.order_id = order_id
        self._lines = list(lines)

    def __iter__(self):
        """Iterator: yields each line, never the inner list."""
        yield from self._lines


@singledispatch
def cost(line):
    raise TypeError("ligne inconnue")


@cost.register
def _(line: Intervention):
    return line.minutes * LABOUR_RATE_PER_HOUR // MINUTES_PER_HOUR


@cost.register
def _(line: SparePart):
    return line.unit_price * line.quantity


lines = [Intervention(minutes) for minutes in INTERVENTION_MINUTES]
lines.append(SparePart("JOINT-40", SEAL_UNIT_PRICE, SEAL_QUANTITY))
order = WorkOrder("WO-2026-014", lines)
for item in order:
    print(f"- {item.label} : {cost(item)} €")
print("Coût total :", sum(cost(item) for item in order), "€")
```

**Ce que cela représente.**

- **Données.** Taux de main-d'œuvre 60 €/h ; interventions de 90, 150 et 120 min ; deux joints à 12 €.
- **Méthode.** Une minute coûte $60 / 60 = 1$ €, donc une intervention coûte $c = d$ euros ; pièces : $2 \times 12 = 24$ €.
- **Résultat.** Total $90 + 150 + 120 + 24 = 384$ €.
- **Interprétation.** Le coût est une opération ajoutée de l'extérieur : `Intervention` et `SparePart` n'ont pas changé.

::: facile
Python a déjà des outils tout prêts.
On les emploie avant d'écrire 3 classes.
:::

## Approfondissement : patrons d'architecture et anti-patrons

Les patrons du GoF organisent quelques classes. Les **patrons d'architecture**, rassemblés par Martin Fowler en 2002, organisent l'application entière.

| Patron | Rôle | Dans la GMAO |
|---|---|---|
| Couches (*Layers*) | présentation, application, domaine, données | l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md) en est une forme |
| Modèle-vue-contrôleur (MVC) | séparer les données, l'affichage et les actions | la page du bon sur la tablette |
| Dépôt (*Repository*) | une collection qui cache la base | `WorkOrderRepository` |
| Unité de travail (*Unit of Work*) | enregistrer un lot de changements d'un coup | une transaction de la base |
| Couche de service (*Service Layer*) | les opérations de l'application | `RecordIntervention` |
| Objet de transfert (DTO) | des données sans comportement, entre couches | le message de l'[interface web](../developpement-web/http-api-rest.md) |

Un **anti-patron** est une solution qui revient souvent et qui fait plus de mal que de bien. Les plus fréquents touchent justement l'emploi des patrons.

| Anti-patron | Symptôme | Remède |
|---|---|---|
| Marteau doré | le même patron partout | partir du problème, pas du patron |
| Sur-conception | une Stratégie pour un seul algorithme | YAGNI (You Aren't Gonna Need It) : « vous n'en aurez pas besoin » |
| Modèle anémique | des classes sans méthodes, toute la règle dans un service | ramener l'invariant dans l'agrégat |
| Objet dieu | une classe qui sait tout et fait tout | une responsabilité par classe (SRP) |
| Argument drapeau | `add(d, mode="force")` qui branche partout | deux méthodes, ou une Stratégie |

::: facile
Un patron est un outil.
On le sort quand on en a besoin.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["SOLID et<br/>patrons de création"] --> B["Patrons structurels"]
    B --> C["Patrons comportementaux"]
    C --> D["Architecture hexagonale<br/>bus d'événements"]
    C --> E["Diagramme d'états<br/>cycle du bon"]
    D --> F["Tests d'abord<br/>faux abonnés"]
```

Le [premier cours](design-patterns.md) a posé les principes SOLID (cinq règles de conception, une par lettre) ; le cours sur les [patrons structurels](design-patterns-structurels.md) a assemblé des objets. Ce cours fait communiquer ces objets.

Ces patrons resservent. Dans l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), le bus d'événements se range dans la couche application, entre le domaine et le magasin. Le patron État traduit le [diagramme d'états-transitions](../uml/uml-diagrammes-comportement.md) du bon. Pour les [tests](../conception-logicielle/tests-d-abord.md), un abonné factice remplace le magasin et note ce qu'il reçoit.

# Exemple travaillé

Lundi 7 décembre 2026, la GMAO suit la presse `PRESSE-03` de l'ouverture à la clôture de son bon.

**Étape 1, la Stratégie.** La presse est réglée sur le déclencheur au calendrier, de période 30 jours. Elle n'a pas été entretenue depuis 40 jours, et $40 \geq 30$ : le bon `WO-2026-014` est ouvert, avec $B = 480$ min.

**Étape 2, les Commandes.** Le chef d'atelier saisit trois commandes `AddIntervention` de 90, 150 et 120 min. L'historique garde un mémento avant chacune.

$$T = 90 + 150 + 120 = 360 \text{ min}$$

**Étape 3, la Chaîne de responsabilité.** Un technicien demande 180 min. Comme $180 > 60$, son maillon passe la demande au chef d'atelier. Celui-ci calcule le nouveau total :

$$T + d = 360 + 180 = 540 > 480$$

Le chef passe à son tour la demande au dernier maillon, qui la refuse. Le total reste 360 min.

**Étape 4, l'État et l'Observateur.** Le chef clôt le bon : son état devient Clos. Le bus publie `WorkOrderClosed` ; le magasin sort les pièces et le tableau de bord affiche 360 min.

**Ce que cela représente.**

- **Données.** $B = 480$ min ; commandes de 90, 150, 120 min ; demande de 180 min ; seuil du technicien 60 min.
- **Méthode.** On cumule les commandes, puis on teste la demande : $T + d = 360 + 180 = 540 > 480$.
- **Résultat.** Total final $T = 360$ min, reste $B - T = 480 - 360 = 120$ min, un événement publié.
- **Interprétation.** Quatre patrons ont joué, chacun pour une seule raison de changer : aucun `if` n'a grossi dans `WorkOrder`.

# Pièges classiques

> **Piège classique** : confondre État et Stratégie. **Copie fautive :** « après la clôture, l'écran écrit `order.state = OpenState()`. » **Diagnostic :** le bon se rouvre sans transition, alors que l'événement `WorkOrderClosed` est déjà parti. **Correction :** seul un objet d'état change l'état. L'appelant demande, il n'affecte rien.

> **Piège n°2** : oublier un abonné. **Copie fautive :** « je ferme l'écran, donc il ne reçoit plus rien. » **Diagnostic :** il reste dans la liste du bus, et la mémoire se remplit (exercice 6). **Correction :** à chaque `subscribe` son `unsubscribe`, et un test qui compte les abonnés après la fermeture.

> **Piège n°3** : finir une chaîne dans le vide. **Copie fautive :** « le chef passe la demande à un successeur absent. » **Diagnostic :** la méthode rend `None` : ni accord, ni refus. **Correction :** un dernier maillon répond toujours, comme `Refusal`.

> **Piège n°4** : annuler avec l'opération inverse. **Copie fautive :** « pour annuler l'ajout de 120, j'ajoute − 120. » **Diagnostic :** le total est bon, mais le bon contient deux interventions fausses. **Correction :** revenir à l'instantané d'avant, avec un mémento.

> **Piège n°5** : laisser grossir le médiateur. **Copie fautive :** « toutes les règles vont dans le planning, puisqu'il voit tout. » **Diagnostic :** il devient un objet dieu, que chacun craint de modifier. **Correction :** le planning transmet et ordonne ; chaque règle reste dans son agrégat.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les patrons autour de vous

**Difficulté : 1/5**

**Énoncé.** Associez chaque situation à un patron : Stratégie, Observateur, Commande et Mémento, État, Chaîne de responsabilité.

1. Un GPS propose le trajet le plus court, le plus rapide ou sans péage. On choisit.
2. Une boulangerie envoie un message à tous ses inscrits quand le pain sort du four.
3. Dans un traitement de texte, on appuie sur « annuler » trois fois.
4. Le même bouton d'un téléphone allume l'écran éteint, et éteint l'écran allumé.
5. Au service après-vente, le vendeur transmet au responsable, qui transmet au directeur.

**Solution**

| Situation | Patron | Ce qui varie |
|---|---|---|
| 1. Le GPS | Stratégie | la façon de calculer, choisie de l'extérieur |
| 2. Le pain | Observateur | la liste des personnes prévenues |
| 3. Annuler | Commande et Mémento | la demande à défaire |
| 4. Le bouton | État | la réponse, selon l'état du téléphone |
| 5. Le service après-vente | Chaîne de responsabilité | celui qui répond |

## Exercice 2 — Quand faut-il entretenir le tour ?

**Difficulté : 2/5**

**Énoncé.** Le tour a été entretenu il y a 12 jours et a tourné 180 h depuis. Il tourne 15 h par jour. Le déclencheur au calendrier a une période de 30 jours, celui à l'usage une période de 500 h.

1. Dans combien de jours chaque déclencheur demandera-t-il un entretien ?
2. On veut une troisième stratégie : « le premier des deux ». Que répond-elle ?
3. L'atelier passe à 20 h par jour dès aujourd'hui. Qu'est-ce qui change ?
4. Combien de lignes de `MaintenancePlanner` faut-il modifier pour ajouter cette stratégie ?

**Solution**

:::: calcul Jours restants
- [3] Avec les périodes $P_j$ et $P_h$, les mesures $j$ et $h$, et l'usage quotidien $u$ :

  $$R_j = P_j - j \qquad R_h = \frac{P_h - h}{u}$$

- [2] Au calendrier : $R_j = 30 - 12 = 18$ jours.
- [2] À l'usage : $R_h = (500 - 180) / 15 = 320 / 15 \approx 21{,}3$ jours.
- [4] « Le premier des deux » prend la plus petite valeur, donc 18 jours.
- [1] Avec 20 h par jour, l'usage passe devant le calendrier :

  $$R_h = \frac{320}{20} = 16 \text{ jours}$$

::::

![Heures de marche selon les jours : à 15 heures par jour, la limite de 30 jours est atteinte avant la limite de 500 heures ; à 20 heures par jour, c'est l'inverse](img/dpb-declencheurs.svg)

**Sur le graphe.**

- **Trait vertical.** La limite du calendrier, 30 jours.
- **Trait horizontal.** La limite d'usage, 500 h.
- **Interprétation.** La droite du tour touche d'abord l'un ou l'autre trait, selon sa pente. « Le premier des deux » suit toujours le bon.

**Le planificateur.** Aucune ligne. On écrit une classe de plus, avec la même méthode `is_due`.

```python run
CALENDAR_PERIOD_DAYS, USAGE_PERIOD_HOURS = 30, 500
DAYS_SINCE, HOURS_SINCE = 12, 180


def by_calendar(hours_per_day):
    return CALENDAR_PERIOD_DAYS - DAYS_SINCE


def by_usage(hours_per_day):
    return (USAGE_PERIOD_HOURS - HOURS_SINCE) / hours_per_day


def whichever_first(hours_per_day):
    """A strategy built from two others."""
    return min(by_calendar(hours_per_day), by_usage(hours_per_day))


STRATEGIES = {"au calendrier": by_calendar, "à l'usage": by_usage,
              "premier des deux": whichever_first}
for hours_per_day in (15, 20):
    print(f"À {hours_per_day} h par jour")
    for label, strategy in STRATEGIES.items():
        days = f"{strategy(hours_per_day):.1f}".replace(".", ",")
        print(f"  {label} : dans {days} jours")
```

## Exercice 3 — La pile des annulations

**Difficulté : 2/5**

**Énoncé.** Le bon est vide. Le chef fait, dans l'ordre : ajouter 90 ; ajouter 150 ; ajouter 120 ; annuler ; annuler ; ajouter 60 ; annuler ; annuler.

1. Donnez le total après chaque action.
2. Combien de mémentos la pile contient-elle au maximum ?
3. Que se passe-t-il s'il annule une fois de plus ? Que proposez-vous ?

**Solution**

1. **Les totaux.** Chaque ajout pose sur la pile le total d'avant. Chaque annulation reprend celui du dessus.

| Action | Total (min) | Pile (total d'avant) |
|---|---|---|
| ajouter 90 | 90 | 0 |
| ajouter 150 | 240 | 0, 90 |
| ajouter 120 | 360 | 0, 90, 240 |
| annuler | 240 | 0, 90 |
| annuler | 90 | 0 |
| ajouter 60 | 150 | 0, 90 |
| annuler | 90 | 0 |
| annuler | 0 | vide |

![Pile des mémentos après chaque action : elle monte à trois éléments après trois ajouts, puis redescend et finit vide](img/dpb-pile.svg)

**Sur le schéma.**

- **Un ajout.** La pile gagne une case.
- **Une annulation.** La case du dessus part, et devient le total.
- **Interprétation.** Le dernier posé est le premier repris, comme une pile d'assiettes.

2. **Trois**, juste après le troisième ajout.
3. **La pile est vide.** `pop()` lève `IndexError`. L'historique doit répondre « rien à annuler », et l'écran griser le bouton.

```python run
ACTIONS = (90, 150, 120, "undo", "undo", 60, "undo", "undo", "undo")

total, stack = 0, []
for action in ACTIONS:
    if action == "undo":
        if not stack:
            print("rien à annuler")
            continue
        total = stack.pop()
        label = "annuler"
    else:
        stack.append(total)
        total += action
        label = f"ajouter {action}"
    print(f"{label} : total {total} min, pile {stack}")
```

## Exercice 4 — Une chaîne qui répond toujours

**Difficulté : 3/5**

**Énoncé.** Le bon a un total $T = 360$ min pour un budget $B = 480$ min. La chaîne d'accord a trois maillons :

- **Technicien.** Il accorde une demande $d \leq 60$ min, si $T + d \leq B$.
- **Chef d'atelier.** Il accorde toute demande telle que $T + d \leq B$.
- **Refus.** Il refuse ce qui lui arrive.

1. Qui répond à 30, 120 et 180 min, chacune à partir de 360 min ?
2. Montrez que toute demande reçoit une réponse.
3. Un collègue place le chef avant le technicien. Les réponses changent-elles ? Quel est le défaut ?

**Solution**

:::: calcul Parcours des trois demandes
- [3] On compare $d$ au seuil $s = 60$, puis $T + d$ à $B$.
- [2] 30 min : $30 \leq 60$ et $360 + 30 = 390 \leq 480$. Le technicien accorde.
- [2] 120 min : $120 > 60$, mais $360 + 120 = 480 \leq 480$. Le chef accorde.
- [2] 180 min : $360 + 180 = 540 > 480$. Les deux premiers passent la main.
- [4] Le dernier maillon répond sans condition : une demande qui l'atteint a donc une réponse, et une demande qui ne l'atteint pas en a déjà reçu une.
- [1] Pour 180 min, la réponse est un refus :

  $$T + d = 540 > B$$

::::

![Trajet des trois demandes : 30 minutes s'arrête au technicien, 120 minutes au chef d'atelier, 180 minutes arrive au refus](img/dpb-chaine.svg)

**Sur le schéma.**

- **Flèche verte.** Elle s'arrête au premier maillon.
- **Flèche rouge.** Elle traverse toute la chaîne.
- **Interprétation.** Chaque demande va aussi loin que nécessaire, pas plus.

**Le chef en premier.** Les accords et les refus sont les mêmes. Mais le chef traite toutes les petites demandes, et le technicien n'en reçoit plus aucune qu'il puisse accorder. On place les maillons du plus limité au plus large.

```python run
from dataclasses import dataclass
from typing import Protocol

BUDGET_MINUTES = 480
CURRENT_TOTAL = 360
TECHNICIAN_LIMIT = 60
REQUESTS = (30, 120, 180)


@dataclass(frozen=True)
class InterventionRequest:
    minutes: int
    current_total: int


class Handler(Protocol):
    def handle(self, request: InterventionRequest) -> str: ...


class Refusal:
    def handle(self, request):
        return "refusée"


@dataclass(frozen=True)
class ManagerApproval:
    budget_minutes: int
    successor: Handler

    def handle(self, request):
        if request.current_total + request.minutes <= self.budget_minutes:
            return "accordée par le chef d'atelier"
        return self.successor.handle(request)


@dataclass(frozen=True)
class TechnicianApproval:
    limit_minutes: int
    budget_minutes: int
    successor: Handler

    def handle(self, request):
        fits = request.current_total + request.minutes <= self.budget_minutes
        if request.minutes <= self.limit_minutes and fits:
            return "accordée par le technicien"
        return self.successor.handle(request)


chain = TechnicianApproval(
    TECHNICIAN_LIMIT, BUDGET_MINUTES,
    ManagerApproval(BUDGET_MINUTES, Refusal()))
for minutes in REQUESTS:
    request = InterventionRequest(minutes, CURRENT_TOTAL)
    print(f"{minutes} min :", chain.handle(request))
```
## Exercice 5 — Faut-il un planning central ?

**Difficulté : 3/5**

**Énoncé.** Dans l'atelier, 6 objets s'échangent des messages : 2 techniciens, 3 machines et le magasin.

1. S'ils se parlent tous deux à deux, combien de liaisons faut-il ? Et avec un médiateur ?
2. On ajoute une machine. Combien de liaisons nouvelles dans chaque cas ?
3. À partir de combien d'objets le médiateur demande-t-il moins de liaisons ?

**Solution**

:::: calcul Liaisons directes ou centrales
- [3] D'après la règle 5, pour $n$ objets :

  $$L_1 = \frac{n\,(n - 1)}{2} \qquad L_2 = n$$

- [2] Pour 6 objets : $L_1 = 6 \times 5 / 2 = 15$ et $L_2 = 6$.
- [4] Un septième objet se relie aux 6 autres sans médiateur, soit 6 liaisons de plus. Avec le médiateur, une seule.
- [4] Le médiateur gagne si $n < n\,(n - 1) / 2$. On divise par $n > 0$, puis on multiplie par 2 : $2 < n - 1$.
- [1] La condition est donc :

  $$n > 3$$

::::

**À trois objets.** Trois liaisons dans les deux cas : le médiateur est inutile. Il devient intéressant à partir de quatre objets, et surtout quand les échanges suivent des règles communes.

## Exercice 6 — L'abonné fantôme

**Difficulté : 4/5**

**Énoncé.** Chaque matin, on ouvre un écran de suivi, qui s'abonne aux clôtures. Chaque soir, on ferme l'écran, mais il oublie de se désabonner. L'atelier clôt $c = 5$ bons par jour.

1. Combien de messages le bus envoie-t-il le jour $k$ ? Combien aurait-il dû en envoyer ?
2. Exprimez le nombre total de messages après $D$ jours. Calculez pour 20 jours.
3. Au bout de combien de jours le total est-il au moins 100 fois trop grand ?
4. Où corriger ? Quel test écrire ?

**Solution**

Le jour $k$, il y a $k$ abonnés : l'écran du jour et les $k - 1$ fantômes. Le bus envoie $c\,k$ messages au lieu de $c$.

:::: calcul Total des messages
- [3] On additionne sur $D$ jours et on met $c$ en facteur :

  $$M = c\,(1 + 2 + \dots + D) = c\,\frac{D\,(D + 1)}{2}$$

- [4] Sans le défaut, il y en aurait $M_0 = c\,D$. Le rapport vaut $M / M_0 = (D + 1) / 2$.
- [2] Pour 20 jours : $M = 5 \times 20 \times 21 / 2 = 1\,050$ messages au lieu de 100.
- [4] Le rapport atteint 100 si $D + 1 \geq 200$.
- [1] Soit au bout de :

  $$D = 199 \text{ jours}$$

::::

![Messages par jour : la droite des abonnés oubliés monte de cinq messages chaque jour, la droite correcte reste à cinq](img/dpb-abonnes.svg)

**Sur le graphe.**

- **Droite rouge.** Un fantôme de plus chaque jour.
- **Droite verte.** Un seul écran abonné, cinq messages par jour.
- **Interprétation.** Le défaut est invisible le premier jour. Il ne se voit qu'avec le temps, d'où l'intérêt d'un test.

**La correction.** La fermeture de l'écran appelle `unsubscribe`. Le test ouvre puis ferme un écran, et vérifie qu'il reste zéro abonné.

```python run
CLOSINGS_PER_DAY = 5


def messages(days, unsubscribes):
    subscribers, sent = [], 0
    for day in range(days):
        subscribers.append(day)
        sent += CLOSINGS_PER_DAY * len(subscribers)
        if unsubscribes:
            subscribers.remove(day)
    return sent


for days in (2, 20, 199):
    wrong, right = messages(days, False), messages(days, True)
    print(f"{days} jours : {wrong} messages au lieu de {right}, "
          f"rapport {wrong / right:.1f}".replace(".", ","))
```

## Exercice 7 — Clore le bon et prévenir le magasin (exercice pivot : État et Observateur)

**Difficulté : 5/5**

**Énoncé.** Le bon `WO-2026-014` est ouvert, à $T = 360$ min sur $B = 480$ min. Le magasin et le tableau de bord sont abonnés à `WorkOrderClosed`.

**Rappel.** La racine de l'[agrégat](../conception-logicielle/entites-objets-valeurs-agregats.md) garde une règle toujours vraie : $T \leq B$.

1. Le chef clôt le bon le 7 décembre 2026. Que reçoivent les abonnés ?
2. Une intervention de 30 min arrive ensuite. Que se passe-t-il ? Est-ce à cause du budget ?
3. Dressez le tableau des réponses : deux états, deux demandes. Combien de tests faut-il pour le couvrir ?
4. Démontrez que chaque bon publie au plus un événement `WorkOrderClosed`.
5. L'abonné du magasin est en panne et lève une erreur. Le tableau de bord est-il prévenu ? Que proposez-vous ?

**Solution**

1. **Un message chacun.** Bon `WO-2026-014`, 360 min, clos le 7 décembre 2026.

:::: calcul La demande tardive
- [3] Le budget seul accepterait la demande si $T + d \leq B$.
- [2] Ici, $360 + 30 = 390 \leq 480$.
- [4] Ce n'est donc pas le budget qui refuse. L'état Clos refuse sans rien calculer.
- [1] Le total ne change pas :

  $$T = 360 \text{ min}$$

::::

3. **Quatre cases.** Il faut au moins un test par case, et deux pour l'ajout dans un bon ouvert : accepté et refusé. Soit cinq tests.

| État | ajouter | clore |
|---|---|---|
| Ouvert | accepté si $T + d \leq B$ | devient Clos, publie l'événement |
| Clos | refusé | refusé |

4. **La preuve.** On suit le nombre d'événements publiés.

::: demonstration

**Données.** Un bon neuf est Ouvert et n'a rien publié. Seule la demande « clore » dans l'état Ouvert publie, et elle fait passer à Clos. Aucune demande ne fait revenir à Ouvert. Notons $e$ le nombre d'événements publiés.

**On cherche.** Une preuve que $e \leq 1$ à tout moment.

**Raisonnement.** Raisonnement par disjonction de cas sur l'état du bon.

:::: calcul Nombre d'événements publiés
- [4] **Tant que le bon est Ouvert.** « Clore » n'a pas encore réussi, donc $e = 0$.
- [4] **Au passage à Clos.** Un événement est publié : $e = 0 + 1 = 1$.
- [3] **Une fois Clos.** Les deux demandes sont refusées, et l'état ne change plus : $e$ reste égal à 1.
- [1] Dans tous les cas :

  $$e \leq 1$$

::::

**Conclusion.** Le magasin ne sortira jamais deux fois les pièces du même bon (sans unité).

:::

5. **Non, dans ce programme.** La boucle s'arrête à la première erreur. Le bus doit attraper l'erreur de chaque abonné, la noter dans un journal, puis continuer.

```python run
from collections import defaultdict
from dataclasses import dataclass
from datetime import date

BUDGET_MINUTES = 480
CURRENT_TOTAL = 360
LATE_REQUEST = 30
CLOSING_DAY = date(2026, 12, 7)


class DomainError(Exception):
    """A business rule refuses the request."""


@dataclass(frozen=True)
class WorkOrderClosed:
    order_id: str
    total_minutes: int
    closed_on: date


class OpenState:
    def add(self, order, minutes):
        new_total = order.total_minutes + minutes
        if new_total > order.budget_minutes:
            raise DomainError(f"{new_total} min > {order.budget_minutes}")
        order.total_minutes = new_total

    def close(self, order, closed_on):
        order.state = ClosedState()
        order.events.append(
            WorkOrderClosed(order.order_id, order.total_minutes, closed_on))


class ClosedState:
    def add(self, order, minutes):
        raise DomainError("bon clos")

    def close(self, order, closed_on):
        raise DomainError("bon déjà clos")


class WorkOrder:
    def __init__(self, order_id, budget_minutes, total_minutes):
        self.order_id = order_id
        self.budget_minutes = budget_minutes
        self.total_minutes = total_minutes
        self.state = OpenState()
        self.events = []

    def add_intervention(self, minutes):
        self.state.add(self, minutes)

    def close(self, closed_on):
        self.state.close(self, closed_on)


class EventBus:
    def __init__(self):
        self._handlers = defaultdict(list)

    def subscribe(self, event_type, handler):
        self._handlers[event_type].append(handler)

    def publish(self, event):
        for handler in tuple(self._handlers[type(event)]):
            handler(event)


bus = EventBus()
bus.subscribe(WorkOrderClosed,
              lambda e: print(f"Magasin : pièces du bon {e.order_id}"))
bus.subscribe(WorkOrderClosed,
              lambda e: print(f"Tableau de bord : {e.total_minutes} min, "
                              f"{e.closed_on:%d/%m/%Y}"))
order = WorkOrder("WO-2026-014", BUDGET_MINUTES, CURRENT_TOTAL)
order.close(CLOSING_DAY)
for event in order.events:
    bus.publish(event)
try:
    order.add_intervention(LATE_REQUEST)
except DomainError as error:
    print(f"Ajout de {LATE_REQUEST} min refusé : {error}")
print(f"Total {order.total_minutes} min, "
      f"reste {BUDGET_MINUTES - order.total_minutes} min")
```
**Ce que cela représente.**

- **Données.** $B = 480$ min, $T = 360$ min, demande tardive $d = 30$ min, deux abonnés.
- **Méthode.** On cherche d'abord l'état ; le test $T + d \leq B$ ne sert que si le bon est ouvert.
- **Résultat.** Un événement, deux messages, un refus ; $T = 360$ min et $B - T = 120$ min.
- **Interprétation.** L'état répond à la demande, le bus prévient les autres, et le bon ne connaît ni l'un ni l'autre des abonnés.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un jeu propose trois niveaux de difficulté, choisis au démarrage. Quel patron ?
2. Après 4 commandes et 3 annulations, combien de mémentos reste-t-il dans la pile ?
3. Huit objets se parlent deux à deux. Combien de liaisons ? Et avec un médiateur ?
4. Un programme contient `order.state = OpenState()` dans l'écran de saisie. Quel est le défaut ?
5. Une demande traverse une chaîne et personne ne répond.
   - **Question a.** Que manque-t-il ?
   - **Question b.** Quelle valeur Python la méthode rend-elle ?

**Solution**

1. **La Stratégie.** Le choix vient de l'extérieur. À revoir : [Rendre un algorithme interchangeable](#regle-1-rendre-un-algorithme-interchangeable).
2. **Un, car $4 - 3 = 1$.** À revoir : [Rendre une demande annulable](#regle-3-rendre-une-demande-annulable).
3. **Vingt-huit, car $8 \times 7 / 2 = 28$ ; huit avec un médiateur.** À revoir : [Passer la demande](#regle-5-passer-la-demande-de-maillon-en-maillon).
4. **Un code extérieur change l'état.** Un bon clos se rouvre sans transition. À revoir : [Donner une classe à chaque état](#regle-4-donner-une-classe-a-chaque-etat).
5. **La chaîne n'est pas terminée.** À revoir : l'exercice 4.
   - **Réponse a.** Un dernier maillon qui répond toujours.
   - **Réponse b.** `None`.

## L'essentiel

- Un patron comportemental dit qui fait quoi, et comment les objets se parlent.
- Stratégie : un algorithme choisi de l'extérieur. État : un comportement qui change par transition.
- Observateur : un fait publié, des abonnés que l'on n'oublie pas de désabonner.
- Commande et Mémento : une pile d'instantanés ; le dernier posé est le premier repris.
- Chaîne de responsabilité : du plus limité au plus large, avec un dernier maillon qui répond toujours.
- Médiateur : une liaison par objet, au lieu d'une par paire :
  - $\boldsymbol{L_1 = \dfrac{n(n-1)}{2}}$ contre $\boldsymbol{L_2 = n}$
- En Python, une fonction, un générateur ou `singledispatch` remplacent souvent un patron entier.
- Image mentale : une équipe. Chacun sait quoi faire, à qui passer la main et qui prévenir.

# Récapitulatif / antisèche

| Ce que je veux faire | Patron | Section |
|---|---|---|
| Changer d'algorithme à l'exécution | Stratégie | Règle 1, exercice 2 |
| Prévenir plusieurs objets d'un fait | Observateur | Règle 2, exercice 6 |
| Annuler, rejouer ou mettre en file une demande | Commande et Mémento | Règle 3, exercice 3 |
| Changer de comportement selon l'état | État | Règle 4, exercice 7 |
| Faire traiter une demande par le bon maillon | Chaîne de responsabilité | Règle 5, exercice 4 |
| Éviter que tous les objets se parlent deux à deux | Médiateur | Règle 5, exercice 5 |
| Fixer l'ordre des étapes d'un traitement | Patron de méthode | Règle 6 |
| Parcourir sans exposer la structure | Itérateur | Règle 6 |
| Ajouter une opération à des types stables | Visiteur, `singledispatch` | Règle 6 |
| Organiser l'application entière | Couches, Dépôt, Couche de service | Approfondissement |

# Ressources et liens

## Sources du cours

- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 178 pour les propriétés conservées, p. 505 pour le nombre de liaisons.
- [Martin Fowler, catalogue des patrons d'architecture (*Patterns of Enterprise Application Architecture*)](https://martinfowler.com/eaaCatalog/)

## Vidéos et liens

- [Vidéo — Bruno Mermet : l'observateur](https://youtu.be/8Fy1VUQkoPU)
- [Vidéo — Bruno Mermet : la commande](https://youtu.be/akk2RC_u-yU)
- [Vidéo — Adri : l'état](https://youtu.be/7N8fE4sV8js)
- [Refactoring.Guru, les patrons comportementaux (en français)](https://refactoring.guru/fr/design-patterns/behavioral-patterns)
- [Refactoring.Guru, Stratégie](https://refactoring.guru/fr/design-patterns/strategy) ; [Observateur](https://refactoring.guru/fr/design-patterns/observer) ; [Commande](https://refactoring.guru/fr/design-patterns/command) ; [État](https://refactoring.guru/fr/design-patterns/state) ; [Chaîne de responsabilité](https://refactoring.guru/fr/design-patterns/chain-of-responsibility)
- [Martin Fowler, *Anemic Domain Model* (2003)](https://martinfowler.com/bliki/AnemicDomainModel.html)
- [Documentation Python : `typing.Protocol`, annotations de type](https://docs.python.org/fr/3/library/typing.html)
- [Documentation Python : `functools.singledispatch`](https://docs.python.org/fr/3/library/functools.html)
- [Documentation Python : glossaire, itérateur et générateur](https://docs.python.org/fr/3/glossary.html)
