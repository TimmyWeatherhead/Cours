---
id: Timmy-MGT-PRE-PMBO-001
titre: PMBOK : la boîte à outils complète du chef de projet
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [transversal, pmbok, referentiel]
ordre: 6
resume: Le PMBOK est le livre de référence de la gestion de projet. Le cours montre comment s'en servir comme liste de contrôle, comment calculer une réserve d'argent pour les risques et comment lire un point d'avancement.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Vient de** : [Waterfall et chemin critique](waterfall-chemin-critique.md), [PRINCE2](prince2.md), [Stage-Gate](stage-gate.md) · **Sert à** : [Parties prenantes](parties-prenantes.md), [Valeur acquise](../fil-4-pilotage/evm.md), [Portefeuille de projets](../fil-4-pilotage/portefeuille.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025) et ISO 21502:2020

**À la fin de ce cours, vous saurez :**

- dire si un projet est en retard ou trop cher avec trois nombres (exercice 1) ;
- calculer une réserve pour les risques et dire qui peut la dépenser (exercice 2) ;
- prévoir le coût final d'un projet et le comparer au budget (exercices 3 et 4) ;
- remettre une réserve à jour et choisir quoi faire quand elle se vide (exercices 5 et 6) ;
- calculer la probabilité qu'une réserve suffise (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Un livre de référence, pas une méthode

Le **PMBOK Guide** est publié par le PMI (*Project Management Institute*), une association de chefs de projet. Son nom veut dire « corpus des connaissances en management de projet ».

Il ressemble à un dictionnaire. On ne lit pas un dictionnaire de A à Z pour écrire une lettre : on y cherche le mot dont on a besoin. De la même façon, on ne « fait » pas du PMBOK. On y cherche un outil, un mot commun, une chose que l'on aurait oubliée.

| | PMBOK | [PRINCE2](prince2.md) | [Scrum](../fil-2-agilite/scrum.md) |
|---|---|---|---|
| Nature | livre de référence | méthode | cadre de travail |
| Ce qu'il dit | ce qui existe, et à quoi cela sert | qui décide, quand, avec quelles preuves | comment une équipe avance par cycles courts |
| Ce qu'il laisse libre | le choix des outils | l'adaptation à la taille du projet | la façon de fabriquer |

La version en vigueur est la **8e édition**, parue en novembre 2025. Elle sert aussi de base à un examen professionnel, la certification PMP.

::: facile
Un livre réunit les connaissances en gestion de projet (PMBOK).
Il sert comme un **dictionnaire**.
Il donne des mots communs et des outils.
Il ne dit pas quoi faire chaque matin.
:::

## Cinq groupes d'actions, à chaque phase

Le guide range le travail du chef de projet en cinq **domaines de focalisation** :

1. démarrer ;
2. planifier ;
3. exécuter ;
4. surveiller ;
5. clôturer.

Les anciennes éditions les appelaient « groupes de processus ». L'erreur courante est de les prendre pour les phases du projet. En fait, **on refait les cinq dans chaque phase**.

```mermaid
flowchart TB
    D["Démarrer<br/>qui est responsable ?"] --> P["Planifier<br/>tâches, dates, budget"]
    P --> E["Exécuter<br/>le travail de la phase"]
    E --> C["Surveiller<br/>prévu contre réel"]
    C -->|"écart"| P
    C -->|"travail terminé"| CL["Clôturer<br/>accepter et faire le bilan"]
    CL -->|"phase suivante"| D
```

