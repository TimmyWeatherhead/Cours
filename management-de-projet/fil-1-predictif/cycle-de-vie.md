---
id: Timmy-MGT-PRE-CVIE-001
titre: Cycle de vie d'un projet : les phases avant les méthodes
niveau: debutant
classe: BAC+1
filiere: [BUT]
tags: [transversal, cycle-de-vie, fondamentaux]
ordre: 1
resume: Les quatre phases universelles d'un projet, de la première idée au bilan de fin : ce qui s'y fait, ce qui s'y décide, qui entre et qui sort de l'équipe. Ce chapitre pose le vocabulaire (projet, programme, portefeuille, phase, jalon, livrable) sur lequel tout le fil prédictif se construit.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PMBOK (domaines de focalisation)** · **Vient de** : aucun cours — c'est le premier maillon du fil ; la différence projet / programme / portefeuille y est posée en texte, sans prérequis · **Sert à** : [Cycle en V](cycle-en-v.md), [Waterfall et chemin critique](waterfall-chemin-critique.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.09 « Organisation et pilotage industriel » (conduite de projet, phases et jalons) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025) et ISO 21502:2020

# Ce que la méthode représente

## Qu'est-ce qu'un projet — et ce qui n'en est pas un

Réapprovisionner l'entrepôt chaque lundi matin est un **fonctionnement récurrent** : la même tâche se répète, sans date de fin, avec des règles qui changent peu. Refondre entièrement cette chaîne logistique est un **projet**. La différence tient en quatre propriétés, et les quatre doivent être réunies :

- **unicité** : le résultat n'existe pas encore et ne se reproduira pas tel quel — on ne refond pas deux fois la même chaîne logistique ;
- **dates de début et de fin** : l'effort est borné dans le temps, alors que le réapprovisionnement hebdomadaire n'a pas de fin ;
- **budget dédié** : des moyens chiffrés, votés pour l'occasion, séparés du budget d'exploitation ;
- **livrable** : un résultat identifiable que l'on remet à un destinataire — ici une chaîne logistique opérationnelle et sa documentation.

Sur le terrain, ces quatre propriétés servent d'abord à refuser les faux projets. « Améliorer la logistique » n'est pas un projet : c'est un souhait, sans date, sans budget, sans livrable.

« Refondre la chaîne logistique de l'usine pour ramener le coût logistique de 14 % à 9 % du chiffre d'affaires, sur 11 mois, pour 480 k€ » en est un : unique, daté, budgété, avec un livrable nommé.

::: facile
Un **projet** a 4 caractères.
Son résultat est **unique**.
Il a une date de début et une date de fin.
Il a un **budget** à lui.
Il donne un **livrable** : un résultat qu'on remet à quelqu'un.
Une tâche qui se répète chaque semaine est un travail courant.
:::

## Projet, programme, portefeuille

Trois niveaux d'assemblage coexistent, et les confondre conduit à de mauvais arbitrages.

- **Projet.** La refonte de la chaîne logistique : un effort unique et borné.
- **Programme.** « Excellence supply chain » coordonne cette refonte, le renouvellement du parc de manutention et la formation des magasiniers. Seule leur coordination produit le bénéfice promis (−3 points de coût logistique) : un logiciel de gestion d'entrepôt (WMS) sans formation ne sert à rien.
- **Portefeuille.** L'ensemble des projets et programmes que la direction finance et arbitre : le programme supply chain, la refonte du site web professionnel et l'extension de l'atelier d'usinage.

Quand les ressources manquent, c'est au niveau du portefeuille que l'on choisit ce qui démarre, ce qui attend et ce qui est arrêté.

::: facile
Un **projet** donne un livrable.
Un **programme** regroupe plusieurs projets liés.
Un **portefeuille** regroupe tous les projets et programmes d'une entreprise.
La direction choisit dans le portefeuille où mettre l'argent.
:::

## Les quatre phases universelles

Tout projet traverse quatre phases, quelle que soit la méthode qui l'habillera ensuite. Chacune produit l'information qui manque à une décision.

- **Phase 1 — Initialisation, cadrage et faisabilité.** Elle transforme un malaise en problème posé : note d'intention, chef de projet nommé, études de faisabilité, scénarios chiffrés. Décision : lancer ou non l'étude détaillée.
- **Phase 2 — Définition et planification.** Elle décompose le travail en lots, construit le planning, le budget détaillé et le plan de risques. Décision : engager les moyens, c'est-à-dire promettre un délai et un coût.
- **Phase 3 — Réalisation et suivi.** Elle produit le livrable en mesurant l'écart entre prévu et réalisé. Décision : arbitrer les changements, car le plan ne survit jamais intact au terrain.
- **Phase 4 — Clôture et bilan.** Elle réceptionne le livrable, le transfère à l'exploitation, chiffre les écarts et capitalise les leçons. Décision : clore ; un projet dont le bilan n'est pas signé n'est pas fini.

