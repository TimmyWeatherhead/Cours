---
titre: Approches hybrides : le prédictif pour le cadre, l'agile pour le contenu
niveau: avance
tags: [transversal, hybride, gouvernance]
ordre: 5
resume: L'hybride structuré qui couvre la majorité des grandes organisations — cadre prédictif (jalons, budget EVM, contrats) et exécution agile (sprints, backlog) — appliqué à un produit connecté de 14 mois, avec la jonction chiffrée entre release map et vélocité, et la gouvernance double.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Référentiel : PMI Pulse of the Profession (l'hybride gagne) + State of Agile** · **Vient de** : [EVM — valeur acquise](evm.md), [Portefeuille de projets](portefeuille.md), [Scrum](../fil-2-agilite/scrum.md), [PRINCE2](../fil-1-predictif/prince2.md) · **Sert à** : c'est le dernier maillon du fil — au-delà, la pratique du terrain

# Ce que la méthode représente

## Le problème que l'hybride résout

Le groupe Valram lance un distributeur automatique intelligent : un hardware (monnayeur, froid, écran) qui se conçoit au [cycle en V](../fil-1-predictif/cycle-en-v.md) avec des gates façon [Stage-Gate](../fil-1-predictif/stage-gate.md), et un logiciel embarqué + cloud qui tourne en [Scrum](../fil-2-agilite/scrum.md). Aucune méthode pure ne tient : le hardware obéit à des outillages longs et à des certifications — on ne « sprinte » pas un moule d'injection —, et le logiciel évolue avec les retours des testeurs — on ne fige pas ses exigences en mars pour janvier. L'hybride n'est pas un compromis mou : c'est une **répartition du risque**. Le prédictif gère ce qui coûte cher à changer ; l'agile gère ce qui est bon marché à changer.

Les enquêtes le confirment : PMI (Pulse of the Profession 2024) mesure la progression des approches hybrides, et le State of Agile montre depuis des années que la plupart des équipes « agiles » travaillent dans un cadre prédictif global (budget annuel, jalons contractuels). La question n'est donc pas « prédictif ou agile ? » mais « **qui gère quoi** » (dessin 1).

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

Le schéma ci-dessus porte un nom dans la littérature : **Water-Scrum-Fall** — deux bassins prédictifs (cadrage, industrialisation) autour d'un fleuve agile. Il est dominant et souvent caricaturé : un cadrage qui fige 100 % du backlog en janvier, puis douze sprints qui livrent un plan dépassé en juin. La différence entre l'hybride structuré et la caricature tient en une mesure : la **re-négociation du contenu**. Dans l'hybride tenu, chaque release map re-priorise une part du backlog ; dans la caricature, moins de 5 % des points changent après le cadrage (dessin 2).

> **À retenir** : l'hybride sépare ce qui coûte cher à changer (cadre : jalons, budget, contrats — prédictif) de ce qui coûte peu (contenu : backlog, priorités — agile), et la jonction entre les deux est chiffrée, pas déclarative.

