---
titre: Cycle de vie d'un projet : les phases avant les méthodes
niveau: debutant
tags: [transversal, cycle-de-vie, fondamentaux]
ordre: 1
resume: Les quatre phases universelles d'un projet, de la première idée au bilan de fin : ce qui s'y fait, ce qui s'y décide, qui entre et qui sort de l'équipe. Ce chapitre pose le vocabulaire (projet, programme, portefeuille, phase, jalon, livrable) sur lequel tout le fil prédictif se construit.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PMBOK (groupes de processus)** · **Vient de** : aucun cours — c'est le premier maillon du fil ; la différence projet / programme / portefeuille y est posée en texte, sans prérequis · **Sert à** : [Cycle en V](cycle-en-v.md), [Waterfall et chemin critique](waterfall-chemin-critique.md)

# Ce que la méthode représente

## Qu'est-ce qu'un projet — et ce qui n'en est pas un

Réapprovisionner l'entrepôt chaque lundi matin est un **fonctionnement récurrent** : la même tâche se répète, sans date de fin, avec des règles qui changent peu. Refondre entièrement cette chaîne logistique est un **projet**. La différence tient en quatre propriétés, et les quatre doivent être réunies :

- **unicité** : le résultat n'existe pas encore et ne se reproduira pas tel quel — on ne refond pas deux fois la même chaîne logistique ;
- **dates de début et de fin** : l'effort est borné dans le temps, alors que le réapprovisionnement hebdomadaire n'a pas de fin ;
- **budget dédié** : des moyens chiffrés, votés pour l'occasion, séparés du budget d'exploitation ;
- **livrable** : un résultat identifiable que l'on remet à un destinataire — ici une chaîne logistique opérationnelle et sa documentation.

Sur le terrain, ces quatre propriétés servent d'abord à refuser les faux projets. « Améliorer la logistique » n'est pas un projet : c'est un souhait, sans date, sans budget, sans livrable. « Refondre la chaîne logistique de l'usine pour ramener le coût logistique de 14 % à 9 % du chiffre d'affaires, sur 11 mois, pour 480 k€ » en est un : unique, daté, budgété, avec un livrable nommé.

::: facile
Un **projet** a 4 caractères.
Son résultat est **unique**.
Il a une date de début et une date de fin.
Il a un **budget** à lui.
Il donne un **livrable** : un résultat qu'on remet à quelqu'un.
Une tâche qui se répète chaque semaine est un travail courant.
:::

## Projet, programme, portefeuille

