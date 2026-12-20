---
id: Timmy-MGT-AGI-KANB-001
titre: Kanban : visualiser le flux continu et limiter le travail en cours
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [informatique, kanban, flux]
ordre: 3
resume: Le cadre de gestion du flux continu : board, limites de WIP, les quatre mesures du flux (WIP, débit, âge des éléments, temps de cycle), loi de Little, classes de service et diagramme de flux cumulé. Pour piloter une équipe qui reçoit des demandes sans interruption : support, maintenance, exploitation.
---

> **Fil rouge 2 (agilité)** · **Référentiel : The Kanban Guide v2025.5 (kanbanguides.org) et méthode Kanban (Kanban University)** · **Vient de** : [Scrum](scrum.md) · **Sert à** : [Scrumban](scrumban.md), [SAFe](safe.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (gestion des flux, amélioration continue) ; référentiels du métier : The Kanban Guide v2025.5 (kanbanguides.org) et méthode Kanban (Kanban University)

**À la fin de ce cours, vous saurez :**

- lire un tableau Kanban et savoir quoi faire quand une colonne est pleine (exercice 1) ;
- ranger une demande dans la bonne classe de service (exercice 2) ;
- calculer un délai avec la loi de Little (exercices 3 et 6) ;
- repérer un ticket en danger avant qu'il soit en retard (exercice 4) ;
- trouver ce qui freine le flux et choisir une décision (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Un cadre pour le flux continu, pas pour des lots

Une équipe de support applicatif reçoit des demandes en continu. Par exemple : un incident de production lundi à 9 h, une anomalie du portail à 11 h, une demande d'évolution à 14 h. Rien ne s'arrête le vendredi pour recommencer un sprint le lundi.

Le cadre [Scrum](scrum.md) découpe le travail en sprints de durée fixe, avec un objectif de sprint. C'est efficace pour construire un produit, mais artificiel pour un flux sans début ni fin.

Forcer cette équipe en sprints crée des lots fictifs et repousse des incidents urgents « au sprint suivant ». L'engagement ne peut pas être tenu, puisque l'équipe ne maîtrise pas les arrivées.

Kanban vient des systèmes de tirage de Toyota ; David Anderson l'a adapté au travail intellectuel (méthode Kanban, Kanban University). Le **Kanban Guide** (v2025.5, mai 2025) en donne la définition courte : trois pratiques.

- **Définir et visualiser le flux** : chaque élément de travail (ici, un ticket) est visible sur un tableau, le **board**.
- **Gérer activement les éléments du flux** : on limite le nombre de tickets démarrés et on surveille ceux qui vieillissent.
- **Améliorer le flux** : on mesure, puis on ajuste les règles.

Il n'y a pas d'itération, pas d'estimation obligatoire, pas de rôle imposé. Les mesures du flux remplacent l'engagement de sprint.

::: facile
Une équipe reçoit des demandes tout le temps.
La méthode **Kanban** aide à gérer ce flux.
On **montre** toutes les tâches sur un tableau.
On **limite** le nombre de tâches en cours.
On **mesure** le temps de chaque tâche.
:::

## Le tirage : on ne pousse pas, on tire

La règle centrale se joue entre deux colonnes. Quand un développeur termine un ticket, il le passe à la colonne suivante si elle a une place libre. Puis il **tire** un nouveau ticket de la colonne précédente.

S'il n'y a aucune place libre, il ne démarre rien : il aide à finir ce qui est déjà commencé. C'est l'inverse du **flux poussé**, où un responsable affecte chaque demande dès son arrivée.

Avec le tirage, c'est la capacité disponible qui commande le démarrage, pas la pression de la demande. Le schéma résume le circuit quotidien.

```mermaid
flowchart TB
    A["Demandes<br/>en continu<br/>6 tickets/jour"] --> B["À faire<br/>prêtes à démarrer"]
    B --> C["En cours<br/>WIP ≤ 8"]
    C --> D["Validation<br/>WIP ≤ 4"]
    D --> E["Livré<br/>débit mesuré"]
    E --> F["Point sur le flux<br/>chaque matin"]
    F --> G["Ajuster limites<br/>et règles"]
    G -.-> C
```

> **À retenir** : Kanban ne change pas ce que l'équipe fait, il change le moment où elle démarre. On tire le travail colonne par colonne, et les limites de WIP font respecter cette règle à la place du chef.

::: facile
Une personne finit une tâche.
Elle la pose dans la colonne suivante, s'il y a une place.
Puis elle prend une nouvelle tâche.
S'il n'y a pas de place, elle aide les autres à finir.
On **tire** le travail, on ne le pousse pas.
:::

# Les règles et les indicateurs

## Règle 1 — Définir et visualiser le flux

La règle prévient un échec quotidien du support : le travail invisible. Quand les demandes vivent dans une boîte mail et dans la tête de quatre personnes, personne ne sait répondre à « où en est mon ticket ? ».

Le board rend chaque demande visible : un ticket traverse des colonnes, et chaque colonne correspond à un état réel du travail. Le Kanban Guide demande aussi de définir **quand un ticket est démarré** et **quand il est fini**.

Sur notre board, le ticket est démarré quand il entre en « En cours » et fini quand il arrive en « Livré ». Le flux va de gauche à droite ; la décision de démarrer va de droite à gauche : c'est le tirage (dessin 1).

![Dessin 1 : board Kanban de l'équipe support un mercredi matin, cinq colonnes, huit tickets en cours sous la limite de 8, trois en validation sous la limite de 4, 12 tickets livrés en deux jours, lundi et mardi](img/kanban-board.svg)

**Sur le schéma.**

- **Badges de limite.** « En cours » accepte au plus 8 tickets, « Validation » au plus 4 : au plus $8 + 4 = 12$ tickets démarrés.
- **Colonnes.** 8 tickets en cours et 3 en validation : $8 + 3 = 11 \le 12$, il reste une place en validation.
- **Colonne « Livré ».** On y compte les sorties : 12 tickets livrés lundi et mardi, soit $12 / 2 = 6$ tickets par jour ouvré.
- **Flèche du bas.** Un ticket de « À faire » n'entre en « En cours » que si une place s'y est libérée.
- **Interprétation.** Le board se lit en dix secondes : ce qui attend, ce qui avance, ce qui sort, et la règle qui décide.

## Règle 2 — Limiter le travail en cours (WIP)

La règle prévient l'échec le plus courant des équipes sous pression : tout démarrer pour « faire plaisir ». Au bout de quelques semaines, chaque développeur a trois tickets entamés, chacun avance au ralenti, et rien ne sort.

Le **WIP** (*work in progress*, travail en cours) est le nombre de tickets démarrés et non finis. La **limite de WIP** fixe un nombre de places par colonne : quand la colonne est pleine, on ne démarre plus, on finit.

![Dessin 2 : deux mini-boards ; sans limite, 16 tickets en cours et un temps de cycle de 4,0 jours ; avec la limite de 12, la file attend en « À faire » et le temps de cycle vaut 3,0 jours, au même débit de 4 tickets par jour](img/kanban-wip-limite.svg)

**Ce que cela représente.**

- **Données.** Même équipe, même débit de 4 tickets par jour ; WIP de 16 sans limite, de 12 avec la limite.
- **Méthode.** Le temps de cycle moyen vaut le WIP divisé par le débit (loi de Little, indicateur 1) : $T = \dfrac{\text{WIP}}{\text{Débit}}$.
- **Résultat.** $\dfrac{16}{4} = 4{,}0$ jours sans limite ; $\dfrac{12}{4} = 3{,}0$ jours avec la limite.
- **Interprétation.** Sans limite, l'attente est cachée dans seize tickets à moitié faits. Avec la limite, elle se concentre en « À faire », visible et négociable.

## Indicateur 1 — Les quatre mesures du flux et la loi de Little

Le Kanban Guide impose quatre mesures, que l'équipe suit au minimum :

- le **WIP** : le nombre d'éléments démarrés et non finis ;
- le **débit** (*throughput*) : le nombre d'éléments finis par unité de temps, ici par jour ouvré ;
- l'**âge d'un élément** (*work item age*) : le temps écoulé depuis son démarrage, pour un élément encore en cours ;
- le **temps de cycle** (*cycle time*) : le temps écoulé entre le démarrage et la fin d'un élément.

Le temps passé à attendre en « À faire » ne compte pas dans le temps de cycle : le ticket n'est pas encore démarré.

Un système est **stable** quand il sort en moyenne autant de tickets qu'il en entre. Les moyennes de trois mesures y sont reliées par la **loi de Little** (John Little, 1961) :

$$\overline{\text{WIP}} = \text{Débit} \times \overline{\text{Temps de cycle}}$$

Le cours [Files d'attente](../../mathematiques/fil-6-graphes-reseaux/files-attente-dimensionnement.md) la reprend avec des arrivées au hasard.

Les barres indiquent des moyennes sur la période observée. Dans la suite, on écrit simplement WIP et temps de cycle.

:::: calcul Le temps de cycle de l'équipe support, avant la limite

- [3] On compte le débit sur les sorties de la semaine écoulée : 20 tickets livrés en 5 jours ouvrés.

  $$\text{Débit} = \frac{20}{5} = 4 \text{ tickets par jour}$$

- [3] On compte le WIP sur le board un lundi matin : 10 tickets en « En cours » et 6 en « Validation ».

  $$\text{WIP} = 10 + 6 = 16 \text{ tickets}$$

- [4] On isole le temps de cycle dans la loi de Little : on divise les deux membres par le débit, qui n'est pas nul.

  $$\text{Temps de cycle} = \frac{\text{WIP}}{\text{Débit}}$$

- [2] On remplace par les valeurs mesurées :

  $$\text{Temps de cycle} = \frac{16}{4}$$

- [1] Résultat :

  $$\text{Temps de cycle} = 4 \text{ jours ouvrés}$$

::::

L'équipe contrôle ce résultat sur les tickets livrés : leurs durées entre démarrage et livraison sont de l'ordre de 4 jours ouvrés. La loi donne donc un ordre de grandeur fiable, à condition que le flux soit à peu près stable.

![Dessin 3 : loi de Little vue comme l'aire d'un rectangle de 2 jours de large et 6 tickets par jour de haut, soit 12 tickets en cours](img/kanban-little.svg)

**Ce que cela représente.**

- **Données.** L'équipe stabilisée : débit de 6 tickets par jour, temps de cycle de 2 jours.
- **Méthode.** L'aire du rectangle est la hauteur multipliée par la largeur : $\text{WIP} = 6 \times 2$.
- **Résultat.** $\text{WIP} = 12$ tickets en cours, exactement la limite de l'équipe.
- **Interprétation.** À débit constant, le temps de cycle est **proportionnel** au WIP : doubler le nombre de tickets démarrés double le délai de chacun. Les limites de WIP sont donc des jours de délai économisés.

**Utiliser l'âge des éléments.** Le temps de cycle ne se connaît qu'à la fin ; l'âge, lui, se lit chaque matin sur les tickets en cours. Il permet d'agir **avant** qu'un ticket ne soit en retard.

Le Kanban Guide demande une **attente de niveau de service** (*service level expectation*, SLE) : une durée et une probabilité, tirées des temps de cycle passés. Exemple : « 85 % des tickets sont finis en 4 jours ouvrés ou moins ».

**Ce que cela représente.**

- **Données.** SLE de 4 jours ouvrés ; le ticket EVO-495 a démarré lundi matin, on est jeudi matin.
- **Méthode.** L'âge est le temps écoulé depuis le démarrage : $\text{âge} = 3$ jours ouvrés (lundi, mardi, mercredi).
- **Résultat.** $3 < 4$ : le ticket est encore dans la SLE, mais il lui reste au plus un jour.
- **Interprétation.** Au point du matin, on s'occupe d'abord des tickets les plus âgés : c'est « gérer activement les éléments du flux ».

## Règle 3 — Les classes de service

La règle prévient l'arbitraire : sans règle écrite, l'ordre de passage se décide à chaque réunion, au profit du demandeur le plus insistant.

Une **classe de service** est une règle explicite attachée au ticket, qui dit quand il démarre. Ce n'est pas une exigence du Kanban Guide : elle vient de la méthode Kanban de David Anderson. Le board la montre en couleur (dessin 4).

![Dessin 4 : quatre cartes de classes de service, accéléré en orange, date fixe en violet, standard en bleu, intangible en gris, avec règle, coût du retard et exemple](img/kanban-classes.svg)

**Sur le schéma.**

- **Accéléré.** En anglais *expedite*. Le retard coûte cher **maintenant** : un incident de production. Un seul ticket accéléré à la fois, et il peut dépasser la limite.
- **Date fixe.** En anglais *fixed date*. Le retard coûte cher **à une date précise** : une interface contractuelle. On planifie son démarrage pour tenir la date.
- **Standard.** Le retard coûte peu mais régulièrement : les anomalies courantes, dans l'ordre d'arrivée.
- **Intangible.** Même mot en anglais. Le retard ne coûte presque rien aujourd'hui et beaucoup dans deux ans : la dette technique.
- **Interprétation.** Si la classe « accéléré » devenait la norme, le board ne voudrait plus rien dire : c'est pourquoi elle est limitée à un ticket.

## Indicateur 2 — Le diagramme de flux cumulé

Le **diagramme de flux cumulé** (*cumulative flow diagram*, CFD) empile, jour après jour, le nombre cumulé de tickets entrés dans chaque colonne. Ce qui est livré est en bas, puis la validation, l'en-cours, et la file d'attente en haut (dessin 5).

![Dessin 5 : diagramme de flux cumulé générique à quatre bandes empilées, épaisseur d'une bande égale au WIP de l'étape, pente du bas égale au débit, bande grise égale à la file d'attente](img/kanban-cfd-bandes.svg)

**Sur le graphe.**

- **Pente du bord bas.** C'est le débit : une pente qui faiblit signale une équipe qui ralentit.
- **Épaisseur verticale d'une bande.** C'est le WIP de la colonne : une bande qui gonfle dit qu'on démarre plus qu'on ne finit.
- **Bande grise du haut.** C'est la file d'attente : elle grossit quand la demande dépasse la capacité.
- **Écart horizontal.** Entre l'entrée et la sortie d'un même niveau de cumul, il donne à peu près le temps de cycle (exact si les tickets sortent dans leur ordre d'entrée).
- **Interprétation.** Un seul graphique montre le débit, le WIP et la file : c'est l'outil du diagnostic hebdomadaire.

Le tableau fixe le vocabulaire commun à tout le fil.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| WIP | Éléments démarrés et non finis | 16 tickets le lundi matin, avant la limite |
| Limite de WIP | Nombre de places par colonne | « En cours ≤ 8 », « Validation ≤ 4 » |
| Tirage (*pull*) | On démarre seulement si une place se libère | Le développeur finit, puis tire un ticket |
| Débit | Éléments finis par jour ouvré | 20 tickets en 5 jours, soit 4 par jour |
| Âge d'un élément | Temps écoulé depuis le démarrage, ticket en cours | EVO-495 : 3 jours jeudi matin |
| Temps de cycle | Durée du démarrage à la fin | 4 jours avant la limite, 2 jours après |
| SLE | Durée et probabilité visées | 85 % des tickets finis en 4 jours ou moins |
| Loi de Little | WIP = débit × temps de cycle (moyennes) | 12 tickets pour 6 par jour et 2 jours |
| Classe de service | Règle explicite de passage d'un ticket | Incident en accéléré, un seul à la fois |
| Diagramme de flux cumulé | Cumul des tickets par colonne, jour par jour | La bande bleue gonfle : on démarre trop |
| File d'attente | Tickets prêts mais non démarrés | Les tickets en « À faire » |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Scrum<br/>sprints de durée fixe,<br/>objectif de sprint"] --> K["Kanban<br/>flux continu,<br/>limites de WIP"]
    K --> SB["Scrumban<br/>cadre hybride"]
    K --> SF["SAFe<br/>flux de valeur<br/>à l'échelle"]
```

Kanban n'est pas une version de Scrum : c'est une méthode à part, née dans l'industrie. Les deux partagent le même but, livrer souvent du travail terminé, et le même outil, le board.

Ce qui change est la commande du démarrage. Scrum choisit un lot de travail au début du sprint ; Kanban tire le travail en continu sous des limites de WIP. Une équipe qui garde les sprints de Scrum et ajoute des limites de WIP fait du [Scrumban](scrumban.md).

Kanban prépare aussi [SAFe](safe.md). À l'échelle de plusieurs équipes, on pilote des **flux de valeur**, avec les mêmes mesures : débit, temps de cycle, files d'attente entre équipes. Une organisation qui ne sait pas mesurer le flux d'une équipe ne pourra pas en piloter huit.

# Exemple travaillé

**Le cas.** L'équipe de support applicatif (5 développeurs) reçoit 6 tickets par jour ouvré. Jusqu'ici, tout ticket est démarré dès son arrivée. Au jour 0, 8 tickets sont déjà en cours. On observe dix jours ouvrés (dessin 6).

![Dessin 6 : dix jours de l'équipe support ; le WIP dérive de 10 à 16 en orange avant la limite, puis reste à 12 en bleu à partir du jour 5, où la limite est posée](img/kanban-situation-support.svg)

**Étape 1 — Mesurer l'existant.** Les jours 1 à 4, l'équipe livre 4 tickets par jour et en démarre 6. Le soir du jour 4, le board compte 16 tickets démarrés : 10 en « En cours » et 6 en « Validation ».

**Étape 2 — Chiffrer la dérive.** Chaque jour, le WIP augmente des arrivées moins les livraisons : $6 - 4 = 2$ tickets par jour, de 10 au jour 1 à 16 au jour 4.

:::: calcul La dérive du temps de cycle sans limite

- [3] Le jour 4, la loi de Little donne une estimation du temps de cycle :

  $$\text{Temps de cycle} = \frac{\text{WIP}}{\text{Débit}} = \frac{16}{4} = 4 \text{ jours}$$

- [4] Le flux n'est pas stable (il entre plus de tickets qu'il n'en sort) : la loi ne donne ici qu'un ordre de grandeur.

- [3] Sans intervention, cinq jours plus tard, le WIP aura encore gagné $5 \times 2 = 10$ tickets :

  $$\text{WIP} = 16 + 10 = 26$$

- [2] Le temps de cycle estimé devient :

  $$\text{Temps de cycle} = \frac{26}{4}$$

- [1] Résultat :

  $$\text{Temps de cycle} \approx 6{,}5 \text{ jours}$$

::::

**Étape 3 — Poser la limite et résorber le stock.** Le jour 5, l'équipe fixe le WIP à 12 : au plus 8 en « En cours » et 4 en « Validation ». Tout le monde se met sur la finition : 8 livraisons par jour les jours 5 et 6.

La règle du tirage s'applique dès le jour 5 : on ne démarre un ticket que si le WIP est sous 12.

:::: calcul Le jour 5, avec la limite

- [3] Les 4 premières livraisons ramènent le WIP de 16 à 12 : aucune place ne se libère encore.

  $$16 - 4 = 12$$

- [3] Les 4 livraisons suivantes libèrent 4 places : 4 des 6 arrivées du jour démarrent.

- [4] Les 2 autres arrivées attendent en « À faire » :

  $$6 - 4 = 2 \text{ tickets en file}$$

- [2] Le WIP du soir vaut le WIP du matin, moins les livraisons, plus les démarrages :

  $$\text{WIP} = 16 - 8 + 4$$

- [1] Résultat :

  $$\text{WIP} = 12$$

::::

Le jour 6, les 8 livraisons libèrent 8 places : les 2 tickets en file et les 6 arrivées démarrent ($2 + 6 = 8$). Le soir, le WIP vaut $12 - 8 + 8 = 12$, et la file est vide.

**Étape 4 — Vérifier le nouveau régime.** Du jour 7 au jour 10, l'équipe livre 6 tickets par jour, autant qu'il en arrive : le flux est stable et la loi de Little s'applique.

$$\text{Temps de cycle} = \frac{12}{6} = 2 \text{ jours}$$

Le délai est divisé par deux sans embaucher. La hausse du débit (de 4 à 6 par jour) vient de la concentration : moins de changements de tâche. C'est un effet observé sur les relevés, pas une promesse automatique.

![Dessin 7 : diagramme de flux cumulé des dix jours, demandes entrées de 8 à 68, tickets livrés de 0 à 56, écart vertical final de 12 tickets et écart horizontal d'environ 2 jours](img/kanban-cfd-exemple.svg)

**Sur le graphe.**

- **Courbe grise.** Les demandes entrées : 8 au départ, puis 6 par jour, soit $8 + 6 \times 10 = 68$ au jour 10.
- **Courbe verte.** Les livraisons ont trois pentes : 4 par jour jusqu'à 16, 8 par jour jusqu'à 32, puis 6 par jour jusqu'à $32 + 4 \times 6 = 56$.
- **Écart vertical.** Il compte le WIP et la file : 14 au jour 5 (12 démarrés et 2 en file), puis $68 - 56 = 12$ au jour 10, file vide.
- **Écart horizontal.** Le 56e ticket est entré au jour $(56 - 8) / 6 = 8$ et sorti au jour 10 : environ 2 jours.
- **Interprétation.** Le graphe et la loi de Little donnent le même temps de cycle : deux lectures du même système.

**Pour aller plus loin — simuler le flux.** Le programme rejoue le scénario sur 60 jours, avec des arrivées au hasard (6 par jour en moyenne), avec et sans limite. Au-delà de 12 tickets démarrés, les interruptions font avancer chaque ticket deux fois moins vite.

```python run
# Simulation du flux : la même équipe, avec et sans limite de WIP.
import math
import random

DAYS = 60
ARRIVAL_MEAN = 6.0          # tickets arrivés par jour ouvré, en moyenne
INITIAL_WIP = 8             # tickets déjà démarrés au jour 0
CROWDING_THRESHOLD = 12     # au-delà, les interruptions ralentissent tout
FINISH_PROBABILITY = 0.6    # chance de finir un ticket dans la journée
CROWDED_PROBABILITY = 0.3   # même chance quand le WIP dépasse le seuil
SEED = 3

def poisson(rng, mean):
    """Nombre d'arrivées dans la journée (loi de Poisson, méthode de Knuth)."""
    floor = math.exp(-mean)
    count = 0
    product = rng.random()
    while product > floor:
        count += 1
        product *= rng.random()
    return count

def simulate(wip_limit, arrivals):
    rng = random.Random(SEED)
    start_days = [0] * INITIAL_WIP      # jour de démarrage de chaque ticket en cours
    queue = 0
    wip_total = 0
    queue_total = 0
    finished = 0
    cycle_total = 0
    for day, arrived in enumerate(arrivals, start=1):
        wip_total += len(start_days)
        queue_total += queue
        crowded = len(start_days) > CROWDING_THRESHOLD
        probability = CROWDED_PROBABILITY if crowded else FINISH_PROBABILITY
        remaining = []
        for start in start_days:
            if rng.random() < probability:
                finished += 1
                cycle_total += day - start
            else:
                remaining.append(start)
        ready = queue + arrived
        if wip_limit is None:
            started = ready
        else:
            started = min(ready, max(0, wip_limit - len(remaining)))
        queue = ready - started
        start_days = remaining + [day] * started
    return {
        "wip": wip_total / DAYS,
        "queue": queue_total / DAYS,
        "throughput": finished / DAYS,
        "cycle_time": cycle_total / finished,
    }

arrival_rng = random.Random(SEED)
arrivals = [poisson(arrival_rng, ARRIVAL_MEAN) for _ in range(DAYS)]
print(f"arrivées : {sum(arrivals)} tickets en {DAYS} jours, {sum(arrivals) / DAYS:.1f} par jour")
for label, limit in (("sans limite", None), ("limite 12", 12)):
    result = simulate(limit, arrivals)
    little = result["wip"] / result["throughput"]
    print(f"{label} : WIP moyen {result['wip']:.1f}, file moyenne {result['queue']:.1f}, "
          f"débit {result['throughput']:.1f} tickets/jour")
    print(f"   temps de cycle mesuré {result['cycle_time']:.1f} j, loi de Little {little:.1f} j")
```

**Ce que cela représente.**

- **Données.** Les mêmes 375 arrivées en 60 jours (6,2 par jour), rejouées avec et sans limite ; le temps de cycle est mesuré ticket par ticket.
- **Méthode.** On compare le temps de cycle mesuré à celui de la loi de Little : $\dfrac{19{,}4}{6{,}1} \approx 3{,}2$ jours sans limite et $\dfrac{10{,}3}{6{,}3} \approx 1{,}6$ jour avec.
- **Résultat.** Sans limite, temps de cycle mesuré $\approx 3{,}0$ jours ; avec la limite, $\approx 1{,}6$ jour, pour un débit voisin (6,1 et 6,3 par jour).
- **Interprétation.** La limite divise presque le délai par deux sans ralentir les sorties. En échange, 2,6 tickets en moyenne attendent en « À faire » : la surcharge devient visible.

Sans limite, l'écart entre 3,0 et 3,2 jours vient des tickets encore en cours au jour 60. La loi les compte dans le WIP, la mesure ne les compte pas encore. Changez `SEED` pour voir d'autres tirages.

# Pièges classiques

> **Piège classique** : poser des limites de WIP trop basses. « Une place par personne » paraît exigeant, mais le jour où un ticket bloque en validation, une personne n'a plus rien à tirer.
>
> Exemple chiffré : limite à 5 pour 5 développeurs qui finissent chacun un ticket par jour. Un ticket bloqué deux jours fait passer la capacité de 5 à 4 tickets par jour, soit $1 / 5 = 20\ \%$ de moins, sans gain de délai.
>
> Détection : des colonnes en aval vides pendant que la file d'entrée gonfle.

> **Piège n°2** : croire que la limite fait disparaître la file d'attente. L'équipe de l'exercice 7 reçoit 6 tickets par jour et en livre 5 : la file gagne $6 - 5 = 1$ ticket par jour, soit 20 tickets en 20 jours ouvrés.
>
> Le directeur voit ces 20 tickets et conclut que « Kanban ne marche pas ». Or la limite protège le temps de cycle des tickets démarrés, pas la longueur de la file. Seules une baisse de la demande ou une hausse du débit la font fondre.
>
> Détection : mesurer séparément la file (« À faire ») et le WIP, puis traiter la file à la source.

> **Piège n°3** : copier les colonnes d'un autre board. Une équipe garde ses tests cachés dans « En cours » : le board affiche un WIP de 8, mais un recomptage trouve 18 tickets entamés (8 en développement, 10 en test).
>
> Avec un débit de 6 par jour, la loi de Little attend $8 / 6 \approx 1{,}3$ jour de temps de cycle ; les dates des tickets livrés en montrent 3. Or $18 / 6 = 3$ : c'est le recomptage qui a raison, le board ment.
>
> Détection : recompter le travail réellement entamé et le comparer au board.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Que faire maintenant ?

**Difficulté : 1/5**

Le tableau d'une équipe montre, un mardi matin :

| À faire | En cours (5 au plus) | Validation (3 au plus) | Livré |
|---|---|---|---|
| 9 tickets | 4 tickets | 3 tickets | 12 tickets |

1. Combien de tickets sont démarrés et pas encore finis ?
2. Léa n'a plus rien à faire. Peut-elle prendre un ticket dans « À faire » ?
3. Karim vient de finir un ticket « En cours ». Peut-il le passer en « Validation » ?
4. Que doit faire Karim ?

**Solution**

1. $4 + 3 = 7$ tickets. Les 9 tickets « À faire » attendent : ils ne sont pas démarrés.

2. Oui. « En cours » compte 4 tickets pour 5 places : il en reste une.

3. Non. « Validation » est pleine, avec 3 tickets pour 3 places.

4. Il aide à valider un des trois tickets. Dès qu'un ticket passe en « Livré », une place se libère et il peut déposer le sien.

**À retenir.** Une colonne pleine n'est pas une punition. Elle montre à toute l'équipe où il faut aider.

## Exercice 2 — Trier avec les classes de service

**Difficulté : 2/5**

Mardi à 9 h, une place se libère en « En cours ». Quatre tickets attendent :

- **T1** : incident de production, l'application RH est inaccessible pour 180 salariés.
- **T2** : interface avec la paie, livraison contractuelle dans 12 jours ouvrés, 6 jours de travail estimés.
- **T3** : faute d'orthographe sur le portail.
- **T4** : dette technique, refonte d'un module qui accélérera les traitements futurs.

1. Attribuer une classe de service à chaque ticket, en justifiant.
2. Quel ticket démarre-t-on sur la place libre ?
3. Pour T2, comparer deux scénarios : démarrage immédiat, ou démarrage dans 5 jours. Quelle marge reste-t-il avant l'échéance dans chaque cas ?
4. Que fait-on de T3 et de T4 ?

**Solution**

1. Les classes :

- T1 : **accéléré**, le retard coûte très cher et tout de suite (180 salariés bloqués) ;
- T2 : **date fixe**, le retard coûte cher à une date contractuelle ;
- T3 : **standard**, le retard coûte peu et régulièrement ;
- T4 : **intangible**, le retard coûte peu aujourd'hui et beaucoup à long terme.

2. **T1** : la classe accéléré passe devant tout, et aucun autre ticket accéléré n'est en cours (un seul à la fois).

3. Démarrage immédiat : fin au jour 6, marge de $12 - 6 = 6$ jours ouvrés. Démarrage dans 5 jours : fin au jour $5 + 6 = 11$, marge de $12 - 11 = 1$ jour. Un jour ne couvre aucun aléa : T2 doit démarrer à la toute prochaine place libre.

4. T3 démarre à la prochaine place standard libre, dans l'ordre d'arrivée. T4 attend qu'aucun ticket standard n'attende : il ne prend jamais la place d'une demande client.

::: demonstration

**Données.** T2 : échéance $E = 12$ jours ouvrés, durée de travail $d = 6$ jours ; démarrage au jour $s = 0$ ou $s = 5$.

**On cherche.** La marge $m$ entre la fin de T2 et l'échéance, dans chaque scénario.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule la date de fin, puis la marge, pour chacun des deux démarrages.

La date de fin est le démarrage plus la durée, et la marge est l'échéance moins la date de fin :

$$m = E - (s + d)$$

Cas du démarrage immédiat, $s = 0$ :

$$m = 12 - (0 + 6) = 6$$

Cas du démarrage différé, $s = 5$ :

$$m = 12 - (5 + 6) = 1$$

Dans les deux cas, la marge baisse d'autant que le démarrage recule : l'échéance et la durée ne bougent pas.

**Conclusion.** Démarré tout de suite, T2 garde 6 jours ouvrés de marge ; démarré dans 5 jours, il n'en garde qu'1. La classe date fixe impose donc de planifier son démarrage tôt.

:::

```python run
DEADLINE = 12
WORK_DAYS = 6

for scenario, start in (("démarrage immédiat", 0), ("démarrage dans 5 jours", 5)):
    finish = start + WORK_DAYS
    margin = DEADLINE - finish
    print(f"{scenario} : fin au jour {finish}, marge de {margin} jour(s)")
```

![Dessin 9 : planning de T1 et T2 avec l'échéance au jour 12 ; marge de 6 jours en démarrage immédiat contre 1 jour en démarrage différé](img/kanban-exo2-planning.svg)

**Sur le graphe.**

- **Barre orange.** T1, en accéléré, se termine au jour 1.
- **Barres violettes.** T2 dure 6 jours dans les deux cas : fin au jour 6 ou au jour 11.
- **Marges hachurées.** Jusqu'à l'échéance rouge du jour 12 : $12 - 6 = 6$ jours, puis $12 - 11 = 1$ jour.
- **Interprétation.** La date et l'estimation ne bougent pas : seule la date de démarrage décide de la marge.

## Exercice 3 — Mesurer le flux et poser la première limite

**Difficulté : 3/5**

Sur le board de l'équipe support, on relève 60 tickets livrés en 15 jours ouvrés. Un comptage du lundi donne 16 tickets démarrés (10 en « En cours », 6 en « Validation »).

1. Calculer le débit de l'équipe.
2. Calculer le temps de cycle actuel.
3. L'équipe pose une limite de WIP à 10 (7 en « En cours », 3 en « Validation ») et garde le même débit. Calculer le nouveau temps de cycle et la baisse du délai en pourcentage.
4. Pour descendre à la limite, l'équipe finit des tickets sans en démarrer, à 4 par jour ; les arrivées attendent en « À faire ». Combien de jours faut-il pour que le WIP soit au plus de 10 ?

**Solution**

1. Le débit vaut $60 / 15 = 4$ tickets par jour ouvré.

2. Le temps de cycle vaut $16 / 4 = 4$ jours.

3. Le nouveau temps de cycle vaut $10 / 4 = 2{,}5$ jours. La baisse est de $4 - 2{,}5 = 1{,}5$ jour, soit $1{,}5 / 4 = 37{,}5\ \%$ de délai en moins, sans travailler plus vite.

4. Après 1 jour, le WIP vaut $16 - 4 = 12$, encore au-dessus de 10 ; après 2 jours, il vaut $12 - 4 = 8$. Il faut **2 jours**. Les arrivées ne sont pas perdues : elles attendent en « À faire ».

::: demonstration

**Données.** 60 tickets livrés en 15 jours ouvrés ; WIP de 16 ; nouvelle limite de 10 ; résorption à 4 tickets par jour, sans démarrage.

**On cherche.** Le débit, les deux temps de cycle, la baisse relative du délai, et le nombre de jours $n$ pour que le WIP soit au plus de 10.

**Raisonnement.** Démonstration directe : on applique la définition du débit, puis la loi de Little, puis on résout une inéquation.

On note $F$ les tickets finis, $J$ le nombre de jours, $W_1$ et $W_2$ le WIP avant et après la limite.

**Étape 1, les formules.** Le débit $D$ est une définition. Les temps de cycle viennent de la loi de Little :

$$D = \frac{F}{J} \qquad T_1 = \frac{W_1}{D} \qquad T_2 = \frac{W_2}{D}$$

**Étape 2, la baisse relative.** On divise la baisse par le délai de départ, puis on simplifie par $D$ :

$$\frac{T_1 - T_2}{T_1} = \frac{W_1 - W_2}{W_1}$$

À débit égal, la baisse du délai est donc la baisse du WIP.

**Étape 3, les nombres.** On remplace :

$$D = \frac{60}{15} = 4 \qquad T_1 = \frac{16}{4} = 4 \qquad T_2 = \frac{10}{4} = 2{,}5$$

La baisse vaut $6/16 = 0{,}375$, soit 37,5 %.

**Étape 4, la durée de résorption.** Après $n$ jours sans démarrage, le WIP vaut $16 - 4n$. On cherche le plus petit entier $n$ tel que :

$$16 - 4n \le 10$$

:::: calcul Résolution de l'inéquation

- [3] On retranche 16 aux deux membres :

  $$-4n \le -6$$

- [4] On divise par $-4$, qui est négatif : le sens de l'inégalité change.

  $$n \ge \frac{6}{4}$$

- [4] On simplifie la fraction : $\dfrac{6}{4} = 1{,}5$.

- [2] $n$ est un nombre entier de jours, au moins égal à 1,5 : on prend l'entier suivant.

- [1] Résultat :

  $$n = 2$$

::::

**Conclusion.** Le débit vaut 4 tickets par jour ; le temps de cycle passe de 4 à 2,5 jours, soit 37,5 % de délai en moins. Il faut 2 jours pour que le WIP soit au plus de 10.

:::

```python run
import math

DELIVERED = 60
DAYS = 15
WIP_BEFORE = 16
WIP_LIMIT = 10
DRAIN_RATE = 4

throughput = DELIVERED / DAYS
cycle_before = WIP_BEFORE / throughput
cycle_after = WIP_LIMIT / throughput
reduction = (cycle_before - cycle_after) / cycle_before
drain_days = math.ceil((WIP_BEFORE - WIP_LIMIT) / DRAIN_RATE)
print(f"débit : {throughput:.0f} tickets/jour")
print(f"temps de cycle : {cycle_before:.1f} jours avant, {cycle_after:.1f} jours après")
print(f"baisse du délai : {reduction:.1%}")
print(f"jours pour descendre à {WIP_LIMIT} : {drain_days}")
```

![Dessin 8 : barres du temps de cycle, 4,0 jours avant la limite contre 2,5 jours après, gain de 1,5 jour soit 37,5 %](img/kanban-exo1-graphe.svg)

**Sur le graphe.**

- **Base commune.** Les deux barres partagent le même débit : 4 tickets par jour.
- **Barres.** L'orange (WIP 16) monte à 4,0 jours ; la bleue (WIP 10) à 2,5 jours.
- **Écart.** $\dfrac{16}{4} - \dfrac{10}{4} = \dfrac{6}{4} = 1{,}5$ jour, soit 37,5 % du délai de départ.
- **Interprétation.** Le délai dépend du nombre de tickets démarrés, pas de l'effort fourni.

## Exercice 4 — Le ticket qui vieillit

**Difficulté : 3/5**

Voici les temps de cycle des 20 derniers tickets livrés, en jours ouvrés, déjà rangés :

1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, 5, 6, 9.

Ce matin, quatre tickets sont en cours. Leur âge est de 1 jour (A), 3 jours (B), 4 jours (C) et 5 jours (D).

1. Calculer le temps de cycle moyen.
2. En combien de jours 85 % des tickets ont-ils été finis ?
3. Rédiger l'attente de niveau de service de l'équipe.
4. Dans quel ordre s'occuper des tickets A, B, C et D ?
5. Pourquoi ne pas annoncer la moyenne aux clients ?

**Solution**

1. La somme vaut 63, donc la moyenne est $63/20 = 3{,}15$ jours.

2. $0{,}85 \times 20 = 17$ tickets. Le 17e de la liste vaut 4 : **4 jours**.

3. « 85 % des tickets sont finis en 4 jours ouvrés ou moins. »

4. D d'abord : il a déjà dépassé 4 jours. Puis C, qui atteint la limite aujourd'hui, puis B. A vient d'arriver.

5. La moyenne cache les retards : ici, 6 tickets sur 20 ont demandé 4 jours ou plus. Une durée avec un pourcentage dit au client ce qu'il risque.

![Exercice 4 : répartition des 20 temps de cycle ; 17 tickets sont finis en 4 jours ou moins, 3 ont dépassé, dont un de 9 jours](img/kanban-ex-age.svg)

**Sur le graphe.**

- **Barres bleues.** Les 17 tickets dans l'attente de niveau de service.
- **Barres orange.** Les 3 tickets qui ont dépassé 4 jours.
- **Interprétation.** Le ticket de 9 jours n'a pas surpris le dernier jour. Son âge le signalait dès le cinquième.

## Exercice 5 — Trouver l'étape qui freine

**Difficulté : 4/5**

Trois développeurs finissent chacun 2 tickets par jour. Un seul testeur les valide, à 4 tickets par jour.

1. Combien de tickets l'équipe livre-t-elle par jour ? Quelle étape freine ?
2. Sans limite, de combien la file devant la validation grossit-elle en 10 jours ?
3. Un quatrième développeur est proposé. Que change-t-il ?
4. Un développeur peut aussi valider, à 3 tickets par jour. On note $x$ la part de sa journée qu'il y passe. Exprimer les tickets développés et les tickets validés par jour.
5. Pour quelle valeur de $x$ les deux étapes vont-elles à la même vitesse ? Quel est alors le débit ?

**Solution**

1. Le développement fournit $3 \times 2 = 6$ tickets, la validation 4. L'équipe livre **4 tickets** : la validation freine.

2. La file gagne $6 - 4 = 2$ tickets par jour, donc 20 en 10 jours.

3. Rien n'est livré de plus. La file gagne 4 tickets par jour au lieu de 2.

4. Le développement perd $2x$, et la validation gagne $3x$ :

   $$d(x) = 6 - 2x \qquad v(x) = 4 + 3x$$

5. On écrit $6 - 2x = 4 + 3x$, donc $5x = 2$ et $x = 0{,}4$. Deux jours par semaine de validation donnent $6 - 0{,}8 = 5{,}2$ tickets par jour, soit 30 % de plus sans embaucher.

![Exercice 5 : le développement baisse et la validation monte quand un développeur aide à valider ; les droites se croisent à 40 % de sa journée, pour 5,2 tickets par jour](img/kanban-ex-goulot.svg)

**Sur le graphe.**

- **Trait épais.** L'équipe livre toujours au rythme de l'étape la plus lente.
- **Sommet.** À 40 %, aucune étape n'attend l'autre.
- **Interprétation.** Au-delà de 40 %, aider davantage fait baisser le débit : c'est alors le développement qui freine.

## Exercice 6 — Tenir un délai promis

**Difficulté : 4/5**

L'équipe promet aux clients un délai moyen de 3 jours. Elle finit 5 tickets par jour. Un ticket passe en moyenne 2 jours en « En cours » et 1 jour en « Validation ».

1. Quelle limite totale de WIP faut-il ?
2. Comment la partager entre les deux colonnes ?
3. Pendant les congés, l'équipe ne finit plus que 4 tickets par jour. Que devient le délai, si la limite ne change pas ?
4. Quelle limite tient la promesse toute l'année ? Que perd-on le reste du temps ?

**Solution**

1. La loi de Little donne $5 \times 3 = 15$ tickets.

2. Elle s'applique aussi à chaque colonne : $5 \times 2 = 10$ places « En cours » et $5 \times 1 = 5$ en « Validation ». On retrouve 15.

3. $15 / 4 = 3{,}75$ jours : la promesse n'est plus tenue.

4. $4 \times 3 = 12$ tickets. Avec 5 tickets par jour, le délai descend même à $12/5 = 2{,}4$ jours. En échange, il reste peu de tickets en réserve : si l'un d'eux bloque, une personne peut se retrouver sans travail.

![Exercice 6 : délai moyen selon le débit, pour une limite de 15 et une limite de 12 ; à 4 tickets par jour, seule la limite de 12 tient les 3 jours](img/kanban-ex-delai.svg)

**Sur le graphe.**

- **Ligne rouge.** La promesse de 3 jours.
- **À 4 tickets par jour.** La courbe orange passe au-dessus de la ligne, la courbe verte la touche.
- **Interprétation.** Une limite se règle sur les semaines difficiles, pas sur les bonnes.

## Exercice 7 — « Démarrez tout, sinon les clients attendent ! » (exercice pivot : décision)

**Difficulté : 5/5**

Le directeur des opérations voit des tickets en « À faire » et demande de « tout démarrer comme avant ». Les relevés sur 20 jours ouvrés donnent, avec la limite à 12 : 6 arrivées par jour, débit de 5 tickets par jour, WIP de 12. Avant la limite : WIP de 24, même débit.

![Dessin 10 : le directeur pousse à tout démarrer ; boards à WIP 12 et à WIP 24, et trois options de décision](img/kanban-exo3-situation.svg)

1. Calculer le temps de cycle dans les deux régimes.
2. Que devient le temps de cycle si l'équipe suit le directeur et double son WIP ?
3. Le débit change-t-il ? Combien de tickets les deux régimes livrent-ils en 20 jours ?
4. Trois options sont possibles. (A) Suivre le directeur. (B) Tenir la limite et supprimer les demandes faites deux fois, 30 % du total. (C) Tenir la limite et ajouter un développeur, pour un débit de 6 par jour. Laquelle recommandez-vous ?

**Rappel.** [Files d'attente](../../mathematiques/fil-6-graphes-reseaux/files-attente-dimensionnement.md) : si les arrivées dépassent le débit, la file grandit sans s'arrêter, quelle que soit l'organisation.

**Solution**

1. Avec la limite, $12 / 5 = 2{,}4$ jours ; sans limite, $24 / 5 = 4{,}8$ jours.

2. Le WIP passe de 12 à 24 : le temps de cycle double, de 2,4 à 4,8 jours. Les clients attendent **deux fois plus**, l'inverse de l'objectif.

3. Non. Le débit est la capacité de sortie de l'équipe, pas le nombre de tickets entamés : les deux régimes livrent $5 \times 20 = 100$ tickets en 20 jours.

4. **B d'abord, C en appui, jamais A** :

- **A** double le délai sans rien livrer de plus et multiplie les interruptions ;
- **B** retire $30\ \% \times 6 = 1{,}8$ demande par jour : il en reste 4,2, sous le débit de 5, et la file baisse de 0,8 ticket par jour ;
- **C** porte le débit à 6, égal aux arrivées : la file cesse de grossir mais ne baisse pas ; le temps de cycle devient $12 / 6 = 2{,}0$ jours.

On lance B tout de suite (presque gratuit), puis C si la file ne fond pas assez vite. Le board, avec sa file visible, montrera ce qui a marché.

::: demonstration

**Données.** Arrivées $a = 6$ tickets par jour ; débit $D = 5$ tickets par jour ; WIP de 12 avec la limite, de 24 sans. Il y a 30 % de demandes redondantes ; le débit passe à 6 avec un développeur de plus.

**On cherche.** Les temps de cycle des deux régimes, et la variation quotidienne de la file pour chaque option.

**Raisonnement.** Raisonnement par disjonction de cas : on applique la loi de Little, puis on examine les options une par une.

**Étape 1, les temps de cycle.** Avec un débit $D$, la loi de Little donne $T = W/D$. Pour deux valeurs du WIP, au même débit, le rapport des délais est celui des WIP :

$$\frac{T_{24}}{T_{12}} = \frac{W_{24}}{W_{12}} = \frac{24}{12} = 2$$

On remplace par $D = 5$ :

$$T_{12} = \frac{12}{5} = 2{,}4 \text{ jours} \qquad T_{24} = \frac{24}{5} = 4{,}8 \text{ jours}$$

**Étape 2, la variation de la file.** Chaque jour, la file gagne les arrivées et perd les tickets démarrés ; en régime établi, on démarre autant qu'on livre. La variation vaut donc $\Delta = a - D$.

:::: calcul Variation quotidienne de la file, option par option

- [3] Aujourd'hui, $a = 6$ et $D = 5$ :

  $$\Delta = 6 - 5 = 1$$

- [4] Option B : les demandes redondantes sont retirées des arrivées.

  $$a_B = 6 \times (1 - 0{,}30) = 6 \times 0{,}70 = 4{,}2$$

- [3] La file varie alors de :

  $$\Delta_B = 4{,}2 - 5 = -0{,}8$$

- [4] Option C : le débit passe à 6, les arrivées restent à 6, et le WIP reste de 12.

  $$\Delta_C = 6 - 6 = 0 \qquad T_C = \frac{12}{6} = 2$$

- [2] Option A : le débit reste à 5, donc $\Delta_A = 1$, et le temps de cycle passe à 4,8 jours.

- [1] Résultat : seule B fait baisser la file (de 0,8 ticket par jour) ; C l'arrête ; A ne fait que la cacher dans le WIP.

::::

**Conclusion.** Doubler le WIP double le temps de cycle (2,4 puis 4,8 jours) sans changer le débit. On recommande B, qui fait baisser la file de 0,8 ticket par jour, puis C en appui (temps de cycle de 2,0 jours) ; jamais A.

:::

```python run
ARRIVALS = 6
THROUGHPUT = 5
WIP_LIMITED = 12
WIP_UNLIMITED = 24
REDUNDANT_SHARE = 0.30
REINFORCED_THROUGHPUT = 6
OBSERVED_DAYS = 20

for wip in (WIP_LIMITED, WIP_UNLIMITED):
    print(f"WIP {wip} : temps de cycle = {wip / THROUGHPUT:.1f} jours")
print(f"livrés en {OBSERVED_DAYS} jours : {THROUGHPUT * OBSERVED_DAYS} tickets, dans les deux régimes")
filtered_arrivals = ARRIVALS * (1 - REDUNDANT_SHARE)
options = {
    "A, tout démarrer": ARRIVALS - THROUGHPUT,
    "B, traiter la source": filtered_arrivals - THROUGHPUT,
    "C, +1 développeur": ARRIVALS - REINFORCED_THROUGHPUT,
}
for name, change in options.items():
    print(f"option {name} : la file varie de {change:+.1f} ticket(s) par jour")
print(f"option C : temps de cycle = {WIP_LIMITED / REINFORCED_THROUGHPUT:.1f} jours")
```

![Dessin 11 : droite du temps de cycle en fonction du WIP à débit constant de 5 tickets par jour, point bleu à 2,4 jours pour un WIP de 12, point orange à 4,8 jours pour un WIP de 24](img/kanban-exo3-graphe.svg)

**Sur le graphe.**

- **Droite bleue.** Elle trace le temps de cycle $T = \text{WIP} / 5$ pour un WIP de 0 à 30, et part de l'origine.
- **Points.** Le bleu (WIP 12, 2,4 jours) et l'orange (WIP 24, 4,8 jours) sont sur la droite.
- **Zone orangée.** Au-delà de la limite, là où le directeur propose d'aller, la droite monte à deux fois plus haut.
- **Interprétation.** Une droite qui passe par l'origine traduit une proportionnalité : chaque ticket démarré en plus allonge le délai de tous les autres.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une colonne limitée à 4 contient 4 tickets. Vous venez de finir votre travail dans la colonne d'avant. Que faites-vous ?
2. Une équipe a 18 tickets démarrés et en finit 6 par jour. Quel est le temps de cycle moyen ?
3. Il arrive 7 tickets par jour et l'équipe en finit 5. Que devient la file en 10 jours ?
4. Un incident bloque toute la production. Quelle classe de service lui donner, et combien de tickets de cette classe à la fois ?
5. Cette question vient du cours Scrum. Que choisit l'équipe au début d'un sprint, que Kanban ne demande pas ?

**Solution**

1. **J'aide à finir un ticket de la colonne pleine.** Je ne démarre rien. À revoir : [Le tirage](#le-tirage-on-ne-pousse-pas-on-tire).
2. **3 jours.** $18/6 = 3$. À revoir : [la loi de Little](#indicateur-1-les-quatre-mesures-du-flux-et-la-loi-de-little).
3. **Elle grossit de 20 tickets.** Elle gagne 2 tickets par jour. À revoir : le piège n°2 dans [Pièges classiques](#pieges-classiques).
4. **Accéléré, un seul à la fois.** À revoir : [Règle 3](#regle-3-les-classes-de-service).
5. **Un objectif de sprint et le travail des deux semaines.** Kanban tire les tickets un par un. À revoir : [Scrum](scrum.md).

## L'essentiel

- Kanban gère un flux continu par trois pratiques : définir et visualiser le flux, gérer activement les éléments, améliorer le flux.

  - $\boldsymbol{\text{WIP} = \text{tickets démarrés} - \text{tickets finis}}$

- On tire le travail : pas de démarrage sans place libre sous la limite.

  - $\boldsymbol{\text{WIP} \le \text{limite}}$

- La loi de Little relie les moyennes des mesures du flux, pour un système stable.

  - $\boldsymbol{\text{WIP} = \text{Débit} \times \text{Temps de cycle}}$

- Le débit se compte sur les sorties, en tickets par jour ouvré.

  - $\boldsymbol{\text{Débit} = \dfrac{\text{tickets finis}}{\text{jours ouvrés}}}$

- Le temps de cycle se déduit des deux autres et se lit aussi sur le diagramme de flux cumulé.

  - $\boldsymbol{\text{Temps de cycle} = \dfrac{\text{WIP}}{\text{Débit}}}$

- L'âge d'un ticket en cours se compare chaque matin à la SLE, pour agir avant le retard.

  - $\boldsymbol{\text{âge} = \text{aujourd'hui} - \text{date de démarrage}}$

- La file d'attente grossit tant que la demande dépasse le débit, limite ou pas.

  - $\boldsymbol{\Delta_{\text{file}} = \text{arrivées} - \text{débit}}$

- Image mentale : l'autoroute. Quand trop de voitures entrent, plus personne n'avance.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Rendre le travail visible | Board à colonnes, un ticket par demande, démarrage et fin définis | Règle 1 |
| Empêcher que tout soit entamé | Limites de WIP par colonne et tirage (*pull*) | Règle 2 |
| Suivre le flux | WIP, débit, âge des éléments, temps de cycle | Indicateur 1 |
| Prévoir le délai d'un ticket | Loi de Little : temps de cycle = WIP ÷ débit | Indicateur 1 |
| Agir avant un retard | Âge des tickets en cours comparé à la SLE | Indicateur 1 |
| Décider qui passe devant | Classes de service : accéléré, date fixe, standard, intangible | Règle 3 |
| Diagnostiquer le flux d'un coup d'œil | Diagramme de flux cumulé (CFD) | Indicateur 2 |
| Tester une limite sans risque | Simulation Python avec et sans limite | Exemple travaillé |
| Trouver où aider en premier | L'étape au plus petit débit ; l'équipe livre à sa vitesse | Exercice 5 |
| Choisir une limite pour un délai promis | WIP = débit des semaines difficiles × délai promis | Exercice 6 |
| Répondre à « démarrez tout ! » | Doubler le WIP double le délai, pas le débit | Exercice 7 |

# Ressources et liens

## Sources du cours

- [*The Kanban Guide*, version de mai 2025 (en anglais)](https://kanbanguides.org/the-kanban-guide/) : les trois pratiques, les quatre mesures du flux, l'attente de niveau de service.
- [Kanban University, *Guide de la méthode Kanban* (en anglais)](https://kanban.university/kanban-guide/) : limites de travail en cours, classes de service.

## Vidéos et liens

- [Traductions du guide Kanban (kanbanguides.org)](https://kanbanguides.org/translations)
- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
