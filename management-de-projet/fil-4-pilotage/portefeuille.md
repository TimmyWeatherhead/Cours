---
titre: Portefeuille de projets : choisir et arrêter avec des chiffres
niveau: intermediaire
classe: BAC+2
tags: [industrie, portefeuille, gouvernance]
ordre: 4
resume: Au niveau du portefeuille, la ressource rare n'est plus le budget mais la capacité (chefs de projet, jours-homme). On note les candidats (valeur stratégique, ROI, urgence, risque), on fixe un seuil d'entrée, on remplit la capacité, on arrête à chiffres ce qui dérape, et on agrège CPI et SPI de tous les projets en un tableau de bord.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Référentiel : Standard for Portfolio Management (PMI)** · **Vient de** : [EVM — valeur acquise](evm.md) · [Risques et incertitudes](risques.md) · **Sert à** : [Approches hybrides](hybrides.md) · [OKR et pilotage stratégique](okr.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 17 juin 2021), 2e et 3e années au BO spécial n° 4 du 26 mai 2022 · ressource R4.07 « Organisation et pilotage industriel » et, dans le parcours Management de process industriel, R4.MPI.12 « Management » ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025) et ISO 21502:2020

# Ce que la méthode représente

## Le problème : huit dossiers pour une seule capacité

L'EVM a donné au chef de projet des chiffres pour piloter *un* projet : CPI, SPI, EAC. Mais il n'est pas seul à vouloir des ressources.

Dans l'usine de composants automobiles qui sert de terrain à ce chapitre, le comité d'investissement reçoit huit dossiers candidats : nouvelle ligne de conditionnement, robotisation de la palettisation, traçabilité numérique, produit export…

- **Offre.** Six chefs de projet sont disponibles, soit une capacité de 2 400 jours-homme (j-h) sur l'année.
- **Demande.** Les dossiers au-dessus du seuil demandent 3 120 j-h : même avec un budget illimité, il manque 720 j-h.

Le comité ne peut pas tout faire : il doit choisir, ordonner, et parfois arrêter un projet déjà lancé.

C'est le rôle du management de portefeuille : appliquer à l'entreprise la discipline de décision chiffrée que l'EVM applique au projet. La ressource rare n'y est plus l'argent mais la capacité : les chefs de projet, les bureaux d'études, les fenêtres d'arrêt machine.

Six projets financés à moitié ne livrent rien ; un projet financé à 100 % livre.

```mermaid
flowchart TB
    V["Vivier<br/>32 idées"] --> N["Notation pondérée<br/>8 dossiers chiffrés"]
    N --> S{"Seuil d'entrée<br/>S ≥ 3,00 ?"}
    S -->|"non : 2 dossiers"| X["Retour au vivier<br/>ou archivage"]
    S -->|"oui : 6 dossiers"| C{"Capacité<br/>2 400 j-h ?"}
    C -->|"5 dossiers"| P["Portefeuille admis<br/>2 360 j-h"]
    C -->|"1 dossier : 720 j-h de trop"| W["Pipeline<br/>G, 760 j-h"]
    P --> R["Revue périodique<br/>CPI et SPI agrégés"]
    R -->|"kill : le coût passé<br/>ne décide pas"| K["Arrêt, capacité libérée"]
    R --> P
```

![Dessin 1 : entonnoir du vivier au portefeuille, 32 idées, 8 dossiers notés, 6 au-dessus du seuil 3,00, 5 admis dans la capacité de 2 400 j-h, G reportée au pipeline](img/portefeuille-entonnoir.svg)

**Sur le schéma.**

- **Notation.** Elle transforme une idée en dossier chiffré : 32 idées, 8 dossiers.
- **Seuil.** Il écarte les dossiers trop faibles : $S \geq 3{,}00$ en laisse 6.
- **Capacité.** Elle tranche entre les derniers candidats : 5 admis, pour $2\,360 \leq 2\,400$ j-h.
- **Interprétation.** Tout dossier éliminé reste au vivier : il ressortira au prochain arbitrage, chiffré à nouveau.

::: facile
8 projets demandent du temps.
L'entreprise a trop peu de personnes pour tout faire.
Il faut choisir les projets.
C'est le rôle du **portefeuille**.
:::

## Projet, programme, portefeuille : trois échelons de décision

Trois mots souvent confondus désignent trois niveaux de décision.

- **Projet.** L'unité de base : un périmètre, un chef, un budget, un plan.
- **Programme.** Un groupe de projets liés par un même objectif. Ici, « conditionnement », « palettisation » et « traçabilité » concourent au même chantier « Atelier du futur » et partagent des interfaces : les piloter séparément créerait des incohérences.
- **Portefeuille.** L'ensemble des projets et programmes que l'organisation finance : c'est lui qu'on arbitre.

Un projet peut réussir et rester une erreur de portefeuille. Livré dans les temps et au budget, il a peut-être consommé la capacité qu'il fallait à un projet bien plus rentable.

![Dessin 2 : le portefeuille (5 projets, 2 360 j-h, 3 500 k€) contient le programme « Atelier du futur » (A, E, C : 1 400 j-h) et deux projets isolés B et D ; G attend dans le vivier](img/portefeuille-hierarchie.svg)

::: facile
Un **projet** a un chef, un budget et un plan.
Un **programme** regroupe des projets liés.
Un **portefeuille** regroupe tous les projets de l'entreprise.
:::

## L'arbitrage en trois temps : noter, filtrer, capaciter

Le processus du comité tient en trois temps, chacun avec sa règle détaillée dans la section suivante.

- **Noter.** Chaque dossier candidat reçoit un score pondéré sur des critères communs, pour que les dossiers deviennent comparables.
- **Filtrer.** Un seuil d'entrée écarte les scores insuffisants ; la capacité arbitre entre les dossiers qui restent.
- **Suivre et arrêter.** Les projets admis sont pilotés avec l'EVM du fil, agrégés en un tableau de bord ; ceux qui dérapent passent devant une décision d'arrêt chiffrée.

