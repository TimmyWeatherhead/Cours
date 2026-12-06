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

Le cycle en V du maillon précédent décrit **comment construire** : on descend des besoins vers le code ou le matériel, puis on remonte par les tests. Il ne dit rien de **qui décide quoi, quand, et sur quelles preuves**. Sur un chantier réel, cette absence coûte cher : un projet d'usine lancé sur un business case de 3,5 M€ finit à 4,4 M€ parce que personne n'a jamais reposé la question « pourquoi continue-t-on ? » ; un comité noyé dans les rapports hebdomadaires découvre le dépassement quand il est irréversible.

PRINCE2 (PRojects IN Controlled Environments) est une méthode de **gouvernance**, pas d'ingénierie. Elle ne remplace pas votre cycle en V : elle l'enveloppe d'un cadre de décision. Son idée centrale tient en une phrase : **un projet n'existe que tant que son business case tient**, et tant qu'il tient, on le gouverne par étapes avec des tolérances déléguées.

::: facile
Le cycle en V dit comment construire.
Il dit peu qui décide et quand.
La méthode PRINCE2 organise les **décisions** du projet.
Elle complète le cycle en V.
:::

## Les 7 principes

Les principes sont les sept règles qu'un projet doit respecter pour s'appeler PRINCE2. Chacun répond à un échec de terrain bien connu :

