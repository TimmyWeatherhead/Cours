---
id: Timmy-INF-UML-UDIA-001
titre: "UML 2 : les diagrammes de comportement"
niveau: intermediaire
classe: BAC+1
tags: [but-informatique, uml, ddd, cas-utilisation, diagramme-de-sequence, diagramme-d-activite, etats-transitions]
ordre: 2
resume: Les diagrammes de structure disent ce que le système contient ; les diagrammes de comportement disent ce qu'il fait. Ce cours présente quatre d'entre eux sur le bon de travail de la GMAO, avec la démarche de Pascal Roques. Ce sont le diagramme de cas d'utilisation, le diagramme de séquence, le diagramme d'activité et le diagramme d'états-transitions.
---

> **Fil rouge (modélisation avec le langage unifié)** · **Référentiel : OMG (Object Management Group), *Unified Modeling Language* (UML) 2.5.1, décembre 2017 ; Pascal Roques, *UML 2 par la pratique* (Eyrolles, 7e édition, 2009)** · **Vient de** : [UML 2 : les diagrammes de structure](uml2-par-la-pratique.md), [Héritage et polymorphisme](../python/poo-heritage-polymorphisme.md) · **Sert à** : [Description textuelle d'un cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md), [Patrons de conception comportementaux](../design-patterns/design-patterns-comportementaux.md), [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md)
>
> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 1 « Développer des applications informatiques simples », apprentissage critique « AC11.02 : Élaborer des conceptions simples » ; ressource R2.01 « Développement orienté objets » (semestre 2), savoir de référence « Initiation à la conception orientée objet détaillée (ex : diagramme de classes, séquence…) » ; référentiel du métier : UML 2.5.1 (OMG)

# Ce que la méthode représente

## Le problème : un diagramme de classes ne dit pas ce qui se passe

Une petite et moyenne entreprise (PME) d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le [cours précédent](uml2-par-la-pratique.md) a dessiné son diagramme de classes : `WorkOrder`, `Duration`, `SparePart`, le technicien.

Ce diagramme montre ce que le système **contient**. Il ne dit rien de ce qui se passe quand un technicien note 180 min sur le bon `WO-2026-014`, déjà à 360 min pour un budget de 480 min.

Qui demande l'ajout ? Dans quel ordre les objets se parlent-ils ? Que devient le bon une fois clos ? Ces questions portent sur le **comportement** du système : ce qu'il fait au cours du temps.

## Les diagrammes de comportement d'UML 2.5.1

Le langage de modélisation unifié, UML (Unified Modeling Language), est normalisé par l'OMG. Sa version en vigueur, la 2.5.1, date de décembre 2017. Elle range ses quatorze diagrammes en deux familles : les diagrammes de structure, vus au cours précédent, et les diagrammes de comportement.

Un **diagramme de comportement** représente ce que fait le système, ou l'un de ses objets, au cours du temps. UML 2.5.1 en compte sept ; ce cours en détaille quatre.

| Diagramme | Question à laquelle il répond | Dans la GMAO |
|---|---|---|
| Cas d'utilisation | Qui utilise le système, pour quel objectif ? | le technicien note une intervention |
| Séquence | Quels messages les objets échangent-ils, dans quel ordre ? | le service charge le bon, puis lui demande l'ajout |
| Activité | Quelles actions s'enchaînent, avec quels choix ? | traiter une panne, du bon ouvert au bon clos |
| États-transitions | Par quels états passe un objet, sur quels événements ? | le bon est ouvert, en cours, puis clos |

Les trois autres sont des variantes du diagramme de séquence.

- **Diagramme de communication.** Il place les objets sur un plan et numérote les messages.
- **Diagramme global d'interaction.** Il enchaîne des diagrammes de séquence comme les cases d'un organigramme.
- **Diagramme de temps.** Il suit une valeur au fil du temps, surtout en informatique embarquée.

## Quatre mots à distinguer : message, action, événement, état

Les quatre diagrammes emploient des mots proches. On les fixe une fois pour toutes.

- **Message.** Un appel d'un objet vers un autre : `add_intervention(Duration(120))` envoyé par le service au bon de travail.
- **Action.** Une étape de travail, que l'on ne découpe pas davantage dans le diagramme : « Diagnostiquer la presse ».
- **Événement.** Un fait daté qui peut déclencher un changement : la demande « clore le bon ».
- **État.** Une situation durable d'un objet, où il attend un événement : le bon est « En cours ».

```mermaid
flowchart TB
    Q["Que fait<br/>la GMAO ?"] --> CU["Cas d'utilisation<br/>qui, pour quoi"]
    CU --> SEQ["Séquence<br/>quels messages"]
    CU --> ACT["Activité<br/>quelles actions"]
    SEQ --> ETA["États-transitions<br/>vie du bon"]
    ACT --> ETA
```

**Sur le schéma.**

- **Cas d'utilisation.** Le point de départ : l'objectif d'un acteur, vu de l'extérieur.
- **Séquence et activité.** Deux façons de détailler ce cas : par les messages entre objets, ou par les actions et les choix.
- **États-transitions.** Il résume, pour un seul objet, tout ce que les scénarios lui font subir.
- **Interprétation.** On part du besoin et l'on descend vers un objet : c'est l'ordre de la démarche de Roques.

## La démarche de Pascal Roques, en résumé

UML est un langage : il dit comment dessiner, pas quoi dessiner ni dans quel ordre. Pascal Roques, dans *UML 2 par la pratique*, propose une **démarche** : un ordre de travail guidé par les cas d'utilisation.

1. **Cas d'utilisation.** On recense les acteurs et leurs objectifs, puis on décrit chaque cas en texte.
2. **Diagramme de séquence système.** Pour chaque cas, l'acteur dialogue avec le système vu comme une boîte noire.
3. **Classes d'analyse.** On dessine les concepts du domaine, comme au [cours précédent](uml2-par-la-pratique.md).
4. **Diagramme de séquence de conception.** On ouvre la boîte noire : les objets internes se répartissent les messages.
5. **États-transitions.** Pour chaque objet au cycle de vie riche, on dessine ses états.
6. **Classes de conception, puis code.** Le diagramme final porte les méthodes découvertes par les séquences.

On ne dessine pas tout. Chaque diagramme répond à une question posée ; sans question, il ne sert à rien.

# Les règles et les outils

## Règle 1 — Le diagramme de cas d'utilisation montre les acteurs et leurs objectifs

Un **acteur** est un rôle joué par une personne ou un système extérieur qui échange avec le système étudié. Le technicien est un acteur ; Alice Martin, badge `T-07`, est une personne qui joue ce rôle.

Un **cas d'utilisation** est un objectif qu'un acteur atteint avec le système, et qui lui rend un résultat observable. On le nomme par un verbe à l'infinitif : « Noter une intervention ».

Le dessin compte quatre éléments, et deux relations entre cas.

- **Acteur.** Un bonhomme, ou un rectangle marqué `«actor»` pour un système extérieur.
- **Cas d'utilisation.** Une ellipse, nommée par un verbe à l'infinitif.
- **Frontière du système.** Un rectangle qui contient les cas ; les acteurs restent dehors.
- **Association.** Un trait plein entre un acteur et un cas auquel il participe.
- **`«include»`.** Le cas de base appelle **toujours** le cas inclus ; la flèche en pointillés part du cas de base.
- **`«extend»`.** Le cas d'extension ajoute un comportement **sous condition** ; la flèche part de l'extension vers le cas de base.

Mermaid n'a pas encore de diagramme de cas d'utilisation stable. On le dessine ici avec un organigramme : les ellipses deviennent des cases arrondies.

```mermaid
flowchart TB
    TEC["Acteur<br/>Technicien"]
    CHEF["Acteur<br/>Chef d'atelier"]
    MAG["«actor»<br/>Magasin"]
    subgraph GMAO["Système GMAO"]
        NOTER(["Noter une<br/>intervention"])
        CLORE(["Clore le<br/>bon de travail"])
        AUTH(["S'identifier"])
        ALERTE(["Signaler<br/>un dépassement"])
    end
    TEC --- NOTER
    CHEF --- CLORE
    CLORE --- MAG
    NOTER -. "«include»" .-> AUTH
    CLORE -. "«include»" .-> AUTH
    ALERTE -. "«extend»" .-> NOTER
```

**Sur le schéma.**

- **Deux acteurs principaux.** Le technicien note, le chef d'atelier clôt : chacun déclenche son cas.
- **Acteur secondaire.** Le magasin reçoit l'information de clôture sans la déclencher.
- **`«include»`.** Les deux cas exigent toujours l'identification : on l'écrit une seule fois.
- **`«extend»`.** « Signaler un dépassement » ne s'ajoute que si l'ajout ferait passer le total au-dessus de 480 min.
- **Interprétation.** Le diagramme ne dit pas comment se fait l'ajout : ce détail va dans la [description textuelle du cas](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md).

Un cas d'utilisation se traduit, dans le code, par un **service d'application** : un objet qui réalise ce cas de bout en bout. En conception pilotée par le domaine, Domain-Driven Design (DDD), « Noter une intervention » devient `RecordIntervention`.

## Règle 2 — Le diagramme de séquence range les messages dans le temps

Un **diagramme de séquence** montre les messages échangés par des objets, dans l'ordre où ils sont envoyés. Le temps s'écoule de haut en bas.

- **Ligne de vie.** Une colonne en pointillés par participant, surmontée de son nom : `: WorkOrder`, ou `order : WorkOrder` si l'objet est nommé.
- **Message synchrone.** Flèche pleine à tête pleine : l'émetteur attend la réponse.
- **Message asynchrone.** Flèche à tête ouverte : l'émetteur n'attend pas, comme pour un événement publié.
- **Message de retour.** Flèche en pointillés : la réponse ou la valeur rendue.
- **Barre d'activation.** Un rectangle fin sur la ligne de vie, tant que l'objet traite un message.

Un **fragment combiné** est un cadre qui ajoute de la logique au dessin. Son opérateur est écrit dans le coin, la **garde** (la condition) entre crochets.

| Opérateur | Sens | Exemple dans la GMAO |
|---|---|---|
| `alt` | une seule branche parmi plusieurs | ajout accepté, sinon refusé |
| `opt` | une branche exécutée si la garde est vraie | signaler le dépassement |
| `loop` | répétition | pour chaque intervention de la journée |
| `break` | on exécute le cadre, puis on abandonne le reste | bon clos : on arrête tout |
| `par` | branches en parallèle | sortir les pièces et archiver |
| `ref` | renvoi vers un autre diagramme | « S'identifier » |

Voici le diagramme de séquence de conception du cas « Noter une intervention ». Le service charge le bon par son dépôt, lui demande l'ajout, puis l'enregistre.

```mermaid
sequenceDiagram
    actor T as Technicien
    participant S as : RecordIntervention
    participant R as : WorkOrderRepository
    participant W as : WorkOrder
    T->>+S: record("WO-2026-014", 120)
    S->>+R: get("WO-2026-014")
    R-->>-S: order
    S->>+W: add_intervention(Duration(120))
    alt [T + d ≤ B]
        W-->>S: accepté
        S->>R: save(order)
        S-->>T: total 480 min
    else [T + d > B]
        W-->>-S: BudgetExceededError
        S-->>-T: refus
    end
```

**Sur le schéma.**

- **Quatre lignes de vie.** L'acteur, le service d'application, le dépôt et la racine de l'agrégat.
- **Ordre vertical.** Le dépôt rend le bon avant que le service ne lui demande quoi que ce soit.
- **Fragment `alt`.** La garde $T + d \leq B$ décide : ici $360 + 120 = 480$ et $480 \leq 480$, donc la première branche.
- **Interprétation.** Le service ne teste pas le budget : il le demande à la racine, seule gardienne de l'invariant.

Le programme suivant joue ce scénario. Un dépôt en mémoire note chaque message reçu, ce qui redonne l'ordre du diagramme.

```python run
from dataclasses import dataclass

BUDGET_MINUTES = 480
CURRENT_TOTAL = 360
REQUEST_MINUTES = 120


@dataclass(frozen=True)
class Duration:
    minutes: int


class BudgetExceededError(Exception):
    """The intervention would exceed the work order budget."""


class WorkOrder:
    def __init__(self, order_id, budget, total, log):
        self.order_id = order_id
        self.budget = budget
        self.total = total
        self.log = log

    def add_intervention(self, duration):
        self.log.append(f"WorkOrder.add_intervention({duration.minutes})")
        new_total = self.total.minutes + duration.minutes
        if new_total > self.budget.minutes:
            raise BudgetExceededError(f"{new_total} min")
        self.total = Duration(new_total)


class InMemoryWorkOrderRepository:
    def __init__(self, orders, log):
        self.orders = orders
        self.log = log

    def get(self, order_id):
        self.log.append(f"Repository.get({order_id})")
        return self.orders[order_id]

    def save(self, order):
        self.log.append(f"Repository.save({order.order_id})")


class RecordIntervention:
    """Application service: the use case « Noter une intervention »."""

    def __init__(self, repository):
        self.repository = repository

    def record(self, order_id, minutes):
        order = self.repository.get(order_id)
        order.add_intervention(Duration(minutes))
        self.repository.save(order)
        return order.total.minutes


messages = []
order = WorkOrder("WO-2026-014", Duration(BUDGET_MINUTES),
                  Duration(CURRENT_TOTAL), messages)
service = RecordIntervention(
    InMemoryWorkOrderRepository({order.order_id: order}, messages))
total = service.record("WO-2026-014", REQUEST_MINUTES)
for number, message in enumerate(messages, start=1):
    print(f"{number}. {message}")
print(f"Total rendu au technicien : {total} min")
```

## Règle 3 — Le diagramme d'activité enchaîne des actions et des choix

Un **diagramme d'activité** représente un enchaînement d'actions, avec ses choix et ses tâches parallèles. Il ressemble à un organigramme, mais il sait aussi montrer qui fait quoi.

- **Nœud initial.** Un disque noir : l'activité commence.
- **Action.** Un rectangle aux coins arrondis, nommé par un verbe : « Diagnostiquer la presse ».
- **Décision.** Un losange ; chaque flèche qui en sort porte une garde, `[oui]` ou `[T + d ≤ B]`. Les gardes ne se recouvrent pas.
- **Fusion.** Un losange où plusieurs chemins se rejoignent, sans garde.
- **Débranchement et jonction.** Une barre épaisse : le débranchement lance des actions en parallèle, la jonction attend qu'elles soient toutes finies.
- **Partition.** Une bande par acteur ou par service : elle dit qui fait l'action.
- **Nœud final.** Un disque noir cerclé : toute l'activité s'arrête.

Voici l'activité « Traiter une panne de la presse », partagée entre le technicien, le chef d'atelier et la GMAO.

```mermaid
flowchart TB
    debut@{ shape: sm-circ, label: "Début" }
    subgraph TECH["Technicien"]
        DIAG("Diagnostiquer<br/>la presse")
        SAISIR("Saisir la<br/>durée d")
        REDUIRE("Réduire la<br/>demande")
    end
    subgraph CHEF["Chef d'atelier"]
        CLORE("Clore<br/>le bon")
    end
    subgraph SYS["GMAO"]
        DEC{"T + d ≤ B ?"}
        NOTER("Ajouter<br/>l'intervention")
        fourche@{ shape: fork, label: "Débranchement" }
        STOCK("Sortir les<br/>pièces")
        ARCH("Archiver<br/>le bon")
        jonction@{ shape: fork, label: "Jonction" }
        fin@{ shape: fr-circ, label: "Fin" }
    end
    debut --> DIAG --> SAISIR --> DEC
    DEC -- "[oui]" --> NOTER --> CLORE --> fourche
    DEC -- "[non]" --> REDUIRE --> SAISIR
    fourche --> STOCK --> jonction
    fourche --> ARCH --> jonction
    jonction --> fin
```

**Sur le schéma.**

- **Partition « Technicien ».** Le diagnostic, la saisie, la réduction de la demande : des actions humaines.
- **Décision.** La GMAO compare $T + d$ au budget $B$ ; la branche `[non]` renvoie le technicien à la saisie.
- **Partition « Chef d'atelier ».** Il clôt le bon une fois l'intervention notée.
- **Débranchement.** Après la clôture, le magasin sort les pièces pendant que la GMAO archive le bon.
- **Jonction.** L'activité ne finit que lorsque les deux branches sont terminées.
- **Interprétation.** Le diagramme suit un travail, pas un objet : il passe d'un acteur à l'autre.

Le programme suivant suit le jeton de l'activité pour une demande de 180 min, ramenée à 120 min.

```python run
BUDGET_MINUTES = 480
CURRENT_TOTAL = 360
REQUESTS = (180, 120)


def decide(total, request, budget):
    """Decision node: returns the guard that is true."""
    return "[oui]" if total + request <= budget else "[non]"


path = ["Diagnostiquer la presse"]
for request in REQUESTS:
    path.append(f"Saisir la durée {request} min")
    guard = decide(CURRENT_TOTAL, request, BUDGET_MINUTES)
    path.append(f"Décision {guard}")
    if guard == "[oui]":
        path.append("Ajouter l'intervention")
        path.append("Clore le bon")
        break
    path.append("Réduire la demande")
path.append("Débranchement : sortir les pièces | archiver le bon")
path.append("Jonction, puis fin")
for step in path:
    print("-", step)
```

## Règle 4 — Le diagramme d'états-transitions décrit la vie d'un seul objet

Un **diagramme d'états-transitions** (en anglais, *state machine diagram*) montre les états par lesquels passe un objet, et les événements qui le font changer d'état. Un diagramme décrit un seul objet.

- **État.** Un rectangle aux coins arrondis : une situation durable, « En cours ».
- **Pseudo-état initial.** Un disque noir ; **état final** : un disque noir cerclé.
- **Transition.** Une flèche d'un état à un autre, étiquetée `événement [garde] / effet`.
- **Garde.** La condition entre crochets : la transition n'a lieu que si elle est vraie.
- **Effet.** L'action exécutée pendant la transition, après la barre oblique.
- **Transition réflexive.** Une flèche qui revient sur le même état : l'objet change de valeur, pas d'état.

Un événement sans transition dans l'état courant est **ignoré ou refusé**. Dans la GMAO, on choisit de le refuser par une erreur du domaine.

Voici le cycle de vie d'un bon de travail. On note $T$ le total des interventions et $B$ le budget.

```mermaid
stateDiagram-v2
    state "Ouvert" as Open
    state "En cours" as InProgress
    state "Clos" as Closed
    state "Annulé" as Cancelled
    [*] --> Open : ouvrir
    Open --> InProgress : ajouter(d) [d ≤ B] / T = d
    Open --> Cancelled : annuler
    InProgress --> InProgress : ajouter(d) [T + d ≤ B]<br/>/ T = T + d
    InProgress --> Closed : clore / publier WorkOrderClosed
    Closed --> [*]
    Cancelled --> [*]
```

**Sur le schéma.**

- **Ouvert.** Le bon sort de la fabrique, sans intervention ; on peut encore l'annuler.
- **En cours.** La transition réflexive ajoute une intervention tant que $T + d \leq B$.
- **Clos.** L'effet de « clore » publie l'événement de domaine `WorkOrderClosed`.
- **Flèches absentes.** Aucune flèche « ajouter » ne sort de « Clos » : un ajout après clôture est refusé.
- **Interprétation.** Le diagramme est la spécification de l'agrégat : chaque flèche devient une méthode, chaque garde un test.

En Python, on écrit la machine à états comme une table : à chaque couple (état, événement), elle associe l'état suivant. L'absence de clé veut dire « transition interdite ».

```python run
BUDGET_MINUTES = 480
TRANSITIONS = {
    ("Ouvert", "ajouter"): "En cours",
    ("Ouvert", "annuler"): "Annulé",
    ("En cours", "ajouter"): "En cours",
    ("En cours", "clore"): "Clos",
}
EVENTS = (("ajouter", 90), ("ajouter", 150), ("ajouter", 120),
          ("ajouter", 180), ("clore", 0), ("ajouter", 30))


class WorkOrderLifecycle:
    def __init__(self, budget_minutes):
        self.budget_minutes = budget_minutes
        self.state = "Ouvert"
        self.total_minutes = 0

    def handle(self, event, minutes):
        target = TRANSITIONS.get((self.state, event))
        if target is None:
            return f"refusé : pas de transition depuis {self.state}"
        if event == "ajouter":
            new_total = self.total_minutes + minutes
            if new_total > self.budget_minutes:
                return (f"refusé : garde fausse, "
                        f"{new_total} > {self.budget_minutes}")
            self.total_minutes = new_total
        self.state = target
        return f"{self.state}, T = {self.total_minutes} min"


order = WorkOrderLifecycle(BUDGET_MINUTES)
for event, minutes in EVENTS:
    label = f"{event} {minutes} min" if event == "ajouter" else event
    print(f"{label:>17} -> {order.handle(event, minutes)}")
```

Deux refus de natures différentes apparaissent. À 180 min, la transition existe mais sa garde est fausse. À 30 min, le bon est clos : la transition n'existe pas.

## Règle 5 — Choisir le diagramme d'après la question posée

On ne dessine pas les quatre diagrammes pour chaque besoin. On part de la question, et l'on prend le diagramme qui y répond le plus directement.

- **Un acteur, un objectif.** Diagramme de cas d'utilisation, puis description textuelle du cas.
- **Plusieurs objets qui collaborent pour un scénario.** Diagramme de séquence.
- **Un travail qui passe d'un acteur à l'autre, avec choix ou parallélisme.** Diagramme d'activité.
- **Un objet avec un attribut « statut » et des règles selon ce statut.** Diagramme d'états-transitions.

Le dernier signal est le plus sûr. Si le code teste `if order.status == "Clos"` en plusieurs endroits, il manque un diagramme d'états. En conception, le [patron État](../design-patterns/design-patterns-comportementaux.md) le traduira en classes.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Classes et objets<br/>en Python"] --> B["UML : diagrammes<br/>de structure"]
    B --> C["UML : diagrammes<br/>de comportement"]
    C --> D["Description textuelle<br/>d'un cas"]
    C --> E["Patrons<br/>comportementaux"]
    C --> F["Agrégat WorkOrder<br/>et ses tests"]
```

Les cours de [programmation orientée objet](../python/poo.md) et d'[héritage et polymorphisme](../python/poo-heritage-polymorphisme.md) ont écrit les classes. Le cours sur les [diagrammes de structure](uml2-par-la-pratique.md) les a dessinées. Ce cours les fait vivre.

Le diagramme de cas d'utilisation ouvre le cours d'[analyse du besoin](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md), qui en écrit les scénarios. Le diagramme d'états du bon devient l'agrégat `WorkOrder` du cours [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md).

Chaque transition y devient un [test écrit d'abord](../conception-logicielle/tests-d-abord.md). Les patrons État, Commande et Observateur des [patrons comportementaux](../design-patterns/design-patterns-comportementaux.md) codent ces mêmes diagrammes.

# Exemple travaillé

Le chef d'atelier suit la journée du bon `WO-2026-014` sur la presse `PRESSE-03`. On relit cette journée avec les quatre diagrammes.

**Étape 1 — Cas d'utilisation.** Le technicien déclenche « Noter une intervention » quatre fois, le chef d'atelier « Clore le bon de travail » une fois. Le magasin, acteur secondaire, reçoit la clôture.

**Étape 2 — Séquence.** Pour chaque demande, le service `RecordIntervention` envoie `get`, puis `add_intervention`, puis `save` si l'ajout est accepté. Une demande acceptée coûte trois messages ; une demande refusée, deux.

**Étape 3 — Activité.** La décision `[T + d ≤ B]` vaut `[oui]` pour 90, 150 et 120 min. Elle vaut `[non]` pour 180 min : le technicien réduit sa demande.

**Étape 4 — États-transitions.** Le bon passe de « Ouvert » à « En cours » au premier ajout, y reste, puis passe à « Clos ».

:::: calcul Journée du bon WO-2026-014
- [3] Premier ajout, depuis « Ouvert » : la garde $d \leq B$ donne $90 \leq 480$, vraie. Le bon passe à « En cours » avec $T_1 = 90$ min.
- [4] Deuxième ajout, transition réflexive : $T_1 + d_2 = 90 + 150 = 240$ et $240 \leq 480$, donc $T_2 = 240$ min.
- [4] Troisième ajout : $T_2 + d_3 = 240 + 120 = 360$ et $360 \leq 480$, donc $T_3 = 360$ min.
- [3] Quatrième demande : $T_3 + d_4 = 360 + 180 = 540$ et $540 > 480$. La garde est fausse ; le bon reste « En cours » à 360 min.
- [4] Nombre de messages du service : trois demandes acceptées et une refusée, soit $3 \times 3 + 1 \times 2 = 11$ messages.
- [2] Clôture depuis « En cours » : le bon passe à « Clos », l'effet publie `WorkOrderClosed`.
- [1] Résultat :

  $$T = 360 \text{ min}, \quad B - T = 480 - 360 = 120 \text{ min}$$

::::

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; demandes de 90, 150, 120 et 180 min ; une clôture.
- **Méthode.** On applique la garde à chaque demande, en partant de $T_0 = 0$ :

  $$T_3 = 90 + 150 + 120 = 360 \text{ min}$$

- **Résultat.** $T = 360$ min, reste $120$ min ; la demande de 180 min est refusée, car $360 + 180 = 540 > 480$.
- **Interprétation.** Les quatre diagrammes racontent la même journée ; chacun en montre une face différente.

# Pièges classiques

> **Piège classique** : inverser les flèches `«include»` et `«extend»`. On dessine « S'identifier » vers « Noter une intervention » avec `«include»`.
>
> Le diagramme dit alors que l'identification contient la saisie d'une intervention : c'est l'inverse du métier.
>
> Moyen de détection : `«include»` part du cas qui a **toujours** besoin de l'autre ; `«extend»` part du cas **facultatif**.

> **Piège n°2** : découper un cas d'utilisation en étapes. On dessine « Saisir la durée », « Vérifier le budget », « Enregistrer » comme trois ellipses.
>
> Aucune de ces étapes n'est un objectif de l'acteur : c'est un organigramme déguisé.
>
> Moyen de détection : chaque cas doit répondre à « que veut obtenir l'acteur ? ». Les étapes vont dans la description textuelle du cas.

> **Piège n°3** : faire une machine à états d'un processus. On crée les états « Diagnostic », « Saisie », « Vérification ».
>
> Ce sont des actions du technicien, pas des situations du bon de travail.
>
> Moyen de détection : un état se lit « le bon **est** … » (ouvert, en cours, clos). Une suite d'actions va dans un diagramme d'activité.

> **Piège n°4** : placer un `break` dans une `loop` en croyant arrêter tout le scénario. Le `break` n'abandonne que le fragment qui le contient.
>
> Placé dans la boucle des interventions, il sort de la boucle, et la suite du diagramme s'exécute quand même.
>
> Moyen de détection : pour arrêter tout le scénario, placez le `break` au niveau du diagramme entier.

# Exercices corrigés

Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Corriger un diagramme de cas d'utilisation

Un étudiant a dessiné, pour la GMAO, les quatre relations suivantes.

- R1 : « Noter une intervention » `«include»` « S'identifier ».
- R2 : « S'identifier » `«include»` « Clore le bon de travail ».
- R3 : « Signaler un dépassement » `«extend»` « Noter une intervention ».
- R4 : « Noter une intervention » `«extend»` « Signaler un dépassement ».

1. Dites, pour chaque relation, si elle est juste ou fausse.
2. Justifiez chaque réponse par la règle de sens de la flèche.

**Solution**

R1 et R3 sont justes ; R2 et R4 sont fausses.

Noter une intervention exige toujours de s'identifier : R1 part bien du cas de base. R2 inverse ce sens. Le signalement est facultatif et part vers le cas qu'il enrichit : R3 est juste. R4 fait de l'ajout le cas facultatif, ce qui est faux.

::: demonstration

**Données.** Quatre relations R1 à R4 ; les règles de la règle 1 : `«include»` part du cas de base, `«extend»` part du cas facultatif.

**On cherche.** Le verdict de chaque relation.

**Raisonnement.** Raisonnement par disjonction de cas : chaque relation est soit un `«include»`, soit un `«extend»` ; ces deux cas couvrent toutes les possibilités.

**Étape 1, le critère.** Pour une flèche de $A$ vers $B$, on pose une question. Avec `«include»` : $A$ a-t-il toujours besoin de $B$ ? Avec `«extend»` : $A$ est-il un ajout facultatif à $B$ ?

**Étape 2, les deux cas.** On applique la question aux quatre flèches.

:::: calcul Verdict des quatre relations
- [3] Cas `«include»`, R1 : noter une intervention exige toujours de s'identifier. Réponse oui, donc R1 est juste.
- [4] Cas `«include»`, R2 : s'identifier n'exige pas de clore un bon ; on s'identifie aussi pour noter. Réponse non, donc R2 est fausse.
- [3] Cas `«extend»`, R3 : le signalement n'a lieu que si $T + d > B$ ; c'est un ajout facultatif. Réponse oui, donc R3 est juste.
- [4] Cas `«extend»`, R4 : noter une intervention est l'objectif du technicien, jamais un ajout facultatif. Réponse non, donc R4 est fausse.
- [1] Résultat : R1 et R3 justes, R2 et R4 fausses.

::::

**Conclusion.** Deux relations sont justes, R1 et R3 ; R2 et R4 ont la flèche dans le mauvais sens.

:::

```python run
ALWAYS_NEEDS = {("Noter une intervention", "S'identifier"),
                ("Clore le bon de travail", "S'identifier")}
OPTIONAL_ADDITION = {("Signaler un dépassement", "Noter une intervention")}
RELATIONS = (
    ("R1", "Noter une intervention", "include", "S'identifier"),
    ("R2", "S'identifier", "include", "Clore le bon de travail"),
    ("R3", "Signaler un dépassement", "extend", "Noter une intervention"),
    ("R4", "Noter une intervention", "extend", "Signaler un dépassement"),
)


def is_correct(source, kind, target):
    rule = ALWAYS_NEEDS if kind == "include" else OPTIONAL_ADDITION
    return (source, target) in rule


for label, source, kind, target in RELATIONS:
    verdict = "juste" if is_correct(source, kind, target) else "fausse"
    print(f"{label} ({kind}) : {verdict}")
```

## Exercice 2 — Compter les messages d'un diagramme de séquence

Le technicien envoie au service `RecordIntervention` quatre demandes pour le bon `WO-2026-014`, parti vide : 90, 150, 120 puis 180 min. Le diagramme de séquence de la règle 2 est enfermé dans un fragment `loop`, une fois par demande.

1. Pour chaque demande, dites quelle branche du fragment `alt` est prise.
2. Comptez les messages envoyés par le service au dépôt et au bon.
3. Donnez le total final.

**Solution**

Les trois premières demandes prennent la branche `[T + d ≤ B]` ; la quatrième prend la branche `[T + d > B]`.

Une demande acceptée envoie trois messages : `get`, `add_intervention`, `save`. Une demande refusée n'en envoie que deux, car `save` n'est pas appelé. Le total vaut $3 \times 3 + 2 = 11$ messages. Le bon finit à 360 min.

::: demonstration

**Données.** $B = 480$ min ; $T_0 = 0$ ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$, $d_4 = 180$ min ; trois messages par demande acceptée, deux par demande refusée.

**On cherche.** La branche prise à chaque tour, le nombre $N$ de messages et le total $T_4$.

**Raisonnement.** Démonstration directe : on suit la boucle tour par tour, en appliquant la garde du fragment `alt`.

**Étape 1, les gardes.** À chaque tour $k$, la racine compare $T_{k-1} + d_k$ au budget $B$.

**Étape 2, le compte.** On additionne les messages de chaque tour.

:::: calcul Branches et messages
- [3] Tour 1 : $T_0 + d_1 = 0 + 90 = 90 \leq 480$, branche acceptée, $T_1 = 90$ min, 3 messages.
- [3] Tour 2 : $T_1 + d_2 = 90 + 150 = 240 \leq 480$, branche acceptée, $T_2 = 240$ min, 3 messages.
- [3] Tour 3 : $T_2 + d_3 = 240 + 120 = 360 \leq 480$, branche acceptée, $T_3 = 360$ min, 3 messages.
- [4] Tour 4 : $T_3 + d_4 = 360 + 180 = 540 > 480$, branche refusée. Le bon lève `BudgetExceededError`, `save` n'est pas envoyé : 2 messages, et $T_4 = T_3 = 360$ min.
- [4] Nombre de messages : on multiplie les tours acceptés par 3, puis on ajoute le tour refusé.

  $$N = 3 \times 3 + 1 \times 2 = 9 + 2 = 11$$

- [1] Résultat :

  $$N = 11, \quad T_4 = 360 \text{ min}$$

::::

**Conclusion.** Trois branches acceptées et une refusée ; le service envoie 11 messages et le bon finit à 360 min.

:::

```python run
BUDGET_MINUTES = 480
REQUESTS = (90, 150, 120, 180)


def run_loop(requests, budget):
    """Replays the loop fragment and logs every message sent."""
    total = 0
    messages = []
    for request in requests:
        messages.append("get")
        messages.append(f"add_intervention({request})")
        if total + request <= budget:
            total += request
            messages.append("save")
            branch = "acceptée"
        else:
            branch = "refusée"
        print(f"{request:>3} min : branche {branch}, T = {total} min")
    return messages, total


messages, total = run_loop(REQUESTS, BUDGET_MINUTES)
print(f"Messages envoyés : {len(messages)} ; total final : {total} min")
```

## Exercice 3 — Le cycle de vie d'un bon de travail (exercice pivot : diagramme d'états-transitions)

On reprend la machine à états de la règle 4. Le bon `WO-2026-014` reçoit, dans l'ordre, les événements suivants : ajouter 90, 150, 120, 180 min, clore, ajouter 30 min, clore.

1. Donnez l'état et le total après chaque événement.
2. Démontrez qu'une fois clos, le bon ne change plus, quels que soient les événements suivants.
3. Écrivez trois tests de la machine à états.

**Solution**

Le bon passe à « En cours » avec 90 min, puis 240 et 360 min. La demande de 180 min est refusée par la garde. La clôture le fait passer à « Clos » à 360 min.

Ensuite, l'ajout de 30 min et la seconde clôture sont refusés : aucune transition ne sort de « Clos » vers un autre état que l'état final. Le bon reste « Clos » à 360 min.

Les trois tests vérifient la garde, le refus après clôture et l'annulation d'un bon resté ouvert.

::: demonstration

**Données.** $B = 480$ min ; la table des transitions de la règle 4 ; sept événements.

**On cherche.** L'état et le total après chaque événement, puis une preuve que l'état « Clos » est définitif.

**Raisonnement.** Démonstration par l'absurde pour la question 2, après un calcul direct des états.

**Étape 1, les états successifs.** On applique la table, puis la garde de chaque ajout.

:::: calcul États après chaque événement
- [3] Ajouter 90 depuis « Ouvert » : $90 \leq 480$, donc « En cours », $T = 90$ min.
- [3] Ajouter 150, puis 120 : $90 + 150 = 240 \leq 480$, puis $240 + 120 = 360 \leq 480$ ; « En cours », $T = 360$ min.
- [4] Ajouter 180 : $360 + 180 = 540 > 480$, la garde est fausse ; l'état et le total ne changent pas.
- [3] Clore depuis « En cours » : la transition existe, donc « Clos », $T = 360$ min, et `WorkOrderClosed` est publié.
- [4] Ajouter 30 puis clore depuis « Clos » : les couples (Clos, ajouter) et (Clos, clore) ne sont pas dans la table, donc les deux sont refusés.
- [1] Résultat :

  $$\text{état final « Clos »}, \quad T = 360 \text{ min}$$

::::

**Étape 2, l'absurde.** Supposons qu'un événement $e$ fasse quitter « Clos » vers un état $E$ autre que l'état final. Alors la table contient une transition de « Clos » vers $E$ pour l'événement $e$.

Or la table ne contient que quatre transitions, et aucune ne part de « Clos ». Cela contredit la supposition : aucun événement ne fait quitter « Clos ». Le total ne change que par une transition « ajouter » acceptée ; il reste donc à 360 min.

**Conclusion.** Après les sept événements, le bon est « Clos » avec $T = 360$ min ; deux ajouts et une clôture ont été refusés, et l'état « Clos » est définitif.

:::

```python run
BUDGET_MINUTES = 480
TRANSITIONS = {
    ("Ouvert", "ajouter"): "En cours",
    ("Ouvert", "annuler"): "Annulé",
    ("En cours", "ajouter"): "En cours",
    ("En cours", "clore"): "Clos",
}
DAY = (("ajouter", 90), ("ajouter", 150), ("ajouter", 120),
       ("ajouter", 180), ("clore", 0), ("ajouter", 30), ("clore", 0))
EXPECTED_TOTAL = 360


class TransitionRefusedError(Exception):
    """No transition, or a false guard, for this event."""


class WorkOrderLifecycle:
    def __init__(self, budget_minutes):
        self.budget_minutes = budget_minutes
        self.state = "Ouvert"
        self.total_minutes = 0

    def handle(self, event, minutes=0):
        target = TRANSITIONS.get((self.state, event))
        if target is None:
            raise TransitionRefusedError(f"{event} depuis {self.state}")
        if event == "ajouter":
            if self.total_minutes + minutes > self.budget_minutes:
                raise TransitionRefusedError("garde fausse")
            self.total_minutes += minutes
        self.state = target


def replay(events):
    order = WorkOrderLifecycle(BUDGET_MINUTES)
    refused = 0
    for event, minutes in events:
        try:
            order.handle(event, minutes)
        except TransitionRefusedError:
            refused += 1
    return order, refused


def test_guard_refuses_over_budget():
    order, refused = replay(DAY[:4])
    assert (order.state, order.total_minutes, refused) == (
        "En cours", EXPECTED_TOTAL, 1)


def test_closed_is_final():
    order, refused = replay(DAY)
    assert (order.state, order.total_minutes, refused) == (
        "Clos", EXPECTED_TOTAL, 3)


def test_open_order_can_be_cancelled():
    order, _ = replay((("annuler", 0),))
    assert order.state == "Annulé"


TESTS = (test_guard_refuses_over_budget, test_closed_is_final,
         test_open_order_can_be_cancelled)
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis")
order, refused = replay(DAY)
print(f"État final : {order.state}, T = {order.total_minutes} min, "
      f"{refused} événements refusés")
```

# Ce qu'il faut retenir

- Un diagramme de comportement montre ce que fait le système au cours du temps ; UML 2.5.1 en compte sept.

- Le diagramme de cas d'utilisation montre les acteurs et leurs objectifs ; `«include»` part du cas de base, `«extend»` du cas facultatif.

- Le diagramme de séquence range les messages de haut en bas ; les fragments `alt`, `opt`, `loop`, `break` y ajoutent la logique.

- Le diagramme d'activité enchaîne des actions, avec des décisions gardées, du parallélisme et des partitions.

- Le diagramme d'états-transitions décrit un seul objet ; une transition s'écrit `événement [garde] / effet`.

  - $\boldsymbol{T + d \leq B}$, ici $\boldsymbol{360 + 180 = 540 > 480}$ : garde fausse

- Une transition absente veut dire « interdit » : un bon clos ne reçoit plus rien.

- La démarche de Roques part des cas d'utilisation et descend vers les objets ; chaque diagramme répond à une question.

# Récapitulatif / antisèche

| Ce que je veux montrer | Diagramme | Éléments clés | Section |
|---|---|---|---|
| Qui utilise le système, pour quoi | cas d'utilisation | acteur, cas, frontière, `«include»`, `«extend»` | Règle 1 |
| Les messages d'un scénario | séquence | ligne de vie, message, retour, `alt`, `loop`, `break` | Règle 2 |
| Un travail partagé, avec choix | activité | action, décision gardée, débranchement, partition | Règle 3 |
| La vie d'un objet | états-transitions | état, `événement [garde] / effet` | Règle 4 |
| Le bon diagramme | démarche de Roques | une question, un diagramme | Règle 5 |
| Vérifier le sens d'une flèche | disjonction de cas | `«include»` ou `«extend»` | Exercice 1 |
| Compter les messages d'une boucle | séquence | pour chaque branche du `alt` : passages × messages ; puis additionner les branches | Exercice 2 |
| Prouver qu'un état est définitif | démonstration par l'absurde | aucune transition sortante | Exercice 3 |

# Ressources et liens

- [OMG, *Unified Modeling Language* 2.5.1, la spécification (décembre 2017)](https://www.omg.org/spec/UML/2.5.1/About-UML)
- [Pascal Roques, *UML 2 par la pratique* (Eyrolles), fiche de la 8e édition](https://www.eyrolles.com/Livre/9782212125658)
- [Mermaid : diagrammes de séquence](https://mermaid.js.org/syntax/sequenceDiagram.html)
- [Mermaid : diagrammes d'états](https://mermaid.js.org/syntax/stateDiagram.html)
- [Mermaid : organigrammes, pour les diagrammes d'activité](https://mermaid.js.org/syntax/flowchart.html)
- [Martin Fowler, *UML Distilled*, 3e édition](https://martinfowler.com/books/uml.html)
- [Refactoring.Guru : le patron État](https://refactoring.guru/fr/design-patterns/state)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