> **À retenir** : le portefeuille se pilote comme un projet se pilote, avec des chiffres — mais la contrainte qui tranche est la capacité (jours-homme disponibles), pas seulement le budget.

::: facile
On choisit en 3 temps.
1. On donne une note à chaque projet.
2. On retire les projets sous une note minimale.
3. On garde les projets qui tiennent dans le temps disponible.
:::

## Ce que l'arbitrage chiffré ne sait pas faire

Un score pondéré n'est pas une vérité. L'arbitrage chiffré prépare la décision, il ne remplace pas le débat qui l'accompagne, pour trois raisons.

- **Les poids sont un choix.** Toute organisation finit par trouver les notes qui font passer ses dossiers préférés.
- **Le remplissage est une heuristique.** Admettre par score décroissant peut passer à côté d'une combinaison meilleure, comme on le verra avec le projet G.
- **Les jours-homme masquent les compétences.** 400 jours d'un spécialiste en automatisme ne remplacent pas 400 jours d'un généraliste.

::: facile
Une note est un choix humain.
Elle reste discutable.
La direction garde la décision finale.
:::

# Les règles et les indicateurs

## Règle 1 — La capacité est la contrainte première

Cette règle prévient l'échec de terrain le plus courant du portefeuille : le « oui » à tous les dossiers. Chaque dossier est bon pris isolément, chaque sponsor est persuasif, et la somme des engagements dépasse en silence ce que les équipes peuvent porter.

On vérifie donc la capacité avant toute admission, en jours-homme, comme on vérifie un budget en euros :

$$C = 6\ \text{ chefs} \times 400\ \text{ j} = 2\,400\ \text{ j-h}$$

$$620 + 540 + 480 + 420 + 300 + 760 = 3\,120\ \text{ j-h}$$

Les six dossiers au-dessus du seuil demandent 3 120 j-h pour 2 400 disponibles : il manque $3\,120 - 2\,400 = 720\ \text{ j-h}$, soit 30 % de la capacité. Aucun calcul de rentabilité ne rattrape cela : au moins un dossier ne rentrera pas.

![Dessin 3 : barre empilée des charges des six dossiers (A 620, B 540, E 480, D 420, C 300, G 760 j-h) totalisant 3 120 j-h, traversée par la ligne de capacité 2 400 j-h ; dépassement 720 j-h](img/portefeuille-capacite.svg)

**Sur le graphe.**

- **Demande.** La barre empilée : $620 + 540 + 480 + 420 + 300 + 760 = 3\,120$ j-h.
- **Offre.** La ligne rouge : $C = 2\,400$ j-h.
- **Dépassement.** $3\,120 - 2\,400 = 720$ j-h ne peuvent pas être financés en charge humaine, quel que soit le budget.
- **Interprétation.** La vérification est refaite à chaque comité, sur la capacité *restante* : un dossier admis au printemps a consommé de la capacité que l'automne n'a plus.

## Règle 2 — La notation pondérée crée un langage commun

Cette règle prévient l'arbitrage aux impressions, où chaque décideur défend « son » dossier avec les arguments qui l'arrangent. Chaque dossier est noté de 1 à 5 sur quatre critères fixés par le comité — valeur stratégique, ROI, urgence, maîtrise du risque — puis les notes sont pondérées et sommées :

$$S = \sum_i p_i \times n_i$$

Les poids du comité valent ici : 0,35 pour la valeur stratégique, 0,30 pour le ROI, 0,20 pour l'urgence, 0,15 pour la maîtrise du risque. Le tableau donne les notes de chaque dossier, sa charge et son score :

| Projet | Stratégique (0,35) | ROI (0,30) | Urgence (0,20) | Risque maîtrisé (0,15) | Charge (j-h) | Score |
|---|---|---|---|---|---|---|
| A — ligne de conditionnement | 5 | 4 | 5 | 2 | 620 | **4,25** |
| B — automatisation soudure | 4 | 4 | 3 | 3 | 540 | **3,65** |
| E — robotisation palettisation | 4 | 5 | 2 | 2 | 480 | **3,60** |
| D — extension stockage | 3 | 3 | 4 | 4 | 420 | **3,35** |
| C — traçabilité numérique | 4 | 3 | 2 | 4 | 300 | **3,30** |
| G — produit export | 5 | 3 | 1 | 1 | 760 | **3,00** |
| F — GMAO maintenance | 2 | 3 | 3 | 5 | 180 | 2,95 |
| H — rénovation bureaux | 1 | 1 | 2 | 5 | 90 | 1,80 |

Le calcul du score de A, à titre de vérification :

$$S_A = 5 \times 0{,}35 + 4 \times 0{,}30 + 5 \times 0{,}20 + 2 \times 0{,}15 = 4{,}25$$

