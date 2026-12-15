---
id: Timmy-INF-DPA-DPAT-002
titre: "Patrons de conception structurels"
niveau: intermediaire
classe: BAC+2
tags: [but-informatique, ddd, design-patterns, gof, adaptateur, decorateur, facade, composite, procuration, pont, poids-mouche]
ordre: 2
resume: Les patrons structurels disent comment assembler des objets pour former des structures plus grandes, sans figer le code. Ce cours présente les sept patrons du Gang of Four (adaptateur, décorateur, procuration, façade, composite, pont et poids-mouche) sur la GMAO de l'atelier. Le domaine reste propre, et la pointeuse, le magasin ou les canaux d'alerte se branchent autour de lui.
---

> **Fil rouge (patrons de conception)** · **Référentiel : Erich Gamma, Richard Helm, Ralph Johnson et John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software* (Addison-Wesley, 1994)** · **Vient de** : [Patrons de conception : principes de conception objet et patrons de création](design-patterns.md), [Héritage et polymorphisme](../python/poo-heritage-polymorphisme.md) · **Sert à** : [Patrons comportementaux](design-patterns-comportementaux.md), [Architecture hexagonale](../conception-logicielle/architecture-hexagonale.md)
>
> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète » ; apprentissage critique « AC21.03 : Adopter de bonnes pratiques de conception et de programmation » ; ressources R3.04 « Qualité de développement » et R4.01 « Architecture logicielle » ; référentiel du métier : Gamma, Helm, Johnson et Vlissides, *Design Patterns* (1994)

# Ce que la méthode représente

## Le problème : trois logiciels qui ne parlent pas la même langue

La GMAO (gestion de maintenance assistée par ordinateur) de l'atelier suit le bon de travail `WO-2026-014` de la presse `PRESSE-03`. Son budget est de 480 min. Le domaine compte en minutes entières, avec l'objet-valeur `Duration`.

Autour de lui, trois logiciels existent déjà :

- **La pointeuse.** Elle exporte les temps des techniciens en heures décimales, écrites à la française : « 1,5 », « 2,5 », « 2 ».
- **Le logiciel du magasin.** Il donne le stock d'une pièce détachée (`SparePart`) par un appel réseau lent.
- **Les canaux d'alerte.** Un avis de clôture part par e-mail, par SMS (message court envoyé sur un téléphone) ou sur la tablette du chef d'atelier.

Si le domaine appelait ces logiciels directement, il dépendrait de leurs formats. Un changement de pointeuse obligerait à réécrire l'agrégat `WorkOrder`. Les patrons structurels évitent ce couplage.

## Patron de conception et patron structurel

Un **patron de conception** (*design pattern*) est une solution éprouvée à un problème de conception qui revient souvent. On lui donne un nom, une intention et une structure. Le [cours précédent](design-patterns.md) a présenté le livre fondateur, publié en 1994 par Gamma, Helm, Johnson et Vlissides, surnommés le « Gang of Four » (GoF).

Ce livre range 23 patrons en trois familles : 5 de création, 7 de structure et 11 de comportement. On vérifie le compte : $5 + 7 + 11 = 23$.

Un **patron structurel** décrit comment assembler des classes et des objets pour former une structure plus grande. Il garde cette structure souple : on peut changer une pièce sans toucher aux autres.

## Interface, enveloppe et délégation

Trois mots reviennent dans tous les patrons de ce cours.

- **Interface.** L'ensemble des méthodes qu'un client peut appeler sur un objet. En Python, on l'écrit avec `typing.Protocol` : un objet convient s'il a les bonnes méthodes, sans hériter de rien.
- **Enveloppe.** Un objet qui en contient un autre, l'**objet enveloppé**, et se place devant lui (*wrapper* en anglais).
- **Délégation.** L'enveloppe transmet l'appel reçu à l'objet enveloppé, avant ou après son propre travail.

Ces patrons utilisent la **composition** : un objet en contient un autre. Le cours [Héritage et polymorphisme](../python/poo-heritage-polymorphisme.md) explique pourquoi on la préfère souvent à l'héritage : on change la pièce contenue à l'exécution, sans créer de sous-classe.

```mermaid
classDiagram
    direction TB
    class Client
    class Port {
        <<Protocol>>
        +operation()
    }
    class Wrapper {
        -inner : Port
        +operation()
    }
    class Wrapped {
        +operation()
    }
    Client --> Port : appelle
    Wrapper ..|> Port
    Wrapped ..|> Port
    Wrapper o-- Wrapped : délègue à
```

**Sur le schéma.**

- **Classe `Port`.** L'interface, marquée `<<Protocol>>` : le client ne connaît qu'elle.
- **Flèches en pointillés.** `Wrapper` et `Wrapped` réalisent toutes deux l'interface.
- **Losange blanc.** L'enveloppe contient l'objet enveloppé et lui délègue l'appel.
- **Interprétation.** Le client ne voit pas la différence entre l'objet nu et l'objet enveloppé : c'est la forme du décorateur et de la procuration.

## Les sept patrons en un tableau

