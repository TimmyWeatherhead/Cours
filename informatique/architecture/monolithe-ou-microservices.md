---
id: Timmy-INF-ARC-MICR-001
titre: Monolithe ou microservices, découper une application au bon moment
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, architecture, monolithe, microservices, disponibilité, latence, probabilités, loi de conway]
metiers: [Applications métier]
ordre: 5
resume: Une équipe de trois personnes découpe sa boutique en douze services, et passe ses journées à les relier. Un monolithe bien rangé suffit longtemps. Ce cours montre ce que l'on gagne et ce que l'on paie en découpant, comment la disponibilité baisse à chaque appel, pourquoi une page lente devient fréquente, et comment migrer sans tout arrêter.
---

> **Fil rouge Architecture des applications** · **Vient de** : [architecture en trois couches](architecture-trois-couches.md), [couplage, cohésion et tests](couplage-cohesion-tests.md) · **Sert à** : [conteneurs et Kubernetes](conteneurs-kubernetes.md), [architecture événementielle](architecture-evenementielle.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.08 « Qualité de développement » ; compétence « Réaliser », niveau 3, « AC31.01 : Choisir et implémenter les architectures adaptées »

**À la fin de ce cours, vous saurez :**

- estimer le coût d'une livraison (exercice 1) ;
- choisir la partie à détacher en premier (exercice 2) ;
- compter le temps perdu en appels réseau (exercice 3) ;
- calculer la disponibilité d'une chaîne de services (exercice 4) ;
- séparer les données, limiter les nouvelles tentatives et prévoir les pages lentes (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un seul bloc, ou plusieurs

Une boulangerie de quartier tient dans une pièce. Le pain, la caisse et la réserve sont à trois pas. Une grande enseigne a une usine, des camions et cent magasins. Personne ne conseillerait l'organisation de la seconde à la première.

Un **monolithe** est une application livrée en un seul morceau. Un **microservice** est une petite application indépendante, avec son métier, ses données et sa propre livraison. L'ensemble des services forme l'application.

![À gauche, un monolithe rangé en modules avec une base ; à droite, trois services, chacun avec sa base, reliés par le réseau](img/mono-formes.svg)

**Sur le schéma.**

- **À gauche.** Les modules s'appellent en mémoire, et partagent une base.
- **À droite.** Les services se parlent par le réseau. Chacun garde sa base.
- **Interprétation.** Les mêmes métiers existent des deux côtés. Seule la frontière change de nature.

::: facile
Un monolithe est 1 seul gros programme.
Les microservices sont plusieurs petits programmes.
Les petits se parlent par le réseau.
:::

## Le monolithe rangé, le bon départ

Un monolithe n'est pas forcément un désordre. On le découpe en **modules** qui correspondent aux métiers : catalogue, commande, paiement. Chaque module expose une petite interface, et personne ne lit les tables du voisin.

Ce **monolithe modulaire** garde les avantages du bloc unique : une seule livraison, une seule [transaction](../bases-de-donnees/transactions-acces-simultanes.md), des appels rapides. Et si un jour il faut détacher un module, la coupure est déjà dessinée.

::: facile
On peut bien ranger un gros programme.
On le coupe en parties, une par métier.
C'est le meilleur départ pour une petite équipe.
:::

## Ce que l'on gagne, ce que l'on paie

| Sujet | Monolithe modulaire | Microservices |
|---|---|---|
| livraison | tout ensemble | chaque service seul |
| montée en charge | tout le bloc est copié | seule la partie chargée |
| données | une transaction suffit | accord à construire entre services |
| panne | tout tombe ensemble | une partie peut continuer |
| appel entre parties | moins d'un millième de milliseconde | souvent quelques millisecondes |
| exploitation | un programme à surveiller | des dizaines |

::: facile
Séparer donne de la liberté à chaque équipe.
Séparer demande plus de travail chaque jour.
On sépare quand le gain dépasse la peine.
:::

## Les équipes dessinent le logiciel

En 1968, Melvin Conway remarque que l'architecture d'un système ressemble à l'organisation qui le construit. Quatre équipes produisent souvent quatre morceaux. On parle de la **loi de Conway**.

On s'en sert à l'envers : on forme d'abord des équipes par métier, et les services suivent. Un service sans équipe attitrée devient vite un service sans entretien.

::: facile
Le logiciel ressemble à ceux qui le font.
1 équipe prend soin de 1 métier.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| contexte délimité | zone où les mots du métier ont un seul sens | « produit » pour le catalogue |
| appel synchrone | on attend la réponse | demander un prix |
| message asynchrone | on prévient, sans attendre | annoncer une commande |
| délai limite (*timeout*) | attente maximale avant d'abandonner | 300 ms |
| disjoncteur | coupe les appels vers un service en panne | 5 échecs, pause de 30 s |
| passerelle | porte d'entrée unique devant les services | `api.exemple.fr` |

::: facile
Synchrone : j'attends la réponse.
Asynchrone : je laisse un message.
Disjoncteur : il coupe quand l'autre est en panne.
:::

# Les règles et les outils

## Quand découper ?

On cherche un signal réel, et non une mode :

- **Une partie a un rythme différent.** Le catalogue change dix fois par jour, la comptabilité une fois par mois.
- **Une partie a une charge différente.** La recherche demande dix fois plus de machines que le reste.
- **Une partie a des règles différentes.** Le paiement doit être isolé et contrôlé.
- **Les équipes se gênent.** Elles attendent les unes les autres pour livrer.

Sans aucun de ces signaux, on garde le monolithe et on améliore ses frontières.

## La disponibilité baisse à chaque maillon

Une page a besoin de $n$ services. Le service numéro $i$ répond avec la probabilité $D_i$. Si leurs pannes sont indépendantes, la page répond avec la probabilité :

$$D = D_1 \times D_2 \times \dots \times D_n$$

::: demonstration La disponibilité d'une chaîne

**Données.** La page marche si les $n$ services marchent tous. L'événement $A_i$ : « le service $i$ répond » a pour probabilité $D_i$. Les événements sont indépendants.

**On cherche.** La probabilité $D$ que la page réponde.

**Raisonnement.** Démonstration directe : on traduit « tous » par une intersection.

:::: calcul Multiplier les probabilités
- [3] La page répond quand $A_1$, puis $A_2$, jusqu'à $A_n$ se réalisent ensemble.
- [4] Pour des événements indépendants, la probabilité de l'intersection est le produit des probabilités.
- [1] Donc :

  $$D = D_1 \times D_2 \times \dots \times D_n$$

::::

**Conclusion.** La disponibilité de la chaîne est le produit des disponibilités (sans unité). Chaque facteur est inférieur à 1 : ajouter un maillon la fait baisser.

**Source.** [Jerome Saltzer et Frans Kaashoek, *Principles of Computer System Design*, chapitre 8, MIT, 2009](https://ocw.mit.edu/courses/res-6-004-principles-of-computer-system-design-an-introduction-spring-2009/).

:::

En pratique, les pannes sont parfois liées : même réseau, même hébergeur, même erreur de réglage. Le produit reste un bon ordre de grandeur pour comparer deux dessins.

## Une base par service

Deux services qui lisent la même table sont soudés : modifier une colonne oblige à livrer les deux. Chaque service garde donc ses données et les prête par son [contrat](contrats-api-openapi.md).

Le prix est réel. Une commande qui touche le stock et le paiement ne tient plus dans une transaction. On enchaîne alors des étapes, avec une annulation prévue pour chacune. C'est une **saga**, détaillée dans l'[architecture événementielle](architecture-evenementielle.md).

## Se protéger du voisin en panne

- **Un délai limite sur chaque appel.** Sans lui, une demande attend sans fin et bloque une place.
- **Peu de nouvelles tentatives**, espacées, et à un seul niveau de la chaîne.
- **Un disjoncteur.** Après plusieurs échecs, on cesse d'appeler pendant un moment. Le service malade peut se relever.
- **Une réponse dégradée.** Sans le service des avis, la fiche produit s'affiche sans les avis.

## Migrer par petits morceaux

On ne réécrit pas tout. On place une **passerelle** devant l'ancien programme. On détache une partie, on lui envoie d'abord 1 % des demandes, puis 10 %, puis tout. L'ancien code correspondant est ensuite supprimé. À chaque étape, on peut revenir en arrière.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Couplage et tests<br/>(BAC+2)"] --> B["Monolithe ou microservices<br/>(BAC+3)"]
    B --> C["Conteneurs et Kubernetes<br/>(BAC+3)"]
    B --> D["Architecture événementielle<br/>(BAC+3)"]
```

Le [langage du métier](../conception-logicielle/ddd-langage-et-contextes.md) donne les frontières. Les [conteneurs](conteneurs-kubernetes.md) donnent le moyen de livrer chaque morceau.

# Exemple travaillé

**Valider une commande sans dépendre du courriel.** Six services participent à la validation : commande, catalogue, stock, paiement, courriel et fidélité. Chacun est disponible à 99,9 %. On compte sur 30 jours, soit 43 200 min.

**Étape 1, tout en appels synchrones.** $0{,}999^6 = 0{,}9940$. La validation échoue pendant 259 min par mois, au lieu de 43 min pour un seul service.

**Étape 2, trier les appels.** Pour répondre au client, il faut le prix, le stock et le paiement. Le courriel et les points de fidélité peuvent attendre une minute.

**Étape 3, envoyer un message pour le reste.** Il reste quatre services dans la chaîne : $0{,}999^4 = 0{,}9960$, soit 173 min.

**Étape 4, conclure.** Un tiers des échecs disparaît sans améliorer aucun service. On a seulement cessé d'attendre ce qui n'est pas urgent.

```python run
MONTH_MIN = 30 * 24 * 60
SERVICES = {"commande": True, "catalogue": True, "stock": True,
            "paiement": True, "courriel": False, "fidélité": False}


def availability(count, each=0.999):
    return each ** count


def shown(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


urgent = sum(SERVICES.values())
for label, count in (("tout attendre", len(SERVICES)),
                     ("attendre l'urgent", urgent), ("un seul", 1)):
    d = availability(count)
    print(label, ":", count, "service(s), D =", shown(d, 4),
          "soit", round((1 - d) * MONTH_MIN), "min d'échec par mois")
```

# Pièges classiques

> **Piège classique** : découper pour faire moderne. **Copie fautive :** « Les géants du web font des microservices. » **Diagnostic :** ils ont des centaines d'équipes à rendre indépendantes. **Correction :** partir d'un signal mesuré, et non d'un exemple célèbre.

> **Piège n°2** : fabriquer un monolithe réparti. **Copie fautive :** « Il faut livrer les cinq services ensemble, dans cet ordre. » **Diagnostic :** on a les inconvénients des deux mondes. **Correction :** des contrats compatibles, ou un retour au bloc unique.

> **Piège n°3** : partager la base. **Copie fautive :** « C'est plus simple, tout le monde lit la table produit. » **Diagnostic :** une colonne renommée casse trois services. **Correction :** un seul service propriétaire.

> **Piège n°4** : appeler dans une boucle. **Copie fautive :** « Pour chaque article, je demande le prix. » **Diagnostic :** 30 articles font 30 trajets réseau. **Correction :** une seule demande pour toute la liste.

> **Piège n°5** : oublier le délai limite. **Copie fautive :** « L'appel finira bien par répondre. » **Diagnostic :** les demandes s'empilent et la panne gagne toute la chaîne. **Correction :** un délai court et une réponse dégradée.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Vingt minutes pour une virgule

**Difficulté : 1/5**

**Énoncé.** Le monolithe compte six modules. La suite de tests dure 15 min et la mise en ligne 5 min. L'équipe corrige une faute dans le catalogue.

1. Combien de temps prend la livraison ?
2. L'équipe livre 8 fois par jour, une livraison à la fois. Combien de temps la chaîne est-elle occupée ?
3. Citez deux remèdes avant de penser aux microservices.

**Solution**

1. **20 min.** Tout est testé et livré, même pour une virgule.
2. **2 h 40 min.** $8 \times 20 = 160$ min.
3. **Lancer les tests en parallèle**, et **ne lancer que les tests des modules touchés** à chaque modification. La suite complète tourne avant la mise en ligne.

## Exercice 2 — Qui part en premier ?

**Difficulté : 2/5**

**Énoncé.** Trois modules sont candidats. Lequel détacher en premier ? Justifiez.

- a. **Recherche** : très sollicitée, lit seulement le catalogue, change souvent.
- b. **Commande** : au cœur du métier, liée au stock et au paiement.
- c. **Mentions légales** : une page, modifiée une fois par an.

**Solution**

**La recherche.** Elle a une charge et un rythme à part. Elle lit sans écrire, donc une erreur ne perd aucune donnée. La coupure est simple et le gain se mesure.

La commande partirait en dernier : trop de liens, et une transaction à reconstruire. Détacher les mentions légales ne rapporte rien.

## Exercice 3 — Trente petits trajets

**Difficulté : 3/5**

**Énoncé.** Une page fait 30 appels. Dans le monolithe, un appel et son calcul durent 0,1 ms. Entre services, le même appel dure 5 ms.

1. Comparez les deux durées.
2. On envoie une seule demande avec les 30 identifiants. Elle dure 8 ms. Que gagne-t-on ?
3. On lance les 30 appels en même temps. Pourquoi la page ne dure-t-elle pas exactement 5 ms ?

**Solution**

1. **3 ms contre 150 ms**, soit 50 fois plus.
2. **142 ms.** La page passe de 150 à 8 ms.
3. **Elle attend le plus lent des 30.** Les 5 ms sont une durée habituelle, pas un maximum. L'exercice 7 calcule cet effet.

## Exercice 4 — Trois maillons à 99,9 %

**Difficulté : 3/5**

**Énoncé.** Une page appelle trois services l'un après l'autre. Chacun est disponible à 99,9 %.

1. Quelle est la disponibilité de la page ?
2. Combien de minutes d'échec cela fait-il sur 30 jours ?
3. Quelle disponibilité faudrait-il à chaque service pour que la page atteigne 99,9 % ?

**Solution**

1. **99,70 %.** $0{,}999^3 = 0{,}997003$.
2. **129 min.** $(1 - 0{,}997003) \times 43\,200 \approx 129{,}5$.
3. **Environ 99,97 %.** On cherche $d$ avec $d^3 = 0{,}999$, donc $d = 0{,}999^{1/3} \approx 0{,}99967$. Chaque service doit tomber trois fois moins souvent.

## Exercice 5 — À qui appartient la table ?

**Difficulté : 4/5**

**Énoncé.** Dans le monolithe, `commande` et `catalogue` lisent tous deux la table `produit`. On sépare les deux services.

1. À qui revient la table ?
2. Comment la commande connaît-elle le prix ?
3. Le prix change demain. Que doit afficher une ancienne facture ?

**Solution**

1. **Au catalogue.** Il crée et modifie les produits.
2. **Par le contrat du catalogue**, au moment de l'achat. Si le trajet coûte trop, la commande garde une copie des prix, mise à jour par des messages.
3. **Le prix payé.** La commande recopie le nom et le prix au moment de l'achat. Cette copie n'est pas un doublon : elle raconte un fait passé.

## Exercice 6 — Trois fois trois fois trois

**Difficulté : 4/5**

**Énoncé.** La page appelle A, qui appelle B, qui appelle C. À chaque niveau, on essaie 3 fois avant d'abandonner. C est en panne.

1. Combien d'appels C reçoit-il pour une seule page ?
2. Pourquoi est-ce grave au moment où C redémarre ?
3. Proposez une règle, puis lisez le disjoncteur ci-dessous. Combien d'appels atteignent C sur dix pages ?

**Solution**

1. **27 appels.** $3 \times 3 \times 3$.
2. **C revient et reçoit 27 fois sa charge habituelle.** Il retombe aussitôt.
3. **Une seule couche réessaie**, celle qui est la plus proche de C. Un disjoncteur complète la règle :

```python run
class Breaker:
    """Stop calling after some failures, then try again later."""

    def __init__(self, limit=3, pause=5):
        self.limit, self.pause = limit, pause
        self.failures, self.open_until = 0, 0

    def call(self, now, service):
        if now < self.open_until:
            return "réponse dégradée"
        if service():
            self.failures = 0
            return "réponse complète"
        self.failures += 1
        if self.failures >= self.limit:
            self.open_until = now + self.pause
        return "échec"


calls = 0


def broken_service():
    global calls
    calls += 1
    return False


breaker = Breaker()
for second in range(10):
    print(second, "s :", breaker.call(second, broken_service))
print("appels reçus par le service :", calls, "sur 10 pages")
```

**Quatre appels sur dix pages.** Après trois échecs, le disjoncteur attend 5 secondes, essaie une fois, puis attend de nouveau.

## Exercice 7 — Rare pour un, fréquent pour tous (exercice pivot : événements indépendants)

**Difficulté : 5/5**

**Énoncé.** Un service répond vite dans 99 % des cas et lentement dans 1 % des cas. Une page appelle $n$ services de ce type en même temps, et attend toutes les réponses.

**Rappel.** Le cours [probabilités](../../mathematiques/fil-4-statistiques/probabilites-simples.md) donne la probabilité de l'événement contraire : $P(\overline{A}) = 1 - P(A)$.

1. Quelle part des pages est lente avec un seul appel ?
2. Démontrez la formule pour $n$ appels.
3. Calculez pour 10, 30 et 100 appels. À partir de combien d'appels une page sur deux est-elle lente ?
4. Quelles solutions voyez-vous ?

**Solution**

1. **1 %.**

::: demonstration

**Données.** Chaque appel est lent avec la probabilité $p$, avec $0 < p < 1$. Les $n$ appels sont indépendants. La page est lente si au moins un appel est lent.

**On cherche.** La probabilité $P_n$ qu'une page soit lente.

**Raisonnement.** Démonstration directe : on passe par l'événement contraire, « aucun appel n'est lent ».

:::: calcul Passer par le contraire
- [3] Un appel est rapide avec la probabilité $1 - p$.
- [3] Les appels sont indépendants : tous sont rapides avec la probabilité $(1 - p)^n$.
- [4] « Au moins un lent » est le contraire de « tous rapides ».
- [1] Donc :

  $$P_n = 1 - (1 - p)^n$$

::::

**Conclusion.** $P_n$ augmente avec $n$ et tend vers 1 (sans unité). Une lenteur rare devient la règle quand on multiplie les appels.

:::

2. **Une vérification.** Avec $n = 1$, on retrouve $P_1 = p$.

3. **9,6 %, 26,0 % et 63,4 %.** Une page sur deux est lente dès **69 appels** : $0{,}99^{69} \approx 0{,}4998$.

![Part des pages lentes selon le nombre d'appels : 10 pour cent à 10 appels, 26 à 30 appels, 63 à 100 appels](img/mono-ex-lent.svg)

**Sur le graphe.**

- **Courbe rouge.** Au début, elle monte presque de 1 % par appel.
- **Point à 69 appels.** La moitié des pages est touchée.
- **Interprétation.** Le service semble bon vu de l'intérieur. Le visiteur, lui, attend souvent.

4. **Trois pistes.** Réduire le nombre d'appels, en les regroupant. Afficher la page sans attendre les parties secondaires. Envoyer une seconde demande à une autre copie quand la première tarde : on garde la plus rapide.

```python run
import math


def slow_pages(calls, p=0.01):
    return 1 - (1 - p) ** calls


for calls in (1, 10, 30, 100):
    print(calls, "appel(s) :",
          f"{100 * slow_pages(calls):.1f} %".replace(".", ","),
          "de pages lentes")
half = math.ceil(math.log(0.5) / math.log(0.99))
print("une page sur deux dès", half, "appels")
twice = slow_pages(30, 0.01 ** 2)
print("30 appels, chacun doublé :",
      f"{100 * twice:.1f} %".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** La probabilité $p$ d'une lenteur et le nombre d'appels $n$.
- **Méthode.** On calcule $P_n = 1 - (1 - p)^n$.
- **Résultat.** $P_{30} \approx 26$ % alors que $p = 1$ %.
- **Interprétation.** Plus on découpe, plus chaque service doit être régulier, et pas seulement rapide en moyenne.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Qu'est-ce qu'un monolithe modulaire ?
2. Citez deux bonnes raisons de détacher un service.
3. Une page dépend de six services à 99,9 %. Sa disponibilité est-elle meilleure ou moins bonne ?
4. Pourquoi une base par service ?
5. Où trouver les bonnes frontières entre services, et quel cours l'explique ?

**Solution**

1. **Une seule livraison, avec des modules bien séparés par métier.** À revoir : [Le monolithe rangé, le bon départ](#le-monolithe-range-le-bon-depart).
2. **Un rythme ou une charge différents du reste.** À revoir : [Quand découper ?](#quand-decouper).
3. **Moins bonne : 99,4 % environ.** À revoir : [La disponibilité baisse à chaque maillon](#la-disponibilite-baisse-a-chaque-maillon).
4. **Pour modifier un service sans livrer les autres.** À revoir : [Une base par service](#une-base-par-service).
5. **Dans le vocabulaire du métier.** À revoir : [langage omniprésent et contextes délimités](../conception-logicielle/ddd-langage-et-contextes.md).

## L'essentiel

- On commence par un monolithe bien rangé.
- On détache une partie quand un signal mesuré le demande.
- Un service possède son métier, ses données et son équipe.
- Chaque appel réseau coûte du temps et de la disponibilité.
- Délai limite, peu de tentatives, disjoncteur, réponse dégradée.
- Deux formules :
  - $\boldsymbol{D = D_1 \times D_2 \times \dots \times D_n}$ pour une chaîne de services
  - $\boldsymbol{P_n = 1 - (1 - p)^n}$ pour la part de pages lentes
- Image mentale : la chaîne. Un maillon de plus ne la rend jamais plus solide.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Démarrer une application | monolithe modulaire | Le monolithe rangé |
| Décider de découper | chercher un rythme, une charge ou des règles à part | Quand découper ? |
| Améliorer la disponibilité | retirer de la chaîne ce qui peut attendre | Exemple travaillé |
| Survivre à un voisin en panne | délai limite et disjoncteur | Se protéger du voisin |
| Accélérer une page | regrouper les appels | Exercice 3 |
| Migrer sans tout arrêter | une passerelle, puis un morceau à la fois | Migrer par petits morceaux |

# Ressources et liens

## Sources du cours

- [Melvin Conway, *How Do Committees Invent?*, 1968](https://www.melconway.com/Home/Committees_Paper.html) : le texte d'origine de la loi.
- [Yu Gan et ses coauteurs, *An Open-Source Benchmark Suite for Microservices*, université Cornell, 2019](https://www.csl.cornell.edu/~delimitrou/papers/2019.asplos.microservices.pdf) : le poids du réseau et la propagation des ralentissements.
- [Jeffrey Dean et Luiz André Barroso, *The Tail at Scale*, 2013](https://www.barroso.org/publications/TheTailAtScale.pdf) : les réponses lentes et la demande doublée.
- [Jerome Saltzer et Frans Kaashoek, *Principles of Computer System Design*, MIT, 2009](https://ocw.mit.edu/courses/res-6-004-principles-of-computer-system-design-an-introduction-spring-2009/) : disponibilité d'un assemblage.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Martin Fowler, *MonolithFirst*](https://martinfowler.com/bliki/MonolithFirst.html) : pourquoi commencer par un seul bloc.
- [Vidéos : monolithe et microservices (YouTube)](https://www.youtube.com/results?search_query=monolithe+vs+microservices+cours)
