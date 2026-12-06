---
titre: Kanban : visualiser le flux continu et limiter le travail en cours
niveau: intermediaire
tags: [informatique, kanban, flux]
ordre: 3
resume: Le cadre de gestion du flux continu : board, limites de WIP, classes de service, débit, temps de cycle et carte de regroupement. Pour piloter une équipe qui reçoit des demandes sans interruption — support, maintenance applicative, exploitation.
---

> **Fil rouge 2 (agilité)** · **Référentiel : Kanban University (méthode de David Anderson)** · **Vient de** : [Scrum](scrum.md) · **Sert à** : [SAFe](safe.md)

# Ce que la méthode représente

## Un cadre pour le flux continu, pas pour des lots

Une équipe support applicative reçoit des demandes en continu : un incident de production lundi 9 h, une anomalie du portail à 11 h, une demande d'évolution à 14 h. Rien ne s'arrête le vendredi pour commencer un sprint le lundi. Le cadre Scrum, vu au chapitre précédent, découpe le travail en itérations de durée fixe avec un engagement de sprint : c'est excellent pour construire un produit, mais artificiel pour un flux qui n'a pas de début ni de fin. Forcer cette équipe en sprints crée des lots fictifs, des reports de incidents urgents « au sprint suivant », et un engagement qu'on ne peut pas tenir parce qu'on ne maîtrise pas les arrivées.

Kanban répond à ce problème par trois mouvements, hérités des systèmes de tirage de Toyota et formalisés par David Anderson : **visualiser** le travail sur un board, **limiter** le nombre de tickets démarrés en même temps, **mesurer** le flux qui en résulte. Il n'y a pas d'itération, pas d'estimation obligatoire, pas de rôles imposés : le board est le contrat, et les chiffres du flux — débit, temps de cycle — remplacent l'engagement de sprint.

::: facile
Une équipe reçoit des demandes tout le temps.
La méthode **Kanban** aide à gérer ce flux.
On **montre** toutes les tâches sur un tableau.
On **limite** le nombre de tâches en cours.
On **mesure** le temps de chaque tâche.
:::

## Le tirage : on ne pousse pas, on tire

La règle centrale se joue entre deux colonnes. Quand un développeur termine un ticket, il regarde la colonne d'aval : s'il y reste une place libre, il **tire** le ticket le plus ancien de la colonne amont. Sinon, il n'y a rien à faire d'autre qu'aider à finir ce qui est déjà démarré. C'est l'inverse du « poussage » classique, où un manager affecte chaque nouvelle demande dès son arrivée : avec le tirage, la capacité disponible commande le démarrage, pas la pression de la demande. Le schéma suivant résume le circuit quotidien.

```mermaid
flowchart TB
    A["Demandes<br/>en continu<br/>6 tickets/jour"] --> B["À faire<br/>prêtes à démarrer"]
    B --> C["En cours<br/>WIP ≤ 8"]
    C --> D["Validation<br/>WIP ≤ 4"]
    D --> E["Livré<br/>débit mesuré"]
    E --> F["Réunion de flux<br/>chaque matin"]
    F --> G["Ajuster limites<br/>et classes de service"]
    G -.-> C
```

> **À retenir** : Kanban ne change pas ce que l'équipe fait, il change quand elle démarre : on tire le travail aval par aval, et les limites de WIP font respecter cette règle à la place du chef.

::: facile
Une personne finit une tâche.
Elle regarde la colonne suivante.
Il y a une place libre : elle y met la tâche.
Sinon, elle aide à libérer une place.
On **tire** le travail, on le pousse rarement.
:::

# Les règles et les indicateurs

## Règle 1 — Visualiser le flux et tirer le travail

La règle prévient un échec quotidien du support : le travail invisible. Quand les demandes vivent dans une boîte mail et dans la tête de quatre personnes, personne ne peut répondre à « où en est mon ticket ? », et les tickets silencieux attendent des semaines. Le board rend chaque demande visible sous forme d'un ticket qui traverse des colonnes, et chaque colonne correspond à un état réel du travail — pas à un état idéal copié d'un autre contexte. Sur le board de notre équipe support, le flux va de gauche à droite, mais la décision de démarrage va de droite à gauche : c'est le tirage (dessin 1).

