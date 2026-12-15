---
id: Timmy-MAT-STA-MCAP-001
titre: MSP et capabilité : piloter la production par les statistiques
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, MSP, capabilité, Cp, Cpk, carte de contrôle, tolérancement]
ordre: 6
resume: Capabilité (Cp, Cpk) et cartes de contrôle, la mise en production de tout le fil rouge 4 : décider en continu si le procédé est capable, centré et stable.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [estimation et tests (F115)](estimation-tests-hypothese.md), [loi normale et échantillonnage](loi-normale-echantillonnage.md) · **Sert à** : [fiabilité](fiabilite.md), [tolérancement statistique](../fil-7-dimensionnel/chaine-de-cotes-extremes-rss.md), [capabilité du moyen de mesure](../fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) (fil 7), plans de surveillance (BUT) · (MSP = Maîtrise Statistique des Procédés, SPC en anglais)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Exploiter », niveau 2 (2e année) : « Utiliser les outils permettant d'évaluer les performances » ; le niveau 3, « Mettre en oeuvre une amélioration suivant une démarche structurée », relève de la 3e année ; repère : fiches F115 (probabilités et statistiques) et F334 « Qualité - Maintenance » du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

# Ce que la notion représente

## Deux questions de production

<!-- zone-niveau deux-questions : Terminale → BAC+2 -->
::: niveau Terminale
Sur une ligne d'usinage, la cote de chaque pièce doit rester dans une **tolérance** fixée par le dessin, par exemple entre 24,95 mm et 25,05 mm. La maîtrise statistique des procédés (MSP) répond à deux questions du responsable de la ligne.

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
Toutes les heures, on prélève 5 pièces et on reporte la moyenne de leurs cotes sur un graphique. En terminale, on a vu que la moyenne de $n$ variables aléatoires indépendantes de même loi a pour variance $\frac{\sigma^2}{n}$, donc pour écart type $\frac{\sigma}{\sqrt{n}}$ : elle varie moins qu'une pièce seule.

Exemple : $\sigma = 0{,}04$ mm et $n = 5$ donnent un écart type de la moyenne $\sigma/\sqrt{5} \approx 0{,}0179$ mm. On trace deux limites à $\pm 3\frac{\sigma}{\sqrt{n}}$ du réglage 30,00 mm, soit $\approx 29{,}946$ et $\approx 30{,}054$ mm. Un point qui sort, ou une suite de points qui monte, signale une dérive : on réagit **avant** de faire des pièces hors tolérance.
:::

::: niveau BAC+1
Toutes les heures, on prélève quelques pièces (souvent $n = 5$) et on reporte leur moyenne $\bar{x}$ sur un graphique. La moyenne d'un échantillon a pour écart type $\sigma/\sqrt{n}$ ([loi normale](loi-normale-echantillonnage.md)) : tant que le procédé est stable, ≈ 99,73 % des points tombent entre deux limites placées à $\pm 3\sigma/\sqrt{n}$ du réglage.

Exemple : $\mu = 30{,}00$ mm, $\sigma = 0{,}04$ mm et $n = 5$ donnent $\sigma/\sqrt{5} \approx 0{,}0179$ mm, donc des limites $\approx 29{,}946$ et $\approx 30{,}054$ mm. Un point qui sort, ou une suite de points qui monte, signale une cause de dérive : on réagit **avant** de faire des pièces hors tolérance.
:::

::: niveau BAC+2
Toutes les heures, on prélève quelques pièces (souvent 5) et on reporte leur moyenne sur un graphique. Tant que le procédé est stable, les points oscillent au hasard entre deux limites calculées à $\pm 3\sigma/\sqrt{n}$. Un point qui sort, ou une suite de points qui monte, signale une cause de dérive : on réagit **avant** de faire des pièces hors tolérance.
:::

