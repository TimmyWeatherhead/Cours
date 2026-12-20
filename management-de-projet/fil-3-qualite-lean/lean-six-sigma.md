---
id: Timmy-MGT-QLE-LSIX-001
titre: Lean Six Sigma : éliminer les défauts d'un processus avec la démarche DMAIC
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [industrie, dmaic, six-sigma]
ordre: 3
resume: La démarche DMAIC appliquée à une ligne d'usinage qui produit trop de défauts : mesurer la capabilité (Cp, Cpk), compter les défauts (DPMO, niveau sigma), chiffrer les gaspillages et verrouiller le gain avec une carte de contrôle.
---

> **Fil rouge 3 (Qualité & Lean)** · **Référentiel : ISO 13053-1:2011 et ISO 13053-2:2011 (Six Sigma, démarche DMAIC), ISO 18404:2015 (compétences, ceintures)** · **Vient de** : [Lean](lean.md), [Kaizen](kaizen.md) · **Sert à** : [CMMI](cmmi.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.06 « Production - Méthodes », R3.04 « Mathématiques appliquées et outils scientifiques » (statistiques, capabilité) et R3.08 « Organisation et pilotage industriel » ; référentiel du métier : ISO 13053-1:2011 (démarche DMAIC) et ISO 13053-2:2011 (outils et techniques), confirmées en 2022, et ISO 18404:2015 (compétences Lean et Six Sigma), confirmée en 2025

**À la fin de ce cours, vous saurez :**

- situer une action dans la démarche DMAIC (exercice 1) ;
- calculer des DPMO, un niveau sigma et un rendement cumulé (exercices 2 et 5) ;
- calculer Cp et Cpk, puis choisir entre réglage et dispersion (exercices 3 et 4) ;
- choisir la taille d'un prélèvement pour une carte de contrôle (exercice 6) ;
- décider d'un investissement à partir du Cpk attendu (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème de terrain : le processus qui produit des défauts

Une ligne d'usinage livre ses carters, et pourtant chaque semaine la même scène revient : pièces hors tolérance, rebuts, retouches, tris d'urgence.

Le responsable de production « sent » que la machine dérive. Le régleur « sait » qu'il faut retoucher après chaque changement de lot. Mais personne ne chiffre le problème, ni ne prouve sa cause.

Les deux maillons précédents du fil ont apporté chacun une pièce :

- le [Lean](lean.md) donne le vocabulaire du gaspillage (*muda*) et le réflexe d'aller sur le terrain (*gemba*) ;
- le [Kaizen](kaizen.md) donne le rythme de l'amélioration continue, le cycle PDCA.

Six Sigma apporte ce qui leur manque : une **mesure du défaut**, une **méthode de projet** pour le réduire, et une **preuve** que le gain tient dans le temps.

Six Sigma est né chez Motorola dans les années 1980, d'un constat simple : un processus « correct » à 99 % produit encore 10 000 pièces défectueuses par million.

L'idée est de raisonner en **dispersion** : l'écart type, noté $\sigma$ (sigma), mesure l'étalement des cotes autour de leur moyenne. L'objectif est que la tolérance du client contienne six écarts types de chaque côté de la cible : d'où le nom.

Avec la convention de la table Six Sigma (décalage de 1,5 σ, expliqué plus loin), ce niveau correspond à 3,4 défauts par million d'opportunités.

::: facile
Une machine fait des pièces avec des défauts.
On trie les pièces chaque semaine.
Le problème revient toujours.
Une méthode cherche la cause des défauts.
Son nom vient de la lettre grecque **sigma**.
:::

## Ce que le mot « sigma » veut dire ici

Pour une cote usinée, le client fixe une **tolérance** : une limite de spécification inférieure (LSI) et une limite de spécification supérieure (LSS). Toute pièce entre les deux est bonne ; toute pièce dehors est un **défaut**.

La production réelle forme une **distribution**, que l'on modélise par une loi normale :

- sa **moyenne** $\mu$ dit où le processus est centré ;
- son **écart type** $\sigma$ dit combien les cotes se dispersent.

Le défaut est le recouvrement de deux objets mesurables : la tolérance, qui vient du client, et la distribution, qui vient du processus.

$$\text{défaut} \iff \text{cote} \notin [\text{LSI}\,;\,\text{LSS}]$$

Toute la démarche Six Sigma joue sur deux leviers :

- **centrer** la moyenne $\mu$ sur la cote nominale, ce qui coûte un réglage ;
- **réduire** l'écart type $\sigma$, ce qui coûte de l'ingénierie (outil, machine, méthode).

Confondre les deux leviers est l'une des erreurs les plus chères du métier : on achète une machine quand un réglage suffisait.

::: facile
Le client donne une tolérance : 2 limites.
Les pièces sont un peu différentes les unes des autres.
La lettre **sigma** mesure ces différences.
On **centre** les pièces sur la cible.
On **réduit** les différences.
:::

## DMAIC : un projet structuré, pas une chasse aux idées

La norme ISO 13053-1 décrit la démarche : chaque réduction de défauts est un **projet**, souvent de 3 à 6 mois, mené en cinq phases :

- **Define** (définir) ;
- **Measure** (mesurer) ;
- **Analyze** (analyser) ;
- **Improve** (améliorer) ;
- **Control** (maîtriser).

Le projet est piloté par un praticien formé, avec une équipe de terrain. La norme ISO 18404 décrit ses compétences par niveau de « ceinture » : Green Belt (à temps partiel) ou Black Belt (à temps plein). Chaque phase a un livrable qui ouvre la suivante.

```mermaid
flowchart TB
    D["Define<br/>définir le problème<br/>et le CTQ client"]
    M["Measure<br/>mesurer la performance<br/>DPMO, capabilité"]
    A["Analyze<br/>prouver les causes<br/>racines"]
    I["Improve<br/>corriger<br/>et vérifier"]
    C["Control<br/>standardiser<br/>carte de contrôle"]
    D --> M --> A --> I --> C
    C -->|"nouvelle dérive"| D
```

Par rapport à un chantier Kaizen, DMAIC apporte la **preuve**. Un chantier Kaizen améliore souvent vite et bien, mais sans toujours mesurer avant ni contrôler après : on ne sait pas dire combien vaut le gain, ni s'il dure.

DMAIC impose une ligne de base chiffrée (Measure) et un verrouillage instrumenté (Control).

::: facile
Chaque progrès est un projet de 3 à 6 mois.
Le projet suit 5 étapes.
On décrit le problème et on mesure.
On cherche la cause et on la corrige.
Puis on vérifie que le progrès tient.
On mesure avant et après : on a une **preuve**.
:::

## Ce que Six Sigma ne sait pas faire

Six Sigma réussit quand un processus **répétitif et mesurable** produit un défaut quantifiable : usinage, assemblage, câblage, facturation, logistique. Il échoue dans trois cas :

- **le défaut vient de la conception** : aucun réglage ne rattrape un alésage impossible à usiner ; on passe à la conception pour Six Sigma (DFSS, *Design for Six Sigma*) ;
- **le processus n'est pas stabilisé** : réduire $\sigma$ d'un flux chaotique n'a pas de sens ; on standardise d'abord avec les outils du Lean ;
- **les données manquent ou sont fausses** : un DMAIC sur des mesures non fiables donne des conclusions fausses, avec une assurance parfaite.

C'est pourquoi les deux démarches se combinent en **Lean Six Sigma** : le Lean fluidifie et stabilise le flux, Six Sigma réduit la variabilité.

> **À retenir** : Six Sigma transforme « il y a trop de défauts » en un projet chiffré. On mesure la dispersion ($\sigma$), on la compare à la tolérance (Cp, Cpk) et on compte les défauts (DPMO). Puis on prouve les causes, on corrige et on verrouille avec une carte de contrôle.

::: facile
Cette méthode marche bien pour un travail répété et mesurable.
Elle marche mal pour un travail unique.
:::

# Les règles et les indicateurs

## La démarche DMAIC, phase par phase

Chaque phase prévient un échec précis du terrain :

- **Define** prévient le projet flou : une charte signée fixe le problème, le périmètre, l'objectif chiffré et le CTQ (*Critical To Quality*, la caractéristique critique pour le client) ;
- **Measure** prévient l'intuition : on ne discute pas des causes avant d'avoir une mesure fiable, car un instrument mal réglé fait corriger la mauvaise machine ;
- **Analyze** prévient le coupable désigné : les causes sont testées contre les données, pas contre l'ancienneté de l'opérateur ;
- **Improve** prévient l'action non prouvée : chaque contre-mesure est validée sur un périmètre restreint avant d'être généralisée ;
- **Control** prévient la perte du gain : sans standard ni carte de contrôle, la dérive revient en quelques semaines.

![Dessin 1 : le cycle DMAIC, cinq phases avec chacune son livrable (charte, ligne de base, causes chiffrées, nouveau σ, capabilité tenue) et une boucle de retour vers Define quand une nouvelle dérive apparaît](img/lean-six-sigma-dmaic.svg)

**Sur le schéma.**

- **Cinq cases.** Les phases s'enchaînent par leurs livrables, pas par le calendrier : on n'entre en Measure qu'avec une charte signée, en Improve qu'avec une cause prouvée.
- **Boucle en pointillé.** Un processus vivant dérive de nouveau ; chaque nouvelle dérive ouvre un nouveau DMAIC.
- **Interprétation.** C'est le cycle PDCA du Kaizen, outillé et chiffré.

## Cp et Cpk : la capabilité du processus

La **capabilité** répond à la question du client : « votre processus peut-il tenir ma tolérance ? ». On compare la largeur de la tolérance à la largeur de la distribution, prise égale à $6\sigma$ : trois écarts types de chaque côté de la moyenne.

Le premier indice, la **capabilité potentielle**, est le quotient de ces deux largeurs :

$$\text{Cp} = \frac{\text{LSS} - \text{LSI}}{6\sigma}$$

Le Cp ne regarde pas où se trouve la moyenne :

- $\text{Cp} = 1{,}00$ : la tolérance contient exactement six $\sigma$ ;
- $\text{Cp} = 1{,}67$ : elle en contient dix, il reste de la marge.

Un processus peu dispersé peut pourtant être faux : décentré, il fabrique des défauts malgré un bon Cp.

Le second indice, la **capabilité réelle** Cpk, le détecte. On prend la distance de la moyenne à la **limite la plus proche**, divisée par $3\sigma$ :

$$\text{Cpk} = \frac{\min(\text{LSS} - \mu\,;\,\mu - \text{LSI})}{3\sigma}$$

Si le processus est centré, $\text{Cpk} = \text{Cp}$ ; plus il se décentre, plus le Cpk baisse.

Deux règles d'atelier en découlent :

- exiger $\text{Cpk} \geq 1{,}33$ sur une caractéristique critique, exigence courante des clients de l'automobile ;
- lire toujours Cp et Cpk **ensemble** : un grand écart entre eux trahit un décentrage, à corriger par un réglage avant d'investir dans une machine.

Les indices de la norme ISO 22514 distinguent la capabilité Cpk d'un processus **stable** de la performance Ppk d'un processus quelconque. Dans ce cours, on calcule tout avec l'écart type des mesures relevées.

![Dessin 2 : la distribution du processus dans la tolérance de 49,970 à 50,030 mm ; centré avec σ = 0,010 mm, Cp = 1,00 ; le même processus décentré de 8 µm garde son Cp mais chute à Cpk = 0,73, avec 1,4 % de pièces hors tolérance](img/lean-six-sigma-capabilite.svg)

**Ce que cela représente.**

- **Données.** Tolérance $[49{,}970\,;\,50{,}030]$ mm ; processus d'écart type $\sigma = 0{,}010$ mm, centré à 50,000 mm (bleu), puis décalé de 8 µm à 50,008 mm (orange).
- **Méthode.** $\text{Cp} = \dfrac{0{,}060}{6 \times 0{,}010}$ ; pour le décalé, $\text{Cpk} = \dfrac{50{,}030 - 50{,}008}{3 \times 0{,}010} = \dfrac{0{,}022}{0{,}030}$.
- **Résultat.** $\text{Cp} = 1{,}00$ dans les deux cas ; $\text{Cpk} = 1{,}00$ centré, $\text{Cpk} \approx 0{,}73$ décalé, avec $1 - \Phi(2{,}2) \approx 1{,}4\ \%$ de pièces au-delà de la LSS.
- **Interprétation.** La zone rouge apparaît sans que la dispersion ait changé : un simple réglage rendrait ces pièces bonnes.

## DPMO et niveau sigma : compter les défauts

Le Cp dit ce que le processus **peut** faire ; les DPMO disent ce qu'il **fait**. On rapporte le nombre de défauts au nombre d'**opportunités** de défaut (une opportunité est une caractéristique contrôlée), puis on ramène au million :

$$\text{DPMO} = \frac{\text{nombre de défauts}}{\text{nombre d'unités} \times \text{opportunités par unité}} \times 1\,000\,000$$

Le **niveau sigma** traduit les DPMO en une échelle commune. On note $\Phi$ la fonction de répartition de la loi normale centrée réduite et $p$ la part de défauts :

- on cherche le nombre $z$ tel que la part de la courbe au-delà de $z$ vaille $p$, c'est-à-dire $1 - \Phi(z) = p$ ;
- on ajoute 1,5 : le niveau sigma vaut $z + 1{,}5$.

Le **décalage de 1,5 σ** est une convention de la table Six Sigma : la table suppose qu'à long terme, la moyenne d'un processus dérive de 1,5 écart type. Le niveau sigma est un niveau « court terme », la part de défauts est observée « long terme ».

:::: calcul Le niveau 3 sigma et le niveau 6 sigma dans la table

- [3] Pour un niveau sigma $N$, la table place la limite à $z = N - 1{,}5$ écarts types de la moyenne décalée :

  $$z = N - 1{,}5$$

- [4] Pour $N = 3$, on retranche le décalage :

  $$z = 3 - 1{,}5 = 1{,}5$$

- [3] La part de défauts est l'aire de la courbe au-delà de $z$ ; la table de la loi normale donne $\Phi(1{,}5) \approx 0{,}933193$ :

  $$p = 1 - \Phi(1{,}5) \approx 0{,}066807$$

- [4] On ramène au million :

  $$\text{DPMO} = 0{,}066807 \times 1\,000\,000 = 66\,807$$

- [4] Pour $N = 6$, le même calcul donne $z = 6 - 1{,}5 = 4{,}5$, puis :

  $$1 - \Phi(4{,}5) \approx 0{,}0000034$$

- [1] Résultat :

  $$3\sigma \leftrightarrow 66\,807 \text{ DPMO} \qquad 6\sigma \leftrightarrow 3{,}4 \text{ DPMO}$$

::::

![Dessin 3 : échelle des niveaux sigma, 2σ = 308 538 DPMO, 3σ = 66 807, 4σ = 6 210, 5σ = 233, 6σ = 3,4 ; le projet du chapitre démarre à 48 000 DPMO, soit 3,2σ](img/lean-six-sigma-dpmo.svg)

**Ce que cela représente.**

- **Données.** La table standard : 308 538, 66 807, 6 210, 233 et 3,4 DPMO pour les niveaux 2 à 6.
- **Méthode.** On divise chaque valeur par la suivante, par exemple $\dfrac{66\,807}{6\,210} \approx 10{,}8$.
- **Résultat.** $\dfrac{308\,538}{66\,807} \approx 4{,}6$, puis $10{,}8$, $26{,}7$ et $\dfrac{233}{3{,}4} \approx 68{,}5$ : l'échelle des barres est logarithmique.
- **Interprétation.** Passer de 3σ à 4σ n'est pas un gain de 33 % : c'est diviser les défauts par 10, en réduisant $\sigma$ d'un quart ($\frac{3}{4} = 0{,}75$).

Le projet de ce chapitre part de 48 000 DPMO, soit environ 3,2σ : un processus ordinaire d'atelier.

## La carte de contrôle : la voix du processus dans le temps

La capabilité est une photo ; la **carte de contrôle** est un film. C'est l'outil de la maîtrise statistique des processus (MSP), décrit par la norme ISO 7870-2 (cartes de Shewhart).

On prélève régulièrement des **sous-groupes** de $n$ pièces, souvent $n = 5$. On porte la moyenne $\bar{X}$ de chaque sous-groupe sur le graphique, avec trois lignes calculées à partir du processus lui-même, et non de la tolérance :

$$\text{UCL} = \mu + 3\frac{\sigma}{\sqrt{n}}$$

La limite basse se place symétriquement sous la moyenne :

$$\text{LCL} = \mu - 3\frac{\sigma}{\sqrt{n}}$$

UCL et LCL (*upper* et *lower control limit*) sont les limites de contrôle supérieure et inférieure ; la ligne centrale CL vaut $\mu$.

- **Pourquoi $\sqrt{n}$.** La moyenne de $n$ pièces se disperse moins qu'une pièce seule : son écart type vaut $\sigma / \sqrt{n}$. Plus le sous-groupe est grand, plus les limites se resserrent.
- **Pourquoi 3.** Pour une loi normale, $P(|Z| \leq 3) \approx 0{,}9973$ : sans cause particulière, 997 points sur 1 000 restent entre les limites.

Deux signaux déclenchent un arrêt et une recherche de cause :

- **un point hors des limites**, que le hasard seul ne produit qu'environ 3 fois sur 1 000 ;
- **une série anormale**, par exemple 2 points sur 3 consécutifs au-delà de 2 écarts types, ou 7 points consécutifs du même côté de la moyenne.

![Dessin 4 : carte de contrôle avec UCL = μ + 3σ/√n, CL = μ et LCL = μ − 3σ/√n ; une dérive montante, puis un point hors limite marqué d'une croix qui déclenche l'arrêt](img/lean-six-sigma-carte-controle.svg)

**Sur le graphe.**

- **Points dans les limites.** Ils oscillent sous l'effet des **causes communes**, le bruit normal du processus : on ne cherche pas de coupable, on améliore le système.
- **Point marqué d'une croix.** Il signale une **cause spéciale** (outil usé, lot de matière différent, réglage oublié) : on arrête et on cherche.
- **Interprétation.** Règle de Shewhart : agir sur une cause spéciale quand elle apparaît, sur le système quand la carte est stable. Régler la machine à chaque point un peu haut amplifie le bruit.

## Les 8 gaspillages : DOWNTIME

Un processus peut devenir capable et rester ruineux. Le système de production de Toyota (Taiichi Ōno) a classé sept gaspillages ; on y ajoute aujourd'hui les talents non exploités.

L'acronyme anglais **DOWNTIME** retient les huit : *Defects*, *Overproduction*, *Waiting*, *Non-utilized talent*, *Transportation*, *Inventory*, *Motion*, *Extra-processing*.

Six Sigma traite en profondeur le premier, les défauts. Mais un DMAIC sérieux chiffre les huit au démarrage, car ils s'entretiennent :

- les stocks cachent les défauts ;
- les défauts créent des transports et des retouches ;
- la surproduction fabrique des défauts en série.

![Dessin 5 : les 8 gaspillages DOWNTIME avec un exemple d'atelier d'usinage pour chacun : défauts, surproduction, attentes, talents non exploités, transports, stocks, mouvements inutiles, traitements superflus](img/lean-six-sigma-gaspillages.svg)

**Ce que cela représente.**

- **Données.** 2 semaines d'en-cours devant la machine (case I, stocks) ; une pièce attend en moyenne la durée de l'en-cours avant d'être contrôlée.
- **Méthode.** Délai de détection d'un défaut, en jours : $d = 2 \times 7$.
- **Résultat.** $d = 14$ jours de pièces produites avec le défaut avant qu'il ne soit vu.
- **Interprétation.** Réduire les gaspillages de flux (Lean) rend la mesure plus rapide, donc le DMAIC plus efficace.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| $\mu$ (mu) | Moyenne du processus, son centrage | Alésage moyen à 50,010 mm pour une nominale de 50,000 mm |
| $\sigma$ (sigma) | Écart type, la dispersion du processus | 0,012 mm |
| LSI / LSS | Limites de spécification inférieure / supérieure (tolérance du client) | 49,970 mm / 50,030 mm |
| Cp | Capabilité potentielle : tolérance divisée par $6\sigma$, sans regarder le centrage | 0,83 : la tolérance ne contient que $5\sigma$ |
| Cpk | Capabilité réelle : distance à la limite la plus proche divisée par $3\sigma$ | 0,56 : le décentrage aggrave le défaut de capabilité |
| DPU | Défauts par unité | 0,048 défaut par carter |
| DPMO | Défauts par million d'opportunités | 48 000 DPMO, soit environ 3,2σ |
| CTQ | Caractéristique critique pour le client (*Critical To Quality*) | L'alésage du carter, pas l'épaisseur de peinture |
| $\bar{X}$ | Moyenne d'un sous-groupe, un point de la carte de contrôle | Moyenne de 5 pièces par jour |
| UCL / LCL | Limites de contrôle haute et basse, $\mu \pm 3\sigma/\sqrt{n}$ | 50,026 mm / 49,994 mm |
| Green Belt / Black Belt | Praticien formé (ISO 18404) qui pilote un DMAIC, à temps partiel ou à temps plein | Le technicien méthodes, libéré à 50 % de son temps |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    L["Lean et Kaizen<br/>valeur, gaspillages,<br/>amélioration continue"]
    S["Six Sigma<br/>DMAIC, σ, DPMO,<br/>capabilité"]
    C2["CMMI<br/>maturité des processus<br/>de l'artisanat au mesuré"]
    L --> S --> C2
```

Ce cours prolonge les deux maillons précédents du fil :

- le [Lean](lean.md) : qu'est-ce que la valeur pour le client, quels gaspillages ?
- le [Kaizen](kaizen.md) : améliorer petit et souvent, avec ceux qui font le travail.

Un Kaizen sans mesure ne prouve rien ; une statistique sans terrain ne change rien. Le DMAIC greffe la rigueur de la mesure sur le rythme de l'amélioration continue.

Vers l'aval, la démarche prépare [CMMI](cmmi.md). Les niveaux 4 et 5 de CMMI demandent des processus **gérés quantitativement**. On connaît leur $\sigma$, on suit leur capabilité. Leurs cartes de contrôle détectent les dérives avant le client.

La même idée sert dans les autres fils. Suivre un planning ou une [valeur acquise](../fil-4-pilotage/evm.md), c'est aussi comparer une mesure à une référence pour voir une dérive à temps.

# Exemple travaillé

**La situation.** Un atelier usine un alésage de carter à la cote nominale de 50,000 mm. La tolérance est de ± 0,030 mm : LSI = 49,970 mm et LSS = 50,030 mm.

Le client a renvoyé deux lots le mois dernier. La ligne produit 3 200 pièces par semaine ; trier et retoucher une pièce défectueuse coûte 8 € en moyenne.

Le directeur industriel lance un projet DMAIC de 12 semaines, piloté par un Green Belt à mi-temps, avec le régleur, le responsable qualité et le chef d'atelier.

![Dessin 6 : distribution des cotes de l'alésage avant (μ = 50,010 mm, σ = 0,012 mm, courbe bleue) et après (μ = 50,001 mm, σ = 0,008 mm, courbe verte) le DMAIC, avec la tolérance et la zone de rebut](img/lean-six-sigma-exemple-distribution.svg)

**Étape 1 — Define.** L'équipe cadre le problème :

- le CTQ est l'alésage, car le client n'a jamais réclamé sur une autre cote ;
- le périmètre est une machine, la M4 ;
- l'objectif est écrit en chiffres : diviser les défauts par dix en 12 semaines.

La ligne de base porte sur les 4 dernières semaines : $4 \times 3\,200 = 12\,800$ pièces produites, dont 614 défectueuses. Chaque pièce a une seule opportunité de défaut, l'alésage.

:::: calcul DPMO, niveau sigma et coût de non-qualité de départ

- [3] La part de défauts est le quotient des défauts par les pièces :

  $$p = \frac{614}{12\,800}$$

- [4] La division donne :

  $$p \approx 0{,}047969$$

- [2] On ramène au million :

  $$\text{DPMO} = 0{,}047969 \times 1\,000\,000 \approx 47\,969 \approx 48\,000$$

- [3] Le niveau sigma demande $z$ tel que $1 - \Phi(z) = p$, c'est-à-dire $\Phi(z) = 1 - 0{,}047969 = 0{,}952031$ ; la table de la loi normale donne :

  $$z \approx 1{,}66$$

- [4] On ajoute le décalage de 1,5 :

  $$1{,}66 + 1{,}5 = 3{,}16 \approx 3{,}2$$

- [3] Les 614 pièces sont comptées sur 4 semaines : on divise par 4 pour avoir le coût de non-qualité d'une semaine.

  $$C_{\text{sem}} = \frac{614 \times 8}{4} = \frac{4\,912}{4} = 1\,228$$

- [4] Sur 52 semaines :

  $$1\,228 \times 52 = 63\,856$$

- [1] Résultat :

  $$\text{DPMO} \approx 48\,000 \qquad 3{,}2\sigma \qquad C_{\text{sem}} = 1\,228\ \text{€}$$

::::

Le coût de non-qualité vaut 1 228 € par semaine, environ 64 k€ par an : la charte est signée sur cette base. Un niveau de 3,2σ est typique d'un atelier dont la cote n'est pas suivie.

**Étape 2 — Measure.** Avant toute analyse de cause, on vérifie l'instrument : le comparateur est réétalonné. On relève ensuite 100 pièces, en 20 sous-groupes de 5, un par jour de production.

On trouve $\mu = 50{,}010$ mm et $\sigma = 0{,}012$ mm : c'est la courbe bleue du dessin 6.

:::: calcul Capabilité et défauts attendus avant le projet

- [3] La largeur de la tolérance vaut :

  $$\text{LSS} - \text{LSI} = 50{,}030 - 49{,}970 = 0{,}060$$

- [2] La capabilité potentielle :

  $$\text{Cp} = \frac{0{,}060}{6 \times 0{,}012} = \frac{0{,}060}{0{,}072} \approx 0{,}83$$

- [4] Distances de la moyenne aux deux limites :

  $$\text{LSS} - \mu = 0{,}020 \qquad \mu - \text{LSI} = 0{,}040$$

- [2] La plus petite est 0,020 mm, d'où la capabilité réelle :

  $$\text{Cpk} = \frac{0{,}020}{3 \times 0{,}012} = \frac{0{,}020}{0{,}036} \approx 0{,}56$$

- [3] On exprime chaque distance en écarts types, c'est la variable centrée réduite :

  $$z_{\text{haut}} = \frac{0{,}020}{0{,}012} \approx 1{,}667 \qquad z_{\text{bas}} = \frac{0{,}040}{0{,}012} \approx 3{,}333$$

- [4] La calculatrice (ou le script) donne les aires au-delà de chaque limite :

  $$1 - \Phi(1{,}667) \approx 0{,}0478 \qquad 1 - \Phi(3{,}333) \approx 0{,}0004$$

- [3] On additionne les deux queues :

  $$p \approx 0{,}0478 + 0{,}0004 = 0{,}0482$$

- [1] Résultat :

  $$\text{Cp} \approx 0{,}83 \qquad \text{Cpk} \approx 0{,}56 \qquad p \approx 4{,}8\ \%$$

::::

**Ce que cela représente.**

- **Données.** $\mu = 50{,}010$ mm, $\sigma = 0{,}012$ mm, tolérance $[49{,}970\,;\,50{,}030]$ mm.
- **Méthode.** $\dfrac{0{,}060}{0{,}012} = 5$ : la tolérance ne contient que $5\sigma$ au lieu de $6\sigma$.
- **Résultat.** $p \approx 4{,}8\ \%$, soit environ 48 200 DPMO : la mesure rejoint le comptage de l'étape 1.
- **Interprétation.** Le processus est incapable même centré ($\text{Cp} < 1$), et il ne l'est pas : $\mu$ est décalée de 10 µm. Il y a deux chantiers, le centrage et la dispersion.

Le décentrage pèse lourd. Centré, avec le même $\sigma$, le processus donnerait $2 \times (1 - \Phi(2{,}5)) \approx 1{,}24\ \%$ de défauts : le réglage seul enlèverait environ les trois quarts des défauts.

Le processus dérive pendant le relevé (étape 3) : en toute rigueur, ces indices sont des indices de performance (Pp, Ppk). Ils servent ici de ligne de base.

**Étape 3 — Analyze.** L'équipe porte les 20 moyennes de sous-groupes sur une carte $\bar{X}$, avec des limites calculées à partir du processus.

:::: calcul Les limites de la carte X̄

- [3] L'écart type d'une moyenne de $n = 5$ pièces vaut :

  $$\frac{\sigma}{\sqrt{n}} = \frac{0{,}012}{\sqrt{5}} \approx 0{,}0054$$

- [4] On en prend trois fois :

  $$3 \times 0{,}0054 \approx 0{,}016$$

- [2] On l'ajoute à la moyenne, puis on le retranche :

  $$\text{UCL} = 50{,}010 + 0{,}016 = 50{,}026 \qquad \text{LCL} = 50{,}010 - 0{,}016 = 49{,}994$$

- [1] Résultat :

  $$\text{UCL} \approx 50{,}026 \text{ mm} \qquad \text{LCL} \approx 49{,}994 \text{ mm}$$

::::

![Dessin 7 : carte X̄ de la phase Analyze, 20 sous-groupes de 5 pièces ; la moyenne oscille autour de 50,004 mm puis monte de 50,007 à 50,029 mm ; les points 19 et 20 franchissent l'UCL de 50,026 mm, sous la LSS de 50,030 mm](img/lean-six-sigma-exemple-carte.svg)

**Sur le graphe.**

- **Sous-groupes 1 à 10.** Ils oscillent autour de 50,004 mm, dans les limites : c'est la voix du processus.
- **Sous-groupes 11 à 20.** La moyenne monte presque sans arrêt, de 50,007 à 50,029 mm ; les points 19 (50,027) et 20 (50,029) dépassent l'UCL : $50{,}027 > 50{,}026$.
- **Ligne centrale.** La moyenne des 20 points vaut bien 50,010 mm.
- **Interprétation.** La carte sonne **avant** la tolérance, car $\text{UCL} = 50{,}026 < 50{,}030 = \text{LSS}$ : la dérive est vue alors qu'il reste de la marge.

Le journal de production prouve la cause : la dérive suit l'usure de l'outil. Elle repart d'un réglage approximatif à chaque changement de lot, car le régleur règle « à l'œil ».

**Étape 4 — Improve.** Deux contre-mesures sont testées sur la M4 pendant deux semaines :

- une compensation automatique de l'usure dans la commande numérique ;
- un gabarit de préréglage pour le début de chaque lot.

Un nouveau relevé de 100 pièces donne $\mu = 50{,}001$ mm et $\sigma = 0{,}008$ mm : c'est la courbe verte du dessin 6. Le gabarit a réduit la dispersion, et la compensation a ramené la moyenne sur la nominale.

:::: calcul Capabilité et défauts après le projet

- [2] La capabilité potentielle :

  $$\text{Cp} = \frac{0{,}060}{6 \times 0{,}008} = \frac{0{,}060}{0{,}048} = 1{,}25$$

- [4] Distances aux limites :

  $$50{,}030 - 50{,}001 = 0{,}029 \qquad 50{,}001 - 49{,}970 = 0{,}031$$

- [2] La plus petite est 0,029 mm :

  $$\text{Cpk} = \frac{0{,}029}{3 \times 0{,}008} = \frac{0{,}029}{0{,}024} \approx 1{,}21$$

- [3] Variables centrées réduites aux deux limites :

  $$z_{\text{haut}} = \frac{0{,}029}{0{,}008} = 3{,}625 \qquad z_{\text{bas}} = \frac{0{,}031}{0{,}008} = 3{,}875$$

- [4] Aires au-delà de chaque limite, données par la calculatrice :

  $$1 - \Phi(3{,}625) \approx 0{,}000144 \qquad 1 - \Phi(3{,}875) \approx 0{,}000053$$

- [3] Total ramené au million :

  $$\text{DPMO} \approx (0{,}000144 + 0{,}000053) \times 1\,000\,000 \approx 198$$

- [4] Niveau sigma : $1 - \Phi(z) = 0{,}000198$ donne $z \approx 3{,}54$, puis :

  $$3{,}54 + 1{,}5 = 5{,}04 \approx 5{,}0$$

- [1] Résultat :

  $$\text{Cp} = 1{,}25 \qquad \text{Cpk} \approx 1{,}21 \qquad 198 \text{ DPMO} \qquad 5{,}0\sigma$$

::::

**Ce que cela représente.**

- **Données.** 48 200 DPMO avant, 198 DPMO après ; contre-mesures à 45 k€ ; coût de non-qualité de 1 228 € par semaine.
- **Méthode.** Facteur de réduction $r = \dfrac{48\,200}{198}$ ; délai de remboursement $d = \dfrac{45\,000}{1\,228}$.
- **Résultat.** $\dfrac{48\,200}{198} \approx 243$ et $\dfrac{45\,000}{1\,228} \approx 36{,}6$ semaines, soit environ 8 mois et demi.
- **Interprétation.** L'objectif (diviser par dix) est largement dépassé. Mais $\text{Cpk} \approx 1{,}21 < 1{,}33$ : le processus est capable, sans atteindre la cible des caractéristiques critiques.

Le script retrouve toutes ces valeurs, avec la fonction de répartition de la loi normale du module `statistics` :

```python run
from statistics import NormalDist

LSL = 49.970   # limite de spécification inférieure (mm)
USL = 50.030   # limite de spécification supérieure (mm)
SUBGROUP_SIZE = 5
STANDARD = NormalDist()

def capability(mean, std_dev):
    """Renvoie Cp, Cpk et les DPMO attendus d'une loi normale."""
    cp = (USL - LSL) / (6 * std_dev)
    cpk = min(USL - mean, mean - LSL) / (3 * std_dev)
    upper_tail = 1 - STANDARD.cdf((USL - mean) / std_dev)
    lower_tail = 1 - STANDARD.cdf((mean - LSL) / std_dev)
    dpmo = (upper_tail + lower_tail) * 1_000_000
    return cp, cpk, dpmo

def sigma_level(defect_share):
    """Niveau sigma : quantile de la part de bons, plus le décalage de 1,5."""
    return STANDARD.inv_cdf(1 - defect_share) + 1.5

counted_share = 614 / 12_800
print(f"comptage : {counted_share * 1_000_000:.0f} DPMO, niveau {sigma_level(counted_share):.1f} sigma")
print(f"coût de non-qualité : {614 * 8 / 4:.0f} € par semaine")
for label, mean, std_dev in (("avant", 50.010, 0.012), ("après", 50.001, 0.008)):
    cp, cpk, dpmo = capability(mean, std_dev)
    level = sigma_level(dpmo / 1_000_000)
    print(f"{label} : Cp = {cp:.2f}, Cpk = {cpk:.2f}, {dpmo:.0f} DPMO, {level:.1f} sigma")
half_width = 3 * 0.012 / SUBGROUP_SIZE ** 0.5
print(f"carte : UCL = {50.010 + half_width:.3f} mm, LCL = {50.010 - half_width:.3f} mm")
new_half_width = 3 * 0.008 / SUBGROUP_SIZE ** 0.5
print(f"nouvelle carte : UCL = {50.001 + new_half_width:.3f} mm, LCL = {50.001 - new_half_width:.3f} mm")
print(f"remboursement : {45_000 / 1228:.1f} semaines")
```

Le script affiche 47 969 DPMO comptés et 48 219 DPMO attendus par la loi normale : l'écart vient du hasard du comptage, et les deux arrondissent à 48 000.

**Étape 5 — Control.** Le gain n'existe que s'il tient. Trois verrous sont posés :

- la carte $\bar{X}$ continue avec les **nouvelles** limites, affichée dans l'atelier ;
- un plan de réaction écrit : un point hors limite, ou 7 points du même côté de la moyenne, entraîne l'arrêt, l'appel du régleur et une note dans le journal ;
- un audit mensuel de capabilité, avec l'objectif $\text{Cpk} \geq 1{,}33$.

:::: calcul Les nouvelles limites de la carte

- [3] Avec $\sigma = 0{,}008$ mm et $n = 5$, l'écart type d'une moyenne vaut :

  $$\frac{0{,}008}{\sqrt{5}} \approx 0{,}00358$$

- [4] Trois fois cette valeur :

  $$3 \times 0{,}00358 \approx 0{,}011$$

- [1] Résultat :

  $$\text{UCL} = 50{,}001 + 0{,}011 = 50{,}012 \qquad \text{LCL} = 50{,}001 - 0{,}011 = 49{,}990$$

::::

L'écart restant, de 1,21 à 1,33, justifie le prochain DMAIC, centré cette fois sur la réduction de $\sigma$. Le gabarit devient le standard de réglage, référencé dans le dossier de la machine.

# Pièges classiques

> **Piège classique** : déclarer la victoire à la fin d'Improve et sauter la phase Control.
>
> Contre-exemple : sans compensation d'usure, la moyenne remonte de 2 µm par semaine. En 6 semaines, $\mu = 50{,}001 + 6 \times 0{,}002 = 50{,}013$ mm, et $\text{Cpk} = 0{,}017 / 0{,}024 \approx 0{,}71$, avec $1 - \Phi(2{,}125) \approx 1{,}7\ \%$ de défauts.
>
> Détection : avant de clore le projet, vérifier qu'un standard, une carte tenue et un responsable nommé existent.

> **Piège n°2** : présenter le Cp au client comme la capabilité réelle.
>
> Contre-exemple : avant le projet, $\text{Cp} \approx 0{,}83$ mais $\text{Cpk} \approx 0{,}56$. Le décentrage de 10 µm causait environ les trois quarts des défauts (4,8 % contre 1,24 % centré), et le Cp ne le montrait pas.
>
> Détection : calculer toujours les deux indices. Un Cp nettement supérieur au Cpk signifie « dispersion correcte, réglage mauvais » : le remède coûte un réglage, pas une machine.

> **Piège n°3** : calculer un Cpk sur un processus qui n'est pas sous contrôle.
>
> Contre-exemple : pendant la dérive de l'étape 3, on recalcule le Cpk chaque semaine avec $\sigma = 0{,}012$ mm. La moyenne passe par 50,003, 50,008 puis 50,013 mm. Le Cpk donne 0,75, puis 0,61, puis 0,47. Le chiffre suit la dérive, pas la capabilité.
>
> Détection : imposer l'ordre des outils, la carte de contrôle d'abord (aucun signal), la capabilité ensuite.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dans quelle phase est-on ?

**Difficulté : 1/5**

Un magasin expédie des colis. Trop de clients reçoivent le mauvais article. L'équipe mène un projet DMAIC. Voici six actions :

- **a.** Vérifier que deux contrôleurs comptent les erreurs de la même façon.
- **b.** Écrire l'objectif : passer de 2 % à 0,5 % d'erreurs en quatre mois.
- **c.** Afficher une carte de contrôle et nommer un responsable.
- **d.** Comparer les erreurs selon l'allée : 7 sur 10 viennent de deux articles voisins qui se ressemblent.
- **e.** Essayer pendant deux semaines un autre rangement dans une seule allée.
- **f.** Relever les erreurs pendant un mois, avant tout changement.

1. Donner la phase de chaque action, puis l'ordre.
2. Le chef veut commencer par **e**. Quel risque prend-il ?

**Solution**

1. **Define** : b. **Measure** : a, puis f. **Analyze** : d. **Improve** : e. **Control** : c.

2. Il changerait le rangement sans savoir d'où viennent les erreurs. Il ne pourrait pas non plus prouver un gain, faute de mesure de départ.

**À retenir.** L'action **a** passe avant **f**. Si les deux contrôleurs ne comptent pas pareil, un mois de relevés ne vaut rien.

## Exercice 2 — Compter les défauts d'un atelier de câblage

**Difficulté : 2/5**

Un atelier de câblage réalise 5 000 connexions par semaine, chacune avec une seule opportunité de défaut. Le contrôle final relève 75 défauts par semaine. Chaque défaut coûte 22 € (recâblage et nouveau contrôle).

1. Calculer le DPU et le DPMO.
2. En déduire le niveau sigma (part de défauts, puis $z$, puis $z + 1{,}5$).
3. Un chantier Kaizen de standardisation ramène les défauts à 8 par semaine. Calculer le nouveau DPMO et le nouveau niveau sigma.
4. Calculer le gain hebdomadaire et le facteur de réduction des défauts.

**Solution**

1. $\text{DPU} = 75 / 5\,000 = 0{,}015$ et $\text{DPMO} = 0{,}015 \times 1\,000\,000 = 15\,000$.

2. La part de défauts vaut 1,5 % ; la table donne $z \approx 2{,}17$, donc un niveau de $2{,}17 + 1{,}5 \approx 3{,}7\sigma$.

3. $\text{DPMO} = (8 / 5\,000) \times 1\,000\,000 = 1\,600$ ; la part vaut 0,16 %, $z \approx 2{,}948$, niveau $\approx 4{,}4\sigma$.

4. Gain : $(75 - 8) \times 22 = 1\,474$ € par semaine ; les défauts sont divisés par $75 / 8 \approx 9{,}4$.

::: demonstration

**Données.** 5 000 connexions par semaine, une opportunité chacune ; 75 défauts, puis 8 ; 22 € par défaut.

**On cherche.** Les DPMO, les niveaux sigma avant et après, le gain hebdomadaire et le facteur de réduction.

**Raisonnement.** Démonstration directe : on calcule la part de défauts, puis on lit le quantile de la loi normale et on ajoute le décalage de 1,5.

On note $d$ le nombre de défauts, $U$ le nombre d'unités, $o$ les opportunités par unité et $k$ le coût d'un défaut. Les formules sont :

$$u = \frac{d}{U} \qquad \text{DPMO} = \frac{d}{U \times o} \times 10^6$$

$u$ est le nombre de défauts par unité, ou DPU. Le niveau sigma ajoute ensuite 1,5 à $z$.

On remplace, avec une opportunité par connexion :

$$u = \frac{75}{5\,000} = 0{,}015 \qquad \text{DPMO} = 0{,}015 \times 10^6 = 15\,000$$

:::: calcul Niveaux sigma avant et après

- [3] Le niveau sigma demande $z$ tel que $1 - \Phi(z) = p$, où $\Phi$ est la fonction de répartition de la loi normale centrée réduite. Avant :

  $$\Phi(z) = 1 - 0{,}015 = 0{,}985$$

- [4] La table de la loi normale (ou la touche de la calculatrice) donne :

  $$z \approx 2{,}17$$

- [2] On ajoute le décalage de 1,5 :

  $$2{,}17 + 1{,}5 = 3{,}67 \approx 3{,}7$$

- [3] Après, la part de défauts vaut :

  $$p = \frac{8}{5\,000} = 0{,}0016$$

- [4] D'où $\Phi(z) = 1 - 0{,}0016 = 0{,}9984$, et la table donne :

  $$z \approx 2{,}948$$

- [2] On ajoute le décalage :

  $$2{,}948 + 1{,}5 = 4{,}448 \approx 4{,}4$$

- [1] Résultat :

  $$3{,}7\sigma \text{ avant} \qquad 4{,}4\sigma \text{ après}$$

::::

Le gain est le nombre de défauts évités fois leur coût :

$$(75 - 8) \times 22 = 67 \times 22 = 1\,474$$

Le facteur de réduction est le quotient des défauts :

$$\frac{75}{8} = 9{,}375 \approx 9{,}4$$

**Conclusion.** On passe de 15 000 à 1 600 DPMO, de 3,7σ à 4,4σ ; le gain vaut 1 474 € par semaine, et les défauts sont divisés par 9,4.

:::

```python run
from statistics import NormalDist

CONNECTIONS = 5_000
COST_PER_DEFECT = 22   # €
SHIFT = 1.5
STANDARD = NormalDist()

for label, defects in (("avant", 75), ("après", 8)):
    share = defects / CONNECTIONS
    z_value = STANDARD.inv_cdf(1 - share)
    level = z_value + SHIFT
    print(f"{label} : DPU = {share:.4f}, {share * 1_000_000:.0f} DPMO, z = {z_value:.2f}, niveau {level:.1f} sigma")
print(f"gain : {(75 - 8) * COST_PER_DEFECT} € par semaine")
print(f"facteur de réduction : {75 / 8:.1f}")
```

Le niveau après vaut 4,448σ : on l'arrondit à 4,4σ.

![Dessin 8 : DPMO de l'atelier de câblage avant (15 000, 3,7σ) et après (1 600, 4,4σ), en échelle logarithmique, avec la flèche ÷ 9,4](img/lean-six-sigma-ex1-dpmo.svg)

**Sur le graphe.**

- **Barres.** Leur hauteur est proportionnelle au logarithme décimal des DPMO : $\log_{10} 15\,000 \approx 4{,}18$ et $\log_{10} 1\,600 \approx 3{,}20$.
- **Écart des sommets.** Il vaut presque une décade, car $\log_{10} 9{,}4 \approx 0{,}97$.
- **Interprétation.** Le chantier Kaizen est excellent, mais 4,4σ reste sous 5σ : approcher 6σ (3,4 DPMO) demanderait un DMAIC complet.

## Exercice 3 — La capabilité d'une rectification

**Difficulté : 3/5**

Une rectification produit un arbre à la cote 25,000 ± 0,020 mm : LSI = 24,980 mm et LSS = 25,020 mm. Le relevé de 100 pièces donne $\mu = 25{,}004$ mm et $\sigma = 0{,}006$ mm.

1. Calculer Cp.
2. Calculer le décentrage (moyenne moins nominale) et Cpk.
3. Calculer la part de pièces hors tolérance attendue ($z$ à chaque limite), puis les DPMO.
4. Le client exige $\text{Cpk} \geq 1{,}33$ : le recentrage seul suffit-il ?

**Solution**

1. $\text{Cp} = 0{,}040 / 0{,}036 \approx 1{,}11$.

2. Décentrage : $25{,}004 - 25{,}000 = 0{,}004$ mm, soit 4 µm. Distances aux limites : 0,016 et 0,024 mm, donc $\text{Cpk} = 0{,}016 / 0{,}018 \approx 0{,}89$.

3. Côté LSS, $z \approx 2{,}67$ et 0,38 % ; côté LSI, $z = 4{,}00$ et 0,003 %. Total : environ 0,39 %, soit environ 3 900 DPMO.

4. Non. Recentré, $\text{Cpk} = \text{Cp} \approx 1{,}11 < 1{,}33$. Le recentrage réduit les défauts à environ 0,09 % (860 DPMO), mais il faut aussi ramener $\sigma$ à 0,005 mm environ.

::: demonstration

**Données.** LSI = 24,980 mm, LSS = 25,020 mm, nominale 25,000 mm ; $\mu = 25{,}004$ mm, $\sigma = 0{,}006$ mm ; cible $\text{Cpk} \geq 1{,}33$.

**On cherche.** Cp, Cpk, la part hors tolérance, et l'écart type qui atteindrait la cible.

**Raisonnement.** Démonstration directe : on applique les formules de capabilité, puis la loi normale à chaque limite.

On note $w = L_s - L_i$ la largeur de la tolérance, entre la LSI ($L_i$) et la LSS ($L_s$). La capabilité potentielle compare deux largeurs. La capabilité réelle regarde la limite la plus proche :

$$\text{Cp} = \frac{w}{6\sigma} \qquad \text{Cpk} = \frac{\min(L_s - \mu\,;\,\mu - L_i)}{3\sigma}$$

On remplace dans la première :

$$\text{Cp} = \frac{25{,}020 - 24{,}980}{6 \times 0{,}006} = \frac{0{,}040}{0{,}036} \approx 1{,}11$$

La moyenne est plus proche de la LSS, à $25{,}020 - 25{,}004 = 0{,}016$ mm, d'où :

$$\text{Cpk} = \frac{0{,}016}{3 \times 0{,}006} = \frac{0{,}016}{0{,}018} \approx 0{,}89$$

:::: calcul Part de pièces hors tolérance

- [3] On exprime la distance à la LSS en écarts types, c'est la variable centrée réduite :

  $$z_{\text{haut}} = \frac{0{,}016}{0{,}006} \approx 2{,}67$$

- [4] Même calcul pour la LSI, à $25{,}004 - 24{,}980 = 0{,}024$ mm :

  $$z_{\text{bas}} = \frac{0{,}024}{0{,}006} = 4{,}00$$

- [3] La part au-delà de chaque limite est $1 - \Phi(z)$, avec $\Phi$ la fonction de répartition de la loi normale centrée réduite :

  $$1 - \Phi(2{,}67) \approx 0{,}0038 \qquad 1 - \Phi(4{,}00) \approx 0{,}00003$$

- [4] On additionne les deux queues et on ramène au million :

  $$p \approx 0{,}0038 + 0{,}00003 \approx 0{,}0039 \qquad 0{,}0039 \times 1\,000\,000 \approx 3\,900$$

- [3] Recentré à 25,000 mm, chaque limite est à $0{,}020 / 0{,}006 \approx 3{,}33$ écarts types :

  $$p = 2 \times (1 - \Phi(3{,}33)) \approx 2 \times 0{,}00043 \approx 0{,}0009$$

- [1] Résultat :

  $$p \approx 0{,}39\ \% \text{ décentré} \qquad p \approx 0{,}09\ \% \text{ recentré}$$

::::

Recentré, le Cpk devient égal au Cp :

$$\text{Cpk} = \frac{0{,}020}{0{,}018} \approx 1{,}11 < 1{,}33$$

Pour atteindre la cible en restant centré, il faut $\dfrac{0{,}020}{3\sigma} \geq 1{,}33$, donc :

$$\sigma \leq \frac{0{,}020}{3 \times 1{,}33} \approx 0{,}0050$$

**Conclusion.** $\text{Cp} \approx 1{,}11$, $\text{Cpk} \approx 0{,}89$, environ 3 900 DPMO. Le recentrage ne suffit pas : il faut aussi ramener l'écart type à 0,005 mm.

:::

```python run
from statistics import NormalDist

LSL = 24.980
USL = 25.020
NOMINAL = 25.000
TARGET_CPK = 1.33
STANDARD = NormalDist()

def defect_share(mean, std_dev):
    """Part de la loi normale hors de [LSL ; USL]."""
    upper_tail = 1 - STANDARD.cdf((USL - mean) / std_dev)
    lower_tail = 1 - STANDARD.cdf((mean - LSL) / std_dev)
    return upper_tail + lower_tail

mean, std_dev = 25.004, 0.006
cp = (USL - LSL) / (6 * std_dev)
cpk = min(USL - mean, mean - LSL) / (3 * std_dev)
print(f"Cp = {cp:.2f}, Cpk = {cpk:.2f}, décentrage = {(mean - NOMINAL) * 1000:.0f} µm")
share = defect_share(mean, std_dev)
print(f"hors tolérance : {share:.2%}, soit {share * 1_000_000:.0f} DPMO")
print(f"recentré : {defect_share(NOMINAL, std_dev):.2%} hors tolérance")
print(f"écart type pour Cpk = 1,33 : {(USL - NOMINAL) / (3 * TARGET_CPK):.4f} mm")
```

![Dessin 9 : distribution de la cote rectifiée (μ = 25,004 mm, σ = 0,006 mm), décentrée de 4 µm dans la tolérance 25,000 ± 0,020 mm, avec 0,39 % de pièces hors tolérance](img/lean-six-sigma-ex2-capabilite.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle tient presque entière dans la bande verte de la tolérance, et pourtant $\text{Cpk} \approx 0{,}89 < 1{,}33$.
- **Double flèche orange.** Le décentrage de 4 µm place la LSS à $0{,}016 / 0{,}006 \approx 2{,}67$ écarts types de la moyenne.
- **Zone rouge.** La queue au-delà de la LSS : 0,38 % des pièces, presque tout le rebut.
- **Interprétation.** Sur 10 000 arbres, cela fait environ 39 rebuts : la bosse « bien rangée » cache un défaut de réglage.

## Exercice 4 — Régler ou resserrer ?

**Difficulté : 3/5**

Trois machines font la même cote : 20,00 ± 0,12 mm. On a mesuré :

| Machine | Moyenne $\mu$ | Écart type $\sigma$ |
|---|---|---|
| A | 20,06 mm | 0,020 mm |
| B | 20,00 mm | 0,050 mm |
| C | 20,01 mm | 0,025 mm |

Le client demande $\text{Cpk} \geq 1{,}33$.

1. Calculer Cp et Cpk pour chaque machine.
2. Quelles machines tiennent la demande ?
3. Pour chacune des autres, dire s'il faut régler ou resserrer. Chiffrer le résultat à atteindre.

**Solution**

1. La tolérance a une largeur de 0,24 mm.

   | Machine | Cp | Limite la plus proche | Cpk |
   |---|---|---|---|
   | A | $0{,}24 / 0{,}12 = 2{,}00$ | à 0,06 mm | $0{,}06 / 0{,}06 = 1{,}00$ |
   | B | $0{,}24 / 0{,}30 = 0{,}80$ | à 0,12 mm | $0{,}12 / 0{,}15 = 0{,}80$ |
   | C | $0{,}24 / 0{,}15 = 1{,}60$ | à 0,11 mm | $0{,}11 / 0{,}075 \approx 1{,}47$ |

2. Seule C tient la demande.

3. A est précise mais mal centrée. Un **réglage** de 0,06 mm suffit : son Cpk monterait à 2,00. B est bien centrée mais trop dispersée. Il faut **resserrer** : $\sigma \leq 0{,}12 / (3 \times 1{,}33) \approx 0{,}030$ mm.

![Exercice 4 : trois cloches dans la tolérance de 19,88 à 20,12 mm ; A étroite et décalée vers la droite, B centrée et trop large, C étroite et presque centrée](img/lean-six-sigma-ex-trois.svg)

**Sur le graphe.**

- **Courbe A.** Elle est étroite, mais trop près de la limite haute.
- **Courbe B.** Elle touche les deux limites : aucun réglage ne peut la sauver.
- **Interprétation.** Un grand écart entre Cp et Cpk demande un réglage. Deux valeurs faibles et proches demandent de réduire la dispersion.

## Exercice 5 — L'usine cachée

**Difficulté : 4/5**

Une carte électronique passe six opérations. À chacune, on note la part de cartes bonnes **du premier coup**, avant toute retouche : 99 %, 98 %, 97 %, 99,5 %, 90 % et 98 %. Le contrôle final annonce 97 % de cartes bonnes.

1. Quelle part des cartes traverse les six opérations sans aucune retouche ?
2. Pourquoi ce nombre est-il si loin des 97 % annoncés ?
3. On peut améliorer une seule opération et la porter à 99 %. Laquelle choisir ? Quel est le nouveau résultat ?
4. Le directeur dit : « toutes nos étapes dépassent 90 %, c'est bien ». Que lui répondre ?

**Solution**

1. Si les défauts sont indépendants, les parts se multiplient. On note $r_i$ la part bonne à l'opération $i$ :

   $$R = r_1 \times r_2 \times \dots \times r_6$$

   $$R = 0{,}99 \times 0{,}98 \times 0{,}97 \times 0{,}995 \times 0{,}90 \times 0{,}98 \approx 0{,}826$$

   Environ **83 %** des cartes passent du premier coup.

2. Le contrôle final voit les cartes **après** retouche. Les autres ont été réparées en route, avec du temps et des composants que personne ne compte. On appelle cela l'usine cachée.

3. La cinquième, à 90 %. Porter $r_5$ à 0,99 multiplie le résultat par $0{,}99/0{,}90 = 1{,}1$ : $R \approx 0{,}908$. La meilleure autre, à 97 %, ne le multiplierait que par 1,02.

4. Les parts se multiplient, elles ne font pas une moyenne. Six étapes à 90 % ne donneraient que $0{,}9^6 \approx 53$ % de cartes sans retouche.

![Exercice 5 : part des cartes encore sans retouche après chaque opération, de 99 % à 83 % ; la cinquième opération fait la plus grande chute](img/lean-six-sigma-ex-rendement.svg)

**Sur le graphe.**

- **Barres.** Elles descendent à chaque opération : aucune étape ne rattrape la précédente.
- **Barre orange.** L'opération 5 fait perdre plus de 9 points à elle seule.
- **Interprétation.** Le premier projet DMAIC porte sur cette opération, quel que soit le chiffre du contrôle final.

## Exercice 6 — Combien de pièces prélever ?

**Difficulté : 4/5**

On surveille une cote avec une carte $\bar{X}$. Chaque jour, on prélève $n$ pièces et on porte leur moyenne. Les limites sont à trois écarts types de cette moyenne. Un matin, l'outil s'ébrèche : la moyenne du processus se décale brutalement d'un écart type $\sigma$.

1. Exprimer la probabilité $P$ que le premier point sorte de la limite haute.
2. La calculer pour $n = 1$, 5, 9 et 16. On donne $\Phi(2) \approx 0{,}977$ ; $\Phi(0{,}76) \approx 0{,}776$ ; $\Phi(0) = 0{,}5$ ; $\Phi(1) \approx 0{,}841$.
3. Le nombre moyen de jours avant l'alerte vaut $1/P$. Le calculer.
4. Mesurer une pièce prend 2 min. Chaque jour de dérive coûte environ 300 € de tri, et le temps de mesure coûte 0,50 € par minute. La dérive arrive environ une fois par mois de 20 jours. Quelle taille choisir ?

**Solution**

1. L'écart type de la moyenne vaut $\sigma/\sqrt{n}$. La limite haute est à trois de ces écarts types. Le décalage en représente $\sqrt{n}$. Il reste donc $3 - \sqrt{n}$ à franchir :

   $$P = 1 - \Phi\left(3 - \sqrt{n}\right)$$

   On néglige la limite basse, presque impossible à atteindre après ce décalage.

2. et 3. Pour $n = 16$, on utilise $\Phi(-1) = 1 - \Phi(1)$ :

   | $n$ | $3 - \sqrt{n}$ | $P$ | Jours avant l'alerte |
   |---|---|---|---|
   | 1 | 2 | 0,023 | environ 44 |
   | 5 | 0,76 | 0,22 | 4,5 |
   | 9 | 0 | 0,50 | 2 |
   | 16 | −1 | 0,84 | 1,2 |

4. La mesure coûte $n$ euros par jour, soit $20\,n$ euros par mois. La dérive coûte 300 € par jour d'attente :

   - $n = 5$ : $100 + 4{,}5 \times 300 = 1\,450$ € ;
   - $n = 9$ : $180 + 2 \times 300 = 780$ € ;
   - $n = 16$ : $320 + 1{,}2 \times 300 = 680$ €.

   Parmi ces tailles, **16 pièces** coûte le moins. Une seule pièce par jour ne détecterait presque rien avant la fin du mois.

![Exercice 6 : probabilité de voir un décalage d'un écart type dès le premier point, 2 % pour une pièce, 22 % pour 5, 50 % pour 9, 84 % pour 16](img/lean-six-sigma-ex-prelevement.svg)

**Sur le graphe.**

- **Courbe.** Elle monte vite entre 1 et 16 pièces, puis s'aplatit.
- **Quatre points.** Les quatre tailles calculées.
- **Interprétation.** L'habitude des 5 pièces convient quand la dérive coûte peu. Ici, les nombres conseillent de mesurer davantage.

## Exercice 7 — Choisir l'investissement (exercice pivot : décision)

**Difficulté : 5/5**

Revenons à la ligne d'usinage du chapitre, après la phase Measure : $\text{Cpk} \approx 0{,}56$, 48 000 DPMO, coût de non-qualité de 1 228 € par semaine. Le client exigera $\text{Cpk} \geq 1{,}33$ à la revue qualité, dans 3 mois (13 semaines). Deux options sont chiffrées :

- **A** : réglage systématique et maintenance préventive de l'outil, 12 k€ ; $\sigma = 0{,}007$ mm et $\mu = 50{,}002$ mm ;
- **B** : machine neuve plus précise, 180 k€ ; $\sigma = 0{,}005$ mm et $\mu = 50{,}003$ mm.

Le directeur industriel ne peut financer qu'une option ce trimestre.

![Dessin 10 : arbitrage entre deux investissements pour passer de Cpk = 0,56 à la cible 1,33 ; option A, 12 k€, Cpk = 1,33, remboursée en 9,8 semaines ; option B, 180 k€, Cpk = 1,80, remboursée en 147 semaines](img/lean-six-sigma-ex3-decision.svg)

1. Calculer Cp et Cpk pour l'option A.
2. Calculer Cp et Cpk pour l'option B.
3. Calculer le délai de remboursement de chaque option avec le coût de non-qualité de 1 228 € par semaine.
4. Décider : quelle option recommander, et que dire de l'autre ?

**Rappel.** [MSP et capabilité](../../mathematiques/fil-4-statistiques/msp-capabilite.md) : le Cpk divise la distance à la limite la plus proche par trois écarts types. Centrer ou resserrer l'augmente.

**Solution**

1. Option A : $\text{Cp} = 0{,}060 / 0{,}042 \approx 1{,}43$ ; distances 0,028 et 0,032 mm ; $\text{Cpk} = 0{,}028 / 0{,}021 \approx 1{,}33$ : la cible est atteinte.

2. Option B : $\text{Cp} = 0{,}060 / 0{,}030 = 2{,}00$ ; distances 0,027 et 0,033 mm ; $\text{Cpk} = 0{,}027 / 0{,}015 = 1{,}80$.

3. A : $12\,000 / 1\,228 \approx 9{,}8$ semaines, avant la revue. B : $180\,000 / 1\,228 \approx 147$ semaines, presque 3 ans.

4. **Option A.** Elle atteint la cible pour $12 / 180 \approx 7\ \%$ du coût de B, remboursée en moins de 10 semaines. B n'est pas mauvaise, elle est surdimensionnée : son Cpk de 1,80 ne se rentabilise que si le carnet de commandes double ou si le client resserre la tolérance.

::: demonstration

**Données.** Tolérance $[49{,}970\,;\,50{,}030]$ mm ; A : $\mu = 50{,}002$, $\sigma = 0{,}007$ mm, 12 000 € ; B : $\mu = 50{,}003$, $\sigma = 0{,}005$ mm, 180 000 € ; coût de non-qualité 1 228 € par semaine ; délai 13 semaines.

**On cherche.** Cp et Cpk de chaque option, leurs délais de remboursement, et l'option qui atteint $\text{Cpk} \geq 1{,}33$ au moindre coût.

**Raisonnement.** Raisonnement par disjonction de cas : on traite l'option A, puis l'option B, puis on compare.

On note $k$ le coût de l'option et $E$ l'économie par semaine. Les formules sont, pour chaque option :

$$t = \frac{k}{E} \qquad \text{Cp} = \frac{\text{LSS} - \text{LSI}}{6\sigma} \qquad \text{Cpk} = \frac{\min(\text{LSS} - \mu\,;\,\mu - \text{LSI})}{3\sigma}$$

$t$ est le délai de remboursement, en semaines. On remplace.

:::: calcul Capabilité des deux options

- [3] Cas A. La capabilité potentielle :

  $$\text{Cp}_A = \frac{0{,}060}{6 \times 0{,}007} = \frac{0{,}060}{0{,}042} \approx 1{,}43$$

- [4] Distances aux limites : $50{,}030 - 50{,}002 = 0{,}028$ et $50{,}002 - 49{,}970 = 0{,}032$ ; la plus petite est 0,028 mm.

- [3] D'où la capabilité réelle :

  $$\text{Cpk}_A = \frac{0{,}028}{3 \times 0{,}007} = \frac{0{,}028}{0{,}021} \approx 1{,}33$$

- [3] Cas B. La capabilité potentielle :

  $$\text{Cp}_B = \frac{0{,}060}{6 \times 0{,}005} = \frac{0{,}060}{0{,}030} = 2{,}00$$

- [4] Distances : $50{,}030 - 50{,}003 = 0{,}027$ et $50{,}003 - 49{,}970 = 0{,}033$ ; la plus petite est 0,027 mm.

- [3] D'où :

  $$\text{Cpk}_B = \frac{0{,}027}{3 \times 0{,}005} = \frac{0{,}027}{0{,}015} = 1{,}80$$

- [4] Les défauts restants de A valent $1 - \Phi(4{,}00) + 1 - \Phi(4{,}57) \approx 0{,}000034$, soit environ 34 DPMO : moins de 1 € par semaine, que l'on néglige.

- [1] Résultat :

  $$\text{Cpk}_A \approx 1{,}33 \qquad \text{Cpk}_B = 1{,}80$$

::::

Le délai de remboursement de A est le coût divisé par l'économie hebdomadaire :

$$\frac{12\,000}{1\,228} \approx 9{,}8 < 13$$

Le délai de remboursement de B se calcule de même :

$$\frac{180\,000}{1\,228} \approx 146{,}6 > 13$$

Les deux options atteignent la cible ; A coûte une fraction de B :

$$\frac{12}{180} \approx 0{,}067$$

**Conclusion.** Les deux options atteignent $\text{Cpk} \geq 1{,}33$ ; A coûte 7 % de B et se rembourse en 9,8 semaines, avant la revue, contre 147 semaines pour B : on recommande A.

:::

```python run
LSL = 49.970
USL = 50.030
WEEKLY_COST = 1228   # € de non-qualité par semaine
OPTIONS = {"A": (50.002, 0.007, 12_000), "B": (50.003, 0.005, 180_000)}

for name, (mean, std_dev, cost) in OPTIONS.items():
    cp = (USL - LSL) / (6 * std_dev)
    cpk = min(USL - mean, mean - LSL) / (3 * std_dev)
    payback = cost / WEEKLY_COST
    print(f"{name} : Cp = {cp:.2f}, Cpk = {cpk:.2f}, remboursement en {payback:.1f} semaines")
print(f"coût de A rapporté à B : {12_000 / 180_000:.0%}")
```

![Dessin 11 : Cpk actuel 0,56, option A 1,33 (la cible) et option B 1,80, avec la ligne de cible client à 1,33](img/lean-six-sigma-ex3-corrige.svg)

**Sur le graphe.**

- **Barre A.** Elle touche la ligne de cible : $0{,}028 / 0{,}021 \approx 1{,}33$.
- **Barre B.** Elle dépasse largement la cible (1,80), mais ce surplus n'apporte rien à la revue qualité : c'est du capital immobilisé.
- **Interprétation.** La question n'est pas « quel est le meilleur Cpk », mais « quel Cpk suffit, au moindre coût, dans le délai ». Le chef de projet arbitre ; l'ingénieur qualité fournit les chiffres.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une machine a $\text{Cp} = 1{,}8$ et $\text{Cpk} = 0{,}9$. Faut-il une machine plus précise ?
2. On compte 30 défauts sur 10 000 pièces, avec 3 caractéristiques contrôlées par pièce. Combien de DPMO ?
3. Un point sort de la limite de contrôle, mais la pièce est dans la tolérance. Faut-il réagir ?
4. Pourquoi ne pas calculer le Cpk d'un processus qui dérive ?
5. Cette question vient du cours Kaizen. Un changement de série dure 30 min, dont 12 min de préparation faisable machine en marche. Quel est l'arrêt après séparation ?

**Solution**

1. **Non, un réglage.** La dispersion est bonne, le centrage est mauvais. À revoir : [Cp et Cpk](#cp-et-cpk-la-capabilite-du-processus).
2. **1 000 DPMO.** $30 / (10\,000 \times 3) \times 10^6 = 1\,000$. À revoir : [DPMO et niveau sigma](#dpmo-et-niveau-sigma-compter-les-defauts).
3. **Oui.** Les limites de contrôle viennent du processus, pas du client. Le point dit que le processus a changé. À revoir : [La carte de contrôle](#la-carte-de-controle-la-voix-du-processus-dans-le-temps).
4. **Le résultat changerait chaque semaine.** Il décrirait la dérive. À revoir : le piège n°3 dans [Pièges classiques](#pieges-classiques).
5. **18 min.** $30 - 12 = 18$. À revoir : [Kaizen](kaizen.md).

## L'essentiel

- Six Sigma compare la dispersion à la tolérance, et mène chaque réduction de défauts comme un projet DMAIC (ISO 13053-1), avec un livrable par phase.

  - $\boldsymbol{\text{DMAIC} = \text{Define} \to \text{Measure} \to \text{Analyze} \to \text{Improve} \to \text{Control}}$

- Le Cp mesure la capabilité potentielle : la tolérance contient-elle la dispersion ?

  - $\boldsymbol{\text{Cp} = \dfrac{\text{LSS} - \text{LSI}}{6\sigma}}$

- Le Cpk mesure la capabilité réelle : il tient compte du décentrage, et c'est lui qui engage vis-à-vis du client.

  - $\boldsymbol{\text{Cpk} = \dfrac{\min(\text{LSS} - \mu\,;\,\mu - \text{LSI})}{3\sigma}}$

- Les DPMO rendent lisibles les petits taux de défauts ; le niveau sigma les place sur une échelle commune, avec le décalage de 1,5.

  - $\boldsymbol{\text{DPMO} = \dfrac{\text{défauts}}{\text{unités} \times \text{opportunités}} \times 1\,000\,000}$

  - $\boldsymbol{N_\sigma = z + 1{,}5 \quad \text{avec} \quad 1 - \Phi(z) = p}$

- La carte de contrôle sépare le bruit normal (causes communes) du signal (causes spéciales), grâce à des limites calculées sur le processus.

  - $\boldsymbol{\text{UCL} = \mu + 3\dfrac{\sigma}{\sqrt{n}} \qquad \text{LCL} = \mu - 3\dfrac{\sigma}{\sqrt{n}}}$

- Centrer coûte un réglage, réduire $\sigma$ coûte de l'ingénierie : on règle avant d'investir.

  - $\boldsymbol{\text{Cpk} = \text{Cp} \text{ quand } \mu = \dfrac{\text{LSI} + \text{LSS}}{2}}$

- Un gain non verrouillé est un gain perdu : standard, carte tenue et audit de capabilité.

  - $\boldsymbol{\text{Cpk} \geq 1{,}33}$

- Image mentale : garer une voiture dans un garage. Cp dit si la voiture est assez étroite pour la porte. Cpk dit si le conducteur vise le milieu.

- Les 8 gaspillages et la variabilité s'entretiennent : le Lean fluidifie, Six Sigma resserre.

  - $\boldsymbol{\text{DOWNTIME} = 8 \text{ gaspillages}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir si mon processus tient la tolérance | $\text{Cp} = (\text{LSS} - \text{LSI}) / 6\sigma$, puis Cpk avec le décentrage | Cp et Cpk |
| Compter les défauts de façon lisible | DPMO = défauts / (unités × opportunités) × 1 000 000 | DPMO et niveau sigma |
| Traduire les DPMO en niveau sigma | $1 - \Phi(z) = p$, puis $z + 1{,}5$ (table standard) | DPMO et niveau sigma |
| Estimer les rebuts d'un processus | $z = (\text{LSS} - \mu)/\sigma$ et $(\mu - \text{LSI})/\sigma$, puis $1 - \Phi(z)$ de chaque côté | Exemple travaillé, exercice 3 |
| Détecter une dérive avant le client | Carte $\bar{X}$, limites $\mu \pm 3\sigma/\sqrt{n}$, règles des signaux | Carte de contrôle |
| Prouver une cause avant de corriger | Analyze : carte et croisement avec le journal de production | Exemple travaillé |
| Chiffrer ce qui ne crée pas de valeur | Les 8 gaspillages DOWNTIME | Les 8 gaspillages |
| Piloter la réduction des défauts | Projet DMAIC (ISO 13053-1), un livrable par phase, ceintures (ISO 18404) | DMAIC |
| Choisir entre régler et resserrer | Cp bien plus grand que Cpk : régler. Cp et Cpk faibles et proches : réduire $\sigma$ | Exercice 4 |
| Trouver l'étape qui fait le plus de retouches | Multiplier les parts bonnes du premier coup, viser la plus faible | Exercice 5 |
| Choisir la taille d'un prélèvement | $P = 1 - \Phi(3 - \sqrt{n})$ pour un décalage d'un écart type | Exercice 6 |
| Décider d'investir en capabilité | Cpk attendu face à la cible, délai de remboursement en semaines | Exercice 7 |
| Verrouiller le gain | Standard, carte tenue, audit Cpk mensuel | Étape 5 — Control |

# Ressources et liens

## Sources du cours

- [NIST, *What is Process Capability?* (en anglais)](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm) : définitions de Cp et Cpk, pour un processus sous contrôle.
- [NIST, *What are Variables Control Charts?* (en anglais)](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm) : cartes de contrôle de Shewhart.
- [ISO 13053-1:2011, démarche DMAIC (fiche ISO)](https://www.iso.org/standard/52901.html)
- [ISO 13053-2:2011, outils et techniques (fiche ISO)](https://www.iso.org/standard/52902.html)
- [ISO 18404:2015, compétences Lean et Six Sigma (fiche ISO)](https://www.iso.org/standard/62405.html)

## Vidéos et liens

- [Cours de mathématiques du même site : MSP et capabilité](../../mathematiques/fil-4-statistiques/msp-capabilite.md), pour les démonstrations.
- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
