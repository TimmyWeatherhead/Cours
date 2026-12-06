---
titre: PMBOK : la boîte à outils complète du chef de projet
niveau: avance
classe: BAC+2
tags: [transversal, pmbok, referentiel]
ordre: 6
resume: Le PMBOK n'est pas une méthode mais le référentiel de connaissances du métier : 5 groupes de processus, 8 domaines de performance, réserves chiffrées et mesure EVM. Ce dernier maillon du fil prédictif assemble la boîte à outils complète et prépare le pilotage de portefeuille.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PMBOK Guide (PMI)** · **Vient de** : [Cycle de vie](cycle-de-vie.md), [Cycle en V](cycle-en-v.md), [Waterfall et chemin critique](waterfall-chemin-critique.md), [PRINCE2](prince2.md), [Stage-Gate](stage-gate.md) · **Sert à** : le pilotage du portefeuille (fil 4), [Portefeuille de projets](../fil-4-pilotage/portefeuille.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 17 juin 2021), 2e et 3e années au BO spécial n° 4 du 26 mai 2022 · ressources R3.08 et R4.07 « Organisation et pilotage industriel » ; référentiel du métier : PMBOK Guide 7e édition (PMI) et ISO 21502:2020

# Ce que la méthode représente

## Un référentiel de connaissances, pas une méthode

Les maillons précédents du fil ont chacun apporté une pièce : le [cycle de vie](cycle-de-vie.md) et le [cycle en V](cycle-en-v.md) dessinent le squelette du projet, [Waterfall et le chemin critique](waterfall-chemin-critique.md) le séquencent, [PRINCE2](prince2.md) encadre les décisions par étapes et tolérances, [Stage-Gate](stage-gate.md) tranchera la valeur aux portes. Il reste un problème : ces cadres emploient chacun leur vocabulaire, et un chef de projet qui passe d'une usine à un chantier puis à un projet informatique réinvente ses outils à chaque fois. Le PMBOK (*Project Management Body of Knowledge*, PMI) répond à ce problème : c'est un **référentiel de connaissances**, pas une méthode. Il ne dit pas « faites ceci dans cet ordre » (c'est le travail d'une méthode comme PRINCE2), ni « tenez ces trois cérémonies » (c'est le travail d'un cadre comme Scrum). Il recense ce que le métier sait faire, avec un vocabulaire partagé, et laisse le chef de projet choisir.

La distinction change tout sur le terrain :

| | PMBOK | PRINCE2 | Scrum |
|---|---|---|---|
| Nature | référentiel de connaissances | méthode prescriptive | cadre minimal |
| Ce qu'il dit | ce qui existe et à quoi cela sert | qui décide quoi, quand, sur quelles preuves | qui fait quoi dans le sprint |
| Ce qu'il laisse libre | presque tout : on pioche | peu : principes et rôles obligatoires | les pratiques d'ingénierie |
| Échec s'il est mal utilisé | bureaucratie (tout appliquer) | rigidité sur un projet exploratoire | chaos sans discipline technique |

Un référentiel se consulte comme un dictionnaire : personne ne « fait du PMBOK », on s'appuie sur lui pour structurer sa gouvernance, nommer les choses de la même façon que ses fournisseurs et son PMO, et préparer la certification PMP qui teste ces connaissances.

::: facile
Le PMBOK (guide de gestion de projet) est un livre de référence.
C'est comme un **dictionnaire**.
Il donne des mots et des bonnes pratiques communes.
Il laisse le choix de la méthode.
:::

## Les 5 groupes de processus, déroulés à chaque phase

