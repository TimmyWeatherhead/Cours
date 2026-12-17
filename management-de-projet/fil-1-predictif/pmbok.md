---
id: Timmy-MGT-PRE-PMBO-001
titre: PMBOK : la boîte à outils complète du chef de projet
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [transversal, pmbok, referentiel]
ordre: 6
resume: Le PMBOK n'est pas une méthode mais le référentiel de connaissances du métier : 5 domaines de focalisation, 7 domaines de performance, réserves chiffrées et mesure EVM. Ce dernier maillon du fil prédictif assemble la boîte à outils complète et prépare le pilotage de portefeuille.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PMBOK Guide (PMI)** · **Vient de** : [Cycle de vie](cycle-de-vie.md), [Cycle en V](cycle-en-v.md), [Waterfall et chemin critique](waterfall-chemin-critique.md), [PRINCE2](prince2.md), [Stage-Gate](stage-gate.md) · **Sert à** : le pilotage du portefeuille (fil 4), [Portefeuille de projets](../fil-4-pilotage/portefeuille.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025) et ISO 21502:2020

# Ce que la méthode représente

## Un référentiel de connaissances, pas une méthode

Chaque maillon précédent du fil a apporté une pièce :

- le [cycle de vie](cycle-de-vie.md) et le [cycle en V](cycle-en-v.md) dessinent le squelette du projet ;
- [Waterfall et le chemin critique](waterfall-chemin-critique.md) le séquencent ;
- [PRINCE2](prince2.md) encadre les décisions par étapes et tolérances ;
- [Stage-Gate](stage-gate.md) tranche sur la valeur aux portes.

Il reste un problème : chaque cadre a son vocabulaire. Un chef de projet qui passe d'une usine à un chantier, puis à un projet informatique, réinvente ses outils à chaque fois.

Le PMBOK (*Project Management Body of Knowledge*, publié par le PMI, *Project Management Institute*) répond à ce problème. C'est un **référentiel de connaissances**, pas une méthode.

Il ne dit pas « faites ceci dans cet ordre », comme une méthode telle que PRINCE2, ni « tenez ces trois réunions », comme un cadre tel que Scrum. Il recense ce que le métier sait faire, avec un vocabulaire partagé, et laisse le chef de projet choisir.

La distinction change tout sur le terrain :

| | PMBOK | PRINCE2 | Scrum |
|---|---|---|---|
| Nature | référentiel de connaissances | méthode prescriptive | cadre minimal |
| Ce qu'il dit | ce qui existe et à quoi cela sert | qui décide quoi, quand, sur quelles preuves | qui fait quoi dans le sprint |
| Ce qu'il laisse libre | presque tout : on choisit | peu : principes et rôles obligatoires | les pratiques d'ingénierie |
| Échec s'il est mal utilisé | bureaucratie (tout appliquer) | rigidité sur un projet exploratoire | désordre sans discipline technique |

Un référentiel se consulte comme un dictionnaire. On ne « fait » pas du PMBOK : on s'appuie sur lui pour structurer sa gouvernance, nommer les choses comme ses fournisseurs, et préparer la certification PMP, qui teste ces connaissances.

La version en vigueur est la **8e édition** (PMI, novembre 2025). Elle pose six principes : adopter une vision globale, se concentrer sur la valeur, intégrer la qualité, être un responsable qui rend des comptes, intégrer la durabilité, bâtir une culture qui donne de l'autonomie.

::: facile
Le PMBOK (guide de gestion de projet) est un livre de référence.
C'est comme un **dictionnaire**.
Il donne des mots et des bonnes pratiques communes.
Il laisse le choix de la méthode.
:::

## Les 5 domaines de focalisation, déroulés à chaque phase

Le PMBOK organise le travail du chef de projet en **5 domaines de focalisation** : démarrage, planification, exécution, surveillance et maîtrise, clôture. Jusqu'à la 7e édition, on les appelait **groupes de processus**.

L'erreur la plus répandue est de les confondre avec les **phases** du cycle de vie. Ils n'en sont pas : les cinq se déroulent **à chaque phase**.

Sur le projet de modernisation d'usine des maillons précédents (phases de 0,15, 1,10, 1,40 et 1,09 M€), la phase « études » :

- démarre : autorisation d'étape ;
- planifie : planning et budget des études ;
- s'exécute : études, choix des fournisseurs ;
- se surveille : jalons, indices CPI et SPI ;
- se clôt : études acceptées.

La phase « travaux » qui suit refait exactement le même tour (dessin 1).

```mermaid
flowchart TB
    D["Démarrage<br/>charte, sponsor nommé"] --> P["Planification<br/>WBS, planning, réserves"]
    P --> E["Exécution<br/>travaux, achats, équipe"]
    E --> C["Surveillance et maîtrise<br/>CPI, SPI, jalons"]
    C -->|écarts constatés| P
    C --> CL["Clôture<br/>réception, bilan, leçons"]
    PH["Chaque phase du cycle de vie<br/>études, travaux, mise en service…"] -.->|déroule les 5 domaines| D
```