Trois niveaux d'assemblage coexistent, et les confondre conduit à de mauvais arbitrages. La refonte de la chaîne logistique est un **projet** : un effort unique et borné. Elle est l'une des briques du **programme** « excellence supply chain », qui coordonne aussi le renouvellement du parc de manutention et le plan de formation des magasiniers : chacun de ces trois projets, mené seul, ne donnerait pas le bénéfice promis (−3 points de coût logistique sur le chiffre d'affaires) ; c'est leur coordination qui le produit — un WMS sans formation ne sert à rien, une formation sans nouveau parc manutention non plus. Le **portefeuille**, enfin, est l'ensemble des projets et programmes que la direction finance et arbitre : ici le programme supply chain, la refonte du site web B2B et l'extension de l'atelier d'usinage. Quand les ressources manquent, c'est au niveau du portefeuille que l'on choisit ce qui démarre, ce qui attend et ce qui est arrêté.

La règle de lecture : le **projet** produit un livrable, le **programme** produit un bénéfice coordonné, le **portefeuille** produit des décisions d'investissement alignées sur la stratégie.

::: facile
Un **projet** donne un livrable.
Un **programme** regroupe plusieurs projets liés.
Un **portefeuille** regroupe tous les projets et programmes d'une entreprise.
La direction choisit dans le portefeuille où mettre l'argent.
:::

## Les quatre phases universelles

Tout projet traverse quatre phases, quelle que soit la méthode qui l'habillera ensuite. La **phase 1 — initialisation / cadrage et faisabilité** transforme un malaise en problème posé : note d'intention, chef de projet nommé, études de faisabilité, scénarios chiffrés. On y décide surtout une chose : lancer ou ne pas lancer l'étude détaillée. La **phase 2 — définition et planification** décompose le travail en lots, construit le planning, le budget détaillé et le plan de risques ; on y décide l'engagement des moyens, c'est-à-dire la promesse faite à la direction sur le délai et le coût. La **phase 3 — réalisation et suivi** produit le livrable tout en mesurant l'écart entre prévu et réalisé ; on y arbitre les changements, car le plan ne survit jamais intact au contact du terrain. La **phase 4 — clôture et bilan** réceptionne le livrable, transfère au fonctionnement récurrent, chiffre les écarts finaux et capitalise les leçons ; on y décide la clôture formelle — un projet dont le bilan n'est pas signé n'est pas fini.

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

> **À retenir** : le cycle de vie n'est pas un planning, c'est une succession de décisions. Chaque phase existe pour produire l'information qui manque à la décision suivante ; un projet qui « avance » sans franchir de jalon avançait peut-être en ligne droite vers un mur.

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

Cette règle prévient le jalon fantôme : la réunion où l'on annonce que « la phase est terminée parce que la date est passée », alors que rien ne prouve que le travail est complet. Trois objets différents vivent à la frontière de phase, et les confondre est la source de la plupart des mauvaises surprises de fin de projet. La **phase** est une plage de temps : elle a une durée, des personnes, un budget. Le **livrable** est un objet produit : un document, une machine, un logiciel — il a un contenu que l'on peut relire et contester. Le **jalon** est un point de décision : il a une date, des critères d'entrée (le livrable est-il complet et relu ?) et une issue (GO, recadrage, NO-GO). On franchit un jalon parce que le livrable qui le prouve est prêt, jamais parce que le calendrier arrive.

![La frontière de fin de cadrage vue trois fois : la bande bleue de la phase (M0 → M3, une durée), le livrable orange (dossier de cadrage relu et signé, un contenu), le jalon violet GO / NO-GO à M3 (une date et des critères) ; trois cartes à droite résument les trois objets](img/cycle-de-vie-jalon-livrable.svg)

Ce que cela représente. Le dessin montre le même instant, M3, sous trois angles : la phase qui se termine, le livrable qui la prouve, le jalon qui tranche. La question à poser à chaque prétendu jalon est : « quel livrable le prouve, et qui l'a relu ? » Si la réponse est « aucun » ou « personne », le jalon est fantôme — et la décision qu'il devait porter sera prise plus tard, plus cher, par quelqu'un d'autre.

## Règle 2 — Le coût de la correction croît d'un facteur 10 par phase

Cette règle prévient l'économie de bout de chandelle : celle qui consiste à réduire l'étude de cadrage « pour démarrer vite ». Une erreur de besoin commise en phase 1 — par exemple un modèle de stock qui ignore les pics saisonniers de commande — coûte d'autant plus à corriger qu'on la découvre tard. En phase 1, on réécrit une note : quatre jours-homme d'ingénieur méthodes à 750 € le jour, soit 4 × 750 = 3 000 € = 3 k€. Chaque phase traversée sans la détecter multiplie ce coût par 10 : en phase 2 il faut refaire le dossier de cadrage, le planning et le budget (3 × 10 = 30 k€) ; en phase 3 le WMS est paramétré et les rayonnages posés (3 × 100 = 300 k€) ; en phase 4 l'erreur vit dans l'exploitation — ruptures, pénalités, reprise manuelle (3 × 1 000 = 3 000 k€). La règle du **1-10-100**, telle qu'on la cite d'habitude, en est la version compacte : 1 pour corriger tôt, 10 pour corriger en cours de réalisation, 100 pour corriger après la bascule. Étendue phase par phase, elle donne l'escalier suivant.

![Escalier du coût de correction sur deux panneaux : à l'échelle du budget de 480 k€, les barres 3 k€ et 30 k€ sont invisibles, la barre 300 k€ reste sous la ligne du budget et la barre 3 000 k€ la dépasse de loin ; à droite, un zoom sur les phases 1 et 2 montre 3 k€ puis 30 k€, multipliés par 10](img/cycle-de-vie-cout-escalier.svg)

Ce que cela représente. Le panneau 1 est à l'échelle réelle : la correction en phase 3 coûte 300/480 = 62,5 % du budget du projet, et la phase 4 sort complètement du cadre (3 000/480 = 625 %) : on ne corrige plus un projet, on soigne une exploitation. Comme les deux premières barres sont invisibles à cette échelle, le panneau 2 zoome sur elles : 3 k€ puis 30 k€, soit 30/480 = 6,25 % du budget. Le message est dans la pente : payer un mois d'étude en phase 1 évite de payer dix mois de reprise en phase 3.

```python run
budget = 480   # k€, budget total du projet Technoplast
base = 3       # k€, corriger l'erreur de besoin en phase 1 (4 j-h à 750 €/j)
phases = [("phase 2 (planification)", 10), ("phase 3 (réalisation)", 100), ("phase 4 (après bascule)", 1000)]
for nom, mult in phases:
    cout = base * mult
    print(f"Erreur détectée en {nom} : {cout} k€, soit {cout/budget*100:.2f} % du budget")
```

Le calcul donne 30 k€ (6,25 % du budget) si l'erreur est détectée en phase 2, 300 k€ (62,5 %) en phase 3 et 3 000 k€ (625 %) en phase 4. La vérification par ordre de grandeur tient : la phase 3 concentre la majorité des dépenses (315 k€ de travaux et de paramétrage sur 480 k€), y refaire le travail coûte donc bien l'ordre de la moitié du budget. ✓

## Règle 3 — La ligne de vie de l'équipe suit la cloche

Cette règle prévient deux gaspillages symétriques. Le premier : constituer l'équipe complète dès le premier jour, puis la maintenir jusqu'au bilan — on paie des concepteurs pour assister à des formations et des installateurs pour assister à des revues de notes. Le second, moins visible : oublier de faire sortir les gens — le bureau d'études reste rattaché au projet alors que les plans sont gelés, et son coût continue de courir sur le budget. La bonne ligne de vie est en cloche : l'équipe démarre petite (direction, chef de projet, quelques experts), grossit jusqu'à la réalisation, puis se vide au profit de l'exploitation pendant la clôture.

![Ligne de vie de l'équipe du projet Technoplast, phase par phase : en phase 1 la direction, le chef de projet et l'ingénieur méthodes ; la phase 2 ajoute planners, acheteurs, bureau d'études et prestataire WMS ; la phase 3 entre conducteurs de travaux, formateurs et opérateurs pilotes, et sort le bureau d'études ; la phase 4 entre l'équipe d'exploitation et sort presque tout le monde, il reste le chef de projet et le contrôleur de gestion](img/cycle-de-vie-ligne-de-vie.svg)

Ce que cela représente. Le dessin se lit de gauche à droite comme une comptabilité des entrées et des sorties : chaque flèche entre deux phases est le moment où l'on nomme les nouveaux arrivants et les partants, par écrit. Une équipe qui n'a pas de ligne de vie écrite finit toujours en plateau : tout le monde, tout le temps, jusqu'au bout.

## Indicateurs : budget engagé et jalons tenus

Deux chiffres suffisent pour piloter un cycle de vie au niveau d'un comité de pilotage. Le **budget engagé** mesure ce que l'on a déjà dépensé ou contractualisé à chaque jalon — c'est lui qui dit combien de liberté de décision il reste.

$$\text{Budget engagé au jalon} = \text{somme des budgets des phases terminées}$$

Le **taux de jalons tenus** mesure la santé du cadre lui-même : un projet qui franchise ses jalons en retard est un projet qui décide tard.

$$\text{Taux de jalons tenus} = \frac{\text{jalons franchis à la date prévue}}{\text{jalons franchis}}$$

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Projet | effort unique, daté, budgété, avec livrable | refonte de la chaîne logistique, 480 k€, 11 mois |
| Programme | ensemble coordonné de projets visant un bénéfice commun | programme « excellence supply chain » (3 projets) |
| Portefeuille | ensemble des projets et programmes arbitrés par la direction | supply chain, site web B2B, atelier d'usinage |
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

Le cycle de vie est le premier maillon du fil prédictif : il donne le cadre — quatre phases, des jalons, des décisions — que les maillons suivants habillent. Le [cycle en V](cycle-en-v.md) ajoute la règle de preuve : à l'intérieur de chaque phase, chaque niveau de description est relié à l'essai qui le vérifie ; sans les phases du cycle de vie, le V n'aurait pas de frontières auxquelles accrocher ses gels et ses revues. [Waterfall et chemin critique](waterfall-chemin-critique.md) prennent ensuite la phase 3 et la découpent en réseau de tâches ordonnées, pour trouver les tâches qui pilotent réellement la date de fin.

Plus loin, PRINCE2 transforme les jalons du cycle de vie en étapes gouvernées par un comité de pilotage, et Stage-Gate en fait des portes go/kill d'arbitrage de portefeuille : les deux ne fonctionnent que si les phases et les livrables de preuve existent déjà. C'est pourquoi ce chapitre, bien qu'il soit le plus élémentaire du fil, n'est pas optionnel : un jalon sans livrable ne protège rien, quel que soit le référentiel qui l'habille.

# Exemple travaillé

Technoplast, PME industrielle de 120 salariés, vit depuis deux ans avec des ruptures de stock et des surstocks simultanés : le coût logistique atteint 14 % du chiffre d'affaires, contre 9 % chez ses concurrents. La direction lance un projet de refonte de la chaîne logistique, dont voici la fiche d'identité et la place dans les trois niveaux d'assemblage.

![Fiche d'identité du projet (budget 480 k€, durée M0 → M11, livrable : chaîne logistique basculée et dossier d'exploitation, sponsor : direction générale, chef de projet : Laurence Ferreira) et sa place dans les trois niveaux : le portefeuille de la direction contient le programme « excellence supply chain », qui coordonne le projet de refonte de la chaîne logistique, le projet de parc de manutention et le projet de formation](img/cycle-de-vie-fiche.svg)

**Étape 1 — Phase 1 (M0 → M3) : transformer le malaise en décision.** Le chef de projet fait cartographier les flux, les stocks et les transporteurs, puis fait chiffrer trois scénarios. Le budget de la phase vaut 75 k€ ; le jalon GO / NO-GO tombe à M3 avec un dossier relu par le contrôleur de gestion : la direction prononce le GO sur le scénario B (nouvel entrepôt, WMS, transporteurs renégociés) pour un budget total de 480 k€. À ce stade, 75/480 = 15,6 % du budget est engagé : la décision est encore peu coûteuse à changer.

**Étape 2 — Phase 2 (M3 → M5) : promettre un plan.** Le travail est décomposé en cinq lots (rayonnages, WMS, transporteurs, formation, bascule), le planning est construit lot par lot, le budget détaillé vaut 480 k€ répartis en 75 + 60 + 315 + 30 k€ pour les quatre phases — vérification : 75 + 60 + 315 + 30 = 480. ✓ Un plan de risques liste les dix aléas majeurs. Au jalon « plan approuvé » à M5, l'engagement cumulé atteint 75 + 60 = 135 k€, soit 135/480 = 28,1 % du budget : le comité s'engage sur un délai de bascule à M10.

**Étape 3 — Phase 3 (M5 → M10) : produire et mesurer.** L'équipe exécute les lots avec un point hebdomadaire sur trois chiffres : jalons intermédiaires, budget consommé, risques actifs. Un changement survient en M7 : les portes coupe-feu exigées par la commission de sécurité coûtent +18 k€ ; le comité le compense par 11 k€ d'économies sur la formation, soit un impact net de 18 − 11 = +7 k€. Le coût final du projet sera donc de 480 + 7 = 487 k€, soit une dérive de 7/480 ≈ 1,5 %. La bascule a lieu à M10 par vagues, le temps d'un week-end.

**Étape 4 — Phase 4 (M10 → M11) : clore et apprendre.** Le magasinier chef réceptionne la chaîne, l'équipe d'exploitation reprend la main, le bilan chiffre les écarts (coût +1,5 %, délai tenu) et écrit trois fiches de leçons — dont une sur les pics saisonniers, absents du premier modèle de stock et corrigés à temps en phase 2. Le jalon « bilan signé » clôt le projet à M11 : à ce stade les 480 k€ sont engagés, soit 100 %.

**Étape 5 — Suivre la ligne de vie de l'équipe.** L'effectif mensuel du projet a été relevé :

| Mois | M0 | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Effectif (personnes) | 1 | 2 | 3 | 5 | 8 | 11 | 12 | 12 | 10 | 9 | 4 | 2 |

![Graphe exact de l'effectif du projet mois par mois : la courbe bleue monte de 1 personne en M0 à un pic de 12 en M6 et M7 au cœur de la réalisation, puis retombe à 4 en M10 et 2 en M11 ; les jalons GO / NO-GO, plan approuvé et bascule sont marqués sur l'axe du temps](img/cycle-de-vie-graphe-charge.svg)

**Sur le graphe.** Le pic vaut 12 personnes en M6 et M7, au cœur de la phase 3. La moyenne vaut (1 + 2 + 3 + 5 + 8 + 11 + 12 + 12 + 10 + 9 + 4 + 2)/12 = 79/12 ≈ 6,6 personnes : le pic vaut 12/6,6 ≈ 1,8 fois la moyenne, c'est la forme en cloche attendue. La bascule se lit nettement : l'effectif passe de 9 en M9 à 4 en M10, puis 2 en M11 — les conducteurs de travaux et le prestataire WMS sont sortis, il reste le chef de projet et le contrôleur de gestion pour la clôture. ✓

# Pièges classiques

> **Piège classique** : franchir un jalon parce que la date est passée. À M3, un comité prononce le GO « pour ne pas perdre deux semaines », sans dossier relu : le modèle de stock erroné passe en phase 2, puis en phase 3 où sa correction coûte 300 k€ au lieu de 3 k€ — cent fois plus cher. Détection : à chaque jalon, demander « quel livrable le prouve, et qui l'a relu ? » ; si la réponse hésite, le jalon est fantôme et la décision doit être reportée explicitement, date comprise.

> **Piège n°2** : maintenir l'équipe complète du premier au dernier jour. Douze personnes pendant les 11 mois du projet font 12 × 11 = 132 mois-homme, contre les 79 réellement nécessaires : (132 − 79)/79 ≈ +67 % de charge payée, sans un livrable de plus. Détection : tracer la courbe de charge ; un plateau qui ne descend pas après la bascule signale des gens qui n'ont plus de rôle — le dessin de la ligne de vie, tenu à jour, les nomme.

> **Piège n°3** : sauter la clôture, faute de temps ou parce que l'équipe est déjà sur le projet suivant. Le bilan n'est pas écrit, les leçons non plus ; l'erreur de besoin qui a coûté 30 k€ à corriger en phase 2 se reproduit telle quelle sur le projet frère, où elle coûte à nouveau 30 k€. Trois jours de bilan (environ 2 k€ de charge) l'auraient évitée. Détection : le jalon « bilan signé » a-t-il une date dans le planning initial, ou n'apparaît-il que lorsqu'on y pense ?

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Reconnaître phases, jalons et livrables

Le projet « magasin d'outillage » d'une usine s'étale sur 33 semaines. On relève : l'étude de faisabilité et le chiffrage, de S1 à S9 ; la décision GO / NO-GO, à S9 ; le plan d'implantation, remis et relu à S14 ; les travaux, de S14 à S30 ; la réception du magasin par le magasinier chef, à S30 ; le bilan de fin de projet, à S33.

1. Regrouper ces éléments en quatre phases et donner la durée de chaque phase en semaines.
2. Classer chaque élément de la liste : phase, jalon ou livrable.
3. La direction propose de prononcer le GO à S7 pour gagner deux semaines, sans attendre la fin de l'étude. Qu'en dire ?

**Solution.** 1) Phase 1 : S1 → S9, soit 8 semaines ; phase 2 : S9 → S14, soit 5 semaines ; phase 3 : S14 → S30, soit 16 semaines ; phase 4 : S30 → S33, soit 3 semaines. Contrôle : 8 + 5 + 16 + 3 = 32 semaines, de S1 à S33. ✓