| Patron (nom du GoF) | Intention | Dans la GMAO |
|---|---|---|
| Adaptateur (*Adapter*) | traduire une interface étrangère vers celle qu'attend le client | la pointeuse en heures vers des `Duration` en minutes |
| Décorateur (*Decorator*) | ajouter un comportement en gardant l'interface | un journal des lectures du stock |
| Procuration (*Proxy*) | contrôler l'accès à un objet, avec la même interface | un cache devant le magasin lent |
| Façade (*Facade*) | offrir une porte simple à un sous-système | `MaintenanceDesk.close_order` |
| Composite (*Composite*) | traiter une feuille et un groupe de la même façon | une gamme de révision en sous-tâches |
| Pont (*Bridge*) | séparer deux axes qui varient chacun de leur côté | messages × canaux d'alerte |
| Poids-mouche (*Flyweight*) | partager l'état commun de nombreux objets | un seul `PartType` pour des centaines de lignes de stock |

# Les règles et les outils

Chaque programme de cette partie est autonome. Les classes du domaine (`Duration`, `WorkOrder`) n'importent rien de l'infrastructure ; seules les enveloppes connaissent les logiciels extérieurs.

## Règle 1 — L'adaptateur traduit une interface étrangère vers le port du domaine

Le domaine définit le **port** dont il a besoin : `TimeSource`, qui rend des `Duration`. La pointeuse ne le connaît pas. L'**adaptateur** contient la pointeuse et traduit chaque ligne exportée en durée.

- **Traduction seule.** L'adaptateur convertit les heures en minutes ; il ne vérifie pas le budget, qui est une règle du domaine.
- **Pas de nombre à virgule flottante.** On lit « 1,5 » avec `Decimal`, puis on refuse un résultat qui n'est pas un nombre entier de minutes.

La conversion suit la relation $d = h \times 60$, avec $h$ en heures et $d$ en minutes : $1{,}5 \times 60 = 90$ min.

```python run
from dataclasses import dataclass
from decimal import Decimal
from typing import Protocol

MINUTES_PER_HOUR = 60
ORDER_ID = "WO-2026-014"


@dataclass(frozen=True)
class Duration:
    """Value object of the domain: whole minutes."""

    minutes: int

    def __post_init__(self):
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")


class TimeSource(Protocol):
    """Port of the domain: durations already in minutes."""

    def durations(self, order_id: str) -> list[Duration]: ...


class LegacyTimeClock:
    """Third-party time clock: French decimal hours, as text."""

    def export(self, order_ref):
        return [{"bon": order_ref, "heures": text}
                for text in ("1,5", "2,5", "2")]


class TimeClockAdapter:
    """Adapter: the time clock seen through the TimeSource port."""

    def __init__(self, clock: LegacyTimeClock):
        self._clock = clock

    def durations(self, order_id: str) -> list[Duration]:
        rows = self._clock.export(order_id)
        return [to_duration(row["heures"]) for row in rows]


def to_duration(hours_text):
    minutes = Decimal(hours_text.replace(",", ".")) * MINUTES_PER_HOUR
    if minutes != minutes.to_integral_value():
        raise ValueError(f"{hours_text} h : minutes non entières")
    return Duration(int(minutes))


source: TimeSource = TimeClockAdapter(LegacyTimeClock())
durations = source.durations(ORDER_ID)
print("Durées traduites :", [d.minutes for d in durations], "min")
print("Total :", sum(d.minutes for d in durations), "min")
```

## Règle 2 — Décorateur et procuration gardent l'interface ; l'intention les distingue

Le logiciel du magasin répond lentement, et le chef d'atelier veut un journal des lectures de stock. On ne touche pas au logiciel : on l'enveloppe, deux fois, avec la même interface `StockLevels`.

- **Décorateur.** Il **ajoute un comportement** avant ou après la délégation : ici, une ligne de journal par lecture.
- **Procuration** (*proxy*). Elle **contrôle l'accès** à l'objet réel : cache, chargement différé, droits, objet distant. Ici, elle garde la réponse en mémoire.
- **Même structure.** Une enveloppe, une délégation, la même interface : seule l'intention change, et c'est elle qui donne le nom.
- **À ne pas confondre.** La syntaxe `@nom` de Python, décrite par la proposition d'amélioration de Python (PEP) n° 318, décore une **fonction** ; le patron du GoF décore un **objet**.

```python run
from typing import Protocol

GASKET_REF = "JOINT-40"
LOOKUPS = 3


class StockLevels(Protocol):
    def available(self, part_ref: str) -> int: ...


class RemoteWarehouse:
    """Slow third-party warehouse software (simulated)."""

    def __init__(self):
        self.calls = 0
        self._on_hand = {GASKET_REF: 12}
        self._reserved = {GASKET_REF: 4}

    def available(self, part_ref):
        self.calls += 1
        return self._on_hand[part_ref] - self._reserved[part_ref]


class LoggingStockLevels:
    """Decorator: same interface, plus one journal line per call."""

    def __init__(self, inner: StockLevels, journal: list):
        self._inner = inner
        self._journal = journal

    def available(self, part_ref):
        self._journal.append(f"lecture {part_ref}")
        return self._inner.available(part_ref)


class CachedStockLevels:
    """Caching proxy: same interface, one real call per part."""

    def __init__(self, real: StockLevels):
        self._real = real
        self._cache = {}

    def available(self, part_ref):
        if part_ref not in self._cache:
            self._cache[part_ref] = self._real.available(part_ref)
        return self._cache[part_ref]


warehouse, journal = RemoteWarehouse(), []
stock: StockLevels = LoggingStockLevels(
    CachedStockLevels(warehouse), journal)
answers = [stock.available(GASKET_REF) for _ in range(LOOKUPS)]
print("Joints disponibles :", answers)
print(f"Journal : {len(journal)} lignes ; "
      f"appels au magasin : {warehouse.calls}")
```

