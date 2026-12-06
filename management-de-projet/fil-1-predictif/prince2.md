---
titre: PRINCE2 : gouverner un projet par étapes et par tolérances
niveau: intermediaire
classe: BAC+2
tags: [transversal, prince2, gouvernance]
ordre: 4
resume: PRINCE2 encadre le projet par un business case tenu à jour, des étapes de management et des tolérances déléguées en cascade. Ce chapitre couvre les 7 principes, 7 thèmes et 7 processus, le comité de pilotage et le déclenchement chiffré des exceptions — le socle des gouvernances Stage-Gate et EVM.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PRINCE2 (AXELOS)** · **Vient de** : [Cycle en V](cycle-en-v.md), [Waterfall et chemin critique](waterfall-chemin-critique.md) · **Sert à** : [Stage-Gate](stage-gate.md), [EVM — valeur acquise](../fil-4-pilotage/evm.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 17 juin 2021), 2e et 3e années au BO spécial n° 4 du 26 mai 2022 · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (pilotage d'un projet industriel) ; référentiel du métier : PRINCE2 7e édition (PeopleCert / Axelos)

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

## Exercice 1 — Calculer un plafond de tolérance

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

![Graphe — barre de tolérance de l'exercice 1 : zone verte jusqu'à 850 k€, zone orange jusqu'au plafond 918 k€, prévision rouge à 925 k€](img/prince2-exo1-graphe.svg)

**Sur le graphe.**

- **Zone orange.** Elle va du budget, 850 k€, au plafond, 918 k€ : c'est la tolérance de 68 k€.
- **Point rouge.** La prévision, 925 k€, se lit 7 k€ à droite du plafond.
- **Interprétation.** Le réalisé de la semaine 6 ne dit rien d'inquiétant ; seule la prévision montre la sortie de tolérance.

## Exercice 2 — Tolérance de délai : le seuil se franchit sur la prévision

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

![Graphe — frise de l'exercice 2 : jalon mi-étape à J50, fin prévue J100, zone orange de tolérance jusqu'à J114, prévision rouge à J118](img/prince2-exo2-graphe.svg)

**Sur le graphe.**

- **Zone orange.** Elle s'étend de J100 à J114 : 14 jours de tolérance.
- **Point rouge.** J118 se place 4 jours au-delà du plafond.
- **Interprétation.** L'alerte part à J50, soit $114 - 50 = 64$ jours avant le plafond, quand il reste des options.

## Exercice 3 — Décision au comité (exercice pivot : décision)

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
| Décider au comité | Business case complet (délai, capacité, objectifs), pas un seul chiffre | Exercice 3 |

# Ressources et liens

- [Rechercher : PRINCE2 principes thèmes processus](https://www.youtube.com/results?search_query=PRINCE2+principes+th%C3%A8mes+processus)
- [Rechercher : PRINCE2 gestion par exception et tolérances](https://www.youtube.com/results?search_query=PRINCE2+gestion+par+exception+tol%C3%A9rances)
- [Rechercher : PRINCE2 comité de pilotage et rôles du project board](https://www.youtube.com/results?search_query=PRINCE2+project+board+r%C3%B4les+comit%C3%A9+de+pilotage)
- [Rechercher : PRINCE2 business case justification continue](https://www.youtube.com/results?search_query=PRINCE2+business+case+justification+continue)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
