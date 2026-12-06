---
titre: Lean Six Sigma : éliminer les défauts d'un processus avec la démarche DMAIC
niveau: intermediaire
tags: [industrie, dmaic, six-sigma]
ordre: 3
resume: La démarche DMAIC appliquée à une ligne d'usinage qui produit trop de défauts : mesurer la capabilité (Cp, Cpk), compter les défauts (DPMO, niveau sigma), chiffrer les gaspillages et verrouiller le gain avec une carte de contrôle.
---

> **Fil rouge 3 (Qualité & Lean)** · **Référentiel : iSixSigma / ASQ (DMAIC, ceintures)** · **Vient de** : [Lean](lean.md), [Kaizen](kaizen.md) · **Sert à** : [CMMI](cmmi.md)

# Ce que la méthode représente

## Le problème de terrain : le processus qui produit des défauts

Une ligne d'usinage tourne, le client reçoit ses carters, et pourtant chaque semaine la même scène se répète : des pièces hors tolérance, des rebuts, des retouches, des triages d'urgence. Le responsable de production « sent » que la machine dérive, le régleur « sait » qu'il faut retoucher après chaque changement de lot, mais personne ne peut chiffrer le problème ni prouver quelle en est la cause. Le Lean, déjà rencontré dans ce fil, donne le vocabulaire du gaspillage et le réflexe d'aller sur le terrain ; Kaizen donne le rythme de l'amélioration continue. Six Sigma apporte ce qui manque aux deux : une mesure du défaut, une méthode de projet pour le réduire, et une preuve que le gain tient dans le temps.