```mermaid
flowchart TB
    P["Procédé<br/>μ, σ"] --> C["Capabilité :<br/>6σ face à l'IT"]
    C --> CP["Cp : dispersion<br/>seule"]
    C --> CK["Cpk : dispersion<br/>et centrage"]
    P --> K["Carte de contrôle<br/>x̄ chaque heure"]
    K --> S["Points dans les limites :<br/>procédé stable"]
    K --> A["Point hors limites,<br/>tendance : agir"]
```

> **À retenir** : la capabilité juge la **dispersion** et le **centrage** ; la carte de contrôle surveille la **stabilité dans le temps**. Ensemble, elles pilotent la production par les statistiques plutôt que par les rebuts.

::: facile
Chaque heure, on mesure quelques pièces.
On écrit leur moyenne sur un graphique.
Ce graphique est la **carte de contrôle**.
Un point sort des limites : on règle la machine.
:::

# Les formules

## La capabilité potentielle Cp

Avec $\text{IT} = \text{IT}_{\max} - \text{IT}_{\min}$ :

$$C_p = \frac{\text{IT}}{6\sigma}$$

L'exigence usuelle de l'industrie mécanique est $C_p \geq 1{,}33$, c'est-à-dire une tolérance au moins égale à $8\sigma$.

**Ce que cela représente.**

- **Données.** Trois cloches de même centre $\mu = 25$ mm dans la même tolérance $25 \pm 0{,}05$ mm, donc $\text{IT} = 0{,}10$ mm ; seul $\sigma$ change.
- **Méthode.** On applique $C_p = \text{IT}/(6\sigma)$ à chaque cloche :

  $$\sigma = 0{,}025 : \ C_p = \frac{0{,}10}{6 \times 0{,}025} \approx 0{,}67$$

  $$6\sigma = 0{,}100 : \ C_p = \frac{0{,}10}{0{,}100} = 1 \qquad 6\sigma = 0{,}075 : \ C_p = \frac{0{,}10}{0{,}075} \approx 1{,}33$$

- **Résultat.** Si $C_p \approx 0{,}67$, rebut de ≈ 4,55 % ; si $C_p = 1$, ≈ 0,27 % ; si $C_p \approx 1{,}33$, ≈ 63 pièces par million.
- **Interprétation.** À gauche la cloche déborde des deux côtés (queues rouges) ; à droite il reste de la marge de chaque côté.

![Trois cloches centrées sur 25 dans la même tolérance 24,95 à 25,05 : Cp ≈ 0,67 (6σ = 0,150, ≈ 4,55 % de rebut), Cp = 1 (6σ = 0,100, ≈ 0,27 %), Cp ≈ 1,33 (6σ = 0,075, ≈ 63 pièces par million)](img/msp-cp.svg)

## La capabilité réelle Cpk

$$C_{pk} = \min\left(\frac{\text{IT}_{\max} - \mu}{3\sigma} \ ;\ \frac{\mu - \text{IT}_{\min}}{3\sigma}\right)$$

$C_{pk}$ mesure la distance du réglage $\mu$ à la limite **la plus proche**, en unités de $3\sigma$. On a toujours $C_{pk} \leq C_p$, avec égalité quand la machine est centrée. L'exigence est la même : $C_{pk} \geq 1{,}33$.

**Ce que cela représente.**

- **Données.** L'IT va de $-4\sigma$ à $4\sigma$ ; le réglage est décalé de $1\sigma$ vers le haut.
- **Méthode.** Le réglage est à $4\sigma - 1\sigma = 3\sigma$ de l'IT max (flèche violette) et à $4\sigma + 1\sigma = 5\sigma$ de l'IT min (flèche grise).
- **Résultat.** On obtient :

  $$C_p = \frac{8\sigma}{6\sigma} \approx 1{,}33 \qquad C_{pk} = \min\left(\frac{3\sigma}{3\sigma} \ ;\ \frac{5\sigma}{3\sigma}\right) = \min\left(1 \ ;\ \frac{5}{3}\right) = 1$$