Le magasin a 12 joints, dont 4 réservés : $12 - 4 = 8$ joints disponibles. Le décorateur, placé dehors, note les 3 lectures ; la procuration, placée dedans, ne laisse passer qu'un appel réel.

L'**ordre d'empilement** compte. Avec le cache dehors et le journal dedans, le journal ne verrait plus qu'une lecture sur trois.

## Règle 3 — La façade offre une porte simple à un sous-système

Clore un bon demande quatre opérations : charger le bon, le clore, rendre au magasin les pièces non utilisées, prévenir le chef d'atelier. La tablette ne doit pas les enchaîner elle-même. Une **façade** offre une seule méthode, `close_order`, qui fait tout dans le bon ordre.

- **Simplifier, pas cacher.** Les objets du sous-système restent utilisables seuls ; la façade est un raccourci.
- **Lien avec le DDD.** Un service d'application, comme `RecordIntervention` dans l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), joue souvent ce rôle de façade du domaine.
- **Pas de règle métier.** La façade orchestre ; le refus d'un bon déjà clos reste dans la racine `WorkOrder`.

```python run
from dataclasses import dataclass
from datetime import date

CLOSING_DAY = date(2026, 12, 7)


@dataclass(frozen=True)
class WorkOrderClosed:
    order_id: str
    total_minutes: int
    closed_on: date


class WorkOrder:
    def __init__(self, order_id, total_minutes, unused_parts):
        self.order_id = order_id
        self.total_minutes = total_minutes
        self.unused_parts = unused_parts
        self.closed = False

    def close(self, closed_on):
        if self.closed:
            raise ValueError("bon déjà clos")
        self.closed = True
        return WorkOrderClosed(self.order_id, self.total_minutes, closed_on)


class MaintenanceDesk:
    """Facade: one call closes an order and informs everyone."""

    def __init__(self, orders, returned_parts, outbox):
        self._orders = orders
        self._returned = returned_parts
        self._outbox = outbox

    def close_order(self, order_id, closed_on):
        order = self._orders[order_id]
        event = order.close(closed_on)
        self._returned.update(order.unused_parts)
        self._outbox.append(f"Bon {event.order_id} clos le "
                            f"{event.closed_on:%d/%m/%Y}, "
                            f"{event.total_minutes} min")
        return event


orders = {"WO-2026-014": WorkOrder("WO-2026-014", 360, {"JOINT-40": 2})}
returned, outbox = {}, []
MaintenanceDesk(orders, returned, outbox).close_order(
    "WO-2026-014", CLOSING_DAY)
print(outbox[0])
print("Pièces rendues au magasin :", returned)
```

## Règle 4 — Le composite traite une feuille et un groupe de la même façon

La révision de `PRESSE-03` se découpe en tâches. Une tâche simple, une **feuille**, a une durée. Un **groupe** contient des tâches, simples ou groupées. Le patron **composite** donne aux deux la même méthode `duration()` : le client ne teste jamais le type.

Pour un groupe $G$ d'enfants $e_1, \dots, e_n$, la durée se définit par récurrence :

$$D(G) = \sum_{i=1}^{n} D(e_i)$$

**Ce que cela représente.**

- **Données.** Groupe « Circuit hydraulique » : vidange 90 min, joints 150 min ; tâche seule « Contrôle de sécurité » : 120 min.
- **Méthode.** On calcule d'abord le groupe, puis la révision entière :

  $$D(\text{hydraulique}) = 90 + 150 = 240 \text{ min}$$

  $$D(\text{révision}) = 240 + 120 = 360 \text{ min}$$

- **Résultat.** $D(\text{révision}) = 360 \leq 480$ min.
- **Interprétation.** La révision tient dans le budget du bon ; il reste $480 - 360 = 120$ min.

```python run
from dataclasses import dataclass
from typing import Protocol

BUDGET_MINUTES = 480


class MaintenanceTask(Protocol):
    def duration(self) -> int: ...


@dataclass(frozen=True)
class Operation:
    """Leaf: one task with its own duration in minutes."""

    label: str
    minutes: int

    def duration(self):
        return self.minutes


@dataclass(frozen=True)
class TaskGroup:
    """Composite: a group of tasks, leaves or groups."""

    label: str
    children: tuple

    def duration(self):
        return sum(child.duration() for child in self.children)


hydraulics = TaskGroup("Circuit hydraulique", (
    Operation("Vidange", 90), Operation("Joints du vérin", 150)))
revision = TaskGroup("Révision PRESSE-03", (
    hydraulics, Operation("Contrôle de sécurité", 120)))
for task in (hydraulics, revision):
    print(f"{task.label} : {task.duration()} min")
print("Reste au budget :", BUDGET_MINUTES - revision.duration(), "min")
```

## Règle 5 — Le pont sépare deux axes qui varient

La GMAO envoie deux sortes de messages, l'avis de clôture et l'alerte de budget, sur trois canaux : e-mail, SMS, tablette. Avec l'héritage seul, il faudrait une sous-classe par couple : $2 \times 3 = 6$ classes. Le **pont** sépare les deux axes : le message contient un canal et lui délègue l'envoi.

