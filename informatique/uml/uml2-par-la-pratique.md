---
id: Timmy-INF-UML-UPRA-001
titre: "UML 2 : les diagrammes de structure"
niveau: debutant
classe: BAC+1
tags: [but-informatique, uml, ddd, diagramme-de-classes, modelisation, conception]
ordre: 1
resume: UML est un langage graphique normalisé par l'OMG, pas une méthode. Ce cours présente ses quatorze diagrammes, puis détaille les diagrammes de structure sur la GMAO de l'atelier. Classes, associations, multiplicités, composition, agrégation, généralisation, objets et paquets y sont traduits en Python, sans perdre une règle du métier.
---

> **Fil rouge (modélisation UML)** · **Référentiel : OMG (Object Management Group), *Unified Modeling Language* (UML) 2.5.1, décembre 2017 ; Pascal Roques, *UML `2.5` par la pratique*, Eyrolles, 8e édition, 2018** · **Vient de** : [La programmation orientée objet en Python](../python/poo.md) · **Sert à** : [UML 2 : les diagrammes de comportement](uml-diagrammes-comportement.md), [Héritage et polymorphisme](../python/poo-heritage-polymorphisme.md), [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md), [Bases relationnelles et SQL (langage de requêtes structuré)](../bases-de-donnees/bases-relationnelles-sql.md)
>
> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 1 « Développer des applications informatiques simples » ; apprentissage critique « AC11.02 : Élaborer des conceptions simples » ; ressource R2.01 « Développement orienté objets » (semestre 2)

# Ce que la méthode représente

## Le problème : dessiner le logiciel avant de le coder

Une petite et moyenne entreprise (PME) d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le chef d'atelier décrit son métier en une phrase.

« Un bon de travail porte sur une machine. Il regroupe des interventions, chacune faite par un technicien. Le bon a un budget de temps qu'il ne doit pas dépasser. »

Avant d'écrire une ligne de Python, l'équipe doit se mettre d'accord sur ces mots. Combien d'interventions par bon ? Une intervention survit-elle à la suppression de son bon ? Un dessin normalisé répond à ces questions sans ambiguïté.

## UML : un langage, pas une méthode

UML, le langage de modélisation unifié (*Unified Modeling Language*), est un **langage graphique** pour décrire un logiciel. Il fixe la notation : une forme, un trait, un symbole ont un sens précis.

UML n'est **pas une méthode**. Il dit comment dessiner, pas quoi dessiner ni dans quel ordre. La démarche est un autre sujet, résumé dans le [cours sur les diagrammes de comportement](uml-diagrammes-comportement.md).

**Repères historiques.**

- **1995 à 1997.** Grady Booch, James Rumbaugh et Ivar Jacobson fusionnent leurs notations chez Rational.
- **1997.** L'OMG, consortium d'entreprises qui publie des normes, adopte UML `1.1`.
- **2005.** UML 2 refond le langage : fragments d'interaction, nouveaux diagrammes.
- **2011.** UML 2.4.1 ; c'est cette version que reprend la norme internationale 19505 de l'ISO, en 2012.
- **2015 puis 2017.** UML `2.5` simplifie la spécification ; UML 2.5.1, de décembre 2017, est la version en vigueur.

## Les quatorze diagrammes en un tableau

UML 2.5.1 compte quatorze types de diagrammes, rangés en deux familles. Un **diagramme de structure** montre ce que le système **est**, à un instant. Un **diagramme de comportement** montre ce que le système **fait**, au fil du temps.

| Famille | Diagramme | Question à laquelle il répond | Cours |
|---|---|---|---|
| Structure | Classes | Quels concepts, quels liens ? | ce cours |
| Structure | Objets | Quel état à un instant donné ? | ce cours |
| Structure | Paquets | Comment ranger le modèle ? | ce cours |
| Structure | Composants | Quelles briques remplaçables ? | cité |
| Structure | Structure composite | Quelles parties à l'intérieur d'une classe ? | cité |
| Structure | Déploiement | Sur quelles machines tourne le code ? | cité |
| Structure | Profil | Comment étendre UML pour un domaine ? | cité |
| Comportement | Cas d'utilisation | Que fait le système, pour qui ? | [comportement](uml-diagrammes-comportement.md) |
| Comportement | Activité | Quel enchaînement d'actions ? | [comportement](uml-diagrammes-comportement.md) |
| Comportement | États-transitions | Quel cycle de vie d'un objet ? | [comportement](uml-diagrammes-comportement.md) |
| Interaction | Séquence | Quels messages, dans quel ordre ? | [comportement](uml-diagrammes-comportement.md) |
| Interaction | Communication | Quels messages, sur quels liens ? | cité |
| Interaction | Vue d'ensemble des interactions | Comment s'enchaînent les séquences ? | cité |
| Interaction | Temporel (*timing*) | Quand change une valeur ? | cité |