Chaque phase se termine par une **décision** prise à un **jalon**, pas par l'écoulement du calendrier :

```mermaid
flowchart TB
    A["Phase 1 · Initialisation<br/>et cadrage<br/>besoin, faisabilité, chef de projet"] --> J1{"Jalon GO / NO-GO<br/>décision de la direction"}
    J1 --> B["Phase 2 · Définition<br/>et planification<br/>lots, planning, budget, risques"]
    B --> J2{"Jalon : plan approuvé<br/>engagement des moyens"}
    J2 --> C["Phase 3 · Réalisation<br/>et suivi<br/>faire, mesurer, arbitrer"]
    C --> J3{"Jalon : bascule<br/>livrable accepté"}
    J3 --> D["Phase 4 · Clôture<br/>et bilan<br/>transfert, écarts, leçons"]
```

![Les quatre phases du projet Technoplast sur 11 mois : bandes bleues proportionnelles aux durées (M0→M3, M3→M5, M5→M10, M10→M11), jalons violets aux frontières (GO / NO-GO à M3, plan approuvé à M5, bascule à M10, bilan à M11), budget de chaque phase inscrit dedans (75, 60, 315 et 30 k€), soit un engagé cumulé de 75, 135, 450 puis 480 k€](img/cycle-de-vie-phases.svg)

**Sur le schéma.**

- **Bandes.** Leurs largeurs sont proportionnelles aux durées : 3, 2, 5 et 1 mois.
- **Budgets.** $75 + 60 + 315 + 30 = 480$ k€.
- **Interprétation.** La phase 3 est la plus longue et la plus chère : c'est avant elle que les décisions coûtent le moins.

> **À retenir** : le cycle de vie n'est pas un planning, c'est une succession de décisions.
>
> Chaque phase existe pour produire l'information qui manque à la décision suivante ; un projet qui « avance » sans franchir de jalon avance peut-être en ligne droite vers un mur.

::: facile
Tout projet a 4 phases.
1. On prépare et on vérifie que c'est possible.
2. On planifie.
3. On réalise.
4. On clôture.
À la fin de chaque phase, on prend une **décision** à un **jalon**.
:::

# Les règles et les indicateurs

## Règle 1 — Une phase se ferme sur une décision, pas sur une date

Cette règle prévient le jalon fantôme : la réunion où l'on annonce que « la phase est terminée parce que la date est passée », alors que rien ne prouve que le travail est complet.

Trois objets vivent à la frontière de phase, et les confondre cause la plupart des mauvaises surprises de fin de projet :

- **Phase.** Une plage de temps : une durée, des personnes, un budget.
- **Livrable.** Un objet produit (document, machine, logiciel), avec un contenu que l'on peut relire et contester.
- **Jalon.** Un point de décision : une date, des critères d'entrée (le livrable est-il complet et relu ?) et une issue (GO, recadrage, NO-GO).

On franchit un jalon parce que le livrable qui le prouve est prêt, jamais parce que le calendrier arrive.

![La frontière de fin de cadrage vue trois fois : la bande bleue de la phase (M0 → M3, une durée), le livrable orange (dossier de cadrage relu et signé, un contenu), le jalon violet GO / NO-GO à M3 (une date et des critères) ; trois cartes à droite résument les trois objets](img/cycle-de-vie-jalon-livrable.svg)

**Sur le schéma.**

- **Même instant.** M3, vu sous trois angles : la phase qui se termine, le livrable qui la prouve, le jalon qui tranche.
- **Question à poser.** « Quel livrable le prouve, et qui l'a relu ? »
- **Interprétation.** Si la réponse est « aucun » ou « personne », le jalon est fantôme : la décision sera prise plus tard, plus cher, par quelqu'un d'autre.

## Règle 2 — Le coût de la correction croît d'un facteur 10 par phase

Cette règle prévient l'économie de bout de chandelle : réduire l'étude de cadrage « pour démarrer vite ». Une erreur de besoin commise en phase 1, par exemple un modèle de stock qui ignore les pics saisonniers, coûte d'autant plus cher qu'on la découvre tard.

En phase 1, on réécrit une note : quatre jours-homme d'ingénieur méthodes à 750 € le jour.

$$C_1 = 4 \times 750 = 3\,000\ \text{€} = 3\ \text{k€}$$

Chaque phase traversée sans la détecter multiplie ce coût par 10 :

$$C_n = 3 \times 10^{\,n-1}\ \text{k€}$$

- **Phase 2.** On refait le dossier de cadrage, le planning et le budget : 30 k€.
- **Phase 3.** Le WMS est paramétré et les rayonnages posés : 300 k€.
- **Phase 4.** L'erreur vit dans l'exploitation (ruptures, pénalités, reprise manuelle) : 3 000 k€.

La règle du **1-10-100**, telle qu'on la cite d'habitude, en est la version compacte : 1 pour corriger tôt, 10 en cours de réalisation, 100 après la bascule.