- **Abstraction.** La hiérarchie des messages, ce que l'on dit.
- **Implémentation.** La hiérarchie des canaux, comment on l'envoie ; le mot « implémentation » a ici le sens du GoF.
- **Compte.** Avec $m$ messages et $n$ canaux, le pont demande $m + n$ classes au lieu de $m \times n$ : ici $2 + 3 = 5$ au lieu de 6.

```python run
from itertools import product
from typing import Protocol


class Channel(Protocol):
    def send(self, text: str) -> str: ...


class EmailChannel:
    def send(self, text):
        return f"[e-mail] {text}"


class SmsChannel:
    def send(self, text):
        return f"[SMS] {text}"


class TabletChannel:
    def send(self, text):
        return f"[tablette] {text}"


class ClosureNotice:
    def __init__(self, channel: Channel):
        self._channel = channel

    def send(self, order_id):
        return self._channel.send(f"bon {order_id} clos")


class BudgetAlert:
    def __init__(self, channel: Channel):
        self._channel = channel

    def send(self, order_id):
        return self._channel.send(f"bon {order_id} : budget atteint")


MESSAGES = (ClosureNotice, BudgetAlert)
CHANNELS = (EmailChannel, SmsChannel, TabletChannel)
print(ClosureNotice(SmsChannel()).send("WO-2026-014"))
pairs = len(list(product(MESSAGES, CHANNELS)))
print(f"Couples possibles : {pairs} ; "
      f"classes écrites : {len(MESSAGES) + len(CHANNELS)}")
```

## Règle 6 — Le poids-mouche partage l'état commun immuable

Le magasin a 300 lignes de stock, mais seulement trois types de pièces : joint, roulement, filtre. Le libellé et le prix sont les mêmes pour toutes les lignes d'un type : c'est l'**état intrinsèque**, partagé. L'emplacement et la quantité changent d'une ligne à l'autre : c'est l'**état extrinsèque**, propre à chaque ligne.

- **Poids-mouche.** L'objet qui porte l'état intrinsèque, créé une seule fois par type et partagé.
- **Immuable, obligatoirement.** Un objet partagé modifié changerait toutes les lignes à la fois : un objet-valeur `@dataclass(frozen=True)` convient.
- **Fabrique.** Un registre rend le poids-mouche existant, ou le crée la première fois.

```python run
from dataclasses import dataclass
from itertools import cycle, islice

STOCK_LINE_COUNT = 300
CATALOG = {"JOINT-40": ("Joint de vérin", 1250),
           "ROUL-62": ("Roulement 6205", 890),
           "FILT-10": ("Filtre hydraulique", 2340)}


@dataclass(frozen=True)
class PartType:
    """Flyweight: intrinsic state shared by many stock lines."""

    ref: str
    label: str
    unit_price_cents: int


class PartTypeRegistry:
    """Factory of flyweights: one PartType per reference."""

    def __init__(self):
        self._types = {}

    def get(self, ref):
        if ref not in self._types:
            label, price = CATALOG[ref]
            self._types[ref] = PartType(ref, label, price)
        return self._types[ref]


@dataclass(frozen=True)
class StockLine:
    part_type: PartType
    location: str
    quantity: int


registry = PartTypeRegistry()
refs = islice(cycle(CATALOG), STOCK_LINE_COUNT)
lines = [StockLine(registry.get(ref), f"A-{rank:03d}", 1)
         for rank, ref in enumerate(refs)]
shared = len({id(line.part_type) for line in lines})
print(f"{len(lines)} lignes de stock, {shared} objets PartType")
```

Sans le poids-mouche, chaque ligne porterait sa propre copie : 300 objets `PartType` au lieu de 3. Le gain se mesure en objets, $300 - 3 = 297$ de moins ; il compte quand les lignes se comptent par milliers.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Tablette du chef d'atelier"] --> F["Façade<br/>MaintenanceDesk"]
    F --> D["Domaine<br/>WorkOrder, Duration"]
    P["Pointeuse"] --> A["Adaptateur<br/>TimeClockAdapter"]
    A --> D
    D --> R["Décorateur<br/>LoggingStockLevels"]
    R --> C["Procuration<br/>CachedStockLevels"]
    C --> M["Logiciel du magasin"]
    F --> B["Pont<br/>message et canal"]
