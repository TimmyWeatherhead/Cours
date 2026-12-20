---
id: Timmy-MGT-AGI-SAFE-001
titre: SAFe : faire collaborer six équipes agiles sur un même produit
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [informatique, safe, echelle]
ordre: 5
metiers: [Chef de projet, PMO, Delivery Manager, Product Owner]
resume: Le passage de l'agilité d'une équipe à celle d'un train de 5 à 12 équipes, selon SAFe v6.0 : Planning Interval (PI) de 10 semaines, PI Planning, rôles du train (RTE, Product Management, System Architect), engagement, réserve et prévisibilité, niveaux Essential, Large Solution et Portfolio, et quand ne pas choisir SAFe.
---

> **Fil rouge 2 (agilité)** · **Référentiel : SAFe v6.0 (Scaled Agile Framework, Scaled Agile, 2023)** · **Vient de** : [Scrum](scrum.md), [Kanban](kanban.md) · **Sert à** : le pilotage du portefeuille de projets (fil 4)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R5.08 et R6.05 « Organisation et pilotage industriel » et, dans le parcours Management de process industriel, R5.MPI.13 « Management » ; référentiel du métier : SAFe v6.0 (Scaled Agile, 2023)

**À la fin de ce cours, vous saurez :**

- dire qui fait quoi dans un train d'équipes (exercice 1) ;
- calculer ce qu'un train peut promettre sur 10 semaines (exercice 2) ;
- mesurer si les promesses sont tenues (exercice 3) ;
- ordonner les fonctions selon le coût de leur retard (exercice 4) ;
- chiffrer le risque des dépendances et arbitrer une demande trop grande (exercices 5 à 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème de terrain : six équipes, un seul produit

Prenez une grande banque, appelons-la Aurora Bank, qui refait son portail client : espace web, application mobile, virements, ouverture de compte. Six équipes travaillent sur ce même produit : quatre équipes [Scrum](scrum.md) et deux équipes [Kanban](kanban.md).

Chaque équipe, prise seule, fonctionne bien : itérations de deux semaines, backlog clair, démonstration en fin d'itération. Le problème commence **entre** les équipes :

- l'équipe B a besoin d'une API que l'équipe C ne livrera que dans trois itérations ;
- l'équipe E découvre à l'itération 4 que sa fonctionnalité dépend d'un socle technique que personne n'a prévu ;
- le directeur produit ne peut prendre aucun engagement fiable à trois mois.

Le problème vient de l'**échelle**. Il faut une cadence commune, un backlog partagé et des rôles dont le métier est de gérer les dépendances entre équipes.

C'est l'objet de **SAFe** (Scaled Agile Framework), dans sa version **v6.0** publiée par Scaled Agile en mars 2023. Ce cadre fait avancer des équipes Scrum et Kanban ensemble, dans un « train ».

::: facile
6 équipes travaillent sur le même produit.
Une équipe attend le travail d'une autre.
Les problèmes arrivent entre les équipes.
Il faut un rythme commun pour toutes les équipes.
:::

## Le train agile et le Planning Interval

SAFe regroupe 5 à 12 équipes en un **train agile** (ART, *Agile Release Train*). Le train planifie et livre sur un **Planning Interval (PI)** : une période fixe de 8 à 12 semaines. Nous prendrons 10 semaines.

Depuis SAFe v6.0, le sigle PI se lit **Planning Interval** ; l'ancien nom, *Program Increment*, a disparu avec tout le vocabulaire « programme ». Le backlog du train s'appelle donc l'**ART Backlog**, et non plus le *Program Backlog*.

Un PI contient des itérations de deux semaines, comme les Sprints de Scrum, puis une dernière itération spéciale : l'**itération IP** (*Innovation and Planning*, innovation et planification).

```mermaid
flowchart TB
  POR["Portfolio<br/>epics et budgets Lean"] --> PM["Product Management<br/>ART Backlog"]
  SA["System Architect<br/>vision technique et enablers"] -.-> PM
  PM --> EQ["6 équipes<br/>Scrum et Kanban"]
  RTE["RTE<br/>chef de train"] -.-> EQ
  EQ --> DEMO["PI System Demo<br/>fin de chaque PI"]
```

![Dessin 1 : les trois niveaux de SAFe v6.0 empilés, Portfolio (epics, budgets Lean), Large Solution (plusieurs trains), Essential (un train, un PI, les rôles RTE, Product Management, System Architect)](img/safe-niveaux.svg)

**Sur le schéma.**

- **En bas, en bleu.** Le niveau Essential : un train de 5 à 12 équipes, un PI de 10 semaines, les trois rôles du train.
- **Au milieu, en orange.** Le niveau Large Solution : plusieurs trains qui construisent un même système.
- **En haut, en violet.** Le niveau Portfolio : on y décide quels flux de valeur financer.
- **Interprétation.** Aurora Bank n'utilise que le niveau bleu : c'est le socle de toute configuration de SAFe.

::: facile
La méthode SAFe regroupe 5 à 12 équipes.
Ce groupe s'appelle un **train agile**.
Le train avance au même rythme.
Au début de chaque période, toutes les équipes planifient ensemble.
:::

## Trois niveaux, un seul obligatoire

SAFe v6.0 se décline en quatre **configurations**, construites avec trois niveaux qu'on active au besoin :

- **Essential** : le socle, toujours présent. Un train, un PI, le PI Planning, les trois rôles du train. C'est le cas d'Aurora Bank.
- **Large Solution** : deux trains ou plus construisent un même système, par exemple web, mobile et paiements. On ajoute un *Solution Train*, avec son Solution Train Engineer, son Solution Management et son Solution Architect.
- **Portfolio** : on décide quels flux de valeur financer, avec des *epics* et des budgets Lean (*Lean Portfolio Management*). C'est l'entrée vers la gouvernance de portefeuille du fil 4.

La quatrième configuration, **Full SAFe**, réunit les trois niveaux.

> **À retenir** : SAFe ne remplace ni Scrum ni Kanban. Il les met sur le même train, avec une cadence commune (le PI), un backlog partagé (l'ART Backlog) et des rôles dédiés aux dépendances entre équipes.

::: facile
La méthode a 3 niveaux.
Le 1er niveau est obligatoire : 1 train d'équipes.
Le 2e niveau relie plusieurs trains.
Le 3e niveau choisit où mettre l'argent.
:::

# Les règles et les indicateurs

## Règle 1 — Une cadence fixe de 10 semaines, avec une itération IP

Le PI prévient un échec précis : le produit qui ne s'intègre qu'à la fin. Toutes les équipes du train partagent le même calendrier : quatre itérations de développement de deux semaines, puis une itération IP de deux semaines.

L'itération IP n'est pas du temps perdu. Elle sert à l'innovation, à la dette technique, à l'intégration finale, à l'atelier *Inspect and Adapt* et à la préparation du PI suivant. C'est la marge qui rend fiable la démonstration intégrée.

![Dessin 2 : un PI de 10 semaines, deux jours de PI Planning, quatre itérations de développement de deux semaines (bleu), une itération IP verte pour l'innovation et la dette, et le jalon PI System Demo en fin de PI](img/safe-pi.svg)

**Ce que cela représente.**

- **Données.** Un PI de $N = 5$ itérations de $d = 2$ semaines, dont une itération IP.
- **Méthode.** Durée du PI et part de l'itération IP : $D = N \times d = 5 \times 2 = 10$ semaines, puis $p = \dfrac{2}{10}$.
- **Résultat.** $p = 0{,}20$ : un cinquième du PI est réservé à l'intégration, à l'innovation et à la préparation.
- **Interprétation.** Tous les deux mois et demi, le train montre un produit intégré qui marche, puis repart avec un plan écrit.

Sans itération IP, chaque équipe intègre « dans son coin » pendant son dernier Sprint, et la démonstration intégrée glisse. La **PI System Demo**, en fin de PI, est un jalon au sens du fil 1 : on ne passe pas la porte sans un produit démontrable.

## Règle 2 — Le PI Planning : deux jours où tout le train planifie ensemble

Le PI Planning est l'événement central de SAFe. Il prévient les plans faits en silo, où chaque équipe planifie seule et ne découvre les dépendances qu'en cours de route.

Les six équipes, leurs Product Owners, les *Business Owners* et les trois rôles du train se réunissent deux jours :

- **jour 1** : le Product Management présente la vision et les features priorisées ; chaque équipe ébauche son plan, itération par itération ;
- **jour 2** : chaque équipe présente son plan au train, les dépendances se négocient en direct, puis tout le monde vote sa confiance.

Les risques sont classés avec la grille **ROAM** : *Resolved* (résolu), *Owned* (attribué à un responsable nommé), *Accepted* (accepté), *Mitigated* (atténué par un contournement prévu).

![Dessin 3 : le mur du PI Planning, six lignes d'équipes, quatre colonnes d'itérations avec les points planifiés (36, 31, 26, 38, 22, 27 en itération 1), une dépendance rouge de B vers C, et une colonne des objectifs et du vote de confiance par équipe](img/safe-piplanning.svg)

**Sur le schéma.**

- **Cases jaunes.** Les points planifiés par équipe et par itération : la ligne de l'équipe A porte 36, 36, 36 et 35 points.
- **En rouge.** La feature virements de B, en itération 2, attend l'API paiements que C livre en itération 3.
- **Colonne verte.** Les objectifs de chaque équipe et son vote de confiance.
- **Interprétation.** La dépendance est devenue visible au PI Planning, avant d'être une crise en cours de PI.

Si les équipes votent « pas confiance », le plan est remanié le jour même, pas en cours de PI : le vote est un capteur, pas une formalité.

## Règle 3 — Trois rôles pour tenir l'échelle

À six équipes, les dépendances ne se gèrent plus d'elles-mêmes. SAFe ajoute trois rôles au niveau du train :

- **RTE** (*Release Train Engineer*) : il anime la cadence et le PI Planning, lève les obstacles entre équipes et tient l'**ART Sync** (*Coach Sync* et *PO Sync*). Il facilite, il ne commande pas.
- **Product Management** : il tient l'ART Backlog et priorise les features avec le **WSJF** (*Weighted Shortest Job First*) : le coût du délai divisé par la taille du travail.
- **System Architect** : il porte la vision technique et pousse les **enablers**, chantiers techniques (socles, API, automatisation) invisibles en démonstration mais indispensables aux features.

![Dessin 4 : le train agile (ART), Product Management, System Architect et RTE au-dessus, un ART Backlog unique au centre, six équipes Scrum et Kanban en dessous, toutes à la même cadence de deux semaines](img/safe-art.svg)

**Sur le schéma.**

- **En orange.** Product Management décide *quoi* et dans quel ordre ; System Architect protège le *comment* ; RTE garantit le *quand* et l'*ensemble*.
- **En violet.** Un seul ART Backlog pour les six équipes : c'est lui qui aligne le train.
- **En bleu.** Quatre équipes Scrum et deux équipes Kanban, toutes à la même cadence de deux semaines.
- **Interprétation.** Sans ces rôles, chaque équipe optimise son itération au détriment du produit entier.

## Règle 4 — On n'engage jamais toute la capacité

La **capacité** d'une équipe se mesure en points de story, sur ses itérations passées : c'est une moyenne mesurée, pas une estimation déclarée. On additionne les capacités des équipes, puis on multiplie par le nombre d'itérations de développement.

On retire enfin une **réserve** $r$ pour les risques et l'intégration. SAFe v6.0 ne fixe pas de taux : il demande de ne pas charger au-delà de la capacité et de garder des objectifs non engagés. Ce cours prend $r = 15\ \%$.

Avec $\text{Capa}_e$ la capacité de l'équipe $e$, la capacité d'itération du train est la somme :

$$C_{\text{it}} = \sum_{e} \text{Capa}_e$$

La capacité du PI multiplie par le nombre $N_{\text{dev}}$ d'itérations de développement :

$$C_{\text{PI}} = C_{\text{it}} \times N_{\text{dev}}$$

L'engagement retire la réserve, puis s'arrondit au point le plus proche :

$$E = C_{\text{PI}} \times (1 - r)$$

L'indicateur de suivi est la **prévisibilité**, mesurée à la fin de chaque PI :

$$P = \frac{\text{points réalisés}}{\text{points engagés}} \times 100\ \%$$

Dans SAFe v6.0, la mesure officielle (*ART predictability measure*) compare la valeur métier obtenue à la valeur métier prévue des objectifs du PI. La cible est de 80 à 100 %. Ce cours l'applique aux points de story, pour garder un seul jeu de nombres.

![Dessin 5 : capacité par équipe en points de story, A 42, B 36, C 30, D 44, E 26, F 32, soit 210 points par itération et 840 points par PI](img/safe-capacite-equipes.svg)

**Ce que cela représente.**

- **Données.** Capacités 42, 36, 30, 44, 26 et 32 points ; $N_{\text{dev}} = 4$ ; $r = 0{,}15$.
- **Méthode.** $C_{\text{it}} = 42 + 36 + 30 + 44 + 26 + 32 = 210$, puis $C_{\text{PI}} = 210 \times 4 = 840$.
- **Résultat.** $E = 840 \times 0{,}85 = 714$ points ; la réserve protège $840 - 714 = 126$ points.
- **Interprétation.** Engager 100 % de la capacité, c'est planifier le dépassement. Sous 80 % de prévisibilité, le plan du PI n'engage plus personne.

| Terme (SAFe v6.0) | Signification | Exemple de terrain (Aurora Bank) |
|---|---|---|
| ART (train agile) | 5 à 12 équipes sur un même produit, une cadence commune | Les 6 équipes du portail client |
| PI (Planning Interval) | Période fixe de 8 à 12 semaines, ici 10 | 4 itérations de 2 semaines + 1 itération IP |
| Itération IP | Dernière itération du PI : innovation, dette, préparation | Migration du socle d'authentification |
| PI Planning | 2 jours où le train planifie ensemble | 6 équipes, 1 mur, 1 vote de confiance |
| ROAM | Resolved, Owned, Accepted, Mitigated | API paiements : risque attribué à l'équipe C |
| RTE | Chef de train : cadence, dépendances, obstacles | Anime l'ART Sync chaque semaine |
| Scrum Master / Team Coach | Accompagne une équipe ; nom double depuis SAFe v6.0 | Un par équipe, réunis au Coach Sync |
| Product Management | ART Backlog, priorisation des features | Arbitre virements contre ouverture de compte au WSJF |
| System Architect | Vision technique et enablers | Socle d'authentification commun aux 6 équipes |
| Enabler | Chantier technique invisible en démonstration mais bloquant | API de paiement exposée à l'équipe B |
| Prévisibilité | Réalisé divisé par engagé, en % | 95,5 % au PI-2 (682 / 714) |

# Le lien dans le fil rouge

```mermaid
flowchart TB
  SCR["Scrum<br/>1 équipe, 1 Sprint"] --> KAN["Kanban<br/>flux continu, WIP limité"]
  SCR --> SAFE["SAFe v6.0<br/>5 à 12 équipes, un PI"]
  KAN --> SAFE
  SAFE --> PORT["Portefeuille de projets<br/>fil 4, arbitrage des budgets"]
  SAFE -.-> LESS["LeSS : 1 seul Product Backlog"]
  SAFE -.-> SPS["Scrum@Scale : réseau d'équipes Scrum"]
  SAFE -.-> NEX["Nexus : 3 à 9 équipes, 1 Sprint"]
```

[Scrum](scrum.md) a donné les briques : une équipe, un Sprint, un backlog, une revue. [Kanban](kanban.md) a donné le flux : WIP limité, débit, temps de cycle.

SAFe les assemble. Les équipes gardent leurs itérations ou leur flux, et le train ajoute ce qui manque. C'est une cadence commune (le PI), un backlog partagé (l'ART Backlog) et des rôles pour les dépendances.

SAFe organise la construction d'un produit, mais ne décide pas quels produits financer. C'est le travail du portefeuille de projets (fil 4), où les epics et les budgets Lean prennent le relais des features.

## Les critiques et les alternatives

SAFe est critiqué, et il faut le savoir avant de le choisir. Trois reproches reviennent :

- son **poids** : rôles, événements et certifications en plus ;
- le soupçon d'un **cycle en cascade déguisé** : le plan du PI peut servir à reconduire un commandement hiérarchique ;
- la **décision reste en haut** : le Product Management priorise, les équipes exécutent.

Des alternatives plus légères existent :

- **LeSS** (*Large-Scale Scrum*) : un seul Product Backlog, un seul Product Owner, aucun rôle ajouté, jusqu'à 8 équipes environ ;
- **Scrum@Scale** : un réseau d'équipes Scrum, avec un Scrum of Scrums et une priorisation séparée de la réalisation ;
- **Nexus** : 3 à 9 équipes sur un même Sprint, avec une Nexus Integration Team.

La règle de choix tient en trois cas :

- **jusqu'à 4 équipes** : Scrum et Kanban suffisent ;
- **de 5 à 12 équipes** : un train se justifie ; essayez LeSS ou Nexus avant SAFe si la culture accepte moins de structure ;
- **au-delà**, ou dans une grande entreprise déjà très gouvernée : SAFe est souvent le passage le plus réaliste.

# Exemple travaillé

**Le cas** : PI-2 du portail client d'Aurora Bank. Six équipes, PI de 10 semaines (4 itérations de développement et 1 itération IP), réserve $r = 15\ \%$.

**Étape 1 — Mesurer la capacité des équipes.** On prend la moyenne des points livrés sur les trois dernières itérations de chaque équipe : A 42, B 36, C 30, D 44, E 26, F 32 (dessin 5). On additionne :

$$C_{\text{it}} = 42 + 36 + 30 + 44 + 26 + 32 = 210 \text{ points}$$

**Étape 2 — Bâtir l'engagement du PI.** On multiplie par les 4 itérations de développement, puis on retire la réserve.

:::: calcul Engagement du PI-2

- [3] La capacité du PI multiplie la capacité d'itération par le nombre d'itérations de développement :

  $$C_{\text{PI}} = C_{\text{it}} \times N_{\text{dev}}$$

- [4] Application numérique, avec $C_{\text{it}} = 210$ et $N_{\text{dev}} = 4$ :

  $$C_{\text{PI}} = 210 \times 4 = 840$$

- [3] L'engagement garde la part $1 - r$ de la capacité :

  $$E = C_{\text{PI}} \times (1 - r)$$

- [4] Avec $r = 0{,}15$, la part gardée vaut $1 - 0{,}15 = 0{,}85$.

- [2] On remplace :

  $$E = 840 \times 0{,}85$$

- [4] Contrôle par la réserve : $840 \times 0{,}15 = 126$ et $840 - 126 = 714$.

- [1] Résultat :

  $$E = 714 \text{ points}$$

::::

Le Product Management sélectionne donc 714 points de features, une douzaine environ, et rien de plus.

**Étape 3 — Tenir le PI Planning.** Chaque équipe engage 85 % de sa propre capacité sur 4 itérations, arrondi au point le plus proche. Pour l'équipe A :

$$E_A = 42 \times 4 \times 0{,}85 = 142{,}8 \approx 143$$

De même, B engage 122, C 102, D 150, E 88 et F 109 points. Le total retrouve l'engagement du train :

$$143 + 122 + 102 + 150 + 88 + 109 = 714$$

Chaque équipe répartit son engagement le plus également possible, à un point près : A place $143 / 4 = 35{,}75$, soit 36, 36, 36 et 35 points (dessin 3).

Au jour 2, une dépendance apparaît : la feature virements de B (itération 2) attend l'API paiements de C (itération 3). Les deux Product Owners négocient : C livre une version de test de l'API dès l'itération 2, la version finale en itération 3. Le risque restant est **attribué** (*Owned*) au Product Owner de C.

**Étape 4 — Suivre la prévisibilité.** À la fin de chaque PI, on divise le réalisé par l'engagé.

Au PI-3, l'équipe E se renforce de deux développeurs : sa capacité passe de 26 à 38 points, celle du train de 210 à 222 points par itération. L'engagement devient :

$$E_3 = 222 \times 4 \times 0{,}85 = 754{,}8 \approx 755$$

| PI | Engagé (points) | Réalisé (points) | Prévisibilité |
|---|---|---|---|
| PI-1 | 714 | 655 | $91{,}7\ \%$ |
| PI-2 | 714 | 682 | $95{,}5\ \%$ |
| PI-3 | 755 | 734 | $97{,}2\ \%$ |

:::: calcul Prévisibilité du PI-2

- [3] La prévisibilité rapporte le réalisé à l'engagé :

  $$P = \frac{\text{réalisé}}{\text{engagé}} \times 100\ \%$$

- [4] Au PI-2, le réalisé vaut 682 points et l'engagé 714 points.

- [2] On remplace :

  $$P_2 = \frac{682}{714} \times 100\ \%$$

- [4] Le quotient vaut $682 / 714 \approx 0{,}9552$ ; on arrondit au dixième de pour cent.

- [1] Résultat :

  $$P_2 \approx 95{,}5\ \%$$

::::

De même, $P_1 = 655 / 714 \approx 91{,}7\ \%$ et $P_3 = 734 / 755 \approx 97{,}2\ \%$ : les trois PI sont dans la cible de 80 à 100 %.

```python run
RESERVE = 0.15
DEV_ITERATIONS = 4
capacities = {"A": 42, "B": 36, "C": 30, "D": 44, "E": 26, "F": 32}
iteration_capacity = sum(capacities.values())
pi_capacity = iteration_capacity * DEV_ITERATIONS
commitment = round(pi_capacity * (1 - RESERVE))
print(f"capacité d'itération : {iteration_capacity} points")
print(f"capacité du PI : {pi_capacity} points, engagement : {commitment} points")
team_commitments = {team: round(c * DEV_ITERATIONS * (1 - RESERVE)) for team, c in capacities.items()}
print(f"engagements par équipe : {team_commitments}, total {sum(team_commitments.values())}")
committed = {"PI-1": 714, "PI-2": 714, "PI-3": 755}
achieved = {"PI-1": 655, "PI-2": 682, "PI-3": 734}
total_committed = 0
total_achieved = 0
for pi in committed:
    total_committed += committed[pi]
    total_achieved += achieved[pi]
    predictability = achieved[pi] / committed[pi] * 100
    gap = total_committed - total_achieved
    print(f"{pi} : prévisibilité {predictability:.1f} %, cumuls {total_committed} / {total_achieved}, écart {gap}")
```

![Dessin 6 : engagement cumulé bleu (714, 1 428, 2 183, 2 938) contre réalisé cumulé vert (655, 1 337, 2 071), avec un point PI-4 en cours et la hausse de l'engagement au PI-3 liée au renfort de l'équipe E](img/safe-cumul-pi.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle additionne les engagements : $714 + 714 = 1\,428$, puis $1\,428 + 755 = 2\,183$, puis $2\,183 + 755 = 2\,938$.
- **Courbe verte.** Elle additionne les réalisés : $655 + 682 = 1\,337$, puis $1\,337 + 734 = 2\,071$.
- **Écart vertical.** Le retard cumulé vaut 59, puis $1\,428 - 1\,337 = 91$, puis $2\,183 - 2\,071 = 112$ points : il grandit, mais chaque PI en ajoute moins (59, puis 32, puis 21).
- **Point creux du PI-4.** Un relevé provisoire en cours de PI : $2\,320 - 2\,071 = 249$ points déjà réalisés sur 755 engagés.
- **Interprétation.** Le retard de 91 points au PI-2 reste sous une demi-itération ($210 / 2 = 105$) : le train est crédible et s'améliore.

# Pièges classiques

> **Piège classique** : engager 100 % de la capacité parce que « la direction veut du plein ». Sans réserve, chaque risque non résolu devient du retard planifié.
>
> Contre-exemple : un train voisin engage 840 points au lieu de 714. Deux dépendances glissent d'une itération et le réalisé tombe à 590 points, soit une prévisibilité de $590 / 840 \approx 70\ \%$, sous la cible de 80 %.
>
> Détection : un engagement égal à la capacité mesurée.

> **Piège n°2** : faire du plan du PI un contrat figé, et du PI Planning la mise en scène d'un diagramme de Gantt déjà écrit. Les équipes « planifient » ce qu'on leur demande, et le vote de confiance devient une formalité.
>
> Détection : 100 % des objectifs d'équipe sont « atteints », mais la PI System Demo montre peu de valeur intégrée. Le plan était une comptabilité, pas un engagement.

> **Piège n°3** : déployer SAFe pour réparer des équipes qui ne maîtrisent ni Scrum ni Kanban. L'échelle amplifie les défauts : six équipes sans définition de terminé produisent six fois plus de travail non intégré.
>
> Contre-exemple : deux équipes Kanban sans limite de WIP voient leur temps de cycle passer de 5 à 15 jours pendant le PI, car les demandes du train s'accumulent.
>
> Détection : un temps de cycle multiplié par 3 dès le premier PI.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Qui s'en occupe ?

**Difficulté : 1/5**

Six sujets arrivent pendant le PI du portail client :

- **a.** Choisir si les virements passent avant l'ouverture de compte.
- **b.** Organiser les deux jours où tout le train planifie.
- **c.** Décider que les six équipes utiliseront la même façon de se connecter.
- **d.** Découper une fonction en tâches de deux jours.
- **e.** Aider deux équipes qui se bloquent l'une l'autre.
- **f.** Estimer la taille d'une tâche.

Pour chacun, choisir : Product Management, RTE, System Architect ou l'équipe elle-même.

**Solution**

| Sujet | Qui | Pourquoi |
|---|---|---|
| a | Product Management | c'est l'ordre des fonctions du produit |
| b | RTE | il anime les réunions du train |
| c | System Architect | c'est un choix technique commun |
| d | l'équipe | elle organise son propre travail |
| e | RTE | il lève les obstacles entre équipes |
| f | l'équipe | celui qui fait estime |

**À retenir.** Les trois rôles du train ne s'occupent que de ce qui dépasse une équipe. Tout le reste se décide dans l'équipe.

## Exercice 2 — Calculer l'engagement d'un PI

**Difficulté : 2/5**

Un autre département d'Aurora Bank prépare son premier PI de 10 semaines, avec 4 itérations de développement. Ses 6 équipes ont pour capacités mesurées 38, 32, 28, 42, 26 et 34 points par itération. La réserve est de 15 %.

1. Calculez la capacité d'itération du train.
2. Calculez la capacité du PI.
3. Calculez l'engagement du PI, et le nombre de points que la réserve protège.

**Solution**

1. On additionne les capacités : 200 points par itération, soit environ 33 points par équipe, un ordre de grandeur plausible.
2. Quatre itérations de développement donnent $200 \times 4 = 800$ points.
3. L'engagement vaut 680 points ; la réserve protège $800 - 680 = 120$ points, pour les risques et l'intégration.

::: demonstration

**Données.** Capacités $38\,;\,32\,;\,28\,;\,42\,;\,26\,;\,34$ points par itération, $N_{\text{dev}} = 4$, $r = 0{,}15$.

**On cherche.** $C_{\text{it}}$, $C_{\text{PI}}$, l'engagement $E$ et la réserve $C_{\text{PI}} - E$.

**Raisonnement.** Démonstration directe : on applique dans l'ordre les trois formules de la règle 4.

**Étape 1, les formules.** On additionne les équipes, on multiplie par les itérations, puis on garde la part $1 - r$ :

$$C_{\text{PI}} = N_{\text{dev}} \sum_e \text{Capa}_e \qquad E = C_{\text{PI}}\,(1 - r)$$

La réserve est l'écart entre les deux :

$$C_{\text{PI}} - E = r\,C_{\text{PI}}$$

**Étape 2, les nombres.** La somme des capacités donne :

$$C_{\text{it}} = 38 + 32 + 28 + 42 + 26 + 34 = 200$$

On remplace dans les formules :

$$C_{\text{PI}} = 4 \times 200 = 800 \qquad E = 800 \times 0{,}85 = 680$$

Contrôle par la réserve : $0{,}15 \times 800 = 120$, et $800 - 680 = 120$.

**Conclusion.** La capacité d'itération vaut 200 points, la capacité du PI 800 points, l'engagement 680 points, et la réserve protège 120 points.

:::

```python run
RESERVE = 0.15
DEV_ITERATIONS = 4
capacities = [38, 32, 28, 42, 26, 34]
iteration_capacity = sum(capacities)
pi_capacity = iteration_capacity * DEV_ITERATIONS
commitment = round(pi_capacity * (1 - RESERVE))
protected = pi_capacity - commitment
print(f"capacité d'itération : {iteration_capacity} points")
print(f"capacité du PI : {pi_capacity} points")
print(f"engagement : {commitment} points, réserve : {protected} points")
```

![Dessin 7 : deux barres, capacité du PI de 800 points et engagement de 680 points, séparées par la réserve de 120 points](img/safe-ex1-engagement.svg)

**Sur le graphe.**

- **Barre bleue.** La capacité du PI : $200 \times 4 = 800$ points.
- **Barre verte.** L'engagement : $800 \times 0{,}85 = 680$ points.
- **Tireté.** La réserve de 120 points, prélevée sur la capacité.
- **Interprétation.** On ne planifie jamais au-dessus de la barre verte.

## Exercice 3 — Lire la prévisibilité et décider d'enquêter

**Difficulté : 3/5**

Le même département mesure trois PI : PI-1 engagé 680, réalisé 646 ; PI-2 engagé 680, réalisé 585 ; PI-3 engagé 700, réalisé 651. La capacité d'itération du train est de 200 points.

1. Calculez la prévisibilité des trois PI.
2. Un PI sort-il de la cible de 80 à 100 % ?
3. Traduisez le manque du PI-2 en itérations perdues. Que faut-il examiner en priorité ?

**Solution**

1. Les prévisibilités valent 95 %, 86 % et 93 %.
2. Aucun PI ne descend sous 80 %, mais le PI-2, à 86 %, est nettement le plus bas des trois.
3. Le PI-2 a manqué 95 points, soit environ une demi-itération du train. Un manque aussi concentré sur un seul PI désigne une cause précise : on examine d'abord ses dépendances et ses risques non atténués (une intégration ratée, un enabler sous-estimé).

::: demonstration

**Données.** Engagés $680\,;\,680\,;\,700$ points, réalisés $646\,;\,585\,;\,651$ points, $C_{\text{it}} = 200$ points, cible $80\ \% \le P \le 100\ \%$.

**On cherche.** Les prévisibilités $P_1$, $P_2$, $P_3$, le PI hors cible éventuel, et le manque du PI-2 en itérations.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule la prévisibilité de chaque PI, puis on la compare à la cible.

**Étape 1, les formules.** On note $F$ les points finis et $E$ les points engagés. Le manque $M$ se compte aussi en itérations, $n$ :

$$P = \frac{F}{E} \qquad M = E - F \qquad n = \frac{M}{C_{\text{it}}}$$

**Étape 2, les trois cas.** On remplace :

$$P_1 = \frac{646}{680} = 0{,}95 \qquad P_2 = \frac{585}{680} \approx 0{,}86 \qquad P_3 = \frac{651}{700} = 0{,}93$$

Les trois valeurs sont entre 0,80 et 1 : chaque PI est dans la cible. Le deuxième est le plus bas.

**Étape 3, le manque du PI-2.** On remplace :

$$M = 680 - 585 = 95 \qquad n = \frac{95}{200} = 0{,}475$$

**Conclusion.** Les prévisibilités valent 95 %, 86 % et 93 % : aucun PI ne sort de la cible, mais le PI-2 a manqué 95 points, soit environ une demi-itération ; c'est lui qu'il faut examiner.

:::

```python run
THRESHOLD = 80
ITERATION_CAPACITY = 200
committed = {"PI-1": 680, "PI-2": 680, "PI-3": 700}
achieved = {"PI-1": 646, "PI-2": 585, "PI-3": 651}
for pi in committed:
    predictability = achieved[pi] / committed[pi] * 100
    status = "dans la cible" if predictability >= THRESHOLD else "hors cible"
    print(f"{pi} : {predictability:.0f} % ({status})")
missed = committed["PI-2"] - achieved["PI-2"]
print(f"PI-2 : {missed} points manqués, soit {missed / ITERATION_CAPACITY:.3f} itération")
```

![Dessin 8 : paires de barres engagé (bleu) et réalisé (vert) pour trois PI, prévisibilités 95 %, 86 % et 93 %](img/safe-ex2-previsibilite.svg)

**Sur le graphe.**

- **Barres bleues.** Les engagements : 680, 680 puis 700 points.
- **Barres vertes.** Les réalisés : 646, 585 puis 651 points.
- **Paire du PI-2.** L'écart le plus large : $680 - 585 = 95$ points.
- **Interprétation.** La prévisibilité reste dans la cible, mais le creux du PI-2 se voit d'un coup d'œil.

## Exercice 4 — Dans quel ordre construire ?

**Difficulté : 3/5**

Le train doit construire quatre fonctions, l'une après l'autre. Le Product Management note le **coût du retard** de chacune : ce que l'on perd par semaine d'attente, en k€. Les équipes estiment sa durée, en semaines.

| Fonction | Coût du retard (k€ par semaine) | Durée (semaines) |
|---|---|---|
| A, virements | 24 | 8 |
| B, connexion par empreinte | 18 | 3 |
| C, ouverture de compte | 40 | 20 |
| D, relevés en ligne | 20 | 5 |

1. Calculer le WSJF de chaque fonction, puis les classer.
2. Un directeur veut commencer par C, « la plus importante ». Calculer le coût total du retard avec l'ordre C, A, D, B.
3. Calculer ce coût avec l'ordre du WSJF.
4. Pourquoi commencer par une petite fonction peut-il être plus rentable ?

**Solution**

1. On divise le coût du retard par la durée : A vaut $24/8 = 3$, B vaut $18/3 = 6$, C vaut $40/20 = 2$ et D vaut $20/5 = 4$. L'ordre est **B, D, A, C**.

2. Chaque fonction coûte son retard jusqu'à sa livraison. Avec C, A, D, B, elles sortent aux semaines 20, 28, 33 et 36 :

   $$40 \times 20 + 24 \times 28 + 20 \times 33 + 18 \times 36 = 2\,780 \text{ k€}$$

3. Avec B, D, A, C, elles sortent aux semaines 3, 8, 16 et 36 :

   $$18 \times 3 + 20 \times 8 + 24 \times 16 + 40 \times 36 = 2\,038 \text{ k€}$$

   On économise 742 k€, soit 27 %.

4. Une petite fonction ne fait attendre les autres que trois semaines, et elle cesse vite de coûter. La grande fait attendre tout le monde vingt semaines.

![Exercice 4 : deux ordres de construction sur 36 semaines ; C en premier coûte 2 780 k€ de retard, l'ordre B, D, A, C coûte 2 038 k€](img/safe-ex-wsjf.svg)

**Sur le graphe.**

- **En haut.** Rien ne sort avant la semaine 20.
- **En bas.** Trois fonctions sur quatre servent déjà à la semaine 16.
- **Interprétation.** Les deux ordres finissent à la même date. Seul le moment où chaque fonction commence à rapporter a changé.

## Exercice 5 — Quand cinq équipes doivent être prêtes

**Difficulté : 4/5**

Une fonction sort seulement si toutes les équipes qui y travaillent ont fini à temps. Chaque équipe y arrive 9 fois sur 10. On suppose que leurs retards n'ont pas de cause commune.

1. Quelle est la chance de sortir à temps avec 1 équipe ? Avec 2 ?
2. Écrire la chance $P$ pour $n$ équipes, si chacune réussit avec la probabilité $q$.
3. Calculer $P$ pour 5 équipes.
4. Quelle valeur de $q$ faudrait-il pour atteindre 90 % avec 5 équipes ?
5. Une autre façon de découper la fonction ne demande plus que 2 équipes. Que choisir ?

**Solution**

1. 90 % avec une équipe. Avec deux, $0{,}9 \times 0{,}9 = 0{,}81$, soit 81 %.

2. Les retards sont indépendants, donc on multiplie :

   $$P = q^n$$

3. $0{,}9^5 \approx 0{,}59$ : à peine plus d'une chance sur deux.

4. Il faut $q^5 = 0{,}90$, donc $q = 0{,}90^{1/5} \approx 0{,}979$. Chaque équipe devrait réussir 98 fois sur 100.

5. On redécoupe. Passer de 5 à 2 équipes fait monter les chances de 59 à 81 %, sans demander à personne de mieux travailler.

![Exercice 5 : chances de sortir à temps selon le nombre d'équipes ; à 90 % par équipe, elles tombent à 59 % pour cinq équipes](img/safe-ex-dependances.svg)

**Sur le graphe.**

- **Courbe orange.** Des équipes qui réussissent 9 fois sur 10.
- **Courbe verte.** Des équipes presque parfaites, à 98 %.
- **Interprétation.** Chaque dépendance retire des chances. C'est pourquoi le PI Planning les rend visibles, et pourquoi la meilleure dépendance est celle que l'on supprime.

## Exercice 6 — Le PI Planning vaut-il son prix ?

**Difficulté : 4/5**

Un train compte 60 personnes. Le PI Planning les réunit 2 jours. Un PI dure 10 semaines de 5 jours.

1. Combien de jours-homme coûte le PI Planning ? Quelle part du PI ?
2. Au dernier PI, préparé sans réunion commune, trois équipes de 10 personnes ont attendu une autre équipe pendant une itération de 2 semaines. Combien de jours-homme perdus ?
3. Combien de ces blocages faut-il éviter pour que la réunion soit rentable ?
4. Un directeur propose de la remplacer par une réunion d'une heure entre les six responsables. Que perd-on ?

**Solution**

1. $60 \times 2 = 120$ jours-homme. Le PI compte $60 \times 50 = 3\,000$ jours-homme : la réunion en prend **4 %**.

2. Une équipe bloquée perd $10 \times 10 = 100$ jours-homme. Trois blocages font **300 jours-homme**.

3. $120/100 = 1{,}2$ : il faut en éviter **deux**.

4. Les responsables ne connaissent pas tous les détails. Les dépendances se découvrent quand ceux qui feront le travail se parlent. L'heure à six coûte presque rien, mais elle laisse passer les blocages de la question 2.

Ce calcul suppose une équipe bloquée qui ne fait rien d'autre. Si elle avance sur un autre sujet, la perte est plus faible.

![Exercice 6 : la réunion coûte 120 jours-homme, un blocage 100, deux blocages 200, trois blocages 300](img/safe-ex-planning.svg)

**Sur le graphe.**

- **Trait bleu.** Le prix de la réunion.
- **Barres orange.** Le prix des blocages qu'elle évite.
- **Interprétation.** La réunion est rentable dès le deuxième blocage évité. Si un train n'a presque aucune dépendance, elle peut être raccourcie.

## Exercice 7 — Arbitrer le PI-4 (exercice pivot : décision)

**Difficulté : 5/5**

Début du PI Planning du PI-4 du portail client. Le Product Management demande 900 points de features : une nouvelle réglementation s'impose, à date fixe. La capacité du train est de 222 points par itération (équipe E renforcée). Le RTE doit proposer une option au comité.

1. Calculez l'engagement possible avec 4 itérations de développement, puis le déficit par rapport à la demande.
2. Évaluez l'option A : décaler une partie du périmètre au PI-5.
3. Évaluez l'option B : ajouter une 7e équipe de capacité 30 points par itération, prête au début du PI-4.
4. Évaluez l'option C : allonger le PI-4 à 12 semaines, soit 5 itérations de développement et 1 itération IP (encore dans la plage de 8 à 12 semaines).
5. Décidez : quelle option recommander au comité, et à quelle condition ?

**Rappel.** [Portefeuille de projets](../fil-4-pilotage/portefeuille.md) : on compare la demande à la capacité avant de promettre. S'il manque de la place, on retire, on décale ou on ajoute des moyens.

![Dessin 9 : demande de 900 points contre engagement possible de 755 points, puis trois options, décaler 145 points (755, tient), ajouter une 7e équipe (857, déficit 43), allonger le PI à 12 semaines avec 5 itérations de développement (944, marge 44), comparées au besoin de 900 points](img/safe-ex3-decision.svg)

**Solution**

1. L'engagement possible vaut 755 points ; le déficit vaut 145 points, soit 16,1 % de la demande. Le statu quo ne tient pas.
2. **Option A, décaler.** On ramène le périmètre à 755 points en décalant 145 points (environ 2 features) au PI-5. Elle tient, à condition que la réglementation ne soit pas dans la partie décalée.
3. **Option B, 7e équipe.** Elle ajoute 102 points engagés : 857 points, il manque encore 43 points. Une équipe neuve ne produit souvent que 40 à 60 % de sa capacité au premier PI : le déficit réel serait de 84 à 104 points. Seule, l'option B ne tient pas.
4. **Option C, allonger le PI.** L'engagement passe à 944 points, avec une marge de 44 points au-dessus de la demande. Coût : tout le calendrier du train glisse de 2 semaines, et la cadence fixe, qui fait la force de SAFe, est rompue une fois.
5. **Recommandation : l'option C**, la seule qui couvre la demande sans sacrifier le périmètre réglementaire. Conditions : le comité accepte de décaler de 2 semaines les PI suivants, et la date réglementaire tombe après la fin du PI allongé. Sinon, on applique l'option A au seul périmètre non réglementaire ; l'option B ne se combine qu'avec A, jamais seule.

::: demonstration

**Données.** Demande $D = 900$ points, $C_{\text{it}} = 222$ points, $r = 0{,}15$ ; 7e équipe de 30 points par itération ; PI allongé à $N_{\text{dev}} = 5$.

**On cherche.** L'engagement de chaque option, comparé à $D$.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule l'engagement sans changement, puis celui de chaque option, et on le compare à la demande.

**Étape 1, les formules.** L'engagement du train et son déficit $\delta$ face à la demande sont :

$$E = C_{\text{it}} \times N_{\text{dev}} \times (1 - r) \qquad \delta = D - E$$

Si $\delta$ est négatif, il reste une marge. Les options changent $D$ (option A), $C_{\text{it}}$ (option B) ou $N_{\text{dev}}$ (option C).

**Étape 2, sans rien changer.** On remplace, et on arrondit au point :

$$E_0 = 222 \times 4 \times 0{,}85 \approx 755 \qquad \delta_0 = 900 - 755 = 145$$

Le déficit est de $145/900 \approx 16{,}1\ \%$ de la demande.

**Cas de l'option A.** La demande est ramenée à 755 points : le déficit devient nul.

**Cas de l'option B.** La 7e équipe ajoute $30 \times 4 \times 0{,}85 = 102$ points :

$$E_B = 755 + 102 = 857 \qquad \delta_B = 900 - 857 = 43$$

**Cas de l'option C.** Le PI compte 5 itérations de développement :

$$E_C = 222 \times 5 \times 0{,}85 = 943{,}5 \approx 944 \qquad \delta_C = 900 - 944 = -44$$

**Conclusion.** L'option A tient en réduisant le périmètre, l'option B laisse un déficit de 43 points. L'option C donne 944 points pour une demande de 900, soit une marge de 44 points : on la recommande.

:::

```python run
RESERVE = 0.15
DEMAND = 900
ITERATION_CAPACITY = 222
NEW_TEAM_CAPACITY = 30
DEV_ITERATIONS = 4
LONG_PI_DEV_ITERATIONS = 5
base = round(ITERATION_CAPACITY * DEV_ITERATIONS * (1 - RESERVE))
deficit = DEMAND - base
print(f"engagement possible : {base} points, déficit : {deficit} points ({deficit / DEMAND:.1%})")
new_team = round(NEW_TEAM_CAPACITY * DEV_ITERATIONS * (1 - RESERVE))
option_b = base + new_team
print(f"option B : +{new_team} points, engagement {option_b}, déficit {DEMAND - option_b}")
for ramp_up in (0.4, 0.6):
    real = base + round(new_team * ramp_up)
    print(f"option B à {ramp_up:.0%} : engagement réel {real}, déficit {DEMAND - real}")
option_c = round(ITERATION_CAPACITY * LONG_PI_DEV_ITERATIONS * (1 - RESERVE))
print(f"option C : engagement {option_c}, marge {option_c - DEMAND}")
```

**Sur le graphe.**

- **Panneau de gauche.** La demande de 900 points dépasse l'engagement possible de 755 points : déficit de 145 points.
- **Barre A.** 755 points : elle tient parce que le besoin est réduit à 755, pas parce que la capacité augmente.
- **Barre B.** Elle s'arrête à 857, avant le pointillé rouge : il manque $900 - 857 = 43$ points.
- **Barre C.** Elle dépasse le pointillé : $944 - 900 = 44$ points de marge.
- **Interprétation.** Seule l'option C franchit la ligne du besoin sans toucher au périmètre.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. À quoi sert la dernière itération d'un PI ?
2. Un train a une capacité de 150 points par itération et 4 itérations de développement. Combien promet-il avec une réserve de 15 % ?
3. Il a promis 500 points et en a fini 430. Quelle est sa prévisibilité ? Est-elle dans la cible ?
4. Trois équipes travaillent sur le même produit. Faut-il SAFe ?
5. Cette question vient du cours Scrumban. Pourquoi ne remplit-on jamais un sprint à 100 % ?

**Solution**

1. **À intégrer, innover et préparer la suite.** C'est la marge du train. À revoir : [Règle 1](#regle-1-une-cadence-fixe-de-10-semaines-avec-une-iteration-ip).
2. **510 points.** $150 \times 4 \times 0{,}85 = 510$. À revoir : [Règle 4](#regle-4-on-n-engage-jamais-toute-la-capacite).
3. **86 %, dans la cible.** $430/500 = 0{,}86$, entre 80 et 100 %. À revoir : l'étape 4 de l'[exemple travaillé](#exemple-travaille).
4. **Non.** Jusqu'à 4 équipes, Scrum et Kanban suffisent. À revoir : [Les critiques et les alternatives](#les-critiques-et-les-alternatives).
5. **Pour absorber les urgences sans casser l'engagement.** La réserve du train joue le même rôle. À revoir : [Scrumban](scrumban.md).

## L'essentiel

- Le PI est la cadence commune du train : toutes les équipes s'engagent ensemble, toutes les 8 à 12 semaines.

  - $\boldsymbol{C_{\text{PI}} = C_{\text{it}} \times N_{\text{dev}}}$

- On n'engage jamais toute la capacité : la réserve absorbe les risques et l'intégration.

  - $\boldsymbol{E = C_{\text{PI}} \times (1 - r)}$

- La prévisibilité mesure la crédibilité du train, PI après PI, avec une cible de 80 à 100 %.

  - $\boldsymbol{P = \dfrac{\text{réalisé}}{\text{engagé}} \times 100\ \%}$

- Le PI Planning rend les dépendances visibles avant qu'elles deviennent des crises ; on chiffre le déficit avant de choisir une option.

  - $\boldsymbol{\text{déficit} = \text{demande} - E}$

- L'itération IP protège le système : innovation, dette technique, intégration et préparation du PI suivant.

  - $\boldsymbol{p_{\text{IP}} = \dfrac{1}{N} = \dfrac{1}{5} = 20\ \%}$

- Image mentale : un train. Il part à l'heure, et chaque voiture sait ce qu'elle transporte.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Synchroniser 6 équipes sur un produit | Train agile (ART) et PI (Planning Interval) de 10 semaines | Ce que la méthode représente |
| Planifier ensemble et exposer les dépendances | PI Planning (2 jours), mur par itération, ROAM | Règle 2 |
| Porter la priorisation et la technique à l'échelle | Product Management, System Architect, RTE | Règle 3 |
| Fixer un engagement fiable | $E = C_{\text{PI}} \times (1 - r)$ | Règle 4 |
| Mesurer la crédibilité du train | $P = \text{réalisé} / \text{engagé} \times 100\ \%$ | Exemple travaillé |
| Protéger l'intégration et la dette | Itération IP et PI System Demo | Règle 1 |
| Ordonner les fonctions | WSJF : coût du retard ÷ durée, le plus grand d'abord | Règle 3, exercice 4 |
| Chiffrer le risque des dépendances | chance d'une équipe, à la puissance du nombre d'équipes | Exercice 5 |
| Arbitrer un déficit entre demande et capacité | Options chiffrées : décaler, renforcer, allonger | Exercice 7 |
| Choisir entre SAFe et une alternative | LeSS, Scrum@Scale, Nexus selon la taille et la culture | Le lien dans le fil rouge |

# Ressources et liens

## Sources du cours

- [Scaled Agile, *SAFe Knowledge Base*, site officiel du cadre (en anglais)](https://framework.scaledagile.com/) : train, Planning Interval, rôles, configurations, prévisibilité.
- [Scaled Agile, *Weighted Shortest Job First* (en anglais)](https://framework.scaledagile.com/wsjf/) : coût du retard divisé par la durée du travail.

## Vidéos et liens

- [LeSS, le cadre *Large-Scale Scrum* (en français)](https://less.works/less/homepage?preferred_lang=fr)
- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
