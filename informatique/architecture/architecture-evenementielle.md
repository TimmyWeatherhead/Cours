---
id: Timmy-INF-ARC-EVEN-001
titre: Architecture événementielle, annoncer un fait au lieu d'appeler chacun
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, architecture, événement, file de messages, kafka, saga, idempotence, série géométrique]
metiers: [Applications métier]
ordre: 8
resume: Le client attend une seconde et demie, parce que le serveur envoie un courriel, prévient l'entrepôt et met à jour la comptabilité avant de répondre. Et si l'on annonçait simplement « commande payée » ? Ce cours montre comment publier un fait, le traiter une seule fois même s'il arrive deux fois, annuler proprement une suite d'étapes, et rattraper un retard.
---

> **Fil rouge Architecture des applications** · **Vient de** : [monolithe ou microservices](monolithe-ou-microservices.md), [transactions et accès simultanés](../bases-de-donnees/transactions-acces-simultanes.md) · **Sert à** : [monter en charge](monter-en-charge.md), [observabilité et fiabilité](observabilite-fiabilite.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.08 « Qualité de développement » ; compétence « Réaliser », niveau 3, « AC31.01 : Choisir et implémenter les architectures adaptées »

**À la fin de ce cours, vous saurez :**

- calculer l'attente évitée au client (exercice 1) ;
- distinguer un ordre, un fait et une question (exercice 2) ;
- accepter un affichage en léger retard, et garder l'ordre des messages (exercices 3 et 4) ;
- estimer le temps de rattrapage après une panne (exercice 5) ;
- reconstruire un état à partir de son histoire et neutraliser les doublons (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le panneau d'affichage

Au bureau, on peut téléphoner à chaque collègue pour annoncer une réunion. On peut aussi l'écrire sur le panneau : chacun le lit quand il passe, et un nouveau collègue le lira aussi.

Dans une **architecture événementielle**, un service publie un **événement** : un fait passé, comme « commande 42 payée ». D'autres services le lisent et agissent, chacun à son rythme. Celui qui publie ne sait pas qui écoute.

![À gauche, le service commande appelle trois services l'un après l'autre ; à droite, il publie un événement que trois services lisent chacun à leur rythme](img/evt-appel.svg)

**Sur le schéma.**

- **À gauche.** Le client attend les trois réponses.
- **À droite.** Il attend seulement la publication.
- **Interprétation.** Ajouter un quatrième lecteur ne demande aucune modification du service commande.

::: facile
On écrit une nouvelle sur un panneau.
Chacun la lit quand il peut.
Personne n'attend les autres.
:::

## Une file ou un journal

Deux outils transportent les messages :

| Outil | Le message lu… | Convient à |
|---|---|---|
| file (RabbitMQ, par exemple) | est retiré | un travail à faire une fois : envoyer un courriel |
| journal (Kafka, par exemple) | reste, pendant une durée choisie | plusieurs lecteurs, relire le passé |

Dans un journal, chaque lecteur garde sa position, comme un marque-page. Il peut revenir en arrière et tout relire, par exemple après la correction d'une erreur.

::: facile
Une file ressemble à une pile de tâches.
On prend 1 tâche, elle disparaît.
Un journal ressemble à un livre.
On lit, et la page reste.
:::

## Le journal est découpé en partitions

Un **sujet** (*topic*) regroupe les messages d'un même genre. Pour aller plus vite, on le découpe en **partitions**. L'ordre est garanti **à l'intérieur** d'une partition, et seulement là.

Chaque message porte une **clé**. Deux messages de même clé vont dans la même partition. Avec le numéro de commande pour clé, l'histoire de chaque commande reste dans l'ordre.

![Trois partitions ; les messages de la commande 42 sont tous dans la même, dans l'ordre créée, payée, expédiée](img/evt-partitions.svg)

**Sur le schéma.**

- **Chaque ligne.** Une partition, lue de gauche à droite.
- **Cases orange.** La commande 42 : créée, payée, expédiée.
- **Interprétation.** Trois lecteurs travaillent en parallèle, un par partition, sans mélanger une commande.

::: facile
On répartit les messages sur plusieurs lignes.
Une même commande reste sur la même ligne.
Son histoire garde donc le bon ordre.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| événement | fait passé, qui ne change plus | `CommandePayee` |
| producteur, consommateur | celui qui publie, celui qui lit | commande, courriel |
| retard (*lag*) | messages publiés mais pas encore lus | 1 200 messages |
| idempotent | refaire donne le même résultat | « mettre à 5 » |
| cohérence à terme | les copies se rejoignent après un délai | une vue à jour en 1 s |
| saga | suite d'étapes, chacune avec son annulation | réserver, payer, expédier |

::: facile
Événement : une chose qui s'est passée.
Retard : ce qui reste à lire.
Idempotent : 1 fois ou 2 fois, même résultat.
:::

# Les règles et les outils

## Nommer un fait, au passé

`CommandePayee` est un fait : personne ne peut le refuser. `EnvoyerCourriel` est un ordre : il suppose que l'on sait qui l'exécute. On publie des faits, et chaque lecteur décide de ses actes.

Un bon événement porte un identifiant unique, une date, un type, une version et les données utiles :

```json
{
  "id": "evt-9f31",
  "type": "CommandePayee",
  "version": 1,
  "survenu_le": "2026-03-02T08:30:00Z",
  "commande_id": "42",
  "montant_centimes": 1850
}
```

Le [contrat](contrats-api-openapi.md) d'un événement suit les mêmes règles qu'une API : on ajoute un champ, on n'en retire pas.

## Publier et enregistrer d'un seul geste

Le service enregistre la commande, puis publie l'événement. S'il s'arrête entre les deux, la commande existe et personne ne le sait. Inverser l'ordre crée le défaut contraire.

La solution s'appelle la **boîte d'envoi** (*outbox*). Dans la même transaction, on écrit la commande et une ligne « à publier ». Un petit programme lit cette table et publie. S'il s'arrête, il reprend. Un message peut donc partir deux fois, mais jamais zéro.

## Rendre un traitement idempotent

Les outils garantissent en général « au moins une fois ». Les doublons sont normaux. On écrit donc $f(f(x)) = f(x)$ : appliquer deux fois ne change rien de plus.

$$f(x) = a \quad \text{donne} \quad f(f(x)) = f(x)$$

::: demonstration Fixer est idempotent, ajouter ne l'est pas

**Données.** Deux traitements d'un stock $x$ : « fixer à $a$ », noté $f(x) = a$, et « ajouter $b$ », noté $g(x) = x + b$, avec $b \ne 0$.

**On cherche.** Lequel donne le même résultat une fois ou deux.

**Raisonnement.** Démonstration directe : on applique chaque traitement deux fois.

:::: calcul Appliquer deux fois
- [3] Fixer : $f(f(x)) = f(a) = a$.
- [4] Or $f(x) = a$ aussi. Le second passage ne change rien.
- [3] Ajouter : $g(g(x)) = (x + b) + b = x + 2b$.
- [4] Or $g(x) = x + b$, et $b \ne 0$ : les deux résultats diffèrent.
- [1] Donc :

  $$f(f(x)) = f(x) \quad \text{et} \quad g(g(x)) \ne g(x)$$

::::

**Conclusion.** « Fixer à $a$ » supporte les doublons ; « ajouter $b$ » demande une protection. Le stock s'exprime en unités de produit.

:::

La protection la plus générale consiste à noter l'identifiant de l'événement dans la même transaction que son effet. Si l'identifiant est déjà noté, on passe.

## Rattraper un retard

Un consommateur s'est arrêté. Il reste $B$ messages en attente. Il en arrive $\lambda$ par seconde, et il en traite $\mu$ par seconde, avec $\mu > \lambda$. Le rattrapage dure :

$$t = \frac{B}{\mu - \lambda}$$

::: demonstration La durée du rattrapage

**Données.** Au départ, $B$ messages attendent. Les débits $\lambda$ et $\mu$ sont constants, avec $\mu > \lambda$.

**On cherche.** L'instant $t$ où il ne reste plus rien en attente.

**Raisonnement.** Démonstration directe : on écrit le nombre de messages en attente à l'instant $t$.

:::: calcul Annuler le retard
- [3] En $t$ secondes, il arrive $\lambda\,t$ messages et il en part $\mu\,t$.
- [4] Il en reste $R(t) = B + \lambda\,t - \mu\,t = B - (\mu - \lambda)\,t$.
- [4] On résout $R(t) = 0$. Comme $\mu - \lambda > 0$, on peut diviser.
- [1] On trouve :

  $$t = \frac{B}{\mu - \lambda}$$

::::

**Conclusion.** Le rattrapage dure $B/(\mu - \lambda)$, en secondes. Si $\mu$ dépasse à peine $\lambda$, il devient très long.

**Source.** [Edward Lazowska et ses coauteurs, *Quantitative System Performance*, chapitre 3, université de Washington, 1984](https://homes.cs.washington.edu/~lazowska/qsp/).

:::

## Annuler sans transaction commune

Une commande réserve le stock, encaisse, puis prépare l'envoi, dans trois services. Si le paiement est refusé, il faut libérer le stock. Une **saga** prévoit pour chaque étape son geste inverse.

Certains gestes ne s'effacent pas : un courriel parti ne revient pas. On envoie alors un second courriel. On place ces étapes à la fin.

## Séparer l'écriture et la lecture

Le service commande écrit des lignes détaillées. La page « meilleures ventes » veut un classement tout prêt. On garde donc une seconde forme des données, faite pour la lecture, et mise à jour par les événements. Cette séparation porte le sigle **CQRS** (*Command Query Responsibility Segregation*).

On peut aller plus loin et garder **seulement les événements** : l'état se recalcule en les relisant. On parle d'*event sourcing*. C'est précieux pour un compte ou un stock, où l'histoire compte autant que le résultat. C'est trop lourd pour une page de contact.

**Données personnelles.** Un journal ne s'efface pas facilement, alors qu'une personne peut demander l'effacement de ses données. On publie un identifiant, et le nom reste dans la base du service.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Monolithe ou microservices<br/>(BAC+3)"] --> B["Architecture événementielle<br/>(BAC+3)"]
    B --> C["Monter en charge<br/>(BAC+3)"]
    B --> D["Observabilité<br/>(BAC+3)"]
```

Les événements relâchent les liens entre services. Ils rendent aussi le trajet d'une commande plus difficile à suivre : l'[observabilité](observabilite-fiabilite.md) devient indispensable.

# Exemple travaillé

**Une commande, trois services, un paiement refusé.** Les étapes sont : réserver le stock, encaisser, préparer l'envoi.

**Étape 1, écrire chaque étape et son inverse.** Réserver / libérer. Encaisser / rembourser. Préparer / annuler l'envoi.

**Étape 2, avancer.** À chaque réussite, on note l'étape.

**Étape 3, échouer proprement.** Au premier refus, on exécute les inverses des étapes réussies, **de la dernière à la première**.

**Étape 4, vérifier.** Après un échec, le stock est revenu à sa valeur de départ et rien n'est encaissé.

```python run
state = {"stock": 5, "encaissé": 0, "envois": 0}


def add(name, amount):
    def step():
        state[name] += amount
    return step


def refused():
    raise RuntimeError("paiement refusé")


def saga(steps):
    """Run each step; on failure, undo the finished ones backwards."""
    done = []
    for name, action, undo in steps:
        try:
            action()
        except RuntimeError as error:
            print(" ", name, ":", error)
            for old_name, old_undo in reversed(done):
                old_undo()
                print("  annulation de", old_name)
            return "annulée"
        done.append((name, undo))
        print(" ", name, ": fait")
    return "confirmée"


for pay in (add("encaissé", 18), refused):
    result = saga([
        ("réserver", add("stock", -3), add("stock", 3)),
        ("encaisser", pay, add("encaissé", -18)),
        ("préparer", add("envois", 1), add("envois", -1))])
    print("commande", result, state)
```

# Pièges classiques

> **Piège classique** : tout passer en événements. **Copie fautive :** « Même la lecture du prix passe par le bus. » **Diagnostic :** le client a besoin de la réponse maintenant. **Correction :** un appel direct pour une question, un événement pour un fait.

> **Piège n°2** : supposer que chaque message arrive une fois. **Copie fautive :** « L'outil garantit la livraison. » **Diagnostic :** il garantit « au moins une fois ». **Correction :** un traitement idempotent.

> **Piège n°3** : oublier la clé. **Copie fautive :** « Je publie sans clé, ça répartit mieux. » **Diagnostic :** « expédiée » arrive avant « payée ». **Correction :** le numéro de commande pour clé.

> **Piège n°4** : laisser un message bloquer la file. **Copie fautive :** « Il échoue, on réessaie sans fin. » **Diagnostic :** un seul message mal formé arrête tous les suivants. **Correction :** après quelques essais, le ranger dans une file à part et prévenir quelqu'un.

> **Piège n°5** : décider sur une vue en retard. **Copie fautive :** « La page dit qu'il en reste un, je le vends. » **Diagnostic :** la vue date d'une seconde. **Correction :** la décision se prend dans le service qui possède la donnée.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une seconde et demie

**Difficulté : 1/5**

**Énoncé.** Après un paiement, le serveur envoie un courriel (800 ms), prévient l'entrepôt (300 ms) et met à jour la comptabilité (400 ms). Il répond ensuite au client.

1. Combien de temps le client attend-il pour ces trois tâches ?
2. Le serveur publie un événement en 20 ms, puis répond. Combien attend-il ?
3. Le service de courriel est en panne pendant une heure. Que se passe-t-il dans chaque cas ?

**Solution**

1. **1 500 ms.** $800 + 300 + 400$.
2. **20 ms.** Les trois tâches se font ensuite.
3. **Avec des appels directs**, le paiement échoue ou attend. **Avec un événement**, la commande passe, et les courriels partent une heure plus tard.

## Exercice 2 — Ordre, fait ou question ?

**Difficulté : 2/5**

**Énoncé.** Classez ces messages, puis corrigez ceux qui se présentent mal comme des événements : `StockEpuise`, `EnvoyerFacture`, `QuelEstLePrix`, `CommandeAnnulee`, `MettreAJourClient`.

**Solution**

- **Faits :** `StockEpuise`, `CommandeAnnulee`.
- **Ordres :** `EnvoyerFacture`, `MettreAJourClient`. On publie plutôt `CommandePayee` et `AdresseClientChangee`.
- **Question :** `QuelEstLePrix`. On garde un appel direct, avec une réponse.

## Exercice 3 — La vue en retard

**Difficulté : 2/5**

**Énoncé.** La page « Mes commandes » lit une vue mise à jour par événements, avec 2 s de retard. Une cliente valide sa commande et ouvre la page aussitôt.

1. Que voit-elle ? Que risque-t-elle de faire ?
2. Proposez deux solutions.

**Solution**

1. **Une liste sans sa commande.** Elle risque de commander une seconde fois.
2. **Afficher la confirmation avec les données que l'on vient d'écrire**, sans relire la vue. **Ou lire la base d'écriture** pour ses propres commandes pendant quelques secondes. Un message « votre commande apparaîtra dans un instant » aide aussi.

## Exercice 4 — Expédiée avant d'être payée

**Difficulté : 3/5**

**Énoncé.** Un sujet a trois partitions. Sans clé, les messages vont tour à tour dans chacune. Le consommateur de la première est lent.

1. Montrez comment « commande 42 expédiée » peut être lue avant « commande 42 payée ».
2. Que change la clé ?
3. Une cliente professionnelle passe la moitié des commandes, et l'on choisit l'identifiant du client pour clé. Quel est le défaut ?

**Solution**

1. **« Payée » va dans la partition 1**, lente. **« Expédiée » va dans la partition 2**, rapide. La seconde est lue en premier.
2. **Les deux messages vont dans la même partition.** Un seul consommateur les lit, dans l'ordre.
3. **Une partition reçoit la moitié du travail.** Les deux autres attendent. Le numéro de commande répartit mieux, et suffit pour l'ordre voulu.

## Exercice 5 — Après une demi-heure d'arrêt

**Difficulté : 3/5**

**Énoncé.** Il arrive 50 messages par seconde. Le consommateur en traite 80 par seconde. Il s'arrête 30 min.

1. Combien de messages attendent au redémarrage ?
2. Combien de temps dure le rattrapage ?
3. On lance trois consommateurs au lieu d'un. Que devient la durée ? Quelle condition faut-il sur les partitions ?

**Solution**

1. **90 000.** $50 \times 30 \times 60$.
2. **50 min.** $90\,000/(80 - 50) = 3\,000$ s.
3. **7 min 54 s.** $90\,000/(240 - 50) \approx 474$ s. Il faut au moins trois partitions : un consommateur de plus que de partitions resterait sans travail.

![Messages en attente : montée à 90 000 pendant 30 minutes, puis descente en 50 minutes avec un consommateur ou en 8 minutes avec trois](img/evt-ex-retard.svg)

**Sur le graphe.**

- **Partie qui monte.** Rien n'est lu pendant l'arrêt.
- **Descente orange.** Un consommateur gagne 30 messages par seconde.
- **Descente verte.** Trois consommateurs en gagnent 190.
- **Interprétation.** La marge $\mu - \lambda$ fixe la durée, et non le débit $\mu$ seul.

## Exercice 6 — Rejouer l'histoire d'un stock

**Difficulté : 4/5**

**Énoncé.** Le stock de farine n'est pas enregistré. On garde seulement ses événements, en kilogrammes : livraison 50, sortie 12, sortie 8, correction d'inventaire −1, livraison 25, sortie 20.

1. Quel est le stock final ? Et après le quatrième événement ?
2. Un an plus tard, il y a 200 000 événements. Comment lire vite le stock ?
3. On découvre que la « sortie 8 » valait 3. Modifie-t-on l'événement ?

**Solution**

1. **34 kg, et 29 kg.**

```python run
from itertools import accumulate

EVENTS = [("livraison", 50), ("sortie", 12), ("sortie", 8),
          ("correction", -1), ("livraison", 25), ("sortie", 20)]


def apply(stock, event):
    kind, amount = event
    return stock - amount if kind == "sortie" else stock + amount


history = list(accumulate(EVENTS, apply, initial=0))
print("histoire :", history)
print("après 4 événements :", history[4], "| final :", history[-1])

snapshot = history[4]                 # photo taken after 4 events
replayed = snapshot
for event in EVENTS[4:]:
    replayed = apply(replayed, event)
print("depuis la photo :", replayed, "avec", len(EVENTS[4:]), "événements")
fixed = apply(history[-1], ("correction", 5))
print("après correction :", fixed)
```

2. **Avec une photo de l'état**, prise régulièrement. On part de la dernière photo et on rejoue seulement la suite.
3. **Non.** Un fait publié ne change pas. On ajoute une correction de $+5$ kg. L'histoire montre alors l'erreur et sa réparation.

## Exercice 7 — Combien de doublons ? (exercice pivot : série géométrique)

**Difficulté : 5/5**

**Énoncé.** Le consommateur traite un message, puis envoie un accusé de réception. L'accusé se perd avec la probabilité $p$. Dans ce cas, le message est livré de nouveau, et ainsi de suite.

**Rappel.** Le cours [suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md) donne, pour $0 \le p < 1$, la limite de la somme $1 + p + p^2 + \dots + p^n$ : elle vaut $\dfrac{1}{1 - p}$.

1. Quelle est la probabilité d'une deuxième livraison ? D'une troisième ?
2. Démontrez le nombre moyen de livraisons par message.
3. Avec $p = 2$ % et 100 000 commandes, combien de livraisons en trop ?
4. Chaque livraison retire 1 du stock. Écrivez un consommateur qui supporte les doublons.

**Solution**

1. **$p$, puis $p^2$.** Il faut perdre un accusé, puis deux.

::: demonstration

**Données.** Les pertes d'accusé sont indépendantes, de probabilité $p$, avec $0 \le p < 1$.

**On cherche.** Le nombre moyen $E$ de livraisons d'un message.

**Raisonnement.** Démonstration directe : on additionne les chances de chaque livraison.

:::: calcul Additionner les livraisons
- [3] La première livraison a toujours lieu : elle compte pour 1.
- [3] La livraison numéro $k + 1$ a lieu si $k$ accusés de suite se sont perdus : probabilité $p^k$.
- [4] En moyenne, elle ajoute donc $p^k$ livraison. On additionne : $E = 1 + p + p^2 + p^3 + \dots$
- [4] C'est une série géométrique de raison $p < 1$ : elle converge.
- [1] Sa somme vaut :

  $$E = \frac{1}{1 - p}$$

::::

**Conclusion.** Chaque message est livré $1/(1 - p)$ fois en moyenne (sans unité). Dès que $p > 0$, il y a des doublons.

:::

2. **Une vérification.** Pour $p = 0$, on trouve $E = 1$ : aucun doublon.

3. **Environ 2 041.** $E = 1/0{,}98 \approx 1{,}0204$. Sans protection, le stock serait faux de 2 041 articles.

4. **On note l'identifiant avec l'effet**, dans la même transaction :

```python run
import random

random.seed(7)
ORDERS, LOSS = 100_000, 0.02


def deliveries():
    """How many times one message arrives."""
    count = 1
    while random.random() < LOSS:        # the receipt is lost
        count += 1
    return count


naive_stock = safe_stock = 200_000
seen, total = set(), 0
for order in range(ORDERS):
    for _ in range(deliveries()):
        total += 1
        naive_stock -= 1
        if order not in seen:            # same transaction as below
            seen.add(order)
            safe_stock -= 1

print("livraisons en trop, simulées :", total - ORDERS)
print("livraisons en trop, calculées :",
      round(ORDERS / (1 - LOSS) - ORDERS))
print("stock attendu :", 200_000 - ORDERS)
print("protégé :", safe_stock, "| sans protection :", naive_stock)
```

**Ce que cela représente.**

- **Données.** La probabilité de perte $p$ et le nombre de messages $N$.
- **Méthode.** On calcule $E = 1/(1 - p)$, puis les doublons $N\,(E - 1)$.
- **Résultat.** $N\,(E - 1) \approx 2\,041$ pour $p = 2$ % et $N = 100\,000$.
- **Interprétation.** Le doublon est un cas ordinaire. On le prévoit dans le code, sans attendre de le voir.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Qu'est-ce qu'un événement ?
2. Quelle différence y a-t-il entre une file et un journal ?
3. Comment garder l'ordre des messages d'une commande ?
4. Que fait une saga quand une étape échoue ?
5. Vous voulez enregistrer la commande et la ligne « à publier » ensemble, ou pas du tout. Quel outil utilisez-vous, et quel cours l'explique ?

**Solution**

1. **Un fait passé, publié pour ceux que cela intéresse.** À revoir : [Le panneau d'affichage](#le-panneau-d-affichage).
2. **La file retire le message lu, le journal le garde.** À revoir : [Une file ou un journal](#une-file-ou-un-journal).
3. **Avec le numéro de commande pour clé.** À revoir : [Le journal est découpé en partitions](#le-journal-est-decoupe-en-partitions).
4. **Elle annule les étapes réussies, de la dernière à la première.** À revoir : [Annuler sans transaction commune](#annuler-sans-transaction-commune).
5. **Une transaction de la base.** À revoir : [transactions et accès simultanés](../bases-de-donnees/transactions-acces-simultanes.md).

## L'essentiel

- On publie un fait au passé, chacun réagit à son rythme.
- L'ordre est garanti dans une partition, grâce à la clé.
- Un message peut arriver deux fois : le traitement doit le supporter.
- La boîte d'envoi réunit l'enregistrement et la publication.
- Une saga prévoit l'inverse de chaque étape.
- Deux formules :
  - $\boldsymbol{t = \dfrac{B}{\mu - \lambda}}$ pour rattraper un retard
  - $\boldsymbol{E = \dfrac{1}{1 - p}}$ pour le nombre moyen de livraisons
- Image mentale : le panneau d'affichage. On y écrit une fois, chacun lit quand il passe.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Répondre vite au client | publier, puis traiter après | Exercice 1 |
| Savoir s'il faut un appel ou un événement | une question ou un fait ? | Nommer un fait |
| Ne perdre aucun événement | la boîte d'envoi | Publier et enregistrer |
| Supporter les doublons | noter l'identifiant avec l'effet | Exercice 7 |
| Rattraper un retard | augmenter $\mu - \lambda$ | Exercice 5 |
| Annuler une suite d'étapes | une saga | Exemple travaillé |
| Garder toute l'histoire | des événements et des photos de l'état | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Hector Garcia-Molina et Kenneth Salem, *Sagas*, université de Princeton, 1987](https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf) : une suite de transactions et leurs annulations.
- [Apache Kafka, introduction](https://kafka.apache.org/intro) : sujets, partitions, clés et consommateurs.
- [Leslie Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System*, 1978](https://lamport.azurewebsites.net/pubs/time-clocks.pdf) : ce que veut dire « avant » entre plusieurs machines.
- [Edward Lazowska et ses coauteurs, *Quantitative System Performance*, université de Washington, 1984](https://homes.cs.washington.edu/~lazowska/qsp/) : débits et files d'attente.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Microsoft, le modèle CQRS](https://learn.microsoft.com/fr-fr/azure/architecture/patterns/cqrs) : séparer l'écriture et la lecture, avec les précautions.
- [Vidéos : architecture événementielle et Kafka (YouTube)](https://www.youtube.com/results?search_query=architecture+evenementielle+kafka+cours)
