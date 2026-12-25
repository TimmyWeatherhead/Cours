---
id: Timmy-INF-UML-UDIA-001
titre: "UML 2 : les diagrammes de comportement"
niveau: intermediaire
classe: BAC+1
filiere: [BUT]
tags: [but-informatique, uml, ddd, cas-utilisation, diagramme-de-sequence, diagramme-d-activite, etats-transitions]
metiers: [Automatisme, Développement avec l'IA]
ordre: 2
resume: Un plan montre une maison ; il ne montre pas la journée de ses habitants. Pour un logiciel, quatre dessins racontent ce qui se passe. Qui s'en sert, qui parle à qui, quelles étapes s'enchaînent, par quels états passe un objet ? Ce cours apprend à les lire, à choisir le bon, et à en tirer des tests en Python.
---

> **Fil rouge UML (langage de modélisation unifié)** · **Vient de** : [les diagrammes de structure](uml2-par-la-pratique.md), [héritage et polymorphisme](../python/poo-heritage-polymorphisme.md) · **Sert à** : [description textuelle d'un cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md), [patrons de conception comportementaux](../design-patterns/design-patterns-comportementaux.md), [entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 1 « Développer des applications informatiques simples », apprentissage critique « AC11.02 : Élaborer des conceptions simples » ; ressource R2.01 « Développement orienté objets » (semestre 2), savoir de référence « Initiation à la conception orientée objet détaillée (ex : diagramme de classes, séquence…) »

**À la fin de ce cours, vous saurez :**

- choisir le diagramme qui répond à une question (exercice 1) ;
- placer dans le bon sens les flèches d'un diagramme de cas d'utilisation (exercice 2) ;
- suivre un diagramme de séquence et compter ses messages (exercice 3) ;
- calculer la durée d'un travail fait en parallèle (exercice 4) ;
- dessiner une machine à états, la compléter et la tester (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : un diagramme de classes ne dit pas ce qui se passe

Une petite et moyenne entreprise (PME) d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le [cours précédent](uml2-par-la-pratique.md) a dessiné son diagramme de classes : `WorkOrder`, `Duration`, `SparePart`, le technicien.

Ce diagramme montre ce que le système **contient**. Il ne dit rien de ce qui se passe quand un technicien note 180 min sur le bon `WO-2026-014`, déjà à 360 min pour un budget de 480 min.

Qui demande l'ajout ? Dans quel ordre les objets se parlent-ils ? Que devient le bon une fois clos ? Ces questions portent sur le **comportement** du système : ce qu'il fait au cours du temps.

::: facile
Un plan de maison montre les pièces.
La journée des habitants demande un autre dessin.
Ce cours apprend 4 dessins qui racontent.
:::

## Les diagrammes de comportement d'UML 2.5.1

Le langage de modélisation unifié, UML (Unified Modeling Language), est normalisé par l'OMG (Object Management Group). Sa version en vigueur, la 2.5.1, date de décembre 2017. Elle range ses quatorze diagrammes en deux familles : les diagrammes de structure, vus au cours précédent, et les diagrammes de comportement.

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

::: facile
Chaque dessin répond à 1 question.
Qui s'en sert ? Qui parle à qui ?
Quelles étapes ? Dans quel état est l'objet ?
:::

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
- **Interprétation.** On part du besoin et l'on descend vers un objet : c'est l'ordre de la démarche de Pascal Roques, présentée juste après.

> **À retenir** : une action se fait, un événement arrive, un état dure. Un message va d'un objet à un autre.

::: facile
Une ampoule est allumée : c'est un **état**.
On appuie sur le bouton : c'est un **événement**.
Le courant passe : c'est une **action**.
:::

## La démarche de Pascal Roques, en résumé

UML est un langage : il dit comment dessiner, pas quoi dessiner ni dans quel ordre. Pascal Roques, dans *UML 2 par la pratique*, propose une **démarche** : un ordre de travail guidé par les cas d'utilisation.

1. **Cas d'utilisation.** On recense les acteurs et leurs objectifs, puis on décrit chaque cas en texte.
2. **Diagramme de séquence système.** Pour chaque cas, l'acteur dialogue avec le système vu comme une boîte noire.
3. **Classes d'analyse.** On dessine les concepts du domaine, comme au [cours précédent](uml2-par-la-pratique.md).
4. **Diagramme de séquence de conception.** On ouvre la boîte noire : les objets internes se répartissent les messages.
5. **États-transitions.** Pour chaque objet au cycle de vie riche, on dessine ses états.
6. **Classes de conception, puis code.** Le diagramme final porte les méthodes découvertes par les séquences.

On ne dessine pas tout. Chaque diagramme répond à une question posée ; sans question, il ne sert à rien.

::: facile
On commence par la demande de l'utilisateur.
On finit par le code.
Entre les 2, chaque dessin ajoute un détail.
:::

# Les règles et les outils

## Règle 1 : montrer les acteurs et leurs objectifs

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

![À gauche, la flèche « include » part de « Noter une intervention », qui a toujours besoin de « S'identifier » ; à droite, la flèche « extend » part de « Signaler un dépassement », facultatif, vers « Noter une intervention »](img/cpt-include-extend.svg)

**Sur le schéma.**

- **`«include»`, à gauche.** La flèche part du cas qui a **toujours** besoin de l'autre.
- **`«extend»`, à droite.** La flèche part du cas **facultatif**.
- **Interprétation.** La flèche part toujours de celui qui connaît l'autre : le cas de base ignore ses extensions.

::: facile
Pour entrer au cinéma, il faut toujours un billet : **include**.
On peut ajouter du pop-corn : **extend**.
Le bonhomme montre qui utilise le système.
:::

## Règle 2 : ranger les messages dans le temps

Un **diagramme de séquence** montre les messages échangés par des objets, dans l'ordre où ils sont envoyés. Le temps s'écoule de haut en bas.

- **Ligne de vie.** Une colonne en pointillés par participant, surmontée de son nom : `: WorkOrder`, ou `order : WorkOrder` si l'objet est nommé.
- **Message synchrone.** Flèche pleine à tête pleine : l'émetteur attend la réponse.
- **Message asynchrone.** Flèche à tête ouverte : l'émetteur n'attend pas, comme pour un événement publié.
- **Message de retour.** Flèche en pointillés : la réponse ou la valeur rendue.
- **Barre d'activation.** Un rectangle fin sur la ligne de vie, tant que l'objet traite un message.

![Les parties d'un diagramme de séquence : deux lignes de vie, un message synchrone à tête pleine, une barre d'activation, un message de retour en pointillés, le temps qui descend](img/cpt-sequence.svg)

**Sur le schéma.**

- **De haut en bas.** Le temps descend : le message du haut est envoyé en premier.
- **De gauche à droite.** L'appel part vers l'objet qui travaille ; la réponse revient en pointillés.
- **Interprétation.** La barre d'activation dure du message reçu jusqu'à la réponse.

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

**Ce que cela représente.**

- **Données.** Un bon à $T = 360$ min, un budget $B = 480$ min, une demande $d = 120$ min.
- **Méthode.** Le service envoie trois messages ; la racine teste $T + d = 360 + 120 = 480 \leq 480$.
- **Résultat.** La demande est acceptée et le total vaut $T = 480$ min.
- **Interprétation.** L'ordre affiché, lire, ajouter, enregistrer, est celui des flèches du dessin.

::: facile
On lit ce dessin comme une bande dessinée, de haut en bas.
Chaque colonne est un personnage.
Chaque flèche est une phrase envoyée à un autre.
:::

## Règle 3 : enchaîner des actions et des choix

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

**Durée d'un débranchement.** Deux branches partent ensemble. La jonction attend la dernière. Notons $t_1$ et $t_2$ les durées des branches :

$$t = \max(t_1\,;\,t_2)$$

![Deux chronogrammes : en série, les branches de 25 et 10 min durent 35 min ; en parallèle, elles durent 25 min, et la branche courte attend 15 min](img/cpt-parallele.svg)

**Sur le graphe.**

- **En haut.** Une branche après l'autre : les durées s'ajoutent.
- **En bas.** Les deux branches ensemble : la plus longue décide.
- **Interprétation.** Raccourcir la branche courte ne fait rien gagner.

::: demonstration La durée d'un débranchement

**Données.** Deux branches de durées $t_1$ et $t_2$, lancées au même instant 0. La jonction passe quand les deux branches sont finies.

**On cherche.** L'instant $t$ où la jonction passe.

**Raisonnement.** Démonstration directe : on montre que $t$ n'est ni plus petit, ni plus grand que la plus longue durée.

:::: calcul Instant de la jonction
- [3] La branche 1 finit à l'instant $t_1$, la branche 2 à l'instant $t_2$.
- [4] La jonction attend chacune d'elles : $t \geq t_1$ et $t \geq t_2$. Donc $t$ est au moins égal à la plus grande.
- [4] À l'instant de la plus grande durée, les deux branches sont finies : la jonction passe sans attendre davantage.
- [1] Les deux constats donnent :

  $$t = \max(t_1\,;\,t_2)$$

::::

**Conclusion.** La durée d'un débranchement, en min, est celle de sa branche la plus longue.

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 435 à 437](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : la durée d'un travail en parallèle est celle de sa plus longue chaîne.

:::

::: facile
Pendant que les pâtes cuisent, on prépare la sauce.
Le repas est prêt quand le plus long est fini.
Le losange pose une question : on suit 1 seule réponse.
:::

## Règle 4 : décrire la vie d'un seul objet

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

**Prouver qu'une règle est toujours vraie.** Une machine à états peut recevoir une infinité de suites d'événements. On ne les essaie pas toutes. On vérifie une règle $R$ au départ, puis sur chaque flèche.

::: demonstration Une règle conservée par chaque transition reste vraie

**Données.** Une machine à états. Une règle $R$ vraie dans l'état de départ $E_0$. Chaque transition qui part d'un état où $R$ est vraie arrive dans un état où $R$ est vraie.

**On cherche.** Une preuve que $R$ est vraie dans tout état atteint.

**Raisonnement.** Démonstration par récurrence sur le nombre $n$ de transitions suivies.

:::: calcul Du départ à l'état atteint
- [4] Après $0$ transition, la machine est dans l'état $E_0$, où $R$ est vraie.
- [3] Supposons $R$ vraie dans tout état $E_n$ atteint après $n$ transitions.
- [4] L'état $E_{n+1}$ s'obtient par une transition depuis un tel état $E_n$. Elle conserve $R$ : la règle est donc vraie dans $E_{n+1}$.
- [1] De proche en proche, pour tout entier $n \geq 0$ :

  $$R \text{ est vraie dans } E_n$$

::::

**Conclusion.** Vérifier le départ et chaque flèche suffit, quel que soit le nombre d'événements (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, p. 177 et 178](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : « The Invariant Principle ».

:::

Pour le bon, la règle est $T \leq B$. Elle est vraie au départ, car $T = 0$. Chaque flèche « ajouter » porte une garde qui la conserve ; les autres flèches ne changent pas $T$.

::: facile
Un feu tricolore a 3 états : vert, orange, rouge.
Les flèches disent dans quel ordre il change.
Une flèche absente est un passage interdit.
:::

## Règle 5 : choisir le diagramme d'après la question

On ne dessine pas les quatre diagrammes pour chaque besoin. On part de la question, et l'on prend le diagramme qui y répond le plus directement.

- **Un acteur, un objectif.** Diagramme de cas d'utilisation, puis description textuelle du cas.
- **Plusieurs objets qui collaborent pour un scénario.** Diagramme de séquence.
- **Un travail qui passe d'un acteur à l'autre, avec choix ou parallélisme.** Diagramme d'activité.
- **Un objet avec un attribut « statut » et des règles selon ce statut.** Diagramme d'états-transitions.

Le dernier signal est le plus sûr. Si le code teste `if order.status == "Clos"` en plusieurs endroits, il manque un diagramme d'états. En conception, le [patron État](../design-patterns/design-patterns-comportementaux.md) le traduira en classes.

::: facile
On part toujours de la question.
1 question, 1 dessin.
:::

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

**Étape 1, cas d'utilisation.** Le technicien déclenche « Noter une intervention » quatre fois, le chef d'atelier « Clore le bon de travail » une fois. Le magasin, acteur secondaire, reçoit la clôture.

**Étape 2, séquence.** Pour chaque demande, le service `RecordIntervention` envoie `get`, puis `add_intervention`, puis `save` si l'ajout est accepté. Une demande acceptée coûte trois messages ; une demande refusée, deux.

**Étape 3, activité.** La décision `[T + d ≤ B]` vaut `[oui]` pour 90, 150 et 120 min. Elle vaut `[non]` pour 180 min : le technicien réduit sa demande.

**Étape 4, états-transitions.** Le bon passe de « Ouvert » à « En cours » au premier ajout, y reste, puis passe à « Clos ».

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

> **Piège classique** : inverser la flèche `«include»`. **Copie fautive :** « de *S'identifier* vers *Noter une intervention*, avec `«include»`. » **Diagnostic :** le dessin dit que l'identification contient la saisie d'une intervention. **Correction :** `«include»` part du cas qui a **toujours** besoin de l'autre ; `«extend»` part du cas **facultatif**.

> **Piège n°2** : découper un cas d'utilisation en étapes. **Copie fautive :** « trois ellipses : saisir la durée, vérifier le budget, enregistrer. » **Diagnostic :** aucune n'est un objectif de l'acteur ; c'est un organigramme déguisé. **Correction :** une seule ellipse, « Noter une intervention ». Les étapes vont dans la description textuelle.

> **Piège n°3** : prendre une action pour un état. **Copie fautive :** « états du bon : *Diagnostic*, *Saisie*, *Vérification*. » **Diagnostic :** ce sont des actions du technicien. **Correction :** un état se lit « le bon **est** … » : ouvert, en cours, clos. Une suite d'actions va dans un diagramme d'activité.

> **Piège n°4** : croire que `break` arrête tout. **Copie fautive :** « un `break` dans la `loop` des interventions, pour abandonner le scénario. » **Diagnostic :** il ne quitte que le fragment qui le contient ; la suite s'exécute. **Correction :** pour tout arrêter, on place le `break` au niveau du diagramme entier.

> **Piège n°5** : additionner deux branches parallèles. **Copie fautive :** « 25 min et 10 min en parallèle : 35 min. » **Diagnostic :** elles avancent en même temps. **Correction :** on prend la plus longue, soit 25 min.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quel diagramme pour quelle question ?

**Difficulté : 1/5**

**Énoncé.** Une équipe prépare le logiciel d'un distributeur de boissons. Associez chaque question à un diagramme : cas d'utilisation, séquence, activité, ou états-transitions.

1. Qui se sert du distributeur, et pour obtenir quoi ?
2. Le distributeur peut-il encore rendre la monnaie quand il est « En panne » ?
3. Dans quel ordre l'écran, le monnayeur et le stock se parlent-ils pour vendre un café ?
4. Que fait le réparateur, puis le livreur, de l'appel jusqu'à la remise en service ?

**Solution**

| Question | Diagramme | Indice dans la phrase |
|---|---|---|
| 1 | cas d'utilisation | « qui », « pour obtenir quoi » |
| 2 | états-transitions | « quand il est » : un état du distributeur |
| 3 | séquence | « se parlent-ils », « dans quel ordre » |
| 4 | activité | un travail qui passe d'une personne à l'autre |

## Exercice 2 — Quatre flèches à vérifier

**Difficulté : 2/5**

**Énoncé.** Un étudiant a dessiné quatre relations entre cas d'utilisation.

- **R1.** « Noter une intervention » `«include»` « S'identifier ».
- **R2.** « S'identifier » `«include»` « Clore le bon de travail ».
- **R3.** « Signaler un dépassement » `«extend»` « Noter une intervention ».
- **R4.** « Noter une intervention » `«extend»` « Signaler un dépassement ».

Dites si chaque relation est juste ou fausse, et justifiez.

**Solution**

Pour une flèche de $A$ vers $B$, on pose une question. Avec `«include»` : $A$ a-t-il toujours besoin de $B$ ? Avec `«extend»` : $A$ est-il un ajout facultatif à $B$ ?

| Relation | Réponse à la question | Verdict |
|---|---|---|
| R1 | oui, on s'identifie toujours avant de noter | juste |
| R2 | non, on s'identifie aussi sans clore de bon | fausse |
| R3 | oui, le signalement n'a lieu que si $T + d > B$ | juste |
| R4 | non, noter est l'objectif du technicien | fausse |

```python run
ALWAYS_NEEDS = {("Noter", "S'identifier"), ("Clore", "S'identifier")}
OPTIONAL_ADDITION = {("Signaler", "Noter")}
RELATIONS = (
    ("R1", "Noter", "include", "S'identifier"),
    ("R2", "S'identifier", "include", "Clore"),
    ("R3", "Signaler", "extend", "Noter"),
    ("R4", "Noter", "extend", "Signaler"),
)


def is_correct(source, kind, target):
    rule = ALWAYS_NEEDS if kind == "include" else OPTIONAL_ADDITION
    return (source, target) in rule


for label, source, kind, target in RELATIONS:
    verdict = "juste" if is_correct(source, kind, target) else "fausse"
    print(f"{label} ({kind}) : {verdict}")
```

## Exercice 3 — Compter les messages

**Difficulté : 3/5**

**Énoncé.** Le service `RecordIntervention` reçoit $k$ demandes pour un même bon. Le diagramme de séquence de la [règle 2](#regle-2-ranger-les-messages-dans-le-temps) est placé dans un fragment `loop`, une fois par demande. Parmi ces demandes, $r$ sont refusées.

1. Combien de messages le service envoie-t-il au dépôt et au bon pour une demande acceptée ? Et pour une demande refusée ?
2. Exprimez le nombre total $N$ de messages en fonction de $k$ et de $r$.
3. Le bon est vide, le budget vaut 480 min. On demande 90, 150, 120, puis 180 min. Calculez $N$ et le total final.

**Solution**

1. **Par demande.** Acceptée : `get`, `add_intervention`, `save`, soit 3 messages. Refusée : `save` n'est pas envoyé, il en reste 2.
2. **Nombre total.** On additionne les deux sortes de demandes.

:::: calcul Messages envoyés par le service
- [3] Il y a $k - r$ demandes acceptées et $r$ demandes refusées :

  $$N = 3\,(k - r) + 2\,r$$

- [4] On développe, puis on regroupe les termes en $r$ :

  $$N = 3k - 3r + 2r = 3k - r$$

- [4] Les totaux successifs sont 90, 240 et 360 min. La quatrième demande donnerait $360 + 180 = 540 > 480$ : elle est refusée, donc $r = 1$.
- [2] Avec $k = 4$ et $r = 1$ :

  $$N = 3 \times 4 - 1$$

- [1] Résultat :

  $$N = 11 \text{ messages}$$

::::

3. **Total final.** Le bon finit à 360 min, car la demande refusée ne le change pas.

```python run
BUDGET_MINUTES = 480
REQUESTS = (90, 150, 120, 180)


def run_loop(requests, budget):
    """Replay the loop fragment and log every message sent."""
    total = 0
    refused = 0
    messages = []
    for request in requests:
        messages.append("get")
        messages.append("add_intervention")
        if total + request <= budget:
            total = total + request
            messages.append("save")
        else:
            refused = refused + 1
        print(f"{request:>3} min -> T = {total} min, "
              f"{len(messages)} messages")
    return messages, refused


messages, refused = run_loop(REQUESTS, BUDGET_MINUTES)
print("Formule 3k - r :", 3 * len(REQUESTS) - refused)
```

## Exercice 4 — Changer l'outil d'une presse

**Difficulté : 3/5**

**Énoncé.** Pour changer l'outil d'une presse, on enchaîne :

- **Avant le débranchement.** Arrêter et consigner la presse, 5 min.
- **Branche A.** Démonter l'ancien outil (12 min), puis monter le nouveau (15 min).
- **Branche B.** Préparer la matière (10 min), puis régler le convoyeur (8 min).
- **Après la jonction.** Faire une pièce d'essai, 6 min.

1. Calculez la durée du changement avec une seule personne, qui fait tout à la suite.
2. Calculez-la avec deux personnes, une par branche.
3. On gagne 5 min sur l'une des tâches. Laquelle choisir : le montage ou le réglage du convoyeur ?

**Solution**

:::: calcul Durée du changement d'outil
- [3] Notons $t_0$ la durée avant le débranchement, $t_A$ et $t_B$ celles des branches, $t_f$ celle de la fin. En série, tout s'ajoute :

  $$t_s = t_0 + t_A + t_B + t_f$$

- [4] En parallèle, la jonction attend la plus longue branche :

  $$t_p = t_0 + \max(t_A\,;\,t_B) + t_f$$

- [2] Durées des branches : $t_A = 12 + 15 = 27$ min et $t_B = 10 + 8 = 18$ min.
- [2] En série :

  $$t_s = 5 + 27 + 18 + 6 = 56 \text{ min}$$

- [1] En parallèle :

  $$t_p = 5 + 27 + 6 = 38 \text{ min}$$

::::

**Où gagner 5 min ?** Le montage est dans la branche A, la plus longue : la durée passe à $38 - 5 = 33$ min. Le réglage est dans la branche B : elle finirait plus tôt, puis attendrait. La durée resterait à 38 min.

```python run
BEFORE = 5
AFTER = 6


def change_time(branch_a, branch_b, parallel=True):
    a, b = sum(branch_a), sum(branch_b)
    return BEFORE + (max(a, b) if parallel else a + b) + AFTER


print("Une personne :", change_time((12, 15), (10, 8), False), "min")
print("Deux personnes :", change_time((12, 15), (10, 8)), "min")
print("Montage raccourci :", change_time((12, 10), (10, 8)), "min")
print("Réglage raccourci :", change_time((12, 15), (10, 3)), "min")
```

## Exercice 5 — Le convoyeur qui redémarre tout seul

**Difficulté : 3/5**

**Énoncé.** Un convoyeur a trois états : « Arrêt », « Marche », « Défaut ». Un stagiaire propose ces transitions :

| État de départ | Événement | État d'arrivée |
|---|---|---|
| Arrêt | départ | Marche |
| Marche | stop | Arrêt |
| Marche | bourrage | Défaut |
| Défaut | bourrage retiré | Marche |

1. Quelle flèche est dangereuse pour la personne qui retire le carton coincé ?
2. Proposez une correction : après un défaut, le convoyeur ne redémarre que sur une demande volontaire.
3. Dans le modèle corrigé, combien d'événements au moins séparent « Défaut » de « Marche » ?

**Solution**

1. **La flèche dangereuse.** `Défaut → Marche` sur « bourrage retiré ». Le tapis repart au moment où la main est encore près de lui.
2. **La correction.** On remplace cette flèche par `Défaut → Arrêt`, sur l'événement « réarmement », avec la garde « bourrage retiré ». L'opérateur appuie ensuite sur « départ ».

![Machine à états corrigée : Arrêt vers Marche sur départ, Marche vers Arrêt sur stop, Marche vers Défaut sur bourrage, Défaut vers Arrêt sur réarmement ; la flèche directe de Défaut vers Marche est barrée](img/cpt-convoyeur.svg)

**Sur le schéma.**

- **En rouge.** La flèche supprimée : elle remettait le tapis en marche sans demande.
- **En vert.** Le nouveau chemin passe par « Arrêt ».
- **Interprétation.** Le dessin rend visible un danger que le code cacherait dans un `if`. Une vraie machine demande en plus un circuit de sécurité conforme aux normes.

3. **Deux événements.** Aucune flèche ne va directement de « Défaut » à « Marche ». Il faut « réarmement », puis « départ ».

```python run
CORRECTED = {
    ("Arrêt", "départ"): "Marche",
    ("Marche", "stop"): "Arrêt",
    ("Marche", "bourrage"): "Défaut",
    ("Défaut", "réarmement"): "Arrêt",
}


def shortest(transitions, start, goal):
    """Return the shortest list of events from start to goal."""
    paths = [(start, [])]
    seen = {start}
    while paths:
        state, events = paths.pop(0)
        if state == goal:
            return events
        for (source, event), target in transitions.items():
            if source == state and target not in seen:
                seen.add(target)
                paths.append((target, events + [event]))
    return None


proposed = dict(CORRECTED)
del proposed[("Défaut", "réarmement")]
proposed[("Défaut", "bourrage retiré")] = "Marche"
for label, table in (("Proposé", proposed), ("Corrigé", CORRECTED)):
    events = shortest(table, "Défaut", "Marche")
    print(f"{label} : {len(events)} événement(s), {', '.join(events)}")
```

## Exercice 6 — La table complète

**Difficulté : 4/5**

**Énoncé.** Le bon de travail a quatre états : « Ouvert », « En cours », « Clos », « Annulé ». Il reçoit trois événements : « ajouter », « clore », « annuler ».

1. Un tableau a une ligne par état et une colonne par événement. Combien a-t-il de cases ?
2. Combien de cases contiennent une transition, d'après le diagramme de la [règle 4](#regle-4-decrire-la-vie-d-un-seul-objet) ? Combien doivent être refusées ?
3. On veut un test par case, et un test de plus pour chaque garde fausse. Combien de tests faut-il ?
4. L'atelier demande d'annuler aussi un bon « En cours ». Que changer ?

**Solution**

:::: calcul Nombre de tests de la machine
- [3] Avec $e$ états et $v$ événements, chaque couple a une case :

  $$n = e\,v$$

- [2] Application numérique :

  $$n = 4 \times 3 = 12 \text{ cases}$$

- [4] Quatre cases portent une transition : ouvert et ajouter, ouvert et annuler, en cours et ajouter, en cours et clore. Les autres sont refusées : $12 - 4 = 8$.
- [4] Deux transitions ont une garde sur le budget, celles d'« ajouter ». Chacune demande un test de plus.
- [1] Résultat :

  $$n_t = 12 + 2 = 14 \text{ tests}$$

::::

![Table des 4 états et des 3 événements : 4 cases vertes portent l'état d'arrivée, 8 cases grises sont refusées](img/cpt-table.svg)

**Sur le graphe.**

- **En vert.** Les quatre transitions du diagramme, avec leur état d'arrivée.
- **En gris.** Les huit cas à refuser. Le dessin les cache ; la table les montre.
- **Interprétation.** Les lignes « Clos » et « Annulé » sont vides : ces deux états sont définitifs.

**Annuler un bon en cours.** On ajoute une flèche de « En cours » vers « Annulé », donc une ligne dans la table. Il y a alors 5 transitions et 7 refus ; le nombre de tests ne change pas. Il faut aussi demander au métier ce que deviennent les minutes déjà notées.

```python run
STATES = ("Ouvert", "En cours", "Clos", "Annulé")
EVENTS = ("ajouter", "clore", "annuler")
GUARDED = ("ajouter",)
TRANSITIONS = {
    ("Ouvert", "ajouter"): "En cours",
    ("Ouvert", "annuler"): "Annulé",
    ("En cours", "ajouter"): "En cours",
    ("En cours", "clore"): "Clos",
}


def count(transitions):
    cells = len(STATES) * len(EVENTS)
    guards = sum(event in GUARDED for _, event in transitions)
    return cells, len(transitions), cells - len(transitions), cells + guards


for state in STATES:
    row = [TRANSITIONS.get((state, event), "refusé") for event in EVENTS]
    print(f"{state:>8} : {' | '.join(row)}")
extended = dict(TRANSITIONS)
extended[("En cours", "annuler")] = "Annulé"
for label, table in (("Avant", TRANSITIONS), ("Après", extended)):
    cells, allowed, refused, tests = count(table)
    print(f"{label} : {cells} cases, {allowed} transitions, "
          f"{refused} refus, {tests} tests")
```

## Exercice 7 — Le cycle de vie d'un bon (exercice pivot : diagramme d'états-transitions)

**Difficulté : 5/5**

**Énoncé.** On reprend la machine à états de la règle 4, avec un budget de 480 min. Le bon reçoit, dans l'ordre : ajouter 90, 150, 120, 180 min, clore, ajouter 30 min, clore.

**Rappel.** Le [bon de travail](../python/poo.md) garde l'invariant $T \leq B$ : il refuse l'ajout qui le ferait dépasser.

1. Donnez l'état et le total après chaque événement.
2. Démontrez qu'une fois clos, le bon ne change plus, quels que soient les événements suivants.
3. Écrivez trois tests de la machine à états.

**Solution**

1. **Les sept événements.** On lit la table, puis on teste la garde.

| Événement | Vérification | État | Total |
|---|---|---|---|
| ajouter 90 | $90 \leq 480$ | En cours | 90 min |
| ajouter 150 | $90 + 150 = 240 \leq 480$ | En cours | 240 min |
| ajouter 120 | $240 + 120 = 360 \leq 480$ | En cours | 360 min |
| ajouter 180 | $360 + 180 = 540 > 480$, refusé | En cours | 360 min |
| clore | transition présente | Clos | 360 min |
| ajouter 30 | aucune transition, refusé | Clos | 360 min |
| clore | aucune transition, refusé | Clos | 360 min |

2. **« Clos » est définitif.** On applique le principe de la règle 4 à une règle bien choisie.

::: demonstration

**Données.** La table des transitions du bon. Un bon clos, de total $T_c$.

**On cherche.** Une preuve que l'état reste « Clos » et que le total reste $T_c$ après toute suite d'événements.

**Raisonnement.** Démonstration par récurrence sur le nombre $n$ d'événements reçus après la clôture.

:::: calcul Un bon clos ne change plus
- [4] Après $0$ événement, l'état est « Clos » et le total vaut $T_c$ : la règle est vraie.
- [3] Supposons qu'après $n$ événements, l'état soit « Clos » et le total $T_n = T_c$.
- [4] L'événement suivant est « ajouter », « clore » ou « annuler ». Aucun des trois couples formés avec « Clos » n'est dans la table : il est refusé.
- [4] Un événement refusé ne modifie ni l'état, ni le total : $T_{n+1} = T_n$.
- [1] La règle est donc vraie après $n + 1$ événements :

  $$T_{n+1} = T_c$$

::::

**Conclusion.** Un bon clos reste clos, et son total, en min, ne change plus.

:::

3. **Les trois tests.** Ils vérifient la garde, le refus après clôture et l'annulation d'un bon resté ouvert.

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
    return order.state, order.total_minutes, refused


def test_guard_refuses_over_budget():
    assert replay(DAY[:4]) == ("En cours", 360, 1)


def test_closed_is_final():
    assert replay(DAY) == ("Clos", 360, 3)


def test_open_order_can_be_cancelled():
    assert replay((("annuler", 0),)) == ("Annulé", 0, 0)


TESTS = (test_guard_refuses_over_budget, test_closed_is_final,
         test_open_order_can_be_cancelled)
for test in TESTS:
    test()
print(len(TESTS), "tests réussis")
state, total, refused = replay(DAY)
print(f"État final : {state}, T = {total} min, {refused} refus")
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min et sept événements.
- **Méthode.** On cherche le couple (état, événement) dans la table, puis on teste la garde $T + d \leq B$.
- **Résultat.** Le bon finit « Clos » avec $T = 360$ min, après trois refus.
- **Interprétation.** Un refus par la garde peut passer plus tard avec une durée plus courte. Un refus après clôture est définitif.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Payer la commande » a parfois une option « Utiliser un bon de réduction ». Quelle flèche, et dans quel sens ?
2. Dans un diagramme de séquence, où regarde-t-on pour savoir quel message est envoyé en premier ?
3. Trois branches parallèles durent 4, 9 et 7 min. Quand la jonction passe-t-elle ?
4. « Porte ouverte », « ouvrir la porte », « le badge est lu » : lequel est un état, lequel une action, lequel un événement ?
5. Une machine a 5 états et 4 événements ; son diagramme a 7 flèches.
   - **Question a.** Combien de couples (état, événement) existe-t-il ?
   - **Question b.** Combien de cas doivent être refusés ?

**Solution**

1. **`«extend»`, de « Utiliser un bon de réduction » vers « Payer la commande ».** La flèche part du cas facultatif. À revoir : [Les acteurs et leurs objectifs](#regle-1-montrer-les-acteurs-et-leurs-objectifs).
2. **Le plus haut.** Le temps descend. À revoir : [Ranger les messages](#regle-2-ranger-les-messages-dans-le-temps).
3. **Après 9 min.** La plus longue branche décide. À revoir : [Enchaîner des actions](#regle-3-enchainer-des-actions-et-des-choix).
4. **Dans l'ordre : état, action, événement.** À revoir : [Quatre mots à distinguer](#quatre-mots-a-distinguer-message-action-evenement-etat).
5. **On remplit une table.** À revoir : [La vie d'un objet](#regle-4-decrire-la-vie-d-un-seul-objet) et l'exercice 6.
   - **Réponse a.** $5 \times 4 = 20$ couples.
   - **Réponse b.** $20 - 7 = 13$ refus.

## L'essentiel

- Un diagramme de comportement montre ce que fait le système au cours du temps ; UML 2.5.1 en compte sept.
- Cas d'utilisation : les acteurs et leurs objectifs. `«include»` part du cas de base, `«extend»` du cas facultatif.
- Séquence : les messages, de haut en bas. Les fragments `alt`, `opt`, `loop`, `break` ajoutent la logique.
- Activité : des actions, des décisions gardées, du parallélisme. La jonction attend la branche la plus longue :
  - $\boldsymbol{t = \max(t_1\,;\,t_2)}$
- États-transitions : la vie d'un seul objet. Une transition s'écrit `événement [garde] / effet`.
- Une transition absente veut dire « interdit » : un bon clos ne reçoit plus rien.
- Une règle vraie au départ et conservée par chaque flèche reste toujours vraie.
- Image mentale : l'affiche du film (qui, pour quoi), le dialogue (séquence), le scénario (activité), l'évolution d'un personnage (états).

# Récapitulatif / antisèche

| Ce que je veux montrer | Diagramme ou outil | Section |
|---|---|---|
| Qui utilise le système, pour quoi | cas d'utilisation : acteur, cas, frontière | Règle 1, exercice 2 |
| Les messages d'un scénario | séquence : ligne de vie, message, `alt`, `loop` | Règle 2, exercice 3 |
| Un travail partagé, avec choix | activité : action, décision, débranchement | Règle 3 |
| La durée de branches parallèles | $t = \max(t_1\,;\,t_2)$ | Règle 3, exercice 4 |
| La vie d'un objet | états-transitions : `événement [garde] / effet` | Règle 4, exercice 5 |
| Tous les cas à tester | table des états et des événements | Exercice 6 |
| Une règle toujours vraie | départ, puis chaque transition | Règle 4, exercice 7 |
| Le bon diagramme | une question, un diagramme | Règle 5, exercice 1 |

# Ressources et liens

## Sources du cours

- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : p. 177 et 178 pour la règle conservée, p. 435 à 437 pour le travail en parallèle.
- [OMG, *Unified Modeling Language* 2.5.1, la spécification (décembre 2017)](https://www.omg.org/spec/UML/2.5.1/About-UML) : référence de la notation.
- [Pascal Roques, *UML 2 par la pratique* (Eyrolles), fiche de la 8e édition](https://www.eyrolles.com/Livre/9782212125658) : démarche guidée par les cas d'utilisation.

## Vidéos et liens

- [Vidéo — Delphine Longuet : diagrammes de cas d'utilisation](https://youtu.be/GC5BdRve38A)
- [Vidéo — Delphine Longuet : diagrammes de séquence de conception](https://youtu.be/fPm5NrvmXHc)
- [Vidéo — Delphine Longuet : états et transitions](https://youtu.be/Jds1irUw2GI)
- [Mermaid : diagrammes de séquence](https://mermaid.js.org/syntax/sequenceDiagram.html)
- [Mermaid : diagrammes d'états](https://mermaid.js.org/syntax/stateDiagram.html)
- [Mermaid : organigrammes, pour les diagrammes d'activité](https://mermaid.js.org/syntax/flowchart.html)
- [Martin Fowler, *UML Distilled*, 3e édition](https://martinfowler.com/books/uml.html)
- [Refactoring.Guru : le patron État](https://refactoring.guru/fr/design-patterns/state)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
