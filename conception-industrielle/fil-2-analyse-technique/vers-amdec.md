---
titre: Des fonctions techniques à l'AMDEC
niveau: avance
classe: BAC+3
tags: [but-gmp, analyse-fonctionnelle, amdec, criticite, fiabilite]
ordre: 5
resume: Chaque fonction technique de la cellule de palettisation peut se perdre, se dégrader ou se produire hors commande. L'AMDEC part du diagramme de blocs, relie chaque mode de défaillance à sa cause, à son effet sur les fonctions de service et à sa détection, cote sa criticité C = G × F × D, puis choisit les actions sous un budget et les relie à la fiabilité et à la disponibilité.
---

> **Fil rouge 2 (analyse fonctionnelle technique)** · **Référentiel : normes françaises (NF) reprenant des normes européennes (EN), NF EN IEC 60812 (édition d'octobre 2018), reprise d'une norme de la Commission électrotechnique internationale (IEC)** · **Vient de** : [Le diagramme de blocs : flux et interfaces](diagramme-de-blocs.md) · **Sert à** : [Risques](../../management-de-projet/fil-4-pilotage/risques.md), [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md), [Cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 17 juin 2021), 2e et 3e années au BO spécial n° 4 du 26 mai 2022 · compétence « Développer », niveau 2 « Proposer des solutions dans un cas complexe » et niveau 3 « Proposer des solutions validées », composante essentielle « En validant chaque solution de façon pertinente » ; ressources R3.05, R4.05 et R5.05 « Ingénierie de construction mécanique » ; approfondissement : Diplôme d'ingénieur du Conservatoire national des arts et métiers (Cnam), spécialité mécanique, parcours structure (CYC9403A), inscrit au répertoire national des certifications professionnelles (RNCP) sous les fiches 39056 puis 42534, blocs de compétences BC02 (bloc « Concevoir, dimensionner et protyper [sic] des produits ou des systèmes mécaniques industriels complexes ») et BC04 (bloc « Installer, mettre en service, maintenir et faire évoluer techniquement les systèmes mécaniques industriels complexes ») ; référentiel du métier : NF EN IEC 60812

# Ce que la méthode représente

## Le problème : une cellule qui marche, jusqu'au premier carton qui tombe

Le diagramme de blocs du cours précédent montre comment la cellule de palettisation remplit ses fonctions. Le convoyeur amène les cartons, le robot les prend par ventouses, l'automate programmable (API) compte les couches. Tout cela décrit la cellule quand elle marche.

Or une cellule tombe aussi en panne. Un vacuostat encrassé par la farine ne voit plus la perte de vide : le carton de 12 kg tombe pendant le transfert. Un opérateur neutralise (« shunte ») la barrière immatérielle pour évacuer une palette plus vite : la protection des personnes disparaît.

L'**analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC)** recense ces défaillances avant qu'elles n'arrivent. Elle part des fonctions techniques, pas des pannes déjà vues. Elle classe chaque défaillance par sa criticité, puis décide des actions qui la font baisser.

Le programme du bachelor universitaire de technologie (BUT) demande, au niveau 3 de la compétence « Développer », de « proposer des solutions validées ». L'AMDEC fait partie de cette validation. Elle montre que la solution choisie reste sûre et disponible quand une ventouse s'use ou qu'un capteur s'encrasse.

::: facile
La cellule de palettisation peut **tomber en panne**.
Un carton peut tomber pendant le transfert.
Une personne peut contourner une protection.
L'**analyse des défaillances** cherche ces pannes à l'avance.
Elle part de ce que chaque partie de la cellule doit faire.
Elle classe les pannes, de la plus grave à la moins grave.
:::

## Mode, cause, effet, détection : les mots de la méthode

La norme NF EN IEC 60812 décrit l'analyse des modes de défaillance et de leurs effets (AMDE) et sa variante avec criticité, l'AMDEC. Le cours en retient cinq mots, avec leur sens courant en bureau d'études.

- **Défaillance.** La fin de l'aptitude d'un constituant à accomplir sa fonction technique : la ventouse ne tient plus le carton.
- **Mode de défaillance.** La manière dont la défaillance se voit, du point de vue de la fonction : « vide insuffisant », « butée qui ne monte pas ».
- **Cause.** Ce qui produit le mode : lèvres de ventouse usées, vérin grippé par la farine, câble coupé.
- **Effet.** La conséquence du mode, d'abord sur le constituant, puis sur une fonction de service du cahier des charges : FP1 (constituer des palettes), FC3 (convoyeur amont) ou FC6 (protéger les personnes).
- **Détection.** Le moyen de voir le mode ou sa cause avant que l'effet n'atteigne la production ou une personne.

Ces mots forment une chaîne. Une cause produit un mode, qui produit un effet. La détection tente de couper la chaîne avant l'effet.

::: facile
Une **défaillance** arrive quand une pièce arrête de faire son travail.
Le **mode** dit comment on voit cette panne.
La **cause** dit pourquoi la panne arrive.
L'**effet** dit ce que la panne change pour l'usine ou pour une personne.
La **détection** sert à voir la panne avant son effet.
:::

## Du diagramme de blocs à la grille

Le fil 2 a fourni les entrées. Les fonctions techniques (FT), comme FT22 (maintenir le carton), viennent du diagramme FAST (technique d'analyse fonctionnelle et systématique). Le diagramme de blocs fournit les constituants. Leurs flux et leurs interfaces y figurent aussi : électricité, air comprimé, signaux. Les effets se lisent sur les fonctions de service du fil 1.

L'AMDEC range ces informations dans une **grille** : un tableau dont chaque ligne est un mode de défaillance. Les colonnes suivent la chaîne : fonction technique, constituant, mode, cause, effet, détection, puis trois notes et la criticité. Une colonne d'actions et une colonne de nouvelle criticité ferment la ligne.

La grille parcourt le diagramme de blocs, bloc par bloc, flux par flux. Un bloc oublié dans le diagramme sera aussi oublié dans la grille.

::: facile
On part du **diagramme de blocs** de la cellule.
On prend chaque partie, l'une après l'autre.
Pour chaque partie, on écrit ses pannes dans un **tableau**.
Chaque ligne du tableau décrit une seule panne.
:::

## AMDEC produit, procédé et machine

La même méthode s'applique à trois objets différents. On choisit l'objet avant d'ouvrir la grille : c'est lui qui fixe ce que l'on appelle « fonction » et « effet ».

- **AMDEC produit.** Elle porte sur la conception du produit. Pour l'intégrateur, la cellule est son produit : le préhenseur tient-il le carton de 12 kg en toute circonstance ?
- **AMDEC procédé.** Elle porte sur les étapes de fabrication. Ici, les étapes de la palettisation : prise, transfert, dépose, changement de couche, évacuation.
- **AMDEC machine.** Elle porte sur un moyen de production en service, pour préparer sa maintenance. La biscuiterie la fera sur la cellule installée.

Ce cours conduit une AMDEC produit de la cellule. Il en garde les effets sur les fonctions de service, car ce sont elles que la biscuiterie a payées.

::: facile
La méthode peut étudier un **produit**, une **façon de fabriquer** ou une **machine**.
On choisit l'objet de l'étude avant de commencer.
Ce cours étudie la cellule comme un produit.
:::

# Les règles et les outils

## Règle 1 — Chercher les trois modes de chaque fonction technique

On prend chaque fonction technique, l'une après l'autre, et l'on pose trois questions. Que se passe-t-il si la fonction ne se fait plus ? Si elle se fait mal ? Si elle se fait sans être commandée ?

- **Perte de fonction.** La fonction ne se fait plus : le préhenseur ne fait plus le vide.
- **Dégradation.** La fonction se fait, mais hors de ses niveaux : le vide est insuffisant, la butée monte trop tard.
- **Fonction intempestive.** La fonction se fait sans commande, ou à contretemps : le préhenseur lâche le carton hors de la zone de dépose.

![Une fonction technique, trois modes de défaillance : la fonction technique FT22 « maintenir le carton » pendant le transfert (en bleu) peut se perdre (en rouge : plus de vide, coupure de l'air 6 bar), se dégrader (en orange : vide insuffisant, ventouse usée) ou se produire hors commande (en violet : lâcher du carton hors dépose, câble de commande du distributeur coupé)](img/amdec-modes.svg)

**Sur le schéma.**

- **Cadre bleu.** La fonction technique FT22 du préhenseur, telle qu'elle sort du diagramme FAST : maintenir le carton pendant le transfert.
- **Branche rouge.** La perte : plus de vide, par exemple à la suite d'une coupure de l'air comprimé à 6 bar, qui relève de FC10 (alimentation en air comprimé).
- **Branche orange.** La dégradation : un vide insuffisant, dû à des lèvres de ventouse usées.
- **Branche violette.** La fonction intempestive : le carton est lâché hors de la zone de dépose quand le câble de commande du distributeur est coupé.
- **Interprétation.** Trois questions par fonction suffisent à éviter les oublis ; chaque mode trouvé devient une ligne de la grille.

## Règle 2 — Remonter de la cause à la fonction de service

Une ligne de la grille se lit comme une phrase : « cette cause produit ce mode, qui a cet effet sur cette fonction de service ; on le voit par ce moyen. » L'effet s'écrit jusqu'au cahier des charges, avec le nom de la fonction de service touchée.

Trois contrôles gardent la ligne juste.

- **Un seul mode par ligne.** Deux causes du même mode font deux lignes, car elles n'auront pas la même fréquence ni la même action.
- **L'effet cite une fonction de service.** « Carton qui glisse » est un effet local ; « prise ratée, arrêt court : FP1 touchée » est l'effet qui compte.
- **La détection agit avant l'effet.** Un signal qui apparaît après la chute du carton ne détecte rien : il constate.

![Chaîne d'une ligne AMDEC : la cause (en marron, lèvres de ventouse usées, F = 4) produit le mode (en orange, vide insuffisant), qui a un effet local (carton qui glisse) puis un effet sur la fonction de service FP1 (en bleu, prise ratée, arrêt court, G = 2) ; la détection (en vert, contrôle visuel des ventouses à la prise de poste, D = 2) agit avant l'effet ; criticité C = 2 × 4 × 2 = 16](img/amdec-chaine.svg)

**Sur le schéma.**

- **Cadre marron.** La cause, des lèvres de ventouse usées ; c'est elle qui porte la fréquence, notée $F = 4$.
- **Cadres orange et violet.** Le mode, un vide insuffisant, puis son effet local : le carton glisse sous la ventouse.
- **Cadre bleu.** L'effet sur la fonction de service FP1 : une prise ratée et un arrêt court ; c'est lui qui porte la gravité, $G = 2$.
- **Cadre vert.** La détection, un contrôle visuel des ventouses à chaque prise de poste, notée $D = 2$, qui agit sur le mode avant l'effet.
- **Interprétation.** Chaque note s'attache à un maillon de la chaîne ; la règle 3 les combine en $C = 2 \times 4 \times 2 = 16$.

## Règle 3 — Coter G, F et D, puis calculer la criticité

Chaque ligne reçoit trois notes entières. Le cours prend des **grilles de 1 à 4** : quatre niveaux obligent à trancher, sans niveau du milieu où ranger les cas douteux. La **gravité** $G$ note l'effet, la **fréquence** $F$ note la cause, la **détection** $D$ note le risque de ne pas voir le mode à temps.

Plus $D$ est grand, moins le mode se voit avant son effet.

| Note | Gravité $G$ (effet) | Fréquence $F$ (cause) | Détection $D$ (non-détection) |
|---|---|---|---|
| 1 | arrêt de moins de 5 min, aucun produit perdu | moins d'une fois par an | signal automatique qui arrête la cellule avant l'effet |
| 2 | arrêt de 5 min à 1 h, ou carton abîmé | au moins 1 fois et moins de 4 fois par an | vue au contrôle de prise de poste |
| 3 | arrêt de plus de 1 h, ou palette à refaire : FP1 perdue | au moins 4 fois par an, au plus 1 fois par semaine | vue seulement en maintenance préventive |
| 4 | personne exposée (FC6) ou casse lourde | plus d'une fois par semaine | invisible avant l'effet |

La **criticité** $C$ de la ligne est le produit des trois notes :

$$C = G \times F \times D$$

Les classes de fréquence ne se chevauchent pas : « au moins » ouvre une classe, « moins de » la ferme. Un mode qui survient 4 fois par an relève de $F = 3$.

La criticité va de $1 \times 1 \times 1 = 1$ à $4 \times 4 \times 4 = 64$. Les grilles se fixent avant la première cotation. Ensuite, le groupe de travail ne les change plus.

**Ce que cela représente.**

- **Données.** Le mode « le vacuostat ne détecte pas une perte de vide » : carton lâché, palette à refaire ($G = 3$), membrane encrassée une à trois fois par an ($F = 2$), rien ne surveille le vacuostat ($D = 4$).
- **Méthode.** On multiplie les trois notes : $C = G \times F \times D = 3 \times 2 \times 4$.
- **Résultat.** $C = 24$ sur un maximum de 64.
- **Interprétation.** La note de détection pèse autant que la gravité : un capteur de surveillance qui tombe en panne sans bruit est un mode critique.

## Règle 4 — Fixer un seuil d'action et recoter après l'action

Le groupe de travail fixe un **seuil d'action** avant la cotation. Le cours retient deux règles :

- **Seuil de criticité.** Toute ligne de criticité $C \geq 12$ reçoit une action corrective.
- **Règle de gravité.** Toute ligne de gravité $G = 4$ reçoit une action, quelle que soit sa criticité, car une personne est exposée.

Le seuil 12 correspond, par exemple, à deux notes moyennes et une forte : $2 \times 2 \times 3 = 12$. Une action vise l'un des trois maillons de la chaîne.

- **Une action de conception** change l'effet et fait baisser $G$ : un distributeur bistable qui garde le vide sans signal.
- **Une action de maintenance** espace la cause et fait baisser $F$ : un remplacement préventif des ventouses.
- **Une action de surveillance** fait baisser $D$ : l'automate compare à chaque cycle le vide mesuré au vide attendu.

Après l'action, on recote la ligne et l'on calcule la **nouvelle criticité** $C'$. La ligne reste ouverte tant que $C' \geq 12$.

**Ce que cela représente.**

- **Données.** Le mode du vacuostat de la règle 3, $G = 3$, $F = 2$, $D = 4$ ; action : l'automate compare la valeur du vacuostat au vide attendu à chaque cycle.
- **Méthode.** L'action ne touche que la détection, qui passe de 4 à 1 : $C' = G \times F \times D' = 3 \times 2 \times 1$.
- **Résultat.** $C' = 6 < 12$ : la ligne est fermée.
- **Interprétation.** La criticité est divisée par 4 sans changer le vacuostat, seulement le programme de l'automate.

## Règle 5 — Relier la fréquence à la fiabilité et à la disponibilité

La cotation $F$ est une estimation. Quand le fournisseur donne des taux de défaillance, on la remplace par un calcul. Le **taux de défaillance** $\lambda$ est le nombre moyen de pannes par heure de fonctionnement ; on le suppose constant en vie utile, comme dans le cours [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md).

Des constituants **en série** forment une chaîne qui tombe en panne dès que l'un d'eux tombe. Leurs taux s'additionnent :

$$\lambda = \lambda_1 + \lambda_2 + \dots + \lambda_n$$

La **durée moyenne de bon fonctionnement** (MTBF), de l'anglais *mean time between failures*, et la **fiabilité** $R(t)$, probabilité de fonctionner encore à l'instant $t$, s'en déduisent. Le cours [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md) les démontre :

$$\text{MTBF} = \frac{1}{\lambda}$$

$$R(t) = e^{-\lambda t}$$

La chaîne de préhension compte quatre constituants en série. On prend les taux du fournisseur pour les pannes franches : générateur de vide $2 \times 10^{-5}$ par heure, distributeur $3 \times 10^{-5}$, vacuostat $1 \times 10^{-5}$, arrachement d'une ventouse $1{,}4 \times 10^{-4}$.

**Ce que cela représente.**

- **Données.** Quatre taux en série, en pannes par heure : $2 \times 10^{-5}$, $3 \times 10^{-5}$, $1 \times 10^{-5}$ et $1{,}4 \times 10^{-4}$. La cellule produit 3 080 h par an : deux postes de 7 h, 220 jours.
- **Méthode.** On additionne les taux, puis on prend l'inverse : $\lambda = (2 + 3 + 1 + 14) \times 10^{-5} = 2 \times 10^{-4}$ par heure.
- **Résultat.** $\text{MTBF} = \dfrac{1}{2 \times 10^{-4}} = 5\,000$ h de fonctionnement.
- **Interprétation.** La chaîne de préhension tombe franchement en panne une fois toutes les 5 000 h en moyenne. À 3 080 h de production par an, cela fait environ une fois tous les 20 mois.

L'essai de réception sur site du cahier des charges dure 10 jours de production, à deux postes de 7 h, donc $t = 10 \times 14 = 140$ h. On calcule la probabilité que la chaîne de préhension passe cet essai sans panne franche.

:::: calcul Fiabilité de la chaîne de préhension sur l'essai de 140 h
- [2] On part de la loi de fiabilité à taux constant :

  $$R(t) = e^{-\lambda t}$$

- [3] On calcule d'abord l'exposant, sans unité car des heures multiplient des pannes par heure : $\lambda t = 2 \times 10^{-4} \times 140 = 0{,}028$.
- [4] Le produit se fait en deux temps : $2 \times 140 = 280$, puis $280 \times 10^{-4} = 0{,}028$.
- [3] On remplace dans la loi : $R(140) = e^{-0{,}028}$.
- [4] La fonction exponentielle est définie sur $\mathbb{R}$ ; la calculatrice donne $e^{-0{,}028} \approx 0{,}972\,4$.
- [4] Contrôle par l'approximation affine $e^{-x} \approx 1 - x$ pour $x$ petit : $1 - 0{,}028 = 0{,}972$, proche du résultat.
- [1] Résultat :

  $$R(140) = e^{-0{,}028} \approx 0{,}972$$

::::

![Fiabilité de la chaîne de préhension R(t) = e^(−0,0002 t), tracée de 0 à 6 000 h (courbe bleue) : R = 0,972 après 140 h (10 jours de production, point vert), R = 0,540 après 3 080 h (une année de production, point orange) et R = 0,368 à la MTBF de 5 000 h (point violet)](img/amdec-fiabilite.svg)

**Sur le graphe.**

- **Courbe bleue.** La fiabilité $R(t) = e^{-0{,}0002\,t}$, tracée point par point de 0 à 6 000 h.
- **Point vert.** Après l'essai de 140 h, $R(140) \approx 0{,}972$ : moins de 3 chances sur 100 d'une panne franche pendant l'essai.
- **Point orange.** Après une année de production, $3\,080$ h, $R = e^{-0{,}616} \approx 0{,}540$ : 46 chances sur 100 d'avoir eu une panne.
- **Point violet.** À la MTBF, $R(5\,000) = e^{-1} \approx 0{,}368$ : la MTBF n'est pas une durée sans panne garantie.
- **Interprétation.** La chaîne de préhension passera très probablement l'essai ; sur l'année, elle demandera au moins une intervention dans près d'un cas sur deux.

La **disponibilité** relie pannes et réparations. On note **temps moyen de réparation** (MTTR) la durée moyenne de remise en service après une panne, de l'anglais *mean time to repair*. La part du temps où la cellule est en état de produire vaut :

$$A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}$$

**Ce que cela représente.**

- **Données.** Pour la cellule entière, arrêts courts compris, le fournisseur annonce $\text{MTBF} = 50$ h et $\text{MTTR} = 2$ h ; le cahier des charges exige $A \geq 0{,}95$ (FP1, disponibilité sur 10 jours).
- **Méthode.** On applique la formule : $A = \dfrac{50}{50 + 2} = \dfrac{50}{52}$.
- **Résultat.** $A \approx 0{,}962 \geq 0{,}95$.
- **Interprétation.** Le critère est tenu, avec une marge de 1,2 point seulement : une ligne AMDEC qui allonge les réparations peut le faire tomber.

## Approfondissement : limites de l'indice G × F × D et fréquences calculées

Cette partie relève du niveau ingénieur : blocs BC02 « Concevoir, dimensionner et protyper [sic] des produits ou des systèmes mécaniques industriels complexes » et BC04 « Installer, mettre en service, maintenir et faire évoluer techniquement les systèmes mécaniques industriels complexes » du diplôme d'ingénieur du Cnam.

**Un produit de notes ordinales.** $G$, $F$ et $D$ sont des rangs, pas des mesures : passer de 2 à 4 ne double pas le risque. Leur produit ne prend que 16 valeurs différentes sur les $4^3 = 64$ triplets possibles. Six triplets donnent $C = 16$, dont $(4\,;\,1\,;\,4)$ et $(1\,;\,4\,;\,4)$ : une blessure rare et invisible pèse autant qu'un arrêt bénin fréquent.

L'édition 2018 de la norme NF EN IEC 60812 présente plusieurs façons de hiérarchiser les modes, dont cet indice, et en discute les limites. D'où la règle de gravité du cours : $G = 4$ déclenche une action, quelle que soit la criticité. Certaines entreprises lisent aussi d'abord une matrice gravité-fréquence, puis la détection.

**Des classes de fréquence aux taux de défaillance.** On note $T$ la durée de fonctionnement d'une année : avec 220 jours de deux postes de 7 h, $T = 3\,080$ h. Le nombre moyen d'occurrences, sur l'année, d'un mode de taux constant $\lambda$ vaut $\lambda T$. La classe $F = 1$ correspond donc à :

$$\lambda T < 1$$

Soit $\lambda < \dfrac{1}{3\,080} \approx 3{,}25 \times 10^{-4}$ par heure, c'est-à-dire une MTBF de plus de 3 080 h. De même, la classe $F = 2$ correspond à $1 \leq \lambda T < 4$. La chaîne de préhension, avec $\lambda T = 0{,}616$, relève de la classe $F = 1$ pour ses pannes franches. La classe $F = 2$ du mode « plus de vide » vient d'une autre cause, la coupure de l'air comprimé.

La probabilité qu'un mode survienne au moins une fois dans l'année est celle de l'événement contraire de la survie : $1 - e^{-\lambda T}$.

:::: calcul Classe de fréquence et probabilité annuelle de la chaîne de préhension
- [2] On part du nombre moyen de pannes franches sur l'année :

  $$\lambda T = 2 \times 10^{-4} \times 3\,080$$

- [4] Le produit se fait en deux temps : $2 \times 3\,080 = 6\,160$, puis $6\,160 \times 10^{-4} = 0{,}616$.
- [3] On compare à la borne de la classe $F = 1$ : $0{,}616 < 1$, donc la chaîne est en classe $F = 1$.
- [3] La probabilité d'au moins une panne dans l'année est $1 - R(T) = 1 - e^{-\lambda T}$.
- [4] La fonction exponentielle est définie sur $\mathbb{R}$ ; la calculatrice donne $e^{-0{,}616} \approx 0{,}540\,1$.
- [4] On retranche ce nombre à 1 : $1 - 0{,}540\,1 = 0{,}459\,9$.
- [1] Résultat :

  $$1 - e^{-0{,}616} \approx 0{,}460$$

::::

Quand les taux sont connus, une AMDEC quantitative remplace la note $F$ par cette probabilité.

L'usure des ventouses, elle, n'est pas à taux constant. Elle relève de la phase d'usure de la courbe en baignoire, où le taux croît, et de la loi de Weibull. On la traite par la maintenance préventive, d'où la note $F = 4$ tant qu'aucun remplacement n'est planifié.

## Tableau des symboles et termes

| Terme ou symbole | Signification | Exemple (cellule de palettisation) |
|---|---|---|
| Mode de défaillance | manière dont la fonction technique cesse, faiblit ou se produit hors commande | vide insuffisant |
| Cause | ce qui produit le mode | lèvres de ventouse usées |
| Effet | conséquence du mode, jusqu'à la fonction de service | prise ratée, arrêt court : FP1 |
| Détection | moyen de voir le mode avant l'effet | contrôle visuel à la prise de poste |
| $G$ | gravité de l'effet, de 1 à 4 | 4 si une personne est exposée (FC6) |
| $F$ | fréquence de la cause, de 1 à 4 | 4 : plus d'une fois par semaine |
| $D$ | non-détection, de 1 à 4 | 4 : invisible avant l'effet |
| $C = G \times F \times D$ | criticité, de 1 à 64 | $3 \times 2 \times 4 = 24$ |
| Seuil d'action | criticité à partir de laquelle on agit | $C \geq 12$, ou $G = 4$ |
| $C'$ | nouvelle criticité après action | $3 \times 2 \times 1 = 6$ |
| $\lambda$ | taux de défaillance, en pannes par heure | $2 \times 10^{-4}$ par heure |
| MTBF | durée moyenne de bon fonctionnement, $1 / \lambda$ | 5 000 h |
| $R(t) = e^{-\lambda t}$ | fiabilité : probabilité de fonctionner encore à $t$ | $R(140) \approx 0{,}972$ |
| $A$ | disponibilité, $\text{MTBF} / (\text{MTBF} + \text{MTTR})$ | $50 / 52 \approx 0{,}962$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Fonctions de service<br/>et cahier des charges<br/>(fil 1)"] --> B["Fonctions techniques<br/>et diagramme FAST"]
    B --> C["SADT et IDEF0<br/>activités"]
    C --> D["Diagramme de blocs<br/>flux et interfaces"]
    D --> E["AMDEC<br/>modes et criticité"]
    E --> F["Risques<br/>registre du projet"]
    E --> G["Fiabilité<br/>λ, MTBF, R(t)"]
    E --> H["Cycle en V<br/>essais de réception"]
```

Ce cours ferme le fil 2. Le fil 1 avait fixé les fonctions de service et leurs critères, dont la disponibilité d'au moins 95 %. Les cours du fil 2 ont décrit comment la solution choisie les remplit : fonctions techniques, activités, puis [blocs et flux](diagramme-de-blocs.md). L'AMDEC reprend ces blocs et demande ce qui se passe quand l'un d'eux faiblit.

Ses résultats partent dans trois directions. Les lignes encore au-dessus du seuil entrent au registre des [risques](../../management-de-projet/fil-4-pilotage/risques.md) du projet. Les taux de défaillance se calculent avec le cours [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md). Les actions décidées deviennent des essais de la branche droite du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md).

# Exemple travaillé

Le bureau d'études de l'intégrateur ouvre la grille AMDEC du préhenseur. Autour de la table : la conception, la maintenance de la biscuiterie et le responsable de la sécurité. Le seuil d'action est fixé à $C \geq 12$, avec la règle de gravité.

**Étape 1 — Choisir la fonction.** Le diagramme de blocs place le préhenseur entre le robot et le carton. Sa fonction technique FT22 est « maintenir le carton » pendant le transfert. Les ventouses, le générateur de vide, le distributeur et le vacuostat la réalisent.

**Étape 2 — Chercher les trois modes.** La règle 1 donne la perte (plus de vide), la dégradation (vide insuffisant) et la fonction intempestive (lâcher du carton hors dépose).

**Étape 3 — Remplir les lignes.** Pour chaque mode, on écrit la cause, l'effet sur une fonction de service et la détection, puis on cote avec les grilles de la règle 3.

| Mode | Cause | Effet | Détection | $G$ | $F$ | $D$ | $C$ |
|---|---|---|---|---|---|---|---|
| perte : plus de vide | coupure de l'air 6 bar (FC10) | aucune prise, arrêt court (FP1) | le vacuostat arrête le robot avant le transfert | 2 | 2 | 1 | 4 |
| dégradation : vide insuffisant | lèvres de ventouse usées | carton qui glisse, prise ratée (FP1) | contrôle visuel à la prise de poste | 2 | 4 | 2 | 16 |
| intempestive : lâcher hors dépose | câble de commande du distributeur coupé | carton tombé, palette à refaire (FP1) | aucune avant la chute | 3 | 1 | 4 | 12 |

**Étape 4 — Calculer et comparer au seuil.** Les trois criticités valent :

$$C_1 = 2 \times 2 \times 1 = 4$$

$$C_2 = 2 \times 4 \times 2 = 16$$

$$C_3 = 3 \times 1 \times 4 = 12$$

**Ce que cela représente.**

- **Données.** Les trois lignes du tableau, le seuil $C \geq 12$ et la règle de gravité ; aucune ligne n'a $G = 4$.
- **Méthode.** On compare chaque criticité au seuil : $C_1 = 4 < 12$, $C_2 = 16 \geq 12$, $C_3 = 12 \geq 12$.
- **Résultat.** Deux lignes demandent une action, dans l'ordre $C_2 = 16 > C_3 = 12$ : la dégradation, puis la fonction intempestive.
- **Interprétation.** La perte de vide est la plus visible, mais la moins critique : le vacuostat l'arrête avant l'effet.

**Étape 5 — Choisir les actions et recoter.** Pour la dégradation, on remplace les ventouses toutes les 4 semaines. La cause ne survient plus qu'une à trois fois par an : $F$ passe de 4 à 2.

Pour la fonction intempestive, on monte un distributeur bistable, qui garde le vide si son signal disparaît. Le carton reste tenu ; l'effet devient un arrêt court à la dépose suivante, et $G$ passe de 3 à 1.

$$C_2' = 2 \times 2 \times 2 = 8$$

$$C_3' = 1 \times 1 \times 4 = 4$$

**Ce que cela représente.**

- **Données.** Les criticités avant action, $C_2 = 16$ et $C_3 = 12$, et les notes modifiées par les actions.
- **Méthode.** On recalcule avec les nouvelles notes : $C_2' = 2 \times 2 \times 2 = 8$ et $C_3' = 1 \times 1 \times 4 = 4$.
- **Résultat.** $C_2' = 8 < 12$ et $C_3' = 4 < 12$ : les deux lignes sont fermées.
- **Interprétation.** Une action de maintenance a réduit $F$, une action de conception a réduit $G$. La détection de la ligne 3 reste mauvaise, mais son effet est devenu bénin.

**Étape 6 — Vérifier la fiabilité.** La règle 5 donne, pour la chaîne de préhension, $\lambda = 2 \times 10^{-4}$ par heure, une MTBF de 5 000 h et $R(140) \approx 0{,}972$ sur l'essai de réception.

Quelques lignes de Python refont les calculs :

```python run
import math

SEVERITY_THRESHOLD = 4
CRITICALITY_THRESHOLD = 12
SHIFTS_PER_DAY = 2
SHIFT_HOURS = 7
TEST_DAYS = 10
TEST_HOURS = SHIFTS_PER_DAY * SHIFT_HOURS * TEST_DAYS

rows = {
    "perte : plus de vide": (2, 2, 1),
    "dégradation : vide insuffisant": (2, 4, 2),
    "intempestive : lâcher hors dépose": (3, 1, 4),
}
after_action = {
    "dégradation : vide insuffisant": (2, 2, 2),
    "intempestive : lâcher hors dépose": (1, 1, 4),
}
rates_per_hour = [2e-5, 3e-5, 1e-5, 1.4e-4]


def criticality(notes):
    severity, frequency, detection = notes
    return severity * frequency * detection


def needs_action(notes):
    severity = notes[0]
    too_critical = criticality(notes) >= CRITICALITY_THRESHOLD
    return too_critical or severity == SEVERITY_THRESHOLD


for mode, notes in rows.items():
    decision = "action" if needs_action(notes) else "pas d'action"
    line = f"{mode} : C = {criticality(notes)} -> {decision}"
    if mode in after_action:
        line += f", C' = {criticality(after_action[mode])}"
    print(line)

rate = sum(rates_per_hour)
mtbf = 1 / rate
reliability = math.exp(-rate * TEST_HOURS)
print(f"Taux de la chaîne : {rate:.1e} par heure".replace(".", ","))
print(f"MTBF : {mtbf:.0f} h")
print(f"R({TEST_HOURS} h) = {reliability:.3f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : partir des pannes connues au lieu des fonctions. Le groupe liste les pannes vues sur l'ancienne ligne manuelle, puis s'arrête.
>
> Le vacuostat n'existait pas sur la ligne manuelle : le mode « vacuostat aveugle », coté $C = 24$, n'apparaît jamais dans la grille.
>
> Moyen de détection : vérifier que chaque bloc du diagramme de blocs a au moins une ligne, et chaque fonction technique ses trois questions.

> **Piège n°2** : se fier au seul produit $C$. Le bouton d'arrêt d'urgence du pupitre ne coupe plus, contact soudé : $G = 4$, $F = 1$, $D = 2$ grâce à l'essai de prise de poste.
>
> Sa criticité vaut $4 \times 1 \times 2 = 8 < 12$ : avec le seul seuil, la ligne ne reçoit aucune action. Elle passe derrière la butée lente de l'exercice 1, cotée 18, qui ne fait perdre que du temps.
>
> Moyen de détection : lire la colonne $G$ avant la colonne $C$ ; toute ligne à $G = 4$ reçoit une action, quelle que soit sa criticité.

> **Piège n°3** : appeler « détection » ce qui constate l'effet. Le capteur de présence de la table de sortie voit qu'un carton manque sur la palette.
>
> Si l'on note $D = 1$ parce qu'« un capteur le voit », la ligne du vacuostat passe de 24 à 6 sans aucune action. Le carton est pourtant déjà tombé.
>
> Moyen de détection : pour chaque note $D$, demander « le moyen agit-il avant l'effet sur la fonction de service ? » ; sinon, $D = 4$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les trois modes de la butée du convoyeur

Au bout du convoyeur d'accumulation, une butée montée sur un vérin arrête chaque carton en position de prise ; un capteur de présence confirme son arrivée. La fonction technique est FT12 (arrêter le carton) en position de prise. Le groupe a relevé trois modes, déjà cotés :

- la butée ne monte pas (vérin grippé par la farine) : le capteur ne voit pas le carton arrêté à temps, et l'automate arrête le convoyeur ; $G = 2$, $F = 3$, $D = 1$ ;
- la butée monte trop tard : le carton s'arrête décalé de 30 mm, la prise est décentrée et la couche se monte mal ; $G = 2$, $F = 3$, $D = 3$ ;
- la butée monte sous un carton qui passe (capteur encrassé qui envoie un faux signal) : le carton est soulevé et coincé ; $G = 2$, $F = 2$, $D = 4$.

1. Rangez chaque mode dans l'une des trois familles de la règle 1.
2. Calculez la criticité de chaque mode.
3. Quels modes demandent une action, et dans quel ordre ?

**Solution.**

Le premier mode est une perte de fonction : la butée n'arrête plus le carton. Le deuxième est une dégradation : la butée arrête le carton, mais au mauvais endroit. Le troisième est une fonction intempestive : la butée monte sans qu'un carton l'attende.

Les criticités valent $2 \times 3 \times 1 = 6$, $2 \times 3 \times 3 = 18$ et $2 \times 2 \times 4 = 16$. Aucun mode n'a $G = 4$. La dégradation (18) puis la fonction intempestive (16) dépassent le seuil 12 ; la perte (6) reste en dessous.

::: demonstration

**Données.** Trois modes de la fonction technique « arrêter le carton en position de prise » : $(G\,;\,F\,;\,D) = (2\,;\,3\,;\,1)$, $(2\,;\,3\,;\,3)$ et $(2\,;\,2\,;\,4)$ ; seuil $C \geq 12$ ou $G = 4$.

**On cherche.** La famille de chaque mode, sa criticité $C$, puis la liste ordonnée des modes à traiter.

**Raisonnement.** Démonstration directe : on applique les définitions de la règle 1, la formule de la règle 3, puis le seuil de la règle 4.

**Étape 1, les familles.** La butée qui ne monte pas supprime l'arrêt : c'est une perte. La butée en retard arrête le carton hors position : c'est une dégradation. La butée qui monte sans carton attendu agit sans commande utile : c'est une fonction intempestive.

**Étape 2, les criticités.** On applique la formule de la règle 3 à chaque ligne.

:::: calcul Criticité des trois modes de la butée
- [2] On part de la définition de la criticité :

  $$C = G \times F \times D$$

- [3] Perte : $C_1 = 2 \times 3 \times 1$.
- [4] On calcule de gauche à droite : $2 \times 3 = 6$, puis $6 \times 1 = 6$.
- [3] Dégradation : $C_2 = 2 \times 3 \times 3$.
- [4] De même : $2 \times 3 = 6$, puis $6 \times 3 = 18$.
- [3] Fonction intempestive : $C_3 = 2 \times 2 \times 4$.
- [4] De même : $2 \times 2 = 4$, puis $4 \times 4 = 16$.
- [1] Résultat :

  $$C_1 = 6 \qquad C_2 = 18 \qquad C_3 = 16$$

::::

**Étape 3, le seuil.** Aucun mode n'a $G = 4$, donc seul le seuil de criticité s'applique. Or $C_2 = 18 \geq 12$ et $C_3 = 16 \geq 12$, alors que $C_1 = 6 < 12$.

**Étape 4, l'ordre.** On classe les modes retenus par criticité décroissante : $18 > 16$.

**Conclusion.** Perte, dégradation et fonction intempestive ont pour criticités 6, 18 et 16 ; on traite d'abord la butée en retard (18), puis la butée qui monte sous un carton (16).

:::

```python run
CRITICALITY_THRESHOLD = 12

modes = [
    ("perte : la butée ne monte pas", 2, 3, 1),
    ("dégradation : la butée monte trop tard", 2, 3, 3),
    ("intempestive : la butée monte sous un carton", 2, 2, 4),
]

scored = []
for name, severity, frequency, detection in modes:
    criticality = severity * frequency * detection
    scored.append((name, criticality))
    print(f"{name} : C = {criticality}")

to_treat = [row for row in scored if row[1] >= CRITICALITY_THRESHOLD]
to_treat.sort(key=lambda row: row[1], reverse=True)
listed = ", ".join(f"{name} ({value})" for name, value in to_treat)
print("À traiter, dans l'ordre :", listed)
```

## Exercice 2 — Fiabilité du convoyeur et disponibilité de la cellule

Le bloc « convoyeur » compte trois constituants en série, de taux constants : moteur $3 \times 10^{-5}$ par heure, vérin de butée $5 \times 10^{-5}$ par heure, capteur de présence $1{,}5 \times 10^{-4}$ par heure. Pour la cellule entière, un second fournisseur annonce $\text{MTBF} = 45$ h et $\text{MTTR} = 2{,}5$ h.

1. Calculez le taux de défaillance et la MTBF du bloc convoyeur.
2. Calculez la probabilité que le bloc passe l'essai de 140 h sans panne franche.
3. La cellule de ce fournisseur tient-elle la disponibilité d'au moins 95 % ? Sinon, quel temps moyen de réparation faudrait-il ?

**Solution.**

Les taux s'additionnent : $\lambda = 2{,}3 \times 10^{-4}$ par heure, donc $\text{MTBF} \approx 4\,348$ h. Sur l'essai, $R(140) = e^{-0{,}032\,2} \approx 0{,}968$.

La disponibilité vaut $\dfrac{45}{47{,}5} \approx 0{,}947$ : c'est moins que 0,95. Il faudrait ramener le MTTR à 45/19 ≈ 2,368 h au plus, soit environ 2 h 22 min.

::: demonstration

**Données.** $\lambda_1 = 3 \times 10^{-5}$, $\lambda_2 = 5 \times 10^{-5}$, $\lambda_3 = 1{,}5 \times 10^{-4}$ par heure, en série ; $t = 140$ h ; cellule : $\text{MTBF} = 45$ h, $\text{MTTR} = 2{,}5$ h ; exigence $A \geq 0{,}95$.

**On cherche.** $\lambda$, la MTBF du bloc, $R(140)$, puis $A$ et le MTTR maximal.

**Raisonnement.** Démonstration directe : on applique les formules de la règle 5, puis on résout une inéquation.

**Étape 1, le taux du bloc.** En série, le bloc tombe dès qu'un constituant tombe, donc les taux s'additionnent, $\lambda = \lambda_1 + \lambda_2 + \lambda_3$ :

$$\lambda = 3 \times 10^{-5} + 5 \times 10^{-5} + 15 \times 10^{-5} = 23 \times 10^{-5}$$

Soit $\lambda = 2{,}3 \times 10^{-4}$ par heure, et la MTBF en est l'inverse, $\text{MTBF} = \dfrac{1}{\lambda}$ :

$$\text{MTBF} = \frac{1}{2{,}3 \times 10^{-4}} \approx 4\,348 \text{ h}$$

**Étape 2, la fiabilité sur l'essai.** On applique la loi exponentielle à $t = 140$ h.

:::: calcul Fiabilité du bloc convoyeur sur 140 h
- [2] On part de la fonction de fiabilité à taux constant :

  $$R(t) = e^{-\lambda t}$$

- [3] Exposant : $\lambda t = 2{,}3 \times 10^{-4} \times 140 = 0{,}032\,2$.
- [4] Détail du produit : $2{,}3 \times 140 = 322$, puis $322 \times 10^{-4} = 0{,}032\,2$.
- [4] La fonction exponentielle est définie sur $\mathbb{R}$ ; la calculatrice donne $e^{-0{,}032\,2} \approx 0{,}968\,3$.
- [1] Résultat :

  $$R(140) \approx 0{,}968$$

::::

**Étape 3, la disponibilité.** On applique la formule de la règle 5, $A = \dfrac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}$ :

$$A = \frac{45}{45 + 2{,}5} = \frac{45}{47{,}5} \approx 0{,}947$$

Or $0{,}947 < 0{,}95$, donc la cellule de ce fournisseur ne tient pas l'exigence.

**Étape 4, le MTTR maximal.** On cherche le plus grand MTTR, noté $r$, tel que $A \geq A_{\min}$, avec $A_{\min} = 0{,}95$. On note $M$ la MTBF de la cellule, $M = 45$ h.

:::: calcul Temps moyen de réparation maximal
- [2] On part de la condition sur la disponibilité, écrite avec les symboles :

  $$\frac{M}{M + r} \geq A_{\min}$$

- [4] Le dénominateur $M + r$ est positif, car $M > 0$ et $r \geq 0$ : on multiplie les deux membres par $M + r$ sans changer le sens.

  $$M \geq A_{\min} \times (M + r)$$

- [4] On divise par $A_{\min}$, qui est positif : le sens ne change pas, puis on retranche $M$ aux deux membres.

  $$r \leq \frac{M}{A_{\min}} - M = M \times \frac{1 - A_{\min}}{A_{\min}}$$

- [3] Application numérique : $r \leq 45 \times \dfrac{0{,}05}{0{,}95} = \dfrac{45}{19}$.
- [4] Division : $\dfrac{45}{19} \approx 2{,}368$ ; on arrondit une borne supérieure par défaut, pour rester dans l'exigence.
- [1] Résultat :

  $$r \leq \frac{45}{19} \approx 2{,}368 \text{ h}$$

::::

**Conclusion.** Le bloc convoyeur a $\lambda = 2{,}3 \times 10^{-4}$ par heure, une MTBF d'environ 4 348 h et $R(140) \approx 0{,}968$. La cellule de ce fournisseur n'atteint que 94,7 % de disponibilité ; il faudrait un MTTR d'au plus 45/19 ≈ 2,368 h, soit environ 2 h 22 min.

:::

```python run
import math

RATES_PER_HOUR = [3e-5, 5e-5, 1.5e-4]
SHIFTS_PER_DAY = 2
SHIFT_HOURS = 7
TEST_DAYS = 10
TEST_HOURS = SHIFTS_PER_DAY * SHIFT_HOURS * TEST_DAYS
CELL_MTBF_H = 45
CELL_MTTR_H = 2.5
REQUIRED_AVAILABILITY = 0.95

rate = sum(RATES_PER_HOUR)
mtbf = 1 / rate
reliability = math.exp(-rate * TEST_HOURS)
availability = CELL_MTBF_H / (CELL_MTBF_H + CELL_MTTR_H)
max_mttr = CELL_MTBF_H * (1 / REQUIRED_AVAILABILITY - 1)


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


rate_text = f"{rate:.1e}".replace(".", ",")
print(f"Taux du convoyeur : {rate_text} par heure")
print(f"MTBF du convoyeur : {mtbf:.0f} h")
print(f"R({TEST_HOURS} h) = {fr(reliability, 3)}")
print(f"Disponibilité de la cellule : {fr(availability, 3)}")
if availability >= REQUIRED_AVAILABILITY:
    print("Exigence tenue")
else:
    print("Exigence non tenue")
print(f"MTTR maximal : {fr(max_mttr, 3)} h")
```

## Exercice 3 — Classer cinq modes et dépenser le budget (exercice pivot : décision)

La biscuiterie et l'intégrateur arrêtent la grille de la cellule avant la réception. Cinq modes restent à décider. Le plan de la cellule les situe.

![Plan de la cellule robotisée de palettisation, vue de dessus, même disposition que dans l'analyse interne, sans échelle : convoyeur d'accumulation arrivant par le haut avec butée et capteur de présence (M4), robot à 4 axes au centre avec son préhenseur à ventouses (M2) et son vacuostat (M1), générateur de vide et silencieux (M5), postes de palettisation gauche et droit avec barrières immatérielles aux sorties de palettes (M3), magasin de palettes vides en haut à droite, table de sortie vers la filmeuse en bas, enceinte grillagée de 2 m et portillon de maintenance à droite](img/amdec-cellule.svg)

**Sur le schéma.**

- **Disposition.** C'est celle du plan de l'[analyse interne](analyse-fonctionnelle-interne.md) : convoyeur par le haut, robot au centre, postes à gauche et à droite, table de sortie en bas.
- **Cercle et carré violets.** Le robot à 4 axes et son préhenseur à ventouses, où se trouvent M2 (ventouse usée) et M1 (vacuostat aveugle, en cyan).
- **Cadre cyan.** Le générateur de vide et son silencieux, que la farine peut colmater (M5).
- **Traits rouges.** Les barrières immatérielles aux sorties de palettes des deux postes verts ; M3 est le shunt posé par un opérateur.
- **Convoyeur marron.** Il amène les cartons jusqu'à la butée, dont le vérin peut se gripper (M4).
- **Interprétation.** Les cinq modes touchent trois blocs du diagramme de blocs : le préhenseur (M1, M2, M5), la sécurité (M3) et le convoyeur (M4).

| Mode | Cause | Effet | Détection | $G$ | $F$ | $D$ |
|---|---|---|---|---|---|---|
| M1 : le vacuostat ne détecte pas une perte de vide | membrane encrassée par la farine | carton lâché, palette à refaire (FP1) | aucune | 3 | 2 | 4 |
| M2 : vide insuffisant | lèvres de ventouse usées | prise ratée, arrêt court (FP1) | contrôle visuel à la prise de poste | 2 | 4 | 2 |
| M3 : barrière immatérielle shuntée | shunt posé pour évacuer plus vite | personne dans la zone du robot (FC6) | ronde de l'encadrement | 4 | 2 | 3 |
| M4 : butée bloquée en bas | vérin grippé par la farine | arrêt du convoyeur amont (FC3) | capteur de présence et temporisation | 2 | 3 | 1 |
| M5 : vide plus faible sur toutes les prises | silencieux du générateur de vide colmaté | prises ratées, arrêts courts (FP1) | maintenance préventive | 2 | 3 | 3 |

M1 touche FT23 (contrôler la prise), M2 FT22 (maintenir le carton), M4 FT12 (arrêter le carton) et M5 FT21 (créer le vide). M3 touche la barrière immatérielle, qui assure la fonction de service FC6.

Quatre actions sont chiffrées ; le budget est de 6 000 €.

| Action | Mode | Coût | Notes après action |
|---|---|---|---|
| A1 : l'automate compare le vide mesuré au vide attendu à chaque cycle | M1 | 1 800 € | $D$ : 4 → 1 |
| A2 : remplacement préventif des ventouses toutes les 4 semaines (première année) | M2 | 900 € | $F$ : 4 → 2 |
| A3 : barrière avec inhibition gérée par l'automate de sécurité, qui laisse passer la palette et pas la personne ; contrôle à chaque prise de poste | M3 | 3 500 € | $F$ : 2 → 1 ; $D$ : 3 → 1 |
| A4 : filtre à l'aspiration et silencieux grand débit | M5 | 600 € | $F$ : 3 → 1 |

1. Calculez la criticité des cinq modes et classez-les, avec le seuil $C \geq 12$ et la règle de gravité.
2. Quelles actions financer avec 6 000 € ? Justifiez l'ordre de choix.
3. Calculez les nouvelles criticités et dites quelle ligne reste ouverte.

**Solution.**

Les criticités valent $C_{M1} = 24$, $C_{M2} = 16$, $C_{M3} = 24$, $C_{M4} = 6$ et $C_{M5} = 18$. M3 passe en tête, à égalité de criticité avec M1, car sa gravité vaut 4. Le classement est M3, M1, M5, M2, M4 ; seul M4 reste sous le seuil.

On finance dans l'ordre du classement : A3 (3 500 €), A1 (1 800 €), A4 (600 €), soit 5 900 €. A2 ferait monter le total à 6 800 € : on la reporte. C'est aussi le meilleur choix possible : avec A3 imposée, les 2 500 € restants donnent la plus forte baisse avec A1 et A4.

Les nouvelles criticités valent 6, 16, 4, 6 et 6. La somme passe de 88 à 38. M2 reste ouverte à 16 : elle entre au registre des risques, et A2 est demandée au budget suivant.

![Criticité des 5 modes de la cellule avant actions (barres orange : 24, 16, 24, 6, 18) et après les actions retenues dans le budget de 6 000 € (barres vertes : 6, 16, 4, 6, 6), avec le seuil d'action C = 12 (droite rouge) ; seul M2 reste au-dessus du seuil](img/amdec-criticite.svg)

**Sur le graphe.**

- **Barres orange.** Les criticités avant actions : 24, 16, 24, 6 et 18, tracées à l'échelle de l'axe.
- **Barres vertes.** Les criticités après A1, A3 et A4 : 6, 16, 4, 6 et 6.
- **Droite rouge.** Le seuil $C = 12$ : avant actions, quatre barres orange le dépassent.
- **Interprétation.** Après les actions financées, seule la barre verte de M2 reste au-dessus du seuil : c'est la ligne à suivre au registre des risques.

::: demonstration

**Données.** Notes $(G\,;\,F\,;\,D)$ : M1 $(3\,;\,2\,;\,4)$, M2 $(2\,;\,4\,;\,2)$, M3 $(4\,;\,2\,;\,3)$, M4 $(2\,;\,3\,;\,1)$, M5 $(2\,;\,3\,;\,3)$ ; actions A1 à A4, de coûts 1 800, 900, 3 500 et 600 € ; budget 6 000 €.

**On cherche.** Le classement des modes, les actions financées et les nouvelles criticités.

**Raisonnement.** Démonstration directe : on calcule les criticités, on classe, puis on cumule les coûts dans l'ordre. Une disjonction de cas sur les combinaisons possibles vérifie enfin que ce choix est le meilleur.

**Étape 1, les criticités.** On applique la formule de la règle 3 à chaque mode.

:::: calcul Criticités avant actions
- [2] On part de la définition :

  $$C = G \times F \times D$$

- [3] M1 : $3 \times 2 \times 4 = 24$ ; M2 : $2 \times 4 \times 2 = 16$.
- [3] M3 : $4 \times 2 \times 3 = 24$ ; M4 : $2 \times 3 \times 1 = 6$ ; M5 : $2 \times 3 \times 3 = 18$.
- [4] On vérifie un produit en changeant l'ordre des facteurs, ce que permet la commutativité : pour M3, $4 \times 3 \times 2 = 12 \times 2 = 24$.
- [4] Somme des criticités avant actions : $24 + 16 + 24 + 6 + 18 = 88$.
- [1] Résultat :

  $$C_{M1} = 24 \quad C_{M2} = 16 \quad C_{M3} = 24 \quad C_{M4} = 6 \quad C_{M5} = 18$$

::::

**Étape 2, le classement.** M3 a $G = 4$, donc il passe avant M1, de même criticité. On range ensuite par criticité décroissante : M3, M1 (24), M5 (18), M2 (16), M4 (6). Or $C_{M4} = 6 < 12$ : M4 n'appelle pas d'action.

**Étape 3, le budget.** On cumule les coûts dans l'ordre du classement :

$$3\,500 + 1\,800 + 600 = 5\,900 \leq 6\,000$$

Ajouter A2 donnerait $5\,900 + 900 = 6\,800 > 6\,000$ : A2 n'entre pas dans le budget.

**Étape 4, le meilleur choix.** A3 est imposée par la règle de gravité : il reste $6\,000 - 3\,500 = 2\,500$ €. On examine les paires possibles parmi A1, A2 et A4.

- A1 et A4 coûtent $2\,400$ € et font baisser la criticité de $(24 - 6) + (18 - 6) = 30$.
- A2 et A4 coûtent $1\,500$ € et la font baisser de $(16 - 8) + (18 - 6) = 20$.
- A1 et A2 coûtent $2\,700 > 2\,500$ € : cette paire est exclue.
- Les trois actions ensemble coûtent $3\,300 > 2\,500$ € : ce cas est exclu.
- Une action seule fait moins baisser la criticité : 18 pour A1, 12 pour A4, 8 pour A2, tous inférieurs à 30.

Donc A1 et A4 donnent la plus forte baisse dans le budget.

**Étape 5, les nouvelles criticités.** On recote avec les notes après action.

:::: calcul Criticités après les actions A1, A3 et A4
- [3] M1 avec A1, $D' = 1$ : $C' = 3 \times 2 \times 1 = 6$.
- [3] M3 avec A3, $F' = 1$ et $D' = 1$ : $C' = 4 \times 1 \times 1 = 4$ ; la gravité reste 4, car l'action ne change pas l'effet.
- [3] M5 avec A4, $F' = 1$ : $C' = 2 \times 1 \times 3 = 6$.
- [4] M2 et M4 ne changent pas : $C' = 16$ et $C' = 6$.
- [4] Somme après actions : $6 + 16 + 4 + 6 + 6 = 38$, contre 88 avant.
- [1] Résultat :

  $$C'_{M1} = 6 \quad C'_{M2} = 16 \quad C'_{M3} = 4 \quad C'_{M4} = 6 \quad C'_{M5} = 6$$

::::

Or $C'_{M2} = 16 \geq 12$ : la ligne M2 reste ouverte.

**Conclusion.** On finance A3, A1 et A4 pour 5 900 €, et la somme des criticités passe de 88 à 38. Seule la ligne M2 (16) reste au-dessus du seuil : on l'inscrit au registre des risques, avec A2 au budget suivant.

:::

```python run
from itertools import combinations

BUDGET_EUR = 6000
CRITICALITY_THRESHOLD = 12
SEVERITY_THRESHOLD = 4

# notes (G, F, D) of each mode
modes = {
    "M1": (3, 2, 4),
    "M2": (2, 4, 2),
    "M3": (4, 2, 3),
    "M4": (2, 3, 1),
    "M5": (2, 3, 3),
}
# action: (mode treated, cost in euros, notes after the action)
actions = {
    "A1": ("M1", 1800, (3, 2, 1)),
    "A2": ("M2", 900, (2, 2, 2)),
    "A3": ("M3", 3500, (4, 1, 1)),
    "A4": ("M5", 600, (2, 1, 3)),
}


def criticality(notes):
    severity, frequency, detection = notes
    return severity * frequency * detection


def rank_key(mode):
    severity = modes[mode][0]
    return (severity < SEVERITY_THRESHOLD, -criticality(modes[mode]))


ranking = sorted(modes, key=rank_key)
listed = ", ".join(f"{m} ({criticality(modes[m])})" for m in ranking)
print("Classement :", listed)

# an action on a mode of severity 4 is required, whatever its cost
required = {
    name for name, (mode, _, _) in actions.items()
    if modes[mode][0] == SEVERITY_THRESHOLD
}


def notes_after(chosen):
    notes = dict(modes)
    for name in chosen:
        mode, _, new_notes = actions[name]
        notes[mode] = new_notes
    return notes


def total_criticality(notes):
    return sum(criticality(n) for n in notes.values())


best = None
for size in range(len(actions) + 1):
    for chosen in combinations(sorted(actions), size):
        cost = sum(actions[name][1] for name in chosen)
        if not required <= set(chosen) or cost > BUDGET_EUR:
            continue
        total = total_criticality(notes_after(chosen))
        if best is None or total < best[0]:
            best = (total, chosen, cost)

total, chosen, cost = best
after = notes_after(chosen)
total_before = total_criticality(modes)
print(f"Actions financées : {', '.join(chosen)} pour {cost} €")
print(f"Somme des criticités : {total_before} -> {total}")
for mode, notes in after.items():
    new_criticality = criticality(notes)
    is_open = new_criticality >= CRITICALITY_THRESHOLD
    status = "ouverte" if is_open else "fermée"
    print(f"{mode} : C' = {new_criticality} ({status})")
```

**Une AMDEC ne se termine pas sur un classement : elle se termine sur des actions payées, des criticités recalculées et des lignes ouvertes confiées au registre des risques.**

# Ce qu'il faut retenir

- L'AMDEC part des fonctions techniques et du diagramme de blocs, pas des pannes déjà vues.

- Chaque fonction technique a trois modes possibles : perte, dégradation, fonction intempestive.

- Une ligne de la grille relie une cause, un mode, un effet sur une fonction de service et une détection qui agit avant l'effet.

- La criticité combine trois notes de 1 à 4.

  - $\boldsymbol{C = G \times F \times D}$

- Une ligne au-dessus du seuil, ou de gravité 4, reçoit une action, puis une nouvelle criticité.

  - $\boldsymbol{C \geq 12 \text{ ou } G = 4}$

- La fréquence se calcule quand les taux de défaillance sont connus.

  - $\boldsymbol{\lambda = \lambda_1 + \lambda_2 + \dots + \lambda_n}$

  - $\boldsymbol{\text{MTBF} = \dfrac{1}{\lambda}}$

  - $\boldsymbol{R(t) = e^{-\lambda t}}$

- La disponibilité du cahier des charges dépend des pannes et du temps de réparation.

  - $\boldsymbol{A = \dfrac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Trouver les modes d'une fonction technique | perte, dégradation, fonction intempestive | Règle 1 |
| Écrire une ligne de grille | cause, mode, effet sur la fonction de service, détection | Règle 2 |
| Coter une ligne | grilles de 1 à 4 ; $C = G \times F \times D$ | Règle 3 |
| Décider d'agir | $C \geq 12$ ou $G = 4$ ; recoter en $C'$ | Règle 4 |
| Choisir les actions sous un budget | gravité 4 d'abord, puis criticité décroissante ; vérifier les combinaisons | Exercice 3 |
| Calculer la fiabilité d'une chaîne | $\lambda = \sum \lambda_i$, $\text{MTBF} = 1 / \lambda$, $R(t) = e^{-\lambda t}$ | Règle 5 |
| Vérifier la disponibilité | $A = \text{MTBF} / (\text{MTBF} + \text{MTTR}) \geq 0{,}95$ | Règle 5, exercice 2 |
| Convertir une classe de fréquence | $\lambda T < 1$ pour $F = 1$ | Approfondissement |

# Ressources et liens

- [AMDEC : méthode et calcul de la criticité](https://www.youtube.com/results?search_query=AMDEC+m%C3%A9thode+criticit%C3%A9+gravit%C3%A9+fr%C3%A9quence+d%C3%A9tection)
- [AMDEC machine et maintenance industrielle](https://www.youtube.com/results?search_query=AMDEC+machine+maintenance+industrielle)
- [Fiabilité, taux de défaillance et MTBF](https://www.youtube.com/results?search_query=fiabilit%C3%A9+taux+de+d%C3%A9faillance+MTBF)
- [NF EN IEC 60812, analyse des modes de défaillance et de leurs effets, AMDE et AMDEC (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-iec-60812/failure-modes-and-effects-analysis-fmea-and-fmeca/fa190819/82106)