2) L'étude de faisabilité est un travail dans le temps : c'est (une partie de) la phase 1. La décision GO / NO-GO à S9 est un jalon. Le plan d'implantation est un livrable — c'est son approbation qui constituerait le jalon de fin de phase 2. Les travaux forment la phase 3. La réception à S30 est un jalon. Le bilan est un livrable, dont la signature clôt la phase 4.

3) Prononcer le GO à S7, c'est franchir un jalon sans livrable complet : l'étude tronquée laisse passer les erreurs de besoin vers les phases où elles coûtent 10 à 100 fois plus cher. La bonne réponse n'est pas « non » mais « pas à ces conditions » : soit garder S9, soit décaler le jalon explicitement en chiffrant le coût du délai — jamais un jalon fictif à une date que l'on sait trop tôt.

![Correction de l'exercice 1 : les quatre phases en bandes bleues sur 32 semaines (8 + 5 + 16 + 3), jalons violets GO / NO-GO à S9, plan approuvé à S14, réception à S30 et bilan à S33](img/cycle-de-vie-ex1-phases.svg)

**Sur le graphe.** Les largeurs des bandes retrouvent les durées calculées : 198 px pour 8 semaines, 124 pour 5, 397 pour 16, 74 pour 3 — soit 8 + 5 + 16 + 3 = 32 semaines, et le total des positions va de S1 à S33. ✓ Le jalon GO (S9) est franchi 8 semaines après le début de l'étude : avancer à S7 reviendrait à couper 2 semaines sur 8, soit 25 % de l'étude — précisément la part où se détectent les erreurs de besoin.

## Exercice 2 — Le pouvoir de décision au fil des jalons

Le budget de 480 k€ du projet Technoplast est réparti ainsi : phase 1 (initialisation / cadrage) 75 k€, phase 2 (définition / planification) 60 k€, phase 3 (réalisation) 315 k€, phase 4 (clôture) 30 k€.

1. Calculer le budget engagé cumulé à chacun des quatre jalons (GO, plan approuvé, bascule, bilan) et sa part du budget en pourcentage.
2. Que reste-t-il à décider au jalon « plan approuvé », sachant le montant engagé à ce point ?
3. Un NO-GO à M3 coûte 75 k€ ; la même erreur de besoin découverte après la bascule coûte 3 000 k€ (règle 1-10-100, cf. règle 2). Combien de fois plus cher ?

**Solution.** 1) Engagé cumulé : au GO, 75 k€, soit 75/480 = 15,6 % ; au plan approuvé, 75 + 60 = 135 k€, soit 135/480 = 28,1 % ; à la bascule, 135 + 315 = 450 k€, soit 450/480 = 93,8 % ; au bilan, 480 k€, soit 100 %. Contrôle : 75 + 60 + 315 + 30 = 480. ✓