![Dessin 4 : barres horizontales des huit scores, de A (4,25) à H (1,80), avec la pointillée du seuil d'entrée à 3,00 ; F (2,95) et H (1,80) sont en dessous, G (3,00) est à la limite](img/portefeuille-score.svg)

**Sur le graphe.**

- **Barres.** Chaque barre est la somme pondérée des quatre notes d'un dossier, par exemple $S_A = 4{,}25$.
- **Pointillée.** Le seuil d'entrée : $S \geq 3{,}00$.
- **Interprétation.** Le classement reste discutable, et c'est son intérêt : la discussion porte sur des poids et des notes argumentées, plus sur des sympathies.

## Règle 3 — La matrice valeur / risque complète le score

Cette règle prévient l'effet « boîte noire » du score : un chiffre unique cache la forme du risque. Le comité place donc chaque dossier sur un plan à deux axes.

- **Ordonnée.** La valeur actualisée attendue, en k€.
- **Abscisse.** Le risque perçu, de 1 (faible) à 5 (élevé). Il vaut 6 moins la note de maîtrise du risque : une maîtrise de 5 donne un risque perçu de 1.
- **Seuils.** Valeur 700 k€ et risque 2,5 partagent le plan en quatre quadrants.

| Projet | Valeur (k€) | Risque perçu | Position | Quadrant |
|---|---|---|---|---|
| A | 1 400 | 4 | (4 ; 1 400) | Paris stratégiques |
| B | 900 | 3 | (3 ; 900) | Paris stratégiques |
| E | 1 200 | 4 | (4 ; 1 200) | Paris stratégiques |
| G | 2 100 | 5 | (5 ; 2 100) | Paris stratégiques |
| C | 750 | 2 | (2 ; 750) | Priorités |
| D | 550 | 2 | (2 ; 550) | Remplissage |
| F | 380 | 1 | (1 ; 380) | Remplissage |
| H | 120 | 1 | (1 ; 120) | Remplissage |

![Dessin 5 : matrice valeur / risque, quatre quadrants délimités par risque 2,5 et valeur 700 k€ ; les huit projets positionnés, C seul en priorité, A B E G en paris stratégiques, D F H en remplissage, quadrant « à tuer » vide](img/portefeuille-matrice.svg)

**Sur le graphe.**

- **Priorités, en haut à gauche.** Valeur forte, risque faible. Un seul dossier, C : $750 > 700$ et $2 < 2{,}5$.
- **Paris stratégiques, en haut à droite.** Forte valeur, mais un risque à porter : c'est là que vivent les projets qui font l'avenir (A, B, E, G).
- **Remplissage, en bas à gauche.** Petite valeur, faible risque : utile pour occuper la capacité résiduelle (D, F, H).
- **Interprétation.** Le quadrant bas-droite (peu de valeur, beaucoup de risque) doit rester vide. Le comité le vérifie à chaque revue, car c'est là que se logent les projets à arrêter.

## Règle 4 — Le seuil d'entrée et le kill : le coût passé ne décide pas

Le **seuil d'entrée** fixe la note minimale pour prétendre au portefeuille : ici 3,00. Il filtre les dossiers trop faibles avant même la discussion de capacité.

L'**arrêt** (kill) est son pendant en cours de route : un projet lancé qui dérape est réévalué avec les mêmes chiffres. Arrêter est une décision normale, pas un aveu d'échec.

La règle centrale tient en une phrase : **seuls les flux futurs comptent**. L'argent déjà dépensé est un coût irrécupérable (*sunk cost*) : il est perdu dans tous les scénarios, donc il n'entre dans aucun calcul de comparaison.

Le cas du projet S, rénovation d'une ligne de vernis, lancé il y a huit mois : AC = 380 k€ déjà engagés, EV = 190 k€ seulement, BAC = 620 k€. Le CPI vaut :

$$\text{CPI} = \frac{\text{EV}}{\text{AC}} = \frac{190}{380} = 0{,}50 \qquad \text{EAC} = \frac{620}{0{,}50} = 1\,240\ \text{ k€}$$

Entre-temps, le marché du vernis s'est effondré : la valeur attendue du projet est réestimée à 500 k€. Le reste à dépenser vaut $1\,240 - 380 = 860\ \text{ k€}$. On compare les soldes futurs des deux issues :

$$\text{Solde}_{\text{continuer}} = 500 - 860 = -360\ \text{ k€}$$

$$\text{Solde}_{\text{arrêter}} = -40 + 90 = +50\ \text{ k€}$$

Arrêter coûte 40 k€ de fermeture et rapporte 90 k€ de revente du matériel. L'écart vaut $50 - (-360) = 410$ k€ en faveur de l'arrêt, plus 480 j-h de capacité libérés.

Vue globale, pour vérification : continuer donne $500 - 1\,240 = -740$ k€, arrêter donne $-380 - 40 + 90 = -330$ k€. On retrouve le même écart de 410 k€ : les 380 k€ passés s'annulent dans la comparaison.

![Dessin 6 : barre du projet S, 380 k€ déjà dépensés et 860 k€ de reste à dépenser pour un EAC de 1 240 k€ contre une valeur réestimée de 500 k€ ; à droite, les soldes futurs −360 k€ (continuer) et +50 k€ (arrêter)](img/portefeuille-seuil-kill.svg)

**Sur le graphe.**

- **Barre grise.** Les 380 k€ passés, communs aux deux branches, restent en dehors des soldes comparés.
- **Ligne verte.** La valeur réestimée (500 k€), loin sous le bout de la barre : $\text{EAC} = 1\,240$ k€.
- **Interprétation.** Chaque euro encore dépensé achète moins d'un euro de valeur : $500 / 860 \approx 0{,}58$.

## Règle 5 — Agréger les CPI et les SPI au niveau du portefeuille

Cette règle prolonge l'EVM du fil : ce que le CPI dit d'un projet, le comité veut le dire de l'ensemble. On agrège les valeurs acquises et les coûts réels de tous les projets, en pondérant par les montants — un euro est un euro, qu'il vienne d'un gros projet ou d'un petit :

$$\text{CPI}_{\text{port}} = \frac{\sum_i \text{EV}_i}{\sum_i \text{AC}_i} = \frac{\sum_i \text{CPI}_i \times \text{AC}_i}{\sum_i \text{AC}_i}$$

Cinq mois après l'arbitrage, les cinq projets admis donnent ce tableau de bord :

| Projet | BAC (k€) | PV (k€) | EV (k€) | AC (k€) | CPI | SPI |
|---|---|---|---|---|---|---|
| A | 1 200 | 690 | 660 | 660 | 1,00 | 0,96 |
| B | 800 | 500 | 400 | 480 | 0,83 | 0,80 |
| E | 950 | 455 | 500 | 475 | 1,05 | 1,10 |
| D | 300 | 150 | 130 | 160 | 0,81 | 0,87 |
| C | 250 | 125 | 120 | 130 | 0,92 | 0,96 |
| **Portefeuille** | **3 500** | **1 920** | **1 810** | **1 905** | **0,95** | **0,94** |

$$\text{CPI}_{\text{port}} = \frac{1\,810}{1\,905} = 0{,}95 \qquad \text{SPI}_{\text{port}} = \frac{1\,810}{1\,920} = 0{,}94$$

La moyenne simple des cinq CPI vaut $(1{,}00 + 0{,}83 + 1{,}05 + 0{,}81 + 0{,}92)/5 \approx 0{,}92$. Elle est plus mauvaise que le vrai rendement, parce qu'elle fait peser le petit projet D (BAC 300) autant que A (BAC 1 200).

L'agrégation pondérée est la seule correcte pour un portefeuille. Le coût final prévisible s'en déduit :

$$\text{EAC}_{\text{port}} = \frac{\sum_i \text{BAC}_i}{\text{CPI}_{\text{port}}} = \frac{3\,500}{0{,}95} \approx 3\,684\ \text{ k€}$$

soit un dépassement prévu d'environ 184 k€, visible cinq mois avant les fins de projets.

![Dessin 7 : tableau de bord du portefeuille, cinq lignes de projets avec BAC, PV, EV, AC, CPI, SPI et feux vert orange rouge ; ligne de total CPI 0,95 et SPI 0,94 ; EAC portefeuille 3 684 k€ contre 3 500 k€](img/portefeuille-dashboard.svg)

**Sur le graphe.**

- **Lignes.** Le tableau de bord est la courbe en S de l'EVM vue d'en haut : une ligne par projet, une ligne pour l'ensemble.
- **Feux.** Vert si l'indice est au-dessus de 0,95, rouge s'il est sous 0,85 : $\text{CPI}_B \approx 0{,}83$ et $\text{CPI}_D \approx 0{,}81$ sont rouges.
- **Interprétation.** Les feux désignent les dossiers de l'ordre du jour de la revue : B et D, candidats au plan de rattrapage ou à l'arrêt.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Portefeuille | Ensemble des projets et programmes financés | 5 projets admis, 2 360 j-h |
| Programme | Groupe de projets liés par un même objectif | « Atelier du futur » : A + E + C |
| Vivier | Réserve des idées et dossiers en attente | 32 idées au 1er janvier |
| Pipeline | File ordonnée des dossiers prêts à entrer | G en tête, 760 j-h |
| Capacité | Charge que l'organisation peut porter | 6 chefs × 400 j = 2 400 j-h |
| Score pondéré | $S = \sum_i p_i \times n_i$, notes de 1 à 5 | A : 4,25 |
| Seuil d'entrée | Score minimal pour prétendre au portefeuille | 3,00 |
| Kill | Arrêt anticipé d'un projet en cours | S : −330 k€ plutôt que −740 |
| Sunk cost | Coût déjà engagé, irrécupérable | 380 k€ de S, communs aux deux branches |
| $\text{CPI}_{\text{port}}$ | $\sum \text{EV}_i / \sum \text{AC}_i$ sur tous les projets | 1 810 / 1 905 = 0,95 |
| $\text{SPI}_{\text{port}}$ | $\sum \text{EV}_i / \sum \text{PV}_i$ | 1 810 / 1 920 = 0,94 |
| $\text{EAC}_{\text{port}}$ | $\sum \text{BAC}_i / \text{CPI}_{\text{port}}$ | 3 500 / 0,95 ≈ 3 684 k€ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["EVM<br/>CPI, SPI, EAC<br/>projet par projet"] --> P["Portefeuille<br/>notation, seuil,<br/>capacité, kill"]
    P --> H["Approches hybrides<br/>choisir le mode<br/>de pilotage par lot"]
    P --> G["Gouvernance d'entreprise<br/>stratégie →<br/>investissements"]
```

Le portefeuille est l'extension directe de l'[EVM](evm.md). L'EVM donnait des chiffres pour *un* projet ; le portefeuille les réutilise à deux fins.

- **En amont, il chiffre l'entrée.** Un dossier qui entre au portefeuille apporte son plan en lots chiffrés, donc ses futures courbes PV et EV.
- **En aval, il chiffre la vie.** Les CPI et SPI agrégés disent si le portefeuille entier rend ce qu'il promet ; un CPI de projet à 0,50 devient l'argument d'un arrêt.

Sans l'EVM, l'arbitrage resterait une revue d'impressions. Sans le portefeuille, l'EVM optimiserait des projets que l'entreprise n'aurait peut-être jamais dû lancer.

Vers l'aval, ce maillon ouvre les deux derniers du fil.

- **Approches hybrides.** Si le comité sait trancher entre projets avec des chiffres, il sait aussi trancher, dans un projet, entre les lots à piloter en prédictif et ceux à piloter en flux.
- **Gouvernance d'entreprise.** Le comité d'investissement est déjà une petite gouvernance, avec ses poids votés, son seuil et son tableau de bord ; les [OKR](okr.md) la relient à la stratégie et au budget annuel.

# Exemple travaillé

**Le cas** : le comité d'investissement de l'usine arbitre ses huit dossiers candidats. Capacité : 6 chefs de projet × 400 j = 2 400 j-h. Seuil d'entrée : 3,00. Les notes, charges et valeurs sont celles des règles 2 et 3.

**Étape 1 — Poser la capacité.** La contrainte se formule avant toute discussion de projet : 2 400 j-h disponibles. La somme des huit dossiers vaut 3 390 j-h — le « oui » à tout est physiquement impossible, ce qui donne au comité son rôle. ✓

**Étape 2 — Noter les huit dossiers.** Chaque dossier reçoit ses quatre notes, pondérées par les poids du comité. Le calcul du score de E, pour vérification :

$$S_E = 4 \times 0{,}35 + 5 \times 0{,}30 + 2 \times 0{,}20 + 2 \times 0{,}15 = 3{,}60$$

Le classement complet : A 4,25 ; B 3,65 ; E 3,60 ; D 3,35 ; C 3,30 ; G 3,00 ; F 2,95 ; H 1,80.

**Étape 3 — Appliquer le seuil.** F (2,95) et H (1,80) passent sous le seuil : ils retournent au vivier avec les manques chiffrés. Restent six candidats pour 3 120 j-h — plus que la capacité.

**Étape 4 — Remplir la capacité par score décroissant.** On admet dans l'ordre du classement tant que la somme des charges tient :

```python run
# Comité d'investissement : notation pondérée, classement, capacité
criterion_weights = {"strat": 0.35, "roi": 0.30, "urg": 0.20, "risque": 0.15}
cutoff = 3.00
capacity = 2400

# (nom, stratégique, ROI, urgence, risque maîtrisé, charge j-h, valeur k€)
candidate_projects = [
    ("A — conditionnement", 5, 4, 5, 2, 620, 1400),
    ("B — soudure",         4, 4, 3, 3, 540,  900),
    ("C — traçabilité",     4, 3, 2, 4, 300,  750),
    ("D — stockage",        3, 3, 4, 4, 420,  550),
    ("E — palettisation",   4, 5, 2, 2, 480, 1200),
    ("F — GMAO",            2, 3, 3, 5, 180,  380),
    ("G — produit export",  5, 3, 1, 1, 760, 2100),
    ("H — bureaux",         1, 1, 2, 5,  90,  120),
]

candidates = []
for name, s, r, u, k, load, project_value in candidate_projects:
    score = s*criterion_weights["strat"] + r*criterion_weights["roi"] + u*criterion_weights["urg"] + k*criterion_weights["risque"]
    candidates.append((name, round(score, 2), load, project_value))

candidates.sort(key=lambda c: -c[1])
print(f"{'Projet':<22}{'Score':>6}   {'Charge':>7}{'Valeur':>8}")
for name, score, load, project_value in candidates:
    verdict = "passe le seuil" if score >= cutoff else "SOUS LE SEUIL"
    print(f"{name:<22}{score:>6.2f}   {load:>5} j-h {project_value:>5} k€  {verdict}")

print("\nRemplissage de la capacité (2 400 j-h) par score décroissant :")
cumulative = 0
for name, score, load, project_value in candidates:
    if score < cutoff:
        continue
    if cumulative + load <= capacity:
        cumulative += load
        print(f"  admis   {name:<22} +{load:>3} j-h  cumul {cumulative:>4} j-h")
    else:
        print(f"  reporte {name:<22} +{load:>3} j-h  cumul {cumulative+load:>4} j-h > {capacity}")
print(f"\nCharge retenue : {cumulative} j-h / 2 400, marge {capacity-cumulative} j-h")
```

Le programme affiche le classement de l'étape 2 et écarte F et H. Il admet ensuite A (620 j-h), B (540), E (480), D (420) et C (300) : cumul 2 360 j-h, marge 40 j-h. G (760 j-h) ferait passer le cumul à 3 120 : elle est reportée en tête du pipeline.

Le comité teste l'alternative : échanger C et D (720 j-h, valeur 1 300 k€) contre G (760 j-h, valeur 2 100 k€) remplit exactement les 2 400 j-h. Mais ce serait sacrifier deux dossiers solides à un dossier de risque perçu 5 et d'urgence 1.

Il garde donc la règle, admet A, B, E, D et C, et met G en tête du pipeline, avec un travail chiffré sur son risque (découpage en deux phases).

![Dessin 8 : remplissage de la capacité, barres de charge dans l'ordre des scores A, B, E, D, C jusqu'à 2 360 j-h, marge 40 j-h ; G (760 j-h) porterait le cumul à 3 120 j-h et est reportée](img/portefeuille-selection.svg)

**Sur le graphe.**

- **Cumul.** Les cinq premières barres s'empilent sous la ligne de capacité : $620 + 540 + 480 + 420 + 300 = 2\,360$ j-h.
- **Marge.** $2\,400 - 2\,360 = 40$ j-h.
- **Barre de G.** Posée après C, elle monterait à $2\,360 + 760 = 3\,120$ j-h.
- **Interprétation.** Le dépassement, $3\,120 - 2\,400 = 720$ j-h, est exactement ce qui renvoie G au pipeline.

**Étape 5 — Cinq mois plus tard : piloter l'ensemble.** Les cinq projets admis sont en cours. Le tableau de bord de la règle 5 donne $\text{CPI}_{\text{port}} \approx 0{,}95$ et $\text{SPI}_{\text{port}} \approx 0{,}94$.

Le portefeuille rend 5 % de moins que prévu sur chaque euro. L'EAC projeté (3 684 k€ pour 3 500 k€ de budgets) annonce 184 k€ de dépassement.

Les feux rouges de B et D mettent ces deux projets à l'ordre du jour de la revue, avec la question de l'arrêt (règle 4 et exercice 3). L'arbitrage du début d'année et la valeur acquise du milieu d'année se lisent sur la même page.

# Pièges classiques

> **Piège classique** : dire oui à tous les dossiers. Huit projets admis, c'est 3 390 j-h de charges pour 2 400 disponibles, soit 141 % de la capacité.
>
> Chaque chef de projet porte alors 565 j-h pour 400 disponibles, et tous les projets glissent ensemble : le portefeuille ne livre rien à l'heure.
>
> Moyen de détection : la somme des charges restantes est recopiée en tête de l'ordre du jour de chaque comité ; si elle dépasse la capacité, quelqu'un doit sortir.

> **Piège n°2** : modifier les poids jusqu'à ce que le résultat convienne. Un dossier noté (2 ; 2 ; 5 ; 3) vaut $2 \times 0{,}35 + 2 \times 0{,}30 + 5 \times 0{,}20 + 3 \times 0{,}15 = 2{,}75$ avec les poids du comité : sous le seuil.
>
> Avec des poids « rééquilibrés » (0,25 ; 0,30 ; 0,40 ; 0,05) qui gonflent l'urgence, il vaut $0{,}50 + 0{,}60 + 2{,}00 + 0{,}15 = 3{,}25$ : il passe.
>
> Moyen de détection : les poids sont votés en début d'année et figés. Toute modification en cours d'année, et à plus forte raison entre deux notations d'un même dossier, annule l'arbitrage.

> **Piège n°3** : laisser le coût passé décider de l'arrêt. « On a déjà mis 380 k€ dans S, on ne peut pas s'arrêter maintenant » : cet argument conduit à dépenser encore 860 k€ pour une valeur de 500 k€.
>
> Au global, on perd 740 k€ au lieu de 330 k€ en arrêtant : la fidélité aux dépenses passées coûte 410 k€.
>
> Moyen de détection : tout dossier de revue qui argumente avec la colonne « déjà dépensé ». Les chiffres présentés doivent être les flux futurs, et eux seuls.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Noter un nouveau candidat

Un neuvième dossier arrive au comité : T, des capteurs connectés (IoT) pour la maintenance prédictive. Notes : valeur stratégique 3, ROI 4, urgence 5, maîtrise du risque 2. Charge estimée : 520 j-h, valeur attendue 800 k€.

1. Calculez le score pondéré de T avec les poids du comité (0,35 ; 0,30 ; 0,20 ; 0,15). Passe-t-il le seuil de 3,00 ?
2. Quel critère rapporterait le plus d'être amélioré d'un point ?
3. Le comité rééquilibre les poids : urgence 0,20 → 0,10, maîtrise 0,15 → 0,25. Recalculez le score et concluez.

**Solution.**

1. On multiplie chaque note par son poids et on fait la somme :

$$S_T = 3 \times 0{,}35 + 4 \times 0{,}30 + 5 \times 0{,}20 + 2 \times 0{,}15 = 3{,}55$$

Comme $3{,}55 \geq 3{,}00$, T entre au vivier, entre E (3,60) et D (3,35) au classement.

2. Un point de plus sur un critère ajoute exactement le poids de ce critère au score. Le critère stratégique (0,35) rapporte donc le plus, devant le ROI (0,30), l'urgence (0,20) et la maîtrise (0,15).

3. Avec les nouveaux poids :

$$S'_T = 3 \times 0{,}35 + 4 \times 0{,}30 + 5 \times 0{,}10 + 2 \times 0{,}25 = 3{,}25$$

Mêmes notes, score en baisse de 0,30 : T glisse derrière C (3,30). Les poids sont un choix de gouvernance, pas une mesure : changer les poids change le classement, ils doivent donc être votés et figés.

::: demonstration

**Données.** Notes $n = (3\,;\,4\,;\,5\,;\,2)$, poids $p = (0{,}35\,;\,0{,}30\,;\,0{,}20\,;\,0{,}15)$ puis $p' = (0{,}35\,;\,0{,}30\,;\,0{,}10\,;\,0{,}25)$.

**On cherche.** Les scores $S_T$ et $S'_T$, et l'effet d'un point de plus sur un critère.

**Raisonnement.** Démonstration directe : on applique la définition du score pondéré $S = \sum_i p_i \times n_i$.

On calcule chaque produit avec les poids du comité :

$$S_T = 1{,}05 + 1{,}20 + 1{,}00 + 0{,}30 = 3{,}55$$

Si la note $n_k$ augmente de 1, seul le terme $p_k \times n_k$ change :

$$p_k \times (n_k + 1) - p_k \times n_k = p_k$$

Le plus grand poids est celui du critère stratégique, $p_1 = 0{,}35$.

Avec les poids rééquilibrés, seuls les deux derniers produits changent :

$$S'_T = 1{,}05 + 1{,}20 + 0{,}50 + 0{,}50 = 3{,}25$$

**Conclusion.** $S_T = 3{,}55$ puis $S'_T = 3{,}25$ : T passe le seuil dans les deux cas, mais perd 0,30 point et sa place devant C.

:::

```python run
marks = (3, 4, 5, 2)
committee_weights = (0.35, 0.30, 0.20, 0.15)
rebalanced_weights = (0.35, 0.30, 0.10, 0.25)
THRESHOLD = 3.00


def score(weights):
    return sum(p * n for p, n in zip(weights, marks))


for label, weights in (("poids du comité", committee_weights),
                       ("poids rééquilibrés", rebalanced_weights)):
    s = score(weights)
    print(f"{label} : S = {s:.2f} (seuil {'passé' if s >= THRESHOLD else 'manqué'})")
```

![Exercice 1 : score de T en barres empilées, 3,55 avec les poids du comité et 3,25 avec les poids rééquilibrés, seuil 3,00 franchi dans les deux cas](img/portefeuille-exo1-graphe.svg)

**Sur le graphe.**

- **Tranches communes.** Les deux colonnes partagent les mêmes tranches stratégique (1,05) et ROI (1,20).
- **Tranches qui bougent.** L'urgence perd $1{,}00 - 0{,}50 = 0{,}50$ point et la maîtrise gagne $0{,}50 - 0{,}30 = 0{,}20$ point.
- **Calcul.** Le haut de colonne descend : $3{,}55 - 0{,}50 + 0{,}20 = 3{,}25$.
- **Interprétation.** Les deux colonnes restent au-dessus du seuil : T entre au vivier dans les deux gouvernances, mais pas à la même place.

## Exercice 2 — Agréger les CPI d'un portefeuille

Un portefeuille de quatre sous-projets est pointé :

| Sous-projet | BAC (k€) | PV (k€) | EV (k€) | AC (k€) |
|---|---|---|---|---|
| P1 | 900 | 500 | 450 | 500 |
| P2 | 600 | 340 | 330 | 300 |
| P3 | 400 | 215 | 190 | 200 |
| P4 | 100 | 65 | 55 | 70 |

1. Calculez le CPI de chaque sous-projet.
2. Calculez le CPI pondéré du portefeuille et comparez-le à la moyenne simple des CPI.
3. Calculez l'EAC du portefeuille et le dépassement prévu.

**Solution.**

1. $\text{CPI}_1 = 450/500 = 0{,}90$ ; $\text{CPI}_2 = 330/300 = 1{,}10$ ; $\text{CPI}_3 = 190/200 = 0{,}95$ ; $\text{CPI}_4 = 55/70 \approx 0{,}79$.

2. Les totaux valent $\sum \text{EV} = 1\,025$ k€ et $\sum \text{AC} = 1\,070$ k€ :

$$\text{CPI}_{\text{port}} = \frac{1\,025}{1\,070} \approx 0{,}96$$

La moyenne simple vaut $(0{,}90 + 1{,}10 + 0{,}95 + 0{,}79)/4 \approx 0{,}93$. Elle est plus mauvaise que l'agrégat, car elle fait peser P4 (BAC 100 k€, CPI 0,79) autant que P1 (BAC 900 k€). Le vrai rendement en euros du portefeuille est 0,96.

3. Le budget total vaut $\sum \text{BAC} = 2\,000$ k€ :

$$\text{EAC}_{\text{port}} = \frac{2\,000}{0{,}958} \approx 2\,088\ \text{ k€}$$

Le dépassement prévu est d'environ 88 k€, si les rendements se maintiennent.

::: demonstration

**Données.** Les EV, AC et BAC des quatre sous-projets.

**On cherche.** Le CPI du portefeuille et son EAC.

**Raisonnement.** Démonstration directe : on écrit le CPI du portefeuille comme le rapport des sommes, puis on le compare à la moyenne simple.

On somme les valeurs acquises :

$$\sum \text{EV}_i = 450 + 330 + 190 + 55 = 1\,025$$

On somme les coûts réels :

$$\sum \text{AC}_i = 500 + 300 + 200 + 70 = 1\,070$$

Le CPI du portefeuille est le rapport des deux sommes :

$$\text{CPI}_{\text{port}} = \frac{1\,025}{1\,070} \approx 0{,}958$$

Chaque $\text{EV}_i$ s'écrit $\text{CPI}_i \times \text{AC}_i$, donc ce rapport est une moyenne des $\text{CPI}_i$ pondérée par les $\text{AC}_i$ :

$$\text{CPI}_{\text{port}} = \frac{\sum_i \text{CPI}_i \times \text{AC}_i}{\sum_i \text{AC}_i}$$

On projette enfin le budget total au rendement constaté :

$$\text{EAC}_{\text{port}} = \frac{2\,000}{0{,}958} \approx 2\,088$$

**Conclusion.** $\text{CPI}_{\text{port}} \approx 0{,}96$, contre 0,93 en moyenne simple ; l'EAC vaut environ 2 088 k€, soit 88 k€ de dépassement.

:::

```python run
projects = {"P1": (900, 450, 500), "P2": (600, 330, 300),
            "P3": (400, 190, 200), "P4": (100, 55, 70)}   # BAC, EV, AC
for name, (bac, ev, ac) in projects.items():
    print(f"{name} : CPI = {ev / ac:.2f}")
total_bac = sum(b for b, _, _ in projects.values())
total_ev = sum(e for _, e, _ in projects.values())
total_ac = sum(a for _, _, a in projects.values())
cpi_port = total_ev / total_ac
simple_mean = sum(e / a for _, e, a in projects.values()) / len(projects)
print(f"CPI portefeuille = {total_ev}/{total_ac} = {cpi_port:.2f} ; moyenne simple = {simple_mean:.2f}")
print(f"EAC = {total_bac / cpi_port:.0f} k€ ; dépassement = {total_bac / cpi_port - total_bac:.0f} k€")
```

![Exercice 2 : barres des CPI des quatre sous-projets (0,90 ; 1,10 ; 0,95 ; 0,79), la pointillée verte du CPI pondéré (0,96) au-dessus de la pointillée orange de la moyenne simple (0,93)](img/portefeuille-exo2-graphe.svg)

**Sur le graphe.**

- **Pointillée verte.** Le CPI pondéré : $1\,025 / 1\,070 \approx 0{,}96$.
- **Pointillée orange.** La moyenne simple, $0{,}93$, plus basse.
- **Interprétation.** La moyenne simple surestime la dérive, parce que la petite barre rouge de P4 compte autant que la grande barre de P1. La position relative des deux pointillées dit si le portefeuille est plus sain que sa réputation.

## Exercice 3 — Arrêter ou continuer le projet R (exercice pivot : décision)

Le projet R, une nouvelle ligne d'emballage export, est en cours depuis six mois. BAC = 750 k€, charge planifiée 1 100 j-h dont 570 consommés. Au pointage : EV = 260 k€, AC = 465 k€.

Le client vient de reporter son besoin d'un an : la valeur attendue retombe à 600 k€. Un dossier T (capteurs IoT, 520 j-h, 800 k€) attend au vivier.

1. Calculez CPI, EAC et ETC de R.
2. Calculez le solde futur de « continuer » et celui d'« arrêter » (fermeture 50 k€, revente du matériel 120 k€). Où placez-vous les 465 k€ déjà dépensés ?
3. Décidez : continuer, arrêter, ou renégocier ? Appuyez la décision sur le TCPI et sur la capacité libérée.

![Exercice 3 : le projet R (BAC 750 k€, 465 k€ déjà dépensés, CPI 0,56) face à ses deux issues — continuer (−876 k€ puis +600 k€, solde −276 k€) ou arrêter (−50 k€ puis +120 k€, solde +70 k€)](img/portefeuille-exo3-decision.svg)

**Solution.**

1. Le rendement constaté est mauvais :

$$\text{CPI} = \frac{260}{465} \approx 0{,}56 \qquad \text{EAC} = 750 \times \frac{465}{260} \approx 1\,341\ \text{ k€}$$

$$\text{ETC} = 1\,341 - 465 \approx 876\ \text{ k€}$$

2. Les 465 k€ sont un coût irrécupérable : ils sont perdus dans les deux scénarios, donc ils ne figurent dans aucun solde futur. On compare les flux à venir :

$$\text{Solde}_{\text{continuer}} = 600 - 876 = -276\ \text{ k€}$$

$$\text{Solde}_{\text{arrêter}} = -50 + 120 = +70\ \text{ k€}$$

3. L'écart vaut $70 - (-276) = 346$ k€ en faveur de l'arrêt. L'arrêt libère aussi $1\,100 - 570 = 530$ j-h, de quoi faire entrer T (520 j-h) du vivier.

La contre-épreuve par le TCPI : finir R au budget exigerait

$$\text{TCPI} = \frac{750 - 260}{750 - 465} = \frac{490}{285} \approx 1{,}72$$

C'est un rendement futur de 1,72, là où le projet en fait 0,56 : irréaliste.

**Décision : arrêter R** et réinvestir la capacité dans T. On consigne au comité que les 465 k€ engagés n'ont joué aucun rôle dans le calcul : c'est la preuve que la décision est prise sur les flux futurs.

::: demonstration

**Données.** BAC = 750, EV = 260, AC = 465, valeur $V = 600$, fermeture 50, revente 120 (en k€).

**On cherche.** L'écart entre les deux soldes, et la preuve qu'il ne dépend pas des 465 k€ passés.

**Raisonnement.** Démonstration directe : on calcule les soldes globaux, passé compris, et on montre que le passé s'élimine dans la différence.

On projette le coût final à CPI constant :

$$\text{EAC} = \text{BAC} \times \frac{\text{AC}}{\text{EV}} = 750 \times \frac{465}{260} \approx 1\,341$$

Le solde global de « continuer » retranche tout le coût final de la valeur :

$$G_c = V - \text{EAC} = 600 - 1\,341 = -741$$

Le solde global d'« arrêter » compte le passé, la fermeture et la revente :

$$G_a = -\text{AC} - 50 + 120 = -465 - 50 + 120 = -395$$

On fait la différence ; le terme $\text{AC}$ figure dans les deux soldes et s'élimine :

$$G_a - G_c = -395 - (-741) = 346$$

On retrouve l'écart des soldes futurs :

$$70 - (-276) = 346$$

**Conclusion.** Arrêter R vaut 346 k€ de mieux que continuer, quel que soit le montant déjà dépensé : le coût passé ne décide pas.

:::

```python run
bac, ev, ac, value = 750, 260, 465, 600
closing, resale = 50, 120
planned_load, used_load = 1100, 570
eac = bac * ac / ev
etc = eac - ac
keep_going, stop = value - etc, -closing + resale
print(f"CPI = {ev / ac:.2f} ; EAC = {eac:.0f} k€ ; ETC = {etc:.0f} k€")
print(f"solde continuer = {keep_going:.0f} k€ ; solde arrêter = {stop:+.0f} k€")
print(f"écart = {stop - keep_going:.0f} k€ ; capacité libérée = {planned_load - used_load} j-h")
print(f"TCPI = {(bac - ev) / (bac - ac):.2f}")
```

**Sur le graphe.**

- **Tronc commun.** Les deux branches partent du même projet et du même passé (465 k€).
- **Continuer.** La branche accumule $-876$ k€ de dépense pour $+600$ k€ de valeur, et s'enfonce à $-276$ k€.
- **Arrêter.** La branche se referme sur $+70$ k€.
- **Interprétation.** La distance entre les deux soldes, 346 k€, est le prix de l'attachement au passé si l'on choisissait de continuer.

# Ce qu'il faut retenir

- La capacité se vérifie avant le budget : sans jours-homme disponibles, aucun dossier ne peut entrer.

  - $\boldsymbol{\sum_i \text{charge}_i \le C_{\text{disponible}}}$

- Le score pondéré rend les dossiers comparables et la discussion chiffrée.

  - $\boldsymbol{S = \sum_i p_i \times n_i}$

- Le seuil d'entrée filtre, la capacité tranche : on admet par score décroissant tant que la charge tient.

  - $\boldsymbol{S \ge S_{\text{seuil}} \ \text{ et } \ \sum \text{charges} \le C}$

- Au niveau du portefeuille, les indices EVM s'agrègent en pondérant par les montants, jamais par une moyenne simple.

  - $\boldsymbol{\text{CPI}_{\text{port}} = \sum_i \text{EV}_i \, / \, \sum_i \text{AC}_i}$

  - $\boldsymbol{\text{SPI}_{\text{port}} = \sum_i \text{EV}_i \, / \, \sum_i \text{PV}_i}$

- Le coût final prévisible du portefeuille prolonge les rendements constatés.

  - $\boldsymbol{\text{EAC}_{\text{port}} = \sum_i \text{BAC}_i \, / \, \text{CPI}_{\text{port}}}$

- Le kill se décide sur les flux futurs : le coût passé est un sunk cost, commun à toutes les branches.

  - $\boldsymbol{\text{Solde}_{\text{arrêter}} - \text{Solde}_{\text{continuer}} > 0 \ \Rightarrow\ \text{kill}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir ce que l'organisation peut porter | Capacité : 6 chefs × 400 j = 2 400 j-h | Règle 1 |
| Comparer des dossiers hétérogènes | Score pondéré $S = \sum_i p_i n_i$ | Règle 2 |
| Écarter les dossiers trop faibles | Seuil d'entrée (ici 3,00) | Règle 2 |
| Voir la forme du risque, pas seulement le total | Matrice valeur / risque, 4 quadrants | Règle 3 |
| Trancher entre les derniers candidats | Remplissage par score décroissant | Exemple travaillé |
| Arrêter un projet qui dérape | Soldes futurs, sunk cost exclu | Règle 4 |
| Piloter l'ensemble avec l'EVM | $\text{CPI}_{\text{port}}$, $\text{SPI}_{\text{port}}$, $\text{EAC}_{\text{port}}$ | Règle 5 |
| Repérer les projets à mettre à l'ordre du jour | Tableau de bord avec feux | Règle 5 |
| Garder la crédibilité de l'arbitrage | Poids votés et figés, seuil stable | Piège n°2 |

# Ressources et liens

- [Gestion de portefeuille de projets (PPM) expliquée](https://www.youtube.com/results?search_query=gestion+de+portefeuille+de+projets+ppm+expliqu%C3%A9)
- [Project Portfolio Management — sélection et priorisation](https://www.youtube.com/results?search_query=project+portfolio+management+project+selection+prioritization)
- [Matrice valeur / risque et arbitrage d'investissements](https://www.youtube.com/results?search_query=matrice+risque+valeur+priorisation+projets+investissement)
- [Coût irrécupérable et décisions d'arrêt (sunk cost)](https://www.youtube.com/results?search_query=sunk+cost+fallacy+project+decision+fran%C3%A7ais)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
