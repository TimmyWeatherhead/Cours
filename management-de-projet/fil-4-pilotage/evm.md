---
titre: EVM — valeur acquise : piloter coût et délai avec des chiffres
niveau: intermediaire
tags: [industrie, evm, pilotage]
ordre: 1
resume: La valeur acquise compare ce qui était prévu, ce qui est réellement acquis et ce qui a coûté, sur une même courbe en S. Elle transforme l'avancement du projet en indicateurs chiffrés (CPI, SPI) et en prévisions d'arrivée (EAC, ETC) pour décider tôt.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Référentiel : PMBOK (PMI), contrôle des coûts** · **Vient de** : [PRINCE2](../fil-1-predictif/prince2.md) · **Sert à** : [Estimation](estimation.md), [Risques et incertitudes](risques.md), [Portefeuille de projets](portefeuille.md)

# Ce que la méthode représente

## Le problème : à l'heure sur le papier, en retard dans les faits

Un chef de projet présente son point mensuel : « Nous sommes à 50 % d'avancement et avons consommé 50 % du budget, tout va bien. » Deux erreurs se cachent dans cette phrase. La première : les 50 % d'avancement viennent d'une impression, pas d'une mesure validée. La seconde : consommer 50 % du budget ne prouve pas avoir produit 50 % de la valeur — on peut avoir payé les fournisseur sans rien installer.

L'earned value management (EVM), ou gestion de la valeur acquise, répond à ce problème avec trois mesures indépendantes, toutes exprimées en euros : ce qui était **prévu** d'être fait à la date du point (PV), ce qui est **réellement fait** et validé (EV), ce que cela a **coûté** (AC). La comparaison de ces trois nombres donne des écarts, des indices de rendement et des prévisions d'arrivée. C'est le premier outil du fil rouge 4 : décider avec des chiffres, pas avec des impressions.

::: facile
Un chef de projet dit : tout va bien.
Ses chiffres peuvent cacher un retard.
La **valeur acquise** utilise 3 mesures.
Les 3 mesures sont en euros.
:::

## Trois courbes, une seule photo du projet

Le plan du projet (les lots du WBS chiffrés, hérités du cycle prédictif) donne la courbe du travail prévu, cumulée mois après mois : c'est la courbe en S du plan. À chaque pointage, on y ajoute deux courbes mesurées : la valeur acquise et le coût réel. Les trois courbes partagent la même échelle, en euros de travail.

```mermaid
flowchart TB
    W["WBS : lots chiffrés<br/>(hérité de PRINCE2)"] --> P["PV<br/>ce qui était prévu"]
    W --> E["EV<br/>ce qui est acquis"]
    D["Dépenses réelles<br/>engagements, factures"] --> A["AC<br/>ce qui a coûté"]
    P --> I["SV et SPI<br/>lecture du délai"]
    E --> I
    E --> C["CV et CPI<br/>lecture du coût"]
    A --> C
    I --> F["EAC et ETC<br/>prévision d'arrivée"]
    C --> F
```

![Courbe en S conceptuelle : les trois courbes PV (prévu), EV (acquis) et AC (dépensé) se lisent à la date de pointage ; les écarts SV et CV se mesurent verticalement](img/evm-trois-courbes.svg)

Sur le dessin, à la date de pointage, la courbe EV est en dessous de PV : il manque du travail fait (retard). La courbe AC est au-dessus de EV : on a dépensé plus que la valeur produite (surcoût). Les deux phénomènes sont indépendants — un projet peut être en avance et hors budget, ou à l'heure et trop cher. C'est justement parce qu'on les mesure séparément qu'on peut agir sur le bon levier.

> **À retenir** : l'EVM remplace « où en est-on ? » par trois questions chiffrées — qu'avais-je prévu (PV), qu'ai-je fait (EV), combien ai-je payé (AC) — et les compare à la même date.

