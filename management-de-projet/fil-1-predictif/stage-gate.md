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

Le cycle en V décrit comment un produit se construit : besoins, conception, essais. PRINCE2 décrit comment un projet est gouverné : comités, jalons, tolérances. Restait un trou au milieu : quand un portefeuille contient trente idées de produits et qu'on ne peut financer que trois développements, qui décide quoi arrêter, et quand ? Le cycle en V et PRINCE2 supposent qu'on a déjà choisi le projet ; ils ne donnent pas de mécanisme pour arrêter un projet qui a mal démarré, alors qu'il coûte encore peu.

Stage-Gate (Robert G. Cooper, industrie) répond exactement à ce trou. Le développement d'un nouveau produit (NPD, *New Product Development*) est découpé en **stages** : des périodes de travail où l'équipe produit des livrables. Entre deux stages se trouve une **gate** : une porte de décision tenue par des décideurs (direction produit, marketing, production) qui ne regardent pas l'avancement, mais la valeur : continue-t-on, arrête-t-on, ou répare-t-on ?

Un jalon classique du cycle en V vérifie que le travail prévu est fait. Une gate vérifie autre chose : **que ça vaut encore le coup de continuer**. La différence change tout — un projet peut être parfaitement dans les temps et mériter d'être tué, parce que le marché a bougé ou qu'un concurrent est passé devant.

::: facile
La méthode Stage-Gate sépare 2 choses.
Le **stage** : une étape où l'équipe travaille.
La **gate** : une porte où la direction décide.
À chaque porte, on demande : le produit vaut-il encore le coup ?
:::

## Un filtre en entonnoir, pas un couloir

Vue du haut, l'organisation devient un entonnoir : beaucoup d'idées entrent, peu de produits sortent, et chaque gate élimine une partie des dossiers. Ce filtre est la valeur de la méthode : un euro dépensé en études d'idée coûte vingt fois moins qu'un euro dépensé en industrialisation, donc tuer une mauvaise idée tôt économise vingt fois plus.

![Dessin 1 : entonnoir Stage-Gate, 60 idées en stage de découverte, 24 projets en sélection, 12 en développement, 6 en tests, 3 lancements ; les gates G1 à G4 éliminent 36, 12, 6 puis 3 dossiers](img/stage-gate-entonnoir.svg)

Le dessin 1 montre l'entonnoir d'un portefeuille industriel de développement produit. Le taux de survie à la première porte vaut :

$$S_1 = \frac{24}{60} = 0{,}40$$

Sur les 60 idées, 24 passent G1 : 40 % de survie, soit 36 dossiers tués ou recyclés dès la première porte. Les portes suivantes gardent la moitié de chaque groupe (12 sur 24, 6 sur 12, 3 sur 6). Vérification : 24 + 36 = 60 idées au départ, et 3 lancements au bout — l'entonnoir se referme sur les seuls projets qui ont survécu à quatre revues chiffrées. ✓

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

> **À retenir** : une gate ne mesure pas l'avancement, elle tranche la valeur : go, kill ou recycle, sur des critères chiffrés, avant que la note à payer ne grimpe.

::: facile
Beaucoup d'idées entrent au début.
Chaque porte arrête une partie des idées.
Peu de produits arrivent au bout.
Le dessin a la forme d'un **entonnoir**.
:::

# Les règles et les indicateurs

## Règle 1 — des critères d'entrée et de sortie chiffrés

Une gate sans critères chiffrés devient un rituel : chacun présente son projet, personne ne veut être celui qui tue, et tout le monde passe. L'échec que cette règle prévient est précisément le **consensus mou** : dix décideurs qui disent tous « oui, ça a l'air bien » sans qu'aucun chiffre ne les oblige à trancher. Les critères sont de deux sortes : les **critères d'entrée** (le dossier est complet, les livrables du stage précédent sont là, les décideurs sont prévenus) et les **critères de sortie** (les seuils chiffrés qui donnent le droit de dire go).

