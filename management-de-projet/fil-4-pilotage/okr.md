---
titre: OKR : relier les projets à la stratégie
niveau: avance
tags: [transversal, okr, strategie]
ordre: 6
resume: Le dernier maillon du fil 4 : les OKR traduisent la stratégie en 3 objectifs et 6 résultats chiffrés, les 6 projets du portefeuille s'engagent sur les KR par des contributions chiffrées, et le scoring trimestriel (0,0 → 1,0) arbitre gel, réallocation et arrêt. La boucle stratégie → portefeuille → projets → chiffres → stratégie est fermée.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Référentiel : Measure What Matters (J. Doerr) + Standard for Portfolio Management (PMI)** · **Vient de** : [Approches hybrides](hybrides.md), [Portefeuille de projets](portefeuille.md) · **Sert à** : dernier maillon du fil — la boucle est fermée : la stratégie redémarre le [portefeuille](portefeuille.md), qui relance les projets

# Ce que la méthode représente

## Le problème : des projets bons pris isolément, une stratégie qui n'avance pas

L'arbitrage du [portefeuille](portefeuille.md) a tout chiffré : scores pondérés, seuil d'entrée, capacité en jours-homme, kills décidés sur les flux futurs. Mais le score mesure la valeur d'un dossier pris isolément ; il ne garantit pas que l'ensemble des projets pousse la stratégie de l'année. Le groupe industriel du fil le constate au cadrage annuel : il veut porter la part des pièces détachées dans son chiffre d'affaires de 22 % à 30 % en douze mois. La question posée au comité est simple et personne ne sait y répondre : *de combien chacun de nos projets fait-il bouger ce chiffre ?* Les projets sont bons, les CPI sont sains, et le 30 % n'est porté par personne.

Les OKR (*Objectives and Key Results*) répondent à cette question. Un OKR, c'est un **objectif qualitatif** — une phrase, datée, sans chiffre — suivi de **trois à quatre résultats chiffrés** (les KR, *key results*) qui disent objectivement qu'on y est. Les projets ne sont pas des OKR : ce sont les **moyens** qui font bouger les KR. La méthode vient d'Andy Grove chez Intel et a été popularisée par John Doerr ; dans un référentiel de management de projet, c'est la pratique de gouvernance qui relie le [portefeuille](portefeuille.md) à la stratégie.

```mermaid
flowchart TB
    S["Stratégie<br/>pièces détachées<br/>22 → 30 % du CA"] --> A["OKR annuels<br/>3 objectifs, 6 KR"]
    A --> T["OKR trimestriels<br/>cibles T1 → T4"]
    T --> P["Projets du portefeuille<br/>6 projets, contributions chiffrées"]
    P --> E["Exécution<br/>jalons, EVM, sprints"]
    E --> SC["Scoring<br/>0,0 → 1,0 par KR"]
    SC --> R["Revue et arbitrage<br/>gel, réallocation, arrêt"]
    R -->|"la stratégie<br/>redémarre le cycle"| S
    R -->|"réallocation<br/>de capacité"| P
```

::: facile
Chaque projet est bon tout seul.
Pourtant, l'entreprise avance peu vers son but.
Un **objectif** dit où aller.
Des **résultats clés** chiffrés disent si on y arrive.
:::

## La cascade : l'année fixe le cap, le trimestre fixe la cible, le projet porte le résultat

Le dessin 1 montre la cascade complète du groupe. En haut, la stratégie. Au milieu, les trois OKR annuels : O1 « devenir la référence export » (engagement), O2 « rendre l'activité rentable et fiable » (engagement), O3 « faire du catalogue numérique l'outil de vente n° 1 » (aspiration). Chaque OKR porte deux KR chiffrés, cascadés en cibles trimestrielles — le KR1.1 (part du CA) passe par 24 %, 26 %, 28 % puis 30 %. En bas, les six projets du portefeuille : les cinq hérités de l'arbitrage du fil (A conditionnement, B soudure, C traçabilité, D stockage, E palettisation — 2 360 j-h) et G — produit export, 760 j-h — que l'alignement OKR fait sortir du pipeline : sa contribution de +8 points sur le KR1.1 décide le comité à l'admettre, avec démarrage différé jusqu'à ce qu'un gel libère la capacité. La capacité de l'année est portée à 7 chefs × 400 j = 2 800 j-h ; la vérification se fera au moment du démarrage de G.