- **Interprétation.** La machine est assez précise, mais mal réglée : la queue au-dessus de l'IT max vaut ≈ 0,135 %.

![Cloche de réglage μ = 1σ dans une tolérance de −4σ à 4σ ; flèche violette de 3σ jusqu'à l'IT max (Cpk = 1), flèche grise de 5σ jusqu'à l'IT min (≈ 1,67)](img/msp-cpk.svg)

## Les limites de la carte de contrôle

Pour une carte des moyennes d'échantillons de $n$ pièces :

$$CL = \mu \qquad UCL = \mu + 3\,\frac{\sigma}{\sqrt{n}} \qquad LCL = \mu - 3\,\frac{\sigma}{\sqrt{n}}$$

$CL$ est la ligne centrale, $UCL$ et $LCL$ les limites haute et basse de contrôle (*upper* et *lower control limit*).

**Ce que cela représente.**

- **Données.** Un procédé stable : $\mu = 30{,}00$ mm, $\sigma = 0{,}04$ mm, prélèvements de $n = 5$ pièces.
- **Méthode.** L'écart type de la moyenne vaut :

  $$\frac{\sigma}{\sqrt{n}} = \frac{0{,}04}{\sqrt{5}} \approx 0{,}0179 \text{ mm}$$

- **Résultat.** $UCL = 30{,}00 + 3 \times 0{,}0179 \approx 30{,}054$ mm et $LCL \approx 29{,}946$ mm.
- **Interprétation.** La cloche couchée est la loi de $\bar{X}$ : ≈ 99,73 % de son aire est entre les limites. Les vingt points ne sortent pas et n'ont pas de tendance : le procédé est **sous contrôle**.

![Carte de contrôle de vingt moyennes autour de CL = 30,00, toutes entre LCL ≈ 29,946 et UCL ≈ 30,054 ; à droite, la cloche des moyennes couchée, ≈ 99,73 % entre les limites](img/msp-carte.svg)

| Symbole | Signification | Remarque |
|---|---|---|
| IT | intervalle de tolérance $\text{IT}_{\max} - \text{IT}_{\min}$ | vient du dessin, donc du client |
| $C_p$ | capabilité potentielle | ne voit que la dispersion |
| $C_{pk}$ | capabilité réelle | dispersion et centrage ; $C_{pk} \leq C_p$ |
| $\mu$, $\sigma$ | réglage et dispersion du procédé | estimés sur échantillon (F115) |
| $UCL$, $LCL$ | limites de contrôle à $\pm 3\sigma/\sqrt{n}$ | viennent du procédé : ≈ 0,27 % de fausses alertes |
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

C'est **l'aboutissement du fil rouge 4**. Trois cours se combinent en un outil qui tourne tous les jours sur la ligne :

- **Moyenne et écart type.** Ils viennent des [statistiques descriptives](statistiques-descriptives.md).
- **Cloche et $\sigma/\sqrt{n}$.** Ils viennent de la [loi normale](loi-normale-echantillonnage.md).
- **Test.** Il vient de l'[estimation](estimation-tests-hypothese.md) : chaque point de carte teste « le réglage n'a pas bougé » au seuil de ≈ 0,27 %.
- **Suite.** La [fiabilité](fiabilite.md) applique la même démarche à la durée de vie plutôt qu'à la cote.

# Exemple travaillé

**Une cote est tolérancée 25 ± 0,05 mm. La machine produit avec $\mu = 25{,}01$ mm et $\sigma = 0{,}012$ mm. Est-elle capable ?**

**Étape 1, la dispersion.** L'IT vaut $25{,}05 - 24{,}95 = 0{,}10$ mm.

$$C_p = \frac{0{,}10}{6 \times 0{,}012} = \frac{0{,}10}{0{,}072} \approx 1{,}39 \geq 1{,}33$$

La dispersion est acceptable.

**Étape 2, le centrage.** On calcule $3\sigma = 0{,}036$ mm, puis les deux distances :

