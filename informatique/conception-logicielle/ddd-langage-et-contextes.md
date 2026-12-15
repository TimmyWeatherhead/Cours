---
id: Timmy-INF-CLO-DLAN-001
titre: Le langage omniprésent et les contextes délimités
niveau: intermediaire
classe: BAC+2
tags: [but-informatique, ddd, conception-logicielle, langage-omnipresent, contextes-delimites, carte-des-contextes, sous-domaines]
ordre: 1
resume: La conception pilotée par le domaine (DDD) part du métier avant la technique. On écrit avec l'expert métier un langage commun, le langage omniprésent, puis on découpe le logiciel en contextes délimités où chaque mot n'a qu'un sens. Appliqué à la GMAO d'une PME d'usinage, ce découpage sépare la Maintenance, le Magasin et la Planification, et dit comment ils se parlent.
---

> **Fil rouge (conception logicielle pilotée par le domaine)** · **Référentiel : Eric Evans, *Domain-Driven Design* (2003) ; Vaughn Vernon, *Implementing Domain-Driven Design* (2013)** · **Vient de** : [Description textuelle d'un scénario (cas d'utilisation)](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md), [Langage de modélisation unifié (UML) par la pratique](../uml/uml2-par-la-pratique.md) · **Sert à** : [Entités, objets-valeurs et agrégats](entites-objets-valeurs-agregats.md), [Les tests d'abord](tests-d-abord.md), [L'architecture hexagonale](architecture-hexagonale.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Conduire », niveau 2 « Appliquer une démarche de suivi de projet en fonction des besoins métiers des clients et des utilisateurs » (prolonge le niveau 1 « Identifier les besoins métiers des clients et des utilisateurs ») ; ressource R3.03 « Analyse »

# Ce que la méthode représente

## Le problème : un même mot, deux sens

Une PME (petite ou moyenne entreprise) d'usinage fait écrire sa **GMAO** (gestion de maintenance assistée par ordinateur). Le responsable de maintenance dit : « l'intervention sur la presse a duré 90 minutes ». Le planificateur dit : « j'ai posé une intervention mardi de 8 h à 10 h 30 ».

Le même mot désigne deux choses. Pour le premier, c'est une réparation faite. Pour le second, c'est un créneau réservé, peut-être jamais utilisé. Un développeur qui écrit une seule classe `Intervention` mélange les deux, et les calculs de durée deviennent faux.

La **conception pilotée par le domaine** (Domain-Driven Design, DDD), décrite par Eric Evans en 2003, part de là. Elle commence par le métier, ses mots et ses règles, avant de penser à la base de données ou à l'interface.

## Le domaine et l'expert métier

Le **domaine** est le champ d'activité que le logiciel sert. Ici, c'est la maintenance des machines de l'atelier : pannes, réparations, pièces de rechange, temps passé.

L'**expert métier** est la personne qui connaît ce domaine par la pratique. Dans l'entreprise, c'est la responsable de maintenance. Elle sait qu'un bon de travail a un budget d'une journée de 8 h, soit $8 \times 60 = 480$ min, et qu'un bon clos ne reçoit plus d'intervention.

Le développeur apprend ces règles de l'expert, par des entretiens et des exemples. Le [cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md) en est un premier support écrit, que le [diagramme de classes](../uml/uml2-par-la-pratique.md) prolonge.

## Le langage omniprésent

Le **langage omniprésent** (en anglais « ubiquitous language ») est le vocabulaire commun à l'expert et aux développeurs. Il est précis : chaque mot a une définition écrite, et une seule dans un contexte donné.

Il est dit omniprésent parce qu'on le retrouve partout. Il sert dans les réunions, les tickets, les tests et le code. Si l'expert dit « bon de travail », le code a une classe `WorkOrder`, et non `Ticket` ou `Job`.

On le consigne dans un **glossaire**. Pour chaque terme, il donne sa définition métier, son contexte et son nom dans le code. Les noms du code sont en anglais, règle du dépôt ; le glossaire fait le pont avec le français de l'atelier.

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

## Les sous-domaines : cœur, support, générique

Le domaine se découpe aussi en **sous-domaines**, selon leur valeur pour l'entreprise. Ce classement dit où mettre l'effort de conception.

- **Sous-domaine cœur.** Ce qui distingue l'entreprise et justifie d'écrire le logiciel : ici, le suivi des bons de travail et de leur budget.
- **Sous-domaine de support.** Nécessaire et propre à l'entreprise, sans la distinguer : le magasin de pièces.
- **Sous-domaine générique.** Un besoin commun à toutes les entreprises, qu'on achète ou qu'on réutilise : l'agenda de planification.

Un sous-domaine est un découpage du problème. Un contexte délimité est un découpage de la solution. Souvent, les deux coïncident, comme ici, mais ce n'est pas obligatoire.

# Les règles et les outils

## Règle 1 — Écrire le glossaire avec l'expert métier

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

## Règle 2 — Nommer le code avec les mots du glossaire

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
    """Règle de l'expert : budget du bon de travail dépassé."""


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

## Règle 3 — Tracer la frontière d'un contexte : un mot, un sens

On trace une frontière dès qu'un mot change de sens, ou qu'une règle ne vaut que pour une partie des utilisateurs. Chaque contexte a alors son propre modèle, même pour des objets du monde qui se ressemblent.

- **Le test du mot.** « Intervention » veut dire réparation en Maintenance, créneau en Planification : deux contextes.
- **Le test de la règle.** Le budget de 480 min ne concerne que la Maintenance ; un créneau peut être annulé sans aucune réparation.
- **Le test de l'équipe.** Le magasinier et le planificateur ne parlent pas des mêmes choses : leurs besoins évoluent séparément.

Dans le code, chaque contexte devient un paquet Python, c'est-à-dire un dossier de modules (`maintenance/`, `planning/`). La Maintenance a sa classe `Intervention` (réparation faite) ; la Planification a sa classe `Booking` (créneau réservé), nom donné par le glossaire. Chacune a ses propres attributs et ses propres règles. La règle 4 montre comment les deux se parlent.

## Règle 4 — Dessiner la carte des contextes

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

La couche anticorruption est une simple fonction de traduction. Elle reçoit un créneau de la Planification et rend des mots de la Maintenance : une durée en minutes et un identifiant de machine.

```python run
from dataclasses import dataclass
from datetime import datetime, timedelta

ONE_MINUTE = timedelta(minutes=1)
RESOURCE_PREFIX = "R-"


# Contexte Maintenance : ses mots, sans rien savoir de la Planification.
@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self):
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")


# Contexte Planification : le créneau du logiciel acheté.
@dataclass(frozen=True)
class PlanningSlot:
    resource: str
    start: datetime
    end: datetime


def to_maintenance(slot):
    """Couche anticorruption : créneau -> (machine, durée)."""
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

## Règle 5 — Classer les sous-domaines pour placer l'effort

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

**Étape 1 — Écouter et noter les phrases.** L'expert raconte une journée type. « J'ouvre un bon de travail sur la PRESSE-03, budget d'une journée. Le technicien enregistre ses interventions. Il sort des pièces du magasin. Le planificateur réserve des créneaux. »

**Étape 2 — Relever les termes.** On souligne les noms et les verbes du métier : bon de travail, budget, intervention, technicien, pièce, magasin, créneau, réserver, enregistrer. Chacun reçoit une définition, relue par l'expert.

**Étape 3 — Repérer les ambiguïtés.** Le planificateur appelle aussi « intervention » le créneau qu'il réserve. On demande : « un créneau annulé compte-t-il dans le budget ? » La réponse est non. Les deux sens ont des règles différentes : il faut deux contextes.

**Étape 4 — Tracer les contextes et la carte.** On sépare Maintenance, Magasin et Planification. La Planification est un logiciel acheté : la Maintenance s'en protège par une couche anticorruption. Le Magasin fournit les stocks en relation client-fournisseur.

**Étape 5 — Vérifier sur un cas chiffré.** Le bon `WO-2026-014` a reçu trois interventions faites. Le planificateur a aussi réservé un créneau de 13 h 30 à 16 h 30, pas encore réalisé. On calcule le temps travaillé $T$, somme des durées $d_1$, $d_2$, $d_3$ des interventions faites :

$$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360\ \text{min}$$

Le créneau, traduit par la couche anticorruption, durerait $c = t_f - t_d = (16 \times 60 + 30) - (13 \times 60 + 30) = 990 - 810 = 180$ min. S'il était réalisé tel quel, le total vaudrait $T + c = 360 + 180 = 540$ min, au-delà du budget $B = 480$ min.

**Ce que cela représente.**

- **Données.** Budget de 480 min ; interventions faites de 90, 150 et 120 min ; créneau réservé de 180 min.
- **Méthode.** Total fait $T = 360$ min ; reste $R = B - T = 480 - 360 = 120$ min ; créneau comparé au reste : $c = 180 > R = 120$ min.
- **Résultat.** Le créneau dépasse le reste du bon de $c - R = 180 - 120 = 60$ min.
- **Interprétation.** Le planificateur doit raccourcir le créneau à 120 min ou demander un nouveau bon : la règle de la Maintenance guide la Planification sans s'y mélanger.

L'exercice 3 refait ces calculs en Python, et montre ce qui se passerait avec un modèle unique.

# Pièges classiques

> **Piège classique** : vouloir un modèle unique pour toute l'entreprise. Une seule classe `Intervention`, avec tous les champs de tous les services, finit par n'avoir de sens pour personne.
>
> Les règles se contredisent, et chaque changement d'un service casse le code d'un autre.
>
> Moyen de détection : un champ souvent vide selon l'utilisateur (`technician` vide pour un créneau, `end` inutile pour une réparation) signale deux contextes mêlés.

> **Piège n°2** : découper les contextes par couches techniques. « Contexte base de données », « contexte interface web » ne sont pas des contextes délimités : ils ne portent aucun langage métier.
>
> Une règle métier se retrouve alors éclatée en trois endroits.
>
> Moyen de détection : chaque contexte doit porter un nom que l'expert métier comprend, et contenir ses propres règles.

> **Piège n°3** : traduire librement le vocabulaire dans le code. L'expert dit « bon de travail », le code dit `Ticket` ; l'expert dit « clore », le code dit `archive()`.
>
> Chaque échange demande alors de traduire de tête. C'est là que naissent les erreurs.
>
> Moyen de détection : chaque nom de classe et de méthode du domaine figure dans le glossaire, en face d'un terme de l'expert.

# Exercices corrigés

Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Ranger les termes d'un compte rendu dans les contextes

Le compte rendu d'entretien contient les termes suivants : bon de travail, intervention (réparation), technicien, machine, pièce détachée, niveau de stock, créneau, intervention (créneau réservé), ressource.

1. Rangez chaque terme dans son contexte : Maintenance, Magasin ou Planification.
2. Comptez les entrées du glossaire, et les mots qui ont deux sens.

**Solution.**

La Maintenance reçoit 4 termes : bon de travail, intervention (réparation), technicien, machine. Le Magasin en reçoit 2 : pièce détachée, niveau de stock. La Planification en reçoit 3 : créneau, intervention (créneau réservé), ressource.

Le glossaire a donc 9 entrées, pour 8 mots différents. Un seul mot, « intervention », a deux sens. « Machine » et « ressource » sont deux mots pour un même objet du monde, vu par deux contextes.

::: demonstration

**Données.** 9 termes relevés, dont « intervention » deux fois avec deux définitions ; 3 contextes.

**On cherche.** Le nombre d'entrées de chaque contexte, le total et le nombre de mots à deux sens.

**Raisonnement.** Raisonnement par disjonction de cas : on traite chaque contexte à part ; les trois cas couvrent tous les termes, car chaque terme appartient à un seul contexte.

**Étape 1, le cas Maintenance.** On sait que le bon, la réparation, le technicien et la machine suivie relèvent du suivi des réparations et de leur budget : ils vont en Maintenance, soit $n_M = 4$.

**Étape 2, le cas Magasin.** La pièce et son niveau de stock concernent le magasinier seul, donc $n_G = 2$.

**Étape 3, le cas Planification.** Le créneau, l'intervention réservée et la ressource concernent l'agenda, donc $n_P = 3$.

**Étape 4, le total.** On additionne les trois cas.

:::: calcul Entrées du glossaire
- [3] Les trois cas sont disjoints : chaque entrée du glossaire appartient à un seul contexte, donc aucune n'est comptée deux fois.
- [4] La somme des entrées est donc la somme des effectifs de chaque cas :

  $$N = n_M + n_G + n_P$$

- [2] Application numérique : $N = 4 + 2 + 3 = 9$.
- [4] Le mot « intervention » occupe deux entrées pour un seul mot ; toutes les autres entrées portent des mots différents. Le nombre de mots différents vaut donc $m = N - 1 = 9 - 1 = 8$.
- [1] Résultat :

  $$N = 9 \text{ entrées, } m = 8 \text{ mots}$$

::::

**Conclusion.** Le glossaire a 9 entrées : 4 en Maintenance, 2 au Magasin, 3 en Planification ; 1 seul mot, « intervention », a deux sens.

:::

```python run
from collections import Counter

TERMS = (
    ("bon de travail", "Maintenance"),
    ("intervention", "Maintenance"),
    ("technicien", "Maintenance"),
    ("machine", "Maintenance"),
    ("pièce détachée", "Magasin"),
    ("niveau de stock", "Magasin"),
    ("créneau", "Planification"),
    ("intervention", "Planification"),
    ("ressource", "Planification"),
)

per_context = Counter(context for _, context in TERMS)
word_counts = Counter(word for word, _ in TERMS)
ambiguous = [word for word, count in word_counts.items() if count > 1]
for context, count in per_context.items():
    print(f"{context} : {count} entrées")
print(f"Total : {len(TERMS)} entrées, {len(word_counts)} mots différents")
print(f"Mots à deux sens : {', '.join(ambiguous)}")
```

## Exercice 2 — Écrire la couche anticorruption d'un créneau

La Planification envoie à la Maintenance un créneau réalisé sur la ressource `R-PRESSE-03`, de 13 h 30 à 15 h 30. Le bon `WO-2026-014` a déjà reçu 360 min d'interventions, pour un budget de 480 min.

1. Traduisez le créneau en durée de la Maintenance.
2. Le bon peut-il l'accepter ? Combien de minutes restera-t-il ?

**Solution.**

La couche anticorruption retire le préfixe `R-` et convertit l'écart des heures en minutes : 120 min sur la machine `PRESSE-03`. Le total passe à $360 + 120 = 480$ min, égal au budget : l'intervention est acceptée, et il reste 0 min.

::: demonstration

**Données.** Créneau de 13 h 30 à 15 h 30 sur `R-PRESSE-03` ; total déjà fait $T = 360$ min ; budget $B = 480$ min.

**On cherche.** La durée traduite $d$, puis le reste $R$.

**Raisonnement.** Démonstration directe : on traduit le créneau, puis on applique l'**invariant** du bon (une règle toujours vraie) : « le total ne dépasse pas le budget ».

**Étape 1, la traduction.** Une heure vaut 60 min ; on exprime chaque heure en minutes depuis minuit, puis on soustrait.

:::: calcul Durée traduite et reste
- [3] Début en minutes depuis minuit : $t_d = 13 \times 60 + 30 = 810$ min.
- [3] Fin en minutes depuis minuit : $t_f = 15 \times 60 + 30 = 930$ min.
- [2] La durée est l'écart entre la fin et le début :

  $$d = t_f - t_d$$

- [2] Application numérique :

  $$d = 930 - 810 = 120\ \text{min}$$

- [4] Cette durée est positive, donc l'objet-valeur `Duration` l'accepte.
- [3] Nouveau total : $T + d = 360 + 120 = 480$ min.
- [4] On vérifie l'invariant $T + d \leq B$ : $480 \leq 480$, l'égalité est permise, donc l'intervention est acceptée.
- [2] Le reste est l'écart entre le budget et le nouveau total : $R = B - (T + d)$.
- [1] Résultat :

  $$R = 480 - 480 = 0\ \text{min}$$

::::

**Conclusion.** Le créneau se traduit en une intervention de 120 min sur `PRESSE-03` ; le bon l'accepte et il reste 0 min de budget.

:::

```python run
from dataclasses import dataclass
from datetime import datetime, timedelta

WORKDAY_MINUTES = 480
ALREADY_DONE_MINUTES = 360
ONE_MINUTE = timedelta(minutes=1)
RESOURCE_PREFIX = "R-"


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


@dataclass(frozen=True)
class PlanningSlot:
    resource: str
    start: datetime
    end: datetime


def to_maintenance(slot):
    """Couche anticorruption : créneau -> (machine, durée)."""
    machine = slot.resource.removeprefix(RESOURCE_PREFIX)
    elapsed = slot.end - slot.start
    minutes = elapsed // ONE_MINUTE
    return machine, Duration(minutes)


slot = PlanningSlot("R-PRESSE-03", datetime(2026, 12, 8, 13, 30),
                    datetime(2026, 12, 8, 15, 30))
machine, duration = to_maintenance(slot)
budget = Duration(WORKDAY_MINUTES)
new_total = Duration(ALREADY_DONE_MINUTES) + duration
accepted = new_total.minutes <= budget.minutes
answer = "oui" if accepted else "non"
print(f"{machine} : intervention de {duration.minutes} min")
print(f"Total : {new_total.minutes} min ; acceptée : {answer}")
print(f"Reste : {(budget - new_total).minutes} min")
```

## Exercice 3 — Un seul modèle « Intervention » pour tout l'atelier ? (exercice pivot : séparer les contextes)

Un développeur propose une seule classe `Intervention`, partagée par la Maintenance et la Planification. Le bon `WO-2026-014` (budget 480 min) a reçu trois réparations de 90, 150 et 120 min. Le planificateur a réservé sur `PRESSE-03` un créneau de 180 min, pas encore réalisé.

1. Avec le modèle unique, calculez le total que voit le bon.
2. Montrez que ce modèle unique contredit la règle de l'expert.
3. Dites quel découpage et quelle relation de la carte des contextes corrigent le problème.

**Solution.**

Avec le modèle unique, le bon additionne tout ce qui s'appelle « intervention » : $90 + 150 + 120 + 180 = 540$ min. Il se croit au-delà du budget de 480 min, alors que seules 360 min ont été travaillées.

Il faut deux contextes : la Maintenance ne compte que les réparations faites. Elle reçoit les créneaux par une couche anticorruption, une fois réalisés. Le bon voit alors 360 min et un reste de 120 min. Le créneau de 180 min dépasse ce reste de 60 min, et le planificateur le sait avant l'atelier.

::: demonstration

**Données.** Budget $B = 480$ min ; réparations de 90, 150 et 120 min ; créneau réservé non réalisé de 180 min. Règle de l'expert : « le budget compte le temps travaillé, et le temps travaillé ne dépasse pas le budget ».

**On cherche.** Si un modèle unique est compatible avec cette règle.

**Raisonnement.** Démonstration par l'absurde : supposons qu'un modèle unique suffise, puis cherchons une contradiction.

**Étape 1, la supposition.** Supposons que la Maintenance et la Planification partagent la même classe `Intervention`. Alors le bon additionne toutes les interventions qu'il porte, réparations et créneaux.

**Étape 2, les deux totaux.** On calcule le total vu par le modèle unique, puis le temps réellement travaillé.

:::: calcul Total du modèle unique et temps travaillé
- [3] Le modèle unique additionne les trois réparations $d_1$, $d_2$, $d_3$ et le créneau $c$ :

  $$T_u = d_1 + d_2 + d_3 + c$$

- [2] Application numérique : $T_u = 90 + 150 + 120 + 180 = 540$ min.
- [4] On compare au budget : $T_u = 540 > B = 480$, donc le bon se déclare hors budget et refuse toute nouvelle intervention.
- [3] Le temps travaillé ne compte que les réparations faites : $T_t = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360$ min.
- [4] Or $T_t = 360 \leq B = 480$ : la règle de l'expert est respectée, et le bon devrait accepter encore $R = B - T_t = 480 - 360 = 120$ min.
- [1] Résultat :

  $$T_u = 540\ \text{min} > B = 480\ \text{min} \geq T_t = 360\ \text{min}$$

::::

**Étape 3, la contradiction.** Le modèle unique déclare le bon hors budget, alors que le temps travaillé respecte le budget. Cela contredit la règle de l'expert, donc la supposition est fausse.

**Étape 4, le découpage.** On sépare donc deux contextes délimités. La Planification garde son créneau de 180 min ; la Maintenance reçoit, par la couche anticorruption, les seuls créneaux réalisés. Le dépassement prévisible vaut $c - R = c - (B - T_t) = 180 - (480 - 360) = 60$ min.

**Conclusion.** Le modèle unique compte 540 min au lieu de 360 min et bloque le bon à tort. Avec deux contextes reliés par une couche anticorruption, il reste 120 min. Le créneau de 180 min dépasse ce reste de 60 min.

:::

```python run
WORKDAY_MINUTES = 480
REPAIRS_MINUTES = (90, 150, 120)
BOOKED_MINUTES = 180


def single_model_total():
    return sum(REPAIRS_MINUTES) + BOOKED_MINUTES


def maintenance_total():
    return sum(REPAIRS_MINUTES)


single = single_model_total()
over_budget = "oui" if single > WORKDAY_MINUTES else "non"
worked = maintenance_total()
remaining = WORKDAY_MINUTES - worked
overrun = max(BOOKED_MINUTES - remaining, 0)
print(f"Modèle unique : {single} min, hors budget : {over_budget}")
print(f"Maintenance seule : {worked} min, reste : {remaining} min")
print(f"Créneau de {BOOKED_MINUTES} min : dépassement de {overrun} min")
```

# Ce qu'il faut retenir

- La conception pilotée par le domaine part du métier : ses mots, ses règles, son expert.

- Le langage omniprésent est le vocabulaire commun à l'expert et au code ; on l'écrit dans un glossaire, avec le nom de chaque terme dans le code.

- Un contexte délimité est une frontière où chaque mot n'a qu'un sens ; on en trace une dès qu'un mot ou une règle change.

- La carte des contextes nomme leurs relations : client-fournisseur, couche anticorruption, noyau partagé.

- Les sous-domaines se classent en cœur, support et générique ; l'effort de conception va au cœur.

- Dans la GMAO, la Maintenance ne compte que le temps travaillé :

  - $\boldsymbol{90 + 150 + 120 = 360\ \text{min} \leq 480\ \text{min}}$

  - $\boldsymbol{480 - 360 = 120\ \text{min}}$ de reste

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Fixer le vocabulaire avec l'expert | glossaire : terme, contexte, définition, nom dans le code | Règle 1 |
| Écrire le code du domaine | noms et verbes du glossaire, sans traduction libre | Règle 2 |
| Savoir s'il faut deux contextes | test du mot, de la règle, de l'équipe | Règle 3 |
| Relier deux contextes | carte des contextes : client-fournisseur, anticorruption, noyau partagé | Règle 4 |
| Protéger son modèle d'un logiciel acheté | couche anticorruption, une fonction de traduction | Règle 4 |
| Décider où mettre l'effort | cœur, support ou générique, en deux questions | Règle 5 |
| Repérer deux contextes mêlés | champs souvent vides, règles contradictoires | Pièges |
| Prouver qu'un modèle unique ne tient pas | démonstration par l'absurde sur un cas chiffré | Exercice 3 |

# Ressources et liens

- [Eric Evans, ressources sur la conception pilotée par le domaine (Domain Language)](https://www.domainlanguage.com/ddd/)
- [Eric Evans, *DDD Reference*, résumé des définitions et des relations entre contextes](https://www.domainlanguage.com/ddd/reference/)
- [Martin Fowler, *Ubiquitous Language*](https://martinfowler.com/bliki/UbiquitousLanguage.html)
- [Martin Fowler, *Bounded Context*](https://martinfowler.com/bliki/BoundedContext.html)
- [Vaughn Vernon, *Implementing Domain-Driven Design* (Addison-Wesley, 2013)](https://www.informit.com/store/implementing-domain-driven-design-9780321834577)
- [DDD Crew, les relations de la carte des contextes](https://github.com/ddd-crew/context-mapping)
- [DDD Crew, classer les sous-domaines (core domain charts)](https://github.com/ddd-crew/core-domain-charts)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
- [Documentation Python : `datetime`, dates et heures](https://docs.python.org/fr/3/library/datetime.html)
