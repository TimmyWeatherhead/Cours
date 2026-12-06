---
titre: Stage-Gate : décider go, kill ou recycle aux portes du développement produit
niveau: intermediaire
classe: BAC+2
tags: [industrie, stage-gate, innovation, portefeuille]
ordre: 5
resume: Le processus Stage-Gate découpe le développement d'un nouveau produit en stages séparés par des portes de décision. On apprend à chiffrer les critères de passage, à lire l'entonnoir du portefeuille et à arbitrer entre projets concurrents à budget fixé.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : Stage-Gate (R. G. Cooper)** · **Vient de** : [Cycle en V](cycle-en-v.md), [PRINCE2](prince2.md) · **Sert à** : [Lean Six Sigma](../fil-3-qualite-lean/lean-six-sigma.md), [Portefeuille de projets](../fil-4-pilotage/portefeuille.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 17 juin 2021), 2e et 3e années au BO spécial n° 4 du 26 mai 2022 · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (développement de produit, revues de projet) ; référentiel du métier : Stage-Gate (R. G. Cooper), pratique d'entreprise sans norme officielle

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

## Exercice 1 — Le prix d'un arrêt tardif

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

## Exercice 2 — Le score pondéré de la porte G2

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

## Exercice 3 — Arbitrer trois projets à la porte (exercice pivot : décision)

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
| Noter un dossier à une porte | Score pondéré $S = \sum w_i n_i$, seuil go | Exercice 2 |
| Arbitrer un budget entre projets | Ratio $R = V/C$ par projet et par combinaison | Exercice 3 |
| Réagir à un dépassement modéré | Go conditionnel avec plan de rattrapage chiffré | Exemple travaillé |
| Ne pas jeter un dossier réparable | Recycle : manques chiffrés + délai de retour | Piège n°3 |

# Ressources et liens

- [Stage-Gate expliqué (Cooper) — recherche YouTube](https://www.youtube.com/results?search_query=stage+gate+process+cooper+explained)
- [Stage-Gate et développement de nouveau produit — recherche YouTube](https://www.youtube.com/results?search_query=stage+gate+new+product+development+francais)
- [Arbitrage de portefeuille go kill — recherche YouTube](https://www.youtube.com/results?search_query=project+portfolio+gate+review+go+kill)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