$$\frac{25{,}05 - 25{,}01}{0{,}036} = \frac{0{,}04}{0{,}036} \approx 1{,}11 \qquad \frac{25{,}01 - 24{,}95}{0{,}036} = \frac{0{,}06}{0{,}036} \approx 1{,}67$$

$$C_{pk} \approx \min(1{,}11 \ ;\ 1{,}67) \approx 1{,}11 < 1{,}33$$

La machine est **décentrée** vers le haut.

**Étape 3, la correction.** On décale l'origine programme de −0,01 mm. Le réglage revient à 25,00, à 0,05 mm de chaque limite :

$$C_{pk} = \frac{0{,}05}{0{,}036} \approx 1{,}39 = C_p$$

Le réglage suffit : on ne touche pas à la machine.

```python run
mu, s, itmin, itmax = 25.01, 0.012, 24.95, 25.05
cp = (itmax - itmin) / (6 * s)
cpk = min(itmax - mu, mu - itmin) / (3 * s)
print(f"Cp = {cp:.2f}, Cpk = {cpk:.2f}")
mu = 25.00
print(f"recentrée : Cpk = {min(itmax - mu, mu - itmin) / (3 * s):.2f}")
```

![Cloche bleue réglée sur 25,01 et cloche grise pointillée recentrée sur 25,00, dans la tolérance 24,95 à 25,05 ; flèches de 0,04 ≈ 3,33σ vers l'IT max et de 0,06 = 5σ vers l'IT min](img/msp-graphe-ex.svg)

**Sur le graphe.**

- **Cloche bleue.** La machine réglée sur $\mu = 25{,}01$ : $25{,}05 - 25{,}01 = 0{,}04$ mm $\approx 3{,}33\sigma$ jusqu'à l'IT max (flèche violette), $25{,}01 - 24{,}95 = 0{,}06$ mm $= 5\sigma$ jusqu'à l'IT min (flèche grise).
- **Plus courte flèche.** $C_{pk} = 0{,}04/(3 \times 0{,}012) \approx 1{,}11$.
- **Cloche grise.** La même machine recentrée : même forme, à égale distance des deux limites.
- **Interprétation.** Le décentrage seul fait passer de $C_p \approx 1{,}39$ à $C_{pk} \approx 1{,}11$.

# Pièges classiques

> **Piège classique** : juger une machine sur $C_p$ seul. Dans l'exemple, $C_p \approx 1{,}39$ alors que la machine produit ≈ 429 pièces trop grandes par million à cause du décentrage. **Toujours calculer $C_{pk}$** : c'est lui qui voit le réglage.

> **Piège n°2** : confondre limites de **tolérance** et limites de **contrôle**. L'IT vient du dessin ; $UCL$ et $LCL$ viennent du procédé ($\pm 3\sigma/\sqrt{n}$) et portent sur des **moyennes**. On ne trace pas les tolérances sur une carte des moyennes : une moyenne peut être dans la tolérance alors que certaines pièces en sortent.

> **Piège n°3** : calculer une capabilité sur un procédé **instable**. Si la carte montre des points hors limites ou une tendance, $\mu$ et $\sigma$ changent dans le temps et ne veulent plus rien dire. On élimine d'abord la cause de dérive, puis on mesure : la capabilité suppose la stabilité.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire une carte de contrôle

Sur une carte des moyennes ($n = 5$, $\mu = 30{,}00$ mm, $\sigma = 0{,}04$ mm), les six derniers prélèvements donnent : 30,01 · 30,00 · 30,02 · 30,03 · 30,05 · 30,08.

1. Calculer $UCL$ et $LCL$.
2. Quel point déclenche l'action ? Pouvait-on s'en douter plus tôt ?

**Solution**

1. **Limites.**

   $$\frac{\sigma}{\sqrt{n}} = \frac{0{,}04}{\sqrt{5}} \approx 0{,}0179 \qquad 3 \times 0{,}0179 \approx 0{,}054$$

   $$UCL \approx 30{,}054 \text{ mm} \qquad LCL \approx 29{,}946 \text{ mm}$$