![Dessin 1 : cascade stratégique du groupe — stratégie (22 % du CA), 3 OKR annuels avec leurs KR, cibles trimestrielles du KR1.1 (24, 26, 28, 30 %), et les 6 projets avec leurs contributions (G +8,0 pts sur O1 ; A +5,0 et +6 ; C +2,0 et +40 ; B +4 ; D +2 ; E aucun OKR, candidat à l'arrêt)](img/okr-cascade.svg)

Ce que cela représente : chaque flèche descendante porte un chiffre. La stratégie n'est plus une diapositive : elle descend en cibles trimestrielles, et chaque projet s'engage sur les cibles qu'il porte. Le projet E, en bas à droite, ne reçoit aucune flèche de contribution : ce silence est le premier signal du chapitre.

> **À retenir** : l'OKR relie la stratégie aux projets par des contributions chiffrées — un objectif qualitatif, trois à quatre résultats chiffrés, et chaque projet qui engage des points sur les résultats qu'il porte.

::: facile
La stratégie donne des objectifs pour l'année.
Chaque trimestre a des cibles chiffrées.
Chaque projet aide à atteindre une cible.
:::

## Ce que les OKR ne savent pas faire

Un OKR ne pilote pas l'exécution : le planning, les jalons et l'[EVM](evm.md) restent les outils du « comment », l'OKR dit seulement le « pourquoi chiffré ». Il n'est pas non plus un instrument de notation individuelle : dès qu'un KR sert de bonus, il cesse d'être un instrument de vérité (piège n° 1). Enfin, l'aspiration se rate sans drame — c'est même son rôle — à condition de l'avoir déclarée comme telle ; et sans métriques fiables comme celles que l'EVM et le portefeuille ont installées dans ce fil, l'OKR se réduit à de la littérature annuelle.

::: facile
Les objectifs disent quoi atteindre.
Le planning dit comment faire.
Il faut les 2.
:::

# Les règles et les indicateurs

## Règle 1 — Un OKR n'est ni un KPI ni un projet

Cette règle prévient l'échec le plus banal du déploiement : tout devenir « OKR ». Les trois objets se distinguent par leur rôle. L'**OKR** veut faire sauter une métrique d'un niveau à un autre : faire passer la part des pièces détachées de 22 % à 30 % du CA en un an est un KR, car il y a une rupture datée. Le **KPI** est une métrique de santé qu'on surveille pour vérifier que rien ne se dégrade : la disponibilité de la soudure à 96,2 % se maintient, elle ne doit pas « passer à 120 % ». Le **projet** est le moyen : budget, chef, jalons, charge — et il s'arrête, là où l'OKR continue d'année en année. La distinction se teste en une question : *y a-t-il une rupture chiffrée, datée, qu'un échec rendrait visible ?* Si oui, c'est un KR ; si la réponse est « surtout ne pas baisser », c'est un KPI ; si c'est « un budget et une fin », c'est un projet.

Ce que cela représente : le dessin 2 met les trois objets côte à côte avec leurs attributs et un exemple du fil. Le projet G contribue aux KR de l'OKR (des points de part de CA, des points de numérisation) ; le KPI surveille le même terrain sans objectif de rupture. Un projet qui ne contribue à aucun KR — le projet E du dessin 3 — est un candidat à l'arrêt.

![Dessin 2 : trois colonnes — l'OKR (objectif qualitatif + 3 à 4 KR chiffrés, cadence trimestrielle), le KPI (métrique de santé à maintenir, sans rupture), le projet (le moyen, durée finie, rattaché aux KR) ; bandeau : un projet sans KR est un candidat à l'arrêt](img/okr-kpi-projet.svg)

## Règle 2 — La cascade se chiffre : chaque KR est porté par des projets, avec une couverture

Cette règle prévient la cascade déclarative, celle où « tout le monde contribue à tout ». Au cadrage, chaque projet s'engage sur les KR qu'il porte, **dans l'unité du KR** : des points de part de CA pour le KR1.1, des points de taux de service pour le KR2.2, des points de numérisation pour le KR3.1. Le KR1.1 doit gagner 8 points (22 % → 30 %). Trois projets le portent : G s'engage à +8,0 points, A à +5,0, C à +2,0. La **couverture** du résultat compare la somme des engagements au besoin :

$$\text{Couverture} = \frac{\sum_i c_i}{\text{besoin du KR}} = \frac{8 + 5 + 2}{8} = 1{,}88$$

Une couverture de 1,88 dépasse largement le besoin : c'est voulu. Tous les projets ne tiendront pas leur promesse — le rendement historique des engagements du groupe est de 65 % — et le contrôle se fait sur l'espérance : à 65 % de rendement, 15 points engagés rendent $15 \times 0{,}65 = 9{,}75$ points, soit plus que les 8 attendus. ✓ En dessous d'une couverture de 1,3, le KR repose sur trop peu d'épaules ; au-dessus de 2,0, les moyens sont probablement doublonnés.

Ce que cela représente : le dessin 3 est le tableau de contribution du comité — six projets en lignes, trois OKR en colonnes, les engagements en cellules, et les couvertures en dernière ligne : 1,88 pour O1, 1,00 pour O2 (6+4+2 = 12 points de service pour un besoin de 12), 1,18 pour O3 (40+18 points de numérisation pour un besoin de 49). La ligne d'E est rouge : trois tirets, zéro engagement.

![Dessin 3 : tableau de contribution — G engage 8,0 pts sur O1 et 18 sur O3 ; A 5,0 et 6 ; C 2,0 et 40 ; B 4 sur O2 ; D 2 sur O2 ; E rien du tout (ligne orange, candidat à l'arrêt) ; couvertures 1,88, 1,00 et 1,18](img/okr-contribution.svg)

## Règle 3 — Un projet qui ne porte aucun KR est un candidat à l'arrêt

Cette règle prévient le projet éternel : bon au scoring du portefeuille, jamais en retard, et pourtant sans effet sur la stratégie de l'année. Le projet E — robotisation de la palettisation, 480 j-h — améliore le coût de palettisation de 1,8 à 1,4 €/palette, une belle performance qui ne fait bouger **aucun** KR des trois OKR. Le PMO le classe donc candidat à l'arrêt, exactement selon la logique d'arbitrage du [portefeuille](portefeuille.md) : le coût passé ne décide pas, seuls les flux futurs comptent. Trois issues existent, et l'arrêt sec n'est que l'une d'elles (dessin 4) : **geler** le projet et réallouer sa capacité aux porteurs d'un KR en retard (choix du fil : les 480 j-h de E partent vers C et G, les porteurs de O3) ; **arrêter** (kill) et rendre la capacité au vivier si aucun KR n'a besoin de capacité ; **continuer** seulement si la métrique de santé concernée devient un KR au prochain cadrage.

Ce que cela représente : le dessin 4 est l'arbre de décision du PMO devant un projet à contribution nulle. Dans les trois branches, la métrique de santé reste surveillée : on ne perd pas l'information, on change l'engagement. L'alignement OKR est ainsi le prolongement naturel de la notation du portefeuille — le score mesurait la valeur, l'OKR mesure l'alignement sur la stratégie de l'année ; un dossier peut avoir l'un sans l'autre, comme E ou G l'ont montré.

![Dessin 4 : arbre de décision — E (480 j-h, contribution nulle) passe par la question « contribue à au moins un KR ? » ; non ouvre trois issues : geler avec réallocation vers C et G (choix retenu), arrêter vers le vivier, ou continuer si la métrique de santé devient un KR](img/okr-alignement.svg)

## Règle 4 — Deux régimes d'objectif : engagement ou aspiration, et le sandbagging se détecte

Cette règle prévient les deux excès symétriques du déploiement : des objectifs tous héroïques que personne n'atteint, ou des objectifs tous faciles que tout le monde atteint. Un **engagement** (ici O1 et O2) doit être tenu : un score de 0,9 à 1,0 est la zone attendue, et 0,7 est déjà un signal faible. Une **aspiration** (ici O3) vise plus loin que le raisonnable : 0,7 est un excellent score, et l'échec partiel n'est pas un drame. Le danger des aspirations est le **sandbagging** : fixer des objectifs si faciles qu'on les réussit toujours, pour briller ou se protéger. La détection est chiffrée : si le taux de réussite moyen des OKR dépasse 0,90 pendant deux trimestres consécutifs, les cibles sont trop basses (dessin 5) — au cadrage suivant, on durcit.

Ce que cela représente : le dessin 5 montre les deux jauges — la zone verte de l'engagement en haut de l'échelle (0,9 → 1,0), celle de l'aspiration autour de 0,7 avec, au-dessus de 0,90, la zone orange du soupçon. À droite, la règle de détection appliquée à une paire de trimestres à 0,94 et 0,95 : deux trimestres consécutifs au-dessus du seuil, alerte.

![Dessin 5 : deux jauges (engagement : zone attendue 0,9 → 1,0 ; aspiration : 0,7 réussi très bien, au-dessus de 0,90 trop facile) et la règle de détection : taux moyen supérieur à 0,90 pendant 2 trimestres consécutifs → cibles trop basses](img/okr-engagement-aspiration.svg)

## Règle 5 — La roue du trimestre : revue hebdomadaire et scoring mensuel

Cette règle prévient l'OKR de janvier relu en décembre. Le trimestre tourne en quatre temps (dessin 6) : le **cadrage** fixe les cibles des KR au jour 1 ; la **revue hebdomadaire** (30 minutes chaque lundi) pose quatre questions — où en est chaque KR, qu'est-ce qui bloque, de quoi a-t-on besoin, faut-il ajuster une cible ; le **scoring mensuel** note chaque KR de 0,0 à 1,0 ; la **rétro du trimestre** demande si le trimestre a servi la stratégie, pas seulement s'il a été bien exécuté. Le score d'un KR se lit sur sa cible :

$$s_{\text{KR}} = \min\left(1{,}0\ ;\ \max\left(0\ ;\ \frac{v - v_0}{v_{\text{cible}} - v_0}\right)\right)$$

où $v_0$ est la valeur de départ et $v_{\text{cible}}$ la cible de l'année ; pour un KR « à la baisse » comme un délai, on inverse le sens :

$$s_{\text{KR}} = \min\left(1{,}0\ ;\ \frac{v_0 - v}{v_0 - v_{\text{cible}}}\right)$$

Le score d'un OKR est la moyenne pondérée de ses KR, avec des poids fixés au cadrage :

$$s_{\text{OKR}} = \sum_i w_i \times s_{\text{KR}_i}, \qquad \sum_i w_i = 1$$

Vérification sur le KR1.1 au mois 6 : réalisé 26,2 %, donc $s = (26{,}2 - 22)/(30 - 22) = 4{,}2/8 = 0{,}525$. Sur le KR1.2 (délai export, 21 → 10 jours), réalisé 16 jours : $s = (21 - 16)/(21 - 10) = 5/11 = 0{,}455$. Avec les poids du cadrage (0,6 et 0,4), le score de O1 à mi-parcours vaut $0{,}6 \times 0{,}525 + 0{,}4 \times 0{,}455 = 0{,}497$, presque exactement la cible linéaire de 0,50. ✓

Ce que cela représente : la roue du dessin 6 est le rythme qui tient la cascade vivante. Le score se lit, il ne se discute pas : la discussion de la revue porte sur les blocages et les besoins, jamais sur la note.

![Dessin 6 : roue du trimestre en quatre segments — cadrage (jour 1), revue hebdomadaire (chaque lundi, 30 min, 4 questions), scoring mensuel (0,0 → 1,0 par KR, moyenne pondérée), rétro du trimestre (a-t-il servi la stratégie ?) ; panneau des 4 questions de la revue](img/okr-roue-scoring.svg)

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| OKR | Objectif qualitatif + 3 à 4 résultats chiffrés, trimestriel | O1 « la référence export » + KR1.1, KR1.2 |
| KR (key result) | Résultat chiffré, borné, daté, avec valeur de départ | KR1.1 : part du CA 22 % → 30 % |
| KPI | Métrique de santé surveillée, sans cible de rupture | Disponibilité soudure : 96,2 % |
| Contribution $c_i$ | Engagement d'un projet sur un KR, dans l'unité du KR | G : +8,0 points de part de CA |
| Couverture | $\sum_i c_i$ ÷ besoin du KR ; saine entre 1,3 et 2,0 | (8+5+2)/8 = 1,88 |
| Engagement | OKR qu'on doit tenir ; score attendu 0,9 → 1,0 | O1, O2 |
| Aspiration | OKR volontairement hors d'atteinte ; 0,7 est bien | O3 |
| Sandbagging | Objectifs faciles ; détecté si taux moyen > 0,90 sur 2 trimestres | T1 0,94 puis T2 0,95 |
| Score de KR | Taux d'atteinte de la cible, plafonné à 1,0 | KR1.1 au T2 : 0,525 |
| Score d'OKR | Moyenne pondérée des scores de ses KR | O1 au T2 : 0,50 |
| Indice de contribution | Somme des parts de besoin couvertes par un projet | G : 136,7 points |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    EV["EVM<br/>preuves chiffrées<br/>d'un projet"] --> O["OKR<br/>objectifs stratégiques<br/>+ résultats chiffrés"]
    P["Portefeuille<br/>choisir, arrêter,<br/>capacité"] --> O
    H["Approches hybrides<br/>rythme d'exécution"] --> O
    O --> V["Vivier du portefeuille<br/>projet non aligné<br/>candidat à l'arrêt"]
    O --> B["Boucle fermée<br/>la stratégie redémarre<br/>le portefeuille"]
```

Les OKR sont l'extension du [portefeuille](portefeuille.md) et des [approches hybrides](hybrides.md). Le portefeuille savait choisir, arrêter et agréger : l'OKR lui donne la boussole qui manquait, en chiffrant la stratégie de l'année en objectifs et résultats. L'hybride fournit le rythme : les revues hebdomadaires et les scorings mensuels s'insèrent dans les mêmes cadences que les sprint reviews et les comités de pilotage, et les contributions s'engagent au cadrage comme un contenu de release map. L'[EVM](evm.md), enfin, fournit les preuves : un KR avance si les projets qui le portent acquièrent de la valeur, et le CPI d'un projet porteur est le premier indicateur d'un KR qui dérape.

C'est ici que la boucle du fil 4 se ferme. Le fil avait commencé par mesurer l'avancement d'un projet ; il se termine par mesurer l'alignement de tous les projets sur la stratégie. La boucle tourne : la stratégie fixe les OKR, les OKR orientent l'arbitrage du [portefeuille](portefeuille.md), le portefeuille finance les projets, l'exécution produit des chiffres, le scoring les remonte, et la revue renvoie au vivier les projets sans alignement — prêts pour le prochain cadrage, où la stratégie redémarre le cycle. Décider avec des chiffres, de la feuille de route au budget, de l'EVM au trimestre : le fil est complet.

# Exemple travaillé

**Le cas** : le groupe industriel du fil cadre son année OKR — porter les pièces détachées de 22 % à 30 % du CA en douze mois — et aligne ses six projets dessus. Capacité : 7 chefs × 400 j = 2 800 j-h. Les cinq projets en cours pèsent 2 360 j-h ; G (760 j-h, en tête du pipeline depuis le dernier arbitrage) attend qu'un gel libère la capacité.

**Étape 1 — Poser les OKR de l'année.** Trois objectifs, deux KR chacun, poids fixés au cadrage :

| OKR | Régime | KR | Départ → cible | Poids |
|---|---|---|---|---|
| O1 · La référence export | engagement | KR1.1 part du CA | 22 % → 30 % | 0,6 |
| O1 | engagement | KR1.2 délai export médian | 21 j → 10 j | 0,4 |
| O2 · Rentable et fiable | engagement | KR2.1 marge brute | 24 % → 28 % | 0,5 |
| O2 | engagement | KR2.2 taux de service | 81 % → 93 % | 0,5 |
| O3 · Catalogue numérique | aspiration | KR3.1 catalogue numérisé | 41 % → 90 % | 0,6 |
| O3 | aspiration | KR3.2 devis générés en ligne | 12 % → 35 % | 0,4 |

**Étape 2 — Cascader et couvrir.** Chaque KR reçoit des cibles trimestrielles (KR1.1 : 24, 26, 28, 30 % ; KR2.2 : 84, 87, 90, 93 % ; KR3.1 : 53, 65, 78, 90 %) et un tableau de couverture (dessin 3) : 1,88 pour O1, 1,00 pour O2, 1,18 pour O3. Deux couvertures passent sous le plancher de 1,3 : O2 (1,00, aucune marge : à 65 % de rendement, 12 points engagés n'en rendent que 7,8) et O3 (1,18), que le PMO note risque n° 1 de l'année parce que son besoin est le plus gros. ✓ (contrôle : à 65 % de rendement, les 58 points de numérisation engagés rendent $58 \times 0{,}65 = 37{,}7$ points pour un besoin de 49 — c'est le signe d'une aspiration, pas d'un engagement.)

**Étape 3 — Scorer le premier trimestre.** Au T1, les réalisations donnent KR1.1 à 23,5 % ($s = 0{,}19$), KR1.2 à 19 j ($s = 0{,}18$), KR2.1 à 24,6 % ($s = 0{,}15$), KR2.2 à 82,5 % ($s = 0{,}13$), KR3.1 à 49 % ($s = 0{,}16$), KR3.2 à 15 % ($s = 0{,}13$). Les scores d'OKR valent 0,19, 0,14 et 0,15 : un démarrage lent mais normal, les projets montent en charge.

**Étape 4 — La revue de mi-parcours.** Au T2, le scoring mensuel du mois 6 donne O1 à 0,50 (dans la cible), O2 à 0,43 (légèrement bas) et O3 à 0,35 — nettement sous la cible de 0,50 (dessin 7). La décision s'applique : E (480 j-h, zéro KR) est gelé, ses 480 j-h partent aux porteurs de O3 (280 j-h vers C, 200 vers G) ; G démarre aussitôt. Vérification de capacité : $2\,360 - 480 + 760 = 2\,640 \le 2\,800$ j-h. ✓

![Dessin 7 : revue de mi-parcours — barres des scores O1 0,50, O2 0,43, O3 0,35 contre la cible 0,50 ; décision : E gelé, 480 j-h réaffectés aux porteurs de O3, métrique de santé conservée](img/okr-mi-parcours.svg)

**Étape 5 — Le bilan de l'année.** La réallocation accélère O3 : le KR3.1 gagne 14 points de numérisation au T3 (contre 9 au T2) et finit à 84 %. Les scores finaux : O1 à 0,98 (KR1.1 atteint à 30,1 %, score plafonné à 1,00), O2 à 0,89, O3 à 0,89. Le programme Python rejoue l'année :

```python run
# Scoring trimestriel des 3 OKR et classement des 6 projets par contribution

okrs = {
    "O1 (engagement)": {
        "KR1.1": {"v0": 22.0, "cible": 30.0, "poids": 0.6,
                  "realise": [23.5, 26.2, 28.4, 30.1]},
        "KR1.2": {"v0": 21.0, "cible": 10.0, "sens": -1, "poids": 0.4,
                  "realise": [19.0, 16.0, 12.5, 10.5]},
    },
    "O2 (engagement)": {
        "KR2.1": {"v0": 24.0, "cible": 28.0, "poids": 0.5,
                  "realise": [24.6, 25.6, 26.8, 27.4]},
        "KR2.2": {"v0": 81.0, "cible": 93.0, "poids": 0.5,
                  "realise": [82.5, 86.5, 89.4, 92.2]},
    },
    "O3 (aspiration)": {
        "KR3.1": {"v0": 41.0, "cible": 90.0, "poids": 0.6,
                  "realise": [49.0, 58.0, 72.0, 84.0]},
        "KR3.2": {"v0": 12.0, "cible": 35.0, "poids": 0.4,
                  "realise": [15.0, 20.0, 27.0, 33.0]},
    },
}

def score_kr(kr, valeur):
    v0, cible = kr["v0"], kr["cible"]
    if kr.get("sens", 1) == -1:      # KR « à la baisse » : un délai, par ex.
        s = (v0 - valeur) / (v0 - cible)
    else:
        s = (valeur - v0) / (cible - v0)
    return max(0.0, min(1.0, s))

print("Scoring trimestriel (0,0 -> 1,0 par OKR) :")
for nom, krs in okrs.items():
    scores = [0.0, 0.0, 0.0, 0.0]
    for kr in krs.values():
        for t, v in enumerate(kr["realise"]):
            scores[t] += kr["poids"] * score_kr(kr, v)
    print(f"  {nom} : " + "  ".join(f"T{t+1} {s:.2f}" for t, s in enumerate(scores)))

# Classement : part du besoin de chaque KR vedette couverte par le projet
besoins = {"KR1.1": 8.0, "KR2.2": 12.0, "KR3.1": 49.0}
projets = {
    "G — produit export":  {"KR1.1": 8.0, "KR3.1": 18.0},
    "A — conditionnement": {"KR1.1": 5.0, "KR2.2": 6.0},
    "C — traçabilité":     {"KR1.1": 2.0, "KR3.1": 40.0},
    "B — soudure":         {"KR2.2": 4.0},
    "D — stockage":        {"KR2.2": 2.0},
    "E — palettisation":   {},
}

classement = []
for nom, contribs in projets.items():
    indice = sum(c / besoins[kr] * 100 for kr, c in contribs.items())
    classement.append((indice, nom))
classement.sort(reverse=True)

print("\nClassement des projets par contribution (part du besoin couverte) :")
for indice, nom in classement:
    print(f"  {indice:6.1f}   {nom}")
```

Le programme affiche des scores trimestriels de 0,19/0,14/0,15 au T1 à 0,98/0,89/0,89 au T4, et le classement des contributions : G 136,7 ; A 112,5 ; C 106,6 ; B 33,3 ; D 16,7 ; E 0,0 — l'ordre qui a guidé la revue de mi-parcours. Le graphe des trois KR vedettes (dessin 8) rejoue l'année en score :

![Dessin 8 : scores trimestriels des trois KR vedettes contre la cible (diagonale 0,25 → 1,00) — KR1.1 bleu (0,19, 0,53, 0,80, 1,00 plafonné), KR2.2 orange (0,13, 0,46, 0,70, 0,93), KR3.1 violet (0,16, 0,35, 0,63, 0,88) ; ligne verticale au T2 : gel de E, 480 j-h vers C et G](img/okr-progression-krs.svg)

**Sur le graphe.** KR1.1 (bleu) croise la diagonale de cible dès le T2 (0,525 contre 0,50) et finit plafonné à 1,00 — le réalisé de 30,1 % donnerait 1,01, que la règle plafonne. KR3.1 (violet) reste sous la diagonale toute la première moitié (0,35 contre 0,50 au T2) : c'est ce retard qui a déclenché le gel de E. Après la ligne verticale, sa pente se raidit — +0,29 de score sur la seconde moitié contre +0,18 sur la première — et il finit à 0,88. Le contrôle : $(84 - 41)/49 = 0{,}878$, la valeur lue sur le graphe. ✓ Quant à la moyenne annuelle des trois OKR, $(0{,}98 + 0{,}89 + 0{,}89)/3 = 0{,}92$ : elle frôle le seuil de sandbagging de 0,90 — le comité durcit les cibles de l'année suivante.

# Pièges classiques

> **Piège classique** : rattacher les OKR au bonus individuel. Dès qu'un KR décide d'une prime, il cesse d'être un instrument de vérité. Contre-exemple chiffré : une équipe responsable du KR « satisfaction client » retire du sondage trimestriel les questions gênantes ; la note affichée bondit de 6,1 à 8,2 sur 10 pendant que le taux de réachat tombe de 34 % à 29 %. Détection : croiser systématiquement chaque KR avec une métrique de santé indépendante — quand les deux divergent, c'est la mesure qui triche.

> **Piège n°2** : trop d'OKR. Six objectifs à cinq KR chacun font trente KR à lire, scorer et discuter chaque mois : à deux minutes par KR, près de cinq heures de revue mensuelle, et des poids qui tombent sous 5 % — plus rien ne compte. Détection : si un KR pèse moins de 10 % de son OKR, ou si l'organisation dépasse trois OKR et douze KR, c'est un plan de charge déguisé en stratégie ; on découpe.

> **Piège n°3** : confondre métrique de santé et OKR. Contre-exemple chiffré : le projet E fait passer le coût de palettisation de 1,8 à 1,4 €/palette, soit −22 % — une vraie réussite opérationnelle qui ne fait bouger aucun des six KR de l'année. La métrique reste suivie au tableau de bord (c'est un KPI), mais le projet est gelé et sa capacité réallouée. Détection : pour chaque projet, exiger de nommer le KR qu'il fait bouger et de combien ; « ça améliore l'atelier » n'est pas une réponse.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Noter le troisième trimestre de l'OKR O2

Au T3, le pointage donne : KR2.1 (marge brute, 24 % → 28 %) réalisé à 26,8 % ; KR2.2 (taux de service, 81 % → 93 %) réalisé à 89,4 %. Les poids valent 0,5 chacun.

1. Calculez le score de chaque KR.
2. Calculez le score de O2 au T3.
3. Comparez-le à la cible linéaire du trimestre : vert, orange ou rouge ?

**Solution.**

1. Le KR2.1 a parcouru $26{,}8 - 24 = 2{,}8$ points sur les 4 attendus :

$$s_{2.1} = \frac{26{,}8 - 24}{28 - 24} = \frac{2{,}8}{4} = 0{,}70$$

Le KR2.2 a gagné $89{,}4 - 81 = 8{,}4$ points sur 12 :

$$s_{2.2} = \frac{89{,}4 - 81}{93 - 81} = \frac{8{,}4}{12} = 0{,}70$$

2. Les poids étant égaux :

$$s_{\text{O2}} = 0{,}5 \times 0{,}70 + 0{,}5 \times 0{,}70 = 0{,}70$$

3. La cible linéaire du T3 est 0,75 : le trimestre est orange — en dessous de la cible, sans être rouge. ✓

![Exercice 1 : barres du score de O2 par trimestre (0,14 ; 0,43 ; 0,70 ; 0,89) avec les cibles trimestrielles en losanges (0,25 ; 0,50 ; 0,75 ; 1,00) ; au T3, la barre 0,70 passe sous le losange 0,75 — trimestre orange](img/okr-ex1-graphe.svg)

**Sur le graphe.** Au T3, la barre (0,70) passe sous le losange de cible (0,75) : l'écart de 0,05 correspond exactement aux 0,6 points de marge manquants sur le KR2.1 (26,8 réalisé contre 27,0 pour être dans la cible) et aux 0,6 points de service manquants sur le KR2.2 (89,4 contre 90,0). Au T4, la barre (0,89) reste sous la cible 1,00 : l'engagement n'est pas tenu à 100 %, il finit à 0,89 — la zone attendue d'un engagement se situe à 0,9, donc le bilan reste acceptable mais non exemplaire.

## Exercice 2 — Détecter le sandbagging dans une autre division

Le PMO d'une division sœur relève les taux de réussite moyens des OKR sur six trimestres : 0,87 ; 0,91 ; 0,93 ; 0,89 ; 0,94 ; 0,95. La règle de détection : alerte si le taux dépasse 0,90 pendant deux trimestres consécutifs.

1. À quel trimestre la première alerte se déclenche-t-elle ?
2. La baisse à 0,89 au T4 éteint-elle l'alerte pour de bon ?
3. Que recommande le PMO au prochain cadrage ?

**Solution.**

1. T1 est à 0,87 (sous le seuil), T2 à 0,91 (premier trimestre au-dessus), T3 à 0,93 (deuxième consécutif) : **l'alerte se déclenche au T3**. ✓
2. Non : T4 retombe à 0,89, le compteur de trimestres consécutifs repart à zéro ; puis T5 (0,94) et T6 (0,95) reconstituent deux trimestres consécutifs au-dessus du seuil : **re-alerte au T6**.
3. Durcir les cibles au prochain cadrage — typiquement +15 à 20 % d'ambition sur les KR — et surveiller le taux du T1 suivant : s'il reste au-dessus de 0,90 malgré des cibles durcies, le problème n'est plus le sandbagging mais la mesure.

![Exercice 2 : six barres trimestrielles (0,87 ; 0,91 ; 0,93 ; 0,89 ; 0,94 ; 0,95) contre la pointillée du seuil 0,90 ; les paires consécutives T2-T3 et T5-T6 au-dessus du seuil sont encadrées — alerte au T3, re-alerte au T6](img/okr-ex2-graphe.svg)

**Sur le graphe.** Seules les barres des paires consécutives au-dessus de la pointillée (T2-T3 puis T5-T6) sont en orange : un trimestre isolé à 0,91 ne suffit pas, c'est l'enchaînement de deux trimestres qui fait la preuve. Le T4 à 0,89, sous le seuil, réinitialise la détection — ce que le graphe montre par le retour au gris entre les deux zones d'alerte.

## Exercice 3 — La revue de mi-parcours : que faire du projet E ? (exercice pivot : décision)

Fin du T2. Le KR3.1 (catalogue numérisé, 41 % → 90 %) est à 58 %, soit un score de 0,35 : O3 est nettement sous la cible de 0,50. Le projet E — palettisation, 480 j-h, 0 OKR — occupe encore sa capacité et améliore une métrique de santé (1,8 → 1,4 €/palette). Les porteurs de O3 sont C (300 j-h) et G (760 j-h). Les trajectoires chiffrées du KR3.1 au moment de la décision : sans réallocation, 66 % au T3 puis 76 % au T4 ; avec gel de E et réallocation des 480 j-h vers C et G, 72 % puis 84 %. Le vivier du portefeuille peut aussi recevoir la capacité.

1. Calculez l'indice de contribution des six projets (part du besoin couverte, en points, sur les KR vedettes : besoins de 8, 12 et 49).
2. Chiffrez le score final prévu du KR3.1 dans les deux trajectoires.
3. Décidez : continuer E, geler E avec réallocation, ou arrêter E vers le vivier ?

![Exercice 3 : la décision du comité — situation fin T2 (O3 à 0,35, E à 480 j-h et 0 KR) et trois options : continuer (O3 prévu 0,71), geler et réallouer vers C et G (O3 prévu 0,88, choix retenu), arrêter vers le vivier (O3 prévu 0,71, l'équipe se disperse)](img/okr-pivot-decision.svg)

**Solution.**

1. L'indice additionne, pour chaque KR vedette porté, la part du besoin couverte :

$$\text{Indice}_E = 0 \qquad \text{Indice}_G = \frac{8}{8} \times 100 + \frac{18}{49} \times 100 = 136{,}7$$

$$\text{Indice}_A = 112{,}5 \qquad \text{Indice}_C = 106{,}6 \qquad \text{Indice}_B = 33{,}3 \qquad \text{Indice}_D = 16{,}7$$

E ferme la marche avec 0 : c'est lui le dossier à l'ordre du jour. ✓

2. Sans réallocation, le KR3.1 finirait à 76 % :

$$s_{\text{sans}} = \frac{76 - 41}{90 - 41} = \frac{35}{49} = 0{,}71 \qquad s_{\text{avec}} = \frac{84 - 41}{90 - 41} = \frac{43}{49} = 0{,}88$$

Le gain de décision vaut $0{,}88 - 0{,}71 = 0{,}17$ de score sur l'aspiration — pour 480 j-h déplacés, pas ajoutés.

3. **Décision : geler E et réallouer les 480 j-h aux porteurs de O3 (280 à C, 200 à G).** Trois arguments. D'abord le chiffre : l'option B est la seule qui fasse monter O3 (0,88 contre 0,71 pour A et C), car une capacité envoyée au vivier ne sert pas les KR de l'année en cours. Ensuite le risque : E n'est pas tué, l'équipe formée reste constituée et le projet est repréable au prochain cadrage si la métrique de santé devient un KR — on garde l'option, on change l'affectation. Enfin la discipline : la métrique de santé (1,4 €/palette) reste suivie au tableau de bord dans les trois scénarios, donc aucun suivi n'est perdu. L'option C resterait préférable si aucun KR n'avait besoin de capacité ; ce n'est pas le cas ici, O3 étant le KR le plus juste de l'année. ✓

![Exercice 3 : deux trajectoires prévues du KR3.1 à partir de 58 % au T2 — sans réallocation (gris : 66 % puis 76 %, score final 0,71) et avec gel et réallocation (vert : 72 % puis 84 %, score final 0,88) contre la cible de 90 %](img/okr-ex3-graphe.svg)

**Sur le graphe.** Les deux trajectoires partent du même point (58 % au T2) et divergent dès le T3 : l'écart de 6 points de numérisation (72 contre 66) vient des 280 j-h reçus par C, et il se creuse au T4 (84 contre 76) avec les 200 j-h de G. Les scores finaux lus sur le graphe, 0,71 et 0,88, retrouvent exactement les quotients calculés : $(76-41)/49 = 0{,}71$ et $(84-41)/49 = 0{,}88$. La distance entre les deux extrémités — 0,17 de score — est le prix d'une décision, ici payé par un déplacement de capacité et non par un budget supplémentaire.

# Ce qu'il faut retenir

- Un OKR est un objectif qualitatif suivi de trois à quatre résultats chiffrés ; les projets sont les moyens, les KPI sont les métriques de santé.

  - $\boldsymbol{\text{OKR} = \text{objectif qualitatif} + 3\text{ à }4\ \text{KR chiffrés}}$

- Le score d'un KR se lit sur sa cible, plafonné à 1,0 (sens inversé pour un KR à la baisse comme un délai).

  - $\boldsymbol{s_{\text{KR}} = \min\left(1{,}0\ ;\ \dfrac{v - v_0}{v_{\text{cible}} - v_0}\right)}$

- Le score d'un OKR est la moyenne pondérée de ses KR, poids fixés au cadrage.

  - $\boldsymbol{s_{\text{OKR}} = \sum_i w_i \times s_{\text{KR}_i}}$

- La couverture dit si un KR est porté : saine entre 1,3 et 2,0, ici (8+5+2)/8.

  - $\boldsymbol{\text{Couverture} = \dfrac{\sum_i c_i}{\text{besoin du KR}}}$

- Deux régimes d'objectif : l'engagement se tient (0,9 → 1,0), l'aspiration réussit à 0,7.

  - $\boldsymbol{\text{engagement : } 0{,}9\text{ → }1{,}0 \quad \text{aspiration : } 0{,}7\ \text{est bien}}$

- Le sandbagging se détecte par le taux de réussite moyen.

  - $\boldsymbol{\text{taux moyen} > 0{,}90\ \text{pendant 2 trimestres consécutifs} \Rightarrow \text{cibles trop basses}}$

- Un projet qui ne contribue à aucun KR est un candidat à l'arrêt : gel avec réallocation, kill vers le vivier, ou continuation seulement si la métrique devient un KR.

  - $\boldsymbol{\text{indice de contribution} = \sum_{\text{KR}} \dfrac{c_i}{\text{besoin}} \times 100 = 0 \Rightarrow \text{décision}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Distinguer OKR, KPI et projet | Question de la rupture chiffrée et datée | Règle 1 |
| Chiffrer la cascade | Contributions par projet, dans l'unité du KR | Règle 2 |
| Vérifier qu'un KR est porté | Couverture $\sum_i c_i$ ÷ besoin, saine entre 1,3 et 2,0 | Règle 2 |
| Traiter un projet sans OKR | Gel, kill ou re-scopage ; coût passé ne décide pas | Règle 3 |
| Choisir le régime d'un objectif | Engagement (0,9 → 1,0) ou aspiration (0,7 bien) | Règle 4 |
| Repérer des objectifs trop faciles | Taux moyen > 0,90 sur 2 trimestres consécutifs | Règle 4 |
| Cadencer le pilotage | Cadrage, revue hebdo, scoring mensuel, rétro | Règle 5 |
| Noter un trimestre | $s_{\text{KR}}$ plafonné à 1,0, puis moyenne pondérée | Règle 5 |
| Décider en revue de mi-parcours | Scores vs cible 0,50, gel et réallocation | Exemple travaillé |
| Classer les projets par alignement | Indice de contribution (G 136,7 … E 0,0) | Exercice 3 |

# Ressources et liens

- [Les OKR expliqués : objectifs et résultats clés](https://www.youtube.com/results?search_query=okr+objectifs+et+r%C3%A9sultats+cl%C3%A9s+expliqu%C3%A9)
- [OKR vs KPI : la différence expliquée](https://www.youtube.com/results?search_query=okr+vs+kpi+diff%C3%A9rence)
- [Cadrage trimestriel et scoring des OKR](https://www.youtube.com/results?search_query=okr+scoring+revue+trimestrielle+cadrage)
- [Fixer des objectifs ambitieux et éviter le sandbagging](https://www.youtube.com/results?search_query=objectifs+ambitieux+okr+google+measure+what+matters)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
