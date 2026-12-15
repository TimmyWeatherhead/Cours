---
id: Timmy-INF-DPA-DPAT-001
titre: "Patrons de conception : les patrons comportementaux"
niveau: intermediaire
classe: BAC+2
tags: [but-informatique, ddd, design-patterns, gof, strategie, observateur, commande, etat, chaine-de-responsabilite]
ordre: 3
resume: Un patron comportemental répartit le travail entre des objets et règle la façon dont ils se parlent. Ce cours présente les dix patrons du Gang of Four les plus utiles (Stratégie, Observateur, Commande, État, Chaîne de responsabilité…) sur la GMAO de l'atelier. Il finit par les patrons d'architecture et les anti-patrons.
---

> **Fil rouge (patrons de conception)** · **Référentiel : Gamma, Helm, Johnson et Vlissides, *Design Patterns* (Addison-Wesley, 1994) ; Martin Fowler, *Patterns of Enterprise Application Architecture* (Addison-Wesley, 2002)** · **Vient de** : [Patrons de création](design-patterns.md), [Patrons structurels](design-patterns-structurels.md), [Héritage et polymorphisme](../python/poo-heritage-polymorphisme.md) · **Sert à** : [Architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), [Les tests d'abord](../conception-logicielle/tests-d-abord.md), [Diagrammes de comportement](../uml/uml-diagrammes-comportement.md)
>
> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète », apprentissage critique « AC21.03 : Adopter de bonnes pratiques de conception et de programmation » ; ressources R3.04 « Qualité de développement » et R4.01 « Architecture logicielle » ; référentiel du métier : Gamma, Helm, Johnson et Vlissides (1994)

# Ce que la notion représente

## Le problème : un bon de travail qui réagit

Dans la GMAO (gestion de maintenance assistée par ordinateur) de l'atelier, le bon de travail `WO-2026-014` de la presse `PRESSE-03` ne fait pas que stocker des durées. Il réagit à ce qui lui arrive.

- **Il change de règle.** La maintenance préventive se déclenche au calendrier ou à l'usage, selon la machine.
- **Il prévient.** Quand il est clos, le magasin doit sortir les pièces détachées `SparePart`.
- **Il se souvient.** Le chef d'atelier veut pouvoir annuler sa dernière saisie.
- **Il change de comportement.** Ouvert, il accepte une intervention ; clos, il la refuse.

Écrire tout cela avec des `if` dans la classe `WorkOrder` la rend vite illisible. Chaque nouvelle règle oblige à rouvrir la même méthode.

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

# Les règles et les outils

## Règle 1 — Stratégie : un algorithme interchangeable

On isole l'algorithme qui varie derrière une interface, et l'objet qui s'en sert le reçoit de l'extérieur. C'est l'**injection de dépendance**.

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

## Règle 2 — Observateur : la racine annonce, les abonnés réagissent

Un **observateur** est un objet (ou une fonction) abonné à un sujet ; le sujet le prévient à chaque fait nouveau, sans connaître sa classe. On parle aussi de publication-abonnement.

Dans le fil rouge, le fait annoncé est l'[événement de domaine](../conception-logicielle/entites-objets-valeurs-agregats.md) `WorkOrderClosed`, que le bon enregistre. Le sujet est un **bus d'événements**, rangé dans la couche application : il transmet l'événement à chaque abonné.

- **Le domaine ignore ses abonnés.** `WorkOrder` n'importe ni le magasin ni le tableau de bord.
- **Abonnés indépendants.** On en ajoute un sans modifier ni le bon ni les autres abonnés.
- **Copie de la liste.** On parcourt une copie : un abonné qui se désabonne pendant l'envoi ne casse pas la boucle.

L'exercice 3 en donne le code : un `EventBus` qui range ses abonnés par type d'événement, dans un dictionnaire de listes.

## Règle 3 — Commande et Mémento : une demande annulable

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

## Règle 4 — État : le comportement suit l'état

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

L'exercice 3 en donne le code complet, avec la clôture et ses abonnés.

État et Stratégie ont le même diagramme de classes. La différence tient à qui choisit : une stratégie est choisie de l'extérieur, un état se remplace lui-même par une transition.

## Règle 5 — Chaîne de responsabilité : de maillon en maillon

Une **chaîne de responsabilité** fait passer une demande le long d'une suite d'objets, les **maillons**. Chaque maillon la traite ou la passe au suivant.

Dans l'atelier, un technicien accorde seul une intervention de 60 min au plus. Au-delà, le chef d'atelier décide, s'il reste du budget. Sinon, la demande est refusée.

- **Ordre des maillons.** Du plus simple au plus large : technicien, chef d'atelier, refus.
- **Dernier maillon.** Il répond toujours : aucune demande ne se perd en bout de chaîne.
- **Maillons figés.** Chacun est un objet-valeur qui connaît son successeur ; l'exercice 2 en donne le code.

Le **Médiateur** répond au problème voisin des échanges croisés. Au lieu que techniciens, machines et magasin se parlent tous deux à deux, ils passent par un objet central : le planning. Il faut le garder petit, sinon il devient un « objet dieu ».

## Règle 6 — Patron de méthode, Itérateur, Visiteur : ce que Python offre déjà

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
- **Méthode.** Coût d'une intervention : $c = \dfrac{d \times 60}{60} = d$ ; pièces : $2 \times 12 = 24$ €.
- **Résultat.** Total $90 + 150 + 120 + 24 = 384$ €.
- **Interprétation.** Le coût est une opération ajoutée de l'extérieur : `Intervention` et `SparePart` n'ont pas changé.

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

**Étape 1 — Stratégie.** La presse est réglée sur le déclencheur au calendrier, de période 30 jours. Elle n'a pas été entretenue depuis 40 jours, et $40 \geq 30$ : le bon `WO-2026-014` est ouvert, avec $B = 480$ min.

**Étape 2 — Commandes.** Le chef d'atelier saisit trois commandes `AddIntervention` de 90, 150 et 120 min. L'historique garde un mémento avant chacune.

$$T = 90 + 150 + 120 = 360 \text{ min}$$

**Étape 3 — Chaîne de responsabilité.** Un technicien demande 180 min. Comme $180 > 60$, son maillon passe la demande au chef d'atelier. Celui-ci calcule le nouveau total :

$$T + d = 360 + 180 = 540 > 480$$

Le chef passe à son tour la demande au dernier maillon, qui la refuse. Le total reste 360 min.

**Étape 4 — État et Observateur.** Le chef clôt le bon : son état devient Clos. Le bus publie `WorkOrderClosed` ; le magasin sort les pièces et le tableau de bord affiche 360 min.

**Ce que cela représente.**

- **Données.** $B = 480$ min ; commandes de 90, 150, 120 min ; demande de 180 min ; seuil du technicien 60 min.
- **Méthode.** On cumule les commandes, puis on teste la demande : $T + d = 360 + 180 = 540 > 480$.
- **Résultat.** Total final $T = 360$ min, reste $B - T = 480 - 360 = 120$ min, un événement publié.
- **Interprétation.** Quatre patrons ont joué, chacun pour une seule raison de changer : aucun `if` n'a grossi dans `WorkOrder`.

# Pièges classiques

> **Piège classique** : confondre État et Stratégie. On écrit un « état » que le code appelant choisit et remplace à sa guise : `order.state = OpenState()` après la clôture.
>
> Le bon clos se rouvre sans passer par une transition, et l'événement `WorkOrderClosed` ment.
>
> Moyen de détection : seul un objet d'état change l'état ; aucun code extérieur n'affecte `order.state`.

> **Piège n°2** : oublier un abonné. Un écran ferme sa fenêtre mais reste abonné au bus ; il reçoit encore chaque `WorkOrderClosed` et ne peut pas être libéré de la mémoire.
>
> Le programme ralentit au fil des heures, sans erreur visible.
>
> Moyen de détection : chaque `subscribe` a son `unsubscribe`, et un test compte les abonnés après fermeture.

> **Piège n°3** : une chaîne sans dernier maillon. Le chef d'atelier passe la demande de 180 min à un successeur absent.
>
> La méthode rend `None` : la demande disparaît sans réponse, ni accord ni refus.
>
> Moyen de détection : la chaîne finit toujours par un maillon qui répond, comme `Refusal`.

# Exercices corrigés

Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Reconnaître le patron

Pour chaque besoin de la GMAO, nommez le patron comportemental qui convient.

1. Le calcul de la prochaine maintenance se fait au calendrier pour la presse, à l'usage pour le tour.
2. À la clôture d'un bon, le magasin et le tableau de bord doivent être prévenus.
3. Le chef d'atelier veut annuler sa dernière saisie.
4. Un bon clos refuse tout ajout qu'un bon ouvert accepterait.
5. Une demande d'intervention passe du technicien au chef d'atelier.

**Solution.**

1 est une Stratégie : l'algorithme varie et se choisit de l'extérieur. 2 est un Observateur : un fait, plusieurs abonnés. 3 est une Commande, avec un Mémento pour revenir en arrière.

4 est un État : la même demande reçoit une réponse qui dépend de l'état du bon. 5 est une Chaîne de responsabilité : la demande cherche le maillon qui peut la traiter.

::: demonstration

**Données.** Cinq besoins de la GMAO.

**On cherche.** Le patron qui convient à chacun.

**Raisonnement.** Raisonnement par disjonction de cas sur ce qui varie : un algorithme, des destinataires, une demande à défaire, un état, ou celui qui traite la demande.

**Étape 1, la question.** Pour chaque besoin, on cherche ce qui change d'une exécution à l'autre, puis on lit la ligne correspondante du tableau du cours.

**Étape 2, les cinq cas.** On applique la question à chaque besoin.

:::: calcul Classement des cinq besoins
- [3] Besoin 1 : l'algorithme varie, choisi par machine ; c'est une Stratégie.
- [3] Besoin 2 : les destinataires varient, le sujet ne les connaît pas ; c'est un Observateur.
- [4] Besoin 3 : défaire une demande exige qu'elle soit un objet, une Commande, et un état sauvegardé, un Mémento.
- [3] Besoin 4 : la réponse dépend de l'état, ouvert ou clos ; c'est un État.
- [4] Besoin 5 : celui qui traite varie, et chaque maillon passe la main au suivant ; c'est une Chaîne de responsabilité.
- [1] Résultat : Stratégie, Observateur, Commande et Mémento, État, Chaîne de responsabilité.

::::

**Conclusion.** Les besoins 1 à 5 relèvent dans l'ordre de la Stratégie, de l'Observateur, de la Commande avec un Mémento, de l'État et de la Chaîne de responsabilité.

:::

```python run
WHAT_VARIES = {
    "un algorithme choisi de l'extérieur": "Stratégie",
    "les destinataires d'un fait": "Observateur",
    "une demande à défaire": "Commande et Mémento",
    "la réponse selon l'état": "État",
    "celui qui traite la demande": "Chaîne de responsabilité",
}
NEEDS = (
    ("1. maintenance au calendrier ou à l'usage",
     "un algorithme choisi de l'extérieur"),
    ("2. prévenir à la clôture", "les destinataires d'un fait"),
    ("3. annuler la saisie", "une demande à défaire"),
    ("4. bon ouvert ou clos", "la réponse selon l'état"),
    ("5. technicien puis chef", "celui qui traite la demande"),
)
for need, variation in NEEDS:
    print(f"{need} : {WHAT_VARIES[variation]}")
```

## Exercice 2 — Une chaîne qui répond toujours

Le bon `WO-2026-014` en est à $T = 360$ min pour un budget $B = 480$ min. La chaîne d'accord compte trois maillons.

- **Technicien.** Il accorde une demande $d \leq 60$ min si $T + d \leq B$.
- **Chef d'atelier.** Il accorde toute demande telle que $T + d \leq B$.
- **Refus.** Il refuse ce qui lui arrive.

1. Qui répond à trois demandes faites chacune à partir de 360 min : 30, 120 et 180 min ?
2. Démontrez que toute demande reçoit une réponse, accord ou refus.

**Solution.**

30 min est accordée par le technicien : $30 \leq 60$ et $360 + 30 = 390 \leq 480$. 120 min dépasse 60 min, donc passe au chef, qui l'accorde : $360 + 120 = 480 \leq 480$. 180 min arrive au refus : $360 + 180 = 540 > 480$.

Toute demande reçoit une réponse, car la chaîne finit par un maillon qui répond toujours.

::: demonstration

**Données.** $T = 360$ min, $B = 480$ min, seuil du technicien $s = 60$ min ; demandes de 30, 120 et 180 min.

**On cherche.** Le maillon qui répond à chaque demande, puis une preuve que toute demande reçoit une réponse.

**Raisonnement.** Raisonnement par disjonction de cas sur la demande $d$ : $d \leq s$ et $T + d \leq B$ ; $d > s$ et $T + d \leq B$ ; $T + d > B$. Ces trois cas couvrent toutes les demandes.

**Étape 1, les trois demandes.** On suit chaque demande le long de la chaîne.

:::: calcul Parcours des trois demandes
- [3] Demande de 30 min : $30 \leq 60$ et $T + d = 360 + 30 = 390$.
- [4] On compare au budget : $390 \leq 480$, donc le technicien accorde.
- [3] Demande de 120 min : $120 > 60$, le technicien passe la main ; $T + d = 360 + 120 = 480$.
- [4] On compare : $480 \leq 480$, l'égalité est permise, donc le chef d'atelier accorde.
- [3] Demande de 180 min : $180 > 60$, puis $T + d = 360 + 180 = 540$.
- [4] On compare : $540 > 480$, le chef passe la main ; le dernier maillon refuse.
- [1] Résultat : technicien, chef d'atelier, refus.

::::

**Étape 2, toute demande reçoit une réponse.** Si $d \leq s$ et $T + d \leq B$, le technicien répond. Si $d > s$ et $T + d \leq B$, le technicien passe la main et le chef répond.

Si $T + d > B$, ni le technicien ni le chef ne peuvent accorder : la demande arrive au dernier maillon, qui refuse toujours. Dans les trois cas, un maillon répond.

**Conclusion.** Les demandes de 30, 120 et 180 min sont traitées par le technicien, le chef d'atelier et le refus ; toute demande reçoit une réponse.

:::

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

## Exercice 3 — Clore le bon et prévenir le magasin (exercice pivot : État et Observateur)

Le bon `WO-2026-014` est ouvert, à $T = 360$ min sur $B = 480$ min. Le magasin et le tableau de bord sont abonnés à `WorkOrderClosed`.

1. Le chef d'atelier clôt le bon le 7 décembre 2026. Que reçoivent les abonnés ?
2. Une intervention de 30 min arrive ensuite. Que se passe-t-il, alors que $360 + 30 \leq 480$ ?
3. Démontrez qu'un bon clos ne peut plus recevoir d'intervention.

**Solution.**

La clôture fait passer l'état à Clos et publie un seul événement : bon `WO-2026-014`, 360 min, clos le 7 décembre 2026. Le magasin sort les pièces ; le tableau de bord affiche 360 min.

L'ajout de 30 min est refusé. Le budget l'aurait permis, $390 \leq 480$ ; c'est l'état Clos qui refuse, avant tout calcul.

::: demonstration

**Données.** $B = 480$ min ; $T = 360$ min ; clôture le 7 décembre 2026 ; demande tardive $d = 30$ min ; deux abonnés.

**On cherche.** Les messages reçus, le sort de la demande tardive, puis une preuve qu'un bon clos reste fermé.

**Raisonnement.** Raisonnement par disjonction de cas sur l'état du bon au moment d'un ajout : Ouvert ou Clos. Ce sont les deux seuls états du diagramme.

**Étape 1, la clôture.** `OpenState.close` remplace l'état par `ClosedState()` ; le bus envoie `WorkOrderClosed` à chacun des deux abonnés.

**Étape 2, la demande tardive.** On fait le calcul du budget, puis on regarde l'état.

:::: calcul Demande de 30 min après clôture
- [3] Le budget seul accepterait : $T + d = 360 + 30 = 390$ min.
- [4] On compare : $390 \leq 480$ ; ce n'est donc pas le budget qui peut refuser.
- [3] Le bon délègue l'ajout à son état courant, `ClosedState`.
- [4] `ClosedState.add` lève `DomainError` sans toucher au total ; $T$ reste 360 min.
- [1] Résultat : ajout refusé, $T = 360$ min, reste $B - T = 480 - 360 = 120$ min inutilisé.

::::

**Étape 3, les deux cas.** Si l'état est Ouvert, le bon n'est pas clos : ce cas ne concerne pas la question. Si l'état est Clos, tout ajout passe par `ClosedState.add`, qui refuse toujours.

Or aucune transition ne repart de Clos vers Ouvert, et seul un objet d'état change l'état. Donc un bon clos reste dans l'état Clos, et tout ajout y est refusé.

**Conclusion.** Les deux abonnés reçoivent `WorkOrderClosed` (360 min, 7 décembre 2026) ; l'ajout de 30 min est refusé par l'état Clos, et un bon clos ne reçoit plus aucune intervention.

:::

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

# Ce qu'il faut retenir

- Un patron comportemental dit quel objet fait quel travail et comment les objets se parlent ; il s'appuie sur le polymorphisme.

- Stratégie : un algorithme interchangeable, injecté de l'extérieur.

- Observateur : un fait publié, des abonnés indépendants ; le domaine ne les connaît pas.

- Commande et Mémento : une demande devenue objet, annulable grâce à un instantané figé.

- État : une classe par état ; seule une transition change l'état.

- Chaîne de responsabilité : un dernier maillon qui répond toujours.

- En Python, le Patron de méthode, l'Itérateur et le Visiteur ont souvent une forme native : fonction passée en paramètre, générateur, `singledispatch`.

- Un patron se justifie par un changement attendu, jamais « au cas où ».

# Récapitulatif / antisèche

| Ce que je veux faire | Patron | Section |
|---|---|---|
| Changer d'algorithme à l'exécution | Stratégie | Règle 1 |
| Prévenir plusieurs objets d'un fait | Observateur | Règle 2 |
| Annuler, rejouer ou mettre en file une demande | Commande et Mémento | Règle 3 |
| Changer de comportement selon l'état | État | Règle 4 |
| Faire traiter une demande par le bon maillon | Chaîne de responsabilité | Règle 5, exercice 2 |
| Éviter que tous les objets se parlent deux à deux | Médiateur | Règle 5 |
| Fixer l'ordre des étapes d'un traitement | Patron de méthode | Règle 6 |
| Parcourir sans exposer la structure | Itérateur | Règle 6 |
| Ajouter une opération à des types stables | Visiteur, `singledispatch` | Règle 6 |
| Organiser l'application entière | Couches, Dépôt, Couche de service | Approfondissement |
| Prouver qu'un bon clos reste fermé | disjonction de cas sur l'état | Exercice 3 |

# Ressources et liens

- [Refactoring.Guru, les patrons comportementaux (en français)](https://refactoring.guru/fr/design-patterns/behavioral-patterns)
- [Refactoring.Guru, Stratégie](https://refactoring.guru/fr/design-patterns/strategy)
- [Refactoring.Guru, Observateur](https://refactoring.guru/fr/design-patterns/observer)
- [Refactoring.Guru, Commande](https://refactoring.guru/fr/design-patterns/command)
- [Refactoring.Guru, État](https://refactoring.guru/fr/design-patterns/state)
- [Refactoring.Guru, Chaîne de responsabilité](https://refactoring.guru/fr/design-patterns/chain-of-responsibility)
- [Martin Fowler, catalogue des patrons d'architecture (*Patterns of Enterprise Application Architecture*)](https://martinfowler.com/eaaCatalog/)
- [Martin Fowler, *Anemic Domain Model* (2003)](https://martinfowler.com/bliki/AnemicDomainModel.html)
- [Documentation Python : `typing.Protocol`, annotations de type](https://docs.python.org/fr/3/library/typing.html)
- [Documentation Python : `functools.singledispatch`](https://docs.python.org/fr/3/library/functools.html)
- [Documentation Python : glossaire, itérateur et générateur](https://docs.python.org/fr/3/glossary.html)