::: facile
1re courbe : le travail **prévu**.
2e courbe : le travail **fait**.
3e courbe : l'argent **dépensé**.
On compare les 3 courbes à une date.
On voit le retard et le dépassement de budget.
:::

## Ce que l'EVM ne sait pas faire

L'EVM suppose un périmètre stable et découpé en lots mesurables : c'est un outil du monde prédictif, né des grands programmes industriels et militaires américains. Sur un périmètre exploratoire où le contenu change chaque semaine, l'EV est instable et les indices perdent leur sens — on le remplace alors par des indicateurs de flux (débit, temps de cycle). L'EVM mesure aussi le passé composé : il dit *que* le projet dérape, pas *pourquoi* — l'analyse des causes (approvisionnements, productivité, sous-estimation) reste du travail du chef de projet. Enfin, il ne dit rien de la qualité ni de la valeur d'usage des livrables : un lot « 100 % achevé » peut très bien être mal fait. La lecture des indices n'est donc jamais une décision automatique, comme on le verra dans l'exercice pivot.

::: facile
Cette méthode demande un projet bien découpé.
Elle marche mal si le projet change souvent.
:::

# Les règles et les indicateurs

## Règle 1 — Valoriser le travail fait sur le référentiel, pas à l'impression

Cette règle prévient l'échec de terrain le plus courant : l'avancement « au doigt », où chaque chef d'équipe annonce un pourcentage optimiste. L'EVM impose de mesurer EV lot par lot sur le WBS : chaque lot a un budget, et son pourcentage achevé est validé par des jalons objectifs (réception provisoire, essai concluant, mise en service), pas par une impression. Le pourcentage d'un lot en cours se mesure avec une règle simple et constante : 0/100 (rien tant que le lot n'est pas terminé), 50/50 (la moitié au démarrage, la moitié à la fin), ou des jalons pondérés internes au lot.

![Valorisation de la valeur acquise : quatre lots de 120 k€, achevés à 100 %, 50 %, 20 % et 0 %, donnent un EV de 204 k€](img/evm-valorisation.svg)

Ce que cela représente : la valeur acquise est le budget des lots *effectivement* gagnés. Un euro de dépense ne devient de la valeur acquise que lorsque le jalon correspondant est franchi. Sur le dessin, le lot 3 a déjà coûté de l'argent (fournitures livrées) mais ne compte que pour 24 k€ d'EV tant que ses jalons ne sont pas franchis — c'est toute la différence entre payer et acquérir.

## Règle 2 — Toujours lire coût et délai en même temps

Cette règle prévient la lecture trompeuse d'un seul chiffre. Deux écarts comparent les courbes deux à deux :

$$\text{CV} = \text{EV} - \text{AC}$$

$$\text{SV} = \text{EV} - \text{PV}$$

Un écart négatif signale une dérive : CV < 0 signifie qu'on a payé plus que la valeur produite ; SV < 0 signifie qu'il manque du travail fait par rapport au plan. Les écarts en euros sont difficiles à comparer entre projets, on les divise donc par la bonne base pour obtenir des indices de rendement :

$$\text{CPI} = \frac{\text{EV}}{\text{AC}}$$

$$\text{SPI} = \frac{\text{EV}}{\text{PV}}$$

Un CPI de 0,92 se lit : chaque euro dépensé ne produit que 0,92 € de valeur — une perte de rendement de 8 %. Un SPI de 0,85 se lit : 15 % du travail prévu à cette date n'est pas encore acquis. Le repère unique est 1,00 : au-dessus, le projet rend plus que prévu ; en dessous, il perd. Sur les données de l'exemple (détaillées plus bas) : CV = 204 − 222 = −18 k€, SV = 204 − 240 = −36 k€, CPI = 204/222 ≈ 0,92, SPI = 204/240 = 0,85.