![Les 5 domaines de focalisation (démarrage, planification, exécution, surveillance et maîtrise, clôture) croisés avec les 4 phases du projet d'usine : chaque colonne contient les cinq, de la charte du projet à la levée des réserves](img/pmbok-matrice.svg)

**Sur le schéma.**

- **Colonnes.** Les quatre phases de la modernisation d'usine du [cycle de vie](cycle-de-vie.md).
- **Lignes.** Les cinq groupes d'actions.
- **Interprétation.** La ligne « démarrage » est remplie quatre fois. Une phase qui commence sans responsable nommé ni budget est une phase sans démarrage.

La **charte** est le document du démarrage. Elle nomme le chef de projet, fixe l'objectif et dit ce qu'il a le droit de dépenser.

::: facile
Le guide décrit 5 groupes d'actions.
Démarrer, planifier, exécuter, surveiller, clôturer.
On refait les 5 à chaque phase.
:::

## Sept choses à regarder tout le temps

Le guide donne aussi sept **domaines de performance**. Ce sont sept questions à se poser pendant tout le projet :

| Domaine | Question | Réponse dans l'usine du cours |
|---|---|---|
| Gouvernance | Qui décide ? | le chef de projet engage seul jusqu'à 20 k€ |
| Périmètre | Que livre-t-on ? | 5 lots, et une liste de ce qui est exclu |
| Échéancier | Quand, et avec quelle marge ? | chemin critique de 22 semaines |
| Finances | Combien, et pour quel travail fait ? | coût et avancement mesurés chaque mois |
| Parties prenantes | Qui peut aider ou bloquer ? | 14 acteurs, dont 3 à voir souvent |
| Ressources | Qui et quoi faut-il ? | équipe, machines, achats |
| Risques | Que peut-il arriver ? | 5 risques chiffrés et une réserve |

![Les 7 domaines de performance du PMBOK, 8e édition, autour du projet : gouvernance, périmètre, échéancier, finances, parties prenantes, ressources, risques, chacun avec sa question](img/pmbok-roue-domaines.svg)

**Sur le schéma.**

- **Au centre.** Le projet.
- **Autour.** Les sept domaines, sans ordre entre eux.
- **Interprétation.** Un projet peut aller bien sur six domaines et échouer à cause du septième. C'est une liste de contrôle, comme celle d'un pilote avant le décollage.

> **À retenir** : 5 groupes d'actions que l'on refait à chaque phase, 7 domaines que l'on surveille tout le temps.

::: facile
Le guide regarde le projet sous 7 angles.
Par exemple : l'argent, les dates, les personnes, les risques.
On vérifie les 7, même quand tout va bien.
:::

## Quand le PMBOK aide, quand il gêne

| Situation | Le PMBOK… | Quoi faire |
|---|---|---|
| Plusieurs entreprises travaillent ensemble | **aide** : tout le monde emploie les mêmes mots | fixer le vocabulaire au départ |
| Contrôler un projet qui va mal | **aide** : les 7 domaines montrent l'oubli | une question par domaine |
| Petit projet de quelques semaines | **gêne** si l'on remplit tous les documents | garder une charte d'une page et une liste de risques |
| Savoir qui décide à la fin d'une étape | **ne suffit pas** | [PRINCE2](prince2.md) |
| Organiser le travail de chaque jour | **ne suffit pas** | [Scrum](../fil-2-agilite/scrum.md) ou [Kanban](../fil-2-agilite/kanban.md) |

::: facile
Le guide aide à ne rien oublier.
Il aide à parler avec les mêmes mots.
Il faut choisir les outils utiles.
Un petit projet n'a pas besoin de tous les documents.
:::

# Les règles et les indicateurs

## Règle 1 : mesurer le travail fait, pas l'argent dépensé

Cette règle évite la phrase « on a dépensé la moitié du budget, donc on en est à la moitié ». Pour chaque point d'avancement, on compare trois montants :

- **PV**, la valeur prévue : le budget du travail qui **devait** être fait à cette date ;
- **EV**, la valeur acquise : le budget du travail **déjà** fait ;
- **AC**, le coût réel : ce que ce travail a coûté.

Deux divisions suffisent pour lire l'état du projet :

$$\text{CPI} = \frac{\text{EV}}{\text{AC}} \qquad \text{SPI} = \frac{\text{EV}}{\text{PV}}$$

Le **CPI** est l'indice de coût. Le **SPI** est l'indice de délai. En dessous de 1, cela va mal.

Notons **BAC** le budget des travaux complets. Si le rendement reste le même jusqu'à la fin, le coût final estimé, noté **EAC**, est :

$$\text{EAC} = \frac{\text{BAC}}{\text{CPI}}$$

**Ce que cela représente.**

- **Données.** On devait faire pour 50 k€ de travail. On en a fait pour 40 k€, et cela a coûté 50 k€. Le budget complet est de 200 k€.
- **Résultat.** $\text{CPI} = 40/50 = 0{,}8$, $\text{SPI} = 40/50 = 0{,}8$ et $\text{EAC} = 200/0{,}8 = 250$ k€.
- **Interprétation.** Chaque euro dépensé ne produit que 0,80 € de travail. Si rien ne change, le projet coûtera 50 k€ de trop.

Le cours [Valeur acquise](../fil-4-pilotage/evm.md) détaille cette méthode.

## Règle 2 : donner un prix à chaque risque

Cette règle évite le projet qui découvre ses problèmes sans argent pour les régler. Pour chaque risque connu, on estime sa probabilité $p$ et son coût $I$ s'il arrive. Sa **valeur monétaire espérée**, ou EMV, est :

$$\text{EMV} = p \times I$$

La **réserve pour imprévus** est la somme des EMV de tous les risques connus :

$$R = p_1 \times I_1 + p_2 \times I_2 + \dots + p_n \times I_n$$

**Ce que cela représente.**

- **Données.** Un retard de livraison a une probabilité de 0,25 et coûterait 160 k€.
- **Résultat.** $\text{EMV} = 0{,}25 \times 160 = 40$ k€.
- **Interprétation.** Ce risque ne coûtera jamais 40 k€ : ce sera 0 ou 160. Les 40 k€ sont une moyenne, utile quand on additionne plusieurs risques.

## Règle 3 : séparer deux réserves

Cette règle évite de dépenser sans le dire l'argent de la direction. Le projet a deux réserves, avec deux propriétaires :

- **la réserve pour imprévus** paie les risques connus, écrits dans la liste. Le chef de projet la dépense ;
- **la réserve de gestion** paie ce que personne n'avait prévu. Seule la direction l'ouvre.

Le budget se construit par étages. La **ligne de base** est le budget que le chef de projet doit tenir :

$$\text{ligne de base} = \text{estimation} + \text{réserve pour imprévus}$$

$$\text{budget total} = \text{ligne de base} + \text{réserve de gestion}$$

![Budget par étages : estimation 3 260 k€ plus réserve pour imprévus 240 k€ font la ligne de base de 3 500 k€, plus la réserve de gestion 220 k€ font le budget total de 3 720 k€ ; qui possède chaque couche et qui décide](img/pmbok-reserves.svg)

**Sur le schéma.**

- **Tirets orange.** La limite de ce que le chef de projet peut dépenser.
- **À droite des tirets.** L'argent de la direction.
- **Interprétation.** Un ajout demandé par le client n'est pas un risque. Il ne se paie avec aucune des deux réserves : on demande un budget de plus.

Les mots changent selon les organismes. Le guide américain du GAO, par exemple, définit la réserve de gestion un peu autrement. On écrit donc la définition retenue dans la charte.

## Règle 4 : distinguer ce que l'on choisit et ce que l'on subit

Cette règle évite de discuter ce qui ne peut pas changer. Le guide sépare deux familles :

- **ce que l'entreprise possède** : modèles de documents, bilans d'anciens projets, tarifs internes. On s'en sert et on les améliore ;
- **ce qui s'impose au projet** : lois, prix du marché, habitudes de la maison. On s'organise autour.

![À gauche, ce que l'entreprise possède (modèles, bilans, procédures, tarif interne de 58 €/h) aide le projet ; à droite, ce qui s'impose (habitudes, règlements, tarif externe de 96 €/h) le contraint](img/pmbok-apo-fep.svg)

**Sur le schéma.**

- **À gauche.** Les actifs de l'organisation (APO) : une heure interne coûte 58 €.
- **À droite.** Les facteurs d'environnement (FEP) : une heure achetée coûte 96 €.
- **Interprétation.** On ne change pas le prix de 96 €. On peut éviter le retard qui oblige à acheter ces heures.

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple |
|---|---|---|
| Charte | document qui nomme le chef de projet et fixe ses droits | une par projet, reprise à chaque phase |
| PV | budget du travail prévu à la date du point | 2 000 k€ |
| EV | budget du travail déjà fait | 1 800 k€ |
| AC | coût réel du travail fait | 1 960 k€ |
| CPI, SPI | indices de coût et de délai, sans unité | 0,92 et 0,90 |
| BAC | budget des travaux complets | 3 260 k€ |
| EAC | coût final estimé | 3 550 k€ |
| EMV | probabilité × coût d'un risque, en k€ | 40 k€ |
| $R$ | réserve pour imprévus : somme des EMV | 240 k€ |
| Réserve de gestion | argent de la direction pour l'inconnu | 220 k€ |
| Ligne de base | estimation + réserve pour imprévus | 3 500 k€ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    WF["Waterfall et chemin critique<br/>les dates"] --> PMB["PMBOK<br/>7 domaines à surveiller"]
    P2["PRINCE2<br/>qui décide"] --> PMB
    SG["Stage-Gate<br/>continuer ou arrêter"] --> PMB
    PMB --> PP["Parties prenantes<br/>un domaine détaillé"]
    PMB --> EV["Valeur acquise<br/>le suivi détaillé"]
    PMB --> PO["Portefeuille<br/>comparer les projets"]
```

Les cours précédents ont chacun donné un outil. Le PMBOK les range :

- **[Waterfall et chemin critique](waterfall-chemin-critique.md).** C'est le domaine « échéancier ».
- **[PRINCE2](prince2.md) et [Stage-Gate](stage-gate.md).** C'est le domaine « gouvernance ».

Trois cours reprennent un domaine en détail :

- **[Parties prenantes](parties-prenantes.md).** Qui peut aider ou bloquer.
- **[Valeur acquise](../fil-4-pilotage/evm.md).** Le suivi des coûts et des délais.
- **[Portefeuille de projets](../fil-4-pilotage/portefeuille.md).** On ne compare des projets que s'ils mesurent la même chose, de la même façon.

# Exemple travaillé

On modernise la ligne d'assemblage d'une usine. Les travaux sont estimés à 3 260 k€ sur 10 mois. La direction accorde 3 720 k€ en tout.

**Étape 1, chiffrer les risques.** L'équipe en trouve cinq :

| Risque | Probabilité | Coût (k€) | EMV (k€) |
|---|---|---|---|
| Robots livrés en retard | 0,25 | 160 | 40 |
| Béton à reprendre | 0,10 | 300 | 30 |
| Automate incompatible avec le réseau | 0,35 | 200 | 70 |
| Hausse du prix de l'acier | 0,40 | 150 | 60 |
| Formation trop longue | 0,20 | 200 | 40 |

La réserve pour imprévus vaut $40 + 30 + 70 + 60 + 40 = 240$ k€.

**Étape 2, construire le budget.** La ligne de base vaut $3\,260 + 240 = 3\,500$ k€. La réserve de gestion est ce qui reste : $3\,720 - 3\,500 = 220$ k€.

**Étape 3, faire le point au mois 6.** On mesure PV = 2 000 k€, EV = 1 800 k€ et AC = 1 960 k€ :

$$\text{CPI} = \frac{1\,800}{1\,960} \approx 0{,}92 \qquad \text{SPI} = \frac{1\,800}{2\,000} = 0{,}90$$

À ce rythme, le coût final serait de $3\,260 \times 1\,960/1\,800 \approx 3\,550$ k€, soit 50 k€ de plus que la ligne de base.

**Étape 4, chercher la cause.** Trois risques sont arrivés, moins graves que prévu : béton (30 k€), automate (70 k€) et acier (60 k€). Cela fait 160 k€, payés par la réserve.

Sans eux, le travail a coûté $1\,960 - 160 = 1\,800$ k€, exactement sa valeur. Le travail avance donc au bon prix. Le vrai problème est le retard : le comité demande un plan de rattrapage des délais, pas des économies.

**Étape 5, finir.** Au mois 8, les robots arrivent en retard et coûtent 40 k€. La réserve a servi à payer $160 + 40 = 200$ k€. Il reste 40 k€, rendus à l'entreprise.

![La consommation cumulée de la réserve pour imprévus monte par paliers de 30, 100, 160 et 200 k€ aux mois 2, 4, 6 et 8, sous la ligne du budget de réserve de 240 k€ et du plafond total de 460 k€ ; 40 k€ rendus en fin de projet](img/pmbok-graphe-reserves.svg)

**Sur le graphe.**

- **Escalier bleu.** Chaque marche est un risque de la liste qui est arrivé.
- **Tirets orange.** La réserve pour imprévus : l'escalier reste dessous.
- **Interprétation.** Chaque marche porte un nom de la liste. Une marche sans nom serait un ajout caché ou un risque oublié.

# Pièges classiques

> **Piège classique** : remplir tous les documents du guide.
>
> **Copie fautive.** Un projet de 400 jours de travail produit une charte, sept plans et quatre registres.
>
> **Diagnostic.** 25 jours sont passés en documents que personne n'a relus.
>
> **Correction.** On garde un document s'il sert à prendre une décision. Pour un petit projet : une charte d'une page et une liste de risques.

> **Piège n°2** : payer les demandes du client avec la réserve.
>
> **Copie fautive.** « Le client veut un convoyeur de plus : on prend sur les imprévus. »
>
> **Diagnostic.** Quand le vrai risque arrive, la réserve est vide.
>
> **Correction.** À chaque dépense, on écrit quel risque de la liste elle paie. Sans risque, c'est une demande de budget.

> **Piège n°3** : ne regarder que les coûts et les délais.
>
> **Copie fautive.** « CPI 1,02 et SPI 0,98 : tout va bien. »
>
> **Diagnostic.** Les futurs utilisateurs n'ont jamais été consultés. Ils refusent la ligne, qui s'arrête 3 semaines à 38 k€ : 114 k€ perdus.
>
> **Correction.** Le tableau du comité contient une ligne pour chacun des 7 domaines.

> **Piège n°4** : prendre les cinq groupes d'actions pour des phases.
>
> **Copie fautive.** « Phase 1 : démarrage. Phase 2 : planification. Phase 3 : exécution. »
>
> **Diagnostic.** On ne planifie qu'une fois, avant de connaître les détails. Les phases suivantes n'ont ni plan ni bilan.
>
> **Correction.** Les phases portent le nom de leur travail : études, travaux, mise en service. On fait les cinq actions dans chacune.

> **Piège n°5** : lire un SPI de 1 comme une bonne nouvelle en fin de projet.
>
> **Copie fautive.** « SPI = 1, donc nous avons fini à l'heure. »
>
> **Diagnostic.** À la fin, tout le travail est fait : EV et PV sont égaux, même avec trois mois de retard.
>
> **Correction.** En fin de projet, on compare les dates du chemin critique.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire un point d'avancement

**Difficulté : 1/5**

Au mois 3 de la rénovation d'un pont roulant, on relève PV = 120 k€, EV = 100 k€ et AC = 125 k€.

1. Pour combien de k€ de travail prévu n'est pas encore fait ?
2. De combien le travail fait a-t-il dépassé son budget ?
3. Calculer le CPI et le SPI.
4. Écrire une phrase pour le comité.

**Solution**

1. $120 - 100 = 20$ k€ de travail en retard.

2. $125 - 100 = 25$ k€ de trop.

3. $\text{CPI} = 100/125 = 0{,}80$ et $\text{SPI} = 100/120 \approx 0{,}83$.

4. « Le projet est en retard et trop cher : chaque euro dépensé ne produit que 0,80 € de travail. »

![Exercice 1, barres exactes du point du mois 3, en k€ : PV 120 en gris, EV 100 en bleu, AC 125 en orange ; écart SV = −20 entre PV et EV, écart CV = −25 entre EV et AC ; CPI = 0,80 et SPI ≈ 0,83](img/pmbok-point-mois-3.svg)

**Sur le graphe.**

- **Barre bleue.** La valeur acquise : on compare toujours les deux autres à elle.
- **Flèches rouges.** Les écarts de délai (SV) et de coût (CV), tous deux négatifs.
- **Interprétation.** Les deux problèmes se gênent : rattraper le retard demande souvent des heures en plus, donc de l'argent.

## Exercice 2 — Calculer les réserves

**Difficulté : 2/5**

Un atelier d'usinage est estimé à 2 300 k€. Quatre risques sont connus :

| Risque | Probabilité | Coût (k€) |
|---|---|---|
| Grève des transports | 0,20 | 150 |
| Capteurs défectueux | 0,30 | 150 |
| Autorisation d'exploiter en retard | 0,15 | 400 |
| Hausse du prix de l'énergie | 0,25 | 260 |

La réserve de gestion est fixée à 5 % de la ligne de base.

1. Calculer l'EMV de chaque risque, puis la réserve pour imprévus.
2. Calculer la ligne de base.
3. Calculer la réserve de gestion et le budget total.
4. Un capteur défectueux arrête le chantier. Qui paie, et avec quelle réserve ?

**Solution**

1. Les EMV valent $0{,}20 \times 150 = 30$, $0{,}30 \times 150 = 45$, $0{,}15 \times 400 = 60$ et $0{,}25 \times 260 = 65$ k€. La réserve vaut $30 + 45 + 60 + 65 = 200$ k€.

2. $2\,300 + 200 = 2\,500$ k€.

3. $0{,}05 \times 2\,500 = 125$ k€ de réserve de gestion, et $2\,500 + 125 = 2\,625$ k€ en tout.

4. Le risque est dans la liste : le chef de projet paie avec la réserve pour imprévus, sans demander à la direction.

![Exercice 2 : les quatre EMV (30, 45, 60, 65 k€) s'additionnent en une réserve de 200 k€, empilée au-dessus de l'estimation de 2 300 k€ et sous la réserve de gestion de 125 k€, budget total 2 625 k€](img/pmbok-exo1-graphe.svg)

**Sur le graphe.**

- **À gauche.** Les quatre EMV, puis leur somme à la même échelle.
- **À droite.** Les deux réserves, posées sur l'estimation.
- **Interprétation.** Les réserves sont petites à côté du budget. C'est pour cela que l'on suit de près ce qui en sort.

## Exercice 3 — Les réserves suffiront-elles ?

**Difficulté : 3/5**

Des travaux ont un budget (BAC) de 900 k€. S'y ajoutent une réserve pour imprévus de 60 k€ et une réserve de gestion de 45 k€. Au dernier point : PV = 400 k€, EV = 360 k€ et AC = 405 k€.

1. Calculer le CPI et le SPI.
2. Calculer le coût final estimé si le rendement ne change pas.
3. Calculer le budget total, puis le comparer à ce coût.
4. Quelles décisions le comité peut-il prendre ?

**Solution**

1. $\text{CPI} = 360/405 \approx 0{,}889$ et $\text{SPI} = 360/400 = 0{,}90$.

2. On garde la fraction pour ne pas arrondir : $\text{EAC} = 900 \times 405/360 = 1\,012{,}5$ k€.

3. $900 + 60 + 45 = 1\,005$ k€. Le projet dépasserait le budget total de 7,5 k€.

4. Même avec toutes les réserves, l'argent manque. Le comité peut traiter la cause du mauvais rendement, livrer moins, ou ajouter du budget.

![Exercice 3 : barres PV 400, EV 360 et AC 405 k€ au point d'avancement, et jauge des seuils où l'EAC de 1 012,5 k€ dépasse le budget total de 1 005 k€ de 7,5 k€](img/pmbok-exo2-graphe.svg)

**Sur le graphe.**

- **À gauche.** Le travail fait (vert) est plus bas que le prévu et que le coût.
- **À droite.** La zone rouge : 7,5 k€ que rien ne paie.
- **Interprétation.** 7,5 k€ paraissent peu. Mais ils supposent que les deux réserves sont déjà vides, à moins de la moitié du travail.

## Exercice 4 — Deux prévisions, et un objectif réaliste

**Difficulté : 3/5**

Un poste de peinture a un budget de 600 k€. Au point : EV = 240 k€ et AC = 300 k€. Une panne de compresseur a fait monter le coût. Le chef de projet affirme qu'elle ne se reproduira pas.

1. Calculer le CPI, puis le coût final si le rendement ne change pas.
2. Calculer le coût final si le travail restant coûte exactement son budget : $\text{EAC} = \text{AC} + (\text{BAC} - \text{EV})$.
3. Pour finir à 600 k€ malgré tout, il faudrait un nouveau rendement sur le travail restant, noté TCPI. C'est le travail restant divisé par l'argent restant. Le calculer.
4. Le chef de projet promet de finir à 600 k€. Est-ce crédible ?

**Solution**

1. $\text{CPI} = 240/300 = 0{,}80$ et $\text{EAC} = 600/0{,}80 = 750$ k€.

2. $\text{EAC} = 300 + (600 - 240) = 660$ k€.

3. Il reste 360 k€ de travail et 300 k€ d'argent : $\text{TCPI} = 360/300 = 1{,}20$.

4. Non. L'équipe produit 0,80 € de travail par euro et devrait passer à 1,20 €. Le guide du GAO considère une promesse comme trop optimiste dès que le TCPI dépasse le CPI de 0,05. On annonce un coût entre 660 et 750 k€.

![Exercice 4, graphe exact du coût cumulé AC en k€ en fonction de la valeur acquise EV en k€, de 0 à 600 : point actuel EV 240, AC 300 ; droite orange de pente 1 / CPI = 1,25 jusqu'à l'EAC de 750 k€ ; droite violette de pente 1 jusqu'à 660 k€ ; droite verte vers le BAC de 600 k€, pente 1 / TCPI ≈ 0,83 ; diagonale grise AC = EV](img/pmbok-eac-tcpi.svg)

**Sur le graphe.**

- **Droite orange.** Chaque euro de travail continue de coûter 1,25 €.
- **Droite violette.** La panne était unique : le reste coûte son prix.
- **Droite verte.** Elle monte moins vite que tout ce que l'équipe a montré jusqu'ici.
- **Interprétation.** Le choix entre 660 et 750 k€ dépend d'une question à vérifier sur place : le compresseur est-il vraiment réparé ?

## Exercice 5 — Un risque est arrivé : que vaut encore la réserve ?

**Difficulté : 4/5**

On reprend l'atelier de l'exercice 2 : réserve pour imprévus de 200 k€, réserve de gestion de 125 k€. À mi-projet :

- la grève a eu lieu et a coûté 150 k€ ;
- les capteurs reçus sont conformes : ce risque a disparu ;
- les deux autres risques n'ont pas changé.

1. Calculer ce qui reste dans la réserve pour imprévus.
2. Calculer la somme des EMV des risques encore possibles.
3. Combien manque-t-il ?
4. Qui peut combler ce manque ? Que reste-t-il alors à la direction ?
5. La réserve de départ était-elle mal calculée ?

**Solution**

1. $200 - 150 = 50$ k€.

2. $60 + 65 = 125$ k€.

3. $125 - 50 = 75$ k€.

4. La direction, avec la réserve de gestion : il lui reste $125 - 75 = 50$ k€.

5. Non. L'EMV de la grève était de 30 k€, mais une grève coûte 0 ou 150 k€. Une réserve calculée avec des moyennes ne suffit pas à tous les coups. L'exercice 7 calcule sa probabilité de suffire.

![Exercice 5, barres exactes en k€ : au départ, réserve pour imprévus 200 = 30 + 45 + 60 + 65 ; à mi-projet, 150 consommés par la grève, 50 restants contre 125 d'EMV ouverte (60 + 65), déficit de 75 en rouge ; réserve de gestion 125, dont 75 ouverts par la direction et 50 restants](img/pmbok-reserve-mi-projet.svg)

**Sur le graphe.**

- **Barre du milieu.** La grève a pris les trois quarts de la réserve.
- **Barre de droite.** Les risques encore possibles dépassent ce qui reste.
- **Interprétation.** On refait ce calcul à chaque risque qui arrive ou qui disparaît. Attendre, c'est demander l'argent trop tard.

## Exercice 6 — Trois mois avant la fin, la réserve est presque vide

**Difficulté : 4/5**

Il reste 60 k€ de réserve pour imprévus et deux risques :

- le robot de soudage en retard : probabilité 0,35, coût 200 k€ ;
- des essais à refaire : probabilité 0,15, coût 100 k€.

Trois options sont possibles :

- **A.** Ne rien faire.
- **B.** Commander le robot tout de suite, avec une pénalité de retard au contrat. Cela coûte 45 k€ et fait passer la probabilité du retard à 0,05.
- **C.** Ne pas installer la deuxième cellule de soudage. Le risque du robot disparaît, mais l'usine produira 46 600 unités par an au lieu de 48 300.

1. Calculer la dépense moyenne attendue de chaque option.
2. Pour A et B, calculer la somme des EMV restantes et la comparer à la réserve qui reste.
3. Quelle option choisir ?
4. Le client accepterait l'option C contre une baisse de prix de 40 k€. Faut-il changer d'avis ?

![Exercice 6 : réserve restante 60 k€, risques restants 70 + 15 = 85 k€, et les trois options A (85 k€ attendus), B (70 k€ attendus, décision retenue) et C (15 k€ mais moins de production)](img/pmbok-exo3-decision.svg)

**Solution**

1. On ajoute la dépense certaine et les EMV, en k€ :

| Option | Dépense certaine | EMV du robot | EMV des essais | Total |
|---|---|---|---|---|
| A | 0 | $0{,}35 \times 200 = 70$ | $0{,}15 \times 100 = 15$ | 85 |
| B | 45 | $0{,}05 \times 200 = 10$ | 15 | 70 |
| C | 0 | 0 | 15 | 15 |

2. Pour A : 85 k€ de risques pour 60 k€ de réserve, il manque 25 k€. Pour B : $10 + 15 = 25$ k€ de risques pour $60 - 45 = 15$ k€ de réserve, il manque 10 k€.

3. **B.** Elle coûte moins que A en moyenne et garde ce qui a été promis. C paraît la moins chère parce que l'on n'a pas compté ce que le client perd.

4. C coûterait alors $15 + 40 = 55$ k€, contre 70 pour B. Oui, C devient la meilleure, si le client signe cette baisse de prix et accepte la production réduite.

**Sur le schéma.**

- **Carte C.** Le plus petit nombre, avec une ligne de plus : ce qui n'est pas livré.
- **Carte B.** Elle dépense 45 k€ certains pour éviter 60 k€ de risque moyen.
- **Interprétation.** Comparer des coûts n'a de sens que si les options livrent la même chose, ou si l'on chiffre la différence.

## Exercice 7 — Quelle chance a-t-on de ne pas dépasser la réserve ? (exercice pivot : probabilités)

**Difficulté : 5/5**

On reprend les quatre risques de l'exercice 2. Chacun arrive ou non, sans influence des autres. La réserve pour imprévus vaut 200 k€ et la réserve de gestion 125 k€.

1. Calculer la probabilité qu'aucun risque n'arrive.
2. Trouver les combinaisons de risques qui coûtent au plus 200 k€, puis calculer la probabilité de ne pas dépasser la première réserve.
3. Même question avec les deux réserves réunies, 325 k€.
4. Une étude de sol coûte 20 k€, pris sur la réserve de gestion. Elle ramène la probabilité du risque d'autorisation de 0,15 à 0,05. Refaire le calcul de la question 3.
5. Faut-il payer cette étude ?

![Exercice 7 : les quatre risques de l'atelier, barres de leur coût en k€ (150, 150, 400, 260) avec leur probabilité (20 %, 30 %, 15 %, 25 %) et leur EMV (30, 45, 60, 65) ; réserve pour imprévus 200 k€, réserve de gestion 125 k€ ; le risque d'autorisation, 400 k€, dépasse à lui seul les deux réserves](img/pmbok-registre-risques.svg)

**Rappel.** [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : quand des événements n'ont pas d'influence entre eux, la probabilité qu'ils arrivent tous est le produit de leurs probabilités. Un risque de probabilité $p$ n'arrive pas avec la probabilité $1 - p$.

**Solution**

1. $0{,}8 \times 0{,}7 \times 0{,}85 \times 0{,}75 = 0{,}357$.

2. et 3. On écrit les combinaisons dans l'ordre de leur coût. Pour chacune, on multiplie $p$ si le risque arrive, $1 - p$ sinon :

| Ce qui arrive | Coût (k€) | Calcul | Probabilité |
|---|---|---|---|
| rien | 0 | $0{,}8 \times 0{,}7 \times 0{,}85 \times 0{,}75$ | 0,357 |
| la grève | 150 | $0{,}2 \times 0{,}7 \times 0{,}85 \times 0{,}75$ | 0,089 |
| les capteurs | 150 | $0{,}8 \times 0{,}3 \times 0{,}85 \times 0{,}75$ | 0,153 |
| l'énergie | 260 | $0{,}8 \times 0{,}7 \times 0{,}85 \times 0{,}25$ | 0,119 |
| la grève et les capteurs | 300 | $0{,}2 \times 0{,}3 \times 0{,}85 \times 0{,}75$ | 0,038 |

   Toutes les autres combinaisons dépassent 325 k€.

   - Avec 200 k€ : les trois premières lignes, soit environ **0,599**.
   - Avec 325 k€ : les cinq lignes, soit environ **0,757**.

4. Les deux réserves ne valent plus que $325 - 20 = 305$ k€. Les cinq combinaisons tiennent encore. Dans chacune, 0,85 devient 0,95. La probabilité est donc multipliée par $0{,}95/0{,}85$ et vaut environ **0,846**.

5. **Oui.** L'étude coûte 20 k€. Elle réduit l'EMV du risque de $0{,}15 \times 400 = 60$ à $0{,}05 \times 400 = 20$ k€, soit 40 k€ de gagnés en moyenne. La probabilité de tenir passe de 76 à 85 %.

Avec plus de risques, il y a trop de combinaisons pour un tableau. Ce programme les essaie toutes. Changez les risques, ou cherchez la réserve qui suffit 9 fois sur 10 :

```python run
from itertools import product

risks = [(0.20, 150), (0.30, 150), (0.15, 400), (0.25, 260)]


def chance(risks, reserve):
    total = 0
    for events in product([True, False], repeat=len(risks)):
        weight, cost = 1, 0
        for (p, impact), happens in zip(risks, events):
            weight *= p if happens else 1 - p
            cost += impact if happens else 0
        if cost <= reserve:
            total += weight
    return total


for reserve in (200, 325):
    print(f"{reserve} k€ : {100 * chance(risks, reserve):.0f} %")
risks[2] = (0.05, 400)                 # après l'étude de sol
print(f"305 k€ avec l'étude : {100 * chance(risks, 305):.0f} %")
```

![Exercice 7, graphe exact en escalier de la probabilité que le coût total des risques reste sous un montant donné, de 0 à 1 000 k€ : sans étude en bleu, 0,357 à 0, 0,599 à 150, 0,718 à 260, 0,757 à 300, 0,900 à 410 ; avec l'étude en vert, 0,670 à 150 et 0,846 à 300 ; tirets orange à 200 k€ (réserve pour imprévus) et à 325 k€ (deux réserves)](img/pmbok-couverture-reserves.svg)

**Sur le graphe.**

- **Escalier bleu, à 200 k€.** La réserve calculée avec les EMV suffit 6 fois sur 10.
- **Escalier bleu, à 410 k€.** Il faudrait plus du double pour suffire 9 fois sur 10.
- **Escalier vert.** Avec l'étude de sol, il est plus haut partout.
- **Interprétation.** Réduire le plus gros risque coûte moins cher que grossir la réserve.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Les cinq domaines de focalisation du PMBOK sont les cinq phases d'un projet. » Vrai ou faux ? Justifiez par une phrase.
2. Citez au moins cinq des sept domaines de performance.
3. EV = 90 k€, AC = 100 k€ et PV = 80 k€. Le projet est-il trop cher ? Est-il en retard ?
4. Un risque a une probabilité de 0,2 et coûterait 50 k€. Un autre a une probabilité de 0,1 et coûterait 300 k€. Calculez la réserve pour imprévus.
5. Le client demande une machine de plus. Le chef de projet peut-il la payer avec la réserve pour imprévus ?

**Solution**

1. **Faux : on refait les cinq dans chaque phase.** À revoir : [Cinq groupes d'actions](#cinq-groupes-d-actions-a-chaque-phase).
2. **Gouvernance, périmètre, échéancier, finances, parties prenantes, ressources, risques.** À revoir : [Sept choses à regarder](#sept-choses-a-regarder-tout-le-temps).
3. **Trop cher, mais en avance.** $\text{CPI} = 90/100 = 0{,}9$ est sous 1, et $\text{SPI} = 90/80 = 1{,}125$ est au-dessus. À revoir : [Règle 1](#regle-1-mesurer-le-travail-fait-pas-l-argent-depense).
4. **40 k€.** $0{,}2 \times 50 + 0{,}1 \times 300 = 10 + 30 = 40$. À revoir : [Règle 2](#regle-2-donner-un-prix-a-chaque-risque).
5. **Non.** Une machine de plus est un ajout : il faut un nouveau budget. À revoir : [Règle 3](#regle-3-separer-deux-reserves).

## L'essentiel

- Le PMBOK est un livre de référence : on y choisit des outils.
- On refait les cinq groupes d'actions à chaque phase, et on surveille les sept domaines tout le temps.
- Le travail fait se compare au coût et au prévu :
  - $\boldsymbol{\text{CPI} = \dfrac{\text{EV}}{\text{AC}}}$
  - $\boldsymbol{\text{SPI} = \dfrac{\text{EV}}{\text{PV}}}$
- Si le rendement ne change pas, le coût final est :
  - $\boldsymbol{\text{EAC} = \dfrac{\text{BAC}}{\text{CPI}}}$
- Un risque connu a un prix moyen :
  - $\boldsymbol{\text{EMV} = p \times I}$
- La réserve pour imprévus paie les risques de la liste. La réserve de gestion appartient à la direction.
- Une réserve faite de moyennes ne suffit pas à tous les coups.
- Image mentale : la trousse de secours d'une voiture. On ne l'utilise pas à chaque trajet, mais on vérifie qu'elle est complète avant de partir.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Vérifier que rien n'est oublié | une question pour chacun des 7 domaines | Sept choses à regarder |
| Bien commencer une phase | charte : responsable, objectif, droit de dépenser | Cinq groupes d'actions |
| Savoir si le projet est trop cher | CPI = travail fait ÷ coût réel ; sous 1, trop cher | Règle 1 |
| Savoir s'il est en retard | SPI = travail fait ÷ travail prévu ; sous 1, en retard ; inutile en fin de projet | Règle 1 |
| Prévoir le coût final | budget ÷ CPI si rien ne change ; coût réel + travail restant si le problème est réglé | Exercice 4 |
| Juger une promesse de rattrapage | TCPI = travail restant ÷ argent restant, comparé au CPI | Exercice 4 |
| Calculer la réserve pour imprévus | additionner probabilité × coût de chaque risque connu | Règle 2 |
| Construire le budget | estimation + imprévus = ligne de base ; + réserve de gestion = total | Règle 3 |
| Savoir qui paie | risque de la liste : chef de projet ; inconnu : direction ; ajout : nouveau budget | Règle 3 |
| Mettre la réserve à jour | réserve restante − EMV des risques encore possibles | Exercice 5 |
| Comparer des options | dépense certaine + EMV restantes, à livraison égale | Exercice 6 |
| Savoir si la réserve suffira | additionner les probabilités des combinaisons qui tiennent dedans | Exercice 7 |

# Ressources et liens

## Sources du cours

- [PMI, *PMBOK Guide*, 8e édition (page officielle, en anglais)](https://www.pmi.org/standards/pmbok) : les sept domaines de performance.
- [GAO, *Cost Estimating and Assessment Guide*, GAO-20-195G, 2020 (PDF en anglais)](https://www.energy.gov/sites/default/files/2024-08/gao-20-195g.pdf) : CPI, SPI, TCPI et réserves, chapitres 18 et 19.

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : les domaines du PMBOK, 8e édition (YouTube)](https://www.youtube.com/results?search_query=pmbok+8+domaines+de+performance)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
