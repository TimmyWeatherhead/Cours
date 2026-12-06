---
titre: SAFe : faire collaborer six équipes agiles sur un même produit
niveau: avance
tags: [informatique, safe, echelle]
ordre: 5
resume: Le passage de l'agilité d'une équipe à celle d'un train de 5 à 12 équipes : PI de 10 semaines, PI Planning, rôles à l'échelle (RTE, Product Management, System Architect), capacité engagée et prévisibilité, niveaux Essential, Large Solution et Portfolio — et quand ne pas choisir SAFe.
---

> **Fil rouge 2 (agilité)** · **Référentiel : Scaled Agile Framework (SAFe)** · **Vient de** : [Scrum](scrum.md), [Kanban](kanban.md) · **Sert à** : le pilotage du portefeuille de projets (fil 4, à venir)

# Ce que la méthode représente

## Le problème de terrain : six équipes, un seul produit

Prenez une grande banque — appelons-la Aurora Bank — qui refait son portail client : espace client web, application mobile, virements, onboarding. Six équipes de développement travaillent sur le même produit : quatre équipes [Scrum](scrum.md) et deux équipes [Kanban](kanban.md). Chaque équipe, prise isolément, fonctionne bien : sprints de deux semaines, backlog clair, démo en fin de sprint.

Le problème commence entre les équipes. L'équipe B a besoin d'une API que l'équipe C ne livrera que dans trois sprints ; l'équipe E découvre au sprint 4 que sa fonctionnalité dépend d'un socle technique que personne n'a budgété. Chaque équipe livre « du faiti » toutes les deux semaines, mais le produit entier ne s'intègre et ne se démontre que par accident, quand deux fonctionnalités se croisent. Le directeur produit, lui, ne peut répondre à aucune question du comité de direction au-delà de deux semaines : il n'existe aucun engagement fiable à trois mois.

Ce problème-là n'est pas un problème d'équipe, c'est un problème d'échelle : il faut une cadence commune de synchronisation, un seul backlog partagé et des rôles dont le métier est de gérer les dépendances. C'est exactement l'objet de SAFe (Scaled Agile Framework) : un cadre qui assemble des équipes Scrum et Kanban dans un « train » qui avance ensemble.

::: facile
6 équipes travaillent sur le même produit.
Une équipe attend le travail d'une autre.
Les problèmes arrivent entre les équipes.
Il faut un rythme commun pour toutes les équipes.
:::

## Le train agile et le Planning Interval

SAFe organise 5 à 12 équipes en **train agile** (ART, Agile Release Train). Le train livre sur un **Planning Interval (PI)**, anciennement Program Increment : une période fixe de 8 à 12 semaines — nous prendrons 10 semaines ici. Un PI contient des itérations de deux semaines identiques à celles de Scrum et de Kanban, plus une dernière itération spéciale, l'**IP increment** (Innovation and Planning).

Les schémas suivants résument le fonctionnement : qui porte quel rôle, comment le train se cadence, et comment les niveaux s'emboîtent.

```mermaid
flowchart TB
  POR["Portefeuille<br/>épopées et budgets"] --> PM["Product Management<br/>backlog de programme"]
  SA["System Architect<br/>vision et enablers"] -.-> PM
  PM --> EQ["6 équipes<br/>Scrum et Kanban"]
  RTE["RTE<br/>chef de train"] -.-> EQ
  EQ --> DEMO["PI System Demo<br/>fin de chaque PI"]
```

![Les trois niveaux de SAFe empilés : Portfolio (épopées, budgets Lean), Large Solution (plusieurs trains), Essential (un train, un PI, les rôles RTE, Product Management, System Architect)](img/safe-niveaux.svg)

::: facile
La méthode SAFe regroupe 5 à 12 équipes.
Ce groupe s'appelle un **train agile**.
Le train avance au même rythme.
Au début de chaque période, toutes les équipes planifient ensemble.
:::

## Trois niveaux, un seul obligatoire

