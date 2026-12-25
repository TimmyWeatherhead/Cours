---
id: Timmy-INF-UML-UPRA-001
titre: "UML 2 : les diagrammes de structure"
niveau: debutant
classe: BAC+1
filiere: [BUT]
tags: [but-informatique, uml, ddd, diagramme-de-classes, modelisation, conception]
metiers: [Automatisme, Développement avec l'IA]
ordre: 1
resume: Avant de construire une maison, on dessine un plan. Avant d'écrire un logiciel, on peut faire de même, avec des formes et des traits que tout le monde lit de la même façon. Ce cours apprend à lire et à dessiner ce plan sur un exemple d'atelier, à compter les objets qu'il autorise, puis à le traduire en Python sans perdre une règle.
---

> **Fil rouge UML (langage de modélisation unifié)** · **Vient de** : [la programmation orientée objet en Python](../python/poo.md) · **Sert à** : [les diagrammes de comportement](uml-diagrammes-comportement.md), [héritage et polymorphisme](../python/poo-heritage-polymorphisme.md), [entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md), [bases relationnelles](../bases-de-donnees/bases-relationnelles-sql.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 1 « Développer des applications informatiques simples » ; apprentissage critique « AC11.02 : Élaborer des conceptions simples » ; ressource R2.01 « Développement orienté objets » (semestre 2)

**À la fin de ce cours, vous saurez :**

- lire une classe, sa visibilité et ses multiplicités (exercices 1 et 2) ;
- choisir entre association, agrégation, composition et classe d'association (exercices 3 et 4) ;
- ranger un logiciel en paquets sans cycle (exercice 5) ;
- déduire d'un diagramme un nombre minimal d'objets (exercice 6) ;
- traduire un diagramme de classes en Python et le vérifier (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : dessiner le logiciel avant de le coder

Une petite et moyenne entreprise (PME) d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le chef d'atelier décrit son métier en une phrase.

« Un bon de travail porte sur une machine. Il regroupe des interventions, chacune faite par un technicien. Le bon a un budget de temps qu'il ne doit pas dépasser. »

Avant d'écrire une ligne de Python, l'équipe doit se mettre d'accord sur ces mots. Combien d'interventions par bon ? Une intervention survit-elle à la suppression de son bon ? Un dessin normalisé répond à ces questions sans ambiguïté.

::: facile
Avant de construire, on dessine un plan.
Le plan montre les choses et leurs liens.
Tout le monde lit alors la même chose.
:::

## UML : un langage, pas une méthode

UML, le langage de modélisation unifié (*Unified Modeling Language*), est un **langage graphique** pour décrire un logiciel. Il fixe la notation : une forme, un trait, un symbole ont un sens précis.

UML n'est **pas une méthode**. Il dit comment dessiner, pas quoi dessiner ni dans quel ordre. La démarche est un autre sujet, résumé dans le [cours sur les diagrammes de comportement](uml-diagrammes-comportement.md).

**Repères historiques.**

- **1995 à 1997.** Grady Booch, James Rumbaugh et Ivar Jacobson fusionnent leurs notations chez Rational.
- **1997.** L'OMG (Object Management Group), consortium d'entreprises qui publie des normes, adopte UML `1.1`.
- **2005.** UML 2 refond le langage : fragments d'interaction, nouveaux diagrammes.
- **2011.** UML 2.4.1 ; c'est cette version que reprend la norme internationale 19505 de l'ISO (Organisation internationale de normalisation), en 2012.
- **2015 puis 2017.** UML `2.5` simplifie la spécification ; UML 2.5.1, de décembre 2017, est la version en vigueur.

::: facile
C'est un langage de dessin.
Chaque trait a un sens précis, comme sur une carte.
Chacun choisit ce qu'il dessine.
:::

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

::: facile
Il existe 14 sortes de dessins.
7 montrent ce que le système est.
7 montrent ce que le système fait.
On en choisit 2 ou 3 par projet.
:::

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

> **À retenir** : une classe se dessine en trois étages, nom, attributs, opérations. Le signe devant chaque ligne dit qui peut y accéder.

::: facile
Une classe est une boîte à 3 étages.
En haut : son nom.
Au milieu : ses informations.
En bas : ses actions.
Le signe `+` veut dire ouvert à tous, le signe `-` fermé.
:::

# Les règles et les outils

## L'aide-mémoire des traits

Avant les règles, voici les six traits du cours. Tous relient deux classes ; seuls le trait et son extrémité changent.

![Six traits UML : association en trait plein, association fléchée, agrégation à losange blanc, composition à losange noir, généralisation à triangle blanc, réalisation en pointillés à triangle blanc](img/uml-fleches.svg)

**Sur le schéma.**

- **Trait plein ou pointillé.** Le trait plein est un lien durable ; les pointillés indiquent un contrat ou un besoin.
- **Losange.** Il se place toujours du côté du tout.
- **Triangle.** Il se place toujours du côté de la mère ou du contrat.
- **Interprétation.** On repère d'abord la forme de l'extrémité, puis le côté où elle se trouve.

## Règle 1 : lire une association et ses multiplicités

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

Le technicien est une entité suivie par son badge. Dans le code, l'intervention garde donc son **identifiant**, `T-07`, et non l'objet entier : deux agrégats DDD se désignent par identifiant. L'exercice 2 vérifie en Python les nombres que permet chaque multiplicité.

**Compter les liens.** Un lien relie un objet de chaque classe. On peut donc compter les liens de deux façons : en partant d'un bout, ou de l'autre.

![Trois interventions à gauche, deux techniciens à droite, trois liens : on compte 1 + 1 + 1 à gauche et 2 + 1 à droite](img/uml-comptage.svg)

**Sur le schéma.**

- **À gauche.** Chaque intervention a un lien : on compte 1, 1 et 1.
- **À droite.** Un technicien a deux liens, l'autre un seul : on compte 2 et 1.
- **Interprétation.** Les deux sommes donnent 3, le nombre de traits.

Notons $a$ et $b$ les nombres d'objets des classes $A$ et $B$. Chaque objet de $A$ a au moins $m$ liens, chaque objet de $B$ en a au plus $M$. Alors :

$$a\,m \leq b\,M$$

::: demonstration Compter les liens de deux façons

**Données.** $a$ objets de la classe $A$, liés chacun à au moins $m$ objets de $B$. $b$ objets de la classe $B$, liés chacun à au plus $M$ objets de $A$.

**On cherche.** Une relation entre $a$, $m$, $b$ et $M$.

**Raisonnement.** Démonstration directe : on compte le même nombre $L$ de liens depuis chaque bout.

:::: calcul Double comptage des liens
- [3] Chaque lien a exactement un bout dans $A$. En notant $x_i$ le nombre de liens du $i$-ième objet de $A$ :

  $$L = x_1 + x_2 + \dots + x_a$$

- [4] Chaque terme vaut au moins $m$, et il y a $a$ termes : $L \geq a\,m$.
- [3] Chaque lien a aussi exactement un bout dans $B$. En notant $y_j$ le nombre de liens du $j$-ième objet de $B$ :

  $$L = y_1 + y_2 + \dots + y_b$$

- [4] Chaque terme vaut au plus $M$, et il y a $b$ termes : $L \leq b\,M$.
- [1] Le nombre $L$ est encadré par les deux comptages :

  $$a\,m \leq L \leq b\,M$$

::::

**Conclusion.** Le produit $a\,m$, en nombre de liens, ne dépasse jamais $b\,M$ : un diagramme impose un nombre minimal d'objets.

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 503 et 504](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : la somme des degrés de chaque côté est égale au nombre d'arêtes.

:::

::: facile
`1` veut dire : exactement 1.
`0..*` veut dire : autant qu'on veut, même 0.
`1..*` veut dire : au moins 1.
On lit le nombre écrit près de l'autre classe.
:::

## Règle 2 : choisir entre composition et agrégation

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

En Python, le composite **crée** ses parties et les garde dans une liste privée. Le groupe d'une agrégation ne garde que des identifiants, et ne détruit rien. L'exercice 3 vérifie les deux comportements.

![En haut, supprimer le bon supprime ses trois interventions ; en bas, dissoudre l'équipe laisse les deux techniciens](img/uml-cascade.svg)

**Sur le schéma.**

- **En haut.** Composition : la vie de la partie est liée à celle du tout ([université de Lorraine, Loria, p. 11](https://members.loria.fr/CGodart/files/18_2_DiagrammesDeClassesUML.pdf)).
- **En bas.** Agrégation : le groupe disparaît, les membres restent.
- **Interprétation.** Pour choisir, on imagine la suppression du tout et on regarde ce qui reste.

La norme reconnaît que le sens précis de l'agrégation varie selon les équipes. Dans le doute, une association simple suffit ; on réserve le losange noir aux vraies cascades.

::: facile
Un livre a des pages : sans livre, plus de pages.
C'est une **composition**, au losange noir.
Une équipe a des joueurs : sans équipe, les joueurs restent.
C'est une **agrégation**, au losange blanc.
:::

## Règle 3 : dire « est un » ou « respecte le contrat »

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
- **Interprétation.** Le domaine ne connaît que l'interface ; le dépôt en mémoire est un adaptateur, remplaçable par une base de données.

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

::: facile
Un tournevis est un outil : trait plein et triangle.
Une prise respecte une forme fixée : pointillés et triangle.
:::

## Règle 4 : ranger en paquets sans cycle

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

::: facile
Un paquet est un dossier.
Une flèche veut dire : j'ai besoin de toi.
Les flèches vont toutes vers le domaine.
:::

## Règle 5 : vérifier avec un diagramme d'objets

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

::: facile
Le diagramme de classes est le plan.
Le diagramme d'objets est une photo.
On vérifie que la photo respecte le plan.
:::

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

::: facile
Chaque dessin a sa traduction en Python.
On garde ce tableau à côté de soi pour coder.
:::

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

**Étape 1, repérer les noms.** Les noms communs du métier deviennent des classes : bon de travail (`WorkOrder`), machine (`Machine`), intervention (`Intervention`), technicien (`Technician`), équipe (`MaintenanceTeam`).

**Étape 2, repérer les valeurs.** « Budget » et « durée » sont des quantités sans identité : une seule classe objet-valeur, `Duration`, sert d'attribut aux deux.

**Étape 3, poser les associations.** Les verbes donnent les liens : « porte sur », « regroupe », « faite par ». On écrit une multiplicité à chaque bout, en posant la question dans les deux sens.

**Étape 4, choisir composition ou agrégation.** Une intervention meurt avec son bon : composition. Un technicien survit à son équipe, dont il peut changer au gré des plannings de l'atelier : agrégation. Et la machine ? Elle survit au bon, d'où une association simple.

**Étape 5, vérifier par un diagramme d'objets.** On dessine `WO-2026-014` avec ses interventions de 90, 150 et 120 min, et l'on contrôle multiplicités et budget.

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

> **Piège classique** : mettre un losange noir partout. **Copie fautive :** « `MaintenanceTeam *-- Technician` » **Diagnostic :** dissoudre l'équipe supprimerait Alice Martin. **Correction :** on demande « sans le tout, la partie disparaît-elle pour le métier ? ». Ici non : agrégation.

> **Piège n°2** : lire la multiplicité du mauvais côté. **Copie fautive :** « `Intervention "0..*" --> "1" Technician` : une intervention a plusieurs techniciens. » **Diagnostic :** le nombre écrit près de `Technician` compte les techniciens. **Correction :** une intervention a exactement un technicien ; un technicien a zéro, une ou plusieurs interventions.

> **Piège n°3** : dessiner un lien deux fois. **Copie fautive :** « un attribut `technician : Technician` dans `Intervention`, et l'association vers `Technician`. » **Diagnostic :** le lecteur croit à deux liens distincts ; un générateur de code produit deux attributs. **Correction :** on garde l'association seule. Seuls les types simples et les objets-valeurs restent en attributs.

> **Piège n°4** : employer la généralisation pour un rôle. **Copie fautive :** « `TeamLeader` hérite de `Technician`. » **Diagnostic :** si Alice devient chef d'équipe, il faut changer la classe d'un objet existant. **Correction :** « est un » doit rester vrai toute la vie de l'objet ; un rôle se modélise par une association nommée « chef ».

> **Piège n°5** : placer le losange du côté de la partie. **Copie fautive :** « `WorkOrder --* Intervention` » **Diagnostic :** le dessin dit que l'intervention contient le bon. **Correction :** le losange touche toujours le tout : `WorkOrder *-- Intervention`.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire une boîte de classe

**Difficulté : 1/5**

**Énoncé.** Un collègue a dessiné cette classe :

```mermaid
classDiagram
    class Machine {
        +code : str
        -running_hours : int
        +record_hours(hours : int)
        +needs_service() bool
    }
```

1. Citez le nom de la classe, ses attributs et ses opérations.
2. Un autre programme peut-il écrire directement dans `running_hours` ? Par où doit-il passer ?
3. Que rend `needs_service()` ?
4. Écrivez la classe en Python. La machine demande un entretien à partir de 500 h.

**Solution**

1. **Les trois étages.** Le nom est `Machine`. On lit ensuite deux attributs, `code` et `running_hours`, puis deux opérations, `record_hours` et `needs_service`.
2. **La visibilité.** Non : le signe `-` rend `running_hours` privé. Il faut appeler `record_hours`, qui est public.
3. **Le type de retour.** Il est écrit après la parenthèse : `bool`, soit vrai ou faux.
4. **Le code.** L'attribut privé prend un tiret bas : `_running_hours`.

```python run
SERVICE_LIMIT_HOURS = 500


class Machine:
    def __init__(self, code: str):
        self.code = code
        self._running_hours = 0

    def record_hours(self, hours: int):
        self._running_hours = self._running_hours + hours

    def needs_service(self) -> bool:
        return self._running_hours >= SERVICE_LIMIT_HOURS


press = Machine("PRESSE-03")
for hours in (320, 150, 40):
    press.record_hours(hours)
    answer = "oui" if press.needs_service() else "non"
    print(f"+ {hours} h, entretien : {answer}")
```

## Exercice 2 — Lire quatre multiplicités

**Difficulté : 2/5**

**Énoncé.** On reprend le diagramme de l'[exemple travaillé](#exemple-travaille). Pour chaque situation, dites si le modèle l'autorise.

1. Le bon `WO-2026-015` vient d'être créé et n'a aucune intervention.
2. Une intervention de 30 min n'a pas d'intervenant.
3. Karim Diallo (`T-12`) est membre de deux équipes.
4. L'équipe « Presses » n'a plus aucun membre.

**Solution**

La multiplicité `m..M` autorise un nombre $n$ d'objets liés si $m \leq n \leq M$. On compte $n$, puis on compare.

| Situation | Multiplicité à lire | $n$ | Comparaison | Verdict |
|---|---|---|---|---|
| 1. bon sans intervention | `0..*`, côté `Intervention` | 0 | $0 \leq 0$ | permise |
| 2. intervention sans intervenant | `1`, côté `Technician` | 0 | $0 < 1$ | interdite |
| 3. technicien dans deux équipes | `0..1`, côté `MaintenanceTeam` | 2 | $2 > 1$ | interdite |
| 4. équipe sans membre | `1..*`, côté `Technician` | 0 | $0 < 1$ | interdite |

```python run
SITUATIONS = (
    ("bon sans intervention", "0..*", 0),
    ("intervention sans intervenant", "1", 0),
    ("T-12 dans deux équipes", "0..1", 2),
    ("équipe sans membre", "1..*", 0),
)


def bounds(multiplicity):
    """Return (low, high); high is None when the bound is '*'."""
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

## Exercice 3 — Quel losange ?

**Difficulté : 2/5**

**Énoncé.** Le magasin de l'atelier gère les pièces détachées (`SparePart`). On hésite pour trois liens.

1. Le bon de travail et ses interventions.
2. L'équipe de maintenance et ses techniciens.
3. Le bon de travail et les pièces détachées qu'il consomme.

Choisissez le symbole de chaque lien et justifiez-le. Dites ensuite ce qui reste après la suppression d'un bon de 3 interventions et la dissolution d'une équipe de 2 techniciens.

**Solution**

1. **Composition, losange noir.** Supposons que les interventions survivent au bon supprimé. Chacune serait liée à zéro bon, alors que la multiplicité côté `WorkOrder` vaut `1`. C'est une contradiction : elles disparaissent avec lui.
2. **Agrégation, losange blanc.** Un technicien a un contrat de travail indépendant de son équipe : il lui survit.
3. **Association simple.** La pièce existe en stock avant le bon, et sa référence reste au catalogue après lui. Le bon ne la crée pas et ne la regroupe pas.

Il reste 0 intervention et 2 techniciens.

```python run
class WorkOrder:
    """Composite: creates and owns its interventions."""

    def __init__(self, order_id, requests):
        self.order_id = order_id
        self.interventions = tuple(requests)


orders = {"WO-2026-014": WorkOrder("WO-2026-014", (90, 150, 120))}
technicians = {"T-07": "Alice Martin", "T-12": "Karim Diallo"}
teams = {"Presses": ["T-07", "T-12"]}

del orders["WO-2026-014"]
del teams["Presses"]
remaining = sum(len(order.interventions) for order in orders.values())
print("Interventions restantes :", remaining)
print("Techniciens restants :", len(technicians))
```

## Exercice 4 — Où ranger la quantité ?

**Difficulté : 3/5**

**Énoncé.** Le bon `WO-2026-014` consomme 12 joints `JOINT-40` à 3,50 € et 1 kit `KIT-FILTRE-12` à 48 €. Un bon peut consommer plusieurs références, et une référence sert à plusieurs bons.

1. Un collègue ajoute un attribut `quantity` à `SparePart`. Pourquoi est-ce faux ? Et dans `WorkOrder` ?
2. Proposez une classe qui porte la quantité, et dessinez ses liens.
3. Écrivez le coût des pièces d'un bon en symboles, puis calculez-le.

**Solution**

1. **Deux mauvaises places.** Dans `SparePart`, la même quantité vaudrait pour tous les bons. Dans `WorkOrder`, elle vaudrait pour toutes les références. La quantité appartient au **couple** formé d'un bon et d'une référence.
2. **Classe d'association.** On crée `Consumption`, une ligne par couple. Le bon possède ses lignes : elles disparaissent avec lui.

```mermaid
classDiagram
    direction LR
    class WorkOrder {
        +order_id : str
        +parts_cost() float
    }
    class Consumption {
        +quantity : int
    }
    class SparePart {
        +reference : str
        +unit_price : float
    }
    WorkOrder "1" *-- "0..*" Consumption : consomme
    Consumption "0..*" --> "1" SparePart : référence
```

**Sur le schéma.**

- **Au centre.** La quantité est rangée dans la ligne de consommation.
- **Interprétation.** Un lien « plusieurs à plusieurs » devient deux liens « un à plusieurs ». Une base de données fait la même chose avec une [table de liaison](../bases-de-donnees/bases-relationnelles-sql.md).

3. **Le coût.** On additionne une ligne à la fois.

:::: calcul Coût des pièces du bon
- [3] Notons $q_i$ la quantité et $p_i$ le prix unitaire de la ligne $i$ :

  $$C = q_1\,p_1 + q_2\,p_2$$

- [4] Chaque produit est un nombre de pièces multiplié par un prix par pièce : le résultat est en euros.
- [2] Application numérique :

  $$C = 12 \times 3{,}50 + 1 \times 48$$

- [1] Résultat :

  $$C = 42 + 48 = 90 \text{ €}$$

::::

```python run
from dataclasses import dataclass


@dataclass(frozen=True)
class SparePart:
    reference: str
    unit_price: float


@dataclass(frozen=True)
class Consumption:
    part: SparePart
    quantity: int

    def cost(self):
        return self.quantity * self.part.unit_price


class WorkOrder:
    def __init__(self, order_id):
        self.order_id = order_id
        self._consumptions = []

    def consume(self, part, quantity):
        self._consumptions.append(Consumption(part, quantity))

    def parts_cost(self):
        return sum(line.cost() for line in self._consumptions)


seal = SparePart("JOINT-40", 3.5)
filter_kit = SparePart("KIT-FILTRE-12", 48.0)
order = WorkOrder("WO-2026-014")
order.consume(seal, 12)
order.consume(filter_kit, 1)
other = WorkOrder("WO-2026-015")
other.consume(seal, 2)
for each in (order, other):
    print(f"{each.order_id} : {each.parts_cost():.0f} €")
```

## Exercice 5 — Chercher le cycle

**Difficulté : 3/5**

**Énoncé.** Un logiciel a quatre paquets. Une flèche `A ⇢ B` se lit « A a besoin de B » :

- `interface ⇢ application` ;
- `application ⇢ domaine` ;
- `infrastructure ⇢ domaine` ;
- `domaine ⇢ infrastructure`, car un développeur a appelé la base de données depuis le bon de travail.

1. Trouvez le cycle.
2. On veut tester chaque paquet après ceux dont il a besoin. Montrez que c'est impossible.
3. Quel lien faut-il supprimer, et par quoi le remplacer ? Donnez ensuite un ordre de test.

**Solution**

1. **Le cycle.** `domaine ⇢ infrastructure ⇢ domaine`.
2. **Impossibilité.** Supposons qu'un ordre existe. `infrastructure` passe avant `domaine`, puisque `domaine` en a besoin. Mais `domaine` passe avant `infrastructure`, pour la raison inverse. C'est une contradiction.
3. **Correction.** On supprime `domaine ⇢ infrastructure`. Le domaine déclare une interface, `WorkOrderRepository`, et l'infrastructure la réalise. La flèche va alors dans un seul sens. Un ordre possible : `domaine`, `application`, `infrastructure`, `interface`.

![À gauche, le domaine et l'infrastructure dépendent l'un de l'autre et forment un cycle rouge ; à droite, toutes les flèches vont vers le domaine](img/uml-paquets.svg)

**Sur le schéma.**

- **À gauche.** Les deux flèches rouges forment un cycle.
- **À droite.** Le port est dans le domaine : plus aucune flèche n'en sort.
- **Interprétation.** Le paquet sans flèche sortante est le premier que l'on peut tester seul.

```python run
def test_order(needs):
    """Return an order where each package follows its needs."""
    remaining = {name: set(needed) for name, needed in needs.items()}
    order = []
    while remaining:
        ready = sorted(name for name, needed in remaining.items()
                       if not needed)
        if not ready:
            return None                # everything left waits: a cycle
        for name in ready:
            order.append(name)
            del remaining[name]
        for needed in remaining.values():
            needed.difference_update(ready)
    return order


before = {
    "interface": {"application"},
    "application": {"domaine"},
    "infrastructure": {"domaine"},
    "domaine": {"infrastructure"},
}
after = dict(before, domaine=set())
for label, needs in (("Avant", before), ("Après", after)):
    order = test_order(needs)
    print(label, ":", ", ".join(order) if order else "cycle, aucun ordre")
```

## Exercice 6 — Combien d'opérateurs habilités ?

**Difficulté : 4/5**

**Énoncé.** Un atelier a 12 machines. Chaque machine doit avoir au moins 2 opérateurs habilités, pour couvrir les absences. Chaque opérateur garde au plus 3 habilitations à jour. Le modèle s'écrit `Machine "0..3" -- "2..*" Operator`.

1. Notons $a$ le nombre de machines et $b$ le nombre d'opérateurs. Écrivez la condition entre $a$ et $b$.
2. Combien faut-il d'opérateurs au minimum ?
3. Montrez que ce nombre suffit, en construisant une répartition.
4. Un opérateur s'en va. Que devient le modèle ?

**Solution**

:::: calcul Nombre minimal d'opérateurs
- [3] On compte les habilitations des deux côtés. Chaque machine en a au moins $m = 2$, chaque opérateur au plus $M = 3$ :

  $$a\,m \leq b\,M$$

- [4] On divise par $M > 0$ pour isoler $b$ :

  $$b \geq \frac{a\,m}{M}$$

- [2] Application numérique :

  $$b \geq \frac{12 \times 2}{3} = 8$$

- [4] Avec 8 opérateurs, il y a $8 \times 3 = 24$ places pour $12 \times 2 = 24$ habilitations : chacun doit en avoir exactement 3.
- [1] Résultat :

  $$b_{\min} = 8 \text{ opérateurs}$$

::::

**Une répartition qui marche.** On numérote les opérateurs de 0 à 7 et on les prend deux par deux, en tournant. La machine 1 reçoit 0 et 1, la machine 2 reçoit 2 et 3, et ainsi de suite. Après la machine 4, on revient à 0. Les 12 machines font trois tours : chaque opérateur a 3 habilitations.

**Après un départ.** Il reste 7 opérateurs, soit au plus $7 \times 3 = 21$ habilitations, et $21 < 24$. Au moins une machine n'a plus ses deux opérateurs : il faut former quelqu'un ou relever la limite.

![Grille de 8 opérateurs et 12 machines : chaque colonne a deux cases pleines et chaque ligne en a trois](img/uml-habilitations.svg)

**Sur le graphe.**

- **Colonnes.** Une machine par colonne : deux cases pleines à chaque fois.
- **Lignes.** Un opérateur par ligne : trois cases pleines à chaque fois.
- **Interprétation.** La grille est pleine au plus juste. Aucune absence longue n'est couverte sans nouvelle formation.

```python run
MACHINES = 12
PER_MACHINE = 2
MAX_PER_OPERATOR = 3


def minimum_operators(machines, per_machine, max_per_operator):
    needed = machines * per_machine
    return (needed + max_per_operator - 1) // max_per_operator


operators = minimum_operators(MACHINES, PER_MACHINE, MAX_PER_OPERATOR)
assignment = {
    machine: {(2 * machine) % operators, (2 * machine + 1) % operators}
    for machine in range(MACHINES)
}
loads = [sum(op in team for team in assignment.values())
         for op in range(operators)]
print("Opérateurs :", operators)
print("Opérateurs par machine :", {len(t) for t in assignment.values()})
print("Machines par opérateur :", loads)
places = (operators - 1) * MAX_PER_OPERATOR
print("Après un départ :", places, "places pour",
      MACHINES * PER_MACHINE, "habilitations")
```

## Exercice 7 — Du diagramme au code (exercice pivot : diagramme de classes d'un bon de travail)

**Difficulté : 5/5**

**Énoncé.** On part du diagramme de classes de l'exemple travaillé. Le matin, Alice (`T-07`) note 90 min, Karim (`T-12`) 150 min, puis Alice 120 min sur `WO-2026-014`. L'après-midi, Karim demande 180 min. Le budget est de 480 min.

**Rappel.** Un objet garde son [invariant](../python/poo.md) si chaque méthode vérifie avant de modifier.

1. Écrivez les classes Python du paquet `domain` : `Duration`, `Intervention`, `WorkOrder`.
2. Construisez le diagramme d'objets de fin de matinée et vérifiez ses multiplicités.
3. Comptez les liens entre interventions et techniciens des deux côtés.
4. Que répond le bon à la demande de l'après-midi ? Donnez le total et le reste.

**Solution**

1. **Les classes.** `Duration` est un objet-valeur figé. `Intervention` aussi, avec une durée et le badge de son intervenant. `WorkOrder` crée ses interventions, les garde dans une liste privée et vérifie le budget.
2. **Le diagramme d'objets.** C'est celui de la [règle 5](#regle-5-verifier-avec-un-diagramme-d-objets) : un bon, trois interventions, deux techniciens. Chaque intervention a un bon et un intervenant : les multiplicités `1` sont respectées.
3. **Les liens.** Côté interventions : $1 + 1 + 1 = 3$. Côté techniciens : 2 pour Alice et 1 pour Karim, soit $2 + 1 = 3$.
4. **La demande.** On teste l'invariant.

:::: calcul Total, demande et reste
- [3] Le total $T$ est la somme des durées acceptées, et la demande $d_4$ passe si $T + d_4 \leq B$ :

  $$T = d_1 + d_2 + d_3$$

- [2] Application numérique :

  $$T = 90 + 150 + 120 = 360 \text{ min}$$

- [2] On teste la demande de l'après-midi :

  $$T + d_4 = 360 + 180 = 540 \text{ min}$$

- [4] Or $540 > 480$ : la demande est refusée et $T$ ne change pas.
- [1] Résultat :

  $$B - T = 480 - 360 = 120 \text{ min}$$

::::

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
badges = [i.performer for i in order.interventions]
links = {badge: badges.count(badge) for badge in sorted(set(badges))}
print("Liens par technicien :", links, "; total", sum(links.values()))
badge, minutes = AFTERNOON
try:
    order.add_intervention(badge, Duration(minutes))
except BudgetExceededError as error:
    print(f"Demande de {minutes} min refusée : total {error} > "
          f"{BUDGET_MINUTES} min")
total = order.total().minutes
print(f"Total : {total} min ; reste : {BUDGET_MINUTES - total} min")
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min, trois interventions et une demande de 180 min.
- **Méthode.** Le diagramme place la règle dans `WorkOrder` ; le code teste $T + d_4 = 540 > 480$.
- **Résultat.** La demande est refusée ; il reste $B - T = 120$ min.
- **Interprétation.** Chaque trait du dessin a une trace dans le code : une liste privée pour la composition, un badge pour l'association.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. UML dit-il dans quel ordre concevoir un logiciel ?
2. Dans `Client "1" -- "0..*" Order`, combien de clients une commande a-t-elle ? Combien de commandes un client a-t-il ?
3. Un hôtel a des chambres ; un club a des adhérents. Quel losange pour chaque lien ?
4. Quel trait relie `Dog` à `Animal` ? Et `PdfPrinter` à l'interface `Printer` ?
5. Chaque élève suit au moins 2 options, et chaque option accepte au plus 15 élèves. Le groupe compte 60 élèves.
   - **Question a.** Combien d'inscriptions faut-il au moins ?
   - **Question b.** Combien d'options faut-il ouvrir au moins ?

**Solution**

1. **Non.** C'est un langage, pas une méthode. À revoir : [UML](#uml-un-langage-pas-une-methode).
2. **Une commande a un client ; un client a zéro, une ou plusieurs commandes.** À revoir : [Lire une association](#regle-1-lire-une-association-et-ses-multiplicites).
3. **Losange noir pour l'hôtel, losange blanc pour le club.** Sans hôtel, plus de chambres ; sans club, les personnes restent. À revoir : [Composition et agrégation](#regle-2-choisir-entre-composition-et-agregation).
4. **Généralisation, puis réalisation.** Trait plein, puis pointillés, avec un triangle blanc. À revoir : [« Est un » ou « respecte le contrat »](#regle-3-dire-est-un-ou-respecte-le-contrat).
5. **On compte les liens des deux côtés.** À revoir : [Lire une association](#regle-1-lire-une-association-et-ses-multiplicites).
   - **Réponse a.** $60 \times 2 = 120$ inscriptions.
   - **Réponse b.** $120 / 15 = 8$ options.

## L'essentiel

- UML est un langage graphique normalisé par l'OMG, pas une méthode ; la version en vigueur est UML 2.5.1 (2017).
- Quatorze diagrammes : sept de structure (ce que le système est), sept de comportement (ce qu'il fait).
- Une classe a trois étages : nom, attributs, opérations ; `+` public, `-` privé.
- Une multiplicité, lue près d'une classe, compte les objets de cette classe liés à un objet de l'autre bout.
- Compter les liens des deux côtés donne un nombre minimal d'objets :
  - $\boldsymbol{a\,m \leq b\,M}$
- Composition, losange noir : la partie disparaît avec le tout. Agrégation, losange blanc : elle reste.
- Généralisation, trait plein : « est un ». Réalisation, pointillés : respecter un contrat.
- Les dépendances entre paquets vont vers le domaine, sans cycle.
- Image mentale : le diagramme de classes est le plan de la maison ; le diagramme d'objets est la photo de la maison habitée.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / notation | Section |
|---|---|---|
| Décrire une famille d'objets | classe à trois compartiments | La classe |
| Cacher un attribut | `-` dans le dessin, `_nom` en Python | La classe, exercice 1 |
| Relier deux classes | association, trait plein | Règle 1 |
| Dire combien d'objets sont liés | `1`, `0..1`, `0..*`, `1..*` | Règle 1, exercice 2 |
| Trouver un nombre minimal d'objets | $a\,m \leq b\,M$ | Règle 1, exercice 6 |
| Détruire les parties avec le tout | composition, losange noir | Règle 2 |
| Regrouper sans détruire | agrégation, losange blanc | Règle 2, exercice 3 |
| Ranger une quantité sur un lien | classe d'association | Exercice 4 |
| Dire « est un » | généralisation, triangle blanc | Règle 3 |
| Respecter le contrat d'une interface | réalisation, `typing.Protocol` | Règle 3 |
| Ranger le modèle | paquets, dépendances sans cycle | Règle 4, exercice 5 |
| Vérifier un modèle sur un cas | diagramme d'objets | Règle 5 |

# Ressources et liens

## Sources du cours

- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 503 et 504](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : preuve « Compter les liens de deux façons ».
- [*Diagrammes de classes UML pour la conception d'une base de données*, Loria, 2018, p. 11](https://members.loria.fr/CGodart/files/18_2_DiagrammesDeClassesUML.pdf) : agrégation, composition et vie des parties.
- [OMG, *Unified Modeling Language* 2.5.1, spécification officielle](https://www.omg.org/spec/UML/2.5.1) : référence de la notation.

## Vidéos et liens

- [Vidéo — Delphine Longuet : diagrammes de classes, 1. classes et associations](https://youtu.be/8VMMu-vcF60)
- [Vidéo — Delphine Longuet : diagrammes de classes, 2. associations particulières et héritage](https://youtu.be/nRqTXoiNUHk)
- [Pascal Roques, *UML `2.5` par la pratique*, Eyrolles, 8e édition](https://www.eyrolles.com/Livre/9782212125658)
- [Martin Fowler, *UML as Sketch* : UML pour discuter, pas pour tout décrire](https://martinfowler.com/bliki/UmlAsSketch.html)
- [Martin Fowler, *UML Mode* : esquisse, plan ou langage de programmation](https://martinfowler.com/bliki/UmlMode.html)
- [Mermaid, syntaxe du diagramme de classes](https://mermaid.js.org/syntax/classDiagram.html)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
- [Documentation Python : `typing.Protocol`, interfaces structurelles](https://docs.python.org/fr/3/library/typing.html#typing.Protocol)