![Deux panneaux : les écarts en k€ (PV 240, EV 204, AC 222, d'où SV = −36 et CV = −18) et les indices CPI = 0,92 et SPI = 0,85 placés sur l'échelle autour du repère 1,00](img/evm-indicateurs.svg)

Ce que cela représente : le panneau 1 montre les écarts comme des distances verticales entre les trois barres au pointage. Le panneau 2 montre les indices comme des positions sur une même règle graduée autour de 1,00 — le CPI à 0,92 et le SPI à 0,85 sont tous deux en zone d'alerte, mais pas à la même profondeur : le retard est plus prononcé que le surcoût.

## Règle 3 — Prévoir l'arrivée, pas seulement constater la dérive

Cette règle prévient la découverte tardive du dépassement. Les indices constatés servent de tendance pour projeter la dépense jusqu'à la fin du projet :

$$\text{EAC} = \frac{\text{BAC}}{\text{CPI}}$$

Le coût estimé à l'achèvement (estimate at completion) divise le budget total par le rendement constaté : si chaque euro ne produit que 0,92 € de valeur, il en faudra proportionnellement plus pour finir. Le reste à dépenser s'en déduit :

$$\text{ETC} = \text{EAC} - \text{AC}$$

Deux variantes existent et doivent être choisies consciemment. Si l'on pense que la dérive ne touchera pas le reste du projet (cause ponctuelle, déjà soldée) : EAC = AC + (BAC − EV). Si le retard coûte aussi — équipes prolongées, pénalités — on peut durcir avec EAC = AC + (BAC − EV)/(CPI × SPI), qui donne ici 222 + 276/(0,919 × 0,85) ≈ 575 k€. L'hypothèse choisie doit être écrite noir sur blanc dans le rapport : c'est elle qui engage la discussion avec le sponsor.

![Projection du coût réel jusqu'à l'EAC : la dépense constatée (222 k€ au mois 4) est prolongée à rendement constant jusqu'à 522 k€, contre un BAC de 480 k€, soit +42 k€ ; l'ETC vaut 300 k€](img/evm-previsions.svg)

Ce que cela représente : l'EAC est le point d'arrivée de la droite de coût quand on prolonge le rendement constaté. Sur le dessin, le prolongement orange franchit la ligne verte du BAC : le dépassement (EAC − BAC = 42 k€) devient visible dès le mois 4, soit quatre mois avant la fin — c'est exactement le temps de réaction que l'EVM achète.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain (ligne de production) |
|---|---|---|
| BAC | budget total à l'achèvement | 480 k€ sur 8 mois |
| PV | valeur du travail prévu à la date de pointage | 240 k€ au mois 4 |
| EV | valeur du travail réellement terminé et validé | 204 k€ (jalons de lots franchis) |
| AC | coût réel de ce qui est fait | 222 k€ de factures et engagements |
| $\text{CV} = \text{EV} - \text{AC}$ | écart de coût | −18 k€ payés sans valeur acquise |
| $\text{SV} = \text{EV} - \text{PV}$ | écart de délai, exprimé en valeur | −36 k€ de travail en retard |
| $\text{CPI} = \text{EV}/\text{AC}$ | indice de rendement coût | 0,92 : 8 % de perte par euro |
| $\text{SPI} = \text{EV}/\text{PV}$ | indice de rendement délai | 0,85 : 15 % du prévu non acquis |
| EAC | coût final estimé | 522 k€ si le CPI se maintient |
| ETC | reste à dépenser, EAC − AC | 300 k€ du mois 4 à la fin |
| TCPI | CPI nécessaire sur le reste pour finir au BAC | 1,07 : +16 % d'efficacité exigée |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["PRINCE2<br/>WBS, jalons,<br/>gouvernance par étapes"] --> B["EVM<br/>valeur acquise"]
    B --> C["Portefeuille de projets<br/>consolider les CPI<br/>et arbitrer"]
    B --> D["Approches hybrides<br/>EVM sur le prédictif,<br/>flux sur l'incertain"]
```

L'EVM est l'extension directe du premier fil rouge. [PRINCE2](../fil-1-predictif/prince2.md) a donné les trois ingrédients dont l'EVM a besoin : un WBS en lots chiffrés (la base de la valorisation de l'EV), des jalons objectifs (la règle de mesure du % achevé), et une gouvernance par étapes qui fixe les dates de pointage où les indices sont calculés. Sans ce référentiel, l'EVM n'a rien à mesurer ; c'est pourquoi on ne l'installe jamais avant d'avoir un plan découpé et chiffré.

Dans la suite du fil 4, l'EVM devient le langage commun du pilotage. Le maillon suivant, le portefeuille de projets, consolide les EV et les CPI de tous les projets pour arbitrer : un projet à CPI 0,85 absorbe du budget sans produire de valeur, et c'est un candidat à l'arrêt au profit d'un projet à CPI 1,05. Les approches hybrides, dernier maillon, replacent l'EVM à sa place : sur les lots prédictifs et contractuels d'un projet mixte, tandis que les lots incertains sont pilotés par le débit et le backlog. Savoir dire où l'EVM s'applique et où il s'arrête fait partie de la compétence.

# Exemple travaillé

Chantier d'installation d'une ligne de production dans une usine d'assemblage : 8 mois, budget à l'achèvement BAC = 480 k€. Le périmètre est découpé en quatre lots de 120 k€ : génie civil, montage mécanique, électricité et automatisme, essais et qualification.

**Étape 1 — Le référentiel : le plan donne la courbe PV.** Le planning des lots donne le prévu cumulé :

| Mois | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| PV cumulé (k€) | 40 | 95 | 165 | 240 | 315 | 385 | 440 | 480 |

**Étape 2 — Le pointage du mois 4 : mesurer EV et AC.** On valide les jalons : génie civil terminé (100 %), montage mécanique à 50 %, électricité et automatisme à 20 % (deux jalons internes sur dix), essais non démarrés. La valorisation lot par lot donne :

$$\text{EV} = 120 \times 1{,}00 + 120 \times 0{,}50 + 120 \times 0{,}20 + 120 \times 0$$

$$\text{EV} = 120 + 60 + 24 = 204\ \text{ k€}$$

Les engagements et factures du mois 4 totalisent AC = 222 k€. Vérification : EV (204) est bien inférieur à AC (222) — du matériel électrique est payé mais pas encore posé, donc payé sans être acquis. ✓

**Étape 3 — Écarts et indices.** On compare les trois courbes à la même date :

$$\text{CV} = \text{EV} - \text{AC} = 204 - 222 = -18\ \text{ k€}$$

$$\text{SV} = \text{EV} - \text{PV} = 204 - 240 = -36\ \text{ k€}$$

$$\text{CPI} = \frac{\text{EV}}{\text{AC}} = \frac{204}{222} = 0{,}919 \approx 0{,}92$$

$$\text{SPI} = \frac{\text{EV}}{\text{PV}} = \frac{204}{240} = 0{,}85$$

Vérification de cohérence : les deux indices sont sous 1,00, comme les deux écarts sont négatifs. ✓ Le retard (SPI 0,85) est plus profond que le surcoût (CPI 0,92).

**Étape 4 — Prévisions d'arrivée.** On projette la dépense à rendement constant :

$$\text{EAC} = \frac{\text{BAC}}{\text{CPI}} = \frac{480}{0{,}919} \approx 522\ \text{ k€}$$

$$\text{ETC} = \text{EAC} - \text{AC} = 522 - 222 \approx 300\ \text{ k€}$$

Le dépassement prévisible vaut EAC − BAC = 522 − 480 = 42 k€, soit près de 9 % du budget, visible dès le milieu du projet. ✓

**Étape 5 — La lecture de gestion.** CPI = 0,92 et SPI = 0,85 : le projet perd sur les deux tableaux, et le retard est le problème dominant. On ne « vote » pas une action au hasard : on identifie les causes sur les lots déviant (approvisionnements mécaniques en retard, productivité de montage), on lance un plan de rattrapage ciblé sur le délai, et on ouvre dès maintenant la discussion de gestion — avenant de budget ou report d'un périmètre d'essais optionnel — parce que le TCPI (calculé à l'exercice 3) montre que « finir au budget » exige un rendement futur irréaliste. Attendre le mois 7 pour décider serait payer le dépassement sans avoir eu le choix.

Le tableau d'avancement mensuel permet de recalculer tous les indicateurs et leur tendance :

| Mois | PV cumulé (k€) | EV cumulé (k€) | AC cumulé (k€) |
|---|---|---|---|
| 1 | 40 | 32 | 36 |
| 2 | 95 | 82 | 90 |
| 3 | 165 | 140 | 152 |
| 4 | 240 | 204 | 222 |
| 5 à 8 | 315 → 480 (prévu) | — | — |

```python run
# Indicateurs EVM du chantier — pointages mensuels (k€)
bac = 480
mois = [1, 2, 3, 4]
pv = [40, 95, 165, 240]   # prévu cumulé
ev = [32, 82, 140, 204]   # acquis cumulé (jalons validés)
ac = [36, 90, 152, 222]   # dépensé cumulé (factures + engagements)

print(f"{'Mois':>4} {'PV':>5} {'EV':>5} {'AC':>5} {'CV':>6} {'SV':>6} {'CPI':>6} {'SPI':>6}")
for m, p, e, a in zip(mois, pv, ev, ac):
    print(f"{m:>4} {p:>5} {e:>5} {a:>5} {e-a:>6} {e-p:>6} {e/a:>6.2f} {e/p:>6.2f}")

cpi = ev[-1] / ac[-1]
spi = ev[-1] / pv[-1]
eac = bac / cpi
etc = eac - ac[-1]
tcpi = (bac - ev[-1]) / (bac - ac[-1])
print("\nAu pointage du mois 4 :")
print(f"CPI = {cpi:.3f}   SPI = {spi:.2f}")
print(f"EAC = BAC / CPI = {eac:.1f} k€")
print(f"ETC = EAC - AC  = {etc:.1f} k€")
print(f"TCPI (finir au budget) = {tcpi:.2f}")
```

Le programme affiche : CPI = 0,919 (≈ 0,92), SPI = 0,85, EAC ≈ 522,3 k€, ETC ≈ 300,3 k€ et TCPI = 1,07. Surtout, il montre la **tendance** : le CPI oscille entre 0,89 et 0,92 depuis le mois 1, le SPI autour de 0,85. La dérive n'est pas l'accident d'un mois : c'est un rendement installé, ce qui légitime l'hypothèse de projection à CPI constant.

![Courbe en S exacte du chantier : PV prévu jusqu'à 480 k€, EV acquis et AC dépensé jusqu'au pointage du mois 4 (240, 204 et 222 k€), projection du coût vers l'EAC de 522 k€](img/evm-courbe-s-exemple.svg)

**Sur le graphe.** À la date de pointage (mois 4), l'écart vertical entre PV (240) et EV (204) vaut 36 k€ de travail fait en retard : SV = 204 − 240 = −36 k€. L'écart entre EV (204) et AC (222) vaut 18 k€ de surcoût : CV = 204 − 222 = −18 k€. La projection pointillée orange prolonge AC à rendement constant et atteint 522 k€ au mois 8, au-dessus de la fin de la courbe PV (BAC = 480) : le dépassement de 42 k€ se lit comme la distance entre les deux points d'arrivée, et il est visible quatre mois avant la fin.

# Pièges classiques

> **Piège classique** : prendre la dépense pour de l'avancement. Au mois 4, AC = 222 k€ ; si on raconte « 46 % du budget consommé, donc 46 % fait », on surestime l'avancement : l'EV mesuré vaut 204 k€ (42,5 %). Les 18 k€ d'écart, c'est du matériel électrique livré mais non posé — payé, non acquis. Moyen de détection : rapprocher chaque euro de dépense d'un jalon validé ; toute dépense sans jalon est un signal, pas un avancement.

> **Piège n°2** : mesurer l'EV « au doigt ». Le chef d'équipe mécanique annonce son lot « à 75 % » depuis trois semaines ; l'EV gonfle alors à 120 + 90 + 24 = 234 k€ et le CPI passe à 234/222 = 1,05 — le projet paraît *bénéficiaire* alors qu'il perd 8 % sur chaque euro (CPI réel 0,92). Moyen de détection : un pourcentage qui stagne à 75-90 % pendant plusieurs pointages sans jalon validé est un pourcentage d'impression ; exiger la règle 0/100, 50/50 ou des jalons pondérés écrits dans le plan qualité.

> **Piège n°3** : lire un indice à un instant isolé, surtout SPI en fin de projet. Au mois 7, PV = 440 k€ ; si EV = 430 k€, SPI = 0,98 paraît « presque bon » alors que le retard en semaines n'a cessé de croître : comme PV plafonne au BAC, le SPI se referme mécaniquement vers 1,00 près de la fin et masque le retard. Moyen de détection : compléter le SPI par la date prévue des jalons clés (de combien de semaines chaque jalon glisse) et lire les indices en tendance, pas en point.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les indicateurs d'un sous-projet

Un sous-projet d'automatisation d'un atelier d'usinage a un budget BAC = 120 k€. Au pointage, le planning prévoyait PV = 60 k€ de travail, les jalons validés donnent EV = 48 k€, et les factures totalisent AC = 55 k€.

1. Calculez CV et SV.
2. Calculez CPI et SPI.
3. Calculez EAC et ETC.
4. traduisez l'état du sous-projet en une phrase pour un sponsor.

**Solution.**

$$\text{CV} = 48 - 55 = -7\ \text{ k€} \qquad \text{SV} = 48 - 60 = -12\ \text{ k€}$$

$$\text{CPI} = \frac{48}{55} = 0{,}873 \qquad \text{SPI} = \frac{48}{60} = 0{,}80$$

$$\text{EAC} = \frac{\text{BAC}}{\text{CPI}} = \frac{120}{0{,}873} \approx 137{,}5\ \text{ k€} \qquad \text{ETC} = 137{,}5 - 55 = 82{,}5\ \text{ k€}$$

Vérification : EAC = BAC × AC / EV = 120 × 55/48 = 137,5 k€. ✓ Phrase pour le sponsor : « Nous avons fait 20 % de travail de moins que prévu et chaque euro dépensé ne rend que 0,87 € ; à ce rythme, le sous-projet coûtera 137,5 k€ au lieu de 120, et il reste 82,5 k€ à dépenser. »

![Exercice 1 : les trois barres PV = 60, EV = 48 et AC = 55 k€ au pointage ; l'écart PV-EV donne SV = −12 k€, l'écart EV-AC donne CV = −7 k€](img/evm-ex1-graphe.svg)

**Sur le graphe.** L'écart vertical entre le haut de la barre PV (60) et celui de EV (48) vaut 60 − 48 = 12 k€ de travail fait en retard. L'écart entre EV (48) et AC (55) vaut 55 − 48 = 7 k€ de surcoût. Les deux flèches sont negatives vers le bas : le sous-projet est en retard ET trop cher, avec un retard relatif (SPI 0,80) plus grave que le surcoût (CPI 0,87).

## Exercice 2 — Prévoir l'arrivée d'un contrat de maintenance

Un contrat de maintenance d'un parc de machines a un budget BAC = 260 k€. À mi-parcours : PV = 130 k€, EV = 110 k€, AC = 128 k€. Le contrat prévoit une réserve d'aléas de 5 % (13 k€).

1. Calculez CPI et SPI.
2. Calculez EAC et ETC.
3. L'EAC tient-il dans le budget majoré de la réserve ?

**Solution.**

$$\text{CPI} = \frac{110}{128} = 0{,}86 \qquad \text{SPI} = \frac{110}{130} = 0{,}85$$

$$\text{EAC} = \frac{260}{0{,}86} \approx 302{,}6\ \text{ k€} \qquad \text{ETC} = 302{,}6 - 128 = 174{,}6\ \text{ k€}$$

Vérification : EAC = 260 × 128/110 = 302,5 k€ (écart d'arrondi sur le CPI). ✓ Budget majoré de la réserve : 260 + 13 = 273 k€. Or 302,6 > 273 : même avec la réserve, il manque 302,6 − 273 = 29,6 k€. La réserve absorbe la moitié seulement du dépassement prévu (42,6 k€) : il faut soit une action de rattrapage sur les coûts (rendement des équipes de maintenance, prix des pièces), soit une renégociation du contrat — et le dire maintenant, à mi-parcours, pas à 90 %.

![Exercice 2 : depuis le pointage (AC = 128 k€ à mi-parcours), la projection à CPI constant atteint 302,6 k€ ; elle franchit la ligne du BAC (260 k€) vers 88 % du parcours, la zone rouge marque les 42,6 k€ de dépassement](img/evm-ex2-graphe.svg)

**Sur le graphe.** La droite pointillée orange part du point constaté (mi-parcours, 128 k€) avec la pente imposée par CPI = 0,86 et atteint 302,6 k€ à 100 %. Elle croise la ligne verte du BAC (260 k€) vers 88 % du parcours : avant ce point, le dépassement est invisible dans la dépense ; après, il s'accumule dans la zone rouge jusqu'à 302,6 − 260 = 42,6 k€. C'est la valeur d'un EAC calculé tôt : voir le franchissement avant qu'il ne coûte.

## Exercice 3 — Décider avec CPI = 0,92 et SPI = 0,85 (exercice pivot : décision)

On revient au chantier de la ligne de production au pointage du mois 4 : CPI = 0,92, SPI = 0,85, BAC = 480 k€, EV = 204 k€, AC = 222 k€. La direction demande un plan clair avant le comité de pilotage.

1. Placez le projet sur le plan CPI × SPI et nommez la zone où il se trouve.
2. Quel coût final si rien ne change ?
3. Quel CPI faudrait-il sur le reste du projet pour finir exactement au budget (TCPI) ? Est-ce réaliste ?
4. Choisissez et justifiez une stratégie parmi : (a) demander un avenant de budget, (b) plan de rattrapage sur les causes, (c) réduire le périmètre (reporter des essais optionnels).

**Solution.** 1. Le point (0,92 ; 0,85) est sous 1,00 sur les deux axes : zone « coût et délai dégradés » — c'est la zone qui exige une décision, pas seulement un suivi renforcé. 2. EAC = 480/0,92 ≈ 522 k€, soit +42 k€. 3. Pour finir au budget, il faut acquérir les 480 − 204 = 276 k€ de valeur restante avec les 480 − 222 = 258 k€ qui restent à dépenser :

$$\text{TCPI} = \frac{\text{BAC} - \text{EV}}{\text{BAC} - \text{AC}} = \frac{276}{258} = 1{,}07$$

Il faudrait un rendement futur de 1,07 là où le projet en fait 0,92 : un saut de +16 % d'efficacité, sans cause identifiée qui s'améliore — peu réaliste. 4. La stratégie honnête combine (b) et (c) ou (a) : un plan de rattrapage ciblé sur les causes du retard (sécuriser les approvisionnements mécaniques, renforcer l'équipe de montage pendant deux mois), et simultanément l'ouverture de la discussion de gestion — reporter les essais optionnels (c) si la capacité de production peut être qualifiée en deux phases, sinon demander l'avenant (a). Présenter le TCPI au comité : c'est lui qui prouve par le chiffre que « tenir le budget sans rien changer » n'est pas une option.

![Exercice 3 : le plan CPI × SPI place le chantier en (0,92 ; 0,85), en zone coût et délai dégradés ; la colonne de droite calcule EAC = 522 k€ et TCPI = 1,07 et liste les décisions possibles](img/evm-ex3-graphe.svg)

**Sur le graphe.** Le point orange (0,92 ; 0,85) tombe dans la zone rouge, en dessous des deux lignes de repère à 1,00 : ni le coût ni le délai ne se corrigent seuls. La colonne de droite relie la position au chiffre de décision : EAC ≈ 522 k€ si la tendance se prolonge, et TCPI = 276/258 = 1,07 — un CPI futur de 1,07 contre 0,92 constaté. L'écart entre ces deux nombres est exactement ce que le comité doit arbitrer : combler 16 % d'efficacité par des actions, ou financer/reporter par une décision de périmètre.

# Ce qu'il faut retenir

- L'avancement se mesure en euros de travail réellement terminé, valorisé lot par lot sur le WBS avec des jalons objectifs.

  - $\boldsymbol{\text{EV} = \sum \text{budget du lot} \times \%\ \text{achevé}}$

- Deux écarts disent où l'on dérape, en euros, à la même date de pointage.

  - $\boldsymbol{\text{CV} = \text{EV} - \text{AC}}$

  - $\boldsymbol{\text{SV} = \text{EV} - \text{PV}}$

- Deux indices comparent le fait au prévu ; sous 1,00, chaque euro ou chaque jour rapporte moins que prévu.

  - $\boldsymbol{\text{CPI} = \text{EV} / \text{AC}}$

  - $\boldsymbol{\text{SPI} = \text{EV} / \text{PV}}$

- L'EVM prévoit l'arrivée en prolongeant le rendement constaté — l'hypothèse de projection doit être écrite.

  - $\boldsymbol{\text{EAC} = \text{BAC} / \text{CPI}}$

  - $\boldsymbol{\text{ETC} = \text{EAC} - \text{AC}}$

- Décider demande de lire CPI et SPI ensemble, puis de tester l'objectif avec le CPI requis sur le reste.

  - $\boldsymbol{\text{TCPI} = (\text{BAC} - \text{EV}) / (\text{BAC} - \text{AC})}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir ce qui devait être fait à date | PV, courbe en S du plan | Exemple travaillé |
| Mesurer ce qui est vraiment fait | EV = Σ budget de lot × % achevé (jalons) | Les règles et les indicateurs |
| Savoir ce que cela a coûté | AC, factures et engagements | Exemple travaillé |
| Savoir si je dépense trop | CV = EV − AC ; CPI = EV / AC | Les règles et les indicateurs |
| Savoir si je suis en retard | SV = EV − PV ; SPI = EV / PV | Les règles et les indicateurs |
| Prévoir le coût final | EAC = BAC / CPI ; ETC = EAC − AC | Les règles et les indicateurs |
| Tester « finir au budget » | TCPI = (BAC − EV) / (BAC − AC) | Exercice 3 |
| Communiquer l'état du projet | Courbe en S prévu / réalisé / acquis | Exemple travaillé |

# Ressources et liens

- [Earned Value Management expliqué en français](https://www.youtube.com/results?search_query=earned+value+management+explication+fran%C3%A7ais)
- [Valeur acquise : CPI, SPI — exercices corrigés](https://www.youtube.com/results?search_query=valeur+acquise+CPI+SPI+exercice+corrig%C3%A9)
- [La courbe en S en gestion de projet](https://www.youtube.com/results?search_query=courbe+en+S+gestion+de+projet)
- [EVM : formules et prévisions EAC/ETC (préparation PMP)](https://www.youtube.com/results?search_query=PMP+earned+value+management+formulas+EAC+ETC)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