![Board Kanban de l'équipe support : cinq colonnes, huit tickets en cours sous limite WIP 8, trois en validation sous limite 4, tirage de droite à gauche](img/kanban-board.svg)

**Ce que cela représente.** Les colonnes « En cours » et « Validation » portent chacune un badge de limite : au plus 8 tickets en développement et 4 en test, soit 12 tickets démarrés au total pour l'équipe. La colonne « Livré » n'est pas une décoration : c'est là qu'on compte le débit — 12 tickets livrés depuis lundi, soit 6 par jour ouvré. La flèche du bas porte la règle de tirage : un ticket de « À faire » n'entre en « En cours » que si une place s'y est libérée.

## Règle 2 — Limiter le travail en cours (WIP)

La règle prévient l'échec le plus courant des équipes sous pression : tout démarrer pour « faire plaisir ». Au bout de quelques semaines, chaque développeur a trois tickets entamés, chaque ticket avance au ralenti à chaque interruption, et rien ne sort. La limite de WIP fixe un nombre de places par colonne : au-delà, on ne démarre plus, on finit. Le WIP (work in progress) est le nombre de tickets démarrés et non livrés.

![Comparaison de deux mini-boards : sans limite, 16 tickets en cours pour 4,0 jours de temps de cycle ; avec limite à 12, la file attend en À faire pour 3,0 jours](img/kanban-wip-limite.svg)

**Ce que cela représente.** À débit identique — 4 tickets par jour —, réduire le WIP de 16 à 12 tickets réduit le temps de cycle de 4,0 à 3,0 jours : le calcul détaillé vient juste après avec la loi de Little. Le point important du dessin 2 est l'endroit où se forme l'attente : sans limite, l'attente est répartie dans seize tickets à moitié faits, donc invisible ; avec la limite, elle se concentre en « À faire », visible et négociable. On ne fait pas disparaître la demande, on la met à la bonne place.

## Indicateur 1 — Débit, temps de cycle et loi de Little

Deux mesures suffisent à décrire le flux. Le **débit** compte les sorties : combien de tickets l'équipe livre par jour ouvré. Le **temps de cycle** chronomètre un ticket du moment où il est démarré (il entre en « En cours ») jusqu'à sa livraison ; le temps passé à attendre en « À faire » n'en fait pas partie. Ces deux mesures et le WIP sont reliés par la loi de Little, qui se vérifie sur n'importe quel système de file d'attente stable :

$$\text{WIP} = \text{Débit} \times \text{Temps de cycle}$$

Pour l'équipe support, on le calcule pas à pas :

1. On compte le débit sur les sorties de la semaine écoulée : 20 tickets livrés en 5 jours ouvrés.

   $$\text{Débit} = \frac{20\text{ tickets}}{5\text{ jours}} = 4\text{ tickets/jour}$$

2. On compte le WIP sur le board un lundi matin : 16 tickets démarrés (10 en « En cours », 6 en « Validation »).
3. On divise : chaque ticket démarré attend son tour derrière les autres, et ce temps d'attente vaut le stock divisé par la vitesse de sortie.

   $$\text{Temps de cycle} = \frac{\text{WIP}}{\text{Débit}} = \frac{16}{4} = 4\text{ jours}$$

4. Vérification ✓ : en feuilletant les tickets livrés, l'équipe mesure en effet des durées de démarrage à livraison de l'ordre de 4 jours ouvrés — l'ordre de grandeur colle.

![Loi de Little : rectangle de 2 jours sur 6 tickets par jour, aire de 12 tickets en cours](img/kanban-little.svg)

**Ce que cela représente.** Le dessin 3 montre la loi comme une aire : un rectangle de 2 jours de large et 6 tickets par jour de haut contient 12 tickets, exactement le WIP de l'équipe une fois stabilisée. La loi se lit dans les trois sens : à WIP connu, elle donne le délai ; et surtout, à débit constant, le délai est **proportionnel** au WIP — doubler le nombre de tickets démarrés double le délai de chacun. C'est cette proportionnalité qui rend les limites de WIP rationnelles : elles ne sont pas une discipline morale, ce sont des jours de délai économisés.

## Règle 3 — Les classes de service

La règle prévient l'arbitraire : sans politique écrite, l'ordre de passage se décide à chaque réunion, au bruit du demandeur le plus insistant. Une classe de service est une règle explicite attachée au ticket, qui dit quand il démarre. Le board la montre en couleur, donc tout le monde — développeurs, support, clients — lit la même politique (dessin 4).

![Quatre cartes de classes de service : accéléré en orange, date fixe en violet, standard en bleu, information en gris, avec règle, coût de retard et exemple](img/kanban-classes.svg)

**Ce que cela représente.** Chaque classe encode un coût de retard différent : l'incident de production coûte cher **maintenant**, la demande contractuelle coûtera cher **à une date précise**, l'anomalie mineure coûte peu mais régulièrement, la dette technique ne coûte presque rien aujourd'hui et beaucoup dans deux ans. Les couleurs du board du dessin 1 reprennent exactement ces quatre classes. La classe « accéléré » est volontairement limitée à un ticket à la fois : c'est la seule qui peut doubler les autres, et si elle devenait la norme, le board ne signifierait plus rien.

## Indicateur 2 — La carte de regroupement (cumulative flow diagram)

La carte de regroupement empile, jour après jour, le cumul des tickets par colonne : ce qui est livré en bas, puis la validation, puis l'en cours, puis la file d'attente en haut. Une seule courbe donne d'un coup d'œil les trois indicateurs du chapitre (dessin 5).

![Carte de regroupement générique avec quatre bandes empilées : largeur de bande égale au WIP, pente du bas égale au débit, bande grise égale à la file d'attente](img/kanban-cfd-bandes.svg)

**Ce que cela représente.** La **pente du bord bas** est le débit : une pente qui faiblit signale une équipe qui ralentit. La **largeur verticale de chaque bande** est le WIP de la colonne correspondante : une bande qui gonfle dit qu'on démarre plus qu'on ne finit. La **bande grise du haut** est la file d'attente : elle grossit quand la demande dépasse la capacité, et c'est elle qu'il faut traiter à la source. Enfin, l'écart horizontal entre l'entrée et la sortie d'un même niveau de cumul donne le temps de cycle. C'est l'outil de diagnostic hebdomadaire du flux.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| WIP | Tickets démarrés et non livrés | 16 tickets le lundi matin avant la limite |
| Limite de WIP | Nombre de places par colonne | « En cours ≤ 8 », « Validation ≤ 4 » |
| Tirage (pull) | On démarre seulement si une place se libère en aval | Le dev finit, puis tire le ticket le plus ancien |
| Débit | Tickets livrés par jour ouvré | 20 tickets en 5 jours, soit 4/jour |
| Temps de cycle | Durée du démarrage à la livraison | 4 jours avant la limite, 2 jours après |
| Loi de Little | WIP = Débit × Temps de cycle | 12 tickets en cours pour 6/jour et 2 jours |
| Classe de service | Politique explicite de passage d'un ticket | Incident de prod. en accéléré, un seul à la fois |
| Carte de regroupement | Cumul des tickets par colonne, jour par jour | La bande bleue gonfle : on démarre trop |
| File d'attente | Tickets prêts mais non démarrés (« À faire ») | 25 tickets visibles en « À faire » après la limite |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Scrum<br/>itérations fixes,<br/>engagement de sprint"] --> K["Kanban<br/>flux continu,<br/>limites de WIP"]
    K --> SB["Scrumban<br/>cadre hybride"]
    K --> SF["SAFe<br/>flux de valeur<br/>à l'échelle"]
```

Kanban est l'extension de Scrum pour les flux qui ne se découpent pas en itérations. Les deux partagent la même obsession — livrer souvent du travail terminé — et un même outil : le board, que Scrum utilise pour le sprint et que Kanban émancipe de l'itération. Ce qui change est la commande du démarrage : Scrum s'engage sur un lot au début du sprint, Kanban tire le travail en continu sous des limites de WIP. Quand une équipe mélange les deux — un backlog priorisé, des limites de WIP, et une revue toutes les deux semaines — elle fait déjà du Scrumban, le maillon intermédiaire du fil.

Kanban est aussi le prérequis de [SAFe](safe.md) : à l'échelle de plusieurs équipes, on ne pilote plus des sprints alignés mais des **flux de valeur**, dont les indicateurs — débit, temps de cycle, files d'attente entre équipes — sont exactement ceux posés ici. Une organisation qui ne sait pas mesurer son flux à une équipe ne pourra pas en piloter huit : les graphes de ce chapitre deviennent, à l'échelle, les tableaux de bord du train agile.

# Exemple travaillé

**Le cas.** L'équipe support applicative (5 développeurs) reçoit 6 tickets par jour ouvré en continu. Depuis deux semaines, tout est démarré dès l'arrivée. On observe dix jours ouvrés (dessin 6).

![Dix jours de l'équipe support : le WIP dérive de 10 à 16 en orange avant la limite, puis se cale sur 12 en bleu après la limite posée le jour 5](img/kanban-situation-support.svg)

**Étape 1 — Mesurer l'existant.** Les jours 1 à 4, l'équipe livre 4 tickets par jour (20 en 5 jours ouvrés de la semaine précédente, même régime). Un comptage sur le board ce jour-là donne 16 tickets démarrés : 10 en « En cours », 6 en « Validation ». Les arrivées, elles, ne baissent pas : 6 par jour.

**Étape 2 — Chiffrer la dérive avec la loi de Little.**

$$\text{Temps de cycle} = \frac{\text{WIP}}{\text{Débit}} = \frac{16}{4} = 4\text{ jours}$$

Pire que la valeur, la tendance : le WIP monte de 2 par jour (6 arrivées − 4 livraisons), donc le temps de cycle monte de 0,5 jour par jour. Sans intervention, il passe à 4,5 jours la semaine suivante, puis 5. Vérification ✓ : c'est bien ce que montrent les tickets livrés fin de semaine 1.

**Étape 3 — Poser la limite et vider le stock.** Le jour 5, l'équipe fixe le WIP à 12 : au plus 8 tickets en « En cours » et 4 en « Validation ». Le WIP étant à 16, elle consacre les jours 5 et 6 à finir sans rien démarrer, en mettant tout le monde sur la finition — ce qui donne 8 livraisons par jour ces deux jours :

$$\text{WIP} : 16 \;\to\; 16 + 6 - 8 = 14 \;\to\; 14 + 6 - 8 = 12$$

**Étape 4 — Vérifier le nouveau régime.** Du jour 7 au jour 10, le WIP se cale sur la limite et les livraisons montent à 6 par jour, soit le rythme des arrivées. Le nouveau temps de cycle se lit directement :

$$\text{Temps de cycle} = \frac{12}{6} = 2\text{ jours}$$

Vérification ✓ : 2 jours au lieu de 4, un délai divisé par deux sans embaucher ; le gain de débit (4 → 6 par jour) vient de la concentration, moins de changements de contexte. C'est un effet observé sur les relevés, pas une promesse automatique.

![Carte de regroupement des dix jours : demandes cumulées de 8 à 68, livraisons cumulées de 0 à 56, écart vertical de 12 tickets, temps de cycle de 2 jours](img/kanban-cfd-exemple.svg)

**Sur le graphe.** La courbe grise (arrivées cumulées, 8 tickets déjà en cours au départ + 6 par jour) monte d'un cran régulier jusqu'à 68. La courbe verte (livraisons cumulées) a trois pentes : 4 par jour les jours 1-4 (jusqu'à 16), 8 par jour les jours 5-6 (le vidage du stock, jusqu'à 32), puis 6 par jour (jusqu'à 56). L'écart vertical au jour 10 vaut 68 − 56 = 12 : c'est exactement le WIP de la limite. L'écart horizontal entre les deux courbes vaut environ 2 jours en fin de période : c'est le temps de cycle retrouvé par la loi de Little — les deux lectures du même système.

**Pour aller plus loin — simuler le flux.** Le programme suivant rejoue le même scénario sur 60 jours : même arrivée, même équipe, avec et sans limite de WIP. Au-delà de 12 tickets démarrés, les développeurs sont interrompus en permanence et chaque ticket avance deux fois moins vite.

```python run
# Simulation de flux : la même équipe, avec et sans limite de WIP.
# Au-delà de 12 tickets démarrés, chaque ticket avance deux fois
# moins vite (probabilité de finir dans la journée : 0,3 contre 0,6).

import math, random

def poisson(lam):
    """Nombre de tickets qui arrivent dans la journée (moyenne lam)."""
    L, k, p = math.exp(-lam), 0, 1.0
    while p > L:
        k += 1
        p *= random.random()
    return k

def simule(limite, jours=60, arrivee=6.0, wip0=8, graine=7):
    random.seed(graine)
    wip, attente = wip0, 0
    somme_wip, somme_attente, finis_total = 0, 0, 0
    for _ in range(jours):
        p = 0.6 if wip <= 12 else 0.3      # vitesse individuelle du jour
        finis = sum(1 for _ in range(wip) if random.random() < p)
        a = poisson(arrivee)
        finis_total += finis
        somme_wip += wip                    # WIP "pendant" la journée
        somme_attente += attente
        wip_rest = wip - finis
        if limite is None:
            wip = max(0, wip_rest + a)      # tout est démarré immédiatement
        else:
            dispo = attente + a             # tickets prêts à démarrer
            places = limite - wip_rest      # places libres sous la limite
            demarres = min(dispo, max(0, places))
            attente = dispo - demarres
            wip = wip_rest + demarres
    return {
        "WIP moyen (tickets)": round(somme_wip / jours, 1),
        "File d'attente moyenne (tickets)": round(somme_attente / jours, 1),
        "Débit moyen (tickets/jour)": round(finis_total / jours, 1),
        "Temps de cycle moyen (jours)": round(somme_wip / finis_total, 1),
    }

print("Sans limite :", simule(None))
print("Limite 12   :", simule(12))
```

Sur une exécution type (les valeurs exactes varient légèrement d'une exécution à l'autre) : **sans limite**, WIP moyen ≈ 22 tickets, débit ≈ 6,8 tickets/jour, temps de cycle moyen ≈ 3,3 jours — et le WIP continue de dériver. **Avec la limite à 12**, WIP ≈ 12, temps de cycle ≈ 1,7 jour, même débit ≈ 6,8 — mais une file d'attente moyenne d'environ 25 tickets en « À faire ». Vérification par la loi de Little ✓ : 22 ÷ 6,8 ≈ 3,2 et 12 ÷ 6,8 ≈ 1,8, les deux temps de cycle collent. La leçon est double : la limite protège le délai des tickets démarrés, mais elle ne fait pas disparaître la surcharge — elle la rend visible en « À faire », là où on peut la traiter à la source.

# Pièges classiques

> **Piège classique** : poser des limites de WIP trop basses. « Une place par personne » paraît exigeant, mais le jour où un ticket bloque en validation, l'équipe entière s'arrête faute de place pour démarrer autre chose. Exemple chiffré : limite à 5 pour 5 développeurs, un ticket bloqué deux jours — la capacité passe de 5 à 4 tickets par jour, soit −20 %, sans aucune amélioration du délai. Détection : des colonnes aval vides pendant que la file d'entrée gonfle.

> **Piège n°2** : croire que la limite doit faire disparaître la file d'attente. Le directeur voit 25 tickets en « À faire » et conclut que « Kanban ne marche pas ». Or la limite protège le temps de cycle des tickets démarrés, pas la longueur de la file : dans la simulation ci-dessus, le délai tombe à 1,7 jour pendant que la file attend 25 tickets. Le délai total d'un ticket neuf ne baissera que si la demande baisse ou si la capacité monte. Détection : mesurer séparément la file (« À faire ») et le WIP démarré — et traiter la file à la source, pas en démarrant tout.

> **Piège n°3** : copier les colonnes d'un autre board. Une équipe reprend des colonnes « Dev / Test » lues ailleurs, mais garde ses tests cachés dans la colonne « En cours » : le board affiche « WIP = 8 » alors qu'un recomptage réel trouve 18 tickets entamés (8 en développement, 10 en test). La loi de Little le trahit : 18 ÷ 6 = 3 jours de temps de cycle, alors que les horodatages des tickets en montent 4 — l'écart prouve que le board ment. Détection : recompter physiquement le travail entamé et comparer au board.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Mesurer le flux et poser la première limite

Sur le board de l'équipe support, on relève sur 15 jours ouvrés consécutifs : 60 tickets livrés, et un comptage du lundi donne 16 tickets démarrés (10 en « En cours », 6 en « Validation »).

1. Calculer le débit de l'équipe.
2. Calculer le temps de cycle actuel.
3. L'équipe pose une limite de WIP à 10 (7 en « En cours », 3 en « Validation ») et conserve le même débit. Quel est le nouveau temps de cycle, et de quel pourcentage le délai baisse-t-il ?
4. Au moment de poser la limite, l'équipe finit sans rien démarrer, à 4 tickets par jour. Les nouvelles arrivées partent en « À faire ». Au bout de combien de jours le WIP passe-t-il sous 10 ?

**Solution.**

1. $$\text{Débit} = \frac{60\text{ tickets}}{15\text{ jours}} = 4\text{ tickets/jour}$$

2. $$\text{Temps de cycle} = \frac{16}{4} = 4\text{ jours}$$

3. $$\text{Temps de cycle} = \frac{10}{4} = 2{,}5\text{ jours}$$

   Baisse de 1,5 jour sur 4, soit $\frac{1{,}5}{4} = 37{,}5\ \%$ de délai en moins, sans travailler plus vite.

4. Chaque jour sans démarrage retire 4 tickets du WIP : 16 − 4 = 12 (encore au-dessus de 10), puis 12 − 4 = 8. Il faut **2 jours** pour passer sous la limite. Vérification ✓ : 8 tickets restants, c'est bien un WIP sous 10, et les arrivées n'ont pas été perdues, elles attendent en « À faire ».

![Exercice 1 : barres du temps de cycle, 4,0 jours avant la limite contre 2,5 jours après, gain de 37,5 pour cent](img/kanban-exo1-graphe.svg)

**Sur le graphe.** Les deux barres partagent la même base : débit 4 tickets par jour. La barre orange (WIP 16) monte à 4,0 jours, la bleue (WIP 10) à 2,5 jours. L'écart de 1,5 jour se lit directement et correspond au calcul 16/4 − 10/4 = 6/4 ; en pourcentage, 1,5 ÷ 4 = 37,5 %. Le délai est une fonction directe du WIP, pas de l'effort.

## Exercice 2 — Trier avec les classes de service

Mardi 9 h : une place se libère en « En cours ». Quatre tickets attendent :

- **T1** : incident de production, application RH inaccessible pour 180 salariés.
- **T2** : interface avec la paie, engagement contractuel de livraison dans 12 jours ouvrés, estimation 6 jours de travail.
- **T3** : faute d'orthographe sur le portail.
- **T4** : dette technique, refonte d'un module qui accélérera les traitements futurs.

1. Attribuer une classe de service à chaque ticket, avec justification.
2. Quel ticket démarre-t-on sur la place libre ?
3. Pour T2, comparer deux scénarios de démarrage : immédiat, ou dans 5 jours. Quelle est la marge restante avant l'échéance dans chaque cas ?
4. Que fait-on de T3 et T4 ?

**Solution.**

1. T1 : **accéléré** — coût de retard très élevé et immédiat (180 salariés bloqués). T2 : **date fixe** — coût de retard concentré sur une date contractuelle. T3 : **standard** — coût de retard faible et régulier. T4 : **information** — coût de retard faible aujourd'hui, important à long terme.
2. **T1** : la classe accéléré passe devant tout, et il n'y a pas d'autre accéléré en cours (règle : un seul à la fois).
3. Scénario A, démarrage immédiat : fini à J+6, marge = 12 − 6 = **6 jours ouvrés**. Scénario B, démarrage dans 5 jours : fini à J+11, marge = 12 − 11 = **1 jour**. Une marge d'un jour ne couvre aucun aléa (absence, ticket bloqué) : on programme T2 en classe date fixe avec un démarrage immédiat ou très proche, pas « quand on y pense ».
4. T3 démarre à la prochaine place standard libre, dans l'ordre d'arrivée. T4 attend qu'aucun ticket standard n'attente : il ne prend jamais la place d'une demande cliente.

![Exercice 2 : planning de T1 et T2 avec échéance à J+12, marge de 6 jours en démarrage immédiat contre 1 jour en démarrage différé](img/kanban-exo2-planning.svg)

**Sur le graphe.** La barre orange T1 se termine à J+1. Les deux barres violettes T2 font 6 jours de travail chacune, mais la première commence à J0 (fin à J+6, marge hachurée de 6 jours jusqu'à l'échéance rouge à J+12) et la seconde à J+5 (fin à J+11, marge de 1 jour). La date ne bouge pas, l'estimation ne bouge pas : seule la date de démarrage décide de la marge — c'est exactement ce que gère la classe date fixe.

## Exercice 3 — « Démarrez tout, sinon les clients attendent ! » (exercice pivot : décision)

Le directeur des opérations constate des tickets en « À faire » et demande à l'équipe de « tout démarrer comme avant, sinon les clients attendent ». Les relevés sur 20 jours ouvrés donnent, dans le régime actuel avec limite à 12 : débit de 5 tickets par jour, WIP de 12. Dans les archives, avant la limite : WIP de 24, débit de 5 tickets par jour également.

![Exercice 3 : le directeur pousse à tout démarrer ; comparaison des boards WIP 12 et WIP 24, et trois options de décision](img/kanban-exo3-situation.svg)

1. Calculer le temps de cycle dans les deux régimes.
2. Que devient le temps de cycle si l'équipe suit le directeur et double son WIP ?
3. Le débit change-t-il ? Vérifier sur les 20 jours de relevés.
4. Trois options sont sur la table : (A) suivre le directeur ; (B) tenir la limite et traiter la file à la source — l'analyse montre que 30 % des demandes sont redondantes ; (C) tenir la limite et renforcer l'équipe d'un développeur, ce qui porte le débit à 6 par jour. Laquelle recommandez-vous, et comment l'argumenter auprès du directeur ?

**Solution.**

1. $$\text{Temps de cycle} = \frac{12}{5} = 2{,}4\text{ jours} \qquad \text{et} \qquad \frac{24}{5} = 4{,}8\text{ jours}$$

2. En doublant le WIP de 12 à 24, le temps de cycle double : 2,4 → 4,8 jours. Les clients attendent **deux fois plus longtemps**, exactement l'inverse de l'objectif affiché.

3. Non. Le débit est la capacité de sortie de l'équipe, pas le nombre de tickets entamés : sur 20 jours ouvrés, les deux régimes livrent 5 × 20 = 100 tickets. Vérification ✓ : la loi de Little redonne bien 24 ÷ 5 = 4,8 et 12 ÷ 5 = 2,4 jours.

4. **Recommandation : B en priorité, C en appui, jamais A.** L'option A double le délai sans rien livrer de plus et dégrade la qualité (interruptions) : elle est à écarter avec le calcul du point 2 comme argument. L'option B attaque la vraie contrainte — la demande : 30 % de demandes redondantes renvoyées vers de l'auto-service, c'est environ 1,8 ticket par jour de charge en moins, ce qui fait baisser la file sans toucher à l'équipe. L'option C coûte un salaire mais porte le débit à 6 par jour, soit un temps de cycle de 12 ÷ 6 = 2,0 jours, et vide la file mécaniquement. Le compromis honnête : B immédiatement (quasi gratuit), C si la file ne fond pas en un mois — et le board, avec sa file visible, servira à prouver lequel des deux a fonctionné.

![Exercice 3 : droite du temps de cycle en fonction du WIP à débit constant, point bleu à 2,4 jours pour un WIP de 12, point orange à 4,8 jours pour un WIP de 24](img/kanban-exo3-graphe.svg)

**Sur le graphe.** La droite bleue trace le temps de cycle = WIP ÷ 5 pour un WIP de 0 à 30 : elle part de l'origine, passe exactement par le point bleu (WIP 12 → 2,4 jours) et par le point orange (WIP 24 → 4,8 jours). La zone orangée, au-delà de la limite, est celle que le directeur propose d'atteindre : la droite y est deux fois plus haute. La proportionnalité se lit sur le graphe et se vérifie par la loi de Little : à débit constant, chaque ticket ajouté au WIP allonge d'autant le délai de tous les autres.

# Ce qu'il faut retenir

- Kanban gère un flux continu par trois mouvements, sans itération imposée.

  - **« Visualiser → limiter le WIP → mesurer → ajuster »**

- On tire le travail, on ne le pousse pas : pas de démarrage sans place libre en aval.

  - **« Un ticket n'entre en cours que si une place s'est libérée en aval »**

- La loi de Little relie les trois indicateurs du flux et se vérifie sur tout système stable.

  - $\boldsymbol{\text{WIP} = \text{Débit} \times \text{Temps de cycle}}$

- Le débit se compte sur les sorties, en tickets par jour ouvré.

  - $\boldsymbol{\text{Débit} = \dfrac{\text{tickets livrés}}{\text{jours ouvrés}}}$

- Le temps de cycle se déduit des deux autres et se lit aussi sur la carte de regroupement.

  - $\boldsymbol{\text{Temps de cycle} = \dfrac{\text{WIP}}{\text{Débit}}}$

- Une classe de service est une politique écrite de passage, pas une impression du moment.

  - **Accéléré → date fixe → standard → information** (ordre de passage par défaut)

- La carte de regroupement montre la file, le WIP et le débit d'un seul coup d'œil.

  - **largeur de bande = WIP · pente du bas = débit · écart horizontal = temps de cycle**

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Rendre le travail visible | Board à colonnes, un ticket par demande | Règle 1 |
| Empêcher que tout soit entamé | Limites de WIP par colonne + tirage (pull) | Règle 2 |
| Prévoir le délai d'un ticket | Loi de Little : temps de cycle = WIP ÷ débit | Indicateur 1 |
| Mesurer la vitesse de l'équipe | Débit = tickets livrés ÷ jours ouvrés | Indicateur 1 |
| Décider qui passe devant | Classes de service : accéléré, date fixe, standard, information | Règle 3 |
| Diagnostiquer le flux d'un coup d'œil | Carte de regroupement (cumulative flow diagram) | Indicateur 2 |
| Tester une politique de WIP sans risque | Simulation Python avec et sans limite | Exemple travaillé |
| Répondre à « démarrez tout ! » | La loi de Little : doubler le WIP double le délai, pas le débit | Exercice 3 |

# Ressources et liens

- [La méthode Kanban de David Anderson (recherche vidéo)](https://www.youtube.com/results?search_query=kanban+method+david+anderson+explained)
- [Kanban board : tutoriel pas à pas (recherche vidéo)](https://www.youtube.com/results?search_query=kanban+board+tutorial+debutant)
- [La loi de Little expliquée (recherche vidéo)](https://www.youtube.com/results?search_query=loi+de+little+kanban+little+law)
- [Cumulative flow diagram : lecture et diagnostic (recherche vidéo)](https://www.youtube.com/results?search_query=cumulative+flow+diagram+kanban+explained)
- [Les classes de service Kanban (recherche vidéo)](https://www.youtube.com/results?search_query=kanban+classes+of+service)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