Six Sigma est né chez Motorola dans les années 1980 d'un constat simple : un processus « correct » à 99 % produit encore des milliers de pièces défectueuses par million. L'idée est de raisonner en dispersion (l'écart-type, noté σ, sigma) autour de la cible demandée par le client, et de se donner pour objectif que la tolérance contienne six fois cet écart-type de part et d'autre — d'où le nom. À ce niveau, le taux de défauts tombe à 3,4 par million d'opportunités.

::: facile
Une machine fait des pièces avec des défauts.
On trie les pièces chaque semaine.
Le problème revient toujours.
Une méthode cherche la cause des défauts.
Son nom vient de la lettre grecque **sigma**.
:::

## Ce que le mot « sigma » veut dire ici

Pour une cote usinée, le client fixe une tolérance : une limite de spécification inférieure (LSI) et une limite supérieure (LSS). Toute pièce entre les deux est bonne ; toute pièce dehors est un défaut. La production réelle forme une distribution : une moyenne μ (où le processus est centré) et un écart-type σ (sa dispersion). Le défaut n'est pas une fatalité morale, c'est le recouvrement de deux objets mesurables : la tolérance, qui vient du client, et la distribution, qui vient du processus.

$$\text{Défaut} = \text{pièce hors de } [\text{LSI} ; \text{LSS}]$$

Toute la mécanique Six Sigma consiste à jouer sur les deux leviers : **centrer** la moyenne sur la cible et **réduire** σ. On verra que le premier levier est presque gratuit et que le second coûte de l'ingénierie — les confondre est l'une des erreurs les plus chères du métier.

::: facile
Le client donne une tolérance : 2 limites.
Les pièces sont un peu différentes les unes des autres.
La lettre **sigma** mesure ces différences.
On **centre** les pièces sur la cible.
On **réduit** les différences.
:::

## DMAIC : un projet structuré, pas une chasse aux idées

Six Sigma ne se déploie pas en harangues sur la qualité. Chaque réduction de défauts est menée comme un **projet** de 3 à 6 mois, structuré en cinq phases — Define, Measure, Analyze, Improve, Control — piloté par un praticien formé (Green Belt ou Black Belt, les « ceintures » du référentiel ASQ/iSixSigma) avec une équipe de terrain. Chaque phase a un livrable qui sert de porte d'entrée à la suivante :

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

Ce que DMAIC apporte par rapport à un Kaizen event, c'est la **preuve**. Un Kaizen améliore souvent vite et bien, mais sans mesurer avant ni contrôler après ; on ne sait pas dire combien le gain vaut, ni s'il dure. DMAIC impose une ligne de base chiffrée (Measure) et un verrouillage instrumenté (Control).

::: facile
Chaque progrès est un projet de 3 à 6 mois.
Le projet suit 5 étapes.
On décrit le problème et on mesure.
On cherche la cause et on la corrige.
Puis on vérifie que le progrès tient.
On mesure avant et après : on a une **preuve**.
:::

## Ce que Six Sigma ne sait pas faire

Six Sigma brille quand un processus **répétitif et mesurable** produit un défaut quantifiable : usinage, assemblage, câblage, facturation, logistique. Il échoue ou déraille dans trois cas. Quand le défaut vient de la **conception** du produit et non du processus de production : aucun réglage ne rattrapera un alésage impossible à usiner, il faut alors passer à la conception (DFSS, Design for Six Sigma). Quand le processus n'est **pas encore stabilisé** : réduire σ d'un flux chaotique n'a pas de sens, il faut d'abord standardiser avec les outils Lean. Quand les données n'existent pas ou mentent : un DMAIC sur des mesures non fiables produit des conclusions fausses avec une assurance parfaite. C'est pourquoi Lean et Six Sigma se combinent en Lean Six Sigma : le Lean fluidifie et stabilise, Six Sigma réduit la variabilité.

> **À retenir** : Six Sigma transforme « il y a trop de défauts » en un projet chiffré : mesurer la dispersion (σ), la comparer à la tolérance (Cp, Cpk), compter les défauts (DPMO), prouver les causes, corriger, puis verrouiller avec une carte de contrôle.

::: facile
Cette méthode marche bien pour un travail répété et mesurable.
Elle marche mal pour un travail unique.
:::

# Les règles et les indicateurs

## La démarche DMAIC, phase par phase

Chaque phase existe pour prévenir un échec précis de terrain. **Define** prévient le projet flou : sans charte signée (problème, périmètre, objectif chiffré, CTQ — l'exigence client critique), l'équipe part dans toutes les directions et le projet meurt à la première charge de travail. **Measure** prévient l'intuition : on ne discute pas de causes avant d'avoir une mesure fiable, car mesurer sur un instrument mal réglé conduit à corriger la mauvaise machine. **Analyze** prévient le coupable désigné : les causes sont testées contre les données, pas contre l'ancienneté de l'opérateur. **Improve** prévient l'action non prouvée : toute contre-mesure est validée sur un périmètre restreint avant généralisation. **Control** prévient la perte du gain : sans standard et sans carte de contrôle, la dérive revient en quelques semaines.

![Le cycle DMAIC : cinq phases, chacune avec son livrable, et une boucle de retour vers Define quand une nouvelle dérive apparaît](img/lean-six-sigma-dmaic.svg)

**Ce que cela représente.** Le dessin montre cinq phases enchaînées par des livrables, pas par le calendrier : on ne passe en Measure que si la charte est signée, on ne passe en Improve que si une cause racine est prouvée par les données. La boucle en pointillé en bas est la leçon d'expérience : un processus vivant dérive de nouveau, et chaque nouvelle dérive justifie un nouveau DMAIC — c'est le moteur de l'amélioration continue de Kaizen, outillé et chiffré.

## Cp et Cpk : la capabilité du processus

La capabilité répond à la question du client : « votre processus peut-il tenir ma tolérance ? » On la mesure avec deux indices qui se calculent à partir de la même donnée, la largeur de la distribution (6σ, soit trois écarts-types de part et d'autre de la moyenne), comparée à la largeur de la tolérance.

$$\text{Cp} = \frac{\text{LSS} - \text{LSI}}{6\sigma}$$

Le Cp compare la largeur de la tolérance à la dispersion, sans regarder où est centrée la moyenne. Un Cp de 1,00 signifie que la tolérance contient exactement six σ ; un Cp de 1,67 signifie qu'elle en contient dix — il reste de la marge. Mais un processus peut être très peu dispersé et pourtant faux : s'il est décentré, il fabrique des défauts même avec un beau Cp. C'est le rôle du Cpk de le détecter :

$$\text{Cpk} = \frac{\min(\text{LSS} - \mu \; ; \; \mu - \text{LSI})}{3\sigma}$$

On prend la distance entre la moyenne et la **limite la plus proche**, divisée par trois σ. Si le processus est parfaitement centré, Cpk = Cp ; plus il se décentre, plus Cpk s'effondre. La règle d'atelier : exiger Cpk ≥ 1,33 sur une caractéristique critique (c'est la cible des référentiels automobiles) et toujours lire Cp et Cpk **ensemble** — un écart Cp − Cpk important trahit un décentrage à corriger avant d'investir en machine.

![Capabilité : la distribution du processus dans la tolérance. Centré, Cp = 1,00 ; le même processus décentré de 8 µm garde son Cp mais chute à Cpk = 0,73 avec 1,4 % de pièces hors tolérance](img/lean-six-sigma-capabilite.svg)

**Ce que cela représente.** La bande verte est la tolérance du client (de LSI = 49,970 à LSS = 50,030 mm, largeur 0,060 mm). La courbe bleue est un processus centré de dispersion σ = 0,010 mm : la tolérance fait exactement six σ, donc Cp = 0,060 / 0,060 = 1,00, et le Cpk vaut aussi 1,00 car la moyenne est sur la nominale. La courbe orange est le **même** processus décalé de 8 µm : la dispersion n'a pas changé (Cp non plus), mais la distance à la limite haute n'est plus que 0,022 mm = 2,2 σ, d'où Cpk = 0,022 / 0,030 = 0,73 — et la zone rouge sous la courbe au-delà de la LSS, environ 1,4 % de pièces, apparaît sans qu'aucun investissement n'ait été fait. Un simple réglage rendrait ces pièces bonnes.

## DPMO et niveau sigma : compter les défauts comme un banquier

Le Cp dit ce que le processus **peut** faire ; les DPMO disent ce qu'il **fait** réellement. On compte le nombre de défauts rapporté au nombre d'opportunités, ramené au million pour que les petits pourcentages deviennent lisibles :

$$\text{DPMO} = \frac{\text{nombre de défauts}}{\text{nombre d'unités} \times \text{opportunités par unité}} \times 1\,000\,000$$

Le niveau sigma se déduit du DPMO : on cherche la distance z entre la moyenne et la limite de spécification telle que la probabilité de défaut corresponde au DPMO, puis on ajoute 1,5 σ — un décalage conventionnel qui tient compte de la dérive lente de tout processus sur le long terme (le « shift » de la table standard Six Sigma). Prenons un processus à 66 807 DPMO : la part de défauts vaut 0,066807, la table normale donne z = 1,5, donc un niveau court terme de $1{,}5 + 1{,}5 = 3\sigma$. Même mécanique au sommet : 3,4 DPMO correspond à z = 4,5, soit $4{,}5 + 1{,}5 = 6\sigma$ — le fameux 3,4 DPMO = 6σ.

![Échelle des niveaux sigma : 2σ = 308 538 DPMO, 3σ = 66 807, 4σ = 6 210, 5σ = 233, 6σ = 3,4. Le projet du chapitre démarre à 48 000 DPMO, soit 3,2σ](img/lean-six-sigma-dpmo.svg)

**Ce que cela représente.** L'escalier est logarithmique : chaque niveau sigma divise les défauts par dix ou plus. C'est ce qui rend les objectifs de Six Sigma exigeants — passer de 3σ à 4σ n'est pas une amélioration de 33 %, c'est une division des défauts par dix, qui demande typiquement de réduire σ d'un tiers. La flèche rouge situe le point de départ du projet de ce chapitre : 48 000 DPMO, soit 3,2σ — un processus « ordinaire » d'atelier, et tout le chemin qu'il reste à faire.

## La carte de contrôle : la voix du processus dans le temps

La capabilité est une photo ; la carte de contrôle (MSP, maîtrise statistique des processus) est un film. On prélève régulièrement des sous-groupes (typiquement 5 pièces), on porte la moyenne de chaque sous-groupe sur un graphique, et on trace trois limites **calculées à partir du processus lui-même** — sa « voix » — et non de la tolérance :

$$\text{UCL} = \mu + 3\frac{\sigma}{\sqrt{n}} \qquad \text{LCL} = \mu - 3\frac{\sigma}{\sqrt{n}}$$

La division par √n est celle de la moyenne d'un échantillon de n pièces : plus le sous-groupe est grand, plus la moyenne lisse le hasard et plus les limites se resserrent. Trois σ de part et d'autre couvrent 99,7 % du hasard pur : si tout va bien, 997 points sur 1000 restent dedans. Deux signaux doivent déclencher un arrêt et une recherche de cause : **un point hors des limites** (le hasard seul ne le produit qu'environ 3 fois sur 1000) et **une série anormale** — par exemple 2 points sur 3 consécutifs en zone A (au-delà de 2σ), ou 7 points consécutifs du même côté de la moyenne.

![Carte de contrôle : limites UCL et LCL à ± 3σ autour de la moyenne, une dérive montante, puis un point hors limite marqué d'une croix qui déclenche l'arrêt](img/lean-six-sigma-carte-controle.svg)

**Ce que cela représente.** La carte sépare deux mondes : les **causes communes** (le bruit normal du processus, qui fait osciller les points dans les limites — on ne cherche pas de coupable, on améliore le processus) et les **causes spéciales** (un outil qui s'use, un lot de matière différent, un réglage oublié — on arrête et on cherche). La règle d'or de Shewhart : agir sur une cause spéciale quand elle se manifeste, agir sur le système seulement quand la carte est stable. Intervenir sur un réglage à chaque point un peu haut, c'est amplifier le bruit au lieu de le réduire.

## Les 8 gaspillages : DOWNTIME

Réduire les défauts ne suffit pas : un processus peut devenir « capable » et rester ruineux. Le Lean, premier maillon de ce fil, classifie les activités sans valeur en 8 gaspillages, mémorisables par l'acronyme DOWNTIME. Six Sigma traite en profondeur le premier (les Défauts), mais un DMAIC honnête chiffre les huit au démarrage, car ils se nourrissent entre eux : les stocks cachent les défauts, les défauts créent des transports et des retouches, la surproduction fabrique des défauts en série.

![Les 8 gaspillages DOWNTIME avec un exemple d'atelier d'usinage pour chacun : défauts, surproduction, attentes, talents non exploités, transports, stocks, mouvements inutiles, traitements superflus](img/lean-six-sigma-gaspillages.svg)

**Ce que cela représente.** Chaque pastille est une catégorie de dépense qui ne crée aucune valeur pour le client, avec son exemple d'atelier. Le lien avec la mesure est direct : un stock de 2 semaines d'en-cours (I) fait qu'un défaut d'usinage met 15 jours à se révéler, donc 15 jours de pièces défectueuses produites avant détection. Réduire les gaspillages de flux (Lean) rend la mesure plus rapide, donc le DMAIC plus efficace.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| μ (mu) | Moyenne du processus, son centrage | Alésage moyen à 50,010 mm pour une cible de 50,000 |
| σ (sigma) | Écart-type, la dispersion du processus | ± 0,012 mm autour de la moyenne |
| LSI / LSS | Limites de spécification inférieure / supérieure (tolérance client) | 49,970 mm / 50,030 mm |
| Cp | Capabilité potentielle : tolérance / 6σ, sans regarder le centrage | 0,83 : la tolérance ne contient que 5σ |
| Cpk | Capabilité réelle : distance à la limite la plus proche / 3σ | 0,56 : le décentrage détruit la capabilité |
| DPU | Défauts par unité | 0,048 défaut par carter |
| DPMO | Défauts par million d'opportunités | 48 000 DPMO ≈ 3,2σ |
| CTQ | Caractéristique critique pour le client (Critical To Quality) | L'alésage du carter, pas l'épaisseur de peinture |
| X̄ | Moyenne d'un sous-groupe, point de la carte de contrôle | Moyenne de 5 pièces par jour |
| UCL / LCL | Limites haute et basse de la carte de contrôle (μ ± 3σ/√n) | 50,026 / 49,994 mm |
| Green Belt / Black Belt | Praticien formé (à temps partiel / à temps plein) qui pilote un DMAIC | Le technicien méthodes formé, libéré 50 % de son temps |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    L["Lean et Kaizen<br/>valeur, gaspillages,<br/>amélioration continue"]
    S["Six Sigma<br/>DMAIC, σ, DPMO,<br/>capabilité"]
    C2["CMMI<br/>maturité des processus<br/>de l'artisanat au mesuré"]
    L --> S --> C2
```

Ce cours est le premier maillon rédigé du fil Qualité & Lean, mais il s'appuie en texte sur les idées de **Lean** (qu'est-ce que la valeur pour le client ? quels gaspillages ?) et de **Kaizen** (améliorer petit et souvent, avec ceux qui font le travail) qui seront approfondies dans les maillons précédents de ce fil. Six Sigma est historiquement né de cette rencontre : un Kaizen sans mesure ne prouve rien, une statistique sans terrain ne change rien. Le DMAIC est précisément la greffe de la rigueur de mesure sur le rythme de l'amélioration continue.

Vers l'aval, la démarche prépare [CMMI](cmmi.md) : un CMMI de niveau 4 ou 5 (« processus quantitativement gérés ») suppose exactement les objets de ce cours — des processus dont on connaît σ, dont on suit la capabilité, et dont les cartes de contrôle détectent les dérives avant le client. On ne peut pas « gérer quantitativement » un processus dont personne n'a jamais compté les DPMO. De même, l'esprit DMAIC — définir, mesurer, prouver, corriger, contrôler — irrigue tous les fils : le contrôle d'un planning prédictif du fil 1 ou la courbe en S de la valeur acquise du fil 4 sont d'autres cartes de contrôle, appliquées au délai et au coût.

# Exemple travaillé

**La situation.** Un atelier usine un alésage de carter à la cote nominale de 50,000 mm avec une tolérance de ± 0,030 mm : LSI = 49,970 mm, LSS = 50,030 mm. Le client a renvoyé deux lots le mois dernier. La ligne produit 3 200 pièces par semaine ; le tri et la retouche coûtent en moyenne 8 € par pièce défectueuse. Le directeur industriel lance un projet DMAIC de 12 semaines avec un Green Belt à mi-temps, le régleur, le responsable qualité et le chef d'atelier.

![Distribution exacte des cotes de l'alésage avant (μ = 50,010 ; σ = 0,012) et après (μ = 50,001 ; σ = 0,008) le DMAIC, avec la tolérance et la zone de rebut](img/lean-six-sigma-exemple-distribution.svg)

**Étape 1 — Define.** L'équipe cadre le problème : le CTQ est l'alésage (le client n'a jamais réclamé sur une autre cote), le périmètre est une machine (la M4), l'objectif est écrit en chiffres : diviser les défauts par dix en 12 semaines. On mesure la ligne de base de sortie : sur les 4 dernières semaines, 12 800 pièces produites, 614 défectueuses. Le DPU vaut $614 / 12\,800 = 0{,}048$ défaut par pièce, et le DPMO :

$$\text{DPMO} = \frac{614}{12\,800} \times 1\,000\,000 = 47\,969 \approx 48\,000$$

Le niveau sigma s'obtient en cherchant z tel que la part de défauts vaille 4,8 % : z = 1,66, donc $1{,}66 + 1{,}5 = 3{,}2\sigma$ — un niveau typique d'atelier non maîtrisé. Le coût de non-qualité vaut $614 \times 8 = 4\,912$ € par semaine, soit environ 255 k€ par an : la charte est signée sur cette base. ✓ (ordre de grandeur : 4,8 % de défauts sur un alésage non suivi, plausible.)

**Étape 2 — Measure.** Avant toute analyse de cause, on vérifie l'instrument (le comparateur est recalibré) et on relève 125 pièces en 25 sous-groupes de 5. Résultats : μ = 50,010 mm, σ = 0,012 mm. La distribution est celle de la courbe bleue du dessin. La capabilité :

$$\text{Cp} = \frac{50{,}030 - 49{,}970}{6 \times 0{,}012} = \frac{0{,}060}{0{,}072} = 0{,}83$$

La tolérance ne contient que 5 σ de dispersion au lieu de 6 : le processus est **structurellement** incapable, même parfaitement centré. Et il ne l'est pas :

$$\text{Cpk} = \frac{\min(50{,}030 - 50{,}010 \; ; \; 50{,}010 - 49{,}970)}{3 \times 0{,}012} = \frac{0{,}020}{0{,}036} = 0{,}56$$

On vérifie par les défauts attendus : au-dessus de la LSS, z = (50,030 − 50,010) / 0,012 = 1,67, soit 4,75 % de la courbe ; au-dessous de la LSI, z = 3,33, soit 0,04 %. Total ≈ 4,8 %, soit 48 000 DPMO — la mesure rejoint le comptage de la phase Define (✓ cohérence). Le décentrage (8 µm) explique la moitié du mal, la dispersion l'autre moitié : déjà, on sait qu'il y a deux chantiers.

**Étape 3 — Analyze.** L'équipe porte les 25 moyennes de sous-groupes sur une carte X̄, avec les limites calculées à partir du processus : σ/√n = 0,012 / √5 = 0,0054 mm, donc UCL = 50,010 + 3 × 0,0054 = 50,026 mm et LCL = 49,994 mm.

![Carte X̄ exacte de la phase Analyze : 20 sous-groupes de 5 pièces, la moyenne dérive de 50,002 à 50,029 mm, les points 19 et 20 franchissent l'UCL avant la tolérance](img/lean-six-sigma-exemple-carte.svg)

**Sur le graphe.** Les 10 premiers sous-groupes oscillent autour de 50,004 mm, dans les limites : c'est la voix du processus. À partir du sous-groupe 11, la moyenne monte de façon quasi continue (50,007 → 50,029) et les points 19 et 20 franchissent l'UCL de 50,026 mm : un signal de cause spéciale, pas du hasard (probabilité d'un point hors limite par simple bruit ≈ 0,3 %). La carte sonne **avant** la tolérance : l'UCL (50,026) est sous la LSS (50,030), donc la dérive est détectée alors qu'il reste de la marge. En croisant avec le journal de production, la cause est prouvée : la dérive suit l'usure de l'outil et repart de zéro — mal — à chaque changement de lot, le réglage étant fait « à l'œil ».

**Étape 4 — Improve.** Deux contre-mesures sont testées sur la M4 pendant deux semaines : compensation automatique d'usure sur la commande numérique, et gabarit de présélection pour le réglage de début de lot. Nouveau relevé de 125 pièces : μ = 50,001 mm, σ = 0,008 mm — la courbe verte du premier dessin. La dispersion a baissé (le gabarit supprime le réglage approximatif) et le centrage est revenu sur la nominale :

$$\text{Cp} = \frac{0{,}060}{6 \times 0{,}008} = 1{,}25 \qquad \text{Cpk} = \frac{\min(0{,}029 \; ; \; 0{,}031)}{0{,}024} = 1{,}21$$

Les défauts attendus tombent : au-dessus de la LSS, z = 0,029 / 0,008 = 3,63 (0,014 %) ; au-dessous de la LSI, z = 3,88 (0,005 %). Total ≈ 0,02 %, soit 198 DPMO ; le niveau sigma vaut z ≈ 3,55, donc $3{,}55 + 1{,}5 = 5{,}0\sigma$. Les défauts sont divisés par $48\,000 / 198 \approx 240$. Le coût des contre-mesures (45 k€) est remboursé en $45\,000 / 4\,912 \approx 9$ semaines de coût de non-qualité évité. ✓ (Cpk 1,21 > 1,0 : capable, mais encore sous la cible 1,33 — voir Control.)

```python run
from math import sqrt, erf

def part_defauts(mu, sigma, lsi, lss):
    q = lambda z: 0.5 * (1 + erf(z / sqrt(2)))   # loi normale cumulée
    return (1 - q((lss - mu) / sigma)) + (1 - q((mu - lsi) / sigma))

def capabilite(mu, sigma, lsi, lss):
    cp  = (lss - lsi) / (6 * sigma)
    cpk = min(lss - mu, mu - lsi) / (3 * sigma)
    return cp, cpk, part_defauts(mu, sigma, lsi, lss) * 1e6

LSI, LSS = 49.970, 50.030
print("Avant :", capabilite(50.010, 0.012, LSI, LSS))
print("Après :", capabilite(50.001, 0.008, LSI, LSS))
```

Le script affiche pour l'avant Cp = 0,83, Cpk = 0,56 et 48 219 DPMO, pour l'après Cp = 1,25, Cpk = 1,21 et 198 DPMO : identique aux calculs manuels ci-dessus (✓), l'écart de 48 000 à 48 219 vient de l'arrondi du comptage initial.

**Étape 5 — Control.** Le gain n'existe que s'il tient. Trois verrous sont posés : la carte X̄ continue avec les **nouvelles** limites (μ = 50,001, UCL = 50,012, LCL = 49,990 mm) affichée en atelier ; un plan de réaction écrit (un point hors limite ou 7 points du même côté → arrêt, appel du régleur, note dans le journal) ; un audit mensuel de capabilité avec objectif Cpk ≥ 1,33 — l'écart restant (1,21) justifie le prochain DMAIC, centré cette fois sur la réduction de σ. Les deux gabarits deviennent le standard de réglage, référencé dans le dossier machine.

# Pièges classiques

> **Piège classique** : déclarer la victoire à la fin d'Improve et sauter la phase Control. Sans verrou, la dérive revient : sans compensation d'usure, la moyenne remonte de 2 µm par semaine ; en 6 semaines μ = 50,013 mm et le Cpk retombe à 0,017 / 0,024 = 0,71, avec environ 1 % de défauts. On détecte ce piège en vérifiant qu'un standard, une carte tenue et un responsable nommé existent **avant** de clore le projet.

> **Piège n°2** : communiquer le Cp au client en croyant présenter la capabilité réelle. Sur l'exemple du chapitre, Cp = 1,25 après amélioration flatte, mais calculé avant amélioration le même type d'erreur donnait Cp = 0,83 contre Cpk = 0,56 : la moitié des défauts venait du décentrage, invisible dans le Cp. On le détecte en calculant toujours les deux : un Cp nettement supérieur au Cpk signifie « dispersions correctes, réglage mauvais » — et le remède coûte un réglage, pas une machine.

> **Piège n°3** : calculer un Cp ou un Cpk sur un processus qui n'est pas sous contrôle. Pendant la dérive de l'exemple, un Cpk recalculé chaque semaine donnait 0,75, puis 0,62, puis 0,48 — sans qu'aucune caractéristique du processus n'ait changé : le chiffre suivait la dérive, pas la capabilité. On détecte ce piège en imposant l'ordre des outils : la carte de contrôle d'abord (pas de signal), la capabilité ensuite. Un Cpk sur processus instable n'a pas plus de sens qu'une moyenne de salaires sur un échantillon biaisé.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Compter les défauts d'un atelier de câblage

Un atelier de câblage produit 5 000 connexions par semaine. Le contrôle final relève 75 défauts par semaine. Chaque défaut coûte 22 € (recâblage et re-contrôle).

1. Calculer le DPU et le DPMO.
2. En déduire le niveau sigma (part de défauts → z → z + 1,5).
3. Un Kaizen de standardisation ramène les défauts à 8 par semaine. Calculer le nouveau DPMO et le nouveau niveau sigma.
4. Calculer le gain hebdomadaire et le facteur de réduction des défauts.

**Solution.**

1. $\text{DPU} = 75 / 5\,000 = 0{,}015$ ; $\text{DPMO} = 0{,}015 \times 1\,000\,000 = 15\,000$ DPMO.

2. La part de défauts vaut 1,5 % ; la table normale donne z = 2,17 ; niveau sigma $= 2{,}17 + 1{,}5 = 3{,}7\sigma$.

3. $\text{DPMO} = (8 / 5\,000) \times 1\,000\,000 = 1\,600$ DPMO ; part de défauts 0,16 %, z = 2,95, niveau $= 4{,}4\sigma$.

4. Gain : $(75 - 8) \times 22 = 1\,474$ € par semaine ; les défauts sont divisés par $75 / 8 = 9{,}4$.

![Exercice 1, correction : DPMO de l'atelier de câblage avant (15 000, 3,7σ) et après (1 600, 4,4σ), échelle logarithmique](img/lean-six-sigma-ex1-dpmo.svg)

**Sur le graphe.** Les deux barres sont tracées en échelle logarithmique, comme l'escalier sigma du cours : l'écart visuel (environ une demi-division) correspond au facteur 9,4 calculé en question 4, et le passage de 3,7σ à 4,4σ reste sous le niveau 5σ — l'atelier a fait un excellent Kaizen, mais un DMAIC complet serait nécessaire pour approcher 6σ (3,4 DPMO).

## Exercice 2 — La capabilité d'une rectification

Une rectification produit un arbre à la cote 25,000 ± 0,020 mm (LSI = 24,980 ; LSS = 25,020). Le relevé de 100 pièces donne μ = 25,004 mm et σ = 0,006 mm.

1. Calculer Cp.
2. Calculer Cpk et le décentrage (μ − nominale).
3. Calculer la part de pièces hors tolérance attendue (z à chaque limite), puis les DPMO.
4. Le client exige Cpk ≥ 1,33 : le récentrage seul suffit-il ?

**Solution.**

1. $\text{Cp} = (25{,}020 - 24{,}980) / (6 \times 0{,}006) = 0{,}040 / 0{,}036 = 1{,}11$.

2. Décentrage = 25,004 − 25,000 = 4 µm ; distances aux limites : 0,016 mm et 0,024 mm ; $\text{Cpk} = 0{,}016 / 0{,}018 = 0{,}89$.

3. Côté LSS : z = 0,016 / 0,006 = 2,67 → 0,38 % ; côté LSI : z = 0,024 / 0,006 = 4,00 → 0,003 %. Total ≈ 0,39 %, soit environ 3 900 DPMO.

4. En recentrant à 25,000 : $\text{Cpk} = 0{,}020 / 0{,}018 = 1{,}11 = \text{Cp}$. Non : le récentrage élimine les défauts (on tombe à z = 3,33 de chaque côté, soit environ 0,09 %) mais la cible client exige de réduire aussi σ à environ $0{,}020 / (3 \times 1{,}33) = 0{,}005$ mm.

![Exercice 2, correction : distribution de la cote rectifiée (μ = 25,004 ; σ = 0,006) décentrée de 4 µm dans la tolérance 25,000 ± 0,020 mm, avec 0,39 % de pièces hors tolérance](img/lean-six-sigma-ex2-capabilite.svg)

**Sur le graphe.** La bosse bleue est presque entièrement dans la bande verte de tolérance — et pourtant Cpk = 0,89 < 1,33. Le décentrage de 4 µm (double flèche orange) place la limite LSS à seulement 2,67 σ de la moyenne : la queue qui dépasse à droite (zone rouge, 0,39 %) suffit à remplir un container de rebuts. La lecture graphique retrouve le calcul : distance à la limite la plus proche 0,016 mm = 2,67 σ.

## Exercice 3 — Choisir l'investissement (exercice pivot : décision)

Revenons à la ligne d'usinage du chapitre après la phase Measure : Cpk = 0,56, 48 000 DPMO, coût de non-qualité 4 912 € par semaine. Le client vient d'annoncer qu'il exigera Cpk ≥ 1,33 à la revue qualité dans 3 mois. Deux options sont chiffrées : **A** — réglage systématique + maintenance préventive de l'outil, 12 k€, dispersion ramenée à σ = 0,007 mm avec μ = 50,002 mm ; **B** — machine neuve plus précise, 180 k€, dispersion ramenée à σ = 0,005 mm avec μ = 50,003 mm. Le directeur industriel ne peut financer qu'une seule option ce trimestre.

![Exercice 3 : arbitrage entre deux investissements — option A (12 k€, Cpk = 1,33, payback 2,4 semaines) et option B (180 k€, Cpk = 1,80, payback 37 semaines) pour passer de Cpk = 0,56 à la cible client 1,33](img/lean-six-sigma-ex3-decision.svg)

1. Calculer Cp et Cpk pour l'option A.
2. Calculer Cp et Cpk pour l'option B.
3. Calculer le payback de chaque option avec le coût de non-qualité de 4 912 € par semaine.
4. Décider : quelle option recommander à la revue qualité, et que dire de l'autre ?

**Solution.**

1. Option A : $\text{Cp} = 0{,}060 / (6 \times 0{,}007) = 1{,}43$ ; distances : LSS − μ = 0,028, μ − LSI = 0,032 ; $\text{Cpk} = 0{,}028 / 0{,}021 = 1{,}33$ — la cible est atteinte exactement.

2. Option B : $\text{Cp} = 0{,}060 / 0{,}030 = 2{,}00$ ; distances : 0,027 et 0,033 ; $\text{Cpk} = 0{,}027 / 0{,}015 = 1{,}80$ — très au-delà de la cible.

3. Payback A : $12\,000 / 4\,912 = 2{,}4$ semaines ; payback B : $180\,000 / 4\,912 = 36{,}6$ semaines, soit plus de 8 mois — hors délai de la revue qualité pour être amorti.

4. Recommandation : **option A**. Elle atteint exactement la cible client (1,33) pour 7 % du coût de B, avec un remboursement en moins d'un mois. L'option B n'est pas mauvaise, elle est sur-spécifiée pour le besoin : sa sur-capabilité (1,80) ne se monétise que si le carnet double ou si le client resserre la tolérance — on la garde comme réponse documentée à ce scénario. ✓ (vérification : 12 k€ ≈ 2,4 semaines × 4 912 €.)

![Exercice 3, correction : Cpk actuel (0,56), option A (1,33, la cible exacte) et option B (1,80), avec la ligne de cible client à 1,33](img/lean-six-sigma-ex3-corrige.svg)

**Sur le graphe.** La barre A touche exactement la ligne de cible (1,33) : le calcul 0,028 / 0,021 = 1,33 s'y lit. La barre B la dépasse largement (1,80), mais ce dépassement n'achète rien pour la revue qualité — c'est du capital immobilisé. La décision de gestion ne porte donc pas sur « quel est le meilleur Cpk » mais sur « quel Cpk suffit, au moindre coût, dans le délai » : c'est le rôle du chef de projet d'arbitrer, l'ingénieur qualité fournissant les chiffres.

# Ce qu'il faut retenir

- Six Sigma raisonne en dispersion (σ) comparée à la tolérance, et mène chaque réduction de défauts comme un projet DMAIC avec un livrable par phase.

  - $\boldsymbol{\text{DMAIC} = \text{Define} \to \text{Measure} \to \text{Analyze} \to \text{Improve} \to \text{Control}}$

- Le Cp mesure la capabilité potentielle : la tolérance contient-elle la dispersion ?

  - $\boldsymbol{\text{Cp} = \dfrac{\text{LSS} - \text{LSI}}{6\sigma}}$

- Le Cpk mesure la capabilité réelle : il intègre le décentrage, et seul il engage vis-à-vis du client.

  - $\boldsymbol{\text{Cpk} = \dfrac{\min(\text{LSS} - \mu \; ; \; \mu - \text{LSI})}{3\sigma}}$

- Les DPMO rendent les petits taux de défauts lisibles, et le niveau sigma les convertit en échelle commune (3,4 DPMO = 6σ).

  - $\boldsymbol{\text{DPMO} = \dfrac{\text{défauts}}{\text{unités} \times \text{opportunités}} \times 1\,000\,000}$

- La carte de contrôle sépare le bruit normal (causes communes) du signal (causes spéciales) grâce aux limites calculées à ± 3σ.

  - $\boldsymbol{\text{UCL/LCL} = \mu \pm 3\dfrac{\sigma}{\sqrt{n}}}$

- Centrer coûte un réglage, réduire σ coûte de l'ingénierie : toujours régler avant d'investir.

  - $\boldsymbol{\text{Cp} - \text{Cpk} > 0 \Rightarrow \text{décentrage} \Rightarrow \text{réglage d'abord}}$

- Un gain non verrouillé est un gain perdu : sans standard et carte de contrôle, la dérive revient en quelques semaines.

- Les 8 gaspillages (DOWNTIME) et la variabilité se nourrissent entre eux : le Lean fluidifie, Six Sigma resserre, les deux se combinent en Lean Six Sigma.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir si mon processus tient la tolérance | Cp = (LSS − LSI) / 6σ, puis Cpk avec le décentrage | Capabilité |
| Compter les défauts de façon lisible | DPMO = défauts / (unités × opportunités) × 10⁶ | DPMO et niveau sigma |
| Traduire les DPMO en niveau sigma | part de défauts → z, puis z + 1,5 (table standard) | DPMO et niveau sigma |
| Détecter une dérive avant le client | Carte X̄, limites μ ± 3σ/√n, règles des signaux | Carte de contrôle |
| Prouver une cause avant de corriger | Analyze : carte + croisement avec le journal de production | Exemple travaillé |
| Chiffrer ce qui ne crée pas de valeur | Les 8 gaspillages DOWNTIME | Les 8 gaspillages |
| Piloter la réduction des défauts | Projet DMAIC, un livrable par phase, ceintures ASQ | DMAIC |
| Décider d'investir en capabilité | Cpk attendu vs cible client + payback en semaines | Exercice 3 |
| Verrouiller le gain | Standard + carte tenue + audit Cpk mensuel | Phase Control |

# Ressources et liens

- [Recherche YouTube : DMAIC expliqué en français](https://www.youtube.com/results?search_query=dmaic+six+sigma+explication+fran%C3%A7ais)
- [Recherche YouTube : Cp et Cpk, capabilité d'un processus](https://www.youtube.com/results?search_query=cp+cpk+capabilit%C3%A9+processus+explication)
- [Recherche YouTube : carte de contrôle et MSP](https://www.youtube.com/results?search_query=carte+de+contr%C3%B4le+ma%C3%AEtrise+statistique+des+processus)
- [Recherche YouTube : DPMO et calcul du niveau sigma](https://www.youtube.com/results?search_query=dpmo+niveau+sigma+calcul+six+sigma)
- [Recherche YouTube : ceintures Six Sigma, Green Belt et Black Belt](https://www.youtube.com/results?search_query=six+sigma+green+belt+black+belt+certification+fran%C3%A7ais)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
