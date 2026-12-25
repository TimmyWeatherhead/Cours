---
id: Timmy-MAT-STA-MCAP-001
titre: MSP et capabilité : piloter la production par les statistiques
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, MSP, capabilité, Cp, Cpk, carte de contrôle, tolérancement]
metiers: [Qualité, Réglage machine, Méthodes, Qualité fournisseurs]
ordre: 6
resume: Une machine ne fait jamais deux pièces identiques. Ce cours apprend à vérifier que ses écarts tiennent dans la tolérance du dessin, avec les indices Cp et Cpk. Il montre aussi comment surveiller le réglage avec une carte de contrôle, pour réagir avant de produire des rebuts.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [estimation et tests (F115)](estimation-tests-hypothese.md), [loi normale et échantillonnage](loi-normale-echantillonnage.md) · **Sert à** : [fiabilité](fiabilite.md), [tolérancement statistique](../fil-7-dimensionnel/chaine-de-cotes-extremes-rss.md), [capabilité du moyen de mesure](../fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) (fil 7), plans de surveillance (BUT) · maîtrise statistique des procédés (MSP) ; en anglais, *statistical process control* (SPC)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Exploiter », niveau 2 (2e année) : « Utiliser les outils permettant d'évaluer les performances » ; le niveau 3, « Mettre en œuvre une amélioration suivant une démarche structurée », relève de la 3e année ; repère : fiches F115 (probabilités et statistiques) et F334 « Qualité - Maintenance » du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

**À la fin de ce cours, vous saurez :**

