---
id: Timmy-INF-DPA-DPAT-002
titre: "Patrons de conception structurels"
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, ddd, design-patterns, gof, adaptateur, decorateur, facade, composite, procuration, pont, poids-mouche]
metiers: [Automatisme, Développement avec l'IA]
ordre: 2
resume: Une fiche de voyage relie une prise étrangère à votre chargeur, sans modifier ni l'une ni l'autre. Les programmes ont besoin du même genre de pièces. Ce cours présente sept façons d'assembler des objets, comme des emballages ou des boîtes gigognes, pour changer une partie du logiciel sans toucher aux autres.
---

> **Fil rouge Patrons de conception** · **Vient de** : [principes de conception et patrons de création](design-patterns.md), [héritage et polymorphisme](../python/poo-heritage-polymorphisme.md) · **Sert à** : [patrons comportementaux](design-patterns-comportementaux.md), [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète » ; apprentissage critique « AC21.03 : Adopter de bonnes pratiques de conception et de programmation » ; ressources R3.04 « Qualité de développement » et R4.01 « Architecture logicielle » ; référentiel du métier : Gamma, Helm, Johnson et Vlissides, *Design Patterns* (1994)

**À la fin de ce cours, vous saurez :**

- reconnaître une enveloppe, et traduire un format étranger (exercices 1 et 2) ;
- empiler deux enveloppes dans le bon ordre (exercice 3) ;
- compter ce que le pont et le partage font gagner (exercices 4 et 5) ;
- mesurer le gain d'un cache et son défaut (exercice 6) ;
- calculer sur un arbre de tâches, et prouver le résultat (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : trois logiciels qui ne parlent pas la même langue

La GMAO (gestion de maintenance assistée par ordinateur) de l'atelier suit le bon de travail `WO-2026-014` de la presse `PRESSE-03`. Son budget est de 480 min. Le domaine compte en minutes entières, avec l'objet-valeur `Duration`.

Autour de lui, trois logiciels existent déjà :

- **La pointeuse.** Elle exporte les temps des techniciens en heures décimales, écrites à la française : « 1,5 », « 2,5 », « 2 ».
- **Le logiciel du magasin.** Il donne le stock d'une pièce détachée (`SparePart`) par un appel réseau lent.
- **Les canaux d'alerte.** Un avis de clôture part par e-mail, par SMS (message court envoyé sur un téléphone) ou sur la tablette du chef d'atelier.

Si le domaine appelait ces logiciels directement, il dépendrait de leurs formats. Un changement de pointeuse obligerait à réécrire l'agrégat `WorkOrder`. Les patrons structurels évitent ce couplage.

::: facile
3 logiciels, 3 langues.
On ajoute des traducteurs.
Le cœur du programme garde sa langue.
:::

## Patron de conception et patron structurel

Un **patron de conception** (*design pattern*) est une solution éprouvée à un problème de conception qui revient souvent. On lui donne un nom, une intention et une structure. Le [cours précédent](design-patterns.md) a présenté le livre fondateur, publié en 1994 par Gamma, Helm, Johnson et Vlissides, surnommés le « Gang of Four » (GoF).

Ce livre range 23 patrons en trois familles : 5 de création, 7 de structure et 11 de comportement. On vérifie le compte : $5 + 7 + 11 = 23$.

Un **patron structurel** décrit comment assembler des classes et des objets pour former une structure plus grande. Il garde cette structure souple : on peut changer une pièce sans toucher aux autres.

::: facile
Créer, c'est fabriquer les briques.
Structurer, c'est les assembler.
:::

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

::: facile
L'enveloppe est un emballage.
Elle reçoit l'appel, puis le passe à l'objet.
:::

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

Quatre de ces patrons enveloppent. Voici ce qui les distingue.

![Quatre enveloppes : l'adaptateur change la forme de la prise, le décorateur garde la prise et ajoute un journal, la procuration garde la prise et contrôle l'accès, la façade offre une prise pour trois objets](img/dps-enveloppes.svg)

**Sur le schéma.**

- **Prise différente.** L'adaptateur : la forme d'entrée et la forme de sortie ne sont pas les mêmes.
- **Même prise.** Le décorateur ajoute, la procuration contrôle.
- **Plusieurs objets.** La façade cache trois services derrière une porte.
- **Interprétation.** Deux questions suffisent : « la prise change-t-elle ? » et « combien d'objets derrière ? ».

> **À retenir** : ces patrons changent ce qui entoure un objet, jamais l'objet lui-même.

::: facile
Traduire : adaptateur.
Ajouter : décorateur.
Garder la porte : procuration.
Regrouper : façade.
:::

# Les règles et les outils

Chaque programme de cette partie est autonome. Les classes du domaine (`Duration`, `WorkOrder`) n'importent rien de l'infrastructure ; seules les enveloppes connaissent les logiciels extérieurs.

## Règle 1 : traduire vers le port du domaine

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

::: facile
La pointeuse dit « 1,5 heure ».
L'adaptateur dit « 90 minutes ».
:::

## Règle 2 : envelopper sans changer l'interface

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

::: facile
Le journal note la question, puis la transmet.
Le cache répond s'il connaît déjà la réponse.
:::

## Règle 3 : offrir une seule porte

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

::: facile
1 seul bouton : « clore ».
Derrière, 4 choses se font dans l'ordre.
:::

## Règle 4 : traiter pareil une feuille et un groupe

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

![Arbre de la révision : la racine vaut 360 min, somme du circuit hydraulique, 240 min, et du contrôle, 120 min ; le circuit est la somme de 90 et 150 min](img/dps-arbre.svg)

**Sur le schéma.**

- **Feuilles vertes.** Elles connaissent leur durée.
- **Groupes bleus.** Ils additionnent les réponses de leurs enfants.
- **Interprétation.** Le total de la racine, 360 min, est aussi la somme directe des trois feuilles.

::: demonstration La durée d'un groupe est la somme de ses feuilles

**Données.** Une feuille a sa propre durée. La durée d'un groupe est la somme des durées de ses enfants. Notons $S(x)$ la somme des feuilles contenues dans $x$.

**On cherche.** Une preuve que $D(x) = S(x)$ pour tout élément $x$, quelle que soit la profondeur de l'arbre.

**Raisonnement.** Démonstration par récurrence sur la construction de l'arbre : les feuilles d'abord, puis les groupes.

:::: calcul Des feuilles vers la racine
- [4] **Feuille.** Elle ne contient qu'elle-même, donc $D(x) = S(x)$.
- [3] **Groupe.** Soit $G$ un groupe d'enfants $e_1, \dots, e_n$, qui vérifient déjà la propriété :

  $$D(G) = D(e_1) + \dots + D(e_n) = S(e_1) + \dots + S(e_n)$$

- [4] Chaque feuille de $G$ se trouve dans un enfant, et un seul. La somme de droite compte donc chaque feuille une fois.
- [1] La propriété passe des enfants au groupe :

  $$D(G) = S(G)$$

::::

**Conclusion.** La durée totale ne dépend que des feuilles, pas de la façon de les grouper (même unité que les feuilles, ici la min).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 221](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : « Principle of Structural Induction ».

:::

::: facile
Un carton pèse ce que pèse son contenu.
Même s'il contient d'autres cartons.
:::

## Règle 5 : séparer deux axes qui varient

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

**Le pont est-il toujours plus court ?** Oui, dès que chaque axe a au moins deux valeurs.

::: demonstration Le pont ne demande jamais plus de classes

**Données.** $m$ messages et $n$ canaux, avec $m \geq 2$ et $n \geq 2$. Sans pont, une classe par couple, soit $m\,n$ classes. Avec un pont, $m + n$ classes.

**On cherche.** Une preuve de $m + n \leq m\,n$.

**Raisonnement.** Démonstration directe : on part d'un produit de deux facteurs au moins égaux à 1.

:::: calcul Développer un produit
- [3] Comme $m - 1 \geq 1$ et $n - 1 \geq 1$, leur produit vérifie :

  $$(m - 1)(n - 1) \geq 1$$

- [4] On développe :

  $$m\,n - m - n + 1 \geq 1$$

- [1] On retranche 1, puis on ajoute $m + n$ aux deux membres :

  $$m\,n \geq m + n$$

::::

**Conclusion.** Le pont est au moins aussi économe dès deux messages et deux canaux (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 657](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : « Product Rule », pour le nombre de couples.

:::

::: facile
D'un côté, ce que l'on dit.
De l'autre, comment on l'envoie.
On branche l'un sur l'autre.
:::

## Règle 6 : partager l'état commun et le figer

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

::: facile
300 boîtes, 3 modèles d'étiquettes.
On colle un renvoi vers l'étiquette commune.
:::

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

**Étape 1, lire la pointeuse.** L'adaptateur reçoit « 1,5 », « 2,5 » et « 2 » heures. Il applique $d = h \times 60$ à chaque ligne :

$$1{,}5 \times 60 = 90 \qquad 2{,}5 \times 60 = 150 \qquad 2 \times 60 = 120$$

**Étape 2, noter les interventions.** Le service d'application transmet chaque durée à la racine `WorkOrder`, qui vérifie le budget. Elle accepte les trois durées :

$$T = 90 + 150 + 120 = 360 \leq 480$$

**Étape 3, refuser le dépassement.** Plus tard, la pointeuse envoie « 3 » heures. L'adaptateur traduit sans juger : $3 \times 60 = 180$ min. C'est la racine `WorkOrder`, gardienne du budget, qui refuse la demande, car $360 + 180 = 540 > 480$.

**Étape 4, vérifier le stock.** Avant la clôture, la tablette lit trois fois le stock de joints. Le décorateur note les trois lectures ; la procuration n'appelle le magasin qu'une fois et rend $12 - 4 = 8$ joints disponibles.

**Étape 5, clore.** La tablette appelle `close_order` sur la façade. Le bon publie `WorkOrderClosed` avec 360 min. L'avis de clôture part par SMS, grâce au pont.

**Ce que cela représente.**

- **Données.** Heures exportées $h = 1{,}5$ ; $2{,}5$ ; $2$ ; puis $3$ ; budget $B = 480$ min.
- **Méthode.** Conversion, puis cumul et contrôle :

  $$T = 90 + 150 + 120 = 360 \text{ min}$$

  $$T + 180 = 540 > 480$$

- **Résultat.** $T = 360$ min, reste $B - T = 480 - 360 = 120$ min, un avis de clôture envoyé.
- **Interprétation.** Chaque patron a fait une seule chose ; la règle du budget est restée dans la racine.

# Pièges classiques

> **Piège classique** : mettre une règle du métier dans l'adaptateur. **Copie fautive :** « la pointeuse refuse au-delà de 480 min. » **Diagnostic :** la règle existe deux fois. Le jour où le budget change, une seule copie est corrigée. **Correction :** l'adaptateur convertit ; toute comparaison au budget vit dans `WorkOrder`.

> **Piège n°2** : tronquer un nombre à virgule. **Copie fautive :** « `int(0.29 * 100)` donne 29 centimes. » **Diagnostic :** l'ordinateur calcule `28.999999999999996`, et `int` rend 28. **Correction :** lire le nombre avec `Decimal`, puis vérifier que le résultat est entier (règle 1).

> **Piège n°3** : confondre les enveloppes. **Copie fautive :** « c'est un décorateur, puisqu'il enveloppe. » **Diagnostic :** les quatre enveloppent. **Correction :** l'interface change : adaptateur. Elle reste : décorateur s'il ajoute, procuration s'il contrôle. Plusieurs objets derrière : façade.

> **Piège n°4** : partager un objet modifiable. **Copie fautive :** « `line.part_type.unit_price_cents = 0` pour solder une ligne. » **Diagnostic :** les 100 lignes de joints passent à 0 €. **Correction :** un poids-mouche est toujours figé, avec `@dataclass(frozen=True)`.

> **Piège n°5** : faire confiance à un cache pour toujours. **Copie fautive :** « le stock est en mémoire, plus besoin du magasin. » **Diagnostic :** le stock a changé depuis (exercice 6). **Correction :** donner une durée de vie à la réponse, et interroger le magasin avant de réserver.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les enveloppes de la vie courante

**Difficulté : 1/5**

**Énoncé.** Associez chaque situation à un patron : adaptateur, décorateur, procuration, façade, composite.

1. Une fiche de voyage permet de brancher un rasoir français au Royaume-Uni.
2. À l'hôtel, un seul appel à l'accueil réserve le taxi, le restaurant et le réveil.
3. Un carton de déménagement contient des livres et d'autres cartons. On demande son poids.
4. À l'entrée d'une salle, un gardien vérifie le badge avant d'ouvrir la même porte.
5. On ajoute une sonnette à un vélo. Il se conduit comme avant.

**Solution**

| Situation | Patron | Indice |
|---|---|---|
| 1. La fiche de voyage | adaptateur | la forme de la prise change |
| 2. L'accueil de l'hôtel | façade | une porte, plusieurs services derrière |
| 3. Le carton | composite | un carton peut contenir des cartons |
| 4. Le gardien | procuration | même porte, mais l'accès est contrôlé |
| 5. La sonnette | décorateur | même vélo, un service en plus |

## Exercice 2 — Adapter la pointeuse

**Difficulté : 2/5**

**Énoncé.** La pointeuse exporte quatre lignes : « 1,5 », « 2,5 », « 2 » et « 0,01 » heure. Le domaine attend un nombre entier de minutes. Le budget du bon est de 480 min.

1. Traduisez chaque ligne en minutes.
2. Quelles lignes l'adaptateur accepte-t-il ?
3. Donnez le total accepté et le reste.
4. Pourquoi l'adaptateur a-t-il le droit de refuser une ligne, alors qu'il ne doit contenir aucune règle du métier ?

**Solution**

:::: calcul Conversion, total et reste
- [3] Avec $h$ en heures et $d$ en minutes, $d = 60\,h$. Une ligne est acceptée si $d$ est entier.
- [2] On obtient $60 \times 1{,}5 = 90$ ; $60 \times 2{,}5 = 150$ ; $60 \times 2 = 120$ ; $60 \times 0{,}01 = 0{,}6$.
- [4] Les trois premières durées sont entières. La quatrième ne l'est pas : elle est refusée.
- [2] Le total vaut $90 + 150 + 120 = 360$ min.
- [1] Le reste vaut :

  $$R = B - T = 480 - 360 = 120 \text{ min}$$

::::

**Le droit de refuser.** Une durée de 0,6 min ne peut pas s'écrire dans la langue du domaine. C'est un problème de **format**, donc de traduction. Dépasser 480 min serait une affaire de **règle** : le domaine s'en charge.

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
## Exercice 3 — Quel paquet autour de l'autre ?

**Difficulté : 2/5**

**Énoncé.** La tablette lit le stock cinq fois : joint, joint, roulement, joint, roulement. On dispose du journal (décorateur) et du cache (procuration) de la règle 2.

1. **Montage A** : le journal est dehors, le cache dedans. Combien de lignes de journal ? Combien d'appels au magasin ?
2. **Montage B** : le cache est dehors, le journal dedans. Mêmes questions.
3. Le chef veut savoir quelles pièces les techniciens consultent le plus. Quel montage choisir ?
4. Généralisez pour $L$ lectures de $k$ pièces différentes.

**Solution**

:::: calcul Lignes de journal et appels au magasin
- [3] Le cache ne laisse passer que la première lecture de chaque pièce, soit $k$ lectures sur $L$.
- [4] Montage A : le journal voit tout, donc $J_A = L$. Montage B : il ne voit que ce que le cache laisse passer, donc $J_B = k$.
- [2] Ici $L = 5$ et $k = 2$ : cinq lignes avec A, deux lignes avec B.
- [1] Dans les deux montages, le nombre d'appels au magasin est le même :

  $$M = k = 2$$

::::

![Deux montages : à gauche le journal dehors voit cinq lectures et le magasin deux ; à droite le cache dehors ne laisse que deux lectures au journal et au magasin](img/dps-ordre.svg)

**Sur le schéma.**

- **Montage A.** Cinq flèches arrivent au journal, deux au magasin.
- **Montage B.** Le cache arrête trois lectures avant le journal.
- **Interprétation.** Chaque enveloppe ne voit que ce que l'enveloppe du dehors lui transmet.

**Le choix.** Le montage A : il note toutes les consultations. Le montage B servirait à surveiller la charge du magasin.

```python run
READS = ("joint", "joint", "roulement", "joint", "roulement")


def with_log(inner, journal):
    def read(part):
        journal.append(part)
        return inner(part)
    return read


def with_cache(inner):
    memory = {}

    def read(part):
        if part not in memory:
            memory[part] = inner(part)
        return memory[part]
    return read


def run(log_outside):
    calls, journal = [], []

    def warehouse(part):
        calls.append(part)
        return 8

    if log_outside:
        read = with_log(with_cache(warehouse), journal)
    else:
        read = with_cache(with_log(warehouse, journal))
    for part in READS:
        read(part)
    return len(journal), len(calls)


for label, log_outside in (("A", True), ("B", False)):
    lines, calls = run(log_outside)
    print(f"Montage {label} : {lines} lignes de journal, "
          f"{calls} appels au magasin")
```

## Exercice 4 — Combien de classes sans pont ?

**Difficulté : 3/5**

**Énoncé.** La GMAO envoie trois messages (avis de clôture, alerte de budget, rappel de révision) sur quatre canaux (e-mail, SMS, tablette, imprimante).

1. Comptez les classes à écrire avec une sous-classe par couple, puis avec un pont.
2. On ajoute un cinquième canal. Combien de classes nouvelles dans chaque solution ?
3. Avec un seul message et quatre canaux, le pont fait-il gagner des classes ?

**Solution**

:::: calcul Nombre de classes
- [3] Pour $m$ messages et $n$ canaux :

  $$C_1 = m\,n \qquad C_2 = m + n$$

- [2] Ici $C_1 = 3 \times 4 = 12$ classes sans pont, et $C_2 = 3 + 4 = 7$ avec.
- [4] Un canal de plus ajoute $m = 3$ classes sans pont : une par message. Avec le pont, il en ajoute une seule.
- [2] Avec un seul message, $C_1 = 1 \times 4 = 4$ et $C_2 = 1 + 4 = 5$ : le pont coûte une classe de plus.
- [1] Pour trois messages et quatre canaux, le gain est :

  $$C_1 - C_2 = 12 - 7 = 5 \text{ classes}$$

::::

**Un seul message.** Il n'y a qu'un axe qui varie : le pont ne sert à rien. La règle 5 demande au moins deux messages et deux canaux.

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
## Exercice 5 — La mémoire du magasin

**Difficulté : 3/5**

**Énoncé.** Le magasin a $N$ lignes de stock et $k = 3$ types de pièces. La fiche d'un type (libellé, prix, photo) occupe $a = 200$ octets. L'emplacement et la quantité d'une ligne occupent $b = 40$ octets. Un renvoi vers une fiche occupe $r = 8$ octets.

1. Exprimez la mémoire $M_1$ si chaque ligne recopie la fiche, puis $M_2$ avec un poids-mouche.
2. Calculez pour $N = 300$. Par combien la mémoire est-elle divisée ?
3. À partir de combien de lignes le poids-mouche est-il rentable ?

**Solution**

:::: calcul Mémoire avec et sans partage
- [3] Sans partage, chaque ligne porte tout. Avec partage, elle porte un renvoi, et les $k$ fiches existent une fois :

  $$M_1 = N\,(a + b) \qquad M_2 = N\,(b + r) + k\,a$$

- [2] Pour $N = 300$ : $M_1 = 300 \times 240 = 72\,000$ octets et $M_2 = 300 \times 48 + 600 = 15\,000$ octets.
- [2] La mémoire est divisée par $72\,000 / 15\,000 = 4{,}8$.
- [4] Le partage est rentable si $M_2 < M_1$. On retire $N\,b$ des deux côtés : $N\,r + k\,a < N\,a$.
- [1] On isole $N$, avec $a > r$ :

  $$N > \frac{k\,a}{a - r} = \frac{600}{192} \approx 3{,}1$$

::::

![Mémoire selon le nombre de lignes : la droite sans partage part de zéro et monte vite, la droite avec partage part de 600 octets et monte lentement ; elles se croisent entre trois et quatre lignes](img/dps-memoire.svg)

**Sur le graphe.**

- **Droite rouge.** Sans partage : 240 octets de plus par ligne.
- **Droite verte.** Avec partage : 600 octets au départ, puis 48 par ligne.
- **Interprétation.** Le partage gagne dès la quatrième ligne, et l'écart grandit ensuite.

```python run
TYPES, SHEET, PLACE, LINK = 3, 200, 40, 8


def without_sharing(lines):
    return lines * (SHEET + PLACE)


def with_sharing(lines):
    return lines * (PLACE + LINK) + TYPES * SHEET


for lines in (3, 4, 300):
    print(f"{lines} lignes : {without_sharing(lines)} octets sans "
          f"partage, {with_sharing(lines)} avec")
ratio = without_sharing(300) / with_sharing(300)
print(f"Mémoire divisée par {ratio:.1f}".replace(".", ","))
```

## Exercice 6 — Le cache qui ment

**Difficulté : 4/5**

**Énoncé.** Une lecture au magasin dure $t_m = 800$ ms ; dans le cache, $t_c = 2$ ms. On note $p$ la proportion de lectures servies par le cache.

1. Exprimez la durée moyenne $\bar t$ d'une lecture.
2. Le chef veut 100 ms au plus en moyenne. Quelle proportion $p$ faut-il ?
3. À 8 h, le cache range « 8 joints ». À 9 h, un technicien en prend 5. À 10 h, la tablette demande s'il en reste 4. Que répond-elle ? Qui a tort ?
4. On jette chaque valeur du cache après 10 min. La tablette lit la même pièce une fois par minute. Le vœu du chef est-il respecté ? De combien de temps la réponse peut-elle être en retard ?

**Solution**

:::: calcul Durée moyenne et proportion minimale
- [3] Une part $p$ des lectures dure $t_c$, le reste dure $t_m$ :

  $$\bar t = p\,t_c + (1 - p)\,t_m$$

- [4] On développe : $\bar t = t_m - p\,(t_m - t_c)$. Avec la limite $t_\ell$, la condition $\bar t \leq t_\ell$ donne $p\,(t_m - t_c) \geq t_m - t_\ell$.
- [1] Comme $t_m > t_c$, on divise sans changer le sens :

  $$p \geq \frac{t_m - t_\ell}{t_m - t_c} = \frac{700}{798} \approx 0{,}877$$

::::

**À 10 h.** La tablette répond « oui, il en reste 8 ». Il en reste 3. Le magasin a raison ; le cache a gardé une vieille réponse.

:::: calcul Avec une durée de vie de 10 minutes
- [3] Sur 10 lectures, une par minute, la première va au magasin et les 9 suivantes au cache, donc $p = 9 / 10$.
- [2] La durée moyenne vaut $\bar t = 0{,}9 \times 2 + 0{,}1 \times 800 = 81{,}8$ ms.
- [4] On compare : $0{,}9 \geq 0{,}877$, et $81{,}8 \leq 100$. Les deux tests sont d'accord.
- [1] Le vœu du chef est respecté :

  $$\bar t = 81{,}8 \text{ ms}$$

::::

**Le prix à payer.** Une réponse peut avoir jusqu'à 10 min de retard. Pour une consultation, c'est acceptable. Pour réserver une pièce, on interroge le magasin directement.

```python run
SLOW_MS, FAST_MS, LIMIT_MS = 800, 2, 100
LIFETIME_MIN, READS = 10, 600

needed = (SLOW_MS - LIMIT_MS) / (SLOW_MS - FAST_MS)
stored_at, total = None, 0
for minute in range(READS):
    if stored_at is None or minute - stored_at >= LIFETIME_MIN:
        stored_at, cost = minute, SLOW_MS
    else:
        cost = FAST_MS
    total += cost

print(f"Proportion minimale : {needed:.3f}".replace(".", ","))
print(f"Durée moyenne mesurée : {total / READS:.1f} ms".replace(".", ","))
```

## Exercice 7 — La gamme de révision dans le bon (exercice pivot : composite et invariant du budget)

**Difficulté : 5/5**

**Énoncé.** Le bon `WO-2026-014` a un budget de 480 min. On lui ajoute la révision : un groupe « Circuit hydraulique » (vidange 90 min, joints 150 min) et une tâche « Contrôle de sécurité » (120 min). On propose ensuite un groupe « Graissage » : axes 60 min, glissières 120 min.

**Rappel.** La racine de l'[agrégat](../conception-logicielle/entites-objets-valeurs-agregats.md) compare le nouveau total au budget avant d'accepter.

1. Calculez la durée de la révision, puis celle du graissage.
2. La racine accepte-t-elle le graissage entier ? Peut-on ajouter seulement une de ses deux tâches ?
3. On déplace « Joints » du circuit hydraulique vers la racine de la révision. La durée totale change-t-elle ?
4. Par erreur, un groupe est rangé dans lui-même, avec une tâche de 60 min. Démontrez qu'il ne peut pas avoir de durée. Que ferait le programme ?
5. Écrivez trois tests.

**Solution**

:::: calcul Durées et décision de la racine
- [3] La durée d'un groupe est la somme de ses feuilles (règle 4). Un ajout est accepté si $T + D \leq B$.
- [2] Révision : $90 + 150 + 120 = 360$ min, acceptée car $360 \leq 480$.
- [2] Graissage : $60 + 120 = 180$ min. Or $360 + 180 = 540 > 480$ : refusé.
- [4] Une tâche seule : $360 + 60 = 420 \leq 480$ pour les axes, et $360 + 120 = 480 \leq 480$ pour les glissières. Chacune passe, mais pas les deux.
- [1] Après la révision, il reste :

  $$R = 480 - 360 = 120 \text{ min}$$

::::

3. **Non.** Les feuilles sont les mêmes, donc leur somme aussi. On peut ranger les tâches autrement sans refaire le calcul.
4. **La preuve.** On suppose que cette durée existe.

::: demonstration

**Données.** Un groupe $G$ contient une tâche de durée $a = 60$ min et le groupe $G$ lui-même.

**On cherche.** Une preuve qu'aucun nombre ne peut être la durée de $G$.

**Raisonnement.** Démonstration par l'absurde : supposons que $D(G)$ existe.

:::: calcul Une durée impossible
- [3] La durée d'un groupe est la somme de celles de ses enfants :

  $$D(G) = a + D(G)$$

- [4] On retranche $D(G)$ des deux côtés : $0 = a$.
- [1] Or $a = 60$. C'est une contradiction :

  $$0 = 60$$

::::

**Conclusion.** Le groupe $G$ n'a pas de durée, en min ou dans une autre unité.

:::

**Le programme.** Il appellerait `duration()` sans fin, jusqu'à l'erreur `RecursionError`. Des groupes figés, créés à partir d'enfants qui existent déjà, rendent cette erreur impossible.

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
**Ce que cela représente.**

- **Données.** Budget $B = 480$ min, révision de trois feuilles, graissage de deux feuilles.
- **Méthode.** On additionne les feuilles, puis on teste $T + D \leq B$.
- **Résultat.** $T = 360$ min ; le graissage donnerait $540 > 480$ min, il est refusé.
- **Interprétation.** La racine appelle `duration()` sans savoir si elle reçoit une tâche ou un groupe.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une balance donne des livres anglaises, le programme attend des kilogrammes. Quel patron ?
2. Une enveloppe garde la même interface et vérifie un mot de passe avant de transmettre. Quel patron ?
3. Un dossier contient un fichier de 5 Mo (mégaoctets) et un dossier de deux fichiers de 2 Mo. Quelle est sa taille ?
4. Un éditeur a 5 formes et 4 couleurs. Combien de classes sans pont, puis avec un pont ?
5. Un développeur modifie le prix dans une fiche partagée par 100 lignes.
   - **Question a.** Combien de lignes changent ?
   - **Question b.** Comment l'empêcher ?

**Solution**

1. **Un adaptateur.** À revoir : [Traduire vers le port du domaine](#regle-1-traduire-vers-le-port-du-domaine).
2. **Une procuration.** Elle contrôle l'accès. À revoir : [Envelopper sans changer l'interface](#regle-2-envelopper-sans-changer-l-interface).
3. **Neuf mégaoctets, car $5 + 2 + 2 = 9$.** À revoir : [Une feuille ou un groupe](#regle-4-traiter-pareil-une-feuille-et-un-groupe).
4. **Vingt, puis neuf.** À revoir : [Séparer deux axes](#regle-5-separer-deux-axes-qui-varient).
5. **La fiche est commune.** À revoir : [Partager l'état commun](#regle-6-partager-l-etat-commun-et-le-figer).
   - **Réponse a.** Les 100 lignes.
   - **Réponse b.** Figer la fiche, avec `@dataclass(frozen=True)`.

## L'essentiel

- Un patron structurel assemble des objets autour d'une interface commune.
- L'adaptateur change l'interface. Le décorateur la garde et ajoute un service. La procuration la garde et contrôle l'accès.
- La façade offre une porte pour plusieurs objets ; elle ne décide rien.
- Composite : une feuille et un groupe répondent à la même question. La durée d'un groupe est la somme de ses feuilles :
  - $\boldsymbol{D(G) = \sum D(e_i)}$
- Pont : deux axes séparés s'additionnent au lieu de se multiplier :
  - $\boldsymbol{m + n \leq m\,n}$ dès que $m \geq 2$ et $n \geq 2$
- Poids-mouche : on partage ce qui est commun, à condition de le figer.
- Image mentale : des emballages. L'un change la prise, l'autre ajoute une sonnette, le troisième garde la porte.

# Récapitulatif / antisèche

| Ce que je veux faire | Patron | Section |
|---|---|---|
| Brancher un logiciel au format étranger | adaptateur | Règle 1, exercice 2 |
| Ajouter un journal sans toucher au magasin | décorateur | Règle 2, exercice 3 |
| Éviter des appels lents répétés | procuration de cache | Règle 2, exercice 6 |
| Clore un bon en un seul appel | façade | Règle 3 |
| Calculer la durée d'une gamme en sous-tâches | composite | Règle 4, exercice 7 |
| Croiser messages et canaux sans tout multiplier | pont | Règle 5, exercice 4 |
| Partager le libellé et le prix d'une pièce | poids-mouche | Règle 6, exercice 5 |
| Distinguer les enveloppes | l'interface change-t-elle ? | Piège n°3 |
| Lire « 1,5 » h sans erreur d'arrondi | `Decimal`, puis contrôle d'entier | Piège n°2 |

# Ressources et liens

## Sources du cours

- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 221 pour la preuve sur un arbre, p. 657 pour le nombre de couples.
- [Gamma, Helm, Johnson et Vlissides, *Design Patterns* (InformIT, Addison-Wesley)](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610)
- [PEP 318 : les décorateurs de fonctions et de méthodes](https://peps.python.org/pep-0318/)

## Vidéos et liens

- [Vidéo — Aziz Daaïf : le composite, dossiers et fichiers, pas à pas](https://youtu.be/g3IrmpgWhsk)
- [Vidéo — Le développeur fou : la façade, une interface simple](https://youtu.be/sr9TppgLF7M)
- [Refactoring.Guru : les patrons de conception structurels (en français)](https://refactoring.guru/fr/design-patterns/structural-patterns)
- [Refactoring.Guru : Adaptateur](https://refactoring.guru/fr/design-patterns/adapter) ; [Décorateur](https://refactoring.guru/fr/design-patterns/decorator) ; [Procuration](https://refactoring.guru/fr/design-patterns/proxy) ; [Composite](https://refactoring.guru/fr/design-patterns/composite) ; [Pont](https://refactoring.guru/fr/design-patterns/bridge)
- [Documentation Python : `typing`, protocoles](https://docs.python.org/fr/3/library/typing.html)
- [Documentation Python : `decimal`, arithmétique décimale](https://docs.python.org/fr/3/library/decimal.html)
- [PEP 544 : les protocoles, sous-typage structurel](https://peps.python.org/pep-0544/)