Le PMBOK organise le travail du chef de projet en **5 groupes de processus** : démarrage, planification, exécution, contrôle (surveillance et maîtrise) et clôture. L'erreur la plus répandue est de les confondre avec des **phases** du cycle de vie. Ils n'en sont pas : les 5 groupes se déroulent **à chaque phase**. La phase « études » du projet d'usine démarre (autorisation d'étape), planifie (planning et budget d'études), exécute (études, choix des fournisseurs), contrôle (jalons, CPI/SPI) et clôture (études acceptées) — exactement comme la phase « travaux » qui la suit. Sur le projet de modernisation d'usine des maillons précédents (phases de 0,15, 1,10, 1,40 et 1,09 M€), la matrice ci-dessous montre cette répétition.

```mermaid
flowchart TB
    D["Démarrage<br/>charte, sponsor nommé"] --> P["Planification<br/>WBS, planning, réserves"]
    P --> E["Exécution<br/>travaux, achats, équipe"]
    E --> C["Contrôle<br/>CPI, SPI, jalons"]
    C -->|écarts constatés| P
    C --> CL["Clôture<br/>réception, bilan, leçons"]
    PH["Chaque phase du cycle de vie<br/>études, travaux, mise en service…"] -.->|déroule les 5 groupes| D
```

![Dessin 1 — Matrice des 5 groupes de processus (démarrage, planification, exécution, contrôle, clôture) croisés avec les 4 phases du projet d'usine : chaque colonne contient les cinq, de la charte du projet à la levée des réserves](img/pmbok-matrice.svg)

La ligne « démarrage » illustre le point clé : elle n'existe pas qu'au début du projet. Chaque phase reçoit sa **charte** — le document qui nomme le chef de projet, lui donne son autorité et fixe les objectifs de la phase. Sans elle, la phase « mise en service » démarre par un courriel de plus, sans budget ni décideur identifié.

::: facile
Le guide décrit 5 groupes d'actions.
Démarrer, planifier, exécuter, contrôler, clôturer.
On refait ces 5 groupes à chaque phase du projet.
:::

## Les 8 domaines de performance

La 7ᵉ édition du PMBOK remplace l'ancienne liste de domaines de connaissances par **8 domaines de performance** : huit angles sous lesquels on regarde un projet pour savoir s'il est sain. Chaque domaine pose une question, et un projet industriel bien gouverné peut répondre à chacune avec un chiffre.

![Dessin 2 — Roue des 8 domaines de performance autour du projet : parties prenantes, équipe, approche et cycle de vie, planification, travail du projet, livraison, mesure, incertitude, chacun avec sa question](img/pmbok-roue-domaines.svg)

| # | Domaine | Question posée | Exemple industriel chiffré (projet d'usine) |
|---|---|---|---|
| 1 | Parties prenantes | Qui gagne ou perd, et qui peut bloquer ? | 14 parties prenantes cartographiées, 3 en « gérer de près » ; la ligne arrêtée coûte 38 k€ par semaine, et le chef d'atelier peut la faire durer si la formation glisse |
| 2 | Équipe | Quelles compétences, quel rythme ? | 9 internes à 58 €/h, 6 automaticiens externes à 96 €/h ; le compagnonnage réduit l'assistance externe de 320 h, soit 320 × 38 = 12 160 € d'économie |
| 3 | Approche et cycle de vie | Prédictif, itératif ou hybride, lot par lot ? | Prédictif sur le génie civil (exigences figées), sprints de 2 semaines sur l'intégration automate (35 scénarios d'essai découverts en avançant) |
| 4 | Planification | Quelle séquence, quel budget, quelles marges ? | WBS de 5 lots, chemin critique de 22 semaines, marge totale de 9 jours ; le lot électricité n'a que 6 jours de marge, pas plus |
| 5 | Travail du projet | Comment exécuter, acheter, gérer les connaissances ? | 47 commandes fournisseurs ; regrouper 12 commandes de câbles en une seule économise 8 k€ et 3 semaines de délai |
| 6 | Livraison | Ce qui est livré répond-il au besoin ? | Critères d'acceptation par lot ; l'automate passe la qualification avec 206 cas sur 210 (98 %, seuil 95 %) |
| 7 | Mesure | Où en est-on, en valeur, pas en impressions ? | Au mois 6 : PV 2 000 k€, EV 1 800 k€, AC 1 950 k€, d'où CPI 0,92 et SPI 0,90 |
| 8 | Incertitude | Quels risques, quelles réserves, qui décide ? | Réserve pour imprévus de 240 k€ (somme des EMV), réserve de gestion de 220 k€ (voir dessin 3) |

Les domaines ne sont pas des étapes ni des tâches : ce sont des **points de vigilance permanents**. Un projet peut être vert sur la mesure (coût et délai) et rouge sur les parties prenantes — c'est précisément pour cela qu'il y en a huit.

::: facile
Le guide regarde le projet sous 8 angles.
Par exemple : l'équipe, la planification, les risques.
Ces angles sont des points à surveiller tout le temps.
:::

## Ce que le PMBOK apporte — et ce qui ne suffit pas

Le PMBOK sert d'abord à trois choses : **parler la même langue** (un « jalon », une « réserve », une « charte » signifient la même chose chez le client, le fournisseur et le PMO), **structurer la gouvernance** (les 8 domaines forment la check-list d'audit d'un PMO), et **préparer la certification PMP** qui valide ces connaissances. Il ne suffit pas, lui seul, à mener un projet : il ne dit pas dans quel ordre décider (PRINCE2 le fait), ni quand tuer un produit (Stage-Gate), ni comment organiser l'équipe au quotidien (Scrum, Kanban). Et il ne remplace pas le jugement : les domaines disent *quoi regarder*, pas *quoi décider*. C'est le sens du dernier maillon : le référentiel assemble les outils, la gouvernance les met au service de décisions.

> **À retenir** : le PMBOK est la boîte à outils du métier — 5 groupes de processus déroulés à chaque phase, 8 domaines de performance surveillés en continu — et non une méthode à appliquer de bout en bout.

::: facile
Le guide aide à parler la même langue.
Il aide aussi à oublier peu de choses.
Il dit peu comment faire concrètement.
:::

# Les règles et les indicateurs

## Domaine mesure : EV, AC et PV, repris de l'EVM

Le domaine « mesure » existe pour prévenir l'avancement au doigt : sans mesure objective, le point mensuel raconte des impressions et le comité découvre le dépassement quand il est irréversible. Le PMBOK y impose les trois mesures de la valeur acquise, détaillées dans le maillon [EVM du fil 4](../fil-4-pilotage/evm.md) : ce qui était **prévu** (PV), ce qui est **acquis** (EV), ce que cela a **coûté** (AC). Deux écarts et deux indices en dérivent :

$$\text{CV} = \text{EV} - \text{AC} \qquad \text{SV} = \text{EV} - \text{PV}$$

$$\text{CPI} = \frac{\text{EV}}{\text{AC}} \qquad \text{SPI} = \frac{\text{EV}}{\text{PV}}$$

Un CPI de 0,92 se lit : chaque euro dépensé ne produit que 0,92 € de valeur acquise. La prévision d'arrivée prolonge le rendement constaté :

$$\text{EAC} = \frac{\text{BAC}}{\text{CPI}}$$

Sur le projet d'usine, au pointage du mois 6 : PV = 2 000 k€, EV = 1 800 k€, AC = 1 950 k€. On calcule SV = 1 800 − 2 000 = −200 k€ et CV = 1 800 − 1 950 = −150 k€, puis SPI = 1 800 / 2 000 = 0,90 et CPI = 1 800 / 1 950 = 0,923 ≈ 0,92. Vérification : les deux indices sont sous 1,00 comme les deux écarts sont négatifs ✓. La prévision donne EAC = 3 500 / 0,923 ≈ 3 792 k€ — on verra plus bas ce que ce chiffre déclenche côté réserves.

## Domaine incertitude : les risques et les deux réserves

Ce domaine prévient l'échec du projet qui découvre ses aléas un par un, sans argent ni mécanisme pour les absorber. Le PMBOK distingue deux niveaux. D'abord les **risques identifiés** : chacun est chiffré par sa valeur monétaire espérée (EMV, *expected monetary value*), la probabilité multipliée par l'impact :

$$\text{EMV}_i = p_i \times \text{impact}_i$$

La somme des EMV finance la **réserve pour imprévus** : elle couvre les risques qu'on a nommés, elle fait partie de la **ligne de base** (le référentiel de coûts sur lequel on calcule le CPI), et le chef de projet peut la consommer sur décision du comité. Ensuite, les **risques inconnus** — ceux qu'aucun registre n'a prévus — sont couverts par la **réserve de gestion** : elle est hors ligne de base, appartient à la direction, et ne s'ouvre que sur sa décision explicite. La cascade complète du budget :

$$\text{ligne de base} = \text{estimation} + \sum_i \text{EMV}_i$$

$$\text{budget total} = \text{ligne de base} + \text{réserve de gestion}$$

![Dessin 3 — Cascade du budget : estimation 3 260 k€ + réserve pour imprévus 240 k€ = ligne de base 3 500 k€, + réserve de gestion 220 k€ = budget total 3 720 k€ ; qui possède chaque couche et qui décide](img/pmbok-reserves.svg)

Ce que cela représente. Le dessin 3 montre les trois couches dans l'ordre où on les consomme : d'abord le travail estimé, ensuite les risques nommés (décision chef de projet), enfin les risques inconnus (décision direction). La réserve de gestion vaut ici 220 k€, soit 220 / 3 500 = 6,3 % de la ligne de base. La règle d'or qui accompagne la cascade : **la réserve de gestion n'apparaît jamais dans le calcul du CPI** — elle n'est pas de la valeur prévue, c'est l'assurance de la direction.

## Ce qui entoure le projet : actifs de processus et facteurs d'environnement

Deux familles du référentiel décrivent le contexte dans lequel tout ce qui précède se déroule. Les **actifs de processus organisationnels** (APO) sont ce que l'entreprise **possède** : gabarits de charte et de WBS, base des leçons apprises, procédures achats, référentiel d'estimation. Les **facteurs d'environnement du projet** (FEP) sont ce que l'entreprise **subit** : culture interne, réglementation, taux du marché, systèmes d'information imposés. La différence est opérationnelle : un APO se choisit et s'améliore (chaque projet y dépose ses leçons), un FEP s'encadre (on ne change pas le taux horaire du marché, on réduit les heures qu'on y achète).