![Escalier du coût de correction sur deux panneaux : à l'échelle du budget de 480 k€, les barres 3 k€ et 30 k€ sont invisibles, la barre 300 k€ reste sous la ligne du budget et la barre 3 000 k€ la dépasse de loin ; à droite, un zoom sur les phases 1 et 2 montre 3 k€ puis 30 k€, multipliés par 10](img/cycle-de-vie-cout-escalier.svg)

**Sur le graphe.**

- **Panneau 1, échelle réelle.** La correction en phase 3 coûte $300/480 = 62{,}5\,\%$ du budget ; en phase 4, $3\,000/480 = 625\,\%$ : on ne corrige plus un projet, on soigne une exploitation.
- **Panneau 2, zoom.** Les deux premières barres, invisibles à l'échelle réelle : 3 k€ puis 30 k€, soit $30/480 = 6{,}25\,\%$ du budget.
- **Interprétation.** Le message est dans la pente : payer un mois d'étude en phase 1 évite de payer des mois de reprise en phase 3.

```python run
BUDGET = 480   # k€, budget total du projet Technoplast
BASE = 3       # k€, corriger l'erreur de besoin en phase 1 (4 j-h à 750 €/j)
FACTOR = 10    # multiplication par phase traversée
for phase in range(2, 5):
    cost = BASE * FACTOR ** (phase - 1)
    print(f"Erreur détectée en phase {phase} : {cost} k€, soit {cost / BUDGET * 100:.2f} % du budget")
```

Le calcul donne 30 k€ (6,25 % du budget) en phase 2, 300 k€ (62,5 %) en phase 3 et 3 000 k€ (625 %) en phase 4. L'ordre de grandeur tient : la phase 3 concentre 315 k€ sur 480, y refaire le travail coûte bien de l'ordre de la moitié du budget.

## Règle 3 — La ligne de vie de l'équipe suit la cloche

Cette règle prévient deux gaspillages symétriques.

- **Tout le monde dès le premier jour.** On paie des concepteurs pour assister à des formations, et des installateurs pour assister à des revues de notes.
- **Personne ne sort.** Le bureau d'études reste rattaché au projet alors que les plans sont gelés, et son coût continue de courir.

La bonne ligne de vie est en cloche : l'équipe démarre petite (direction, chef de projet, quelques experts), grossit jusqu'à la réalisation, puis se vide au profit de l'exploitation pendant la clôture.

![Ligne de vie de l'équipe du projet Technoplast, phase par phase : en phase 1 la direction, le chef de projet et l'ingénieur méthodes ; la phase 2 ajoute planners, acheteurs, bureau d'études et prestataire WMS ; la phase 3 entre conducteurs de travaux, formateurs et opérateurs pilotes, et sort le bureau d'études ; la phase 4 entre l'équipe d'exploitation et sort presque tout le monde, il reste le chef de projet et le contrôleur de gestion](img/cycle-de-vie-ligne-de-vie.svg)

**Sur le schéma.**

- **Lecture.** De gauche à droite, comme une comptabilité des entrées et des sorties.
- **Flèches.** Chaque flèche entre deux phases est le moment où l'on nomme, par écrit, les arrivants et les partants.
- **Interprétation.** Une équipe sans ligne de vie écrite finit toujours en plateau : tout le monde, tout le temps, jusqu'au bout.

## Indicateurs : budget engagé et jalons tenus

Deux chiffres suffisent pour piloter un cycle de vie en comité de pilotage. Le **budget engagé** mesure ce que l'on a déjà dépensé ou contractualisé à chaque jalon : il dit combien de liberté de décision il reste.

$$\text{Budget engagé au jalon} = \text{somme des budgets des phases terminées}$$

$$\text{Taux de jalons tenus} = \frac{\text{jalons franchis à la date prévue}}{\text{jalons franchis}}$$

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Projet | effort unique, daté, budgété, avec livrable | refonte de la chaîne logistique, 480 k€, 11 mois |
| Programme | ensemble coordonné de projets visant un bénéfice commun | programme « excellence supply chain » (3 projets) |
| Portefeuille | ensemble des projets et programmes arbitrés par la direction | supply chain, site web professionnel, atelier d'usinage |
| Phase | plage de travail avec durée, équipe et budget | phase 1 de cadrage, M0 → M3, 75 k€ |
| Jalon | point de décision : date, critères, issue | GO / NO-GO à M3 |
| Livrable | objet produit que l'on remet et que l'on relit | dossier de cadrage signé, WMS paramétré |
| GO / NO-GO | décision de lancer, recadrer ou arrêter à un jalon | GO à M3 avec le scénario B |
| Sponsor | membre de la direction qui porte le projet et arbitre | la directrice générale de Technoplast |
| Bascule | passage de l'ancien fonctionnement au nouveau | nouvelle chaîne logistique en service à M10 |
| Bilan | document de clôture : écarts, coûts finaux, leçons | bilan signé à M11, coût final 487 k€ |
| Règle 1-10-100 | le coût de correction est multiplié par 10 par phase traversée | erreur à 3 k€ en cadrage, 300 k€ en réalisation |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Cycle de vie<br/>4 phases, jalons, décisions"] --> V["Cycle en V<br/>preuve niveau par niveau"]
    C --> W["Waterfall + chemin critique<br/>ordonner la phase 3"]
    W --> G["PRINCE2 · Stage-Gate<br/>gouvernance par étapes"]
```

Le cycle de vie est le premier maillon du fil prédictif : il donne le cadre (quatre phases, des jalons, des décisions) que les maillons suivants habillent.

- **[Cycle en V](cycle-en-v.md).** Il ajoute la règle de preuve : chaque niveau de description est relié à l'essai qui le vérifie. Sans les phases, le V n'aurait pas de frontières où accrocher ses gels et ses revues.
- **[Waterfall et chemin critique](waterfall-chemin-critique.md).** Ils découpent la phase 3 en réseau de tâches, pour trouver celles qui pilotent la date de fin.

Plus loin, [PRINCE2](prince2.md) transforme les jalons en étapes gouvernées par un comité de pilotage, et [Stage-Gate](stage-gate.md) en fait des portes d'arbitrage. Les deux ne fonctionnent que si les phases et les livrables de preuve existent déjà : un jalon sans livrable ne protège rien, quel que soit le référentiel qui l'habille.

# Exemple travaillé

Technoplast, PME industrielle de 120 salariés, vit depuis deux ans avec des ruptures de stock et des surstocks simultanés. Son coût logistique atteint 14 % du chiffre d'affaires, contre 9 % chez ses concurrents. La direction lance un projet de refonte de la chaîne logistique.

![Fiche d'identité du projet (budget 480 k€, durée M0 → M11, livrable : chaîne logistique basculée et dossier d'exploitation, sponsor : direction générale, chef de projet : Laurence Ferreira) et sa place dans les trois niveaux : le portefeuille de la direction contient le programme « excellence supply chain », qui coordonne le projet de refonte de la chaîne logistique, le projet de parc de manutention et le projet de formation](img/cycle-de-vie-fiche.svg)

**Étape 1 — Phase 1 (M0 → M3) : transformer le malaise en décision.** Laurence Ferreira, qui dirige le projet, fait cartographier les flux, les stocks et les transporteurs, puis chiffrer trois scénarios, pour un budget de phase de 75 k€.

Au jalon GO / NO-GO de M3, avec un dossier relu par le contrôleur de gestion, la direction prononce le GO sur le scénario B (nouvel entrepôt, WMS, transporteurs renégociés), pour 480 k€ au total. Seuls $75/480 \approx 15{,}6\,\%$ du budget sont engagés : la décision est encore peu coûteuse à changer.

**Étape 2 — Phase 2 (M3 → M5) : promettre un plan.** Le travail est découpé en cinq lots (rayonnages, WMS, transporteurs, formation, bascule). Le budget détaillé se répartit en 75, 60, 315 et 30 k€ pour les quatre phases :

$$75 + 60 + 315 + 30 = 480\ \text{k€}$$

Un plan de risques liste les dix aléas majeurs. Au jalon « plan approuvé » de M5, l'engagement cumulé atteint $75 + 60 = 135$ k€, soit $135/480 \approx 28{,}1\,\%$ : le comité s'engage sur une bascule à M10.

**Étape 3 — Phase 3 (M5 → M10) : produire et mesurer.** L'équipe fait un point hebdomadaire sur trois chiffres : jalons intermédiaires, budget consommé, risques actifs.

En M7, les portes coupe-feu exigées par la commission de sécurité coûtent 18 k€ de plus ; le comité compense par 11 k€ d'économies sur la formation. L'impact net vaut $18 - 11 = 7$ k€ : le coût final sera de $480 + 7 = 487$ k€, soit une dérive de $7/480 \approx 1{,}5\,\%$. La bascule a lieu à M10, par vagues, le temps d'un week-end.

**Étape 4 — Phase 4 (M10 → M11) : clore et apprendre.** Le magasinier chef réceptionne la chaîne, l'équipe d'exploitation reprend la main. Le bilan chiffre les écarts (coût +1,5 %, délai tenu) et écrit trois fiches de leçons, dont une sur les pics saisonniers, corrigés à temps en phase 2.

Le jalon « bilan signé » clôt le projet à M11.

**Étape 5 — Suivre la ligne de vie de l'équipe.** L'effectif mensuel du projet a été relevé :

| Mois | M0 | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Effectif (personnes) | 1 | 2 | 3 | 5 | 8 | 11 | 12 | 12 | 10 | 9 | 4 | 2 |

![Graphe exact de l'effectif du projet mois par mois : la courbe bleue monte de 1 personne en M0 à un pic de 12 en M6 et M7 au cœur de la réalisation, puis retombe à 4 en M10 et 2 en M11 ; les jalons GO / NO-GO, plan approuvé et bascule sont marqués sur l'axe du temps](img/cycle-de-vie-graphe-charge.svg)

**Sur le graphe.**

- **Pic.** 12 personnes en M6 et M7, au cœur de la phase 3.
- **Moyenne.** Sur les 12 relevés : $(1 + 2 + 3 + 5 + 8 + 11 + 12 + 12 + 10 + 9 + 4 + 2)/12 = 79/12 \approx 6{,}6$ personnes ; le pic vaut $12/6{,}6 \approx 1{,}8$ fois la moyenne.
- **Bascule.** L'effectif passe de 9 en M9 à 4 en M10, puis 2 en M11 : il reste le chef de projet et le contrôleur de gestion.
- **Interprétation.** C'est la forme en cloche attendue : une équipe qui grossit pour produire, puis qui rend ses membres.

# Pièges classiques

> **Piège classique** : franchir un jalon parce que la date est passée. À M3, un comité prononce le GO « pour ne pas perdre deux semaines », sans dossier relu.
>
> Le modèle de stock erroné passe en phase 2, puis en phase 3, où sa correction coûte 300 k€ au lieu de 3 k€ : cent fois plus cher.
>
> Moyen de détection : à chaque jalon, demander « quel livrable le prouve, et qui l'a relu ? » ; si la réponse hésite, la décision est reportée explicitement, date comprise.

> **Piège n°2** : maintenir l'équipe complète du premier au dernier jour. Douze personnes sur les 12 mois relevés font $12 \times 12 = 144$ mois-personne, contre les 79 réellement nécessaires.
>
> La charge payée en trop vaut $(144 - 79)/79 \approx 82\,\%$, sans un livrable de plus.
>
> Moyen de détection : tracer la courbe de charge ; un plateau qui ne descend pas après la bascule signale des personnes qui n'ont plus de rôle.

> **Piège n°3** : sauter la clôture, faute de temps ou parce que l'équipe est déjà sur le projet suivant. Le bilan n'est pas écrit, les leçons non plus.
>
> L'erreur de besoin qui a coûté 30 k€ en phase 2 se reproduit sur le projet frère, où elle coûte à nouveau 30 k€. Trois jours de bilan, environ 2 k€ de charge, l'auraient évitée.
>
> Moyen de détection : le jalon « bilan signé » a-t-il une date dans le planning initial, ou n'apparaît-il que lorsqu'on y pense ?

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Reconnaître phases, jalons et livrables

Le projet « magasin d'outillage » d'une usine va de la semaine S1 à la semaine S33. On relève :

- l'étude de faisabilité et le chiffrage, de S1 à S9 ;
- la décision GO / NO-GO, à S9 ;
- le plan d'implantation, remis et relu à S14 ;
- les travaux, de S14 à S30 ;
- la réception du magasin par le magasinier chef, à S30 ;
- le bilan de fin de projet, à S33.

1. Regrouper ces éléments en quatre phases et donner la durée de chaque phase en semaines.
2. Classer chaque élément de la liste : phase, jalon ou livrable.
3. La direction propose de prononcer le GO à S7 pour gagner deux semaines, sans attendre la fin de l'étude. Qu'en dire ?

**Solution.**

1. Phase 1 : S1 → S9, 8 semaines ; phase 2 : S9 → S14, 5 semaines ; phase 3 : S14 → S30, 16 semaines ; phase 4 : S30 → S33, 3 semaines. Contrôle : $8 + 5 + 16 + 3 = 32 = 33 - 1$ semaines.

2. L'étude de faisabilité est un travail dans le temps : une partie de la phase 1. La décision GO / NO-GO est un jalon. Le plan d'implantation est un livrable ; son approbation est le jalon de fin de phase 2.

Les travaux forment la phase 3. La réception est un jalon. Le bilan est un livrable, dont la signature clôt la phase 4.

3. Prononcer le GO à S7, c'est franchir un jalon sans livrable complet : l'étude tronquée laisse passer des erreurs de besoin vers les phases où elles coûtent 10 à 100 fois plus cher.

La bonne réponse n'est pas « non », mais « pas à ces conditions » : garder S9, ou décaler le jalon explicitement en chiffrant le coût du délai. Jamais un jalon fictif à une date que l'on sait trop tôt.

::: demonstration

**Données.** Les bornes des quatre phases : S1, S9, S14, S30, S33.

**On cherche.** La durée de chaque phase et le contrôle de leur somme.

**Raisonnement.** Démonstration directe : la durée d'une phase est la différence entre ses bornes, et la somme des durées se télescope.

La durée de chaque phase est l'écart entre ses bornes :

$$d_1 = 9 - 1 = 8 \qquad d_2 = 14 - 9 = 5 \qquad d_3 = 30 - 14 = 16 \qquad d_4 = 33 - 30 = 3$$

Dans la somme, chaque borne intermédiaire apparaît une fois avec le signe plus et une fois avec le signe moins :

$$d_1 + d_2 + d_3 + d_4 = 33 - 1 = 32$$

Avancer le GO à S7 retire deux semaines à la phase 1 :

$$\frac{9 - 7}{8} = 0{,}25$$

**Conclusion.** Les phases durent 8, 5, 16 et 3 semaines, soit 32 semaines ; un GO à S7 couperait 25 % de l'étude.

:::

```python run
bounds = [1, 9, 14, 30, 33]   # semaines
durations = [b - a for a, b in zip(bounds, bounds[1:])]
print(f"durées des phases : {durations} semaines ; total = {sum(durations)}")
print(f"part de l'étude coupée par un GO à S7 : {(9 - 7) / durations[0]:.0%}")
```

![Correction de l'exercice 1 : les quatre phases en bandes bleues sur 32 semaines (8 + 5 + 16 + 3), jalons violets GO / NO-GO à S9, plan approuvé à S14, réception à S30 et bilan à S33](img/cycle-de-vie-ex1-phases.svg)

**Sur le graphe.**

- **Bandes.** Leurs largeurs retrouvent les durées : 8, 5, 16 et 3 semaines, de S1 à S33.
- **Jalon GO.** Il tombe 8 semaines après le début de l'étude.
- **Interprétation.** Avancer le GO à S7 couperait 25 % de l'étude, précisément la part où se détectent les erreurs de besoin.

## Exercice 2 — Le pouvoir de décision au fil des jalons

On reprend le projet Technoplast : budget de 480 k€, réparti en 75, 60, 315 et 30 k€ sur les quatre phases.

1. Calculer le budget engagé cumulé à chacun des quatre jalons (GO, plan approuvé, bascule, bilan) et sa part du budget en pourcentage.
2. Que reste-t-il à décider au jalon « plan approuvé », sachant le montant engagé à ce point ?
3. Un NO-GO à M3 coûte 75 k€ ; la même erreur de besoin découverte après la bascule coûte 3 000 k€ (règle 2). Combien de fois plus cher ?

**Solution.**

1. Engagé cumulé : 75 k€ au GO (15,6 %) ; $75 + 60 = 135$ k€ au plan approuvé (28,1 %) ; $135 + 315 = 450$ k€ à la bascule (93,8 %) ; 480 k€ au bilan (100 %).

2. Au jalon « plan approuvé », il reste $480 - 135 = 345$ k€ à engager, soit 71,9 % du budget : le pouvoir d'arbitrage est encore presque total. Après ce jalon, toute décision porte sur un projet dont l'essentiel des moyens est dépensé ou contractualisé.

3. $3\,000/75 = 40$ fois. Le GO à M3 est la décision la moins chère du projet : c'est la raison pour laquelle on ne brade jamais la phase 1.

::: demonstration

**Données.** Budgets de phase $b_1 = 75$, $b_2 = 60$, $b_3 = 315$, $b_4 = 30$ (k€), budget total $B = 480$.

**On cherche.** L'engagé cumulé $E_k = b_1 + \dots + b_k$ et sa part $E_k / B$.

**Raisonnement.** Démonstration directe : on cumule les budgets de phase, puis on divise par le budget total.

Au GO, une seule phase est terminée :

$$E_1 = 75 \qquad \frac{E_1}{B} = \frac{75}{480} \approx 0{,}156$$

Au plan approuvé, on ajoute la phase 2 :

$$E_2 = 75 + 60 = 135 \qquad \frac{E_2}{B} \approx 0{,}281$$

À la bascule, on ajoute la phase 3 :

$$E_3 = 135 + 315 = 450 \qquad \frac{E_3}{B} \approx 0{,}938$$

Au bilan, les quatre phases sont terminées :

$$E_4 = 450 + 30 = 480 = B$$

Il reste à engager au plan approuvé :

$$B - E_2 = 480 - 135 = 345$$

**Conclusion.** L'engagé passe de 15,6 % à 28,1 %, 93,8 % puis 100 % ; au plan approuvé, 345 k€ restent à décider.

:::

```python run
BUDGET = 480
phases = {"GO": 75, "plan approuvé": 60, "bascule": 315, "bilan": 30}
engaged = 0
for milestone, amount in phases.items():
    engaged += amount
    print(f"{milestone} : engagé {engaged} k€ ({engaged / BUDGET:.1%})")
print(f"reste à engager au plan approuvé : {BUDGET - 135} k€ ; rapport 3000/75 = {3000 / 75:.0f}")
```

![Correction de l'exercice 2 : barres bleues des budgets de phase (75, 60, 315, 30 k€) et ligne orange du budget engagé cumulé aux jalons (75 k€ soit 15,6 %, 135 k€ soit 28,1 %, 450 k€ soit 93,8 %, 480 k€ soit 100 %)](img/cycle-de-vie-ex2-budget.svg)

**Sur le graphe.**

- **Saut.** La ligne orange passe de 135 k€ à 450 k€ entre le plan approuvé et la bascule.
- **Part de la phase 3.** $315/480 \approx 65{,}6\,\%$ du budget s'engage pendant cette seule phase.
- **Interprétation.** La pente est le portrait du pouvoir de décision : douce avant M5, presque verticale ensuite. Un comité qui veut garder la main arbitre avant la montée.

## Exercice 3 — Trancher une porte GO / NO-GO (exercice pivot : décision)

Au jalon GO / NO-GO de M3, l'étude de faisabilité de Technoplast révèle un risque : le seul prestataire WMS du marché est surchargé et peut retarder la bascule. Trois options sont sur la table :

- **A — GO immédiat.** Si le risque se réalise (probabilité estimée à 0,45), il coûtera 90 k€ et 3 mois de bascule en plus.
- **B — Recadrer d'abord.** Étudier un WMS de secours pendant les appels d'offres des rayonnages, pour 25 k€ certains, sans décalage si tout va bien. Le risque résiduel tombe à 0,05, à impact identique.
- **C — NO-GO.** Arrêter, ce qui coûte 45 k€ de dédits (contrats d'études résiliés) et renonce au gain du projet.

1. Calculer le coût espéré et le retard espéré de l'option A.
2. Calculer le coût espéré et le retard espéré de l'option B.
3. Recommander une option au comité de pilotage, et préciser ce qui reste non négociable.

![Situation de décision de l'exercice 3 : le jalon GO / NO-GO de M3 ouvre trois portes — option A, GO immédiat avec un risque à p = 0,45 de +90 k€ et +3 mois ; option B, recadrer pour +25 k€ certains avec un risque résiduel p = 0,05 ; option C, NO-GO avec 45 k€ de dédits](img/cycle-de-vie-ex3-decision.svg)

**Solution.**

1. Le coût espéré de A est la probabilité du risque multipliée par son coût ; de même pour le retard :

$$\text{Coût espéré A} = 0{,}45 \times 90 = 40{,}5\ \text{k€} \qquad \text{Retard espéré A} = 0{,}45 \times 3 = 1{,}35\ \text{mois}$$

2. Pour B, on ajoute le coût certain du recadrage à l'espérance du risque résiduel :

$$\text{Coût espéré B} = 25 + 0{,}05 \times 90 = 29{,}5\ \text{k€} \qquad \text{Retard espéré B} = 0{,}05 \times 3 = 0{,}15\ \text{mois}$$

3. Recommandation : **l'option B**. Elle économise $40{,}5 - 29{,}5 = 11$ k€ de coût espéré et $1{,}35 - 0{,}15 = 1{,}2$ mois de retard espéré par rapport à A. Elle coûte aussi $45 - 29{,}5 = 15{,}5$ k€ de moins que C, tout en gardant le bénéfice du projet.

Surtout, B borne le risque : au pire $25 + 90 = 115$ k€ et 3 mois, mais avec une chance sur vingt, contre près d'une chance sur deux en A.

Ce qui reste non négociable :

- **Le jalon lui-même.** On ne repart pas en étude sans nouvelle décision datée : le jalon de recadrage est fixé à M4, avec les mêmes critères.
- **Le plafond du recadrage.** Si l'étude dépasse 25 k€ ou sort de son créneau, c'est un nouveau jalon, pas une prolongation tacite.

Une porte GO / NO-GO a trois sorties (GO, recadrer, NO-GO), et c'est le chiffrage espéré, pas l'impression, qui choisit.

::: demonstration

**Données.** Impact du risque $I = 90$ k€ et $D = 3$ mois ; probabilités $p_A = 0{,}45$ et $p_B = 0{,}05$ ; coût certain du recadrage $c_B = 25$ k€ ; dédits de C $c_C = 45$ k€.

**On cherche.** Les coûts espérés $E_A$, $E_B$, $E_C$ et les retards espérés.

**Raisonnement.** Démonstration directe : le coût d'une option est son coût certain plus l'espérance de son coût aléatoire, qui vaut $p \times I$ ou $0$.

Pour A, il n'y a pas de coût certain :

$$E_A = p_A \times I = 0{,}45 \times 90 = 40{,}5$$

Pour B, on ajoute le coût certain du recadrage :

$$E_B = c_B + p_B \times I = 25 + 0{,}05 \times 90 = 29{,}5$$

Pour C, le coût est certain :

$$E_C = 45$$

On compare les trois coûts espérés :

$$E_B = 29{,}5 < E_A = 40{,}5 < E_C = 45$$

Le retard espéré se calcule de la même façon, avec $D$ à la place de $I$ :

$$p_A \times D = 1{,}35 \qquad p_B \times D = 0{,}15$$

**Conclusion.** L'option B a le plus petit coût espéré (29,5 k€) et le plus petit retard espéré (0,15 mois) : c'est elle qu'on recommande.

:::

```python run
IMPACT_KEUR, DELAY_MONTHS = 90, 3
options = {"A (GO)": (0, 0.45), "B (recadrer)": (25, 0.05)}
for name, (certain, p) in options.items():
    print(f"{name} : coût espéré {certain + p * IMPACT_KEUR:.1f} k€, retard espéré {p * DELAY_MONTHS:.2f} mois")
print("C (NO-GO) : coût certain 45 k€, projet abandonné")
```

![Correction de l'exercice 3 : coût espéré de 40,5 k€ pour l'option A, 29,5 k€ pour la B et 45 k€ pour la C ; retard espéré de 1,35 mois pour A, 0,15 mois pour B et projet annulé pour C](img/cycle-de-vie-ex3-couts.svg)

**Sur le graphe.**

- **Barres orange (A).** $0{,}45 \times 90 = 40{,}5$ k€ et $0{,}45 \times 3 = 1{,}35$ mois.
- **Barres bleues (B).** $25 + 0{,}05 \times 90 = 29{,}5$ k€ et $0{,}05 \times 3 = 0{,}15$ mois.
- **Barre grise (C).** 45 k€ certains, sans retard puisque le projet est abandonné.
- **Interprétation.** Les écarts A/B (11 k€) et B/C (15,5 k€) sont du même ordre : la décision repose sur la qualité de l'estimation $p = 0{,}45$. D'où l'exigence de la faire estimer par le chef de projet, pas par l'optimisme du sponsor.

# Ce qu'il faut retenir

- Un projet est unique, borné dans le temps, budgété et producteur d'un livrable ; le fonctionnement récurrent n'a aucune de ces quatre propriétés.

  - **$\boldsymbol{\text{projet} = \text{unicité} + \text{dates début/fin} + \text{budget} + \text{livrable}}$**

- Le projet produit un livrable, le programme un bénéfice coordonné, le portefeuille des décisions d'investissement alignées sur la stratégie.

  - **$\boldsymbol{\text{projet} \subset \text{programme} \subset \text{portefeuille}}$**

- Une phase se ferme sur une décision prise à un jalon, appuyée sur un livrable complet et relu ; jamais sur la seule date du calendrier.

  - **$\boldsymbol{\text{jalon} = \text{date} + \text{critères} + \text{décision}}$**

- Le pouvoir de décision fond à mesure que le budget s'engage : au GO, 15,6 % du budget est engagé ; à la bascule, 93,8 %.

  - **$\boldsymbol{\text{Budget engagé au jalon} = \text{somme des budgets des phases terminées}}$**

- Le coût de correction d'une erreur de besoin est multiplié par 10 à chaque phase traversée.

  - **$\boldsymbol{\text{coût en phase } n = 3 \times 10^{\,n-1}\ \text{k€}}$**

- L'équipe suit une cloche : petite au cadrage, pleine en réalisation, réduite à la clôture ; un plateau constant coûte ici +82 % de charge.

  - **$\boldsymbol{\text{Taux de jalons tenus} = \dfrac{\text{jalons franchis à l'heure}}{\text{jalons franchis}}}$**

- Un projet n'est fini que lorsque le bilan est signé : sans clôture, les erreurs se payent une deuxième fois sur le projet suivant.

  - **$\boldsymbol{\text{coût d'un bilan} \approx 2\ \text{k€} \ll 30\ \text{k€}}$**

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Distinguer un projet d'un fonctionnement récurrent | unicité + dates + budget + livrable | Représente |
| Situer un projet dans l'ensemble des initiatives | projet ⊂ programme ⊂ portefeuille | Représente |
| Savoir quand le projet change de phase | jalon = date + critères + décision sur un livrable relu | Règle 1 |
| Chiffrer l'intérêt de détecter tôt une erreur de besoin | règle 1-10-100 : × 10 par phase traversée | Règle 2 |
| Organiser les entrées et les sorties d'équipe | ligne de vie en cloche, écrite phase par phase | Règle 3 |
| Mesurer la liberté de décision restante | Budget engagé = somme des phases terminées | Indicateurs |
| Mesurer la tenue du cadre de gouvernance | Taux de jalons tenus = jalons à l'heure / jalons franchis | Indicateurs |
| Trancher une porte GO / NO-GO | coût espéré = p(échec) × coût + coûts certains ; GO, recadrer ou NO-GO | Exercice 3 |

# Ressources et liens

- [Vidéos : le cycle de vie d'un projet et ses phases](https://www.youtube.com/results?search_query=cycle+de+vie+d%27un+projet+phases)
- [Vidéos : différence entre projet, programme et portefeuille](https://www.youtube.com/results?search_query=diff%C3%A9rence+projet+programme+portefeuille)
- [Vidéos : jalon, livrable et phase, la différence](https://www.youtube.com/results?search_query=jalon+livrable+phase+projet)
- [Vidéos : règle du 1-10-100 et coût de la non-qualité](https://www.youtube.com/results?search_query=r%C3%A8gle+1+10+100+co%C3%BBt+non+qualit%C3%A9)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