![Le pattern Water-Scrum-Fall du projet Valram : cadrage prédictif de 2 mois, 12 sprints agiles de 4 semaines, mise en service prédictive de 2 mois, avec la garde-fou de la re-négociation d'au moins 20 % du backlog à chaque release](img/hybrides-wsf.svg)

::: facile
Au début, on prépare avec un plan fixe.
Au milieu, l'équipe travaille en sprints.
À la fin, on industrialise avec un plan fixe.
Sans règles claires, ce mélange crée des problèmes.
:::

## La gouvernance double : deux tables, deux décisions

Deux instances cohabitent, avec des périmètres étanches. Le **comité de pilotage** (mensuel) décide du cadre : budget, jalons, risques, dérogations — c'est la gouvernance [PRINCE2](../fil-1-predictif/prince2.md) avec ses tolérances. Les **sprint reviews** (toutes les 4 semaines, à la fin de chaque sprint) décident du contenu : que met-on dans le prochain lot de sprints. Un acteur peut siéger aux deux (le sponsor), mais une décision ne se prend qu'à une seule table : le comité ne re-trie pas le backlog, les revues ne re-négocient pas le budget (dessin 3).

![La gouvernance double de Valram : comité de pilotage mensuel pour budget, jalons et dérogations ; sprint review toutes les 4 semaines pour le backlog et les priorités ; rien ne traverse la frontière sans être traduit, seul le sponsor siège aux deux étages](img/hybrides-gouvernance.svg)

::: facile
Le **comité de pilotage** décide du budget et des dates.
L'équipe produit décide du contenu.
Chaque groupe garde ses propres décisions.
:::

## La jonction chiffrée : la release map

C'est le cœur technique de l'hybride. Le cadre prédictif impose des **dates** de livraison (R1 prototype au jalon 2, R2 industrialisation au jalon 3, R3 lancement au jalon 4) ; l'équipe agile ne peut prévoir que des **points**. La release map traduit les uns en l'autre :

$$\text{Points livrables} = V \times N_{\text{sprints}}$$

où $V$ est la vélocité moyenne et $N$ le nombre de sprints jusqu'à la date imposée. Si le backlog restant dépasse les points livrables, la conversation n'est pas « l'agile a encore pris du retard » mais une décision de cadre : ajouter une équipe, décaler un jalon, ou sortir des points du périmètre — exactement les trois leviers du [crashing](../fil-1-predictif/waterfall-chemin-critique.md), appliqués au flux.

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

La consolidation est linéaire : le CPI du projet agrège l'EV et l'AC de **tous** les lots, agiles compris. Un lot logiciel de 480 jours-homme acquiert sa valeur au DoD de chaque sprint, pas au « pourcentage déclaré » du chef de projet — c'est précisément ce que l'hybride apporte à l'EVM : une valeur acquise **vérifiable**, parce que « fini » a une définition binaire (le DoD).

Ce que cela représente : la vélocité est la prévision à courte vue (2 à 6 sprints), l'EVM est la prévision à longue vue (le projet entier). Les deux se recollent à chaque release map : les points livrés deviennent de la valeur acquise en jours-homme à taux d'engagement constant (dessin 4).

## La re-négociation de contenu : la règle des 20 %

À chaque release map, le product owner et le sponsor re-_priorisent le backlog restant. La règle pratique de l'atelier : **au moins 20 % des points restants changent de rang à chaque release**. Ce n'est pas du désordre, c'est le paiement de l'agilité : si rien ne change en six mois, le cadrage prédictif initial était parfait — cas rarissime — ou la re-négociation est muselée.

## Le double cadrage du planning : qui écrit quoi

Le planning prédictif contient les jalons, les lots et leurs tolérances (lignes « gros grain ») ; le board agile contient les user stories (lignes « fin grain »). Le raccord est la release map : chaque jalon coïncide avec une release, chaque release avec un nombre de sprints, chaque sprint avec une capacité en points. Le planning prédictif ne contient **jamais** de user story : si une story apparaît dans le Gantt du comité, le double reporting a déjà commencé.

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

L'hybride est le point de rencontre de trois cours. De l'[EVM](evm.md), il reprend la mesure : la valeur acquise des lots agiles devient pointable parce que le DoD est binaire. Du [portefeuille](portefeuille.md), il reprend l'arbitrage : choisir le mode de pilotage de chaque lot, c'est répéter à l'intérieur du projet la décision du comité d'investissement. Et avec [Scrum](../fil-2-agilite/scrum.md) et [PRINCE2](../fil-1-predictif/prince2.md) en amont du fil, il montre que les deux familles ne sont pas rivaux mais composables : le cadre du premier protecteur du second.

C'est aussi le dernier maillon du fil 4 : au-delà, l'organisation ne pilote plus des projets mais sa stratégie — c'est le domaine des OKR et du management par la valeur, hors du périmètre de ce site, mais préparé par tout le fil.

# Exemple travaillé

Le projet Valram : 14 mois, budget 2 400 k€, 12 sprints logiciels. L'équipe embarqué + cloud fait 8 personnes ; le hardware suit les gates. Au sprint 7, le pointage mensuel tombe.

**Étape 1 — Consolider la valeur acquise.** Les 7 sprints écoulés ont livré 280 points au DoD (40 par sprint), valorisés à 16 j-h par personne pour 40 points de référence : $EV_{\text{soft}} = 280 / 40 \times 16 \times 8 = 896$ j-h. Le hardware, prédictif, pointe 610 j-h acquises sur 680 prévues, pour 700 j-h dépensées. Consolidation :

$$EV = 896 + 610 = 1\,506 \text{ j-h} \qquad AC = 896 + 700 = 1\,596 \text{ j-h}$$

$$CPI = \frac{1\,506}{1\,596} = 0{,}94$$

✓ Le surcoût vient du hardware (700/610 = 1,15 de taux de dépense) ; le lot logiciel, lui, consomme sa capacité exacte (40 points par sprint, ni plus ni moins) — c'est la marque d'une mesure DoD, pas d'une estimation.

**Étape 2 — Prévoir la fin par la vélocité.** Backlog restant : 210 points ; vélocité moyenne sur 7 sprints : 40 points, écart-type 5. Sprints nécessaires :

$$N = \frac{210}{40} = 5{,}25 \to 6 \text{ sprints}$$

Mais 6 sprints après le sprint 7 = sprint 13 : **un sprint de trop**. La release map impose R3 au sprint 12. L'écart : $210 - 5 \times 40 = 10$ points, soit un quart de sprint (dessin 4).

**Étape 3 — Trancher à la bonne table.** À la sprint review du sprint 7, le product owner re-priorise le backlog : 34 points de « nice to have » passent au périmètre du post-lancement, 24 points réévalués à la baisse après refactorisation. Le backlog restant tombe à 152 points — soit 3,8 sprints au rythme de 40 : la R3 du sprint 12 tient avec 1,2 sprint de marge sur les 5 disponibles. La règle des 20 % est respectée : 58 points re-triés sur 210, soit 28 %. ✓

**Étape 4 — Mettre à jour l'EVM avec la décision.** La sortie des 34 points du périmètre retire $34 / 40 \times 16 \times 8 \approx 109$ j-h du BAC. Le comité de pilotage, lui, ne touche ni aux jalons ni au budget : le CPI de 0,94 reste dans la tolérance ±10 % fixée au cadrage. Deux tables, deux décisions, zéro conflit (dessin 3).

Prévision de fin par simulation de vélocité :

```python run
import random
random.seed(42)

restant, V, sigma = 210, 40, 5      # backlog au sprint 7, vélocité moyenne, écart-type
sprints_dispo = 5                    # sprints 8 à 12 avant la release imposée

def finit_a_temps():
    livrable = 0
    for s in range(sprints_dispo):
        livrable += max(0, random.gauss(V, sigma))
        if livrable >= restant:
            return True
    return False

essais = 5000
ok = sum(finit_a_temps() for _ in range(essais))
print(f"Points nécessaires : {restant} ; capacité prévue : {V * sprints_dispo} points")
print(f"P(tenir la release du sprint 12) = {100 * ok / essais:.0f} %")
print(f"Sans re-négociation, sprints nécessaires : {restant / V:.2f} → sprint {7 + restant / V:.1f}")
```

Le programme affiche une probabilité d'environ 19 % de tenir la release avant re-négociation — moins d'une chance sur cinq, pas un plan — et 5,25 sprints nécessaires au lieu des 5 disponibles. Après la re-négociation (restant 152), la même simulation donne pratiquement 100 % : la décision de contenu vaut plus que tous les plans de charge. C'est l'argument chiffré à porter au comité si l'on veut éviter le décret « l'équipe fera des heures ».

**Sur le graphe.** La droite grise de capacité cumulée (40 points par sprint à partir du sprint 7) atteint la ligne bleue du backlog restant (210 points) au sprint 12,25 — hors fenêtre. La ligne verte du backlog re-négocié (152 points) est atteinte dès le sprint 10,8 : la R3 tient avec plus d'un sprint d'avance (1,2 sprint). Le calcul vérifie la lecture : $210/40 = 5{,}25$ et $152/40 = 3{,}8$. ✓

![Graphe exact : points de backlog restants contre capacité cumulée des sprints 8 à 12 ; la droite de capacité croise le backlog initial de 210 points au sprint 12,3, hors release imposée, et le backlog re-négocié de 152 points dès le sprint 10,8, avec la zone de confiance à plus ou moins un écart-type de vélocité](img/hybrides-prevision.svg)

# Pièges classiques

> **Piège classique** : le Water-Scrum-Fall de nom. Le cadrage fige le backlog à 100 %, douze sprints l'exécutent sans re-négociation, et la revue finale découvre ce que le marché a changé depuis janvier — exactement l'échec que Scrum devait prévenir, avec une cérémonie agile en plus. Contre-exemple chiffré : re-priorisation de 3 % des points à R2 chez un concurrent, 210 points dont 180 devenus sans objet à la fin. Détection : mesurer la part des points re-triés à chaque release map — sous 5 %, l'agile est décoratif.

> **Piège n°2** : le double reporting. L'équipe agile tient son board **et** remplit un Gantt prédictif de détail pour le comité : deux sources de vérité, qui divergent dès le premier sprint difficile — et le pourcentage « déclaré » finit par remplacer les points. Chiffre : 280 points livrés (57 % du lot) contre « 85 % avancement » déclaré au même jour. Détection : recalculer l'avancement déclaré depuis les points au DoD ; un écart > 5 points de pourcentage signe le double livre.

> **Piège n°3** : l'agile en vase clos. L'équipe Scrum ignore le budget consolidé : personne ne lui dit que le CPI global est à 0,94 parce que le hardware surconsomme, et à la fin l'organisation découvre un dépassement que chaque acteur jugeait « pas de son ressort ». Chiffre : 1 596 j-h dépensés pour 1 506 acquises — 90 j-h, soit 9 j-h de dérive par mois, invisibles si l'on ne lit que les sprints. Détection : le CPI consolidé est-il présenté à la sprint review, même en une diapositive ? Sinon, les mondes ne communiquent pas.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Prévoir la fin d'un lot agile dans un cadre prédictif

L'équipe Aster a un backlog restant de 168 points, une vélocité moyenne de 42 points par sprint (écart-type 6) et doit livrer la release imposée dans 4 sprints. La tient-elle ? Sinon, combien de points faut-il sortir du périmètre pour une probabilité d'au moins 95 % ?

1. Calculer la capacité prévue et la comparer au restant.
2. Calculer le nombre de sprints nécessaires.
3. Déterminer la réduction de périmètre cible.

**Solution complète.**

1. Capacité : $42 \times 4 = 168$ points — égale au restant : probabilité d'exactement 50 % (dispersion symétrique autour de la moyenne). ✗
2. $N = 168 / 42 = 4{,}0$ sprints au rythme moyen — mais la variabilité ($\sigma = 6$) fait qu'un sprint lent à 36 points suffit à casser la release.
3. Sur 4 sprints, les écarts des sprints se compensent en partie, comme les variances du PERT : l'écart-type de la capacité cumulée vaut $6 \times \sqrt{4} = 12$ points. Pour 95 %, la capacité doit dépasser le restant avec une marge de $1{,}645 \times 12 \approx 20$ points. Cible : $168 - 20 = 148$ points — sortir au moins 20 points du périmètre. La règle prudente « un écart-type par sprint » ($4 \times 6 = 24$ points, cible 144) donne environ 98 % (dessin 5).

![Exercice 1 : capacité cumulée de 4 sprints à 42 points égale au backlog de 168 points, probabilité 50 pour cent, la cible à 148 points pour 95 pour cent et la cible prudente à 144 points pour 98 pour cent](img/hybrides-ex1-prevision.svg)

**Sur le graphe.** La courbe en cloche est la loi de la capacité cumulée sur 4 sprints, centrée sur 168 avec un écart-type de 12. Le backlog de 168 la coupe en son milieu : une chance sur deux. Sous la cible de 148 il ne reste que 5 % de la courbe, sous la cible prudente de 144 environ 2 %. Vérification : $(168 - 148) / 12 = 1{,}67$ et $(168 - 144) / 12 = 2{,}0$ écarts-types. ✓

## Exercice 2 — Choisir le mode de pilotage par lot

Le programme Valram+ comprend six lots. Pour chacun, dire prédictif ou agile, avec l'argument du risque dominant : (a) moule d'injection du capot, 90 k€ d'outillage ; (b) firmware du monnayeur, certification requise ; (c) application mobile companion ; (d) cahier des charges réglementaire ; (e) connector Shopify pour le paiement ; (f) bascule ERP du back-office.

1. Attribuer un mode par lot.
2. Justifier par les trois axes (incertitude, réglementaire, flux).
3. Dire qui décide de quoi pour chaque lot.

**Solution complète.**

1. Prédictif : a, d, f. Agile : c, e. Hybride au sens strict : b (cadre prédictif pour la certification, contenu en sprints). ✓
2. (a) coût de changement élevé (outillage physique), besoin spécifié → prédictif. (d) réglementaire lourd, traçabilité → prédictif. (f) intégration ERP, dépendances contractuelles → prédictif. (c) besoins utilisateurs incertains, itérations bon marché → agile. (e) API tierce, flux de tickets → agile/Kanban. (b) la certification fige des exigences (prédictif) mais le code évolue (agile). ✓
3. Le comité de pilotage décide du cadre de tous les lots (budgets, jalons) ; les revues agiles décident du contenu des lots c, e et du contenu logique de b (dessin 6).

![Exercice 2 : les six lots du programme positionnés sur l'axe prédictif-agile selon les trois critères, outillage et réglementaire à gauche, mobile et connecteur à droite, firmware au centre avec double pilotage](img/hybrides-ex2-lots.svg)

**Sur le graphe.** L'axe se lit comme un curseur de risque de changement : plus un lot est à gauche, plus un jour de retard coûte cher à absorber autrement. Le firmware au centre porte les deux étiquettes — c'est le seul lot qui a besoin des deux tables de décision. Vérification : aucun lot n'est placé par goût personnel, chacun par l'un des trois axes. ✓

## Exercice 3 — Re-négocier la release map à mi-parcours (exercice pivot : décision)

Au sprint 8, le fournisseur du matériel annonce 12 semaines de retard sur l'électronique de production. La R3 est prévue au sprint 12, l'application dépend du matériel pour les tests d'intégration finaux ; l'équipe logicielle a 3 sprints de travail non bloqué dans le backlog. Le commercial demande de « tenir la date quand même ». Que décidez-vous ? (dessin 7)

1. Chiffrer l'impact du retard sur la chaîne des dépendances.
2. Évaluer les trois options : glisser la R3, remplir les sprints de travail non bloqué, décomposer la R3.
3. Décider selon la gouvernance double et annoncer le plan.

**Solution complète.**

1. Le retard hardware de 12 semaines = 3 sprints de 4 semaines. Les tests d'intégration finaux attendent le matériel : la R3 glisse mécaniquement de 3 sprints **si rien ne change** — à sprint 12 + 3 = sprint 15. ✓
2. Option glisser : honnête mais coûte le lancement (concurrence). Option « remplir » : 3 sprints non bloqués = 120 points de capacité — le backlog post-lancement en contient 145 : on peut avancer beaucoup, mais la dépendance d'intégration finale reste. Option décomposer : la R3 devient R3a (application complète, tests sur matériel de développement, sprint 12) et R3b (qualification de production, sprint 15) — la date commerciale porte sur R3a. ✓
3. Décision conforme : **décomposer**. Le contenu de R3a est déterminé en sprint review (table de contenu) : les 120 points non bloqués y passent, la story « tests sur matériel de production » est explicitement hors périmètre R3a. Le comité de pilotage (table de cadre) valide la nouvelle release map, l'annonce au client et le report de la qualification. Le commercial tient la date d'application ; le client découvre la qualification reportée en transparence, avec le plan de rattrapage. ✓

![Exercice 3 : la release R3 décomposée en R3a au sprint 12 avec le contenu non bloqué et R3b au sprint 15 avec la qualification sur matériel de production, la flèche du retard hardware de 3 sprints et les 120 points de capacité récupérés](img/hybrides-ex3-decision.svg)

**Sur le graphe.** Le retard (flèche orange, 3 sprints) frappe la ligne de qualification, pas celle de l'application : la décomposition sépare les deux lignes. La vérification chiffrée : $12 + 3 = 15$ sprints pour la qualification, mais R3a tient au sprint 12 car les 120 points non bloqués couvrent $3 \times 40$ points de travail — le backlog re-trié à 152 points au sprint 7 moins les points livrés sprints 8 à 10. ✓ Ce que l'exercice montre : dans l'hybride, une menace sur le cadre se traite à la table du cadre, une opportunité de contenu se traite à la table du contenu — confondre les deux tables est la seule vraie faute.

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