2) Au jalon « plan approuvé », il reste 480 − 135 = 345 k€ à engager, soit 345/480 = 71,9 % du budget : c'est le moment où le pouvoir d'arbitrage est encore presque total. Après ce jalon, toute décision se prend sur un projet dont les trois quarts des moyens sont déjà dépensés ou contractualisés.

3) 3 000/75 = 40 fois. Le GO à M3 est la décision la moins chère du projet : la corriger coûte 75 k€, la subir coûte quarante fois plus. C'est exactement ce que la règle 1-10-100 prédit, et la raison pour laquelle on ne brade jamais la phase 1.

![Correction de l'exercice 2 : barres bleues des budgets de phase (75, 60, 315, 30 k€) et ligne orange du budget engagé cumulé aux jalons (75 k€ soit 15,6 %, 135 k€ soit 28,1 %, 450 k€ soit 93,8 %, 480 k€ soit 100 %)](img/cycle-de-vie-ex2-budget.svg)

**Sur le graphe.** La ligne orange saute de 135 k€ (28,1 %) à 450 k€ (93,8 %) entre le jalon « plan approuvé » et la bascule : 315 k€ — les deux tiers du budget (315/480 = 65,6 %) — s'engagent pendant la seule phase 3. ✓ La pente de la ligne est donc le portrait du pouvoir de décision : douce avant M5, presque verticale ensuite. Un comité qui veut garder la main doit exercer son arbitrage avant la montée, pas pendant.

## Exercice 3 — Trancher une porte GO / NO-GO (exercice pivot : décision)

Au jalon GO / NO-GO de M3, l'étude de faisabilité de Technoplast révèle un risque : le seul prestataire WMS du marché est en surcharge et peut retarder la bascule. Trois options sont sur la table. Option A — GO immédiat : si le risque se réalise (probabilité estimée à 0,45 par le chef de projet), il coûtera +90 k€ et +3 mois de bascule. Option B — recadrer d'abord : étudier une solution WMS alternative pendant que se déroulent les appels d'offres des rayonnages, pour +25 k€ certains et sans décalage de bascule si tout va bien ; le risque résiduel tombe alors à 0,05, à impact identique (+90 k€ et +3 mois en cas d'échec). Option C — NO-GO : arrêter, avec 45 k€ de cadrage déjà engagés et perdus.