![Dessin 4 — Les actifs de processus (gabarits, leçons, procédures, référentiel à 58 €/h) outillent le projet ; les facteurs d'environnement (culture, réglementation, taux externe 96 €/h) le contraignent](img/pmbok-apo-fep.svg)

Ce que cela représente. Le dessin 4 met les deux familles de part et d'autre du projet, avec des effets chiffrés opposés : le référentiel d'estimation (APO) chiffre l'étude d'implantation à 640 h × 58 € = 37 120 € avant même de commencer ; le taux externe (FEP) ajoute 96 − 58 = 38 € par heure d'assistance fournisseur, si bien qu'une semaine de retard du robot à 40 h coûte 40 × 38 = 1 520 € de plus que prévu. On ne négocie pas le FEP : on évite le retard.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Référentiel de connaissances | Recensement du savoir-faire, à consulter | Le PMBOK, consulté comme un dictionnaire |
| Groupe de processus | Démarrage, planification, exécution, contrôle, clôture | Déroulé à chaque phase, pas une fois |
| Domaine de performance | Angle de vigilance permanent | Incertitude : réserves chiffrées et attribuées |
| Charte | Document qui autorise et arme le chef de projet | Charte de phase avant les travaux |
| EMV | Probabilité × impact d'un risque | 25 % × 160 k€ = 40 k€ |
| Réserve pour imprévus | Somme des EMV, dans la ligne de base | 240 k€, consommée par le chef de projet |
| Réserve de gestion | Enveloppe des risques inconnus, hors ligne de base | 220 k€, ouverte par la direction |
| Ligne de base | Estimation + réserve pour imprévus | 3 500 k€, base du CPI |
| APO | Actifs de processus : ce que l'entreprise possède | Gabarits, leçons, référentiel d'estimation |
| FEP | Facteurs d'environnement : ce qu'elle subit | Taux externes, réglementation |
| CPI, SPI | Indices de rendement coût et délai (EVM) | 0,92 et 0,90 au mois 6 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    CY["Cycle de vie et cycle en V<br/>le squelette"] --> WF["Waterfall et chemin critique<br/>le séquencement"]
    WF --> P2["PRINCE2<br/>la méthode de gouvernance"]
    SG["Stage-Gate<br/>les portes produit"] --> PMB["PMBOK<br/>le référentiel :<br/>5 groupes, 8 domaines"]
    P2 --> PMB
    PMB --> PORT["Fil 4 : portefeuille<br/>consolider et arbitrer"]
    PMB --> HY["Approches hybrides<br/>prédictif + itératif"]
```

**Vient des maillons précédents.** Le [cycle de vie](cycle-de-vie.md) et le [cycle en V](cycle-en-v.md) ont donné les phases ; le PMBOK leur ajoute les 5 groupes de processus qui se déroulent dans chacune. [Waterfall et le chemin critique](waterfall-chemin-critique.md) ont donné le séquencement et les marges — c'est le contenu du domaine « planification ». [PRINCE2](prince2.md) a donné la mécanique de gouvernance : ses étapes et tolérances sont la façon concrète d'appliquer les groupes « contrôle » et « clôture », et sa ligne de business case se rejoue à chaque porte. [Stage-Gate](stage-gate.md) a donné les critères de passage, que le domaine « livraison » reformule en critères d'acceptation par lot. Le PMBOK ne remplace aucun de ces cadres : il les nomme, les relie et les range dans une boîte à outils commune.

**Sert au pilotage du portefeuille.** Le dernier maillon du fil prédictif ouvre le suivant : quand une direction gouverne [un portefeuille de projets](../fil-4-pilotage/portefeuille.md), elle consolide des données qui n'ont de sens que si chaque projet les produit dans le même format — CPI, SPI, EAC, consommation des réserves — exactement ce que le PMBOK normalise. Un portefeuille où chaque projet définit « réserve » à sa façon ne s'arbitre pas ; un portefeuille PMBOK se consolide ligne à ligne. Les approches hybrides (fin du fil 4) complètent le tableau : le référentiel assume explicitement le choix d'approche par lot — prédictif ici, itératif là — c'est son domaine n° 3.

# Exemple travaillé

**Le cas** : la modernisation de la ligne d'assemblage des maillons précédents. Le chef de projet structure toute sa gouvernance sur les domaines PMBOK. Estimation des travaux : 3 260 k€ sur 10 mois ; la direction a fixé l'enveloppe à 3,72 M€ dans le [business case PRINCE2](prince2.md).

**Étape 1 — Démarrer et cartographier (groupes démarrage ; domaines 1 et 3).** La charte du projet nomme le chef de projet, fixe l'objectif de capacité (48 300 unités par an, +15 %) et l'autorise à engager les études. Il cartographie 14 parties prenantes : 3 en « gérer de près », dont le chef d'atelier — la ligne arrêtée coûte 38 k€ par semaine. Sur l'approche, il hybride : prédictif sur génie civil et montage, sprints de 2 semaines sur l'intégration automate, dont les 35 scénarios d'essai ne sont pas tous connus d'avance.

**Étape 2 — Planifier : risques, ligne de base et réserves (domaines 4 et 8).** Le registre des risques identifiés est chiffré en EMV :

| Risque identifié | Probabilité | Impact | EMV |
|---|---|---|---|
| Retard de livraison des robots | 25 % | 160 k€ | 40 k€ |
| Reprise du béton du socle | 10 % | 300 k€ | 30 k€ |
| Incompatibilité automate / réseau usine | 35 % | 200 k€ | 70 k€ |
| Renchérissement de l'acier | 40 % | 150 k€ | 60 k€ |
| Formation dépassée, ligne arrêtée | 20 % | 200 k€ | 40 k€ |

$$\text{réserve pour imprévus} = 40 + 30 + 70 + 60 + 40 = 240 \text{ k€}$$

La ligne de base vaut 3 260 + 240 = 3 500 k€. La direction ajoute la réserve de gestion : 3 720 − 3 500 = 220 k€, soit 6,3 % de la ligne de base. Vérification : 3 260 + 240 + 220 = 3 720 k€, l'enveloppe du business case ✓.

**Étape 3 — Mesurer au mois 6 (domaine 7).** Le pointage donne PV = 2 000 k€, EV = 1 800 k€, AC = 1 950 k€, d'où CPI = 0,92, SPI = 0,90 et EAC = 3 500 / 0,923 ≈ 3 790 k€ (calcul de la section précédente). Le comité voit donc deux alertes en même temps : le retard (SPI 0,90) et une prévision qui dépasserait la ligne de base de 3 792 − 3 500 = 292 k€.

**Étape 4 — Consommer les réserves en gouvernance (domaine 8).** Les imprévus tombent au fil des mois : reprise du béton (+30 k€ au mois 2), incompatibilité automate (+70 k€ au mois 4), renchérissement de l'acier (+60 k€ au mois 6), retard des robots (+40 k€ au mois 8). Chaque consommation est un risque identifié qui se réalise : le chef de projet la couvre sur la réserve pour imprévus, avec traçabilité au comité — la réserve de gestion, elle, n'a jamais été touchée. À la fin, le coût réel vaut 3 500 + 200 = 3 700 k€, et la réserve rendue vaut 240 − 200 = 40 k€ : 3 700 < 3 720 ✓, l'enveloppe tient.

```python run
# Réserves et consommation des imprévus du projet d'usine
estimation = 3260.0
risques = [("Retard robots", 0.25, 160), ("Reprise béton", 0.10, 300),
           ("Incompat. automate", 0.35, 200), ("Acier", 0.40, 150),
           ("Formation", 0.20, 200)]
emv = [(n, p, i, p * i) for n, p, i in risques]
reserve = sum(e for _, _, _, e in emv)
baseline = estimation + reserve
gestion = 3720.0 - baseline
print(f"{'Risque':<20}{'p':>6}{'impact':>8}{'EMV':>7}")
for n, p, i, e in emv:
    print(f"{n:<20}{p:>6.0%}{i:>7.0f} {e:>7.0f}")
print(f"\nRéserve imprévus = {reserve:.0f} k€ ; ligne de base = {baseline:.0f} k€")
print(f"Réserve de gestion = {gestion:.0f} k€ ({gestion/baseline:.1%} de la base)")

# Pointage EVM du mois 6
pv, ev, ac, bac = 2000.0, 1800.0, 1950.0, baseline
cpi, spi = ev / ac, ev / pv
eac = bac / cpi
print(f"\nMois 6 : CPI = {cpi:.3f} (~0,92) | SPI = {spi:.2f} | EAC = {eac:.0f} k€")

# Consommation de la réserve sur 10 mois
conso = {2: 30, 4: 70, 6: 60, 8: 40}
cumul = 0
for m in range(1, 11):
    cumul += conso.get(m, 0)
    if m in conso:
        print(f"M{m}: +{conso[m]} -> cumul {cumul} k€ (reste {reserve - cumul})")
print(f"Coût final = {baseline + cumul:.0f} k€ | enveloppe 3 720 | "
      f"{'OK' if baseline + cumul <= 3720 else 'dépassement'} | rendu {reserve - cumul:.0f} k€")
```

Le script affiche : réserve pour imprévus 240 k€, ligne de base 3 500 k€, réserve de gestion 220 k€ (6,3 %) ; CPI 0,923 ≈ 0,92, SPI 0,90, EAC ≈ 3 792 k€ ; consommation cumulée 30, 100, 160, 200 k€ aux mois 2, 4, 6 et 8 ; coût final 3 700 k€ dans l'enveloppe ✓, 40 k€ rendus.

![Dessin 5 — Graphe exact : la consommation cumulée de la réserve pour imprévus monte par paliers de 30, 100, 160 et 200 k€ aux mois 2, 4, 6 et 8, sous la ligne du budget de réserve 240 k€ et du plafond total 460 k€ ; 40 k€ rendus en fin de projet](img/pmbok-graphe-reserves.svg)

**Sur le graphe.** La courbe bleue est une fonction en escalier : chaque marche correspond à un risque identifié qui se réalise, et sa hauteur est l'impact payé (30, 70, 60, 40 k€). Elle s'arrête à 200 k€, sous la pointillée orange du budget de réserve (240 k€) : le solde rendu se lit comme l'écart entre les deux, 240 − 200 = 40 k€. La pointillée violette du plafond total (240 + 220 = 460 k€) n'est jamais approchée : la réserve de gestion est restée fermée. Le point important est ailleurs : l'EAC de 3 792 k€ calculé au mois 6 dépassait la ligne de base de 292 k€, alors que la réserve restante ne valait que 240 − 160 = 80 k€ à cette date — c'est cet écart (292 − 80 = 212 k€ de trou potentiel) qui a déclenché le plan de rattrapage sur les lots en dérive, et ramené le coût final de 3 792 à 3 700 k€.

# Pièges classiques

> **Piège classique** : appliquer le PMBOK comme une méthode, processus par processus. Un petit projet interne de 80 k€ à qui on impose la panoplie complète (charte, registres, plans de gestion dans tous les domaines, reporting EVM) passe 25 jours-homme de management sur 400 jours-homme de travail : 25 / (400 + 25) = 5,9 % du projet consacré à documenter le projet, pour un risque total qui ne justifie pas 2 %. Détection : le coût du management, chiffré en jours-homme, comparé à la taille et au risque du projet ; au-dessus de 2 à 3 % sur un petit projet, le référentiel est devenu une méthode, à tort.

> **Piège n°2** : payer les changements de périmètre avec la réserve pour imprévus. La réserve finance des **risques identifiés**, pas des avenants : sur un projet qui a ajouté trois demandes client « couvertes par la réserve », celle-ci est passée de 240 à 60 k€ au mois 5 alors que l'EMV des risques réellement survenus ne valait que 60 k€ — la moitié de la réserve a financé du périmètre nouveau, et le premier vrai aléa (acier, 60 k€) n'a plus eu de couverture. Détection : rapprocher chaque consommation de réserve d'une ligne du registre des risques ; toute consommation sans risque associé est un changement de périmètre déguisé, à repasser en gestion des changements.

> **Piège n°3** : ne piloter que la mesure (CPI, SPI) et oublier les sept autres domaines. Un projet à CPI 1,02 et SPI 0,98 paraît impeccable — jusqu'à la mise en service refusée par les exploitants, jamais consultés (domaine 1), qui bloque la ligne trois semaines : 3 × 38 = 114 k€ de perte que la mesure ne voyait pas, car elle ne mesure ni les parties prenantes ni la livraison. Détection : un tableau de bord de comité qui ne contient que coût et délai ; les 8 domaines doivent y avoir au moins une ligne, même qualitative et argumentée.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Chiffrer les réserves d'un atelier d'usinage

Un sous-projet d'atelier a une estimation de 2 300 k€. Quatre risques sont identifiés : grève transport (20 %, 150 k€), capteurs défectueux (30 %, 150 k€), retard d'autorisation d'exploitation (15 %, 400 k€), surcoût énergie (25 %, 260 k€). La règle de l'entreprise fixe la réserve de gestion à 5 % de la ligne de base.

1. Calculer l'EMV de chaque risque et la réserve pour imprévus.
2. Calculer la ligne de base puis le budget total.
3. Qui décide de quoi, et sur quelle couche ?

**Solution.**

1. Les EMV valent 20 % × 150 = 30, 30 % × 150 = 45, 15 % × 400 = 60 et 25 % × 260 = 65 k€, d'où :

$$R_{\text{imprévus}} = 30 + 45 + 60 + 65 = 200 \text{ k€}$$

2. Ligne de base : 2 300 + 200 = 2 500 k€. Réserve de gestion : 2 500 × 0,05 = 125 k€. Budget total :

$$2\,500 + 125 = 2\,625 \text{ k€}$$

3. La réserve pour imprévus (200 k€) est dans la ligne de base : le chef de projet la consomme sur les risques identifiés, avec traçabilité au comité. La réserve de gestion (125 k€) est hors ligne de base : seule la direction peut l'ouvrir, pour un risque inconnu. Vérification : 2 300 + 200 + 125 = 2 625 ✓.

![Graphe — Exercice 1 : les quatre EMV (30, 45, 60, 65 k€) s'additionnent en une réserve de 200 k€, empilée au-dessus de l'estimation 2 300 k€ et de la réserve de gestion 125 k€, budget total 2 625 k€](img/pmbok-exo1-graphe.svg)

**Sur le graphe.** Dans le panneau 1, la barre totale orange mesure 440 px pour 200 k€, soit 2,2 px par k€ — on vérifie chaque barre : 30 × 2,2 = 66 px, 45 × 2,2 = 99, 60 × 2,2 = 132, 65 × 2,2 = 143 ✓. Dans le panneau 2, la couche orange (200 k€) et la couche violette (125 k€) paraissent minces face à l'estimation : c'est l'image fidèle d'un budget où l'aléa nommé représente 200 / 2 625 = 7,6 % du total, et l'inconnu 4,8 %.

## Exercice 2 — EVM et réserves : le pointage qui déborde de tout

Un sous-projet a une ligne de base de 900 k€, une réserve pour imprévus de 60 k€ et une réserve de gestion de 45 k€. Au pointage : PV = 400 k€, EV = 360 k€, AC = 405 k€.

1. Calculer CPI et SPI.
2. Calculer l'EAC (projection à CPI constant sur la ligne de base).
3. L'EAC tient-il dans le budget total ? Dans la ligne de base seule ?

**Solution.**

$$\text{CPI} = \frac{360}{405} = 0{,}889 \approx 0{,}89 \qquad \text{SPI} = \frac{360}{400} = 0{,}90$$

$$\text{EAC} = \frac{900}{0{,}889} \approx 1\,012{,}5 \text{ k€}$$

Budget total : 900 + 60 + 45 = 1 005 k€. L'EAC dépasse la ligne de base de 1 012,5 − 900 = 112,5 k€, et dépasse **même** le budget total de 1 012,5 − 1 005 = 7,5 k€. Lecture de gestion : la réserve pour imprévus (60 k€) absorbe une partie de la dérive, la réserve de gestion (45 k€) le reste presque entièrement — mais il manque encore 7,5 k€, qu'aucune réserve ne couvre. Le comité doit donc décider d'un plan de rattrapage sur les causes ou d'une réduction de périmètre, pas seulement « puisez dans les réserves ». Vérification : 112,5 − 60 − 45 = 7,5 ✓.

![Graphe — Exercice 2 : barres PV 400, EV 360 et AC 405 k€ au pointage, et jauge des seuils où l'EAC de 1 012,5 k€ franchit le budget total de 1 005 k€ de 7,5 k€](img/pmbok-exo2-graphe.svg)

**Sur le graphe.** Panneau 1 : la barre verte (EV 360) est 40 k€ sous la barre PV (SV = 360 − 400 = −40) et 45 k€ sous la barre AC (CV = 360 − 405 = −45) : le retard domine légèrement le surcoût. Panneau 2 : la zone rouge entre 1 005 et 1 012,5 k€ mesure 7,5 k€ — c'est la partie de la dérive qu'aucune réserve ne couvre, et la seule qui nécessite une décision de périmètre ou de rendement.

## Exercice 3 — La réserve presque vide à trois mois de la fin (exercice pivot : décision)

Sous-projet d'intégration, à 3 mois de la fin. La réserve pour imprévus ne vaut plus que 60 k€. Deux risques résiduels : retard du robot de soudage (35 %, 200 k€) et requalification des essais (15 %, 100 k€). La réserve de gestion reste disponible, mais son ouverture relève de la direction. Trois options : **A** — ne rien faire ; **B** — pré-acheter le robot et contractualiser une pénalité de livraison (atténuation à 45 k€, payée sur la réserve pour imprévus, qui fait passer la probabilité du retard de 35 % à 5 %) ; **C** — reporter la cellule de soudage 2 (−180 k€ de périmètre), ce qui élimine le risque robot.

1. Calculer l'EMV des risques résiduels et le déficit de couverture sans action.
2. Calculer la dépense attendue des options A, B et C.
3. Quelle option retenir, et qui doit la décider ?

![Dessin — Exercice 3 : réserve restante 60 k€, risques résiduels 70 + 15 = 85 k€, et les trois options A (85 k€ attendus), B (70 k€ attendus, décision retenue) et C (15 k€ mais −180 k€ de périmètre)](img/pmbok-exo3-decision.svg)

**Solution.**

1. EMV résiduels : 35 % × 200 = 70 et 15 % × 100 = 15, d'où 70 + 15 = 85 k€. Déficit de couverture : 85 − 60 = 25 k€ devront être demandés sur la réserve de gestion si les risques se réalisent sans action.

2. Option A : dépense attendue = EMV = 85 k€, dont 25 k€ à négocier avec la direction en fin de projet. Option B : l'atténuation coûte 45 k€ et fait passer le risque robot à 5 % × 200 = 10 k€, d'où un EMV résiduel de 10 + 15 = 25 k€ :

$$\text{dépense attendue}_{B} = 45 + 25 = 70 \text{ k€}$$

soit 70 < 85 ✓, et la couverture reste suffisante (60 − 45 = 15 k€ de réserve + 25 k€ d'EMV, trou au pire de 10 k€ seulement). Option C : dépense attendue réduite à 15 k€ (le risque robot disparaît), mais −180 k€ de périmètre et une capacité de 46 600 unités par an au lieu de 48 300, soit 1 700 unités perdues : l'objectif +15 % tombe à +11 %.

3. **Option B**, à faire décider au comité dès maintenant par le chef de projet : c'est la seule qui réduise la dépense attendue **et** le recours à la réserve de gestion (10 k€ contre 25 k€ pour A), tout en gardant le périmètre intact. L'option C paraît la moins chère (15 k€) mais détruit 180 k€ de valeur livrée — le piège du coût visible contre la valeur invisible. L'option A n'en est pas une : elle transfère la décision à la direction, en fin de projet, sous pression et sans levier. Vérification de gouvernance : l'atténuation B est une réponse planifiée à un risque identifié, donc finançable sur la réserve pour imprévus par le chef de projet ; aucune ouverture de la réserve de gestion n'est nécessaire dans le scénario attendu ✓.

**Sur le graphe.** La carte B (verte) cumule 45 + 25 = 70 k€ attendus, sous les 85 k€ de A, avec un badge de décision ; la carte C affiche le chiffre le plus bas (15 k€) mais sa dernière ligne rappelle le prix caché : 46 600 unités par an contre 48 300, soit l'objectif +15 % réduit à +11 %. La décision se lit en comparant les trois colonnes sur les deux axes à la fois — dépense attendue et périmètre livré — jamais sur un seul chiffre.

# Ce qu'il faut retenir

- Le PMBOK est un référentiel de connaissances, pas une méthode : on y pioche, on ne l'applique pas de bout en bout.

  - $\boldsymbol{\text{PMBOK} \ne \text{méthode} : \text{vocabulaire, domaines, outils}}$
- Les 5 groupes de processus se déroulent à chaque phase du cycle de vie, ils ne sont pas les phases elles-mêmes.

  - $\boldsymbol{5 \text{ groupes} \times \text{chaque phase}}$
- Chaque risque identifié est chiffré par sa valeur monétaire espérée, et leur somme finance la réserve pour imprévus.

  - $\boldsymbol{\text{EMV}_i = p_i \times \text{impact}_i}$
- La cascade du budget sépare ce que le chef de projet consomme (ligne de base) de ce que la direction ouvre (réserve de gestion).

  - $\boldsymbol{\text{ligne de base} = \text{estimation} + \sum \text{EMV}_i}$

  - $\boldsymbol{\text{budget total} = \text{ligne de base} + \text{réserve de gestion}}$
- La mesure reprend les trois courbes de l'EVM : PV, EV, AC, et les indices qui en dérivent.

  - $\boldsymbol{\text{CPI} = \text{EV} / \text{AC}} \qquad \boldsymbol{\text{SPI} = \text{EV} / \text{PV}}$
- Un CPI sain ne garantit rien sur les sept autres domaines : la gouvernance regarde les huit.

  - $\boldsymbol{8 \text{ domaines} : \text{parties prenantes} \to \text{incertitude}}$
- Actifs de processus et facteurs d'environnement distinguent ce que l'entreprise possède de ce qu'elle subit.

  - $\boldsymbol{\text{APO} : \text{on les choisit} \quad \text{FEP} : \text{on les encadre}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Situer PMBOK, PRINCE2 et Scrum | Référentiel / méthode / cadre | Ce que la méthode représente |
| Organiser le travail d'une phase | 5 groupes de processus déroulés à chaque phase | Les 5 groupes de processus |
| Auditer la santé d'un projet | Les 8 domaines de performance, un chiffre chacun | Les 8 domaines de performance |
| Mesurer l'avancement objectivement | PV, EV, AC ; CPI = EV/AC, SPI = EV/PV | Domaine mesure |
| Chiffrer un risque | EMV = probabilité × impact | Domaine incertitude |
| Bâtir le budget en cascade | Base = estimation + Σ EMV ; total = base + réserve de gestion | Domaine incertitude |
| Savoir qui peut dépenser quoi | Imprévus : chef de projet ; gestion : direction | Dessin 3 |
| Distinguer possédé et subi | APO (gabarits, leçons) vs FEP (taux, réglementation) | APO et FEP |
| Préparer la consolidation portefeuille | CPI, SPI, EAC, réserves au format commun | Le lien dans le fil rouge |
| Décider quand la réserve s'épuise | Dépense attendue par option, EMV résiduel, gouvernance | Exercice 3 |

# Ressources et liens

- [Rechercher : PMBOK 7th edition domaines de performance](https://www.youtube.com/results?search_query=pmbok+7th+edition+performance+domains+explained)
- [Rechercher : PMBOK groupes de processus et charte de projet](https://www.youtube.com/results?search_query=pmbok+groupes+de+processus+charte+projet)
- [Rechercher : réserve pour imprévus et réserve de gestion](https://www.youtube.com/results?search_query=contingency+reserve+management+reserve+PMP)
- [Rechercher : certification PMP préparation domaines](https://www.youtube.com/results?search_query=PMP+certification+preparation+performance+domains)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
