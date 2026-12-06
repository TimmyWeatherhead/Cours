---
titre: EVM — valeur acquise : piloter coût et délai avec des chiffres
niveau: intermediaire
classe: BAC+2
tags: [industrie, evm, pilotage]
ordre: 1
resume: La valeur acquise compare ce qui était prévu, ce qui est réellement acquis et ce qui a coûté, sur une même courbe en S. Elle transforme l'avancement du projet en indicateurs chiffrés (CPI, SPI) et en prévisions d'arrivée (EAC, ETC) pour décider tôt.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Référentiel : PMBOK (PMI), contrôle des coûts** · **Vient de** : [PRINCE2](../fil-1-predictif/prince2.md) · **Sert à** : [Estimation](estimation.md), [Risques et incertitudes](risques.md), [Portefeuille de projets](portefeuille.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 17 juin 2021), 2e et 3e années au BO spécial n° 4 du 26 mai 2022 · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (suivi des coûts et des délais) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025), domaine « finances », et ISO 21502:2020

# Ce que la méthode représente

## Le problème : à l'heure sur le papier, en retard dans les faits

Un chef de projet présente son point mensuel : « Nous sommes à 50 % d'avancement et avons consommé 50 % du budget, tout va bien. » Deux erreurs se cachent dans cette phrase.

- **Première erreur.** Les 50 % d'avancement viennent d'une impression, pas d'une mesure validée.
- **Seconde erreur.** Consommer 50 % du budget ne prouve pas que 50 % de la valeur est produite : on peut avoir payé les fournisseurs sans rien installer.

L'**earned value management** (EVM), ou **gestion de la valeur acquise**, répond à ce problème avec trois mesures indépendantes, toutes en euros :

- ce qui était **prévu** à la date du point : la valeur planifiée **PV** ;
- ce qui est **réellement fait** et validé : la valeur acquise **EV** ;
- ce que cela a **coûté** : le coût réel **AC**.

Comparer ces trois nombres donne des écarts, des indices de rendement et des prévisions d'arrivée. C'est le premier outil du fil rouge 4 : décider avec des chiffres, pas avec des impressions.

::: facile
Un chef de projet dit : tout va bien.
Ses chiffres peuvent cacher un retard.
La **valeur acquise** utilise 3 mesures.
Les 3 mesures sont en euros.
:::

## Trois courbes, une seule photo du projet

Le plan du projet donne la courbe du travail prévu, cumulée mois après mois : c'est la **courbe en S** du plan. Elle vient des lots du WBS chiffrés, hérités du cycle prédictif.

À chaque pointage, on y ajoute deux courbes mesurées : la valeur acquise et le coût réel. Les trois courbes partagent la même échelle, en euros de travail.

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

**Sur le schéma.**

- **EV sous PV.** À la date de pointage, il manque du travail fait : c'est un retard.
- **AC au-dessus de EV.** On a dépensé plus que la valeur produite : c'est un surcoût.
- **Interprétation.** Les deux dérives sont indépendantes : un projet peut être en avance et hors budget, ou à l'heure et trop cher. On les mesure séparément pour agir sur le bon levier.

> **À retenir** : l'EVM remplace « où en est-on ? » par trois questions chiffrées : qu'avais-je prévu (PV), qu'ai-je fait (EV), combien ai-je payé (AC). Il les compare à la même date.

::: facile
1re courbe : le travail **prévu**.
2e courbe : le travail **fait**.
3e courbe : l'argent **dépensé**.
On compare les 3 courbes à une date.
On voit le retard et le dépassement de budget.
:::

## Ce que l'EVM ne sait pas faire

L'EVM suppose un périmètre stable, découpé en lots mesurables. C'est un outil du monde prédictif, né des grands programmes industriels et militaires américains. Ses limites sont connues :

- **Périmètre instable.** Si le contenu change chaque semaine, l'EV est instable et les indices perdent leur sens. On le remplace alors par des indicateurs de flux : débit, temps de cycle.
- **Pas de cause.** L'EVM dit *que* le projet dérape, pas *pourquoi*. L'analyse des causes (approvisionnements, productivité, sous-estimation) reste le travail du chef de projet.
- **Pas de qualité.** Un lot « achevé à 100 % » peut très bien être mal fait.

La lecture des indices n'est donc jamais une décision automatique, comme le montre l'exercice pivot.

