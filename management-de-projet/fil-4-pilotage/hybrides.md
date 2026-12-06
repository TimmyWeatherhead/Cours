---
titre: Approches hybrides : le prédictif pour le cadre, l'agile pour le contenu
niveau: avance
classe: BAC+3
tags: [transversal, hybride, gouvernance]
ordre: 5
resume: L'hybride structuré qui couvre la majorité des grandes organisations — cadre prédictif (jalons, budget EVM, contrats) et exécution agile (sprints, backlog) — appliqué à un produit connecté de 14 mois, avec la jonction chiffrée entre release map et vélocité, et la gouvernance double.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Référentiel : PMI Pulse of the Profession (l'hybride gagne) + State of Agile** · **Vient de** : [EVM — valeur acquise](evm.md), [Portefeuille de projets](portefeuille.md), [Scrum](../fil-2-agilite/scrum.md), [PRINCE2](../fil-1-predictif/prince2.md) · **Sert à** : c'est le dernier maillon du fil — au-delà, la pratique du terrain

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 17 juin 2021), 2e et 3e années au BO spécial n° 4 du 26 mai 2022 · ressources R5.08 et R6.05 « Organisation et pilotage industriel » et, dans le parcours Management de process industriel, R5.MPI.13 « Management » ; référentiels du métier : PMBOK Guide 8e édition (PMI, 2025) et Guide Scrum (2020)

# Ce que la méthode représente

## Le problème que l'hybride résout

Le groupe Valram lance un distributeur automatique intelligent, fait de deux mondes :

- **Le matériel** (monnayeur, froid, écran) se conçoit au [cycle en V](../fil-1-predictif/cycle-en-v.md), avec des revues de passage à la façon du [Stage-Gate](../fil-1-predictif/stage-gate.md). On ne « sprinte » pas un moule d'injection : les outillages sont longs et les certifications obligatoires.
- **Le logiciel** embarqué et en ligne tourne en [Scrum](../fil-2-agilite/scrum.md). Il évolue avec les retours des testeurs : on ne fige pas en mars ses exigences de janvier prochain.

Aucune méthode pure ne tient. L'hybride n'est pas un compromis mou : c'est une **répartition du risque**. Le prédictif gère ce qui coûte cher à changer ; l'agile gère ce qui est bon marché à changer.

Les enquêtes du PMI (*Pulse of the Profession*) et le *State of Agile* le confirment : la plupart des équipes « agiles » travaillent dans un cadre prédictif global (budget annuel, jalons contractuels). La question n'est donc pas « prédictif ou agile ? », mais « **qui gère quoi** » (dessin 1).

```mermaid
flowchart TB
    C["Cadrage prédictif<br/>2 mois : exigences, budget,<br/>jalons, contrats"] --> E["Exécution agile<br/>12 sprints de 4 semaines<br/>backlog re-priorisé"]
    E --> I["Industrialisation prédictive<br/>2 mois : recette formelle,<br/>certification, déploiement"]
    C --> M["Comité de pilotage<br/>budget EVM et jalons"]
    E --> R["Sprint reviews<br/>contenu du prochain lot"]
    M --> F["Fin de projet<br/>production"]
    R --> F
```

::: facile
Un produit a une partie matérielle et une partie logicielle.
La partie matérielle demande un plan fixe.
La partie logicielle change souvent.
On mélange 2 méthodes : c'est une méthode **hybride**.
:::

## Le pattern Water-Scrum-Fall : dominant, et dangereux sans garde-fou

Le schéma ci-dessus porte un nom dans la littérature : **Water-Scrum-Fall**, deux bassins prédictifs (cadrage, industrialisation) autour d'un fleuve agile. Il domine, et il est souvent caricaturé : un cadrage qui fige 100 % du backlog en janvier, puis douze sprints qui livrent en juin un plan dépassé.

La différence entre l'hybride structuré et la caricature tient en une mesure : la **re-négociation du contenu**. Dans l'hybride tenu, chaque release map re-priorise une part du backlog ; dans la caricature, moins de 5 % des points changent après le cadrage (dessin 2).

