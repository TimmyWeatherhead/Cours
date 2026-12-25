---
id: Timmy-INF-CLO-DLAN-001
titre: Le langage omniprésent et les contextes délimités
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, ddd, conception-logicielle, langage-omnipresent, contextes-delimites, carte-des-contextes, sous-domaines]
metiers: [Automatisme, Développement avec l'IA]
ordre: 1
resume: Dans un atelier, « intervention » veut dire réparation pour l'un, et rendez-vous pour l'autre. Un logiciel qui mélange les deux compte faux. Ce cours apprend à écrire un vocabulaire commun avec les gens du métier, à séparer les domaines où les mots changent de sens, et à les faire dialoguer sans confusion.
---

> **Fil rouge Conception logicielle** · **Vient de** : [description d'un cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md), [les diagrammes de structure](../uml/uml2-par-la-pratique.md) · **Sert à** : [entités, objets-valeurs et agrégats](entites-objets-valeurs-agregats.md), [les tests d'abord](tests-d-abord.md), [l'architecture hexagonale](architecture-hexagonale.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Conduire », niveau 2 « Appliquer une démarche de suivi de projet en fonction des besoins métiers des clients et des utilisateurs » (prolonge le niveau 1 « Identifier les besoins métiers des clients et des utilisateurs ») ; ressource R3.03 « Analyse »

**À la fin de ce cours, vous saurez :**

- ranger les mots du métier dans le bon contexte (exercice 1) ;
- traduire une donnée, et vérifier que le code parle la langue du métier (exercices 2 et 3) ;
- classer les sous-domaines d'une entreprise (exercice 4) ;
- compter les traductions entre services et voir ce qu'elles perdent (exercices 5 et 6) ;
- prouver qu'un modèle unique contredit une règle du métier (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : un même mot, deux sens

Une PME (petite ou moyenne entreprise) d'usinage fait écrire sa **GMAO** (gestion de maintenance assistée par ordinateur). Le responsable de maintenance dit : « l'intervention sur la presse a duré 90 minutes ». Le planificateur dit : « j'ai posé une intervention mardi de 8 h à 10 h 30 ».

Le même mot désigne deux choses. Pour le premier, c'est une réparation faite. Pour le second, c'est un créneau réservé, peut-être jamais utilisé. Un développeur qui écrit une seule classe `Intervention` mélange les deux, et les calculs de durée deviennent faux.

La **conception pilotée par le domaine** (Domain-Driven Design, DDD), décrite par Eric Evans en 2003, part de là. Elle commence par le métier, ses mots et ses règles, avant de penser à la base de données ou à l'interface.

![Le même mot « intervention » : en Maintenance, une réparation faite de 90 min ; en Planification, un créneau réservé de 8 h à 10 h 30](img/ddl-deux-sens.svg)

**Sur le schéma.**

- **À gauche.** Une réparation faite : elle a une durée réelle.
- **À droite.** Une place dans un agenda : elle peut être annulée.
- **Interprétation.** Le mot est le même, les questions que l'on pose ne le sont pas.

::: facile
« Avocat » : un fruit ou un métier ?
Tout dépend de l'endroit où l'on parle.
Un logiciel a besoin que ce soit écrit.
:::

## Le domaine et l'expert métier

Le **domaine** est le champ d'activité que le logiciel sert. Ici, c'est la maintenance des machines de l'atelier : pannes, réparations, pièces de rechange, temps passé.

L'**expert métier** est la personne qui connaît ce domaine par la pratique. Dans l'entreprise, c'est la responsable de maintenance. Elle sait qu'un bon de travail a un budget d'une journée de 8 h, soit $8 \times 60 = 480$ min, et qu'un bon clos ne reçoit plus d'intervention.

Le développeur apprend ces règles de l'expert, par des entretiens et des exemples. Le [cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md) en est un premier support écrit, que le [diagramme de classes](../uml/uml2-par-la-pratique.md) prolonge.

::: facile
L'expert connaît le travail.
Le développeur connaît le code.
Le développeur pose des questions, l'expert donne des exemples.
:::

## Le langage omniprésent

Le **langage omniprésent** (en anglais « ubiquitous language ») est le vocabulaire commun à l'expert et aux développeurs. Il est précis : chaque mot a une définition écrite, et une seule dans un contexte donné.

Il est dit omniprésent parce qu'on le retrouve partout. Il sert dans les réunions, les tickets, les tests et le code. Si l'expert dit « bon de travail », le code a une classe `WorkOrder`, et non `Ticket` ou `Job`.

On le consigne dans un **glossaire**. Pour chaque terme, il donne sa définition métier, son contexte et son nom dans le code. Les noms du code sont en anglais, règle du dépôt ; le glossaire fait le pont avec le français de l'atelier.

::: facile
1 idée = 1 mot, le même pour tout le monde.
On écrit la liste des mots.
Le code utilise cette liste.
:::

## Les contextes délimités

Un **contexte délimité** (en anglais « bounded context ») est une frontière à l'intérieur de laquelle un modèle et son langage restent cohérents. Dedans, chaque mot a un seul sens. Dehors, le même mot peut en avoir un autre.

La GMAO de l'atelier compte trois contextes.

- **Maintenance.** Le bon de travail (`WorkOrder`), l'intervention (`Intervention`, réparation faite), le technicien, la machine suivie.
- **Magasin.** La pièce détachée (`SparePart`) et son niveau de stock.
- **Planification.** Le créneau d'atelier ; la machine y est une « ressource », et une « intervention » y est un créneau réservé.

```mermaid
flowchart TB
    A["GMAO de l'atelier"] --> M["Maintenance<br/>bon de travail<br/>intervention = réparation"]
    A --> G["Magasin<br/>pièce détachée<br/>niveau de stock"]
    A --> P["Planification<br/>créneau d'atelier<br/>intervention = créneau"]
```

**Sur le schéma.**

- **Case du haut.** Le logiciel entier, qui n'a pas de modèle unique.
- **Trois cases du bas.** Les trois contextes, chacun avec ses mots.
- **Mot « intervention ».** Il apparaît deux fois, avec deux définitions différentes.
- **Interprétation.** Chaque contexte garde son sens du mot ambigu. La frontière dit lequel s'applique.

::: facile
Dans 1 pièce, chaque mot a 1 seul sens.
On change de pièce : le sens peut changer.
La porte entre les 2 pièces, c'est la frontière.
:::

## Les sous-domaines : cœur, support, générique

Le domaine se découpe aussi en **sous-domaines**, selon leur valeur pour l'entreprise. Ce classement dit où mettre l'effort de conception.

- **Sous-domaine cœur.** Ce qui distingue l'entreprise et justifie d'écrire le logiciel : ici, le suivi des bons de travail et de leur budget.
- **Sous-domaine de support.** Nécessaire et propre à l'entreprise, sans la distinguer : le magasin de pièces.
- **Sous-domaine générique.** Un besoin commun à toutes les entreprises, qu'on achète ou qu'on réutilise : l'agenda de planification.

Un sous-domaine est un découpage du problème. Un contexte délimité est un découpage de la solution. Souvent, les deux coïncident, comme ici, mais ce n'est pas obligatoire.

> **À retenir** : le langage dit les mots, le contexte dit où ils valent, le sous-domaine dit où mettre l'effort.

::: facile
Un restaurant soigne ses recettes : c'est son **cœur**.
Il range sa réserve : c'est un **support**.
Il achète sa caisse enregistreuse : c'est **générique**.
:::

# Les règles et les outils

## Règle 1 : écrire le glossaire avec l'expert

Le glossaire s'écrit pendant les entretiens, avec les mots de l'expert. On note chaque terme quand il apparaît, avec une phrase de définition et le contexte où il vaut.

- **Un terme, une définition par contexte.** Si un mot a deux sens, il a deux lignes, une par contexte.
- **Un nom dans le code.** Chaque terme reçoit son nom anglais, qui ne changera plus.
- **Des exemples chiffrés.** « Un bon a un budget de 480 min » vaut mieux que « un bon a un budget ».

Le glossaire peut lui-même être du code. Chaque terme y devient un **objet-valeur** : un objet défini seulement par ses valeurs, sans identifiant, que l'on ne modifie pas après sa création (`@dataclass(frozen=True)`, voir [la programmation orientée objet](../python/poo.md)). La liste se relit et se teste comme le reste du projet.

```python run
from dataclasses import dataclass


@dataclass(frozen=True)
class Term:
    word: str
    context: str
    meaning: str
    code_name: str


GLOSSARY = (
    Term("bon de travail", "Maintenance",
         "demande de réparation d'une machine", "WorkOrder"),
    Term("intervention", "Maintenance",
         "réparation faite sur une machine", "Intervention"),
    Term("intervention", "Planification",
         "créneau réservé dans l'atelier", "Booking"),
    Term("machine", "Maintenance", "équipement suivi", "Machine"),
    Term("ressource", "Planification",
         "machine vue comme une capacité", "Resource"),
    Term("pièce détachée", "Magasin", "article stocké", "SparePart"),
)


def meanings(word):
    return {term.context: term.meaning
            for term in GLOSSARY if term.word == word}


for context, meaning in meanings("intervention").items():
    print(f"« intervention » en {context} : {meaning}")
print(f"Entrées du glossaire : {len(GLOSSARY)}")
```

::: facile
On écoute, on note le mot, on demande un exemple.
Un mot avec 2 sens prend 2 lignes.
:::

## Règle 2 : nommer le code avec les mots du glossaire

Le code reprend le langage omniprésent, sans traduction libre. Une phrase de l'expert doit pouvoir se lire dans le code.

- **Les classes.** Les noms du glossaire : `WorkOrder`, `Intervention`, `Duration`.
- **Les méthodes.** Les verbes de l'expert : « enregistrer une intervention » devient `record_intervention`.
- **Les erreurs.** Les règles de l'expert, avec ses mots : « budget du bon de travail dépassé ».

L'expert dit : « un bon a un budget de 480 min ; on y enregistre des interventions de 90, 150 et 120 min ; il reste 120 min ; une intervention de 180 min est refusée ». Le code suivant dit la même chose.

L'objet-valeur `Duration` et le bon `WorkOrder`, un **agrégat** (groupe d'objets qui protège ses règles), seront étudiés dans le [cours suivant](entites-objets-valeurs-agregats.md).

```python run
from dataclasses import dataclass, field

WORKDAY_MINUTES = 480
DONE_MINUTES = (90, 150, 120)
EXTRA_MINUTES = 180
ORDER_ID = "WO-2026-014"
MACHINE_ID = "PRESSE-03"


class WorkOrderBudgetExceeded(ValueError):
    """Expert rule: the work order budget is exceeded."""


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self):
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)

    def __sub__(self, other):
        return Duration(self.minutes - other.minutes)

    def exceeds(self, other):
        return self.minutes > other.minutes


@dataclass
class WorkOrder:
    order_id: str
    machine: str
    budget: Duration
    interventions: list[Duration] = field(default_factory=list)

    def total(self):
        return sum(self.interventions, Duration(0))

    def remaining(self):
        return self.budget - self.total()

    def record_intervention(self, duration):
        new_total = self.total() + duration
        if new_total.exceeds(self.budget):
            raise WorkOrderBudgetExceeded("budget du bon de travail dépassé")
        self.interventions.append(duration)


order = WorkOrder(ORDER_ID, MACHINE_ID, Duration(WORKDAY_MINUTES))
for minutes in DONE_MINUTES:
    order.record_intervention(Duration(minutes))
print(f"Total : {order.total().minutes} min ; "
      f"reste : {order.remaining().minutes} min")
try:
    order.record_intervention(Duration(EXTRA_MINUTES))
except WorkOrderBudgetExceeded as error:
    print(f"{EXTRA_MINUTES} min refusées : {error}")
```

**Ce que cela représente.**

- **Données.** Budget de 480 min ; interventions de 90, 150 et 120 min ; demande de 180 min.
- **Méthode.** Le total des durées $d_1$, $d_2$, $d_3$ est $T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360$ min ; avec la demande $d_4$, $T + d_4 = 360 + 180 = 540 > B = 480$ min.
- **Résultat.** Le reste vaut $R = B - T = 480 - 360 = 120$ min, et l'intervention de 180 min est refusée.
- **Interprétation.** L'expert relit le code et y reconnaît sa règle. Le langage est bien partagé.

::: facile
L'expert dit « bon de travail ».
Le code dit `WorkOrder`, partout.
L'expert peut ainsi vérifier le code.
:::

## Règle 3 : tracer la frontière d'un contexte

On trace une frontière dès qu'un mot change de sens, ou qu'une règle ne vaut que pour une partie des utilisateurs. Chaque contexte a alors son propre modèle, même pour des objets du monde qui se ressemblent.

- **Le test du mot.** « Intervention » veut dire réparation en Maintenance, créneau en Planification : deux contextes.
- **Le test de la règle.** Le budget de 480 min ne concerne que la Maintenance ; un créneau peut être annulé sans aucune réparation.
- **Le test de l'équipe.** Le magasinier et le planificateur ne parlent pas des mêmes choses : leurs besoins évoluent séparément.

Dans le code, chaque contexte devient un paquet Python, c'est-à-dire un dossier de modules (`maintenance/`, `planning/`). La Maintenance a sa classe `Intervention` (réparation faite) ; la Planification a sa classe `Booking` (créneau réservé), nom donné par le glossaire. Chacune a ses propres attributs et ses propres règles. La règle 4 montre comment les deux se parlent.

::: facile
3 questions pour trouver une frontière.
Le mot change-t-il de sens ?
La règle change-t-elle ?
Les personnes changent-elles ?
:::

## Règle 4 : dessiner la carte des contextes

La **carte des contextes** (en anglais « context map ») montre comment les contextes se parlent. Chaque flèche porte le nom d'une relation. Le contexte **amont** fournit un modèle ; le contexte **aval** l'utilise.

- **Client-fournisseur.** L'amont (fournisseur) tient compte des besoins de l'aval (client), et les deux équipes planifient ensemble. Le Magasin fournit les niveaux de stock à la Maintenance.
- **Couche anticorruption.** L'aval traduit le modèle de l'amont dans son propre langage, pour ne pas s'en laisser contaminer. La Maintenance traduit les créneaux de la Planification.
- **Noyau partagé.** Deux contextes partagent un petit morceau de modèle, modifié seulement d'un commun accord. Ici, l'identifiant de machine `PRESSE-03`, que le Magasin utilise pour rattacher chaque pièce à sa machine.

```mermaid
flowchart TB
    G["Magasin<br/>fournisseur, amont"] -->|"client-fournisseur"| M["Maintenance<br/>client, aval"]
    P["Planification<br/>logiciel acheté, amont"] -->|"couche anticorruption"| M
    K["Noyau partagé<br/>identifiant de machine"] --- M
    K --- G
```

**Sur le schéma.**

- **Flèche du Magasin.** Le Magasin est en amont : il publie les niveaux de stock dont la Maintenance a besoin.
- **Flèche de la Planification.** Elle passe par une couche anticorruption : la Maintenance ne voit jamais le mot « créneau ».
- **Case du noyau partagé.** Reliée aux deux contextes qui utilisent le même identifiant de machine.
- **Interprétation.** Chaque dépendance est nommée : on sait qui doit prévenir qui avant de changer son modèle.

**Combien de liens entre les contextes ?** Si chaque contexte parle à tous les autres, le nombre $L$ de liens croît vite avec le nombre $n$ de contextes. Avec un langage commun placé au centre, il suffit d'un lien par contexte, soit $L_c = n$.

::: demonstration Le nombre de liens entre n contextes

**Données.** Des contextes au nombre de $n$. Chaque contexte est relié à tous les autres ; un lien réunit deux contextes.

**On cherche.** Le nombre $L$ de liens.

**Raisonnement.** Démonstration directe, par double comptage : on compte les bouts de liens de deux façons.

:::: calcul Bouts de liens comptés deux fois
- [3] Chaque contexte porte un bout de lien vers chacun des $n - 1$ autres. Au total, il y a $n\,(n-1)$ bouts.
- [4] Chaque lien a exactement deux bouts. Le même total vaut donc $2\,L$ :

  $$2\,L = n\,(n-1)$$

- [1] On divise les deux membres par 2 :

  $$L = \frac{n\,(n-1)}{2}$$

::::

**Conclusion.** Tous reliés deux à deux, $n$ contextes demandent $n\,(n-1)/2$ liens (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 505](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : la somme des degrés vaut deux fois le nombre d'arêtes.

:::

![À gauche, cinq contextes tous reliés deux à deux : 10 liens ; à droite, cinq contextes reliés à un langage commun : 5 liens](img/ddl-liens.svg)

**Sur le schéma.**

- **À gauche.** Dix liens pour cinq contextes : changer un modèle peut en toucher quatre autres.
- **À droite.** Cinq liens ; le format commun, au centre, change rarement.
- **Interprétation.** Un lien absent est un lien gratuit : on relie seulement les contextes qui ont besoin de se parler.

**Traduire un modèle.** La couche anticorruption est une simple fonction de traduction. Elle reçoit un créneau de la Planification et rend des mots de la Maintenance : une durée en minutes et un identifiant de machine.

```python run
from dataclasses import dataclass
from datetime import datetime, timedelta

ONE_MINUTE = timedelta(minutes=1)
RESOURCE_PREFIX = "R-"


# Maintenance context: its own words, unaware of Planning.
@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self):
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")


# Planning context: the slot of the purchased software.
@dataclass(frozen=True)
class PlanningSlot:
    resource: str
    start: datetime
    end: datetime


def to_maintenance(slot):
    """Anticorruption layer: slot -> (machine, duration)."""
    machine = slot.resource.removeprefix(RESOURCE_PREFIX)
    elapsed = slot.end - slot.start
    minutes = elapsed // ONE_MINUTE
    return machine, Duration(minutes)


slot = PlanningSlot("R-PRESSE-03", datetime(2026, 12, 8, 8, 0),
                    datetime(2026, 12, 8, 10, 30))
machine, duration = to_maintenance(slot)
print(f"Machine : {machine} ; durée : {duration.minutes} min")
```

**Ce que cela représente.**

- **Données.** Créneau de 8 h 00 à 10 h 30 sur la ressource `R-PRESSE-03`.
- **Méthode.** On exprime le début $t_d$ et la fin $t_f$ en minutes depuis minuit, puis on soustrait : $d = t_f - t_d = (10 \times 60 + 30) - 8 \times 60 = 630 - 480 = 150$ min.
- **Résultat.** La Maintenance reçoit la machine `PRESSE-03` et une durée $d = 150$ min.
- **Interprétation.** Si le logiciel de planification change de format, seule la traduction change : le modèle de la Maintenance reste intact.

**Ce qu'une traduction oublie.** Le créneau contient un jour et une heure ; la durée ne les garde pas. Peut-on revenir en arrière ? Notons $f$ la traduction. Elle est **réversible** s'il existe une fonction $g$ qui redonne toujours la valeur de départ.

::: demonstration Une traduction réversible ne confond jamais deux valeurs

**Données.** Une traduction $f$ et une traduction retour $g$. Pour toute valeur de départ $x$, on a $g(f(x)) = x$.

**On cherche.** Une preuve que deux valeurs différentes ont des traductions différentes.

**Raisonnement.** Démonstration par contraposée : on part de deux valeurs qui ont la même traduction, et on montre qu'elles sont égales.

:::: calcul Même traduction, donc même valeur
- [3] Supposons $f(x) = f(y)$.
- [4] On applique $g$ aux deux membres. Une fonction donne un seul résultat pour une même entrée :

  $$g(f(x)) = g(f(y))$$

- [4] Par hypothèse, le membre de gauche vaut $x$ et celui de droite vaut $y$.
- [1] On obtient :

  $$x = y$$

::::

**Conclusion.** Si deux valeurs différentes se traduisent de la même façon, aucun retour n'est possible (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 128](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf), problème `4.26` : si la composée est injective, la première fonction appliquée l'est aussi.

:::

Oublier est parfois voulu : la Maintenance n'a pas besoin de l'heure. Il faut seulement le décider, et l'écrire.

::: facile
Un traducteur se tient entre les 2 services.
Chacun garde ses mots.
Attention : une traduction peut oublier des détails.
:::

## Règle 5 : classer les sous-domaines

Deux questions suffisent pour classer un sous-domaine. Ce besoin distingue-t-il l'entreprise ? Existe-t-il une solution toute faite sur le marché ?

- **Distinctif.** Sous-domaine cœur : on le conçoit avec soin, en DDD complet, avec les meilleurs développeurs.
- **Non distinctif et sans solution du marché.** Sous-domaine de support : on l'écrit, plus simplement.
- **Non distinctif avec solution du marché.** Sous-domaine générique : on l'achète, et on s'en protège par une couche anticorruption.

```python run
CORE = "cœur"
SUPPORTING = "support"
GENERIC = "générique"


def classify(distinctive, on_the_market):
    if distinctive:
        return CORE
    return GENERIC if on_the_market else SUPPORTING


def test_maintenance_is_core():
    assert classify(distinctive=True, on_the_market=False) == CORE


def test_store_is_supporting():
    assert classify(distinctive=False, on_the_market=False) == SUPPORTING


def test_planning_is_generic():
    assert classify(distinctive=False, on_the_market=True) == GENERIC


TESTS = (test_maintenance_is_core, test_store_is_supporting,
         test_planning_is_generic)
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis")
```

::: facile
Est-ce notre point fort ? On le fait nous-mêmes, avec soin.
Est-ce banal et déjà vendu ? On l'achète.
Le reste ? On le fait simplement.
:::

## Tableau des termes

| Terme | Définition | Exemple (GMAO de l'atelier) |
|---|---|---|
| Domaine | champ d'activité que le logiciel sert | la maintenance des machines |
| Expert métier | personne qui connaît le domaine par la pratique | la responsable de maintenance |
| Langage omniprésent | vocabulaire commun à l'expert et au code | « bon de travail », `WorkOrder` |
| Glossaire | liste écrite des termes, définitions et noms dans le code | 6 entrées, dont 2 pour « intervention » |
| Contexte délimité | frontière où un modèle et ses mots restent cohérents | Maintenance, Magasin, Planification |
| Carte des contextes | dessin des relations entre contextes | Magasin vers Maintenance |
| Client-fournisseur | l'amont tient compte des besoins de l'aval | stock des pièces |
| Couche anticorruption | traduction du modèle amont dans le langage aval | créneau de 150 min vers `Duration` |
| Noyau partagé | petit modèle commun, modifié d'un commun accord | identifiant `PRESSE-03` |
| Sous-domaine cœur, support, générique | valeur du besoin pour l'entreprise | Maintenance, Magasin, Planification |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Cas d'utilisation<br/>besoins de l'atelier"] --> B["Langage et contextes<br/>ce cours"]
    B --> C["Entités, objets-valeurs<br/>et agrégats"]
    C --> D["Tests d'abord<br/>invariants vérifiés"]
    D --> E["Architecture hexagonale<br/>ports et adaptateurs"]
```

Les [cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md) ont décrit ce que les utilisateurs de la GMAO veulent faire. Ce cours en tire le vocabulaire et les frontières : trois contextes, un glossaire, une carte de leurs relations.

Le cours suivant, [Entités, objets-valeurs et agrégats](entites-objets-valeurs-agregats.md), modélise l'intérieur du contexte Maintenance. Le bon `WO-2026-014` y deviendra un agrégat qui protège son budget de 480 min. Les [tests d'abord](tests-d-abord.md) vérifieront cette règle sans base de données.

L'[architecture hexagonale](architecture-hexagonale.md) placera enfin la couche anticorruption et le dépôt des bons de travail hors du domaine, à côté de la [base de données relationnelle](../bases-de-donnees/bases-relationnelles-sql.md).

# Exemple travaillé

L'équipe de développement rencontre la responsable de maintenance pour lancer la GMAO. Elle doit sortir de la réunion avec un glossaire, des contextes et une première carte.

**Étape 1, écouter et noter les phrases.** L'expert raconte une journée type. « J'ouvre un bon de travail sur la PRESSE-03, budget d'une journée. Le technicien enregistre ses interventions. Il sort des pièces du magasin. Le planificateur réserve des créneaux. »

**Étape 2, relever les termes.** On souligne les noms et les verbes du métier : bon de travail, budget, intervention, technicien, pièce, magasin, créneau, réserver, enregistrer. Chacun reçoit une définition, relue par l'expert.

**Étape 3, repérer les ambiguïtés.** Le planificateur appelle aussi « intervention » le créneau qu'il réserve. On demande : « un créneau annulé compte-t-il dans le budget ? » La réponse est non. Les deux sens ont des règles différentes : il faut deux contextes.

**Étape 4, tracer les contextes et la carte.** On sépare Maintenance, Magasin et Planification. La Planification est un logiciel acheté : la Maintenance s'en protège par une couche anticorruption. Le Magasin fournit les stocks en relation client-fournisseur.

**Étape 5, vérifier sur un cas chiffré.** Le bon `WO-2026-014` a reçu trois interventions faites. Le planificateur a aussi réservé un créneau de 13 h 30 à 16 h 30, pas encore réalisé. On calcule le temps travaillé $T$, somme des durées $d_1$, $d_2$, $d_3$ des interventions faites :

$$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360\ \text{min}$$

Le créneau, traduit par la couche anticorruption, durerait $c = t_f - t_d = (16 \times 60 + 30) - (13 \times 60 + 30) = 990 - 810 = 180$ min. S'il était réalisé tel quel, le total vaudrait $T + c = 360 + 180 = 540$ min, au-delà du budget $B = 480$ min.

**Ce que cela représente.**

- **Données.** Budget de 480 min ; interventions faites de 90, 150 et 120 min ; créneau réservé de 180 min.
- **Méthode.** Total fait $T = 360$ min ; reste $R = B - T = 480 - 360 = 120$ min ; créneau comparé au reste : $c = 180 > R = 120$ min.
- **Résultat.** Le créneau dépasse le reste du bon de $c - R = 180 - 120 = 60$ min.
- **Interprétation.** Le planificateur doit raccourcir le créneau à 120 min ou demander un nouveau bon : la règle de la Maintenance guide la Planification sans s'y mélanger.

L'exercice 7 refait ces calculs en Python, et montre ce qui se passerait avec un modèle unique.

# Pièges classiques

> **Piège classique** : vouloir un modèle unique pour toute l'entreprise. **Copie fautive :** « une classe `Intervention`, avec les champs de tous les services. » **Diagnostic :** `technician` est vide pour un créneau, `end` est inutile pour une réparation. Un champ souvent vide signale deux contextes mêlés. **Correction :** une classe par contexte, et une traduction entre les deux.

> **Piège n°2** : découper par couches techniques. **Copie fautive :** « contexte base de données, contexte interface web. » **Diagnostic :** aucun expert métier ne reconnaît ces mots ; une même règle se retrouve éclatée. **Correction :** des noms du métier, Maintenance ou Magasin, chacun avec ses propres règles.

> **Piège n°3** : traduire librement le vocabulaire. **Copie fautive :** « l'expert dit *clore un bon de travail*, le code dit `ticket.archive()`. » **Diagnostic :** chaque échange demande une traduction de tête. **Correction :** `work_order.close()`. Chaque nom du domaine figure dans le glossaire, en face d'un terme de l'expert.

> **Piège n°4** : laisser entrer les mots du voisin. **Copie fautive :** « `work_order.add(slot)`, où `slot` vient du logiciel de planification. » **Diagnostic :** si ce logiciel change, le bon de travail change aussi. **Correction :** on traduit à la frontière : le bon ne reçoit qu'une `Duration`.

> **Piège n°5** : croire qu'une traduction garde tout. **Copie fautive :** « la durée est de 150 min, on retrouvera l'heure plus tard. » **Diagnostic :** beaucoup de créneaux durent 150 min ; l'heure est perdue. **Correction :** si l'heure doit servir, on garde aussi le numéro du créneau (exercice 6).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Ranger les mots dans les contextes

**Difficulté : 1/5**

**Énoncé.** Un compte rendu d'entretien contient neuf termes : bon de travail, intervention (réparation), technicien, machine, pièce détachée, niveau de stock, créneau, intervention (créneau réservé), ressource.

1. Rangez chaque terme dans son contexte : Maintenance, Magasin ou Planification.
2. Combien d'entrées le glossaire a-t-il ? Combien de mots différents ?
3. Quels mots désignent le même objet du monde, vu par deux contextes ?

**Solution**

| Contexte | Termes | Nombre |
|---|---|---|
| Maintenance | bon de travail, intervention (réparation), technicien, machine | 4 |
| Magasin | pièce détachée, niveau de stock | 2 |
| Planification | créneau, intervention (créneau réservé), ressource | 3 |

Le glossaire a $4 + 2 + 3 = 9$ entrées. « Intervention » en occupe deux : il reste 8 mots différents. « Machine » et « ressource » désignent toutes les deux la presse.

## Exercice 2 — Traduire un créneau

**Difficulté : 2/5**

**Énoncé.** La Planification envoie à la Maintenance un créneau réalisé sur la ressource `R-PRESSE-03`, de 13 h 30 à 15 h 30. Le bon `WO-2026-014` a déjà reçu 360 min d'interventions, pour un budget de 480 min.

1. Traduisez le créneau dans les mots de la Maintenance.
2. Le bon peut-il l'accepter ? Combien de minutes restera-t-il ?

**Solution**

:::: calcul Durée traduite et reste
- [3] La durée est l'écart entre la fin et le début, en minutes depuis minuit :

  $$d = t_f - t_d$$

- [3] Avec un total $T$ et un budget $B$, le reste après l'ajout vaut :

  $$R = B - (T + d)$$

- [2] Début et fin : $t_d = 13 \times 60 + 30 = 810$ min et $t_f = 15 \times 60 + 30 = 930$ min, donc $d = 120$ min.
- [4] On vérifie la règle du bon : $T + d = 360 + 120 = 480 \leq 480$. L'égalité est permise.
- [1] Résultat :

  $$R = 480 - 480 = 0 \text{ min}$$

::::

La Maintenance reçoit la machine `PRESSE-03` et une intervention de 120 min. Le bon l'accepte ; son budget est alors épuisé.

```python run
from datetime import datetime, timedelta

BUDGET_MINUTES = 480
DONE_MINUTES = 360
RESOURCE_PREFIX = "R-"


def to_maintenance(resource, start, end):
    """Anticorruption layer: planning words -> maintenance words."""
    minutes = (end - start) // timedelta(minutes=1)
    return resource.removeprefix(RESOURCE_PREFIX), minutes


machine, minutes = to_maintenance(
    "R-PRESSE-03",
    datetime(2026, 12, 8, 13, 30), datetime(2026, 12, 8, 15, 30))
new_total = DONE_MINUTES + minutes
print(f"{machine} : intervention de {minutes} min")
print("Acceptée :", "oui" if new_total <= BUDGET_MINUTES else "non")
print(f"Reste : {BUDGET_MINUTES - new_total} min")
```

## Exercice 3 — Le code parle-t-il la langue du métier ?

**Difficulté : 2/5**

**Énoncé.** L'expert dit : « Le magasinier **sort** une **pièce détachée** ; le **niveau de stock** baisse ; sous le **seuil d'alerte**, on **commande**. » Un développeur a écrit :

```text
class Item:
    def process(self, n):
        self.data = self.data - n
        if self.data < self.min_val:
            self.trigger()
```

1. Relevez les cinq noms que l'expert ne reconnaîtrait pas.
2. Proposez un nom du métier pour chacun.

**Solution**

| Nom du code | Mot de l'expert | Nouveau nom |
|---|---|---|
| `Item` | pièce détachée | `SparePart` |
| `process` | sortir | `withdraw` |
| `data` | niveau de stock | `stock_level` |
| `min_val` | seuil d'alerte | `alert_threshold` |
| `trigger` | commander | `reorder` |

Le code corrigé se lit comme la phrase de l'expert. On peut même le vérifier : le programme compare les noms publics de la classe avec ceux du glossaire.

```python run
GLOSSARY = {
    "sortir": "withdraw", "niveau de stock": "stock_level",
    "seuil d'alerte": "alert_threshold", "commander": "reorder",
}


class SparePart:
    def __init__(self, stock_level, alert_threshold):
        self.stock_level = stock_level
        self.alert_threshold = alert_threshold

    def withdraw(self, quantity):
        if quantity > self.stock_level:
            raise ValueError("stock insuffisant")
        self.stock_level -= quantity
        if self.stock_level < self.alert_threshold:
            self.reorder()

    def reorder(self):
        print(f"Commande : il reste {self.stock_level} pièces")


part = SparePart(stock_level=12, alert_threshold=5)
part.withdraw(5)
print("Stock :", part.stock_level)
part.withdraw(3)
names = {name for name in dir(part) if not name.startswith("_")}
unknown = sorted(names - set(GLOSSARY.values()))
print("Noms absents du glossaire :", unknown or "aucun")
```

## Exercice 4 — Où mettre l'effort dans une pizzeria ?

**Difficulté : 3/5**

**Énoncé.** Une chaîne de pizzerias promet : « livré chaud en 25 minutes, ou remboursé ». Elle veut un logiciel qui couvre quatre besoins :

- le paiement par carte ;
- le calcul des tournées de livraison ;
- la gestion de la réserve d'ingrédients, avec des règles propres à la chaîne ;
- l'envoi de messages aux clients.

1. Classez chaque besoin : cœur, support ou générique.
2. Lequel confier aux développeurs les plus expérimentés ?
3. Pour lequel faut-il une couche anticorruption ?

**Solution**

| Besoin | Distingue-t-il la chaîne ? | Existe-t-il sur le marché ? | Classe |
|---|---|---|---|
| paiement | non | oui | générique |
| tournées | oui, c'est la promesse | peu importe | cœur |
| réserve | non | non, règles propres | support |
| messages | non | oui | générique |

**L'effort.** Il va aux tournées : c'est là que se joue la promesse des 25 minutes.

**La couche anticorruption.** Elle protège des deux logiciels achetés, le paiement et les messages. Si le fournisseur change, seule la traduction change.

**Attention au contexte.** Pour une entreprise qui vend un service de paiement, le paiement serait le cœur. La classe dépend de l'entreprise, pas du sujet.

## Exercice 5 — Relier les services sans se noyer

**Difficulté : 3/5**

**Énoncé.** Une usine a quatre logiciels qui échangent tous entre eux, par des traductions deux à deux. Elle prévoit d'en avoir huit.

1. Combien de liens faut-il aujourd'hui ? Et avec huit logiciels ?
2. On ajoute un $(n+1)$-ième logiciel. Combien de liens nouveaux faut-il ?
3. À partir de combien de logiciels un langage commun, avec un lien par logiciel, demande-t-il moins de liens ?

**Solution**

:::: calcul Liens deux à deux et langage commun
- [3] Le nombre de liens deux à deux est celui démontré dans la règle 4 :

  $$L = \frac{n\,(n-1)}{2}$$

- [2] Pour quatre logiciels, $L = 4 \times 3 / 2 = 6$ liens. Pour huit, $L = 8 \times 7 / 2 = 28$ liens.
- [4] Le nouveau logiciel se relie à chacun des $n$ logiciels en place : il faut $n$ liens de plus.
- [3] Le langage commun demande $L_c = n$ liens. Il est meilleur quand :

  $$\frac{n\,(n-1)}{2} > n$$

- [4] Le nombre $n$ est positif : on divise les deux membres par $n$ sans changer le sens, puis on multiplie par 2. Il reste $n - 1 > 2$.
- [1] Résultat :

  $$n > 3$$

::::

**Conclusion.** Dès quatre logiciels, le langage commun demande moins de liens : 4 au lieu de 6. Avec huit, l'écart est net : 8 au lieu de 28.

```python run
from itertools import combinations

for size in (3, 4, 5, 8):
    pairs = list(combinations(range(size), 2))
    formula = size * (size - 1) // 2
    print(f"{size} logiciels : {len(pairs)} liens "
          f"(formule : {formula}), langage commun : {size}")
```

## Exercice 6 — Ce que la traduction oublie

**Difficulté : 4/5**

**Énoncé.** L'atelier ouvre de 8 h à 17 h. Un créneau commence et finit à une heure ronde ou à une demi-heure, le même jour. La couche anticorruption traduit un créneau en une durée.

1. Combien de créneaux différents existe-t-il dans une journée ?
2. Combien de durées différentes donnent-ils ?
3. Peut-on retrouver le créneau à partir de la durée ? Justifiez.
4. La Maintenance doit maintenant afficher l'heure de l'intervention. Que changer dans la traduction ?

**Solution**

:::: calcul Créneaux et durées d'une journée
- [3] Avec $m$ demi-heures dans la journée, il y a $m + 1$ heures possibles. Un créneau est une paire d'heures différentes : la plus petite est le début.
- [3] Le nombre de paires est celui des liens entre $m + 1$ points :

  $$N = \frac{(m+1)\,m}{2}$$

- [2] De 8 h à 17 h, il y a 9 h, soit $m = 18$ demi-heures :

  $$N = \frac{19 \times 18}{2} = 171 \text{ créneaux}$$

- [4] La durée va d'une à $m$ demi-heures : il n'y a que $m$ durées possibles.
- [1] Résultat :

  $$171 \text{ créneaux pour } 18 \text{ durées}$$

::::

![Deux créneaux différents, de 8 h à 10 h 30 et de 13 h 30 à 16 h, donnent la même durée de 150 min](img/ddl-oubli.svg)

**Sur le schéma.**

- **À gauche.** Deux créneaux différents.
- **À droite.** Une seule durée : les deux flèches se rejoignent.
- **Interprétation.** Depuis 150 min, on ne sait plus quelle flèche remonter.

**Le retour est impossible.** Deux créneaux différents ont la même traduction. D'après la démonstration de la règle 4, aucune fonction ne peut revenir en arrière.

**La correction.** On traduit le créneau en trois mots de la Maintenance : la machine, la durée et l'heure de début. On n'importe pas le créneau entier : son champ « réservé par » n'intéresse pas la Maintenance.

```python run
from collections import Counter
from itertools import combinations

OPENING = 8 * 60
CLOSING = 17 * 60
STEP = 30

times = range(OPENING, CLOSING + STEP, STEP)
slots = list(combinations(times, 2))
durations = Counter(end - start for start, end in slots)
print("Créneaux :", len(slots), "; durées :", len(durations))
print("Créneaux de 150 min :", durations[150])
richer = {(start, end - start) for start, end in slots}
print("Avec l'heure de début :", len(richer), "valeurs différentes")
```

## Exercice 7 — Un seul modèle pour tout l'atelier ? (exercice pivot : séparer les contextes)

**Difficulté : 5/5**

**Énoncé.** Un développeur propose une seule classe `Intervention`, partagée par la Maintenance et la Planification. Le bon `WO-2026-014`, de budget 480 min, a reçu trois réparations de 90, 150 et 120 min. Le planificateur a réservé un créneau de 180 min, pas encore réalisé. Règle de l'expert : « le budget compte le temps travaillé ».

**Rappel.** Le [bon de travail](../python/poo.md) refuse tout ajout qui ferait passer son total au-dessus du budget.

1. Avec le modèle unique, quel total le bon voit-il ?
2. Un technicien demande à noter une réparation de 60 min. Que répond le modèle unique ? Que devrait-il répondre ?
3. Démontrez que le modèle unique contredit la règle de l'expert.
4. Quel découpage corrige le problème ? De combien le créneau dépasse-t-il le reste ?

**Solution**

1. **Le total du modèle unique.** Il additionne tout ce qui s'appelle « intervention » : $360 + 180 = 540$ min.
2. **La demande de 60 min.** Le modèle unique la refuse, car $540 + 60 > 480$. Le temps travaillé serait pourtant de $360 + 60 = 420$ min : la bonne réponse est oui.
3. **La preuve.** On suppose le modèle juste, et on arrive à une contradiction.

::: demonstration

**Données.** Un budget $B$, un temps travaillé $T$, un créneau réservé $c$ non réalisé et une réparation demandée $d$. On a $T + d \leq B$ et $T + c + d > B$.

**On cherche.** Une preuve que le modèle unique ne respecte pas la règle de l'expert.

**Raisonnement.** Démonstration par l'absurde : supposons que le modèle unique respecte la règle.

:::: calcul Deux réponses pour une même demande
- [3] Le modèle unique additionne réparations et créneaux. Son total est $T_u = T + c$.
- [4] Or $T_u + d = T + c + d > B$ : il refuse la demande.
- [4] La règle ne compte que le temps travaillé. Comme $T + d \leq B$, elle accepte la demande.
- [2] Avec les nombres de l'énoncé : $T_u + d = 600 > 480$, et $T + d = 420 \leq 480$.
- [1] La même demande serait acceptée et refusée : c'est une contradiction. La supposition est fausse.

::::

**Conclusion.** Dès qu'un créneau non réalisé remplit ces deux conditions, le modèle unique refuse à tort une demande, en min, que la règle accepte.

:::

4. **Le découpage.** Deux contextes : la Planification garde ses créneaux, la Maintenance ne compte que les réparations. Un créneau réalisé passe par la couche anticorruption. Le reste vaut $480 - 360 = 120$ min ; le créneau de 180 min le dépasse de 60 min.

![Deux barres comparées au budget de 480 min : le modèle unique monte à 540 min, la Maintenance seule à 360 min avec un reste de 120 min](img/ddl-budget.svg)

**Sur le graphe.**

- **En haut.** Le modèle unique dépasse le budget : il bloque le bon.
- **En bas.** Seul le temps travaillé compte ; il reste 120 min.
- **Interprétation.** Les nombres sont les mêmes. C'est le sens du mot « intervention » qui change la réponse.

```python run
BUDGET = 480
REPAIRS = (90, 150, 120)
BOOKED_SLOT = 180
REQUEST = 60


def accepts(total, request):
    return total + request <= BUDGET


worked = sum(REPAIRS)
single_model = worked + BOOKED_SLOT
for label, total in (("Modèle unique", single_model),
                     ("Maintenance seule", worked)):
    answer = "acceptés" if accepts(total, REQUEST) else "refusés"
    print(f"{label} : total {total} min, {REQUEST} min {answer}")
remaining = BUDGET - worked
print(f"Reste : {remaining} min ; le créneau dépasse de "
      f"{BOOKED_SLOT - remaining} min")
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min, temps travaillé $T = 360$ min, créneau $c = 180$ min.
- **Méthode.** On compare la même demande dans les deux modèles : $T + d = 420$ min contre $T + c + d = 600$ min.
- **Résultat.** Le modèle unique refuse, la Maintenance accepte ; le créneau dépasse le reste de $180 - 120 = 60$ min.
- **Interprétation.** Le planificateur le sait avant la visite : il raccourcit le créneau ou demande un nouveau bon.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Dans une école, « classe » désigne un groupe d'élèves pour l'un, une salle pour l'autre. Que faire ?
2. L'expert dit « livrer une commande ». Le code dit `order.set_status(3)`. Que proposez-vous ?
3. Vous utilisez un logiciel de paie acheté. Comment éviter que ses mots envahissent votre code ?
4. Une boulangerie : le logiciel de recettes est-il cœur, support ou générique ? Et la comptabilité ?
5. Six services échangent tous entre eux.
   - **Question a.** Combien de liens faut-il ?
   - **Question b.** Et avec un langage commun au centre ?

**Solution**

1. **Deux contextes, deux définitions.** À revoir : [Tracer la frontière](#regle-3-tracer-la-frontiere-d-un-contexte).
2. **`order.deliver()`.** Le code reprend le verbe de l'expert. À revoir : [Nommer le code](#regle-2-nommer-le-code-avec-les-mots-du-glossaire).
3. **Par une couche anticorruption.** Une fonction traduit à la frontière. À revoir : [La carte des contextes](#regle-4-dessiner-la-carte-des-contextes).
4. **Les recettes sont le cœur, la comptabilité est générique.** À revoir : [Classer les sous-domaines](#regle-5-classer-les-sous-domaines).
5. **On compte les bouts de liens.** À revoir : [La carte des contextes](#regle-4-dessiner-la-carte-des-contextes) et l'exercice 5.
   - **Réponse a.** $6 \times 5 / 2 = 15$ liens.
   - **Réponse b.** 6 liens.

## L'essentiel

- La conception pilotée par le domaine part du métier : ses mots, ses règles, son expert.
- Le langage omniprésent est écrit dans un glossaire, avec le nom de chaque terme dans le code.
- Un contexte délimité est une frontière où chaque mot n'a qu'un sens. On en trace une dès qu'un mot ou une règle change.
- La carte des contextes nomme les relations : client-fournisseur, couche anticorruption, noyau partagé.
- Relier tous les contextes deux à deux coûte vite cher :
  - $\boldsymbol{L = n\,(n-1)/2}$
- Une traduction qui confond deux valeurs ne permet pas de revenir en arrière.
- L'effort de conception va au sous-domaine cœur ; le générique s'achète.
- Image mentale : des pièces séparées par des portes, avec un interprète à chaque porte.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Fixer le vocabulaire avec l'expert | glossaire : terme, contexte, définition, nom dans le code | Règle 1, exercice 1 |
| Écrire le code du domaine | noms et verbes du glossaire | Règle 2, exercice 3 |
| Savoir s'il faut deux contextes | test du mot, de la règle, de l'équipe | Règle 3 |
| Relier deux contextes | client-fournisseur, anticorruption, noyau partagé | Règle 4 |
| Compter les liens deux à deux | $L = n\,(n-1)/2$ | Règle 4, exercice 5 |
| Se protéger d'un logiciel acheté | couche anticorruption : une fonction | Règle 4, exercice 2 |
| Savoir ce qu'une traduction perd | deux valeurs, une seule traduction | Règle 4, exercice 6 |
| Décider où mettre l'effort | cœur, support ou générique | Règle 5, exercice 4 |
| Écarter un modèle unique | démonstration par l'absurde | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 505 pour le nombre de liens, p. 128 pour la traduction réversible.
- [Eric Evans, ressources sur la conception pilotée par le domaine (Domain Language)](https://www.domainlanguage.com/ddd/) : auteur du livre de 2003.
- [Eric Evans, *DDD Reference*, résumé des définitions et des relations entre contextes](https://www.domainlanguage.com/ddd/reference/)

## Vidéos et liens

- [Vidéo — Zerofiltre tech : qu'est-ce que le Domain-Driven Design ?](https://youtu.be/zvyED3wfxfs)
- [Vidéo — Peaks : les Bounded Contexts, un jeu de stratégie](https://youtu.be/_yf4iq0m9b8)
- [Martin Fowler, *Ubiquitous Language*](https://martinfowler.com/bliki/UbiquitousLanguage.html)
- [Martin Fowler, *Bounded Context*](https://martinfowler.com/bliki/BoundedContext.html)
- [Vaughn Vernon, *Implementing Domain-Driven Design* (Addison-Wesley, 2013)](https://www.informit.com/store/implementing-domain-driven-design-9780321834577)
- [DDD Crew, les relations de la carte des contextes](https://github.com/ddd-crew/context-mapping)
- [DDD Crew, classer les sous-domaines (core domain charts)](https://github.com/ddd-crew/core-domain-charts)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
- [Documentation Python : `datetime`, dates et heures](https://docs.python.org/fr/3/library/datetime.html)