Les quatre diagrammes d'interaction sont des diagrammes de comportement. Un projet n'utilise jamais les quatorze : on choisit ceux qui répondent à une question posée.

## La classe et ses trois compartiments

Une **classe** décrit une famille d'objets qui partagent les mêmes attributs et les mêmes opérations. On la dessine comme un rectangle à trois compartiments.

- **Nom.** En haut, au singulier : `WorkOrder`, « bon de travail ».
- **Attributs.** Au milieu, sous la forme `visibilité nom : Type`.
- **Opérations.** En bas, sous la forme `visibilité nom(paramètre : Type) : TypeRetour`.

La **visibilité** dit qui peut lire ou appeler un membre de la classe. Quatre signes la notent.

- **`+` public.** Tout le monde y accède.
- **`-` privé.** Seule la classe y accède ; en Python, on préfixe le nom d'un tiret bas, `_interventions`.
- **`#` protégé.** La classe et ses sous-classes y accèdent.
- **`~` paquet.** Les classes du même paquet y accèdent.

```mermaid
classDiagram
    direction TB
    class Duration {
        <<valueObject>>
        +minutes : int
        +add(other : Duration) Duration
    }
    class WorkOrder {
        +order_id : str
        -budget : Duration
        -closed : bool
        +add_intervention(i : Intervention)
        +total() Duration
        +close()
    }
```

**Sur le schéma.**

- **`Duration`.** Le stéréotype `«valueObject»` marque un objet-valeur : il se compare par sa valeur et ne change jamais.
- **`WorkOrder`.** L'identifiant est public, le budget et l'état « clos » sont privés.
- **Opérations.** `total()` renvoie une `Duration` ; Mermaid écrit le type de retour après la parenthèse, sans deux-points.
- **Interprétation.** Le budget n'est modifiable par personne : seule `add_intervention` le consulte, avant d'ajouter.

Un **stéréotype**, écrit entre chevrons « », précise la nature d'un élément. UML note ainsi le mot-clé `«interface»` ; `«valueObject»` est un stéréotype ajouté par l'équipe, pour le vocabulaire de la conception pilotée par le domaine (DDD, *Domain-Driven Design*).

# Les règles et les outils

## Règle 1 — Une association se lit avec ses multiplicités

Une **association** est un lien durable entre deux classes : un trait plein. À chaque bout, une **multiplicité** dit combien d'objets de ce côté sont liés à **un** objet de l'autre côté.

| Multiplicité | Lecture |
|---|---|
| `1` | exactement un |
| `0..1` | zéro ou un |
| `*` ou `0..*` | un nombre quelconque, zéro compris |
| `1..*` | au moins un |
| `2..4` | de deux à quatre |

Un **rôle** nomme un bout de l'association : il dit ce que l'objet est pour l'autre. Une flèche ajoutée au trait donne la **navigabilité** : le sens dans lequel le code peut suivre le lien.

```mermaid
classDiagram
    direction TB
    class Intervention {
        +duration : Duration
    }
    class Technician {
        +badge : str
        +name : str
    }
    Intervention "0..*" --> "1" Technician : intervenant
```

**Sur le schéma.**

- **Côté technicien.** La multiplicité `1` dit qu'une intervention est faite par exactement un technicien, de rôle « intervenant ».
- **Côté intervention.** La multiplicité `0..*` dit qu'un technicien a fait zéro, une ou plusieurs interventions.
- **Flèche.** L'intervention connaît son technicien ; le technicien ne garde pas la liste de ses interventions.
- **Interprétation.** En Python, l'intervention reçoit un attribut `performer` ; une intervention sans technicien est impossible.

Le technicien est une entité suivie par son badge. Dans le code, l'intervention garde donc son **identifiant**, `T-07`, et non l'objet entier : deux agrégats DDD se désignent par identifiant. L'exercice 1 vérifie en Python les nombres que permet chaque multiplicité.

## Règle 2 — Composition ou agrégation : la partie survit-elle au tout ?

La **composition** est une association forte, dessinée par un **losange noir** du côté du tout. UML 2.5.1 lui donne deux règles.

- **Un seul propriétaire.** Une partie appartient à un seul composite à la fois : la multiplicité côté tout vaut `1` ou `0..1`.
- **Destruction en cascade.** Supprimer le composite supprime ses parties.

L'**agrégation** est dessinée par un **losange blanc** du côté du groupe. Elle dit « est regroupé dans », sans destruction en cascade : la partie peut changer de groupe, ou rester seule.