::: facile
Cette méthode demande un projet bien découpé.
Elle marche mal si le projet change souvent.
:::

# Les règles et les indicateurs

## Règle 1 — Valoriser le travail fait sur le référentiel, pas à l'impression

Cette règle prévient l'échec de terrain le plus courant : l'avancement « au doigt », où chaque chef d'équipe annonce un pourcentage optimiste. L'EVM mesure EV lot par lot sur le WBS. Chaque lot a un budget, et son pourcentage achevé est validé par des **jalons objectifs** : réception provisoire, essai concluant, mise en service.

Le pourcentage d'un lot en cours suit une règle simple, fixée d'avance :

- **0/100** : rien tant que le lot n'est pas terminé ;
- **50/50** : la moitié au démarrage, la moitié à la fin ;
- **jalons pondérés** : des jalons internes au lot, chacun avec son poids.

La valeur acquise est la somme, sur tous les lots, du budget multiplié par le pourcentage achevé :

$$\text{EV} = \sum_{\text{lots}} \text{budget du lot} \times \%\ \text{achevé}$$

![Valorisation de la valeur acquise : quatre lots de 120 k€, achevés à 100 %, 50 %, 20 % et 0 %, donnent un EV de 204 k€](img/evm-valorisation.svg)

**Ce que cela représente.**

- **Données.** Quatre lots de 120 k€, achevés à 100 %, 50 %, 20 % et 0 %.
- **Méthode.** On additionne budget × pourcentage : $\text{EV} = 120 + 60 + 24 + 0$.
- **Résultat.** $\text{EV} = 204$ k€.
- **Interprétation.** Le lot 3 a déjà coûté de l'argent (fournitures livrées), mais ne compte que pour 24 k€ d'EV tant que ses jalons ne sont pas franchis. C'est toute la différence entre payer et acquérir.

## Règle 2 — Toujours lire coût et délai en même temps

Cette règle prévient la lecture trompeuse d'un seul chiffre. Deux écarts comparent les courbes deux à deux :

$$\text{CV} = \text{EV} - \text{AC}$$

$$\text{SV} = \text{EV} - \text{PV}$$

Un écart négatif signale une dérive. CV < 0 : on a payé plus que la valeur produite. SV < 0 : il manque du travail fait par rapport au plan.

Les écarts en euros se comparent mal d'un projet à l'autre. On les remplace donc par des **indices de rendement**, sans unité :

$$\text{CPI} = \frac{\text{EV}}{\text{AC}}$$

$$\text{SPI} = \frac{\text{EV}}{\text{PV}}$$

Le repère unique est 1,00 : au-dessus, le projet rend plus que prévu ; en dessous, il perd.

- **CPI = 0,92.** Chaque euro dépensé ne produit que 0,92 € de valeur : une perte de rendement de 8 %.
- **SPI = 0,85.** 15 % du travail prévu à cette date n'est pas encore acquis.