1. **Justification continue du business case** — le « pourquoi » est réévalué à chaque étape, pas écrit une fois pour toutes.
2. **Apprendre de l'expérience** — les leçons des projets précédents sont cherchées au démarrage et consignées pendant tout le projet.
3. **Rôles et responsabilités définis** — personne ne dit jamais « je pensais que c'était à lui de décider ».
4. **Gestion par étapes** — on planifie en détail l'étape qui vient, grossièrement les suivantes.
5. **Gestion par exception** — chaque niveau délègue avec une tolérance chiffrée ; on n'escalade que si elle est dépassée.
6. **Orientation produits** — on décrit ce qui doit être livré (et ses critères d'acceptation) avant de décrire comment.
7. **Adaptation au projet** — le cadre s'allège pour un petit projet interne et se renforce pour un CAPEX industriel.

::: facile
La méthode a 7 règles.
Par exemple : on vérifie souvent que le projet vaut encore le coup.
On apprend des projets passés.
Chaque personne sait ce qu'elle doit faire.
:::

## Les 7 thèmes et les 7 processus

Les thèmes sont les questions que la gouvernance pose en continu ; les processus sont les moments où l'on y répond.

| Thème (question posée) | Réponse PRINCE2 |
|---|---|
| Business case | Pourquoi ce projet, et pourquoi encore aujourd'hui ? |
| Organisation | Qui est Executive, qui est chef de projet, qui contrôle ? |
| Qualité | Quels critères d'acceptation pour chaque produit ? |
| Plans | Quel plan pour l'étape qui vient, quel plan de secours ? |
| Risques | Quels risques, quel propriétaire, quelle réponse ? |
| Changement | Qui arbitre une demande de modification, à quel seuil ? |
| Avancement | Où en est-on face aux tolérances, et quand alerte-t-on ? |

| Processus (moment du projet) | Rôle |
|---|---|
| Préparer le projet | On esquive : brief, Executive nommé, décision de lancer l'initialisation |
| Initialiser le projet | On fonde : business case détaillé, plans, tolérances projet |
| Diriger le projet | Le comité de pilotage décide aux portes et sur les exceptions |
| Contrôler une étape | Le chef de projet pilote au quotidien, dans la tolérance |
| Gérer la livraison des produits | Les responsables de lots construisent les produits |
| Gérer une fin d'étape | On rend des comptes, on met à jour le business case, on replanifie |
| Clôturer le projet | Acceptation formelle, bilan, transfert des bénéfices |

::: facile
Les **thèmes** sont les questions à se poser tout le temps.
Les **processus** sont les moments où on y répond.
:::

## La gouvernance dessinée

La méthode se comprend d'abord comme une **cascade de décisions et de comptes rendus**. La direction d'entreprise finance et fixe les tolérances du projet. Le comité de pilotage les décline en tolérances d'étape et les délègue au chef de projet. Celui-ci mande des responsables de lots. Chaque niveau rend compte à celui du dessus — mais **seulement** au rythme convenu ou sur exception.

![Dessin 1 — Gouvernance PRINCE2 : la direction fixe les tolérances projet, le comité de pilotage (Executive, utilisateur principal, fournisseur principal) délègue au chef de projet avec tolérances d'étape, l'assurance projet contrôle indépendamment, les responsables de lots livrent](img/prince2-copil.svg)

Trois rôles du comité méritent d'être distingués, car leurs intérêts diffèrent : l'**Executive** possède le business case et arbitre l'argent ; l'**utilisateur principal** représente ceux qui exploiteront l'usine modernisée ; le **fournisseur principal** représente ceux qui construisent. L'**assurance projet**, seule, regarde la méthode elle-même : elle vérifie que les comptes rendus disent la vérité, indépendamment du chef de projet.

> **À retenir** : PRINCE2 ne dessine pas le produit, il dessine la chaîne de décision autour du produit — et chaque maillon de cette chaîne reçoit une tolérance chiffrée.

::: facile
La direction donne l'argent et fixe les limites.
Un **comité** pilote le projet.
Le chef de projet gère le travail de chaque jour.
Il prévient le comité si une limite est dépassée.
:::

# Les règles et les indicateurs

## La gestion par étapes

Un projet PRINCE2 ne consomme jamais son budget d'un bloc : il est découpé en **étapes de management**, séparées par des **portes** où le comité de pilotage décide de continuer, de modifier ou d'arrêter. La règle existe pour prévenir l'engagement irréversible : tant que la porte 1 n'est pas passée, les études peuvent coûter 100 k€, pas 3 M€.

![Dessin 2 — Le projet modernisation d'usine découpé en initialisation 0,15 M€, étapes 1 à 3 de 1,10, 1,40 et 1,09 M€, clôture ; portes orange où le comité valide rapport de fin d'étape et business case à jour](img/prince2-etapes.svg)

Ce que cela représente. Chaque porte est un point de rendu de comptes : rapport de fin d'étape, business case actualisé, plan de l'étape suivante en détail. Le découpage se fait par **risque** : plus l'étape suivante est incertaine, plus elle doit être courte, pour que le comité reprenne la main vite.

## Le business case tenu à jour

Le business case est un document **vivant**. Il compare, à chaque porte, les coûts prévisionnels aux gains attendus, et pose une question fermée : la justification tient-elle encore ? Sur notre usine, la règle d'investissement de l'entreprise est un **retour sur investissement (payback) inférieur ou égal à 6,5 ans**.

$$\text{payback} = \frac{\text{CAPEX}}{\text{gains annuels}}$$

Cas de base : CAPEX de 3,50 M€ et gains de 700 k€ par an.

$$\text{payback} = \frac{3{,}50}{0{,}700} = 5{,}00 \text{ ans}$$

À la porte de l'étape 1, le CAPEX prévisionnel est révisé à 3,72 M€ et les gains à 610 k€ par an. On vérifie que la dérive de coût reste dans la tolérance projet de +10 % : 3,50 × 1,10 = 3,85 M€, et 3,72 < 3,85 ✓. Puis on recalcule :

$$\text{payback} = \frac{3{,}72}{0{,}610} = 6{,}10 \text{ ans}$$

6,10 < 6,50 ✓ : le projet continue, mais sous surveillance — l'écart avec le seuil n'est plus que de 0,4 an. Si la révision suivante avait donné plus de 6,5 ans, la porte aurait servi à **arrêter** un projet viable sur le papier six mois plus tôt. C'est exactement l'échec que la règle prévient.

## Les tolérances et la gestion par exception

La tolérance est la quantité de dérive acceptée **avant** de devoir rendre la main. Elle se délègue en cascade : la direction fixe la tolérance projet (ici ±6 semaines et +10 % de coût), le comité la découpe en tolérances d'étape (ici ±5 % de coût et ±2 semaines par étape), le chef de projet en tolérances de lots. Chaque niveau gère **dedans** sa tolérance sans demander la permission.

Le calcul clé est celui du plafond d'une étape. Étape 2 : budget de 1 400 k€, tolérance de +5 %.

$$\text{plafond} = 1\,400 \times (1 + 0{,}05) = 1\,470 \text{ k€}$$

La prévision de fin d'étape se construit à partir du réalisé et du coût restant estimé. En semaine 8, le coût réalisé vaut AC = 930 k€ et l'équipe estime le reste à 560 k€.

$$\text{prévision} = \text{AC} + \text{coût restant estimé} = 930 + 560 = 1\,490 \text{ k€}$$

1 490 > 1 470 : la prévision sort de la tolérance de 20 k€. Vérification : l'écart vaut 1 490 − 1 400 = 90 k€, soit 6,4 % du budget, au-delà des 5 % autorisés ✓. C'est le déclencheur de l'**exception**.

![Dessin 3 — Barre de tolérance de l'étape 2 : zone verte jusqu'au budget 1 400 k€, zone orange de tolérance jusqu'au plafond 1 470 k€, prévision 1 490 k€ en rouge au-delà ; en dessous, le circuit d'escalade du rapport d'exception à la décision du comité](img/prince2-exception.svg)

Ce que cela représente. Le chef de projet **ne franchit jamais lui-même sa tolérance** : il la signale, avec des options chiffrées. Le comité choisit : accorder une dérogation (nouvelle tolérance), réduire le périmètre, ou arrêter. La règle protège les deux parties — le chef de projet garde sa liberté d'action au quotidien, le comité garde la main sur ce qui dérape.

## Le comité de pilotage en action

Le comité se réunit peu et au bon moment : aux portes d'étape, et sur exception. Entre les deux, il reçoit des rapports d'avancement brefs — la tolérance tient, donc rien à arbitrer. Cette discipline est ce qui distingue un comité PRINCE2 d'un comité qui relit 40 diapositives sans décider : **l'ordre du jour est imposé par les chiffres** (tolérance dépassée ou porte atteinte), pas par le calendrier.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Executive | Propriétaire du business case, arbitre l'argent | Le directeur industriel qui finance la modernisation |
| Utilisateur principal | Représente les futurs exploitants | Le responsable de la ligne d'assemblage |
| Fournisseur principal | Représente ceux qui construisent | Le chef du bureau d'études et des achats |
| Assurance projet | Contrôle indépendant de la méthode | L'ingénieur PMO qui audite les rapports |
| Tolérance | Dérive acceptée avant escalade | +5 % de coût, +2 semaines par étape |
| Dérogation | Nouvelle tolérance accordée par le comité | +90 k€ transférés d'une étape à l'autre |
| Rapport d'exception | Alerté quand la prévision sort de la tolérance | Prévision 1 490 k€ contre plafond 1 470 k€ |
| Porte d'étape | Point de décision continuer / modifier / arrêter | Fin des études, avant de commander les robots |
| Plan d'exception | Re-planification proposée avec l'exception | Étape 3 resserrée de 1,09 à 1,00 M€ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Cycle en V<br/>descente des besoins,<br/>remontée des tests"] --> P["PRINCE2<br/>gouvernance par étapes,<br/>tolérances et exceptions"]
    P --> S["Stage-Gate<br/>portes de revue<br/>au niveau du portefeuille"]
    P --> E["EVM — valeur acquise<br/>mesure objective<br/>de la dérive"]
```

**Vient du [cycle en V](cycle-en-v.md)** : le V fournit le contenu technique — phases de conception et remontée des tests. PRINCE2 lui apporte la gouvernance qui lui manque : les phases du V deviennent des étapes de management avec portes, business case et tolérances. Le cycle en V dit *ce qu'on construit et quand on le vérifie* ; PRINCE2 dit *qui autorise à continuer et sur quelles preuves*.

**Sert au [Stage-Gate](stage-gate.md)** : la porte d'étape PRINCE2 est l'ancêtre direct des gates de développement produit — on y ajoute les critères de passage et la dimension portefeuille. **Sert à [l'EVM](../fil-4-pilotage/evm.md)** : la prévision qui déclenche l'exception (AC + coût restant estimé) est une estimation d'équipe, forcément optimiste ; l'EVM la remplace par une mesure objective (CPI, SPI) calculée sur la valeur acquise. Un projet PRINCE2 bien instrumenté en EVM voit ses exceptions se déclencher plus tôt et avec moins de discussion.

# Exemple travaillé

**Projet** : modernisation d'une usine — remplacement d'une ligne d'assemblage vieillissante. CAPEX cible 3,50 M€, gains attendus 700 k€ par an (moindre maintenance, cadence accrue), capacité de 42 000 à 48 300 unités par an (+15 %). Seuil d'investissement de l'entreprise : payback ≤ 6,5 ans.

**Étape 1 — Initialiser et fixer les tolérances.** La direction d'entreprise fixe les tolérances projet : ±6 semaines de délai, +10 % de coût (plafond 3,50 × 1,10 = 3,85 M€). Le chef de projet rédige le business case de référence : payback de 5,00 ans (calcul ci-dessus ✓), et le plan d'initialisation. Le comité valide : le projet démarre.

**Étape 2 — Mener l'étape 1 (études et approvisionnements) et passer la porte.** Budget 1,10 M€, tolérance ±5 % (±55 k€) et ±2 semaines. L'étape se termine à 1,08 M€ — dans la tolérance ✓ — mais les appels d'offres révèlent deux hausses : le CAPEX total passe à 3,72 M€ et les gains révisés à 610 k€ par an. Au rapport de fin d'étape, le business case est recalculé : payback de 6,10 ans, toujours sous le seuil de 6,5 ans ✓. Décision : **continuer**, en consignant la vigilance.

**Étape 3 — Mener l'étape 2 (travaux et intégration) et détecter l'exception.** Budget 1 400 k€, 12 semaines, tolérance ±5 % (plafond 1 470 k€). En semaine 8, le coût cumulé atteint 930 k€, et deux lots critiques (retenues d'acier, intégration automate) estiment leur reste à 560 k€. La prévision vaut 1 490 k€, soit 20 k€ au-delà du plafond → **rapport d'exception** au comité, avec options chiffrées.

**Étape 4 — Décider.** Le comité retient la re-planification : l'étape 3 (essais, formation, documentation) est resserrée de 1,09 à 1,00 M€, ce qui libère les 90 k€ consommés par l'étape 2. Le CAPEX total reste 0,15 + 1,08 + 1,49 + 1,00 = 3,72 M€, sous le plafond projet de 3,85 M€ ✓ ; le payback reste 6,10 ans ✓ ; la capacité cible est intacte. Aucune dérogation aux tolérances projet n'a été nécessaire : l'exception s'est réglée **entre étapes**, au niveau du comité.

```python run
# Tolérances et exception de l'exemple travaillé
capex_cible, gains_base = 3.50, 700.0        # M€, k€/an
tol_projet = 0.10
seuil_payback = 6.5

plafond_projet = capex_cible * (1 + tol_projet)
payback_base = capex_cible / (gains_base / 1000)

capex_rev, gains_rev = 3.72, 610.0
payback_rev = capex_rev / (gains_rev / 1000)

b_et2, tol_et2 = 1400.0, 0.05                # k€
plafond_et2 = b_et2 * (1 + tol_et2)
ac, reste = 930.0, 560.0
prev = ac + reste

print(f"Plafond projet : {plafond_projet:.2f} M€ | payback base : {payback_base:.2f} ans")
print(f"Porte étape 1 : payback révisé {payback_rev:.2f} ans -> "
      f"{'viable' if payback_rev <= seuil_payback else 'non viable'}")
print(f"Plafond étape 2 : {plafond_et2:.0f} k€ | prévision : {prev:.0f} k€ | "
      f"{'EXCEPTION' if prev > plafond_et2 else 'dans la tolérance'} "
      f"(écart {prev - plafond_et2:+.0f} k€)")
print(f"Après décision : 0.15 + 1.08 + 1.49 + 1.00 = {0.15+1.08+1.49+1.00:.2f} M€ "
      f"(< {plafond_projet:.2f} ✓)")
```

Le script affiche : plafond projet 3,85 M€, payback de base 5,00 ans ; porte d'étape 1 viable à 6,10 ans ; étape 2 en **EXCEPTION** (1 490 − 1 470 = +20 k€) ; après décision, 3,72 M€ sous le plafond ✓.

![Dessin 4 — Courbe des coûts cumulés de l'étape 2 : réalisé bleu de 0 à 930 k€ en semaine 8, ligne grise du budget 1 400 k€, ligne rouge du plafond 1 470 k€, prévision orange pointillée qui atteint 1 490 k€ et franchit le plafond en semaine 11,9](img/prince2-courbe-etape2.svg)

**Sur le graphe.** La courbe bleue (coût réalisé) croise le budget gris en semaine 11,4 (930 + 140 par semaine ≈ 1 400 à S11,4) et le plafond rouge en semaine 11,9 — mais l'exception est déclarée dès la **semaine 8** : c'est la prévision, pas le réalisé, qui franchit le plafond. On le vérifie par le calcul : le réalisé S8 vaut 930 k€, la pente de la prévision vaut (1 490 − 930) ÷ 4 = 140 k€ par semaine, et 930 + 140 × 3,9 ≈ 1 470 k€ atteint le plafond vers S11,9. Déclarer en S8 laisse 4 semaines au comité pour décider ; attendre S11,9 ne laisserait rien.

# Pièges classiques

> **Piège classique** : écrire le business case à l'initialisation et ne plus jamais l'ouvrir. Conséquence : on finit un projet qui ne sert plus rien. Détection : comparez le document affiché à la porte avec la réalité chiffrée — si l'usine affiche encore « payback 5,0 ans » alors que le CAPEX est passé à 3,72 M€ et les gains à 610 k€ par an, le vrai chiffre est 6,10 ans, et la décision « continuer » a été prise sur un document périmé.

> **Piège n°2** : confondre constat et prévision dans la gestion par exception. « On n'a que 3 jours de retard, on alertera en dépassant. » Faux : l'exception se déclenche quand la **prévision** sort de la tolérance. À J50, un retard constaté de 3 jours projette une fin à J118 contre un plafond J114 — 4 jours au-delà. Attendre J114 pour alerter, c'est découvrir la rupture le jour où il ne reste aucune option de re-planification.

> **Piège n°3** : recopier la tolérance projet sur chaque étape au lieu de la découper. Avec une tolérance de +10 % recopiée sur les trois étapes de 1,10, 1,40 et 1,09 M€ : 1,21 + 1,54 + 1,20 = 3,95 M€, plus 0,15 M€ d'initialisation = 4,10 M€ — chaque étape tient « sa » tolérance, mais le projet dépasse le sien (4,10 > 3,85). Détection : la somme des tolérances d'étape ne doit jamais excéder la tolérance projet.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Calculer un plafond de tolérance

Une étape d'installation de quatre robots a un budget de 850 k€ avec une tolérance de ±8 %. En semaine 6, le coût réalisé vaut 540 k€ et l'équipe estime le coût restant à 385 k€.

1. Quelle est la tolérance en k€ et quelles sont les bornes de l'étape ?
2. Quelle est la prévision de fin d'étape ?
3. Une exception doit-elle être déclarée ?

**Solution.** 1) La tolérance vaut 850 × 0,08 = 68 k€, d'où les bornes 850 − 68 = 782 k€ et 850 + 68 = **918 k€**. 2) La prévision additionne le réalisé et le restant estimé : 540 + 385 = **925 k€**. 3) 925 > 918 : oui, l'exception est déclarée avec 7 k€ au-delà du plafond. Vérification : l'écart total au budget vaut 925 − 850 = 75 k€, soit 8,8 % > 8 % ✓.

![Graphe — barre de tolérance de l'exercice 1 : zone verte jusqu'à 850 k€, zone orange jusqu'au plafond 918 k€, prévision rouge à 925 k€](img/prince2-exo1-graphe.svg)

**Sur le graphe.** La prévision 925 se lit 7 k€ à droite du plafond 918 (925 − 918 = 7 ✓) et 75 k€ à droite du budget 850 (925 − 850 = 75 ✓, soit 8,8 %). La zone orange mesure la tolérance : 752,6 − 705 = 47,6 px pour 68 k€, cohérent avec l'échelle de 0,7 px/k€.

## Exercice 2 — Tolérance de délai : le seuil se franchit sur la prévision

Une étape doit se terminer au jour J100, avec une tolérance de +14 jours. Au jalon de mi-étape (J50), l'avancement réalisé est de 44 % contre 50 % prévu, le retard sur le chemin critique est de 3 jours, et l'équipe projette un retard final de 18 jours.

1. Quelle est la date plafond de l'étape ?
2. L'exception est-elle déclenchée à J50 ?
3. De combien la prévision dépasse-t-elle le plafond ?

**Solution.** 1) Plafond = J100 + 14 = **J114**. 2) Oui : la prévision de fin vaut J100 + 18 = **J118**, et 118 > 114 — c'est la prévision qui compte, pas les 3 jours constatés. 3) 118 − 114 = **4 jours** au-delà du plafond. Vérification : le retard projeté (18 j) excède la tolérance (14 j) ✓ ; le retard constaté (3 j) n'aurait pas suffi à la déclencher, ce qui illustre pourquoi on escalade sur la tendance.

![Graphe — frise de l'exercice 2 : jalon mi-étape à J50, fin prévue J100, zone orange de tolérance jusqu'à J114, prévision rouge à J118](img/prince2-exo2-graphe.svg)

**Sur le graphe.** La zone orange s'étend de J100 à J114 (14 jours), et le point rouge J118 se situe 4 jours au-delà (118 − 114 = 4 ✓). Le jalon J50, où l'écart constaté ne vaut que 3 jours, est déjà à l'origine d'une prévision hors tolérance : l'alerte parte 64 jours avant le plafond, alors qu'il reste des options.

## Exercice 3 — Décision au comité (exercice pivot : décision)

Vous êtes Executive. Le rapport d'exception de l'étape 2 du projet d'usine arrive avec : CAPEX prévisionnel 3,72 M€, gains révisés 610 k€ par an, seuil d'investissement payback ≤ 6,5 ans, objectif de capacité 48 300 unités par an (+15 % sur une base de 42 000). Trois options sont sur la table : **A** — re-planifier (étape 3 resserrée à 1,00 M€, CAPEX maintenu à 3,72 M€) ; **B** — retirer la deuxième cellule robotisée (−0,45 M€ de CAPEX, −90 k€ de gains) ; **C** — arrêter le projet à la porte d'étape (1,10 M€ déjà engagés, irrécupérables).

1. Calculez le payback des options A et B.
2. Laquelle tient à la fois le business case et l'objectif de capacité ?
3. Pourquoi l'option B, malgré un payback conforme, peut-elle être rejetée ?

**Solution.** 1) A : 3,72 ÷ 0,610 = **6,10 ans**. B : CAPEX 3,72 − 0,45 = 3,27 M€ et gains 610 − 90 = 520 k€ par an, d'où 3,27 ÷ 0,520 = **6,29 ans**. 2) **A** : payback 6,10 < 6,50 ✓ et capacité 48 300 unités par an = +15 % ✓. B tient le payback mais ne livre que 3,27 M€ d'investissement pour 520 k€ de gains, soit une capacité de 42 000 × 1,10 = 46 200 unités (+10 % seulement) ✗. C détruit 1,10 M€ d'engagements sans aucun gain. 3) B est rejetable parce que **la tolérance n'est pas le seul critère de décision** : un payback conforme ne compense pas un objectif stratégique manqué. La gouvernance PRINCE2 décide sur le business case complet — coûts, gains, objectifs produits — pas sur un seul indicateur.

![Dessin — les trois options en vis-à-vis, avec l'échelle de payback : A à 6,10 ans et B à 6,29 ans sous le seuil rouge de 6,5 ans, décision du comité portant sur l'option A](img/prince2-exo3-decision.svg)

**Sur le graphe.** Sur l'axe du payback, A (6,10) et B (6,29) passent tous deux sous le seuil rouge de 6,5 ans, et B paraît même « moins cher » (3,27 M€). La lecture complète renverse ce verdict : la capacité de B, 46 200 unités par an, rate la cible de 48 300 − 46 200 = 2 100 unités, soit l'objectif +15 % réduit à +10 %. La décision se porte donc sur l'option A, la seule qui tienne la tolérance **et** le business case.

# Ce qu'il faut retenir

- Un projet PRINCE2 n'existe que tant que son business case tient, et il est recalculé à chaque porte.

  - $\boldsymbol{\text{payback} = \dfrac{\text{CAPEX}}{\text{gains annuels}}}$
- Chaque niveau de gouvernance reçoit une tolérance chiffrée et gère dedans, sans demander la permission.

  - $\boldsymbol{\text{plafond} = \text{budget} \times (1 + t)}$
- L'exception se déclenche quand la prévision sort de la tolérance, pas quand le constat la franchit.

  - $\boldsymbol{\text{prévision} = \text{AC} + \text{coût restant estimé}}$
- Les tolérances se découpent en cascade : la somme des tolérances d'étape tient dans la tolérance projet.

  - $\boldsymbol{\text{plafond projet} = 3{,}50 \times 1{,}10 = 3{,}85 \text{ M€}}$
- Le comité décide aux portes et sur exceptions, jamais entre les deux : l'ordre du jour vient des chiffres.

  - $\boldsymbol{\text{options} = \{\text{dérogation} ; \text{réduire} ; \text{arrêter}\}}$
- PRINCE2 brille sur les projets à engagement lourd et étape par étape (CAPEX, infrastructures) ; il pèse lourd sur les projets exploratoires, où un cadre agile ou hybride est plus adapté.

  - $\boldsymbol{7 \text{ principes} \times 7 \text{ thèmes} \times 7 \text{ processus}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir qui décide quoi | Direction → comité (Executive, utilisateur, fournisseur) → chef de projet → lots | Ce que la méthode représente |
| Découper le projet en points de décision | Étapes de management et portes (continuer / modifier / arrêter) | La gestion par étapes |
| Vérifier que le projet vaut encore le coup | Payback = CAPEX ÷ gains annuels, comparé au seuil | Le business case tenu à jour |
| Fixer le seuil d'alerte d'une étape | Plafond = budget × (1 + t), ex. 1 400 × 1,05 = 1 470 k€ | Les tolérances |
| Savoir quand escalader | Prévision = AC + coût restant, comparée au plafond | Les tolérances |
| Réagir à une exception | Rapport d'exception + options : dérogation, réduire, arrêter | Le comité de pilotage |
| Éviter l'empilement de tolérances | Somme des tolérances d'étape ≤ tolérance projet | Pièges classiques |
| Décider au comité | Business case complet (payback, capacité, objectifs), pas un seul chiffre | Exercice 3 |

# Ressources et liens

- [Rechercher : PRINCE2 principes thèmes processus](https://www.youtube.com/results?search_query=PRINCE2+principes+th%C3%A8mes+processus)
- [Rechercher : PRINCE2 gestion par exception et tolérances](https://www.youtube.com/results?search_query=PRINCE2+gestion+par+exception+tol%C3%A9rances)
- [Rechercher : PRINCE2 comité de pilotage et rôles du project board](https://www.youtube.com/results?search_query=PRINCE2+project+board+r%C3%B4les+comit%C3%A9+de+pilotage)
- [Rechercher : PRINCE2 business case justification continue](https://www.youtube.com/results?search_query=PRINCE2+business+case+justification+continue)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