2. **Lecture.** Le point 6, 30,08, dépasse $UCL$ : c'est le **signal d'action**, on arrête et on corrige. Mais le point 5, 30,05, était déjà au-delà de $\mu + 2\sigma/\sqrt{n} \approx 30{,}036$, après trois hausses de suite : une montée régulière, typique de l'usure d'un outil. Un opérateur attentif aurait vérifié l'outil dès le point 5.

::: demonstration

**Données.** Carte des moyennes : $n = 5$, $\mu = 30{,}00$ mm, $\sigma = 0{,}04$ mm ; moyennes 30,01 ; 30,00 ; 30,02 ; 30,03 ; 30,05 ; 30,08 mm.

**On cherche.** Les limites de contrôle et le point qui déclenche l'action.

**Raisonnement.** Démonstration directe : l'écart type de la moyenne donne les limites, puis on compare chaque point.

**Étape 1.** La moyenne d'un prélèvement de 5 pièces a pour écart type :

$$\frac{\sigma}{\sqrt{n}} = \frac{0{,}04}{\sqrt{5}} \approx 0{,}0179 \text{ mm}$$

**Étape 2.** Les limites de contrôle sont à $\pm 3\frac{\sigma}{\sqrt{n}}$ de $\mu$ :

$$UCL = 30{,}00 + 3 \times 0{,}0179 \approx 30{,}054 \text{ mm}$$

La limite basse est symétrique :

$$LCL = 30{,}00 - 3 \times 0{,}0179 \approx 29{,}946 \text{ mm}$$

**Étape 3.** On compare chaque point : seul 30,08 dépasse $UCL$. Le point 5, 30,05, dépasse déjà la limite de surveillance $\mu + 2\frac{\sigma}{\sqrt{n}} \approx 30{,}036$ mm, après trois hausses de suite.

**Conclusion.** $UCL \approx 30{,}054$ mm et $LCL \approx 29{,}946$ mm ; le point 6 impose l'action, et la montée régulière des points 3 à 5 annonçait déjà une dérive.

:::

```python run
mu, s, n = 30.00, 0.04, 5
e = s / n ** 0.5
points = [30.01, 30.00, 30.02, 30.03, 30.05, 30.08]
print(f"UCL = {mu + 3 * e:.3f}  LCL = {mu - 3 * e:.3f}  surveillance = {mu + 2 * e:.3f}")
print("hors limites :", [i + 1 for i, x in enumerate(points) if x > mu + 3 * e or x < mu - 3 * e])
```

![Carte de six moyennes : CL = 30,00, UCL ≈ 30,054, LCL ≈ 29,946, zone jaune entre ≈ 30,036 et ≈ 30,054 ; le point 5 (30,05) est orange dans la zone jaune, le point 6 (30,08) rouge au-dessus de UCL](img/msp-graphe-ex1.svg)

**Sur le graphe.**

- **Points 1 à 4.** Ils restent près de la ligne centrale.
- **Point 5.** Il entre dans la zone jaune de surveillance.
- **Point 6.** Il sort au-dessus du trait rouge : $30{,}08 > UCL \approx 30{,}054$.
- **Interprétation.** La pente régulière de la ligne bleue, plus que le seul dernier point, montre la dérive.

## Exercice 2 — Chiffrer un décentrage en pièces par million

On reprend la machine de l'exemple : 25 ± 0,05 mm, $\sigma = 0{,}012$ mm.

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

   soit ≈ 31 ppm en tout (≈ 15,5 ppm de chaque côté). Un réglage de 0,01 mm divise les rebuts par ≈ 14.