```

**Sur le schéma.**

- **Boîte « Domaine ».** Au centre, elle ne dépend d'aucune boîte extérieure ; elle ne connaît que ses ports.
- **Adaptateur, décorateur et procuration.** Ils branchent la pointeuse et le magasin sur les ports du domaine ; le décorateur journalise, la procuration met en cache.
- **Façade et pont.** La tablette appelle une seule méthode ; l'avis part sur le canal choisi.
- **Interprétation.** Chaque logiciel extérieur peut changer : on ne réécrit que son enveloppe.

Le [cours précédent](design-patterns.md) a montré comment **créer** les objets (fabrique, monteur). Celui-ci montre comment les **assembler**. Le cours sur les [patrons comportementaux](design-patterns-comportementaux.md) montrera comment ils **coopèrent** : stratégie, observateur, état.

L'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md) généralise la règle 1 : chaque logiciel extérieur se branche sur un port par un adaptateur. Le diagramme de classes de ces patrons se lit avec les notations d'UML (*Unified Modeling Language*, langage de modélisation unifié), vues dans le cours [UML 2](../uml/uml2-par-la-pratique.md).

# Exemple travaillé

Le 7 décembre 2026, le chef d'atelier suit le bon `WO-2026-014` de `PRESSE-03`, budget $B = 480$ min.

**Étape 1 — Lire la pointeuse.** L'adaptateur reçoit « 1,5 », « 2,5 » et « 2 » heures. Il applique $d = h \times 60$ à chaque ligne :

$$1{,}5 \times 60 = 90 \qquad 2{,}5 \times 60 = 150 \qquad 2 \times 60 = 120$$

**Étape 2 — Noter les interventions.** Le service d'application transmet chaque durée à la racine `WorkOrder`, qui vérifie le budget. Elle accepte les trois durées :

$$T = 90 + 150 + 120 = 360 \leq 480$$

**Étape 3 — Refuser le dépassement.** Plus tard, la pointeuse envoie « 3 » heures. L'adaptateur traduit sans juger : $3 \times 60 = 180$ min. C'est la racine `WorkOrder`, gardienne du budget, qui refuse la demande, car $360 + 180 = 540 > 480$.

**Étape 4 — Vérifier le stock.** Avant la clôture, la tablette lit trois fois le stock de joints. Le décorateur note les trois lectures ; la procuration n'appelle le magasin qu'une fois et rend $12 - 4 = 8$ joints disponibles.

**Étape 5 — Clore.** La tablette appelle `close_order` sur la façade. Le bon publie `WorkOrderClosed` avec 360 min. L'avis de clôture part par SMS, grâce au pont.

**Ce que cela représente.**

- **Données.** Heures exportées $h = 1{,}5$ ; $2{,}5$ ; $2$ ; puis $3$ ; budget $B = 480$ min.
- **Méthode.** Conversion, puis cumul et contrôle :

  $$T = 90 + 150 + 120 = 360 \text{ min}$$

  $$T + 180 = 540 > 480$$

- **Résultat.** $T = 360$ min, reste $B - T = 480 - 360 = 120$ min, un avis de clôture envoyé.
- **Interprétation.** Chaque patron a fait une seule chose ; la règle du budget est restée dans la racine.

# Pièges classiques

> **Piège classique** : mettre une règle métier dans l'adaptateur. On ajoute à `TimeClockAdapter` un test « refuser au-delà de 480 min ».
>
> La règle existe alors deux fois. Le jour où le budget passe à 600 min, une seule copie change, et la pointeuse refuse ce que le domaine accepte.
>
> Moyen de détection : un adaptateur ne contient que des conversions de format ; toute comparaison au budget vit dans `WorkOrder`.

> **Piège n°2** : convertir avec un nombre à virgule flottante tronqué. L'ancien adaptateur de paiement de ce cours calculait `int(montant_euros * 100)`.
>
> Or `0.29 * 100` vaut `28.999999999999996` en virgule flottante, et `int` tronque : 0,29 € devenait 28 centimes.
>
> Moyen de détection : lire les nombres décimaux avec `Decimal`, puis vérifier que le résultat est entier, comme `to_duration` à la règle 1.

> **Piège n°3** : confondre les patrons qui se ressemblent. Décorateur et procuration ont la même structure ; adaptateur et façade enveloppent tous deux.
>
> Le nom choisi trompe alors le lecteur sur l'intention du code.
>
> Moyen de détection : demander « l'interface change-t-elle ? » (adaptateur : oui ; décorateur, procuration : non) et « combien d'objets derrière ? » (façade : plusieurs).

> **Piège n°4** : partager un poids-mouche modifiable. Un développeur écrit `line.part_type.unit_price_cents = 0` pour solder une seule ligne de joints.
>
> Les 100 lignes de joints passent toutes à 0 €, car elles partagent le même objet.
>
> Moyen de détection : tout poids-mouche est un `@dataclass(frozen=True)` ; une affectation lève alors `FrozenInstanceError`.

# Exercices corrigés

Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Adapter la pointeuse

La pointeuse exporte, pour le bon `WO-2026-014`, quatre lignes : « 1,5 », « 2,5 », « 2 » et « 0,01 » heure. Le domaine attend des `Duration` en minutes entières.

1. Traduisez chaque ligne en minutes avec $d = h \times 60$.
2. Dites quelles lignes l'adaptateur accepte, et pourquoi.
3. Donnez le total des lignes acceptées et le reste sur le budget de 480 min.

**Solution.**

Les trois premières lignes donnent 90, 150 et 120 min. La dernière donne $0{,}01 \times 60 = 0{,}6$ min, qui n'est pas un nombre entier de minutes : l'adaptateur la refuse et la signale.

Le total accepté vaut 360 min, et il reste 120 min sur le budget. Le refus de « 0,01 » est une erreur de **format**, pas une règle du budget : il a sa place dans l'adaptateur.

::: demonstration

**Données.** Heures $h_1 = 1{,}5$ ; $h_2 = 2{,}5$ ; $h_3 = 2$ ; $h_4 = 0{,}01$ ; budget $B = 480$ min.

**On cherche.** Les durées $d_i$, les lignes acceptées, le total $T$ et le reste $B - T$.

**Raisonnement.** Démonstration directe : on applique la conversion à chaque ligne, puis le critère d'entier de la règle 1.

**Étape 1, conversion.** Une heure vaut 60 minutes, donc $d_i = h_i \times 60$.

:::: calcul Conversion des quatre lignes
- [3] Première ligne : $d_1 = 1{,}5 \times 60 = 90$ min.
- [4] On décompose : $1{,}5 \times 60 = 1 \times 60 + 0{,}5 \times 60 = 60 + 30 = 90$.
- [3] Deuxième ligne : $d_2 = 2{,}5 \times 60 = 150$ min.
- [4] On décompose : $2{,}5 \times 60 = 2 \times 60 + 0{,}5 \times 60 = 120 + 30 = 150$.
- [3] Troisième ligne : $d_3 = 2 \times 60 = 120$ min.
- [3] Quatrième ligne : $d_4 = 0{,}01 \times 60 = 0{,}6$ min.
- [4] Or $0 < 0{,}6 < 1$ : $d_4$ n'est pas un entier, donc l'adaptateur lève une erreur de format.
- [2] Lignes acceptées : $d_1 = 90$, $d_2 = 150$, $d_3 = 120$ min.
- [1] Résultat : trois lignes acceptées, une refusée.

::::

**Étape 2, total et reste.** On additionne les durées acceptées, puis on retranche du budget.

:::: calcul Total et reste
- [3] Somme des durées acceptées : $T = d_1 + d_2 + d_3$.
- [4] Application numérique : $T = 90 + 150 + 120 = 240 + 120 = 360$ min.
- [4] Contrôle de l'invariant : $360 \leq 480$, donc la racine accepte les trois ajouts.
- [1] Résultat :

  $$B - T = 480 - 360 = 120 \text{ min}$$

::::

**Conclusion.** L'adaptateur traduit 90, 150 et 120 min et refuse 0,01 h ; le total est de 360 min, et il reste 120 min sur le budget.

:::

```python run
from dataclasses import dataclass
from decimal import Decimal

