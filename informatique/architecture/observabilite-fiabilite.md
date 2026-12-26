---
id: Timmy-INF-ARC-OBSE-001
titre: Observabilité et fiabilité, savoir avant le client que le site va mal
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, architecture, observabilité, supervision, slo, budget d'erreur, trace, percentile]
metiers: [Applications métier]
ordre: 11
resume: Tous les voyants sont verts. Pourtant le téléphone sonne, et un client dit que le site ne marche plus. Mesurer le processeur ne dit pas ce que vit le client. Ce cours montre comment suivre une demande de bout en bout, fixer un objectif réaliste, dépenser un budget d'erreur au lieu de viser la perfection, et ne réveiller quelqu'un que lorsque cela en vaut la peine.
---

> **Fil rouge Architecture des applications** · **Vient de** : [intégration et déploiement continus](integration-deploiement-continus.md), [monter en charge](monter-en-charge.md) · **Sert à** : [choisir son architecture](choisir-son-architecture.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Deploi.08 « Continuité de service » ; apprentissage critique « AC32.01 : Anticiper les résultats de diverses métriques (temps d'exécution, occupation mémoire, montée en charge...) »

**À la fin de ce cours, vous saurez :**

- calculer un budget d'erreur et ce qu'il en reste (exercice 1) ;
- lire les trois mesures d'un service (exercice 2) ;
- choisir ce qui mérite une alerte (exercice 3) ;
- trouver l'étape qui ralentit une demande (exercice 4) ;
- protéger les journaux, mener un retour d'expérience et calculer un percentile (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le tableau de bord et la boîte noire

Dans une voiture, un voyant dit « le moteur chauffe ». Il annonce un problème prévu. Pour comprendre une panne inconnue, le garagiste a besoin de plus : l'historique, les capteurs, la suite des événements.

- **Superviser**, c'est surveiller des problèmes que l'on connaît déjà.
- Rendre un système **observable**, c'est pouvoir répondre à une question que l'on n'avait pas prévue, sans modifier le programme.

::: facile
Un voyant annonce une panne connue.
Pour une panne nouvelle, il faut des traces.
On les prépare avant la panne.
:::

## Trois sortes de signaux

![Trois signaux : la mesure dit qu'il y a un problème, la trace dit où, le journal dit pourquoi](img/obs-signaux.svg)

**Sur le schéma.**

- **Mesures.** Des nombres au fil du temps. Elles coûtent peu et déclenchent les alertes.
- **Traces.** Le trajet d'une demande, service par service, avec la durée de chaque étape.
- **Journaux.** Le détail d'un événement, avec son contexte.
- **Interprétation.** Le même identifiant de demande relie les trois. Sans lui, on cherche une aiguille dans trois bottes de foin.

::: facile
La mesure dit : « ça va mal ».
La trace dit où.
Le journal dit pourquoi.
:::

## Viser juste, sans viser la perfection

Un train à l'heure 100 fois sur 100 coûterait une fortune. Un voyageur est content à 98 %.

Un site suit la même logique. On choisit un **objectif** : par exemple, 99,9 % de demandes réussies sur 30 jours. Les 0,1 % restants forment un **budget d'erreur**. On peut le dépenser : pour livrer vite, essayer une nouveauté, faire une maintenance. Quand il est épuisé, on arrête les nouveautés et on répare.

::: facile
On accepte un petit nombre d'erreurs.
C'est comme un budget à dépenser.
Quand il est vide, on répare d'abord.
:::

## Le vocabulaire

| Sigle | Mots en entier | Exemple |
|---|---|---|
| SLI | *service level indicator*, l'indicateur mesuré | part des demandes réussies : 99,95 % |
| SLO | *service level objective*, l'objectif de l'équipe | au moins 99,9 % sur 30 jours |
| SLA | *service level agreement*, l'engagement écrit envers le client | 99,5 %, sinon remboursement |
| SRE | *site reliability engineering*, l'ingénierie de la fiabilité | le métier né chez Google |

L'objectif est plus strict que l'engagement. L'équipe est ainsi prévenue avant d'avoir à rembourser.

::: facile
Indicateur : ce que l'on mesure.
Objectif : ce que l'on veut.
Engagement : ce que l'on a promis au client.
:::

# Les règles et les outils

## Mesurer ce que vit le client

Trois mesures suffisent pour commencer sur chaque service. On les retient par le sigle anglais RED (*rate, errors, duration*) :

- **le débit** : demandes par seconde ;
- **les erreurs** : part des demandes en échec ;
- **la durée** : la médiane, et un percentile élevé, comme le 95e.

La moyenne cache les gens mal servis. Si 95 demandes durent 100 ms et 5 durent 4 s, la moyenne vaut 295 ms : personne n'a vécu cette durée.

## Écrire un journal utile

```json
{
  "date": "2026-03-02T08:30:12Z",
  "niveau": "erreur",
  "service": "paiement",
  "trace_id": "4bf92f35",
  "commande_id": "42",
  "message": "refus de la banque",
  "duree_ms": 830
}
```

- **Une forme régulière**, que l'on peut filtrer. Une phrase libre se cherche mal.
- **L'identifiant de trace**, transmis d'un service à l'autre.
- **Aucune donnée sensible** : ni mot de passe, ni numéro de carte, ni jeton. Un journal est copié, gardé et lu par beaucoup de gens.
- **Une durée de conservation** fixée à l'avance.

## Compter le budget d'erreur

L'objectif est $s$, sur une période $P$. Le budget d'indisponibilité vaut :

$$B = (1 - s)\,P$$

Avec $s = 99{,}9$ % et $P = 30$ jours, soit 43 200 min, le budget est de **43,2 min**.

## Prévoir la fin du budget

Le taux d'erreur mesuré est $e$. Quand $e$ dépasse $1 - s$, le budget part plus vite que prévu. Au départ d'une période neuve, il sera vide au bout de :

$$t = \frac{(1 - s)\,P}{e}$$

::: demonstration Le temps avant l'épuisement du budget

**Données.** Le trafic est régulier : $q$ demandes par minute. L'objectif est $s$, sur une période $P$. Le taux d'erreur est constant, égal à $e > 0$.

**On cherche.** Le temps $t$ au bout duquel le budget est vide.

**Raisonnement.** Démonstration directe : on compte les demandes en échec permises, puis celles déjà parties.

:::: calcul Égaler le permis et le dépensé
- [3] Sur la période, il passe $q\,P$ demandes. On accepte $(1 - s)\,q\,P$ échecs.
- [3] En un temps $t$, il se produit $e\,q\,t$ échecs.
- [4] Le budget est vide quand $e\,q\,t = (1 - s)\,q\,P$. On divise par $e\,q$, qui n'est pas nul.
- [1] On obtient :

  $$t = \frac{(1 - s)\,P}{e}$$

::::

**Conclusion.** Le budget dure $(1 - s)\,P/e$, dans l'unité de $P$. Le débit n'intervient pas.

:::

Le rapport $e/(1 - s)$ est la **vitesse de combustion**. À 1, le budget dure exactement la période. À 14,4, il est vide en un peu plus de deux jours.

## Réveiller quelqu'un, ou attendre demain

Une alerte doit répondre oui à trois questions : le client souffre-t-il ? Est-ce urgent ? La personne réveillée peut-elle agir ?

- **On alerte sur un symptôme** : « 5 % des paiements échouent ». Une cause, comme « le processeur est à 90 % », va sur le tableau de bord.
- **On mesure sur deux durées.** Une fenêtre d'une heure montre que c'est sérieux. Une fenêtre de cinq minutes montre que cela continue.
- **On joint la marche à suivre.** Une alerte sans consigne fait perdre le premier quart d'heure.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Déploiement continu<br/>(BAC+3)"] --> C["Observabilité et fiabilité<br/>(BAC+3)"]
    B["Monter en charge<br/>(BAC+3)"] --> C
    C --> D["Choisir son architecture<br/>(BAC+3)"]
```

Le canari du cours sur le [déploiement](integration-deploiement-continus.md) s'arrête grâce à ces mesures. Les bases qui les gardent sont décrites dans [mesures en continu](../bases-de-donnees/mesures-en-continu.md).

# Exemple travaillé

**Régler l'alerte du service de paiement.** L'objectif est de 99,9 % de réussite sur 30 jours.

**Étape 1, le budget.** $0{,}001 \times 43\,200 = 43{,}2$ min d'arrêt complet, ou 0,1 % d'échecs en continu.

**Étape 2, trois scénarios.**

| Taux d'erreur | Combustion | Budget vide après |
|---|---|---|
| 0,1 % | 1 | 30 jours |
| 2 % | 20 | 1,5 jour |
| 100 % | 1 000 | 43,2 min |

**Étape 3, le seuil d'alerte.** On veut être réveillé si 2 % du budget part en une heure. Une heure représente $1/720$ de la période. La combustion vaut donc $0{,}02 \times 720 = 14{,}4$, soit un taux d'erreur de 1,44 %.

**Étape 4, l'alerte lente.** Une combustion de 1 à 3 pendant des jours mérite un ticket, traité en journée.

```python run
SLO, PERIOD_H = 0.999, 30 * 24


def burn(error_rate):
    return error_rate / (1 - SLO)


def decide(rate_1h, rate_5min):
    """Wake someone only if it is serious and still going on."""
    if burn(rate_1h) >= 14.4 and burn(rate_5min) >= 14.4:
        return "appeler l'astreinte"
    if burn(rate_1h) >= 14.4:
        return "terminé, à lire demain"
    if burn(rate_1h) > 1:
        return "ouvrir un ticket"
    return "rien"


CASES = [("ordinaire", 0.0005, 0.0004), ("légère fuite", 0.002, 0.002),
         ("panne en cours", 0.03, 0.04), ("panne finie", 0.03, 0.0)]
for name, hour, five in CASES:
    left = PERIOD_H / burn(hour)
    print(f"{name} : combustion {burn(hour):.1f}".replace(".", ","),
          f"| budget pour {left:.0f} h |", decide(hour, five))
```

# Pièges classiques

> **Piège classique** : surveiller la machine, et oublier le client. **Copie fautive :** « Le processeur est à 20 %, tout va bien. » **Diagnostic :** le service répond vite… des erreurs. **Correction :** mesurer les réussites et les durées vues de l'extérieur.

> **Piège n°2** : viser 100 %. **Copie fautive :** « Zéro panne, c'est notre objectif. » **Diagnostic :** le réseau du client lui-même n'y arrive pas, et chaque neuf coûte plus cher. **Correction :** un objectif que le client remarque.

> **Piège n°3** : alerter sur tout. **Copie fautive :** « Deux cents alertes par nuit, on les coupe. » **Diagnostic :** la vraie passe au milieu. **Correction :** une alerte doit demander une action.

> **Piège n°4** : faire la moyenne des percentiles. **Copie fautive :** « 100 ms et 900 ms : le 95e percentile global est de 500 ms. » **Diagnostic :** un serveur traite dix fois plus de demandes que l'autre. **Correction :** additionner les histogrammes, puis calculer.

> **Piège n°5** : créer une mesure par client. **Copie fautive :** « J'ajoute l'identifiant du client à la mesure. » **Diagnostic :** cent mille clients font cent mille courbes, et l'outil s'écroule. **Correction :** l'identifiant va dans les traces et les journaux.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Ce qu'il reste à dépenser

**Difficulté : 1/5**

**Énoncé.** L'objectif est de 99,9 % sur 30 jours. Il y a eu deux pannes complètes, de 12 et 25 min.

1. Quel est le budget ? Combien en reste-t-il ?
2. L'objectif passe à 99,99 %. Que devient le budget ?
3. L'équipe veut livrer une grosse nouveauté demain. Que conseillez-vous ?

**Solution**

1. **43,2 min, et il en reste 6,2.** $43{,}2 - 37 = 6{,}2$.
2. **4,3 min.** Une personne réveillée n'a même pas le temps d'allumer son ordinateur : il faudrait des réparations automatiques.
3. **D'attendre, ou de livrer avec un canari très prudent.** Un seul incident de 7 min dépasserait l'objectif.

## Exercice 2 — Trois nombres pour un service

**Difficulté : 2/5**

**Énoncé.** En 10 min, le service a reçu 60 000 demandes, dont 120 en échec. La médiane est de 80 ms et le 95e percentile de 900 ms.

1. Quel est le débit ? Quel est le taux d'erreur ?
2. L'objectif de 99,9 % est-il tenu ?
3. Que raconte l'écart entre 80 et 900 ms ?

**Solution**

1. **100 par seconde, 0,2 %.** $60\,000/600$ et $120/60\,000$.
2. **Pas pendant ces 10 min.** La combustion vaut 2. Sur le mois, il reste à voir.
3. **Une demande sur vingt est au moins onze fois plus lente que la médiane.** Un groupe particulier souffre : gros paniers, données absentes du cache, un serveur malade. Les traces de ces demandes le diront.

## Exercice 3 — Réveiller, ou pas ?

**Difficulté : 2/5**

**Énoncé.** Il est 3 h du matin. Pour chaque cas : appel, ticket ou rien ?

1. Le processeur est à 92 % depuis une heure, les durées sont normales.
2. 6 % des paiements échouent depuis dix minutes.
3. Le disque sera plein dans neuf jours.
4. Une copie du site a redémarré toute seule.

**Solution**

1. **Rien, ou un ticket.** Personne ne souffre.
2. **Appel.** Des clients sont touchés et chaque minute compte.
3. **Ticket.** C'est important, et cela attend demain matin.
4. **Rien.** Le système s'est réparé. Un ticket si cela se répète.

## Exercice 4 — Où passent les 110 millisecondes ?

**Difficulté : 3/5**

**Énoncé.** Voici la trace d'une page. Le service d'entrée appelle l'identité (10 ms). Il appelle ensuite **en même temps** le produit (70 ms, dont 55 en base) et le prix (40 ms). Il assemble enfin la page (30 ms).

1. Retrouvez la durée totale.
2. On divise par deux la durée du prix. Que gagne-t-on ?
3. On ajoute un index : la base passe de 55 à 15 ms. Quelle est la nouvelle durée ?
4. Pourquoi le gain est-il de 30 ms, et non de 40 ?

**Solution**

1. **110 ms.** $10 + \max(70 ; 40) + 30$.
2. **Rien.** Le prix attend déjà le produit.
3. **80 ms.** Le produit dure $70 - 40 = 30$ ms. Le total vaut $10 + \max(30 ; 40) + 30$.
4. **Le prix devient l'étape la plus longue.** On accélère toujours le chemin critique, et il change en route.

![Trace de la page : identité, puis produit et prix en parallèle, puis assemblage ; le produit forme le chemin critique](img/obs-trace.svg)

**Sur le schéma.**

- **Barres orange.** Le chemin critique : l'accélérer réduit le total.
- **Barre bleue.** Le prix a 30 ms de marge.
- **Interprétation.** Une trace montre en un regard ce que dix courbes ne disent pas.

## Exercice 5 — Un journal trop bavard

**Difficulté : 3/5**

**Énoncé.** Une ligne de journal contient : `connexion de lea@exemple.fr, mot de passe Soleil12, carte 4970…, durée 210 ms`.

1. Que faut-il retirer ?
2. Récrivez la ligne.
3. Le service écrit 2 Ko par demande, à 100 demandes par seconde. Quel volume par jour ? Que faire ?

**Solution**

1. **Le mot de passe et la carte, absolument.** L'adresse aussi : un identifiant interne suffit.
2. `{"message": "connexion", "client_id": "c-42", "trace_id": "4bf9…", "duree_ms": 210}`
3. **Environ 17 Go.** $2 \times 100 \times 86\,400 = 17{,}28$ millions de Ko. On garde toutes les erreurs, et une partie seulement des réussites.

## Exercice 6 — Après la panne

**Difficulté : 4/5**

**Énoncé.** 14 h 02, livraison. 14 h 05, les erreurs montent à 30 %. 14 h 20, un client téléphone. 14 h 35, retour à l'ancienne version. 14 h 37, tout est normal. Le compte rendu conclut : « Erreur de Sam, qui a oublié un index. »

1. Calculez le temps de détection et la durée de la panne.
2. Quelle part du budget de 43,2 min a été dépensée ?
3. Récrivez la conclusion, puis proposez trois actions.

**Solution**

1. **15 min avant d'être prévenu, 32 min en tout.**
2. **9,6 min, soit 22 %.** $32 \times 0{,}30 = 9{,}6$, et $9{,}6/43{,}2 \approx 0{,}22$.
3. **« La chaîne de livraison ne détecte pas un index absent, et aucune alerte n'a prévenu l'équipe. »**
   - un essai avec un volume de données réaliste avant la mise en ligne ;
   - une alerte sur le taux d'erreur, qui aurait sonné vers 14 h 10 ;
   - un canari, avec retour automatique.

   On cherche ce qui a rendu l'erreur possible. Si l'on désigne un coupable, la prochaine erreur sera cachée.

## Exercice 7 — Un percentile à partir d'un histogramme (exercice pivot : interpolation)

**Difficulté : 5/5**

**Énoncé.** Garder toutes les durées coûterait trop cher. Le service compte seulement les demandes sous quelques limites :

| Durée au plus | 100 ms | 200 ms | 500 ms | 1 000 ms |
|---|---|---|---|---|
| Nombre cumulé | 700 | 900 | 980 | 1 000 |

**Rappel.** Le cours [proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) étudie les fonctions affines : entre deux points d'une droite, les écarts sont proportionnels.

1. Dans quelle tranche se trouve le 95e percentile ?
2. Démontrez la formule qui l'estime.
3. Calculez les percentiles 50, 95 et 99.
4. Quelle est l'erreur possible sur le 95e ?

**Solution**

1. **Entre 200 et 500 ms.** La demande numéro 950 vient après les 900 premières et avant la 980e.

::: demonstration

**Données.** Dans la tranche de $a$ à $b$, le nombre cumulé passe de $F_a$ à $F_b$, avec $F_b > F_a$. On suppose les durées réparties régulièrement dans la tranche. On note $r$ le rang cherché.

**On cherche.** La durée $x$ telle que $F(x) = r$.

**Raisonnement.** Démonstration directe : sur la tranche, le nombre cumulé est une fonction affine de la durée.

:::: calcul Utiliser la proportionnalité des écarts
- [3] Les écarts sont proportionnels : $\dfrac{r - F_a}{F_b - F_a} = \dfrac{x - a}{b - a}$.
- [4] On multiplie par $b - a$, qui n'est pas nul.
- [4] On ajoute $a$ des deux côtés.
- [1] On trouve :

  $$x = a + (b - a)\,\frac{r - F_a}{F_b - F_a}$$

::::

**Conclusion.** La durée estimée est $x$, en millisecondes. Elle reste toujours entre $a$ et $b$.

:::

2. **Une vérification.** Pour $r = F_a$, on trouve $a$ ; pour $r = F_b$, on trouve $b$.

3. **71, 388 et 750 ms.** Pour le 95e : $200 + 300 \times \dfrac{50}{80} = 387{,}5$.

4. **La vraie valeur est quelque part entre 200 et 500 ms.** Si l'objectif est « 95 % sous 300 ms », cet histogramme ne permet pas de trancher. On ajoute une limite à 300 ms : on place toujours une limite **sur l'objectif**.

![Nombre cumulé de demandes selon la durée ; la ligne à 950 coupe le segment entre 200 et 500 ms à 388 ms](img/obs-ex-percentile.svg)

**Sur le graphe.**

- **Points.** Les quatre nombres connus.
- **Segments.** L'hypothèse d'une répartition régulière.
- **Interprétation.** On lit la durée là où la ligne du rang 950 coupe la courbe.

```python run
LIMITS = [0, 100, 200, 500, 1000]


def percentile(cumulated, share):
    """Estimate from cumulated counts, straight line per slice."""
    rank = share * cumulated[-1]
    for i in range(1, len(LIMITS)):
        if rank <= cumulated[i]:
            low, high = cumulated[i - 1], cumulated[i]
            width = LIMITS[i] - LIMITS[i - 1]
            return LIMITS[i - 1] + width * (rank - low) / (high - low)


service = [0, 700, 900, 980, 1000]
for share in (0.50, 0.95, 0.99):
    print(f"percentile {share:.0%} : {percentile(service, share):.0f} ms")

big = [0, 9600, 9900, 10000, 10000]       # busy, fast server
small = [0, 100, 200, 500, 1000]          # small, sick server
both = [x + y for x, y in zip(big, small)]
values = [percentile(c, 0.95) for c in (big, small, both)]
print("rapide, malade :", *(f"{v:.0f} ms" for v in values[:2]))
print("moyenne des deux :", f"{sum(values[:2]) / 2:.0f} ms")
print("ensemble, calcul juste :", f"{values[2]:.0f} ms")
```

**Ce que cela représente.**

- **Données.** Des limites de durée et des nombres cumulés $F$.
- **Méthode.** On calcule $x = a + (b - a)\,(r - F_a)/(F_b - F_a)$ dans la bonne tranche.
- **Résultat.** $x \approx 388$ ms pour le 95e percentile.
- **Interprétation.** Les nombres cumulés de deux serveurs s'additionnent. Leurs percentiles, eux, ne se moyennent pas.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que disent la mesure, la trace et le journal ?
2. Quel est le budget d'un objectif de 99,9 % sur 30 jours ?
3. Sur quoi doit porter une alerte qui réveille quelqu'un ?
4. Pourquoi l'identifiant d'un client n'a-t-il pas sa place dans une mesure ?
5. Un canari à 10 % montre un taux d'erreur de 2 %. Que fait la chaîne de livraison, et quel cours l'explique ?

**Solution**

1. **Qu'il y a un problème, où il est, et pourquoi.** À revoir : [Trois sortes de signaux](#trois-sortes-de-signaux).
2. **43,2 min.** À revoir : [Compter le budget d'erreur](#compter-le-budget-d-erreur).
3. **Sur un symptôme vu par le client, urgent, avec une action possible.** À revoir : [Réveiller quelqu'un, ou attendre demain](#reveiller-quelqu-un-ou-attendre-demain).
4. **Il créerait une courbe par client.** À revoir : [Pièges classiques](#pieges-classiques).
5. **Elle revient à l'ancienne version.** À revoir : [intégration et déploiement continus](integration-deploiement-continus.md).

## L'essentiel

- On mesure d'abord ce que vit le client.
- Un identifiant commun relie mesures, traces et journaux.
- L'objectif laisse un budget d'erreur, que l'on dépense avec raison.
- Une alerte demande une action urgente. Le reste attend le matin.
- Après une panne, on améliore le système et on ne cherche pas de coupable.
- Trois formules :
  - $\boldsymbol{B = (1 - s)\,P}$ pour le budget
  - $\boldsymbol{t = \dfrac{(1 - s)\,P}{e}}$ pour sa durée
  - $\boldsymbol{x = a + (b - a)\,\dfrac{r - F_a}{F_b - F_a}}$ pour un percentile
- Image mentale : l'argent de poche. On en a un peu chaque mois, et l'on décide à quoi il sert.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Suivre un service | débit, erreurs, durée | Mesurer ce que vit le client |
| Savoir où une page perd du temps | une trace, et son chemin critique | Exercice 4 |
| Fixer un objectif | ce que le client remarque, pas 100 % | Viser juste |
| Décider entre nouveauté et réparation | regarder le budget restant | Exercice 1 |
| Régler une alerte | combustion de 14,4 sur 1 h et sur 5 min | Exemple travaillé |
| Calculer un percentile commun | additionner les histogrammes d'abord | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Google, *Site Reliability Engineering*, les objectifs de service](https://sre.google/sre-book/service-level-objectives/) et [surveiller un système réparti](https://sre.google/sre-book/monitoring-distributed-systems/).
- [Google, régler les alertes sur les objectifs](https://sre.google/workbook/alerting-on-slos/) : la vitesse de combustion et les deux fenêtres.
- [Google, la culture du retour d'expérience](https://sre.google/sre-book/postmortem-culture/) : sans chercher de coupable.
- [Prometheus, histogrammes et résumés](https://prometheus.io/docs/practices/histograms/) : estimer un percentile, et ses limites.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [OpenTelemetry, les traces](https://opentelemetry.io/docs/concepts/signals/traces/) : le standard ouvert pour suivre une demande.
- [Vidéos : observabilité et fiabilité (YouTube)](https://www.youtube.com/results?search_query=observabilite+prometheus+grafana+sre+cours+francais)