```python run
from statistics import NormalDist
for mu in (25.01, 25.00):
    X = NormalDist(mu, 0.012)
    haut, bas = 1 - X.cdf(25.05), X.cdf(24.95)
    print(f"μ = {mu:.2f} : au-dessus ≈ {haut*1e6:.1f} ppm, en dessous ≈ {bas*1e6:.1f} ppm")
```

::: demonstration

**Données.** Tolérance $25 \pm 0{,}05$ mm ; $X \sim \mathcal{N}(\mu \,; 0{,}012^2)$ ; réglage $\mu = 25{,}01$ puis $\mu = 25{,}00$ mm.

**On cherche.** Les proportions de pièces hors tolérance, en pièces par million (ppm).

**Raisonnement.** Raisonnement par disjonction de cas : réglage à 25,01 mm, puis réglage à 25,00 mm.

**Étape 1.** Pour $\mu = 25{,}01$ : la limite haute est à

$$z = \frac{25{,}05 - 25{,}01}{0{,}012} = \frac{10}{3} \approx 3{,}33$$

donc :

$$1 - \Phi\left(\frac{10}{3}\right) \approx 0{,}000429$$

soit ≈ 429 ppm. La limite basse est à $z = -5$ : $\Phi(-5) \approx 3 \times 10^{-7}$, soit ≈ 0,3 ppm.

**Étape 2.** Pour $\mu = 25{,}00$ : les deux limites sont à $z = \pm \frac{25}{6} \approx \pm 4{,}17$ et, par symétrie :

$$2\left(1 - \Phi\left(\frac{25}{6}\right)\right) \approx 0{,}000031$$

soit ≈ 31 ppm.

**Conclusion.** Réglée sur 25,01 mm, la machine donne ≈ 429 ppm au-dessus et ≈ 0,3 ppm en dessous ; recentrée, ≈ 31 ppm en tout, environ 14 fois moins.

:::

```python run
from statistics import NormalDist
haut = 1 - NormalDist(25.01, 0.012).cdf(25.05)
centre = 2 * (1 - NormalDist(25.00, 0.012).cdf(25.05))
print(f"décentrée : ≈ {haut * 1e6:.0f} ppm au-dessus ; recentrée : ≈ {centre * 1e6:.0f} ppm ; rapport ≈ {haut / centre:.1f}")
```

![Zoom sur la queue haute de 25,045 à 25,07 mm, densité de 0 à 0,6 : réglée sur 25,01, hauteur ≈ 0,129 en 25,05 et aire rouge de ≈ 429 ppm ; recentrée, hauteur ≈ 0,006 et ≈ 15 ppm au-dessus (≈ 31 ppm avec les deux côtés)](img/msp-graphe-ex2.svg)

**Sur le graphe.**

- **Fenêtre.** Les deux panneaux zooment sur la queue haute, autour de l'IT max ; la cloche entière monterait à ≈ 33, hors du cadre.
- **À gauche.** Réglée sur 25,01, la courbe arrive encore haut sur la limite : $f(25{,}05) \approx 0{,}129$, aire rouge de ≈ 429 ppm.
- **À droite.** Recentrée, la courbe est presque à zéro : $f(25{,}05) \approx 0{,}006$, aire de ≈ 15,5 ppm au-dessus de 25,05 ; la queue basse en ajoute autant, soit ≈ 31 ppm en tout.
- **Interprétation.** $429/15{,}5 \approx 28$ : recentrer divise par environ vingt-huit les pièces trop grandes, et $429/31 \approx 14$ : par environ quatorze l'ensemble des rebuts.

## Exercice 3 — Régler en tenant compte de l'usure (exercice pivot : changement d'outil)

**Énoncé.** Une cote est tolérancée 40 ± 0,03 mm. Le procédé a une dispersion $\sigma = 0{,}005$ mm, mais l'usure de l'outil fait grossir la cote de 0,002 mm toutes les 100 pièces. On exige $C_{pk} \geq 1{,}33$ en permanence.