![Dessin 2 : porte G3 avec critères d'entrée à gauche, critères de sortie chiffrés en bas (coût cumulé ≤ 240 k€, score ≥ 3,5, marge ≥ 35 %) et trois issues à droite : go, recycle, kill](img/stage-gate-porte.svg)

Ce que cela représente. Le dessin 2 montre la porte comme une frontière : à gauche, ce qu'il faut avoir pour se présenter ; en bas, ce qu'il faut avoir atteint pour passer ; à droite, les trois issues. Une porte bien tenue peut se résumer à une feuille unique : trois seuils, trois cases à cocher, une décision. Le score pondéré et la marge se calculent comme en exercice 2 et dans l'exemple travaillé.

## Règle 2 — les coûts croissants : plus on avance, plus tuer coûte cher

Le coût d'un stage de développement produit croît très vite : quelques enquêtes marché en début de projet, des moules, des lignes de production et des campagnes de lancement à la fin. Cette règle fixe le calendrier de la décision : **les portes les plus sévères doivent se trouver avant les stages les plus chers**. Elle prévient l'échec classique du projet « trop investi pour être arrêté » : on continue à dépenser uniquement parce qu'on a déjà dépensé (le coût passé, justement, n'est plus récupérable).

![Dessin 3 : coût par stage en k€, barres de 20, 40, 180, 450 et 310 k€ ; cumulés 20, 60, 240, 690 et 1 000 k€ ; la barre du développement vaut neuf fois celle de la découverte](img/stage-gate-couts.svg)

Ce que cela représente. Le dessin 3 donne le profil de coûts de notre portefeuille type. Le stage de développement coûte 180 k€ contre 20 k€ pour la découverte :

$$\frac{180}{20} = 9$$

soit neuf fois plus, et l'industrialisation 450 k€, encore deux fois et demie plus. Les cumuls se lisent sous les barres : 20, 60, 240, 690, 1 000 k€. À la porte G3, on n'a dépensé que 240 k€ sur 1 000, soit :

$$\frac{240}{1\,000} = 0{,}24 = 24\ \%$$

Conclusion : jusqu'à G3, un kill ne coûte qu'un quart du budget total ; après G4, il coûte 69 %.

## Règle 3 — le taux de survie, signature du portefeuille

Le taux de survie d'une porte est le nombre de dossiers qui passent divisé par le nombre qui se présentent. Il transforme l'entonnoir en indicateur pilotable : un portefeuille où toutes les portes ont un taux de survie de 100 % ne filtre rien, un portefeuille où G1 tue 90 % des idées a peut-être un problème de génération d'idées. Le tableau ci-dessous fixe le vocabulaire commun à tout le fil.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Stage | Période de travail entre deux portes | Stage 2 : développement du prototype |
| Gate (porte) | Réunion de décision go / kill / recycle | G3 : revue de lancement, 3 décideurs |
| Business case | Dossier chiffré : marché, coûts, marge, risques | Présenté à G2, 12 pages max |
| Go | Le projet passe au stage suivant | Budget du stage 2 engagé |
| Kill | Le projet est arrêté, le capital est libéré | Étude marché jetée, 20 k€ perdus |
| Recycle | Le projet est renvoyé avec des manques chiffrés | « Refaire l'étude prix, retour à G2 » |
| Go conditionnel | Go avec engagement de rattrapage chiffré | « Dépassement 11 %, plan de rattrapage » |
| Taux de survie | Dossiers passés / dossiers présentés | 24 / 60 = 0,40 à G1 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Cycle en V<br/>besoins → essais"] --> SG["Stage-Gate<br/>portes go / kill / recycle"]
    P["PRINCE2<br/>comités et jalons"] --> SG
    SG --> LSS["Lean Six Sigma<br/>DMAIC après lancement"]
    SG --> PORT["Fil 4 : arbitrage<br/>de portefeuille"]
