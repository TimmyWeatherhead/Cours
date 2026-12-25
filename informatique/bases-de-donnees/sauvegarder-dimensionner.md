---
id: Timmy-INF-BDD-EXPL-001
titre: Sauvegarder et dimensionner une base de données
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, base de données, sauvegarde, restauration, performance, capacité, loi de Little, file d'attente]
metiers: [Bases de données, Maintenance]
ordre: 7
resume: Les sauvegardes tournent chaque nuit depuis deux ans, personne n'en a jamais relu une. Le jour de la panne, le fichier est vide. Ce cours montre comment choisir ce que l'on accepte de perdre, vérifier que l'on sait repartir, et prévoir le jour où la base sera trop petite.
---

> **Fil rouge Bases de données** · **Vient de** : [protéger une base](proteger-une-base.md), [répartir une base](repartir-une-base.md) · **Sert à** : [maintenance prévisionnelle](../../conception-industrielle/fil-3-acquisition-et-integration/maintenance-previsionnelle.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 3, « AC34.04 : Mettre en production et optimiser le système de gestion de données de l'entreprise »

**À la fin de ce cours, vous saurez :**

- fixer une perte et une durée d'arrêt acceptables (exercice 1) ;
- juger un plan de sauvegarde (exercices 2 et 5) ;
- lire une mesure de performance sans vous tromper (exercice 3) ;
- prévoir la date où un disque sera plein (exercice 4) ;
- calculer un nombre de connexions et une charge limite (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Deux questions avant toute sauvegarde

On ne commence pas par choisir un outil. On pose deux questions au responsable du service.

- **Combien de travail peut-on perdre ?** Une journée de saisie, cinq minutes, rien du tout ?
- **Combien de temps peut-on rester arrêté ?** Une minute, une heure, deux jours ?

Un site de réservation et une archive de plans n'ont pas les mêmes réponses. Chaque minute gagnée a un prix.

![Frise : sauvegarde à 2 h, panne à 15 h, reprise à 17 h 26 ; 13 heures de travail sont en danger](img/sau-perte.svg)

**Sur le schéma.**

- **Zone orange.** Le travail fait depuis la dernière sauvegarde.
- **Zone rouge.** La durée d'arrêt, jusqu'à la reprise.
- **Interprétation.** La première dépend de la fréquence des copies. La seconde dépend de la vitesse de restauration.

::: facile
On choisit d'abord ce qu'on accepte de perdre.
On choisit ensuite la durée d'arrêt acceptable.
L'outil vient après.
:::

## Une copie n'est pas une sauvegarde

Une [réplique](repartir-une-base.md) suit la base à la seconde près. Elle protège d'une machine cassée. Mais si quelqu'un efface une table par erreur, la réplique l'efface aussi, une seconde plus tard. Une sauvegarde garde **le passé**, à l'abri de l'erreur d'aujourd'hui.

::: facile
La réplique copie tout, même les erreurs.
La sauvegarde garde l'état d'hier.
Il faut souvent les 2.
:::

## Une base ralentit d'un coup

Une base chargée à moitié répond vite. À 80 %, elle répond encore. À 95 %, elle semble en panne. L'attente ne grandit pas en ligne droite : elle s'envole près de la limite. Prévoir la capacité consiste à rester loin de cette zone.

::: facile
Une base très occupée fait la queue.
Près de 100 %, la queue devient très longue.
On garde donc une marge.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| perte maximale (*RPO*) | durée de travail que l'on accepte de perdre | 5 min |
| arrêt maximal (*RTO*) | durée d'arrêt que l'on accepte | 2 h |
| sauvegarde complète | copie de toute la base à un instant | chaque nuit à 2 h |
| journal | suite des changements, dans l'ordre | un fichier toutes les 5 min |
| latence | temps de réponse d'une requête | 25 ms |
| débit | nombre de requêtes par seconde | 400 |
| centile 95 | valeur que 95 % des requêtes ne dépassent pas | 40 ms |

::: facile
Latence : le temps d'une réponse.
Débit : le nombre de réponses par seconde.
Journal : la liste des changements.
:::

# Les règles et les outils

## Copier la base et son journal

Une base écrit chaque changement dans un **journal**, avant de modifier ses tables. PostgreSQL le nomme WAL (*write-ahead log*, journal écrit d'avance). On combine deux copies :

- une **sauvegarde complète**, chaque nuit ou chaque semaine ;
- le **journal**, envoyé ailleurs en continu.

Pour restaurer, on remet la copie complète, puis on rejoue le journal. On peut s'arrêter à un instant choisi, par exemple à 14 h 59, juste avant l'ordre malheureux.

## Trois copies, deux supports, une hors ligne

![La base en service, une copie sur une autre machine pour repartir vite, et une copie hors ligne sur un autre support](img/sau-copies.svg)

**Sur le schéma.**

- **Copie 2.** Proche et rapide. Elle sert neuf fois sur dix.
- **Copie 3.** Déconnectée. Un logiciel de rançon ne peut pas l'atteindre.
- **Interprétation.** Deux copies sur le même disque tombent ensemble. Le nombre compte moins que la séparation.

La CNIL (Commission nationale de l'informatique et des libertés) recommande cette règle « 3, 2, 1 », ainsi que des essais réguliers de restauration.

## Restaurer pour de vrai

Une sauvegarde non testée est un espoir. L'essai se fait tout seul, chaque semaine :

1. restaurer sur une machine vide ;
2. compter les lignes de quelques tables, et comparer à la veille ;
3. chercher la ligne la plus récente ;
4. mesurer la durée totale, et la noter ;
5. prévenir une personne si une étape échoue, ou si l'essai n'a pas eu lieu.

## Compter les requêtes présentes

Combien de requêtes sont en cours au même instant ? La **loi de Little** répond avec deux mesures faciles. $L$ est le nombre moyen de requêtes présentes, $\lambda$ le débit, $W$ la durée moyenne :

$$L = \lambda \, W$$

![Les requêtes arrivent à 400 par seconde, restent 0,025 seconde, et 10 sont présentes en moyenne](img/sau-little.svg)

**Sur le schéma.**

- **Flèches.** Autant d'arrivées que de départs.
- **Points.** Les requêtes en cours à un instant donné.
- **Interprétation.** Il faut environ dix connexions occupées, et non 400.

::: demonstration La loi de Little

**Données.** On observe la base pendant une durée $T$. Elle est vide au début et à la fin. $N$ requêtes passent. La requête $i$ reste une durée $w_i$.

**On cherche.** Le lien entre le nombre moyen de requêtes présentes $L$, le débit $\lambda = N/T$ et la durée moyenne $W$.

**Raisonnement.** Démonstration directe : on compte de deux façons le temps total passé par toutes les requêtes.

:::: calcul Compter deux fois
- [3] Requête par requête, le temps total est $w_1 + \dots + w_N = N\,W$.
- [4] Instant par instant, il y a $L$ requêtes présentes en moyenne pendant $T$ : le même total vaut $L\,T$.
- [4] Les deux comptes sont égaux : $L\,T = N\,W$.
- [1] On divise par $T$ :

  $$L = \frac{N}{T}\,W = \lambda \, W$$

::::

**Conclusion.** Le nombre moyen de requêtes présentes (sans unité) est le débit multiplié par la durée moyenne. Aucune hypothèse sur l'ordre ou le hasard n'est nécessaire.

**Source.** [John Little, *Little's Law as Viewed on Its 50th Anniversary*, 2011, copie de l'université du Massachusetts](https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf).

:::

## Mesurer avant de promettre

Un essai de charge utile respecte quatre règles.

- **Les vraies requêtes**, dans les vraies proportions.
- **Un volume réaliste.** Une base de test qui tient en mémoire ment sur le disque.
- **Une période de chauffe**, que l'on retire des résultats.
- **Un seul changement à la fois**, et plusieurs essais.

L'outil `pgbench`, livré avec PostgreSQL, rejoue un scénario avec un nombre choisi de clients.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Protéger une base<br/>(BAC+2)"] --> C["Sauvegarder et dimensionner<br/>(BAC+3)"]
    B["Répartir une base<br/>(BAC+3)"] --> C
    C --> D["Maintenance prévisionnelle<br/>(conception industrielle)"]
```

[Répartir](repartir-une-base.md) évite l'arrêt quand une machine tombe. Sauvegarder permet de revenir en arrière. La même démarche sert à l'atelier : la [maintenance prévisionnelle](../../conception-industrielle/fil-3-acquisition-et-integration/maintenance-previsionnelle.md) suit une mesure et agit avant la limite.

# Exemple travaillé

**Panne à 15 h : que perd-on, et quand repart-on ?** Une base de 200 Go est sauvegardée chaque nuit à 2 h. La lecture d'une sauvegarde se fait à 100 Mo/s. Rejouer le journal va huit fois plus vite que le temps réel. Il faut 15 minutes pour comprendre la panne et décider.

**Étape 1, sans journal.** On retrouve l'état de 2 h. On perd **13 heures** de travail.

**Étape 2, avec un journal copié toutes les 5 minutes.** On perd au plus **5 minutes**.

**Étape 3, remettre la copie complète.**

$$\frac{200\,000 \text{ Mo}}{100 \text{ Mo/s}} = 2\,000 \text{ s} \approx 33 \text{ min}$$

**Étape 4, rejouer le journal.** Treize heures de journal demandent $13 \times 60/8 = 97{,}5$ min.

**Étape 5, le total.** $15 + 33{,}3 + 97{,}5 \approx 146$ min, soit **2 h 26**. Le service attendait 2 h au plus.

**Étape 6, corriger.** Une seconde sauvegarde à midi réduit le journal à 3 h, donc à 22,5 min. Le total descend à 71 min. L'objectif est tenu.

```python run
SIZE_MB = 200_000
READ_MB_PER_S = 100
REPLAY_SPEED = 8          # times faster than real time
DECISION_MIN = 15
FAILURE_HOUR = 15


def outage_minutes(backup_hour):
    copy = SIZE_MB / READ_MB_PER_S / 60
    replay = (FAILURE_HOUR - backup_hour) * 60 / REPLAY_SPEED
    return DECISION_MIN + copy + replay


for backup_hour in (2, 12):
    minutes = round(outage_minutes(backup_hour))
    verdict = "tenu" if minutes <= 120 else "dépassé"
    print(f"sauvegarde à {backup_hour} h : arrêt de {minutes // 60} h",
          f"{minutes % 60:02d}, objectif de 2 h {verdict}")
```

# Pièges classiques

> **Piège classique** : ne jamais restaurer. **Copie fautive :** « Le message de réussite arrive chaque nuit. » **Diagnostic :** le fichier peut être vide, coupé ou chiffré avec une clé perdue. **Correction :** un essai complet et automatique, avec un compte de lignes.

> **Piège n°2** : tout garder au même endroit. **Copie fautive :** « J'ai trois copies sur le serveur. » **Diagnostic :** un incendie ou un pirate les prend toutes. **Correction :** une copie ailleurs, et une hors ligne.

> **Piège n°3** : ouvrir plus de connexions pour aller plus vite. **Copie fautive :** « C'est lent, je passe de 40 à 1 000 connexions. » **Diagnostic :** les requêtes se disputent les mêmes processeurs et les mêmes disques. **Correction :** une file courte devant peu de connexions, et des [requêtes plus rapides](index-requetes-rapides.md).

> **Piège n°4** : juger sur la moyenne. **Copie fautive :** « 119 ms en moyenne, c'est correct. » **Diagnostic :** presque tout le monde attend 20 ms, et certains 2 s. **Correction :** regarder la médiane et le centile 95 ou 99.

> **Piège n°5** : oublier la clé. **Copie fautive :** « Les sauvegardes sont chiffrées, tout est en sécurité. » **Diagnostic :** la clé était sur le serveur perdu. **Correction :** une clé gardée à part, et utilisée pendant les essais.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quel objectif ?

**Difficulté : 1/5**

**Énoncé.** Proposez une perte maximale et un arrêt maximal, avec une raison.

1. Les plans archivés de machines vendues.
2. Les commandes d'un site marchand.
3. Les mesures d'un four, aussi gardées un jour dans l'automate.

**Solution**

1. **Un jour et une semaine.** Peu de changements, peu d'urgence.
2. **Quelques secondes et quelques minutes.** Une commande payée puis perdue est un litige. On combine réplique et journal.
3. **Un jour et une journée.** L'automate garde une copie : on la relit après la reprise. L'arrêt doit rester plus court que cette réserve.

Ces réponses se discutent. L'important est de les faire écrire par le service, et non par l'informatique seule.

## Exercice 2 — Trois plans à juger

**Difficulté : 2/5**

**Énoncé.** Trouvez la faiblesse de chaque plan.

1. Une réplique en direct dans une autre ville, rien d'autre.
2. Une copie chaque nuit sur un disque branché en permanence au serveur.
3. Une copie par mois sur bande, dans un coffre.

**Solution**

1. **Pas de passé.** Une suppression par erreur est recopiée aussitôt.
2. **Pas de séparation.** La foudre, le vol ou un logiciel de rançon atteint les deux.
3. **Perte trop grande.** On peut perdre un mois de travail.

Réunis, les trois plans se complètent assez bien.

## Exercice 3 — La moyenne qui ne décrit personne

**Difficulté : 3/5**

**Énoncé.** Sur 100 requêtes, 95 durent 20 ms et 5 durent 2 000 ms.

1. Calculez la moyenne.
2. Donnez la médiane, le centile 95 et le centile 99.
3. Une page lance 20 requêtes indépendantes. Quelle est la probabilité qu'une au moins soit lente ?

**Solution**

1. **119 ms**, car $(95 \times 20 + 5 \times 2\,000)/100 = 11\,900/100$.
2. **20 ms, 20 ms et 2 000 ms.** On range les durées : la 50e et la 95e valent 20, la 99e vaut 2 000. Le centile 95 passe juste à côté du problème.

![Deux barres, 95 réponses à 20 ms et 5 à 2 000 ms ; la moyenne de 119 ms tombe dans un vide](img/sau-ex-moyenne.svg)

**Sur le graphe.**

- **Barre verte.** Le cas courant.
- **Barre rouge.** Rare, et cent fois plus long.
- **Interprétation.** La moyenne tombe entre les deux, là où il n'y a personne.

3. **64 %**, car $1 - 0{,}95^{20} \approx 0{,}64$. Une lenteur rare pour la base devient courante pour l'utilisateur.

## Exercice 4 — Le jour où le disque sera plein

**Difficulté : 3/5**

**Énoncé.** Un disque de 200 Go contient 120 Go. On veut une alerte à 160 Go.

1. La base grandit de 3 Go par semaine. Quand arrivent l'alerte et le disque plein ?
2. Elle grandit plutôt de 2 % par semaine. Mêmes questions.
3. Commander et installer un disque demande dix semaines. L'alerte est-elle bien placée ?

**Solution**

1. **13 semaines et 27 semaines**, car $40/3 \approx 13{,}3$ et $80/3 \approx 26{,}7$.

:::: calcul Croissance de 2 % par semaine
- [3] Après $n$ semaines, le volume est $120 \times 1{,}02^n$.
- [4] On cherche $1{,}02^n = 160/120$, donc $n = \dfrac{\ln(160/120)}{\ln 1{,}02}$.
- [2] On trouve $n \approx 14{,}5$ pour l'alerte.
- [1] Pour le disque plein :

  $$n = \frac{\ln(200/120)}{\ln 1{,}02} \approx 25{,}8$$

::::

2. **14,5 et 25,8 semaines.**
3. **De justesse.** Entre l'alerte et le disque plein, il reste $25{,}8 - 14{,}5 = 11{,}3$ semaines. Une alerte sur la **date prévue** est plus utile qu'une alerte sur le pourcentage.

## Exercice 5 — Garder longtemps sans tout garder

**Difficulté : 4/5**

**Énoncé.** On garde sept sauvegardes quotidiennes. Une erreur de programme fausse des prix. On la découvre dix jours plus tard.

1. Que contient la plus ancienne sauvegarde ?
2. On garde désormais 7 copies quotidiennes, 4 hebdomadaires et 12 mensuelles. Combien de copies ? Jusqu'où remonte-t-on ?
3. Chaque copie occupe 200 Go. Comparez avec une copie par jour pendant un an.
4. Peut-on simplement remettre la base d'il y a dix jours ?

**Solution**

1. **Des prix déjà faux.** Elle date de sept jours, l'erreur de dix.
2. **23 copies, environ un an.**
3. **4,6 To au lieu de 73 To**, car $23 \times 0{,}2 = 4{,}6$ et $365 \times 0{,}2 = 73$.
4. **Non.** On perdrait dix jours de vraies commandes. On restaure l'ancienne copie **à côté**, on lit les bons prix, puis on corrige la base en service.

## Exercice 6 — Combien de connexions ?

**Difficulté : 4/5**

**Énoncé.** Une base traite 400 requêtes par seconde, de 25 ms en moyenne.

1. Combien de requêtes sont présentes en moyenne ?
2. En période de pointe, le débit triple. Et la durée reste la même. Que devient ce nombre ?
3. Pendant la pointe, un verrou fait passer la durée à 500 ms. Que devient-il ?
4. Le programme ouvre au plus 40 connexions. Que se passe-t-il ?

**Solution**

1. **Dix**, car $400 \times 0{,}025 = 10$.
2. **Trente**, car $1\,200 \times 0{,}025 = 30$.
3. **Six cents**, car $1\,200 \times 0{,}5 = 600$.
4. **Les 40 connexions sont toutes prises.** Le débit tombe à $40/0{,}5 = 80$ requêtes par seconde. Les autres attendent, et la file grandit de 1 120 requêtes chaque seconde. Il faut refuser vite avec un message clair, et chercher le [verrou](transactions-acces-simultanes.md), au lieu d'ajouter des connexions.

## Exercice 7 — La charge à ne pas dépasser (exercice pivot : files d'attente)

**Difficulté : 5/5**

**Énoncé.** Une requête seule dure $S = 10$ ms. L'occupation de la base est $\rho$, entre 0 et 1. On veut un temps de réponse moyen d'au plus 50 ms.

**Rappel.** Le cours [files d'attente](../../mathematiques/fil-6-graphes-reseaux/files-attente-dimensionnement.md) donne, pour des arrivées et des durées au hasard et un seul serveur, $W = \dfrac{1}{\mu - \lambda}$, avec $\mu = 1/S$ et $\rho = \lambda/\mu$.

1. Démontrez que $W = \dfrac{S}{1 - \rho}$, puis donnez l'occupation maximale pour rester sous une limite $W_{\max}$.
2. Appliquez à $W_{\max} = 50$ ms. Quel débit cela permet-il ?
3. L'occupation est de 60 % et le débit augmente de 5 % par mois. Dans combien de mois atteint-on la limite ?
4. On rend chaque requête deux fois plus rapide. Que devient la réponse à la question 3 ?

**Solution**

::: demonstration

**Données.** $W = \dfrac{1}{\mu - \lambda}$, $\mu = \dfrac{1}{S}$, $\rho = \dfrac{\lambda}{\mu}$, avec $0 \leq \rho < 1$, et une limite $W_{\max} > S$.

**On cherche.** Le temps de réponse en fonction de $\rho$, puis la plus grande occupation permise.

**Raisonnement.** Démonstration directe : on met $\mu$ en facteur, puis on isole $\rho$.

:::: calcul Du débit à l'occupation
- [3] On met $\mu$ en facteur : $W = \dfrac{1}{\mu\,(1 - \lambda/\mu)}$.
- [2] On remplace $1/\mu$ par $S$ et $\lambda/\mu$ par $\rho$ : $W = \dfrac{S}{1 - \rho}$.
- [4] La condition $W \leq W_{\max}$ s'écrit $S \leq W_{\max}\,(1 - \rho)$, car $1 - \rho$ est positif.
- [4] On divise par $W_{\max}$, positif : $\dfrac{S}{W_{\max}} \leq 1 - \rho$.
- [1] On isole l'occupation :

  $$\rho \leq 1 - \frac{S}{W_{\max}}$$

::::

**Conclusion.** Le temps de réponse est $S/(1 - \rho)$ (en ms), et l'occupation doit rester sous $1 - S/W_{\max}$.

:::

2. **Au plus 80 %**, car $1 - 10/50 = 0{,}8$. Le débit permis est $\lambda = 0{,}8/0{,}010 = 80$ requêtes par seconde.

![Le temps de réponse vaut 20 ms à 50 % d'occupation, 50 ms à 80 %, 100 ms à 90 % et 200 ms à 95 %](img/sau-ex-charge.svg)

**Sur le graphe.**

- **Jusqu'à 50 %.** Le temps double à peine.
- **De 80 à 95 %.** Quinze points de charge en plus, et quatre fois plus d'attente.
- **Interprétation.** Un petit surcroît de travail suffit à bloquer une base déjà très occupée.

3. **Six mois.** On cherche $0{,}6 \times 1{,}05^n = 0{,}8$, donc $n = \ln(0{,}8/0{,}6)/\ln 1{,}05 \approx 5{,}9$.

4. **Près de deux ans.** Avec $S = 5$ ms, l'occupation tombe à 30 % et la limite monte à $1 - 5/50 = 90\,\%$. Alors $n = \ln(0{,}9/0{,}3)/\ln 1{,}05 \approx 22{,}5$ mois. Améliorer une requête vaut souvent mieux qu'une machine de plus.

```python run
import random
from math import log

random.seed(2026)


def simulated_response(load, service, requests=200_000):
    """Mean response time of one server with random arrivals."""
    clock = free_at = total = 0.0
    for _ in range(requests):
        clock += random.expovariate(load / service)
        start = max(clock, free_at)
        free_at = start + random.expovariate(1 / service)
        total += free_at - clock
    return total / requests


for load in (0.5, 0.7, 0.8):
    print(f"occupation {load:.0%} : formule {10 / (1 - load):.0f} ms,"
          .replace("%", " %"),
          f"simulation {simulated_response(load, 10):.0f} ms")

for service, load in ((10, 0.6), (5, 0.3)):
    limit = 1 - service / 50
    months = log(limit / load) / log(1.05)
    print(f"requête de {service} ms : limite {100 * limit:.0f} %,",
          f"atteinte dans {months:.1f} mois".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Une durée de 10 ms, une limite de 50 ms et une charge qui augmente.
- **Méthode.** On calcule $\rho_{\max} = 1 - S/W_{\max}$, puis la date où la charge l'atteint.
- **Résultat.** L'occupation maximale est $\rho_{\max} = 0{,}8$.
- **Interprétation.** Le modèle suppose un seul serveur et des durées au hasard. Une vraie base a plusieurs processeurs : la forme de la courbe reste la même, les nombres se mesurent.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi une réplique ne remplace-t-elle pas une sauvegarde ?
2. Que signifie la règle « 3, 2, 1 » ?
3. Une base traite 200 requêtes par seconde, de 50 ms chacune. Combien sont présentes en moyenne ?
4. Une requête seule dure 20 ms. Quel temps de réponse à 75 % d'occupation ?
5. Comment retrouver l'état de 14 h 59, et quel cours explique le journal des changements ?

**Solution**

1. **Elle recopie aussi les erreurs.** À revoir : [Une copie n'est pas une sauvegarde](#une-copie-n-est-pas-une-sauvegarde).
2. **Trois copies, deux supports, une hors ligne.** À revoir : [Trois copies, deux supports, une hors ligne](#trois-copies-deux-supports-une-hors-ligne).
3. **Dix**, car $200 \times 0{,}05 = 10$. À revoir : [Compter les requêtes présentes](#compter-les-requetes-presentes).
4. **80 ms**, car $20/(1 - 0{,}75) = 80$. À revoir : l'exercice 7.
5. **La dernière copie complète, puis le journal jusqu'à 14 h 59.** À revoir : [transactions et accès simultanés](transactions-acces-simultanes.md).

## L'essentiel

- Le service choisit la perte et l'arrêt acceptables. L'outil vient ensuite.
- Copie complète et journal permettent de revenir à un instant choisi.
- Trois copies, deux supports, une hors ligne.
- Une sauvegarde compte le jour où on l'a restaurée.
- On lit la médiane et les centiles, et non la seule moyenne.
- On garde une marge : l'attente s'envole près de 100 %.
- Deux formules pour prévoir :
  - $\boldsymbol{L = \lambda \, W}$ pour les requêtes présentes
  - $\boldsymbol{W = \dfrac{S}{1 - \rho}}$ pour le temps de réponse
- Image mentale : la roue de secours. On la vérifie avant le voyage.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Fixer l'objectif | perte maximale, arrêt maximal | Deux questions avant toute sauvegarde |
| Revenir à un instant précis | copie complète et journal | Copier la base et son journal |
| Survivre à un pirate | une copie hors ligne | Trois copies, deux supports |
| Être sûr de repartir | essai de restauration chaque semaine | Restaurer pour de vrai |
| Régler les connexions | $L = \lambda W$ | Compter les requêtes présentes |
| Fixer la charge limite | $\rho \leq 1 - S/W_{\max}$ | Exercice 7 |
| Prévoir une date | $n = \ln(\text{limite}/\text{actuel})/\ln(1 + g)$ | Exercice 4 |

# Ressources et liens

## Sources du cours

- [John Little, *Little's Law as Viewed on Its 50th Anniversary*, 2011, copie de l'université du Massachusetts](https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf)
- [CNIL, sécurité : sauvegarder](https://www.cnil.fr/fr/securite-sauvegarder) : règle « 3, 2, 1 » et essais.
- [ANSSI (Agence nationale de la sécurité des systèmes d'information), les fondamentaux de la sauvegarde](https://messervices.cyber.gouv.fr/guides/fondamentaux-sauvegarde-systemes-dinformation)
- [Documentation de PostgreSQL : sauvegarde et restauration](https://www.postgresql.org/docs/current/backup.html)
- [Documentation de PostgreSQL : journal archivé et retour à un instant](https://www.postgresql.org/docs/current/continuous-archiving.html)
- [Documentation de PostgreSQL : l'outil `pgbench`](https://www.postgresql.org/docs/current/pgbench.html)
- [Google, *Site Reliability Engineering* : l'intégrité des données](https://sre.google/sre-book/data-integrity/)
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Vidéos : sauvegarder et restaurer PostgreSQL (YouTube)](https://www.youtube.com/results?search_query=postgresql+sauvegarde+restauration+pitr)