1. Calculer $C_p$.
2. Entre quelles valeurs le réglage $\mu$ doit-il rester ?
3. Si l'on règle l'outil neuf au centre, 40,00 mm, au bout de combien de pièces faut-il le changer ? Et si on le règle à 39,99 mm ?

![Tournage d'une cote de 40 ± 0,03 mm, soit de 39,97 à 40,03 mm. L'outil s'use et la cote grossit de 0,002 mm toutes les 100 pièces ; dispersion σ = 0,005 mm ; on exige Cpk ≥ 1,33 en permanence](img/msp-pivot.svg)

**Solution**

1. **Capabilité potentielle.**

   $$C_p = \frac{0{,}06}{6 \times 0{,}005} = \frac{0{,}06}{0{,}03} = 2$$

2. **Zone de réglage.** $C_{pk} \geq 1{,}33$ exige que le réglage soit à au moins $1{,}33 \times 3\sigma$ de chaque limite, avec $1{,}33 = 4/3$ :

   $$\frac{4}{3} \times 3 \times 0{,}005 = 4 \times 0{,}005 = 0{,}020 \text{ mm}$$

   $$40{,}03 - 0{,}020 = 40{,}01 \qquad 39{,}97 + 0{,}020 = 39{,}99$$

   Le réglage doit rester entre 39,99 et 40,01 mm.

3. **Durée de vie de l'outil.** L'usure ajoute $0{,}002/100 = 0{,}00002$ mm par pièce.

   $$\text{départ à } 40{,}00 : \frac{40{,}01 - 40{,}00}{0{,}00002} = 500 \text{ pièces}$$

   $$\text{départ à } 39{,}99 : \frac{40{,}01 - 39{,}99}{0{,}00002} = 1000 \text{ pièces}$$

   En réglant l'outil neuf en bas de la zone, on utilise toute la zone pendant l'usure.

```python run
s, deriv = 0.005, 0.002 / 100
lo, hi = 39.97 + 4 * s, 40.03 - 4 * s
print(f"Cp = {0.06 / (6 * s):.2f}, zone de réglage [{lo:.2f} ; {hi:.2f}]")
for depart in (40.00, lo):
    print(f"départ {depart:.2f} : changer l'outil après {(hi - depart) / deriv:.0f} pièces")
```

::: demonstration

**Données.** Tolérance $40 \pm 0{,}03$ mm ; $\sigma = 0{,}005$ mm ; dérive de 0,002 mm pour 100 pièces ; exigence $C_{pk} \geq \frac{4}{3}$.

**On cherche.** $C_p$, la zone de réglage, et le nombre de pièces avant changement d'outil.

**Raisonnement.** Démonstration directe : la définition de $C_{pk}$ donne la zone de réglage, puis la dérive donne le nombre de pièces.

**Étape 1.** Capabilité potentielle :

$$C_p = \frac{\text{IT}}{6\sigma} = \frac{0{,}06}{0{,}03} = 2$$

**Étape 2.** $C_{pk} = \min\left(\frac{\text{IT}_{\max} - \mu}{3\sigma} \ ;\ \frac{\mu - \text{IT}_{\min}}{3\sigma}\right) \geq \frac{4}{3}$ équivaut à une distance d'au moins $4\sigma = 0{,}020$ mm à chaque limite, donc $39{,}99 \leq \mu \leq 40{,}01$.

**Étape 3.** La dérive vaut 0,00002 mm par pièce. Depuis 40,00 :

$$\frac{40{,}01 - 40{,}00}{0{,}00002} = 500 \text{ pièces}$$

Depuis 39,99 :

$$\frac{40{,}01 - 39{,}99}{0{,}00002} = 1000 \text{ pièces}$$

**Conclusion.** $C_p = 2$ ; le réglage doit rester entre 39,99 et 40,01 mm ; réglé à 39,99 mm, l'outil tient 1000 pièces au lieu de 500.

:::

```python run
s, derive = 0.005, 0.002 / 100
bas, haut = 39.97 + 4 * s, 40.03 - 4 * s
print(f"Cp = {0.06 / (6 * s):.2f} ; zone [{bas:.2f} ; {haut:.2f}]")
print("pièces depuis 40,00 :", round((haut - 40.00) / derive), " depuis 39,99 :", round((haut - bas) / derive))
```

![1. Réglage μ en fonction du nombre de pièces : départ à 39,99 (bleu) jusqu'à 40,01 en 1000 pièces, bande μ ± 3σ des pièces bleue, zone verte de 39,99 à 40,01, tolérance 39,97 à 40,03 ; départ à 40,00 en gris pointillé, 40,01 dès 500 pièces. 2. Cpk : de ≈ 1,33 à 2 (500 pièces) puis ≈ 1,33 à 1000 pièces ; départ 40,00 : de 2 à ≈ 1,33 en 500 pièces](img/msp-graphe-ex3.svg)

**Sur le graphe.**

- **Droite bleue.** Le réglage $\mu$, qui monte avec l'usure ; la bande bleue $\mu \pm 3\sigma$ contient ≈ 99,73 % des pièces et reste entre les traits rouges de la tolérance.
- **Zone verte.** Partie de 39,99, la droite la traverse en 1000 pièces ; partie du centre (gris), elle en sort dès 500.
- **Courbe $C_{pk}$.** La bleue part de 1,33, monte à 2 quand la cote passe au centre, redescend à 1,33 à 1000 pièces ; la grise tombe à 1,33 en 500.
- **Interprétation.** Régler au bas de la zone double la durée de vie utile de l'outil.

**Décision : on règle chaque outil neuf à 39,990 mm et on le change toutes les 1000 pièces, avec une carte de contrôle pour vérifier que la dérive suit bien 0,002 mm par 100 pièces, parce que ce réglage garde Cpk ≥ 1,33 deux fois plus longtemps qu'un réglage au centre et divise par deux la consommation d'outils.**

# Ce qu'il faut retenir

- Capabilité potentielle, exigence 1,33 :
  - $\boldsymbol{C_p = \frac{\text{IT}}{6\sigma}}$
- Capabilité réelle, toujours inférieure ou égale à $C_p$ :
  - $\boldsymbol{C_{pk} = \min\left(\frac{\text{IT}_{\max} - \mu}{3\sigma} \ ;\ \frac{\mu - \text{IT}_{\min}}{3\sigma}\right)}$
- Limites de la carte des moyennes :
  - $\boldsymbol{UCL = \mu + 3\,\frac{\sigma}{\sqrt{n}}}$
  - $\boldsymbol{LCL = \mu - 3\,\frac{\sigma}{\sqrt{n}}}$
- Stabilité d'abord, capabilité ensuite.
- Image mentale : la cloche posée dans la tolérance ; $C_p$ compare les largeurs, $C_{pk}$ mesure la marge du côté le plus serré.
- En GMP : $C_p$ juge la machine, $C_{pk}$ juge le réglage, la carte juge la stabilité.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Juger la dispersion | $C_p = \text{IT}/6\sigma$ | Les formules |
| Juger dispersion et centrage | $C_{pk}$, distance à la limite la plus proche | Exemple travaillé |
| Poser des limites de surveillance | $\mu \pm 3\sigma/\sqrt{n}$ | Les formules |
| Détecter une dérive | point hors limites, tendance | Exercice 1 |
| Chiffrer des rebuts | $z$ des limites, ppm | Exercice 2 |
| Régler avec l'usure | zone de réglage $\pm(\text{IT}/2 - 4\sigma)$ | Exercice 3 |

# Ressources et liens

- [YouTube — capabilité Cp Cpk](https://www.youtube.com/results?search_query=capabilit%C3%A9+Cp+Cpk+msp+qualit%C3%A9)
- [YouTube — carte de contrôle MSP](https://www.youtube.com/results?search_query=carte+de+contr%C3%B4le+msp+tutoriel)
- [Revise ton BUT — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
