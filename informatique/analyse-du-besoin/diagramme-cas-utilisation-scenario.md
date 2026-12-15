---
id: Timmy-INF-ABE-DCAS-001
titre: "Décrire un cas d'utilisation : scénarios, règles de gestion et tests d'acceptation"
niveau: debutant
classe: BAC+1
tags: [but-informatique, ddd, analyse-du-besoin, cas-utilisation, scenario, regles-de-gestion, exigences, tests-acceptation]
ordre: 1
resume: Un cas d'utilisation se décrit par écrit en trois parties. L'identification, puis les scénarios encadrés par les préconditions et les postconditions, enfin les exigences non fonctionnelles. Appliquée au cas « Noter une intervention » de la GMAO, cette description donne les règles de gestion, puis les tests d'acceptation écrits en Python.
---

> **Fil rouge (analyse du besoin)** · **Référentiel : Object Management Group (OMG), langage de modélisation unifié, Unified Modeling Language (UML), version 2.5.1 (2017) ; Alistair Cockburn, *Writing Effective Use Cases* (2000)** · **Vient de** : [UML 2 : les diagrammes de structure](../uml/uml2-par-la-pratique.md), [UML 2 : les diagrammes de comportement](../uml/uml-diagrammes-comportement.md) · **Sert à** : [Langage omniprésent et contextes délimités](../conception-logicielle/ddd-langage-et-contextes.md), [Les tests d'abord](../conception-logicielle/tests-d-abord.md), [Architecture hexagonale](../conception-logicielle/architecture-hexagonale.md)
>
> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Conduire », niveau 1 « Identifier les besoins métiers des clients et des utilisateurs » ; apprentissage critique « AC15.01 : Appréhender les besoins du client et de l'utilisateur » ; compétence « Réaliser », niveau 1, apprentissage critique « AC11.03 : Faire des essais et évaluer leurs résultats en regard des spécifications » ; situation d'apprentissage et d'évaluation (SAÉ) `1.01` « Implémentation d'un besoin client » (semestre 1)

# Ce que la méthode représente

## Le problème : un besoin dit à l'oral

Une petite et moyenne entreprise (PME) d'usinage fait écrire sa gestion de maintenance assistée par ordinateur (GMAO). Le chef d'atelier explique son besoin en une phrase : « Les techniciens notent leurs interventions, sans dépasser la journée prévue. »

Cette phrase laisse des questions ouvertes. Qui note ? Que se passe-t-il si la journée est dépassée ? Et si le bon de travail est déjà clos ? Le développeur qui devine les réponses écrira un logiciel que l'atelier n'a pas demandé.

Ce cours donne une méthode pour écrire le besoin avant de le coder. Chaque phrase écrite pourra ensuite être vérifiée par un test.

## Cas d'utilisation, acteur et scénario

Un **acteur** est un rôle joué par une personne ou par un autre système qui échange avec le système étudié. Le technicien est un acteur ; Alice Martin, badge `T-07`, joue ce rôle.

Un **cas d'utilisation** est un service rendu par le système à un acteur, qui lui apporte un résultat observable. Son nom est un verbe à l'infinitif suivi d'un complément : « Noter une intervention ».

Un **scénario** est une suite d'échanges entre l'acteur et le système, du déclenchement du cas jusqu'à sa fin. Un même cas a plusieurs scénarios : celui où tout se passe bien, et ceux où un obstacle survient.

Le diagramme des cas d'utilisation de la norme UML (Unified Modeling Language, langage de modélisation unifié) montre les cas et les acteurs. Il est présenté dans le cours [UML 2 : les diagrammes de comportement](../uml/uml-diagrammes-comportement.md). Il ne dit rien du déroulement : c'est le rôle de la description textuelle.

## Les trois parties d'une description textuelle

La norme UML 2.5.1 de l'OMG, publiée en décembre 2017, n'impose aucun modèle de texte. Alistair Cockburn (2000) en a fixé les rubriques : acteurs, préconditions, garanties, scénario de succès, variantes. Pascal Roques les range en trois parties.

```mermaid
flowchart TB
    D["Description textuelle<br/>du cas d'utilisation"] --> I["1. Identification<br/>nom, objectif, acteurs"]
    D --> S["2. Description des scénarios"]
    D --> N["3. Exigences<br/>non fonctionnelles"]
    S --> P["Préconditions"]
    S --> SN["Scénario nominal"]
    S --> AE["Alternatives<br/>et exceptions"]
    S --> PC["Postconditions"]
```

**Sur le schéma.**

- **Partie 1, identification.** Elle dit de quoi l'on parle : nom, objectif, acteurs, version.
- **Partie 2, scénarios.** Elle dit comment le cas se déroule, entre un état de départ et un état d'arrivée.
- **Partie 3, exigences non fonctionnelles.** Elle dit avec quelle qualité le service est rendu : délai, sécurité, ergonomie.
- **Interprétation.** Les règles de gestion, citées dans les scénarios, sont rangées à part : elles changent plus souvent que le déroulement.

## Exigence, règle de gestion et test d'acceptation

Une **exigence fonctionnelle** décrit un service que le système rend : « le système enregistre l'intervention ». Une **exigence non fonctionnelle** décrit une qualité de ce service, avec un seuil mesurable : « la réponse s'affiche en moins de 2 s ».

Une **règle de gestion** est une règle du métier que le système doit appliquer. Elle existait déjà sur le papier, avant le logiciel : « le total des interventions d'un bon ne dépasse pas son budget ».

Un **test d'acceptation** vérifie un scénario du point de vue de l'acteur. Il s'écrit en trois temps : **Étant donné** un état de départ, **Quand** l'acteur agit, **Alors** le système produit le résultat attendu.

Ce schéma vient du développement piloté par le comportement, Behaviour-Driven Development (BDD), proposé par Dan North et Chris Matts. Le langage Gherkin de l'outil Cucumber l'écrit en français avec les mots « Étant donné », « Quand », « Alors ».

# Les règles et les outils

## Règle 1 — Identifier le cas : nom, objectif, acteurs

L'identification tient dans un tableau. Le modèle ci-dessous est celui de toute la GMAO.

| Rubrique | Contenu | Exemple de la GMAO |
|---|---|---|
| Identifiant | code stable : cas d'utilisation (CU) numéro 1 | `CU-01` |
| Nom | verbe à l'infinitif et complément | Noter une intervention |
| Objectif | intention du cas, en une phrase | ajouter une réparation à un bon sans dépasser le budget |
| Acteur principal | celui qui déclenche le cas | technicien |
| Acteur secondaire | celui que le système informe ou sollicite | chef d'atelier |
| Version, date, responsable | suivi des modifications | version 1, 7 décembre 2026, équipe GMAO |

- **Acteur principal.** Il déclenche le cas et attend son résultat.
- **Acteur secondaire.** Il est sollicité ou informé par le système pendant le cas, sans le déclencher.
- **Identifiant.** Il ne change jamais, même si le nom change : les tests et les tickets s'y réfèrent.

## Règle 2 — Écrire le scénario nominal, une action par étape

Le **scénario nominal** est le scénario où tout se passe bien : aucune erreur, aucune variante. On l'écrit en étapes numérotées.

- **Une action par étape.** Un « et » qui relie deux verbes cache deux étapes ; on les sépare.
- **Un sujet par étape.** Chaque étape commence par l'acteur ou par « Le système ».
- **L'intention, pas l'interface.** On écrit « indique la durée », jamais « clique sur le bouton vert ». Les écrans relèvent des maquettes.
- **Les règles citées.** Une étape qui applique une règle de gestion (RG) la nomme entre crochets : `[RG-01]`.

Le scénario nominal de « Noter une intervention » compte huit étapes.

| N° | Acteur : technicien | Système |
|---|---|---|
| 1 | Demande à noter une intervention | |
| 2 | | Demande le numéro du bon de travail |
| 3 | Indique le bon `WO-2026-014` | |
| 4 | | Demande la durée de l'intervention |
| 5 | Indique la durée, en minutes | |
| 6 | | Vérifie que la durée respecte le budget [RG-01, RG-02] |
| 7 | | Enregistre l'intervention dans le bon |
| 8 | | Affiche le nouveau total et le reste |

L'étape 8 affiche deux nombres, mais c'est une seule action : afficher. Le programme ci-dessous relit un brouillon de trois étapes. Il est plus strict que la règle : il signale tout « et », que l'on relit ensuite à la main.

```python run
from dataclasses import dataclass

ACTORS = ("Le technicien", "Le système")
UI_WORDS = ("clique", "bouton", "écran", "menu")
JOIN_WORD = " et "


@dataclass(frozen=True)
class Step:
    number: int
    text: str

    def defects(self):
        found = []
        if not self.text.startswith(ACTORS):
            found.append("sujet absent")
        if any(word in self.text for word in UI_WORDS):
            found.append("détail d'interface")
        if JOIN_WORD in self.text:
            found.append("deux actions")
        return found


draft = (
    Step(1, "Le technicien clique sur le bouton « Noter »."),
    Step(2, "Le système enregistre et vérifie le budget."),
    Step(3, "Le système affiche le nouveau total."),
)
for step in draft:
    found = step.defects()
    print(f"Étape {step.number} :", ", ".join(found) if found else "conforme")
```

## Règle 3 — Donner à chaque alternative son départ et sa reprise

Une **alternative** est une variante prévue du scénario nominal : le cas se termine quand même par un succès. Une **exception** est un obstacle qui fait finir le cas en échec. Roques parle d'« enchaînements alternatifs » et d'« enchaînements d'erreur ».

Chaque variante s'écrit avec trois informations : l'étape où elle part, la condition qui la déclenche, et l'étape où le scénario reprend ou se termine.

- **A1, en (3).** Le numéro de bon est inconnu. Le système l'indique ; le scénario reprend en (2).
- **A2, en (6).** La durée ferait dépasser le budget [RG-01]. Le système affiche le reste disponible, puis prévient le chef d'atelier ; le scénario reprend en (4).
- **E1, en (3).** Le bon est clos [RG-03]. Le système l'indique ; le cas se termine en échec, rien n'est enregistré.

```mermaid
flowchart TB
    S3["(3) Le technicien<br/>indique le bon"] --> C1{"Bon clos ?"}
    C1 -- oui --> E1["E1 : fin en échec"]
    C1 -- non --> S5["(4) et (5)<br/>durée indiquée"]
    S5 --> C2{"T + d ≤ B ?"}
    C2 -- non --> A2["A2 : reste affiché"]
    A2 --> S5
    C2 -- oui --> S7["(7) et (8)<br/>enregistrement"]
```

**Sur le schéma.**

- **Losange « Bon clos ? ».** C'est l'exception E1 : elle sort du cas sans rien enregistrer.
- **Losange « T + d ≤ B ? ».** $T$ est le total déjà noté, $d$ la durée demandée, $B$ le budget ; c'est la règle RG-01.
- **Boucle A2.** Le scénario revient à la demande de durée : le technicien peut proposer une durée plus courte.
- **Interprétation.** Chaque branche finit soit par l'enregistrement, soit par l'échec E1 : aucun chemin ne reste sans fin. A1, plus simple, n'est pas dessiné.

## Règle 4 — Poser des préconditions et des postconditions vérifiables

Une **précondition** est un état du système exigé avant que le cas puisse commencer. Une **postcondition** est un état du système à la fin du cas.

- **Préconditions de CU-01.** Le technicien est identifié par son badge ; le bon de travail existe dans la GMAO.
- **Postcondition garantie.** Vraie à la fin de tout scénario, même en échec : le total du bon reste au plus égal au budget.
- **Postcondition de succès.** Vraie après un scénario qui réussit, nominal ou alternative : l'intervention est enregistrée, le total a augmenté de $d$.

Cockburn appelle ces deux sortes de postconditions *minimal guarantees* et *success guarantees*. Une postcondition décrit un état que l'on peut contrôler, jamais une intention : « le total vaut 360 min » se vérifie, « le technicien est satisfait » ne se vérifie pas.

```python run
BUDGET_MINUTES = 480
NOTED_MINUTES = (90, 150, 120)
REQUESTS = (180, 120)


class WorkOrder:
    """Domain object touched by the use case 'Noter une intervention'."""

    def __init__(self, order_id, budget_minutes):
        self.order_id = order_id
        self.budget_minutes = budget_minutes
        self.total_minutes = 0

    def record(self, minutes):
        if self.total_minutes + minutes > self.budget_minutes:
            return False
        self.total_minutes += minutes
        return True


def guaranteed_postcondition(order):
    return order.total_minutes <= order.budget_minutes


order = WorkOrder("WO-2026-014", BUDGET_MINUTES)
for minutes in NOTED_MINUTES:
    order.record(minutes)
for minutes in REQUESTS:
    accepted = order.record(minutes)
    print(f"Demande de {minutes} min :",
          "acceptée" if accepted else "refusée",
          f"; total {order.total_minutes} min ; garantie tenue :",
          "oui" if guaranteed_postcondition(order) else "non")
```

## Règle 5 — Ranger les règles de gestion et mesurer les exigences

Une règle de gestion a un identifiant, un énoncé sans ambiguïté et l'étape qui l'applique. Elle se teste seule.

| Identifiant | Règle de gestion | Étape |
|---|---|---|
| RG-01 | le total plus la durée demandée ne dépasse pas le budget : $T + d \leq B$ | (6) |
| RG-02 | une durée est un nombre entier de minutes, strictement positif | (6) |
| RG-03 | un bon clos n'accepte plus aucune intervention | (3) |

Une exigence non fonctionnelle (ENF) sans seuil n'est pas vérifiable. « L'application est rapide » ne se teste pas ; « la réponse s'affiche en moins de 2 s » se teste.

| Identifiant | Catégorie | Exigence mesurable |
|---|---|---|
| ENF-01 | performance | chaque réponse s'affiche en moins de 2 s sur la tablette de l'atelier |
| ENF-02 | sécurité | seul un technicien identifié par son badge peut noter une intervention |
| ENF-03 | ergonomie | chaque zone à toucher mesure au moins 10 mm de côté, pour une saisie avec des gants |

```python run
RESPONSE_LIMIT_S = 2.0
MEASURED_TIMES_S = (0.8, 1.2, 1.9)


def rg_02_valid_duration(minutes):
    """RG-02: a duration is a whole, strictly positive number of minutes."""
    return isinstance(minutes, int) and minutes > 0


def enf_01_met(times):
    """ENF-01: every response is displayed in less than 2 s."""
    return all(time < RESPONSE_LIMIT_S for time in times)


for value in (90, 0, -30):
    print(f"RG-02 pour {value} min :",
          "valide" if rg_02_valid_duration(value) else "refusée")
slowest = str(max(MEASURED_TIMES_S)).replace(".", ",")
print(f"ENF-01 : réponse la plus lente {slowest} s ;",
      "respectée" if enf_01_met(MEASURED_TIMES_S) else "non respectée")
```

## Règle 6 — Écrire un test d'acceptation par scénario

Chaque scénario (le nominal, chaque alternative, chaque exception) devient au moins un test d'acceptation. Un scénario sans test n'est vérifié par personne.

```text
Scénario : refus d'une intervention qui dépasse le budget [A2, RG-01]
  Étant donné le bon WO-2026-014 ouvert, budget 480 min, 360 min notées
  Quand le technicien note une intervention de 180 min
  Alors le système refuse l'intervention
  Et le total du bon reste 360 min
```

En Python, le test garde les trois temps, marqués par des commentaires `# Given`, `# When`, `# Then`. Il appelle le domaine directement, sans interface ni base de données.

```python run
BUDGET_MINUTES = 480
NOTED_MINUTES = (90, 150, 120)
OVER_BUDGET_REQUEST = 180
EXPECTED_TOTAL = 360


class BudgetExceededError(Exception):
    """RG-01: the intervention would exceed the work order budget."""


class WorkOrder:
    def __init__(self, budget_minutes):
        self.budget_minutes = budget_minutes
        self.total_minutes = 0

    def record(self, minutes):
        if self.total_minutes + minutes > self.budget_minutes:
            raise BudgetExceededError(f"{minutes} min")
        self.total_minutes += minutes


def test_over_budget_intervention_is_refused():
    # Given: WO-2026-014 is open, 480 min budget, 360 min recorded
    order = WorkOrder(BUDGET_MINUTES)
    for minutes in NOTED_MINUTES:
        order.record(minutes)
    # When: the technician records 180 min
    try:
        order.record(OVER_BUDGET_REQUEST)
    except BudgetExceededError:
        refused = True
    else:
        refused = False
    # Then: refused, and the total stays at 360 min
    assert refused
    assert order.total_minutes == EXPECTED_TOTAL


test_over_budget_intervention_is_refused()
print("Test d'acceptation A2 réussi : 180 min refusées, total 360 min")
```

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Besoin dit à l'oral<br/>par le chef d'atelier"] --> U["Cas d'utilisation<br/>CU-01 décrit par écrit"]
    U --> R["Règles de gestion<br/>RG-01 à RG-03"]
    U --> T["Tests d'acceptation<br/>un par scénario"]
    R --> D["Domaine DDD<br/>WorkOrder et Duration"]
    T --> S["Service d'application<br/>RecordIntervention"]
```

Les mots de la description, bon de travail, intervention, budget, deviennent le langage omniprésent du [cours sur le langage et les contextes](../conception-logicielle/ddd-langage-et-contextes.md). Le code les reprend en anglais : `WorkOrder`, `Intervention`, `Duration`.

Les règles de gestion deviennent des invariants de l'agrégat `WorkOrder` : voir [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md). Le cas CU-01 lui-même devient le service d'application `RecordIntervention` de l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md).

Les tests d'acceptation s'écrivent avant le code, comme dans [Les tests d'abord](../conception-logicielle/tests-d-abord.md). En équipe [Scrum](../../management-de-projet/fil-2-agilite/scrum.md), ils servent de critères d'acceptation des éléments du carnet de produit.

# Exemple travaillé

Le chef d'atelier relit la description de CU-01 avec l'équipe. Il la teste sur la journée du 7 décembre 2026, pour le bon `WO-2026-014` de la presse `PRESSE-03`.

**Étape 1 — Vérifier les préconditions.** Alice Martin s'identifie avec le badge `T-07` ; le bon existe et il est ouvert. Le cas peut commencer.

**Étape 2 — Dérouler le nominal trois fois.** Les interventions de 90, 150 puis 120 min suivent les étapes (1) à (8). Chacune respecte RG-01 :

$$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \leq 480$$

**Étape 3 — Dérouler l'alternative A2.** Un technicien demande 180 min. À l'étape (6), le système calcule :

$$T + d_4 = 360 + 180 = 540 > 480$$

Il affiche le reste, $B - T = 480 - 360 = 120$ min, et le scénario reprend en (4).

**Étape 4 — Reprendre en (4).** Le technicien indique 120 min. Cette fois, $360 + 120 = 480 \leq 480$ : l'intervention est enregistrée, le budget est atteint.

**Étape 5 — Dérouler l'exception E1.** Le chef d'atelier clôt le bon. Une demande de 30 min arrive ensuite : à l'étape (3), le système signale que le bon est clos, et le cas finit en échec.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$, $d_4 = 180$ min, puis 120 min, puis 30 min après clôture.
- **Méthode.** On applique RG-01 à chaque demande, après RG-03 :

  $$T + d_4 = 360 + 180 = 540 > 480$$

- **Résultat.** Total final $T = 360 + 120 = 480$ min ; trois scénarios ont été parcourus : nominal, A2, E1.
- **Interprétation.** La postcondition garantie $T \leq B$ a tenu après chaque demande, même refusée.

# Pièges classiques

> **Piège classique** : décrire l'interface au lieu de l'intention. « Le technicien clique sur le bouton vert » lie la description à un écran.
>
> Quand l'atelier passe d'un ordinateur à une tablette, toute la description est à réécrire.
>
> Moyen de détection : aucun mot d'interface (bouton, écran, menu, clic) dans le scénario ; ces détails vont dans les maquettes.

> **Piège n°2** : écrire une alternative sans point de reprise. « Si la durée dépasse le budget, un message s'affiche. » Et ensuite ?
>
> Le développeur choisit seul : retour au menu, nouvelle saisie, ou enregistrement malgré tout. Trois équipes feront trois logiciels différents.
>
> Moyen de détection : chaque alternative cite son étape de départ et son étape de reprise ; chaque exception dit l'état final.

> **Piège n°3** : écrire une postcondition qui répète l'objectif. « L'intervention est notée » n'apprend rien de plus que le nom du cas.
>
> Personne ne sait ce qu'il faut vérifier, ni ce qui reste vrai après un échec.
>
> Moyen de détection : chaque postcondition décrit un état contrôlable du système, avec une valeur : « le total du bon vaut 360 min ».

# Exercices corrigés

Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Relire un scénario mal rédigé

Un stagiaire a écrit le scénario nominal du cas « Clore un bon de travail ». L'acteur principal est le chef d'atelier ; la règle RG-05 dit que seul un bon ouvert peut être clos.

1. Le chef d'atelier clique sur le bouton rouge « Clôturer ».
2. Le système vérifie que le bon est ouvert et le clôt.
3. Le bon est clos.

Relevez les défauts selon la règle 2, puis réécrivez le scénario.

**Solution.**

L'étape 1 décrit l'interface : « clique sur le bouton rouge ». L'étape 2 contient deux actions reliées par « et » : vérifier, puis clore. L'étape 3 n'a pas de sujet actif : c'est une postcondition, pas une étape. Enfin, l'étape 2 applique RG-05 sans la citer.

Le scénario corrigé compte quatre étapes :

1. Le chef d'atelier demande la clôture du bon `WO-2026-014`.
2. Le système vérifie que le bon est ouvert [RG-05].
3. Le système clôt le bon.
4. Le système informe le magasin, acteur secondaire, de la clôture.

La phrase « le bon est clos » devient la postcondition de succès. L'étape 4 deviendra, en deuxième année, l'événement de domaine `WorkOrderClosed` du cours [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md).

::: demonstration

**Données.** Trois étapes ; les quatre critères de la règle 2 : une action, un sujet, l'intention, les règles citées.

**On cherche.** La liste des défauts, puis un scénario sans défaut.

**Raisonnement.** Démonstration directe : on applique chaque critère de la règle 2 à chaque étape, puis on corrige chaque défaut trouvé.

**Étape 1, les critères appliqués.** On relit les étapes une à une.

:::: calcul Défauts de la version du stagiaire
- [3] Étape 1 : les mots « clique » et « bouton » décrivent l'écran, donc le critère « l'intention » n'est pas respecté.
- [3] Étape 2 : deux verbes, « vérifie » et « clôt », reliés par « et », donc deux actions en une étape.
- [3] Étape 3 : le sujet est « le bon », ni l'acteur ni le système, donc le critère « un sujet » n'est pas respecté.
- [4] Les règles citées : l'étape 2 applique RG-05 sans la nommer, ce qui fait un quatrième défaut.
- [1] Résultat : 4 défauts, un au moins par étape.

::::

**Étape 2, la correction.** On remplace le clic par l'intention ; on sépare la vérification et la clôture ; on déplace l'étape 3 dans les postconditions ; on cite RG-05. L'étape 2 devient deux étapes, l'étape 3 disparaît, et l'information du magasin s'ajoute : $3 + 1 - 1 + 1 = 4$ étapes.

**Conclusion.** La version du stagiaire a 4 défauts ; le scénario corrigé compte 4 étapes conformes.

:::

```python run
SUBJECTS = ("Le chef d'atelier", "Le système")
UI_WORDS = ("clique", "bouton", "écran")
RULE_TAG = "[RG-"
CHECK_VERB = "vérifie"


def defects(step):
    found = []
    if not step.startswith(SUBJECTS):
        found.append("sujet")
    if any(word in step for word in UI_WORDS):
        found.append("interface")
    if " et " in step:
        found.append("deux actions")
    if CHECK_VERB in step and RULE_TAG not in step:
        found.append("règle non citée")
    return found


draft = ("Le chef d'atelier clique sur le bouton rouge « Clôturer ».",
         "Le système vérifie que le bon est ouvert et le clôt.",
         "Le bon est clos.")
fixed = ("Le chef d'atelier demande la clôture du bon WO-2026-014.",
         "Le système vérifie que le bon est ouvert [RG-05].",
         "Le système clôt le bon.",
         "Le système informe le magasin de la clôture.")
for label, steps in (("Version du stagiaire", draft),
                     ("Version corrigée", fixed)):
    count = sum(len(defects(step)) for step in steps)
    print(f"{label} : {len(steps)} étapes, {count} défaut(s)")
```

## Exercice 2 — Trier les phrases du chef d'atelier

Le chef d'atelier a dicté cinq phrases pour le cas « Sortir une pièce détachée » du magasin.

1. « Le magasinier enregistre la sortie d'une pièce pour un bon de travail. »
2. « On ne sort pas plus de pièces qu'il n'y en a en stock. »
3. « L'écran doit être rapide. »
4. « Seul un magasinier identifié peut sortir une pièce. »
5. « Le système affiche le stock restant après la sortie. »

Classez chaque phrase : exigence fonctionnelle, règle de gestion ou exigence non fonctionnelle. Rendez mesurable celle qui ne l'est pas. Appliquez la règle de stock à une sortie de 5 joints, quand 12 sont en stock.

**Solution.**

Les phrases 1 et 5 sont des exigences fonctionnelles : des services que le système rend. La phrase 2 est une règle de gestion, déjà vraie sur le papier : RG-04, $q \leq S$, avec $q$ la quantité sortie et $S$ le stock.

Les phrases 3 et 4 sont des exigences non fonctionnelles. La phrase 4 est mesurable : on teste qu'un magasinier non identifié est refusé. La phrase 3 ne l'est pas ; elle devient « le stock restant s'affiche en moins de 2 s ».

Pour 5 joints sur 12, la règle est respectée : $5 \leq 12$. Le stock restant vaut $12 - 5 = 7$ joints.

::: demonstration

**Données.** Cinq phrases ; stock $S = 12$ joints ; quantité demandée $q = 5$ joints.

**On cherche.** La catégorie de chaque phrase, une version mesurable de la phrase 3, puis le stock restant.

**Raisonnement.** Démonstration directe : on applique les définitions du cours à chaque phrase, puis la règle RG-04 aux nombres de l'énoncé.

**Étape 1, les définitions appliquées.** Une exigence fonctionnelle dit **ce que** fait le système ; une exigence non fonctionnelle dit **avec quelle qualité** ; une règle de gestion vaut même sans logiciel.

Les phrases 1 et 5 disent ce que fait le système ; les phrases 3 et 4, avec quelle qualité ; la phrase 2 vaudrait aussi sur un carnet papier.

**Étape 2, la règle de stock.** On applique RG-04, puis on calcule le reste.

:::: calcul Sortie de 5 joints
- [3] La règle RG-04 s'écrit $q \leq S$ : on compare la quantité demandée au stock.
- [4] Application numérique : $q = 5$ et $S = 12$, et $5 \leq 12$, donc la sortie est autorisée.
- [3] Le stock restant est la différence entre le stock et la quantité sortie :

  $$S' = S - q$$

- [4] On remplace par les valeurs de l'énoncé : $S' = 12 - 5 = 7$.
- [1] Résultat : $S' = 7$ joints.

::::

**Conclusion.** Phrases 1 et 5 : exigences fonctionnelles ; phrase 2 : règle de gestion RG-04 ; phrases 3 et 4 : exigences non fonctionnelles, la phrase 3 devenant « en moins de 2 s ». Après la sortie, il reste 7 joints.

:::

```python run
STOCK_JOINTS = 12
REQUESTED_JOINTS = 5
CATEGORIES = {
    1: "exigence fonctionnelle",
    2: "règle de gestion RG-04",
    3: "exigence non fonctionnelle (moins de 2 s)",
    4: "exigence non fonctionnelle (sécurité)",
    5: "exigence fonctionnelle",
}


def rg_04_allows(quantity, stock):
    """RG-04: never take out more spare parts than the stock holds."""
    return quantity <= stock


for number, category in CATEGORIES.items():
    print(f"Phrase {number} : {category}")
if rg_04_allows(REQUESTED_JOINTS, STOCK_JOINTS):
    remaining = STOCK_JOINTS - REQUESTED_JOINTS
    print(f"Sortie de {REQUESTED_JOINTS} joints autorisée ;",
          f"stock restant : {remaining} joints")
```

## Exercice 3 — Un test par scénario (exercice pivot : des scénarios aux tests d'acceptation)

Le bon `WO-2026-014` a un budget $B = 480$ min et un total $T = 360$ min. Trois demandes arrivent pour le cas CU-01 :

- une demande de 180 min, bon ouvert ;
- une demande de 120 min, bon ouvert ;
- une demande de 30 min, après la clôture du bon.

1. Dites quel scénario suit chaque demande : nominal, A2 ou E1.
2. Démontrez que ces trois scénarios couvrent toutes les demandes possibles, et que la postcondition garantie $T \leq B$ tient dans chacun.
3. Écrivez les trois tests d'acceptation en Python.

**Solution.**

La demande de 180 min suit A2 : $360 + 180 = 540 > 480$, elle est refusée. Celle de 120 min suit le nominal : $360 + 120 = 480 \leq 480$, le total passe à 480 min. Celle de 30 min suit E1 : le bon est clos.

Toute demande tombe dans l'un des trois cas. Le bon est clos ; ou il est ouvert et la durée tient dans le budget ; ou il est ouvert et elle n'y tient pas. Dans chacun, le total reste au plus égal à 480 min.

Les trois tests d'acceptation suivent le schéma Étant donné, Quand, Alors.

::: demonstration

**Données.** $B = 480$ min ; $T = 360$ min ; demandes $d = 180$, $d = 120$ puis $d = 30$ min, la dernière sur un bon clos.

**On cherche.** Le scénario de chaque demande ; une preuve que $T \leq B$ après toute demande.

**Raisonnement.** Raisonnement par disjonction de cas : le bon est clos, ou il est ouvert avec $T + d \leq B$, ou il est ouvert avec $T + d > B$ ; ces trois cas couvrent toutes les possibilités.

**Étape 1, les trois cas couvrent tout.** Le bon est soit clos, soit ouvert. S'il est ouvert, on a soit $T + d \leq B$, soit $T + d > B$. Il n'existe pas d'autre situation.

**Étape 2, la garantie dans chaque cas.** On suppose $T \leq B$ avant la demande, puis on regarde le total $T'$ après la demande.

:::: calcul Total après la demande, cas par cas
- [3] Cas 1, bon clos (E1) : RG-03 interdit tout ajout, donc $T' = T$.
- [4] Or $T \leq B$ avant la demande, donc $T' \leq B$.
- [3] Cas 2, bon ouvert et $T + d \leq B$ (nominal) : l'intervention est enregistrée, donc $T' = T + d$, et $T + d \leq B$ par la condition du cas.
- [4] Application numérique pour $d = 120$ min : $T' = 360 + 120 = 480$, et $480 \leq 480$.
- [3] Cas 3, bon ouvert et $T + d > B$ (A2) : RG-01 refuse l'ajout, donc $T' = T$.
- [4] Application numérique pour $d = 180$ min : $T + d = 360 + 180 = 540 > 480$, donc $T' = 360 \leq 480$.
- [1] Résultat : dans les trois cas, $T' \leq B$.

::::

**Étape 3, un test par cas.** Chaque cas est un scénario de la description : un test d'acceptation par cas les vérifie tous les trois.

**Conclusion.** 180 min suit A2 (total 360 min), 120 min suit le nominal (total 480 min), 30 min suit E1 (rien n'est enregistré). La postcondition garantie $T \leq 480$ min tient dans les trois scénarios.

:::

```python run
BUDGET_MINUTES = 480
CURRENT_TOTAL = 360
OVER_BUDGET_REQUEST = 180
FITTING_REQUEST = 120
LATE_REQUEST = 30


class BudgetExceededError(Exception):
    """RG-01: total plus duration would exceed the budget."""


class WorkOrderClosedError(Exception):
    """RG-03: a closed work order accepts no intervention."""


class WorkOrder:
    def __init__(self, budget_minutes, total_minutes):
        self.budget_minutes = budget_minutes
        self.total_minutes = total_minutes
        self.closed = False

    def record(self, minutes):
        if self.closed:
            raise WorkOrderClosedError("bon clos")
        if self.total_minutes + minutes > self.budget_minutes:
            raise BudgetExceededError(f"{minutes} min")
        self.total_minutes += minutes


def given_open_order():
    return WorkOrder(BUDGET_MINUTES, CURRENT_TOTAL)


def refused(order, minutes, error_type):
    try:
        order.record(minutes)
    except error_type:
        return True
    return False


def test_nominal_fitting_request_is_recorded():
    order = given_open_order()
    order.record(FITTING_REQUEST)
    assert order.total_minutes == BUDGET_MINUTES


def test_a2_over_budget_request_is_refused():
    order = given_open_order()
    assert refused(order, OVER_BUDGET_REQUEST, BudgetExceededError)
    assert order.total_minutes == CURRENT_TOTAL


def test_e1_closed_order_refuses_any_request():
    order = given_open_order()
    order.closed = True
    assert refused(order, LATE_REQUEST, WorkOrderClosedError)
    assert order.total_minutes <= BUDGET_MINUTES


TESTS = (test_nominal_fitting_request_is_recorded,
         test_a2_over_budget_request_is_refused,
         test_e1_closed_order_refuses_any_request)
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis : nominal, A2 et E1")
print(f"Nominal {FITTING_REQUEST} min : total {BUDGET_MINUTES} min")
print(f"A2 {OVER_BUDGET_REQUEST} min : total {CURRENT_TOTAL} min")
print(f"E1 {LATE_REQUEST} min : rien n'est enregistré")
```

# Ce qu'il faut retenir

- Un cas d'utilisation est un service rendu à un acteur ; son nom est un verbe à l'infinitif : « Noter une intervention ».

- Sa description textuelle a trois parties : identification, scénarios, exigences non fonctionnelles.

- Le scénario nominal est numéroté, une action par étape, sans détail d'interface ; il cite les règles de gestion qu'il applique.

- Chaque alternative a une étape de départ et une étape de reprise ; chaque exception a un état final.

- La postcondition garantie reste vraie même en échec :

  - $\boldsymbol{T \leq B}$, ici $\boldsymbol{360 \leq 480}$ min

- Une exigence non fonctionnelle a un seuil mesurable : « en moins de 2 s ».

- Chaque scénario devient au moins un test d'acceptation : Étant donné, Quand, Alors.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Nommer et situer le cas | identification : identifiant, nom à l'infinitif, acteurs | Règle 1 |
| Décrire le déroulement normal | scénario nominal numéroté, une action par étape | Règle 2 |
| Prévoir les variantes et les échecs | alternatives et exceptions, départ et reprise | Règle 3 |
| Dire l'état avant et après | préconditions, postconditions garantie et de succès | Règle 4 |
| Isoler la logique du métier | règles de gestion RG-01, RG-02… | Règle 5 |
| Rendre une qualité vérifiable | exigence non fonctionnelle avec seuil | Règle 5 |
| Vérifier un scénario | test d'acceptation Étant donné, Quand, Alors | Règle 6 |
| Relire un scénario | critères de la règle 2, étape par étape | Exercice 1 |
| Prouver que les tests couvrent tout | disjonction de cas sur les scénarios | Exercice 3 |

# Ressources et liens

- [OMG, *Unified Modeling Language 2.5.1* (décembre 2017), chapitre 18 « Use Cases »](https://www.omg.org/spec/UML/2.5.1)
- [Alistair Cockburn, *Writing Effective Use Cases* (Addison-Wesley, 2000)](https://www.informit.com/store/writing-effective-use-cases-9780201702255)
- [Pascal Roques, *`UML 2.5` par la pratique*, 8e édition (Eyrolles)](https://www.eyrolles.com/Livre/9782212125658)
- [Cucumber, référence du langage Gherkin (Étant donné, Quand, Alors)](https://cucumber.io/docs/gherkin/reference/)
- [Martin Fowler, *Given When Then*](https://martinfowler.com/bliki/GivenWhenThen.html)
- [Documentation Python : l'instruction `assert`](https://docs.python.org/fr/3/reference/simple_stmts.html#the-assert-statement)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)