SAFe se décline en trois niveaux, activés au besoin :

- **Essential** : le cœur, obligatoire. Un train, un PI, le PI Planning, les trois rôles clés. La grande majorité des organisations qui adoptent SAFe s'arrête là — c'est le cas d'Aurora Bank.
- **Large Solution** : quand deux trains ou plus construisent un même système (le canal web, le canal mobile et le socle paiements d'une même plateforme bancaire, par exemple). On ajoute un Solution Train, un Solution Management et un Solution Architect.
- **Portfolio** : on décide là quels flux de valeur financer, avec des épopées et des budgets Lean. C'est la porte d'entrée vers la gouvernance de portefeuille, traitée dans le fil 4.

> **À retenir** : SAFe ne remplace ni Scrum ni Kanban — il les met sur le même train, avec une cadence commune de synchronisation (le PI), un backlog partagé et des rôles dédiés aux dépendances inter-équipes.

::: facile
La méthode a 3 niveaux.
Le 1er niveau est obligatoire : 1 train d'équipes.
Le 2e niveau relie plusieurs trains.
Le 3e niveau choisit où mettre l'argent.
:::

# Les règles et les indicateurs

## Règle 1 — une cadence fixe de 10 semaines, avec une itération IP

Le PI existe pour prévenir un échec précis : celui d'un produit qui s'intègre trop tard. Toutes les équipes du train partagent le même calendrier : quatre itérations de développement de deux semaines, puis une itération IP de deux semaines. L'itération IP n'est pas du temps perdu : elle sert à l'innovation, à la dette technique, à l'intégration finale et à la préparation du PI suivant. C'est le tampon qui rend la démo intégrée fiable.

![Un PI de 10 semaines : deux jours de PI Planning, quatre itérations de développement de deux semaines (bleu), une itération IP verte pour innovation et dette, et le jalon PI System Demo en fin de PI](img/safe-pi.svg)

**Ce que cela représente.** Le PI est une porte de gouvernance : tous les deux mois et demi, le train montre un produit intégré qui marche, et repart avec un plan écrit. Sans itération IP, chaque équipe consomme son « dernier sprint » à intégrer dans son coin, et la démo intégrée glisse — c'est le retard caché classique des grandes organisations. Le PI System Demo en fin de PI est un jalon au sens du fil 1 : on ne traverse pas la porte sans un produit démontrable.

## Règle 2 — le PI Planning : deux jours où tout le monde planifie ensemble

Le PI Planning est l'événement central de SAFe, et l'échec qu'il prévient est celui des plans faits en silo : chaque équipe planifie seule, les dépendances n'apparaissent qu'à l'exécution. Ici, les six équipes, les Product Owners, les managers et les trois rôles à l'échelle se réunissent physiquement deux jours. Jour 1 : le Product Management présente la vision et les features priorisées ; chaque équipe brouillonne son plan itération par itération. Jour 2 : chaque équipe lit son plan devant le train, les dépendances sont négociées en direct, les risques sont classés avec la grille **ROAM** (Résolu, Owné — piloté par un nommé, Accepté, Mitigé), puis tout le monde vote sa confiance.

![Le mur du PI Planning : six lignes d'équipes, quatre colonnes d'itérations avec les points planifiés (36, 31, 26, 38, 22, 27 en itération 1…), une dépendance rouge de B vers C, et une colonne plan de confiance par équipe](img/safe-piplanning.svg)

**Ce que cela représente.** Le mur du PI Planning est une carte des engagements et des dépendances : on voit d'un coup d'œil qui livre quoi, quand, et qui attend qui. La dépendance rouge entre l'itération 2 de l'équipe B et l'itération 3 de l'équipe C est le produit le plus précieux des deux jours : elle est devenue visible avant d'être une crise. Le vote de confiance en fin de jour 2 est un capteur honnête : si les équipes votent « pas confiance », le plan est remanié le jour même, pas en cours de PI.

## Règle 3 — trois rôles pour tenir l'échelle

À six équipes, les dépendances ne se gèrent plus « naturellement ». SAFe ajoute trois rôles dont le métier est exactement cela :

- **RTE (Release Train Engineer)** : le chef de train. Il anime la cadence, tient le PI Planning, lève les obstacles inter-équipes, synchronise le train toutes les deux semaines (Scrum of Scrums). C'est un rôle de facilitation et d'escalade, pas de commandement.
- **Product Management** : il tient le backlog de programme, priorise les features (souvent avec le WSJF — coût du délai divisé par la durée), répond aux questions métier pendant le PI Planning.
- **System Architect** : il porte la vision technique et pousse les enablers — les chantiers techniques (socles, APIs, automatisation) qui ne montrent rien en démo mais sans lesquels les features ne sortiront pas.

![Le train agile (ART) : Product Management, System Architect et RTE au-dessus, un backlog de programme unique au centre, six équipes Scrum et Kanban en dessous, toutes à la même cadence de deux semaines](img/safe-art.svg)

**Ce que cela représente.** Les trois rôles dessinent une séparation nette : Product Management décide *quoi* et dans quel ordre, System Architect protège *comment* à l'échelle du produit, RTE garantit *quand* et *ensemble*. L'échec qu'ils préviennent est le classique du passage à l'échelle : six équipes alignées sur rien, chacune optimisant son sprint local au détriment du produit.

## Règle 4 — on n'engage jamais 100 % de la capacité

La capacité du train se mesure en points de story, équipe par équipe, sur les itérations passées (moyenne glissante, pas auto-déclaration). On additionne, on multiplie par le nombre d'itérations de développement, puis on retire une réserve pour les risques et l'intégration. Formellement, avec $r$ la réserve (typiquement 10 à 15 %) :

$$\text{Capacité d'itération} = \sum_{e} \text{Capa}_e$$

$$\text{Capacité PI} = \text{Capacité d'itération} \times N_{\text{itérations dev}}$$

$$\text{Engagement PI} = \text{Capacité PI} \times (1 - r)$$

L'indicateur de suivi est la **prévisibilité du PI**, mesurée à la fin de chaque PI :

$$\text{Prévisibilité} = \frac{\text{points réalisés}}{\text{points engagés}} \times 100\ \%$$

![Capacité par équipe en points de story : A 42, B 36, C 30, D 44, E 26, F 32 — soit 210 points par itération et 840 points par PI](img/safe-capacite-equipes.svg)

**Ce que cela représente.** La réserve est un couloir de sécurité : elle absorbe les risques ROAM non résolus, les dépendances qui glissent et l'intégration finale. Engager 100 % de la capacité, c'est planifier le dépassement. La prévisibilité, elle, mesure la crédibilité du train : entre 80 et 100 %, le train est fiable ; en dessous de 80 %, le plan du PI n'engage plus personne.

| Terme | Signification | Exemple de terrain (Aurora Bank) |
|---|---|---|
| ART (train agile) | 5 à 12 équipes sur un même produit, une cadence commune | Les 6 équipes du portail client |
| PI (Planning Interval) | Période fixe de 8 à 12 semaines, ici 10 | 4 itérations de 2 semaines + 1 itération IP |
| IP increment | Dernière itération du PI : innovation, dette, préparation | Migration du socle d'authentification en IP |
| PI Planning | 2 jours où le train planifie ensemble | 6 équipes, 1 mur, 1 vote de confiance |
| ROAM | Classement des risques : Résolu, Owné, Accepté, Mitigé | API paiements : risque Owné par l'équipe C |
| RTE | Chef de train : cadence, dépendances, obstacles | Anime le Scrum of Scrums bihebdomadaire |
| Product Management | Backlog de programme, priorisation des features | Arbitre virements contre onboarding au WSJF |
| System Architect | Vision technique et enablers | Socle d'authentification commun aux 6 équipes |
| Enabler | Chantier technique invisible en démo mais bloquant | API de paiement exposée à l'équipe B |
| Prévisibilité PI | Réalisé divisé par engagé, en % | 95,5 % au PI-2 (682 / 714, voir plus bas) |

# Le lien dans le fil rouge

```mermaid
flowchart TB
  SCR["Scrum<br/>1 équipe, 1 Sprint"] --> KAN["Kanban<br/>flux continu, WIP limité"]
  SCR --> SAFE["SAFe<br/>5 à 12 équipes, un PI"]
  KAN --> SAFE
  SAFE --> PORT["Portefeuille de projets<br/>fil 4 — arbitrage des budgets"]
  SAFE -.-> LESS["LeSS : 1 seul Product Backlog"]
  SAFE -.-> SPS["Scrum@Scale : modules en réseau"]
  SAFE -.-> NEX["Nexus : 3 à 9 équipes, 1 Sprint"]
```

[Scrum](scrum.md) a donné les briques : une équipe, un sprint, un backlog, une démo. [Kanban](kanban.md) a donné le flux : WIP limité, débit, temps de cycle. SAFe les assemble : les équipes gardent leurs sprints ou leur flux, et le train ajoute la couche qui manque — une cadence de synchronisation (le PI), un backlog partagé (le backlog de programme) et des rôles pour les dépendances. La limite de SAFe, c'est sa frontière : il organise la construction d'un produit, mais ne décide pas quels produits financer — c'est le travail du portefeuille de projets (fil 4), où les épopées et les budgets Lean prennent le relais des features.

## Les critiques honnêtes et les alternatives

SAFe est critiqué, et il faut le savoir avant de le choisir. Trois reproches reviennent : son poids (rôles, événements et certifications supplémentaires), le soupçon d'un « waterfall déguisé » (le plan du PI peut servir à reconduire le command-and-control), et le fait que la décision reste en haut du train — le Product Management priorise, les équipes exécutent. Les alternatives existent et sont plus légères : **LeSS** (un seul Product Backlog, un seul Product Owner, pas de rôle ajouté, jusqu'à ~8 équipes), **Scrum@Scale** (un réseau de Scrum, avec un Scrum of Scrums et un mécanisme de priorisation distinct de la mise en œuvre) et **Nexus** (3 à 9 équipes qui travaillent au même Sprint avec un Nexus Integration Team). La règle de choix est simple : en dessous de 4 équipes, Scrum et Kanban suffisent ; entre 5 et 12, un train léger se justifie — et LeSS ou Nexus méritent d'être essayés avant SAFe si la culture accepte moins de structure ; au-delà, ou dans une grande entreprise déjà portée sur la gouvernance, SAFe est souvent le passage le plus réaliste.

# Exemple travaillé

**Cas : PI-2 du portail client d'Aurora Bank.** Six équipes, PI de 10 semaines (4 itérations de développement + 1 itération IP), réserve de 15 %.

**Étape 1 — Mesurer la capacité des équipes.** On prend la moyenne des points livrés sur les trois dernières itérations de chaque équipe : A $42$, B $36$, C $30$, D $44$, E $26$, F $32$ (dessin 5). On additionne :

$$\text{Capacité d'itération} = 42 + 36 + 30 + 44 + 26 + 32 = 210 \text{ points}$$

Vérification : ordre de grandeur cohérent, 6 équipes entre 25 et 45 points chacune. ✓

**Étape 2 — Bâtir l'engagement du PI.** Le PI compte 4 itérations de développement :

$$\text{Capacité PI} = 210 \times 4 = 840 \text{ points}$$

On retire la réserve de 15 % pour les risques ROAM et l'intégration :

$$\text{Engagement PI} = 840 \times (1 - 0{,}15) = 840 \times 0{,}85 = 714 \text{ points}$$

Vérification : $840 \times 0{,}15 = 126$ et $840 - 126 = 714$. ✓ Le Product Management sélectionne donc 714 points de features — environ 12 features — et rien de plus.

**Étape 3 — Tenir le PI Planning.** Chaque équipe répartit son engagement à parts égales sur les 4 itérations, en reportant l'arrondi sur la dernière : l'équipe A place $143 / 4 = 35{,}75$, soit 36, 36, 36 et 35 points. Engagement par équipe : A 143, B 122, C 102, D 150, E 88, F 109 — total $143+122+102+150+88+109 = 714$. ✓ (C'est le mur du dessin 3.) Au cours du jour 2, une dépendance apparaît : la fonctionnalité virements de l'équipe B (itération 2) attend l'API paiements de l'équipe C (itération 3). Les deux Product Owners négocient : l'équipe C avance la livraison de l'API, et le risque résiduel est classé **Owné**, piloté par le PO de l'équipe C.

**Étape 4 — Suivre et mesurer la prévisibilité.** À la fin de chaque PI, on divise le réalisé par l'engagé. Sur trois PIs :

| PI | Engagé (points) | Réalisé (points) | Prévisibilité |
|---|---|---|---|
| PI-1 | 714 | 655 | $\approx 92\ \%$ |
| PI-2 | 714 | 682 | $95{,}5\ \%$ |
| PI-3 | 755 | 734 | $97{,}2\ \%$ |

Au PI-3, l'équipe E a renforcé son effectif (+2 développeurs) : la capacité passe de 210 à 222 points par itération, et l'engagement de 714 à $222 \times 4 \times 0{,}85 = 754{,}8$, arrondi à 755. Vérification : $655/714 = 0{,}917$ ; $682/714 = 0{,}955$ ; $734/755 = 0{,}972$. ✓

```python run
engages = {"PI-1": 714, "PI-2": 714, "PI-3": 755}
realises = {"PI-1": 655, "PI-2": 682, "PI-3": 734}
cum_e = cum_r = 0
for pi in engages:
    cum_e += engages[pi]
    cum_r += realises[pi]
    print(f"{pi} : prévisibilité {realises[pi]/engages[pi]*100:.1f} %"
          f" — cumul engagé {cum_e}, cumul réalisé {cum_r}")
```

Le script affiche les prévisibilités 91,7 %, 95,5 % et 97,2 %, et les cumuls 714/655, 1 428/1 337 et 2 183/2 071 — exactement les valeurs portées sur le graphe.

![Capacité cumulée des équipes par PI : engagement cumulé bleu (714, 1 428, 2 183, 2 938) contre réalisé cumulé vert (655, 1 337, 2 071), avec un point PI-4 en cours et l'accélération de PI-3 liée au renfort de l'équipe E](img/safe-cumul-pi.svg)

**Sur le graphe.** Chaque point bleu se lit en multipliant l'engagement du PI par le rang du PI : PI-2, $714 + 714 = 1\,428$ ; PI-3, $1\,428 + 755 = 2\,183$. Les points verts additionnent les réalisés : $655 + 682 = 1\,337$ ; $1\,337 + 734 = 2\,071$. L'écart vertical entre les deux courbes — $1\,428 - 1\,337 = 91$ points au PI-2, soit moins d'une demi-itération — est le retard cumulé du train : il se resserre de PI en PI ($2\,183 - 2\,071 = 112$ points, mais sur un engagement plus grand), signe que la prévisibilité progresse plus vite que le retard ne s'accumule. La pente plus forte à partir du PI-3 traduit le renfort de l'équipe E, calculé à l'étape 4. Le point creux du PI-4 est un réalisé provisoire à mi-PI : $2\,320 - 2\,071 = 249$ points confirmés depuis le début du PI-4, sur un engagement de 755 — la courbe verte rattrapera la bleue si la prévisibilité du PI-4 tient.

# Pièges classiques

> **Piège classique** : engager 100 % de la capacité parce que « la direction veut du plein ». L'échec est mécanique : sans réserve, chaque risque ROAM non résolu devient du retard planifié. Contre-exemple chiffré : un train voisin engage $840$ points (0 % de réserve) au lieu de $714$ ; deux dépendances glissent d'une itération, le réalisé tombe à $590$ points, soit une prévisibilité de $590/840 = 70\ \%$ — pire qu'avant « l'optimisation ».

> **Piège n°2** : transformer le plan du PI en contrat figé, et le PI Planning en mise en scène d'un planning Gantt déjà écrit. Conséquence : les équipes « planifient » ce qu'on leur a demandé, le vote de confiance devient une formalité, et la prévisibilité de façade masque un débit de features réel en baisse. Détection : si 100 % des objectifs d'équipe sont « atteints » mais que la PI System Demo montre peu de valeur intégrée, le plan était une comptabilité, pas un engagement.

> **Piège n°3** : déployer SAFe pour réparer des équipes qui ne maîtrisent pas Scrum ni Kanban. L'échelle amplifie le dysfonctionnement : six équipes sans définition de done produisent six fois plus de travail non intégré, et le train sature en dette technique dès le premier IP. Contre-exemple chiffré : les deux équipes Kanban sans limite de WIP voient leur temps de cycle tripler (de 5 à 15 jours) pendant le PI, car les demandes inter-équipes du train s'accumulent sans couloir de capacité.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Calculer l'engagement d'un PI

Un autre département d'Aurora Bank prépare son premier PI de 10 semaines : 6 équipes, capacités mesurées de 38, 32, 28, 42, 26 et 34 points par itération, 4 itérations de développement, réserve de 15 %.

1. Calculez la capacité d'itération du train.
2. Calculez la capacité brute du PI.
3. Calculez l'engagement du PI, et le nombre de points que la réserve protège.

**Solution.**

1. On additionne les capacités mesurées : $38 + 32 + 28 + 42 + 26 + 34 = 200$ points par itération. ✓ (Vérification : $200 / 6 \approx 33$ points par équipe, ordre de grandeur plausible.)
2. Quatre itérations de développement : $200 \times 4 = 800$ points.
3. On retire la réserve :

$$\text{Engagement} = 800 \times (1 - 0{,}15) = 680 \text{ points}$$

La réserve protège $800 - 680 = 120$ points, soit exactement $800 \times 0{,}15 = 120$. ✓ C'est le couloir de sécurité qui absorbera les risques ROAM et l'intégration finale.

![Correction de l'exercice 1 : deux barres, capacité brute de 800 points et engagement de 680 points, séparées par la réserve de 120 points](img/safe-ex1-engagement.svg)

**Sur le graphe.** La barre bleue monte à $800 \times 0{,}24 = 192$ pixels au-dessus de la ligne zéro, la verte à $680 \times 0{,}24 = 163{,}2$ ; l'écart de $192 - 163{,}2 = 28{,}8$ pixels correspond aux 120 points de réserve, dont le tireté matérialise le prélèvement. On ne planifie jamais au-dessus de la barre verte.

## Exercice 2 — Lire la prévisibilité et décider d'investiguer

Le même département mesure trois PIs : PI-1 engagé 680, réalisé 646 ; PI-2 engagé 680, réalisé 585 ; PI-3 engagé 700, réalisé 651. La capacité d'itération du train est de 200 points.

1. Calculez la prévisibilité des trois PIs.
2. Quel PI sort de la zone de fiabilité (80–100 %) ?
3. Traduisez le manquement du PI-2 en itérations perdues. Que faut-il investiguer en priorité ?

**Solution.**

1. On applique la formule à chaque PI : $646/680 = 0{,}95$, soit 95 % ; $585/680 = 0{,}860$, soit 86 % ; $651/700 = 0{,}93$, soit 93 %. ✓
2. Aucun ne descend sous 80 %, mais le PI-2 (86 %) est le point bas net des trois.
3. Le PI-2 a manqué $680 - 585 = 95$ points, soit $95/200 = 0{,}475$, environ une demi-itération du train. On investigue d'abord les dépendances et les risques non mitigés de ce PI-là — avec 95 points perdus sur un seul PI, la cause est concentrée (une intégration ratée ou un enabler sous-estimé), pas dispersée.

![Correction de l'exercice 2 : paires de barres engagé (bleu) et réalisé (vert) pour trois PIs, prévisibilités 95 %, 86 % et 93 %](img/safe-ex2-previsibilite.svg)

**Sur le graphe.** Les barres bleues valent $680 \times 0{,}3125 = 212{,}5$ pixels de haut (PI-1 et PI-2) et $700 \times 0{,}3125 = 218{,}75$ (PI-3) ; les barres vertes valent $646 \times 0{,}3125 = 201{,}9$, $585 \times 0{,}3125 = 182{,}8$ et $651 \times 0{,}3125 = 203{,}4$. L'écart le plus large entre paire bleue et verte — $212{,}5 - 182{,}8 = 29{,}7$ pixels au PI-2 — est le repère visuel des 95 points manquants calculés à la question 3.

## Exercice 3 — Arbitrer le PI-4 (exercice pivot : décision)

Début du PI Planning du PI-4 du portail client. Le Product Management demande 900 points de features — une nouvelle réglementation s'impose, avec une date fixe. La capacité du train est montée à 222 points par itération (équipe E renforcée), soit un engagement possible de $222 \times 4 \times 0{,}85 = 755$ points. Le RTE doit proposer une option au comité.

1. Quantifiez le déficit entre la demande et l'engagement possible.
2. Évaluez l'option A : décaler une partie du périmètre au PI-5.
3. Évaluez l'option B : ajouter une 7e équipe de capacité 30 points par itération (prête au début du PI-4).
4. Évaluez l'option C : allonger le PI-4 à 6 itérations de développement (12 semaines, encore dans la norme SAFe).
5. Décidez : quelle option recommander au comité, et à quelle condition ?

![Situation de l'exercice 3 : demande de 900 points contre engagement possible de 755 points, puis trois options — décaler 145 points (755, tient), ajouter une 7e équipe (857, déficit 43), allonger le PI à 6 itérations (944, marge 44) — comparées au besoin de 900 points](img/safe-ex3-decision.svg)

**Solution.**

1. On soustrait : $900 - 755 = 145$ points de déficit, soit $145/900 = 16{,}1\ \%$ de la demande. Le statu quo ne tient pas. ✓
2. **Option A — décaler.** On ramène le périmètre à 755 points : le déficit disparaît ($755 - 755 = 0$), en décalant $145$ points (16 % de la demande, environ 2 features) au PI-5. Coût : la réglementation exigée à date fixe ne doit pas être dans le périmètre décalé. ✓
3. **Option B — 7e équipe.** Gain brut : $30 \times 4 = 120$ points ; engagé : $120 \times 0{,}85 = 102$. Nouvel engagement : $755 + 102 = 857$ points. Il manque encore $900 - 857 = 43$ points. En pratique c'est pire : une équipe neuve produit souvent 40 à 60 % de sa capacité nominale au premier PI, soit 40 à 60 points réels au lieu de 102. L'option B, seule, ne tient pas. ✗
4. **Option C — allonger le PI.** Cinq itérations de développement : $222 \times 5 = 1\,110$ points bruts, engagé $1\,110 \times 0{,}85 = 943{,}5$, arrondi à 944 points. Marge au-dessus du besoin : $944 - 900 = 44$ points. Coût : la synchronisation du train glisse d'un mois — les PIs suivants doivent être recales. ✓
5. **Décision recommandée : l'option C**, parce qu'elle est la seule qui couvre la demande sans sacrifier le périmètre réglementaire, avec une marge de 44 points qui reste dans la pratique de la réserve. Condition : obtenir du comité le report des autres PIs d'un mois, et vérifier que l'itération IP supplémentaire préserve l'intégration finale. Si la date fixe interdit aussi le recalage, la seule issue est l'option A appliquée strictement au non-réglementaire (145 points décalés) — l'option B se combine éventuellement avec A, jamais seule.

**Sur le graphe.** Le déficit se lit en pixels : à l'échelle du panneau droit ($0{,}41$ pixel par point), la demande de 900 points trace le pointillé rouge à $490 + 900 \times 0{,}41 = 859$ pixels. La barre de l'option A s'arrête à $490 + 755 \times 0{,}41 \approx 800$ — avant le pointillé, mais le besoin lui-même est réduit à 755 : l'option tient par le périmètre, pas par la capacité. La barre B s'arrête à $490 + 857 \times 0{,}41 \approx 841$, donc $859 - 841 = 18$ pixels avant le besoin : les 43 points de déficit restants. La barre C dépasse le pointillé de $877 - 859 = 18$ pixels, soit la marge de 44 points calculée à la question 4.

# Ce qu'il faut retenir

- Le PI est la cadence de synchronisation du train : toutes les équipes s'engagent ensemble, toutes les 8 à 12 semaines.

  - $\boldsymbol{\text{Capacité PI} = \text{Capa}_{\text{itér}} \times N_{\text{itérations dev}}}$

- On n'engage jamais toute la capacité : la réserve absorbe les risques ROAM et l'intégration.

  - $\boldsymbol{\text{Engagement PI} = \text{Capacité PI} \times (1 - r)}$

- La prévisibilité mesure la crédibilité du train, PI après PI.

  - $\boldsymbol{\text{Prévisibilité} = \dfrac{\text{points réalisés}}{\text{points engagés}} \times 100\ \%}$

- Le PI Planning rend les dépendances visibles avant qu'elles deviennent des crises ; le vote de confiance est un capteur, pas une formalité.

  - $\boldsymbol{\text{Déficit} = \text{demande} - \text{engagement}}$

- L'itération IP protège le système : innovation, dette technique, intégration et préparation du PI suivant.

- SAFe brille de 5 à 12 équipes sur un même produit ; en dessous, Scrum et Kanban suffisent ; pour la décision de financement, il faut passer au portefeuille (fil 4) — et LeSS, Scrum@Scale ou Nexus sont des alternatives plus légères à évaluer d'abord.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Synchroniser 6 équipes sur un produit | Train agile (ART) + PI de 10 semaines | Ce que la méthode représente |
| Planifier ensemble et exposer les dépendances | PI Planning (2 jours), mur par itération, ROAM | Règle 2 |
| Porter la priorisation et la technique à l'échelle | Product Management, System Architect, RTE | Règle 3 |
| Fixer un engagement fiable | $\text{Engagement} = \text{Capacité PI} \times (1 - r)$ | Règle 4 |
| Mesurer la crédibilité du train | $\text{Prévisibilité} = \text{réalisé} / \text{engagé} \times 100\ \%$ | Exemple travaillé |
| Protéger l'intégration et la dette | Itération IP + PI System Demo | Règle 1 |
| Arbitrer un déficit demande/capacité | Options chiffrées : décaler, renforcer, allonger | Exercice 3 |
| Choisir entre SAFe et une alternative | LeSS, Scrum@Scale, Nexus selon la taille et la culture | Le lien dans le fil rouge |

# Ressources et liens

- [SAFe en français — présentation du cadre (YouTube)](https://www.youtube.com/results?search_query=SAFe+scaled+agile+framework+expliqu%C3%A9+fran%C3%A7ais)
- [PI Planning — retours d'expérience concrets (YouTube)](https://www.youtube.com/results?search_query=SAFe+PI+planning+retour+d%27exp%C3%A9rience)
- [SAFe vs LeSS vs Scrum@Scale vs Nexus (YouTube)](https://www.youtube.com/results?search_query=SAFe+vs+LeSS+vs+Nexus+vs+Scrum+at+Scale)
- [Guide officiel SAFe — scaledagileframework.com](https://scaledagileframework.com)
- [State of Agile Report — adoption et retours du terrain](https://digital.ai/state-of-agile)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