```

Stage-Gate prolonge [le cycle en V](cycle-en-v.md) : le contenu des stages suit la même logique de descente des besoins puis de remontée des essais, mais Stage-Gate ajoute ce que le V ne dit pas — le droit d'arrêter le projet au milieu. Il emprunte aussi à [PRINCE2](prince2.md) la gouvernance par jalons avec décideurs nommés et dossiers préalables : une gate est un jalon PRINCE2 dont l'issue par défaut n'est pas « continuer », mais « justifier de continuer ».

Vers l'aval, la porte G5 (revue post-lancement) ouvre naturellement sur [Lean Six Sigma](../fil-3-qualite-lean/lean-six-sigma.md) : un produit lancé dont les rendements usine déçoivent devient un projet DMAIC. Le même esprit de décision chiffrée se retrouvera dans le fil 4 pour l'arbitrage global du portefeuille, dont l'exercice pivot de ce chapitre est une première version.

# Exemple travaillé

**Le cas** : une PME industrielle développe un chargeur rapide modulaire pour machines mobiles. Développement complet budgété à 1 000 k€ sur les cinq stages du dessin 3, lancement prévu dans 14 mois.

**Étape 1 — Poser le plan de coûts par porte.** La direction fixe le budget par stage : 20, 40, 180, 450 et 310 k€, soit un cumul de 20, 60, 240, 690 et 1 000 k€ aux portes G1 à G5. Ces cumuls servent de ligne de base : à chaque porte, le coût réel est comparé au cumul prévu, comme un CPI comparera valeur acquise et dépenses dans le fil 4.

**Étape 2 — Franchir G2 avec un business case chiffré.** À G2, le dossier annonce un marché adressable de 8 M€ par an, une marge prévue de 38 % et un score pondéré de 3,8 sur 5. Les critères de sortie (coût cumulé ≤ 60 k€, score ≥ 3,5, marge ≥ 30 %) sont atteints : go. Le coût réel de la sélection est de 62 k€, un écart de 3,3 % jugé acceptable.

**Étape 3 — Mesurer le dérapage à G3.** Le stage de développement achève : 207 k€ dépensés au lieu de 180, soit un cumul réel de 267 k€ contre 240 prévu. L'écart relatif vaut :

$$\frac{267 - 240}{240} = 0{,}1125 \approx 11{,}3\ \%$$

La cause est identifiée : deux campagnes d'essais supplémentaires sur le refroidissement. La marge prévue est réestimée à 34 %, toujours au-dessus du seuil de 30 %.

**Étape 4 — Décider.** Le coût cumulé dépasse le critère (267 > 240), mais la cause est comprise, la marge tient et le retard reste dans la tolérance. La porte prononce un **go conditionnel** : les 30 k€ de dépassement sont absorbés sur la provision du stage suivant, et un point chiffré est ajouté à G4. Tuer ici aurait jeté 267 k€ pour un produit encore rentable ; ne rien décider aurait laissé la dérive s'installer.

![Dessin 4 : coûts cumulés prévu (bleu) et réalisé (orange) aux portes G1 à G4, courbes de 20 à 690 k€ prévus et zoom sur G3 montrant 240 k€ prévus contre 267 k€ réels, écart 27 k€ soit 11,3 %](img/stage-gate-exemple-couts.svg)

**Sur le graphe.** Les deux courbes se superposent jusqu'à G2 (20 et 62 k€, écart invisible à l'échelle) puis se séparent à G3. La séparation est trop faible pour être lue sur la courbe principale — d'où le panneau de zoom à droite : les barres 240 et 267 k€ rendent l'écart visible, et l'écart relatif se recalcule : 27 / 240 = 11,3 %, la même valeur que le calcul de l'étape 3. La pointillée orange s'arrête à G3 : c'est là que la décision a été prise, avant le mur de l'industrialisation à 690 k€.

# Pièges classiques

> **Piège classique** : la porte tampon en caoutchouc. Tous les dossiers passent, la gate n'est qu'une formalité de communication. Contre-exemple chiffré : sur 30 projets présentés en un an, 30 go — puis 12 tués à G3 après avoir coûté 240 k€ chacun. Tuer ces 12 à G1 ou G2, quand leurs signaux étaient déjà là, aurait coûté 60 k€ chacune : 12 × (240 − 60) = 2 160 k€ dépensés pour rien. Détecteur : un taux de survie de 100 % sur une année.

> **Piège n°2** : des critères qualitatifs (« marché porteur », « bonne équipe »). Deux projets notés 4/5 sur un « marché porteur » non défini : l'un adresse un marché de 2 M€, l'autre de 40 M€. La même note pour des potentiels qui varient d'un facteur 20 prouve que le critère ne mesure rien. Détecteur : un critère auquel deux décideurs peuvent donner la même note pour des situations très différentes.

> **Piège n°3** : supprimer le recycle et trancher en binaire go / kill. À G2, une étude de marché à 40 k€ est jugée trop optimiste : en binaire, on tue un projet qui valait 950 k€ de valeur attendue, puis on en relance un équivalent six mois plus tard avec une étude refaite à 60 k€. Le recycle coûte ici la mise à jour seule, soit environ 15 % du coût du stage — 100 % du stage n'a pas été perdu. Détecteur : des archives de gates qui ne contiennent que des « go » et des « kill », jamais de dossier représenté.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le prix du kill tardif

Un portefeuille suit le plan de coûts du dessin 3 (20, 40, 180, 450, 310 k€ ; cumuls 20, 60, 240, 690, 1 000 k€). Un projet présente dès G1 des signaux faibles : marché adressable deux fois plus petit que prévu.

1. Calculer la part du budget total déjà dépensée à chaque porte.
2. Le projet est finalement tué après G4. Combien aurait-il coûté de le tuer à G1, et quelle est l'économie manquée ?
3. Où l'effort de rigueur décisionnelle doit-il porter en priorité ?

**Solution.**

1. Les parts se calculent cumul divisé par budget total : 20 / 1 000 = 2 % à G1, 6 % à G2, 24 % à G3, 69 % à G4, 100 % à G5.
2. Coût d'un kill après G4 : 690 k€ ; à G1 : 20 k€. Économie manquée :

$$690 - 20 = 670 \text{ k€}$$

3. Avant G3 : jusqu'à cette porte, un kill ne coûte au plus que 24 % du budget ; ensuite chaque semaine de survie d'un dossier condamné coûte près de trois fois plus cher que tout ce qui précède.

![Dessin 7 : part du budget déjà dépensée à chaque porte, 2 %, 6 %, 24 %, 69 % et 100 %, avec la zone de kill bon marché jusqu'à G3](img/stage-gate-kill-couts.svg)

**Sur le graphe.** La barre de G4 (69 %) est presque trois fois la barre de G3 (24 %) : le saut vient du stage d'industrialisation à 450 k€. Le calcul 690 − 240 = 450 k€ retrouve exactement ce saut : c'est le surcoût d'un kill qui traîne d'une seule porte. La zone verte matérialise la règle : décider dur quand c'est encore bon marché.

## Exercice 2 — Le score pondéré de la porte G2

Une porte G2 s'appuie sur cinq critères pondérés : adéquation marché (30 %), avantage technique (25 %), synergie production (15 %), risque (15 %), ROI (15 %). Chaque critère est noté de 1 à 5. Un projet obtient 4, 3, 4, 2 et 3. Le seuil go est de 3,50.

1. Calculer le score pondéré.
2. Le projet passe-t-il ?
3. L'équipe peut renforcer un seul critère d'un point avant la revue. Lequel choisir, et quel est le nouveau score ?

**Solution.**

1. Chaque note est multipliée par son poids, puis on additionne :

$$S = 4 \times 0{,}30 + 3 \times 0{,}25 + 4 \times 0{,}15 + 2 \times 0{,}15 + 3 \times 0{,}15 = 3{,}30$$

2. 3,30 < 3,50 : le projet ne passe pas en l'état. La porte prononce un **recycle** : l'écart est chiffré à 0,20 point et les manques sont listés.
3. Vérifions les trois candidats : le risque (2 → 3) rapporte 0,15 point, le ROI (3 → 4) rapporte 0,15 point, l'adéquation marché (4 → 5) rapporte 0,30 point :

$$3{,}30 + 0{,}30 = 3{,}60 \geq 3{,}50$$

Seul le renforcement de l'adéquation marché suffit : nouveau score 3,60, la porte peut dire go au prochain passage. ✓

![Dessin 8 : barre empilée des contributions 1,20, 0,75, 0,60, 0,30 et 0,45 donnant un total de 3,30, sous la ligne de seuil go à 3,50, avec l'action recycle qui mène à 3,60](img/stage-gate-score-poids.svg)

**Sur le graphe.** Le haut de la barre empilée (3,30) reste sous la pointillée du seuil (3,50) : l'écart visuel, 0,20 point, est le même que le calcul 3,50 − 3,30. La légende montre où le levier est le plus fort : la tranche bleue (marché, poids 30 %) pèse à elle seule 0,30 point par cran — un cran de plus la fait franchir la ligne, ce qu'aucun critère de poids 15 % ne peut faire seul.

## Exercice 3 — Arbitrer un portefeuille de trois projets à la gate (exercice pivot : décision)

À la porte G2 (entrée en développement), un comité doit répartir un budget de 500 k€ entre trois dossiers. Chaque dossier peut recevoir go, recycle ou kill. Les données de l'étape de développement :

| Projet | Coût du stage | Valeur actualisée attendue | Score pondéré |
|---|---|---|---|
| A — étanchéité nouvelle génération | 180 k€ | 950 k€ | 4,1 |
| B — variante export | 180 k€ | 400 k€ | 3,2 |
| C — plateforme modulaire | 240 k€ | 1 400 k€ | 4,6 |

1. Calculer le ratio valeur / coût R de chaque projet.
2. Énumérer les combinaisons finançables avec 500 k€ et comparer leur valeur totale.
3. Prononcer une décision par projet (go, recycle, kill) et la justifier.

![Dessin 5 : trois cartes de projets A, B et C devant la porte G2 avec coûts 180, 180 et 240 k€, valeurs 950, 400 et 1 400 k€, scores 4,1, 3,2 et 4,6, sous un budget de 500 k€](img/stage-gate-portefeuille.svg)

**Solution.**

1. Chaque ratio divise la valeur attendue par le coût du stage :

$$R_A = \frac{950}{180} \approx 5{,}28 \qquad R_B = \frac{400}{180} \approx 2{,}22 \qquad R_C = \frac{1\,400}{240} \approx 5{,}83$$

2. Les sept combinaisons possibles :

```python run
budget = 500
projets = [
    ("A — étanchéité",      180,   950, 4.1),
    ("B — variante export", 180,   400, 3.2),
    ("C — plateforme",      240, 1_400, 4.6),
]
print(f"{'Projet':<22}{'Coût':>6}{'Valeur':>8}{'R':>7}")
for n, c, v, s in projets:
    print(f"{n:<22}{c:>6}{v:>8}{v/c:>7.2f}")