![Deux panneaux : les écarts en k€ (PV 240, EV 204, AC 222, d'où SV = −36 et CV = −18) et les indices CPI = 0,92 et SPI = 0,85 placés sur l'échelle autour du repère 1,00](img/evm-indicateurs.svg)

**Ce que cela représente.**

- **Données.** Au pointage de l'exemple : PV = 240 k€, EV = 204 k€, AC = 222 k€.
- **Méthode.** Les écarts sont des distances verticales entre barres : $\text{CV} = 204 - 222$ et $\text{SV} = 204 - 240$.
- **Résultat.** $\text{CV} = -18$ k€, $\text{SV} = -36$ k€, $\text{CPI} \approx 0{,}92$ et $\text{SPI} = 0{,}85$.
- **Interprétation.** Les deux indices sont en zone d'alerte, mais pas à la même profondeur : le retard est plus prononcé que le surcoût.

## Règle 3 — Prévoir l'arrivée, pas seulement constater la dérive

Cette règle prévient la découverte tardive du dépassement. Le rendement constaté sert de tendance pour projeter la dépense jusqu'à la fin. Le **coût estimé à l'achèvement** (estimate at completion) divise le budget total par ce rendement :

$$\text{EAC} = \frac{\text{BAC}}{\text{CPI}}$$

Si chaque euro ne produit que 0,92 € de valeur, il en faudra proportionnellement plus pour finir. Le **reste à dépenser** s'en déduit :

$$\text{ETC} = \text{EAC} - \text{AC}$$

Deux autres hypothèses existent. On les choisit consciemment :

- **Dérive ponctuelle, déjà soldée.** Le reste du travail coûte son budget : $\text{EAC} = \text{AC} + (\text{BAC} - \text{EV})$.
- **Le retard coûte aussi** (équipes prolongées, pénalités). On durcit la projection : $\text{EAC} = \text{AC} + \dfrac{\text{BAC} - \text{EV}}{\text{CPI} \times \text{SPI}}$, soit ici environ 575 k€.

L'hypothèse retenue est écrite noir sur blanc dans le rapport : c'est elle qui engage la discussion avec le sponsor.

![Projection du coût réel jusqu'à l'EAC : la dépense constatée (222 k€ au mois 4) est prolongée à rendement constant jusqu'à 522 k€, contre un BAC de 480 k€, soit +42 k€ ; l'ETC vaut 300 k€](img/evm-previsions.svg)

**Ce que cela représente.**

- **Données.** BAC = 480 k€, AC = 222 k€ au mois 4, CPI ≈ 0,919.
- **Méthode.** On prolonge la droite de coût au rendement constaté : $\text{EAC} = 480 / 0{,}919$.
- **Résultat.** $\text{EAC} \approx 522$ k€, soit $\text{EAC} - \text{BAC} \approx 42$ k€ de dépassement.
- **Interprétation.** Le prolongement orange franchit la ligne verte du BAC dès le mois 4, quatre mois avant la fin. C'est exactement le temps de réaction que l'EVM achète.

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

L'EVM prolonge directement le premier fil rouge. [PRINCE2](../fil-1-predictif/prince2.md) lui a donné ses trois ingrédients :

- un **WBS en lots chiffrés**, base de la valorisation de l'EV ;
- des **jalons objectifs**, règle de mesure du pourcentage achevé ;
- une **gouvernance par étapes**, qui fixe les dates de pointage.

Sans ce référentiel, l'EVM n'a rien à mesurer. On ne l'installe donc jamais avant d'avoir un plan découpé et chiffré.

Dans la suite du fil 4, l'EVM devient le langage commun du pilotage :

- **Portefeuille de projets.** Il consolide les EV et les CPI de tous les projets pour arbitrer. Un projet à CPI 0,85 absorbe du budget sans produire de valeur : c'est un candidat à l'arrêt, au profit d'un projet à CPI 1,05.
- **Approches hybrides.** Elles gardent l'EVM sur les lots prédictifs et contractuels, et pilotent les lots incertains par le débit et le backlog.

Savoir dire où l'EVM s'applique, et où il s'arrête, fait partie de la compétence.

# Exemple travaillé

Chantier d'installation d'une ligne de production dans une usine d'assemblage : 8 mois, budget à l'achèvement BAC = 480 k€. Le périmètre est découpé en quatre lots de 120 k€ : génie civil, montage mécanique, électricité et automatisme, essais et qualification.

**Étape 1 — Le référentiel : le plan donne la courbe PV.** Le planning des lots donne le prévu cumulé :

| Mois | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| PV cumulé (k€) | 40 | 95 | 165 | 240 | 315 | 385 | 440 | 480 |

**Étape 2 — Le pointage du mois 4 : mesurer EV et AC.** On valide les jalons : génie civil terminé (100 %), montage mécanique à 50 %, électricité et automatisme à 20 % (deux jalons internes sur dix), essais non démarrés. La valorisation lot par lot donne :

$$\text{EV} = 120 \times 1{,}00 + 120 \times 0{,}50 + 120 \times 0{,}20 + 120 \times 0$$

$$\text{EV} = 120 + 60 + 24 = 204\ \text{ k€}$$

Les engagements et factures du mois 4 totalisent AC = 222 k€. Vérification : EV (204) est bien inférieur à AC (222). Du matériel électrique est payé mais pas encore posé : payé sans être acquis. ✓

**Étape 3 — Écarts et indices.** On compare les trois courbes à la même date :

$$\text{CV} = \text{EV} - \text{AC} = 204 - 222 = -18\ \text{ k€}$$

$$\text{SV} = \text{EV} - \text{PV} = 204 - 240 = -36\ \text{ k€}$$

$$\text{CPI} = \frac{\text{EV}}{\text{AC}} = \frac{204}{222} = 0{,}919 \approx 0{,}92$$

$$\text{SPI} = \frac{\text{EV}}{\text{PV}} = \frac{204}{240} = 0{,}85$$

Vérification de cohérence : les deux indices sont sous 1,00, comme les deux écarts sont négatifs. ✓ Le retard (SPI 0,85) est plus profond que le surcoût (CPI 0,92).

**Étape 4 — Prévisions d'arrivée.** On projette la dépense à rendement constant :

:::: calcul Le coût final estimé

- [2] On remplace dans $\text{EAC} = \dfrac{\text{BAC}}{\text{CPI}}$ :

  $$\text{EAC} = \frac{480}{0{,}919}$$

- [4] On garde le CPI exact, $\text{CPI} = \dfrac{204}{222}$, pour ne pas cumuler les arrondis :

  $$\text{EAC} = 480 \times \frac{222}{204} = \frac{106\,560}{204}$$

- [3] On calcule le quotient :

  $$\text{EAC} \approx 522{,}4\ \text{k€}$$

- [1] Résultat :

  $$\text{EAC} \approx 522\ \text{k€} \qquad \text{ETC} = 522 - 222 \approx 300\ \text{k€}$$

::::

Le dépassement prévisible vaut EAC − BAC = 522 − 480 = 42 k€, soit près de 9 % du budget, visible dès le milieu du projet. ✓

**Étape 5 — La lecture de gestion.** CPI = 0,92 et SPI = 0,85 : le projet perd sur les deux tableaux, et le retard domine. On ne « vote » pas une action au hasard :

- on identifie les causes sur les lots qui dévient : approvisionnements mécaniques en retard, productivité de montage ;
- on lance un plan de rattrapage ciblé sur le délai ;
- on ouvre dès maintenant la discussion de gestion : avenant de budget, ou report d'essais optionnels.

Le TCPI (calculé à l'exercice 3) montre en effet que « finir au budget » exige un rendement futur irréaliste. Attendre le mois 7 pour décider, ce serait payer le dépassement sans avoir eu le choix.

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
month = [1, 2, 3, 4]
pv = [40, 95, 165, 240]   # prévu cumulé
ev = [32, 82, 140, 204]   # acquis cumulé (jalons validés)
ac = [36, 90, 152, 222]   # dépensé cumulé (factures + engagements)

print(f"{'Mois':>4} {'PV':>5} {'EV':>5} {'AC':>5} {'CV':>6} {'SV':>6} {'CPI':>6} {'SPI':>6}")
for m, p, e, a in zip(month, pv, ev, ac):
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

Le programme affiche CPI = 0,919, SPI = 0,85, EAC ≈ 522,4 k€, ETC ≈ 300,4 k€ et TCPI = 1,07.

Il montre surtout la **tendance** : le CPI reste entre 0,89 et 0,92 depuis le mois 1, et le SPI entre 0,80 et 0,86. La dérive n'est pas l'accident d'un mois : c'est un rendement installé. Cela justifie la projection à CPI constant.

![Courbe en S exacte du chantier : PV prévu jusqu'à 480 k€, EV acquis et AC dépensé jusqu'au pointage du mois 4 (240, 204 et 222 k€), projection du coût vers l'EAC de 522 k€](img/evm-courbe-s-exemple.svg)

**Sur le graphe.**

- **Retard.** Au mois 4, l'écart vertical entre PV (240) et EV (204) vaut 36 k€ : SV = 204 − 240 = −36 k€.
- **Surcoût.** L'écart entre EV (204) et AC (222) vaut 18 k€ : CV = 204 − 222 = −18 k€.
- **Projection.** La droite pointillée orange prolonge AC à rendement constant et atteint 522 k€ au mois 8, au-dessus du BAC de 480 k€.
- **Interprétation.** Le dépassement de 42 k€ est la distance entre les deux points d'arrivée. Il est visible quatre mois avant la fin.

# Pièges classiques

> **Piège classique** : prendre la dépense pour de l'avancement. Au mois 4, AC = 222 k€. Dire « 46 % du budget consommé, donc 46 % fait » surestime l'avancement : l'EV mesuré vaut 204 k€, soit 42,5 %.
>
> Les 18 k€ d'écart sont du matériel électrique livré mais non posé : payé, non acquis. Moyen de détection : rapprocher chaque euro dépensé d'un jalon validé.

> **Piège n°2** : mesurer l'EV « au doigt ». Le chef d'équipe mécanique annonce son lot « à 75 % » depuis trois semaines. L'EV gonfle à 120 + 90 + 24 = 234 k€ et le CPI passe à 234/222 = 1,05 : le projet paraît bénéficiaire alors qu'il perd 8 % par euro.
>
> Moyen de détection : un pourcentage qui stagne sans jalon validé est une impression ; exiger la règle 0/100, 50/50 ou des jalons pondérés.

> **Piège n°3** : lire un indice à un instant isolé, surtout le SPI en fin de projet. Au mois 7, PV = 440 k€ ; si EV = 430 k€, SPI = 0,98 paraît « presque bon ». Pourtant, le retard en semaines n'a cessé de croître : comme PV plafonne au BAC, le SPI remonte mécaniquement vers 1,00.
>
> Moyen de détection : suivre aussi le glissement des jalons clés, en semaines.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les indicateurs d'un sous-projet

Un sous-projet d'automatisation d'un atelier d'usinage a un budget BAC = 120 k€. Au pointage, le planning prévoyait PV = 60 k€ de travail, les jalons validés donnent EV = 48 k€, et les factures totalisent AC = 55 k€.

1. Calculez CV et SV.
2. Calculez CPI et SPI.
3. Calculez EAC et ETC.
4. Traduisez l'état du sous-projet en une phrase pour un sponsor.

**Solution.**

$$\text{CV} = 48 - 55 = -7\ \text{ k€} \qquad \text{SV} = 48 - 60 = -12\ \text{ k€}$$

$$\text{CPI} = \frac{48}{55} \approx 0{,}873 \qquad \text{SPI} = \frac{48}{60} = 0{,}80$$

$$\text{EAC} = \frac{\text{BAC}}{\text{CPI}} = 120 \times \frac{55}{48} = 137{,}5\ \text{ k€} \qquad \text{ETC} = 137{,}5 - 55 = 82{,}5\ \text{ k€}$$

Phrase pour le sponsor : « Nous avons fait 20 % de travail de moins que prévu, et chaque euro dépensé ne rend que 0,87 €. À ce rythme, le sous-projet coûtera 137,5 k€ au lieu de 120, et il reste 82,5 k€ à dépenser. »

::: demonstration

**Données.** BAC = 120 k€, PV = 60 k€, EV = 48 k€, AC = 55 k€.

**On cherche.** Les écarts, les indices et les prévisions d'arrivée.

**Raisonnement.** Démonstration directe : on applique les définitions de l'EVM, puis on projette à CPI constant.

Les écarts se lisent par différence avec EV :

$$\text{CV} = \text{EV} - \text{AC} = 48 - 55 = -7$$

De même pour le délai :

$$\text{SV} = \text{EV} - \text{PV} = 48 - 60 = -12$$

Les indices se lisent par quotient :

$$\text{CPI} = \frac{\text{EV}}{\text{AC}} = \frac{48}{55} \approx 0{,}873$$

De même pour le délai :

$$\text{SPI} = \frac{\text{EV}}{\text{PV}} = \frac{48}{60} = 0{,}80$$

On remplace le CPI par son quotient exact dans $\text{EAC} = \text{BAC} / \text{CPI}$ :

$$\text{EAC} = \text{BAC} \times \frac{\text{AC}}{\text{EV}} = 120 \times \frac{55}{48} = 137{,}5$$

Le reste à dépenser s'en déduit :

$$\text{ETC} = \text{EAC} - \text{AC} = 137{,}5 - 55 = 82{,}5$$

**Conclusion.** CV = −7 k€, SV = −12 k€, CPI ≈ 0,87, SPI = 0,80, EAC = 137,5 k€ et ETC = 82,5 k€ : le sous-projet est en retard et trop cher.

:::

```python run
bac, pv, ev, ac = 120, 60, 48, 55
cpi, spi = ev / ac, ev / pv
eac = bac / cpi
print(f"CV = {ev - ac} k€ ; SV = {ev - pv} k€")
print(f"CPI = {cpi:.3f} ; SPI = {spi:.2f}")
print(f"EAC = {eac:.1f} k€ ; ETC = {eac - ac:.1f} k€")
```

![Exercice 1 : les trois barres PV = 60, EV = 48 et AC = 55 k€ au pointage ; l'écart PV-EV donne SV = −12 k€, l'écart EV-AC donne CV = −7 k€](img/evm-ex1-graphe.svg)

**Sur le graphe.**

- **Retard.** Entre le haut de la barre PV (60) et celui de EV (48) : 60 − 48 = 12 k€ de travail en retard.
- **Surcoût.** Entre EV (48) et AC (55) : 55 − 48 = 7 k€ payés sans valeur acquise.
- **Interprétation.** Le sous-projet est en retard ET trop cher, et le retard relatif (SPI 0,80) est plus grave que le surcoût (CPI 0,87).

## Exercice 2 — Prévoir l'arrivée d'un contrat de maintenance

Un contrat de maintenance d'un parc de machines a un budget BAC = 260 k€. À mi-parcours : PV = 130 k€, EV = 110 k€, AC = 128 k€. Le contrat prévoit une réserve d'aléas de 5 % (13 k€).

1. Calculez CPI et SPI.
2. Calculez EAC et ETC.
3. L'EAC tient-il dans le budget majoré de la réserve ?

**Solution.**

$$\text{CPI} = \frac{110}{128} \approx 0{,}86 \qquad \text{SPI} = \frac{110}{130} \approx 0{,}85$$

$$\text{EAC} = 260 \times \frac{128}{110} \approx 302{,}5\ \text{ k€} \qquad \text{ETC} = 302{,}5 - 128 = 174{,}5\ \text{ k€}$$

Le budget majoré de la réserve vaut 260 + 13 = 273 k€. Or 302,5 > 273 : même avec la réserve, il manque 29,5 k€. La réserve n'absorbe qu'un tiers du dépassement prévu (42,5 k€).

Il faut donc une action de rattrapage sur les coûts (rendement des équipes, prix des pièces), ou une renégociation du contrat. Et il faut le dire maintenant, à mi-parcours, pas à 90 %.

::: demonstration

**Données.** BAC = 260 k€, PV = 130 k€, EV = 110 k€, AC = 128 k€, réserve R = 13 k€.

**On cherche.** CPI, SPI, EAC, ETC, puis la comparaison de l'EAC avec BAC + R.

**Raisonnement.** Démonstration directe : on calcule l'EAC avec le CPI exact, puis on le compare au budget majoré.

Les indices :

$$\text{CPI} = \frac{110}{128} \approx 0{,}859 \qquad \text{SPI} = \frac{110}{130} \approx 0{,}846$$

On remplace le CPI par son quotient exact :

$$\text{EAC} = \text{BAC} \times \frac{\text{AC}}{\text{EV}} = 260 \times \frac{128}{110} \approx 302{,}5$$

Le reste à dépenser :

$$\text{ETC} = 302{,}5 - 128 = 174{,}5$$

On compare au budget majoré de la réserve :

$$\text{BAC} + R = 260 + 13 = 273 < 302{,}5$$

L'écart restant après la réserve :

$$302{,}5 - 273 = 29{,}5$$

**Conclusion.** L'EAC (≈ 302,5 k€) dépasse le budget majoré (273 k€) de 29,5 k€ : la réserve ne suffit pas.

:::

```python run
bac, pv, ev, ac, reserve = 260, 130, 110, 128, 13
cpi, spi = ev / ac, ev / pv
eac = bac / cpi
print(f"CPI = {cpi:.3f} ; SPI = {spi:.3f}")
print(f"EAC = {eac:.1f} k€ ; ETC = {eac - ac:.1f} k€")
print(f"dépassement = {eac - bac:.1f} k€ ; manque après réserve = {eac - bac - reserve:.1f} k€")
```

![Exercice 2 : depuis le pointage (AC = 128 k€ à mi-parcours), la projection à CPI constant atteint 302,5 k€ ; elle franchit la ligne du BAC (260 k€) vers 88 % du parcours, la zone rouge marque les 42,5 k€ de dépassement](img/evm-ex2-graphe.svg)

**Sur le graphe.**

- **Projection.** La droite pointillée orange part du point constaté (mi-parcours, 128 k€) et atteint 302,5 k€ à 100 %.
- **Franchissement.** Elle croise la ligne verte du BAC (260 k€) vers 88 % du parcours.
- **Interprétation.** Avant ce point, le dépassement est invisible dans la dépense ; après, il s'accumule jusqu'à 42,5 k€. Un EAC calculé tôt montre le franchissement avant qu'il ne coûte.

## Exercice 3 — Décider avec CPI = 0,92 et SPI = 0,85 (exercice pivot : décision)

On revient au chantier de la ligne de production au pointage du mois 4 : CPI = 0,92, SPI = 0,85, BAC = 480 k€, EV = 204 k€, AC = 222 k€. La direction demande un plan clair avant le comité de pilotage.

1. Placez le projet sur le plan CPI × SPI et nommez la zone où il se trouve.
2. Quel coût final si rien ne change ?
3. Quel CPI faudrait-il sur le reste du projet pour finir exactement au budget (TCPI) ? Est-ce réaliste ?
4. Choisissez et justifiez une stratégie parmi : (a) demander un avenant de budget, (b) plan de rattrapage sur les causes, (c) réduire le périmètre (reporter des essais optionnels).

**Solution.**

1. Le point (0,92 ; 0,85) est sous 1,00 sur les deux axes : zone « coût et délai dégradés ». C'est la zone qui exige une décision, pas seulement un suivi renforcé.
2. EAC = 480/0,92 ≈ 522 k€, soit +42 k€.
3. Pour finir au budget, il faut acquérir les 480 − 204 = 276 k€ de valeur restante avec les 480 − 222 = 258 k€ qui restent :

   $$\text{TCPI} = \frac{\text{BAC} - \text{EV}}{\text{BAC} - \text{AC}} = \frac{276}{258} \approx 1{,}07$$

   Il faudrait un rendement futur de 1,07 là où le projet fait 0,92 : +16 % d'efficacité, sans cause identifiée qui s'améliore. C'est peu réaliste.
4. La stratégie honnête combine (b) avec (c) ou (a) :
   - un plan de rattrapage ciblé sur les causes du retard : sécuriser les approvisionnements mécaniques, renforcer l'équipe de montage pendant deux mois ;
   - en même temps, la discussion de gestion : reporter les essais optionnels (c) si la ligne peut être qualifiée en deux phases, sinon demander l'avenant (a).

   Le TCPI présenté au comité prouve par le chiffre que « tenir le budget sans rien changer » n'est pas une option.

::: demonstration

**Données.** BAC = 480 k€, EV = 204 k€, AC = 222 k€, CPI ≈ 0,92, SPI = 0,85.

**On cherche.** Le TCPI, puis s'il est atteignable.

**Raisonnement.** Démonstration directe : on écrit la condition « finir au budget », puis on compare le TCPI au CPI constaté.

Finir au budget, c'est acquérir la valeur restante avec l'argent restant. Le TCPI est le rendement qu'il faut sur le reste :

$$\text{TCPI} = \frac{\text{BAC} - \text{EV}}{\text{BAC} - \text{AC}}$$

On remplace par les valeurs :

$$\text{TCPI} = \frac{480 - 204}{480 - 222} = \frac{276}{258} \approx 1{,}07$$

On compare au rendement constaté, par quotient :

$$\frac{\text{TCPI}}{\text{CPI}} = \frac{1{,}07}{0{,}92} \approx 1{,}16$$

**Conclusion.** Finir au budget exige un rendement de 1,07, soit 16 % de mieux que le rendement constaté de 0,92 : l'objectif est irréaliste sans décision de gestion.

:::

```python run
bac, ev, ac = 480, 204, 222
cpi = ev / ac
tcpi = (bac - ev) / (bac - ac)
print(f"CPI = {cpi:.2f} ; EAC = {bac / cpi:.0f} k€")
print(f"TCPI = {tcpi:.2f} ; effort = +{(tcpi / cpi - 1) * 100:.0f} %")
```

![Exercice 3 : le plan CPI × SPI place le chantier en (0,92 ; 0,85), en zone coût et délai dégradés ; la colonne de droite calcule EAC = 522 k€ et TCPI = 1,07 et liste les décisions possibles](img/evm-ex3-graphe.svg)

**Sur le graphe.**

- **Position.** Le point orange (0,92 ; 0,85) tombe dans la zone rouge, sous les deux repères à 1,00 : ni le coût ni le délai ne se corrigent seuls.
- **Colonne de droite.** Elle relie la position aux chiffres de décision : EAC ≈ 522 k€ et TCPI = 276/258 ≈ 1,07.
- **Interprétation.** L'écart entre 1,07 et 0,92 est exactement ce que le comité arbitre : combler 16 % d'efficacité par des actions, ou financer ou reporter par une décision de périmètre.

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
