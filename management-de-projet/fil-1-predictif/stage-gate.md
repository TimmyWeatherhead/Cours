---
id: Timmy-MGT-PRE-SGAT-001
titre: Stage-Gate : décider go, kill ou recycle aux portes du développement produit
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [industrie, stage-gate, innovation, portefeuille]
ordre: 5
resume: Le processus Stage-Gate découpe le développement d'un nouveau produit en stages séparés par des portes de décision. On apprend à chiffrer les critères de passage, à lire l'entonnoir du portefeuille et à arbitrer entre projets concurrents à budget fixé.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : Stage-Gate (R. G. Cooper)** · **Vient de** : [Cycle en V](cycle-en-v.md), [PRINCE2](prince2.md) · **Sert à** : [Lean Six Sigma](../fil-3-qualite-lean/lean-six-sigma.md), [Portefeuille de projets](../fil-4-pilotage/portefeuille.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (développement de produit, revues de projet) ; référentiel du métier : Stage-Gate (R. G. Cooper), pratique d'entreprise sans norme officielle

# Ce que la méthode représente

## Deux mondes séparés : faire (stage) et décider (gate)

Le cycle en V décrit comment un produit se construit : besoins, conception, essais. PRINCE2 décrit comment un projet se gouverne : comités, étapes, tolérances.

Il reste un trou entre les deux. Quand un portefeuille contient trente idées de produits et qu'on ne peut financer que trois développements, qui décide d'arrêter quoi, et quand ?

Le cycle en V et PRINCE2 supposent que le projet est déjà choisi. Ils n'offrent pas de mécanisme pour arrêter un projet mal parti tant qu'il coûte encore peu.

La méthode Stage-Gate (Robert G. Cooper) comble ce trou. Le développement d'un nouveau produit est découpé :

- en **stages** : des périodes de travail où l'équipe produit des livrables ;
- séparés par des **gates** : des portes de décision tenues par la direction produit, le marketing et la production.

À la porte, les décideurs ne regardent pas l'avancement mais la **valeur** : continue-t-on (*go*), arrête-t-on (*kill*), ou renvoie-t-on le dossier pour le compléter (*recycle*) ?

Un jalon du cycle en V vérifie que le travail prévu est fait. Une porte vérifie autre chose : **que cela vaut encore la peine de continuer**.

La différence change tout : un projet peut être parfaitement dans les temps et mériter d'être arrêté, parce que le marché a bougé ou qu'un concurrent est passé devant.

::: facile
La méthode Stage-Gate sépare 2 choses.
Le **stage** : une étape où l'équipe travaille.
La **gate** : une porte où la direction décide.
À chaque porte, on demande : le produit vaut-il encore le coup ?
:::

## Un filtre en entonnoir, pas un couloir

Vue d'en haut, l'organisation devient un entonnoir : beaucoup d'idées entrent, peu de produits sortent, et chaque porte écarte une partie des dossiers.

Ce filtre fait la valeur de la méthode. Les premiers stages coûtent peu ; arrêter tôt une mauvaise idée évite de payer son industrialisation (dessin 1).

![Dessin 1 : entonnoir Stage-Gate, 60 idées en stage de découverte, 24 projets en sélection, 12 en développement, 6 en tests, 3 lancements ; les gates G1 à G4 éliminent 36, 12, 6 puis 3 dossiers](img/stage-gate-entonnoir.svg)

Le **taux de survie** d'une porte est le nombre de dossiers qui passent divisé par le nombre de dossiers présentés :

$$S = \frac{\text{dossiers qui passent}}{\text{dossiers présentés}}$$

**Ce que cela représente.**

- **Données.** 60 idées se présentent à G1, 24 passent ; puis 12 sur 24, 6 sur 12, 3 sur 6.
- **Méthode.** À G1, $S_1 = \dfrac{24}{60}$ ; aux portes suivantes, $S = \dfrac{12}{24} = \dfrac{6}{12} = \dfrac{3}{6}$.
- **Résultat.** $S_1 = 0{,}40$, puis $S = 0{,}50$ à chaque porte : $60 - 24 = 36$ dossiers sortent dès G1.
- **Interprétation.** Trois lancements seulement sortent de l'entonnoir : ceux qui ont survécu à quatre revues chiffrées.

```mermaid
flowchart TB
    S0["Stage 0<br/>Découverte<br/>60 idées"] --> G1{"G1<br/>Idée retenue ?"}
    G1 -->|"kill / recycle"| X1["36 sortent"]
    G1 -->|"go"| S1["Stage 1<br/>Sélection<br/>24 projets"]
    S1 --> G2{"G2<br/>Business case ?"}
    G2 -->|"kill / recycle"| X2["12 sortent"]
    G2 -->|"go"| S2["Stage 2<br/>Développement<br/>12 projets"]
    S2 --> G3{"G3<br/>Revue de<br/>lancement"}
    G3 -->|"kill / recycle"| X3["6 sortent"]
    G3 -->|"go"| S3["Stage 3<br/>Tests et validation<br/>6 projets"]
    S3 --> G4{"G4<br/>Validation<br/>commerciale ?"}
    G4 -->|"kill / recycle"| X4["3 sortent"]
    G4 -->|"go"| S4["Stage 4<br/>Lancement<br/>3 projets"]
    S4 --> G5["G5<br/>Revue post-lancement"]
```

> **À retenir** : une porte ne mesure pas l'avancement, elle tranche sur la valeur : go, kill ou recycle, sur des critères chiffrés, avant que la note ne grimpe.

::: facile
Beaucoup d'idées entrent au début.
Chaque porte arrête une partie des idées.
Peu de produits arrivent au bout.
Le dessin a la forme d'un **entonnoir**.
:::

# Les règles et les indicateurs

## Règle 1 — Des critères d'entrée et de sortie chiffrés

Une porte sans critères chiffrés devient un rituel : chacun présente son projet, personne ne veut être celui qui arrête, et tout le monde passe.

La règle prévient ce **consensus mou** : dix décideurs qui disent « oui, ça a l'air bien » sans qu'aucun chiffre ne les oblige à trancher. Les critères sont de deux sortes :

- les **critères d'entrée** : le dossier est complet, les livrables du stage précédent sont là, les décideurs sont prévenus ;
- les **critères de sortie** : les seuils chiffrés qui donnent le droit de dire go.

![Dessin 2 : porte G3 avec critères d'entrée à gauche, critères de sortie chiffrés en bas (coût cumulé ≤ 240 k€, score ≥ 3,5, marge ≥ 35 %) et trois issues à droite : go, recycle, kill](img/stage-gate-porte.svg)

**Sur le schéma.**

- **À gauche.** Ce qu'il faut avoir pour se présenter à la porte G3.
- **En bas.** Ce qu'il faut avoir atteint pour passer : coût cumulé d'au plus 240 k€, score pondéré d'au moins 3,5 sur 5, marge prévue d'au moins 35 %.
- **Interprétation.** Une porte bien tenue tient sur une feuille : trois seuils, trois cases à cocher, une décision parmi trois issues.

## Règle 2 — Les coûts croissent : plus on avance, plus arrêter coûte cher

Le coût des stages croît très vite : quelques enquêtes de marché au début, puis des moules, des lignes de production et des campagnes de lancement à la fin (dessin 3).

La règle fixe le calendrier de la décision : **les portes les plus sévères se placent avant les stages les plus chers**. Elle prévient le projet « trop investi pour être arrêté », que l'on poursuit seulement parce qu'on a déjà dépensé. Or l'argent déjà dépensé ne se récupère pas, quelle que soit la décision.

![Dessin 3 : coût par stage en k€, barres de 20, 40, 180, 450 et 310 k€ ; cumulés 20, 60, 240, 690 et 1 000 k€ ; la barre du développement vaut neuf fois celle de la découverte](img/stage-gate-couts.svg)

**Ce que cela représente.**

- **Données.** Coûts des stages : 20, 40, 180, 450 et 310 k€, pour un budget total de 1 000 k€.
- **Méthode.** On compare le développement à la découverte, $r = \dfrac{180}{20}$, puis la part dépensée à G3, $p = \dfrac{20 + 40 + 180}{1\,000}$.
- **Résultat.** Le développement coûte $\dfrac{180}{20} = 9$ fois la découverte ; à G3, la part dépensée vaut $\dfrac{240}{1\,000} = 24\ \%$.
- **Interprétation.** Jusqu'à G3, arrêter ne coûte qu'un quart du budget ; à G4, après l'industrialisation, 69 %.

## Règle 3 — Le taux de survie, signature du portefeuille

Le taux de survie transforme l'entonnoir en indicateur pilotable :

- si toutes les portes laissent passer 100 % des dossiers, le portefeuille ne filtre rien ;
- si G1 arrête 90 % des idées, l'entreprise a peut-être un problème de génération d'idées.

Le tableau fixe le vocabulaire commun à tout le fil.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Stage | Période de travail entre deux portes | Stage 2 : développement du prototype |
| Gate (porte) | Réunion de décision go, kill ou recycle | G3 : revue de lancement, 3 décideurs |
| Business case | Dossier chiffré : marché, coûts, marge, risques | Présenté à G2, 12 pages au plus |
| Go | Le projet passe au stage suivant | Budget du stage 2 engagé |
| Kill | Le projet est arrêté, l'argent est libéré | Étude de marché classée, 20 k€ perdus |
| Recycle | Le dossier revient avec des manques chiffrés | « Refaire l'étude de prix, retour à G2 » |
| Go conditionnel | Go assorti d'un engagement chiffré | « Dépassement de 11 %, plan de rattrapage » |
| Taux de survie | Dossiers qui passent / dossiers présentés | $24 / 60 = 0{,}40$ à G1 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Cycle en V<br/>besoins → essais"] --> SG["Stage-Gate<br/>portes go / kill / recycle"]
    P["PRINCE2<br/>comités et jalons"] --> SG
    SG --> LSS["Lean Six Sigma<br/>DMAIC après lancement"]
    SG --> PORT["Fil 4 : arbitrage<br/>de portefeuille"]
```

Stage-Gate prolonge [le cycle en V](cycle-en-v.md) : le contenu des stages suit la même descente des besoins puis remontée des essais. Il ajoute ce que le V ne dit pas : le droit d'arrêter le projet en chemin.

Il emprunte à [PRINCE2](prince2.md) la gouvernance par étapes, avec des décideurs nommés et des dossiers préparés. Une porte Stage-Gate est une porte PRINCE2 dont l'issue par défaut n'est pas « continuer », mais « justifier de continuer ».

En aval, la porte G5 (revue après lancement) ouvre sur [Lean Six Sigma](../fil-3-qualite-lean/lean-six-sigma.md) : un produit lancé dont les rendements en usine déçoivent devient un projet DMAIC. Le même esprit de décision chiffrée revient dans le fil 4, pour l'arbitrage de tout le [portefeuille](../fil-4-pilotage/portefeuille.md).

# Exemple travaillé

**Le cas** : une PME industrielle développe un chargeur rapide modulaire pour machines mobiles. Le développement complet est budgété à 1 000 k€ sur les cinq stages du dessin 3 ; le lancement est prévu dans 14 mois.

**Étape 1 — Poser le plan de coûts par porte.** Les budgets des stages sont 20, 40, 180, 450 et 310 k€, soit des cumuls de 20, 60, 240, 690 et 1 000 k€ aux portes G1 à G5.

Ces cumuls servent de référence : à chaque porte, on compare le coût réel au cumul prévu, comme l'indice de performance des coûts (CPI) le fera dans le fil 4.

**Étape 2 — Passer G2 avec un business case chiffré.** Le dossier annonce un marché de 8 M€ par an, une marge prévue de 38 % et un score pondéré de 3,8 sur 5. Les critères de sortie de G2 (coût cumulé ≤ 60 k€, score ≥ 3,5, marge ≥ 30 %) sont presque tous atteints.

Seul le coût réel, 62 k€, dépasse le cumul prévu de 2 k€, soit $2 / 60 \approx 3{,}3\ \%$ : le comité le juge acceptable et prononce go.

**Étape 3 — Mesurer la dérive à G3.** Le stage de développement s'achève à 205 k€ au lieu de 180. Le cumul réel vaut donc $62 + 205 = 267$ k€, contre 240 k€ prévus.

:::: calcul L'écart relatif à G3

- [3] L'écart relatif compare le dépassement au cumul prévu :

  $$e = \frac{C_{\text{réel}} - C_{\text{prévu}}}{C_{\text{prévu}}}$$

- [4] Le cumul réel additionne la sélection et le développement : $62 + 205 = 267$ k€.

- [4] Le dépassement vaut $267 - 240 = 27$ k€.

- [2] On remplace :

  $$e = \frac{27}{240}$$

- [1] Résultat :

  $$e = 0{,}1125 \approx 11{,}3\ \%$$

::::

La cause est identifiée : deux campagnes d'essais supplémentaires sur le refroidissement. La marge prévue est réestimée à 36 %, au-dessus du seuil de 35 % de G3, et le score reste à 3,8.

**Étape 4 — Décider.** Le coût cumulé dépasse le critère ($267 > 240$), mais la cause est comprise et la marge tient. La porte prononce un **go conditionnel** :

- les 27 k€ de dépassement sont pris sur la provision du stage suivant ;
- un point chiffré sur le refroidissement est ajouté aux critères de G4.

Arrêter ici aurait jeté 267 k€ pour un produit encore rentable ; ne rien décider aurait laissé la dérive s'installer.

![Dessin 4 : coûts cumulés prévu (bleu) et réalisé (orange) aux portes G1 à G4, courbes de 20 à 690 k€ prévus et zoom sur G3 montrant 240 k€ prévus contre 267 k€ réels, écart 27 k€ soit 11,3 %](img/stage-gate-exemple-couts.svg)

**Sur le graphe.**

- **Courbes.** Prévu et réalisé se confondent jusqu'à G2 (60 et 62 k€) puis s'écartent à G3.
- **Zoom.** Les barres de 240 et 267 k€ rendent visible l'écart de 27 k€, soit $27 / 240 \approx 11{,}3\ \%$.
- **Interprétation.** La courbe réalisée s'arrête à G3 : la décision est prise avant le mur de l'industrialisation, à 690 k€.

# Pièges classiques

> **Piège classique** : la porte tampon. Tous les dossiers passent, la porte n'est qu'une formalité.
>
> Contre-exemple : sur 30 projets présentés en un an, 30 go, puis 12 arrêtés à G3 après avoir coûté 240 k€ chacun. Les arrêter à G2, quand leurs signaux étaient déjà là, aurait coûté 60 k€ chacun : $12 \times (240 - 60) = 2\,160$ k€ dépensés pour rien.
>
> Détection : un taux de survie de 100 % sur une année.

> **Piège n°2** : des critères qualitatifs (« marché porteur », « bonne équipe »). Deux projets notés 4 sur 5 pour leur « marché porteur » : l'un vise un marché de 2 M€, l'autre de 40 M€.
>
> La même note pour des potentiels qui varient d'un facteur 20 prouve que le critère ne mesure rien.
>
> Détection : un critère auquel deux décideurs peuvent donner la même note pour des situations très différentes.

> **Piège n°3** : supprimer le recycle et trancher en go ou kill. À G2, une étude de marché de 40 k€ est jugée trop optimiste. En binaire, on arrête un projet qui valait 950 k€ de valeur attendue, puis on en relance un équivalent six mois plus tard, avec une nouvelle étude.
>
> Le recycle ne fait payer que la mise à jour de l'étude, environ 15 % de son coût, soit 6 k€, au lieu de 40 k€ et six mois perdus.
>
> Détection : des comptes rendus de portes qui ne contiennent que des go et des kill, jamais de dossier représenté.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire les taux de survie d'un portefeuille

**Difficulté : 1/5**

Sur un an, le portefeuille d'un équipementier compte 80 idées présentées à G1. 28 passent G1, 14 passent G2, 9 passent G3 et 6 passent G4 pour être lancées.

1. Calculer le taux de survie de chaque porte.
2. Quelle porte filtre le plus ?
3. Calculer la part des idées de départ qui arrivent au lancement.

**Solution.**

1. **Taux.** $S_1 = 28/80 = 0{,}35$ ; $S_2 = 14/28 = 0{,}50$ ; $S_3 = 9/14 \approx 0{,}64$ ; $S_4 = 6/9 \approx 0{,}67$.

2. **Porte la plus sévère.** G1, avec le plus petit taux : 52 idées sur 80 y sont arrêtées.

3. **Bout de l'entonnoir.** $6/80 = 0{,}075$ : 7,5 % des idées deviennent des produits.

::: demonstration

**Données.** Dossiers présentés aux portes G1 à G4 : 80, 28, 14 et 9 ; lancés : 6.

**On cherche.** Les taux $S_1$ à $S_4$ et la part des idées lancées.

**Raisonnement.** Démonstration directe : on applique la définition du taux de survie à chaque porte, puis on rapporte les lancements aux idées de départ.

Les deux premiers taux valent :

$$S_1 = \frac{28}{80} = 0{,}35 \qquad S_2 = \frac{14}{28} = 0{,}50$$

Les deux suivants valent :

$$S_3 = \frac{9}{14} \approx 0{,}64 \qquad S_4 = \frac{6}{9} \approx 0{,}67$$

La part des idées lancées vaut :

$$\frac{6}{80} = 0{,}075$$

**Conclusion.** G1 filtre le plus ($S_1 = 0{,}35$) ; 7,5 % des idées arrivent au lancement.

:::

```python run
PRESENTED = {"G1": 80, "G2": 28, "G3": 14, "G4": 9}
LAUNCHED = 6

passed = list(PRESENTED.values())[1:] + [LAUNCHED]
for (gate, n_in), n_out in zip(PRESENTED.items(), passed):
    print(f"{gate} : {n_out} / {n_in} = {n_out / n_in:.2f}".replace(".", ","))
print(f"part des idées lancées : {100 * LAUNCHED / PRESENTED['G1']:.1f} %".replace(".", ","))
```

![Exercice 1, barres exactes de l'entonnoir de l'équipementier : 80 idées présentées à G1, 28 à G2, 14 à G3, 9 à G4 et 6 lancements ; taux de survie 0,35, 0,50, 0,64 et 0,67 ; 7,5 % des idées lancées](img/stage-gate-taux-survie.svg)

**Sur le graphe.**

- **Barres.** Elles fondent de 80 à 6 dossiers ; la plus forte chute est à G1, de 80 à 28.
- **Taux.** Ils croissent de porte en porte, de 0,35 à 0,67 : les dossiers qui restent sont de mieux en mieux préparés.
- **Interprétation.** Un entonnoir sain filtre fort au début, quand l'arrêt est bon marché, et laisse passer davantage ensuite.

## Exercice 2 — Le prix d'un arrêt tardif

**Difficulté : 2/5**

Un portefeuille suit le plan de coûts du dessin 3 : stages de 20, 40, 180, 450 et 310 k€, cumuls de 20, 60, 240, 690 et 1 000 k€. Un projet montre dès G1 des signaux faibles : son marché est deux fois plus petit que prévu.

1. Calculer la part du budget total déjà dépensée à chaque porte.
2. Le projet est finalement arrêté à G4. Combien aurait coûté son arrêt à G1, et quelle économie a-t-on manquée ?
3. Où l'effort de rigueur doit-il porter en priorité ?

**Solution.**

1. Chaque part est le cumul divisé par le budget total : 2 % à G1, 6 % à G2, 24 % à G3, 69 % à G4 et 100 % à G5.

2. Arrêté à G4, le projet a coûté 690 k€ ; arrêté à G1, il aurait coûté 20 k€. L'économie manquée vaut 670 k€.

3. Avant G3 : jusque-là, un arrêt coûte au plus 24 % du budget. Laisser passer G3 à un dossier condamné ajoute d'un coup les 450 k€ de l'industrialisation.

::: demonstration

**Données.** Cumuls aux portes $C = (20\,;\,60\,;\,240\,;\,690\,;\,1\,000)$ k€, budget total 1 000 k€.

**On cherche.** La part dépensée à chaque porte et l'économie manquée entre un arrêt à G1 et un arrêt à G4.

**Raisonnement.** Démonstration directe : on divise chaque cumul par le budget, puis on compare les cumuls des deux portes.

La part dépensée à G3 vaut :

$$\frac{240}{1\,000} = 0{,}24$$

La part dépensée à G4 vaut :

$$\frac{690}{1\,000} = 0{,}69$$

L'économie manquée est la différence des cumuls de G4 et de G1 :

$$690 - 20 = 670$$

Le saut entre G3 et G4 est le coût de l'industrialisation :

$$690 - 240 = 450$$

**Conclusion.** Un arrêt à G1 aurait économisé 670 k€ ; le saut de 450 k€ entre G3 et G4 montre que la rigueur doit porter sur les portes G1 à G3.

:::

```python run
cumulative = {"G1": 20, "G2": 60, "G3": 240, "G4": 690, "G5": 1000}
total = cumulative["G5"]
for gate, spent in cumulative.items():
    print(f"{gate} : {spent / total:.0%} du budget dépensé")
print(f"économie manquée (arrêt à G4 plutôt qu'à G1) : {cumulative['G4'] - cumulative['G1']} k€")
print(f"saut entre G3 et G4 : {cumulative['G4'] - cumulative['G3']} k€")
```

![Dessin 7 : part du budget déjà dépensée à chaque porte, 2 %, 6 %, 24 %, 69 % et 100 %, avec la zone de kill bon marché jusqu'à G3](img/stage-gate-kill-couts.svg)

**Sur le graphe.**

- **Barres.** 2 %, 6 %, 24 %, 69 % et 100 % aux portes G1 à G5.
- **Saut de G3 à G4.** La barre passe de 24 % à 69 % : ce sont les 450 k€ de l'industrialisation.
- **Interprétation.** La zone verte marque la règle : décider durement tant que c'est encore bon marché.

## Exercice 3 — Le score pondéré de la porte G2

**Difficulté : 3/5**

La porte G2 s'appuie sur cinq critères pondérés : adéquation au marché (30 %), avantage technique (25 %), synergie avec la production (15 %), risque (15 %) et rentabilité (15 %). Chaque critère est noté de 1 à 5. Un projet obtient 4, 3, 4, 2 et 3 ; le seuil du go est 3,50.

1. Calculer le score pondéré.
2. Le projet passe-t-il ?
3. L'équipe peut améliorer un seul critère d'un point avant la revue. Lesquels suffisent, et lequel choisir ?

**Solution.**

1. On multiplie chaque note par son poids, puis on additionne : le score vaut 3,30.

2. Non : $3{,}30 < 3{,}50$. La porte prononce un **recycle**, avec un manque chiffré de 0,20 point.

3. Un point de plus rapporte le poids du critère. Seuls les deux critères les plus lourds suffisent : le marché ($+0{,}30$, score 3,60) et l'avantage technique ($+0{,}25$, score 3,55). Les critères à 15 % ne rapportent que 0,15 point. On choisit le marché, qui laisse la plus grande marge au-dessus du seuil.

::: demonstration

**Données.** Poids $w = (0{,}30\,;\,0{,}25\,;\,0{,}15\,;\,0{,}15\,;\,0{,}15)$, notes $n = (4\,;\,3\,;\,4\,;\,2\,;\,3)$, seuil 3,50.

**On cherche.** Le score $S = \sum w_i n_i$, et les critères dont l'amélioration d'un point suffit à atteindre le seuil.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule le score, puis on examine l'amélioration de chaque critère.

Le score vaut :

$$S = 4 \times 0{,}30 + 3 \times 0{,}25 + 4 \times 0{,}15 + 2 \times 0{,}15 + 3 \times 0{,}15$$

On effectue les produits, puis la somme :

$$S = 1{,}20 + 0{,}75 + 0{,}60 + 0{,}30 + 0{,}45 = 3{,}30$$

Un point de plus sur le critère $i$ ajoute $w_i$ au score. Il manque :

$$3{,}50 - 3{,}30 = 0{,}20$$

Cas d'un critère de poids 0,30 ou 0,25 : le gain dépasse le manque.

$$0{,}30 \ge 0{,}20 \qquad 0{,}25 \ge 0{,}20$$

Cas d'un critère de poids 0,15 : le gain reste trop faible.

$$0{,}15 < 0{,}20$$

**Conclusion.** Le score vaut 3,30 : recycle. Améliorer le marché (3,60) ou l'avantage technique (3,55) suffit ; aucun critère de poids 0,15 ne suffit seul.

:::

```python run
weights = {"marché": 0.30, "technique": 0.25, "production": 0.15, "risque": 0.15, "rentabilité": 0.15}
marks = {"marché": 4, "technique": 3, "production": 4, "risque": 2, "rentabilité": 3}
threshold = 3.50
score = sum(weights[c] * marks[c] for c in weights)
print(f"score pondéré : {score:.2f}")
for criterion, weight in weights.items():
    improved = score + weight
    print(f"+1 sur {criterion} : {improved:.2f} -> {'go' if improved >= threshold else 'insuffisant'}")
```

![Dessin 8 : barre empilée des contributions 1,20, 0,75, 0,60, 0,30 et 0,45 donnant un total de 3,30, sous la ligne de seuil go à 3,50, avec l'action recycle qui mène à 3,60](img/stage-gate-score-poids.svg)

**Sur le graphe.**

- **Barre empilée.** Les contributions 1,20, 0,75, 0,60, 0,30 et 0,45 montent jusqu'à 3,30.
- **Seuil.** La ligne pointillée à 3,50 reste 0,20 point au-dessus.
- **Interprétation.** La tranche du marché, la plus lourde, gagne 0,30 point par cran : un seul cran fait franchir la ligne.

## Exercice 4 — Le vrai coût d'un produit lancé

**Difficulté : 3/5**

Le portefeuille du dessin 1 fait entrer 60 idées au stage 1, 24 projets au stage 2, 12 au stage 3, 6 au stage 4 et 3 au stage 5, qui aboutissent à 3 lancements. Chaque projet coûte, dans chaque stage, le budget du dessin 3 : 20, 40, 180, 450 et 310 k€.

1. Calculer la dépense du portefeuille stage par stage, puis au total.
2. Calculer le coût du portefeuille par produit lancé, et le comparer au coût d'un seul projet mené à son terme.
3. Le comité rend G3 plus sévère : 4 projets seulement entrent au stage 4, et les 3 lancements sont conservés. Quel est le nouveau coût par produit lancé ?

**Solution.**

1. **Dépense par stage.** $60 \times 20 = 1\,200$ ; $24 \times 40 = 960$ ; $12 \times 180 = 2\,160$ ; $6 \times 450 = 2\,700$ ; $3 \times 310 = 930$ k€. Total : 7 950 k€.

2. **Par produit lancé.** $7\,950 / 3 = 2\,650$ k€, soit 2,65 fois les 1 000 k€ d'un projet seul : chaque lancement porte aussi les projets arrêtés.

3. **G3 plus sévère.** Deux projets de moins au stage 4 économisent $2 \times 450 = 900$ k€ : $7\,050 / 3 = 2\,350$ k€ par produit lancé, 300 k€ de moins.

::: demonstration

**Données.** Projets par stage $n = (60\,;\,24\,;\,12\,;\,6\,;\,3)$ ; coûts unitaires $c = (20\,;\,40\,;\,180\,;\,450\,;\,310)$ k€ ; 3 lancements.

**On cherche.** La dépense totale $D = \sum n_k c_k$, le coût par lancement $D/3$, puis sa valeur quand $n_4$ passe de 6 à 4.

**Raisonnement.** Démonstration directe : on additionne les dépenses des stages, on divise par le nombre de lancements, puis on recalcule avec la nouvelle valeur de $n_4$.

La dépense totale vaut :

$$D = 1\,200 + 960 + 2\,160 + 2\,700 + 930 = 7\,950$$

Rapportée aux 3 lancements, elle donne :

$$\frac{D}{3} = \frac{7\,950}{3} = 2\,650$$

Avec 4 projets au stage 4, la dépense baisse de $2 \times 450 = 900$ :

$$\frac{7\,950 - 900}{3} = \frac{7\,050}{3} = 2\,350$$

**Conclusion.** Le portefeuille dépense 7 950 k€, soit 2 650 k€ par produit lancé ; une porte G3 plus sévère ramène ce coût à 2 350 k€.

:::

```python run
PROJECTS = [60, 24, 12, 6, 3]          # projets par stage
UNIT_COST = [20, 40, 180, 450, 310]    # k€ par projet et par stage
LAUNCHES = 3
STRICTER_STAGE_4 = 4


def fr(value):
    return f"{value:,.0f}".replace(",", " ")


spend = [n * c for n, c in zip(PROJECTS, UNIT_COST)]
total = sum(spend)
print("dépense par stage :", " ; ".join(fr(s) for s in spend), "k€")
print(f"total : {fr(total)} k€ ; par lancement : {fr(total / LAUNCHES)} k€")
print(f"un projet seul : {fr(sum(UNIT_COST))} k€")
stricter = total - (PROJECTS[3] - STRICTER_STAGE_4) * UNIT_COST[3]
print(f"G3 plus sévère : {fr(stricter)} k€, soit {fr(stricter / LAUNCHES)} k€ par lancement")
```

![Exercice 4, barres exactes de la dépense du portefeuille par stage, en k€ : 1 200, 960, 2 160, 2 700 et 930, total 7 950 k€ pour 3 lancements, soit 2 650 k€ par produit lancé ; avec une porte G3 plus sévère, le stage 4 passe de 2 700 à 1 800 k€ et le coût par lancement à 2 350 k€](img/stage-gate-cout-portefeuille.svg)

**Sur le graphe.**

- **Barres.** Le stage 4 pèse le plus, 2 700 k€, bien qu'il ne reçoive que 6 projets.
- **Partie hachurée.** Avec une porte G3 plus sévère, 900 k€ de cette barre disparaissent.
- **Interprétation.** Le coût d'un produit lancé se joue à la porte qui précède le stage le plus cher : c'est là qu'un projet de trop coûte le plus.

## Exercice 5 — Go ou kill : oublier l'argent déjà dépensé

**Difficulté : 4/5**

À la porte G3 du chargeur rapide, 267 k€ ont déjà été dépensés. Si le comité dit go, l'industrialisation coûte 450 k€. À G4, le marché est connu : avec la probabilité $p = 0{,}6$, il est au rendez-vous, on lance (310 k€) et la valeur actualisée des marges vaut 2 000 k€ ; sinon, on arrête à G4 sans rien récupérer.

La valeur espérée d'une option est la somme de ses gains et pertes, chacun pondéré par sa probabilité.

1. Calculer la valeur espérée du go, comptée à partir de G3. Faut-il dire go ?
2. Un membre du comité veut retrancher les 267 k€ déjà dépensés. Cela change-t-il la décision ?
3. À partir de quelle probabilité $p$ le go cesse-t-il d'être intéressant ?

**Solution.**

1. **Valeur du go.** $E = -450 + 0{,}6 \times (2\,000 - 310) = -450 + 1\,014 = 564$ k€. Le kill vaut 0 : on dit go.

2. **Coût irrécupérable.** Non. Les 267 k€ sont dépensés quelle que soit la décision : ils diminuent le go et le kill de la même somme (297 contre −267 k€), et l'écart entre les deux reste 564 k€.

3. **Seuil.** Le go vaut 0 quand $1\,690\,p = 450$, soit $p \approx 0{,}27$. En dessous, le comité doit prononcer kill.

::: demonstration

**Données.** Industrialisation $I = 450$ k€ ; lancement $L = 310$ k€ ; valeur en cas de succès $V = 2\,000$ k€ ; $p = 0{,}6$ ; dépense passée 267 k€.

**On cherche.** La valeur espérée $E$ du go comptée depuis G3, l'effet des 267 k€, et la valeur de $p$ qui annule $E$.

**Raisonnement.** Démonstration directe : le go coûte $I$ à coup sûr ; avec la probabilité $p$, il rapporte $V - L$, sinon 0. On en déduit $E$, qui dépend de $p$, puis on résout $E = 0$.

La valeur espérée du go s'écrit :

$$E = -I + p\,(V - L) = -450 + 1\,690\,p$$

Pour $p = 0{,}6$, elle vaut :

$$E = -450 + 1\,690 \times 0{,}6 = -450 + 1\,014 = 564$$

Si l'on retranche les 267 k€ des deux options, l'écart ne change pas :

$$(564 - 267) - (0 - 267) = 564$$

Le seuil vient de l'équation $E = 0$ : on ajoute 450 aux deux membres, puis on divise par 1 690.

$$p = \frac{450}{1\,690} \approx 0{,}27$$

**Conclusion.** Le go vaut 564 k€ de plus que le kill, quels que soient les 267 k€ déjà dépensés ; il reste préférable tant que $p > 0{,}27$.

:::

```python run
INDUSTRIALISATION = 450   # k€
LAUNCH = 310              # k€
SUCCESS_VALUE = 2000      # k€, valeur actualisée des marges
P_SUCCESS = 0.6
SUNK = 267                # k€ déjà dépensés


def expected_go(p):
    return -INDUSTRIALISATION + p * (SUCCESS_VALUE - LAUNCH)


go, kill = expected_go(P_SUCCESS), 0
print(f"go : {go:.0f} k€ ; kill : {kill} k€ -> {'go' if go > kill else 'kill'}")
gap = (go - SUNK) - (kill - SUNK)
line = f"en retranchant le passé : go {go - SUNK:.0f} k€, kill {kill - SUNK} k€, écart {gap:.0f} k€"
print(line.replace("-", "−"))
threshold = INDUSTRIALISATION / (SUCCESS_VALUE - LAUNCH)
print(f"seuil de probabilité : {threshold:.2f}".replace(".", ","))
```

![Exercice 5, graphe exact de la valeur espérée du go à G3 en fonction de la probabilité de succès p, droite −450 + 1 690 p de 0 à 1 : elle coupe l'axe à p ≈ 0,27 et vaut 564 k€ pour p = 0,6 ; la valeur du kill est 0](img/stage-gate-go-kill.svg)

**Sur le graphe.**

- **Droite bleue.** La valeur du go part de −450 k€ (succès impossible) et monte de 1 690 k€ quand $p$ va de 0 à 1.
- **Point bleu.** Pour $p = 0{,}6$, le go vaut 564 k€, au-dessus du kill à 0.
- **Interprétation.** La décision ne dépend que de l'avenir : les 267 k€ déjà dépensés n'apparaissent nulle part sur le graphe, et seul le seuil de 0,27 compte.

## Exercice 6 — Arbitrer trois projets à la porte

**Difficulté : 4/5**

À la porte G2, qui ouvre le développement, un comité répartit un budget de 500 k€ entre trois dossiers. Chaque dossier peut recevoir go, recycle ou kill.

| Projet | Coût du stage | Valeur actualisée attendue | Score pondéré |
|---|---|---|---|
| A — étanchéité nouvelle génération | 180 k€ | 950 k€ | 4,1 |
| B — variante export | 180 k€ | 400 k€ | 3,2 |
| C — plateforme modulaire | 240 k€ | 1 400 k€ | 4,6 |

1. Calculer le ratio valeur sur coût $R$ de chaque projet.
2. Énumérer les combinaisons finançables avec 500 k€ et comparer leur valeur totale.
3. Prononcer une décision par projet et la justifier.

![Dessin 5 : trois cartes de projets A, B et C devant la porte G2 avec coûts 180, 180 et 240 k€, valeurs 950, 400 et 1 400 k€, scores 4,1, 3,2 et 4,6, sous un budget de 500 k€](img/stage-gate-portefeuille.svg)

**Solution.**

1. Les ratios valent $R_A \approx 5{,}28$, $R_B \approx 2{,}22$ et $R_C \approx 5{,}83$.

2. Les trois projets ensemble coûtent 600 k€, au-delà de l'enveloppe. Parmi les paires, A + C engage 420 k€ pour 2 350 k€ de valeur ; B + C engage 420 k€ pour 1 800 k€ ; A + B engage 360 k€ pour 1 350 k€. La meilleure combinaison est A + C.

3. Les décisions :

- **A : go.** Ratio 5,28 et score 4,1, au-dessus du seuil de 3,5.
- **C : go conditionnel.** Le meilleur ratio, 5,83, mais un risque technique élevé : un essai chiffré est ajouté aux critères de G3.
- **B : kill**, ou recycle avec une nouvelle étude du marché export. Son score, 3,2, est sous le seuil, et chaque euro engagé ne rapporte que 2,2 €.

::: demonstration

**Données.** Coûts $c = (180\,;\,180\,;\,240)$ k€, valeurs $v = (950\,;\,400\,;\,1\,400)$ k€ pour A, B, C ; budget 500 k€.

**On cherche.** La combinaison de projets de valeur totale maximale dont le coût ne dépasse pas 500 k€.

**Raisonnement.** Raisonnement par disjonction de cas : on examine toutes les combinaisons, on écarte celles qui dépassent le budget, puis on compare les valeurs.

Les trois projets ensemble dépassent le budget :

$$180 + 180 + 240 = 600 > 500$$

Toute paire tient dans le budget, et vaut plus que chacun de ses projets seul. La paire A + C vaut :

$$950 + 1\,400 = 2\,350$$

La paire B + C vaut :

$$400 + 1\,400 = 1\,800$$

La paire A + B vaut :

$$950 + 400 = 1\,350$$

Le ratio du portefeuille retenu est :

$$R_{A+C} = \frac{2\,350}{180 + 240} = \frac{2\,350}{420} \approx 5{,}60$$

**Conclusion.** La combinaison A + C engage 420 k€ pour 2 350 k€ de valeur attendue, avec un ratio de 5,60 : c'est le meilleur choix dans l'enveloppe de 500 k€.

:::

```python run
from itertools import combinations

budget = 500
projects = {"A": (180, 950), "B": (180, 400), "C": (240, 1400)}
for name, (cost, value) in projects.items():
    print(f"{name} : R = {value / cost:.2f}")
for size in (1, 2, 3):
    for combo in combinations(projects, size):
        cost = sum(projects[p][0] for p in combo)
        value = sum(projects[p][1] for p in combo)
        status = "dans le budget" if cost <= budget else "hors budget"
        print(f"{' + '.join(combo):<9} coût {cost:>3} k€, valeur {value:>4} k€, R = {value / cost:.2f} ({status})")
```

![Dessin 6 : barres de coût (bleu) et de valeur (vert) par projet, ratios 5,28, 2,22 et 5,83, et la combinaison retenue A + C à 420 k€ pour 2 350 k€](img/stage-gate-arbitrage.svg)

**Sur le graphe.**

- **Projet B.** La barre de valeur (400) dépasse à peine la barre de coût (180) : $R_B \approx 2{,}22$.
- **Projets A et C.** La valeur domine largement le coût : $950 / 180$ et $1\,400 / 240$.
- **Interprétation.** $2\,350 / 420 \approx 5{,}60$ : la combinaison retenue garde presque le ratio de ses deux meilleurs projets.

## Exercice 7 — Payer un test de marché avant la porte (exercice pivot : valeur de l'information)

**Difficulté : 5/5**

À la porte G3, le comité examine un accessoire de recharge pour chariots. S'il dit go, l'industrialisation et le lancement coûtent 760 k€ ; en cas de succès commercial, la valeur actualisée des marges vaut 2 000 k€, sinon 0. Les études donnent une probabilité de succès $P(S) = 0{,}5$.

Plutôt que de trancher tout de suite, le comité peut prononcer **recycle** et commander un test de marché à 30 k€. Ce test n'est pas parfait : il est positif dans 80 % des cas quand le produit réussira, et dans 30 % des cas quand il échouera.

1. Calculer la valeur espérée d'un go immédiat, sans test.
2. Calculer la probabilité d'un test positif, puis la probabilité de succès sachant le test positif et sachant le test négatif. Quelle décision prendre dans chaque cas ?
3. Calculer la valeur espérée de la stratégie « test, puis go seulement si positif ». Jusqu'à quel prix le test vaut-il la peine ?

![Exercice 7 : arbre pondéré du test de marché ; succès S (0,5) puis test positif (0,8) ou négatif (0,2), échec (0,5) puis test positif (0,3) ou négatif (0,7) ; feuilles 0,40, 0,10, 0,15 et 0,35 ; test positif 0,55, test négatif 0,45](img/stage-gate-arbre-test.svg)

**Rappel.** [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : sur un arbre pondéré, la probabilité d'un chemin est le produit des probabilités de ses branches, $P(T) = P(S \cap T) + P(\overline{S} \cap T)$ (probabilités totales) et $P_T(S) = P(S \cap T) / P(T)$.

**Rappel.** [PMBOK](pmbok.md) : la valeur monétaire espérée (EMV) d'une option est la somme de ses issues pondérées par leurs probabilités ; on compare les options sur cette valeur.

**Solution.**

1. **Sans test.** $E_0 = 0{,}5 \times 2\,000 - 760 = 240$ k€ : un go immédiat vaut mieux qu'un kill.

2. **Ce que dit le test.** $P(T) = 0{,}5 \times 0{,}8 + 0{,}5 \times 0{,}3 = 0{,}55$. Sachant le test positif, $P_T(S) = 0{,}40 / 0{,}55 \approx 0{,}73$ et le go vaut $0{,}73 \times 2\,000 - 760 \approx 695$ k€ : go. Sachant le test négatif, $P_{\overline{T}}(S) = 0{,}10 / 0{,}45 \approx 0{,}22$ et le go vaut environ −316 k€ : kill.

3. **Valeur du test.** La stratégie rapporte $0{,}40 \times 2\,000 - 0{,}55 \times 760 = 382$ k€ avant le prix du test, soit $382 - 30 = 352$ k€. Le test fait gagner $382 - 240 = 142$ k€ : il vaut la peine jusqu'à 142 k€.

**Décision : le comité prononce recycle, paie le test de marché à 30 k€, puis dit go si le test est positif et kill s'il est négatif ; cette stratégie vaut 352 k€, contre 240 k€ pour un go immédiat.**

::: demonstration

**Données.** $P(S) = 0{,}5$ ; $P_S(T) = 0{,}8$ ; $P_{\overline{S}}(T) = 0{,}3$ ; coût du go $C = 760$ k€ ; valeur du succès $V = 2\,000$ k€ ; prix du test 30 k€.

**On cherche.** $E_0$, $P(T)$, $P_T(S)$, $P_{\overline{T}}(S)$, la valeur de la stratégie avec test et le prix maximal du test.

**Raisonnement.** Démonstration directe : on lit les chemins de l'arbre pondéré, on applique les probabilités totales puis la définition d'une probabilité conditionnelle, et l'on compare les valeurs espérées.

Sans test, la valeur espérée du go vaut :

$$E_0 = P(S)\,V - C = 0{,}5 \times 2\,000 - 760 = 240$$

Par les probabilités totales, le test est positif avec la probabilité :

$$P(T) = 0{,}5 \times 0{,}8 + 0{,}5 \times 0{,}3 = 0{,}40 + 0{,}15 = 0{,}55$$

Les probabilités de succès sachant le résultat du test valent :

$$P_T(S) = \frac{0{,}40}{0{,}55} \approx 0{,}727 \qquad P_{\overline{T}}(S) = \frac{0{,}10}{0{,}45} \approx 0{,}222$$

Le go vaut donc environ $0{,}727 \times 2\,000 - 760 \approx 695$ après un test positif, et $0{,}222 \times 2\,000 - 760 \approx -316$ après un test négatif. On ne dit go qu'après un test positif ; la stratégie vaut alors :

$$P(T) \times \left(P_T(S)\,V - C\right) = P(S \cap T)\,V - P(T)\,C = 800 - 418 = 382$$

Le test rapporte $382 - 240 = 142$ k€ de plus que le go immédiat, avant son prix.

**Conclusion.** Sans test, le go vaut 240 k€ ; avec le test à 30 k€ et un go seulement si le test est positif, la stratégie vaut 352 k€. Le test reste rentable jusqu'à 142 k€.

:::

```python run
P_SUCCESS = 0.5
P_POS_IF_SUCCESS = 0.8
P_POS_IF_FAILURE = 0.3
GO_COST = 760          # k€, industrialisation + lancement
SUCCESS_VALUE = 2000   # k€
TEST_PRICE = 30        # k€


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


no_test = P_SUCCESS * SUCCESS_VALUE - GO_COST
p_pos = P_SUCCESS * P_POS_IF_SUCCESS + (1 - P_SUCCESS) * P_POS_IF_FAILURE
p_success_pos = P_SUCCESS * P_POS_IF_SUCCESS / p_pos
p_success_neg = P_SUCCESS * (1 - P_POS_IF_SUCCESS) / (1 - p_pos)
go_pos = p_success_pos * SUCCESS_VALUE - GO_COST
go_neg = p_success_neg * SUCCESS_VALUE - GO_COST
with_test = p_pos * max(go_pos, 0) + (1 - p_pos) * max(go_neg, 0)
print(f"go immédiat : {fr(no_test, 0)} k€")
print(f"P(test positif) = {fr(p_pos, 2)} ; P(succès | +) = {fr(p_success_pos, 3)} ; "
      f"P(succès | −) = {fr(p_success_neg, 3)}")
print(f"go après test positif : {fr(go_pos, 0)} k€ ; après test négatif : {fr(go_neg, 0)} k€")
print(f"stratégie avec test : {fr(with_test, 0)} k€, soit {fr(with_test - TEST_PRICE, 0)} k€ net")
print(f"prix maximal du test : {fr(with_test - no_test, 0)} k€")
```

![Exercice 7, barres exactes des valeurs espérées des trois stratégies à la porte G3, en k€ : kill 0, go immédiat 240, test puis décision 382 avant le prix du test et 352 après ; l'écart de 142 k€ est le prix maximal du test](img/stage-gate-valeur-test.svg)

**Sur le graphe.**

- **Barre grise.** Le kill vaut 0 : c'est la référence.
- **Barre orange.** Le go immédiat vaut 240 k€ : il paie l'industrialisation aussi dans les cas d'échec.
- **Barre verte.** Avec le test, la valeur monte à 382 k€, puis 352 k€ une fois les 30 k€ payés.
- **Interprétation.** Le recycle n'est pas une indécision : il achète de l'information, qui vaut 142 k€ ici parce qu'elle évite la plupart des industrialisations vouées à l'échec.

# Ce qu'il faut retenir

- Une porte tranche sur la valeur, elle ne mesure pas l'avancement.

  - $\boldsymbol{\text{décision} \in \{\text{go},\ \text{recycle},\ \text{kill}\}}$

- Le coût cumulé aux portes est la ligne de base de la décision : arrêter tard coûte cher.

  - $\boldsymbol{C_{\text{cum},n} = C_0 + C_1 + \cdots + C_n}$
- Le taux de survie d'une porte révèle si le portefeuille filtre vraiment.

  - $\boldsymbol{S_k = \dfrac{N_{\text{passés}}}{N_{\text{présentés}}}}$

- Un dossier se compare par sa valeur rapportée à ce qu'il coûte encore.

  - $\boldsymbol{R = \dfrac{V}{C}}$

- Un score de porte pondère chaque critère avant de sommer : les poids décident.

  - $\boldsymbol{S = \sum_i w_i \times n_i}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir qui décide et quand | Stages séparés par des gates go / kill / recycle | Ce que la méthode représente |
| Éviter la porte tampon | Critères de sortie chiffrés : coût, score, marge | Règle 1 |
| Choisir où concentrer la sévérité | Coûts croissants par stage, cumul à chaque porte | Règle 2 |
| Diagnostiquer mon portefeuille | Taux de survie $S_k = N_{\text{passés}} / N_{\text{présentés}}$ | Règle 3 |
| Noter un dossier à une porte | Score pondéré $S = \sum w_i n_i$, seuil go | Exercice 3 |
| Arbitrer un budget entre projets | Ratio $R = V/C$ par projet et par combinaison | Exercice 6 |
| Lire l'entonnoir | Taux de survie par porte, ex. 28 / 80 = 0,35 ; part lancée 6 / 80 = 7,5 % | Exercice 1 |
| Chiffrer un produit lancé | Dépense du portefeuille $\sum n_k c_k$ divisée par les lancements, ex. 2 650 k€ | Exercice 4 |
| Décider go ou kill | Valeur espérée de l'avenir seul, $E = -I + p\,(V - L)$ ; ignorer l'argent déjà dépensé | Exercice 5 |
| Décider s'il faut un test avant la porte | Arbre pondéré, $P_T(S) = P(S \cap T) / P(T)$ ; valeur du test = gain de valeur espérée | Exercice 7 |
| Réagir à un dépassement modéré | Go conditionnel avec plan de rattrapage chiffré | Exemple travaillé |
| Ne pas jeter un dossier réparable | Recycle : manques chiffrés + délai de retour | Piège n°3 |

# Ressources et liens

- [Stage-Gate expliqué (Cooper) — recherche YouTube](https://www.youtube.com/results?search_query=stage+gate+process+cooper+explained)
- [Stage-Gate et développement de nouveau produit — recherche YouTube](https://www.youtube.com/results?search_query=stage+gate+new+product+development+francais)
- [Arbitrage de portefeuille go kill — recherche YouTube](https://www.youtube.com/results?search_query=project+portfolio+gate+review+go+kill)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
