---
id: Timmy-INF-ABE-DCAS-001
titre: "Décrire un cas d'utilisation : scénarios, règles de gestion et tests d'acceptation"
niveau: debutant
classe: BAC+1
filiere: [BUT]
tags: [but-informatique, ddd, analyse-du-besoin, cas-utilisation, scenario, regles-de-gestion, exigences, tests-acceptation]
metiers: [Automatisme, Développement avec l'IA]
ordre: 1
resume: « Les techniciens notent leurs interventions, sans dépasser la journée prévue. » Cette phrase semble claire ; dix questions restent pourtant sans réponse. Ce cours apprend à écrire un besoin étape par étape, à prévoir ce qui peut mal tourner, puis à transformer chaque situation en un test que l'ordinateur vérifie tout seul.
---

> **Fil rouge Analyse du besoin** · **Vient de** : [les diagrammes de structure](../uml/uml2-par-la-pratique.md), [les diagrammes de comportement](../uml/uml-diagrammes-comportement.md) · **Sert à** : [langage omniprésent et contextes délimités](../conception-logicielle/ddd-langage-et-contextes.md), [les tests d'abord](../conception-logicielle/tests-d-abord.md), [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Conduire », niveau 1 « Identifier les besoins métiers des clients et des utilisateurs » ; apprentissage critique « AC15.01 : Appréhender les besoins du client et de l'utilisateur » ; compétence « Réaliser », niveau 1, apprentissage critique « AC11.03 : Faire des essais et évaluer leurs résultats en regard des spécifications » ; situation d'apprentissage et d'évaluation (SAÉ) `1.01` « Implémentation d'un besoin client » (semestre 1)

**À la fin de ce cours, vous saurez :**

- nommer un cas d'utilisation et reconnaître ses acteurs (exercice 1) ;
- relire et corriger un scénario, puis écrire ses variantes (exercices 2 et 4) ;
- trier exigences et règles de gestion, et mesurer une exigence (exercices 3 et 5) ;
- choisir les valeurs de test aux limites (exercice 6) ;
- écrire un test d'acceptation par scénario et prouver que tout est couvert (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : un besoin dit à l'oral

Une petite et moyenne entreprise (PME) d'usinage fait écrire sa gestion de maintenance assistée par ordinateur (GMAO). Le chef d'atelier explique son besoin en une phrase : « Les techniciens notent leurs interventions, sans dépasser la journée prévue. »

Cette phrase laisse des questions ouvertes. Qui note ? Que se passe-t-il si la journée est dépassée ? Et si le bon de travail est déjà clos ? Le développeur qui devine les réponses écrira un logiciel que l'atelier n'a pas demandé.

Ce cours donne une méthode pour écrire le besoin avant de le coder. Chaque phrase écrite pourra ensuite être vérifiée par un test.

::: facile
On commande une pizza : quelle taille, quels ingrédients, à quelle heure ?
Pour un logiciel, c'est pareil.
On écrit les réponses avant de commencer.
:::

## Cas d'utilisation, acteur et scénario

Un **acteur** est un rôle joué par une personne ou par un autre système qui échange avec le système étudié. Le technicien est un acteur ; Alice Martin, badge `T-07`, joue ce rôle.

Un **cas d'utilisation** est un service rendu par le système à un acteur, qui lui apporte un résultat observable. Son nom est un verbe à l'infinitif suivi d'un complément : « Noter une intervention ».

Un **scénario** est une suite d'échanges entre l'acteur et le système, du déclenchement du cas jusqu'à sa fin. Un même cas a plusieurs scénarios : celui où tout se passe bien, et ceux où un obstacle survient.

Le diagramme des cas d'utilisation de la norme UML (Unified Modeling Language, langage de modélisation unifié) montre les cas et les acteurs. Il est présenté dans le cours [UML 2 : les diagrammes de comportement](../uml/uml-diagrammes-comportement.md). Il ne dit rien du déroulement : c'est le rôle de la description textuelle.

::: facile
Un **acteur** se sert du système.
Un **cas d'utilisation** est ce qu'il veut obtenir.
Un **scénario** raconte comment cela se passe.
:::

## Les trois parties d'une description textuelle

La norme UML 2.5.1 de l'OMG (Object Management Group), publiée en décembre 2017, n'impose aucun modèle de texte. Alistair Cockburn (2000) en a fixé les rubriques : acteurs, préconditions, garanties, scénario de succès, variantes. Pascal Roques les range en trois parties.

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

::: facile
Partie 1 : de quoi parle-t-on ?
Partie 2 : que se passe-t-il, étape par étape ?
Partie 3 : avec quelle qualité ?
:::

## Exigence, règle de gestion et test d'acceptation

Une **exigence fonctionnelle** décrit un service que le système rend : « le système enregistre l'intervention ». Une **exigence non fonctionnelle** décrit une qualité de ce service, avec un seuil mesurable : « la réponse s'affiche en moins de 2 s ».

Une **règle de gestion** est une règle du métier que le système doit appliquer. Elle existait déjà sur le papier, avant le logiciel : « le total des interventions d'un bon ne dépasse pas son budget ».

Un **test d'acceptation** vérifie un scénario du point de vue de l'acteur. Il s'écrit en trois temps : **Étant donné** un état de départ, **Quand** l'acteur agit, **Alors** le système produit le résultat attendu.

Ce schéma vient du développement piloté par le comportement, Behaviour-Driven Development (BDD), proposé par Dan North et Chris Matts. Le langage Gherkin de l'outil Cucumber l'écrit en français avec les mots « Étant donné », « Quand », « Alors ».

> **À retenir** : une exigence dit ce que fait le système, ou avec quelle qualité. Une règle de gestion existait avant lui. Un test d'acceptation vérifie un scénario.

::: facile
Règle du métier : un billet se vend 1 seule fois.
Exigence : le site affiche les places libres.
Test : je choisis une place prise, le site refuse.
:::

# Les règles et les outils

## Règle 1 : identifier le cas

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

::: facile
Le nom du cas commence par un verbe : noter, payer, réserver.
1 personne le déclenche : c'est l'acteur principal.
:::

## Règle 2 : écrire le scénario nominal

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

::: facile
On raconte d'abord quand tout va bien.
1 étape, 1 action.
On écrit ce que la personne veut.
Le nom du bouton viendra plus tard.
:::

## Règle 3 : donner à chaque variante son départ et sa reprise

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

La même description se lit comme une ligne de métro. Les stations sont les huit étapes.

![Ligne de huit étapes : A1 part de l'étape 3 et reprend en 2, A2 part de l'étape 6 et reprend en 4, E1 part de l'étape 3 et finit en échec](img/abe-trajet.svg)

**Sur le schéma.**

- **Ligne bleue.** Le scénario nominal, de l'étape 1 à l'étape 8.
- **Arcs orange.** Les alternatives : elles quittent la ligne, puis y reviennent.
- **Trait rouge.** L'exception : elle quitte la ligne et ne revient pas.
- **Interprétation.** Une variante sans arrivée se voit tout de suite : c'est une ligne sans terminus.

::: facile
Que faire si le numéro est faux ? On redemande.
Que faire si la fiche est fermée ? On arrête.
Chaque « si » a sa réponse écrite.
:::

## Règle 4 : poser des conditions vérifiables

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

Une spécification est donc un contrat : si la précondition est vraie au départ, la postcondition doit être vraie à la fin ([MIT (Massachusetts Institute of Technology), *Specifications*, 2022](https://web.mit.edu/6.031/www/sp22/classes/06-specifications/)).

::: facile
Avant de partir : j'ai mon billet. C'est la précondition.
À l'arrivée : je suis dans la bonne ville. C'est la postcondition.
:::

## Règle 5 : ranger les règles et mesurer les exigences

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

::: facile
« Rapide » est un avis.
« En moins de 2 secondes » se mesure.
On donne un numéro à chaque règle pour la retrouver.
:::

## Règle 6 : écrire un test par scénario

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

**Combien de tests ?** On ne peut pas essayer toutes les durées. On découpe les demandes en familles : à l'intérieur d'une famille, le système répond de la même façon. Un découpage est complet si chaque demande tombe dans exactement une famille ; on l'appelle une **partition**.

Pour un bon ouvert, de total $T$ et de budget $B$, la dernière durée acceptée est :

$$d_{\max} = B - T$$

![Axe des durées demandées pour un reste de 120 min : durées refusées jusqu'à 0, acceptées de 1 à 120, refusées à partir de 121 ; cinq valeurs de test aux limites](img/abe-partition.svg)

**Sur le graphe.**

- **Zones.** Trois familles : durée invalide, durée acceptée, durée trop longue.
- **Points.** Les valeurs à tester : de part et d'autre de chaque limite.
- **Interprétation.** Les erreurs de programmation se cachent aux limites, là où la réponse change.

::: demonstration Les familles couvrent toutes les demandes

**Données.** Un bon ouvert, de total $T$ et de budget $B$, avec $T \leq B$. Une durée demandée $d$, en minutes entières. RG-02 exige $d \geq 1$ et RG-01 exige $T + d \leq B$.

**On cherche.** Une preuve que toute demande tombe dans une famille et une seule, et la dernière durée acceptée.

**Raisonnement.** Raisonnement par disjonction de cas : on range $d$ selon sa valeur.

:::: calcul Trois familles sans trou ni recouvrement
- [3] On isole $d$ dans RG-01, en retirant $T$ aux deux membres :

  $$d \leq B - T$$

- [4] La demande est donc acceptée si $1 \leq d \leq B - T$.
- [4] Elle est refusée par RG-02 si $d \leq 0$, et par RG-01 si $d \geq B - T + 1$.
- [4] Un entier est soit au plus égal à 0, soit compris entre 1 et $B - T$, soit au moins égal à $B - T + 1$. Il n'y a ni trou, ni valeur commune.
- [1] La dernière durée acceptée est la borne haute de la deuxième famille :

  $$d_{\max} = B - T$$

::::

**Conclusion.** Trois familles couvrent toutes les demandes d'un bon ouvert ; la limite est $B - T$, en min.

**Source.** [*Testing*, cours *Software Construction*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/03-testing/), partie « Choosing test cases by partitioning » : des familles disjointes qui couvrent toutes les entrées. La preuve est appliquée ici au budget.

:::

::: facile
On range les demandes en familles.
On teste 1 demande par famille.
On teste aussi juste avant et juste après chaque limite.
:::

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

**Étape 1, vérifier les préconditions.** Alice Martin s'identifie avec le badge `T-07` ; le bon existe et il est ouvert. Le cas peut commencer.

**Étape 2, dérouler le nominal trois fois.** Les interventions de 90, 150 puis 120 min suivent les étapes (1) à (8). Chacune respecte RG-01 :

$$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360 \leq 480$$

**Étape 3, dérouler l'alternative A2.** Un technicien demande 180 min. À l'étape (6), le système calcule :

$$T + d_4 = 360 + 180 = 540 > 480$$

Il affiche le reste, $B - T = 480 - 360 = 120$ min, et le scénario reprend en (4).

**Étape 4, reprendre en (4).** Le technicien indique 120 min. Cette fois, $360 + 120 = 480 \leq 480$ : l'intervention est enregistrée, le budget est atteint.

**Étape 5, dérouler l'exception E1.** Le chef d'atelier clôt le bon. Une demande de 30 min arrive ensuite : à l'étape (3), le système signale que le bon est clos, et le cas finit en échec.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; demandes $d_1 = 90$, $d_2 = 150$, $d_3 = 120$, $d_4 = 180$ min, puis 120 min, puis 30 min après clôture.
- **Méthode.** On applique RG-01 à chaque demande, après RG-03 :

  $$T + d_4 = 360 + 180 = 540 > 480$$

- **Résultat.** Total final $T = 360 + 120 = 480$ min ; trois scénarios ont été parcourus : nominal, A2, E1.
- **Interprétation.** La postcondition garantie $T \leq B$ a tenu après chaque demande, même refusée.

# Pièges classiques

> **Piège classique** : décrire l'écran au lieu de l'intention. **Copie fautive :** « Le technicien clique sur le bouton vert. » **Diagnostic :** le jour où l'atelier passe à la tablette, toute la description est à réécrire. **Correction :** « Le technicien demande à noter une intervention. » Les boutons vont dans les maquettes.

> **Piège n°2** : écrire une alternative sans point de reprise. **Copie fautive :** « Si la durée dépasse le budget, un message s'affiche. » **Diagnostic :** chaque développeur choisit une suite différente. **Correction :** « A2, en (6) : le système affiche le reste ; le scénario reprend en (4). »

> **Piège n°3** : écrire une postcondition qui répète l'objectif. **Copie fautive :** « L'intervention est notée. » **Diagnostic :** personne ne sait quoi vérifier, ni ce qui reste vrai après un échec. **Correction :** on décrit un état contrôlable : « le total du bon vaut 360 min ».

> **Piège n°4** : oublier la valeur limite. **Copie fautive :** « tests avec 60 min et 300 min, pour un reste de 120 min. » **Diagnostic :** un programme qui refuse par erreur 120 min réussit les deux tests. **Correction :** on teste 120 et 121 min, de part et d'autre de la limite (exercice 6).

> **Piège n°5** : prendre une personne pour un acteur. **Copie fautive :** « Acteur principal : Alice Martin. » **Diagnostic :** le cas serait à réécrire à chaque embauche. **Correction :** l'acteur est un rôle, « technicien » ; Alice le joue aujourd'hui.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Nommer le cas et ses acteurs

**Difficulté : 1/5**

**Énoncé.** Une médiathèque écrit : « Nadia, abonnée, réserve un livre en ligne. Quand le livre est prêt, le bibliothécaire reçoit un message. »

1. Quel est l'acteur principal ? Quel est l'acteur secondaire ?
2. Donnez un nom au cas d'utilisation.
3. Parmi ces trois noms, lesquels sont mal choisis : « Réservation », « Cliquer sur Réserver », « Réserver un livre » ?

**Solution**

1. **Les acteurs.** L'acteur principal est l'**abonné** : il déclenche le cas. Nadia est une personne qui joue ce rôle. L'acteur secondaire est le bibliothécaire : le système l'informe.
2. **Le nom.** « Réserver un livre » : un verbe à l'infinitif et un complément.
3. **Les deux mauvais noms.** « Réservation » n'a pas de verbe : on ne sait pas qui veut quoi. « Cliquer sur Réserver » décrit l'écran, pas l'objectif.

## Exercice 2 — Relire un scénario mal rédigé

**Difficulté : 2/5**

**Énoncé.** Un stagiaire a écrit le scénario nominal du cas « Clore un bon de travail ». L'acteur principal est le chef d'atelier. La règle RG-05 dit que seul un bon ouvert peut être clos.

1. Le chef d'atelier clique sur le bouton rouge « Clôturer ».
2. Le système vérifie que le bon est ouvert et le clôt.
3. Le bon est clos.

Relevez les défauts selon la [règle 2](#regle-2-ecrire-le-scenario-nominal), puis réécrivez le scénario.

**Solution**

| Étape | Défaut | Correction |
|---|---|---|
| 1 | décrit l'écran : « clique sur le bouton rouge » | demande la clôture du bon |
| 2 | deux actions reliées par « et » | une étape pour vérifier, une pour clore |
| 2 | applique RG-05 sans la nommer | ajouter `[RG-05]` |
| 3 | ni l'acteur ni le système n'agit | c'est la postcondition de succès |

Le scénario corrigé compte quatre étapes :

1. Le chef d'atelier demande la clôture du bon `WO-2026-014`.
2. Le système vérifie que le bon est ouvert [RG-05].
3. Le système clôt le bon.
4. Le système informe le magasin, acteur secondaire, de la clôture.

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

## Exercice 3 — Trier les phrases du chef d'atelier

**Difficulté : 2/5**

**Énoncé.** Le chef d'atelier a dicté cinq phrases pour le cas « Sortir une pièce détachée » du magasin.

1. « Le magasinier enregistre la sortie d'une pièce pour un bon de travail. »
2. « On ne sort pas plus de pièces qu'il n'y en a en stock. »
3. « L'écran doit être rapide. »
4. « Seul un magasinier identifié peut sortir une pièce. »
5. « Le système affiche le stock restant après la sortie. »

Classez chaque phrase, puis rendez mesurable celle qui ne l'est pas. Écrivez la règle de stock en symboles, et appliquez-la à une sortie de 5 joints quand 12 sont en stock.

**Solution**

| Phrase | Catégorie | Raison |
|---|---|---|
| 1 | exigence fonctionnelle | un service rendu par le système |
| 2 | règle de gestion RG-04 | déjà vraie avec un carnet papier |
| 3 | exigence non fonctionnelle | une qualité, mais sans seuil |
| 4 | exigence non fonctionnelle | sécurité ; se teste avec un inconnu |
| 5 | exigence fonctionnelle | un service rendu par le système |

La phrase 3 devient : « le stock restant s'affiche en moins de 2 s ».

:::: calcul Sortie de joints
- [3] Notons $q$ la quantité demandée et $S$ le stock. La règle RG-04 s'écrit :

  $$q \leq S$$

- [4] Si la sortie est permise, le nouveau stock est la différence : $S' = S - q$. Il est positif ou nul, puisque $q \leq S$.
- [2] Ici, $5 \leq 12$ : la sortie est permise.
- [1] Résultat :

  $$S' = 12 - 5 = 7 \text{ joints}$$

::::

## Exercice 4 — Emprunter un outil

**Difficulté : 3/5**

**Énoncé.** Voici le scénario nominal du cas « Emprunter un outil », dans un magasin d'atelier.

1. Le technicien présente son badge.
2. Le système vérifie que le badge est valide [RG-06].
3. Le technicien indique la référence de l'outil.
4. Le système vérifie que l'outil est disponible [RG-07].
5. Le système enregistre l'emprunt.
6. Le système affiche la date de retour prévue.

Écrivez la variante pour chacune de ces situations, avec son départ, sa condition et sa reprise ou sa fin :

- la référence n'existe pas ;
- l'outil est déjà emprunté, et le système propose un outil équivalent ;
- le badge n'est plus valide.

**Solution**

| Variante | Départ | Condition | Suite |
|---|---|---|---|
| A1 | en (3) | la référence est inconnue | le système l'indique ; reprise en (3) |
| A2 | en (4) | l'outil est emprunté [RG-07] | le système propose un équivalent ; reprise en (3) |
| E1 | en (2) | le badge n'est plus valide [RG-06] | fin en échec ; aucun emprunt n'est enregistré |

A1 et A2 sont des alternatives : le technicien peut encore réussir. E1 est une exception : le cas s'arrête.

**Vérification.** On suit chaque variante du doigt jusqu'à l'étape 6 ou jusqu'à un échec. Le programme fait de même : il cherche les étapes d'où l'on ne peut plus atteindre une fin.

```python run
NOMINAL = {1: [2], 2: [3], 3: [4], 4: [5], 5: [6], 6: ["succès"]}


def dead_ends(flow):
    """Return the steps from which no ending can be reached."""
    good = {"succès", "échec"}
    changed = True
    while changed:
        changed = False
        for step, targets in flow.items():
            if step not in good and any(t in good for t in targets):
                good.add(step)
                changed = True
    return sorted((s for s in flow if s not in good), key=str)


complete = dict(NOMINAL)
complete.update({3: [4, "A1"], 4: [5, "A2"], 2: [3, "E1"],
                 "A1": [3], "A2": [3], "E1": ["échec"]})
careless = dict(complete, A2=[])         # A2 without a return point
for label, flow in (("Complet", complete), ("Sans reprise", careless)):
    print(label, ": étapes sans issue :", dead_ends(flow) or "aucune")
```

## Exercice 5 — « Rapide », vraiment ?

**Difficulté : 3/5**

**Énoncé.** L'exigence ENF-01 est réécrite ainsi : « au moins 95 % des réponses s'affichent en moins de 2 s ». On mesure 20 réponses :

| Durée (s) | 0,6 | 0,7 | 0,8 | 0,9 | 1,0 | 1,1 | 1,2 | 1,3 | 1,4 | 1,5 | 2,6 | 3,5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nombre | 1 | 2 | 3 | 3 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 |

1. Calculez la durée moyenne.
2. Calculez la proportion de réponses en moins de 2 s.
3. L'exigence est-elle respectée ? Que cachait la moyenne ?

**Solution**

:::: calcul Moyenne et proportion
- [3] Notons $n$ le nombre de mesures, $s$ leur somme et $k$ le nombre de réponses en moins de 2 s :

  $$\bar{t} = \frac{s}{n} \qquad p = \frac{k}{n}$$

- [4] L'exigence porte sur $p$ : elle demande $p \geq 95\ \%$. La moyenne n'y figure pas.
- [2] La somme vaut $s = 24$ s, donc :

  $$\bar{t} = \frac{24}{20} = 1{,}2 \text{ s}$$

- [2] Deux réponses dépassent 2 s, donc $k = 18$.
- [1] Résultat :

  $$p = \frac{18}{20} = 90\ \%$$

::::

**Verdict.** L'exigence n'est pas respectée : $90\ \% < 95\ \%$. La moyenne, 1,2 s, semblait bonne. Elle cachait deux attentes de 2,6 et 3,5 s.

![Vingt durées de réponse triées : dix-huit barres sous la limite de 2 s, deux barres rouges au-dessus](img/abe-mesures.svg)

**Sur le graphe.**

- **Ligne orange.** Le seuil de 2 s fixé par l'exigence.
- **Barres rouges.** Les deux réponses trop lentes.
- **Interprétation.** Pour respecter l'exigence sur 20 mesures, une seule barre au plus peut dépasser.

```python run
TIMES = (0.6, 0.7, 0.7, 0.8, 0.8, 0.8, 0.9, 0.9, 0.9, 1.0,
         1.0, 1.1, 1.1, 1.2, 1.2, 1.3, 1.4, 1.5, 2.6, 3.5)
LIMIT_S = 2.0
TARGET = 95


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


mean = sum(TIMES) / len(TIMES)
fast = sum(time < LIMIT_S for time in TIMES)
share = 100 * fast / len(TIMES)
print("Moyenne :", fr(mean, 1), "s")
print("En moins de 2 s :", fast, "sur", len(TIMES), "soit",
      fr(share), "%")
print("Exigence :", "respectée" if share >= TARGET else "non respectée")
```

## Exercice 6 — Le test qui attrape l'erreur

**Difficulté : 4/5**

**Énoncé.** Un bon ouvert a un budget de 480 min et un total de 360 min. Trois développeurs ont écrit la règle d'acceptation d'une durée $d$ entière :

- **Version 1.** `1 <= d and total + d <= budget`
- **Version 2.** `1 <= d and total + d < budget`
- **Version 3.** `0 <= d and total + d <= budget`

1. Calculez la dernière durée acceptée par RG-01 et RG-02.
2. On teste seulement 60 et 300 min. Quelles versions réussissent les deux tests ?
3. Choisissez quatre valeurs qui démasquent les versions fautives.

**Solution**

:::: calcul Valeurs aux limites
- [3] La dernière durée acceptée est le reste du budget :

  $$d_{\max} = B - T$$

- [2] Application numérique :

  $$d_{\max} = 480 - 360 = 120 \text{ min}$$

- [4] Chaque limite se teste des deux côtés. En bas : 0, refusé, et 1, accepté. En haut : $d_{\max}$, accepté, et $d_{\max} + 1$, refusé.
- [1] Les quatre valeurs sont :

  $$d \in \{0\,;\,1\,;\,120\,;\,121\}$$

::::

**Avec 60 et 300 min.** Les trois versions acceptent 60 et refusent 300 : aucune erreur n'est vue.

**Avec les quatre valeurs.** La version 2 refuse 120 min, à tort. La version 3 accepte 0 min, à tort. Seule la version 1 réussit tout.

```python run
BUDGET = 480
TOTAL = 360


def version_1(d):
    return 1 <= d and TOTAL + d <= BUDGET


def version_2(d):
    return 1 <= d and TOTAL + d < BUDGET


def version_3(d):
    return 0 <= d and TOTAL + d <= BUDGET


WEAK_SUITE = {60: True, 300: False}
BOUNDARY_SUITE = {0: False, 1: True, 120: True, 121: False}
for version in (version_1, version_2, version_3):
    for label, suite in (("60 et 300", WEAK_SUITE),
                         ("limites", BOUNDARY_SUITE)):
        wrong = [d for d, expected in suite.items()
                 if version(d) != expected]
        verdict = f"erreur vue pour {wrong}" if wrong else "réussi"
        print(f"{version.__name__}, tests {label} : {verdict}")
```

## Exercice 7 — Un test par scénario (exercice pivot : des scénarios aux tests d'acceptation)

**Difficulté : 5/5**

**Énoncé.** Le bon `WO-2026-014` a un budget $B = 480$ min et un total $T = 360$ min. Trois demandes arrivent pour le cas CU-01 : 180 min, bon ouvert ; 120 min, bon ouvert ; 30 min, après la clôture du bon.

**Rappel.** Un [objet](../python/poo.md) garde un invariant si chaque méthode vérifie avant de modifier.

1. Dites quel scénario suit chaque demande : nominal, A2 ou E1.
2. Démontrez que ces trois scénarios couvrent toute demande de durée valide, et que la postcondition garantie $T \leq B$ est vraie à la fin de chacun.
3. Écrivez les trois tests d'acceptation en Python.

**Solution**

1. **Les trois scénarios.**

| Demande | Vérification | Scénario | Total après |
|---|---|---|---|
| 180 min | $360 + 180 = 540 > 480$ | A2, refus | 360 min |
| 120 min | $360 + 120 = 480 \leq 480$ | nominal | 480 min |
| 30 min | bon clos [RG-03] | E1, échec | inchangé |

![Arbre de décision : bon clos, scénario E1 ; bon ouvert et T + d au plus égal à B, scénario nominal ; bon ouvert et T + d supérieur à B, scénario A2](img/abe-couverture.svg)

**Sur le schéma.**

- **Nœuds.** Deux questions, chacune avec deux réponses possibles.
- **Feuilles.** Les trois scénarios, avec le total $T'$ après la demande.
- **Interprétation.** Toute demande valide suit un seul chemin et arrive à une seule feuille.

2. **La preuve.** On suit les branches de l'arbre.

::: demonstration

**Données.** Un total $T \leq B$ avant la demande ; une durée valide $d \geq 1$ ; le bon est ouvert ou clos.

**On cherche.** Une preuve que tout est couvert, et que le total $T'$ après la demande vérifie $T' \leq B$.

**Raisonnement.** Raisonnement par disjonction de cas : bon clos ; bon ouvert avec $T + d \leq B$ ; bon ouvert avec $T + d > B$.

:::: calcul Total après la demande, cas par cas
- [4] Un bon est clos ou ouvert. S'il est ouvert, $T + d$ est au plus égal à $B$ ou supérieur à $B$. Il n'existe pas d'autre situation.
- [4] **Bon clos, E1.** RG-03 interdit tout ajout : $T' = T \leq B$.
- [4] **Nominal.** L'intervention est enregistrée : $T' = T + d$, et $T + d \leq B$ par la condition du cas.
- [4] **A2.** RG-01 refuse l'ajout : $T' = T \leq B$.
- [1] Dans les trois cas :

  $$T' \leq B$$

::::

**Conclusion.** Les trois scénarios couvrent toute demande valide, et le total, en min, ne dépasse jamais le budget.

:::

3. **Les tests.** Chacun suit le schéma Étant donné, Quand, Alors.

```python run
BUDGET_MINUTES = 480
CURRENT_TOTAL = 360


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
    order.record(120)
    assert order.total_minutes == 480


def test_a2_over_budget_request_is_refused():
    order = given_open_order()
    assert refused(order, 180, BudgetExceededError)
    assert order.total_minutes == 360


def test_e1_closed_order_refuses_any_request():
    order = given_open_order()
    order.closed = True
    assert refused(order, 30, WorkOrderClosedError)
    assert order.total_minutes == 360


TESTS = (test_nominal_fitting_request_is_recorded,
         test_a2_over_budget_request_is_refused,
         test_e1_closed_order_refuses_any_request)
for test in TESTS:
    test()
    print("réussi :", test.__name__)
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min, total $T = 360$ min, trois demandes.
- **Méthode.** Un test par feuille de l'arbre ; la limite vaut $B - T = 120$ min.
- **Résultat.** Les trois tests réussissent, et $T' \leq 480$ min à chaque fois.
- **Interprétation.** La preuve dit que rien n'est oublié ; les tests disent que le code suit la preuve.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Paiement » est-il un bon nom de cas d'utilisation ? Proposez mieux.
2. Que manque-t-il à cette variante : « Si le code est faux, le système affiche une erreur » ?
3. « L'application est facile à utiliser. » Peut-on tester cette exigence ? Donnez une version mesurable.
4. Quelle postcondition reste vraie même quand le cas échoue ?
5. Un ascenseur accepte de 1 à 8 personnes.
   - **Question a.** Combien de familles de valeurs faut-il distinguer ?
   - **Question b.** Quelles valeurs tester aux limites ?

**Solution**

1. **Non, il manque un verbe.** « Payer la commande » convient. À revoir : [Identifier le cas](#regle-1-identifier-le-cas).
2. **L'étape de départ et l'étape de reprise.** À revoir : [Départ et reprise](#regle-3-donner-a-chaque-variante-son-depart-et-sa-reprise).
3. **Non, elle n'a pas de seuil.** Par exemple : « 9 débutants sur 10 notent une intervention en moins d'une minute ». À revoir : [Mesurer les exigences](#regle-5-ranger-les-regles-et-mesurer-les-exigences).
4. **La postcondition garantie.** À revoir : [Conditions vérifiables](#regle-4-poser-des-conditions-verifiables).
5. **On découpe, puis on regarde les bords.** À revoir : [Un test par scénario](#regle-6-ecrire-un-test-par-scenario).
   - **Réponse a.** Trois : 0 ou moins, de 1 à 8, 9 ou plus.
   - **Réponse b.** 0, 1, 8 et 9.

## L'essentiel

- Un cas d'utilisation est un service rendu à un acteur ; son nom commence par un verbe : « Noter une intervention ».
- Sa description a trois parties : identification, scénarios, exigences non fonctionnelles.
- Le scénario nominal est numéroté : une action par étape, sans détail d'écran, avec les règles citées.
- Chaque variante a un départ, puis une reprise ou une fin.
- La postcondition garantie reste vraie même en échec :
  - $\boldsymbol{T \leq B}$
- Une exigence non fonctionnelle a un seuil mesurable : « en moins de 2 s ».
- Un test d'acceptation par scénario, et des valeurs de part et d'autre de chaque limite :
  - $\boldsymbol{d_{\max} = B - T}$
- Image mentale : une ligne de métro. Chaque variante quitte la ligne, puis revient ou s'arrête à un terminus.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Nommer et situer le cas | identifiant, verbe à l'infinitif, acteurs | Règle 1, exercice 1 |
| Décrire le déroulement normal | scénario numéroté, une action par étape | Règle 2, exercice 2 |
| Prévoir les variantes et les échecs | départ, condition, reprise ou fin | Règle 3, exercice 4 |
| Dire l'état avant et après | préconditions et postconditions | Règle 4 |
| Isoler la logique du métier | règles de gestion RG-01, RG-02… | Règle 5, exercice 3 |
| Rendre une qualité vérifiable | exigence avec seuil | Règle 5, exercice 5 |
| Vérifier un scénario | Étant donné, Quand, Alors | Règle 6 |
| Choisir les valeurs de test | $d_{\max} = B - T$, puis une de plus | Règle 6, exercice 6 |
| Prouver que les tests couvrent tout | disjonction de cas | Exercice 7 |

# Ressources et liens

## Sources du cours

- [*Testing*, cours *Software Construction*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/03-testing/) : preuve « Les familles couvrent toutes les demandes ».
- [*Specifications*, cours *Software Construction*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/06-specifications/) : préconditions et postconditions vues comme un contrat.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)
- [OMG, *Unified Modeling Language 2.5.1* (décembre 2017), chapitre 18 « Use Cases »](https://www.omg.org/spec/UML/2.5.1)

## Vidéos et liens

- [Vidéo — Delphine Longuet : diagrammes de cas d'utilisation](https://youtu.be/GC5BdRve38A)
- [Vidéo — Delphine Longuet : scénarios détaillés et diagrammes de séquence](https://youtu.be/1G0omjzh1OQ)
- [Alistair Cockburn, *Writing Effective Use Cases* (Addison-Wesley, 2000)](https://www.informit.com/store/writing-effective-use-cases-9780201702255)
- [Pascal Roques, *`UML 2.5` par la pratique*, 8e édition (Eyrolles)](https://www.eyrolles.com/Livre/9782212125658)
- [Cucumber, référence du langage Gherkin (Étant donné, Quand, Alors)](https://cucumber.io/docs/gherkin/reference/)
- [Martin Fowler, *Given When Then*](https://martinfowler.com/bliki/GivenWhenThen.html)
- [Documentation Python : l'instruction `assert`](https://docs.python.org/fr/3/reference/simple_stmts.html#the-assert-statement)
- [Documentation Python : `dataclasses`, classes de données](https://docs.python.org/fr/3/library/dataclasses.html)