1. Calculer le coût espéré et le retard espéré de l'option A.
2. Calculer le coût espéré et le retard espéré de l'option B.
3. Recommander une option au comité de pilotage, et préciser ce qui reste non négociable.

![Situation de décision de l'exercice 3 : le jalon GO / NO-GO de M3 ouvre trois portes — option A, GO immédiat avec un risque à p = 0,45 de +90 k€ et +3 mois ; option B, recadrer pour +25 k€ certains avec un risque résiduel p = 0,05 ; option C, NO-GO avec 45 k€ déjà engagés et perdus](img/cycle-de-vie-ex3-decision.svg)

**Solution.** 1) Option A : le coût espéré est la probabilité d'échec multipliée par son coût.

$$\text{Coût espéré A} = 0{,}45 \times 90 = 40{,}5\ \text{k€}$$

Le retard espéré vaut 0,45 × 3 = 1,35 mois.

2) Option B : les 25 k€ du recadrage sont dépensés quoi qu'il arrive ; l'échec résiduel ajoute son coût espéré.

$$\text{Coût espéré B} = 25 + 0{,}05 \times 90 = 29{,}5\ \text{k€}$$

Le retard espéré vaut 0,05 × 3 = 0,15 mois.

3) Recommandation : l'option B. Elle économise 40,5 − 29,5 = 11 k€ de coût espéré et 1,35 − 0,15 = 1,2 mois de retard espéré par rapport à A, et elle coûte 45 − 29,5 = 15,5 k€ de moins que C tout en gardant le bénéfice du projet — C renonce à tout. Surtout, B borne le risque : au pire +25 + 90 = 115 k€ et 3 mois, contre +90 k€ et 3 mois avec une probabilité presque une fois sur deux en A. Ce qui reste non négociable : le jalon lui-même — on ne repart pas en étude sans nouvelle décision datée (le jalon de recadrage est fixé à M4, avec le même formulaire de critères) — et le plafond du recadrage : si l'étude alternative dépasse 25 k€ ou sort de son créneau, c'est un nouveau jalon, pas une prolongation tacite. La leçon de l'exercice : une porte GO / NO-GO a trois sorties, pas deux — GO, recadrer, NO-GO — et c'est le chiffrage espéré, pas l'impression, qui choisit.