![Dessin 1 — Matrice des 5 domaines de focalisation (démarrage, planification, exécution, surveillance et maîtrise, clôture) croisés avec les 4 phases du projet d'usine : chaque colonne contient les cinq, de la charte du projet à la levée des réserves](img/pmbok-matrice.svg)

**Sur le schéma.**

- **Lignes.** Les cinq domaines de focalisation, les anciens groupes de processus.
- **Colonnes.** Les quatre phases du projet d'usine, de l'initialisation à la mise en service.
- **Interprétation.** La ligne « démarrage » est remplie dans chaque colonne : chaque phase reçoit sa propre **charte**, qui nomme le responsable, lui donne son autorité et fixe ses objectifs.

Sans charte, la phase « mise en service » démarre sur un courriel de plus, sans budget ni décideur identifié.

::: facile
Le guide décrit 5 groupes d'actions.
Démarrer, planifier, exécuter, contrôler, clôturer.
On refait ces 5 groupes à chaque phase du projet.
:::

## Les 7 domaines de performance

La 8e édition regroupe ses 40 processus en **7 domaines de performance** : sept angles sous lesquels on regarde un projet pour savoir s'il est sain. Chaque domaine pose une question, et un projet industriel bien gouverné répond à chacune par un chiffre (dessin 2).

![Dessin 2 — Roue des 7 domaines de performance du PMBOK, 8e édition, autour du projet : gouvernance, périmètre, échéancier, finances, parties prenantes, ressources, risques, chacun avec sa question](img/pmbok-roue-domaines.svg)

| # | Domaine | Question posée | Exemple chiffré du projet d'usine |
|---|---|---|---|
| 1 | Gouvernance | Qui décide, sur quelles règles ? | Charte signée, comité mensuel ; le chef de projet engage seul jusqu'à 20 k€ |
| 2 | Périmètre | Que livre-t-on, qu'exclut-on ? | WBS de 5 lots ; l'automate est accepté avec 206 cas d'essai réussis sur 210 (98 %, seuil 95 %) |
| 3 | Échéancier | Quelle séquence, quelles marges ? | Chemin critique des travaux de 22 semaines ; le lot électricité n'a que 6 jours de marge |
| 4 | Finances | Quel budget, quelle valeur acquise ? | Au mois 6 : CPI 0,92 et SPI 0,90 |
| 5 | Parties prenantes | Qui gagne ou perd, qui peut bloquer ? | 14 parties prenantes, 3 à « gérer de près » ; la ligne arrêtée coûte 38 k€ par semaine |
| 6 | Ressources | Quelles compétences, quels achats ? | Compagnonnage : 320 h d'assistance externe en moins, $320 \times 38 = 12\,160$ € ; 12 commandes de câbles regroupées, 8 k€ gagnés |
| 7 | Risques | Quels aléas, quelles réserves ? | Réserve pour imprévus de 240 k€, réserve de gestion de 220 k€ (dessin 3) |

Les domaines ne sont ni des étapes ni des tâches : ce sont des **points de vigilance permanents**. Un projet peut être vert sur les finances et rouge sur les parties prenantes ; c'est précisément pour cela qu'il y en a sept.

Le choix de l'approche (prédictive, itérative ou hybride) n'est plus un domaine : la 8e édition le traite dans sa partie « standard ». Sur l'usine, le génie civil est mené en prédictif, l'intégration de l'automate en sprints de 2 semaines.

::: facile
Le guide regarde le projet sous 7 angles.
Par exemple : les personnes, le calendrier, les risques.
Ces angles sont des points à surveiller tout le temps.
:::

## Ce que le PMBOK apporte, et ce qui ne suffit pas

Le PMBOK sert à trois choses :

- **parler la même langue** : un « jalon », une « réserve », une « charte » signifient la même chose chez le client, le fournisseur et le bureau des projets ;
- **structurer la gouvernance** : les 7 domaines forment la liste de contrôle d'un audit de projet ;
- **préparer la certification PMP**, qui valide ces connaissances.

Il ne suffit pas à mener un projet. Il ne dit pas dans quel ordre décider (PRINCE2 le fait), ni quand arrêter un produit (Stage-Gate), ni comment organiser l'équipe au quotidien (Scrum, Kanban).

Il ne remplace pas non plus le jugement : les domaines disent *quoi regarder*, pas *quoi décider*.

> **À retenir** : le PMBOK est la boîte à outils du métier, avec 5 domaines de focalisation déroulés à chaque phase et 7 domaines de performance surveillés en continu ; ce n'est pas une méthode à appliquer de bout en bout.

::: facile
Le guide aide à parler la même langue.
Il aide aussi à oublier peu de choses.
Il dit peu comment faire concrètement.
:::

# Les règles et les indicateurs

## Domaine finances : PV, EV et AC, repris de la valeur acquise

Le domaine « finances » prévient l'avancement estimé au jugé : sans mesure objective, le point mensuel raconte des impressions, et le comité découvre le dépassement trop tard.

Il reprend les trois mesures de la valeur acquise, détaillées dans le maillon [EVM du fil 4](../fil-4-pilotage/evm.md) :

- PV (*planned value*) : la valeur du travail **prévu** à la date du point ;
- EV (*earned value*) : la valeur du travail **réellement fait** ;
- AC (*actual cost*) : ce que ce travail a **coûté**.

Deux écarts et deux indices en dérivent :

$$\text{CV} = \text{EV} - \text{AC} \qquad \text{SV} = \text{EV} - \text{PV}$$

$$\text{CPI} = \frac{\text{EV}}{\text{AC}} \qquad \text{SPI} = \frac{\text{EV}}{\text{PV}}$$

Un CPI de 0,92 se lit : chaque euro dépensé ne produit que 0,92 € de valeur acquise. Si ce rendement se maintient, le coût à l'achèvement $\text{EAC}$ prolonge le budget à l'achèvement $\text{BAC}$ des travaux mesurés :

$$\text{EAC} = \frac{\text{BAC}}{\text{CPI}}$$

**Ce que cela représente.**

- **Données.** Au mois 6 du projet d'usine : PV = 2 000 k€, EV = 1 800 k€, AC = 1 960 k€ ; les travaux mesurés valent BAC = 3 260 k€.
- **Méthode.** $\text{SPI} = \dfrac{1\,800}{2\,000}$, $\text{CPI} = \dfrac{1\,800}{1\,960}$, puis $\text{EAC} = \dfrac{3\,260}{\text{CPI}}$.
- **Résultat.** $\text{SPI} = 0{,}90$, $\text{CPI} \approx 0{,}92$ et $\text{EAC} \approx 3\,550$ k€.
- **Interprétation.** Le projet est en retard et en surcoût. L'exemple travaillé montre ce que ce surcoût cache, et ce qu'en fait la réserve pour imprévus.

## Domaine risques : les risques identifiés et les deux réserves

Ce domaine prévient le projet qui découvre ses aléas un par un, sans argent ni règle pour les absorber. Le PMBOK distingue deux niveaux.

D'abord les **risques identifiés**. Chacun est chiffré par sa valeur monétaire espérée (EMV, *expected monetary value*), produit de sa probabilité $p_i$ par son impact $I_i$ :

$$\text{EMV}_i = p_i \times I_i$$

La somme des EMV finance la **réserve pour imprévus**. Elle couvre les risques nommés, fait partie de la **ligne de base** des coûts, et le chef de projet la consomme sous le contrôle du comité.

Ensuite les **risques inconnus**, qu'aucun registre n'a prévus. Ils sont couverts par la **réserve de gestion** : hors ligne de base, elle appartient à la direction et ne s'ouvre que sur sa décision.

$$\text{ligne de base} = \text{estimation} + \sum_i \text{EMV}_i$$

$$\text{budget total} = \text{ligne de base} + \text{réserve de gestion}$$

![Dessin 3 — Cascade du budget : estimation 3 260 k€ + réserve pour imprévus 240 k€ = ligne de base 3 500 k€, + réserve de gestion 220 k€ = budget total 3 720 k€ ; qui possède chaque couche et qui décide](img/pmbok-reserves.svg)

**Ce que cela représente.**

- **Données.** Estimation 3 260 k€, réserve pour imprévus 240 k€, réserve de gestion 220 k€.
- **Méthode.** $\text{ligne de base} = 3\,260 + 240$, $\text{budget total} = 3\,500 + 220$, part de la réserve de gestion $\dfrac{220}{3\,500}$.
- **Résultat.** Ligne de base 3 500 k€, budget total 3 720 k€, réserve de gestion $\approx 6{,}3\ \%$ de la ligne de base.
- **Interprétation.** On consomme les couches dans l'ordre : travail estimé, puis risques nommés (chef de projet), enfin risques inconnus (direction). La réserve de gestion n'entre jamais dans le calcul du CPI.

## Ce qui entoure le projet : actifs de processus et facteurs d'environnement

Deux familles du référentiel décrivent le contexte du projet (dessin 4) :

- les **actifs de processus organisationnels** (APO), ce que l'entreprise **possède** : modèles de charte et de WBS, base des leçons apprises, procédures d'achat, référentiel d'estimation ;
- les **facteurs d'environnement du projet** (FEP), ce que l'entreprise **subit** : culture interne, réglementation, prix du marché, systèmes d'information imposés.

La différence est pratique : un APO se choisit et s'améliore, chaque projet y déposant ses leçons ; un FEP s'encadre. On ne change pas le taux horaire du marché, on réduit les heures qu'on y achète.

![Dessin 4 — Les actifs de processus (gabarits, leçons, procédures, référentiel à 58 €/h) outillent le projet ; les facteurs d'environnement (culture, réglementation, taux externe 96 €/h) le contraignent](img/pmbok-apo-fep.svg)

**Sur le schéma.**

- **À gauche, un APO.** Le référentiel d'estimation chiffre l'étude d'implantation avant de commencer : $640 \times 58 = 37\,120$ €.
- **À droite, un FEP.** Une heure d'assistance externe coûte 96 € contre 58 € en interne : 40 heures coûtent $40 \times (96 - 58) = 1\,520$ € de plus que le même travail fait en interne.
- **Interprétation.** On ne négocie pas le taux du marché ; on évite le retard qui oblige à acheter ces heures.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Référentiel de connaissances | Recensement du savoir-faire, à consulter | Le PMBOK, consulté comme un dictionnaire |
| Domaine de focalisation | Démarrage, planification, exécution, surveillance et maîtrise, clôture | Déroulé à chaque phase, pas une seule fois |
| Domaine de performance | Angle de vigilance permanent | Risques : réserves chiffrées et attribuées |
| Charte | Document qui autorise et arme le chef de projet | Charte de phase avant les travaux |
| EMV | Probabilité × impact d'un risque | 25 % × 160 k€ = 40 k€ |
| Réserve pour imprévus | Somme des EMV, dans la ligne de base | 240 k€, consommée par le chef de projet |
| Réserve de gestion | Enveloppe des risques inconnus, hors ligne de base | 220 k€, ouverte par la direction |
| Ligne de base | Estimation + réserve pour imprévus | 3 500 k€ |
| APO | Actifs de processus : ce que l'entreprise possède | Modèles, leçons, référentiel d'estimation |
| FEP | Facteurs d'environnement : ce qu'elle subit | Taux externes, réglementation |
| CPI, SPI | Indices de performance des coûts et des délais | 0,92 et 0,90 au mois 6 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    CY["Cycle de vie et cycle en V<br/>le squelette"] --> WF["Waterfall et chemin critique<br/>le séquencement"]
    WF --> P2["PRINCE2<br/>la méthode de gouvernance"]
    SG["Stage-Gate<br/>les portes produit"] --> PMB["PMBOK<br/>le référentiel :<br/>5 focalisations, 7 domaines"]
    P2 --> PMB
    PMB --> PORT["Fil 4 : portefeuille<br/>consolider et arbitrer"]
    PMB --> HY["Approches hybrides<br/>prédictif + itératif"]
```

**Vient des maillons précédents.** Le PMBOK range dans une boîte commune ce que chacun a apporté :

- le cycle de vie et le cycle en V ont donné les phases, que les 5 domaines de focalisation parcourent une à une ;
- Waterfall et le chemin critique forment le contenu du domaine « échéancier » ;
- PRINCE2 donne la mécanique du domaine « gouvernance » : étapes, tolérances, business case rejoué à chaque porte ;
- Stage-Gate donne des critères de passage, que le domaine « périmètre » reformule en critères d'acceptation par lot.

**Sert au pilotage du portefeuille.** Une direction qui gouverne [un portefeuille de projets](../fil-4-pilotage/portefeuille.md) consolide des données qui n'ont de sens que si chaque projet les produit au même format : CPI, SPI, EAC, consommation des réserves. Un portefeuille où chaque projet définit « réserve » à sa façon ne s'arbitre pas.

Les approches hybrides, à la fin du fil 4, complètent le tableau : le référentiel assume le choix d'approche lot par lot, prédictif ici, itératif là.

# Exemple travaillé

**Le cas** : la modernisation de la ligne d'assemblage des maillons précédents. Le chef de projet structure sa gouvernance sur les domaines du PMBOK. Les travaux sont estimés à 3 260 k€ sur 10 mois ; la direction a fixé l'enveloppe à 3,72 M€ dans le [business case PRINCE2](prince2.md).

**Étape 1 — Démarrer (domaines gouvernance et parties prenantes).** La charte nomme le chef de projet, fixe l'objectif de capacité (48 300 unités par an, +15 %) et l'autorise à engager les études.

Il recense 14 parties prenantes, dont 3 à « gérer de près », parmi lesquelles le chef d'atelier : la ligne arrêtée coûte 38 k€ par semaine.

**Étape 2 — Planifier les risques et les réserves (domaines risques et finances).** Le registre des risques identifiés est chiffré en EMV :

| Risque identifié | Probabilité | Impact | EMV |
|---|---|---|---|
| Retard de livraison des robots | 25 % | 160 k€ | 40 k€ |
| Reprise du béton du socle | 10 % | 300 k€ | 30 k€ |
| Incompatibilité automate / réseau de l'usine | 35 % | 200 k€ | 70 k€ |
| Hausse du prix de l'acier | 40 % | 150 k€ | 60 k€ |
| Formation dépassée, ligne arrêtée | 20 % | 200 k€ | 40 k€ |

:::: calcul Réserve, ligne de base et réserve de gestion

- [4] Chaque EMV est le produit de la probabilité par l'impact, par exemple $0{,}35 \times 200 = 70$ k€ pour l'automate.

- [3] La réserve pour imprévus est la somme des EMV :

  $$\sum_i \text{EMV}_i = 40 + 30 + 70 + 60 + 40 = 240$$

- [3] La ligne de base ajoute cette réserve à l'estimation : $3\,260 + 240 = 3\,500$ k€.

- [4] La réserve de gestion comble l'écart avec l'enveloppe : $3\,720 - 3\,500 = 220$ k€.

- [1] Résultat :

  $$3\,260 + 240 + 220 = 3\,720\ \text{k€}$$

::::

On retrouve exactement l'enveloppe du business case.

**Étape 3 — Mesurer au mois 6 (domaine finances).** Le point donne PV = 2 000 k€, EV = 1 800 k€ et AC = 1 960 k€, d'où SPI = 0,90, CPI ≈ 0,92 et EAC ≈ 3 550 k€.

Mais les 1 960 k€ dépensés comprennent 160 k€ d'imprévus déjà payés sur la réserve : béton (30 k€ au mois 2), automate (70 k€ au mois 4), acier (60 k€ au mois 6). Ces aléas sont survenus sous une forme moins grave que le pire cas du registre.

Sans eux, les travaux ont coûté $1\,960 - 160 = 1\,800$ k€ pour 1 800 k€ de valeur acquise : leur rendement est exactement de 1. Le surcoût est entièrement expliqué par des risques identifiés et financés ; le vrai problème est le **retard**, que le comité traite par un plan de rattrapage du délai.

**Étape 4 — Consommer les réserves en gouvernance (domaine risques).** Au mois 8, le retard des robots coûte encore 40 k€. Chaque consommation correspond à une ligne du registre : le chef de projet la couvre sur la réserve pour imprévus, et la réserve de gestion n'est jamais ouverte.

À la fin, le coût vaut $3\,260 + 200 = 3\,460$ k€, sous la ligne de base de 3 500 k€, et $240 - 200 = 40$ k€ de réserve sont rendus.

```python run
# Réserves, point de valeur acquise et consommation des imprévus du projet d'usine
estimate, envelope = 3260, 3720
risks = {"robots": (0.25, 160), "béton": (0.10, 300), "automate": (0.35, 200),
         "acier": (0.40, 150), "formation": (0.20, 200)}
contingency = round(sum(p * impact for p, impact in risks.values()))
baseline = estimate + contingency
print(f"réserve pour imprévus = {contingency} k€ ; ligne de base = {baseline} k€")
print(f"réserve de gestion = {envelope - baseline} k€ ({(envelope - baseline) / baseline:.1%})")

pv, ev, ac = 2000, 1800, 1960
cpi, spi = ev / ac, ev / pv
print(f"mois 6 : CPI = {cpi:.2f}, SPI = {spi:.2f}, EAC = {estimate / cpi:.0f} k€")

consumed = {2: 30, 4: 70, 6: 60, 8: 40}
by_month_6 = sum(v for m, v in consumed.items() if m <= 6)
print(f"rendement des travaux seuls : {ev / (ac - by_month_6):.2f}")
total = sum(consumed.values())
print(f"coût final = {estimate + total} k€ ; réserve rendue = {contingency - total} k€")
```

![Dessin 5 — Graphe exact : la consommation cumulée de la réserve pour imprévus monte par paliers de 30, 100, 160 et 200 k€ aux mois 2, 4, 6 et 8, sous la ligne du budget de réserve 240 k€ et du plafond total 460 k€ ; 40 k€ rendus en fin de projet](img/pmbok-graphe-reserves.svg)

**Sur le graphe.**

- **Escalier bleu.** Chaque marche est un risque identifié qui survient : +30, +70, +60 puis +40 k€, soit 30, 100, 160 et 200 k€ cumulés.
- **Ligne orange.** Le budget de la réserve, 240 k€ ; l'écart final, $240 - 200 = 40$ k€, est rendu.
- **Ligne violette.** Le plafond de toutes les réserves, $240 + 220 = 460$ k€, n'est jamais approché.
- **Interprétation.** Au mois 6, les 160 k€ de la marche expliquent tout l'écart entre AC et EV : le CPI baisse sans que les travaux dérivent.

# Pièges classiques

> **Piège classique** : appliquer le PMBOK comme une méthode, processus par processus. Un petit projet interne de 80 k€ reçoit toute la panoplie : charte, registres, plans dans chaque domaine, suivi de la valeur acquise.
>
> Il passe 25 jours de gestion pour 400 jours de travail, soit $25 / (400 + 25) \approx 5{,}9\ \%$ du projet à se documenter, alors que son risque justifierait 2 à 3 %.
>
> Détection : le coût de la gestion, en jours, rapporté à la taille et au risque du projet.

> **Piège n°2** : payer des changements de périmètre avec la réserve pour imprévus. La réserve finance des **risques identifiés**, pas des ajouts.
>
> Sur un projet qui a absorbé trois demandes du client « sur la réserve », celle-ci est passée de 240 à 60 k€ au mois 5, alors que les risques réellement survenus ne valaient que 60 k€. Le vrai aléa suivant, l'automate à 70 k€, n'a plus trouvé que 60 k€.
>
> Détection : rapprocher chaque consommation de réserve d'une ligne du registre des risques ; une consommation sans risque associé est un changement de périmètre déguisé.

> **Piège n°3** : ne piloter que les finances (CPI, SPI) et oublier les six autres domaines. Un projet à CPI 1,02 et SPI 0,98 paraît impeccable.
>
> Puis les exploitants, jamais consultés (domaine « parties prenantes »), refusent la mise en service et bloquent la ligne trois semaines : $3 \times 38 = 114$ k€ de perte que les indices ne voyaient pas.
>
> Détection : un tableau de bord de comité qui ne contient que coût et délai ; chacun des 7 domaines doit y avoir au moins une ligne.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire un point de valeur acquise

**Difficulté : 1/5**

Au point du mois 3 d'un sous-projet de rénovation d'un pont roulant, on relève : PV = 120 k€, EV = 100 k€, AC = 125 k€.

1. Calculer les écarts CV et SV.
2. Calculer le CPI et le SPI.
3. Rédiger en une phrase l'état du projet pour le comité.

**Solution.**

1. **Écarts.** $\text{CV} = 100 - 125 = -25$ k€ ; $\text{SV} = 100 - 120 = -20$ k€.

2. **Indices.** $\text{CPI} = 100/125 = 0{,}80$ ; $\text{SPI} = 100/120 \approx 0{,}83$.

3. **Message.** Le projet est en retard et en surcoût : il a produit 20 k€ de travail de moins que prévu, et chaque euro dépensé n'a rapporté que 0,80 € de valeur.

::: demonstration

**Données.** PV = 120 k€ ; EV = 100 k€ ; AC = 125 k€.

**On cherche.** CV, SV, CPI et SPI.

**Raisonnement.** Démonstration directe : on applique les définitions du domaine finances.

Les deux écarts, en k€ :

$$\text{CV} = \text{EV} - \text{AC} = -25 \qquad \text{SV} = \text{EV} - \text{PV} = -20$$

Les deux indices :

$$\text{CPI} = \frac{100}{125} = 0{,}80 \qquad \text{SPI} = \frac{100}{120} \approx 0{,}83$$

**Conclusion.** CV = −25 k€ et SV = −20 k€ ; CPI = 0,80 et SPI ≈ 0,83 : le projet est en surcoût et en retard.

:::

```python run
PV, EV, AC = 120.0, 100.0, 125.0    # k€


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


print(f"CV = {fr(EV - AC, 0)} k€, SV = {fr(EV - PV, 0)} k€")
print(f"CPI = {fr(EV / AC, 2)}, SPI = {fr(EV / PV, 2)}")
```

![Exercice 1, barres exactes du point du mois 3, en k€ : PV 120 en gris, EV 100 en bleu, AC 125 en orange ; écart SV = −20 entre PV et EV, écart CV = −25 entre EV et AC ; CPI = 0,80 et SPI ≈ 0,83](img/pmbok-point-mois-3.svg)

**Sur le graphe.**

- **Barre bleue.** EV, la valeur du travail fait, est la plus basse : tout se mesure par rapport à elle.
- **Écart SV.** 20 k€ de travail prévu ne sont pas faits : retard.
- **Écart CV.** Le travail fait a coûté 25 k€ de plus que sa valeur : surcoût.
- **Interprétation.** Deux indices sous 1 : le comité doit voir les deux, car rattraper le retard coûtera encore plus cher.

## Exercice 2 — Chiffrer les réserves d'un atelier d'usinage

**Difficulté : 2/5**

Un sous-projet d'atelier a une estimation de 2 300 k€. Quatre risques sont identifiés :

- grève des transports : 20 %, 150 k€ ;
- capteurs défectueux : 30 %, 150 k€ ;
- retard de l'autorisation d'exploiter : 15 %, 400 k€ ;
- surcoût de l'énergie : 25 %, 260 k€.

La règle de l'entreprise fixe la réserve de gestion à 5 % de la ligne de base.

1. Calculer l'EMV de chaque risque et la réserve pour imprévus.
2. Calculer la ligne de base, puis le budget total.
3. Qui décide de quoi, et sur quelle couche ?

**Solution.**

1. Les EMV valent 30, 45, 60 et 65 k€ ; la réserve pour imprévus vaut 200 k€.

2. La ligne de base vaut 2 500 k€, la réserve de gestion 125 k€, le budget total 2 625 k€.

3. La réserve pour imprévus (200 k€) est dans la ligne de base : le chef de projet la consomme sur les risques identifiés, sous le contrôle du comité. La réserve de gestion (125 k€) est hors ligne de base : seule la direction l'ouvre, pour un risque inconnu.

::: demonstration

**Données.** Estimation 2 300 k€ ; probabilités $p = (0{,}20\,;\,0{,}30\,;\,0{,}15\,;\,0{,}25)$ ; impacts $I = (150\,;\,150\,;\,400\,;\,260)$ k€ ; réserve de gestion égale à 5 % de la ligne de base.

**On cherche.** La réserve pour imprévus, la ligne de base et le budget total.

**Raisonnement.** Démonstration directe : on applique la définition de l'EMV, puis la cascade du budget.

Chaque EMV est le produit de la probabilité par l'impact :

$$0{,}20 \times 150 = 30 \qquad 0{,}30 \times 150 = 45 \qquad 0{,}15 \times 400 = 60 \qquad 0{,}25 \times 260 = 65$$

La réserve pour imprévus est leur somme :

$$30 + 45 + 60 + 65 = 200$$

La ligne de base ajoute la réserve à l'estimation :

$$2\,300 + 200 = 2\,500$$

La réserve de gestion vaut 5 % de la ligne de base :

$$2\,500 \times 0{,}05 = 125$$

Le budget total ajoute la réserve de gestion :

$$2\,500 + 125 = 2\,625$$

**Conclusion.** La réserve pour imprévus vaut 200 k€, la ligne de base 2 500 k€ et le budget total 2 625 k€.

:::

```python run
estimate, management_rate = 2300, 0.05
risks = [(0.20, 150), (0.30, 150), (0.15, 400), (0.25, 260)]
emv = [round(p * impact) for p, impact in risks]
contingency = sum(emv)
baseline = estimate + contingency
management = round(baseline * management_rate)
print(f"EMV : {emv} ; réserve pour imprévus = {contingency} k€")
print(f"ligne de base = {baseline} k€ ; réserve de gestion = {management} k€")
print(f"budget total = {baseline + management} k€")
```

![Graphe — Exercice 2 : les quatre EMV (30, 45, 60, 65 k€) s'additionnent en une réserve de 200 k€, empilée au-dessus de l'estimation 2 300 k€ et de la réserve de gestion 125 k€, budget total 2 625 k€](img/pmbok-exo1-graphe.svg)

**Sur le graphe.**

- **Panneau 1.** Les quatre barres d'EMV (30, 45, 60, 65 k€) sont à la même échelle que leur somme, 200 k€.
- **Panneau 2.** Les couches de réserve paraissent minces face à l'estimation.
- **Interprétation.** L'aléa nommé pèse $200 / 2\,625 \approx 7{,}6\ \%$ du budget total, l'inconnu $125 / 2\,625 \approx 4{,}8\ \%$.

## Exercice 3 — Valeur acquise et réserves : le point qui déborde

**Difficulté : 3/5**

Les travaux d'un sous-projet sont estimés à 900 k€ : c'est le BAC sur lequel on mesure la valeur acquise. S'y ajoutent une réserve pour imprévus de 60 k€ et une réserve de gestion de 45 k€. Au point : PV = 400 k€, EV = 360 k€, AC = 405 k€.

1. Calculer le CPI et le SPI.
2. Calculer l'EAC, à CPI constant.
3. L'EAC tient-il dans le budget total ?

**Solution.**

1. $\text{CPI} \approx 0{,}89$ et $\text{SPI} = 0{,}90$.

2. $\text{EAC} = 1\,012{,}5$ k€.

3. Non. Le budget total vaut $900 + 60 + 45 = 1\,005$ k€ : l'EAC le dépasse de 7,5 k€. Les deux réserves réunies (105 k€) ne couvrent pas la dérive prévue de 112,5 k€.

Le comité doit décider d'un plan de rattrapage sur les causes ou d'une réduction du périmètre, pas seulement « puiser dans les réserves ».

::: demonstration

**Données.** $\text{BAC} = 900$, $\text{PV} = 400$, $\text{EV} = 360$, $\text{AC} = 405$ (k€) ; réserves 60 et 45 k€.

**On cherche.** Le CPI, le SPI, l'EAC, et sa position par rapport au budget total.

**Raisonnement.** Démonstration directe : on applique les définitions des indices, puis la prévision à rendement constant.

L'indice de performance des coûts vaut :

$$\text{CPI} = \frac{360}{405} = \frac{8}{9} \approx 0{,}89$$

L'indice de performance des délais vaut :

$$\text{SPI} = \frac{360}{400} = 0{,}90$$

On garde la fraction exacte du CPI pour la prévision :

$$\text{EAC} = \frac{900}{8/9} = \frac{900 \times 9}{8} = 1\,012{,}5$$

Le budget total vaut :

$$900 + 60 + 45 = 1\,005$$

On compare la prévision au budget total :

$$1\,012{,}5 - 1\,005 = 7{,}5 > 0$$

**Conclusion.** Avec $\text{CPI} \approx 0{,}89$ et $\text{SPI} = 0{,}90$, l'EAC vaut 1 012,5 k€ et dépasse le budget total de 1 005 k€ de 7,5 k€ : aucune réserve ne couvre ce reste.

:::

```python run
bac, contingency, management = 900, 60, 45
pv, ev, ac = 400, 360, 405
cpi, spi = ev / ac, ev / pv
eac = bac / cpi
total = bac + contingency + management
print(f"CPI = {cpi:.2f} ; SPI = {spi:.2f}")
print(f"EAC = {eac:.1f} k€ ; budget total = {total} k€ ; dépassement = {eac - total:.1f} k€")
```

![Graphe — Exercice 3 : barres PV 400, EV 360 et AC 405 k€ au pointage, et jauge des seuils où l'EAC de 1 012,5 k€ franchit le budget total de 1 005 k€ de 7,5 k€](img/pmbok-exo2-graphe.svg)

**Sur le graphe.**

- **Panneau 1.** La barre EV (360) est 40 k€ sous PV (SV = −40) et 45 k€ sous AC (CV = −45) : le surcoût domine légèrement le retard.
- **Panneau 2.** La zone rouge, entre 1 005 et 1 012,5 k€, mesure les 7,5 k€ qu'aucune réserve ne couvre.
- **Interprétation.** C'est la seule part de la dérive qui exige une décision de périmètre ou de rendement.

## Exercice 4 — Deux EAC et l'effort pour revenir au budget

**Difficulté : 3/5**

Le sous-projet d'un poste de peinture a un BAC de 600 k€. Au point : PV = 270 k€, EV = 240 k€, AC = 300 k€.

Le dépassement vient d'une panne de compresseur, réparée et qui ne se reproduira pas, selon le chef de projet.

1. Calculer le CPI, puis l'EAC si le rendement actuel se maintient.
2. Calculer l'EAC si l'écart est accidentel : le reste du travail coûte son budget, $\text{EAC} = \text{AC} + (\text{BAC} - \text{EV})$.
3. On appelle TCPI le rendement nécessaire sur le travail restant pour finir au BAC : $\text{TCPI} = (\text{BAC} - \text{EV})/(\text{BAC} - \text{AC})$. Le calculer et conclure.

**Solution.**

1. **Rendement constant.** $\text{CPI} = 240/300 = 0{,}80$ ; $\text{EAC} = 600/0{,}80 = 750$ k€.

2. **Écart accidentel.** $\text{EAC} = 300 + (600 - 240) = 660$ k€.

3. **TCPI.** $(600 - 240)/(600 - 300) = 360/300 = 1{,}20$ : il faudrait produire 1,20 € de valeur par euro dépensé jusqu'à la fin, alors que l'équipe en produit 0,80. Le BAC de 600 k€ n'est plus tenable ; l'EAC à annoncer est entre 660 et 750 k€, selon que la panne est vraiment isolée.

::: demonstration

**Données.** BAC = 600 k€ ; PV = 270 k€ ; EV = 240 k€ ; AC = 300 k€.

**On cherche.** Le CPI, deux EAC et le TCPI.

**Raisonnement.** Démonstration directe : on applique chaque formule ; les deux EAC diffèrent par l'hypothèse sur le travail restant, $\text{BAC} - \text{EV}$.

Indice de coût et EAC à rendement constant :

$$\text{CPI} = \frac{240}{300} = 0{,}80 \qquad \text{EAC}_1 = \frac{600}{0{,}80} = 750$$

Si le reste coûte son budget, on ajoute le travail restant au coût déjà engagé :

$$\text{EAC}_2 = 300 + (600 - 240) = 660$$

Le TCPI rapporte le travail restant au budget restant :

$$\text{TCPI} = \frac{600 - 240}{600 - 300} = 1{,}20$$

**Conclusion.** L'EAC vaut 750 k€ si le rendement reste à 0,80, et 660 k€ si la panne était accidentelle ; tenir le BAC demanderait un rendement de 1,20, une fois et demie l'actuel.

:::

```python run
BAC, PV, EV, AC = 600.0, 270.0, 240.0, 300.0    # k€


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


cpi = EV / AC
print(f"CPI = {fr(cpi, 2)}")
print(f"EAC à rendement constant = {fr(BAC / cpi, 0)} k€")
print(f"EAC si l'écart est accidentel = {fr(AC + (BAC - EV), 0)} k€")
tcpi = (BAC - EV) / (BAC - AC)
print(f"TCPI = {fr(tcpi, 2)}, soit {fr(tcpi / cpi, 2)} fois le rendement actuel")
```

![Exercice 4, graphe exact du coût cumulé AC en k€ en fonction de la valeur acquise EV en k€, de 0 à 600 : point actuel EV 240, AC 300 ; droite orange de pente 1 / CPI = 1,25 jusqu'à l'EAC de 750 k€ ; droite violette de pente 1 jusqu'à 660 k€ ; droite verte vers le BAC de 600 k€, pente 1 / TCPI ≈ 0,83 ; diagonale grise AC = EV](img/pmbok-eac-tcpi.svg)

**Sur le graphe.**

- **Droite orange.** Si chaque euro de valeur continue de coûter 1,25 €, on finit à 750 k€.
- **Droite violette.** Si le reste coûte son budget, on finit à 660 k€.
- **Droite verte.** Revenir à 600 k€ demande une pente de 0,83 : faire mieux que le budget sur tout le reste du projet.
- **Interprétation.** Un TCPI au-dessus de 1,1 signale en pratique un BAC à réviser, pas un effort à demander à l'équipe.

## Exercice 5 — Quand un risque se produit : remettre la réserve à jour

**Difficulté : 4/5**

On reprend l'atelier d'usinage de l'exercice 2 : estimation 2 300 k€, réserve pour imprévus de 200 k€ (EMV des quatre risques), réserve de gestion de 5 % de la ligne de base.

À mi-projet :

- la grève des transports (20 %, 150 k€) s'est produite et a coûté 150 k€ ;
- le risque des capteurs défectueux (30 %, 150 k€) est clos : le lot reçu est conforme ;
- les deux autres risques sont inchangés : autorisation d'exploiter (15 %, 400 k€) et énergie (25 %, 260 k€).

1. Calculer la réserve pour imprévus restante.
2. Calculer l'EMV des risques encore ouverts et le déficit de couverture.
3. Qui doit combler ce déficit, et avec quelle réserve ? Que reste-t-il ensuite en réserve de gestion ?

**Solution.**

1. **Réserve restante.** $200 - 150 = 50$ k€ : la grève a consommé cinq fois son EMV de 30 k€.

2. **Risques ouverts.** $0{,}15 \times 400 + 0{,}25 \times 260 = 60 + 65 = 125$ k€. Déficit : $125 - 50 = 75$ k€. Les 45 k€ du risque capteurs, clos, ne reviennent pas : ils ont servi à payer la grève.

3. **Gouvernance.** La réserve de gestion vaut $5 \% \times 2\,500 = 125$ k€. Le chef de projet ne peut pas l'ouvrir : il présente le déficit au comité, et la direction décide d'y prendre 75 k€, ce qui lui laisse 50 k€ pour les risques inconnus.

::: demonstration

**Données.** Réserve pour imprévus 200 k€ ; grève survenue, 150 k€ ; risques ouverts (0,15 ; 400) et (0,25 ; 260) ; ligne de base $2\,300 + 200 = 2\,500$ k€ ; réserve de gestion 5 %.

**On cherche.** La réserve restante, l'EMV ouvert, le déficit et la réserve de gestion restante.

**Raisonnement.** Démonstration directe : la réserve pour imprévus est un pot commun ; on y retire le coût réel des risques survenus, et on la compare à l'EMV des risques encore ouverts.

Réserve restante, puis EMV des risques ouverts :

$$200 - 150 = 50 \qquad 0{,}15 \times 400 + 0{,}25 \times 260 = 125$$

Déficit à couvrir et réserve de gestion :

$$125 - 50 = 75 \qquad 0{,}05 \times 2\,500 = 125$$

Après l'ouverture de 75 k€ par la direction, il reste $125 - 75 = 50$ k€ en réserve de gestion.

**Conclusion.** Il reste 50 k€ pour 125 k€ de risques ouverts : la direction doit ouvrir 75 k€ de la réserve de gestion, qui tombe à 50 k€.

:::

```python run
INITIAL_RESERVE = 200.0      # k€, somme des quatre EMV
STRIKE_COST = 150.0          # k€, risque survenu
OPEN_RISKS = [(0.15, 400.0), (0.25, 260.0)]
ESTIMATE = 2300.0            # k€
MANAGEMENT_RATE = 0.05


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


left = INITIAL_RESERVE - STRIKE_COST
open_emv = sum(p * impact for p, impact in OPEN_RISKS)
gap = open_emv - left
management = MANAGEMENT_RATE * (ESTIMATE + INITIAL_RESERVE)
print(f"réserve pour imprévus restante : {fr(left, 0)} k€")
print(f"EMV des risques ouverts : {fr(open_emv, 0)} k€, déficit : {fr(gap, 0)} k€")
print(f"réserve de gestion : {fr(management, 0)} k€, "
      f"reste après ouverture : {fr(management - gap, 0)} k€")
```

![Exercice 5, barres exactes en k€ : au départ, réserve pour imprévus 200 = 30 + 45 + 60 + 65 ; à mi-projet, 150 consommés par la grève, 50 restants contre 125 d'EMV ouvert (60 + 65), déficit de 75 en rouge ; réserve de gestion 125, dont 75 ouverts par la direction et 50 restants](img/pmbok-reserve-mi-projet.svg)

**Sur le graphe.**

- **Première barre.** Les quatre EMV empilés font les 200 k€ de départ.
- **Deuxième barre.** La grève en a pris 150 : il ne reste que 50 k€ face à 125 k€ de risques ouverts.
- **Troisième barre.** La réserve de gestion comble les 75 k€ manquants, sur décision de la direction.
- **Interprétation.** Une réserve calculée par EMV n'est juste qu'en moyenne : un seul risque survenu peut la vider.

## Exercice 6 — La réserve presque vide à trois mois de la fin

**Difficulté : 4/5**

Un sous-projet d'intégration est à 3 mois de la fin. Sa réserve pour imprévus ne vaut plus que 60 k€. Deux risques restent : le retard du robot de soudage (35 %, 200 k€) et la requalification des essais (15 %, 100 k€). La réserve de gestion reste disponible, mais son ouverture relève de la direction.

Trois options :

- **A**, ne rien faire ;
- **B**, acheter le robot à l'avance avec une pénalité de retard au contrat : 45 k€ payés sur la réserve pour imprévus, qui font passer la probabilité du retard de 35 % à 5 % ;
- **C**, reporter la cellule de soudage 2 : 180 k€ de périmètre en moins, plus de risque robot, et une capacité de 46 600 unités par an au lieu de 48 300.

1. Calculer l'EMV des risques restants et le déficit de couverture sans action.
2. Calculer la dépense attendue de chaque option.
3. Quelle option retenir, et qui doit la décider ?

![Dessin — Exercice 6 : réserve restante 60 k€, risques résiduels 70 + 15 = 85 k€, et les trois options A (85 k€ attendus), B (70 k€ attendus, décision retenue) et C (15 k€ mais −180 k€ de périmètre)](img/pmbok-exo3-decision.svg)

**Solution.**

1. Les risques restants valent 85 k€ d'EMV, pour 60 k€ de réserve : il manque 25 k€, qu'il faudrait demander sur la réserve de gestion.

2. A : 85 k€ attendus. B : 70 k€ attendus, dont 10 k€ seulement au-delà de la réserve. C : 15 k€ attendus, mais 180 k€ de périmètre en moins et une capacité ramenée de +15 % à environ +11 %.

3. **Option B**, que le chef de projet fait valider au comité dès maintenant. C'est la seule qui réduit la dépense attendue **et** le recours à la réserve de gestion, sans toucher au périmètre.

C paraît la moins chère, mais elle détruit de la valeur livrée. A n'est pas une option : elle renvoie la décision à la direction, en fin de projet, sous pression.

::: demonstration

**Données.** Réserve restante 60 k€ ; risque robot $p = 0{,}35$, $I = 200$ k€ ; risque essais $p = 0{,}15$, $I = 100$ k€ ; option B : coût 45 k€, probabilité du retard ramenée à 0,05.

**On cherche.** La dépense attendue de A et de B, et la part qui dépasse la réserve.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule la dépense attendue pour chaque option.

Option A : la dépense attendue est la somme des EMV.

$$0{,}35 \times 200 + 0{,}15 \times 100 = 70 + 15 = 85$$

Le déficit de A par rapport à la réserve vaut :

$$85 - 60 = 25$$

Option B : le risque robot devient $0{,}05 \times 200 = 10$, et l'on ajoute le coût de l'atténuation.

$$45 + 10 + 15 = 70$$

Après l'atténuation, il reste $60 - 45 = 15$ k€ de réserve, face à 25 k€ d'EMV :

$$25 - 15 = 10$$

**Conclusion.** B coûte 70 k€ attendus contre 85 k€ pour A, et ne laisse que 10 k€ à demander à la direction contre 25 k€ : B est meilleure que A sur les deux critères.

:::

```python run
reserve = 60
robot, tests = (0.35, 200), (0.15, 100)
emv_a = robot[0] * robot[1] + tests[0] * tests[1]
emv_b = 0.05 * robot[1] + tests[0] * tests[1]
spend_b = 45 + emv_b
print(f"A : dépense attendue {emv_a:.0f} k€, au-delà de la réserve {emv_a - reserve:.0f} k€")
print(f"B : dépense attendue {spend_b:.0f} k€, au-delà de la réserve {emv_b - (reserve - 45):.0f} k€")
print(f"C : dépense attendue {tests[0] * tests[1]:.0f} k€, capacité {46600 / 42000 - 1:.0%} au lieu de 15 %")
```

**Sur le schéma.**

- **Carte A.** 85 k€ attendus, dont 25 k€ à demander en fin de projet.
- **Carte B.** $45 + 25 = 70$ k€ attendus, avec le badge de décision.
- **Carte C.** Le chiffre le plus bas, 15 k€, mais 46 600 unités par an au lieu de 48 300.
- **Interprétation.** La décision se lit sur deux axes à la fois, dépense attendue et périmètre livré, jamais sur un seul chiffre.

## Exercice 7 — La réserve de 200 k€ nous couvre-t-elle ? (exercice pivot : loi du coût des risques)

**Difficulté : 5/5**

On reprend les quatre risques de l'atelier d'usinage de l'exercice 2, supposés indépendants : grève (20 %, 150 k€), capteurs (30 %, 150 k€), autorisation d'exploiter (15 %, 400 k€), énergie (25 %, 260 k€). La réserve pour imprévus vaut la somme des EMV, 200 k€ ; la réserve de gestion, 125 k€.

Le directeur demande : « Avec ces deux réserves, quelle est la probabilité de ne pas les dépasser ? »

1. Calculer la probabilité qu'aucun risque ne survienne, puis celle que le coût total des risques soit d'au plus 200 k€.
2. Calculer la probabilité que le coût total tienne dans les deux réserves, 325 k€.
3. Une étude de sol anticipée, à 20 k€ payés sur la réserve de gestion, ramène la probabilité du risque d'autorisation de 15 % à 5 %. Calculer la nouvelle probabilité de tenir dans les réserves, et conclure.

![Exercice 7 : registre des quatre risques de l'atelier, barres de leur impact en k€ (150, 150, 400, 260) avec leur probabilité (20 %, 30 %, 15 %, 25 %) et leur EMV (30, 45, 60, 65) ; réserve pour imprévus 200 k€, réserve de gestion 125 k€ ; le risque d'autorisation, 400 k€, dépasse à lui seul les deux réserves](img/pmbok-registre-risques.svg)

**Rappel.** [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : si des événements sont indépendants, la probabilité qu'ils se produisent tous est le produit de leurs probabilités, et l'événement contraire de $A$ a la probabilité $1 - P(A)$.

**Rappel.** [Cycle de vie](cycle-de-vie.md) : le coût espéré d'une option est son coût certain plus la probabilité de l'aléa multipliée par son coût ; c'est une moyenne, pas une garantie.

**Solution.**

1. **Au plus 200 k€.** Aucun risque : $0{,}8 \times 0{,}7 \times 0{,}85 \times 0{,}75 \approx 0{,}357$. Grève seule : $0{,}2 \times 0{,}7 \times 0{,}85 \times 0{,}75 \approx 0{,}089$. Capteurs seuls : $0{,}8 \times 0{,}3 \times 0{,}85 \times 0{,}75 = 0{,}153$. Toute autre combinaison dépasse 200 k€ : $P(\text{coût} \leq 200) \approx 0{,}599$.

2. **Au plus 325 k€.** On ajoute l'énergie seule, 260 k€ (probabilité 0,119), et la grève avec les capteurs, 300 k€ (0,038) : $P(\text{coût} \leq 325) \approx 0{,}7565$.

3. **Étude de sol.** Avec 5 %, les mêmes combinaisons pèsent davantage : $P(\text{coût} \leq 305) \approx 0{,}8455$, avec une réserve de gestion ramenée à 105 k€. L'étude coûte 20 k€ et fait gagner 9 points de couverture.

**Décision : les deux réserves ne couvrent les risques que 3 fois sur 4, car le risque d'autorisation les dépasse à lui seul. On finance l'étude de sol sur la réserve de gestion (couverture 85 %), plutôt que de porter la réserve pour imprévus aux 410 k€ d'une couverture à 90 %.**

::: demonstration

**Données.** Quatre risques indépendants $(p_i, I_i)$ : (0,2 ; 150), (0,3 ; 150), (0,15 ; 400), (0,25 ; 260) ; réserves 200 et 125 k€ ; étude de sol 20 k€, $p_3$ ramené à 0,05.

**On cherche.** $P(\text{coût} \leq 200)$, $P(\text{coût} \leq 325)$, puis $P(\text{coût} \leq 305)$ après l'étude.

**Raisonnement.** Démonstration directe : on énumère les combinaisons de risques dont le coût reste sous le seuil ; chacune a pour probabilité le produit des $p_i$ des risques survenus et des $1 - p_i$ des autres, par indépendance ; on additionne ces combinaisons, qui sont incompatibles.

Combinaisons d'au plus 200 k€ : aucun risque, la grève seule ou les capteurs seuls.

$$P(\text{coût} \leq 200) = 0{,}357 + 0{,}089\,25 + 0{,}153 = 0{,}599\,25$$

Entre 200 et 325 k€, deux combinaisons s'ajoutent : l'énergie seule (260 k€) et la grève avec les capteurs (300 k€).

$$0{,}8 \times 0{,}7 \times 0{,}85 \times 0{,}25 = 0{,}119 \qquad 0{,}2 \times 0{,}3 \times 0{,}85 \times 0{,}75 = 0{,}038\,25$$

D'où $P(\text{coût} \leq 325) = 0{,}599\,25 + 0{,}119 + 0{,}038\,25 = 0{,}756\,5$. Avec $p_3 = 0{,}05$, le facteur 0,85 devient 0,95 dans les cinq combinaisons, qui sont les seules sous 305 k€ :

$$P(\text{coût} \leq 305) = 0{,}756\,5 \times \frac{0{,}95}{0{,}85} \approx 0{,}845\,5$$

**Conclusion.** Les deux réserves couvrent le coût des risques avec une probabilité de 0,7565 ; l'étude de sol la porte à 0,8455, pour 20 k€.

:::

```python run
from itertools import product

RISKS = [(0.20, 150), (0.30, 150), (0.15, 400), (0.25, 260)]   # (p, k€)
CONTINGENCY, MANAGEMENT = 200, 125     # k€
STUDY_COST, MITIGATED_P = 20, 0.05
RESERVE_90 = 410                       # k€, plus petit montant couvert à 90 %


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


def coverage(risks, budget):
    """Probability that the total cost of independent risks stays within budget."""
    total = 0.0
    for outcome in product([False, True], repeat=len(risks)):
        probability, cost = 1.0, 0
        for (p, impact), happens in zip(risks, outcome):
            probability *= p if happens else 1 - p
            cost += impact if happens else 0
        total += probability if cost <= budget else 0.0
    return total


print(f"EMV totale : {fr(sum(p * i for p, i in RISKS), 0)} k€")
print(f"P(coût <= {CONTINGENCY}) = {fr(coverage(RISKS, CONTINGENCY), 4)}")
both = CONTINGENCY + MANAGEMENT
print(f"P(coût <= {both}) = {fr(round(coverage(RISKS, both), 6), 4)}")
mitigated = [RISKS[0], RISKS[1], (MITIGATED_P, RISKS[2][1]), RISKS[3]]
budget = both - STUDY_COST
print(f"avec l'étude : P(coût <= {budget}) = {fr(round(coverage(mitigated, budget), 6), 4)}")
print(f"réserve pour couvrir 90 % sans étude : {RESERVE_90} k€, "
      f"P = {fr(coverage(RISKS, RESERVE_90), 3)}")
```

![Exercice 7, graphe exact en escalier de la probabilité que le coût total des risques reste sous un montant donné, de 0 à 1 000 k€ : sans étude en bleu, 0,357 à 0, 0,599 à 150, 0,718 à 260, 0,757 à 300, 0,900 à 410 ; avec l'étude en vert, 0,670 à 150 et 0,846 à 300 ; tirets orange à 200 k€ (réserve pour imprévus) et à 325 k€ (deux réserves)](img/pmbok-couverture-reserves.svg)

**Sur le graphe.**

- **Escalier bleu.** À 200 k€, la courbe est à 0,599 ; à 325 k€, à 0,757 : la réserve calculée par EMV couvre à peine plus d'une fois sur deux.
- **Marche à 400 k€.** Le risque d'autorisation fait monter la courbe tard : c'est lui qui retient la couverture.
- **Escalier vert.** Avec l'étude de sol, la courbe passe à 0,846 dès 300 k€.
- **Interprétation.** L'EMV dimensionne une réserve en moyenne ; pour savoir si elle protège, il faut la loi du coût total, et elle désigne le risque à traiter en premier.

# Ce qu'il faut retenir

- Le PMBOK est un référentiel de connaissances, pas une méthode : on y pioche, on ne l'applique pas de bout en bout.

  - $\boldsymbol{\text{PMBOK} \ne \text{méthode} : \text{vocabulaire, domaines, outils}}$

- Les 5 domaines de focalisation (anciens groupes de processus) se déroulent à chaque phase du cycle de vie ; ils ne sont pas les phases elles-mêmes.

  - $\boldsymbol{5 \text{ focalisations} \times \text{chaque phase}}$

- Chaque risque identifié est chiffré par sa valeur monétaire espérée, et leur somme finance la réserve pour imprévus.

  - $\boldsymbol{\text{EMV}_i = p_i \times I_i}$
- La cascade du budget sépare ce que le chef de projet consomme (ligne de base) de ce que la direction ouvre (réserve de gestion).

  - $\boldsymbol{\text{ligne de base} = \text{estimation} + \sum \text{EMV}_i}$

  - $\boldsymbol{\text{budget total} = \text{ligne de base} + \text{réserve de gestion}}$

- Le domaine finances reprend les trois courbes de la valeur acquise : PV, EV, AC, et les indices qui en dérivent.

  - $\boldsymbol{\text{CPI} = \text{EV} / \text{AC}} \qquad \boldsymbol{\text{SPI} = \text{EV} / \text{PV}}$

- Un CPI sain ne garantit rien sur les six autres domaines : la gouvernance regarde les sept (PMBOK, 8e édition).

  - $\boldsymbol{7 \text{ domaines} : \text{gouvernance} \to \text{risques}}$

- Actifs de processus et facteurs d'environnement distinguent ce que l'entreprise possède de ce qu'elle subit.

  - $\boldsymbol{\text{APO} : \text{on les choisit} \quad \text{FEP} : \text{on les encadre}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Situer PMBOK, PRINCE2 et Scrum | Référentiel / méthode / cadre | Ce que la méthode représente |
| Organiser le travail d'une phase | 5 domaines de focalisation déroulés à chaque phase | Les 5 domaines de focalisation |
| Auditer la santé d'un projet | Les 7 domaines de performance, un chiffre chacun | Les 7 domaines de performance |
| Mesurer l'avancement objectivement | PV, EV, AC ; CPI = EV/AC, SPI = EV/PV | Domaine finances |
| Chiffrer un risque | EMV = probabilité × impact | Domaine risques |
| Bâtir le budget en cascade | Base = estimation + Σ EMV ; total = base + réserve de gestion | Domaine risques |
| Savoir qui peut dépenser quoi | Imprévus : chef de projet ; gestion : direction | Dessin 3 |
| Distinguer possédé et subi | APO (gabarits, leçons) vs FEP (taux, réglementation) | APO et FEP |
| Préparer la consolidation portefeuille | CPI, SPI, EAC, réserves au format commun | Le lien dans le fil rouge |
| Décider quand la réserve s'épuise | Dépense attendue par option, EMV résiduel, gouvernance | Exercice 6 |
| Lire un point de valeur acquise | CV = EV − AC, SV = EV − PV, CPI, SPI | Exercice 1 |
| Choisir l'EAC à annoncer | BAC/CPI si le rendement dure, AC + (BAC − EV) si l'écart est accidentel ; TCPI | Exercice 4 |
| Remettre la réserve à jour après un risque survenu | réserve restante face à l'EMV des risques ouverts ; déficit à la direction | Exercice 5 |
| Savoir si les réserves protègent | loi du coût total des risques indépendants, P(coût ≤ réserve) | Exercice 7 |

# Ressources et liens

- [Rechercher : PMBOK 8e édition, domaines de performance](https://www.youtube.com/results?search_query=pmbok+8th+edition+performance+domains+explained)
- [Rechercher : PMBOK 8e édition, domaines de performance et charte de projet](https://www.youtube.com/results?search_query=pmbok+8+domaines+de+performance+charte+projet)
- [Rechercher : réserve pour imprévus et réserve de gestion](https://www.youtube.com/results?search_query=contingency+reserve+management+reserve+PMP)
- [Rechercher : certification PMP préparation domaines](https://www.youtube.com/results?search_query=PMP+certification+preparation+performance+domains)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