MINUTES_PER_HOUR = 60
BUDGET_MINUTES = 480
EXPORTED_HOURS = ("1,5", "2,5", "2", "0,01")


@dataclass(frozen=True)
class Duration:
    minutes: int


def to_duration(hours_text):
    minutes = Decimal(hours_text.replace(",", ".")) * MINUTES_PER_HOUR
    if minutes != minutes.to_integral_value():
        shown = str(minutes.normalize()).replace(".", ",")
        raise ValueError(f"{hours_text} h donne {shown} min")
    return Duration(int(minutes))


accepted = []
for text in EXPORTED_HOURS:
    try:
        accepted.append(to_duration(text))
    except ValueError as error:
        print("Ligne refusée :", error)
total = sum(d.minutes for d in accepted)
print("Acceptées :", [d.minutes for d in accepted], "min")
print(f"Total {total} min ; reste {BUDGET_MINUTES - total} min")
```

## Exercice 2 — Combien de classes sans pont ?

La GMAO doit envoyer trois messages (avis de clôture, alerte de budget, rappel de révision) sur quatre canaux (e-mail, SMS, tablette, imprimante de l'atelier).

1. Comptez les classes à écrire avec une sous-classe par couple, puis avec un pont.
2. Démontrez que, pour $m \geq 2$ messages et $n \geq 2$ canaux, le pont ne demande jamais plus de classes : $m + n \leq m \times n$.
3. On ajoute un cinquième canal. Combien de classes nouvelles dans chaque solution ?

**Solution.**

Sans pont, il faut $3 \times 4 = 12$ sous-classes ; avec un pont, $3 + 4 = 7$ classes. Un cinquième canal coûte 3 nouvelles sous-classes sans pont, une par message, et 1 seule classe avec le pont.

L'inégalité $m + n \leq m \times n$ vient d'un produit de deux facteurs au moins égaux à 1.

::: demonstration

**Données.** $m = 3$ messages, $n = 4$ canaux ; dans le cas général, $m \geq 2$ et $n \geq 2$ entiers.

**On cherche.** Les deux comptes, une preuve de $m + n \leq m \times n$, puis le coût d'un canal de plus.

**Raisonnement.** Démonstration directe : on part d'un produit positif connu et on le développe jusqu'à l'inégalité cherchée.

**Étape 1, les comptes.** Une sous-classe par couple (message, canal) donne $m \times n$ classes ; le pont écrit chaque axe une fois, soit $m + n$ classes.

:::: calcul Comptes pour 3 messages et 4 canaux
- [3] Sans pont, une classe par couple : $m \times n = 3 \times 4 = 12$.
- [3] Avec le pont, chaque axe une fois : $m + n = 3 + 4 = 7$.
- [4] Écart entre les deux solutions : $12 - 7 = 5$ classes de moins.
- [1] Résultat : 12 classes sans pont, 7 avec.

::::

**Étape 2, le cas général.** On part de $m \geq 2$ et $n \geq 2$ et on développe un produit.

:::: calcul Preuve de m + n ≤ m × n
- [3] On retranche 1 aux deux hypothèses : $m - 1 \geq 1$ et $n - 1 \geq 1$.
- [4] Le produit de deux nombres au moins égaux à 1 est au moins égal à 1 :

  $$(m - 1)(n - 1) \geq 1$$

- [3] On développe le membre de gauche par double distributivité :

  $$mn - m - n + 1 \geq 1$$

- [4] On retranche 1 aux deux membres :

  $$mn - m - n \geq 0$$

- [4] On ajoute $m + n$ aux deux membres ; le sens de l'inégalité ne change pas.
- [1] Résultat :

  $$m + n \leq m \times n$$

::::

**Étape 3, un canal de plus.** On passe de $n = 4$ à $n = 5$.

:::: calcul Coût d'un cinquième canal
- [3] Sans pont : $3 \times 5 - 3 \times 4 = 15 - 12 = 3$ nouvelles classes.
- [4] Ce nombre vaut $m = 3$ : il faut une sous-classe par message existant.
- [3] Avec le pont : $(3 + 5) - (3 + 4) = 8 - 7 = 1$ nouvelle classe.
- [1] Résultat : 3 classes sans pont, 1 avec.

::::

**Conclusion.** Il faut 12 classes sans pont et 7 avec ; pour $m \geq 2$ et $n \geq 2$, $m + n \leq m \times n$. Un cinquième canal coûte 3 classes sans pont et 1 seule avec.

:::

```python run
from itertools import product

