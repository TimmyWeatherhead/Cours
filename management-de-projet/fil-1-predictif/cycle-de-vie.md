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

## Exercice 1 — Le taux de jalons tenus d'une cellule de soudage

**Difficulté : 1/5**

La rénovation d'une cellule de soudage compte cinq jalons. Le chef de projet relève, en semaines, la date prévue et la date réelle de chacun :

| Jalon | Prévu | Réel |
|---|---|---|
| GO / NO-GO | S6 | S6 |
| Plan approuvé | S12 | S14 |
| Commande du robot | S16 | S16 |
| Réception de la cellule | S30 | S30 |
| Bilan signé | S34 | S35 |

1. Calculer l'écart, en semaines, de chaque jalon.
2. Calculer le taux de jalons tenus.
3. Le retard du plan approuvé a-t-il décalé la réception ? Que montre ce relevé ?

**Solution.**

1. Écarts : 0, +2, 0, 0 et +1 semaine.

2. Trois jalons sur cinq sont à l'heure : le taux de jalons tenus vaut $3/5 = 60$ %.

3. Non : la réception tombe à S30, comme prévu. Le retard de deux semaines du plan a été rattrapé avant la commande du robot. Le relevé montre un cadre tenu sur les jalons qui engagent de l'argent, et deux glissements sur les jalons de papier.

::: demonstration

**Données.** Dates prévues 6, 12, 16, 30, 34 ; dates réelles 6, 14, 16, 30, 35 (semaines).

**On cherche.** Les écarts et le taux de jalons tenus.

**Raisonnement.** Démonstration directe : l'écart d'un jalon est sa date réelle moins sa date prévue ; un jalon est tenu si son écart est nul ou négatif.

Les écarts, jalon par jalon :

$$6 - 6 = 0 \qquad 14 - 12 = 2 \qquad 16 - 16 = 0 \qquad 30 - 30 = 0 \qquad 35 - 34 = 1$$

Trois écarts sont nuls, sur cinq jalons franchis, d'où le taux :

$$\text{Taux de jalons tenus} = \frac{3}{5} = 0{,}6$$

**Conclusion.** Trois jalons sur cinq sont tenus, soit un taux de 60 % ; les deux retards (+2 et +1 semaine) n'ont pas décalé la réception.

:::

```python run
PLANNED = {"GO / NO-GO": 6, "plan approuvé": 12, "commande du robot": 16,
           "réception": 30, "bilan": 34}
ACTUAL = {"GO / NO-GO": 6, "plan approuvé": 14, "commande du robot": 16,
          "réception": 30, "bilan": 35}

on_time = 0
for milestone, planned in PLANNED.items():
    gap = ACTUAL[milestone] - planned
    on_time += gap <= 0
    shown = f"{gap:+d}" if gap else "0"
    print(f"{milestone} : écart {shown} semaine(s)")
print(f"taux de jalons tenus : {on_time}/{len(PLANNED)} = {100 * on_time / len(PLANNED):.0f} %")
```

![Exercice 1, frise exacte des cinq jalons de S0 à S36 : losanges creux aux dates prévues (S6, S12, S16, S30, S34), losanges pleins aux dates réelles ; GO, commande et réception verts (tenus), plan approuvé orange à S14 (+2 semaines) et bilan orange à S35 (+1 semaine) ; taux de jalons tenus 3 / 5 = 60 %](img/cycle-de-vie-jalons-tenus.svg)

**Sur le graphe.**

- **Losanges verts.** Le GO, la commande et la réception tombent sur leur date prévue.
- **Losanges orange.** Le plan approuvé glisse de deux semaines, le bilan d'une.
- **Interprétation.** Un taux de 60 % ne dit pas tout : il faut regarder quels jalons glissent. Ici, aucun n'a décalé la réception.

## Exercice 2 — Reconnaître phases, jalons et livrables

**Difficulté : 2/5**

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