![Correction de l'exercice 3 : coût espéré de 40,5 k€ pour l'option A, 29,5 k€ pour la B et 45 k€ pour la C ; retard espéré de 1,35 mois pour A, 0,15 mois pour B et projet annulé pour C](img/cycle-de-vie-ex3-couts.svg)

**Sur le graphe.** Les barres orange (A) valent 0,45 × 90 = 40,5 k€ et 0,45 × 3 = 1,35 mois ; les barres bleues (B) valent 25 + 0,05 × 90 = 29,5 k€ et 0,05 × 3 = 0,15 mois ; la barre grise (C) vaut 45 k€ certains. ✓ B est la plus basse des deux panels : 29,5 < 40,5 et 29,5 < 45 en coût, 0,15 < 1,35 en retard. L'écart A/B (11 k€) est du même ordre que l'écart B/C (15,5 k€) : la décision n'est pas écrasante, elle repose entièrement sur la qualité de l'estimation p = 0,45 — d'où l'exigence de la faire estimer par le chef de projet, pas par l'optimisme du sponsor.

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

- L'équipe suit une cloche : petite au cadrage, pleine en réalisation, réduite à la clôture ; un plateau constant coûte ici +67 % de charge.

  - **$\boldsymbol{\text{Taux de jalons tenus} = \dfrac{\text{jalons franchis à l'heure}}{\text{jalons franchis}}}$**

- Un projet n'est fini que lorsque le bilan est signé : sans clôture, les erreurs se payent une deuxième fois sur le projet suivant.

  - **$\boldsymbol{\text{bilan non écrit} \Rightarrow \text{erreurs revendues au projet suivant}}$**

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