MESSAGES = ("avis de clôture", "alerte de budget", "rappel de révision")
CHANNELS = ("e-mail", "SMS", "tablette", "imprimante")
EXTRA_CHANNEL = "radio"
MAX_SIZE = 20


def without_bridge(messages, channels):
    return len(list(product(messages, channels)))


def with_bridge(messages, channels):
    return len(messages) + len(channels)


print("Sans pont :", without_bridge(MESSAGES, CHANNELS), "classes")
print("Avec pont :", with_bridge(MESSAGES, CHANNELS), "classes")
more = CHANNELS + (EXTRA_CHANNEL,)
print("Canal en plus, sans pont :",
      without_bridge(MESSAGES, more) - without_bridge(MESSAGES, CHANNELS))
print("Canal en plus, avec pont :",
      with_bridge(MESSAGES, more) - with_bridge(MESSAGES, CHANNELS))
holds = all(m + n <= m * n
            for m in range(2, MAX_SIZE) for n in range(2, MAX_SIZE))
print("m + n <= m × n pour 2 <= m, n < 20 :", "oui" if holds else "non")
```

## Exercice 3 — La gamme de révision dans le bon (exercice pivot : composite et invariant du budget)

Le bon `WO-2026-014` reçoit la gamme de révision de la règle 4 : groupe « Circuit hydraulique » (vidange 90 min, joints 150 min) et tâche « Contrôle de sécurité » (120 min). On propose ensuite d'ajouter un groupe « Graissage » : axes 60 min, glissières 120 min.

1. Démontrez que la durée d'un groupe, quelle que soit sa profondeur, est la somme des durées de ses feuilles.
2. Calculez la durée de la révision, puis celle du graissage.
3. La racine `WorkOrder` accepte-t-elle le graissage ? Écrivez trois tests.

**Solution.**

La révision dure 360 min et le graissage 180 min. La racine compare $360 + 180 = 540$ min au budget de 480 min : elle refuse le graissage, et le bon reste à 360 min.

La racine n'a pas besoin de savoir si elle reçoit une tâche simple ou un groupe : elle appelle `duration()`, comme le composite le permet.

::: demonstration

**Données.** Budget $B = 480$ min ; feuilles de 90, 150 et 120 min dans la révision ; feuilles de 60 et 120 min dans le graissage.

**On cherche.** Une preuve que $D(G)$ est la somme des feuilles de $G$, puis $D(\text{révision})$, $D(\text{graissage})$ et la décision de la racine.

**Raisonnement.** Démonstration par récurrence sur la profondeur $k$ de l'arbre, avec la propriété $P(k)$ : « pour tout arbre de profondeur au plus $k$, $D$ vaut la somme des durées de ses feuilles ».

**Étape 1, initialisation.** Un arbre de profondeur 0 est une feuille seule. Sa durée est la sienne, qui est la somme de ses feuilles, réduite à elle-même. Donc $P(0)$ est vraie.

**Étape 2, hérédité.** Supposons que $P(k)$ est vraie. Soit $G$ un groupe de profondeur $k + 1$, d'enfants $e_1, \dots, e_n$ ; chaque enfant est de profondeur au plus $k$.

:::: calcul Hérédité
- [3] Par définition du composite (règle 4) :

  $$D(G) = D(e_1) + \dots + D(e_n)$$

- [3] Par hypothèse de récurrence, chaque $D(e_i)$ est la somme $S_i$ des feuilles de $e_i$.
- [4] Les feuilles de $G$ sont exactement les feuilles de ses enfants, chacune comptée une fois, car un arbre ne partage aucun nœud.
- [4] On remplace chaque $D(e_i)$ par $S_i$ dans la définition.
- [1] Résultat : $D(G) = S_1 + \dots + S_n$, la somme des feuilles de $G$ ; donc $P(k + 1)$ est vraie.

::::

**Étape 3, conclusion de la récurrence.** $P(0)$ est vraie, et $P(k)$ entraîne $P(k + 1)$. Alors $P(k)$ est vraie pour tout entier $k \geq 0$.

**Étape 4, application numérique.** On additionne les feuilles, puis on applique l'invariant de la racine.

:::: calcul Durées et décision de la racine
- [3] Révision, somme des feuilles : $D(\text{révision}) = 90 + 150 + 120$.
- [4] On calcule de gauche à droite : $90 + 150 = 240$, puis $240 + 120 = 360$ min.
- [3] Graissage, somme des feuilles : $D(\text{graissage}) = 60 + 120 = 180$ min.
- [3] Nouveau total si on l'ajoute : $T + D(\text{graissage}) = 360 + 180 = 540$ min.
- [4] On compare au budget : $540 > 480$, donc la racine refuse ; le total reste 360 min.
- [1] Résultat :

  $$T = 360 \text{ min}, \quad B - T = 480 - 360 = 120 \text{ min}$$

::::

**Conclusion.** Par récurrence, la durée d'un groupe est la somme de ses feuilles. La révision dure 360 min et le graissage 180 min ; la racine refuse le graissage, car $540 > 480$, et il reste 120 min.

:::

```python run
from dataclasses import dataclass