print("\nCombinaisons (budget 500 k€) :")
combos = [
    ("A seul", [0]), ("B seul", [1]), ("C seul", [2]),
    ("A + B", [0, 1]), ("A + C", [0, 2]), ("B + C", [1, 2]),
    ("A + B + C", [0, 1, 2]),
]
for nom, idx in combos:
    c = sum(projets[i][1] for i in idx)
    v = sum(projets[i][2] for i in idx)
    ok = "dans le budget" if c <= budget else "DEPASSE le budget"
    print(f"{nom:<10} coût {c:>4} k€  valeur {v:>5} k€  R = {v/c:>5.2f}  ({ok})")
```

Le script affiche A + C comme la meilleure combinaison finançable : 420 k€ engagés, 2 350 k€ de valeur attendue, ratio de portefeuille :

$$R_{A+C} = \frac{950 + 1\,400}{180 + 240} = \frac{2\,350}{420} \approx 5{,}60$$

3. Décisions :
- **A : go.** Ratio 5,28, score 4,1 au-dessus du seuil : aucun manque signalé.
- **C : go.** Ratio 5,83, le meilleur, mais risque technique élevé : go avec condition — un point d'essai chiffré ajouté à G3, faute de quoi le dossier repasse en recycle.
- **B : kill** (ou mise en file avec relance du business case export). Ratio 2,22 : chaque euro engagé rapporte 2,2 € contre 5,6 € pour la combinaison retenue. Le financer (A + B = 360 k€) ne donnerait que 1 350 k€ de valeur et laisserait 140 k€ improductifs ; financer A + B + C coûterait 600 k€, au-dessus de l'enveloppe.

![Dessin 6 : barres de coût (bleu) et de valeur (vert) par projet, ratios 5,28, 2,22 et 5,83, et la combinaison retenue A + C à 420 k€ pour 2 350 k€](img/stage-gate-arbitrage.svg)

**Sur le graphe.** La barre verte de B (400) est à peine plus haute que sa barre bleue (180) : le ratio 400 / 180 = 2,22 se lit comme ce faible rapport de hauteurs. Pour A et C, la barre verte domine largement la bleue (950 / 180 et 1 400 / 240). La somme des deux grandes barres vertes, 2 350 k€, divisée par la somme des bleues, 420 k€, redonne le ratio de portefeuille 5,60 écrit plus haut. ✓

# Ce qu'il faut retenir

- Une gate tranche la valeur, elle ne mesure pas l'avancement.

  - $\boldsymbol{\text{décision} \in \{\text{go},\ \text{recycle},\ \text{kill}\}}$
- Le coût cumulé aux portes est la ligne de base de la décision : tuer tard coûte cher.

  - $\boldsymbol{C_{\text{cum},n} = C_0 + C_1 + \cdots + C_n}$
- Le taux de survie d'une porte révèle si le portefeuille filtre vraiment.

  - $\boldsymbol{S_k = \dfrac{N_{\text{passés}}}{N_{\text{présentés}}}}$
- Un dossier se compare par sa valeur rapportée à ce qu'il coûte encore.

  - $\boldsymbol{R = \dfrac{V}{C}}$
- Un score de porte pondère chaque critère avant de sommer : les poids décident.

  - $\boldsymbol{S = \sum_i p_i \times n_i}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir qui décide et quand | Stages séparés par des gates go / kill / recycle | Ce que la méthode représente |
| Éviter la porte tampon | Critères de sortie chiffrés : coût, score, marge | Règle 1 |
| Choisir où concentrer la sévérité | Coûts croissants par stage, cumul à chaque porte | Règle 2 |
| Diagnostiquer mon portefeuille | Taux de survie $S_k = N_{\text{passés}} / N_{\text{présentés}}$ | Règle 3 |
| Noter un dossier à une porte | Score pondéré $S = \sum p_i n_i$, seuil go | Exercice 2 |
| Arbitrer un budget entre projets | Ratio $R = V/C$ par projet et par combinaison | Exercice 3 |
| Réagir à un dépassement modéré | Go conditionnel avec plan de rattrapage chiffré | Exemple travaillé |
| Ne pas jeter un dossier réparable | Recycle : manques chiffrés + délai de retour | Piège n°3 |

# Ressources et liens

- [Stage-Gate expliqué (Cooper) — recherche YouTube](https://www.youtube.com/results?search_query=stage+gate+process+cooper+explained)
- [Stage-Gate et développement de nouveau produit — recherche YouTube](https://www.youtube.com/results?search_query=stage+gate+new+product+development+francais)
- [Arbitrage de portefeuille go kill — recherche YouTube](https://www.youtube.com/results?search_query=project+portfolio+gate+review+go+kill)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
