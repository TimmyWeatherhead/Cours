---
id: Timmy-INF-BDD-SQLR-001
titre: Une base SQL sur plusieurs villes, un seul ordre pour tous
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, base de données, SQL, système réparti, NewSQL, consensus, horloge, latence]
metiers: [Bases de données]
ordre: 10
resume: Deux personnes achètent la même place de concert, l'une à Lyon, l'autre à Montréal. Une seule doit l'obtenir, même si un centre de données brûle à cet instant. Ce cours explique comment une base SQL s'étend sur plusieurs villes sans perdre ses garanties, à quoi sert une horloge qui avoue son erreur, et ce que coûte la distance.
---

> **Fil rouge Bases de données** · **Vient de** : [répartir une base](repartir-une-base.md), [transactions et accès simultanés](transactions-acces-simultanes.md) · **Sert à** : [sauvegarder et dimensionner](sauvegarder-dimensionner.md), [choisir son architecture](../architecture/choisir-son-architecture.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.10 « Nouveaux paradigmes de base de données » ; compétence « Gérer », niveau 3, « AC34.04 : Mettre en production et optimiser le système de gestion de données de l'entreprise »

**À la fin de ce cours, vous saurez :**

- dire quand une telle base vaut son prix (exercice 1) ;
- placer des copies pour survivre à la perte d'une ville (exercice 2) ;
- prévoir le temps d'une écriture (exercices 3 et 7) ;
- éviter la page brûlante, et écrire une transaction qui se rejoue (exercices 4 et 5) ;
- calculer l'attente due aux horloges (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**Avant de commencer.** Une **transaction** réunit plusieurs ordres : tous réussissent, ou aucun. Une **majorité** compte plus de la moitié des copies. Deux majorités ont toujours une copie commune.

# Ce que la notion représente

## Trois guichets, un seul registre

Une salle vend ses places à trois guichets, dans trois villes. Chaque guichet possède une copie du registre. Pour vendre la place 12, un guichet doit obtenir l'accord d'un autre. Avec deux registres sur trois qui disent « vendue », personne ne peut la revendre.

Si un guichet brûle, les deux autres continuent. Si le téléphone est coupé, le guichet isolé s'arrête de vendre : il préfère se taire que se tromper.

Les bases appelées **NewSQL** suivent cette idée. Elles gardent le SQL, le langage habituel des bases, et les transactions, et ajoutent la répartition. Spanner, CockroachDB et YugabyteDB en sont trois exemples.

::: facile
Le registre existe en 3 copies.
Il faut 2 accords pour vendre.
Si 1 copie brûle, on continue.
:::

## Des morceaux, chacun avec son chef

La base découpe chaque table en **morceaux** de clés voisines. Chaque morceau a ses propres copies, et un **chef** parmi elles. Le chef met les écritures dans l'ordre et attend une majorité.

![Une table découpée en trois morceaux ; chaque morceau a trois copies, une par ville, et un chef dans une ville différente](img/news-morceaux.svg)

**Sur le schéma.**

- **Colonnes.** Trois villes.
- **Lignes.** Trois morceaux de la table.
- **Case foncée.** Le chef de ce morceau.
- **Interprétation.** Le travail se partage, car les chefs sont répartis. Si Lyon s'arrête, le morceau 1 élit un nouveau chef.

Quand un morceau grossit trop, la base le coupe en deux. Quand un serveur arrive, elle lui confie des morceaux. L'application n'a rien à changer.

::: facile
La table est coupée en morceaux.
Chaque morceau a 1 chef.
Le chef décide de l'ordre.
:::

## Quelle heure est-il vraiment ?

Pour ordonner deux achats dans deux villes, on aimerait lire l'heure. Mais deux horloges ne sont jamais tout à fait d'accord. Quelques millièmes de seconde d'écart suffisent pour inverser deux ventes.

L'idée de Spanner est honnête. Son horloge ne répond pas « il est 12 h 00 ». Elle répond « il est entre 11 h 59 min 59,996 s et 12 h 00 min 0,004 s ». Avec une erreur connue, on peut calculer.

::: facile
Une horloge se trompe toujours un peu.
Une bonne horloge dit de combien.
On attend alors le temps du doute.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Morceau | des lignes aux clés voisines | les places 1 à 5 000 |
| Chef | la copie qui ordonne les écritures | celle de Lyon |
| Consensus | l'accord d'une majorité | 2 copies sur 3 |
| Horodatage | le numéro de temps d'une transaction | 104 ms |
| Incertitude $\varepsilon$ | l'erreur possible de l'horloge | 4 ms |
| Latence | le temps d'attente d'une réponse | 80 ms vers Montréal |

::: facile
Consensus : une majorité est d'accord.
Horodatage : l'heure écrite sur la transaction.
Latence : le temps d'attente.
:::

# Les règles et les outils

## Combien de pannes supporter

Avec $N$ copies, une majorité compte $\left\lfloor \dfrac{N}{2} \right\rfloor + 1$ copies. On peut donc en perdre :

$$F = \left\lfloor \frac{N - 1}{2} \right\rfloor$$

Trois copies supportent une panne, cinq en supportent deux. Une quatrième copie n'apporte aucune panne de plus.

Compter les copies ne suffit pas. Si deux copies sur trois sont dans le même bâtiment, un incendie enlève la majorité.

## Une transaction sur deux morceaux

Acheter une place change la table des places et celle des paiements, donc deux morceaux et deux chefs. La base utilise la **validation en deux phases** : chacun promet, puis tout le monde valide.

Le point faible de cette méthode est le coordinateur : s'il tombe entre les deux phases, les autres attendent. Ici, le coordinateur est lui-même un morceau avec ses copies. S'il tombe, une autre copie prend sa place et connaît la décision. L'attente se compte en secondes, et non en heures.

## Attendre la fin du doute

L'horloge donne un intervalle $[e\,;\,l]$ : l'heure vraie est entre $e$ (au plus tôt) et $l$ (au plus tard). Une écriture suit trois règles :

1. elle prend pour horodatage $s = l$, lu sur l'horloge ;
2. elle attend que l'horloge affiche $e > s$ ;
3. alors seulement, elle rend ses changements visibles.

Si l'erreur vaut $\varepsilon$ de chaque côté, l'attente dure environ :

$$t_a = 2\,\varepsilon$$

::: demonstration L'ordre des horodatages suit l'ordre réel

**Données.** Deux transactions. La seconde commence, à l'heure vraie $v$, après que la première est devenue visible. Leurs horodatages sont $s_1$ et $s_2$, en millisecondes. Chaque horloge donne un intervalle qui contient l'heure vraie.

**On cherche.** À montrer que $s_1 < s_2$.

**Raisonnement.** Démonstration directe : on place l'heure vraie entre les deux horodatages.

:::: calcul Coincer l'heure vraie
- [3] La première est devenue visible quand son horloge affichait $e > s_1$. L'heure vraie était au moins $e$, donc elle avait déjà dépassé $s_1$.
- [4] La seconde commence plus tard. À ce moment, $v > s_1$.
- [4] La seconde prend $s_2 = l$, lu sur sa propre horloge à cet instant ou après. L'heure vraie ne dépasse jamais $l$, donc $s_2 \geq v$.
- [1] On réunit les deux :

  $$s_1 < v \leq s_2$$

::::

**Conclusion.** $s_1 < s_2$, en millisecondes : l'ordre écrit dans la base est l'ordre vécu, même entre deux villes.

**Source.** [Notes du cours de systèmes répartis, *Spanner*, institut de technologie du Massachusetts (MIT), 2021 (en anglais)](http://nil.csail.mit.edu/6.824/2021/notes/l-spanner.txt).

:::

Toutes les bases n'ont pas d'horloges aussi précises. D'autres mélangent l'heure et un compteur, et demandent parfois de **rejouer** une lecture dont l'ordre est douteux.

## Ce que coûte une écriture

L'écriture part du client, va au chef, et attend la majorité. En notant $r_c$ l'aller-retour entre le client et le chef, et $r_m$ l'aller-retour entre le chef et la copie qui complète la majorité :

$$T = r_c + r_m$$

Le chef compte pour une copie. Avec cinq copies, il attend donc la **deuxième** réponse la plus rapide. Les copies lointaines ne ralentissent pas l'écriture tant que les proches répondent.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Transactions<br/>(BAC+2)"] --> C["Une base SQL sur<br/>plusieurs villes (BAC+3)"]
    B["Répartir une base<br/>(BAC+3)"] --> C
    C --> D["Sauvegarder<br/>et dimensionner (BAC+3)"]
    C --> E["Choisir son architecture<br/>(BAC+3)"]
```

# Exemple travaillé

**La billetterie de trois villes.** Une salle vend 20 000 places depuis Lyon, Paris et Francfort. Les allers-retours : Lyon-Paris 6 ms, Paris-Francfort 10 ms, Lyon-Francfort 12 ms. L'horloge se trompe d'au plus 4 ms.

**Étape 1, les copies.** Une par ville. La perte d'une ville laisse deux copies, donc une majorité.

**Étape 2, le chef.** Avec un chef à Paris, la majorité demande une réponse de plus. Lyon répond en 6 ms, Francfort en 10 ms. On attend 6 ms.

**Étape 3, un client de Lyon.** $T = 6 + 6 = 12$ ms.

**Étape 4, l'horloge.** L'attente du doute vaut $2 \times 4 = 8$ ms. Elle peut se faire pendant que les copies répondent. On paie donc le plus long des deux : $6 + \max(6\,;\,8) = 14$ ms.

**Étape 5, la même place.** Deux acheteurs visent la place 12. Le chef de ce morceau en sert un. L'autre reçoit « place vendue » après 14 ms. Une page web met cent fois plus de temps à s'afficher.

Le programme suivant compare deux façons de dater, avec des horloges déréglées.

```python run
from random import Random

ERROR = 4.0
draw = Random(3)


def clock(true_time, offset):
    """A clock that knows its own error."""
    shown = true_time + offset
    return shown - ERROR, shown + ERROR


def wrong_orders(wait, trials=10000):
    """Second sale starts 0.5 ms after the first one is visible."""
    wrong = 0
    for _ in range(trials):
        first, second = draw.uniform(-4, 4), draw.uniform(-4, 4)
        if wait:
            stamp_1 = clock(0, first)[1]
            visible = stamp_1 + ERROR - first
            stamp_2 = clock(visible + 0.5, second)[1]
        else:
            stamp_1, stamp_2 = first, 0.5 + second
        wrong += stamp_2 <= stamp_1
    return wrong


print("sans attendre :", wrong_orders(False), "ventes mal datées")
print("en attendant :", wrong_orders(True), "vente mal datée")
print("attente :", round(2 * ERROR), "ms")
```

# Pièges classiques

> **Piège classique** : la choisir pour un petit site. **Copie fautive :** « Elle grandit toute seule, donc je la prends. » **Diagnostic :** chaque écriture attend le réseau, même avec dix clients. **Correction :** un seul serveur avec une copie de secours suffit à la plupart des projets.

> **Piège n°2** : mettre deux copies dans la même ville. **Copie fautive :** « J'ai trois copies, je survis à tout. » **Diagnostic :** deux d'entre elles partagent la même alimentation électrique. **Correction :** compter les villes, et pas seulement les copies.

> **Piège n°3** : numéroter les lignes à la suite. **Copie fautive :** « 1, 2, 3, comme d'habitude. » **Diagnostic :** toutes les nouvelles lignes vont dans le dernier morceau, chez un seul chef. **Correction :** une clé qui se disperse.

> **Piège n°4** : oublier de rejouer. **Copie fautive :** « La base a refusé ma transaction, c'est une panne. » **Diagnostic :** deux transactions se gênaient, et la base en a arrêté une. **Correction :** recommencer, avec un nombre d'essais limité.

> **Piège n°5** : croire que l'attente fait perdre du débit partout. **Copie fautive :** « 8 ms d'attente, donc 125 ventes par seconde au total. » **Diagnostic :** cette limite vaut pour une même ligne. **Correction :** mille lignes différentes attendent en même temps.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Faut-il cette base ?

**Difficulté : 1/5**

**Énoncé.** Un serveur, un serveur avec des copies de lecture, ou une base SQL répartie ?

1. Le site d'une association, 50 visites par jour.
2. Un catalogue lu un million de fois par heure, modifié deux fois par jour.
3. Des paiements dans quatre pays, sans arrêt permis, même si un centre brûle.
4. Un logiciel de stock pour une usine.

**Solution**

1. **Un serveur**, avec une sauvegarde.
2. **Des copies de lecture.** Les écritures sont rares, un seul chef suffit.
3. **Une base SQL répartie.** Il faut des transactions, plusieurs villes et une reprise automatique.
4. **Un serveur et une copie de secours.** L'usine est à un seul endroit.

## Exercice 2 — Placer les copies

**Difficulté : 2/5**

**Énoncé.**

1. Combien de pannes supportent 3, 4, 5 et 7 copies ?
2. On place cinq copies dans deux villes, 3 et 2. Que se passe-t-il si la grande ville s'arrête ?
3. Peut-on survivre à la perte de **n'importe quelle** ville avec deux villes seulement ?
4. Placez cinq copies dans trois villes pour y arriver.

**Solution**

1. **1, 1, 2 et 3.** La quatrième copie coûte sans rien apporter.
2. **Tout s'arrête.** Il reste 2 copies sur 5, et la majorité est 3.
3. **Non.** L'une des deux villes contient au moins la moitié des copies. Sans elle, le reste n'est plus une majorité.
4. **2, 2 et 1.** On perd au plus 2 copies, et il en reste 3.

## Exercice 3 — Où mettre le chef ?

**Difficulté : 3/5**

**Énoncé.** Cinq copies : deux à Paris, une à Francfort, une à Dublin, une à Montréal. Le chef est à Paris. Les allers-retours depuis lui : 1 ms (Paris), 10 ms (Francfort), 20 ms (Dublin), 80 ms (Montréal).

1. Combien de temps pour obtenir la majorité ?
2. Un client de Montréal écrit. Combien attend-il ?
3. La seconde copie de Paris tombe. Que devient la réponse 1 ?
4. Presque tous les clients d'un morceau sont à Montréal. Que proposez-vous ?

**Solution**

1. **10 ms.** Il faut 3 accords : le chef, puis Paris à 1 ms, puis Francfort à 10 ms.
2. **90 ms.** $T = 80 + 10$.
3. **20 ms.** On attend Francfort, puis Dublin. La base marche encore, un peu plus lentement.
4. **Un chef et deux autres copies en Amérique du Nord** pour ce morceau. L'écriture redevient locale. On range ainsi les données près de ceux qui les changent.

## Exercice 4 — La page brûlante

**Difficulté : 3/5**

**Énoncé.** Une base a 30 morceaux, sur 10 serveurs. Un serveur accepte 2 000 écritures par seconde. Les commandes reçoivent les numéros 1, 2, 3, et ainsi de suite.

1. Quel débit maximal obtient-on ? Pourquoi ?
2. On tire maintenant les numéros au hasard. Quel est le débit idéal ?
3. Que perd-on ?
4. Proposez une clé qui garde ensemble les commandes d'un même client.

**Solution**

1. **2 000 par seconde.** Tous les nouveaux numéros sont voisins, donc dans le dernier morceau. Neuf serveurs regardent.
2. **20 000 par seconde**, si les morceaux et leurs chefs sont bien répartis.
3. **La lecture dans l'ordre.** « Les cent dernières commandes » sont dispersées. Il faut un autre index.
4. **Le numéro du client, puis celui de la commande.** Les commandes d'un client sont voisines, et les clients sont dispersés. Un très gros client reste à surveiller.

## Exercice 5 — Rejouer sans payer deux fois

**Difficulté : 4/5**

**Énoncé.** Voici le code d'un achat :

```python
def buy(seat, card):
    while True:
        try:
            with database.transaction() as t:
                t.mark_sold(seat)
                bank.charge(card, 45)
            return "ok"
        except Conflict:
            pass
```

1. La base signale un conflit après le paiement. Que se passe-t-il ?
2. Et si le conflit revient sans cesse ?
3. Réécrivez le déroulement en trois temps.
4. La réponse de la base se perd en route. Le client a-t-il acheté ?

**Solution**

1. **La boucle recommence, et la carte est débitée une seconde fois.** La banque ne fait pas partie de la transaction.
2. **La boucle tourne sans fin.** On limite à cinq essais, avec une attente un peu plus longue et au hasard entre deux.
3. **Réserver, payer, confirmer.** Une première transaction réserve la place pour dix minutes. Puis on paie, avec un numéro d'achat unique que la banque reconnaît. Une seconde transaction confirme.
4. **On ne sait pas encore.** On relit l'achat avec son numéro unique, au lieu de le refaire à l'aveugle.

## Exercice 6 — Le prix du doute

**Difficulté : 4/5**

**Énoncé.** Une écriture prend $s = l$, puis attend $e > s$.

1. L'erreur vaut 4 ms. Quand l'heure affichée est 100 ms, quel est $s$ ? À quelle heure affichée l'attente finit-elle ?
2. Des écritures se suivent sur la **même** ligne. Combien par seconde au plus ?
3. Une panne du récepteur satellite fait monter l'erreur à 50 ms. Que devient cette limite ?
4. Mille personnes incrémentent le même compteur de visites. Que faire ?

![Une écriture prend 104 ms pour horodatage quand l'horloge affiche 100, puis attend que l'horloge affiche 108, où l'heure au plus tôt dépasse 104](img/news-ex-doute.svg)

**Sur le schéma.**

- **Barre bleue.** À 100 ms affichées, l'heure vraie est entre 96 et 104.
- **Trait orange.** L'écriture choisit 104.
- **Barre verte.** À 108 ms affichées, l'heure vraie est entre 104 et 112.
- **Interprétation.** Le doute est passé : 104 appartient au passé pour tout le monde.

**Solution**

1. **$s = 104$ ms, et l'attente finit juste après 108 ms.** Alors $e = 108 - 4 = 104$. On a attendu 8 ms.
2. **125.** $1\,000 / 8 = 125$.
3. **10 par seconde.** $1\,000 / 100 = 10$. La base reste juste, et devient lente. On surveille donc cette erreur.
4. **Répartir le compteur sur cent lignes**, choisies au hasard, puis les additionner à la lecture. On peut aussi réunir plusieurs visites en une écriture.

## Exercice 7 — La limite de la lumière (exercice pivot : physique)

**Difficulté : 5/5**

**Énoncé.** Dans une fibre optique, la lumière parcourt environ 200 000 km chaque seconde. Paris et Montréal sont à 5 500 km, Paris et Francfort à 480 km, Paris et Sydney à 17 000 km.

**Rappel.** Le cours [mouvements et vitesse moyenne](../../physique/fil-2-mouvement/mouvements-vitesse-moyenne.md) relie distance, vitesse et durée : $v = \dfrac{d}{t}$, donc $t = \dfrac{d}{v}$.

1. Établissez la durée minimale d'un aller-retour en fonction de $d$.
2. Calculez-la pour les trois villes. Pourquoi mesure-t-on toujours plus ?
3. Une page fait 12 écritures l'une après l'autre, depuis Montréal vers un chef à Paris. Quelle durée minimale ? Comment faire mieux ?
4. Un vendeur promet des écritures en 20 ms, avec une majorité répartie entre Paris, Montréal et Sydney. Est-ce possible ?

**Solution**

1. **On applique la relation à deux trajets.**

::: demonstration

**Données.** Deux villes à la distance $d$ (km), et un signal de vitesse $v = 200\,000$ km/s.

**On cherche.** La durée minimale $r$ d'un aller-retour, en millisecondes.

**Raisonnement.** Démonstration directe : aucun message ne va plus vite que le signal dans la fibre.

:::: calcul Deux trajets à vitesse connue
- [3] Le message parcourt au moins $d$ à l'aller et $d$ au retour, donc $2\,d$.
- [4] La durée vaut $\dfrac{2\,d}{v}$, en secondes.
- [4] En millisecondes, $v = 200$ km/ms.
- [1] Il reste :

  $$r = \frac{2\,d}{200} = \frac{d}{100}$$

::::

**Conclusion.** Un aller-retour dure au moins $d/100$ millisecondes, avec $d$ en kilomètres. Cent kilomètres coûtent une milliseconde.

:::

2. **55 ms, 4,8 ms et 170 ms.** Les câbles font des détours, et chaque équipement traversé ajoute un peu d'attente.

3. **660 ms.** $12 \times 55$. On envoie les douze ordres en une seule fois : un aller-retour suffit, soit 55 ms.

4. **Non.** Une majorité de trois copies en demande deux. Les deux villes les plus proches sont à 5 500 km, donc 55 ms au moins. Aucun logiciel ne va plus vite que la lumière.

```python run
SPEED = 200  # km per ms in a fibre

CITIES = {"Francfort": 480, "Montréal": 5500, "Sydney": 17000}


def round_trip(distance):
    return 2 * distance / SPEED


for city, distance in CITIES.items():
    text = f"{round_trip(distance):.1f}".replace(".", ",")
    print(f"Paris-{city} : au moins {text} ms")

one = round_trip(CITIES["Montréal"])
print("12 écritures séparées :", round(12 * one), "ms")
print("12 écritures groupées :", round(one), "ms")


def majority_wait(replies):
    """The leader counts for one copy."""
    copies = len(replies) + 1
    return sorted(replies)[copies // 2 - 1]


print("majorité, 5 copies :", majority_wait([1, 10, 20, 80]), "ms")
print("sans la copie voisine :", majority_wait([10, 20, 80, 9999]), "ms")
```

**Ce que cela représente.**

- **Données.** Une distance et la vitesse de la lumière dans la fibre.
- **Méthode.** On calcule $r = 2\,d / v$.
- **Résultat.** $r = 55$ ms entre Paris et Montréal.
- **Interprétation.** La distance fixe un plancher. Le seul remède est de rapprocher les données, ou de faire moins de trajets.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que fait le chef d'un morceau ?
2. Combien de pannes supportent cinq copies ?
3. Pourquoi attendre avant de rendre une écriture visible ?
4. Pourquoi éviter des numéros qui se suivent ?
5. Vous hésitez encore sur la règle des majorités. Quel cours revoir ?

**Solution**

1. **Il ordonne les écritures et attend la majorité.** À revoir : [Des morceaux, chacun avec son chef](#des-morceaux-chacun-avec-son-chef).
2. **Deux.** À revoir : [Combien de pannes supporter](#combien-de-pannes-supporter).
3. **Pour que son horodatage soit passé pour tout le monde.** À revoir : [Attendre la fin du doute](#attendre-la-fin-du-doute).
4. **Ils envoient tout au même chef.** À revoir : [Exercice 4](#exercice-4-la-page-brulante).
5. **Répartir une base.** À revoir : [répartir une base](repartir-une-base.md).

## L'essentiel

- Une base SQL répartie garde les transactions et survit à la perte d'une ville.
- Chaque morceau a un chef et une majorité.
- On compte les villes, pas seulement les copies.
- L'horloge avoue son erreur, et l'on attend la fin du doute.
- Une transaction refusée se rejoue, sans payer deux fois.
- Quatre formules :
  - $\boldsymbol{F = \lfloor (N - 1)/2 \rfloor}$ pour les pannes supportées
  - $\boldsymbol{T = r_c + r_m}$ pour une écriture
  - $\boldsymbol{t_a = 2\,\varepsilon}$ pour l'attente du doute
  - $\boldsymbol{r = 2\,d / v}$ pour l'aller-retour minimal
- Image mentale : trois guichets et un registre.

# Récapitulatif / antisèche

| Situation | Bon réflexe |
|---|---|
| Un seul site, peu d'écritures | un serveur et une copie de secours |
| Survivre à la perte d'une ville | trois villes au moins |
| Écritures lentes | rapprocher le chef de ceux qui écrivent |
| Un serveur brûlant | une clé qui se disperse |
| Conflits fréquents | transactions courtes, essais limités |
| Beaucoup d'allers-retours | grouper les ordres |

# Ressources et liens

## Sources du cours

- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf) : ressource R5.Real.10.
- [Google Research, *Spanner: Google's Globally-Distributed Database* (2012)](https://research.google/pubs/spanner-googles-globally-distributed-database-2/) : l'horloge à intervalle et l'attente, en anglais.
- [Notes du cours de systèmes répartis sur Spanner, MIT](http://nil.csail.mit.edu/6.824/2021/notes/l-spanner.txt) : une explication par questions, en anglais.
- [D. Ongaro et J. Ousterhout, *In Search of an Understandable Consensus Algorithm*, université Stanford](https://web.stanford.edu/~ouster/cgi-bin/papers/raft-atc14.pdf) : le chef et la majorité, en anglais.
- [Documentation de CockroachDB : l'architecture](https://www.cockroachlabs.com/docs/stable/architecture/overview) : morceaux, chefs et transactions, en anglais.

## Vidéos et liens

- [Raft expliqué par une animation](https://raft.github.io/) : regardez un chef tomber, en anglais.
- [Vidéos : consensus et bases réparties (YouTube)](https://www.youtube.com/results?search_query=consensus+raft+base+de+donnees+distribuee+explication)