BUDGET_MINUTES = 480
EXPECTED_REVISION = 360
EXPECTED_GREASING = 180


@dataclass(frozen=True)
class Operation:
    label: str
    minutes: int

    def duration(self):
        return self.minutes


@dataclass(frozen=True)
class TaskGroup:
    label: str
    children: tuple

    def duration(self):
        return sum(child.duration() for child in self.children)


class BudgetExceededError(Exception):
    """The task would exceed the work order budget."""


class WorkOrder:
    def __init__(self, order_id, budget_minutes):
        self.order_id = order_id
        self.budget_minutes = budget_minutes
        self.total_minutes = 0

    def add_task(self, task):
        new_total = self.total_minutes + task.duration()
        if new_total > self.budget_minutes:
            raise BudgetExceededError(f"{new_total} min")
        self.total_minutes = new_total


REVISION = TaskGroup("Révision", (
    TaskGroup("Circuit hydraulique", (
        Operation("Vidange", 90), Operation("Joints", 150))),
    Operation("Contrôle de sécurité", 120)))
GREASING = TaskGroup("Graissage", (
    Operation("Axes", 60), Operation("Glissières", 120)))


def make_order():
    order = WorkOrder("WO-2026-014", BUDGET_MINUTES)
    order.add_task(REVISION)
    return order


def test_revision_lasts_sum_of_leaves():
    assert REVISION.duration() == EXPECTED_REVISION


def test_greasing_lasts_sum_of_leaves():
    assert GREASING.duration() == EXPECTED_GREASING


def test_greasing_is_refused():
    order = make_order()
    try:
        order.add_task(GREASING)
    except BudgetExceededError:
        assert order.total_minutes == EXPECTED_REVISION
    else:
        raise AssertionError("540 min auraient dû être refusées")


TESTS = (test_revision_lasts_sum_of_leaves,
         test_greasing_lasts_sum_of_leaves, test_greasing_is_refused)
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis")
total = make_order().total_minutes
print(f"Total {total} min ; reste {BUDGET_MINUTES - total} min")
```

# Ce qu'il faut retenir

- Un patron structurel dit comment assembler des objets ; il repose sur la composition et sur une interface commune, écrite avec `typing.Protocol`.

- L'adaptateur change l'interface : il traduit un logiciel étranger vers le port du domaine, sans règle métier.

- Le décorateur et la procuration gardent l'interface : le premier ajoute un comportement, la seconde contrôle l'accès.

- La façade donne une seule porte à plusieurs objets ; elle orchestre, elle ne décide pas.

- Le composite traite feuilles et groupes de la même façon :

  - $\boldsymbol{D(G) = \sum D(e_i)}$, ici $\boldsymbol{90 + 150 + 120 = 360}$ min

- Le pont remplace $m \times n$ sous-classes par $m + n$ classes ; le poids-mouche partage un état commun, obligatoirement immuable.

# Récapitulatif / antisèche

| Ce que je veux faire | Patron | Section |
|---|---|---|
| Brancher un logiciel au format étranger | adaptateur | Règle 1, exercice 1 |
| Ajouter un journal sans toucher au magasin | décorateur | Règle 2 |
| Éviter des appels lents répétés | procuration de cache | Règle 2 |
| Clore un bon en un seul appel | façade | Règle 3 |
| Calculer la durée d'une gamme en sous-tâches | composite | Règle 4, exercice 3 |
| Croiser messages et canaux sans tout multiplier | pont | Règle 5, exercice 2 |
| Partager le libellé et le prix d'une pièce | poids-mouche | Règle 6 |
| Distinguer décorateur et procuration | regarder l'intention | Règle 2, piège 3 |
| Lire « 1,5 » h sans erreur d'arrondi | `Decimal`, puis contrôle d'entier | Piège 2 |

# Ressources et liens

- [Refactoring.Guru : les patrons de conception structurels (en français)](https://refactoring.guru/fr/design-patterns/structural-patterns)
- [Refactoring.Guru : Adaptateur](https://refactoring.guru/fr/design-patterns/adapter)
- [Refactoring.Guru : Décorateur](https://refactoring.guru/fr/design-patterns/decorator)
- [Refactoring.Guru : Procuration](https://refactoring.guru/fr/design-patterns/proxy)
- [Refactoring.Guru : Composite](https://refactoring.guru/fr/design-patterns/composite)
- [Refactoring.Guru : Pont](https://refactoring.guru/fr/design-patterns/bridge)
- [Gamma, Helm, Johnson et Vlissides, *Design Patterns* (InformIT, Addison-Wesley)](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610)
- [Documentation Python : `typing`, protocoles](https://docs.python.org/fr/3/library/typing.html)
- [Documentation Python : `decimal`, arithmétique décimale](https://docs.python.org/fr/3/library/decimal.html)
- [PEP 318 : les décorateurs de fonctions et de méthodes](https://peps.python.org/pep-0318/)
- [PEP 544 : les protocoles, sous-typage structurel](https://peps.python.org/pep-0544/)