```mermaid
classDiagram
    direction TB
    class WorkOrder {
        +order_id : str
    }
    class Intervention {
        +duration : Duration
    }
    class MaintenanceTeam {
        +name : str
    }
    class Technician {
        +badge : str
    }
    WorkOrder "1" *-- "0..*" Intervention : contient
    MaintenanceTeam "0..1" o-- "1..*" Technician : membres
```

**Sur le schéma.**

- **Losange noir.** Une intervention appartient à exactement un bon ; supprimer `WO-2026-014` supprime ses trois interventions.
- **Losange blanc.** Si l'atelier dissout l'équipe, Alice Martin (`T-07`) reste salariée : elle n'est pas supprimée.
- **Côté équipe.** Dans la multiplicité `0..1`, le `0` permet au technicien d'exister sans équipe.
- **Interprétation.** La composition trace la frontière de l'agrégat DDD : on n'atteint une intervention qu'en passant par son bon.

En Python, le composite **crée** ses parties et les garde dans une liste privée. Le groupe d'une agrégation ne garde que des identifiants, et ne détruit rien. L'exercice 2 vérifie les deux comportements.

La norme reconnaît que le sens précis de l'agrégation varie selon les équipes. Dans le doute, une association simple suffit ; on réserve le losange noir aux vraies cascades.

## Règle 3 — Généralisation et réalisation : « est un » et « tient le contrat »

La **généralisation** relie une classe fille à sa classe mère par un trait plein, terminé par un **triangle blanc** côté mère. Elle se lit « est un » : une intervention corrective **est une** intervention.

Une classe **abstraite**, notée en italique ou `{abstract}`, ne crée aucun objet directement. Seules ses filles en créent.

La **réalisation** relie une classe à une **interface**, un contrat d'opérations sans code. On la dessine en pointillés avec un triangle blanc. En Python, l'interface s'écrit avec `typing.Protocol`.

```mermaid
classDiagram
    direction TB
    class Intervention {
        <<abstract>>
        +minutes : int
    }
    class CorrectiveIntervention {
        +failure : str
        +label() str
    }
    class PreventiveIntervention {
        +plan : str
    }
    Intervention <|-- CorrectiveIntervention
    Intervention <|-- PreventiveIntervention
    class WorkOrderRepository {
        <<interface>>
        +get(order_id : str) WorkOrder
        +save(order : WorkOrder)
    }
    class InMemoryWorkOrderRepository
    WorkOrderRepository <|.. InMemoryWorkOrderRepository
```

**Sur le schéma.**

- **Trait plein, triangle blanc.** Les deux interventions filles héritent de l'attribut `minutes` de leur mère abstraite.
- **Pointillés, triangle blanc.** `InMemoryWorkOrderRepository` réalise le port `WorkOrderRepository` : il en a toutes les opérations.
- **Interprétation.** Le domaine ne connaît que l'interface ; le dépôt en mémoire est un adaptateur, remplaçable par un dépôt SQL.

Le programme traduit la fille corrective et le port. Pour rester court, le dépôt n'y range que l'identifiant du bon. L'héritage et `Protocol` sont repris dans le cours [Héritage et polymorphisme](../python/poo-heritage-polymorphisme.md).

```python run
from dataclasses import dataclass
from typing import Protocol

LEAK_MINUTES = 90


@dataclass(frozen=True)
class Intervention:
    minutes: int


@dataclass(frozen=True)
class CorrectiveIntervention(Intervention):
    """Generalization: a corrective intervention is an intervention."""

    failure: str

    def label(self):
        return f"corrective ({self.failure}), {self.minutes} min"


class WorkOrderRepository(Protocol):
    """Port (interface): the contract the domain relies on."""

    def get(self, order_id: str) -> str: ...

    def save(self, order_id: str) -> None: ...


class InMemoryWorkOrderRepository:
    """Adapter: realizes the port with a set, without inheriting."""

    def __init__(self):
        self._ids = set()

    def get(self, order_id):
        return order_id if order_id in self._ids else None

    def save(self, order_id):
        self._ids.add(order_id)


leak = CorrectiveIntervention(LEAK_MINUTES, "fuite d'huile")
print("Intervention", leak.label())
print("Est une Intervention :",
      "oui" if isinstance(leak, Intervention) else "non")
repository: WorkOrderRepository = InMemoryWorkOrderRepository()
repository.save("WO-2026-014")
print("Bon relu dans le dépôt :", repository.get("WO-2026-014"))
```

## Règle 4 — Paquets et dépendances : le domaine ne dépend de rien