![Correction de l'exercice 2 : les quatre phases en bandes bleues sur 32 semaines (8 + 5 + 16 + 3), jalons violets GO / NO-GO à S9, plan approuvé à S14, réception à S30 et bilan à S33](img/cycle-de-vie-ex1-phases.svg)

**Sur le graphe.**

- **Bandes.** Leurs largeurs retrouvent les durées : 8, 5, 16 et 3 semaines, de S1 à S33.
- **Jalon GO.** Il tombe 8 semaines après le début de l'étude.
- **Interprétation.** Avancer le GO à S7 couperait 25 % de l'étude, précisément la part où se détectent les erreurs de besoin.

## Exercice 3 — Le pouvoir de décision au fil des jalons

**Difficulté : 3/5**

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

![Correction de l'exercice 3 : barres bleues des budgets de phase (75, 60, 315, 30 k€) et ligne orange du budget engagé cumulé aux jalons (75 k€ soit 15,6 %, 135 k€ soit 28,1 %, 450 k€ soit 93,8 %, 480 k€ soit 100 %)](img/cycle-de-vie-ex2-budget.svg)

**Sur le graphe.**

- **Saut.** La ligne orange passe de 135 k€ à 450 k€ entre le plan approuvé et la bascule.
- **Part de la phase 3.** $315/480 \approx 65{,}6\,\%$ du budget s'engage pendant cette seule phase.
- **Interprétation.** La pente est le portrait du pouvoir de décision : douce avant M5, presque verticale ensuite. Un comité qui veut garder la main arbitre avant la montée.

## Exercice 4 — Payer une revue de besoin pour éviter la règle 1-10-100

**Difficulté : 3/5**

Sur le projet Technoplast, l'ingénieur méthodes estime à $p = 0{,}3$ la probabilité que le besoin contienne une erreur du type « pics saisonniers oubliés ». D'après la règle 2, cette erreur coûte 3 k€ si on la corrige en phase 1 et 300 k€ si on la découvre en phase 3.

Le chef de projet propose une revue de besoin en phase 1, avec deux utilisateurs extérieurs : elle coûte 6 k€ et détecte l'erreur, si elle existe, dans 80 % des cas.

1. Calculer le coût espéré de l'erreur sans revue, si elle n'est découverte qu'en phase 3.
2. Calculer le coût espéré avec la revue, revue comprise.
3. À partir de quel taux de détection la revue devient-elle rentable ?

**Solution.**

1. **Sans revue.** $0{,}3 \times 300 = 90$ k€ espérés.

2. **Avec revue.** On paie la revue, puis on corrige à 3 k€ les erreurs trouvées et à 300 k€ celles qui passent : $6 + 0{,}3 \times 0{,}8 \times 3 + 0{,}3 \times 0{,}2 \times 300 = 6 + 0{,}72 + 18 = 24{,}72$ k€. La revue fait gagner 65,28 k€ espérés.

3. **Seuil.** Avec un taux de détection $d$, la revue est rentable dès que $6 + 0{,}9\,d + 90\,(1 - d) \leq 90$, soit $d \geq 6/89{,}1 \approx 6{,}7$ %. Même une revue médiocre se paie.

::: demonstration

**Données.** $p = 0{,}3$ ; $C_1 = 3$ k€ ; $C_3 = 300$ k€ ; coût de la revue $c = 6$ k€ ; taux de détection $d = 0{,}8$.

**On cherche.** Les coûts espérés sans et avec revue, et le taux de détection minimal.

**Raisonnement.** Démonstration directe : le coût espéré est la somme, sur chaque issue, du coût multiplié par sa probabilité ; une erreur existe avec la probabilité $p$, puis elle est trouvée avec la probabilité $d$ ou passe avec $1 - d$.

Sans revue, l'erreur éventuelle est toujours découverte en phase 3 :

$$E_0 = p \times C_3 = 0{,}3 \times 300 = 90$$

Avec la revue, on ajoute son coût certain aux deux issues possibles de l'erreur :

$$E_d = c + p\,d\,C_1 + p\,(1 - d)\,C_3 = 6 + 0{,}72 + 18 = 24{,}72$$

On cherche ensuite le $d$ pour lequel $E_d \leq E_0$. On développe $p\,(1 - d)\,C_3 = 90 - 90\,d$, puis on simplifie les 90 des deux membres :

$$6 + 0{,}9\,d - 90\,d \leq 0 \qquad d \geq \frac{6}{89{,}1} \approx 0{,}067$$

**Conclusion.** La revue ramène le coût espéré de 90 à 24,72 k€ ; elle est rentable dès qu'elle détecte 6,7 % des erreurs.

:::

```python run
ERROR_PROBABILITY = 0.3
COST_PHASE_1 = 3.0      # k€
COST_PHASE_3 = 300.0    # k€
REVIEW_COST = 6.0       # k€
DETECTION = 0.8


def expected_cost(detection, review):
    found = ERROR_PROBABILITY * detection * COST_PHASE_1
    missed = ERROR_PROBABILITY * (1 - detection) * COST_PHASE_3
    return review + found + missed


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


without = expected_cost(0.0, 0.0)
with_review = expected_cost(DETECTION, REVIEW_COST)
threshold = REVIEW_COST / (ERROR_PROBABILITY * (COST_PHASE_3 - COST_PHASE_1))
print(f"sans revue : {fr(without, 2)} k€")
print(f"avec revue : {fr(with_review, 2)} k€, gain {fr(without - with_review, 2)} k€")
print(f"rentable dès d = {fr(100 * threshold, 1)} %")
```

![Exercice 4, graphe exact du coût espéré en k€ en fonction du taux de détection d de la revue, de 0 à 100 % : droite bleue avec revue, de 96 k€ à d = 0 à 6,9 k€ à d = 100 % ; tirets rouges sans revue à 90 k€ ; croisement à d ≈ 6,7 % ; point vert à d = 80 %, 24,72 k€](img/cycle-de-vie-revue-besoin.svg)

**Sur le graphe.**

- **Tirets rouges.** Sans revue, le coût espéré reste à 90 k€.
- **Droite bleue.** Chaque point de détection gagné retire 0,891 k€ ; à $d = 80$ %, on tombe à 24,72 k€.
- **Croisement.** Au-delà de 6,7 % de détection, la revue est moins chère que l'absence de revue.
- **Interprétation.** La règle 1-10-100 rend la phase 1 presque toujours rentable à renforcer : c'est le facteur 100 entre $C_1$ et $C_3$ qui décide.

## Exercice 5 — Ce que coûte une équipe en plateau

**Difficulté : 4/5**

Un projet de cellule d'usinage dure 11 mois. Le chef de projet écrit la ligne de vie de l'équipe, phase par phase :

| Phase | Durée (mois) | Effectif |
|---|---|---|
| 1 — Cadrage | 2 | 2 |
| 2 — Planification | 2 | 5 |
| 3 — Réalisation | 6 | 9 |
| 4 — Clôture | 1 | 3 |

Une personne coûte 5 k€ par mois. Le directeur d'usine propose, « pour la simplicité », d'affecter les 9 personnes du pic pendant les 11 mois.

1. Calculer la charge de la ligne de vie en cloche, en personnes-mois, et son coût.
2. Calculer la charge et le coût de l'équipe en plateau ; en déduire le gaspillage et le taux d'occupation du plateau.
3. Dans la cloche, le bureau d'études (2 des 9 personnes de la phase 3) reste rattaché toute la phase, alors que les plans sont gelés après 2 mois. Combien coûte cet oubli de sortie ?

**Solution.**

1. **Cloche.** $2 \times 2 + 2 \times 5 + 6 \times 9 + 1 \times 3 = 71$ personnes-mois, soit $71 \times 5 = 355$ k€.

2. **Plateau.** $9 \times 11 = 99$ personnes-mois, soit 495 k€ : 140 k€ de plus, +39,4 %. Le plateau n'est occupé qu'à $71/99 \approx 71{,}7$ % : plus d'un quart du temps payé ne sert à rien.

3. **Sortie oubliée.** 2 personnes pendant les 4 derniers mois de la phase 3 : 8 personnes-mois, soit 40 k€ inutiles.

::: demonstration

**Données.** Durées $d = (2, 2, 6, 1)$ mois ; effectifs $n = (2, 5, 9, 3)$ ; coût unitaire 5 k€ par personne et par mois ; pic de 9 personnes.

**On cherche.** Les charges en cloche et en plateau, leur écart, le taux d'occupation et le coût de la sortie oubliée.

**Raisonnement.** Démonstration directe : la charge d'une phase est son effectif multiplié par sa durée ; la charge du projet est la somme des charges des phases.

Charge de la cloche, phase par phase :

$$Q = \sum d_i\,n_i = 4 + 10 + 54 + 3 = 71 \text{ personnes-mois}$$

Le plateau garde le pic pendant toute la durée :

$$Q_p = 9 \times 11 = 99 \text{ personnes-mois}$$

L'écart vaut $99 - 71 = 28$ personnes-mois, soit $28 \times 5 = 140$ k€. Rapporté à la cloche, il donne $28/71 \approx 39{,}4$ % ; le taux d'occupation du plateau est le rapport des charges :

$$\frac{Q}{Q_p} = \frac{71}{99} \approx 0{,}717$$

Le bureau d'études reste $6 - 2 = 4$ mois de trop, à 2 personnes : $2 \times 4 \times 5 = 40$ k€.

**Conclusion.** La cloche coûte 355 k€, le plateau 495 k€ (+140 k€, occupation 71,7 %) ; une seule sortie oubliée coûte déjà 40 k€.

:::

```python run
DURATIONS = [2, 2, 6, 1]        # mois
HEADCOUNTS = [2, 5, 9, 3]       # personnes
MONTHLY_COST = 5.0              # k€ par personne et par mois
DESIGN_OFFICE = 2               # personnes
FROZEN_AFTER = 2                # mois de phase 3


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


bell = sum(d * n for d, n in zip(DURATIONS, HEADCOUNTS))
plateau = max(HEADCOUNTS) * sum(DURATIONS)
print(f"cloche : {bell} personnes-mois, {fr(bell * MONTHLY_COST, 0)} k€")
print(f"plateau : {plateau} personnes-mois, {fr(plateau * MONTHLY_COST, 0)} k€")
print(f"gaspillage : {fr((plateau - bell) * MONTHLY_COST, 0)} k€ "
      f"(+{fr(100 * (plateau - bell) / bell, 1)} %)")
print(f"occupation du plateau : {fr(100 * bell / plateau, 1)} %")
late = DESIGN_OFFICE * (DURATIONS[2] - FROZEN_AFTER) * MONTHLY_COST
print(f"sortie oubliée du bureau d'études : {fr(late, 0)} k€")
```

![Exercice 5, graphe exact de l'effectif en personnes en fonction du mois, de M0 à M11 : marches bleues de la cloche (2, 5, 9 puis 3 personnes), aire de 71 personnes-mois ; tirets rouges du plateau à 9 personnes, aire de 99 personnes-mois ; zone orange entre les deux, 28 personnes-mois soit 140 k€ ; bande violette de M6 à M10, 2 personnes du bureau d'études restées, 40 k€](img/cycle-de-vie-plateau.svg)

**Sur le graphe.**

- **Marches bleues.** L'aire sous la cloche vaut 71 personnes-mois : c'est ce que le projet consomme vraiment.
- **Zone orange.** Entre la cloche et le plateau, 28 personnes-mois payées pour attendre.
- **Bande violette.** Même dans la cloche, le bureau d'études resté de M6 à M10 coûte 40 k€.
- **Interprétation.** La ligne de vie écrite est un outil de coût, pas seulement d'organisation : chaque entrée et chaque sortie datées valent de l'argent.

## Exercice 6 — Trancher une porte GO / NO-GO

**Difficulté : 4/5**

Au jalon GO / NO-GO de M3, l'étude de faisabilité de Technoplast révèle un risque : le seul prestataire WMS du marché est surchargé et peut retarder la bascule. Trois options sont sur la table :

- **A — GO immédiat.** Si le risque se réalise (probabilité estimée à 0,45), il coûtera 90 k€ et 3 mois de bascule en plus.
- **B — Recadrer d'abord.** Étudier un WMS de secours pendant les appels d'offres des rayonnages, pour 25 k€ certains, sans décalage si tout va bien. Le risque résiduel tombe à 0,05, à impact identique.
- **C — NO-GO.** Arrêter, ce qui coûte 45 k€ de dédits (contrats d'études résiliés) et renonce au gain du projet.

1. Calculer le coût espéré et le retard espéré de l'option A.
2. Calculer le coût espéré et le retard espéré de l'option B.
3. Recommander une option au comité de pilotage, et préciser ce qui reste non négociable.

![Situation de décision de l'exercice 6 : le jalon GO / NO-GO de M3 ouvre trois portes — option A, GO immédiat avec un risque à p = 0,45 de +90 k€ et +3 mois ; option B, recadrer pour +25 k€ certains avec un risque résiduel p = 0,05 ; option C, NO-GO avec 45 k€ de dédits](img/cycle-de-vie-ex3-decision.svg)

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

![Correction de l'exercice 6 : coût espéré de 40,5 k€ pour l'option A, 29,5 k€ pour la B et 45 k€ pour la C ; retard espéré de 1,35 mois pour A, 0,15 mois pour B et projet annulé pour C](img/cycle-de-vie-ex3-couts.svg)

**Sur le graphe.**

- **Barres orange (A).** $0{,}45 \times 90 = 40{,}5$ k€ et $0{,}45 \times 3 = 1{,}35$ mois.
- **Barres bleues (B).** $25 + 0{,}05 \times 90 = 29{,}5$ k€ et $0{,}05 \times 3 = 0{,}15$ mois.
- **Barre grise (C).** 45 k€ certains, sans retard puisque le projet est abandonné.
- **Interprétation.** Les écarts A/B (11 k€) et B/C (15,5 k€) sont du même ordre : la décision repose sur la qualité de l'estimation $p = 0{,}45$. D'où l'exigence de la faire estimer par le chef de projet, pas par l'optimisme du sponsor.

## Exercice 7 — Rattraper un mois au jalon « plan approuvé » (exercice pivot : chemin critique et coût espéré)

**Difficulté : 5/5**

Au jalon « plan approuvé » de M5, le planning de Technoplast montre une bascule à M11, alors que la direction l'attend à M10. Chaque mois de retard coûte 20 k€ de manque à gagner. Trois tâches restent, à partir de M5 :

- **R — Pose des rayonnages.** 4 mois, à partir de M5.
- **P — Paramétrage du WMS.** 3 mois, à partir de M5.
- **E — Essais intégrés et formation.** 2 mois, après la fin de R et de P.

Le comité de pilotage a trois options :

- **A — Accepter.** On garde le planning et on bascule à M11.
- **B — Chevaucher.** On commence E un mois avant la fin de R, zone par zone. Avec une probabilité $p = 0{,}3$, un défaut de pose oblige à reprendre une zone : 40 k€ de reprise et un demi-mois de retard.
- **C — Renforcer.** Deux poseurs de plus pendant 3 mois, à 6 k€ par personne et par mois, ramènent R à 3 mois.

1. Trouver le chemin critique et la date de bascule de chaque option, sans aléa.
2. Calculer le coût espéré de chaque option.
3. Recommander une option, et dire jusqu'à quelle probabilité $p$ elle reste la meilleure.

![Exercice 7 : réseau des tâches restantes à partir du jalon de M5, à l'échelle des mois : R, pose des rayonnages, 4 mois (M5 → M9) ; P, paramétrage du WMS, 3 mois (M5 → M8) ; E, essais intégrés, 2 mois après R et P (M9 → M11) ; chemin critique R → E en rouge, marge de 1 mois sur P ; bascule attendue M10 en tirets verts](img/cycle-de-vie-rattrapage-reseau.svg)

**Rappel.** [Waterfall et chemin critique](waterfall-chemin-critique.md) : le chemin critique est la chaîne de dépendances la plus longue du réseau ; il fixe la durée du projet, et seul le raccourcir avance la date de fin.

**Rappel.** [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : l'espérance d'une variable aléatoire est la moyenne de ses valeurs pondérées par leurs probabilités.

**Solution.**

1. **Chemins.** Sans changement, R → E dure $4 + 2 = 6$ mois et P → E 5 mois : le chemin critique est R → E, bascule à M11.

   B ramène R → E à $4 + 2 - 1 = 5$ mois : M10. C ramène R à 3 mois ; R → E et P → E durent alors tous deux 5 mois : M10, avec deux chemins critiques.

2. **Coûts espérés.** A : 20 k€ certains. B : $0{,}3 \times (40 + 0{,}5 \times 20) = 15$ k€. C : $2 \times 3 \times 6 = 36$ k€ certains.

3. **Choix.** B est la moins chère en moyenne. Elle reste meilleure que A tant que $p \times 50 < 20$, soit $p < 0{,}4$ ; C n'est jamais intéressante ici.

**Décision : on choisit B, le chevauchement, à condition de contrôler chaque zone posée avant d'y lancer les essais. Si les premières zones montrent un taux de reprise au-delà de 40 %, on revient à A et l'on annonce M11 : un mois de retard annoncé coûte moins qu'une suite de reprises.**

::: demonstration

**Données.** Durées R = 4, P = 3, E = 2 mois ; départ M5 ; coût du retard 20 k€ par mois ; reprise 40 k€ et 0,5 mois avec $p = 0{,}3$ ; renfort 2 personnes × 3 mois × 6 k€.

**On cherche.** Les dates de bascule et les coûts espérés des trois options, puis le seuil de $p$.

**Raisonnement.** Démonstration directe : la date de fin est le départ plus la longueur du plus long chemin ; le coût espéré d'une option est son coût certain plus la probabilité de l'aléa multipliée par son coût.

Longueur des chemins, sans changement puis avec chevauchement :

$$\max(4 + 2\,;\,3 + 2) = 6 \text{ mois} \qquad \max(4 + 2 - 1\,;\,3 + 2) = 5 \text{ mois}$$

Avec le renfort, R passe à 3 mois, et les deux chemins sont égaux :

$$\max(3 + 2\,;\,3 + 2) = 5 \text{ mois}$$

Le coût de l'aléa de B est la reprise plus le demi-mois de retard, $40 + 0{,}5 \times 20 = 50$ k€. Coûts espérés :

$$E_A = 20 \qquad E_B = 0{,}3 \times 50 = 15 \qquad E_C = 2 \times 3 \times 6 = 36$$

B reste meilleure que A tant que $50\,p < 20$ ; on divise par 50 :

$$p < \frac{20}{50} = 0{,}4$$

**Conclusion.** Le chemin critique R → E fixe la bascule à M11 ; B et C la ramènent à M10. B coûte 15 k€ espérés, A 20 k€ et C 36 k€ : on choisit B tant que la probabilité de reprise reste sous 0,4.

:::

```python run
START = 5                     # mois
DURATIONS = {"R": 4, "P": 3, "E": 2}
DELAY_COST = 20.0             # k€ par mois de retard
REWORK_PROBABILITY = 0.3
REWORK_COST = 40.0            # k€
REWORK_DELAY = 0.5            # mois
EXTRA_PEOPLE, EXTRA_MONTHS, MONTHLY_COST = 2, 3, 6.0


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


def finish(r, p, e, overlap=0):
    return START + max(r + e - overlap, p + e)


r, p, e = DURATIONS["R"], DURATIONS["P"], DURATIONS["E"]
print(f"A : bascule M{finish(r, p, e)}")
print(f"B : bascule M{finish(r, p, e, overlap=1)}")
print(f"C : bascule M{finish(r - 1, p, e)}")
hazard = REWORK_COST + REWORK_DELAY * DELAY_COST
costs = {"A": DELAY_COST, "B": REWORK_PROBABILITY * hazard,
         "C": EXTRA_PEOPLE * EXTRA_MONTHS * MONTHLY_COST}
for name, cost in costs.items():
    print(f"coût espéré {name} : {fr(cost, 0)} k€")
print(f"B reste meilleure que A tant que p < {fr(DELAY_COST / hazard, 1)}")
```

![Exercice 7, graphe exact du coût espéré en k€ en fonction de la probabilité de reprise p, de 0 à 1 : droite bleue de l'option B, 50 p, de 0 à 50 k€ ; tirets orange de l'option A à 20 k€ ; tirets violets de l'option C à 36 k€ ; point vert à p = 0,3, 15 k€ ; croisement A / B à p = 0,4](img/cycle-de-vie-rattrapage-couts.svg)

**Sur le graphe.**

- **Droite bleue.** Le coût espéré de B croît de 50 k€ par unité de probabilité ; à $p = 0{,}3$, il vaut 15 k€.
- **Tirets orange.** A coûte 20 k€ quoi qu'il arrive ; la droite bleue la croise à $p = 0{,}4$.
- **Tirets violets.** C, à 36 k€, reste toujours au-dessus de A : elle n'est jamais la moins chère.
- **Interprétation.** La décision dépend d'un seul nombre, $p$ : c'est lui qu'il faut mesurer sur les premières zones, plutôt que de débattre des options.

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
| Trancher une porte GO / NO-GO | coût espéré = p(échec) × coût + coûts certains ; GO, recadrer ou NO-GO | Exercice 6 |
| Mesurer la tenue des jalons | écart = date réelle − date prévue ; taux = jalons tenus / jalons franchis | Exercice 1 |
| Décider d'une revue de besoin | coût espéré = revue + p d C₁ + p (1 − d) C₃ | Exercice 4 |
| Chiffrer une ligne de vie | charge = Σ durée × effectif, en personnes-mois | Exercice 5 |
| Rattraper un retard à un jalon | raccourcir le chemin critique, puis comparer les coûts espérés | Exercice 7 |

# Ressources et liens

- [Vidéos : le cycle de vie d'un projet et ses phases](https://www.youtube.com/results?search_query=cycle+de+vie+d%27un+projet+phases)
- [Vidéos : différence entre projet, programme et portefeuille](https://www.youtube.com/results?search_query=diff%C3%A9rence+projet+programme+portefeuille)
- [Vidéos : jalon, livrable et phase, la différence](https://www.youtube.com/results?search_query=jalon+livrable+phase+projet)
- [Vidéos : règle du 1-10-100 et coût de la non-qualité](https://www.youtube.com/results?search_query=r%C3%A8gle+1+10+100+co%C3%BBt+non+qualit%C3%A9)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
