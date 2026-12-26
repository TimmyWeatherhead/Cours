---
id: Timmy-INF-ARC-CHAR-001
titre: Monter en charge, servir dix fois plus de visiteurs
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, architecture, montée en charge, cache, répartiteur, cdn, amdahl, performance, dérivée]
metiers: [Applications métier]
ordre: 9
resume: On double le nombre de serveurs, et le site va à peine plus vite. Parfois, il ralentit. Ajouter des machines ne suffit pas, il faut savoir ce qui les freine. Ce cours montre comment répartir les visiteurs, garder les réponses déjà calculées, prévoir le gain avant d'acheter, et trouver le nombre de serveurs au-delà duquel tout empire.
---

> **Fil rouge Architecture des applications** · **Vient de** : [conteneurs et Kubernetes](conteneurs-kubernetes.md), [architecture événementielle](architecture-evenementielle.md) · **Sert à** : [observabilité et fiabilité](observabilite-fiabilite.md), [choisir son architecture](choisir-son-architecture.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.08 « Qualité de développement » ; apprentissage critique « AC32.01 : Anticiper les résultats de diverses métriques (temps d'exécution, occupation mémoire, montée en charge...) »

**À la fin de ce cours, vous saurez :**

- compter les serveurs nécessaires (exercice 1) ;
- prévoir le gain d'un ajout de machines (exercice 2) ;
- calculer la disponibilité de deux serveurs côte à côte (exercice 3) ;
- mesurer l'effet d'un cache (exercices 4 et 5) ;
- éviter la ruée sur la base et trouver le nombre idéal de serveurs (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un plus gros guichet, ou plus de guichets

La file s'allonge à la poste. On peut remplacer l'employé par un champion de vitesse. On peut aussi ouvrir d'autres guichets.

- **Grandir en hauteur** (*scale up*) : une machine plus puissante. C'est simple, et limité par la plus grosse machine du marché.
- **Grandir en largeur** (*scale out*) : plusieurs machines ordinaires. On va plus loin, et une panne n'arrête pas tout. Il faut alors répartir le travail.

Un **répartiteur de charge** (*load balancer*) reçoit les demandes et les distribue. Il écarte les serveurs qui ne répondent plus.

::: facile
On peut prendre 1 machine plus forte.
On peut prendre plusieurs machines.
Un aiguilleur envoie chaque visiteur vers une machine libre.
:::

## Répondre sans recalculer

La réponse la plus rapide est celle que l'on a déjà. Un **cache** garde une copie d'un résultat, plus près du visiteur ou plus rapide à lire.

![Le trajet d'une demande : navigateur, réseau de diffusion, répartiteur, serveurs, cache, base ; chaque étage arrête une partie des demandes](img/char-etages.svg)

**Sur le schéma.**

- **Réseau de diffusion.** En anglais, CDN (*Content Delivery Network*). Il garde les images et les fichiers près des visiteurs.
- **Cache partagé.** Il garde en mémoire les fiches les plus lues.
- **Base.** Elle ne reçoit que ce que personne n'a su répondre.
- **Interprétation.** Chaque étage arrête une partie du travail. La base, la plus difficile à multiplier, est protégée.

::: facile
On garde les réponses déjà calculées.
Le visiteur suivant est servi tout de suite.
La base de données travaille moins.
:::

## Il reste toujours un passage étroit

Dans un sablier, seule la largeur du col compte. Une application a aussi son **goulot** : la ressource saturée en premier. Accélérer autre chose ne change rien.

On le trouve en mesurant, pour chaque ressource, trois nombres : son taux d'occupation, la longueur de sa file d'attente et ses erreurs. Le processeur à 30 % avec une base qui fait attendre 200 demandes désigne la base.

::: facile
1 seul endroit freine tout le reste.
On le cherche avec des mesures.
On répare cet endroit en premier.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| débit | demandes servies par seconde | 1 200 par seconde |
| latence | durée d'une réponse | 80 ms |
| taux de succès du cache | part des demandes trouvées dans le cache | 90 % |
| durée de vie (TTL, *time to live*) | temps pendant lequel la copie est gardée | 60 s |
| invalider | retirer une copie devenue fausse | après un changement de prix |
| ruée | tous recalculent la même chose au même instant | à l'expiration d'une copie |

::: facile
Débit : combien par seconde.
Latence : combien de temps pour 1.
Durée de vie : quand jeter la copie.
:::

# Les règles et les outils

## Répartir les demandes

| Règle | Principe | Convient à |
|---|---|---|
| chacun son tour | le suivant dans la liste | des demandes toutes semblables |
| le moins occupé | celui qui a le moins de demandes en cours | des durées très variables |
| par clé | toujours le même serveur pour une même clé | un cache local |

Les serveurs doivent rester [sans état](architecture-trois-couches.md). Sinon, un visiteur envoyé ailleurs perd son panier.

## Prévoir le gain : la loi d'Amdahl

Un traitement a une part $s$ qui ne se partage pas : ouvrir la connexion, écrire dans un seul fichier, attendre un verrou. Le reste, $1 - s$, se partage entre $n$ machines. L'accélération vaut :

$$A(n) = \frac{1}{s + \dfrac{1 - s}{n}}$$

::: demonstration La loi d'Amdahl

**Données.** Un traitement dure $T_1$ sur une machine. Une part $s$ de cette durée, avec $0 < s < 1$, ne se partage pas. Le reste se partage également entre $n$ machines.

**On cherche.** L'accélération $A(n) = T_1/T_n$.

**Raisonnement.** Démonstration directe : on écrit la nouvelle durée, puis on fait le rapport.

:::: calcul Faire le rapport des durées
- [3] La part commune garde sa durée : $s\,T_1$.
- [3] La part partagée devient $\dfrac{(1 - s)\,T_1}{n}$.
- [4] La nouvelle durée est leur somme : $T_n = T_1\left(s + \dfrac{1 - s}{n}\right)$.
- [4] On divise $T_1$ par $T_n$ : $T_1$ se simplifie.
- [1] On obtient :

  $$A(n) = \frac{1}{s + \dfrac{1 - s}{n}}$$

::::

**Conclusion.** L'accélération est sans unité. Quand $n$ grandit sans fin, elle s'approche de $1/s$ sans l'atteindre.

**Source.** [Gene Amdahl, *Validity of the single processor approach*, 1967, copie de l'université de Berkeley](https://inst.eecs.berkeley.edu/~n252/paper/Amdahl.pdf).

:::

Avec 10 % de part commune, on ne dépassera jamais 10 fois, même avec mille machines. Réduire $s$ rapporte alors plus qu'acheter.

![Accélération selon le nombre de machines : avec 5 pour cent de part commune elle tend vers 20, avec 10 pour cent vers 10, avec 25 pour cent vers 4](img/char-amdahl.svg)

**Sur le graphe.**

- **Droite grise.** Le partage parfait : $n$ machines, $n$ fois plus vite.
- **Courbes.** Elles s'aplatissent d'autant plus tôt que la part commune est grande.
- **Interprétation.** Avant d'ajouter des machines, on mesure la part qui ne se partage pas.

## Mesurer un cache

On cherche d'abord dans le cache, en $t_c$. En cas d'échec, on lit la base en $t_b$. Avec un taux de succès $h$, la durée moyenne est :

$$\overline{t} = t_c + (1 - h)\,t_b$$

::: demonstration La durée moyenne avec un cache

**Données.** La lecture du cache dure $t_c$ et celle de la base $t_b$. La donnée est dans le cache avec la probabilité $h$.

**On cherche.** La durée moyenne $\overline{t}$ d'une lecture.

**Raisonnement.** Démonstration directe : on pondère les deux durées possibles par leurs probabilités.

:::: calcul Pondérer deux durées
- [3] Succès, probabilité $h$ : la lecture dure $t_c$.
- [3] Échec, probabilité $1 - h$ : elle dure $t_c + t_b$, car on a déjà cherché dans le cache.
- [4] La moyenne vaut $h\,t_c + (1 - h)\,(t_c + t_b)$. On développe : les termes en $h\,t_c$ s'annulent.
- [1] Il reste :

  $$\overline{t} = t_c + (1 - h)\,t_b$$

::::

**Conclusion.** La durée moyenne est $t_c + (1 - h)\,t_b$, en millisecondes par exemple. La base reçoit seulement la part $1 - h$ des demandes.

:::

**Attention au dernier dixième.** Passer de 90 % à 99 % de succès paraît modeste. La base reçoit pourtant 1 % des demandes au lieu de 10 % : dix fois moins.

## Garder un cache juste

- **Une durée de vie** pour chaque copie. Une photo se garde un an, un stock quelques secondes.
- **Effacer après l'écriture.** On écrit dans la base, puis on retire la copie. La lecture suivante la recrée.
- **Ne jamais partager une page personnelle.** Une copie du compte de Léa ne doit pas être servie à Paul.
- **Prévoir le cache vide.** Au redémarrage, tout arrive sur la base. On réchauffe le cache avant d'ouvrir.

## Multiplier la base en dernier

On ajoute d'abord les [index utiles](../bases-de-donnees/index-requetes-rapides.md), puis un cache, puis des copies en lecture. Le découpage des données entre serveurs vient en dernier, car il complique tout. Le cours [répartir une base](../bases-de-donnees/repartir-une-base.md) détaille ces étapes.

Pour un travail qui peut attendre, une [file de messages](architecture-evenementielle.md) lisse le pic : on le range à midi, on le traite à midi dix.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Conteneurs<br/>(BAC+3)"] --> C["Monter en charge<br/>(BAC+3)"]
    B["Événements<br/>(BAC+3)"] --> C
    C --> D["Observabilité<br/>(BAC+3)"]
    C --> E["Choisir son architecture<br/>(BAC+3)"]
```

L'autoscaler vu avec les [conteneurs](conteneurs-kubernetes.md) règle le nombre de copies. Ce cours dit jusqu'où cela sert.

# Exemple travaillé

**Préparer le vendredi des soldes.** On attend 3 000 demandes par seconde. Un serveur en tient 500, et l'on ne veut pas dépasser 70 % de charge.

**Étape 1, le réseau de diffusion.** 60 % des demandes sont des images et des fichiers. Il en reste $3\,000 \times 0{,}40 = 1\,200$ par seconde.

**Étape 2, les serveurs.** Chacun prend au plus $500 \times 0{,}70 = 350$ demandes. $1\,200/350 \approx 3{,}4$ : il en faut 4, plus 1 de réserve en cas de panne, soit 5.

**Étape 3, le cache.** Chaque page demande 3 lectures, donc 3 600 lectures par seconde. Avec 90 % de succès, la base en reçoit 360.

**Étape 4, vérifier le maillon suivant.** La base tient 600 lectures par seconde : elle suffit. Avec 80 % de succès, elle en recevrait 720 et céderait. Le taux de succès du cache est donc à surveiller ce jour-là.

```python run
import math


def plan(requests, static=0.60, per_server=500, load=0.70,
         reads=3, hits=0.90):
    """Servers to run and reads that reach the database."""
    dynamic = requests * (1 - static)
    servers = math.ceil(dynamic / (per_server * load)) + 1
    return servers, round(dynamic * reads * (1 - hits))


DATABASE_LIMIT = 600
for hits in (0.95, 0.90, 0.80, 0):
    servers, reads = plan(3000, hits=hits)
    verdict = "tient" if reads <= DATABASE_LIMIT else "cède"
    print(f"cache à {hits:.0%} : {servers} serveurs,",
          reads, "lectures/s, la base", verdict)
```

# Pièges classiques

> **Piège classique** : ajouter des serveurs sans mesurer. **Copie fautive :** « C'est lent, on passe de 4 à 8. » **Diagnostic :** la base est saturée, et huit serveurs l'interrogent deux fois plus. **Correction :** chercher d'abord le goulot.

> **Piège n°2** : tester avec une seule page. **Copie fautive :** « J'ai atteint 5 000 par seconde sur l'accueil. » **Diagnostic :** l'accueil est dans le cache, pas la recherche. **Correction :** un mélange de demandes proche du réel.

> **Piège n°3** : mettre en cache la page d'un client connecté. **Copie fautive :** « Tout passe par le réseau de diffusion. » **Diagnostic :** un visiteur voit l'adresse d'un autre. **Correction :** `Cache-Control: private` ou `no-store` pour ces pages.

> **Piège n°4** : doubler les serveurs et garder un seul répartiteur. **Copie fautive :** « Nous sommes protégés des pannes. » **Diagnostic :** la panne du répartiteur coupe tout. **Correction :** deux répartiteurs, ou un service géré.

> **Piège n°5** : confondre débit et latence. **Copie fautive :** « Deux fois plus de serveurs, donc deux fois plus rapide. » **Diagnostic :** on sert deux fois plus de monde, chacun attend autant. **Correction :** dire lequel des deux on veut améliorer.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Combien de serveurs ?

**Difficulté : 1/5**

**Énoncé.** Un serveur tient 500 demandes par seconde. On en attend 3 000.

1. Combien de serveurs faut-il au minimum ?
2. On veut rester sous 70 % de charge. Combien en faut-il ?
3. On veut en plus supporter la panne d'un serveur. Combien ?

**Solution**

1. **6.** $3\,000/500 = 6$.
2. **9.** $3\,000/350 \approx 8{,}6$, arrondi à 9.
3. **10.** Si l'un tombe, il en reste 9.

## Exercice 2 — Huit fois plus de machines

**Difficulté : 2/5**

**Énoncé.** 90 % d'un calcul se partage. On passe de 1 à 8 machines.

1. Quelle est l'accélération ?
2. Quelle est la limite avec un nombre immense de machines ?
3. On ramène la part commune de 10 % à 5 %, avec 8 machines. Que gagne-t-on ?

**Solution**

1. **4,7.** $A(8) = \dfrac{1}{0{,}10 + 0{,}90/8} = \dfrac{1}{0{,}2125} \approx 4{,}7$.
2. **10.** $1/s = 1/0{,}10$.
3. **5,9.** $\dfrac{1}{0{,}05 + 0{,}95/8} = \dfrac{1}{0{,}16875} \approx 5{,}9$. En comparaison, garder 10 % de part commune et passer à 16 machines donne 6,4, pour un prix double.

## Exercice 3 — Deux valent mieux qu'un

**Difficulté : 2/5**

**Énoncé.** Un serveur est disponible à 99 %. On en place deux derrière un répartiteur. Un seul suffit pour servir tout le monde.

1. Quelle est la disponibilité des deux serveurs ensemble ?
2. Le répartiteur est disponible à 99,95 %. Que devient celle du site ?
3. Les deux serveurs sont dans la même salle. Que pensez-vous du calcul ?

**Solution**

1. **99,99 %.** Il faut que les deux tombent ensemble : $1 - 0{,}01^2 = 0{,}9999$.
2. **99,94 %.** Le répartiteur est en série : $0{,}9995 \times 0{,}9999 \approx 0{,}9994$.
3. **Il est trop optimiste.** Une coupure de courant arrête les deux. Le calcul suppose des pannes indépendantes : on place les serveurs dans deux bâtiments.

## Exercice 4 — Deux millisecondes, ou cinquante

**Difficulté : 3/5**

**Énoncé.** Le cache répond en 2 ms et la base en 50 ms. Le taux de succès est de 80 %.

1. Quelle est la durée moyenne d'une lecture ?
2. Quel taux de succès faut-il pour descendre à 5 ms ?
3. À partir de quel taux de succès le cache fait-il gagner du temps ?

**Solution**

1. **12 ms.** $2 + 0{,}20 \times 50 = 12$.
2. **94 %.** On résout $2 + (1 - h) \times 50 = 5$, donc $1 - h = 0{,}06$.
3. **4 %.** Il faut $2 + (1 - h) \times 50 < 50$, donc $h > 2/50$. Un cache rarement utile ajoute seulement un détour.

## Exercice 5 — De quatre-vingt-dix à quatre-vingt-dix-neuf

**Difficulté : 3/5**

**Énoncé.** La boutique reçoit 4 000 lectures par seconde. Le taux de succès passe de 90 % à 99 %.

1. Combien de lectures la base reçoit-elle avant et après ?
2. Le cache tombe en panne. Combien en reçoit-elle ?
3. Que prévoyez-vous ?

**Solution**

1. **400, puis 40 par seconde.**
2. **4 000 par seconde**, soit cent fois plus que d'habitude. Un excellent cache cache aussi un risque.
3. **Plusieurs serveurs de cache**, qui se remplacent. **Une limite de débit** devant la base : mieux vaut refuser une partie des visiteurs que de perdre la base pour tous.

## Exercice 6 — La ruée de midi

**Difficulté : 4/5**

**Énoncé.** La page d'accueil est gardée 60 s. La recalculer prend 0,5 s. Elle reçoit 1 000 demandes par seconde.

1. À l'expiration, combien de demandes lancent le même calcul ?
2. Proposez une protection, puis lisez la simulation.
3. Dix mille fiches ont été mises en cache en même temps, avec la même durée de vie. Quel est le danger ? Quel remède ?

**Solution**

1. **Environ 500.** Pendant 0,5 s, toutes les demandes trouvent le cache vide.
2. **Une seule demande recalcule.** Les autres attendent, ou reçoivent l'ancienne copie pendant ce temps.

```python run
def computations(seconds, ttl, compute_s, rate, single_flight):
    """Count the computations of one page, step by step."""
    step = 1 / rate
    fresh_until, running_until, started = 0.0, 0.0, 0
    for i in range(int(seconds * rate)):
        now = i * step
        if running_until and now >= running_until:
            fresh_until, running_until = running_until + ttl, 0.0
        if now >= fresh_until:
            if not (single_flight and running_until):
                started += 1
            running_until = running_until or now + compute_s
    return started


for protected in (False, True):
    count = computations(300, 60, 0.5, 1000, protected)
    label = "protégé" if protected else "sans protection"
    print(label, ":", count, "calculs en 5 minutes")
```

3. **Elles expirent toutes à la même seconde.** La base reçoit dix mille lectures d'un coup. On ajoute un peu de hasard à la durée de vie : entre 50 et 70 s, par exemple.

## Exercice 7 — Le serveur de trop (exercice pivot : maximum d'une fonction)

**Difficulté : 5/5**

**Énoncé.** Les serveurs partagent un verrou et se tiennent au courant deux à deux. Neil Gunther propose ce modèle pour la capacité, comparée à celle d'un seul serveur :

$$C(n) = \frac{n}{1 + \sigma\,(n - 1) + \kappa\,n\,(n - 1)}$$

Le nombre $\sigma$ mesure l'attente du verrou, et $\kappa$ les échanges deux à deux. Des mesures donnent $\sigma = 0{,}05$ et $\kappa = 0{,}0004$.

**Rappel.** Le cours [dérivées](../../mathematiques/fil-1-linearite/derivees-differentielles.md) cherche un maximum là où la dérivée s'annule en passant du positif au négatif.

1. Calculez $C(10)$. Combien de capacité perd-on par rapport à 10 serveurs parfaits ?
2. Démontrez le nombre de serveurs qui donne la plus grande capacité.
3. Calculez-le, avec la capacité obtenue. Que donnent 100 serveurs ?
4. Sur quoi agir d'abord ?

**Solution**

1. **$C(10) \approx 6{,}7$.** Le dénominateur vaut $1 + 0{,}45 + 0{,}036 = 1{,}486$. On perd un tiers de la capacité.

::: demonstration

**Données.** $0 < \sigma < 1$, $\kappa > 0$, et $n$ traité comme un nombre réel, $n \ge 1$.

**On cherche.** La valeur $n^*$ qui rend $C(n)$ maximal.

**Raisonnement.** Démonstration directe : on étudie le signe de la dérivée d'un quotient.

:::: calcul Étudier le signe de la dérivée
- [3] On note $q(n) = 1 + \sigma\,(n - 1) + \kappa\,n\,(n - 1)$, qui est positif. Alors $C = n/q$.
- [3] La dérivée d'un quotient donne $C' = \dfrac{q - n\,q'}{q^2}$, avec $q' = \sigma + \kappa\,(2n - 1)$.
- [4] On développe le numérateur : $q - n\,q' = 1 - \sigma - \kappa\,n^2$.
- [4] Il est positif avant $\sqrt{(1 - \sigma)/\kappa}$ et négatif après. $C$ monte, puis descend.
- [1] Le maximum est atteint en :

  $$n^* = \sqrt{\frac{1 - \sigma}{\kappa}}$$

::::

**Conclusion.** La capacité est maximale pour $n^*$ serveurs (nombre sans unité). Au-delà, chaque serveur ajouté la fait baisser.

:::

2. **Une vérification.** Si $\kappa$ tend vers 0, $n^*$ grandit sans fin. On retrouve alors la loi d'Amdahl, qui n'a pas de maximum.

3. **49 serveurs, pour une capacité de 11,3.** $n^* = \sqrt{0{,}95/0{,}0004} \approx 48{,}7$. Avec 100 serveurs, $C(100) \approx 10{,}1$ : on paie le double pour servir moins de monde.

![Capacité selon le nombre de serveurs : la courbe monte jusqu'à 11,3 pour 49 serveurs, puis redescend à 10,1 pour 100 serveurs](img/char-ex-capacite.svg)

**Sur le graphe.**

- **Partie qui monte.** Les premiers serveurs rapportent beaucoup.
- **Sommet.** Au-delà de 49 serveurs, la coordination coûte plus que le travail.
- **Interprétation.** La courbe est très plate près du sommet : 25 serveurs donnent déjà 10,2.

4. **Sur les échanges deux à deux et sur le verrou.** Diviser $\kappa$ par 4 double $n^*$. En pratique : moins de données partagées, des lots, un verrou plus court. Et on s'arrête à 25 serveurs, bien avant le sommet.

```python run
import math

SIGMA, KAPPA = 0.05, 0.0004


def capacity(n, sigma=SIGMA, kappa=KAPPA):
    return n / (1 + sigma * (n - 1) + kappa * n * (n - 1))


for n in (1, 10, 25, 49, 100):
    print(n, "serveur(s) : capacité",
          f"{capacity(n):.1f}".replace(".", ","))
best = max(range(1, 201), key=capacity)
formula = math.sqrt((1 - SIGMA) / KAPPA)
print("meilleur entier :", best, "| formule :",
      f"{formula:.1f}".replace(".", ","))
print("échanges divisés par 4 :",
      round(math.sqrt((1 - SIGMA) / (KAPPA / 4))), "serveurs")
```

**Ce que cela représente.**

- **Données.** Deux freins mesurés, $\sigma$ et $\kappa$.
- **Méthode.** On calcule $n^* = \sqrt{(1 - \sigma)/\kappa}$.
- **Résultat.** $n^* \approx 49$ et $C(n^*) \approx 11{,}3$.
- **Interprétation.** Un système a une taille idéale. Quelques mesures à 2, 4 et 8 serveurs permettent de la prévoir.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que fait un répartiteur de charge ?
2. Que dit la loi d'Amdahl quand 10 % du travail ne se partage pas ?
3. Pourquoi passer de 90 % à 99 % de succès change-t-il beaucoup la charge de la base ?
4. Comment éviter la ruée à l'expiration d'une copie ?
5. Un client modifie son profil et relit l'ancien sur une copie de la base. Quel cours explique ce retard ?

**Solution**

1. **Il distribue les demandes et écarte les serveurs en panne.** À revoir : [Un plus gros guichet, ou plus de guichets](#un-plus-gros-guichet-ou-plus-de-guichets).
2. **On ne dépassera pas 10 fois plus vite.** À revoir : [Prévoir le gain : la loi d'Amdahl](#prevoir-le-gain-la-loi-d-amdahl).
3. **Elle reçoit 1 % des demandes au lieu de 10 %.** À revoir : [Mesurer un cache](#mesurer-un-cache).
4. **Une seule demande recalcule, et les durées de vie varient un peu.** À revoir : [exercice 6](#exercice-6-la-ruee-de-midi).
5. **Le retard de copie.** À revoir : [répartir une base sur plusieurs serveurs](../bases-de-donnees/repartir-une-base.md).

## L'essentiel

- On mesure, on trouve le goulot, puis on agit dessus.
- Des serveurs sans état se multiplient derrière un répartiteur.
- La réponse la plus rapide est déjà dans un cache.
- Un cache a une durée de vie, et ne partage rien de personnel.
- On multiplie la base en dernier.
- Trois formules :
  - $\boldsymbol{A(n) = \dfrac{1}{s + \dfrac{1 - s}{n}}}$ pour l'accélération
  - $\boldsymbol{\overline{t} = t_c + (1 - h)\,t_b}$ pour la durée avec un cache
  - $\boldsymbol{n^* = \sqrt{\dfrac{1 - \sigma}{\kappa}}}$ pour la taille idéale
- Image mentale : le sablier. Élargir le verre ne sert à rien tant que le col reste étroit.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Savoir quoi améliorer | occupation, file, erreurs de chaque ressource | Il reste toujours un passage étroit |
| Compter les serveurs | débit ÷ (capacité × charge visée), plus 1 | Exemple travaillé |
| Prévoir un gain | mesurer la part commune $s$ | La loi d'Amdahl |
| Soulager la base | un cache avec un bon taux de succès | Mesurer un cache |
| Protéger la base d'une ruée | un seul recalcul, durées variées | Exercice 6 |
| Lisser un pic | une file de messages | Multiplier la base en dernier |
| Savoir où s'arrêter | $n^*$, et rester bien en dessous | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Gene Amdahl, *Validity of the single processor approach*, 1967, copie de l'université de Berkeley](https://inst.eecs.berkeley.edu/~n252/paper/Amdahl.pdf) : la limite du partage.
- [David Karger et ses coauteurs, *Web Caching with Consistent Hashing*, MIT, 1999](https://people.csail.mit.edu/karger/Papers/web.pdf) : répartir les copies entre plusieurs caches.
- [RFC 9111, les caches HTTP](https://www.rfc-editor.org/rfc/rfc9111) : durée de vie, copies privées et partagées.
- [Edward Lazowska et ses coauteurs, *Quantitative System Performance*, université de Washington, 1984](https://homes.cs.washington.edu/~lazowska/qsp/) : trouver le goulot par le calcul.
- [Neil Gunther, *A General Theory of Computational Scalability*, 2008](https://arxiv.org/abs/0808.1431) : le modèle de l'exercice 7.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Redis, choisir les copies à retirer](https://redis.io/docs/latest/develop/reference/eviction/) : que faire quand la mémoire du cache est pleine.
- [Vidéos : répartiteur de charge et cache (YouTube)](https://www.youtube.com/results?search_query=load+balancer+cache+redis+cours+architecture)