Un **paquet** (*package*) regroupe des éléments du modèle, comme un dossier. Une **dépendance** est une flèche en pointillés : `A ⇢ B` se lit « A a besoin de B ». Si B change, A peut devoir changer.

La GMAO range son code en trois paquets. Les dépendances vont toujours vers le domaine, jamais dans l'autre sens, et ne forment aucun cycle.

```mermaid
flowchart TB
    subgraph INF["«package» infrastructure"]
        R["InMemoryWorkOrderRepository"]
    end
    subgraph APP["«package» application"]
        S["RecordIntervention"]
    end
    subgraph DOM["«package» domain"]
        W["WorkOrder, Duration"]
    end
    INF -.->|dépend de| DOM
    APP -.->|dépend de| DOM
```

**Sur le schéma.**

- **`domain`.** Le bon, la durée, le port : aucune flèche n'en sort.
- **`application`.** Le service `RecordIntervention` exécute un cas d'utilisation et appelle le domaine.
- **`infrastructure`.** Les adaptateurs, comme le dépôt en mémoire, réalisent les ports du domaine.
- **Interprétation.** Changer de base de données ne touche pas au domaine : c'est l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md).

## Règle 5 — Le diagramme d'objets : une photo du système

Un **diagramme d'objets** montre des instances à un instant donné, avec leurs valeurs. Chaque objet s'écrit `nom : Classe`, souligné sur papier ; ses attributs s'écrivent `nom = valeur`. Les traits entre objets sont des **liens**, instances des associations.

Il sert à **vérifier** un diagramme de classes : chaque objet respecte-t-il les multiplicités ? Voici le bon `WO-2026-014` en fin de matinée.

```mermaid
flowchart TB
    WO["wo014 : WorkOrder<br/>order_id = WO-2026-014<br/>budget = 480 min"]
    I1["i1 : Intervention<br/>minutes = 90"]
    I2["i2 : Intervention<br/>minutes = 150"]
    I3["i3 : Intervention<br/>minutes = 120"]
    T7["t07 : Technician<br/>badge = T-07"]
    T12["t12 : Technician<br/>badge = T-12"]
    WO --- I1
    WO --- I2
    WO --- I3
    I1 --- T7
    I2 --- T12
    I3 --- T7
```

**Sur le schéma.**

- **`wo014`.** Un bon, de budget 480 min, pour la machine `PRESSE-03`.
- **Trois interventions.** Chacune est liée à un seul bon et à un seul technicien : les multiplicités `1` sont respectées.
- **`t07`.** Alice Martin a deux interventions ; `0..*` le permet.
- **Interprétation.** Le total vaut 360 min, sous le budget : la photo respecte l'invariant du bon.

## Du diagramme de classes au code Python

| Élément UML | Traduction Python dans le domaine |
|---|---|
| Classe | `class WorkOrder:` |
| Objet-valeur `«valueObject»` | `@dataclass(frozen=True)` |
| Attribut privé `-budget` | `self._budget` |
| Association `1` vers une entité d'un autre agrégat | attribut identifiant : `performer: str` |
| Association `0..*` | liste privée, exposée en `tuple` |
| Composition | le tout crée ses parties et les garde seul |
| Agrégation | le groupe garde des identifiants, sans détruire |
| Généralisation | `class CorrectiveIntervention(Intervention):` |
| Interface et réalisation | `typing.Protocol` et classe qui en a les méthodes |
| Dépendance entre paquets | `import` dans un seul sens : vers `domain` |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["POO en Python<br/>classes et objets"] --> B["UML : diagrammes<br/>de structure"]
    B --> C["UML : diagrammes<br/>de comportement"]
    B --> D["Héritage et<br/>polymorphisme"]
    C --> E["Analyse du besoin<br/>cas d'utilisation"]
    B --> F["Entités, valeurs<br/>et agrégats"]
