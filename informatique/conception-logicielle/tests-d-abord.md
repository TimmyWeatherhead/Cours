---
id: Timmy-INF-CLO-TABO-001
titre: Écrire les tests d'abord : le développement piloté par les tests
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, ddd, tdd, tests, qualite-de-developpement, python]
metiers: [Automatisme, Développement avec l'IA]
ordre: 3
resume: Avant de cuisiner pour vingt personnes, on goûte. Pour un programme, le goûteur est un petit test, écrit avant la recette. Il commence par dire non, puis le code le fait dire oui. Ce cours apprend à écrire ces tests, à viser les bonnes valeurs et à retrouver vite la modification qui a tout déréglé.
---

> **Fil rouge Conception logicielle** · **Vient de** : [entités, objets-valeurs et agrégats](entites-objets-valeurs-agregats.md), [les objets en Python](../python/poo.md) · **Sert à** : [architecture hexagonale](architecture-hexagonale.md), [patrons de conception](../design-patterns/design-patterns.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète » ; apprentissage critique « AC21.04 : Vérifier et valider la qualité de l'application par les tests » ; ressource R3.04 « Qualité de développement »

**À la fin de ce cours, vous saurez :**

- découper un test en trois blocs et suivre le cycle rouge, vert, remaniement (exercices 1 et 2) ;
- repérer un test qui ne vérifie rien (exercice 3) ;
- choisir les valeurs de test aux limites (exercice 4) ;
- retrouver vite la modification fautive (exercice 5) ;
- construire une fonction par les tests, puis tester un service sans base de données (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : une règle métier que personne ne vérifie

Une petite et moyenne entreprise (PME) d'usinage écrit sa gestion de maintenance assistée par ordinateur (GMAO). Le chef d'atelier a posé une règle simple : un bon de travail ne dépasse jamais son budget. Ici, c'est 480 min, une journée de 8 h.

Le [cours précédent](entites-objets-valeurs-agregats.md) a traduit cette règle en **invariant** de l'agrégat `WorkOrder`. Un invariant est une condition qui doit rester vraie après chaque opération sur l'agrégat. Le code refuse donc un ajout de 180 min quand 360 min sont déjà consommées.

Six mois plus tard, un développeur remanie la méthode d'ajout. Il remplace `>` par `>=` par erreur. Le bon refuse désormais un ajout qui tombe juste à 480 min. Personne ne s'en aperçoit avant qu'un technicien ne se plaigne. Il manquait un programme qui vérifie la règle à chaque modification.

::: facile
On change 1 signe dans le code.
Tout semble normal.
Un test aurait sonné comme une alarme.
:::

## Un test automatique : une question posée au code

Un **test automatique** est une petite fonction qui appelle le code, compare le résultat obtenu au résultat attendu et signale tout écart. On le relance à chaque modification, en quelques millisecondes.

- **Assertion.** L'instruction Python `assert condition` vérifie une condition. Si elle est fausse, Python lève l'exception `AssertionError`.
- **Test réussi.** La fonction de test se termine sans exception : le comportement attendu est là.
- **Test en échec.** Une assertion est fausse, ou le code lève une exception imprévue.
- **Test unitaire.** Un test qui vérifie un seul comportement d'une petite partie du code, sans réseau ni base de données.

Dans ce cours, les tests sont des fonctions dont le nom commence par `test_`. Une petite boucle les lance l'une après l'autre et affiche le nombre de tests réussis. Les outils du métier, comme pytest, font la même chose avec plus de confort.

::: facile
Un test pose 1 question au code.
Bonne réponse : **vert**.
Mauvaise réponse : **rouge**.
:::

## Écrire le test avant le code : le cycle rouge, vert, remaniement

Le **développement piloté par les tests** (TDD) inverse l'ordre habituel ; le sigle vient de l'anglais *Test-Driven Development*. Kent Beck l'a décrit dans *Test-Driven Development: By Example* (2002). On écrit d'abord le test, puis le code qui le fait passer.

Le travail avance par cycles très courts, de quelques minutes chacun. Chaque cycle a trois temps, nommés d'après la couleur qu'affichent les outils de test.

```mermaid
flowchart TB
    R["Rouge<br/>écrire un test qui échoue"] --> V["Vert<br/>code le plus simple qui passe"]
    V --> M["Remaniement<br/>nettoyer, tests toujours verts"]
    M --> R
```

**Sur le schéma.**

- **Case Rouge.** On écrit un seul test, pour le comportement suivant de la liste, et on le voit échouer.
- **Case Vert.** On écrit le code le plus simple qui fait passer ce test, sans rien ajouter.
- **Case Remaniement.** On améliore le code (noms, doublons, constantes) sans changer son comportement ; tous les tests restent verts.
- **Flèche de retour.** On reprend le cycle avec le test suivant de la liste.
- **Interprétation.** Le code ne grandit jamais sans un test qui l'exige : chaque ligne du domaine est couverte dès son écriture.

::: facile
**Rouge** : je pose la question, le code se trompe.
**Vert** : j'écris juste ce qu'il faut.
**Remaniement** : je range, sans rien changer au résultat.
:::

## Pourquoi les tests d'abord servent le DDD

La conception pilotée par le domaine, Domain-Driven Design (DDD), place les règles métier dans le **domaine**. Ce code ne dépend ni de la base de données ni de l'interface web. On peut donc le tester seul, en mémoire, très vite.

Les tests deviennent alors une **spécification exécutable**. Leur nom reprend le langage omniprésent du [premier cours](ddd-langage-et-contextes.md) : `test_ajout_au_dela_du_budget_refuse` se lit comme une phrase du chef d'atelier. Le code, lui, reste en anglais : on écrira `test_adding_beyond_budget_is_refused`.

> **À retenir** : un test se voit rouge avant d'être vert. Il vérifie un seul comportement, et son nom le dit.

::: facile
Le nom du test est une phrase.
On la lit et on sait ce que fait le code.
:::

# Les règles et les outils

## Règle 1 : écrire un test et le voir échouer

Avant d'écrire le code, on dresse la **liste des tests** : les comportements attendus, en phrases courtes. Pour l'objet-valeur `Duration`, elle tient en trois lignes.

- **Addition.** 90 min plus 150 min donnent 240 min.
- **Égalité par valeur.** Deux durées de 120 min sont égales.
- **Refus.** Une durée négative est refusée.

On choisit un test, on l'écrit, puis on le lance. Il doit échouer, et pour la bonne raison. Un test qu'on n'a jamais vu rouge ne prouve rien : il pourrait passer quoi que fasse le code.

Ici, la première version de `Duration` accepte encore $-15$ min. Le test du refus est donc rouge. La fonction `raises(error, action)` lance l'action et dit si l'erreur attendue est apparue ; `lambda: …` crée une petite fonction sans nom, que `raises` n'exécute qu'à l'intérieur de son `try`.

```python run
from collections.abc import Callable
from dataclasses import dataclass

NEGATIVE_MIN = -15
FIRST_MIN = 90
SECOND_MIN = 150
EXPECTED_SUM_MIN = 240


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __add__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes + other.minutes)


def raises(error: type[Exception], action: Callable[[], object]) -> bool:
    try:
        action()
    except error:
        return True
    return False


def test_durations_add_up():
    total = Duration(FIRST_MIN) + Duration(SECOND_MIN)
    assert total == Duration(EXPECTED_SUM_MIN)


def test_negative_duration_is_refused():
    assert raises(ValueError, lambda: Duration(NEGATIVE_MIN))


for test in [test_durations_add_up, test_negative_duration_is_refused]:
    try:
        test()
        print(f"vert  : {test.__name__}")
    except AssertionError:
        print(f"rouge : {test.__name__}")
```

::: facile
On écrit d'abord la question.
Le code répond mal : c'est normal, il est vide.
Un test toujours vert est une alarme sans pile.
:::

## Règle 2 : écrire le code le plus simple

Le test rouge dit exactement ce qui manque : un refus des valeurs négatives. On ajoute ce refus, et rien d'autre. La méthode `__post_init__` d'une classe de données (dataclass) s'exécute juste après la création de l'objet ; c'est là que l'objet-valeur vérifie sa propre règle.

```python
@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self) -> None:
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")
```

On relance alors **tous** les tests, pas seulement le dernier. Ils sont tous verts : le cycle peut passer au remaniement. Si un ancien test devient rouge, la modification a abîmé un comportement, et on le sait tout de suite.

Écrire le plus simple, c'est refuser le code « au cas où ». Une fonction que nul test n'exige est une fonction que nul test ne protège.

**Et quand un vieux test devient rouge ?** Une des modifications récentes est fautive, mais laquelle ? Les tests automatiques permettent de couper la recherche en deux à chaque essai : c'est la **recherche par bissection**, la commande `git bisect` de l'outil Git.

::: demonstration Le nombre d'essais d'une bissection

**Données.** Une suite de $n$ modifications, dont une seule rend le test rouge. Le test est vert avant elle, et rouge à partir d'elle.

**On cherche.** Le nombre $k$ d'essais qui suffit pour la trouver.

**Raisonnement.** Démonstration directe : on suit le nombre de modifications encore suspectes après chaque essai.

:::: calcul Suspectes après k essais
- [3] On essaie la version du milieu. Si le test est rouge, la fautive est dans la première moitié ; s'il est vert, elle est dans la seconde.
- [4] Avec $n \leq 2^k$ suspectes, on peut les couper en deux groupes d'au plus $2^{k-1}$. Après un essai, il en reste donc au plus $2^{k-1}$.
- [4] On recommence : au plus $2^{k-2}$, puis $2^{k-3}$, et ainsi de suite. Après $k$ essais, il en reste au plus $2^0 = 1$.
- [1] Il suffit donc que $k$ vérifie :

  $$2^k \geq n$$

::::

**Conclusion.** Le nombre d'essais est le plus petit entier $k$ tel que $2^k \geq n$ (sans unité).

**Source.** [*Debugging*, cours *Software Construction*, MIT (Massachusetts Institute of Technology), 2022](https://web.mit.edu/6.031/www/sp22/classes/13-debugging/) : la recherche par moitiés appliquée aux erreurs d'un programme. Le décompte des essais est détaillé ici.

:::

![Seize modifications suspectes, puis huit, quatre, deux et une : quatre essais suffisent](img/tdo-bissection.svg)

**Sur le schéma.**

- **Première ligne.** Seize modifications, dont une seule est fautive.
- **Lignes suivantes.** Chaque essai écarte la moitié grise.
- **Interprétation.** Doubler le nombre de modifications ne demande qu'un essai de plus.

::: facile
On écrit le minimum.
On relance **tous** les tests.
Pour chercher une erreur, on coupe la pile en 2.
:::

## Règle 3 : remanier sans changer le comportement

Le **remaniement** (refactoring) améliore la structure du code sans changer ce qu'il fait. On renomme, on supprime un doublon, on nomme une constante. Les tests verts garantissent que le comportement n'a pas bougé.

- **Ce qu'on remanie.** Le code du domaine et le code des tests : un test illisible coûte aussi cher qu'un code illisible.
- **Quand on remanie.** Seulement quand tout est vert ; jamais en même temps qu'on ajoute un comportement.
- **Exemple.** Le calcul du total des interventions apparaît deux fois, dans `add_intervention()` et dans `remaining()` : on l'extrait dans une méthode `total()`.

Le remaniement n'ajoute aucun test. Si l'on a envie d'en ajouter un, c'est qu'un nouveau comportement arrive : on repart au rouge. Martin Fowler en a dressé le catalogue dans *Refactoring* (1999).

::: facile
On range sa chambre sans jeter les meubles.
Après le rangement, les tests sont encore verts.
:::

## Règle 4 : préparer, agir, vérifier

Chaque test suit le même plan en trois blocs, séparés par une ligne vide. On l'appelle aussi « Arrange, Act, Assert », ou « Given, When, Then » quand on l'écrit avec l'expert métier.

- **Préparer.** On construit l'état de départ : un bon `WO-2026-014` sur la `PRESSE-03`, budget 480 min, avec trois interventions.
- **Agir.** On appelle **une seule** opération du domaine, celle que le test étudie.
- **Vérifier.** On compare le résultat à l'attendu, avec une ou deux assertions sur le même comportement.

![Un test en trois blocs : préparer un bon de 360 min, agir en demandant le reste, vérifier que l'on obtient 120 min](img/tdo-trois-blocs.svg)

**Sur le schéma.**

- **Préparer, agir, vérifier.** Trois blocs, toujours dans cet ordre.
- **Une seule flèche au centre.** Le test n'appelle qu'une opération.
- **Interprétation.** Si le test est rouge, un seul suspect : l'opération du milieu.

Un test qui agit deux fois vérifie deux comportements. Quand il échoue, on ne sait pas lequel est en cause : on le coupe en deux tests.

```python
def test_remaining_budget_after_three_interventions():
    order = WorkOrder(ORDER_ID, MACHINE, Duration(BUDGET_MIN))
    for minutes in INTERVENTIONS_MIN:
        order.add_intervention(Intervention("réglage", Duration(minutes)))

    remaining = order.remaining()

    assert remaining == Duration(EXPECTED_REMAINING_MIN)
```

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; interventions $d_1 = 90$, $d_2 = 150$ et $d_3 = 120$ min.
- **Méthode.** Le bloc Préparer cumule $T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360$ min ; le bloc Agir calcule le reste $R = B - T$.
- **Résultat.** Le bloc Vérifier attend $R = 480 - 360 = 120$ min.
- **Interprétation.** Le nom du test, son unique action et sa valeur attendue disent la même chose : le reste du budget.

::: facile
**Préparer** : je pose les objets.
**Agir** : je fais 1 seule chose.
**Vérifier** : je regarde le résultat.
:::

## Règle 5 : tester les invariants aux limites

L'invariant du budget appartient à l'agrégat, pas à la base de données. On le teste donc en créant l'agrégat en mémoire, dans trois situations.

- **Ajout accepté.** Le total atteint $T = 360$ min, sous le budget $B = 480$ min.
- **Ajout refusé.** Ajouter $d = 180$ min ferait $T + d = 360 + 180 = 540 > B$ : l'agrégat lève `BudgetExceeded` et garde 360 min.
- **Bon clôturé.** Après `close()`, tout ajout est refusé, et l'événement de domaine `WorkOrderClosed` a été émis.

Tester un refus, c'est vérifier qu'une exception est levée : la fonction `raises` de la règle 1 suffit. Le test du dépassement s'écrit ainsi.

```python
def test_adding_beyond_budget_is_refused():
    order = new_order()
    extra = Intervention("changement de vérin", Duration(EXTRA_MIN))

    refused = raises(BudgetExceeded, lambda: order.add_intervention(extra))

    assert refused
    assert order.total() == Duration(EXPECTED_TOTAL_MIN)
```

La fonction `new_order()` prépare le bon `WO-2026-014` avec ses trois interventions. La clôture se teste en deux tests, un par comportement (règle 4) : le refus après `close()`, puis l'émission de `WorkOrderClosed`. L'exemple travaillé assemble ces tests avec le code complet de l'agrégat. Aucun n'ouvre de connexion : l'agrégat ne sait même pas qu'une base existe.

**Quelles valeurs choisir ?** Une règle du genre « accepté jusqu'à $L$ » a une limite. Deux tests la fixent : un juste à la limite, un juste après.

::: demonstration Deux tests fixent une limite

**Données.** Un programme accepte un entier $d$ si $d \leq s$. Son seuil $s$ est un entier inconnu. Deux tests sont verts : $L$ est accepté, $L + 1$ est refusé.

**On cherche.** La valeur du seuil $s$ réellement écrit dans le programme.

**Raisonnement.** Démonstration directe : chaque test donne une inégalité sur $s$.

:::: calcul Le seuil pris entre deux tests
- [3] Le programme accepte $L$, donc $L \leq s$.
- [3] Il refuse $L + 1$, donc $L + 1 > s$.
- [4] Les nombres sont entiers : $s < L + 1$ revient à $s \leq L$.
- [1] On a à la fois $s \geq L$ et $s \leq L$, donc :

  $$s = L$$

::::

**Conclusion.** Deux tests verts, de part et d'autre de la limite, garantissent le bon seuil (dans l'unité de $d$, ici la min).

**Source.** [*Testing*, cours *Software Construction*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/03-testing/), partie « Include boundaries in the partition » : les erreurs se cachent souvent aux limites. La preuve est détaillée ici.

:::

![Axe des durées : le test accepté à 120 pousse le seuil vers la droite, le test refusé à 121 le pousse vers la gauche ; il ne reste que 120](img/tdo-limite.svg)

**Sur le graphe.**

- **Flèche verte.** Le test à 120 min élimine tous les seuils plus petits.
- **Flèche rouge.** Le test à 121 min élimine tous les seuils plus grands.
- **Interprétation.** Un test à 180 min laisse au seuil 60 valeurs possibles, de 120 à 179 : il ne suffit pas.

::: facile
On teste juste à la limite, et juste après.
Entre les 2, une erreur est coincée.
:::

## Règle 6 : remplacer l'infrastructure par une doublure

Le [cas d'utilisation](../analyse-du-besoin/diagramme-cas-utilisation-scenario.md) `RecordIntervention` (enregistrer une intervention) lit un bon, lui ajoute une intervention et le sauvegarde. Il passe par un **port**, le `WorkOrderRepository` (dépôt des bons de travail). Ce port est une interface : `get(id)` et `save(order)`, décrite avec `typing.Protocol`. Un **adaptateur** est le code qui met en œuvre ce port avec une technique précise.

En production, un adaptateur range les bons dans les tables d'une [base relationnelle](../bases-de-donnees/bases-relationnelles-sql.md), interrogée en SQL (Structured Query Language). Dans les tests, on le remplace par une **doublure de test** : un objet qui prend la place d'une dépendance réelle. Le service le reçoit dans son constructeur, par [injection de dépendance](../python/poo-heritage-polymorphisme.md).

| Doublure | Ce qu'elle fait | Exemple dans la GMAO |
|---|---|---|
| Factice (dummy) | remplit un paramètre jamais utilisé | un nom de technicien quelconque |
| Bouchon (stub) | renvoie une réponse fixée d'avance | un dépôt qui rend toujours le même bon |
| Faux (fake) | vraie mise en œuvre, simplifiée | `InMemoryWorkOrderRepository`, un dictionnaire |
| Espion (spy) | enregistre les appels reçus | un compteur des appels à `save` |
| Simulacre (mock) | vérifie lui-même les appels attendus | une bibliothèque de simulacres |

Ces cinq noms viennent de Gerard Meszaros, *xUnit Test Patterns* (2007). Pour un dépôt, le **faux** est le meilleur choix. Il se comporte comme le vrai, et le test vérifie l'état final plutôt que la liste des appels.

```mermaid
flowchart TB
    T["Test<br/>test_record_..."] --> U["RecordIntervention<br/>cas d'utilisation"]
    U --> P["Port WorkOrderRepository<br/>get, save"]
    P --> F["Faux dépôt en mémoire<br/>pendant les tests"]
    P -.-> S["Adaptateur SQL<br/>en production"]
```

**Sur le schéma.**

- **Case Test.** Elle crée le faux dépôt, y range le bon `WO-2026-014`, puis appelle le cas d'utilisation.
- **Case RecordIntervention.** Le service ne connaît que le port ; il ignore quel adaptateur se trouve derrière.
- **Flèche pleine.** Pendant les tests, le faux dépôt, un simple dictionnaire, met en œuvre le port.
- **Flèche en pointillés.** En production, l'adaptateur SQL met en œuvre le même port ; le [cours suivant](architecture-hexagonale.md) le place dans l'infrastructure.
- **Interprétation.** Changer d'adaptateur ne change ni le domaine ni le service. Les tests restent rapides, et ils vérifient le vrai code du domaine.

::: facile
Au cinéma, une doublure remplace l'acteur.
Ici, un petit dictionnaire remplace la base de données.
Le reste du programme marche comme avant.
:::

## Tableau des termes

| Terme | Signification | Exemple (GMAO de l'atelier) |
|---|---|---|
| Test automatique | fonction qui compare le résultat obtenu à l'attendu | `test_total_of_three_interventions` |
| Assertion | condition vérifiée par `assert` | `assert total == Duration(360)` |
| TDD | développement piloté par les tests : rouge, vert, remaniement | écrire le test du refus avant le refus |
| Liste des tests | comportements à couvrir, écrits avant de coder | addition, égalité, refus d'une durée négative |
| Remaniement | changer la structure sans changer le comportement | extraire `total()` |
| Préparer, Agir, Vérifier | plan en trois blocs d'un test | bon, ajout de 180 min, refus |
| Invariant | condition toujours vraie dans l'agrégat | total des interventions inférieur ou égal à 480 min |
| Doublure de test | objet qui remplace une dépendance réelle | faux dépôt en mémoire |
| Port | interface dont le domaine a besoin | `WorkOrderRepository` |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Langage omniprésent<br/>et contextes délimités"] --> B["Entités, objets-valeurs<br/>et agrégats"]
    B --> C["Tests d'abord<br/>les invariants vérifiés"]
    C --> D["Architecture hexagonale<br/>ports et adaptateurs"]
```

Le [premier cours](ddd-langage-et-contextes.md) a fixé les mots du contexte Maintenance : bon de travail, intervention, technicien. Le [deuxième](entites-objets-valeurs-agregats.md) en a fait des objets : l'objet-valeur `Duration`, l'agrégat `WorkOrder` et son invariant de 480 min.

Ce cours vérifie ces objets par des tests écrits avant eux. Le faux dépôt prépare le [cours suivant](architecture-hexagonale.md) : l'architecture hexagonale généralise l'idée, avec un port par dépendance et un adaptateur par technique. Les tests suivent aussi le rythme des itérations de [Scrum](../../management-de-projet/fil-2-agilite/scrum.md) : une fonctionnalité n'est « terminée » que si ses tests passent.

# Exemple travaillé

L'équipe construit l'agrégat `WorkOrder` par les tests, en partant de l'objet-valeur `Duration` déjà testé (règles 1 et 2).

On note $B = 480$ min le budget, $d_1 = 90$, $d_2 = 150$ et $d_3 = 120$ min les trois interventions, $T$ leur total, $R = B - T$ le reste et $d$ la durée d'un nouvel ajout. L'invariant s'écrit $T + d \leq B$.

**Étape 1, écrire la liste des tests.** On traduit les phrases du chef d'atelier en comportements. Il y en a cinq : total des interventions, reste du budget, refus au-delà du budget, refus après clôture, événement de clôture. On les prend dans cet ordre, du plus simple au plus riche.

**Étape 2, premier cycle, le total.** Le test `test_total_of_three_interventions` attend 360 min. Il est rouge : `WorkOrder` n'existe pas, et Python lève `NameError`. On écrit la classe, une liste d'interventions et `total()`. Le test passe.

$$T = d_1 + d_2 + d_3 = 90 + 150 + 120 = 360$$

**Étape 3, deuxième cycle, le reste.** Le test `test_remaining_budget` attend 120 min. Il est rouge : la méthode `remaining()` n'existe pas, et Python lève `AttributeError`. On écrit `remaining()`, qui retranche le total du budget. Au remaniement, on remplace le nombre 480 du test par la constante `BUDGET_MIN`.

$$R = B - T = 480 - 360 = 120$$

**Étape 4, troisième cycle, l'invariant.** Le test `test_adding_beyond_budget_is_refused` ajoute 180 min. Il est rouge : sans contrôle, l'agrégat accepte et monte à 540 min. On ajoute la comparaison au budget dans `add_intervention()`, et le test passe.

$$T + d = 360 + 180 = 540 > 480$$

**Étape 5, le test de frontière.** On ajoute un test que la liste avait oublié : 120 min tout juste doivent être acceptées. Il passe aussitôt avec `>` : on écrit `>=` une fois, exprès, pour le voir rouge, puis on remet `>`. C'est lui qui aurait attrapé l'erreur du début de ce cours.

$$T + d = 360 + 120 = 480 \leq 480$$

**Étape 6, derniers cycles, la clôture.** Deux tests, un par comportement : après `close()`, tout ajout est refusé ; `close()` émet `WorkOrderClosed`. On écrit l'indicateur `_closed`, puis l'émission de l'événement. Les six tests sont verts.

**Ce que cela représente.**

- **Données.** Budget 480 min ; interventions de 90, 150 et 120 min ; ajouts essayés de 180 et 120 min.
- **Méthode.** Chaque ajout $d$ est comparé au budget par $T + d \leq B$ : $360 + 180 = 540 > 480$ et $360 + 120 = 480 \leq 480$.
- **Résultat.** L'ajout de 180 min est refusé, celui de 120 min accepté ; le reste vaut $R = B - T = 480 - 360 = 120$ min.
- **Interprétation.** Six tests décrivent l'agrégat ; aucune ligne de `WorkOrder` n'a été écrite sans un test rouge qui la demandait.

Le code final et ses six tests :

```python run
from collections.abc import Callable
from dataclasses import dataclass

ORDER_ID = "WO-2026-014"
MACHINE = "PRESSE-03"
BUDGET_MIN = 480
INTERVENTIONS_MIN = (90, 150, 120)
EXTRA_MIN = 180
EXPECTED_TOTAL_MIN = 360
EXPECTED_REMAINING_MIN = 120


class BudgetExceeded(Exception):
    """The intervention would exceed the work order budget."""


class WorkOrderClosedError(Exception):
    """A closed work order accepts no intervention."""


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self) -> None:
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")

    def __add__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes + other.minutes)

    def __sub__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes - other.minutes)


@dataclass(frozen=True)
class Intervention:
    label: str
    duration: Duration


@dataclass(frozen=True)
class WorkOrderClosed:
    work_order_id: str
    total: Duration


class WorkOrder:
    def __init__(self, work_order_id: str, machine: str,
                 budget: Duration) -> None:
        self.work_order_id = work_order_id
        self.machine = machine
        self.budget = budget
        self.events: list[WorkOrderClosed] = []
        self._interventions: list[Intervention] = []
        self._closed = False

    def total(self) -> Duration:
        durations = (item.duration for item in self._interventions)
        return sum(durations, Duration(0))

    def remaining(self) -> Duration:
        return self.budget - self.total()

    def add_intervention(self, intervention: Intervention) -> None:
        if self._closed:
            raise WorkOrderClosedError(self.work_order_id)
        new_total = self.total() + intervention.duration
        if new_total.minutes > self.budget.minutes:
            raise BudgetExceeded(self.work_order_id)
        self._interventions.append(intervention)

    def close(self) -> None:
        self._closed = True
        self.events.append(WorkOrderClosed(self.work_order_id,
                                           self.total()))


def raises(error: type[Exception], action: Callable[[], object]) -> bool:
    try:
        action()
    except error:
        return True
    return False


def new_order() -> WorkOrder:
    order = WorkOrder(ORDER_ID, MACHINE, Duration(BUDGET_MIN))
    for minutes in INTERVENTIONS_MIN:
        order.add_intervention(Intervention("réglage", Duration(minutes)))
    return order


def test_total_of_three_interventions():
    order = new_order()

    total = order.total()

    assert total == Duration(EXPECTED_TOTAL_MIN)


def test_remaining_budget():
    order = new_order()

    remaining = order.remaining()

    assert remaining == Duration(EXPECTED_REMAINING_MIN)


def test_adding_beyond_budget_is_refused():
    order = new_order()
    extra = Intervention("changement de vérin", Duration(EXTRA_MIN))

    refused = raises(BudgetExceeded, lambda: order.add_intervention(extra))

    assert refused
    assert order.total() == Duration(EXPECTED_TOTAL_MIN)


def test_adding_up_to_budget_is_accepted():
    order = new_order()
    last = Intervention("graissage", Duration(EXPECTED_REMAINING_MIN))

    order.add_intervention(last)

    assert order.total() == Duration(BUDGET_MIN)


def test_closed_order_refuses_intervention():
    order = new_order()
    order.close()
    late = Intervention("contrôle", Duration(INTERVENTIONS_MIN[0]))

    refused = raises(WorkOrderClosedError,
                     lambda: order.add_intervention(late))

    assert refused


def test_closing_emits_event():
    order = new_order()

    order.close()

    expected = WorkOrderClosed(ORDER_ID, Duration(EXPECTED_TOTAL_MIN))
    assert order.events == [expected]


TESTS = [test_total_of_three_interventions, test_remaining_budget,
         test_adding_beyond_budget_is_refused,
         test_adding_up_to_budget_is_accepted,
         test_closed_order_refuses_intervention, test_closing_emits_event]
for test in TESTS:
    test()
    print(f"vert : {test.__name__}")
order = new_order()
print(f"{len(TESTS)} tests réussis")
print(f"Total {order.total().minutes} min, "
      f"reste {order.remaining().minutes} min")
```

# Pièges classiques

> **Piège classique** : ne jamais voir le test rouge. **Copie fautive :** « le code marche, j'écris le test après, il est vert : parfait. » **Diagnostic :** un test sans `assert` est toujours vert. **Correction :** on lance le test avant d'écrire le code, et on lit son échec. Sinon, on met une fois une erreur exprès.

> **Piège n°2** : tester une règle du métier à travers la base de données. **Copie fautive :** « le test crée les tables, insère le bon, puis lit le total. » **Diagnostic :** il est lent, et il échoue si le serveur est arrêté. **Correction :** l'agrégat se teste en mémoire. La base ne sert qu'aux tests de l'adaptateur SQL.

> **Piège n°3** : tester les détails internes. **Copie fautive :** « `assert len(order._interventions) == 3` ». **Diagnostic :** au premier remaniement, le test devient rouge alors que le comportement n'a pas bougé. **Correction :** on passe par les méthodes publiques : `order.total()`.

> **Piège n°4** : oublier la limite. **Copie fautive :** « tests à 360 et 540 min pour un budget de 480. » **Diagnostic :** ils passent avec `>` comme avec `>=`. **Correction :** on teste 480 min tout juste, puis 481 min.

> **Piège n°5** : recopier le calcul du code dans le test. **Copie fautive :** « `assert price(q) == q * RATE + FEE` ». **Diagnostic :** si la formule est fausse, elle l'est des deux côtés, et le test reste vert. **Correction :** on écrit la valeur attendue, calculée à la main : `assert price(3) == 65`.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Remettre un test en ordre

**Difficulté : 1/5**

**Énoncé.** Voici les lignes mélangées d'un test pour un distributeur de boissons :

- **Ligne A.** `assert change == 30`
- **Ligne B.** `machine = VendingMachine(price=70)`
- **Ligne C.** `change = machine.buy(coins=100)`

1. Rangez les lignes, et donnez le nom de chaque bloc.
2. Que vérifie ce test ? Proposez un nom en anglais.
3. Le code de `buy` n'existe pas encore. De quelle couleur est le test ?

**Solution**

1. **L'ordre.** B, préparer ; C, agir ; A, vérifier.
2. **Le comportement.** Le distributeur rend $100 - 70 = 30$ centimes. Un bon nom : `test_buying_returns_the_change`.
3. **La couleur.** Rouge, et c'est ce que l'on veut : le test demande un code qui manque.

## Exercice 2 — Les tests d'une durée

**Difficulté : 2/5**

**Énoncé.** On reprend l'objet-valeur `Duration` et sa liste de tests.

1. Donnez la valeur attendue de chaque test : l'addition de 90 et 150 min ; l'égalité de deux durées de 120 min ; la création d'une durée de $-15$ min.
2. Ajoutez un test pour la somme des trois interventions, 90, 150 et 120 min. De quelle valeur faut-il partir ?

**Solution**

1. **Valeurs attendues.** 240 min ; « égales » ; l'erreur `ValueError`.
2. **La somme.** On part de `Duration(0)`, car ajouter 0 min ne change rien. Le total attendu est $90 + 150 + 120 = 360$ min.

```python run
from dataclasses import dataclass


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self):
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)


def test_durations_add_up():
    total = Duration(90) + Duration(150)

    assert total == Duration(240)


def test_equal_by_value():
    left, right = Duration(120), Duration(120)

    assert left == right and left is not right


def test_negative_duration_is_refused():
    try:
        Duration(-15)
    except ValueError:
        return
    raise AssertionError("une durée négative a été acceptée")


def test_sum_of_three_interventions():
    durations = [Duration(minutes) for minutes in (90, 150, 120)]

    total = sum(durations, Duration(0))

    assert total == Duration(360)


TESTS = (test_durations_add_up, test_equal_by_value,
         test_negative_duration_is_refused, test_sum_of_three_interventions)
for test in TESTS:
    test()
    print("vert :", test.__name__)
```

## Exercice 3 — Trois tests qui ne servent à rien

**Difficulté : 3/5**

**Énoncé.** La fonction `delivery_price(kg)` calcule un prix de livraison : 5 € de base, plus 2 € par kilogramme. Trois tests ont été écrits :

```text
def test_a():
    delivery_price(3)

def test_b():
    assert delivery_price(3) == 5 + 2 * 3

def test_c():
    assert delivery_price(0) == 5
```

1. Que vaut le prix pour 3 kg ?
2. Un développeur se trompe et écrit `5 + 3 * kg`. Quels tests deviennent rouges ?
3. Quel test manque de tout contrôle ? Lequel recopie la formule ? Lequel choisit mal sa valeur ? Réécrivez un seul bon test.

**Solution**

1. **Le prix.** $5 + 2 \times 3 = 11$ €.
2. **Les couleurs.** Le code faux donne $5 + 3 \times 3 = 14$ € pour 3 kg, et 5 € pour 0 kg. Seul `test_b` devient rouge.
3. **Le diagnostic.**
   - **`test_a`.** Il n'a pas d'`assert` : il est vert dès que la fonction s'exécute.
   - **`test_c`.** Avec 0 kg, le prix au kilogramme disparaît du calcul : son erreur est invisible.
   - **`test_b`.** Il a vu cette erreur, mais il recopie la formule. Si le développeur s'était trompé en la comprenant, il aurait écrit la même erreur des deux côtés.

**Le bon test.** `assert delivery_price(3) == 11`, avec 11 calculé à la main d'après le tarif affiché.

```python run
def correct(kg):
    return 5 + 2 * kg


def wrong_rate(kg):
    return 5 + 3 * kg


def test_a(price):
    price(3)


def test_b(price):
    assert price(3) == 5 + 2 * 3


def test_c(price):
    assert price(0) == 5


def test_good(price):
    assert price(3) == 11


def colour(test, price):
    try:
        test(price)
    except AssertionError:
        return "rouge"
    return "vert"


for test in (test_a, test_b, test_c, test_good):
    print(f"{test.__name__:>9} : code juste {colour(test, correct)}, "
          f"code faux {colour(test, wrong_rate)}")
```

## Exercice 4 — Le tarif par paliers

**Difficulté : 3/5**

**Énoncé.** Un transporteur affiche son tarif, pour une masse $m$ en grammes entiers :

- de 1 à 2 000 g : 5 € ;
- de 2 001 à 10 000 g : 9 € ;
- au-delà de 10 000 g : refusé ; 0 g ou moins : refusé.

1. Combien y a-t-il de limites ? Quelles valeurs tester ?
2. Un développeur a écrit `m < 2000` au lieu de `m <= 2000`. Quel test devient rouge ?
3. Les tests à 1 000, 5 000 et 12 000 g auraient-ils vu l'erreur ?

**Solution**

:::: calcul Valeurs de test
- [3] Chaque limite $L$ demande deux tests, $L$ et $L + 1$. Pour $c$ limites :

  $$n = 2\,c$$

- [4] Il y a trois limites : 0, dernier refus en bas ; 2 000, dernier prix à 5 € ; 10 000, dernier prix à 9 €. Donc $c = 3$.
- [2] Les valeurs sont 0 et 1 ; 2 000 et 2 001 ; 10 000 et 10 001.
- [1] Résultat :

  $$n = 6 \text{ tests}$$

::::

**L'erreur `<`.** Pour 2 000 g, le code faux répond 9 € au lieu de 5 € : ce test devient rouge.

**Les tests au milieu.** Non : à 1 000, 5 000 et 12 000 g, les deux écritures répondent la même chose.

![Tarif en escalier : 5 euros jusqu'à 2 000 g, 9 euros jusqu'à 10 000 g, refus au-delà ; six points de test entourent les limites](img/tdo-paliers.svg)

**Sur le graphe.**

- **Paliers.** Le prix ne change qu'aux limites.
- **Points orange.** Les tests, deux par limite.
- **Interprétation.** Tester le milieu d'un palier vérifie le prix, pas l'endroit où il change.

```python run
def make_price(first_limit_included):
    def price(grams):
        if grams <= 0 or grams > 10_000:
            return None
        if first_limit_included:
            light = grams <= 2_000
        else:
            light = grams < 2_000
        return 5 if light else 9
    return price


LIMITS = {0: None, 1: 5, 2_000: 5, 2_001: 9, 10_000: 9, 10_001: None}
MIDDLES = {1_000: 5, 5_000: 9, 12_000: None}
for label, price in (("juste", make_price(True)),
                     ("faux", make_price(False))):
    for name, suite in (("limites", LIMITS), ("milieux", MIDDLES)):
        red = [g for g, expected in suite.items() if price(g) != expected]
        print(f"Code {label}, tests {name} : rouges {red or 'aucun'}")
```

## Exercice 5 — Retrouver la modification fautive

**Difficulté : 3/5**

**Énoncé.** Vendredi, tous les tests étaient verts. Lundi, un test est rouge. Entre les deux, 200 modifications ont été enregistrées. Lancer le test sur une version prend 30 s.

1. Combien de temps faut-il, au pire, pour essayer les 200 versions une par une ?
2. Combien d'essais suffisent par bissection ? Combien de temps ?
3. Que devient ce nombre d'essais avec 400 modifications ?

**Solution**

:::: calcul Essais et durées
- [3] Notons $n$ le nombre de modifications et $\tau$ la durée d'un essai. Une par une, au pire :

  $$t_1 = n\,\tau$$

- [3] Par bissection, il suffit de $k$ essais, avec $2^k \geq n$ :

  $$t_2 = k\,\tau$$

- [2] Une par une : $t_1 = 200 \times 30 = 6\,000$ s, soit 100 min.
- [4] On encadre 200 par deux puissances de 2 : $2^7 = 128 < 200 \leq 256 = 2^8$. Donc $k = 8$.
- [1] Par bissection :

  $$t_2 = 8 \times 30 = 240 \text{ s} = 4 \text{ min}$$

::::

**Avec 400 modifications.** $2^8 = 256 < 400 \leq 512 = 2^9$ : neuf essais. Deux fois plus de modifications, un seul essai de plus.

```python run
SECONDS_PER_RUN = 30


def bisect(count, faulty):
    """Find the first bad version among 1..count; return it and the runs."""
    low, high, runs = 1, count, 0
    while low < high:
        middle = (low + high) // 2
        runs += 1
        if middle >= faulty:             # the test is red here
            high = middle
        else:
            low = middle + 1
    return low, runs


for count in (200, 400):
    results = [bisect(count, faulty) for faulty in range(1, count + 1)]
    found = all(version == index + 1
                for index, (version, _) in enumerate(results))
    worst = max(runs for _, runs in results)
    print(f"{count} modifications : au pire {worst} essais, "
          f"{worst * SECONDS_PER_RUN} s ; toujours trouvée : "
          f"{'oui' if found else 'non'}")
```

## Exercice 6 — Afficher « 1 h 30 » en trois cycles

**Difficulté : 4/5**

**Énoncé.** On veut une fonction `label(minutes)` qui affiche une durée. Voici la liste des tests, dans l'ordre :

- **Test 1.** `label(45)` donne « 45 min » ;
- **Test 2.** `label(90)` donne « 1 h 30 » ;
- **Test 3.** `label(65)` donne « 1 h 05 », avec deux chiffres.

1. Donnez le code le plus simple après chaque cycle.
2. Dressez le tableau des couleurs : une ligne par version du code, une colonne par test.
3. Quel test manque encore ? Écrivez-le, puis dites de quelle couleur il est.

**Solution**

:::: calcul Heures et minutes
- [3] Une durée de $m$ minutes contient $h$ heures pleines et $r$ minutes restantes :

  $$m = 60\,h + r \qquad 0 \leq r < 60$$

- [4] En Python, `h = m // 60` donne le quotient et `r = m % 60` le reste de cette division.
- [2] Pour 90 min : $90 = 60 \times 1 + 30$. Pour 65 min : $65 = 60 \times 1 + 5$.
- [1] Le nombre d'heures et le reste sont donc :

  $$90 \text{ min} = 1 \text{ h } 30 \qquad 65 \text{ min} = 1 \text{ h } 05$$

::::

**Les versions.** La première écrit toujours des minutes. La deuxième ajoute les heures. La troisième écrit le reste sur deux chiffres, avec `:02d`.

![Tableau des couleurs : la version 1 passe le test 1, la version 2 passe les tests 1 et 2, la version 3 passe les trois](img/tdo-matrice.svg)

**Sur le schéma.**

- **Diagonale.** Chaque version fait passer le test écrit juste avant elle.
- **Sous la diagonale.** Tout reste vert : rien n'a été perdu.
- **Interprétation.** À chaque ligne, un seul carré change de couleur. On sait toujours ce que l'on vient d'obtenir.

**Le test oublié.** La limite entre minutes et heures : `label(60)` doit donner « 1 h 00 », et `label(59)` « 59 min ».

Avec la version 3, ces deux tests sont verts tout de suite. On met alors exprès une erreur, `minutes <= 60`, pour voir le premier rougir.

```python run
def version_1(minutes):
    return f"{minutes} min"


def version_2(minutes):
    if minutes < 60:
        return f"{minutes} min"
    return f"{minutes // 60} h {minutes % 60}"


def version_3(minutes):
    if minutes < 60:
        return f"{minutes} min"
    return f"{minutes // 60} h {minutes % 60:02d}"


def sabotaged(minutes):
    if minutes <= 60:                    # deliberate mistake
        return f"{minutes} min"
    return f"{minutes // 60} h {minutes % 60:02d}"


CASES = ((45, "45 min"), (90, "1 h 30"), (65, "1 h 05"),
         (59, "59 min"), (60, "1 h 00"))
for label in (version_1, version_2, version_3, sabotaged):
    colours = ["vert" if label(minutes) == expected else "rouge"
               for minutes, expected in CASES]
    print(f"{label.__name__} : {', '.join(colours)}")
```

## Exercice 7 — Tester un service sans base de données (exercice pivot : doublure de test)

**Difficulté : 5/5**

**Énoncé.** Le service `RecordIntervention` reçoit un dépôt dans son constructeur. Sa méthode `execute` lit le bon, lui ajoute l'intervention, puis le sauvegarde. Le dépôt SQL n'est pas encore écrit : un faux dépôt range les bons dans un dictionnaire et compte les appels à `save`.

Le faux dépôt contient le bon `WO-2026-014`, de budget 480 min, avec deux interventions de 90 et 150 min.

**Rappel.** La racine de l'[agrégat](entites-objets-valeurs-agregats.md) lève une erreur avant de modifier quoi que ce soit.

1. On enregistre 120 min, puis 180 min. Donnez le total et le nombre d'appels à `save` après chaque demande.
2. Démontrez qu'une demande refusée n'est jamais sauvegardée.
3. Écrivez les tests : ajout accepté, ajout refusé, bon clos.
4. Un développeur place `save` avant `add_intervention`. Quel test devient rouge ? Pourquoi le total seul ne suffit-il pas ?

**Solution**

1. **Les deux demandes.**

| Demande | Vérification | Total | Appels à `save` |
|---|---|---|---|
| départ | $90 + 150 = 240$ | 240 min | 0 |
| 120 min | $240 + 120 = 360 \leq 480$ | 360 min | 1 |
| 180 min | $360 + 180 = 540 > 480$, refus | 360 min | 1 |

2. **La preuve.** On suit l'ordre des instructions de `execute`.

::: demonstration

**Données.** `execute` appelle, dans l'ordre, `get`, `add_intervention`, puis `save`. Si $T + d > B$, `add_intervention` lève une erreur. Soit $N$ le nombre d'appels à `save` avant la demande, et $N'$ après.

**On cherche.** Une preuve que $N' = N$ pour une demande refusée.

**Raisonnement.** Démonstration par l'absurde : supposons qu'une demande refusée ait été sauvegardée.

:::: calcul Contradiction sur l'ordre des appels
- [3] `save` a été appelé pendant cette demande. Or il vient après `add_intervention` : celui-ci s'est donc terminé sans erreur.
- [4] Il ne se termine sans erreur que si $T + d \leq B$.
- [4] Mais la demande est refusée, donc $T + d > B$ : c'est une contradiction.
- [1] La supposition est fausse. Le nombre d'appels n'a pas changé :

  $$N' = N$$

::::

**Conclusion.** Une demande refusée ne laisse aucune trace dans le dépôt : aucun appel de plus à `save` (sans unité).

:::

3. **Les tests.** Le programme ci-dessous les contient tous les trois.
4. **L'ordre inversé.** Le test du refus devient rouge : il trouve deux appels à `save` au lieu d'un. Celui du bon clos aussi : un appel au lieu de zéro. Le total, lui, est resté à 360 min : seul le compteur montre la sauvegarde de trop.

```python run
from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

ORDER_ID = "WO-2026-014"
BUDGET_MIN = 480
STARTING_MIN = (90, 150)
ADDED_MIN = 120
EXTRA_MIN = 180
EXPECTED_TOTAL_MIN = 360


class BudgetExceeded(Exception):
    """The intervention would exceed the work order budget."""


class WorkOrderClosedError(Exception):
    """A closed work order accepts no intervention."""


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self) -> None:
        if self.minutes < 0:
            raise ValueError("une durée ne peut pas être négative")

    def __add__(self, other: "Duration") -> "Duration":
        return Duration(self.minutes + other.minutes)


@dataclass(frozen=True)
class Intervention:
    label: str
    duration: Duration


class WorkOrder:
    def __init__(self, work_order_id: str, budget: Duration) -> None:
        self.work_order_id = work_order_id
        self.budget = budget
        self._interventions: list[Intervention] = []
        self._closed = False

    def total(self) -> Duration:
        durations = (item.duration for item in self._interventions)
        return sum(durations, Duration(0))

    def add_intervention(self, intervention: Intervention) -> None:
        if self._closed:
            raise WorkOrderClosedError(self.work_order_id)
        new_total = self.total() + intervention.duration
        if new_total.minutes > self.budget.minutes:
            raise BudgetExceeded(self.work_order_id)
        self._interventions.append(intervention)

    def close(self) -> None:
        self._closed = True


class WorkOrderRepository(Protocol):
    def get(self, work_order_id: str) -> WorkOrder: ...

    def save(self, order: WorkOrder) -> None: ...


class InMemoryWorkOrderRepository:
    """Fake repository for the tests: a dict, plus a count of saves."""

    def __init__(self, *orders: WorkOrder) -> None:
        self._orders = {order.work_order_id: order for order in orders}
        self.save_calls = 0

    def get(self, work_order_id: str) -> WorkOrder:
        return self._orders[work_order_id]

    def save(self, order: WorkOrder) -> None:
        self._orders[order.work_order_id] = order
        self.save_calls += 1


class RecordIntervention:
    """Use case: record an intervention on a work order."""

    def __init__(self, repository: WorkOrderRepository) -> None:
        self._repository = repository

    def execute(self, work_order_id: str, label: str,
                minutes: int) -> None:
        order = self._repository.get(work_order_id)
        order.add_intervention(Intervention(label, Duration(minutes)))
        self._repository.save(order)


def raises(error: type[Exception], action: Callable[[], object]) -> bool:
    try:
        action()
    except error:
        return True
    return False


def prepared_repository() -> InMemoryWorkOrderRepository:
    order = WorkOrder(ORDER_ID, Duration(BUDGET_MIN))
    for minutes in STARTING_MIN:
        order.add_intervention(Intervention("réglage", Duration(minutes)))
    return InMemoryWorkOrderRepository(order)


def test_record_saves_new_total():
    repository = prepared_repository()
    use_case = RecordIntervention(repository)

    use_case.execute(ORDER_ID, "graissage", ADDED_MIN)

    assert repository.get(ORDER_ID).total() == Duration(EXPECTED_TOTAL_MIN)
    assert repository.save_calls == 1


def test_refused_intervention_is_not_saved():
    repository = prepared_repository()
    use_case = RecordIntervention(repository)
    use_case.execute(ORDER_ID, "graissage", ADDED_MIN)

    refused = raises(BudgetExceeded, lambda: use_case.execute(
        ORDER_ID, "changement de vérin", EXTRA_MIN))

    assert refused and repository.save_calls == 1
    assert repository.get(ORDER_ID).total() == Duration(EXPECTED_TOTAL_MIN)


def test_closed_order_is_not_saved():
    repository = prepared_repository()
    repository.get(ORDER_ID).close()
    use_case = RecordIntervention(repository)

    refused = raises(WorkOrderClosedError, lambda: use_case.execute(
        ORDER_ID, "contrôle", ADDED_MIN))

    assert refused and repository.save_calls == 0


TESTS = [test_record_saves_new_total,
         test_refused_intervention_is_not_saved,
         test_closed_order_is_not_saved]
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis, sans base de données")
repository = prepared_repository()
use_case = RecordIntervention(repository)
use_case.execute(ORDER_ID, "graissage", ADDED_MIN)
total = repository.get(ORDER_ID).total().minutes
print(f"Total sauvegardé : {total} min ; appels à save : "
      f"{repository.save_calls}")
refused = raises(BudgetExceeded, lambda: use_case.execute(
    ORDER_ID, "changement de vérin", EXTRA_MIN))
verdict = "refusé" if refused else "accepté"
print(f"Ajout de {EXTRA_MIN} min {verdict} : "
      f"{total} + {EXTRA_MIN} = {total + EXTRA_MIN} min > {BUDGET_MIN} min")
print(f"Appels à save après le refus : {repository.save_calls}")
```
**Ce que cela représente.**

- **Données.** Budget $B = 480$ min, total de départ $T = 240$ min, demandes de 120 et 180 min.
- **Méthode.** Le test vérifie le total rendu par le dépôt, $T = 240 + 120$ min, et le nombre d'appels à `save`, $N = 1$.
- **Résultat.** Après les deux demandes, $T = 360$ min et `save` a été appelé une fois.
- **Interprétation.** Le vrai dépôt pourra venir plus tard : le service est déjà vérifié.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Votre nouveau test est vert dès le premier lancement, avant d'écrire le code. Que faire ?
2. Un test appelle `add`, vérifie, puis appelle `close` et vérifie encore. Quel est le défaut ?
3. Une salle accepte jusqu'à 50 personnes. Quelles sont les deux valeurs à tester ?
4. Parmi 1 000 modifications, une seule est fautive. Combien d'essais suffisent ?
5. Un service envoie un courriel à chaque commande.
   - **Question a.** Pourquoi ne pas envoyer de vrais courriels pendant les tests ?
   - **Question b.** Par quoi remplacer l'envoi ?

**Solution**

1. **Se méfier.** Ce test ne vérifie peut-être rien, ou le comportement existait déjà. À revoir : [Voir le test échouer](#regle-1-ecrire-un-test-et-le-voir-echouer).
2. **Deux actions, donc deux comportements.** On le coupe en deux tests. À revoir : [Préparer, agir, vérifier](#regle-4-preparer-agir-verifier).
3. **50, accepté, et 51, refusé.** À revoir : [Tester aux limites](#regle-5-tester-les-invariants-aux-limites).
4. **Dix, car $2^{10} = 1\,024 \geq 1\,000$.** À revoir : [Le code le plus simple](#regle-2-ecrire-le-code-le-plus-simple).
5. **On isole le service.** À revoir : [Remplacer par une doublure](#regle-6-remplacer-l-infrastructure-par-une-doublure).
   - **Réponse a.** C'est lent, et de vraies personnes les recevraient.
   - **Réponse b.** Un espion : il note les courriels demandés, sans les envoyer.

## L'essentiel

- On écrit le test avant le code, par cycles courts : rouge, vert, remaniement.
- Un test que l'on n'a jamais vu échouer ne prouve rien.
- Au vert, on écrit le code le plus simple ; au remaniement, on range sans changer le comportement.
- Chaque test prépare, agit une seule fois, puis vérifie une valeur calculée à la main.
- Pour une limite, on teste la limite et la valeur juste après :
  - $\boldsymbol{s = L}$
- Pour retrouver une modification fautive, on coupe en deux à chaque essai :
  - $\boldsymbol{2^k \geq n}$
- Un faux dépôt en mémoire remplace la base de données ; le service ne voit pas la différence.
- Image mentale : le détecteur de fumée. On l'essaie avec un peu de fumée avant de lui faire confiance.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Commencer un comportement | un test qui échoue, pour la bonne raison | Règle 1 |
| Faire passer le test | le code le plus simple, puis tous les tests | Règle 2, exercice 6 |
| Retrouver la modification fautive | bissection, $2^k \geq n$ | Règle 2, exercice 5 |
| Améliorer le code | remanier quand tout est vert | Règle 3 |
| Écrire un test lisible | préparer, agir, vérifier | Règle 4, exercice 1 |
| Repérer un test inutile | mettre exprès une erreur dans le code | Exercice 3 |
| Tester une limite $L$ | $L$ et $L + 1$ | Règle 5, exercice 4 |
| Vérifier un refus | `raises(BudgetExceeded, action)` | Règle 5 |
| Tester un cas d'utilisation | faux dépôt en mémoire | Règle 6, exercice 7 |
| Choisir une doublure | factice, bouchon, faux, espion, simulacre | Règle 6 |

# Ressources et liens

## Sources du cours

- [*Testing*, cours *Software Construction*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/03-testing/) : tests écrits d'abord, valeurs aux limites.
- [*Debugging*, cours *Software Construction*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/13-debugging/) : recherche d'une erreur par moitiés.
- [Kent Beck, *Test-Driven Development: By Example* (2002)](https://www.oreilly.com/library/view/test-driven-development/0321146530/)
- [Martin Fowler, « Test Double » : les cinq sortes de doublures](https://martinfowler.com/bliki/TestDouble.html)

## Vidéos et liens

- [Vidéo — LaMaliceCode : tutoriel TDD en Python](https://youtu.be/P9oyYr7uIDc)
- [Vidéo — Delicious Insights : `git bisect`, retrouver l'origine d'une erreur](https://youtu.be/fj2-1v1T_CA)
- [Martin Fowler, « Test Driven Development » : le cycle rouge, vert, remaniement](https://martinfowler.com/bliki/TestDrivenDevelopment.html)
- [Martin Fowler, « Given When Then » : le plan en trois temps d'un test](https://martinfowler.com/bliki/GivenWhenThen.html)
- [Vaughn Vernon, *Implementing Domain-Driven Design* (2013)](https://www.oreilly.com/library/view/implementing-domain-driven-design/9780133039900/)
- [Alistair Cockburn, l'architecture hexagonale (ports et adaptateurs)](https://alistair.cockburn.us/hexagonal-architecture/)
- [Documentation Python : l'instruction assert](https://docs.python.org/fr/3/reference/simple_stmts.html#the-assert-statement)
- [Documentation Python : erreurs et exceptions](https://docs.python.org/fr/3/tutorial/errors.html)
- [Documentation Python : typing et les protocoles](https://docs.python.org/fr/3/library/typing.html#protocols)