- calculer $C_p$ et $C_{pk}$, puis dire si une machine est capable (exercices 1 et 4) ;
- calculer les limites d'une carte de contrôle et lire ses points (exercices 2 et 4) ;
- estimer une proportion de pièces hors tolérance (exercices 3 et 7) ;
- borner un réglage qui dérive avec l'usure (exercices 5 et 6) ;
- comparer un recentrage et l'achat d'une machine (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Deux questions de production

<!-- zone-niveau deux-questions : Terminale → BAC+2 -->
::: niveau Terminale
Sur une ligne d'usinage, chaque cote doit rester dans une **tolérance** fixée par le dessin, par exemple entre 24,95 et 25,05 mm. La maîtrise statistique des procédés (MSP) répond à deux questions du responsable de la ligne.

1. **La machine est-elle capable ?** Les cotes changent un peu d'une pièce à l'autre ; leur écart type mesure cette dispersion. Tiennent-elles presque toutes entre 24,95 et 25,05 mm, avec de la marge ? C'est la **capabilité**.
2. **La machine dérive-t-elle ?** L'usure de l'outil ou la chauffe de la machine peuvent déplacer peu à peu la moyenne des cotes. Pour le voir, on suit cette moyenne heure après heure sur un graphique : la **carte de contrôle**.
:::

::: niveau BAC+1
La MSP répond à deux questions que se pose chaque jour le responsable d'une ligne d'usinage, par exemple pour une cote tolérancée 25 ± 0,05 mm.

1. **La machine est-elle capable ?** Sa dispersion naturelle, mesurée par l'écart type $\sigma$ des cotes, tient-elle dans la tolérance du dessin, avec de la marge ? C'est la **capabilité**, jugée avant de lancer la série puis vérifiée régulièrement.
2. **La machine dérive-t-elle ?** L'usure de l'outil ou la chauffe de la broche déplacent-elles le réglage $\mu$ ? C'est la **carte de contrôle**, remplie pendant toute la production.
:::

::: niveau BAC+2
La MSP répond à deux questions que se pose chaque jour le responsable d'une ligne d'usinage.

1. **La machine est-elle capable ?** Sa dispersion naturelle tient-elle dans la tolérance du dessin, avec de la marge ? C'est la **capabilité**, qu'on juge avant de lancer la série et qu'on vérifie régulièrement.
2. **La machine dérive-t-elle ?** Le réglage reste-t-il là où on l'a mis, ou l'usure de l'outil, la chauffe de la broche le déplacent-elles ? C'est la **carte de contrôle**, qu'on remplit pendant toute la production.
:::

::: facile
La maîtrise statistique des procédés pose 2 questions.
1re question : la machine fait-elle assez de bonnes pièces ?
2e question : le réglage de la machine bouge-t-il ?
:::

## La capabilité : la cloche dans la tolérance

<!-- zone-niveau cloche-dans-tolerance : Terminale → BAC+2 -->
::: niveau Terminale
Les cotes produites ont une moyenne $\mu$ (le réglage) et un écart type $\sigma$ (la dispersion). Pour la cote $X$ d'une pièce, l'inégalité de Bienaymé-Tchebychev avec l'écart $3\sigma$ donne :

$$P(|X - \mu| \geq 3\sigma) \leq \frac{\sigma^2}{(3\sigma)^2} = \frac{1}{9} \quad \text{donc} \quad P(|X - \mu| < 3\sigma) \geq \frac{8}{9} \approx 0{,}89$$

En moyenne, au moins 8 pièces sur 9 (≈ 89 %) sont donc à moins de $3\sigma$ du réglage, dans une bande de largeur $6\sigma$.

Pour les cotes usinées, on constate que presque toutes y sont : cette « cloche » s'étudie en BUT.

La capabilité compare la largeur $6\sigma$ à la largeur de la tolérance, l'intervalle de tolérance (IT). Exemple : $\text{IT} = 25{,}05 - 24{,}95 = 0{,}10$ mm et $\sigma = 0{,}012$ mm donnent $6\sigma = 0{,}072$ mm, plus petit que l'IT : la bande peut tenir dans la tolérance. Encore faut-il qu'elle soit **centrée**, sinon elle déborde d'un côté.
:::

::: niveau BAC+1
On a vu au chapitre [loi normale](loi-normale-echantillonnage.md) que presque toutes les pièces (≈ 99,73 %) tombent dans $\mu \pm 3\sigma$, une bande de largeur $6\sigma$. La capabilité compare cette largeur à l'intervalle de tolérance (IT) du dessin.

Exemple : avec $\text{IT} = 0{,}10$ mm et $\sigma = 0{,}012$ mm, $6\sigma = 0{,}072$ mm est plus petit que l'IT : la cloche peut entrer dans la tolérance. Encore faut-il qu'elle soit **centrée** au milieu de l'IT, sinon elle déborde d'un côté.
:::

::: niveau BAC+2
On a vu au chapitre [loi normale](loi-normale-echantillonnage.md) que presque toutes les pièces (≈ 99,73 %) tombent dans $\mu \pm 3\sigma$, une largeur de $6\sigma$. La capabilité compare cette largeur à l'intervalle de tolérance (IT) du dessin. Si $6\sigma$ est plus petit que l'IT, la cloche entre dans la tolérance ; encore faut-il qu'elle soit **centrée**, sinon elle déborde d'un côté.
:::

::: facile
La tolérance est la zone permise par le dessin.
On compare la largeur de la cloche à la tolérance.
La cloche doit tenir dans la tolérance, avec de la marge.
Ce calcul s'appelle la **capabilité**.
:::

## La carte de contrôle : surveiller la moyenne dans le temps

<!-- zone-niveau carte-de-controle : Terminale → BAC+2 -->
::: niveau Terminale
Toutes les heures, on prélève 5 pièces et on reporte la moyenne de leurs cotes sur un graphique. En terminale, on calcule la variance de la moyenne de $n$ variables aléatoires indépendantes de même loi : $\sigma^2 / n$. Son écart type vaut donc $\sigma/\sqrt{n}$ : la moyenne varie moins qu'une pièce seule.

Exemple : $\sigma = 0{,}04$ mm et $n = 5$ donnent un écart type de la moyenne $\sigma/\sqrt{5} \approx 0{,}0179$ mm. On trace deux limites à $\pm 3\sigma/\sqrt{n}$ du réglage 30,00 mm, soit $\approx 29{,}946$ et $\approx 30{,}054$ mm.

Un point qui sort, ou une longue suite de points qui monte, signale une dérive probable : on cherche la cause **avant** de faire des pièces hors tolérance.
:::

::: niveau BAC+1
Toutes les heures, on prélève quelques pièces (souvent $n = 5$) et on reporte leur moyenne $\bar{x}$ sur un graphique. La moyenne d'un échantillon a pour écart type $\sigma/\sqrt{n}$ ([loi normale](loi-normale-echantillonnage.md)). Tant que le réglage et la dispersion ne changent pas, ≈ 99,73 % des points tombent entre deux limites placées à $\pm 3\sigma/\sqrt{n}$ du réglage.

Exemple : $\mu = 30{,}00$ mm, $\sigma = 0{,}04$ mm et $n = 5$ donnent $\sigma/\sqrt{5} \approx 0{,}0179$ mm, donc des limites $\approx 29{,}946$ et $\approx 30{,}054$ mm. Un point qui sort, ou une longue suite de points qui monte, signale une dérive probable : on cherche la cause **avant** de faire des pièces hors tolérance.
:::

::: niveau BAC+2
Toutes les heures, on prélève quelques pièces (souvent 5) et on reporte leur moyenne sur un graphique. Un procédé est **stable** quand son réglage et sa dispersion ne changent pas dans le temps. Les points oscillent alors au hasard entre deux limites calculées à $\pm 3\sigma/\sqrt{n}$.

Un point qui sort, ou une longue suite de points qui monte, signale une dérive probable : on cherche la cause **avant** de faire des pièces hors tolérance.
:::

```mermaid
flowchart TB
    P["Procédé<br/>μ, σ"] --> C["Capabilité :<br/>6σ face à l'IT"]
    C --> CP["Cp : dispersion<br/>seule"]
    C --> CK["Cpk : dispersion<br/>et centrage"]
    P --> K["Carte de contrôle<br/>x̄ chaque heure"]
    K --> S["Points dans les limites,<br/>sans tendance : continuer"]
    K --> A["Point hors limites,<br/>tendance : chercher"]
```

> **À retenir** :
>
> - **Capabilité.** Elle compare les cotes produites à la tolérance : elle juge la dispersion et le centrage.
> - **Carte de contrôle.** Elle compare les moyennes à celles d'un procédé qui n'a pas bougé : elle surveille la stabilité.

::: facile
Chaque heure, on mesure quelques pièces.
On écrit leur moyenne sur un graphique.
Ce graphique est la **carte de contrôle**.
Un point sort des limites : on cherche pourquoi.
:::

# Les formules

## La capabilité potentielle Cp

$$C_p = \frac{\text{IT}}{6\sigma}$$

- $\text{IT}$ : la largeur de la tolérance, égale à $\text{IT}_{\max} - \text{IT}_{\min}$ ;
- $\text{IT}_{\max}$ et $\text{IT}_{\min}$ : ses limites haute et basse, notées aussi $T_s$ et $T_i$ ;
- $\sigma$ : l'écart type des cotes, dans la même unité que $\text{IT}$.

Par exemple, $\text{IT} = 0{,}06$ mm et $\sigma = 0{,}01$ mm donnent $C_p = 0{,}06 / 0{,}06 = 1$.

Dans l'industrie, on demande souvent $C_p \geq 1{,}33$ ([cours de l'université Paul Sabatier](https://www.math.univ-toulouse.fr/~pontier/MSP.pdf), partie « Indice de capabilité Cp »). La tolérance mesure alors au moins $8\sigma$. La valeur à respecter est celle que fixe le client.

Ce seuil de 1,33 vise la **production**. Pour la machine seule, essayée sur une courte durée, l'usage demande souvent 1,67 : voir [Qualifier un moyen de production](../../conception-industrielle/fil-3-acquisition-et-integration/qualifier-moyen-production.md).

**Ce que cela représente.**

- **Données.** Trois cloches de même centre $\mu = 25$ mm dans la même tolérance $25 \pm 0{,}05$ mm, donc $\text{IT} = 0{,}10$ mm ; seul $\sigma$ change.
- **Méthode.** On applique $C_p = \text{IT}/(6\sigma)$ à chaque cloche :

  $$\sigma = 0{,}025 : \ C_p = \frac{0{,}10}{6 \times 0{,}025} \approx 0{,}67$$

  $$6\sigma = 0{,}100 : \ C_p = \frac{0{,}10}{0{,}100} = 1 \qquad 6\sigma = 0{,}075 : \ C_p = \frac{0{,}10}{0{,}075} \approx 1{,}33$$

- **Résultat.** Si $C_p \approx 0{,}67$, rebut de ≈ 4,55 % ; si $C_p = 1$, ≈ 0,27 % ; si $C_p \approx 1{,}33$, ≈ 63 pièces par million.
- **Interprétation.** À gauche la cloche déborde des deux côtés (queues rouges) ; à droite il reste de la marge de chaque côté.

![Trois cloches centrées sur 25 dans la même tolérance 24,95 à 25,05 : Cp ≈ 0,67 (6σ = 0,150, ≈ 4,55 % de rebut), Cp = 1 (6σ = 0,100, ≈ 0,27 %), Cp ≈ 1,33 (6σ = 0,075, ≈ 63 pièces par million)](img/msp-cp.svg)

::: demonstration Ce que dit Cp quand la machine est centrée

**Données.** Une cote $X$ de loi normale, $X \sim \mathcal{N}(\mu \,; \sigma^2)$ ; un intervalle de tolérance de largeur $\text{IT}$, dont le milieu est $\mu$.

**On cherche.** La proportion de pièces conformes en fonction de $C_p$.

**Raisonnement.** Démonstration directe : on compte la demi-tolérance en écarts types, puis on lit l'aire sous la cloche.

**Étape 1, la demi-tolérance en écarts types.** La définition donne $\text{IT} = 6\sigma\,C_p$. Chaque limite est à une demi-tolérance du centre :

$$\frac{\text{IT}}{2} = 3\,C_p\,\sigma$$

**Étape 2, la proportion conforme.** On note $Z$ une variable de loi normale centrée réduite et $\Phi$ sa fonction de répartition : $\Phi(z) = P(Z \leq z)$.

:::: calcul La proportion de pièces conformes
- [3] On standardise les deux limites : elles sont à $-3\,C_p$ et $3\,C_p$ écarts types :

  $$P(\text{conforme}) = P(-3\,C_p \leq Z \leq 3\,C_p)$$

- [4] C'est une différence de deux aires à gauche :

  $$P(\text{conforme}) = \Phi(3\,C_p) - \Phi(-3\,C_p)$$

- [1] Par symétrie, $\Phi(-3\,C_p) = 1 - \Phi(3\,C_p)$ :

  $$P(\text{conforme}) = 2\,\Phi(3\,C_p) - 1$$

::::

**Étape 3, l'exigence.** L'exigence 1,33 est l'arrondi de $\frac{4}{3}$. On multiplie par $6\sigma$, positif :

$$\text{IT} \geq \frac{4}{3} \times 6\,\sigma = 8\,\sigma$$

**Conclusion.** $C_p$ compte combien de fois la dispersion $6\sigma$ tient dans la tolérance ; c'est un nombre sans unité. Si $C_p = 1$, les limites sont à $\pm 3\sigma$ ; à 1,33, elles sont à $\pm 4\sigma$.

**Source.** [Monique Pontier et Virginie Mas-Leroux, *Maîtrise statistique des procédés*, master 2, université Paul Sabatier (Toulouse), 2007-2008, partie « Indice de capabilité Cp »](https://www.math.univ-toulouse.fr/~pontier/MSP.pdf)

:::

## La capabilité réelle Cpk

$$C_{pk} = \min\left(\frac{\text{IT}_{\max} - \mu}{3\sigma} \ ;\ \frac{\mu - \text{IT}_{\min}}{3\sigma}\right)$$

- $\mu$ : le réglage, c'est-à-dire la moyenne des cotes ;
- $\min(a \,; b)$ : le plus petit des deux nombres.

$C_{pk}$ mesure la distance du réglage à la limite **la plus proche**, en unités de $3\sigma$. Par exemple, une limite à 0,020 mm et $\sigma = 0{,}005$ mm donnent $C_{pk} = 0{,}020 / 0{,}015 \approx 1{,}33$.

On a toujours $C_{pk} \leq C_p$, avec égalité quand la machine est centrée. On demande donc le même seuil, souvent 1,33.

**Ce que cela représente.**

- **Données.** L'IT va de $-4\sigma$ à $4\sigma$ ; le réglage est décalé de $1\sigma$ vers le haut.
- **Méthode.** Le réglage est à $4\sigma - 1\sigma = 3\sigma$ de l'IT max (flèche violette) et à $4\sigma + 1\sigma = 5\sigma$ de l'IT min (flèche grise).
- **Résultat.** On obtient :

  $$C_p = \frac{8\sigma}{6\sigma} \approx 1{,}33 \qquad C_{pk} = \min\left(\frac{3\sigma}{3\sigma} \ ;\ \frac{5\sigma}{3\sigma}\right) = \min\left(1 \ ;\ \frac{5}{3}\right) = 1$$

- **Interprétation.** La dispersion convient, mais le réglage est décalé : la queue au-dessus de l'IT max vaut ≈ 0,135 %.

![Cloche de réglage μ = 1σ dans une tolérance de −4σ à 4σ ; flèche violette de 3σ jusqu'à l'IT max (Cpk = 1), flèche grise de 5σ jusqu'à l'IT min (≈ 1,67)](img/msp-cpk.svg)

::: demonstration Cpk ne dépasse jamais Cp

**Données.** $m$ est le milieu de la tolérance, $\text{IT}$ sa largeur ; le réglage $\mu$ est entre les deux limites.

**On cherche.** Le lien entre $C_{pk}$, $C_p$ et le décentrage $|\mu - m|$.

**Raisonnement.** Démonstration directe : on écrit la distance à la limite la plus proche avec le décentrage.

**Étape 1, les deux distances.** Les limites sont $m + \frac{\text{IT}}{2}$ et $m - \frac{\text{IT}}{2}$. Les distances du réglage à chaque limite sont :

$$\text{IT}_{\max} - \mu = \frac{\text{IT}}{2} - (\mu - m) \qquad \mu - \text{IT}_{\min} = \frac{\text{IT}}{2} + (\mu - m)$$

**Étape 2, la plus petite.** L'une retranche l'écart $\mu - m$, l'autre l'ajoute. La plus petite retranche donc sa valeur absolue :

$$\frac{\text{IT}}{2} - |\mu - m|$$

**Étape 3, diviser par $3\sigma$.** On sépare la fraction en deux, et on reconnaît $C_p$ :

$$C_{pk} = \frac{\text{IT}}{6\sigma} - \frac{|\mu - m|}{3\sigma} = C_p - \frac{|\mu - m|}{3\sigma}$$

**Conclusion.** On retranche un nombre positif ou nul : $C_{pk} \leq C_p$, avec égalité si $\mu = m$. Décaler le réglage de $\sigma$ coûte un tiers de point de $C_{pk}$. Les deux indices sont sans unité.

**Source.** [Monique Pontier et Virginie Mas-Leroux, *Maîtrise statistique des procédés*, master 2, université Paul Sabatier (Toulouse), 2007-2008, partie « Autres indices de capabilité », qui donne la relation en exercice](https://www.math.univ-toulouse.fr/~pontier/MSP.pdf)

:::

## Les limites de la carte de contrôle

Pour une carte des moyennes d'échantillons de $n$ pièces :

$$CL = \mu \qquad UCL = \mu + 3\,\frac{\sigma}{\sqrt{n}} \qquad LCL = \mu - 3\,\frac{\sigma}{\sqrt{n}}$$

- $CL$ : la ligne centrale (*center line*) ;
- $UCL$ et $LCL$ : les limites haute et basse de contrôle (*upper* et *lower control limit*) ;
- $n$ : le nombre de pièces de chaque prélèvement.

Par exemple, $\mu = 10{,}00$ mm, $\sigma = 0{,}02$ mm et $n = 4$ donnent $\sigma/\sqrt{n} = 0{,}01$ mm. Les limites sont 9,97 et 10,03 mm.

**Ce que cela représente.**

- **Données.** Un procédé stable : $\mu = 30{,}00$ mm, $\sigma = 0{,}04$ mm, prélèvements de $n = 5$ pièces.
- **Méthode.** L'écart type de la moyenne vaut :

  $$\frac{\sigma}{\sqrt{n}} = \frac{0{,}04}{\sqrt{5}} \approx 0{,}0179 \text{ mm}$$

- **Résultat.** $UCL = 30{,}00 + 3 \times 0{,}0179 \approx 30{,}054$ mm et $LCL \approx 29{,}946$ mm.
- **Interprétation.** La cloche couchée est la loi de $\bar{X}$ : ≈ 99,73 % de son aire est entre les limites. Aucun des vingt points ne sort et aucune tendance n'apparaît : le procédé est dit **sous contrôle**.

![Carte de contrôle de vingt moyennes autour de CL = 30,00, toutes entre LCL ≈ 29,946 et UCL ≈ 30,054 ; à droite, la cloche des moyennes couchée, ≈ 99,73 % entre les limites](img/msp-carte.svg)

::: demonstration Des limites à trois écarts types de la moyenne

**Données.** Des prélèvements de $n$ pièces indépendantes d'un procédé stable $\mathcal{N}(\mu \,; \sigma^2)$ ; leur moyenne $\bar{X}$.

**On cherche.** La probabilité qu'un point sorte des limites alors que rien n'a changé.

**Raisonnement.** Démonstration directe : on part de la loi de la moyenne, puis on standardise les limites.

**Étape 1, la dispersion de la moyenne.** Les variances de pièces indépendantes s'additionnent, et diviser par $n$ divise la variance par $n^2$ :

$$V(\bar{X}) = \frac{n\,\sigma^2}{n^2} = \frac{\sigma^2}{n}$$

L'écart type de la moyenne est donc $\frac{\sigma}{\sqrt{n}}$.

**Étape 2, les limites en écarts types.** $\bar{X}$ est normale, de moyenne $\mu$. On standardise la limite haute :

$$\frac{UCL - \mu}{\sigma / \sqrt{n}} = 3$$

La limite basse est à $-3$, par symétrie.

**Étape 3, la fausse alerte.** Un point sort des limites avec la probabilité :

$$P(|Z| > 3) = 1 - P(-3 \leq Z \leq 3)$$

**Conclusion.** Cette probabilité vaut environ 0,0027. Quand rien n'a changé, on attend 27 fausses alertes pour 10 000 points : un point dehors est rare, il mérite une recherche de cause. $UCL$ et $LCL$ ont l'unité de la cote.

**Source.** [*Process Capability and Alternative SPC Methods*, MIT OpenCourseWare (Massachusetts Institute of Technology), 2008 (en anglais), rappels sur les cartes de contrôle](https://www.ocw.mit.edu/courses/2-830j-control-of-manufacturing-processes-sma-6303-spring-2008/cb5692efa21913d47ae6d639da04edbf_lecture8.pdf)

:::

**Ce que la carte ne voit pas tout de suite.** Un point dans les limites ne prouve pas que rien n'a bougé. Avec $n = 5$, si le réglage se décale de $1\sigma$, un point ne sort que dans ≈ 22 % des cas. Il faut en moyenne ≈ 4,5 prélèvements pour voir ce décalage.

| Symbole | Signification | Remarque |
|---|---|---|
| $\text{IT}$ | largeur de la tolérance, $\text{IT}_{\max} - \text{IT}_{\min}$ | vient du dessin, pas de la machine |
| $C_p$ | capabilité potentielle | ne voit que la dispersion |
| $C_{pk}$ | capabilité réelle | dispersion et centrage ; $C_{pk} \leq C_p$ |
| $\mu$, $\sigma$ | réglage et dispersion du procédé | estimés sur échantillon (F115) |
| $UCL$, $LCL$ | limites de contrôle à $\pm 3\sigma/\sqrt{n}$ | viennent du procédé : ≈ 0,27 % de fausses alertes par point |
| $n$ | taille des prélèvements | souvent 5 pièces |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Moyenne (3e),<br/>écart type (2de)"] --> N["σ/√n (Tle),<br/>loi normale (BUT 1)"]
    N --> E["Estimation,<br/>tests (F115)"]
    E --> M["MSP et<br/>capabilité"]
    M --> T["Tolérancement<br/>statistique"]
    M --> F["Fiabilité :<br/>la même logique<br/>dans le temps"]
```

Ce cours réunit trois cours du fil 4 et ouvre sur le suivant :

- **Moyenne et écart type.** Ils viennent des cours sur les [statistiques descriptives](statistiques-descriptives.md) et sur l'[écart type](ecart-type-dispersion.md).
- **Cloche et $\sigma/\sqrt{n}$.** Ils viennent de la [loi normale](loi-normale-echantillonnage.md).
- **Test.** Il vient de l'[estimation](estimation-tests-hypothese.md) : chaque point de carte teste « le réglage n'a pas bougé » au seuil de ≈ 0,27 %.
- **Suite.** La [fiabilité](fiabilite.md) applique la même démarche à la durée de vie plutôt qu'à la cote.

# Exemple travaillé

**Juger une machine.** Une cote est tolérancée 25 ± 0,05 mm. La machine est stable : elle produit avec $\mu = 25{,}01$ mm et $\sigma = 0{,}012$ mm. On demande un indice d'au moins 1,33. Est-elle capable ?

**Étape 1, la dispersion.** L'IT vaut $25{,}05 - 24{,}95 = 0{,}10$ mm.

$$C_p = \frac{0{,}10}{6 \times 0{,}012} = \frac{0{,}10}{0{,}072} \approx 1{,}39 \geq 1{,}33$$

La dispersion est acceptable.

**Étape 2, le centrage.** On calcule $3\sigma = 0{,}036$ mm, puis les deux distances :

$$\frac{25{,}05 - 25{,}01}{0{,}036} = \frac{0{,}04}{0{,}036} \approx 1{,}11 \qquad \frac{25{,}01 - 24{,}95}{0{,}036} = \frac{0{,}06}{0{,}036} \approx 1{,}67$$

$$C_{pk} \approx \min(1{,}11 \ ;\ 1{,}67) \approx 1{,}11 < 1{,}33$$

La machine est **décentrée** vers le haut.

**Étape 3, la correction.** On décale l'origine programme de −0,01 mm. Le réglage revient à 25,00, à 0,05 mm de chaque limite :

$$C_{pk} = \frac{0{,}05}{0{,}036} \approx 1{,}39 = C_p$$

Corriger le réglage suffit : on garde la machine.

```python run
LOW, HIGH = 24.95, 25.05  # mm
SIGMA = 0.012             # mm


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def cpk(mu):
    return min(HIGH - mu, mu - LOW) / (3 * SIGMA)


cp = (HIGH - LOW) / (6 * SIGMA)
print(f"Cp ≈ {fr(cp)} ; Cpk ≈ {fr(cpk(25.01))}")
print(f"recentrée : Cpk ≈ {fr(cpk(25.00))}")
```

![Cloche bleue réglée sur 25,01 et cloche grise pointillée recentrée sur 25,00, dans la tolérance 24,95 à 25,05 ; flèches de 0,04 ≈ 3,33σ vers l'IT max et de 0,06 = 5σ vers l'IT min](img/msp-graphe-ex.svg)

**Sur le graphe.**

- **Cloche bleue.** La machine réglée sur $\mu = 25{,}01$ : $25{,}05 - 25{,}01 = 0{,}04$ mm $\approx 3{,}33\sigma$ jusqu'à l'IT max (flèche violette), $25{,}01 - 24{,}95 = 0{,}06$ mm $= 5\sigma$ jusqu'à l'IT min (flèche grise).
- **Plus courte flèche.** $C_{pk} = 0{,}04/(3 \times 0{,}012) \approx 1{,}11$.
- **Cloche grise.** La même machine recentrée : même forme, à égale distance des deux limites.
- **Interprétation.** Le décentrage seul explique l'écart entre $C_p \approx 1{,}39$ et $C_{pk} \approx 1{,}11$.

# Pièges classiques

> **Piège classique** : juger une machine sur $C_p$ seul.
>
> - **Copie fautive.** « $C_p \approx 1{,}39$, plus que 1,33, donc la machine est capable. »
> - **Diagnostic.** $C_p$ ne voit pas le réglage. Dans l'exemple travaillé, la machine décentrée fait ≈ 429 pièces trop grandes par million.
> - **Correction.** On calcule aussi $C_{pk} \approx 1{,}11$ : il faut d'abord recentrer.

> **Piège n°2** : confondre limites de **tolérance** et limites de **contrôle**.
>
> - **Copie fautive.** « La moyenne des 5 pièces vaut 25,04 mm, sous 25,05 mm : tout va bien. »
> - **Diagnostic.** La tolérance vient du dessin et porte sur chaque pièce. Une moyenne peut être dans la tolérance alors que des pièces en sortent.
> - **Correction.** On compare une moyenne à $UCL$ et $LCL$, et une pièce à la tolérance.

> **Piège n°3** : calculer une capabilité sur un procédé **instable**.
>
> - **Copie fautive.** « La carte monte depuis ce matin. Je prends toutes les pièces du jour et je calcule $C_{pk}$. »
> - **Diagnostic.** Le réglage change dans la journée : ce $C_{pk}$ ne prévoit pas les pièces de demain.
> - **Correction.** On trouve la cause de la dérive et on la supprime. Ensuite, on mesure la capabilité.

> **Piège n°4** : calculer une capabilité sur trop peu de pièces.
>
> - **Copie fautive.** « Sur 10 pièces, je trouve $C_p = 1{,}33$ : la machine est capable. »
> - **Diagnostic.** Avec 10 pièces, l'intervalle de confiance à 95 % de $C_p$ va de 0,73 à 1,93.
> - **Correction.** On mesure environ 50 pièces ou plus ([manuel du NIST](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm)). À 50, il va de 1,07 à 1,59.

> **Piège n°5** : corriger la machine après chaque pièce.
>
> - **Copie fautive.** « La pièce fait 0,01 mm de trop, donc je baisse le réglage de 0,01 mm. »
> - **Diagnostic.** Si le procédé est stable, l'écart vient du hasard. Le corriger l'ajoute à celui de la pièce suivante : l'écart type est multiplié par $\sqrt{2} \approx 1{,}41$.
> - **Correction.** On ne touche au réglage que si la carte donne un signal.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Capable sur le papier, pas en réalité

**Difficulté : 1/5**

**Énoncé.** Une cote est tolérancée $12 \pm 0{,}02$ mm. La machine est stable ; elle a une dispersion $\sigma = 0{,}004$ mm et elle est réglée à $\mu = 12{,}005$ mm.

1. Calculer $C_p$.
2. Calculer $C_{pk}$.
3. La machine est-elle capable au sens de l'exigence 1,33 ? Que faut-il faire ?

**Solution**

1. **Capabilité potentielle.** $\text{IT} = 0{,}04$ mm et $6\sigma = 0{,}024$ mm : $C_p = 0{,}04 / 0{,}024 \approx 1{,}67$.
2. **Capabilité réelle.** La limite la plus proche est 12,02 mm, à 0,015 mm du réglage : $C_{pk} = 0{,}015 / 0{,}012 = 1{,}25$.
3. **Décision.** $C_p \geq 1{,}33$ mais $C_{pk} < 1{,}33$ : la machine est assez précise mais mal centrée. On la recentre sur 12,000 mm ; alors $C_{pk} = C_p \approx 1{,}67$.

::: demonstration

**Données.** $\text{IT}_{\min} = 11{,}98$ mm ; $\text{IT}_{\max} = 12{,}02$ mm ; $\sigma = 0{,}004$ mm ; $\mu = 12{,}005$ mm.

**On cherche.** $C_p$ et $C_{pk}$, puis l'action à mener.

**Raisonnement.** Démonstration directe : on applique les définitions de $C_p$ et de $C_{pk}$.

**Étape 1, les formules.** $C_p$ compare la tolérance à $6\sigma$ :

$$C_p = \frac{\text{IT}_{\max} - \text{IT}_{\min}}{6\sigma}$$

$C_{pk}$ mesure la distance à la limite la plus proche, en unités de $3\sigma$ :

$$C_{pk} = \min\left(\frac{\text{IT}_{\max} - \mu}{3\sigma} \ ;\ \frac{\mu - \text{IT}_{\min}}{3\sigma}\right)$$

**Étape 2, $C_p$ en nombres.**

$$\frac{12{,}02 - 11{,}98}{6 \times 0{,}004} = \frac{0{,}04}{0{,}024} \approx 1{,}67$$

**Étape 3, $C_{pk}$ en nombres.** On a $3 \times 0{,}004 = 0{,}012$ mm :

$$\frac{12{,}02 - 12{,}005}{0{,}012} = 1{,}25 \qquad \frac{12{,}005 - 11{,}98}{0{,}012} \approx 2{,}08$$

La plus petite valeur est 1,25.

**Étape 4, le recentrage.** Réglée sur 12,000 mm, la machine est à 0,02 mm des deux limites. $C_{pk}$ devient $0{,}02 / 0{,}012 \approx 1{,}67$, comme $C_p$.

**Conclusion.** $C_p \approx 1{,}67$ mais $C_{pk} = 1{,}25 < 1{,}33$ ; un simple recentrage rend la machine capable.

:::

```python run
IT_MIN, IT_MAX = 11.98, 12.02  # mm
SIGMA = 0.004                  # mm
SETTING = 12.005               # mm
REQUIRED = 1.33


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def cpk(mu):
    return min(IT_MAX - mu, mu - IT_MIN) / (3 * SIGMA)

cp = (IT_MAX - IT_MIN) / (6 * SIGMA)
verdict = "oui" if cpk(SETTING) >= REQUIRED else "non"
print(f"Cp ≈ {fr(cp)} ; Cpk = {fr(cpk(SETTING))} ; capable : {verdict}")
centre = (IT_MIN + IT_MAX) / 2
print(f"recentrée sur {fr(centre, 3)} mm : Cpk ≈ {fr(cpk(centre))}")
```

![Exercice 1 : cote 12 ± 0,02 mm (limites rouges 11,98 et 12,02) ; cloche de moyenne μ = 12,005 mm ; distance à la limite haute 0,015 mm, soit Cpk = 1,25 ; distance à la limite basse 0,025 mm (2,08) ; Cp ≈ 1,67](img/msp-cpk-simple.svg)

**Sur le graphe.**

- **Cloche bleue.** Les cotes produites, étroites par rapport à la tolérance : c'est le $C_p$ élevé.
- **Flèche orange.** La cloche est poussée vers 12,02 mm ; il ne reste que 0,015 mm de marge de ce côté.
- **Interprétation.** $C_{pk}$ regarde la marge la plus courte : un recentrage de 0,005 mm suffit à la porter à 0,02 mm.

## Exercice 2 — Lire une carte de contrôle

**Difficulté : 2/5**

Sur une carte des moyennes ($n = 5$, $\mu = 30{,}00$ mm, $\sigma = 0{,}04$ mm), les six derniers prélèvements donnent, en mm : 30,01 · 30,00 · 30,02 · 30,03 · 30,05 · 30,08.

1. Calculer $UCL$ et $LCL$.
2. Quel point déclenche l'action ? Un point précédent donnait-il un avertissement ?

**Solution**

1. **Limites.**

   $$\frac{\sigma}{\sqrt{n}} = \frac{0{,}04}{\sqrt{5}} \approx 0{,}0179 \qquad 3 \times 0{,}0179 \approx 0{,}054$$

   $$UCL \approx 30{,}054 \text{ mm} \qquad LCL \approx 29{,}946 \text{ mm}$$

2. **Lecture.** Le point 6, 30,08, dépasse $UCL$ : c'est le **signal d'action**. On arrête, on cherche la cause et on corrige.

   Le point 5, 30,05, donnait un **avertissement**. Il dépasse la limite de surveillance, à deux écarts types de la moyenne : $\mu + 2\sigma/\sqrt{n} \approx 30{,}036$. Il arrive aussi après trois hausses de suite. Seul, il n'impose pas l'arrêt, mais il invite à regarder l'outil.

::: demonstration

**Données.** Carte des moyennes : $n = 5$, $\mu = 30{,}00$ mm, $\sigma = 0{,}04$ mm ; moyennes 30,01 ; 30,00 ; 30,02 ; 30,03 ; 30,05 ; 30,08 mm.

**On cherche.** Les limites de contrôle et le point qui déclenche l'action.

**Raisonnement.** Démonstration directe : l'écart type de la moyenne donne les limites, puis on compare chaque point.

**Étape 1, les limites.** La moyenne de $n$ pièces a pour écart type $\frac{\sigma}{\sqrt{n}}$. Les limites de contrôle sont à trois écarts types :

$$UCL = \mu + 3\,\frac{\sigma}{\sqrt{n}} \qquad LCL = \mu - 3\,\frac{\sigma}{\sqrt{n}}$$

La limite de surveillance, qui sert d'avertissement, est à deux écarts types, $\mu + 2\,\frac{\sigma}{\sqrt{n}}$.

**Étape 2, l'écart type de la moyenne en nombres.**

$$\frac{0{,}04}{\sqrt{5}} \approx 0{,}0179 \text{ mm}$$

**Étape 3, les limites en nombres.** La haute, puis la basse :

$$30{,}00 + 3 \times 0{,}0179 \approx 30{,}054 \text{ mm} \qquad 30{,}00 - 3 \times 0{,}0179 \approx 29{,}946 \text{ mm}$$

**Étape 4, les points.** Seul 30,08 dépasse la limite haute. Le point 5, à 30,05, dépasse déjà la limite de surveillance, environ 30,036 mm, après trois hausses de suite.

**Conclusion.** $UCL \approx 30{,}054$ mm et $LCL \approx 29{,}946$ mm ; le point 6 impose l'action. Le point 5 donnait un avertissement.

:::

```python run
MU, SIGMA, N = 30.00, 0.04, 5
means = [30.01, 30.00, 30.02, 30.03, 30.05, 30.08]


def fr(value):
    return f"{value:.3f}".replace(".", ",")


step = SIGMA / N ** 0.5
low, high = MU - 3 * step, MU + 3 * step
outside = [i for i, x in enumerate(means, 1) if not low <= x <= high]
print(f"UCL ≈ {fr(high)} ; LCL ≈ {fr(low)}")
print(f"surveillance : ≈ {fr(MU + 2 * step)}")
print(f"points hors limites : {outside}")
```

![Carte de six moyennes : CL = 30,00, UCL ≈ 30,054, LCL ≈ 29,946, zone jaune entre ≈ 30,036 et ≈ 30,054 ; le point 5 (30,05) est orange dans la zone jaune, le point 6 (30,08) rouge au-dessus de UCL](img/msp-graphe-ex1.svg)

**Sur le graphe.**

- **Points 1 à 4.** Ils restent près de la ligne centrale.
- **Point 5.** Il entre dans la zone jaune de surveillance.
- **Point 6.** Il sort au-dessus du trait rouge : $30{,}08 > UCL \approx 30{,}054$.
- **Interprétation.** Le point 6 suffit pour agir. La montée des points précédents aide à trouver la cause : elle fait penser à une usure.

## Exercice 3 — Chiffrer un décentrage en pièces par million

**Difficulté : 3/5**

On reprend la machine de l'exemple : 25 ± 0,05 mm, $\sigma = 0{,}012$ mm. Les cotes suivent une loi normale. Une pièce par million se note 1 ppm.

1. Réglée sur 25,01 mm, quelle proportion de pièces dépasse 25,05 ? Passe sous 24,95 ?
2. Même question après recentrage sur 25,00.

**Solution**

1. **Réglée sur 25,01.**

   $$z_{\text{haut}} = \frac{25{,}05 - 25{,}01}{0{,}012} = \frac{10}{3} \approx 3{,}33 \qquad P\left(Z > \frac{10}{3}\right) \approx 0{,}000429$$

   soit ≈ 429 pièces trop grandes par million (ppm).

   $$z_{\text{bas}} = \frac{24{,}95 - 25{,}01}{0{,}012} = -5 \qquad P(Z < -5) \approx 0{,}0000003$$

   soit ≈ 0,3 ppm : négligeable.

2. **Recentrée sur 25,00.** Les deux limites sont à

   $$z = \frac{0{,}05}{0{,}012} = \frac{25}{6} \approx 4{,}17 \qquad 2 \times P\left(Z > \frac{25}{6}\right) \approx 0{,}000031$$

   soit ≈ 31 ppm en tout (≈ 15,5 ppm de chaque côté). Corriger le réglage de 0,01 mm divise les rebuts par ≈ 14.

```python run
from statistics import NormalDist


def ppm(share):
    return f"{share * 1e6:.1f}".replace(".", ",")


for name, mu in (("25,01", 25.01), ("25,00", 25.00)):
    law = NormalDist(mu, 0.012)
    above, below = 1 - law.cdf(25.05), law.cdf(24.95)
    print(f"μ = {name} : trop grandes ≈ {ppm(above)} ppm,")
    print(f"  trop petites ≈ {ppm(below)} ppm")
```

::: demonstration

**Données.** Tolérance $25 \pm 0{,}05$ mm ; $X \sim \mathcal{N}(\mu \,; 0{,}012^2)$ ; réglage $\mu = 25{,}01$ puis $\mu = 25{,}00$ mm.

**On cherche.** Les proportions de pièces hors tolérance, en pièces par million (ppm).

**Raisonnement.** Démonstration directe : on standardise les deux limites pour un réglage quelconque, puis on remplace par les deux réglages.

**Étape 1, les deux rebuts.** On note $a$ et $b$ les limites de tolérance. Les pièces trop grandes et trop petites ont pour proportions :

$$P(X > b) = 1 - \Phi\left(\frac{b - \mu}{\sigma}\right) \qquad P(X < a) = \Phi\left(\frac{a - \mu}{\sigma}\right)$$

**Étape 2, le réglage centré.** Si $\mu$ est au milieu, avec une demi-tolérance $h$, les deux proportions sont égales par symétrie. Le rebut total vaut :

$$P(\text{rebut}) = 2\left(1 - \Phi\left(\frac{h}{\sigma}\right)\right)$$

**Étape 3, le réglage à 25,01 mm en nombres.** La limite haute est à :

$$\frac{25{,}05 - 25{,}01}{0{,}012} = \frac{10}{3} \approx 3{,}33$$

L'aire au-delà de $10/3$ vaut environ 0,000429, soit 429 ppm. La limite basse est à $-5$ écarts types : environ $3 \times 10^{-7}$, soit 0,3 ppm.

**Étape 4, le réglage à 25,00 mm en nombres.** Les deux limites sont à :

$$\frac{0{,}05}{0{,}012} = \frac{25}{6} \approx 4{,}17$$

L'aire des deux queues, au-delà de $\pm 25/6$, vaut environ 0,000031, soit 31 ppm.

**Conclusion.** Réglée sur 25,01 mm, la machine donne ≈ 429 ppm au-dessus et ≈ 0,3 ppm en dessous ; recentrée, ≈ 31 ppm en tout, environ 14 fois moins.

:::

```python run
from statistics import NormalDist

before = 1 - NormalDist(25.01, 0.012).cdf(25.05)
after = 2 * (1 - NormalDist(25.00, 0.012).cdf(25.05))
print(f"avant : ≈ {before * 1e6:.0f} ppm ; après : ≈ {after * 1e6:.0f} ppm")
print(f"rapport ≈ {before / after:.0f}")
```

![Zoom sur la queue haute de 25,045 à 25,07 mm, densité de 0 à 0,6 : réglée sur 25,01, hauteur ≈ 0,129 en 25,05 et aire rouge de ≈ 429 ppm ; recentrée, hauteur ≈ 0,006 et ≈ 15 ppm au-dessus (≈ 31 ppm avec les deux côtés)](img/msp-graphe-ex2.svg)

**Sur le graphe.**

- **Fenêtre.** Les deux panneaux zooment sur la queue haute, autour de l'IT max ; la cloche entière monterait à ≈ 33, hors du cadre.
- **À gauche.** Réglée sur 25,01, la courbe arrive encore haut sur la limite : $f(25{,}05) \approx 0{,}129$, aire rouge de ≈ 429 ppm.
- **À droite.** Recentrée, la courbe est presque à zéro : $f(25{,}05) \approx 0{,}006$, aire de ≈ 15,5 ppm au-dessus de 25,05. La queue basse en ajoute autant : ≈ 31 ppm en tout.
- **Interprétation.** $429/15{,}5 \approx 28$ : recentrer divise par environ vingt-huit les pièces trop grandes, et $429/31 \approx 14$ : par environ quatorze l'ensemble des rebuts.

## Exercice 4 — Estimer la capabilité à partir d'une carte

**Difficulté : 3/5**

**Énoncé.** Une cote est tolérancée $50 \pm 0{,}04$ mm. On a relevé 25 échantillons de 5 pièces ; la carte ne montre aucun signal. La moyenne des moyennes vaut $\bar{\bar{x}} = 50{,}003$ mm, et la moyenne des étendues $\bar{R} = 0{,}0186$ mm. L'étendue d'un échantillon est sa plus grande cote moins sa plus petite.

Pour des échantillons de 5 pièces, on estime l'écart type par $\hat{\sigma} = \bar{R} / d_2$, où $d_2 = 2{,}326$ se lit dans une table. Le chapeau de $\hat{\sigma}$ signale une estimation. On demande des indices d'au moins 1,33.

1. Estimer $\sigma$.
2. Calculer $C_p$ et $C_{pk}$. La machine est-elle capable ?
3. Calculer les limites de la carte des moyennes pour la suite de la production.

**Solution**

1. **Écart type.** $\hat{\sigma} = 0{,}0186 / 2{,}326 \approx 0{,}0080$ mm.
2. **Capabilités.** $C_p = 0{,}08 / (6 \times 0{,}0080) \approx 1{,}67$. La limite la plus proche est 50,04 mm, à 0,037 mm : $C_{pk} = 0{,}037 / 0{,}024 \approx 1{,}54$. Les deux estimations dépassent 1,33 : on juge la machine capable.
3. **Limites.** $3\hat{\sigma} / \sqrt{5} \approx 0{,}0107$ mm : $UCL \approx 50{,}0137$ mm et $LCL \approx 49{,}9923$ mm.

::: demonstration

**Données.** Tolérance de 49,96 à 50,04 mm ; 25 échantillons de $n = 5$ pièces ; $\bar{\bar{x}} = 50{,}003$ mm ; $\bar{R} = 0{,}0186$ mm ; $d_2 = 2{,}326$.

**On cherche.** $\hat{\sigma}$, $C_p$, $C_{pk}$ et les limites de la carte des moyennes.

**Raisonnement.** Démonstration directe : estimation de $\sigma$ par l'étendue moyenne, puis application des formules de capabilité et des limites de contrôle.

**Étape 1, l'écart type.** Pour une loi normale, l'étendue d'un échantillon de 5 pièces vaut en moyenne $d_2$ écarts types :

$$\hat{\sigma} = \frac{\bar{R}}{d_2}$$

**Étape 2, les capabilités.** On note $e$ la distance du réglage $\bar{\bar{x}}$ à la limite la plus proche :

$$C_p = \frac{\text{IT}}{6\hat{\sigma}} \qquad C_{pk} = \frac{e}{3\hat{\sigma}}$$

**Étape 3, les limites de la carte.** Elles sont à trois écarts types de la moyenne :

$$UCL = \bar{\bar{x}} + 3\,\frac{\hat{\sigma}}{\sqrt{n}} \qquad LCL = \bar{\bar{x}} - 3\,\frac{\hat{\sigma}}{\sqrt{n}}$$

**Étape 4, l'écart type en nombres.**

$$\frac{0{,}0186}{2{,}326} \approx 0{,}0080 \text{ mm}$$

**Étape 5, les capabilités en nombres.** L'intervalle de tolérance vaut 0,08 mm. La limite haute est la plus proche, à $50{,}04 - 50{,}003 = 0{,}037$ mm, contre 0,043 mm en bas :

$$\frac{0{,}08}{6 \times 0{,}0080} \approx 1{,}67 \qquad \frac{0{,}037}{0{,}024} \approx 1{,}54$$

**Étape 6, les limites en nombres.** L'écart type d'une moyenne de 5 pièces vaut $0{,}0080 / \sqrt{5} \approx 0{,}00358$ mm :

$$50{,}003 + 3 \times 0{,}00358 \approx 50{,}0137 \qquad 50{,}003 - 3 \times 0{,}00358 \approx 49{,}9923$$

**Conclusion.** $\hat{\sigma} \approx 0{,}0080$ mm, $C_p \approx 1{,}67$ et $C_{pk} \approx 1{,}54$ : la machine est capable ; on surveille la suite avec $LCL \approx 49{,}9923$ mm et $UCL \approx 50{,}0137$ mm.

:::

```python run
from math import sqrt

IT_MIN, IT_MAX = 49.96, 50.04  # mm
GRAND_MEAN = 50.003            # mm
MEAN_RANGE = 0.0186            # mm
D2 = 2.326                     # constant for samples of 5
N = 5


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")

sigma = MEAN_RANGE / D2
cp = (IT_MAX - IT_MIN) / (6 * sigma)
cpk = min(IT_MAX - GRAND_MEAN, GRAND_MEAN - IT_MIN) / (3 * sigma)
half = 3 * sigma / sqrt(N)
print(f"σ ≈ {fr(sigma)} mm ; Cp ≈ {fr(cp, 2)} ; Cpk ≈ {fr(cpk, 2)}")
print(f"LCL ≈ {fr(GRAND_MEAN - half)} mm")
print(f"UCL ≈ {fr(GRAND_MEAN + half)} mm")
```

![Exercice 4 : cloche estimée de moyenne x̄ = 50,003 mm et σ ≈ 0,0080 mm dans la tolérance 50 ± 0,04 mm (limites 49,96 et 50,04) ; 3σ ≈ 0,024 mm ; distances aux limites 0,037 mm (Cpk ≈ 1,54) et 0,043 mm ; Cp ≈ 1,67](img/msp-estimation.svg)

**Sur le graphe.**

- **Cloche bleue.** Elle est tracée avec la moyenne et l'écart type estimés ; la partie colorée couvre $\pm 3\hat{\sigma}$.
- **Flèches.** La marge la plus courte, 0,037 mm vers 50,04, vaut plus de 1,5 fois $3\hat{\sigma}$.
- **Interprétation.** L'étendue, facile à calculer à l'atelier, donne une estimation de $\sigma$.

**Limite de la méthode.** L'étendue mesure la dispersion à l'intérieur de chaque échantillon. Si le réglage bouge d'un échantillon à l'autre, la production entière est plus dispersée.

## Exercice 5 — Jusqu'où peut-on laisser dériver le réglage ?

**Difficulté : 4/5**

**Énoncé.** Une cote est tolérancée $25 \pm 0{,}05$ mm, et la machine a une dispersion $\sigma = 0{,}010$ mm. Les cotes suivent une loi normale. On note $\delta$ le décentrage du réglage : $\mu = 25 + \delta$, en mm, avec $|\delta| \leq 0{,}05$.

1. Calculer $C_p$. Exprimer $C_{pk}$ en fonction de $\delta$.
2. Pour quels décentrages a-t-on $C_{pk} \geq 4/3$ ?
3. Au décentrage limite, combien de pièces par million sortent de la tolérance ?
4. L'usure fait dériver le réglage jusqu'à 0,015 mm entre deux contrôles. Quel écart type faudrait-il pour garder $C_{pk} \geq 4/3$ ?

**Solution**

1. **Capabilités.** $C_p = 0{,}10 / 0{,}06 \approx 1{,}67$. La limite la plus proche est à $0{,}05 - |\delta|$, donc $C_{pk} = (0{,}05 - |\delta|) / 0{,}03$.
2. **Décentrage permis.** $C_{pk} \geq 4/3$ équivaut à $0{,}05 - |\delta| \geq 0{,}04$, soit $|\delta| \leq 0{,}010$ mm.
3. **Rebut au décentrage limite.** La limite proche est à $4\sigma$, la limite lointaine à $6\sigma$ : $P(Z > 4) + P(Z > 6) \approx 32$ pièces par million.
4. **Écart type nécessaire.** Il faut $0{,}05 - 0{,}015 \geq 4\sigma$, soit $\sigma \leq 0{,}00875$ mm.

::: demonstration

**Données.** Tolérance $25 \pm 0{,}05$ mm ; $\sigma = 0{,}010$ mm ; réglage $\mu = 25 + \delta$ ; seuil $C_{pk} \geq 4/3$ ; dérive maximale de 0,015 mm.

**On cherche.** $C_p$, l'expression de $C_{pk}(\delta)$, le décentrage permis, le rebut au décentrage limite, puis l'écart type nécessaire.

**Raisonnement.** Démonstration directe : on écrit $C_{pk}$ en fonction de $\delta$, on résout l'inéquation, puis on lit les queues de la loi normale.

**Étape 1, les capabilités.** On note $h$ la demi-tolérance. La limite la plus proche est à $h - |\delta|$ du réglage :

$$C_p = \frac{h}{3\sigma} \qquad C_{pk}(\delta) = \frac{h - |\delta|}{3\sigma}$$

**Étape 2, le décentrage permis.** On note $c$ la capabilité exigée.

:::: calcul Le décentrage maximal
- [3] On veut :

  $$\frac{h - |\delta|}{3\sigma} \geq c$$

- [4] On multiplie les deux membres par $3\sigma$, qui est positif :

  $$h - |\delta| \geq 3\,c\,\sigma$$

- [1] On ajoute $|\delta|$ et on retranche $3\,c\,\sigma$ aux deux membres :

  $$|\delta| \leq h - 3\,c\,\sigma$$

::::

**Étape 3, l'écart type nécessaire.** La même inéquation se résout en $\sigma$, pour un décentrage donné. On divise par $3\,c$, positif :

$$\sigma \leq \frac{h - |\delta|}{3\,c}$$

**Étape 4, les capabilités en nombres.** On a $3 \times 0{,}010 = 0{,}03$ mm :

$$\frac{0{,}05}{0{,}03} \approx 1{,}67$$

Et $C_{pk}(\delta) = \frac{0{,}05 - |\delta|}{0{,}03}$.

**Étape 5, le décentrage en nombres.** Avec l'exigence $\frac{4}{3}$, le produit $3\,c\,\sigma$ vaut 0,04 mm :

$$0{,}05 - 0{,}04 = 0{,}010 \text{ mm}$$

**Étape 6, le rebut en nombres.** Au décentrage limite, la limite haute est à 4 écarts types et la basse à 6. Les queues valent $31{,}7 \times 10^{-6}$ et $0{,}001 \times 10^{-6}$ environ, soit 32 pièces par million en tout.

**Étape 7, l'écart type en nombres.** Pour une dérive de 0,015 mm, et $3\,c = 4$ :

$$\frac{0{,}05 - 0{,}015}{4} = 0{,}00875 \text{ mm}$$

**Conclusion.** $C_p \approx 1{,}67$ ; le réglage peut s'écarter de 0,010 mm au plus, et le rebut est alors d'environ 32 ppm. Pour tolérer une dérive de 0,015 mm, il faudrait $\sigma \leq 0{,}00875$ mm.

:::

```python run
from statistics import NormalDist

HALF_TOL = 0.05   # mm
SIGMA = 0.010     # mm
REQUIRED = 4 / 3
DRIFT = 0.015     # mm


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


def tail(sigmas):
    return 1 - NormalDist().cdf(sigmas)


shift = HALF_TOL - 3 * SIGMA * REQUIRED
near, far = (HALF_TOL - shift) / SIGMA, (HALF_TOL + shift) / SIGMA
print(f"Cp ≈ {fr(HALF_TOL / (3 * SIGMA), 2)}")
print(f"décentrage permis : ± {fr(shift)} mm")
print(f"limites à {near:.0f} σ et {far:.0f} σ")
print(f"rebut ≈ {(tail(near) + tail(far)) * 1e6:.0f} ppm")
largest = (HALF_TOL - DRIFT) / (3 * REQUIRED)
print(f"σ maximal avec la dérive : {fr(largest, 5)} mm")
```

![Exercice 5 : Cpk = (0,05 − |δ|) / 0,03 en fonction du décentrage δ, de −0,05 à 0,05 mm, pour σ = 0,010 mm ; Cp ≈ 1,67 au centre ; la droite du seuil 1,33 coupe le toit en δ = −0,010 et δ = 0,010](img/msp-decentrage.svg)

**Sur le graphe.**

- **Toit bleu.** $C_{pk}$ vaut $C_p \approx 1{,}67$ au centre et baisse linéairement quand le réglage s'écarte.
- **Ligne rouge.** Le seuil 1,33 coupe le toit à $\pm 0{,}010$ mm.
- **Segment vert.** La plage des réglages permis : 0,02 mm de large en tout.
- **Interprétation.** Un $C_p$ plus grand que l'exigence laisse une marge de réglage. L'usure la consomme entre deux contrôles.

## Exercice 6 — Régler en tenant compte de l'usure

**Difficulté : 4/5**

**Énoncé.** Une cote est tolérancée 40 ± 0,03 mm. Le procédé a une dispersion $\sigma = 0{,}005$ mm, mais l'usure de l'outil fait grossir la cote de 0,002 mm toutes les 100 pièces. On exige $C_{pk} \geq 1{,}33$ en permanence ; on prendra $4/3$ pour le calcul. Ici, $\sigma$ mesure la dispersion de pièces voisines, sans l'usure.

1. Calculer $C_p$.
2. Entre quelles valeurs le réglage $\mu$ doit-il rester ?
3. Si l'on règle l'outil neuf au centre, 40,00 mm, au bout de combien de pièces faut-il le changer ? Et si on le règle à 39,99 mm ?

![Tournage d'une cote de 40 ± 0,03 mm, soit de 39,97 à 40,03 mm. L'outil s'use et la cote grossit de 0,002 mm toutes les 100 pièces ; dispersion σ = 0,005 mm ; on exige Cpk ≥ 1,33 en permanence](img/msp-pivot.svg)

**Solution**

1. **Capabilité potentielle.**

   $$C_p = \frac{0{,}06}{6 \times 0{,}005} = \frac{0{,}06}{0{,}03} = 2$$

2. **Zone de réglage.** $C_{pk} \geq 1{,}33$ exige que le réglage soit à au moins $\frac{4}{3} \times 3\sigma$ de chaque limite :

   $$\frac{4}{3} \times 3 \times 0{,}005 = 4 \times 0{,}005 = 0{,}020 \text{ mm}$$

   $$40{,}03 - 0{,}020 = 40{,}01 \qquad 39{,}97 + 0{,}020 = 39{,}99$$

   Le réglage doit rester entre 39,99 et 40,01 mm.

3. **Nombre de pièces par outil.** L'usure ajoute $0{,}002/100 = 0{,}00002$ mm par pièce.

   $$\text{départ à } 40{,}00 : \frac{40{,}01 - 40{,}00}{0{,}00002} = 500 \text{ pièces}$$

   $$\text{départ à } 39{,}99 : \frac{40{,}01 - 39{,}99}{0{,}00002} = 1000 \text{ pièces}$$

   En réglant l'outil neuf en bas de la zone, on utilise toute la zone pendant l'usure.

```python run
SIGMA = 0.005             # mm
DRIFT = 0.002 / 100       # mm per part
low, high = 39.97 + 4 * SIGMA, 40.03 - 4 * SIGMA


def fr(value):
    return f"{value:.2f}".replace(".", ",")


print(f"Cp = {fr(0.06 / (6 * SIGMA))}")
print(f"zone de réglage : [{fr(low)} ; {fr(high)}] mm")
for start in (40.00, low):
    parts = round((high - start) / DRIFT)
    print(f"départ {fr(start)} : changer après {parts} pièces")
```

::: demonstration

**Données.** Tolérance $40 \pm 0{,}03$ mm ; $\sigma = 0{,}005$ mm ; dérive de 0,002 mm pour 100 pièces ; exigence $C_{pk} \geq \frac{4}{3}$.

**On cherche.** $C_p$, la zone de réglage, et le nombre de pièces avant changement d'outil.

**Raisonnement.** Démonstration directe : la définition de $C_{pk}$ donne la zone de réglage, puis la dérive donne le nombre de pièces.

**Étape 1, la capabilité potentielle.** On compare la tolérance à $6\sigma$ :

$$C_p = \frac{\text{IT}}{6\sigma}$$

**Étape 2, la zone de réglage.** On note $c$ la capabilité exigée. Chaque distance à une limite doit valoir au moins $3\,c\,\sigma$ :

$$\text{IT}_{\min} + 3\,c\,\sigma \leq \mu \leq \text{IT}_{\max} - 3\,c\,\sigma$$

**Étape 3, le nombre de pièces.** On note $r$ la dérive par pièce, $\mu_d$ le réglage de départ et $\mu_f$ la borne haute de la zone :

$$N = \frac{\mu_f - \mu_d}{r}$$

**Étape 4, la capabilité en nombres.**

$$\frac{0{,}06}{6 \times 0{,}005} = \frac{0{,}06}{0{,}03} = 2$$

**Étape 5, la zone en nombres.** Avec l'exigence $\frac{4}{3}$, la distance minimale vaut $4 \times 0{,}005 = 0{,}020$ mm. Le réglage reste donc entre $39{,}97 + 0{,}02 = 39{,}99$ mm et $40{,}03 - 0{,}02 = 40{,}01$ mm.

**Étape 6, les pièces en nombres.** La dérive vaut 0,00002 mm par pièce. Depuis 40,00 mm, puis depuis 39,99 mm :

$$\frac{40{,}01 - 40{,}00}{0{,}00002} = 500 \qquad \frac{40{,}01 - 39{,}99}{0{,}00002} = 1\,000$$

**Conclusion.** $C_p = 2$ ; le réglage doit rester entre 39,99 et 40,01 mm ; réglé à 39,99 mm, l'outil tient 1 000 pièces au lieu de 500.

:::

![1. Réglage μ en fonction du nombre de pièces : départ à 39,99 (bleu) jusqu'à 40,01 en 1000 pièces, bande μ ± 3σ des pièces bleue, zone verte de 39,99 à 40,01, tolérance 39,97 à 40,03 ; départ à 40,00 en gris pointillé, 40,01 dès 500 pièces. 2. Cpk : de ≈ 1,33 à 2 (500 pièces) puis ≈ 1,33 à 1000 pièces ; départ 40,00 : de 2 à ≈ 1,33 en 500 pièces](img/msp-graphe-ex3.svg)

**Sur le graphe.**

- **Droite bleue.** Le réglage $\mu$, qui monte avec l'usure ; la bande bleue $\mu \pm 3\sigma$ contient ≈ 99,73 % des pièces et reste entre les traits rouges de la tolérance.
- **Zone verte.** Partie de 39,99, la droite la traverse en 1000 pièces ; partie du centre (gris), elle en sort dès 500.
- **Courbe $C_{pk}$.** La bleue part de 1,33, monte à 2 au centre, puis redescend à 1,33 à 1000 pièces. La grise tombe à 1,33 dès 500 pièces.
- **Interprétation.** Régler au bas de la zone double le nombre de pièces usinées avec chaque outil.

**Décision : on règle chaque outil neuf à 39,99 mm et on le change toutes les 1000 pièces.** On garde ainsi $C_{pk} \geq 1{,}33$ deux fois plus longtemps qu'avec un réglage au centre.

**Surveiller une dérive prévue.** Une carte à limites fixes sonnerait avant les 1000 pièces. Avec $n = 5$, ses limites seraient à ≈ 0,007 mm du départ, alors que le réglage monte de 0,020 mm. On trace donc une ligne centrale et des limites qui montent de 0,002 mm toutes les 100 pièces.

## Exercice 7 — Recentrer ou acheter une machine plus précise ? (exercice pivot : investissement)

**Difficulté : 5/5**

**Énoncé.** Un atelier usine 200 000 axes par an, de cote $40 \pm 0{,}03$ mm. Chaque axe hors tolérance coûte 3,50 €. La machine actuelle a une dispersion $\sigma = 0{,}012$ mm et elle est réglée à 40,004 mm.

Un fournisseur propose une machine de dispersion $\sigma = 0{,}006$ mm, pour 30 000 €. La production doit augmenter de 5 % par an. Les cotes suivent des lois normales et le coût d'un rebut ne change pas.

![Exercice 7, les deux machines : tolérance 40 ± 0,03 mm (limites 39,97 et 40,03) ; machine actuelle (bleu) : σ = 0,012, μ = 40,004 : ses queues débordent des deux côtés ; machine proposée (vert) centrée, σ = 0,006, entièrement dans la tolérance](img/msp-machines.svg)

**Rappel.** La [loi normale](loi-normale-echantillonnage.md) : si $X \sim \mathcal{N}(\mu \,; \sigma^2)$, alors $P(X > b) = P\big(Z > (b - \mu) / \sigma\big)$, avec $Z \sim \mathcal{N}(0 \,; 1)$.

**Rappel.** Les [suites géométriques](../fil-1-linearite/suites-limites.md) : si $u_{k+1} = r\,u_k$ avec $r \neq 1$, la somme des $k$ premiers termes est

$$u_0 + u_1 + \cdots + u_{k-1} = u_0\,\frac{r^k - 1}{r - 1}$$

1. Calculer $C_p$ et $C_{pk}$ de la machine actuelle, puis sa proportion d'axes hors tolérance.
2. On la recentre sur 40,000 mm. Que deviennent $C_{pk}$ et le rebut ? Le recentrage suffit-il ?
3. Calculer le rebut de la nouvelle machine, centrée, puis l'économie de la première année par rapport à la machine actuelle recentrée.
4. Avec une production qui croît de 5 % par an, l'économie suit une suite géométrique. Au bout de combien d'années l'investissement est-il remboursé ?

**Solution**

1. **Machine actuelle.** $C_p = 0{,}06 / 0{,}072 \approx 0{,}83$ et $C_{pk} = 0{,}026 / 0{,}036 \approx 0{,}72$. Les limites sont à $-2{,}83\sigma$ et $+2{,}17\sigma$ : rebut $\approx 0{,}0023 + 0{,}0151 = 0{,}0174$, soit 1,74 %.
2. **Recentrage.** $C_{pk} = C_p \approx 0{,}83$ ; les limites sont à $\pm 2{,}5\sigma$ : rebut $\approx 1{,}24$ %. C'est mieux, mais la machine reste non capable.
3. **Nouvelle machine.** $C_p \approx 1{,}67$ et les limites sont à $\pm 5\sigma$ : moins d'un axe par million. L'économie de la première année vaut $200\,000 \times 0{,}012419 \times 3{,}50 \approx 8\,693$ €.
4. **Retour sur investissement.** Les économies cumulées valent $8\,693 \times (1{,}05^k - 1) / 0{,}05$ : 27 405 € après 3 ans, 37 468 € après 4 ans. La machine est remboursée pendant la quatrième année.

::: demonstration

**Données.** La tolérance va de 39,97 à 40,03 mm.

- Machine actuelle : $\sigma = 0{,}012$ mm et $\mu = 40{,}004$ mm.
- Machine proposée : $\sigma = 0{,}006$ mm, 30 000 €.
- Production : 200 000 axes la première année, puis +5 % par an ; 3,50 € par axe hors tolérance.

**On cherche.** Les capabilités et les rebuts des trois situations, l'économie annuelle, puis l'année où les économies cumulées dépassent 30 000 €.

**Raisonnement.** Démonstration directe : standardisation des limites, lecture des queues de la loi normale, puis somme des termes d'une suite géométrique et résolution par le logarithme.

**Étape 1, les capabilités.** On note $a$ et $b$ les limites de tolérance :

$$C_p = \frac{b - a}{6\sigma} \qquad C_{pk} = \min\left(\frac{b - \mu}{3\sigma} \ ;\ \frac{\mu - a}{3\sigma}\right)$$

**Étape 2, le rebut.** On standardise chaque limite et on additionne les deux queues :

$$q = P\left(Z > \frac{b - \mu}{\sigma}\right) + P\left(Z < \frac{a - \mu}{\sigma}\right)$$

**Étape 3, l'économie.** On fabrique $N$ axes la première année ; chaque rebut coûte $w$. Passer du rebut $q$ au rebut $q'$ économise :

$$G = N\,(q - q')\,w$$

La production, donc l'économie, est multipliée par $r$ chaque année. Après $k$ années, la somme géométrique vaut :

$$S_k = G \times \frac{r^k - 1}{r - 1}$$

**Étape 4, l'année du remboursement.** On cherche le premier $k$ pour lequel $S_k$ atteint le prix $I$ de la machine.

:::: calcul Le nombre d'années
- [3] On écrit la condition :

  $$G \times \frac{r^k - 1}{r - 1} \geq I$$

- [4] On multiplie par $r - 1$ et on divise par $G$, positifs, puis on ajoute 1 :

  $$r^k \geq 1 + \frac{I\,(r - 1)}{G}$$

- [1] La fonction $\ln$ est croissante, et $\ln r$ est positif car $r > 1$ :

  $$k \geq \frac{1}{\ln r}\,\ln\left(1 + \frac{I\,(r - 1)}{G}\right)$$

::::

**Étape 5, la machine actuelle en nombres.** On a $6\sigma = 0{,}072$ mm et $3\sigma = 0{,}036$ mm. La limite la plus proche est la haute :

$$\frac{0{,}06}{0{,}072} \approx 0{,}83 \qquad \frac{40{,}03 - 40{,}004}{0{,}036} \approx 0{,}72$$

Les limites sont à 2,17 et $-2{,}83$ écarts types. Le rebut vaut :

$$0{,}0151 + 0{,}0023 = 0{,}0174$$

**Étape 6, le recentrage en nombres.** Réglée sur 40,000 mm, la machine a ses limites à $\pm 2{,}5$ écarts types :

$$2 \times 0{,}00621 = 0{,}0124$$

Sa capabilité réelle monte à 0,83, toujours sous 1,33 : la dispersion seule est trop grande.

**Étape 7, la nouvelle machine en nombres.** Ses limites sont à $\pm 0{,}03 / 0{,}006 = \pm 5$ écarts types : son $C_{pk}$ vaut 1,67 et son rebut $5{,}7 \times 10^{-7}$. Par rapport à la machine recentrée, elle économise la première année :

$$200\,000 \times (0{,}012419 - 0{,}0000006) \times 3{,}50 \approx 8\,693 \text{ €}$$

**Étape 8, le remboursement en nombres.**

$$1 + \frac{30\,000 \times 0{,}05}{8\,693} \approx 1{,}1726 \qquad \frac{\ln 1{,}1726}{\ln 1{,}05} \approx 3{,}26$$

Contrôle : les économies cumulées valent 27 405 € après trois ans et 37 468 € après quatre ans.

**Conclusion.** Recentrer fait passer le rebut de 1,74 % à 1,24 %, sans rendre la machine capable. La nouvelle machine supprime presque tout le rebut, économise 8 693 € la première année, et elle est remboursée pendant la quatrième année.

:::

```python run
from math import log, ceil
from statistics import NormalDist

IT_MIN, IT_MAX = 39.97, 40.03  # mm
OLD_SIGMA, OLD_MEAN = 0.012, 40.004
NEW_SIGMA = 0.006
CENTRE = 40.000
PARTS = 200_000                # first year
GROWTH = 1.05
SCRAP_COST = 3.50              # €
INVESTMENT = 30_000            # €


def fr(value, digits=2):
    text = f"{value:,.{digits}f}"
    return text.replace(",", " ").replace(".", ",")


def out_of_tolerance(mu, sigma):
    law = NormalDist(mu, sigma)
    return law.cdf(IT_MIN) + (1 - law.cdf(IT_MAX))

old = out_of_tolerance(OLD_MEAN, OLD_SIGMA)
centred = out_of_tolerance(CENTRE, OLD_SIGMA)
new = out_of_tolerance(CENTRE, NEW_SIGMA)
print(f"actuelle : {fr(100 * old)} % ; recentrée : {fr(100 * centred)} %")
print(f"nouvelle : {fr(new * 1e6)} ppm")
saving = PARTS * (centred - new) * SCRAP_COST
print(f"économie de la première année ≈ {fr(saving, 0)} €")
k = log(1 + INVESTMENT * (GROWTH - 1) / saving) / log(GROWTH)
for years in (ceil(k) - 1, ceil(k)):
    total = saving * (GROWTH ** years - 1) / (GROWTH - 1)
    print(f"après {years} ans : {fr(total, 0)} €")
print(f"k ≈ {fr(k)} : remboursée pendant l'année {ceil(k)}")
```

![Exercice 7 : économies cumulées S(k) = 8 693 × (1,05ᵏ − 1) / 0,05, en euros, après k années, de 0 à 6 ; la droite investissement : 30 000 € est franchie entre 3 ans : 27 405 € et 4 ans : 37 468 €](img/msp-rentabilite.svg)

**Sur le graphe.**

- **Points bleus.** Les économies cumulées à la fin de chaque année : elles montent un peu plus vite chaque année, car la production augmente.
- **Ligne rouge.** Le prix de la machine, 30 000 €.
- **Points de part et d'autre.** 27 405 € après 3 ans, encore sous la ligne ; 37 468 € après 4 ans, au-dessus.
- **Interprétation.** Le recentrage ne demande aucun achat : on le fait tout de suite. Il ne suffit pourtant pas, car la dispersion est trop grande.

**Limite du calcul.** Il compte seulement les rebuts évités. L'entretien, la formation et la revente de l'ancienne machine peuvent changer la date.

**Décision : on recentre la machine actuelle dès maintenant. On achète la nouvelle si l'entreprise accepte un remboursement pendant la quatrième année.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une cote est tolérancée 20 ± 0,06 mm et l'écart type vaut 0,01 mm. Combien vaut $C_p$ ?
2. La même machine est réglée sur 20,03 mm. Combien vaut $C_{pk}$ ?
3. On suit la moyenne de 4 pièces, avec un réglage de 10,00 mm et un écart type de 0,02 mm. Quelles sont les deux limites de contrôle ?
4. Les moyennes montent depuis sept prélèvements, sans sortir des limites. Peut-on calculer la capabilité maintenant ?
5. Cette question vient du cours sur la loi normale. Quel pourcentage des pièces se trouve à moins de deux écarts types de la moyenne ?

**Solution**

1. **2.** La tolérance mesure 0,12 mm et six écarts types mesurent 0,06 mm. À revoir : [La capabilité potentielle Cp](#la-capabilite-potentielle-cp).
2. **1.** La limite la plus proche, 20,06 mm, est à 0,03 mm, soit trois écarts types. À revoir : [La capabilité réelle Cpk](#la-capabilite-reelle-cpk).
3. **9,97 et 10,03 mm.** L'écart type de la moyenne vaut 0,02 divisé par 2, soit 0,01 mm. À revoir : [Les limites de la carte de contrôle](#les-limites-de-la-carte-de-controle).
4. **Non.** Une longue montée signale une dérive : on cherche d'abord sa cause. À revoir : le piège n°3 des [Pièges classiques](#pieges-classiques).
5. **Environ 95 %.** À revoir : [Loi normale et échantillonnage](loi-normale-echantillonnage.md).

## L'essentiel

- Capabilité potentielle, qui compare la tolérance à la dispersion :
  - $\boldsymbol{C_p = \frac{\text{IT}}{6\sigma}}$
- Capabilité réelle, qui tient aussi compte du réglage et ne dépasse jamais $C_p$ :
  - $\boldsymbol{C_{pk} = \min\left(\frac{\text{IT}_{\max} - \mu}{3\sigma} \ ;\ \frac{\mu - \text{IT}_{\min}}{3\sigma}\right)}$
- Limites de la carte des moyennes :
  - $\boldsymbol{UCL = \mu + 3\,\frac{\sigma}{\sqrt{n}}}$
  - $\boldsymbol{LCL = \mu - 3\,\frac{\sigma}{\sqrt{n}}}$
- On demande souvent un indice d'au moins 1,33 : la limite la plus proche est alors à quatre écarts types du réglage.
- Stabilité d'abord, capabilité ensuite.
- La tolérance vient du dessin et juge une pièce. Les limites de contrôle viennent du procédé et jugent une moyenne.
- À quoi cela sert : accepter une machine, la régler, savoir quand changer un outil.
- Image mentale : la cloche posée dans la tolérance ; $C_p$ compare les largeurs, $C_{pk}$ mesure la marge du côté le plus serré.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Juger la dispersion seule | $C_p = \text{IT}/(6\sigma)$ | Les formules, exercice 1 |
| Juger dispersion et centrage | $C_{pk}$ : distance à la limite la plus proche, divisée par $3\sigma$ | Exemple travaillé, exercice 1 |
| Estimer $\sigma$ avec les étendues d'une carte | $\hat{\sigma} = \bar{R}/d_2$ ; $d_2 = 2{,}326$ pour 5 pièces | Exercice 4 |
| Tracer les limites de contrôle | $\mu \pm 3\sigma/\sqrt{n}$ | Les formules, exercice 4 |
| Placer un avertissement | $\mu \pm 2\sigma/\sqrt{n}$ | Exercice 2 |
| Détecter une dérive | un point hors limites ou une longue tendance | Exercice 2 |
| Estimer des rebuts | compter les écarts types jusqu'à chaque limite, puis additionner les deux queues | Exercices 3 et 7 |
| Borner le décentrage $\delta$ | $\lvert\delta\rvert \leq \text{IT}/2 - 3\,c\,\sigma$, où $c$ est le $C_{pk}$ exigé | Exercice 5 |
| Régler avec l'usure | partir du bord de la zone permise, et changer l'outil à l'autre bord | Exercice 6 |
| Justifier un investissement | économie annuelle, puis somme géométrique | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Monique Pontier et Virginie Mas-Leroux, *Maîtrise statistique des procédés*, master 2, université Paul Sabatier (Toulouse), 2007-2008](https://www.math.univ-toulouse.fr/~pontier/MSP.pdf) : « Ce que dit Cp quand la machine est centrée », « Cpk ne dépasse jamais Cp », seuil 1,33, zone de surveillance et table de $d_2$.
- [*Process Capability and Alternative SPC Methods*, MIT OpenCourseWare, 2008 (en anglais)](https://www.ocw.mit.edu/courses/2-830j-control-of-manufacturing-processes-sma-6303-spring-2008/cb5692efa21913d47ae6d639da04edbf_lecture8.pdf) : « Des limites à trois écarts types de la moyenne » et délai pour voir un décalage.
- [*What is Process Capability?*, manuel de statistique du National Institute of Standards and Technology (NIST), États-Unis (en anglais)](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm) : nombre de pièces à mesurer et intervalle de confiance de $C_p$.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser la loi normale](https://youtu.be/obbgLyTmgsY)
- [Vidéo — Prof Salah Nissabouri : Capabilité machine et procédé](https://youtu.be/QjyyVoT7LE8)
- [YouTube — capabilité Cp Cpk](https://www.youtube.com/results?search_query=capabilit%C3%A9+Cp+Cpk+msp+qualit%C3%A9)
- [YouTube — carte de contrôle MSP](https://www.youtube.com/results?search_query=carte+de+contr%C3%B4le+msp+tutoriel)
- [Revise ton BUT — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