> **À retenir** : l'hybride sépare ce qui coûte cher à changer (cadre : jalons, budget, contrats — prédictif) de ce qui coûte peu (contenu : backlog, priorités — agile), et la jonction entre les deux est chiffrée, pas déclarative.

![Le pattern Water-Scrum-Fall du projet Valram : cadrage prédictif de 2 mois, 12 sprints agiles de 4 semaines, mise en service prédictive de 2 mois, avec la garde-fou de la re-négociation d'au moins 20 % du backlog à chaque release](img/hybrides-wsf.svg)

::: facile
Au début, on prépare avec un plan fixe.
Au milieu, l'équipe travaille en sprints.
À la fin, on industrialise avec un plan fixe.
Sans règles claires, ce mélange crée des problèmes.
:::

## La gouvernance double : deux tables, deux décisions

Deux instances cohabitent, avec des périmètres étanches.

- **Le comité de pilotage** (mensuel) décide du cadre : budget, jalons, risques, dérogations. C'est la gouvernance de [PRINCE2](../fil-1-predictif/prince2.md), avec ses tolérances.
- **Les revues de sprint** (toutes les 4 semaines) décident du contenu : que met-on dans le prochain lot de sprints ?

Un acteur peut siéger aux deux, comme le sponsor, mais une décision ne se prend qu'à une seule table. Le comité ne re-trie pas le backlog ; les revues ne renégocient pas le budget (dessin 3).

![La gouvernance double de Valram : comité de pilotage mensuel pour budget, jalons et dérogations ; sprint review toutes les 4 semaines pour le backlog et les priorités ; rien ne traverse la frontière sans être traduit, seul le sponsor siège aux deux étages](img/hybrides-gouvernance.svg)

::: facile
Le **comité de pilotage** décide du budget et des dates.
L'équipe produit décide du contenu.
Chaque groupe garde ses propres décisions.
:::

## La jonction chiffrée : la release map

C'est le cœur technique de l'hybride. Le cadre prédictif impose des **dates** de livraison : R1 prototype au jalon 2, R2 industrialisation au jalon 3, R3 lancement au jalon 4. L'équipe agile, elle, ne sait prévoir que des **points**. La release map traduit les uns en l'autre :

$$\text{Points livrables} = V \times N_{\text{sprints}}$$

où $V$ est la vélocité moyenne et $N_{\text{sprints}}$ le nombre de sprints jusqu'à la date imposée.

Si le backlog restant dépasse les points livrables, la conversation n'est pas « l'agile a encore pris du retard ». C'est une décision de cadre, avec les trois leviers du [chemin critique](../fil-1-predictif/waterfall-chemin-critique.md), appliqués au flux : ajouter une équipe, décaler un jalon, ou sortir des points du périmètre.

::: facile
Le plan fixe donne des dates de livraison.
L'équipe connaît sa vitesse de travail.
On calcule ce qu'on peut livrer à chaque date.
Si c'est trop, on retire du contenu.
:::

# Les règles et les indicateurs

## Les indicateurs communs : trois échelles, une seule monnaie

L'hybride tient si les deux mondes lisent les mêmes chiffres à des échelles différentes :

| Échelle | Indicateur | Cadence | Source |
|---|---|---|---|
| Équipe agile | Vélocité, débit | Par sprint | [Scrum](../fil-2-agilite/scrum.md), [Kanban](../fil-2-agilite/kanban.md) |
| Projet | CPI, SPI (EVM consolidé) | Mensuelle (pointage) | [EVM](evm.md) |
| Portefeuille | CPI/SPI pondérés par budget | Trimestrielle | [Portefeuille](portefeuille.md) |

La consolidation est linéaire : le CPI du projet agrège l'EV et l'AC de **tous** les lots, agiles compris.

Un lot logiciel de 480 jours-homme acquiert sa valeur au DoD de chaque sprint, pas au « pourcentage déclaré » du chef de projet. C'est ce que l'hybride apporte à l'EVM : une valeur acquise **vérifiable**, parce que « fini » a une définition binaire (le DoD, *Definition of Done*).

**Ce que cela représente.**

- **Données.** La vélocité $V$ par sprint et la valeur acquise en jours-homme.
- **Méthode.** La vélocité prévoit à courte vue (2 à 6 sprints), l'EVM à longue vue (le projet entier) ; on convertit les points livrés en valeur acquise : $\text{EV} = \frac{\text{points}}{40} \times 16 \times 8$ j-h ici.
- **Résultat.** Les deux mesures se recollent à chaque release map : $\text{EV}_{\text{soft}} = 896$ j-h au sprint 7 (exemple travaillé).
- **Interprétation.** Un seul tableau de bord sert les deux tables, sans double comptage (dessin 4).

## La re-négociation de contenu : la règle des 20 %

À chaque release map, le product owner et le sponsor re-priorisent le backlog restant. La règle pratique de l'atelier : **au moins 20 % des points restants changent de rang à chaque release**.

Ce n'est pas du désordre, c'est le prix de l'agilité. Si rien ne change en six mois, soit le cadrage initial était parfait, ce qui est rarissime, soit la re-négociation est muselée.

## Le double cadrage du planning : qui écrit quoi

Le planning prédictif contient les jalons, les lots et leurs tolérances (lignes « gros grain ») ; le tableau agile contient les user stories (lignes « grain fin »).

Le raccord est la release map : chaque jalon coïncide avec une release, chaque release avec un nombre de sprints, chaque sprint avec une capacité en points. Le planning prédictif ne contient **jamais** de user story : si une story apparaît dans le Gantt du comité, le double reporting a déjà commencé.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Release map | Calendrier des releases aligné aux jalons | R1 s4, R2 s8, R3 s12 |
| $V$ | Vélocité moyenne, points par sprint | 40 points |
| Re-priorisation | Points re-triés à chaque release | ≥ 20 % des points restants |
| CPI consolidé | EV / AC de tous les lots | 0,92 |
| DoD | Definition of Done, critère binaire de fini | Testé + revu + intégré |
| Lot prédictif / agile | Périmètre piloté en phases / en flux | Hardware / logiciel |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["EVM<br/>mesurer la valeur"] --> H["Approches hybrides<br/>répartir le risque"]
    P["Portefeuille<br/>choisir et financer"] --> H
    H --> K["OKR<br/>relier à la stratégie"]
```

L'hybride est le point de rencontre de trois cours.

- **De l'[EVM](evm.md)**, il reprend la mesure : la valeur acquise des lots agiles devient pointable, parce que le DoD est binaire.
- **Du [portefeuille](portefeuille.md)**, il reprend l'arbitrage : choisir le mode de pilotage de chaque lot, c'est répéter dans le projet la décision du comité d'investissement.
- **De [Scrum](../fil-2-agilite/scrum.md) et de [PRINCE2](../fil-1-predictif/prince2.md)**, il montre que les deux familles ne sont pas rivales mais composables : le cadre de l'une protège le contenu de l'autre.

Le maillon suivant, les [OKR](okr.md), monte d'un étage : l'organisation n'y pilote plus des projets, mais sa stratégie. Les revues hebdomadaires et les scorings mensuels des OKR reprendront les cadences posées ici.

# Exemple travaillé

Le projet Valram : 14 mois, budget 2 400 k€, 12 sprints logiciels. L'équipe embarqué + cloud fait 8 personnes ; le hardware suit les gates. Au sprint 7, le pointage mensuel tombe.

**Étape 1 — Consolider la valeur acquise.** Les 7 sprints écoulés ont livré 280 points au DoD, 40 par sprint. Un sprint de 40 points vaut 16 jours de travail pour chacune des 8 personnes : $\text{EV}_{\text{soft}} = 280 / 40 \times 16 \times 8 = 896$ j-h.

Le matériel, piloté en prédictif, pointe 610 j-h acquis sur 680 prévus, pour 700 j-h dépensés. On consolide :

$$EV = 896 + 610 = 1\,506 \text{ j-h} \qquad AC = 896 + 700 = 1\,596 \text{ j-h}$$

$$CPI = \frac{1\,506}{1\,596} = 0{,}94$$

Le surcoût vient du matériel : $700 / 610 \approx 1{,}15$ j-h dépensé par j-h acquis. Le lot logiciel, lui, consomme sa capacité exacte (40 points par sprint, ni plus ni moins) : c'est la marque d'une mesure au DoD, pas d'une estimation.

**Étape 2 — Prévoir la fin par la vélocité.** Backlog restant : 210 points ; vélocité moyenne sur 7 sprints : 40 points, écart type 5. Sprints nécessaires :

$$N = \frac{210}{40} = 5{,}25 \to 6 \text{ sprints}$$

Mais 6 sprints après le sprint 7 mènent au sprint 13 : **un sprint de trop**, car la release map impose la R3 au sprint 12. L'écart vaut $210 - 5 \times 40 = 10$ points, soit un quart de sprint (dessin 4).

**Étape 3 — Trancher à la bonne table.** À la revue du sprint 7, le product owner re-priorise le backlog : 34 points « agréables à avoir » passent après le lancement, et 24 points sont réévalués à la baisse après une refactorisation.

Le backlog restant tombe à $210 - 34 - 24 = 152$ points, soit $152 / 40 = 3{,}8$ sprints : la R3 du sprint 12 tient avec 1,2 sprint de marge sur les 5 disponibles. La règle des 20 % est respectée : 58 points re-triés sur 210, soit environ 28 %.

**Étape 4 — Mettre à jour l'EVM avec la décision.** La sortie des 34 points retire $34 / 40 \times 16 \times 8 \approx 109$ j-h du BAC.

Le comité de pilotage, lui, ne touche ni aux jalons ni au budget : le CPI de 0,94 reste dans la tolérance de ±10 % fixée au cadrage. Deux tables, deux décisions, aucun conflit (dessin 3).

Prévision de fin par simulation de vélocité :

```python run
import random
random.seed(42)

remaining, V, sigma = 210, 40, 5      # backlog au sprint 7, vélocité moyenne, écart type
available_sprints = 5                    # sprints 8 à 12 avant la release imposée


def on_time():
    deliverable = 0
    for s in range(available_sprints):
        deliverable += max(0, random.gauss(V, sigma))
        if deliverable >= remaining:
            return True
    return False


trials = 5000
ok = sum(on_time() for _ in range(trials))
print(f"Points nécessaires : {remaining} ; capacité prévue : {V * available_sprints} points")
print(f"P(tenir la release du sprint 12) = {100 * ok / trials:.0f} %")
print(f"Sans re-négociation, sprints nécessaires : {remaining / V:.2f} → sprint {7 + remaining / V:.1f}")
```

Le programme affiche une probabilité d'environ 19 % de tenir la release avant la re-négociation : moins d'une chance sur cinq, ce n'est pas un plan. Il faut 5,25 sprints au lieu des 5 disponibles.

Après la re-négociation (152 points restants), la même simulation donne pratiquement 100 %. La décision de contenu vaut plus que tous les plans de charge : c'est l'argument chiffré à porter au comité pour éviter le décret « l'équipe fera des heures ».

**Sur le graphe.**

- **Droite grise.** La capacité cumulée, 40 points par sprint à partir du sprint 7.
- **Backlog initial.** La droite atteint la ligne bleue des 210 points au sprint $7 + 210/40 = 12{,}25$ : hors fenêtre.
- **Backlog renégocié.** Elle atteint la ligne verte des 152 points au sprint $7 + 152/40 = 10{,}8$.
- **Interprétation.** La R3 tient avec 1,2 sprint d'avance : la décision de contenu a fait passer la release du mauvais côté au bon côté de la date.

![Graphe exact : points de backlog restants contre capacité cumulée des sprints 8 à 12 ; la droite de capacité croise le backlog initial de 210 points au sprint 12,3, hors release imposée, et le backlog re-négocié de 152 points dès le sprint 10,8, avec la zone de confiance à plus ou moins un écart type de vélocité](img/hybrides-prevision.svg)

# Pièges classiques

> **Piège classique** : le Water-Scrum-Fall de nom. Le cadrage fige le backlog à 100 %, douze sprints l'exécutent sans re-négociation, et la revue finale découvre ce que le marché a changé depuis janvier.
>
> Contre-exemple chiffré : un concurrent re-priorise 3 % des points à la R2 ; à la fin, 180 de ses 210 points sont devenus sans objet.
>
> Moyen de détection : mesurer la part des points re-triés à chaque release map ; sous 5 %, l'agile est décoratif.

> **Piège n°2** : le double reporting. L'équipe agile tient son tableau **et** remplit un Gantt détaillé pour le comité : deux sources de vérité, qui divergent dès le premier sprint difficile.
>
> Le pourcentage « déclaré » finit par remplacer les points : 280 points livrés sur 490, soit 57 % du lot, contre « 85 % d'avancement » déclaré le même jour.
>
> Moyen de détection : recalculer l'avancement déclaré depuis les points au DoD ; un écart de plus de 5 points de pourcentage signe le double livre.

> **Piège n°3** : l'agile en vase clos. L'équipe Scrum ignore le budget consolidé : personne ne lui dit que le CPI global est à 0,94 parce que le matériel surconsomme.
>
> À la fin, l'organisation découvre un dépassement que chaque acteur jugeait « pas de son ressort » : 1 596 j-h dépensés pour 1 506 acquis, soit 90 j-h invisibles si l'on ne lit que les sprints.
>
> Moyen de détection : le CPI consolidé est-il présenté à la revue de sprint, même en une diapositive ? Sinon, les deux mondes ne communiquent pas.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Prévoir la fin d'un lot agile dans un cadre prédictif

L'équipe Aster a un backlog restant de 168 points, une vélocité moyenne de 42 points par sprint (écart type 6) et doit livrer la release imposée dans 4 sprints. La tient-elle ? Sinon, combien de points faut-il sortir du périmètre pour une probabilité d'au moins 95 % ?

1. Calculer la capacité prévue et la comparer au restant.
2. Calculer le nombre de sprints nécessaires.
3. Déterminer la réduction de périmètre cible.

**Solution.**

1. Capacité : $42 \times 4 = 168$ points, exactement égale au restant. La dispersion est symétrique autour de la moyenne : la probabilité de tenir vaut 50 %.

2. $N = 168 / 42 = 4{,}0$ sprints au rythme moyen. Mais la variabilité ($\sigma = 6$) fait qu'un seul sprint lent, à 36 points, suffit à casser la release.

3. Sur 4 sprints, les écarts se compensent en partie, comme les variances du PERT : l'écart type de la capacité cumulée vaut $6 \times \sqrt{4} = 12$ points. Pour 95 %, la capacité doit dépasser le restant d'une marge de $1{,}645 \times 12 \approx 20$ points.

La cible est donc $168 - 20 = 148$ points : il faut sortir au moins 20 points du périmètre. La règle prudente « un écart type par sprint » ($4 \times 6 = 24$ points, cible 144) donne environ 98 %.

::: demonstration

**Données.** Vélocité de moyenne $V = 42$ et d'écart type $\sigma = 6$ par sprint, $n = 4$ sprints supposés indépendants, restant $B = 168$.

**On cherche.** Le restant maximal $B'$ tel que $P(C \geq B') \geq 0{,}95$, où $C$ est la capacité cumulée.

**Raisonnement.** Démonstration directe : on calcule la moyenne et l'écart type de $C$, puis on utilise le quantile de la loi normale (approximation justifiée par la somme de plusieurs sprints).

La moyenne d'une somme est la somme des moyennes :

$$E(C) = n \times V = 4 \times 42 = 168$$

Pour des sprints indépendants, les variances s'ajoutent :

$$\sigma_C^2 = n \times \sigma^2 = 4 \times 36 = 144$$

On en tire l'écart type de la capacité cumulée :

$$\sigma_C = \sqrt{144} = 12$$

La condition $P(C \geq B') \geq 0{,}95$ s'écrit avec le quantile à 5 % de la loi normale centrée réduite :

$$B' \leq E(C) - 1{,}645 \times \sigma_C$$

On remplace par les valeurs :

$$B' \leq 168 - 1{,}645 \times 12 \approx 148{,}3$$

**Conclusion.** Il faut ramener le restant à 148 points au plus, donc sortir au moins 20 points du périmètre.

:::

```python run
from math import sqrt
from statistics import NormalDist

velocity, sigma, sprints, backlog = 42, 6, 4, 168
mean = velocity * sprints
spread = sigma * sqrt(sprints)
law = NormalDist(mean, spread)
print(f"capacité moyenne = {mean} points ; écart type cumulé = {spread:.0f} points")
print(f"P(tenir avec {backlog} points) = {1 - law.cdf(backlog):.2f}")
target = mean - NormalDist().inv_cdf(0.95) * spread
print(f"restant maximal pour 95 % = {target:.1f} points")
for cut in (148, 144):
    print(f"P(tenir avec {cut} points) = {1 - law.cdf(cut):.3f}")
```

![Exercice 1 : capacité cumulée de 4 sprints à 42 points égale au backlog de 168 points, probabilité 50 pour cent, la cible à 148 points pour 95 pour cent et la cible prudente à 144 points pour 98 pour cent](img/hybrides-ex1-prevision.svg)

**Sur le graphe.**

- **Cloche.** C'est la loi de la capacité cumulée sur 4 sprints, centrée sur 168, d'écart type 12.
- **Backlog de 168.** Il coupe la cloche en son milieu : une chance sur deux.
- **Cibles.** Sous 148, il ne reste que 5 % de la courbe : $(168 - 148)/12 \approx 1{,}67$ écart type. Sous 144, environ 2 % : $(168 - 144)/12 = 2$ écarts types.
- **Interprétation.** Retirer 20 points du périmètre achète 45 points de probabilité : c'est la décision de contenu qui sécurise la date.

## Exercice 2 — Choisir le mode de pilotage par lot

Le programme Valram+ comprend six lots. Pour chacun, dire prédictif ou agile, avec l'argument du risque dominant :

- (a) moule d'injection du capot, 90 k€ d'outillage ;
- (b) logiciel embarqué (firmware) du monnayeur, certification requise ;
- (c) application mobile d'accompagnement ;
- (d) cahier des charges réglementaire ;
- (e) connecteur de paiement avec la boutique en ligne ;
- (f) bascule du progiciel de gestion intégré (ERP) du service administratif.

1. Attribuer un mode par lot.
2. Justifier par les trois axes (incertitude, réglementaire, flux).
3. Dire qui décide de quoi pour chaque lot.

**Solution.**

1. Prédictif : a, d, f. Agile : c, e. Hybride au sens strict : b, avec un cadre prédictif pour la certification et un contenu en sprints.

2. Chaque lot se justifie par un axe :

- **(a)** coût de changement élevé (outillage physique), besoin spécifié : prédictif.
- **(d)** réglementaire lourd, traçabilité exigée : prédictif.
- **(f)** intégration au progiciel, dépendances contractuelles : prédictif.
- **(c)** besoins des utilisateurs incertains, itérations bon marché : agile.
- **(e)** interface d'un tiers, flux de tickets : agile, en Kanban.
- **(b)** la certification fige des exigences (prédictif), mais le code évolue (agile).

3. Le comité de pilotage décide du cadre de tous les lots (budgets, jalons). Les revues agiles décident du contenu des lots c et e, et du contenu logiciel de b (dessin 6).

::: demonstration

**Données.** Six lots ; trois axes de décision : incertitude du besoin, contrainte réglementaire, nature du flux.

**On cherche.** Le mode de pilotage de chaque lot.

**Raisonnement.** Raisonnement par disjonction de cas : on applique à chaque lot la même règle, prédictif si le coût de changement est élevé, agile s'il est faible, hybride si le lot réunit les deux.

Cas des lots à coût de changement élevé : (a) un outillage refait, (d) un dossier réglementaire repris, (f) une bascule de progiciel recommencée coûtent cher, donc ils sont pilotés en prédictif.

Cas des lots à coût de changement faible : (c) et (e) se modifient d'un sprint à l'autre pour un coût faible, donc ils sont pilotés en agile.

Cas du lot mixte : (b) réunit une exigence figée par la certification et un code qui évolue, donc il relève des deux modes.

**Conclusion.** Prédictif pour a, d, f ; agile pour c, e ; hybride pour b, qui a besoin des deux tables de décision.

:::

![Exercice 2 : les six lots du programme positionnés sur l'axe prédictif-agile selon les trois critères, outillage et réglementaire à gauche, mobile et connecteur à droite, firmware au centre avec double pilotage](img/hybrides-ex2-lots.svg)

**Sur le schéma.**

- **Axe.** Il se lit comme un curseur de risque de changement : plus un lot est à gauche, plus un changement tardif coûte cher.
- **Centre.** Le firmware porte les deux étiquettes : c'est le seul lot qui a besoin des deux tables de décision.
- **Interprétation.** Aucun lot n'est placé par goût personnel : chacun l'est par l'un des trois axes.

## Exercice 3 — Re-négocier la release map à mi-parcours (exercice pivot : décision)

Au sprint 8, le fournisseur du matériel annonce 12 semaines de retard sur l'électronique de production. La R3 est prévue au sprint 12, et l'application dépend du matériel pour les tests d'intégration finaux.

L'équipe logicielle a 3 sprints de travail non bloqué dans le backlog. Le service commercial demande de « tenir la date quand même ». Que décidez-vous ? (dessin 7)

1. Chiffrer l'impact du retard sur la chaîne des dépendances.
2. Évaluer les trois options : glisser la R3, remplir les sprints de travail non bloqué, décomposer la R3.
3. Décider selon la gouvernance double et annoncer le plan.

**Solution.**

1. Un retard de 12 semaines vaut 3 sprints de 4 semaines. Les tests d'intégration finaux attendent le matériel : si rien ne change, la R3 glisse de 3 sprints, au sprint $12 + 3 = 15$.

2. Les trois options se comparent ainsi :

- **Glisser la R3.** Honnête, mais cela coûte le lancement face à la concurrence.
- **Remplir.** Les 3 sprints non bloqués valent $3 \times 40 = 120$ points de capacité. On avance beaucoup, mais la dépendance d'intégration finale reste.
- **Décomposer.** La R3 devient R3a (application complète, testée sur matériel de développement, sprint 12) et R3b (qualification de production, sprint 15). La date commerciale porte sur R3a.

3. **Décision : décomposer.** Le contenu de R3a est fixé en revue de sprint, la table du contenu : les 120 points non bloqués y entrent, et la story « tests sur matériel de production » est explicitement hors de R3a.

Le comité de pilotage, la table du cadre, valide la nouvelle release map, l'annonce au client et le report de la qualification. Le service commercial tient la date de l'application ; le client apprend en toute transparence le report de la qualification, avec le plan de rattrapage.

::: demonstration

**Données.** Retard $r = 12$ semaines, sprints de $d = 4$ semaines, R3 au sprint 12, vélocité $V = 40$ points, 3 sprints de travail non bloqué.

**On cherche.** La nouvelle date de qualification et la capacité disponible pour R3a.

**Raisonnement.** Démonstration directe : on convertit le retard en sprints, puis on calcule la capacité des sprints non bloqués.

Le retard, exprimé en sprints, vaut :

$$\frac{r}{d} = \frac{12}{4} = 3$$

La qualification, qui dépend du matériel, glisse donc de 3 sprints :

$$12 + 3 = 15$$

Les sprints non bloqués apportent une capacité de :

$$3 \times V = 3 \times 40 = 120$$

**Conclusion.** La qualification (R3b) passe au sprint 15, tandis que R3a peut tenir le sprint 12 avec 120 points de travail non bloqué.

:::

```python run
DELAY_WEEKS, SPRINT_WEEKS = 12, 4
RELEASE_SPRINT, VELOCITY, FREE_SPRINTS = 12, 40, 3
shift = DELAY_WEEKS // SPRINT_WEEKS
print(f"retard = {shift} sprints ; R3b (qualification) au sprint {RELEASE_SPRINT + shift}")
print(f"R3a au sprint {RELEASE_SPRINT} avec {FREE_SPRINTS * VELOCITY} points non bloqués")
```

![Exercice 3 : la release R3 décomposée en R3a au sprint 12 avec le contenu non bloqué et R3b au sprint 15 avec la qualification sur matériel de production, la flèche du retard hardware de 3 sprints et les 120 points de capacité récupérés](img/hybrides-ex3-decision.svg)

**Sur le schéma.**

- **Flèche orange.** Le retard de 3 sprints frappe la ligne de qualification, pas celle de l'application.
- **Calcul.** Qualification au sprint $12 + 3 = 15$ ; R3a tient au sprint 12 avec $3 \times 40 = 120$ points de travail non bloqué.
- **Interprétation.** Dans l'hybride, une menace sur le cadre se traite à la table du cadre, et une opportunité de contenu à la table du contenu. Confondre les deux tables est la seule vraie faute.

# Ce qu'il faut retenir

- L'hybride répartit le risque : le prédictif gère ce qui coûte cher à changer, l'agile ce qui coûte peu.

  - $\boldsymbol{\text{Prédictif} \to \text{cadre (jalons, budget, contrats)}\ ;\ \text{agile} \to \text{contenu (backlog)}}$

- La jonction entre les deux mondes est une division, pas une déclaration.

  - $\boldsymbol{N_{\text{sprints}} = \dfrac{\text{backlog restant}}{V}}$

- L'agilité se paie en re-négociation de contenu, mesurée à chaque release map.

  - $\boldsymbol{\text{re-priorisation} \geq 20\ \%\text{ des points restants}}$

- Une valeur acquise vérifiable exige une définition binaire du fini.

  - $\boldsymbol{\text{CPI consolidé} = \dfrac{EV_{\text{prédictif}} + EV_{\text{agile}}}{AC_{\text{prédictif}} + AC_{\text{agile}}}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Décider qui gère quoi | Séparer le cadre (prédictif) du contenu (agile) | Ce que la méthode représente |
| Aligner sprints et jalons | Release map : dates imposées, points prévus | Les règles |
| Prévoir la fin d'un lot agile | $N = $ backlog restant / vélocité, marge 1σ | Exemple travaillé |
| Tenir une release menacée | Re-négocier le contenu, pas le cadre | Exemple travaillé |
| Consolider prédictif + agile | EV au DoD pour l'agile, CPI consolidé | Les règles |
| Choisir le mode par lot | Incertitude / réglementaire / flux | Exercice 2 |
| Réagir à un retard fournisseur | Décomposer la release, une table par décision | Exercice 3 |

# Ressources et liens

- [PMI Pulse of the Profession 2024 — le futur du travail projet](https://www.pmi.org/learning/thought-leadership/pulse)
- [Chercher « water scrum fall hybrid » sur YouTube](https://www.youtube.com/results?search_query=water+scrum+fall+hybrid)
- [Chercher « hybride prédictif agile projet » sur YouTube](https://www.youtube.com/results?search_query=hybride+prédictif+agile+projet)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