```

Le cours de [programmation orientée objet](../python/poo.md) a écrit des classes en Python. Ce cours les dessine, pour en discuter avant de coder. Le diagramme de classes répond à « qu'est-ce que le système est ? ».

Le cours suivant, [les diagrammes de comportement](uml-diagrammes-comportement.md), répond à « que fait-il ? » : cas d'utilisation, séquence, activité, cycle de vie du bon de travail. La description textuelle d'un cas est dans le cours d'[analyse du besoin](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md).

La composition du bon et de ses interventions devient l'agrégat du cours [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md). Les associations deviennent des clés étrangères dans le cours de [bases relationnelles](../bases-de-donnees/bases-relationnelles-sql.md).

# Exemple travaillé

Le chef d'atelier a donné sa phrase : un bon porte sur une machine, regroupe des interventions faites par des techniciens, et respecte un budget. On construit le diagramme de classes en cinq étapes.

**Étape 1 — Repérer les noms.** Les noms communs du métier deviennent des classes : bon de travail (`WorkOrder`), machine (`Machine`), intervention (`Intervention`), technicien (`Technician`), équipe (`MaintenanceTeam`).

**Étape 2 — Repérer les valeurs.** « Budget » et « durée » sont des quantités sans identité : une seule classe objet-valeur, `Duration`, sert d'attribut aux deux.

**Étape 3 — Poser les associations.** Les verbes donnent les liens : « porte sur », « regroupe », « faite par ». On écrit une multiplicité à chaque bout, en posant la question dans les deux sens.

**Étape 4 — Choisir composition ou agrégation.** Une intervention meurt avec son bon : composition. Un technicien survit à son équipe, dont il peut changer au gré des plannings de l'atelier : agrégation. Et la machine ? Elle survit au bon, d'où une association simple.

**Étape 5 — Vérifier par un diagramme d'objets.** On dessine `WO-2026-014` avec ses interventions de 90, 150 et 120 min, et l'on contrôle multiplicités et budget.

```mermaid
classDiagram
    direction TB
    class WorkOrder {
        +order_id : str
        -budget : Duration
        +add_intervention(i : Intervention)
        +total() Duration
        +close()
    }
    class Intervention {
        +duration : Duration
    }
    class Duration {
        <<valueObject>>
        +minutes : int
    }
    class Machine {
        +code : str
    }
    class Technician {
        +badge : str
    }
    class MaintenanceTeam {
        +name : str
    }
    WorkOrder "0..*" --> "1" Machine : concerne
    WorkOrder "1" *-- "0..*" Intervention : contient
    Intervention "0..*" --> "1" Technician : intervenant
    MaintenanceTeam "0..1" o-- "1..*" Technician : membres
```

**Sur le schéma.**

- **Composition.** Le bon possède ses interventions ; c'est la frontière de l'agrégat.
- **Deux associations navigables.** Le bon connaît sa machine, l'intervention connaît son technicien ; en code, par leur identifiant.
- **Agrégation.** L'équipe regroupe des techniciens qui lui survivent.
- **Interprétation.** Le budget n'apparaît pas comme une flèche : c'est un attribut de type `Duration`, objet-valeur.

**Ce que cela représente.**

- **Données.** Le bon `WO-2026-014`, budget $B = 480$ min, trois interventions de 90, 150 et 120 min, puis une demande de 180 min.
- **Méthode.** On cumule les trois durées, puis on teste la demande :

  $$T + d_4 = 360 + 180 = 540 > 480$$

- **Résultat.** $T = 360$ min ; la demande de 180 min est refusée, le reste vaut $B - T = 120$ min.
- **Interprétation.** Le diagramme dit où vit la règle : dans `WorkOrder.add_intervention`, la seule porte vers les interventions.

# Pièges classiques

> **Piège classique** : mettre un losange noir partout. On dessine `MaintenanceTeam *-- Technician`, par habitude.
>
> Le modèle dit alors que dissoudre l'équipe supprime Alice Martin. Le code suit le modèle, et un `del` efface des salariés.
>
> Moyen de détection : pour chaque losange noir, demandez « si je supprime le tout, la partie disparaît-elle pour le métier ? ». Si la réponse est non, ce n'est pas une composition.

> **Piège n°2** : dessiner un lien deux fois. On écrit l'attribut `technician : Technician` dans `Intervention`, **et** on trace l'association vers `Technician`.
>
> Le lecteur croit à deux liens distincts. Les outils qui génèrent du code produisent deux attributs.
>
> Moyen de détection : un attribut dont le type est une classe du diagramme doit devenir une association. On garde en attribut les seuls types simples et les objets-valeurs, comme `Duration`.

> **Piège n°3** : employer la généralisation pour un rôle. On crée `TeamLeader` fille de `Technician` pour le chef d'équipe.
>
> Le jour où Alice devient chef d'équipe, il faudrait changer la classe d'un objet existant : impossible, sans recréer l'objet.
>
> Moyen de détection : « est un » doit rester vrai toute la vie de l'objet. Un rôle qui change se modélise par une association, ici `MaintenanceTeam` vers `Technician` de rôle « chef ».

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire quatre multiplicités

On reprend le diagramme de l'exemple travaillé. Pour chaque situation, dites si le modèle l'autorise.

1. Le bon `WO-2026-015` vient d'être créé et n'a aucune intervention.
2. Une intervention de 30 min n'a pas d'intervenant.
3. Karim Diallo (`T-12`) est membre de deux équipes.
4. L'équipe « Presses » n'a plus aucun membre.

**Solution.**

La situation 1 est autorisée : côté `Intervention`, la multiplicité `0..*` admet zéro. La situation 2 est interdite : côté `Technician`, la multiplicité `1` exige exactement un intervenant.

La situation 3 est interdite : côté `MaintenanceTeam`, `0..1` permet au plus une équipe. La situation 4 est interdite : côté `Technician`, `1..*` exige au moins un membre.

::: demonstration

**Données.** Les multiplicités du diagramme : `0..*` (interventions d'un bon), `1` (intervenant), `0..1` (équipe d'un technicien), `1..*` (membres d'une équipe).

**On cherche.** Pour chaque situation, si le nombre d'objets liés est permis.

**Raisonnement.** Raisonnement par disjonction de cas : un nombre $n$ d'objets liés est soit inférieur à la borne basse, soit supérieur à la borne haute, soit entre les deux.

**Étape 1, la règle de lecture.** La multiplicité $m..M$ écrite près d'une classe borne le nombre $n$ d'objets de cette classe liés à **un** objet de l'autre bout. La situation est permise si, et seulement si, $m \leq n \leq M$.

**Étape 2, les quatre cas.** On compte $n$ dans chaque situation, puis on le compare aux bornes.

:::: calcul Comparaison aux bornes
- [3] Situation 1 : $n = 0$ intervention, bornes $m = 0$ et $M = *$, illimitée.
- [4] On a $0 \leq 0$, et aucune borne haute ne limite : $n$ est entre les bornes, donc permis.
- [3] Situation 2 : $n = 0$ intervenant, bornes $m = M = 1$.
- [4] On a $0 < 1$ : $n$ est sous la borne basse, donc interdit.
- [3] Situation 3 : $n = 2$ équipes pour `T-12`, bornes $m = 0$ et $M = 1$.
- [4] On a $2 > 1$ : $n$ dépasse la borne haute, donc interdit.
- [3] Situation 4 : $n = 0$ membre, bornes $m = 1$ et $M = *$.
- [4] On a $0 < 1$ : $n$ est sous la borne basse, donc interdit.
- [1] Résultat : situation 1 permise ; situations 2, 3 et 4 interdites.

::::

**Conclusion.** Le modèle autorise un bon sans intervention, et lui seul. Une intervention sans intervenant, un technicien dans deux équipes et une équipe vide sont interdits.

:::

```python run
SITUATIONS = (
    ("bon sans intervention", "0..*", 0),
    ("intervention sans intervenant", "1", 0),
    ("T-12 dans deux équipes", "0..1", 2),
    ("équipe sans membre", "1..*", 0),
)


