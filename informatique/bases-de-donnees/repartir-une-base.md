---
id: Timmy-INF-BDD-REPA-001
titre: Répartir une base sur plusieurs serveurs
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, base de données, réplication, partitionnement, quorum, disponibilité, système réparti]
metiers: [Bases de données]
ordre: 2
resume: Le serveur tombe un vendredi soir, et toute l'entreprise s'arrête. On en achète trois. Le lundi, deux d'entre eux affichent des stocks différents. Répartir une base évite des pannes et crée des questions nouvelles. Ce cours montre comment copier ou découper les données, combien de copies interroger, et ce qui se passe quand le réseau se coupe en deux.
---

> **Fil rouge Bases de données** · **Vient de** : [choisir une base NoSQL](choisir-base-nosql.md), [transactions et accès simultanés](transactions-acces-simultanes.md) · **Sert à** : [sauvegarder et dimensionner](sauvegarder-dimensionner.md), [graphes de connaissance](graphes-de-connaissance.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R6.Admin.05 « Administration des bases de données » ; compétence « Gérer », niveau 3, « AC34.04 : Mettre en production et optimiser le système de gestion de données de l'entreprise »

**À la fin de ce cours, vous saurez :**

- choisir entre copier et découper les données (exercice 1) ;
- estimer ce que l'on perd si le serveur principal tombe (exercice 2) ;
- régler le nombre de copies à lire et à écrire (exercices 3 et 4) ;
- ajouter un serveur sans tout déplacer (exercice 5) ;
- valider une opération sur deux serveurs, et calculer une disponibilité (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Copier ou découper

Un seul serveur pose deux problèmes. S'il tombe, tout s'arrête. S'il est plein, on ne peut plus rien ajouter. À chaque problème sa réponse.

![Copier : trois serveurs gardent les données de A à Z ; découper : chacun garde un tiers des données](img/rpr-copier-decouper.svg)

**Sur le schéma.**

- **Copier.** Chaque serveur possède tout. C'est la **réplication**. Une panne ne fait rien perdre, et les lectures se partagent.
- **Découper.** Chaque serveur possède une part. C'est le **partitionnement** entre serveurs (*sharding*). La place et les écritures augmentent.
- **Interprétation.** Copier protège, découper agrandit. Les grands systèmes font les deux.

::: facile
Copier : plusieurs serveurs gardent la même chose.
Découper : chaque serveur garde 1 morceau.
Copier protège des pannes. Découper donne de la place.
:::

## Les copies ne changent pas au même instant

Le plus souvent, un serveur **principal** reçoit les écritures. Il les envoie aux **répliques**, qui servent à lire. Le message prend du temps. Pendant ce délai, une réplique montre l'ancienne valeur.

Vous changez votre adresse, la page se recharge, et l'ancienne adresse revient. Rien n'est perdu : vous avez lu une réplique en retard. Ce retard s'appelle le **délai de réplication**.

::: facile
On écrit sur 1 serveur.
Les autres reçoivent la copie un peu plus tard.
Entre-temps, ils montrent l'ancienne valeur.
:::

## Quand le réseau se coupe

Deux serveurs ne se parlent plus. Chacun fonctionne. Un client veut modifier le stock sur le second. Il faut choisir :

- **accepter**, au risque que les deux stocks se contredisent ;
- **refuser**, et le service s'arrête pour ce client.

Aucun réglage n'évite ce choix. C'est le sens du théorème **CAP** (*consistency, availability, partition tolerance* : cohérence, disponibilité, tolérance à la coupure).

On le résume parfois par « deux propriétés sur trois ». La formule trompe : la coupure arrive, on ne la choisit pas. La vraie question est : **pendant** la coupure, préfère-t-on une réponse juste ou une réponse tout de suite ?

::: facile
Le réseau est coupé entre 2 serveurs.
On répond quand même : la réponse est parfois fausse.
On attend : la réponse est juste, mais tardive.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| réplique | copie tenue à jour d'un serveur principal | un second serveur pour lire |
| bascule | promotion d'une réplique en principal | après une panne |
| quorum | nombre de copies qui doivent répondre | 2 sur 3 |
| partition (de données) | morceau d'une table | les clients de A à H |
| coupure du réseau | des serveurs ne se joignent plus | deux salles isolées |
| cohérence à terme | les copies finissent par être identiques | un compteur de vues |

::: facile
Réplique : une copie.
Bascule : une copie prend la place du principal.
Quorum : assez de copies ont répondu.
:::

# Les règles et les outils

## Attendre les copies, ou non

| Réplication | Le principal valide | Avantage | Risque |
|---|---|---|---|
| asynchrone | sans attendre les répliques | rapide | les dernières écritures peuvent se perdre |
| synchrone | après la réponse d'une réplique | rien de validé ne se perd si une réplique survit | plus lent, bloqué si aucune réplique ne répond |

PostgreSQL fonctionne en asynchrone par défaut. On peut exiger l'attente pour les seules transactions importantes, comme un paiement.

Une réplique **n'est pas une sauvegarde**. Un `DELETE` lancé par erreur est copié partout, en une seconde. Il faut aussi des sauvegardes, et les restaurer pour de vrai de temps en temps.

## Lire et écrire à plusieurs

Certains systèmes interrogent plusieurs copies à chaque opération. On note $N$ le nombre de copies, $W$ celui qui confirme une écriture et $R$ celui que l'on interroge pour une lecture. Chaque valeur porte un numéro de version. La lecture garde la plus récente.

La lecture rencontre forcément la dernière écriture confirmée si :

$$R + W > N$$

![Trois copies : l'écriture touche les copies 1 et 2, la lecture interroge les copies 2 et 3 ; la copie 2 est commune](img/rpr-quorum.svg)

**Sur le schéma.**

- **Cadre orange.** L'écriture « stock 7 » est confirmée par deux copies.
- **Cadre bleu.** La lecture interroge deux copies, dont une en retard.
- **Interprétation.** Avec trois copies, deux groupes de deux ont toujours une copie commune.

::: demonstration Deux groupes assez grands se rencontrent

**Données.** $N$ copies. Une écriture est confirmée par $W$ copies différentes. Une lecture interroge $R$ copies différentes, avec $R + W > N$.

**On cherche.** Le nombre minimal $c$ de copies présentes dans les deux groupes.

**Raisonnement.** Démonstration directe : on compte les copies touchées par l'un ou l'autre groupe.

:::: calcul Compter sans doublon
- [3] Les deux groupes réunis touchent $R + W - c$ copies, car les copies communes sont comptées deux fois.
- [4] Il n'existe que $N$ copies, donc $R + W - c \leq N$.
- [4] On isole $c$ : $c \geq R + W - N$.
- [4] L'hypothèse dit que $R + W - N$ est strictement positif. C'est un nombre entier.
- [1] Il vaut donc au moins 1 :

  $$c \geq R + W - N \geq 1$$

::::

**Conclusion.** Au moins une copie appartient aux deux groupes (nombre de copies, sans unité). La lecture reçoit donc la dernière version confirmée.

**Source.** [Diego Ongaro et John Ousterhout, *In Search of an Understandable Consensus Algorithm*, université Stanford, 2014 : deux majorités ont toujours un membre commun](https://web.stanford.edu/~ouster/cgi-bin/papers/raft-atc14.pdf).

:::

Cette règle ne règle pas tout. Deux écritures simultanées, ou une écriture confirmée par une partie seulement des copies, demandent un accord plus strict. Des algorithmes comme **Raft** élisent un chef, qui met les écritures dans un ordre unique.

## Découper une table

La clé de découpage décide où va chaque ligne :

| Méthode | Principe | Point faible |
|---|---|---|
| par intervalle | clients de A à H, puis de I à P | un morceau peut recevoir tout le trafic |
| par hachage | un calcul mélange les clés | les recherches par intervalle visitent tous les serveurs |
| par lieu | clients de Lyon à Lyon | des tailles très inégales |

On choisit une clé présente dans presque toutes les requêtes. Une requête sans cette clé interroge **tous** les serveurs, et attend le plus lent.

Avant de découper entre serveurs, on peut découper sur un seul. PostgreSQL le fait avec des tables partitionnées :

```sql
CREATE TABLE mesure (
    machine_id integer NOT NULL,
    instant    timestamptz NOT NULL,
    valeur     real NOT NULL
) PARTITION BY RANGE (instant);

CREATE TABLE mesure_2026_03 PARTITION OF mesure
FOR VALUES FROM ('2026-03-01') TO ('2026-04-01');
```

Supprimer un vieux mois revient alors à supprimer une petite table, en un instant.

## Valider sur deux serveurs

Un transfert de stock touche deux serveurs. Chacun peut valider de son côté, mais il faut que les deux le fassent, ou aucun. La **validation en deux phases** procède ainsi :

1. Un coordinateur demande à chacun : « peux-tu valider ? ». Chacun prépare, garde ses verrous et promet.
2. Si tous ont dit oui, il ordonne de valider. Sinon, il ordonne d'annuler.

Le point faible est entre les deux. Si le coordinateur tombe après les promesses, les participants gardent leurs verrous et attendent. La meilleure parade consiste à ranger ensemble ce qui change ensemble.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Transactions<br/>(BAC+2)"] --> B["Choisir une base NoSQL<br/>(BAC+3)"]
    B --> C["Répartir une base<br/>(BAC+3)"]
    C --> D["Graphes de connaissance<br/>(BAC+3)"]
```

Une [transaction](transactions-acces-simultanes.md) protège plusieurs personnes sur un serveur. Ici, il faut en plus protéger plusieurs serveurs entre eux. La [clé de partition](choisir-base-nosql.md) d'une base NoSQL est un découpage intégré à l'outil.

# Exemple travaillé

**Quels réglages garantissent de lire la bonne valeur avec trois copies ?** On essaie tous les couples $(R, W)$ avec $N = 3$.

**Étape 1, un cas.** Avec $W = 2$, l'écriture touche deux copies : il y a 3 groupes possibles. Avec $R = 1$, la lecture en interroge une : 3 choix. Cela fait 9 situations.

**Étape 2, compter les rencontres.** Pour chaque écriture, la lecture tombe juste 2 fois sur 3. On lit donc la bonne valeur dans 6 situations sur 9.

**Étape 3, la règle.** Ici, $R + W = 3$, et 3 n'est pas strictement supérieur à $N = 3$. La règle ne garantit rien, et le comptage le confirme.

**Étape 4, le tableau complet.**

| | $W = 1$ | $W = 2$ | $W = 3$ |
|---|---|---|---|
| $R = 1$ | 33 % | 67 % | 100 % |
| $R = 2$ | 67 % | 100 % | 100 % |
| $R = 3$ | 100 % | 100 % | 100 % |

**Étape 5, choisir.** Trois réglages garantissent la bonne valeur au plus juste. $R = 1$ et $W = 3$ : lecture rapide, mais une panne bloque les écritures. $R = 3$ et $W = 1$ : l'inverse. $R = 2$ et $W = 2$ : une panne est acceptée partout. C'est le choix courant.

```python run
from itertools import combinations


def share_of_fresh_reads(copies, read_count, write_count):
    """Share of the pairs of groups with at least one common copy."""
    fresh = total = 0
    for written in combinations(range(copies), write_count):
        for read in combinations(range(copies), read_count):
            total += 1
            fresh += bool(set(written) & set(read))
    return fresh / total


for copies in (3, 5):
    print(f"{copies} copies, réglages sûrs et pannes acceptées")
    for read_count in range(1, copies + 1):
        for write_count in range(1, copies + 1):
            share = share_of_fresh_reads(copies, read_count, write_count)
            assert (share == 1) == (read_count + write_count > copies)
            if read_count + write_count == copies + 1:
                failures = copies - max(read_count, write_count)
                print(f"  R = {read_count}, W = {write_count} :",
                      failures, "panne(s)")
share = share_of_fresh_reads(3, 1, 2)
print(f"R = 1, W = 2 sur 3 copies : {100 * share:.0f} % de lectures justes")
```

# Pièges classiques

> **Piège classique** : prendre une réplique pour une sauvegarde. **Copie fautive :** « J'ai trois copies, je n'ai pas besoin de sauvegarde. » **Diagnostic :** une erreur humaine est copiée aussi vite qu'une vraie donnée. **Correction :** des sauvegardes datées, sur un autre site, avec des essais de restauration.

> **Piège n°2** : lire sa propre écriture sur une réplique. **Copie fautive :** « J'enregistre sur le principal, puis je recharge depuis une réplique. » **Diagnostic :** la réplique peut être en retard. **Correction :** lire sur le principal juste après une écriture.

> **Piège n°3** : choisir un nombre pair de serveurs. **Copie fautive :** « Quatre serveurs résistent mieux que trois. » **Diagnostic :** la majorité passe à 3 sur 4, donc une seule panne est acceptée, comme avec trois. **Correction :** 3 ou 5 serveurs.

> **Piège n°4** : découper trop tôt. **Copie fautive :** « On aura peut-être un million de clients, donc je découpe. » **Diagnostic :** chaque jointure et chaque bilan deviennent difficiles. **Correction :** d'abord les index, un serveur plus grand et des répliques.

> **Piège n°5** : mettre toutes les copies au même endroit. **Copie fautive :** « Trois serveurs dans la même armoire. » **Diagnostic :** une seule panne de courant les arrête ensemble. **Correction :** des salles, des alimentations et des réseaux différents.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Copier ou découper ?

**Difficulté : 1/5**

**Énoncé.** Que proposez-vous dans chaque cas ?

1. Le service doit continuer si un serveur tombe.
2. Un bilan lourd ralentit les utilisateurs tous les matins.
3. La table atteint 20 To, et un disque en contient 8.
4. La base occupe 30 Go, et une requête prend 8 s.

**Solution**

1. **Copier.** Une réplique prend la relève.
2. **Copier.** Le bilan lit une réplique. Un léger retard y est sans importance.
3. **Découper**, puis copier chaque morceau.
4. **Ni l'un ni l'autre.** Trente gigaoctets tiennent sur un serveur. On lit d'abord le plan de la requête, comme dans [index et requêtes rapides](index-requetes-rapides.md).

## Exercice 2 — Combien perd-on ?

**Difficulté : 2/5**

**Énoncé.** Le principal reçoit 2 000 écritures par seconde. La réplique a 0,5 s de retard. Le principal brûle.

1. Combien d'écritures validées sont perdues ?
2. En mode synchrone, chaque validation attend 3 ms de plus. Une connexion validait en 2 ms. Combien de validations par seconde fait-elle avant, puis après ?
3. Pour quelles données accepteriez-vous le mode asynchrone ?

**Solution**

1. **Environ mille**, car $2\,000 \times 0{,}5 = 1\,000$.
2. **De 500 à 200 par connexion**, car $1\,000 / 2 = 500$ et $1\,000 / 5 = 200$. Avec plusieurs connexions en parallèle, le total peut rester élevé.
3. **Des mesures de capteurs ou des statistiques de visite.** Perdre une demi-seconde y est acceptable. Pour un paiement ou une commande, on choisit le mode synchrone.

## Exercice 3 — Régler cinq copies

**Difficulté : 3/5**

**Énoncé.** On dispose de $N = 5$ copies.

1. On écrit sur $W = 3$ copies. Combien faut-il en lire pour être sûr ?
2. Combien de pannes accepte ce réglage ?
3. Un catalogue est lu 1 000 fois plus qu'il n'est modifié. Quel réglage sûr accélère la lecture ? À quel prix ?
4. Pour un compteur de « j'aime », on choisit $R = 1$ et $W = 1$. Est-ce une faute ?

**Solution**

1. **Trois**, car il faut $R > N - W = 2$.
2. **Deux.** Il reste trois copies, assez pour lire et pour écrire.
3. **$R = 1$ et $W = 5$.** Une seule copie suffit pour lire. Mais la moindre panne bloque les modifications. Un compromis est $R = 2$ et $W = 4$, qui accepte une panne.
4. **Non, si c'est voulu.** Un compteur en retard de quelques unités ne gêne personne. On le note dans la documentation.

## Exercice 4 — La coupure

**Difficulté : 3/5**

**Énoncé.** Cinq serveurs exigent une majorité pour écrire. Un câble cède. Trois serveurs restent ensemble, deux sont isolés.

1. Qui peut encore écrire ?
2. Pourquoi les deux groupes ne peuvent-ils pas écrire en même temps ?
3. Un magasin n'atteint que le petit groupe. Que voit le vendeur ? Que proposer ?
4. Avec quatre serveurs coupés en deux et deux, que se passe-t-il ?

**Solution**

1. **Le groupe de trois**, car la majorité de 5 est 3.

![Le groupe de trois serveurs a la majorité et continue d'écrire ; le groupe de deux refuse](img/rpr-ex-coupure.svg)

**Sur le schéma.**

- **Cadre vert.** Trois serveurs sur cinq peuvent se mettre d'accord.
- **Cadre rouge.** Deux serveurs ne peuvent rien valider.
- **Interprétation.** La règle protège la cohérence. Le petit groupe perd la disponibilité.

2. **Deux majorités auraient un serveur commun.** Or les groupes sont séparés. C'est la démonstration du cours, avec $R = W = 3$ et $N = 5$.
3. **Un refus d'enregistrer.** On peut noter la vente dans une file locale, l'annoncer « en attente », puis l'envoyer au retour du réseau. Il faut alors prévoir le cas d'un article vendu deux fois.
4. **Personne ne peut écrire.** La majorité de 4 est 3. C'est pourquoi on préfère un nombre impair.

## Exercice 5 — Un serveur de plus

**Difficulté : 4/5**

**Énoncé.** Les clés sont des nombres entiers. Avec $n$ serveurs, la clé $k$ va sur le serveur « reste de $k$ divisé par $n$ ». On passe de 4 à 5 serveurs.

1. Où vont les clés 7, 20 et 23, avant et après ?
2. Sur 20 clés consécutives, combien restent en place ? Quelle part faut-il déplacer ?
3. Le **hachage cohérent** ne déplace que les clés prises par le nouveau serveur. Quelle part est-ce, au mieux ?
4. La base contient 10 To. Comparez les deux déplacements.

**Solution**

1. **Clé 7 :** 3, puis 2. **Clé 20 :** 0, puis 0. **Clé 23 :** 3, puis 3.
2. **Quatre sur vingt.** Les deux restes sont égaux seulement si $k$ vaut 0, 1, 2 ou 3 au-dessus d'un multiple de 20. Il faut donc déplacer $16/20 = 80$ % des clés.
3. **Un cinquième, soit 20 %.** Le nouveau serveur doit porter sa part, et rien d'autre ne bouge.
4. **Huit téraoctets contre deux.**

![Part des clés déplacées : 80 pour cent avec le reste de la division, 20 pour cent avec le hachage cohérent](img/rpr-ex-deplacement.svg)

**Sur le graphe.**

- **Barre rouge.** Presque tout change de place.
- **Barre verte.** Seule la part du nouveau serveur bouge.
- **Interprétation.** La méthode de découpage se choisit en pensant au jour où l'on ajoutera un serveur.

Le programme compare les deux méthodes. Pour la seconde, chaque clé va au serveur qui obtient avec elle le plus grand score. Cette variante s'appelle le hachage par rendez-vous :

```python run
from random import Random

KEYS = range(2_000)


def by_remainder(key, servers):
    return key % servers


def score(key, server):
    """Always the same mixed value for the same key and server."""
    return Random(f"{key}-{server}").random()


def by_best_score(key, servers):
    return max(range(servers), key=lambda server: score(key, server))


for name, place in (("reste de la division", by_remainder),
                    ("meilleur score", by_best_score)):
    moved = [key for key in KEYS if place(key, 4) != place(key, 5)]
    to_new = sum(place(key, 5) == 4 for key in moved)
    print(f"{name} : {100 * len(moved) / len(KEYS):.1f} % déplacées,"
          .replace(".", ","),
          f"dont {100 * to_new / len(moved):.0f} % vers le nouveau")
```

## Exercice 6 — Le transfert entre deux villes

**Difficulté : 4/5**

**Énoncé.** Le stock de Lyon est sur un serveur, celui de Lille sur un autre. On transfère 5 moteurs avec une validation en deux phases.

1. Lille répond « non » à la première phase. Que se passe-t-il ?
2. Les deux ont dit « oui », puis le coordinateur tombe. Que peut faire Lyon ?
3. L'entreprise accepte un transfert « en cours » visible pendant quelques minutes. Proposez une solution sans validation commune.
4. Comment éviter de compter les moteurs deux fois si un message est envoyé deux fois ?

**Solution**

1. **Tout est annulé.** Le coordinateur ordonne d'annuler, et Lyon relâche ses verrous.
2. **Attendre.** Lyon a promis. Il ignore si Lille a reçu l'ordre de valider. Il garde ses verrous jusqu'au retour du coordinateur, qui relit son journal.
3. **Trois étapes locales.** Lyon retire 5 moteurs et note « en transit ». Un message part à Lille. Lille ajoute 5 moteurs et confirme. Si Lille refuse, Lyon les reprend par une opération inverse. On appelle cette suite une **saga**.
4. **Un numéro unique par transfert.** Lille l'enregistre dans la même transaction que l'ajout. Un numéro déjà vu est ignoré.

**La leçon.** La solution 3 montre un état intermédiaire honnête, « en transit ». Il existe aussi dans la réalité : les moteurs sont dans un camion.

## Exercice 7 — Trois serveurs valent-ils mieux qu'un ? (exercice pivot : loi binomiale)

**Difficulté : 5/5**

**Énoncé.** Chaque serveur fonctionne avec la probabilité $p$, indépendamment des autres. Le groupe est disponible si une majorité fonctionne.

**Rappel.** Le cours [probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) donne la probabilité d'avoir $k$ succès parmi $n$ essais indépendants.

1. Démontrez la disponibilité $D$ d'un groupe de trois.
2. Pour $p = 0{,}99$, comparez l'arrêt annuel d'un serveur seul et du groupe. Une année compte 8 760 heures.
3. Pour quelles valeurs de $p$ le groupe fait-il mieux qu'un serveur seul ?
4. Pourquoi la réalité est-elle souvent moins bonne ?

**Solution**

::: demonstration

**Données.** Trois serveurs indépendants, chacun en marche avec la probabilité $p$. Il en faut au moins deux.

**On cherche.** La probabilité $D$ que le groupe soit disponible.

**Raisonnement.** Démonstration directe : on additionne les cas de deux et de trois serveurs en marche.

:::: calcul Additionner les deux cas
- [3] Trois en marche : la probabilité vaut $p^3$.
- [3] Deux en marche, un arrêté : il y a trois façons de choisir le serveur arrêté. La probabilité vaut $3\,p^2(1 - p)$.
- [4] On additionne : $D = 3\,p^2(1 - p) + p^3$.
- [4] On développe : $D = 3\,p^2 - 3\,p^3 + p^3$.
- [1] On regroupe :

  $$D = 3\,p^2 - 2\,p^3$$

::::

**Conclusion.** Le groupe de trois est disponible avec la probabilité $3\,p^2 - 2\,p^3$ (sans unité).

:::

:::: calcul Arrêt annuel pour $p = 0{,}99$
- [2] Un serveur seul : $0{,}01 \times 8\,760 = 87{,}6$ heures par an.
- [2] Le groupe : $D = 3 \times 0{,}9801 - 2 \times 0{,}970299 = 0{,}999702$.
- [4] L'arrêt vaut $(1 - 0{,}999702) \times 8\,760$ heures.
- [1] On trouve :

  $$0{,}000298 \times 8\,760 \approx 2{,}6 \text{ h}$$

::::

On passe donc de presque quatre jours à moins de trois heures.

:::: calcul Comparer à un serveur seul
- [3] On étudie le signe de la différence $D - p$.
- [4] On met $p$ en facteur : $D - p = p\,(3\,p - 2\,p^2 - 1)$.
- [4] La parenthèse se factorise : $3\,p - 2\,p^2 - 1 = (1 - p)(2\,p - 1)$.
- [4] Pour $0 < p < 1$, les facteurs $p$ et $1 - p$ sont positifs. Le signe est celui de $2\,p - 1$.
- [1] Le groupe fait mieux si :

  $$p > \frac{1}{2}$$

::::

![Disponibilité selon celle d'un serveur : les courbes de 3 et 5 serveurs passent au-dessus de la droite dès que p dépasse un demi](img/rpr-ex-disponibilite.svg)

**Sur le graphe.**

- **Trait pointillé.** Un serveur seul.
- **Courbes bleue et verte.** Trois, puis cinq serveurs.
- **Point rouge.** À une chance sur deux, le groupe n'apporte rien.
- **Interprétation.** La majorité renforce des serveurs fiables. Elle aggrave le cas de serveurs qui tombent plus d'une fois sur deux.

4. **Les pannes ne sont pas indépendantes.** Même courant, même mise à jour, même erreur de réglage : les trois tombent ensemble. La bascule prend aussi du temps, et elle échoue si personne ne l'a jamais essayée.

```python run
from math import comb

HOURS_PER_YEAR = 8760


def availability(servers, up):
    """Probability that a majority of the servers is running."""
    majority = servers // 2 + 1
    return sum(comb(servers, k) * up ** k * (1 - up) ** (servers - k)
               for k in range(majority, servers + 1))


for up in (0.99, 0.9, 0.5, 0.4):
    print("p =", str(up).replace(".", ","))
    for servers in (1, 3, 5):
        group = availability(servers, up)
        stopped = (1 - group) * HOURS_PER_YEAR
        print(f"  {servers} serveur(s) : {group:.6f},".replace(".", ",", 1),
              f"{stopped:.1f} h d'arrêt par an".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Trois serveurs en marche avec la probabilité $p$.
- **Méthode.** On calcule $D = 3\,p^2 - 2\,p^3$.
- **Résultat.** Pour $p = 0{,}99$, $D \approx 0{,}9997$, soit environ 2,6 h d'arrêt par an.
- **Interprétation.** Le calcul donne le meilleur cas. Seuls des essais de panne montrent la vraie valeur.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle différence entre copier et découper ?
2. Avec $N = 5$ et $W = 4$, combien de copies faut-il lire pour être sûr ?
3. Pendant une coupure du réseau, quel choix faut-il faire ?
4. Pourquoi une réplique ne remplace-t-elle pas une sauvegarde ?
5. Une transaction garde ses verrous pendant qu'elle attend un autre serveur. Quel cours explique la gêne, et quelle parade propose-t-il ?

**Solution**

1. **Copier protège des pannes, découper donne de la place.** À revoir : [Copier ou découper](#copier-ou-decouper).
2. **Deux**, car il faut $R > 5 - 4$. À revoir : [Lire et écrire à plusieurs](#lire-et-ecrire-a-plusieurs).
3. **Répondre tout de suite, ou répondre juste.** À revoir : [Quand le réseau se coupe](#quand-le-reseau-se-coupe).
4. **Elle copie aussi les erreurs.** À revoir : [Attendre les copies, ou non](#attendre-les-copies-ou-non).
5. **[Transactions et accès simultanés](transactions-acces-simultanes.md).** Les autres attendent la ligne réservée. La parade est une transaction courte. À revoir : [Valider sur deux serveurs](#valider-sur-deux-serveurs).

## L'essentiel

- Copier protège, découper agrandit.
- Une réplique est souvent en retard. Après une écriture, on lit le principal.
- Pendant une coupure, on choisit entre une réponse juste et une réponse immédiate.
- Un nombre impair de serveurs, dans des lieux différents.
- Ce qui change ensemble se range ensemble.
- Deux formules pour régler un groupe :
  - $\boldsymbol{R + W > N}$ pour lire la dernière écriture confirmée
  - $\boldsymbol{D = 3\,p^2 - 2\,p^3}$ pour la disponibilité de trois serveurs
- Une panne se répète à l'avance, comme un exercice d'incendie.
- Image mentale : trois amis ont chacun une copie de l'agenda. On demande à deux d'entre eux, et l'on garde la version la plus récente.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Survivre à une panne | réplication et bascule | Copier ou découper |
| Partager les lectures | répliques en lecture | Copier ou découper |
| Ne rien perdre de validé | réplication synchrone | Attendre les copies, ou non |
| Lire la dernière valeur | $R + W > N$ | Lire et écrire à plusieurs |
| Dépasser la taille d'un serveur | découpage par clé | Découper une table |
| Effacer vite un vieux mois | table partitionnée par date | Découper une table |
| Ajouter un serveur | hachage cohérent | Exercice 5 |
| Valider sur deux serveurs | deux phases, ou saga | Exercice 6 |
| Prévoir l'arrêt annuel | $(1 - D) \times 8\,760$ heures | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Documentation de PostgreSQL : haute disponibilité et réplication](https://www.postgresql.org/docs/current/high-availability.html)
- [Documentation de PostgreSQL : serveurs de secours](https://www.postgresql.org/docs/current/warm-standby.html) : modes synchrone et asynchrone.
- [Documentation de PostgreSQL : les tables partitionnées](https://www.postgresql.org/docs/current/ddl-partitioning.html)
- [Documentation de PostgreSQL : la validation en deux phases](https://www.postgresql.org/docs/current/two-phase.html)
- [Diego Ongaro et John Ousterhout, *In Search of an Understandable Consensus Algorithm*, université Stanford, 2014](https://web.stanford.edu/~ouster/cgi-bin/papers/raft-atc14.pdf) : majorités et élection d'un chef.
- [Seth Gilbert et Nancy Lynch, *Perspectives on the CAP Theorem*, MIT, 2012](https://groups.csail.mit.edu/tds/papers/Gilbert/Brewer2.pdf) : le choix pendant une coupure.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Raft : une animation de l'élection d'un chef](https://raft.github.io/) : on y coupe des serveurs pour voir la majorité agir.
- [Vidéos : réplication et partitionnement d'une base (YouTube)](https://www.youtube.com/results?search_query=replication+partitionnement+base+de+donnees+quorum)
