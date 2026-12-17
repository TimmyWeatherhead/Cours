---
id: Timmy-MGT-PRE-PRIN-001
titre: PRINCE2 : gouverner un projet par étapes et par tolérances
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [transversal, prince2, gouvernance]
ordre: 4
resume: PRINCE2 encadre le projet par un business case tenu à jour, des étapes de management et des tolérances déléguées en cascade. Ce chapitre couvre les 7 principes, 7 thèmes et 7 processus, le comité de pilotage et le déclenchement chiffré des exceptions — le socle des gouvernances Stage-Gate et EVM.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PRINCE2 (AXELOS)** · **Vient de** : [Cycle en V](cycle-en-v.md), [Waterfall et chemin critique](waterfall-chemin-critique.md) · **Sert à** : [Stage-Gate](stage-gate.md), [EVM — valeur acquise](../fil-4-pilotage/evm.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (pilotage d'un projet industriel) ; référentiel du métier : PRINCE2 7e édition (PeopleCert / Axelos)

# Ce que la méthode représente

## Le problème que PRINCE2 résout

Le cycle en V décrit **comment construire** : on descend des besoins vers les plans, puis on remonte par les essais. Il ne dit rien de **qui décide quoi, quand, et sur quelles preuves**.

Sur un chantier réel, ce silence coûte cher :

- un projet d'usine lancé sur un dossier de 3,5 M€ finit à 4,4 M€, parce que personne n'a reposé la question « pourquoi continue-t-on ? » ;
- un comité noyé dans les rapports hebdomadaires découvre le dépassement quand il est devenu irréversible.

PRINCE2 (*PRojects IN Controlled Environments*) est une méthode de **gouvernance**, pas d'ingénierie. Elle ne remplace pas le cycle en V : elle l'entoure d'un cadre de décision.

Son idée centrale tient en une phrase : **un projet n'existe que tant que sa justification économique tient**. Tant qu'elle tient, on le gouverne par étapes, avec des tolérances déléguées.

Cette justification s'appelle le **business case** : le dossier qui compare les coûts du projet aux gains attendus.

::: facile
Le cycle en V dit comment construire.
Il dit peu qui décide et quand.
La méthode PRINCE2 organise les **décisions** du projet.
Elle complète le cycle en V.
:::

## Les 7 principes

Les principes sont les sept règles qu'un projet doit respecter pour se dire conforme à PRINCE2. Chacun répond à un échec de terrain bien connu :

1. **Justification continue** : le business case est réexaminé à chaque étape, pas écrit une fois pour toutes.
2. **Apprendre de l'expérience** : on cherche les leçons des projets passés au démarrage, et l'on consigne les nouvelles pendant tout le projet.
3. **Rôles et responsabilités définis** : personne ne dit « je pensais que c'était à lui de décider ».
4. **Gestion par étapes** : on planifie en détail l'étape qui vient, à grands traits les suivantes.
5. **Gestion par exception** : chaque niveau délègue avec une tolérance chiffrée ; on ne remonte un problème que si elle est dépassée.
6. **Orientation produits** : on décrit ce qui doit être livré, avec ses critères d'acceptation, avant de décrire comment.
7. **Adaptation au projet** : le cadre s'allège pour un petit projet interne et se renforce pour un gros investissement industriel.

::: facile
La méthode a 7 règles.
Par exemple : on vérifie souvent que le projet vaut encore le coup.
On apprend des projets passés.
Chaque personne sait ce qu'elle doit faire.
:::

## Les 7 pratiques et les 7 processus

Les **pratiques** (appelées « thèmes » avant la 7e édition de 2023) sont les questions que la gouvernance pose en continu. Les **processus** sont les moments du projet où l'on y répond.

| Pratique | Question posée |
|---|---|
| Business case | Pourquoi ce projet, et pourquoi encore aujourd'hui ? |
| Organisation | Qui décide, qui pilote, qui contrôle ? |
| Qualité | Quels critères d'acceptation pour chaque produit ? |
| Plans | Quel plan pour l'étape qui vient, quel plan de secours ? |
| Risques | Quels risques, quel propriétaire, quelle réponse ? |
| Problèmes et changements | Qui arbitre une demande de modification, à quel seuil ? |
| Avancement | Où en est-on face aux tolérances, et quand alerte-t-on ? |

| Processus | Ce qui s'y passe |
|---|---|
| Élaborer le projet | Brief du projet, nomination de l'exécutif, décision de lancer l'initialisation |
| Initialiser le projet | Business case détaillé, plans, tolérances du projet |
| Diriger le projet | Le comité de pilotage décide aux portes et sur les exceptions |
| Contrôler une étape | Le chef de projet pilote au quotidien, dans sa tolérance |
| Gérer la livraison des produits | Les responsables de lots construisent les produits |
| Gérer une fin d'étape | Comptes rendus, business case mis à jour, plan de l'étape suivante |
| Clôturer le projet | Acceptation formelle, bilan, transfert des bénéfices |

::: facile
Les **pratiques** sont les questions à se poser tout le temps.
Les **processus** sont les moments où on y répond.
:::

## La gouvernance dessinée

La méthode se comprend d'abord comme une **cascade de décisions et de comptes rendus** (dessin 1) :

- la direction de l'entreprise finance le projet et fixe ses tolérances ;
- le comité de pilotage les découpe en tolérances d'étape, qu'il délègue au chef de projet ;
- le chef de projet confie des lots de travail aux responsables de lots.

Chaque niveau rend compte à celui du dessus, mais **seulement** au rythme convenu ou sur exception.

![Dessin 1 — Gouvernance PRINCE2 : la direction fixe les tolérances projet, le comité de pilotage (Executive, utilisateur principal, fournisseur principal) délègue au chef de projet avec tolérances d'étape, l'assurance projet contrôle indépendamment, les responsables de lots livrent](img/prince2-copil.svg)

Trois rôles du comité se distinguent, car leurs intérêts diffèrent :

- l'**exécutif** (*Executive*) possède le business case et arbitre l'argent ;
- l'**utilisateur principal** représente ceux qui exploiteront l'usine modernisée ;
- le **fournisseur principal** représente ceux qui construisent.

L'**assurance projet** regarde la méthode elle-même : elle vérifie, indépendamment du chef de projet, que les comptes rendus disent la vérité.

> **À retenir** : PRINCE2 ne dessine pas le produit ; il dessine la chaîne de décision autour du produit, et chaque maillon de cette chaîne reçoit une tolérance chiffrée.

::: facile
La direction donne l'argent et fixe les limites.
Un **comité** pilote le projet.
Le chef de projet gère le travail de chaque jour.
Il prévient le comité si une limite est dépassée.
:::

# Les règles et les indicateurs

## La gestion par étapes

Un projet PRINCE2 ne consomme jamais son budget d'un bloc. Il est découpé en **étapes de management**, séparées par des **portes** où le comité décide de continuer, de modifier ou d'arrêter (dessin 2).

La règle empêche l'engagement irréversible : tant que la première porte n'est pas passée, les études coûtent 100 k€, pas 3 M€.

![Dessin 2 — Le projet modernisation d'usine découpé en initialisation 0,15 M€, étapes 1 à 3 de 1,10, 1,40 et 1,09 M€, clôture ; portes orange où le comité valide rapport de fin d'étape et business case à jour](img/prince2-etapes.svg)

**Sur le schéma.**

- **Étapes.** Initialisation 0,15 M€, puis 1,10, 1,40 et 1,09 M€, soit $0{,}15 + 1{,}10 + 1{,}40 + 1{,}09 = 3{,}74$ M€ au plan de départ.
- **Portes.** À chacune : rapport de fin d'étape, business case à jour, plan détaillé de l'étape suivante.
- **Interprétation.** On découpe par **risque** : plus l'étape suivante est incertaine, plus elle est courte, pour que le comité reprenne vite la main.

## Le business case tenu à jour

Le business case est un document **vivant**. À chaque porte, il compare les coûts prévisionnels aux gains attendus et pose une question fermée : la justification tient-elle encore ?

L'entreprise de l'exemple investit si le **délai de récupération** (*payback*) ne dépasse pas 6,5 ans. C'est le nombre d'années de gains qu'il faut pour rembourser l'investissement :

$$T = \frac{\text{CAPEX}}{G}$$

où CAPEX est le montant investi et $G$ le gain annuel.

**Ce que cela représente.**

- **Données.** Au départ, CAPEX de 3,50 M€ et gains de 700 k€ par an ; à la porte de l'étape 1, CAPEX révisé à 3,72 M€ et gains à 610 k€ par an.
- **Méthode.** On recalcule $T = \dfrac{3{,}72}{0{,}610}$ après avoir vérifié la tolérance de coût : $3{,}72 < 3{,}50 \times 1{,}10 = 3{,}85$ M€.
- **Résultat.** $T \approx 6{,}10$ ans, contre 5,00 ans au départ, et $6{,}10 < 6{,}5$.
- **Interprétation.** Le projet continue, sous surveillance : il ne reste que 0,4 an de marge avant le seuil.

Si la révision avait donné plus de 6,5 ans, la porte aurait servi à **arrêter** un projet devenu non rentable, avant d'engager les travaux. C'est exactement l'échec que la règle prévient.

## Les tolérances et la gestion par exception

La **tolérance** est la dérive acceptée **avant** de devoir rendre la main. Elle se délègue en cascade :

- la direction fixe la tolérance du projet : ici ±6 semaines et +10 % de coût ;
- le comité la découpe en tolérances d'étape : ici ±2 semaines et ±5 % de coût ;
- le chef de projet la découpe en tolérances de lots.

Chaque niveau agit librement **à l'intérieur** de sa tolérance.

Le calcul clé est celui du plafond d'une étape de budget $B$ et de tolérance $t$ :

$$P = B \times (1 + t)$$

La prévision de fin d'étape additionne le coût réalisé $AC$ (*actual cost*) et le coût restant estimé $R$ :

$$F = AC + R$$

**Ce que cela représente.**

- **Données.** Étape 2 : $B = 1\,400$ k€, $t = 5\ \%$ ; en semaine 8, $AC = 930$ k€ et $R = 560$ k€.
- **Méthode.** $P = 1\,400 \times 1{,}05$ et $F = 930 + 560$.
- **Résultat.** $P = 1\,470$ k€ et $F = 1\,490$ k€, donc $F > P$ de 20 k€.
- **Interprétation.** La prévision sort de la tolérance : c'est le déclencheur de l'**exception**, alors que le réalisé reste sous le budget.

![Dessin 3 — Barre de tolérance de l'étape 2 : zone verte jusqu'au budget 1 400 k€, zone orange de tolérance jusqu'au plafond 1 470 k€, prévision 1 490 k€ en rouge au-delà ; en dessous, le circuit d'escalade du rapport d'exception à la décision du comité](img/prince2-exception.svg)

Le chef de projet **ne franchit jamais lui-même sa tolérance**. Il la signale par un rapport d'exception, avec des options chiffrées. Le comité choisit :

- accorder une nouvelle tolérance ;
- réduire le périmètre ;
- ou arrêter le projet.

La règle protège les deux parties : le chef de projet garde sa liberté au quotidien, le comité garde la main sur ce qui dérape.

## Le comité de pilotage en action

Le comité se réunit peu, et au bon moment : aux portes d'étape et sur exception. Entre les deux, il reçoit des rapports d'avancement brefs ; tant que la tolérance tient, il n'y a rien à arbitrer.

C'est ce qui distingue un comité PRINCE2 d'un comité qui relit 40 diapositives sans décider : **l'ordre du jour est imposé par les chiffres** (tolérance dépassée ou porte atteinte), pas par le calendrier.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Exécutif | Propriétaire du business case, arbitre l'argent | Le directeur industriel qui finance la modernisation |
| Utilisateur principal | Représente les futurs exploitants | Le responsable de la ligne d'assemblage |
| Fournisseur principal | Représente ceux qui construisent | Le chef du bureau d'études et des achats |
| Assurance projet | Contrôle indépendant de la méthode | L'ingénieur du bureau des projets qui audite les rapports |
| Tolérance | Dérive acceptée avant de rendre la main | +5 % de coût, ±2 semaines par étape |
| Dérogation | Nouvelle tolérance accordée par le comité | +90 k€ transférés d'une étape à l'autre |
| Rapport d'exception | Alerte quand la prévision sort de la tolérance | Prévision 1 490 k€ contre plafond 1 470 k€ |
| Porte d'étape | Décision : continuer, modifier ou arrêter | Fin des études, avant de commander les robots |
| Plan d'exception | Nouveau plan proposé avec l'exception | Étape 3 resserrée de 1,09 à 1,00 M€ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Cycle en V<br/>descente des besoins,<br/>remontée des tests"] --> P["PRINCE2<br/>gouvernance par étapes,<br/>tolérances et exceptions"]
    P --> S["Stage-Gate<br/>portes de revue<br/>au niveau du portefeuille"]
    P --> E["EVM — valeur acquise<br/>mesure objective<br/>de la dérive"]
```

**Vient du [cycle en V](cycle-en-v.md).** Le V fournit le contenu technique : phases de conception et remontée des essais. PRINCE2 lui apporte la gouvernance : les phases du V deviennent des étapes avec portes, business case et tolérances.

Le cycle en V dit *ce qu'on construit et quand on le vérifie* ; PRINCE2 dit *qui autorise à continuer, et sur quelles preuves*.

**Sert au [Stage-Gate](stage-gate.md).** La porte d'étape PRINCE2 est l'ancêtre direct des portes du développement de produits, qui y ajoutent des critères de passage et la vision du portefeuille.

**Sert à [l'EVM](../fil-4-pilotage/evm.md).** La prévision qui déclenche l'exception ($AC + R$) est une estimation d'équipe, souvent optimiste. La méthode de la valeur acquise la remplace par une mesure objective (CPI, SPI) : les exceptions se déclenchent plus tôt, et avec moins de discussion.

# Exemple travaillé

**Projet** : modernisation d'une usine, avec le remplacement d'une ligne d'assemblage vieillissante.

- CAPEX visé 3,50 M€ ; gains attendus 700 k€ par an (moins de maintenance, cadence accrue).
- Capacité portée de 42 000 à 48 300 unités par an, soit +15 %.
- Règle d'investissement de l'entreprise : délai de récupération d'au plus 6,5 ans.

**Étape 1 — Initialiser et fixer les tolérances.** La direction fixe la tolérance du projet : ±6 semaines et +10 % de coût, soit un plafond de $3{,}50 \times 1{,}10 = 3{,}85$ M€. Le business case de référence donne $T = 3{,}50 / 0{,}700 = 5{,}00$ ans. Le comité valide : le projet démarre.

**Étape 2 — Mener l'étape 1 (études et approvisionnements) et passer la porte.** Budget 1,10 M€, tolérance ±5 % (±55 k€). L'étape se termine à 1,08 M€, dans la tolérance.

Mais les appels d'offres révèlent deux hausses : le CAPEX total passe à 3,72 M€ et les gains descendent à 610 k€ par an. Le business case recalculé donne 6,10 ans, sous le seuil de 6,5 ans. Décision : **continuer**, en consignant la vigilance.

**Étape 3 — Mener l'étape 2 (travaux et intégration) et détecter l'exception.** Budget 1 400 k€ sur 12 semaines, plafond 1 470 k€.

En semaine 8, le coût réalisé atteint 930 k€. Deux lots critiques, la charpente métallique et l'intégration de l'automate, estiment leur reste à 560 k€. La prévision vaut 1 490 k€, soit 20 k€ au-delà du plafond : **rapport d'exception** au comité, avec options chiffrées.

**Étape 4 — Décider.** Le comité retient un nouveau plan : l'étape 3 (essais, formation, documentation) est resserrée de 1,09 à 1,00 M€. Cela compense les 90 k€ de dépassement de l'étape 2.

:::: calcul Le CAPEX total après la décision

- [2] On additionne les coûts des quatre tranches du projet :

  $$\text{CAPEX} = 0{,}15 + 1{,}08 + 1{,}49 + 1{,}00$$

- [4] Initialisation et étape 1 sont terminées : $0{,}15 + 1{,}08 = 1{,}23$ M€.

- [4] L'étape 2 prévue et l'étape 3 resserrée : $1{,}49 + 1{,}00 = 2{,}49$ M€.

- [3] Le total vaut donc $1{,}23 + 2{,}49 = 3{,}72$ M€, que l'on compare au plafond du projet, 3,85 M€.

- [1] Résultat :

  $$\text{CAPEX} = 3{,}72\ \text{M€} < 3{,}85\ \text{M€}$$

::::

Le délai de récupération reste 6,10 ans, et la capacité visée est intacte. Aucune dérogation à la tolérance du projet n'a été nécessaire : l'exception s'est réglée **entre étapes**, au niveau du comité.

```python run
# Tolérances et exception de l'exemple travaillé
capex_target, base_gains = 3.50, 0.700        # M€, M€ par an
project_tolerance, payback_limit = 0.10, 6.5

project_ceiling = capex_target * (1 + project_tolerance)
revised_payback = 3.72 / 0.610

stage_budget, stage_tolerance = 1400, 0.05     # k€
stage_ceiling = stage_budget * (1 + stage_tolerance)
forecast = 930 + 560

print(f"plafond du projet : {project_ceiling:.2f} M€ ; payback de départ : {capex_target / base_gains:.2f} ans")
print(f"porte de l'étape 1 : payback révisé {revised_payback:.2f} ans (seuil {payback_limit})")
print(f"étape 2 : plafond {stage_ceiling:.0f} k€, prévision {forecast} k€, écart {forecast - stage_ceiling:+.0f} k€")
print(f"après décision : CAPEX = {0.15 + 1.08 + 1.49 + 1.00:.2f} M€")
```

![Dessin 4 — Courbe des coûts cumulés de l'étape 2 : réalisé bleu de 0 à 930 k€ en semaine 8, ligne grise du budget 1 400 k€, ligne rouge du plafond 1 470 k€, prévision orange pointillée qui atteint 1 490 k€ et franchit le plafond en semaine 11,9](img/prince2-courbe-etape2.svg)

**Sur le graphe.**

- **Courbe bleue.** Le coût réalisé monte jusqu'à 930 k€ en semaine 8, sous le budget.
- **Prévision orange.** Sa pente vaut $(1\,490 - 930) / 4 = 140$ k€ par semaine ; elle atteint le plafond vers la semaine $8 + 540 / 140 \approx 11{,}9$.
- **Interprétation.** L'exception est déclarée dès la semaine 8, sur la prévision : le comité a 4 semaines pour décider, au lieu de rien.

# Pièges classiques

> **Piège classique** : écrire le business case à l'initialisation et ne plus jamais l'ouvrir. On finit alors un projet qui ne sert plus à rien.
>
> Détection : comparer le document présenté à la porte avec les chiffres du jour. S'il affiche encore « 5,0 ans » alors que le CAPEX est de 3,72 M€ et les gains de 610 k€ par an, le vrai chiffre est 6,10 ans : la décision a été prise sur un document périmé.

> **Piège n°2** : confondre constat et prévision. « On n'a que 3 jours de retard, on alertera quand on dépassera. » Faux : l'exception se déclenche quand la **prévision** sort de la tolérance.
>
> À J50, un retard constaté de 3 jours peut projeter une fin à J118 pour un plafond à J114. Attendre J114 pour alerter, c'est découvrir la rupture quand il ne reste plus d'option.

> **Piège n°3** : recopier la tolérance du projet sur chaque étape au lieu de la découper. Avec +10 % sur chacune des trois étapes : $1{,}21 + 1{,}54 + 1{,}20 = 3{,}95$ M€, plus 0,15 M€ d'initialisation, soit 4,10 M€.
>
> Chaque étape tient « sa » tolérance, mais le projet dépasse la sienne : $4{,}10 > 3{,}85$. Détection : la somme des tolérances d'étape ne doit jamais dépasser la tolérance du projet.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Calculer un délai de récupération

**Difficulté : 1/5**

Pour le contrôle des pièces de la ligne d'assemblage, le chef de projet propose une cellule de contrôle par vision. Son CAPEX est de 240 k€ ; elle fait gagner 64 k€ par an (rebuts et retouches évités). L'entreprise investit si le délai de récupération ne dépasse pas 4 ans.

1. Calculer le délai de récupération $T$.
2. Le business case est-il justifié ?
3. Quelle marge reste-t-il avant le seuil, en mois ?

**Solution.**

1. **Délai.** $T = 240 / 64 = 3{,}75$ ans.

2. **Justification.** Oui : $3{,}75 \leq 4$, le projet peut être lancé.

3. **Marge.** $4 - 3{,}75 = 0{,}25$ an, soit $0{,}25 \times 12 = 3$ mois.

::: demonstration

**Données.** CAPEX = 240 k€ ; $G = 64$ k€ par an ; seuil 4 ans.

**On cherche.** Le délai $T$, sa comparaison au seuil et la marge en mois.

**Raisonnement.** Démonstration directe : on applique la définition du délai de récupération, puis on compare.

Le délai de récupération vaut :

$$T = \frac{\text{CAPEX}}{G} = \frac{240}{64} = 3{,}75$$

La marge avant le seuil, convertie en mois, vaut :

$$(4 - 3{,}75) \times 12 = 3$$

**Conclusion.** $T = 3{,}75$ ans, sous le seuil de 4 ans, avec 3 mois de marge : le business case est justifié.

:::

```python run
CAPEX = 240            # k€
ANNUAL_GAIN = 64       # k€ par an
THRESHOLD = 4          # ans
MONTHS_PER_YEAR = 12

payback = CAPEX / ANNUAL_GAIN
margin_months = (THRESHOLD - payback) * MONTHS_PER_YEAR
verdict = "justifié" if payback <= THRESHOLD else "non justifié"
print(f"délai de récupération : {payback:.2f} ans".replace(".", ","))
print(f"business case : {verdict}")
print(f"marge avant le seuil : {margin_months:.0f} mois")
```

![Exercice 1, graphe exact des gains cumulés de la cellule de vision, 64 k€ par an de 0 à 6 ans : la droite croise le CAPEX de 240 k€ à 3,75 ans, avant le seuil de 4 ans en tirets rouges ; 3 mois de marge](img/prince2-delai-vision.svg)

**Sur le graphe.**

- **Droite bleue.** Les gains cumulés montent de 64 k€ chaque année.
- **Croisement.** Ils atteignent le CAPEX, 240 k€, à 3,75 ans : l'investissement est remboursé.
- **Interprétation.** Le croisement tombe 3 mois avant le seuil de 4 ans : le projet est justifié, mais une baisse de gains de quelques k€ par an suffirait à le faire basculer.

## Exercice 2 — Calculer un plafond de tolérance

**Difficulté : 2/5**

Une étape d'installation de quatre robots a un budget de 850 k€, avec une tolérance de ±8 %. En semaine 6, le coût réalisé vaut 540 k€ et l'équipe estime le coût restant à 385 k€.

1. Quelle est la tolérance en k€, et quelles sont les bornes de l'étape ?
2. Quelle est la prévision de fin d'étape ?
3. Faut-il déclarer une exception ?

**Solution.**

1. La tolérance vaut $850 \times 0{,}08 = 68$ k€. Les bornes sont $850 - 68 = 782$ k€ et $850 + 68 = 918$ k€.

2. La prévision additionne le réalisé et le restant estimé : $540 + 385 = 925$ k€.

3. Oui : $925 > 918$, la prévision dépasse le plafond de 7 k€. L'écart au budget, 75 k€, représente 8,8 % du budget, au-delà des 8 % permis.

::: demonstration

**Données.** $B = 850$ k€, $t = 0{,}08$, $AC = 540$ k€, $R = 385$ k€.

**On cherche.** Le plafond $P$, la prévision $F$, et si $F > P$.

**Raisonnement.** Démonstration directe : on applique les définitions du plafond et de la prévision, puis on compare.

Le plafond vaut :

$$P = 850 \times (1 + 0{,}08) = 918$$

La prévision vaut :

$$F = 540 + 385 = 925$$

L'écart au plafond est :

$$F - P = 925 - 918 = 7$$

En part du budget, le dépassement total vaut :

$$\frac{925 - 850}{850} \approx 0{,}088$$

**Conclusion.** $F = 925$ k€ dépasse $P = 918$ k€ de 7 k€ (8,8 % au-dessus du budget) : il faut déclarer une exception.

:::

```python run
budget, tolerance = 850, 0.08
actual, remaining = 540, 385
ceiling = budget * (1 + tolerance)
forecast = actual + remaining
print(f"bornes : {budget * (1 - tolerance):.0f} k€ et {ceiling:.0f} k€")
print(f"prévision : {forecast} k€ ; écart au plafond : {forecast - ceiling:.0f} k€")
print(f"dépassement du budget : {(forecast - budget) / budget:.3f}")
```

![Graphe — barre de tolérance de l'exercice 2 : zone verte jusqu'à 850 k€, zone orange jusqu'au plafond 918 k€, prévision rouge à 925 k€](img/prince2-exo1-graphe.svg)

**Sur le graphe.**

- **Zone orange.** Elle va du budget, 850 k€, au plafond, 918 k€ : c'est la tolérance de 68 k€.
- **Point rouge.** La prévision, 925 k€, se lit 7 k€ à droite du plafond.
- **Interprétation.** Le réalisé de la semaine 6 ne dit rien d'inquiétant ; seule la prévision montre la sortie de tolérance.

## Exercice 3 — Tolérance de délai : le seuil se franchit sur la prévision

**Difficulté : 3/5**

Une étape doit se terminer au jour J100, avec une tolérance de +14 jours. Au jalon de mi-étape (J50), l'avancement est de 44 % contre 50 % prévu. Le retard constaté sur le chemin critique est de 3 jours, et l'équipe projette un retard final de 18 jours.

1. Quelle est la date plafond de l'étape ?
2. L'exception est-elle déclenchée à J50 ?
3. De combien la prévision dépasse-t-elle le plafond ?

**Solution.**

1. Le plafond est J100 + 14 = J114.

2. Oui. La fin prévue est J100 + 18 = J118, après J114. C'est la prévision qui compte, pas les 3 jours constatés.

3. La prévision dépasse le plafond de 118 − 114 = 4 jours.

::: demonstration

**Données.** Fin prévue $D = 100$, tolérance $\tau = 14$ jours, retard constaté 3 jours, retard projeté $r = 18$ jours.

**On cherche.** Le plafond, la fin prévue, et si l'exception est déclenchée à J50.

**Raisonnement.** Démonstration directe : la règle d'exception compare la **prévision** au plafond.

Le plafond vaut :

$$D + \tau = 100 + 14 = 114$$

La fin prévue vaut :

$$D + r = 100 + 18 = 118$$

On compare les deux dates :

$$118 - 114 = 4 > 0$$

Avec le seul retard constaté, la fin serait J103, sous le plafond : le constat seul n'aurait rien déclenché.

**Conclusion.** La fin prévue J118 dépasse le plafond J114 de 4 jours : l'exception est déclenchée dès J50.

:::

```python run
planned_end, tolerance_days = 100, 14
observed_delay, projected_delay = 3, 18
ceiling = planned_end + tolerance_days
print(f"plafond : J{ceiling}")
print(f"fin prévue : J{planned_end + projected_delay}, soit {planned_end + projected_delay - ceiling} j au-delà")
print(f"avec le seul retard constaté : J{planned_end + observed_delay}")
```

![Graphe — frise de l'exercice 3 : jalon mi-étape à J50, fin prévue J100, zone orange de tolérance jusqu'à J114, prévision rouge à J118](img/prince2-exo2-graphe.svg)

**Sur le graphe.**

- **Zone orange.** Elle s'étend de J100 à J114 : 14 jours de tolérance.
- **Point rouge.** J118 se place 4 jours au-delà du plafond.
- **Interprétation.** L'alerte part à J50, soit $114 - 50 = 64$ jours avant le plafond, quand il reste des options.

## Exercice 4 — Découper la tolérance du projet sans l'empiler

**Difficulté : 3/5**

Le projet de modernisation d'usine a un budget de 3 740 k€ : initialisation 150 k€ (déjà dépensée, sans écart), étapes 1, 2 et 3 de 1 100, 1 400 et 1 090 k€. La direction accorde au projet une tolérance de coût de +10 %.

Le comité propose des tolérances d'étape croissantes avec le risque : +8 % pour l'étape 1, +12 % pour l'étape 2, +15 % pour l'étape 3.

1. Calculer la tolérance du projet en k€, puis la somme des tolérances d'étape proposées. La proposition est-elle acceptable ?
2. Quel taux uniforme $t$, appliqué aux trois étapes, consomme exactement la tolérance du projet ?
3. L'étape 1 se termine à 1 160 k€. Quel taux uniforme reste possible pour les étapes 2 et 3 ?

**Solution.**

1. **Empilement.** La tolérance du projet vaut $3\,740 \times 0{,}10 = 374$ k€. Les tolérances d'étape font $88 + 168 + 163{,}5 = 419{,}5$ k€, soit 45,5 k€ de trop : si chaque étape use sa tolérance, le projet sort de la sienne sans qu'aucune alerte d'étape ne parte.

2. **Taux uniforme.** Les trois étapes pèsent $1\,100 + 1\,400 + 1\,090 = 3\,590$ k€, d'où $t = 374 / 3\,590 \approx 10{,}4\ \%$.

3. **Après l'étape 1.** Elle a consommé 60 k€ de tolérance. Il reste $374 - 60 = 314$ k€ pour $1\,400 + 1\,090 = 2\,490$ k€, soit $t \leq 314 / 2\,490 \approx 12{,}6\ \%$.

::: demonstration

**Données.** Budgets d'étape $B_1 = 1\,100$, $B_2 = 1\,400$, $B_3 = 1\,090$ k€ ; budget du projet 3 740 k€, tolérance projet 10 % ; taux proposés 8, 12 et 15 % ; coût final de l'étape 1 : 1 160 k€.

**On cherche.** La somme des tolérances proposées comparée à celle du projet, puis le plus grand taux uniforme avant et après l'étape 1.

**Raisonnement.** Démonstration directe : la règle anti-empilement impose $\sum t_i B_i \leq$ tolérance du projet ; on l'écrit avec un taux commun $t$ et on résout.

La tolérance du projet et la somme proposée valent :

$$3\,740 \times 0{,}10 = 374 \qquad 0{,}08 \times 1\,100 + 0{,}12 \times 1\,400 + 0{,}15 \times 1\,090 = 419{,}5$$

Avec un taux commun, la condition devient une inéquation du premier degré :

$$t \times 3\,590 \leq 374$$

On divise les deux membres par 3 590 :

$$t \leq \frac{374}{3\,590} \approx 0{,}104$$

Après l'étape 1, on retire les 60 k€ consommés et l'on raisonne sur les deux étapes restantes :

$$t \times 2\,490 \leq 374 - 60 = 314$$

On divise les deux membres par 2 490 :

$$t \leq \frac{314}{2\,490} \approx 0{,}126$$

**Conclusion.** La proposition empile 419,5 k€ pour 374 k€ permis : elle est refusée. Le taux uniforme vaut au plus 10,4 % au départ, puis 12,6 % pour les étapes 2 et 3.

:::

```python run
STAGE_BUDGETS = {"étape 1": 1100, "étape 2": 1400, "étape 3": 1090}   # k€
PROJECT_BUDGET = 3740      # k€
PROJECT_TOLERANCE = 0.10
PROPOSED_RATES = {"étape 1": 0.08, "étape 2": 0.12, "étape 3": 0.15}
STAGE_1_FINAL = 1100 + 60  # k€


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


allowed = PROJECT_BUDGET * PROJECT_TOLERANCE
stacked = sum(PROPOSED_RATES[s] * b for s, b in STAGE_BUDGETS.items())
print(f"tolérance du projet : {fr(allowed, 0)} k€ ; somme proposée : {fr(stacked, 1)} k€")
print(f"excès : {fr(stacked - allowed, 1)} k€")
uniform = allowed / sum(STAGE_BUDGETS.values())
print(f"taux uniforme maximal : {fr(100 * uniform, 1)} %")
used = STAGE_1_FINAL - STAGE_BUDGETS["étape 1"]
remaining = STAGE_BUDGETS["étape 2"] + STAGE_BUDGETS["étape 3"]
print(f"après l'étape 1 : {fr(100 * (allowed - used) / remaining, 1)} %")
```

![Exercice 4, barres exactes empilées des tolérances d'étape en k€ : proposition 88 + 168 + 163,5 = 419,5, au-delà de la tolérance du projet de 374 k€ en tirets rouges ; taux uniforme de 10,4 % : 114,6 + 145,9 + 113,6 = 374](img/prince2-empilement.svg)

**Sur le graphe.**

- **Barre du haut.** Les trois tolérances proposées s'empilent jusqu'à 419,5 k€ et dépassent de 45,5 k€ la ligne rouge du projet.
- **Barre du bas.** Avec 10,4 % partout, l'empilement s'arrête juste sur la ligne : 374 k€.
- **Interprétation.** Une tolérance d'étape se dimensionne depuis celle du projet ; un comité qui veut plus de marge sur l'étape 3 doit en reprendre aux autres.

## Exercice 5 — Une prévision trop optimiste masque l'exception

**Difficulté : 4/5**

L'étape 3 (intégration et mise en service) a un budget $B = 1\,090$ k€ et une tolérance de coût de +5 %. En semaine 4, le travail réellement fait vaut $\text{EV} = 400$ k€ au prix du plan, pour un coût réalisé $AC = 440$ k€.

Le chef de projet estime le restant au prix du plan, $R = B - \text{EV}$, et conclut que tout va bien. L'assurance projet recalcule le restant au rythme constaté, $R' = (B - \text{EV}) / \text{CPI}$, avec $\text{CPI} = \text{EV} / AC$.

1. Calculer le plafond de l'étape et la prévision du chef de projet. Y a-t-il exception ?
2. Calculer le CPI, puis la prévision de l'assurance projet. Y a-t-il exception ?
3. Quel CPI faudrait-il tenir sur le travail restant pour finir juste au plafond ?

**Solution.**

1. **Prévision au prix du plan.** Plafond : $1\,090 \times 1{,}05 = 1\,144{,}5$ k€. Restant $1\,090 - 400 = 690$ k€, d'où $F = 440 + 690 = 1\,130$ k€ : sous le plafond, pas d'exception.

2. **Prévision au rythme constaté.** $\text{CPI} = 400 / 440 \approx 0{,}909$. Restant $690 / 0{,}909 = 759$ k€, d'où $F' = 440 + 759 = 1\,199$ k€ : 54,5 k€ au-dessus du plafond. Il faut déclarer l'exception dès la semaine 4.

3. **CPI à tenir.** Le restant ne doit pas dépasser $1\,144{,}5 - 440 = 704{,}5$ k€, donc $\text{CPI} \geq 690 / 704{,}5 \approx 0{,}979$ : l'équipe devrait gagner 7 points d'efficacité sur le reste de l'étape.

::: demonstration

**Données.** $B = 1\,090$ k€, $t = 0{,}05$, $\text{EV} = 400$ k€, $AC = 440$ k€.

**On cherche.** Le plafond $P$, les prévisions $F$ et $F'$, et le CPI minimal sur le restant.

**Raisonnement.** Démonstration directe : on calcule chaque prévision avec sa définition, on la compare au plafond, puis on résout l'inéquation $AC + (B - \text{EV})/c \leq P$ en $c$.

Le plafond et la prévision au prix du plan valent :

$$P = 1\,090 \times 1{,}05 = 1\,144{,}5 \qquad F = 440 + (1\,090 - 400) = 1\,130$$

L'indice de performance des coûts vaut $\text{CPI} = 400 / 440 = 10/11$, d'où la prévision au rythme constaté :

$$F' = 440 + 690 \times \frac{11}{10} = 1\,199 > 1\,144{,}5$$

Pour un CPI $c$ tenu sur le restant, la condition $F \leq P$ s'écrit :

$$440 + \frac{690}{c} \leq 1\,144{,}5$$

On retranche 440 aux deux membres, puis on multiplie par $c/704{,}5$, qui est positif :

$$c \geq \frac{690}{704{,}5} \approx 0{,}979$$

**Conclusion.** Au prix du plan, $F = 1\,130$ k€ reste sous le plafond ; au rythme constaté, $F' = 1\,199$ k€ le dépasse de 54,5 k€ : l'exception est due. Pour l'éviter, il faudrait un CPI d'au moins 0,979 sur le restant.

:::

```python run
BUDGET = 1090          # k€
TOLERANCE = 0.05
EARNED = 400           # k€, EV
ACTUAL = 440           # k€, AC


def fr(value, digits):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


ceiling = BUDGET * (1 + TOLERANCE)
remaining_plan = BUDGET - EARNED
forecast_plan = ACTUAL + remaining_plan
cpi = EARNED / ACTUAL
forecast_trend = ACTUAL + remaining_plan / cpi
required_cpi = remaining_plan / (ceiling - ACTUAL)
print(f"plafond : {fr(ceiling, 1)} k€")
print(f"prévision au prix du plan : {fr(forecast_plan, 0)} k€")
print(f"CPI : {fr(cpi, 3)} ; prévision au rythme constaté : {fr(forecast_trend, 0)} k€")
print(f"dépassement du plafond : {fr(forecast_trend - ceiling, 1)} k€")
print(f"CPI à tenir sur le restant : {fr(required_cpi, 3)}")
```

![Exercice 5, barre exacte de tolérance de l'étape 3 de 1 000 à 1 250 k€ : zone verte jusqu'au budget 1 090 k€, zone orange jusqu'au plafond 1 144,5 k€ ; prévision au prix du plan 1 130 k€ en bleu dans la zone orange, prévision au rythme constaté 1 199 k€ en rouge au-delà, 54,5 k€ de dépassement](img/prince2-prevision-cpi.svg)

**Sur le graphe.**

- **Point bleu.** La prévision du chef de projet, 1 130 k€, tombe dans la zone orange : rien ne semble à signaler.
- **Point rouge.** Au rythme constaté, la prévision passe à 1 199 k€, 54,5 k€ au-delà du plafond.
- **Interprétation.** Une prévision qui suppose que le reste ira au prix du plan cache la dérive déjà mesurée ; l'assurance projet sert à recalculer avant que l'exception ne devienne un fait accompli.

## Exercice 6 — Décision au comité

**Difficulté : 4/5**

Vous êtes l'exécutif. Le rapport d'exception de l'étape 2 du projet d'usine arrive avec un CAPEX prévisionnel de 3,72 M€ et des gains révisés à 610 k€ par an. Le seuil est un délai de récupération d'au plus 6,5 ans ; l'objectif de capacité est 48 300 unités par an (+15 % sur 42 000).

En semaine 8, 2,16 M€ ont déjà été dépensés.

Trois options sont sur la table :

- **A**, nouveau plan : étape 3 resserrée à 1,00 M€, CAPEX maintenu à 3,72 M€, capacité +15 % ;
- **B**, réduction du périmètre : retirer la deuxième cellule robotisée, soit −0,45 M€ de CAPEX, −90 k€ de gains par an et une capacité ramenée à +10 % ;
- **C**, arrêt du projet.

1. Calculer le délai de récupération des options A et B.
2. Quelle option tient à la fois le business case et l'objectif de capacité ?
3. Pourquoi l'option B, malgré un délai conforme, peut-elle être rejetée ?

**Solution.**

1. A : $3{,}72 / 0{,}610 \approx 6{,}10$ ans. B : CAPEX $3{,}72 - 0{,}45 = 3{,}27$ M€ et gains $610 - 90 = 520$ k€ par an, soit $3{,}27 / 0{,}520 \approx 6{,}29$ ans.

2. Seule **A** tient les deux : 6,10 ans sous le seuil, et 48 300 unités par an. B livre $42\,000 \times 1{,}10 = 46\,200$ unités, 2 100 de moins que la cible. C ne rapporte rien : les 2,16 M€ dépensés seraient perdus.

3. **La tolérance n'est pas le seul critère de décision** : un délai conforme ne compense pas un objectif stratégique manqué. Le comité décide sur le business case complet (coûts, gains, objectifs), pas sur un seul indicateur.

::: demonstration

**Données.** A : CAPEX 3,72 M€, gains 0,610 M€ par an, capacité $42\,000 \times 1{,}15$. B : CAPEX $3{,}72 - 0{,}45$, gains $0{,}610 - 0{,}090$, capacité $42\,000 \times 1{,}10$. Seuil 6,5 ans, cible 48 300 unités.

**On cherche.** Les options qui respectent à la fois le seuil et la cible de capacité.

**Raisonnement.** Démonstration directe : on calcule les deux critères pour chaque option, puis on retient celles qui les vérifient tous les deux.

Pour A, le délai de récupération vaut :

$$T_A = \frac{3{,}72}{0{,}610} \approx 6{,}10 < 6{,}5$$

La capacité de A vaut :

$$42\,000 \times 1{,}15 = 48\,300$$

Pour B, on calcule d'abord le CAPEX et les gains réduits :

$$3{,}72 - 0{,}45 = 3{,}27 \qquad 0{,}610 - 0{,}090 = 0{,}520$$

Le délai de récupération de B vaut alors :

$$T_B = \frac{3{,}27}{0{,}520} \approx 6{,}29 < 6{,}5$$

La capacité de B reste sous la cible :

$$42\,000 \times 1{,}10 = 46\,200 < 48\,300$$

**Conclusion.** A et B respectent le seuil de 6,5 ans, mais seule A atteint 48 300 unités par an : le comité retient l'option A.

:::

```python run
base_capacity, target_capacity, limit = 42000, 48300, 6.5
options = {"A": (3.72, 0.610, 1.15), "B": (3.72 - 0.45, 0.610 - 0.090, 1.10)}
for name, (capex, gains, growth) in options.items():
    payback = capex / gains
    capacity = round(base_capacity * growth)
    keeps = payback <= limit and capacity >= target_capacity
    print(f"{name} : payback {payback:.2f} ans, capacité {capacity} u/an -> {'retenue' if keeps else 'rejetée'}")
```

![Dessin — les trois options en vis-à-vis, avec l'échelle de payback : A à 6,10 ans et B à 6,29 ans sous le seuil rouge de 6,5 ans, décision du comité portant sur l'option A](img/prince2-exo3-decision.svg)

**Sur le schéma.**

- **Axe du délai.** A (6,10 ans) et B (6,29 ans) passent tous deux sous le seuil rouge de 6,5 ans.
- **Capacité.** B rate la cible de $48\,300 - 46\,200 = 2\,100$ unités par an.
- **Interprétation.** B paraît moins cher, mais seule l'option A tient la tolérance **et** le business case complet.

## Exercice 7 — Dérogation ou plan d'exception ? (exercice pivot : exception sous incertitude)

**Difficulté : 5/5**

Vous êtes l'exécutif du projet de modernisation d'usine. L'initialisation et l'étape 1 ont coûté 1,25 M€. Le rapport d'exception de l'étape 2 annonce une prévision de 1,49 M€, au-delà du plafond de 1,47 M€.

Le projet a déjà 4 semaines de retard. Ses tolérances sont un coût final d'au plus 3,85 M€ et un retard d'au plus 6 semaines ; les gains attendus valent 610 k€ par an, pour un délai de récupération d'au plus 6,5 ans.

Le chef de projet présente deux options :

- **A**, plan d'exception : étape 3 resserrée de 1,09 à 1,00 M€. Deux risques indépendants s'y attachent : dépassement de 0,15 M€ (probabilité 0,40) et retard de 3 semaines (probabilité 0,25) ;
- **B**, dérogation : l'étape 2 reçoit une tolérance portée à +90 k€, l'étape 3 garde son plan validé de 1,09 M€, sans risque nouveau.

1. Calculer le coût final de B, les deux coûts finaux possibles de A et le coût espéré de A.
2. Calculer la probabilité que A reste dans les deux tolérances du projet.
3. Calculer le délai de récupération de B et celui de A dans le pire cas. Pour quelle probabilité de dépassement les deux options auraient-elles le même coût espéré ?

![Exercice 7 : arbre des deux options ; B mène à un seul cas, 3,83 M€ et 4 semaines de retard ; A se partage en quatre cas selon le dépassement (0,40) et le retard (0,25) : 3,74 M€ et 4 semaines (0,45), 3,74 M€ et 7 semaines (0,15), 3,89 M€ et 4 semaines (0,30), 3,89 M€ et 7 semaines (0,10) ; seul le premier cas de A reste dans les tolérances de 3,85 M€ et 6 semaines](img/prince2-arbre-options.svg)

**Rappel.** [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : si deux événements sont indépendants, la probabilité qu'ils se produisent ensemble est le produit de leurs probabilités, et l'événement contraire de $E$ a la probabilité $1 - P(E)$.

**Rappel.** [PMBOK](pmbok.md) : la valeur monétaire espérée d'un risque (EMV) est sa probabilité multipliée par son impact ; on l'ajoute au coût certain pour obtenir le coût espéré d'une option.

**Solution.**

1. **Coûts.** B : $1{,}25 + 1{,}49 + 1{,}09 = 3{,}83$ M€, certain. A : $1{,}25 + 1{,}49 + 1{,}00 = 3{,}74$ M€ sans dépassement, $3{,}89$ M€ avec. Coût espéré de A : $3{,}74 + 0{,}40 \times 0{,}15 = 3{,}80$ M€.

2. **Tolérances.** A sort du coût si le dépassement survient ($3{,}89 > 3{,}85$), et du délai si le retard survient ($4 + 3 = 7 > 6$ semaines). A reste dans les deux avec la probabilité $0{,}60 \times 0{,}75 = 0{,}45$ ; dans 55 % des cas, il faudra rendre la main à la direction.

3. **Rentabilité et seuil.** B : $3{,}83 / 0{,}610 \approx 6{,}28$ ans ; A dans le pire cas : $3{,}89 / 0{,}610 \approx 6{,}38$ ans ; les deux restent sous 6,5 ans. Les coûts espérés seraient égaux si $3{,}74 + 0{,}15\,p = 3{,}83$, soit $p = 0{,}60$.

**Décision : l'exécutif retient B, la dérogation. Elle coûte 30 k€ de plus en moyenne, mais elle reste sûrement dans les tolérances du projet, alors que A aurait 55 % de chances de déclencher une exception de projet.**

::: demonstration

**Données.** Coût engagé 1,25 M€ ; étape 2 à 1,49 M€ ; étape 3 : 1,09 M€ (B) ou 1,00 M€ (A) ; dépassement $D$ de 0,15 M€ avec $P(D) = 0{,}40$ ; retard $R$ de 3 semaines avec $P(R) = 0{,}25$, $D$ et $R$ indépendants ; tolérances 3,85 M€ et 6 semaines ; retard actuel 4 semaines ; gains 0,610 M€ par an.

**On cherche.** Les coûts de A et B, le coût espéré de A, $P(\overline{D} \cap \overline{R})$, les délais de récupération et la probabilité $p$ qui égalise les coûts espérés.

**Raisonnement.** Démonstration directe : on additionne les coûts de chaque branche, on calcule l'espérance par l'EMV, puis la probabilité de rester dans les tolérances par indépendance ; enfin, on résout une équation du premier degré en $p$.

Le coût de B et le coût espéré de A valent :

$$C_B = 1{,}25 + 1{,}49 + 1{,}09 = 3{,}83 \qquad E(C_A) = 3{,}74 + 0{,}40 \times 0{,}15 = 3{,}80$$

Comme $3{,}74 \leq 3{,}85 < 3{,}89$ et $4 \leq 6 < 7$, A reste dans les tolérances seulement si ni $D$ ni $R$ ne surviennent. Les contraires d'événements indépendants sont indépendants :

$$P(\overline{D} \cap \overline{R}) = (1 - 0{,}40) \times (1 - 0{,}25) = 0{,}45$$

Les délais de récupération de B et de A dans le pire cas valent :

$$T_B = \frac{3{,}83}{0{,}610} \approx 6{,}28 \qquad T_A^{\max} = \frac{3{,}89}{0{,}610} \approx 6{,}38$$

L'égalité des coûts espérés donne enfin :

$$3{,}74 + 0{,}15\,p = 3{,}83$$

On retranche 3,74 aux deux membres, puis on divise par 0,15 :

$$p = \frac{0{,}09}{0{,}15} = 0{,}60$$

**Conclusion.** $C_B = 3{,}83$ M€ contre $E(C_A) = 3{,}80$ M€ ; A ne reste dans les deux tolérances qu'avec la probabilité 0,45 ; les deux délais restent sous 6,5 ans ; l'égalité des coûts espérés aurait lieu pour $p = 0{,}60$.

:::

```python run
SPENT = 1.25                 # M€, initialisation + étape 1
STAGE_2 = 1.49               # M€, prévision de l'étape 2
STAGE_3_PLAN = 1.09          # M€, option B
STAGE_3_TIGHT = 1.00         # M€, option A
OVERRUN, P_OVERRUN = 0.15, 0.40
SLIP_WEEKS, P_SLIP = 3, 0.25
CURRENT_DELAY = 4            # semaines
COST_LIMIT, DELAY_LIMIT = 3.85, 6
ANNUAL_GAIN = 0.610          # M€ par an
PAYBACK_LIMIT = 6.5          # ans


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


cost_b = SPENT + STAGE_2 + STAGE_3_PLAN
cost_a = SPENT + STAGE_2 + STAGE_3_TIGHT
expected_a = cost_a + P_OVERRUN * OVERRUN
print(f"B : {fr(cost_b, 2)} M€ ; A : {fr(cost_a, 2)} ou {fr(cost_a + OVERRUN, 2)} M€")
print(f"coût espéré de A : {fr(expected_a, 2)} M€")
cost_ok = cost_a + OVERRUN <= COST_LIMIT
delay_ok = CURRENT_DELAY + SLIP_WEEKS <= DELAY_LIMIT
p_inside = (1 if cost_ok else 1 - P_OVERRUN) * (1 if delay_ok else 1 - P_SLIP)
print(f"P(A dans les deux tolérances) = {fr(p_inside, 2)}")
print(f"délai B : {fr(cost_b / ANNUAL_GAIN, 2)} ans ; "
      f"A au pire : {fr((cost_a + OVERRUN) / ANNUAL_GAIN, 2)} ans (seuil {fr(PAYBACK_LIMIT, 1)})")
print(f"probabilité d'égalité des coûts espérés : {fr((cost_b - cost_a) / OVERRUN, 2)}")
```

![Exercice 7, graphe exact du coût espéré de A en fonction de la probabilité de dépassement p, droite 3,74 + 0,15 p de 0 à 1 : à p = 0,40 elle vaut 3,80 M€ ; elle croise le coût certain de B, 3,83 M€, à p = 0,60 ; plafond du projet 3,85 M€ en tirets rouges, atteint seulement par le pire cas de A, 3,89 M€](img/prince2-cout-espere.svg)

**Sur le graphe.**

- **Droite bleue.** Le coût espéré de A monte de 3,74 à 3,89 M€ quand $p$ va de 0 à 1 ; à $p = 0{,}40$, il vaut 3,80 M€.
- **Droite orange.** B coûte 3,83 M€ quel que soit $p$ ; les deux droites se croisent à $p = 0{,}60$.
- **Tirets rouges.** Le plafond de 3,85 M€ passe au-dessus de B mais sous le pire cas de A.
- **Interprétation.** A n'est moins cher qu'en moyenne ; le comité qui tient à ses tolérances paie 30 k€ pour la certitude de B.

# Ce qu'il faut retenir

- Un projet PRINCE2 n'existe que tant que son business case tient, et il est recalculé à chaque porte.

  - $\boldsymbol{T = \dfrac{\text{CAPEX}}{G}}$

- Chaque niveau de gouvernance reçoit une tolérance chiffrée et gère dedans, sans demander la permission.

  - $\boldsymbol{P = B \times (1 + t)}$

- L'exception se déclenche quand la prévision sort de la tolérance, pas quand le constat la franchit.

  - $\boldsymbol{F = AC + R > P \ \Rightarrow\ \text{exception}}$

- Les tolérances se découpent en cascade : la somme des tolérances d'étape tient dans la tolérance projet.

  - $\boldsymbol{\sum \text{tolérances d'étape} \le \text{tolérance du projet}}$

- Le comité décide aux portes et sur exceptions, jamais entre les deux : l'ordre du jour vient des chiffres.

  - $\boldsymbol{\text{options} = \{\text{dérogation} ; \text{réduire} ; \text{arrêter}\}}$

- PRINCE2 brille sur les projets à engagement lourd et étape par étape (CAPEX, infrastructures) ; il pèse lourd sur les projets exploratoires, où un cadre agile ou hybride est plus adapté.

  - $\boldsymbol{7 \text{ principes} \times 7 \text{ pratiques} \times 7 \text{ processus}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir qui décide quoi | Direction → comité (exécutif, utilisateur, fournisseur) → chef de projet → lots | Ce que la méthode représente |
| Découper le projet en points de décision | Étapes de management et portes (continuer / modifier / arrêter) | La gestion par étapes |
| Vérifier que le projet vaut encore le coup | Délai de récupération $T = \text{CAPEX} / G$, comparé au seuil | Le business case tenu à jour |
| Fixer le seuil d'alerte d'une étape | Plafond = budget × (1 + t), ex. 1 400 × 1,05 = 1 470 k€ | Les tolérances |
| Savoir quand escalader | Prévision $F = AC + R$, comparée au plafond | Les tolérances |
| Réagir à une exception | Rapport d'exception + options : dérogation, réduire, arrêter | Le comité de pilotage |
| Éviter l'empilement de tolérances | Somme des tolérances d'étape ≤ tolérance projet | Pièges classiques |
| Décider au comité | Business case complet (délai, capacité, objectifs), pas un seul chiffre | Exercice 6 |
| Juger un investissement d'un coup d'œil | $T = \text{CAPEX} / G$, ex. 240 / 64 = 3,75 ans ≤ 4 ans | Exercice 1 |
| Découper la tolérance du projet | $\sum t_i B_i \leq$ tolérance projet ; taux uniforme 374 / 3 590 ≈ 10,4 % | Exercice 4 |
| Prévoir au rythme constaté | $F' = AC + (B - \text{EV}) / \text{CPI}$, ex. 1 199 k€ contre 1 130 k€ au prix du plan | Exercice 5 |
| Choisir entre dérogation et plan d'exception | Coût espéré (EMV) et probabilité de rester dans les tolérances, ex. 3,80 M€ mais 0,45 | Exercice 7 |

# Ressources et liens

- [Rechercher : PRINCE2 principes thèmes processus](https://www.youtube.com/results?search_query=PRINCE2+principes+th%C3%A8mes+processus)
- [Rechercher : PRINCE2 gestion par exception et tolérances](https://www.youtube.com/results?search_query=PRINCE2+gestion+par+exception+tol%C3%A9rances)
- [Rechercher : PRINCE2 comité de pilotage et rôles du project board](https://www.youtube.com/results?search_query=PRINCE2+project+board+r%C3%B4les+comit%C3%A9+de+pilotage)
- [Rechercher : PRINCE2 business case justification continue](https://www.youtube.com/results?search_query=PRINCE2+business+case+justification+continue)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