def bounds(multiplicity):
    """Returns (low, high); high is None when the bound is '*'."""
    if multiplicity == "*":
        return 0, None
    low, _, high = multiplicity.partition("..")
    high = high or low
    return int(low), None if high == "*" else int(high)


def allows(multiplicity, count):
    low, high = bounds(multiplicity)
    return low <= count and (high is None or count <= high)


for name, multiplicity, count in SITUATIONS:
    verdict = "permise" if allows(multiplicity, count) else "interdite"
    print(f"{name} ({multiplicity}, n = {count}) : {verdict}")
```

## Exercice 2 — Composition, agrégation ou association ?

Le magasin de l'atelier gère les pièces détachées (`SparePart`). On hésite pour trois liens.

1. Le bon de travail et ses interventions.
2. L'équipe de maintenance et ses techniciens.
3. Le bon de travail et les pièces détachées qu'il consomme, comme 12 joints.

Pour chaque lien, choisissez le symbole et justifiez-le. Vérifiez ensuite en Python ce qui reste après la suppression du bon et la dissolution de l'équipe.

**Solution.**

Le lien 1 est une composition, losange noir : l'intervention n'existe que dans son bon. Le lien 2 est une agrégation, losange blanc : le technicien survit à l'équipe.

Le lien 3 est une association simple. La pièce appartient au contexte Magasin, qui la suit par sa référence ; le bon ne la crée ni ne la détruit.

Après suppression du bon, il reste 0 intervention. Après dissolution de l'équipe, il reste 2 techniciens.

::: demonstration

**Données.** La multiplicité `1` côté `WorkOrder` pour une intervention ; le bon `WO-2026-014` et ses 3 interventions ; l'équipe de 2 techniciens, `T-07` et `T-12`.

**On cherche.** Le symbole de chaque lien et le nombre d'objets restants.

**Raisonnement.** Démonstration par l'absurde pour le lien 1, puis démonstration directe pour les liens 2 et 3.

**Étape 1, le lien 1 par l'absurde.** Supposons que les interventions survivent à la suppression de `WO-2026-014`. Chacune serait alors liée à zéro bon. Or la multiplicité côté `WorkOrder` vaut `1`. Cela contredit le modèle : la supposition est fausse, et la suppression du bon emporte ses interventions.

**Étape 2, les liens 2 et 3.** Un technicien a un contrat de travail indépendant de son équipe : il lui survit, donc agrégation. La pièce existe en stock avant le bon et après lui : ni cascade ni regroupement, donc association simple.

:::: calcul Objets restants
- [3] Avant la suppression, le bon possède $n_I = 3$ interventions.
- [4] La composition détruit chaque partie avec le tout : on retire les 3 interventions, $n_I = 3 - 3 = 0$.
- [3] Avant la dissolution, l'équipe regroupe $n_T = 2$ techniciens.
- [4] L'agrégation ne détruit aucune partie : on retire 0 technicien, $n_T = 2 - 0 = 2$.
- [1] Résultat : $n_I = 0$ intervention et $n_T = 2$ techniciens.

::::

**Conclusion.** Bon et interventions : composition ; équipe et techniciens : agrégation ; bon et pièces : association. Il reste 0 intervention et 2 techniciens.

:::

```python run
from dataclasses import dataclass

REQUESTS = (90, 150, 120)


@dataclass(frozen=True)
class Intervention:
    minutes: int


class WorkOrder:
    def __init__(self, order_id):
        self.order_id = order_id
        self._interventions = [Intervention(m) for m in REQUESTS]

    @property
    def interventions(self):
        return tuple(self._interventions)


orders = {"WO-2026-014": WorkOrder("WO-2026-014")}
technicians = {"T-07": "Alice Martin", "T-12": "Karim Diallo"}
teams = {"Presses": ["T-07", "T-12"]}

del orders["WO-2026-014"]
del teams["Presses"]
remaining = sum(len(order.interventions) for order in orders.values())
print(f"Interventions restantes : {remaining}")
print(f"Techniciens restants : {len(technicians)}")
```

## Exercice 3 — Du diagramme au code (exercice pivot : diagramme de classes de la GMAO)

On part du diagramme de classes de l'exemple travaillé. Le matin, Alice (`T-07`) note 90 min, Karim (`T-12`) 150 min, puis Alice 120 min sur `WO-2026-014`. L'après-midi, Karim demande 180 min.

1. Écrivez les classes Python du paquet `domain` : `Duration`, `Intervention`, `WorkOrder`.
2. Construisez le diagramme d'objets de fin de matinée et vérifiez ses multiplicités.
3. Montrez que la demande de 180 min est refusée, et donnez le total et le reste.

**Solution.**

`Duration` est un objet-valeur figé ; `Intervention` aussi, avec une durée et le badge de son intervenant. `WorkOrder` crée ses interventions, les garde dans une liste privée et vérifie le budget avant tout ajout.

Le diagramme d'objets a un bon, trois interventions et deux techniciens ; chaque intervention a un seul intervenant. Le total vaut 360 min ; la demande de 180 min donnerait 540 min, au-delà des 480 min : refus, et il reste 120 min.

::: demonstration

**Données.** Budget $B = 480$ min ; durées $d_1 = 90$, $d_2 = 150$, $d_3 = 120$ min ; demande $d_4 = 180$ min ; multiplicités `1` (intervenant) et `0..*` (interventions).

**On cherche.** Le respect des multiplicités, le sort de la demande, le total et le reste.

**Raisonnement.** Démonstration directe : des règles du diagramme au résultat, chaque étape justifiée.

**Étape 1, les multiplicités.** Chaque `Intervention` est créée avec un badge non vide : elle a exactement un intervenant, donc `1` est respecté. Le bon en a trois, et $0 \leq 3$, donc `0..*` est respecté.

**Étape 2, le budget.** La seule porte vers les interventions est `add_intervention`, par la composition. Elle accepte $d$ si, et seulement si, $T + d \leq B$.

:::: calcul Total, demande et reste
- [3] On additionne les trois durées du matin, toutes acceptées une à une :

  $$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \text{ min}$$

- [4] Chaque ajout a respecté le budget : $90 \leq 480$, puis $240 \leq 480$, puis $360 \leq 480$.
- [3] On teste la demande de l'après-midi : $T + d_4 = 360 + 180 = 540$.
- [4] Or $540 > 480$ : la condition $T + d_4 \leq B$ est fausse, donc la demande est refusée et $T$ ne change pas.
- [4] Le reste est la différence entre le budget et le total : $B - T = 480 - 360 = 120$ min.
- [1] Résultat : demande refusée, $T = 360$ min, reste $120$ min.

::::

**Conclusion.** Le diagramme d'objets respecte les multiplicités. La demande de 180 min est refusée ; le total reste 360 min et il reste 120 min.

:::

```python run
from dataclasses import dataclass

BUDGET_MINUTES = 480
MORNING = (("T-07", 90), ("T-12", 150), ("T-07", 120))
AFTERNOON = ("T-12", 180)


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)


@dataclass(frozen=True)
class Intervention:
    duration: Duration
    performer: str


class BudgetExceededError(Exception):
    pass


class WorkOrder:
    def __init__(self, order_id, machine_code, budget):
        self.order_id = order_id
        self.machine_code = machine_code
        self._budget = budget
        self._interventions = []

    @property
    def interventions(self):
        return tuple(self._interventions)

    def total(self):
        return sum((i.duration for i in self._interventions), Duration(0))

    def add_intervention(self, performer, duration):
        new_total = self.total() + duration
        if new_total.minutes > self._budget.minutes:
            raise BudgetExceededError(f"{new_total.minutes} min")
        self._interventions.append(Intervention(duration, performer))


order = WorkOrder("WO-2026-014", "PRESSE-03", Duration(BUDGET_MINUTES))
for badge, minutes in MORNING:
    order.add_intervention(badge, Duration(minutes))
one_performer = all(i.performer for i in order.interventions)
print(f"Objets : 1 bon, {len(order.interventions)} interventions, "
      f"{len({i.performer for i in order.interventions})} techniciens")
print("Un intervenant par intervention :", "oui" if one_performer else "non")
badge, minutes = AFTERNOON
try:
    order.add_intervention(badge, Duration(minutes))
except BudgetExceededError as error:
    print(f"Demande de {minutes} min refusée : total {error} > "
          f"{BUDGET_MINUTES} min")
total = order.total().minutes
print(f"Total : {total} min ; reste : {BUDGET_MINUTES - total} min")
```

# Ce qu'il faut retenir

- UML est un langage graphique normalisé par l'OMG, pas une méthode ; la version en vigueur est UML 2.5.1 (2017).

- Quatorze diagrammes : sept de structure (ce que le système est), sept de comportement (ce qu'il fait), dont quatre d'interaction.

- Une classe a trois compartiments : nom, attributs, opérations ; `+` public, `-` privé, `#` protégé, `~` paquet.

- Une multiplicité, lue près d'une classe, compte les objets de cette classe liés à un objet de l'autre bout.

  - $\boldsymbol{m \leq n \leq M}$ pour une multiplicité $m..M$

- Composition (losange noir) : un seul propriétaire, destruction en cascade. Agrégation (losange blanc) : regroupement sans cascade.

- Généralisation (triangle blanc, trait plein) : « est un », vrai toute la vie de l'objet. Réalisation (pointillés) : tenir le contrat d'une interface.

- Les dépendances entre paquets vont vers le domaine, sans cycle ; un diagramme d'objets vérifie un diagramme de classes.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / notation | Section |
|---|---|---|
| Décrire une famille d'objets | classe à trois compartiments | La classe |
| Cacher un attribut | visibilité `-`, `_nom` en Python | La classe |
| Relier deux classes | association, trait plein | Règle 1 |
| Dire combien d'objets sont liés | multiplicité `1`, `0..1`, `0..*`, `1..*` | Règle 1 |
| Détruire les parties avec le tout | composition, losange noir | Règle 2 |
| Regrouper sans détruire | agrégation, losange blanc | Règle 2 |
| Dire « est un » | généralisation, triangle blanc | Règle 3 |
| Tenir le contrat d'une interface | réalisation, `typing.Protocol` | Règle 3 |
| Ranger le modèle | paquets, dépendances sans cycle | Règle 4 |
| Vérifier un modèle sur un cas | diagramme d'objets | Règle 5 |
| Passer au code | tableau de traduction | Du diagramme au code |

# Ressources et liens

- [OMG, *Unified Modeling Language* 2.5.1, spécification officielle](https://www.omg.org/spec/UML/2.5.1)
- [Pascal Roques, *UML `2.5` par la pratique*, Eyrolles, 8e édition](https://www.eyrolles.com/Livre/9782212125658)
- [Martin Fowler, *UML as Sketch* : UML pour discuter, pas pour tout décrire](https://martinfowler.com/bliki/UmlAsSketch.html)
- [Martin Fowler, *UML Mode* : esquisse, plan ou langage de programmation](https://martinfowler.com/bliki/UmlMode.html)
- [Mermaid, syntaxe du diagramme de classes](https://mermaid.js.org/syntax/classDiagram.html)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
- [Documentation Python : `typing.Protocol`, interfaces structurelles](https://docs.python.org/fr/3/library/typing.html#typing.Protocol)
